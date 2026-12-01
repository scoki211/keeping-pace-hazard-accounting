"""Validate retained SC-A2 tables; no new scientific trajectories."""
import json
import math
from collections import Counter, defaultdict
from . import pilot as p


def validate():
    cfg=p.config(); root=p.HERE/'outputs'
    execution=json.loads((root/'execution.json').read_text())
    assert execution['status']=='PASS'
    assert execution['scientific_randomness'] is False
    schemas={'endpoints':p.ENDPOINT_SCHEMA,'terminal_bounds':p.BOUND_SCHEMA,
        'terminal_pairs':p.TERMINAL_PAIR_SCHEMA,'grid_pairs':p.PAIR_SCHEMA,
        'decomposition':p.DECOMP_SCHEMA,'decomposition_steps':p.STEP_SCHEMA,
        'retained_paths':p.PATH_SCHEMA,'witnesses':p.WITNESS_SCHEMA}
    counts={'endpoints':840,'terminal_bounds':32,'terminal_pairs':10,
        'grid_pairs':504,'decomposition':36,'decomposition_steps':14400,'retained_paths':16800}
    tables={}
    for name,schema in schemas.items():
        rows=p.read_csv(root/(name+'.csv'));tables[name]=rows
        assert rows and list(rows[0])==schema
        if name in counts: assert len(rows)==counts[name],name
    for row in tables['endpoints']:
        L,S=float(row['Lambda']),float(row['S'])
        assert L>=0 and 0<=S<=1
        assert math.isclose(S,math.exp(-L),abs_tol=1e-15,rel_tol=1e-14)
        assert math.isclose(float(row['common_Lambda'])+float(row['idiosyncratic_Lambda']),L,abs_tol=1e-12,rel_tol=1e-12)
        if row['endpoint']=='destination':
            g=float(row['g']);n=int(row['T']);x=float(row['stop_logC'])
            assert x>=cfg['destination_logC']-cfg['destination_atol']
            assert (n-1)*g<cfg['destination_logC']-cfg['destination_atol']
            assert abs(float(row['overshoot'])-(x-cfg['destination_logC']))<1e-15
    for row in tables['terminal_bounds']:
        lo,hi=float(row['Lambda_infinity_lower']),float(row['Lambda_infinity_upper'])
        slo,shi=float(row['S_infinity_lower']),float(row['S_infinity_upper'])
        assert float(row['finite_Lambda'])<=lo<=hi
        assert 0<=slo<=shi<=float(row['finite_S'])
        assert math.isclose(slo,math.exp(-hi),abs_tol=1e-15)
        assert math.isclose(shi,math.exp(-lo),abs_tol=1e-15)
    for row in tables['terminal_pairs']:
        if row['Lambda_direction']=='increase':assert float(row['Lambda_high_lower'])>float(row['Lambda_low_upper'])
        elif row['Lambda_direction']=='decrease':assert float(row['Lambda_high_upper'])<float(row['Lambda_low_lower'])
    for row in tables['grid_pairs']:
        for kind in ['Lambda','S']:
            delta,tol=float(row['delta_'+kind]),float(row[kind+'_zero_tolerance'])
            expected='numerical_zero' if abs(delta)<=tol else ('increase' if delta>0 else 'decrease')
            assert expected==row[kind+'_direction']
    grouped=defaultdict(list)
    for row in tables['decomposition_steps']:grouped[(row['theta'],row['arm'])].append(row)
    max_error=0.
    for row in tables['decomposition']:
        delta=float(row['delta_Lambda']); steps=grouped[(row['theta'],row['arm'])]
        assert [int(r['t']) for r in steps]==list(range(1,401))
        for a,b in [('danger_first','exposure_second'),('danger_second','exposure_first'),('symmetric_danger','symmetric_exposure')]:
            error=abs(float(row[a])+float(row[b])-delta);max_error=max(max_error,error)
            assert error<=cfg['recovery_atol']
            for key in [a,b]:
                assert abs(math.fsum(float(s[key]) for s in steps)-float(row[key]))<=cfg['recovery_atol']
                for region in ['during','after']:
                    assert abs(math.fsum(float(s[key]) for s in steps if s['window_region']==region)-float(row[key+'_'+region]))<=cfg['recovery_atol']
        assert abs(float(row['F_II'])-float(row['F_IB'])-float(row['F_BI'])+float(row['F_BB'])-float(row['interaction']))<=cfg['recovery_atol']
        assert row['symmetric_exposure_gate_only']=='True'
        closures=[int(s['t']) for s in steps if int(s['E_B'])>int(s['E_I'])]
        assert closures==(list(range(107,120)) if float(row['slowdown'])==0 else [])
    for row in tables['witnesses']:
        count=int(row['E']);assert count.bit_length()==int(row['E_bits'])
        assert (count>2**53)==(row['E_above_2pow53']=='True')
    sources=p.verify_sources()
    result=dict(status='PASS',row_counts={k:len(v) for k,v in tables.items()},
        max_saved_allocation_closure_error=max_error,source_checks=sources,
        endpoint_Lambda_directions={ep:dict(Counter(r['Lambda_direction'] for r in tables['grid_pairs'] if r['endpoint']==ep)) for ep in ['T400','T1000','destination']},
        terminal_directions=dict(Counter(r['Lambda_direction'] for r in tables['terminal_pairs'])),
        validation_scope='Stored CSV algebra, endpoints, gates, bounds, count representation and preserved-source hashes; no new trajectories')
    (root/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return result


if __name__=='__main__':validate()
