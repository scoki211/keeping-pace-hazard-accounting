# Figure 5: version 2 presentation revision

Only saved SC-A2 terminal bounds/endpoints and SC-A4 logistic bounds were used. No trajectories were generated, extended or rerun. All 273 protected files, including earlier Figure 5 files and frozen scientific inputs, were verified byte-identical.

## Pre-plot verification

No mismatches were found. Exponential terminal probability at g=0.01 / 0.03: independence 5.705367934430% / 9.179920651450%; perfect commonality 0.402381904144% / 0.312006501445%. Perfect-commonality survival bounds are exactly identical across K=100, 1,000, 10,000 and exponential at all three plotted growth rates.

Phase terminal probabilities: independence 13.396236942815% / 100%; perfect commonality 0.280356612678% / 0.198929193817%. Independent destination probabilities: 8.972066451520% / 9.502382775010%. All agree with the requested rounded values. Perfect-commonality destination probabilities: 0.278887525421% / 0.193891468635%.

## Data transformation

Relative change is 100 * (P(g) / P(0.01) - 1), with a separate baseline for each law and capacity. Terminal probability is 1 minus saved survival. The midpoint of each saved bound is used for marker placement; conservative ratio bounds are retained in the CSV and drawn at their actual widths. Baseline changes are exactly zero by definition. Destination values are 1 minus saved endpoint survival. No probabilities are newly estimated.

All 48 plotted relative-change values and source selectors are supplied in figure5_v2_relative_changes.csv; all eight phase values are in figure5_v2_phase_values.csv. Lines join the two retained phase observations and do not represent additional evaluated growth rates.

| Capacity | Encounter law | Change at g=0.02 (%) | Change at g=0.03 (%) |
|---|---|---:|---:|
| 100 | independent | 8.292362 | 12.434488 |
| 100 | fixed_half | 7.001271 | 10.273136 |
| 100 | declining_half | 4.346030 | 7.531595 |
| 100 | perfect_common | -12.631393 | -22.460106 |
| 1000 | independent | 19.280481 | 40.533397 |
| 1000 | fixed_half | 17.538007 | 37.263912 |
| 1000 | declining_half | 9.167275 | 20.936083 |
| 1000 | perfect_common | -12.631393 | -22.460106 |
| 10000 | independent | 22.380426 | 53.809459 |
| 10000 | fixed_half | 20.509026 | 50.070061 |
| 10000 | declining_half | 10.071901 | 24.257514 |
| 10000 | perfect_common | -12.631393 | -22.460106 |
| unbounded | independent | 23.019992 | 60.899713 |
| unbounded | fixed_half | 21.122334 | 56.924918 |
| unbounded | declining_half | 10.210703 | 24.923131 |
| unbounded | perfect_common | -12.631393 | -22.460106 |

## Rendering and validation

The two-row artwork uses four shared-y capacity facets above a logarithmic 0.1%-100% phase panel. Terminal series use solid lines and filled markers; destination series use dashed lines and larger hollow markers. Smaller terminal markers are rendered over the hollow markers so both retained values remain visible when nearly coincident. The figure has no overarching title or caption prose.

SVG text remains editable (47 text objects, 776 total XML elements). The PNG is 4204 x 4204 pixels at 600 dpi, with a 178 x 178 mm nominal canvas. Text overlap and clipping checks pass. The exported SVG was independently rendered and visually inspected in Inkscape. The script is ASCII-only; its comments use passive voice.

Reproduce from the repository root:

```sh
MPLCONFIGDIR=/private/tmp/figure5_mpl /opt/miniconda3/envs/vsa-tree-actions/bin/python -B manuscript_figure_data/figure5_capability_safety_exposure_v2.py
```

The saved verification JSON is used to recheck the protected-file hashes. Earlier figures, handoffs, configs and frozen outputs were preserved.
