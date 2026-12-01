"""SC-A3 source-delegating profile/partition composition; no source mutations."""
import time
BOOT_TIME=time.perf_counter()
import csv
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import resource
import subprocess
import sys
import numpy as np
from sc_a2 import pilot as a2
from sc_a1 import pilot as a1
import persistent_danger as pd
import scalable_remediation as sr
import exposure_intensity as ei
IMPORT_SECONDS=time.perf_counter()-BOOT_TIME
ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve().parent
CONFIG_HASH='e8d7a3de3245f1b7616e386ce19d3cde15496ec956abdb23420ab9d335c0f6de'
PATH_SCHEMA='architecture theta arm t logC logQ C Q total_created new_created retirable_created persistent_created R P V retired_before removed_after retired_after I L E masked_h conditional_h step_Lambda native_Lambda native_S'.split()
ENDPOINT_SCHEMA='architecture theta arm slowdown duration T Lambda S logS RMST delta_Lambda direction final_relative_buffer initial_created initial_R initial_P total_created_final total_new_created retired_final removed_total R_final P_final exposure_count closed_steps closure_indices reopening_indices support_differences_from_baseline first_saturation_step cap_active_steps beta tail_literal_cap tail_uncapped_law terminal_magnitude'.split()
DECOMP_SCHEMA=['architecture']+a2.DECOMP_SCHEMA
STEP_SCHEMA=['architecture']+a2.STEP_SCHEMA
ALLOCATION_KEYS='danger_first exposure_second exposure_first danger_second symmetric_danger symmetric_exposure interaction'.split()
CONTRAST_SCHEMA='theta arm delta_removable delta_persistent delta_change'.split()+[key+'_'+kind for key in ALLOCATION_KEYS for kind in ['removable','persistent','change']]+['closure_error']
MATCH_SCHEMA='theta arm max_logC_error max_logQ_error max_conditional_h_error max_created_error changed_retired_steps changed_R_steps extra_exposure_steps designation_step designation_total removable_at_designation persistent_at_designation'.split()
PREDICTION_SCHEMA='architecture theta arm min_danger_difference max_danger_difference materially_lower_danger_steps materially_higher_danger_steps exposure_equal delta_Lambda direction'.split()


def config():
    raw=(HERE/'config.json').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=CONFIG_HASH:raise ValueError('frozen config changed')
    return json.loads(raw)


def verify_sources():
    inv=json.loads((HERE/'source_inventory.json').read_text())
    for r in inv['sources']+inv['local_preservation']:
        if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()!=r['sha256']:raise ValueError('preservation mismatch '+r['path'])
    for name in ['sc_a1','sc_a2']:
        for r in json.loads((ROOT/name/'ARTIFACT_SHA256.json').read_text()):
            if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()!=r['sha256']:raise ValueError('historical manifest mismatch '+r['path'])
    a2.verify_sources()
    return dict(source_files=len(inv['sources']),local_files=len(inv['local_preservation']),SC_A1_manifest='PASS',SC_A2_manifest='PASS')


def arms(cfg):
    return [('baseline',None,False)]+[(f'{kind}_s{s}',(s,d),kind=='capability_only') for kind in ['combined','capability_only'] for s,d in cfg['profiles']]


def adapted_path(theta,architecture,slowdown=None,capability_only=False):
    cfg=config()
    if architecture not in cfg['architectures']:raise ValueError('unknown architecture')
    # The original compiler/evaluator earns exogenous C/Q and the unique creation recipe.
    original=a1.retained_path(a1.config(),theta,slowdown,capability_only)
    spec=pd.spec_all_retirable() if architecture=='removable' else pd.spec_first_created_unit_persistent()
    result=sr.exact_scalable_remediation(original.logC,spec,sr.spec_one(),ei.spec_one(),
        logQ=original.logQ,t_horizon=cfg['horizon'])
    return result,original


def conditional_h(result):return a2.conditional_danger(result.intensity.base)


def check_partition(result):
    stock=result.persistent_result; cfg=config(); total=stock.Mtotal_path
    assert np.array_equal(stock.Mret_path+stock.Mpers_path,total)
    assert np.all(np.diff(total)>=0) and np.all(total<=cfg['total_stock_cap'])
    assert np.array_equal(stock.R_path+stock.P_path,stock.V_path)
    assert np.array_equal(stock.R_path,stock.Mret_path-stock.nret_retirable_path)
    assert np.array_equal(stock.P_path,stock.Mpers_path)
    removed=result.actual_retirement_path
    assert np.array_equal(removed,np.minimum(stock.R_path,1))
    assert np.all(removed[stock.I_path==0]==0)
    assert np.array_equal(stock.nret_retirable_path[1:],stock.nret_retirable_path[:-1]+removed[:-1])
    assert np.array_equal(stock.I_path,(stock.V_path>0).astype(np.int8))
    assert tuple(int(x) for x in stock.I_path)==result.E_path
    if stock.persistence_spec.kind=='first_created_unit_persistent':
        assert np.all(stock.P_path==1)
        assert int(total[0])==cfg['designation_total_stock']==21
        assert int(stock.Mret_path[0])==20
    return True


