"""Exercise the new read-only handoff and interruption protection."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1]/'scripts/workspace.py'


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.job = self.root/'old job'
        self.cli(0,'new',self.job,'--name','Memo','--goal','Report','--form','document',
                 '--reason','One note','--requirement','Name the owner')

    def cli(self, code, *args):
        p = subprocess.run([sys.executable,'-B',SCRIPT,*args], capture_output=True)
        self.assertEqual(p.returncode,code,p.stderr)
        return json.loads(p.stdout or p.stderr)

    def test_resume(self):
        self.cli(1,'resume',self.job)
        self.cli(0,'checkpoint',self.job,'--note','First draft','--next','Ask Zoë')
        self.assertEqual(self.cli(0,'resume',self.job)['next_action'],'Ask Zoë')
        (self.job/'outputs/notes.txt').touch()
        data = self.cli(2,'resume',self.job,'--summary')
        self.assertEqual((data['added'],data['note']),(1,'First draft'))
        self.assertEqual(len(list((self.job/'.checkpoints').iterdir())),1)

    def test_failed_flush_keeps_last_checkpoint(self):
        spec = importlib.util.spec_from_file_location('builder',SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        args = ['checkpoint',str(self.job),'--note','Draft','--next','Review']
        self.cli(0,*args)
        with patch('os.fsync',side_effect=OSError('Interrupted')):
            with self.assertRaises(OSError):
                module.execute(module.parse(args))
        self.assertEqual(self.cli(0,'resume',self.job)['note'],'Draft')
        self.assertEqual(len(list((self.job/'.checkpoints').iterdir())),1)

    def test_bad_arguments(self):
        self.assertIn('error',self.cli(1,'verify',self.job,'--wrong'))
