"""
Strand 1: absorption under reference-dependent alarm and mode-specific
remediation.

This simulates the full drift model rather than any one component of it. The
question is not whether the mechanism biases an estimator, which is strand 2,
but whether a system with an adapting alarm threshold and mode-by-mode
remediation reaches an irreversible outcome, and whether it gives any warning
before it does.

An important caveat about what this can establish. The generative process here
IS the theory, so agreement between simulation and theory is a consistency
check, not evidence about the world. What the simulation can supply is phase
behaviour: whether absorption probability rises smoothly with capability growth
or jumps, and whether any observable quantity moves before it does. A sharp
transition with no observable precursor is a substantive claim, because it means
a system of this kind cannot be monitored by watching incident frequency.

THE PROCESS. In discrete time t = 1 .. T:

    Capability        C_t = exp(g * t), deterministic exponential growth.
    Reachable modes   M_t = ceil(m0 * C_t ** kappa), the set of distinct
                      failure modes the system can express. This grows with
                      capability, which is the asymmetry the model rests on.
    Incident          one mode is drawn uniformly from the modes that are
                      reachable and not yet retired.
    Severity          S_t = C_t * X_t / rho_t, with X_t Pareto(alpha).
    Absorption        occurs if S_t >= S_bar, the fixed absolute barrier.

ALARM. Response is triggered by S_t - R_t > theta, where the reference adapts:

    R_t = lam * R_{t-1} + (1 - lam) * S_{t-1}

Setting adaptive=False holds R fixed at its initial value, which is the
load-bearing ablation: it isolates how much of the outcome is attributable to
the threshold moving rather than to capability growth alone.

REMEDIATION. Two mechanisms, which behave differently and should not be
conflated:

    rate_suppression   a triggered response retires a block of modes. The
                       specific failure path closes; nothing about the
                       severity of other paths changes. This is what patching
                       an exploit does, and it is the mechanism that produces
                       the whack-a-mole structure, because retirement removes
                       modes one block at a time while M_t grows
                       exponentially.

    severity_scaling   a triggered response divides all subsequent severity by
                       a factor. The blast radius of every event shrinks
                       together. This is what egress restriction or sandbox
                       isolation does.

Routine mode-specific patching happens after every incident regardless of
whether the alarm fired, retiring the single mode involved. That is the
baseline behaviour the model assumes institutions always perform.

Usage:
    python absorption_dynamics.py
    python absorption_dynamics.py --reps 2000 --jobs 8
    python absorption_dynamics.py --phase-only
"""

import argparse
import csv
import os
import sys
from collections import namedtuple
from functools import partial
from multiprocessing import Pool

import numpy as np


# ----------------------------------------------------------------------------
# Passive instrumentation contract (Milestone 1A)
# ----------------------------------------------------------------------------
#
# The event contract is defined here, in the emitter, so that observers and
# recorders depend on the scientific core rather than the reverse. simulate()
# emits exactly one StepEvent per timestep it processes, at one of three
# well-defined exits (dead / absorbed / ordinary), and NEVER passes the RNG or
# raw locals(). An observer is any object exposing observe(event); when the
# `observer` argument to simulate() is None the emission code does not run and
# the scientific path is byte-identical to the original.
#
# Field conventions (all captured from the scientific locals, read-only):
#   t                  timestep, 1..t_horizon
#   phase              "dead" | "incident" | "absorbed"
#   capability         C_t = exp(g*t)               (Category C, latent)
#   reachable          M_t                          (Category C, latent)
#   available          reachable - n_retired at the START of the step, i.e.
#                      the pre-remediation available count that gates whether
#                      an incident occurs / a draw is taken (Category C)
#   n_retired_before   n_retired at step start      (Category C)
#   n_retired_after    n_retired after this step's remediation (Category C;
#                      for the absorbed step remediation does not run, so
#                      n_retired_after == n_retired_before)
#   rho_predraw        rho used to scale THIS step's draw, i.e. the pre-trigger
#                      value; this is the rho that enters the one-step hazard
#                      (Category B institution-internal / hazard input)
#   rho_after          rho after this step's possible severity-scaling trigger
#   reference_before   alarm reference used in the trigger test (Category B)
#   reference_after    reference after the adaptive update (Category B)
#   incident           True iff an incident was generated this step
#   severity           observed severity if incident else None (Category A);
#                      for the absorbed step this is the barrier-crossing value
#   triggered          True iff the alarm fired this step
#   retired_by_trigger modes retired by triggered rate-suppression this step
#   retired_by_routine modes retired by routine per-incident patching this step
#   absorbing          True iff this step's severity crossed the barrier
#
# The exact one-step barrier-crossing hazard is NOT stored on the event; it is
# recomputed offline by hazard.one_step_hazard() from (capability, rho_predraw,
# available>0) plus the run constants (barrier, alpha). See hazard.py.
StepEvent = namedtuple("StepEvent", [
    "t", "phase", "capability", "reachable", "available",
    "n_retired_before", "n_retired_after", "rho_predraw", "rho_after",
    "reference_before", "reference_after", "incident", "severity",
    "triggered", "retired_by_trigger", "retired_by_routine", "absorbing",
    "vulnerability_before", "vulnerability_after", "vulnerability_earned",
])
# EPI-A2 appends read-only earned-state fields. Defaults preserve every legacy
# positional StepEvent constructor and leave the canonical observer contract off.
StepEvent.__new__.__defaults__ = (False, False, False)

