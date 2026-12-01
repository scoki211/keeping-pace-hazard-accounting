"""M3-J2 scalable ordinary-remediation qualification gates."""

from dataclasses import FrozenInstanceError
import inspect
import json
import math

import numpy as np
import pytest

import common_mode_dependence as cmd
import exact_g as ex
import exposure_intensity as ei
from hazard import one_step_hazard
import persistent_danger as pd
import run_m3j2 as runner
import scalable_remediation as sr
import scalable_remediation_certification as src


def _result(persistent=False, capacity=1, horizon=20, stock=12, arrivals=None, load=1):
    persistence = (
        pd.spec_first_created_unit_persistent() if persistent
        else pd.spec_all_retirable()
    )
    remediation = sr.spec_one() if capacity == 1 else sr.spec_constant(capacity)
    return sr.exact_scalable_remediation(
        np.zeros(horizon), persistence, remediation, ei.spec_constant(load),
        logQ=np.zeros(horizon), arrivals=arrivals,
        t_horizon=horizon, m0=stock,
    )


def _certificate(persistent=False, capacity=1, stock=12, first_step=1):
    persistence = (
        pd.spec_first_created_unit_persistent() if persistent
        else pd.spec_all_retirable()
    )
    remediation = sr.spec_one() if capacity == 1 else sr.spec_constant(capacity)
    return src.certify_origin_remediation(
        src.OriginRemediationSpec(stock, first_step), persistence, remediation,
    )


def test_01_remediation_spec_is_immutable():
    spec = sr.spec_constant(4)
    with pytest.raises(FrozenInstanceError):
        spec.capacity = 8


@pytest.mark.parametrize("kwargs", [
    {"kind": "bad", "capacity": 1},
    {"kind": "constant", "capacity": 0},
    {"kind": "constant", "capacity": -1},
    {"kind": "constant", "capacity": 1.5},
    {"kind": "constant", "capacity": True},
    {"kind": "one", "capacity": 2},
])
def test_02_constant_capacity_validation(kwargs):
    with pytest.raises((TypeError, ValueError)):
        sr.RemediationSpec(**kwargs)


def test_03_arbitrary_capacity_arrays_are_rejected():
    with pytest.raises(TypeError):
        sr.exact_scalable_remediation(
            np.zeros(5), pd.spec_all_retirable(), np.ones(5, dtype=int),
            ei.spec_one(), t_horizon=5, m0=4,
        )


def test_04_capacity_compilation_is_exact_integer_and_nonadaptive():
    assert sr.build_capacity(sr.spec_one(), 5) == (1, 1, 1, 1, 1)
    assert sr.build_capacity(sr.spec_constant(4), 4) == (4, 4, 4, 4)


def test_05_caller_cannot_supply_actual_retirement_or_closure():
    parameters = inspect.signature(sr.exact_scalable_remediation).parameters
    forbidden = {"D", "D_path", "actual_retirement", "retired_count", "closure", "gate"}
    assert forbidden.isdisjoint(parameters)


@pytest.mark.parametrize("persistent", [False, True])
def test_06_unit_capacity_is_exact_I2_null(persistent):
    j2 = _result(persistent=persistent, capacity=1)
    i2 = pd.exact_persistent_intensity(
        np.zeros(20),
        pd.spec_first_created_unit_persistent() if persistent else pd.spec_all_retirable(),
        ei.spec_constant(1), logQ=np.zeros(20), t_horizon=20, m0=12,
    )
    assert j2.exact_i2_delegated
    for name in ("Mtotal_path", "Mret_path", "Mpers_path", "nret_retirable_path",
                 "R_path", "P_path", "V_path", "I_path", "h_path"):
        assert np.array_equal(
            getattr(j2.persistent_result, name), getattr(i2, name),
        )
    for name in ("L_path", "E_path", "N_trial_path"):
        assert getattr(j2.intensity, name) == getattr(i2.intensity, name)
    for name in ("step_Lambda_path", "Lambda_path", "S_path"):
        assert np.array_equal(getattr(j2.intensity, name), getattr(i2.intensity, name))
    for name in ("Lambda_total", "p_abs", "rmst"):
        assert getattr(j2.intensity, name) == getattr(i2.intensity, name)
    assert j2.finite_closure_t == i2.finite_closure_t


