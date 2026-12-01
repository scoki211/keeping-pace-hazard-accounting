"""Single CSV-only persistence diagnostic, with signed attribution."""
import io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from . import pilot as p


def plot():
    plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'sc-a3','font.size':10})
    rows=p.a2.read_csv(p.HERE/'outputs/decomposition.csv')
    fig,axes=plt.subplots(1,2,figsize=(11,4.3))
    for ax,kind,title in zip(axes,['combined','capability_only'],['Combined intervention','Capability-only intervention']):
        rr=[r for r in rows if r['theta']=='1.5' and r['arm'].startswith(kind)]
        x=np.arange(3);width=.18
        for offset,architecture,color in [(-.3,'removable','#2563a6'),(.1,'persistent','#d97706')]:
            arms=sorted([r for r in rr if r['architecture']==architecture],key=lambda r:float(r['slowdown']))
            ax.bar(x+offset,[float(r['symmetric_danger']) for r in arms],width,color=color,label=architecture+' danger')
            ax.bar(x+offset+width,[float(r['symmetric_exposure']) for r in arms],width,color=color,alpha=.4,label=architecture+' exposure')
            ax.scatter(x+offset+width/2,[float(r['delta_Lambda']) for r in arms],color=color,marker='D',s=22,zorder=3,label=architecture+' total')
        ax.axhline(0,color='black',linewidth=.7)
        ax.set(xticks=x,xticklabels=['Pause (20)','Half speed (40)','3/4 speed (80)'],ylabel='Change in cumulative log hazard',title=title)
        ax.tick_params(axis='x',labelsize=8);ax.grid(axis='y',alpha=.2)
    axes[0].legend(fontsize=7,ncol=2,loc='lower right')
    fig.suptitle('Theta = 1.5: persistence removes avoided exposure; negative change is beneficial')
    fig.tight_layout()
    stream=io.StringIO();fig.savefig(stream,format='svg',metadata={'Date':None})
    (p.HERE/'outputs/persistence_comparison.svg').write_text('\n'.join(line.rstrip() for line in stream.getvalue().splitlines())+'\n')
    fig.savefig('/private/tmp/sc_a3_persistence_comparison.png',dpi=150);plt.close(fig)


if __name__=='__main__':plot()
