# Results §3.4: persistence and remediation evidence census

Date: 2026-10-03. **Numerical evidence verified; wording qualifications recommended.**
No scientific or reproducibility blocker prevents a revised section. Generalized stock-sensitive
exposure and floor results are analytical, not retained nonbinary numerical experiments.

Starting/final HEAD: `8ebd707803a6b3399893edd03167e67ef28906b2` (no commit made).
Pre-existing work: modified `manuscript_figure_data/figure4_dependence.svg`, modified
`manuscript_figure_data/plot_figure4_dependence.py`, and untracked `.vscode/`. These are preserved.
Only this report, `extract_section34_evidence.py`, `section34_persistence_remediation.csv`, and
`tests/test_section34_evidence.py` were added. No manuscript, figure, scientific source, locked
configuration or retained result was edited. No figure was created.

## 1. Primary authority map

Paths are repository-relative; synthesis is not used as numerical or theorem authority.

| Authority | Relevant location/use |
|---|---|
| `docs/M3_I1_PERSISTENT_NONRETIRABLE_DANGER_THEORY_V1_0.md` | §§4–7 partition, conditional retirement, gate and exposure; §8 exact survival criterion; §§12–13 constant-hazard divergence and safety attenuation |
| `docs/M3_I2_PERSISTENT_NONRETIRABLE_DANGER_IMPLEMENTATION_REPORT_V1_0.md` | Frozen implementation/qualification chain; superseded by retained results for execution claims |
| `docs/M3_I2_PERSISTENT_NONRETIRABLE_DANGER_RESULTS_V1_0.md` | §4 numerical results; §§5.1–5.3 matched-stock closure reversal and explicit infinite-sequence arguments |
| `m3i2_config_v1_0.json` and `persistent_danger_m3i2/config.json` | Identical locked config copies: three cells, stock 12 at step 1, horizon 80, unit load/retirement, independence |
| `m3i2_analytic_classification_v1_0.json` and `persistent_danger_m3i2/analytic_classification.json` | Independent infinite-specification phase/closure authority, copied and reproduced |
| `persistent_danger_m3i2/{paths.csv,results.csv,manifest.txt,scientific_checks.json}` | Direct retained step rows, numerical endpoints, file integrity and matching checks |
| `persistent_danger.py::_partition_created_units`, `_persistent_base`, `exact_persistent_intensity` | Existing-stock designation, persistent isolation, survival-conditioned state update |
| `persistent_danger_certification.py::classify_persistent_danger`; `run_m3i2.py::analytic_payload`, `_path_rows` | Independent theorem authority and original path schema |
| `docs/M3_J1_SCALABLE_REMEDIATION_THEORY_V1_0.md` | §§3–5 ordering/quota/constant-stock closure; §§6–7 persistent null and monotonicity; §§12–13 non-rescue scope; §18 de-persistence deferred |
| `docs/M3_J2_SCALABLE_REMEDIATION_IMPLEMENTATION_REPORT_V1_0.md` | Prospective operation and conformance authority |
| `docs/M3_J2_SCALABLE_REMEDIATION_RESULTS_V1_0.md` | §5 retained three-cell table; §5.2 benefits; §5.3 explicitly **qualification-only** fast-persistent null |
| `m3j2_config_v1_0.json` and `scalable_remediation_m3j2/config.json` | Three scientific cells plus separate `fast_persistent_qualification` block; immutable design |
| `m3j2_analytic_classification_v1_0.json` and `scalable_remediation_m3j2/analytic_classification.json` | Closure certificates and separate `qualification_only_fast_persistent` theorem entry |
| `scalable_remediation_m3j2/{paths.csv,results.csv,manifest.txt,scientific_checks.json}` | Retained scientific paths/endpoints and source integrity; no retained fast-persistent path table |
| `scalable_remediation.py::exact_scalable_remediation`, `_capacity_base`, `derive_actual_retirement` | Post-survival, nonbankable quota and retirable-only removal |
| `run_m3j2.py::analytic_payload`, `_earn_cell`, `_path_rows`; `scalable_remediation_certification.py::certify_origin_remediation` | Exact frozen qualification reconstruction and independent closure/drain check |
| `tests/test_m3j2.py::test_21_fast_persistent_risk_path_is_exactly_identical`, `test_22_fast_persistent_H_inputs_and_outputs_are_identical`; `tests/test_m3i2.py` | Qualification provenance, not additional retained scientific experiment |
| `docs/M3_J3_STOCK_SENSITIVE_EXPOSURE_AND_PERSISTENT_FLOOR_THEORY_V1_0.md` | §§4–8 generalization/premises; §9 floor and impossibility; §§10–11 leverage and saturation; §§13–16 strictness, magnitude/phase distinctions and nonclaims |
| `docs/M3_K1_GENERIC_HAZARD_AND_PARETO_SPECIALIZATION_AUDIT_V1_0.md` | Later generic summability hierarchy; mechanistic decay is a specialization, and full H convergence requires both accounts |
| `docs/M3_K2_HARMFUL_PROPENSITY_FACTORIZATION_AND_GENERIC_HAZARD_COMPOSITION_V1_0.md` §§2–3 | Propensity/consequence factorization and its scope, not tested intervention efficacy in I2/J2 |
| `docs/M3_K3A_TIME_DISCRETIZATION_INDEPENDENT_FALSIFICATION_REVIEW_V1_0.md` §§7–8 wording repairs | Synchronized discrete update scope and integer quota per survived open step; no physical-time rate interpretation |

