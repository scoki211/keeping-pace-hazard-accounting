# SC-A1 plotting amendment 02 — after numerical execution

The locked first rendering of the two CSV-only diagnostics was inspected. The matched-profile plot used a linear y-axis, compressing the scientifically relevant sign changes around1e-5 beneath the theta0 effect around-.07; its long y label was clipped in the review PNG. Change only the reporting plot to a symmetric-log y-axis with linear threshold1e-5 and a shorter two-line label. Also replace implementation underscores in the grid legend with spaces. Two conceptual diagnostic figures remain; no trajectory, case, config, numerical result or analytic label changes and no scientific rerun occurs.

Original plotter remains recoverable from implementation-lock0ef804ef53be562bfe56a892223bf61d31d44738. Original SVG hashes before this reporting-only amendment:

- diagnostic_grid.svg: `6b80eed9877c5d2117a899e51914966cf9bdf59f3a1832c6a72c771cb77a013e`
- diagnostic_profiles.svg: `c24432ea866967b669c9210338477066d0e2222652d92d7349c203e9c17a7e30`

Final staged whitespace inspection exposed Matplotlib trailing spaces in SVG path serialization. The initial result commit f9a1f72f791cdaf1db56552ec97351e1f59c6e11 preserves those first rendered files. A reporting-only formatting follow-up strips trailing spaces without changing any SVG geometry/text or numerical output, and adds the same normalization to the plot writer. Final artifact hashes and output-hash table are refreshed; no evaluator or plot regeneration is invoked.

Downloaded primary PDFs and their source-native text extractions are retained unchanged. The full task whitespace audit also detected native chart spacing/control glyphs in the Nappa PDF extraction; sources/.gitattributes excludes those extracted source texts from code-style whitespace checks, rather than editing source evidence or invalidating its locked literature hashes. Authored code, reports and generated CSV/SVG outputs remain checked normally.
