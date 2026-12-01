# Supplementary material: holding file

Created 11 October 2026 during the Methods rework. Text in sections S1 to S10 is carried verbatim from manuscript v4 (AI_Causative_risk_model_ms_v4) so that nothing is lost; it has not been edited for style. S11 records the fractional-exercise law from Jack's description (11 October 2026), and S12 records implementation conventions from METHODS_SPEC_EXTRACTION.md. S13 (added 29 October 2026) holds the remediation-speed material moved from manuscript v10 to meet the word limit. Ledger IDs refer to METHODS_DESTINATION_LEDGER_2026-10-10.md (revision 2).

## S1. Harmful-action propensity and conditional consequence: interpretation (ledger M-11)

*Source: v4 Section 2.2.2, final paragraph.*

The factors are causal descriptors rather than separately identified quantities in the present model. Controls that reduce whether a harmful action is attempted operate on $\pi_t$, whereas containment, robustness, or consequence-mitigation mechanisms operate on $\chi_t$. An eventual positive floor in $\pi_t$ leaves the phase class governed by conditional consequence and exposure up to multiplicative constants. By contrast, $\pi_t=0$ after some finite step closes that encounter channel even when dangerous opportunity remains available.

## S2. Rebound and catch-up (ledger M-25)

*Source: v4 Section 2.4.1.*

If the intervention was followed by rebound growth $r_{\mathrm{reb}}g_0$, with $r_{\mathrm{reb}}>1$, the number of subsequent modeled steps required to recover the accumulated capability displacement was

\[

T_{\mathrm{catchup}}

=

\frac{(1-s)D}{r_{\mathrm{reb}}-1}.

\]

## S3. Relative safety stock: interpretation of displacement (ledger M-27)

*Source: v4 Section 2.4.1. The Delta Z definition itself stays in main-text Section 2.4; carried here in full for context..*

Autonomous-safety interventions increased the log-safety path through a temporary or persistent increment $\Delta q_t$. The accumulated log-safety advantage was

\[

E_Q=\sum_t\Delta q_t

\]

in the synchronized discrete architecture. For matched interventions, the post-window relative safety advantage was summarized as

\[

\Delta Z=g_0D_{\mathrm{eq}}+E_Q,

\]

where $Z_t=\log Q_t-\log C_t$. When baseline and intervention subsequently shared the same $g$ and $q$, $\Delta Z$ remained fixed. Any displacement obtained by dividing this stock by a subsequent rate difference was interpreted as a threshold or hazard-clock displacement, not as decay of the relative safety stock itself.

## S4. Reactive-control model (ledger M-28)

*Source: v4 Section 2.4.2, first paragraph.*

The retained reactive-control model compared two responses to an observed trigger. Opportunity suppression reduced future dangerous opportunity or exposure, while consequence mitigation multiplied the carried state $\rho_t$ and thereby reduced the severity of later encounters. The canonical finite settings used an adaptive-reference coefficient of 0.95, trigger threshold 1, triggered opportunity-suppression fraction 0.25, triggered severity multiplier 2, and a mitigation cap $\rho_t\le64$. These constants were prospectively fixed for the retained factorial evaluation rather than estimated from external data.

## S5. Full synchronized state-transition order (ledger M-33)

*Source: v4 Section 2.4.3. Main text keeps a two-sentence summary..*

### 2.4.3 Synchronized state-transition order

Finite evaluations used an integer-step synchronized update architecture. Each step proceeded in the following order:

1. Capability $C_t$, autonomous safety $Q_t$, and carried reactive state were read.

2. Capability-created stock and cumulative exogenous arrivals were recognized.

3. Newly created stock was assigned immutable persistent or retirable status where applicable.

4. Pre-remediation $R_t$, $P_t$, $L_t$, and $E_t$ were calculated.

5. Encounter-level and aggregate step hazard were calculated under the selected dependence law.

6. Absorption was incurred or tested before any same-step response.

7. Conditional on survival through the complete step, trigger-specific opportunity suppression or $\rho_t$ scaling was applied.

8. Ordinary remediation removed up to $r_t$ retirable units.

9. The adaptive reference and other carried state were updated for the next step.