# ----------------------------------------------------------------------------
# Grid
# ----------------------------------------------------------------------------

# Capability growth rate per step. At g = 0.02 over 400 steps capability rises
# by a factor of about 3000, which is the regime the exponential premise
# implies; g = 0 is the stationary control.
G_GRID = [0.0, 0.005, 0.01, 0.02, 0.04]

# Adaptation rate of the alarm reference. Higher values mean a slower-moving
# reference and therefore less habituation per incident.
LAMBDA_GRID = [0.5, 0.8, 0.95, 0.99]

# Trigger threshold, expressed in units of the initial severity scale.
THETA_GRID = [0.5, 1.0, 2.0, 4.0]

MECHANISMS = ["rate_suppression", "severity_scaling"]
ADAPTIVE = [True, False]

# Tail index of the per-incident multiplier. Chosen to sit in the range the
# cyber literature reports rather than the thin-tailed range.
ALPHA = 0.7

# Horizon, initial mode count, and how fast the reachable mode set expands with
# capability. kappa below 1 means modes grow more slowly than capability.
T_HORIZON = 400
M0 = 20
KAPPA = 0.8

# Barrier placed at this quantile of the initial severity distribution, so that
# absorption is rare at t = 0 and becomes reachable only as capability grows.
BARRIER_QUANTILE = 0.9999

# Modes retired by one triggered categorical response under rate suppression,
# as a fraction of the currently reachable set.
SUPPRESSION_BLOCK = 0.25

# Severity divisor applied by one triggered response under severity scaling.
SCALING_FACTOR = 2.0

# Maximum cumulative severity reduction. The two mechanisms are not naturally
# on a common scale, and without a cap the compounding divisor reaches values
# at which absorption becomes impossible for reasons of arithmetic rather than
# of containment. Any comparison between the mechanisms is conditional on this
# cap and on SUPPRESSION_BLOCK, and should be read as a comparison of shapes
# rather than of effectiveness.
SCALING_CAP = 64.0

# EPI-A2's opt-in validation control. The state itself is never a caller input:
# it starts false and can only be earned after a survived near-miss event.
EPI_A2_VULNERABILITY_FACTOR = 2.0
EPI_A2_NULL_FACTOR = 1.0
EPI_A2R1_VULNERABILITY_FACTORS = (2.0, 4.0, 8.0)


# Private transition authority shared by ordinary simulation and the isolated
# EPI-A2R2 state-closure qualification.  These types do not add a state-injection
# argument to simulate(); production state is still initialized only below.
_TransitionState = namedtuple(
    "_TransitionState", ["n_retired", "reference", "rho", "vulnerability"])
