"""Plot Figure 3 from the two extracted CSVs only; no model is executed."""

import argparse
import csv
import io
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, LogFormatterMathtext
import numpy as np

HERE = Path(__file__).resolve().parent
INK, MUTED, RULE = "#17212B", "#52606D", "#D7E0E7"
TEAL, RUST, GOLD, BLUE = "#3B6F73", "#A64B3E", "#B48732", "#36566F"
STYLES = {"pause": (RUST, "-"), "slowdown_0_5": (TEAL, "--"), "slowdown_0_75": (BLUE, "-.")}
TOL = 1e-12


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def numbers(rows, name):
    values = np.array([float(r[name]) for r in rows])
    require(np.isfinite(values).all(), f"Non-finite {name}")
    return values


def equal(a, b, message):
    require(np.allclose(a, b, rtol=0, atol=TOL), message)


def validate(terminal, matched):
    require([r["scenario_id"] for r in terminal] == [f"D_poly_{p}" for p in range(3)], "Wrong Panel A selection")
    require([int(r["polynomial_order_p"]) for r in terminal] == list(range(3)), "Wrong polynomial orders")
    beta = numbers(terminal, "beta")
    require((beta > 0).all() and (beta == beta[0]).all(), "Positive shared beta required")
    lo, hi, value = (numbers(terminal, k) for k in
                     ("terminal_survival_lower", "terminal_survival_upper", "terminal_survival"))
    require(((0 < lo) & (lo <= value) & (value <= hi) & (hi <= 1)).all(), "Invalid certified interval")
    require(all(r["asymptotic_class"] == "convergent" and r["value_status"] == "certified_bound_midpoint"
                for r in terminal), "Analytic certificate metadata required")
    require({r["profile_id"] for r in matched} == set(STYLES), "Wrong matched-profile selection")
    profiles = {sid: [r for r in matched if r["profile_id"] == sid] for sid in STYLES}
    reference = profiles["pause"]
    start = int(reference[0]["intervention_start_step"])
    match = int(reference[0]["common_matched_state_step"])
    horizon = len(reference)
    require(horizon == 400, "Frozen D2 horizon changed")
    same_state = np.ones(horizon, dtype=bool)
    for sid, rows in profiles.items():
        require([int(r["step"]) for r in rows] == list(range(1, horizon + 1)), "Missing/duplicate/unordered steps")
        for r in rows:
            require(int(r["intervention_start_step"]) == start and int(r["common_matched_state_step"]) == match,
                    "Inconsistent intervention/match step")
            require(int(r["steps_since_intervention_start"]) == int(r["step"]) - start, "Step offset mismatch")
            require(r["path_status"] == "deterministic_materialization", "Unknown path authority")
        for k in ("absorption_probability", "rmst", "banked_survival", "D_eq_target", "E_Q_target", "g0", "q0",
                  "slowdown_multiplier_s", "duration", "safety_acceleration_dq"):
            a = numbers(rows, k)
            require((a == a[0]).all(), f"Nonconstant profile metadata: {k}")
        equal((1 - float(rows[0]["slowdown_multiplier_s"])) * int(rows[0]["duration"]),
              float(rows[0]["D_eq_target"]), "Equivalent-delay identity failed")
        equal(float(rows[0]["safety_acceleration_dq"]) * int(rows[0]["duration"]),
              float(rows[0]["E_Q_target"]), "Safety-investment identity failed")
        expected_s = {"pause": 0.0, "slowdown_0_5": 0.5, "slowdown_0_75": 0.75}[sid]
        equal(float(rows[0]["slowdown_multiplier_s"]), expected_s, "Profile identifier mismatch")
        for k in ("baseline_safety_margin_Z", "baseline_cumulative_log_hazard", "D_eq_target", "E_Q_target", "g0", "q0"):
            equal(numbers(rows, k), numbers(reference, k), "Inconsistent matched design/baseline")
        h, lam, cum, surv = (numbers(rows, k) for k in
                             ("encounter_hazard_h", "step_log_hazard_lambda", "cumulative_log_hazard", "survival"))
        require(((h >= 0) & (h < 1)).all() and (lam >= 0).all(), "Invalid hazards")
        equal(lam, -np.log1p(-h), "Step-hazard identity failed")
        equal(cum, np.cumsum(lam), "Cumulative-hazard identity failed")
        equal(surv, np.exp(-cum), "Survival identity failed")
        require((np.diff(cum) >= 0).all() and (np.diff(surv) <= 0).all(), "Monotonicity failed")
        z = numbers(rows, "log_safety") - numbers(rows, "log_capability")
        equal(z, numbers(rows, "safety_margin_Z"), "Absolute margin identity failed")
        equal(z - numbers(rows, "baseline_safety_margin_Z"), numbers(rows, "relative_safety_margin_delta_Z"),
              "Relative margin identity failed")
        equal(1 - surv[-1], float(rows[0]["absorption_probability"]), "Endpoint absorption mismatch")
        equal(1 + np.sum(surv[:-1]), float(rows[0]["rmst"]), "RMST mismatch")
        equal(numbers(rows, "baseline_cumulative_log_hazard")[-1] - cum[-1],
              float(rows[0]["banked_survival"]), "Banked survival mismatch")
        for k in ("log_capability", "log_safety", "encounter_hazard_h", "opportunity_gate"):
            equal(numbers(rows, k)[match - 1:], numbers(reference, k)[match - 1:], "Matched-state suffix fails")
            same_state &= np.isclose(numbers(rows, k), numbers(reference, k), rtol=0, atol=TOL)
    candidates = [i + 1 for i in range(start - 1, horizon) if same_state[i:].all()]
    require(candidates and match == candidates[0], "Not the first common matched-state suffix")
    return profiles, start, match


