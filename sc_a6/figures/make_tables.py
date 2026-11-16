"""Requested author tables are assembled from saved rows without trajectory evaluation."""
from collections import Counter,defaultdict
from . import common as c


def reach():
    result=[]
    for r in c.read('sc_a6/b3_reach_capability_law.csv'):
        result.append(dict(capability_law='global' if r['capability']=='global' else 'fixed_at_creation',
            uptake_a_tr=r['a_tr'],selection='maintained' if r['selection']=='maintained_half' else 'uniform',
            theta=1,T=400,profile='baseline',Lambda_400=r['Lambda_400'],S_400=r['S_400'],
            catastrophe_probability_pp=100*c.number(r,'catastrophe_probability'),
            source_csv='sc_a6/b3_reach_capability_law.csv',source_line=r['source_line']))
    c.require(len(result)==8,'Eight reach scenarios required')
    c.write('Table_5_data.csv',result)
    return len(result)


def sensitivity():
    source=c.read('sc_a6/c2_binary_sensitivity.csv');rows=[]
    base=dict(onset=100,quota=1,M0=20,kappa=.8)
    for factor,levels in [('onset',[50,100,150,200]),('quota',[1,2]),('M0',[10,20,40]),('kappa',[.6,.8,1.])]:
        for value in levels:
            for theta in (0.,1.,1.5,2.):
                for architecture in ('removable','persistent'):
                    for arm in c.ARMS:
                        selection=dict(base,**{factor:value},theta=theta,architecture=architecture,arm=arm)
                        r=c.unique(source,**selection)
                        rows.append(dict(factor=factor,factor_level=value,theta=theta,architecture=architecture,arm=arm,
                            onset=r['onset'],quota=r['quota'],M0=r['M0'],kappa=r['kappa'],
                            delta_Lambda_400=r['delta_Lambda_lower'],X_sym=r['X_sym'],
                            extra_closed_steps=r['additional_closed_steps'],removable_backlog_B_onset=r['R_B_onset'],
                            removable_backlog_I_onset=r['R_I_onset'],change_probability_pp=100*c.number(r,'delta_probability_lower'),
                            source_setting_id=r['setting_id'],source_csv='sc_a6/c2_binary_sensitivity.csv',
                            source_line=r['source_line']))
    c.require(len(rows)==192,'Binary OAT table coverage')
    c.write('Table_S_C2_data.csv',rows)
    return len(rows)


def delays():
    keys=['family','variant','setting_id','alpha','theta','psi_tot','law','arm','exposure_family',
          'K','gate','architecture','onset','quota','M0','kappa','slowdown','duration','combined']
    groups=defaultdict(list)
    for family,name in [('C1','sc_a6/c1_delay.csv'),('C2','sc_a6/c2_delay.csv')]:
        for r in c.read(name):
            meta={k:r.get(k,'') for k in keys}
            meta['family']=family
            meta['variant']=r.get('variant',r.get('gate',''))
            if family=='C2':
                meta['alpha']='0.7'
                meta['law']='independent'
            groups[tuple(meta[k] for k in keys)].append((name,r))
    rows=[]
    for identity,rr in groups.items():
        row=dict(zip(keys,identity))
        c.require(len(rr)==2,'One record per survival threshold required')
        for threshold,suffix in [(.5,'S05'),(.1,'S01')]:
            source,r=next((name,r) for name,r in rr if c.number(r,'survival_threshold')==threshold)
            for key,field in [('delay_steps','delay_steps'),('first_step_B','first_step_B'),
                               ('first_step_I','first_step_I'),('first_step_B_lower','first_step_B_lower'),
                               ('first_step_I_lower','first_step_I_lower'),('horizon','horizon'),('status','status')]:
                row[key+'_'+suffix]=r[field]
            row['censored_'+suffix]=r['status']!='observed'
            row['source_line_'+suffix]=r['source_line']
            row['source_csv']=source
        rows.append(row)
    c.require(len(rows)==480,'Delay summary coverage')
    c.write('Table_S_delay_data.csv',rows)
    return len(rows)


def endpoints():
    source=c.read('sc_a6/endpoint_sign_changes.csv')
    cases=[r for r in source if r['family']=='C1' and r['strict_reversal']=='True']
    c.require(len(cases)==229,'Expected 229 retained C1 strict reversals')
    counter=Counter();details=[]
    for r in cases:
        meta=dict(part.split('=',1) for part in r['comparison_id'].split('|')[1:])
        transition=r['other_endpoint']+' '+r['other_sign']+' -> terminal '+r['terminal_sign']
        counter[(meta['variant'],meta['onset'],meta['arm'],transition)]+=1
        details.append(dict(comparison_id=r['comparison_id'],variant=meta['variant'],onset=meta['onset'],
            arm=meta['arm'],transition=transition,source_csv='sc_a6/endpoint_sign_changes.csv',source_line=r['source_line']))
    rows=[dict(variant=v,onset=o,arm=a,transition=t,cases=n) for (v,o,a,t),n in sorted(counter.items())]
    c.write('Table_S_endpoint_data.csv',rows);c.write('Table_S_endpoint_cases.csv',details)
    b1=sum(r['family']=='B1' and r['strict_reversal']=='True' for r in source)
    c.require(b1==0,'B1 has no strict reversals')
    c.write('Table_S_endpoint_B1_check.csv',[dict(family='B1',strict_reversals=b1,
            confirmation='B1 growth-rate comparisons contain no strict endpoint reversals.',
            source_csv='sc_a6/endpoint_sign_changes.csv')])
    return dict(grouped_rows=len(rows),strict_C1_reversals=len(cases),strict_B1_reversals=b1)


def main():
    return dict(Table5=reach(),sensitivity=sensitivity(),delay=delays(),endpoint=endpoints())


if __name__=='__main__':main()
