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
    kind = 'cli'
    version = 2
    script = SCRIPT
    optional = {'version': None, 'operation': None, 'context': None}
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.state = self.home / 'state'
        self.env = {**os.environ, 'HOME': str(self.home), 'XDG_STATE_HOME': str(self.state)}
        self.outbox = self.state / (self.kind + '-feedback/outbox')

    def run_feedback(self, *args, env=None):
        return subprocess.run(
            ['sh', str(self.script), *args], cwd=self.home,
            env=self.env if env is None else env,
            capture_output=True, text=True, check=False,
        )

    def test_record_arbitrary_target_and_unicode(self):
        body = '日本語 "quotes" \\ backslash\n$(not-a-command)'
        result = self.run_feedback('record', 'some-new-target', body)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Recorded locally:', result.stdout)
        path, = self.outbox.iterdir()
        data = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(set(data), {'schema_version', 'id', 'recorded_at', self.kind, 'body'} | set(self.optional))
        for key, value in self.optional.items():
            self.assertEqual(data[key], value)
        self.assertEqual(data['schema_version'], self.version)
        self.assertEqual(data[self.kind], 'some-new-target')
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
        self.assertEqual(len(list((self.home / '.local/state' / (self.kind + '-feedback/outbox')).glob('*.json'))), 3)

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


class SkillFeedbackTest(FeedbackTest):
    kind = 'skill'
    version = 1
    script = SCRIPT.parents[2] / 'skill-feedback/scripts/feedback'
    optional = {}


class CLIMetadataTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name)
        self.env = {**os.environ, 'HOME': str(self.state), 'XDG_STATE_HOME': str(self.state)}

    def run_script(self, script, *args):
        return subprocess.run(['sh', str(script), *args], env=self.env,
                              capture_output=True, text=True, check=False)

    def test_metadata_and_separate_outboxes(self):
        cli = self.run_script(SCRIPT, 'record', 'g++', 'CLI observation',
                              '--version', '12.3', '--operation', 'compile',
                              '--context', 'build')
        self.assertEqual(cli.returncode, 0, cli.stderr)
        skill_script = SCRIPT.parents[2] / 'skill-feedback/scripts/feedback'
        skill = self.run_script(skill_script, 'record', 'compiler', 'Skill observation')
        self.assertEqual(skill.returncode, 0, skill.stderr)
        cli_path, = (self.state / 'cli-feedback/outbox').glob('*.json')
        skill_path, = (self.state / 'skill-feedback/outbox').glob('*.json')
        data = json.loads(cli_path.read_text())
        self.assertEqual(data['cli'], 'g++')
        self.assertEqual(data['version'], '12.3')
        self.assertEqual(data['operation'], 'compile')
        self.assertEqual(data['context'], 'build')
        self.assertNotIn('skill', data)
        skill_data = json.loads(skill_path.read_text())
        self.assertEqual(skill_data['skill'], 'compiler')
        self.assertNotIn('cli', skill_data)

    def test_invalid_metadata(self):
        for args in [('--version', ''), ('--operation', '  '), ('--context', '\n'), ('--unknown', 'x')]:
            with self.subTest(args=args):
                result = self.run_script(SCRIPT, 'record', 'git', 'body', *args)
                self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.state / 'cli-feedback/outbox').exists())

    def test_legacy_record_preserved(self):
        outbox = self.state / 'cli-feedback/outbox'
        outbox.mkdir(parents=True)
        legacy = outbox / (str(uuid.uuid4()) + '.json')
        original = '{"schema_version": 1, "skill": "example", "body": "legacy"}'
        legacy.write_text(original)
        result = self.run_script(SCRIPT, 'record', 'git', 'new')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(legacy.read_text(), original)
        self.assertEqual(len(list(outbox.glob('*.json'))), 2)


if __name__ == '__main__':
    unittest.main()
