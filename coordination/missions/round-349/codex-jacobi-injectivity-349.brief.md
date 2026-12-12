# R349 worker brief: injectivity of the Jacobi hole on D_- at t = p^(-1/5); prove or stop

You are the worker of round 349 of a research project on the Lovasz theta function of Paley local graphs. You run as a Codex session in the repository `/Users/lyuyuwei/Paley` with code execution. This round is a proof attempt on one precise question. It is not a route selection, not a survey and not a new campaign.

## Setting

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares (a cyclic group of order `n = (p-1)/2`), `r = sqrt p`, and `H` the Paley local graph on `Q` (`a ~ b` when `chi(a - b) = 1`). `theta_+ = theta(complement of H)`; Hoffman gives `theta_+ <= sqrt p - 1`. The milestone is

**(G)** `theta_+(p) <= c sqrt p` for some `c < 1` and all large primes `p = 1 mod 4`.

(G) is false at squares `q = r^2`. Notation of R347 (`research/gpt-route-selection-347.md`) and R348 (`research/gpt-polynomial-gap-348.md`): `s(x) = chi(1 - x)` on `Q`; `D_+`, `D_-` the points of `Q` with `s = 1`, `s = -1`; `d = |D_-| = n/2`; `S = {1} union D_+`; characters `j` of `Q` with the unnormalized Fourier transform of `research/fourier.md`; `k(j) = r^(-1) sum over Q of s(x) j(x)` (normalized Jacobi sums, real); `b_j = sqrt(1 - k(j)^2)` for `j != 0`, `b_0 = 0`; the hole `E_t = {j : b_j <= t}`, that is the constant character together with the characters with `|k(j)| >= sqrt(1 - t^2)`; `F_{E, D_-}` the minor of the Fourier matrix of `Q`; `A_t = (1/d) F_{E_t, D_-} F_{E_t, D_-}^*`, with diagonal 1 and off-diagonal entries `(-1 - r k(i - j))/n`.

## The question

**INJ.** For every sufficiently large prime `p = 1 mod 4`, at `t = p^(-1/5)`: no nonzero `g` on `Q` whose Fourier transform is supported in `E_t` vanishes identically on `D_-`. Equivalently `lambda_min(A_t) > 0`; equivalently `F_{E_t, D_-}` has full row rank `e = |E_t|`.

