# SC-A4 reach synthesis: frontier improvement, uptake and exercised stock

Reach adds a distinct main-text argument: improving frontier safety need not improve danger carried by an existing unit at the same rate, and keeping a unit present need not keep selecting it. These are separate states and mechanisms. The bounded evidence supports this distinction within the declared model; it does not identify physical downloaded models, actual uptake rates or a preferred policy. This successor assessment preserves the earlier SC-A1 reach assessment unchanged and replaces its inadmissible snapshot argument below.

## Earned histories and exact nesting

One persistent unit is designated at completed update1 from21 earned units, leaving20 removable units. Its capability and deployed safety initially equal the common birth state. All matched arms share that birth and the retained creation/cleanup histories. Subsequently zP=F_b+a(F-F_b),with a0/.5/1; zero uptake freezes birth safety, rather than assigning an unsafe initial state. Every exercised step still contains exactly one trial. The removable-versus-persistent category is selected with a declared weight, followed by its conditional hazard.

Global capability with a1 reproduces all84 SC-A3 profile/selector labels exactly: conditional hazard, stock/exposure, Lambda, survival and RMST, including33,600 step records. Vintage-fixed capability with a1 is a different model. Neither limited uptake nor capability vintage changes stock or total exercised load in these504 paths.

[Earned-history examples](outputs/reach_earned_history_examples.csv) show the full20-step capability-only pause beginning at100, at the previously informative theta1/1.5. Each number is its own matched baseline contrast at400; negative DeltaLambda means lower cumulative hazard. These profiles illustrate mechanisms already specified before execution, rather than new capacities or optimized interventions.

| theta | Persistent capability | a | Selector | DeltaLambda | Symmetric danger | Symmetric selection |
|---|---|---|---|---:|---:|---:|
|1|global|1|either|numerical zero|numerical zero|0|
|1|global|.5|maintained half|−.00422859910|−.00484460632|+.00061600722|
|1|global|.5|uniform units|+.00143755634|−.00015643630|+.00159399264|
|1|vintage-fixed|0|maintained half|+.00035069062|approximately0|+.00035069062|
|1|vintage-fixed|0|uniform units|+.00089876380|approximately0|+.00089876380|
|1.5|global|1|either|+.00022941686|+.00022941686|0|
|1.5|vintage-fixed|1|maintained half|+.00004904052|+.00015695670|−.00010791618|
|1.5|vintage-fixed|1|uniform units|−.00004197428|+.00022217650|−.00026415078|

Four substitutions of the hazard pair and selection weight yield both ordered and symmetric allocations; maximum closure error is1.11e−16. These are signed diagnostic allocations, not a causal identification of real interventions or automatically feasible cross-substituted histories. The [complete effects table](outputs/reach_effects.csv) retains both orders, interaction and during/after splits.

At theta1 the capability-only homogeneous null survives global/a1 exactly within the direction tolerance. With vintage capability/a0, both conditional hazards remain unchanged by the capability-only pause (up to source floating arithmetic), yet risk increases. The pause changes removable creation and cleanup, hence the chance of selecting the fixed-hazard persistent unit. The maintained selector also changes at intervals where R drains and P is the only category. Thus conditional-hazard invariance does not imply finite-risk invariance. At global/a.5, the same pause has opposite finite signs under the two selectors because allocation can outweigh its favorable danger contribution. At theta1.5/vintage/a1, the allocation law again changes the sign despite identical total exercised load.

Across432 matched interventions there are218 decreases,206 increases and8 numerical nulls. These counts summarize the prescribed cases, not their real-world frequency. Absolute risk and homogeneous-to-reach intervention contrasts are reported separately in [endpoints](outputs/reach_endpoints.csv); a finite improvement from a limited-reach baseline can coexist with much greater absolute risk than the homogeneous model. For example theta1/global/a0/maintained baseline Lambda=.959267,versus homogeneous .0133704. Its full capability-only pause lowers Lambda by.227791,without making it a homogeneous comparison or changing its terminal divergence under that selector.

## Which clock conclusions survive

Finite pauses return to the same long-run slopes and keep analytic phase invariant within a fixed theta/a/capability/selector and stock-law interpretation. They can nevertheless change finite magnitude through danger and selection amplitudes. Source binary unit load remains saturated by P1,so the earlier zero total-exposure benefit from reducing R survives. It is now insufficient to conclude a null total-risk effect: R can change *which* unit is exercised.

