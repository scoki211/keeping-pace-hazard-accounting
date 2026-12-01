"""Render the prescribed Figure 5 from bound, retained-source data only."""
import argparse
import csv
import io
import json
from pathlib import Path
import time

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
STEM = 'figure5_capability_safety_exposure'
# Presentation settings are gathered here; scientific comparisons are fixed in the CSV.
SIZE_MM = (178, 224)
DPI = 600
FONT = ('Arial', 'Helvetica', 'DejaVu Sans')
INK, MUTED, RULE = '#17212B', '#52606D', '#D7E0E7'
LAWS = ('independent', 'fixed_half', 'declining_half', 'perfect_common')
STYLES = {
    'independent': ('#A64B3E', 'o', '-'),
    'fixed_half': ('#B48732', 's', '--'),
    'declining_half': ('#56699B', '^', ':'),
    'perfect_common': ('#3B6F73', 'D', '-.'),
}
LABELS = dict(zip(LAWS, ('Independent', 'Fixed half-idiosyncratic',
                         'Declining idiosyncratic', 'Common-only')))
SETTINGS = dict(left=.15, right=.965, top=.86, bottom=.07, hspace=.67,
                wspace=.17, font_size=8.5, marker_size=5.2, line_width=1.5,
                delta_ylim=(-.43, 3.8), delta_ticks=(0, 1, 2, 3),
                common_label_position=(.029, -.27))
B_ANNOTATIONS = dict(independent_terminal=(.0385, 35), divergence=(.084, 80),
                     destination_low=(.046, 19), destination_high=(.084, 19),
                     common_low=(.046, 3.6), common_high=(.078, 3.6))


def read_csv(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle))


def subset(rows, panel, law, K='', endpoint='terminal'):
    return sorted([r for r in rows if r['panel'] == panel and r['encounter_law'] == law
                   and r['K'] == str(K) and r['endpoint'] == endpoint], key=lambda r: float(r['g']))


def style_axis(ax):
    for edge in ('top', 'right'):
        ax.spines[edge].set_visible(False)
    for edge in ('bottom', 'left'):
        ax.spines[edge].set_color(MUTED)
    ax.tick_params(colors=MUTED, width=.7, length=3)
    ax.grid(axis='y', color=RULE, linewidth=.6)
    ax.set_axisbelow(True)
    ax.set_xlabel('Capability growth, g')


def series(ax, points, law, endpoint='terminal'):
    color, marker, line = STYLES[law]
    if points[0]['panel'] == 'B':
        line = 'None'
    x = [float(r['g']) for r in points]
    y = [float(r['plotted_representative']) for r in points]
    lower = [max(0, a - float(r['plotted_lower'])) for a, r in zip(y, points)]
    upper = [max(0, float(r['plotted_upper']) - a) for a, r in zip(y, points)]
    # Whiskers retain their actual bound widths; no statistical interval is implied.
    container = ax.errorbar(x, y, yerr=[lower, upper], color=color,
                           marker=marker, markersize=SETTINGS['marker_size'],
                           markeredgewidth=1.1, markerfacecolor='white' if endpoint == 'destination' else color,
                           linewidth=SETTINGS['line_width'], linestyle=line, capsize=2,
                           elinewidth=.8, clip_on=False, zorder=4)
    container.lines[0].set_gid(ax.get_label() + '_' + law + '_' + endpoint)
    return x, y


def delta_axis(ax):
    style_axis(ax)
    ax.set_xlim(.009, .0315)
    ax.set_xticks([.01, .02, .03], labels=['0.01', '0.02', '0.03'])
    ax.set_ylim(*SETTINGS['delta_ylim'])
    ax.set_yticks(SETTINGS['delta_ticks'])
    ax.axhline(0, color=MUTED, linewidth=.8, zorder=2, gid=ax.get_label() + '_zero_reference')


def panel_heading(fig, ax, letter, title, subtitle=None):
    position = ax.get_position()
    fig.text(.035, position.y1 + .030, letter, fontsize=12, fontweight='bold', va='bottom')
    fig.text(position.x0, position.y1 + .030, title, fontsize=10, fontweight='bold', va='bottom')
    if subtitle:
        fig.text(position.x0, position.y1 + .008, subtitle, fontsize=7.7, color=MUTED, va='bottom')


