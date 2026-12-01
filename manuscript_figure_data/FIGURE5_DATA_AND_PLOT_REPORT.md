# Figure 5 presentation refinement — 7 October 2026

The PI-requested revision is complete. **Panel B contains all six retained observations as unconnected markers, with no data-series segments or g=.06 reference.** Its independent terminal markers are individually labelled “Finite cumulative hazard” and “Divergent cumulative hazard”. Destination and common-only probabilities have separate numerical annotations in each growth group. The full0–100% probability axis is retained. Short annotation leaders identify individual observations and are distinct from data series.

Panels A and C retain their scientific points, scales, colors, shapes and guide-line patterns. A's heading is “Dependence changes whether faster growth raises risk”. Subtitles now explicitly say cumulative hazard is finite in all12 exponential cases and all36 logistic cases. The full axis wording fits in three lines: “Change in terminal catastrophe probability” and “from own g = 0.01 baseline (pp)”. The parameter footer and guide explanation were moved into the existing caption, which prominently grants θ=1.5. C's shared facet scales remain, with their redundant artwork wording removed. The figure remains **178×224mm**, with editable SVG,600dpi PNG and single-page PDF.

## Files and reproduction

[Editable SVG](figure5_capability_safety_exposure.svg), [publication PNG](figure5_capability_safety_exposure.png), [PDF](figure5_capability_safety_exposure.pdf), [SVG preview](figure5_visual_qa_preview.png), [caption](FIGURE5_CAPTION.md), [unchanged plotted CSV](figure5_capability_safety_exposure.csv), [modular plot script](figure5_capability_safety_exposure.py), [targeted verifier](validate_figure5.py).

```sh
MPLCONFIGDIR=/private/tmp/figure5_mpl /opt/miniconda3/envs/vsa-tree-actions/bin/python -B manuscript_figure_data/figure5_capability_safety_exposure.py
MPLCONFIGDIR=/private/tmp/figure5_mpl /opt/miniconda3/envs/vsa-tree-actions/bin/python -B manuscript_figure_data/validate_figure5.py
/Applications/Inkscape.app/Contents/MacOS/inkscape manuscript_figure_data/figure5_capability_safety_exposure.svg --export-type=png --export-filename=manuscript_figure_data/figure5_visual_qa_preview.png --export-width=1400
```

No extractor or production runner was invoked for this revision. Matplotlib renders only the retained plotted CSV. Inkscape's macOS application runtime uses the already-established sandbox escalation for local SVG rendering. No network lookup or software installation.

## Scientific binding and interpretation

The plotted CSV is **byte-for-byte identical** to the prior version, so all54 points, bounds, representatives, identifiers and source hashes remain intact: A12, B6, C36. Source terminal rows retain prefix_T1000; upstream SC-A2/SC-A4 tables and the SC-A5 independent terminal audit remain unchanged. Destination rows retain150/75 completed steps through log(C*/C0)=6. Original Lambda/survival strings, probability bounds, conservative baseline propagation and source/audit selectors remain in the CSV. Probabilities are model quantities, not empirical forecasts.

Terminal catastrophe probability is defined over the indefinitely continued trajectory. In B, independent terminal probability is13.39623694281526% versus analytically100%; destination probability is8.972066451519885% versus9.502382775009813%. Common-only terminal probabilities are.28035661267810% and.19892919381726%, both convergent. Finite S1000 at g=.08 remains positive, approximately6.11e−69. Nothing in B graphically interpolates these observations.

The independent margin is.021−.35g. At g=.06 it is zero; the retained pure-exponential/ceiling comparability makes the independent account nonsummable at equality. Thus cumulative hazard diverges at the boundary itself, as stated in `sc_a2/THEORY.md:Mechanisms, notation and phase` and `sc_a5/REVIEW_REPORT.md:Phase crossing and finite survival`. This is an analytic qualification of the existing theorem, not an intermediate trajectory or probability calculation. No arbitrary-sequence equality theorem or empirical threshold follows.

A and C still show increased terminal risk under the three partly idiosyncratic laws and a small genuine decrease under common-only. A's independent g=.01→.03 difference is3.4745527170pp; common-only is−.0903754027pp. C's independent changes at K100/1000/10000 are.6726251898/2.3001357563/3.0674858271pp. The result is restricted to those tested capacities and the prescribed logistic family. Common-only's decrease has its actual scale and labels, with no magnification or broken axis. Table Y's relative T400 hazard gradient remains a different quantity and was not edited.

The revised caption specifies guide segments **only for A and C**, distinguishes terminal from destination probability and numerical bounds from statistical confidence intervals, and states that midpoint plotting representatives are not exact retained estimates. Numerical padding does not make these interval-arithmetic certificates. Caption has no em dashes. Common-only is not a general protective effect of common vulnerabilities.

## Verification and visual QA

**1,348 targeted checks passed** ([receipt](figure5_validation.json)). Checks retain original-source/hash/index joins, decimal precision, probability/interval containment, A12/B6/C36, sign orderings, endpoint definitions, analytic phases, common-destination150/75 indices, full B scale, shared C scales,54 artist observations and19 series groups,600dpi PNG density and single-page PDF. New checks assert that every B data/cap artist has no line style, that no g=.06 reference artist or annotation exists, that the SVG has no boundary-reference group, and that the complete CSV hash matches the starting version. Annotation leaders are separate patches, not growth-rate series.

The SVG was independently rasterized with Inkscape and inspected. The publication PNG was opened and inspected both at full-width preview and at700px width corresponding to approximately178mm at100dpi, so readability was checked beyond the enlarged preview. The longer heading, three-line probability axes, legends, small annotations, facet labels, minus signs and leader alignment are readable. Parameters and Greek θ are now in the caption. All text stays inside the canvas; automated text boxes have **zero overlaps**. Markers retain grayscale distinctions. SVG has **70 editable text elements,378 groups and828 total elements**, with no embedded chart raster. The PNG is4204×5291 pixels at approximately600dpi. Bound whiskers retain their actual widths, maximum approximately.0000361 pixel at600dpi; none was widened for visibility.

Final SVG/PNG/PDF rendering took2.354637833s; targeted verification took1.503894583s. Caffeinate ran during the revision and is stopped at completion. No broad repository suite or scientific qualification pipeline was rerun. **New scientific trajectories:0; new intermediate growth-rate evaluations:0; model/config changes:0.**

## Provenance and closure

Starting HEAD **e233331890942a631c1b8010456b7863635bc59b** on `figure5-retained-presentation`; starting working-tree state and prior hashes are in [refinement input inventory](figure5_refinement_source_inventory.json). Prior package hashes were verified before editing. The previous figure/script/caption/report remain in Git at annotated tag `figure5-presentation-closure-2026-10-07`. The old `figure5_ARTIFACT_SHA256.json` is preserved as that historical version's manifest; it does not certify revised exports.

The current revision is hashed by [refinement manifest](figure5_refinement_ARTIFACT_SHA256.json), including the updated operational handoff. **260 immutable file hashes**, including the full CSV and earlier figures/science/canonical documents, are checked again at closure. Unrelated working-tree changes remain intact. Only authorized presentation files and handoff metadata were revised.

Final revision HEAD is recorded by annotated local tag `figure5-refinement-closure-2026-10-07`; resolve with `git rev-parse 'figure5-refinement-closure-2026-10-07^{commit}'`. Its annotation records the exact commit and manifest SHA256. Manifest excludes itself. No merge, push, publication, manuscript/table edit, Figures1–4 alteration or Figure6 work.