def style_axis(ax, letter):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(MUTED)
    ax.tick_params(colors=MUTED, length=3, width=0.7)
    ax.grid(axis="y", color=RULE, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.text(-0.13, 1.08, letter, transform=ax.transAxes, fontsize=11, fontweight="bold", color=INK)


def make_figure(terminal, matched):
    profiles, start, match = validate(terminal, matched)
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "font.size": 8.5, "axes.titlesize": 9.2, "axes.labelsize": 8.5, "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5, "legend.fontsize": 7.3, "lines.linewidth": 1.8, "axes.linewidth": 0.8,
        "text.color": INK, "axes.labelcolor": INK, "svg.fonttype": "none", "pdf.fonttype": 42,
        "ps.fonttype": 42, "path.simplify": False})
    fig = plt.figure(figsize=(7.2, 4.75), facecolor="white")
    gs = fig.add_gridspec(2, 2, width_ratios=[0.94, 1.32], height_ratios=[1, 1],
                         left=0.085, right=0.985, bottom=0.115, top=0.91, wspace=0.43, hspace=0.56)
    a, b, c = fig.add_subplot(gs[:, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, 1])
    for ax, letter in zip((a, b, c), "ABC"):
        style_axis(ax, letter)
    p = numbers(terminal, "polynomial_order_p")
    value, lo, hi = (numbers(terminal, k) for k in
                     ("terminal_survival", "terminal_survival_lower", "terminal_survival_upper"))
    # Certificate caps are displayed at true scale; tiny intervals are not enlarged.
    a.errorbar(p, value, yerr=np.array([value - lo, hi - value]), fmt="o", color=TEAL,
               markersize=4, ecolor=GOLD, elinewidth=1.0, capsize=7, capthick=1.0, zorder=3)
    a.set_yscale("log")
    a.set_ylim(1e-35, 4)
    a.set_xlim(-0.35, 2.35)
    a.set_xticks([0, 1, 2])
    a.yaxis.set_major_locator(FixedLocator([1, 1e-8, 1e-16, 1e-24, 1e-32]))
    a.yaxis.set_major_formatter(LogFormatterMathtext())
    a.set_title("Terminal survival by\npolynomial exposure order", loc="left", pad=13)
    a.set_xlabel("Polynomial exposure order, $p$")
    a.set_ylabel(r"Terminal survival, $S_\infty$")
    for order, point in zip(p, value):
        if point >= 0.001:
            label = f"{point:.3f}"
        else:
            coefficient, exponent = f"{point:.2e}".split("e")
            label = rf"${coefficient}\times 10^{{{int(exponent)}}}$"
        a.annotate(label, (order, point), xytext=(0, -15 if order < 2 else 9),
                   textcoords="offset points", ha="center", va="top" if order < 2 else "bottom",
                   fontsize=7.3, color=INK)
    a.text(0.04, 0.89, "Analytically convergent cases", transform=a.transAxes,
           color=MUTED, fontsize=7.3, va="top")
    for sid, rows in profiles.items():
        color, linestyle = STYLES[sid]
        t = numbers(rows, "step")
        b.plot(t, numbers(rows, "relative_safety_margin_delta_Z"), color=color, linestyle=linestyle,
               label=rows[0]["profile_label"], gid=f"panel_b_{sid}")
        c.plot(t, numbers(rows, "survival"), color=color, linestyle=linestyle, label=rows[0]["profile_label"],
               gid=f"panel_c_{sid}")
    for ax in (b, c):
        ax.axvline(start, color=MUTED, linewidth=0.7, linestyle=":")
        ax.axvline(match, color=MUTED, linewidth=0.7, linestyle=(0, (3, 3)))
        ax.set_xlim(1, 400)
        ax.set_xticks([1, 100, 200, 300, 400])
        ax.set_xlabel("Modeled step")
    b.set_title("Relative safety-margin trajectories", loc="left", pad=13)
    b.set_ylabel(r"Relative safety margin, $\Delta Z_t$")
    b.set_ylim(-0.025, 0.70)
    b.legend(loc="upper left", frameon=False, fontsize=7.0, handlelength=2.0, borderaxespad=0.15)
    b.text(0.98, 0.08, "$D_{\\mathrm{eq}}=20$; $E_Q=0.16$", transform=b.transAxes,
           color=MUTED, fontsize=7.3, ha="right")
    b.text(start + 3, 0.67, "Start", fontsize=6.8, color=MUTED, va="top")
    b.text(match + 3, 0.67, "Matched state", fontsize=6.8, color=MUTED, va="top")
    c.set_title("Survival trajectories for matched profiles", loc="left", pad=13)
    c.set_ylabel("Survival, $S_t$")
    c.set_ylim(0.85, 1.005)
    c.set_yticks([0.85, 0.90, 0.95, 1.00])
    c.legend(loc="lower left", bbox_to_anchor=(0, 0.09), frameon=False, fontsize=7.0,
             handlelength=2.0, borderaxespad=0.15)
    c.text(0.02, 0.025, "Y-axis shown: 0.85–1.005", transform=c.transAxes, color=MUTED, fontsize=6.5,
           bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    inset = c.inset_axes([0.66, 0.74, 0.31, 0.23])
    inset.set_facecolor("white")
    for sid, rows in profiles.items():
        t, survival = numbers(rows, "step"), numbers(rows, "survival")
        selected = (t >= 395) & (t <= 400)
        color, linestyle = STYLES[sid]
        inset.plot(t[selected], survival[selected], color=color, linestyle=linestyle,
                   gid=f"panel_c_inset_{sid}")
        require(selected.sum() == 6 and ((survival[selected] >= 0.854) &
                                        (survival[selected] <= 0.865)).all(), "Inset data clipped or missing")
    inset.set_xlim(395, 400)
    inset.set_ylim(0.854, 0.865)
    inset.set_xticks([395, 400])
    inset.set_yticks([0.855, 0.860, 0.865])
    inset.set_xlabel("Modeled step", fontsize=5.5, labelpad=1)
    inset.tick_params(colors=MUTED, labelsize=5.5, length=2, width=0.6, pad=1)
    for spine in inset.spines.values():
        spine.set_color(MUTED)
        spine.set_linewidth(0.6)
    inset.grid(axis="y", color=RULE, linewidth=0.5)
    inset.set_axisbelow(True)
    for ax, values in ((a, np.r_[lo, hi]), (c, numbers(matched, "survival"))):
        require((values >= ax.get_ylim()[0]).all() and (values <= ax.get_ylim()[1]).all(), "Data clipped by y-range")
    require([len(line.get_xdata()) for line in b.lines[:3]] == [400] * 3 and
            [len(line.get_xdata()) for line in c.lines[:3]] == [400] * 3, "Trajectory steps were dropped")
    return fig


def save_figure(fig, output, dpi=300):
    if output.suffix.lower() == ".svg":
        buffer = io.StringIO()
        fig.savefig(buffer, format="svg", dpi=dpi, facecolor="white")
        # Trailing XML whitespace is removed without changing vector geometry.
        output.write_text("\n".join(line.rstrip() for line in buffer.getvalue().splitlines()) + "\n",
                          encoding="utf-8")
    else:
        fig.savefig(output, dpi=dpi, facecolor="white")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terminal-csv", type=Path, default=HERE / "figure3_terminal_survival.csv")
    parser.add_argument("--matched-csv", type=Path, default=HERE / "figure3_matched_profiles.csv")
    parser.add_argument("--output", type=Path, default=HERE / "figure3_phase_path_survival.svg")
    parser.add_argument("--dpi", type=int, default=300)
    args = parser.parse_args()
    require(args.output.suffix.lower() in (".svg", ".pdf", ".png"), "Expected SVG, PDF, or PNG output")
    require(args.output.resolve() not in (args.terminal_csv.resolve(), args.matched_csv.resolve()), "Unsafe output path")
    fig = make_figure(read_csv(args.terminal_csv), read_csv(args.matched_csv))
    save_figure(fig, args.output, dpi=args.dpi)
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
