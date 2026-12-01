"""Materialize retained H2-B dependence paths from locked exact authority."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import common_mode_dependence as cm
import run_m3h2b as h2

FAMILY = "common_mode_dependence_m3h2b"
SELECTION = {
    "A2_D1_independence_stress": ("fixed_share", "Independent, u = 1"),
    "C1_D2_partial_half": ("fixed_share", "Half idiosyncratic, u = 1/2"),
    "B1_D3_perfect_common": ("fixed_share", "Perfect common, u = 0"),
    "E1_increasing_below": ("declining_share", "xi = ln(2)/200"),
    "E2_increasing_equality": ("declining_share", "xi = ln(2)/100"),
    "E3_increasing_above": ("declining_share", "xi = ln(2)/50"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(actual, expected, message):
    require(np.allclose(actual, expected, rtol=1e-12, atol=1e-15), message)


def read_json(path):
    return json.loads(path.read_text())


def read_csv(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def manifest_check(root, folder, names):
    manifest = (root / folder / "manifest.txt").read_text()
    for name in names:
        match = re.search(r"^([a-f0-9]{64})  " + re.escape(name) + r"$", manifest, re.M)
        require(match is not None, f"Missing manifest authority: {folder}/{name}")
        require(hashlib.sha256((root / folder / name).read_bytes()).hexdigest() == match[1],
                f"Retained hash mismatch: {folder}/{name}")


def unique(items, key, value):
    selected = [r for r in items if r[key] == value]
    require(len(selected) == 1, f"Missing/duplicate {key}: {value}")
    return selected[0]


def materialize(root):
    manifest_check(root, FAMILY, ["config.json", "analytic_classification.json", "results.csv", "arm_checks.json"])
    config = read_json(root / "m3h2b_config_v1_0.json")
    require(config == read_json(root / FAMILY / "config.json"), "H2 locked config copies differ")
    require(h2.canonical_hash(config) == config["config_sha256"], "H2 canonical digest mismatch")
    require(config["scientific_monte_carlo"] == "NO", "Non-deterministic authority")
    fpath = root / config["inherited_f2_config"]
    require(hashlib.sha256(fpath.read_bytes()).hexdigest() == config["inherited_f2_config_sha256"], "F2 file digest mismatch")
    f2 = read_json(fpath)
    require(h2.canonical_hash(f2) == config["inherited_f2_payload_sha256"], "F2 canonical digest mismatch")
    require(config["horizon"] == f2["horizon"] and config["t_start"] == f2["t_start"], "Horizon/onset mismatch")
    analytic = read_json(root / "m3h2b_analytic_classification_v1_0.json")
    require(analytic == read_json(root / FAMILY / "analytic_classification.json"), "Analytic copies differ")
    require(h2.analytic_payload(config, f2) == analytic, "Independent analytic authority does not reproduce")
    retained = read_csv(root / FAMILY / "results.csv")
    cells = [unique(config["cells"], "cell_id", sid) for sid in SELECTION]
    require(all(c["inherited_f2_cell"] == "freeze_E" for c in cells), "Nonmatched inherited source")
    inherited = unique(f2["cells"], "cell_id", "freeze_E")
    manifest_check(root, "nonbinary_exposure_m3f2", ["config.json", "results.csv"])
    require(f2 == read_json(root / "nonbinary_exposure_m3f2/config.json"), "F2 config copies differ")
    source = h2._earn_f2(f2, inherited)
    f2_retained = unique(read_csv(root / "nonbinary_exposure_m3f2/results.csv"), "cell_id", "freeze_E")
    close(source.Lambda_total, float(f2_retained["Lambda_T"]), "Inherited F2 endpoint mismatch")
    close(source.rmst, float(f2_retained["RMST"]), "Inherited F2 RMST mismatch")
    require(source.n_trial == int(f2_retained["N_trial_total_exact"]), "Inherited F2 exposure count mismatch")
    horizon, onset = config["horizon"], config["t_start"]
    close(source.Lambda_total - source.Lambda_path[onset - 2], float(f2_retained["Lambda_post"]),
          "Inherited F2 post-onset mismatch")
    results, rows = {}, []
    for cell in cells:
        sid = cell["cell_id"]
        result = cm.exact_common_mode(source, h2.dependence_spec(cell["dependence"]))
        r = unique(retained, "cell_id", sid)
        authority = unique(analytic["classifications"], "cell_id", sid)
        require(int(r["horizon"]) == horizon and int(r["t_start"]) == onset == cell["dependence"]["t_start"],
                "Retained onset/horizon mismatch")
        require(r["inherited_f2_cell"] == "freeze_E" and json.loads(r["dependence_spec"]) == cell["dependence"],
                "Retained specification mismatch")
        for field in ("post_onset_gate_open", "unsaturated_hazard", "fixed_marginal_verified", "accounts_reconstruct"):
            require(r[field] == "True", f"Retained premise not verified: {field}")
        require(result.fixed_marginal_verified and r["analytic_class"] == authority["classification"], "Marginal/class mismatch")
        require(int(r["N_trial_exact"]) == source.n_trial and int(r["N_gate"]) == source.n_gate and
                int(r["max_E_exact"]) == max(source.E_path), "Retained exposure count mismatch")
        for field, value in [("Lambda_H", result.Lambda_total), ("common_Lambda_H", result.common_total),
                             ("idio_Lambda_H", result.idio_total), ("S_H", result.S_path[-1]),
                             ("P_abs_H", result.p_abs), ("RMST_H", result.rmst)]:
            close(value, float(r[field]), f"Retained endpoint mismatch: {sid}/{field}")
        for field in ("beta", "eta", "xi"):
            close(authority[field], float(r[field]), f"Retained rate mismatch: {sid}/{field}")
        for field in ("h_path", "E_path"):
            require(np.array_equal(getattr(result.source, field), getattr(source, field)), f"Unmatched {field}")
        require(all(u == 1 for u in result.u_path[:onset - 1]), "Unmatched prehistory")
        if cell["dependence"]["kind"] == "dyadic_staircase_u":
            require(result.u_path[onset - 1] == 1 and cell["dependence"]["rate_num"] == 1,
                    "Unmatched initial share/normalization")
        close(result.step_Lambda_path, result.step_common_path + result.step_idio_path, "Step accounts fail")
        close(result.Lambda_path, np.cumsum(result.step_Lambda_path), "Total cumulative identity fails")
        close(result.Lambda_path, result.common_Lambda_path + result.idio_Lambda_path, "Cumulative accounts fail")
        post_steps = np.where(np.arange(1, horizon + 1) >= onset, result.step_Lambda_path, 0.0)
        post_cumulative = np.cumsum(post_steps)
        prefix = result.Lambda_path[onset - 2]
        close(result.Lambda_path[onset - 1:] - prefix, post_cumulative[onset - 1:], "Post/total conventions fail")
        require((source.h_path[onset - 1:] > 0).all() and (source.h_path[onset - 1:] < 1).all(), "Unsaturated exposure premise fails")
        require(all(e > 0 for e in source.E_path[onset - 1:]), "Post-onset exposure closed")
        results[sid] = result
        for i in range(horizon):
            u = result.u_path[i]
            rows.append(dict(scenario_id=sid, dependence_label=SELECTION[sid][1], comparison_family=SELECTION[sid][0],
                step=i + 1, steps_since_exposure_onset=i + 1 - onset, exposure_onset_step=onset,
                is_post_onset=i + 1 >= onset, encounter_hazard_h=float(source.h_path[i]), realized_exposure_E=source.E_path[i],
                idiosyncratic_share_u=float(u), u_numerator=u.numerator, u_denominator=u.denominator,
                common_shock_probability_c=float(result.c_path[i]), conditional_idiosyncratic_probability_p=float(result.p_path[i]),
                common_step_log_hazard=float(result.step_common_path[i]), idiosyncratic_step_log_hazard=float(result.step_idio_path[i]),
                step_log_hazard_lambda=float(result.step_Lambda_path[i]), cumulative_log_hazard_total=float(result.Lambda_path[i]),
                cumulative_log_hazard_post_onset=float(post_cumulative[i]), cumulative_log_hazard_pre_onset=float(prefix),
                common_cumulative_log_hazard=float(result.common_Lambda_path[i]),
                idiosyncratic_cumulative_log_hazard=float(result.idio_Lambda_path[i]),
                beta=authority["beta"], eta=authority["eta"], xi=authority["xi"], g_post=inherited["g_post"],
                q_post=inherited["q_post"], alpha=f2["alpha"], horizon=horizon,
                dependence_spec=json.dumps(cell["dependence"], sort_keys=True, separators=(",", ":")),
                analytic_class=authority["classification"], equality_status=authority["equality_status"],
                source_artifact=f"{FAMILY}/results.csv", source_config="m3h2b_config_v1_0.json",
                source_f2_config=config["inherited_f2_config"], source_classification="m3h2b_analytic_classification_v1_0.json",
                path_status="deterministic_materialization"))
    for row in rows:
        require(all(np.isfinite(v) for v in row.values() if isinstance(v, float)), "Non-finite CSV value")
        require(row["step_log_hazard_lambda"] >= 0, "Negative step hazard")
    require(len({(r["scenario_id"], r["step"]) for r in rows}) == len(rows), "Duplicate trajectory steps")
    return rows, results


def build(root, output):
    require(output.suffix == ".csv" and not output.name.startswith(("figure2", "figure3")), "Unsafe output filename")
    require(not output.resolve().is_relative_to(root.resolve()) or
            output.resolve().is_relative_to((root / "manuscript_figure_data").resolve()), "Scientific source output prohibited")
    rows, results = materialize(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows({k: format(v, ".17g") if isinstance(v, float) else v for k, v in r.items()} for r in rows)
    print(f"PASS: {len(rows)} rows; primary matched exactly; declining-share comparison qualifies")
    for sid, result in results.items():
        post = rows[next(i for i, r in enumerate(rows) if r["scenario_id"] == sid) + len(result.u_path) - 1]
        print(sid, "total", repr(result.Lambda_total), "post_onset", repr(post["cumulative_log_hazard_post_onset"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "manuscript_figure_data/figure4_dependence.csv")
    args = parser.parse_args()
    build(args.repo_root.resolve(), args.output)


if __name__ == "__main__":
    main()
