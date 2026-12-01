"""
Milestone 1D-B: passive causal-chain instrumentation for the adaptive-vs-fixed
alarm decomposition.

This module is deliberately isolated from instrumentation.py so the 1A O(window)
checkpoint contract stays clean. Nothing here consumes random numbers: the
observer reads StepEvent fields only (the 1A zero-RNG guarantee therefore extends
unchanged), and the scientific core (absorption_dynamics.py) is not modified.

The governing question (Milestone 1D): where along the causal chain

    reference -> alarm/trigger -> retirement/remediation -> available
              -> incident opportunity -> risk-weighted hazard exposure -> absorption

does the very large adaptive-vs-fixed difference in alarm activity cease to
produce a meaningful difference in catastrophic risk?

Key source facts this module relies on (see docs/MILESTONE_1D_A_...md, verified
against absorption_dynamics.py at the 1D-A commit):

  * An incident/draw occurs at step t iff START-OF-STEP available > 0
    (StepEvent.available is the start-of-step count).
  * Under rate suppression rho == 1 throughout, so the one-step hazard
        h_t = min(1, (capability / barrier)^alpha)     [= min(1,(C_t/S*)^alpha)]
    is POLICY-INDEPENDENT given (g, t). The policy can only change WHICH
    timesteps are opportunities (the indicator I_t), not the hazard of an
    opportunity.
  * Same-step marginal trigger retirement, relative to the routine-only
    counterfactual, is  min(A, B+1) - min(A, 1)  with A = start-of-step
    available and B = max(1, int(SUPPRESSION_BLOCK * reachable)). The accounting
    quantity StepEvent.retired_by_trigger = min(B, A) overstates it by 1 whenever
    A <= B (and by 0 when A >= B+1); at A == 1 the marginal is exactly 0.

Amendment 1 (reopening wording). "Exposure CONDITIONAL on a reopening is
unavoidable" does NOT imply "total reopening exposure is policy-invariant": the
policy can alter whether/when/how often reopening occurs and how long suppression
lasts. This distinction is preserved in comments and in the reported quantities
(reopening counts and shares are compared BETWEEN arms, not asserted equal).

Amendment 3 (h=1 / Lambda=+inf). When h_t == 1 the cumulative-hazard term
-log(1-h_t) is +inf; we retain exact infinity (no epsilon, no clip, no arbitrary
large number). R_path = 1 - exp(-Lambda) is the bounded transform (1.0 when
Lambda is +inf); E = sum I_t h_t is the bounded additive secondary diagnostic.
"""

import math

import numpy as np

import absorption_dynamics as ad
from hazard import one_step_hazard

BARRIER = (1.0 - ad.BARRIER_QUANTILE) ** (-1.0 / ad.ALPHA)


def trigger_block(reachable):
    """Block size B a trigger attempts to retire, recomputed from reachable.

    Exactly the source expression (absorption_dynamics.simulate, step 9):
        block = max(1, int(SUPPRESSION_BLOCK * reachable)).
    """
    return max(1, int(ad.SUPPRESSION_BLOCK * reachable))


def same_step_marginal_retirement(available_start, reachable):
    """Same-step marginal trigger retirement vs the routine-only counterfactual.

        min(A, B+1) - min(A, 1),   A = start-of-step available,
                                   B = trigger_block(reachable).

    Defined for a TRIGGERED incident step (A >= 1). Verified against the exact
    source ordering in the 1D-A census and in tests/test_milestone1d.py.
    """
    A = available_start
    B = trigger_block(reachable)
    return min(A, B + 1) - min(A, 1)


def cumhaz_term(h):
    """-log(1 - h); exact +inf at h >= 1 (Amendment 3: no fudging)."""
    if h >= 1.0:
        return math.inf
    return -math.log1p(-h)


def r_path_from_lambda(lam):
    """Bounded path-risk transform 1 - exp(-Lambda); 1.0 for Lambda = +inf."""
    if math.isinf(lam):
        return 1.0
    return 1.0 - math.exp(-lam)