def check_null(result,original):
    base=result.intensity.base
    for key in ['logC','logQ','C_path','Q_path','M_path','Mtot_path','nret_path','avail_path','I_path','h_path','Lambda_path','S_path']:
        assert np.array_equal(getattr(base,key),getattr(original,key)),key
    assert result.intensity.rmst==original.rmst
    assert result.intensity.Lambda_total==original.Lambda_total
    return True


def step_indices(values):return ';'.join(str(i+1) for i,value in enumerate(values) if value)


def transitions(gate):
    previous=np.r_[1,gate[:-1]]
    return step_indices((previous==1)&(gate==0)),step_indices((previous==0)&(gate==1))


def tail_classification(theta,architecture,prefix_saturated=False):
    cfg=config(); beta=Decimal(str(cfg['alpha']))*(Decimal(str(cfg['q_aut']))+(Decimal(str(theta))-1)*Decimal(str(cfg['g_base'])))
    if prefix_saturated: literal=uncapped='zero_survival_finite_exposed_saturation'
    elif beta<0: literal=uncapped='zero_survival_exposed_saturation_before_cap'
    elif beta==0:
        literal='positive_survival_finite_support_literal_cap' if architecture=='removable' else 'zero_survival_constant_hazard_permanent_support'
        uncapped='zero_survival_constant_hazard_permanent_support'
    else:
        literal='positive_survival_finite_support_literal_cap' if architecture=='removable' else 'positive_survival_summable_permanent_exposure'
        uncapped='positive_survival_summable_permanent_exposure'
    return dict(beta=float(beta),tail_literal_cap=literal,tail_uncapped_law=uncapped,terminal_magnitude='unevaluated')


