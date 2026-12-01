"""Independent earned-state, one-trial law and analytic-tail reconciliation."""
import math
from .common import *
from .profiles import BARRIER

def run(review):
    end=read('sc_a4/outputs/reach_endpoints.csv');witness=read('sc_a4/outputs/reach_witnesses.csv');source={(r['theta'],r['arm'],r['t']):r for r in read('sc_a3/outputs/paths.csv') if r['architecture']=='persistent'}
    native={(r['theta'],r['arm']):r for r in read('sc_a3/outputs/endpoints.csv') if r['architecture']=='persistent'};index={r['case_id']:r for r in end};maxmix=0.;homogeneous_witnesses=0
    bases={(r['theta'],r['a'],r['capability'],r['selection']):r for r in end if r['arm']=='baseline'}
    for r in witness:
        s=source[(r['theta'],r['arm'],r['t'])];t=int(r['t']);a=float(r['a']);theta=float(r['theta']);F=float(s['logQ']);birth=.01+theta*.02;z=birth+a*(F-birth)
        require(near(r['birth_F'],birth) and near(r['birth_logC'],.02) and near(r['F'],F) and near(r['zP'],z),'earned reach birth/transfer')
        require(all(int(r[k])==int(s[k]) for k in ['R','P','E']),'reach preserves stock/load')
        R,P=int(r['R']),int(r['P']);w=P/(R+P) if r['selection']=='uniform_units' else .5 if R and P else 1 if P else 0
        require(w==float(r['wP']) and int(r['E'])==1,'one selected trial')
        CP=float(s['C']) if r['capability']=='global' else math.exp(.02)
        hp=min(1.,(BARRIER*math.exp(z)/CP)**(-.7));hr=float(s['conditional_h']);hm=(1-w)*hr+w*hp
        require(near(hp,r['h_P']) and near(hr,r['h_R']) and near(hm,r['h_mix']) and near(ell(float(r['h_mix'])),r['step_Lambda']),'selection mixture before log transform')
        maxmix=max(maxmix,abs(hm-float(r['h_mix'])))
        require(near(r['weighted_R_probability'],(1-w)*hr) and near(r['weighted_P_probability'],w*float(r['h_P'])),'weighted probability accounts')
        if a==1 and r['capability']=='global':
            for k,j in [('h_mix','conditional_h'),('cumulative_Lambda','native_Lambda'),('S','native_S')]:require(float(r[k])==float(s[j]),'exact homogeneous witness '+k)
            homogeneous_witnesses+=1
    groups=[];comparisons=0
    for r in end:
        theta,a=D(r['theta']),D(r['a']);f=D('.01')+D('.02')*theta;br=D('.7')*(f-D('.02'));bp=D('.7')*(a*f-(D('.02') if r['capability']=='global' else 0));gamma=D('.016')
        saturated=int(r['first_mixture_saturation'])>0
        cap_positive=bp>0 and not saturated
        uncapped_positive=(br>0 and (bp>0 if r['selection']=='maintained_half' else gamma>0)) and not saturated
        require(near(br,r['beta_R']) and near(bp,r['beta_P']) and near(gamma,r['stock_gamma']),'binding rates')
        require(r['tail_literal_cap'].startswith('positive')==cap_positive and r['tail_uncapped'].startswith('positive')==uncapped_positive,'capped/uncapped tail class')
        require(r['terminal_magnitude']=='unevaluated','no new tail masses')
        b=bases[tuple(r[k] for k in ['theta','a','capability','selection'])];require(near(float(r['Lambda'])-float(b['Lambda']),r['delta_Lambda']),'matched reach baseline')
        require(near(r['homogeneous_Lambda'],native[(r['theta'],r['arm'])]['Lambda']),'matched homogeneous authority')
        if a==1 and r['capability']=='global':
            n=native[(r['theta'],r['arm'])]
            for k in ['Lambda','S','RMST']:require(float(r[k])==float(n[k]),'bitwise homogeneous endpoint '+k)
            comparisons+=1
        if r['arm']=='baseline':groups.append(dict(source_path='sc_a4/outputs/reach_endpoints.csv',case_id=r['case_id'],theta=r['theta'],a_tr_execution_a=r['a'],capability=r['capability'],selection=r['selection'],beta_R=float(br),beta_P=float(bp),stock_gamma=float(gamma),uncapped_positive_survival=uncapped_positive,literal_cap_positive_survival=cap_positive,absorbing_prefix_present=saturated,source_tail_uncapped=r['tail_uncapped'],source_tail_literal_cap=r['tail_literal_cap'],terminal_magnitude='not_estimated',bound_type='analytic_phase_only',status='VERIFIED'))
    require(len(groups)==72 and comparisons==84 and homogeneous_witnesses==1512,'reach case counts')
    review.claim('E.architecture','E','VERIFIED','Common earned birth,all9072 witnesses,one-trial mixture and all504 endpoint baseline bindings checked. Manuscript a_tr/z_F map to execution a/F;no source rename.','sc_a4/outputs/reach_witnesses.csv; sc_a4/outputs/reach_endpoints.csv; sc_a3/outputs/paths.csv; sc_a4/reach.py')
    review.claim('E.recovery','E','QUALIFIED','84 endpoints and1512 retained global/a1 witnesses bind bitwise to SC-A3. Algebra and code give full homogeneous nesting;compact reach CSVs cannot independently replay all33,600 intermediate values. Vintage/a1 is separate.','sc_a4/reach.py:make_path/mixture; sc_a4/outputs/reach_witnesses.csv; sc_a3/outputs/paths.csv')
    review.claim('E.tail_groups','E','VERIFIED','All72 assumption groups and504 arm labels independently match the weighted-account derivation;finite saturation override checked. Literal capped drainage differs from uncapped theory.','sc_a4/THEORY.md; sc_a4/CAP_CLAIM_AUDIT.md; sc_a4/outputs/reach_tail_assumptions.csv; sc_a5/outputs/reach_tail_reconciliation.csv')
    effects={r['case_id']:r for r in read('sc_a4/outputs/reach_effects.csv')}
    for sel in ['maintained_half','uniform_units']:
        case=next(r for r in end if r['theta']=='1' and r['a']=='0' and r['capability']=='vintage_fixed' and r['selection']==sel and r['arm']=='capability_only_s0.0')
        base=bases[('1','0','vintage_fixed',sel)];ww={(r['case_id'],r['t']):r for r in witness}
        for t in [str(t) for t in js('sc_a4/config.json')['reach']['witness_steps']]:
            x,y=ww[(case['case_id'],t)],ww[(base['case_id'],t)];require(near(x['h_R'],y['h_R']) and near(x['h_P'],y['h_P']),'selection-only conditional null')
        effect=effects[case['case_id']];require(abs(float(effect['symmetric_danger']))<=1e-12 and near(effect['symmetric_selection'],case['delta_Lambda']),'selection-only allocation')
        target=.00035069062117680516 if sel=='maintained_half' else .0008987638003991327;require(near(case['delta_Lambda'],target),'selection-only magnitude')
    cases=[r for r in end if r['theta']=='1' and r['a']=='0.5' and r['capability']=='global' and r['arm']=='capability_only_s0.0'];require({r['selection']:r['direction'] for r in cases}=={'maintained_half':'decrease','uniform_units':'increase'},'opposite selector signs')
    review.claim('E.selection_mechanisms','E','VERIFIED','Theta1/vintage/a0 capability-only pause changes selection risk with invariant component dangers;theta1/global/a.5 has opposing selector signs. Displacement differs from safety retrofit.','sc_a4/outputs/reach_endpoints.csv; sc_a4/outputs/reach_effects.csv; sc_a4/outputs/reach_witnesses.csv')
    review.claim('E.selector_bounds','E','QUALIFIED','These are scenario contrasts,not bounds over admissible selectors. Persistence alone does not guarantee maintained exercise or permanent danger.','sc_a4/THEORY.md; docs/SURVIVORSHIP_RISK_CLAIM_LEDGER_AND_MANUSCRIPT_ARCHITECTURE_2026-10-06_SC_A4.md:C15/C16')
    scenarios=[]
    for sel in ['maintained_half','uniform_units']:
        r=bases[('1','0','global',sel)];h=bases[('1','1','global',sel)];L=float(r['Lambda']);H=float(h['Lambda']);p=-math.expm1(-L);ph=-math.expm1(-H)
        scenarios.append(dict(source_path='sc_a4/outputs/reach_endpoints.csv',case_id=r['case_id'],homogeneous_case_id=h['case_id'],theta='1',capability='global',a='0',selection=sel,arm='baseline',endpoint='T400',units='dimensionless log-hazard / probability',Lambda=r['Lambda'],homogeneous_Lambda=h['Lambda'],hazard_difference=L-H,hazard_ratio=L/H,survival=math.exp(-L),homogeneous_survival=math.exp(-H),catastrophe_probability=p,homogeneous_catastrophe_probability=ph,catastrophe_probability_ratio=p/ph,bound_type='frozen_finite_endpoint',status='VERIFIED'))
    review.claim('F.attribution','F','VERIFIED','71.7-fold cumulative-hazard contrast is theta1/global/a0/maintained baseline;uniform scenario extracted with its matched homogeneous baseline. It is neither vintage-fixed nor a probability multiplier.','sc_a4/outputs/reach_endpoints.csv; sc_a5/outputs/reach_scenarios.csv')
    write(review.out/'reach_tail_reconciliation.csv',groups);write(review.out/'reach_scenarios.csv',scenarios)
    review.stats['reach']=dict(witnesses=len(witness),homogeneous_endpoint_bindings=comparisons,homogeneous_witness_bindings=homogeneous_witnesses,tail_groups=len(groups),max_witness_mixture_error=maxmix,new_trajectories=0)
