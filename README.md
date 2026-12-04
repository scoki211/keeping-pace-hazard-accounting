# 'When keeping pace is not enough' code and results

This repository contains a hazard accounting model for AI catastrophic risk, developed during 
a year where several prominent events pointing to catastrophic risk have become the topic of 
widespread mainstream conversation. The topic is no longer purely academic and philosophical. 
Pacing the frontier has become one facet of this conversation. However, the circumstances under 
which pacing, pausing or accelerating the frontier would lower or raise risk have been underexplored. 
In this work I propose that whether safety can keep pace with capability depends on at least four 
variables not usually accounted for: growth in hazardous exposure, shared failure, whether 
opportunities for harm can be withdrawn, and whether safety reaches systems already in use. 
The model is deterministic and not calibrated to real-world data; this repository reproduces 
every number, table and figure in the paper and its supplement.

Paper: Scott, K. J. When keeping pace is not enough: An accounting framework for artificial intelligence catastrophic risk. In preparation.


## Environment

The results were reproduced exactly on macOS ARM64 in a recreated, pinned
**Python 3.12.13** environment. All 18 pinned pip-package versions match
`requirements-validation-environment.txt`; the additional Conda bootstrap versions
are pinned in `environment.yml`. Other platforms have not been tested.

```sh
conda env create --file environment.yml --prefix .venv --no-default-packages --yes
.venv/bin/python -m pip check
```

Git is required for disposable local audit snapshots. Nothing outside of this repository should be needed

## Reproduction
Run from this directory. Each run writes to a new output folder and leaves the stored results untouched. Use the curated replay adapter shown below; the historical launchers in replication/ still refer to the file set of the original working repository.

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

## Run codes and where they appear in the paper

| Code | Family | Manuscript location |
|---|---|---|
| F2 | Aggregate exposure intensity | Section 3.1; Figure 2 |
| G2 | Terminal survival mass | Section 3.2; Figure 3A |
| D2 | Matched capability and safety intervention profiles | Section 3.2; Figure 3B, C |
| H2 | Marginal-preserving dependence | Section 3.3; Figure 4 |
| I2 | Finite-stock persistence | Section 3.4; Table 4 |
| J2 | Remediation | Supplementary Section S6 |
| SC-A1, SC-A2 | Capability and safety coupling on the normalised clock | Section 3.5; Figure 5 |
| SC-A3 | Removable and persistent stock, matched profiles | Section 3.6 (binary-gate results); Supplementary Section S9 |
| SC-A4 | Bounded exposure and limited safety reach | Sections 3.5, 3.6; Figure 5C; Table 5 |
| SC-A6 | Prespecified comparisons (B1 to B4, C1, C2) | Sections 3.5, 3.6; Figures 5, 6; Supplementary Section S9 |
| SC-A5 | Independent verification of saved results | Validation evidence; no new model family |

Magnitudes from different model families are not comparable.

## Figure and tables
| Product | Producer or source |
|---|---|
| Figure 1 | `figure1_causal_architecture.py` (base figure); final author SVG in `manuscript_figure_data/figure1_causal_architecture_v4.svg` |
| Figure 2 | `figure2_exposure_attenuation.py`; F2 data and F2/H2 observer |
| Figure 3 | `manuscript_figure_data/build_figure3_data.py` and `plot_figure3_phase_path_survival_v2.py` |
| Figure 4 | `manuscript_figure_data/plot_figure4_dependence.py` |
| Figure 5 | `sc_a6/figures/make_figure_5.py` |
| Figure 6 | `sc_a6/figures/make_figure_6.py` |
| Superseded versions of Figures 5 and 6 (kept for provenance) | `manuscript_figure_data/figure5_capability_safety_exposure_v2.py` and `plot_figure6_restraint_channels.py`; curated `figure5` and `figure6` routes |
| Main Tables 1 to 3 | Definitions, model settings and bound conditions, taken from the configurations and analytical specifications; no standalone table generator |
| Main Table 4 | `run_m3i2.py`, producing `persistent_danger_m3i2/results.csv` |
| Main Table 5 | `sc_a6/figures/make_tables.py`, producing `Table_5_data.csv` from the SC-A4 reach rows |
| Supplementary Figures S1 to S4 | `sc_a6/figures/make_figure_S1.py` to `make_figure_S4.py` (see the mapping below) |
| Supplementary C2 table | `sc_a6/figures/make_tables.py`, producing `Table_S_C2_data.csv` |
| Supplementary delay table | Same producer, `Table_S_delay_data.csv` |
| Supplementary endpoint table | Same producer, `Table_S_endpoint_data.csv`, with complete cases and the B1 confirmation |
| Other supplementary design, inventory and bound tables | Frozen configurations, result CSVs and the independent table evidence |
| Supplementary remediation values | `run_m3j2.py` and `manuscript_figure_data/extract_section34_evidence.py` |

All SC-A6 figure and table products are regenerated together by the `SC-A6` route above. Supplementary table data files are named by content rather than by printed table number.

