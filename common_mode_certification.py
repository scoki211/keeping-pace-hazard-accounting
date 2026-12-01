"""Independent H2 phase classifier from locked infinite specifications only."""

import math

import common_mode_dependence as cmd
import exposure_intensity as ei


def classify_common_mode(dependence_spec, intensity_spec, alpha, g, q,
                         gate_assumption, regularity_assumption):
    """Classify H1 regular families without accepting any finite scientific result."""
    if not isinstance(dependence_spec, cmd.DependenceSpec):
        raise TypeError("dependence_spec must be DependenceSpec")
    if not isinstance(intensity_spec, ei.IntensitySpec):
        raise TypeError("intensity_spec must be IntensitySpec")
    if gate_assumption != "eventually_always_open":
        raise ValueError("classifier requires eventually_always_open gate authority")
    if regularity_assumption != "two_sided_regular_exponential":
        raise ValueError("classifier requires the frozen two-sided regularity premise")
    alpha = float(alpha)
    g = float(g)
    q = float(q)
    if not all(math.isfinite(x) for x in (alpha, g, q)) or alpha <= 0.0:
        raise ValueError("alpha, g, q must be finite and alpha positive")
    beta = alpha * (q - g)
    eta = ei.exponential_rate(intensity_spec)
    xi = cmd.dependence_rate(dependence_spec)

    if dependence_spec.kind == "constant_u":
        u = dependence_spec.numerator / dependence_spec.denominator
        if u == 0.0:
            classification = "convergent" if beta > 0.0 else "divergent"
            reason = "perfect commonality removes multiplicity; beta>0 is summable"
            endpoint = "perfect_common"
        else:
            classification = "convergent" if beta > eta else "divergent"
            reason = "fixed positive idiosyncratic share retains beta>eta boundary"
            endpoint = "independence" if u == 1.0 else "fixed_partial"
        equality_status = "not_applicable"
    else:
        margin = beta + xi - eta
        tolerance = 1e-12 * max(1.0, abs(beta), abs(eta), abs(xi))
        if margin > tolerance:
            classification = "convergent"
            reason = "beta+xi>eta under two-sided regular exponential comparability"
            equality_status = "above"
        elif margin < -tolerance:
            classification = "divergent"
            reason = "beta+xi<eta under two-sided regular exponential comparability"
            equality_status = "below"
        else:
            classification = "divergent"
            reason = "locked dyadic equality has Theta(1) idiosyncratic summands"
            equality_status = "equality_dyadic_only"
        endpoint = "increasing_commonality"

    return {
        "classification": classification,
        "reason": reason,
        "authority_type": "asymptotic_theorem",
        "beta": beta,
        "eta": eta,
        "xi": xi,
        "endpoint_status": endpoint,
        "equality_status": equality_status,
        "gate_assumption": gate_assumption,
        "regularity_assumption": regularity_assumption,
        "dependence_kind": dependence_spec.kind,
        "intensity_kind": intensity_spec.kind,
    }