Consequently, same-step remediation could not erase hazard already incurred. An absorbing step removed no stock. Post-survival sub-order differed where required by a particular reactive branch, but current-step hazard always preceded ordinary remediation.

## S6. Closure index under finite removable arrivals (ledger M-41)

*Source: v4 Section 2.5.2, second and third paragraphs.*

For finite removable arrivals in the binary-gate model, closure depends on the actual indices at which exposure occurs. If $N_E$ exposure opportunities occur at steps $\tau_1<\cdots<\tau_{N_E}$, then

\[

t_{\mathrm{close}}=\tau_{N_E}+1.

\]

Thus, total exposure count and closure timing are distinct. Sparse arrivals may preserve the same count while delaying closure. Infinite arrivals can maintain exposure support indefinitely, but imply zero terminal survival only when their associated cumulative hazard diverges.

## S7. Time units and partitioning (ledger M-43)

*Source: v4 Section 2.5.3. Main text keeps one sentence on fixed step resolution. Note: contains 'does not establish' phrasing to revise before submission..*

2.5.3 Time units and partitioning

All asymptotic rates are expressed per modeled step. If an external physical step width $\Delta$ were supplied, log rates would transform covariantly, for example $g_\Delta=g\Delta$, $q_\Delta=q\Delta$, and likewise for $\beta,\eta,\zeta,\xi$. Multiplication by a common positive $\Delta$ preserves the rate inequalities above. No physical value of $\Delta$ was asserted or estimated.

For a fixed hazard measure, subdividing a coarse interval without changing its total hazard leaves survival invariant. If

\[

\lambda_k=\sum_j\lambda_{kj},

\]

then

\[

e^{-\lambda_k}=\prod_j e^{-\lambda_{kj}}.

\]

This is a property of a fixed cumulative-hazard measure. It does not establish that the synchronized finite simulator converges to a unique continuous-time process when its step size is changed, because its stock creation, batching, dependence grouping, trigger evaluation, and remediation rules may also change under repartition.

## S8. Evaluation strategy, paired stochastic evaluation and benefit-space interaction (ledger M-45, M-47)

*Source: v4 Section 2.6.1. Main text keeps the deterministic-evaluation and analytic-authority statements (Section 2.5) and the Delta Lambda definition (Section 2.4)..*

### 2.6.1 Evaluation strategy and outcomes

Computational experiments were used to instantiate theoretically distinct mechanisms and boundary cases, not to estimate the probability of real-world AI catastrophe. Two evaluation modes were used.

First, deterministic result families were evaluated exactly from prospectively specified schedules. These included time-varying capability, autonomous safety, capability-independent replenishment, nonbinary exposure multiplicity, cumulative-hazard geometry, H-family dependence, persistent opportunity, and scalable ordinary remediation. Finite paths were evaluated independently of their asymptotic classification. Where an infinite-horizon phase claim was required, it was obtained from the analytic specification or an independent exact or bounded certificate rather than extrapolated from a finite horizon.

Second, reactive-control experiments involving path-dependent stochastic consequences were evaluated using paired Monte Carlo simulation. These comparisons used common random numbers so matched intervention arms within a replicate received the same underlying shock sequence. The main outcomes were cumulative log-hazard over a common prefix, fixed-horizon absorption probability, survival, RMST, intervention benefit in cumulative-hazard space,

\[

\Delta\Lambda

=

\Lambda_{\mathrm{baseline}}-\Lambda_{\mathrm{intervention}},

\]

and benefit-space interaction contrasts. For interventions $A$ and $B$, interaction was defined as

\[

I_{AB}

=

\Delta\Lambda_{AB}

-\Delta\Lambda_A

-\Delta\Lambda_B.

\]

Positive values therefore indicate benefit beyond additivity in cumulative-hazard reduction. This corrected benefit-space sign convention was used for manuscript interpretation.

## S9. Paired stochastic evaluations: grids, seeds and bootstrap (ledger M-48)

*Source: v4 Section 2.6.2.*

### 2.6.2 Paired stochastic evaluations

