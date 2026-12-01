# Figure 3 — authority census, retained data, and manuscript figure

Date: 2026-10-03. Decision: **CENSUS PASS** (all five gates).

Figure 3 can be plotted entirely from retained certificates/results and deterministic
materialization of the frozen D2 Experiment B. No scientific source, configuration, retained
result, or existing Figure 2 file was changed. No stochastic experiment or new scenario was run.
The two source families are distinct constructions, not panels of one common experiment.

## Preflight and worktree policy

- Starting HEAD: `3a6410d46428db5fbbad232fd3ec845de11acfe9`.
- No `AGENTS.md` or directory-local workflow instructions were found. The available operational
  handoff is `CLAUDE_CODE_HANDOFF.md` (older, through J3); it does not supersede K1/K3A authority.
- Before the first worktree check, an explicit Figure 2 SVG ignore rule was added with the user's
  permission. The first status was therefore ` M .gitignore`, solely this task's two-line change;
  there were no pre-existing tracked modifications or untracked CSVs.
- `manuscript_figure_data/figure2_exposure_race.csv` was already tracked and unchanged. Equitable
  CSV disposition: retain the existing committed Figure 2 provenance data; do not ignore, delete,
  overwrite, or force-add unknown CSVs. Commit only the two new validated Figure 3 CSVs. There
  were no uncommitted pre-existing CSVs requiring resolution or inferred authorship.
- Figure 2 SVG remains local and ignored. Figure 3 SVG is deliberately committed; the existing
  `*.png` rule excludes its preview. A blanket SVG or CSV ignore was not introduced.
- Figure 2 extraction (`extract_figure2_data.py`), CSV, provenance report
  (`docs/FIGURE_2_DATA_PROVENANCE_CENSUS_2026-10-01.md`), and existing plotting source
  (`/Users/scoki64p/Downloads/figure2_exposure_attenuation.py`) were inspected, not edited.
- Final HEAD is the single focused commit containing this report. Its exact SHA is resolved by
  `git log -1 --format=%H -- manuscript_figure_data/FIGURE3_DATA_AND_PLOT_REPORT.md` and reported
  in the completion message. This avoids an impossible self-referential embedded commit hash or
  a second metadata-only commit. The final worktree check is performed after that commit.
- Immediately before staging, modifications consist only of `.gitignore`, this report, the two
  scripts, two CSVs, Figure 3 SVG, and `tests/test_figure3.py`; the PNG preview is ignored.

## Source/authority and panel map

All paths below are repository-relative. Rounded manuscript-census values are validation targets,
not extraction authority.

