# SC-A2 execution and scientific report — 5 October 2026

**PASS: one bounded, locked deterministic execution.** The reviewed dependence reversal persists at fixed modeled time, a common capability destination, and terminal survival. Endpoint choice does matter: fixed-time growth nulls become strict benefits of faster arrival at the destination. No increase/decrease sign reversal across endpoints was observed in the frozen primary grid. The prospective phase crossing succeeds. Retained pause attribution shows that exposure avoidance can outweigh worse encounter danger.

The user's current editorial instruction is **main-text placement**. This round supplies a coherent candidate argument for that placement; it does not edit the manuscript or promote exploratory results into the canonical ledger. SC-A1's historical supplementary recommendation remains unchanged. Reach/cohort theory and implementation remain deferred.

## Provenance, lock and execution boundary

| Record | Identity |
|---|---|
| Starting HEAD / SC-A1 closure | `4f5e9d8931f61c4b33f3c3918a7a3853a23c79c7` |
| Starting branch | `sc-a1-safety-clock` |
| Current isolated branch | `sc-a2-clock-comparisons` |
| Prospective design/source commit | `a4bb127a96881b4257abfc7dbeb86c5b68aaba8e` |
| Design/scientific amendments | None required |
| Qualified implementation lock | `dc8539e35edff4782a0a0030228ec021ccda15b5` |
| Locked config SHA256 | `f1ea643e526388648f02e04bfc9307cd58e670482165d4d68a634d3d7beef9cb` |
| Retained execution | One invocation, PASS; zero extra tail steps |
| Scientific randomness | None; no seeds added or changed |

The source census verifies all33 SC-A1 manifest entries,74 current source records and11 local preservation records, plus the original SC-A1 source/local inventory. Existing simulator APIs, scientific configurations, stock ordering, outputs, manuscript selections and unrelated worktree edits remain byte-preserved. No AGENTS.md was found. The supplied September17 authorities and October3 handoff were read at their actual suffixed docs/ paths; the January2026 paper was inspected from the retained primary PDF. Original source and output hashes are in [source_inventory.json](source_inventory.json), SC-A1's manifest and the new closing [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json).

ψ now denotes normalized capability-to-exposure scaling. The old theoretical kappa/actual `exposure_elasticity` schema maps through a copying adapter. Retained KAPPA=.8 still generates opportunity stock. All24 reused review/control trajectories recover SC-A1 Λ/S at400 and1000 bitwise; the12 reversal-path migration tests also verify exact exposure and hazard arrays. SC-A1 files were not rewritten.

## Runtime and qualification

The CPU-only production process used 3.825421s for numerics, 0.292205s for CSV serialization, 0.486393s for imports and 0.162460s for source/input checks. The timer starts before heavy imports; total imports-through-reporting time was **4.787014s**, peak RSS **163.9375MiB**, within120s/1024MiB. Execution-record JSON writing and final console formatting follow that timer; downstream validation and diagnostic plotting are separate reporting work. CSV-only plotting including imports took 1.307776s. The count cache held9 rates (the design estimated about8); the bounded grid and ceilings were unchanged. Caffeinate kept the Mac awake throughout active work.

Qualification: **68 passed,1 deselected**, covering33 successor tests plus retained numerical/source/figure checks. The first broader invocation had68 passes and one existing Figure3 geometry failure: a title extends about1.18px past the475px canvas. That source remains untouched, and the failure is documented in [QUALIFICATION.md](QUALIFICATION.md); no full-suite pass is claimed. Stored CSV validation passes without generating new scientific trajectories. Static parsing and diff whitespace checks pass. Both new SVG diagnostics were inspected via temporary PNGs and have readable labels and editable SVG text.

