# SC-A2 current exploratory theory: clocks, ψ and restraint

This successor supersedes SC-A1's exposure notation for current work. It does not change the frozen SC-A1 documents/results. The user's intended placement is main text, subject to review of the scientific argument; no manuscript or canonical-ledger edit occurs here.

## Mechanisms, notation and phase

Write x_t=log(C_t/C0), autonomous log safety A_t, and log(Q_t/Q0)=A_t+theta*x_t,theta>=0. A_t is the source autonomous clock with its actual intervention increments; it is distinct from the H idiosyncratic hazard account. Theta is an elasticity and can exceed one. At theta0 the original Q path is recovered; at theta1 autonomous progress remains present. With A_t=q_aut*t,x_t=g*t,conditional encounter hazard is h_t=min(1,h0 exp[-beta*t]) with beta=alpha[q_aut+(theta-1)g]. Initial C0=Q0=1,h0 at t0; no encounter then.

The new normalized exposure family is E_t=ceil(E0 exp[eta_aut*t+psi*x_t]),psi>=0. Here **ψ specifies exposure scaling**. The retained **KAPPA** generates opportunity stock via ceil(M0*C^KAPPA),and stock/cleanup earn exposure support. They are different operations. Historical SC-A1 theoretical kappa and its schema exposure_elasticity map to psi; SC-A2 uses a copied input/schema adapter,never edits the historical bytes. Exact-decimal interval-enclosed ceilings recover integer multiplicity even above2^53; H aggregation still evaluates log hazards numerically without enumerating trials.

For eta=eta_aut+psi*g>=0,positive E is comparable to exp(eta*t). If eta<0 the ceiling eventually gives E1,so a negative nominal eta would not be the actual exponential exposure rate; such cases are outside this grid. Encounter saturation h1 on any exposed step sets infinite cumulative hazard; zero exposure always masks even a stored h1. Finite constant/rising hazard on indefinitely positive support is divergent. The current primary/exemplar beta values are positive; these other regimes remain qualifications rather than inferred plot phases.

The retained fixed-marginal H law is c=(1-u)h,p=uh/(1-c);lambda=ell(c)+Eell(p) on E>0,ell(z)=-log(1-z),and0 on E0. It preserves c+(1-c)p=h. Conditional step survival is (1-c)(1-p)^E;cross-time products use conditional survival,not an added unconditional independence assumption.

Under h~exp(-beta*t),beta>0,eventually positive support,eta>=0 and no earlier exposed saturation:
- independence or fixed positive idiosyncratic share requires beta-eta>0;
- perfect within-step commonality requires beta>0,with multiplicity absent but support still essential;
- u=.5exp(-xi*t),xi>0,requires BOTH beta>0 and beta+xi-eta>0.

These follow from nonnegative common/idiosyncratic accounts and small-hazard comparability. A convergent idiosyncratic account cannot cancel a divergent common account. At strict pure exponential comparability,equality gives nondecaying terms and divergence. Rate-only equality instead needs residual polynomial/log factors or support analysis; no arbitrary-sequence equality theorem is claimed. Phase uses infinite specifications and independent exact rate algebra,not fitted finite data.

For fixed autonomous rates,psi,theta,alpha and modeled-time xi:

dbeta/dg=alpha(theta-1),
d(beta-eta)/dg=d(beta+xi-eta)/dg=alpha(theta-1)-psi.

Common margin improves above theta1;independent/fixed-share margin improves above theta1+psi/alpha. For psi>0,1<theta<1+psi/alpha gives opposing derivatives;at psi.7,alpha.7 this interval is(1,2). These margins neither score finite risk nor give a derivative of divergent terminal cumulative hazard.

## Three endpoints are three different comparisons

At fixed T,the comparison is Lambda_T(g)=sum_{t=1}^T lambda_t(g). The number of modeled-time updates is held fixed. Autonomous q and xi schedules are the same at each t;capability-linked safety/exposure differ.

At a fixed capability destination x*=6,the stopping index is n_g=min{t>=1:x_t>=6 within the frozen1e-12 log tolerance}. All source exposures through n_g are included. For the frozen g values the exact-decimal ratio x*/g is an integer,with stopping600/300/200 or150/75. The reported raw overshoot tests the source representation. This is a stopped discrete encounter sum,not interpolation or a timestep change.

