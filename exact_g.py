"""Milestone M3-C1: EXACT (RNG-free) G-only absorption dynamics.

EXACT-CLOSURE THEOREM (proved from source; see docs/M3_C1_...md and test_m3c1.py).
Under G-only control (I off: f=0; H off: m=1) the per-step Pareto draw x enters the
scientific state ONLY through (a) the terminal absorption test severity>=S* and (b)
the adaptive-reference update reference<-lam*reference+(1-lam)*severity. With f=0 a
trigger retires nothing and with m=1 it leaves rho=1, so the trigger has NO downstream
action and `reference` is FUTURE-CAUSALLY INERT (it feeds only the trigger predicate).
The single remaining state transition is routine retirement
    n_retired <- min(n_retired+1, M_t)
which fires on every SURVIVED incident. Therefore, CONDITIONAL ON SURVIVAL, for any
prospectively fixed deterministic capability path C_t:
    M_t = ceil(M0 * C_t^kappa)              deterministic
    n_retired,t                             deterministic (survival-conditioned)
    I_t = 1[M_t - n_retired,t > 0]          deterministic
    h_t = I_t * min(1, (S*/C_t)^(-alpha))   deterministic   (rho=1)
and the FULL survival law is exact:
    S_t = prod_{j<=t} (1 - h_j),  R_t = 1 - S_t,
    Lambda_t = sum_{j<=t: I_j=1} -log(1-h_j)   (exact +inf when some h_j=1).

Consequence: the G-only scientific problem needs NO Monte Carlo. This module computes
the exact deterministic survival-conditioned trajectory and the exact survival law.

Faithfulness anchors (asserted in tests): one-step hazard == hazard.one_step_hazard;
routine retirement / opportunity gating / cap == absorption_dynamics.simulate; and the
exact survival curve matches a stochastic sample from time_varying_g.simulate_3l_tv
within sampling error.
"""

import math

import numpy as np

import absorption_dynamics as ad
from hazard import one_step_hazard
from chain_1d import cumhaz_term

BARRIER = (1.0 - ad.BARRIER_QUANTILE) ** (-1.0 / ad.ALPHA)
ALPHA = ad.ALPHA
M0 = ad.M0
KAPPA = ad.KAPPA
T_HORIZON = ad.T_HORIZON


class ExactGResult:
    """Exact G-only (+ optional autonomous safety Q, + optional deterministic
    integer arrivals a_t) trajectory + survival law. All per-step arrays are length
    T, 1-indexed by t-1. The trajectory is the SURVIVAL-CONDITIONED deterministic
    path (valid because reference is future-causally inert under f=0,m=1, Q is
    exogenous/deterministic, and arrivals a_t are exogenous/deterministic).

    M3-E2 arrival fields:
      arrivals   : the supplied integer arrival schedule a_t (None => a_t==0).
      A_path     : cumulative arrivals A_t = sum_{u<=t} a_u (int; all-zero if None).
      Mtot_path  : total reachable stock M_t^total = M_t^C + A_t (== M_path if None).
    M_path retains the CAPABILITY-generated stock M_t^C (C-only), so M3-C1/D2
    behaviour is unchanged and `Mtot_path == M_path` byte-identically when arrivals
    is None or all-zero."""
    __slots__ = ("logC", "C_path", "M_path", "nret_path", "avail_path",
                 "I_path", "h_path", "S_path", "Lambda_path",
                 "logQ", "Q_path",
                 "arrivals", "A_path", "Mtot_path",
                 "p_abs", "rmst", "Lambda_total",
                 "first_dead_t", "first_persistent_dead_t", "hazard_reaches_one_t",
                 "n_opportunities")

    def survival_at(self, t):
        """S_t (P survive through step t); t in 0..T. S_0 = 1."""
        if t <= 0:
            return 1.0
        return float(self.S_path[t - 1])


