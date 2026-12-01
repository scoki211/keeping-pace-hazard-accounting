# SC-A1 prospective design — 5 October 2026

Status: frozen before production implementation and scientific execution. Authorization: supplied SC-A1 prompt; isolated deterministic extension only. Starting HEAD 8ebd707803a6b3399893edd03167e67ef28906b2, master; working branch sc-a1-safety-clock. No previous SC-A1 was found. No AGENTS.md was found in the workspace/parent search. CLAUDE_CODE_HANDOFF.md is operational authority, supplemented by the newer September 17 syntheses and October 3 manuscript handoff. Their older next-task instructions are superseded by this explicit reopening. Unrelated local changes remain unstaged and hash-inventoried.

## Source completeness census

The complete path/byte/hash inventory and starting status are in source_inventory.json. Quantity authority is explicit:

| Quantity or operation | Authority |
|---|---|
| Pareto marginal, barrier/support saturation | hazard.py; exact_g.py; D1/D2 |
| C and autonomous Q schedule indexing | time_varying_g.logcap_path; autonomous_safety; D2 config |
| Original gate, ceil-created stock, post-survival +1 retirement | exact_g.exact_g_only; J3 theory |
| Original Figure 3 identity and endpoint benchmarks | build_figure3_data.matched_rows, retained D2 config/experimentB/manifest and figure3_matched_profiles.csv |
| H fixed-marginal joint law | H1/H2A/H2B; common_mode_dependence._exact_marginal and exact_common_mode |
| Support and stock-sensitive exposure limits | J3; persistent_danger.py; scalable_remediation.py |
| Generic hazard and equality qualifications | K1, September 17 synthesis; H1 |
| Modeled-step clock and batching limits | K3 and K3A |
| Novel normalized coupling and exponential-ceiling exposure family | supplied SC-A1 prompt, not inherited stock elasticity |
| All primary/control values and checkpoints | supplied prompt, config.json |
| Manuscript scope and retained provenance | October 3 handoff, claim ledger and figure reports |

Primary literature: directly downloaded PDFs retained under sources/. Trammell–Aschenbrenner identifies January 5, 2026 on title page; full PDF text extracted locally. Sections 2.2 (printed pp.5–7), 2.3 (pp.8–9), 3 (pp.9–13), 4 (pp.14–25); footnote 14 printed p.9. Local primary PDF/text, not a summary fetch, governs comparison. Casper primary PDF is likewise downloaded and extracted. A bounded multi-domain literature assessment follows; no universal novelty claim is authorized. Manuscript Library IDs in the handoff are context only: available repository schedules/results, not inaccessible manuscript copies, govern pilot recovery.

## Frozen mechanisms and initial state

Normalize C0=Q0=1 at t=0, autonomous_log_safety(0)=0. The new demonstration barrier is h0**(-1/alpha); it represents h0=1e-4 consistently without changing retained barrier 517947.4679232027. New paths use logC=g*t and autonomous_log_safety=q_aut*t. logQ=autonomous_log_safety+theta*logC; names never reuse the H idiosyncratic account. First exposed step is t=1; the shared initial marginal is h0 at reference t=0, before any growth, and no initial trial is counted. First post-update hazards can differ; claiming they are equal would be incorrect. Retain t=0 initial diagnostics separately.

When g changes in the new grid, alpha, autonomous q, eta_aut, E0, theta, exposure elasticity, u schedule and xi remain fixed; capability-linked Q and E change by their specified paths. This family has explicit permanent positive exposure support and no stock recursion or retirement. It does not replace J3. The field exposure_elasticity is distinct from retained KAPPA=.8, which creates opportunity stock. E is ceil(E0*exp(eta_aut*t+exposure_elasticity*logC)). Binary64 exponential/ceil, exact E0 at zero exponent, arbitrary-precision Python integers, no clipping; finite exponent/count checks reject overflow. Max grid exponent is 21, modest for this scope.

Hazard is exp(min(0,log(h0)-alpha*(autonomous_log_safety+(theta-1)*logC))). Saturation is exactly h=1; exposed saturation gives infinite log-hazard, zero survival. E=0 always gives zero aggregate hazard, including stored h=1. Independence, half share, zero share and .5*exp(-.01*t) are the four prompt schedules. Smooth u is new schedule compilation; its binary64 value is rationalized with Fraction.from_float and fed to the retained exact marginal helper. Public H2 schedule/API remains untouched. A separate explicit adapter evaluates the same exact H law for prompt-native exposure/smooth u; it must pass direct conformance to the retained public evaluator on earned F2/H2 inputs, not fabricate an earned F2 source.

