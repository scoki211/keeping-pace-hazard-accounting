"""Record final Figure5 artifact hashes and preservation of prior authorities."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    inventory = json.loads((HERE / 'figure5_source_inventory.json').read_text())
    for r in inventory['protected']:
        assert sha(ROOT / r['path']) == r['sha256'], r['path']
    old_handoff = subprocess.check_output(['git', 'show', inventory['SC_A5_closure'] + ':CODEX_HANDOFF.md'], cwd=ROOT)
    assert hashlib.sha256(old_handoff).hexdigest() == inventory['authorized_handoff_original_sha256']
    validation = json.loads((HERE / 'figure5_validation.json').read_text())
    assert validation['status'] == 'VERIFIED_FIGURE5_TARGETED_CHECKS'
    assert not validation['geometry']['text_outside_canvas']
    assert not validation['geometry']['overlapping_text_boxes']
    target = HERE / 'figure5_ARTIFACT_SHA256.json'
    assert not target.exists(), 'Existing closing manifest is preserved'
    names = {'build_figure5_data.py', 'validate_figure5.py', 'close_figure5.py',
             'FIGURE5_CAPTION.md', 'FIGURE5_DATA_AND_PLOT_REPORT.md'}
    paths = sorted(p for p in HERE.iterdir() if p.is_file() and
                   (p.name.startswith('figure5_') or p.name in names))
    paths.append(ROOT / 'CODEX_HANDOFF.md')
    expected = {str(p.relative_to(ROOT)) for p in paths}
    status = subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT, text=True)
    unrelated = ''.join(line + '\n' for line in status.splitlines() if line[3:] not in expected)
    assert unrelated == inventory['starting_status'], 'Unrelated working-tree status changed'
    receipt = dict(kind='Figure5 retained-data presentation closure;manifest excludes itself',
                   starting_HEAD=inventory['starting_HEAD'], starting_branch=inventory['starting_branch'],
                   presentation_branch=inventory['presentation_branch'],
                   SC_A5_closure=inventory['SC_A5_closure'], SC_A5_manifest_sha256=inventory['SC_A5_manifest_sha256'],
                   final_HEAD_reference='annotated local tag figure5-presentation-closure-2026-10-07;annotation records full SHA and this manifest hash',
                   final_HEAD_resolve_command="git rev-parse 'figure5-presentation-closure-2026-10-07^{commit}'",
                   retained_manifests_verified=inventory['retained_manifests_verified'],
                   protected_inputs=inventory['protected'], protected_input_count=len(inventory['protected']),
                   protected_hashes_verified_at_closure=True, unrelated_status_preserved=True,
                   authorized_handoff_original_sha256=inventory['authorized_handoff_original_sha256'],
                   authorized_handoff_historical_binding_verified=True,
                   authorized_handoff_new_sha256=sha(ROOT / 'CODEX_HANDOFF.md'),
                   panel_rows=validation['panel_rows'], targeted_checks=validation['checks'],
                   extraction_seconds=json.loads((HERE / 'figure5_extraction.json').read_text())['extraction_seconds'],
                   final_render_seconds=json.loads((HERE / 'figure5_render.json').read_text())['render_seconds'],
                   visual_QA='Final Inkscape SVG raster, publication PNG and grayscale inspected;no clipping or overlapping text',
                   scientific_trajectories_generated=0, scientific_qualification_tests_run=False,
                   broad_suite_run=False, seeds_introduced=0,
                   artifacts=[dict(path=str(p.relative_to(ROOT)), sha256=sha(p), bytes=p.stat().st_size) for p in paths])
    target.write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(dict(protected_inputs=len(inventory['protected']), artifacts=len(paths),
                         targeted_checks=validation['checks'], manifest_sha256=sha(target)), indent=2))


if __name__ == '__main__':
    run()
