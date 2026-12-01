"""Stored CSV qualification; no new scientific paths."""
import json
import math
from collections import defaultdict,Counter
from . import pilot as p


def validate():
    root=p.HERE/'outputs';cfg=p.config();record=json.loads((root/'execution.json').read_text());assert record['status']=='PASS'
    tables={}
    for name,schema,count in [('paths',p.PATH_SCHEMA,33600),('endpoints',p.ENDPOINT_SCHEMA,84),('decomposition',p.DECOMP_SCHEMA,72),('decomposition_steps',p.STEP_SCHEMA,28800),('contrasts',p.CONTRAST_SCHEMA,36),('stock_matches',p.MATCH_SCHEMA,42),('predictions',p.PREDICTION_SCHEMA,72)]:
        rows=p.a2.read_csv(root/(name+'.csv'));assert len(rows)==count and list(rows[0])==schema;tables[name]=rows
    grouped=defaultdict(list);allocation_steps=defaultdict(list)
    for r in tables['paths']:grouped[(r['architecture'],r['theta'],r['arm'])].append(r)
    for r in tables['decomposition_steps']:allocation_steps[(r['architecture'],r['theta'],r['arm'])].append(r)
    old={(r['theta'],r['arm'],r['t']):r for r in p.a2.read_csv(p.ROOT/'sc_a2/outputs/retained_paths.csv')}
    recovered=0
    for key,rows in grouped.items():
        assert [int(r['t']) for r in rows]==list(range(1,401))
        previous_created=previous_retired=0;previous_L=0.
        for r in rows:
            total=int(r['total_created']);retired=int(r['retired_before']);R=int(r['R']);P=int(r['P']);E=int(r['E'])
            assert total==int(r['retirable_created'])+int(r['persistent_created'])<=2**60
            assert total-previous_created==int(r['new_created'])>=0
            assert retired==previous_retired and R==int(r['retirable_created'])-retired
            assert P==int(r['persistent_created']) and int(r['V'])==R+P
            assert E==int(r['I'])==int(R+P>0) and int(r['L'])==1
            assert int(r['removed_after'])==min(R,1)*E
            assert int(r['retired_after'])==retired+int(r['removed_after'])
            h=float(r['conditional_h']);assert float(r['masked_h'])==(h if E else 0.)
            L=float(r['native_Lambda']);assert math.isclose(L-previous_L,float(r['step_Lambda']),abs_tol=1e-15)
            assert math.isclose(float(r['native_S']),math.exp(-L),rel_tol=1e-12,abs_tol=1e-15)
            if key[0]=='persistent':assert P==1 and E==1
            else:
                assert P==0;prior=old[(r['theta'],r['arm'],r['t'])]
                for k in ['logC','logQ','C','Q','E','masked_h','conditional_h','native_Lambda','native_S']:assert r[k]==prior[k],k
                for a,b in [('total_created','M'),('retired_before','retired'),('V','available')]:assert int(r[a])==int(prior[b])
                recovered+=1
            previous_created=total;previous_retired=int(r['retired_after']);previous_L=L
    for r in tables['endpoints']:
        rows=grouped[(r['architecture'],r['theta'],r['arm'])];final=rows[-1]
        assert float(r['Lambda'])==float(final['native_Lambda']) and float(r['S'])==float(final['native_S'])
        assert float(r['logS'])==-float(r['Lambda'])
        assert math.isclose(float(r['RMST']),1+math.fsum(float(x['native_S']) for x in rows[:-1]),abs_tol=1e-12)
        assert int(r['removed_total'])==int(r['retired_final'])==sum(int(x['removed_after']) for x in rows)
        assert int(r['exposure_count'])==sum(int(x['E']) for x in rows)
        assert int(r['initial_created'])==21
        assert r['closed_steps']==';'.join(x['t'] for x in rows if x['E']=='0')
        baseline=next(b for b in tables['endpoints'] if b['architecture']==r['architecture'] and b['theta']==r['theta'] and b['arm']=='baseline')
        assert abs(float(r['delta_Lambda'])-(float(r['Lambda'])-float(baseline['Lambda'])))<=1e-12
    max_error=0.
    for r in tables['decomposition']:
        rows=allocation_steps[(r['architecture'],r['theta'],r['arm'])];delta=float(r['delta_Lambda'])
        for a,b in [('danger_first','exposure_second'),('danger_second','exposure_first'),('symmetric_danger','symmetric_exposure')]:
            error=abs(float(r[a])+float(r[b])-delta);max_error=max(max_error,error);assert error<1e-12
        for k in p.ALLOCATION_KEYS:
            assert abs(float(r[k])-math.fsum(float(s[k]) for s in rows))<1e-12
        for k in ['danger_first','danger_second','symmetric_danger','exposure_first','exposure_second','symmetric_exposure']:
            for region in ['during','after']:
                assert abs(float(r[k+'_'+region])-math.fsum(float(s[k]) for s in rows if s['window_region']==region))<1e-12
            assert all(abs(float(s[k]))<1e-12 for s in rows if s['window_region']=='before')
        closures=[int(s['t']) for s in rows if int(s['E_B'])>int(s['E_I'])]
        expected=list(range(107,120)) if r['architecture']=='removable' and float(r['slowdown'])==0 else []
        assert closures==expected
        if r['architecture']=='persistent':assert all(float(r[k])==0 for k in ['exposure_first','exposure_second','symmetric_exposure','interaction'])
    for r in tables['contrasts']:
        assert abs(float(r['delta_change'])-(float(r['delta_persistent'])-float(r['delta_removable'])))<1e-12
        for k in p.ALLOCATION_KEYS:assert abs(float(r[k+'_change'])-(float(r[k+'_persistent'])-float(r[k+'_removable'])))<1e-12
        assert abs(float(r['symmetric_danger_change'])+float(r['symmetric_exposure_change'])-float(r['delta_change']))<1e-12
    for r in tables['stock_matches']:
        assert all(float(r[k])==0 for k in ['max_logC_error','max_logQ_error','max_conditional_h_error','max_created_error'])
        removable=grouped[('removable',r['theta'],r['arm'])]
        expected=';'.join(s['t'] for s in removable if s['E']=='0')
        assert r['extra_exposure_steps']==expected
    result=dict(status='PASS',row_counts={k:len(v) for k,v in tables.items()},SC_A2_bitwise_recovered_path_rows=recovered,max_saved_allocation_closure_error=max_error,source_checks=p.verify_sources(),persistent_intervention_directions=dict(Counter(r['direction'] for r in tables['predictions'] if r['architecture']=='persistent')),scope='Stored source conservation, timing, recovery, endpoint identities, attribution, contrast and support checks; no new trajectories')
    (root/'validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':validate()
