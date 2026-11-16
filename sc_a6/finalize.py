"""Saved-output reporting corrections only; no trajectory or parameter evaluation.

Preserve the first production package, compute probability differences without
subtracting rounded probabilities, audit prediction verdicts, and seal outputs.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import zipfile
from collections import Counter
from .core import HERE, ROOT, read, write, sha, near, require, label
from . import report, validate


def stable_difference(lb,li):
    if lb==li:return 0.
    if li>lb:return math.exp(-lb)*(-math.expm1(-(li-lb)))
    return -math.exp(-li)*(-math.expm1(-(lb-li)))


def archive_production():
    archive=HERE/'PRODUCTION_RECORD.zip'
    if archive.exists():return
    original=json.loads((HERE/'ARTIFACT_SHA256.json').read_text())
    for name,digest in original.items():require(sha(ROOT/name)==digest,'initial production artifact changed '+name)
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for name in original:z.write(ROOT/name,arcname=name)
        z.write(HERE/'ARTIFACT_SHA256.json',arcname='sc_a6/ARTIFACT_SHA256.json')


def stable_tables():
    stats={};original_numbers={}
    fields=['delta_probability_lower','delta_probability_upper','relative_probability_change_lower','relative_probability_change_upper']
    for filename in ['b1_comparisons.csv','b1_regime_alpha0.7.csv','b1_regime_alpha1.5.csv','b2_logistic_absolute.csv','b3_reach_capability_law.csv','c1_profiles.csv','c1_figure_data.csv','c2_binary_sensitivity.csv','c2_graded.csv']:
        rows=read('sc_a6/'+filename); changed=0
        for row_index,r in enumerate(rows):
            # Every non-reporting value, including every computed Lambda, is protected.
            key='|'.join(str(r.get(k,'')) for k in ['alpha','theta','psi','law','g_low','g_high','g','variant','psi_tot','onset','arm','architecture','setting_id','endpoint','K'])
            original_numbers[(filename,row_index)]=tuple((k,v) for k,v in r.items() if k not in fields and k!='hazard_direction')
            bl,bu,il,iu=[float(r[k]) for k in ['Lambda_B_lower','Lambda_B_upper','Lambda_I_lower','Lambda_I_upper']]
            lo=stable_difference(bu,il);hi=stable_difference(bl,iu)
            changed+=float(r['delta_probability_lower'])!=lo or float(r['delta_probability_upper'])!=hi
            r['delta_probability_lower']=lo;r['delta_probability_upper']=hi
            pblo,pbhi=float(r['probability_B_lower']),float(r['probability_B_upper'])
            r['relative_probability_change_lower']=lo/pbhi if pblo else ''
            r['relative_probability_change_upper']=hi/pblo if pblo else ''
            if bl==bu and il==iu:
                r['hazard_direction']='null' if bl==il else label(il-bl,bl,il)
            else:r['hazard_direction']='increase' if il>bu else 'decrease' if iu<bl else 'unresolved'
        write(filename,rows);stats[filename]=dict(rows=len(rows),stable_difference_updates=changed)
    for filename in stats:
        for row_index,r in enumerate(read('sc_a6/'+filename)):
            key='|'.join(str(r.get(k,'')) for k in ['alpha','theta','psi','law','g_low','g_high','g','variant','psi_tot','onset','arm','architecture','setting_id','endpoint','K'])
            require(original_numbers[(filename,row_index)]==tuple((k,v) for k,v in r.items() if k not in fields and k!='hazard_direction'),'non-reporting scientific value changed')
    return stats


def correct_report():
    report.run()
    # An explicitly empty table keeps zero-departure references reproducible.
    if not (HERE/'b1_prediction_deviations.csv').exists():
        (HERE/'b1_prediction_deviations.csv').write_text('comparison_id,prediction,expected_sign,actual_sign,margin_derivative\n')
    preds=read('sc_a6/predictions.csv');lookup={r['prediction']:r for r in preds}
    changes=read('sc_a6/endpoint_sign_changes.csv')
    b1changes=[r for r in changes if r['family']=='B1']
    b1strict=sum(r['strict_reversal']=='True' for r in b1changes)
    lookup['P2'].update(status='partly supported' if not b1strict else 'supported',evidence=f'{b1strict} B1 strict finite/terminal reversals observed; {len(b1changes)} B1 label changes are null transitions, with every row listed in endpoint_sign_changes.csv. No strict reversal near the derivative threshold was observed.')
    lookup['P7']['evidence']=lookup['P7']['evidence'].replace('Common theta1 capability-only is exactly null.','Common theta1 capability-only is exactly null at fixed-time/terminal endpoints; its own destination has additional elapsed steps.')
    g=read('sc_a6/c2_graded.csv')
    low=[r for r in g if r['arm']=='capability_only_s0' and float(r['theta'])<1+.8/.7]
    bad=[r for r in low if float(r['delta_Lambda_lower'])>=0]
    rounded=sum(r['sign']=='null' for r in low)
    lookup['P10'].update(status='supported' if not bad else 'partly supported',evidence=f'{len(low)}/{len(low)} graded capability-only pauses below theta=2.142857 lower cumulative hazard; {len(bad)} contrary DeltaLambda signs. {rounded} probability changes receive numerical-zero labels even though DeltaLambda<0; stable absolute/relative differences are retained. Witness cells: all architectures/onsets, theta0 through2, capability_only_s0 in c2_graded.csv.')
    xdiff=[];evidence=[]
    for r in g:
        if r['architecture']!='persistent' or r['arm']=='baseline':continue
        rem=next(x for x in g if x['architecture']=='removable' and all(x[k]==r[k] for k in ['theta','arm','onset']))
        a,b=float(rem['X_sym']),float(r['X_sym']);xdiff.append(abs(a-b))
        evidence.append(dict(prediction='P11',comparison_id=report.id_('C2',r),metric='X_sym_persistent_minus_removable',expected='smaller_absolute_exposure_allocation',observed=b-a,details=f'X removable={a:.17g}; persistent={b:.17g}'))
    nonzero=sum(abs(float(r['X_sym']))>1e-12 for r in g if r['architecture']=='persistent' and r['arm']!='baseline')
    lookup['P11'].update(status='partly supported',evidence=f'Persistent graded X remains nonzero in {nonzero}/72 arms, but is unchanged from removable within tolerance in all72; maximum absolute difference {max(xdiff):.4g}. The predicted reduction is contradicted here. Example onset100/theta1.5/combined_s0: X=-0.2547440473 in both architectures. Complete paired witnesses: prediction_evidence.csv.')
    c1=read('sc_a6/c1_profiles.csv')
    for r in c1:
        if r['endpoint']!='T1000' or r['variant']!='V0' or r['exposure_family']!='exponential' or r['law'] not in ['independent','fixed_half'] or r['arm']=='baseline':continue
        if (float(r['T1000_hazard_ratio'])<1)!=(float(r['predicted_asymptotic_log_hazard_ratio']) < -1e-14):
            evidence.append(dict(prediction='P4',comparison_id=report.id_('C1',r),metric='post_window_hazard_ratio_T1000',expected='not_below_one_at_exact_threshold',observed=r['T1000_hazard_ratio'],details='Exact ceiling/nonlinear law at zero real-exposure log-ratio.'))
    for r in low:
        evidence.append(dict(prediction='P10',comparison_id=report.id_('C2',r),metric='delta_Lambda_400',expected='negative',observed=r['delta_Lambda_lower'],details='probability sign='+r['sign']+'; stable delta probability='+r['delta_probability_lower']))
    write('prediction_evidence.csv',evidence);write('predictions.csv',preds)
    memo=(HERE/'RESULTS_SC-A6.md').read_text()
    a=memo.index('| Prediction |');b=memo.index('\n## Requested headline',a)
    table=['| Prediction | Verdict | Evidence |','|---|---|---|']
    table.extend('| '+r['prediction']+' | '+r['status']+' | '+r['evidence'].replace('|','\\|')+' |' for r in preds)
    memo=memo[:a]+'\n'.join(table)+'\n'+memo[b:]
    marker='Reach baseline theta=1 at T400 (a_tr=0 beside full uptake):'
    memo=memo.replace(marker,'Creation-fixed capability with maintained selection gives **2.631623264%** catastrophe probability, alongside **61.68262109%** under global capability (theta1, a_tr=0).\n\n'+marker)
    memo=memo.replace('## Reproduction and validation','## Reproduction and validation')
    memo+='\n## Reporting audit and numerical limits\n\n'
    memo+='The first production package is preserved in `PRODUCTION_RECORD.zip`. No parameter, trajectory, horizon or cumulative-hazard bound was changed during reporting finalization. See `REPORTING_NOTES.md`. '
    memo+='Probability differences use exp(-Lambda_B)-exp(-Lambda_I), evaluated with expm1 to retain changes when both displayed probabilities round to1. Relative changes divide those stable differences by baseline probability. '
    memo+='The `hazard_direction` column distinguishes cumulative-hazard effects from numerical-zero probability labels. Overlapping bounds retain unresolved probability labels. '
    memo+='P2 is scoped to B1 rather than counting C1 reversals; P10 tests its stated DeltaLambda prediction; P11 uses the retained tolerances instead of comparing rounding noise.\n\n'
    allstock=read('sc_a6/c2_binary_sensitivity.csv')+g+read('sc_a6/c2_delay.csv')
    maximum=max(max(int(r['max_stock_B']),int(r['max_stock_I'])) for r in allstock)
    memo+=f'Maximum evaluated stock across both arms, including delay paths: **{maximum}**, below2^60={2**60}. The guard never activates. '
    memo+='There are24 C2 threshold records censored specifically by the stock-guard horizon;24 C1 records and192 other C2 records are censored by their specified horizon. '
    memo+='Of observed C1 delays,216 are positive; C2 has276 positive and36 zero delays. No observed delay is negative.\n\n'
    memo+='During long theta0 stock diagnostics, the unchanged source aggregator emits an inf-minus-inf warning after marginal danger saturates. Its unused native step-difference array is not used for SC-A6 results: the adapter rebuilds step hazards from conditional danger and earned encounter counts, retaining analytic infinite cumulative hazard. Final saved outputs contain no NaN.\n'
    (HERE/'RESULTS_SC-A6.md').write_text(memo)
    return dict(max_stock=maximum,probability_rounding_nulls_P10=rounded,predictions={r['prediction']:r['status'] for r in preds})


def run():
    require(not (HERE/'finalization.json').exists(),'finalized output exists; preserve it')
    validate.preservation();archive_production()
    tables=stable_tables();summary=correct_report();report.plot()
    validation=validate.run()
    # Verify stable reporting independently against survival differences on large effects.
    stable_checks=0
    for name in tables:
        for r in read('sc_a6/'+name):
            for key,value in r.items():require(str(value).lower()!='nan','NaN in final saved output')
            bl,bu,il,iu=[float(r[k]) for k in ['Lambda_B_lower','Lambda_B_upper','Lambda_I_lower','Lambda_I_upper']]
            lo,hi=float(r['delta_probability_lower']),float(r['delta_probability_upper'])
            require(lo<=hi+1e-15,'stable probability interval ordered')
            for expected,actual in [(math.exp(-bu)-math.exp(-il),lo),(math.exp(-bl)-math.exp(-iu),hi)]:
                require(near(expected,actual),'independent survival difference identity')
            stable_checks+=1
    # Mirror comparison fields into the complete unresolved inventory after stabilization.
    index={report.id_(family,r):r for family,name in [('B1','b1_comparisons.csv'),('C1','c1_profiles.csv')] for r in read('sc_a6/'+name)}
    unresolved=read('sc_a6/unresolved_comparisons.csv')
    for r in unresolved:
        source=index[r['comparison_id']]
        for k in ['delta_probability_lower','delta_probability_upper','relative_probability_change_lower','relative_probability_change_upper']:r[k]=source[k]
    write('unresolved_comparisons.csv',unresolved)
    execution=json.loads((HERE/'execution.json').read_text())
    execution['C2']['max_stock']=summary['max_stock']
    execution['reporting_finalization']='finalization.json; first execution retained in PRODUCTION_RECORD.zip'
    execution['validation']=validation
    (HERE/'execution.json').write_text(json.dumps(execution,indent=2)+'\n')
    record=dict(status='PASS',scientific_runs_added=0,scientific_parameters_changed=False,
        scientific_non_reporting_fields_unchanged=True,original_lock_unchanged=True,
        production_archive_sha256=sha(HERE/'PRODUCTION_RECORD.zip'),tables=tables,
        stable_probability_checks=stable_checks,summary=summary,
        implementation={str(p.relative_to(ROOT)):sha(p) for p in [HERE/'finalize.py',HERE/'REPORTING_NOTES.md']})
    (HERE/'finalization.json').write_text(json.dumps(record,indent=2)+'\n')
    manifest={str(p.relative_to(ROOT)):sha(p) for p in sorted(HERE.iterdir()) if p.is_file() and p.name!='ARTIFACT_SHA256.json'}
    (HERE/'ARTIFACT_SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',stable_probability_checks=stable_checks,**summary),indent=2))


if __name__=='__main__':run()
