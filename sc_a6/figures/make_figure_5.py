"""Figure 5 is rendered from the retained B1/B2 and SC-A2 review outputs."""
from decimal import Decimal,localcontext
import matplotlib.pyplot as plt
from . import common as c, style as s, maps


def comparison_rows():
    result=[]
    b2=c.read('sc_a6/b2_logistic_absolute.csv')
    exp=c.read('sc_a2/outputs/terminal_bounds.csv')
    for capacity in (100,1000,10000,0):
        for law in s.LAWS:
            if capacity:
                source='sc_a6/b2_logistic_absolute.csv'
                baseline=c.unique(b2,K=capacity,g=.01,law=law)
            else:
                source='sc_a2/outputs/terminal_bounds.csv'
                baseline=c.unique(exp,group='review',g=.01,theta=1.5,psi=.7,dependence=law,prefix_T=1000)
            for g in (.01,.02,.03):
                if capacity:
                    r=c.unique(b2,K=capacity,g=g,law=law)
                    lo=100*c.number(r,'delta_probability_lower');hi=100*c.number(r,'delta_probability_upper')
                else:
                    r=c.unique(exp,group='review',g=g,theta=1.5,psi=.7,dependence=law,prefix_T=1000)
                    with localcontext() as context:
                        context.prec=80
                        lo=float(100*(Decimal(baseline['S_infinity_lower'])-Decimal(r['S_infinity_upper'])))
                        hi=float(100*(Decimal(baseline['S_infinity_upper'])-Decimal(r['S_infinity_lower'])))
                if g==.01:
                    lo=hi=0.
                result.append(dict(panel='C',mark='encounter_law_line',capacity=capacity or 'unbounded',
                    law=law,g=g,theta=1.5,psi=.7,alpha=.7,endpoint='terminal',g_baseline=.01,plotted_value=(lo+hi)/2,units='percentage_points',
                    delta_probability_pp_lower=lo,delta_probability_pp_upper=hi,
                    source_csv=source,source_line=r['source_line'],baseline_source_line=baseline['source_line'],
                    axis_transform='linear',axis_linthresh=''))
    return result


def main():
    s.apply();fig=plt.figure(figsize=(s.WIDTH_MM/25.4,178/25.4))
    rows=[];heatmaps=[]
    for rect,law,letter,title in [([.09,.66,.405,.235],'independent','A','Independent'),
                                  ([.57,.66,.405,.235],'perfect_common','B','Perfect commonality')]:
        ax=fig.add_axes(rect);heatmaps.append(ax)
        rows.extend(maps.draw(ax,.7,law,letter,annotation_fontsize=6.0));s.panel(ax,letter,title)
    maps.legend(fig);colour=maps.colorbar(fig,[.25,.545,.54,.012])
    line_rows=comparison_rows()
    facets=[]
    grid=fig.add_gridspec(1,4,left=.14,right=.965,bottom=.095,top=.335,wspace=.19)
    for i,(capacity,title) in enumerate(zip((100,1000,10000,'unbounded'),
                             ('K = 100','K = 1,000','K = 10,000','Exponential\n(unbounded)'))):
        ax=fig.add_subplot(grid[0,i],sharey=facets[0] if facets else None);facets.append(ax)
        ax.set_title(title,fontsize=8,pad=9)
        ax.set_xlim(.0085,.0315);ax.set_xticks([.01,.02,.03],['0.01','0.02','0.03'])
        ax.set_ylim(-.43,3.8);ax.set_yticks([0,1,2,3]);ax.set_xlabel('Growth rate, g')
        ax.axhline(0,color=s.MUTED,linewidth=.8)
        if i==0:
            ax.set_ylabel('Change in terminal\ncatastrophe probability\n(percentage points)')
        else:ax.tick_params(labelleft=False)
        for law in s.LAWS:
            selected=[r for r in line_rows if r['capacity']==capacity and r['law']==law]
            color,marker,line=s.STYLES[law]
            ax.plot([r['g'] for r in selected],[r['plotted_value'] for r in selected],
                    color=color,marker=marker,linestyle=line,markersize=4,linewidth=1.25)
        s.axis(ax)
    fig.text(.035,.455,'C',fontsize=10,fontweight='bold',va='bottom')
    fig.text(.14,.455,'Change with growth rate by capacity and encounter law',fontsize=8.2,va='bottom')
    fig.legend(handles=s.law_handles(),loc='upper left',bbox_to_anchor=(.13,.45),frameon=False,
               ncol=2,fontsize=8,handlelength=2.6,columnspacing=2)
    fields=list(dict.fromkeys(k for r in rows+line_rows for k in r))
    tidy=[{k:r.get(k,'') for k in fields} for r in rows+line_rows]
    fig.canvas.draw();renderer=fig.canvas.get_renderer();padding=[]
    for ax in heatmaps:
        cell_width=ax.get_window_extent(renderer).width/len(c.THETA)
        for item in ax.texts:
            if item.get_transform()==ax.transData:
                padding.append((cell_width-item.get_window_extent(renderer).width)*72/(2*fig.dpi))
    c.require(min(padding)>0, 'Heatmap text extends beyond a cell')
    return c.save(fig,'Figure_5',tidy,dict(map_scale=colour,
        comparison_axis=dict(transform='linear',ymin=-.43,ymax=3.8),
        heatmap_layout=dict(annotation_fontsize_pt=6.0,
            panels=[dict(x=ax.get_position().x0,y=ax.get_position().y0,
                         width=ax.get_position().width,height=ax.get_position().height) for ax in heatmaps],
            minimum_label_side_padding_pt=min(padding)),
        map_cells=60,comparison_points=48,bounds_drawn=False))


if __name__=='__main__':main()
