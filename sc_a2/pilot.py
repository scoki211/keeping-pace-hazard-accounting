"""SC-A2 isolated successor: clocks, exact integer exposure, H law and attribution."""
import time
BOOT_TIME = time.perf_counter()
import csv
from decimal import Decimal, localcontext, ROUND_CEILING
from functools import lru_cache
import hashlib
import itertools
import json
import math
from pathlib import Path
import resource
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sc_a1 import pilot as a1
from hazard import one_step_hazard
IMPORT_SECONDS = time.perf_counter() - BOOT_TIME
HERE = Path(__file__).resolve().parent
CONFIG_HASH = 'f1ea643e526388648f02e04bfc9307cd58e670482165d4d68a634d3d7beef9cb'

ENDPOINT_SCHEMA = ['group','case_id','SC_A1_cell_id','g','theta','psi','q_aut','dependence','endpoint','T','stop_logC','overshoot','beta','eta','xi','common_margin','idiosyncratic_margin','independent_margin','declining_margin','d_common_dg','d_idiosyncratic_dg','analytic_phase','Lambda','common_Lambda','idiosyncratic_Lambda','logS','S','RMST_steps','max_E','max_E_bits']
BOUND_SCHEMA = ['group','case_id','SC_A1_cell_id','g','theta','psi','dependence','prefix_T','finite_Lambda','finite_S','analytic_phase','remainder_lower','remainder_upper','Lambda_infinity_lower','Lambda_infinity_upper','S_infinity_lower','S_infinity_upper','status']
PAIR_SCHEMA = ['theta','psi','dependence','endpoint','g_low','g_high','T_low','T_high','delta_Lambda','Lambda_zero_tolerance','Lambda_direction','delta_S','S_zero_tolerance','S_direction','d_common_dg','d_idiosyncratic_dg','phase_low','phase_high']
TERMINAL_PAIR_SCHEMA = ['group','dependence','g_low','g_high','case_low','case_high','Lambda_low_lower','Lambda_low_upper','Lambda_high_lower','Lambda_high_upper','S_low_lower','S_low_upper','S_high_lower','S_high_upper','Lambda_direction','S_direction','proven']
PATH_SCHEMA = ['theta','arm','t','logC','logQ','C','Q','M','retired','available','E','masked_h','conditional_h','native_Lambda','native_S']
STEP_SCHEMA = ['theta','arm','t','window_region','h_B','h_I','E_B','E_I','lambda_BB','lambda_IB','lambda_BI','lambda_II','danger_first','exposure_second','exposure_first','danger_second','symmetric_danger','symmetric_exposure','interaction']
DECOMP_SCHEMA = ['theta','arm','slowdown','duration','window_start','window_end_exclusive','F_BB','F_IB','F_BI','F_II','native_baseline_Lambda','native_intervention_Lambda','delta_Lambda','danger_first','exposure_second','exposure_first','danger_second','symmetric_danger','symmetric_exposure','interaction','closure_error','gate_closure_steps','extra_exposure_steps','symmetric_exposure_gate_only','danger_first_during','danger_first_after','danger_second_during','danger_second_after','symmetric_danger_during','symmetric_danger_after','exposure_first_during','exposure_first_after','exposure_second_during','exposure_second_after','symmetric_exposure_during','symmetric_exposure_after','relative_final_buffer']
WITNESS_SCHEMA = ['case_id','g','theta','psi','dependence','t','logC','logQ','h','E','E_bits','E_above_2pow53','u','step_Lambda','cumulative_Lambda','S','reason']


def config():
    raw = (HERE/'config.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != CONFIG_HASH: raise ValueError('SC-A2 frozen configuration changed')
    return json.loads(raw)


def read_csv(path):
    with path.open(newline='') as handle: return list(csv.DictReader(handle))


def write_csv(path, rows, schema):
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=schema, lineterminator='\n', extrasaction='raise')
        writer.writeheader()
        for row in rows:
            if set(row) != set(schema): raise ValueError('incomplete frozen output schema: '+str(set(row)^set(schema)))
            writer.writerow(row)