class ChainDecompositionObserver:
    """Consumes ONE run's StepEvent stream; zero RNG.

    Retains per-trajectory scalars plus compact per-step paths (length T_HORIZON)
    needed to reconstruct the common-prefix comparison and the trigger-divergence
    classification after pairing. Only scalars are persisted downstream; the paths
    live in memory for the pair reconstruction and are not dumped to disk.

    Path arrays are indexed by (t-1); entries for timesteps the run never reached
    (after absorption, or a dead step) are 0 by construction.
    """

    def __init__(self, barrier=BARRIER, alpha=ad.ALPHA, t_horizon=ad.T_HORIZON):
        self.barrier = barrier
        self.alpha = alpha
        self.t_horizon = t_horizon

        # opportunity process
        self.n_opp = 0
        self.n_dead = 0
        self.n_reopen = 0
        self.n_persist = 0
        self._prev_I = None       # I_{t-1}; None before the first step
        self.last_t = 0           # last processed timestep (= T_stop)

        # trigger process
        self.n_triggers = 0

        # remediation
        self.retired_by_trigger_accounting = 0
        self.retired_by_trigger_marginal = 0
        self.n_zero_marginal_trigger_events = 0
        self.retired_by_routine_total = 0

        # hazard exposure (own-stop, i.e. over the whole trajectory)
        self.E = 0.0
        self.Lambda = 0.0
        self.E_reopen = 0.0
        self.E_persist = 0.0
        self.Lambda_reopen = 0.0
        self.Lambda_persist = 0.0

        # terminal state (from the stream; cross-checked vs simulate return)
        self.absorbed = False
        self.absorbed_at = -1
        self.absorbing_is_reopen = False   # was the absorbing opportunity a reopen?

        # compact per-step paths (0 where not applicable)
        self.I_path = np.zeros(t_horizon, dtype=np.int8)      # opportunity ind.
        self.h_path = np.zeros(t_horizon, dtype=float)        # h_t at opps
        self.reopen_path = np.zeros(t_horizon, dtype=np.int8)  # 1 at reopen opps
        self.trig_path = np.zeros(t_horizon, dtype=np.int8)    # 1 where triggered

    def observe(self, ev):
        t = ev.t
        self.last_t = t
        i = t - 1

        is_opp = ev.available > 0     # start-of-step gate (incident/absorbed)
        I_t = 1 if is_opp else 0
        self.I_path[i] = I_t

        if is_opp:
            self.n_opp += 1
            # reopening iff the previous step was fully suppressed (I_{t-1}==0);
            # t == 1 (prev None) is the initial open, classified persistent.
            reopening = (self._prev_I == 0)
            if reopening:
                self.n_reopen += 1
                self.reopen_path[i] = 1
            else:
                self.n_persist += 1

            h = one_step_hazard(ev.capability, ev.rho_predraw, True,
                                self.barrier, self.alpha)
            self.h_path[i] = h
            term = cumhaz_term(h)
            self.E += h
            self.Lambda += term
            if reopening:
                self.E_reopen += h
                self.Lambda_reopen += term
            else:
                self.E_persist += h
                self.Lambda_persist += term

            if ev.triggered:
                self.n_triggers += 1
                self.trig_path[i] = 1
                self.retired_by_trigger_accounting += ev.retired_by_trigger
                marg = same_step_marginal_retirement(ev.available, ev.reachable)
                self.retired_by_trigger_marginal += marg
                if marg == 0:
                    self.n_zero_marginal_trigger_events += 1

            self.retired_by_routine_total += ev.retired_by_routine

            if ev.absorbing:
                self.absorbed = True
                self.absorbed_at = t
                self.absorbing_is_reopen = reopening
        else:
            self.n_dead += 1

        self._prev_I = I_t

    # -- own-stop summaries --------------------------------------------------
    def r_path(self):
        return r_path_from_lambda(self.Lambda)

    def lambda_is_finite(self):
        return math.isfinite(self.Lambda)

    def scalars(self, prefix):
        """Flat per-arm scalar dict, keys prefixed (e.g. 'adap_' / 'fix_')."""
        return {
            prefix + "n_opp": self.n_opp,
            prefix + "n_dead": self.n_dead,
            prefix + "n_reopen": self.n_reopen,
            prefix + "n_persist": self.n_persist,
            prefix + "n_triggers": self.n_triggers,
            prefix + "retired_trigger_acct": self.retired_by_trigger_accounting,
            prefix + "retired_trigger_marginal": self.retired_by_trigger_marginal,
            prefix + "n_zero_marginal_trig": self.n_zero_marginal_trigger_events,
            prefix + "retired_routine": self.retired_by_routine_total,
            # own-stop descriptive exposure (Amendment 2: NOT the primary contrast)
            prefix + "E_ownstop": self.E,
            prefix + "Lambda_ownstop": self.Lambda,
            prefix + "Lambda_ownstop_finite": int(self.lambda_is_finite()),
            prefix + "R_path_ownstop": self.r_path(),
            prefix + "E_reopen_ownstop": self.E_reopen,
            prefix + "E_persist_ownstop": self.E_persist,
            prefix + "Lambda_reopen_ownstop": self.Lambda_reopen,
            prefix + "Lambda_persist_ownstop": self.Lambda_persist,
            prefix + "absorbed": int(self.absorbed),
            prefix + "absorbed_at": self.absorbed_at if self.absorbed else "",
            prefix + "absorbing_is_reopen": (int(self.absorbing_is_reopen)
                                             if self.absorbed else ""),
            prefix + "T_stop": self.last_t,
        }


