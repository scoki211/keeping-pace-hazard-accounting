# ExRisk local standalone release

This local repository reproduces the reported deterministic main and supplementary experiments using unchanged scientific scripts,frozen settings and retained reference data. Nothing has been uploaded or published. Licensing/redistribution remain undecided.

## Environment

`environment.yml` is explicitly constructed from the successful Python3.12.13 pip-in-venv validation snapshot,with every pip package pinned. Conda's additional bootstrap tools are pinned separately. It is not an export of the parent Conda environment. Target validated platform: **macOS ARM64 only**;no cross-platform claim. The exact original pip snapshot is `requirements-validation-environment.txt`. The recreated environment and platform facts are recorded separately in the validation report.

```sh
conda env create --file environment.yml
conda activate exrisk-replication
```

Git is required to create new local disposable audit commits for unchanged native clean-workspace gates. Original research files,historical Git objects and external-reference symlinks are unnecessary. Available final author SVGs are copied unchanged;Matplotlib generates native scientific plots. Inkscape1.4.4 was used for author-artwork inspection,but is not required by the numerical/export commands.

## Reproduction commands

Run from this directory. Every output directory must be new. These commands execute complete native foundational/SC production routes,including their scientific,resource and stored-output checks. Native SC-A4 analysis and SC-A5 independent arithmetic/editorial extraction are included.

```sh
python replication/standalone.py --task F2 --output runs/F2
python replication/standalone.py --task G2 --output runs/G2
python replication/standalone.py --task H2 --output runs/H2
python replication/standalone.py --task I2 --output runs/I2
python replication/standalone.py --task J2 --output runs/J2
python replication/standalone.py --task D2-profiles --output runs/D2-profiles
python replication/standalone.py --task SC-A1 --output runs/SC-A1
python replication/standalone.py --task SC-A2 --output runs/SC-A2
python replication/standalone.py --task SC-A3 --output runs/SC-A3
python replication/standalone.py --task SC-A4 --output runs/SC-A4
python replication/standalone.py --task SC-A5 --output runs/SC-A5
python replication/standalone.py --task figure-paths --output runs/figure-paths
python replication/standalone.py --task section34 --output runs/section34
python replication/standalone.py --task figure1 --output runs/figure1
python replication/standalone.py --task figure2 --output runs/figure2
python replication/standalone.py --task figure3 --output runs/figure3
python replication/standalone.py --task figure4 --output runs/figure4
python replication/standalone.py --task figure5 --output runs/figure5
python replication/standalone.py --task figure6 --output runs/figure6
python replication/standalone.py --task tables --output runs/tables
python replication/standalone.py --task retained --output runs/retained
python replication/compare_release.py --runs runs --output runs/comparisons
```

Each scientific route uses an independent disposable workspace and compares against retained references;SC-A5 independently checks saved numerical accounts rather than generating new scientific paths. Section3.4 replays only the frozen quota4 qualification,which is not a fourth retained J2 run. `figure-paths` observes original F2/H2 functions to compare all surviving long-form figure data. Existing reference outputs are preserved;new native outputs are stored under `recomputed/`. Table export alone is not numerical validation:independent table evidence and analytic review are retained in `provenance/`. Exact regenerated reference equality makes the already verified table values directly comparable;the table selector/analytic checks are also enumerated there.

Figure1 uses the final supplied v4 SVG;the old generator is retained as a prototype and export subscripts use standard SVG spans. Figure5 uses the final supplied edited SVG and retained v3 PNG;native generated products are separately labelled `Figure_5_generated.*`. The Figure5 package-local gate replacement was explicitly approved by the author on2026-11-05;its approval record is bundled. See `provenance/FIGURE5_GATE_POLICY.md`.

## Evidence and limitations

`RELEASE_MANIFEST.json` identifies unchanged originals,packaging files and their hashes. `provenance/REFERENCE_TARGETS.csv`, `COMPARISON_TOLERANCES.json`, `CURRENT_MANUSCRIPT_CLAIMS.csv` and the historical census retain explicit case/parameter/claim bindings. Fresh logs and comparisons are validation outputs,not ordinary reproduction inputs. See `HISTORICAL_PROVENANCE.md` for each included historical dependency's role and exclusions.

Fresh environment creation and all isolated standalone commands passed. Reported numerical experiments are independently reproducible within the validated macOS ARM64 scope. See `validation/REPLICATION_VALIDATION_REPORT.md` for exact comparisons,earlier failed packaging attempts and limitations. Missing full intermediate logistic/reach arrays and exact cutoff sums remain limitations;4 cutoffs exceed the saved1000-step prefix. Uncapped analytic theory and2^60-capped numerical continuations remain distinct. Terminal stock/reach magnitudes are unevaluated;padded binary64 bounds are not interval arithmetic;analytic-only extensions are not new numerical experiments. Figure2's final PanelA alignment still needs a manual layout adjustment. Publication TeX compilation separately needs its figure paths and `references.bib`.
