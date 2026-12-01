# SC-A1 safety clock theory

Exploratory mathematical composition and retained-profile contrasts; no canonical claim promotion. All clocks below are modeled-step indices under K3A, not calibrated physical time.

## Normalization, exact nesting and Pareto law

Write a_t^safety for accumulated autonomous log safety (the implementation uses autonomous_log_safety). It retains source segment anchoring, baseline progress and the extra intervention increments. It is distinct from the H idiosyncratic log-hazard account. Set x_t=log(C_t/C0), y_t=log(Q_t/Q0)=a_t^safety+theta*x_t, theta>=0. Theta is an elasticity, with no upper bound of1. At theta0, y_t=a_t^safety exactly. Delegating the original path/evaluator proves recovery without a stochastic draw or an altered stock recursion. At theta1 with nonzero autonomous progress, y_t=a_t^safety+x_t: this still has an autonomous clock. Only a_t^safety=0 gives purely capability-indexed safety.

For fixed barrier and the Pareto consequence tail, conditional encounter hazard is

h_t=min(1,h0*exp[-alpha*(a_t^safety+(theta-1)*x_t)]).

This follows from B_t=log(barrier*Q_t/C_t), h=exp(-alpha*B) on B>0. Calibration barrier=h0^(-1/alpha), C0=Q0=1, gives the shared initial h0 before the first update. Saturation is exact, not a small-h approximation.

If x_t=gt and a_t^safety=q_aut*t, the unsaturated slope is beta=alpha*[q_aut+(theta-1)g]. The new exposure family E_t=ceil(E0*exp[eta_aut*t+kappa*x_t]) has eta=eta_aut+kappa*g when eta>=0, as in every executed case. Counts remain positive. If eta<0, the integer ceiling eventually makes E=1; its effective asymptotic rate is0, not the negative exponent. This qualification prevents misuse outside the pilot. The new kappa does not denote the retained opportunity-creation elasticity.

## Two-account H derivation and support

For E>0, c=(1-u)h and p=uh/[1-(1-u)h] preserve c+(1-c)p=h. Aggregate conditional survival is (1-c)*(1-p)^E; therefore

lambda=ell(c)+E*ell(p), ell(z)=-log(1-z).

For E=0, lambda=0 even if a stored hazard is1. All summability conclusions below exclude any earlier exposed saturated step; one such step already sets S_infinity=0. They assume positive exposure on every sufficiently late modeled step, h0>0, and the frozen conditional joint law. Other support sets require sums restricted to their exposed steps; sparse or eventual zero support can change conclusions. Cross-step survival multiplies conditional probabilities and does not assume unconditional temporal independence.

For h approaching0, ell(c) is comparable to (1-u)h and ell(p) to uh. More precisely, on the tail h<=rho<1,

(1-u)h+Euh <= lambda <= h/(1-h)*(1+Eu).

The upper bound uses ell(c)<=c/(1-c)<=h/(1-h) and ell(p)<=p/(1-p)=uh/(1-h). Unused accounts can be dropped when u=0/1. Thus both nonnegative account sums must converge; one cannot cancel the other.

Assume pure two-sided exponential comparability h~exp(-beta*t), E~exp(eta*t), beta>0, eta>=0. Independence u1 gives lambda=E*ell(h), so regular convergence iff beta-eta>0. A fixed positive idiosyncratic share gives the same condition; it also covers any eventually bounded-below u in the usual comparable setting. Perfect commonality u0 gives lambda=ell(h), independent of positive multiplicity, so convergence iff beta>0. Closing support still removes risk and must not be ignored.

For u~exp(-xi*t), xi>0, the common account is comparable to h and the idiosyncratic account to Euh. Complete regular convergence therefore requires both beta>0 and beta+xi-eta>0. The beta0 witness with eta0,xi.01 has converging idiosyncratic account but a nondecaying common account: complete hazard diverges. This independently audits the premise often omitted when quoting only beta+xi>eta.

At exact rate equality, strict two-sided pure exponential comparability gives nonsummable constant-order terms. Rate-only equality does not: h or E or u may contain polynomial/logarithmic residuals, oscillations or sparse support. No equality theorem for arbitrary sequences is earned. The executed pure exponential/ceiling family has bounded rounding residuals, so its equalities diverge. If beta0, constant h>0 on persistent support forces divergence for all prompt dependence cases. If beta<0, the Pareto tail eventually saturates at h1 and an exposed saturated step gives infinite hazard. A rising/constant hazard may converge only through sufficiently curtailed support; the positive-support exponential pilot does not supply that mechanism. No phase is fitted from 400 or1000 plotted steps.

## Growth derivatives and the opposing-margin interval

m_id=alpha*q_aut-eta_aut+[alpha*(theta-1)-kappa]*g.

Holding alpha,theta,q_aut,eta_aut,kappa fixed, dm_id/dg=alpha*(theta-1)-kappa. Faster development improves this margin iff alpha*(theta-1)>kappa; equality is a margin null. The perfect-common derivative is d beta/dg=alpha*(theta-1), positive iff theta>1. With declining u and fixed modeled-time xi, the common derivative is the same and the idiosyncratic derivative remains alpha*(theta-1)-kappa. Improving either alone is insufficient unless both margins become positive. If xi depends on capability/g, dxi/dg enters the second derivative; no such parameter is implemented.

