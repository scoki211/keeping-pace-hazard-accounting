# SC-A6 results — 16 November 2026

Prespecified grid only; no manuscript changes or exploratory scientific runs. Reproduction gate passed before production result tables were written. Signs refer to catastrophe probability; negative deltaLambda and delta probability are reductions. Intervals are padded binary64 evaluations of analytic bounds, not certified interval arithmetic.

| Prediction | Verdict | Evidence |
|---|---|---|
| P1 | supported | 492 nonzero-derivative terminal pairs (both-divergent excluded); 0 strict contrary signs. b1_prediction_deviations.csv lists all finite/terminal departures; declining-law two-account signs are fully retained in b1_comparisons.csv. |
| P2 | partly supported | 0 B1 strict finite/terminal reversals observed; 52 B1 label changes are null transitions, with every row listed in endpoint_sign_changes.csv. No strict reversal near the derivative threshold was observed. |
| P3 | supported | Exact derivative zero at alpha=.7/theta=1.5/psi=.35; terminal labels by law and growth pair: independent/0.01->0.02=decrease; independent/0.01->0.03=decrease; independent/0.02->0.03=decrease; fixed_half/0.01->0.02=decrease; fixed_half/0.01->0.03=decrease; fixed_half/0.02->0.03=decrease; declining_half/0.01->0.02=decrease; declining_half/0.01->0.03=decrease; declining_half/0.02->0.03=decrease; perfect_common/0.01->0.02=decrease; perfect_common/0.01->0.03=decrease; perfect_common/0.02->0.03=decrease |
| P4 | partly supported | 960 post-window V0 ratios; 12 literal iff exceptions (integer ceilings/nonlinear common account matter at equality). Full ratios and real-exposure prediction: c1_profiles.csv, endpoint=T1000. |
| P5 | supported | 1080 commonality ratios, 0 contrary numerical labels; exposure absent from commonality hazard. theta=1 capability-only is an identity; combined adds safety. |
| P6 | supported | Independent theta=1.5/psi_tot=.7/onset100 capability-only pause ratios at1000: V0=0.8693582571; V1=1.000000046; V2=1.150273799. Full theta threshold patterns retained; exact ceilings can perturb boundary equalities. |
| P7 | supported | All C1 phases agree across matched arms. Both-divergent terminal probabilities are analytically1; divergent Lambda allocations undefined. c1_delay.csv reports crossings or horizon censoring, not avoided catastrophe. Common theta1 capability-only is exactly null at fixed-time/terminal endpoints; its own destination has additional elapsed steps. |
| P8 | supported | Terminal versus post-window label differences: 441; c1_post_window_differences.csv lists every case (including null/unresolved labels). |
| P9 | partly supported | 0 nonzero X without extra closure; 252 theta>=1 harmful arms with X=0, so the asserted net-sign implication does not hold generally. Backlog/closure/onset/quota results: c2_binary_sensitivity.csv. |
| P10 | supported | 20/20 graded capability-only pauses below theta=2.142857 lower cumulative hazard; 0 contrary DeltaLambda signs. 8 probability changes receive numerical-zero labels even though DeltaLambda<0; stable absolute/relative differences are retained. Witness cells: all architectures/onsets, theta0 through2, capability_only_s0 in c2_graded.csv. |
| P11 | partly supported | Persistent graded X remains nonzero in 72/72 arms, but is unchanged from removable within tolerance in all72; maximum absolute difference 2.842e-14. The predicted reduction is contradicted here. Example onset100/theta1.5/combined_s0: X=-0.2547440473 in both architectures. Complete paired witnesses: prediction_evidence.csv. |
| P12 | supported | Graded combined full pause at theta1.5: removable/t100 deltaLambda=-0.2375336255; persistent/t100 deltaLambda=-0.23749016; removable/t200 deltaLambda=-0.1824907405; persistent/t200 deltaLambda=-0.1824805833. Binary OAT sign counterexamples are retained. |

## Requested headline values

