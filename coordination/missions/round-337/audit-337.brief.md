# R337 independent audit brief

You are the independent auditor of round 337 of the Paley project (repository root: the current working directory; read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation). You did not take part in the round. Do not trust the worker report, the coordinator or this brief; check against the sources.

## What to audit

Worker report: `research/gpt-k1-limit-certificate-337.md` (GPT Astra, one API call without repository access). It claims:

1. (M1) is decided no: no sequence in the level-one class satisfies statement (M) of R336 Proposition F5; the root ceiling of that class is `1/sqrt 2`, attained by `h = (1 - 1/sqrt 2) D x`. The tool is a separator lemma (its Section 2.2) built from a Fejer tilt of the arcsine law and tilts of the level-one fields.
2. The span `D(alpha x + beta x^2 + gamma x y)` of the round-32 nested family contains no certificate (Section 2.3), by one support point of the round-32 law.
3. (M) and K1 remain open; a level-two support inequality is named as the next question.

Sources the worker was given: `research/claude-k1-limit-energy-336.md`, `research/claude-independent-audit-k1-limit-energy-336.md`, `research/parallel-graph-shapes-23.md`, `research/parallel-fixed-width-13.md`, `research/joint-law-32.md`. Brief: `coordination/missions/round-337/gpt-k1-limit-certificate-337.brief.md`.

## Checks, in this order

1. Formula (1) for the root of `D F`, the identity `K U_q = (e - 1/sqrt n)/s_q`, the reduction to the projected class `D T_m(U_q)`, and the treatment of the constant mode. Check signs and normalizations against the R336 report (which variable is the Chebyshev argument, the value of `s_q`, the row of `K` at the root).
2. The separator lemma: the tilt identities, whether the round-23 record really states the product law the proof uses (even-indexed frequencies only? which marginals, which independence, which supports `d_m`), whether the densities `r_m` exist as claimed, the cancellation at `m = 1`, the extension to the closure, and the final inequality with conditions 3 and 4 of (M). State exactly which part of the round-23 law the result depends on and the status of that part on record.
3. Section 2.3: the root value `-alpha`, the function (4), and whether `(sqrt 2, 1, sqrt 2)` is a support point of the round-32 law as parametrized in `research/joint-law-32.md`.
4. A numerical spot check at two primes and one square of moderate size (use the repository `.venv`; the R336 checker `research/paley-336-k1-limit-energy-check.py` exposes `Field(p,k)` with `.K(v)`, `.n`, `.x`): the pairing (2) of the separator against a few level-one rows, and the ceiling example. Keep scripts in the scratchpad, not in the repository. Finite readings are evidence, not proof; say so.
5. Field-generality: does every step hold on both orientations and on squares.

## Judgment on the next lemma (required)

The campaign target is fixed: K1, through (M). The user asked for attacks on stated problems, not route exploration, so give a judgment on which single lemma round 338 should attack, with reasons from the mathematics:

- Is the worker's level-two support inequality decidable with inputs on record, and is a positive answer plausible? Compare with the cold orbit: its iterate at depth `N` is a level-`N` object with root-like parameter `g_N`, and the recorded limits are `g_1 -> 0.450`, `g_2 -> 0.679`. What do the level-one ceiling `1/sqrt 2` and these values suggest about whether any fixed level can contain a certificate, and hence whether a level-by-level search can ever prove (M)?
- If fixed levels cannot, what is the right quantitative statement (for example a bound on the least normalized norm of a level-`L` row with root `1 - eps`, or a monotone quantity for the limit recursion that makes `sum_t (1 - g_t^2)` converge), and which first case of it is decidable now?
- Name one question for round 338, stated so that a worker can prove or refute it, or say plainly that you see none.

## Output

Write `research/claude-independent-audit-k1-limit-certificate-337.md` with: verdict per claim (confirmed, confirmed with corrections, not confirmed), each correction stated precisely, the dependence on unrechecked records, the spot-check readings, and the judgment section last. Do not edit any other repository file. Your final message: the verdicts in a few lines and the round-338 question.
