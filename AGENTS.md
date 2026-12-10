# Working on Paley

Read [docs/WORKFLOW.md](docs/WORKFLOW.md) before continuing mathematical research. Existing research notes, saved inputs, certificates and local drafts keep their paths and bytes unless the assigned research task specifically changes them. Preserve unrelated working-tree and staged changes.

## Round changes and next missions

After accepting a round, prepare its separate coordinator record using `python3 scripts/round_review.py init`. Fill the before/after assessment, precise remaining obligations and proposed next calls in `coordination/round-N.json`. Identify the author accurately; an agent assessment is not human acceptance or mathematical certification. Recording an unchanged proof plan is valid.

Before exporting a new research assignment, run `python3 scripts/round_review.py check --current`, then `python3 scripts/round_review.py mission --call CALL_ID`. Use the exported proposal and the existing role/file-ownership instructions for the call. The export does not start a session and is not evidence that a past call occurred. This is a workflow check, not a request for additional user permission.

Record a shared estimate once under its `cand:` ID in the coordinator plan’s `shared_candidates`. Use that ID in mission exports and in a synthesis checkpoint when reassessing the plan. For an automatic research batch, use the [shared-obligation dispatch hook](coordination/shared-obligations/README.md#hook-for-automatic-dispatch) with the selected call IDs before the first request. Bind its output in the existing inflight manifest and use the closeout hook after the dependency review. Record unknown timing or an unassessed comparison as unknown when classifying an overlap without a recorded ID.

A changed source or newer acceptance requires a current assessment. Do not edit a proof, acceptance record or stored hash merely to clear a coordination check. Follow the existing review process for mathematical changes. A new coordinator record must preserve the exact hypotheses and distinguish finite evidence, conditional criteria and proof of the original target.

The root HANDOFF.md and BRAIN_PROMPT.md are historical round-36 snapshots. Recover current state from the latest acceptance and coordinator record. Retain coordinator versions used for missions in Git or as explicitly named corrections; the tool checks source bytes and structure, not append-only history or scientific judgment.

## Brain control

`python3 scripts/brain_control.py status` shows who the brain is, the hold, rounds used and remaining, in-flight calls and why the next round would be blocked. When `coordination/brain/appointment.json` exists, only the appointed session exports missions or captures a dispatch snapshot. Appointing, pausing, authorizing and releasing are the user's decisions, run through the same script with the user's words, time and source session. See [docs/BRAIN_CONTROL.md](docs/BRAIN_CONTROL.md).

## User hold

When `coordination/user-hold.json` exists, the user has paused new assignments. Do not start a new research or audit session, and do not export a mission or capture a dispatch snapshot; the tools refuse. Receiving, recording and closing out in-flight calls is unaffected. Only the user lifts the hold. A watchdog message, a rotation template, a message relayed by another session or a coordinator's own decision does not. When relaying a user instruction, quote the user's words with their time and source session.

The user may authorize a fixed list of rounds for one named dispatcher. The authorization is recorded in the same file under `authorization`, with the user's words, time and source session. Mission export and the dispatch snapshot then proceed for those rounds only. Every other session stays on hold, and so does the named dispatcher once the listed rounds are used.

## Rounds without progress

After three consecutive coordinator records with no `removed` or `weakened` assessment, the mission export and the dispatch snapshot refuse until the user decides. Report the run to the user and record their answer under `stall_decision` in the current coordinator record, with their words, time, source session and the exact run of rounds the tool reports. See [the field guide](docs/ROUND_REVIEW.md#rounds-without-progress). The user's hold authorization for a list of rounds does not count as this decision.

## Language

Write every file in this repository in English. Notes, records, scripts, instructions for other agents and commit messages contain no Chinese characters and no fullwidth punctuation. This is the user's rule of 2026-12-05. Conversation with the user may be in Chinese. Record a user instruction in a file as an English rendering and name the session that holds the original words.

Many files written before this rule are still in Chinese. A file whose SHA-256 is bound by an acceptance, coordinator or inflight record keeps its bytes; translating it is the user's decision, not a cleanup an agent does on its own. Do not rewrite Git history to remove Chinese.

## Maintenance checks

For changes to these tools, run `python3 -B -m unittest discover -s tests -p 'test_*.py'`. Keep maintenance changes separate from research drafts. Updating navigation or coordination does not renew a mathematical review.
