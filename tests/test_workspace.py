import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


workspace = load('workspace_helper', BASE / 'scripts/workspace.py')
combiner = load('combiner_example', BASE / 'examples/repeated-text/combine.py')


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def invoke(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = workspace.main(list(map(str, args)))
        return code, json.loads(out.getvalue() or err.getvalue())

    def new(self, name='job', form='document', extra=()):
        return self.invoke('new', self.root / name, '--name', 'Example', '--goal', 'A useful output',
                           '--form', form, '--reason', 'Meets R1 with the existing tool',
                           '--requirement', 'R1 outcome can be inspected', *extra)

    def test_summary_counts_and_full_paths(self):
        self.new()
        job = self.root / 'job'
        self.assertEqual(self.invoke('verify', job, '--summary')[0], 1)
        self.invoke('checkpoint', job, '--note', 'Start', '--next', 'Check')
        self.assertEqual(self.invoke('verify', job, '--summary'),
                         (0, dict(unchanged=True, changed=0, missing=0, added=0)))
        (job / 'STATE.md').write_text('changed')
        (job / 'AGENTS.md').unlink()
        for n in range(50):
            (job / 'outputs' / str(n)).touch()
        self.assertEqual(self.invoke('verify', job, '--summary'),
                         (2, dict(unchanged=False, changed=1, missing=1, added=50)))
        self.assertEqual(len(self.invoke('verify', job)[1]['added']), 50)
        self.assertEqual(self.invoke('verify', job, '--summary')[0], 2)

    def test_minimum_has_no_app_or_stages(self):
        code, data = self.new()
        self.assertEqual(code, 0)
        job = self.root / 'job'
        self.assertEqual({p.name for p in job.iterdir()}, {'TASKER.md', 'AGENTS.md', 'BRIEF.md', 'STATE.md', 'inputs', 'outputs'})
        self.assertEqual(data['status'], 'scaffold only')

    def test_collision_preserves_user_work(self):
        self.new()
        saved = self.root / 'job/outputs/user.txt'
        saved.write_bytes(b'keep this work')
        self.assertEqual(self.new()[0], 1)
        self.assertEqual(saved.read_bytes(), b'keep this work')

    def test_workbook_is_recorded_without_app_dependencies(self):
        self.assertEqual(self.new(form='workbook')[0], 0)
        self.assertIn('Form: workbook', (self.root / 'job/BRIEF.md').read_text())
        self.assertFalse((self.root / 'job/package.json').exists())

    def test_code_and_interface_require_unmet_rationale(self):
        for form in ('script', 'html', 'app'):
            self.assertEqual(self.new(name=form, form=form)[0], 1)
            self.assertFalse((self.root / form).exists())
            self.assertEqual(self.new(name=form, form=form, extra=('--unmet', 'R1 requires interactive/repeated execution'))[0], 0)

    def test_optional_stage_and_invalid_stage_are_safe(self):
        self.assertEqual(self.new(extra=('--stages', 'research', 'review'))[0], 0)
        self.assertTrue((self.root / 'job/stages/review/CONTEXT.md').is_file())
        for bad in ('../escape', 'a/b', 'CON', 'review:', 'Review'):
            self.assertEqual(self.new(name='bad', extra=('--stages', bad))[0], 1)
            self.assertFalse((self.root / 'bad').exists())

    def test_duplicate_stages_fail_before_writes(self):
        self.assertEqual(self.new(extra=('--stages', 'review', 'review'))[0], 1)
        self.assertFalse((self.root / 'job').exists())

    def baseline(self):
        self.new()
        job = self.root / 'job'
        self.assertEqual(self.invoke('checkpoint', job, '--note', 'Saved', '--next', 'Actual build')[0], 0)
        return job

    def test_checkpoint_clean_then_changed_added_missing(self):
        job = self.baseline()
        self.assertTrue(self.invoke('verify', job)[1]['unchanged'])
        (job / 'BRIEF.md').write_text('intentional changed brief', encoding='utf-8')
        (job / 'outputs/new.txt').write_text('real result', encoding='utf-8')
        (job / 'AGENTS.md').unlink()
        code, data = self.invoke('verify', job)
        self.assertEqual(code, 2)
        self.assertEqual(data['changed'], ['BRIEF.md'])
        self.assertEqual(data['added'], ['outputs/new.txt'])
        self.assertEqual(data['missing'], ['AGENTS.md'])

    def test_rebaseline_and_predecessor_integrity(self):
        job = self.baseline()
        (job / 'STATE.md').write_text('Updated known state', encoding='utf-8')
        self.assertEqual(self.invoke('checkpoint', job, '--note', 'Reviewed edit', '--next', 'Validate')[0], 0)
        self.assertTrue(self.invoke('verify', job)[1]['unchanged'])
        first = sorted((job / '.checkpoints').glob('*.json'))[0]
        first.write_text('{}', encoding='utf-8')
        self.assertEqual(self.invoke('verify', job)[0], 1)

    def test_no_checkpoint_is_not_success(self):
        self.new()
        self.assertEqual(self.invoke('verify', self.root / 'job')[0], 1)

    def test_document_output_is_complete_plain_text(self):
        text = (BASE / 'examples/document-only/outputs/handoff.md').read_text(encoding='utf-8')
        for heading in ('Work period', 'Completed items', 'Unresolved items', 'Next action'):
            self.assertIn('## ' + heading, text)
        self.assertIn('evidence', text)
        self.assertFalse((BASE / 'examples/document-only/scripts').exists())

    def test_combine_whitespace(self):
        source = self.root / 'inputs'
        source.mkdir()
        (source / 'a.txt').write_bytes(b'    Item  \n')
        (source / 'b.txt').write_bytes(b'\tEnd  ')
        output = self.root / 'combined.txt'
        combiner.combine(source, output)
        self.assertEqual(output.read_bytes(), b'## a.txt\n\n    Item  \n\n## b.txt\n\n\tEnd  \n')

    def test_combine_known_answer_and_collision(self):
        source = self.root / 'inputs'
        source.mkdir()
        (source / 'b.txt').write_text('Beta\n', encoding='utf-8')
        (source / 'a.txt').write_text('Alpha\n', encoding='utf-8')
        output = self.root / 'combined.txt'
        self.assertEqual(combiner.combine(source, output), 2)
        self.assertEqual(output.read_text(encoding='utf-8'), '## a.txt\n\nAlpha\n\n## b.txt\n\nBeta\n')
        before = output.read_bytes()
        with self.assertRaises(FileExistsError):
            combiner.combine(source, output)
        self.assertEqual(output.read_bytes(), before)

    def test_combine_rejects_empty_invalid_and_internal_output(self):
        source = self.root / 'inputs'
        source.mkdir()
        output = self.root / 'out.txt'
        with self.assertRaises(ValueError):
            combiner.combine(source, output)
        (source / 'bad.txt').write_bytes(b'\xff')
        with self.assertRaises(UnicodeError):
            combiner.combine(source, output)
        self.assertFalse(output.exists())
        with self.assertRaises(ValueError):
            combiner.combine(source, source / 'out.txt')


if __name__ == '__main__':
    unittest.main()
