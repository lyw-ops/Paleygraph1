# R338 worker brief: the level-two joint law

You are the proof worker of round 338 of a research project on the Lovasz theta function of Paley local graphs. This is a proof attempt on one stated problem. Do not propose other routes, do not rank options and do not restate the problem in another language. You work in a single call with no access to the repository. The files you need are appended below this brief under lines of the form `===== FILE: path =====`. Write in English.

## Setting

Notation is that of the appended notes: `q = 1 mod 4` a prime power, `n = (q-1)/2`, `K` the real symmetric operator on even vectors over `Z_n` with `K 1 = 0` and `K^2 = I - J` (R336 report, Sections 0 to 2), the vector `x`, and the level-one fields `Y_m = K T_m(x)` of round 23 (`research/parallel-graph-shapes-23.md`, where the Chebyshev variable is `x` rescaled; the R337 audit, correction C1, explains the clash of letters between round 23 and the R337 report). Round 23 states the joint limit law of `x` and the `Y_m` (arcsine and independent averaged symplectic traces, on even-indexed frequencies). Rounds 31 and 32 determined one level-two family completely: for `y = K(x^2)` and `z = K(x y)`, the joint law of `(x, y, z)` with its monodromy group (`research/astra-nested-moment-31.md`, `research/astra-prime-phase-32.md`, `research/joint-law-32.md`).

## The problem

For fixed integers `a >= 1`, `b >= 2` define the level-two fields

    W_{a,b} = K( T_a(x) * Y_b ),      Y_b = K T_b(x),

with the same normalization of the Chebyshev variable as round 23.

**(J2)** For every fixed `M`, as `q` runs over all prime powers `q = 1 mod 4`, determine the joint limit law over the frequencies of

    ( x, Y_2, ..., Y_M, W_{a,b} : 1 <= a <= M, 2 <= b <= M ).

That means: the sheaf or convolution word behind each `W_{a,b}` (rank, weights, local monodromy at the singular points, self-duality and its sign), its geometric and arithmetic monodromy group, the marginal limit law, and exactly which independences or couplings (determinant characters, Jacobi-sum phases, shared factors) hold between the `W_{a,b}` and the level-one fields and among the `W_{a,b}` themselves. State on which set of frequencies the law holds (round 23 uses even-indexed frequencies) and what happens on the rest.

**First decidable case, to settle before the general one.**

**(J2a)** The combined joint law of `( x, Y_2, ..., Y_M, z )` with `z = K(x K(x^2))`: join the round-23 symplectic factors to the round-32 rank-three factors. Is `z` asymptotically independent of `(Y_3, ..., Y_M)` given `(x, Y_2)`? Is there any coupling beyond the one round 32 records?

**Then decide (C2).** With `D = I - J - K` and the conditions of statement (M) (R337 report, Section 2, and R336 Proposition F5): does every sequence in the closure of `{ D(f(x) + gamma x K(x^2)) : f continuous, gamma real }` satisfying conditions 1, 2 and 4 have `limsup (1 + h_q(0)/sqrt n) <= 1/sqrt 2`? The R337 separator (a nonnegative bounded test vector built from tilts of the level-one law) is the tool to extend; say exactly which property of the level-two law the extension needs (for example conditional centering of `z`-type fields on a set of frequencies of positive density) and prove that property or show that it fails.

## What is known and what is not

- Second moments are free: `||K F||^2 = ||F||^2 - (mean F)^2` in the normalized norm, and `<K F, G> = <F, K G>`. Mixed moments of `W_{a,b}` against functions of `x` alone or against a single `Y_c` therefore follow from the level-one law. Anything else needs (J2).
- The round-23 law is an early-pass record resting on `research/parallel-witness-6.md` and Katz's convolution theorems; no audit has rechecked its proof. If your argument needs it, state exactly which part. If you find that part wrong or unproved, say so: that is a result.
- The pass 13 package (`research/parallel-fixed-width-13.md`) gives pointwise bounds and odd means only.
- A Hilbert-space toy model (R336 Proposition T) in which each application of `K` produces a fresh independent field does not match the fields at depth 3 (limit energy 4.7826 in the toy against 4.6731 in the fields), so do not assume freshness.

## Rules

- Field-general: all prime powers `q = 1 mod 4`, both orientations, squares `q = r^2` included. For every cited theorem say whether it is stated for varying characteristic, for fixed characteristic with growing degree, or both, and where a restriction on the characteristic relative to `a`, `b`, `M` could hide.
- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference; web search is available to check references such as Katz, Convolution and Equidistribution, and Goursat-Kolchin-Ribet), [N] numerical or heuristic. Mark every gap as a gap.
- Minimum acceptable result if the full law is out of reach: the exact sheaf-theoretic description of `W_{a,b}`, the list of low mixed moments that you prove, and the single group-theoretic statement that is missing, stated so that it can be the question of the next round.
- Products of two or more level-one fields inside `K` are out of scope unless the single-product case is finished.
- Do not trust this brief's summary over the appended files. If they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: (J2a), (J2) and (C2), each proved, refuted or open, and what is proved.
2. Statements and full proofs.
3. The list of cited inputs with status, and the exact place of every gap.
4. One page at most: the single missing statement if the problem stays open.