Production contains268 unique normalized trajectories,252 primary plus12 controls plus4 exemplars. Review rows reuse12 of the252. Tables contain840 endpoint rows,32 bounds,504 primary adjacent-growth comparisons,10 terminal comparisons,42 retained400-step paths (16,800 rows),36 decompositions (14,400 per-step rows),24 migration records and22 minimal witnesses. There are no redundant full normalized paths. All16,800 retained path rows recover C/Q/logs/masked hazard/exposure/Λ/S bitwise; original Figure3 recovery has1,200 matched rows and retained endpoint/RMST maximum error0. Maximum decomposition closure error is 1.3877787807814457e-17.

## A. Existing reversal: finite and terminal evidence

Source initial conditions are alpha=.7,q_aut=.03,eta_aut=0,E0=10,C0=Q0=1,h0=.0001. There is no t0 encounter; update/exposure starts at1. These cases fix θ1.5,ψ.7. Finite Λ400/Λ1000 and S are exactly the stored SC-A1 evidence, not inferred from its report. Full finite S/logS and account splits are in [endpoints.csv](outputs/endpoints.csv); all terminal Λ/S and remainder bounds at both prefixes are in [terminal_bounds.csv](outputs/terminal_bounds.csv).

| Dependence | g | Λ400 | Λ1000 | Destination n | Λdestination | Sdestination | Terminal S interval (prefix1000) |
|---|---:|---:|---:|---:|---:|---:|---|
| independent | 0.01 | 0.0586941580308 | 0.0587459205596 | 600 | 0.058744361319 | 0.942947792278 | [0.942946320655, 0.942946320657] |
| fixed_half | 0.01 | 0.0313632154722 | 0.0313892085225 | 600 | 0.0313884280698 | 0.969099074676 | [0.969098317651, 0.969098317653] |
| perfect_common | 0.01 | 0.00403171281149 | 0.0040319363832 | 600 | 0.00403193471844 | 0.995976182617 | [0.995976180958, 0.995976180959] |
| declining_half | 0.01 | 0.0212942496478 | 0.0212947719918 | 600 | 0.0212947691037 | 0.97893036361 | [0.978930360782, 0.978930360783] |
| independent | 0.02 | 0.0725099386149 | 0.0727721938921 | 300 | 0.0717082229978 | 0.93080244294 | [0.929812568054, 0.929812568056] |
| fixed_half | 0.02 | 0.038016100833 | 0.0381472525496 | 300 | 0.0376148711481 | 0.963083780827 | [0.962571161006, 0.962571161008] |
| perfect_common | 0.02 | 0.00352170055867 | 0.00352174871456 | 300 | 0.00352095680787 | 0.996485234492 | [0.996484445368, 0.996484445369] |
| declining_half | 0.02 | 0.0234934105069 | 0.0234948526667 | 300 | 0.023478699959 | 0.976794780216 | [0.976779002461, 0.976779002463] |
| independent | 0.03 | 0.0948691159271 | 0.0962871778535 | 200 | 0.0846855937432 | 0.918801115813 | [0.908200793485, 0.908200793486] |
| fixed_half | 0.03 | 0.0489973058316 | 0.0497063420634 | 200 | 0.0439026808397 | 0.95704709196 | [0.951507560453, 0.951507560455] |
| perfect_common | 0.03 | 0.00312493202786 | 0.00312494256495 | 200 | 0.00311920435894 | 0.996885655305 | [0.996879934985, 0.996879934986] |
| declining_half | 0.03 | 0.0266668065655 | 0.026673447475 | 200 | 0.0262677755791 | 0.974074221395 | [0.973679146969, 0.973679146971] |

All12 review cases converge analytically. On increasing g .01→.02→.03, independent, fixed-half and declining-half Λ rise/S fall at both fixed times, the fixed destination and infinity. Perfect commonality reverses that direction at each endpoint. All8 adjacent terminal review comparisons have separated Λ/S bounds at prefix1000. No unresolved terminal review ranking remains. “Established” here means analytic inequalities evaluated with explicit binary64 padding; these are **not interval-arithmetic certificates**. Bounds are not extrapolated fits. Displayed S∞ upper limits are intersected with finite S_T. The terminal rankings can also be verified directly from the unrounded saved [terminal_pairs.csv](outputs/terminal_pairs.csv); printed decimal rounding can hide tiny interval widths.

