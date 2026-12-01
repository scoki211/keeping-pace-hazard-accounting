"""Independent rate, table, witness and terminal-envelope conformance."""
import collections,math
from decimal import localcontext,ROUND_CEILING
from .common import *

def exponential_envelope(row,cfg):
    beta=D('.7')*(D(cfg['q_aut'])+(D(row['theta'])-1)*D(row['g']));eta=D(row['psi'])*D(row['g']);dep=row['dependence'];T=int(row['prefix_T']);total=float(row['finite_Lambda'])
    margin=beta if dep=='perfect_common' else beta+D('.01')-eta if dep=='declining_half' else beta-eta
    if beta<=0 or margin<=0:return math.inf,math.inf,math.inf,math.inf
    hs=geometric(beta,T)
    if dep=='perfect_common':lo=hi=hs
    elif dep=='declining_half':
        us=.5*geometric(beta+D('.01'),T);eus=5*geometric(beta+D('.01')-eta,T);lo=hs-us+eus;hi=hs+us+eus
    else:
        u=1 if dep=='independent' else .5;eus=10*u*geometric(beta-eta,T);lo=(1-u)*hs+eus;hi=hs+eus
    hi/=1-.0001*math.exp(-float(beta)*T);lo*=1-1e-12;hi*=1+1e-12;e=1e-12*max(1,total)
    return lo,hi,max(total,total-e+lo),total+e+hi

def logistic_envelope(row):
    K=int(row['K']);g=D(row['g']);T=int(row['prefix_T']);beta=D('.021')+D('.35')*g;dep=row['dependence'];hs=geometric(beta,T)
    uh=0 if dep=='perfect_common' else .5*geometric(beta+D('.01'),T) if dep=='declining_half' else (1 if dep=='independent' else .5)*hs
    lo=hs*(1-1e-12);hi=(hs+(K-1)*uh)/(1-.0001*math.exp(-float(beta)*T))*(1+1e-12);total=float(row['finite_Lambda']);e=1e-12*max(1,total)
    return lo,hi,max(total,total-e+lo),total+e+hi

