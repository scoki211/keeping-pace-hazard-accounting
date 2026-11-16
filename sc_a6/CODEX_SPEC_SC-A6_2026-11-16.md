# SC-A6 run specification: Mock-review response (B1 to B4, C1, C2)

**Date written:** 16 November 2026. 
Once approved, commit this file with its date **before** any computation, so that the grids, endpoints and predictions below are on record ahead of the results.

**Purpose.** Respond to Reviewer 2 concerns M1 to M5:
- **B1 to B4:** extract from existing outputs.
- **C1:** add one new closed-form run.
- **C2:** add one new run of the existing capability-stock simulator.

Out of scope: any change to the reach comparison's design, the mixture illustration (C3), and any manuscript edits.

---

## 0. Rules for this round

1. **Do not modify any retained result, config or lock** from SC-A1 to SC-A5. All new outputs go in a new directory, `sc_a6/`, with its own config files, a lock file and a README.
2. **Environment:** the pinned Python 3.12.13 environment in the replication repository.
3. **Conventions carry over unchanged** (Supplementary Sections S1.5 and S5.2):
   - binary64 evaluation;
   - 80-digit decimal enclosures for exponential ceilings, as in SC-A2;
   - terminal-bound padding ε = 1e-12, with prefix allowance ε·max(1, Λ_T);
   - numerical-zero labels at absolute 1e-12 and relative 1e-10;
   - sign convention ΔΛ = Λ^I − Λ^B, so negative values are reductions.
4. **Report absolute and relative effects for every comparison.** That means ΔΛ, catastrophe probability for both arms, the difference in probability, and the relative change. Never report a relative change alone.
5. **Comparisons with overlapping bounds are labelled "unresolved",** never assigned a sign.
6. **No parameter may be tuned after results are seen.** Any run added after this spec is committed must be labelled `exploratory` in its filename and in the results memo.
7. **Reproduction checks (Section 6) must pass before any new result is reported.**

---

## 1. B1: Regime map of the growth effect (M1)

### 1.1 Grid

The normalised-clock family is used exactly as in main-text Section 2.3:
- h_t = min{1, h0·exp(−α[q_aut·t + (θ−1)g·t])}
- E_t = ceil(E0·exp((η_aut + ψg)t))
- h0 = 1e-4, E0 = 10, q_aut = 0.03, η_aut = 0

The grid is the full Cartesian product of:
- **θ** ∈ {0, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.25, 2.5}
- **ψ** ∈ {0, 0.35, 0.7}
- **g** ∈ {0.01, 0.02, 0.03}
- **α** ∈ {0.7, 1.5}. α = 0.7 is the reference; α = 1.5 is new.
- **Encounter law** ∈ {independent (u = 1), fixed half (u = 1/2), declining (u_t = 0.5·e^{−0.01t}), perfect commonality (u = 0)}

That is 10 × 3 × 3 × 2 × 4 = 720 trajectories. Regenerate the α = 0.7 cells fresh rather than reading SC-A1 or SC-A2; Section 6 checks them against the retained values.

### 1.2 Endpoints

- **Fixed-step and destination endpoints:** T = 400 and 1,000, and the destination log(C_t/C_0) ≥ 6.
- **Terminal:**
  - **Convergent paths:** bounded with the normalised-clock procedure of Supplementary Section S5.2.
  - **Divergent paths:** zero terminal survival, assigned analytically.
  - **Paths whose phase depends on the residual sequence at equality:** classified directly and flagged.

### 1.3 Quantities per (α, θ, ψ, law)

1. Terminal catastrophe probability bounds at each g.
2. For the pairs g = 0.01 → 0.02, 0.02 → 0.03 and 0.01 → 0.03, at every endpoint:
   - the difference in probability;
   - the relative change;
   - the sign: increase, decrease, null or unresolved.
3. The asymptotic margin β − η at each g for the independent law, plus the margin derivative.
4. A flag wherever the sign at the terminal endpoint differs from the sign at T = 400, at T = 1,000 or at the destination.

### 1.4 Predictions (recorded before running)

