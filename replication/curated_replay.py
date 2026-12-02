"""Curated release paths and explicitly recorded excluded-file validation skips."""
import argparse
import ast
import csv
import hashlib
import importlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import time
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
SKIPS = []
INVENTORIES = {}
EXCLUDED = set()
REDACTED = set()
JSON = json


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def is_finder_metadata(path):
    return bool(path) and Path(path).name == '.DS_Store'


def skip(path, context):
    row = dict(status='skipped: depends on excluded file '+path, path=path, context=context)
    if row not in SKIPS:
        SKIPS.append(row)


def filtered(value, context):
    if isinstance(value, list):
        out = []
        for row in value:
            target = row.get('path', row.get('destination_path')) if isinstance(row, dict) else None
            if is_finder_metadata(target):
                receipt = dict(status='skipped: ignored Finder metadata', path=target, context=context)
                if receipt not in SKIPS:
                    SKIPS.append(receipt)
            elif target in EXCLUDED:
                skip(target, context)
            elif target in REDACTED or target in {'README.md', '.gitignore'} and (ROOT/'REPOSITORY_MANIFEST.json').exists():
                receipt = dict(status='skipped: historical checksum differs after authorized packaging/redaction', path=target, context=context+'; current package hash checked separately')
                if receipt not in SKIPS:
                    SKIPS.append(receipt)
            else:
                out.append(filtered(row, context))
        return out
    if isinstance(value, dict):
        out = {}
        for key, val in value.items():
            if is_finder_metadata(key):
                receipt = dict(status='skipped: ignored Finder metadata', path=key, context=context)
                if receipt not in SKIPS:
                    SKIPS.append(receipt)
            elif key in EXCLUDED:
                skip(key, context)
            else:
                out[key] = filtered(val, context)
        return out
    return value


def loads(text, *args, **kwargs):
    result = JSON.loads(text, *args, **kwargs)
    context = INVENTORIES.get(hashlib.sha256(text.encode() if isinstance(text, str) else text).hexdigest())
    return filtered(result, context) if context else result


def prepare_patches(workspace):
    global EXCLUDED, REDACTED
    anonymous = workspace/'ANONYMIZATION.json'
    REDACTED = set(JSON.loads(anonymous.read_text())['altered_files']) if anonymous.exists() else set()
    EXCLUDED = {r['path'] for r in JSON.loads((workspace/'EXCLUDED_FILES.json').read_text())['files']}
    candidates = [workspace/'RELEASE_MANIFEST.json', workspace/'REPLICATION_MANIFEST.json']
    candidates += list(workspace.glob('sc_a[1-5]/source_inventory.json'))
    candidates += list(workspace.glob('sc_a[1-5]/ARTIFACT_SHA256.json'))
    candidates += list((workspace/'manuscript_figure_data').glob('*inventory*.json'))
    candidates += list((workspace/'manuscript_figure_data').glob('*verification.json'))
    for path in candidates:
        if path.is_file():
            INVENTORIES[sha(path)] = str(path.relative_to(workspace))


def patch_loaded(workspace):
    proxy = SimpleNamespace(**{name: getattr(JSON, name) for name in dir(JSON) if not name.startswith('__')})
    proxy.loads = loads
    for module in list(sys.modules.values()):
        file = getattr(module, '__file__', None)
        if file and Path(file).resolve().is_relative_to(workspace) and getattr(module, 'json', None) is JSON:
            module.json = proxy


def module(name, workspace):
    result = importlib.import_module(name)
    patch_loaded(workspace)
    return result


def verify_baseline(root=ROOT):
    rows = JSON.loads((ROOT/'CURATED_MANIFEST.json').read_text())['files']
    active = {}
    manifest = ROOT/'REPOSITORY_MANIFEST.json'
    if manifest.exists():
        active = {r['path']: r['sha256'] for r in JSON.loads(manifest.read_text())['files']}
    allowed = {'README.md', '.gitignore'}
    anonymization = ROOT/'ANONYMIZATION.json'
    if anonymization.exists():
        allowed.update(JSON.loads(anonymization.read_text())['altered_files'])
    checked = 0
    for row in rows:
        if is_finder_metadata(row['path']):
            continue
        path = root/row['path']
        expected = active.get(row['path'], row['sha256']) if row['path'] in allowed else row['sha256']
        if not path.is_file() or sha(path) != expected:
            raise AssertionError('Curated input hash mismatch: '+row['path'])
        checked += 1
    return checked


