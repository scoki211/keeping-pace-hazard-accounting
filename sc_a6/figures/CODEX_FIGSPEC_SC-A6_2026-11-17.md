# SC-A6 figure and table specification

**Date:** 17 November 2026
**Scope:** plotting and tabulation only.
- No new trajectories, parameters or bounds. Every plotted value must come from existing SC-A6 outputs (`sc_a6/`) or retained SC-A1 to SC-A5 outputs.
- Any derived quantity, such as a difference, a conversion to percentage points or an aggregation, is computed in the figure script. Each one is listed in `sc_a6/figures/DERIVED_QUANTITIES.md`.
- Work in the working repository, in `sc_a6/figures/`. Do not modify any SC-A6 result file.

---

## 0. Conventions for all figures

**Style.** Match the existing manuscript figures (Figures 2 to 6 scripts in the retained repository):
- same font family and sizes;
- panel letters A, B, C in the same position and weight;
- same line weights;
- same figure width, which is the full text width.

**Palette. Reuse the existing manuscript palette exactly; do not introduce new colours.**
- Read the hex codes, marker shapes and line styles from the existing Figure 5 and Figure 6 scripts, and import them from a shared style module if one exists. Do not retype or approximate them.
- Encounter laws keep their current colour, marker and line style:
  - independent: red, circle, solid;
  - fixed half-idiosyncratic: gold, square, dashed;
  - declining idiosyncratic: slate blue, triangle, dotted;
  - perfect commonality: teal, diamond, dash-dot.
- Danger and exposure allocation bars keep the colours used in the current Figure 6.
- Diverging fills for the regime map are built from the two existing palette colours:
  - the existing teal for a decrease in risk;
  - the existing red for an increase;
  - a near-white neutral at zero.
- Grey hatching marks cells that are null or unresolved, and both-divergent pairs. Use the existing grey gridline colour or a close neutral. Never colour these cells as zero.
- Record every hex code used in `FIGURE_NOTES.md`.

**Units.**
- Catastrophe probability is reported in **percentage points** (absolute).
- Cumulative hazard is reported as **absolute ΔΛ**.
- No plot shows a relative percentage of baseline.

**Sign convention.** Negative means the intervention or faster growth lowers risk, as in the manuscript.

**Outputs, for each figure:**
- a vector PDF and a 300 dpi PNG, named `Figure_5.pdf`/`.png`, and so on;
- a tidy CSV of exactly the plotted values, `Figure_5_data.csv` and so on;
- the script, `make_figure_5.py` and so on.

**Code.** ASCII only: no emojis or non-standard characters in code or comments. Comments in passive voice.

**Captions.** Not required; the author writes them. Do record any axis transformation (for example symlog with its linear threshold) in the data CSV header and in `FIGURE_NOTES.md`.

---

## 1. Figure 5 (main text): growth effect regime map and encounter-law comparison

**Layout.** Two rows.
- Top row: panels A and B side by side.
- Bottom row: panel C at full width.

### Panels A and B: regime map at α = 0.7

**Source.** `b1_comparisons.csv` (or the equivalent B1 table), at the terminal endpoint, for the g = 0.01 → 0.03 pair.

**Panels.**
- A: independent law.
- B: perfect commonality.

**Axes.**
- x: θ ∈ {0, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.25, 2.5}, as categorical evenly spaced columns labelled by value.
- y: ψ ∈ {0, 0.35, 0.7}.

**Cells.**
- Fill colour shows the signed change in terminal catastrophe probability, in percentage points, on a diverging symlog scale centred at 0. Choose one linear threshold for both panels so that differences of about 0.05 points are visible, and record it.
- Each cell is annotated with its value to 2 significant figures.
- Cells where both paths diverge (terminal probability 100% in both arms) are grey hatched and labelled "both divergent".
- Unresolved or null cells are grey hatched and labelled "null".

**Threshold overlay.**
- In each ψ row, draw a vertical tick at θ* = 1 + ψ/α:
  - solid for α = 0.7: at 1, 1.5 and 2.0 for the independent law; at 1 in every row for perfect commonality;
  - dashed for α = 1.5: at 1, 1.233 and 1.467 for the independent law.
- Ticks sit at the true θ* position between the categorical columns, with linear interpolation along the axis.
- Add a small legend: "θ*, α = 0.7" (solid) and "θ*, α = 1.5" (dashed).

### Panel C: encounter-law comparison in absolute terms

This replaces the current Figure 5A.

**Source.**
- B2 (`b2_logistic_absolute.csv`) for the logistic paths.
- The retained SC-A2 review slice for exponential exposure: θ = 1.5, ψ = 0.7, terminal bounds at g = 0.01 and 0.03.

**Layout.** Keep the current Figure 5A layout unchanged:
- four small panels, K = 100, K = 1,000, K = 10,000 and exponential (unbounded);
- growth rate g = 0.01, 0.02 and 0.03 on the x-axis;
- one line per encounter law, in its existing colour, marker and line style;
- the existing legend and panel titles.

**The only change is the y-axis.** It becomes the change in terminal catastrophe probability from each law's g = 0.01 value, in **percentage points**, with the label "Change in terminal catastrophe probability (percentage points)". The current axis shows relative per cent.

**Data needed.** Terminal values at g = 0.02 as well as at 0.01 and 0.03. These are in the B2 output for the logistic paths and in the SC-A2 review slice for exponential exposure.

**Bounds.** They are narrower than the markers, so no error bars are drawn. Note this in `FIGURE_NOTES.md`.

---

## 2. Figure 6 (main text): restraint in the normalised clock (C1)

