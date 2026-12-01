# Release report: baseline exclusion gate failed

Date: 2026-12-02 (Pacific/Auckland). Specification: release repository version 2. Status: stopped at Section 2.2. The seven-commit SC-A6 root history was installed successfully; the release baseline was not imported.

## Specification commit for the manuscript

**SPECIFICATION COMMIT IN THIS REPOSITORY: `4636080be6bf897c6357d428eba0ad03495006e7`.**

- Author date: 2026-11-16T19:47:37+13:00.
- Original working-repository hash: `97801a09bf3a7b5e840271533388ce7841642436`.
- The specification bytes and author date are identical to the original. The history was imported with git filter-repo, which preserves author dates while rewriting hashes.
- This specification hash matches the first attempt and is now reachable on main in this repository. The release as a whole remains incomplete.

## Commit graph and work locations

The unmodified, clean temporary filtered clone from the first attempt was reused. Its seven commits were fetched into the new repository at `/Users/scoki64p/PycharmProjects/ExRisk-release`, checked out on main.

| Order | Commit | Author date |
|---|---|---|
| 1 | `4636080be6bf897c6357d428eba0ad03495006e7` | 2026-11-16T19:47:37+13:00 |
| 2 | `6e9c2b7e5f6b29aaf142d3a39bb668ea409a6de2` | 2026-11-16T19:59:04+13:00 |
| 3 | `92122b0473bbbfc48d8b1c09e8a8fa109b25afb0` | 2026-11-16T20:09:49+13:00 |
| 4 | `c0187686169b0b398af28b613551e2d17ad8ca23` | 2026-11-16T20:15:05+13:00 |
| 5 | `f405892fa7ba4502f864c9da9db3386246ec914f` | 2026-11-17T07:52:42+13:00 |
| 6 | `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | 2026-11-17T20:45:59+13:00 |
| 7 | `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | 2026-11-18T07:18:43+13:00 |

The first results commit is `c0187686169b0b398af28b613551e2d17ad8ca23`, dated 2026-11-16T20:15:05+13:00. It is a descendant of the specification commit. Original hash: `d18b1d246fec9b27f90bfcbb5703faa173d1d18e`.

No baseline or adapter commit was made. A report-only commit follows the seven root commits. Both existing repositories, including the untracked release baseline directory, were read only. No push or publication was performed.

## Rule 7 checks

Every blob reachable in every retained SC-A6 commit was scanned for all five literal content patterns specified in Rule 7(d). ZIP member contents were recursively decompressed, including the production archive nested inside the pre-correction archive. Forbidden filenames were checked in trees and archives.

- Retained history: seven commits.
- Excluded filename hits: zero.
- Content hits: 42 across commit trees, all permitted preservation references; zero disallowed hits.
- Unique allowed locations: 10. Repeated appearances in different commits are listed below.
- No preservation record, archive member, historical commit or scientific file was changed.

For the tables below, T1 denotes the TeX document-class declaration pattern; T2 the paper-title prefix; T3 the manuscript-handoff heading; T4 and T5 the two named handoff basenames in Rule 7(d). Literal patterns and matched text are retained in the external audit JSON, avoiding new copies of the restricted literal strings in this report. Paths in tables are Markdown-escaped where needed.

### Every allowed reference hit in SC-A6 history

