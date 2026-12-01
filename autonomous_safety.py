"""Milestone M3-D2: deterministic autonomous-safety `Q(t)` machinery + exact
race-dynamics analysis helpers.

Scope (frozen by the M3-D2 mandate and the refined M3-D1 theory):
  * autonomous safety capability Q(t) = Q0 * exp(int_0^t q(u) du), Q0 = 1;
  * reactive I OFF, reactive H OFF (rho == 1), Q does NOT touch reachable modes,
    the opportunity gate, alarms, or observability;
  * Q enters ONLY through consequence mitigation:
        h_t = I_t * min(1, (S* Q_t / C_t)^(-alpha)).
The scientific authority is the EXACT RNG-free evaluator `exact_g.exact_g_only(logC,
logQ)` (M3-C1 closure, extended to a deterministic logQ path in M3-D2). This module
adds NO randomness and does NOT modify the scientific core.

Capability logC uses `time_varying_g.logcap_path` (the M3-C1 segment-anchored
piecewise-affine form, byte-identical to g*t for a constant segment). Autonomous
safety logQ REUSES the SAME qualified representation (Q0 = 1 => logQ0 = 0), so the
constant-q byte-identity is inherited from M3-C1. Q rate schedules are ADDITIVE
(baseline q0 with an added Delta q during a window), unlike the multiplicative g
slowdowns; the dedicated builders below express that.

Four distinct quantities (refined M3-D1 taxonomy; never conflated):
    Z_t  = logQ_t - logC_t                 absolute safety margin      (Zdot = q - g)
    dZ_t = Z_int,t - Z_base,t              relative intervention stock (frozen at equal rates)
    B_t  = log S* + Z_t = log(S* Q/C)      absolute hazard buffer      (Bdot = q - g; h = e^{-alpha B})
    Zdot = q - g                           race flow
"""

import math

import numpy as np

import absorption_dynamics as ad
import time_varying_g as tv
import exact_g as ex
from chain_1d import cumhaz_term

T_HORIZON = ad.T_HORIZON
ALPHA = ad.ALPHA
BARRIER = tv.BARRIER                 # S* = 517947.47...
LOG_BARRIER = math.log(BARRIER)      # log S* = 13.1576...

# Re-export the qualified capability path so callers use ONE representation.
logcap_path = tv.logcap_path


# ---------------------------------------------------------------------------
# Autonomous-safety rate-schedule builders (ADDITIVE q; segment-affine logQ)
# ---------------------------------------------------------------------------
# All return an ordered [(start_step, rate)] list consumable by logcap_path, which
# accumulates logQ from the anchor logQ0 = 0 (Q0 = 1). For a constant single segment
# (start=1, rate=q) this is byte-identical to q*t (M3-C1 QUAL H1/E14, inherited).

def seg_q_const(q0):
    """Baseline autonomous safety: constant rate q0 (q0 == 0 => Q == 1)."""
    return [(1, q0)]


def seg_q_accel(q0, dq, t0, t1):
    """Active safety acceleration: q0 (t<t0), q0+dq (t0<=t<t1), q0 (t>=t1).
    The Delta q ADDS to the baseline during the window only (temporary stock)."""
    segs = []
    if t0 > 1:
        segs.append((1, q0))
    segs.append((t0, q0 + dq))
    if t1 <= T_HORIZON:
        segs.append((t1, q0))
    return segs


def seg_q_perm_accel(q0, dq, t0):
    """Permanent safety-flow change: q0 (t<t0), q0+dq (t>=t0). Tests true regime
    escape (a persistent q change), distinct from temporary stock."""
    if t0 <= 1:
        return [(1, q0 + dq)]
    return [(1, q0), (t0, q0 + dq)]


def seg_q_shaped(q0, rates, bounds):
    """Shaped Delta q over a window for the safety-progress TIMING study.
    `bounds` = [t0, m1, m2, ..., t1] (k+1 breakpoints, k sub-intervals); `rates`
    = [r1,...,rk] the ADDED Delta q on each sub-interval. Baseline q0 outside
    [t0, t1). Total integrated progress E_Q = sum_i rates[i]*(bounds[i+1]-bounds[i]).
    Front/uniform/back-loaded profiles share E_Q but differ in temporal shape."""
    assert len(rates) == len(bounds) - 1
    t0 = bounds[0]
    t1 = bounds[-1]
    segs = []
    if t0 > 1:
        segs.append((1, q0))
    for i, r in enumerate(rates):
        segs.append((bounds[i], q0 + r))
    if t1 <= T_HORIZON:
        segs.append((t1, q0))
    return segs


def e_q_constant(dq, D):
    """Integrated autonomous safety progress for constant Delta q over D steps."""
    return dq * D


def dq_for_matched_eq(E_Q, s, D_eq):
    """Experiment B: constant Delta q that yields integrated progress E_Q over a
    slowdown of strength s with capability delay D_eq (window D = D_eq/(1-s)).
    For a full pause s=0, D=D_eq. Returns Delta q = E_Q / D = E_Q*(1-s)/D_eq."""
    D = D_eq if s == 0.0 else D_eq / (1.0 - s)
    return E_Q / D


# ---------------------------------------------------------------------------
# State-variable projections (pure functions of the deterministic paths)
# ---------------------------------------------------------------------------

def z_path(res):
    """Absolute safety margin Z_t = logQ_t - logC_t (length T)."""
    logQ = res.logQ if res.logQ is not None else np.zeros_like(res.logC)
    return logQ - res.logC


