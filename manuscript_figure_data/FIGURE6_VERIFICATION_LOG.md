# Figure 6 verification log

Verification was performed before plotting.

Only the three saved source CSVs below were read. No trajectories were run,
extended or modified. Saved allocations and net effects were not recomputed;
the only plotted transformation is 100 * saved_value / own baseline Lambda400.

## Requested values

Theta0 removable combined full pause:
- Baseline Lambda400: 0.2203847796068032
- Net Delta Lambda: -0.0687866832844575
- Symmetric danger: -0.0662614825028858
- Symmetric exposure: -0.0025252007815716924
- Net as percent of baseline: -31.212084340%

| Theta1.5 cell | Net (% of baseline) | Requested rounded value |
|---|---:|---:|
| removable, combined_s0.0 | -3.445185846% | -3.45% |
| persistent, combined_s0.0 | +0.615056250% | +0.62% |
| removable, capability_only_s0.0 | -0.982883931% | -0.98% |
| persistent, capability_only_s0.0 | +3.246348116% | +3.25% |

## All-cell and source checks

- 24 full-pause cells and 72 plotted channel values were selected.
- All 12 persistent exposure allocations are exactly zero; zero-height bars are retained.
- All D_sym + X_sym sums agree with saved net within absolute tolerance 1e-12.
- Maximum absolute sum residual: 1.3877787807814457e-17.
- Saved intervention minus baseline agrees with saved net within the same tolerance.
- 72 native-value bindings to SC-A3 contrasts.csv were checked.
- SC-A5 theta0 values were used for both removable full-pause cells after binding to SC-A3.
- SC-A5 theta0_decomposition.csv contains no persistent rows; persistent theta0 uses SC-A3.
- Each cell is divided by its own theta/architecture baseline. The same baseline is used
  for the danger bar, exposure bar and net marker within that cell.
- Tiny signed floating-point values were retained; no zero snapping or allocation repair was applied.

## Mismatches

None. All requested checks passed.

## Input SHA256

- `sc_a3/outputs/decomposition.csv`: `51986399d77dc4ad799f795984eb847786a40e6fabaee3eaf12d810c509d62bd`
- `sc_a3/outputs/contrasts.csv`: `d31776e4acf4c23733283169c41d030d31f57cafbbf5f657ea8385174df3a08c`
- `sc_a5/outputs/theta0_decomposition.csv`: `582a00fc0d42028be05c7dc3687e66f5a013b659892d5cd0afb928a2ae38062c`

## Render checks

- 178 x 160 mm; editable-text SVG; PNG at 600 dpi.
- 63 SVG text objects; 511 total XML elements.
- Shared y-axis limits within each row; six net markers and twelve signed bars per panel.
- No text overlap or out-of-canvas text was detected.
- Okabe-Ito blue/orange palette; filled dark net markers; no model imports.
- All three source CSV SHA256 hashes are unchanged.
- Panels are lettered A-D; Greek theta is rendered from an ASCII Unicode escape.
- Signed net percentages at theta 1.5, 2 and 2.5 are labelled to two decimal places.
- Encounter danger is used in the legend; original linear scales are retained.