- **P1.** Faster growth raises terminal risk where the margin derivative is negative. It lowers terminal risk where the derivative is positive.
  - For the independent and fixed-half laws, the derivative is α(θ−1) − ψ, so the threshold is **θ* = 1 + ψ/α**:
    - at α = 0.7: θ* = 1, 1.5 and 2.0 for ψ = 0, 0.35 and 0.7;
    - at α = 1.5: θ* = 1, about 1.23 and about 1.47.
  - For perfect commonality the threshold is θ* = 1 at every ψ.
  - For the declining share, the common account has derivative α(θ−1) and the idiosyncratic account has derivative α(θ−1) − ψ. The sign is expected to switch between θ = 1 and the independent threshold, depending on which account dominates.
- **P2.** Close to θ*, the sign at finite endpoints may differ from the asymptotic prediction. Every such cell must be reported; none may be suppressed.
- **P3.** At α = 0.7, ψ = 0.35, θ = 1.5 the margin derivative is exactly zero. The sign of the growth effect there is not predicted and is reported as found.

### 1.5 Figure data

Write one CSV per α: `b1_regime_alpha{0.7,1.5}.csv`. Columns:
- law, θ, ψ;
- terminal probability bounds at g = 0.01 and at g = 0.03;
- the difference in probability for 0.01 → 0.03;
- the relative change for 0.01 → 0.03;
- the sign for 0.01 → 0.03;
- the margin at g = 0.02;
- the sign-change flags at the other endpoints.

Draft figure: a heatmap of the sign and size of the probability difference over θ × ψ, with one panel per law and one row per α, and the θ* curve overlaid. Final styling is for the author.

---

## 2. B2 to B4: Extraction from existing outputs

**B2. Logistic absolute values.** From the 36 retained logistic path intervals, tabulate the terminal catastrophe probability bounds for each K, g and law. Also give the probability differences for g = 0.01 → 0.03 alongside the existing relative changes. Output: `b2_logistic_absolute.csv`.

**B3. Reach counterpart.** From the 504 reach paths, at θ = 1, a_tr = 0 and the baseline profile, report:
- Λ_400, S_400 and catastrophe probability;
- for both capability laws: global, and fixed at creation;
- under both selection rules;
- with the full-uptake case alongside for reference.

Output: `b3_reach_capability_law.csv`. The key value is creation-fixed capability with maintained selection, which sits beside the existing 61.7%.

**B4. Endpoint robustness.** Confirm the S5.1 statement: across the 504 retained SC-A2 comparison records, no comparison strictly reversed sign between endpoints, and the 12 that were null at fixed time became destination benefits. Report the counts by law and ψ in `b4_endpoint_sign_summary.csv`.

---

## 3. C1: Restraint in the normalised-clock family (M2)

### 3.1 Model

The model is the normalised clock with capability profiles. It contains no stock, gate or remediation.

**Capability.** Baseline g0 = 0.02. A profile (s, D) with onset t0 sets the per-step log-capability increment to s·g0 on the half-open window [t0, t0 + D) and back to g0 afterwards. Segments are anchored, as in main-text Section 2.4, so the lost capability is not recovered.

**Safety.**
- log Q_t = A_t + θ·log C_t.
- A_t accrues q_aut = 0.03 per step.
- Combined versions add Δq on the window, with Δq·D = E_Q = 0.16. That gives Δq = 0.008, 0.004 and 0.002 for the three profiles.
- Capability-only versions use Δq = 0.

**Danger.** h_t = min{1, h0·exp(−α[A_t + (θ−1)·log C_t])}, with h0 = 1e-4.

**Exposure.** This is the specification decision agreed on 16 November.

| Variant | Exposure formula | Parameters | Meaning |
|---|---|---|---|
| **V0, primary** | E_t = ceil(E0 · C_t^ψ · e^{η_aut·t}) | η_aut = 0 | Exposure is tied to the capability level reached, so a pause freezes exposure growth. Its baseline path equals the existing normalised exponential exposure, E0·e^{ψ g0 t}. |
| **V1, split** | Same formula | Total baseline rate held at ψ_tot·g0, split as η_aut = 0.5·ψ_tot·g0 and ψ = 0.5·ψ_tot | The baseline is identical to V0. During a pause, exposure keeps growing at half its rate. |
| **V2, time-only** | Same formula | η_aut = ψ_tot·g0 and ψ = 0 | The baseline is identical. A pause leaves exposure untouched. |

Use ψ_tot ∈ {0.35, 0.7} for V1 and V2. V0 uses ψ ∈ {0, 0.35, 0.7}.

