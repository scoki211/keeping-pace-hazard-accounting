"""Non-model checks of copied hashes, syntax, data and retained arithmetic. No scientific imports."""
import argparse
import ast
import collections
import csv
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]


def run(hashes_only=False):
    counts=collections.Counter()
    def check(condition,group):
        if not condition:raise AssertionError(group)
        counts[group]+=1
    manifest=json.loads((ROOT/'REPLICATION_MANIFEST.json').read_text())
    for r in manifest['files']:
        path=ROOT/r['destination_path']
        check(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==r['copied_sha256'],'file_hashes')
        if r['source_relative_path'] is not None:
            check(r['source_sha256']==r['copied_sha256'],'copy_identity')
    if hashes_only:return dict(status='PASS',checks=dict(counts),python=sys.version.split()[0])
    csvs={}
    for p in ROOT.rglob('*'):
        if not p.is_file() or any(part in {'runs', '.git', '.venv'} for part in p.relative_to(ROOT).parts):continue
        if p.suffix=='.py':
            ast.parse(p.read_text(),filename=str(p));compile(p.read_text(),str(p),'exec');counts['python_syntax']+=1
        elif p.suffix=='.json':json.loads(p.read_text());counts['json_parse']+=1
        elif p.suffix=='.csv':
            with p.open(newline='') as f:
                reader=csv.DictReader(f);table=list(reader)
                check(reader.fieldnames is not None and len(reader.fieldnames)==len(set(reader.fieldnames)),'csv_headers')
                check(all(None not in r and all(v is not None for v in r.values()) for r in table),'csv_record_width')
                csvs[str(p.relative_to(ROOT))]=table
    def table(p):return csvs[p]
    for p,n in [('nonbinary_exposure_m3f2/results.csv',12),('survival_mass_m3g2b/results.csv',14),
                ('common_mode_dependence_m3h2b/results.csv',7),('persistent_danger_m3i2/results.csv',3),
                ('scalable_remediation_m3j2/results.csv',3),('sc_a1/outputs/cases.csv',312),
                ('sc_a2/outputs/endpoints.csv',840),('sc_a3/outputs/endpoints.csv',84),
                ('sc_a3/outputs/decomposition.csv',72),('sc_a4/outputs/logistic_endpoints.csv',108),
                ('sc_a4/outputs/reach_endpoints.csv',504),('sc_a4/outputs/reach_effects.csv',432),
                ('sc_a5/outputs/logistic_cutoff_accounting.csv',36),('sc_a5/outputs/logistic_adjacent_cutoff_differences.csv',24)]:
        check(len(table(p))==n,'frozen_inventory_counts')
    for r in table('sc_a3/outputs/decomposition.csv'):
        for a,b in [('danger_first','exposure_second'),('exposure_first','danger_second'),('symmetric_danger','symmetric_exposure')]:
            check(math.isclose(float(r[a])+float(r[b]),float(r['delta_Lambda']),rel_tol=1e-10,abs_tol=1e-12),'allocation_closure')
        if r['architecture']=='persistent':check(float(r['symmetric_exposure'])==0,'persistent_exposure_null')
    for r in table('sc_a4/outputs/reach_effects.csv'):
        check(math.isclose(float(r['symmetric_danger'])+float(r['symmetric_selection']),float(r['delta_Lambda']),rel_tol=1e-10,abs_tol=1e-12),'reach_allocation_closure')
    for p in ['sc_a2/outputs/terminal_bounds.csv','sc_a4/outputs/logistic_bounds.csv']:
        for r in table(p):
            lo,hi=float(r['Lambda_infinity_lower']),float(r['Lambda_infinity_upper'])
            sl,su=float(r['S_infinity_lower']),float(r['S_infinity_upper'])
            check(0<=lo<=hi and 0<=sl<=su<=1,'terminal_interval_order')
            check(math.isclose(math.exp(-hi),sl,rel_tol=1e-10,abs_tol=1e-12),'terminal_survival_transform')
    cutoff=table('sc_a5/outputs/logistic_cutoff_accounting.csv')
    check(all(r['pre_Lambda_exact']=='' and r['exact_cutoff_cumulative_present']=='False' for r in cutoff),'cutoff_missing_exact_preserved')
    check(sum(r['cutoff_beyond_prefix']=='True' for r in cutoff)==4,'cutoff_beyond_prefix')
    check(min(float(r['pre_fraction_lower']) for r in cutoff)>=.9933,'cutoff_lower_fraction')
    for r in table('sc_a5/outputs/logistic_adjacent_cutoff_differences.csv'):
        check(r['pre_direction']==r['terminal_direction'] and r['post_direction']=='increase','cutoff_directions')
    # Check analytic labels against frozen classifications and retained rate accounts, without paths.
    for directory,analytic in [('nonbinary_exposure_m3f2','m3f2_analytic_classification_v1_0.json'),('common_mode_dependence_m3h2b','m3h2b_analytic_classification_v1_0.json')]:
        classes={r['cell_id']:r['classification'] for r in json.loads((ROOT/analytic).read_text())['classifications']}
        for r in table(directory+'/results.csv'):check(r['analytic_class']==classes[r['cell_id']],'foundational_analytic_labels')
    for r in table('sc_a2/outputs/endpoints.csv'):
        beta=Decimal(r['beta']);dep=r['dependence']
        margin=beta if dep=='perfect_common' else Decimal(r['declining_margin']) if dep=='declining_half' else Decimal(r['independent_margin'])
        expected=('divergent_eventual_saturation' if beta<0 else 'divergent_constant_marginal' if beta==0 else 'convergent' if margin>0 else 'divergent_comparable_equality' if margin==0 else 'divergent_idiosyncratic_account')
        check(r['analytic_phase']==expected,'normalised_analytic_phase')
    for r in table('survival_mass_m3g2b/results.csv'):
        for side in ['lower','upper']:
            check(math.isclose(float(r['certified_Lambda_infinity_'+side]),float(r['Lambda_H'])+float(r['certified_remainder_'+side]),rel_tol=1e-12,abs_tol=1e-15),'G2_remainder_account')
            hazard=float(r['certified_Lambda_infinity_'+('upper' if side=='lower' else 'lower')])
            check(math.isclose(float(r['terminal_S_'+side+'_decimal']),math.exp(-hazard),rel_tol=1e-12,abs_tol=0),'G2_survival_bounds')
    for r in table('sc_a4/outputs/reach_endpoints.csv'):
        check(r['terminal_magnitude']=='unevaluated','no_reach_terminal_mass')
        theta,a=Decimal(r['theta']),Decimal(r['a']);f=Decimal('.01')+Decimal('.02')*theta
        beta_R=Decimal('.7')*(f-Decimal('.02'))
        beta_P=Decimal('.7')*(a*f-(Decimal('.02') if r['capability']=='global' else 0))
        check(math.isclose(float(beta_R),float(r['beta_R']),abs_tol=1e-14) and math.isclose(float(beta_P),float(r['beta_P']),abs_tol=1e-14),'reach_binding_rates')
        saturated=int(r['first_mixture_saturation'])>0
        capped=beta_P>0 and not saturated
        uncapped=beta_R>0 and (beta_P>0 if r['selection']=='maintained_half' else True) and not saturated
        check(r['tail_literal_cap'].startswith('positive')==capped and r['tail_uncapped'].startswith('positive')==uncapped,'reach_distinct_continuation_labels')

    for r in table('sc_a5/outputs/reach_scenarios.csv'):
        L,H=float(r['Lambda']),float(r['homogeneous_Lambda'])
        check(math.isclose(L/H,float(r['hazard_ratio']),rel_tol=1e-12),'hazard_ratio')
        check(math.isclose(-math.expm1(-L)/-math.expm1(-H),float(r['catastrophe_probability_ratio']),rel_tol=1e-12),'probability_ratio')
    # The current source census remains tied to retained source records, not to interpreted plots.
    for r in table('supplement_reconciliation_2026-11-01/MANUSCRIPT_SOURCE_CENSUS.csv'):
        if not r['csv_data_record']:continue
        source=table(r['source_path']);record=r['csv_data_record']
        if '..' not in record:check(source[int(record)-1]==json.loads(r['source_values']),'census_scalar_binding')
        else:
            a,b=map(int,record.split('..'));key=json.loads(r['case_or_row_key'])
            check(len(source[a-1:b])==b-a+1 and all(all(row[k]==v for k,v in key.items()) for row in source[a-1:b]),'census_path_binding')
    for r in manifest['command_routes']:
        for p in r['required_files']:check((ROOT/p).is_file(),'documented_command_inputs')
    return dict(status='PASS',python=sys.version.split()[0],checks=dict(counts),total_checks=sum(counts.values()),
                scientific_evaluators_imported=False,new_trajectories=0,figure_pipelines_executed=False)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--hashes-only',action='store_true');args=p.parse_args()
    print(json.dumps(run(args.hashes_only),indent=2))

if __name__=='__main__':main()
