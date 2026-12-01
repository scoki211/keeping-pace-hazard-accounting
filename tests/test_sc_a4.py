"""SC-A4 prospective scientific qualification fixtures; no production grid."""
from decimal import Decimal,localcontext
import math
import numpy as np
import pytest
from sc_a4 import core as c,logistic as l,reach as r


def test_sources_and_scope():
    cfg=c.config();assert c.verify_sources()['SC_A3_manifest']=='PASS'
    assert len(cfg['logistic']['K'])*len(cfg['logistic']['g'])*len(cfg['logistic']['dependence'])==36
    assert len(cfg['reach']['theta'])*7*3*2*2==504
    assert cfg['logistic']['prefix_steps']==1000 and cfg['extra_prefix_steps']==0


@pytest.mark.parametrize('K',[100,1000,10000])
def test_logistic_mathematical_ceil_monotonic_cap_and_initial_slope(K):
    counts=l.counts(K,'0.021',1000);assert counts==l.counts(K,'0.021',1000,precision=110)
    assert all(type(x) is int and 10<=x<=K for x in counts)
    assert all(a<=b for a,b in zip(counts,counts[1:]))
    with localcontext() as context:
        context.prec=110
        A=Decimal(K)/10-1
        for t in [1,200,400,1000]:
            value=Decimal(K)/(1+A*(-Decimal('.021')*t).exp())
            assert Decimal(counts[t-1]-1)<value<=Decimal(counts[t-1])
        value0=Decimal(K)/(1+A);assert value0==10
    assert l.counts(K,'0',10)==(10,)*10
    assert l.counts(10,'0.021',10)==(10,)*10
    rate=.021;assert rate*(1-10/K)<rate
    if K==100:assert counts[-1]==K


def test_logistic_positive_support_H_null_and_original_stopping():
    path=l.path(100,.03,'perfect_common')
    old=next(x for x in c.read(c.ROOT/'sc_a2/outputs/endpoints.csv') if x['group']=='review' and x['g']=='0.03' and x['dependence']=='perfect_common' and x['endpoint']=='T1000')
    assert float(path['cumulative'][-1])==float(old['Lambda'])
    assert float(path['survival'][-1])==float(old['S'])
    assert c.a2.stopping_index(path['logC'])[0]==200
    assert path['h'][0]>0 and np.all(path['h']<1)


@pytest.mark.parametrize('dep',['independent','fixed_half','perfect_common','declining_half'])
def test_bounded_logistic_tail_inequality_covers_long_small_fixture(dep):
    cfg=c.config()['logistic'];K=100;g=.03;T=100
    h=cfg['h0']*np.exp(-(.021+.35*g)*np.arange(1,2001))
    E=l.counts(K,'0.021',2000);u=c.a1.share_path(dep,2000,.01)
    path=c.a1.h_transform(h,E,u);prefix=float(path['cumulative'][T-1]);S=float(path['survival'][T-1])
    bounds=l.bounds(K,g,dep,T,prefix,S);total=float(path['cumulative'][-1])
    assert bounds['Lambda_infinity_lower']<=total<=bounds['Lambda_infinity_upper']
    assert bounds['S_infinity_upper']<=S
    assert bounds['remainder_upper']>=bounds['remainder_lower']>0


@pytest.mark.parametrize('theta',[0,.5,1,1.5,2,2.5])
@pytest.mark.parametrize('selector',['maintained_half','uniform_units'])
def test_global_a1_entire_SC_A3_recovery(theta,selector):
    source,_=c.a3.adapted_path(theta,'persistent',(0.,20))
    path=r.make_path(source,theta,1,'global',selector)
    assert np.array_equal(path['hP'],path['hR']) and np.array_equal(path['h_mix'],source.h_path)
    assert np.array_equal(path['cumulative'],source.intensity.Lambda_path)
    assert np.array_equal(path['survival'],source.intensity.S_path)
    assert path['RMST']==source.intensity.rmst
    assert source.E_path==(1,)*400 and source.P_path[0]==1 and source.R_path[0]==20
    old=[x for x in c.read(c.ROOT/'sc_a3/outputs/paths.csv') if x['architecture']=='persistent' and float(x['theta'])==theta and x['arm']=='combined_s0.0']
    for i,row in enumerate(old):
        assert float(row['native_Lambda'])==float(path['cumulative'][i])
        assert float(row['native_S'])==float(path['survival'][i])
        assert int(row['E'])==source.E_path[i]


