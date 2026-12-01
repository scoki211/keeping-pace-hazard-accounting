"""Extract certified G2-B values and materialize the frozen D2 Experiment B paths."""

import argparse
import csv
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import autonomous_safety as aq
import exact_g as ex
import run_m3g2b as g2
import survival_mass_math as smm
import time_varying_g as tv

TOL = 1e-12  # The established D2 matched-state tolerance is retained.
G2_DIR = "survival_mass_m3g2b"
D2_DIR = "autonomous_safety_m3d2"
G2_REPORT = "docs/M3_G2B_SURVIVAL_MASS_RESULTS_V1_0.md"
D2_REPORT = "docs/M3_D2_EXACT_AUTONOMOUS_SAFETY_DYNAMICS.md"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(actual, expected, message, atol=TOL):
    require(np.allclose(actual, expected, rtol=0, atol=atol), message)


def read_rows(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def check_manifest(root, family, names):
    manifest = (root / family / "manifest.txt").read_text()
    for name in names:
        match = re.search(r"^([0-9a-f]{64})  " + re.escape(name) + r"$", manifest, re.M)
        require(match is not None, f"Missing manifest entry: {family}/{name}")
        digest = hashlib.sha256((root / family / name).read_bytes()).hexdigest()
        require(digest == match[1], f"Retained artifact hash mismatch: {family}/{name}")


def terminal_rows(root):
    check_manifest(root, G2_DIR, ["config.json", "analytic_certificates.json", "results.csv"])
    config = g2.load_config(root / "m3g2b_config_v1_0.json")
    require(config == json.loads((root / G2_DIR / "config.json").read_text()), "G2 config copies differ")
    locked = json.loads((root / "m3g2b_analytic_certificates_v1_0.json").read_text())
    require(locked == json.loads((root / G2_DIR / "analytic_certificates.json").read_text()),
            "G2 certificate copies differ")
    require(g2.analytic_payload(config) == locked, "Prospective analytic certificates do not reproduce")
    results = read_rows(root / G2_DIR / "results.csv")
    output = []
    for p in range(3):
        sid = f"D_poly_{p}"
        selected = [r for r in results if r["cell_id"] == sid]
        cells = [c for c in config["cells"] if c["cell_id"] == sid]
        certs = [c for c in locked["certificates"] if c["cell_id"] == sid]
        require(len(selected) == len(cells) == len(certs) == 1, f"Missing/duplicate G2 cell: {sid}")
        r, cell, cert = selected[0], cells[0], certs[0]
        spec = cell["schedule"]
        require((p == 0 and spec["kind"] == "one") or
                (p > 0 and spec["kind"] == "polynomial" and spec["degree"] == p), "Wrong polynomial order")
        beta = config["alpha"] * (cell["q_post"] - cell["g_post"])
        close(float(r["beta"]), beta, "G2 mechanistic beta mismatch")
        close(cert["beta"], beta, "G2 certificate beta mismatch")
        require(beta > 0 and r["analytic_class"] == cert["analytic_class"] == "convergent",
                "G2 analytic classification mismatch")
        require(r["premises_verified"] == "True" and r["certificate_type"] == "certified_bound",
                "G2 premises/certificate status mismatch")
        for side in ("lower", "upper"):
            close(float(r[f"certified_remainder_{side}"]), cert[f"remainder_{side}"], "Remainder mismatch")
            close(float(r[f"certified_Lambda_infinity_{side}"]),
                  float(r["Lambda_H"]) + cert[f"remainder_{side}"], "Terminal hazard accounting mismatch")
        lo = Decimal(r["terminal_S_lower_decimal"])
        hi = Decimal(r["terminal_S_upper_decimal"])
        require(0 < lo <= hi <= 1, "Invalid terminal survival interval")
        derived = smm.survival_interval(float(r["certified_Lambda_infinity_lower"]),
                                       float(r["certified_Lambda_infinity_upper"]))
        require((lo, hi) == tuple(Decimal(format(x, ".17E")) for x in derived),
                "Retained Decimal survival interval does not reproduce")
        with localcontext() as context:
            context.prec = 40
            midpoint = (lo + hi) / 2
        output.append(dict(scenario_id=sid, scenario_label=f"Polynomial order {p}",
                           polynomial_order_p=p, beta=beta, asymptotic_class=cert["analytic_class"],
                           terminal_survival=str(midpoint), terminal_survival_lower=str(lo),
                           terminal_survival_upper=str(hi), value_status="certified_bound_midpoint",
                           source_artifact=f"{G2_DIR}/results.csv", source_config="m3g2b_config_v1_0.json",
                           source_certificate="m3g2b_analytic_certificates_v1_0.json", source_report=G2_REPORT))
    require(len({r["beta"] for r in output}) == 1, "G2 beta not shared")
    return output


def matched_rows(root):
    check_manifest(root, D2_DIR, ["config.json", "experimentB.csv"])
    cfg = json.loads((root / D2_DIR / "config.json").read_text())
    require(g2.canonical_hash(cfg) == cfg["config_sha256"], "D2 canonical config digest mismatch")
    for name, actual in [("T_HORIZON", ex.T_HORIZON), ("M0", ex.M0), ("KAPPA", ex.KAPPA),
                         ("ALPHA", ex.ALPHA), ("BARRIER", ex.BARRIER), ("Q0", 1.0)]:
        require(cfg[name] == actual, f"D2 inherited constant mismatch: {name}")
    g = 0.02  # The retained manuscript-census subset is selected, not a new rate.
    require(g in cfg["G0_MAIN"], "Selected g0 absent from locked D2 design")
    q = cfg["Q0_MAIN"][str(g)]
    horizon, start = cfg["T_HORIZON"], cfg["T0_MAIN"]
    baseline = ex.exact_g_only(tv.logcap_path(tv.seg_const(g), horizon),
                               aq.logcap_path(aq.seg_q_const(q), horizon))
    retained = [r for r in read_rows(root / D2_DIR / "experimentB.csv") if float(r["g0"]) == g]
    require(len(retained) == len(cfg["EQ_PROFILES"]) == 3, "Missing/duplicate D2 profiles")
    paths = []
    for s, duration in cfg["EQ_PROFILES"]:
        selected = [r for r in retained if float(r["s"]) == s and int(r["D"]) == duration]
        require(len(selected) == 1, "Missing/duplicate D2 endpoint row")
        r = selected[0]
        dq = aq.dq_for_matched_eq(cfg["E_Q_MAIN"], s, cfg["D_EQ_MAIN"])
        close(tv.d_eq(s, duration), cfg["D_EQ_MAIN"], "Unequal equivalent delays")
        close(dq * duration, cfg["E_Q_MAIN"], "Unequal safety investments")
        close(dq, float(r["Delta_q"]), "Retained dq mismatch")
        close(dq * duration, float(r["E_Q"]), "Retained E_Q mismatch")
        e = ex.exact_g_only(tv.logcap_path(tv.seg_temp_slowdown(g, s, start, start + duration), horizon),
                            aq.logcap_path(aq.seg_q_accel(q, dq, start, start + duration), horizon))
        for name, value in [("p_abs", e.p_abs), ("rmst", e.rmst), ("lambda_total", e.Lambda_total),
                            ("banked_survival", aq.banked_survival(e, baseline, horizon)),
                            ("Z_final", aq.z_path(e)[-1]), ("B_final", aq.b_path(e)[-1])]:
            close(value, float(r[name]), f"Retained D2 endpoint mismatch: {s}, {name}")
        lam = -np.log1p(-e.h_path)
        close(np.cumsum(lam), e.Lambda_path, "Cumulative hazard identity failed")
        close(np.exp(-e.Lambda_path), e.S_path, "Survival identity failed")
        close(1 + np.sum(e.S_path[:-1]), e.rmst, "RMST identity failed")
        require(np.isfinite(lam).all() and (lam >= 0).all(), "Invalid step hazard")
        require((np.diff(e.Lambda_path) >= 0).all() and (np.diff(e.S_path) <= 0).all(), "Monotonicity failed")
        paths.append((s, duration, dq, e, lam))
    reference = paths[0][3]
    equal = np.ones(horizon, dtype=bool)
    for _, _, _, e, _ in paths:
        for name in ("logC", "logQ", "h_path", "I_path"):
            equal &= np.isclose(getattr(e, name), getattr(reference, name), rtol=0, atol=TOL)
    candidates = [i for i in range(start - 1, horizon) if equal[i:].all()]
    require(candidates, "No common matched-state suffix")
    matched = candidates[0] + 1
    end_all = start + max(d for _, d in cfg["EQ_PROFILES"])
    require(matched == end_all - 1, "Unexpected matched-state step for frozen construction")
    output = []
    for s, duration, dq, e, lam in paths:
        r = next(r for r in retained if float(r["s"]) == s)
        for name, retained_name in [("logC", "postwin_dlogC_vs_pause"), ("logQ", "postwin_dlogQ_vs_pause")]:
            discrepancy = np.max(np.abs(getattr(e, name)[end_all - 1:] - getattr(reference, name)[end_all - 1:]))
            close(discrepancy, float(r[retained_name]), "Retained post-window check mismatch")
        sid = "pause" if s == 0 else f"slowdown_{str(s).replace('.', '_')}"
        label = "Pause" if s == 0 else f"s = {s:g}"
        z = aq.z_path(e)
        dz = aq.dz_path(e, baseline)
        close(dz, z - aq.z_path(baseline), "Relative margin identity failed")
        for i in range(horizon):
            step = i + 1
            output.append(dict(profile_id=sid, profile_label=label, step=step,
                steps_since_intervention_start=step - start, intervention_start_step=start,
                common_matched_state_step=matched, intervention_active=start <= step < start + duration,
                log_capability=e.logC[i], log_safety=e.logQ[i], safety_margin_Z=z[i],
                baseline_safety_margin_Z=aq.z_path(baseline)[i], relative_safety_margin_delta_Z=dz[i],
                encounter_hazard_h=e.h_path[i], opportunity_gate=int(e.I_path[i]),
                step_log_hazard_lambda=lam[i], cumulative_log_hazard=e.Lambda_path[i], survival=e.S_path[i],
                absorption_probability=e.p_abs, rmst=e.rmst, banked_survival=float(r["banked_survival"]),
                D_eq_target=cfg["D_EQ_MAIN"], E_Q_target=cfg["E_Q_MAIN"], g0=g, q0=q,
                slowdown_multiplier_s=s, duration=duration, safety_acceleration_dq=dq,
                all_windows_end_step=end_all, baseline_cumulative_log_hazard=baseline.Lambda_path[i],
                source_artifact=f"{D2_DIR}/experimentB.csv", source_config=f"{D2_DIR}/config.json",
                source_report=D2_REPORT, path_status="deterministic_materialization"))
    for r in output:
        for value in r.values():
            if isinstance(value, (float, np.floating)):
                require(np.isfinite(value), "Non-finite CSV value")
    require(len(output) == 3 * horizon and len({(r["profile_id"], r["step"]) for r in output}) == len(output),
            "Duplicate/missing profile steps")
    return output


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(float(v), ".17g") if isinstance(v, (float, np.floating)) else v
                             for k, v in row.items()})


def build(root, terminal_output, matched_output):
    require(terminal_output.resolve() != matched_output.resolve(), "Outputs must be distinct")
    for output in (terminal_output, matched_output):
        require(output.suffix == ".csv" and not output.name.startswith("figure2"), "Unsafe output filename")
        require(output.resolve().is_relative_to((root / "manuscript_figure_data").resolve()) or
                not output.resolve().is_relative_to(root.resolve()), "Output would overwrite a scientific source")
    terminal = terminal_rows(root)
    matched = matched_rows(root)
    # Both products are validated before either output is written.
    write_csv(terminal_output, terminal)
    write_csv(matched_output, matched)
    return terminal, matched


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--terminal-output", type=Path, default=ROOT / "manuscript_figure_data/figure3_terminal_survival.csv")
    parser.add_argument("--matched-output", type=Path, default=ROOT / "manuscript_figure_data/figure3_matched_profiles.csv")
    args = parser.parse_args()
    terminal, matched = build(args.repo_root.resolve(), args.terminal_output, args.matched_output)
    print(f"CENSUS PASS: {len(terminal)} terminal rows; {len(matched)} profile rows")


if __name__ == "__main__":
    main()
