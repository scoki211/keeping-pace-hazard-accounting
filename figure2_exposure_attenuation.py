#!/usr/bin/env python3
"""Generate Figure 2 from the frozen trajectory census CSV.

The figure is written as an editable SVG by default. Each trajectory is drawn
as a single unmarked path, text remains text, and no raster images are embedded.

Example
-------
python figure2_exposure_attenuation.py \
    --input figure2_census.csv \
    --output figure2_exposure_attenuation.svg
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd


# Colours are shared with Figure 1 where their semantic roles overlap.
INK = "#17212B"
MUTED_INK = "#52606D"
FAINT_RULE = "#D7E0E7"
TEAL = "#3B6F73"
TEAL_FILL = "#E7F1F0"
RUST = "#A64B3E"
RUST_FILL = "#F8E9E5"
GOLD = "#B48732"
GOLD_FILL = "#F5EEDC"
BLUE = "#36566F"

REQUIRED_COLUMNS = {
    "scenario_id",
    "scenario_label",
    "source_family",
    "step",
    "exposure_onset_step",
    "steps_since_exposure_onset",
    "is_post_onset",
    "encounter_hazard_h",
    "realized_exposure_E",
    "step_log_hazard_lambda",
    "cumulative_log_hazard_total",
    "cumulative_log_hazard_post_onset",
    "survival_total",
    "survival_post_onset",
    "beta",
    "eta",
    "residual_form",
    "asymptotic_class",
    "use_panel_a_point",
    "use_panel_b",
    "use_panel_c",
    "source_artifact",
    "source_config",
}

CONSTANT_WITHIN_SCENARIO = (
    "scenario_label",
    "source_family",
    "exposure_onset_step",
    "beta",
    "eta",
    "residual_form",
    "asymptotic_class",
    "use_panel_a_point",
    "use_panel_b",
    "use_panel_c",
    "source_artifact",
    "source_config",
)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""

    parser = argparse.ArgumentParser(
        description="Plot the exposure-attenuation race from a frozen census CSV."
    )
    parser.add_argument("--input", required=True, type=Path, help="Input census CSV.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("figure2_exposure_attenuation.svg"),
        help="Output file. SVG, PDF and PNG are supported.",
    )
    parser.add_argument(
        "--title",
        action="store_true",
        help="Add an internal figure title. It is omitted for journal submission by default.",
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip numerical identity checks. Schema checks are always retained.",
    )
    return parser.parse_args()


def _coerce_bool(series: pd.Series, name: str) -> pd.Series:
    """Return a strict Boolean series from common CSV representations."""

    if pd.api.types.is_bool_dtype(series):
        return series.astype(bool)
    normalized = series.astype(str).str.strip().str.lower()
    mapping = {"true": True, "false": False, "1": True, "0": False}
    bad = sorted(set(normalized) - set(mapping))
    if bad:
        raise ValueError(f"Column {name!r} contains invalid Boolean values: {bad}")
    return normalized.map(mapping).astype(bool)


def load_data(path: Path) -> pd.DataFrame:
    """Load the frozen CSV and normalize its plotting fields."""

    if not path.is_file():
        raise FileNotFoundError(f"Input CSV was not found: {path}")
    frame = pd.read_csv(path)
    missing = sorted(REQUIRED_COLUMNS - set(frame.columns))
    if missing:
        raise ValueError(f"Input CSV is missing required columns: {missing}")
    if frame.empty:
        raise ValueError("Input CSV contains no rows.")

    for column in ("is_post_onset", "use_panel_a_point", "use_panel_b", "use_panel_c"):
        frame[column] = _coerce_bool(frame[column], column)

    numeric_columns = (
        "step",
        "exposure_onset_step",
        "steps_since_exposure_onset",
        "encounter_hazard_h",
        "realized_exposure_E",
        "step_log_hazard_lambda",
        "cumulative_log_hazard_total",
        "cumulative_log_hazard_post_onset",
        "survival_total",
        "survival_post_onset",
        "beta",
        "eta",
    )
    for column in numeric_columns:
        frame[column] = pd.to_numeric(frame[column], errors="raise")

    return frame.sort_values(["scenario_id", "step"], kind="stable").reset_index(drop=True)


def _assert_close(
    observed: np.ndarray,
    expected: np.ndarray,
    label: str,
    *,
    rtol: float = 2e-8,
    atol: float = 2e-12,
) -> None:
    """Raise a diagnostic error when a frozen numerical identity is violated."""

    ok = np.isclose(observed, expected, rtol=rtol, atol=atol, equal_nan=False)
    if np.all(ok):
        return
    indices = np.flatnonzero(~ok)
    first = int(indices[0])
    worst = float(np.max(np.abs(observed[~ok] - expected[~ok])))
    raise ValueError(
        f"Validation failed for {label}: {len(indices)} mismatches; "
        f"first at array position {first}; maximum absolute difference {worst:.3g}."
    )


def validate_data(frame: pd.DataFrame) -> None:
    """Validate scenario metadata, ordering, and the frozen hazard identities."""

    if not (frame["encounter_hazard_h"].between(0.0, 1.0, inclusive="left")).all():
        raise ValueError("encounter_hazard_h must satisfy 0 <= h < 1.")
    if (frame["realized_exposure_E"] < 0.0).any():
        raise ValueError("realized_exposure_E must be non-negative.")
    if (frame["step_log_hazard_lambda"] < 0.0).any():
        raise ValueError("step_log_hazard_lambda must be non-negative.")

    for scenario_id, group in frame.groupby("scenario_id", sort=False):
        if group["step"].duplicated().any():
            raise ValueError(f"Duplicate step values were found for {scenario_id}.")
        if not group["step"].is_monotonic_increasing:
            raise ValueError(f"Steps are not increasing for {scenario_id}.")
        for column in CONSTANT_WITHIN_SCENARIO:
            if group[column].nunique(dropna=False) != 1:
                raise ValueError(f"{column} is not constant within {scenario_id}.")

        expected_elapsed = group["step"] - group["exposure_onset_step"]
        _assert_close(
            group["steps_since_exposure_onset"].to_numpy(float),
            expected_elapsed.to_numpy(float),
            f"elapsed-step identity in {scenario_id}",
            rtol=0.0,
            atol=0.0,
        )

        post_mask = group["is_post_onset"].to_numpy(bool)
        expected_post_mask = group["steps_since_exposure_onset"].to_numpy(float) >= 0.0
        if not np.array_equal(post_mask, expected_post_mask):
            raise ValueError(f"is_post_onset disagrees with elapsed steps in {scenario_id}.")

        hazard = group["encounter_hazard_h"].to_numpy(float)
        exposure = group["realized_exposure_E"].to_numpy(float)
        expected_lambda = -exposure * np.log1p(-hazard)
        observed_lambda = group["step_log_hazard_lambda"].to_numpy(float)
        _assert_close(observed_lambda, expected_lambda, f"step hazard in {scenario_id}")

        expected_total = np.cumsum(observed_lambda)
        expected_post = np.cumsum(np.where(post_mask, observed_lambda, 0.0))
        observed_total = group["cumulative_log_hazard_total"].to_numpy(float)
        observed_post = group["cumulative_log_hazard_post_onset"].to_numpy(float)
        _assert_close(observed_total, expected_total, f"total cumulative hazard in {scenario_id}")
        _assert_close(observed_post, expected_post, f"post-onset cumulative hazard in {scenario_id}")

        _assert_close(
            group["survival_total"].to_numpy(float),
            np.exp(-observed_total),
            f"total survival in {scenario_id}",
        )
        _assert_close(
            group["survival_post_onset"].to_numpy(float),
            np.exp(-observed_post),
            f"post-onset survival in {scenario_id}",
        )

    panel_b_classes = set(
        frame.loc[frame["use_panel_b"], "asymptotic_class"].drop_duplicates()
    )
    panel_c_residuals = set(frame.loc[frame["use_panel_c"], "residual_form"].drop_duplicates())
    if panel_b_classes != {"convergent", "divergent"}:
        raise ValueError(
            "Panel B must contain one or more convergent and divergent scenarios."
        )
    if panel_c_residuals != {"t^-1", "t^-2"}:
        raise ValueError("Panel C must contain the t^-1 and t^-2 residual cases.")


def configure_style() -> None:
    """Configure a restrained journal style with editable SVG text."""

    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 8.5,
            "axes.titlesize": 9.2,
            "axes.labelsize": 8.5,
            "axes.labelcolor": INK,
            "axes.edgecolor": INK,
            "axes.linewidth": 0.8,
            "xtick.color": MUTED_INK,
            "ytick.color": MUTED_INK,
            "xtick.labelsize": 7.5,
            "ytick.labelsize": 7.5,
            "legend.fontsize": 7.3,
            "legend.frameon": False,
            "lines.linewidth": 1.8,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "path.simplify": False,
            "savefig.facecolor": "white",
        }
    )


def _unique_scenarios(frame: pd.DataFrame, flag: str) -> pd.DataFrame:
    """Return one metadata row per scenario selected for a panel."""

    columns = [
        "scenario_id",
        "scenario_label",
        "beta",
        "eta",
        "residual_form",
        "asymptotic_class",
    ]
    return frame.loc[frame[flag], columns].drop_duplicates("scenario_id")


def _style_axes(axis: mpl.axes.Axes) -> None:
    """Apply shared axis styling."""

    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.grid(axis="y", color=FAINT_RULE, linewidth=0.65, alpha=0.85)
    axis.tick_params(length=3.0, width=0.7)


def plot_phase_map(axis: mpl.axes.Axes, frame: pd.DataFrame) -> None:
    """Plot the asymptotic exposure-attenuation phase map."""

    points = _unique_scenarios(frame, "use_panel_a_point")
    # Rates are converted to percentage points per step for readable tick labels.
    points = points.assign(beta_plot=100.0 * points["beta"], eta_plot=100.0 * points["eta"])
    max_rate = float(max(points["beta_plot"].max(), points["eta_plot"].max()))
    limit = max_rate * 1.12
    grid = np.linspace(0.0, limit, 300)

    axis.fill_between(grid, grid, limit, color=TEAL_FILL, zorder=0)
    axis.fill_between(grid, 0.0, grid, color=RUST_FILL, zorder=0)
    axis.plot(grid, grid, color=GOLD, linewidth=1.4, zorder=1)

    unbalanced = points.loc[~np.isclose(points["beta"], points["eta"])]
    for row in unbalanced.itertuples(index=False):
        colour = TEAL if row.asymptotic_class == "convergent" else RUST
        axis.scatter(
            row.eta_plot,
            row.beta_plot,
            s=42,
            color=colour,
            edgecolor="white",
            linewidth=0.8,
            zorder=4,
        )
        ratio_label = r"$\eta=\beta/2$" if row.eta < row.beta else r"$\eta=2\beta$"
        axis.annotate(
            ratio_label,
            xy=(row.eta_plot, row.beta_plot),
            xytext=(0, 9),
            textcoords="offset points",
            ha="center",
            va="bottom",
            color=colour,
            fontsize=7.0,
        )

    balanced = points.loc[np.isclose(points["beta"], points["eta"])]
    if not balanced.empty:
        eta = float(balanced["eta_plot"].iloc[0])
        beta = float(balanced["beta_plot"].iloc[0])
        # A half-filled marker is used because both residual cases occupy one rate point.
        axis.plot(
            [eta],
            [beta],
            linestyle="none",
            marker="o",
            markersize=7.5,
            markerfacecolor=RUST,
            markerfacecoloralt=TEAL,
            fillstyle="left",
            markeredgecolor="white",
            markeredgewidth=0.8,
            zorder=5,
        )

    axis.text(
        limit * 0.30,
        limit * 0.80,
        "Attenuation dominates\npositive limiting\nsurvival possible",
        color=TEAL,
        ha="center",
        va="center",
        fontsize=7.5,
        linespacing=1.25,
    )
    axis.text(
        limit * 0.69,
        limit * 0.20,
        "Exposure dominates\ncumulative hazard diverges",
        color=RUST,
        ha="center",
        va="center",
        fontsize=7.5,
        linespacing=1.25,
    )
    axis.annotate(
        r"$\eta=\beta$: residual decay decides",
        xy=(float(balanced["eta_plot"].iloc[0]), float(balanced["beta_plot"].iloc[0])),
        xytext=(limit * 0.70, limit * 0.91),
        color=MUTED_INK,
        fontsize=7.2,
        ha="center",
        arrowprops={"arrowstyle": "-", "color": GOLD, "lw": 0.8},
    )

    axis.set_xlim(0.0, limit)
    axis.set_ylim(0.0, limit)
    axis.set_aspect("equal", adjustable="box")
    axis.set_xlabel(r"Exposure-growth rate, $\eta$ (% per step)")
    axis.set_ylabel(r"Hazard-attenuation rate, $\beta$ (% per step)")
    axis.set_title("Rate balance", loc="left", fontweight="bold", color=INK, pad=7)
    axis.grid(False)


def _selected_post_onset(frame: pd.DataFrame, flag: str) -> pd.DataFrame:
    """Return post-onset rows selected for a named panel."""

    selected = frame.loc[frame[flag] & frame["is_post_onset"]].copy()
    if selected.empty:
        raise ValueError(f"No post-onset rows were selected by {flag}.")
    return selected


def plot_step_hazard(axis: mpl.axes.Axes, frame: pd.DataFrame) -> None:
    """Plot aggregate step hazard for the two unbalanced rate cases."""

    selected = _selected_post_onset(frame, "use_panel_b")
    if (selected["step_log_hazard_lambda"] <= 0.0).any():
        raise ValueError("Panel B requires strictly positive step hazard for its log scale.")

    handles: list[Line2D] = []
    for scenario_id, group in selected.groupby("scenario_id", sort=False):
        row = group.iloc[0]
        convergent = row["asymptotic_class"] == "convergent"
        colour = TEAL if convergent else RUST
        line_style = "--" if convergent else "-"
        label = (
            r"Attenuation faster ($\eta=\beta/2$)"
            if convergent
            else r"Exposure faster ($\eta=2\beta$)"
        )
        axis.plot(
            group["steps_since_exposure_onset"],
            group["step_log_hazard_lambda"],
            color=colour,
            linestyle=line_style,
            solid_capstyle="round",
            label=scenario_id,
        )
        handles.append(
            Line2D([0], [0], color=colour, linestyle=line_style, lw=2.0, label=label)
        )

    axis.set_yscale("log")
    axis.set_xlabel("Steps since exposure onset")
    axis.set_ylabel(r"Aggregate step hazard, $\lambda_t$")
    axis.set_title(
        "Declining encounter hazard need not reduce aggregate hazard",
        loc="left",
        fontweight="bold",
        color=INK,
        pad=7,
    )
    axis.legend(handles=handles, loc="best", handlelength=2.5)
    _style_axes(axis)


def plot_cumulative_hazard(axis: mpl.axes.Axes, frame: pd.DataFrame) -> None:
    """Plot cumulative post-onset hazard for the balanced-rate residual cases."""

    selected = _selected_post_onset(frame, "use_panel_c")
    handles: list[Line2D] = []
    for scenario_id, group in selected.groupby("scenario_id", sort=False):
        row = group.iloc[0]
        residual = str(row["residual_form"])
        divergent = row["asymptotic_class"] == "divergent"
        colour = RUST if divergent else TEAL
        line_style = "-" if divergent else "--"
        label = (
            r"$t^{-1}$ residual (divergent)"
            if residual == "t^-1"
            else r"$t^{-2}$ residual (summable)"
        )
        axis.plot(
            group["steps_since_exposure_onset"],
            group["cumulative_log_hazard_post_onset"],
            color=colour,
            linestyle=line_style,
            solid_capstyle="round",
            label=scenario_id,
        )
        handles.append(
            Line2D([0], [0], color=colour, linestyle=line_style, lw=2.0, label=label)
        )

    axis.set_xlabel("Steps since exposure onset")
    axis.set_ylabel(r"Cumulative hazard, $\Lambda_t$")
    axis.set_title(
        "At equal leading rates, residual decay controls the limit",
        loc="left",
        fontweight="bold",
        color=INK,
        pad=7,
    )
    axis.legend(handles=handles, loc="best", handlelength=2.5)
    _style_axes(axis)


def add_panel_label(axis: mpl.axes.Axes, label: str) -> None:
    """Place a panel label just outside an axis."""

    axis.text(
        -0.13,
        1.08,
        label,
        transform=axis.transAxes,
        fontsize=11,
        fontweight="bold",
        color=INK,
        ha="left",
        va="top",
    )


def build_figure(frame: pd.DataFrame, include_title: bool) -> mpl.figure.Figure:
    """Construct the three-panel journal figure."""

    configure_style()
    figure = plt.figure(figsize=(7.2, 4.75), constrained_layout=False)
    grid = figure.add_gridspec(
        2,
        2,
        width_ratios=(0.94, 1.32),
        height_ratios=(1.0, 1.0),
        left=0.085,
        right=0.985,
        bottom=0.115,
        top=0.94 if not include_title else 0.89,
        wspace=0.43,
        hspace=0.56,
    )
    axis_a = figure.add_subplot(grid[:, 0])
    axis_b = figure.add_subplot(grid[0, 1])
    axis_c = figure.add_subplot(grid[1, 1])

    plot_phase_map(axis_a, frame)
    plot_step_hazard(axis_b, frame)
    plot_cumulative_hazard(axis_c, frame)
    add_panel_label(axis_a, "A")
    add_panel_label(axis_b, "B")
    add_panel_label(axis_c, "C")

    if include_title:
        figure.suptitle(
            "Exposure growth can outrun declining hazard per encounter",
            fontsize=11,
            fontweight="bold",
            color=INK,
            y=0.985,
        )
    return figure


def save_figure(figure: mpl.figure.Figure, output: Path) -> None:
    """Write the figure in a publication-friendly vector or raster format."""

    suffix = output.suffix.lower()
    if suffix not in {".svg", ".pdf", ".png"}:
        raise ValueError("Output extension must be .svg, .pdf, or .png.")
    output.parent.mkdir(parents=True, exist_ok=True)
    metadata = {
        "Title": "Exposure growth can outrun declining hazard per encounter",
        "Creator": "figure2_exposure_attenuation.py",
    }
    save_kwargs: dict[str, object] = {"bbox_inches": "tight", "metadata": metadata}
    if suffix == ".png":
        save_kwargs["dpi"] = 600
    figure.savefig(output, **save_kwargs)


def main() -> None:
    """Load, validate, plot, and save the figure."""

    args = parse_args()
    frame = load_data(args.input)
    if not args.skip_validation:
        validate_data(frame)
    figure = build_figure(frame, include_title=args.title)
    save_figure(figure, args.output)
    plt.close(figure)
    print(f"Wrote {args.output.resolve()}")


if __name__ == "__main__":
    main()
