"""Binary and graded stock allocations are presented in absolute hazard units."""
import matplotlib.pyplot as plt
from . import common as c, style as s


def binary_cells():
    source=c.read('sc_a3/outputs/decomposition.csv');cells=[]
    for ri,arm in enumerate(c.ARMS):
        for ci,architecture in enumerate(('removable','persistent')):
            for theta in c.STOCK_THETA:
                r=c.unique(source,architecture=architecture,theta=theta,arm=arm.replace('_s0','_s0.0'))
                cells.append(dict(panel='ABCD'[ri*2+ci],onset=100,architecture=architecture,
                    theta=theta,arm=arm,endpoint='T400',gate='binary',
                    danger=c.number(r,'symmetric_danger'),exposure=c.number(r,'symmetric_exposure'),
                    net=c.number(r,'delta_Lambda'),source_csv='sc_a3/outputs/decomposition.csv',
                    source_line=r['source_line']))
    return cells


def graded_cells():
    source=c.read('sc_a6/c2_graded.csv');cells=[];probability=[]
    for ti,onset in enumerate((100,200)):
        for ri,arm in enumerate(c.ARMS):
            for ci,architecture in enumerate(('removable','persistent')):
                for theta in c.STOCK_THETA:
                    r=c.unique(source,onset=onset,architecture=architecture,theta=theta,arm=arm)
                    cells.append(dict(panel='ABCDEFGH'[ti*4+ri*2+ci],onset=onset,architecture=architecture,
                        theta=theta,arm=arm,endpoint='T400',gate='graded',danger=c.number(r,'D_sym'),
                        exposure=c.number(r,'X_sym'),net=c.number(r,'delta_Lambda_lower'),
                        source_csv='sc_a6/c2_graded.csv',source_line=r['source_line']))
                    probability.append(dict(onset=onset,architecture=architecture,theta=theta,arm=arm,
                        endpoint='T400',probability_baseline_pp=100*c.number(r,'probability_B_lower'),
                        probability_pause_pp=100*c.number(r,'probability_I_lower'),
                        change_pp=100*c.number(r,'delta_probability_lower'),
                        source_csv='sc_a6/c2_graded.csv',source_line=r['source_line']))
    c.write('Figure_S2_probability.csv',probability)
    return cells


def make(graded=False):
    s.apply();cells=graded_cells() if graded else binary_cells()
    nrows=4 if graded else 2
    fig,axes=plt.subplots(nrows,2,sharey='row',figsize=(s.WIDTH_MM/25.4,(260 if graded else 160)/25.4),
               gridspec_kw=dict(left=.14,right=.97,bottom=.075 if graded else .105,
                                top=.91 if graded else .875,hspace=.76 if graded else .62,wspace=.13))
    limits={};residuals=[]
    for ri in range(nrows):
        onset=200 if ri>=2 else 100;arm=c.ARMS[ri%2]
        comparison=[r for r in cells if r['arm']==arm]
        group_axes=[axes[j,k] for j in range(nrows) if c.ARMS[j%2]==arm for k in range(2)]
        bounds=c.set_symlog_row(group_axes,[r[key] for r in comparison for key in ['danger','exposure','net']])
        for ci,architecture in enumerate(('removable','persistent')):
            ax=axes[ri,ci]
            selected=[r for r in cells if r['onset']==onset and r['architecture']==architecture and r['arm']==arm]
            residuals.append(c.plot_allocation(ax,selected,c.STOCK_THETA))
            title=('Removable stock' if architecture=='removable' else 'First unit persistent')+'\n'+c.ARM_LABELS[arm]
            if graded:title+='; onset '+str(onset)
            s.panel(ax,selected[0]['panel'],title)
            limits[selected[0]['panel']]=bounds
    fig.text(.032,.49,'Change in cumulative hazard at step 400',rotation=90,
             va='center',ha='center',fontsize=8)
    fig.legend(handles=s.allocation_handles(),loc='upper center',bbox_to_anchor=(.555,.987),
               ncol=3,frameon=False,fontsize=8,handlelength=1.5,columnspacing=2)
    rows=c.allocation_data(cells,axes,limits)
    return c.save(fig,'Figure_S2' if graded else 'Figure_S1',rows,
                  dict(axis_transform='symlog_base10',linthresh=c.BAR_LINTHRESH,
                       shared_y='same_pause_across_architectures_and_onsets',
                       max_allocation_closure_error=max(residuals),plotted_cells=len(cells)))
