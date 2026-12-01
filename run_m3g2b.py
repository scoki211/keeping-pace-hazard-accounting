"""M3-G2-B bounded exact deterministic survival-mass experiment.

Scientific paths come only from exposure_intensity.exact_intensity.  Independent
analytic certificates are generated before execution from locked specifications.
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

import absorption_dynamics as ad
import exact_g as ex
import exposure_intensity as ei
import exposure_replenishment as er
import survival_mass_certification as cert
import survival_mass_math as smm
import survival_mass_summary as sms
import time_varying_g as tv


CONFIG_PATH = "m3g2b_config_v1_0.json"
ANALYTIC_PATH = "m3g2b_analytic_certificates_v1_0.json"
OUTDIR = "survival_mass_m3g2b"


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


def load_config(path=CONFIG_PATH):
    with open(path) as fh:
        config = json.load(fh)
    actual = canonical_hash(config)
    if config.get("config_sha256") != actual:
        raise RuntimeError(f"locked config hash mismatch: {config.get('config_sha256')} != {actual}")
    if config["scientific_monte_carlo"] != "NO":
        raise RuntimeError("M3-G2-B authorizes no scientific Monte Carlo")
    inherited = {
        "alpha": ad.ALPHA,
        "barrier_quantile": ad.BARRIER_QUANTILE,
        "m0": ad.M0,
        "kappa": ad.KAPPA,
    }
    for name, expected in inherited.items():
        if config[name] != expected:
            raise RuntimeError(f"config {name} does not match inherited authority")
    ids = [cell["cell_id"] for cell in config["cells"]]
    if len(ids) != 14 or len(set(ids)) != len(ids):
        raise RuntimeError("locked design requires 14 unique cells")
    return config


def spec_from_dict(data):
    allowed = {
        "kind", "t_start", "constant", "degree", "bit_num", "bit_den",
        "power", "residual_scale",
    }
    if set(data) - allowed:
        raise ValueError(f"unknown schedule fields: {sorted(set(data) - allowed)}")
    return ei.IntensitySpec(**data)


def analytic_payload(config):
    """Independent prospective authority; consumes no scientific result."""
    return {
        "milestone": "M3-G2-B",
        "provenance": (
            "independent G1/G2-A analytic certification from locked infinite "
            "specifications; no finite scientific outputs"
        ),
        "config_sha256": config["config_sha256"],
        "epsilon_lambda": config["epsilon_lambda"],
        "critical_boundary_reference": {
            "power": 1,
            "classification": "divergent",
            "authority": "harmonic residual theorem; no G2-B scientific cell",
        },
        "certificates": [
            cert.certify_cell(cell, config) for cell in config["cells"]
        ],
    }


def write_analytic(path=ANALYTIC_PATH):
    config = load_config()
    payload = analytic_payload(config)
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")


def _rate_path(rate, start, horizon):
    if start == 1:
        segments = [(1, rate)]
    else:
        segments = [(1, 0.0), (start, rate)]
    return tv.logcap_path(segments, horizon)


def _arrivals(spec, horizon):
    if spec["kind"] == "steady":
        return er.a_steady(spec["start"], spec["rate"], horizon)
    if spec["kind"] == "finite_lump":
        return er.a_finite_lump(spec["count"], spec["time"], horizon)
    raise ValueError(f"unknown arrival schedule: {spec['kind']}")


def _paths(config, cell):
    horizon = config["horizon"]
    start = cell["rate_start"]
    logc = _rate_path(cell["g_post"], start, horizon)
    logq = _rate_path(cell["q_post"], start, horizon)
    return logc, logq, _arrivals(cell["arrivals"], horizon)


def _all_equal(arrays):
    first = arrays[0]
    return all(np.array_equal(first, other) for other in arrays[1:])


def _scientific_cell(config, cell, analytic):
    horizon = config["horizon"]
    cut = cell["cut"]
    logc, logq, arrivals = _paths(config, cell)
    result = ei.exact_intensity(
        logc,
        spec_from_dict(cell["schedule"]),
        logQ=logq,
        arrivals=arrivals,
        t_horizon=horizon,
    )
    summary = sms.summarize(result, cut, horizon)
    onset_h = cert.onset_hazard(
        config["alpha"], config["barrier_quantile"],
        config["onset_logC"], config["onset_logQ"],
    )
    actual_h = float(result.h_path[cut - 1])
    onset_ok = actual_h == onset_h

    family = cell["certificate_family"]
    if family == "finite_exposure":
        premise_ok = (
            result.base.first_persistent_dead_t > 0
            and result.n_trial == analytic["n_exposure"]
            and len({float(h) for h, e in zip(result.h_path, result.E_path) if e}) == 1
        )
        lambda_inf_lower = analytic["exact_lambda_infinity"]
        lambda_inf_upper = analytic["exact_lambda_infinity"]
        tail_inf_lower = max(0.0, lambda_inf_lower - summary.lambda_prefix)
        tail_inf_upper = tail_inf_lower
    else:
        post_open = all(int(x) == 1 for x in result.I_path[cut - 1:])
        premise_ok = onset_ok and post_open and result.base.hazard_reaches_one_t < 0
        tail_inf_lower = summary.lambda_interval + analytic["remainder_lower"]
        tail_inf_upper = summary.lambda_interval + analytic["remainder_upper"]
        lambda_inf_lower = summary.lambda_prefix + tail_inf_lower
        lambda_inf_upper = summary.lambda_prefix + tail_inf_upper

    s_lower, s_upper = smm.survival_interval(lambda_inf_lower, lambda_inf_upper)
    beta = config["alpha"] * (cell["q_post"] - cell["g_post"])
    eta = cert.exponential_rate(cell["schedule"])
    return result, {
        "cell_id": cell["cell_id"],
        "arm": cell["arm"],
        "cut_T": cut,
        "horizon_H": horizon,
        "g_post": cell["g_post"],
        "q_post": cell["q_post"],
        "alpha": config["alpha"],
        "arrival_spec": json.dumps(cell["arrivals"], sort_keys=True),
        "intensity_spec": json.dumps(cell["schedule"], sort_keys=True),
        "beta": beta,
        "eta": eta,
        "delta": "" if analytic["delta"] is None else analytic["delta"],
        "N_gate": result.n_gate,
        "N_trial_exact": str(result.n_trial),
        "Lambda_prefix": summary.lambda_prefix,
        "Lambda_interval_T_H": summary.lambda_interval,
        "Lambda_H": summary.lambda_horizon,
        "Lambda_prefix_exact": str(summary.lambda_prefix_exact),
        "Lambda_interval_T_H_exact": str(summary.lambda_interval_exact),
        "Lambda_H_exact": str(summary.lambda_horizon_exact),
        "S_T": summary.survival_at_cut,
        "S_H": summary.survival_at_horizon,
        "S_H_decimal": ei.survival_decimal(summary.lambda_horizon),
        "P_abs_H": result.p_abs,
        "RMST_H": result.rmst,
        "theorem_strength": analytic["theorem_strength"],
        "certificate_type": analytic["authority_type"],
        "analytic_class": analytic["analytic_class"],
        "analytic_tail_total_lower": analytic["tail_total_lower"],
        "analytic_tail_total_upper": analytic["tail_total_upper"],
        "certified_remainder_lower": analytic["remainder_lower"],
        "certified_remainder_upper": analytic["remainder_upper"],
        "certified_Lambda_infinity_lower": lambda_inf_lower,
        "certified_Lambda_infinity_upper": lambda_inf_upper,
        "terminal_S_lower_decimal": format(s_lower, ".17E"),
        "terminal_S_upper_decimal": format(s_upper, ".17E"),
        "onset_hazard_expected": onset_h,
        "onset_hazard_realized": actual_h,
        "premises_verified": premise_ok,
        "first_persistent_dead_t": result.base.first_persistent_dead_t,
        "finite_provenance": "inherited exact_intensity plus read-only summary",
        "infinite_provenance": "locked independent analytic certificate",
    }


def _arm_checks(config, results, rows):
    by_id = dict(results)
    row = {x["cell_id"]: x for x in rows}

    a2, a4 = by_id["A_load_2"], by_id["A_load_4"]
    cut_a = config["cells"][0]["cut"] - 1
    arm_a = {
        "base_exact": _all_equal([a2.base.h_path, a4.base.h_path])
        and _all_equal([a2.base.I_path, a4.base.I_path]),
        "load_ratio": 2,
        "step_mass_exact": np.array_equal(
            a4.step_Lambda_path[cut_a:], 2.0 * a2.step_Lambda_path[cut_a:],
        ),
        "same_delta": row["A_load_2"]["delta"] == row["A_load_4"]["delta"],
        "different_mass": row["A_load_4"]["Lambda_H"] > row["A_load_2"]["Lambda_H"],
    }

    be, bl = by_id["B_early_load"], by_id["B_late_load"]
    cut_b = row["B_early_load"]["cut_T"] - 1
    fields = [
        "logC", "C_path", "logQ", "Q_path", "M_path", "Mtot_path",
        "nret_path", "avail_path", "I_path", "h_path",
    ]
    base_tail_equal = all(np.array_equal(
        getattr(be.base, name)[cut_b:], getattr(bl.base, name)[cut_b:],
    ) for name in fields)
    aggregate_tail_equal = (
        be.L_path[cut_b:] == bl.L_path[cut_b:]
        and be.E_path[cut_b:] == bl.E_path[cut_b:]
        and np.array_equal(be.step_Lambda_path[cut_b:], bl.step_Lambda_path[cut_b:])
    )
    predicted_ratio = smm.same_tail_ratio(
        row["B_early_load"]["Lambda_prefix"], row["B_late_load"]["Lambda_prefix"],
    )
    observed_ratio = row["B_early_load"]["S_H"] / row["B_late_load"]["S_H"]
    arm_b = {
        "base_tail_exact": base_tail_equal,
        "aggregate_tail_exact": aggregate_tail_equal,
        "predicted_survival_ratio": predicted_ratio,
        "observed_survival_ratio": observed_ratio,
        "ratio_matches": math.isclose(predicted_ratio, observed_ratio, rel_tol=2e-14, abs_tol=0.0),
    }

    crows = sorted((x for x in rows if x["arm"] == "C"), key=lambda x: x["delta"], reverse=True)
    arm_c = {
        "all_certified": all(x["premises_verified"] for x in crows),
        "deltas_descending": all(crows[i]["delta"] > crows[i + 1]["delta"]
                                 for i in range(len(crows) - 1)),
        "tail_mass_increases": all(crows[i]["certified_Lambda_infinity_lower"]
                                   < crows[i + 1]["certified_Lambda_infinity_lower"]
                                   for i in range(len(crows) - 1)),
    }

    drows = sorted((x for x in rows if x["arm"] == "D"), key=lambda x: x["cell_id"])
    arm_d = {
        "all_convergent": all(x["analytic_class"] == "convergent" for x in drows),
        "finite_mass_ordered": all(drows[i]["Lambda_H"] < drows[i + 1]["Lambda_H"]
                                   for i in range(len(drows) - 1)),
        "certified": all(x["premises_verified"] for x in drows),
    }

    e2, e3 = row["E_critical_2"], row["E_critical_3"]
    arm_e = {
        "both_convergent": e2["analytic_class"] == e3["analytic_class"] == "convergent",
        "smaller_power_more_finite_mass": e2["Lambda_H"] > e3["Lambda_H"],
        "smaller_power_more_certified_tail": (
            e2["certified_Lambda_infinity_lower"] > e3["certified_Lambda_infinity_upper"]
        ),
        "premises_verified": e2["premises_verified"] and e3["premises_verified"],
    }

    fc, fd = by_id["F_continuous"], by_id["F_delayed"]
    fcr, fdr = row["F_continuous"], row["F_delayed"]
    arm_f = {
        "equal_exposure_count": fc.n_trial == fd.n_trial,
        "equal_Lambda_infinity": fc.Lambda_total == fd.Lambda_total,
        "equal_terminal_survival": fc.S_path[-1] == fd.S_path[-1],
        "survival_paths_differ": not np.array_equal(fc.S_path, fd.S_path),
        "delayed_RMST_higher": fdr["RMST_H"] > fcr["RMST_H"],
        "both_closed": fc.base.first_persistent_dead_t > 0 and fd.base.first_persistent_dead_t > 0,
    }
    checks = {"A": arm_a, "B": arm_b, "C": arm_c, "D": arm_d, "E": arm_e, "F": arm_f}
    # NumPy comparisons return np.bool_, which carries the right truth value but is
    # not accepted by the standard-library JSON encoder.  Normalize NumPy scalars
    # only at this reporting boundary; scientific arrays and numeric results remain
    # untouched.
    checks = {
        arm: {
            name: value.item() if isinstance(value, np.generic) else value
            for name, value in values.items()
        }
        for arm, values in checks.items()
    }
    if not all(all(bool(value) for value in values.values()
                   if not isinstance(value, (int, float)) or isinstance(value, bool))
               for values in checks.values()):
        raise RuntimeError("one or more arm conformance checks failed")
    return checks


def run():
    config = load_config()
    with open(ANALYTIC_PATH) as fh:
        locked = json.load(fh)
    recomputed = analytic_payload(config)
    if locked != recomputed:
        raise RuntimeError("locked analytic artifact mismatch")
    analytic_by_id = {x["cell_id"]: x for x in locked["certificates"]}
    if os.path.exists(OUTDIR):
        raise RuntimeError(f"retained output directory already exists: {OUTDIR}")

    tmp = tempfile.mkdtemp(prefix="m3g2b-", dir=".")
    try:
        shutil.copyfile(CONFIG_PATH, os.path.join(tmp, "config.json"))
        shutil.copyfile(ANALYTIC_PATH, os.path.join(tmp, "analytic_certificates.json"))
        evaluated = [
            _scientific_cell(config, cell, analytic_by_id[cell["cell_id"]])
            for cell in config["cells"]
        ]
        results = [(cell["cell_id"], result) for cell, (result, _) in zip(config["cells"], evaluated)]
        rows = [row for _, row in evaluated]
        if not all(row["premises_verified"] for row in rows):
            raise RuntimeError("a locked theorem premise failed")
        checks = _arm_checks(config, results, rows)

        result_path = os.path.join(tmp, "results.csv")
        with open(result_path, "w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        with open(os.path.join(tmp, "arm_checks.json"), "w") as fh:
            json.dump(checks, fh, indent=2, sort_keys=True)
            fh.write("\n")

        names = ["analytic_certificates.json", "arm_checks.json", "config.json", "results.csv"]
        with open(os.path.join(tmp, "manifest.txt"), "w") as fh:
            fh.write("M3-G2-B exact deterministic survival-mass evaluation\n")
            fh.write(f"config_sha256 {config['config_sha256']}\n")
            fh.write(f"analytic_sha256 {_hash_file(ANALYTIC_PATH)}\n")
            fh.write(f"n_cells {len(rows)}\n")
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
