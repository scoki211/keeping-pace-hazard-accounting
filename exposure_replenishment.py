"""Milestone M3-E2: deterministic capability-INDEPENDENT opportunity-arrival
machinery + exact discrete exposure-replenishment analysis helpers.

Scope (frozen by the M3-E2 mandate and the refined M3-E1 theory):
  * arrivals a_t in N_0 are INTEGER COUNTS of discrete new dangerous opportunities,
    NOT an exposure rate/intensity (fractional lambda_t is the DEFERRED nonbinary
    branch, M3-E1 §18); cumulative A_t = sum_{u<=t} a_u; total reachable stock
    M_t^total = M_t^C + A_t (additive form valid under the M3-E1 disjointness
    assumption, §10/U2).
  * the arrival state depends on NEITHER severity NOR incident history, so the
    M3-C1/D2 exact RNG-free closure survives (M3-E1 §20); the scientific authority
    is `exact_g.exact_g_only(logC, logQ, arrivals)`.
  * the binary gate is preserved (I_t in {0,1}); backlog magnitude does NOT change
    instantaneous hazard, only whether the gate is open (M3-E1 §17).

This module adds NO randomness and does NOT modify the scientific core. It provides:
  * integer arrival-schedule builders (finite / sparse-infinite / steady / bursty /
    drawdown) returning length-T int arrays;
  * analytic exposure-time generators tau_n for infinite schedules (the schedule
    definition -- NOT a long finite numerical extension -- is the asymptotic
    authority, M3-E1 §18);
  * frozen-backlog K_{t0}, exposure-count clock N_E(t), gate open/close event
    extraction;
  * the ANALYTIC replenishment asymptotic classifier;
  * catastrophe-time objects (geometric N, median/quantiles/mean of T_cat with the
    exact geometric-spacing divergence boundary c(1-p) >= 1, M3-E1 §19).
"""

import math

import numpy as np

import absorption_dynamics as ad
import time_varying_g as tv

T_HORIZON = ad.T_HORIZON
ALPHA = ad.ALPHA
M0 = ad.M0
KAPPA = ad.KAPPA
BARRIER = tv.BARRIER                 # S* = 517947.47...
LOG_BARRIER = math.log(BARRIER)      # log S* = 13.1576...


# ---------------------------------------------------------------------------
# Integer arrival-schedule builders (a_t in N_0; length-H int arrays)
# ---------------------------------------------------------------------------
# Every builder returns a length-`horizon` int64 array. a_t counts discrete new
# opportunities arriving at start of step t; a_t=0 is the canonical exhaustible null.

def a_zero(horizon=T_HORIZON):
    """Family A -- canonical exhaustible null: a_t = 0 for all t (no arrivals)."""
    return np.zeros(horizon, dtype=np.int64)


def a_finite_lump(count, t_arrive, horizon=T_HORIZON):
    """Family B -- finite arrivals concentrated at one step: a_{t_arrive}=count.
    A_inf^post = count."""
    a = np.zeros(horizon, dtype=np.int64)
    a[t_arrive - 1] = int(count)
    return a


def a_finite_spread(n_arrivals, t_start, gap, horizon=T_HORIZON):
    """Family B -- finite arrivals spread over time: one opportunity every `gap`
    steps, `n_arrivals` of them, starting at t_start. A_inf^post = n_arrivals."""
    a = np.zeros(horizon, dtype=np.int64)
    for i in range(n_arrivals):
        t = t_start + i * gap
        if 1 <= t <= horizon:
            a[t - 1] += 1
    return a


def a_sparse_linear(t_start, gap, horizon=T_HORIZON):
    """Family C -- sparse infinite (fixed large gap): a_t=1 at t_start, t_start+gap,
    ... forever. The finite array is a PREFIX; the infinite schedule is authoritative
    via tau_sparse_linear. N_E = infinity."""
    a = np.zeros(horizon, dtype=np.int64)
    t = t_start
    while t <= horizon:
        a[t - 1] += 1
        t += gap
    return a


def a_sparse_geometric(t_start, c, horizon=T_HORIZON):
    """Family C -- sparse infinite with GEOMETRICALLY growing gaps: the n-th arrival
    at t_start + round(c^n) (gaps ~ c^n grow without bound). Prefix only; the
    infinite schedule / tau_sparse_geometric is authoritative. Used to exhibit the
    E[T_cat] divergence boundary c(1-p) >= 1 (M3-E1 §19)."""
    a = np.zeros(horizon, dtype=np.int64)
    n = 1
    while True:
        t = t_start + int(round(c ** n))
        if t > horizon:
            break
        a[t - 1] += 1
        n += 1
    return a


