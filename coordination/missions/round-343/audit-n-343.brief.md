# R343 independent audit brief, line N

You are the independent auditor of round 343, line N, of the Paley project. The repository root is the working directory `/Users/lyuyuwei/Paley`. Read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation. You took no part in the round. Do not trust the worker report, the coordinator or this brief; check everything against the sources and by your own derivation.

## What to audit

The worker report is `research/gpt-density-scale-input-343.md` (GPT Astra, one API call with web search, no repository access; raw output `coordination/drafts/round-343-gpt-density-scale-input-raw-output.md`). The brief it answered is `coordination/missions/round-343/gpt-density-scale-input-343.brief.md`, with the mission export next to it. U(c), T, D and M are defined in `research/claude-a2-spectral-edge-325.md`, Section 0. The worker reports outcome (B) with a positive rank result. Claims (read the exact statements in the report):

1. **Input and target:** the characteristic-p rank of the Paley matrix (Brouwer and van Eijl, J. Algebraic Combin. 1 (1992), Section 4.1) as a prime-specific input at density scale; the target, a three-cell exterior height estimate for flat signed vectors on at least |D|/25 points, and its payment (a Rayleigh gap of 1/4096 on that class).
2. **Lemma 1** (a rank bound for blocks of the integer Paley character matrix with at most n = (p-1)/2 columns and at least n + 1 rows) and **Corollary 2** (for every nonzero complex f on D and every three constants fitted on the exterior character cells, at least (p-1)/4 exterior rows disagree; inequalities (1) to (3)).
3. **Theorem 3:** the quantitative upgrade (4) that keeps the rank argument's robustness to adjoining p/16 extra columns fails at arbitrarily large primes, with a nearly balanced flat signed vector on a positive fraction of the actual D, while the extra-column form of Corollary 2 still holds for the examples.
4. **Stop rule met** for the extra-column method; the open lemma of Section 6 (the three-cell height test with the original columns only).

## Checks, in this order

1. **The cited input:** read the source (Brouwer and van Eijl, Section 4.1, and anything else cited) and confirm the exact statement and hypotheses, in particular what is prime-specific and what happens at q = r^2.
2. **Proofs line by line:** Lemma 1, Corollary 2 with (1) to (3), Theorem 3 with every constant and every use of a character-sum bound. For Theorem 3: is the example at genuine primes, on the actual D, and does it satisfy what the report says?
3. **Scope and payment:** is the target a restatement of U(c) or of a recorded obligation (filter 13 of `research/claude-route-status-audit-332.md`)? Is the claimed payment (1/4096 on the flat class) right? What does Corollary 2 alone give for <f, M f>, compared with ||M|| <= 1, R325 Theorems A to D (Theorem D is the Chebotarev and Tao statement), R342 line B2 and Corollary F? Is the rank input new against the record, or equivalent to R325 Theorem D?
4. **Stop rule and open lemma:** check the stop rule against known bounds. Is the open lemma of Section 6 decidable in one round, and is it implied by, equivalent to, or independent of U(c) restricted to flat signed vectors?
5. **Squares and filters:** square controls; filters 1 to 13 of the route table.
6. **Numerics:** independent exact tests of Corollary 2 and of the Theorem 3 construction at a few primes up to about 2000, and the report's finite diagnostic at p = 4001 if feasible (scripts `research/paley-343-audit-density-*.py`, repository `.venv`, runs finished before you end). Finite evidence only.
7. **Effect on the record** in the sense of `docs/ROUND_REVIEW.md`, and a **route judgment**: given this result, R342 line B2 and line A2, which single question would you give the next round toward U(c), and why; say so even if your answer is that the campaign should stop.

## Output

Write `research/claude-independent-audit-density-scale-input-343.md`: a verdict per claim, each correction stated precisely, numerical results with script names and hashes, the effect on the record, the route judgment, and a judgment section last (last heading `## Judgment`). Save early and keep it updated. Do not edit any other repository file except your own scripts; do not commit; do not start agents or sessions. Your final message is at most fifteen lines: verdict per claim, every substantive correction, key numbers, the route judgment and the judgment.
