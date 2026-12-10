"""Test coordinator assessments without changing any real research files."""

from copy import deepcopy
from datetime import datetime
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


class RoundReviewTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='paley-round-review-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        (self.root / 'scripts').mkdir()
        (self.root / 'research').mkdir()
        for name in ['round_review.py', 'research_index.py', 'shared_obligations.py', 'source_paths.py']:
            shutil.copy2(SCRIPTS / name, self.root / 'scripts' / name)
        self.note1 = self.root / 'research' / 'note-1.md'
        self.note2 = self.root / 'research' / 'note-2.md'
        self.note1.write_text('Earlier argument.\n')
        self.note2.write_text('Later argument with a remaining uniform estimate.\n')
        self.baseline = self.root / 'research' / 'round-1-acceptance.json'
        self.current = self.root / 'research' / 'round-2-acceptance.json'
        self.baseline.write_text(json.dumps({'round': 1, 'target_status': 'open',
            'proof_and_code_sha256': {'research/note-1.md': self.sha(self.note1)}}))
        self.current.write_text(json.dumps({'round': 2, 'target_status': 'open',
            'previous': 'research/round-1-acceptance.json', 'previous_sha256': self.sha(self.baseline),
            'proof_and_code_sha256': {'research/note-2.md': self.sha(self.note2)},
            'main_ranked_closeout': ['Test the unresolved uniform estimate.']}))
        self.research_before = {p.name: p.read_bytes() for p in (self.root / 'research').iterdir()}
        self.invoke('init', check=True)
        self.record = self.root / 'coordination' / 'round-2.json'

    @staticmethod
    def sha(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def ref(self, path):
        return {'path': path.relative_to(self.root).as_posix(), 'sha256': self.sha(path)}

    def invoke(self, *args, check=False, session=None):
        env = {key: value for key, value in os.environ.items()
               if key not in ('CODEX_THREAD_ID', 'CLAUDE_CODE_SESSION_ID')}
        env.update(session or {})
        return subprocess.run([sys.executable, '-B', str(self.root / 'scripts' / 'round_review.py'), *args],
                              cwd=self.root.parent, capture_output=True, text=True, check=check, env=env)

    def ready(self):
        data = json.loads(self.record.read_text())
        data['record_status'] = 'ready'
        data['prepared_by'] = 'Fixture coordinator'
        data['changes'] = [{'id': 'uniform-bound', 'route': 'The chosen route', 'effect': 'unchanged',
            'before': 'A uniform bound is needed.', 'after': 'A uniform bound is needed.',
            'remaining': 'Bound the actual selected object uniformly in the order.',
            'evidence': [self.ref(self.note2)]}]
        data['decision_reason'] = 'The next test distinguishes a construction failure from a missing estimate.'
        data['next_calls'] = [{'id': 'next-test', 'priority': 1, 'change_id': 'uniform-bound',
            'question': 'Does the actual object satisfy this uniform bound?',
            'why_now': 'The new identity isolates one specific signed term.',
            'scope': 'Retain the original prime and depth hypotheses.',
            'if_yes': 'Apply the proved reduction and retain the remaining obligations.',
            'if_no': 'Set aside this sufficient bound within its exact scope.',
            'if_inconclusive': 'Return the precise unresolved signed estimate.',
            'inputs': [self.ref(self.note2)]}]
        self.write(data)
        return data

    def write(self, data):
        self.record.write_text(json.dumps(data, indent=2) + '\n')

    def test_init_is_a_draft_and_preserves_research(self):
        data = json.loads(self.record.read_text())
        self.assertEqual(data['record_status'], 'draft')
        self.assertEqual(data['changes'][0]['before'], '')
        self.assertEqual(self.research_before, {p.name: p.read_bytes() for p in (self.root / 'research').iterdir()})
        self.assertNotEqual(self.invoke('check').returncode, 0)
        self.assertNotEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)

    def test_init_never_overwrites_an_existing_record(self):
        before = self.record.read_bytes()
        result = self.invoke('init')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.record.read_bytes(), before)

    def test_unchanged_plan_is_valid_and_mission_has_exact_provenance(self):
        self.ready()
        self.assertEqual(self.invoke('check', '--current').returncode, 0)
        result = self.invoke('mission', '--call', 'next-test')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(self.sha(self.record), result.stdout)
        self.assertIn('The new identity isolates one specific signed term.', result.stdout)
        self.assertIn('If inconclusive:', result.stdout)
        self.assertIn('research/note-2.md', result.stdout)
        self.assertIn('does not launch an agent', result.stdout)

    def test_archived_shared_source_reference_still_checks_the_bytes(self):
        data = self.ready()
        moved = self.root / 'python' / 'theta.py'
        moved.parent.mkdir()
        moved.write_text('"""A relocated source."""\n')
        evidence = {'path': 'theta.py', 'sha256': self.sha(moved)}
        acceptance = json.loads(self.current.read_text())
        acceptance['direct_replay_dependency_sha256'] = {'theta.py': evidence['sha256']}
        self.current.write_text(json.dumps(acceptance))
        data['sources']['current'] = self.ref(self.current)
        data['changes'][0]['evidence'].append(evidence)
        self.write(data)

        verify = [sys.executable, '-B', str(self.root / 'scripts' / 'research_index.py'), '--verify-latest']
        subprocess.run(verify, capture_output=True, text=True, check=True)
        self.invoke('check', '--current', check=True)
        moved.write_text('"""Changed source bytes."""\n')
        result = subprocess.run(verify, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('theta.py: SHA-256 mismatch', result.stderr)
        result = self.invoke('check', '--current')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('source changed: theta.py', result.stderr)

    def test_shared_candidate_uses_one_id_from_mission_to_closeout(self):
        data = self.ready()
        second = deepcopy(data['next_calls'][0])
        second.update(id='alternate-test', priority=2, question='Can a real formulation give this bound?')
        data['next_calls'].append(second)
        candidate = 'cand:actual-uniform-bound'
        data['shared_candidates'] = [{
            'id': candidate, 'statement': 'The shared bound through all eligible primes.',
            'calls': ['next-test', 'alternate-test'],
        }]
        self.write(data)
        for identifier in data['shared_candidates'][0]['calls']:
            mission = self.invoke('mission', '--call', identifier, check=True).stdout
            self.assertIn(candidate, mission)
        handoff = self.invoke('checkpoint', check=True).stdout
        self.assertIn(candidate, handoff.split('## What resists')[1].split('## Proposed next step')[0])

        def log(*args, check=True):
            return subprocess.run([sys.executable, '-B', str(self.root / 'scripts' / 'shared_obligations.py'), *args],
                                  cwd=self.root, capture_output=True, text=True, check=check)

        (self.root / 'coordination' / 'shared-obligations').mkdir()
        captured = json.loads(log('capture', '--batch', 'round-3', '--coordinator', 'coordination/round-2.json',
                                  '--call', 'next-test', '--call', 'alternate-test').stdout)
        snapshot = json.loads((self.root / captured['path']).read_text())
        self.assertEqual(snapshot['candidate_ids_by_call'], {'next-test': [candidate], 'alternate-test': [candidate]})
        launch = datetime.fromisoformat(snapshot['captured_at_utc']).timestamp() + 0.25
        dispatch = self.root / 'coordination' / 'round-3-inflight.json'
        dispatch.write_text(json.dumps({'coordinator': self.ref(self.record), 'shared_obligations_before': captured,
                                        'lanes': [{'call_id': call['id'], 'started_utc_epoch': launch}
                                                  for call in data['next_calls']]}))
        review = self.root / 'assessment.json'
        group = {'id': 'cand:alias', 'routes': list(snapshot['routes']), 'classification': 'recognized',
                 'math_evidence': 'Same statement in the same scope.', 'prior_evidence': 'Both calls cite the bound.',
                 'dispatch_effect': 'same', 'effect_reason': 'Different tests of the shared estimate.'}
        outcome = {'reviewed_by': 'Fixture', 'comparison': 'Compared both routes.', 'groups': [group]}
        review.write_text(json.dumps(outcome))
        args = ('closeout', '--batch', 'round-3', '--assessment', str(review))
        self.assertNotEqual(log(*args, check=False).returncode, 0)
        group['id'] = candidate
        review.write_text(json.dumps(outcome))
        closed = json.loads(log(*args).stdout)
        self.assertEqual(json.loads((self.root / closed['path']).read_text())['groups'][0]['id'], candidate)
        self.assertIn('Recognized: 1', log().stdout)

    def test_report_counts_an_explicit_hash_bound_repeat_once(self):
        directory = self.root / 'coordination' / 'shared-obligations'
        directory.mkdir()
        candidate = 'cand:shared-fixture'
        group = {
            'id': candidate, 'routes': ['fixture-a', 'fixture-b'],
            'classification': 'recognized', 'dispatch_effect': 'same',
            'math_evidence': 'Same task.', 'prior_evidence': 'Known at launch.',
            'effect_reason': 'The two approaches are complementary.',
        }

        def write_closeout(round_number, hour):
            before = directory / f'round-{round_number}-before.json'
            before.write_text(json.dumps({
                'captured_at_utc': f'2026-11-29T{hour}:00:00Z',
                'comparison_status': 'assessed',
            }))
            after = directory / f'round-{round_number}-after.json'
            after.write_text(json.dumps({
                'reviewed_by': 'Fixture', 'dispatch': 'fixture-inflight.json',
                'launched_at_utc': f'2026-11-29T{hour}:01:00Z',
                'before_sha256': self.sha(before), 'groups': [group],
            }))
            return after

        def report():
            return subprocess.run([sys.executable, '-B', str(self.root / 'scripts' / 'shared_obligations.py')],
                                  cwd=self.root, capture_output=True, text=True)

        first, repeat = write_closeout(3, '00'), write_closeout(4, '01')
        original = {p: p.read_bytes() for p in (first, repeat)}
        self.assertIn('already counted', report().stderr)
        correction = {
            'id': candidate, 'reason': 'The same estimate recurred.',
            'first': {'file': first.name, 'sha256': self.sha(first)},
            'repeat': {'file': repeat.name, 'sha256': self.sha(repeat)},
        }
        corrections = directory / 'counting-corrections.json'
        corrections.write_text(json.dumps({'repeated_groups': [correction]}))
        result = report()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Reviewed batches: 2', result.stdout)
        self.assertIn('Recognized: 1; missed: 0; unknown: 0', result.stdout)
        self.assertEqual({p: p.read_bytes() for p in (first, repeat)}, original)
        correction['repeat']['sha256'] = '0' * 64
        corrections.write_text(json.dumps({'repeated_groups': [correction]}))
        self.assertIn('correction closeout hash mismatch', report().stderr)

    def test_missing_rationale_and_outcome_decisions_block_export(self):
        original = self.ready()
        for field in ['why_now', 'scope', 'if_yes', 'if_no', 'if_inconclusive']:
            with self.subTest(field=field):
                data = deepcopy(original)
                data['next_calls'][0][field] = ' '
                self.write(data)
                result = self.invoke('mission', '--call', 'next-test')
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(field, result.stderr)
                self.assertNotIn('# Proposed research mission', result.stdout)

    def test_changed_evidence_blocks_check_and_export(self):
        self.ready()
        self.note2.write_text('The cited argument has changed.\n')
        for command in [('check',), ('mission', '--call', 'next-test')]:
            result = self.invoke(*command)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('source changed', result.stderr)

    def test_changed_current_or_baseline_acceptance_is_detected(self):
        self.ready()
        for path in [self.current, self.baseline]:
            with self.subTest(path=path.name):
                original = path.read_bytes()
                path.write_bytes(original + b'\n')
                result = self.invoke('check')
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('source changed', result.stderr)
                path.write_bytes(original)

    def test_unaccepted_file_cannot_be_used_as_accepted_evidence(self):
        data = self.ready()
        draft = self.root / 'research' / 'unaccepted.md'
        draft.write_text('A local draft.\n')
        data['changes'][0]['evidence'] = [self.ref(draft)]
        self.write(data)
        result = self.invoke('check')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('not bound by either acceptance', result.stderr)

    def test_unknown_change_link_and_duplicate_priorities_are_rejected(self):
        original = self.ready()
        data = deepcopy(original)
        data['next_calls'][0]['change_id'] = 'unknown'
        self.write(data)
        self.assertIn('unknown change_id', self.invoke('check').stderr)
        data = deepcopy(original)
        other = deepcopy(data['next_calls'][0])
        other['id'] = 'another-test'
        data['next_calls'].append(other)
        self.write(data)
        self.assertIn('must be unique', self.invoke('check').stderr)

    def test_new_acceptance_blocks_old_dispatch_but_keeps_history_readable(self):
        self.ready()
        later = self.root / 'research' / 'round-3-acceptance.json'
        later.write_text(json.dumps({'round': 3, 'target_status': 'open'}))
        self.assertEqual(self.invoke('check', '--round', '2').returncode, 0)
        self.assertEqual(self.invoke('show', '--round', '2').returncode, 0)
        result = self.invoke('mission', '--round', '2', '--call', 'next-test')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('newer acceptance', result.stderr)
        self.assertIn('init --round 3', self.invoke('status').stderr)

    def test_hold_records_a_decision_without_authorizing_a_call(self):
        data = self.ready()
        data['decision'] = 'hold'
        data['decision_reason'] = 'No next test is justified by the current evidence.'
        data['next_calls'] = []
        self.write(data)
        self.assertEqual(self.invoke('check').returncode, 0)
        self.assertNotEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)

    def test_user_hold_blocks_new_missions_until_the_file_is_removed(self):
        self.ready()
        hold = self.root / 'coordination' / 'user-hold.json'
        hold.write_text(json.dumps({'user_words': 'pause after this round'}))
        checked = self.invoke('check', '--current')
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn('paused new assignments', checked.stdout)
        result = self.invoke('mission', '--call', 'next-test')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('pause after this round', result.stderr)
        self.assertIn('Only the user lifts this hold', result.stderr)
        self.assertNotIn('# Proposed research mission', result.stdout)
        (self.root / 'coordination' / 'shared-obligations').mkdir()
        captured = subprocess.run(
            [sys.executable, '-B', str(self.root / 'scripts' / 'shared_obligations.py'), 'capture', '--batch',
             'round-3', '--coordinator', 'coordination/round-2.json', '--call', 'next-test'],
            cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(captured.returncode, 0)
        self.assertIn('paused new assignments', captured.stderr)
        self.assertEqual(list((self.root / 'coordination' / 'shared-obligations').iterdir()), [])
        hold.write_text('not json')
        self.assertNotEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)
        grant = {'user_words': 'pause after this round',
                 'authorization': {'rounds': [4], 'dispatcher': 'review session'}}
        hold.write_text(json.dumps(grant))
        refused = self.invoke('mission', '--call', 'next-test')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('authorized rounds 4 for review session', refused.stderr)
        grant['authorization']['rounds'] = [3, 4]
        hold.write_text(json.dumps(grant))
        self.assertEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)
        self.assertIn('authorized rounds 3, 4 for review session', self.invoke('check', '--current').stdout)
        grant['authorization']['dispatcher'] = ''
        hold.write_text(json.dumps(grant))
        self.assertNotEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)
        hold.unlink()
        self.assertEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)

    def test_rounds_without_progress_need_a_user_decision(self):
        third = self.root / 'research' / 'round-3-acceptance.json'
        third.write_text(json.dumps({'round': 3, 'target_status': 'open',
            'previous': 'research/round-2-acceptance.json', 'previous_sha256': self.sha(self.current)}))
        self.invoke('init', check=True)
        self.record = self.root / 'coordination' / 'round-3.json'
        earlier = self.root / 'coordination' / 'round-1.json'
        earlier.write_text(json.dumps({'round': 1, 'changes': [{'effect': 'evidence_only'}]}))
        data = self.ready()

        refused = self.invoke('mission', '--call', 'next-test')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('Rounds 1 to 3 (3 coordinator records)', refused.stderr)
        self.assertNotIn('# Proposed research mission', refused.stdout)
        status = self.invoke('status')
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertIn('rounds_without_progress [1, 3]', status.stdout)
        (self.root / 'coordination' / 'shared-obligations').mkdir()
        captured = subprocess.run(
            [sys.executable, '-B', str(self.root / 'scripts' / 'shared_obligations.py'), 'capture', '--batch',
             'round-4', '--coordinator', 'coordination/round-3.json', '--call', 'next-test'],
            cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(captured.returncode, 0)
        self.assertIn('no removed or weakened obligation', captured.stderr)
        self.assertEqual(list((self.root / 'coordination' / 'shared-obligations').iterdir()), [])

        decision = {'user_words': 'Run one more round on this lemma.', 'said_at': '2026-12-10T10:00+08:00',
                    'source': 'fixture session', 'rounds_without_progress': [2, 3]}
        data['stall_decision'] = decision
        self.write(data)
        stale = self.invoke('mission', '--call', 'next-test')
        self.assertNotEqual(stale.returncode, 0)
        self.assertIn('covers rounds [2, 3], not [1, 3]', stale.stderr)
        data['stall_decision'] = {**decision, 'rounds_without_progress': [1, 3], 'source': ' '}
        self.write(data)
        incomplete = self.invoke('check')
        self.assertNotEqual(incomplete.returncode, 0)
        self.assertIn('stall_decision.source', incomplete.stderr)
        data['stall_decision']['source'] = 'fixture session'
        self.write(data)
        self.assertEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)

        del data['stall_decision']
        self.write(data)
        earlier.write_text(json.dumps({'round': 1, 'changes': [{'effect': 'weakened'}]}))
        self.assertEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)
        earlier.write_text('not json')
        self.assertEqual(self.invoke('mission', '--call', 'next-test').returncode, 0)

    def test_only_the_appointed_brain_exports_missions(self):
        self.ready()
        brain = self.root / 'coordination' / 'brain' / 'appointment.json'
        brain.parent.mkdir()
        brain.write_text(json.dumps({'brain': {'tool': 'claude', 'session_id': 'brain-a'},
            'user_appointment': {'user_words': 'Use this session.', 'said_at': '2026-12-10', 'source': 'chat'}}))
        refused = self.invoke('mission', '--call', 'next-test')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('Only the appointed brain', refused.stderr)
        for other in ({'CLAUDE_CODE_SESSION_ID': 'brain-b'}, {'CODEX_THREAD_ID': 'brain-a'},
                      {'CODEX_THREAD_ID': 'worker', 'CLAUDE_CODE_SESSION_ID': 'brain-a'}):
            self.assertNotEqual(self.invoke('mission', '--call', 'next-test', session=other).returncode, 0)
        allowed = self.invoke('mission', '--call', 'next-test', session={'CLAUDE_CODE_SESSION_ID': 'brain-a'})
        self.assertEqual(allowed.returncode, 0, allowed.stderr)
        hold = self.root / 'coordination' / 'user-hold.json'
        hold.write_text(json.dumps({'user_words': 'pause', 'authorization': {
            'rounds': [3], 'dispatcher': 'brain a', 'dispatcher_tool': 'claude', 'dispatcher_session_id': 'brain-a'}}))
        self.assertEqual(self.invoke('mission', '--call', 'next-test',
                                     session={'CLAUDE_CODE_SESSION_ID': 'brain-a'}).returncode, 0)
        brain.write_text('{}')
        self.assertIn('invalid', self.invoke('mission', '--call', 'next-test',
                                             session={'CLAUDE_CODE_SESSION_ID': 'brain-a'}).stderr)
        (self.root / 'coordination' / 'shared-obligations').mkdir()
        captured = subprocess.run(
            [sys.executable, '-B', str(self.root / 'scripts' / 'shared_obligations.py'), 'capture', '--batch',
             'round-3', '--coordinator', 'coordination/round-2.json', '--call', 'next-test'],
            cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(captured.returncode, 0)
        self.assertEqual(list((self.root / 'coordination' / 'shared-obligations').iterdir()), [])

    def test_reference_cannot_escape_the_checkout(self):
        data = self.ready()
        data['next_calls'][0]['inputs'][0]['path'] = '../outside.md'
        self.write(data)
        result = self.invoke('check')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('repository-relative', result.stderr)


if __name__ == '__main__':
    unittest.main()