**Source.** `c1_profiles.csv` (corrected C1).

**Cells used:**
- α = 0.7, ψ_tot = 0.7, onset 100, independent law;
- pause arms only: `combined_s0` and `capability_only_s0`.

**Layout.** A 2 × 3 grid.
- Rows: the combined pause (top) and the capability-only pause (bottom).
- Columns: V0 (exposure linked to capability), V1 (half linked) and V2 (exposure linked to time).

**Axes.**
- x: θ, all 10 grid values, categorical.
- y: absolute ΔΛ at the **T = 1,000** endpoint, which is finite for every cell including divergent baselines.
  - Use a symlog scale shared within each row, with its linear threshold recorded.
  - Label the axis "Change in cumulative hazard to step 1,000".

**Marks per θ.**
- Two side-by-side bars: the danger allocation D_sym and the exposure allocation X_sym.
- One marker for the net ΔΛ, equal to their sum.
- A horizontal line at 0.

**Annotation.**
- Mark θ values where the baseline diverges (terminal catastrophe certain in both arms) with a small symbol above the axis. Explain the symbol in `FIGURE_NOTES.md`; it means "terminal: delay only".
- Draw a light vertical reference line at the post-window threshold for each panel:
  - capability-only pause: θ = 1 + ψ_cap/α, at 2.0 for V0, 1.5 for V1 and 1.0 for V2;
  - combined pause: θ = 1 + [ψ_cap + α·E_Q/(g0·D_eq)]/α, with E_Q = 0.16, g0 = 0.02 and D_eq = 20.
  
  ψ_cap is the capability-linked part of exposure: 0.7, 0.35 and 0 for V0, V1 and V2.

**Companion table.** Write `Figure_6_terminal.csv` with, for every plotted cell:
- terminal catastrophe probability for baseline and pause (bounds);
- the change in percentage points;
- the T = 400 values.

Also include onset 200 and the bounded (K = 1,000) V0 cells. These go into the supplement and the text.

---

## 3. Supplementary figures

### Figure S1: binary-gate pause in the capability-stock family

This regenerates the current Figure 6 in absolute units.

**Source.** Retained SC-A3 and SC-A4 profile allocations.

**Layout.** The same as the current Figure 6: 2 × 2 grid, combined and capability-only, removable and persistent architectures, with θ ∈ {0, 0.5, 1, 1.5, 2, 2.5}.

**Change from the current figure.** The y-axis becomes absolute ΔΛ at T = 400 (symlog if needed) instead of a percentage of baseline. Bars show D_sym and X_sym; the marker shows the net.

### Figure S2: graded-gate pause in the capability-stock family

**Source.** `c2_graded.csv`.

**Layout.** The same as Figure S1 at onset 100.

**Additions.**
- A second row pair for onset 200, or a 2 × 4 grid if that is clearer.
- A companion CSV with catastrophe probability for baseline and pause, and the change in percentage points.

### Figure S3: full regime map

As Figure 5A and B, but for all four laws × α ∈ {0.7, 1.5}: 8 panels, in 4 rows by 2 columns. Use the same colour scale and the same hatching rules as the main figure.

### Figure S4: phase exemplar

Reuse the current Figure 5B unchanged: copy it to `Figure_S4.pdf`/`.png`. No regeneration is needed unless the style must match the new Figure 5. In that case, regenerate it from the retained SC-A2 exemplar data with identical values.

---

## 4. Tables (data only; the author will typeset)

**T5. Reach scenarios (main-text Table 5).** Write `Table_5_data.csv` with every combination of:
- capability law: global, or fixed at creation;
- uptake: a_tr ∈ {0, 1};
- selection: maintained, or uniform.

Each row needs Λ_400, S_400 and catastrophe probability at θ = 1 and T = 400 under the baseline profile. These are the eight rows already in the B3 output; re-export them in this layout.

**TS-C2. Sensitivity of the binary gate.** From `c2_binary_sensitivity.csv`, at θ ∈ {0, 1, 1.5, 2} and both architectures, for the pause arms only. For each one-at-a-time factor level, report:
- net ΔΛ_400 and X_sym;
- the number of extra closed steps;
- the removable backlog R at onset;
- the change in catastrophe probability, in percentage points.

**TS-delay. Delay summary.** From `c1_delay.csv` and `c2_delay.csv`, for each (family, variant, θ, arm) where both arms diverge, give:
- the delay to S < 0.5 and to S < 0.1, in steps;
- whether the result was censored, and at which horizon.

**TS-endpoint. Endpoint dependence of pause effects.** From `endpoint_sign_changes.csv`, restricted to C1 strict reversals (the 229 cases), count the cases by:
- variant;
- onset;
- arm;
- transition type, for example "destination increase → terminal decrease".

Also confirm in one line that the B1 growth-rate comparisons contain no strict reversals.

---

## 5. Checks before delivery

1. **Spot checks against the memo.** Every plotted value is checked against the `RESULTS_SC-A6.md` headline tables where they overlap:
   - C1 at θ = 1.5, V0, combined pause: terminal change −0.329 percentage points;
   - C1 capability-only pause: V0 −0.194, V1 +0.001, V2 +0.218 percentage points;
   - graded gate, onset 100, removable, combined pause: −12.4 percentage points;
   - B3: 2.63%, 61.68% and 0.89%.
2. **Allocations add up.** In Figure 6 and Figures S1 to S2, the two bars sum to the net marker in every cell, within 1e-12.
3. **No relative percentages anywhere** in plotted values.
4. **Delivery report.** Report each figure's axis transforms, linear thresholds and colour scale limits in `FIGURE_NOTES.md`.
