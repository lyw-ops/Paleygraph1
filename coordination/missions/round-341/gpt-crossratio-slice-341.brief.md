# R341 worker brief, line C: cross-ratio energy below Bourgain's range (continuing R340)

You are the worker of line C of round 341 of a research project on the Lovasz theta function of Paley local graphs. You work in a single call with no access to the repository. The files you need are appended below this brief under lines of the form `===== FILE: path =====`. Web search is available. Write in English.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)` and `theta_- = theta(H)`; `H` is vertex-transitive, so `theta_+ theta_- = n`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. Conventions and the Fourier form of the program are in `research/fourier.md`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`).

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). **Any proof of (G) must use an input that fails at squares.**

## Why this round is different

Rounds 318 to 340 removed or weakened no proof obligation. The user decided to attack from several directions in parallel. Round 341 runs four independent lines, one per family of tools known to fail at squares: (A) exception-tolerant or weighted Hanson-Petridis/Stepanov polynomial methods, (B) direction theorems at primes, (C) cross-ratio energy and Bourgain-type expansion, (D) Burgess short sums and sum-product estimates. You work on one line. Inside your tool family the choice of target is yours, not the coordinator's. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.

## Line C: the R340 target and what its audit found

Read the appended R340 report and, above all, its independent audit (Lemma P, Proposition Q, corrections D1 and Q, Judgment). Notation: `m = floor(0.99 sqrt p)`, `A` in `F_p` with `|A| = m`, `h_g = |A cap gA|` for `g` in `PGL_2(p)` acting on the projective line, `(h)_j` the falling factorial, `M_4(A) = sum_g (h_g)_4 = sum_z R(z)^2` (cross-ratio coincidences).

- Target (R340): `M_4(A) <= 3.5 m^6` for every such `A`. It implies RNC (robust near-clique bound, appended R326 Section 0), a barrier input toward (G).
- Proved (R340 Theorem (3), given Bourgain, C. R. Math. 350 (2012) 793-796, Proposition 1, and Stevens-de Zeeuw Theorem 4): for an ineffective absolute `eta > 0`, `#{g : h_g >= m^(1-eta)} = O(m^(3/2))` at primes.
- Known tools (audit Lemma P): `#{g : h_g >= k} <= C' m^7/k^5` for `k >= C sqrt m`, hence `M_4 = O(m^(13/2))`. The target needs a power saving `m^(1/2)` over this.
- Open: estimate (4), the range `7 <= h_g < m^(1-eta)` with total at most `0.49 m^6`. It fails at squares in the intermediate range too (audit Proposition Q: `t = m^eta` Baer sublines).

**First step of this round (fixed by the R340 audit; attack this first).**

> **Lemma (next slice below Bourgain).** Prove that there are absolute constants `eta'` with `2 eta < eta' < 2/7` and `epsilon > 0` such that `sum over m^(1-eta') <= h_g < m^(1-eta) of (h_g)_4 <= m^(6-epsilon)` for all large `p`. Alternatively, prove that no argument using Bourgain's Proposition 1 as a black box together with point-line incidence bounds can give `o(m^6)` on any such slice. Known: Lemma P gives `m^(6+eta')`. The statement fails at squares: run the construction of Proposition Q with `m^eta < t < m^(eta'/2)`.

**Stop rule (fixed, sound by audit correction D1):** the line continues only if the round proves `o(m^6)` on a fixed power-width slice of `[sqrt m, m^(1-eta))`. Bounds that only improve the trivial `K m^6` estimate do not count, because Lemma P already does that.

Ideas the record has not tried (you are not bound to them): iterate Bourgain's expansion with the richness threshold lowered step by step (what exactly blocks `|U|^(1-delta)` from being pushed down?); the Bourgain-Gamburd machinery or Helfgott growth in `SL_2(p)` applied to the set of `k`-rich maps (a symmetric set of rich maps whose products stay rich: approximate-group structure, then classification, which at primes leaves only Borel, torus and small subgroups, while at squares `PGL_2(r)` appears); energy of rich maps under composition, `h_{g g'} >= h_g + h_{g'} - m` type inequalities in the high range; Rudnev's point-plane theorem applied to cross-ratio or to collinear triples on the image sets `P_q`; sum-product bounds for the cross-ratio set. After the fixed first step you may choose your own next target inside cross-ratio energy and Bourgain-type expansion in `F_p`, under the same rules.

## Your task

1. **Attack the slice lemma to the end.** Wanted, in order of preference: (A) a full proof with explicit `eta'` in terms of `eta` and `delta`; (B) a proved barrier for a stated black-box class, or a refutation at primes; (C) the strongest partial estimate you can prove (state the exponent you get on the slice against `6 + eta'` and against `6`), with the exact inequality at which it fails.
2. **Then give the line plan** (at most 20 lines): what the outcome means under the stop rule; if the line continues, the next lemma with explicit exponents and what known tools give for it; the full list of ranges of `h` still open for estimate (4).

## Rules

- Every step says where it fails on squares `q = r^2`.
- Label every statement: [P] proved here in full, [C] cited (appended file and place, or a published theorem with exact reference and its exact hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature first (rich Moebius or affine transformations over `F_p`, cross-ratio energy, collinear triples and quadruples, Bourgain's hyperbola incidences and later improvements, Shkredov's work on `SL_2(F_p)` actions and incidences, Rudnev-Shkredov, Murphy-Petridis-Roche-Newton-Rudnev-Shkredov) and give exact references. If the slice bound or its failure is already known, say so; that settles the round.
- Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: (A), (B) or (C); what is proved; whether the stop rule ends the line.
2. Literature findings with references.
3. Statements and full proofs.
4. Cited inputs with status, and the exact place of every gap.
5. Line plan and the open lemma for the next round, stated so that it can be checked or attacked directly.
