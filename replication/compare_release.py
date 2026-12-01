"""Compare standalone native outputs by exact bytes,explicit keys and parsed values.
No scientific evaluators are imported. Source-family tolerances are retained;
exact agreement is required here,which is stricter than those tolerances.
"""
import argparse,csv,hashlib,json,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))
def compare(runs,output):
    output.mkdir(parents=True,exist_ok=False)
    plans={r['reference_path']:r for r in read(ROOT/'provenance/REFERENCE_TARGETS.csv')};checks=[];failures=[]
    def exact(new,ref,task):
        ok=new.is_file() and new.read_bytes()==ref.read_bytes();row=dict(task=task,reference=str(ref.relative_to(ROOT)),regenerated=str(new.relative_to(runs)),outcome='passed' if ok else 'failed',comparison='exact complete bytes and CSV records',tolerance=0,reference_sha256=sha(ref),regenerated_sha256=sha(new) if new.is_file() else None,maximum_discrepancy=0 if ok else None)
        if ref.suffix=='.csv' and new.is_file():
            a,b=read(ref),read(new);row.update(reference_rows=len(a),regenerated_rows=len(b))
            plan=plans.get(str(ref.relative_to(ROOT)));keys=json.loads(plan['case_key']) if plan else []
            if keys:
                ai=[tuple(r[k] for k in keys) for r in a];bi=[tuple(r[k] for k in keys) for r in b]
                missing=set(ai)-set(bi);extra=set(bi)-set(ai);duplicates=len(bi)-len(set(bi));assert len(ai)==len(set(ai)),(ref,keys)
                row.update(case_keys=keys,missing_cases=len(missing),additional_cases=len(extra),duplicate_cases=duplicates)
                if missing or extra or duplicates:ok=False;row['outcome']='failed'
        checks.append(row)
        if not ok:failures.append(row)
    for task,folder in [('F2','nonbinary_exposure_m3f2'),('G2','survival_mass_m3g2b'),('H2','common_mode_dependence_m3h2b'),('I2','persistent_danger_m3i2'),('J2','scalable_remediation_m3j2')]:
        for ref in sorted((ROOT/folder).iterdir()):
            if ref.is_file():exact(runs/task/'recomputed'/folder/ref.name,ref,task)
    for task,folder in [('SC-A1','sc_a1'),('SC-A2','sc_a2'),('SC-A3','sc_a3'),('SC-A4','sc_a4'),('SC-A5','sc_a5')]:
        for ref in sorted((ROOT/folder/'outputs').glob('*.csv')):exact(runs/task/'recomputed'/ref.name,ref,task)
        record=json.loads((runs/task/'recomputed/execution.json').read_text());assert record.get('status','PASS')=='PASS' and not record.get('component_errors'),task
        checks.append(dict(task=task,comparison='unchanged native scientific/resource/component gates',outcome='passed',new_local_commit=record.get('implementation_lock',record.get('review_script_lock')),historical_commit_claimed=False))
    for name,ref in [('matched.csv','figure3_matched_profiles.csv'),('terminal.csv','figure3_terminal_survival.csv')]:exact(runs/'D2-profiles/recomputed'/name,ROOT/'manuscript_figure_data'/ref,'D2-profiles')
    exact(runs/'section34/section34_persistence_remediation.csv',ROOT/'manuscript_figure_data/section34_persistence_remediation.csv','section34')
    for name,fig in [('figure3_v2_exposure_strip.csv','figure3'),('figure5_v2_relative_changes.csv','figure5'),('figure5_v2_phase_values.csv','figure5'),('figure6_restraint_channels.csv','figure6')]:
        new=runs/fig/name
        if not new.is_file():new=runs/fig/'workspace/manuscript_figure_data'/name
        exact(new,ROOT/'manuscript_figure_data'/name,fig)
    for task,ref in [('figure1','manuscript_figure_data/figure1_causal_architecture_v4.svg'),('figure5','manuscript_figure_data/final_artwork/figure5_capability_safety_exposure_final.svg')]:exact(runs/task/('Figure_1_author_original.svg' if task=='figure1' else 'Figure_5.svg'),ROOT/ref,task)
    # Observer checks all native long-form F2/H2 figure fields and explicit scenario/step keys.
    observed=read(runs/'figure-paths/trajectory_comparisons.csv');assert observed and all(r['mismatch_count']=='0' and float(r['max_abs_discrepancy'])==0 for r in observed)
    assert json.loads((runs/'figure-paths/trajectory_differences.json').read_text())==[]
    checks.append(dict(task='figure-paths',outcome='passed',fields_by_scenario=len(observed),comparison='exact parsed numbers and Boolean values;explicit scenario_id/step membership',maximum_discrepancy=0,tolerance=0))
    # Current TeX environments;independent numeric/analytic evidence is recorded separately.
    for document in ['main','supplement']:
        text=(ROOT/f'sc_a5/Manuscript_draft/{document}.tex').read_text();envs=list(re.finditer(r'\\begin\{(table|longtable)\}.*?\\end\{\1\}',text,re.S))
        exported=sorted((runs/'tables').glob(document+'_table_*.tex'))
        # Use index metadata rather than lexical order of table names.
        for i,m in enumerate(envs,1):
            p=runs/'tables'/f'{document}_table_{i}.tex';assert p.read_text().strip()==m.group(0).strip(),p
        checks.append(dict(task='tables',document=document,numbered_environments=len(envs),outcome='passed',comparison='exact current TeX environments;not alone numeric validation'))
    audit=json.loads((ROOT/'provenance/TABLE_INDEPENDENT_CHECKS.json').read_text());assert len(audit)==103 and all(r['outcome']=='passed' for r in audit)
    checks.append(dict(task='tables',independent_checks=103,outcome='passed',comparison='M5 independent numeric/specification checks reused:all underlying reference data/source bytes preserved and regenerated native numerical CSVs exact;analytic proof review retained',new_experiments=False))
    result=dict(outcome='failed' if failures else 'passed',comparisons=checks,failures=failures,scientific_csv_files=sum('reference_rows'in c for c in checks),scientific_csv_rows=sum(c.get('regenerated_rows',0) for c in checks),all_native_commands_required=True,scope_limits='Full intermediate logistic/reach arrays absent;exact cutoff sums absent;analytic-only extensions not new experiments;manual final artwork copied rather than algorithmically regenerated')
    (output/'comparison_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['comparisons','failures']},indent=2))
    if failures:raise AssertionError('Standalone comparison failures: '+str(len(failures)))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--runs',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();compare(a.runs.resolve(),a.output.resolve())
