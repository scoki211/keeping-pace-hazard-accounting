"""Local full SC-A1--A4 replay with original entry points and preservation gates.

Requires the historical research tree for out-of-package preservation inputs.
External reference PDFs are linked for read-only hashing, never copied. Historical
artwork can be recovered only from an exact-hash matching local Git object. This
is an explicitly local dependency-assisted route, not standalone portability.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from replication.prepare_outputs import fresh_workspace


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def requirements(family):
    level = int(family[-1])
    entries = {}
    def add(row):
        path = row['path']
        if Path(path).is_absolute() or '..' in Path(path).parts:
            raise ValueError('Unsafe historical dependency: ' + path)
        if path in entries and entries[path]['sha256'] != row['sha256']:
            raise ValueError('Conflicting historical checks: ' + path)
        entries[path] = row
    for index in range(1, level + 1):
        folder = ROOT / f'sc_a{index}'
        inv = json.loads((folder / 'source_inventory.json').read_text())
        for row in inv['sources'] + inv['local_preservation']:
            add(row)
        if index < level:
            for row in json.loads((folder / 'ARTIFACT_SHA256.json').read_text()):
                add(row)
    return entries


def recover_blob(source, expected, destination):
    # Read the local object database only: no fetch, checkout, Git-tree mutation or remote.
    listing = subprocess.check_output([
        'git', 'cat-file', '--batch-all-objects',
        '--batch-check=%(objectname) %(objecttype) %(objectsize)'], cwd=source, text=True)
    for line in listing.splitlines():
        oid, kind, size = line.split()
        if kind != 'blob' or not 100000 < int(size) < 2000000:
            continue
        data = subprocess.check_output(['git', 'cat-file', 'blob', oid], cwd=source)
        if hashlib.sha256(data).hexdigest() == expected:
            destination.write_bytes(data)
            return oid
    raise FileNotFoundError('No exact historical Git blob for ' + str(destination))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--family', required=True, choices=['SC-A1', 'SC-A2', 'SC-A3', 'SC-A4'])
    p.add_argument('--historical-source-root', required=True, type=Path)
    p.add_argument('--output', required=True, type=Path)
    args = p.parse_args()
    source = args.historical_source_root.resolve()
    if source == ROOT or not (source / '.git').is_dir():
        raise ValueError('Provide the distinct readable original research tree')
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', GIT_CONFIG_NOSYSTEM='1',
               GIT_CONFIG_GLOBAL=os.devnull)
    subprocess.run([sys.executable, '-B', str(ROOT / 'replication/verify_retained.py'),
                    '--hashes-only'], check=True, env=env)
    output, workspace = fresh_workspace(args.output)
    receipts = []
    for relative, row in sorted(requirements(args.family).items()):
        target = workspace / relative
        if target.is_file():
            if digest(target) != row['sha256']:
                raise ValueError('Packaged input differs from historical guard: ' + relative)
            mode = 'unchanged_packaged_file'
            origin = str(ROOT / relative)
        else:
            original = source / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if original.is_file():
                if digest(original) != row['sha256']:
                    raise ValueError('Original input differs from historical guard: ' + relative)
                # Preserve the exclusion of reference PDFs from the replication repository.
                # These scripts only read/hash them; no PDF processing or writing occurs.
                if relative.endswith('.pdf'):
                    target.symlink_to(original)
                    mode = 'external_reference_read_only_hash_link'
                else:
                    shutil.copyfile(original, target)
                    mode = 'historical_preservation_input_copied_to_disposable_workspace'
                origin = str(original)
            elif relative == 'manuscript_figure_data/figure4_dependence.svg':
                oid = recover_blob(source, row['sha256'], target)
                mode = 'exact_historical_artwork_recovered_from_local_git_blob'
                origin = oid
            else:
                raise FileNotFoundError('Required original preservation input: ' + relative)
        if digest(target) != row['sha256']:
            raise ValueError('Restored dependency hash mismatch: ' + relative)
        receipts.append(dict(path=relative,sha256=row['sha256'],mode=mode,origin=origin))
    (output / 'dependency_receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
    folder = args.family.lower().replace('-', '_')
    # SC-A3/SC-A4 have fixed no-overwrite output paths. Remove only its disposable copy.
    if args.family in ['SC-A3', 'SC-A4']:
        shutil.rmtree(workspace / folder / 'outputs')
    # Original dirty-tree gates remain unchanged. Track exact source files in a new
    # local-only audit tree. Its commit identifies this workspace, not the old run.
    subprocess.run(['git', 'init', '-q', str(workspace)], check=True, env=env)
    subprocess.run(['git', 'add', '--all'], cwd=workspace, check=True, env=env)
    subprocess.run(['git', '-c', 'user.name=Local replication validation',
                    '-c', 'user.email=replication-validation@localhost',
                    '-c', 'commit.gpgsign=false', 'commit', '-q',
                    '-m', 'Local validation snapshot of unchanged scientific sources'],
                   cwd=workspace, check=True, env=env)
    lock = subprocess.check_output(['git','rev-parse','HEAD'],cwd=workspace,env=env,text=True).strip()
    original_entry = ('from pathlib import Path; from sc_a1.pilot import run; run(Path('+repr(str(output/'recomputed'))+'))'
                      if args.family == 'SC-A1' else
                      'from pathlib import Path; from sc_a2.pilot import execute; execute(Path('+repr(str(output/'recomputed'))+'))'
                      if args.family == 'SC-A2' else 'from '+folder+'.pilot import execute; execute()')
    command = [sys.executable, '-B', '-c', original_entry]
    route = dict(family=args.family,original_entry_point=command,workspace_git_commit=lock,
                 historical_production_commit_recreated=False,original_numerical_and_provenance_gates_retained=True,
                 external_historical_tree_required=str(source),external_PDFs_copied=False,
                 original_files_edited=False,route_scope='Full original production entry point on frozen settings; local dependency-assisted validation only.')
    (output/'ROUTE.json').write_text(json.dumps(route,indent=2)+'\n')
    subprocess.run(command,cwd=workspace,env=env,check=True)
    if args.family in ['SC-A3', 'SC-A4']:
        shutil.copytree(workspace/folder/'outputs',output/'recomputed')
    for row in receipts:
        if digest(workspace/row['path']) != row['sha256']:
            raise ValueError('Historical dependency changed after execution: '+row['path'])
    (output/'dependencies_preserved_after.json').write_text(json.dumps(dict(verified=len(receipts),status='passed'),indent=2)+'\n')
    execution = json.loads((output/'recomputed/execution.json').read_text())
    if execution['status'] != 'PASS':
        raise RuntimeError('Original resource/scientific gate did not pass: '+execution['status'])
    print(output/'recomputed')


if __name__ == '__main__':
    main()