The published figures were finished by hand in Inkscape. The scripts produce base figures with identical plotted values; the hand edits are not reconstructed.

Supplementary figure files are numbered in the order they were produced, which differs from the printed order:

| Repository file | Printed supplementary figure |
|---|---|
| `Figure_S3` | Figure S1 |
| `Figure_S4` | Figure S2 |
| `Figure_S1` | Figure S3 |
| `Figure_S2` | Figure S4 |

## Prespecification

Late in the work, a final check exposed a weakness in the restraint comparisons. Before release I specified a further round of comparisons (SC-A6), committed the specification, and then ran it. 

The SC-A6 specification commit in this repository is
**`4636080be6bf897c6357d428eba0ad03495006e7`**, author date
**2026-11-16T19:47:37+13:00**. The first results commit is dated 2026-11-16T20:15:05+13:00. The history was imported with `git-filter-repo`, which preserves author dates but rewrites commit hashes; the specifications original hash was `97801a09bf3a7b5e840271533388ce7841642436`.

The V1 and V2 decimal rates are converted exactly before binary64 evaluation (`c1_corrected.py`); the earlier evaluation is preserved in `PRE_CORRECTION_RECORD.zip`.

## Repository layout

- `replication/`: original launchers and the curated replay and comparison adapters.
- `nonbinary_exposure_m3f2/`: F2 exposure results and certificates.
- `survival_mass_m3g2b/`: G2 terminal survival results and bounds.
- `common_mode_dependence_m3h2b/`: H2 dependence results and certificates.
- `persistent_danger_m3i2/`: I2 finite-stock persistence results.
- `scalable_remediation_m3j2/`: J2 remediation results.
- `autonomous_safety_m3d2/`: D2 matched-profile settings and endpoints.
- `sc_a1/`: capability and safety coupling, controls and paths.
- `sc_a2/`: normalised-clock endpoints, bounds and intervention accounting.
- `sc_a3/`: removable and persistent stock and matched-profile comparisons.
- `sc_a4/`: bounded exposure, reach and selection comparisons.
- `sc_a5/`: independent numerical review, arithmetic checks and evidence.
- `sc_a6/`: dated specifications, B1 to B4, C1 and C2 code, corrected results and base figures and tables.
- `manuscript_figure_data/`: foundational figure data, scripts and final artwork.
- `provenance/`: source bindings, dependency inventories and earlier evidence.
- `validation/`: historical validation, current commands, comparisons and recorded skips.
- `runs/`: disposable workspaces and regenerated products, ignored by Git.

Foundational modules, frozen configuration JSON files, environment files and release manifests are at the top level.

## How this repository was assembled

The work was developed in a larger working repository that also held manuscript drafts and working notes. This release combines the SC-A6 history, filtered from that repository, with the verified SC-A1 to SC-A5 baseline. No model, parameter, grid, horizon, bound or scientific result was changed during assembly.

Handoff documents, manuscript drafts and extracts, milestone reports and the manuscript-dependent table exporter were excluded. [EXCLUDED_FILES.json](EXCLUDED_FILES.json) records all 64 excluded paths with their original hashes, sizes and reasons. Every scientific code, configuration and result file was kept, and [CURATED_MANIFEST.json](CURATED_MANIFEST.json) records the 440 unchanged baseline files. The original `RELEASE_MANIFEST.json` and `REPLICATION_MANIFEST.json` are kept as historical records; the current package is covered by [REPOSITORY_MANIFEST.json](REPOSITORY_MANIFEST.json).

Checks that depended on excluded files are recorded as skipped; all numerical, resource, geometry and scientific-output comparisons still run. The excluded table exporter has not been rewritten. Its four numerical CSV selections were not present in the baseline, but the underlying model rows and evaluators remain available. See [the exporter audit](validation/EXPORTER_EXCLUSION_AUDIT.json) and [the baseline rerun report](validation/CURATED_RERUN.md).

[validation/RELEASE_ASSEMBLY_REPORT.md](validation/RELEASE_ASSEMBLY_REPORT.md) records the full assembly, adapters, curation, reruns, figures, metadata differences and remaining limitations.

## Anonymised review copy

A separate anonymised copy of this repository was prepared for double-blind review. It contains no Git history and has its own anonymisation report listing changed files and checks. The list of identifying terms is kept outside both the public repository and the anonymised copy. Historical checksums affected by redaction remain as historical evidence, and a fresh manifest records the exported bytes. The anonymised copy was not separately rerun. The anonymisation script is `replication/anonymize_review.py`;  it requires a terms file that is not distributed.

## Licence

Code in this repository is released under the MIT License (see LICENSE). Numerical results, bounds and manifests are released under CC BY 4.0. Figure artwork as it appears in the published article is excluded from both licenses, as copyright in that artwork may rest with the publisher after publication. Base figures regenerated by the scripts are covered by the code license.

## Citation

[citation details forthcoming]

## Contact
If you wish to contact me, my institutional domain is kept up to date at ORCID 0000-0002-8186-8578, and my email can be found by following the break-crumbs. Kept off of here to limit webscraping.