# ----------------------------------------------------------------------------
# Pair reconstruction (adaptive vs fixed, matched CRN)
# ----------------------------------------------------------------------------

def first_opportunity_divergence_t(obs_a, obs_f):
    """First timestep t (1-indexed) at which I_t differs between the two arms,
    scanned over the common processed range [1, min(T_stop_a, T_stop_f)].

    Returns None if the opportunity paths agree over the entire common range
    (which, given the shared-opportunity absorption invariance, implies fully
    concordant trajectories of equal length).
    """
    t_common = min(obs_a.last_t, obs_f.last_t)
    ia = obs_a.I_path
    if_ = obs_f.I_path
    for i in range(t_common):
        if ia[i] != if_[i]:
            return i + 1
    return None


def _cum_over_prefix(h_path, reopen_path, t_pair):
    """Accumulate exposure over t in [1, t_pair] inclusive, split by opportunity
    class. Dead steps carry h=0 and contribute 0. Exact +inf preserved in Lambda.

    Returns dict with total and reopen/persist splits of E and Lambda.
    """
    E = Lam = 0.0
    E_re = Lam_re = 0.0
    E_pe = Lam_pe = 0.0
    for i in range(t_pair):
        h = h_path[i]
        if h == 0.0:
            continue
        term = cumhaz_term(h)
        E += h
        Lam += term
        if reopen_path[i]:
            E_re += h
            Lam_re += term
        else:
            E_pe += h
            Lam_pe += term
    return dict(E=E, Lam=Lam, E_re=E_re, Lam_re=Lam_re, E_pe=E_pe, Lam_pe=Lam_pe)


def first_trigger_disagreement_t(obs_a, obs_f):
    """First timestep t at which the two arms' trigger decisions differ, scanned
    over the union of processed ranges (trig_path is 0 beyond an arm's own stop).
    Returns None if no disagreement."""
    hi = max(obs_a.last_t, obs_f.last_t)
    ta, tf = obs_a.trig_path, obs_f.trig_path
    for i in range(hi):
        if ta[i] != tf[i]:
            return i + 1
    return None


