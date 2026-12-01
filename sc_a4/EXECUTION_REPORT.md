# SC-A4 scientific and execution report — 5 October 2026

**PASS.** All three prescribed logistic capacities preserve the SC-A2 dependence reversal, despite bounded exposure and a positive long-run margin. The earned-unit reach experiment establishes a separate limitation of the frontier clock: uptake determines persistent conditional danger, while selection determines how often that danger is exercised. The [reach synthesis](REACH_SYNTHESIS.md) supplies the main-text argument and repairs the earlier snapshot assessment in successor files.

## Source authority, isolation and locks

Starting HEAD/SC-A3 closure: `06b591db0b0056077d634133ece1b5b8d74f5e0b`, starting branch `sc-a3-persistence-restraint`. Work is isolated on local `sc-a4-logistic-reach`. [Source inventory](source_inventory.json) records starting status,143 authority/output hashes and11 current local-preservation hashes. SC-A1/A2/A3 closing manifests (33/25/23 entries) and prior preservation records all pass. Canonical simulator logic, APIs, configuration, seeds, prior outputs/manifests, manuscript/ledger and unrelated work remain unchanged.

Prospective design/source/config commit: `b251cf2b86ccbb565ddbbf40a132001165831d0e`. Qualified numerical implementation lock: `85dce38ba90f8c0a0742e811ce9e2e99856aef1d`. Locked config SHA256: `1f255a0584ef7ab38bf590c1eb42c44493feff9d5bf3c595f854303faf590b93`. No scientific-design amendment or production rerun occurred. After output inspection, the logistic plot's x ticks were reduced to the three prescribed growth values; only CSV-based presentation was regenerated. Post-execution analyze.py creates derived comparison tables without new scientific paths. This presentation/analysis addition does not change the numerical lock or any production CSV.

The attached SC-A4 document authorizes this scope and automatic synthesis after gates. [DESIGN.md](DESIGN.md),[OUTPUT_SCHEMAS.json](OUTPUT_SCHEMAS.json),[THEORY.md](THEORY.md) and [CAP_CLAIM_AUDIT.md](CAP_CLAIM_AUDIT.md) freeze inputs,ceilings,birth,clocks,one-trial selection,tolerances,tail interpretation and budget. No AGENTS.md was found. No full release-cohort programme,heterogeneous H,graded-Gamma grid,endogenous budget,merge or publication was performed.

## Logistic findings

36 paths use K100/1000/10000,g.01/.02/.03 and four retained marginal-preserving H laws. Normalized alpha.7,q_aut.03,theta1.5,psi.7,E0=10,h0=.0001 and no t0 encounter are unchanged. Real logistic e(0)=10,integer E0=10; intrinsic r=.7g matches the exponential control but initial real log slope r(1−10/K) is .63g/.693g/.6993g across the three capacities,versus .7g for exponential exposure. Decimal80 enclosures certify the mathematical integer ceiling at every computed step,with qualification cross-checks at110 digits. Counts never exceed K; no post-rounding cap correction is used.

Endpoints are400,1000 and first completed update reaching logC6 within1e−12: destination stops600/300/200 at increasing g,with no material overshoot. All trial mass through that update is included. Exponential controls are read from SC-A2 stored endpoints; none are newly run. Perfect commonality recovers all27 corresponding old endpoints bitwise.

| K | Independent Lambda400,g.01 | Independent Lambda400,g.03 | Directions at400/1000/destination/terminal |
|---:|---:|---:|---|
|100|.0555956841|.0627468274|Higher g raises risk under independent,fixed-half and declining-half; lowers risk under perfect commonality|
|1000|.0583788418|.0830973706|Same|
|10000|.0586453723|.0916726717|Same|

All96 matched direction comparisons against the old exponential family are preserved. All24 capacity/endpoint/adjacent-growth dependence-reversal comparisons are preserved; none is eliminated or reversed. [Finite comparisons](outputs/logistic_pairs.csv),[old-control comparisons](outputs/exponential_comparisons.csv),[reversal summary](outputs/logistic_reversal_summary.csv) and [complete direction comparison](outputs/logistic_reversal_comparison.csv) retain the exact values and labels.

Long-run exposure growth is0 and beta=.0245/.028/.0315>0. All36 cases have summable aggregate hazard under all four laws and positive terminal survival. The finite approach to saturation nevertheless raises cumulative risk with g under three laws. Thus improving the long-run margin is not the same as improving finite or terminal risk magnitude. This finding survives every tested capacity; it is not a general statement about arbitrary capacities.

The fixed1000-step prefix is the entire numerical path. Geometric inequalities yield72 bounds at400/1000,without tail fitting or adaptive extension. All24 adjacent-growth terminal rankings have disjoint1000-prefix Lambda intervals; **0 unresolved rankings**. This is an evaluated analytic bound with numerical padding,not interval certification. [Terminal bounds](outputs/logistic_bounds.csv) and [terminal rankings](outputs/logistic_terminal_pairs.csv) retain both Lambda and survival intervals. No extra prefix step was used.

## Reach findings and theory

