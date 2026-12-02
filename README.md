# ExRisk release replication

This repository provides the deterministic models and retained numerical evidence for
*When keeping pace is
not enough: An accounting framework for artificial intelligence catastrophic risk*.
It was assembled from the filtered SC-A6 history and the verified SC-A1 to SC-A5
standalone release baseline. No model, parameter, grid, horizon, bound or scientific
result was changed during assembly. Nothing has been pushed or published.

## Environment

The results were reproduced exactly on macOS ARM64 in the recreated, pinned
**Python 3.12.13** environment. All 18 pinned pip-package versions match
`requirements-validation-environment.txt`; the additional Conda bootstrap versions
are pinned in `environment.yml`. Other platforms have not been tested.

```sh
conda env create --file environment.yml --prefix .venv --no-default-packages --yes
.venv/bin/python -m pip check
```

Git is required for disposable local audit snapshots. The original repositories,
Git objects, excluded documents and external file links are not required.

## Curation

Handoff documents, manuscript drafts and extracts, milestone reports, and the
manuscript-dependent table exporter were excluded. [EXCLUDED_FILES.json](EXCLUDED_FILES.json)
records all 64 excluded paths with original hashes, byte sizes and reasons.
Every scientific code, configuration and retained result file was retained.
[CURATED_MANIFEST.json](CURATED_MANIFEST.json) records the 440 unchanged baseline
files. The original `RELEASE_MANIFEST.json` and `REPLICATION_MANIFEST.json` are
unchanged historical records; the current package is covered by
[REPOSITORY_MANIFEST.json](REPOSITORY_MANIFEST.json).

Excluded-file preservation and manuscript checks are explicitly recorded as
skipped. All numerical, resource, geometry and scientific-output comparisons
remain active. The excluded table exporter has not been rewritten. Its four
numerical CSV selections were not present in the baseline; the underlying model
rows and native evaluators remain available. See
[the exporter audit](validation/EXPORTER_EXCLUSION_AUDIT.json) and
[the baseline rerun report](validation/CURATED_RERUN.md).

## Layout

- `replication/`: original launchers plus separate curated replay/comparison adapters.
- `nonbinary_exposure_m3f2/`: retained F2 exposure results and certificates.
- `survival_mass_m3g2b/`: retained G2 terminal survival results and bounds.
- `common_mode_dependence_m3h2b/`: retained H2 dependence results and certificates.
- `persistent_danger_m3i2/`: retained I2 finite-stock persistence results.
- `scalable_remediation_m3j2/`: retained J2 remediation results.
- `autonomous_safety_m3d2/`: retained D2 matched-profile settings and endpoints.
- `sc_a1/`: capability/safety coupling, controls and retained paths.
- `sc_a2/`: normalized-clock endpoints, bounds and intervention accounting.
- `sc_a3/`: removable/persistent stock and matched-profile comparisons.
- `sc_a4/`: bounded exposure, earned-history reach and selection comparisons.
- `sc_a5/`: independent numerical review, arithmetic checks and retained evidence.
- `sc_a6/`: dated specifications, B1-B4/C1/C2 code, corrected results and base figures/tables.
- `manuscript_figure_data/`: retained foundational figure data, scripts and final artwork.
- `provenance/`: retained source bindings, dependency inventories and prior evidence.
- `validation/`: historical validation plus current commands, comparisons and explicit skips.
- `runs/`: fresh disposable workspaces and regenerated products, ignored by Git.

Foundational modules, frozen configuration JSON files, environment files and
release manifests are also present at the top level.

## Run codes and manuscript locations

