"""Extract deterministic retained-authority trajectories for causal Figure 2."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import tempfile

import numpy as np

import exposure_intensity as ei
import exposure_replenishment as er
import time_varying_g as tv


REPOSITORY_ROOT = Path(__file__).resolve().parent
DEFAULT_CONFIG = REPOSITORY_ROOT / "nonbinary_exposure_m3f2" / "config.json"
DEFAULT_ANALYTIC = REPOSITORY_ROOT / "nonbinary_exposure_m3f2" / "analytic_classification.json"
DEFAULT_RESULTS = REPOSITORY_ROOT / "nonbinary_exposure_m3f2" / "results.csv"
DEFAULT_OUTPUT = REPOSITORY_ROOT / "manuscript_figure_data" / "figure2_exposure_race.csv"

SCENARIOS = (
    {
        "scenario_id": "freeze_D",
        "scenario_label": "attenuation outruns exposure (eta=beta/2)",
        "residual_form": "none",
        "use_panel_a_point": True,
        "use_panel_b": True,
        "use_panel_c": False,
    },
    {
        "scenario_id": "freeze_E",
        "scenario_label": "exposure outruns attenuation (eta=2beta)",
        "residual_form": "none",
        "use_panel_a_point": True,
        "use_panel_b": True,
        "use_panel_c": False,
    },
    {
        "scenario_id": "freeze_F1",
        "scenario_label": "balanced leading rate with t^-1 residual",
        "residual_form": "t^-1",
        "use_panel_a_point": True,
        "use_panel_b": False,
        "use_panel_c": True,
    },
    {
        "scenario_id": "freeze_F2",
        "scenario_label": "balanced leading rate with t^-2 residual",
        "residual_form": "t^-2",
        "use_panel_a_point": True,
        "use_panel_b": False,
        "use_panel_c": True,
    },
)

FIELDNAMES = (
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
)


def _read_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def _canonical_config_hash(config: dict) -> str:
    payload = dict(config)
    payload.pop("config_sha256", None)
    encoded = json.dumps(payload, sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest()


def _display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return resolved.relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        return resolved.as_posix()


def _load_retained_rows(path: Path) -> dict[str, dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    by_id = {row["cell_id"]: row for row in rows}
    if len(by_id) != len(rows):
        raise RuntimeError("retained F2 scenario identifiers are not unique")
    return by_id


def _paths(config: dict, cell: dict) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    horizon = int(config["horizon"])
    onset = int(config["t_start"])
    log_c = tv.logcap_path(
        [(1, config["prehistory_g"]), (onset, cell["g_post"])], horizon
    )
    log_q = tv.logcap_path([(1, 0.0), (onset, cell["q_post"])], horizon)
    arrivals = er.a_steady(onset, config["arrivals"]["rate"], horizon)
    return log_c, log_q, arrivals


def _validate_locked_inputs(config: dict, analytic: dict) -> None:
    actual_hash = _canonical_config_hash(config)
    if config.get("config_sha256") != actual_hash:
        raise RuntimeError("locked F2 configuration hash mismatch")
    if config.get("scientific_monte_carlo") != "NO":
        raise RuntimeError("Figure 2 extraction requires the deterministic F2 design")
    if analytic.get("config_sha256") != config["config_sha256"]:
        raise RuntimeError("analytic artifact does not identify the locked F2 configuration")
    selected = [item["scenario_id"] for item in SCENARIOS]
    if len(selected) != len(set(selected)):
        raise RuntimeError("Figure 2 scenario identifiers are not unique")
    configured = {cell["cell_id"] for cell in config["cells"]}
    classified = {row["cell_id"] for row in analytic["classifications"]}
    missing = set(selected) - configured
    missing_analytic = set(selected) - classified
    if missing or missing_analytic:
        raise RuntimeError(
            "selected scenarios are absent from locked authority: "
            f"config={sorted(missing)}, analytic={sorted(missing_analytic)}"
        )


def _validate_result_paths(result: ei.ExactIntensityResult) -> None:
    hazard = np.asarray(result.h_path, dtype=float)
    exposure = np.asarray(result.E_path, dtype=object)
    step_hazard = np.asarray(result.step_Lambda_path, dtype=float)
    cumulative = np.asarray(result.Lambda_path, dtype=float)
    survival = np.asarray(result.S_path, dtype=float)
    if not all(len(array) == len(hazard) for array in (exposure, step_hazard, cumulative, survival)):
        raise RuntimeError("regenerated trajectory arrays have inconsistent lengths")
    if not np.all(np.isfinite(hazard)) or np.any(hazard < 0.0) or np.any(hazard > 1.0):
        raise RuntimeError("encounter hazards fall outside [0,1]")
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 0 for value in result.E_path):
        raise RuntimeError("exposure counts are not nonnegative integers")
    if not np.all(np.isfinite(step_hazard)) or np.any(step_hazard < 0.0):
        raise RuntimeError("non-finite or negative step log-hazard was generated")
    if not np.all(np.isfinite(cumulative)) or np.any(np.diff(cumulative) < 0.0):
        raise RuntimeError("cumulative log-hazard is non-finite or decreases")
    if not np.all(np.isfinite(survival)) or np.any(np.diff(survival) > 0.0):
        raise RuntimeError("survival is non-finite or increases")

    independently_computed = np.asarray(
        [count * -math.log1p(-float(h)) for count, h in zip(result.E_path, hazard)],
        dtype=float,
    )
    if not np.array_equal(step_hazard, independently_computed):
        raise RuntimeError("independent-exposure step-hazard identity failed")
    if not np.array_equal(cumulative, np.cumsum(step_hazard)):
        raise RuntimeError("cumulative-hazard identity failed")
    if not np.array_equal(survival, np.exp(-cumulative)):
        raise RuntimeError("survival identity failed")


def _validate_summary(
    scenario_id: str,
    result: ei.ExactIntensityResult,
    retained: dict[str, str],
    beta: float,
    analytic_row: dict,
    onset: int,
) -> tuple[int, float, float]:
    pre_cumulative = float(result.Lambda_path[onset - 2]) if onset > 1 else 0.0
    post_cumulative = float(result.Lambda_total - pre_cumulative)
    pre_trials = int(result.N_trial_path[onset - 2]) if onset > 1 else 0
    post_trials = int(result.N_trial_path[-1] - pre_trials)
    post_survival = math.exp(-post_cumulative)

    exact_checks = {
        "N_trial_total_exact": str(result.n_trial),
        "N_trial_post_exact": str(post_trials),
        "Lambda_T": result.Lambda_total,
        "Lambda_post": post_cumulative,
        "S_T": float(result.S_path[-1]),
        "S_post_conditional": post_survival,
        "beta": beta,
        "eta": analytic_row["eta"],
    }
    for field, expected in exact_checks.items():
        observed_text = retained[field]
        observed = observed_text if isinstance(expected, str) else float(observed_text)
        if observed != expected:
            raise RuntimeError(
                f"retained summary mismatch for {scenario_id}.{field}: "
                f"{observed!r} != {expected!r}"
            )
    if retained["S_T_decimal"] != ei.survival_decimal(result.Lambda_total):
        raise RuntimeError(f"total decimal survival mismatch for {scenario_id}")
    if retained["S_post_conditional_decimal"] != ei.survival_decimal(post_cumulative):
        raise RuntimeError(f"post-onset decimal survival mismatch for {scenario_id}")
    if retained["analytic_class"] != analytic_row["classification"]:
        raise RuntimeError(f"analytic-class mismatch for {scenario_id}")
    return post_trials, post_cumulative, post_survival


def _validate_manuscript_summaries(summaries: dict[str, tuple[int, float, float]]) -> None:
    above = summaries["freeze_E"]
    if above[0] != 53_477_326:
        raise RuntimeError("above-boundary post-onset encounter count does not reproduce")
    if round(above[1], 3) != 170.295:
        raise RuntimeError("above-boundary post-onset cumulative hazard does not reproduce")
    if format(above[2], ".2e") != "1.10e-74":
        raise RuntimeError("above-boundary post-onset survival does not reproduce")
    if round(summaries["freeze_F1"][1], 3) != 0.329:
        raise RuntimeError("t^-1 equality cumulative hazard does not reproduce")
    if round(summaries["freeze_F2"][1], 3) != 0.236:
        raise RuntimeError("t^-2 equality cumulative hazard does not reproduce")


def _bool_text(value: bool) -> str:
    return "true" if value else "false"


def build_rows(
    config_path: Path,
    analytic_path: Path,
    retained_results_path: Path,
) -> list[dict[str, object]]:
    config = _read_json(config_path)
    analytic = _read_json(analytic_path)
    retained_by_id = _load_retained_rows(retained_results_path)
    _validate_locked_inputs(config, analytic)
    cells = {cell["cell_id"]: cell for cell in config["cells"]}
    analytic_by_id = {row["cell_id"]: row for row in analytic["classifications"]}
    onset = int(config["t_start"])
    horizon = int(config["horizon"])
    rows: list[dict[str, object]] = []
    summaries: dict[str, tuple[int, float, float]] = {}

    for metadata in SCENARIOS:
        scenario_id = metadata["scenario_id"]
        cell = cells[scenario_id]
        analytic_row = analytic_by_id[scenario_id]
        spec = ei.IntensitySpec(**cell["schedule"])
        recomputed_analytic = {
            "cell_id": scenario_id,
            **ei.classify_asymptotic(
                spec,
                config["alpha"],
                cell["g_post"],
                cell["q_post"],
                config["gate_assumption"],
            ),
        }
        if analytic_row != recomputed_analytic:
            raise RuntimeError(f"locked analytic classification mismatch for {scenario_id}")
        log_c, log_q, arrivals = _paths(config, cell)
        result = ei.exact_intensity(
            log_c,
            spec,
            logQ=log_q,
            arrivals=arrivals,
            t_horizon=horizon,
        )
        _validate_result_paths(result)
        beta = float(config["alpha"] * (cell["q_post"] - cell["g_post"]))
        summaries[scenario_id] = _validate_summary(
            scenario_id,
            result,
            retained_by_id[scenario_id],
            beta,
            analytic_row,
            onset,
        )
        pre_cumulative = float(result.Lambda_path[onset - 2]) if onset > 1 else 0.0

        for index in range(horizon):
            step = index + 1
            is_post_onset = step >= onset
            post_cumulative = (
                float(result.Lambda_path[index] - pre_cumulative) if is_post_onset else 0.0
            )
            post_survival = math.exp(-post_cumulative)
            row = {
                "scenario_id": scenario_id,
                "scenario_label": metadata["scenario_label"],
                "source_family": "M3-F2",
                "step": step,
                "exposure_onset_step": onset,
                "steps_since_exposure_onset": step - onset,
                "is_post_onset": _bool_text(is_post_onset),
                "encounter_hazard_h": float(result.h_path[index]),
                "realized_exposure_E": int(result.E_path[index]),
                "step_log_hazard_lambda": float(result.step_Lambda_path[index]),
                "cumulative_log_hazard_total": float(result.Lambda_path[index]),
                "cumulative_log_hazard_post_onset": post_cumulative,
                "survival_total": float(result.S_path[index]),
                "survival_post_onset": post_survival,
                "beta": beta,
                "eta": float(analytic_row["eta"]),
                "residual_form": metadata["residual_form"],
                "asymptotic_class": analytic_row["classification"],
                "use_panel_a_point": _bool_text(metadata["use_panel_a_point"]),
                "use_panel_b": _bool_text(metadata["use_panel_b"]),
                "use_panel_c": _bool_text(metadata["use_panel_c"]),
                "source_artifact": _display_path(retained_results_path),
                "source_config": _display_path(config_path),
            }
            if set(row) != set(FIELDNAMES):
                raise RuntimeError("Figure 2 output schema was not populated exactly")
            rows.append(row)

    _validate_manuscript_summaries(summaries)
    expected_rows = len(SCENARIOS) * horizon
    if len(rows) != expected_rows:
        raise RuntimeError(f"unexpected Figure 2 row count: {len(rows)} != {expected_rows}")
    keys = [(row["scenario_id"], row["step"]) for row in rows]
    if len(keys) != len(set(keys)):
        raise RuntimeError("step is not unique within Figure 2 scenario")
    return rows


def write_csv(rows: list[dict[str, object]], output_path: Path) -> str:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            prefix=f".{output_path.name}.",
            suffix=".tmp",
            dir=output_path.parent,
            delete=False,
        ) as handle:
            temporary_name = handle.name
            writer = csv.DictWriter(handle, fieldnames=FIELDNAMES, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temporary_name, output_path)
        temporary_name = None
    finally:
        if temporary_name is not None and os.path.exists(temporary_name):
            os.unlink(temporary_name)
    return hashlib.sha256(output_path.read_bytes()).hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--analytic", type=Path, default=DEFAULT_ANALYTIC)
    parser.add_argument("--retained-results", type=Path, default=DEFAULT_RESULTS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = build_rows(args.config, args.analytic, args.retained_results)
    digest = write_csv(rows, args.output)
    print(f"wrote {len(rows)} rows to {args.output}")
    print(f"sha256 {digest}")


if __name__ == "__main__":
    main()
