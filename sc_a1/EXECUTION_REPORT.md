# SC-A1 execution and completion report — 5 October 2026

**PASS: one retained deterministic execution.** Exploratory branch `sc-a1-safety-clock`; closed for this bounded task, awaiting scientific review. Existing simulator, APIs, stock ordering, retained configurations/results, scientific seeds and manuscript figures were preserved. No new Monte Carlo or outcome simulation occurred. No scientific seeds were needed for the new pilot.

## Provenance and execution lock

| Field | Identity |
|---|---|
| Starting HEAD, branch | `8ebd707803a6b3399893edd03167e67ef28906b2`, `master` |
| Prospective design/source census | `8c6980656e9b968d9c7fff1d528eb420c6956839` |
| Pre-execution representation amendment01 | `55b712067621bb2c51223622dd398ef7f5a83fda` |
| Qualified implementation/config lock | `0ef804ef53be562bfe56a892223bf61d31d44738` |
| Frozen config file SHA256 | `acd6da6b0d90f1a6000b4274c0ffdeb50e211df682364f10b18ac0ef8c383f4f` |
| Execution status | `PASS`; one invocation, one retained execution |
| Runtime | 3.089257 seconds, perf_counter covering trajectories, retained recovery and CSV serialization |
| Peak process resident memory | 190.016 MiB, resource.ru_maxrss; macOS bytes divided by2^20 |
| Limits |120 seconds,1024MiB; neither approached |
| Scientific randomness | none; no scientific seeds required |

Runtime/RSS concern the bounded numerical workload, including full-path CSV production. Imports occur before the timer; peak RSS includes the imported process. Plotting and literature acquisition are reporting work outside that timer. All computation was CPU-only on the local Mac. No full retained milestone rerun, optimization, bootstrap or enlarged grid was launched.

Source completeness:42 inventoried authorities and15 pre-existing local-file hashes were checked before execution and in validation. Source_inventory.json records the starting status, current authoritative September17 documents (including their actual `(1)(1)` filenames), October3 handoff, H/D/J/K sources, retained configurations and primary PDFs. The pre-existing Figure4 edits and untracked files remain uncommitted and byte-preserved. No AGENTS.md was found. The isolated branch contains only new SC-A1 work and its tests.

Retained source identifiers:

| Source | SHA256 |
|---|---|
| `autonomous_safety_m3d2/config.json` | `27c28e23e2ce4d2fef8898f06c25cfb68009a347c4e32c19951210dfe4c7664c` |
| `autonomous_safety_m3d2/experimentB.csv` | `82a3d5bc6b1ffc90326693f96e806722b0fa3f9ec19c93ef2acd04350a800332` |
| `manuscript_figure_data/figure3_matched_profiles.csv` | `d83f91ad4d807f42feb06689e25cea0a25b52a2cb9ebfe8359429d3a969aa658` |
| `common_mode_dependence.py` | `ede196d43770118d9434e389d6f8c533d8a6035ccbb0ce81cd1351223de2e4cc` |
| `m3h2b_config_v1_0.json` | `4e766ad3da9d615d629b0e630b5a20c850a0018ad448007959f88b9e2ffb1e18` |

D2 retained canonical payload identity is1903e54522b096e5673129d5e801215b875f6bfa6a363f0daf1ce6c837282305, with implementation lockd57ffdf (historical shorthand as source report supplies). Figure3 selects its original g.02/q.01/onset100/T400 profiles: pause20, half-speed40, three-quarter-speed80, D_eq20,E_Q.16. H2 retained result authority is3d8ca2a97a9b15bd53d542630bf79b39a79d9100, config payload050c6016c1350ae1d4648f862bed9674d6a5035fb608b2a2e0416f11facb356d. H2 and the new pilot are deterministic. D2 stochastic **qualification**, not scientific-result provenance, retains base20260913 in tests/test_m3d2.py:_Us and transition_1b.child_seeds/shock_vector; those tests/files/random-number semantics were not touched or newly used for this pilot.

## Complete retained outputs and checks

144 primary trajectories at both400 and1000 checkpoints (288 rows),12 state-indexed controls (24 rows),312 total new-family checkpoint rows,156 initial-condition rows,156,000 full-path rows. Retained-profile extension:42 arms (six theta values times one shared baseline plus three combined and three capability-only arms),16,800 full-path rows at original T400. These controls are separate from the primary grid; checkpoints are read from each same1000-step trajectory, not independently tuned experiments.

Initial conditions explicitly use t0, C0=Q0=1 and marginalh0=.0001. No t0 encounter is counted; first source-style growth update and exposure are at1. The first post-update hazard can differ across arms. The new normalized barrier represents h0 consistently and never replaces the retained barrier.