| Code | Family | Manuscript location |
|---|---|---|
| F2 | Aggregate exposure intensity | Section 3.1; Figure 2 |
| G2 | Terminal survival mass | Section 3.2; Figure 3A |
| H2 | Marginal-preserving dependence | Section 3.3; Figure 4 |
| I2 | Finite-stock persistence | Section 3.4; Table 4 |
| SC-A1, SC-A2 | Capability/safety coupling and normalized clock | Section 3.5; Figure 5 |
| SC-A3 | Retained stock and intervention profiles | Section 3.6; Figure 6 |
| SC-A4 | Bounded exposure and limited safety reach | Sections 3.5-3.6; Figure 5 and Table 5 |
| D2 | Matched capability/safety intervention profiles | Section 3.2; Figure 3B-C |
| SC-A6 | Prespecified B1-B4 and corrected C1/C2 sensitivity/counterfactuals | Sections 3.5-3.6; revised Figures 5-6 and supplementary products |
| SC-A5 | Independent saved-result verification | Validation evidence; no new model family |
| J2 | Scalable remediation qualification | Supplementary remediation evidence |

The retained earlier artwork and its validation remain available separately from
the SC-A6 base figures. Figure/model magnitudes from distinct families are not
interchangeable.

## Reproduction

Run from this directory. Each output directory must be new. Native science is
executed in a separate disposable workspace; retained reference outputs are kept.
Use the curated adapter rather than the historical launchers, which still refer
to the uncurated package's preservation scope.

```sh
.venv/bin/python replication/curated_replay.py --task F2 --output runs/F2
.venv/bin/python replication/curated_replay.py --task G2 --output runs/G2
.venv/bin/python replication/curated_replay.py --task H2 --output runs/H2
.venv/bin/python replication/curated_replay.py --task I2 --output runs/I2
.venv/bin/python replication/curated_replay.py --task J2 --output runs/J2
.venv/bin/python replication/curated_replay.py --task D2-profiles --output runs/D2-profiles
.venv/bin/python replication/curated_replay.py --task SC-A1 --output runs/SC-A1
.venv/bin/python replication/curated_replay.py --task SC-A2 --output runs/SC-A2
.venv/bin/python replication/curated_replay.py --task SC-A3 --output runs/SC-A3
.venv/bin/python replication/curated_replay.py --task SC-A4 --output runs/SC-A4
.venv/bin/python replication/curated_replay.py --task SC-A5 --output runs/SC-A5
.venv/bin/python replication/curated_replay.py --task figure-paths --output runs/figure-paths
.venv/bin/python replication/curated_replay.py --task section34 --output runs/section34
.venv/bin/python replication/curated_replay.py --task retained --output runs/retained
.venv/bin/python replication/curated_replay.py --task figure1 --output runs/figure1
.venv/bin/python replication/curated_replay.py --task figure2 --output runs/figure2
.venv/bin/python replication/curated_replay.py --task figure3 --output runs/figure3
.venv/bin/python replication/curated_replay.py --task figure4 --output runs/figure4
.venv/bin/python replication/curated_replay.py --task figure5 --output runs/figure5
.venv/bin/python replication/curated_replay.py --task figure6 --output runs/figure6
.venv/bin/python replication/compare_curated.py --runs runs --output runs/comparisons
.venv/bin/python replication/curated_replay.py --task SC-A6 --output runs/SC-A6
```

The complete SC-A6 route runs the required reproduction gate, B1-B4, initial
reporting, the prescribed C1 decimal-rate correction, all 14 numerical/correction
tests and the saved-data figure/table build. Its products are under
`runs/SC-A6/recomputed/`. No exploratory cases are introduced.

The baseline comparison reproduced 63 scientific CSVs (284087 rows) exactly,
plus 12480 observer rows. SC-A6 reproduced all 34 scientific CSVs (33608 rows),
including figure/table data, exactly. Timing, path and rendering metadata are
reported separately in [sc_a6/RERUN_VERIFICATION.md](sc_a6/RERUN_VERIFICATION.md).

## Figure and table regeneration

