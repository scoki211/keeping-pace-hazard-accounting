"""Presentation provenance, memo spot checks and allocation identities are checked."""
import ast
from collections import Counter
import csv
import json
import math
import re
import xml.etree.ElementTree as ET
from . import common as c, style as s, maps


def exported(name):
    with (c.HERE/name).open(newline='') as f:
        return list(csv.DictReader(f))


def close(a,b,tol=1e-12):
    c.require(abs(float(a)-float(b))<=tol,'Mismatch: '+repr((a,b)))


def spot_checks():
    terminal=exported('Figure_6_terminal.csv');checks=[]
    def row(variant,arm):
        return c.unique(terminal,variant=variant,arm=arm,onset=100,theta=1.5,exposure_family='exponential')
    for variant,arm,expected in [('V0','combined_s0',-.329),('V0','capability_only_s0',-.194),
                                  ('V1','capability_only_s0',.001),('V2','capability_only_s0',.218)]:
        r=row(variant,arm)
        pp=(c.number(r,'terminal_change_pp_lower')+c.number(r,'terminal_change_pp_upper'))/2
        c.require(round(pp,3)==expected,'Requested C1 headline spot check')
        checks.append(dict(quantity='C1 terminal change pp',variant=variant,arm=arm,
                            actual=pp,rounded=expected,status='PASS'))
    graded=c.unique(exported('Figure_S2_probability.csv'),onset=100,architecture='removable',
                    theta=1.5,arm='combined_s0')
    c.require(round(c.number(graded,'change_pp'),1)==-12.4,'Graded gate headline')
    checks.append(dict(quantity='Graded gate combined pause change pp',actual=graded['change_pp'],
                        rounded=-12.4,status='PASS'))
    reach=exported('Table_5_data.csv')
    for capability,uptake,expected in [('fixed_at_creation',0,2.63),('global',0,61.68),('fixed_at_creation',1,.89)]:
        r=c.unique(reach,capability_law=capability,uptake_a_tr=uptake,selection='maintained')
        c.require(round(c.number(r,'catastrophe_probability_pp'),2)==expected,'Reach headline')
        checks.append(dict(quantity='Reach absolute probability pp',capability=capability,
                           uptake=uptake,actual=r['catastrophe_probability_pp'],rounded=expected,status='PASS'))
    memo=(c.ROOT/'sc_a6/RESULTS_SC-A6.md').read_text()
    memo_checks=0
    for line in memo.splitlines():
        parts=[x.strip() for x in line.split('|')[1:-1]]
        if len(parts)==8 and parts[0] in ['V0','V1','V2'] and parts[1] in c.ARMS and parts[2] in ['T400','terminal']:
            r=row(parts[0],parts[1]);prefix='T400' if parts[2]=='T400' else 'terminal'
            def representative(value):
                if value.startswith('['):return sum(float(v) for v in value[1:-1].split(','))/2
                return float(value)
            for index,key,multiplier in [(3,prefix+'_delta_Lambda',1),(4,prefix+'_probability_B_pp',.01),
                                         (5,prefix+'_probability_I_pp',.01),(6,prefix+'_change_pp',.01)]:
                low=r[key+'_lower'];high=r[key+'_upper']
                if low!='' and high!='':
                    close(representative(parts[index]),(float(low)+float(high))/2*multiplier,1e-9)
                    memo_checks+=1
    c.require(memo_checks==48,'All C1 terminal/T400 headline overlaps checked')
    return checks,memo_checks


def allocations():
    result={}
    for number,expected in [('6',60),('S1',24),('S2',48)]:
        rows=exported('Figure_'+number+'_data.csv');groups={}
        for r in rows:
            key=(r['panel'],r['theta'])
            groups.setdefault(key,{})[r['channel']]=c.number(r,'value')
            c.require(r['units']=='absolute_delta_Lambda','Allocation is not absolute')
            c.require(r['axis_transform']=='symlog_base10','Allocation axis is not symlog')
            close(r['axis_linthresh'],c.BAR_LINTHRESH)
        residual=max(abs(v['danger']+v['exposure']-v['net']) for v in groups.values())
        c.require(len(groups)==expected and residual<=1e-12,'Allocation closure/coverage')
        result[number]=dict(cells=len(groups),max_residual=residual)
    return result


