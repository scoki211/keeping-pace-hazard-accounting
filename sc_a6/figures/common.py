"""Saved-data access, figure serialization and presentation geometry checks."""
import csv
import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from PIL import Image
from . import style as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
THETA = (0., .5, .75, 1., 1.25, 1.5, 1.75, 2., 2.25, 2.5)
STOCK_THETA = (0., .5, 1., 1.5, 2., 2.5)
PSI = (0., .35, .7)
ARMS = ('combined_s0', 'capability_only_s0')
ARM_LABELS = dict(combined_s0='Combined pause', capability_only_s0='Capability-only pause')
VARIANT_LABELS = dict(V0='V0: capability-linked exposure', V1='V1: half-linked exposure', V2='V2: time-linked exposure')
BAR_LINTHRESH = .0001
MAP_LINTHRESH = .05
C1_HAZARD_TICKS = (-100., -10., -1., -.1, -.01, -.001, -.0001, 0., .0001, .001)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


@lru_cache(maxsize=32)
def read(name):
    with (ROOT/name).open(newline='') as f:
        return [dict(r, source_line=str(i)) for i, r in enumerate(csv.DictReader(f), 2)]


def unique(rows, **selectors):
    result = [r for r in rows if all((float(r[k]) == v if isinstance(v, (int, float))
                                     and not isinstance(v, bool) else r[k] == v)
                                    for k, v in selectors.items())]
    require(len(result) == 1, 'Missing/duplicate retained row: '+repr(selectors))
    return result[0]


def number(row, key):
    return float(row[key])


def mid(row, key):
    lo, hi = (number(row, key+suffix) for suffix in ('_lower', '_upper'))
    return (lo+hi)/2


def write(name, rows, fields=None):
    require(bool(rows) or fields is not None, 'Empty table without schema: '+name)
    fields = fields or list(rows[0])
    with (HERE/name).open('w', newline='', encoding='ascii') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        for row in rows:
            require(set(row) == set(fields), 'Unequal CSV schema: '+name)
            w.writerow(row)


def catpos(theta, grid=THETA):
    require(grid[0] <= theta <= grid[-1], 'Reference outside theta grid')
    return float(np.interp(theta, grid, np.arange(len(grid))))


def sci(x):
    return f'{x:g}'


def compact(x):
    result = f'{x:+#.2g}'.rstrip('.')
    return result.replace('e+0','e').replace('e-0','e-')


def set_symlog_row(axes, values, linthresh=BAR_LINTHRESH, ticks=None):
    lo, hi = min(values), max(values)
    lo, hi = min(lo*1.8, -linthresh*2), max(hi*1.8, linthresh*2)
    if ticks is None:
        ticks = [0.]
        for sign, maximum in ((-1, -lo), (1, hi)):
            last = int(math.floor(math.log10(maximum)))
            first = int(math.ceil(math.log10(linthresh)))
            candidates = list(range(last, first-1, -2))
            ticks.extend(sign*10.**k for k in candidates)
    ticks = sorted(t for t in ticks if lo <= t <= hi)
    for ax in axes:
        ax.set_yscale('symlog', linthresh=linthresh, linscale=1, base=10)
        ax.set_ylim(lo, hi)
        ax.set_yticks(ticks, [sci(v) for v in ticks])
        ax.minorticks_off()
    return lo, hi


def geometry(fig):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    boxes, outside = [], []
    for item in fig.findobj(matplotlib.text.Text):
        if not item.get_visible() or not item.get_text():
            continue
        box = item.get_window_extent(renderer)
        if not math.isfinite(box.x0+box.y0+box.x1+box.y1):
            continue
        boxes.append((item.get_text(), box))
        if box.x0 < -.7 or box.y0 < -.7 or box.x1 > width+.7 or box.y1 > height+.7:
            outside.append(item.get_text())
    overlaps = []
    for i, (text, b) in enumerate(boxes):
        for other, c in boxes[i+1:]:
            if min(b.x1,c.x1)-max(b.x0,c.x0) > .7 and min(b.y1,c.y1)-max(b.y0,c.y0) > .7:
                overlaps.append([text, other])
    return dict(outside_text=outside, overlapping_text=overlaps)


