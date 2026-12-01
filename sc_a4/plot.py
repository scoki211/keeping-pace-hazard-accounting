"""Two diagnostics from saved CSVs only; no scientific path generation."""
import time
BOOT=time.perf_counter()
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'sc_a4_fixed','font.size':9})
HERE=Path(__file__).resolve().parent

def rows(name):
    with (HERE/'outputs'/(name+'.csv')).open(newline='') as handle:return list(csv.DictReader(handle))

def save(fig,name):
    fig.savefig(HERE/'outputs'/(name+'.svg'),metadata={'Date':None},bbox_inches='tight')
    fig.savefig(Path('/private/tmp')/(name+'.png'),dpi=130,bbox_inches='tight')
    p=HERE/'outputs'/(name+'.svg');p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n');plt.close(fig)

def run():
    data=rows('logistic_endpoints');fig,axs=plt.subplots(1,3,figsize=(12,3.7),sharey=True)
    for ax,K in zip(axs,[100,1000,10000]):
        for dep in ['independent','fixed_half','perfect_common','declining_half']:
            r=sorted([r for r in data if int(r['K'])==K and r['endpoint']=='T400' and r['dependence']==dep],key=lambda r:float(r['g']))
            ax.plot([float(x['g']) for x in r],[float(x['Lambda']) for x in r],marker='o',label=dep.replace('_',' '))
        ax.set(title=f'Capacity K = {K:,}',xlabel='Capability growth g',xticks=[.01,.02,.03]);ax.grid(alpha=.2)
    axs[0].set_ylabel('Cumulative hazard at 400');axs[-1].legend(fontsize=8)
    fig.suptitle('Logistic exposure: matched intrinsic rates, different approach to capacity');fig.tight_layout();save(fig,'logistic_diagnostic')
    data=rows('reach_effects');fig,axs=plt.subplots(2,2,figsize=(11,7),sharex=True)
    for ax,(theta,selector) in zip(axs.flat,[(1,'maintained_half'),(1,'uniform_units'),(1.5,'maintained_half'),(1.5,'uniform_units')]):
        arms=sorted(set(r['arm'] for r in data));arm='capability_only_s0.0'
        for cp in ['global','vintage_fixed']:
            r=sorted([r for r in data if float(r['theta'])==theta and r['selection']==selector and r['capability']==cp and r['arm']==arm],key=lambda r:float(r['a']))
            ax.plot([float(x['a']) for x in r],[float(x['delta_Lambda']) for x in r],marker='o',label=cp.replace('_',' '))
        ax.axhline(0,color='black',lw=.6);ax.set(title=f'Theta {theta:g}; {selector.replace("_"," ")}',ylabel='Pause − matched baseline hazard',xlabel='Subsequent safety transfer a');ax.grid(alpha=.2);ax.legend(fontsize=8)
    fig.suptitle('Full 20-step capability-only pause at 100: earned persistent unit');fig.tight_layout();save(fig,'reach_diagnostic')
    record=dict(status='PASS',figures=2,source='saved SC-A4 CSVs only',elapsed_seconds=time.perf_counter()-BOOT,editable_SVG_text=True,temporary_PNG_directory='/private/tmp')
    (HERE/'outputs'/'plotting.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))

if __name__=='__main__':run()
