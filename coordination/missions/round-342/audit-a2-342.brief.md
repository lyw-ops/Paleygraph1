# R342 independent audit brief, line A2

You are the independent auditor of round 342, line A2, of the Paley project. The repository root is the working directory `/Users/lyuyuwei/Paley`. Read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation. You took no part in the round. Do not trust the worker report, the coordinator or this brief; check everything against the sources and by your own derivation.

## What to audit

The worker report is `research/claude-weighted-wronskian-342.md` (Claude Opus subagent with repository access), with scripts `research/paley-342-wronskian-*.py`. The brief it answered is `coordination/missions/round-342/opus-weighted-wronskian-342.brief.md`, with the mission export next to it. U(c), D and M are defined in `research/claude-a2-spectral-edge-325.md`, Section 0. The worker reports outcome (B): a proved barrier for a stated method class. Claims (read the exact statements in the report):

1. **Target** F_2(K): U(c) restricted to signed two-level test functions sigma(1_A + theta 1_B) on supports of at most K sqrt p points, uniformly in theta; first step K = 2 (the size of R341 Lemma 2L).
2. **Lemma E** (linear independence and degrees at most p - 1 make the Wronskian nonzero); **Theorem W^s** (Theorem W for every Seidel switching, both orientations); **Corollary F** (every {-1, 0, 1} vector on a support of at most K sqrt p points has Rayleigh quotient at most (1 - 1/(4K^2) + 7K/sqrt p)^(1/2)); **Proposition J** (closed-form two-level inequalities).
3. **Theorem B (barrier):** within the class "Theorem W and W^s applied to every point set and shift set inside the support, every sign function, both orientations, plus ||T_S|| <= 1", no argument proves F_2(2) or Lemma 2L at |A| = |B| = sqrt p with a constant above 0.001; built from random block sign patterns and Lemma N, with an exact rational branch-and-bound certificate.
4. **Stop rule met;** open Lemma H (F_2 at |A| = |B| = sqrt p, needing information from outside the support).

## Checks, in this order

1. **Proofs line by line:** Lemma E (in characteristic p), Theorem W^s (does switching preserve every hypothesis of Theorem W, including the prime-specific degree step?), Corollary F (every constant), Proposition J.
2. **The barrier:** is the method class stated exactly, and does the proof cover the whole class claimed? Check Lemma N, the reduction to the relaxation, and replay the branch-and-bound certificate (`research/paley-342-wronskian-barrier-certificate.py`): say what it certifies, in exact arithmetic, and whether the box decomposition covers the domain. Is the barrier informative, or does it only say that a specific relaxation is weak?
3. **Consistency with line B2 of the same round.** Line B2 (`research/gpt-weighted-redei-342.md`, audit `research/claude-independent-audit-weighted-redei-342.md`) proves ||T_A|| <= 0.995 for every A with |A| <= 1.03 sqrt p, hence (audit E4) Lemma 2L at K = 1.03 for every theta. Check that this does not contradict Theorem B (the barrier is at total support 2 sqrt p and concerns line A's class only), and say precisely which two-level cases each line settles and which remain. Corollary F against B2: which is stronger, where?
4. **Stop rule and open lemma:** check the stop rule against known bounds (indicator case at |A| <= K sqrt p, ||M|| <= 1, R325 Theorems A to D, perturbation at small weights, and now B2's theorem). Is Lemma H a restatement of U(c) or of B2's open lemma (6)?
5. **Squares and filters:** square controls (1_{F_r}); filters 1 to 13 of `research/claude-route-status-audit-332.md`.
6. **Numerics:** replay the worker's scripts; independent exact or clearly labelled tests of Corollary F and the two-level Rayleigh quotients at a few primes up to about 2000 (scripts `research/paley-342-audit-wronskian-*.py`, runs finished before you end). Finite evidence only.
7. **Effect on the record** in the sense of `docs/ROUND_REVIEW.md`.

## Output

Write `research/claude-independent-audit-weighted-wronskian-342.md`: a verdict per claim, each correction stated precisely, numerical results with script names and hashes, the effect on the record, and a judgment section last. Save early and keep it updated. Do not edit any other repository file except your own scripts; do not commit; do not start agents or sessions. Your final message is at most fifteen lines: verdict per claim, every substantive correction, key numbers, and the judgment.