def save(fig, stem, rows, details):
    qa = geometry(fig)
    require(not qa['outside_text'], stem+' text outside canvas: '+repr(qa))
    require(not qa['overlapping_text'], stem+' text overlaps: '+repr(qa['overlapping_text'][:20]))
    write(stem+'_data.csv', rows)
    fig.savefig(HERE/(stem+'.svg'), metadata={'Date': None}, facecolor=s.WHITE)
    fig.savefig(HERE/(stem+'.pdf'), metadata={'CreationDate': None, 'ModDate': None}, facecolor=s.WHITE)
    fig.savefig(HERE/(stem+'.png'), dpi=300, facecolor=s.WHITE)
    plt.close(fig)
    with Image.open(HERE/(stem+'.png')) as im:
        require(all(abs(v-300)<.02 for v in im.info['dpi']), 'PNG is not 300 dpi')
        size, dpi = list(im.size), list(im.info['dpi'])
    raw = (HERE/(stem+'.pdf')).read_bytes()
    require(b'/Subtype /Image' not in raw, 'Raster image embedded in vector PDF '+stem)
    svg = ET.parse(HERE/(stem+'.svg')).getroot()
    ns = {'svg': 'http://www.w3.org/2000/svg'}
    svg_text = svg.findall('.//svg:text', ns)
    require(svg_text, 'SVG text is not editable: '+stem)
    require(not svg.findall('.//svg:image', ns), 'Raster image embedded in SVG '+stem)
    result = dict(status='PASS',figure=stem,width_mm=s.WIDTH_MM,plotted_rows=len(rows),
                  png_pixels=size,png_dpi=dpi,pdf_has_raster_images=False,
                  svg_has_raster_images=False,svg_editable_text_objects=len(svg_text),geometry=qa,**details)
    (HERE/(stem+'_validation.json')).write_text(json.dumps(result, indent=2)+'\n')
    return result


def c1_rows():
    return [r for r in read('sc_a6/c1_profiles.csv') if number(r,'alpha')==.7
            and number(r,'psi_tot')==.7 and r['law']=='independent' and r['arm'] in ARMS]


def plot_allocation(ax, cells, grid, phase_marks=False, threshold=None):
    x = list(range(len(grid)))
    danger = [r['danger'] for r in cells]
    exposure = [r['exposure'] for r in cells]
    net = [r['net'] for r in cells]
    residual = max(abs(d+e-n) for d,e,n in zip(danger,exposure,net))
    require(residual <= 1e-12, 'Allocation bars do not sum to net')
    ax.bar([i-.17 for i in x], danger, width=.30, color=s.COLORS['danger'],
           edgecolor='none', zorder=3, gid='danger')
    ax.bar([i+.17 for i in x], exposure, width=.30, color=s.COLORS['exposure'],
           edgecolor='none', zorder=3, gid='exposure')
    ax.plot(x, net, linestyle='None', marker='o', color=s.COLORS['net'],
            markerfacecolor=s.COLORS['net'], markersize=4., zorder=5, gid='net')
    ax.axhline(0, color=s.MUTED, linewidth=.9, zorder=4)
    ax.set_xlim(-.6, len(grid)-.4)
    ax.set_xticks(x, [sci(v) for v in grid])
    ax.set_xlabel('Safety elasticity, \u03b8')
    if len(grid)==10:
        ax.tick_params(axis='x', labelrotation=90)
    if phase_marks:
        for i, cell in enumerate(cells):
            if cell['phase']=='divergent':
                ax.plot(i, 1.015, marker='*', markersize=3.5, color=s.INK,
                        transform=ax.get_xaxis_transform(), clip_on=False, linestyle='None')
    if threshold is not None:
        ax.axvline(catpos(threshold, grid), color=s.RULE, linewidth=.8, zorder=1)
    s.axis(ax)
    return residual


def allocation_data(cells, panels, limits, linthresh=BAR_LINTHRESH):
    result=[]
    for cell in cells:
        common={k:v for k,v in cell.items() if k not in ['danger','exposure','net']}
        lo,hi=limits[cell['panel']]
        for channel in ['danger','exposure','net']:
            result.append(dict(**common,channel=channel,value=cell[channel],units='absolute_delta_Lambda',
                axis_transform='symlog_base10',axis_linthresh=linthresh,axis_linscale=1,
                axis_ymin=lo,axis_ymax=hi))
    return result
