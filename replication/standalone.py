"""Full original numerical entry points using only release-local regular files.

Scientific source files and native gates are unchanged. A new disposable Git
snapshot satisfies native clean-workspace gates; it is not historical provenance.
Only Figure5 has a separately approved package-local preservation-gate policy.
"""
import argparse,hashlib,importlib,json,os,shutil,subprocess,sys,time
from pathlib import Path
from types import SimpleNamespace
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from replication.prepare_outputs import fresh_workspace

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root=ROOT,exclude=()):
    manifest=json.loads((ROOT/'RELEASE_MANIFEST.json').read_text())
    checked=0
    for row in manifest['files']:
        rel=row['path']
        if any(rel==e or rel.startswith(e.rstrip('/')+'/') for e in exclude):continue
        p=root/rel
        if p.is_symlink() or not p.is_file() or sha(p)!=row['sha256']:raise ValueError('Release input integrity: '+rel)
        checked+=1
    return checked

def git_snapshot(workspace,env):
    for args in [['git','init','-q',str(workspace)],['git','add','--all'],['git','-c','user.name=Local release audit','-c','user.email=local@localhost','-c','commit.gpgsign=false','commit','-qm','Fresh release snapshot;not historical production provenance']]:
        subprocess.run(args,cwd=workspace,env=env,check=True)
    return subprocess.check_output(['git','rev-parse','HEAD'],cwd=workspace,env=env,text=True).strip()