At state coordinate x,the same path has

A(x)=q_aut*x/g,
h(x;g)=min(1,h0 exp[-alpha(q_aut/g+theta-1)x]),
E(x;g)=ceil(E0 exp[(eta_aut/g+psi)x]),
u(x;g)=.5exp(-xi*x/g) for declining share.

Thus even at the same C,danger can depend on travel speed:slower growth permits more autonomous safety accumulation. If eta_aut0,exposure per sampled destination state depends only on x,but faster growth skips intermediate state samples and takes fewer updates. If xi is fixed per time step,its destination-coordinate decay slope is xi/g. Increasing g raises u at the same x,retaining more idiosyncratic risk. It is mathematically incorrect to keep xi fixed as a capability-coordinate slope when comparing g.

For the q_aut0,psi0 controls at theta1,h is constant and E10. Fixed-time Lambda is an exact g-null,under both independence and perfect commonality. At the destination there are n_g completed exposures;Lambda=n_g*ell(h0) under perfect commonality or10*n_g*ell(h0) under independence. Faster growth then strictly lowers cumulative hazard through fewer exposure steps. This proves that a fixed-time null is not a fixed-destination null,while both constant-hazard paths still have zero terminal survival on permanent exposure support.

For the same controls at theta1.5,h decreases in x. Here beta=.35g>0,so a fixed-time higher-g path lowers danger and finite hazard. At the fixed destination,exact integer stops and geometric bounds (with h<=h0) verify the finite comparison. A terminal sum also depends on the number of discrete exposures traversing each capability region;it is not identified by one destination comparison alone.

In the review cases q_aut.03,theta1.5,psi.7,autonomous safety at any given x is larger for slower growth,while high growth visits fewer time-indexed encounters. The independent/fixed-share and declining-share contribution of increased multiplicity can oppose the common-only benefit. Results at T400,T1000,x*6 and infinity must be separately verified. There is no general theorem that fixed destination must reverse the fixed-time ranking;absence of reversal is a valid result. No physical-time hazard intensity or continuous refinement is introduced here.

Terminal survival is exp(-Lambda_infinity). Phase and terminal magnitude are separate:all12 review cases converge under their applicable account conditions,so only separated bounds can establish terminal ordering. Their beta=.021+.35g and independent margin=.021-.35g are both positive at g.01/.02/.03. Perfect commonality always benefits in its decay margin,while independence and fixed share lose margin. Declining share adds fixed modeled-time xi.01 but still must satisfy the common condition. Infinite-horizon risk is not inferred from a finite survival value or numeric underflow.

## Prospective dependence-sensitive phase crossing

At alpha.7,q_aut.03,theta1.5,psi.7:

beta=.021+.35g,eta=.7g,m_ind=.021-.35g.

At g.04:beta.035,eta.028,m_ind.007>0. At g.08:beta.049,eta.056,m_ind=-.007<0. Independence therefore changes from positive terminal survival to zero terminal survival;perfect commonality converges at both growth values. The crossing is g.06 exactly in this illustrative family. Ceil(E0 exp(eta*t)) lies between its positive real argument and that argument+1;it changes no exponential rate or this strict classification. h remains unsaturated and decays at both g values,so divergence at g.08 comes from independent proliferation,not rising encounter danger. This theorem is a prospective worked example,not an empirical threshold or optimized development rate.

Perfect commonality's terminal aggregate hazard has an exact decreasing pointwise h comparison as g increases and support remains positive. Independence at g.04 has finite total hazard and at g.08 infinite total hazard;hence terminal ordering is rigorous irrespective of any finite endpoint ordering. Actual finite/destination endpoints and terminal bound separation are retained separately.

## Remainder inequalities and numerical meaning

For h<1,derive

(1-u)h+Euh <= lambda <= [(1-u)h+Euh]/(1-h).

The lower uses ell(c)>=c,ell(p)>=p>=uh. The upper uses ell(c)<=c/(1-c)<=c/(1-h) and ell(p)<=p/(1-p)=uh/(1-h). On t>T for decreasing h,replace1/(1-h_t) by1/(1-h_T). For constant u,the lower geometric sum is(1-u)sumh+uE0sumhexpeta;the ceiling+1 makes the upper numerator sumh+uE0sumhexpeta. For declining u,the lower is sumh-sumuh+E0sumuheta;an upper is sumh+sumuh+E0sumuheta. For u0 only sumh remains.