504 T400 paths reuse42 persistent SC-A3 profiles,with six theta values,seven arms,three uptake values,two capability laws and two selection laws. All16,800 source rows recover exactly; global capability/a1 recovers84 profile/selector labels and33,600 steps exactly,including hazard,exposure,stock,Lambda,S and RMST. Vintage-fixed capability/a1 remains a distinct model. All paths have P1 and400 exercised unit trials. No extra persistent trial is added.9072 compact witnesses replace a redundant201,600-row full-path CSV.

Each432 intervention compares with its own theta/a/capability/selector baseline and with its matched homogeneous contrast. Complete [endpoints](outputs/reach_endpoints.csv) and [effects](outputs/reach_effects.csv) include absolute risk,ordered/symmetric danger-selection attribution,interaction and during/after splits. There are218 decreases,206 increases and8 numerical nulls. Maximum native versus substituted-effect discrepancy is7.77e−16; maximum allocation closure error1.11e−16. No400-step mixture saturation or survival underflow occurs. These are distinct checks; a saturated component alone need not saturate the selected mixture.

The [synthesis](REACH_SYNTHESIS.md) explains specific earned comparisons. At theta1/global/a1,the capability-only pause remains a numerical null. At theta1/vintage/a0,the same pause increases risk exclusively through changed selection despite unchanged conditional hazards. At theta1/global/a.5,it lowers risk with maintained selection but raises risk under uniform selection. At theta1.5/vintage/a1,maintained versus uniform selection again gives opposite finite signs. The conclusions therefore require explicit uptake,capability and selection assumptions; persistence alone does not justify a hazard floor.

[THEORY.md](THEORY.md) derives all binding clocks from the one-trial mixture,using comparability of weighted probability accounts rather than an incorrect sum of component log-hazards. Under uncapped maintained selection,betaR and betaP must both be positive. Under uncapped uniform selection,the persistent share decays at gamma=.016 and its bounded conditional-hazard account is summable;the removable account still requires betaR>0. Under literal capped creation,R ultimately drains,so both selectors need a summable persistent suffix. Vintage/a0 then diverges,whereas under uncapped uniform selection it can converge at theta>.5. Finite pauses preserve within-model analytic phase while changing magnitude. No terminal reach mass or astronomical horizon was computed.

The cap table qualifies earlier infinite-horizon claims conditional on uncapped creation or continuing support while preserving every old classifier and finite result. The2^60 cap is an overflow safeguard,not an empirical opportunity frontier; independent exogenous arrivals are outside that cap. Graded Gamma is newly authorized theory: exact integer fixed-danger avoided-hazard identity and persistent-floor bound; homogeneous H closure term; and an explicit Bernoulli-exercise alternative for fractional Gamma with correct denominators. No fractional encounter count or new graded numerical grid was used. Generic margin derivatives,common/declining-share clocks and equality residual conditions are stated separately from finite-risk derivatives.

## Qualification, execution and validation

[Qualification](QUALIFICATION.md):157 tests passed,1 previously documented Figure3 geometry test deselected,in29.18s;30 cases are new SC-A4 tests. This is a targeted check,not a full repository-suite claim. Known Figure3 title overflow remains unchanged. New modules parse and staged changes pass whitespace checks.

One authorized CPU-only production invocation: `python -B -m sc_a4.pilot`. No randomness,seeds,Monte Carlo,bootstrap or optimization was added. [execution.json](outputs/execution.json) records:

| Timing boundary/resource | Measured |
|---|---:|
|Imports|.597224s|
|Source census/preservation|.261759s|
|Logistic numerics + CSV serialization|.884606s|
|Reach numerics + CSV serialization|1.389900s|
|Total imports through component reporting|3.157278s|
|Peak process RSS|146.968750MiB|
|Ceilings|300s /1024MiB|

The total starts before imports and includes source gates and both components' computation/CSV reporting. It is sampled before the small final execution.json serialization/print. Qualification,plotting and saved-output validation are separate. [validation.json](outputs/validation.json):63,400 checks passed,in.352430s after module imports,with0 new scientific paths. These checks cover strict schemas/counts,endpoint joins,stock/load,birth/transfer,selection,mixture law,survival,tail-bound/ranking logic,recovery records,matched contrasts and both attribution orders.

Exactly two editable-text SVGs are derived solely from saved CSVs: [logistic diagnostic](outputs/logistic_diagnostic.svg) and [reach diagnostic](outputs/reach_diagnostic.svg). Temporary PNGs in/private/tmp were visually inspected for title/axis/legend clarity. First plotting pass1.367411s; after the tick-only presentation correction the final pass4.930175s,including imports and SVG/PNG saves. No science was rerun. The final [plotting record](outputs/plotting.json) records this pass. Derived-table [analysis record](outputs/analysis.json) confirms0 new scientific paths. Output directory is approximately4.5MiB before reports/manifests.

Caffeinate kept the Mac awake during the work and is stopped on completion. Closing [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json) hashes all new artifacts except itself,and includes the SC-A4 test file. Historical sources/manifests and unrelated local files are verified again before closure. The [handoff](SC_A4_HANDOFF.md) identifies the current scoped result; no canonical promotion or manuscript edit follows automatically.
