"""Figures and tables are generated only from immutable saved inputs."""
import importlib
import json
from pathlib import Path
import subprocess
import time
from . import common as c


def snapshot():
    path=c.HERE/'source_manifest.json'
    if path.exists():
        return json.loads(path.read_text())
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=c.ROOT).decode().split('\0')
    names={p for p in names if p and not p.startswith('sc_a6/figures/')}
    names.update(str(p.relative_to(c.ROOT)) for p in (c.ROOT/'sc_a6').iterdir() if p.is_file())
    names.update(['manuscript_figure_data/figure5_v2_phase_values.csv',
                  'manuscript_figure_data/figure5_capability_safety_exposure_v2.py',
                  'manuscript_figure_data/plot_figure6_restraint_channels.py'])
    result=dict(scope='All pre-existing tracked/untracked non-ignored files plus SC-A6 root artifacts',
                protected_inputs={p:c.sha(c.ROOT/p) if (c.ROOT/p).is_file() else None for p in sorted(names)},
                initial_git_status=subprocess.check_output(['git','status','--porcelain'],cwd=c.ROOT,text=True).splitlines())
    path.write_text(json.dumps(result,indent=2)+'\n')
    return result


def preserve():
    record=snapshot()
    for name,expected in record['protected_inputs'].items():
        p=c.ROOT/name
        c.require((c.sha(p) if p.is_file() else None)==expected,'Protected input changed: '+name)
    return len(record['protected_inputs'])


def main():
    started=time.perf_counter();preserve();figures={}
    for number in ('5','6','S1','S2','S3','S4'):
        figures[number]=importlib.import_module('.make_figure_'+number,__package__).main()
        print('Figure '+number+' rendered and geometry checked',flush=True)
    tables=importlib.import_module('.make_tables',__package__).main()
    from . import validate
    checks=validate.main(figures)
    result=dict(status='PASS',new_trajectories=0,parameters_changed=False,bounds_recomputed=False,
                source_files_unchanged=preserve(),figures=figures,tables=tables,checks=checks,
                elapsed_seconds=time.perf_counter()-started)
    (c.HERE/'execution.json').write_text(json.dumps(result,indent=2)+'\n')
    manifest={str(p.relative_to(c.ROOT)):c.sha(p) for p in sorted(c.HERE.iterdir()) if p.is_file()
              and p.name!='ARTIFACT_SHA256.json'}
    (c.HERE/'ARTIFACT_SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',protected_inputs=result['source_files_unchanged'],
                         figure_count=len(figures),table_counts=tables,checks=checks),indent=2))


if __name__=='__main__':main()