For positive rate r,sum_{t>T} h0 exp(-rt)=h0 exp[-r(T+1)]/[-expm1(-r)]. These sums require the appropriate rates to be positive;the divergent account is classified analytically instead of forcing an invalid geometric expression. Prefix and remainder roundoff envelopes produce Lambda_infinity bounds and S_infinity bounds;displayed S upper is intersected with S_T. They are inequalities evaluated in binary64 with explicit padding,not interval-arithmetic certification. No extra tail steps beyond1000 are planned;unseparated bounds remain unresolved.

## Pause and slowdown decomposition

The original binary exposure E=I depends on C-driven stock and post-survival retirement. Q only changes conditional consequence danger;it does not re-earn stock. Combined arms add source-native autonomous increments;capability-only arms disable only those additions,retaining baseline q.01. The final relative safety buffer is(1-theta)*g0*D_eq+E_Q. At source g0.02,D_eq20,E_Q.16 this is.56-.4theta for combined and.4(1-theta) for capability-only. Its sign is a post-window encounter-state comparison,not total cumulative risk.

Stored source h_path is gate-masked. Recover h_cond using earned C/Q even where I0,without inventing exposure. Otherwise using a masked zero in F(h_I,E_B) would falsely classify gate closure as danger attenuation. The native F(h_I,E_I) must still recover the original log hazard.

Define F(h,E) as sum over the same400 source indices of the exact H aggregate log law (here retained u1). Let FBB,FIB,FBI,FII denote baseline/intervention danger/exposure substitutions. Then delta=FII-FBB has two exact algebraic decompositions:

D_first=FIB-FBB,E_second=FII-FIB;
E_first=FBI-FBB,D_second=FII-FBI.

The mixed difference J=FII-FIB-FBI+FBB satisfies D_second-D_first=J and E_second-E_first=J. Symmetric allocations areD_bar=(D_first+D_second)/2,E_bar=(E_first+E_second)/2,andD_bar+E_bar=delta. This is an equal average of the two orders,not a uniquely identified causal attribution. Substituted paths are mechanistic counterfactuals,not assertions that either cross-combination is a feasible policy/stock history.

Under binary independent exposure,lambda=E*ell(h). Per step,J=(E_I-E_B)[ell(h_I)-ell(h_B)]. Exposure allocation can be nonzero only at support differences. Gate closure givesE_I-E_B=-1;both exposure allocations are nonpositive while conditional danger can improve or worsen. The exact source recurrence must recover the expected pause closure107–119 and check whether all exposure effects localize there. Partial slowdowns may have zero exposure allocation. Danger effects are summed during each arm's own window and after it;common-prefix effects must vanish. A negative final buffer can coexist with a beneficial intervention if avoided exposure outweighs worse encounter danger or earlier banked hazard. Numerical decomposition will quantify that claim rather than infer it from a final buffer.

## Primary-paper endpoint/clock comparison

The locally inspected January5,2026 [Trammell–Aschenbrenner paper](https://philiptrammell.com/static/Existential_Risk_and_Growth.pdf),printed pp.5–7 (§2.2),integrates time-clocked hazard over an entire path to its shared technology endpoint;acceleration changes time spent in states. Our q_aut0 control isolates the analogous duration mechanism on discrete exposure steps. Their §3,pp.10–11,adds transition hazard and compares risk over states/experiments;our fixed-marginal H law is a different joint architecture. Page14,§4 opening,already treats independently progressing policy and shows autonomous progress can favour stagnation over an infinite time horizon. Our autonomous/capability split contrasts with that example;it is not absent from the paper. No theta choice nests endogenous spending,transition penalties,the full model or a Kuznets curve. Finite destination sums here need not have the same ranking as their continuous complete-path results. This is a bounded assumption comparison from retained primary evidence,not a novelty census.

## Evidence boundary

The formulas and prospective exemplar classifications are analytic compositions of established survival/Pareto/H laws. SC-A2 can newly verify finite/destination/terminal comparisons and source-native interaction allocations within this frozen family. Main-text relevance lies in making endpoint and mechanism assumptions explicit in the restraint argument,not in empirical advice,optimal policy,a new universal acceleration theorem or journal suitability. Reach remains deferred,with no new cohort theory or implementation in this round.
