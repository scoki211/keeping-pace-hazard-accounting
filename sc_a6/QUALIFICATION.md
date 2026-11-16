# SC-A6 closing qualification

- Prespecified design committed before numerical work:97801a0.
- Initial numerical implementation/input lock:6964d08.
- Decimal compiler correction and reporting audit committed before correction:e3cbd3f.
- All required reproduction checks PASS:288 SC-A1 finite rows,792 SC-A2 endpoint
  rows, review terminal bounds,480 no-op arms, all72 C2 base decompositions,
  steps107--119 and the actual simulator's one-unit graded/binary limit.
- Fourteen focused tests PASS in2.235 seconds:
  `python -m unittest sc_a6.test_numerics sc_a6.test_correction -v`.
- Final saved-table validation:115,046 checks PASS; maximum allocation closure
  error3.410605131648481e-13. Independent exact-decimal phase audit:all20,160 C1
  endpoint records PASS. Corrected compiler recovers variant baselines exactly
  through5,000 steps. No full repository test-suite claim is made.
- All679 protected input hashes and13 original implementation-file hashes PASS.
  Original config/lock and SC-A1--SC-A5 are unchanged. All changes belong tosc_a6.
- Final quantities:720 B1 paths;36 logistic intervals;8 reach baseline/reference
  records;504 old endpoint records grouped into168 comparisons;5,040 C1 paths;
  756 binary and168 graded C2 records;432 C1 and528 C2 delay threshold records.
- Fifty-four unresolved comparisons and1,073 endpoint-label changes (229 strict
  reversals, all in C1) are listed in the memo and dedicated CSV inventories.
- No exploratory scientific cells or parameter tuning. Initial production and
  pre-correction packages are preserved in separate archives; the448 endpoint
  rows whose phase labels changed are explained by the recorded compiler fix.
- Delay censoring:72 C1 records;216 C2 records, including24 constrained by the
  inactive-stock-guard requirement. Blank crossings/delays are not zero delays.

Read RESULTS_SC-A6.md for the complete prediction verdicts and numeric headlines.
See NUMERICAL_CORRECTION.md for the complete reproduction sequence.