def presentation_checks(figures):
    expected_ticks=[-100,-10,-1,-.05,0,.05,1,10,100]
    _,norm,limit=maps.scale()
    close(limit,100)
    c.require(norm(10)<norm(50)<norm(99)<norm(100), 'High map values are saturated')
    for value in (.05,1,10,100):
        close(float(norm(value))+float(norm(-value)),1)
    for figure in ['5','S3']:
        c.require(figures[figure]['map_scale']['ticks_pp']==expected_ticks,
                  'Colour-bar ticks must be mirrored through zero')
    for ticks in figures['6']['y_ticks_by_row']:
        c.require(all(value in ticks for value in [-.001,-.0001,0,.0001,.001]),
                  'Small hazard ticks must appear on both sides of zero')
        c.require(all(value in ticks for value in [-100,-10,-1,-.1,-.01]),
                  'Large negative hazard decades are missing')
    svg_files=[];label_counts={}
    ns={'svg':'http://www.w3.org/2000/svg'}
    for figure in ['5','6','S1','S2','S3','S4']:
        path=c.HERE/('Figure_'+figure+'.svg')
        root=ET.parse(path).getroot()
        texts=[''.join(item.itertext()) for item in root.findall('.//svg:text',ns)]
        c.require(texts and not root.findall('.//svg:image',ns), 'SVG is not editable vector artwork')
        c.require('Safety coupling, \u03b8' not in texts and 'Exposure elasticity, \u03c8' not in texts,
                  'Outdated terminology remains in artwork')
        if figure in ['5','6','S3']:
            expected=2 if figure=='5' else 6 if figure=='6' else 8
            c.require(texts.count('Safety elasticity, \u03b8')==expected, 'Safety axis label count')
            if figure!='6':
                c.require(texts.count('Exposure coupling, \u03c8')==expected, 'Exposure axis label count')
            label_counts[figure]=expected
        svg_files.append(path.name)
    for filename in ['Figure_5_data.csv','Figure_S3_data.csv']:
        for row in exported(filename):
            if row.get('mark')=='regime_cell' and row['plotted_value']!='':
                c.require(not re.match(r'^[+-]\.',row['annotation']), 'Missing leading decimal zero')
                close(row['colour_vmin_pp'],-100);close(row['colour_vmax_pp'],100)
    layout=figures['5'].get('heatmap_layout')
    if layout is not None:
        c.require(layout['minimum_label_side_padding_pt']>0, 'Heatmap cell text lacks side padding')
    return dict(vector_svgs=svg_files,corrected_safety_axis_counts=label_counts,
                colour_ticks_pp=expected_ticks,colour_norm_symmetric=True,
                high_probability_changes_not_clipped=True,
                small_hazard_ticks_symmetric=True,leading_zeros_retained=True,
                Figure5_minimum_label_side_padding_pt=layout['minimum_label_side_padding_pt'] if layout else None)