| Product | Existing producer or retained source |
|---|---|
| Figure 1 | `figure1_causal_architecture.py` (prototype/base); final author SVG retained in `manuscript_figure_data/figure1_causal_architecture_v4.svg` |
| Figure 2 | `figure2_exposure_attenuation.py`; retained F2 data and F2/H2 observer |
| Figure 3 | `manuscript_figure_data/build_figure3_data.py` and `plot_figure3_phase_path_survival_v2.py` |
| Figure 4 | `manuscript_figure_data/plot_figure4_dependence.py` |
| Figure 5 (SC-A6) | `sc_a6/figures/make_figure_5.py` |
| Figure 6 (SC-A6) | `sc_a6/figures/make_figure_6.py` |
| Earlier Figures 5-6 | `manuscript_figure_data/figure5_capability_safety_exposure_v2.py` and `plot_figure6_restraint_channels.py`; curated `figure5`/`figure6` routes |
| Main Tables 1-3 | Definition/model/bound tables: configurations and analytical specifications; no retained standalone table-text generator after manuscript exporter exclusion |
| Main Table 4 | `run_m3i2.py`, producing `persistent_danger_m3i2/results.csv` |
| Main Table 5 | `sc_a6/figures/make_tables.py`, producing `Table_5_data.csv` from retained SC-A4 reach rows |
| Supplementary figure files S1-S4 | `sc_a6/figures/make_figure_S1.py` through `make_figure_S4.py` |
| Supplementary C2 table | `sc_a6/figures/make_tables.py`, producing `Table_S_C2_data.csv` |
| Supplementary delay table | Same producer, `Table_S_delay_data.csv` |
| Supplementary endpoint table | Same producer, `Table_S_endpoint_data.csv`, complete cases and B1 confirmation |
| Earlier supplementary design/inventory/bound tables | Frozen configurations, native result CSVs and retained independent table evidence; manuscript-text export is excluded |
| Supplementary remediation/qualification values | `run_m3j2.py` and `manuscript_figure_data/extract_section34_evidence.py` |

The supplementary SC-A6 table filenames identify the supplied products; no
additional printed table numbers were invented. All SC-A6 figure/table products
are regenerated together by the `SC-A6` route above. Individual native module
names in this table identify the original producers; the curated route supplies
fresh output paths and the explicit excluded-file check policy.

Published figures were finished by hand in Inkscape. The scripts produce base
figures with identical plotted values; those hand edits are not reconstructed.

| Repository file | Printed supplementary figure |
|---|---|
| `Figure_S3` | Figure S1 |
| `Figure_S4` | Figure S2 |
| `Figure_S1` | Figure S3 |
| `Figure_S2` | Figure S4 |

## Prespecification and correction

The SC-A6 specification commit in this repository is
**`4636080be6bf897c6357d428eba0ad03495006e7`**, author date
**2026-11-16T19:47:37+13:00**. Its original hash is
`97801a09bf3a7b5e840271533388ce7841642436`.
The history was imported with `git filter-repo`, which preserves author dates
while rewriting commit hashes. The specification predates the first results
commit, dated 2026-11-16T20:15:05+13:00.

V1 and V2 decimal rates are converted exactly before binary64 evaluation
(`c1_corrected.py`); the earlier evaluation is preserved in
`PRE_CORRECTION_RECORD.zip`.

## Review export and current evidence

[validation/RELEASE_ASSEMBLY_REPORT.md](validation/RELEASE_ASSEMBLY_REPORT.md) records the complete graph, adapters,
curation, reruns, figures, metadata differences and remaining limitations.
The separate `ExRisk-release_anon/` review export contains no Git directory.
Its own anonymization report lists changed files and checks. The full identifying
term/replacement list is kept as `ANON_TERMS.txt` beside the identified release,
outside the anonymous export, so the term list does not reintroduce identifiers.
Historical checksums affected by redaction remain historical evidence; a fresh
anonymous package manifest records the exported bytes. The anonymous export was
not subjected to a second scientific rerun.

To rebuild the review export, install the separate metadata tool without changing
the scientific environment, and choose a new export directory:

```sh
.venv/bin/python -m pip install --target /tmp/exrisk-anonym-tools -r requirements-anonymization.txt
.venv/bin/python replication/anonymize_review.py --source . --output ../ExRisk-release_anon_new --terms ANON_TERMS.txt --report validation/ANONYMIZATION_REPORT.json --pdf-tools /tmp/exrisk-anonym-tools
```

## Licence

[LICENCE]

## Citation

[CITATION]