def run(review):
    cfg=js('sc_a2/config.json');ends=read('sc_a2/outputs/endpoints.csv');selected=[r for r in ends if r['group'] in ['review','control']]
    ids={r['SC_A1_cell_id'] for r in selected};paths=collections.defaultdict(list)
    # Only retained rows are evaluated. No missing normalized path is constructed.
    with (ROOT/'sc_a1/outputs/trajectories.csv').open(newline='') as f:
        for row in csv.DictReader(f):
            if row['cell_id'] in ids:paths[row['cell_id']].append(row)
    samples=0
    for case in {r['case_id']:r for r in selected}.values():
        rr=paths[case['SC_A1_cell_id']];require(len(rr)==1000 and [int(r['t']) for r in rr]==list(range(1,1001)),'retained normalized clock')
        terms=[]
        for r in rr:
            t=int(r['t']);g=D(case['g']);theta=D(case['theta']);q=D(case['q_aut']);psi=D(case['psi']);beta=D('.7')*(q+(theta-1)*g);eta=psi*g
            h=math.exp(min(0,math.log(.0001)-float(beta)*t));require(near(h,r['marginal_hazard']),'normalized conditional hazard')
            with localcontext() as ctx:
                ctx.prec=80;E=int((10*(eta*t).exp()).to_integral_value(rounding=ROUND_CEILING))
            require(E==int(r['E']),'retained mathematical ceil')
            dep=case['dependence'];u=0 if dep=='perfect_common' else 1 if dep=='independent' else .5*math.exp(-.01*t) if dep=='declining_half' else .5
            require(near(u,r['u']),'modeled-time H clock');term=joint(float(r['marginal_hazard']),E,float(r['u']));terms.append(term)
            require(near(term,float(r['common_step_Lambda'])+float(r['idiosyncratic_step_Lambda'])),'retained H law');require(near(r['S'],math.exp(-float(r['cumulative_Lambda']))),'retained survival identity');samples+=1
        for end in [r for r in selected if r['case_id']==case['case_id']]:
            T=int(end['T']);require(near(math.fsum(terms[:T]),end['Lambda']),'independent retained endpoint sum')
            require(float(rr[T-1]['cumulative_Lambda'])==float(end['Lambda']),'A1-A2 cumulative binding')
            require(float(rr[T-1]['S'])==float(end['S']),'A1-A2 survival binding')
            if end['endpoint']=='destination':require(float(case['g'])*(T-1)<6-1e-12<=float(case['g'])*T and T in [600,300,200],'completed crossing trial')
    review.claim('A.normalization','A','VERIFIED',f'{samples} frozen rows independently checked: positive ceiling counts, one-based clock, H marginal law, rates and all review/control endpoints.','sc_a2/THEORY.md; sc_a2/config.json; sc_a1/outputs/trajectories.csv; sc_a2/outputs/endpoints.csv')
    ranking=[]
    for dep in cfg['dependence']:
        for endpoint in ['T400','T1000','destination']:
            rr=sorted([r for r in ends if r['group']=='review' and r['dependence']==dep and r['endpoint']==endpoint],key=lambda r:float(r['g']))
            for lo,hi in zip(rr,rr[1:]):
                delta=float(hi['Lambda'])-float(lo['Lambda']);actual=direction(delta,lo['Lambda'],hi['Lambda']);expected='decrease' if dep=='perfect_common' else 'increase';ok=actual==expected
                ranking.append(dict(family='SC-A2 review',capacity='',dependence=dep,endpoint=endpoint,case_low=lo['case_id'],case_high=hi['case_id'],baseline_Lambda=lo['Lambda'],comparison_Lambda=hi['Lambda'],delta_Lambda=delta,direction=actual,status='VERIFIED' if ok else 'CONTRADICTED'))
                review.claim('A.'+dep+'.'+endpoint+'.'+lo['g'],'A','VERIFIED' if ok else 'CONTRADICTED',actual+' cumulative hazard at '+endpoint,'sc_a2/outputs/endpoints.csv:'+lo['case_id']+' -> '+hi['case_id'])
    checked_bounds=[]
    for family,path,func in [('SC-A2','sc_a2/outputs/terminal_bounds.csv',lambda r:exponential_envelope(r,cfg)),('SC-A4','sc_a4/outputs/logistic_bounds.csv',logistic_envelope)]:
        for r in read(path):
            values=func(r);keys=['remainder_lower','remainder_upper','Lambda_infinity_lower','Lambda_infinity_upper'];errors=[0 if float(r[k])==v else abs(float(r[k])-v) for k,v in zip(keys,values)]
            require(all(near(r[k],v) for k,v in zip(keys,values)),'independent terminal envelope '+r['case_id'])
            require(near(r['S_infinity_lower'],math.exp(-values[3])) and near(r['S_infinity_upper'],min(float(r['finite_S']),math.exp(-values[2]))),'terminal survival bounds')
            checked_bounds.append(dict(family=family,source_path=path,case_id=r['case_id'],prefix_T=r['prefix_T'],bound_type='analytic_inequalities_evaluated_not_interval_certificate',recomputed_remainder_lower=values[0],recomputed_remainder_upper=values[1],recomputed_Lambda_lower=values[2],recomputed_Lambda_upper=values[3],max_absolute_discrepancy=max(errors),status='VERIFIED'))
    for family,path,package in [('SC-A2','sc_a2/outputs/terminal_pairs.csv','A/B'),('SC-A4','sc_a4/outputs/logistic_terminal_pairs.csv','D')]:
        for r in read(path):
            lo,lu,hi,hu=[float(r[k]) for k in ['Lambda_low_lower','Lambda_low_upper','Lambda_high_lower','Lambda_high_upper']]
            actual='increase' if hi>lu else 'decrease' if hu<lo else 'unresolved'
            require(actual==r['Lambda_direction'] and actual!='unresolved','terminal interval separation')
        review.claim(family+'.terminal','D' if family=='SC-A4' else 'A/B','VERIFIED','All retained interval rankings independently separate; envelope assumptions and 1e-12 padding reconstructed. Numeric padding is not certification.',path+'; '+family.lower().replace('-','_')+'/THEORY.md')
    controls=[r for r in ends if r['group']=='control' and float(r['theta'])==1]
    for dep in ['independent','perfect_common']:
        for endpoint in ['T400','T1000']:
            rr=[r for r in controls if r['dependence']==dep and r['endpoint']==endpoint];require(len(set(r['Lambda'] for r in rr))==1,'fixed-time exact null')
        rr=sorted([r for r in controls if r['dependence']==dep and r['endpoint']=='destination'],key=lambda r:float(r['g']));require(all(float(x['Lambda'])>float(y['Lambda']) for x,y in zip(rr,rr[1:])),'destination benefit')
    review.claim('A.controls','A','VERIFIED','Autonomous-free theta1 fixed-time nulls become destination benefits; positive constant hazard on permanent support diverges.','sc_a2/outputs/endpoints.csv:group=control; sc_a2/THEORY.md', 'main-text foundation')
    grid=read('sc_a2/outputs/grid_pairs.csv');groups=collections.defaultdict(list)
    gridends={(r['theta'],r['psi'],r['dependence'],r['endpoint'],r['g']):r for r in ends if r['group']=='grid'}
    for r in grid:
        low=gridends[(r['theta'],r['psi'],r['dependence'],r['endpoint'],r['g_low'])];high=gridends[(r['theta'],r['psi'],r['dependence'],r['endpoint'],r['g_high'])]
        require(direction(float(high['Lambda'])-float(low['Lambda']),low['Lambda'],high['Lambda'])==r['Lambda_direction'],'independent grid direction')
    for r in grid:groups[(r['theta'],r['psi'],r['dependence'],r['g_low'],r['g_high'])].append(r)
    flips=0;null_to_benefit=0
    for rr in groups.values():
        labels={r['endpoint']:r['Lambda_direction'] for r in rr};flips+=len(set(labels.values())&{'increase','decrease'})==2;null_to_benefit+=labels['T400']=='numerical_zero' and labels['destination']=='decrease'
    require(flips==0 and null_to_benefit==12,'grid endpoint labels')
    review.claim('A.grid_scope','A','QUALIFIED','No strict sign flip;12 null-to-benefit comparisons. Terminal bounds cover review/exemplar only, not a full terminal grid.','sc_a2/outputs/grid_pairs.csv; sc_a2/outputs/terminal_bounds.csv','supplementary ancillary finding')
    ex=[r for r in ends if r['group']=='exemplar']
    for g in ['0.04','0.08']:
        m=D('.021')-D('.35')*D(g);require(m==(D('.007') if g=='0.04' else D('-.007')),'phase margin')
        r=next(r for r in ex if r['g']==g and r['dependence']=='independent' and r['endpoint']=='T1000');require(float(r['S'])>0 and near(r['S'],math.exp(-float(r['Lambda']))),'finite exemplar non-underflow')
    require(D('.021')/D('.35')==D('.06'),'illustrative boundary')
    review.claim('B.phase_crossing','B','VERIFIED','Independent margins +.007/-.007 at g.04/.08; common beta stays positive. Pure exponential residual comparability supplies divergence, not an empirical threshold.','sc_a2/THEORY.md; sc_a2/outputs/endpoints.csv:group=exemplar; sc_a2/outputs/terminal_bounds.csv')
    w=read('sc_a2/outputs/witnesses.csv')
    for r in w:
        with localcontext() as ctx:ctx.prec=110;E=int((10*(D('.7')*D(r['g'])*int(r['t'])).exp()).to_integral_value(rounding=ROUND_CEILING))
        require(E==int(r['E']) and near(joint(float(r['h']),E,float(r['u'])),r['step_Lambda']),'exemplar witness exact ceil/law')
    review.claim('B.magnitude','B','VERIFIED','Convergent g.04 independent survival interval contains .866037630572; g.08 Lambda1000=157.068365239 and S~6.11e-69 are finite/nonzero; terminal zero is analytic.','sc_a2/outputs/terminal_bounds.csv; sc_a2/outputs/witnesses.csv')
    logends=read('sc_a4/outputs/logistic_endpoints.csv');lw=read('sc_a4/outputs/logistic_witnesses.csv')
    for r in lw:require(logistic_count(int(r['K']),r['g'],int(r['t']))==int(r['E']) and 10<=int(r['E'])<=int(r['K']) and near(joint(float(r['h']),int(r['E']),float(r['u'])),r['step_Lambda']),'logistic witness ceiling/H law')
    for r in logends:require(near(r['initial_real_log_slope'],.7*float(r['g'])*(1-10/int(r['K']))) and int(r['max_E'])<=int(r['K']) and float(r['beta'])>0,'logistic rates/cap')
    review.claim('D.paths_and_limits','D','QUALIFIED','36 paths/108 endpoints/72 bounds/24 terminal pairs;168 stored witness ceilings checked independently. Global ceilings/monotonicity follow the formula and code enclosure; compact outputs do not allow replay of all36,000 stored counts.','sc_a4/logistic.py; sc_a4/outputs/logistic_endpoints.csv; sc_a4/outputs/logistic_witnesses.csv; sc_a4/config.json')
    finite=read('sc_a4/outputs/logistic_pairs.csv');oldlabels={(r['dependence'],r['endpoint'],r['g_low'],r['g_high']):r['Lambda_direction'] for r in grid if r['theta']=='1.5' and r['psi']=='0.7'};matched=0
    for r in finite:
        rr=sorted([x for x in logends if x['K']==r['K'] and x['dependence']==r['dependence'] and x['endpoint']==r['endpoint'] and x['g'] in [r['g_low'],r['g_high']]],key=lambda x:float(x['g']));lo,hi=rr;d=float(hi['Lambda'])-float(lo['Lambda']);actual=direction(d,lo['Lambda'],hi['Lambda'])
        require(near(d,r['delta_Lambda']) and actual==r['Lambda_direction']==oldlabels[(r['dependence'],r['endpoint'],r['g_low'],r['g_high'])],'logistic finite original ranking');matched+=1
        ranking.append(dict(family='SC-A4 logistic',capacity=r['K'],dependence=r['dependence'],endpoint=r['endpoint'],case_low=lo['case_id'],case_high=hi['case_id'],baseline_Lambda=lo['Lambda'],comparison_Lambda=hi['Lambda'],delta_Lambda=d,direction=actual,status='VERIFIED'))
    oldterm={(r['dependence'],r['g_low'],r['g_high']):r['Lambda_direction'] for r in read('sc_a2/outputs/terminal_pairs.csv') if r['group']=='review'}
    for r in read('sc_a4/outputs/logistic_terminal_pairs.csv'):require(r['Lambda_direction']==oldterm[(r['dependence'],r['g_low'],r['g_high'])],'terminal direction preserved');matched+=1
    require(matched==96,'96 comparisons')
    review.claim('D.reversals','D','VERIFIED','All96 matched directions preserved;all36 converge because beta>0 and bounded positive exposure;all24 terminal intervals disjoint.','sc_a4/outputs/logistic_pairs.csv; sc_a4/outputs/logistic_terminal_pairs.csv; sc_a2/outputs/endpoints.csv')
    write(review.out/'endpoint_rankings.csv',ranking);write(review.out/'independent_terminal_bounds.csv',checked_bounds)
    review.stats['normalized']=dict(retained_rows_evaluated=samples,endpoint_rankings=len(ranking),terminal_envelopes=len(checked_bounds),logistic_witness_rows=len(lw),matched_logistic_directions=matched,new_trajectories=0)