def a_steady(t_start, rate=1, horizon=T_HORIZON):
    """Family D -- steady replenishment: a_t = rate (>=1) for all t >= t_start.
    rate=1 keeps the gate continuously open once the frozen backlog is reached
    (available >= M0 > 0). N_E = infinity, ~ linear in t."""
    a = np.zeros(horizon, dtype=np.int64)
    a[t_start - 1:] = int(rate)
    return a


def a_bursty(t_start, k, period, horizon=T_HORIZON, n_bursts=None):
    """Family E -- bursty replenishment: batches of k>1 arrivals every `period`
    steps from t_start. Tests backlog accumulation and the binary-gate limitation
    (large backlog does NOT raise per-step hazard). n_bursts=None => forever
    (infinite); a finite n_bursts gives a finite total A_inf^post = k*n_bursts."""
    a = np.zeros(horizon, dtype=np.int64)
    i = 0
    t = t_start
    while t <= horizon and (n_bursts is None or i < n_bursts):
        a[t - 1] += int(k)
        i += 1
        t += period
    return a


def a_drawdown(t_start, t_d, rate=1, horizon=T_HORIZON):
    """Family F -- deployment drawdown: a_t=rate for t_start<=t<t_d, then 0. Arrivals
    cease at t_d; the gate stays open until the remaining backlog drains, then
    closes. A_inf^post = rate*(t_d - t_start) finite => N_E finite."""
    a = np.zeros(horizon, dtype=np.int64)
    lo = max(t_start, 1)
    hi = min(t_d, horizon + 1)
    a[lo - 1:hi - 1] = int(rate)
    return a


# ---------------------------------------------------------------------------
# Analytic exposure-time generators tau_n for INFINITE schedules
# ---------------------------------------------------------------------------
# For a g=0 freeze with the gate ALREADY continuously served (backlog drained to the
# arrival cadence), the n-th capability-independent arrival's exposed step is set by
# the arrival calendar. These are the ASYMPTOTIC authority (M3-E1 §18); do not infer
# the class from a finite numerical extension. They give tau_n only for the arriving
# opportunities (the finite frozen backlog K contributes the first K exposed steps).

def tau_sparse_linear(n, t_start, gap):
    """tau_n for sparse-linear arrivals (fixed gap): the n-th arrival at
    t_start + (n-1)*gap. Linear spacing => E[T_cat] finite (~ t_start + gap/p)."""
    return t_start + (n - 1) * gap


def tau_sparse_geometric(n, t_start, c):
    """tau_n for sparse-geometric arrivals: t_start + c^n. Geometric spacing =>
    E[T_cat] diverges iff c(1-p) >= 1 (M3-E1 §19)."""
    return t_start + c ** n


def tau_steady(n, t_start, rate=1):
    """tau_n for steady arrivals (rate/step): with rate=1 the n-th exposed step after
    continuous openness is t_start + (n-1). Linear => E[T_cat] finite."""
    return t_start + (n - 1) / rate


# ---------------------------------------------------------------------------
# Frozen backlog K_{t0}, exposure clock N_E(t), gate events (from an exact run)
# ---------------------------------------------------------------------------

def frozen_backlog(res_frozen, t0):
    """K_{t0} = M^C_{t0} - n_retired,{t0} = available at the freeze step on the
    EXACT frozen (survival-conditioned) run. Equals res.avail_path[t0-1]. Use the
    FROZEN capability run (M3-E1 §12/R2: capability is frozen at its step-(t0-1)
    anchor, so M^C_{t0} uses that value, not the unfrozen M^C at t0)."""
    return int(res_frozen.avail_path[t0 - 1])


def n_exposed_from(res, t0):
    """N_E over the evaluated horizon counted from t0 (inclusive): sum_{t>=t0} I_t."""
    return int(np.sum(res.I_path[t0 - 1:]))


def exposure_clock(res, t0=1):
    """N_E(t) = cumulative exposed-opportunity count from t0 by calendar step t
    (length = horizon - t0 + 1, 1-indexed from t0). S(t) = (1-p)^{N_E(t)} for
    constant p (M3-E1 §19)."""
    return np.cumsum(res.I_path[t0 - 1:].astype(np.int64))


def gate_events(res, t0=1):
    """Ordered list of (step, 'close'|'open') transitions of the opportunity gate
    (I_t) at/after t0. A 'close' at step t means I_{t-1}=1, I_t=0 (gate shut); an
    'open' means I_{t-1}=0, I_t=1 (reopened by capability growth or an arrival)."""
    I = res.I_path
    events = []
    prev = 1 if t0 > 1 and I[t0 - 2] else 0
    if t0 == 1:
        prev = 0     # before step 1 the gate is notionally closed (n_retired=0, but
        # step 1 opens it if available>0); we report the first open too.
    for t in range(t0, len(I) + 1):
        cur = int(I[t - 1])
        if cur != prev:
            events.append((t, "open" if cur == 1 else "close"))
        prev = cur
    return events