def annotate(ax, label, xy, position, color, **kwargs):
    kwargs.setdefault('ha', 'left')
    return ax.annotate(label, xy=xy, xytext=position, color=color, fontsize=7.5,
                       arrowprops=dict(arrowstyle='-', color=color, linewidth=.6),
                       va='center', **kwargs)


def make_figure(rows):
    if {p: sum(r['panel'] == p for r in rows) for p in 'ABC'} != dict(A=12, B=6, C=36):
        raise ValueError('Prescribed panel counts differ')
    plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': list(FONT),
                         'font.size': SETTINGS['font_size'], 'axes.labelsize': 8.5,
                         'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5,
                         'text.color': INK, 'axes.labelcolor': INK,
                         'axes.linewidth': .8, 'svg.fonttype': 'none', 'pdf.fonttype': 42,
                         'axes.unicode_minus': True, 'path.simplify': False})
    fig = plt.figure(figsize=tuple(x / 25.4 for x in SIZE_MM))
    grid = fig.add_gridspec(3, 3, height_ratios=(1, 1.3, 1),
                           **{k: SETTINGS[k] for k in ('left', 'right', 'top', 'bottom', 'hspace', 'wspace')})
    a = fig.add_subplot(grid[0, :], label='panel_A')
    b = fig.add_subplot(grid[1, :], label='panel_B')
    c = [fig.add_subplot(grid[2, i], label='panel_C_K' + str(K)) for i, K in enumerate((100, 1000, 10000))]
    fig.suptitle('Capability-linked safety and cumulative risk', x=.15, y=.989,
                 ha='left', fontsize=11, fontweight='bold')
    handles = [Line2D([], [], color=STYLES[law][0], marker=STYLES[law][1],
                      linestyle=STYLES[law][2], label=LABELS[law], markersize=5,
                      linewidth=1.5) for law in LAWS]
    fig.legend(handles=handles, loc='upper left', bbox_to_anchor=(.14, .966),
               ncol=2, frameon=False, fontsize=8, handlelength=2.7, columnspacing=2.0,
               labelspacing=.65)
    delta_axis(a)
    a.set_ylabel('Change in terminal\ncatastrophe probability\nfrom own g = 0.01 baseline (pp)', fontsize=8)
    for law in LAWS:
        x, y = series(a, subset(rows, 'A', law), law)
        if law == 'perfect_common':
            a.annotate('Common-only: ' + f'{y[-1]:.3f} pp'.replace('-', '−'), (x[-1], y[-1]),
                       xytext=SETTINGS['common_label_position'], textcoords='data',
                       ha='right', va='center', color=STYLES[law][0], fontsize=7.5)
    panel_heading(fig, a, 'A', 'Dependence changes whether faster growth raises risk',
                  'Exponential exposure; cumulative hazard is finite in all 12 cases')
    style_axis(b)
    b.set_xlim(.036, .086)
    b.set_xticks([.04, .08], labels=['0.04', '0.08'])
    b.set_ylim(0, 100)
    b.set_yticks([0, 25, 50, 75, 100])
    b.set_ylabel('Model catastrophe\nprobability (%)')
    for law, endpoint in [('independent', 'terminal'), ('independent', 'destination'), ('perfect_common', 'terminal')]:
        series(b, subset(rows, 'B', law, endpoint=endpoint), law, endpoint)
    b.legend(handles=[Line2D([], [], color=MUTED, marker='o', linestyle='None', markersize=4.5,
                             label='Terminal (filled)'),
                      Line2D([], [], color=MUTED, marker='o', markerfacecolor='white', linestyle='None',
                             markersize=4.5, label='Destination (hollow)')],
             loc='upper left', ncol=2, frameon=False, fontsize=7.2, handlelength=2.2)
    it = subset(rows, 'B', 'independent')
    dest = subset(rows, 'B', 'independent', endpoint='destination')
    ct = subset(rows, 'B', 'perfect_common')
    annotate(b, f"Independent: {float(it[0]['plotted_representative']):.2f}%\nFinite cumulative hazard",
             (.04, float(it[0]['plotted_representative'])), B_ANNOTATIONS['independent_terminal'], STYLES['independent'][0])
    for i, suffix in enumerate(('low', 'high')):
        annotate(b, f"Destination: {float(dest[i]['plotted_representative']):.2f}%",
                 (float(dest[i]['g']), float(dest[i]['plotted_representative'])),
                 B_ANNOTATIONS['destination_' + suffix], STYLES['independent'][0],
                 ha='left' if i == 0 else 'right')
        annotate(b, f"Common-only: {float(ct[i]['plotted_representative']):.3f}%",
                 (float(ct[i]['g']), float(ct[i]['plotted_representative'])),
                 B_ANNOTATIONS['common_' + suffix], STYLES['perfect_common'][0],
                 ha='left' if i == 0 else 'right')
    annotate(b, 'Independent: 100%\nDivergent cumulative hazard', (.08, 100), B_ANNOTATIONS['divergence'],
             STYLES['independent'][0], ha='right')
    panel_heading(fig, b, 'B', 'Destination risk can conceal a phase difference')
    for ax, K in zip(c, (100, 1000, 10000)):
        delta_axis(ax)
        ax.set_title(f'K = {K:,}', fontsize=8.5, pad=9)
        ax.set_xlabel('Growth, g', fontsize=8)
        if K == 100:
            ax.set_ylabel('Change in terminal\ncatastrophe probability\nfrom own g = 0.01 baseline (pp)', fontsize=8)
        else:
            ax.tick_params(labelleft=False)
        for law in LAWS:
            x, y = series(ax, subset(rows, 'C', law, K), law)
            if law == 'perfect_common':
                ax.annotate(f'{y[-1]:.3f} pp'.replace('-', '−'), (x[-1], y[-1]),
                            xytext=SETTINGS['common_label_position'], textcoords='data',
                            ha='right', va='center', color=STYLES[law][0], fontsize=7.2)
    position = c[0].get_position()
    fig.text(.035, position.y1 + .048, 'C', fontsize=12, fontweight='bold', va='bottom')
    fig.text(position.x0, position.y1 + .048, 'Bounded exposure preserves the risk ordering',
             fontsize=10, fontweight='bold', va='bottom')
    fig.text(position.x0, position.y1 + .029, 'Logistic exposure; cumulative hazard is finite in all 36 cases',
             fontsize=7.7, color=MUTED, va='bottom')
    return fig