Independent/fixed-share derivative thresholds theta*=1+psi/alpha: alpha=.7 gives1,1.5,2; alpha=1.5 gives1,1.233333333,1.466666667. Commonality threshold is1. Declining share has separate common and idiosyncratic margins. The full finite-departure list is `b1_prediction_deviations.csv` (0 rows). This derivative criterion is asymptotic; no terminal sign is assigned to overlapping intervals.

Creation-fixed capability with maintained selection gives **2.631623264%** catastrophe probability, alongside **61.68262109%** under global capability (theta1, a_tr=0).

Reach baseline theta=1 at T400 (a_tr=0 beside full uptake):

| Capability | Selection | a_tr | Lambda400 | S400 | Catastrophe probability |
|---|---|---|---|---|---|
| global | maintained_half | 0.0 | 0.9592666353 | 0.3831737891 | 0.6168262109 |
| global | uniform_units | 0.0 | 0.02083219566 | 0.9793832956 | 0.02061670445 |
| vintage_fixed | maintained_half | 0.0 | 0.02666870223 | 0.9736837674 | 0.02631623264 |
| vintage_fixed | uniform_units | 0.0 | 0.01463627994 | 0.9854703097 | 0.01452969026 |
| global | maintained_half | 1.0 | 0.01337044775 | 0.9867185396 | 0.01328146035 |
| global | uniform_units | 1.0 | 0.01337044775 | 0.9867185396 | 0.01328146035 |
| vintage_fixed | maintained_half | 1.0 | 0.008922293828 | 0.9911173917 | 0.008882608281 |
| vintage_fixed | uniform_units | 1.0 | 0.01204984702 | 0.9880224617 | 0.01197753834 |

Logistic terminal probabilities (all36 retained intervals); g=.01->.03 comparisons include absolute and relative differences in `b2_logistic_absolute.csv`.

| K | Law | g | P lower | P upper |
|---|---|---|---|---|
| 100 | independent | 0.01 | 0.05409351915 | 0.05409351916 |
| 100 | fixed_half | 0.01 | 0.02938173961 | 0.02938173962 |
| 100 | perfect_common | 0.01 | 0.004023819041 | 0.004023819042 |
| 100 | declining_half | 0.01 | 0.02051010694 | 0.02051010694 |
| 100 | independent | 0.02 | 0.0585791497 | 0.0585791497 |
| 100 | fixed_half | 0.02 | 0.03143883473 | 0.03143883474 |
| 100 | perfect_common | 0.02 | 0.003515554631 | 0.003515554632 |
| 100 | declining_half | 0.02 | 0.0214014824 | 0.0214014824 |
| 100 | independent | 0.03 | 0.06081977105 | 0.06081977105 |
| 100 | fixed_half | 0.03 | 0.03240016575 | 0.03240016576 |
| 100 | perfect_common | 0.03 | 0.003120065014 | 0.003120065015 |
| 100 | declining_half | 0.03 | 0.0220548451 | 0.0220548451 |
| 1000 | independent | 0.01 | 0.05674668134 | 0.05674668143 |
| 1000 | fixed_half | 0.01 | 0.03074393873 | 0.03074393877 |
| 1000 | perfect_common | 0.01 | 0.004023819041 | 0.004023819042 |
| 1000 | declining_half | 0.01 | 0.02102701128 | 0.02102701128 |
| 1000 | independent | 0.02 | 0.06768771437 | 0.06768771437 |
| 1000 | fixed_half | 0.02 | 0.03613581289 | 0.03613581289 |
| 1000 | perfect_common | 0.02 | 0.003515554631 | 0.003515554632 |
| 1000 | declining_half | 0.02 | 0.0229546153 | 0.02295461531 |
| 1000 | independent | 0.03 | 0.07974803895 | 0.07974803895 |
| 1000 | fixed_half | 0.03 | 0.042200333 | 0.042200333 |
| 1000 | perfect_common | 0.03 | 0.003120065014 | 0.003120065015 |
| 1000 | declining_half | 0.03 | 0.02542924374 | 0.02542924374 |
| 10000 | independent | 0.01 | 0.05700644206 | 0.05700644293 |
| 10000 | fixed_half | 0.01 | 0.03087740893 | 0.03087740937 |
| 10000 | perfect_common | 0.01 | 0.004023819041 | 0.004023819042 |
| 10000 | declining_half | 0.01 | 0.02106299545 | 0.02106299545 |
| 10000 | independent | 0.02 | 0.0697647274 | 0.06976472743 |
| 10000 | fixed_half | 0.02 | 0.03721006512 | 0.03721006514 |
| 10000 | perfect_common | 0.02 | 0.003515554631 | 0.003515554632 |
| 10000 | declining_half | 0.02 | 0.02318443954 | 0.02318443954 |
| 10000 | independent | 0.03 | 0.08768130076 | 0.08768130076 |
| 10000 | fixed_half | 0.03 | 0.04633774663 | 0.04633774663 |
| 10000 | perfect_common | 0.03 | 0.003120065014 | 0.003120065015 |
| 10000 | declining_half | 0.03 | 0.02617235446 | 0.02617235446 |

