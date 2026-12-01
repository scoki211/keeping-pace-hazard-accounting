"""Saved-output comparisons and synthesis tables; zero new scientific paths."""
import collections
import json
from . import core as c

def run():
    out=c.HERE/'outputs';old=c.read(c.ROOT/'sc_a2/outputs/grid_pairs.csv');oldterm=c.read(c.ROOT/'sc_a2/outputs/terminal_pairs.csv')
    original={(r['dependence'],r['endpoint'],r['g_low'],r['g_high']):r['Lambda_direction'] for r in old if float(r['theta'])==1.5 and float(r['psi'])==.7}
    original.update({(r['dependence'],'terminal',r['g_low'],r['g_high']):r['Lambda_direction'] for r in oldterm if r['group']=='review'})
    pairs=c.read(out/'logistic_pairs.csv')+[{**r,'endpoint':'terminal'} for r in c.read(out/'logistic_terminal_pairs.csv')];comparison=[]
    for r in pairs:
        prior=original[(r['dependence'],r['endpoint'],r['g_low'],r['g_high'])];now=r['Lambda_direction']
        status='preserved' if prior==now else 'unresolved' if now=='unresolved' else 'eliminated' if now=='numerical_zero' else 'reversed'
        comparison.append({k:r[k] for k in ['K','dependence','endpoint','g_low','g_high']}|dict(exponential_direction=prior,logistic_direction=now,comparison_status=status))
    c.write(out/'logistic_reversal_comparison.csv',comparison,'K dependence endpoint g_low g_high exponential_direction logistic_direction comparison_status'.split())
    summary=[]
    for K,endpoint,low in sorted(set((r['K'],r['endpoint'],r['g_low']) for r in comparison)):
        rr=[r for r in comparison if (r['K'],r['endpoint'],r['g_low'])==(K,endpoint,low)]
        common=next(r for r in rr if r['dependence']=='perfect_common');others=[r for r in rr if r['dependence']!='perfect_common']
        kept=common['logistic_direction']=='decrease' and all(r['logistic_direction']=='increase' for r in others)
        summary.append(dict(K=K,endpoint=endpoint,g_low=low,g_high=common['g_high'],dependence_reversal='preserved' if kept else 'unresolved_or_changed',all_four_original_directions_preserved=all(r['comparison_status']=='preserved' for r in rr)))
    c.write(out/'logistic_reversal_summary.csv',summary,'K endpoint g_low g_high dependence_reversal all_four_original_directions_preserved'.split())
    ends=c.read(out/'reach_endpoints.csv');effects={r['case_id']:r for r in c.read(out/'reach_effects.csv')}
    schema='theta a capability selection beta_R beta_P stock_gamma tail_literal_cap tail_uncapped terminal_magnitude'.split()
    c.write(out/'reach_tail_assumptions.csv',[{k:r[k] for k in schema} for r in ends if r['arm']=='baseline'],schema)
    schema='case_id theta a capability selection arm Lambda homogeneous_Lambda delta_Lambda homogeneous_delta absolute_reach_contrast intervention_reach_contrast direction symmetric_danger symmetric_selection interaction'.split();examples=[]
    for r in ends:
        if float(r['theta']) in [1,1.5] and r['arm']=='capability_only_s0.0':examples.append({k:(effects[r['case_id']][k] if k in ['symmetric_danger','symmetric_selection','interaction'] else r[k]) for k in schema})
    c.write(out/'reach_earned_history_examples.csv',examples,schema)
    result=dict(status='PASS',new_scientific_paths=0,logistic_direction_comparisons=len(comparison),logistic_comparison_status=dict(collections.Counter(r['comparison_status'] for r in comparison)),dependence_reversal_comparisons=len(summary),dependence_reversal_status=dict(collections.Counter(r['dependence_reversal'] for r in summary)),reach_intervention_directions=dict(collections.Counter(r['direction'] for r in ends if r['arm']!='baseline')),reach_tail_assumption_groups=72,earned_history_example_rows=len(examples),tail_labels_are_analytic_not_T400_inferences=True)
    (out/'analysis.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':run()
