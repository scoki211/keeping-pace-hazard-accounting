"""Frozen logistic exposure family; inherited homogeneous marginal H law."""
from decimal import Decimal,localcontext,ROUND_CEILING
from functools import lru_cache
import itertools
import math
import numpy as np
from . import core as c
END_SCHEMA='case_id K g dependence endpoint T stop_logC overshoot beta intrinsic_rate initial_real_log_slope exponential_initial_log_slope Lambda common_Lambda idiosyncratic_Lambda logS S RMST max_E analytic_phase'.split()
BOUND_SCHEMA='case_id K g dependence prefix_T finite_Lambda finite_S remainder_lower remainder_upper Lambda_infinity_lower Lambda_infinity_upper S_infinity_lower S_infinity_upper status'.split()
PAIR_SCHEMA='K dependence endpoint g_low g_high T_low T_high delta_Lambda Lambda_zero_tolerance Lambda_direction delta_S S_zero_tolerance S_direction'.split()
TERM_SCHEMA='K dependence g_low g_high Lambda_low_lower Lambda_low_upper Lambda_high_lower Lambda_high_upper S_low_lower S_low_upper S_high_lower S_high_upper Lambda_direction S_direction proven'.split()
COMP_SCHEMA='case_id K g dependence endpoint T SC_A2_case_id exponential_Lambda exponential_S logistic_Lambda logistic_S delta_Lambda delta_S'.split()
INITIAL_SCHEMA='K t logC logQ h real_exposure integer_exposure encountered intrinsic_rate_per_g initial_log_slope_per_g exponential_initial_log_slope_per_g'.split()
WITNESS_SCHEMA='case_id K g dependence t logC logQ h E u step_Lambda cumulative_Lambda S reason'.split()


@lru_cache(maxsize=32)
def counts(K,eta_string,T,E0=10,precision=80):
    if type(K) is not int or not K>=E0>0:raise ValueError('invalid capacity/support')
    eta=Decimal(eta_string)
    if eta<0:raise ValueError('decreasing logistic exposure outside frozen family')
    if eta==0 or K==E0:return (E0,)*T
    with localcontext() as context:
        context.prec=precision;A=Decimal(K)/E0-1;result=[]
        for t in range(1,T+1):
            decay=(-eta*t).exp()
            low_product=(A*decay.next_minus()).next_minus()
            high_product=(A*decay.next_plus()).next_plus()
            low_denom=(1+low_product).next_minus();high_denom=(1+high_product).next_plus()
            low=(Decimal(K)/high_denom).next_minus();high=(Decimal(K)/low_denom).next_plus()
            a=int(low.to_integral_value(rounding=ROUND_CEILING));b=int(high.to_integral_value(rounding=ROUND_CEILING))
            if a!=b:raise ArithmeticError('unresolved mathematical logistic ceiling')
            if not E0<=a<=K:raise AssertionError('logistic support/cap violation')
            result.append(a)
    return tuple(result)


def path(K,g,dep):
    cfg=c.config()['logistic'];t=np.arange(1,cfg['prefix_steps']+1)
    lc=g*t;lq=c.a1.coupled_log_safety(cfg['q_aut']*t,lc,cfg['theta'])
    h=np.exp(np.minimum(0.,math.log(cfg['h0'])-cfg['alpha']*(lq-lc)))
    eta=Decimal(str(cfg['psi']))*Decimal(str(g))
    E=counts(K,str(eta),cfg['prefix_steps'],cfg['E0'],cfg['count_precision'])
    u=c.a1.share_path(dep,len(t),cfg['xi']);r=c.a1.h_transform(h,E,u)
    r.update(logC=lc,logQ=lq,h=h,E=E,u=u)
    return r


def bounds(K,g,dep,T,total,S):
    cfg=c.config()['logistic'];beta=float(Decimal(str(cfg['alpha']))*(Decimal(str(cfg['q_aut']))+(Decimal(str(cfg['theta']))-1)*Decimal(str(g))))
    hs=c.geometric(cfg['h0'],beta,T)
    uh=0. if dep=='perfect_common' else (.5*c.geometric(cfg['h0'],beta+cfg['xi'],T) if dep=='declining_half' else (1. if dep=='independent' else .5)*hs)
    padding=cfg['bound_padding'];lo=hs*(1-padding)
    hi=(hs+(K-1)*uh)/(1-cfg['h0']*math.exp(-beta*T))*(1+padding)
    error=padding*max(1.,total)
    lower=max(total,total-error+lo);upper=total+error+hi
    return dict(remainder_lower=lo,remainder_upper=hi,Lambda_infinity_lower=lower,Lambda_infinity_upper=upper,S_infinity_lower=math.exp(-upper),S_infinity_upper=min(S,math.exp(-lower)),status='analytic_bounded_exposure_inequalities_binary64_not_interval_certified')


