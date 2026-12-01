# SC-A4 qualification before the numerical lock

Design/source/config commit: b251cf2b86ccbb565ddbbf40a132001165831d0e. No scientific-design amendment was needed. Numerical source constants and OUTPUT_SCHEMAS.json freeze the actual strict schemas before production. Plotting and saved-output validation do not generate scientific paths.

Command (Python /opt/miniconda3/envs/vsa-tree-actions/bin/python, -B, temporary MPLCONFIGDIR):

```sh
python -B -m pytest -q tests/test_sc_a4.py tests/test_sc_a3.py tests/test_sc_a1.py tests/test_m3i2.py tests/test_m3j2.py tests/test_figure3.py -k 'not svg_geometry_editable_text_and_full_paths'
```

Result: **157 passed, 1 deselected in 29.18 seconds**. SC-A4 contributes30 tests (including parameterized cases); all passed on the first qualification invocation. Collection separately confirms30 SC-A4 cases. Checks cover Decimal enclosure/ceilings and initial slope, limiting/null cases, bounded tail inequalities against a longer small qualification fixture, exact homogeneous source recovery for all six theta values under both selectors, earned safety at birth, monotone transfer, one exercised trial/refinement invariance, mixture versus weighted log-hazard, component versus mixture saturation, fixed-vintage invariance versus allocation changes, cap/uncapped tail conditions, numerical nulls, ordered effect closure and the declared Bernoulli fractional-exercise law.

The deselected test is the known unrelated Figure3 SVG geometry failure documented in prior milestones: title y476.17868 exceeds the475-pixel canvas by approximately1.18 pixels. Its source/output remain unchanged. This is a targeted qualified test set, not a claim that the entire repository suite passes.

All new Python modules parse. The production guard requires committed SC-A4 code/tests and refuses an existing output directory. No production outputs exist at qualification. The single invocation runs the36 logistic cases and504 reach cases independently within the frozen300-second/1024-MiB budget, preserving any failed component record. Saved-output checks and two CSV-only diagnostics run afterward, with their own timing records. Caffeinate remains active during work.
