"""SC-A4 single bounded invocation: two independently authorized components."""
import time
BOOT_TIME=time.perf_counter()
import json
import resource
import subprocess
import sys
import traceback
from . import core as c
from . import logistic,reach
IMPORT_SECONDS=time.perf_counter()-BOOT_TIME


def execute():
    output=c.HERE/'outputs'
    if output.exists():raise FileExistsError('SC-A4 attempt exists; no overwrite')
    if subprocess.check_output(['git','status','--porcelain','--','sc_a4','tests/test_sc_a4.py'],cwd=c.ROOT,text=True).strip():raise ValueError('SC-A4 must be committed before production')
    cfg=c.config();output.mkdir();started=time.perf_counter();sources=c.verify_sources();source_seconds=time.perf_counter()-started
    records={};errors={};timings={}
    for name,module in [('logistic',logistic),('reach',reach)]:
        started=time.perf_counter()
        try:records[name]=module.execute(output)
        except Exception as exc:
            errors[name]=dict(exception=type(exc).__name__,message=str(exc));(output/(name+'_failure.txt')).write_text(traceback.format_exc())
        timings[name+'_numerics_and_serialization_seconds']=time.perf_counter()-started
    elapsed=time.perf_counter()-BOOT_TIME;rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024**2 if sys.platform=='darwin' else 1024)
    status='STOP_COMPONENT_GATE' if errors else ('STOP_RESOURCE_SCOPE' if elapsed>cfg['numerical_runtime_limit_seconds'] or rss>cfg['peak_RSS_limit_MiB'] else 'PASS')
    record=dict(status=status,components=records,errors=errors,source_checks=sources,config_SHA256=c.CONFIG_HASH,implementation_lock=subprocess.check_output(['git','rev-parse','HEAD'],cwd=c.ROOT,text=True).strip(),imports_seconds=IMPORT_SECONDS,source_census_seconds=source_seconds,**timings,total_imports_through_reporting_seconds=elapsed,peak_RSS_MiB=rss,scientific_randomness=False,extra_logistic_prefix_steps=0,reach_extended_horizon_steps=0)
    (output/'execution.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
    if status!='PASS':raise SystemExit(1)


if __name__=='__main__':execute()