Mechanistically, beta=.021+.35g improves the common-only decay rate, while beta-eta=.021-.35g worsens the independent/fixed-share rate. Declining share adds the fixed modeled-time xi=.01; it still requires both beta>0 and beta+xi-eta>0. A terminal convergence margin and a finite hazard ranking are separate quantities.

## B. Common capability destination and controls

The fixed destination log(C*/C0)=6 is prospectively independent of outcomes. Stop at the first completed update reaching6 within1e-12 log tolerance; include its whole trial. Stops are600/300/200 for g .01/.02/.03 and150/75 for exemplar g .04/.08. All frozen stops report raw logC6 and overshoot0. Qualification also checks a real overshoot and both sides of the tolerance boundary. There is no interpolation or timestep change.

At state coordinate x, elapsed modeled time is x/g, autonomous safety is q_aut*x/g and declining share is .5exp(-xi*x/g). Thus slower growth earns more autonomous safety before a given capability state, while faster arrival encounters fewer completed time-indexed trials. xi remains a time-clock rate; its slope in x is xi/g. This explains why endpoint choice can alter a comparison without removing the review reversal.

State-indexed controls q_aut0,eta_aut0,ψ0,E10:

| θ | Dependence | Destination Λ at g=.01 | g=.02 | g=.03 | Fixed-time comparison |
|---:|---|---:|---:|---:|---|
| 1 | independent | 0.600030002 | 0.300015001 | 0.200010000667 | exact g-null |
| 1 | perfect_common | 0.0600030002 | 0.0300015001 | 0.0200010000667 | exact g-null |
| 1.5 | independent | 0.250295230414 | 0.124928600969 | 0.0831398951386 | higher g lowers Λ |
| 1.5 | perfect_common | 0.0250295230414 | 0.0124928600969 | 0.00831398951386 | higher g lowers Λ |

At θ1 the fixed-time path is an exact g-null at both horizons, under either dependence law. At the destination Λ=n_g*ell(h0) for perfect commonality and10 times that for independence: fewer trials strictly benefit faster arrival. For example independent destination S rises .548795171→.740807108→.818722565; common-only S rises .941761708→.970444078→.980197693. Constant-hazard permanent support nevertheless gives S∞0 analytically. At θ1.5 the controls improve with higher g at both fixed time and destination; terminal control bounds were not added beyond the authorized A/C allocation.

No continuous-time intensity model or discretization robustness claim is introduced. These are per-step probabilities and discrete log-hazard sums; physical-time units would require an additional model/mapping.

## C. Prospective phase crossing and count representation

With θ1.5,ψ.7, the independent margin .021-.35g crosses0 at g.06. At g.04 it is+.007 (beta.035,eta.028); at g.08 it is-.007 (beta.049,eta.056). Ceilings do not change positive exponential comparability. Encounter hazard decays without saturation on both paths. Independence therefore crosses from positive S∞ to zero S∞, while perfect commonality converges at both growth values:

| Dependence | g | Λ400 | Λ1000 | Destination n | Λdestination | Sdestination | Terminal S interval (prefix1000) |
|---|---:|---:|---:|---:|---:|---:|---|
| independent | 0.04 | 0.135170134642 | 0.143697104604 | 150 | 0.0940037645032 | 0.910279335485 | [0.866037630571, 0.866037630573] |
| perfect_common | 0.04 | 0.00280750114414 | 0.0028075034786 | 150 | 0.00279277141242 | 0.997211124746 | [0.997196433873, 0.997196433874] |
| independent | 0.08 | 2.21499635125 | 157.068365239 | 75 | 0.0998466646345 | 0.90497617225 | [0, 0] |
| perfect_common | 0.08 | 0.00199127320074 | 0.00199127320686 | 75 | 0.00194079681468 | 0.998061085314 | [0.998010708061, 0.998010708062] |