| Commit | File or archive member | Line | Pattern |
|---|---|---|---|
| `6e9c2b7e5f6b29aaf142d3a39bb668ea409a6de2` | sc\_a6/lock.json | 6 | T4 |
| `6e9c2b7e5f6b29aaf142d3a39bb668ea409a6de2` | sc\_a6/lock.json | 7 | T5 |
| `92122b0473bbbfc48d8b1c09e8a8fa109b25afb0` | sc\_a6/lock.json | 6 | T4 |
| `92122b0473bbbfc48d8b1c09e8a8fa109b25afb0` | sc\_a6/lock.json | 7 | T5 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/lock.json | 6 | T4 |
| `c0187686169b0b398af28b613551e2d17ad8ca23` | sc\_a6/lock.json | 7 | T5 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/figures/source\_manifest.json | 6 | T4 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/figures/source\_manifest.json | 7 | T5 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/lock.json | 6 | T4 |
| `f405892fa7ba4502f864c9da9db3386246ec914f` | sc\_a6/lock.json | 7 | T5 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/figures/source\_manifest.json | 6 | T4 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/figures/source\_manifest.json | 7 | T5 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/lock.json | 6 | T4 |
| `ec24a51614e2c5f1ea20a29d05edfded4e40df4b` | sc\_a6/lock.json | 7 | T5 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/PRE\_CORRECTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 6 | T4 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/PRODUCTION\_RECORD.zip!sc\_a6/lock.json | 7 | T5 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/figures/source\_manifest.json | 6 | T4 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/figures/source\_manifest.json | 7 | T5 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/lock.json | 6 | T4 |
| `8d8a76bcc875407a435c66fd9a084266f1cf7d15` | sc\_a6/lock.json | 7 | T5 |

## Baseline verification and stop

The baseline was inspected only at `/Users/scoki64p/PycharmProjects/ExRisk-replication/release/`. The parent repository tracked history was not used as baseline content.

- RELEASE_MANIFEST.json SHA-256: `fb4df20b05bacbc679a1d562d266ba7857e07a3e043d5ce99877613b0798225e`.
- Manifest entries checked: 415.
- Missing or SHA-256-mismatched entries: 0.
- Files scanned, including unmanifested validation artifacts and the manifest itself: 504.
- Files outside manifest coverage: 89. The manifest explicitly excludes its own file and validation directory.
- Baseline filename gate: failed. Twelve unmistakably excluded handoff/manuscript files plus a milestone manifest were found, as listed below.
- Baseline content gate: failed. Ninety-eight matching lines occur across 52 files. None is inside an allowed SC-A6 preservation record.

### Baseline excluded files and milestone artifact

| Path |
|---|
| CLAUDE\_CODE\_HANDOFF.md |
| CODEX\_HANDOFF.md |
| docs/SURVIVORSHIP\_RISK\_WEBAPP\_HANDOFF\_2026-10-03\_RESULTS\_FIGURES\_DISCUSSION\_READY(1).md |
| sc\_a1/SC\_A1\_HANDOFF.md |
| sc\_a2/SC\_A2\_HANDOFF.md |
| sc\_a3/SC\_A3\_HANDOFF.md |
| sc\_a4/SC\_A4\_HANDOFF.md |
| sc\_a5/Manuscript\_draft/main.pdf |
| sc\_a5/Manuscript\_draft/main.tex |
| sc\_a5/Manuscript\_draft/supplement.pdf |
| sc\_a5/Manuscript\_draft/supplement.tex |
| sc\_a5/SC\_A5\_HANDOFF.md |
| validation/MILESTONE\_MANIFEST.json |

### Every baseline content hit

