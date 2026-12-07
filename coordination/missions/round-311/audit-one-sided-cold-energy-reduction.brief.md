# Brief: independent audit of the round 311 one-sided cold energy report

You are a fresh audit session of the Paley project. The repository is /Users/lyuyuwei/Paley. You audit one research report. You do not coordinate, dispatch, accept or commit anything, and you start no other session.

## Order of work

1. Read `AGENTS.md` and `docs/WORKFLOW.md`.
2. Read the mission statement in `coordination/missions/round-311/prove-one-sided-cold-energy-reduction.md`. Do not read the candidate report yet.
3. Make your first write the audit report `research/native-claude-review-one-sided-cold-energy-reduction-311.md`, opening with the heading `## Independent outline before reading the candidate`. From the mission alone, write down what you expect and how you would prove or refute it: the effect of replacing K by -K on the cold orbit, including the marked coordinate; the recursion for the mean of x_t over the comb of a coherent subgroup; a one-step balance for N_t; and your own guess for the verdicts on (a), (b), (c). Keep this section in the final report unchanged.
4. Only then read the candidate `research/gpt-one-sided-cold-energy-reduction-311.md` (SHA-256 04c27ee9d7689e4c59ad224c5d429660d6ea53f75c8079faaa321696c2b55354) and the sources it cites.

Do not open `coordination/shared-obligations/`, `coordination/round-311-inflight.json`, `coordination/drafts/round-311-dependency-assessment.json`, `coordination/round-310.json`, the `coordination/brain/` directory, or the other mission and briefs in `coordination/missions/round-311/`. Do not read prior conversations.

## Files you own

- `research/native-claude-review-one-sided-cold-energy-reduction-311.md`. Save early and keep it current.
- Optional checks: `research/paley-311-audit-reduction-*.py` with outputs under the same prefix. Run Python as `.venv/bin/python -B` with `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`. Keep any single run under ten minutes.
- Touch no other file. The candidate report and its scripts and rows keep their bytes. Run no git command that changes anything. Every file you write is in English with no Chinese characters.

## What to check, component by component

For each item say supported, corrected (give the corrected statement) or inconclusive (name the first missing premise). Label each piece of support as mathematical proof, exact or outward-interval computation, or binary64 diagnostic.

1. Part (a). Check the claim against the original definitions in `research/gpt-isolated-audit-220.md` (Section E and the D2 statement) and the transfer in `research/gpt-review-direct-optimizer-energy-308.md`. Verify the scaled endpoint and credit, the threshold in the same units, the treatment of the marked coordinate, the size of the D2 error and the exponent count that turns N_b=o(sqrt(T)) into the credited tail o(sqrt(n)) at every fixed eta>0. State exactly which earlier statement is used and whether its hypotheses and quantifiers are met for the true cold endpoint at b=4T.
2. Identities (1) and (2), and the reflection fact with the marked coordinate.
3. Both counterexamples in (b): K=I-J and K=S-J. Check that each meets every hypothesis of question (b) in the mission, including the subgroup, the sign and m<=(1-kappa)sqrt(n), and that the stated bounds follow.
4. The genuine square witnesses: A and B nonnegative, KA=A-j, KB=j-B, A_0, B_0, the bound k_i<=r/n, and the diagonal entries of the projections. Check them in exact arithmetic for at least r=5, 7, 9 and 13 with your own code. r=9 tests a prime power.
5. Inequality (3) and the strict signs of both sums for every h>=1, with and without the mark. Check the completion of the square and the constant (r-2)/(r^2-1). Confirm the signs numerically on the true orbit at two small squares in both orientations.
6. Inequality (4) and the Cauchy-Schwarz lower bound. State plainly what is proved and what is conditional.
7. Balance (5), the bound N_b<=sum of positive parts of W_t, the commutator form, and the claim that (6) is sufficient. Check tie conventions.
8. Bound (7): every step, the use of the R308 cap count and whether that count was established for all odd prime powers r or only for primes, the exponent 1/10, and the passage to the reversed work bound.
9. The control answers: for (6) and for the stronger benchmark, is the report's statement of what is proved, what is finite evidence and what is unknown accurate?

## Replay and independent recomputation

- Replay the two saved scripts with the commands in the candidate report and compare the output with the saved rows byte for byte or, if bytes differ, to the stated precision. Report the result either way.
- Write your own implementation of the cold orbit, not derived from the candidate's script, and recompute the table columns for r=31 and r=103 and for the prime 10009: the left side of (6) divided by sqrt(T), N_b/sqrt(T), and D_b. Report agreement or the discrepancy.

## Report

Close with `## Verdict`: one line per component above, then the exact statement you consider established, the statements you consider conditional or finite evidence only, and the first remaining estimate. An audit is not acceptance. Do not claim the first gate or any asymptotic statement beyond what is proved.