def notes(figures):
    colour=figures['5']['map_scale']
    lines=['# SC-A6 figure notes - revised 18 November 2026','',
        'Scope: plotting and tabulation only. No trajectory, parameter or tail bound was recomputed. '+
        'All existing result files and other pre-existing files are checked against source_manifest.json.','',
        '## Style and exact palette','',
        'The encounter-law styles are imported from manuscript_figure_data/figure5_capability_safety_exposure_v2.py; '+
        'their equality with the original Figure 5 style dictionary is asserted. Allocation colours and the '+
        '178 mm width are imported from plot_figure6_restraint_channels.py. The current Figure 6 rcParams '+
        'are read directly from its function AST. No model code or source extraction function is executed.','',
        'Arial with DejaVu Sans fallback; font size8 pt, axis labels8 pt, tick labels7.5 pt; '+
        'panel letters10 pt bold at the retained offset(-0.045,1.125). Encounter lines1.25 pt, '+
        'zero lines0.8--0.9 pt, grid lines0.6 pt, net markers4 pt. Figure5 heatmap labels use6 pt; '+
        'S3 retains the6.5 pt annotation size. Both use '+
        '5.5 pt two-line both-divergent labels to fit ten categorical columns. '+
        'Dense ten-value allocation tick labels are rotated90 degrees.','',
        'The18 November Figure5 refinement widens panels A and B from0.38 to0.405 of the '+
        'figure width (6.6%) and increases their height from0.22 to0.235 (6.8%). '+
        'The leading zeros, figure size, panel C, colour scale and plotted values are retained. '+
        'The first render was accepted after visual inspection and overlap/clipping checks; '+
        'no further layout attempts were needed.','',
        'Every explicit colour is listed below; no new categorical colour is introduced.','',
        '| Use | Hex |','|---|---|']
    lines.extend('| '+name+' | '+value+' |' for name,value in s.palette().items())
    lines+=['','Regime fills are linear RGB interpolation of the existing teal, existing white '+
        'background and existing red. Intermediate shades are derived colours, not additional palette entries. '+
        'Null/unresolved and both-divergent cells have a grey fill and grey diagonal hatching; no numeric zero '+
        'is passed to the colour map for these cells. Null and unresolved are labelled "null" as requested; '+
        'their distinct retained statuses are preserved in the CSV.','',
        '| Encounter law | Marker | Line style |','|---|---|---|']
    lines.extend('| '+s.LABELS[law]+' | '+s.STYLES[law][1]+' | '+s.STYLES[law][2]+' |' for law in s.LAWS)
    lines+=['','## Axis transforms, limits and data fields','',
        'Every *_data.csv contains axis_transform and axis_linthresh columns. Regime rows additionally '+
        'contain colour_transform, colour_linthresh_pp, colour_vmin_pp and colour_vmax_pp. '+
        'Axis limits for allocation panels are included on each plotted channel record. '+
        'Figure6 also records its explicit tick list in axis_yticks. '+
        'The symlog base is10 and linscale is1 throughout.','',
        '| Figure | Axes / colour transform | Linear threshold | Limits |','|---|---|---|---|',
        '| 5 A-B | Evenly spaced categorical theta and psi; symlog colour | 0.05 percentage points | '+
        f'Colour [{colour["vmin_pp"]:.12g}, {colour["vmax_pp"]:.12g}] pp |',
        '| 5 C | Linear growth and linear change in probability | None | g:0.0085--0.0315; y:-0.43--3.8 pp |',
        '| 6 | Categorical theta; symlog absolute DeltaLambda | 0.0001 | Shared within pause row; per-panel limits in CSV |',
        '| S1 | Categorical theta; symlog absolute DeltaLambda | 0.0001 | Shared across architectures within pause row |',
        '| S2 | Categorical theta; symlog absolute DeltaLambda | 0.0001 | Shared across architectures and both onsets for the same pause arm |',
        '| S3 | Categorical theta and psi; same symlog colour as5 | 0.05 percentage points | Same colour limits as5 A-B |',
        '| S4 | Linear growth; log10 absolute catastrophe probability | None | g:0.037--0.083; y:0.1--100 absolute probability points |','',
        'Full width is178 mm for all figures. Heights: Figure5=178 mm, Figure6=178 mm, '+
        'S1=160 mm, S2=260 mm, S3=250 mm, S4=105 mm. Each PDF is vector, with no embedded '+
        'raster image; colour-bar meshes are explicitly kept vector. Every PNG is300 dpi. '+
        'Each figure also has a native SVG with editable text, vector marks and no embedded raster image.','',
        'Safety axes use "Safety elasticity, theta" and exposure axes use "Exposure coupling, psi", '+
        'with Greek symbols rendered in the artwork. Leading zeros are retained in all signed '+
        'decimal cell annotations, for example +0.38 and -0.065.','',
        'Figures5 and S3 share a fixed colour domain of -100 to +100 percentage points, '+
        'with mirrored ticks at +/-0.05, +/-1, +/-10 and +/-100, plus zero. Values between10 '+
        'and100 retain distinct colours; no observed value is clipped. Figure6 shows both signs '+
        'of0.0001 and0.001, zero, and negative decades0.01,0.1,1,10 and100.','',
        'Figure5C keeps the four capacity facets, their titles, growth ticks, law colours, markers, line '+
        'styles and two-column legend of retained Figure5A. Bounds are much narrower than the markers, '+
        'so no error bars are drawn. The largest interval width is recorded in validation.json.','',
        '## Thresholds, hatching and phase annotations','',
        'Solid ticks show theta* for alpha0.7; dashed ticks show alpha1.5. Their exact theta values are '+
        'mapped by piecewise linear interpolation between the categorical theta centres, never rounded '+
        'to a grid column. Independent and fixed-half use1+psi/alpha, commonality uses1. '+
        'For declining share these are the idiosyncratic-account thresholds; the separate common-account '+
        'threshold theta1 is dotted in S3. No unique declining-law total-effect threshold is asserted.','',
        'In Figure6 a small * above a theta column means "terminal: delay only": the matched baseline '+
        'and pause both diverge, despite finite T1000 values. The light vertical rule is the post-window '+
        'threshold: capability-only at2,1.5,1 under V0,V1,V2; combined at2.4,1.9,1.4. '+
        'These rules are predictions for post-window hazards, not boundaries for the net finite effect.','',
        '## Standalone S4','',
        'S4 is regenerated to match the full-width standalone style. All eight numeric values are copied '+
        'unchanged from the retained Figure5 v2 phase-value CSV and independently bound to SC-A2 sources. '+
        'The original log limits/ticks, terminal filled marks, destination hollow marks, endpoint line styles '+
        'and divergence annotation are retained. The two-law colour legend is supplied for standalone use. '+
        'Its probability axis uses absolute percent (0--100), never relative percent of a baseline.','',
        '## Companion tables and censoring','',
        'Figure_6_terminal.csv includes160 cells: V0/V1/V2 exponential and bounded V0(K1000), both '+
        'onsets100/200, both pause versions and all ten theta values, at the saved terminal and T400 endpoints. '+
        'Figure_S2_probability.csv contains48 graded-gate probability comparisons. Table_5_data.csv '+
        'contains all eight requested reach combinations.','',
        'Table_S_C2_data.csv contains192 rows. The saved base is deliberately repeated under each '+
        'factor at its base level so every OAT factor has a complete level series; no observations are averaged. '+
        'Table_S_delay_data.csv pivots both survival thresholds into480 full-setting rows. All source-law, '+
        'onset, architecture, exposure-family and stock-setting distinctions are retained. Blank delays '+
        'remain censored/undefined, not zero. Censor reasons and the evaluated horizon are kept per threshold.','',
        'Table_S_endpoint_data.csv groups the229 retained strict C1 endpoint comparisons by variant, '+
        'onset, arm and transition type. Table_S_endpoint_cases.csv lists every contributing comparison. '+
        'Counts are of endpoint comparisons, not deduplicated trajectories.','',
        '**B1 growth-rate comparisons contain no strict endpoint reversals.**','',
        'Captions have intentionally been left to the author. All derived quantities and transformations '+
        'are enumerated in DERIVED_QUANTITIES.md.']
    (c.HERE/'FIGURE_NOTES.md').write_text('\n'.join(lines)+'\n',encoding='ascii')


