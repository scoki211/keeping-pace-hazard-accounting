"""Bound native t90 accounting using frozen sums and analytic inequalities only."""
import math
from .common import *

def account_bound(K,g,dep,cut,Emin):
    beta=D('.021')+D('.35')*D(g);hs=geometric(beta,cut)
    uh=0 if dep=='perfect_common' else .5*geometric(beta+D('.01'),cut) if dep=='declining_half' else (1 if dep=='independent' else .5)*hs
    # For t>cut, E(t)>=Emin and <=K. Both probability accounts stay nonnegative.
    low=(hs+(Emin-1)*uh)*(1-1e-12)
    high=(hs+(K-1)*uh)/(1-.0001*math.exp(-float(beta)*cut))*(1+1e-12)
    return low,high

def run(review):
    bounds=[r for r in read('sc_a4/outputs/logistic_bounds.csv') if r['prefix_T']=='1000'];witness=read('sc_a4/outputs/logistic_witnesses.csv');out=[]
    for r in bounds:
        K=int(r['K']);g=r['g'];dep=r['dependence'];cross,n=cutoff(K,g);Ecut=logistic_count(K,g,n);postlo,posthi=account_bound(K,g,dep,n,Ecut)
        lo,hi=float(r['Lambda_infinity_lower']),float(r['Lambda_infinity_upper']);prelo=max(0,lo-posthi);prehi=min(hi,hi-postlo)
        anchors={int(w['t']):w for w in witness if w['case_id']==r['case_id']};exact=anchors.get(n)
        # Saved monotonic cumulative sums restrict the cutoff interval without creating steps.
        before=[w for t,w in anchors.items() if t<n];after=[w for t,w in anchors.items() if t>n]
        pad=1e-12*max(1.,hi)
        if before:prelo=max(prelo,max(float(w['cumulative_Lambda']) for w in before)-pad)
        if after:prehi=min(prehi,min(float(w['cumulative_Lambda']) for w in after)+pad)
        if exact:prelo=max(prelo,float(exact['cumulative_Lambda'])-pad);prehi=min(prehi,float(exact['cumulative_Lambda'])+pad)
        require(prelo<=prehi and 0<postlo<=posthi and 0<lo<=hi,'cutoff interval consistency')
        fractionlo=max(0.,prelo/hi,1-posthi/lo);fractionhi=min(1.,prehi/lo,1-postlo/hi)
        out.append(dict(source_path='sc_a4/outputs/logistic_bounds.csv;sc_a4/outputs/logistic_witnesses.csv',case_id=r['case_id'],K=K,g=g,dependence=dep,endpoint='terminal_split_at_native_t90',units='modeled steps / dimensionless cumulative log-hazard',real_t90=cross,integer_cutoff=n,crossing_trial_included=True,real_exposure_at_cutoff=str(real_logistic(K,g,n)),integer_exposure_at_cutoff=Ecut,saved_prefix_steps=1000,cutoff_beyond_prefix=n>1000,exact_cutoff_cumulative_present=exact is not None,pre_Lambda_exact=exact['cumulative_Lambda'] if exact else '',pre_Lambda_lower=prelo,pre_Lambda_upper=prehi,post_Lambda_lower=postlo,post_Lambda_upper=posthi,terminal_Lambda_source_lower=r['Lambda_infinity_lower'],terminal_Lambda_source_upper=r['Lambda_infinity_upper'],pre_fraction_lower=fractionlo,pre_fraction_upper=fractionhi,bound_type='monotone_logistic_H_geometric_inequality_numeric_padding_not_interval_certificate',status='QUALIFIED_BOUNDED_NO_EXACT_CUTOFF_ROW'))
    pairs=[]
    for K in [100,1000,10000]:
        for dep in ['independent','fixed_half','perfect_common','declining_half']:
            rr=sorted([r for r in out if r['K']==K and r['dependence']==dep],key=lambda r:float(r['g']))
            for low,high in zip(rr,rr[1:]):
                dlo=float(high['terminal_Lambda_source_lower'])-float(low['terminal_Lambda_source_upper']);dhi=float(high['terminal_Lambda_source_upper'])-float(low['terminal_Lambda_source_lower'])
                plo=high['pre_Lambda_lower']-low['pre_Lambda_upper'];phi=high['pre_Lambda_upper']-low['pre_Lambda_lower'];rlo=high['post_Lambda_lower']-low['post_Lambda_upper'];rhi=high['post_Lambda_upper']-low['post_Lambda_lower']
                # Exact quantities obey delta_total=delta_pre+delta_post; intervals are correlated.
                require(max(dlo,plo+rlo)<=min(dhi,phi+rhi)+1e-12,'correct propagated accounting overlap')
                sign=lambda a,b:'increase' if a>0 else 'decrease' if b<0 else 'unresolved'
                pre_direction=sign(plo,phi);terminal_direction=sign(dlo,dhi)
                pairs.append(dict(source_path='sc_a5/outputs/logistic_cutoff_accounting.csv',case_low=low['case_id'],case_high=high['case_id'],K=K,dependence=dep,g_low=low['g'],g_high=high['g'],cutoff_low=low['integer_cutoff'],cutoff_high=high['integer_cutoff'],endpoint='terminal_native_unequal_cutoff_accounting',units='dimensionless cumulative log-hazard',delta_pre_lower=plo,delta_pre_upper=phi,delta_post_lower=rlo,delta_post_upper=rhi,delta_terminal_lower=dlo,delta_terminal_upper=dhi,propagated_sum_lower=plo+rlo,propagated_sum_upper=phi+rhi,pre_direction=pre_direction,post_direction=sign(rlo,rhi),terminal_direction=terminal_direction,pre_has_terminal_direction=pre_direction==terminal_direction,bound_type='interval_subtraction_with_correlated_accounts_no_point_estimate',status='QUALIFIED_NATIVE_UNEQUAL_TIMES'))
    require(len(out)==36 and len(pairs)==24,'cutoff scopes')
    review.claim('Growth.phase','Growth','QUALIFIED','All36 native t90 cutoffs bounded analytically;no exact cutoff sums are saved. Four K10000/g.01 cutoffs exceed1000. Native pre/post comparison is unequal-time accounting,not causal timing attribution.','sc_a4/THEORY.md; sc_a4/outputs/logistic_bounds.csv; sc_a5/outputs/logistic_cutoff_accounting.csv; sc_a5/outputs/logistic_adjacent_cutoff_differences.csv')
    write(review.out/'logistic_cutoff_accounting.csv',out);write(review.out/'logistic_adjacent_cutoff_differences.csv',pairs)
    review.stats['cutoffs']=dict(paths=36,pairs=24,beyond_prefix_rows=sum(r['cutoff_beyond_prefix'] for r in out),exact_cutoff_rows=sum(r['exact_cutoff_cumulative_present'] for r in out),minimum_pre_fraction_lower=min(r['pre_fraction_lower'] for r in out),pre_difference_agrees_with_terminal_count=sum(r['pre_has_terminal_direction'] for r in pairs),new_trajectories=0)