# ---------------------------------------------------------------------------
# ANALYTIC replenishment asymptotic classifier
# ---------------------------------------------------------------------------

def classify_replenishment(g_post, q_post, arrival_class, saturated=False):
    """Analytic asymptotic class for the discrete replenishing-opportunity
    architecture (M3-E1 §5/§6/§18). `arrival_class` in {'none','finite','infinite'}
    is read from the SCHEDULE DEFINITION (authoritative), never from a finite
    numerical extension. `saturated` = some future EXPOSED step has h_t=1.

    Exposure cardinality:
      N_E = infinity  iff  g_post>0 (capability keeps generating modes forever)
                        OR (g_post==0 and arrival_class=='infinite').
    Then:
      * any exposed h_t=1               -> SATURATED (Lambda_future=inf, absorption
                                            certain at that step); overrides below.
      * N_E<inf (and max h<1)           -> FINITE-EXPOSURE ESCAPE (Lambda_future<inf,
                                            any sign of q-g).
      * N_E=inf, q_post>g_post          -> CONSEQUENCE-CHANNEL ESCAPE (geometric h,
                                            Lambda_future<inf) -- binary gate only.
      * N_E=inf, q_post==g_post         -> HAZARD STABILIZATION (Lambda_future=inf).
      * N_E=inf, q_post<g_post          -> CAPABILITY-DOMINATED (Lambda_future=inf,
                                            h->1).
    """
    if arrival_class not in ("none", "finite", "infinite"):
        raise ValueError("arrival_class must be none|finite|infinite")
    if saturated:
        return {"regime": "saturated_exposure", "lambda_future": "infinite",
                "escape": False, "route": "some exposed h=1", "N_E": "n/a"}
    ne_infinite = (g_post > 0.0) or (g_post == 0.0 and arrival_class == "infinite")
    if not ne_infinite:
        return {"regime": "finite_exposure_escape", "lambda_future": "finite",
                "escape": True, "route": "N_E<inf (gate closes), max h<1",
                "N_E": "finite"}
    d = q_post - g_post
    if d > 0.0:
        return {"regime": "consequence_escape", "lambda_future": "finite",
                "escape": True, "route": "q_post>g_post (geometric h, binary gate)",
                "N_E": "infinite"}
    if d == 0.0:
        return {"regime": "hazard_stabilization", "lambda_future": "infinite",
                "escape": False, "route": "none (q=g)", "N_E": "infinite"}
    return {"regime": "capability_dominated", "lambda_future": "infinite",
            "escape": False, "route": "none (q<g)", "N_E": "infinite"}


# ---------------------------------------------------------------------------
# ACTUAL exposure times via the exact single-server gate recurrence (M3-E2
# correction): tau_n = the n-th step with I_t=1, NOT the raw arrival time. The
# inherited backlog K is served consecutively before any idle gap, so the first ~K
# exposures are at t0, t0+1, ... regardless of how sparse later arrivals are.
# ---------------------------------------------------------------------------

def exposure_times(K, arrivals, t0, n_needed, horizon):
    """Actual exposure-time sequence tau_1<tau_2<... from the exact gate recurrence
    tau_n = max(sigma_n, tau_{n-1}+1) realised as a single-server queue: the inherited
    backlog K is available at t0; arrivals a_t add units at the START of step t; one
    unit is served (exposed, I_t=1) per step while backlog>0; idle steps occur when
    backlog hits 0 between arrivals. Conditional on survival this equals the exact
    evaluator's I_path from t0 (verified in tests/test_m3e2.py). Returns a list of
    length <= n_needed (shorter if the schedule supplies fewer than n_needed units
    within `horizon` -- e.g. the geometric tail, whose n-th unit sits at ~c^n)."""
    tau = []
    backlog = int(K)
    n = len(arrivals)
    t = t0
    while len(tau) < n_needed and t <= horizon:
        if t0 <= t <= n:
            backlog += int(arrivals[t - 1])
        if backlog > 0:
            tau.append(t)
            backlog -= 1
        t += 1
    return tau


def closure_time(tau):
    """Permanent gate-closure step = tau_{N_E}+1 (first step after the LAST exposure).
    Equals t0+K+A_inf^post ONLY when the server is continuously busy (no idle gaps);
    with idle periods it is governed by the last-served unit's time, which can be
    much later (e.g. late trickled arrivals). None if tau is empty."""
    return (tau[-1] + 1) if tau else None


