"""M3-H2 marginal-preserving within-step common-mode dependence.

The scientific entry point :func:`exact_common_mode` accepts only an already-earned
M3-F2 ``ExactIntensityResult`` and a validated deterministic ``DependenceSpec``.
It never calls the F2 evaluator and never changes inherited hazard or multiplicity.
"""

from dataclasses import dataclass
from fractions import Fraction
import math

import numpy as np

import exposure_intensity as ei


_KINDS = {"constant_u", "dyadic_staircase_u"}


@dataclass(frozen=True)
class DependenceSpec:
    """Exact primitive authority for the remaining idiosyncratic share ``u``.

    ``constant_u`` uses ``numerator/denominator`` from ``t_start`` onward.
    ``dyadic_staircase_u`` uses
    ``2**(-floor(rate_num*(t-t_start)/rate_den))``.  Before ``t_start``, both
    families are exactly one, preserving the inherited independent prehistory.
    """

    kind: str
    t_start: int
    numerator: int = 1
    denominator: int = 1
    rate_num: int = 0
    rate_den: int = 1

    def __post_init__(self):
        if self.kind not in _KINDS:
            raise ValueError(f"unknown dependence kind: {self.kind!r}")
        for name in ("t_start", "numerator", "denominator", "rate_num", "rate_den"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} must be an integer")
        if self.t_start < 1:
            raise ValueError("t_start must be >= 1")
        if self.denominator <= 0 or self.rate_den <= 0:
            raise ValueError("denominators must be positive")
        if self.kind == "constant_u":
            if not 0 <= self.numerator <= self.denominator:
                raise ValueError("constant u requires 0 <= numerator <= denominator")
            if self.rate_num != 0 or self.rate_den != 1:
                raise ValueError("constant u does not accept staircase-rate fields")
        else:
            if self.rate_num <= 0:
                raise ValueError("dyadic staircase requires rate_num > 0")
            if (self.numerator, self.denominator) != (1, 1):
                raise ValueError("dyadic staircase does not accept constant-u fields")


def spec_constant_u(numerator, denominator=1, t_start=1):
    return DependenceSpec("constant_u", t_start, numerator, denominator)


def spec_dyadic_u(rate_num, rate_den, t_start=1):
    return DependenceSpec(
        "dyadic_staircase_u", t_start, rate_num=rate_num, rate_den=rate_den,
    )


def _u_at(spec, t):
    if t < spec.t_start:
        return Fraction(1, 1)
    if spec.kind == "constant_u":
        return Fraction(spec.numerator, spec.denominator)
    n = t - spec.t_start
    exponent = (spec.rate_num * n) // spec.rate_den
    return Fraction(1, 1 << exponent)


def build_u(spec, t_horizon):
    """Compile a validated specification to exact rational ``u_t`` values."""
    if not isinstance(spec, DependenceSpec):
        raise TypeError("dependence must be a validated DependenceSpec")
    if isinstance(t_horizon, bool) or not isinstance(t_horizon, int):
        raise TypeError("t_horizon must be an integer")
    if t_horizon < 1:
        raise ValueError("t_horizon must be positive")
    if spec.t_start > t_horizon:
        raise ValueError("dependence t_start lies beyond the evaluation horizon")
    return tuple(_u_at(spec, t) for t in range(1, t_horizon + 1))


def dependence_rate(spec):
    """Return theorem-side xi derived solely from the infinite u specification."""
    if not isinstance(spec, DependenceSpec):
        raise TypeError("spec must be DependenceSpec")
    if spec.kind == "constant_u":
        return 0.0
    return math.log(2.0) * spec.rate_num / spec.rate_den


def _readonly(values):
    result = np.asarray(values, dtype=float)
    result.setflags(write=False)
    return result


def _exact_marginal(h, u):
    """Derive c,p as exact rationals and assert the fixed-marginal identity."""
    h_exact = Fraction.from_float(float(h))
    c_exact = (1 - u) * h_exact
    p_exact = u * h_exact / (1 - c_exact)
    if c_exact + (1 - c_exact) * p_exact != h_exact:
        raise AssertionError("exact fixed-marginal reconstruction failed")
    return c_exact, p_exact


@dataclass(frozen=True)
class ExactCommonModeResult:
    """Immutable H2 fields layered over the earned F2 result held in ``source``."""

    source: ei.ExactIntensityResult
    dependence_spec: DependenceSpec
    u_path: tuple
    omega_path: tuple
    c_path: np.ndarray
    p_path: np.ndarray
    step_common_path: np.ndarray
    step_idio_path: np.ndarray
    step_Lambda_path: np.ndarray
    common_Lambda_path: np.ndarray
    idio_Lambda_path: np.ndarray
    Lambda_path: np.ndarray
    S_path: np.ndarray
    common_total: float
    idio_total: float
    Lambda_total: float
    p_abs: float
    rmst: float
    fixed_marginal_verified: bool
    independence_delegated: bool


