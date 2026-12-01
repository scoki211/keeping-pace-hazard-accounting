"""M3-I2 persistence authority, qualification, and prospective lock gates."""

from dataclasses import FrozenInstanceError
import hashlib
import inspect
import json
import math
import os

import numpy as np
import pytest

import common_mode_dependence as cmd
import exact_g as ex
import exposure_intensity as ei
from hazard import one_step_hazard
import persistent_danger as pd
import persistent_danger_certification as pdc
import run_m3i2 as runner


def _result(kind="first_created_unit_persistent", horizon=20, stock=5, q=0.0, load=1):
    return pd.exact_persistent_intensity(
        np.zeros(horizon), pd.PersistenceSpec(kind), ei.spec_constant(load),
        logQ=np.arange(1, horizon + 1, dtype=float) * q,
        t_horizon=horizon, m0=stock,
    )


def _certificate(kind, q=0.0, stock=5):
    return pdc.classify_persistent_danger(
        pdc.OriginFixedCreationSpec(stock), pd.PersistenceSpec(kind), ei.spec_one(),
        ex.ALPHA, 0.0, q, "independent_trials", "eventually_positive_bounded",
        "origin_fixed_stock_regular_exponential_hazard",
    )


def test_01_persistence_spec_is_immutable_and_validated():
    spec = pd.spec_first_created_unit_persistent()
    with pytest.raises(FrozenInstanceError):
        spec.kind = "all_retirable"
    with pytest.raises(ValueError):
        pd.PersistenceSpec("caller_count")


def test_02_designation_authority_has_no_count_or_vector_fields():
    assert tuple(pd.PersistenceSpec.__dataclass_fields__) == ("kind",)
    signature = inspect.signature(pd.exact_persistent_intensity)
    forbidden = {"persistent_count", "retirable_count", "labels", "gate", "closure"}
    assert forbidden.isdisjoint(signature.parameters)


def test_03_direct_persistent_count_injection_is_rejected():
    with pytest.raises(TypeError):
        pd.PersistenceSpec(kind="first_created_unit_persistent", persistent_count=1)
    with pytest.raises(ValueError):
        runner.persistence_spec({"kind": "all_retirable", "persistent_count": 1})


def test_04_nonmonotone_reachable_projection_is_not_a_created_ledger():
    with pytest.raises(ValueError, match="monotone created-unit ledger"):
        pd.exact_persistent_intensity(
            np.array([0.0, -10.0, -10.0]), pd.spec_first_created_unit_persistent(),
            ei.spec_one(), t_horizon=3, m0=5,
        )


@pytest.mark.parametrize("kind", ["all_retirable", "first_created_unit_persistent"])
def test_05_exact_matched_stock_conservation(kind):
    result = _result(kind)
    assert np.array_equal(result.Mret_path + result.Mpers_path, result.Mtotal_path)
    assert result.Mtotal_path.dtype == np.int64


def test_06_designation_labels_first_created_unit_without_adding_stock():
    null = _result("all_retirable")
    persistent = _result()
    assert np.array_equal(null.Mtotal_path, persistent.Mtotal_path)
    assert np.array_equal(persistent.Mpers_path, np.ones(20, dtype=np.int64))
    assert np.array_equal(persistent.Mret_path, null.Mret_path - 1)


def test_07_zero_persistence_delegates_exact_inherited_E_F():
    horizon = 12
    logc = np.zeros(horizon)
    logq = np.arange(1, horizon + 1) * 0.01
    spec = ei.spec_constant(2)
    result = pd.exact_persistent_intensity(
        logc, pd.spec_all_retirable(), spec, logQ=logq,
        t_horizon=horizon, m0=5,
    )
    inherited = ei.exact_intensity(logc, spec, logQ=logq, t_horizon=horizon, m0=5)
    assert result.exact_null_delegated
    for name in ("M_path", "Mtot_path", "nret_path", "avail_path", "I_path", "h_path"):
        assert np.array_equal(getattr(result.intensity.base, name), getattr(inherited.base, name))
    for name in ("L_path", "E_path", "N_trial_path"):
        assert getattr(result.intensity, name) == getattr(inherited, name)
    for name in ("step_Lambda_path", "Lambda_path", "S_path"):
        assert np.array_equal(getattr(result.intensity, name), getattr(inherited, name))
    for name in ("Lambda_total", "p_abs", "rmst"):
        assert getattr(result.intensity, name) == getattr(inherited, name)


