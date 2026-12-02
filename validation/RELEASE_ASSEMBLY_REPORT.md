# ExRisk release report

Date: 2026-12-02 (Pacific/Auckland). The curated release has been assembled on
`main` without changing either source repository or publishing anything.
Scientific numerical reproduction passed in the recreated pinned environment.

## Specification hash for the manuscript

**Use `4636080be6bf897c6357d428eba0ad03495006e7` in Methods 2.6 and Supplement S9.1.**

Author date: **2026-11-16T19:47:37+13:00**. Original hash:
`97801a09bf3a7b5e840271533388ce7841642436`.
The original specification bytes and author date are preserved. Filtering with
`git filter-repo` changes commit hashes while preserving author dates. The first
results commit is `c0187686169b0b398af28b613551e2d17ad8ca23`, dated
2026-11-16T20:15:05+13:00, a descendant of the specification. Its original hash
is `d18b1d246fec9b27f90bfcbb5703faa173d1d18e`.

## Graph and adapters

The seven SC-A6 root commits were retained unchanged:

```
4636080  specification
6e9c2b7  implementation and grids
92122b0  compiler correction/reporting audit
c018768  corrected results and audit
f405892  figure/table specification and products
ec24a51  terminology, scales and SVG exports
8d8a76b  Figure 5 layout refinement
```

The earlier report-only commits `edcb55e` and `d8ab3f4` remain in history.
The curated baseline commit is **`3748625`**, with the specified baseline message.
Adapters are separate commits:

- `21a6040`: fresh workspaces, original native numerical entry points, and explicit
  excluded-file preservation/validation skips; no original scientific file edited.
- `fbd38d1`: complete exact CSV comparison without excluded manuscript export.
- `d4d5b75`: original curation hashes retained while the requested README is
  verified against the current package manifest.
- `d7d4ead`: historical documentation/redaction checks are distinguished from
  current package checks.
- `2c97e40`: skip receipts name the exact excluded dependency paths.
- `fbeed4f`: an ignored Finder metadata input already listed in the curated
  manifest is explicitly tracked, eliminating an untracked clone dependency.

New commits use Jack Scott <jack.scott@otago.ac.nz> as author and committer and
include a Signed-off-by trailer. No cryptographic signature is claimed.

## Baseline, exclusions and dependencies

Every one of the 415 original RELEASE_MANIFEST.json entries matched its SHA-256.
The full source directory had 504 files. It reconciles as 440 included original
files and 64 excluded files, with no overlap or missing path. Of the 415 manifested
files, 352 were included and 63 excluded. The remaining 89 original files were
outside manifest coverage: 88 included and one excluded.

EXCLUDED_FILES.json records each excluded path, original hash, byte size and
reason. CURATED_MANIFEST.json records all 440 unchanged included files. The two
original release manifests are unchanged historical records. The retained .DS_Store input is explicitly tracked because it is included in
the curated input manifest; fixed-length binary identifier checks include
UTF-8 and both UTF-16 byte orders. Current release
bytes are covered by REPOSITORY_MANIFEST.json; the new README is an explicitly
identified packaging change. All 11 SC-A6 repository imports exist at their
expected paths with the hashes recorded in the original preflight report.

The conditional closure scripts were kept: their output manifests are preservation
inputs of retained figure/validation records. validation/MILESTONE_MANIFEST.json
was kept after structural inspection confirmed only paths, hashes, sizes and a
status label. No excluded file was reconstructed.

The user-authorized additional exclusions are
provenance/MANUSCRIPT_WORDING_PROPOSALS.json (manuscript text extract) and
replication/export_tables.py (reads manuscript drafts). No retained script reads
the wording proposals directly. Historical inventories only reference its name
and hash.

The removed exporter writes main_table_1.tex to main_table_5.tex,
supplement_table_1.tex to supplement_table_8.tex, main_table_4_values.csv,
main_table_5_values.csv, supplement_remediation_retained_rows.csv,
supplement_remediation_qualification.csv, and table_index.json: 18 files.
None was already in the baseline. The four CSVs select retained I2/reach/J2/
section3.4 values, with one survival-to-probability display conversion. No model
evaluator, retained result or figure depends on those export files; their native
model values remain reproducible. The production export route was not rewritten
and is recorded as skipped. The corresponding manuscript-TeX comparisons are
skipped. Complete output/dependency evidence is in
validation/EXPORTER_EXCLUSION_AUDIT.json.

## Content and excluded-path checks

The staged baseline passed the required T1/T2 scans, with zero content hits.
The original seven SC-A6 commits also passed; their 42 repeated T3-T5 hits are
only preservation references, including nested ZIP member manifests. The curated
baseline retains permitted references in inventories, designs, audits and source
metadata. These references were not changed in the identified repository.