| Source inspected | Role and use |
|---|---|
| `docs/SURVIVORSHIP_RISK_CAUSAL_MANUSCRIPT_METHODS_CENSUS_2026-09-17.md` | Methods orientation; generic versus finite architecture distinction |
| `docs/SURVIVORSHIP_RISK_CAUSAL_MANUSCRIPT_RESULTS_CENSUS_2026-09-19.md` §§6.3, 6.6 and claim rows C22/MP9 | Manuscript selection; polynomial magnitude contrast and `g0=.02` matched-profile subset |
| `docs/M3_G1_SURVIVAL_MASS_GEOMETRY_THEORY_V1_0.md` | Analytic cumulative-hazard/survival geometry and phase–magnitude distinction |
| `docs/M3_G2A_SURVIVAL_MASS_ARCHITECTURE_AND_AUTHORITY_FREEZE_V1_0.md` | Prospective separation of finite evaluations and independent analytic certificates |
| `docs/M3_G2B_SURVIVAL_MASS_IMPLEMENTATION_REPORT_V1_0.md` | Implementation and qualification authority |
| `docs/M3_G2B_SURVIVAL_MASS_RESULTS_V1_0.md` §§3, 4 (Arm D), 5 | Retained polynomial-order interpretation; terminal quantities are bounded, not exact finite endpoints |
| `m3g2b_config_v1_0.json`; `survival_mass_m3g2b/config.json` | Locked design, identical parsed copies; `D_poly_0`, `D_poly_1`, `D_poly_2` |
| `m3g2b_analytic_certificates_v1_0.json`; `survival_mass_m3g2b/analytic_certificates.json` | Independent infinite-tail certificates and analytic classes; identical parsed copies |
| `survival_mass_m3g2b/results.csv` | Panel A retained terminal survival bounds, prefix/finite hazard and certified remainder |
| `survival_mass_m3g2b/manifest.txt`; `survival_mass_m3g2b/arm_checks.json` | Integrity and retained Arm D qualification; extraction checks manifest hashes of consumed inputs |
| `run_m3g2b.py::load_config`, `analytic_payload`, `_scientific_cell` | Locked config checks, prospective certificate reproduction, retained finite-plus-tail accounting |
| `survival_mass_certification.py::certify_cell`; `survival_mass_math.py::survival_interval` | Analytic certification; Decimal exponential transformation of terminal hazard bounds |
| `survival_mass_summary.py::summarize`; `exposure_intensity.py::_load_at`, `exact_intensity` | Finite prefix/cut convention and polynomial exposure implementation; not rerun for extraction |
| `docs/M3_D1_AUTONOMOUS_SAFETY_RACE_THEORY.md` | Capability/safety sign convention, exact closure, matched-investment construction |
| `docs/M3_D2_EXACT_AUTONOMOUS_SAFETY_DYNAMICS.md` §12 | Experiment B result and frozen matched profiles; “byte-identical” prose is qualified below |
| `autonomous_safety_m3d2/config.json` | D2 locked constants, schedules, horizon and additive safety increments |
| `autonomous_safety_m3d2/experimentB.csv` | Retained endpoint rows; selected by `g0 == .02`, `(s,D) == (0,20),(.5,40),(.75,80)` |
| `autonomous_safety_m3d2/manifest.txt` | Consumed config and endpoint-table hashes |
| `run_m3d2.py::run`, nested `E`, block E (“Experiment B”) | Exact recipe used for the original frozen run; no runner execution was needed |
| `time_varying_g.py::seg_const`, `seg_temp_slowdown`, `logcap_path`, `d_eq` | Qualified segment-anchored capability paths and equivalent-delay calculation |
| `autonomous_safety.py::seg_q_const`, `seg_q_accel`, `dq_for_matched_eq`, `z_path`, `dz_path`, `banked_survival` | Authoritative additive safety paths, sign convention, baseline comparison and banking definition |
| `exact_g.py::exact_g_only`; `hazard.py::one_step_hazard` | RNG-free finite synchronized evaluator and gated Pareto catastrophe probability |
| `tests/test_m3d2.py` (matched-state qualification, tolerance `1e-12`); `tests/test_m3g2b.py` (Arm D/certificates) | Existing regression and analytic qualification |
| `docs/M3_K1_GENERIC_HAZARD_AND_PARETO_SPECIALIZATION_AUDIT_V1_0.md` | Later generic hazard authority; Pareto is a specialization, not a generic theorem premise |
| `docs/M3_K3A_TIME_DISCRETIZATION_INDEPENDENT_FALSIFICATION_REVIEW_V1_0.md` §§4–5, manuscript wording repairs | Governing later temporal scope: synchronized discrete architecture, not demonstrated continuum discretization |

Panel A classifications are analytic; its finite-prefix-plus-certified-tail bounds concern
`S_infinity`, not `S_H`. Panels B/C are finite exact deterministic evaluations of retained
schedules, not asymptotic certificates. The mathematical survival accounting is shared; the
two families' opportunity/exposure configurations are not conflated.

## Mandatory gates (evaluated in order before final data/plot production)

### Gate 1 — source and authority chain: PASS

