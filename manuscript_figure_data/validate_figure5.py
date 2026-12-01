"""Check plotted rows, original source bindings, bounds and export geometry."""
import csv
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import re
import time
import xml.etree.ElementTree as ET

from PIL import Image
import figure5_capability_safety_exposure as plot

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
STEM = plot.STEM
CHECKS = []


def check(ok, label):
    if not ok:
        raise AssertionError(label)
    CHECKS.append(label)


def table(path):
    with (ROOT / path).open(newline='') as handle:
        return list(csv.DictReader(handle))


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def run():
    started = time.perf_counter()
    data = table('manuscript_figure_data/' + STEM + '.csv')
    check(len(data) == 54, '54 plotted points')
    check({p: sum(r['panel'] == p for r in data) for p in 'ABC'} == dict(A=12, B=6, C=36), 'A12 B6 C36')
    keys = {(r['panel'], r['K'], r['g'], r['encounter_law'], r['endpoint']) for r in data}
    check(len(keys) == 54, 'unique plotted selectors')
    for r in data:
        check(digest(r['source_file']) == r['source_sha256'], 'source hash')
        check(digest(r['audit_file']) == r['audit_sha256'], 'audit hash')
        original = table(r['source_file'])[int(r['source_row_index_one_based']) - 1]
        check(original['case_id'] == r['case_id'], 'case/index binding')
        selectors = json.loads(r['source_selector'])
        check(all(original[k] == v for k, v in selectors.items()), 'original selector binding')
        if r['endpoint'] == 'terminal':
            for field, native in [('source_survival_lower', 'S_infinity_lower'), ('source_survival_upper', 'S_infinity_upper'),
                                  ('source_Lambda_lower', 'Lambda_infinity_lower'), ('source_Lambda_upper', 'Lambda_infinity_upper')]:
                check(r[field] == original[native], 'original decimal precision')
            check(Decimal(r['P_lower']) == 1 - Decimal(original['S_infinity_upper']), 'terminal P lower')
            check(Decimal(r['P_upper']) == 1 - Decimal(original['S_infinity_lower']), 'terminal P upper')
        else:
            check(float(r['P_representative']) == -math.expm1(-float(original['Lambda'])), 'stable destination P')
            check(int(r['completed_steps']) == (150 if r['g'] == '0.04' else 75), 'destination completed steps')
            check(original['S'] == r['source_survival_lower'] == r['source_survival_upper'], 'destination source S')
        low, middle, high = (Decimal(r[k]) for k in ('P_lower', 'P_representative', 'P_upper'))
        check(0 <= low <= middle <= high <= 1, 'P interval containment')
        check(Decimal(r['plotted_lower']) <= Decimal(r['plotted_representative']) <= Decimal(r['plotted_upper']), 'plot interval containment')
        check(r['P_units'] == 'probability (0-1)', 'P fraction units')
        if r['panel'] != 'B':
            check(Decimal(r['delta_P_lower']) == low - Decimal(r['baseline_P_upper']), 'conservative change lower')
            check(Decimal(r['delta_P_upper']) == high - Decimal(r['baseline_P_lower']), 'conservative change upper')
            check(Decimal(r['plotted_representative']) == 100 * Decimal(r['delta_P_representative']), 'percentage-point display')
            check(r['plotted_units'] == 'percentage-point change from own g=.01 baseline', 'change units')
            if r['g'] == '0.01':
                check(Decimal(r['delta_P_representative']) == 0, 'own baseline identity')
            else:
                check(high < Decimal(r['baseline_P_lower']) if r['encounter_law'] == 'perfect_common'
                      else low > Decimal(r['baseline_P_upper']), 'change sign separated by bounds')
        else:
            check(r['delta_P_representative'] == '', 'B absolute endpoint display')
            check(Decimal(r['plotted_representative']) == 100 * middle, 'percent probability display')
        beta = Decimal('.021') + Decimal('.35') * Decimal(r['g'])
        eta = Decimal('.7') * Decimal(r['g'])
        expected = 'convergent' if r['panel'] == 'C' or r['encounter_law'] == 'perfect_common' or beta > eta else 'divergent'
        check(expected == r['analytic_terminal_classification'], 'analytic classification')
    for panel, capacities in [('A', ['']), ('C', ['100', '1000', '10000'])]:
        for K in capacities:
            for law in plot.LAWS:
                series = plot.subset(data, panel, law, K)
                for a, b in zip(series, series[1:]):
                    check(Decimal(b['P_upper']) < Decimal(a['P_lower']) if law == 'perfect_common'
                          else Decimal(b['P_lower']) > Decimal(a['P_upper']), 'adjacent sign intervals')
    exemplar = [r for r in data if r['panel'] == 'B']
    divergent = next(r for r in exemplar if r['encounter_law'] == 'independent' and r['g'] == '0.08' and r['endpoint'] == 'terminal')
    check(divergent['bound_kind'] == 'analytic_divergence' and Decimal(divergent['P_representative']) == 1, 'analytic terminal P1')
    check(math.isinf(float(divergent['source_Lambda_lower'])) and float(divergent['source_survival_upper']) == 0, 'divergent source bounds')
    check({r['g'] for r in exemplar} == {'0.04', '0.08'}, 'no uncomputed boundary datum')
    saved = next(r for r in table('sc_a2/outputs/endpoints.csv') if r['group'] == 'exemplar' and r['g'] == '0.08' and r['dependence'] == 'independent' and r['endpoint'] == 'T1000')
    check(0 < float(saved['S']) < 1e-68, 'finite S1000 is nonzero')
    # Published reference values are validation references only, never plot inputs.
    reference = {
        'independent': (.942946320656, .929812568055, .908200793486),
        'fixed_half': (.969098317652, .962571161007, .951507560454),
        'declining_half': (.978930360783, .976779002462, .973679146971),
        'perfect_common': (.995976180959, .996484445369, .996879934986),
    }
    for law, values in reference.items():
        for r, value in zip(plot.subset(data, 'A', law), values):
            check(abs(1 - float(r['P_representative']) - value) < 1e-9, 'reference survival check')
    inventory = json.loads((HERE / 'figure5_source_inventory.json').read_text())
    for item in inventory['protected']:
        check(digest(item['path']) == item['sha256'], 'protected earlier file')
    fig = plot.make_figure(data)
    geometry = plot.geometry(fig)
    check(not geometry['text_outside_canvas'], 'no canvas clipping')
    check(not geometry['overlapping_text_boxes'], 'no overlapping text boxes')
    check(geometry['panel_C_shared_scales'], 'C shared x/y scales')
    check(fig.axes[1].get_ylim() == (0, 100), 'B full probability scale')
    check(all(line.get_linestyle() in ('None', 'none', '') for line in fig.axes[1].lines), 'B has no data-series segments')
    check(not any(line.get_gid() == 'illustrative_boundary_g_006' for line in fig.axes[1].lines), 'B has no boundary reference line')
    check(not any('0.06' in text.get_text() for text in fig.axes[1].texts), 'B has no boundary annotation')
    refinement = json.loads((HERE / 'figure5_refinement_source_inventory.json').read_text())
    check(digest('manuscript_figure_data/' + STEM + '.csv') == refinement['plotted_csv_sha256'], 'plotted CSV byte-for-byte unchanged')

    check(len(set(style[1] for style in plot.STYLES.values())) == 4 and len(set(style[2] for style in plot.STYLES.values())) == 4, 'greyscale marker/line distinctions')
    plotted = [line for ax in fig.axes for line in ax.lines if line.get_gid() and line.get_gid().endswith(('_terminal', '_destination'))]
    check(sum(len(line.get_xdata()) for line in plotted) == 54, 'actual artist point count')
    check(len(plotted) == 19, 'actual artist series count')
    pixel_widths = []
    for r in data:
        ax = fig.axes[0] if r['panel'] == 'A' else fig.axes[1] if r['panel'] == 'B' else fig.axes[2 + ['100', '1000', '10000'].index(r['K'])]
        pixels = ax.get_position().height * plot.SIZE_MM[1] / 25.4 * plot.DPI
        pixel_widths.append(float(Decimal(r['plotted_upper']) - Decimal(r['plotted_lower'])) / (ax.get_ylim()[1] - ax.get_ylim()[0]) * pixels)
    plot.plt.close(fig)
    svg_path = HERE / (STEM + '.svg')
    svg = ET.parse(svg_path).getroot()
    ns = {'s': 'http://www.w3.org/2000/svg'}
    text_count = len(svg.findall('.//s:text', ns))
    group_count = len(svg.findall('.//s:g', ns))
    element_count = sum(1 for _ in svg.iter())
    check(text_count >= 40, 'editable SVG text')
    check(not svg.findall('.//s:image', ns), 'no rasterized plot in SVG')
    check(element_count < 2500, 'manageable editable object count')
    for line in plotted:
        check(svg.find(".//*[@id='" + line.get_gid() + "']") is not None, 'named SVG series group')
    check(svg.find(".//*[@id='illustrative_boundary_g_006']") is None, 'SVG has no boundary reference')
    for color, marker, linestyle in plot.STYLES.values():
        check(color.lower() in svg_path.read_text().lower(), 'SVG color encoding')
    with Image.open(HERE / (STEM + '.png')) as im:
        check(im.size == (4204, 5291), '178x224mm publication PNG dimensions')
        check(all(abs(d - 600) < .01 for d in im.info['dpi']), 'publication 600dpi')
    pdf = (HERE / (STEM + '.pdf')).read_bytes()
    check(pdf.startswith(b'%PDF') and len(re.findall(rb'/Type /Page\b', pdf)) == 1, 'single-page PDF')
    result = dict(status='VERIFIED_FIGURE5_TARGETED_CHECKS', checks=len(CHECKS), panel_rows=dict(A=12, B=6, C=36),
                  svg_text_elements=text_count, svg_groups=group_count, svg_elements=element_count,
                  maximum_bound_width_at_600dpi_pixels=max(pixel_widths),
                  geometry=geometry, validation_seconds=time.perf_counter() - started,
                  protected_files=len(inventory['protected']), scientific_trajectories_generated=0,
                  scientific_qualification_tests_run=False, broad_suite_run=False)
    (HERE / 'figure5_validation.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()
