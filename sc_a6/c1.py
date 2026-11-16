"""Capability-level, split and time-only exposure under prescribed restraint."""
from itertools import product
from .core import *


def settings():
    return [(v,p,.7,0) for v,ps in [('V0',[0,.35,.7]),('V1',[.35,.7]),('V2',[.35,.7])] for p in ps]+[('V0',.7,.7,1000),('V0',.7,1.5,0)]


def exposure_parameters(variant,psi):
    return (psi,0.) if variant=='V0' else (psi/2,psi*.02/2) if variant=='V1' else (0.,psi*.02)


def ratios(b,i,t):
    return float(i['lam'][t-1]/b['lam'][t-1])


def run():
    rows=[]; delays=[]; figure=[]
    for (variant,ptot,alpha,K),onset,theta,law in product(settings(),[100,200],CFG['theta_b1_c1'],CFG['laws']):
        psi,eta=exposure_parameters(variant,ptot)
        b=path(alpha,theta,psi,law,eta=eta,K=K)
        for arm,s,dur,combined in arms():
            i=b if arm=='baseline' else path(alpha,theta,psi,law,onset=onset,s=s,duration=dur,combined=combined,eta=eta,K=K)
            meta=dict(variant=variant,exposure_family='bounded' if K else 'exponential',K=K,
                psi_tot=ptot,psi=psi,eta_aut=eta,alpha=alpha,onset=onset,theta=theta,law=law,
                arm=arm,slowdown=s,duration=dur,combined=combined,phase_B=b['phase'],phase_I=i['phase'])
            require(b['phase']==i['phase'],'C1 finite-window phase invariance')
            post=onset+dur+1 if dur else onset+1
            logh=alpha*((theta-1)*.02*(1-s)*dur-(.16 if combined else 0))
            loge=-psi*.02*(1-s)*dur
            # P4--P6 pure exponential small-hazard prediction, independently of ceil/H.
            predicted_logratio=logh if law=='perfect_common' else logh+loge
            for ep in ['T400','T1000','destination','terminal']:
                TB,BB=(1000,terminal(b,law=law)) if ep=='terminal' else endpoint(b,ep)
                TI,II=(1000,terminal(i,law=law)) if ep=='terminal' else endpoint(i,ep)
                ident=arm=='baseline' or (ep!='destination' and law=='perfect_common' and theta==1 and not combined)
                allocation=dict(D_sym_lower=0.,D_sym_upper=0.,X_sym_lower=0.,X_sym_upper=0.,allocation_status='exact_identity') if arm=='baseline' else allocations(b,i,law,ep)
                row=dict(**meta,endpoint=ep,T_B=TB,T_I=TI,**compare(BB,II,ident),**allocation,
                    post_window_step=post,post_window_hazard_ratio=ratios(b,i,post),T1000_hazard_ratio=ratios(b,i,1000),
                    predicted_post_log_danger_ratio=logh,predicted_post_log_exposure_ratio=loge,
                    predicted_asymptotic_log_hazard_ratio=predicted_logratio,
                    endpoint_sign_differs_post_window=False,
                    terminal_differs_T400=False,terminal_differs_T1000=False,terminal_differs_destination=False)
                rows.append(row)
            last=rows[-4:]; signs={r['endpoint']:r['sign'] for r in last}
            post_sign=label(ratios(b,i,1000)-1,1,ratios(b,i,1000))
            for row in last:
                row.update(endpoint_sign_differs_post_window=row['sign']!=post_sign,
                    terminal_differs_T400=signs['terminal']!=signs['T400'],
                    terminal_differs_T1000=signs['terminal']!=signs['T1000'],
                    terminal_differs_destination=signs['terminal']!=signs['destination'])
            if dur and b['phase']=='divergent':
                bd=path(alpha,theta,psi,law,eta=eta,K=K,T=5000)
                id_=path(alpha,theta,psi,law,onset=onset,s=s,duration=dur,combined=combined,eta=eta,K=K,T=5000)
                delays.extend(delay(bd,id_,meta,5000))
            if ptot==.7 and alpha==.7 and not K and s==0 and dur==20:
                for row in last:
                    figure.append({k:v for k,v in row.items() if k not in ['endpoint_sign_differs_post_window']})
    write('c1_profiles.csv',rows);write('c1_delay.csv',delays);write('c1_figure_data.csv',figure)
    return dict(path_rows=len(rows)//4,profile_endpoint_rows=len(rows),delay_rows=len(delays),figure_rows=len(figure),
        phase_changes=0,delay_censored_rows=sum(r['status']!='observed' for r in delays))
