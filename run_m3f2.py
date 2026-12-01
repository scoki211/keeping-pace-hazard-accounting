"""M3-F2 bounded exact deterministic scientific execution.

The locked configuration supplies only primitive paths and mathematical schedule
specifications.  Scientific results come from exposure_intensity.exact_intensity.
Analytic labels come independently from exposure_intensity.classify_asymptotic and
are checked against a separately locked prospective artifact.
"""

import argparse
import csv
import hashlib
import json
import math
import os
import shutil
import tempfile

import absorption_dynamics as ad
import exposure_intensity as ei
import exposure_replenishment as er
import time_varying_g as tv


CONFIG_PATH = "m3f2_config_v1_0.json"
ANALYTIC_PATH = "m3f2_analytic_classification_v1_0.json"
OUTDIR = "nonbinary_exposure_m3f2"


def canonical_hash(payload):
    value = dict(payload)
    value.pop("config_sha256", None)
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def load_config(path=CONFIG_PATH):
    with open(path) as fh:
        config = json.load(fh)
    actual = canonical_hash(config)
    if config.get("config_sha256") != actual:
        raise RuntimeError("locked config hash mismatch: %s != %s" % (
            config.get("config_sha256"), actual,
        ))
    if config["scientific_monte_carlo"] != "NO":
        raise RuntimeError("M3-F2 authorizes no scientific Monte Carlo")
    return config


def spec_from_dict(data):
    allowed = {
        "kind", "t_start", "constant", "degree", "bit_num", "bit_den",
        "power", "residual_scale",
    }
    if set(data) - allowed:
        raise ValueError("unknown schedule fields: %s" % sorted(set(data) - allowed))
    return ei.IntensitySpec(**data)


def analytic_rows(config):
    rows = []
    for cell in config["cells"]:
        spec = spec_from_dict(cell["schedule"])
        result = ei.classify_asymptotic(
            spec, config["alpha"], cell["g_post"], cell["q_post"],
            config["gate_assumption"],
        )
        rows.append({"cell_id": cell["cell_id"], **result})
    return rows


def analytic_payload(config):
    return {
        "milestone": "M3-F2",
        "provenance": "independent M3-F1 theorem classifier; no finite scientific outputs",
        "config_sha256": config["config_sha256"],
        "classifications": analytic_rows(config),
    }


def write_analytic(path=ANALYTIC_PATH):
    config = load_config()
    payload = analytic_payload(config)
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")


def _paths(config, cell):
    horizon = config["horizon"]
    t0 = config["t_start"]
    logC = tv.logcap_path([
        (1, config["prehistory_g"]),
        (t0, cell["g_post"]),
    ], horizon)
    logQ = tv.logcap_path([(1, 0.0), (t0, cell["q_post"])], horizon)
    arrivals = er.a_steady(t0, config["arrivals"]["rate"], horizon)
    return logC, logQ, arrivals


def _scientific_row(config, cell, analytic):
    horizon = config["horizon"]
    t0 = config["t_start"]
    spec = spec_from_dict(cell["schedule"])
    logC, logQ, arrivals = _paths(config, cell)
    result = ei.exact_intensity(
        logC, spec, logQ=logQ, arrivals=arrivals, t_horizon=horizon,
    )
    post = t0 - 1
    if not all(int(x) == 1 for x in result.I_path[post:]):
        raise RuntimeError("locked eventually-open gate assumption failed for %s" % cell["cell_id"])
    pre_lam = float(result.Lambda_path[post - 1]) if post else 0.0
    post_lam = result.Lambda_total - pre_lam
    post_survival = math.exp(-post_lam) if math.isfinite(post_lam) else 0.0
    beta = config["alpha"] * (cell["q_post"] - cell["g_post"])
    if not math.isclose(beta, config["beta_target"], rel_tol=0.0, abs_tol=1e-18):
        raise RuntimeError("matched beta failed for %s" % cell["cell_id"])
    if analytic["cell_id"] != cell["cell_id"]:
        raise RuntimeError("analytic/scientific cell ordering mismatch")
    return {
        "cell_id": cell["cell_id"],
        "slice": cell["slice"],
        "schedule_kind": spec.kind,
        "schedule_parameters": json.dumps(cell["schedule"], sort_keys=True),
        "g_post": cell["g_post"],
        "q_post": cell["q_post"],
        "alpha": config["alpha"],
        "beta": beta,
        "eta": analytic["eta"],
        "horizon": horizon,
        "t_start": t0,
        "N_gate_total": result.n_gate,
        "N_gate_post": int(result.N_gate_path[-1] - result.N_gate_path[post - 1]),
        "N_trial_total_exact": str(result.n_trial),
        "N_trial_post_exact": str(result.N_trial_path[-1] - result.N_trial_path[post - 1]),
        "Lambda_T": result.Lambda_total,
        "Lambda_post": post_lam,
        "log_S_T": -result.Lambda_total,
        "S_T": float(result.S_path[-1]),
        "S_T_decimal": ei.survival_decimal(result.Lambda_total),
        "P_abs_T": result.p_abs,
        "S_post_conditional": post_survival,
        "S_post_conditional_decimal": ei.survival_decimal(post_lam),
        "P_abs_post_conditional": 1.0 - post_survival,
        "RMST": result.rmst,
        "max_L_exact": str(max(result.L_path)),
        "max_E_exact": str(max(result.E_path)),
        "available_at_start": int(result.base.avail_path[post]),
        "available_at_end": int(result.base.avail_path[-1]),
        "first_persistent_dead_t": result.base.first_persistent_dead_t,
        "hazard_reaches_one_t": result.base.hazard_reaches_one_t,
        "gate_assumption_verified": True,
        "analytic_class": analytic["classification"],
        "analytic_reason": analytic["reason"],
        "finite_horizon_provenance": "exact_intensity aggregate evaluator",
        "asymptotic_provenance": "locked independent analytic classification",
    }


def _hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run():
    config = load_config()
    with open(ANALYTIC_PATH) as fh:
        locked_analytic = json.load(fh)
    recomputed = analytic_payload(config)
    if locked_analytic != recomputed:
        raise RuntimeError("locked analytic artifact does not match independent classifier")
    analytic_by_id = {x["cell_id"]: x for x in locked_analytic["classifications"]}

    if os.path.exists(OUTDIR):
        raise RuntimeError("retained output directory already exists: %s" % OUTDIR)
    tmp = tempfile.mkdtemp(prefix="m3f2-", dir=".")
    try:
        shutil.copyfile(CONFIG_PATH, os.path.join(tmp, "config.json"))
        shutil.copyfile(ANALYTIC_PATH, os.path.join(tmp, "analytic_classification.json"))
        rows = [
            _scientific_row(config, cell, analytic_by_id[cell["cell_id"]])
            for cell in config["cells"]
        ]
        result_path = os.path.join(tmp, "results.csv")
        with open(result_path, "w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        names = ["analytic_classification.json", "config.json", "results.csv"]
        manifest_path = os.path.join(tmp, "manifest.txt")
        with open(manifest_path, "w") as fh:
            fh.write("M3-F2 exact nonbinary exposure-intensity evaluation\n")
            fh.write("config_sha256 %s\n" % config["config_sha256"])
            fh.write("n_cells %d\n" % len(rows))
            fh.write("scientific_monte_carlo NO\n")
            for name in names:
                fh.write("%s  %s\n" % (_hash_file(os.path.join(tmp, name)), name))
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
