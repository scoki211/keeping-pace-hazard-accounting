"""Deterministic SC-A1 conformance/analytic qualification, no scientific grid."""
from fractions import Fraction
import math
from pathlib import Path
import sys

import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from sc_a1 import pilot as p


def test_frozen_config_and_source_authority():
    cfg=p.config()
    assert len(cfg['g'])*len(cfg['theta'])*len(cfg['exposure_elasticity'])*len(cfg['dependence'])==144
    assert p.verify_source_hashes()[0]>=40


def test_retained_theta_zero_complete_recovery():
    cfg=p.config()
    rows=p.f3.matched_rows(ROOT)
    stored=p.f3.read_rows(ROOT/'manuscript_figure_data/figure3_matched_profiles.csv')
    assert len(rows)==len(stored)==1200
    for s,D in [(0.,20),(.5,40),(.75,80)]:
        e=p.retained_path(cfg,0,(s,D))
        lc=p.tv.logcap_path(p.tv.seg_temp_slowdown(.02,s,100,100+D),400)
        dq=p.aq.dq_for_matched_eq(.16,s,20)
        lq=p.aq.logcap_path(p.aq.seg_q_accel(.01,dq,100,100+D),400)
        direct=p.ex.exact_g_only(lc,lq)
        assert p.coupled_log_safety(lq,lc,0) is lq
        for field in ['C_path','Q_path','logC','logQ','h_path','I_path','Lambda_path','S_path']:
            assert np.array_equal(getattr(e,field),getattr(direct,field))
        assert (e.rmst,e.Lambda_total)==(direct.rmst,direct.Lambda_total)
    for actual,reference in zip(rows,stored):
        for k in ['log_capability','log_safety','encounter_hazard_h','cumulative_log_hazard','survival','rmst']:
            assert abs(float(actual[k])-float(reference[k]))<=1e-12


@pytest.mark.parametrize('theta',[0,.5,1,1.5,2,2.5])
@pytest.mark.parametrize('only',[False,True])
def test_matched_suffix_and_buffer(theta,only):
    cfg=p.config(); base=p.retained_path(cfg,theta)
    arms=[p.retained_path(cfg,theta,(s,D),only) for s,D in [(0.,20),(.5,40),(.75,80)]]
    for arm in arms:
        predicted=(1-theta)*.02*20+(0 if only else .16)
        dz=arm.logQ-arm.logC-base.logQ+base.logC
        assert np.allclose(dz[178:],predicted,rtol=0,atol=1e-12)
        for field in ['logC','logQ','h_path']:
            assert np.allclose(getattr(arm,field)[178:],getattr(arms[0],field)[178:],rtol=0,atol=1e-12)
        for field in ['C_path','Q_path']:
            assert np.allclose(getattr(arm,field)[178:],getattr(arms[0],field)[178:],rtol=1.01e-12,atol=0)
        assert np.array_equal(arm.I_path[178:],arms[0].I_path[178:])


@pytest.mark.parametrize('numerator',[0,1,2])
def test_adapter_against_public_retained_H(numerator):
    source=p.ei.exact_intensity(np.arange(1,31)*.01,p.ei.spec_constant(10),logQ=np.arange(1,31)*.03,t_horizon=30)
    original=p.hd.exact_common_mode(source,p.hd.spec_constant_u(numerator,2))
    adapted=p.h_transform(source.h_path,source.E_path,np.full(30,numerator/2))
    assert np.array_equal(adapted['common'],original.step_common_path)
    assert np.array_equal(adapted['idio'],original.step_idio_path)
    assert np.array_equal(adapted['lam'],original.step_Lambda_path)
    assert np.allclose(adapted['cumulative'],original.Lambda_path,rtol=1e-14,atol=1e-15)
    assert np.allclose(adapted['survival'],original.S_path,rtol=1e-14,atol=1e-15)


def test_marginals_support_saturation_and_large_integers():
    hs=[0.,1e-10,.2,.99]
    us=[0.,.5,.125,1.]
    r=p.h_transform(hs,[10]*4,us)
    for h,u in zip(hs,us):
        c,q=p.hd._exact_marginal(h,Fraction.from_float(u))
        assert c+(1-c)*q==Fraction.from_float(h)
    assert np.allclose(r['c']+(1-r['c'])*r['p'],hs,rtol=0,atol=1e-15)
    masked=p.h_transform([1.,1.,1.],[0,10,10],[.5,0.,1.])
    assert masked['lam'][0]==0
    assert np.isinf(masked['lam'][1:]).all()
    huge=p.h_transform([1e-200],[10**200],[1.])
    assert huge['lam'][0]==pytest.approx(1.)
    with pytest.raises(ValueError): p.h_transform([.1],[np.int64(10)],[1.])


