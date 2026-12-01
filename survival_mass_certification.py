"""Independent analytic tail certificates for M3-G2-B.

The public functions accept locked mathematical primitives, never scientific
result objects.  Certificates are compared with causal output only by the runner.
"""

import math

import survival_mass_math as smm


def inherited_barrier(alpha, barrier_quantile):
    alpha = float(alpha)
    quantile = float(barrier_quantile)
    if not math.isfinite(alpha) or alpha <= 0.0 or not 0.0 < quantile < 1.0:
        raise ValueError("invalid inherited barrier primitives")
    return (1.0 - quantile) ** (-1.0 / alpha)


def onset_hazard(alpha, barrier_quantile, logc=0.0, logq=0.0):
    barrier = inherited_barrier(alpha, barrier_quantile)
    value = (barrier * math.exp(float(logq) - float(logc))) ** (-float(alpha))
    return min(1.0, value)


def exponential_rate(schedule):
    kind = schedule["kind"]
    if kind in {"one", "constant", "polynomial"}:
        return 0.0
    if kind in {"binary_exponential", "binary_exponential_over_power"}:
        return math.log(2.0) * int(schedule["bit_num"]) / int(schedule["bit_den"])
    raise ValueError(f"unknown schedule kind: {kind}")


def _geometric_remainder_bounds(a, decay, amplitude, n_evaluated):
    ratio = math.exp(-decay)
    first = amplitude * a * math.exp(-decay * n_evaluated)
    lower = first / (1.0 - ratio)
    upper = lower / (1.0 - a * math.exp(-decay * n_evaluated))
    return lower, upper


def constant_tail_certificate(a, beta, load, n_evaluated, epsilon):
    """Exact-series interval plus a geometric remainder after a finite horizon."""
    if not 0.0 < a < 1.0 or beta <= 0.0 or load < 1 or n_evaluated < 1:
        raise ValueError("invalid constant-tail primitives")
    total = 0.0
    m = 0
    while True:
        m += 1
        total += load * a ** m / (m * -math.expm1(-m * beta))
        omitted = (load * a ** (m + 1)
                   / ((m + 1) * (1.0 - a) * -math.expm1(-beta)))
        if omitted <= epsilon:
            break
        if m > 100000:
            raise RuntimeError("constant-tail certificate failed to meet epsilon")
    rem_lower, rem_upper = _geometric_remainder_bounds(
        a, beta, float(load), n_evaluated,
    )
    return {
        "authority_type": "certified_approximation",
        "analytic_class": "convergent",
        "beta": beta,
        "eta": 0.0,
        "delta": beta,
        "tail_total_lower": total,
        "tail_total_upper": total + omitted,
        "series_terms": m,
        "certified_error": omitted,
        "remainder_lower": rem_lower,
        "remainder_upper": rem_upper,
    }


def staircase_certificate(a, beta, eta, n_evaluated):
    delta = beta - eta
    if not 0.0 < a < 1.0 or delta <= 0.0 or n_evaluated < 1:
        raise ValueError("staircase certificate requires a in (0,1), delta>0")
    denom = -math.expm1(-delta)
    lower = (a / 2.0) / denom
    upper = (a / (1.0 - a)) / denom
    decay = math.exp(-delta * n_evaluated)
    return {
        "authority_type": "certified_bound",
        "analytic_class": "convergent",
        "beta": beta,
        "eta": eta,
        "delta": delta,
        "tail_total_lower": lower,
        "tail_total_upper": upper,
        "remainder_lower": lower * decay,
        "remainder_upper": upper * decay,
        "bound_strength": "strict_lower_nonstrict_upper",
    }


def _canonical_polynomial_prefix(beta, order, n_evaluated):
    return math.fsum((n + 1) ** order * math.exp(-beta * n)
                     for n in range(n_evaluated))


def polynomial_certificate(a, beta, order, n_evaluated):
    if not 0.0 < a < 1.0 or beta <= 0.0 or order not in (0, 1, 2):
        raise ValueError("invalid polynomial certificate primitives")
    canonical = smm.polynomial_geometric_total(1.0, beta, order)
    canonical_remainder = max(
        0.0, canonical - _canonical_polynomial_prefix(beta, order, n_evaluated),
    )
    return {
        "authority_type": "certified_bound",
        "analytic_class": "convergent",
        "beta": beta,
        "eta": 0.0,
        "delta": beta,
        "polynomial_order": order,
        "tail_total_lower": a * canonical,
        "tail_total_upper": a * canonical / (1.0 - a),
        "remainder_lower": a * canonical_remainder,
        "remainder_upper": a * canonical_remainder / (1.0 - a),
        "canonical_F": canonical,
    }


