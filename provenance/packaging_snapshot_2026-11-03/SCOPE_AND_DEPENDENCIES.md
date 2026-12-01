# Submission scope and dependency closure

The actual source project is `Xrisk`, not a separate assumed `ExRisk` directory. Submission authority is `sc_a5/Manuscript_draft/main.tex` and `supplement.tex` (with their author PDFs), not the older root `main.pdf`. The source names the supplement `supplement.tex`, not `supplementary.tex`.

The completed `supplement_reconciliation_2026-11-01` package is copied as historical source mapping. Its reports, reference proposals, original source hashes and absent-editable-source notes describe that earlier extraction. They do not override the newly supplied editable manuscript or these standalone instructions. Its ledger IDs remain historical labels; the unavailable destination ledger is not required.

## Changes since the reconciliation

- The main text now adopts the nonnegative safety-coupling convention and the reconciled supplementS1–S8 destinations. The supplement supplies the derivations, four full design tables, closure detail and remediation table, rather than leaving holding-file placeholders.
- The scientific selections remain F2's four Figure2 cases; G2 polynomial and equal-mass timing comparisons; six matched H2 Figure4 cases plus its control; I2 persistent safety comparison; J2 cleanup/nulls plus the labelled reconstructed qualification; D2 ExperimentB matched profiles; SC clock/profile/logistic/reach comparisons. Main figures1–6 and tables1–5 remain covered by the old row-level census. The new figure/table/section command map adds current TeX locations and all eight supplementary tables.
- SupplementS1/S2/S3/S4/S5/S6/S7/S8 retain the reconciliation's scope and finite-domain qualifications. The complete endpoint/ranking/sign inventories are retained, including nulls and contrary directions. No unreported reactive/rebound grids were promoted into scope.
- The new main bound sentence overgeneralises the foundational procedure: G2 constant tails truncate a log series at an omitted-mass tolerance, while its plotted polynomial cases use analytic polynomial-geometric envelopes. The proposed short correction is below; source theory/code are unchanged.

## Closure inspected

The import graph was constructed by AST inspection, recursively following project imports and inspecting conditional/dynamic sites without executing them. `provenance/IMPORT_CLOSURE.json` records the audited seed scripts and imports. `provenance/FILE_DEPENDENCIES.json` records491 path-bearing literals and128 dynamic read/glob sites from the original audited modules; additional recovered Figure2 imports are recorded separately. Script-relative, working-directory-relative, dynamically constructed and hash-inventory paths were inspected.

The preserved root layout closes the numerical imports through `absorption_dynamics`, `hazard`, `chain_1d`, `exact_g`, capability/safety compilers, exposure, H, persistent-stock/remediation and survival-mass helpers. Required shared modules contain historical reactive/rebound code paths; those modules remain byte-identical, but their other programmes are outside this paper. No unreported execution directories, external reference PDFs, environments or private logs are included.

Direct third-party dependencies are NumPy, SciPy (`survival_mass_math` imports `scipy.special.zeta`), Matplotlib, Pillow, and Pandas (the recovered Figure2 renderer). Optional pytest supports the six existing analytic fixtures. Standard-library imports include Decimal/Fraction and macOS/POSIX `resource` in historical wrappers; those wrappers are not portable Windows entry points.

## Three reproduction layers

1. **Retained-output presentation.** `replication/prepare_outputs.py` uses the unchanged figure functions in a fresh disposable copy. It never calls an evaluator. The recovered Figure2 script is copied byte-for-byte from the historical Downloads location, with explicit original `--input/--output` arguments. Figures3/4 use their original CLIs. Figures5/6 call original extraction/plot/geometry functions, avoiding old author-tree audit gates and the hard-coded shared preview path. This packaging-only orchestration leaves scientific and plotting logic unchanged. It is not a claim of byte-identical PNG output across dependency/font versions.
2. **Underlying numerical evaluation.** `replication/replay_evaluations.py` runs original F2/G2/H2/I2/J2 runners in isolated copies after removing only the copied target output directory. D2 uses the original selected-profile builder, not the full unreported D2 suite. SC-A1/A2 replay the retained endpoint case settings through original path/rate/outcome/bound functions; SC-A3 invokes the original profile/partition/decomposition helpers; SC-A4 invokes the original logistic/reach component `execute` functions. These are documented helper-replay routes, not regenerated historical production receipts. They preserve fixed configurations/horizons and write only under a new output directory. **None was executed during packaging.**
3. **Retained evidence checks.** `replication/verify_retained.py` parses files, checks manifest identity/schema/counts and saved arithmetic, interval ordering, cutoffs, sign allocations and source-census bindings, using only the standard library. The optional original SC-A5 tests check six analytic fixtures. No trajectory is generated by these checks.

Historical top-level SC production/verification wrappers remain unchanged. They reject existing output directories, expect committed original paths, and verify expansive original source inventories that include excluded external references and an already-missing original path. Executing those wrappers in this local package is not advertised as supported. `provenance/HISTORICAL_GATE_DEPENDENCIES.json` enumerates their reference status. The separate launcher uses existing numerical functions and a package hash gate; it does not monkeypatch/remove the historical guard functions or claim to validate the original repository's closure. This distinction is necessary to package the work without copying forbidden reference PDFs or changing scientific logic.

`replication/export_tables.py` exports original TeX table environments and selected full-precision retained endpoint CSVs. The TeX is a retained manuscript transcription; the scalar CSVs expose the result chain independently. No scientific table value is reconstructed from an interval midpoint. The probability in Table5 is computed from the retained survival decimal, explicitly labelled, and is a display transformation rather than a new model evaluation.

## Retained evidence limitations

Complete intermediate logistic/reach arrays and exact cutoff sums are absent. Four native logistic cutoffs exceed prefix1000; the36 path and24 pair intervals support the qualified claims without filling missing arrays. Profile/reach terminal magnitudes were not evaluated. Uncapped continuation and literal2^60 guard classifications remain distinct. The J2 persistent quota4 comparison was reconstructed historically and is not a fourth retained scientific run. Binary64 padded bounds are analytic inequalities, not interval-arithmetic certificates; displayed bound midpoints are not exact terminal results.

The imported manuscript references `figures/Figure_1.png` through `Figure_6.png` and `references.bib`, which were not supplied beside the TeX. The author PDFs are retained for reference. Numerical/figure replication does not compile the paper; a complete TeX publication bundle needs those assets/bibliography and author font/layout review. The available figure scripts/assets are included, but final submitted PNG styling is not certified here.

No licence was selected. Before publication, the author must choose a licence and review redistribution rights for code/assets. External reference PDFs and raw logs were excluded; local-only preparation makes no third-party permission claim.

## Proposed minimal scientific wording correction

In main.tex's terminal-bound paragraph (near line324), replace:

> while foundational bounds truncated their series once the omitted mass fell below $10^{-12}$

with:

> while foundational bounds used their family-specific procedures

This preserves the contrast with normalised-clock padding and points to the already present SupplementaryS5 reference. Under whitespace-token counting these spans have13 and7 words respectively: **−6 words**. The source polynomial bound is `survival_mass_certification.py:polynomial_certificate`; only its `constant_tail_certificate` uses the stated omitted-series tolerance. The environment-sentence correction is in `ENVIRONMENT_AUDIT.md`. No manuscript/supplement edits were applied.
