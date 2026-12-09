# R338 independent audit brief

You are the independent auditor of round 338 of the Paley project (repository root: the current working directory; read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation). You did not take part in the round. Do not trust the worker report, the coordinator or this brief; check against the sources.

## What to audit

Worker report: `research/gpt-level-two-joint-law-338.md` (GPT Astra, one API call without repository access). Brief it answered: `coordination/missions/round-338/gpt-level-two-joint-law-338.brief.md`. It claims:

1. **(J2a) proved, given the round-23 and round-32 group identifications:** the joint Mellin group of `(x, Y_2, ..., Y_M, z)`, `z = K(x K(x^2))`, is the round-32 determinant-constrained group times `Sp(d_m)^2` for `3 <= m <= M`; the law holds on all nonzero frequencies and on each parity class; `(Y_3, ..., Y_M)` is independent of the whole triple `(x, Y_2, z)`.
2. **(C2) proved on the same inputs:** the class `closure{D(f(x) + gamma x K(x^2))}` has root ceiling exactly `1/sqrt 2` under conditions 1, 2 and 4 of (M); conditional centering of `z` is not enough and a further bounded tilt on the determinant cosets supplies the cancellation.
3. **(J2) open:** a pure generator for each `W_{a,b}`, its ranks, inertia representations, failure of convolution self-duality, the four-term trace word, `GL` as the single-generator group for `a < b`; the joint group and arithmetic determinant phases are not identified. Section 4 names the single missing classification.

Sources the worker was given: the R337 report and audit, `research/joint-law-32.md`, `research/astra-prime-phase-32.md`, `research/astra-nested-moment-31.md`, `research/nested-lift-31.md`, `research/parallel-graph-shapes-23.md`, `research/mixed-shape-witness-23.md`, `research/parallel-witness-6.md`, `research/parallel-fixed-width-13.md`, `research/claude-k1-limit-energy-336.md`.

## Checks, in this order

1. **The joining argument (Section 2.1).** Is the `m = 2` pair of round 23 really the round-32 Legendre pair, so that it is not counted twice? Check the Goursat-Kolchin-Ribet step: the projections it assumes, the treatment of the centre and of the determinant constraint, the exclusion of diagonal ideals (dimension count for `sl_3` against `sp_{2j}`; note `sp_2 = sl_2` has dimension 3 and round 32 also has `SL_2` factors: is a diagonal between the round-32 `SL_2^2` factors and `Sp(2)^2` at `m = 2` or `m = 3` (where `d_3 = 2`) correctly excluded or correctly identified?). Check the arithmetic group and the passage from the group to the law on all frequencies and on each parity class, including which statements of the round-23 and witness-6 notes it rests on and whether those notes state them.
2. **The separator for (C2) (Section 2.2).** Every identity, the tilt on the determinant cosets, the cancellation, the extension to the closure, the final ceiling and its attainment. Compare with R337 Section 2.2 and its audit.
3. **Sections 2.3 to 2.5.** The convolution word for `W_{a,b}`, ranks, local monodromy, the determinant formula `det C_{a,b} = L^{star (b-a)_+}`, the claim of `GL` for `a < b`, and each low mixed moment listed as proved. Recompute at least the moments that can be checked from `K^2 = I - J` and the level-one law.
4. **Numerical spot checks** at two primes and one square of moderate size (repository `.venv`; the R336 checker `research/paley-336-k1-limit-energy-check.py` exposes `Field(p,k)` with `.K(v)`, `.n`, `.x`): independence of `z` and `Y_3, Y_4` through a few mixed moments, the (C2) separator pairings against a few rows of the class, and two or three of the level-two moments of Section 2.5 for small `(a, b)`. Keep scripts in the scratchpad, not in the repository. Finite readings are evidence, not proof.
5. **Field-generality:** both orientations, squares, characteristic restrictions in the cited theorems.

## Judgment (required)

The campaign target is K1 through statement (M); R337 showed level one caps at `1/sqrt 2` and its audit named the defect floor `eps_L(B)` as the quantitative form. The user asked for attacks on stated problems, not route exploration. Say, with reasons from the mathematics:

- What do (J2a) and (C2), if confirmed, change for K1? Is there now a provable general statement that every fixed level caps at `1/sqrt 2`, and what would it need?
- Is the missing classification of Section 4 a lemma that one more round can settle, or a program? Is there a smaller decidable piece that still advances (M)?
- After R337 and R338, is the K1 campaign paying, in your judgment? Name one question for round 339 that a worker can prove or refute, or say plainly that the campaign should stop here and why.

## Output

Write `research/claude-independent-audit-level-two-joint-law-338.md` with: verdict per claim (confirmed, confirmed with corrections, not confirmed), each correction stated precisely, the dependence on records never rechecked, the spot-check readings, and the judgment section last. Do not edit any other repository file. Your final message: the verdicts in a few lines, every correction, and the judgment.