The extractor checks both manifests, all consumed config/certificate/path/endpoint/check-file
hashes, canonical config digests, source/copy agreement and prospective certificate reproduction.
It checks J2's locked scientific-module hashes before reconstructing the qualification. The
retained tables, not report rounding, supply every retained numerical value.

## 2. Independently checkable claims

Abbreviations below: **I1/I2** and **J1/J2/J3** refer to the full authority paths above. IDs are
literal source `cell_id` values except Q4, which is explicitly the separate qualification.

| Claim in submitted section | Direct location and scenario(s) | Evidence type and conditions | Verdict |
|---|---|---|---|
| Two matched finite-stock cases retain one nonremovable unit | I2 config/results/paths: `B_C_persistent_no_safety`, `D_persistent_safety_growth`; I1 §4 | Retained + definition: both total 12, partition `(11,1)`, `g=0`; only scientific cell parameter `q` changes `0 -> .04`. Not matched marginal hazards. | Supported with qualification: define matching and surviving-history semantics |
| That unit keeps exposure active after removable stock is exhausted | Same paths; I2 §5.1; I1 §§5–7 | `R=0` at start of step 12, `P=1`, `I=E=L=1` thereafter. Infinite openness requires the infinite fixed-stock designation, not openness at 80 alone. | Supported with qualification: binary gate, continuing unit load, survival-conditioned path |
| No safety growth gives positive hazard, divergent cumulative hazard and zero terminal survival | `B_C_persistent_no_safety`; I2 §5.2; I1 §12; locked I2 classification | Infinite constant `h=9.999999999998903e-5`, independent encounter every step, no saturation; `sum lambda=infinity`. Positivity alone would not establish divergence. | Supported as written for this specified case |
| Safety growth gives convergent hazard and positive terminal survival | `D_persistent_safety_growth`; I2 §5.3; I1 §13 | Independent unit load, `g=0,q=.04,alpha=.7`, nonsaturated prefix/tail; `beta=.028>0`, exponential attenuation | Supported as written for this specified case |
| `S_80=.9920/.9969`, not phase evidence | I2 `results.csv::S_H`, checked against paths for the same two IDs | Retained endpoints round correctly; classes supplied independently by infinite specifications | Supported as written |
| Persistence prevents exposure ending but not necessarily extinction | I1 §§7–8, I2 matched cases; J3 §9 | General persistence alone need not create exposure: load can end or `Gamma(0,P)=0`. Here binary support and unit load continue. | Supported with qualification: scope the first clause to retained construction |
| All-retirable quota 1 versus 4 closes at steps 13 versus 4 | J2 `A_unit_fully_retirable`, `B_fast_fully_retirable`; J1 §5 | Fixed `(12,0)` origin stock, no later creation; risk precedes retirement; every named cleanup step is survived | Supported with qualification: first **closed** step, not last cleanup operation or guaranteed sample-path closure |
| Hazard `.0012001 -> .0003000`, survival `.998801 -> .999700` | Same J2 rows, `Lambda_H,S_H`, direct retained paths | Independent unit exposure until closure, otherwise identical inputs; all manuscript rounding reproduces | Supported as written |
| Greater removal at every step cannot increase exposure/hazard/risk for monotone support | J3 §§6–8, no numerical scenario ID | The actual theorem orders **quotas** `r_F>=r_S`, matched surviving histories, initial stock/creation, `P,L,h,u`, same monotone-in-`R` map and same independent/H operator | Supported with qualification: replace actual-removal wording and supply matching premises |
| Persistent quota increase is exact risk-null despite changed removable-stock path | J2 §5.3, config `fast_persistent_qualification`, analytic `qualification_only_fast_persistent`, tests 21–22; comparator `C_unit_persistent` | Frozen qualification, reconstructed with existing machinery; all risk arrays identical, max start-of-step R difference 8 | Supported with qualification: not a fourth retained J2 scientific cell |
| Binary gate explains null, not universal persistence-induced ineffectiveness | J3 §§5,11–12; J2 same qualification | Map saturates at any `P>0`, with matched hazard/load/dependence. Other saturated maps can also be null. | Supported as written; saturation is the more general reason |
| `E_floor=L Gamma(0,P)` is an ordinary-remediation lower bound | J3 §9, analytical only | Nonnegative R, G3 monotonicity in R at fixed P, fixed nonnegative L and same Gamma; floor need not be positive | Supported with qualification: explicitly retain these assumptions |
| Divergent floor forbids positive terminal survival under such remediation | J3 §9, analytical only | Ordinary removal touches R only; fixed `P,L,h,u`, creation/other inputs independent of chosen quota, independent/H hazard map monotone in E | Supported with qualification: not an unconditional intervention impossibility claim |
| Convergent floor permits finite improvements above it | J3 §§10,13–15, analytical only | Improvements can be weak/null; strict benefit needs changed exposure and a hazard-strict region. Finite benefits are possible even if the floor diverges. Summable floor alone does not establish total summability. | Supported with qualification |
| Propensity, consequence, load, dependence and persistence interventions “remained available” | J3 §9 exclusions/§16 nonclaims; K2 factorization; I2 safety comparison; J1 §18 | Mathematical quantities that can change the floor, not all implemented/tested feasible interventions. Only the specific safety-growth contrast is directly evaluated here; de-persistence is deferred. | Unsupported as an empirical/implemented-efficacy claim; supported only as explicit outside-the-theorem possibilities |

