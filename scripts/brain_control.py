#!/usr/bin/env python3
"""One place to see and set who the Paley brain is and what it may dispatch.

The brain (coordinator) is recorded in coordination/brain/appointment.json.
The user's pause and round authorization stay in coordination/user-hold.json.
The monitor registries outside the repository (the Claude rotation monitor's
paley-root.json and the MacOps Codex state file) follow the appointment.

`status` only reads. `pause`, `authorize`, `release` and `appoint` record a
decision of the user, with the user's words, time and source session; an agent
runs them only to carry out what the user said. `claim` lets the session that
the rotation monitor opened for the appointed Claude brain take over from it.
See docs/BRAIN_CONTROL.md.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

import research_index
import round_review
from round_review import ROOT, appointment_errors, caller, stall_streak, user_hold

HOLD = round_review.USER_HOLD
APPOINTMENT = round_review.APPOINTMENT
DRAFTS = ROOT / 'coordination' / 'drafts'
NOT_ENGLISH = re.compile('[\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef]')
DEFAULT_NOTE = ('English rendering where the user wrote in another language; '
                'the original words are in the source session.')
HOLD_SCOPE = 'New research and audit assignments. Receiving, recording and closing out in-flight calls is not blocked.'
HOLD_RELEASE = ('Only the user lifts this hold: python3 scripts/brain_control.py release with the user\'s words, '
                'or delete this file. Watchdog messages, rotation templates, relayed messages and coordinator '
                'decisions do not lift it.')


# ---------------------------------------------------------------- files

def now() -> str:
    return datetime.now().astimezone().isoformat(timespec='seconds')


def rel(path: Path, root: Path = ROOT) -> str:
    return path.relative_to(root).as_posix()


def read(path: Path):
    return json.loads(path.read_text())


def write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf-8') as stream:
        temp = Path(stream.name)
        try:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    os.replace(temp, path)


def archive(path: Path, label: str, root: Path = ROOT, data=None) -> dict:
    """Keep the bytes of a record (or `data`) under coordination/drafts/ and return its reference."""
    drafts = root / 'coordination' / 'drafts'
    drafts.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime('%Y%m%dT%H%M%S')
    target = drafts / f'{path.stem}-{label}-{stamp}.json'
    counter = 2
    while target.exists():
        target = drafts / f'{path.stem}-{label}-{stamp}-{counter}.json'
        counter += 1
    content = path.read_bytes() if data is None else (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode()
    target.write_bytes(content)
    return {'path': rel(target, root), 'sha256': hashlib.sha256(content).hexdigest()}


def registry_paths() -> dict[str, Path]:
    home = Path.home()
    codex = home / 'agent-monitor' / 'paley-codex-root.json'
    try:
        config = read(home / '.local/share/macops/config/watchdog.json')
        codex = Path(next(p for p in config['projects'] if p['name'] == 'Paley')['stateFile'])
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        pass
    return {'claude': home / 'agent-monitor' / 'paley-root.json', 'codex': codex}


def update_registry(path: Path, change) -> dict | None:
    """Apply `change(state)` under the lock that brain_rotation.py also takes."""
    if not path.exists():
        return None
    with path.with_suffix('.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = read(path)
        before = json.dumps(state, sort_keys=True)
        change(state)
        if json.dumps(state, sort_keys=True) != before:
            write(path, state)
        return state


# ---------------------------------------------------------------- records

def statement(args) -> dict:
    fields = {'user_words': args.user_words, 'user_words_note': args.note or DEFAULT_NOTE,
              'said_at': args.said_at or now(), 'source': args.source}
    for key, value in fields.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f'--{key.replace("_", "-")}: required')
        if NOT_ENGLISH.search(value):
            raise ValueError(f'--{key.replace("_", "-")}: repository files are English only (AGENTS.md); '
                             'give an English rendering and name the session that holds the original words')
    return fields


def recorded_by() -> str:
    who = '{} session {}'.format(*caller()) if caller() else 'a terminal outside any agent session'
    return f'{who}, through scripts/brain_control.py, {now()}'


def load_appointment(root: Path = ROOT) -> dict | None:
    path = root / 'coordination' / 'brain' / 'appointment.json'
    if not path.exists():
        return None
    data = read(path)
    problems = appointment_errors(data)
    if problems:
        raise ValueError(f'{rel(path, root)} is invalid: {"; ".join(problems)}')
    return data


def latest_round() -> int:
    return research_index.latest_record(research_index.records()).round_number


def describe(brain: dict) -> str:
    host = f' (desktop {brain["host_session_id"]})' if brain.get('host_session_id') else ''
    return f'{brain["tool"]} session {brain["session_id"]}{host}, generation {brain.get("generation", "?")}'


def carry_rotation(root: Path, tool: str, old: str, new: str, generation=None, host=None) -> str | None:
    """Move the appointment from `old` to its rotated successor `new`.

    Only a rotation of the appointed brain itself is carried; the user's
    appointment words stay. A hold authorization moves with it only when the
    user granted it with --through-rotation.
    """
    path = root / 'coordination' / 'brain' / 'appointment.json'
    data = load_appointment(root)
    if data is None or data['brain']['tool'] != tool or data['brain']['session_id'] != old:
        return None
    previous = data['brain']
    data['history'] = [*data.get('history', []), {**previous, 'until': now()}]
    data['brain'] = {'tool': tool, 'session_id': new, **({'host_session_id': host} if host else {}),
                     'generation': generation if generation is not None else previous.get('generation', 0) + 1,
                     'since': now(), 'how': f'rotation from {old}'}
    write(path, data)
    note = f'Appointment carried from {old} to {new}.'
    hold_path = root / 'coordination' / 'user-hold.json'
    if hold_path.exists():
        hold = read(hold_path)
        grant = hold.get('authorization') if isinstance(hold, dict) else None
        if isinstance(grant, dict) and grant.get('dispatcher_session_id') == old:
            if grant.get('through_rotation') is True:
                kept = archive(hold_path, 'before-rotation', root)
                grant['rotations'] = [*grant.get('rotations', []),
                                      {'from': old, 'to': new, 'at': now(), 'previous_hold': kept}]
                grant['dispatcher_session_id'] = new
                grant['dispatcher'] = f'{tool} session {new} (appointed brain, rotated from {old})'
                write(hold_path, hold)
                note += ' The round authorization moved with it (granted through rotation).'
            else:
                note += (' The round authorization stays with the predecessor; the user decides whether '
                         'the successor may use it.')
    return note


# ---------------------------------------------------------------- commands

def cmd_status(_args) -> int:
    lines = ['Paley brain control (read only; quotas are checked separately before each dispatch)']
    here = caller()
    try:
        appointment = load_appointment()
    except (OSError, ValueError) as error:
        appointment, lines = None, [*lines, f'Appointed brain: INVALID RECORD: {error}']
    if appointment:
        brain, words = appointment['brain'], appointment['user_appointment']
        lines.append(f'Appointed brain: {describe(brain)}, since {brain.get("since", "?")} ({brain.get("how", "?")}).')
        lines.append(f'  User appointment: "{words["user_words"]}" ({words["said_at"]}, {words["source"]}).')
    elif not APPOINTMENT.exists():
        lines.append('Appointed brain: none recorded. Until the user appoints one, any coordinator that passes '
                     'the hold can export missions.')
    lines.append('This process: ' + ('{} session {}'.format(*here) if here else 'outside any agent session')
                 + (' (the appointed brain)' if appointment and here == (appointment['brain']['tool'],
                                                                       appointment['brain']['session_id']) else ''))

    for tool, path in registry_paths().items():
        if not path.exists():
            lines.append(f'{tool.capitalize()} registry {path}: missing.')
            continue
        state = read(path)
        current = state.get('currentRootSessionId')
        text = f'{tool.capitalize()} registry {path}: names {current}, generation {state.get("generation", "?")}'
        if appointment and appointment['brain']['tool'] == tool:
            brain = appointment['brain']
            expected = brain.get('host_session_id') if tool == 'claude' else brain['session_id']
            text += '; matches the appointment.' if current == expected else f'; DRIFT: the appointment says {expected}.'
        elif appointment:
            text += '; standby.' if state.get('standby') else '; DRIFT: not marked standby, the other tool holds the appointment.'
        else:
            text += '.'
        lines.append(text)

    latest = latest_round()
    if HOLD.exists():
        try:
            hold = read(HOLD)
        except (OSError, ValueError) as error:
            hold = {}
            lines.append(f'User hold: ON (file unreadable: {error}).')
        if hold:
            lines.append(f'User hold: ON since {hold.get("said_at", "?")}: "{hold.get("user_words", "?")}".')
        grant = hold.get('authorization') if isinstance(hold, dict) else None
        if isinstance(grant, dict) and isinstance(grant.get('rounds'), list):
            rounds = grant['rounds']
            used = [r for r in rounds if type(r) is int and r <= latest]
            left = [r for r in rounds if type(r) is int and r > latest]
            bound = 'bound to that session ID' if grant.get('dispatcher_session_id') else 'NOT bound to a session ID'
            lines.append(f'  Authorization: rounds {rounds} for {grant.get("dispatcher", "?")} ({bound}'
                         f'{", carried through rotation" if grant.get("through_rotation") else ""}); '
                         f'used {used or "none"}, remaining {left or "none"}.')
        else:
            lines.append('  Authorization: none; no round may be dispatched.')
    else:
        lines.append('User hold: off.')

    record_path = round_review.review_path(latest)
    record = read(record_path) if record_path.exists() else {}
    lines.append(f'Latest acceptance: R{latest}; coordinator record '
                 + (f'{record.get("record_status")}, decision {record.get("decision")}, '
                    f'{len(record.get("next_calls", []))} proposed calls.' if record else 'missing.'))
    manifests = sorted(ROOT.glob('coordination/round-*-inflight.json'),
                       key=lambda p: int(re.search(r'round-(\d+)', p.name)[1]))
    open_calls = []
    for path in manifests[-5:]:
        try:
            status = read(path).get('dispatch_status')
        except (OSError, ValueError, AttributeError):
            status = 'unreadable'
        if not (isinstance(status, str) and status.startswith('closed')):
            open_calls.append(f'{path.name} ({status})')
    lines.append('In flight: ' + (', '.join(open_calls) if open_calls else 'nothing (last five manifests closed).'))
    streak = stall_streak(latest)
    decided = record.get('stall_decision', {}).get('rounds_without_progress') if isinstance(
        record.get('stall_decision'), dict) else None
    lines.append(f'Rounds without progress: {len(streak)} of {round_review.STALL_LIMIT}'
                 + (f' ({streak[0]} to {streak[-1]})' if streak else '')
                 + (f'; user stall_decision covers {decided}.' if decided else '.'))

    summary = Path.home() / '.local/share/macops/state/summary.json'
    try:
        quota = read(summary)['quota']
        codex = quota['codex']
        weekly = next((codex.get(k + 'Pct') for k in ('primary', 'secondary') if codex.get(k + 'WindowMin') == 10080), None)
        claude = quota.get('claude', {})
        lines.append(f'Quota sample (MacOps): Codex weekly {weekly}% at {codex.get("sampledAt")}; Claude five-hour '
                     f'{claude.get("fiveHourPct")}%, weekly {claude.get("weeklyPct")}% at {claude.get("sampledAt")}.')
    except (OSError, ValueError, KeyError, TypeError):
        lines.append('Quota sample: no MacOps summary; check get_usage and the Codex summary by hand.')

    blocked = user_hold(latest + 1) or round_review.appointment_gate() or (
        round_review.stall_gate(record, latest) if record else 'no coordinator record')
    lines.append(f'R{latest + 1} from this process: ' + (f'BLOCKED. {blocked}' if blocked else
                                                       'allowed by the hold, appointment and stall gates.'))
    print('\n'.join(lines))
    return 0


def cmd_pause(args) -> int:
    words = statement(args)
    record = {'status': 'hold', 'scope': HOLD_SCOPE, **words, 'recorded_by': recorded_by(), 'release': HOLD_RELEASE}
    if HOLD.exists():
        current = read(HOLD)
        if not isinstance(current, dict) or 'authorization' not in current:
            print(f'Already paused ({rel(HOLD)}); nothing changed.')
            return 0
        record['previous'] = archive(HOLD, 'superseded')
        record['previous_note'] = 'The new pause ends the round authorization of the previous hold.'
    write(HOLD, record)
    print(f'Paused: {rel(HOLD)} written. No new research or audit assignment until the user authorizes or releases.')
    return 0


def cmd_authorize(args) -> int:
    words = statement(args)
    if not HOLD.exists():
        raise ValueError('no user hold is in force, so there is nothing to authorize; pause first if that is intended')
    appointment = load_appointment()
    if appointment is None:
        raise ValueError('no brain is appointed; the user appoints one first (appoint), and the grant goes to it')
    latest = latest_round()
    rounds = sorted(set(args.rounds))
    if rounds[0] <= latest:
        raise ValueError(f'round {rounds[0]} is not ahead of the latest acceptance R{latest}')
    brain = appointment['brain']
    hold = read(HOLD)
    previous = archive(HOLD, 'superseded')
    hold['authorization'] = {
        'rounds': rounds,
        'dispatcher': f'{brain["tool"]} session {brain["session_id"]} (appointed brain, generation '
                      f'{brain.get("generation", "?")})',
        'dispatcher_tool': brain['tool'],
        'dispatcher_session_id': brain['session_id'],
        'through_rotation': bool(args.through_rotation),
        **words,
        'recorded_by': recorded_by(),
        'scope': (f'Research and audit assignments of rounds {rounds[0]} to {rounds[-1]}, dispatched by the '
                  'appointed brain only. The hold stays in force for every other session and for any other round.'),
        'previous_authorization': previous,
    }
    write(HOLD, hold)
    print(f'Authorized rounds {rounds} for {describe(brain)}; the hold stays for everyone else. '
          f'Previous hold bytes: {previous["path"]}.')
    return 0


def cmd_release(args) -> int:
    words = statement(args)
    if not HOLD.exists():
        print('No user hold is in force; nothing changed.')
        return 0
    hold = read(HOLD)
    hold = hold if isinstance(hold, dict) else {'unreadable_hold': True}
    hold['release'] = {**words, 'recorded_by': recorded_by()}
    kept = archive(HOLD, 'released', data=hold)
    HOLD.unlink()
    print(f'Released. The hold with its release record is kept at {kept["path"]}. '
          'Dispatch is now limited by the appointment, the stall gate and the quota gates.')
    return 0


def cmd_appoint(args) -> int:
    words = statement(args)
    if args.tool == 'claude' and args.host_session and not args.host_session.startswith('local_'):
        raise ValueError('--host-session: expected the desktop session id (local_...)')
    try:
        current = load_appointment()
    except (OSError, ValueError):
        current = None
        if APPOINTMENT.exists():
            archive(APPOINTMENT, 'invalid')
    registries = registry_paths()
    stamp = now()
    registry_id = args.host_session if args.tool == 'claude' else args.session
    generation = None

    def promote(state):
        nonlocal generation
        if registry_id and state.get('currentRootSessionId') != registry_id:
            state['previousRootSessionId'] = state.get('currentRootSessionId')
            state['currentRootSessionId'] = registry_id
            state['generation'] = state.get('generation', 0) + 1
            state['since'] = stamp
            state['lastRegistrationMethod'] = 'user appointment through scripts/brain_control.py'
            for key in ('pendingRotation', 'handoffReadyFor', 'handoffReadyAt', 'handoffReason'):
                state.pop(key, None)
            if 'rotationRequestedAt' in state:
                state['rotationRequestedAt'] = None
        state.pop('standby', None)
        generation = state.get('generation')

    def standby(state):
        state['standby'] = {'since': stamp, 'appointedBrain': f'{args.tool} session {args.session}',
                            'record': f'{ROOT}/coordination/brain/appointment.json',
                            'note': 'This registry is not the Paley brain; do not dispatch from it.'}

    notes = []
    if registry_id:
        if update_registry(registries[args.tool], promote) is None:
            notes.append(f'{registries[args.tool]} is missing; the monitor has no record of this brain.')
    else:
        notes.append('No --host-session: the Claude rotation monitor keeps its old root until one is given.')
    other = 'codex' if args.tool == 'claude' else 'claude'
    update_registry(registries[other], standby)

    brain = {'tool': args.tool, 'session_id': args.session,
             **({'host_session_id': args.host_session} if args.host_session else {}),
             'generation': generation if generation is not None else (current or {}).get('brain', {}).get('generation', 0) + 1,
             'since': stamp, 'how': 'user appointment'}
    history = [*(current or {}).get('history', []), *([{**current['brain'], 'until': stamp}] if current else [])]
    write(APPOINTMENT, {'schema_version': 1, 'brain': brain, 'user_appointment': words,
                        'recorded_by': recorded_by(), 'history': history})
    if HOLD.exists():
        grant = read(HOLD).get('authorization')
        if isinstance(grant, dict) and grant.get('dispatcher_session_id') not in (None, args.session):
            notes.append('The round authorization in the hold names another session; it does not pass to the new '
                         'brain unless the user authorizes again.')
    print(f'Appointed {describe(brain)}. ' + ' '.join(notes))
    return 0


def cmd_claim(_args) -> int:
    appointment = load_appointment()
    here = caller()
    host = os.environ.get('CLAUDE_CODE_HOST_SESSION_ID', '').strip()
    if appointment is None or appointment['brain']['tool'] != 'claude':
        raise ValueError('claim is for a rotation of an appointed Claude brain; the user appoints anything else')
    if here is None or here[0] != 'claude' or not host:
        raise ValueError('claim must run inside the successor Claude session')
    brain = appointment['brain']
    if here[1] == brain['session_id']:
        print('This session is already the appointed brain.')
        return 0
    state = read(registry_paths()['claude'])
    if state.get('currentRootSessionId') != host or state.get('previousRootSessionId') != brain.get('host_session_id'):
        raise ValueError('the rotation monitor has not registered this session as the successor of the appointed '
                         'brain (paley-root.json currentRootSessionId / previousRootSessionId)')
    print(carry_rotation(ROOT, 'claude', brain['session_id'], here[1], state.get('generation'), host))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('status', help='show the brain, the hold, rounds, in-flight calls and gates (read only)')

    def user_command(name, help_text):
        command = commands.add_parser(name, help=help_text)
        command.add_argument('--user-words', required=True, help="the user's words (English rendering)")
        command.add_argument('--said-at', help='when the user said it (ISO time; default now)')
        command.add_argument('--source', required=True, help="the session or place holding the user's original words")
        command.add_argument('--note', help='rendering note for the user words')
        return command

    user_command('pause', 'pause new assignments (ends any round authorization)')
    grant = user_command('authorize', 'let the appointed brain dispatch listed rounds under the hold')
    grant.add_argument('--rounds', type=int, nargs='+', required=True)
    grant.add_argument('--through-rotation', action='store_true',
                       help='the grant follows the appointed brain to its rotated successor')
    user_command('release', 'lift the hold')
    appoint = user_command('appoint', 'appoint the brain and update both monitor registries')
    appoint.add_argument('--tool', choices=sorted(round_review.BRAIN_TOOLS), required=True)
    appoint.add_argument('--session', required=True,
                         help='Codex thread id, or the Claude session id (CLAUDE_CODE_SESSION_ID)')
    appoint.add_argument('--host-session', help='for Claude: the desktop session id local_... used by the monitor')
    commands.add_parser('claim', help='successor Claude session takes over the appointment after a monitor rotation')
    args = parser.parse_args()
    handler = {'status': cmd_status, 'pause': cmd_pause, 'authorize': cmd_authorize, 'release': cmd_release,
               'appoint': cmd_appoint, 'claim': cmd_claim}[args.command]
    try:
        return handler(args)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Error: {error}\n')


if __name__ == '__main__':
    sys.exit(main())
