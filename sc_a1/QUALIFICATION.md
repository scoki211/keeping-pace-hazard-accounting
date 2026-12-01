# SC-A1 implementation qualification and lock

Design commit: 8c69806 (full SHA resolved in execution report). Amendment01 commit:55b7120. Frozen configuration SHA256:acd6da6b0d90f1a6000b4274c0ffdeb50e211df682364f10b18ac0ef8c383f4f.

Initial SC-A1 qualification:12 failed,10 passed; all12 were log-to-level tolerance misuse. Source/path recovery passed. Amendment01 retained the original design and defined the propagation of its log tolerance before execution.

Final qualification command:

```
MPLCONFIGDIR=/private/tmp/sc_a1_mpl /opt/miniconda3/envs/vsa-tree-actions/bin/python -B -m pytest -q tests/test_sc_a1.py tests/test_m3h2b.py tests/test_figure3.py -k 'not svg and not plot'
```

Result: **75 passed,8 deselected in2.27s**. This includes24 new SC-A1 qualification cases and retained H2/Figure3 source/evaluator checks. Static Python parsing and scoped whitespace checks PASS. No stochastic scientific benchmark or outcome simulation was run. Source D2 stochastic conformance seed provenance remains tests/test_m3d2.py:_Us(base=20260913), transition_1b.child_seeds/base shock vectors; neither consumption nor files changed. H2 original scientific results were deterministic. The new pilot needs no scientific seeds.

Exact theta0 path identity: original C,Q,logC,logQ,h,I,Lambda,S,RMST; retained CSV/endpoints at inherited1e-12 tolerance. Added adapter: direct public H conformance under u0/.5/1 and retained dyadic schedules; smooth shares preserve rational marginals using the retained exact helper. Integer exposures, support masking, exposed saturation, huge-count stable multiplication, matched suffix/buffer, theta1 controls, theta2 margin null, opposing derivatives, divergent common witness, geometric bounds and serialization all pass.

The next commit containing this file, pilot.py,validate.py,plot.py,theory,assessment,literature inventory and tests is the immutable implementation lock. The runner verifies frozen config/source hashes and a clean SC-A1 tracked/untracked implementation surface before its sole scientific invocation. Unrelated starting edits remain allowed and hash-checked. Outputs are new and refuse overwriting. Record any execution failure as STOP; no undocumented rerun. CPU/resource limits remain120s/1024MiB.