_TransitionConfig = namedtuple(
    "_TransitionConfig",
    ["g", "lam", "theta", "mechanism", "adaptive", "alpha", "m0", "kappa",
     "barrier", "suppression_block", "scaling_factor", "scaling_cap",
     "vulnerability_enabled", "vulnerability_factor"],
)
_TransitionResult = namedtuple(
    "_TransitionResult", ["state", "event", "base_severity", "uniform_used"])


def _make_transition_config(g, lam, theta, mechanism, adaptive, alpha, m0,
                            kappa, barrier_quantile, suppression_block,
                            scaling_factor, scaling_cap,
                            epi_a2_vulnerability_factor):
    """Build immutable private transition configuration for one run."""
    if epi_a2_vulnerability_factor not in (
            None, EPI_A2_NULL_FACTOR, *EPI_A2R1_VULNERABILITY_FACTORS):
        raise ValueError("validation factor must be disabled, 1.0, 2.0, 4.0, or 8.0")
    enabled = epi_a2_vulnerability_factor is not None
    factor = (EPI_A2_NULL_FACTOR if not enabled
              else epi_a2_vulnerability_factor)
    barrier = (1.0 - barrier_quantile) ** (-1.0 / alpha)
    return _TransitionConfig(
        g, lam, theta, mechanism, adaptive, alpha, m0, kappa, barrier,
        suppression_block, scaling_factor, scaling_cap, enabled, factor)


def _advance_transition(state, t, config, draw_uniform):
    """Advance the exact scientific process by one step (private authority)."""
    capability = np.exp(config.g * t)
    reachable = int(np.ceil(config.m0 * capability ** config.kappa))
    available = reachable - state.n_retired
    if available <= 0:
        event = StepEvent(
            t=t, phase="dead", capability=capability,
            reachable=reachable, available=available,
            n_retired_before=state.n_retired,
            n_retired_after=state.n_retired,
            rho_predraw=state.rho, rho_after=state.rho,
            reference_before=state.reference,
            reference_after=state.reference,
            incident=False, severity=None, triggered=False,
            retired_by_trigger=0, retired_by_routine=0,
            absorbing=False, vulnerability_before=state.vulnerability,
            vulnerability_after=state.vulnerability,
            vulnerability_earned=False)
        return _TransitionResult(state, event, None, False)

    uniform = draw_uniform()
    x = (1.0 - uniform) ** (-1.0 / config.alpha)
    base_severity = capability * x / state.rho
    severity = base_severity * (config.vulnerability_factor
                                if state.vulnerability else 1.0)
    if severity >= config.barrier:
        event = StepEvent(
            t=t, phase="absorbed", capability=capability,
            reachable=reachable, available=available,
            n_retired_before=state.n_retired,
            n_retired_after=state.n_retired,
            rho_predraw=state.rho, rho_after=state.rho,
            reference_before=state.reference,
            reference_after=state.reference,
            incident=True, severity=severity, triggered=False,
            retired_by_trigger=0, retired_by_routine=0,
            absorbing=True, vulnerability_before=state.vulnerability,
            vulnerability_after=state.vulnerability,
            vulnerability_earned=False)
        return _TransitionResult(state, event, base_severity, True)

    n_retired = state.n_retired
    rho = state.rho
    triggered = False
    block_actual = 0
    if severity - state.reference > config.theta:
        triggered = True
        if config.mechanism == "rate_suppression":
            block = max(1, int(config.suppression_block * reachable))
            n_retired = min(n_retired + block, reachable)
            block_actual = n_retired - state.n_retired
        else:
            rho = min(rho * config.scaling_factor, config.scaling_cap)

    n_before_routine = n_retired
    n_retired = min(n_retired + 1, reachable)
    routine_actual = n_retired - n_before_routine
    reference = state.reference
    if config.adaptive:
        reference = config.lam * reference + (1.0 - config.lam) * severity

    vulnerability_earned = bool(
        config.vulnerability_enabled and not state.vulnerability
        and base_severity >= config.barrier / EPI_A2_VULNERABILITY_FACTOR)
    vulnerability = state.vulnerability or vulnerability_earned
    next_state = _TransitionState(n_retired, reference, rho, vulnerability)
    event = StepEvent(
        t=t, phase="incident", capability=capability,
        reachable=reachable, available=available,
        n_retired_before=state.n_retired, n_retired_after=n_retired,
        rho_predraw=state.rho, rho_after=rho,
        reference_before=state.reference, reference_after=reference,
        incident=True, severity=severity, triggered=triggered,
        retired_by_trigger=block_actual, retired_by_routine=routine_actual,
        absorbing=False, vulnerability_before=state.vulnerability,
        vulnerability_after=vulnerability,
        vulnerability_earned=vulnerability_earned)
    return _TransitionResult(next_state, event, base_severity, True)


