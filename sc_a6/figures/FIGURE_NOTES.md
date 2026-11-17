# SC-A6 figure notes - revised 18 November 2026

Scope: plotting and tabulation only. No trajectory, parameter or tail bound was recomputed. All existing result files and other pre-existing files are checked against source_manifest.json.

## Style and exact palette

The encounter-law styles are imported from manuscript_figure_data/figure5_capability_safety_exposure_v2.py; their equality with the original Figure 5 style dictionary is asserted. Allocation colours and the 178 mm width are imported from plot_figure6_restraint_channels.py. The current Figure 6 rcParams are read directly from its function AST. No model code or source extraction function is executed.

Arial with DejaVu Sans fallback; font size8 pt, axis labels8 pt, tick labels7.5 pt; panel letters10 pt bold at the retained offset(-0.045,1.125). Encounter lines1.25 pt, zero lines0.8--0.9 pt, grid lines0.6 pt, net markers4 pt. Figure5 heatmap labels use6 pt; S3 retains the6.5 pt annotation size. Both use 5.5 pt two-line both-divergent labels to fit ten categorical columns. Dense ten-value allocation tick labels are rotated90 degrees.

The18 November Figure5 refinement widens panels A and B from0.38 to0.405 of the figure width (6.6%) and increases their height from0.22 to0.235 (6.8%). The leading zeros, figure size, panel C, colour scale and plotted values are retained. The first render was accepted after visual inspection and overlap/clipping checks; no further layout attempts were needed.

Every explicit colour is listed below; no new categorical colour is introduced.

| Use | Hex |
|---|---|
| ink | #17212B |
| muted_and_hatch | #52606D |
| grid_and_hatched_fill | #D7E0E7 |
| neutral_and_background | #FFFFFF |
| independent | #A64B3E |
| fixed_half | #B48732 |
| declining_half | #56699B |
| perfect_common | #3B6F73 |
| danger_allocation | #A64B3E |
| exposure_allocation | #B48732 |

Regime fills are linear RGB interpolation of the existing teal, existing white background and existing red. Intermediate shades are derived colours, not additional palette entries. Null/unresolved and both-divergent cells have a grey fill and grey diagonal hatching; no numeric zero is passed to the colour map for these cells. Null and unresolved are labelled "null" as requested; their distinct retained statuses are preserved in the CSV.

| Encounter law | Marker | Line style |
|---|---|---|
| Independent | o | - |
| Fixed half-idiosyncratic | s | -- |
| Declining idiosyncratic | ^ | : |
| Perfect commonality | D | -. |

## Axis transforms, limits and data fields

Every *_data.csv contains axis_transform and axis_linthresh columns. Regime rows additionally contain colour_transform, colour_linthresh_pp, colour_vmin_pp and colour_vmax_pp. Axis limits for allocation panels are included on each plotted channel record. Figure6 also records its explicit tick list in axis_yticks. The symlog base is10 and linscale is1 throughout.

| Figure | Axes / colour transform | Linear threshold | Limits |
|---|---|---|---|
| 5 A-B | Evenly spaced categorical theta and psi; symlog colour | 0.05 percentage points | Colour [-100, 100] pp |
| 5 C | Linear growth and linear change in probability | None | g:0.0085--0.0315; y:-0.43--3.8 pp |
| 6 | Categorical theta; symlog absolute DeltaLambda | 0.0001 | Shared within pause row; per-panel limits in CSV |
| S1 | Categorical theta; symlog absolute DeltaLambda | 0.0001 | Shared across architectures within pause row |
| S2 | Categorical theta; symlog absolute DeltaLambda | 0.0001 | Shared across architectures and both onsets for the same pause arm |
| S3 | Categorical theta and psi; same symlog colour as5 | 0.05 percentage points | Same colour limits as5 A-B |
| S4 | Linear growth; log10 absolute catastrophe probability | None | g:0.037--0.083; y:0.1--100 absolute probability points |

Full width is178 mm for all figures. Heights: Figure5=178 mm, Figure6=178 mm, S1=160 mm, S2=260 mm, S3=250 mm, S4=105 mm. Each PDF is vector, with no embedded raster image; colour-bar meshes are explicitly kept vector. Every PNG is300 dpi. Each figure also has a native SVG with editable text, vector marks and no embedded raster image.

Safety axes use "Safety elasticity, theta" and exposure axes use "Exposure coupling, psi", with Greek symbols rendered in the artwork. Leading zeros are retained in all signed decimal cell annotations, for example +0.38 and -0.065.

Figures5 and S3 share a fixed colour domain of -100 to +100 percentage points, with mirrored ticks at +/-0.05, +/-1, +/-10 and +/-100, plus zero. Values between10 and100 retain distinct colours; no observed value is clipped. Figure6 shows both signs of0.0001 and0.001, zero, and negative decades0.01,0.1,1,10 and100.

Figure5C keeps the four capacity facets, their titles, growth ticks, law colours, markers, line styles and two-column legend of retained Figure5A. Bounds are much narrower than the markers, so no error bars are drawn. The largest interval width is recorded in validation.json.

## Thresholds, hatching and phase annotations

Solid ticks show theta* for alpha0.7; dashed ticks show alpha1.5. Their exact theta values are mapped by piecewise linear interpolation between the categorical theta centres, never rounded to a grid column. Independent and fixed-half use1+psi/alpha, commonality uses1. For declining share these are the idiosyncratic-account thresholds; the separate common-account threshold theta1 is dotted in S3. No unique declining-law total-effect threshold is asserted.

In Figure6 a small * above a theta column means "terminal: delay only": the matched baseline and pause both diverge, despite finite T1000 values. The light vertical rule is the post-window threshold: capability-only at2,1.5,1 under V0,V1,V2; combined at2.4,1.9,1.4. These rules are predictions for post-window hazards, not boundaries for the net finite effect.

## Standalone S4

S4 is regenerated to match the full-width standalone style. All eight numeric values are copied unchanged from the retained Figure5 v2 phase-value CSV and independently bound to SC-A2 sources. The original log limits/ticks, terminal filled marks, destination hollow marks, endpoint line styles and divergence annotation are retained. The two-law colour legend is supplied for standalone use. Its probability axis uses absolute percent (0--100), never relative percent of a baseline.

## Companion tables and censoring

Figure_6_terminal.csv includes160 cells: V0/V1/V2 exponential and bounded V0(K1000), both onsets100/200, both pause versions and all ten theta values, at the saved terminal and T400 endpoints. Figure_S2_probability.csv contains48 graded-gate probability comparisons. Table_5_data.csv contains all eight requested reach combinations.

Table_S_C2_data.csv contains192 rows. The saved base is deliberately repeated under each factor at its base level so every OAT factor has a complete level series; no observations are averaged. Table_S_delay_data.csv pivots both survival thresholds into480 full-setting rows. All source-law, onset, architecture, exposure-family and stock-setting distinctions are retained. Blank delays remain censored/undefined, not zero. Censor reasons and the evaluated horizon are kept per threshold.

Table_S_endpoint_data.csv groups the229 retained strict C1 endpoint comparisons by variant, onset, arm and transition type. Table_S_endpoint_cases.csv lists every contributing comparison. Counts are of endpoint comparisons, not deduplicated trajectories.

**B1 growth-rate comparisons contain no strict endpoint reversals.**

Captions have intentionally been left to the author. All derived quantities and transformations are enumerated in DERIVED_QUANTITIES.md.