C1 primary onset100, alpha=.7, theta1.5, psi_tot=.7, independent pause. Both intervention versions and every endpoint are shown; relative changes are fractions.

| Variant | Arm | Endpoint | DeltaLambda | P baseline | P intervention | Delta P | Relative change |
|---|---|---|---|---|---|---|---|
| V0 | combined_s0 | T400 | -0.003478588345 | 0.06994349686 | 0.06670257951 | -0.003240917353 | -0.04633622135 |
| V0 | combined_s0 | T1000 | -0.003537001675 | 0.0701873771 | 0.06689280528 | -0.003294571823 | -0.04693966293 |
| V0 | combined_s0 | destination | -0.003098026875 | 0.06919755706 | 0.06630943465 | -0.002888122414 | -0.04173734647 |
| V0 | combined_s0 | terminal | [-0.003537014815, -0.003537014811] | [0.07018743194, 0.07018743195] | [0.06689284806, 0.06689284806] | [-0.00329458389, -0.003294583886] | [-0.04693979818, -0.04693979812] |
| V0 | capability_only_s0 | T400 | -0.002045910233 | 0.06994349686 | 0.06803873692 | -0.001904759936 | -0.02723283825 |
| V0 | capability_only_s0 | T1000 | -0.002080165671 | 0.0701873771 | 0.06825119972 | -0.001936177385 | -0.02758583473 |
| V0 | capability_only_s0 | destination | -0.001715260946 | 0.06919755706 | 0.06759961793 | -0.001597939128 | -0.02309242112 |
| V0 | capability_only_s0 | terminal | [-0.002080173378, -0.002080173374] | [0.07018743194, 0.07018743195] | [0.06825124749, 0.0682512475] | [-0.001936184452, -0.001936184449] | [-0.02758591387, -0.02758591382] |
| V1 | combined_s0 | T400 | -0.001627138871 | 0.06994349686 | 0.0684289339 | -0.001514562956 | -0.02165409258 |
| V1 | combined_s0 | T1000 | -0.001654923348 | 0.0701873771 | 0.06864733451 | -0.001540042594 | -0.02194187413 |
| V1 | combined_s0 | destination | -0.001309822991 | 0.06919755706 | 0.06797757181 | -0.001219985248 | -0.01763046703 |
| V1 | combined_s0 | terminal | [-0.0016549296, -0.001654929596] | [0.07018743194, 0.07018743195] | [0.06864738362, 0.06864738362] | [-0.001540048325, -0.001540048321] | [-0.02194193864, -0.02194193859] |
| V1 | capability_only_s0 | T400 | 1.080104876e-05 | 0.06994349686 | 0.06995354239 | 1.004553139e-05 | 0.0001436235224 |
| V1 | capability_only_s0 | T1000 | 1.080437673e-05 | 0.0701873771 | 0.0701974231 | 1.004599159e-05 | 0.0001431310302 |
| V1 | capability_only_s0 | destination | 0.0002707093297 | 0.06919755706 | 0.06944949986 | 0.0002519428023 | 0.003640920474 |
| V1 | capability_only_s0 | terminal | [1.080437472e-05, 1.080437873e-05] | [0.07018743194, 0.07018743195] | [0.07019747793, 0.07019747794] | [1.004598914e-05, 1.004599286e-05] | [0.0001431308834, 0.0001431309364] |
| V2 | combined_s0 | T400 | 0.0004372250804 | 0.06994349686 | 0.070350052 | 0.0004065551448 | 0.005812622518 |
| V2 | combined_s0 | T1000 | 0.0004446719985 | 0.0701873771 | 0.07060074683 | 0.0004133697235 | 0.005889516613 |
| V2 | combined_s0 | destination | 0.0006817726713 | 0.06919755706 | 0.06983193645 | 0.0006343793921 | 0.009167655898 |
| V2 | combined_s0 | terminal | [0.0004446736713, 0.0004446736753] | [0.07018743194, 0.07018743195] | [0.0706008032, 0.0706008032] | [0.0004133712538, 0.0004133712575] | [0.005889533814, 0.005889533867] |
| V2 | capability_only_s0 | T400 | 0.002307704741 | 0.06994349686 | 0.07208731806 | 0.002143821197 | 0.03065075801 |
| V2 | capability_only_s0 | T1000 | 0.002347114837 | 0.0701873771 | 0.07236719497 | 0.002179817861 | 0.03105712097 |
| V2 | capability_only_s0 | destination | 0.002486220755 | 0.06919755706 | 0.07150886301 | 0.002311305953 | 0.03340155421 |
| V2 | capability_only_s0 | terminal | [0.002347123699, 0.002347123703] | [0.07018743194, 0.07018743195] | [0.0723672579, 0.0723672579] | [0.002179825952, 0.002179825956] | [0.03105721198, 0.03105721204] |

