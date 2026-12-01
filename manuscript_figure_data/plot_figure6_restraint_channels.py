"""Plot saved full-pause allocations with baseline normalization only."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STEM = 'figure6_restraint_channels'
SOURCES = ('sc_a3/outputs/decomposition.csv', 'sc_a3/outputs/contrasts.csv',
           'sc_a5/outputs/theta0_decomposition.csv')
THETAS = ('0', '0.5', '1', '1.5', '2', '2.5')
ARMS = ('combined_s0.0', 'capability_only_s0.0')
ARCHITECTURES = ('removable', 'persistent')
COLORS = dict(danger='#A64B3E', exposure='#B48732', net='#17212B')
SIZE_MM = (178, 160)
DPI = 600
ABS_TOL = 1e-12


def read_source(name):
    with (ROOT / name).open(newline='') as handle:
        return [{**row, '_line': line} for line, row in enumerate(csv.DictReader(handle), 2)]


def unique(rows, **selectors):
    matches = [row for row in rows if all(row[key] == value for key, value in selectors.items())]
    if len(matches) != 1:
        raise ValueError('Missing or duplicate source row: ' + repr(selectors))
    return matches[0]


def verify_and_extract():
    hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in SOURCES}
    source, contrasts, audit = [read_source(name) for name in SOURCES]
    cells, tidy, failures, residuals = [], [], [], []
    contrast_checks = 0
    for arm in ARMS:
        for architecture in ARCHITECTURES:
            for theta in THETAS:
                row = unique(source, architecture=architecture, theta=theta, arm=arm)
                if float(row['slowdown']) != 0 or int(row['duration']) != 20:
                    failures.append('Not the requested full pause: ' + repr((architecture, theta, arm)))
                baseline = float(row['native_baseline_Lambda'])
                danger = float(row['symmetric_danger'])
                exposure = float(row['symmetric_exposure'])
                net = float(row['delta_Lambda'])
                if not all(math.isfinite(x) for x in (baseline, danger, exposure, net)) or baseline <= 0:
                    raise ValueError('Invalid saved allocation or baseline')
                contrast = unique(contrasts, theta=theta, arm=arm)
                for key, value in (('delta_' + architecture, net),
                                   ('symmetric_danger_' + architecture, danger),
                                   ('symmetric_exposure_' + architecture, exposure)):
                    if not math.isclose(float(contrast[key]), value, rel_tol=0, abs_tol=ABS_TOL):
                        failures.append('SC-A3 contrast mismatch: ' + repr((theta, arm, key)))
                    contrast_checks += 1
                selected, quantity_source = row, SOURCES[0]
                net_key = 'delta_Lambda'
                if theta == '0' and architecture == 'removable':
                    selected = unique(audit, architecture=architecture, theta=theta, arm=arm, endpoint='T400')
                    quantity_source, net_key = SOURCES[2], 'source_delta_Lambda'
                    for key in ('native_baseline_Lambda', 'native_intervention_Lambda',
                                'symmetric_danger', 'symmetric_exposure'):
                        if not math.isclose(float(selected[key]), float(row[key]), rel_tol=0, abs_tol=ABS_TOL):
                            failures.append('SC-A5 source mismatch: ' + key)
                    if selected['status'] != 'VERIFIED' or not math.isclose(float(selected[net_key]), net, rel_tol=0, abs_tol=ABS_TOL):
                        failures.append('SC-A5 net/status mismatch: ' + arm)
                    baseline = float(selected['native_baseline_Lambda'])
                    danger = float(selected['symmetric_danger'])
                    exposure = float(selected['symmetric_exposure'])
                    net = float(selected[net_key])
                residuals.append(abs(danger + exposure - net))
                if residuals[-1] > ABS_TOL:
                    failures.append('Allocation sum mismatch: ' + repr((architecture, theta, arm)))
                if architecture == 'persistent' and exposure != 0.0:
                    failures.append('Persistent exposure is not exactly zero: ' + repr((theta, arm)))
                if not math.isclose(float(selected['native_intervention_Lambda']) - baseline, net,
                                    rel_tol=0, abs_tol=ABS_TOL):
                    failures.append('Saved native endpoint/net mismatch: ' + repr((architecture, theta, arm)))
                cell = dict(architecture=architecture, theta=theta, arm=arm, baseline=baseline,
                            danger=100 * danger / baseline, exposure=100 * exposure / baseline,
                            net=100 * net / baseline)
                cells.append(cell)
                for channel, key in (('danger', 'symmetric_danger'), ('exposure', 'symmetric_exposure'), ('net', net_key)):
                    tidy.append(dict(architecture=architecture, pause_profile=arm, theta=theta,
                                     endpoint='T400', channel=channel, native_allocation=selected[key],
                                     native_baseline_Lambda=selected['native_baseline_Lambda'],
                                     percent_of_baseline=repr(cell[channel]), source_csv=quantity_source,
                                     source_line=selected['_line'], baseline_source_csv=quantity_source,
                                     baseline_source_line=selected['_line'], source_field=key,
                                     SC_A3_contrast_line=contrast['_line']))
    zero = unique(cells, architecture='removable', theta='0', arm=ARMS[0])
    raw_zero = unique(audit, architecture='removable', theta='0', arm=ARMS[0], endpoint='T400')
    for field, expected, digits in (('source_delta_Lambda', -.06879, 5),
                                    ('native_baseline_Lambda', .22038, 5),
                                    ('symmetric_danger', -.06626, 5),
                                    ('symmetric_exposure', -.002525, 6)):
        if round(float(raw_zero[field]), digits) != expected:
            failures.append('Theta0 requested-value mismatch: ' + field)
    if round(zero['net'], 1) != -31.2:
        failures.append('Theta0 requested percentage mismatch')
    expected = {('removable', ARMS[0]): -3.45, ('persistent', ARMS[0]): .62,
                ('removable', ARMS[1]): -.98, ('persistent', ARMS[1]): 3.25}
    headlines = []
    for (architecture, arm), target in expected.items():
        cell = unique(cells, architecture=architecture, theta='1.5', arm=arm)
        headlines.append((architecture, arm, cell['net'], target))
        if round(cell['net'], 2) != target:
            failures.append('Theta1.5 requested percentage mismatch: ' + repr((architecture, arm)))
    assert len(cells) == 24 and len(tidy) == 72
    log = ['# Figure 6 verification log', '', 'Verification was performed before plotting.', '',
           'Only the three saved source CSVs below were read. No trajectories were run,',
           'extended or modified. Saved allocations and net effects were not recomputed;',
           'the only plotted transformation is 100 * saved_value / own baseline Lambda400.', '',
           '## Requested values', '',
           'Theta0 removable combined full pause:',
           '- Baseline Lambda400: ' + raw_zero['native_baseline_Lambda'],
           '- Net Delta Lambda: ' + raw_zero['source_delta_Lambda'],
           '- Symmetric danger: ' + raw_zero['symmetric_danger'],
           '- Symmetric exposure: ' + raw_zero['symmetric_exposure'],
           '- Net as percent of baseline: ' + f"{zero['net']:.9f}%", '',
           '| Theta1.5 cell | Net (% of baseline) | Requested rounded value |',
           '|---|---:|---:|']
    for architecture, arm, value, target in headlines:
        log.append(f'| {architecture}, {arm} | {value:+.9f}% | {target:+.2f}% |')
    log += ['', '## All-cell and source checks', '',
            '- 24 full-pause cells and 72 plotted channel values were selected.',
            '- All 12 persistent exposure allocations are exactly zero; zero-height bars are retained.',
            '- All D_sym + X_sym sums agree with saved net within absolute tolerance 1e-12.',
            '- Maximum absolute sum residual: ' + repr(max(residuals)) + '.',
            '- Saved intervention minus baseline agrees with saved net within the same tolerance.',
            '- ' + str(contrast_checks) + ' native-value bindings to SC-A3 contrasts.csv were checked.',
            '- SC-A5 theta0 values were used for both removable full-pause cells after binding to SC-A3.',
            '- SC-A5 theta0_decomposition.csv contains no persistent rows; persistent theta0 uses SC-A3.',
            '- Each cell is divided by its own theta/architecture baseline. The same baseline is used',
            '  for the danger bar, exposure bar and net marker within that cell.',
            '- Tiny signed floating-point values were retained; no zero snapping or allocation repair was applied.', '',
            '## Mismatches', '']
    log += ['- ' + failure for failure in failures] if failures else ['None. All requested checks passed.']
    log += ['', '## Input SHA256', '']
    log += ['- `' + name + '`: `' + digest + '`' for name, digest in hashes.items()]
    (HERE / 'FIGURE6_VERIFICATION_LOG.md').write_text('\n'.join(log) + '\n', encoding='ascii')
    if failures:
        raise ValueError('Verification mismatch; see FIGURE6_VERIFICATION_LOG.md. No figure was plotted.')
    with (HERE / (STEM + '.csv')).open('w', newline='', encoding='ascii') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(tidy[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(tidy)
    return cells, hashes


def make_figure(cells):
    plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'DejaVu Sans'],
                         'font.size': 8, 'axes.labelsize': 8, 'xtick.labelsize': 7.5,
                         'ytick.labelsize': 7.5, 'text.color': '#17212B',
                         'axes.labelcolor': '#17212B', 'svg.fonttype': 'none',
                         'axes.unicode_minus': False})
    fig, axes = plt.subplots(2, 2, sharey='row', figsize=tuple(x / 25.4 for x in SIZE_MM),
                             gridspec_kw=dict(left=.14, right=.97, bottom=.105,
                                              top=.875, hspace=.57, wspace=.13))
    for row_index, (arm, pause_label, limits) in enumerate(zip(ARMS,
             ('Combined pause', 'Capability-only pause'), ((-35, 7), (-27, 7)))):
        for column, architecture in enumerate(ARCHITECTURES):
            ax = axes[row_index, column]
            rows = [unique(cells, architecture=architecture, theta=theta, arm=arm) for theta in THETAS]
            x = list(range(len(THETAS)))
            # Adjacent bars are located around the unchanged categorical theta positions.
            ax.bar([i - .17 for i in x], [r['danger'] for r in rows], width=.30,
                   color=COLORS['danger'], edgecolor='none', zorder=3,
                   gid='danger_' + architecture + '_' + arm)
            ax.bar([i + .17 for i in x], [r['exposure'] for r in rows], width=.30,
                   color=COLORS['exposure'], edgecolor='none', zorder=3,
                   gid='exposure_' + architecture + '_' + arm)
            ax.plot(x, [r['net'] for r in rows], linestyle='None', marker='o',
                    color=COLORS['net'], markerfacecolor=COLORS['net'], markersize=4.0,
                    zorder=5, gid='net_' + architecture + '_' + arm)
            for i in (3, 4, 5):
                ax.annotate(format(rows[i]['net'], '+.2f') + '%',
                            xy=(i, rows[i]['net']),
                            xytext=(i, max(0, rows[i]['net'], rows[i]['danger'],
                                           rows[i]['exposure']) + 1.4),
                            textcoords='data', ha='center', va='bottom',
                            fontsize=6.5, color=COLORS['net'], zorder=6)
            ax.axhline(0, color='#52606D', linewidth=.9, zorder=4,
                       gid='zero_' + architecture + '_' + arm)
            ax.set_xlim(-.6, 5.6)
            ax.set_ylim(limits)
            ax.set_xticks(x, THETAS)
            ax.yaxis.set_major_locator(MultipleLocator(10))
            ax.set_xlabel('Safety coupling, \u03b8')
            stock_label = 'Removable stock' if architecture == 'removable' else 'Persistent stock (first unit persistent)'
            ax.set_title(stock_label + '\n' + pause_label, loc='left', fontsize=8.2, pad=10)
            ax.text(-.045, 1.125, 'ABCD'[row_index * 2 + column],
                    transform=ax.transAxes, ha='right', va='baseline',
                    fontsize=10, fontweight='bold')
            for side in ('top', 'right'):
                ax.spines[side].set_visible(False)
            for side in ('left', 'bottom'):
                ax.spines[side].set_color('#52606D')
            ax.tick_params(colors='#52606D', width=.7, length=3)
            ax.grid(axis='y', color='#D7E0E7', linewidth=.6)
            ax.set_axisbelow(True)
    fig.text(.032, .49, 'Change in cumulative hazard at step 400 (% of baseline)',
             rotation=90, va='center', ha='center', fontsize=8)
    fig.legend(handles=[Patch(facecolor=COLORS['danger'], label='Encounter danger'),
                        Patch(facecolor=COLORS['exposure'], label='Exposure'),
                        Line2D([], [], color=COLORS['net'], marker='o', linestyle='None',
                               label='Net change', markersize=4)],
               loc='upper center', bbox_to_anchor=(.555, .985), ncol=3, frameon=False,
               fontsize=8, handlelength=1.5, columnspacing=2)
    return fig


def geometry(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    text_boxes, outside = [], []
    for item in fig.findobj(matplotlib.text.Text):
        if not item.get_visible() or not item.get_text():
            continue
        box = item.get_window_extent(renderer)
        text_boxes.append((item.get_text(), box))
        if box.x0 < -.5 or box.y0 < -.5 or box.x1 > width + .5 or box.y1 > height + .5:
            outside.append(item.get_text())
    overlaps = []
    for i, (label, box) in enumerate(text_boxes):
        for other, second in text_boxes[i + 1:]:
            if min(box.x1, second.x1) - max(box.x0, second.x0) > .5 and min(box.y1, second.y1) - max(box.y0, second.y0) > .5:
                overlaps.append([label, other])
    return dict(text_outside_canvas=outside, overlapping_text_boxes=overlaps)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-only', action='store_true')
    args = parser.parse_args()
    if not Path(__file__).read_bytes().isascii():
        raise ValueError('Source code must be ASCII')
    cells, hashes = verify_and_extract()
    print('Pre-plot verification passed: 24 cells, 72 channel values, no mismatches.')
    if args.verify_only:
        return
    fig = make_figure(cells)
    qa = geometry(fig)
    if qa['text_outside_canvas'] or qa['overlapping_text_boxes']:
        raise ValueError('Layout check failed: ' + repr(qa))
    for row in (0, 1):
        assert fig.axes[row * 2].get_ylim() == fig.axes[row * 2 + 1].get_ylim()
    for ax in fig.axes:
        assert len(ax.patches) == 12
        assert len(ax.lines[0].get_xdata()) == 6 and ax.lines[0].get_linestyle() == 'None'
    fig.savefig(HERE / (STEM + '.svg'), facecolor='white', metadata={'Date': None})
    fig.savefig(HERE / (STEM + '.png'), dpi=DPI, facecolor='white')
    plt.close(fig)
    publication = Image.open(HERE / (STEM + '.png'))
    if any(abs(dpi - DPI) > .01 for dpi in publication.info['dpi']):
        raise ValueError('Unexpected PNG resolution')
    publication.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
    publication.save('/private/tmp/figure6_preview.png')
    svg = ET.parse(HERE / (STEM + '.svg')).getroot()
    text_count = len(svg.findall('.//{http://www.w3.org/2000/svg}text'))
    for name, digest in hashes.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Source file changed: ' + name)
    with (HERE / 'FIGURE6_VERIFICATION_LOG.md').open('a', encoding='ascii') as handle:
        handle.write('\n## Render checks\n\n')
        handle.write('- 178 x 160 mm; editable-text SVG; PNG at 600 dpi.\n')
        handle.write('- ' + str(text_count) + ' SVG text objects; ' + str(sum(1 for _ in svg.iter())) + ' total XML elements.\n')
        handle.write('- Shared y-axis limits within each row; six net markers and twelve signed bars per panel.\n')
        handle.write('- No text overlap or out-of-canvas text was detected.\n')
        handle.write('- Okabe-Ito blue/orange palette; filled dark net markers; no model imports.\n')
        handle.write('- All three source CSV SHA256 hashes are unchanged.\n')
        handle.write('- Panels are lettered A-D; Greek theta is rendered from an ASCII Unicode escape.\n')
        handle.write('- Signed net percentages at theta 1.5, 2 and 2.5 are labelled to two decimal places.\n')
        handle.write('- Encounter danger is used in the legend; original linear scales are retained.\n')
    print(json.dumps(qa))


if __name__ == '__main__':
    main()
