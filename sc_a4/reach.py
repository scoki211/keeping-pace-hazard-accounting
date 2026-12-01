"""One earned persistent unit, declared uptake and one-trial selection laws."""
from decimal import Decimal
import itertools
import math
import numpy as np
from chain_1d import cumhaz_term
from hazard import one_step_hazard
from . import core as c
END_SCHEMA='case_id theta a capability selection arm slowdown duration T birth_logC birth_F zP_final beta_R beta_P stock_gamma Lambda logS S RMST delta_Lambda direction homogeneous_Lambda homogeneous_delta absolute_reach_contrast intervention_reach_contrast exposure_count P_final R_final total_created_final retired_final wP_min wP_max wP_final weighted_R_probability_sum weighted_P_probability_sum first_mixture_saturation finite_survival_underflow tail_literal_cap tail_uncapped terminal_magnitude'.split()
ALLOCATIONS='danger_first selection_second selection_first danger_second symmetric_danger symmetric_selection interaction'.split()
SPLIT_KEYS='danger_first danger_second symmetric_danger selection_first selection_second symmetric_selection'.split()
EFFECT_SCHEMA='case_id theta a capability selection arm F_BB F_IB F_BI F_II delta_Lambda homogeneous_delta intervention_reach_contrast'.split()+ALLOCATIONS+['closure_error']+[k+'_'+region for k in SPLIT_KEYS for region in ['during','after']]
WITNESS_SCHEMA='case_id theta a capability selection arm t logC F birth_logC birth_F zP R P E wP h_R h_P h_mix weighted_R_probability weighted_P_probability step_Lambda cumulative_Lambda S'.split()
SOURCE_SCHEMA='theta arm recovered_rows bitwise_stock_exposure_hazard_Lambda_S RMST_exact birth_total birth_R birth_P'.split()
RECOVERY_SCHEMA='case_id theta capability a selection arm rows conditional_hazard_bitwise exposure_stock_bitwise Lambda_S_bitwise RMST_exact'.split()


def transfer(F,a):
    F=np.asarray(F,dtype=float)
    if F.ndim!=1 or not len(F) or not np.all(np.isfinite(F)):raise ValueError('invalid frontier state')
    if np.any(np.diff(F)<0):raise ValueError('decreasing F needs separately authorized retention law')
    if a not in [0,.5,1]:raise ValueError('unfrozen transfer parameter')
    return F if a==1 else (np.full(len(F),F[0]) if a==0 else F[0]+a*(F-F[0]))


def selection_weights(R,P,kind):
    R=np.asarray(R);P=np.asarray(P)
    if R.shape!=P.shape or np.any(R<0) or np.any(P<0):raise ValueError('invalid stock')
    V=R+P
    if kind=='uniform_units':return np.divide(P,V,out=np.zeros(len(V),dtype=float),where=V>0)
    if kind=='maintained_half':return np.where(P>0,np.where(R>0,.5,1.),0.)
    raise ValueError('unknown selector')


def mixture(hR,hP,w):
    hR=np.asarray(hR,dtype=float);hP=np.asarray(hP,dtype=float);w=np.asarray(w,dtype=float)
    if hR.shape!=hP.shape or hR.shape!=w.shape:raise ValueError('mixture shape mismatch')
    if any(not np.all(np.isfinite(x)) or np.any(x<0) or np.any(x>1) for x in [hR,hP,w]):raise ValueError('invalid mixture probability')
    result=np.where(w==0,hR,np.where(w==1,hP,hR+w*(hP-hR)))
    if np.any(result<np.minimum(hR,hP)-1e-15) or np.any(result>np.maximum(hR,hP)+1e-15):raise AssertionError('mixture left convex hull')
    return result


def trial_path(h,E):
    if len(h)!=len(E) or any(type(e) is not int or e not in [0,1] for e in E):raise ValueError('reach requires conserved binary unit load')
    lam=[];cumulative=[];survival=[];L=0.;S=1.
    for hazard,count in zip(h,E):
        value=float(hazard);term=cumhaz_term(value) if count else 0.
        L+=term;S*=1-value if count else 1.
        lam.append(term);cumulative.append(L);survival.append(S)
    return dict(lam=np.asarray(lam),cumulative=np.asarray(cumulative),survival=np.asarray(survival),Lambda=L,S=S,RMST=1+float(np.sum(survival[:-1])))


