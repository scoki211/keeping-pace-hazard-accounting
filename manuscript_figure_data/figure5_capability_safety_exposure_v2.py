"""Render versioned Figure 5 using saved probabilities only."""
import csv
import hashlib
import json
from decimal import Decimal, getcontext
from pathlib import Path
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STEM = 'figure5_capability_safety_exposure_v2'
LAWS = ('independent', 'fixed_half', 'declining_half', 'perfect_common')
LABELS = ('Independent', 'Fixed half-idiosyncratic',
          'Declining idiosyncratic', 'Perfect commonality')
STYLES = dict(zip(LAWS, (('#A64B3E', 'o', '-'), ('#B48732', 's', '--'),
                        ('#56699B', '^', ':'), ('#3B6F73', 'D', '-.'))))
getcontext().prec = 60


def read_csv(path):
    with (ROOT / path).open(newline='') as handle:
        return list(csv.DictReader(handle))


def write_csv(name, rows):
    with (HERE / name).open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def probability(row):
    lower = Decimal(1) - Decimal(row['S_infinity_upper'])
    upper = Decimal(1) - Decimal(row['S_infinity_lower'])
    return lower, upper, (lower + upper) / 2


def extract():
    exponential = read_csv('sc_a2/outputs/terminal_bounds.csv')
    logistic = read_csv('sc_a4/outputs/logistic_bounds.csv')
    endpoints = read_csv('sc_a2/outputs/endpoints.csv')

    def terminal(K, g, law):
        source = logistic if K else exponential
        matches = [r for r in source if float(r['g']) == g
                   and r['dependence'] == law and r['prefix_T'] == '1000'
                   and (int(r['K']) == K if K else
                        float(r['theta']) == 1.5 and float(r['psi']) == .7)]
        assert len(matches) == 1
        return matches[0]

    relative = []
    for K in (100, 1000, 10000, 0):
        for law in LAWS:
            baseline = probability(terminal(K, .01, law))
            for g in (.01, .02, .03):
                row = terminal(K, g, law)
                low, high, mid = probability(row)
                # Conservative ratio bounds are retained from the saved intervals.
                rlow = 100 * (low / baseline[1] - 1) if g != .01 else Decimal(0)
                rhigh = 100 * (high / baseline[0] - 1) if g != .01 else Decimal(0)
                relative.append(dict(capacity=str(K) if K else 'unbounded',
                                     encounter_law=law, g=g,
                                     relative_change_percent=str(100 * (mid / baseline[2] - 1)),
                                     relative_change_lower=str(rlow), relative_change_upper=str(rhigh),
                                     terminal_probability=str(mid), baseline_probability=str(baseline[2]),
                                     source_csv='sc_a4/outputs/logistic_bounds.csv' if K else 'sc_a2/outputs/terminal_bounds.csv',
                                     case_id=row['case_id']))
    phase = []
    for law in ('independent', 'perfect_common'):
        for endpoint in ('terminal', 'destination'):
            for g in (.04, .08):
                if endpoint == 'terminal':
                    row = terminal(0, g, law)
                    low, high, mid = probability(row)
                    source = 'sc_a2/outputs/terminal_bounds.csv'
                else:
                    matches = [r for r in endpoints if r['group'] == 'exemplar'
                               and float(r['g']) == g and r['dependence'] == law
                               and r['endpoint'] == 'destination']
                    assert len(matches) == 1
                    row = matches[0]
                    low = high = mid = Decimal(1) - Decimal(row['S'])
                    source = 'sc_a2/outputs/endpoints.csv'
                phase.append(dict(encounter_law=law, endpoint=endpoint, g=g,
                                  probability_percent=str(100 * mid),
                                  lower_percent=str(100 * low), upper_percent=str(100 * high),
                                  source_csv=source, case_id=row['case_id']))
    # The requested comparisons are checked before any artwork is rendered.
    verification = []
    for g in (.01, .02, .03):
        ref = terminal(0, g, 'perfect_common')
        for K in (100, 1000, 10000):
            row = terminal(K, g, 'perfect_common')
            assert all(row[k] == ref[k] for k in ('S_infinity_lower', 'S_infinity_upper'))
    expected = {('independent', 'terminal'): ((13.40, 100), 2),
                ('independent', 'destination'): ((8.97, 9.50), 2),
                ('perfect_common', 'terminal'): ((.280, .199), 3)}
    for (law, endpoint), (values, digits) in expected.items():
        series = [r for r in phase if r['encounter_law'] == law and r['endpoint'] == endpoint]
        for row, value in zip(series, values):
            assert round(float(row['probability_percent']), digits) == value
            verification.append(dict(law=law, endpoint=endpoint, g=row['g'], match=True))
    assert len(relative) == 48 and len(phase) == 8
    write_csv('figure5_v2_relative_changes.csv', relative)
    write_csv('figure5_v2_phase_values.csv', phase)
    return relative, phase, verification


