"""Render Figure 4 from extracted CSV scientific data only."""

import argparse
import csv
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
INK, MUTED, RULE = "#17212B", "#52606D", "#D7E0E7"
RUST, GOLD, TEAL = "#A64B3E", "#B48732", "#3B6F73"
PRIMARY = ("A2_D1_independence_stress", "C1_D2_partial_half", "B1_D3_perfect_common")
DECLINING = ("E1_increasing_below", "E2_increasing_equality", "E3_increasing_above")
STYLES = {sid: style for family in (PRIMARY, DECLINING)
          for sid, style in zip(family, ((RUST, "-"), (GOLD, "--"), (TEAL, "-.")))}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def numbers(rows, field):
    a = np.array([float(r[field]) for r in rows])
    require(np.isfinite(a).all(), f"Non-finite {field}")
    return a


def close(a, b, message):
    require(np.allclose(a, b, rtol=1e-12, atol=1e-15), message)


def validate(rows):
    require({r["scenario_id"] for r in rows} == set(PRIMARY + DECLINING), "Missing or unexpected scenarios")
    profiles = {sid: [r for r in rows if r["scenario_id"] == sid] for sid in PRIMARY + DECLINING}
    reference = profiles[PRIMARY[0]]
    for sid, path in profiles.items():
        require([int(r["step"]) for r in path] == list(range(1, 1201)), "Duplicate/unordered/missing steps")
        for field in ("encounter_hazard_h", "realized_exposure_E"):
            require(np.array_equal(numbers(path, field), numbers(reference, field)), f"Unmatched {field}")
        for field in ("beta", "eta", "g_post", "q_post", "alpha", "exposure_onset_step", "horizon",
                      "source_config", "source_f2_config", "source_artifact", "source_classification"):
            require(all(r[field] == reference[0][field] for r in path), f"Unmatched {field}")
        h, e, u, c, p, lam, total, post = (numbers(path, k) for k in
            ("encounter_hazard_h", "realized_exposure_E", "idiosyncratic_share_u", "common_shock_probability_c",
             "conditional_idiosyncratic_probability_p", "step_log_hazard_lambda", "cumulative_log_hazard_total",
             "cumulative_log_hazard_post_onset"))
        require(((e >= 0) & (e == np.floor(e))).all(), "Invalid exposure count")
        require(((h >= 0) & (h < 1) & (u >= 0) & (u <= 1)).all(), "Invalid h/u")
        require(((c >= 0) & (c < 1) & (p >= 0) & (p < 1)).all(), "Invalid common/idiosyncratic probability")
        close(u, [int(r["u_numerator"]) / int(r["u_denominator"]) for r in path], "Exact share projection fails")
        close(c + (1 - c) * p, h, "Fixed marginal identity fails")
        close(lam, numbers(path, "common_step_log_hazard") + numbers(path, "idiosyncratic_step_log_hazard"),
              "Step account identity fails")
        close(lam, -np.log1p(-c) + e * -np.log1p(-p), "Aggregate hazard identity fails")
        close(total, np.cumsum(lam), "Total cumulative identity fails")
        close(total, numbers(path, "common_cumulative_log_hazard") + numbers(path, "idiosyncratic_cumulative_log_hazard"),
              "Total account identity fails")
        onset = int(path[0]["exposure_onset_step"])
        require(onset == 200 and int(path[0]["horizon"]) == 1200, "Wrong retained grid")
        elapsed = numbers(path, "steps_since_exposure_onset")
        close(elapsed, numbers(path, "step") - onset, "Elapsed-step convention fails")
        require(all(r["is_post_onset"] == str(int(r["step"]) >= onset) for r in path), "Onset mask fails")
        close(post, np.cumsum(np.where(elapsed >= 0, lam, 0)), "Post cumulative identity fails")
        close(numbers(path, "cumulative_log_hazard_pre_onset"), total[onset - 2], "Prefix convention fails")
        close(total[onset - 1:] - total[onset - 2], post[onset - 1:], "Prefix/post split fails")
        require((lam >= 0).all() and (np.diff(total) >= 0).all() and (np.diff(post) >= 0).all(), "Monotonicity fails")
        require(np.array_equal(u[:onset - 1], np.ones(onset - 1)), "Unmatched share prehistory")
        spec = json.loads(path[0]["dependence_spec"])
        require(all(r["dependence_spec"] == path[0]["dependence_spec"] for r in path), "Varying specification metadata")
        n = np.arange(1201 - onset)
        if sid in PRIMARY:
            expected = (1, 0.5, 0)[PRIMARY.index(sid)]
            require(spec == {"kind": "constant_u", "t_start": onset,
                             "numerator": (1, 1, 0)[PRIMARY.index(sid)],
                             "denominator": (1, 2, 1)[PRIMARY.index(sid)]}, "Wrong primary schedule")
            close(u[onset - 1:], expected, "Primary share mismatch")
        else:
            denominator = (200, 100, 50)[DECLINING.index(sid)]
            require(spec == {"kind": "dyadic_staircase_u", "t_start": onset,
                             "rate_num": 1, "rate_den": denominator}, "Unmatched declining normalization")
            close(u[onset - 1:], np.exp2(-(n // denominator)), "Declining share mismatch")
            close(numbers(path, "xi"), np.log(2) / denominator, "Declining xi mismatch")
        require(all(r["analytic_class"] in ("convergent", "divergent") and
                    r["path_status"] == "deterministic_materialization" for r in path), "Missing authority metadata")
    return profiles


def plot_path(ax, rows, field, label, sid):
    post = [r for r in rows if int(r["steps_since_exposure_onset"]) >= 0]
    x, y = numbers(post, "steps_since_exposure_onset"), numbers(post, field)
    require((y >= 0).all(), "Negative plotted hazard")
    # Zero values are explicitly masked on log axes; no positive offset is added.
    masked = np.ma.masked_where(y == 0, y)
    color, linestyle = STYLES[sid]
    ax.plot(x, masked, label=label, color=color, linestyle=linestyle,
            gid=f"{ax.get_label()}_{sid}")
    return x, y


def make_figure(rows):
    profiles = validate(rows)
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "font.size": 8.5, "axes.titlesize": 9.2, "axes.labelsize": 8.5, "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5, "legend.fontsize": 7.3, "lines.linewidth": 1.8, "axes.linewidth": .8,
        "text.color": INK, "axes.labelcolor": INK, "svg.fonttype": "none", "pdf.fonttype": 42,
        "path.simplify": False})
    fig, axes = plt.subplots(3, 1, figsize=(4.9, 7.6))
    fig.subplots_adjust(left=.15, right=.96, bottom=.08, top=.94, hspace=.62)
    titles = ("Step log-hazard under matched exposure", "Cumulative log-hazard under matched exposure",
              "Step log-hazard under declining idiosyncratic share")
    for ax, letter, title in zip(axes, "ABC", titles):
        ax.set_label(f"panel_{letter.lower()}")
        ax.set_title(title, loc="left", pad=12)
        ax.text(-.13, 1.08, letter, transform=ax.transAxes, fontsize=11, fontweight="bold")
        ax.set_xlabel("Modeled steps since exposure onset")
        ax.set_yscale("log")
        ax.set_xlim(0, 1150)
        ax.set_xticks([0, 250, 500, 750, 1000])
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(MUTED)
        ax.tick_params(colors=MUTED, length=3, width=.7)
        ax.grid(axis="y", color=RULE, linewidth=.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel(r"Step log-hazard, $\lambda_t$")
    axes[1].set_ylabel(r"Post-onset cumulative hazard, $\Lambda_t$")
    axes[2].set_ylabel(r"Step log-hazard, $\lambda_t$")
    for sid in PRIMARY:
        rows = profiles[sid]
        plot_path(axes[0], rows, "step_log_hazard_lambda", rows[0]["dependence_label"], sid)
        x, y = plot_path(axes[1], rows, "cumulative_log_hazard_post_onset", rows[0]["dependence_label"], sid)
        axes[1].annotate(f"{y[-1]:.3g}", (x[-1], y[-1]), xytext=(6, 0), textcoords="offset points",
                         fontsize=7.3, color=STYLES[sid][0], va="center")
    for sid in DECLINING:
        denominator = json.loads(profiles[sid][0]["dependence_spec"])["rate_den"]
        plot_path(axes[2], profiles[sid], "step_log_hazard_lambda", rf"$\xi=\ln(2)/{denominator}$", sid)
    for ax in axes:
        ax.legend(loc="upper left", frameon=False, handlelength=2.5, borderaxespad=.3)
    axes[0].set_ylim(axes[0].get_ylim()[0], 10)
    axes[2].set_ylim(axes[2].get_ylim()[0], 2)
    return fig


def save_figure(fig, output, dpi=300):
    if output.suffix == ".svg":
        buffer = io.StringIO()
        fig.savefig(buffer, format="svg", facecolor="white")
        output.write_text("\n".join(s.rstrip() for s in buffer.getvalue().splitlines()) + "\n", encoding="utf-8")
    else:
        fig.savefig(output, dpi=dpi, facecolor="white")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=HERE / "figure4_dependence.csv")
    parser.add_argument("--output", type=Path, default=HERE / "figure4_dependence.svg")
    parser.add_argument("--dpi", type=int, default=300)
    args = parser.parse_args()
    require(args.output.suffix in (".svg", ".png", ".pdf"), "Expected SVG/PNG/PDF output")
    require(args.output.resolve() != args.csv.resolve(), "CSV overwrite prohibited")
    fig = make_figure(read_csv(args.csv))
    save_figure(fig, args.output, args.dpi)
    plt.close(fig)
    print(args.output)


if __name__ == "__main__":
    main()
