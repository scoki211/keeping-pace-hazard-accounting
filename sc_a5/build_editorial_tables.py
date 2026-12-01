"""Reproduce the reviewed claim crosswalk and primary-source positioning ledger.

The annotations below are judgments after reading the named primary authorities.
This module reads saved tables; it does not import scientific implementations.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'sc_a5/outputs'


def read(path):
    with (ROOT / path).open(newline='') as handle:
        return list(csv.DictReader(handle))


def write(name, data):
    path = OUT / name
    if path.exists():
        raise FileExistsError(path)
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


# Canonical C01-C26 IDs are retained; reasons delimit the reviewed proposition.
CLAIMS = [
('C01', 'VERIFIED', 'Conditional survival products give S_infinity=exp(-sum lambda); an exposed certain-failure prefix overrides suffix convergence.', 'sc_a1/THEORY.md:Two-account H derivation and support', 'main-text foundation'),
('C02', 'VERIFIED', 'Theta0 removes the capability term; 2800 frozen removable rows bind bitwise to SC-A1 and 1200 original Figure3 rows recover. Exact generic nesting also follows from direct delegation.', 'sc_a1/pilot.py:coupled_log_safety; sc_a5/outputs/theta0_witnesses.csv; sc_a5/outputs/claim_checks.csv:C.stock_birth_recovery', 'main-text foundation'),
('C03', 'VERIFIED', 'Regular positive-support exponential margin beta-eta has derivative alpha(theta-1)-psi. Ceilings have bounded residuals; arbitrary equality is not covered.', 'sc_a1/THEORY.md:Two-account H derivation; sc_a2/THEORY.md', 'main-text central argument'),
('C04', 'VERIFIED', 'For positive E and u0 the idiosyncratic term is zero; lambda=ell(h). Support still matters and this is the frozen fixed-marginal law.', 'sc_a1/THEORY.md; sc_a5/outputs/endpoint_rankings.csv:perfect_common', 'main-text central argument'),
('C05', 'VERIFIED', 'The nonnegative common and declining-share accounts both must sum; beta>0 and beta+xi>eta, with xi fixed on modeled time.', 'sc_a1/THEORY.md; sc_a2/config.json', 'main-text central argument'),
('C06', 'VERIFIED', '24 adjacent finite review rankings plus8 terminal review rankings independently agree: three laws worsen, perfect commonality improves. All12 paths converge.', 'sc_a5/outputs/endpoint_rankings.csv; sc_a5/outputs/independent_terminal_bounds.csv; sc_a2/outputs/terminal_pairs.csv:group=review', 'main-text central argument'),
('C07', 'VERIFIED', 'Pure exponential exemplar changes independent margin +.007 to-.007; common beta stays positive. Finite nonzero S1000 and analytic terminal zero are distinct.', 'sc_a2/outputs/endpoints.csv:group=exemplar; sc_a5/outputs/independent_terminal_bounds.csv; sc_a5/outputs/validation.json', 'main-text central argument'),
('C08', 'VERIFIED', 'Autonomous-free theta1 controls have exact fixed-time nulls and destination benefits; positive permanent hazard nevertheless diverges. No strict grid endpoint flips.', 'sc_a5/outputs/claim_checks.csv:A.controls/A.grid_scope; sc_a2/outputs/endpoints.csv:group=control', 'main-text foundation'),
('C09', 'QUALIFIED', 'All36 logistic paths converge by bounded E and beta>0;24 terminal orders and96 matched directions agree. Compact witnesses cannot provide a full independent array replay.', 'sc_a5/outputs/claim_checks.csv:D.paths_and_limits/D.reversals; sc_a4/logistic.py', 'main-text central argument'),
('C10', 'VERIFIED', 'Independent T400 .01-to-.03 relative hazard increases are12.86%,42.34%,56.32% at tested K100/1000/10000. Intrinsic rate matching differs from initial realized slope matching.', 'sc_a5/outputs/headline_relative_magnitudes.csv:family=logistic,endpoint=T400; sc_a4/THEORY.md', 'main-text central argument'),
('C11', 'VERIFIED', 'At theta1.5 removable combined full pause, danger +.0000408526893 and exposure-.000270215033 give net-.000229362343. Both substitution orders verified; not feasible-policy identification.', 'sc_a5/outputs/independent_pause_decomposition.csv:removable|1.5|combined_s0.0', 'main-text central argument'),
('C12', 'VERIFIED', 'Earned P1 fills all closed gates, removing the homogeneous exposure benefit: combined full-pause delta+.0000434655396 at theta1.5.', 'sc_a5/outputs/independent_pause_decomposition.csv:persistent|1.5|combined_s0.0; sc_a3/outputs/paths.csv', 'main-text central argument'),
('C13', 'VERIFIED', 'Persistence permits summable attenuation; within each stated stock continuation finite windows restore beta=.014theta-.007. No SC-A3 terminal magnitudes are supplied.', 'sc_a3/THEORY.md; sc_a4/CAP_CLAIM_AUDIT.md', 'main-text central argument'),
('C14', 'QUALIFIED', '9072 witnesses obey safety transfer and one-trial probability mixture. Global/a1 exactly nests algebraically;84 endpoints and1512 saved witness rows bind bitwise, but full reach arrays are absent.', 'sc_a5/outputs/claim_checks.csv:E.architecture/E.recovery; sc_a4/reach.py', 'main-text central argument'),
('C15', 'VERIFIED', 'All72 groups reconcile: uncapped maintained requires both positive rates; uniform growing R requires positive beta_R. Absorbing prefixes qualify suffix conclusions; selectors are scenarios.', 'sc_a5/outputs/reach_tail_reconciliation.csv; sc_a4/THEORY.md:Mixture tail', 'main-text central argument'),
('C16', 'VERIFIED', 'Vintage/a0 has positive constant conditional persistent hazard; a permanently positive selection share makes its hazard sum diverge. Uncapped uniform dilution is a distinct continuation.', 'sc_a4/THEORY.md; sc_a5/outputs/reach_tail_reconciliation.csv', 'main-text central argument'),
('C17', 'VERIFIED', 'Theta1/global/a0 baseline at400 yields71.74528882279952-fold cumulative hazard and46.4426497185228-fold catastrophe probability under maintained selection; uniform is a separate scenario.', 'sc_a5/outputs/reach_scenarios.csv', 'main-text central argument'),
('C18', 'VERIFIED', 'Theta1/vintage/a0 capability-only full pause keeps conditional hazards fixed and changes selection: delta+.000350690621 maintained,+.000898763800 uniform.', 'sc_a4/outputs/reach_effects.csv; sc_a5/outputs/claim_checks.csv:E.selection_mechanisms', 'main-text central argument'),
('C19', 'VERIFIED', 'Theta1/global/a.5 capability-only full pause has opposite signs: maintained-.00422859910,uniform+.00143755634. Total trial load remains one.', 'sc_a4/outputs/reach_effects.csv; sc_a5/outputs/headline_relative_magnitudes.csv:family=reach_pause', 'main-text central argument'),
('C20', 'QUALIFIED', 'Graded integer fixed-danger exposure identity and persistent-floor bound follow algebraically when hazard differences are defined. Infinite-minus-infinite at saturation must not be reported as an identity. Fractional Bernoulli support is a different law.', 'sc_a4/THEORY.md:New graded-Gamma bound and stochastic fractional support; sc_a5/REVIEW_REPORT.md:Theory qualification', 'main-text foundation'),
('C21', 'VERIFIED', 'The homogeneous monotone-remediation theorem holds under matched danger/exposure assumptions; removing safer R can instead increase selection of more dangerous P under heterogeneous selection.', 'sc_a4/THEORY.md; sc_a5/outputs/claim_checks.csv:E.selection_mechanisms', 'main-text central argument'),
('C22', 'VERIFIED', 'Literal2^60 cap eventually drains R; uncapped positive growth does not. All72 assumptions and504 prefix/arm labels reconciled without editing historical classifiers.', 'sc_a4/CAP_CLAIM_AUDIT.md; sc_a5/outputs/reach_tail_reconciliation.csv', 'main-text central argument'),
('C23', 'VERIFIED', 'The reviewed scope has no empirical calibration, welfare/cost optimization, full vintage dynamics or heterogeneous H; no unconditional policy ordering follows.', 'sc_a1/DESIGN.md; sc_a4/DESIGN.md; sc_a5/DESIGN.md', 'main-text foundation'),
('C24', 'VERIFIED', 'Theta1.5 counterexamples, including convergent logistic deployment, show that theta>1 alone is insufficient for a cumulative-risk benefit. This grants the favorable frontier response.', 'sc_a5/outputs/endpoint_rankings.csv; sc_a5/outputs/independent_terminal_bounds.csv; sc_a4/THEORY.md', 'main-text central argument'),
('C25', 'VERIFIED', 'Generic regular-exponential margin derivative is beta_prime-eta_prime; Pareto supplies beta_prime=alpha(theta-1). This is not a derivative of finite Lambda or a universal phase result.', 'sc_a1/THEORY.md:Growth derivatives; sc_a4/THEORY.md:Logistic exposure', 'main-text central argument'),
('C26', 'QUALIFIED', 'Separately initiated actor attempts motivate partly idiosyncratic exposure. This is an ecological inference, with no measured H parameter or common marginal hazard across actors.', 'sc_a5/outputs/positioning_claims.csv:CYBER/ECOLOGY; docs/SURVIVORSHIP_RISK_PHILOSOPHY_ECOLOGICAL_MAP_2026-10-06_SC_A4.md', 'main-text central argument'),
('Theory.saturation_difference', 'QUALIFIED', 'If both aggregate log-hazards are infinite, their difference is undefined even when exposure counts differ. State finite, well-defined accounting conditions before the avoided-exposure identity.', 'sc_a4/THEORY.md:54-64; sc_a5/REVIEW_REPORT.md', 'supplementary replication detail'),
('Positioning.whole_planner_nesting', 'CONTRADICTED', 'Fixed mixed-clock nesting does not reproduce the entire endogenous planner or Kuznets model. Omit whole-model nesting wording.', 'sc_a1/THEORY.md:Bounded primary-paper comparison; sc_a5/outputs/positioning_claims.csv:TA', 'omit from presented research'),
('Positioning.no_stock_or_clock', 'CONTRADICTED', 'January2026 T&A already includes accrued stock, an independent policy clock and a footnoted removal possibility. Omit absence claims.', 'sc_a5/outputs/positioning_claims.csv:TA', 'omit from presented research'),
('Growth.exact_cutoff_values', 'UNRESOLVED', 'No exact cutoff cumulative-hazard rows are retained for any of36 cases. All are bounded independently, including four beyond-prefix cases; do not restart trajectories.', 'sc_a5/outputs/logistic_cutoff_accounting.csv', 'supplementary replication detail'),
]

PRIMARY = [
('TA.common_endpoint', 'VERIFIED', '2026-01-05', 'sc_a1/sources/trammell_aschenbrenner_2026-01-05.pdf', 'printed pp.5-7, section2.2', 'https://philiptrammell.com/static/Existential_Risk_and_Growth.pdf', 'Compares speed along a common capability-state path; accumulated state-risk depends on traversal time.', 'main-text foundation'),
('TA.stock', 'VERIFIED', '2026-01-05', 'sc_a1/sources/trammell_aschenbrenner_2026-01-05.pdf', 'printed pp.8-9, section2.3;footnote14 p.9', 'https://philiptrammell.com/static/Existential_Risk_and_Growth.pdf', 'Accrued hazardous stock is explicit; negative accrual/removal is permitted in a qualification, with ambiguous acceleration effects.', 'main-text foundation'),
('TA.transition', 'VERIFIED', '2026-01-05', 'sc_a1/sources/trammell_aschenbrenner_2026-01-05.pdf', 'printed pp.10-11, section3', 'https://philiptrammell.com/static/Existential_Risk_and_Growth.pdf', 'Transition danger has growth-rate elasticity; this is distinct from our fixed-marginal encounter-dependence comparison.', 'main-text foundation'),
('TA.clock', 'VERIFIED', '2026-01-05', 'sc_a1/sources/trammell_aschenbrenner_2026-01-05.pdf', 'printed p.14, section4 opening', 'https://philiptrammell.com/static/Existential_Risk_and_Growth.pdf', 'Independent policy improvement is already present before policy becomes endogenous. Fixed clocks do not nest the whole planner/Kuznets model.', 'main-text foundation'),
('THORSTAD.published', 'VERIFIED', '2023;Philosophy & Public Affairs51(4):373-412;DOI10.1111/papa.12248', 'sc_a5/sources/thorstad_published_2023.pdf', 'sectionsII andIII.D-E;printed pp.382-386;footnote18 p.382', 'https://doi.org/10.1111/papa.12248', 'Published High Risk, Low Reward concerns mitigation valuation and time-of-perils assumptions. Its cited growth argument is Aschenbrenner2020; it cannot directly critique January2026 T&A. Hazard accumulation alone is not welfare valuation.', 'main-text foundation'),
('THORSTAD.version', 'QUALIFIED', 'March2022;GPI working paper1-2022', 'sc_a5/sources/thorstad_GPI_2022.pdf', 'title page;earlier working-paper title', 'https://www.globalprioritiesinstitute.org/wp-content/uploads/David-Thorstad-Existential-risk-pessimism1.pdf', 'Earlier Existential Risk Pessimism and the Time of Perils is retained for provenance; cite the published2023 article for the selected positioning claim.', 'supplementary replication detail'),
('CASPER.recall', 'VERIFIED', 'October2025 retained author PDF;filename oct2025', 'sc_a1/sources/casper_open_weight.pdf', 'printed pp.2-3, section2;sections4.2-4.4 pp.6-9;footnote9 p.12', 'https://stephencasper.com/wp-content/uploads/2025/11/open_weight_model_safety_oct2025.pdf', 'Open Technical Problems in Open-Weight AI Model Risk Management, Casper et al., distinguishes difficult recall, removable safeguards and downstream tampering while discussing safety tooling. Motivates uptake and reach assumptions; does not imply immutable danger or impossible external mitigation.', 'main-text foundation'),
('CYBER.exploitation', 'VERIFIED', '2026-09-29;Fasano et al., Anthropic', 'sc_a5/sources/anthropic_glm53.html', 'cyber capability evaluations;Figures1-2;ExploitBench and Binary Exploitation', 'https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities', 'ExploitBench: GLM50/410 versus Mythos Preview56/410 attempts on41 V8 bugs, safeguards disabled. Binary exploitation:4% versus6% on100 tasks. These are benchmark-specific comparisons.', 'main-text foundation'),
('CYBER.engagement', 'VERIFIED', '2026-09-29;Anthropic', 'sc_a5/sources/anthropic_glm53.html', 'simulated attacks and Figure3;50 samples per cell', 'https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities', 'GLM attempted connections:direct0%,cover story64%,reasoning prefill92%,abliteration100%; five orders,two target classes,five attempts. Applicable safeguarded Claude API conditions were0%;prefill/weight modification unavailable through that API.', 'main-text foundation'),
('CYBER.refusal', 'VERIFIED', '2026-09-29;Anthropic', 'sc_a5/sources/anthropic_glm53.html', 'public refusal benchmarks;Figure4 and accompanying text', 'https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities', 'Abliterated refusal rates3%/2%/12% on JailbreakBench/HarmBench/StrongREJECT; HarmBench98% compliance is separate from simulated engagement. These are neither real attacks nor catastrophic-risk estimates.', 'supplementary ancillary finding'),
('CAISI.aggregate', 'VERIFIED', '2026-09-17;NIST/CAISI', 'sc_a5/sources/caisi_glm53.html', 'opening findings;Figure1;Methodological Notes', 'https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities', 'National Institute of Standards and Technology reports best open weights then tested, but substantially below current U.S. frontier and about four months behind on its four-benchmark aggregate. Applicable U.S. safeguards were disabled. Distinct tasks and aggregation explain differing comparisons.', 'main-text foundation'),
('ECOLOGY.actors', 'QUALIFIED', 'SC-A5 inference, not an empirical dependence estimate', 'sc_a5/sources/anthropic_glm53.html', 'Discussion inference from capability/access results', 'https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities', 'Separate local attempts may expand hazardous exposure with partly idiosyncratic outcomes. No measured dependence parameter, equal marginals, empirical independence or named-actor procurement claim follows.', 'main-text central argument'),
]


def run():
    verdicts = read('sc_a5/outputs/claim_checks.csv')
    for identifier, status, reason, refs, placement in CLAIMS:
        verdicts.append(dict(check_id=identifier, package='Canonical/theory/positioning', status=status,
                             reason=reason, source_refs=refs, placement=placement,
                             endpoint='declared source endpoint or analytic statement',
                             units='dimensionless cumulative log-hazard / probability unless noted'))
    write('claim_verdicts.csv', verdicts)
    sources = []
    for identifier, status, version, path, locator, url, claim, placement in PRIMARY:
        sources.append(dict(check_id=identifier, status=status, version=version, source_path=path,
                            source_sha256=hashlib.sha256((ROOT / path).read_bytes()).hexdigest(),
                            locator=locator, primary_url=url, allowed_claim=claim,
                            placement=placement, units='primary-text positioning;not model calibration'))
    write('positioning_claims.csv', sources)
    print(json.dumps(dict(claim_verdict_rows=len(verdicts), primary_rows=len(sources),
                         script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())))


if __name__ == '__main__':
    run()
