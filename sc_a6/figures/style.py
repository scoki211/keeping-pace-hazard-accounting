"""Manuscript style constants are imported without result extraction."""
import ast
import inspect
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_hex
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from manuscript_figure_data import figure5_capability_safety_exposure as old5
from manuscript_figure_data import figure5_capability_safety_exposure_v2 as old5v2
from manuscript_figure_data import plot_figure6_restraint_channels as old6

LAWS = old5v2.LAWS
LABELS = dict(zip(LAWS, old5v2.LABELS))
STYLES = old5v2.STYLES
COLORS = old6.COLORS
INK, MUTED, RULE = old5.INK, old5.MUTED, old5.RULE
WHITE = to_hex('white').upper()
WIDTH_MM = old6.SIZE_MM[0]
assert STYLES == old5.STYLES
assert COLORS['danger'] == STYLES['independent'][0]
assert COLORS['net'] == INK
RC = next(ast.literal_eval(n.args[0]) for n in ast.walk(ast.parse(inspect.getsource(old6.make_figure)))
          if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
          and n.func.attr == 'update')
RC.update({'pdf.fonttype': 42, 'ps.fonttype': 42, 'savefig.facecolor': WHITE,
           'svg.fonttype': 'none', 'svg.hashsalt': 'sc_a6_figures'})


def apply():
    plt.rcParams.update(RC)


def axis(ax):
    for edge in ('top', 'right'):
        ax.spines[edge].set_visible(False)
    for edge in ('bottom', 'left'):
        ax.spines[edge].set_color(MUTED)
    ax.tick_params(colors=MUTED, width=.7, length=3)
    ax.grid(axis='y', color=RULE, linewidth=.6)
    ax.set_axisbelow(True)


def panel(ax, letter, title):
    ax.set_title(title, loc='left', fontsize=8.2, pad=10)
    ax.text(-.045, 1.125, letter, transform=ax.transAxes, ha='right',
            va='baseline', fontsize=10, fontweight='bold', color=INK)


def law_handles():
    return [Line2D([], [], color=STYLES[law][0], marker=STYLES[law][1],
                   linestyle=STYLES[law][2], label=LABELS[law],
                   markersize=4.5, linewidth=1.25) for law in LAWS]


def allocation_handles():
    return [Patch(facecolor=COLORS['danger'], label='Encounter danger'),
            Patch(facecolor=COLORS['exposure'], label='Exposure'),
            Line2D([], [], color=COLORS['net'], marker='o', linestyle='None',
                   label='Net change', markersize=4)]


def palette():
    return dict(ink=INK, muted_and_hatch=MUTED, grid_and_hatched_fill=RULE,
                neutral_and_background=WHITE,
                **{law: STYLES[law][0] for law in LAWS},
                danger_allocation=COLORS['danger'], exposure_allocation=COLORS['exposure'])