Qualification:75 passed,8 plotting cases deselected;24 SC-A1 cases plus retained H/Figure3 checks. Static parsing PASS. Theta0 delegates original logQ/evaluator; C,Q,log paths,h,I,Lambda,S and RMST are bitwise equal to direct source reconstruction. Original retained endpoint/path CSV recovery meets absolute1e-12 source tolerance. Distinct matched profiles agree from179 in log coordinates; amendment01 propagates that log tolerance to raw C/Q by relative1.01e-12. This corrected a qualification representation error before execution without changing source logic or scientific cases.

Stored-output validation PASS: unique/full grid, shared initial hazard, explicit integer ceilings, account reconstruction, cumulative hazard/survival/RMST identities and monotonicity, checkpoint joins, analytic classification from specs rather than horizons, common-account divergence witness, exact theta1 state-control null, perfect-common multiplicity null, retained Figure3 endpoints and source/local hashes. Adapter conformance to public H2 passed for constant and dyadic schedules. Smooth prompt-native shares use the retained exact rational marginal-preserving primitive; the public H2 API/schedule compiler is unchanged.

## Phase labels, finite outcomes and terminal magnitude

Primary analytic labels (144 trajectories; same classification at either checkpoint):127 convergent,8 divergent with constant marginal,5 divergent through the idiosyncratic account and4 divergent at strict-comparability equality. By dependence:

| Dependence | Convergent | Constant-marginal divergence | Idiosyncratic divergence | Equality divergence |
|---|---:|---:|---:|---:|
| Independence |30|2|2|2|
| Fixed u.5 |30|2|2|2|
| Perfect commonality |34|2|0|0|
| Declining u.5 exp(-.01t) |33|2|1|0|

The12 controls add six theta1 constant-marginal divergences and six theta1.5 convergences. All executed beta values are nonnegative; rising/saturated hazards are handled analytically and in qualification, not presented as unexecuted grid results.

Both relevant margins are reported:common_margin=beta; independent_margin=beta-eta; declining_margin=beta+.01-eta. The last is a diagnostic hypothetical declining-share margin for constant-share arms, while the CSV xi field is0 for those arms. Only the arm's actual dependence selects its phase condition. Fixed-share comparisons use beta-eta, declining arms require beta>0 **and** declining_margin>0.

All312 finite cumulative hazards are represented. Five checkpoint survival values underflow to binary64 zero; these are finite-Lambda cases, not finite exposed-saturation events. Retain logS=-Lambda_T for interpretation. An underflowed numerical S is not proof of a phase or exact finite catastrophe probability1.

For every convergent new-family checkpoint, geometric remainder inequalities supply terminal survival lower/upper diagnostics. They use the exact exponential h specification and ceiling upper/lower bounds, with1e-12 relative numerical padding. They are justified analytic-inequality bounds evaluated in binary64, **not interval-arithmetic certified bounds**. Roundoff padding can place an upper endpoint up to roughly1e-12 relative above finite S when the remaining tail is tiny; intersect with S_T if displaying a logical upper bound. This qualification does not affect the phase or numerical grid. Divergent new cases have terminal survival0 analytically. Retained-profile terminal magnitude is labelled unevaluated because its infinite gate suffix was not certified in this task.

For example,g.03,theta1,kappa.7 at1000: independence Lambda1.002338,S.367020,RMST631.067 steps, but terminalS0 at equality. Perfect commonality Lambda.00471220,S.995298889,RMST995.525, terminal lower/upper about.995298888647/.995298888649. Declining share Lambda.0536610,S.947753332,RMST952.746, terminal interval about.947751191325/.947751191327. Finite survival and terminal survival are reported separately.

## Earned finite comparisons, nulls and unexpected results

At theta1.5,kappa.7,T1000, increasing g improves beta but worsens beta-eta and beta+.01-eta. All these displayed arms still converge; the opposing signs do not entail a phase crossing.

| Dependence | g.01 Lambda1000 | g.02 | g.03 | Finite direction |
|---|---:|---:|---:|---|
| Independent |.0587459|.0727722|.0962872|higher growth raises hazard|
| Perfect common |.00403194|.00352175|.00312494|higher growth lowers hazard|
| Declining half share |.0212948|.0234949|.0266734|higher growth raises hazard despite better common margin|

At theta2,kappa.7 the independent **margin** is exactly.021 across g, but Lambda1000 is.0489658/.0485959/.0482809. Integer exposure and the nonlinear log law leave a finite effect. This anticipated rate null is not an exact cumulative-risk null.

The q_aut0,kappa0 state control at theta1 has exact g-null cumulative hazards:Lambda1000=1.00005000333 under independence and.100005000333 under perfect commonality. Both diverge terminally. Theta1.5 lowers finite hazard as g increases:independent S1000=.758351/.867420/.909611,perfect-common S=.972718/.985878/.990571. This is a modeled mechanism, not an empirical policy recommendation.

The common-account falsification witness is primary_099:g.03,theta0,kappa0,decliningu. Its beta0 but idiosyncratic margin.01>0. At1000,common Lambda.09502975,idiosyncratic Lambda.04975251,S.86521066; the idiosyncratic account converges but common hazard does not. Terminal survival is0. The two-account requirement is substantive even with high finite survival.