For alpha>0,kappa>0, opposing signs occupy 1<theta<1+kappa/alpha. The interval is empty if kappa0. For alpha=kappa=.7 it is (1,2), including primary theta1.5. This compares rates: it does not itself imply a finite policy ordering, a phase crossing, or an optimal growth rate. At theta2 the independent margin is .021 for every primary g, while at theta1 common margin is .021 for every g. Theta2 is a derivative boundary, not beta=eta.

## Exact finite pointwise comparisons

Hold autonomous safety, exposure, dependence, barrier and initial state fixed. For two capabilities with x_fast>=x_slow, on the unsaturated tail h_fast/h_slow=exp[alpha*(1-theta)*(x_fast-x_slow)]. Below theta1, higher capability weakly raises hazard; at theta1 it leaves hazard unchanged; above theta1 it weakly lowers it. Saturation can flatten strict inequalities. The H aggregate law is increasing in h at fixed E,u, so a pointwise encounter ordering carries to lambda,Lambda,S and RMST on the same grid. It need not hold when intervention profiles cross in capability or have different autonomous safety schedules.

With capability-linked exposure, E_fast>=E_slow for kappa>=0, which competes with decreasing h when theta>1. The exact independent comparison is E_fast*ell(h_fast) versus E_slow*ell(h_slow), including ceilings, not a derivative of m_id. Perfect commonality removes positive-count multiplicity, but support persists. For fixed partial/smooth u use the full two-account law. At alpha*(theta-1)=kappa the leading E*h scale is unchanged; nonlinear log hazards and the integer ceiling still need not yield an exact finite null. A rate margin is not a total-risk score.

The q_aut0 control tests state-indexed danger on a fixed encounter clock. At theta1 encounter danger is exactly constant in C/g; at theta1.5 it declines with C and faster growth lowers finite cumulative hazard. The discrete control illustrates these mechanisms; it does not reproduce a continuous-state endogenous planner theorem.

## Retained profile algebra

Relative to the source baseline, a matched temporary intervention leaves Delta logC=-g0*D_eq and Delta autonomous_log_safety=E_Q. Hence

Delta(logQ-logC)=(1-theta)*g0*D_eq+E_Q.

For original g0.02,D_eq20,E_Q.16 this is .56-.4*theta: .56,.36,.16,-.04,-.24,-.44 across the frozen theta grid. Theta1 removes the capability-restraint component while preserving .16 autonomous investment. The combined post-window buffer changes sign at theta1.4, not theta1. Within a window Delta buffer=(1-theta)*g0*(1-s)*elapsed+dq*elapsed with dq=.16/D and D_eq=(1-s)D. Thus the three combined profiles have buffer increments proportional to the same .56-.4*theta divided by their duration. This fact concerns buffer paths; source gate/retirement can independently affect hazard.

For capability-only arms E_Q0: the buffer is .4*(1-theta). At theta1, encounter hazard matches the baseline, while E can still change because C changes stock creation. Any complete risk null must verify the exposure path. These are new arms, with baseline autonomous q.01 retained, not replacements for Figure3.

Matched logC/logQ and current hazard suffixes start at179 inclusive under the original anchored indexing. Equal future hazards preserve a survival ratio and the cumulative-hazard difference, not a fixed absolute survival gap. Source initial state is t0; schedules update from1, with interventions on [100,100+D). Amendment01 governs raw-level tolerance; theta0 direct-path delegation is bitwise exact.

## Bounded primary-paper comparison

The January5,2026 [Trammell–Aschenbrenner paper](https://philiptrammell.com/static/Existential_Risk_and_Growth.pdf) was inspected as a downloaded PDF and local full-text extraction. Printed pp.5–7 (§2.2) compare speed along a state path. Pages8–9 (§2.3) add accumulating stock; footnote14 on p.9 explicitly permits negative accrual and warns of ambiguous acceleration effects. Pages9–13 (§3) add transition hazard with growth-rate elasticity; this is not our fixed-marginal H joint law. Page14 opens §4 with independently improving policy and already demonstrates that autonomous safety can favour stagnation; the rest of §4 endogenizes policy. Our fixed theta model does not nest that planner at theta1. Its autonomous/capability distinction is not absent from this paper. Constant unsaturated rates give a monotone or flat hazard; a Kuznets hump needs changing elasticity, other rates, exposure or additional mechanisms. This pilot implements none of those richer mechanisms.

## Claims earned by derivation; evidence reserved for execution

The coupling beta, derivative signs, opposing-margin interval, two-account conditions and matched-profile buffer are compositions of established Pareto/survival/H mathematics with the proposed coupling. This is not a claim of literature novelty. New executed evidence can establish only the frozen case/profile contrasts, baseline recovery and numerical conformance. Exact heterogeneous safety reach, empirical elasticities, universal acceleration/slowdown rankings, endogenous policy, Kuznets dynamics and journal suitability remain unearned. No manuscript or canonical claim-ledger edit is authorized here.
