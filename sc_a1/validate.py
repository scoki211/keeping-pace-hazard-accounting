"""Validate one retained SC-A1 execution using stored tables; never rerun science."""
import csv
import json
import math
from pathlib import Path
import numpy as np
from sc_a1 import pilot as p

HERE=Path(__file__).resolve().parent

def validate(output=HERE/'outputs'):
    rows=list(csv.DictReader((output/'cases.csv').open()))
    assert len(rows)==312 and len({(r['cell_id'],r['T']) for r in rows})==312
    assert len({r['cell_id'] for r in rows if r['family']=='primary'})==144
    initials=list(csv.DictReader((output/'initial_conditions.csv').open()))
    assert len(initials)==156 and {float(r['marginal_hazard']) for r in initials}=={1e-4}
    for r in rows:
        rates={k:float(r[k]) for k in ['beta','eta','common_margin','independent_margin','declining_margin']}
        assert r['analytic_phase']==p.analytic_phase(rates,r['dependence'])
        L,S=float(r['Lambda_T']),float(r['S_T'])
        assert math.isclose(L,float(r['common_Lambda'])+float(r['idiosyncratic_Lambda']),rel_tol=1e-12,abs_tol=1e-12)
        assert math.isclose(S,math.exp(-L),rel_tol=1e-12,abs_tol=0.)
        assert 1<=float(r['RMST_steps'])<=int(r['T'])
        assert float(r['terminal_S_lower'])<=float(r['terminal_S_upper'])<=S+1e-12
        if r['dependence']=='declining_half' and float(r['beta'])==0 and float(r['eta'])==0:
            assert r['analytic_phase']=='divergent_constant_marginal' and float(r['declining_margin'])>=0
    # Check saved path sums, integer exposure, monotonicity and checkpoint joins.
    grouped={}
    with (output/'trajectories.csv').open() as handle:
        for r in csv.DictReader(handle): grouped.setdefault(r['cell_id'],[]).append(r)
    for cell,rr in grouped.items():
        assert [int(r['t']) for r in rr]==list(range(1,1001))
        lam=np.array([float(r['common_step_Lambda'])+float(r['idiosyncratic_step_Lambda']) for r in rr])
        cumulative=np.array([float(r['cumulative_Lambda']) for r in rr])
        surv=np.array([float(r['S']) for r in rr])
        assert np.array_equal(np.cumsum(lam),cumulative)
        assert (np.diff(cumulative)>=0).all() and (np.diff(surv)<=0).all()
        spec=next(r for r in rows if r['cell_id']==cell)
        for r in rr:
            t=int(r['t']);g=float(spec['g']);k=float(spec['exposure_elasticity']);e=int(r['E'])
            assert e==(10 if k==0 else math.ceil(10*math.exp(k*(g*t))))
        for endpoint in [r for r in rows if r['cell_id']==cell]:
            T=int(endpoint['T']);assert float(endpoint['Lambda_T'])==cumulative[T-1]
            assert math.isclose(float(endpoint['RMST_steps']),1+sum(surv[:T-1]),rel_tol=1e-13)
    # Exact finite controls and exposure-free common multiplicity null.
    for dep in ['independent','perfect_common']:
        rr=[r for r in rows if r['family']=='control' and float(r['theta'])==1 and r['dependence']==dep and r['T']=='1000']
        assert len({r['Lambda_T'] for r in rr})==1
    for theta in [0,.5,1,1.5,2,2.5]:
        for g in [.01,.02,.03]:
            rr=[r for r in rows if r['family']=='primary' and float(r['theta'])==theta and float(r['g'])==g and r['dependence']=='perfect_common' and r['T']=='1000']
            assert len(rr)==2 and rr[0]['Lambda_T']==rr[1]['Lambda_T']
    retained=list(csv.DictReader((output/'retained_cases.csv').open()))
    assert len(retained)==42
    benchmarks={0.:.85933358067422461,.5:.85686472271138747,.75:.85549461317266495}
    for s,S in benchmarks.items():
        r=next(r for r in retained if float(r['theta'])==0 and r['arm']==f'combined_s{s}')
        assert abs(float(r['S_T'])-S)<=1e-12
    checks={'status':'PASS','case_completeness':True,'shared_initial_hazard':True,'account_reconstruction':True,
            'saved_path_checkpoint_RMST_consistency':True,'exposure_integer_ceil':True,'analytic_classification_independent_of_horizon':True,
            'common_account_divergence_witness':True,'control_theta1_exact_g_null':True,'perfect_common_multiplicity_exact_null':True,
            'retained_Figure3_endpoints':True,'source_hashes':p.verify_source_hashes()}
    (output/'validation.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(json.dumps(checks,indent=2))
    return checks

if __name__=='__main__':validate()
