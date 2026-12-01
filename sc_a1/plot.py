"""Two SC-A1 diagnostics from retained CSVs only; no model execution."""
import csv
import io
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent

def save_svg(fig,path):
    buffer=io.StringIO()
    fig.savefig(buffer,format='svg')
    path.write_text('\n'.join(line.rstrip() for line in buffer.getvalue().splitlines())+'\n')

def render(output=HERE/'outputs'):
    rows=list(csv.DictReader((output/'cases.csv').open()))
    plt.rcParams.update({'svg.fonttype':'none','font.size':9})
    fig, axes=plt.subplots(1,2,figsize=(9,3.5),layout='constrained')
    styles={'independent':'-','perfect_common':'--','declining_half':':'}
    colors={.01:'#276b6a',.02:'#bb6744',.03:'#425b93'}
    for k,ax in zip([0.,.7],axes):
        for dep,style in styles.items():
            for g,color in colors.items():
                selected=sorted([r for r in rows if r['family']=='primary' and int(r['T'])==1000 and float(r['g'])==g and float(r['exposure_elasticity'])==k and r['dependence']==dep],key=lambda r:float(r['theta']))
                ax.plot([float(r['theta']) for r in selected],[float(r['Lambda_T']) for r in selected],style,color=color,label=f"{dep.replace('_', ' ')}, g={g:g}")
        ax.set_yscale('log');ax.set_xlabel('Safety coupling elasticity theta')
        ax.set_title(f'Exposure elasticity = {k:g}');ax.grid(alpha=.15)
        ax.axvline(1,color='.6',lw=.6)
        if k: ax.axvline(2,color='.6',lw=.6)
    axes[0].set_ylabel('Cumulative log hazard at 1000 steps')
    axes[1].legend(fontsize=6)
    save_svg(fig,output/'diagnostic_grid.svg');fig.savefig('/private/tmp/sc_a1_grid.png',dpi=140);plt.close(fig)
    retained=list(csv.DictReader((output/'retained_cases.csv').open()))
    fig, axes=plt.subplots(1,2,figsize=(9,3.5),layout='constrained')
    for kind,ax in zip(['combined','capability_only'],axes):
        for s,color in zip([0.,.5,.75],colors.values()):
            selected=sorted([r for r in retained if r['arm']==f'{kind}_s{s}'],key=lambda r:float(r['theta']))
            ax.plot([float(r['theta']) for r in selected],[float(r['delta_Lambda_vs_baseline']) for r in selected],color=color,marker='o',ms=3,label=f's={s:g}')
        ax.set_yscale('symlog',linthresh=1e-5,linscale=.5)
        ax.axhline(0,color='.5',lw=.8);ax.axvline(1,color='.6',lw=.6)
        ax.set_title(kind.replace('_',' '));ax.set_xlabel('Safety coupling elasticity theta');ax.legend();ax.grid(alpha=.15)
    axes[0].set_ylabel('Log hazard minus matched baseline\n(400 steps; symmetric log scale)')
    save_svg(fig,output/'diagnostic_profiles.svg');fig.savefig('/private/tmp/sc_a1_profiles.png',dpi=140);plt.close(fig)

if __name__=='__main__': render()
