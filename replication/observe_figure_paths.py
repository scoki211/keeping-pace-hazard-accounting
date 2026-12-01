"""M2 observer: unchanged F2/H2 functions on frozen retained settings; no plotting.
The original production commands already ran with all checks. This observer keeps
transient arrays needed to compare surviving long-form evidence. It does not
replace or bypass the original runners, or run later-family experiments.
"""
from pathlib import Path
import csv,json,sys,math
import numpy as np
ROOT=Path.cwd();sys.path.insert(0,str(ROOT))
import run_m3f2 as f2
import run_m3h2b as h2
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--output',required=True,type=Path);args=parser.parse_args();O=args.output;O.mkdir(parents=True,exist_ok=False)
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
fc=f2.load_config();fa=json.loads((ROOT/f2.ANALYTIC_PATH).read_text());fcells={c['cell_id']:c for c in fc['cells']}
frefs=read(ROOT/'manuscript_figure_data/figure2_exposure_race.csv');sources={};ftarget={};checks=[];differences=[]
for sid in dict.fromkeys(r['scenario_id'] for r in frefs):
 c=fcells[sid];lc,lq,a=f2._paths(fc,c)
 p=f2.ei.exact_intensity(lc,f2.spec_from_dict(c['schedule']),logQ=lq,arrivals=a,t_horizon=fc['horizon']);sources[sid]=p
 assert all(int(x)==1 for x in p.I_path[fc['t_start']-1:]);assert math.isclose(fc['alpha']*(c['q_post']-c['g_post']),fc['beta_target'],rel_tol=0,abs_tol=1e-18)
 onset=fc['t_start'];prefix=p.Lambda_path[onset-2]
 for t in range(1,fc['horizon']+1):
  i=t-1;post=float(p.Lambda_path[i]-prefix) if t>=onset else 0.
  ftarget[(sid,t)]=dict(scenario_id=sid,step=t,exposure_onset_step=onset,steps_since_exposure_onset=t-onset,is_post_onset=t>=onset,encounter_hazard_h=float(p.h_path[i]),realized_exposure_E=int(p.E_path[i]),step_log_hazard_lambda=float(p.step_Lambda_path[i]),cumulative_log_hazard_total=float(p.Lambda_path[i]),cumulative_log_hazard_post_onset=post,survival_total=float(p.S_path[i]),survival_post_onset=math.exp(-post))
# H2 uses exactly the original source/dependence calls, with its original marginal and account assertions.
hc,hfc=h2.load_config();ha=json.loads((ROOT/h2.ANALYTIC_PATH).read_text());assert ha==h2.analytic_payload(hc,hfc)
hcells={c['cell_id']:c for c in hc['cells']};hrefs=read(ROOT/'manuscript_figure_data/figure4_dependence.csv');htarget={}
for sid in dict.fromkeys(r['scenario_id'] for r in hrefs):
 c=hcells[sid];source=sources[c['inherited_f2_cell']]
 p=h2.cmd.exact_common_mode(source,h2.dependence_spec(c['dependence']));assert p.fixed_marginal_verified
 assert np.array_equal(p.source.h_path,source.h_path) and np.array_equal(p.source.E_path,source.E_path)
 onset=hc['t_start'];post=np.cumsum(np.where(np.arange(1,hc['horizon']+1)>=onset,p.step_Lambda_path,0.));prefix=float(p.Lambda_path[onset-2])
 for t in range(1,hc['horizon']+1):
  i=t-1;u=p.u_path[i]
  htarget[(sid,t)]=dict(scenario_id=sid,step=t,steps_since_exposure_onset=t-onset,exposure_onset_step=onset,is_post_onset=t>=onset,encounter_hazard_h=float(source.h_path[i]),realized_exposure_E=int(source.E_path[i]),idiosyncratic_share_u=float(u),u_numerator=u.numerator,u_denominator=u.denominator,common_shock_probability_c=float(p.c_path[i]),conditional_idiosyncratic_probability_p=float(p.p_path[i]),common_step_log_hazard=float(p.step_common_path[i]),idiosyncratic_step_log_hazard=float(p.step_idio_path[i]),step_log_hazard_lambda=float(p.step_Lambda_path[i]),cumulative_log_hazard_total=float(p.Lambda_path[i]),cumulative_log_hazard_post_onset=float(post[i]),cumulative_log_hazard_pre_onset=prefix,common_cumulative_log_hazard=float(p.common_Lambda_path[i]),idiosyncratic_cumulative_log_hazard=float(p.idio_Lambda_path[i]))
for family,refs,target in [('F2',frefs,ftarget),('H2',hrefs,htarget)]:
 keys=[(r['scenario_id'],int(r['step'])) for r in refs];assert len(keys)==len(set(keys));assert set(keys)==set(target)
 fields=[k for k in next(iter(target.values())) if k not in ['scenario_id','step']]
 for sid in dict.fromkeys(k[0] for k in keys):
  for field in fields:
   vals=[];rels=[];bad=0
   for ref in refs:
    if ref['scenario_id']!=sid:continue
    v=target[(sid,int(ref['step']))][field];text=ref[field]
    if isinstance(v,bool):equal=text.lower()==str(v).lower();delta=0. if equal else 1.
    elif isinstance(v,int):equal=int(text)==v;delta=float(abs(int(text)-v))
    else:equal=float(text)==v;delta=abs(float(text)-v)
    vals.append(delta)
    if not equal:
     bad+=1;differences.append(dict(family=family,scenario_id=sid,step=ref['step'],field=field,reference=text,regenerated=str(v),abs_discrepancy=delta))
   checks.append(dict(family=family,scenario_id=sid,field=field,rows=sum(1 for k in keys if k[0]==sid),comparison='exact parsed value; no added tolerance',max_abs_discrepancy=max(vals),mismatch_count=bad,outcome='passed' if not bad else 'failed'))
 write(O/(family+'_regenerated_paths.csv'),list(target.values()))
write(O/'trajectory_comparisons.csv',checks)
(O/'trajectory_differences.json').write_text(json.dumps(differences,indent=2)+'\n')
print(json.dumps(dict(rows=dict(F2=len(ftarget),H2=len(htarget)),fields_compared=len(checks),mismatches=len(differences),max_abs_discrepancy=max(x['max_abs_discrepancy'] for x in checks),outcome='passed' if not differences else 'failed'),indent=2))

assert not differences, differences[:3]
