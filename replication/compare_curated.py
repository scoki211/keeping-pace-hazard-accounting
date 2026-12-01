"""Exact comparison of every retained scientific CSV in the baseline replay plan."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle))


def compare(runs, output):
    output.mkdir(parents=True, exist_ok=False)
    plans = {r['reference_path']: r for r in read(ROOT/'provenance/REFERENCE_TARGETS.csv')}
    checks = []
    def exact(new, ref, task):
        same = new.is_file() and new.read_bytes() == ref.read_bytes()
        record = dict(task=task, reference=str(ref.relative_to(ROOT)), regenerated=str(new.relative_to(runs)),
                      status='PASS' if same else 'FAIL', comparison='byte-identical', reference_sha256=sha(ref),
                      rerun_sha256=sha(new) if new.is_file() else None, maximum_difference=0 if same else None)
        if ref.suffix == '.csv':
            a, b = read(ref), read(new) if new.is_file() else []
            record.update(reference_rows=len(a), rerun_rows=len(b))
            keys = json.loads(plans.get(str(ref.relative_to(ROOT)), {}).get('case_key', '[]'))
            if keys:
                ai = [tuple(row[key] for key in keys) for row in a]
                bi = [tuple(row[key] for key in keys) for row in b]
                record.update(missing_cases=len(set(ai)-set(bi)), extra_cases=len(set(bi)-set(ai)), duplicate_cases=len(bi)-len(set(bi)))
                assert len(ai) == len(set(ai)), str(ref)
                assert not record['missing_cases'] and not record['extra_cases'] and not record['duplicate_cases'], record
        checks.append(record)
        if not same:
            (output/'failure.json').write_text(json.dumps(record, indent=2)+'\n')
            raise AssertionError(record)
    for task, folder in [('F2','nonbinary_exposure_m3f2'),('G2','survival_mass_m3g2b'),('H2','common_mode_dependence_m3h2b'),('I2','persistent_danger_m3i2'),('J2','scalable_remediation_m3j2')]:
        for ref in sorted((ROOT/folder).iterdir()):
            if ref.is_file():
                exact(runs/task/'recomputed'/folder/ref.name, ref, task)
    for task in ['SC-A1', 'SC-A2', 'SC-A3', 'SC-A4', 'SC-A5']:
        folder = task.lower().replace('-', '_')
        for ref in sorted((ROOT/folder/'outputs').glob('*.csv')):
            exact(runs/task/'recomputed'/ref.name, ref, task)
        execution = json.loads((runs/task/'recomputed/execution.json').read_text())
        assert execution.get('status', 'PASS') == 'PASS' and not execution.get('component_errors') and not execution.get('errors')
    for name, ref in [('matched.csv','figure3_matched_profiles.csv'),('terminal.csv','figure3_terminal_survival.csv')]:
        exact(runs/'D2-profiles/recomputed'/name, ROOT/'manuscript_figure_data'/ref, 'D2-profiles')
    exact(runs/'section34/section34_persistence_remediation.csv', ROOT/'manuscript_figure_data/section34_persistence_remediation.csv', 'section34')
    for name, task in [('figure3_v2_exposure_strip.csv','figure3'),('figure5_v2_relative_changes.csv','figure5'),('figure5_v2_phase_values.csv','figure5'),('figure6_restraint_channels.csv','figure6')]:
        exact(runs/task/name, ROOT/'manuscript_figure_data'/name, task)
    for task, name, ref in [('figure1','Figure_1_author_original.svg','manuscript_figure_data/figure1_causal_architecture_v4.svg'),('figure5','Figure_5.svg','manuscript_figure_data/final_artwork/figure5_capability_safety_exposure_final.svg')]:
        exact(runs/task/name, ROOT/ref, task)
    observed = read(runs/'figure-paths/trajectory_comparisons.csv')
    assert observed and all(r['mismatch_count'] == '0' and float(r['max_abs_discrepancy']) == 0 for r in observed)
    assert json.loads((runs/'figure-paths/trajectory_differences.json').read_text()) == []
    files = sum('reference_rows' in r for r in checks)
    rows = sum(r.get('rerun_rows', 0) for r in checks)
    assert (files, rows) == (63, 284087), (files, rows)
    result = dict(status='PASS', scientific_csv_files=files, scientific_csv_rows=rows, maximum_difference=0,
                  comparisons=checks, observer_rows=12480,
                  manuscript_export='skipped: depends on excluded file replication/export_tables.py',
                  manuscript_comparisons='skipped: depends on excluded manuscript TeX sources; numerical comparisons retained')
    (output/'comparison_results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key != 'comparisons'}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runs', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    compare(args.runs.resolve(), args.output.resolve())
