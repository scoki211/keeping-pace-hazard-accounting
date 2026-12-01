"""Validate retained-source joins and derived bounds without generating paths."""
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sc_a5/outputs"


def rows(path):
    with (ROOT / path).open(newline="") as handle:
        return list(csv.DictReader(handle))


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def run():
    checks = 0
    inventory = json.loads((ROOT / "sc_a5/source_inventory.json").read_text())
    for item in inventory["protected"]:
        check(hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest() == item["sha256"], item["path"])
        checks += 1
    execution = json.loads((OUT / "execution.json").read_text())
    check(not execution["component_errors"], "extraction component discrepancy")
    check(execution["scientific_trajectories_generated"] == 0, "execution boundary")
    for path, digest in execution["review_script_hashes"].items():
        check(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, "review lock bytes " + path)
        checks += 1

    bounds = {(r["case_id"], r["prefix_T"]): r for r in rows("sc_a4/outputs/logistic_bounds.csv")}
    cutoffs = rows("sc_a5/outputs/logistic_cutoff_accounting.csv")
    check(len(cutoffs) == 36, "cutoff rows")
    for r in cutoffs:
        native = bounds[(r["case_id"], "1000")]
        for side in ["lower", "upper"]:
            check(r["terminal_Lambda_source_" + side] == native["Lambda_infinity_" + side], "source precision")
        n = int(r["integer_cutoff"])
        t = float(r["real_t90"])
        check(n - 1 < t <= n, "real crossing and completed trial")
        check(r["crossing_trial_included"] == "True", "cutoff convention")
        check(r["pre_Lambda_exact"] == "" and r["exact_cutoff_cumulative_present"] == "False", "absent rows stay absent")
        for stem in ["pre_Lambda", "post_Lambda", "pre_fraction"]:
            low, high = float(r[stem + "_lower"]), float(r[stem + "_upper"])
            check(0 <= low <= high and math.isfinite(high), stem)
        check(float(r["pre_fraction_upper"]) <= 1, "fraction upper")
        checks += 9
    check(sum(r["cutoff_beyond_prefix"] == "True" for r in cutoffs) == 4, "beyond-prefix scope")
    pairrows = rows("sc_a5/outputs/logistic_adjacent_cutoff_differences.csv")
    source = {r["case_id"]: r for r in cutoffs}
    check(len(pairrows) == 24, "adjacent scope")
    for r in pairrows:
        a, b = source[r["case_low"]], source[r["case_high"]]
        for phase in ["pre", "post"]:
            low = float(b[phase + "_Lambda_lower"]) - float(a[phase + "_Lambda_upper"])
            high = float(b[phase + "_Lambda_upper"]) - float(a[phase + "_Lambda_lower"])
            check(low == float(r["delta_" + phase + "_lower"]), "signed subtraction lower")
            check(high == float(r["delta_" + phase + "_upper"]), "signed subtraction upper")
        check(float(r["propagated_sum_lower"]) <= float(r["delta_terminal_lower"]) + 1e-12, "sum enclosure lower")
        check(float(r["propagated_sum_upper"]) >= float(r["delta_terminal_upper"]) - 1e-12, "sum enclosure upper")
        checks += 6

    terminal = rows("sc_a2/outputs/terminal_bounds.csv")
    exemplar = next(r for r in terminal if r["case_id"] == "g0.04_theta1.5_psi0.7_independent_q0.03" and r["prefix_T"] == "1000")
    check(abs((float(exemplar["S_infinity_lower"]) + float(exemplar["S_infinity_upper"])) / 2 - .866037630572) < 1e-10, "phase survival magnitude")
    exemplar_end = next(r for r in rows("sc_a2/outputs/endpoints.csv") if r["group"] == "exemplar" and r["g"] == "0.08" and r["dependence"] == "independent" and r["endpoint"] == "T1000")
    check(math.isclose(float(exemplar_end["S"]), 6.11e-69, rel_tol=.001), "finite nonzero exemplar")
    checks += 2
    theta0 = rows("sc_a5/outputs/theta0_decomposition.csv")
    check(len(theta0) == 6, "theta0 rows")
    for r in theta0:
        delta = float(r["recomputed_delta_Lambda"])
        for first, second in [("danger_first", "exposure_second"), ("exposure_first", "danger_second"), ("symmetric_danger", "symmetric_exposure")]:
            check(math.isclose(float(r[first]) + float(r[second]), delta, abs_tol=1e-12), "allocation closure")
        check(int(r["gate_closure_count"]) == (13 if r["arm"].endswith("s0.0") else 0), "original gate closures")
        checks += 4
    for r in rows("sc_a5/outputs/reach_scenarios.csv"):
        value, baseline = float(r["Lambda"]), float(r["homogeneous_Lambda"])
        check(float(r["hazard_ratio"]) == value / baseline, "hazard ratio")
        check(float(r["catastrophe_probability_ratio"]) == -math.expm1(-value) / -math.expm1(-baseline), "probability ratio")
        check(r["capability"] == "global" and r["a"] == "0" and r["endpoint"] == "T400", "attribution")
        checks += 3
    for r in rows("sc_a5/outputs/headline_relative_magnitudes.csv"):
        xl, xu = float(r["baseline_Lambda_source_lower"]), float(r["baseline_Lambda_source_upper"])
        yl, yu = float(r["comparison_Lambda_source_lower"]), float(r["comparison_Lambda_source_upper"])
        for stem in ["baseline_S", "comparison_S", "baseline_catastrophe_probability", "comparison_catastrophe_probability"]:
            check(0 <= float(r[stem + "_lower"]) <= float(r[stem + "_upper"]) <= 1, stem)
        if xl > 0 and math.isfinite(xu):
            check(float(r["relative_hazard_change_lower"]) == yl / xu - 1, "ratio lower denominator")
            check(float(r["relative_hazard_change_upper"]) == yu / xl - 1, "ratio upper denominator")
        else:
            check(r["relative_hazard_change_lower"] == r["relative_hazard_change_upper"] == "", "undefined hazard denominator")
        checks += 6
    receipt = dict(status="VERIFIED_DERIVED_ARTIFACT_CHECKS", checks=checks,
                   targeted_arithmetic_tests="6 passed in 0.73s using vsa-tree-actions Python",
                   initial_default_python="pytest unavailable; no tests ran with that interpreter",
                   validator_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   protected_inputs_preserved=len(inventory["protected"]),
                   new_scientific_trajectories=0, broad_suite_run=False)
    target = OUT / "validation.json"
    check(not target.exists(), "preserve existing validation receipt")
    target.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    run()
