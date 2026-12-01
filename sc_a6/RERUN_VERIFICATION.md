# SC-A6 rerun verification

Status: all scientific CSVs and headline checks passed. The pinned Python 3.12.13 environment was recreated from the committed environment files; all pinned package versions match.

The unchanged native clean reproduction sequence (run, finalize, correct) was executed in a fresh disposable workspace. Corrected C1 uses c1_corrected.py. Required Section 6 reproduction checks passed before both initial and corrected production. Fourteen native numerical/correction tests passed. The figure/table build passed its native data and presentation checks.

All 34 scientific CSV files (33608 rows), including figure and table data, are byte-identical to the retained outputs. Maximum scientific CSV difference is 0. Absolute 1e-12 and relative 1e-10 pair tolerances were not loosened. The retained files were not overwritten.

## Headlines

- B1: 492 resolved terminal comparisons with nonzero derivative; 0 contrary signs.
- Reach: global capability 61.6826210921243%; creation-fixed capability 2.6316232640266914%, both maintained selection and a_tr=0.
- C1 terminal percentage-point changes at alpha=.7, theta=1.5, psi_tot=.7, independent law, onset 100:

| Variant | Combined pause | Capability-only pause |
|---|---:|---:|
| V0 | -0.329 | -0.194 |
| V1 | -0.154 | +0.001 |
| V2 | +0.041 | +0.218 |

- Bounded V0 (K=1000), terminal capability-only pause: -0.134 percentage points.
- C2 graded gate, onset 100, removable architecture, combined pause: -12.44 percentage points from 53.62%.
- Strict endpoint reversals: 229.
- C1 positive observed delays: 360; no negative observed delays in either family.

## Output files and provenance limitations

The complete per-file inventory, hashes and differences are in validation/SC_A6_COMPARISON.json. Source files and scientific CSVs agree exactly. The native generated memo still says ten tests and omits the manually appended historical closing paragraph; fourteen tests actually passed in this rerun, as recorded in the log. The historical closing_checks.json has no retained generator and was not recreated. Rerun timings, executable/commit paths, preservation-check scope, figure serialization timestamps/IDs, packaging archives and hash manifests are new evidence and need not reproduce historical bytes. These are listed explicitly below; no timing, path or archive identity is claimed.

The historical whole-working-tree preservation guard requires excluded documents and unrelated original workspace files; it was recorded as skipped. Current curated input hashes and every SC-A6 Python source were checked before and after the numerical sequence. Original lock.json, both original archives and historical figure source_manifest.json remain unchanged in the release repository. The regenerated figure guard binds fresh SC-A6 root inputs; full curated input checks are separately recorded.

## Files not byte-identical

| File | Classification |
|---|---|
| `ARTIFACT_SHA256.json` | different provenance/packaging record |
| `PRE_CORRECTION_RECORD.zip` | different provenance/packaging record |
| `PRODUCTION_RECORD.zip` | different provenance/packaging record |
| `RESULTS_SC-A6.md` | different static test-count and historical closing-qualification text; scientific memo unchanged |
| `b1_regime_heatmap.svg` | different file serialization; plotted data compared separately |
| `correction.json` | different provenance/packaging record |
| `execution.json` | different provenance/packaging record |
| `figures/ARTIFACT_SHA256.json` | different provenance/packaging record |
| `figures/execution.json` | different provenance/packaging record |
| `figures/source_manifest.json` | different provenance/packaging record |
| `finalization.json` | different provenance/packaging record |
| `reproduction_checks.json` | different provenance/packaging record |
| `validation.json` | different provenance/packaging record |

Fresh outputs: runs/curated_sc_a6_01/SC-A6/recomputed/. Native log: validation/curated_sc_a6_01/SC-A6.log. Actual command and elapsed time: validation/curated_sc_a6_01/commands.json. Every original figure/table plotted-values CSV matches. Published Inkscape finishing was not recreated.