def make_path(source,theta,a,capability,selection):
    base=source.intensity.base;stock=source.persistent_result;F=base.logQ
    z=transfer(F,a);QP=base.Q_path if a==1 else np.exp(z)
    CP=base.C_path if capability=='global' else (np.full(len(F),base.C_path[0]) if capability=='vintage_fixed' else None)
    if CP is None:raise ValueError('unknown persistent capability law')
    hR=c.a3.conditional_h(source)
    hP=np.array([one_step_hazard(float(C),float(Q),True,c.a1.ex.BARRIER,c.a1.ex.ALPHA) for C,Q in zip(CP,QP)])
    w=selection_weights(stock.R_path,stock.P_path,selection);hm=mixture(hR,hP,w)
    result=trial_path(hm,source.E_path)
    result.update(source=source,zP=z,hR=hR,hP=hP,wP=w,h_mix=hm,birth_F=float(F[0]),birth_logC=float(base.logC[0]))
    return result


def rates_and_phase(theta,a,capability,selection,prefix_saturated=False):
    cfg=c.config()['reach'];D=lambda x:Decimal(str(x))
    g=D(cfg['g_base']);f=D(cfg['q_aut'])+D(theta)*g
    br=D(cfg['alpha'])*(f-g);bp=D(cfg['alpha'])*(D(a)*f-(g if capability=='global' else 0));gamma=D(cfg['stock_KAPPA'])*g
    if prefix_saturated:literal=uncapped='zero_finite_exposed_mixture_saturation'
    else:
        literal='positive_summable_persistent_suffix' if bp>0 else 'zero_nonsummable_persistent_suffix'
        if selection=='uniform_units':positive=br>0 and gamma>0
        elif selection=='maintained_half':positive=br>0 and bp>0
        else:raise ValueError('unknown selector')
        uncapped='positive_both_weighted_accounts_summable' if positive else 'zero_weighted_account_divergence'
    return dict(beta_R=float(br),beta_P=float(bp),stock_gamma=float(gamma),tail_literal_cap=literal,tail_uncapped=uncapped,terminal_magnitude='unevaluated')


def decompose(base,intervention,start,duration):
    E=base['source'].E_path
    if E!=intervention['source'].E_path:raise ValueError('selection attribution requires matched exercised load')
    maps={key:trial_path(mixture(hR,hP,w),E)['lam'] for key,hR,hP,w in [('BB',base['hR'],base['hP'],base['wP']),('IB',intervention['hR'],intervention['hP'],base['wP']),('BI',base['hR'],base['hP'],intervention['wP']),('II',intervention['hR'],intervention['hP'],intervention['wP'])]}
    df=maps['IB']-maps['BB'];ss=maps['II']-maps['IB'];sf=maps['BI']-maps['BB'];ds=maps['II']-maps['BI']
    step=dict(danger_first=df,selection_second=ss,selection_first=sf,danger_second=ds,symmetric_danger=(df+ds)/2,symmetric_selection=(sf+ss)/2,interaction=maps['II']-maps['IB']-maps['BI']+maps['BB'])
    totals={f'F_{k}':math.fsum(float(x) for x in v) for k,v in maps.items()};totals.update({k:math.fsum(float(x) for x in v) for k,v in step.items()})
    delta=totals['F_II']-totals['F_BB'];totals['delta_Lambda']=delta
    totals['closure_error']=max(abs(totals[a]+totals[b]-delta) for a,b in [('danger_first','selection_second'),('danger_second','selection_first'),('symmetric_danger','symmetric_selection')])
    t=np.arange(1,len(E)+1)
    for key in SPLIT_KEYS:
        assert np.all(np.abs(step[key][t<start])<=1e-12)
        for region,mask in [('during',(t>=start)&(t<start+duration)),('after',t>=start+duration)]:totals[key+'_'+region]=math.fsum(float(x) for x in step[key][mask])
    return totals


