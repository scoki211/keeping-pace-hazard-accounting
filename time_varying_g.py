"""Milestone M3-C1: source-faithful TIME-VARYING capability-growth carrier.

WHY THIS MODULE. The locked scientific core `absorption_dynamics.simulate` and the
M3-B clone `three_lever.simulate_3l` both take a SCALAR growth rate `g` and compute
`capability = exp(g*t)`. They cannot express a growth trajectory that CHANGES partway
through a run (permanent post-t0 slowdown, temporary slowdown, full pause, resumption,
rebound). M3-C requires a time-varying `g(t)`. This module provides:

  * `logcap_path(segments, T)` -- the M3-C source-faithful discrete capability path:
    a piecewise-affine, SEGMENT-ANCHORED accumulated log-capability. It reproduces the
    core's `exp(g*t)` BYTE-IDENTICALLY for a constant single segment (a naive per-step
    cumulative sum does NOT -- it drifts ~1e-13 from g*t and can flip a ceil()).
  * schedule builders for the M3-C1 intervention families (A-E).
  * `simulate_3l_tv(...)` -- a faithful STOCHASTIC clone of `three_lever.simulate_3l`,
    identical step-for-step EXCEPT that capability is read from a supplied logC path.
    Byte-identical to the M3-B clone / core whenever logC encodes a constant g. Retains
    the full stochastic recursion and the combined I/H trigger for future M3-C2 use.

The scientific authority for M3-C1 is the EXACT evaluator in `exact_g.py`; this module
is for conformance, qualification, and (future) M3-C2 dynamic interactions.

No RNG is introduced beyond the established time-indexed shock vector U (transition_1b
CRN schedule). The scientific core is not modified.
"""

import math

import numpy as np

import absorption_dynamics as ad
from hazard import one_step_hazard
from chain_1d import cumhaz_term

BARRIER = (1.0 - ad.BARRIER_QUANTILE) ** (-1.0 / ad.ALPHA)   # S* = 517947.47...
CANON_LAM = 0.95
CANON_THETA = 1.0
SCALING_CAP = ad.SCALING_CAP     # 64.0
ALPHA = ad.ALPHA                 # 0.7
M0 = ad.M0                       # 20
KAPPA = ad.KAPPA                 # 0.8
T_HORIZON = ad.T_HORIZON         # 400


# ---------------------------------------------------------------------------
# Segment-anchored piecewise-affine log-capability (M3-C source-faithful form)
# ---------------------------------------------------------------------------

def logcap_path(segments, t_horizon=T_HORIZON):
    """Exact discrete log-capability for a piecewise-constant growth schedule.

    `segments` is an ordered list of (start_step, rate) with start_step in 1..T
    (1-based) and the FIRST segment starting at step 1. Segment k applies rate
    g^(k) on steps [t^(k), t^(k+1)) (the last segment runs to T). Within segment k:

        logC_t = L_k + g^(k) * (t - t^(k)_anchor),

    where the anchor is the (step, logC) pair at the END of the previous segment,
    L_0 = 0 at step 0. For a single constant segment (start=1, rate=g) this yields
    logC_t = 0 + g*(t-0) = g*t EXACTLY (one float multiply, identical to the core's
    `g*t`), which is the byte-identity requirement. A naive cumulative sum does NOT
    satisfy this.
    """
    if not segments or segments[0][0] != 1:
        raise ValueError("segments must be non-empty and start at step 1")
    starts = [s for s, _ in segments]
    if any(starts[i] >= starts[i + 1] for i in range(len(starts) - 1)):
        raise ValueError("segment start steps must be strictly increasing")
    if any(s < 1 or s > t_horizon for s in starts):
        raise ValueError("segment start steps must lie in 1..T")

    logC = np.empty(t_horizon, dtype=float)
    anchor_step = 0        # logC at step 0 is 0
    anchor_L = 0.0
    n = len(segments)
    for k in range(n):
        start, rate = segments[k]
        end = segments[k + 1][0] - 1 if k + 1 < n else t_horizon   # inclusive
        for t in range(start, end + 1):
            logC[t - 1] = anchor_L + rate * (t - anchor_step)
        # advance anchor to the end of this segment (exact endpoint)
        anchor_L = anchor_L + rate * (end - anchor_step)
        anchor_step = end
    return logC