def _validate_arrivals(arrivals, t_horizon):
    """M3-E2 §2/§10: arrivals a_t must be a length-T schedule of NONNEGATIVE INTEGER
    COUNTS (a_t in N_0). a_t is a discrete opportunity count, NOT an exposure rate or
    fractional hazard mass. Returns an int64 array, or None for the null path.
    Callers supply ONLY a_t; `available`, `I_t`, `n_retired` are never caller-set."""
    if arrivals is None:
        return None
    a = np.asarray(arrivals)
    if a.shape != (t_horizon,):
        raise ValueError("arrivals must have shape (t_horizon,)=(%d,), got %s"
                         % (t_horizon, a.shape))
    if not np.all(np.isfinite(a)):
        raise ValueError("arrivals must be finite")
    af = np.asarray(a, dtype=float)
    if not np.all(af >= 0.0):
        raise ValueError("arrivals a_t must be nonnegative (a_t in N_0)")
    if not np.all(af == np.floor(af)):
        raise ValueError("arrivals a_t must be INTEGER counts (a_t in N_0); "
                         "fractional exposure intensity lambda_t is a different "
                         "construct and is not permitted here")
    ai = np.asarray(af, dtype=np.int64)
    if np.all(ai == 0):
        return None      # all-zero schedule reduces to the null path byte-identically
    return ai