def verify_sources():
    inv = json.loads((HERE/'source_inventory.json').read_text())
    for r in inv['sources']+inv['local_preservation']:
        if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest() != r['sha256']:
            raise ValueError('source/local hash mismatch: '+r['path'])
    for r in json.loads((ROOT/'sc_a1/ARTIFACT_SHA256.json').read_text()):
        if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest() != r['sha256']:
            raise ValueError('SC-A1 manifest mismatch: '+r['path'])
    a1.verify_source_hashes()
    return dict(source_files=len(inv['sources']),local_files=len(inv['local_preservation']),SC_A1_manifest='PASS')


def migrate_SC_A1_row(row):
    """Historical theoretical kappa/config exposure_elasticity becomes current psi."""
    copied = dict(row)
    if 'psi' in copied: raise ValueError('ambiguous dual exposure schema')
    copied['psi'] = copied.pop('exposure_elasticity')
    return copied


def D(value): return Decimal(str(value))


@lru_cache(maxsize=64)
def integer_counts(eta_string, T, E0=10, precision=80):
    eta = Decimal(eta_string)
    if eta < 0: raise ValueError('negative eta needs a revised support/rate theory')
    with localcontext() as context:
        context.prec = precision
        result=[]
        for t in range(1,T+1):
            if eta == 0:
                count=E0
            else:
                y = (eta*t).exp()  # Correct rounding is half-even per Decimal contract.
                low = y.next_minus()*E0
                high = y.next_plus()*E0
                lo = int(low.to_integral_value(rounding=ROUND_CEILING))
                hi = int(high.to_integral_value(rounding=ROUND_CEILING))
                if lo != hi: raise ArithmeticError('unresolved mathematical integer ceiling')
                count=lo
            if count<1: raise ValueError('lost positive exposure support')
            result.append(count)
    return tuple(result)


def stopping_index(logC, target=6., atol=1e-12):
    values=np.asarray(logC,dtype=float)
    hits=np.flatnonzero(values>=target-atol)
    if not len(hits): raise ValueError('destination absent from frozen horizon')
    i=int(hits[0]); overshoot=float(values[i]-target)
    if overshoot < -atol: raise AssertionError('premature destination stop')
    return i+1,float(values[i]),overshoot


def rate_spec(cfg, g, theta, psi, dep, q_aut=None):
    q=cfg['q_aut'] if q_aut is None else q_aut
    beta=D(cfg['alpha'])*(D(q)+(D(theta)-1)*D(g))
    eta=D(cfg['eta_aut'])+D(psi)*D(g)
    xi=D(cfg['xi']) if dep=='declining_half' else Decimal(0)
    common_derivative=D(cfg['alpha'])*(D(theta)-1)
    idio_derivative=common_derivative-D(psi)
    ind=beta-eta; declining=beta+D(cfg['xi'])-eta
    relevant=declining if dep=='declining_half' else (beta if dep=='perfect_common' else ind)
    if beta<0:phase='divergent_eventual_saturation'
    elif beta==0:phase='divergent_constant_marginal'
    elif relevant>0:phase='convergent'
    elif relevant==0:phase='divergent_comparable_equality'
    else:phase='divergent_idiosyncratic_account'
    return dict(beta=float(beta),eta=float(eta),xi=float(xi),common_margin=float(beta),
                idiosyncratic_margin=0. if dep=='perfect_common' else float(declining if dep=='declining_half' else ind),
                independent_margin=float(ind),declining_margin=float(declining),
                d_common_dg=float(common_derivative),d_idiosyncratic_dg=0. if dep=='perfect_common' else float(idio_derivative),
                analytic_phase=phase)


def normalized_path(cfg,g,theta,psi,dep,q_aut=None,T=None):
    T=max(cfg['checkpoints']) if T is None else T
    q=cfg['q_aut'] if q_aut is None else q_aut
    t=np.arange(1,T+1)
    lc,auto=g*t,q*t
    lq=a1.coupled_log_safety(auto,lc,theta)
    h=np.exp(np.minimum(0.,math.log(cfg['h0'])-cfg['alpha']*(lq-lc)))
    eta=D(cfg['eta_aut'])+D(psi)*D(g)
    E=integer_counts(str(eta),T,cfg['E0'],cfg['count_precision'])
    u=a1.share_path(dep,T,cfg['xi'])
    r=a1.h_transform(h,E,u)
    r.update(logC=lc,logQ=lq,h=h,E=E,u=u)
    return r


