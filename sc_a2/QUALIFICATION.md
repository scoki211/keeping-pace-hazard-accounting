# SC-A2 prospective qualification

The isolated successor qualifies for the frozen execution; no scientific grid was run to tune cases. Design/source commit: a4bb127a96881b4257abfc7dbeb86c5b68aaba8e. No scientific/design amendment was required.

Environment: /opt/miniconda3/envs/vsa-tree-actions/bin/python, CPU-only macOS; MPLCONFIGDIR=/private/tmp/sc_a2_mpl, python -B. No randomness or seeds. Source/hash gate includes all33 SC-A1 closing artifacts,74 current sources,11 current local-file preservation records and SC-A1's original42-source/15-local preservation check.

Initial successor suite:33 passed in6.21s. After completing CSV validation/plotting and adding explicit reconstructed decomposition schema checks, the combined successor/retained selection completed with **68 passed,1 deselected in3.07s**:

```sh
MPLCONFIGDIR=/private/tmp/sc_a2_mpl /opt/miniconda3/envs/vsa-tree-actions/bin/python -B -m pytest -q tests/test_sc_a2.py tests/test_sc_a1.py tests/test_figure3.py -k 'not svg_geometry_editable_text_and_full_paths'
```

Scientific invariants include bitwise ψ migration on the12 reused reversal paths; original Figure3 recovery; retained exact-marginal H conformance, support and saturation; matched source schedules; recovered off-gate danger; pause closure107–119; two ordered/symmetric decompositions and interaction closure; fixed-time control null and destination contrast; tolerance-qualified stopping/real overshoot; phase-crossing and equality classifications; mathematical integer counts above2^53 matching110-digit checks; stable integer/log products; geometric remainder coverage; and strict CSV schemas. Existing sources/configurations/tests were not changed. Static AST parsing passed for the three successor modules and new test module. Diff whitespace check passed before lock.

An initial broader invocation returned68 passes and **one pre-existing plotting failure** in tests/test_figure3.py::test_svg_geometry_editable_text_and_full_paths (22.50s). A Figure3 title bounding box reaches y476.17868381076386 while the canvas ends at475. This test concerns existing Figure3 layout, not SC-A2 numerical semantics; its source is unmodified and preserved. The failure is retained here, not fixed or represented as a full-suite pass. The qualified numerical/source selection excludes that geometry test only. New SC-A2 diagnostic plots will be visually inspected separately after the one locked execution. No qualification rerun changed scientific parameters or outcomes.

The source census, count enclosures and numerical/source qualifications pass. Expected production cost remains under20s and300MiB, against the120s/1024MiB ceiling. Production must run only from the committed successor implementation lock and must refuse an existing output directory. Any execution failure remains recorded; no silent rerun is authorized by this qualification.
