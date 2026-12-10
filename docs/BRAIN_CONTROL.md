# Brain control

`scripts/brain_control.py` is the single place to see and set who the Paley brain (the coordinator) is and what it may dispatch.

| Record | Holds | Who changes it |
|---|---|---|
| `coordination/brain/appointment.json` | The appointed brain: tool (`claude` or `codex`), session ID, desktop session ID for Claude, generation, the user's appointment words, and earlier brains | The user (`appoint`); a rotation of the appointed brain (`claim`, or `brain_rotation.py claim` for Codex) |
| `coordination/user-hold.json` | The user's pause and any round authorization | The user only (`pause`, `authorize`, `release`) |
| `~/agent-monitor/paley-root.json` | Claude rotation monitor registry | Follows `appoint`; marked `standby` while Codex is appointed |
| MacOps `stateFile` (`~/agent-monitor/paley-codex-root.json`) | Codex coordinator registry | Follows `appoint`; marked `standby` while Claude is appointed |

## See the state

```
python3 scripts/brain_control.py status
```

It reads only. It prints the appointed brain, whether this process is that brain, whether each registry matches the appointment, the hold and its authorization (rounds used and remaining), the latest acceptance and coordinator decision, open in-flight manifests, the run of rounds without progress, the last MacOps quota sample, and whether the next round is blocked from this process and why.

## Decisions of the user

Each of these records the user's words (an English rendering), the time and the session that holds the original words. Words with Chinese characters or fullwidth punctuation are refused, as for every repository file. An agent runs these only to carry out what the user said, never on its own judgment, a watchdog message or a relayed message.

```
python3 scripts/brain_control.py appoint --tool claude --session CLAUDE_CODE_SESSION_ID --host-session local_... \
    --user-words "..." --said-at 2026-12-10T18:00+08:00 --source "session ..."
python3 scripts/brain_control.py pause --user-words "..." --source "..."
python3 scripts/brain_control.py authorize --rounds 340 341 [--through-rotation] --user-words "..." --source "..."
python3 scripts/brain_control.py release --user-words "..." --source "..."
```

- `appoint` writes the appointment, moves the appointed tool's registry to that session (generation plus one, any pending rotation dropped) and marks the other registry `standby`. A round authorization naming another session does not pass to the new brain.
- `pause` writes the hold. If the current hold carries an authorization, the new pause ends it; the old bytes are kept under `coordination/drafts/`.
- `authorize` needs a hold and an appointed brain. It grants the listed future rounds to the appointed brain, bound to its session ID. With `--through-rotation` the grant follows the brain to a rotated successor; without it, the successor needs a new grant.
- `release` adds a `release` field to the hold and moves it to `coordination/drafts/`.

Every change to the hold first copies the previous bytes to `coordination/drafts/user-hold-*.json` and links them with a SHA-256, so the hold version bound by an in-flight manifest stays readable.

## Gates

Once `appointment.json` exists:

- `round_review.py mission` and `shared_obligations.py capture` refuse unless the calling process is the appointed brain. The caller is the Codex thread in `CODEX_THREAD_ID` if set, otherwise the Claude session in `CLAUDE_CODE_SESSION_ID`, so a Codex worker launched from a Claude brain is not the brain.
- `brain_watchdog.py` refuses a Codex thread that is not the appointed brain.
- A hold authorization with `dispatcher_session_id` passes only that session, Claude or Codex.

Without `appointment.json` these gates do nothing beyond the earlier behaviour. The user hold and the stall gate apply in both cases, and quota gates are checked before each dispatch as before.

## Rotation

- Codex: `brain_rotation.py claim` registers the successor and, when the predecessor was the appointed brain, carries the appointment to it.
- Claude: after the rotation monitor registers the successor in `paley-root.json`, the successor runs `python3 scripts/brain_control.py claim` in its own session. It succeeds only if the registry names this desktop session as current and the appointed brain's desktop session as previous.

The user's appointment words stay with the line of rotated sessions; the history in `appointment.json` lists each generation.
