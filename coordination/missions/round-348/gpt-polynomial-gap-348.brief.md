# R348 worker brief: a polynomial-rate, prime-specific uncertainty bound at density scale; prove or stop

You are the worker of round 348 of a research project on the Lovasz theta function of Paley local graphs. This round is a proof attempt on one precise question. It is not a route selection and not a survey.

## Setting

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, `r = sqrt p`, and `H` the Paley local graph on `Q` (`a ~ b` when `chi(a - b) = 1`). `theta_+ = theta(complement of H)`; Hoffman gives `theta_+ <= sqrt p - 1`. The milestone is

**(G)** `theta_+(p) <= c sqrt p` for some `c < 1` and all large primes `p = 1 mod 4`.

(G) is false at squares `q = r^2` (`theta_+ = r - 1`). Notation of the appended R347 report: `s(x) = chi(1 - x)` on `Q`; `D_+`, `D_-` the points of `Q` with `s = 1`, `s = -1`; `d = |D_-| = n/2`; `S = {1} union D_+`; characters `j` of `Q` with the unnormalized Fourier transform of `research/fourier.md`; `k(j) = r^(-1) sum over Q of s(x) j(x)`, the eigenvalues of the multiplicative convolution `T_Q` (the normalized Paley matrix `T = [chi(x - y)/r]` restricted to `Q x Q`); `b_j = sqrt(1 - k(j)^2)` for `j != 0`, `b_0 = 0`; the hole `E_t = {j : b_j <= t}`, that is the constant character together with the characters with `|k(j)| >= sqrt(1 - t^2)`; `F` the Fourier matrix, `F_{E, D_-}` its minor; the Gram matrix

`A_t = (1/d) F_{E_t, D_-} F_{E_t, D_-}^*`, with diagonal 1 and off-diagonal entries `(-1 - r k(i - j))/n`.

So `A_t = (2/n) P 1_{D_-} P` in the basis of the characters of `E_t`: `lambda_min(A_t) >= c` says that every function in the span of the characters of `E_t` has at least `c/2` of its `l^2` mass on `D_-` (audit Proposition G).

## Where the record stands

Agent acceptance after independent agent audits; not human certification. Read the appended R347 report and its audit first.

- R347 proved a direct criterion for (G): if some `h` on `Q` equals `delta_1` on `S`, has Fourier transform zero on `E_t` and transform bounded by `C`, then `theta_+ <= (1 - t^2/(4C))(sqrt p - 1)` (Theorem 4). Its proved first step is empty at every tested prime, and its prime-specific input (Lemma 2: the cross-block has rank `n - 1` modulo `p`; product of the `b_j` at least `p^(-(n-1)/2)`) is the per-sum fact that no normalized Jacobi sum is real of absolute value 1, plus a norm bound. It never sees the mask `S` and reaches about `sqrt p / 4` modes. Field-general coherence (Lemma 6) handles holes of fewer than about `sqrt p / 2` modes.
- The audit judged the worker's open lemma (35) (extension constant 10 at `t = p^(-1/5)`, about `p^(4/5)/pi` modes) not a one-round question, and named the question of this round instead.
- Four campaigns (R340, U(c) in R342 to R344, JR in R345 and R346, EH in R347) stopped at the same wall: every proved prime-specific input acts on about `sqrt p` points or modes, while each target lives at density scale. On record for the compression `T_{D_+}`: R325 Theorem D (`lambda_max(T_{D_+}) < 1` at primes, by the Chebotarev and Tao uncertainty principle, with no rate) and only exponentially small rates from norm arguments (R200 (5); R347 Corollary 8). U(c), the uniform form `lambda_max(T_{D_+}) <= 1 - c`, is open and is not the question here.
- Numerics on record (finite evidence): at `p <= 10009`, `lambda_min(A_t)` is 0.2 to 0.55 for `t` between `p^(-1/5)` and 0.3 and the hole behaves like a random set of characters of its size; on the quartic block `X_4` in place of the mask the extension is infeasible; at `q = 43^2`, `59^2` the subfield vector `1_Z`, `Z = F_r^x`, lies in the span of `E_0` and vanishes on `D_-`, so `lambda_min(A_t) = 0` for every `t`.
- Coordinator computation before this round (finite evidence): `1 - lambda_max(T_{D_+})` is 0.181, 0.147, 0.134 at `p = 1009, 1861, 3469` and 0.0181, 0.0117, 0.0091 at `q = 31^2, 43^2, 59^2`, that is about `0.5/sqrt q` at squares. The value at primes is close to `1 - 0.866`, what two projections of ranks 1/4 and 1/2 in free position would give.