def _critical_load(n, block, power):
    j = n // block
    numerator = 1 << j
    denominator = (1 + j) ** power
    return max(1, numerator // denominator)


def _critical_j0(power):
    for j in range(1, 100000):
        log_x = j * math.log(2.0) - power * math.log1p(j)
        ratio = 2.0 * ((j + 1.0) / (j + 2.0)) ** power
        if log_x >= math.log(2.0) and ratio >= 1.0:
            return j
    raise RuntimeError("failed to establish critical monotone block onset")


def critical_certificate(a, beta, block, power, n_evaluated):
    if not 0.0 < a < 1.0 or block < 1 or power <= 1 or n_evaluated < 1:
        raise ValueError("invalid critical certificate primitives")
    if n_evaluated % block:
        raise ValueError("critical certification horizon must end on a full block")
    expected_beta = math.log(2.0) / block
    if not math.isclose(beta, expected_beta, rel_tol=0.0, abs_tol=1e-15):
        raise ValueError("critical beta must match the block exponential rate")
    j0 = _critical_j0(power)
    if n_evaluated // block < j0:
        raise ValueError("bounded horizon must reach the certified blockwise tail")

    prefix_n = j0 * block
    prefix = math.fsum(
        _critical_load(n, block, power)
        * -math.log1p(-a * math.exp(-beta * n))
        for n in range(prefix_n)
    )
    block_factor = math.fsum(2.0 ** (-s / block) for s in range(block))
    first_m = j0 + 1
    series_lower = first_m ** (1.0 - power) / (power - 1.0)
    series_upper = j0 ** (1.0 - power) / (power - 1.0)
    total_lower = prefix + (a / 2.0) * block_factor * series_lower
    total_upper = prefix + (a / (1.0 - a)) * block_factor * series_upper

    first_remaining_m = n_evaluated // block + 1
    rem_series_lower = first_remaining_m ** (1.0 - power) / (power - 1.0)
    rem_series_upper = (first_remaining_m - 1) ** (1.0 - power) / (power - 1.0)
    return {
        "authority_type": "certified_bound",
        "analytic_class": "convergent",
        "beta": beta,
        "eta": beta,
        "delta": 0.0,
        "critical_power": power,
        "certified_block_onset": j0,
        "tail_total_lower": total_lower,
        "tail_total_upper": total_upper,
        "remainder_lower": (a / 2.0) * block_factor * rem_series_lower,
        "remainder_upper": (a / (1.0 - a)) * block_factor * rem_series_upper,
    }


def finite_exposure_certificate(a, n_exposure):
    if not 0.0 < a < 1.0 or n_exposure < 1:
        raise ValueError("invalid finite-exposure primitives")
    total = int(n_exposure) * -math.log1p(-a)
    return {
        "authority_type": "exact_analytic_infinite_total",
        "analytic_class": "convergent",
        "beta": 0.0,
        "eta": 0.0,
        "delta": None,
        "n_exposure": int(n_exposure),
        "tail_total_lower": total,
        "tail_total_upper": total,
        "remainder_lower": 0.0,
        "remainder_upper": 0.0,
        "exact_lambda_infinity": total,
    }


def certify_cell(cell, settings):
    """Certify one locked cell without accepting any scientific result."""
    alpha = float(settings["alpha"])
    a = onset_hazard(
        alpha, settings["barrier_quantile"],
        settings["onset_logC"], settings["onset_logQ"],
    )
    horizon = int(settings["horizon"])
    cut = int(cell["cut"])
    n_evaluated = horizon - cut + 1
    family = cell["certificate_family"]
    beta = alpha * (float(cell["q_post"]) - float(cell["g_post"]))
    schedule = cell["schedule"]

    if family in {"constant", "identical_tail"}:
        cert = constant_tail_certificate(
            a, beta, int(schedule.get("constant", 1)), n_evaluated,
            float(settings["epsilon_lambda"]),
        )
    elif family == "staircase":
        cert = staircase_certificate(
            a, beta, exponential_rate(schedule), n_evaluated,
        )
    elif family == "polynomial":
        order = 0 if schedule["kind"] == "one" else int(schedule["degree"])
        cert = polynomial_certificate(a, beta, order, n_evaluated)
    elif family == "critical":
        cert = critical_certificate(
            a, beta, int(schedule["bit_den"]), int(schedule["power"]),
            n_evaluated,
        )
    elif family == "finite_exposure":
        n_exposure = int(settings["m0"]) + int(cell["arrivals"]["count"])
        cert = finite_exposure_certificate(a, n_exposure)
    else:
        raise ValueError(f"unknown certificate family: {family}")
    return {
        "cell_id": cell["cell_id"],
        "arm": cell["arm"],
        "cut": cut,
        "onset_hazard": a,
        "theorem_strength": cell["theorem_strength"],
        "premises": cell["premises"],
        **cert,
    }