# ---------------------------------------------------------------------------
# Intervention-family schedule builders (M3-C1 families A-E)
# ---------------------------------------------------------------------------

def seg_const(g0):
    """Regime / no-intervention baseline: constant g0."""
    return [(1, g0)]


def seg_perm_slowdown(g0, s, t0):
    """Family A: g0 for t<t0, s*g0 for t>=t0 (permanent post-t0 slowdown)."""
    if t0 <= 1:
        return [(1, s * g0)]
    return [(1, g0), (t0, s * g0)]


def seg_temp_slowdown(g0, s, t0, t1):
    """Family B: g0 (t<t0), s*g0 (t0<=t<t1), g0 (t>=t1). Full pause is s=0."""
    segs = []
    if t0 > 1:
        segs.append((1, g0))
    segs.append((t0, s * g0))
    if t1 <= T_HORIZON:
        segs.append((t1, g0))
    return segs


def seg_pause(g0, t0, t1):
    """Family C: full pause on [t0,t1), resume g0."""
    return seg_temp_slowdown(g0, 0.0, t0, t1)


def seg_rebound(g0, s, t0, t1, r):
    """Family D: temporary slowdown/pause on [t0,t1), then rebound r*g0 after t1."""
    segs = []
    if t0 > 1:
        segs.append((1, g0))
    segs.append((t0, s * g0))
    if t1 <= T_HORIZON:
        segs.append((t1, r * g0))
    return segs


def seg_perm_lower(g0, s, t0, t1, g_post):
    """Family E: temporary slowdown on [t0,t1), then permanent lower slope g_post."""
    segs = []
    if t0 > 1:
        segs.append((1, g0))
    segs.append((t0, s * g0))
    if t1 <= T_HORIZON:
        segs.append((t1, g_post))
    return segs


def d_eq(s, D):
    """Equivalent pure capability delay of a temporary slowdown (s,D): (1-s)*D."""
    return (1.0 - s) * D


# ---------------------------------------------------------------------------
# Stochastic time-varying harness (faithful three_lever clone; logC-driven)
# ---------------------------------------------------------------------------

class TVResult:
    __slots__ = ("absorbed", "absorbed_at", "n_triggers", "n_h_triggers",
                 "final_rho", "time_to_cap",
                 "h_path", "I_path", "nret_path", "avail_path", "rho_path",
                 "last_t")

    def restricted_survival(self, t_max=T_HORIZON):
        return self.absorbed_at if self.absorbed else t_max

    # --- M3-C2 analysis helpers (mirror three_lever.Traj; pure projection) ---
    def lambda_over(self, lo, hi, t_prefix):
        """Cumulative log-hazard over t in [lo, min(hi, t_prefix)] (1-indexed).
        Exact +inf preserved (h=1)."""
        top = min(hi, t_prefix)
        lam = 0.0
        hp = self.h_path
        for i in range(lo - 1, top):
            h = hp[i]
            if h != 0.0:
                lam += cumhaz_term(h)
        return lam

    def n_open(self, lo, hi, t_prefix):
        top = min(hi, t_prefix)
        if top < lo:
            return 0
        return int(np.sum(self.I_path[lo - 1:top]))

    def absorbed_within(self, lo, hi, t_prefix):
        if not self.absorbed:
            return 0
        top = min(hi, t_prefix)
        return 1 if (lo <= self.absorbed_at <= top) else 0