def test_integer_exposure_initial_state_and_no_clipping():
    assert p.exposure_counts(np.zeros(10),0,0,10)==(10,)*10
    lc=np.array([.01,.02,.03])
    values=p.exposure_counts(lc,0,.7,10)
    assert values==tuple(math.ceil(10*math.exp(.7*x)) for x in lc)
    assert all(type(x) is int for x in values)
    assert all(x-1<10*math.exp(.7*y)<=x for x,y in zip(values,lc))
    with pytest.raises(OverflowError): p.exposure_counts(np.array([1000.]),0,1,10)
    cfg=p.config()
    assert math.exp(math.log(cfg['h0']))==pytest.approx(cfg['h0'],rel=1e-15)
    barrier=cfg['h0']**(-1/cfg['alpha'])
    assert barrier**(-cfg['alpha'])==pytest.approx(cfg['h0'],rel=1e-15)


def test_analytic_nulls_signs_and_common_witness():
    for g in [.01,.02,.03]:
        at1=p.rates(.7,.03,1,g,0,.7,.01)
        at2=p.rates(.7,.03,2,g,0,.7,.01)
        assert at1['d_common_dg']==0 and at2['d_independent_dg']==0
        middle=p.rates(.7,.03,1.5,g,0,.7,.01)
        assert middle['d_common_dg']>0>middle['d_independent_dg']
    witness=p.rates(.7,.03,0,.03,0,0,.01)
    assert witness['beta']==0 and witness['declining_margin']>0
    assert p.analytic_phase(witness,'declining_half')=='divergent_constant_marginal'
    # Synthetic equality has substantial finite survival but divergent infinite hazard.
    eq=p.rates(.7,.03,1,.03,0,.7,.01)
    assert eq['independent_margin']==0
    assert p.analytic_phase(eq,'independent')=='divergent_comparable_equality'


def test_control_exact_null_and_monotone_at_fixed_inputs():
    cfg=p.config()
    for dep in cfg['control_dependence']:
        a=p.new_path(cfg,.01,1,0,dep,0)
        b=p.new_path(cfg,.03,1,0,dep,0)
        assert np.allclose(a['h'],cfg['h0'],rtol=1e-14,atol=0)
        assert np.array_equal(a['h'],b['h'])
        assert np.array_equal(a['cumulative'],b['cumulative'])
        fast=p.new_path(cfg,.03,1.5,0,dep,0)
        slow=p.new_path(cfg,.01,1.5,0,dep,0)
        assert np.all(fast['h']<slow['h'])
        assert np.all(fast['cumulative']<slow['cumulative'])


def test_geometric_bounds_against_long_synthetic_tail():
    h0,E0,beta,eta,xi=1e-4,10,.02,.005,.01
    rr=dict(beta=beta,eta=eta,common_margin=beta,independent_margin=beta-eta,declining_margin=beta+xi-eta)
    T=20; t=np.arange(1,10001)
    h=h0*np.exp(-beta*t)
    E=tuple(math.ceil(E0*math.exp(eta*x)) for x in t)
    for dep in ['independent','fixed_half','perfect_common','declining_half']:
        result=p.h_transform(h,E,p.share_path(dep,len(t),xi))
        bounds=p.terminal_bounds(h0,E0,rr,dep,xi,T,float(result['cumulative'][T-1]))
        tail=float(np.sum(result['lam'][T:]))
        assert bounds['remainder_lower']<=tail<=bounds['remainder_upper']
        assert bounds['terminal_S_lower']<=result['survival'][-1]<=bounds['terminal_S_upper']


def test_adapter_dyadic_schedule_and_smooth_marginals():
    source=p.ei.exact_intensity(np.arange(1,31)*.01,p.ei.spec_constant(10),logQ=np.arange(1,31)*.03,t_horizon=30)
    spec=p.hd.spec_dyadic_u(1,3)
    original=p.hd.exact_common_mode(source,spec)
    adapted=p.h_transform(source.h_path,source.E_path,[float(u) for u in p.hd.build_u(spec,30)])
    assert np.array_equal(adapted['lam'],original.step_Lambda_path)
    smooth=p.share_path('declining_half',30)
    r=p.h_transform(source.h_path,source.E_path,smooth)
    assert np.allclose(r['c']+(1-r['c'])*r['p'],source.h_path,rtol=1e-14,atol=0)


def test_reporting_schema_union_and_boundaries(tmp_path):
    p.write_csv(tmp_path/'tiny.csv',[{'a':0,'b':math.inf},{'a':1,'c':.2}])
    rows=p.f3.read_rows(tmp_path/'tiny.csv')
    assert list(rows[0])==['a','b','c'] and rows[1]['c']=='0.2'
    for dep in ['independent','perfect_common','declining_half']:
        assert p.analytic_phase(p.rates(.7,0,0,.03,0,0,.01),dep)=='divergent_eventual_saturation'
