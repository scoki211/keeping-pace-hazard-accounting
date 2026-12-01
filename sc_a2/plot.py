"""Two diagnostic figures derived only from retained SC-A2 CSVs."""
import io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from . import pilot as p


def save(fig,name):
    out=p.HERE/'outputs'
    stream=io.StringIO();fig.savefig(stream,format='svg',metadata={'Date':None})
    (out/(name+'.svg')).write_text('\n'.join(line.rstrip() for line in stream.getvalue().splitlines())+'\n')
    fig.savefig('/private/tmp/sc_a2_'+name+'.png',dpi=150)
    plt.close(fig)


def plot():
    plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'sc-a2-frozen','font.size':10})
    rows=p.read_csv(p.HERE/'outputs/endpoints.csv')
    bounds=p.read_csv(p.HERE/'outputs/terminal_bounds.csv')
    deps=['independent','fixed_half','perfect_common','declining_half']
    labels=['Independent','Fixed half','Perfect common','Declining half']
    fig,axes=plt.subplots(1,3,figsize=(12,3.8))
    for ax,endpoint,title in zip(axes,['T1000','destination','terminal'],['Fixed time: 1000 updates','Fixed capability: log(C/C0) = 6','Terminal survival bounds']):
        for dep,label in zip(deps,labels):
            rr=sorted([r for r in (bounds if endpoint=='terminal' else rows) if r['group']=='review' and r['dependence']==dep and (r['prefix_T']=='1000' if endpoint=='terminal' else r['endpoint']==endpoint)],key=lambda r:float(r['g']))
            x=[float(r['g']) for r in rr]
            if endpoint=='terminal':
                low=np.array([float(r['S_infinity_lower']) for r in rr]);high=np.array([float(r['S_infinity_upper']) for r in rr])
                ax.plot(x,(low+high)/2,marker='o',label=label);ax.fill_between(x,low,high,alpha=.15)
            else:ax.plot(x,[float(r['S']) for r in rr],marker='o',label=label)
        ax.set(title=title,xlabel='Capability growth g',ylabel='Survival probability',xticks=[.01,.02,.03]);ax.grid(alpha=.2)
    axes[0].legend(fontsize=8)
    fig.suptitle('Same family, different endpoints: theta = 1.5, psi = 0.7')
    fig.tight_layout();save(fig,'clock_comparison')
    rows=p.read_csv(p.HERE/'outputs/decomposition.csv')
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for ax,kind,title in zip(axes,['combined','capability_only'],['Combined pause/slowdown','Capability-only pause/slowdown']):
        rr=[r for r in rows if float(r['theta'])==1.5 and r['arm'].startswith(kind)]
        rr.sort(key=lambda r:float(r['slowdown']));x=np.arange(len(rr));w=.25
        for offset,key,label in [(-w,'symmetric_danger','Danger allocation'),(0,'symmetric_exposure','Exposure allocation'),(w,'delta_Lambda','Total change')]:
            ax.bar(x+offset,[float(r[key]) for r in rr],w,label=label)
        ax.axhline(0,color='black',linewidth=.7)
        ax.set(xticks=x,xticklabels=['Pause (20)','Half speed (40)','3/4 speed (80)'],ylabel='Change in cumulative log hazard',title=title)
        ax.tick_params(axis='x',labelsize=8);ax.grid(axis='y',alpha=.2)
    axes[0].legend(fontsize=8)
    fig.suptitle('Retained theta = 1.5 arms: symmetric attribution; negative is beneficial')
    fig.tight_layout();save(fig,'pause_decomposition')


if __name__=='__main__':plot()