def plot(relative, phase):
    plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'DejaVu Sans'],
                         'font.size': 8, 'axes.labelsize': 8,
                         'xtick.labelsize': 7, 'ytick.labelsize': 7,
                         'svg.fonttype': 'none', 'axes.unicode_minus': False,
                         'text.color': '#17212B', 'axes.labelcolor': '#17212B'})
    fig = plt.figure(figsize=(178 / 25.4, 178 / 25.4))
    grid = fig.add_gridspec(2, 4, left=.14, right=.965, top=.795, bottom=.085,
                           hspace=.65, wspace=.19, height_ratios=(1, 1.35))
    facets = []
    for i, (K, title) in enumerate(zip(('100', '1000', '10000', 'unbounded'),
                                      ('K = 100', 'K = 1,000', 'K = 10,000', 'Exponential\n(unbounded)'))):
        ax = fig.add_subplot(grid[0, i], sharey=facets[0] if facets else None)
        facets.append(ax)
        ax.set_title(title, fontsize=8, pad=9)
        ax.set_xlim(.0085, .0315)
        ax.set_xticks([.01, .02, .03], ['0.01', '0.02', '0.03'])
        ax.set_ylim(-26, 66)
        ax.set_yticks([-20, 0, 20, 40, 60])
        ax.set_xlabel('Growth rate, g')
        ax.axhline(0, color='#52606D', linewidth=.8, gid='zero_reference_' + K)
        if i == 0:
            ax.set_ylabel('Relative change in terminal\ncatastrophe probability (%)')
        else:
            ax.tick_params(labelleft=False)
        for law in LAWS:
            rows = [r for r in relative if r['capacity'] == K and r['encounter_law'] == law]
            color, marker, line = STYLES[law]
            mid = [float(r['relative_change_percent']) for r in rows]
            ax.errorbar([r['g'] for r in rows], mid,
                        yerr=[[max(0, y - float(r['relative_change_lower'])) for y, r in zip(mid, rows)],
                              [max(0, float(r['relative_change_upper']) - y) for y, r in zip(mid, rows)]],
                        color=color, marker=marker, linestyle=line, markersize=4,
                        linewidth=1.25, capsize=1.5, elinewidth=.6,
                        gid='relative_' + K + '_' + law)
    b = fig.add_subplot(grid[1, :])
    b.set_yscale('log')
    b.set_ylim(.1, 100)
    b.set_yticks([.1, 1, 10, 100], ['0.1', '1', '10', '100'])
    b.minorticks_off()
    b.set_xlim(.037, .083)
    b.set_xticks([.04, .08], ['0.04', '0.08'])
    b.set_xlabel('Growth rate, g')
    b.set_ylabel('Catastrophe probability (%)')
    for law in ('independent', 'perfect_common'):
        for endpoint in ('destination', 'terminal'):
            rows = [r for r in phase if r['encounter_law'] == law and r['endpoint'] == endpoint]
            color, marker, _ = STYLES[law]
            b.plot([r['g'] for r in rows], [float(r['probability_percent']) for r in rows],
                   color=color, marker=marker, markerfacecolor=color if endpoint == 'terminal' else 'white',
                   markeredgewidth=1.1, linestyle='-' if endpoint == 'terminal' else '--',
                   linewidth=1.4, markersize=3.8 if endpoint == 'terminal' else 6.2, clip_on=False,
                   gid='phase_' + law + '_' + endpoint)
    b.annotate('Terminal: 100% (divergent)', (.08, 100), xytext=(-7, -12),
               textcoords='offset points', ha='right', va='top', fontsize=8, color=STYLES['independent'][0])
    b.legend(handles=[Line2D([], [], color='#52606D', marker='o', linestyle='-', label='Terminal (filled)'),
                      Line2D([], [], color='#52606D', marker='o', markerfacecolor='white', linestyle='--',
                             label='Destination (hollow)')],
             loc='center left', bbox_to_anchor=(.06, .52), frameon=False, fontsize=7.5)
    for ax in facets + [b]:
        for edge in ('top', 'right'):
            ax.spines[edge].set_visible(False)
        for edge in ('bottom', 'left'):
            ax.spines[edge].set_color('#52606D')
        ax.tick_params(colors='#52606D', width=.7, length=3)
        ax.grid(axis='y', color='#D7E0E7', linewidth=.6)
        ax.set_axisbelow(True)
    fig.legend(handles=[Line2D([], [], color=STYLES[law][0], marker=STYLES[law][1],
                               linestyle=STYLES[law][2], label=label, markersize=4.5)
                        for law, label in zip(LAWS, LABELS)],
               loc='upper left', bbox_to_anchor=(.13, .987), frameon=False,
               ncol=2, fontsize=8, handlelength=2.6, columnspacing=2)
    for ax, letter, title, offset in ((facets[0], 'A', 'Change with growth rate by capacity and encounter law', .075),
                                      (b, 'B', 'Terminal versus destination catastrophe probability', .035)):
        y = ax.get_position().y1 + offset
        fig.text(.035, y, letter, fontsize=12, fontweight='bold', va='bottom')
        fig.text(.14, y, title, fontsize=9, fontweight='bold', va='bottom')
    return fig