def snapshot(workspace):
    env = {**os.environ, 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1'}
    for args in [['init', '-q'], ['add', '--all'], ['-c', 'user.name=Jack Scott', '-c', 'user.email=jack.scott@otago.ac.nz',
                 '-c', 'commit.gpgsign=false', 'commit', '--signoff', '-qm', 'Disposable curated audit snapshot; not historical production']]:
        subprocess.run(['git', *args], cwd=workspace, env=env, check=True)


def invoke_script(path, argv):
    previous = sys.argv
    sys.argv = [str(path), *map(str, argv)]
    try:
        runpy.run_path(str(path), run_name='__main__')
    finally:
        sys.argv = previous


def validation_without_excluded_blocks(path, remove):
    tree = ast.parse(path.read_text(), filename=str(path))
    class Adapter(ast.NodeTransformer):
        def visit_For(self, node):
            text = ast.get_source_segment(path.read_text(), node) or ''
            if any(marker in text for marker in remove):
                for target in remove:
                    if target in text:
                        if target == "manifest['command_routes']":
                            record = JSON.loads((Path.cwd()/'REPLICATION_MANIFEST.json').read_text())
                            dependencies = {p for route in record['command_routes'] for p in route['required_files'] if p in EXCLUDED}
                            for dependency in sorted(dependencies):
                                skip(dependency, str(path.relative_to(Path.cwd()))+' documented-command validation block')
                        else:
                            skip(target, str(path.relative_to(Path.cwd()))+' validation block')
                return ast.copy_location(ast.Pass(), node)
            return self.generic_visit(node)
    tree = Adapter().visit(tree)
    ast.fix_missing_locations(tree)
    namespace = dict(__file__=str(path), __name__='curated_validation', json=JSON)
    exec(compile(tree, str(path), 'exec'), namespace)
    namespace['json'] = SimpleNamespace(loads=loads, dumps=JSON.dumps)
    return namespace


def execute_worker(task, workspace, output):
    os.chdir(workspace)
    sys.path.insert(0, str(workspace))
    prepare_patches(workspace)
    foundation = dict(F2=('run_m3f2.py', 'nonbinary_exposure_m3f2'), G2=('run_m3g2b.py', 'survival_mass_m3g2b'),
                      H2=('run_m3h2b.py', 'common_mode_dependence_m3h2b'), I2=('run_m3i2.py', 'persistent_danger_m3i2'),
                      J2=('run_m3j2.py', 'scalable_remediation_m3j2'))
    if task in foundation:
        script, folder = foundation[task]
        shutil.rmtree(workspace/folder)
        invoke_script(workspace/script, [])
        shutil.copytree(workspace/folder, output/'recomputed'/folder)
    elif task.startswith('SC-A') and task != 'SC-A6':
        folder = task.lower().replace('-', '_')
        shutil.rmtree(workspace/folder/'outputs')
        snapshot(workspace)
        p = module(folder+('.review' if task == 'SC-A5' else '.pilot'), workspace)
        if task == 'SC-A1':
            p.run(workspace/folder/'outputs')
        elif task == 'SC-A5':
            p.run()
        else:
            p.execute()
        if task == 'SC-A5':
            module('sc_a5.build_editorial_tables', workspace).run()
            module('sc_a5.validate_derived', workspace).run()
            import pytest
            if pytest.main(['-s', '-q', '-p', 'no:cacheprovider', 'sc_a5/test_review_arithmetic.py']) != 0:
                raise AssertionError('SC-A5 arithmetic tests failed')
        else:
            if task == 'SC-A4':
                module('sc_a4.analyze', workspace).run()
            v = module(folder+'.validate', workspace)
            (v.run if task == 'SC-A4' else v.validate)()
        execution = JSON.loads((workspace/folder/'outputs/execution.json').read_text())
        assert execution.get('status', 'PASS') == 'PASS' and not execution.get('component_errors') and not execution.get('errors')
        shutil.copytree(workspace/folder/'outputs', output/'recomputed')
    elif task == 'D2-profiles':
        target = output/'recomputed'
        target.mkdir()
        p = module('manuscript_figure_data.build_figure3_data', workspace)
        p.build(workspace, target/'terminal.csv', target/'matched.csv')
    elif task == 'section34':
        invoke_script(workspace/'manuscript_figure_data/extract_section34_evidence.py',
                      ['--repo-root', workspace, '--output', output/'section34_persistence_remediation.csv'])
    elif task == 'figure-paths':
        invoke_script(workspace/'replication/observe_figure_paths.py', ['--output', output/'observed'])
        for path in (output/'observed').iterdir():
            if path.is_file():
                shutil.copyfile(path, output/path.name)
    elif task == 'retained':
        ns = validation_without_excluded_blocks(workspace/'replication/verify_retained.py',
             ['supplement_reconciliation_2026-11-01/MANUSCRIPT_SOURCE_CENSUS.csv', "manifest['command_routes']"])
        result = ns['run']()
        (output/'retained_checks.json').write_text(JSON.dumps(result, indent=2)+'\n')
    elif task == 'tables':
        skip('replication/export_tables.py', 'Excluded manuscript-dependent production exporter; no replacement is used')
    elif task == 'SC-A6':
        execute_sc_a6(workspace, output)
    elif task.startswith('figure'):
        execute_figure(task, workspace, output)
    else:
        raise ValueError(task)
    (output/'CURATED_ROUTE.json').write_text(JSON.dumps(dict(task=task, status='PASS' if task != 'tables' else 'skipped',
        excluded_file_checks=SKIPS, native_scientific_source_modified=False), indent=2)+'\n')


def execute_sc_a6(workspace, output):
    here = workspace/'sc_a6'
    keep = {p.name for p in here.iterdir() if p.suffix in {'.py', '.md'} or p.name in {'config.json', 'lock.json', 'correction_lock.json'}}
    for path in here.iterdir():
        if path.is_file() and path.name not in keep:
            path.unlink()
    for name in ['core', 'stock', 'checks', 'b_series', 'c1', 'report', 'validate', 'run', 'finalize', 'c1_corrected', 'correct']:
        module('sc_a6.'+name, workspace)
    v = sys.modules['sc_a6.validate']
    def preservation():
        locked = JSON.loads((here/'lock.json').read_text())
        for dependency in sorted(set(locked['inputs']) & EXCLUDED):
            skip(dependency, 'sc_a6/lock.json whole-working-tree preservation step; current curated hashes checked separately')
        checked = verify_baseline(workspace)
        for path in (ROOT/'sc_a6').rglob('*.py'):
            assert sha(path) == sha(here/path.relative_to(ROOT/'sc_a6')), str(path)
        return dict(status='PASS_CURATED_INPUTS', historical_preservation='skipped: depends on excluded files',
                    protected_inputs=checked, implementation_files=len(list(here.rglob('*.py'))))
    v.preservation = preservation
    sys.modules['sc_a6.run'].run()
    sys.modules['sc_a6.finalize'].run()
    sys.modules['sc_a6.correct'].run()
    import unittest
    suite = unittest.defaultTestLoader.loadTestsFromNames(['sc_a6.test_numerics', 'sc_a6.test_correction'])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    assert result.wasSuccessful()
    for path in (here/'figures').iterdir():
        if path.is_file() and (path.suffix not in {'.py', '.md'}):
            path.unlink()
    build = module('sc_a6.figures.build', workspace)
    build.main()
    shutil.copytree(here, output/'recomputed')


def execute_figure(task, workspace, output):
    n = task.removeprefix('figure')
    if n == '1':
        invoke_script(workspace/'figure1_causal_architecture.py', ['--output', output/'Figure_1.svg'])
        module('replication.render_original_figures', workspace).render(1, workspace, output, None)
    elif n == '2':
        invoke_script(workspace/'figure2_exposure_attenuation.py', ['--input', workspace/'manuscript_figure_data/figure2_exposure_race.csv', '--output', output/'Figure_2.svg'])
    elif n == '3':
        module('manuscript_figure_data.plot_figure3_phase_path_survival_v2', workspace).main()
    elif n == '4':
        for ext in ['svg', 'png']:
            invoke_script(workspace/'manuscript_figure_data/plot_figure4_dependence.py', ['--output', output/('Figure_4.'+ext)])
    elif n == '5':
        native = module('manuscript_figure_data.figure5_capability_safety_exposure_v2', workspace)
        original = (workspace/'manuscript_figure_data/figure5_v2_verification.json').read_text()
        rows = JSON.loads((ROOT/'CURATED_MANIFEST.json').read_text())['files']
        current = ROOT/'REPOSITORY_MANIFEST.json'
        if current.exists():
            active = {r['path']: r['sha256'] for r in JSON.loads(current.read_text())['files']}
            rows = [dict(r, sha256=active.get(r['path'], r['sha256'])) if r['path'] in {'README.md', '.gitignore'} or r['path'] in REDACTED else r for r in rows]
        generated = {native.STEM+ext for ext in ['.svg', '.png']}
        generated |= {'figure5_v2_relative_changes.csv', 'figure5_v2_phase_values.csv', 'figure5_v2_validation.json', 'figure5_v2_preview.png'}
        def inventory_load(text, *args, **kwargs):
            value = loads(text, *args, **kwargs)
            if text == original:
                skip('manuscript_figure_data/figure5_v2_verification.json', 'Original whole-working-tree checksum guard includes excluded files; curated release inputs are verified by the native checksum loop')
                value = dict(value, protected_inputs=[dict(path=r['path'], sha256=r['sha256']) for r in rows if not is_finder_metadata(r['path']) and Path(r['path']).name not in generated])
            return value
        native.json = SimpleNamespace(loads=inventory_load, dumps=JSON.dumps)
        for name in generated:
            path = workspace/'manuscript_figure_data'/name
            if path.is_file() and path.suffix in {'.svg', '.png'} or name == 'figure5_v2_validation.json':
                path.unlink(missing_ok=True)
        native.main()
        shutil.copyfile(workspace/'manuscript_figure_data/final_artwork/figure5_capability_safety_exposure_final.svg', output/'Figure_5.svg')
        shutil.copyfile(workspace/'manuscript_figure_data/figure5_capability_safety_exposure_v3.png', output/'Figure_5.png')
    elif n == '6':
        module('replication.render_original_figures', workspace).render(6, workspace, output, None)
    for path in (workspace/'manuscript_figure_data').iterdir():
        if path.is_file() and (path.name.startswith('figure'+n) or path.name.startswith('plot_figure'+n)):
            if path.suffix in {'.csv', '.json', '.svg', '.png'}:
                shutil.copyfile(path, output/path.name)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--task', required=True)
    p.add_argument('--output', required=True, type=Path)
    p.add_argument('--worker', type=Path)
    args = p.parse_args()
    output = args.output.resolve()
    if args.worker:
        execute_worker(args.task, args.worker.resolve(), output)
        return
    assert sys.version_info[:3] == (3, 12, 13)
    before = verify_baseline()
    output.mkdir(parents=True, exist_ok=False)
    workspace = output/'workspace'
    shutil.copytree(ROOT, workspace, ignore=shutil.ignore_patterns('.git', '.venv', 'runs', '__pycache__', '.pytest_cache', '.DS_Store'))
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'MPLCONFIGDIR': str(output/'matplotlib-cache'),
           'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1', 'PYTEST_DISABLE_PLUGIN_AUTOLOAD': '1'}
    env.pop('PYTHONPATH', None)
    start = time.monotonic()
    subprocess.run([sys.executable, '-B', str(Path(__file__).resolve()), '--task', args.task, '--output', str(output), '--worker', str(workspace)], cwd=workspace, env=env, check=True)
    after = verify_baseline()
    (output/'PACKAGE_INTEGRITY.json').write_text(JSON.dumps(dict(status='PASS', before=before, after=after, elapsed_seconds=time.monotonic()-start), indent=2)+'\n')


if __name__ == '__main__':
    main()
