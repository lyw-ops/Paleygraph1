"""Test the brain control commands on a scratch checkout and scratch monitor registries."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
AGENT_VARIABLES = ('CODEX_THREAD_ID', 'CLAUDE_CODE_SESSION_ID', 'CLAUDE_CODE_HOST_SESSION_ID')
WORDS = ['--user-words', 'Fixture instruction.', '--said-at', '2026-12-10T12:00+08:00', '--source', 'fixture chat']


class BrainControlTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='paley-brain-control-')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve() / 'repo'
        self.home = Path(temp.name).resolve() / 'home'
        (self.root / 'scripts').mkdir(parents=True)
        (self.root / 'research').mkdir()
        (self.root / 'coordination').mkdir()
        for name in ['brain_control.py', 'round_review.py', 'research_index.py', 'shared_obligations.py',
                     'source_paths.py']:
            shutil.copy2(SCRIPTS / name, self.root / 'scripts' / name)
        (self.root / 'research' / 'round-1-acceptance.json').write_text(json.dumps({'round': 1}))
        (self.root / 'coordination' / 'round-1.json').write_text(json.dumps({
            'round': 1, 'record_status': 'ready', 'decision': 'continue', 'next_calls': [],
            'changes': [{'id': 'fixture', 'effect': 'weakened'}]}))
        monitor = self.home / 'agent-monitor'
        monitor.mkdir(parents=True)
        self.claude_registry = monitor / 'paley-root.json'
        self.codex_registry = monitor / 'paley-codex-root.json'
        self.claude_registry.write_text(json.dumps({'currentRootSessionId': 'local_old', 'generation': 3,
                                                    'rotationRequestedAt': None}))
        self.codex_registry.write_text(json.dumps({'tool': 'codex', 'currentRootSessionId': 'codex-old',
                                                   'generation': 51, 'pendingRotation': {'from': 'codex-old'}}))
        self.hold = self.root / 'coordination' / 'user-hold.json'
        self.appointment = self.root / 'coordination' / 'brain' / 'appointment.json'

    def run_tool(self, *args, claude=None, host=None, codex=None):
        env = {key: value for key, value in os.environ.items() if key not in AGENT_VARIABLES}
        env['HOME'] = str(self.home)
        for key, value in (('CLAUDE_CODE_SESSION_ID', claude), ('CLAUDE_CODE_HOST_SESSION_ID', host),
                           ('CODEX_THREAD_ID', codex)):
            if value:
                env[key] = value
        return subprocess.run([sys.executable, '-B', str(self.root / 'scripts' / 'brain_control.py'), *args],
                              cwd=self.root, env=env, capture_output=True, text=True)

    def ok(self, *args, **kwargs):
        result = self.run_tool(*args, **kwargs)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def appoint_claude(self, session='brain-a', host='local_a'):
        return self.ok('appoint', '--tool', 'claude', '--session', session, '--host-session', host, *WORDS)

    def test_status_reads_without_writing(self):
        before = sorted(p.relative_to(self.root) for p in self.root.rglob('*'))
        out = self.ok('status')
        self.assertIn('Appointed brain: none recorded', out)
        self.assertIn('User hold: off', out)
        self.assertIn('R2 from this process', out)
        self.assertEqual(before, sorted(p.relative_to(self.root) for p in self.root.rglob('*')))

    def test_appoint_updates_both_registries(self):
        refused = self.run_tool('appoint', '--tool', 'claude', '--session', 'x', '--source', 'chat',
                                '--user-words', 'Use this session \u4f5c\u4e3a\u4e3b\u8111')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('English only', refused.stderr)
        self.assertFalse(self.appointment.exists())

        self.appoint_claude()
        data = json.loads(self.appointment.read_text())
        self.assertEqual(data['brain']['session_id'], 'brain-a')
        self.assertEqual(data['brain']['generation'], 4)
        self.assertEqual(data['user_appointment']['user_words'], 'Fixture instruction.')
        claude = json.loads(self.claude_registry.read_text())
        self.assertEqual((claude['currentRootSessionId'], claude['previousRootSessionId'], claude['generation']),
                         ('local_a', 'local_old', 4))
        codex = json.loads(self.codex_registry.read_text())
        self.assertEqual(codex['currentRootSessionId'], 'codex-old')
        self.assertIn('brain-a', codex['standby']['appointedBrain'])
        self.assertIn('matches the appointment', self.ok('status'))

        self.ok('appoint', '--tool', 'codex', '--session', 'codex-new', *WORDS)
        data = json.loads(self.appointment.read_text())
        self.assertEqual((data['brain']['tool'], data['brain']['generation']), ('codex', 52))
        self.assertEqual(data['history'][0]['session_id'], 'brain-a')
        codex = json.loads(self.codex_registry.read_text())
        self.assertNotIn('standby', codex)
        self.assertNotIn('pendingRotation', codex)
        self.assertIn('standby', json.loads(self.claude_registry.read_text()))

    def test_pause_authorize_release(self):
        self.assertIn('nothing to authorize', self.run_tool('authorize', '--rounds', '2', *WORDS).stderr)
        self.ok('pause', *WORDS)
        self.assertEqual(json.loads(self.hold.read_text())['user_words'], 'Fixture instruction.')
        self.assertIn('Already paused', self.ok('pause', *WORDS))
        self.assertIn('no brain is appointed', self.run_tool('authorize', '--rounds', '2', *WORDS).stderr)
        self.appoint_claude()
        self.assertIn('not ahead', self.run_tool('authorize', '--rounds', '1', '2', *WORDS).stderr)

        original = self.hold.read_bytes()
        self.ok('authorize', '--rounds', '3', '2', *WORDS)
        grant = json.loads(self.hold.read_text())['authorization']
        self.assertEqual((grant['rounds'], grant['dispatcher_session_id'], grant['dispatcher_tool']),
                         ([2, 3], 'brain-a', 'claude'))
        kept = self.root / grant['previous_authorization']['path']
        self.assertEqual(kept.read_bytes(), original)
        self.assertEqual(hashlib.sha256(original).hexdigest(), grant['previous_authorization']['sha256'])
        self.assertIn('remaining [2, 3]', self.ok('status'))

        self.ok('pause', *WORDS)
        paused = json.loads(self.hold.read_text())
        self.assertNotIn('authorization', paused)
        self.assertIn('authorization', json.loads((self.root / paused['previous']['path']).read_text()))

        self.ok('release', *WORDS)
        self.assertFalse(self.hold.exists())
        released = list((self.root / 'coordination' / 'drafts').glob('user-hold-released-*.json'))
        self.assertEqual(len(released), 1)
        self.assertEqual(json.loads(released[0].read_text())['release']['source'], 'fixture chat')

    def test_named_session_passes_the_hold_only_for_its_rounds(self):
        self.appoint_claude()
        self.ok('pause', *WORDS)
        self.ok('authorize', '--rounds', '2', *WORDS)
        self.assertIn('R2 from this process: BLOCKED', self.ok('status', claude='someone-else'))
        self.assertIn('R2 from this process: BLOCKED', self.ok('status', codex='brain-a'))
        self.assertIn('R2 from this process: allowed', self.ok('status', claude='brain-a'))

    def test_claim_follows_the_monitor_rotation(self):
        self.appoint_claude()
        self.ok('pause', *WORDS)
        self.ok('authorize', '--rounds', '2', '--through-rotation', *WORDS)
        self.assertNotEqual(self.run_tool('claim', claude='brain-b', host='local_b').returncode, 0)
        registry = json.loads(self.claude_registry.read_text())
        registry.update(previousRootSessionId='local_a', currentRootSessionId='local_b', generation=5)
        self.claude_registry.write_text(json.dumps(registry))
        self.assertNotEqual(self.run_tool('claim', claude='brain-c', host='local_c').returncode, 0)
        out = self.ok('claim', claude='brain-b', host='local_b')
        self.assertIn('moved with it', out)
        data = json.loads(self.appointment.read_text())
        self.assertEqual((data['brain']['session_id'], data['brain']['host_session_id'], data['brain']['generation']),
                         ('brain-b', 'local_b', 5))
        self.assertEqual(data['user_appointment']['user_words'], 'Fixture instruction.')
        grant = json.loads(self.hold.read_text())['authorization']
        self.assertEqual(grant['dispatcher_session_id'], 'brain-b')
        self.assertEqual(grant['rotations'][0]['from'], 'brain-a')
        self.assertIn('already the appointed brain', self.ok('claim', claude='brain-b', host='local_b'))

    def test_grant_without_rotation_stays_with_the_predecessor(self):
        self.appoint_claude()
        self.ok('pause', *WORDS)
        self.ok('authorize', '--rounds', '2', *WORDS)
        registry = json.loads(self.claude_registry.read_text())
        registry.update(previousRootSessionId='local_a', currentRootSessionId='local_b')
        self.claude_registry.write_text(json.dumps(registry))
        self.assertIn('stays with the predecessor', self.ok('claim', claude='brain-b', host='local_b'))
        self.assertEqual(json.loads(self.hold.read_text())['authorization']['dispatcher_session_id'], 'brain-a')
        self.assertIn('R2 from this process: BLOCKED', self.ok('status', claude='brain-b'))


if __name__ == '__main__':
    unittest.main()