## 3. Verified numerical evidence and indexing

Both I2 persistent cells have identical 80-step stock, retirement-counter, gate and exposure
paths: maximum discrepancy **0** for every component. The total-created ledger stays 12 across
all cells; persistence reclassifies the first-created existing unit, leaving 11 retirable plus
one persistent. It is not an additional thirteenth unit. Only safety growth differs in the two
persistent cases; horizon, alpha, barrier, capability, creation, retirement, load and independence
are fixed. Their hazard differs from step 1: `9.999999999998903e-5` versus
`9.723883668011402e-5`. Maximum hazard discrepancy is `8.935414956206491e-5`. Calling them
“matched hazard” or “same initial marginal hazard” would be incorrect. I2's check with that latter
name concerns the fully-retirable versus no-safety pair, not the safety-growth pair.

### Proposed compact evidence table (Table X)

This five-row table avoids duplicating I2/J2 unit-capacity null rows. Values here are exact
retained binary64 endpoints except the clearly identified reconstructed qualification.

| Evidence case | Initial `(R,P)` | q | Quota | First start step with R=0 | First closed exposure step | Lambda_80 | S_80 |
|---|---|---:|---:|---:|---|---:|---:|
| I2 persistent, no safety | `(11,1)` | 0 | 1 | 12 | none | `0.008000400026667786` | `0.992031517997919` |
| I2 persistent, safety growth | `(11,1)` | .04 | 1 | 12 | none | `0.0031468368717301114` | `0.9968581092298674` |
| J2 all retirable, unit quota | `(12,0)` | 0 | 1 | 13 | 13 | `0.0012000600040001684` | `0.9988006597800497` |
| J2 all retirable, quota four | `(12,0)` | 0 | 4 | 4 | 4 | `0.0003000150010000421` | `0.9997000299990001` |
| J2 persistent, quota four: frozen qualification | `(11,1)` | 0 | 4 | 4 | none | `0.008000400026667786` | `0.992031517997919` |

All stock paths are conditional on survival to the named step. Unit-quota all-retirable cleanup
finishes **after step 12**, so first exposure closure is **13**; quota-four cleanup finishes
after **3**, so closure is **4**. With persistence, removable depletion finishes after steps
11 or 3 (first zero R at starts 12 or 4), but total available stock never depletes: P remains 1.
The retained `closure_time=-1` means no closed step in the finite path; the independent analytic
certificate, not this sentinel alone, establishes infinite nonclosure.

For all-retirable quota one versus four:

- Maximum total-created/P discrepancies: 0; maximum R discrepancy: 9 units.
- While both are exposed (steps 1–3), stored hazard/exposure discrepancies are 0. After the fast
  path closes, its stored hazard is gate-masked zero; this does not mean its conditional
  one-trial hazard law was directly changed by remediation.
- `Delta Lambda_80=0.0009000450030001263`; `Delta S_80=0.0008993702189503683`.

