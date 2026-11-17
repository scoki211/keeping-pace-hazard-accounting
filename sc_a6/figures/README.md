# SC-A6 figure reworks

The supplied17 November2026 specification is implemented here. Existing SC-A6
and SC-A1--SC-A5 files are read-only inputs. No new scientific run is performed.

From the working repository, use the pinned environment:

```
MPLCONFIGDIR=/tmp/sc_a6_figures_mpl PYTHONDONTWRITEBYTECODE=1 /Users/scoki64p/PycharmProjects/ExRisk-replication/.venv/bin/python -m sc_a6.figures.build
```

Individual figures can be regenerated with the same environment and
`python -m sc_a6.figures.make_figure_5`, changing5 to6, S1, S2, S3 or S4.
Tables can be regenerated with `python -m sc_a6.figures.make_tables`.
The build checks source preservation and all presentation checks before sealing
its local manifest. All generated files stay in this directory.

Each figure has an editable vector SVG, a vector PDF, a300 dpi PNG, a tidy plotted-values CSV and its
script. Figure6 additionally has its terminal/T400 companion, and S2 has its
probability companion. The author tables are Table_5_data.csv,
Table_S_C2_data.csv, Table_S_delay_data.csv and Table_S_endpoint_data.csv;
complete endpoint cases and the one-line B1 confirmation are also supplied.

Read FIGURE_NOTES.md for palette values, axis transforms, thresholds and limits,
and DERIVED_QUANTITIES.md for every computed display quantity. Validation and
provenance are recorded in validation.json, execution.json and source_manifest.json.
Captions are left to the author.

| Figure | Editable SVG | Vector PDF | 300 dpi PNG | Plotted values |
|---|---|---|---|---|
| 5 | [SVG](Figure_5.svg) | [PDF](Figure_5.pdf) | [PNG](Figure_5.png) | [CSV](Figure_5_data.csv) |
| 6 | [SVG](Figure_6.svg) | [PDF](Figure_6.pdf) | [PNG](Figure_6.png) | [CSV](Figure_6_data.csv) |
| S1 | [SVG](Figure_S1.svg) | [PDF](Figure_S1.pdf) | [PNG](Figure_S1.png) | [CSV](Figure_S1_data.csv) |
| S2 | [SVG](Figure_S2.svg) | [PDF](Figure_S2.pdf) | [PNG](Figure_S2.png) | [CSV](Figure_S2_data.csv) |
| S3 | [SVG](Figure_S3.svg) | [PDF](Figure_S3.pdf) | [PNG](Figure_S3.png) | [CSV](Figure_S3_data.csv) |
| S4 | [SVG](Figure_S4.svg) | [PDF](Figure_S4.pdf) | [PNG](Figure_S4.png) | [CSV](Figure_S4_data.csv) |