def simulate_3l_tv(logC, U, f=0.0, m=1.0, lam=CANON_LAM, theta=CANON_THETA,
                   t_horizon=T_HORIZON, m0=M0, kappa=KAPPA, alpha=ALPHA,
                   barrier=BARRIER, scaling_cap=SCALING_CAP, logQ=None):
    """Faithful three-lever recursion with capability read from `logC` (length T)
    and OPTIONAL deterministic autonomous safety `logQ` (M3-D2; None => Q==1,
    byte-identical to the M3-C1/C2 harness).

    Identical step-for-step to `three_lever.simulate_3l` EXCEPT capability is
    `exp(logC[t-1])` instead of `exp(g*t)`, and autonomous safety `Q_t=exp(logQ[t-1])`
    is folded into the consequence-mitigation channel exactly as reactive `rho`:
    effective mitigation = `rho * Q_t`, so `severity = C_t * x / (rho * Q_t)` and the
    absorption test / one-step hazard use `rho_predraw * Q_t`. `Q` does NOT touch the
    opportunity gate, reachable modes, or the trigger. f = rate block fraction (0 =>
    I off); m = severity multiplier (1 => H off). Uses time-indexed shock U[t-1].

    This is a CONFORMANCE harness only; the M3-D2 scientific authority is the exact
    RNG-free evaluator `exact_g.exact_g_only(logC, logQ)`.
    """
    n_retired = 0
    reference = 1.0
    rho = 1.0
    n_triggers = 0
    n_h_triggers = 0
    time_to_cap = -1

    h_path = np.zeros(t_horizon, dtype=float)
    I_path = np.zeros(t_horizon, dtype=np.int8)
    nret_path = np.zeros(t_horizon, dtype=np.int64)
    avail_path = np.zeros(t_horizon, dtype=np.int64)
    rho_path = np.zeros(t_horizon, dtype=float)

    absorbed = False
    absorbed_at = -1
    last_t = 0

    for t in range(1, t_horizon + 1):
        last_t = t
        capability = math.exp(logC[t - 1])                     # C_t (time-varying)
        reachable = int(math.ceil(m0 * capability ** kappa))   # M_t
        available = reachable - n_retired                      # start-of-step
        avail_path[t - 1] = available
        nret_path[t - 1] = n_retired
        rho_path[t - 1] = rho          # start-of-step (pre-trigger) protective state

        if available <= 0:
            continue

        I_path[t - 1] = 1
        Q_t = 1.0 if logQ is None else math.exp(logQ[t - 1])
        rho_at_draw = rho
        mit_at_draw = rho * Q_t                     # effective mitigation = rho * Q
        x = (1.0 - U[t - 1]) ** (-1.0 / alpha)
        severity = capability * x / mit_at_draw

        h = one_step_hazard(capability, mit_at_draw, True, barrier, alpha)
        h_path[t - 1] = h

        if severity >= barrier:            # absorption BEFORE remediation
            absorbed = True
            absorbed_at = t
            break

        if severity - reference > theta:   # combined trigger
            n_triggers += 1
            if f > 0.0:
                block = max(1, int(f * reachable))
                n_retired = min(n_retired + block, reachable)
            if m > 1.0:
                n_h_triggers += 1
                new_rho = min(rho * m, scaling_cap)
                if new_rho >= scaling_cap and time_to_cap < 0:
                    time_to_cap = t
                rho = new_rho

        n_retired = min(n_retired + 1, reachable)   # routine +1
        reference = lam * reference + (1.0 - lam) * severity

    res = TVResult()
    res.absorbed = absorbed
    res.absorbed_at = absorbed_at
    res.n_triggers = n_triggers
    res.n_h_triggers = n_h_triggers
    res.final_rho = rho
    res.time_to_cap = time_to_cap
    res.h_path = h_path
    res.I_path = I_path
    res.nret_path = nret_path
    res.avail_path = avail_path
    res.rho_path = rho_path
    res.last_t = last_t
    return res
