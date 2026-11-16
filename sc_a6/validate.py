"""Saved-table invariants and unchanged-input/implementation checks."""
from .core import *


def preservation():
    lock=json.loads((HERE/'lock.json').read_text())
    for section in ['inputs','implementation']:
        for path_,expected in lock[section].items():
            p=ROOT/path_
            actual=sha(p) if p.exists() else None
            require(actual==expected,'changed '+section+' '+path_)
    return dict(protected_inputs=len(lock['inputs']),implementation_files=len(lock['implementation']),status='PASS')


def run():
    checks=0;max_closure=0.
    expected={'b1_endpoints.csv':2880,'b1_comparisons.csv':2880,
        'b1_regime_alpha0.7.csv':120,'b1_regime_alpha1.5.csv':120,
        'b2_logistic_absolute.csv':36,'b3_reach_capability_law.csv':8,
        'b4_endpoint_sign_summary.csv':12,'b4_endpoint_transitions.csv':12,
        'c1_profiles.csv':20160,'c2_binary_sensitivity.csv':756,'c2_graded.csv':168,'c2_delay.csv':528}
    for filename,count in expected.items():
        rows=read('sc_a6/'+filename)
        require(len(rows)==count,filename+' expected '+str(count)+' actual '+str(len(rows)));checks+=1
    for filename in ['b1_comparisons.csv','b2_logistic_absolute.csv','b3_reach_capability_law.csv','c1_profiles.csv','c2_binary_sensitivity.csv','c2_graded.csv']:
        rows=read('sc_a6/'+filename)
        for r in rows:
            for arm in ['B','I']:
                ll,lu=float(r['Lambda_'+arm+'_lower']),float(r['Lambda_'+arm+'_upper'])
                pl,pu=float(r['probability_'+arm+'_lower']),float(r['probability_'+arm+'_upper'])
                require(0<=pl<=pu<=1 and ll<=lu,'ordered probability/Lambda bounds')
                require(near(pl,prob(ll)) and near(pu,prob(lu)),'probability transform');checks+=1
            bl,bu=float(r['probability_B_lower']),float(r['probability_B_upper'])
            il,iu=float(r['probability_I_lower']),float(r['probability_I_upper'])
            require(near(float(r['delta_probability_lower']),il-bu) and near(float(r['delta_probability_upper']),iu-bl),'absolute probability difference');checks+=1
            if bl:
                require(near(float(r['relative_probability_change_lower']),il/bu-1) and near(float(r['relative_probability_change_upper']),iu/bl-1),'relative probability bounds');checks+=1
            if r['sign']=='unresolved':
                require(float(r['Lambda_I_lower'])<=float(r['Lambda_B_upper']) and float(r['Lambda_B_lower'])<=float(r['Lambda_I_upper']),'unresolved has overlap');checks+=1
            if r.get('allocation_status')=='finite':
                err=abs(float(r['D_sym_lower'])+float(r['X_sym_lower'])-float(r['delta_Lambda_lower']))
                max_closure=max(max_closure,err);require(err<1e-12,'finite C1 allocation closure');checks+=1
            if r.get('allocation_status')=='bounded':
                require(float(r['D_sym_lower'])+float(r['X_sym_lower'])<=float(r['delta_Lambda_upper'])+1e-12 and float(r['D_sym_upper'])+float(r['X_sym_upper'])>=float(r['delta_Lambda_lower'])-1e-12,'terminal allocation enclosure');checks+=1
    for filename in ['c1_delay.csv','c2_delay.csv']:
        for r in read('sc_a6/'+filename):
            if r['status']=='observed':
                require(int(r['delay_steps'])==int(r['first_step_I'])-int(r['first_step_B']),'delay identity')
            else:require(r['delay_steps']=='','censored delay undefined')
            if 'guard_active' in r:require(r['guard_active']=='False' and max(int(r['max_stock_B']),int(r['max_stock_I']))<2**60,'delay stock guard')
            checks+=1
    for name in ['c2_binary_sensitivity.csv','c2_graded.csv']:
        for r in read('sc_a6/'+name):
            err=abs(float(r['D_sym'])+float(r['X_sym'])-float(r['delta_Lambda_lower']))
            require(err<1e-12,'C2 allocation saved closure');max_closure=max(max_closure,err)
            require(r['guard_active']=='False' and max(int(r['max_stock_B']),int(r['max_stock_I']))<2**60,'C2 inactive guard');checks+=1
    result=dict(status='PASS',checks=checks,counts=expected,max_allocation_closure_error=max_closure,preservation=preservation())
    (HERE/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
