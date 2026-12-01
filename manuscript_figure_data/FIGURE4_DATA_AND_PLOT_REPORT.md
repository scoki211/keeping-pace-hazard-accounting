# Figure 4 — narrow source census and verification

Date: 2026-10-03. **PASS: primary matching verified; declining-share comparison qualifies for Panel C.**
Starting HEAD: `597aa866d5e42b20e9c2285b2b03302aed6530fa`; initial worktree clean. No `AGENTS.md`
was found. Scientific sources/configurations/results and Figures 2/3 are unchanged.

## Source chain and selections

| Repository-relative authority | Role |
|---|---|
| `docs/M3_H1_DEPENDENCE_COMMON_MODE_RISK_THEORY_V1_0.md` | Marginal-preserving joint family, exact two accounts, regular asymptotic assumptions |
| `docs/M3_H2A_COMMON_MODE_DEPENDENCE_ARCHITECTURE_AND_AUTHORITY_FREEZE_V1_0.md` | Prospective earned-source boundary, rational and dyadic schedules |
| `docs/M3_H2B_COMMON_MODE_DEPENDENCE_IMPLEMENTATION_REPORT_V1_0.md` | Pre-execution implementation/qualification, not endpoint authority |
| `docs/M3_H2B_COMMON_MODE_DEPENDENCE_RESULTS_V1_0.md` §§3–8 | Retained execution and interpretation; supersedes earlier reporting-format hashes |
| `m3h2b_config_v1_0.json`; `common_mode_dependence_m3h2b/config.json` | Locked seven-cell design; identical parsed copies, canonical digest verified |
| `m3h2b_analytic_classification_v1_0.json`; `common_mode_dependence_m3h2b/analytic_classification.json` | Locked analytic classes, independent of finite output; copied payload and prospective reproduction checked |
| `common_mode_dependence_m3h2b/results.csv` | Retained total/account endpoints and premises, unique selection by `cell_id` |
| `common_mode_dependence_m3h2b/manifest.txt`; `arm_checks.json` | Consumed input hashes; retained exact shared `freeze_E` and fixed-marginal checks |
| `m3f2_config_v1_0.json`; `nonbinary_exposure_m3f2/config.json`, `results.csv`, `manifest.txt` | Locked inherited `freeze_E`; canonical/file hashes, endpoint, post-window total, RMST and exposure count checked |
| `run_m3h2b.py::_paths`, `_earn_f2`, `dependence_spec`, `analytic_payload`, `_scientific_row` | Committed reconstruction recipe, original indexing and reporting contract |
| `exposure_intensity.py::exact_intensity`; `exposure_replenishment.py::a_steady`; `time_varying_g.py::logcap_path` | Exact inherited exposure path and qualified capability/safety schedules |
| `common_mode_dependence.py::build_u`, `exact_common_mode` | Rational/dyadic shares and exact finite dependence transform |
| `common_mode_certification.py::classify_common_mode`; `tests/test_m3h2b.py` | Analytic classifier and existing conformance tests |
| `docs/M3_K1_GENERIC_HAZARD_AND_PARETO_SPECIALIZATION_AUDIT_V1_0.md` §§9–13 | Later full two-account convergence conditions; H2 shorthand requires inherited positive beta |
| `docs/M3_K3A_TIME_DISCRETIZATION_INDEPENDENT_FALSIFICATION_REVIEW_V1_0.md` | Governing synchronized modeled-step scope, not physical-time calibration |

Only six `freeze_E` cells are selected. `A1_independence_convergent` uses `freeze_D` and is
**excluded**: it would not be a matched exposure comparison.

| Panel(s) | Exact retained ID | Dependence schedule from onset | Analytic class |
|---|---|---|---|
| A/B | `A2_D1_independence_stress` | `u=1` | divergent |
| A/B | `C1_D2_partial_half` | `u=1/2` | divergent |
| A/B | `B1_D3_perfect_common` | `u=0` | convergent |
| C | `E1_increasing_below` | `2^(-floor(n/200))` | divergent |
| C | `E2_increasing_equality` | `2^(-floor(n/100))` | divergent at locked dyadic equality |
| C | `E3_increasing_above` | `2^(-floor(n/50))` | convergent |

Classes are extracted from the independent analytic artifact, **not fitted to the CSV curves**.
All selected cells have `beta=ln(2)/100=0.006931471805599453 > 0`,
`eta=ln(2)/50=0.013862943611198907`. Declining-share rates are `xi=ln(2)/200`,
`ln(2)/100`, `ln(2)/50`. The regular convergence requirement is **both** `beta>0` and
`beta+xi>eta`; leading-rate equality generally needs residual analysis. E2's divergent verdict
is specifically for its locked bounded-factor dyadic schedule, not every equality case.

## Matching census and materialization route