def source_cache():
    cfg=c.config()['reach'];stored={}
    with (c.ROOT/'sc_a3/outputs/paths.csv').open(newline='') as handle:
        import csv
        for row in csv.DictReader(handle):
            if row['architecture']=='persistent':stored[(float(row['theta']),row['arm'],int(row['t']))]=row
    cache={};recoveries=[]
    for theta in cfg['theta']:
        for arm,slow,only in c.a3.arms(c.a3.config()):
            source,_=c.a3.adapted_path(theta,'persistent',slow,only);c.a3.check_partition(source)
            base=source.intensity.base;stock=source.persistent_result;h=c.a3.conditional_h(source)
            for i in range(cfg['horizon']):
                row=stored[(theta,arm,i+1)]
                values=dict(logC=base.logC[i],logQ=base.logQ[i],C=base.C_path[i],Q=base.Q_path[i],total_created=stock.Mtotal_path[i],retirable_created=stock.Mret_path[i],persistent_created=stock.Mpers_path[i],R=stock.R_path[i],P=stock.P_path[i],V=stock.V_path[i],retired_before=stock.nret_retirable_path[i],removed_after=source.actual_retirement_path[i],I=source.I_path[i],E=source.E_path[i],masked_h=base.h_path[i],conditional_h=h[i],native_Lambda=source.intensity.Lambda_path[i],native_S=source.intensity.S_path[i])
                for key,value in values.items():
                    if float(row[key])!=float(value):raise AssertionError('SC-A3 source recovery '+key)
            prior=next(r for r in c.read(c.ROOT/'sc_a3/outputs/endpoints.csv') if r['architecture']=='persistent' and float(r['theta'])==theta and r['arm']==arm)
            assert source.intensity.rmst==float(prior['RMST'])
            assert int(stock.Mtotal_path[0])==21 and int(stock.R_path[0])==20 and int(stock.P_path[0])==1
            cache[(theta,arm)]=source
            recoveries.append(dict(theta=theta,arm=arm,recovered_rows=400,bitwise_stock_exposure_hazard_Lambda_S=True,RMST_exact=True,birth_total=21,birth_R=20,birth_P=1))
    return cache,recoveries