| Location | Line | Pattern |
|---|---|---|
| CLAUDE\_CODE\_HANDOFF.md | 27 | T4 |
| CLAUDE\_CODE\_HANDOFF.md | 544 | T4 |
| CODEX\_HANDOFF.md | 13 | T4 |
| RELEASE\_MANIFEST.json | 20 | T4 |
| RELEASE\_MANIFEST.json | 27 | T5 |
| REPLICATION\_MANIFEST.json | 30 | T4 |
| REPLICATION\_MANIFEST.json | 32 | T4 |
| REPLICATION\_MANIFEST.json | 43 | T5 |
| REPLICATION\_MANIFEST.json | 45 | T5 |
| docs/M3\_D1\_AUTONOMOUS\_SAFETY\_RACE\_THEORY.md | 76 | T4 |
| docs/M3\_E2\_EXACT\_DISCRETE\_EXPOSURE\_REPLENISHMENT.md | 79 | T4 |
| docs/M3\_F1\_NONBINARY\_EXPOSURE\_INTENSITY\_THEORY\_V1\_0.md | 106 | T4 |
| docs/M3\_F1\_NONBINARY\_EXPOSURE\_INTENSITY\_THEORY\_V1\_0.md | 114 | T4 |
| docs/M3\_F2\_EXACT\_NONBINARY\_EXPOSURE\_INTENSITY\_RESULTS\_V1\_0.md | 83 | T4 |
| docs/M3\_G1\_SURVIVAL\_MASS\_GEOMETRY\_THEORY\_V1\_0.md | 88 | T4 |
| docs/M3\_G2A\_SURVIVAL\_MASS\_ARCHITECTURE\_AND\_AUTHORITY\_FREEZE\_V1\_0.md | 69 | T4 |
| docs/M3\_H1\_DEPENDENCE\_COMMON\_MODE\_RISK\_THEORY\_V1\_0.md | 64 | T4 |
| docs/M3\_K1\_GENERIC\_HAZARD\_AND\_PARETO\_SPECIALIZATION\_AUDIT\_V1\_0.md | 31 | T5 |
| docs/M3\_K1\_GENERIC\_HAZARD\_AND\_PARETO\_SPECIALIZATION\_AUDIT\_V1\_0.md | 32 | T4 |
| docs/M3\_K1\_GENERIC\_HAZARD\_AND\_PARETO\_SPECIALIZATION\_AUDIT\_V1\_0.md | 39 | T4 |
| docs/M3\_K2\_HARMFUL\_PROPENSITY\_FACTORIZATION\_AND\_GENERIC\_HAZARD\_COMPOSITION\_V1\_0.md | 36 | T4 |
| docs/M3\_K3A\_TIME\_DISCRETIZATION\_INDEPENDENT\_FALSIFICATION\_REVIEW\_V1\_0.md | 60 | T4 |
| docs/M3\_K3\_TIME\_DISCRETIZATION\_RATE\_COVARIANCE\_AND\_EVENT\_CLOCK\_ROBUSTNESS\_V1\_0.md | 34 | T4 |
| manuscript\_figure\_data/FIGURE3\_DATA\_AND\_PLOT\_REPORT.md | 14 | T4 |
| manuscript\_figure\_data/close\_figure5.py | 19 | T5 |
| manuscript\_figure\_data/close\_figure5.py | 31 | T5 |
| manuscript\_figure\_data/close\_figure5.py | 47 | T5 |
| manuscript\_figure\_data/figure5\_ARTIFACT\_SHA256.json | 23 | T4 |
| manuscript\_figure\_data/figure5\_ARTIFACT\_SHA256.json | 1384 | T5 |
| manuscript\_figure\_data/figure5\_refinement\_ARTIFACT\_SHA256.json | 14 | T4 |
| manuscript\_figure\_data/figure5\_refinement\_ARTIFACT\_SHA256.json | 1329 | T5 |
| manuscript\_figure\_data/figure5\_refinement\_source\_inventory.json | 14 | T4 |
| manuscript\_figure\_data/figure5\_refinement\_source\_inventory.json | 1310 | T5 |
| manuscript\_figure\_data/figure5\_source\_inventory.json | 22 | T4 |
| manuscript\_figure\_data/figure5\_v2\_verification.json | 129 | T4 |
| manuscript\_figure\_data/figure5\_v2\_verification.json | 1424 | T5 |
| provenance/COPIED\_FILES.json | 3 | T4 |
| provenance/COPIED\_FILES.json | 5 | T4 |
| provenance/COPIED\_FILES.json | 15 | T5 |
| provenance/COPIED\_FILES.json | 17 | T5 |
| provenance/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 2 | T1 |
| provenance/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 31 | T2 |
| provenance/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 1290 | T1 |
| provenance/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 1309 | T2 |
| provenance/EXECUTION\_ENVIRONMENTS.csv | 7 | T4 |
| provenance/FILE\_DEPENDENCIES.json | 475 | T5 |
| provenance/FILE\_DEPENDENCIES.json | 482 | T5 |
| provenance/FILE\_DEPENDENCIES.json | 503 | T5 |
| provenance/FILE\_DEPENDENCIES.json | 2764 | T5 |
| provenance/FILE\_DEPENDENCIES.json | 2771 | T5 |
| provenance/HISTORICAL\_GATE\_DEPENDENCIES.json | 94 | T4 |
| provenance/HISTORICAL\_GATE\_DEPENDENCIES.json | 346 | T4 |
| provenance/HISTORICAL\_GATE\_DEPENDENCIES.json | 856 | T4 |
| provenance/HISTORICAL\_GATE\_DEPENDENCIES.json | 1618 | T4 |
| provenance/HISTORICAL\_GATE\_DEPENDENCIES.json | 2548 | T4 |
| provenance/packaging\_snapshot\_2026-11-03/ENVIRONMENT\_AUDIT.md | 14 | T4 |
| sc\_a1/DESIGN.md | 3 | T4 |
| sc\_a1/source\_inventory.json | 70 | T4 |
| sc\_a2/DESIGN.md | 7 | T4 |
| sc\_a2/source\_inventory.json | 10 | T4 |
| sc\_a3/DESIGN.md | 7 | T4 |
| sc\_a3/source\_inventory.json | 10 | T4 |
| sc\_a4/source\_inventory.json | 10 | T4 |
| sc\_a5/ARTIFACT\_SHA256.json | 28 | T4 |
| sc\_a5/ARTIFACT\_SHA256.json | 1077 | T5 |
| sc\_a5/DESIGN.md | 44 | T4, T5 |
| sc\_a5/Manuscript\_draft/main.tex | 1 | T1 |
| sc\_a5/Manuscript\_draft/main.tex | 21 | T2 |
| sc\_a5/Manuscript\_draft/supplement.tex | 1 | T1 |
| sc\_a5/Manuscript\_draft/supplement.tex | 23 | T2 |
| sc\_a5/REVIEW\_REPORT.md | 198 | T5 |
| sc\_a5/REVIEW\_REPORT.md | 202 | T4, T5 |
| sc\_a5/SC\_A5\_HANDOFF.md | 13 | T4 |
| sc\_a5/close\_review.py | 36 | T5 |
| sc\_a5/close\_review.py | 75 | T5 |
| sc\_a5/source\_inventory.json | 14 | T4 |
| supplement\_reconciliation\_2026-11-01/SOURCE\_MANIFEST.json | 147 | T5 |
| supplement\_reconciliation\_2026-11-01/SOURCE\_MANIFEST.json | 213 | T4 |
| supplement\_reconciliation\_2026-11-01/SUPPLEMENT\_RECONCILIATION\_REPORT.md | 9 | T4, T5 |
| supplement\_reconciliation\_2026-11-01/main\_pdf\_extracted.txt | 4 | T2 |
| supplement\_reconciliation\_2026-11-01/source\_snapshot.json | 120 | T5 |
| supplement\_reconciliation\_2026-11-01/source\_snapshot.json | 205 | T4 |
| validation/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 2 | T1 |
| validation/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 31 | T2 |
| validation/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 1290 | T1 |
| validation/CURRENT\_MANUSCRIPT\_CLAIMS.csv | 1309 | T2 |
| validation/PRESERVATION\_CHECK.json | 7 | T4 |
| validation/PRESERVATION\_CHECK.json | 11 | T5 |
| validation/baseline\_REPLICATION\_MANIFEST.json | 30 | T4 |
| validation/baseline\_REPLICATION\_MANIFEST.json | 32 | T4 |
| validation/baseline\_REPLICATION\_MANIFEST.json | 43 | T5 |
| validation/baseline\_REPLICATION\_MANIFEST.json | 45 | T5 |
| validation/pre\_approval\_release\_manifest.json | 19 | T4 |
| validation/pre\_approval\_release\_manifest.json | 26 | T5 |
| validation/release\_source\_inventory.json | 11 | T4 |
| validation/release\_source\_inventory.json | 15 | T4 |
| validation/release\_source\_inventory.json | 19 | T5 |
| validation/release\_source\_inventory.json | 23 | T5 |