C2 graded gate at theta1.5 (T400, both onsets and pause versions):

| Onset | Architecture | Arm | DeltaLambda | P baseline | P intervention | Delta P | Relative change | D_sym | X_sym |
|---|---|---|---|---|---|---|---|---|---|
| 100 | removable | combined_s0 | -0.2375336255 | 0.5362047864 | 0.4118531096 | -0.1243516768 | -0.2319107922 | 0.0172104218 | -0.2547440473 |
| 100 | removable | capability_only_s0 | -0.1788407995 | 0.5362047864 | 0.4453796064 | -0.09082518003 | -0.1693852467 | 0.09107499049 | -0.26991579 |
| 100 | persistent | combined_s0 | -0.23749016 | 0.5381757824 | 0.4143780193 | -0.1237977631 | -0.2300322072 | 0.01725388734 | -0.2547440473 |
| 100 | persistent | capability_only_s0 | -0.1786113826 | 0.5381757824 | 0.4478632672 | -0.09031251519 | -0.1678122988 | 0.09130440735 | -0.26991579 |
| 200 | removable | combined_s0 | -0.1824907405 | 0.5362047864 | 0.4433515758 | -0.09285321061 | -0.1731674408 | 0.01479682662 | -0.1972875672 |
| 200 | removable | capability_only_s0 | -0.1306956028 | 0.5362047864 | 0.4714493132 | -0.06475547321 | -0.1207663095 | 0.07825802239 | -0.2089536252 |
| 200 | persistent | combined_s0 | -0.1824805833 | 0.5381757824 | 0.4457228012 | -0.09245298126 | -0.1717895607 | 0.01480698387 | -0.1972875672 |
| 200 | persistent | capability_only_s0 | -0.1306419994 | 0.5381757824 | 0.4737237123 | -0.06445207013 | -0.1197602572 | 0.07831162584 | -0.2089536252 |