# ----------------------------------------------------------------------------
# Single realisation
# ----------------------------------------------------------------------------

def simulate(rng, g, lam, theta, mechanism, adaptive, alpha=ALPHA,
             t_horizon=T_HORIZON, m0=M0, kappa=KAPPA,
             barrier_quantile=BARRIER_QUANTILE,
             suppression_block=SUPPRESSION_BLOCK,
             scaling_factor=SCALING_FACTOR,
             scaling_cap=SCALING_CAP,
             observer=None, shocks=None, epi_a2_vulnerability_factor=None):
    """
    Run one history and return its outcome and observable trace.

    The trace is returned because the substantive question is not only whether
    absorption happens but whether anything observable moves beforehand. The
    incident count per period is the quantity an institution would actually be
    watching, so it is recorded separately from the latent state.

    Passive instrumentation (Milestone 1A): if `observer` is not None, its
    observe(StepEvent) method is called exactly once per processed timestep, at
    whichever of the three exits the step takes. The observer never receives the
    RNG and the emission consumes no random numbers, so with observer=None the
    scientific trajectory is byte-identical. The small bookkeeping locals below
    (block_actual, routine_actual, triggered, *_before/after captures) are
    read-only: they never feed a scientific branch, an RNG draw, or a returned
    scientific value, and exist only to populate the event and the additive
    run-level fields.
    """
    config = _make_transition_config(
        g, lam, theta, mechanism, adaptive, alpha, m0, kappa,
        barrier_quantile, suppression_block, scaling_factor, scaling_cap,
        epi_a2_vulnerability_factor)
    barrier = config.barrier
    state = _TransitionState(0, 1.0, 1.0, False)
    triggers = 0

    incidents_per_period = np.zeros(t_horizon)
    max_severity_seen = 0.0
    absorbed_at = -1

    # Read-only instrumentation accumulators (do not affect the science).
    retired_by_trigger_total = 0
    retired_by_routine_total = 0
    max_severity_pre_absorption = 0.0

    for t in range(1, t_horizon + 1):
        draw_uniform = rng.random if shocks is None else lambda: shocks[t - 1]
        transition = _advance_transition(state, t, config, draw_uniform)
        state = transition.state
        event = transition.event
        if event.incident:
            incidents_per_period[t - 1] = 1
            max_severity_seen = max(max_severity_seen, event.severity)
        if event.phase == "incident":
            max_severity_pre_absorption = max(max_severity_pre_absorption,
                                               event.severity)
            triggers += int(event.triggered)
            retired_by_trigger_total += event.retired_by_trigger
            retired_by_routine_total += event.retired_by_routine
        if observer is not None:
            observer.observe(event)
            qualification_hook = getattr(observer, "_observe_transition", None)
            if qualification_hook is not None:
                qualification_hook(transition)
        if event.absorbing:
            absorbed_at = t
            break

    return {
        "absorbed": absorbed_at > 0,
        "absorbed_at": absorbed_at,
        "triggers": triggers,
        "incidents": float(incidents_per_period.sum()),
        "max_severity": max_severity_seen,
        "barrier": barrier,
        "trace": incidents_per_period,
        # Additive instrumentation fields (existing keys above are unchanged).
        "terminal_n_retired": state.n_retired,
        "terminal_rho": state.rho,
        "terminal_reference": state.reference,
        "retired_by_trigger": retired_by_trigger_total,
        "retired_by_routine": retired_by_routine_total,
        "max_severity_pre_absorption": max_severity_pre_absorption,
    }


# ----------------------------------------------------------------------------
# Cell
# ----------------------------------------------------------------------------

