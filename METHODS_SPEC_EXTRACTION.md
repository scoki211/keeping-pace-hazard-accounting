# Methods specification extraction

Date: 2026-10-11. This document reports existing implementations and locked
settings. No model, extractor, validator, trajectory or test was executed, and
no commit was made. Only this requested document was written.

## Source scope and notation

The scientific implementation locks are SC-A1
`0ef804ef53be562bfe56a892223bf61d31d44738`, SC-A2
`dc8539e35edff4782a0a0030228ec021ccda15b5`, SC-A3
`74638faf95ccce593b57c3a3ce2f4dbe2ee934e2`, and SC-A4
`85dce38ba90f8c0a0742e811ce9e2e99856aef1d`. Their config hashes and the
distinction between implementation locks and subsequent closures are recorded
in `sc_a5/REVIEW_REPORT.md:174-185`. The SC-A5 closure reference is the annotated
tag `sc-a5-review-closure-2026-10-06`, as specified in
`sc_a5/SC_A5_HANDOFF.md:9`; its peeled commit is
`5c71603c5c387cd11d85f452e8e4385d6773a028` (read-only Git resolution).
Read-only Git comparisons found no changes to the scientific code/config
files cited below relative to their respective SC implementation locks.
Those locks precede some retained outputs and reports; they are not themselves
complete execution closures (`sc_a5/REVIEW_REPORT.md:176-185`).

**Main-text selection limit.** A final manuscript containing Sections 3.1-3.6
was not supplied or found among the inspected manuscript sources. The current
architecture assigns foundational results to 3.1-3.4, clock/logistic results
to 3.5, and profiles/persistence/reach to 3.6, but does not enumerate every
final main-text row. Accordingly, the catalogues below distinguish identifiable
figure selections from the complete locked run grids; grid membership alone
is not called main-text inclusion. Sources:
`docs/SURVIVORSHIP_RISK_CLAIM_LEDGER_AND_MANUSCRIPT_ARCHITECTURE_2026-10-06_SC_A4.md:93-115`;
`sc_a5/REVIEW_REPORT.md:9-18`; `sc_a5/SC_A5_HANDOFF.md:13`.

To avoid source-symbol collisions, this extraction uses \(A_t\) for autonomous
log-safety progress and \(A_t^{\rm arr}=\sum_{j\leq t}a_j\) for cumulative
exogenous arrivals. The code calls the latter `A_path`; the manuscript crosswalk
uses \(a_{\rm tr}\) for reach uptake and \(z_{F,t}\) for frontier log-safety,
where reach code uses `a` and `F`. These are different quantities, not one
arrival/uptake parameter. Sources: `exact_g.py:45-58,143-150`;
`sc_a1/pilot.py:36-42,155-164`;
`docs/SURVIVORSHIP_RISK_CLAIM_LEDGER_AND_MANUSCRIPT_ARCHITECTURE_2026-10-06_SC_A4.md:115`.

Across the evaluators, \(S_0=1\), completed trials are indexed from \(t=1\),
\(\ell(x)=-\log(1-x)\) is implemented as `-log1p(-x)`, and \(\ell(1)=+\infty\).
Survival is obtained by the product of step-survival probabilities or
\(\exp(-\Lambda_t)\), with \(\Lambda_t=\sum_{j\leq t}\lambda_j\).
Finite RMST uses \(1+\sum_{t=1}^{T-1}S_t\). Sources:
`chain_1d.py:79-83`; `exact_g.py:67-71,165-207,217-219`;
`exposure_intensity.py:288-301`; `sc_a1/pilot.py:95-100`;
`sc_a4/reach.py:44-51`.

## 1. Specifications by model family

### 1.1 Foundational constructions: F2, G2-B, H2-B

#### a. Encounter hazard

On an exposed encounter, the exact Pareto conditional consequence law is

\[
 \chi_t=\min\left\{1,\left(\frac{S^*Q_t}{C_t}\right)^{-\alpha}\right\}.
\]

The helper returns zero if its availability flag is false, one when
\(S^*Q_t/C_t\leq1\), and the power otherwise. `Q_t` is passed into the
helper's `rho_predraw` argument; this represents exogenous safety here, not a
separately evolving reactive mitigation variable. Sources:
`hazard.py:32-54`; `exact_g.py:119-131,192-197`.

The inherited barrier is
\(S^*=(1-0.9999)^{-1/0.7}=517947.4679232027\).
Thus the reference hazard at \(C=Q=1\) is \((S^*)^{-\alpha}\), approximately
\(10^{-4}\); F2/G2/H2 do not fit an additional independent `h0` parameter.
The literal retained I2 control reports `9.999999999998903e-05`, illustrating
binary64 evaluation of that reference hazard. Sources:
`exact_g.py:38-42`; `absorption_dynamics.py:148-158`;
`survival_mass_m3g2b/config.json:7-12`;
`persistent_danger_m3i2/results.csv:2`.

F2/G2 independence applies
\(\lambda_t=E_t\ell(\chi_t)\), with zero contribution when \(E_t=0\).
H2 applies the marginal-preserving law in subsection e instead. Sources:
`exposure_intensity.py:260-261,288-298`;
`common_mode_dependence.py:166-206,236-245`.

#### b. Exposure and rounding

The binary availability gate is \(I_t=\mathbf1[M_t-N_t>0]\), where \(N_t\)
is retired stock at step start. Exposure is \(E_t=I_tL_t\). Let
\(v=t-t_L\), the load's onset-relative index. Before \(t_L\), all listed
load schedules equal one. From \(t_L\) onward the implemented choices are

\[
\begin{aligned}
L_t^{\rm one}&=1,\qquad L_t^{\rm constant}=L,\\
L_t^{\rm polynomial}&=(v+1)^p,\\
L_t^{\rm binary}&=2^{\lfloor b_{\rm num}v/b_{\rm den}\rfloor},\\
L_t^{\rm residual}&=\max\left(1,
 \left\lfloor\frac{2^{\lfloor b_{\rm num}v/b_{\rm den}\rfloor}}
 {(1+\lfloor v/s_r\rfloor)^r}\right\rfloor\right).
\end{aligned}
\]

These are integer schedules, not continuous exponentials silently rounded to
nearest. Python arbitrary-precision counts are used; the load is not clipped.
Sources: `exact_g.py:172-190`; `exposure_intensity.py:13-16,38-59,115-128,260-268`.

F2 and H2 change rates, loads and arrivals at step 200; their prehistory is
retained. G2-B instead distinguishes the load/certificate cut at 100 from the
new safety-rate start at 101 for arms A-E; arm B changes load or arrivals
at 60 as specified in its cells. Sources:
`run_m3f2.py:87-96`; `run_m3h2b.py:124-130`;
`survival_mass_m3g2b/config.json:19-68,110-146`;
`run_m3g2b.py:109-130`.

#### c. Capability and safety paths

Paths are segment-anchored piecewise-affine log paths: in a segment beginning
at \(t_k\), with previous anchor \((t_k-1,L_{k-1})\),
\(\log C_t=L_{k-1}+g_k[t-(t_k-1)]\); safety uses the same compiler with
rate \(q_k\). A constant segment is exactly `g*t`, rather than a cumulative
sum of repeated binary64 increments. Sources:
`time_varying_g.py:48-83`; `autonomous_safety.py:42-55`.

For F2/H2, \(\log C_t=.02t\) through step 199; from step 200 it is
\(.02(199)+g_{\rm post}(t-199)\). Safety is zero in log units through 199
and \(q_{\rm post}(t-199)\) thereafter. Sources:
`run_m3f2.py:87-96`; `run_m3h2b.py:124-130`;
`nonbinary_exposure_m3f2/config.json:7-13`.

For G2-B arms A-E, \(\log C_t=0\) throughout and \(\log Q_t=0\) through
100, then \(q_{\rm post}(t-100)\). Arm F has both rates zero throughout.
There is no `theta`-coupling compiler or `q_aut` parameter in these runners;
their safety inputs are the explicit `q_post` schedules. Sources:
`run_m3g2b.py:109-130`;
`survival_mass_m3g2b/config.json:19-198`.

#### d. Stock, arrivals, labels and retirement

Capability-created cumulative stock is implemented as

\[
 M_t^C=\left\lceil\min(M_0C_t^\kappa,2^{60})\right\rceil,
 \qquad M_t=M_t^C+A_t^{\rm arr}.
\]

Arrivals are nonnegative integer counts, added at step start. `None` or an
all-zero schedule yields no arrivals. The cap is applied to capability stock
before the arrival total is added, not to the sum. Sources:
`exact_g.py:74-97,133-150,172-180`.

All foundational units follow the removable inherited ledger. One unit is
retired after each survived open step, regardless of the parallel load
\(L_t\) or number of trials \(E_t\). No persistent-unit labeling is passed
by these runners. Sources: `exact_g.py:206-207`;
`nonbinary_exposure_m3f2/config.json:20`;
`run_m3f2.py:99-106`; `run_m3g2b.py:138-148`;
`run_m3h2b.py:133-138`.

F2/H2 arrivals are \(a_t=1\) for \(t\geq200\), zero earlier. G2-B arms
A/C/D/E use the same steady rule from 100; both B cells use it from 60;
F cells add a lump of 12 at step 1 or 60. Sources:
`nonbinary_exposure_m3f2/config.json:14-18`;
`run_m3f2.py:95`; `run_m3h2b.py:129`;
`survival_mass_m3g2b/config.json:25,38,51,64,77,90,103,116,129,142,155,168,181,194`;
`exposure_replenishment.py:55-60,102-108`.