For persistent quota one versus four, maximum discrepancies in **P, gate, load, exposure, h,
step hazard, cumulative hazard and survival are all exactly 0** over all 80 steps, with no
tolerance needed. R differs by up to **8** units. The faster path's actual retirement is zero
after it drains, while the slower path still removes stock. Thus pointwise actual removals are
not ordered even though quotas are ordered.

## 4. Infinite-sequence support and full theorem scope

For the no-safety construction, `C=Q=1`, fixed finite barrier, `L=E=1` forever, and a permanent
unit imply constant `0<h_*<1`. Every infinite-sequence log-hazard is `ell(h_*)>0`; its sum
diverges and `S_infinity=exp(-infinity)=0` (I1 §12, I2 §5.2, frozen independent certificate).

For safety growth, `C=1`, `Q_t=exp(.04t)`, unsaturated Pareto consequence gives
`h_t=h_* exp(-.028t)`; `beta=alpha(q-g)=.028`. A geometric hazard sequence is summable, and
`h <= ell(h) <= h/(1-h_1)` on this nonsaturated decreasing sequence also bounds its log-hazard
sum. With the finite nonsaturated prefix and continuing independent unit exposure,
`Lambda_infinity<infinity` and `S_infinity>0` (I1 §§8,13; I2 §5.3). This is the existing theorem
argument, not a new tail fit or extrapolation from 80 plotted rows. No new terminal probability
was calculated. A merely positive hazard or a merely open gate is not a divergence proof.

The J3 generalization requires:

1. Matched surviving histories, same initial R and same start-of-step creation, with greater
   integer **quota** at every eligible step. Actual cleanup is capped by available R; unused
   capacity is not banked; current risk precedes survival-conditioned cleanup.
2. The same persistent path P, nonnegative load L, and Gamma. Gamma is nonnegative/integer,
   `Gamma(0,0)=0`, and nondecreasing in R at fixed P (G3). Monotonicity in P is not needed for
   the matched-P theorem; strict monotonicity/additivity are not required.
3. The same conditional encounter hazard h and H share u, with the same independent or H
   aggregate map. Exposure ordering cannot be converted to hazard ordering if these inputs
   change with the remediation policy.
4. For impossibility, P/L/h/u, creation and other inputs are fixed independently of quota.
   Compare the full supported floor log-hazard sequence, not P alone or a scalar growth rate.

Strict finite benefit additionally needs positive load and a support change at a hazard-strict
state. Plateaus, `h=0`, perfect commonality with two positive counts, or exposed saturation can
prevent strict benefit. The floor can be zero even with P>0. A summable floor does not guarantee
positive terminal survival if the retirable excess is nonsummable (J3 §§13–15). Finite-prefix
benefits can occur even with a divergent floor. K3A preserves these conditional statements but
does not license physical-time rates, asynchronous update reinterpretations or real-world
remediation efficacy.

## 5. Proposed replacement §3.4

“Table X” refers to the compact evidence table above; publication numbering remains to be assigned.
These paragraphs are proposed text only and have not been inserted into a manuscript.

Two matched deterministic evaluations began with twelve units of dangerous opportunity, one of
which was designated persistent rather than added to the stock. Only autonomous safety growth
differed: q=0 without continuing improvement and q=0.04 with improvement, at fixed capability.
On both survival-conditioned paths, eleven removable units were retired by the end of step 11,
but the persistent unit sustained one encounter per modeled step thereafter. Survival at step
80 was 0.9920 and 0.9969, respectively (Table X). Their long-run outcomes followed from the
infinite hazard sequences, not these finite values. Constant encounter hazard in the no-growth
case gave divergent cumulative log-hazard and zero terminal survival; exponential attenuation
with growth gave summable log-hazard and positive terminal survival. Persistent opportunity
prevented closure in this unit-load binary-gate construction without determining the survival phase.

When all twelve units were removable, increasing the ordinary-remediation quota from one to four
units per survived open step reduced the number of cleanup steps from twelve to three. The first
closed exposure step moved from 13 to 4. Cumulative log-hazard at the 80-step horizon fell from
0.0012001 to 0.0003000, while survival rose from 0.998801 to 0.999700 (Table X). Current exposure
preceded each conditional cleanup operation, so stock depletion at the end of a step first
eliminated exposure at the following step.

The frozen persistent-stock qualification showed a different result. The same quota increase
drained the eleven removable units by the end of step 3 rather than step 11, but left the exposure,
hazard and survival sequences exactly unchanged (Table X). Under the binary gate, one persistent
unit already supplied the same exposure support as any larger positive stock. This null was a
saturation property of the exposure map, not a general result that remediation is ineffective
whenever persistence exists.

