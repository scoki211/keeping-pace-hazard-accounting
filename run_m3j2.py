"""Locked bounded deterministic M3-J2 runner."""

import argparse
import csv
import hashlib
import json
import math
import os
import shutil
import tempfile

import numpy as np

import common_mode_dependence as cmd
import exposure_intensity as ei
import persistent_danger as pd
import scalable_remediation as sr
import scalable_remediation_certification as src
import time_varying_g as tv


CONFIG_PATH = "m3j2_config_v1_0.json"
ANALYTIC_PATH = "m3j2_analytic_classification_v1_0.json"
OUTDIR = "scalable_remediation_m3j2"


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
        raise ValueError("persistence accepts only the inherited designation kind")
    return pd.PersistenceSpec(**data)


def remediation_spec(data):
    if set(data) != {"kind", "capacity"}:
        raise ValueError("remediation accepts only kind and constant capacity")
    return sr.RemediationSpec(**data)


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
        raise RuntimeError(f"locked J2 config hash mismatch: {config.get('config_sha256')} != {actual}")
    if config["scientific_monte_carlo"] != "NO" or len(config["cells"]) != 3:
        raise RuntimeError("J2 requires exactly three deterministic cells and no Monte Carlo")
    if config["creation"] != {
            "kind": "origin_fixed_stock", "total_created": 12,
            "first_eligible_step": 1}:
        raise RuntimeError("J2 origin-created stock authority changed")
    if config["dependence"] != {
            "kind": "constant_u", "numerator": 1, "denominator": 1,
            "t_start": 1}:
        raise RuntimeError("J2 requires locked H2 independence")
    expected_ids = [
        "A_unit_fully_retirable", "B_fast_fully_retirable", "C_unit_persistent",
    ]
    if [cell["cell_id"] for cell in config["cells"]] != expected_ids:
        raise RuntimeError("J2 minimal cell inventory changed")
    expected_sources = (
        ("exact_g.py", "exact_g_py_sha256"),
        ("exposure_intensity.py", "exposure_intensity_py_sha256"),
        ("hazard.py", "hazard_py_sha256"),
        ("common_mode_dependence.py", "common_mode_dependence_py_sha256"),
        ("persistent_danger.py", "persistent_danger_py_sha256"),
        ("scalable_remediation.py", "scalable_remediation_py_sha256"),
        ("scalable_remediation_certification.py", "scalable_remediation_certification_py_sha256"),
    )
    for filename, key in expected_sources:
        if _hash_file(filename) != config["inherited_authority"][key]:
            raise RuntimeError(f"source hash mismatch: {filename}")
    if _hash_file("m3i2_config_v1_0.json") != config["inherited_authority"]["i2_config_file_sha256"]:
        raise RuntimeError("inherited I2 config hash mismatch")
    if _hash_file("persistent_danger_m3i2/manifest.txt") != config["inherited_authority"]["i2_manifest_sha256"]:
        raise RuntimeError("inherited I2 manifest hash mismatch")
    return config


def analytic_payload(config):
    origin = src.OriginRemediationSpec(
        config["creation"]["total_created"],
        config["creation"]["first_eligible_step"],
    )
    rows = []
    for cell in config["cells"]:
        certificate = src.certify_origin_remediation(
            origin, persistence_spec(cell["persistence"]),
            remediation_spec(cell["remediation"]),
        )
        rows.append({
            "cell_id": cell["cell_id"],
            "expected_closure_class": cell["expected_closure_class"],
            **certificate,
        })
    fast_qualification = src.certify_origin_remediation(
        origin, pd.spec_first_created_unit_persistent(),
        sr.spec_constant(config["fast_persistent_qualification"]["capacity"]),
    )
    return {
        "milestone": "M3-J2",
        "provenance": "independent J1 theorem certifier; no finite scientific outputs",
        "config_sha256": config["config_sha256"],
        "classifications": rows,
        "qualification_only_fast_persistent": {
            "expected_relation": config["fast_persistent_qualification"]["expected_relation"],
            **fast_qualification,
        },
    }


def write_analytic(path=ANALYTIC_PATH):
    with open(path, "w") as handle:
        json.dump(analytic_payload(load_config()), handle, indent=2, sort_keys=True)
        handle.write("\n")


