"""Matched baseline-relative risk quantities, with terminal interval propagation."""
import math
from .common import *

def probability(L):return -math.expm1(-L)
def magnitude(family,source,lo,hi,endpoint,baseline_case,comparison_case,baseline_steps,comparison_steps):
    xl,xu=map(float,lo);yl,yu=map(float,hi);defined=xl>0 and math.isfinite(xu);pl,pu=probability(xl),probability(xu);ql,qu=probability(yl),probability(yu)
    return dict(family=family,source_path=source,baseline_case_id=baseline_case,comparison_case_id=comparison_case,endpoint=endpoint,baseline_steps=baseline_steps,comparison_steps=comparison_steps,units='dimensionless cumulative log-hazard / survival / catastrophe probability',baseline_Lambda_source_lower=lo[0],baseline_Lambda_source_upper=lo[1],comparison_Lambda_source_lower=hi[0],comparison_Lambda_source_upper=hi[1],delta_Lambda_lower=yl-xu if not(math.isinf(yl) and math.isinf(xu)) else '',delta_Lambda_upper=yu-xl if not(math.isinf(yu) and math.isinf(xl)) else '',relative_hazard_change_lower=yl/xu-1 if defined else '',relative_hazard_change_upper=yu/xl-1 if defined else '',baseline_S_lower=math.exp(-xu),baseline_S_upper=math.exp(-xl),comparison_S_lower=math.exp(-yu),comparison_S_upper=math.exp(-yl),baseline_catastrophe_probability_lower=pl,baseline_catastrophe_probability_upper=pu,comparison_catastrophe_probability_lower=ql,comparison_catastrophe_probability_upper=qu,delta_probability_lower=ql-pu,delta_probability_upper=qu-pl,relative_probability_change_lower=ql/pu-1 if pl>0 else '',relative_probability_change_upper=qu/pl-1 if pl>0 else '',bound_type='frozen_finite_endpoint' if endpoint!='terminal' else 'propagated_analytic_interval_not_certified',status='VERIFIED' if defined else 'QUALIFIED_NO_FINITE_POSITIVE_HAZARD_DENOMINATOR')

def run(review):
    rows=[]
    for family,path,group,Kfield in [('review','sc_a2/outputs/endpoints.csv','review',False),('phase_exemplar','sc_a2/outputs/endpoints.csv','exemplar',False),('logistic','sc_a4/outputs/logistic_endpoints.csv',None,True)]:
        source=read(path);source=[r for r in source if group is None or r['group']==group]
        sets={((r['K'] if Kfield else ''),r['dependence'],r['endpoint']) for r in source}
        for K,dep,endpoint in sorted(sets):
            rr=sorted([r for r in source if (not Kfield or r['K']==K) and r['dependence']==dep and r['endpoint']==endpoint],key=lambda r:float(r['g']))
            combos=list(zip(rr,rr[1:]))+([(rr[0],rr[-1])] if len(rr)>2 else [])
            for x,y in combos:rows.append(magnitude(family,path,(x['Lambda'],x['Lambda']),(y['Lambda'],y['Lambda']),endpoint,x['case_id'],y['case_id'],x['T'],y['T']))
    for family,path in [('SC-A2','sc_a2/outputs/terminal_pairs.csv'),('logistic','sc_a4/outputs/logistic_terminal_pairs.csv')]:
        for r in read(path):
            low=r.get('case_low','K'+r.get('K','')+'_g'+r['g_low']+'_'+r['dependence']);high=r.get('case_high','K'+r.get('K','')+'_g'+r['g_high']+'_'+r['dependence'])
            rows.append(magnitude(family,path,(r['Lambda_low_lower'],r['Lambda_low_upper']),(r['Lambda_high_lower'],r['Lambda_high_upper']),'terminal',low,high,'infinity','infinity'))
    profiles=read('sc_a3/outputs/endpoints.csv');base={(r['architecture'],r['theta']):r for r in profiles if r['arm']=='baseline'}
    for r in profiles:
        if r['arm']=='baseline' or (r['theta']!='1.5' and not(r['theta']=='0' and r['architecture']=='removable')):continue
        b=base[(r['architecture'],r['theta'])];bid='|'.join([r['architecture'],r['theta'],'baseline']);cid='|'.join([r['architecture'],r['theta'],r['arm']]);rows.append(magnitude('pause','sc_a3/outputs/endpoints.csv',(b['Lambda'],b['Lambda']),(r['Lambda'],r['Lambda']),'T400',bid,cid,400,400))
    reach=read('sc_a4/outputs/reach_endpoints.csv');base={(r['theta'],r['a'],r['capability'],r['selection']):r for r in reach if r['arm']=='baseline'}
    for r in reach:
        if r['theta'] not in ['1','1.5'] or r['arm']!='capability_only_s0.0':continue
        b=base[tuple(r[k] for k in ['theta','a','capability','selection'])];rows.append(magnitude('reach_pause','sc_a4/outputs/reach_endpoints.csv',(b['Lambda'],b['Lambda']),(r['Lambda'],r['Lambda']),'T400',b['case_id'],r['case_id'],400,400))
    for sel in ['maintained_half','uniform_units']:
        x,y=base[('1','1','global',sel)],base[('1','0','global',sel)];rows.append(magnitude('reach_scenario','sc_a4/outputs/reach_endpoints.csv',(x['Lambda'],x['Lambda']),(y['Lambda'],y['Lambda']),'T400',x['case_id'],y['case_id'],400,400))
    for r in rows:
        if r['status']=='VERIFIED' and r['bound_type']=='frozen_finite_endpoint':require(near(r['relative_hazard_change_lower'],r['relative_hazard_change_upper']),'finite magnitude collapse')
    review.claim('Magnitudes.pause_percent','Magnitudes','QUALIFIED','Theta1.5/removable/combined full-pause effect is calculated against its own baseline;roughly3% wording must use the actual3.445% log-hazard reduction,not a decomposition share or universal pause effect.','sc_a3/outputs/endpoints.csv; sc_a5/outputs/headline_relative_magnitudes.csv')
    write(review.out/'headline_relative_magnitudes.csv',rows);review.stats['magnitudes']=dict(rows=len(rows),new_trajectories=0)
