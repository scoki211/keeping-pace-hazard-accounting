# SC-A4 theory: saturation, exercised reach and graded support

## Logistic exposure and the independent margin

Use the SC-A2 normalized hazard h_t=min(1,h0 exp[-beta*t]), beta=alpha[q_aut+(theta-1)g]. The36 new paths have beta=.021+.35g>0 and h0=.0001;none has an exposed saturated prefix. Real exposure e(t)=K/[1+(K/E0-1)e^{-rt}],r=psi*g,E=ceil(e),E0=10. e(0)=10,e'(t)/e(t)=r[1-e(t)/K];initial log slope is r(1-10/K),whereas the exponential control's is r. Intrinsic r matching therefore does not match initial realized exposure slope. Integer E is monotone,positive,bounded by K and ultimately equals K (even though real e(t)<K at every finite t). Thus eta_infinity=0.

For retained H,c=(1-u)h,p=uh/(1-c),lambda=ell(c)+Eell(p) on positive exposure. Since E>=1,lambda>=ell(h)>=h. Also lambda<=[(1-u)h+Euh]/(1-h). For a tail afterT,monotone h and E<=K give

sum h <= remainder <= [sum h+(K-1)sum(uh)]/(1-h_T).

The geometric sums are h0 exp[-beta(T+1)]/[-expm1(-beta)],and for declining u=.5exp(-xi*t) the second uses rate beta+xi. Constant u merely scales the first sum. All rates here are positive. Binary64 padding is a numerical evaluation envelope,not interval certification. Bounds plus finite prefix give terminal Lambda/S intervals,intersecting displayed S upper with S_T. Only disjoint intervals establish terminal ordering. Perfect commonality u0 ignores multiplicity and must reproduce the exponential controls exactly.

All36 logistic paths converge;dependence can still alter finite/terminal magnitude without creating a phase reversal in this family. Whether higher g improves magnitude at each K/endpoint is an empirical-in-model outcome. No logistic capacity is chosen to obtain a reversal and no tail prefix grows adaptively.

For a generic regular independent race,beta(g)-eta(g) improves with g iff partial beta/partial g>partial eta/partial g. Perfect commonality's decay account still requires beta>0 and its rate derivative is partial beta/partial g. A fixed positive idiosyncratic share requires beta-eta>0;declining share requires beta>0 AND beta+xi-eta>0. If xi is time-indexed and fixed in the comparison,partial xi/partial g=0;at a fixed capability coordinate it becomes xi/g and must not be silently held fixed. Under logistic exposure,eta_infinity0,so the terminal margin is beta,but finite risk depends on the entire approach to capacity. Margin derivatives are not finite Lambda derivatives. At rate equality,pure exponential comparability leaves nondecaying terms;rate-only equalities require residual factors/support analysis.

## Birth and deployed safety: an earned trajectory

SC-A3's persistent identifier is born at b1 among21 earned created units. Initial removable allocation20,P1;later units remain removable. No release-cohort programme is introduced. The stock/opportunity units are abstract. Retained unit cleanup and cap-before-partition act on stock independently of the new hazard law. C/Q,creation,retired/R/P/E paths remain identical to matched SC-A3 persistent profiles;selection/transfer never retires a unit.

Let F_t=log(Q_t/Q0),Q0=1,and initialize zP(b)=F_b. For a0/.5/1,use zP(t)=F_b+a(F_t-F_b). Source F is nondecreasing for all authorized profiles;the adapter rejects decreasing F inputs and applies no irreversible maximum. a0 freezes birth safety,not zero safety;every matched intervention shares the same birth antecedent. a1 recovers F exactly. Global persistent capability CP=C_t versus vintage-fixed CP=C_b are distinct hypotheses. Persistent danger is hP=min(1,(B Q0 exp(zP)/CP)^(-alpha));removable danger hR uses the frontier C/Q source law. Conditional h remains defined even when source support would be closed.

## Exactly one trial and explicit opportunity selection