## Frozen design checks and output contract

144 unique primary trajectories through 1000, joined at checkpoints 400/1000 (288 rows), plus 12 control trajectories (24 rows). Control q_aut=eta_aut=exposure elasticity=0, E0=10, theta=1/1.5, three g, independent/perfect only. Shared h0 calibrated once. Boundaries refer to derivatives with respect to g: theta=1 for common, theta=2 for independent with kappa=.7; these are not all phase surfaces. Primary beta=0 occurs at theta=0,g=.03; eta=.021 with coupled exposure. Declining share requires beta>0 AND beta+xi-eta>0. Equality diverges in this pure-comparable family. Phase uses analytic specifications only, with 1e-14 snapping of algebraic roundoff, never plotting endpoints.

For retained profiles: use original g=.02,q=.01,onset100,T400,D_eq20,E_Q=.16 and profiles (0,20),(.5,40),(.75,80). Segments apply on [100,100+D), with anchored values at t-1; earliest matched state is179. Original exposure E=I, independence, stock generation/retirement and retained barrier/alpha remain fixed for each source C path; changing Q does not change stocks. Each theta has one shared matched baseline and six interventions: three combined and three capability-only (extra autonomous dq disabled, baseline q retained). 42 retained trajectory rows and all full paths. At theta=0 delegate the original exact evaluator, keeping C,Q,h,I,Lambda,S,RMST bitwise identical to direct source call. Compare retained CSVs/endpoints at frozen absolute tolerance 1e-12 (inherited D2 tolerance). Original aggregate h equals encounter h because E=I in {0,1}. New theta profiles use the same evaluator with coupled Q. Post-window buffer relative to baseline is (1-theta)*g0*D_eq+E_Q for combined; E_Q=0 for capability-only. Match endpoints from179 to 1e-12. Within-window ranking has no assumed theta=1 reversal.

H adapter uses exact rational c,p, log1p for accounts, expm1 for aggregate failure, support masking, explicit h=1 handling. Retained source numerical products/sums are delegated for theta=0 recovery. Outputs retain Lambda even when S underflows. RMST=sum(S0..S[T-1]) with S0=1, in modeled steps. CSV fields: specs, beta,eta,common/independent/declining margins, analytic class, common and idio totals, Lambda,S,RMST, terminal lower/upper and status. Primary paths and retained paths are saved separately; CSV union schemas frozen by category.

For convergent new cases geometric remainder bounds are inexpensive: h=h0*exp(-beta*t); ceil E lies between E0*exp(eta*t) and that plus1. On t>T, lambda is bounded above by h/(1-h[T])*(1+E*u), with unused accounts dropped for u=0/1, and below by (1-u)*h+E*u*h. Sum each exponential exactly; S_infinity lies between exp(-LambdaT-upper_remainder) and exp(-LambdaT-lower_remainder). These are analytic inequality bounds evaluated in binary64 with outward 1e-12 relative padding, not interval-arithmetic certificates. Label as justified numerical bounds. Divergent cases terminal survival=0 analytically, even when finite S>0. Retained terminal magnitude unevaluated because gate suffix is not analytically certified here.

Qualification: retained D2 manifest/config checks, theta=0 recovery of all named paths/outcomes, H marginal preservation/public-H conformance, E=0/h=1, huge integer multiplication, integer ceilings, rate signs/nulls, state control, common divergent witness with converging idiosyncratic account, buffer identity and matched suffix. Small deterministic qualification fixtures precede lock; scientific grid runs once after lock. No Monte Carlo or RNG required; old seed provenance preserved without touching stochastic benchmarks.

Bounded CPU workload target under120s, under1GB peak RSS, measured via perf_counter/resource on macOS (ru_maxrss bytes). If exceeded, report before expanding. No search, optimization, bootstrap, full retained rerun or cohort implementation. At most two diagnostic figures; leave all manuscript figures/claim ledger unchanged. Freeze config/design commit, qualify implementation, commit lock, execute once, report and hash artifacts, narrow handoff. A lock execution/reporting failure must be retained as STOP and requires a separately documented successor; no silent rerun. PASS of this source/design census authorizes automatic continuation.
