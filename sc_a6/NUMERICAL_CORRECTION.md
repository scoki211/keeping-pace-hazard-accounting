# Prespecified-rate compiler correction

Post-production inspection found that binary64 multiplication in the V1/V2
exposure-parameter compiler produced eta_aut values such as
0.013999999999999999 instead of the specified mathematical decimal0.014.
The path evaluator correctly uses Decimal rate algebra, so passing that rounded
string misclassified exact equality as an extremely slow convergent account.
This affects C1 terminal phase/bounds and the associated equality delay cells.

The corrected adapter c1_corrected.py compiles the prescribed split with Decimal
arithmetic before converting to binary64: V1 uses psi_tot/2 and psi_tot*g0/2;
V2 uses psi_tot*g0. No parameter or grid is changed or selected using results.
This is a correction to the implementation of the existing preregistered run,
not an added scientific run. No exploratory grid cells are introduced.

The original numerical implementation lock remains unchanged and its original
production package is in PRODUCTION_RECORD.zip. PRE_CORRECTION_RECORD.zip also
preserves the first reporting-finalized package. correction_lock.json records
the correction code before corrected computation. Only C1 is recomputed; all B
and C2 scientific values remain preserved. The reproduction gate runs before
the corrected computation. Corrected-output gates explicitly check V0/V1/V2
baseline equality, including exact mathematical boundary classification.

The complete clean reproduction sequence is:

1. Run python -m sc_a6.run in the pinned environment (README.md).
2. Run python -m sc_a6.finalize for the archived initial reporting package.
3. Run python -m sc_a6.correct for the decimal compiler correction and final seal.

These commands preserve attempts and refuse overwriting completed records.
The correction runner includes reporting finalization; no extra finalizer call
is required after step3. It writes correction.json and a final artifact manifest.