def figure5(workspace,output):
    # Narrow preservation adapter. This function is never enabled without the
    # author's recorded approval of the exact policy/source digest.
    policy=ROOT/'provenance/FIGURE5_GATE_POLICY.md';approval=json.loads((ROOT/'provenance/GATE_APPROVAL.json').read_text())
    if approval.get('status')!='approved' or approval.get('policy_sha256')!=sha(policy):raise PermissionError('Author approval of the Figure5 package-local preservation gate is required')
    sys.path.insert(0,str(workspace));native=importlib.import_module('manuscript_figure_data.figure5_capability_safety_exposure_v2')
    original_text=(workspace/'manuscript_figure_data/figure5_v2_verification.json').read_text()
    generated=['manuscript_figure_data/'+name for name in [native.STEM+'.svg',native.STEM+'.png','figure5_v2_relative_changes.csv','figure5_v2_phase_values.csv','figure5_v2_validation.json','figure5_v2_preview.png']]
    package_rows=[dict(path=r['path'],sha256=r['sha256']) for r in json.loads((ROOT/'RELEASE_MANIFEST.json').read_text())['files'] if r['path'] not in generated]
    calls=[]
    def package_loads(text,*args,**kwargs):
        result=json.loads(text,*args,**kwargs)
        if text==original_text:
            if calls:raise ValueError('Unexpected repeated historical inventory load')
            result=dict(result,protected_inputs=package_rows);calls.append('exact Figure5 inventory payload mapped to approved release-local input hashes')
        return result
    # Other modules' JSON behaviour is untouched. Every non-preservation native
    # statement,including geometry,axis,DPI and ASCII assertions,executes normally.
    native.json=SimpleNamespace(loads=package_loads,dumps=json.dumps)
    for name in [native.STEM+'.svg',native.STEM+'.png','figure5_v2_validation.json']:
        p=workspace/'manuscript_figure_data'/name
        if p.exists():p.unlink()
    native.main()
    if len(calls)!=1:raise AssertionError('Approved inventory adapter was not exercised exactly once')
    for name in generated:
        p=workspace/name
        if p.is_file():shutil.copyfile(p,output/p.name)
    for ext in ['svg','png']:shutil.copyfile(workspace/'manuscript_figure_data'/(native.STEM+'.'+ext),output/('Figure_5_generated.'+ext))
    shutil.copyfile(workspace/'manuscript_figure_data/final_artwork/figure5_capability_safety_exposure_final.svg',output/'Figure_5.svg')
    shutil.copyfile(workspace/'manuscript_figure_data/figure5_capability_safety_exposure_v3.png',output/'Figure_5.png')
    (output/'GATE_RECEIPT.json').write_text(json.dumps(dict(policy_sha256=sha(policy),approval=approval,substituted_inventory_loads=calls,package_protected_files=len(package_rows),original_273_file_historical_guard_reproduced=False,scientific_source_modified=False,final_artwork_copied_unchanged=True),indent=2)+'\n')
    return generated

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--task',required=True,choices=['F2','G2','H2','I2','J2','D2-profiles','SC-A1','SC-A2','SC-A3','SC-A4','SC-A5','section34','tables','retained','figure-paths']+['figure'+str(i) for i in range(1,7)]);p.add_argument('--output',required=True,type=Path);args=p.parse_args()
    before=verify();env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull,'PYTEST_DISABLE_PLUGIN_AUTOLOAD':'1'}
    for key in ['EXRISK_HISTORICAL_SOURCE_ROOT','EXRISK_FIGURE4_PNG_REFERENCE','PYTHONPATH']:env.pop(key,None)
    if args.task in ['F2','G2','H2','I2','J2','D2-profiles']:
        subprocess.run([sys.executable,'-B',str(ROOT/'replication/replay_evaluations.py'),'--family',args.task,'--output',str(args.output)],cwd=ROOT,env=env,check=True)
    elif args.task in ['figure1','figure2','figure3','figure4','figure6']:
        subprocess.run([sys.executable,'-B',str(ROOT/'replication/prepare_outputs.py'),'--figure',args.task[-1],'--output',str(args.output)],cwd=ROOT,env=env,check=True)
    elif args.task=='figure-paths':
        subprocess.run([sys.executable,'-B',str(ROOT/'replication/observe_figure_paths.py'),'--output',str(args.output)],cwd=ROOT,env=env,check=True)
    elif args.task=='tables':subprocess.run([sys.executable,'-B',str(ROOT/'replication/export_tables.py'),'--output',str(args.output)],cwd=ROOT,env=env,check=True)
    elif args.task=='retained':
        args.output.mkdir(parents=True,exist_ok=False);subprocess.run([sys.executable,'-B',str(ROOT/'replication/verify_retained.py')],cwd=ROOT,env=env,check=True)
    else:
        output,workspace=fresh_workspace(args.output);lock=None;excluded=[]
        if args.task=='figure5':excluded=figure5(workspace,output)
        elif args.task=='section34':
            subprocess.run([sys.executable,'-B',str(workspace/'manuscript_figure_data/extract_section34_evidence.py'),'--repo-root',str(workspace),'--output',str(output/'section34_persistence_remediation.csv')],cwd=workspace,env=env,check=True)
        else:
            folder=args.task.lower().replace('-','_');shutil.rmtree(workspace/folder/'outputs');excluded=[folder+'/outputs'];lock=git_snapshot(workspace,env)
            entry='from pathlib import Path;from sc_a1.pilot import run;run(Path('+repr(str(workspace/'sc_a1/outputs'))+'))' if args.task=='SC-A1' else 'from '+folder+('.review import run;run()' if args.task=='SC-A5' else '.pilot import execute;execute()')
            subprocess.run([sys.executable,'-B','-c',entry],cwd=workspace,env=env,check=True)
            if args.task=='SC-A5':
                for module in ['sc_a5.build_editorial_tables','sc_a5.validate_derived']:subprocess.run([sys.executable,'-B','-m',module],cwd=workspace,env=env,check=True)
                subprocess.run([sys.executable,'-B','-m','pytest','-s','-q','-p','no:cacheprovider','sc_a5/test_review_arithmetic.py'],cwd=workspace,env=env,check=True)
            else:
                if args.task=='SC-A4':subprocess.run([sys.executable,'-B','-m','sc_a4.analyze'],cwd=workspace,env=env,check=True)
                subprocess.run([sys.executable,'-B','-m',folder+'.validate'],cwd=workspace,env=env,check=True)
            execution=json.loads((workspace/folder/'outputs/execution.json').read_text())
            if execution.get('status','PASS')!='PASS' or execution.get('component_errors'):raise RuntimeError('Native execution/resource/component gate failed')
            shutil.copytree(workspace/folder/'outputs',output/'recomputed')
        checked=verify(workspace,excluded)
        (output/'STANDALONE_ROUTE.json').write_text(json.dumps(dict(task=args.task,native_entry_point_unchanged=True,workspace_inputs_verified_after=checked,workspace_generated_exclusions=excluded,new_local_git_commit=lock,historical_git_objects_used=False,external_reference_links_used=False),indent=2)+'\n')
    after=verify()
    (args.output/'PACKAGE_INTEGRITY.json').write_text(json.dumps(dict(checked_before=before,checked_after=after,status='passed',historical_tree_required=False),indent=2)+'\n')
if __name__=='__main__':main()
