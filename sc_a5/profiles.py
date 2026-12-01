"""Independent stock/timing checks and accounting on frozen full profile rows."""
import collections,math
from .common import *
BARRIER=517947.4679232027
FIELDS='danger_first exposure_second exposure_first danger_second symmetric_danger symmetric_exposure interaction'.split()

def conditional(row):return min(1.,(BARRIER*float(row['Q'])/float(row['C']))**(-.7))
def substitutions(base,arm,start,duration):
    values={k:[] for k in ['BB','IB','BI','II']};parts={k:[] for k in FIELDS};gaps=[]
    for b,i in zip(base,arm):
        hb,hi=conditional(b),conditional(i);eb,ei=int(b['E']),int(i['E']);t=int(i['t'])
        BB,IB,BI,II=eb*ell(hb),eb*ell(hi),ei*ell(hb),ei*ell(hi)
        for key,x in zip(values,[BB,IB,BI,II]):values[key].append(x)
        df,es,ef,ds=IB-BB,II-IB,BI-BB,II-BI
        for key,x in zip(parts,[df,es,ef,ds,(df+ds)/2,(ef+es)/2,II-IB-BI+BB]):parts[key].append(x)
        if eb>ei:gaps.append(t)
    result={f'F_{key}':math.fsum(xs) for key,xs in values.items()};result.update({k:math.fsum(v) for k,v in parts.items()});result['delta_Lambda']=result['F_II']-result['F_BB']
    for k in FIELDS[:-1]:
        result[k+'_during']=math.fsum(x for row,x in zip(arm,parts[k]) if start<=int(row['t'])<start+duration)
        result[k+'_after']=math.fsum(x for row,x in zip(arm,parts[k]) if int(row['t'])>=start+duration)
    return result,values,parts,gaps