Retained H2 artifacts contain endpoints, specifications and arm checks, **not full path tables**.
The CSV is documented deterministic materialization of the existing frozen experiment, using
the original committed `_earn_f2` and `exact_common_mode` machinery. It is not direct path-table
extraction, interpolation, a new configuration or an additional scientific experiment. No
milestone runner, stochastic experiment, seed selection or scientific-core edit was performed.
The extractor reconstructs one locked `freeze_E` source and shares that earned object exactly as
the original H2 runner does. Six original dependence specifications are applied. The resulting
endpoints/account totals, RMST and exposure counts are checked against the retained rows before
writing. Source classification is reproduced from specifications only.

Across **all six** full paths, maximum matching discrepancies are:

| Quantity | Maximum discrepancy | Required tolerance |
|---|---:|---|
| Encounter hazard `h_t` | **0** | exact array equality (zero relative/absolute tolerance) |
| Realized exposure `E_t` | **0** | exact nonnegative integer equality |
| Step grid | **0** | ordered unique integer steps 1–1200 |
| Onset/horizon | **0** | exact `T=200`, `H=1200` |
| `g_post,q_post,alpha,beta,eta` and inherited source selection | **0** | identical locked parameters and metadata |

All post-onset steps are exposed and nonsaturated. Retained totals: **53,477,517** encounters
over the whole horizon, **53,477,326** from onset through 1200 inclusive; maximum exposure
**1,048,576**. `g_post=0`, `q_post=0.009902102579427792`, `alpha=.7`, prehistory capability
increment `.02`; one capability-independent arrival per modeled step from 200.

Panel C passes: every declining schedule is exactly `u=1` before onset **and at onset**, with
initial share one, normalization `n=t-200`, rate numerator one, horizon 1200. Only rate
denominators 200/100/50 differ. First halvings occur at elapsed steps 200/100/50. Endpoint shares
are `.03125`, `.0009765625`, and `9.5367431640625e-7`. This is a clean bounded-factor staircase
comparison, not three differently initialized exponentials. Fixed-share variants likewise
preserve `u=1` before 200; perfect commonality starts exactly at 200.

## Derived quantities and endpoint reproduction

On exposed nonsaturated steps, the source derives exact rational
`c=(1-u)h`, `p=uh/(1-c)`, with `c+(1-c)p=h`.
The two step accounts are `-log1p(-c)` and `E[-log1p(-p)]`; the evaluator's special single-trial
representation and literal independence delegation are preserved, not replaced by an approximate
formula. Closed exposure masks all accounts to zero. Exact rational shares are retained as
numerator/denominator as well as binary64 projections.

Array index is `t-1`. Elapsed time is **modeled steps** `n=t-200`, not physical time. Whole-horizon
cumulative hazard includes `1..t`. Post-onset cumulative hazard is an ordered sum of stored step
hazards over **200..t inclusive**; it is zero for pre-onset rows. At `n=0` the onset step's hazard
has already been included (there is no artificial zero anchor). The common pre-onset prefix is
`0.10791459757024902`. Full total and post-onset fields are kept separately, and their subtraction
identity is checked with rounding tolerance rather than forced bit identity.

| Scenario | Retained whole-horizon total | Reconstructed post-onset endpoint | Panel B label |
|---|---:|---:|---|
| Independent | `170.40295250814287` | `170.29503791057263` | `170` |
| Half idiosyncratic | `85.37214887203395` | `85.2642342744637` | `85.3` |
| Perfect common | `0.34092068618085114` | `0.23300608861060207` | `0.233` |
| xi=ln(2)/200 | `15.524381249777381` | `15.416466652207134` | not plotted in B |
| xi=ln(2)/100 | `1.8358048364258608` | `1.7278902388556117` | not plotted in B |
| xi=ln(2)/50 | `0.4682558071422466` | `0.3603412095719977` | not plotted in B |

Endpoint labels are three-significant-digit formatting of the plotted CSV endpoint, not manually
entered report values. No CSV values are rounded to prose precision. The independently ordered
common/idiosyncratic cumulative accounts can differ from their total by up to
`1.1368683772161603e-13` (half-share case). The locked accounting tolerance is `rtol=1e-12`,
`atol=1e-15`; all checks pass. Total cumulative reconstruction from stored step hazards has
maximum discrepancy **0**; marginal projection residual is at most `2.168404344971009e-19`,
with exact rational reconstruction verified inside the authoritative evaluator. Retained endpoint
scalars reproduce numerically identically. No Monte Carlo uncertainty is relevant.

## Products, scripts and validation

All permanent products are under `manuscript_figure_data/`:

- `build_figure4_data.py`: deterministic, noninteractive, explicit `--repo-root` and `--output`;
  defaults are script-relative. Missing/duplicate source rows, broken hashes/specifications,
  nonmatching paths or endpoints fail before CSV output. No scientific logic is duplicated.