def test_08_zero_persistence_reproduces_H_independence_exactly():
    result = _result("all_retirable", load=2)
    h2 = cmd.exact_common_mode(result.intensity, cmd.spec_constant_u(1))
    assert h2.independence_delegated
    assert h2.source is result.intensity
    assert h2.Lambda_path is result.intensity.Lambda_path
    assert h2.S_path is result.intensity.S_path


def test_09_baseline_retirement_only_decrements_retirable_stock():
    result = _result(stock=5)
    assert result.nret_retirable_path[-1] == 4
    assert result.R_path[-1] == 0
    assert result.P_path[-1] == 1
    assert np.all(result.nret_retirable_path[4:] == 4)


def test_10_fully_retirable_stock_drains_at_exact_time():
    result = _result("all_retirable", stock=5)
    assert np.array_equal(result.I_path[:5], np.ones(5, dtype=np.int8))
    assert np.array_equal(result.I_path[5:], np.zeros(15, dtype=np.int8))
    assert result.finite_closure_t == 6


def test_11_one_persistent_unit_prevents_finite_closure():
    result = _result(stock=5)
    assert result.finite_closure_t == -1
    assert np.all(result.I_path == 1)
    assert result.V_path[-1] == 1


def test_12_gate_is_earned_from_total_available_only():
    result = _result(stock=5)
    assert np.array_equal(result.I_path, (result.R_path + result.P_path > 0).astype(np.int8))
    assert np.array_equal(result.V_path, result.R_path + result.P_path)


def test_13_gate_open_load_zero_has_zero_actual_exposure():
    result = _result(stock=5, load=0)
    assert result.P_path[-1] == 1 and result.I_path[-1] == 1
    assert all(load == 0 for load in result.L_path)
    assert all(exposure == 0 for exposure in result.E_path)
    assert np.array_equal(result.intensity.Lambda_path, np.zeros(20))


def test_14_load_authority_is_unchanged_and_post_gate():
    result = _result("all_retirable", stock=5, load=3)
    assert result.L_path == ei.build_load(ei.spec_constant(3), 20)
    assert result.E_path == tuple(int(gate) * load for gate, load in zip(result.I_path, result.L_path))


@pytest.mark.parametrize("q", [0.0, 0.03])
def test_15_marginal_hazard_uses_unchanged_source_formula(q):
    result = _result(stock=5, q=q)
    base = result.intensity.base
    for capability, safety, gate, hazard in zip(base.C_path, base.Q_path, base.I_path, base.h_path):
        assert hazard == one_step_hazard(capability, safety, bool(gate), ex.BARRIER, ex.ALPHA)


def test_16_persistence_does_not_create_a_hazard_floor():
    result = _result(stock=5, q=0.03)
    assert result.P_path[-1] == 1
    assert result.h_path[-1] < result.h_path[0]
    assert result.h_path[-1] > 0.0


def test_17_persistence_source_inputs_are_not_mutated_and_new_paths_are_readonly():
    logc = np.zeros(10)
    logq = np.arange(1, 11, dtype=float) * 0.02
    before_c, before_q = logc.copy(), logq.copy()
    result = pd.exact_persistent_intensity(
        logc, pd.spec_first_created_unit_persistent(), ei.spec_one(),
        logQ=logq, t_horizon=10, m0=5,
    )
    assert np.array_equal(logc, before_c) and np.array_equal(logq, before_q)
    for path in (result.Mret_path, result.Mpers_path, result.R_path, result.P_path, result.V_path):
        assert not path.flags.writeable