#### e. Dependence laws

For positive \(E_t\), H2 preserves each trial's marginal \(\chi_t\) by

\[
 c_t=(1-u_t)\chi_t,\quad
 p_t=\frac{u_t\chi_t}{1-c_t},\quad
 \lambda_t=\ell(c_t)+E_t\ell(p_t),\quad
 c_t+(1-c_t)p_t=\chi_t.
\]

For zero exposure, both accounts are set to zero. For \(\chi_t=1\), the
code handles common-only and positive-share cases explicitly, rather than
evaluating an undefined denominator. For one trial it obtains the idiosyncratic
log contribution as \(\ell(\chi_t)-\ell(c_t)\); full independence delegates
to the original F2 result. Sources:
`common_mode_dependence.py:108-115,166-225`.

H2's constant share is rational \(u_t=n/d\) from its onset; its declining
share is \(u_t=2^{-\lfloor r_{\rm num}(t-t_u)/r_{\rm den}\rfloor}\).
Before onset, \(u_t=1\). The locked runs use independence, half idiosyncratic,
perfect commonality, and dyadic denominators 200/100/50, all at onset 200.
This differs from SC's smooth declining-half law. Sources:
`common_mode_dependence.py:20-35,70-77,93-99`;
`common_mode_dependence_m3h2b/config.json:18-69`;
`sc_a1/pilot.py:58-63`.

#### f. Within-step order

1. Update deterministic capability/safety to the current step and include
   current-step arrivals in created stock (`exact_g.py:133-156,172-180`).
2. Compute pre-retirement availability and its gate; a closed step has no
   hazard-bearing trial (`exact_g.py:178-190`).
3. Evaluate current encounter danger, update current survival and cumulative
   log-hazard (`exact_g.py:192-204`).
4. Conditional on survival of that step, retire at most one existing unit
   (`exact_g.py:206-207`).
5. F2/G2 compile the load and aggregate the earned gate/hazard arrays; H2
   transforms those earned arrays without changing stock or retirement.
   This is computational layering, not retirement before the current trials
   (`exposure_intensity.py:230-244,260-301`;
   `common_mode_dependence.py:148-158,166-206`).

#### g. Run catalogue and manuscript selections

Figure 2 selects F2 `freeze_D`, `freeze_E`, `freeze_F1`, `freeze_F2`.
They have \(T=1200\), onset 200, prehistory \(g=.02\), post \(g=0\),
\(q=.009902102579427792\), and the schedules listed in Table 3a below.
Sources: `extract_figure2_data.py:27-58`;
`nonbinary_exposure_m3f2/config.json:6-18,45-70`.

Figure 3 Panel A selects G2-B `D_poly_0/1/2`, with horizon 1599, cut 100,
rate start 101, \(g=0\), \(q=.019804205158855583\), and steady arrivals
from 100. Its plotted quantities are terminal survival bounds, not survival
only through 1599. Sources: `manuscript_figure_data/build_figure3_data.py:62-71`;
`survival_mass_m3g2b/config.json:6-16,110-146`;
`run_m3g2b.py:169-176`.

Figure 4 selects the six H2 cells based on `freeze_E`: independence, fixed
half, perfect commonality, and all three dyadic declining laws. The independent
convergent `freeze_D` H2 cell exists in the locked configuration but is not
in this figure's selection. Sources:
`manuscript_figure_data/build_figure4_data.py:18-26,77-79`;
`common_mode_dependence_m3h2b/config.json:18-69`.

The remaining locked foundational cells and their values are included in
Tables 3a and the G2 catalogue below to prevent accidental omission. A
destination stopping rule was not found in these foundational runners;
their interfaces use fixed horizons/cuts and separately defined analytic
classification or terminal certificates. Sources:
`run_m3f2.py:87-109`; `run_m3g2b.py:125-176`;
`run_m3h2b.py:124-138`;
`common_mode_dependence_m3h2b/config.json:9-15`.

### 1.2 Finite-stock remediation: I2 and J2

#### a-c. Hazard, exposure, capability and safety

The encounter danger is the same Pareto law
\(\chi_t=\min(1,(S^*Q_t/C_t)^{-\alpha})\), with
\(\alpha=.7\), \(S^*=517947.4679232027\).
Exposure is the binary gate \(E_t=I_t=\mathbf1[R_t+P_t>0]\), load one,
independent trials. I2 has \(C_t=1\), and \(Q_t=e^{qt}\) with \(q=0\)
or .04. J2 has \(C_t=Q_t=1\). There is no normalized `h0`, `theta`,
`q_aut` or logistic exposure parameter in these runs. Sources:
`persistent_danger_m3i2/config.json:2,8,11-38,47-53,64-68`;
`scalable_remediation_m3j2/config.json:2-3,48-53,59-60,75-86`;
`run_m3i2.py:123-132`; `run_m3j2.py:145-155`;
`persistent_danger.py:130-165`.

#### d. Creation, designation and quota

All 12 units are created/eligible at step 1, with no exogenous arrival
argument passed by the runners. This is implemented using \(M_0=12\),
\(C_t=1\), \(\kappa=.8\) in the inherited creation law, so total stock
stays 12. The all-retirable case has \((R_1,P_1)=(12,0)\); the persistent
case designates the first created unit and has \((11,1)\), without adding
a thirteenth unit. Sources:
`persistent_danger_m3i2/config.json:42-46,68`;
`scalable_remediation_m3j2/config.json:43-47,79`;
`run_m3i2.py:123-132`; `run_m3j2.py:145-155`;
`persistent_danger.py:48-71`.

For cumulative created retirable stock \(M_t^R\) and already-retired
\(N_t\), the step starts with \(R_t=M_t^R-N_t\), \(P_t=M_t^P\),
and \(V_t=R_t+P_t\). Remediation quota is a constant positive integer
\(r_t\), and its actual survived-step removal is

\[
 d_t=\min(R_t,r_t),\qquad N_{t+1}=N_t+d_t.
\]

A nonsurvived step removes zero. Persistent stock is never an operand of
the removal update. I2's quota is one; J2's retained quota values are one
and four. The quota is per survived step, not per exercised persistent
category or severity realization. Sources:
`persistent_danger.py:130-165`;
`scalable_remediation.py:25-40,51-71,163-202`;
`scalable_remediation_m3j2/config.json:5-39`.

#### e-f. Dependence and within-step order

Both locked families use H's independence null \(u=1\), so
\(\lambda_t=I_t\ell(\chi_t)\); no additional nonindependent scientific
cell is listed. Sources:
`persistent_danger_m3i2/config.json:47-52`;
`scalable_remediation_m3j2/config.json:48-53`;
`common_mode_dependence.py:212-225`.

1. Current cumulative creation is partitioned into immutable retirable and
   persistent labels (`persistent_danger.py:48-71,225-235`).
2. Pre-removal \(R_t,P_t,V_t\) and the gate are calculated; a closed step
   carries forward survival unchanged (`persistent_danger.py:130-146`;
   `scalable_remediation.py:163-179`).
3. An open current trial is charged to danger/survival before removal
   (`persistent_danger.py:148-160`; `scalable_remediation.py:181-193`).
4. Only after survival is the retirable quota applied. Persistent support
   can remain after all retirable units are removed
   (`persistent_danger.py:162-165`; `scalable_remediation.py:195-202`).
5. Load aggregation and the independence transform are inherited; unit
   remediation delegates exactly to the I2 path
   (`persistent_danger.py:235`; `scalable_remediation.py:244-263`).

#### g. Retained cells and endpoints

I2 retains three cells: all retirable with \(g=q=0\); persistent with
\(g=q=0\); persistent with \(g=0,q=.04\). All have \(T=80\), unit
load, and first eligible step 1. J2 retains all retirable with quota 1,
all retirable with quota 4, and persistent with quota 1, all at
\(g=q=0,T=80\). A persistent quota-4 null is explicitly
**qualification-only**, not a fourth retained scientific run. Sources:
`persistent_danger_m3i2/config.json:9-39,42-53,64-68`;
`scalable_remediation_m3j2/config.json:4-60,75-86`;
`manuscript_figure_data/SECTION34_PERSISTENCE_REMEDIATION_EVIDENCE_REPORT.md:63`.

The retained fully retirable closures are step 13 for quota 1 and step 4
for quota 4: the last exposed steps are respectively 12 and 3. Persistent
cells stay exposed through 80. No capability-destination endpoint is
defined by these configurations/runners. Sources:
`persistent_danger_m3i2/results.csv:2-4`;
`scalable_remediation_m3j2/results.csv:2-4`;
`run_m3i2.py:123-132`; `run_m3j2.py:145-155`.

### 1.3 Normalized clock: SC-A1, SC-A2, SC-A4 logistic

#### a. Normalized encounter hazard

Let \(c_t=\log(C_t/C_0)\), \(q_t^{\log}=\log(Q_t/Q_0)\). These
variables must not be confused with H's common-shock probability `c`.
The implemented normalized marginal is

\[
 h_t=\exp\{\min[0,\log h_0-\alpha(q_t^{\log}-c_t)]\}
     =\min\{1,h_0e^{-\alpha[A_t+(\theta-1)c_t]}\}.
\]

Here `h0` is specified directly as .0001; `S*` is not read or computed
inside normalized-path evaluation. The normalized hazard is not the
stock-gated `exact_g` hazard. Sources:
`sc_a1/pilot.py:155-167`; `sc_a2/pilot.py:131-142`;
`sc_a4/logistic.py:38-45`; `sc_a1/config.json:3-9`.

#### b. Exponential and logistic exposure

SC-A1/SC-A2 prescribe positive integer exposure directly:

