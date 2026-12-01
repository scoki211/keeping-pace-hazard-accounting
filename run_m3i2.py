"""Locked transactional deterministic runner for M3-I2."""

import argparse
import csv
import hashlib
import json
import os
import shutil
import tempfile

import numpy as np

import common_mode_dependence as cmd
import exposure_intensity as ei
import persistent_danger as pd
import persistent_danger_certification as pdc
import time_varying_g as tv


CONFIG_PATH = "m3i2_config_v1_0.json"
ANALYTIC_PATH = "m3i2_analytic_classification_v1_0.json"
OUTDIR = "persistent_danger_m3i2"


def canonical_hash(payload):
    value = dict(payload)
    value.pop("config_sha256", None)
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def _hash_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path):
    with open(path) as handle:
        return json.load(handle)


def persistence_spec(data):
    if set(data) != {"kind"}:
        raise ValueError("persistence accepts only the immutable designation kind")
    return pd.PersistenceSpec(**data)


def intensity_spec(data):
    allowed = {
        "kind", "t_start", "constant", "degree", "bit_num", "bit_den",
        "power", "residual_scale",
    }
    if set(data) - allowed:
        raise ValueError("unknown intensity fields")
    return ei.IntensitySpec(**data)


def load_config(path=CONFIG_PATH):
    config = _load_json(path)
    actual = canonical_hash(config)
    if config.get("config_sha256") != actual:
        raise RuntimeError(f"locked I2 config hash mismatch: {config.get('config_sha256')} != {actual}")
    if config["scientific_monte_carlo"] != "NO" or len(config["cells"]) != 3:
        raise RuntimeError("I2 requires exactly three shared deterministic cells and no Monte Carlo")
    if config["creation"] != {
            "kind": "origin_fixed_stock", "total_created": 12, "creation_step": 1}:
        raise RuntimeError("I2 finite created-stock authority changed")
    if config["dependence"] != {
            "kind": "constant_u", "numerator": 1, "denominator": 1, "t_start": 1}:
        raise RuntimeError("I2 minimal execution requires locked H2 independence")
    ids = [cell["cell_id"] for cell in config["cells"]]
    if len(set(ids)) != len(ids):
        raise RuntimeError("I2 cell IDs must be unique")
    for filename, key in (
            ("exact_g.py", "exact_g_py_sha256"),
            ("exposure_intensity.py", "exposure_intensity_py_sha256"),
            ("hazard.py", "hazard_py_sha256"),
            ("common_mode_dependence.py", "common_mode_dependence_py_sha256"),
            ("persistent_danger.py", "persistent_danger_py_sha256"),
            ("persistent_danger_certification.py", "persistent_danger_certification_py_sha256")):
        if _hash_file(filename) != config["inherited_authority"][key]:
            raise RuntimeError(f"inherited source hash mismatch: {filename}")
    return config


def analytic_payload(config):
    premises = config["analytic_premises"]
    creation = pdc.OriginFixedCreationSpec(
        config["creation"]["total_created"], config["creation"]["creation_step"],
    )
    load = intensity_spec(config["intensity"])
    rows = []
    for cell in config["cells"]:
        certificate = pdc.classify_persistent_danger(
            creation, persistence_spec(cell["persistence"]), load,
            config["alpha"], cell["g"], cell["q"],
            premises["dependence_assumption"], premises["load_assumption"],
            premises["regularity_assumption"],
        )
        rows.append({
            "cell_id": cell["cell_id"],
            "expected_theorem_class": cell["expected_theorem_class"],
            "premises": premises,
            **certificate,
        })
    return {
        "milestone": "M3-I2",
        "provenance": "independent I1 theorem certifier; no finite scientific outputs",
        "config_sha256": config["config_sha256"],
        "classifications": rows,
    }


def write_analytic(path=ANALYTIC_PATH):
    payload = analytic_payload(load_config())
    with open(path, "w") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def _earn_cell(config, cell):
    horizon = config["horizon"]
    logc = tv.logcap_path([(1, cell["g"])], horizon)
    logq = tv.logcap_path([(1, cell["q"])], horizon)
    return pd.exact_persistent_intensity(
        logc, persistence_spec(cell["persistence"]),
        intensity_spec(config["intensity"]), logQ=logq,
        t_horizon=horizon, m0=config["creation"]["total_created"],
        kappa=config["kappa"], alpha=config["alpha"], barrier=config["barrier"],
    )