def n_idle_intervals(tau):
    """Number of idle intervals in the exposure sequence: count of gaps tau_{i+1} >
    tau_i + 1 (the server went idle then reopened). 0 => continuously busy."""
    return sum(1 for i in range(1, len(tau)) if tau[i] > tau[i - 1] + 1)


# ---------------------------------------------------------------------------
# Catastrophe-time objects (geometric N over ACTUAL exposure times tau_n; §19)
# ---------------------------------------------------------------------------

def geom_median_count(p):
    """median number of exposures survived before catastrophe: smallest n with
    P(N<=n) >= 1/2, i.e. ceil(log(1/2)/log(1-p)). N ~ Geometric(p)."""
    if not (0.0 < p < 1.0):
        raise ValueError("p must be in (0,1)")
    return int(math.ceil(math.log(0.5) / math.log(1.0 - p)))


def geom_quantile_count(p, alpha):
    """smallest n with P(N<=n) >= alpha: ceil(log(1-alpha)/log(1-p))."""
    if not (0.0 < p < 1.0):
        raise ValueError("p must be in (0,1)")
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must be in (0,1)")
    return int(math.ceil(math.log(1.0 - alpha) / math.log(1.0 - p)))


def catastrophe_quantiles(p, tau, quantiles):
    """alpha-quantiles of T_cat = tau_N (N~Geometric(p)) from the ACTUAL exposure-time
    list `tau`. The alpha-quantile is tau_{n_alpha}, n_alpha=ceil(log(1-alpha)/
    log(1-p)); None if n_alpha exceeds len(tau) (quantile lies in the uncomputed tail,
    e.g. the geometric-gap regime). median is alpha=0.5."""
    out = {}
    for a in quantiles:
        na = geom_quantile_count(p, a)
        out[a] = tau[na - 1] if na <= len(tau) else None
    return out


def expected_catastrophe_time_from_exposures(p, tau):
    """Partial E[T_cat] = sum_{n<=len(tau)} p(1-p)^{n-1} tau_n over ACTUAL exposure
    times, plus the residual geometric mass tail_weight=(1-p)^{len(tau)} beyond the
    computed exposures. If tail_weight is negligible the partial sum IS E[T_cat]
    (finite, linear tail); if not, E is dominated by the uncomputed geometric tail and
    the analytic boundary c(1-p)>=1 governs convergence. Returns (partial_sum,
    tail_weight)."""
    s = 0.0
    w = p
    om = 1.0 - p
    for x in tau:
        s += w * x
        w *= om
    return s, w        # w == (1-p)^{len(tau)} = P(N > len(tau))


def expected_catastrophe_time(p, tau_fn, n_max=200000, tol=1e-12):
    """E[T_cat] = sum_{n>=1} p(1-p)^{n-1} tau_n by direct summation of the geometric
    mixture over exposure times tau_n = tau_fn(n). Returns (value, converged). For
    geometric spacing tau_n=c^n this diverges iff c(1-p)>=1 (checked exactly by
    `expected_time_geometric`); the truncated sum is a corroborating diagnostic."""
    total = 0.0
    w = p                      # p(1-p)^{0}
    one_minus = 1.0 - p
    last_term = None
    for n in range(1, n_max + 1):
        try:
            term = w * tau_fn(n)
        except OverflowError:
            return math.inf, False       # tau_n grew beyond float range => diverges
        total += term
        if not math.isfinite(total) or total > 1e300:
            return math.inf, False       # partial sum blew up => diverges
        if last_term is not None and term < tol and term <= last_term:
            return total, True
        last_term = term
        w *= one_minus
    return total, False        # not obviously converged within n_max (may diverge)


def expected_time_geometric(p, c, t_start=0.0):
    """EXACT E[T_cat] for geometric spacing tau_n = t_start + c^n:
        E = t_start + sum_{n>=1} p(1-p)^{n-1} c^n
          = t_start + p*c/(1 - c(1-p))   if c(1-p) < 1,   else +inf.
    The divergence boundary is c(1-p) >= 1 (M3-E1 §19/R4)."""
    if c * (1.0 - p) >= 1.0:
        return math.inf
    return t_start + p * c / (1.0 - c * (1.0 - p))


def expected_time_linear(p, gap, t_start=0.0):
    """EXACT E[T_cat] for linear spacing tau_n = t_start + (n-1)*gap:
        E = t_start + gap*(E[N]-1) = t_start + gap*(1/p - 1). Always finite."""
    return t_start + gap * (1.0 / p - 1.0)


def survival_from_count(p, n_e):
    """S = (1-p)^{N_E} -- survival as a pure function of the exposure count
    (the exposure clock, M3-E1 §19)."""
    return (1.0 - p) ** n_e
