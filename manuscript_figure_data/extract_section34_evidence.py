"""Extract retained I2/J2 paths and reconstruct only the frozen J2 qualification."""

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
import run_m3i2 as i2
import run_m3j2 as j2

FAMILIES = {"I2": "persistent_danger_m3i2", "J2": "scalable_remediation_m3j2"}
QUAL_ID = "qualification_fast_persistent_capacity_4"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b, message):
    require(np.allclose(a, b, rtol=1e-12, atol=1e-15), message)


def read_csv(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def unique(rows, key, value):
    selected = [r for r in rows if r[key] == value]
    require(len(selected) == 1, f"Missing/duplicate {key}: {value}")
    return selected[0]


def authority(root, family):
    folder = FAMILIES[family]
    manifest = (root / folder / "manifest.txt").read_text()
    for name in ("config.json", "analytic_classification.json", "paths.csv", "results.csv", "scientific_checks.json"):
        match = re.search(r"^([a-f0-9]{64})  " + re.escape(name) + r"$", manifest, re.M)
        require(match and hashlib.sha256((root / folder / name).read_bytes()).hexdigest() == match[1],
                f"Broken retained authority: {folder}/{name}")
    cfg = json.loads((root / f"m3{family.lower()}_config_v1_0.json").read_text())
    require(cfg == json.loads((root / folder / "config.json").read_text()), "Config copies differ")
    require(j2.canonical_hash(cfg) == cfg["config_sha256"], "Canonical config digest mismatch")
    cert = json.loads((root / f"m3{family.lower()}_analytic_classification_v1_0.json").read_text())
    require(cert == json.loads((root / folder / "analytic_classification.json").read_text()), "Certificate copies differ")
    require((i2 if family == "I2" else j2).analytic_payload(cfg) == cert, "Independent certificate does not reproduce")
    return cfg, cert, read_csv(root / folder / "paths.csv"), read_csv(root / folder / "results.csv")


def validate_path(path, endpoint):
    require([int(r["t"]) for r in path] == list(range(1, int(endpoint["horizon"]) + 1)), "Missing/duplicate/unordered steps")
    num = lambda k: np.array([float(r[k]) for r in path])
    lam_key = "step_log_hazard" if "step_log_hazard" in path[0] else "aggregate_step_hazard"
    for field in ("total_created", "retirable_created", "persistent_created", "retired_retirable",
                  "available_retirable", "available_persistent", "gate", "load", "actual_exposure"):
        a = num(field)
        require(np.isfinite(a).all() and ((a >= 0) & (a == np.floor(a))).all(), f"Invalid integer {field}")
    require(np.array_equal(num("total_created"), num("retirable_created") + num("persistent_created")), "Partition fails")
    require(np.array_equal(num("available_retirable"), num("retirable_created") - num("retired_retirable")), "Retirable ledger fails")
    require(np.array_equal(num("available_persistent"), num("persistent_created")), "Persistent stock changed")
    require(np.array_equal(num("gate"), (num("available_retirable") + num("available_persistent") > 0).astype(int)), "Gate fails")
    require(np.array_equal(num("actual_exposure"), num("gate") * num("load")), "Exposure fails")
    h, lam, cum, surv = num("marginal_hazard"), num(lam_key), num("cumulative_hazard"), num("survival")
    require(np.isfinite(np.r_[h, lam, cum, surv]).all() and ((h >= 0) & (h < 1)).all() and (lam >= 0).all(), "Invalid hazard")
    close(lam, num("actual_exposure") * -np.log1p(-h), "Independent hazard identity fails")
    close(cum, np.cumsum(lam), "Cumulative identity fails")
    close(surv, np.exp(-cum), "Survival identity fails")
    require((np.diff(cum) >= 0).all() and (np.diff(surv) <= 0).all(), "Monotonicity fails")
    close(cum[-1], float(endpoint["Lambda_H"]), "Retained cumulative endpoint mismatch")
    close(surv[-1], float(endpoint["S_H"]), "Retained survival endpoint mismatch")
    close(1 + sum(surv[:-1]), float(endpoint["RMST_H"]), "Retained RMST mismatch")
    require(int(sum(num("actual_exposure"))) == int(endpoint["N_trial_H_exact"]), "Exposure endpoint mismatch")
    zero = np.flatnonzero(num("gate") == 0)
    closure = int(zero[0] + 1) if len(zero) else -1
    require(closure == int(endpoint["closure_time"]), "Closure indexing fails")
    return closure


def extract(root):
    output, paths, configs = [], {}, {}
    for family in FAMILIES:
        cfg, cert, retained, summaries = authority(root, family)
        configs[family] = cfg
        require({r["cell_id"] for r in retained} == {c["cell_id"] for c in cfg["cells"]}, "Retained selection differs from lock")
        for cell in cfg["cells"]:
            sid = cell["cell_id"]
            path = [r for r in retained if r["cell_id"] == sid]
            endpoint = unique(summaries, "cell_id", sid)
            analytic = unique(cert["classifications"], "cell_id", sid)
            require(int(endpoint["horizon"]) == cfg["horizon"], "Locked horizon mismatch")
            expected = analytic["expected_closure_time"]
            require(int(endpoint["closure_time"]) == (expected if expected is not None else -1), "Closure certificate mismatch")
            validate_path(path, endpoint)
            paths[sid] = path
            output.extend(normalize(family, sid, cfg, cell, path, endpoint, analytic, "retained_path_table"))
    cfg = configs["J2"]
    for filename, digest in cfg["inherited_authority"].items():
        if filename.endswith("_py_sha256"):
            file = filename[:-len("_py_sha256")] + ".py"
            require(hashlib.sha256((root / file).read_bytes()).hexdigest() == digest, f"Locked source mismatch: {file}")
    qualification = cfg["fast_persistent_qualification"]
    base_cell = unique(cfg["cells"], "cell_id", "C_unit_persistent")
    cert = json.loads((root / "m3j2_analytic_classification_v1_0.json").read_text())["qualification_only_fast_persistent"]
    cell = dict(base_cell, persistence={"kind": qualification["persistence_kind"]},
                remediation={"kind": cert["remediation_kind"], "capacity": qualification["capacity"]})
    result = j2._earn_cell(cfg, cell)
    fast = j2._path_rows(QUAL_ID, result)
    slow = paths["C_unit_persistent"]
    for field in ("available_persistent", "gate", "load", "actual_exposure", "marginal_hazard",
                  "aggregate_step_hazard", "cumulative_hazard", "survival"):
        require(all(float(a[field]) == float(b[field]) for a, b in zip(fast, slow)), f"Qualification risk-path mismatch: {field}")
    endpoint = unique(read_csv(root / FAMILIES["J2"] / "results.csv"), "cell_id", "C_unit_persistent")
    validate_path(fast, endpoint)
    depletion = next(int(r["t"]) for r in fast if int(r["available_retirable"]) == 0)
    require(depletion == cfg["creation"]["first_eligible_step"] + cert["retirable_drain_steps"], "Qualification drain mismatch")
    output.extend(normalize("J2_qualification", QUAL_ID, cfg, cell, fast, endpoint, cert, "frozen_qualification_reconstruction"))
    paths[QUAL_ID] = fast
    require(len({(r["scenario_id"], r["step"]) for r in output}) == len(output), "Duplicate output rows")
    return output, paths


def normalize(family, sid, cfg, cell, path, endpoint, analytic, status):
    folder = FAMILIES["I2" if family == "I2" else "J2"]
    depletion = next((int(r["t"]) for r in path if int(r["available_retirable"]) == 0), -1)
    for p in path:
        is_i2 = family == "I2"
        yield dict(scenario_id=sid, source_family=family, step=int(p["t"]), horizon=cfg["horizon"],
            g=cell["g"] if is_i2 else cfg["g"], q=cell["q"] if is_i2 else cfg["q"], alpha=cfg["alpha"],
            barrier=cfg["barrier"], persistence_kind=cell["persistence"]["kind"],
            remediation_quota=1 if is_i2 else cell["remediation"]["capacity"],
            total_created=int(p["total_created"]), retirable_created=int(p["retirable_created"]),
            persistent_created=int(p["persistent_created"]), retired_retirable=int(p["retired_retirable"]),
            available_retirable=int(p["available_retirable"]), available_persistent=int(p["available_persistent"]),
            total_available=int(p["available_retirable"]) + int(p["available_persistent"]),
            actual_retirement_post_survival="" if is_i2 else int(p["actual_retirement"]),
            gate=int(p["gate"]), load=int(p["load"]), realized_exposure_E=int(p["actual_exposure"]),
            encounter_hazard_h=float(p["marginal_hazard"]),
            step_log_hazard_lambda=float(p["step_log_hazard" if is_i2 else "aggregate_step_hazard"]),
            cumulative_log_hazard=float(p["cumulative_hazard"]), survival=float(p["survival"]),
            first_zero_retirable_start_step=depletion, first_closed_exposure_step=int(endpoint["closure_time"]),
            analytic_class=analytic.get("classification", analytic.get("phase_classification")),
            analytic_closure_class=analytic["closure_class"], path_status=status,
            source_artifact=f"{folder}/paths.csv" if status == "retained_path_table" else "m3j2_config_v1_0.json#fast_persistent_qualification",
            source_endpoint=f"{folder}/results.csv#{endpoint['cell_id']}",
            source_config=f"m3{'i2' if is_i2 else 'j2'}_config_v1_0.json",
            source_classification=f"m3{'i2' if is_i2 else 'j2'}_analytic_classification_v1_0.json")


def build(root, output):
    require(output.suffix == ".csv" and not output.name.startswith(("figure2", "figure3", "figure4")), "Unsafe output name")
    require(not output.resolve().is_relative_to(root.resolve()) or
            output.resolve().is_relative_to((root / "manuscript_figure_data").resolve()), "Scientific source overwrite prohibited")
    rows, paths = extract(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows({k: format(v, ".17g") if isinstance(v, float) else v for k, v in r.items()} for r in rows)
    print(f"Verified: {len(rows)} rows, six retained cells and one explicitly labelled qualification")
    for sid, path in paths.items():
        r = path[-1]
        depleted = next((int(p["t"]) for p in path if int(p["available_retirable"]) == 0), -1)
        print(sid, "first_zero_R", depleted, "Lambda", r["cumulative_hazard"], "S", r["survival"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "manuscript_figure_data/section34_persistence_remediation.csv")
    args = parser.parse_args()
    build(args.repo_root.resolve(), args.output)


if __name__ == "__main__":
    main()