def run_cell(cell, reps, base_seed, keep_traces=False):
    """Aggregate many realisations of one parameter combination."""
    g, lam, theta, mechanism, adaptive = cell

    rng = np.random.default_rng((
        base_seed, int(round(g * 10000)), int(round(lam * 100)),
        int(round(theta * 100)), MECHANISMS.index(mechanism), int(adaptive)))

    absorbed = np.zeros(reps, dtype=bool)
    times = np.full(reps, np.nan)
    triggers = np.zeros(reps)
    incidents = np.zeros(reps)

    # The incident trace is averaged over realisations that were absorbed, and
    # aligned to the absorption time, so that any precursor in the observable
    # would appear as a rise in the periods immediately before absorption.
    lead_window = 50
    lead_profile = np.zeros(lead_window)
    lead_count = 0

    for r in range(reps):
        out = simulate(rng, g, lam, theta, mechanism, adaptive)
        absorbed[r] = out["absorbed"]
        triggers[r] = out["triggers"]
        incidents[r] = out["incidents"]
        if out["absorbed"]:
            times[r] = out["absorbed_at"]
            start = out["absorbed_at"] - lead_window
            if start >= 0:
                lead_profile += out["trace"][start:out["absorbed_at"]]
                lead_count += 1

    if lead_count:
        lead_profile = lead_profile / lead_count

    return {
        "g": g,
        "lambda": lam,
        "theta": theta,
        "mechanism": mechanism,
        "adaptive": int(adaptive),
        "reps": reps,
        "p_absorbed": float(np.mean(absorbed)),
        "median_absorption_time": float(np.nanmedian(times))
                                  if np.any(absorbed) else np.nan,
        "mean_triggers": float(np.mean(triggers)),
        "mean_incidents": float(np.mean(incidents)),
        "lead_profile": lead_profile.tolist() if keep_traces else None,
        "lead_count": lead_count,
    }


# ----------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------

def make_figures(rows, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def sel(**kw):
        out = rows
        for k, v in kw.items():
            out = [r for r in out if r[k] == v]
        return out

    ref_lam = LAMBDA_GRID[2]
    ref_theta = THETA_GRID[1]
    ref_g = G_GRID[3]

    # Figure 1: the ablation. Absorption probability against capability growth,
    # with the adapting threshold compared against a fixed one.
    fig, axes = plt.subplots(1, len(MECHANISMS),
                             figsize=(5.4 * len(MECHANISMS), 4.4), sharey=True)
    if len(MECHANISMS) == 1:
        axes = [axes]
    for ax, mech in zip(axes, MECHANISMS):
        for adaptive in (1, 0):
            recs = sorted(sel(mechanism=mech, adaptive=adaptive,
                              **{"lambda": ref_lam, "theta": ref_theta}),
                          key=lambda r: r["g"])
            ax.plot([r["g"] for r in recs], [r["p_absorbed"] for r in recs],
                    marker="o",
                    label="adapting threshold" if adaptive else "fixed threshold")
        ax.set_xlabel("capability growth rate g")
        ax.set_title(mech.replace("_", " "), fontsize=9)
        ax.set_ylim(-0.02, 1.02)
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("P(absorption before horizon)")
    axes[0].legend(fontsize=8)
    fig.suptitle("Threshold adaptation against capability growth "
                 "(lambda=%.2f, theta=%.1f)" % (ref_lam, ref_theta),
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "abs1_ablation.png"), dpi=150)
    plt.close(fig)

    # Figure 2: phase behaviour over the alarm parameters. A sharp boundary
    # means small changes in habituation rate or trigger threshold flip the
    # outcome, which is the claim worth testing.
    fig, axes = plt.subplots(1, len(MECHANISMS),
                             figsize=(5.4 * len(MECHANISMS), 4.2))
    if len(MECHANISMS) == 1:
        axes = [axes]
    for ax, mech in zip(axes, MECHANISMS):
        grid = np.full((len(LAMBDA_GRID), len(THETA_GRID)), np.nan)
        for i, lam in enumerate(LAMBDA_GRID):
            for j, th in enumerate(THETA_GRID):
                recs = sel(mechanism=mech, adaptive=1, g=ref_g,
                           **{"lambda": lam, "theta": th})
                if recs:
                    grid[i, j] = recs[0]["p_absorbed"]
        im = ax.imshow(grid, origin="lower", aspect="auto", vmin=0, vmax=1,
                       cmap="viridis")
        ax.set_xticks(range(len(THETA_GRID)))
        ax.set_xticklabels(["%.1f" % t for t in THETA_GRID])
        ax.set_yticks(range(len(LAMBDA_GRID)))
        ax.set_yticklabels(["%.2f" % l for l in LAMBDA_GRID])
        ax.set_xlabel("trigger threshold theta")
        ax.set_title(mech.replace("_", " "), fontsize=9)
        fig.colorbar(im, ax=ax, label="P(absorption)")
    axes[0].set_ylabel("reference adaptation lambda")
    fig.suptitle("Phase behaviour over the alarm parameters (g=%.3f)" % ref_g,
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "abs2_phase.png"), dpi=150)
    plt.close(fig)

    # Figure 3: the precursor question. Incident rate in the periods leading up
    # to absorption. A flat profile means the observable an institution watches
    # carries no warning.
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    plotted = False
    for mech in MECHANISMS:
        recs = sel(mechanism=mech, adaptive=1, g=ref_g,
                   **{"lambda": ref_lam, "theta": ref_theta})
        if recs and recs[0].get("lead_profile"):
            prof = np.array(recs[0]["lead_profile"])
            ax.plot(np.arange(-len(prof), 0), prof, marker=".",
                    label="%s (n=%d)" % (mech.replace("_", " "),
                                         recs[0]["lead_count"]))
            plotted = True
    if plotted:
        ax.set_xlabel("periods before absorption")
        ax.set_ylabel("incident rate")
        ax.set_ylim(-0.05, 1.05)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
        ax.set_title("Observable incident rate approaching absorption")
        fig.tight_layout()
        fig.savefig(os.path.join(outdir, "abs3_precursor.png"), dpi=150)
    plt.close(fig)


