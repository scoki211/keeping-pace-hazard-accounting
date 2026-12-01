"""Locked independent conformance/extraction; never import or run the scientific code."""
import time
BOOT=time.perf_counter()
import hashlib,json,resource,subprocess,sys,traceback
from .common import *
from . import normalized,profiles,reach,cutoffs,magnitudes

def run():
    out=HERE/'outputs'
    if out.exists():raise FileExistsError('preserve existing review output attempt')
    if subprocess.check_output(['git','status','--porcelain','--','sc_a5'],cwd=ROOT,text=True).strip():raise ValueError('commit review script/source census before first extraction')
    input_count=preserve();out.mkdir();review=Review(out);timings={};errors={}
    for name,module in [('normalized',normalized),('profiles',profiles),('reach',reach),('cutoffs',cutoffs),('magnitudes',magnitudes)]:
        started=time.perf_counter()
        try:module.run(review)
        except Exception as exc:
            errors[name]=dict(exception=type(exc).__name__,message=str(exc));(out/(name+'_failure.txt')).write_text(traceback.format_exc())
            review.claim(name+'.blocking_discrepancy',name,'UNRESOLVED',str(exc),'see '+name+'_failure.txt','omit until resolved')
        timings[name+'_seconds']=time.perf_counter()-started
    preserved=preserve();write(out/'claim_checks.csv',review.claims)
    record=dict(completion='COMPONENT_DISCREPANCIES' if errors else 'COMPLETED_WITH_EXPLICIT_QUALIFICATIONS',review_script_lock=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),review_script_hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(HERE.glob('*.py'))},input_hashes_verified_before=input_count,input_hashes_verified_after=preserved,wall_clock_seconds=time.perf_counter()-BOOT,peak_RSS_MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(2**20 if sys.platform=='darwin' else 1024),timings=timings,component_errors=errors,stats=review.stats,scientific_trajectories_generated=0,scientific_runners_imported=False,randomness=False,seeds_added=0)
    (out/'execution.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

if __name__=='__main__':run()