Analytically, greater pointwise remediation quotas weakly lower retirable stock on matched
surviving histories. If exposure support is nondecreasing in retirable stock, this cannot increase
exposure, aggregate hazard or absorption risk, provided creation, persistent stock, load,
conditional encounter hazard and dependence are held fixed. For the generalized map,
ordinary remediation cannot lower exposure below

\[
E_t^{\mathrm{floor}}=L_t\Gamma(0,P_t).
\]

If the floor's cumulative log-hazard diverges, no ordinary-remediation schedule acting only on
removable stock restores positive terminal survival under those fixed inputs. Reducing exposure
above the floor can still improve finite-horizon outcomes when the map and hazard operator permit
a strict reduction. A summable floor alone does not establish positive terminal survival: the
remaining retirable excess must also be summable. These results do not determine the effects of
interventions that change persistence, load, encounter hazard or dependence.

## 6. Extraction, verification and publication recommendation

- Script: `manuscript_figure_data/extract_section34_evidence.py`.
- CSV: `manuscript_figure_data/section34_persistence_remediation.csv`, **560 rows × 34 columns**,
  seven explicitly identified scenarios, ordered by source family/cell and step 1–80.
- All six scientific-cell paths are direct retained table extraction. The only reconstructed
  path is `qualification_fast_persistent_capacity_4`, sourced from the unchanged J2 config's
  separate qualification block and certificate. `run_m3j2._earn_cell` and `_path_rows` preserve
  full existing behavior; the milestone runner is not run. Risk arrays are checked **exactly**
  against retained `C_unit_persistent`, endpoints against its retained summary, and drainage
  against the independent qualification certificate. No new parameter choices are introduced.
- CSV fields include parameters/designation/quota, start-of-step created/retired/available stock,
  gate/load/E, stored h, step/cumulative hazard, survival, depletion/closure indices, analytic
  status and source/config/certificate/endpoint paths. Stock-to-exposure is the retained binary
  gate; nonbinary Gamma data are not fabricated. Cumulative hazard includes steps 1 through t.
- `encounter_hazard_h` preserves the historical **gate-masked** path: zero when unexposed. It
  is not a newly supplied counterfactual conditional hazard on closed steps. `actual_retirement`
  is a post-survival quantity in J2; `actual_retirement_post_survival` is intentionally blank for
  I2 because that column is not stored there. Retired counters and available stock are present.
- All numerical identities use stable `log1p`, retained binary64 values and the inherited
  `rtol=1e-12`, `atol=1e-15` check. Integer identities/matching and qualification risk equality
  are exact. Max residuals: step hazard identity `7.995991022080595e-19`, cumulative sum **0**,
  survival exponential `8.881784197001252e-16`. The stored product survival and step hazards
  are preserved rather than silently replaced by recomputed projections.

Commands run:

```bash
/opt/miniconda3/envs/NANAVIRA/bin/python -B manuscript_figure_data/extract_section34_evidence.py
/opt/miniconda3/envs/NANAVIRA/bin/python -B -m pytest -q \
  tests/test_section34_evidence.py tests/test_m3i2.py tests/test_m3j2.py
```

**77 tests pass** (six new evidence tests plus existing I2/J2 qualification). One initial new
failure-path test used a prohibited output location; its fixture was corrected to reach the
intended missing-authority check. No scientific code was changed. Two independent extraction
executions with `--output` into `/private/tmp/xrisk-section34.ByaR4c/{first,second}.csv` are
byte-identical and match the permanent CSV. No stochastic experiment, new configuration,
extended-horizon run, new nonbinary analysis or plot was produced.

SHA-256:

- Script: `82e6d7708e0500083148005747b6de2948675907435c298ef66cef3e44f51c0f`.
- CSV: `0ea0524509519d407da8b8b5288225fcd9f410d0f8cba21de3628bcdd65ca938`.

**Recommendation:** use the compact table, not another figure at this stage. It directly separates
removable depletion from exposure closure, reports the two finite probabilities alongside distinct
analytic phases, and labels the persistent quota-four row as qualification. A further figure would
repeat binary-gate trajectories without supplying nonbinary evidence. J3's generalized result
should be presented explicitly as theory. Intervention feasibility/efficacy outside ordinary
remediation, especially de-persistence, remains unestablished by these experiments; this is a
scope limitation, not a blocker for the qualified replacement section.

Changes remain uncommitted to preserve the unrelated dirty worktree. Source completeness is
sufficient for the numerical claims and conditional theorems; no empirical calibration is implied.
