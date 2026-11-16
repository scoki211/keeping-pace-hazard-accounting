"""Required reproduction gate, before any new result table is written."""
from .core import *
from .stock import stock_path,stock_allocation


def run():
    require(sys.version_info[:3]==(3,12,13),'requires pinned Python 3.12.13')
    checks=[]
    cache={}
    def fresh(g,theta,psi,law):
        key=(g,theta,psi,law)
        if key not in cache:
            cache[key]=path(.7,g,theta,psi,law)
        return cache[key]
    max_error=0.; n1=n2=0
    for r in read('sc_a1/outputs/cases.csv'):
        if r['family']!='primary':continue
        p=fresh(float(r['g']),float(r['theta']),float(r['exposure_elasticity']),r['dependence'])
        actual=float(p['cumulative'][int(r['T'])-1]); error=abs(actual-float(r['Lambda_T']))
        require(near(actual,float(r['Lambda_T'])),'SC-A1 finite recovery '+r['cell_id'])
        require(near(math.exp(-actual),float(r['S_T'])),'SC-A1 S recovery')
        max_error=max(max_error,error); n1+=1
    for r in read('sc_a2/outputs/endpoints.csv'):
        if r['group'] not in ['grid','review']:continue
        p=fresh(float(r['g']),float(r['theta']),float(r['psi']),r['dependence'])
        T,actual=endpoint(p,r['endpoint'])
        require(T==int(r['T']) and near(actual[0],float(r['Lambda'])),'SC-A2 endpoint recovery '+r['case_id'])
        max_error=max(max_error,abs(actual[0]-float(r['Lambda']))); n2+=1
    checks.append(dict(check='B1 retained finite recovery',status='PASS',sc_a1_rows=n1,sc_a2_rows=n2,max_absolute_Lambda_error=max_error))
    bound_error=0.; review=[]
    for r in read('sc_a2/outputs/terminal_bounds.csv'):
        if r['group']!='review':continue
        p=fresh(float(r['g']),float(r['theta']),float(r['psi']),r['dependence'])
        actual=terminal(p,law=r['dependence'],T=int(r['prefix_T']))
        for x,k in zip(actual,['Lambda_infinity_lower','Lambda_infinity_upper']):
            require(near(x,float(r[k])),'review terminal reproduction')
            bound_error=max(bound_error,abs(x-float(r[k])))
        if int(r['prefix_T'])==1000 and r['g'] in ['0.01','0.03'] and r['dependence'] in ['independent','perfect_common']:
            target={('independent','0.01'):.0571,('independent','0.03'):.0918,('perfect_common','0.01'):.00402,('perfect_common','0.03'):.00312}[(r['dependence'],r['g'])]
            tol=5e-5 if r['dependence']=='independent' else 5e-6
            require(abs(prob(actual[0])-target)<tol,'rounded review headline')
            review.append(dict(g=r['g'],law=r['dependence'],probability_lower=prob(actual[0]),probability_upper=prob(actual[1])))
    checks.append(dict(check='B1 review terminal bounds',status='PASS',max_absolute_error=bound_error,headlines=review))
    identities=0
    for alpha,theta,psi,law in __import__('itertools').product(CFG['alpha'],CFG['theta_b1_c1'],CFG['psi'],CFG['laws']):
        b=path(alpha,.02,theta,psi,law)
        for s,dur in [(0,0),(1,20)]:
            i=path(alpha,.02,theta,psi,law,s=s,duration=dur)
            for key in ['logC','logQ','h','lam','cumulative']:
                require(np.array_equal(b[key],i[key]),'C1 no-op identity '+key)
            require(b['E']==i['E'],'C1 no-op exposure identity');identities+=1
    b=path(.7,.02,1.5,.7,'independent')
    old=a2.normalized_path(a2.config(),.02,1.5,.7,'independent')
    for key in ['logC','logQ','h','lam','cumulative']:
        require(np.array_equal(b[key],old[key]),'V0 baseline identity '+key)
    require(b['E']==old['E'],'V0 baseline counts')
    checks.append(dict(check='C1 no-op and V0 baseline',status='PASS',identity_arms=identities,exposure_steps=1000))
    setting=dict(onset=100,quota=1,M0=20,kappa=.8)
    old={(float(r['theta']),r['architecture'],r['arm']):r for r in read('sc_a3/outputs/decomposition.csv')}
    errors=[]
    for theta in CFG['c2']['theta']:
        for arch in ['removable','persistent']:
            b=stock_path(theta,arch,arms()[0],setting)
            for arm in arms()[1:]:
                i=stock_path(theta,arch,arm,setting)
                alloc=stock_allocation(b,i)
                key=(theta,arch,arm[0].replace('_s0','_s0.0') if arm[0].endswith('_s0') else arm[0])
                prior=old[key]
                for x,k in [(i['cumulative'][-1]-b['cumulative'][-1],'delta_Lambda'),(alloc['D_sym'],'symmetric_danger'),(alloc['X_sym'],'symmetric_exposure')]:
                    require(near(x,float(prior[k])),'C2 retained reproduction '+str(key)+' '+k)
                    errors.append(abs(x-float(prior[k])))
                if arch=='removable' and arm[1]==0:
                    extra=[t+1 for t,(eb,ei_) in enumerate(zip(b['E'],i['E'])) if eb>0 and ei_==0]
                    require(extra==list(range(107,120)),'C2 closure 107-119')
    checks.append(dict(check='C2 all base binary decompositions and closure steps',status='PASS',comparisons=72,max_absolute_error=max(errors)))
    # Earn a single initial unit from the actual simulator at constant capability.
    import scalable_remediation as sr
    import persistent_danger as pd
    import exposure_intensity as ei
    for persistent in [False,True]:
        spec=pd.spec_first_created_unit_persistent() if persistent else pd.spec_all_retirable()
        source=sr.exact_scalable_remediation(np.zeros(10),spec,sr.spec_one(),ei.spec_one(),
            logQ=np.zeros(10),t_horizon=10,m0=1,kappa=0)
        require(np.array_equal(source.Mtotal_path,np.ones(10)),'one-unit no creation stock')
        graded=tuple(int(r)+int(p) for r,p in zip(source.R_path,source.P_path))
        h=np.full(10,1e-4)
        binary=a1.h_transform(h,source.E_path,np.ones(10))
        grade=a1.h_transform(h,graded,np.ones(10))
        require(np.array_equal(binary['cumulative'],grade['cumulative']),'graded one-unit limit')
    checks.append(dict(check='C2 graded one-unit no-creation limit',status='PASS',architectures=2))
    result=dict(status='PASS',python=sys.version,executable=sys.executable,checks=checks)
    (HERE/'reproduction_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


def path(alpha,g,theta,psi,law,s=1,duration=0):
    from .core import path as make
    return make(alpha,theta,psi,law,g=g,onset=100,s=s,duration=duration)


if __name__=='__main__':
    run(); print('All SC-A6 reproduction checks PASS')
