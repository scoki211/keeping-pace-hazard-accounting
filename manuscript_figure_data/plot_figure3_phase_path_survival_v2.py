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


def base_figure(terminal, matched):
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
    # Certificate caps are displayed at their retained scale.
    a.errorbar(p, value, yerr=np.array([value - lo, hi - value]), fmt="o", color=TEAL,
               markersize=4, ecolor=GOLD, elinewidth=1.0, capsize=7, capthick=1.0, zorder=3)
    a.set_yscale("log")
    a.set_ylim(1e-35, 4)
    a.set_xlim(-0.35, 2.35)
    a.set_xticks([0, 1, 2])
    a.yaxis.set_major_locator(FixedLocator([1, 1e-8, 1e-16, 1e-24, 1e-32]))
    a.yaxis.set_major_formatter(LogFormatterMathtext())
    a.set_title("Terminal survival by\npolynomial exposure order", loc="left", pad=10)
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
    c.text(0.02, 0.025, "Y-axis shown: 0.85-1.005", transform=c.transAxes, color=MUTED, fontsize=6.5,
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


PROFILE_ARMS = dict(pause="combined_s0.0", slowdown_0_5="combined_s0.5", slowdown_0_75="combined_s0.75")
SHARED = [38, 40, 43, 46, 49, 52, 56, 62]
STEM = "figure3_phase_path_survival_v2"


def verify_saved(matched):
    import json
    retained = read_csv(HERE.parent / "sc_a2/outputs/retained_paths.csv")
    decomposition = read_csv(HERE.parent / "sc_a2/outputs/decomposition.csv")
    audit = read_csv(HERE.parent / "sc_a5/outputs/theta0_decomposition.csv")
    report = dict(profiles={}, allocation={}, mismatches=[], verified_before_plotting=True)
    strip_rows = []
    for sid, expected in zip(STYLES, (.859334, .856865, .855495)):
        rows = [r for r in matched if r["profile_id"] == sid]
        source = [r for r in retained if float(r["theta"]) == 0 and r["arm"] == PROFILE_ARMS[sid]]
        closed = [int(r["step"]) for r in rows if float(r["opportunity_gate"]) == 0]
        retained_closed = [int(r["t"]) for r in source if float(r["E"]) == 0]
        target = SHARED + list(range(107, 120)) if sid == "pause" else SHARED
        if len(rows) != 400 or len(source) != 400 or closed != retained_closed or closed != target:
            report["mismatches"].append(sid + ": closed-step mismatch")
        if [int(r["t"]) for r in source] != list(range(1, 401)):
            report["mismatches"].append(sid + ": retained-step sequence mismatch")
        if any(abs(float(r["survival"]) - float(a["native_S"])) > 1e-12 for r, a in zip(rows, source)):
            report["mismatches"].append(sid + ": retained-survival mismatch")
        survival = float(rows[-1]["survival"])
        if round(survival, 6) != expected:
            report["mismatches"].append(sid + ": S400 mismatch")
        dec = next(r for r in decomposition if float(r["theta"]) == 0 and r["arm"] == PROFILE_ARMS[sid])
        extra = [int(t) for t in dec["gate_closure_steps"].split(";") if t]
        if extra != [t for t in closed if t not in SHARED]:
            report["mismatches"].append(sid + ": decomposition closure mismatch")
        report["profiles"][sid] = dict(closed_steps=closed, retained_closed_steps=retained_closed,
                                       extra_closed_steps=extra, S400=survival, requested_S400=expected)
        for row in rows:
            step = int(row["step"])
            strip_rows.append(dict(profile_id=sid, step=step, exposure_open=int(float(row["opportunity_gate"])),
                                   shared_prehistory=int(step in SHARED)))
    audited = next(r for r in audit if r["architecture"] == "removable" and float(r["theta"]) == 0
                   and r["arm"] == "combined_s0.0" and r["endpoint"] == "T400")
    dec = next(r for r in decomposition if float(r["theta"]) == 0 and r["arm"] == "combined_s0.0")
    for field, target in (("symmetric_danger", -.0662615), ("symmetric_exposure", -.0025252),
                          ("source_delta_Lambda", -.0687867)):
        value = float(audited[field])
        source_field = "delta_Lambda" if field == "source_delta_Lambda" else field
        if round(value, 7) != target or abs(value - float(dec[source_field])) > 1e-12:
            report["mismatches"].append(field + ": allocation mismatch")
        report["allocation"][field] = value
    if audited["status"] != "VERIFIED" or abs(float(audited["symmetric_danger"]) +
             float(audited["symmetric_exposure"]) - float(audited["source_delta_Lambda"])) > 1e-12:
        report["mismatches"].append("Allocation verification or sum mismatch")
    (HERE / "figure3_v2_verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    require(not report["mismatches"], "Saved-data verification mismatch; see figure3_v2_verification.json")
    with (HERE / "figure3_v2_exposure_strip.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(strip_rows[0]))
        writer.writeheader()
        writer.writerows(strip_rows)
    return report


def runs(steps):
    groups = []
    for step in steps:
        if groups and step == groups[-1][-1] + 1:
            groups[-1].append(step)
        else:
            groups.append([step])
    return [(group[0] - .5, len(group)) for group in groups]


def make_figure(terminal, matched, verification):
    from matplotlib.patches import Patch
    fig = base_figure(terminal, matched)
    old_height, extra_height = 4.75, 1.15
    new_height = old_height + extra_height
    axes = fig.axes[:3]
    positions = [ax.get_position().frozen() for ax in axes]
    fig.set_size_inches(7.2, new_height)
    # Existing panel dimensions and distances from the upper canvas edge are preserved.
    for ax, box in zip(axes, positions):
        ax.set_position([box.x0, (box.y0 * old_height + extra_height) / new_height,
                         box.width, box.height * old_height / new_height])
    c = axes[2]
    strip = fig.add_axes([c.get_position().x0, .51 / new_height,
                         c.get_position().width, .43 / new_height])
    strip.set_xlim(c.get_xlim())
    strip.set_ylim(-.5, 2.5)
    strip.set_yticks([2, 1, 0], ["Pause", "Half-speed", "Three-quarter-speed"])
    strip.tick_params(axis="y", length=0, labelsize=6.5, pad=4, colors=MUTED)
    strip.set_xticks([1, 100, 200, 300, 400])
    strip.tick_params(axis="x", labelsize=6.5, length=2, colors=MUTED, pad=2)
    strip.set_xlabel("Modeled step", fontsize=7, labelpad=2)
    strip.set_title("Exposure by profile", loc="left", fontsize=8, pad=5)
    for edge in strip.spines.values():
        edge.set_visible(False)
    open_color, shared_color = "#E8EDF0", "#A9B6C0"
    for y, sid in zip((2, 1, 0), STYLES):
        strip.broken_barh([(.5, 400)], (y - .30, .60), facecolors=open_color,
                          edgecolors="none", gid="exposure_open_" + sid)
        strip.broken_barh(runs(SHARED), (y - .30, .60), facecolors=shared_color,
                          edgecolors="none", gid="exposure_shared_" + sid)
        extra = verification["profiles"][sid]["extra_closed_steps"]
        if extra:
            strip.broken_barh(runs(extra), (y - .30, .60), facecolors=STYLES[sid][0],
                              edgecolors="none", gid="exposure_closed_" + sid)
    strip.legend(handles=[Patch(facecolor=open_color, label="Open"),
                          Patch(facecolor=shared_color, label="Closed: shared prehistory"),
                          Patch(facecolor=RUST, label="Closed: pause")],
                 loc="upper left", bbox_to_anchor=(-.015, -.79), ncol=3, frameon=False,
                 fontsize=6.1, handlelength=1.1, handletextpad=.4, columnspacing=.9,
                 borderaxespad=0)
    # The retained step cells are represented by consolidated vector collections.
    return fig


def canvas_checks(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    outside = []
    for text in fig.findobj(matplotlib.text.Text):
        if not text.get_visible() or not text.get_text():
            continue
        box = text.get_window_extent(renderer)
        if box.x0 < -.5 or box.y0 < -.5 or box.x1 > width + .5 or box.y1 > height + .5:
            outside.append(dict(text=text.get_text(), box=list(box.bounds)))
    return dict(canvas_pixels=[width, height], text_outside_canvas=outside)


def main():
    import hashlib
    import json
    import xml.etree.ElementTree as ET
    from PIL import Image
    protected_paths = set()
    for folder in (HERE.parent / "sc_a2", HERE.parent / "sc_a5"):
        protected_paths.update(p for p in folder.rglob("*") if p.is_file())
    protected_paths.update(p for p in HERE.glob("*figure3*") if "_v2" not in p.name and p.is_file())
    protected_paths.add(HERE / "FIGURE3_DATA_AND_PLOT_REPORT.md")
    protected = {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in protected_paths}
    terminal = read_csv(HERE / "figure3_terminal_survival.csv")
    matched = read_csv(HERE / "figure3_matched_profiles.csv")
    verification = verify_saved(matched)
    fig = make_figure(terminal, matched, verification)
    qa = canvas_checks(fig)
    require(not qa["text_outside_canvas"], repr(qa))
    # The unchanged saved arrays are checked against the original plotting geometry.
    original = base_figure(terminal, matched)
    for i in (0, 1, 2):
        before, after = original.axes[i], fig.axes[i]
        require(before.get_xlim() == after.get_xlim() and before.get_ylim() == after.get_ylim(),
                "An existing axis range changed")
        for first, second in zip(before.lines, after.lines):
            equal(first.get_xdata(), second.get_xdata(), "Existing x data changed")
            equal(first.get_ydata(), second.get_ydata(), "Existing y data changed")
            require(first.get_color() == second.get_color() and first.get_linestyle() == second.get_linestyle(),
                    "An existing series style changed")
        require(abs(before.get_position().height * 4.75 - after.get_position().height * 5.9) < 1e-12,
                "Existing panel height changed")
    plt.close(original)
    save_figure(fig, HERE / (STEM + ".svg"), dpi=600)
    save_figure(fig, HERE / (STEM + ".png"), dpi=600)
    plt.close(fig)
    image = Image.open(HERE / (STEM + ".png"))
    image.resize((1440, 1180), Image.Resampling.LANCZOS).save(HERE / "figure3_v2_preview.png")
    svg = ET.parse(HERE / (STEM + ".svg")).getroot()
    qa.update(png_pixels=list(image.size), png_dpi=list(image.info["dpi"]),
              svg_text_objects=len(svg.findall(".//{http://www.w3.org/2000/svg}text")),
              svg_total_elements=sum(1 for _ in svg.iter()), source_ascii=Path(__file__).read_bytes().isascii(),
              existing_series_unchanged=True, existing_panel_dimensions_unchanged=True,
              new_scientific_trajectories=0, mismatches=verification["mismatches"], protected_files=protected)
    require(qa["source_ascii"], "Non-ASCII source detected")
    require(all(abs(dpi - 600) < .01 for dpi in image.info["dpi"]), "Unexpected PNG resolution")
    for name, digest in protected.items():
        require(hashlib.sha256((HERE.parent / name).read_bytes()).hexdigest() == digest,
                "Protected file modified: " + name)
    (HERE / "figure3_v2_validation.json").write_text(json.dumps(qa, indent=2) + "\n")
    print(json.dumps({k: v for k, v in qa.items() if k != "protected_files"}, indent=2))


if __name__ == "__main__":
    main()