`e = (1/pi + o(1)) p^(4/5)` (Xi's theorem, R347 (33)-(34), R348 (5)), and `d` is about `p/4`, so the matrix is very far from square. INJ is false at prime squares: there the subfield vector `1_Z`, `Z = F_r^x`, has Fourier support in the hole and vanishes on `D_-` (R347 Section 5.3, R348 Section 4.2).

INJ is necessary for PG-A (`lambda_min(A_t) >= p^(-K)`) and for the open lemma (35) of R347; it does not imply them. It is the weakest prime-specific statement at density scale that the record names as open. Every proved prime-specific input on record acts on about `sqrt p` points or modes.

## Where the record stands (read these first)

- `research/gpt-polynomial-gap-348.md` and its audit `research/gpt-independent-audit-polynomial-gap-348.md`. In particular:
  - Theorem 5 (Section 3.4): if `n = 2 ell` with `ell` an odd prime, every hole of size at most the number of pairs `{x, -x}` inside `D_-` (about `p/16`) is injective, by the CRT split `Q = Z/2 x Z/ell` and Tao's uncertainty principle on `Z/ell`. The audit (Section 2.2, Loukaki, Bull. LMS 2025, Theorem A) raises this to about `p/8` on the same class. Neither covers general `n`.
  - Theorems 1 and 2 (Section 3): `tr(A_E - I)^2 = e^2/n + O(e/r)` and `det A_E <= exp(-V_E/4)` for every hole of this size on the genuine mask; this bars absolute determinant extraction of a rate, not injectivity.
  - Section 5.4: the arbitrary-hole control at cardinality `p^(4/5)/pi` is not refuted by R347 Theorem 9, which works at fixed density only.
  - Section 6.1: the relative minor estimate (77) that would give PG-A.
- `research/gpt-route-selection-347.md` (Lemmas 1, 2, 6, Theorem 4, Theorem 9, Sections 5.1 to 5.4) and its audit `research/claude-independent-audit-route-selection-347.md` (Propositions G and P, Section 8).
- `research/fourier.md`, `research/square-order-control.md`, `research/claude-scale-barrier-343.md` (Lemma Q, Theorems 1 and 3), `research/claude-route-status-audit-332.md` (filters).
- Finite evidence on record (`research/paley-348-coordinator-replay.py`): at `p = 1009, 4001, 8009, 10009` the hole at `t = p^(-1/5)` has 89, 225, 413, 503 characters and `lambda_min(A_t)` is 0.291, 0.360, 0.407, 0.408; a random hole of the same size behaves the same. So INJ holds numerically at these primes, and the question is a proof.

## Coordinator remark (unchecked; use or discard)

The CRT argument of Theorem 5 may extend beyond `n = 2 ell`. If `n = m ell` with `ell` prime and `gcd(m, ell) = 1`, write `g(a, b) = sum over characters psi of Z/m of psi(a) g_psi(b)`; each `g_psi` has Fourier support of size at most `e` on `Z/ell`, and if `g` vanishes on a full fibre `x mu_m` (a coset of the subgroup of order `m`) contained in `D_-`, then every `g_psi` vanishes at that point of `Z/ell`. By Weil, about `2^(-m) n/m` fibres lie in `D_-` when `m` is small, so Tao would give INJ whenever `e` is below that count, roughly when `n` has a prime factor at least `n/(c log p)`. Check this, find the exact class it covers, and decide whether smooth `n` needs a different idea (for example an induction over the prime factors of `n`, a valuation or norm argument in the cyclotomic field of order `n` that uses the specific hole `E_t` rather than its size, or the additive side, where the eigenspaces of `T` are spanned by additive characters of `F_p`, a group of prime order).

## Your task

1. **Literature first.** Uncertainty principles and Chebotarev-type nonvanishing for Fourier minors of cyclic groups of composite order (Meshulam, Loukaki, Delvaux-Van Barel, Garcia-Karaali-Katz, Murty-Whang and others you find): state exactly what they give for a `e x d` minor with `e` about `p^(4/5)` and `d` about `p/4` at a specified row set. If INJ or a statement implying it is known, say so with the reference; that settles the round.
2. **Attack INJ to the end.** Wanted, in order: (A) a proof for all large primes, with whatever rate the proof gives (any rate is a bonus; the determinant barrier of R348 Theorem 2 must be respected); (B) a proof on an explicit class of primes larger than `n = 2 ell`, with the exact class, how much of the primes it covers (for example the density of such `p` among primes, with a citation), and the exact obstruction for the remaining primes; (C) a refutation: a prime or a family where a nonzero `g` exists. A counterexample must be verified exactly, by a rank computation over a finite field or a cyclotomic field, or by a certified floating-point bound on the smallest singular value; plain floating-point rank is not enough.
3. **Numerics.** Compute `lambda_min(A_t)` at `t = p^(-1/5)` for all primes `p = 1 mod 4` up to at least 20000 if feasible, and report the minimum and its trend, with smooth `n` separated from `n` with a large prime factor. Put the scripts in `research/paley-349-worker-*.py`, use the repository's `.venv` if it exists, and record the exact commands and running times.
4. **Controls.** For every step say what it gives (i) at prime squares `q = r^2`, where a step toward INJ must fail; (ii) with `D_-` replaced by the quartic block `X_4`, a square dilate or a translate (R347 Section 5.1: for every fixed `t` there are pairs `j`, `j + zeta` inside `E_t`); (iii) for an arbitrary hole of the same cardinality. An argument valid for every hole of this size on the genuine mask is legitimate, as Theorem 5 is; say whether each step uses the specific hole `E_t` or only its size, and why the argument fails at squares.
5. **Do not** choose a new target, restate U(c), EH, (35) or PG-A, or propose a campaign. If INJ cannot be decided, say so plainly with the per-method reasons and the exact class of primes covered.

## Rules

- Label every statement: [P] proved here in full, [C] cited (repository file and place, or a published theorem with exact reference and hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Do not trust this brief's summary over the repository files; if they disagree, follow the files and say so.
- Write in English only: no Chinese characters and no fullwidth punctuation in any file you write.
- Write only these files: `research/codex-jacobi-injectivity-349.md` and `research/paley-349-worker-*.py` (plus scratch output outside the repository). Do not edit, stage or commit anything else, and do not run git commands that change the repository. Other work in the working tree is not yours.

## Output format of research/codex-jacobi-injectivity-349.md

1. Verdict in at most ten lines: INJ proved (for all large primes or on which class), refuted (where), or open, with the rate if any.
2. Literature and what it gives.
3. Statements and full proofs.
4. Numerics (commands, ranges, results).
5. Controls (i) to (iii) for every step.
6. Cited inputs with status, and the exact place of every gap.
7. If not proved for all large primes: the exact failing step and the one input that would close it.
8. A final section `## Verdict`.

Mission export with the question, scope and outcome branches: `coordination/missions/round-349/codex-jacobi-injectivity-349.md`.
