"""
Exact one-step barrier-crossing hazard for the absorption_dynamics model.

This is an OFFLINE / ORACLE-SIDE diagnostic. It is not part of the scientific
simulation and adds no randomness; it recomputes, from state retained at a
checkpoint (or at the absorbing step), the exact probability that the draw
taken at that step crossed the absorbing barrier.

Derivation. Within a live period (available > 0) the severity is

    severity = capability * X / rho,    X ~ Pareto(alpha),  P(X >= x) = x**(-alpha)  for x >= 1.

Absorption is severity >= barrier, i.e. X >= barrier * rho / capability. Writing
the threshold ratio

    r = barrier * rho_predraw / capability,

the exact pre-draw one-step absorption probability is

    h = P(X >= r) = r**(-alpha)   if r >= 1,
                  = 1             if r < 1   (the barrier sits at or below the
                                             Pareto support floor X = 1, so the
                                             next incident is certain to cross).

When available <= 0 no incident occurs, no draw is taken, and h = 0.

`rho_predraw` is the rho that scaled the draw (the pre-trigger value), which is
exactly the StepEvent.rho_predraw field.
"""


def one_step_hazard(capability, rho_predraw, available_positive, barrier, alpha):
    """
    Exact one-step barrier-crossing probability for a single timestep.

    Parameters
    ----------
    capability : float          C_t = exp(g*t) at the step.
    rho_predraw : float         rho that scaled the step's draw (pre-trigger).
    available_positive : bool   whether available > 0 at the step (an incident,
                                and therefore a draw, occurred).
    barrier : float             absolute barrier S* (constant within a run).
    alpha : float               Pareto tail index of the multiplier X.

    Returns
    -------
    float in [0, 1].
    """
    if not available_positive:
        return 0.0
    ratio = barrier * rho_predraw / capability
    if ratio <= 1.0:
        return 1.0
    return ratio ** (-alpha)


def hazard_from_event(event, barrier, alpha):
    """Convenience wrapper: compute the one-step hazard from a StepEvent."""
    return one_step_hazard(
        capability=event.capability,
        rho_predraw=event.rho_predraw,
        available_positive=event.available > 0,
        barrier=barrier,
        alpha=alpha,
    )