All2 exemplar terminal comparisons are established: independent survival worsens to0; perfect-common survival improves. This is an illustrative mathematical crossing, not an empirical development threshold. The independent g.08 path has finite Λ1000=157.068365239 and S1000≈6.11e-69, which is **nonzero and not underflow**; its terminal S0 is analytic divergence. Exemplar fixed-destination independent S changes only .910279335→.904976172, but that finite modest difference does not contradict the infinite phase change.

At g.08 exposure first exceeds2^53 at step615. The largest count is20,916,594,960,129,961,539,070,712 at1000. Integer ceilings use80-digit Decimal enclosures with identical lower/upper ceilings, cross-checked at110 digits in qualification. Counts remain Python integers without truncation or encounter enumeration. Only their aggregate log-hazard product is rounded, through the retained safe integer-product primitive. [witnesses.csv](outputs/witnesses.csv) retains the count-limit neighbors and endpoints. No additional terminal accumulation or adaptive search occurred.

## D. Pause/slowdown decomposition

Each intervention mechanically substitutes earned conditional-danger and native exposure paths into the same retained independent H law. Source stored hazard is gate-masked; recovering conditional hazard from C/Q on closed steps prevents falsely attributing exposure avoidance to improved danger. These substituted paths do not rerun a new stock history and are not automatically feasible policies.

Both exact ordered allocations, their symmetric average and the mixed difference close to ΔΛ. The allocation convention matters whenever there is interaction; there is no uniquely identified causal percentage. Representative retained results, with negative ΔΛ beneficial:

| θ | Arm | ΔΛ | Symmetric danger | Symmetric exposure | Mixed difference | Final relative buffer |
|---:|---|---:|---:|---:|---:|---:|
| 1 | combined_s0.0 | -0.00116113152107 | -0.000593528872931 | -0.000567602648134 | 4.40429010814e-05 | 0.16 |
| 1 | capability_only_s0.0 | -0.000589624098675 | 1.86347248396e-19 | -0.000589624098675 | -2.71050543121e-20 | 0 |
| 1.5 | combined_s0.0 | -0.000229362343209 | 4.08526893205e-05 | -0.000270215032529 | -5.22570046475e-06 | -0.04 |
| 1.5 | combined_s0.5 | 3.80418883754e-05 | 3.80418883754e-05 | 0 | 0 | -0.04 |
| 1.5 | combined_s0.75 | 2.96877160219e-05 | 2.96877160219e-05 | 0 | 0 | -0.04 |
| 1.5 | capability_only_s0.0 | -6.54352396865e-05 | 0.000215791900456 | -0.000281227140143 | -2.72499156917e-05 | -0.2 |
| 1.5 | capability_only_s0.5 | 0.000200257001244 | 0.000200257001244 | 0 | 0 | -0.2 |
| 1.5 | capability_only_s0.75 | 0.000155463912285 | 0.000155463912285 | 0 | 0 | -0.2 |
| 2 | combined_s0.0 | -4.81946160689e-05 | 8.07899628396e-05 | -0.000128984578909 | -1.48974482368e-05 | -0.24 |
| 2 | capability_only_s0.0 | 7.80430152559e-06 | 0.000142295685084 | -0.000134491383558 | -2.59110575361e-05 | -0.4 |
| 2.5 | combined_s0.0 | -7.43818876104e-06 | 5.42927555102e-05 | -6.17309442713e-05 | -1.29911375344e-05 | -0.44 |
| 2.5 | capability_only_s0.0 | 1.3774435194e-05 | 7.82591721629e-05 | -6.44847369689e-05 | -1.84987229296e-05 | -0.6 |