def _result_row(config, cell, result, dependence, analytic):
    source = result.intensity
    positive_hazard = source.h_path[source.h_path > 0.0]
    closure_matches = result.finite_closure_t == (
        analytic["expected_closure_time"] if analytic["expected_closure_time"] is not None else -1
    )
    return {
        "cell_id": cell["cell_id"],
        "role": cell["role"],
        "total_created": int(result.Mtotal_path[-1]),
        "retirable_created": int(result.Mret_path[-1]),
        "persistent_created": int(result.Mpers_path[-1]),
        "horizon": config["horizon"],
        "closure_time": result.finite_closure_t,
        "closure_time_matches_analytic": closure_matches,
        "closure_theorem_verdict": analytic["closure_class"],
        "infinite_gate_verdict": analytic["infinite_gate_verdict"],
        "infinite_trial_count_verdict": analytic["infinite_trial_count_verdict"],
        "analytic_phase_classification": analytic["classification"],
        "terminal_survival_verdict": "positive" if analytic["classification"] == "convergent" else "zero",
        "hazard_phase": analytic["hazard_phase"],
        "theorem_strength": analytic["theorem_strength"],
        "beta": analytic["beta"],
        "eta": analytic["eta"],
        "N_gate_H": source.n_gate,
        "N_trial_H_exact": str(source.n_trial),
        "Lambda_H": dependence.Lambda_total,
        "S_H": float(dependence.S_path[-1]),
        "S_H_decimal": cmd.survival_decimal(dependence.Lambda_total),
        "P_abs_H": dependence.p_abs,
        "RMST_H": dependence.rmst,
        "min_positive_marginal_hazard": float(np.min(positive_hazard)),
        "max_marginal_hazard": float(np.max(source.h_path)),
        "finite_gate_open_at_H": bool(source.I_path[-1]),
        "exact_deterministic": True,
        "exact_null_delegated": result.exact_null_delegated,
        "independence_H_delegated": dependence.independence_delegated,
        "marginal_hazard_provenance": "unchanged hazard.one_step_hazard(C,Q,I,barrier,alpha)",
        "finite_provenance": "I2 labelled-stock gate then inherited F2 and H2 independence",
        "infinite_provenance": "locked independent I1 analytic certificate",
    }


def _path_rows(cell_id, result):
    source = result.intensity
    rows = []
    for index in range(len(source.E_path)):
        cumulative = float(source.Lambda_path[index])
        rows.append({
            "cell_id": cell_id,
            "t": index + 1,
            "total_created": int(result.Mtotal_path[index]),
            "retirable_created": int(result.Mret_path[index]),
            "persistent_created": int(result.Mpers_path[index]),
            "retired_retirable": int(result.nret_retirable_path[index]),
            "available_retirable": int(result.R_path[index]),
            "available_persistent": int(result.P_path[index]),
            "total_available": int(result.V_path[index]),
            "gate": int(source.I_path[index]),
            "load": str(source.L_path[index]),
            "actual_exposure": str(source.E_path[index]),
            "marginal_hazard": float(source.h_path[index]),
            "step_log_hazard": float(source.step_Lambda_path[index]),
            "cumulative_hazard": cumulative,
            "survival": float(source.S_path[index]),
        })
    return rows