def geometry(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    boxes = []
    outside = []
    for text in fig.findobj(matplotlib.text.Text):
        if text.get_visible() and text.get_text():
            box = matplotlib.text.Text.get_window_extent(text, renderer)
            boxes.append((text.get_text(), box))
            if box.x0 < -.5 or box.y0 < -.5 or box.x1 > width + .5 or box.y1 > height + .5:
                outside.append(text.get_text())
    overlaps = []
    for i, (label, box) in enumerate(boxes):
        for other, second in boxes[i + 1:]:
            if min(box.x1, second.x1) - max(box.x0, second.x0) > .5 and min(box.y1, second.y1) - max(box.y0, second.y0) > .5:
                overlaps.append([label, other])
    return dict(text_outside_canvas=outside, overlapping_text_boxes=overlaps)


def main():
    relative, phase, checks = extract()
    fig = plot(relative, phase)
    qa = geometry(fig)
    assert not qa['text_outside_canvas'], qa
    assert not qa['overlapping_text_boxes'], qa
    assert all(ax.get_ylim() == fig.axes[0].get_ylim() for ax in fig.axes[:4])
    assert fig.axes[-1].get_yscale() == 'log'
    fig.savefig(HERE / (STEM + '.svg'), metadata={'Date': None})
    fig.savefig(HERE / (STEM + '.png'), dpi=600, facecolor='white')
    plt.close(fig)
    image = Image.open(HERE / (STEM + '.png'))
    assert all(abs(value - 600) < .01 for value in image.info['dpi'])
    image.resize((1400, 1400), Image.Resampling.LANCZOS).save(HERE / 'figure5_v2_preview.png')
    svg = ET.parse(HERE / (STEM + '.svg')).getroot()
    qa.update(svg_text_objects=len(svg.findall('.//{http://www.w3.org/2000/svg}text')),
              svg_total_elements=sum(1 for _ in svg.iter()), png_size=list(image.size),
              png_dpi=list(image.info['dpi']), row_1_points=48, phase_points=8,
              phase_verification=checks, new_trajectories=0,
              source_code_ascii=Path(__file__).read_bytes().isascii())
    assert qa['source_code_ascii'] and qa['svg_text_objects'] > 0
    inventory = json.loads((HERE / 'figure5_v2_verification.json').read_text())
    for item in inventory['protected_inputs']:
        assert hashlib.sha256((ROOT / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']
    qa['protected_files_unchanged'] = len(inventory['protected_inputs'])
    (HERE / 'figure5_v2_validation.json').write_text(json.dumps(qa, indent=2) + '\n')
    print(json.dumps(qa, indent=2))


if __name__ == '__main__':
    main()
