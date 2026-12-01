# Python environment audit

Audit date: 3 November 2026. **The available evidence does not establish that every reported evaluation or supporting analysis used Python 3.10.16.** No run-specific receipt was located that verifies 3.10.16 for a computation in the submission scope. Historical commands name at least two Conda environments. Their dated package histories support Python 3.14.3 (`NANAVIRA`) and 3.12.13 (`vsa-tree-actions`), but do not by themselves prove the interpreter used by every invocation.

The table classifies historical evidence, separately from the compatibility checks below. “Supported” means supported but not conclusively verified. A missing version receipt is not evidence that another version ran.

| Execution family / layer | Historical Python classification | Evidence and limits |
|---|---|---|
| F2 deterministic evaluation | Supported: 3.14.3 | `docs/M3_F2_EXACT_NONBINARY_EXPOSURE_INTENSITY_RESULTS_V1_0.md`, execution command near line359 names `NANAVIRA/bin/python`. That environment's dated installation history records Python3.14.3 on22 March2026. The F2 retained manifest binds data/configuration but prints no interpreter version. |
| G2-B and H2-B deterministic evaluations | Supported: 3.14.3 | Historical15 September tool commands explicitly invoke `NANAVIRA/bin/python run_m3g2b.py` and `run_m3h2b.py`, including the corrected successful attempts (local tool-record lines1441 and356 respectively). Their retained manifests bind outputs, but do not print the process version. Dated environment history supports3.14.3; no run-specific version print was found. |
| I2 deterministic evaluation | Supported: 3.14.3 | A15 September local tool command (line880) invokes `NANAVIRA/bin/python -B run_m3i2.py`. The retained manifest and scientific checks preserve results/hashes without printing the process version; installation history supports3.14.3. |
| J2 deterministic evaluation | Supported: 3.12.13 | `docs/M3_J2_SCALABLE_REMEDIATION_RESULTS_V1_0.md` §3 records a failed default-interpreter NumPy import, followed by the sole retained scientific execution using `vsa-tree-actions/bin/python`. Its dated environment history records Python3.12.13 on22 July2026. The failed invocation did not compute/retain scientific results; its interpreter version is unknown. |
| D2 matched profiles, underlying evaluation | Unknown exact version | `autonomous_safety_m3d2/manifest.txt`, `experimentB.csv`, and D2 report bind the selected results; no version-bearing receipt was located for that original evaluation. |
| SC-A1–A4 deterministic evaluations | Supported: 3.12.13; exact production versions not conclusively verified | `sc_a1/QUALIFICATION.md`, `sc_a2/QUALIFICATION.md`, `sc_a3/QUALIFICATION.md`, `sc_a4/QUALIFICATION.md` explicitly name `vsa-tree-actions/bin/python`; `CLAUDE_CODE_HANDOFF.md` identifies that project environment. Execution JSONs preserve numerical locks, timings, counts and hashes, but not `sys.version` or `sys.executable`. Qualification environment evidence is not automatically a production-version receipt. |
| SC-A5 independent verification/extraction | Supported: 3.12.13 | `sc_a5/REVIEW_REPORT.md` commands explicitly use `vsa-tree-actions/bin/python`; six analytic tests and2082 derived checks are historical records. Default Python lacked pytest and ran no tests. No exact-version field occurs in the retained execution receipt. |
| Figure2 data extraction and renderer | Supported: 3.14.3 | Figure2 provenance census names `NANAVIRA`. Historical local tool commands on1–2 October point to the recovered `Downloads/figure2_exposure_attenuation.py` renderer using that interpreter. A30 September tool output records PyCharm's `NANAVIRA` SDK as3.14.3, corroborating configuration but not proving a particular process version. |
| Original Figure3 data/plotting and Figure4 preparation | Supported: 3.14.3 | `FIGURE3_DATA_AND_PLOT_REPORT.md`, `FIGURE4_DATA_AND_PLOT_REPORT.md` record `NANAVIRA` commands. Source materialisation and CSV-only plotting are separate operations. No run-specific version output was found. |
| Figure3v2 / Figure5 preparation | Supported: 3.12.13 | `FIGURE3_V2_REPORT.md`, `FIGURE5_DATA_AND_PLOT_REPORT.md`, `FIGURE5_V2_REPORT.md` name `vsa-tree-actions` commands. These concern presentation and retained-output processing, not new model trajectories. |
| Figure1 and Figure6 preparation | Unknown exact version | Available code/verification records bind artwork or saved inputs; no exact-version process receipt was located. |
| Section3.4 evidence extraction and quota4 qualification reconstruction | Supported: 3.14.3 | `SECTION34_PERSISTENCE_REMEDIATION_EVIDENCE_REPORT.md` records `NANAVIRA` commands. This later extraction includes one historically reconstructed qualification, not an additional retained scientific cell. |
| Supplement reconciliation / later manuscript support | Unknown historical exact version | The completed reconciliation records standard-library extraction/validation and zero new trajectories. Its execution commands do not print historical versions. The updated TeX/PDFs identify authoring scope, not interpreter provenance. |

Historical commands and metadata support multiple environments, conflicting with treating the manuscript's universal3.10.16 statement as established. The author-reported2021 M1 Pro machine is consistent with macOS/ARM environment records, but these records do not independently identify hardware for every invocation.

One stronger historical fact is **outside submission scope**: earlier reactive/instrumentation manifests explicitly report Python3.14.3 and NumPy2.4.3. Minimal version fields were extracted into `provenance/ENVIRONMENT_FACTS.json`; those runs and their outputs were not added to this replication scope. They cannot certify the later deterministic runs. The `xrisk` environment's creation record requests Python3.12 and installs3.12.14 on13 September; its existence alone establishes no connection to a reported execution.

Evidence inspected includes retained reports/manifests, source-control history, project SDK settings, dated Conda package histories, and locally available project-scoped Codex/Claude tool records. Some old session histories retain summaries rather than full tool receipts. Raw session logs, IDE files, complete environment histories, credentials and environments are not copied. Only the minimal facts and source locators/hashes needed for this audit are retained.

## Checks performed during this packaging task

Read-only interpreter/package-metadata queries on3 November found:

| Environment | Current interpreter | Role in this task |
|---|---|---|
| `NANAVIRA` | 3.14.3 | Syntax and standard-library retained-data verification; dependency metadata available |
| `vsa-tree-actions` | 3.12.13 | Syntax and standard-library retained-data verification; six existing SC-A5 analytic fixtures |
| `xrisk` | 3.12.14 | Version/package-metadata query only; no compatibility claim |
| Task default | 3.13.5 | Packaging, syntax and standard-library checks; scientific/plotting dependencies absent |

The validation receipt specifies which checks actually completed. Syntax success does not establish numerical compatibility, figure equivalence, performance or reproduction of the historical environment. Scientific evaluators, full-array reconstruction, model reruns and figure pipelines were not executed. No Python3.10 compatibility test was performed. No complete historical dependency lock was located; `requirements.txt` lists observed direct dependencies without invented version pins. Current dependency versions in the facts file are observations, not historical pins.

## Minimal manuscript replacement

`sc_a5/Manuscript_draft/main.tex:358` currently reads:

> All experiments utilised Python (3.10.16), run on a MacBook M1 Pro (2021).

Narrow replacement:

> Computations used Python; available environment evidence is documented in the replication repository.

Both spans contain12 whitespace-delimited words: **word-count change0**. This removes the unverified universal interpreter/hardware claim without asserting that every run used a known different version. The manuscript and supplement have not been modified.
