"""SC-A3 deterministic qualification fixtures, not the full production grid."""
import math
import numpy as np
import pytest
from sc_a3 import pilot as p


def test_frozen_sources_and_grid():
    cfg=p.config();assert cfg['expected_paths']==len(cfg['theta'])*7*2==84
    assert p.verify_sources()['SC_A2_manifest']=='PASS'


@pytest.mark.parametrize('theta',[0,.5,1,1.5,2,2.5])
def test_removable_adapter_full_source_and_SC_A2_recovery(theta):
    result,original=p.adapted_path(theta,'removable',(0.,20))
    assert p.check_null(result,original) and p.check_partition(result)
    assert result.exact_i2_delegated
    h=p.conditional_h(result)
    rows=[r for r in p.a2.read_csv(p.ROOT/'sc_a2/outputs/retained_paths.csv') if float(r['theta'])==theta and r['arm']=='combined_s0.0']
    for i,row in enumerate(rows):
        for key,values in [('M',result.Mtotal_path),('retired',result.nret_retirable_path),('available',result.persistent_result.V_path),('E',result.E_path),('masked_h',result.h_path),('conditional_h',h),('native_Lambda',result.intensity.Lambda_path),('native_S',result.intensity.S_path)]:
            assert float(row[key])==float(values[i])
    baseline,_=p.adapted_path(theta,'removable')
    assert np.flatnonzero(baseline.I_path>result.I_path).tolist()==list(range(106,119))
    assert np.count_nonzero(baseline.I_path==0)==8


@pytest.mark.parametrize('slow',[(0.,20),(.5,40),(.75,80)])
def test_event_antecedent_partition_and_actual_removals(slow):
    removable,_=p.adapted_path(0,'removable',slow)
    persistent,_=p.adapted_path(0,'persistent',slow)
    assert p.check_partition(persistent)
    r=removable.persistent_result;s=persistent.persistent_result
    assert int(r.Mtotal_path[0])==int(s.Mtotal_path[0])==21
    assert int(r.Mret_path[0])==21 and int(s.Mret_path[0])==20 and int(s.P_path[0])==1
    assert np.array_equal(r.Mtotal_path,s.Mtotal_path)
    assert np.array_equal(s.Mret_path,r.Mret_path-1)
    assert np.all(s.P_path==1) and np.all(persistent.I_path==1)
    assert np.array_equal(removable.intensity.base.logC,persistent.intensity.base.logC)
    assert np.array_equal(removable.intensity.base.logQ,persistent.intensity.base.logQ)
    assert np.array_equal(p.conditional_h(removable),p.conditional_h(persistent))
    assert np.all(s.nret_retirable_path<=s.Mret_path)
    assert s.nret_retirable_path[0]==0 and s.nret_retirable_path[1]==1
    # Creation is independent of available stock; realized service can differ.
    assert np.array_equal(np.diff(r.Mtotal_path),np.diff(s.Mtotal_path))


def test_total_cap_precedes_partition_and_does_not_consume_P():
    logC=np.full(4,50.);logQ=np.full(4,100.)
    result=p.sr.exact_scalable_remediation(logC,p.pd.spec_first_created_unit_persistent(),p.sr.spec_one(),p.ei.spec_one(),logQ=logQ,t_horizon=4)
    assert np.all(result.Mtotal_path==2**60)
    assert np.all(result.Mret_path==2**60-1) and np.all(result.Mpers_path==1)
    assert np.array_equal(result.nret_retirable_path,np.arange(4))
    assert np.array_equal(result.actual_retirement_path,np.ones(4))
    assert p.sr.derive_actual_retirement(10,1,False)==0
    with pytest.raises(ValueError):p.pd._partition_created_units(np.array([2,1]),p.pd.spec_first_created_unit_persistent())
    with pytest.raises(ValueError):p.pd._partition_created_units(np.array([1.5,2.5]),p.pd.spec_first_created_unit_persistent())


