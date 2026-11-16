"""B1 regeneration and B2--B4 read-only retained-data extractions."""
from collections import defaultdict, Counter
from itertools import product, combinations
from .core import *


def b1():
    endpoints=[]; pairs=[]; figures=[]
    for alpha,theta,psi,law in product(CFG['alpha'],CFG['theta_b1_c1'],CFG['psi'],CFG['laws']):
        paths={g:path(alpha,theta,psi,law,g=g) for g in CFG['g']}
        values={}
        for g,p in paths.items():
            for ep in ['T400','T1000','destination','terminal']:
                T,interval=(1000,terminal(p,law=law)) if ep=='terminal' else endpoint(p,ep)
                values[(g,ep)]=interval
                endpoints.append(dict(alpha=alpha,theta=theta,psi=psi,law=law,g=g,endpoint=ep,T=T,
                    phase=p['phase'],equality=p['equality'],equality_classification=p['equality_classification'],
                    beta=p['beta'],eta=p['eta'],independent_margin=float(D(alpha)*(D('.03')+(D(theta)-1)*D(g))-D(psi)*D(g)),
                    margin_derivative=float(D(alpha)*(D(theta)-1)-D(psi)),
                    Lambda_lower=interval[0],Lambda_upper=interval[1],
                    probability_lower=prob(interval[0]),probability_upper=prob(interval[1])))
        group=[]
        for gl,gh in combinations(CFG['g'],2):
            pp=[]
            for ep in ['T400','T1000','destination','terminal']:
                row=dict(alpha=alpha,theta=theta,psi=psi,law=law,g_low=gl,g_high=gh,endpoint=ep,
                    phase_B=paths[gl]['phase'],phase_I=paths[gh]['phase'],
                    **compare(values[(gl,ep)],values[(gh,ep)],ep!='destination' and theta==1 and (psi==0 or law=='perfect_common')))
                pp.append(row)
            labels={r['endpoint']:r['sign'] for r in pp}
            for r in pp:
                r.update(terminal_differs_T400=labels['terminal']!=labels['T400'],
                    terminal_differs_T1000=labels['terminal']!=labels['T1000'],
                    terminal_differs_destination=labels['terminal']!=labels['destination'])
            group.extend(pp)
        pairs.extend(group)
        r=next(r for r in group if r['g_low']==.01 and r['g_high']==.03 and r['endpoint']=='terminal')
        figures.append(dict(alpha=alpha,law=law,theta=theta,psi=psi,
            **{k:v for k,v in r.items() if k.startswith(('Lambda_','probability_','delta_','relative_','terminal_'))},
            sign=r['sign'],independent_margin_g002=float(D(alpha)*(D('.03')+(D(theta)-1)*D('.02'))-D(psi)*D('.02')),
            margin_derivative=float(D(alpha)*(D(theta)-1)-D(psi)),
            theta_star_common=1.,theta_star_independent=1+psi/alpha,
            theta_star_declining_common=1.,theta_star_declining_idio=1+psi/alpha))
    write('b1_endpoints.csv',endpoints);write('b1_comparisons.csv',pairs)
    for alpha in CFG['alpha']:
        write(f'b1_regime_alpha{alpha}.csv',[r for r in figures if r['alpha']==alpha])
    return dict(trajectories=720,endpoints=len(endpoints),comparisons=len(pairs))


def b2():
    bounds=[r for r in read('sc_a4/outputs/logistic_bounds.csv') if int(r['prefix_T'])==1000]
    result=[]
    for r in bounds:
        B=next(b for b in bounds if b['K']==r['K'] and b['dependence']==r['dependence'] and float(b['g'])==.01)
        bi=tuple(float(B[k]) for k in ['Lambda_infinity_lower','Lambda_infinity_upper'])
        ii=tuple(float(r[k]) for k in ['Lambda_infinity_lower','Lambda_infinity_upper'])
        result.append(dict(K=int(r['K']),g=float(r['g']),law=r['dependence'],baseline_g=.01,
            source='sc_a4/outputs/logistic_bounds.csv',source_case_id=r['case_id'],prefix_T=1000,probability_lower=prob(ii[0]),probability_upper=prob(ii[1]),
            **compare(bi,ii,r['g']==B['g'])))
    write('b2_logistic_absolute.csv',result)
    return dict(rows=len(result))


def b3():
    retained=[r for r in read('sc_a4/outputs/reach_endpoints.csv') if float(r['theta'])==1 and r['arm']=='baseline' and float(r['a']) in [0,1]]
    result=[]
    for r in retained:
        ref=next(b for b in retained if b['capability']==r['capability'] and b['selection']==r['selection'] and float(b['a'])==1)
        result.append(dict(capability=r['capability'],selection=r['selection'],a_tr=float(r['a']),theta=1,
            arm='baseline',T=400,Lambda_400=float(r['Lambda']),S_400=float(r['S']),
            catastrophe_probability=prob(float(r['Lambda'])),source_case_id=r['case_id'],
            source='sc_a4/outputs/reach_endpoints.csv',comparison_reference='matched_full_uptake_a1',
            **compare(finite(float(ref['Lambda'])),finite(float(r['Lambda'])),r['a']==ref['a'])))
    write('b3_reach_capability_law.csv',result)
    return dict(rows=len(result))


def b4():
    rows=read('sc_a2/outputs/grid_pairs.csv');require(len(rows)==504,'B4 retained records')
    groups=defaultdict(list)
    for r in rows:
        groups[tuple(r[k] for k in ['theta','psi','dependence','g_low','g_high'])].append(r)
    counts=defaultdict(Counter); transitions=[]
    for key,rr in groups.items():
        theta,psi,law,gl,gh=key;labels={r['endpoint']:r['Lambda_direction'] for r in rr}
        c=counts[(law,psi)];c['comparison_groups']+=1;c['endpoint_records']+=len(rr)
        flip={'increase','decrease'}<=set(labels.values())
        null=labels['T400']=='numerical_zero' and labels['destination']=='decrease'
        c['strict_reversals']+=flip;c['fixed_time_null_to_destination_benefit']+=null
        if len(set(labels.values()))>1:
            transitions.append(dict(theta=theta,psi=psi,law=law,g_low=gl,g_high=gh,**labels))
    require(sum(c['strict_reversals'] for c in counts.values())==0,'B4 no strict reversals')
    require(sum(c['fixed_time_null_to_destination_benefit'] for c in counts.values())==12,'B4 12 null to benefits')
    out=[dict(law=law,psi=psi,**{k:c[k] for k in ['comparison_groups','endpoint_records','strict_reversals','fixed_time_null_to_destination_benefit']}) for (law,psi),c in sorted(counts.items())]
    write('b4_endpoint_sign_summary.csv',out);write('b4_endpoint_transitions.csv',transitions)
    return dict(retained_records=504,comparison_groups=len(groups),strict_reversals=0,null_to_benefit=12)


def run():
    return dict(B1=b1(),B2=b2(),B3=b3(),B4=b4())