def _is_independence(u_path):
    return all(value == 1 for value in u_path)


def exact_common_mode(source, dependence_spec):
    """Apply exact marginal-preserving dependence after an earned F2 evaluation."""
    if not isinstance(source, ei.ExactIntensityResult):
        raise TypeError("source must be an earned ExactIntensityResult")
    if not isinstance(dependence_spec, DependenceSpec):
        raise TypeError("dependence_spec must be a validated DependenceSpec")
    horizon = len(source.E_path)
    if len(source.h_path) != horizon:
        raise ValueError("inherited h/E paths have inconsistent lengths")
    u_path = build_u(dependence_spec, horizon)
    omega_path = tuple(1 - value for value in u_path)

    c_values = []
    p_values = []
    common_steps = []
    idio_steps = []
    fixed_ok = True

    for count, h_raw, u in zip(source.E_path, source.h_path, u_path):
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError("inherited E must contain nonnegative Python integers")
        h = float(h_raw)
        if not math.isfinite(h) or not 0.0 <= h <= 1.0:
            raise ValueError("inherited h must lie in [0,1]")
        if count == 0:
            c_values.append(0.0)
            p_values.append(0.0)
            common_steps.append(0.0)
            idio_steps.append(0.0)
            continue

        if h == 1.0:
            if u == 0:
                c_values.append(1.0)
                p_values.append(0.0)
                common_steps.append(math.inf)
                idio_steps.append(0.0)
            else:
                u_float = float(u)
                c_values.append(1.0 - u_float)
                p_values.append(1.0)
                common_steps.append(-math.log(u_float))
                idio_steps.append(math.inf)
            continue

        c_exact, p_exact = _exact_marginal(h, u)
        fixed_ok = fixed_ok and c_exact + (1 - c_exact) * p_exact == Fraction.from_float(h)
        c = float(c_exact)
        p = float(p_exact)
        common = -math.log1p(-c)
        if count == 1:
            one_trial = -math.log1p(-h)
            idio = one_trial - common
        else:
            idio = ei._finite_int_times_float(count, -math.log1p(-p))
        c_values.append(c)
        p_values.append(p)
        common_steps.append(common)
        idio_steps.append(idio)

    c_path = _readonly(c_values)
    p_path = _readonly(p_values)
    common_step = _readonly(common_steps)

    if _is_independence(u_path):
        # This is the exact inherited-null delegation, not a recomputation.
        idio_step = source.step_Lambda_path
        total_step = source.step_Lambda_path
        common_cumulative = _readonly(np.zeros(horizon, dtype=float))
        idio_cumulative = source.Lambda_path
        total_cumulative = source.Lambda_path
        survival = source.S_path
        common_total = 0.0
        idio_total = source.Lambda_total
        total = source.Lambda_total
        p_abs = source.p_abs
        rmst = source.rmst
        delegated = True
    else:
        idio_step = _readonly(idio_steps)
        total_steps = []
        common_cum = []
        idio_cum = []
        total_cum = []
        survival_values = []
        common_running = 0.0
        idio_running = 0.0
        total_running = 0.0
        for common, idio in zip(common_step, idio_step):
            step_total = float(common) + float(idio)
            common_running += float(common)
            idio_running += float(idio)
            total_running += step_total
            total_steps.append(step_total)
            common_cum.append(common_running)
            idio_cum.append(idio_running)
            total_cum.append(total_running)
            survival_values.append(0.0 if math.isinf(total_running) else math.exp(-total_running))
        total_step = _readonly(total_steps)
        common_cumulative = _readonly(common_cum)
        idio_cumulative = _readonly(idio_cum)
        total_cumulative = _readonly(total_cum)
        survival = _readonly(survival_values)
        common_total = float(common_cumulative[-1])
        idio_total = float(idio_cumulative[-1])
        total = float(total_cumulative[-1])
        p_abs = 1.0 - float(survival[-1])
        rmst = 1.0 + float(np.sum(survival[:-1]))
        delegated = False

    return ExactCommonModeResult(
        source=source,
        dependence_spec=dependence_spec,
        u_path=u_path,
        omega_path=omega_path,
        c_path=c_path,
        p_path=p_path,
        step_common_path=common_step,
        step_idio_path=idio_step,
        step_Lambda_path=total_step,
        common_Lambda_path=common_cumulative,
        idio_Lambda_path=idio_cumulative,
        Lambda_path=total_cumulative,
        S_path=survival,
        common_total=common_total,
        idio_total=idio_total,
        Lambda_total=total,
        p_abs=p_abs,
        rmst=rmst,
        fixed_marginal_verified=fixed_ok,
        independence_delegated=delegated,
    )


def survival_decimal(log_hazard, precision=18):
    """Use the inherited certified non-underflowing survival representation."""
    return ei.survival_decimal(log_hazard, precision)