def geometry(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    violations = []
    text_boxes = []
    for item in fig.findobj(matplotlib.text.Text):
        if not item.get_visible() or not item.get_text():
            continue
        box = item.get_window_extent(renderer)
        text_box = matplotlib.text.Text.get_window_extent(item, renderer)
        text_boxes.append((item.get_text(), text_box))
        if box.x0 < -.5 or box.y0 < -.5 or box.x1 > width + .5 or box.y1 > height + .5:
            violations.append(dict(text=item.get_text(), bbox=list(box.bounds)))
    overlaps = []
    for i, (first, box) in enumerate(text_boxes):
        for second, other in text_boxes[i + 1:]:
            if min(box.x1, other.x1) - max(box.x0, other.x0) > .5 and min(box.y1, other.y1) - max(box.y0, other.y0) > .5:
                overlaps.append([first, second])
    return dict(canvas_pixels_at_layout_dpi=[width, height], text_outside_canvas=violations,
                overlapping_text_boxes=overlaps,
                panel_C_shared_scales=all(ax.get_ylim() == fig.axes[2].get_ylim()
                                          and ax.get_xlim() == fig.axes[2].get_xlim() for ax in fig.axes[2:]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, default=HERE / (STEM + '.csv'))
    parser.add_argument('--output-dir', type=Path, default=HERE)
    args = parser.parse_args()
    started = time.perf_counter()
    fig = make_figure(read_csv(args.csv))
    qa = geometry(fig)
    if qa['text_outside_canvas']:
        raise ValueError('Text outside canvas: ' + repr(qa['text_outside_canvas']))
    outputs = []
    for suffix in ('svg', 'png', 'pdf'):
        path = args.output_dir / (STEM + '.' + suffix)
        if suffix == 'svg':
            stream = io.StringIO()
            fig.savefig(stream, format='svg', facecolor='white', metadata={'Date': None})
            path.write_text('\n'.join(line.rstrip() for line in stream.getvalue().splitlines()) + '\n')
        else:
            fig.savefig(path, dpi=DPI, facecolor='white')
        outputs.append(str(path))
    plt.close(fig)
    qa.update(render_seconds=time.perf_counter() - started, figure_size_mm=SIZE_MM,
              publication_png_dpi=DPI, outputs=outputs, encodings=STYLES,
              new_scientific_trajectories=0)
    (args.output_dir / 'figure5_render.json').write_text(json.dumps(qa, indent=2) + '\n')
    print(json.dumps(qa, indent=2))


if __name__ == '__main__':
    main()