\[
 E_t=\left\lceil E_0e^{\eta_{\rm aut}t+\psi c_t}\right\rceil
     =\left\lceil10e^{\eta t}\right\rceil,
 \qquad\eta=\eta_{\rm aut}+\psi g.
\]

There is no stock gate in this family. SC-A1 uses binary64 `exp` and
`math.ceil`, with exact `E0` when the exponent is zero and rejection of
overflow. SC-A2 instead uses 80-digit Decimal exponentials with neighboring
representable values; both enclosing ceilings must agree or evaluation
fails. Positive Python integer counts are not clipped. `psi` is the
SC-A2 successor name of SC-A1's `exposure_elasticity`, not the retained
stock exponent \(\kappa\). Sources:
`sc_a1/pilot.py:45-55,155-167`; `sc_a1/config.json:62`;
`sc_a2/pilot.py:67-98,131-142`; `sc_a2/config.json:66`.

SC-A4 prescribes logistic real exposure and takes its mathematical ceiling:

\[
 e_K(t)=\frac{K}{1+(K/E_0-1)e^{-\eta t}},\qquad
 E_t=\lceil e_K(t)\rceil,\qquad \eta=\psi g.
\]

Its compiler checks the ceiling using an 80-digit Decimal enclosure of
the numerator/denominator arithmetic. It requires \(K\geq E_0>0\),
returns constant `E0` if \(\eta=0\) or \(K=E_0\), and rejects unresolved
ceilings. Its real initial slope is \(\eta(1-E_0/K)\), not \(\eta\).
Sources: `sc_a4/logistic.py:18-35,38-45,69,93`;
`sc_a4/config.json:38`.

The reference state at \(t=0\) has \(E_0=10,h_0=.0001,S_0=1\), but
is not encountered. First trials occur at step 1. Sources:
`sc_a1/config.json:60-63`; `sc_a1/pilot.py:158,220`;
`sc_a4/logistic.py:25,93`; `sc_a5/REVIEW_REPORT.md:33,64`.

#### c. Clock and paths

The clock equation is implemented literally as

\[
 \log(Q_t/Q_0)=A_t+\theta\log(C_t/C_0),\quad
 A_t=q_{\rm aut}t,\quad \log(C_t/C_0)=gt.
\]

All frozen normalized references have \(C_0=Q_0=1\). For \(\theta=0\),
the compiler delegates to the autonomous log-safety array unchanged.
The derived hazard decay and exposure growth rates are
\(\beta=\alpha[q_{\rm aut}+(\theta-1)g]\) and
\(\eta=\eta_{\rm aut}+\psi g\). Sources:
`sc_a1/pilot.py:36-42,103-110,155-164`;
`sc_a2/pilot.py:110-142`; `sc_a4/logistic.py:38-45`;
`sc_a1/config.json:4-8`; `sc_a2/config.json:4-9`;
`sc_a4/config.json:5-12`.

#### d. Stock and remediation

**Not implemented in normalized-path evaluation:** no created-unit ledger,
`M0`, stock \(\kappa\), arrivals, persistent designation or retirement
quota is used. Exposure is the prescribed count, and H is applied directly
to it. The SC round also contains retained profiles, but that is the
separate family in 1.4. Sources:
`sc_a1/pilot.py:155-184`; `sc_a2/pilot.py:131-143`;
`sc_a4/logistic.py:38-46`.

#### e. Encounter laws actually run

All three normalized grids run the H marginal-preserving transformation
from 1.1e, with shares

\[
 u_t=1,\quad \tfrac12,\quad 0,\quad
 \tfrac12e^{-\xi t},\qquad \xi=.01.
\]

These are respectively `independent`, `fixed_half`, `perfect_common`,
`declining_half`. The last uses elapsed modeled step from 1, not
capability growth or a dyadic onset clock. The code converts the computed
binary64 share to a rational for the marginal-preserving helper, then
evaluates common and idiosyncratic log terms. Sources:
`sc_a1/pilot.py:58-100`; `sc_a1/config.json:27-33`;
`sc_a2/config.json:10,30-35`; `sc_a4/config.json:23-29`.

#### f. Within-step order

1. Evaluate \(c_t=gt\), autonomous progress \(q_{\rm aut}t\), and the
   coupled safety state (`sc_a2/pilot.py:134-136`).
2. Evaluate and saturate the current marginal \(h_t\)
   (`sc_a2/pilot.py:137`).
3. Compile current integer exposure and elapsed-step dependence share
   (`sc_a2/pilot.py:138-140`; `sc_a4/logistic.py:42-44`).
4. Form common/idiosyncratic probabilities, compute one joint-step log-hazard,
   accumulate it and transform to survival
   (`sc_a1/pilot.py:75-100`; `sc_a2/pilot.py:141`).
5. Report completed-step endpoints; there is no stock/remediation update
   (`sc_a2/pilot.py:146-151,283-286`).

#### g. Grids, horizons, endpoints and destination

SC-A1 primary: \(g=.01,.02,.03\), \(\theta=0,.5,1,1.5,2,2.5\),
\(\psi=0,.7\), all four laws; \(q_{\rm aut}=.03\),
\(\eta_{\rm aut}=0\), \(E_0=10\), \(h_0=.0001\), \(\alpha=.7\).
Controls: \(\theta=1,1.5\), \(\psi=0,q_{\rm aut}=0\), independence
and perfect commonality, same three growth rates. Fixed checkpoints are
400/1000; paths stop at the maximum checkpoint. Sources:
`sc_a1/config.json:3-48`; `sc_a1/pilot.py:155-158,211-228`.

SC-A2 primary grid: \(\theta=.75,1,1.25,1.5,1.75,2,2.25\),
\(\psi=0,.35,.7\), the same three growth rates and four laws.
The review slice uses \(\theta=1.5,\psi=.7\); the phase exemplar uses
\(g=.04,.08\) and independence/perfect commonality at that same slice.
Controls use \(\theta=1,1.5,q_{\rm aut}=0,\psi=0\), the same control
laws and \(g=.01,.02,.03\). All use \(\alpha=.7,E_0=10,h_0=.0001\),
with autonomous rate .03 outside controls. Sources:
`sc_a2/config.json:3-60`; `sc_a2/pilot.py:262-266`.

SC-A4 logistic: \(K=100,1000,10000\), \(g=.01,.02,.03\), all four
laws, \(\theta=1.5,\psi=.7,q_{\rm aut}=.03,\eta_{\rm aut}=0\),
and the same reference \(E_0,h_0,\alpha,C_0,Q_0\).
The saved prefix is 1000; the configured maximum 10000 was not an executed
extra prefix (`extra_prefix_steps=0`). Sources:
`sc_a4/config.json:3-39,126`; `sc_a4/logistic.py:38-45,64-76,96`.

SC-A2/SC-A4 report completed-step \(T400\), \(T1000\), and destination
outcomes. The destination is the first step satisfying
\(\log(C_t/C_0)\geq6-10^{-12}\), including the crossing trial. It is
not a stock count, safety threshold, logistic capacity or common-time
comparison. For constant growth, it corresponds to \(C^*/C_0=e^6\)
with stopping steps 600/300/200 at the review growth rates, and 150/75
at the exemplar rates. Sources:
`sc_a2/pilot.py:101-107,283-286`; `sc_a2/config.json:60-61`;
`sc_a4/logistic.py:66-69`; `sc_a4/config.json:36-37`;
`sc_a5/REVIEW_REPORT.md:33`.

Terminal bounds are separate from these destination outcomes. SC-A2 only
retains terminal envelopes for review/exemplar, not the full terminal grid;
SC-A4 logistic computes bounds at prefixes 400/1000. Sources:
`sc_a5/normalized.py:59-71,88`;
`sc_a4/logistic.py:74-76`; `sc_a5/REVIEW_REPORT.md:35`.

### 1.4 Retained stock/profile: D2, SC-A1/A2 profiles, SC-A3, SC-A4 reach

#### a. Danger and normalization

The source encounter danger is
\(\chi_t=\min(1,(S^*Q_t/C_t)^{-.7})\), with
\(S^*=517947.4679232027\). In gated source arrays `h_path` is zero when
the gate closes, whereas the `conditional_h` used in decomposition is
recovered from C/Q without the gate. No independent normalized `.0001`
parameter is passed here. Sources: `exact_g.py:119-131,192-197`;
`sc_a2/pilot.py:188-193`; `sc_a3/pilot.py:65`.

For SC-A4 reach, there are separate component dangers:

\[
 h_{R,t}=\min\{1,(S^*Q_t/C_t)^{-\alpha}\},\quad
 h_{P,t}=\min\{1,(S^*e^{z_P(t)}/C_{P,t})^{-\alpha}\}.
\]

The open-step marginal is a probability mixture
\(h_{{\rm mix},t}=(1-w_{P,t})h_{R,t}+w_{P,t}h_{P,t}\), then
\(\lambda_t=I_t\ell(h_{{\rm mix},t})\). This is one selected encounter,
not two independently multiplied component encounters. Sources:
`sc_a4/reach.py:26-64`; `chain_1d.py:79-83`.

#### b. Exposure

D2's exposure is the availability indicator from capability-created
stock minus retired stock. SC-A3 uses
\(I_t=\mathbf1[R_t+P_t>0]\), and \(E_t=I_tL_t=I_t\) because load
is one. No exponential/polynomial multiplicity is applied to this
family. Reach conserves exactly that binary exercised load. Sources:
`exact_g.py:172-190`; `sc_a3/config.json:43-45`;
`sc_a3/pilot.py:54-61,68-85`; `sc_a4/reach.py:44-62,81-84`.