def _earn_cell(config, cell):
    horizon = config["horizon"]
    logc = tv.logcap_path([(1, config["g"])], horizon)
    logq = tv.logcap_path([(1, config["q"])], horizon)
    return sr.exact_scalable_remediation(
        logc, persistence_spec(cell["persistence"]),
        remediation_spec(cell["remediation"]), intensity_spec(config["intensity"]),
        logQ=logq, t_horizon=horizon,
        m0=config["creation"]["total_created"], kappa=config["kappa"],
        alpha=config["alpha"], barrier=config["barrier"],
    )


def _result_row(config, cell, result, dependence, analytic):
    source = result.intensity
    expected = analytic["expected_closure_time"]
    return {
        "cell_id": cell["cell_id"],
        "role": cell["role"],
        "total_created": int(result.Mtotal_path[-1]),
        "retirable_created": int(result.Mret_path[-1]),
        "persistent_created": int(result.Mpers_path[-1]),
        "remediation_capacity": result.remediation_spec.capacity,
        "horizon": config["horizon"],
        "closure_time": result.finite_closure_t,
        "closure_time_matches_analytic": result.finite_closure_t == (expected if expected is not None else -1),
        "closure_theorem_verdict": analytic["closure_class"],
        "exposure_support": analytic["exposure_support"],
        "phase_classification": analytic["phase_classification"],
        "theorem_strength": analytic["theorem_strength"],
        "N_gate_H": source.n_gate,
        "N_trial_H_exact": str(source.n_trial),
        "Lambda_H": dependence.Lambda_total,
        "S_H": float(dependence.S_path[-1]),
        "S_H_decimal": cmd.survival_decimal(dependence.Lambda_total),
        "P_abs_H": dependence.p_abs,
        "RMST_H": dependence.rmst,
        "finite_gate_open_at_H": bool(source.I_path[-1]),
        "exact_deterministic": True,
        "exact_i2_delegated": result.exact_i2_delegated,
        "independence_H_delegated": dependence.independence_delegated,
        "marginal_hazard_provenance": "unchanged hazard.one_step_hazard(C,Q,I,barrier,alpha)",
        "finite_provenance": "J2 post-survival ordinary remediation then inherited F2/H2 independence",
        "analytic_provenance": "locked independent J1 closure certificate",
    }


def _path_rows(cell_id, result):
    source = result.intensity
    rows = []
    for index in range(len(source.E_path)):
        rows.append({
            "cell_id": cell_id,
            "t": index + 1,
            "total_created": int(result.Mtotal_path[index]),
            "retirable_created": int(result.Mret_path[index]),
            "persistent_created": int(result.Mpers_path[index]),
            "remediation_capacity": result.capacity_path[index],
            "actual_retirement": int(result.actual_retirement_path[index]),
            "retired_retirable": int(result.nret_retirable_path[index]),
            "available_retirable": int(result.R_path[index]),
            "available_persistent": int(result.P_path[index]),
            "gate": int(source.I_path[index]),
            "load": str(source.L_path[index]),
            "actual_exposure": str(source.E_path[index]),
            "marginal_hazard": float(source.h_path[index]),
            "aggregate_step_hazard": float(source.step_Lambda_path[index]),
            "cumulative_hazard": float(source.Lambda_path[index]),
            "survival": float(source.S_path[index]),
        })
    return rows