The complete G2-B locked config, prospective certificate, retained results, manifest, reports,
implementation and tests were located. D2 Experiment B's locked config, retained endpoint rows,
manifest, exact runner recipe, evaluator and qualified path builders were located. K1 and K3A
provide later generic/temporal scope; neither invalidates the selected finite values or G2-B
certificates. The selected D2 subset is explicitly manuscript-relevant in the results census.

### Gate 2 — Panel A classes and values: PASS

All three selected cells are Arm D; `cut=100`, finite evaluation `H=1599`, post-rate start `101`,
`g_post=0`, `q_post=0.019804205158855583`, `alpha=.7`, and shared
`beta=alpha(q-g)=0.013862943611198907 > 0`. Locked steady replenishment starts at step 100 at
one opportunity per step. The exposure schedule is one for order zero and `(t-100+1)^p` for
orders one/two after the cut, with inherited unit-load prehistory. The analytic authority
certifies all three as convergent, with verified premises and `certified_bound` status.

| Cell | Retained terminal survival lower | Retained terminal survival upper | Display midpoint (not exact truth) |
|---|---:|---:|---:|
| `D_poly_0` | `0.990778903888107126` | `0.990778903888107796` | `0.990778903888107461` |
| `D_poly_1` | `0.588837932849700529` | `0.588837932850327009` | `0.588837932850013769` |
| `D_poly_2` | `8.74044927938035887e-34` | `8.74044929403580886e-34` | `8.740449286708083865e-34` |

These reproduce `0.990779`, `0.588838`, `8.74045e-34`. Both retained Decimal bounds are preserved;
`terminal_survival` is their Decimal arithmetic midpoint with
`value_status=certified_bound_midpoint`. It is only a point-location convention inside the
certificate interval. The interval-to-survival transformation is independently reproduced with
`survival_interval` at its inherited 24-digit working precision followed by retained `.17E`
serialization. This is not a newly estimated terminal value.

Terminal cumulative-hazard intervals are respectively
`[0.009263873591886719,0.009263873591887396]`,
`[0.5296042896440899,0.5296042896451538]`, and
`[76.11993156681113,76.11993156848787]`. The recorded prefix, finite interval and certified
remainder accounting closes. For example, the quadratic finite `S_H=8.74059583465944e-34`
is **not** used as terminal survival.

### Gate 3 — D2 path authority: PASS

Full paths are not retained in the D2 summary tables. The route is **deterministic
materialization**, not interpolation or a new experiment. The exact block-E recipe is evaluated
only for the three retained `g0=.02` rows and their frozen baseline (`q0=.01`), horizon 400,
intervention start 100. `M0=20`, `kappa=.8`, `alpha=.7`, barrier `517947.4679232027`, `Q0=1`
are checked against the imported evaluator. The locked canonical digest and manifest file hashes
are checked. No seed is needed: evaluator and schedules are RNG-free. No scientific runner is
called, and no source outputs are overwritten.

For each profile, `dq = dq_for_matched_eq(E_Q_MAIN,s,D_EQ_MAIN)` is passed to `seg_q_accel`;
the capability schedule is `seg_temp_slowdown`. Both are compiled by the existing qualified
`logcap_path` and passed to `exact_g_only`. All retained `p_abs`, `rmst`, `lambda_total`,
`banked_survival`, `Z_final`, `B_final`, and post-window `logC/logQ` checks reproduce within
the established absolute `1e-12` tolerance (the endpoint scalars are numerically identical).

### Gate 4 — matched-state interpretation: PASS

| CSV profile ID | Retained `(g0,s,D)` | Active steps | Added safety increment `dq` | `(1-s)D` | `dq D` |
|---|---|---|---:|---:|---:|
| `pause` | `(.02,0,20)` | 100–119 | .008 | 20 | .16 |
| `slowdown_0_5` | `(.02,.5,40)` | 100–139 | .004 | 20 | .16 |
| `slowdown_0_75` | `(.02,.75,80)` | 100–179 | .002 | 20 | .16 |