def pair_summary(obs_a, obs_f):
    """Paired derived fields for one (g, replicate). obs_a adaptive, obs_f fixed.

    Amendment 2: the PRIMARY hazard-exposure contrast is over the common prefix
    T_pair = min(T_stop_adaptive, T_stop_fixed, T_HORIZON), inclusive of T_pair,
    so neither arm is charged less exposure merely for dying earlier. Own-stop
    exposures are retained (via each observer's scalars) as descriptive only.

    Amendment 4: pre-divergence alarm disagreement (a clean same-event/different-
    reference contrast, since severity is independent of retirement) is separated
    from post-divergence trigger-occurrence disagreement (contaminated by
    opportunity-set differences). The divergence timestep itself is classified
    post-divergence.
    """
    t_pair = min(obs_a.last_t, obs_f.last_t, obs_a.t_horizon)
    ca = _cum_over_prefix(obs_a.h_path, obs_a.reopen_path, t_pair)
    cf = _cum_over_prefix(obs_f.h_path, obs_f.reopen_path, t_pair)
    E_a, Lam_a = ca["E"], ca["Lam"]
    E_f, Lam_f = cf["E"], cf["Lam"]
    # per-arm common-prefix open (opportunity) counts
    n_open_a = int(np.sum(obs_a.I_path[:t_pair]))
    n_open_f = int(np.sum(obs_f.I_path[:t_pair]))

    div = first_opportunity_divergence_t(obs_a, obs_f)
    # boundary index for "strictly pre-divergence": exclusive of div
    pre_hi = (div - 1) if div is not None else t_pair  # scan t in [1, pre_hi]

    both = fixed_only = adaptive_only = 0
    ta = obs_a.trig_path
    tf = obs_f.trig_path
    ia = obs_a.I_path
    if_ = obs_f.I_path
    # pre-divergence: both arms share opportunity structure and severities, so a
    # trigger difference is a clean alarm-policy contrast.
    for i in range(pre_hi):
        if ta[i] and tf[i]:
            both += 1
        elif tf[i] and not ta[i]:
            fixed_only += 1
        elif ta[i] and not tf[i]:
            adaptive_only += 1

    # post-divergence trigger-occurrence disagreement (descriptive; may reflect
    # threshold difference, opportunity-state difference, or both). Scanned over
    # [div, max(T_stop_a, T_stop_f)]; trig_path is 0 beyond an arm's own stop.
    post_trig_disagree = 0
    if div is not None:
        hi = max(obs_a.last_t, obs_f.last_t)
        for i in range(div - 1, hi):
            if ta[i] != tf[i]:
                post_trig_disagree += 1

    # opportunity disagreement over the common prefix
    opp_disagree_common = int(np.sum(ia[:t_pair] != if_[:t_pair]))

    # absorption pair class
    aa, af = obs_a.absorbed, obs_f.absorbed
    if aa and af:
        abs_class = "both"
    elif aa and not af:
        abs_class = "adaptive_only"
    elif af and not aa:
        abs_class = "fixed_only"
    else:
        abs_class = "neither"

    def restricted_survival(obs):
        return obs.absorbed_at if obs.absorbed else obs.t_horizon

    rst_a = restricted_survival(obs_a)
    rst_f = restricted_survival(obs_f)

    return {
        "T_pair": t_pair,
        "first_opportunity_divergence_t": div if div is not None else "",
        # common-prefix hazard exposure (PRIMARY)
        "E_common_adaptive": E_a,
        "E_common_fixed": E_f,
        "E_common_diff": E_f - E_a,
        "Lambda_common_adaptive": Lam_a,
        "Lambda_common_fixed": Lam_f,
        "Lambda_common_adaptive_finite": int(math.isfinite(Lam_a)),
        "Lambda_common_fixed_finite": int(math.isfinite(Lam_f)),
        "R_path_common_adaptive": r_path_from_lambda(Lam_a),
        "R_path_common_fixed": r_path_from_lambda(Lam_f),
        "R_path_common_diff": r_path_from_lambda(Lam_f) - r_path_from_lambda(Lam_a),
        # common-prefix exposure split by opportunity class (cross-arm comparison)
        "Lambda_common_reopen_adaptive": ca["Lam_re"],
        "Lambda_common_persist_adaptive": ca["Lam_pe"],
        "Lambda_common_reopen_fixed": cf["Lam_re"],
        "Lambda_common_persist_fixed": cf["Lam_pe"],
        "E_common_reopen_adaptive": ca["E_re"],
        "E_common_persist_adaptive": ca["E_pe"],
        "E_common_reopen_fixed": cf["E_re"],
        "E_common_persist_fixed": cf["E_pe"],
        # trigger disagreement (Amendment 4)
        "pre_div_both_trigger": both,
        "pre_div_fixed_only_trigger": fixed_only,
        "pre_div_adaptive_only_trigger": adaptive_only,
        "post_div_trigger_disagreement": post_trig_disagree,
        "first_trigger_disagreement_t": (
            first_trigger_disagreement_t(obs_a, obs_f) or ""),
        # availability / opportunity
        "n_open_common_adaptive": n_open_a,
        "n_open_common_fixed": n_open_f,
        "opp_disagree_common": opp_disagree_common,
        "n_opp_diff": obs_f.n_opp - obs_a.n_opp,
        "n_dead_diff": obs_f.n_dead - obs_a.n_dead,
        "n_reopen_diff": obs_f.n_reopen - obs_a.n_reopen,
        # remediation
        "retired_trigger_acct_diff": (obs_f.retired_by_trigger_accounting
                                      - obs_a.retired_by_trigger_accounting),
        "retired_trigger_marginal_diff": (obs_f.retired_by_trigger_marginal
                                          - obs_a.retired_by_trigger_marginal),
        # absorption
        "abs_class": abs_class,
        "restricted_survival_adaptive": rst_a,
        "restricted_survival_fixed": rst_f,
        "restricted_survival_diff": rst_f - rst_a,
    }