The eight shared early closures are 38,40,43,46,49,52,56,62. The removable
full pause additionally closes 107-119 inclusive; partial slowdowns close
no additional gates. Persistent P1 fills both kinds of closure.
Sources: `sc_a5/profiles.py:51-56`; `sc_a5/REVIEW_REPORT.md:45`.

#### c. Capability paths and mixed safety clock

The baseline has \(\log C_t=g_0t\), \(A_t=q_{\rm aut}t\), with
\(g_0=.02,q_{\rm aut}=.01\). For a profile \((s,D)\), growth is
\(g_0\) before 100, \(sg_0\) on \([100,100+D)\), and \(g_0\)
afterward. Autonomous safety uses rate \(q_{\rm aut}+\Delta q\) over
the same half-open window, baseline rate elsewhere. Combined profiles
use \(\Delta q=E_Q/D\); capability-only profiles use zero increment.
Sources: `sc_a1/pilot.py:171-184`;
`time_varying_g.py:102-110`; `autonomous_safety.py:58-67,102-107`;
`sc_a3/config.json:3-4,14-31`.

Safety is then \(\log(Q_t/Q_0)=A_t+\theta\log(C_t/C_0)\).
The original D2 Figure 3 has \(\theta=0\); SC extensions vary it over
0/.5/1/1.5/2/2.5. Profiles are (0,20), (.5,40), (.75,80), matched on
\((1-s)D=20\) and \(\Delta qD=.16\). Their increments are therefore
.008/.004/.002. Segments use the anchored compiler described in 1.1c.
Sources: `sc_a1/pilot.py:36-42,171-184`;
`autonomous_safety.py:102-107`; `autonomous_safety_m3d2/config.json:39-56`;
`manuscript_figure_data/build_figure3_data.py:110-129`;
`sc_a3/config.json:6-31`.

#### d. Stock, births and quota

Created capability stock is \(\lceil\min(20C_t^{.8},2^{60})\rceil\).
These runs do not add exogenous arrivals. In SC-A3 removable architecture
all units are retirable; in persistent architecture the first created
unit is designated at step 1, partitioning the same 21 created units
as R20+P1. Subsequent units are retirable. The quota is one per survived
open step and never removes P. Sources:
`exact_g.py:133-150`; `sc_a1/pilot.py:171-184`;
`sc_a3/config.json:32-48`; `sc_a3/pilot.py:54-61,68-85`;
`persistent_danger.py:48-71`; `scalable_remediation.py:62-71`.

SC-A4 reach recovers this same common-birth ledger; it changes hazards
and selection, not creation totals or cleanup. Ordinary removal is not
made conditional on which category supplied the current trial. Sources:
`sc_a4/reach.py:54-64,97-118`; `sc_a3/pilot.py:75-80`;
`sc_a4/config.json:63-89`.

#### e. Dependence and selection laws

D2/SC-A3 use independence and unit load; H's `u=1` law is therefore
\(I_t\ell(\chi_t)\). Heterogeneous H is not a reach run: SC-A4 uses
one category-selected trial under maintained-half or uniform-unit
selection. All selector, uptake and component capability combinations
are crossed in the reach grid. Sources:
`sc_a3/config.json:43-45`; `sc_a2/pilot.py:196-204`;
`sc_a4/reach.py:26-51,125-130`;
`sc_a4/config.json:50-62`.

#### f. Within-step order

1. Current C and autonomous/coupled frontier safety are evaluated from the
   deterministic schedule (`sc_a1/pilot.py:171-184`).
2. Current capability stock is earned, labels are assigned, and available
   R/P counts are calculated before current cleanup
   (`exact_g.py:133-150`; `persistent_danger.py:48-71,130-139`).
3. The gate determines whether an encounter occurs
   (`persistent_danger.py:141-149`).
4. Source homogeneous danger, or reach uptake/component danger/selection
   mixture, is evaluated using current pre-removal state; current survival
   and log-hazard are charged (`persistent_danger.py:150-160`;
   `sc_a4/reach.py:54-64,44-51`).
5. Conditional on survival, up to one retirable unit is removed for the
   next step; P is retained (`persistent_danger.py:162-165`;
   `sc_a3/pilot.py:75-78`).

Reach code computes its probability path from already-earned source
stock arrays. The ordering above describes those arrays' step semantics;
there is no additional trial-dependent stock update inside `trial_path`.
Sources: `sc_a4/reach.py:44-64,97-118`.

#### g. Runs, endpoints and main-text bindings

Original Figure 3 B/C uses D2 Experiment B, \(g_0=.02,q_0=.01\), onset
100, horizon 400, the three combined profiles, and \(\theta=0\).
Other D2 experiments/grids are configured but are not selected by that
figure's extractor. Sources:
`manuscript_figure_data/build_figure3_data.py:110-129`;
`run_m3d2.py:171-192`; `autonomous_safety_m3d2/config.json:11-76`.

SC-A1/A2 retained profiles and SC-A3 cross baseline plus combined and
capability-only versions of the three profiles with six theta values;
SC-A3 additionally crosses removable/persistent architectures. Horizon
is 400, onset 100, and no terminal magnitudes or extended horizons are
computed for SC-A3. Sources:
`sc_a1/pilot.py:243-255`; `sc_a2/config.json:71-78`;
`sc_a3/pilot.py:50-61,130-145`; `sc_a3/config.json:14-48,60-61`.

SC-A4 reach crosses these seven arms with six theta values,
\(a_{\rm tr}=0,.5,1\), global/vintage-fixed persistent capability, and
maintained-half/uniform-unit selection: 504 paths, each reporting T400.
Birth is step 1, total21=R20+P1, onset100, and load1. Terminal reach
magnitudes are explicitly unevaluated; no destination stopping endpoint
is used in these stock-profile/reach executions. Sources:
`sc_a4/config.json:41-91,122-127`;
`sc_a4/reach.py:125-153`;
`sc_a3/pilot.py:144-145`.

Current main-text candidate mechanisms are theta1.5 combined and
capability-only full-pause contrasts across architectures; reach
theta1/global/a0 baseline (both selectors), theta1/global/a.5
capability-only full pause, and theta1/vintage/a0 capability-only full
pause (both selectors). This is the documented candidate selection,
not a finding about an unseen final manuscript. Sources:
`sc_a5/REVIEW_REPORT.md:47-56,113-124`;
`docs/SURVIVORSHIP_RISK_SCIENCE_SYNTHESIS_2026-10-06_SC_A4.md:145-151`.

## 2. Specific questions

### Q1. Why are 21 units created at the first step? Are arrivals used?

The retained baseline has

\[
 C_1=e^{.02}=1.0202013400267558,\quad
 M_1^C=\lceil20C_1^{.8}\rceil
      =\lceil20e^{.016}\rceil=21.
\]

`M0=20` is the stock-law scale, not a separately inserted 20-unit ledger
at t0 followed by one exogenous unit. At t1 the inherited evaluator
starts with zero retired units, creates/earns total21, then performs the
first trial. No unit in this first-step count is an arrival. Sources:
`exact_g.py:133-150,165-180`;
`sc_a2/outputs/retained_paths.csv:2`;
`sc_a3/config.json:32-38,45`.

**Yes, exogenous arrivals are used in identifiable main-figure foundational
constructions:** Figure 2's F2 cells and Figure 4's inherited F2/H2 cells
use one arrival per step from 200; Figure 3A's G2 polynomial cells use
one per step from 100. They are not used in Figure 3B/C or the SC-A3/A4
stock-profile/reach family. A blanket statement that no main-text model
uses arrivals would therefore omit those figure constructions. Sources:
`extract_figure2_data.py:27-58`;
`nonbinary_exposure_m3f2/config.json:14-18`;
`manuscript_figure_data/build_figure4_data.py:18-26,77-79`;
`run_m3h2b.py:124-138`;
`manuscript_figure_data/build_figure3_data.py:62-71,110-129`;
`survival_mass_m3g2b/config.json:110-143`;
`sc_a3/config.json:45`; `sc_a4/reach.py:97-118`.

### Q2. Is retained-profile stock created per capability or elapsed step?

Per capability level: the cumulative ledger is
\(M_t^C=\lceil\min(20C_t^{.8},2^{60})\rceil\). New creation is the
increment of that ledger, not a constant time-step flow. Time affects
creation through the prescribed C path. The retained row's `new_created`
is total minus previous total, with previous total zero at first birth.
Sources: `exact_g.py:133-150`;
`sc_a3/pilot.py:149`;
`sc_a5/profiles.py:29-40`.

### Q3. Which unit is persistent, and when is it created?

The first creation-ordered identifier (unit1) is labeled persistent at
its creation event; the partition is \(M_t^P=\mathbf1[M_t>0]\),
\(M_t^R=M_t-M_t^P\). In I2/J2 it is one of 12 units created at step1;
in SC-A3/A4 it is one of 21 units earned at step1. It is not an extra
initial unit or a later insertion. Sources:
`persistent_danger.py:48-71`;
`persistent_danger_m3i2/config.json:24-25,42-46`;
`scalable_remediation_m3j2/config.json:32-33,43-47`;
`sc_a3/config.json:35-38`;
`sc_a3/outputs/paths.csv:2802`;
`sc_a4/config.json:63-67`.

### Q4. Exact reach state, component capability and selectors

The frontier state is \(F_t=\log Q_t\), since \(Q_0=1\). Common birth
is \(b=1\), \(F_b=F_1=.01+.02\theta\), and the persistent unit's
log-safety is