## Every unresolved comparison

54 rows; the complete bound-bearing machine-readable list is `unresolved_comparisons.csv`.

- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`

## Every endpoint-label change

1073 endpoint comparisons, including 229 strict increase/decrease reversals. Null and unresolved transitions are kept distinct. Complete list: `endpoint_sign_changes.csv`.

- `B1|alpha=0.7|theta=0|psi=0.35|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: T400 increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.35|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: T1000 increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.35|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: destination increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.35|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: T400 increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.35|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: T1000 increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.35|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.7|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: T400 increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.7|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: destination increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.7|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: T400 increase -> terminal null
- `B1|alpha=0.7|theta=0|psi=0.7|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination increase -> terminal null
- `B1|alpha=0.7|theta=0.5|psi=0.7|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: T400 increase -> terminal null
- `B1|alpha=0.7|theta=0.5|psi=0.7|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: T1000 increase -> terminal null
- `B1|alpha=0.7|theta=0.5|psi=0.7|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: destination increase -> terminal null
- `B1|alpha=0.7|theta=0.5|psi=0.7|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: T400 increase -> terminal null
- `B1|alpha=0.7|theta=0.5|psi=0.7|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: T1000 increase -> terminal null
- `B1|alpha=0.7|theta=0.5|psi=0.7|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination increase -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=independent|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=independent|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=fixed_half|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=fixed_half|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=declining_half|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=declining_half|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=declining_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=perfect_common|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=perfect_common|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0|law=perfect_common|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0.35|law=perfect_common|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0.35|law=perfect_common|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0.35|law=perfect_common|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0.7|law=perfect_common|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0.7|law=perfect_common|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=0.7|theta=1|psi=0.7|law=perfect_common|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=independent|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=independent|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=independent|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=fixed_half|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=fixed_half|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=fixed_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=declining_half|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=declining_half|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=declining_half|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=perfect_common|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=perfect_common|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0|law=perfect_common|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0.35|law=perfect_common|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0.35|law=perfect_common|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0.35|law=perfect_common|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0.7|law=perfect_common|g_low=0.01|g_high=0.02|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0.7|law=perfect_common|g_low=0.01|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `B1|alpha=1.5|theta=1|psi=0.7|law=perfect_common|g_low=0.02|g_high=0.03|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.5|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.35|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.35|theta=1.75|psi=0.35|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2|psi=0.7|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2|psi=0.7|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.7|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.7|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.7|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.7|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=declining_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=2.25|psi=0.7|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.175|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.175|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.175|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.175|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.175|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.175|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=declining_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.35|theta=1.5|psi=0.175|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.35|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.35|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.5|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.5|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=declining_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V1|exposure_family=exponential|psi_tot=0.7|theta=1.75|psi=0.35|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.5|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.35|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 decrease -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.5|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=0.75|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T400 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: T1000 null -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal unresolved
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.0|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V2|exposure_family=exponential|psi_tot=0.7|theta=1.25|psi=0.0|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=0.5|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=0.75|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=0.75|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=0.75|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.25|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.25|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.25|psi=0.7|law=perfect_common|onset=200|arm=combined_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.25|psi=0.7|law=perfect_common|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.25|psi=0.7|law=perfect_common|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.5|psi=0.7|law=independent|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.5|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.5|psi=0.7|law=declining_half|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.75|psi=0.7|law=independent|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=1.75|psi=0.7|law=fixed_half|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=2|psi=0.7|law=independent|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=2|psi=0.7|law=independent|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=2|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.5|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=2|psi=0.7|law=fixed_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=0.7|variant=V0|exposure_family=bounded|psi_tot=0.7|theta=2|psi=0.7|law=declining_half|onset=200|arm=combined_s0.75|endpoint=terminal`: destination increase -> terminal decrease
- `C1|alpha=1.5|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=1.5|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=1.5|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=100|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=1.5|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=1.5|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.5|endpoint=terminal`: destination increase -> terminal null
- `C1|alpha=1.5|variant=V0|exposure_family=exponential|psi_tot=0.7|theta=1|psi=0.7|law=perfect_common|onset=200|arm=capability_only_s0.75|endpoint=terminal`: destination increase -> terminal null

B4 retained endpoints: no strict reversals;12 null-at-fixed-time comparisons become destination benefits. Counts by law and psi are in `b4_endpoint_sign_summary.csv`, all12 transitions in `b4_endpoint_transitions.csv`.

## Reproduction and validation

All Section6 checks PASS; full values and errors are in `reproduction_checks.json`. Fourteen focused numerical/adapter and correction tests PASS. Final artifact/invariant checks are in `validation.json`. Protected input hashes are checked against the prospective lock before and after production.

## Delay horizons and limits

C1: 432 threshold records, 72 censored at5,000. C2: 528 records, 216 censored. 48 C2 records use the analytically required stock-guard horizon below2,000. The spec cannot simultaneously require those paths through2,000 and an inactive2^60 guard. These are reported as right-censored at the last safe horizon; no capped continuation or crossing extrapolation is supplied. Negative delays are retained as earlier catastrophe, not described as prevention. All actually evaluated stock paths keep the guard inactive; maxima are saved per record and in execution.json.

## Exploratory runs

None. All scientific cells belong to the committed specification. Synthetic numerical fixtures verify the implementation and are not scientific result cells.

## Reporting audit and numerical limits

The first production package is preserved in `PRODUCTION_RECORD.zip`. No parameter, trajectory, horizon or cumulative-hazard bound was changed during the first reporting finalization. The subsequent prescribed-rate compiler correction is recorded below. See `REPORTING_NOTES.md`. Probability differences use exp(-Lambda_B)-exp(-Lambda_I), evaluated with expm1 to retain changes when both displayed probabilities round to1. Relative changes divide those stable differences by baseline probability. The `hazard_direction` column distinguishes cumulative-hazard effects from numerical-zero probability labels. Overlapping bounds retain unresolved probability labels. P2 is scoped to B1 rather than counting C1 reversals; P10 tests its stated DeltaLambda prediction; P11 uses the retained tolerances instead of comparing rounding noise.

Maximum evaluated stock across both arms, including delay paths: **1137918367311135744**, below2^60=1152921504606846976. The guard never activates. There are24 C2 threshold records censored specifically by the stock-guard horizon;72 C1 records and192 other C2 records are censored by their specified horizon. Of observed C1 delays,360 are positive; C2 has276 positive and36 zero delays. No observed delay is negative.

During long theta0 stock diagnostics, the unchanged source aggregator emits an inf-minus-inf warning after marginal danger saturates. Its unused native step-difference array is not used for SC-A6 results: the adapter rebuilds step hazards from conditional danger and earned encounter counts, retaining analytic infinite cumulative hazard. Final saved outputs contain no NaN.

## Prespecified-rate compiler correction

The initial V1/V2 rate construction introduced a sub-ulp mismatch at mathematical equality. `c1_corrected.py` compiles the specified decimal rates exactly before binary64 evaluation. All C1 cells were recomputed under the same grid, with no parameter tuning or exploratory cases. The first numerical and first reporting packages remain preserved in `PRODUCTION_RECORD.zip` and `PRE_CORRECTION_RECORD.zip`. See `NUMERICAL_CORRECTION.md`, `correction_lock.json` and `correction.json`. Corrected C1 has20160 endpoint records and432 delay threshold records (72 censored). V0/V1/V2 baseline exposure counts and hazards agree exactly through5,000 steps; the independent equality cases at psi_tot=.35/theta0 and psi_tot=.7/theta.5 are classified as divergent under all three variants. All retained reproduction and final saved-table checks pass.

Closing qualification and independent phase/manifest checks are recorded in `QUALIFICATION.md` and `closing_checks.json`. All679 protected inputs remain unchanged.