Retained Figure3 theta0 exactly recovers S400=.859333580674/.856864722711/.855494613173 and source RMST. The combined post-window relative buffer is.56-.4theta, crossing zero at1.4; theta1 preserves the extra autonomous increment. At theta1.5,half/three-quarter combined slowdowns raise total hazard versus matched baseline by3.80419e-5/2.96877e-5, while the full pause lowers it by2.29362e-4. At theta2.5 the full combined pause still lowers hazard by7.43819e-6 although its final relative buffer is-.44. Consequently a post-window buffer sign cannot substitute for finite intervention evaluation.

The explanation is source-native exposure:the full pause closes the gate at steps107–119 inclusive (13 missed exposures),while partial slowdowns and baseline remain exposed. At theta1 capability-only, partial slowdowns have a numerical null (deltaLambda~-1.7e-18),but full pause improves S400 from.987282645 to.987864942 by the same gate mechanism. The premise “exposure held fixed” would remove this benefit; the retained comparison intentionally preserves the original stock/exposure law. At theta2 capability-only all profiles are worse than their matched baseline. No universal within-window reversal at theta1 was earned.

## Diagnostic figures and interpretation

Two CSV-only diagnostic figures are retained:diagnostic_grid.svg shows Lambda1000 over theta under fixed/capability-linked exposure; diagnostic_profiles.svg shows original-exposure matched intervention deltaLambda400. SVG text is editable. No manuscript figure was replaced. Both review PNGs were inspected. Plotting-only amendment02 records the initial hashes and change to a symmetric-log scale, making small sign reversals visible. Numerical outputs/config/theory stayed locked; no numerical rerun occurred.

Scientific statements earned: normalized coupling recovers the original safety model; coupling/exposure compose with the exact H law to give the stated derivative thresholds and opposing-margin interval; declining share requires both account conditions; the frozen examples exhibit bounded finite ranking differences and source-specific pause gate benefits. The strongest additions are explicit premises and intervention counterexamples, not a new universal growth theorem.

Claims not earned: literature-wide novelty; real elasticities or extinction probabilities; universal preference for slowing/accelerating; endogenous planner nesting at theta1; a Kuznets hump; a physical-time/discretization robustness claim; heterogeneous safety transfer; optimal or budget-matched policy; journal suitability. The bounded primary-paper comparison appears in THEORY.md with version/page references and local downloaded evidence. The autonomous/capability distinction is already present in that paper's independently improving policy example.

Recommendation on the clock branch: **materially useful as a bounded robustness/scope addition**, especially for preventing autonomous safety assumptions from being read as universal slowdown guidance and for making the H two-account premise explicit. Retain it as exploratory/supplementary pending review; it does not justify widening the headline novelty or rewriting the manuscript now. Safety-reach assessment recommends revising the two-cohort independent architecture then a separately authorized theory gate. No cohorts were implemented.

Plain English:slowing capability helps less when the same slowdown also slows safety progress. If safety improves strongly enough with capability,faster capability can lower danger per encounter. More encounters can offset that gain,and a pause can still help by temporarily eliminating exposure. Which effect wins depends on the specified safety,exposure and failure-dependence mechanisms.

## Artifact hashes

ARTIFACT_SHA256.json inventories all final SC-A1 artifacts and test source except itself; source_inventory.json retains the starting authority hashes. Output hashes:

| Artifact | SHA256 |
|---|---|
| `cases.csv` | `eb70fbb6dab882481d0c5ff4905e807d01cac2c0115dabf9844ad9f470850a63` |
| `diagnostic_grid.svg` | `2b31a59b1954ae8295048954a7c2b02e7e6c8e58a5d19193d53ee2b7140aeac7` |
| `diagnostic_profiles.svg` | `cfc979d1a8119f0c581eeb7cdfa83b295d04b88d88fb2e8e0677f9276789f1ec` |
| `execution.json` | `9a5804d957411c13bc317c955c8e849355bbb8d064db606cc632515889e4ac5f` |
| `initial_conditions.csv` | `9d344d619c6379e8f59247952b095b94705fa6f2fc3415fd93d1db4e82cf769b` |
| `retained_cases.csv` | `69da737e87a56dda6aa2c69ec4c406af2cf2aa72921e3a0137a227c910aef745` |
| `retained_trajectories.csv` | `c8705f4a11e1390287c0fa13f248e22c6e7e937253475eb1ce16780a6353f428` |
| `trajectories.csv` | `74393f51fbbac6cef99569a6d55cb0608af4f79729970d1519fd8764416177b1` |
| `validation.json` | `778c746edc83f7662e68925eda5e0a7d99a6db583e039ed796aa9d9558fed7be` |

The report/closing commit is resolved by `git log -1 --format=%H -- sc_a1/EXECUTION_REPORT.md`. Handoff is SC_A1_HANDOFF.md. This task is complete; review is the next action,not automatic canonical promotion or cohort implementation.
