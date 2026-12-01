# Figure 3 version 2: presentation revision

Date: 2026-10-08. Pre-plot verification: PASS, no mismatches.

Only existing saved CSVs were read. No trajectories were generated, extended,
materialized or rerun. The current Figure 3 and frozen outputs were preserved.

## Saved-data verification

Profile order is pause, half-speed, three-quarter-speed.

- All profiles have exactly these eight shared closed steps: 38, 40, 43, 46,
  49, 52, 56, 62.
- The full pause additionally closes exposure at every step from 107 through
  119 inclusive (13 steps). Its total closed-step count is 21.
- Both slowdown profiles have no additional closed steps; each has 8 in total.
- These complete sets agree exactly between figure3_matched_profiles.csv and
  theta=0 combined-profile rows in SC-A2 retained_paths.csv. SC-A2 decomposition
  rows independently agree on the 13 additional pause closures and zero
  additional slowdown closures. All 400 saved survival values per profile agree
  with their retained SC-A2 counterparts within 1e-12.

| Profile | Saved S400 | Requested rounded value |
|---|---:|---:|
| Pause | 0.85933358067422461 | 0.859334 |
| Half-speed | 0.85686472271138747 | 0.856865 |
| Three-quarter-speed | 0.85549461317266495 | 0.855495 |

The SC-A5 theta0_decomposition.csv row for architecture=removable, theta=0,
arm=combined_s0.0, endpoint=T400 has status VERIFIED. Its symmetric allocation
agrees with the SC-A2 decomposition row:

| Allocation | Saved value | Requested rounded value |
|---|---:|---:|
| Danger | -0.0662614825028858 | -0.0662615 |
| Exposure | -0.0025252007815716924 | -0.0025252 |
| Net change in cumulative log-hazard | -0.0687866832844575 | -0.0687867 |

Danger plus exposure agrees with net within 1e-12. These are cumulative
log-hazard allocations, not survival changes or percentage points. They are
reported here and do not add interpretive text to the figure.

## Presentation and validation

A three-row strip was added directly beneath Panel C, aligned to its step
axis. Each retained step occupies its actual unit-width cell, bounded by
step +/- 0.5. Open exposure is light grey; shared early closures are a darker
neutral grey; the additional full-pause closures are rust. Adjacent closed
steps are consolidated into a single vector interval, with no raster strip or
per-step rectangles. All 1,200 saved gate observations are also supplied in
figure3_v2_exposure_strip.csv.

Panels A/B retain their original arrays, styles, labels, ranges, widths,
heights, horizontal positions and distances from the upper canvas edge.
Their comparison was checked against the unchanged original plotting script.
The only change within A/B is the Panel A title padding, reduced from 13 to
10 points. The original title was confirmed to exceed the 475 px canvas by
1.178684 px; all text is now within the canvas. Panel C's complete 400-step
curves and six-step inset were preserved. The canvas was extended beneath
the existing panels, from 7.2 x 4.75 inches to 7.2 x 5.9 inches.

The SVG contains 72 editable text objects and 659 total XML elements. The
PNG is 4320 x 3540 pixels at 600 dpi. Both the publication PNG preview and an
independent Inkscape rendering of the SVG were visually inspected. Strip
labels and legend remain within the canvas. The new script is ASCII-only;
comments use passive voice.

Source and original-output hashes are recorded in figure3_v2_validation.json.
All 83 protected files were verified unchanged. No existing source, config,
output, report or other figure was edited. Broad scientific tests were not run.

## Reproduction

From the repository root:

```sh
MPLCONFIGDIR=/private/tmp/figure3_mpl /opt/miniconda3/envs/vsa-tree-actions/bin/python -B manuscript_figure_data/plot_figure3_phase_path_survival_v2.py
```

Verification is performed and its JSON is written before rendering. A mismatch
stops rendering and is reported without modifying the saved data. Both versioned
SVG and PNG exports are produced by this command.
