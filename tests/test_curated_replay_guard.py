"""Only approved packaging and Finder metadata exceptions are accepted."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / 'replication/curated_replay.py'


class ReplayGuardTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        spec = importlib.util.spec_from_file_location('guard_under_test', SOURCE)
        self.guard = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.guard)
        self.guard.ROOT = self.root
        self.original = {'.gitignore': 'runs/\n', 'model.py': 'unchanged model\n',
                         '.DS_Store': 'historical Finder metadata', 'nested/.DS_Store': 'old metadata',
                         '.DS_Store.backup': 'protected file\n'}
        rows = []
        for name, content in self.original.items():
            path = self.root/name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            rows.append(dict(path=name, sha256=self.digest(content)))
        (self.root/'CURATED_MANIFEST.json').write_text(json.dumps(dict(files=rows)))
        (self.root/'.gitignore').write_text('runs/\nANON_TERMS.txt\n.DS_Store\n')
        self.refresh_active()

    def digest(self, content):
        return hashlib.sha256(content.encode()).hexdigest()

    def refresh_active(self):
        rows = [dict(path=name, sha256=hashlib.sha256((self.root/name).read_bytes()).hexdigest())
                for name in self.original if (self.root/name).exists()]
        (self.root/'REPOSITORY_MANIFEST.json').write_text(json.dumps(dict(files=rows)))

    def test_current_gitignore_is_checked_against_active_manifest(self):
        self.assertEqual(self.guard.verify_baseline(self.root), 3)

    def test_further_gitignore_edit_is_rejected(self):
        (self.root/'.gitignore').write_text('unapproved edit\n')
        with self.assertRaisesRegex(AssertionError, r'\.gitignore'):
            self.guard.verify_baseline(self.root)

    def test_missing_gitignore_is_rejected(self):
        (self.root/'.gitignore').unlink()
        with self.assertRaisesRegex(AssertionError, r'\.gitignore'):
            self.guard.verify_baseline(self.root)

    def test_changed_model_is_rejected_even_if_active_manifest_is_updated(self):
        (self.root/'model.py').write_text('changed model\n')
        self.refresh_active()
        with self.assertRaisesRegex(AssertionError, r'model\.py'):
            self.guard.verify_baseline(self.root)

    def test_missing_model_is_rejected(self):
        (self.root/'model.py').unlink()
        with self.assertRaisesRegex(AssertionError, r'model\.py'):
            self.guard.verify_baseline(self.root)

    def test_root_and_nested_finder_files_can_change_or_be_absent(self):
        (self.root/'.DS_Store').write_text('new Finder state')
        (self.root/'nested/.DS_Store').unlink()
        self.assertEqual(self.guard.verify_baseline(self.root), 3)

    def test_similarly_named_files_remain_protected(self):
        (self.root/'.DS_Store.backup').write_text('changed\n')
        self.refresh_active()
        with self.assertRaisesRegex(AssertionError, r'\.DS_Store.backup'):
            self.guard.verify_baseline(self.root)

    def test_inventory_filter_omits_only_exact_finder_names(self):
        rows = [dict(path='.DS_Store'), dict(path='nested/.DS_Store'),
                dict(path='.DS_Store.backup'), dict(path='model.py')]
        self.assertEqual(self.guard.filtered(rows, 'test'), rows[2:])
        values = {r['path']: 'digest' for r in rows}
        self.assertEqual(self.guard.filtered(values, 'test'),
                         {'.DS_Store.backup': 'digest', 'model.py': 'digest'})

    def test_historical_gitignore_is_deferred_to_checked_current_manifest(self):
        rows = [dict(path='.gitignore'), dict(path='model.py')]
        self.assertEqual(self.guard.filtered(rows, 'test'), [rows[1]])
        self.assertEqual(self.guard.verify_baseline(self.root), 3)


if __name__ == '__main__':
    unittest.main()
