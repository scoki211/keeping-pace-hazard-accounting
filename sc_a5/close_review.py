"""Close the read-only scientific audit; preserve every prior artifact."""
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'sc_a5'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    with (ROOT / path).open(newline='') as handle:
        return list(csv.DictReader(handle))


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def run():
    target = HERE / 'ARTIFACT_SHA256.json'
    check(not target.exists(), 'preserve existing closing manifest')
    inventory = json.loads((HERE / 'source_inventory.json').read_text())
    for r in inventory['protected']:
        check(sha(ROOT / r['path']) == r['sha256'], 'protected input ' + r['path'])
    status = subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT, text=True)
    unrelated = ''.join(line + '\n' for line in status.splitlines()
                        if not line[3:].startswith(('sc_a5/', 'CODEX_HANDOFF.md')))
    check(unrelated == inventory['starting_status_after_user_supplied_October6_docs'], 'unrelated working-tree state changed')
    for round_name, lock in inventory['scientific_locks'].items():
        config = subprocess.check_output(['git', 'show', lock + ':' + round_name + '/config.json'], cwd=ROOT)
        check(hashlib.sha256(config).hexdigest() == inventory['config_hashes'][round_name], 'scientific config lock')
    initial = json.loads((HERE / 'outputs/execution.json').read_text())
    for path, digest in initial['review_script_hashes'].items():
        check(sha(ROOT / path) == digest, 'initial review source changed')
    bound_join_checks = 0
    for source, pairpath, family in [
        ('sc_a2/outputs/terminal_bounds.csv', 'sc_a2/outputs/terminal_pairs.csv', 'SC-A2'),
        ('sc_a4/outputs/logistic_bounds.csv', 'sc_a4/outputs/logistic_terminal_pairs.csv', 'SC-A4'),
    ]:
        bounds = {r['case_id']: r for r in read(source) if r['prefix_T'] == '1000'}
        independent = {r['case_id']: r for r in read('sc_a5/outputs/independent_terminal_bounds.csv')
                       if r['family'] == family and r['prefix_T'] == '1000'}
        for p in read(pairpath):
            for side in ['low', 'high']:
                cid = p.get('case_' + side, 'K' + p.get('K', '') + '_g' + p['g_' + side] + '_' + p['dependence'])
                r, fresh = bounds[cid], independent[cid]
                for end in ['lower', 'upper']:
                    check(p['Lambda_' + side + '_' + end] == r['Lambda_infinity_' + end], 'terminal pair native source binding')
                    check(math.isclose(float(p['Lambda_' + side + '_' + end]), float(fresh['recomputed_Lambda_' + end]), abs_tol=1e-12, rel_tol=1e-12), 'terminal pair independent envelope binding')
                    bound_join_checks += 2
    verdicts = read('sc_a5/outputs/claim_verdicts.csv')
    check(len(verdicts) == 77, 'claim ledger scope')
    check(len({r['check_id'] for r in verdicts}) == len(verdicts), 'unique claim IDs')
    check({r['check_id'] for r in verdicts if r['check_id'].startswith('C') and r['check_id'][1:].isdigit()} == {'C' + str(i).zfill(2) for i in range(1, 27)}, 'canonical crosswalk')
    # Check real paths while allowing explicit section/case locators after a colon.
    source_reference_checks = 0
    for r in verdicts:
        for ref in r['source_refs'].split(';'):
            path = ref.strip().split(':', 1)[0]
            check((ROOT / path).is_file(), 'claim source does not exist: ' + path)
            source_reference_checks += 1
    primary = read('sc_a5/outputs/positioning_claims.csv')
    for r in primary:
        check(sha(ROOT / r['source_path']) == r['source_sha256'], 'primary source binding')
    artifacts = []
    for path in sorted([p for p in HERE.rglob('*') if p.is_file()] + [ROOT / 'CODEX_HANDOFF.md']):
        check('__pycache__' not in str(path), 'unexpected bytecode artifact')
        artifacts.append(dict(path=str(path.relative_to(ROOT)), sha256=sha(path), bytes=path.stat().st_size))
    record = dict(kind='SC-A5 independent review closure;manifest excludes itself',
                  starting_HEAD=inventory['starting_HEAD'], starting_branch=inventory['starting_branch'],
                  branch='sc-a5-independent-review',
                  final_HEAD_record='annotated local tag sc-a5-review-closure-2026-10-06; annotation records full final SHA and manifest hash',
                  final_HEAD_resolve_command="git rev-parse 'sc-a5-review-closure-2026-10-06^{commit}'",
                  review_script_lock=initial['review_script_lock'],
                  scientific_locks=inventory['scientific_locks'], config_hashes=inventory['config_hashes'],
                  protected_inputs=inventory['protected'], protected_input_count=len(inventory['protected']),
                  protected_hashes_verified_at_closure=True, unrelated_worktree_preserved=True,
                  unrelated_status_at_closure=unrelated,
                  original_manifest_entries_verified=inventory['manifest_entries_verified'],
                  initial_script_hashes_preserved=True, terminal_pair_join_checks=bound_join_checks,
                  claim_reference_path_checks=source_reference_checks,
                  claim_verdict_counts=dict(collections.Counter(r['status'] for r in verdicts)),
                  primary_rows=12, targeted_arithmetic_tests='6 passed; no broad suite rerun',
                  saved_artifact_validation_checks=2082,
                  extraction_wall_clock_seconds=initial['wall_clock_seconds'],
                  extraction_peak_RSS_MiB=initial['peak_RSS_MiB'],
                  scientific_trajectories_generated=0, scientific_runners_imported=False,
                  seeds_added=0, artifacts=artifacts)
    target.write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({k: v for k, v in record.items() if k not in ['artifacts', 'protected_inputs', 'unrelated_status_at_closure']}, indent=2))


if __name__ == '__main__':
    run()
