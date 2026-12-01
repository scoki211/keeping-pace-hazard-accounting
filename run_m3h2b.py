"""Locked bounded deterministic M3-H2-B runner.

The runner earns each distinct F2 source first, then passes that earned object to
the H2 transform.  Analytic classifications are independently locked before the
scientific run and are joined only at the final reporting stage.
"""

import argparse
import csv
import hashlib
import json
import math
import os
import shutil
import tempfile

import numpy as np

import common_mode_certification as cmc
import common_mode_dependence as cmd
import exposure_intensity as ei
import exposure_replenishment as er
import time_varying_g as tv


CONFIG_PATH = "m3h2b_config_v1_0.json"
ANALYTIC_PATH = "m3h2b_analytic_classification_v1_0.json"
F2_CONFIG_PATH = "m3f2_config_v1_0.json"
OUTDIR = "common_mode_dependence_m3h2b"


def canonical_hash(payload):
    value = dict(payload)
    value.pop("config_sha256", None)
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def _hash_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path):
    with open(path) as fh:
        return json.load(fh)


def load_config(path=CONFIG_PATH):
    config = _load_json(path)
    actual = canonical_hash(config)
    if config.get("config_sha256") != actual:
        raise RuntimeError(f"locked H2 config hash mismatch: {config.get('config_sha256')} != {actual}")
    if config["scientific_monte_carlo"] != "NO" or len(config["cells"]) != 7:
        raise RuntimeError("H2-B requires seven deterministic cells and no Monte Carlo")
    ids = [cell["cell_id"] for cell in config["cells"]]
    if len(set(ids)) != 7:
        raise RuntimeError("H2-B cell IDs must be unique")
    if _hash_file(config["inherited_f2_config"]) != config["inherited_f2_config_sha256"]:
        raise RuntimeError("inherited F2 config file hash mismatch")
    f2_config = _load_json(config["inherited_f2_config"])
    if canonical_hash(f2_config) != config["inherited_f2_payload_sha256"]:
        raise RuntimeError("inherited F2 config payload hash mismatch")
    if config["horizon"] != f2_config["horizon"] or config["t_start"] != f2_config["t_start"]:
        raise RuntimeError("H2 horizon/onset must reuse inherited F2 authority")
    return config, f2_config


def intensity_spec(data):
    allowed = {"kind", "t_start", "constant", "degree", "bit_num", "bit_den", "power", "residual_scale"}
    if set(data) - allowed:
        raise ValueError("unknown intensity fields")
    return ei.IntensitySpec(**data)


def dependence_spec(data):
    allowed = {"kind", "t_start", "numerator", "denominator", "rate_num", "rate_den"}
    if set(data) - allowed:
        raise ValueError("unknown dependence fields")
    return cmd.DependenceSpec(**data)


def _f2_cell_map(f2_config):
    return {cell["cell_id"]: cell for cell in f2_config["cells"]}


def analytic_payload(config, f2_config):
    inherited = _f2_cell_map(f2_config)
    rows = []
    for cell in config["cells"]:
        f2_cell = inherited[cell["inherited_f2_cell"]]
        classification = cmc.classify_common_mode(
            dependence_spec(cell["dependence"]),
            intensity_spec(f2_cell["schedule"]),
            f2_config["alpha"], f2_cell["g_post"], f2_cell["q_post"],
            config["gate_assumption"], config["regularity_assumption"],
        )
        rows.append({
            "cell_id": cell["cell_id"],
            "inherited_f2_cell": cell["inherited_f2_cell"],
            "dependence": cell["dependence"],
            "theorem_strength": cell["theorem_strength"],
            "premises": cell["premises"],
            **classification,
        })
    return {
        "milestone": "M3-H2-B",
        "provenance": "independent H1/H2-A theorem classifier; no finite scientific outputs",
        "config_sha256": config["config_sha256"],
        "classifications": rows,
    }


def write_analytic(path=ANALYTIC_PATH):
    config, f2_config = load_config()
    payload = analytic_payload(config, f2_config)
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")


def _paths(f2_config, cell):
    horizon = f2_config["horizon"]
    onset = f2_config["t_start"]
    logc = tv.logcap_path([(1, f2_config["prehistory_g"]), (onset, cell["g_post"])], horizon)
    logq = tv.logcap_path([(1, 0.0), (onset, cell["q_post"])], horizon)
    arrivals = er.a_steady(onset, f2_config["arrivals"]["rate"], horizon)
    return logc, logq, arrivals