def outcome(path,T):
    total=float(path['cumulative'][T-1])
    return dict(Lambda=total,common_Lambda=math.fsum(float(x) for x in path['common'][:T]),
        idiosyncratic_Lambda=math.fsum(float(x) for x in path['idio'][:T]),logS=-total,
        S=float(path['survival'][T-1]),RMST_steps=1+float(np.sum(path['survival'][:T-1])),
        max_E=max(path['E'][:T]),max_E_bits=max(path['E'][:T]).bit_length())


def bounds(cfg,g,theta,psi,dep,T,total,q_aut=None):
    rates=rate_spec(cfg,g,theta,psi,dep,q_aut)
    if rates['analytic_phase']!='convergent':
        return dict(remainder_lower=math.inf,remainder_upper=math.inf,
            Lambda_infinity_lower=math.inf,Lambda_infinity_upper=math.inf,
            S_infinity_lower=0.,S_infinity_upper=0.,status='analytic_divergence')
    beta,eta=rates['beta'],rates['eta'];h0=cfg['h0'];E0=cfg['E0'];xi=cfg['xi']
    hs=a1.geometric(h0,beta,T)
    if dep=='perfect_common':lo=hi=hs
    elif dep=='declining_half':
        us=.5*a1.geometric(h0,beta+xi,T)
        eus=.5*E0*a1.geometric(h0,beta+xi-eta,T)
        lo,hi=hs-us+eus,hs+us+eus
    else:
        u=1. if dep=='independent' else .5
        eus=u*E0*a1.geometric(h0,beta-eta,T)
        lo=(1-u)*hs+eus;hi=hs+eus
    hi/=1-h0*math.exp(-beta*T)
    padding=cfg['bound_rounding_rel']
    lo=max(0.,lo*(1-padding));hi*=1+padding
    prefix_error=padding*max(1.,total)
    lower=max(total,total-prefix_error+lo)
    upper=total+prefix_error+hi
    return dict(remainder_lower=lo,remainder_upper=hi,
        Lambda_infinity_lower=lower,Lambda_infinity_upper=upper,
        S_infinity_lower=math.exp(-upper),S_infinity_upper=min(math.exp(-total),math.exp(-lower)),
        status='analytic_inequalities_binary64_not_interval_certified')


def direction(delta,a,b,cfg):
    tol=cfg['paired_zero_atol']+cfg['paired_zero_rtol']*max(abs(a),abs(b))
    return ('numerical_zero' if abs(delta)<=tol else ('increase' if delta>0 else 'decrease')),tol


def conditional_danger(source):
    values=np.array([one_step_hazard(float(C),float(Q),True,a1.ex.BARRIER,a1.ex.ALPHA)
                     for C,Q in zip(source.C_path,source.Q_path)])
    exposed=source.I_path.astype(bool)
    if not np.array_equal(values[exposed],source.h_path[exposed]): raise AssertionError('conditional hazard changed native danger')
    return values


