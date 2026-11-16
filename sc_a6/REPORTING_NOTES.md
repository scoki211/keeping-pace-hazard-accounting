# SC-A6 reporting finalization

The scientific implementation and config lock remain byte-for-byte unchanged.
The first completed production package is archived in PRODUCTION_RECORD.zip,
including its original manifest, memo, execution record and every scientific CSV.
No extra scientific run or parameter tuning was performed.

After a clean production execution, finalize its saved tables with:

```
MPLCONFIGDIR=/tmp/sc_a6_matplotlib PYTHONDONTWRITEBYTECODE=1 /Users/scoki64p/PycharmProjects/ExRisk-replication/.venv/bin/python -m sc_a6.finalize
```

The complete reproduction sequence is the command in README.md followed by this
command. Both completed-production and finalization commands refuse overwrite.
Use an isolated copy without generated outputs for reproduction; never delete
retained outputs to rerun in place.

The reporting audit corrects four issues found by inspecting saved tables:

- P2's evidence is restricted to B1; C1 strict reversals cannot establish a B1 prediction.
- P10 predicts a change in cumulative hazard. Some graded probabilities round to1
  in both arms, so a numerical-zero probability label does not contradict its
  negative DeltaLambda. Stable probability differences use survival subtraction
  with expm1, including representable differences much smaller than a display ulp.
- P11 compares exposure allocations within the unchanged pair tolerances.
  Differences of order1e-14 do not establish a reduction in exposure attribution.
- The overall maximum stock includes both baseline and intervention delay paths.

The finalizer also supplies the header-only zero-row B1 prediction-departure
inventory, explicit P4/P10/P11 evidence cells, an explicit percent-form reach
headline, and Markdown escaping in the predictions table. It preserves every
non-reporting CSV field and validates that preservation. Probability sign labels
and every Lambda, allocation, path phase, crossing, horizon and grid cell remain
unchanged. `hazard_direction` is an additional descriptive column so a probability
change below the numerical-zero tolerance can still show its hazard ordering.

Original saved-output invariants and protected-input hashes are checked again.
Finalization provenance and reporting-code hashes are in finalization.json;
ARTIFACT_SHA256.json covers the complete final package and production archive.
The unused native source step-difference array can warn on inf-inf after certain
catastrophe in extended theta0 diagnostics; SC-A6 reconstructs its own valid step
hazards, and the finalizer rejects any NaN in its output tables.