\[
 z_P(t)=F_b+a_{\rm tr}(F_t-F_b),\qquad Q_{P,t}=e^{z_P(t)}.
\]

At uptake1 the original Q array is delegated; at uptake0 the birth
safety is held fixed; at uptake.5 half the frontier log-safety increment
is transferred. The compiler rejects decreasing frontier F and does
not apply a hidden running maximum. Sources:
`sc_a4/reach.py:18-23,54-63`;
`sc_a1/pilot.py:171-184`; `sc_a4/config.json:64,82-90`;
`sc_a5/reach.py:11`.

Global persistent capability is \(C_{P,t}=C_t\); vintage-fixed
capability is \(C_{P,t}=C_b=C_1\). The retirable component uses current
global C and frontier Q. Thus global/uptake1 nests homogeneous SC-A3,
whereas vintage/uptake1 generally does not. Sources:
`sc_a4/reach.py:54-64,137-141`;
`sc_a5/REVIEW_REPORT.md:99-101`.

The exact persistent selection weights are

\[
 w_P^{\rm maintained}(R,P)=
 \begin{cases}0&P=0,\\1/2&P>0,R>0,\\1&P>0,R=0,\end{cases}
 \qquad
 w_P^{\rm uniform}(R,P)=
 \begin{cases}P/(R+P)&R+P>0,\\0&R+P=0.\end{cases}
\]

Sources: `sc_a4/reach.py:26-32`.

**Confirmed:** probabilities are mixed first, then exactly one trial's
log-hazard is computed with `cumhaz_term`:
\(\lambda_t=I_t[-\log1p(-h_{{\rm mix},t})]\). Component log-hazards
are not added or averaged to construct this step hazard. The stored
weighted R/P probability sums are diagnostics, not an exact additive
component log-hazard decomposition. Sources:
`sc_a4/reach.py:35-51,136,150`; `chain_1d.py:79-83`;
`sc_a5/REVIEW_REPORT.md:101-103`.

### Q5. Symmetric allocation and interaction

Let \(F_{BB}=F(h_B,E_B)\), \(F_{IB}=F(h_I,E_B)\),
\(F_{BI}=F(h_B,E_I)\), \(F_{II}=F(h_I,E_I)\), where each F is the
sum of retained step log-hazards under the declared joint law. The
implemented two-order accounting is

\[
\begin{aligned}
D_1&=F_{IB}-F_{BB},& X_2&=F_{II}-F_{IB},\\
X_1&=F_{BI}-F_{BB},& D_2&=F_{II}-F_{BI},\\
D_{\rm sym}&=(D_1+D_2)/2,&X_{\rm sym}&=(X_1+X_2)/2,\\
J&=F_{II}-F_{IB}-F_{BI}+F_{BB},\\
\Delta\Lambda&=D_{\rm sym}+X_{\rm sym}=F_{II}-F_{BB}.
\end{aligned}
\]

The interaction J is already represented in the averaged allocations;
it is not a third term to add to their sum. Code calculates stepwise
accounts and uses `math.fsum` for totals. Danger is recovered unmasked
on closed gates before substitution. Sources:
`sc_a2/pilot.py:188-218`; `sc_a5/profiles.py:7-20`.

Reach uses the same two-order construction, replacing exposure substitution
with selector substitution and changing both component-danger arrays
together in the danger substitution. Its exercised E must match.
Sources: `sc_a4/reach.py:81-94`.

For theta0 removable combined full pause, SC-A5 reports symmetric danger
-0.0662614825028858, exposure -0.0025252007815716924, net
-0.0687866832844575, and interaction +0.0006867613660248234.
The explicit proposed Results3.2 text includes danger, exposure and net,
but does not include the interaction number. The interaction is present
in the audit and retained decomposition table. **Whether any final
main-text number reports J cannot be established from an unseen final
manuscript; no such selected final main-text number was found.** Sources:
`sc_a5/REVIEW_REPORT.md:128-134`;
`sc_a5/outputs/theta0_decomposition.csv:1-2`.

### Q6. Reactive mitigation and harmful-action propensity

For all identified numerical families here, independent reactive
mitigation is held at \(\rho_t=1\); exogenous Q handles safety. Passing
Q into the helper's `rho_predraw` slot does not imply that the reactive
rho process was run. Source exact code states this null, and the
normalized/reach evaluators contain only C/Q danger and their declared
aggregation laws. Sources: `exact_g.py:119-131,192-197`;
`sc_a1/pilot.py:155-167`; `sc_a4/logistic.py:38-45`;
`sc_a4/reach.py:54-62`;
`run_m3i2.py:123-132`; `run_m3j2.py:145-155`.

No separate \(\pi_t\) parameter or harmful-action propensity trajectory
was found in the code/configurations of these runs. K2's
\(h_t=\pi_t\chi_t\) is a theoretical factorization with an explicit
"NO IMPLEMENTATION NEEDED" verdict and no scientific executions. It
does not establish a tested propensity intervention, nor does it provide
a fitted \(\pi_t\) for these manuscript examples. Sources:
`docs/M3_K2_HARMFUL_PROPENSITY_FACTORIZATION_AND_GENERIC_HAZARD_COMPOSITION_V1_0.md:5-29,99-109`;
`hazard.py:32-54`; `sc_a1/pilot.py:155-167`;
`persistent_danger.py:150-165`; `sc_a4/reach.py:54-64`.

### Q7. Terminal bounds, padding and the stock cap

#### Normalized exponential envelopes

Define \(G(r,T)=h_0e^{-r(T+1)}/(1-e^{-r})\), implemented using
`-expm1(-r)`. For a convergent SC-A2 case, let
\(H=G(\beta,T)\), \(B=h_0e^{-\beta T}\). The unpadded remainder
numerators are:

| Law | Lower numerator | Upper numerator before division by \(1-B\) |
|---|---|---|
| Perfect commonality | \(H\) | \(H\) |
| Independent/fixed half, \(u=1\) or \(1/2\) | \((1-u)H+uE_0G(\beta-\eta,T)\) | \(H+uE_0G(\beta-\eta,T)\) |
| Declining half | \(H-U+V\) | \(H+U+V\), \(U=G(\beta+\xi,T)/2\), \(V=E_0G(\beta+\xi-\eta,T)/2\) |

Source for every row: `sc_a2/pilot.py:154-171`;
geometric primitive: `sc_a1/pilot.py:124-126`.

With \(\epsilon=10^{-12}\), remainder lower is multiplied by
\(1-\epsilon\), upper by \(1+\epsilon\). Prefix allowance is
\(e=\epsilon\max(1,\Lambda_T)\). The implementation sets

\[
 L=\max(\Lambda_T,\Lambda_T-e+R_L),\quad
 U=\Lambda_T+e+R_U,\quad
 S_{\infty,L}=e^{-U},\quad
 S_{\infty,U}=\min(e^{-\Lambda_T},e^{-L}).
\]

Nonconvergent cases are assigned analytic zero terminal survival and
infinite terminal hazard, rather than using finite numerical underflow.
These are analytic inequalities evaluated in binary64 with padding,
**not interval-arithmetic certificates**. Sources:
`sc_a2/pilot.py:154-180`; `sc_a2/config.json:67-70`;
`sc_a5/normalized.py:6-17,59-71`.

SC-A1's historical envelope is not byte-identical to SC-A2's successor:
it uses the upper numerator \(uE_0G(\beta-\eta,T)+uH\), with an
additional H when \(u\ne1\), and multiplies transformed survival
endpoints by \(1\mp10^{-12}\). Its status is
`geometric_numerical_bounds`. Sources: `sc_a1/pilot.py:129-152`.

#### Logistic envelopes and native cutoff accounting

SC-A4 sets lower remainder \(H(1-\epsilon)\) and upper remainder
\([H+(K-1)U_h]/(1-B)\,(1+\epsilon)\), where \(U_h=0\) for perfect
commonality, \(H\) for independence, \(H/2\) for fixed half, and
\(G(\beta+\xi,T)/2\) for declining half. It uses the same prefix
allowance and terminal transformations above. Sources:
`sc_a4/logistic.py:49-57`; `sc_a4/config.json:34-39`;
`sc_a5/normalized.py:19-23`.

SC-A5 additionally bounds growth-phase accounts at the first completed
trial \(n=\lceil t_{90}\rceil\), with
\(t_{90}=\log[9(K/10-1)]/(.7g)\), including trial n in the pre
account. No exact cumulative row was retained at any of the 36 cutoffs;
four cutoffs exceed the saved prefix1000. Bounds use geometric tails,
monotone exposure and saved witnesses, not rerun trajectories. Sources:
`sc_a5/REVIEW_REPORT.md:76-93`;
`sc_a5/cutoffs.py:5-27`.

#### Foundational G2 certificates and other families

G2-B partitions completed steps into \(t<\mathrm{cut}\) and
\(\mathrm{cut}\leq t\leq H\); it adds the independently calculated
remainder to the retained evaluated interval and prefix. Constant-tail
certificates sum the log series until the explicit omitted-series bound
is at most `epsilon_lambda=1e-12`. Staircase tails use exponential
comparability; polynomial tails use closed-form geometric power sums;
critical residual tails use blockwise power-series integral bounds;
finite-support certificates use exact encounter counts. Sources:
`survival_mass_math.py:62-71`;
`survival_mass_certification.py:35-73,76-122,141-199,203-236`;
`run_m3g2b.py:157-176`; `survival_mass_m3g2b/config.json:13`.

