"""Validate saved SC-A4 outputs without executing new scientific paths."""
import csv
import json
import math
import time
from . import core as c,logistic,reach

def run():
    start=time.perf_counter();out=c.HERE/'outputs';cfg=c.config();tables={};checks=0
    def check(ok,message):
        nonlocal checks
        if not ok:raise AssertionError(message)
        checks+=1
    def close(x,y,atol=1e-12):return math.isclose(float(x),float(y),abs_tol=atol,rel_tol=1e-12)
    specs=[('logistic_endpoints',logistic.END_SCHEMA,108),('logistic_bounds',logistic.BOUND_SCHEMA,72),('logistic_pairs',logistic.PAIR_SCHEMA,72),('logistic_terminal_pairs',logistic.TERM_SCHEMA,24),('exponential_comparisons',logistic.COMP_SCHEMA,108),('initial_conditions',logistic.INITIAL_SCHEMA,3),('logistic_witnesses',logistic.WITNESS_SCHEMA,None),('reach_endpoints',reach.END_SCHEMA,504),('reach_effects',reach.EFFECT_SCHEMA,432),('reach_witnesses',reach.WITNESS_SCHEMA,9072),('source_recovery',reach.SOURCE_SCHEMA,42),('homogeneous_recovery',reach.RECOVERY_SCHEMA,84)]
    for name,schema,count in specs:
        with (out/(name+'.csv')).open(newline='') as handle:
            reader=csv.DictReader(handle);check(reader.fieldnames==schema,name+' schema');rows=list(reader)
        check(count is None or len(rows)==count,name+' count');tables[name]=rows
    execution=json.loads((out/'execution.json').read_text());check(execution['status']=='PASS','production gates')
    check(execution['extra_logistic_prefix_steps']==execution['reach_extended_horizon_steps']==0,'bounded scope')
    preserved=c.verify_sources()
    ends={(r['case_id'],r['endpoint']):r for r in tables['logistic_endpoints']}
    check(len(ends)==108,'unique logistic endpoints')
    for r in ends.values():
        check(close(r['Lambda'],float(r['common_Lambda'])+float(r['idiosyncratic_Lambda'])),'H account closure')
        check(close(r['logS'],-float(r['Lambda'])) and close(r['S'],math.exp(-float(r['Lambda']))),'logistic survival')
        check(10<=int(r['max_E'])<=int(r['K']),'logistic ceiling')
        check(float(r['beta'])>0 and r['analytic_phase'].startswith('convergent'),'logistic phase')
        if r['endpoint']=='destination':
            g=float(r['g']);T=int(r['T']);check(g*T>=6-1e-12 and g*(T-1)<6-1e-12,'first destination')
            check(close(r['overshoot'],g*T-6),'destination overshoot')
    bounds={(r['case_id'],int(r['prefix_T'])):r for r in tables['logistic_bounds']}
    for (case,T),r in bounds.items():
        finite=ends[(case,'T'+str(T))]
        check(close(r['finite_Lambda'],finite['Lambda']) and close(r['finite_S'],finite['S']),'bound finite join')
        lo=float(r['Lambda_infinity_lower']);hi=float(r['Lambda_infinity_upper'])
        check(float(r['finite_Lambda'])<=lo<=hi and 0<float(r['remainder_lower'])<=float(r['remainder_upper']),'valid tail envelope')
        check(close(r['S_infinity_lower'],math.exp(-hi)) and float(r['S_infinity_lower'])<=float(r['S_infinity_upper'])<=float(r['finite_S']),'survival envelope')
    for r in tables['logistic_terminal_pairs']:
        llo,lhi,hlo,hhi=[float(r[k]) for k in ['Lambda_low_lower','Lambda_low_upper','Lambda_high_lower','Lambda_high_upper']]
        d='increase' if hlo>lhi else 'decrease' if hhi<llo else 'unresolved'
        check(r['Lambda_direction']==d and (r['proven']=='True')==(d!='unresolved'),'terminal disjoint intervals')
    for r in tables['exponential_comparisons']:
        check(close(r['delta_Lambda'],float(r['logistic_Lambda'])-float(r['exponential_Lambda'])),'stored exponential contrast')
        if r['dependence']=='perfect_common':check(float(r['delta_Lambda'])==float(r['delta_S'])==0,'common exact recovery')
    for r in tables['initial_conditions']:check(r['encountered']=='False' and int(r['integer_exposure'])==10 and close(r['initial_log_slope_per_g'],.7*(1-10/int(r['K']))),'initial state/slope')
    re={r['case_id']:r for r in tables['reach_endpoints']};check(len(re)==504,'unique reach endpoints')
    baselines={(r['theta'],r['a'],r['capability'],r['selection']):r for r in re.values() if r['arm']=='baseline'}
    for r in re.values():
        b=baselines[tuple(r[k] for k in ['theta','a','capability','selection'])]
        check(close(r['delta_Lambda'],float(r['Lambda'])-float(b['Lambda'])),'matched reach baseline')
        check(close(r['absolute_reach_contrast'],float(r['Lambda'])-float(r['homogeneous_Lambda'])) and close(r['intervention_reach_contrast'],float(r['delta_Lambda'])-float(r['homogeneous_delta'])),'homogeneous contrasts')
        check(close(r['logS'],-float(r['Lambda'])) and close(r['S'],math.exp(-float(r['Lambda']))),'reach survival')
        check(int(r['P_final'])==1 and int(r['exposure_count'])==400,'persistent unit load')
        phase=reach.rates_and_phase(float(r['theta']),float(r['a']),r['capability'],r['selection'],int(r['first_mixture_saturation'])>0)
        check(all(str(phase[k])==r[k] for k in ['tail_literal_cap','tail_uncapped','terminal_magnitude']),'tail interpretation')
        if float(r['a'])==1 and r['capability']=='global':check(float(r['absolute_reach_contrast'])==float(r['intervention_reach_contrast'])==0,'global homogeneous collapse')
    maxclosure=0.
    for r in tables['reach_effects']:
        e=re[r['case_id']];check(close(r['F_II'],e['Lambda']) and close(r['delta_Lambda'],e['delta_Lambda']),'effect endpoint join')
        for x,y in [('danger_first','selection_second'),('danger_second','selection_first'),('symmetric_danger','symmetric_selection')]:
            err=abs(float(r[x])+float(r[y])-float(r['delta_Lambda']));maxclosure=max(maxclosure,err);check(err<=1e-12,'effect ordered closure')
        for k in reach.SPLIT_KEYS:check(close(r[k],float(r[k+'_during'])+float(r[k+'_after'])),'effect temporal split')
    for r in tables['reach_witnesses']:
        R,P,E=int(r['R']),int(r['P']),int(r['E']);w=float(r['wP']);hr,hp,hm=[float(r[k]) for k in ['h_R','h_P','h_mix']]
        check(P==1 and E==1 and R>=0,'witness earned unit support')
        expected=P/(R+P) if r['selection']=='uniform_units' else .5 if R else 1.
        check(w==expected,'declared selector')
        check(close(r['zP'],float(r['birth_F'])+float(r['a'])*(float(r['F'])-float(r['birth_F']))),'earned transfer')
        check(close(hm,float(r['weighted_R_probability'])+float(r['weighted_P_probability'])) and close(hm,hr+w*(hp-hr)),'one-trial marginal')
        check(close(r['step_Lambda'],-math.log1p(-hm)),'one-trial log hazard')
        check(close(r['S'],math.exp(-float(r['cumulative_Lambda']))),'witness survival')
        if int(r['t'])==1:check(R==20 and close(r['zP'],r['birth_F']) and close(w,1/21 if r['selection']=='uniform_units' else .5),'birth equality')
        if int(r['t'])==400:check(close(r['cumulative_Lambda'],re[r['case_id']]['Lambda']),'witness endpoint join')
    for r in tables['source_recovery']:check(r['bitwise_stock_exposure_hazard_Lambda_S']==r['RMST_exact']=='True' and int(r['recovered_rows'])==400,'source recovery')
    for r in tables['homogeneous_recovery']:check(all(r[k]=='True' for k in ['conditional_hazard_bitwise','exposure_stock_bitwise','Lambda_S_bitwise','RMST_exact']),'homogeneous recovery record')
    record=dict(status='PASS',saved_output_checks=checks,row_counts={k:len(v) for k,v in tables.items()},max_recomputed_effect_closure_error=maxclosure,source_preservation=preserved,validation_seconds=time.perf_counter()-start,new_scientific_paths=0)
    (out/'validation.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2));return record

if __name__=='__main__':run()
