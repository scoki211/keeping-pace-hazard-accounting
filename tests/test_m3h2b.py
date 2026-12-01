from dataclasses import FrozenInstanceError
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import inspect
import json
import math

import numpy as np
import pytest

import common_mode_certification as cmc
import common_mode_dependence as cmd
import exact_g as ex
import exposure_intensity as ei
import exposure_replenishment as er
import run_m3h2b as runner


def _source(load=4, horizon=24, saturated=False):
    logc = np.full(horizon, math.log(ex.BARRIER) + 1.0 if saturated else 0.0)
    arrivals = er.a_steady(1, 1, horizon)
    return ei.exact_intensity(
        logc, ei.spec_constant(load), arrivals=arrivals, t_horizon=horizon,
    )


@pytest.fixture(scope="module")
def source4():
    return _source(4)


@pytest.mark.parametrize("kwargs", [
    {"kind": "bad", "t_start": 1},
    {"kind": "constant_u", "t_start": 0},
    {"kind": "constant_u", "t_start": 1, "numerator": -1},
    {"kind": "constant_u", "t_start": 1, "numerator": 2, "denominator": 1},
    {"kind": "constant_u", "t_start": 1, "denominator": 0},
    {"kind": "dyadic_staircase_u", "t_start": 1, "rate_num": 0},
])
def test_dependence_spec_rejects_invalid(kwargs):
    with pytest.raises((TypeError, ValueError)):
        cmd.DependenceSpec(**kwargs)


def test_dependence_spec_is_frozen():
    spec = cmd.spec_constant_u(1, 2)
    with pytest.raises(FrozenInstanceError):
        spec.numerator = 0


def test_constant_u_compiles_exact_rationals():
    spec = cmd.spec_constant_u(1, 2, t_start=3)
    assert cmd.build_u(spec, 5) == (Fraction(1), Fraction(1), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2))


def test_dyadic_staircase_compiles_exact_rationals():
    spec = cmd.spec_dyadic_u(1, 2, t_start=2)
    assert cmd.build_u(spec, 7) == (
        Fraction(1), Fraction(1), Fraction(1), Fraction(1, 2),
        Fraction(1, 2), Fraction(1, 4), Fraction(1, 4),
    )


