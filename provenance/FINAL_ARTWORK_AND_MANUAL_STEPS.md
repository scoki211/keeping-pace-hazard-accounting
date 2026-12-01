# Final artwork and manual production record

The authoritative visual references are pages 9,13,14,16,19 and21 of `sc_a5/Manuscript_draft/main.pdf`. All six pages and independently rendered SVG previews were inspected locally. Pixel identity across Matplotlib/Inkscape/font versions is not asserted. Data agreement is recorded separately.

## Figure 1: passed

Conceptual architecture and update order reviewed against current manuscript,Table1 and frozen stock update order;no numerical series. Author v4 matches current PDF p9;all eight Unicode subscript groups exported as standard SVG spans and visually inspected.

Retained final asset: `manuscript_figure_data/figure1_causal_architecture_v4.svg`. Edit the retained final SVG for future diagram changes;old Python generator is an earlier prototype. Evidence: `figure1_final/FONT_ADAPTATION.json`.

## Figure 2: partially validated

F2 retained input bytes bind to exact M2 full native regeneration;curves,case labels,attenuation regimes and axis annotations reviewed. Native output matches curves and labels;PDF p13 Panel A is vertically top-aligned whereas generator Panel A is centered.

Retained final asset: `figure2_exposure_attenuation.svg;current PDF p13`. Reproduce PDF Panel A vertical placement in a separate final editable SVG;available root SVG does not encode this final alignment. Evidence: `figure2_command.log`.

## Figure 3: passed

M3 full D2/SC-A1/2 validation reused;1200 exposure-strip rows exact;native preplot checks confirm all retained series and panel dimensions unchanged. Current PDF p14 reviewed;72 editable SVG text objects,600dpi,4320x3540,no out-of-canvas text or mismatches.

Retained final asset: `manuscript_figure_data/figure3_phase_path_survival_v2.svg`. No additional manual operation needed for tested native v2 route;preserve original retained SVG. Evidence: `figure3_command.log`.

## Figure 4: passed

H2 input paths bind to exact M2 full native regeneration;all six curve forms,log axes,ceiling steps,declining-share rates and endpoint labels 170/85.3/0.233 reviewed. Current PDF p16 and supplied Inkscape SVG/PNG match panel content;native style differs from final edited artwork.

Retained final asset: `manuscript_figure_data/final_artwork/figure4_dependence.svg and .png`. Final Inkscape layout retained separately;do not overwrite it with native regenerated artwork. Evidence: `AUTHOR_ADDED_FIGURE4.json;AUTHOR_FINAL_ARTWORK.json`.

## Figure 5: partially validated

All48 relative rows and8 phase rows byte-exact;M3/M4 inputs,denominators,bounds and phase identities validated;full native main reached original post-render guard after geometry/shared axes/log-scale/DPI/editable-text assertions. Current PDF p19 has legend between rows and larger annotations,matching retained Inkscape v3 PNG rather than native v2 top legend.

Retained final asset: `manuscript_figure_data/figure5_capability_safety_exposure_v3.png`. Editable v3 layout/generator not recovered;preserve final PNG and reproduce manual legend/label changes only in a separate copy. Evidence: `figure5/NATIVE_ROUTE.json;figure5_command.log;PNG_RECOVERY.json;historical_PNG_reconstruction/attempts.json`.

## Figure 6: passed

24 cells/72 channel values exact with M3 validated decomposition;all native source binding,geometry and image checks retained. Current PDF p21 reviewed;no overlapping or out-of-canvas text;preview path redirected only.

Retained final asset: `manuscript_figure_data/figure6_restraint_channels.svg`. No additional manual operation needed for tested native route. Evidence: `figure6/NATIVE_ROUTE.json;figure6_command.log`.

The supplied Figure1 v4 SHA-256 is `76e036fa31544c5f8ac08cfdd5fb4f6192eaf25f7019e1bf0cb128b9cbad173a`. Its exact bytes survive in the package and `figure1_final/Figure_1_author_original.svg`. `Figure_1.svg` changes only subscript representation; `Figure_1_native.svg` preserves the prototype output. The supplied Figure4SVG SHA is `1d124ae0b04690d8bda7cb24e3c795c24f21d7544150938a56f75a630d090982`. The recovered historical SVG has a different exact protected SHA (`140f13645e25dd72e8dcc45bcab8ff399420669f92800ab429a6f78b13fcb380`). Both versions are retained without conflating their provenance.

Manuscript compilation is separate: the TeX still lacks its expected `figures/Figure_*.png` assets and `references.bib` in the manuscript directory. Neither the manuscript nor submitted artwork has been overwritten. No compilation pass is claimed.

## Milestone6 author addition

The supplied `final_artwork/figure5_capability_safety_exposure_final.svg` has been visually compared with current PDF page19 and contains the between-row legend and final annotations. It is preserved unchanged. The standalone Figure5 command copies that SVG and the retained v3 PNG as final artwork,while keeping native generated SVG/PNG separately. This resolves the missing editable Figure5 final-artwork limitation;it does not recover the historical protected Figure4PNG.