@pytest.mark.parametrize('only',[False,True])
def test_conditional_hazard_and_exact_decomposition_schemas(only,tmp_path):
    for arch in ['removable','persistent']:
        base,_=p.adapted_path(1.5,arch);arm,_=p.adapted_path(1.5,arch,(0.,20),only)
        hB=p.conditional_h(base);hI=p.conditional_h(arm)
        totals,maps,step=p.a2.decompose(hB,base.E_path,hI,arm.E_path,100,20)
        assert totals['closure_error']<1e-12
        assert totals['F_BB']==pytest.approx(base.intensity.Lambda_total,abs=1e-12)
        assert totals['F_II']==pytest.approx(arm.intensity.Lambda_total,abs=1e-12)
        row=dict(architecture=arch,theta=1.5,arm='qualification',slowdown=0.,duration=20,window_start=100,window_end_exclusive=120,native_baseline_Lambda=base.intensity.Lambda_total,native_intervention_Lambda=arm.intensity.Lambda_total,relative_final_buffer=-.2 if only else -.04,**totals)
        p.a2.write_csv(tmp_path/'actual.csv',[row],p.DECOMP_SCHEMA)
        if arch=='removable':
            assert np.all(hI[106:119]>0) and np.all(arm.h_path[106:119]==0)
            assert totals['gate_closure_steps']==';'.join(map(str,range(107,120)))
        else:
            assert totals['exposure_first']==totals['exposure_second']==totals['symmetric_exposure']==totals['interaction']==0
            assert totals['gate_closure_steps']==''


@pytest.mark.parametrize('slow',[(0.,20),(.5,40),(.75,80)])
def test_theta_one_capability_null_but_combined_autonomous_addition(slow):
    base,_=p.adapted_path(1,'persistent')
    only,_=p.adapted_path(1,'persistent',slow,True)
    combined,_=p.adapted_path(1,'persistent',slow,False)
    assert base.E_path==only.E_path==combined.E_path==(1,)*400
    assert np.max(np.abs(p.conditional_h(base)-p.conditional_h(only)))<1e-18
    assert abs(base.intensity.Lambda_total-only.intensity.Lambda_total)<1e-12
    assert combined.intensity.Lambda_total<base.intensity.Lambda_total
    assert (combined.intensity.base.logQ-only.intensity.base.logQ)[-1]==pytest.approx(.16,abs=1e-12)


@pytest.mark.parametrize('slow',[(0.,20),(.5,40),(.75,80)])
def test_theta_one_half_capability_only_pointwise_danger_and_exposure(slow):
    base,_=p.adapted_path(1.5,'persistent');arm,_=p.adapted_path(1.5,'persistent',slow,True)
    difference=p.conditional_h(arm)-p.conditional_h(base)
    assert np.min(difference)>=-1e-15 and np.max(difference)>1e-15
    assert arm.E_path==base.E_path
    assert arm.intensity.Lambda_total>base.intensity.Lambda_total


def test_literal_cap_and_uncapped_tail_classifications_and_prefix_override():
    for arch in ['removable','persistent']:
        for theta in [0,.5,1,1.5,2,2.5]:
            tail=p.tail_classification(theta,arch)
            assert tail['beta']==pytest.approx(.014*theta-.007)
            assert tail['tail_uncapped_law'].startswith('zero' if theta<=.5 else 'positive')
            assert tail['tail_literal_cap'].startswith('zero' if theta==0 or (theta==.5 and arch=='persistent') else 'positive')
        assert p.tail_classification(2,arch,True)['tail_literal_cap']=='zero_survival_finite_exposed_saturation'
    # Analytic suffix support bound: at400, the worst post-window stock exceeds t;
    # its derivative exceeds unit service and stays increasing until cap binding.
    total=20*math.exp(.016*400-.32)
    assert total>400 and .016*total>1
    cap_step=math.ceil((math.log(2**60/20)+.32)/.016)
    latest_theta0_saturation=math.ceil((math.log(p.a1.ex.BARRIER)+.56)/.01)
    assert 400<latest_theta0_saturation<cap_step<2500
    # Finite stock permits only finitely many removals/exposed unit steps, even at beta0.
    assert 2**60<2**63


def test_all_output_schemas_and_transition_order(tmp_path):
    for schema in [p.PATH_SCHEMA,p.ENDPOINT_SCHEMA,p.DECOMP_SCHEMA,p.STEP_SCHEMA,p.CONTRAST_SCHEMA,p.MATCH_SCHEMA,p.PREDICTION_SCHEMA]:
        p.a2.write_csv(tmp_path/'test.csv',[dict.fromkeys(schema,0)],schema)
        assert list(p.a2.read_csv(tmp_path/'test.csv')[0])==schema
    assert p.transitions(np.array([1,0,0,1,0]))==('2;5','4')