def test_07_actual_retirement_is_capped_by_available_retirable():
    result = _result(capacity=4, stock=10)
    assert tuple(result.actual_retirement_path[:4]) == (4, 4, 2, 0)
    assert np.all(result.actual_retirement_path <= result.R_path)


def test_08_absorbing_step_performs_no_retirement():
    assert sr.derive_actual_retirement(7, 4, False) == 0
    assert sr.derive_actual_retirement(7, 4, True) == 4


def test_09_persistent_stock_is_structurally_unreachable():
    result = _result(persistent=True, capacity=100)
    assert np.all(result.P_path == 1)
    assert result.nret_retirable_path[-1] == 11
    assert result.actual_retirement_path[0] == 11
    assert np.all(result.actual_retirement_path[1:] == 0)


def test_10_unused_capacity_is_not_banked():
    arrivals = np.zeros(6, dtype=np.int64)
    arrivals[2] = 1
    result = _result(capacity=4, horizon=6, stock=1, arrivals=arrivals)
    assert tuple(result.actual_retirement_path) == (1, 0, 1, 0, 0, 0)
    assert result.R_path[2] == 1


def test_11_same_step_creation_bears_hazard_before_remediation():
    arrivals = np.zeros(6, dtype=np.int64)
    arrivals[2] = 1
    result = _result(capacity=4, horizon=6, stock=1, arrivals=arrivals)
    assert result.I_path[1] == 0
    assert result.I_path[2] == 1 and result.h_path[2] > 0.0
    assert result.actual_retirement_path[2] == 1
    assert result.I_path[3] == 0 and result.h_path[3] == 0.0


@pytest.mark.parametrize("stock,capacity,expected", [
    (12, 1, 13), (12, 4, 4), (10, 4, 4), (3, 8, 2),
])
def test_12_constant_capacity_closure_theorem(stock, capacity, expected):
    assert _certificate(capacity=capacity, stock=stock)["expected_closure_time"] == expected
    assert _result(capacity=capacity, stock=stock).finite_closure_t == expected


def test_13_capacity_at_least_backlog_closes_next_step_not_same_step():
    result = _result(capacity=12, stock=12)
    assert result.I_path[0] == 1 and result.h_path[0] > 0.0
    assert result.actual_retirement_path[0] == 12
    assert result.finite_closure_t == 2


def test_14_fast_retirable_stock_and_gate_are_pathwise_ordered():
    slow, fast = _result(capacity=1), _result(capacity=4)
    assert np.all(fast.R_path <= slow.R_path)
    assert np.all(fast.I_path <= slow.I_path)


def test_15_hazard_and_exposure_match_while_both_gates_are_open():
    slow, fast = _result(capacity=1), _result(capacity=4)
    shared = (slow.I_path == 1) & (fast.I_path == 1)
    assert np.array_equal(slow.h_path[shared], fast.h_path[shared])
    assert all(slow.E_path[i] == fast.E_path[i] for i in np.flatnonzero(shared))
    assert np.array_equal(
        slow.intensity.step_Lambda_path[shared], fast.intensity.step_Lambda_path[shared],
    )


def test_16_fast_hazard_is_zero_only_after_post_step_closure():
    fast = _result(capacity=4)
    assert np.all(fast.h_path[:3] > 0.0)
    assert np.all(fast.h_path[3:] == 0.0)


def test_17_cumulative_hazard_is_strictly_ordered():
    slow, fast = _result(capacity=1), _result(capacity=4)
    assert np.all(fast.intensity.Lambda_path <= slow.intensity.Lambda_path)
    assert fast.intensity.Lambda_total < slow.intensity.Lambda_total


