"""The retained phase exemplar is re-rendered unchanged in its data and mark styles."""
from decimal import Decimal,localcontext
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from . import common as c, style as s


def extract():
    old=c.read('manuscript_figure_data/figure5_v2_phase_values.csv')
    bounds=c.read('sc_a2/outputs/terminal_bounds.csv');ends=c.read('sc_a2/outputs/endpoints.csv')
    rows=[]
    for r in old:
        law=r['encounter_law'];g=c.number(r,'g');endpoint=r['endpoint']
        if endpoint=='terminal':
            saved=c.unique(bounds,group='exemplar',g=g,dependence=law,prefix_T=1000)
            with localcontext() as ctx:
                ctx.prec=80
                lo=100*(Decimal(1)-Decimal(saved['S_infinity_upper']))
                hi=100*(Decimal(1)-Decimal(saved['S_infinity_lower']))
        else:
            saved=c.unique(ends,group='exemplar',g=g,dependence=law,endpoint='destination')
            lo=hi=100*(Decimal(1)-Decimal(saved['S']))
        mid=(lo+hi)/2
        c.require(abs(float(mid)-c.number(r,'probability_percent'))<=1e-12,'Phase exemplar changed')
        rows.append(dict(panel='A',law=law,g=g,endpoint=endpoint,
             plotted_value=r['probability_percent'],units='absolute_probability_percentage_points',
             probability_pp_lower=r['lower_percent'],probability_pp_upper=r['upper_percent'],
             axis_transform='log_base10',axis_linthresh='',axis_ymin=.1,axis_ymax=100,
             source_csv=r['source_csv'],source_line=saved['source_line'],source_case_id=r['case_id'],
             retained_figure_values_csv='manuscript_figure_data/figure5_v2_phase_values.csv',
             retained_figure_source_line=r['source_line']))
    return rows


def main():
    s.apply();rows=extract()
    fig=plt.figure(figsize=(s.WIDTH_MM/25.4,105/25.4));ax=fig.add_axes([.14,.17,.825,.60])
    ax.set_yscale('log');ax.set_ylim(.1,100);ax.set_yticks([.1,1,10,100],['0.1','1','10','100'])
    ax.minorticks_off();ax.set_xlim(.037,.083);ax.set_xticks([.04,.08],['0.04','0.08'])
    ax.set_xlabel('Growth rate, g');ax.set_ylabel('Catastrophe probability (%)')
    for law in ('independent','perfect_common'):
        for endpoint in ('destination','terminal'):
            selected=[r for r in rows if r['law']==law and r['endpoint']==endpoint]
            color,marker,_=s.STYLES[law]
            ax.plot([r['g'] for r in selected],[float(r['plotted_value']) for r in selected],
                color=color,marker=marker,markerfacecolor=color if endpoint=='terminal' else s.WHITE,
                markeredgewidth=1.1,linestyle='-' if endpoint=='terminal' else '--',
                linewidth=1.4,markersize=3.8 if endpoint=='terminal' else 6.2,clip_on=False)
    ax.annotate('Terminal: 100% (divergent)',(.08,100),xytext=(-7,-12),textcoords='offset points',
                ha='right',va='top',fontsize=8,color=s.STYLES['independent'][0])
    ax.legend(handles=[Line2D([],[],color=s.MUTED,marker='o',linestyle='-',label='Terminal (filled)'),
                       Line2D([],[],color=s.MUTED,marker='o',markerfacecolor=s.WHITE,
                              linestyle='--',label='Destination (hollow)')],
               loc='center left',bbox_to_anchor=(.06,.52),frameon=False,fontsize=7.5)
    s.axis(ax);s.panel(ax,'A','Terminal versus destination catastrophe probability')
    fig.legend(handles=[h for h in s.law_handles() if h.get_label() in [s.LABELS['independent'],s.LABELS['perfect_common']]],
               loc='upper center',bbox_to_anchor=(.55,.99),ncol=2,frameon=False,fontsize=8)
    return c.save(fig,'Figure_S4',rows,dict(axis_transform='log_base10',ymin=.1,ymax=100,
                retained_values_identical=True,plotted_points=8))


if __name__=='__main__':main()