All full pauses close13 gates at107–119 inclusive, recovered from source support; no arm adds extra exposure. Partial slowdowns close no gates and have exactly zero exposure allocation and mixed difference. Per-step exposure allocation is entirely these gate closures, not a change in conditional danger. The complete36-arm ordered/symmetric totals and own-window/after splits are in [decomposition.csv](outputs/decomposition.csv), with [per-step evidence](outputs/decomposition_steps.csv) and [earned source paths](outputs/retained_paths.csv).

At θ1.5 combined full pause, symmetric exposure avoidance is−.000270215033, offset by+.0000408526893 worse encounter danger, giving−.000229362343 net benefit. Avoidance is117.8% of the net benefit under this convention because danger offsets part of it. The danger contribution splits+.000003530338 during the pause and+.000037322351 after. Danger-first/exposure-second is+.000043465540/−.000272827883; exposure-first/danger-second is−.000267602182/+.000038239839. Mixed difference is−.00000522570046.

The capability-only θ1.5 pause has−.000281227140 symmetric exposure and+.000215791900 danger, net−.000065435240: exposure avoidance429.8% of net benefit, with substantially larger offsetting danger. These ratios are arithmetic descriptions of the stated convention, not policy shares. At θ1 capability-only the danger contribution is numerical zero and its whole benefit comes from skipped exposure; at θ1 combined, autonomous additions remain and provide additional danger improvement. At θ2 capability-only, danger outweighs avoidance and the full pause is harmful. At θ2.5 combined, the full pause remains beneficial despite final buffer−.44. Failed/universal-pause predictions are not suppressed.

A final relative buffer measures post-window conditional encounter state: combined .56−.4θ,capability-only .4(1−θ). It omits the accumulated encounters and gate closures. At θ1.5 both combined partial slowdowns share the full pause's final buffer−.04 yet are harmful; the pause is beneficial because it skips encounters. A final buffer cannot replace cumulative intervention evaluation.

## E. Primary sign and analytic phase map

The prospective252-trajectory grid was used once, with two adjacent g pairs per θ/ψ/dependence and three endpoints. [grid_pairs.csv](outputs/grid_pairs.csv) contains504 differences, each with the frozen absolute/relative zero tolerance. Directions are finite differences, not exact derivatives.

| Endpoint | Λ increases | Λ decreases | Numerical zero |
|---|---:|---:|---:|
| T400 |60|96|12|
| T1000 |60|96|12|
| Destination |60|108|0|

T400 and1000 have identical direction labels. The12 fixed-time numerical nulls become decreases at the destination; no strict increase/decrease flip occurs. Those nulls arise at θ1 with ψ0 under all4 laws, and at θ1 with ψ.35/.7 under perfect commonality. For ψ0 the aggregate path at θ1 is unchanged; for perfect commonality multiplicity never affects its hazard. Stopping earlier removes positive trials. This is an endpoint change in the restraint implication, while the reviewed θ1.5 dependence reversal remains.

Analytic phases are derived from exact-decimal specifications, not fitted to Λ or finite S:248 primary cells converge; at θ.75,ψ.7,g.03 independence/fixed-half diverge via a negative idiosyncratic margin; at θ1,ψ.7,g.03 those2 laws diverge at exact equality. Common beta is positive in all primary cells, and declining xi saves these particular idiosyncratic margins. Strict exponential-comparability equality leaves nondecaying terms. For more general sequences rate equality would need residual factors/support analysis; it is not a universal divergence rule.

The common margin derivative is alpha(θ−1); the independent/fixed-share and declining margin derivative is alpha(θ−1)−ψ, with xi fixed. At θ2,ψ.7 the latter derivative is0, yet all saved adjacent finite Λ differences decrease. Residual ceiling effects, changing common danger and nonlinear ell terms still affect finite sums even when an exponential margin is fixed. Conversely an analytic divergent terminal Λ has no finite derivative. No terminal bounds were expanded across the252-cell surface.

## Primary-paper comparison and main-text interpretation