def test_18_survival_and_RMST_are_strictly_improved():
    slow, fast = _result(capacity=1), _result(capacity=4)
    assert np.all(fast.intensity.S_path >= slow.intensity.S_path)
    assert fast.intensity.S_path[-1] > slow.intensity.S_path[-1]
    assert fast.intensity.rmst > slow.intensity.rmst


def test_19_same_zero_tail_and_banked_survival_identity():
    slow, fast = _result(capacity=1), _result(capacity=4)
    assert np.all(slow.intensity.step_Lambda_path[12:] == 0.0)
    assert np.all(fast.intensity.step_Lambda_path[12:] == 0.0)
    ratio = fast.intensity.S_path[-1] / slow.intensity.S_path[-1]
    expected = math.exp(slow.intensity.Lambda_total - fast.intensity.Lambda_total)
    assert math.isclose(ratio, expected, rel_tol=1e-14)


def test_20_H_receives_earned_F_and_delegates_independence():
    result = _result(capacity=4)
    h2 = cmd.exact_common_mode(result.intensity, cmd.spec_constant_u(1))
    assert h2.independence_delegated and h2.source is result.intensity
    assert h2.Lambda_path is result.intensity.Lambda_path
    assert h2.S_path is result.intensity.S_path


def test_21_fast_persistent_risk_path_is_exactly_identical():
    slow, fast = _result(persistent=True, capacity=1), _result(persistent=True, capacity=4)
    assert fast.nret_retirable_path[3] > slow.nret_retirable_path[3]
    assert np.array_equal(slow.P_path, fast.P_path)
    assert np.array_equal(slow.I_path, fast.I_path)
    assert slow.L_path == fast.L_path and slow.E_path == fast.E_path
    assert np.array_equal(slow.h_path, fast.h_path)
    for name in ("step_Lambda_path", "Lambda_path", "S_path"):
        assert np.array_equal(getattr(slow.intensity, name), getattr(fast.intensity, name))
    assert slow.intensity.Lambda_total == fast.intensity.Lambda_total
    assert slow.intensity.p_abs == fast.intensity.p_abs
    assert slow.intensity.rmst == fast.intensity.rmst


def test_22_fast_persistent_H_inputs_and_outputs_are_identical():
    slow, fast = _result(persistent=True, capacity=1), _result(persistent=True, capacity=4)
    assert slow.E_path == fast.E_path and np.array_equal(slow.h_path, fast.h_path)
    slow_h = cmd.exact_common_mode(slow.intensity, cmd.spec_constant_u(1))
    fast_h = cmd.exact_common_mode(fast.intensity, cmd.spec_constant_u(1))
    assert np.array_equal(slow_h.Lambda_path, fast_h.Lambda_path)
    assert np.array_equal(slow_h.S_path, fast_h.S_path)
    assert slow_h.rmst == fast_h.rmst


def test_23_analytic_persistent_nonclosure_is_horizon_independent():
    certificate = _certificate(persistent=True, capacity=4)
    assert certificate["closure_class"] == "no_closure_under_ordinary_remediation"
    assert certificate["expected_closure_time"] is None
    assert certificate["persistent_stock_unchanged"]
    assert certificate["same_tail_relation"] == "risk_path_capacity_invariant_when_persistent_from_origin"


def test_24_reflected_representation_matches_recurrence():
    created = (5, 0, 2, 0, 0, 3, 0)
    capacity = (2, 2, 2, 4, 1, 3, 2)
    assert src.backlog_recurrence(created, capacity) == src.reflected_backlog(created, capacity)


def test_25_finite_creation_tail_capacity_certificate():
    certificate = src.certify_finite_creation_closure(
        (12, 0, 0, 0, 0), (4, 4, 4, 4, 4),
    )
    assert certificate["last_creation_step"] == 1
    assert certificate["backlog_at_last_creation"] == 12
    assert certificate["first_closed_step"] == 4
    assert certificate["capacity_covers_backlog"]