def execute():
    output=HERE/'outputs'
    if output.exists():raise FileExistsError('prior SC-A3 outputs exist; preserve attempt')
    dirty=subprocess.check_output(['git','status','--porcelain','--','sc_a3','tests/test_sc_a3.py'],cwd=ROOT,text=True)
    if dirty.strip():raise ValueError('commit SC-A3 implementation before execution')
    cfg=config();output.mkdir()
    input_started=time.perf_counter();checks=verify_sources()
    prior=a2.read_csv(ROOT/'sc_a2/outputs/retained_paths.csv')
    prior_index={(float(r['theta']),r['arm'],int(r['t'])):r for r in prior}
    prior_decomp={(float(r['theta']),r['arm']):r for r in a2.read_csv(ROOT/'sc_a2/outputs/decomposition.csv')}
    input_seconds=time.perf_counter()-input_started
    started=time.perf_counter(); paths=[];endpoints=[];decompositions=[];steps=[];predictions=[];matches=[];cache={};native_errors=[];prior_errors=[]
    for theta in cfg['theta']:
        for architecture in cfg['architectures']:
            baseline,_=adapted_path(theta,architecture);hB=conditional_h(baseline);EB=baseline.E_path
            for arm,slow,only in arms(cfg):
                result,original=(baseline,a1.retained_path(a1.config(),theta)) if slow is None else adapted_path(theta,architecture,slow,only)
                check_partition(result)
                if architecture=='removable':check_null(result,original)
                intensity=result.intensity;base=intensity.base;stock=result.persistent_result;hI=conditional_h(result);EI=result.E_path
                cache[(theta,architecture,arm)]=(result,hI)
                closed,reopened=transitions(stock.I_path)
                delta=intensity.Lambda_total-baseline.intensity.Lambda_total
                direction,_=a2.direction(delta,baseline.intensity.Lambda_total,intensity.Lambda_total,dict(paired_zero_atol=cfg['paired_zero_atol'],paired_zero_rtol=cfg['paired_zero_rtol']))
                relative=float((base.logQ-base.logC-baseline.intensity.base.logQ+baseline.intensity.base.logC)[-1])
                s,duration=('',0) if slow is None else slow
                endpoints.append(dict(architecture=architecture,theta=theta,arm=arm,slowdown=s,duration=duration,T=cfg['horizon'],Lambda=intensity.Lambda_total,S=float(intensity.S_path[-1]),logS=-intensity.Lambda_total,RMST=intensity.rmst,delta_Lambda=delta,direction=direction,final_relative_buffer=relative,
                    initial_created=int(stock.Mtotal_path[0]),initial_R=int(stock.R_path[0]),initial_P=int(stock.P_path[0]),total_created_final=int(stock.Mtotal_path[-1]),total_new_created=int(stock.Mtotal_path[-1]),retired_final=int(stock.nret_retirable_path[-1]+result.actual_retirement_path[-1]),removed_total=int(np.sum(result.actual_retirement_path)),R_final=int(stock.R_path[-1]),P_final=int(stock.P_path[-1]),exposure_count=sum(EI),closed_steps=step_indices(stock.I_path==0),closure_indices=closed,reopening_indices=reopened,support_differences_from_baseline=step_indices(np.array(EI)!=np.array(EB)),first_saturation_step=base.hazard_reaches_one_t,cap_active_steps=int(np.count_nonzero(stock.Mtotal_path==cfg['total_stock_cap'])),**tail_classification(theta,architecture,base.hazard_reaches_one_t>0)))
                previous_total=0
                for i in range(cfg['horizon']):
                    total=int(stock.Mtotal_path[i]);removed=int(result.actual_retirement_path[i]);retired=int(stock.nret_retirable_path[i])
                    row=dict(architecture=architecture,theta=theta,arm=arm,t=i+1,logC=float(base.logC[i]),logQ=float(base.logQ[i]),C=float(base.C_path[i]),Q=float(base.Q_path[i]),total_created=total,new_created=total-previous_total,retirable_created=int(stock.Mret_path[i]),persistent_created=int(stock.Mpers_path[i]),R=int(stock.R_path[i]),P=int(stock.P_path[i]),V=int(stock.V_path[i]),retired_before=retired,removed_after=removed,retired_after=retired+removed,I=int(stock.I_path[i]),L=int(result.L_path[i]),E=EI[i],masked_h=float(base.h_path[i]),conditional_h=float(hI[i]),step_Lambda=float(intensity.step_Lambda_path[i]),native_Lambda=float(intensity.Lambda_path[i]),native_S=float(intensity.S_path[i]))
                    if architecture=='removable':
                        old=prior_index[(theta,arm,i+1)]
                        mapping={'M':'total_created','retired':'retired_before','available':'V','E':'E','masked_h':'masked_h','conditional_h':'conditional_h','native_Lambda':'native_Lambda','native_S':'native_S','logC':'logC','logQ':'logQ','C':'C','Q':'Q'}
                        for old_key,new_key in mapping.items():
                            if float(old[old_key])!=float(row[new_key]):raise AssertionError('SC-A2 bitwise path recovery '+old_key)
                    paths.append(row);previous_total=total
                if slow is not None:
                    totals,maps,alloc=a2.decompose(hB,EB,hI,EI,cfg['onset'],duration)
                    error=max(abs(totals['F_BB']-baseline.intensity.Lambda_total),abs(totals['F_II']-intensity.Lambda_total),abs(totals['delta_Lambda']-delta));native_errors.append(error)
                    assert error<=cfg['recovery_atol'] and totals['closure_error']<=cfg['recovery_atol']
                    row=dict(architecture=architecture,theta=theta,arm=arm,slowdown=s,duration=duration,window_start=cfg['onset'],window_end_exclusive=cfg['onset']+duration,native_baseline_Lambda=baseline.intensity.Lambda_total,native_intervention_Lambda=intensity.Lambda_total,relative_final_buffer=relative,**totals)
                    if architecture=='removable':
                        prior_errors.extend(abs(float(row[k])-float(prior_decomp[(theta,arm)][k])) for k in a2.DECOMP_SCHEMA if isinstance(row[k],(float,int)) and not isinstance(row[k],bool))
                    decompositions.append(row)
                    for i in range(cfg['horizon']):
                        t=i+1;region='before' if t<cfg['onset'] else ('during' if t<cfg['onset']+duration else 'after')
                        steps.append(dict(architecture=architecture,theta=theta,arm=arm,t=t,window_region=region,h_B=float(hB[i]),h_I=float(hI[i]),E_B=EB[i],E_I=EI[i],**{'lambda_'+k:float(v[i]) for k,v in maps.items()},**{k:float(v[i]) for k,v in alloc.items()}))
                    difference=hI-hB
                    predictions.append(dict(architecture=architecture,theta=theta,arm=arm,min_danger_difference=float(np.min(difference)),max_danger_difference=float(np.max(difference)),materially_lower_danger_steps=int(np.count_nonzero(difference < -1e-15)),materially_higher_danger_steps=int(np.count_nonzero(difference > 1e-15)),exposure_equal=EI==EB,delta_Lambda=delta,direction=direction))
        for arm,_,_ in arms(cfg):
            removable,hR=cache[(theta,'removable',arm)];persistent,hP=cache[(theta,'persistent',arm)]
            r=removable.persistent_result;p=persistent.persistent_result
            differences={key:float(np.max(np.abs(getattr(removable.intensity.base,key)-getattr(persistent.intensity.base,key)))) for key in ['logC','logQ']}
            matches.append(dict(theta=theta,arm=arm,max_logC_error=differences['logC'],max_logQ_error=differences['logQ'],max_conditional_h_error=float(np.max(np.abs(hR-hP))),max_created_error=int(np.max(np.abs(r.Mtotal_path-p.Mtotal_path))),changed_retired_steps=step_indices(r.nret_retirable_path!=p.nret_retirable_path),changed_R_steps=step_indices(r.R_path!=p.R_path),extra_exposure_steps=step_indices(np.array(persistent.E_path)>np.array(removable.E_path)),designation_step=cfg['designation_step'],designation_total=int(p.Mtotal_path[0]),removable_at_designation=int(p.Mret_path[0]),persistent_at_designation=int(p.Mpers_path[0])))
    contrasts=[]
    for theta in cfg['theta']:
        for arm,slow,_ in arms(cfg):
            if slow is None:continue
            low=next(r for r in decompositions if r['theta']==theta and r['architecture']=='removable' and r['arm']==arm)
            high=next(r for r in decompositions if r['theta']==theta and r['architecture']=='persistent' and r['arm']==arm)
            row=dict(theta=theta,arm=arm,delta_removable=low['delta_Lambda'],delta_persistent=high['delta_Lambda'],delta_change=high['delta_Lambda']-low['delta_Lambda'])
            for key in ALLOCATION_KEYS:row.update({key+'_removable':low[key],key+'_persistent':high[key],key+'_change':high[key]-low[key]})
            row['closure_error']=max(abs(row[a+'_change']+row[b+'_change']-row['delta_change']) for a,b in [('danger_first','exposure_second'),('danger_second','exposure_first'),('symmetric_danger','symmetric_exposure')])
            assert row['closure_error']<=cfg['recovery_atol'];contrasts.append(row)
    assert len(cache)==84 and len(paths)==33600 and len(decompositions)==72 and len(steps)==28800 and len(contrasts)==36
    assert max(prior_errors)<=cfg['recovery_atol']
    numerical_seconds=time.perf_counter()-started;serialize=time.perf_counter()
    for name,rows,schema in [('paths',paths,PATH_SCHEMA),('endpoints',endpoints,ENDPOINT_SCHEMA),('decomposition',decompositions,DECOMP_SCHEMA),('decomposition_steps',steps,STEP_SCHEMA),('contrasts',contrasts,CONTRAST_SCHEMA),('stock_matches',matches,MATCH_SCHEMA),('predictions',predictions,PREDICTION_SCHEMA)]:a2.write_csv(output/(name+'.csv'),rows,schema)
    serialization_seconds=time.perf_counter()-serialize;elapsed=time.perf_counter()-BOOT_TIME
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024**2 if sys.platform=='darwin' else 1024)
    record=dict(status='PASS' if elapsed<=120 and rss<=1024 else 'STOP_RESOURCE_SCOPE',source_checks=checks,config_SHA256=CONFIG_HASH,implementation_lock=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),paths=len(cache),path_rows=len(paths),endpoint_rows=len(endpoints),decompositions=len(decompositions),decomposition_step_rows=len(steps),contrasts=len(contrasts),stock_matches=len(matches),predictions=len(predictions),SC_A2_bitwise_recovered_path_rows=len(prior),max_native_F_error=max(native_errors),max_prior_decomposition_error=max(prior_errors),max_decomposition_closure_error=max(r['closure_error'] for r in decompositions),max_contrast_closure_error=max(r['closure_error'] for r in contrasts),imports_seconds=IMPORT_SECONDS,input_census_seconds=input_seconds,numerical_seconds=numerical_seconds,serialization_seconds=serialization_seconds,total_imports_through_reporting_seconds=elapsed,peak_RSS_MiB=rss,extended_horizon_steps=0,scientific_randomness=False)
    (output/'execution.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))


if __name__=='__main__':execute()