The earliest step at or after onset with a common suffix of equal `logC`, `logQ`, current
catastrophe probability `h`, and opportunity gate (absolute tolerance `1e-12`, zero relative
tolerance) is **179**. At step 178 the longest profile is still unmatched; at 179 its final
active increment has been included. The first step after all half-open active windows end is
**180**, separately recorded as `all_windows_end_step`. The original runner checks the suffix
from 180; the figure's matched-state marker at 179 therefore does not contradict its convention.

Across steps 179–400, maximum differences from pause are:

| Profile | `logC` | `logQ` | `h` (and step log-hazard) |
|---|---:|---:|---:|
| `slowdown_0_5` | `8.881784197001252e-16` | `8.881784197001252e-16` | `6.505213034913027e-19` |
| `slowdown_0_75` | `1.7763568394002505e-15` | `8.881784197001252e-16` | `8.673617379884035e-19` |

The D2 report's blanket “byte-identical” wording is stronger than its own retained residuals;
use **equal to numerical tolerance**, not byte-identical paths. At 400 all three stored
`logC=7.5999999999999996`, `logQ=4.1600000000000001`, `Z=-3.4399999999999995`, and
`Delta Z=0.5600000000000005`. Matched state means capability/safety and current hazard here;
it does not mean equal survival histories or an assertion about every internal simulator variable.

### Gate 5 — numerical reproduction: PASS

| Profile | Endpoint absorption | Endpoint survival | RMST | Cumulative log-hazard | Banked log-hazard |
|---|---:|---:|---:|---:|---:|
| Pause | `0.14066641932577539` | `0.85933358067422461` | `382.53690143753357` | `0.15159809632234567` | `0.068786683284457528` |
| s=.5 | `0.14313527728861253` | `0.85686472271138747` | `381.76392519365208` | `0.15447522265563393` | `0.065909556951169262` |
| s=.75 | `0.14450538682733505` | `0.85549461317266495` | `381.37462343193295` | `0.15607548237027999` | `0.064309297236523205` |

Stable 17-significant-digit binary64 serialization is shown, not prose rounding. The manuscript
targets round to `.14067/.14314/.14451`, `382.54/381.76/381.37`, and `.0688/.0659/.0643`.
“Banked survival” is the source-defined avoided **cumulative log-hazard** relative to baseline,
not a survival-probability difference: `Lambda_baseline(400) - Lambda_profile(400)`.

Validated identities:

- `Z_t = logQ_t - logC_t`; `Delta Z_t = Z_profile,t - Z_baseline,t` (project sign convention).
- `lambda_t = -log1p(-h_t)` in this one-gated-encounter D2 evaluator; cumulative hazard is the
  inclusive sum over steps `1..t` (maximum reconstruction residual zero for these CSVs).
