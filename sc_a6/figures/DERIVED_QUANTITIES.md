# Derived quantities - SC-A6 figures and tables

All derivations below are arithmetic or display transformations of saved values.
No trajectory, model parameter, phase classification or tail bound is estimated.
Undefined saved values are not filled or extrapolated.

| Location | Derived quantity | Definition |
|---|---|---|
| Figures5 A-B, S3 | Signed probability change in points | 100 times the saved delta_probability lower/upper fields; representative=(lower+upper)/2 |
| Figures5 A-B, S3 | Two-significant-figure annotation | Signed two-significant-figure format of the representative with trailing significant zeros and leading decimal zeros retained; redundant exponent characters are omitted for fit; data precision is retained in the CSV |
| Figures5 A-B, S3 | Hatched display category | Saved sign null/unresolved or both saved phases divergent; plotted_value is blank, not numeric zero |
| Figures5 A-B, S3 | Colour normalization | Base10 symlog, linthresh0.05 pp, linscale1; common fixed symmetric endpoints +/-100 pp; mirrored ticks at +/-0.05, +/-1, +/-10 and +/-100, plus zero; all saved cell values are within the domain |
| Figures5 A-B, S3 | Colour interpolation | Linear RGB interpolation between imported manuscript teal, existing white background and imported manuscript red |
| Figures5 A-B, S3 | Reference theta | Independent/fixed-half/idiosyncratic account:1+psi/alpha for alpha0.7 and1.5; common account:1 |
| Figures5 A-B, S3 | Tick x-coordinate | Piecewise linear interpolation of exact reference theta between categorical grid-value centres0--9 |
| Figure5 C, logistic | Probability change in points | 100 times the saved B2 delta_probability bounds; representative=(lower+upper)/2 |
| Figure5 C, exponential | Difference interval in points | 100*[S_B_lower-S_I_upper, S_B_upper-S_I_lower], using the two existing SC-A2 terminal survival intervals and each law's own g0.01 reference |
| Figure5 C, g0.01 | Same-arm comparison | The identical-path reference is exactly zero; its retained marginal intervals are not treated as independent uncertainties |
| Figure5 C | Line representative | Arithmetic midpoint of the converted saved difference interval; no error bars are drawn |
| Figure6 | Allocation channels and net | Saved finite T1000 D_sym, X_sym and delta_Lambda point fields are copied without division, snapping or repair; their sum is checked |
| Figure6 | Delay-only annotation | Both saved phase labels are divergent; no phase is inferred from finite risk |
| Figure6 | Capability-only reference | theta=1+psi_cap/alpha; psi_cap0.7,0.35,0 for V0,V1,V2 |
| Figure6 | Combined reference | Capability-only reference plus E_Q/(g0*D_eq)=0.16/(0.02*20)=0.4; final theta2.4,1.9,1.4 |
| Figure6 | Reference x-coordinate | Piecewise linear interpolation between the ten categorical theta centres |
| Figures6, S1, S2 | Hazard-axis range | lower=min(1.8*minimum_channel,-2*linthresh); upper=max(1.8*maximum_channel,2*linthresh), pooled over the panels sharing an axis |
| Figures6, S1, S2 | Hazard-axis transform | Base10 symlog, linthresh0.0001 absolute DeltaLambda, linscale1; untransformed mark values are saved |
| Figure6 | Hazard tick selection | Mirrored small ticks at +/-0.0001 and +/-0.001, zero, then negative decades0.01,0.1,1,10 and100; explicit lists are recorded in axis_yticks and affect labels only |
| FiguresS1, S2 | Sparse tick selection | Evenly spaced powers of100 in each signed logarithmic branch plus zero; this affects axis labels only |
| FiguresS1, S2 | Allocation channels and net | Saved SC-A3 or C2 graded D_sym, X_sym and delta_Lambda are copied without normalization |
| Figure6 terminal companion | Absolute probability and change in points | 100 times the saved terminal/T400 probability and difference bounds; saved delta_Lambda fields are also copied |
| S2 probability companion | Absolute probability and change in points | 100 times the saved baseline, pause and difference probability fields |
| S4 | Absolute probability in points | Existing retained Figure5 v2 phase values are copied; verification uses100*(1-S) on retained SC-A2 rows |
| S4 | Axis transform | Retained log10 probability axis0.1--100; no transformed data values or new model values are saved |
| Table5 | Absolute probability in points | 100 times the saved B3 catastrophe probability; Lambda400 and S400 are copied exactly |
| TableS-C2 | Probability change in points | 100 times saved delta_probability; net, X_sym, extra closures and baseline/intervention onset backlog are copied |
| TableS-C2 | Complete OAT level tables | The saved base is repeated once at the base level of each of four factors; no cell is averaged or refit |
| TableS-delay | Paired-threshold pivot | Existing S<0.5 and S<0.1 rows are paired by their complete scientific setting; saved delays, crossing bounds, censor flags, reasons and horizons are copied |
| TableS-endpoint | Transition label | Saved other_endpoint + other_sign + ' -> terminal ' + terminal_sign |
| TableS-endpoint | Counts | Counts of the229 saved C1 strict-reversal records by variant/onset/arm/transition; no trajectory deduplication is applied |
| B1 endpoint confirmation | Zero strict reversals | Count of strict_reversal=True with family=B1 in the saved endpoint-change inventory |

The conditional probability differences are evaluated from their saved stable
fields wherever supplied. No relative percentage, division by a baseline hazard,
percentage-of-baseline allocation or relative-risk curve is used in any plot.
All zero/interval masking decisions use retained labels, not a new tolerance.