For open unit-load steps choose a category then draw catastrophe conditional on that category. Maintained selection assigns wP=.5 when both R/P exist,1 if only P,0 if only R. Uniform selection assigns wP=P/(R+P). Both are0 on empty support;no trial occurs then. Category choices and one-trial outcomes follow the specified conditional law afresh at each exercised step. They do not add a second persistent trial to a removable trial.

h_mix=wP*hP+(1-wP)*hR,
lambda=ell(h_mix)=-log1p(-h_mix).

ell(h_mix) is generally NOT wP*ell(hP)+(1-wP)*ell(hR),and not an independent sum of two log-hazards. wP is a selection probability,not a fractional encounter count. Group subdivisions preserve category selection mass and total trial load. When hP=hR,the mixture exactly collapses to source h under either selector;global CP,a1 is SC-A3's exact recovery. Vintage CP,a1 is a separate state law.

Finite source stock/exposure is reused. Compare each intervention with its own theta/a/CP/selector baseline,plus its homogeneous SC-A3 delta. Four mechanical substitutions of the hazard pair(hR,hP) and selection w yield ordered/symmetric danger versus selection attribution. Such cross-substitutions are diagnostics,not necessarily feasible policies. There is no exposure allocation effect from transfer:total E stays1 on these persistent paths. A fixed hP can nevertheless have changing risk contribution when stock changes its selection weight;conditional-hazard invariance is not finite-risk invariance.

## Mixture tail: all binding clocks,not just frontier beta

With nonnegative weighted probability accounts A_R=(1-wP)hR,A_P=wP*hP,h_mix=A_R+A_P. On a tail with h_mix<=rho<1,

h_mix<=ell(h_mix)<=h_mix/(1-rho).

Therefore aggregate summability is equivalent to summability of BOTH weighted probability accounts. Divergence of either account already forces divergence through the lower bound. This comparison is not an exact log-account decomposition. Every finite exposed h_mix1 forces S infinity0;component hP1 alone need not,because hR<1 and wP<1 can leave the mixture strictly below1. A finite-prefix saturation overrides any convergent suffix. Numerical underflow is a separate representation fact.

After finite profiles,g=.02,f=dF/dt=.01+theta*.02. Frontier betaR=alpha(f-g)=.014theta-.007. Persistent global betaP=alpha(a*f-g);vintage betaP=alpha*a*f. These candidates apply to unsaturated conditional hazards;negative rate eventually saturates hP at1,zero gives a positive constant tail. Temporary windows return to the same slopes but change amplitudes and R-dependent selection. No tail magnitude/horizon extension is performed.

Under the explicitly uncapped stock law,R_t~20 exp(KAPPA*g*t+constant),because unit cleanup is at most linear. Maintained selection then has both weights.5 eventually. It requires betaR>0 AND betaP>0 for positive terminal survival in this regular family,plus no finite h_mix1. Thus **vintage-fixed,a0 constant hP with indefinitely maintained positive exposure share forces S infinity0**,regardless of subsequent frontier improvement. Its scope is the maintained share;stock persistence alone is insufficient.

Uniform uncapped selection instead has wP~exp(-gamma*t),gamma=KAPPA*g=.016>0. If betaP>0,the persistent weighted account decays at gamma+betaP. If betaP<=0,hP is eventually constant or capped at1,so the effective conditional exponent is0 and the weighted account still decays at gamma. In these cases it always converges. The removable account has weight tending1 and requires betaR>0. Thus uniform uncapped selection can give positive terminal survival at theta>.5 even for vintage,a0 or global,a0. At theta0/.5 the frontier removable account diverges;selection dilution does not rescue it. A pre-saturation increasing hP rate must not be extrapolated indefinitely past its probability cap.