def decompose(hB,EB,hI,EI,start,duration):
    # All substituted inputs retain the source within-step joint law, here independence.
    u=np.ones(len(hB))
    maps={key:a1.h_transform(h,E,u)['lam'] for key,h,E in [('BB',hB,EB),('IB',hI,EB),('BI',hB,EI),('II',hI,EI)]}
    d_first=maps['IB']-maps['BB'];e_second=maps['II']-maps['IB']
    e_first=maps['BI']-maps['BB'];d_second=maps['II']-maps['BI']
    step=dict(danger_first=d_first,exposure_second=e_second,exposure_first=e_first,danger_second=d_second,
              symmetric_danger=(d_first+d_second)/2,symmetric_exposure=(e_first+e_second)/2,
              interaction=maps['II']-maps['IB']-maps['BI']+maps['BB'])
    totals={f'F_{key}':math.fsum(float(x) for x in arr) for key,arr in maps.items()}
    totals.update({key:math.fsum(float(x) for x in arr) for key,arr in step.items()})
    delta=totals['F_II']-totals['F_BB']
    errors=[abs(totals[d]+totals[e]-delta) for d,e in [('danger_first','exposure_second'),('danger_second','exposure_first'),('symmetric_danger','symmetric_exposure')]]
    totals.update(delta_Lambda=delta,closure_error=max(errors))
    times=np.arange(1,len(hB)+1)
    during=(times>=start)&(times<start+duration);after=times>=start+duration
    for key in ['danger_first','danger_second','symmetric_danger','exposure_first','exposure_second','symmetric_exposure']:
        totals[key+'_during']=math.fsum(float(x) for x in step[key][during])
        totals[key+'_after']=math.fsum(float(x) for x in step[key][after])
        if np.any(np.abs(step[key][times<start])>1e-12):raise AssertionError('counterfactual prehistory changed')
    totals['gate_closure_steps']=';'.join(str(t) for t,eB,eI in zip(times,EB,EI) if eB>eI)
    totals['extra_exposure_steps']=';'.join(str(t) for t,eB,eI in zip(times,EB,EI) if eI>eB)
    totals['symmetric_exposure_gate_only']=all(float(x)==0. for x,eB,eI in zip(step['symmetric_exposure'],EB,EI) if eB==eI)
    return totals,maps,step


def terminal_comparisons(rows):
    result=[]
    # Use the frozen1000 prefix for the tightest of the two prospectively evaluated bounds.
    selected=[r for r in rows if r['prefix_T']==1000]
    for group in ['review','exemplar']:
        deps=sorted({r['dependence'] for r in selected if r['group']==group})
        for dep in deps:
            rr=sorted([r for r in selected if r['group']==group and r['dependence']==dep],key=lambda r:r['g'])
            for low,high in zip(rr,rr[1:]):
                ll,lu=low['Lambda_infinity_lower'],low['Lambda_infinity_upper']
                hl,hu=high['Lambda_infinity_lower'],high['Lambda_infinity_upper']
                if hl>lu:direction_L='increase';proven=True
                elif hu<ll:direction_L='decrease';proven=True
                elif math.isinf(ll) and math.isinf(hl):direction_L='both_divergent';proven=True
                else:direction_L='unresolved';proven=False
                result.append(dict(group=group,dependence=dep,g_low=low['g'],g_high=high['g'],case_low=low['case_id'],case_high=high['case_id'],
                    Lambda_low_lower=ll,Lambda_low_upper=lu,Lambda_high_lower=hl,Lambda_high_upper=hu,
                    S_low_lower=low['S_infinity_lower'],S_low_upper=low['S_infinity_upper'],S_high_lower=high['S_infinity_lower'],S_high_upper=high['S_infinity_upper'],
                    Lambda_direction=direction_L,S_direction={'increase':'decrease','decrease':'increase','both_divergent':'both_zero','unresolved':'unresolved'}[direction_L],proven=proven))
    return result