The permanent-from-origin reactive-control factorial used a 400-step horizon and 4,000 paired replicates per design cell. Random values were generated with PCG64 from base seed 20260913. Each replicate received one 400-value shock vector that was shared across all matched intervention arms and design cells, preserving pathwise comparability. The design varied baseline capability growth, permanent capability scaling, opportunity-suppression strength, and consequence-mitigation strength. The full prospective grid was $g_0\in\{0.005,0.008,0.01,0.015,0.02,0.025,0.04\}$, capability multipliers $s\in\{1,0.75,0.5,0.25\}$, suppression fractions $f\in\{0,0.25,1\}$, and consequence multipliers $m\in\{1,1.02,1.05,1.10,1.25,2\}$, with $m=64$ used only as a diagnostic.

Dynamic capability/reactive-control comparisons used the same paired replicate count and base random-number policy. They evaluated baseline growth $g_0\in\{0.01,0.015,0.02,0.025,0.04\}$, a primary intervention onset at step 100, onset sensitivity at steps 40 and 200, equivalent-delay families $D_{\mathrm{eq}}\in\{20,40\}$, suppression fractions $f\in\{0.25,1\}$, consequence multipliers $m\in\{1.02,1.10,2\}$, and rebound schedules. Baseline and capability-only arms were evaluated exactly, whereas reactive and combined arms were stochastic.

Uncertainty for stochastic contrasts was quantified with 2,000 paired, replicate-clustered bootstrap resamples. Replicates, rather than individual steps or arms, were resampled so the common-random-number pairing and within-replicate dependence were retained. Percentile 95% intervals were reported. Bootstrap random seeds and complete cell definitions are provided with the archived configurations and supplementary reproducibility materials.

## S10. Exact deterministic evaluations: complete design (ledger M-49, M-50, M-51)

*Source: v4 Section 2.6.3. Main text carries only values needed to read the main figures (Table 3). Editorial note (M-52) deleted..*

### 2.6.3 Exact deterministic evaluations

Time-varying capability experiments used a 400-step horizon and segment-anchored schedules spanning permanent and temporary slowdowns, pauses, rebound multipliers, and equal-$D_{\mathrm{eq}}$ profile families. Autonomous-safety experiments varied the ratio $q/g$ around the phase boundary, compared capability delay with matched accumulated safety increments, and used analytic classification as the authority for infinite-horizon phase.

Opportunity and exposure experiments separated finite stock, finite or infinite exogenous arrivals, and growing encounter multiplicity. Capability-independent replenishment used integer arrival schedules over a 5,000-step horizon. Exposure-proliferation evaluations used a 1,200-step horizon, onset at step 200, and constant, polynomial, dyadic, and critical load schedules. Survival-mass evaluations used exact or explicitly bounded tail certificates so that finite terminal survival was not inferred from underflow-prone floating-point extrapolation.

Dependence evaluations held marginal encounter risk and nominal exposure schedules fixed while varying $u_t$ across independent, partially common, increasingly common, and perfectly common cases. Persistent-opportunity evaluations reclassified one of 12 origin opportunities as persistent while holding total created stock fixed. Scalable-remediation evaluations compared integer quotas of one and four units per survived step in fully retirable and persistent-stock cases. The historical binary-gate remediation null was retained only as the saturated special case in which persistent stock alone keeps exposure open under both quotas. The general monotone $\Gamma(R,P)$ ordering and the remediation comparison are reported in Section S13.

## S11. Fractional Bernoulli exercise (ledger N-10)

*Source: Jack, 11 October 2026. Theory only; algebra checked in SC-A5; not used in any reported run. Cross-referenced from the logistic-exposure sentence in main-text Section 2.3.*

If exposure support is fractional, for example $e_t=0.4$, it cannot literally mean 0.4 encounters. Instead, each of $L_t$ possible encounters is taken to occur independently with probability $e_t$. If an exercised encounter has catastrophe probability $h_t$, its unconditional catastrophe probability is $e_th_t$, giving

\[
\lambda_t=-L_t\log(1-e_th_t).
\]

This differs from substituting the expected encounter count $L_te_t$ into the ordinary hazard formula,

\[
-L_te_t\log(1-h_t).
\]

The distinction was retained and corresponding avoided-hazard bounds were derived, but no fractional-exercise experiment was run and the law does not enter the main numerical findings. [Avoided-hazard bound derivation to be added from SC-A5.]

## S12. Implementation conventions (ledger N-13, N-14)

