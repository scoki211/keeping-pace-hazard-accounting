"""Prospectively locked reproduction -> production -> report -> validation pipeline."""
import json
import platform
import resource
import subprocess
import time
from .core import *


def create_lock():
    require(not (HERE/'lock.json').exists(),'lock already exists')
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    names={p for p in names if p and not p.startswith('sc_a6/')}
    for folder in ['sc_a1','sc_a2','sc_a3','sc_a4','sc_a5']:
        names.update(str(p.relative_to(ROOT)) for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    protected={p:sha(ROOT/p) if (ROOT/p).is_file() else None for p in sorted(names)}
    implementation={str(p.relative_to(ROOT)):sha(p) for p in sorted(HERE.iterdir()) if p.suffix in ['.py','.json','.md'] and p.name not in ['reproduction_checks.json','lock.json']}
    commit=subprocess.check_output(['git','log','-1','--format=%H','--','sc_a6/CODEX_SPEC_SC-A6_2026-11-16.md'],cwd=ROOT,text=True).strip()
    lock=dict(spec_commit=commit,inputs=protected,implementation=implementation,
        starting_status=subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).splitlines(),
        python_executable=sys.executable,python_version=platform.python_version(),
        dependency_versions={name:__import__(name).__version__ for name in ['numpy','matplotlib','scipy','pandas']})
    (HERE/'lock.json').write_text(json.dumps(lock,indent=2)+'\n')
    print('Prospective lock written',flush=True)


def run():
    from . import checks,b_series,c1,stock,report,validate
    require(not (HERE/'execution.json').exists(),'completed production output exists; preserve it')
    require(sys.version_info[:3]==(3,12,13),'pinned Python required')
    validate.preservation()
    start=time.perf_counter()
    checks.run();print('Required reproduction gate PASS',flush=True)
    result={}
    result['B']=b_series.run();print('B1--B4 complete',flush=True)
    result['C1']=c1.run();print('C1 complete',flush=True)
    result['C2']=stock.run();print('C2 complete',flush=True)
    result['report']=report.run();report.plot();print('Memo and draft figure complete',flush=True)
    result['validation']=validate.run()
    result.update(status='PASS',python=sys.version,executable=sys.executable,
        implementation_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        elapsed_seconds=time.perf_counter()-start,peak_RSS_MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024**2,
        scientific_randomness=False,exploratory_runs=0)
    (HERE/'execution.json').write_text(json.dumps(result,indent=2)+'\n')
    manifest={str(p.relative_to(ROOT)):sha(p) for p in sorted(HERE.iterdir()) if p.is_file() and p.name!='ARTIFACT_SHA256.json'}
    (HERE/'ARTIFACT_SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='validation'},indent=2),flush=True)


if __name__=='__main__':
    if '--lock' in sys.argv:create_lock()
    else:run()