@pytest.mark.parametrize('a',[0,.5,1])
def test_earned_birth_and_transfer_no_hidden_max(a):
    source,_=c.a3.adapted_path(1.5,'persistent',(0.,20),True)
    F=source.intensity.base.logQ;z=r.transfer(F,a)
    assert z[0]==F[0] and F[0]==pytest.approx(.04)
    assert np.all(z>=F[0])
    if a==0:assert np.all(z==F[0]) and F[0]!=0
    if a==1:assert z is F
    if a==.5:assert z[-1]==pytest.approx(F[0]+.5*(F[-1]-F[0]))
    with pytest.raises(ValueError):r.transfer(np.array([.2,.1]),a)


def test_unit_load_selection_mixture_and_category_refinement():
    R=np.array([20,0,4,0]);P=np.array([1,1,0,0])
    uniform=r.selection_weights(R,P,'uniform_units');maintained=r.selection_weights(R,P,'maintained_half')
    assert np.array_equal(maintained,np.array([.5,1,0,0]))
    assert uniform[0]==1/21 and uniform[1]==1 and uniform[2]==uniform[3]==0
    hR=np.full(4,.01);hP=np.full(4,.2);mix=r.mixture(hR,hP,maintained)
    assert mix[0]==pytest.approx(.105)
    assert -math.log1p(-mix[0])!=pytest.approx(.5*(-math.log1p(-.01)-math.log1p(-.2)))
    # Splitting20 interchangeable removable units into8/12 preserves one categorical trial.
    refined=(1*.2+8*.01+12*.01)/21
    assert refined==pytest.approx(r.mixture([.01],[.2],[1/21])[0])
    result=r.trial_path(mix,(1,1,1,0));assert result['lam'][-1]==0
    with pytest.raises(ValueError):r.trial_path(mix,(2,1,1,0))
    # Saturating one component is distinct from saturating the exercised mixture.
    assert r.mixture([.01],[1.],[.5])[0]<1
    assert math.isfinite(r.trial_path(r.mixture([.01],[1.],[.5]),(1,))['Lambda'])
    assert math.isinf(r.trial_path([1.],(1,))['Lambda'])
    assert r.trial_path([1.],(0,))['Lambda']==0


def test_vintage_a0_invariant_conditional_hazard_but_changed_exercise_share():
    base,_=c.a3.adapted_path(1,'persistent');arm,_=c.a3.adapted_path(1,'persistent',(0.,20),True)
    for selector in ['maintained_half','uniform_units']:
        b=r.make_path(base,1,0,'vintage_fixed',selector);i=r.make_path(arm,1,0,'vintage_fixed',selector)
        assert np.array_equal(b['hP'],i['hP']) and np.all(b['hP']==b['hP'][0])
        assert np.max(np.abs(b['hR']-i['hR']))<1e-18
        assert not np.array_equal(b['wP'],i['wP'])
        assert i['Lambda']>b['Lambda']
        totals=r.decompose(b,i,100,20)
        assert totals['symmetric_selection']>0 and abs(totals['symmetric_danger'])<1e-12
        assert totals['closure_error']<1e-12


