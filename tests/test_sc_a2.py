"""SC-A2 prospective deterministic qualification; no full scientific grid."""
import math
from decimal import Decimal,localcontext
import csv
from pathlib import Path
import numpy as np
import pytest
from sc_a2 import pilot as p


def test_source_manifest_and_frozen_grid():
    cfg=p.config();assert p.verify_sources()['SC_A1_manifest']=='PASS'
    assert len(cfg['grid_theta'])*len(cfg['grid_psi'])*len(cfg['grid_g'])*len(cfg['dependence'])==252


@pytest.mark.parametrize('g',[.01,.02,.03])
@pytest.mark.parametrize('dep',['independent','fixed_half','perfect_common','declining_half'])
def test_psi_migration_recovers_reused_evidence(g,dep):
    cfg=p.config();new=p.normalized_path(cfg,g,1.5,.7,dep)
    old=p.a1.new_path(p.a1.config(),g,1.5,.7,dep)
    assert new['E']==old['E']
    for key in ['logC','logQ','h','u','lam','cumulative','survival']:assert np.array_equal(new[key],old[key])
    rows=p.read_csv(p.ROOT/'sc_a1/outputs/cases.csv')
    for r in rows:
        if r['family']=='primary' and float(r['g'])==g and float(r['theta'])==1.5 and r['dependence']==dep and float(r['exposure_elasticity'])==.7:
            migrated=p.migrate_SC_A1_row(r)
            assert migrated['psi']==r['exposure_elasticity'] and 'exposure_elasticity' not in migrated
            assert p.outcome(new,int(r['T']))['Lambda']==float(r['Lambda_T'])
    assert 'exposure_elasticity' in r  # Adapter copied input; never mutates stored schema.


def test_destination_includes_first_completed_trial_and_overshoot():
    for g,n in [(.01,600),(.02,300),(.03,200),(.04,150),(.08,75)]:
        stop,x,delta=p.stopping_index(g*np.arange(1,1001))
        assert stop==n and abs(delta)<=1e-12
    n,x,over=p.stopping_index(.017*np.arange(1,1001))
    assert n==353 and over==pytest.approx(.001)
    assert p.stopping_index(np.array([5.9,6-5e-13,6.1]))[0]==2
    assert p.stopping_index(np.array([5.9,6-2e-12,6.1]))[0]==3
    with pytest.raises(ValueError):p.stopping_index(np.array([1.,2.]))


@pytest.mark.parametrize('dep',['independent','perfect_common'])
def test_state_control_fixed_time_null_and_destination_direction(dep):
    cfg=p.config();slow=p.normalized_path(cfg,.01,1,0,dep,0);fast=p.normalized_path(cfg,.03,1,0,dep,0)
    assert np.array_equal(slow['lam'],fast['lam'])
    assert p.outcome(slow,1000)['Lambda']==p.outcome(fast,1000)['Lambda']
    assert p.outcome(fast,200)['Lambda']<p.outcome(slow,600)['Lambda']
    rate=p.rate_spec(cfg,.03,1,0,dep,0)
    assert rate['analytic_phase']=='divergent_constant_marginal'
    # xi remains indexed by modeled time, not capability.
    x=6
    assert .5*math.exp(-cfg['xi']*x/.03)>.5*math.exp(-cfg['xi']*x/.01)


def test_phase_crossing_and_equalities_from_specs():
    cfg=p.config()
    for g in [.04,.08]:
        ind=p.rate_spec(cfg,g,1.5,.7,'independent');common=p.rate_spec(cfg,g,1.5,.7,'perfect_common')
        assert ind['independent_margin']==pytest.approx(.021-.35*g)
        assert common['common_margin']>0 and common['analytic_phase']=='convergent'
        assert ind['analytic_phase']==('convergent' if g==.04 else 'divergent_idiosyncratic_account')
    assert p.rate_spec(cfg,.06,1.5,.7,'independent')['analytic_phase']=='divergent_comparable_equality'
    assert p.rate_spec(cfg,.03,1,.7,'independent')['independent_margin']==0
    assert p.rate_spec(cfg,.03,2,.7,'independent')['d_idiosyncratic_dg']==0
    witness=p.rate_spec(cfg,.03,0,0,'declining_half')
    assert witness['common_margin']==0 and witness['declining_margin']>0
    assert witness['analytic_phase']=='divergent_constant_marginal'


def test_math_ceiling_above_float_integer_range_and_stable_product():
    exact=p.integer_counts('0.056',1000)
    tighter=p.integer_counts('0.056',1000,precision=110)
    assert exact==tighter and exact[-1]>2**53 and type(exact[-1]) is int
    assert exact[-1]!=math.ceil(10*math.exp(56))
    with localcontext() as ctx:
        ctx.prec=110
        assert Decimal(exact[-1]-1)<10*Decimal(56).exp()<Decimal(exact[-1])
    h=1e-25
    result=p.a1.h_transform([h],[exact[-1]],[1.])
    expected=float(Decimal(exact[-1])*Decimal.from_float(-math.log1p(-h)))
    assert result['lam'][0]==pytest.approx(expected,rel=5e-16)
    assert p.integer_counts('0',10)==(10,)*10


