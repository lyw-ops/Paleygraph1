# Campaign: the a = 2 spectral edge U(c)

Coordinator note by Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411, 2026-12-08. User authorization: rounds 325 to 335 (coordination/user-hold.json). This is a working plan, not an acceptance.

## Target

For a fixed c > 0 and all large primes p = 1 mod 4, the top eigenvalue of M_p = (chi(x-y)/sqrt(p))_{x != y in D_+}, with D_+ = {x in (F_p^x)^2 : chi(1-x) = +1} the common neighbourhood of 0 and 1, is at most 1-c, including the all-ones direction.

Why this target: R324 (audited) showed that U(c) implies the unrestricted dispersion estimate for every strip law with effective support at most K sqrt(p) (e of order c^3/K). That is the structured half of the static-LP route to limsup theta_+/sqrt(p) < 1 (R322, R323). U(c) also gives theta(complement of G_{p,2}) <= (1-c) sqrt(p) + 1. Numerically the top eigenvalue sits near sqrt(3)/2 on primes up to 512009. On ordinary squares one subfield outlier sits near 1 - 0.5/r. [R324 acceptance](../../research/round-324-acceptance.json)

## Method

- One decidable lemma per round, with the four controls first and an independent audit before the next round (coordination/drafts/round-296-convergence-rules.md).
- The target is fixed: rounds do not reselect routes.
- Hard proofs go to Claude Fable and audits to a fresh Claude Opus subagent.
- GPT reviews the campaign direction once the Codex weekly quota is below its gate.
- No outside outreach (user, 2026-12-08).

## Lemma queue (to be reordered after R325)

1. R325: a first attack from Kunisky's a = 1 template (arXiv:2303.16475). It should locate where the method breaks at a = 2, or give a partial edge bound.
2. Moment degree: control tr(M_p^{2k}) up to a degree k(p) that suffices for an edge bound.
3. Degenerate configurations: count them in the expansion of the D_+ indicator. The square-field subfield structure must enter exactly here.
4. The all-ones direction and the rank-one J term, handled separately.
5. Bulk law at a = 2 (Kunisky Conjecture 1.8), if the edge argument needs it.

## Progress log

- R325 (closed, audited): all-ones direction harmless (Theorem B); U(c) equivalent to a uniform quantitative Chebotarev statement for (nonsquares and 0) x D_+ (Theorem D, Proposition D1); Theorem C proved; trace methods with field-general term bounds cannot prove U (Proposition E), so queue items 2, 3 and 5 are retired as stated.
- R326 (closed, audited): RNC not proved. Exceptions are tolerated only at the trivial exponent, for additively structured sets (Theorem S) and below energy (3-delta) n^2 (Proposition A). The stop rule is met: **the campaign stopped after R326**. Rounds 327 to 335 are unused.
- R327 (closed, audited): the user chose to continue on the low-energy window of RNC; worker Fable on the minimal instance M1 (perfect-matching bad graph). M1 not proved. Each exceptional point costs its full multiplicity in schemes linear in the character (Proposition R); Theorem A gives only n <= 4 + sqrt(2p-6). The gap is one chi-free nonvanishing statement (UNV) with no technique and no reachable test case. The stop rule remains met: **the campaign stopped after R327**. Rounds 328 to 335 are unused.
- R328 (closed, audited): at the user's request Claude Fable reselected the route across both open lines (GPT quota exhausted). No candidate passes the filters; the audit agrees. Conditional on R20 (7), the subgroup case of M1 holds (reading X2). The pause is kept; rounds 329 to 335 are unused.
- R329 (closed): GPT Astra, through the OpenAI API at the user's request, reviewed the R328 verdict and confirmed the pause. Rounds 330 to 335 are unused.
- R330 (closed, audited): GPT Astra proposed one new route (restricted ambient strong-square codes); refuted at primes and a sub-case of R203 to R206. R331: five GPT routes at once, at the user's request.
- R331 (closed, audited): five GPT routes, all deductions confirmed, none passes the filters (one diagnostic bound, three proved negatives, one capped M1 strengthening). R332: full-ledger route status audit, at the user's request.
- R332 (closed, audited): full-ledger route status table, 46 routes (A 12, B 5, C 28, U 1 after corrections); the old routes are not dead as a whole. Rounds 333 to 335 are unused.
- R333 (closed): R20 confirmed at source; the subgroup case of M1 and the other R328 readings are unconditional. R334: code-gain route via GPT Astra (user choice).
- R334 (closed, audited): code-gain route; one diagnostic negative (near-full ambient matchings restrict to at most n/2), no proof round. Round 335 is unused.
- R335 (closed, audited): Q1 of a Fable route selection (Conjecture 26 reduction) holds but restates row C5. The authorized rounds 325 to 335 are used up.