- `S_t = exp(-Lambda_t)` (maximum residual `9.992007221626409e-16` versus the authoritative
  evaluator's repeated survival product; that retained product is not silently replaced).
- `P_abs = 1-S_400`; `RMST = 1 + sum(S_1,...,S_399)`, with `S_0=1` implicit.
- Endpoint equality, common-state suffix, equivalent delays, safety investments and baseline
  banking close under absolute `1e-12`/zero-relative tolerance.

## Data products, schemas, and conventions

`manuscript_figure_data/figure3_terminal_survival.csv`: **3 rows, 13 columns**, ordered `p=0,1,2`.

```text
scenario_id,scenario_label,polynomial_order_p,beta,asymptotic_class,
terminal_survival,terminal_survival_lower,terminal_survival_upper,value_status,
source_artifact,source_config,source_certificate,source_report
```

`manuscript_figure_data/figure3_matched_profiles.csv`: **1,200 rows, 33 columns**, ordered
pause, s=.5, s=.75, with every integer step 1–400 within each profile.

```text
profile_id,profile_label,step,steps_since_intervention_start,intervention_start_step,
common_matched_state_step,intervention_active,log_capability,log_safety,safety_margin_Z,
baseline_safety_margin_Z,relative_safety_margin_delta_Z,encounter_hazard_h,opportunity_gate,
step_log_hazard_lambda,cumulative_log_hazard,survival,absorption_probability,rmst,
banked_survival,D_eq_target,E_Q_target,g0,q0,slowdown_multiplier_s,duration,
safety_acceleration_dq,all_windows_end_step,baseline_cumulative_log_hazard,
source_artifact,source_config,source_report,path_status
```

Step-indexed fields are end-of-modeled-step quantities, array index `t-1`; capability/safety
include that step's path increment. Cumulative hazard/survival run from the beginning, not from
intervention onset. Negative `steps_since_intervention_start` denotes pre-intervention steps.
`absorption_probability`, `rmst`, `banked_survival` are **whole-horizon endpoint summaries**,
repeated as metadata, not stepwise outcomes. `path_status=deterministic_materialization`
distinguishes new path rows from retained endpoint authority. `intervention_active` is a boolean
for the frozen half-open window; onset itself is active.

Counts/quotas, horizon and RMST are in modeled steps. `g0,q0,dq` are log increments per modeled
step; `E_Q` is accrued log-safety investment; `D_eq` is equivalent modeled-step delay. There is
no demonstrated physical-time calibration, unique event clock, or numerical continuum limit.
No Monte Carlo uncertainty, seeds or external empirical data are involved. Certificate intervals
are numerical/analytic bounds, not confidence intervals.

## Implementation and commands

Data builder: `manuscript_figure_data/build_figure3_data.py`. Consumed manifest hashes,
canonical config digests, duplicate selections, certificate regeneration, inherited constants,
numeric identities and retained endpoints are checked **before either CSV is written**.
Non-finite values, broken authority, missing/duplicate profiles and broken matched states fail
loudly. Both output paths are explicit optional arguments; defaults are anchored to the script,
not the caller's working directory. Scientific-source output paths and Figure 2 filenames are
rejected. Comments are passive voice.

Plotter: `manuscript_figure_data/plot_figure3_phase_path_survival.py`. Only the two CSVs are
read; imports are standard library, NumPy and Matplotlib, with no scientific evaluator or data
builder import. No model is executed. Selections, certificate metadata, profile consistency,
hazard/survival/margin/RMST/banking identities and the earliest matched suffix are revalidated.
The output extension selects editable SVG, PDF or PNG; PNG defaults to 300 dpi.
SVG serialization removes Matplotlib's trailing XML whitespace in memory without changing any
geometry. A staged whitespace audit exposed this formatting issue; it was corrected and the
70-test suite repeated before finalizing the single new local commit. No pre-existing project
commit or unrelated history was changed. Both unstaged and complete-task diff checks pass.

Commands used (from repository root; the scripts also work from other directories):

```bash
/opt/miniconda3/envs/NANAVIRA/bin/python -B manuscript_figure_data/build_figure3_data.py

figure3_check_dir=$(mktemp -d /private/tmp/xrisk-figure3.XXXXXX)
/opt/miniconda3/envs/NANAVIRA/bin/python -B manuscript_figure_data/build_figure3_data.py \
  --terminal-output "$figure3_check_dir/first_terminal.csv" --matched-output "$figure3_check_dir/first_matched.csv"
/opt/miniconda3/envs/NANAVIRA/bin/python -B manuscript_figure_data/build_figure3_data.py \
  --terminal-output "$figure3_check_dir/second_terminal.csv" --matched-output "$figure3_check_dir/second_matched.csv"
shasum -a 256 "$figure3_check_dir/first_terminal.csv" "$figure3_check_dir/second_terminal.csv" \
  "$figure3_check_dir/first_matched.csv" "$figure3_check_dir/second_matched.csv"
cmp "$figure3_check_dir/first_terminal.csv" manuscript_figure_data/figure3_terminal_survival.csv
cmp "$figure3_check_dir/first_matched.csv" manuscript_figure_data/figure3_matched_profiles.csv

MPLCONFIGDIR=/private/tmp/xrisk-matplotlib /opt/miniconda3/envs/NANAVIRA/bin/python -B \
  manuscript_figure_data/plot_figure3_phase_path_survival.py \
  --output manuscript_figure_data/figure3_phase_path_survival.svg
MPLCONFIGDIR=/private/tmp/xrisk-matplotlib /opt/miniconda3/envs/NANAVIRA/bin/python -B \
  manuscript_figure_data/plot_figure3_phase_path_survival.py \
  --output manuscript_figure_data/figure3_phase_path_survival.png
MPLCONFIGDIR=/private/tmp/xrisk-matplotlib /opt/miniconda3/envs/NANAVIRA/bin/python -B -m pytest -q \
  tests/test_figure3.py tests/test_m3d2.py tests/test_m3g2b.py
git diff --check
```

Both executions in `/private/tmp/xrisk-figure3.W2wEr5` yielded identical pairs of CSV hashes;
both also match the publication CSVs byte-for-byte. Temporary checks are not repository assets.
The targeted suite passed **70 tests** (12 new Figure 3 tests and 58 existing D2/G2-B tests).
Existing D2 tests include their seeded Monte Carlo conformance qualification; this is not a
scientific experiment or a source of Figure 3 values/uncertainty. No new stochastic experiment,
unrelated expensive experiment or full milestone runner was run. Tests include source
integrity, no outputs on a failed census, corruption rejection, row/step completeness, manuscript
rounding, vector paths, editable text, no raster images, and label bounds/noncollision. There
were no existing figure-specific tests; the new suite provides that coverage.

| Artifact | SHA-256 |
|---|---|
| `build_figure3_data.py` | `734ba8c0f35d9c1fd9ec57918d2a6a5968d6df95b42be1e977f4f44ac30d0ebf` |
| `plot_figure3_phase_path_survival.py` (after plot-only revision below) | `19bbe953696e9a647b4af47daacf5fe9474e4c485f68d57ddd404c6a698a9fdb` |
| `figure3_terminal_survival.csv` | `91203b92e5e11ae77a0995e82dca91899716d42de97aa3710ec965566e239ec3` |
| `figure3_matched_profiles.csv` | `d83f91ad4d807f42feb06689e25cea0a25b52a2cb9ebfe8359429d3a969aa658` |

## Original visual and vector audit (before plot-only revision below)

- Publication master: `manuscript_figure_data/figure3_phase_path_survival.svg`.
- Review preview: `manuscript_figure_data/figure3_phase_path_survival.png`, ignored, 2160×1425.
- Geometry: 7.2×4.75 inches; A spans the left column, B/C the right rows, no overall title.
  Figure 2's palette, font family, widths, grid, GridSpec ratios, horizontal spacing and bottom
  margin are retained. Top margin changes `.94 -> .91` to fit A's exact title with a line break;
  legends use 7-point text/shorter handles to avoid crossing the onset rule. Panel letters use
  the same `(-.13,1.08)` axis-relative placement and do not collide with y labels.
- A uses points, not bars or connected trajectories. Lowest bound lies above `1e-35` and is not
  clipped. Gold certificate caps remain visible beside teal markers. The intervals' true
  vertical extents are subpixel on this log scale; they are not visually inflated. Exact limits
  must be obtained from the CSV, not measured from the figure. Shared convergence annotation
  does not obscure any point.
- B/C share solid rust pause, dashed teal s=.5, and dash-dot blue s=.75. Shared vertical rules
  are at 100 (onset, dotted) and 179 (matched, dashed). The intervention start/match labels are
  in B, with identical rule positions in C. Legends do not cover trajectories.
- C shows the explicitly labelled y-range `.85–1.005`; all selected survival values are inside
  it. No second outcome axis or interpretive conclusion is added.
- Final PNG was visually inspected after layout correction. Programmatic canvas checks verify
  titles, labels and panel letters stay within the page and letters/y labels do not overlap.
- SVG inventory: **196 groups, 47 paths, 51 text elements, 35 uses, 3 clipPaths, 3 rectangles,
  zero line elements, zero embedded images**. Exactly six identified profile groups each contain
  one unmarked trajectory path: one `M` plus 399 `L` segments, all 400 steps. Marker reuse is
  confined to Panel A certificate points/caps and axis ticks, not per-step trajectory markers.
  `svg.fonttype=none`; text remains editable in Inkscape. Dashed styling does not multiply each
  trajectory into separate SVG objects. An interactive Inkscape session was not required/run.

## Caption/Results limitations and next action

1. State that A concerns three analytically convergent G2-B constructions with certified terminal
   survival bounds. The polynomial-order contrast concerns magnitude within a class; positive
   limiting survival need not be substantial survival.
2. Identify B/C as D2 Experiment B, frozen `g0=.02,q0=.01,T=400`, matched delay and safety
   investment. They do not compare the same configurations as A. Finite survival curves neither
   establish convergence nor demonstrate an optimal policy.
3. Explain that matched capability/safety and future **current** hazard need not erase earlier
   cumulative hazard. The common matched-state marker is 179, not the first resumed step 180.
   Avoid “byte-identical” except for regenerated CSVs; use tolerance-qualified path equality.
4. Do not call these calibrated AI-risk estimates, describe pause as universally preferable,
   or convert modeled-step RMST/rates into physical time without additional authority. K3A's
   synchronized discrete update scope governs the finite results.
5. No scientific/method blocker or reproducibility gap remains for this figure. The old
   byte-identity wording and subpixel interval legibility are documentation/display
   qualifications, not reasons to change scientific code or fabricate intervals.

Next manuscript action: review the SVG and write a caption using these distinctions. No new
analysis or model run is needed to plot the established Figure 3 evidence.

## Plot-only revision — 2026-10-03

Starting HEAD: `250b861ffc4c2f56a63378f3e6b34df3ac1aff43`; starting worktree clean.
Panel A labels are formatted from CSV midpoint values as `0.991`, `0.589`, and
`8.74 × 10⁻³⁴`. Certified bounds and their true-scale caps are unchanged; their explanation
belongs in the manuscript caption, not added figure text. The shared annotation now reads
“Analytically convergent cases”. Panel B reads “Matched state”, with the rule still at 179.

Panel C's inset uses all six stored steps **395–400**, with explicit x-limits **[395,400]**
and survival y-limits **[0.854,0.865]**. Placement is axis-relative
`[left=.66,bottom=.74,width=.31,height=.23]`. Profile colours/line styles match the complete
400-step main curves; no interpolation, downsampling or trajectory regeneration is performed.
The preview at the unchanged 7.2-inch manuscript width was inspected for clipping and overlaps.
An initial inset tick-label overlap was corrected by raising the inset; regression checks now
verify that neither inset frame nor ticks/x-label obscure any main trajectory or the legend.

SVG and PNG were regenerated with the plotting commands above. Plotting-only tests:
`python -B -m pytest -q tests/test_figure3.py -k 'plot_rejects or svg_geometry or plotter_has'`:
**8 passed, 4 deselected**. The plotting fixtures now read retained CSVs directly; extraction/
scientific evaluator tests were deliberately not run. All existing plotting validations remain.
`git diff --check` passes. Revised SVG: **235 groups, 60 paths, 59 text elements, 40 uses,
4 clipPaths, 4 rectangles, zero images**; six full 400-point paths plus three six-point inset paths.

Both CSV SHA-256 hashes remain exactly those recorded above (`91203b92…239ec3` and
`d83f91ad…aa658`); neither CSV, scientific data, nor extraction logic was changed. Only the
plotter, plotting tests, SVG and this report are committed; the PNG remains an ignored preview.
Final revision SHA is resolved with `git log -1 --format=%H --
manuscript_figure_data/FIGURE3_DATA_AND_PLOT_REPORT.md` and reported with the post-commit
worktree status in the completion message.