The excluded-path read search was repeated after the final exclusions. Remaining
reads are document-dependent validation/preservation checks, which are explicitly
recorded as skipped under version 3 Section 2.2. Figure 3 documentation paths are
only emitted source-reference strings, not reads. The original standalone tables
route still exists as a historical reference, but the supported curated adapter
records it unavailable and never invokes the excluded script. Details are in
validation/CURATED_SKIPS.json and task receipts. The final full-history scan,
including recursively decoded ZIP members, is recorded separately in
validation/RELEASE_HISTORY_AUDIT.json. The two files over 10 MB are
sc_a6/c1_profiles.csv (12305974 bytes) and sc_a1/outputs/trajectories.csv
(25439154 bytes). The preserved archives are 2533521 and 5092435 bytes; no
retained historical file exceeds 100 MB and Git LFS was not introduced.

## Environment and earlier rerun

A new environment was created in this repository from environment.yml.
Python is 3.12.13. All 18 pinned pip packages and the two pinned bootstrap versions
match. pip check passed. The validated platform is macOS ARM64.

The complete baseline rerun reproduced **63 scientific CSVs, 284087 rows,
byte for byte**, with maximum difference 0 and no missing, additional or duplicated
cases. The F2/H2 observer checked another 12480 long-form rows exactly. Native
SC-A1 to SC-A5 numerical, resource, component and derived checks passed, including
six SC-A5 arithmetic tests. Foundational/profile, section3.4, figure and retained
checks also completed. Manuscript/document-dependent checks were recorded as
skipped, not passed.

See validation/CURATED_RERUN.md, CURATED_ENVIRONMENT.json,
CURATED_COMPARISON/comparison_results.json and curated_baseline_01/commands.json.
The original whole-workspace and Git-closure assertions remain historical
provenance; they were not recreated or silently promoted to new passes.

## SC-A6 rerun and figures

The native run/finalize/correct sequence completed in a fresh workspace. Both
required Section 6 reproduction gates passed. Corrected C1 uses the preserved
c1_corrected.py. Fourteen focused numerical/correction tests passed.

All **34 scientific CSVs, 33608 rows, are byte-identical**. Maximum scientific
CSV discrepancy is 0. All requested headlines match: 492 resolved B1 pairs with
no contrary sign, reach values 61.6826210921243% and 2.6316232640266914%, the six
C1 pause effects, bounded V0 -0.134 percentage points, graded C2 -12.44 percentage
points from 53.62%, 229 strict reversals and 360 positive C1 delays. Neither delay
family has an observed negative delay.

The native figure/table build passed its data, geometry and presentation checks.
Every plotted-values CSV agrees exactly, including supplementary companions and
tables. The six SC-A6 base figures were regenerated. Inkscape finishing was not
recreated. The supplementary file/printed numbering is documented in README.md.

The full file/hash inventory is in validation/SC_A6_COMPARISON.json. Thirteen
rerun files differ in provenance/rendering bytes, including timing/path/scope
records, packaging archives, hashes and serialization metadata. No scientific
CSV differs. The generated result memo retains a static ten-test sentence and
omits a manually appended historical closing note; the actual rerun passed 14
tests, as logged. Historical closing_checks.json has no retained generator and
was not recreated; its original is preserved. All original SC-A6 files, locks,
archives and figure preservation records remain unchanged. Retained-only final
packaging checks also passed after the README update; no numerical rerun was
needed for those metadata-only adapters.

See sc_a6/RERUN_VERIFICATION.md and validation/curated_sc_a6_01/.

## Anonymous review export

A separate plain-directory export is prepared as ExRisk-release_anon/ with no
.git. Identifying names, institutions, usernames, email addresses, user paths,
ORCID values and machine names are replaced by neutral tokens. PDF metadata and
visible identifier text, PNG text metadata, notebook JSON if present, filenames,
ZIP metadata and recursively nested archive members are checked. Plotted PNG
pixels and scientific CSV values are preserved.

The complete term/replacement list and every changed file are written to
ANON_TERMS.txt in the identified release, outside the anonymous export. Including
the original terms inside the export would reintroduce the identifiers. The
export's ANONYMIZATION.json records changed files, archive members and metadata
checks. The identified copy of that report is
validation/ANONYMIZATION_REPORT.json. A fresh anonymous package manifest hashes
its redacted bytes.

Historical checksums for redacted records are necessarily invalidated in the
anonymous copy; every affected file is listed. No redaction is made to the
identified repository's original preservation records. The anonymous export is
a redacted review artifact and has not been subjected to another scientific
rerun; the exact reproduction evidence refers to the identified release.

## Remaining limits

- Excluded manuscript text export and document-dependent checks remain skipped.
- Historical whole-workspace preservation and closing Git assertions remain
  unreproduced; current curated input/output hashes were verified independently.
- Runtime/path/rendering/archive bytes are new provenance, not historical bytes.
- Supplementary SC-A6 table filenames are supplied; extra printed numbers were
  not invented. Definition/parameter table text has no retained standalone
  generator after the authorized exporter exclusion.
- The retained baseline documents earlier publication-layout and evidence limits;
  manuscript compilation and manual artwork production are outside this release.
- Licence and citation placeholders remain for the author. Nothing was pushed,
  published or merged into either original repository.
