"""Finite C1 pause allocations and their saved terminal companion are rendered."""
import matplotlib.pyplot as plt
from . import common as c, style as s


def terminal_table():
    rows=[];source=c.c1_rows()
    selected=[r for r in source if r['endpoint']=='terminal' and
              (r['exposure_family']=='exponential' or (r['variant']=='V0' and c.number(r,'K')==1000))]
    for r in selected:
        finite=c.unique(source,variant=r['variant'],exposure_family=r['exposure_family'],
                 onset=c.number(r,'onset'),theta=c.number(r,'theta'),arm=r['arm'],endpoint='T400')
        row=dict(variant=r['variant'],exposure_family=r['exposure_family'],K=r['K'],
                 alpha=.7,psi_tot=.7,law='independent',onset=r['onset'],theta=r['theta'],arm=r['arm'],
                 used_in_main_figure=r['onset']=='100' and r['exposure_family']=='exponential',
                 phase_B=r['phase_B'],phase_I=r['phase_I'],
                 source_csv='sc_a6/c1_profiles.csv',terminal_source_line=r['source_line'],
                 T400_source_line=finite['source_line'])
        for prefix,record in [('terminal',r),('T400',finite)]:
            for arm in ['B','I']:
                for edge in ['lower','upper']:
                    row[prefix+'_probability_'+arm+'_pp_'+edge]=100*c.number(record,'probability_'+arm+'_'+edge)
            for edge in ['lower','upper']:
                row[prefix+'_change_pp_'+edge]=100*c.number(record,'delta_probability_'+edge)
                row[prefix+'_delta_Lambda_'+edge]=record['delta_Lambda_'+edge]
        rows.append(row)
    c.require(len(rows)==160,'C1 terminal companion coverage')
    c.write('Figure_6_terminal.csv',rows)
    return rows


def main():
    s.apply();source=c.c1_rows();cells=[]
    for ri,arm in enumerate(c.ARMS):
        for ci,variant in enumerate(('V0','V1','V2')):
            psi_cap=dict(V0=.7,V1=.35,V2=0.)[variant]
            threshold=1+psi_cap/.7+(.16/(.02*20) if arm=='combined_s0' else 0)
            letter='ABCDEF'[ri*3+ci]
            for theta in c.THETA:
                r=c.unique(source,variant=variant,exposure_family='exponential',onset=100,
                           theta=theta,arm=arm,endpoint='T1000')
                c.require(all(r[k+'_lower']==r[k+'_upper'] for k in ['D_sym','X_sym','delta_Lambda']),
                          'Finite allocation not a point value')
                cells.append(dict(panel=letter,variant=variant,arm=arm,theta=theta,onset=100,
                    alpha=.7,psi_tot=.7,psi_cap=psi_cap,law='independent',exposure_family='exponential',K=0,endpoint='T1000',
                    danger=c.number(r,'D_sym_lower'),exposure=c.number(r,'X_sym_lower'),
                    net=c.number(r,'delta_Lambda_lower'),phase=r['phase_B'],
                    terminal_delay_only=r['phase_B']==r['phase_I']=='divergent',
                    threshold_theta=threshold,threshold_x=c.catpos(threshold),
                    source_csv='sc_a6/c1_profiles.csv',source_line=r['source_line']))
    fig,axes=plt.subplots(2,3,sharey='row',figsize=(s.WIDTH_MM/25.4,178/25.4),
                          gridspec_kw=dict(left=.14,right=.98,bottom=.13,top=.84,hspace=.72,wspace=.19))
    limits={};residuals=[]
    for ri,arm in enumerate(c.ARMS):
        rowcells=[r for r in cells if r['arm']==arm]
        bounds=c.set_symlog_row(list(axes[ri]),[r[k] for r in rowcells for k in ['danger','exposure','net']],
                                ticks=c.C1_HAZARD_TICKS)
        for ci,variant in enumerate(('V0','V1','V2')):
            ax=axes[ri,ci];selected=[r for r in rowcells if r['variant']==variant]
            residuals.append(c.plot_allocation(ax,selected,c.THETA,True,selected[0]['threshold_theta']))
            s.panel(ax,selected[0]['panel'],variant+': '+dict(V0='capability-linked',V1='half-linked',V2='time-linked')[variant]+'\n'+c.ARM_LABELS[arm])
            limits[selected[0]['panel']]=bounds
    fig.text(.024,.49,'Change in cumulative hazard to step 1,000',rotation=90,
             ha='center',va='center',fontsize=8)
    fig.legend(handles=s.allocation_handles(),loc='upper center',bbox_to_anchor=(.555,.987),
               ncol=3,frameon=False,fontsize=8,handlelength=1.5,columnspacing=2)
    fig.text(.55,.915,'* Terminal: delay only     |     Light rule: post-window threshold',
             ha='center',fontsize=7.5,color=s.MUTED)
    rows=c.allocation_data(cells,axes,limits)
    y_ticks_by_row=[list(axes[ri,0].get_yticks()) for ri in range(2)]
    for row in rows:
        ri=0 if row['arm']=='combined_s0' else 1
        row['axis_yticks']=';'.join(c.sci(t) for t in y_ticks_by_row[ri])
    terminal_table()
    return c.save(fig,'Figure_6',rows,dict(axis_transform='symlog_base10',linthresh=c.BAR_LINTHRESH,
                  shared_y='within_pause_row',y_ticks_by_row=y_ticks_by_row,
                  max_allocation_closure_error=max(residuals),
                  plotted_cells=60,terminal_companion_rows=160))


if __name__=='__main__':main()