def execute(output):
    cfg=c.config()['reach'];sources,recovered=source_cache();endpoints=[];effects=[];recoveries=[];max_native_error=0.;saturated=0;underflow=0
    witnesses=c.Table(output/'reach_witnesses.csv',WITNESS_SCHEMA)
    try:
        for theta,a,capability,selection in itertools.product(cfg['theta'],cfg['a'],cfg['capability'],cfg['selection']):
            baseline=make_path(sources[(theta,'baseline')],theta,a,capability,selection)
            homogeneous_baseline=sources[(theta,'baseline')].intensity.Lambda_total
            for arm,slow,only in c.a3.arms(c.a3.config()):
                source=sources[(theta,arm)];path=baseline if slow is None else make_path(source,theta,a,capability,selection)
                case=f'theta{theta:g}_a{a:g}_{capability}_{selection}_{arm}'
                homogeneous=source.intensity.Lambda_total;homogeneous_delta=homogeneous-homogeneous_baseline;delta=path['Lambda']-baseline['Lambda'];direction,_=c.direction(delta,baseline['Lambda'],path['Lambda'])
                sat=next((i+1 for i,(h,E) in enumerate(zip(path['h_mix'],source.E_path)) if E and h>=1),-1)
                isunderflow=path['S']==0 and math.isfinite(path['Lambda']);saturated+=sat>0;underflow+=isunderflow
                s,duration=('',0) if slow is None else slow
                stock=source.persistent_result
                endpoints.append(dict(case_id=case,theta=theta,a=a,capability=capability,selection=selection,arm=arm,slowdown=s,duration=duration,T=cfg['horizon'],birth_logC=path['birth_logC'],birth_F=path['birth_F'],zP_final=float(path['zP'][-1]),Lambda=path['Lambda'],logS=-path['Lambda'],S=path['S'],RMST=path['RMST'],delta_Lambda=delta,direction=direction,homogeneous_Lambda=homogeneous,homogeneous_delta=homogeneous_delta,absolute_reach_contrast=path['Lambda']-homogeneous,intervention_reach_contrast=delta-homogeneous_delta,exposure_count=sum(source.E_path),P_final=int(stock.P_path[-1]),R_final=int(stock.R_path[-1]),total_created_final=int(stock.Mtotal_path[-1]),retired_final=int(stock.nret_retirable_path[-1]+source.actual_retirement_path[-1]),wP_min=float(np.min(path['wP'])),wP_max=float(np.max(path['wP'])),wP_final=float(path['wP'][-1]),weighted_R_probability_sum=math.fsum(float(x) for x in (1-path['wP'])*path['hR']),weighted_P_probability_sum=math.fsum(float(x) for x in path['wP']*path['hP']),first_mixture_saturation=sat,finite_survival_underflow=isunderflow,**rates_and_phase(theta,a,capability,selection,sat>0)))
                if a==1 and capability=='global':
                    assert np.array_equal(path['h_mix'],source.h_path)
                    assert np.array_equal(path['cumulative'],source.intensity.Lambda_path) and np.array_equal(path['survival'],source.intensity.S_path)
                    assert path['Lambda']==source.intensity.Lambda_total and path['RMST']==source.intensity.rmst
                    recoveries.append(dict(case_id=case,theta=theta,capability=capability,a=a,selection=selection,arm=arm,rows=400,conditional_hazard_bitwise=True,exposure_stock_bitwise=True,Lambda_S_bitwise=True,RMST_exact=True))
                if slow is not None:
                    totals=decompose(baseline,path,cfg['onset'],duration)
                    error=max(abs(totals['F_BB']-baseline['Lambda']),abs(totals['F_II']-path['Lambda']),abs(totals['delta_Lambda']-delta));max_native_error=max(max_native_error,error)
                    assert totals['closure_error']<=1e-12 and error<=1e-12
                    effects.append(dict(case_id=case,theta=theta,a=a,capability=capability,selection=selection,arm=arm,homogeneous_delta=homogeneous_delta,intervention_reach_contrast=totals['delta_Lambda']-homogeneous_delta,**totals))
                base=source.intensity.base
                for t in cfg['witness_steps']:
                    i=t-1;w=float(path['wP'][i]);hR=float(path['hR'][i]);hP=float(path['hP'][i])
                    witnesses.add(dict(case_id=case,theta=theta,a=a,capability=capability,selection=selection,arm=arm,t=t,logC=float(base.logC[i]),F=float(base.logQ[i]),birth_logC=path['birth_logC'],birth_F=path['birth_F'],zP=float(path['zP'][i]),R=int(stock.R_path[i]),P=int(stock.P_path[i]),E=source.E_path[i],wP=w,h_R=hR,h_P=hP,h_mix=float(path['h_mix'][i]),weighted_R_probability=(1-w)*hR,weighted_P_probability=w*hP,step_Lambda=float(path['lam'][i]),cumulative_Lambda=float(path['cumulative'][i]),S=float(path['survival'][i])))
    finally:witnesses.close()
    for name,rows,schema in [('reach_endpoints',endpoints,END_SCHEMA),('reach_effects',effects,EFFECT_SCHEMA),('source_recovery',recovered,SOURCE_SCHEMA),('homogeneous_recovery',recoveries,RECOVERY_SCHEMA)]:c.write(output/(name+'.csv'),rows,schema)
    assert (len(endpoints),len(effects),len(recovered),len(recoveries),witnesses.count)==(504,432,42,84,9072)
    return dict(status='PASS',paths=len(endpoints),effects=len(effects),source_profiles_recovered=len(recovered),source_rows_recovered=16800,global_a1_exact_recovery_paths=len(recoveries),global_a1_exact_recovery_rows=sum(r['rows'] for r in recoveries),witness_rows=witnesses.count,max_native_effect_error=max_native_error,max_effect_closure_error=max(r['closure_error'] for r in effects),finite_mixture_saturation_cases=saturated,finite_survival_underflow_cases=underflow,extended_horizon_steps=0)