def test_18_analytic_exact_closure_time_is_independent_and_correct():
    certificate = _certificate("all_retirable", stock=5)
    assert certificate["closure_class"] == "conditional_finite_drain_closure"
    assert certificate["expected_closure_time"] == 6
    assert certificate["infinite_gate_verdict"] == "eventually_closed"


def test_19_analytic_persistence_nonclosure_is_not_a_finite_horizon_inference():
    certificate = _certificate("first_created_unit_persistent", stock=5)
    assert certificate["closure_class"] == "no_finite_closure_under_baseline_retirement"
    assert certificate["expected_closure_time"] is None
    assert certificate["infinite_gate_verdict"] == "eventually_always_open"


def test_20_persistent_no_safety_classifier_diverges():
    certificate = _certificate("first_created_unit_persistent", q=0.0)
    assert certificate["classification"] == "divergent"
    assert certificate["hazard_phase"] == "positive_floor"
    assert certificate["beta"] == certificate["eta"] == 0.0


def test_21_persistent_safety_growth_classifier_converges():
    certificate = _certificate("first_created_unit_persistent", q=0.04)
    assert certificate["classification"] == "convergent"
    assert certificate["infinite_trial_count_verdict"] == "infinite"
    assert certificate["beta"] == ex.ALPHA * 0.04 > certificate["eta"]


def test_22_classifier_cannot_accept_finite_outputs_or_desired_verdicts():
    parameters = inspect.signature(pdc.classify_persistent_danger).parameters
    forbidden = {"result", "gate_path", "closure_time", "cumulative_hazard", "survival", "classification"}
    assert forbidden.isdisjoint(parameters)
    source = inspect.getsource(pdc)
    assert "ExactPersistentResult" not in source
    assert "polyfit" not in source and "curve_fit" not in source


def test_23_no_rng_and_deterministic_repeat_identity():
    sources = inspect.getsource(pd) + inspect.getsource(pdc) + inspect.getsource(runner)
    assert "np.random" not in sources and "random." not in sources
    first, second = _result(), _result()
    for name in ("Mret_path", "Mpers_path", "R_path", "P_path", "V_path", "I_path", "h_path"):
        assert np.array_equal(getattr(first, name), getattr(second, name))
    assert first.E_path == second.E_path
    assert np.array_equal(first.intensity.S_path, second.intensity.S_path)


def test_24_locked_config_hash_inventory_and_analytic_identity():
    config = json.load(open(runner.CONFIG_PATH))
    assert runner.canonical_hash(config) == config["config_sha256"]
    assert len(config["cells"]) == 3 and config["scientific_monte_carlo"] == "NO"
    analytic = json.load(open(runner.ANALYTIC_PATH))
    assert analytic == runner.analytic_payload(config)
    assert [row["classification"] for row in analytic["classifications"]] == [
        "convergent", "divergent", "convergent",
    ]


def test_25_transactional_retention_and_no_overwrite_contract():
    source = inspect.getsource(runner.run)
    assert "tempfile.mkdtemp" in source and "os.replace" in source
    assert "shutil.rmtree" in source
    assert "os.path.exists(OUTDIR)" in source
    config = json.load(open(runner.CONFIG_PATH))
    assert config["reporting_contract"] == {
        "overwrite_retained_output": False, "transactional_retention": True,
    }


def test_26_F_aggregation_boundary_rejects_manufactured_paths():
    with pytest.raises(TypeError):
        ei.aggregate_earned_base(object(), ei.spec_one())


def test_27_config_and_analytic_file_hashes_are_stable_readable_artifacts():
    for path in (runner.CONFIG_PATH, runner.ANALYTIC_PATH):
        with open(path, "rb") as handle:
            digest = hashlib.sha256(handle.read()).hexdigest()
        assert len(digest) == 64 and os.path.getsize(path) > 0