def exact_g_only(logC, logQ=None, arrivals=None, t_horizon=T_HORIZON, m0=M0,
                 kappa=KAPPA, alpha=ALPHA, barrier=BARRIER):
    """Exact G-only (+ optional autonomous safety Q, + optional deterministic
    integer arrivals a_t) dynamics for deterministic capability path `logC`
    (length T), OPTIONAL deterministic autonomous safety-capability path `logQ`
    (length T; None => Q==1 everywhere, byte-identical to the M3-C1 G-only
    evaluator), and OPTIONAL deterministic capability-INDEPENDENT arrival schedule
    `arrivals` = a_t (length T, a_t in N_0; None or all-zero => byte-identical to the
    no-arrival evaluator).

    M3-E2 EXACT-CLOSURE (proved in docs/M3_E1_...md §20): a DETERMINISTIC integer
    arrival schedule a_t enters the scientific state ONLY through the reachable stock
        M_t^total = M_t^C + A_t,   A_t = sum_{u<=t} a_u   (start of step t),
    changing available_t = M_t^total - n_retired,t and the routine-retirement cap
    (min(n_retired+1, M_t^total)). It reads NEITHER the Pareto draw x NOR incident
    history, so the M3-C1/D2 closure proof is untouched and the full survival law
    stays EXACT (RNG-free). Arrivals do NOT touch hazard (C/Q only), the absorption
    test, or the absorption-before-retirement ordering.

    M3-D2 EXACT-CLOSURE (proved in docs/M3_D1_...md §22 and extended in test_m3d2.py):
    autonomous safety `Q(t)` enters the scientific state ONLY through consequence
    mitigation, exactly as the reactive `rho` slot of `hazard.one_step_hazard`:
        severity = C_t * x / (Q_t * rho_t)   ->(rho=1)->   C_t * x / Q_t,
    so absorption is `x >= S* Q_t / C_t` and, conditional on survival,
        h_t = I_t * min(1, (S* Q_t / C_t)^(-alpha)) = I_t * min(1, e^(-alpha B_t)),
        B_t = log(S* Q_t / C_t) = log S* + logQ_t - logC_t.
    `Q` does NOT touch reachable modes M_t, routine retirement, or the opportunity
    gate (all C-only), so the M3-C1 closure proof is untouched: with I off (f=0) and
    reactive H off (rho=1), `reference` is future-causally inert and the full survival
    law is EXACT (RNG-free).

    Returns ExactGResult. rho == 1 throughout (reactive H off); no trigger action (I off).
    """
    logC = np.asarray(logC, dtype=float)
    C_path = np.exp(logC)
    # reachable modes M_t = ceil(M0 * C^kappa); clip before the int64 cast so an
    # astronomically large C (only reachable in extended-horizon asymptotic
    # DIAGNOSTICS, never in the T=400 scientific range where C<=e^16) cannot
    # overflow the cast. The clip is far above any modes count that affects the
    # gate: once M dwarfs n_retired the opportunity is open regardless.
    M_real = m0 * C_path ** kappa
    M_CAP = 1 << 60      # ~1.15e18, below int64 max; >> any scientific-range M_t
    M_path = np.ceil(np.minimum(M_real, float(M_CAP))).astype(np.int64)
    # M3-E2 deterministic integer arrivals: A_t = cumsum(a_t); M_t^total = M_t^C+A_t.
    arr = _validate_arrivals(arrivals, t_horizon)
    if arr is None:
        A_path = np.zeros(t_horizon, dtype=np.int64)
        Mtot_path = M_path                          # alias: byte-identical, C-only
    else:
        A_path = np.cumsum(arr)                     # integer cumulative count
        Mtot_path = M_path + A_path
    if logQ is None:
        logQ_arr = None
        Q_path = np.ones(t_horizon, dtype=float)
    else:
        logQ_arr = np.asarray(logQ, dtype=float)
        Q_path = np.exp(logQ_arr)

    nret_path = np.zeros(t_horizon, dtype=np.int64)
    avail_path = np.zeros(t_horizon, dtype=np.int64)
    I_path = np.zeros(t_horizon, dtype=np.int8)
    h_path = np.zeros(t_horizon, dtype=float)
    S_path = np.zeros(t_horizon, dtype=float)
    Lambda_path = np.zeros(t_horizon, dtype=float)

    n_retired = 0
    S = 1.0
    Lam = 0.0
    n_opp = 0
    first_dead_t = -1
    hazard_reaches_one_t = -1

    for t in range(1, t_horizon + 1):
        C = C_path[t - 1]
        # total reachable stock at start of step t: capability-generated modes plus
        # cumulative capability-INDEPENDENT arrivals (A_t includes a_t, available at t
        # -- source-ordering, M3-E1 §10/§11). available stays DERIVED (never caller-set).
        M = int(Mtot_path[t - 1])
        available = M - n_retired
        avail_path[t - 1] = available
        nret_path[t - 1] = n_retired

        if available <= 0:
            # dead step: no incident, h=0; survival unchanged
            if first_dead_t < 0:
                first_dead_t = t
            S_path[t - 1] = S
            Lambda_path[t - 1] = Lam
            continue

        I_path[t - 1] = 1
        n_opp += 1
        # exact one-step hazard; Q folded into the mitigation (rho_predraw) slot of
        # hazard.one_step_hazard exactly as reactive rho would be. logQ=None => the
        # literal 1.0 is passed, byte-identical to the M3-C1 G-only evaluator.
        Q_t = 1.0 if logQ_arr is None else float(Q_path[t - 1])
        h = one_step_hazard(C, Q_t, True, barrier, alpha)
        h_path[t - 1] = h
        if h >= 1.0 and hazard_reaches_one_t < 0:
            hazard_reaches_one_t = t

        Lam += cumhaz_term(h)          # exact +inf at h>=1
        S *= (1.0 - h)                 # survival-conditioned product
        S_path[t - 1] = S
        Lambda_path[t - 1] = Lam

        # survival-conditioned routine retirement (fires on every survived incident)
        n_retired = min(n_retired + 1, M)

    # first PERSISTENT dead step: smallest t with available<=0 for ALL t'>=t
    # (-1 if the final step is still alive, i.e. no persistent-dead suffix).
    first_persistent_dead_t = -1
    for t in range(t_horizon, 0, -1):
        if avail_path[t - 1] > 0:
            break
        first_persistent_dead_t = t

    # RMST = E[min(T_abs, T)] = sum_{t=0}^{T-1} S_t  (S_0 = 1)
    rmst = 1.0 + float(np.sum(S_path[:t_horizon - 1]))
    p_abs = 1.0 - S

    res = ExactGResult()
    res.logC = logC
    res.C_path = C_path
    res.logQ = logQ_arr
    res.Q_path = Q_path
    res.M_path = M_path
    res.arrivals = arr
    res.A_path = A_path
    res.Mtot_path = Mtot_path
    res.nret_path = nret_path
    res.avail_path = avail_path
    res.I_path = I_path
    res.h_path = h_path
    res.S_path = S_path
    res.Lambda_path = Lambda_path
    res.p_abs = p_abs
    res.rmst = rmst
    res.Lambda_total = Lam
    res.first_dead_t = first_dead_t
    res.first_persistent_dead_t = first_persistent_dead_t
    res.hazard_reaches_one_t = hazard_reaches_one_t
    res.n_opportunities = n_opp
    return res