def execute(output=HERE/'outputs'):
    if output.exists():raise FileExistsError('prior SC-A2 attempt/output exists; do not overwrite')
    cfg=config()
    dirty=subprocess.check_output(['git','status','--porcelain','--','sc_a2','tests/test_sc_a2.py'],cwd=ROOT,text=True)
    if dirty.strip():raise ValueError('SC-A2 must be locked before production execution: '+dirty)
    output.mkdir(parents=True)
    input_start=time.perf_counter()
    source_check=verify_sources()
    old_cfg=a1.config();old_cases=read_csv(ROOT/'sc_a1/outputs/cases.csv')
    old_retained=read_csv(ROOT/'sc_a1/outputs/retained_cases.csv')
    old_path_rows=read_csv(ROOT/'sc_a1/outputs/retained_trajectories.csv')
    old_paths={(float(r['theta']),r['arm'],int(r['t'])):r for r in old_path_rows}
    locked=json.loads((ROOT/'autonomous_safety_m3d2/config.json').read_text())
    # Independent retained Figure3 source census check, not a full D2 rerun.
    original_figure3=a1.f3.matched_rows(ROOT)
    input_seconds=time.perf_counter()-input_start
    numeric_start=time.perf_counter()
    cache={};endpoints=[];terminal=[];witnesses=[];migration_checks=[]
    grid=list(itertools.product(cfg['grid_theta'],cfg['grid_psi'],cfg['grid_g'],cfg['dependence']))
    groups=[('grid',[(g,theta,psi,dep,cfg['q_aut']) for theta,psi,g,dep in grid]),
            ('review',[(g,cfg['review_theta'],cfg['review_psi'],dep,cfg['q_aut']) for g,dep in itertools.product(cfg['grid_g'],cfg['dependence'])]),
            ('control',[(g,theta,cfg['control_psi'],dep,cfg['control_q_aut']) for g,theta,dep in itertools.product(cfg['grid_g'],cfg['control_theta'],cfg['control_dependence'])]),
            ('exemplar',[(g,cfg['review_theta'],cfg['review_psi'],dep,cfg['q_aut']) for g,dep in itertools.product(cfg['exemplar_g'],cfg['exemplar_dependence'])])]
    for group,cases in groups:
        for g,theta,psi,dep,q in cases:
            key=(g,theta,psi,dep,q)
            if key not in cache:cache[key]=normalized_path(cfg,g,theta,psi,dep,q)
            path=cache[key]
            case_id=f'g{g:g}_theta{theta:g}_psi{psi:g}_{dep}_q{q:g}'
            old_id=''
            if group in ['review','control']:
                matching=[r for r in old_cases if r['family']==('primary' if group=='review' else 'control') and float(r['g'])==g and float(r['theta'])==theta and float(migrate_SC_A1_row(r)['psi'])==psi and r['dependence']==dep]
                if len(matching)!=2:raise AssertionError('SC-A1 source identity absent/duplicated')
                old_id=matching[0]['cell_id']
                for r in matching:
                    T=int(r['T']); actual=outcome(path,T)
                    if actual['Lambda']!=float(r['Lambda_T']) or actual['S']!=float(r['S_T']):raise AssertionError('SC-A1 notation migration failed numerical equivalence')
                migration_checks.append(dict(case_id=case_id,SC_A1_cell_id=old_id,bitwise_Lambda_S=True))
            rates=rate_spec(cfg,g,theta,psi,dep,q)
            stop,stop_lc,overshoot=stopping_index(path['logC'],cfg['destination_logC'],cfg['destination_atol'])
            for label,T in [('T400',400),('T1000',1000),('destination',stop)]:
                endpoints.append(dict(group=group,case_id=case_id,SC_A1_cell_id=old_id,g=g,theta=theta,psi=psi,q_aut=q,dependence=dep,
                    endpoint=label,T=T,stop_logC=float(path['logC'][T-1]),overshoot=float(path['logC'][T-1]-cfg['destination_logC']) if label=='destination' else '',**rates,**outcome(path,T)))
            if group in ['review','exemplar']:
                for T in cfg['checkpoints']:
                    actual=outcome(path,T)
                    terminal.append(dict(group=group,case_id=case_id,SC_A1_cell_id=old_id,g=g,theta=theta,psi=psi,dependence=dep,prefix_T=T,
                        finite_Lambda=actual['Lambda'],finite_S=actual['S'],analytic_phase=rates['analytic_phase'],**bounds(cfg,g,theta,psi,dep,T,actual['Lambda'],q)))
            if group=='exemplar':
                crossing=next((i+1 for i,e in enumerate(path['E']) if e>2**53),None)
                steps={1,stop,400,1000}
                if crossing:steps.update([crossing-1,crossing,crossing+1])
                for t in sorted(steps):
                    i=t-1
                    witnesses.append(dict(case_id=case_id,g=g,theta=theta,psi=psi,dependence=dep,t=t,
                        logC=float(path['logC'][i]),logQ=float(path['logQ'][i]),h=float(path['h'][i]),E=path['E'][i],E_bits=path['E'][i].bit_length(),E_above_2pow53=path['E'][i]>2**53,
                        u=float(path['u'][i]),step_Lambda=float(path['lam'][i]),cumulative_Lambda=float(path['cumulative'][i]),S=float(path['survival'][i]),
                        reason='count_limit' if crossing and abs(t-crossing)<=1 else ('destination' if t==stop else 'checkpoint_or_initial_update')))
    if len(cache)!=268 or len(endpoints)!=840 or len(terminal)!=32:raise AssertionError('frozen grid scope violated')
    grid_pairs=[]
    for theta,psi,dep,label in itertools.product(cfg['grid_theta'],cfg['grid_psi'],cfg['dependence'],['T400','T1000','destination']):
        rr=sorted([r for r in endpoints if r['group']=='grid' and r['theta']==theta and r['psi']==psi and r['dependence']==dep and r['endpoint']==label],key=lambda r:r['g'])
        for low,high in zip(rr,rr[1:]):
            dL=high['Lambda']-low['Lambda'];dS=high['S']-low['S']
            dl,lt=direction(dL,low['Lambda'],high['Lambda'],cfg);ds,st=direction(dS,low['S'],high['S'],cfg)
            grid_pairs.append(dict(theta=theta,psi=psi,dependence=dep,endpoint=label,g_low=low['g'],g_high=high['g'],T_low=low['T'],T_high=high['T'],
                delta_Lambda=dL,Lambda_zero_tolerance=lt,Lambda_direction=dl,delta_S=dS,S_zero_tolerance=st,S_direction=ds,
                d_common_dg=low['d_common_dg'],d_idiosyncratic_dg=low['d_idiosyncratic_dg'],phase_low=low['analytic_phase'],phase_high=high['analytic_phase']))
    terminal_pairs=terminal_comparisons(terminal)
    retained_paths=[];decomposition=[];decomp_steps=[];recovery_errors=[]
    for theta in cfg['retained_theta']:
        base=a1.retained_path(old_cfg,theta);hB=conditional_danger(base);EB=tuple(int(x) for x in base.I_path)
        arms=[('baseline',None,False)]+[(f'{kind}_s{s}',(s,duration),kind=='capability_only') for kind in ['combined','capability_only'] for s,duration in locked['EQ_PROFILES']]
        for arm,slow,only in arms:
            source=base if slow is None else a1.retained_path(old_cfg,theta,slow,only)
            hI=conditional_danger(source);EI=tuple(int(x) for x in source.I_path)
            prior=next(r for r in old_retained if float(r['theta'])==theta and r['arm']==arm)
            err=max(abs(source.Lambda_total-float(prior['Lambda_T'])),abs(source.rmst-float(prior['RMST_steps'])),abs(source.S_path[-1]-float(prior['S_T'])))
            recovery_errors.append(float(err))
            if err>cfg['recovery_atol']:raise AssertionError('retained SC-A1 endpoint recovery')
            for i in range(400):
                previous=old_paths[(theta,arm,i+1)]
                for old_key,field in [('C','C_path'),('Q','Q_path'),('logC','logC'),('logQ','logQ'),('marginal_hazard','h_path'),('cumulative_Lambda','Lambda_path'),('S','S_path')]:
                    if float(previous[old_key])!=float(getattr(source,field)[i]):raise AssertionError('SC-A1 retained full path changed: '+old_key)
                if int(previous['E'])!=EI[i]:raise AssertionError('SC-A1 retained support path changed')
                retained_paths.append(dict(theta=theta,arm=arm,t=i+1,logC=float(source.logC[i]),logQ=float(source.logQ[i]),C=float(source.C_path[i]),Q=float(source.Q_path[i]),
                    M=int(source.M_path[i]),retired=int(source.nret_path[i]),available=int(source.avail_path[i]),E=EI[i],masked_h=float(source.h_path[i]),conditional_h=float(hI[i]),native_Lambda=float(source.Lambda_path[i]),native_S=float(source.S_path[i])))
            if slow is not None:
                s,duration=slow;start=locked['T0_MAIN']
                totals,maps,step=decompose(hB,EB,hI,EI,start,duration)
                if totals['closure_error']>cfg['recovery_atol']:raise AssertionError('allocation closure')
                if abs(totals['F_BB']-base.Lambda_total)>cfg['recovery_atol'] or abs(totals['F_II']-source.Lambda_total)>cfg['recovery_atol']:raise AssertionError('native F recovery')
                expected=';'.join(str(t) for t in range(107,120)) if s==0 else ''
                if totals['gate_closure_steps']!=expected or totals['extra_exposure_steps']:raise AssertionError('pause gate support differs from recovered source')
                row=dict(theta=theta,arm=arm,slowdown=s,duration=duration,window_start=start,window_end_exclusive=start+duration,
                    native_baseline_Lambda=base.Lambda_total,native_intervention_Lambda=source.Lambda_total,
                    relative_final_buffer=float((source.logQ-source.logC-base.logQ+base.logC)[-1]),**totals)
                decomposition.append(row)
                for i in range(400):
                    t=i+1;region='before' if t<start else ('during' if t<start+duration else 'after')
                    decomp_steps.append(dict(theta=theta,arm=arm,t=t,window_region=region,h_B=float(hB[i]),h_I=float(hI[i]),E_B=EB[i],E_I=EI[i],
                        **{'lambda_'+key:float(arr[i]) for key,arr in maps.items()},**{key:float(arr[i]) for key,arr in step.items()}))
    numerical_seconds=time.perf_counter()-numeric_start
    serialization_start=time.perf_counter()
    for filename,data,schema in [('endpoints.csv',endpoints,ENDPOINT_SCHEMA),('terminal_bounds.csv',terminal,BOUND_SCHEMA),('terminal_pairs.csv',terminal_pairs,TERMINAL_PAIR_SCHEMA),('grid_pairs.csv',grid_pairs,PAIR_SCHEMA),('decomposition.csv',decomposition,DECOMP_SCHEMA),('decomposition_steps.csv',decomp_steps,STEP_SCHEMA),('retained_paths.csv',retained_paths,PATH_SCHEMA),('witnesses.csv',witnesses,WITNESS_SCHEMA)]:write_csv(output/filename,data,schema)
    (output/'migration_checks.json').write_text(json.dumps(migration_checks,indent=2)+'\n')
    serialization_seconds=time.perf_counter()-serialization_start
    elapsed=time.perf_counter()-BOOT_TIME
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024**2 if sys.platform=='darwin' else 1024)
    checks=dict(status='PASS',unique_normalized_trajectories=len(cache),endpoint_rows=len(endpoints),terminal_rows=len(terminal),grid_pair_rows=len(grid_pairs),terminal_pair_rows=len(terminal_pairs),retained_path_rows=len(retained_paths),decomposition_rows=len(decomposition),decomposition_step_rows=len(decomp_steps),witness_rows=len(witnesses),
        max_retained_recovery_error=max(recovery_errors),retained_bitwise_recovered_path_rows=len(old_paths),max_decomposition_closure_error=max(r['closure_error'] for r in decomposition),SC_A1_migration_cases=len(migration_checks),original_Figure3_recovered_rows=len(original_figure3),scientific_randomness=False,source_checks=source_check,
        config_SHA256=CONFIG_HASH,implementation_lock=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),imports_seconds=IMPORT_SECONDS,input_census_seconds=input_seconds,numerical_seconds=numerical_seconds,serialization_seconds=serialization_seconds,total_imports_through_reporting_seconds=elapsed,peak_RSS_MiB=rss,
        extra_tail_steps=0,integer_count_cache=integer_counts.cache_info()._asdict())
    if elapsed>cfg['numerical_runtime_limit_seconds'] or rss>cfg['peak_RSS_limit_MiB']:checks['status']='STOP_RESOURCE_SCOPE'
    (output/'execution.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(json.dumps(checks,indent=2))


if __name__=='__main__':execute()