def execute(output):
    cfg=c.config()['logistic'];old=c.read(c.ROOT/'sc_a2/outputs/endpoints.csv')
    index={(float(r['g']),r['dependence'],r['endpoint']):r for r in old if r['group']=='review'}
    endpoints=[];terminal=[];comparisons=[];witnesses=[];perfect_recovery=0
    for K,g,dep in itertools.product(cfg['K'],cfg['g'],cfg['dependence']):
        r=path(K,g,dep);case=f'K{K}_g{g:g}_{dep}';eta=cfg['psi']*g;beta=float(Decimal('.021')+Decimal('.35')*Decimal(str(g)))
        stop,_,_=c.a2.stopping_index(r['logC'],cfg['destination_logC'],cfg['destination_atol'])
        for label,T in [('T400',400),('T1000',1000),('destination',stop)]:
            value=c.a2.outcome(r,T)
            row=dict(case_id=case,K=K,g=g,dependence=dep,endpoint=label,T=T,stop_logC=float(r['logC'][T-1]),overshoot=float(r['logC'][T-1]-6) if label=='destination' else '',beta=beta,intrinsic_rate=eta,initial_real_log_slope=eta*(1-cfg['E0']/K),exponential_initial_log_slope=eta,Lambda=value['Lambda'],common_Lambda=value['common_Lambda'],idiosyncratic_Lambda=value['idiosyncratic_Lambda'],logS=value['logS'],S=value['S'],RMST=value['RMST_steps'],max_E=value['max_E'],analytic_phase='convergent_bounded_exposure_positive_beta')
            endpoints.append(row);prior=index[(g,dep,label)]
            comparisons.append(dict(case_id=case,K=K,g=g,dependence=dep,endpoint=label,T=T,SC_A2_case_id=prior['case_id'],exponential_Lambda=float(prior['Lambda']),exponential_S=float(prior['S']),logistic_Lambda=value['Lambda'],logistic_S=value['S'],delta_Lambda=value['Lambda']-float(prior['Lambda']),delta_S=value['S']-float(prior['S'])))
            if dep=='perfect_common':
                assert value['Lambda']==float(prior['Lambda']) and value['S']==float(prior['S']);perfect_recovery+=1
        for T in cfg['checkpoints']:
            value=c.a2.outcome(r,T)
            terminal.append(dict(case_id=case,K=K,g=g,dependence=dep,prefix_T=T,finite_Lambda=value['Lambda'],finite_S=value['S'],**bounds(K,g,dep,T,value['Lambda'],value['S'])))
        firstK=next((i+1 for i,e in enumerate(r['E']) if e==K),None)
        selected={1,stop,400,1000}
        if firstK:selected.add(firstK)
        for t in sorted(selected):
            i=t-1;witnesses.append(dict(case_id=case,K=K,g=g,dependence=dep,t=t,logC=float(r['logC'][i]),logQ=float(r['logQ'][i]),h=float(r['h'][i]),E=r['E'][i],u=float(r['u'][i]),step_Lambda=float(r['lam'][i]),cumulative_Lambda=float(r['cumulative'][i]),S=float(r['survival'][i]),reason='first_integer_capacity' if t==firstK else ('destination' if t==stop else 'checkpoint_or_first_update')))
    pairs=[];terminal_pairs=[]
    for K,dep in itertools.product(cfg['K'],cfg['dependence']):
        for label in ['T400','T1000','destination']:
            rr=sorted([r for r in endpoints if r['K']==K and r['dependence']==dep and r['endpoint']==label],key=lambda r:r['g'])
            for low,high in zip(rr,rr[1:]):
                dL=high['Lambda']-low['Lambda'];dS=high['S']-low['S'];dl,lt=c.direction(dL,low['Lambda'],high['Lambda']);ds,st=c.direction(dS,low['S'],high['S'])
                pairs.append(dict(K=K,dependence=dep,endpoint=label,g_low=low['g'],g_high=high['g'],T_low=low['T'],T_high=high['T'],delta_Lambda=dL,Lambda_zero_tolerance=lt,Lambda_direction=dl,delta_S=dS,S_zero_tolerance=st,S_direction=ds))
        rr=sorted([r for r in terminal if r['K']==K and r['dependence']==dep and r['prefix_T']==1000],key=lambda r:r['g'])
        for low,high in zip(rr,rr[1:]):
            direction,proven=c.interval_direction(low,high)
            terminal_pairs.append(dict(K=K,dependence=dep,g_low=low['g'],g_high=high['g'],Lambda_low_lower=low['Lambda_infinity_lower'],Lambda_low_upper=low['Lambda_infinity_upper'],Lambda_high_lower=high['Lambda_infinity_lower'],Lambda_high_upper=high['Lambda_infinity_upper'],S_low_lower=low['S_infinity_lower'],S_low_upper=low['S_infinity_upper'],S_high_lower=high['S_infinity_lower'],S_high_upper=high['S_infinity_upper'],Lambda_direction=direction,S_direction={'increase':'decrease','decrease':'increase','unresolved':'unresolved'}[direction],proven=proven))
    initials=[dict(K=K,t=0,logC=0,logQ=0,h=cfg['h0'],real_exposure=cfg['E0'],integer_exposure=cfg['E0'],encountered=False,intrinsic_rate_per_g=cfg['psi'],initial_log_slope_per_g=cfg['psi']*(1-cfg['E0']/K),exponential_initial_log_slope_per_g=cfg['psi']) for K in cfg['K']]
    for name,rows,schema in [('logistic_endpoints',endpoints,END_SCHEMA),('logistic_bounds',terminal,BOUND_SCHEMA),('logistic_pairs',pairs,PAIR_SCHEMA),('logistic_terminal_pairs',terminal_pairs,TERM_SCHEMA),('exponential_comparisons',comparisons,COMP_SCHEMA),('initial_conditions',initials,INITIAL_SCHEMA),('logistic_witnesses',witnesses,WITNESS_SCHEMA)]:c.write(output/(name+'.csv'),rows,schema)
    assert (len(endpoints),len(terminal),len(pairs),len(terminal_pairs),len(comparisons))==(108,72,72,24,108)
    return dict(status='PASS',paths=36,endpoints=len(endpoints),bounds=len(terminal),finite_pairs=len(pairs),terminal_pairs=len(terminal_pairs),exponential_comparisons=len(comparisons),perfect_common_bitwise_recovered_endpoints=perfect_recovery,witnesses=len(witnesses),prefix_steps=cfg['prefix_steps'],extra_prefix_steps=0)