# ----------------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Absorption dynamics under adapting alarm thresholds.")
    parser.add_argument("--reps", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20260913)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--outdir", default="absorption")
    parser.add_argument("--no-figures", action="store_true")
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)

    cells = [(g, lam, th, mech, adaptive)
             for g in G_GRID
             for lam in LAMBDA_GRID
             for th in THETA_GRID
             for mech in MECHANISMS
             for adaptive in ADAPTIVE]

    worker = partial(run_cell, reps=args.reps, base_seed=args.seed,
                     keep_traces=True)

    sys.stderr.write("Running %d cells at %d reps each.\n"
                     % (len(cells), args.reps))

    if args.jobs > 1:
        with Pool(args.jobs) as pool:
            rows = pool.map(worker, cells)
    else:
        rows = []
        for i, cell in enumerate(cells):
            rows.append(worker(cell))
            sys.stderr.write("\r  cell %d/%d" % (i + 1, len(cells)))
            sys.stderr.flush()
        sys.stderr.write("\n")

    fields = [k for k in rows[0].keys() if k != "lead_profile"]
    with open(os.path.join(args.outdir, "absorption_summary.csv"), "w",
              newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row[k] for k in fields})

    if not args.no_figures:
        make_figures(rows, args.outdir)

    sys.stderr.write("Wrote %s.\n" % args.outdir)

    ref_lam, ref_theta = LAMBDA_GRID[2], THETA_GRID[1]
    print("\nAbsorption probability at lambda=%.2f, theta=%.1f"
          % (ref_lam, ref_theta))
    print("%18s %9s %7s %11s %10s %9s"
          % ("mechanism", "adaptive", "g", "p_absorbed", "med_time",
             "triggers"))
    for row in rows:
        if (row["lambda"] == ref_lam and row["theta"] == ref_theta):
            print("%18s %9d %7.3f %11.3f %10.1f %9.1f"
                  % (row["mechanism"], row["adaptive"], row["g"],
                     row["p_absorbed"], row["median_absorption_time"],
                     row["mean_triggers"]))


if __name__ == "__main__":
    main()