The local January5,2026 Trammell–Aschenbrenner PDF, printed pp.5–7 (§2.2), compares complete technology paths with common endpoints and changes time spent in risky states via a technology-coordinate risk density. The q_aut0 controls recover the analogous fewer-time-trials mechanism in this discrete family. Printed pp.10–11 (§3) distinguish state and transition risk, with transition penalties potentially changing acceleration's result. Their p.14,§4 opening already introduces independently improving policy over time and an infinite-horizon argument favouring stagnation in that example. The clock distinction is not claimed as absent from their paper. [THEORY.md](THEORY.md) gives the precise local primary-evidence comparison and link.

SC-A2 does not nest endogenous spending, their transition-risk function, their whole model or a Kuznets curve. It shows how fixed-marginal dependence, encounter multiplicity and earned stock support enter a different architecture. No journal suitability or literature-wide novelty claim is made.

Plain-English interpretation: growth reaches a capability state sooner, but that can also mean less autonomous safety and more partly independent encounters. Whether restraint helps therefore depends on the endpoint, the shared-versus-independent hazard structure, and whether slowing actually avoids encounters. In the reviewed family the dependence result survives the endpoint change; in the controls faster arrival breaks a fixed-time null. In the retained pause, avoided encounters can dominate worsening danger. These three pieces can support one main-text restraint argument organized around explicit comparison assumptions. They do not support an unconditional recommendation to slow growth or a universal pause benefit.

The next scientific decision is whether this supplies one coherent restraint argument and what a separately authorized reach branch would add. Reach remains deferred without new cohort theory/code. No automatic canonical or manuscript promotion follows this execution.

## Retained output hashes

Source hashes and preservation evidence are in the committed census; all new report/code/config/test/output hashes, excluding the manifest itself, are in ARTIFACT_SHA256.json. Reporting-only changes are separate from the numerical lock. The complete output identities at closure are:

| Retained output | SHA256 |
|---|---|
| `clock_comparison.svg` | `5f9ab0bfe783931e77b7675a8932fc0033dd2a874ded77a6944b6fb3038ea840` |
| `decomposition.csv` | `d3a280e12e377d5f45324c43049d63201c537749de1f622faf555e0877c0b3ab` |
| `decomposition_steps.csv` | `9a760d2a10cd58a2a0858a968dc40c60e18bfbe1a2ce131fe389bbe42743f793` |
| `endpoints.csv` | `19dbce22c08b1039a184045a6188e27f4bc4d2137830b2c4ff8bd86b7335c98d` |
| `execution.json` | `6faa9b74ef1caeacefbb584893fa477785fb889073d00c795b0b9cf3c8a7bd6c` |
| `grid_pairs.csv` | `d602a708bbd4f752b8490e8ef3a6d68656ff105c79a00626f48e0328784da117` |
| `migration_checks.json` | `cafea2fc7b41038c3ef23cf64118d40aca323d4ec0fef019470214815b4c30b8` |
| `pause_decomposition.svg` | `94449612deba594a3f7105fd4332eae64d99b3981d7aef3e76abbc729a6311d5` |
| `plotting.json` | `ec28f4cd96c4d66b1695202e5272e4cd98d1d5637e52c0b4b431109ba3d7456c` |
| `retained_paths.csv` | `6f03dee1c0571a5c1ded4e9f7bef0c2928ad1f8971b99ef50d5e39a37c721dca` |
| `terminal_bounds.csv` | `8f8bb1c7d881c96a129cd04d549d5aa03cf26adfb7ada0dde5d3edbb3d234830` |
| `terminal_pairs.csv` | `1bc005e3550a24547b6d5e837892da6f36b37db8985f8cd9aac7a6ce0eebd898` |
| `validation.json` | `49509aa2d6ae09d7bfab5bd2efd3c0bdd9e47c0e42220021033103e740f8f355` |
| `witnesses.csv` | `eecfae5e319c16ad9cfae257bac807b5dd712dba49d443ce93263778fdf1a320` |
