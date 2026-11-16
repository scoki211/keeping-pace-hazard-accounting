# SC-A6 review response

The supplied 16 November 2026 specification is preregistered in commit 97801a0.
Only this directory contains new code, configs and outputs. SC-A1--SC-A5, manuscript
sources, historical locks and the user's pre-existing worktree changes are inputs.

Use the pinned environment without installing or changing it:

```
PYTHONDONTWRITEBYTECODE=1 /Users/scoki64p/PycharmProjects/ExRisk-replication/.venv/bin/python -m sc_a6.run
```

The runner verifies its input/implementation lock and Python 3.12.13, passes the
reproduction gate, then writes the predeclared B1--B4/C1/C2 tables and results memo.
It refuses to overwrite a completed production run. No randomness or parameter
search is used. Config grids are transcribed from the dated spec. Binary64
prefixes, retained H law, 80-digit outward-enclosed integer ceilings and SC-A2
terminal inequalities use the original tolerances and padding. Bounds are
analytic inequalities evaluated numerically, not interval arithmetic certificates.
The terminal prefix is 1,000, with no adaptive precision/horizon tightening.

C2 delegates creation, immutable partition, source danger and after-step cleanup
to the existing simulator. A graded gate uses the same earned R/P states and
quota, substituting encounter count R+P. It does not retire one unit per trial.
The source barrier defines the retained h0; source hazard is reconstructed at
closed binary steps before allocating effects. OAT settings are deduplicated at
the base; all seven arms including the matched baseline are saved per setting.

All comparisons include both probabilities, their difference, relative probability
change and delta cumulative hazard. Relative change is (P_I-P_B)/P_B. Finite values
are repeated in lower/upper fields; terminal results retain interval bounds.
Numerical zero uses 1e-12 + 1e-10*max(|arm values|). Overlapping non-identical
terminal bounds are unresolved. Proven identical arms and analytically divergent
terminal probabilities equal one are structural nulls; infinity minus infinity
is undefined and remains blank. Divergent cumulative-hazard allocations are
likewise undefined. A null terminal probability does not imply null delay.

At the destination, each arm stops at its own first index reaching logC >= 6
with the retained 1e-12 allowance. The allocation functional is
F(h,E_stopped), where each exposure sequence is stopped at its own destination;
hybrid IB uses the baseline stop and BI the intervention stop. This includes
the destination's extra duration in the exposure allocation. Danger paths remain
defined on every step; there are no physical closed gates in C1.

Equalities are classified directly from the prescribed pure exponential residual:
nondecaying positive account implies divergence. No unknown equality-sequence
phase is inferred from rates alone. Both equality and its reasoning are saved.
Post-window analytic predictions refer to real exposure and the small-hazard
limit; saved ratios use exact ceiling counts and the nonlinear encounter law.
Every departure, including numerical null/unresolved endpoints, is retained.

C1 delay horizon is 5,000. C2 delay horizon is at most 2,000. The maximum allowed
uncapped baseline horizon is calculated prospectively from
ceil(M0*exp(kappa*g0*T)) < 2^60. If this is below 2,000, it is used to preserve the
required inactive guard; unreached crossings are explicitly right-censored with
reason stock_guard_limit. Otherwise unreached crossings are censored at the
specified horizon. Blank crossing/delay values never mean zero. This resolves a
specification constraint conflict without running a capped continuation; it does
not supply uncensored estimates beyond the permitted horizon.

B4 groups the 504 retained endpoint records into matched comparisons; counts of
records and groups are distinguished. B2 retains the existing 1,000-prefix
intervals for all 36 logistic paths. B3 extracts the baseline with a_tr=0 and
full uptake a_tr=1, under both capability and selection laws.

No new scientific cases outside the spec are planned. All existing inputs are
hashed before numerical work; `lock.json` records the exact implementation and
inputs. `ARTIFACT_SHA256.json` covers the final outputs and closing validation.
`RESULTS_SC-A6.md` links every unresolved and endpoint-change row without omitting
cells. The draft B1 heatmap uses only saved CSVs; no manuscript is edited.