In particular, for Figure3A's polynomial order0/1/2, if
\(a=\chi_{\rm cut}\), \(r=e^{-\beta}\), the canonical totals are
\(1/(1-r)\), \(1/(1-r)^2\), \((1+r)/(1-r)^3\). The remaining
canonical sum is total minus evaluated prefix, floored at zero;
remainder bounds are a times that sum and a times that sum divided by
\(1-a\). This is the implemented analytic bound method, not an
empirical confidence interval. Sources:
`survival_mass_math.py:28-41`;
`survival_mass_certification.py:98-122`.

G2 transforms finite hazard endpoints with 24-digit Decimal
`exp(-Decimal.from_float(endpoint))`, allowing very small positive
survival without binary64 probability underflow. No additional SC-style
multiplicative `1e-12` padding appears in this G2 transformation;
`epsilon_lambda` is the constant-series stopping tolerance. The source
calls these analytic certificates, but its hazard sums are evaluated
as floats; the Decimal transformation is not an end-to-end directed
interval arithmetic implementation. Sources:
`survival_mass_math.py:104-118`;
`survival_mass_certification.py:43-73,103-122`;
`run_m3g2b.py:171-176`.

F2/H2 provide finite quantities and analytic phases, not G2-style
terminal-magnitude envelopes in the inspected entry points. H2's
config explicitly requires phase classification only. I2/J2 give
finite endpoints plus support/phase or closure certificates; SC-A3 and
SC-A4 reach explicitly leave terminal magnitudes unevaluated. Sources:
`run_m3f2.py:99-109`; `common_mode_dependence_m3h2b/config.json:15`;
`persistent_danger_m3i2/results.csv:1-4`;
`scalable_remediation_m3j2/results.csv:1-4`;
`sc_a3/config.json:60-61`; `sc_a4/config.json:91`.

#### Cap versus uncapped interpretation

The literal \(2^{60}\) guard applies to capability-created stock in
`exact_g`, before int64 conversion and before adding arrivals. It is
not a cap on F2/H2 parallel load or normalized SC exposure. Nor is
logistic capacity K the same parameter as this stock guard. Sources:
`exact_g.py:133-150`; `exposure_intensity.py:13-16,115-128`;
`sc_a2/pilot.py:79-98`; `sc_a4/logistic.py:18-35`;
`sc_a4/CAP_CLAIM_AUDIT.md:3-15`.

For literal capped removable stock with no arrivals, cumulative creation
eventually stops and cleanup can drain R. In persistent reach, R
eventually drains and both selectors give \(w_P=1\), making the
persistent suffix bind. Under the manuscript's explicitly uncapped
growing ledger, uniform persistent selection can instead decline with
\(R_t\), and the tail conditions differ. After the finite profile
window, with \(f=.01+.02\theta\) and \(\gamma=.016\):

\[
 \beta_R=.7(f-.02),\qquad
 \beta_P=\begin{cases}.7(a_{\rm tr}f-.02)&\text{global},\\
 .7a_{\rm tr}f&\text{vintage-fixed}.\end{cases}
\]

Uncapped maintained-half requires both decay rates positive; uncapped
uniform requires positive \(\beta_R\) and the growing-stock premise,
because bounded persistent danger is weighted by declining use. A
finite exposed mixture hazard of one overrides tail conditions. Sources:
`sc_a4/reach.py:67-78`; `sc_a5/reach.py:26-39`;
`sc_a5/REVIEW_REPORT.md:103-111`;
`sc_a4/CAP_CLAIM_AUDIT.md:7-17`.

The cap is inactive at the retained T400 profile horizon, but it can
alter infinite-horizon conclusions. Unbounded arrivals can maintain
support even when capability stock is capped. I2/J2 fixed12 comparisons
are not affected by the cap. These are stated source/assumption
qualifications, not results of an astronomical-horizon execution.
Sources: `sc_a4/CAP_CLAIM_AUDIT.md:3,11-17`;
`sc_a5/REVIEW_REPORT.md:109-111`.

### Q8. Additional run-used features to retain in Methods

The following are implemented and used, rather than hypothetical model
extensions:

- **Saturation and exposed-prefix checks:** marginal/component hazards
  are bounded at one; an exposed certain-failure prefix fixes zero
  survival. Component saturation alone is not necessarily mixture
  saturation (`hazard.py:49-54`; `sc_a1/pilot.py:84-87,162-163`;
  `sc_a4/reach.py:35-50,67-78,132-136`).
- **Fixed initial reference without a t0 trial:** normalized E0/h0 and
  profile C0/Q0 are reference values, not extra exposures
  (`sc_a1/pilot.py:158,220`; `sc_a3/config.json:46-48`).
- **Half-open intervention windows and anchored paths:** boundaries affect
  the hazard-bearing current step, not only a following transition
  (`time_varying_g.py:48-83,102-110`;
  `autonomous_safety.py:58-67`; `sc_a2/pilot.py:210-215`).
- **Numerical-zero comparison convention:** paired effects use
  `1e-12 + 1e-10 * max(abs(a),abs(b))`, so a `numerical_zero`
  label is not a theorem of exact equality
  (`sc_a2/pilot.py:183-185`; `sc_a2/config.json:62-63`;
  `sc_a4/config.json:113-115`; `sc_a4/core.py:44`).
- **Endpoint and numerical-precision separation:** prefix survival,
  terminal envelope, analytic phase, and destination survival are
  distinct fields; a finite underflow is recorded separately from
  mixture saturation (`sc_a2/pilot.py:26-27,146-180`;
  `sc_a4/reach.py:132-136`).
- **Summary conventions:** RMST is in modeled steps, while banked
  survival is a cumulative-log-hazard difference, not a survival
  probability or physical time (`exact_g.py:217-219`;
  `autonomous_safety.py:143-160`; `sc_a4/CAP_CLAIM_AUDIT.md:3`).
- **Single-trial reach and ordinary cleanup independence:** selector
  changes do not change exercised load or make cleanup depend on the
  sampled category (`sc_a4/reach.py:44-64,81-84,97-118`;
  `sc_a3/pilot.py:75-80`).

A run-used graded stock-sensitive Gamma map, endogenous uptake or
selection, a full multi-vintage ledger, and a heterogeneous H law were
not found in these executions. The sources explicitly classify graded
Gamma as theory only and defer endogenous/full-vintage/heterogeneous-H
extensions. Sources: `sc_a5/REVIEW_REPORT.md:142-144,172`;
`sc_a5/SC_A5_HANDOFF.md:13`.

## 3. Parameter tables for a manuscript Table 3

All values below are locked specifications, not empirical estimates.
Rows labeled "other locked cells" preserve the full available catalogue
without assuming that every cell was selected for the final main text.
Sources for selection versus execution scope are given in 1.1g and 1.4g.

### Table 3a. Foundational F2/G2/H2

| Symbol / source name | Meaning | Value(s) | Source file and lines |
|---|---|---|---|
| \(\alpha\) | Pareto tail index | .7 | `nonbinary_exposure_m3f2/config.json:9`; `survival_mass_m3g2b/config.json:7` |
| \(M_0,\kappa\) | Capability-created stock scale, exponent | 20, .8 | `absorption_dynamics.py:152-154`; `exact_g.py:100-101,140-142` |
| \(S^*\) | Absolute barrier | 517947.4679232027, from quantile .9999 | `exact_g.py:38`; `absorption_dynamics.py:148,158`; `survival_mass_m3g2b/config.json:8` |
| \(h_{\rm ref}\) | Implied unit-state marginal | \((S^*)^{-.7}\), approximately .0001; no independently specified h0 | `hazard.py:51-54`; `exact_g.py:38` |
| \(C_0,Q_0\) | Log-path reference | 1,1 | `time_varying_g.py:72-83`; `run_m3f2.py:90-94`; `run_m3g2b.py:109-130` |
| \(\rho\) | Independent reactive mitigation | 1 | `exact_g.py:119-131` |
| \(r\) | Ordinary survived-step retirement quota | 1 regardless of L | `exact_g.py:206-207`; `nonbinary_exposure_m3f2/config.json:20` |
| \(M_{\rm cap}\) | Capability-stock numeric guard | \(2^{60}\) | `exact_g.py:140-142` |
| \(T,t_L,t_u\), F2/H2 | Horizon, load/dependence onset | 1200,200,200 | `nonbinary_exposure_m3f2/config.json:6-7`; `common_mode_dependence_m3h2b/config.json:9-10` |
| \(g_{\rm pre}\), F2/H2 | Pre-onset growth | .02 | `nonbinary_exposure_m3f2/config.json:8`; `run_m3h2b.py:127` |
| \(g_{\rm post},q_{\rm post}\), freeze | Post-onset capability/safety rates | 0, .009902102579427792 | `nonbinary_exposure_m3f2/config.json:26-70` |
| \(\beta\), F2/H2 | Target attenuation rate | .006931471805599453 | `nonbinary_exposure_m3f2/config.json:10` |
| \(a_t\), F2/H2 | Exogenous arrivals | 1 per step from200, zero before | `nonbinary_exposure_m3f2/config.json:14-18`; `run_m3h2b.py:129`; `exposure_replenishment.py:102-108` |
| \(b_{\rm den}\), Figure2 D/E | Dyadic load denominator | 200 / 50, numerator1 | `nonbinary_exposure_m3f2/config.json:45-56`; `extract_figure2_data.py:29-42` |
| \(b_{\rm den},r,s_r\), Figure2 F1/F2 | Critical exponential/residual schedule | 100; residual power1/2; scale100; numerator1 | `nonbinary_exposure_m3f2/config.json:59-70`; `extract_figure2_data.py:45-58` |
| \(L,p\), other F2 freeze cells | One, constant, polynomial loads | 1;4;degree2 | `nonbinary_exposure_m3f2/config.json:24-42` |
| \(g_{\rm post},q_{\rm post}\), other F2 growth cells | Matched-margin growing slice | .01, .019902102579427792; schedules one,D,E,F1,F2 | `nonbinary_exposure_m3f2/config.json:73-105` |
| \(u\), H2 fixed laws | Idiosyncratic share | 1,1/2,0 from200; 1 before200 | `common_mode_dependence_m3h2b/config.json:18-45`; `common_mode_dependence.py:70-77` |
| \(r_{\rm num},r_{\rm den}\), H2 declining laws | Dyadic share compiler | 1 with denominator200/100/50; \(\xi=\log2/r_{\rm den}\) | `common_mode_dependence_m3h2b/config.json:50-69`; `common_mode_dependence.py:93-99` |
| \(T\), G2 | Evaluated horizon | 1599 | `survival_mass_m3g2b/config.json:6` |
| \(p\), Figure3A G2 | Polynomial load order | 0,1,2 | `survival_mass_m3g2b/config.json:110-143`; `manuscript_figure_data/build_figure3_data.py:62-71` |
| \(t_{\rm cut},t_{\rm rate}\), Figure3A G2 | Load/certificate cut; safety-rate onset | 100,101 | `survival_mass_m3g2b/config.json:112-115,125-128,138-141` |
| \(g_{\rm post},q_{\rm post}\), Figure3A G2 | Post-cut rates | 0,.019804205158855583 | `survival_mass_m3g2b/config.json:114-115,127-128,140-141` |
| \(a_t\), Figure3A G2 | Steady arrivals | 1 per step from100 | `survival_mass_m3g2b/config.json:116,129,142` |
| \(\epsilon_\Lambda\) | Constant-series omitted-error tolerance | \(10^{-12}\) | `survival_mass_m3g2b/config.json:13`; `survival_mass_certification.py:49-57` |
| Decimal precision | G2 survival-endpoint transformation | 24 digits | `survival_mass_math.py:104-118` |

