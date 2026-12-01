"""Read-only survival-mass projections from an earned M3-F2 result."""

from dataclasses import dataclass
from fractions import Fraction
import math

import exposure_intensity as ei


@dataclass(frozen=True)
class SurvivalMassSummary:
    cut: int
    horizon: int
    lambda_prefix: float
    lambda_interval: float
    lambda_horizon: float
    lambda_prefix_exact: Fraction
    lambda_interval_exact: Fraction
    lambda_horizon_exact: Fraction
    survival_at_cut: float
    survival_at_horizon: float


def summarize(result, cut, horizon=None):
    """Project prefix/[cut,H] mass without mutating or redefining ``result``.

    Arrays are indexed by t-1.  ``survival_at_cut`` means survival to the start
    of step ``cut``, matching M3-G1's S_T=exp(-Lambda_<T) convention.
    """
    if not isinstance(result, ei.ExactIntensityResult):
        raise TypeError("result must be an earned ExactIntensityResult")
    available_horizon = len(result.step_Lambda_path)
    if horizon is None:
        horizon = available_horizon
    if isinstance(horizon, bool) or not isinstance(horizon, int) \
            or not 1 <= horizon <= available_horizon:
        raise ValueError("horizon must be an integer within the earned result")
    if isinstance(cut, bool) or not isinstance(cut, int) or not 1 <= cut <= horizon:
        raise ValueError("cut must be an integer in 1..horizon")

    prefix = 0.0 if cut == 1 else float(result.Lambda_path[cut - 2])
    total = float(result.Lambda_path[horizon - 1])
    interval = total - prefix
    # A difference of two binary64 cumulative values need not itself be a binary64
    # number whose rounded sum with the prefix returns an odd-ulp total.  Preserve
    # the inherited values as exact rationals and derive the exact complement there.
    prefix_exact = Fraction.from_float(prefix)
    total_exact = Fraction.from_float(total)
    interval_exact = total_exact - prefix_exact
    s_cut = 1.0 if cut == 1 else float(result.S_path[cut - 2])
    s_horizon = float(result.S_path[horizon - 1])
    if math.isnan(interval) or interval < 0.0:
        raise ArithmeticError("invalid projected interval hazard")
    return SurvivalMassSummary(
        cut=cut,
        horizon=horizon,
        lambda_prefix=prefix,
        lambda_interval=interval,
        lambda_horizon=total,
        lambda_prefix_exact=prefix_exact,
        lambda_interval_exact=interval_exact,
        lambda_horizon_exact=total_exact,
        survival_at_cut=s_cut,
        survival_at_horizon=s_horizon,
    )
