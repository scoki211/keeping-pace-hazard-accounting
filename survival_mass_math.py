"""Pure mathematical qualification helpers for M3-G2-B.

This module has no import edge to the causal evaluator.  Its canonical sequences
and identities are qualification authority only; they are never scientific input.
"""

from dataclasses import dataclass
from decimal import Decimal, localcontext
import math

from scipy.special import zeta


def _positive_finite(name, value):
    value = float(value)
    if not math.isfinite(value) or value <= 0.0:
        raise ValueError(f"{name} must be finite and positive")
    return value


def geometric_total(amplitude, delta):
    """Exact sum of amplitude*exp(-delta*n), n >= 0."""
    amplitude = _positive_finite("amplitude", amplitude)
    delta = _positive_finite("delta", delta)
    return amplitude / -math.expm1(-delta)


def polynomial_geometric_total(amplitude, beta, order):
    """Exact canonical A*F_k(beta) for k in {0,1,2}."""
    amplitude = _positive_finite("amplitude", amplitude)
    beta = _positive_finite("beta", beta)
    if isinstance(order, bool) or order not in (0, 1, 2):
        raise ValueError("order must be one of 0, 1, 2")
    r = math.exp(-beta)
    if order == 0:
        factor = 1.0 / (1.0 - r)
    elif order == 1:
        factor = 1.0 / (1.0 - r) ** 2
    else:
        factor = (1.0 + r) / (1.0 - r) ** 3
    return amplitude * factor


def critical_total(amplitude, power):
    """Exact canonical amplitude*zeta(power), power > 1."""
    amplitude = _positive_finite("amplitude", amplitude)
    power = _positive_finite("power", power)
    if power <= 1.0:
        raise ValueError("power must exceed one")
    return amplitude * float(zeta(power, 1.0))


@dataclass(frozen=True)
class FiniteAccounting:
    cut: int
    horizon: int
    lambda_prefix: float
    lambda_interval: float
    lambda_total: float


def finite_accounting(step_mass, cut):
    """Partition a finite 1-indexed path into t<cut and cut<=t<=H."""
    values = tuple(float(x) for x in step_mass)
    if not values or any(not math.isfinite(x) or x < 0.0 for x in values):
        raise ValueError("step_mass must be a nonempty finite nonnegative sequence")
    if isinstance(cut, bool) or not isinstance(cut, int) or not 1 <= cut <= len(values):
        raise ValueError("cut must be an integer in 1..H")
    prefix = math.fsum(values[:cut - 1])
    interval = math.fsum(values[cut - 1:])
    return FiniteAccounting(cut, len(values), prefix, interval, prefix + interval)


def survival_path(step_mass):
    """Survival through each step for an explicit finite hazard-mass path."""
    cumulative = 0.0
    path = []
    for value in step_mass:
        value = float(value)
        if not math.isfinite(value) or value < 0.0:
            raise ValueError("step mass must be finite and nonnegative")
        cumulative += value
        path.append(math.exp(-cumulative))
    if not path:
        raise ValueError("step_mass must be nonempty")
    return tuple(path)


def rmst(step_mass):
    """Repository convention: 1 + sum(S_t for t=1,...,H-1)."""
    path = survival_path(step_mass)
    return 1.0 + math.fsum(path[:-1])


def same_tail_ratio(prefix_a, prefix_b):
    """Exact positive-survival ratio after cancellation of a common finite tail."""
    prefix_a = float(prefix_a)
    prefix_b = float(prefix_b)
    if not (math.isfinite(prefix_a) and math.isfinite(prefix_b)):
        raise ValueError("prefix hazards must be finite")
    return math.exp(-(prefix_a - prefix_b))


def survival_interval(lambda_lower, lambda_upper, precision=24):
    """Map L<=Lambda<=U to non-underflowing exp(-U)<=S<=exp(-L)."""
    lower = float(lambda_lower)
    upper = float(lambda_upper)
    if not (math.isfinite(lower) and math.isfinite(upper)) or lower < 0.0 or upper < lower:
        raise ValueError("require finite 0 <= lambda_lower <= lambda_upper")
    if isinstance(precision, bool) or not isinstance(precision, int) or precision < 2:
        raise ValueError("precision must be an integer >= 2")
    with localcontext() as context:
        context.prec = precision
        context.Emin = -999999999999999999
        context.Emax = 999999999999999999
        s_lower = (-Decimal.from_float(upper)).exp()
        s_upper = (-Decimal.from_float(lower)).exp()
    return s_lower, s_upper