**Secondary run (bounded exposure).** E_t = ceil(K / (1 + (K/E0 − 1)·exp(−ψ·log(C_t/C_0) − η_aut·t))) with K = 1,000, under V0 only, at ψ = 0.7.

### 3.2 Grid

- **Profiles:** pause (0, 20), half-speed (0.5, 40) and three-quarter-speed (0.75, 80), each in combined and capability-only versions, plus the baseline. That is 7 arms.
- **Onset:** t0 = 100 is primary; t0 = 200 is a sensitivity check.
- **θ:** the B1 grid of 10 values.
- **α:** 0.7 for everything, plus 1.5 for V0 at ψ = 0.7 only.
- **Laws:** all four.

### 3.3 Endpoints and quantities

**Endpoints.** T = 400 and 1,000, the destination (the first step with log(C_t/C_0) ≥ 6, measured on each arm's own path), and terminal bounds.

**For each intervention arm against the matched baseline:**
- ΔΛ at every endpoint;
- catastrophe probability for both arms;
- the difference in probability and the relative change;
- the danger and exposure allocations, D_sym and X_sym. These use the main-text Section 2.4 construction, substituting the danger sequence and the exposure sequence, under the same law. Exposure is never closed here, so no danger reconstruction is needed;
- the post-window per-step hazard ratio λ^I/λ^B at t0 + D + 1 and at T = 1,000.

**Delay metrics, for pairs where both arms diverge:** report the first step at which survival falls below 0.5 and below 0.1, for each arm, and the difference between them. Extend the horizon as far as needed, up to T = 5,000. This answers M5: in these pairs a pause delays catastrophe but does not avert it.

### 3.4 Predictions (recorded before running)

- **P4.** After the window under V0, the pause changes log danger by +α(θ−1)·g0·D_eq and log exposure by −ψ·g0·D_eq, relative to baseline at the same step. The capability-only version adds no safety; the combined version also lowers log danger by α·E_Q. Under the independent and fixed-half laws, the post-window step hazard is therefore lower than baseline if and only if:
  - capability-only versions: ψ > α(θ−1);
  - combined versions: ψ + α·E_Q/(g0·D_eq) > α(θ−1).
- **P5.** Under perfect commonality, step hazard does not depend on exposure count, so the post-window effect has the sign of −(θ−1) for capability-only versions. Restraint helps after the window only if θ < 1, or with the combined version's added safety.
- **P6.** V2 reproduces the sign pattern of the current main-text 3.6 result: at θ > 1, capability-only restraint raises later step hazard. V0 at ψ = 0.7 reverses it below θ ≈ 2. V1 sits between, with its capability-only threshold at θ = 1 + 0.5·ψ_tot/α.
- **P7.** Temporary windows never change phase. Where the baseline converges, the pause changes terminal survival permanently, by the prefix identity of main-text Section 2.1. Where the baseline diverges, terminal survival is zero for both arms and only the delay metrics differ.
- **P8.** Total effects include the window itself, so near the thresholds in P4 and P5 the sign of ΔΛ at the terminal endpoint may differ from the post-window prediction. Every such cell is reported.

### 3.5 Outputs

- `c1_profiles.csv`, with one row per cell.
- `c1_delay.csv`.
- A figure-data CSV in the shape of main-text Figure 6: net, D_sym and X_sym by θ, for the pause under V0, V1 and V2 at ψ_tot = 0.7.

---

## 4. C2: Sensitivity of the capability-stock restraint results (M3)

### 4.1 Base configuration

The base is the retained capability-stock profile family (D2, SC-A3, SC-A4), as specified in main-text Table 2 and Supplementary Table S5:
- g0 = 0.02, q_aut = 0.01, θ ∈ {0, 0.5, 1, 1.5, 2, 2.5};
- M0 = 20, κ = 0.8, quota 1, binary gate, unit load, independent encounters;
- the two architectures: all removable, and first unit persistent;
- 6 arms plus baseline, with D_eq = 20 and E_Q = 0.16;
- t0 = 100, T = 400.

### 4.2 One-at-a-time factors (binary gate)

| Factor | Values | Notes |
|---|---|---|
| t0 | {50, 100, 150, 200} | Horizon T = 400 throughout; every window ends by step 280 |
| Quota r | {1, 2} | |
| M0 | {10, 20, 40} | |
| κ | {0.6, 0.8, 1.0} | |

Each factor varies alone from base, across all θ, both architectures and all arms.

### 4.3 Graded gate

Γ(R, P) = R + P, so each surviving unit supplies one encounter per step. Encounters are independent, under the same Pareto danger.
- Run at base parameters for all θ, both architectures and all arms.
- Repeat at t0 ∈ {100, 200}.
- The 2^60 guard remains inactive; check and report the maximum stock.

### 4.4 Quantities

Per cell, against the matched baseline:
- ΔΛ_400, catastrophe probability for both arms, the difference in probability, and the relative change;
- D_sym and X_sym, using the closed-gate danger reconstruction as in main-text Section 2.4;
- the removable backlog R at t0, and the number of steps the intervention closes beyond those closed in the baseline.

**Delay metrics** for θ ∈ {0, 0.5}, where both arms diverge under uncapped stock, as defined in Section 3.3. Use horizons to T = 2,000, and check that the 2^60 guard stays inactive.

### 4.5 Predictions (recorded before running)

- **P9.** Under the binary gate, X_sym is non-zero only when the backlog at t0 can be drained within the window. Per-step creation at onset is about 20·κ·g0·e^{κ g0 t0}, against quota r. X_sym is therefore expected to shrink towards zero as t0 rises, and to grow with r. At θ ≥ 1, the signs of the net pause effect follow X_sym.
- **P10.** Under the graded gate, exposure scales with surviving stock, which grows roughly as C^κ. The effective exposure elasticity is therefore about κ. The capability-only pause is expected to lower ΔΛ_400 for θ below about 1 + κ/α ≈ 2.14 at base, at every onset tested.
- **P11.** Under the graded gate with one persistent unit, the exposure allocation is reduced but not eliminated. This is the graded-exposure bound of main-text Section 2.5.
- **P12.** The sign results in main-text 3.6 paragraphs 1 and 2 (at θ = 1.5, partial slowdowns raise risk and persistence reverses the pause) hold only in the binary-gate cells with low backlog at t0. They are expected to change under the graded gate.

### 4.6 Outputs

`c2_binary_sensitivity.csv`, `c2_graded.csv`, `c2_delay.csv`.

---

## 5. Results memo

Write `sc_a6/RESULTS_SC-A6.md` containing:

1. **A predictions table.** P1 to P12, each marked supported, contradicted or partly supported, with the evidence cell or cells.
2. **The headline numbers needed for the manuscript:**
   - θ* confirmation, including where finite endpoints deviate from it;
   - the creation-fixed counterpart to 61.7%;
   - the logistic absolute values;
   - the C1 pause effect at θ = 1.5, ψ = 0.7, independent law, under V0, V1 and V2, in both absolute and relative terms;
   - the C2 graded-gate pause effect at θ = 1.5.
3. **A list of every unresolved comparison and every sign change between endpoints.**
4. **Reproduction check results** (Section 6).
5. **Any exploratory runs,** labelled as such.

Do not interpret the results for the manuscript beyond the predictions table.

---

## 6. Reproduction checks (must pass first)

1. **B1.** The regenerated α = 0.7 cells reproduce the retained SC-A1 and SC-A2 values at T = 400, T = 1,000 and the destination, within the pair tolerances. The review-slice terminal bounds must reproduce, including:
   - terminal probability under the independent law: 5.71% at g = 0.01 and 9.18% at g = 0.03;
   - under perfect commonality: 0.402% and 0.312%.
2. **C1.** With D = 0, or s = 1 and Δq = 0, every arm reproduces its baseline exactly. The V0 baseline reproduces the existing normalised exponential exposure path, E_t = ceil(10·e^{0.7·0.02·t}).
3. **C2.** The base binary-gate cells reproduce retained values:
   - θ = 0, removable, combined pause: ΔΛ_400 = −0.068787, D_sym = −0.066261, X_sym = −0.002525;
   - θ = 1.5, removable, combined pause: ΔΛ = −0.00022936;
   - θ = 1.5, persistent, combined pause: +0.00004347;
   - closed steps 107 to 119.
4. **C2 graded gate.** With a single unit and no creation, the graded gate reduces to the binary gate.