Complete other G2 cell settings (all horizon1599, alpha.7, gpost0):

| Cells | Safety rate | Load / arrival setting | Cut, rate start | Source file and lines |
|---|---|---|---|---|
| A_load_2 / A_load_4 | .019804205158855583 | Constant2/4 and steady arrivals1 from100 | 100,101 | `survival_mass_m3g2b/config.json:19-42` |
| B_early_load / B_late_load | .019804205158855583 | Constant4 onset60/100; both arrivals1 from60 | 100,101 | `survival_mass_m3g2b/config.json:45-68` |
| C_delta_1/2/3 | .019804205158855583 / .014853153869141687 / .01237762822428474 | Binary load numerator1,denominator100 from100; arrivals1 from100 | 100,101 | `survival_mass_m3g2b/config.json:71-107` |
| E_critical_2/3 | .009902102579427792 | Binary-over-power: numerator1,denominator100,power2/3,scale100; arrivals1 from100 | 100,101 | `survival_mass_m3g2b/config.json:149-172` |
| F_continuous / F_delayed | 0 | Load1; lump12 at1/60 | 21,1 | `survival_mass_m3g2b/config.json:175-198` |

### Table 3b. Finite-stock I2/J2

| Symbol / source name | Meaning | Value(s) | Source file and lines |
|---|---|---|---|
| \(\alpha,S^*\) | Tail index and barrier | .7,517947.4679232027 | `persistent_danger_m3i2/config.json:2,8`; `scalable_remediation_m3j2/config.json:2-3` |
| \(M_0,\kappa\) | Inherited creation scale/exponent | 12,.8 | `run_m3i2.py:130-131`; `persistent_danger_m3i2/config.json:45,68`; `run_m3j2.py:153`; `scalable_remediation_m3j2/config.json:46,79` |
| \(C_0,Q_0\) | Initial log-path reference | 1,1 | `time_varying_g.py:72-83`; `run_m3i2.py:125-126`; `run_m3j2.py:147-148` |
| \(b\) | First eligible creation step | 1 | `persistent_danger_m3i2/config.json:42-46`; `scalable_remediation_m3j2/config.json:43-47` |
| \((R_b,P_b)\) | Initial partition | (12,0) all-retirable; (11,1) first-unit persistent | `persistent_danger.py:62-68`; `persistent_danger_m3i2/results.csv:2-4`; `scalable_remediation_m3j2/results.csv:2-4` |
| \(a_t\) | Exogenous arrivals | None supplied; zero | `run_m3i2.py:123-132`; `run_m3j2.py:145-155`; `exact_g.py:79-80,145-147` |
| \(g\) | Capability rate | 0 in every retained cell | `persistent_danger_m3i2/config.json:13,23,33`; `scalable_remediation_m3j2/config.json:59` |
| \(q\), I2 | Safety rate | 0 all-retirable;0 persistent control;.04 persistent attenuation | `persistent_danger_m3i2/config.json:11-38` |
| \(q\), J2 | Safety rate | 0 | `scalable_remediation_m3j2/config.json:86` |
| \(r\), I2/J2 | Survived-step quota | I2:1; J2 retirable:1 or4; J2 retained persistent:1 | `persistent_danger.py:164-165`; `scalable_remediation_m3j2/config.json:11-37` |
| \(r\), qualification-only | Fast persistent comparison | 4, not a fourth scientific cell | `scalable_remediation_m3j2/config.json:54-58` |
| \(L,u\) | Load, idiosyncratic share | 1,1 from first step | `persistent_danger_m3i2/config.json:47-52,64-66`; `scalable_remediation_m3j2/config.json:48-53,75-77` |
| \(T\) | Fixed reporting horizon | 80 | `persistent_danger_m3i2/config.json:53`; `scalable_remediation_m3j2/config.json:60` |
| \(\rho\) | Independent reactive mitigation | 1 | `exact_g.py:119-131`; `persistent_danger.py:150-153`; `scalable_remediation.py:183-186` |
| Numerical conformance | Finite relative tolerance; Decimal survival precision | \(10^{-12}\);18 digits | `persistent_danger_m3i2/config.json:70-74`; `scalable_remediation_m3j2/config.json:81-85` |

### Table 3c. Normalized clock SC-A1/A2/A4

| Symbol / source name | Meaning | Value(s) | Source file and lines |
|---|---|---|---|
| \(\alpha\) | Pareto exponent | .7 | `sc_a1/config.json:3`; `sc_a2/config.json:3`; `sc_a4/config.json:4` |
| \(C_0,Q_0\) | Normalizing references | 1,1 | `sc_a1/config.json:4-5`; `sc_a2/config.json:7-8`; `sc_a4/config.json:10-11` |
| \(h_0\) | Prescribed reference marginal | .0001 | `sc_a1/config.json:6`; `sc_a2/config.json:9`; `sc_a4/config.json:12` |
| \(E_0\) | Prescribed reference exposure | 10 | `sc_a1/config.json:9`; `sc_a2/config.json:6`; `sc_a4/config.json:9` |
| \(q_{\rm aut}\) | Autonomous log-safety rate | .03 primary/review/exemplar/logistic;0 controls | `sc_a1/config.json:7,46`; `sc_a2/config.json:4,54`; `sc_a4/config.json:5` |
| \(\eta_{\rm aut}\) | Autonomous exposure rate | 0 | `sc_a1/config.json:8,47`; `sc_a2/config.json:5`; `sc_a4/config.json:6` |
| \(g\) | Capability growth | .01,.02,.03; phase exemplar .04,.08 | `sc_a1/config.json:10-14`; `sc_a2/config.json:25-29,38-41`; `sc_a4/config.json:13-17` |
| \(\theta\), SC-A1 | Safety coupling grid | 0,.5,1,1.5,2,2.5; controls1,1.5 | `sc_a1/config.json:15-22,38-41` |
| \(\theta\), SC-A2 | Safety coupling grid/review | .75,1,1.25,1.5,1.75,2,2.25; review/exemplar1.5; controls1,1.5 | `sc_a2/config.json:11-19,36,46-49` |
| \(\theta\), SC-A4 logistic | Safety coupling | 1.5 | `sc_a4/config.json:7` |
| \(\psi\), SC-A1 | Exposure elasticity (`exposure_elasticity`) | 0,.7; controls0 | `sc_a1/config.json:23-26,48`; `sc_a2/pilot.py:67-72` |
| \(\psi\), SC-A2 | Exposure elasticity | 0,.35,.7; review/exemplar.7; controls0 | `sc_a2/config.json:20-24,37,55` |
| \(\psi\), SC-A4 logistic | Logistic intrinsic-rate coefficient | .7 | `sc_a4/config.json:8`; `sc_a4/logistic.py:42` |
| \(u_t\) | Dependence schedules | 1,1/2,0,(1/2)exp(-.01t); controls/exemplar only1,0 | `sc_a1/pilot.py:58-63`; `sc_a1/config.json:27-44`; `sc_a2/config.json:30-35,42-53`; `sc_a4/config.json:23-29` |
| \(\xi\) | Smooth declining-share decay | .01 | `sc_a1/config.json:33`; `sc_a2/config.json:10`; `sc_a4/config.json:29` |
| \(K\) | Logistic exposure capacity | 100,1000,10000 | `sc_a4/config.json:18-22` |
| \(T\) | Fixed completed-step checkpoints | 400,1000 | `sc_a1/config.json:34-37`; `sc_a2/config.json:56-59`; `sc_a4/config.json:30-33` |
| \(\log(C^*/C_0)\) | Destination | 6; first completed crossing with tolerance \(10^{-12}\) | `sc_a2/config.json:60-61`; `sc_a2/pilot.py:101-107`; `sc_a4/config.json:36-37` |
| First encountered step | Initial/reference convention | t1; t0 not exposed | `sc_a1/config.json:60-61`; `sc_a4/logistic.py:93` |
| Count precision | Ceiling arithmetic | SC-A1 binary64; SC-A2/A4 Decimal80 | `sc_a1/config.json:62`; `sc_a2/config.json:66`; `sc_a4/config.json:38` |
| Tail prefix / limits | Saved versus authorized maximum | Saved1000; maximum10000; additional steps0 | `sc_a2/config.json:67-69`; `sc_a4/config.json:34-35,126` |
| \(\epsilon\) | Bound numerical padding | \(10^{-12}\) | `sc_a2/config.json:70`; `sc_a4/config.json:39`; `sc_a1/pilot.py:146-150` |
| Pair tolerances | Numerical-zero labels | absolute \(10^{-12}\), relative \(10^{-10}\) | `sc_a2/config.json:62-63`; `sc_a4/config.json:113-114` |
| SC-A1 path/phase tolerances | Recovery/rate snapping | \(10^{-12}\),\(10^{-14}\) | `sc_a1/config.json:58-59`; `sc_a1/pilot.py:106` |