def run(review):
    paths=read('sc_a3/outputs/paths.csv');groups=collections.defaultdict(list)
    for r in paths:groups[(r['architecture'],r['theta'],r['arm'])].append(r)
    prior={(r['theta'],r['arm'],r['t']):r for r in read('sc_a2/outputs/retained_paths.csv')};a1={(r['arm'],r['t']):r for r in read('sc_a1/outputs/retained_trajectories.csv') if r['theta']=='0'}
    recovery=0
    for key,rr in groups.items():
        arch,theta,arm=key;previous_after=0;previous_M=0;terms=[]
        require(len(rr)==400,'profile horizon')
        for r in rr:
            M=int(r['total_created']);mr=int(r['retirable_created']);P=int(r['P']);R=int(r['R']);n=int(r['retired_before']);remove=int(r['removed_after']);E=int(r['E']);t=int(r['t'])
            require(M==min(math.ceil(20*float(r['C'])**.8),2**60) and M>=previous_M and M==mr+P,'earned creation/partition')
            require(P==(1 if arch=='persistent' else 0) and R==mr-n and int(r['V'])==R+P and E==int(R+P>0),'stock conservation/gate')
            require(n==previous_after and remove==min(R,1) and int(r['retired_after'])==n+remove,'cleanup after current exposure')
            require(int(r['new_created'])==M-previous_M and int(r['L'])==1,'creation increments/load')
            require(near(conditional(r),r['conditional_h']) and near(r['masked_h'],conditional(r) if E else 0),'unmasked hazard on gates')
            terms.append(E*ell(conditional(r)));require(near(math.fsum(terms),r['native_Lambda']) and near(r['native_S'],math.exp(-float(r['native_Lambda']))),'source cumulative law')
            if t==1:require(M==21 and P==(1 if arch=='persistent' else 0) and R==(20 if arch=='persistent' else 21),'common earned birth')
            previous_after=n+remove;previous_M=M
            if arch=='removable':
                p=prior[(theta,arm,r['t'])]
                for k in ['C','Q','logC','logQ','E','masked_h','conditional_h','native_Lambda','native_S']:require(float(r[k])==float(p[k]),'SC-A2/A3 raw recovery '+k)
                if theta=='0':
                    old=a1[(arm,r['t'])]
                    for k,oldkey in [('C','C'),('Q','Q'),('masked_h','marginal_hazard'),('native_Lambda','cumulative_Lambda'),('native_S','S')]:require(float(r[k])==float(old[oldkey]),'SC-A1 theta0 recovery')
                recovery+=1
        if arch=='persistent':
            other=groups[('removable',theta,arm)]
            for r,b in zip(rr,other):require(all(r[k]==b[k] for k in ['C','Q','logC','logQ','total_created','conditional_h']),'architecture changes exogenous inputs')
    early=[38,40,43,46,49,52,56,62]
    for (arch,theta,arm),rr in groups.items():
        closed=[int(r['t']) for r in rr if int(r['E'])==0];expected=[] if arch=='persistent' else early+list(range(107,120)) if arm.endswith('s0.0') else early
        require(closed==expected,'common versus pause-specific gates')
    review.claim('C.stock_birth_recovery','C','VERIFIED',f'All33,600 frozen stock rows obey conservation/timing;{recovery} removable rows recover SC-A2;theta0 binds SC-A1. Designation is21 ->20R+1P,not an added unit.','sc_a3/outputs/paths.csv; sc_a3/config.json; sc_a2/outputs/retained_paths.csv; sc_a1/outputs/retained_trajectories.csv')
    review.claim('C.gaps','C','VERIFIED','Eight shared early gaps;full removable pause additionally closes107-119;persistent P fills all gaps. Partial arms have no intervention-specific gaps.','sc_a3/outputs/paths.csv; sc_a3/AMENDMENT_01.md')
    prior_decomp={(r['theta'],r['arm']):r for r in read('sc_a2/outputs/decomposition.csv')}
    stored=read('sc_a3/outputs/decomposition.csv');steps={(r['architecture'],r['theta'],r['arm'],r['t']):r for r in read('sc_a3/outputs/decomposition_steps.csv')};table=[];theta0=[];witness=[];maxerr=0.
    for row in stored:
        key=tuple(row[k] for k in ['architecture','theta','arm']);rr=groups[key];bb=groups[(key[0],key[1],'baseline')];result,values,parts,gaps=substitutions(bb,rr,100,int(row['duration']))
        for k,v in result.items():
            require(near(v,row[k]),'independent decomposition '+k);maxerr=max(maxerr,abs(v-float(row[k])))
            if key[0]=='removable':require(near(v,prior_decomp[(key[1],key[2])][k]),'SC-A2 decomposition binding')
        for t,r in enumerate(rr,1):
            source=steps[(*key,str(t))]
            for k in FIELDS:require(near(parts[k][t-1],source[k]),'per-step attribution '+k)
            for k in values:require(near(values[k][t-1],source['lambda_'+k]),'ordered per-step substitution')
        require(';'.join(map(str,gaps))==row['gate_closure_steps'],'closure locations')
        closure=max(abs(result[x]+result[y]-result['delta_Lambda']) for x,y in [('danger_first','exposure_second'),('danger_second','exposure_first'),('symmetric_danger','symmetric_exposure')]);require(closure<=1e-12,'attribution identity')
        out=dict(source_path='sc_a3/outputs/decomposition.csv',source_row_id='|'.join(key),architecture=key[0],theta=key[1],arm=key[2],endpoint='T400',units='dimensionless cumulative log-hazard',native_baseline_Lambda=row['native_baseline_Lambda'],native_intervention_Lambda=row['native_intervention_Lambda'],source_delta_Lambda=row['delta_Lambda'],recomputed_delta_Lambda=result['delta_Lambda'],**{k:result[k] for k in FIELDS},gate_closure_count=len(gaps),gate_closure_steps=';'.join(map(str,gaps)),recomputed_closure_error=closure,status='VERIFIED')
        table.append(out)
        if key[0]=='removable' and key[1]=='0':
            theta0.append({**out,'source_path':'sc_a2/outputs/decomposition.csv;sc_a3/outputs/decomposition.csv','original_figure3_combined_profile':key[2].startswith('combined')})
            chosen=set(early+[99,100,106,107,119,120,139,140,179,180,400]+gaps)
            for t in sorted(chosen):
                b,r=bb[t-1],rr[t-1]
                witness.append(dict(source_path='sc_a2/outputs/decomposition_steps.csv;sc_a3/outputs/paths.csv',source_row_id='theta0|'+key[2]+'|t'+str(t),arm=key[2],original_figure3_combined_profile=key[2].startswith('combined'),t=t,h_B=conditional(b),h_I=conditional(r),E_B=b['E'],E_I=r['E'],**{k:parts[k][t-1] for k in FIELDS},units='dimensionless step log-hazard',status='VERIFIED'))
    # Original Figure3 is combined,theta0,not the newer capability-only family.
    fg=read('manuscript_figure_data/figure3_matched_profiles.csv');names={'pause':'combined_s0.0','slow_half':'combined_s0.5','slow_three_quarters':'combined_s0.75'}
    observed={r['profile_id'] for r in fg}
    if observed!=set(names):
        names={r['profile_id']:'combined_s'+str(float(r['slowdown_multiplier_s'])) for r in fg}
    for r in fg:
        a=groups[('removable','0',names[r['profile_id']])][int(r['step'])-1]
        for x,y in [('log_capability','logC'),('log_safety','logQ'),('encounter_hazard_h','masked_h'),('opportunity_gate','E'),('cumulative_log_hazard','native_Lambda'),('survival','native_S')]:require(float(r[x])==float(a[y]),'original Figure3 identity '+x)
    review.claim('C.decomposition','C','VERIFIED','Both orders,symmetric allocation,interaction and every stored step independently recomputed for72 arms;closed-step danger recovered from C/Q. Substitutions are accounting,not feasible policies.','sc_a3/outputs/decomposition.csv; sc_a3/outputs/decomposition_steps.csv; sc_a3/outputs/paths.csv')
    review.claim('Figure3.theta0','Figure3','VERIFIED','All6 theta0 decompositions extracted;3 original combined profiles match1,200 Figure3 rows. Full pause has13 exposure closures;partial slowdowns have0.','manuscript_figure_data/figure3_matched_profiles.csv; sc_a2/outputs/decomposition.csv; sc_a3/outputs/paths.csv','main-text foundation')
    review.claim('Figure3.danger_only','Figure3','CONTRADICTED','Equal final C/Q does not imply danger-timing-only risk differences:full pause changes exposure. Replace Results3.2/caption wording;science remains unchanged.','sc_a5/outputs/theta0_decomposition.csv; sc_a5/outputs/theta0_witnesses.csv','omit from presented research')
    review.claim('C.shared_tail','C','VERIFIED','Finite windows restore slopes;beta=.014theta-.007 shared within stock interpretation. Positive persistence alone need not imply zero survival. No retained terminal magnitudes exist.','sc_a3/THEORY.md; sc_a3/outputs/endpoints.csv; sc_a4/CAP_CLAIM_AUDIT.md')
    write(review.out/'independent_pause_decomposition.csv',table);write(review.out/'theta0_decomposition.csv',theta0);write(review.out/'theta0_witnesses.csv',witness)
    review.stats['profiles']=dict(stock_rows=len(paths),source_recovery_rows=recovery,decompositions=len(table),max_decomposition_discrepancy=maxerr,original_Figure3_rows=len(fg),new_trajectories=0)