def b_path(res):
    """Absolute hazard buffer B_t = log S* + Z_t = log(S* Q_t / C_t)."""
    return LOG_BARRIER + z_path(res)


def dz_path(res_int, res_base):
    """Relative intervention safety stock dZ_t = Z_int,t - Z_base,t."""
    return z_path(res_int) - z_path(res_base)


def lambda_future_tail(res, t0):
    """Exact cumulative future log-hazard Lambda_future(t0) = sum_{t>=t0} I_t
    [-log(1-h_t)] over the EVALUATED horizon [t0, T] (finite-horizon diagnostic;
    the asymptotic classification is analytic, see classify_asymptotic)."""
    lam = 0.0
    hp = res.h_path
    for i in range(t0 - 1, len(hp)):
        h = hp[i]
        if h != 0.0:
            lam += cumhaz_term(h)
    return lam


def banked_survival(res_int, res_base, t_upto):
    """Banked survival = extra cumulative log-hazard AVOIDED by the intervention
    over [1, t_upto] relative to baseline: Lambda_base - Lambda_int (prior-hazard
    reduction). Orthogonal to the delay/catch-up/escape taxonomy."""
    top = min(t_upto, len(res_int.h_path))
    lam_i = 0.0
    lam_b = 0.0
    for i in range(top):
        hi = res_int.h_path[i]
        hb = res_base.h_path[i]
        if hi != 0.0:
            lam_i += cumhaz_term(hi)
        if hb != 0.0:
            lam_b += cumhaz_term(hb)
    if math.isinf(lam_b) or math.isinf(lam_i):
        return math.inf if math.isinf(lam_b) and not math.isinf(lam_i) else \
               (-math.inf if math.isinf(lam_i) and not math.isinf(lam_b) else 0.0)
    return lam_b - lam_i


# ---------------------------------------------------------------------------
# Threshold postponement (exact discrete + analytic prediction)
# ---------------------------------------------------------------------------

def threshold_crossing_step(res, B_level, t_from=1):
    """First step t>=t_from at which the absolute hazard buffer B_t <= B_level
    (i.e. hazard reaches h >= e^{-alpha B_level}); -1 if never within horizon.
    B_level = 0 is the saturation boundary (h=1)."""
    B = b_path(res)
    for t in range(t_from, len(B) + 1):
        if B[t - 1] <= B_level + 1e-12:
            return t
    return -1


def delta_t_threshold_analytic(dZ, g0, q0):
    """Analytic threshold postponement Delta T_threshold = dZ / (g0 - q0) (constant
    post-window rates, unsaturated open-opportunity region). Requires g0 > q0."""
    assert g0 > q0, "threshold postponement is defined for an adverse flow q0 < g0"
    return dZ / (g0 - q0)


def t_rel_catchup_analytic(dZ, g0, r):
    """Analytic rebound relative-catchup time T_rel_catchup = dZ / ((r-1) g0)
    (q0 CANCELS). Distinct from absolute-buffer erosion rate r*g0 - q0."""
    assert r > 1.0
    return dZ / ((r - 1.0) * g0)


# ---------------------------------------------------------------------------
# Asymptotic regime-escape classification (ANALYTIC; the finite extension below
# is a corroborating diagnostic only, never the authority)
# ---------------------------------------------------------------------------

def classify_asymptotic(g_post, q_post):
    """Asymptotic regime classification from the EVENTUAL (final-segment) constant
    rates, under the model's opportunity gate.

    Persistent open exposure requires g_post > 0 (M_t = ceil(M0 e^{kappa g t}) then
    grows without bound, so available = M_t - n_retired -> infinity and I_t = 1
    eventually forever). In that regime B_t = log S* + (q_post - g_post) t + const:
      * q_post > g_post: B_t -> +inf, h_t = e^{-alpha B_t} -> 0 geometrically,
        Lambda_future < inf  => REGIME ESCAPE (consequence channel), P(survive)>0.
      * q_post = g_post: B_t constant, h_t constant > 0, sum h = inf,
        Lambda_future = inf  => HAZARD STABILIZATION (not escape; absorption -> 1).
      * q_post < g_post: B_t -> -inf, h_t -> 1, Lambda_future = inf => no escape.

    Gate-mediated escape: g_post = 0 (capability frozen) => M_t frozen, routine
    retirement drives available -> 0 permanently => I_t = 0 eventually => the future
    hazard tail is 0 => Lambda_future < inf => GATE-MEDIATED ESCAPE regardless of q.
    """
    if g_post == 0.0:
        return {"regime": "gate_closure_escape", "lambda_future": "finite",
                "escape": True, "route": "permanent_gate_closure"}
    d = q_post - g_post
    if d > 0.0:
        return {"regime": "consequence_escape", "lambda_future": "finite",
                "escape": True, "route": "q_post>g_post"}
    if d == 0.0:
        return {"regime": "hazard_stabilization", "lambda_future": "infinite",
                "escape": False, "route": "none (q=g)"}
    return {"regime": "capability_dominated", "lambda_future": "infinite",
            "escape": False, "route": "none (q<g)"}


def lambda_future_extended(segs_g, segs_q, t0, horizon):
    """Corroborating DIAGNOSTIC: exact Lambda_future(t0) over a long finite
    extension `horizon` (>> T), from the eventual segment structure. NOT the
    asymptotic authority (classify_asymptotic is); used only to show the analytic
    convergence/divergence numerically."""
    lc = tv.logcap_path(segs_g, horizon)
    lq = tv.logcap_path(segs_q, horizon)
    e = ex.exact_g_only(lc, lq, t_horizon=horizon)
    return lambda_future_tail(e, t0), e