def _checks(results, rows):
    by_id = dict(results)
    summary = {row["cell_id"]: row for row in rows}
    null = by_id["A_B_fully_retirable"]
    doom = by_id["B_C_persistent_no_safety"]
    safe = by_id["D_persistent_safety_growth"]
    checks = {
        "matched_stock": {
            "same_total_path": bool(np.array_equal(null.Mtotal_path, doom.Mtotal_path)),
            "partition_exact_all_cells": all(
                np.array_equal(item.Mret_path + item.Mpers_path, item.Mtotal_path)
                for item in by_id.values()
            ),
        },
        "retirement_isolation": {
            "persistent_remainder_one": int(doom.P_path[-1]) == 1,
            "retirable_drained": int(doom.R_path[-1]) == 0,
            "retirement_counter_stops_at_retirable_total": int(doom.nret_retirable_path[-1]) == 11,
        },
        "closure_reversal": {
            "fully_retirable_closes_at_13": null.finite_closure_t == 13,
            "persistent_finite_path_stays_open": doom.finite_closure_t == -1 and bool(doom.I_path[-1]),
            "analytic_nonclosure": summary["B_C_persistent_no_safety"]["closure_theorem_verdict"] == "no_finite_closure_under_baseline_retirement",
        },
        "hazard_semantics": {
            "same_initial_marginal_hazard": float(null.h_path[0]) == float(doom.h_path[0]),
            "safety_cell_hazard_declines_with_persistence": float(safe.h_path[-1]) < float(safe.h_path[0]) and int(safe.P_path[-1]) == 1,
        },
        "phase": {
            "persistent_no_safety_divergent": summary["B_C_persistent_no_safety"]["analytic_phase_classification"] == "divergent",
            "persistent_safety_convergent": summary["D_persistent_safety_growth"]["analytic_phase_classification"] == "convergent",
            "persistent_safety_open_and_positive_terminal": summary["D_persistent_safety_growth"]["infinite_gate_verdict"] == "eventually_always_open" and summary["D_persistent_safety_growth"]["terminal_survival_verdict"] == "positive",
        },
        "delegation": {
            "zero_persistence_exact_F_null": null.exact_null_delegated,
            "all_H_independence_delegated": all(row["independence_H_delegated"] for row in rows),
        },
    }
    if not all(all(bool(value) for value in group.values()) for group in checks.values()):
        raise RuntimeError(f"I2 scientific check failed: {checks}")
    return checks


def run():
    config = load_config()
    locked_analytic = _load_json(ANALYTIC_PATH)
    if locked_analytic != analytic_payload(config):
        raise RuntimeError("locked I2 analytic artifact mismatch")
    analytic = {row["cell_id"]: row for row in locked_analytic["classifications"]}
    if os.path.exists(OUTDIR):
        raise RuntimeError(f"retained output directory already exists: {OUTDIR}")

    temporary = tempfile.mkdtemp(prefix="m3i2-", dir=".")
    try:
        earned = []
        rows = []
        paths = []
        for cell in config["cells"]:
            result = _earn_cell(config, cell)
            dependence = cmd.exact_common_mode(
                result.intensity,
                cmd.spec_constant_u(1, 1, t_start=config["dependence"]["t_start"]),
            )
            earned.append((cell["cell_id"], result))
            rows.append(_result_row(config, cell, result, dependence, analytic[cell["cell_id"]]))
            paths.extend(_path_rows(cell["cell_id"], result))
        checks = _checks(earned, rows)

        shutil.copyfile(CONFIG_PATH, os.path.join(temporary, "config.json"))
        shutil.copyfile(ANALYTIC_PATH, os.path.join(temporary, "analytic_classification.json"))
        with open(os.path.join(temporary, "results.csv"), "w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        with open(os.path.join(temporary, "paths.csv"), "w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(paths[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(paths)
        with open(os.path.join(temporary, "scientific_checks.json"), "w") as handle:
            json.dump(checks, handle, indent=2, sort_keys=True)
            handle.write("\n")
        names = [
            "analytic_classification.json", "config.json", "paths.csv",
            "results.csv", "scientific_checks.json",
        ]
        with open(os.path.join(temporary, "manifest.txt"), "w") as handle:
            handle.write("M3-I2 exact deterministic persistent-danger evaluation\n")
            handle.write(f"config_sha256 {config['config_sha256']}\n")
            handle.write(f"analytic_sha256 {_hash_file(ANALYTIC_PATH)}\n")
            handle.write("n_unique_cells 3\n")
            handle.write("i2_evaluator_invocation_count 3\n")
            handle.write("h2_independence_evaluator_invocation_count 3\n")
            handle.write("retained_scientific_execution_count 1\n")
            handle.write("scientific_monte_carlo NO\n")
            for name in names:
                handle.write(f"{_hash_file(os.path.join(temporary, name))}  {name}\n")
        os.replace(temporary, OUTDIR)
        temporary = None
    finally:
        if temporary is not None and os.path.isdir(temporary):
            shutil.rmtree(temporary)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-analytic", action="store_true")
    arguments = parser.parse_args()
    if arguments.write_analytic:
        write_analytic()
    else:
        run()


if __name__ == "__main__":
    main()