def main(figures):
    checks,memo_checks=spot_checks();closure=allocations()
    presentation=presentation_checks(figures)
    expected={'5':108,'6':180,'S1':72,'S2':144,'S3':240,'S4':8}
    for number,count in expected.items():
        rows=exported('Figure_'+number+'_data.csv')
        c.require(len(rows)==count,'Unexpected plotted data count')
        c.require(not any('relative' in key.lower() for key in rows[0]),'Relative quantity in plotted CSV')
        c.require(not any('baseline_percent' in str(value).lower() for r in rows for value in r.values()),'Normalized plot value')
    allmaps=exported('Figure_S3_data.csv');mainmaps=exported('Figure_5_data.csv')
    hatch_counts=Counter()
    for r in allmaps:
        mask=r['sign'] in ['null','unresolved'] or r['phase_B']==r['phase_I']=='divergent'
        c.require((r['hatch']=='True')==mask,'Incorrect hatching')
        c.require((r['plotted_value']=='')==mask,'Hatched value was coloured as zero')
        if mask:hatch_counts[r['annotation']]+=1
        for alpha,key in [(.7,'theta_star_alpha07'),(1.5,'theta_star_alpha15')]:
            expected_star=1 if r['law']=='perfect_common' else 1+c.number(r,'psi')/alpha
            close(r[key],expected_star)
        if not mask:
            close(r['plotted_value'],(float(r['delta_probability_pp_lower'])+float(r['delta_probability_pp_upper']))/2,1e-12)
    for r in mainmaps:
        if r['mark']=='regime_cell':
            rr=c.unique(allmaps,alpha=.7,law=r['law'],theta=float(r['theta']),psi=float(r['psi']))
            c.require(r['plotted_value']==rr['plotted_value'] and r['hatch']==rr['hatch'],'Main/supp map mismatch')
    comparison=[r for r in mainmaps if r['mark']=='encounter_law_line']
    widest=max(float(r['delta_probability_pp_upper'])-float(r['delta_probability_pp_lower']) for r in comparison)
    c.require(widest<1e-6,'Figure5C bounds not negligible at marker scale')
    native_bindings=0
    recovery=c.read('sc_a4/outputs/reach_endpoints.csv')
    audit=c.read('sc_a5/outputs/independent_pause_decomposition.csv')
    for r in exported('Figure_S1_data.csv'):
        if r['channel']!='net':
            continue
        arm=r['arm'].replace('_s0','_s0.0')
        old=c.unique(audit,theta=float(r['theta']),architecture=r['architecture'],arm=arm)
        close(r['value'],old['recomputed_delta_Lambda'])
        native_bindings+=1
        if r['architecture']=='persistent':
            for selector in ['maintained_half','uniform_units']:
                old=c.unique(recovery,theta=float(r['theta']),a=1,capability='global',selection=selector,arm=arm)
                close(r['value'],old['delta_Lambda'])
                native_bindings+=1
    terminal=exported('Figure_6_terminal.csv')
    c.require(len(terminal)==160,'Terminal companion coverage')
    c.require({r['onset'] for r in terminal}=={'100','200'},'Both onset sensitivities required')
    c.require(sum(r['exposure_family']=='bounded' for r in terminal)==40,'Forty bounded V0 cells required')
    all_pdf=[]
    for number in expected:
        p=c.HERE/('Figure_'+number+'.pdf')
        c.require(b'/Subtype /Image' not in p.read_bytes(),'Raster PDF')
        all_pdf.append(str(p.name))
    for path in c.HERE.glob('*.py'):
        c.require(path.read_bytes().isascii(),'Non-ASCII figure code '+path.name)
        ast.parse(path.read_text())
    c.require(sum(int(r['cases']) for r in exported('Table_S_endpoint_data.csv'))==229,'Endpoint aggregate does not sum to229')
    c.require(len(exported('Table_S_delay_data.csv'))==480,'Delay summary coverage')
    notes(figures)
    result=dict(status='PASS',headline_checks=checks,C1_memo_value_bindings=memo_checks,
        allocations=closure,S1_retained_SC_A4_SC_A5_bindings=native_bindings,plotted_row_counts=expected,map_hatching=dict(hatch_counts),
        maximum_Figure5C_probability_interval_width_pp=widest,
        C1_strict_endpoint_comparisons=229,B1_strict_reversals=0,
        vector_pdfs=all_pdf,presentation=presentation,all_scripts_ascii=True,new_trajectories=0,
        new_parameters=0,new_bounds=0)
    (c.HERE/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    figures={n:json.loads((c.HERE/('Figure_'+n+'_validation.json')).read_text()) for n in ['5','6','S1','S2','S3','S4']}
    main(figures)