- `figure4_dependence.csv`: **7,200 rows × 37 columns**; six scenarios in the table's order,
  all 1,200 steps per scenario. It includes scenario/family labels, absolute/elapsed step,
  onset mask, `h,E,u`, exact u fraction, `c,p`, common/idiosyncratic step and cumulative accounts,
  total/prefix/post-onset cumulative hazard, `beta,eta,xi,g_post,q_post,alpha,horizon`, exact
  dependence specification, analytic/equality status and artifact/config/classification paths.
  `path_status=deterministic_materialization` prevents confusing path provenance with retained
  endpoint-table extraction. Account cumulative fields are whole-horizon, not post-onset.
- `plot_figure4_dependence.py`: scientific inputs are **CSV only**; no model imports or execution.
  Matching, shares, primitive-to-derived identities, cumulative conventions and metadata are
  revalidated. SVG, PNG and optional PDF are selected through `--output`; default PNG 300 dpi.
- `figure4_dependence.svg`: editable publication master.
- `figure4_dependence.png`: ignored review/publication-quality raster, **1470×2280** pixels.
- `tests/test_figure4.py`: source-repeatability, corruption rejection, zero masking, labels,
  vector completeness and clipping/legend/letter-overlap checks.

Commands (repository root; same scripts work with absolute paths from another directory):

```bash
/opt/miniconda3/envs/NANAVIRA/bin/python -B manuscript_figure_data/build_figure4_data.py
MPLCONFIGDIR=/private/tmp/xrisk-matplotlib /opt/miniconda3/envs/NANAVIRA/bin/python -B \
  manuscript_figure_data/plot_figure4_dependence.py
MPLCONFIGDIR=/private/tmp/xrisk-matplotlib /opt/miniconda3/envs/NANAVIRA/bin/python -B \
  manuscript_figure_data/plot_figure4_dependence.py --output manuscript_figure_data/figure4_dependence.png
MPLCONFIGDIR=/private/tmp/xrisk-matplotlib /opt/miniconda3/envs/NANAVIRA/bin/python -B -m pytest -q \
  tests/test_figure4.py tests/test_m3h2b.py
git diff --check
```

**59 tests pass**: 12 new figure tests and 47 existing H2 qualification cases. Both extraction
executions into `/private/tmp/xrisk-figure4.dzc3pB/{first,second}.csv` are byte-identical and match
the permanent CSV. The new repeatability test also checks two independent outputs. No unrelated
experiments or test suites were run. SVG whitespace is normalized in memory without geometry
changes. Passive-voice comments are used.

| Artifact | SHA-256 |
|---|---|
| Builder | `e1290396a8f05eb5583a6d363ce118f9f763fab005c59c43ce26c40591e93014` |
| Plotter | `c13065cd504d0c9890e79e6a21a56f6c0f3085e5b1131ef6b018de1807ff4cb8` |
| CSV | `7d7f98fab8086b91be02bcfd6cab66896f0cce27d21e6548b88e236af86d0819` |

## Visual audit and limitations for the caption

Three vertically stacked panels, **4.9×7.6 inches**, use the established sans-serif typography,
palette, 1.8-point trajectories, restrained grid and colour/line-style redundancy. Nine unmarked
paths retain all **1,001 post-onset steps** each; no downsampling or smoothing occurs. All three
y-axes are logarithmic. Plotted values are positive; any zero is explicitly masked, never shifted
by an arbitrary offset. The test suite exercises that zero-handling path. Axis headroom avoids
legends over curves; blank x-margin accommodates B's endpoint labels without altering data.

The final PNG was visually inspected at manuscript proportions. A long B y-label and early
legend overlap were corrected; titles, legends, labels and panel letters now pass noncollision
and page-bound checks. SVG: **500 groups, 47 paths, 55 text elements, 122 uses, 3 clipPaths,
3 rectangles, zero embedded images**. Exactly nine scientific trajectory groups contain one
path each (one M plus 1,000 L segments); repeated uses are axis ticks, not per-step markers.
`svg.fonttype=none` preserves editable text. No Inkscape interaction was required.

No scientific blocker remains. Caption qualifications:

1. This is a **marginal-preserving within-step joint-law family**, not a general finding that
   common-mode vulnerability is protective, a calibrated AI-risk estimate, or an estimate of
   pairwise correlation. An added systemic catastrophe channel is not being modeled.
2. The finite curves/endpoint labels do **not** establish convergence. Classes come from the
   locked analytic specifications; terminal survival/hazard magnitudes are not certified here.
3. State post-onset inclusion, modeled-step units, dyadic share normalization and the full
   two-account regular condition. Jumps arise from discrete exposure/share schedules, not noise.
4. Retained full paths were unavailable: exact locked deterministic materialization, with retained
   endpoint/manifest checks, is the reproducibility route. No source table or model was modified.

Publication workflow follows the existing figure commits: only the new report/scripts/CSV/SVG
and focused tests are included; PNG remains ignored. Final SHA is resolved by `git log -1
--format=%H -- manuscript_figure_data/FIGURE4_DATA_AND_PLOT_REPORT.md` and reported with
the final worktree status, avoiding a self-referential embedded commit hash.
