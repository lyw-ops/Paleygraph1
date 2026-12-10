# R339 independent audit brief

You are the independent auditor of round 339 of the Paley project (repository root: the current working directory; read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation). You did not take part in the round. Do not trust the worker report, the coordinator or this brief; check against the sources.

## What to audit

Worker report: `research/gpt-prime-step-339.md` (GPT Astra, one API call with web search and without repository access). Brief it answered: `coordination/missions/round-339/gpt-prime-step-339.brief.md`. The target was the milestone (G): `limsup theta_+(p)/sqrt p < 1` along primes `p = 1 mod 4`. The report claims:

1. **Literature:** finite LP and SDP bounds below `sqrt p` for the Paley clique number exist (Magsino-Mixon-Parshall and others), but no published proof of (G) or of a uniform fixed-factor saving for the ordinary local theta; the `p = 13` example `H = C_6`, `1 + theta_+ = 3 < sqrt 13`.
2. **Line C18** (independent codes in `H boxtimes H`; R204 gives `theta_+ <= n/sqrt m` for a code of size `m`), and **outcome (C):** for large `q`, among independent codes keeping at least `8192 sqrt q` words of the normalized line `L = {(x, a x + 1)}`, the optimum is exactly `n/2 + alpha(H)`, over every field `q = 1 mod 4` (squares included); so any C18 construction with fixed gain must keep fewer than `8192 sqrt p` words of every normalized line. Proof: Section 3, formulas (1) to (5).
3. **A finite test at p = 4001, a = 3:** the minimum over admissible `(u, v)` of the stated count exceeds 200.

## Checks, in this order

1. **Section 3 in full:** independence of `L` and of `L union (I x {1})`; inequality (4); the count of exceptional single labels from the Gram matrix `qI - J`; the count of exceptional pairs (the Weil inputs, the inner-product bound `3r`, the sign choice and the Cauchy-Schwarz step); the bound `|I|^2 <= q` for independent sets; the outsider bound (3); the conflict bound (5) with its four-factor expansion and the roots being distinct; the final step to (1), including the case `v = 1` and the claim that column 1 holds at most `alpha(H)` words. Check that every constant is right and that "for all sufficiently large q" is justified.
2. **Novelty against the record:** compare with `research/gpt-partial-matching-gain-204.md` ("An explicit extra word", "Rigidity at a Moebius component") and its audit `research/native-claude-audit-204.md`, with R205 and R206 (`research/gpt-matching-conflict-theta-205.md`, `research/gpt-matching-clique-profiles-206.md` and audits), and with R334 (`research/gpt-code-gain-334.md`, `research/claude-independent-audit-code-gain-334.md`, which recorded that near-full ambient matchings restrict to at most `n/2`). Is the result new, an extension (codes instead of matchings), or a restatement? Apply filter 13 of `research/claude-route-status-audit-332.md`.
3. **The p = 4001 test:** run it exactly (integers only, modulo 4001) with the repository `.venv`; scripts in the scratchpad, not in the repository. Report the minimum and where it is attained. Also run the same count at one square order (for example `q = 61^2` is not `1 mod 4` friendly; choose a square `q = r^2` with `r` prime and `q = 1 mod 4`, which holds for every odd `r`) to confirm that the obstruction is field-general as claimed. Arithmetic in `F_{r^2}` needs a quadratic extension; implement it or say why you skipped it.
4. **Literature claims:** you may read public arXiv abstract pages and papers to check the cited references (Magsino-Mixon-Parshall arXiv:1907.05971; Hanson-Petridis arXiv:1905.09134; Yip arXiv:2004.01175, 2010.01784, 2304.13213; Kunisky arXiv:2303.16475; Kunisky-Yu arXiv:2211.02713; the cited arXiv:2603.29571 and arXiv:2610.22971; Gaar-Pucher). Send nothing to any service beyond fetching public pages, and include no repository content or personal data in any request. Report for each whether it exists and says what the report attributes to it. Flag any reference you cannot find.
5. **The `p = 13` example.**

## Judgment (required)

- Does the round bring any payment toward (G) or Conjecture 26? Is the obstruction a barrier for the C18 line as a whole or only for constructions near a line?
- The coordinator's working view is that every route to (G) needs an exception-tolerant or weighted form of the Hanson-Petridis polynomial method, for which no technique exists; the report says its result does not justify that view. Give your own judgment.
- Name one question that a future round could prove or refute and that would pay toward (G), or say plainly that you see none. The project pauses dispatch after this round unless the user decides otherwise.

## Output

Write `research/claude-independent-audit-prime-step-339.md` with: verdict per claim (confirmed, confirmed with corrections, not confirmed), each correction stated precisely, the test results, the literature check, and the judgment section last. Do not edit any other repository file. Your final message: the verdicts in a few lines, every correction, the test numbers and the judgment.