With f=.01+.02theta,frontier decay betaR=.7(f−.02). Persistent decay is betaP=.7(af−.02) for global capability,or .7af for vintage-fixed capability. These component clocks bind through h_mix=(1−wP)hR+wP hP,not through an exact sum of component log-hazards. On a tail h_mix<=rho<1,its log-hazard lies between h_mix and h_mix/(1−rho),so both weighted probability accounts must be summable.

| Stock continuation and selector | Positive terminal survival conditions in this regular family, absent finite mixture saturation |
|---|---|
|Uncapped creation; maintained half|betaR>0 AND betaP>0|
|Uncapped creation; uniform units|betaR>0; persistent share decays at gamma=.016 and makes its bounded conditional-hazard account summable|
|Literal capped creation; either selector|R eventually drains, leaving P selected with probability1; require betaP>0|

Vintage/a0 has a positive constant persistent conditional hazard. An indefinitely maintained positive selection share forces zero terminal survival regardless of later frontier improvement. Under uniform *uncapped* selection, that same constant danger can have summable exercised risk because its share falls exponentially; theta>.5 then permits positive terminal survival. Under the literal source cap, R eventually drains and both selectors repeatedly exercise P,so vintage/a0 diverges. This last result relies on the numerical cap and is not physical evidence that an old unit necessarily maintains exposure.

The literal cap can also permit vintage/a>0 convergence at theta0/.5 after removable stock drains,whereas uncapped removable exposure forces divergence. This is an analytic continuation,not an astronomical-horizon simulation or a claim of substantial surviving mass. No terminal reach magnitudes were estimated. Component saturation alone is insufficient: only an exposed mixture hazard1 is absorbing. At400,no case has mixture saturation or survival underflow. The [72 assumption groups](outputs/reach_tail_assumptions.csv) and [theory](THEORY.md) make the distinctions explicit.

## Repair of the earlier assessment

The earlier [SC-A1 assessment](../sc_a1/SAFETY_REACH_ASSESSMENT.md) proposed h_old=.001,h_new=.0001 under a purported homogeneous antecedent,then compared a safety doubling with20% old-exposure retirement. That heterogeneous snapshot was not generated from its supposedly homogeneous birth/transfer history, and its budget proxy did not establish comparable costs. It cannot establish an earned homogeneous-to-limited-reach policy-order reversal.

The replacement is the common-birth history above. At birth every category shares safety; after birth different declared uptake/capability histories can produce different hazards. Exact global/a1 nesting establishes the homogeneous antecedent. Matched source pauses then yield the recorded sign changes and danger/selection allocations. This repairs the architectural comparison without claiming an equal-cost safety-versus-retirement decision. No safety-doubling or graded-retirement numerical experiment was executed. Graded Gamma is newly authorized theory in [THEORY.md](THEORY.md),not a forgotten prior implemented requirement.

## Ecological motivation and evidential limits

Retained primary texts were reviewed again. [Comin and Hobijn](../sc_a1/sources/comin_hobijn_vintages.pdf),§§2.1–2.2,distinguish embodied vintages,adoption and realized use. [Nappa et al.](../sc_a1/sources/nappa_patching.pdf),§§II,IV–V,distinguish patch availability from installed uptake and document heterogeneous patching. [Casper et al.](../sc_a1/sources/casper_open_weight.pdf),§2 and§§4.2–4.4,discuss recall limits,downstream modification and safeguards; their retained text also acknowledges companion external safety tools as meaningful ecosystem contributions. These primary records motivate separating frontier availability from deployed uptake and exercised exposure. They do not calibrate a,selection weights,step duration,opportunity units or intervention costs,and do not show that every old copy remains forever unmitigated. No new novelty census was conducted.

Main-text placement is justified as an argument about what the homogeneous frontier clock leaves unspecified: deployed safety and exercised selection. Full release-vintage dynamics,delayed/endogenous transfer,strategic tampering,resource comparisons and heterogeneous H remain future tasks requiring their own authorization and laws. SC-A4 makes no unconditional slowdown/acceleration recommendation and changes no manuscript or canonical claim ledger.
