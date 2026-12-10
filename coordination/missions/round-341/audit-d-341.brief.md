# R341 independent audit brief, line D

You are the independent auditor of round 341, line D, of the Paley project. The repository root is the working directory `/Users/lyuyuwei/Paley`. Read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation. You took no part in the round. Do not trust the worker report, the coordinator or this brief; check everything against the sources and by your own derivation.

## What to audit

The worker report is `research/claude-burgess-free-completion-341.md` (Claude Opus subagent with repository access; a re-run after the first Fable worker failed on quota, see `coordination/missions/round-341/fable-burgess-free-completion-341-redispatch.note.md`). Its scripts are `research/paley-341-burgess-*.py`. The brief it answered is `coordination/missions/round-341/fable-burgess-free-completion-341.brief.md`. The worker reports outcome (C) with a proved barrier (B). Claims, as the worker states them (read the exact statements in the report):

1. **Target and line plan.** The structured half of C16 (free codegree PSD completion, `research/gpt-free-nonedge-support-202.md`, `research/native-claude-audit-202.md`, row C16 of `research/claude-route-status-audit-332.md`). First step S1: for every subgroup G of Q with sqrt(p)/2 <= |G| <= 4 sqrt(p) and every character psi of G, Re sum over t in G, t != 1, of psi(t) tau(t) <= (1 - delta) p, with tau the Legendre trace; said to be equivalent to a coset-average form, to fail at q = r^2, and to be the family statement the R332 audit (row A10) says was never formulated.
2. **Lemma 1:** w(S) <= sqrt(|S| / theta_-) for every feasible spectral measure, sharp at squares (holds over all fields).
3. **Lemma 2:** a reduction of C16 to excluding concentrated mass on near-real frequencies; the worker says it is equivalent to C16 for suitable parameters (a localization, not progress).
4. **Partial results toward S1:** S1 is equivalent to the coset-average form and gives a fixed saving on every subgroup-supported dual; S1 holds for |G| <= (1/2 - kappa) sqrt(p); inside the window at most O(1) characters per subgroup can fail it.
5. **Barrier:** no uniform bound on shifted-subgroup character sums weaker than square-root cancellation relative to |G| can give S1 (bars Burgess-type and Weil-type sup bounds); per-frequency Deligne bounds and fixed-polynomial positional bounds stop at |G| = sqrt(p)/2.
6. **Numerics [N]:** c_free/p in [0.053, 0.075] at 117 primes up to 9949; squares forced to at least 0.115; prime optimizers spread; subgroup sums in the S1 window at most 0.893 p for p <= 10^4 against a stop threshold 0.95.
7. **Correction to the brief:** Burgess-type inputs were already used on the clique subclass of C16 in R213, R214 and R331, but never on non-clique duals.

## Checks, in this order

1. **Is S1 the right target, and does it pay?** Check the chain S1 (plus the inverse step the worker names) to C16 to (G) against the source files. Is S1 new, or a restatement of a recorded obligation (filter 13 of the route table in `research/claude-route-status-audit-332.md`)? Does it pass filters 1 to 12? Does it really fail at q = r^2, and is the stop rule (threshold 0.95) checked against what known tools give? The R340 and R341 line A stop rules both failed this test; look for the same defect.
2. **Proofs, line by line:** Lemma 1, Lemma 2, the equivalence of S1 with the coset-average form, the fixed saving on subgroup-supported duals, S1 for |G| <= (1/2 - kappa) sqrt(p), the O(1) bound on failing characters, and the barrier statement (state its method class exactly and check that the proof covers the class claimed). Verdict per item: proved, proved after corrections, not proved, with the exact gap.
3. **Numerics:** replay the worker's scripts, say what they do and do not test, and check the c_free/p figures and the subgroup-sum maxima at a sample of primes independently (exact or clearly labelled floating point; repository `.venv`; your scripts `research/paley-341-audit-burgess-*.py`; long runs in the background and finished before you end). Check the square comparison.
4. **Literature:** subgroup character sums of size about sqrt(p) (Bourgain, Glibichuk, Konyagin; Heath-Brown and Konyagin; Shkredov), and whether S1 or the barrier is known. Public pages only; send no repository content. Check the worker's claim about R213, R214 and R331 against those files.
5. **Effect on the record** in the sense of `docs/ROUND_REVIEW.md`: does line D remove or weaken any recorded obligation (C16, A10, others), or only add a new formulation and a barrier? For context only, R341 lines A and B have audits confirming RNC (B4) and M1 (B5) at primes; say in one paragraph whether those results bear on S1 or on the inverse step.

## Output

Write `research/claude-independent-audit-burgess-free-completion-341.md`: a verdict per claim, each correction stated precisely, numerical results with script names and hashes, the literature check, the effect on the record, and a judgment section last. Save the file early and keep it updated. Do not edit any other repository file except your own scripts; do not commit; do not start agents or sessions. Your final message is at most fifteen lines: verdict per claim, every substantive correction, key numbers, and the judgment.
