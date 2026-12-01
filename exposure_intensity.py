"""M3-F2 deterministic nonbinary exposure intensity.

This module extends the exact M3-E2 evaluator without modifying its stock, arrival,
gate, or retirement recursion.  The inherited evaluator earns I_t.  A validated
deterministic schedule earns L_t.  Only :func:`exact_intensity` earns E_t=I_t*L_t
and the aggregate independent-trial survival law.

The scientific evaluator contains no asymptotic boundary logic.  The independent
analytic route is :func:`classify_asymptotic`, which consumes only a schedule
specification, alpha, g, q, and an explicit gate assumption.  It never consumes a
finite-horizon result.

Schedules use Python arbitrary-precision integers.  They are never clipped and no
trial is enumerated.  If a finite aggregate log-hazard cannot be represented by the
repository's float-valued exact-survival arrays, evaluation fails loudly rather
than silently changing the schedule.
"""

from dataclasses import dataclass
from decimal import Decimal, localcontext
import math

import numpy as np

import absorption_dynamics as ad
import exact_g as ex


_KINDS = {
    "one",
    "constant",
    "polynomial",
    "binary_exponential",
    "binary_exponential_over_power",
}


@dataclass(frozen=True)
class IntensitySpec:
    """Validated primitive authority for a deterministic integer load schedule.

    The mathematical kinds deliberately contain no theorem verdict labels.  Load is
    one before ``t_start`` so all retained F2 cells share the inherited prehistory.

    ``binary_exponential`` is ``2**floor(bit_num*u/bit_den)``.
    ``binary_exponential_over_power`` divides that numerator by
    ``(1 + u//residual_scale)**power`` and floors, with a minimum load of one.
    Here ``u=t-t_start >= 0``.  The latter is asymptotic to an exponential with
    rate ``log(2)*bit_num/bit_den`` times a ``u**(-power)`` residual.
    """

    kind: str
    t_start: int
    constant: int = 1
    degree: int = 0
    bit_num: int = 0
    bit_den: int = 1
    power: int = 0
    residual_scale: int = 1

    def __post_init__(self):
        if self.kind not in _KINDS:
            raise ValueError("unknown deterministic intensity kind: %r" % self.kind)
        for name in ("t_start", "constant", "degree", "bit_num", "bit_den",
                     "power", "residual_scale"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError("%s must be an integer" % name)
        if self.t_start < 1:
            raise ValueError("t_start must be >= 1")
        if self.constant < 0:
            raise ValueError("constant load must be nonnegative")
        if self.degree < 0 or self.bit_num < 0 or self.power < 0:
            raise ValueError("degree, bit_num, and power must be nonnegative")
        if self.bit_den <= 0 or self.residual_scale <= 0:
            raise ValueError("bit_den and residual_scale must be positive")
        if self.kind == "constant" and self.degree != 0:
            raise ValueError("constant schedules do not accept a polynomial degree")
        if self.kind == "polynomial" and self.degree < 1:
            raise ValueError("polynomial degree must be >= 1")
        if self.kind in {"binary_exponential", "binary_exponential_over_power"} \
                and self.bit_num < 1:
            raise ValueError("exponential schedules require bit_num >= 1")
        if self.kind == "binary_exponential_over_power" and self.power < 1:
            raise ValueError("residual power must be >= 1")


def spec_one(t_start=1):
    return IntensitySpec("one", t_start)


def spec_constant(load, t_start=1):
    return IntensitySpec("constant", t_start, constant=load)


def spec_polynomial(degree, t_start=1):
    return IntensitySpec("polynomial", t_start, degree=degree)


def spec_binary_exponential(bit_num, bit_den, t_start=1):
    return IntensitySpec(
        "binary_exponential", t_start, bit_num=bit_num, bit_den=bit_den,
    )


def spec_binary_exponential_over_power(
        bit_num, bit_den, power, residual_scale=1, t_start=1):
    return IntensitySpec(
        "binary_exponential_over_power", t_start,
        bit_num=bit_num, bit_den=bit_den, power=power,
        residual_scale=residual_scale,
    )


def _load_at(spec, t):
    if t < spec.t_start or spec.kind == "one":
        return 1
    u = t - spec.t_start
    if spec.kind == "constant":
        return spec.constant
    if spec.kind == "polynomial":
        return (u + 1) ** spec.degree
    bit_exponent = (spec.bit_num * u) // spec.bit_den
    numerator = 1 << bit_exponent
    if spec.kind == "binary_exponential":
        return numerator
    denominator = (1 + u // spec.residual_scale) ** spec.power
    return max(1, numerator // denominator)


def build_load(spec, t_horizon):
    """Compile ``spec`` to a tuple of exact Python nonnegative integers."""
    if not isinstance(spec, IntensitySpec):
        raise TypeError("intensity must be a validated IntensitySpec")
    if isinstance(t_horizon, bool) or not isinstance(t_horizon, int):
        raise TypeError("t_horizon must be an integer")
    if t_horizon < 1:
        raise ValueError("t_horizon must be positive")
    if spec.t_start > t_horizon:
        raise ValueError("intensity t_start lies beyond the evaluation horizon")
    load = tuple(_load_at(spec, t) for t in range(1, t_horizon + 1))
    if any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in load):
        raise AssertionError("schedule compiler produced a non-integer/negative load")
    return load


class ExactIntensityResult:
    """Exact aggregate F2 result plus the authoritative inherited M3-E2 result."""

    __slots__ = (
        "base", "intensity_spec", "L_path", "E_path",
        "N_gate_path", "N_trial_path", "step_Lambda_path",
        "Lambda_path", "S_path", "Lambda_total", "p_abs", "rmst",
    )

    @property
    def h_path(self):
        return self.base.h_path

    @property
    def I_path(self):
        return self.base.I_path

    @property
    def n_gate(self):
        return int(self.N_gate_path[-1])

    @property
    def n_trial(self):
        return self.N_trial_path[-1]


def project_m3e2(result):
    """Return the exact inherited result; projection used by the nested-null gate."""
    if not isinstance(result, ExactIntensityResult):
        raise TypeError("expected ExactIntensityResult")
    return result.base


def _finite_int_times_float(count, value):
    """Multiply exactly counted trials by a float term, failing on float overflow."""
    if count == 0 or value == 0.0:
        return 0.0
    if not math.isfinite(value) or value < 0.0:
        raise ValueError("expected a finite nonnegative one-trial log-hazard")
    # Obtain log(count) from its leading bits: converting a very large Python int
    # directly to float may itself overflow.  This is only a representability test;
    # it does not redefine or clip the load.
    bits = count.bit_length()
    shift = max(0, bits - 53)
    leading = count >> shift
    log_count = math.log(float(leading)) + shift * math.log(2.0)
    if log_count + math.log(value) > math.log(np.finfo(float).max):
        raise OverflowError(
            "finite aggregate log-hazard exceeds float representation; "
            "reduce the bounded horizon or add an explicit wider representation"
        )
    try:
        return math.ldexp(float(leading) * value, shift)
    except OverflowError as exc:
        raise OverflowError(
            "finite aggregate log-hazard exceeds float representation; "
            "reduce the bounded horizon or add an explicit wider representation"
        ) from exc


def survival_decimal(log_hazard, precision=18):
    """Certified non-underflowing decimal representation of ``exp(-log_hazard)``.

    The aggregate log-hazard remains the primary computed quantity.  This function
    exponentiates its exact binary64 value with an arbitrary-exponent Decimal
    context, so a finite log-hazard is never misreported as zero merely because a
    binary64 probability underflows.  Mathematical +infinity maps to exact zero.
    """
    value = float(log_hazard)
    if math.isnan(value) or value < 0.0:
        raise ValueError("log_hazard must be nonnegative")
    if math.isinf(value):
        return "0"
    if isinstance(precision, bool) or not isinstance(precision, int) or precision < 2:
        raise ValueError("precision must be an integer >= 2")
    with localcontext() as context:
        context.prec = precision
        context.Emin = -999999999999999999
        context.Emax = 999999999999999999
        survival = (-Decimal.from_float(value)).exp()
        return format(survival, ".%dE" % (precision - 1))


def exact_intensity(logC, intensity_spec, logQ=None, arrivals=None,
                    t_horizon=ad.T_HORIZON, m0=ad.M0, kappa=ad.KAPPA,
                    alpha=ad.ALPHA, barrier=ex.BARRIER):
    """Evaluate deterministic independent parallel trials exactly and RNG-free.

    This signature intentionally has no parameters for E, I, availability,
    retirement, a theorem class, or a boundary verdict.  ``exact_g_only`` earns the
    complete inherited survival-conditioned M3-E2 path.  This function then compiles
    L and performs the sole authority operation E=I*L.
    """
    base = ex.exact_g_only(
        logC, logQ=logQ, arrivals=arrivals, t_horizon=t_horizon,
        m0=m0, kappa=kappa, alpha=alpha, barrier=barrier,
    )
    return aggregate_earned_base(base, intensity_spec)


def aggregate_earned_base(base, intensity_spec):
    """Apply the inherited F2 load/exposure transform to an earned E-style base.

    This boundary exists for upstream stock extensions whose complete gate and
    one-trial hazard paths have already been earned.  It accepts no caller paths,
    counts, hazards, or aggregate results: the sole inputs are an ``ExactGResult``
    and the same validated ``IntensitySpec`` used by :func:`exact_intensity`.
    """
    if not isinstance(base, ex.ExactGResult):
        raise TypeError("base must be an earned ExactGResult")
    t_horizon = len(base.I_path)
    if len(base.h_path) != t_horizon:
        raise ValueError("earned gate and hazard paths have inconsistent lengths")
    load = build_load(intensity_spec, t_horizon)
    actual = tuple(int(base.I_path[i]) * load[i] for i in range(t_horizon))

    n_gate_path = np.cumsum(base.I_path.astype(np.int64))
    n_trial_path = []
    n_trial = 0
    for count in actual:
        n_trial += count
        n_trial_path.append(n_trial)

    # Byte-exact M3-E2 nesting is a qualification requirement, not theorem logic.
    # Delegate the inherited numerical path when L is identically one.
    if all(x == 1 for x in load):
        step_lam = np.empty(t_horizon, dtype=float)
        previous = 0.0
        for i, cumulative in enumerate(base.Lambda_path):
            step_lam[i] = cumulative - previous
            previous = cumulative
        lam_path = base.Lambda_path.copy()
        survival_path = base.S_path.copy()
        lam_total = base.Lambda_total
        p_abs = base.p_abs
        rmst = base.rmst
    else:
        step_lam = np.zeros(t_horizon, dtype=float)
        lam_path = np.zeros(t_horizon, dtype=float)
        survival_path = np.zeros(t_horizon, dtype=float)
        cumulative = 0.0
        for i, (count, h) in enumerate(zip(actual, base.h_path)):
            if count == 0:
                term = 0.0
            elif h >= 1.0:
                term = math.inf
            else:
                term = _finite_int_times_float(count, -math.log1p(-float(h)))
            step_lam[i] = term
            cumulative += term
            lam_path[i] = cumulative
            survival_path[i] = 0.0 if math.isinf(cumulative) else math.exp(-cumulative)
        lam_total = float(lam_path[-1])
        p_abs = 1.0 - float(survival_path[-1])
        rmst = 1.0 + float(np.sum(survival_path[:-1]))

    result = ExactIntensityResult()
    result.base = base
    result.intensity_spec = intensity_spec
    result.L_path = load
    result.E_path = actual
    result.N_gate_path = n_gate_path
    result.N_trial_path = tuple(n_trial_path)
    result.step_Lambda_path = step_lam
    result.Lambda_path = lam_path
    result.S_path = survival_path
    result.Lambda_total = lam_total
    result.p_abs = p_abs
    result.rmst = rmst
    return result


def exponential_rate(spec):
    """Analytic exponential rate eta of the infinite schedule definition."""
    if spec.kind in {"one", "constant", "polynomial"}:
        return 0.0
    return math.log(2.0) * spec.bit_num / spec.bit_den


def classify_asymptotic(spec, alpha, g, q, gate_assumption):
    """Independent M3-F1 analytic classification; never reads an F2 result.

    The implemented families all have infinite positive scheduled multiplicity.
    Classification is currently certified only when the gate is explicitly assumed
    eventually always open, as in the locked sustained-arrival F2 design.
    """
    if not isinstance(spec, IntensitySpec):
        raise TypeError("spec must be IntensitySpec")
    if gate_assumption != "eventually_always_open":
        raise ValueError("classifier requires the proved eventually-always-open gate assumption")
    alpha = float(alpha)
    g = float(g)
    q = float(q)
    if not (math.isfinite(alpha) and math.isfinite(g) and math.isfinite(q)) or alpha <= 0:
        raise ValueError("alpha, g, q must be finite and alpha positive")
    beta = alpha * (q - g)
    eta = exponential_rate(spec)

    if beta <= 0.0:
        classification = "divergent"
        reason = "persistent positive/saturated one-trial hazard under infinite actual multiplicity"
    elif spec.kind in {"one", "constant", "polynomial"}:
        classification = "convergent"
        reason = "bounded/polynomial multiplicity is subexponential relative to beta>0"
    elif eta < beta and not math.isclose(eta, beta, rel_tol=1e-12, abs_tol=1e-15):
        classification = "convergent"
        reason = "eta<beta"
    elif eta > beta and not math.isclose(eta, beta, rel_tol=1e-12, abs_tol=1e-15):
        classification = "divergent"
        reason = "eta>beta"
    elif spec.kind == "binary_exponential_over_power" and spec.power > 1:
        classification = "convergent"
        reason = "critical residual sum t^-p converges for p>1"
    else:
        classification = "divergent"
        reason = "critical residual is nonsummable"

    return {
        "classification": classification,
        "reason": reason,
        "alpha": alpha,
        "g": g,
        "q": q,
        "beta": beta,
        "eta": eta,
        "gate_assumption": gate_assumption,
        "schedule_kind": spec.kind,
    }