def _scientific_checks(config, results, rows):
    by_id = dict(results)
    summary = {row["cell_id"]: row for row in rows}
    slow = by_id["A_unit_fully_retirable"]
    fast = by_id["B_fast_fully_retirable"]
    persistent = by_id["C_unit_persistent"]
    slow_f = slow.intensity
    fast_f = fast.intensity
    shared_open = (slow.I_path == 1) & (fast.I_path == 1)
    after_both_closed = slice(max(slow.finite_closure_t, fast.finite_closure_t) - 1, None)
    survival_ratio = float(fast_f.S_path[-1]) / float(slow_f.S_path[-1])
    banked_factor = math.exp(slow_f.Lambda_total - fast_f.Lambda_total)
    checks = {
        "exact_nulls": {
            "A_unit_capacity_delegates_I2": slow.exact_i2_delegated,
            "C_persistent_unit_capacity_delegates_I2": persistent.exact_i2_delegated,
            "all_H_independence_delegated": all(row["independence_H_delegated"] for row in rows),
        },
        "closure": {
            "A_closes_at_13": slow.finite_closure_t == 13,
            "B_closes_at_4": fast.finite_closure_t == 4,
            "C_does_not_close": persistent.finite_closure_t == -1,
            "all_match_independent_analytic": all(row["closure_time_matches_analytic"] for row in rows),
        },
        "matched_path": {
            "same_created_stock": bool(np.array_equal(slow.Mtotal_path, fast.Mtotal_path)),
            "fast_R_weakly_lower": bool(np.all(fast.R_path <= slow.R_path)),
            "fast_gate_weakly_lower": bool(np.all(fast.I_path <= slow.I_path)),
            "same_first_step_gate_exposure_hazard": bool(
                slow.I_path[0] == fast.I_path[0]
                and slow.E_path[0] == fast.E_path[0]
                and slow.h_path[0] == fast.h_path[0]
            ),
            "same_hazard_while_both_open": bool(np.array_equal(
                slow.h_path[shared_open], fast.h_path[shared_open],
            )),
            "fast_hazard_zero_after_closure": bool(np.all(fast.h_path[3:] == 0.0)),
            "common_zero_tail_after_both_close": bool(
                np.all(slow_f.step_Lambda_path[after_both_closed] == 0.0)
                and np.all(fast_f.step_Lambda_path[after_both_closed] == 0.0)
            ),
        },
        "banked_survival": {
            "strict_hazard_reduction": fast_f.Lambda_total < slow_f.Lambda_total,
            "strict_survival_gain": float(fast_f.S_path[-1]) > float(slow_f.S_path[-1]),
            "strict_RMST_gain": fast_f.rmst > slow_f.rmst,
            "same_tail_ratio_identity": math.isclose(
                survival_ratio, banked_factor,
                rel_tol=config["numerical_contract"]["finite_float_rtol"], abs_tol=1e-15,
            ),
        },
        "persistent": {
            "persistent_remainder_one": int(persistent.P_path[-1]) == 1,
            "gate_open_at_horizon": bool(persistent.I_path[-1]),
            "analytic_nonclosure": summary["C_unit_persistent"]["closure_theorem_verdict"] == "no_closure_under_ordinary_remediation",
        },
    }
    if not all(all(bool(value) for value in group.values()) for group in checks.values()):
        raise RuntimeError(f"J2 scientific check failed: {checks}")
    return checks


def run():
    config = load_config()
    locked_analytic = _load_json(ANALYTIC_PATH)
    if locked_analytic != analytic_payload(config):
        raise RuntimeError("locked J2 analytic artifact mismatch")
    analytic = {row["cell_id"]: row for row in locked_analytic["classifications"]}
    if os.path.exists(OUTDIR):
        raise RuntimeError(f"retained output directory already exists: {OUTDIR}")

    temporary = tempfile.mkdtemp(prefix="m3j2-", dir=".")
    try:
        earned = []
        rows = []
        paths = []
        for cell in config["cells"]:
            result = _earn_cell(config, cell)
            dependence = cmd.exact_common_mode(
                result.intensity, cmd.spec_constant_u(1, 1, t_start=1),
            )
            earned.append((cell["cell_id"], result))
            rows.append(_result_row(config, cell, result, dependence, analytic[cell["cell_id"]]))
            paths.extend(_path_rows(cell["cell_id"], result))
        checks = _scientific_checks(config, earned, rows)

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
            handle.write("M3-J2 exact deterministic scalable-remediation evaluation\n")
            handle.write(f"config_sha256 {config['config_sha256']}\n")
            handle.write(f"analytic_sha256 {_hash_file(ANALYTIC_PATH)}\n")
            handle.write("n_unique_cells 3\n")
            handle.write("j2_evaluator_invocation_count 3\n")
            handle.write("inherited_i2_evaluator_invocation_count 3\n")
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
