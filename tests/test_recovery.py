"""Cross-version cases for interrupted and malformed local histories."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('builder', Path(__file__).resolve().parents[1]/'scripts/workspace.py')
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


class Recovery(unittest.TestCase):
    def call(self, *args, expected=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = tool.main(list(map(str, args)))
        self.assertEqual(code, expected, err.getvalue())
        return json.loads(out.getvalue() or err.getvalue())

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.job = self.root / 'Weekly – 試験'
        self.options = ['--name', 'Memo', '--goal', 'Review work', '--form', 'document',
                        '--reason', 'Single note', '--requirement', 'Links to evidence']
        self.call('new', self.job, *self.options)
        self.first = self.save()

    def save(self):
        return Path(self.call('checkpoint', self.job, '--note', 'Done', '--next', 'Inspect') ['checkpoint'])

    def assert_history_refused(self, path):
        original = path.read_bytes()
        for args in [('resume',), ('verify',), ('checkpoint', '--note', 'OK', '--next', 'Read')]:
            with self.subTest(command=args[0]):
                self.call(args[0], self.job, *args[1:], expected=1)
                self.assertEqual(list(path.parent.iterdir()), [path])
                self.assertEqual(path.read_bytes(), original)
            # Isolate later assertions when testing an unfixed writer.
            for extra in path.parent.glob('0002-*.json'):
                extra.unlink()

    def test_blank_saved_handoff(self):
        original = self.first.read_bytes()
        for field in ('next_action', 'note'):
            with self.subTest(field=field):
                row = json.loads(original)
                row[field] = '   '
                self.first.write_text(json.dumps(row), encoding='utf8')
                self.assert_history_refused(self.first)
        self.first.write_bytes(original)
        self.assertEqual(self.call('resume', self.job)['next_action'], 'Inspect')

    def test_renamed_latest(self):
        wrong = self.first.with_name('0001-wrong.json')
        self.first.rename(wrong)
        self.assert_history_refused(wrong)
        wrong.rename(self.first)
        self.call('verify', self.job)
        self.save()

    def test_invalid_saved_timestamp(self):
        row = json.loads(self.first.read_bytes())
        self.first.unlink()
        for stamp in ('20260230T105500123456Z', '20260220T10550012345Z'):
            with self.subTest(stamp=stamp):
                path = self.first.with_name('0001-' + stamp + '.json')
                row['created_utc'] = stamp
                path.write_text(json.dumps(row), encoding='utf8')
                self.assert_history_refused(path)
                path.unlink()

    def test_older_change(self):
        self.save()
        self.save()
        with self.first.open('ab') as f:
            f.write(b' ')
        self.call('verify', self.job, expected=1)

    def test_no_append_to_broken_history(self):
        self.save()
        self.first.write_bytes(b'{}')
        self.call('checkpoint', self.job, '--note', 'Latest', '--next', 'Show', expected=1)
        self.assertEqual(len(list(self.first.parent.glob('*.json'))), 2)

    def test_missing_middle(self):
        second = self.save()
        self.save()
        second.unlink()
        self.call('verify', self.job, expected=1)

    def test_wrong_schema(self):
        data = json.loads(self.first.read_bytes())
        data['schema'] = True
        self.first.write_text(json.dumps(data))
        self.call('verify', self.job, expected=1)

    def test_repeated_field(self):
        self.first.write_bytes(b'{"schema":1,' + self.first.read_bytes()[1:])
        self.call('verify', self.job, expected=1)

    def test_malformed_record(self):
        self.first.write_bytes(b'[]')
        self.call('verify', self.job, expected=1)

    def test_interrupted_save(self):
        (self.first.parent / '.staging.tmp').write_bytes(b'{')
        self.call('verify', self.job)
        self.save()
        self.call('verify', self.job)

    def test_partial_record(self):
        self.first.write_bytes(b'{"files":')
        self.call('verify', self.job, expected=1)

    def test_empty_next_action(self):
        self.call('checkpoint', self.job, '--note', 'Plan', '--next', '  ', expected=1)

    def test_duplicate_checkpoint_number(self):
        (self.first.parent / '0001-copy.json').write_bytes(self.first.read_bytes())
        self.call('verify', self.job, expected=1)

    def test_same_size_edit(self):
        path = self.job / 'TASKER.md'
        raw = path.read_bytes()
        path.write_bytes(b'!' + raw[1:])
        result = self.call('verify', self.job, expected=2)
        self.assertEqual(result['changed'], ['TASKER.md'])

    def test_reserved_stage_before_writing(self):
        path = self.root / 'Job'
        self.call('new', path, *self.options, '--stages', 'aux', expected=1)
        self.assertFalse(path.exists())

    def test_excluded_data(self):
        for name in ['.git', 'node_modules', '__pycache__', '.venv']:
            d = self.job/name
            d.mkdir()
            (d/'local').write_bytes(b'x')
        self.call('verify', self.job)