def _earn_f2(f2_config, cell):
    logc, logq, arrivals = _paths(f2_config, cell)
    return ei.exact_intensity(
        logc, intensity_spec(cell["schedule"]), logQ=logq,
        arrivals=arrivals, t_horizon=f2_config["horizon"],
    )


def _scientific_row(config, cell, source, result, analytic):
    onset_index = config["t_start"] - 1
    post_open = all(int(x) == 1 for x in source.I_path[onset_index:])
    unsaturated = all(float(h) < 1.0 for h in source.h_path[onset_index:] if h > 0.0)
    account_ok = math.isclose(
        result.Lambda_total, result.common_total + result.idio_total,
        rel_tol=config["finite_account_rtol"], abs_tol=1e-15,
    )
    return {
        "cell_id": cell["cell_id"],
        "arms": json.dumps(cell["arms"]),
        "inherited_f2_cell": cell["inherited_f2_cell"],
        "dependence_spec": json.dumps(cell["dependence"], sort_keys=True),
        "dependence_kind": analytic["dependence_kind"],
        "beta": analytic["beta"],
        "eta": analytic["eta"],
        "xi": analytic["xi"],
        "horizon": config["horizon"],
        "t_start": config["t_start"],
        "N_gate": source.n_gate,
        "N_trial_exact": str(source.n_trial),
        "max_E_exact": str(max(source.E_path)),
        "common_Lambda_H": result.common_total,
        "idio_Lambda_H": result.idio_total,
        "Lambda_H": result.Lambda_total,
        "log_S_H": -result.Lambda_total,
        "S_H": float(result.S_path[-1]),
        "S_H_decimal": cmd.survival_decimal(result.Lambda_total),
        "P_abs_H": result.p_abs,
        "RMST_H": result.rmst,
        "analytic_class": analytic["classification"],
        "analytic_reason": analytic["reason"],
        "theorem_strength": cell["theorem_strength"],
        "endpoint_status": analytic["endpoint_status"],
        "equality_status": analytic["equality_status"],
        "post_onset_gate_open": post_open,
        "unsaturated_hazard": unsaturated,
        "fixed_marginal_verified": result.fixed_marginal_verified,
        "accounts_reconstruct": account_ok,
        "independence_delegated": result.independence_delegated,
        "finite_provenance": "earned ExactIntensityResult then exact_common_mode",
        "infinite_provenance": "locked independent H1/H2-A classification",
        "terminal_tail_authority": "phase_only",
    }


def _arm_checks(config, results, rows):
    by_id = dict(results)
    row = {item["cell_id"]: item for item in rows}
    a1 = by_id["A1_independence_convergent"]
    a2 = by_id["A2_D1_independence_stress"]
    partial = by_id["C1_D2_partial_half"]
    perfect = by_id["B1_D3_perfect_common"]
    e_cells = [by_id[name] for name in (
        "E1_increasing_below", "E2_increasing_equality", "E3_increasing_above",
    )]
    source_e = a2.source
    post = config["t_start"] - 1
    ordinary = np.asarray([
        i for i, (h, e) in enumerate(zip(source_e.h_path, source_e.E_path))
        if i >= post and 0.0 < h < 1.0 and e > 1
    ], dtype=int)
    inherited_fields = [
        "base", "L_path", "E_path", "N_gate_path", "N_trial_path",
        "step_Lambda_path", "Lambda_path", "S_path", "Lambda_total", "p_abs", "rmst",
    ]

    def exact_inherited(result):
        src = result.source
        return (
            result.step_Lambda_path is src.step_Lambda_path
            and result.Lambda_path is src.Lambda_path
            and result.S_path is src.S_path
            and result.Lambda_total == src.Lambda_total
            and result.p_abs == src.p_abs
            and result.rmst == src.rmst
            and all(getattr(result.source, name) is getattr(src, name) or getattr(result.source, name) == getattr(src, name)
                    for name in inherited_fields if name not in {"base", "step_Lambda_path", "Lambda_path", "S_path"})
        )

    shared_results = [a2, partial, perfect, *e_cells]
    shared_h_e = all(
        item.source is source_e
        and item.source.E_path == source_e.E_path
        and np.array_equal(item.source.h_path, source_e.h_path)
        for item in shared_results
    )
    ordering = (
        ordinary.size > 0
        and np.all(perfect.step_Lambda_path[ordinary] < partial.step_Lambda_path[ordinary])
        and np.all(partial.step_Lambda_path[ordinary] < a2.step_Lambda_path[ordinary])
    )
    phase_map = {key: row[key]["analytic_class"] for key in row}
    checks = {
        "source_authority": {
            "h2_sources_are_earned_f2": all(isinstance(item.source, ei.ExactIntensityResult) for item in by_id.values()),
            "shared_freeze_E_h_E_exact": shared_h_e,
        },
        "independence_null": {
            "A1_exact_delegation": a1.independence_delegated and exact_inherited(a1),
            "A2_exact_delegation": a2.independence_delegated and exact_inherited(a2),
        },
        "fixed_marginal": {
            "all_cells_exact": all(item.fixed_marginal_verified for item in by_id.values()),
        },
        "endpoint_ordering": {
            "strict_on_ordinary_multitrial_steps": ordering,
            "ordinary_step_count": int(ordinary.size),
        },
        "accounts": {
            "all_reconstruct": all(row[key]["accounts_reconstruct"] for key in row),
        },
        "architecture_reversal": {
            "independence_divergent": phase_map["A2_D1_independence_stress"] == "divergent",
            "partial_divergent": phase_map["C1_D2_partial_half"] == "divergent",
            "perfect_common_convergent": phase_map["B1_D3_perfect_common"] == "convergent",
        },
        "moving_boundary": {
            "below_divergent": phase_map["E1_increasing_below"] == "divergent",
            "equality_divergent": phase_map["E2_increasing_equality"] == "divergent",
            "above_convergent": phase_map["E3_increasing_above"] == "convergent",
        },
    }
    if not all(all(bool(value) for name, value in group.items() if name != "ordinary_step_count")
               for group in checks.values()):
        raise RuntimeError(f"H2 arm check failed: {checks}")
    # NumPy comparisons can return np.bool_, which has the correct scientific
    # truth value but is not JSON serializable.  Normalize scalars only at this
    # reporting boundary; evaluator arrays and estimands remain untouched.
    return {
        group: {
            name: value.item() if isinstance(value, np.generic) else value
            for name, value in values.items()
        }
        for group, values in checks.items()
    }