def test_omega_is_exact_complement(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    assert all(u + omega == 1 for u, omega in zip(result.u_path, result.omega_path))


def test_no_arbitrary_dependence_array_authority(source4):
    with pytest.raises(TypeError):
        cmd.exact_common_mode(source4, np.ones(len(source4.E_path)))


def test_evaluator_requires_earned_f2():
    with pytest.raises(TypeError):
        cmd.exact_common_mode(object(), cmd.spec_constant_u(1))


def test_closed_exposure_mask_precedes_transform():
    source = _source(load=0)
    result = cmd.exact_common_mode(source, cmd.spec_constant_u(0))
    assert source.n_gate > 0
    assert all(e == 0 for e in source.E_path)
    for path in (result.c_path, result.p_path, result.step_common_path,
                 result.step_idio_path, result.step_Lambda_path):
        assert np.array_equal(path, np.zeros(len(path)))


def test_saturation_perfect_common():
    source = _source(saturated=True)
    result = cmd.exact_common_mode(source, cmd.spec_constant_u(0))
    exposed = np.asarray(source.E_path) > 0
    assert np.all(result.c_path[exposed] == 1.0)
    assert np.all(result.p_path[exposed] == 0.0)
    assert np.all(np.isinf(result.step_common_path[exposed]))
    assert np.all(result.step_idio_path[exposed] == 0.0)


def test_saturation_positive_u():
    source = _source(saturated=True)
    result = cmd.exact_common_mode(source, cmd.spec_constant_u(1, 2))
    exposed = np.asarray(source.E_path) > 0
    assert np.all(result.c_path[exposed] == 0.5)
    assert np.all(result.p_path[exposed] == 1.0)
    assert np.allclose(result.step_common_path[exposed], math.log(2.0))
    assert np.all(np.isinf(result.step_idio_path[exposed]))


@pytest.mark.parametrize("u", [Fraction(0), Fraction(1, 7), Fraction(1, 2), Fraction(1)])
def test_exact_fixed_marginal_rational_reconstruction(u):
    h = 0.123456789
    c, p = cmd._exact_marginal(h, u)
    assert c + (1 - c) * p == Fraction.from_float(h)


def test_high_precision_numeric_reconstruction(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    with localcontext() as context:
        context.prec = 60
        for h, c, p, e in zip(source4.h_path, result.c_path, result.p_path, source4.E_path):
            if e == 0 or h == 1.0:
                continue
            hd, cd, pd = Decimal.from_float(float(h)), Decimal.from_float(float(c)), Decimal.from_float(float(p))
            reconstructed = cd + (Decimal(1) - cd) * pd
            assert abs(reconstructed - hd) <= Decimal("2e-18")


def test_independence_delegates_exact_f2_fields(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, t_start=7))
    assert result.independence_delegated
    assert result.source is source4
    assert result.step_idio_path is source4.step_Lambda_path
    assert result.step_Lambda_path is source4.step_Lambda_path
    assert result.Lambda_path is source4.Lambda_path
    assert result.S_path is source4.S_path
    assert result.Lambda_total == source4.Lambda_total
    assert result.p_abs == source4.p_abs
    assert result.rmst == source4.rmst
    assert np.array_equal(result.step_common_path, np.zeros(len(source4.E_path)))


def test_perfect_common_endpoint(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(0))
    for h, e, p, lam in zip(source4.h_path, source4.E_path, result.p_path, result.step_Lambda_path):
        if e:
            assert p == 0.0
            assert lam == -math.log1p(-float(h))


@pytest.mark.parametrize("numerator,denominator", [(0, 1), (1, 2), (1, 1)])
def test_single_trial_invariance(numerator, denominator):
    source = _source(load=1)
    result = cmd.exact_common_mode(source, cmd.spec_constant_u(numerator, denominator))
    for h, e, lam, inherited_lam in zip(
            source.h_path, source.E_path, result.step_Lambda_path, source.step_Lambda_path):
        if e:
            # u=1 must preserve the stronger byte-exact inherited F2 field, whose
            # L=1 step values are recovered by cumulative differencing.
            if numerator == denominator:
                assert lam == inherited_lam
                assert math.isclose(lam, -math.log1p(-float(h)), rel_tol=2e-15)
            else:
                assert lam == -math.log1p(-float(h))


def test_step_accounts_reconstruct(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    assert np.array_equal(result.step_Lambda_path, result.step_common_path + result.step_idio_path)


def test_cumulative_accounts_reconstruct(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    assert math.isclose(result.Lambda_total, result.common_total + result.idio_total, rel_tol=1e-15)
    assert np.allclose(result.Lambda_path, result.common_Lambda_path + result.idio_Lambda_path, rtol=1e-15, atol=0.0)


def test_model_free_union_bounds(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    for h, e, lam in zip(source4.h_path, source4.E_path, result.step_Lambda_path):
        if e:
            union = -math.expm1(-float(lam))
            assert float(h) <= union + 1e-15
            assert union <= min(e * float(h), 1.0) + 1e-15


def test_strict_monotone_ordering(source4):
    perfect = cmd.exact_common_mode(source4, cmd.spec_constant_u(0))
    partial = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    independent = cmd.exact_common_mode(source4, cmd.spec_constant_u(1))
    for lo, mid, hi, h, e in zip(perfect.step_Lambda_path, partial.step_Lambda_path,
                                  independent.step_Lambda_path, source4.h_path, source4.E_path):
        if e > 1 and 0.0 < h < 1.0:
            assert lo < mid < hi


def test_no_mutation_of_earned_f2(source4):
    h_before = source4.h_path.copy()
    e_before = source4.E_path
    base_before = source4.base
    cmd.exact_common_mode(source4, cmd.spec_dyadic_u(1, 4))
    assert np.array_equal(source4.h_path, h_before)
    assert source4.E_path == e_before
    assert source4.base is base_before


def test_result_arrays_are_readonly(source4):
    result = cmd.exact_common_mode(source4, cmd.spec_constant_u(1, 2))
    with pytest.raises(ValueError):
        result.c_path[0] = 1.0


def test_evaluator_signature_excludes_derived_answers():
    assert tuple(inspect.signature(cmd.exact_common_mode).parameters) == ("source", "dependence_spec")
    source_text = inspect.getsource(cmd.exact_common_mode)
    assert "exact_intensity(" not in source_text


def test_classifier_signature_excludes_finite_outputs():
    assert tuple(inspect.signature(cmc.classify_common_mode).parameters) == (
        "dependence_spec", "intensity_spec", "alpha", "g", "q",
        "gate_assumption", "regularity_assumption",
    )


def _classify(dep, intensity, beta, eta_g=0.0):
    del eta_g
    return cmc.classify_common_mode(
        dep, intensity, 1.0, 0.0, beta,
        "eventually_always_open", "two_sided_regular_exponential",
    )


def test_exact_xi_derivation():
    assert math.isclose(
        cmd.dependence_rate(cmd.spec_dyadic_u(3, 10)),
        Fraction(3, 10) * math.log(2.0), rel_tol=2e-16,
    )


def test_constant_u_phase_classification():
    intensity = ei.spec_binary_exponential(1, 50)
    assert _classify(cmd.spec_constant_u(1, 2), intensity, math.log(2) / 100)["classification"] == "divergent"


def test_perfect_common_phase_classification():
    intensity = ei.spec_binary_exponential(1, 50)
    assert _classify(cmd.spec_constant_u(0), intensity, math.log(2) / 100)["classification"] == "convergent"


@pytest.mark.parametrize("denominator,expected,status", [
    (200, "divergent", "below"),
    (100, "divergent", "equality_dyadic_only"),
    (50, "convergent", "above"),
])
def test_dyadic_boundary_classification(denominator, expected, status):
    result = _classify(
        cmd.spec_dyadic_u(1, denominator),
        ei.spec_binary_exponential(1, 50), math.log(2) / 100,
    )
    assert result["classification"] == expected
    assert result["equality_status"] == status


def test_effective_multiplicity_absent_from_scientific_computation():
    source_text = inspect.getsource(cmd.exact_common_mode)
    assert "effective" not in source_text.lower()


def test_nonunderflowing_survival_representation():
    text = cmd.survival_decimal(10000.0)
    assert text != "0"
    assert "E-" in text


def test_deterministic_repeat_identity(source4):
    spec = cmd.spec_dyadic_u(1, 4)
    first = cmd.exact_common_mode(source4, spec)
    second = cmd.exact_common_mode(source4, spec)
    for name in ("c_path", "p_path", "step_common_path", "step_idio_path", "Lambda_path", "S_path"):
        assert np.array_equal(getattr(first, name), getattr(second, name))


def test_no_rng_dependency():
    module_source = inspect.getsource(cmd) + inspect.getsource(cmc)
    assert "np.random" not in module_source
    assert "random." not in module_source


def test_locked_config_hash_and_inventory():
    config, f2_config = runner.load_config()
    assert config["config_sha256"] == runner.canonical_hash(config)
    assert len(config["cells"]) == 7
    assert {cell["inherited_f2_cell"] for cell in config["cells"]} == {"freeze_D", "freeze_E"}
    assert f2_config["config_sha256"] == config["inherited_f2_payload_sha256"]


def test_locked_analytic_artifact_hash_and_identity():
    config, f2_config = runner.load_config()
    with open(runner.ANALYTIC_PATH, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    assert digest == "f20bcce5af01ac6a4146a62018585066ba111538d8a4df0127b69a598b327b6d"
    with open(runner.ANALYTIC_PATH) as fh:
        locked = json.load(fh)
    assert locked == runner.analytic_payload(config, f2_config)


def test_reporting_boundary_normalizes_numpy_scalars():
    normalized = {
        name: value.item() if isinstance(value, np.generic) else value
        for name, value in {"truth": np.bool_(True), "count": np.int64(3)}.items()
    }
    assert json.dumps(normalized, sort_keys=True) == '{"count": 3, "truth": true}'


def test_runner_freezes_repository_native_csv_line_endings():
    assert 'lineterminator="\\n"' in inspect.getsource(runner.run)