The section 2.2 stop condition applies even though all manifest hashes match: the unchanged, verified baseline itself contains excluded material. No files were silently omitted or altered. No baseline file was copied into the new repository.

### Layout and dependency check

All 11 repository modules imported directly by SC-A6 appear at their expected paths in the baseline, with the SHA-256 recorded in the first port report. No import-path adapter is required for those modules.

| Path | SHA-256 in baseline and first report |
|---|---|
| exact\_g.py | `7ffed4c3bf72704090aef93af1a885d33026c23ffffe9d73561143f47d3bf8cf` |
| exposure\_intensity.py | `d89fb2eb8c3f69e02a16f6f4961f850954d0f3562dd40920d6d22d8bae27aede` |
| hazard.py | `16a7db2b1446f58bb1a16c4d3c25b6d19b276412bf1f2982c24d3d74fb9b8d8a` |
| manuscript\_figure\_data/figure5\_capability\_safety\_exposure.py | `5a176188fb0412fabb4d68a499c956b27b980cdedcc520ad7e4f6c66ad0ece2f` |
| manuscript\_figure\_data/figure5\_capability\_safety\_exposure\_v2.py | `ae34cb0533dd2d028cff4521d9d495b4c80dac5e467ae0892515338101e0edfa` |
| manuscript\_figure\_data/plot\_figure6\_restraint\_channels.py | `5ca4d9e317529131b54e17c90ae8d59c19d674385ca80c726b91061e120be3c5` |
| persistent\_danger.py | `d921eac79afd765791da0a5e14c9ad48eb01e6f243f83d5370e2bdf697b339e8` |
| sc\_a1/pilot.py | `c65988bb3b0e70a1d2f052133244587a645789308b083a7aa769c0f0bcf863fb` |
| sc\_a2/pilot.py | `20316a11b6f1f62dcfa48c1df1e224daa6e67b55b5faa6e8cfc233dda13e5303` |
| scalable\_remediation.py | `e73212b8e05602a29d4ed55e4946597291cbb4a2cf77097d68ed78e707e03b00` |
| time\_varying\_g.py | `f92887b1406fc4e439b806cbd654e6d841468a5c50db76be15bc3d6d48444c27` |