For literal capped stock,R eventually drains while P1 remains;both selectors then give wP1. Terminal risk is governed by hP alone:global CP requires betaP>0,vintage CP requires a>0 (f>0 always here);a0 vintage has constant risk and diverges. Finite mixture saturation still needs inspection. Vintage hP is always<1 and P selection is mathematically positive at every finite step,so even a saturated removable hR does not itself set h_mix1. Consequently literal capped vintage,a>0 can converge even at theta0/.5 after a potentially huge finite risk prefix. This phase can leave negligible mass and is not a physical prediction about a2^60 frontier. Global theta0 can have BOTH components saturated,forcing finite mixture saturation. Other nonpositive global betaP cases diverge once selection becomes wholly persistent,even if their400-step mixture is unsaturated.

These stock-law continuations are distinct. CAP_CLAIM_AUDIT.md identifies prior qualifications without editing sources/classifiers/history. No astronomical-index binary64 execution establishes the mathematical continuation.

## New graded-Gamma bound and stochastic fractional support

For monotone count-valued Gamma with matched P/load/h,compare baseline B and restraint I where R_I<=R_B,so DeltaGamma_ret=Gamma(R_B,P)-Gamma(R_I,P)>=0. E=L Gamma is an INTEGER count under the specified law;DeltaE=L DeltaGamma_ret. Independence gives exact avoided log-hazard

Lambda_B-Lambda_I=sum DeltaE_t*ell(h_t).

Persistent floor E_floor=L Gamma(0,P) implies0<=DeltaE<=E_B-E_floor and hence maximum exposure benefit is at most sum(E_B-E_floor)*ell(h). If h<=rho<1 on affected steps,sumDeltaE*h<=avoided<=sumDeltaE*h/(1-rho). Without that bound,retain exact ell and explicitly account for exposed saturation. If hazard also changes,this is only the fixed-danger exposure allocation of the ordered/symmetric attribution,not the total intervention effect. Inventory reduction alone supplies no strict benefit unless DeltaGamma changes exercised exposure.

For homogeneous retained H,fixed h/u and integer E_B>=E_I,

Delta lambda=(1[E_B>0]-1[E_I>0])*ell(c)+(E_B-E_I)*ell(p).

The common term disappears from the difference when both exposures stay positive. Closing the last exposure can also avoid the common account. This is retained homogeneous H algebra,not a heterogeneous H extension. Binary Gamma saturated by P1 has DeltaGamma_ret0 and zero exposure benefit;J3 arbitrary Gamma need not.

A fractional Gamma is not an integer count. One explicit alternative for L candidate slots is Bernoulli exercise probability e=Gamma in[0,1] per slot,then conditional catastrophe h;independent slots give s=(1-e h)^L and lambda=L*ell(eh),not L e*ell(h). With0<=e_I<=e_B<=1 and e_B h<1,

L*(e_B-e_I)h/(1-e_I h) <= avoided <= L*(e_B-e_I)h/(1-e_B h).

This follows by integrating derivative h/(1-e h);denominators and support are explicit. A floor exercise probability e_floor=Gamma(0,P) bounds maximum benefit by substituting e_I=e_floor. At e_B h1,the baseline aggregate hazard is infinite and a finite numerical bound is inappropriate. These exercise assumptions differ from deterministic count exposure and from reach category selection,which always exercises one trial. No fractional-count substitution or graded numerical sweep occurs.

## Reach synthesis gate and repaired assessment

The prior SAFETY_REACH_ASSESSMENT's illustrative old/new hazard snapshot was not earned from its supposedly homogeneous antecedent,and its safety-versus-retirement budget proxy was not identified. A successor synthesis must replace that inference with common birth states followed by specified transfer histories and matched intervention baselines from this execution. Preserve the old assessment's bytes;do not revive its policy-order comparison as verified evidence.

Retained Comin–Hobijn diffusion evidence distinguishes embodied vintages and adoption;Nappa et al. distinguish patch availability from deployed uptake;Casper et al. discuss recall/tampering limitations and possible external safeguards. These motivate separate frontier/deployed states,not a calibration of a0/.5/1,physical opportunity units,cost equivalence or eternal unmitigated copies. No novelty census,journal guarantee,unconditional policy advice or automatic full release-vintage/heterogeneous H programme. Main-text placement is an editorial preference;the argument's precise earned-history/selection scope must remain explicit.
