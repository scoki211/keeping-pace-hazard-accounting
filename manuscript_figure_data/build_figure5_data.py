"""Extract Figure 5 points from unchanged, independently reviewed tables."""
import csv
from decimal import Decimal, localcontext
import hashlib
import json
import math
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
LAWS = ('independent', 'fixed_half', 'declining_half', 'perfect_common')
LABELS = dict(zip(LAWS, ('Independent', 'Fixed half-idiosyncratic',
                         'Declining idiosyncratic', 'Common-only')))
REVIEW = 'sc_a5/outputs/independent_terminal_bounds.csv'
DATA = HERE / 'figure5_capability_safety_exposure.csv'


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def table(path):
    with (ROOT / path).open(newline='') as handle:
        return [dict(r, _row=str(i)) for i, r in enumerate(csv.DictReader(handle), 1)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def protected():
    inventory = json.loads((HERE / 'figure5_source_inventory.json').read_text())
    for r in inventory['protected']:
        require(digest(r['path']) == r['sha256'], 'Protected input changed: ' + r['path'])
    return len(inventory['protected'])


def phase(g, law, logistic=False):
    beta = Decimal('.021') + Decimal('.35') * Decimal(g)
    eta = Decimal('.7') * Decimal(g)
    return 'convergent' if logistic or law == 'perfect_common' or beta > eta else 'divergent'


def selected(path, **selectors):
    matches = [r for r in table(path) if all(r.get(k) == str(v) for k, v in selectors.items())]
    require(len(matches) == 1, 'Source selector is not unique: ' + repr(selectors))
    return matches[0]


def probability(source, endpoint):
    if endpoint == 'destination':
        p = Decimal(str(-math.expm1(-float(source['Lambda']))))
        return p, p, source['S'], source['S'], source['Lambda'], source['Lambda']
    with localcontext() as context:
        context.prec = 60
        # Exact subtraction of serialized decimal bounds avoids binary64 cancellation.
        low = 1 - Decimal(source['S_infinity_upper'])
        high = 1 - Decimal(source['S_infinity_lower'])
    return low, high, source['S_infinity_lower'], source['S_infinity_upper'], source['Lambda_infinity_lower'], source['Lambda_infinity_upper']


def bind_terminal(path, r):
    audited = selected(REVIEW, family='SC-A4' if 'sc_a4' in path else 'SC-A2',
                       case_id=r['case_id'], prefix_T='1000')
    require(audited['status'] == 'VERIFIED', 'Terminal audit status')
    for side in ('lower', 'upper'):
        require(math.isclose(float(r['Lambda_infinity_' + side]),
                             float(audited['recomputed_Lambda_' + side]),
                             rel_tol=1e-12, abs_tol=1e-12), 'Terminal audited binding')
    return audited


def point(panel, K, g, law, endpoint):
    path = 'sc_a4/outputs/logistic_bounds.csv' if K else 'sc_a2/outputs/terminal_bounds.csv'
    selectors = dict(K=str(K), g=g, dependence=law, prefix_T='1000') if K else dict(g=g, dependence=law, theta='1.5', psi='0.7', prefix_T='1000')
    if endpoint == 'destination':
        path = 'sc_a2/outputs/endpoints.csv'
        selectors = dict(group='exemplar', g=g, dependence=law, endpoint='destination')
    r = selected(path, **selectors)
    audited = None if endpoint == 'destination' else bind_terminal(path, r)
    expected_phase = phase(g, law, bool(K))
    if not K:
        require(r['analytic_phase'].split('_', 1)[0] == expected_phase, 'Upstream phase binding')
    pl, pu, sl, su, ll, lu = probability(r, endpoint)
    representative = (pl + pu) / 2
    require(0 <= pl <= representative <= pu <= 1, 'Probability interval')
    baseline = None
    if panel != 'B':
        base_selectors = dict(selectors, g='0.01')
        baseline = selected(path, **base_selectors)
        bl, bu, bsl, bsu, bll, blu = probability(baseline, endpoint)
        dl, du = pl - bu, pu - bl
        delta = representative - (bl + bu) / 2
        plot_low, plot_high, plot_rep = 100 * dl, 100 * du, 100 * delta
    else:
        bl = bu = bsl = bsu = bll = blu = dl = du = delta = ''
        plot_low, plot_high, plot_rep = 100 * pl, 100 * pu, 100 * representative
    return dict(panel=panel, facet='K=' + str(K) if K else 'exponential', g=g, K=K or '',
                encounter_law=law, encounter_label=LABELS[law], endpoint=endpoint,
                completed_steps=r['T'] if endpoint == 'destination' else 'infinity',
                prefix_steps='' if endpoint == 'destination' else '1000',
                case_id=r['case_id'], source_file=path, source_sha256=digest(path),
                source_row_index_one_based=r['_row'], source_selector=json.dumps(selectors, sort_keys=True),
                audit_file='sc_a5/outputs/claim_verdicts.csv' if audited is None else REVIEW,
                audit_sha256=digest('sc_a5/outputs/claim_verdicts.csv' if audited is None else REVIEW),
                audit_selector='check_id=B.phase_crossing' if audited is None else 'case_id=' + r['case_id'] + ';prefix_T=1000',
                source_survival_lower=sl, source_survival_upper=su,
                source_Lambda_lower=ll, source_Lambda_upper=lu,
                P_lower=str(pl), P_upper=str(pu), P_representative=str(representative),
                baseline_case_id=baseline['case_id'] if baseline else '',
                baseline_source_row_index_one_based=baseline['_row'] if baseline else '',
                baseline_source_survival_lower=bsl, baseline_source_survival_upper=bsu,
                baseline_source_Lambda_lower=bll, baseline_source_Lambda_upper=blu,
                baseline_P_lower=str(bl), baseline_P_upper=str(bu),
                delta_P_lower=str(dl), delta_P_upper=str(du), delta_P_representative=str(delta),
                P_units='probability (0-1)', delta_P_units='probability difference (0-1)' if panel != 'B' else '',
                plotted_lower=str(plot_low), plotted_upper=str(plot_high), plotted_representative=str(plot_rep),
                plotted_units='percent probability' if panel == 'B' else 'percentage-point change from own g=.01 baseline',
                analytic_terminal_classification=expected_phase, source_analytic_phase=r.get('analytic_phase', 'bounded_exposure_beta_positive'),
                bound_kind='saved_finite_endpoint_binary64' if endpoint == 'destination' else 'analytic_divergence' if expected_phase == 'divergent' else 'evaluated_padded_analytic_bounds_not_interval_certificate',
                representative_rule='stable_finite_endpoint' if endpoint == 'destination' else 'analytic_P_equals_one' if expected_phase == 'divergent' else 'probability_interval_midpoint_for_marker_only')


def extract():
    n = protected()
    cfg = json.loads((ROOT / 'sc_a2/config.json').read_text())
    require(set(cfg['dependence']) == set(LAWS) and cfg['review_theta'] == 1.5 and cfg['review_psi'] == .7, 'Normalized config family')
    data = [point('A', None, g, law, 'terminal') for law in LAWS for g in ('0.01', '0.02', '0.03')]
    data += [point('B', None, g, law, endpoint)
             for law, endpoint in [('independent', 'terminal'), ('independent', 'destination'), ('perfect_common', 'terminal')]
             for g in ('0.04', '0.08')]
    data += [point('C', K, g, law, 'terminal')
             for K in (100, 1000, 10000) for law in LAWS for g in ('0.01', '0.02', '0.03')]
    require(protected() == n, 'Source preservation')
    return data


def main():
    started = time.perf_counter()
    require(not DATA.exists(), 'Existing plotted-data CSV is preserved')
    data = extract()
    with DATA.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
    receipt = dict(extraction_seconds=time.perf_counter() - started, rows=len(data),
                   panel_rows={p: sum(r['panel'] == p for r in data) for p in 'ABC'},
                   source_hashes_preserved=protected(), script_sha256=digest(str(Path(__file__).relative_to(ROOT))),
                   new_scientific_trajectories=0, scientific_modules_imported=False, seeds_introduced=0)
    (HERE / 'figure5_extraction.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