## The question

**PG-A (primary, prime-specific).** There are a fixed `K` and `p_0` such that for every prime `p = 1 mod 4`, `p >= p_0`,

`lambda_min(A_t) >= p^(-K)` at `t = p^(-1/5)`.

Equivalently: every `g` in the span of the constant character and the characters with `|k(j)| >= sqrt(1 - p^(-2/5))` satisfies `sum over D_- of |g|^2 >= (p^(-K)/2) sum over Q of |g|^2`. The hole has `(1/pi + o(1)) p^(4/5)` characters (Xi's theorem, R347 (33)-(34)). The statement is false at prime squares. Any bound better than exponential in `sqrt p`, for example `exp(-p^(1/2 - delta))`, already counts as progress; say exactly what you prove.

**PG-T (secondary).** `1 - lambda_max(T_{D_+}) >= p^(-K)` for a fixed `K` (a polynomial-rate form of R325 Theorem D; (35) of R347 implies it with `K = 7/5`, audit Proposition P). Decide its status over every finite field of order `q = 1 mod 4`: by the numbers above it is not false at squares for `K >= 1/2`, so it may be a field-general statement. Prove it (field-general with the sharp exponent, or at primes), or show why neither is within reach. Say what PG-T would and would not give for PG-A and for (35).

## Your task

1. **State what is already known for both quantities** before attacking: the trivial bounds, coherence (Lemma 6) and its range, the determinant bound (Lemma 2) and what it gives for a minor rather than for the full cross-block, R200 (5), Corollary 8, and the literature on quantitative forms of Chebotarev's theorem on minors of the Fourier matrix of prime order and of Tao's uncertainty principle (least singular values of Fourier minors, restricted invertibility, lower bounds for the norm of a nonzero minor in a cyclotomic field). Note that `F` here is the Fourier matrix of the cyclic group `Q` of order `n = (p-1)/2`, which is not of prime order, while the additive Fourier matrix behind Theorem D is of prime order `p`: say which uncertainty principle applies to which statement, and translate PG-A into the additive side if that helps (the eigenspaces of `T` are spanned by additive characters `e_xi` with `chi(xi)` fixed).
2. **Attack PG-A to the end.** Wanted, in order: (A) a proof, with the exact rate; (B) a refutation, or a proved barrier for a named class of methods (say exactly which arguments it covers: norm and integrality arguments, moment and trace methods, coherence, equidistribution of Jacobi sums); (C) the strongest partial bound you can prove, the exact inequality at which the argument stops, and a test at primes `p <= 10^4`.
3. **Settle PG-T** as far as you can, including the square case with the exact constant if you can prove it.
4. **Controls.** For every step say what it gives (i) at prime squares `q = r^2`, where a step toward PG-A must fail; (ii) with the mask `D_-` or `S` replaced by the quartic block `X_4`, a translate, or its complement in `Q` (R347 Section 5.1: for every fixed `t` there are pairs `j`, `j + zeta` inside `E_t`); state what rate, if any, survives there; (iii) for a multiplicative-log interval; (iv) for an arbitrary hole of the same cardinality (R347 Theorem 9). A step that holds for (ii) or (iv) cannot prove PG-A with a rate that those controls violate.
5. **Do not** choose a new target, restate U(c), EH or (35), or propose a campaign. If the question cannot be decided, say so plainly and give the per-method reasons.

## Rules

- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference and hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature first and give exact references. If PG-A, PG-T or a statement implying either is known, say so with the reference; that settles the round.
- Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: PG-A proved, refuted, barred or partial (with the rate); PG-T status over primes and over squares.
2. Known bounds and literature for both quantities.
3. Statements and full proofs.
4. Controls (i) to (iv) for every step.
5. Cited inputs with status, and the exact place of every gap.
6. If not proved: the exact failing inequality and the one input that would close it.

## Working rules (single call, no repository access)

- All the material you need is appended below this brief, each file under a line `===== FILE: path =====`. Cite files by those paths and sections.
- You may search the web for published theorems; give exact references.
- Write your answer in English, with no Chinese characters and no fullwidth punctuation. It will be saved as `research/gpt-polynomial-gap-348.md`; end it with a section `## Verdict`.
- Mission export with the question, scope and outcome branches: `coordination/missions/round-348/gpt-polynomial-gap-348.md` (appended).
