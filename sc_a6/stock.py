"""C2 adapter to unchanged earned-stock / partition / remediation evaluators."""
import math
import numpy as np
import exact_g as ex
import exposure_intensity as ei
import persistent_danger as pd
import scalable_remediation as sr
from hazard import one_step_hazard
from .core import *


def settings():
    base = dict(onset=100, quota=1, M0=20, kappa=.8)
    cases = [('base', 'base', base)]
    for factor, values in [('onset',[50,100,150,200]),('quota',[1,2]),('M0',[10,20,40]),('kappa',[.6,.8,1.])]:
        for value in values:
            if value != base[factor]:
                cases.append((factor+str(value),factor,dict(base, **{factor:value})))
    return cases


def stock_path(theta, architecture, arm, setting, gate='binary', T=400):
    name,s,dur,combined = arm
    t0 = setting['onset']
    lc = schedule(.02,t0,s,dur,T)
    auto = tv.logcap_path([(1,.01)],T) if not combined or dur==0 else tv.logcap_path([(1,.01),(t0,.01+.16/dur),(t0+dur,.01)],T)
    lq = a1.coupled_log_safety(auto,lc,theta)
    spec = pd.spec_all_retirable() if architecture=='removable' else pd.spec_first_created_unit_persistent()
    result = sr.exact_scalable_remediation(lc,spec,sr.spec_constant(setting['quota']),ei.spec_one(),
        logQ=lq,t_horizon=T,m0=setting['M0'],kappa=setting['kappa'])
    maximum = int(max(result.Mtotal_path))
    require(maximum < 2**60,'stock cap active: '+str(setting))
    h = np.array([one_step_hazard(float(C),float(Q),True,ex.BARRIER,ex.ALPHA)
        for C,Q in zip(result.intensity.base.C_path,result.intensity.base.Q_path)])
    E = result.E_path if gate=='binary' else tuple(int(r)+int(p) for r,p in zip(result.R_path,result.P_path))
    p = a1.h_transform(h,E,np.ones(T))
    p.update(h=h,E=E,logC=lc,logQ=lq,stock=result,max_stock=maximum,
        phase='divergent' if theta<=.5 else 'convergent')
    return p


def max_safe_horizon(setting, cap=2000):
    # Prospective analytic guard check, independent of any observed outcome.
    T=min(cap, int(math.floor(math.log((2**60-1)/setting['M0'])/(setting['kappa']*.02))))
    while math.ceil(setting['M0']*math.exp(.02*T)**setting['kappa']) >= 2**60:
        T-=1
    return T


def stock_allocation(b,i):
    hb,hi=b['h'],i['h']; eb=np.array(b['E'],dtype=float); ei_=np.array(i['E'],dtype=float)
    with np.errstate(divide='ignore'):
        lb=-np.log1p(-hb); li=-np.log1p(-hi)
    bb=eb*lb; ib=eb*li; bi=ei_*lb; ii=ei_*li
    Dsym=math.fsum(map(float,((ib-bb)+(ii-bi))/2))
    Xsym=math.fsum(map(float,((bi-bb)+(ii-ib))/2))
    delta=float(i['cumulative'][-1]-b['cumulative'][-1])
    require(abs(Dsym+Xsym-delta)<1e-12,'C2 allocation closure')
    return dict(D_sym=Dsym,X_sym=Xsym,allocation_closure_error=Dsym+Xsym-delta)


def run():
    binary=[]; graded=[]; delays=[]; baseline=arms()[0]
    grids=[('binary',settings()),('graded', [('graded_t'+str(t),'onset',dict(onset=t,quota=1,M0=20,kappa=.8)) for t in [100,200]])]
    for gate,cases in grids:
        for setting_id,factor,setting in cases:
            for theta in CFG['c2']['theta']:
                for arch in ['removable','persistent']:
                    b=stock_path(theta,arch,baseline,setting,gate)
                    for arm in arms():
                        i=b if arm[0]=='baseline' else stock_path(theta,arch,arm,setting,gate)
                        extra=[t+1 for t,(eb,ei_) in enumerate(zip(b['E'],i['E'])) if eb>0 and ei_==0]
                        meta=dict(setting_id=setting_id,factor=factor,gate=gate,theta=theta,architecture=arch,
                            arm=arm[0],slowdown=arm[1],duration=arm[2],**setting)
                        row=dict(**meta,T=400,**compare(finite(b['cumulative'][-1]),finite(i['cumulative'][-1]),arm[0]=='baseline'),
                            **stock_allocation(b,i),R_B_onset=int(b['stock'].R_path[setting['onset']-1]),
                            R_I_onset=int(i['stock'].R_path[setting['onset']-1]),additional_closed_steps=len(extra),
                            additional_closed_step_indices=';'.join(map(str,extra)),
                            max_stock_B=b['max_stock'],max_stock_I=i['max_stock'],guard_active=False)
                        (binary if gate=='binary' else graded).append(row)
                    if theta in [0,.5]:
                        T=max_safe_horizon(setting)
                        bd=stock_path(theta,arch,baseline,setting,gate,T)
                        for arm in arms()[1:]:
                            id_=stock_path(theta,arch,arm,setting,gate,T)
                            meta=dict(setting_id=setting_id,gate=gate,theta=theta,architecture=arch,arm=arm[0],**setting,
                                max_stock_B=bd['max_stock'],max_stock_I=id_['max_stock'],guard_active=False)
                            delays.extend(delay(bd,id_,meta,T,'stock_guard_limit' if T<2000 else 'horizon_limit'))
    write('c2_binary_sensitivity.csv',binary)
    write('c2_graded.csv',graded)
    write('c2_delay.csv',delays)
    return dict(binary_rows=len(binary),graded_rows=len(graded),delay_rows=len(delays),
        max_stock=max(r['max_stock_I'] for r in binary+graded+delays),
        guard_active=False,guard_limited_delay_rows=sum(r['horizon']<2000 for r in delays))