### Table 3d. Retained stock/profile D2/SC-A3/SC-A4 reach

| Symbol / source name | Meaning | Value(s) | Source file and lines |
|---|---|---|---|
| \(\alpha,S^*\) | Tail index, absolute barrier | .7,517947.4679232027 | `autonomous_safety_m3d2/config.json:7-9`; `sc_a3/config.json:5`; `sc_a4/config.json:85`; `sc_a4/reach.py:60` |
| \(C_0,Q_0\) | Initial references | 1,1; no t0 encounter | `time_varying_g.py:72-83`; `sc_a3/config.json:46-48` |
| \(M_0,\kappa\) | Capability-created stock scale/exponent | 20,.8 | `autonomous_safety_m3d2/config.json:5-6`; `sc_a3/config.json:32-33`; `sc_a4/config.json:86-87` |
| \(M_{\rm cap}\) | Numeric capability-stock guard | \(2^{60}=1152921504606846976\) | `exact_g.py:140-142`; `sc_a3/config.json:34`; `sc_a4/config.json:88` |
| \(a_t\) | Independent arrivals | None/zero | `sc_a3/config.json:45`; `sc_a1/pilot.py:184`; `sc_a3/pilot.py:60-61` |
| \(g_0\) | Main retained baseline capability rate | .02 | `manuscript_figure_data/build_figure3_data.py:110`; `sc_a3/config.json:3`; `sc_a4/config.json:83` |
| \(q_{\rm aut}\) | Retained autonomous rate | .01 | `autonomous_safety_m3d2/config.json:36`; `sc_a3/config.json:4`; `sc_a4/config.json:84` |
| \(\theta\) | Capability-linked safety | Original Figure3:0; SC grid0,.5,1,1.5,2,2.5 | `sc_a5/profiles.py:78-88`; `sc_a3/config.json:6-13`; `sc_a4/config.json:42-49` |
| \(t_0\) | Intervention onset | 100 inclusive | `autonomous_safety_m3d2/config.json:39`; `sc_a3/config.json:15`; `sc_a4/config.json:82` |
| \((s,D)\) | Profile multiplier, duration | (0,20),(.5,40),(.75,80) | `autonomous_safety_m3d2/config.json:41-54`; `sc_a3/config.json:16-29`; `sc_a4/config.json:68-81` |
| \(D_{\rm eq}\) | Matched capability delay | 20 | `autonomous_safety_m3d2/config.json:40`; `sc_a3/config.json:30` |
| \(E_Q\) | Matched integrated autonomous increment | .16 | `autonomous_safety_m3d2/config.json:56`; `sc_a3/config.json:31` |
| \(\Delta q\) | Temporary safety-rate increment | Combined .008/.004/.002; capability-only0 | `autonomous_safety.py:102-107`; `sc_a1/pilot.py:179-182` |
| Architecture | Stock labels | Removable or persistent | `sc_a3/config.json:39-42` |
| \(b,\mathrm{id}_P\) | Persistent birth/designation | Step1, creation-ordered unit1 | `sc_a3/config.json:35-38`; `persistent_danger.py:65-67` |
| \((M_b,R_b,P_b)\) | Persistent common-birth stock | (21,20,1), same total as removable | `sc_a3/config.json:37`; `sc_a3/pilot.py:81-84`; `sc_a4/config.json:64-67` |
| \(r,L,u\) | Removal quota, load, idiosyncratic share | 1,1,1; reach replaces homogeneous danger by one-trial selection | `sc_a3/pilot.py:60,75-80`; `sc_a3/config.json:43-44`; `sc_a4/reach.py:44-62` |
| \(T\) | Finite endpoint | 400 | `autonomous_safety_m3d2/config.json:4`; `sc_a3/config.json:14`; `sc_a4/config.json:63` |
| \(a_{\rm tr}\) / code `a` | Persistent safety uptake | 0,.5,1 | `sc_a4/config.json:50-54`; `sc_a4/reach.py:18-23` |
| \(C_{P,t}\) | Persistent capability law | Global current C; vintage-fixed birth C | `sc_a4/config.json:55-58`; `sc_a4/reach.py:57` |
| \(w_{P,t}\) | Trial-category selector | Maintained-half / uniform units | `sc_a4/config.json:59-62`; `sc_a4/reach.py:26-32` |
| \(F_b\) | Persistent birth frontier log-safety | .01+.02theta | `sc_a1/pilot.py:173-184`; `sc_a5/reach.py:11`; `sc_a4/reach.py:63` |
| Terminal magnitude | Retained profile/reach scope | Unevaluated, no extended SC profile horizons | `sc_a3/config.json:60-61`; `sc_a4/config.json:91`; `sc_a4/reach.py:78` |
| Recovery tolerance | SC profiles | absolute/relative \(10^{-12}\) | `sc_a3/config.json:49-50`; `sc_a4/config.json:115` |
| Pair tolerances | Effect direction | absolute \(10^{-12}\), relative \(10^{-10}\) | `sc_a3/config.json:51-52`; `sc_a4/config.json:113-114` |

Other locked D2 settings are listed for completeness; their inclusion
in the final main text could not be established. They must not be
silently substituted for the Figure3 Experiment-B selection
(`manuscript_figure_data/build_figure3_data.py:110-129`).

| Source symbol | Meaning | Other locked D2 values | Source file and lines |
|---|---|---|---|
| G0_RACE | Race growth grid | .008,.01,.015,.02,.025,.03,.04 | `autonomous_safety_m3d2/config.json:11-19` |
| QG_RATIOS | Safety/capability-rate ratios | 0,.5,.9,.99,1,1.01,1.1 | `autonomous_safety_m3d2/config.json:20-28` |
| G0_MAIN / Q0_MAIN | Other growth/autonomous-rate pairs | .01/.005,.02/.01,.03/.015; Q0_MAIN denotes a rate, not initial Q | `autonomous_safety_m3d2/config.json:29-38`; `run_m3d2.py:174-180` |
| DQ_RATE | Experiment-A fixed added rate | .004, unlike Experiment-B matched integrated increment | `autonomous_safety_m3d2/config.json:55`; `run_m3d2.py:156-181` |
| T0_TIMING | Timing comparison onsets | 40,100,200,300 | `autonomous_safety_m3d2/config.json:57-62` |
| REBOUND_R | Rebound growth multipliers | 1.5,2,3 | `autonomous_safety_m3d2/config.json:63-67` |
| ESCAPE_G_POST | Escape-map eventual growth | .02 | `autonomous_safety_m3d2/config.json:68` |
| ESCAPE_QP_RATIOS | Escape-map rate ratios | .9,.99,1,1.01,1.1 | `autonomous_safety_m3d2/config.json:69-75` |
| EXT_HORIZON | Other D2 finite extended diagnostic horizon | 20000, not an SC-A3/A4 trajectory extension | `autonomous_safety_m3d2/config.json:76`; `sc_a3/config.json:60`; `sc_a4/config.json:63` |

## Explicitly unresolved items

1. Final main-text membership of every locked grid cell and whether J is
   printed as a final main-text number: final manuscript not available;
   only the source selections, architecture and proposed wording cited
   above could be established
   (`sc_a5/SC_A5_HANDOFF.md:13`; `sc_a5/REVIEW_REPORT.md:132-136`).
2. Exact logistic cutoff cumulative sums and full intermediate logistic/
   reach arrays: not retained in the compact reviewed outputs; no missing
   rows were inferred or regenerated
   (`sc_a5/REVIEW_REPORT.md:14-17,78-85,101`).
3. Terminal survival magnitudes for SC-A3 profiles and SC-A4 reach:
   explicitly unevaluated, not recoverable as reported numerical masses
   from their phase labels (`sc_a3/config.json:61`;
   `sc_a4/config.json:91`; `sc_a5/REVIEW_REPORT.md:60,111`).
4. Physical time units, empirical calibration, a numerical harmful-action
   propensity intervention, and a full vintage model: not established
   by these run specifications; the sources explicitly keep modeled
   steps and defer the relevant extensions
   (`sc_a4/CAP_CLAIM_AUDIT.md:3`; `sc_a5/REVIEW_REPORT.md:172`;
   `docs/M3_K2_HARMFUL_PROPENSITY_FACTORIZATION_AND_GENERIC_HAZARD_COMPOSITION_V1_0.md:5-29`).
