"""Regime cells are rendered as vector rectangles on a shared diverging scale."""
from matplotlib.colors import LinearSegmentedColormap, SymLogNorm
from matplotlib.cm import ScalarMappable
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
from . import common as c, style as s


def selected():
    return [r for r in c.read('sc_a6/b1_comparisons.csv') if r['endpoint']=='terminal'
            and c.number(r,'g_low')==.01 and c.number(r,'g_high')==.03]


def scale():
    values=[100*c.mid(r,'delta_probability') for r in selected()
            if r['sign'] not in ['null','unresolved']
            and not (r['phase_B']==r['phase_I']=='divergent')]
    limit=100.
    c.require(max(abs(v) for v in values)<=limit, 'Map value exceeds colour scale')
    cmap=LinearSegmentedColormap.from_list('manuscript_teal_white_red',
          [s.STYLES['perfect_common'][0],s.WHITE,s.STYLES['independent'][0]])
    return cmap,SymLogNorm(c.MAP_LINTHRESH, linscale=1, vmin=-limit,vmax=limit,base=10),limit


def draw(ax, alpha, law, panel, annotation_fontsize=6.5):
    cmap,norm,limit=scale();rows=[]
    for j,psi in enumerate(c.PSI):
        star07=1. if law=='perfect_common' else 1+psi/.7
        star15=1. if law=='perfect_common' else 1+psi/1.5
        for i,theta in enumerate(c.THETA):
            r=c.unique(selected(),alpha=alpha,law=law,theta=theta,psi=psi)
            value=100*c.mid(r,'delta_probability')
            both=r['phase_B']==r['phase_I']=='divergent'
            null=r['sign'] in ['null','unresolved']
            masked=both or null
            face=s.RULE if masked else cmap(norm(value))
            ax.add_patch(Rectangle((i-.5,j-.5),1,1,facecolor=face,
                         edgecolor=s.MUTED if masked else s.WHITE,linewidth=.35,
                         hatch='////' if masked else None))
            text='both\ndivergent' if both else 'null' if null else c.compact(value)
            text_color=s.INK if masked or .18<norm(value)<.82 else s.WHITE
            ax.text(i,j,text,ha='center',va='center',fontsize=5.5 if both else annotation_fontsize,
                    color=text_color)
            rows.append(dict(panel=panel,mark='regime_cell',law=law,alpha=alpha,theta=theta,psi=psi,
                g_baseline=.01,g_comparison=.03,endpoint='terminal',
                plotted_value='' if masked else value,units='percentage_points',
                delta_probability_pp_lower=100*c.number(r,'delta_probability_lower'),
                delta_probability_pp_upper=100*c.number(r,'delta_probability_upper'),
                probability_baseline_pp_lower=100*c.number(r,'probability_B_lower'),
                probability_baseline_pp_upper=100*c.number(r,'probability_B_upper'),
                probability_comparison_pp_lower=100*c.number(r,'probability_I_lower'),
                probability_comparison_pp_upper=100*c.number(r,'probability_I_upper'),
                sign=r['sign'],phase_B=r['phase_B'],phase_I=r['phase_I'],
                hatch=masked,annotation=text.replace('\n',' '),
                axis_transform='categorical_theta_and_psi',axis_linthresh='',
                colour_transform='symlog_base10',colour_linthresh_pp=c.MAP_LINTHRESH,
                colour_vmin_pp=-limit,colour_vmax_pp=limit,
                theta_star_alpha07=star07,theta_star_alpha15=star15,
                threshold_x_alpha07=c.catpos(star07),threshold_x_alpha15=c.catpos(star15),
                declining_common_threshold=1 if law=='declining_half' else '',
                source_csv='sc_a6/b1_comparisons.csv',source_line=r['source_line']))
        ax.plot([c.catpos(star07)]*2,[j-.46,j-.14],color=s.INK,linestyle='-',linewidth=1.25)
        ax.plot([c.catpos(star15)]*2,[j+.14,j+.46],color=s.INK,linestyle='--',linewidth=1.25)
        if law=='declining_half' and psi>0:
            for low,high in [(j-.46,j-.14),(j+.14,j+.46)]:
                ax.plot([c.catpos(1.)]*2,[low,high],color=s.MUTED,linestyle=':',linewidth=.7)
    ax.set_xlim(-.5,9.5);ax.set_ylim(-.5,2.5)
    ax.set_xticks(range(10),[c.sci(t) for t in c.THETA])
    ax.set_yticks(range(3),[c.sci(p) for p in c.PSI])
    ax.tick_params(width=.7,length=3,colors=s.MUTED)
    ax.set_xlabel('Safety elasticity, \u03b8');ax.set_ylabel('Exposure coupling, \u03c8')
    for spine in ax.spines.values():
        spine.set_color(s.MUTED);spine.set_linewidth(.7)
    return rows


def legend(fig, y=.987, declining=False):
    handles=[Line2D([],[],color=s.INK,linestyle='-',linewidth=1.25,label='\u03b8*, \u03b1 = 0.7'),
             Line2D([],[],color=s.INK,linestyle='--',linewidth=1.25,label='\u03b8*, \u03b1 = 1.5')]
    if declining:
        handles.append(Line2D([],[],color=s.MUTED,linestyle=':',linewidth=.7,
                              label='Declining: common-account \u03b8* = 1'))
    fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.54,y),
               ncol=2 if declining else 2,frameon=False,fontsize=7.5,handlelength=2.5)


def colorbar(fig, rect):
    cmap,norm,limit=scale()
    ax=fig.add_axes(rect)
    ticks=[-100,-10,-1,-.05,0,.05,1,10,100]
    bar=fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),cax=ax,orientation='horizontal',
                     ticks=ticks)
    bar.ax.set_xticklabels([c.sci(v) for v in ticks])
    bar.ax.minorticks_off();bar.ax.tick_params(labelsize=7,length=2,width=.7,colors=s.MUTED)
    bar.set_label('Change in terminal catastrophe probability (percentage points)',fontsize=8,labelpad=3)
    bar.outline.set_edgecolor(s.MUTED);bar.outline.set_linewidth(.6)
    if bar.solids is not None:
        bar.solids.set_rasterized(False)
    return dict(transform='symlog_base10',linthresh_pp=c.MAP_LINTHRESH,
                vmin_pp=-limit,vmax_pp=limit,ticks_pp=ticks,neutral=s.WHITE,
                decrease=s.STYLES['perfect_common'][0],increase=s.STYLES['independent'][0])
