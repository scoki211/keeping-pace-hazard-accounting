"""Recorded implementation correction, preserving original production and grids."""
import csv
import io
import json
import math
import time
import zipfile
from .core import *
from . import c1_corrected, checks, finalize, report, validate


def run():
    require(not (HERE/'correction.json').exists(),'completed corrected output exists')
    require(sha(HERE/'c1_corrected.py')==json.loads((HERE/'correction_lock.json').read_text())['c1_corrected_sha256'],'correction compiler lock')
    require(sha(HERE/'correct.py')==json.loads((HERE/'correction_lock.json').read_text())['correct_sha256'],'correction runner lock')
    validate.preservation()
    archive=HERE/'PRE_CORRECTION_RECORD.zip'
    if not archive.exists():
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            for p in sorted(HERE.iterdir()):
                if p.is_file() and p!=archive:z.write(p,arcname=str(p.relative_to(ROOT)))
    unaffected={p.name:sha(p) for p in HERE.iterdir() if p.is_file() and p.name.startswith(('b1_','b2_','b3_','b4_','c2_')) and p.suffix=='.csv'}
    started=time.perf_counter();checks.run();print('Reproduction gate PASS before corrected C1',flush=True)
    for psi,theta in [(.35,0),(.7,.5)]:
        for variant in ['V0','V1','V2']:
            pe,eta=c1_corrected.exposure_parameters(variant,psi)
            p=path(.7,theta,pe,'independent',eta=eta)
            require(p['equality'] and p['phase']=='divergent','exact equality '+variant)
    # Counts and hazards of mathematical baseline must agree throughout delay horizon.
    for psi in [.35,.7]:
        baseline=path(.7,.5,psi,'independent',T=5000)
        for variant in ['V1','V2']:
            pe,eta=c1_corrected.exposure_parameters(variant,psi)
            p=path(.7,.5,pe,'independent',eta=eta,T=5000)
            require(p['E']==baseline['E'],'5000-step exact baseline counts '+variant)
            require(np.array_equal(p['lam'],baseline['lam']),'5000-step exact baseline hazards '+variant)
    result=c1_corrected.run();print('Corrected C1 complete',flush=True)
    # Stable probability reporting; all non-reporting values are preserved by helper.
    stable=finalize.stable_tables()
    summary=finalize.correct_report();report.plot()
    validated=validate.run()
    for name,digest in unaffected.items():
        if name.startswith('b1_'):
            # Stable reporting can differ in last bits but numerical scientific fields must not.
            continue
        require(sha(HERE/name)==digest,'unaffected extraction/stock table changed '+name)
    for filename in ['b1_comparisons.csv','b1_endpoints.csv','b1_regime_alpha0.7.csv','b1_regime_alpha1.5.csv','c2_binary_sensitivity.csv','c2_graded.csv','c2_delay.csv']:
        with zipfile.ZipFile(HERE/'PRE_CORRECTION_RECORD.zip') as z:
            old=list(csv.DictReader(io.StringIO(z.read('sc_a6/'+filename).decode())))
        new=read('sc_a6/'+filename)
        require(len(old)==len(new),'corrected unaffected row count')
        for a,b in zip(old,new):
            for k in a:
                if k not in ['delta_probability_lower','delta_probability_upper','relative_probability_change_lower','relative_probability_change_upper']:
                    require(a[k]==b[k],'unaffected scientific field changed '+filename+' '+k)
    rows=read('sc_a6/c1_profiles.csv');delays=read('sc_a6/c1_delay.csv')
    memo=(HERE/'RESULTS_SC-A6.md').read_text()
    memo=memo.replace('No parameter, trajectory, horizon or cumulative-hazard bound was changed during reporting finalization.','No parameter, trajectory, horizon or cumulative-hazard bound was changed during the first reporting finalization. The subsequent prescribed-rate compiler correction is recorded below.')
    # The original finalizer's initial delay-count sentence is replaced with corrected facts.
    old='There are24 C2 threshold records censored specifically by the stock-guard horizon;24 C1 records and192 other C2 records are censored by their specified horizon. Of observed C1 delays,216 are positive; C2 has276 positive and36 zero delays. No observed delay is negative.'
    observed=[r for r in delays if r['status']=='observed']
    censored=len(delays)-len(observed)
    positive=sum(int(r['delay_steps'])>0 for r in observed)
    memo=memo.replace(old,f'There are24 C2 threshold records censored specifically by the stock-guard horizon;{censored} C1 records and192 other C2 records are censored by their specified horizon. Of observed C1 delays,{positive} are positive; C2 has276 positive and36 zero delays. No observed delay is negative.')
    memo+='\n## Prespecified-rate compiler correction\n\n'
    memo+='The initial V1/V2 rate construction introduced a sub-ulp mismatch at mathematical equality. `c1_corrected.py` compiles the specified decimal rates exactly before binary64 evaluation. All C1 cells were recomputed under the same grid, with no parameter tuning or exploratory cases. '
    memo+='The first numerical and first reporting packages remain preserved in `PRODUCTION_RECORD.zip` and `PRE_CORRECTION_RECORD.zip`. See `NUMERICAL_CORRECTION.md`, `correction_lock.json` and `correction.json`. '
    memo+=f'Corrected C1 has{len(rows)} endpoint records and{len(delays)} delay threshold records ({censored} censored). '
    memo+='V0/V1/V2 baseline exposure counts and hazards agree exactly through5,000 steps; the independent equality cases at psi_tot=.35/theta0 and psi_tot=.7/theta.5 are classified as divergent under all three variants. All retained reproduction and final saved-table checks pass.\n'
    (HERE/'RESULTS_SC-A6.md').write_text(memo)
    execution=json.loads((HERE/'execution.json').read_text())
    execution['C1']=result;execution['validation']=validated
    execution['report']=dict(unresolved=sum(r['sign']=='unresolved' for r in rows)+sum(r['sign']=='unresolved' for r in read('sc_a6/b1_comparisons.csv')),
        endpoint_label_changes=len(read('sc_a6/endpoint_sign_changes.csv')),strict_reversals=sum(r['strict_reversal']=='True' for r in read('sc_a6/endpoint_sign_changes.csv')),prediction_rows=12)
    execution['numerical_correction']='correction.json; original production preserved'
    (HERE/'execution.json').write_text(json.dumps(execution,indent=2)+'\n')
    record=dict(status='PASS',prespecified_parameters_changed=False,exploratory_runs_added=0,corrected_family='C1',
        reason='Compile prescribed V1/V2 decimal rates before exact phase classification',
        corrected_C1=result,baseline_equality_steps=5000,independent_equality_cases_checked=6,
        reproduction_gate='PASS',unaffected_B_C2_scientific_fields='PASS',validation=validated,
        corrected_seconds=time.perf_counter()-started,preservation=validate.preservation(),
        implementation={str(p.relative_to(ROOT)):sha(p) for p in [HERE/'c1_corrected.py',HERE/'correct.py',HERE/'NUMERICAL_CORRECTION.md']})
    (HERE/'correction.json').write_text(json.dumps(record,indent=2)+'\n')
    manifest={str(p.relative_to(ROOT)):sha(p) for p in sorted(HERE.iterdir()) if p.is_file() and p.name!='ARTIFACT_SHA256.json'}
    (HERE/'ARTIFACT_SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',C1=result,report=execution['report']),indent=2))


if __name__=='__main__':run()
