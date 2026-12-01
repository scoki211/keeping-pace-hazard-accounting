"""Documented, unexecuted numerical replay routes using unchanged source functions.

This launcher does not recreate historical Git/source-preservation wrappers. It checks the
copied-file manifest, isolates outputs, and invokes the existing numerical functions.
"""
import argparse
import csv
import importlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from replication.prepare_outputs import fresh_workspace


def read(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))


def write(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)


def sc_a1(workspace,output):
    import numpy as np
    from sc_a1 import pilot as p
    cfg=p.config();source=read(workspace/'sc_a1/outputs/cases.csv');cache={};result=[]
    for r in source:
        key=tuple(r[k] for k in ['g','theta','exposure_elasticity','dependence','q_aut'])
        if key not in cache:
            cache[key]=p.new_path(cfg,float(r['g']),float(r['theta']),float(r['exposure_elasticity']),r['dependence'],float(r['q_aut']))
        path=cache[key];T=int(r['T']);total=float(path['cumulative'][T-1]);row=dict(r)
        rates=p.rates(cfg['alpha'],float(r['q_aut']),float(r['theta']),float(r['g']),cfg['eta_aut'],float(r['exposure_elasticity']),cfg['declining_xi'])
        row.update(rates,analytic_phase=p.analytic_phase(rates,r['dependence']),Lambda_T=total,S_T=float(path['survival'][T-1]),
                   RMST_steps=1+float(np.sum(path['survival'][:T-1])),common_Lambda=float(np.sum(path['common'][:T])),idiosyncratic_Lambda=float(np.sum(path['idio'][:T])),
                   **p.terminal_bounds(cfg['h0'],cfg['E0'],rates,r['dependence'],cfg['declining_xi'],T,total))
        result.append(row)
    write(output/'cases.csv',result)


def sc_a2(workspace,output):
    from sc_a2 import pilot as p
    cfg=p.config();source=read(workspace/'sc_a2/outputs/endpoints.csv');cache={};result=[]
    for r in source:
        key=tuple(r[k] for k in ['g','theta','psi','dependence','q_aut'])
        if key not in cache:
            cache[key]=p.normalized_path(cfg,float(r['g']),float(r['theta']),float(r['psi']),r['dependence'],float(r['q_aut']))
        path=cache[key];T=int(r['T'])
        if r['endpoint']=='destination':
            stop,_,_=p.stopping_index(path['logC'],cfg['destination_logC'],cfg['destination_atol'])
            if stop!=T:raise AssertionError('Retained destination index differs')
        row=dict(r);row.update(p.rate_spec(cfg,float(r['g']),float(r['theta']),float(r['psi']),r['dependence'],float(r['q_aut'])),**p.outcome(path,T))
        result.append(row)
    write(output/'endpoints.csv',result)
    bounds=[]
    for r in read(workspace/'sc_a2/outputs/terminal_bounds.csv'):
        endpoint=next(x for x in source if x['case_id']==r['case_id'])
        key=tuple(endpoint[k] for k in ['g','theta','psi','dependence','q_aut']);path=cache[key];T=int(r['prefix_T']);actual=p.outcome(path,T)
        row=dict(r);row.update(finite_Lambda=actual['Lambda'],finite_S=actual['S'],**p.bounds(cfg,float(r['g']),float(r['theta']),float(r['psi']),r['dependence'],T,actual['Lambda'],float(endpoint['q_aut'])))
        bounds.append(row)
    write(output/'terminal_bounds.csv',bounds)


def sc_a3(workspace,output):
    from sc_a3 import pilot as p
    cfg=p.config();end=[];decomposition=[]
    # Each original source path and both ordered allocations are evaluated by unchanged helpers.
    for theta in cfg['theta']:
        for architecture in cfg['architectures']:
            baseline,_=p.adapted_path(theta,architecture);hB=p.conditional_h(baseline);EB=baseline.E_path
            for arm,slow,only in p.arms(cfg):
                result,original=p.adapted_path(theta,architecture,slow,only)
                p.check_partition(result)
                if architecture=='removable':p.check_null(result,original)
                intensity=result.intensity
                end.append(dict(architecture=architecture,theta=theta,arm=arm,T=cfg['horizon'],Lambda=intensity.Lambda_total,S=float(intensity.S_path[-1]),RMST=intensity.rmst,
                                delta_Lambda=intensity.Lambda_total-baseline.intensity.Lambda_total))
                if slow is not None:
                    totals,_,_=p.a2.decompose(hB,EB,p.conditional_h(result),result.E_path,cfg['onset'],slow[1])
                    decomposition.append(dict(architecture=architecture,theta=theta,arm=arm,**totals))
    write(output/'endpoint_measures.csv',end);write(output/'decomposition_measures.csv',decomposition)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--family',required=True,choices=['F2','G2','H2','I2','J2','D2-profiles','SC-A1','SC-A2','SC-A3','SC-A4'])
    p.add_argument('--output',required=True,type=Path);args=p.parse_args()
    subprocess.run([sys.executable,'-B',str(ROOT/'replication/verify_retained.py'),'--hashes-only'],check=True)
    output,workspace=fresh_workspace(args.output)
    # Imports below resolve to the isolated unchanged copies; no monkeypatch or source edit occurs.
    sys.path.insert(0,str(workspace));products=output/'recomputed';products.mkdir()
    original={'F2':('run_m3f2.py','nonbinary_exposure_m3f2'),'G2':('run_m3g2b.py','survival_mass_m3g2b'),
              'H2':('run_m3h2b.py','common_mode_dependence_m3h2b'),'I2':('run_m3i2.py','persistent_danger_m3i2'),
              'J2':('run_m3j2.py','scalable_remediation_m3j2')}
    if args.family in original:
        script,directory=original[args.family]
        # Remove only the fresh disposable copy, satisfying the original no-overwrite guard.
        shutil.rmtree(workspace/directory)
        subprocess.run([sys.executable,'-B',script],cwd=workspace,check=True)
        shutil.copytree(workspace/directory,products/directory)
    elif args.family=='D2-profiles':
        subprocess.run([sys.executable,'-B','manuscript_figure_data/build_figure3_data.py',
                        '--terminal-output',str(products/'terminal.csv'),'--matched-output',str(products/'matched.csv')],cwd=workspace,check=True)
    elif args.family=='SC-A1':sc_a1(workspace,products)
    elif args.family=='SC-A2':sc_a2(workspace,products)
    elif args.family=='SC-A3':sc_a3(workspace,products)
    else:
        from sc_a4 import logistic,reach
        logistic.execute(products);reach.execute(products)
    (output/'ROUTE.json').write_text(json.dumps(dict(family=args.family,
        route='original_runner' if args.family in original else 'unchanged_numerical_helper_replay',
        historical_production_receipt_recreated=False,
        scope='Fixed retained finite horizons/configurations only; not a reconstruction of missing historical arrays or terminal stock/reach magnitudes.'),indent=2)+'\n')
    print(products)

if __name__=='__main__':main()