@pytest.mark.parametrize('theta',[0,.5,1,1.5,2,2.5])
@pytest.mark.parametrize('only',[False,True])
def test_pause_source_recovery_offgate_danger_and_allocation(theta,only):
    cfg=p.a1.config();base=p.a1.retained_path(cfg,theta);arm=p.a1.retained_path(cfg,theta,(0.,20),only)
    hB=p.conditional_danger(base);hI=p.conditional_danger(arm)
    EB=tuple(int(x) for x in base.I_path);EI=tuple(int(x) for x in arm.I_path)
    assert list(np.flatnonzero(base.I_path>arm.I_path)+1)==list(range(107,120))
    assert (hI[106:119]>0).all() and (arm.h_path[106:119]==0).all()
    result,maps,step=p.decompose(hB,EB,hI,EI,100,20)
    assert result['F_BB']==pytest.approx(base.Lambda_total,abs=1e-12)
    assert result['F_II']==pytest.approx(arm.Lambda_total,abs=1e-12)
    assert result['closure_error']<1e-12
    for d,e in [('danger_first','exposure_second'),('danger_second','exposure_first'),('symmetric_danger','symmetric_exposure')]:
        assert result[d]+result[e]==pytest.approx(result['delta_Lambda'],abs=1e-12)
    assert result['danger_second']-result['danger_first']==pytest.approx(result['interaction'],abs=1e-12)
    assert result['exposure_second']-result['exposure_first']==pytest.approx(result['interaction'],abs=1e-12)
    assert result['symmetric_exposure_gate_only']
    row=dict(theta=theta,arm='qualification',slowdown=0.,duration=20,window_start=100,window_end_exclusive=120,
        native_baseline_Lambda=base.Lambda_total,native_intervention_Lambda=arm.Lambda_total,
        relative_final_buffer=float((arm.logQ-arm.logC-base.logQ+base.logC)[-1]),**result)
    assert set(row)==set(p.DECOMP_SCHEMA)
    assert np.count_nonzero(step['symmetric_exposure'])==13
    assert np.allclose(step['interaction'],(np.array(EI)-np.array(EB))*(-np.log1p(-hI)+np.log1p(-hB)),atol=1e-15,rtol=1e-12)
    prior=next(r for r in p.read_csv(p.ROOT/'sc_a1/outputs/retained_cases.csv') if float(r['theta'])==theta and r['arm']==('capability_only_s0.0' if only else 'combined_s0.0'))
    assert arm.Lambda_total==float(prior['Lambda_T'])


def test_partial_slowdown_has_no_exposure_attribution():
    cfg=p.a1.config();base=p.a1.retained_path(cfg,1.5)
    for s,d in [(.5,40),(.75,80)]:
        arm=p.a1.retained_path(cfg,1.5,(s,d))
        result,_,_=p.decompose(p.conditional_danger(base),tuple(int(x) for x in base.I_path),p.conditional_danger(arm),tuple(int(x) for x in arm.I_path),100,d)
        assert result['exposure_first']==result['exposure_second']==result['symmetric_exposure']==result['interaction']==0
        assert result['danger_first']>0


def test_terminal_bounds_cover_synthetic_tail_and_intersect_finite_S():
    cfg=p.config();g=.03;dep='declining_half'
    path=p.normalized_path(cfg,g,1.5,.7,dep,T=2000)
    T=100;total=p.outcome(path,T)['Lambda']
    b=p.bounds(cfg,g,1.5,.7,dep,T,total)
    approximate=p.outcome(path,2000)['Lambda']
    assert b['Lambda_infinity_lower']<=approximate<=b['Lambda_infinity_upper']
    assert b['S_infinity_upper']<=p.outcome(path,T)['S']
    divergent=p.bounds(cfg,.08,1.5,.7,'independent',100,1.)
    assert divergent['S_infinity_lower']==divergent['S_infinity_upper']==0
    assert math.isinf(divergent['Lambda_infinity_lower'])


def test_output_schema_serialization_and_numerical_zero(tmp_path):
    for schema in [p.ENDPOINT_SCHEMA,p.BOUND_SCHEMA,p.PAIR_SCHEMA,p.TERMINAL_PAIR_SCHEMA,p.PATH_SCHEMA,p.STEP_SCHEMA,p.DECOMP_SCHEMA,p.WITNESS_SCHEMA]:
        row=dict.fromkeys(schema,0)
        p.write_csv(tmp_path/'test.csv',[row],schema)
        assert list(p.read_csv(tmp_path/'test.csv')[0])==schema
    with pytest.raises(ValueError):p.write_csv(tmp_path/'bad.csv',[{'a':1}],['a','b'])
    cfg=p.config();assert p.direction(1e-14,.01,.01,cfg)[0]=='numerical_zero'
    assert p.direction(.01,.01,.02,cfg)[0]=='increase'