def test_26_sparse_infinite_arrivals_defeat_nominal_capacity_dominance():
    counterexample = src.sparse_dominance_counterexample(20)
    assert counterexample["nominal_capacity_minus_creation"] > 0
    assert counterexample["reopening_steps"] == tuple(range(2, 21, 2))
    assert all(counterexample["backlog"][step - 1] == 1 for step in range(2, 21, 2))
    assert not counterexample["infinite_extension_has_permanent_closure"]


def test_27_no_remediation_exponent_or_phase_classifier():
    source = inspect.getsource(src)
    assert "exponential_rate" not in source
    assert "remediation_rate" not in source
    assert "classify_asymptotic" not in source


def test_28_no_direct_capacity_to_hazard_edge():
    slow, fast = _result(persistent=True, capacity=1), _result(persistent=True, capacity=4)
    for result in (slow, fast):
        base = result.intensity.base
        for capability, safety, gate, hazard in zip(base.C_path, base.Q_path, base.I_path, base.h_path):
            assert hazard == one_step_hazard(capability, safety, bool(gate), ex.BARRIER, ex.ALPHA)
    assert np.array_equal(slow.h_path, fast.h_path)


def test_29_analytic_route_cannot_consume_finite_outputs():
    parameters = inspect.signature(src.certify_origin_remediation).parameters
    forbidden = {"result", "gate_path", "observed_closure", "survival", "cumulative_hazard"}
    assert forbidden.isdisjoint(parameters)
    source = inspect.getsource(src)
    assert "ExactRemediationResult" not in source
    assert "polyfit" not in source and "curve_fit" not in source


def test_30_source_inputs_unchanged_new_paths_readonly_and_repeat_exact():
    logc, logq = np.zeros(20), np.zeros(20)
    before_c, before_q = logc.copy(), logq.copy()
    first = sr.exact_scalable_remediation(
        logc, pd.spec_all_retirable(), sr.spec_constant(4), ei.spec_one(),
        logQ=logq, t_horizon=20, m0=12,
    )
    second = _result(capacity=4)
    assert np.array_equal(logc, before_c) and np.array_equal(logq, before_q)
    for path in (first.actual_retirement_path, first.R_path, first.P_path):
        assert not path.flags.writeable
    for name in ("actual_retirement_path", "R_path", "P_path", "I_path", "h_path"):
        assert np.array_equal(getattr(first, name), getattr(second, name))
    assert np.array_equal(first.intensity.S_path, second.intensity.S_path)


def test_31_no_rng_stochastic_or_forbidden_capacity_family():
    sources = inspect.getsource(sr) + inspect.getsource(src) + inspect.getsource(runner)
    assert "np.random" not in sources and "random." not in sources
    assert "exposure_proportional" not in sources
    assert "de_persist" not in sources and "depersist" not in sources
    assert tuple(sr.RemediationSpec.__dataclass_fields__) == ("kind", "capacity")


def test_32_locked_config_hash_inventory_and_analytic_artifact():
    config = json.load(open(runner.CONFIG_PATH))
    assert runner.canonical_hash(config) == config["config_sha256"]
    assert [cell["cell_id"] for cell in config["cells"]] == [
        "A_unit_fully_retirable", "B_fast_fully_retirable", "C_unit_persistent",
    ]
    assert [cell["remediation"]["capacity"] for cell in config["cells"]] == [1, 4, 1]
    assert config["scientific_monte_carlo"] == "NO"
    analytic = json.load(open(runner.ANALYTIC_PATH))
    assert analytic == runner.analytic_payload(config)
    assert [row["expected_closure_time"] for row in analytic["classifications"]] == [13, 4, None]
    assert analytic["qualification_only_fast_persistent"]["expected_relation"] == "same_gate_hazard_survival_path"


def test_33_transactional_output_retention_contract():
    source = inspect.getsource(runner.run)
    assert "tempfile.mkdtemp" in source and "os.replace" in source
    assert "shutil.rmtree" in source and "os.path.exists(OUTDIR)" in source
    config = json.load(open(runner.CONFIG_PATH))
    assert config["reporting_contract"] == {
        "overwrite_retained_output": False, "transactional_retention": True,
    }