@pytest.mark.parametrize('selector',['maintained_half','uniform_units'])
def test_homogeneous_capability_only_theta1_null_and_vintage_a1_separate(selector):
    base,_=c.a3.adapted_path(1,'persistent');arm,_=c.a3.adapted_path(1,'persistent',(0.,20),True)
    b=r.make_path(base,1,1,'global',selector);i=r.make_path(arm,1,1,'global',selector)
    assert abs(i['Lambda']-b['Lambda'])<1e-12
    v=r.make_path(base,1,1,'vintage_fixed',selector)
    assert v['Lambda']<b['Lambda'] and not np.array_equal(v['hP'],b['hP'])


def test_binding_tail_conditions_cap_and_uncapped_selection():
    for selector in ['maintained_half','uniform_units']:
        fixed=r.rates_and_phase(1.5,0,'vintage_fixed',selector)
        assert fixed['beta_P']==0 and fixed['beta_R']==pytest.approx(.014)
        assert fixed['tail_literal_cap'].startswith('zero')
        assert fixed['tail_uncapped'].startswith('positive' if selector=='uniform_units' else 'zero')
        global0=r.rates_and_phase(1.5,0,'global',selector)
        assert global0['beta_P']==pytest.approx(-.014)
        assert global0['tail_uncapped'].startswith('positive' if selector=='uniform_units' else 'zero')
        half=r.rates_and_phase(1.5,.5,'global',selector)
        assert half['beta_P']==0 and half['tail_literal_cap'].startswith('zero')
        positive=r.rates_and_phase(2,.5,'global',selector)
        assert positive['beta_R']>0 and positive['beta_P']>0 and positive['tail_literal_cap'].startswith('positive')
        v=r.rates_and_phase(0,.5,'vintage_fixed',selector)
        assert v['tail_literal_cap'].startswith('positive')
        assert v['tail_uncapped'].startswith('zero')
        assert r.rates_and_phase(2,1,'global',selector,True)['tail_literal_cap']=='zero_finite_exposed_mixture_saturation'
    # Constant persistent hazard can have a summable exercised probability series.
    gamma=.016;constant=.001
    assert constant*math.exp(-gamma)/(1-math.exp(-gamma))<math.inf


def test_reach_exact_substitution_schema_and_declared_exercise_law(tmp_path):
    base,_=c.a3.adapted_path(1.5,'persistent');arm,_=c.a3.adapted_path(1.5,'persistent',(0.,20))
    b=r.make_path(base,1.5,.5,'global','uniform_units');i=r.make_path(arm,1.5,.5,'global','uniform_units')
    total=r.decompose(b,i,100,20)
    for d,e in [('danger_first','selection_second'),('danger_second','selection_first'),('symmetric_danger','symmetric_selection')]:assert total[d]+total[e]==pytest.approx(total['delta_Lambda'],abs=1e-12)
    row=dict(case_id='fixture',theta=1.5,a=.5,capability='global',selection='uniform_units',arm='fixture',homogeneous_delta=0.,intervention_reach_contrast=total['delta_Lambda'],**total)
    c.write(tmp_path/'real.csv',[row],r.EFFECT_SCHEMA)
    for schema in [l.END_SCHEMA,l.BOUND_SCHEMA,l.PAIR_SCHEMA,l.TERM_SCHEMA,l.COMP_SCHEMA,l.INITIAL_SCHEMA,l.WITNESS_SCHEMA,r.END_SCHEMA,r.WITNESS_SCHEMA,r.SOURCE_SCHEMA,r.RECOVERY_SCHEMA]:
        c.write(tmp_path/'fixture.csv',[dict.fromkeys(schema,0)],schema)
        assert list(c.read(tmp_path/'fixture.csv')[0])==schema
    # Count exposure and Bernoulli exercise have distinct exact log laws.
    h=.2;eB=.8;eI=.3;avoided=-math.log1p(-eB*h)+math.log1p(-eI*h)
    assert (eB-eI)*h/(1-eI*h)<=avoided<=(eB-eI)*h/(1-eB*h)
    assert -math.log1p(-eB*h)!=pytest.approx(eB*(-math.log1p(-h)))
