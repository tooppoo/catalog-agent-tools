import concurrent.futures
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile
import unittest
import uuid


SCRIPT = Path(__file__).resolve().parents[1] / 'common/skills/cli-feedback/scripts/feedback'


class FeedbackTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.state = self.home / 'state'
        self.env = {**os.environ, 'HOME': str(self.home), 'XDG_STATE_HOME': str(self.state)}
        self.outbox = self.state / 'cli-feedback/outbox'

    def run_feedback(self, *args, env=None):
        return subprocess.run(
            ['sh', str(SCRIPT), *args], cwd=self.home,
            env=self.env if env is None else env,
            capture_output=True, text=True, check=False,
        )

    def test_record_arbitrary_skill_and_unicode(self):
        body = '日本語 "quotes" \\ backslash\n$(not-a-command)'
        result = self.run_feedback('record', 'some-new-skill', body)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Recorded locally:', result.stdout)
        path, = self.outbox.iterdir()
        data = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(set(data), {'schema_version', 'id', 'recorded_at', 'skill', 'body'})
        self.assertEqual(data['schema_version'], 1)
        self.assertEqual(data['skill'], 'some-new-skill')
        self.assertEqual(data['body'], body)
        self.assertEqual(uuid.UUID(data['id']).version, 4)
        self.assertEqual(path.name, data['id'] + '.json')
        self.assertRegex(data['recorded_at'], r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$')
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(self.outbox.stat().st_mode), 0o700)

    def test_invalid_inputs_leave_no_records(self):
        for args in [
            (), ('list',), ('record', 'x'), ('record', 'x', '   '),
            ('record', '../x', 'body'), ('record', '', 'body'),
            ('record', 'x', 'body', 'extra'),
        ]:
            with self.subTest(args=args):
                self.assertNotEqual(self.run_feedback(*args).returncode, 0)
        self.assertFalse(self.outbox.exists())
        self.assertEqual(self.run_feedback('--help').returncode, 0)

    def test_default_state_directory(self):
        for value in (None, '', 'relative'):
            env = dict(self.env)
            if value is None:
                env.pop('XDG_STATE_HOME')
            else:
                env['XDG_STATE_HOME'] = value
            result = self.run_feedback('record', 'x', 'body', env=env)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(list((self.home / '.local/state/cli-feedback/outbox').glob('*.json'))), 3)

    def test_parallel_writers(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda n: self.run_feedback('record', 'x', str(n)), range(24)))
        self.assertTrue(all(r.returncode == 0 for r in results))
        files = list(self.outbox.iterdir())
        self.assertEqual(len(files), 24)
        self.assertTrue(all(p.suffix == '.json' for p in files))
        self.assertEqual({json.loads(p.read_text())['body'] for p in files}, {str(n) for n in range(24)})

    def test_write_failure(self):
        self.state.write_text('not a directory')
        result = self.run_feedback('record', 'x', 'body')
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn('Recorded locally:', result.stdout)


if __name__ == '__main__':
    unittest.main()