*Source: METHODS_SPEC_EXTRACTION.md, Q8. Main text carries one clause on saturation (Section 2.2).*

- Marginal and component hazards are bounded at one; an exposed certain-failure prefix fixes zero survival. Component saturation alone is not necessarily mixture saturation.
- Paired effects are labelled numerically zero when their difference is within $10^{-12}+10^{-10}\max(|a|,|b|)$; a numerical-zero label is not a theorem of exact equality.
- Prefix survival, terminal bounds, analytic phase and destination survival are recorded as distinct quantities; finite floating-point underflow is recorded separately from mixture saturation.
- Terminal bounds are padded analytic inequalities evaluated in binary64 (padding $\epsilon=10^{-12}$), not interval-arithmetic certificates. [Full bound construction per family to be added from METHODS_SPEC_EXTRACTION.md, Q7.]

## S13. Remediation speed under the binary gate

*Source: manuscript v10, Section 2.4 (Remediation, final two sentences), Section 3.4 (second paragraph) and the corresponding rows of Table 4. Moved 29 October 2026 to meet the word limit. Content is unchanged apart from the minimal edits needed for it to stand alone. Quota, backlog and stock definitions follow main-text Section 2.4.*

### S13.1 Ordering of remediation schedules

On matched surviving histories with initial stock, creation, persistent stock, load, encounter danger and dependence held fixed, a larger quota weakly reduces retirable stock, and for monotone $\Gamma$

\[
R_t^{F}\le R_t^{S}\ \Longrightarrow\ E_t^{F}\le E_t^{S}\ \Longrightarrow\ \lambda_t^{F}\le\lambda_t^{S},
\]

where $F$ and $S$ denote the faster and slower schedules. This ordering assumes homogeneous encounter danger. Under heterogeneous selection it need not hold, because retiring safer retirable units can shift selection towards a more dangerous persistent unit.

### S13.2 Faster remediation in finite-stock evaluations

The evaluations used the finite-stock family of main-text Table 2: twelve units at step 1, no subsequent creation, fixed capability, no autonomous safety growth ($q=0$), unit load, independent encounters, a binary exposure gate and a horizon of $T=80$. When all twelve units were removable, raising the remediation quota from one to four units per survived open step shortened cleanup from twelve steps to three. Exposure first closed at steps 13 and 4, because each step's hazard was incurred before cleanup, and cumulative hazard at step 80 fell from 0.0012 to 0.0003 (Table S13.1). Applying the same quota increase with one persistent unit exhausted the removable stock after step 3 rather than step 11, yet left exposure, hazard and survival unchanged, because under the binary gate any positive stock produced the same exposure. This null arises from saturation of the exposure map. Under monotone graded exposure, faster remediation weakly lowers hazard down to the persistent floor, and a divergent floor rules out positive survival under any schedule acting only on removable stock (main-text Section 2.5).

**Table S13.1.** Remediation quota, exposure closure and survival in finite-stock evaluations ($q=0$).

| **Initial stock (removable, persistent)** | **Remediation quota** | **Removable stock exhausted after step** | **First closed exposure step** | $\Lambda_{80}$ | $S_{80}$ | **Long-run survival** |
| --- | --- | --- | --- | --- | --- | --- |
| (12, 0) | 1 | 12 | 13 | 0.00120 | 0.99880 | Positive |
| (12, 0) | 4 | 3 | 4 | 0.00030 | 0.99970 | Positive |
| (11, 1) | 1 | 11 | Never | 0.00800 | 0.99203 | Zero |
| (11, 1)$^{a}$ | 4 | 3 | Never | 0.00800 | 0.99203 | Zero |

*All evaluations begin with twelve units, with no subsequent creation, fixed capability, unit load, independent encounters, and a binary exposure gate. Quotas specify removal capacity per survived open step. Depletion and closure indices describe paths conditional on continued survival; exposure is evaluated before remediation. $\Lambda_{80}$ and $S_{80}$ denote cumulative log-hazard and survival at step 80. Long-run classifications follow from analytical results; "Never" denotes analytically established nonclosure. The (11, 1) unit-quota row also appears in main-text Table 4. $^{a}$Verification comparison reconstructed from the original configuration and checked against the retained unit-quota persistent case; it is not a separate retained run.*