## Reruns and figures

No environment was recreated and no scientific commands were run after the explicit baseline stop. The earlier 63-CSV, 284087-row validation remains prior evidence; it was not rerun in the new repository. No new environment or exact-reproduction claim is made. SC-A6 Section 6 checks, B1-B4, corrected C1, C2, headline checks, output comparisons, and figure/table regeneration remain pending. No figure plotted-value comparison was performed.

## Anonymization

No anonymous export was produced. Identifier scrubbing, metadata checks, archive rewriting in the export, ANON_TERMS.txt, and the final zero-hit test remain pending. The identified originals and historical authors were not modified.

## Remaining work and required baseline decision

The baseline commit, environment recreation, prior-validation rerun, SC-A6 adapters if needed for preservation/output paths, all reruns, README completion, full repository hash manifest and anonymized export remain undone because Section 2.2 requires a stop.

To continue, an approved baseline that satisfies Rule 7 is needed, or an explicit revision allowing a filtered baseline and the associated preservation/manifest adaptations. This decision must address excluded source documents, manuscript extracts and references outside the four permitted SC-A6 record locations. Simply dropping the visibly excluded files would still leave the content hits in other baseline scripts and records, and would break the original complete baseline manifest.

Full read-only evidence, including every actual matched string, snippet, path, manifest comparison, dependency hash, starting Git status and baseline file hash, is saved outside the release repository at [audit_v2.json](/private/tmp/sc-a6-release-v2.zaPUzW/audit_v2.json). The audit script is [audit_v2.py](/private/tmp/sc-a6-release-v2.zaPUzW/audit_v2.py). These artifacts are not imported into release history.

The report commit uses Jack Scott <jack.scott@otago.ac.nz> as author and committer and includes the matching Signed-off-by trailer. A cryptographic signature is not claimed; no signing key is configured.