def run():
    config, f2_config = load_config()
    locked_analytic = _load_json(ANALYTIC_PATH)
    if locked_analytic != analytic_payload(config, f2_config):
        raise RuntimeError("locked analytic artifact mismatch")
    analytic = {row["cell_id"]: row for row in locked_analytic["classifications"]}
    inherited = _f2_cell_map(f2_config)
    if os.path.exists(OUTDIR):
        raise RuntimeError(f"retained output directory already exists: {OUTDIR}")

    tmp = tempfile.mkdtemp(prefix="m3h2b-", dir=".")
    try:
        sources = {
            source_id: _earn_f2(f2_config, inherited[source_id])
            for source_id in sorted({cell["inherited_f2_cell"] for cell in config["cells"]})
        }
        results = []
        rows = []
        for cell in config["cells"]:
            result = cmd.exact_common_mode(
                sources[cell["inherited_f2_cell"]], dependence_spec(cell["dependence"]),
            )
            results.append((cell["cell_id"], result))
            rows.append(_scientific_row(config, cell, result.source, result, analytic[cell["cell_id"]]))
        checks = _arm_checks(config, results, rows)

        shutil.copyfile(CONFIG_PATH, os.path.join(tmp, "config.json"))
        shutil.copyfile(ANALYTIC_PATH, os.path.join(tmp, "analytic_classification.json"))
        with open(os.path.join(tmp, "results.csv"), "w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        with open(os.path.join(tmp, "arm_checks.json"), "w") as fh:
            json.dump(checks, fh, indent=2, sort_keys=True)
            fh.write("\n")
        names = ["analytic_classification.json", "arm_checks.json", "config.json", "results.csv"]
        with open(os.path.join(tmp, "manifest.txt"), "w") as fh:
            fh.write("M3-H2-B exact deterministic common-mode dependence evaluation\n")
            fh.write(f"config_sha256 {config['config_sha256']}\n")
            fh.write(f"analytic_sha256 {_hash_file(ANALYTIC_PATH)}\n")
            fh.write("n_cells 7\n")
            fh.write("f2_evaluator_invocation_count 2\n")
            fh.write("h2_evaluator_invocation_count 7\n")
            fh.write("scientific_execution_count 1\n")
            fh.write("scientific_monte_carlo NO\n")
            for name in names:
                fh.write(f"{_hash_file(os.path.join(tmp, name))}  {name}\n")
        os.replace(tmp, OUTDIR)
        tmp = None
    finally:
        if tmp is not None and os.path.isdir(tmp):
            shutil.rmtree(tmp)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-analytic", action="store_true")
    args = parser.parse_args()
    if args.write_analytic:
        write_analytic()
    else:
        run()


if __name__ == "__main__":
    main()
