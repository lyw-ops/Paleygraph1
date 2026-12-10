# R341 independent audit, line A: resume brief

The first auditor of R341 line A (a Claude Opus subagent of the generation-6 coordinator session 9d4eda9c-1be5-4ffb-91c6-899047c015a8) stopped at 2026-12-10 19:52 CST when that account hit its five-hour limit. Its background search was killed. Its report `research/claude-independent-audit-weighted-stepanov-341.md` (151 lines) is unfinished: Section 3.3 (searches and extremal examples) is announced but not filled in, and Section 8 (Judgment) reads only "(Final after Section 3.3.)".

You finish that audit. The full original brief is `coordination/missions/round-341/audit-a-341.brief.md`: read it first and follow it, including its working rules (English only, no Chinese characters or fullwidth punctuation; edit no repository file except the audit report and your own scripts `research/paley-341-audit-stepanov-*.py`; do not commit; do not start agents or sessions; long runs in the background and finished before you end).

## What to do

1. Read the original brief, the worker report `research/claude-weighted-stepanov-341.md`, its checker, and the unfinished audit report with its scripts (`research/paley-341-audit-stepanov-tables.py`, `research/paley-341-audit-stepanov-climb.py`).
2. Do not take the first auditor's verdicts on trust. Re-check the central step yourself: Lemma 1 (exact degrees, the prime-specific input), the non-vanishing of the Wronskian and the orders of vanishing in characteristic p (Lemmas 3 and 4, Section 4.5), and the derivation of Corollaries M and R. Where you agree, say so briefly; where you disagree, correct the report and say which earlier statement you changed.
3. Complete Section 3.3: the adversarial searches toward violations of Theorem W, Corollary M and Corollary R at primes up to a few hundred, exact clique numbers of Paley graphs at small primes, and the square controls. Keep each run short enough to finish (a few minutes each, in the background); report the closest approach to a violation and the script hash. Integer arithmetic only where an exact check is claimed.
4. Write Section 8 (Judgment) last: verdict per claim, every substantive correction, the effect on the record (rows B4 RNC, B5 M1, C25, UNV, U(c), C24, (G)), and how line A compares with line B, whose second audit (`research/claude-second-audit-direction-theorems-341.md`) has now confirmed line B's claims 1 to 5. State in the report header that the audit was completed by a second auditor after the first stopped on quota.

Your final message is at most fifteen lines: verdict per claim, every substantive correction, key numbers, and the judgment.
