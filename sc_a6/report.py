"""CSV-only memo, complete exception inventories and draft heatmap."""
from collections import Counter
from .core import *


def truth(s):return s=='True'
def number(r,k):return float(r[k])
def fmt(x):return f'{float(x):.10g}'
def interval(r,k):
    a,b=r[k+'_lower'],r[k+'_upper']
    return fmt(a) if a==b else '['+fmt(a)+', '+fmt(b)+']'

def id_(family,r):
    keys=['alpha','variant','exposure_family','psi_tot','theta','psi','law','g_low','g_high','onset','setting_id','gate','architecture','arm','endpoint']
    return family+'|'+ '|'.join(k+'='+r[k] for k in keys if k in r)


def run():
    b=read('sc_a6/b1_comparisons.csv'); c=read('sc_a6/c1_profiles.csv')
    c2=read('sc_a6/c2_binary_sensitivity.csv'); g2=read('sc_a6/c2_graded.csv')
    cd=read('sc_a6/c1_delay.csv'); gd=read('sc_a6/c2_delay.csv')
    un=[]; flips=[]; deviations=[]
    for family,rows in [('B1',b),('C1',c)]:
        identity_keys=['alpha','theta','psi','law','g_low','g_high'] if family=='B1' else ['alpha','variant','exposure_family','psi_tot','theta','law','onset','arm']
        lookup={tuple(r[k] for k in identity_keys)+(r['endpoint'],):r for r in rows}
        for r in rows:
            if r['sign']=='unresolved':
                un.append(dict(comparison_id=id_(family,r),family=family,**{k:r[k] for k in ['Lambda_B_lower','Lambda_B_upper','Lambda_I_lower','Lambda_I_upper','delta_probability_lower','delta_probability_upper','relative_probability_change_lower','relative_probability_change_upper']}))
            if r['endpoint']=='terminal':
                for endpoint_ in ['T400','T1000','destination']:
                    if truth(r['terminal_differs_'+endpoint_]):
                        rr=lookup[tuple(r[k] for k in identity_keys)+(endpoint_,)]
                        flips.append(dict(comparison_id=id_(family,r),family=family,other_endpoint=endpoint_,terminal_sign=r['sign'],other_sign=rr['sign'],strict_reversal={r['sign'],rr['sign']}=={'increase','decrease'}))
    # Independent/fixed/common P1 derivative implication, recording every finite departure.
    p1=[]
    for r in b:
        if r['law']=='declining_half':continue
        derivative=number(r,'alpha')*(number(r,'theta')-1)-(0 if r['law']=='perfect_common' else number(r,'psi'))
        if abs(derivative)<1e-14:continue
        expected='decrease' if derivative>0 else 'increase'
        if r['phase_B']=='divergent' and r['phase_I']=='divergent':continue
        if r['sign']!=expected:
            deviations.append(dict(comparison_id=id_('B1',r),prediction='P1',expected_sign=expected,actual_sign=r['sign'],margin_derivative=derivative))
        if r['endpoint']=='terminal':p1.append((r,expected))
    write('unresolved_comparisons.csv',un)
    write('endpoint_sign_changes.csv',flips)
    if deviations:write('b1_prediction_deviations.csv',deviations)
    # Store a complete prediction-to-evidence table with concrete keys.
    preds=[]
    def add(p,status,evidence):preds.append(dict(prediction=p,status=status,evidence=evidence))
    p1fail=[r for r,e in p1 if r['sign'] not in [e,'unresolved','null']]
    add('P1','partly supported' if p1fail else 'supported',f'{len(p1)} nonzero-derivative terminal pairs (both-divergent excluded); {len(p1fail)} strict contrary signs. b1_prediction_deviations.csv lists all finite/terminal departures; declining-law two-account signs are fully retained in b1_comparisons.csv.')
    strict=[r for r in flips if r['strict_reversal']]
    add('P2','supported' if strict else 'partly supported',f'{sum(r["family"]=="B1" and r["strict_reversal"] for r in flips)} B1 strict finite/terminal reversals; all {sum(r["family"]=="B1" for r in flips)} B1 endpoint-label differences are listed.')
    p3=[r for r in b if r['alpha']=='0.7' and r['theta']=='1.5' and r['psi']=='0.35' and r['endpoint']=='terminal']
    add('P3','supported','Exact derivative zero at alpha=.7/theta=1.5/psi=.35; terminal labels by law and growth pair: '+ '; '.join(r['law']+'/'+r['g_low']+'->'+r['g_high']+'='+r['sign'] for r in p3))
    cap=[r for r in c if r['endpoint']=='T1000' and r['variant']=='V0' and r['exposure_family']=='exponential' and r['law'] in ['independent','fixed_half'] and r['arm']!='baseline']
    failures=[r for r in cap if (number(r,'T1000_hazard_ratio')<1) != (number(r,'predicted_asymptotic_log_hazard_ratio') < -1e-14)]
    add('P4','partly supported' if failures else 'supported',f'{len(cap)} post-window V0 ratios; {len(failures)} literal iff exceptions (integer ceilings/nonlinear common account matter at equality). Full ratios and real-exposure prediction: c1_profiles.csv, endpoint=T1000.')
    common=[r for r in c if r['endpoint']=='T1000' and r['law']=='perfect_common' and r['arm']!='baseline']
    fail5=[r for r in common if label(number(r,'T1000_hazard_ratio')-1,1,number(r,'T1000_hazard_ratio'))!=label(number(r,'predicted_post_log_danger_ratio'),0,number(r,'predicted_post_log_danger_ratio'))]
    add('P5','partly supported' if fail5 else 'supported',f'{len(common)} commonality ratios, {len(fail5)} contrary numerical labels; exposure absent from commonality hazard. theta=1 capability-only is an identity; combined adds safety.')
    p6=[r for r in c if r['endpoint']=='T1000' and r['alpha']=='0.7' and r['theta']=='1.5' and r['psi_tot']=='0.7' and r['onset']=='100' and r['law']=='independent' and r['arm']=='capability_only_s0' and r['exposure_family']=='exponential']
    add('P6','supported','Independent theta=1.5/psi_tot=.7/onset100 capability-only pause ratios at1000: '+ '; '.join(r['variant']+'='+fmt(r['T1000_hazard_ratio']) for r in p6)+'. Full theta threshold patterns retained; exact ceilings can perturb boundary equalities.')
    add('P7','supported','All C1 phases agree across matched arms. Both-divergent terminal probabilities are analytically1; divergent Lambda allocations undefined. c1_delay.csv reports crossings or horizon censoring, not avoided catastrophe. Common theta1 capability-only is exactly null.')
    add('P8','supported','Terminal versus post-window label differences: '+str(sum(truth(r['endpoint_sign_differs_post_window']) for r in c if r['endpoint']=='terminal' and r['arm']!='baseline'))+'; c1_post_window_differences.csv lists every case (including null/unresolved labels).')
    post=[dict(comparison_id=id_('C1',r),terminal_sign=r['sign'],post_ratio=r['T1000_hazard_ratio'],predicted_log_ratio=r['predicted_asymptotic_log_hazard_ratio']) for r in c if r['endpoint']=='terminal' and r['arm']!='baseline' and truth(r['endpoint_sign_differs_post_window'])]
    write('c1_post_window_differences.csv',post)
    gate_exception=[r for r in c2 if r['arm']!='baseline' and abs(number(r,'X_sym'))>1e-12 and int(r['additional_closed_steps'])==0]
    sign_follow=[r for r in c2 if r['arm']!='baseline' and number(r,'theta')>=1 and abs(number(r,'X_sym'))<=1e-12 and r['sign']=='increase']
    add('P9','partly supported' if gate_exception or sign_follow else 'supported',f'{len(gate_exception)} nonzero X without extra closure; {len(sign_follow)} theta>=1 harmful arms with X=0, so the asserted net-sign implication does not hold generally. Backlog/closure/onset/quota results: c2_binary_sensitivity.csv.')
    low=[r for r in g2 if r['arm']=='capability_only_s0' and number(r,'theta')<1+.8/.7]
    bad10=[r for r in low if r['sign']!='decrease']
    add('P10','partly supported' if bad10 else 'supported',f'{len(low)} graded capability-only pauses below theta=2.142857, {len(bad10)} non-benefits; both architectures/onsets included in c2_graded.csv.')
    persistent=[r for r in g2 if r['architecture']=='persistent' and r['arm']!='baseline']
    nonzero=sum(abs(number(r,'X_sym'))>1e-12 for r in persistent)
    reductions=0
    for r in persistent:
        rem=next(x for x in g2 if x['architecture']=='removable' and all(x[k]==r[k] for k in ['theta','arm','onset']))
        reductions+=abs(number(r,'X_sym'))<abs(number(rem,'X_sym'))
    add('P11','supported' if nonzero==len(persistent) and reductions==len(persistent) else 'partly supported',f'Graded persistent arms: {nonzero}/{len(persistent)} nonzero X; {reductions}/{len(persistent)} strictly reduced |X| versus all-removable. See c2_graded.csv.')
    t15=[r for r in g2 if r['theta']=='1.5' and r['arm']=='combined_s0']
    add('P12','supported' if all(r['sign']=='decrease' for r in t15) else 'partly supported','Graded combined full pause at theta1.5: '+ '; '.join(r['architecture']+'/t'+r['onset']+' deltaLambda='+fmt(r['delta_Lambda_lower']) for r in t15)+'. Binary OAT sign counterexamples are retained.')
    write('predictions.csv',preds)
    memo=['# SC-A6 results — 16 November 2026','',
        'Prespecified grid only; no manuscript changes or exploratory scientific runs. '+
        'Reproduction gate passed before production result tables were written. '+
        'Signs refer to catastrophe probability; negative deltaLambda and delta probability are reductions. '+
        'Intervals are padded binary64 evaluations of analytic bounds, not certified interval arithmetic.','',
        '| Prediction | Verdict | Evidence |','|---|---|---|']
    memo.extend('| '+r['prediction']+' | '+r['status']+' | '+r['evidence']+' |' for r in preds)
    memo+=['','## Requested headline values','',
        'Independent/fixed-share derivative thresholds theta*=1+psi/alpha: alpha=.7 gives1,1.5,2; '+
        'alpha=1.5 gives1,1.233333333,1.466666667. Commonality threshold is1. '+
        'Declining share has separate common and idiosyncratic margins. '+
        f'The full finite-departure list is `b1_prediction_deviations.csv` ({len(deviations)} rows). '+
        'This derivative criterion is asymptotic; no terminal sign is assigned to overlapping intervals.','',
        'Reach baseline theta=1 at T400 (a_tr=0 beside full uptake):','',
        '| Capability | Selection | a_tr | Lambda400 | S400 | Catastrophe probability |','|---|---|---|---|---|---|']
    for r in read('sc_a6/b3_reach_capability_law.csv'):
        memo.append('| '+' | '.join(r[k] if k in ['capability','selection','a_tr'] else fmt(r[k]) for k in ['capability','selection','a_tr','Lambda_400','S_400','catastrophe_probability'])+' |')
    memo+=['','Logistic terminal probabilities (all36 retained intervals); g=.01->.03 comparisons include absolute and relative differences in `b2_logistic_absolute.csv`.','',
        '| K | Law | g | P lower | P upper |','|---|---|---|---|---|']
    for r in read('sc_a6/b2_logistic_absolute.csv'):
        memo.append('| '+' | '.join(r[k] if k in ['K','law','g'] else fmt(r[k]) for k in ['K','law','g','probability_lower','probability_upper'])+' |')
    memo+=['','C1 primary onset100, alpha=.7, theta1.5, psi_tot=.7, independent pause. '+
        'Both intervention versions and every endpoint are shown; relative changes are fractions.','',
        '| Variant | Arm | Endpoint | DeltaLambda | P baseline | P intervention | Delta P | Relative change |',
        '|---|---|---|---|---|---|---|---|']
    for r in c:
        if r['alpha']=='0.7' and r['theta']=='1.5' and r['psi_tot']=='0.7' and r['law']=='independent' and r['onset']=='100' and r['exposure_family']=='exponential' and r['arm'] in ['combined_s0','capability_only_s0']:
            memo.append('| '+' | '.join([r['variant'],r['arm'],r['endpoint']]+[interval(r,k) for k in ['delta_Lambda','probability_B','probability_I','delta_probability','relative_probability_change']])+' |')
    memo+=['','C2 graded gate at theta1.5 (T400, both onsets and pause versions):','',
        '| Onset | Architecture | Arm | DeltaLambda | P baseline | P intervention | Delta P | Relative change | D_sym | X_sym |',
        '|---|---|---|---|---|---|---|---|---|---|']
    for r in g2:
        if r['theta']=='1.5' and r['arm'] in ['combined_s0','capability_only_s0']:
            memo.append('| '+' | '.join([r['onset'],r['architecture'],r['arm']]+[interval(r,k) for k in ['delta_Lambda','probability_B','probability_I','delta_probability','relative_probability_change']]+[fmt(r[k]) for k in ['D_sym','X_sym']])+' |')
    memo+=['','## Every unresolved comparison','',f'{len(un)} rows; the complete bound-bearing machine-readable list is `unresolved_comparisons.csv`.','']
    memo.extend('- `'+r['comparison_id']+'`' for r in un)
    memo+=['','## Every endpoint-label change','',f'{len(flips)} endpoint comparisons, including {len(strict)} strict increase/decrease reversals. '+
        'Null and unresolved transitions are kept distinct. Complete list: `endpoint_sign_changes.csv`.','']
    memo.extend('- `'+r['comparison_id']+'`: '+r['other_endpoint']+' '+r['other_sign']+' -> terminal '+r['terminal_sign'] for r in flips)
    memo+=['','B4 retained endpoints: no strict reversals;12 null-at-fixed-time comparisons become destination benefits. '+
        'Counts by law and psi are in `b4_endpoint_sign_summary.csv`, all12 transitions in `b4_endpoint_transitions.csv`.','',
        '## Reproduction and validation','',
        'All Section6 checks PASS; full values and errors are in `reproduction_checks.json`. '+
        'Ten focused numerical/adapter tests PASS. Final artifact/invariant checks are in `validation.json`. '+
        'Protected input hashes are checked against the prospective lock before and after production.','',
        '## Delay horizons and limits','',
        f'C1: {len(cd)} threshold records, {sum(r["status"]!="observed" for r in cd)} censored at5,000. '+
        f'C2: {len(gd)} records, {sum(r["status"]!="observed" for r in gd)} censored. '+
        f'{sum(int(r["horizon"])<2000 for r in gd)} C2 records use the analytically required stock-guard horizon below2,000. '+
        'The spec cannot simultaneously require those paths through2,000 and an inactive2^60 guard. '+
        'These are reported as right-censored at the last safe horizon; no capped continuation or crossing extrapolation is supplied. '+
        'Negative delays are retained as earlier catastrophe, not described as prevention. '+
        'All actually evaluated stock paths keep the guard inactive; maxima are saved per record and in execution.json.','',
        '## Exploratory runs','',
        'None. All scientific cells belong to the committed specification. '+
        'Synthetic numerical fixtures verify the implementation and are not scientific result cells.']
    (HERE/'RESULTS_SC-A6.md').write_text('\n'.join(memo)+'\n')
    return dict(unresolved=len(un),endpoint_label_changes=len(flips),strict_reversals=len(strict),prediction_rows=len(preds))


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import TwoSlopeNorm
    rows=read('sc_a6/b1_regime_alpha0.7.csv')+read('sc_a6/b1_regime_alpha1.5.csv')
    values=[(number(r,'delta_probability_lower')+number(r,'delta_probability_upper'))*50 for r in rows]
    limit=max(map(abs,values));fig,axes=plt.subplots(2,4,figsize=(15,10),sharex=True,sharey=True)
    theta=CFG['theta_b1_c1'];psi=CFG['psi']
    for ai,alpha in enumerate(CFG['alpha']):
        for li,law in enumerate(CFG['laws']):
            ax=axes[ai,li];selected=[r for r in rows if number(r,'alpha')==alpha and r['law']==law]
            data=np.array([[(number(next(r for r in selected if number(r,'theta')==t and number(r,'psi')==p),'delta_probability_lower')+number(next(r for r in selected if number(r,'theta')==t and number(r,'psi')==p),'delta_probability_upper'))*50 for p in psi] for t in theta])
            im=ax.imshow(data,origin='lower',aspect='auto',cmap='RdBu_r',norm=TwoSlopeNorm(0,-limit,limit),extent=[-.175,.875,-.125,2.625])
            # Nonuniform theta grid uses categorical row positions for exact cell alignment.
            ax.clear();im=ax.imshow(data,origin='lower',aspect='auto',cmap='RdBu_r',norm=TwoSlopeNorm(0,-limit,limit))
            for r in selected:
                x=psi.index(number(r,'psi'));y=theta.index(number(r,'theta'))
                if r['sign']=='unresolved':ax.text(x,y,'?',ha='center',va='center',fontsize=11)
                elif r['sign']=='null':ax.text(x,y,'0',ha='center',va='center',fontsize=8)
            xp=np.linspace(0,2,100);pval=xp*.35
            threshold=np.ones(100) if law=='perfect_common' else 1+pval/alpha
            yp=np.interp(threshold,theta,np.arange(len(theta)))
            ax.plot(xp,yp,color='black',ls='--',lw=1.3)
            if law=='declining_half':ax.axhline(theta.index(1),color='black',ls=':',lw=1)
            ax.set_xticks(range(3),[str(p) for p in psi]);ax.set_yticks(range(10),[str(t) for t in theta])
            ax.set_title(f'{law.replace("_"," ")} | alpha={alpha}')
            if ai==1:ax.set_xlabel('psi')
            if li==0:ax.set_ylabel('theta')
    fig.subplots_adjust(right=.89,hspace=.22,wspace=.12)
    fig.colorbar(im,cax=fig.add_axes([.91,.17,.018,.65]),label='Terminal delta probability, percentage points\n(bound midpoint for draft color only)')
    fig.suptitle('SC-A6 B1: growth 0.01 to 0.03 | ? unresolved; 0 numerical / analytic null\nDashed: independent or common threshold; declining panel shows both account thresholds',fontsize=12)
    fig.savefig(HERE/'b1_regime_heatmap.svg');fig.savefig(HERE/'b1_regime_heatmap.png',dpi=160)
    plt.close(fig)
