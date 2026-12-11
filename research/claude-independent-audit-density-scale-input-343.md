# R343 line N: independent audit of the density-scale rank input

Auditor: this is an agent audit by a Claude Opus subagent acting as the independent auditor of round 343, line N. It is not a human acceptance or a mathematical certification. Report under audit: `research/gpt-density-scale-input-343.md`, SHA-256 `1530f7e5307136b377945a32693f2f5a4ecb34220a53b1421343c5c65cba3434` (the hash recorded in `coordination/round-343-inflight.json`; its body from line 5 on is byte-identical to `coordination/drafts/round-343-gpt-density-scale-input-raw-output.md`, SHA-256 `b7ddcb23...e22e1f4a`). Brief: `coordination/missions/round-343/audit-n-343.brief.md`. The auditor did not read `research/claude-scale-barrier-343.md` or any `research/paley-343-scale-*` file.

Sources read: AGENTS.md; the audit brief; the worker brief `coordination/missions/round-343/gpt-density-scale-input-343.brief.md`; the report; `research/claude-a2-spectral-edge-325.md` Sections 0 to 6; `research/claude-route-status-audit-332.md` Section 3 (filters 1 to 13) and row A4; `research/square-order-control.md`, last section; `research/claude-weighted-wronskian-342.md` (Theorem B statement and scope lines); `docs/ROUND_REVIEW.md` (effect vocabulary). Primary source for the cited input: A. E. Brouwer and C. A. van Eijl, "On the p-rank of the adjacency matrices of strongly regular graphs", author preprint (troff source, April 1992), fetched 2026-12-11 from `https://aeb.win.tue.nl/preprints/p_ranks.gz` (SHA-256 of the gzip `5fb6896e...94052ae463`) into a scratch directory outside the repository. The emis.muni.cz copy cited by the worker refused connection; the journal page numbers 336-337 were therefore not checked, only the mathematical content.

Labels: [V] verified by the auditor's own derivation; [N] finite evidence from the auditor's scripts; [J] auditor's judgment.

## 1. The cited input (check 1)

[V] In the preprint the Paley material is the unnumbered paragraph "Paley graphs" inside the section "The half case" (fourth numbered section, so "Section 4.1" in the journal numbering is plausible). It contains:

- **Lemma** (Vandermonde factorization). If p(x,y) = sum_{i<d, j<e} c_ij x^i y^j over a field F, and A, B are subsets of F with |A| >= d, |B| >= e, then rank (p(a,b))_{a in A, b in B} = rank (c_ij).
- **Proposition.** For every odd prime power q = ell^e (ell prime), the {0, +1, -1} matrix Q with Q_xy = chi(y - x) on F_q has ell-rank ((ell+1)/2)^e. Proof: expand (y-x)^{(q-1)/2} binomially; the rank is the number of binomial coefficients C((q-1)/2, i) not divisible by ell, counted by Lucas' theorem.
- The remark: "each submatrix of Q of order at least (q+1)/2 has the same rank as Q".

What is prime-specific: at e = 1 all C((p-1)/2, i) are units, the rank is (p+1)/2, and every submatrix with at least (p+1)/2 rows and at least (p+1)/2 columns has full rank (p+1)/2 mod p. At q = r^2 the exponent n = (r^2-1)/2 exceeds the characteristic, many binomials vanish mod r (Lucas), and the rank drops to ((r+1)/2)^2, far below (q+1)/2. The worker's statement of the Proposition is correct; restricting it to q = 1 mod 4 is harmless (the Proposition holds for every odd q). The worker correctly says that the rectangular statement with an added constant column (Lemma 1) is its own, not the Proposition. [N] Script A rows: rank mod ell equals ((ell+1)/2)^e at the primes 5 to 113 (eleven primes) and at q = 9, 25, 49, 121, 169 (ranks 4, 9, 16, 36, 49 against (q+1)/2 = 5, 13, 25, 61, 85).

Kunisky (arXiv:2303.16475, Conjecture 1.9, Theorem 1.18) and Tao (Math. Res. Lett. 12 (2005), Theorem 1.1) are cited for orientation only and are used in no proof; the Tao statement is correct as given; the Kunisky theorem number was not re-checked at source. The quadratic reciprocity link is irrelevant to the argument and harmless.

## 2. Proofs line by line (check 2)

### 2.1 Lemma 1 [V, correct]

Dependence a 1 + sum_y u_y S_{x,y} = 0 on X (mod p). Euler gives S_{x,y} = (x-y)^n mod p including x = y. So P(t) = a + sum_{y in Y} u_y (t-y)^n has degree at most n and at least n+1 zeros, hence P = 0 in F_p[t]. For 0 <= j <= s-1 <= n-1 the coefficient of t^{n-j} is (-1)^j C(n,j) sum_y u_y y^j and does not involve a (it is not the constant term because j < n). C(n,j) is a unit since n < p; the s x s Vandermonde on the distinct points Y is invertible; so u = 0, then a = 0. Full column rank mod p gives a nonzero (s+1)-minor mod p, hence a nonzero integer minor, hence full column rank over C. Every step is right; the only prime-specific step is "C(n,j) is a unit", which is exactly the Brouwer and van Eijl mechanism. [N] Script B: exhaustively at p = 13 all 1716 x 1716 pairs (Y of size 6, X of size 7): no singular minor mod 13; random pairs with s = n at p = 101, 401, 1009: full rank n+1 mod p every time.

### 2.2 Corollary 2 and (1) to (3) [V, correct]

- Cell sizes: for p = 1 mod 4 the four sign classes of (chi(x), chi(x-1)), x not in {0,1}, have sizes (p-5)/4 for (+,+) = D and (p-1)/4 for each of the others (note chi(1-x) = chi(x-1)). So |R| = 3(p-1)/4 = p - d - 2 and |R| - n = (p-1)/4. Correct.
- Three cell constants = a + u chi(x) + v chi(x-1): values a+u-v, a-u+v, a-u-v; differences 2u, 2v from the (-,-) value; every triple is attained. Correct.
- Agreement on n+1 exterior rows is a dependence of [1 | S_{X,Y}] with Y = supp f union {0,1}, |Y| <= d + 2 = (p+3)/4 <= n for p >= 5, with the nonzero coefficients f(y) on supp f (disjoint from {0,1}). Lemma 1 over C forbids it. (1) holds.
- Integer form: x in R is not in D, so every chi(x-y), y in supp f, is +-1 and S f(x) has the parity of m. An open disk of radius 1 contains at most one integer of a fixed parity; moving each cell constant to that integer turns every row at distance < 1 into an exact agreement; at most n such rows. Correct.
- (2) follows by summing. (3): ||Tf||^2 = ||f||^2 - |sum f|^2/p by (0.1), so ||Tf - f||^2 = 2m - 2<f,Tf> - |sum f|^2/p; f vanishes on R, so ||Tf - f||^2 >= p^{-1} sum_R |S f|^2. Correct and field-general, as stated.

[N] Script C, exhaustive over all nonzero f in {0,+1,-1}^D at p = 13, 17, 29, 37, 41, 53, 61 (up to 4,782,968 vectors at p = 61): minimum number of exterior rows at distance >= 1 from the best three-cell fit = 3, 4, 8, 9, 12, 14, 18 against (p-1)/4 = 3, 4, 7, 9, 10, 13, 15. The bound holds and is attained at p = 13, 17, 37.

Square failure of (1) [V, correct]: for x in F_r minus {0,1}, x and 1-x are nonzero elements of F_r, hence squares in F_{r^2}, so the support lies in D; S 1_H = -1 off H by R325 (1.1); hence S f(x) = -1 - chi(x) - chi(x-1) on R, constant on each cell. [N] Script D at q = 25, 49, 121, 169, 289, 361: exact equality on every exterior row, zero three-cell disagreements against the prime bound (q-1)/4.

Small addition [V]: for b = 0 and odd m, parity alone gives |S f(x)| >= 1 on every exterior row, i.e. sum_R |Sf|^2 >= 3(p-1)/4, three times the b = 0 case of (2), with no prime input and on every field. The prime-specific content of Corollary 2 is in even m and in the three fitted constants. The worker says as much ("counting nonzero integer row sums without allowing the fits can detect parity rather than primality").

### 2.3 Theorem 3 [V, correct as stated; asymptotic only]

- Primes p = 1 mod 8 prod_{odd ell <= L} ell exist (cyclotomic case of Dirichlet). Then 2 and -1 are squares, and (ell/p) = (p/ell) = 1 by reciprocity (p = 1 mod 4) and p = 1 mod ell; so chi(k) = 1 for 0 < |k| <= L, and by R325 (5.1) T has multiplier +1 there and 0 at k = 0. Correct. Equivalently: these are primes whose least quadratic non-residue exceeds L.
- w = 2 floor(p/32); averaging gives a cyclic interval with m = |I cap D| >= wd/p, and wd/p >= d/25 once w >= p/25 (p >= about 60). Correct.
- Half-interval: g(s) = 2|J_s cap D| - m changes by at most 2 per step and g(s + w/2) = -g(s), so some s has |g(s)| <= 1. Correct. Then sum h = 0, |sum f| <= 1, |B| <= w <= p/16, ||f||^2 = m, max entry of f/||f|| = m^{-1/2} <= 5 d^{-1/2}. Correct.
- Fourier: |hat 1_A(k)| <= 1/(sqrt p |sin(pi k/p)|) <= sqrt p/(2|k|) for |k| <= (p-1)/2 (Jordan). J is one or two cyclic intervals of F_p (I may itself wrap modulo p; that is still one cyclic interval). So |hat h(k)| <= 5 sqrt p/(2|k|). Then ||(T-I)h||^2 <= 4 sum_{|k|>L} |hat h(k)|^2 <= 25 p sum_{|k|>L} k^{-2} <= 50p/L. On R minus B, h = 0, so S h = sqrt p (T-I)h there and the left side of (4) is at most 50p/(Lm), with liminf m/p >= 1/64. Every constant checks. Correct.
- Extra-column form of Corollary 2 in the examples: |D| + |B| + 2 <= 5p/16 + 3/4 <= n for large p, coefficients merge harmlessly if B contains 0 or 1, parity of S h on R minus B is that of w. Correct.

Scope corrections to Theorem 3 [J]:

- (T3-a) The sequence is very sparse: it consists of primes whose least quadratic non-residue exceeds L, and a positive left side epsilon needs L of order 3200/epsilon. [N] Script T3 shows that at every accessible prime the construction does not come close: the left side of (4) is between 0.48 and 1.80 at the 21 progression primes from 401 to 8,168,161 (L <= 17), while the proof's bound 50p/(Lm) is 185 to 935 there; at three control primes p = 5 mod 8 (1013, 2029, 120157) it is 1.71, 1.96, 2.79. The Fourier tail profile at p = 8,168,161 gives the bound the proof would give if chi were 1 up to L': 0.97 at L' = 128, 0.13 at L' = 1024, 0.032 at L' = 4096; primes with least non-residue above 4096 lie far beyond computation. This does not affect the theorem (it refutes a uniform statement along some primes), but "fails at arbitrarily large primes" should be read as "along a sparse, computationally invisible sequence".
- (T3-b) The mechanism is already on record. It is the congruence device of `research/square-order-control.md`, last section, which refutes a uniform gap for all small sets (route table row A4, filter 3), and the interval remark after R325 Proposition D1 (Chebotarev minors on intervals have exponentially small singular values). Theorem 3 transfers it to T with the actual D plus p/16 free columns. The worker acknowledges the device. So Theorem 3 is a correct, scoped instance of a recorded phenomenon, not a new kind of barrier.
- (T3-c) Why the extra columns are essential [V]: for f supported on D and fixed L, the low-frequency mass satisfies sum_{|k| <= L} |hat f(k)|^2 <= (1/4 + O(L/sqrt p)) ||f||^2, because the (2L+1) x (2L+1) Toeplitz matrix p^{-1} sum_{x in D} e((k-k')x/p) has diagonal d/p and off-diagonal entries O(p^{-1/2}) (Weil bound for sums of (1 + chi(x))(1 + chi(x-1)) e(jx/p)). So the congruence device cannot by itself produce a near-fixed vector supported on the actual D; in Theorem 3 three quarters of the interval sit in B. This is consistent with the worker's caution that discarding g is unjustified. It also shows that this device cannot refute U(c).

The density-scale square check of Section 4.2 [V, correct]: translates of (1.1) give T 1_{coset} = 1_{coset} - 1/r, so a balanced signed union of cosets is an exact +1 eigenvector; the averaging step keeps unions of cosets. Correct.

## 3. Scope and payment (check 3)

[V] Payment: the target with b = 0 gives sum_R |Sf|^2 >= (p/32)(m/64) = pm/2048, and (3) gives <f, Tf> <= (1 - 1/4096) m. The arithmetic is right.

[V] The exterior energy identity. From T^2 = I - J/p, for every f on D,

    sum_{x in R} |(Tf)(x)|^2 = ||f||^2 - ||M f||^2 - 3 |sum f|^2 / p,          (E)

since (Tf)(0) = (Tf)(1) = (sum f)/sqrt p. [N] Script diag checks (E) to relative error 3e-16. Consequences the report does not state:

- (S-1) The b = 0 second-moment consequence of the target is ||Mf||^2 + 3|sum f|^2/p <= (1 - 1/2048) ||f||^2 on the flat class, a **two-sided** statement: it also bounds <f, M f> from below. The report presents only the upper Rayleigh payment. Neither U(c) nor anything on record gives the lower edge quantitatively (Theorem D gives lambda_min(M) > -1 with no rate). [N] lambda_min(M) = -0.861, -0.862, -0.869 at p = 1009, 4001, 9001, about as far from -1 as lambda_max (0.819, 0.875, 0.873) is from 1.
- (S-2) Over all unit f (not only flat ones), the fitted second-moment form of the target is exactly lambda_min(A^T Pi A) >= epsilon, where A is T restricted to R x D and Pi removes the three cell means; by (E) this is the two-sided form of U(c) for a finite-rank correction of M. That is a quantitative-rank (least singular value) restatement of the same kind as R325 Proposition D1, hence inside filter 13. [N] The least unit exterior energy is 0.1585, 0.1529, 0.1503 unfitted and 0.1584, 0.1526, 0.1501 fitted at p = 1009, 4001, 9001; its minimizer is the near-constant direction (overlap 0.92 to 0.95 with 1_D/sqrt d).
- (S-3) What the target adds beyond (S-2) is only the restriction to flat signed vectors with m >= |D|/25 and the passage from energy to a row count.

Is the target a restatement? [J] Not literally: it is a sub-class statement (flat signs, density support) with a row-count conclusion, and it is not on record. Its remainder, U(c) on all other unit vectors, is U(c) itself; the report says so honestly (item 5). The chain to U(c) therefore has the full difficulty in the remainder.

What Corollary 2 alone gives for <f, M f> [V]: for flat f, (2) and (3) give <f, Mf> <= (1 - (p-1)/(8pm)) m, a gap of order 1/m, i.e. about 1/(2p) when m is near |D|; for non-flat complex f, (1) counts disagreements and gives no magnitude, so nothing. Comparison: ||M|| <= 1 gives no gap; Theorem A gives 1 - (3/2) s^2/(pm) per unit norm, useless when s = 0; Theorem B moves the question to the centred matrix; Theorem C is conditional; Theorem D gives strictness with no rate; R342 B2 (supports <= 1.03 sqrt p, gap 1/200) and Corollary F (flat vectors on K sqrt p points, bound (1 - 1/(4K^2) + 7K/sqrt p)^{1/2}, vacuous at K of order sqrt p) do not reach density scale. Corollary 2 is thus the only density-scale statement with an explicit rate on the flat class, but the rate O(1/p) is a lattice-unit effect, far from U(c)'s constant.

Is the rank input new, or equivalent to Theorem D? [J] New against the record: no repository file before R343 cites Brouwer and van Eijl or uses the p-rank of the Paley matrix. It is not derived from Theorem D: a vanishing G = S u - a on n+1 points does not contradict the Chebotarev and Tao bound for G or for u (supp G <= (p-1)/2 and supp hat G can be large), and the proof is polynomial (degree n < p), not Fourier. In strength both are exact-vanishing statements with no rate; their quantitative forms are restatements (Proposition D1 for Theorem D; (S-2) for Lemma 1). So the input is new in kind and equal in reach: qualitative.

## 4. Stop rule and open lemma (check 4)

[V] Stop rule: the unfitted normalized exterior second moment in (4) tends to zero along primes. Against known bounds: with X = D union B union {0,1}, |X| <= 5p/16 + 2 < (p+1)/2, Theorem D gives strict positivity of the exterior energy for each prime but no rate; ||M|| <= 1, Theorems A to C, R341, R342 B2 and Corollary F give nothing at this support size (A is empty at sum h = 0). So those tools can neither meet nor exclude the rule, as the report says. The rule is met by Theorem 3. [J] Caveat: the rule was foreseeably met by the recorded congruence device (row A4, filter 3), so the stop decision carries little new information; it is still correct.

Open lemma of Section 6 [J]:

- **Relation to U(c).** It implies, by (3), U(c) restricted to flat signed vectors with m >= |D|/25 (gap 1/4096), and, by (E), the mirror lower-edge bound on the same class. It is not implied by U(c): it also needs the lower edge, control of the three fitted cell means and of the near-constant direction, and anti-concentration of the row sums. It is therefore independent of U(c) in the logical sense, implies a sub-class of it, and its all-vector second-moment form is a filter-13 restatement (S-2).
- **It is not prime-specific (square control).** [N] Script square, q = 31^2, 59^2, 61^2, 103^2: lambda_max(M) = 0.982 to 0.995 (the subfield outlier), but the least fitted exterior energy orthogonal to the top eigenvector is 0.150 to 0.159, the same as at primes, and the three-cell count for density-scale flat vectors is far above q/32 (local search minima 547, 2032, 2180, 6277 against 30, 109, 116, 332; all-ones 564 to 6408). The subfield vector has count 0, but m = r - 2 drops below |D|/25 once r >= 101 (at r = 103, m = 101 < 106.04), so asymptotically it leaves the class. A heuristic reason: the square outlier lives on about r points, so a flat vector on more than |D|/25 points has overlap at most O(r^{-1/2}) with it. So the open lemma appears true on squares as well; it cannot be the step that carries the prime-specific content (filter 1), and a proof of it would not need primality. The rank input fails at squares only on sparse configurations that the density restriction already removes. The report's statement that the target "is unproved at squares" is accurate but understates this: the finite evidence says the target holds at squares.
- **Decidable in one round?** Refutation is implausible: [N] at p = 4001 the report's diagnostic (m = 999, threshold sqrt(999)/8, target 126 rows) gives 2661 to 2678 for random signs, 2560 and 2562 for the signs of the extreme eigenvectors, 2424 for all ones, and 2424 as the minimum of a randomized local search over f in {0,+1,-1}^D with m >= |D|/25, about 19 times the target. Similar margins at p = 1009 (minimum 568 against 32) and 9001 (5580 against 282). A proof would need a quantitative two-sided bound for flat vectors at density scale, for which no input is on record. So the lemma is not decidable in one round, and settling it would not advance U(c) beyond the flat class.

## 5. Squares and filters (check 5)

Square controls: Lemma 1 and (1) fail at q = r^2 (verified, Section 2.2); the extra-column version fails at squares at density scale (verified); Theorem 3 is at primes. The open lemma appears to hold at squares (Section 4), which is the substantive square-control finding of this audit.

Filters of `research/claude-route-status-audit-332.md`, Section 3:

1. Square control: Lemma 1 and Corollary 2 pass (fail at squares). The target and open lemma do not pass as prime-specific steps (Section 4); they are harmless as lemmas but cannot carry U(c).
2. Fixed complexity: the three cell constants are a fixed-complexity fit, but they appear in the test, not as a certificate; not violated.
3. No unrestricted small-set gap: Theorem 3 is an instance of exactly this phenomenon for the extra-column form; the open lemma uses the actual D. Consistent.
4. Trace methods: not used.
5. Stepanov with exceptions: not used (Lemma 1 is an exact polynomial identity without exceptional points).
6. Exact-shape arguments for theta: not used.
7 to 9, 11, 12: not applicable.
10. Per-sum Jacobi statements: not used.
13. Restatements: the all-vector quantitative form of the rank input is a restatement (S-2); the flat-class target is a sub-class statement, not on record, whose remainder is U(c).

## 6. Numerics (check 6)

All runs finished before this report was completed. Scripts in the repository, outputs in a scratch directory outside it (`/private/tmp/claude-501/s/343176689088/scratchpad/run/`), run with the repository `.venv` (numpy 2.3.5) and `python -B`.

| Script | SHA-256 | Stdout SHA-256 |
|---|---|---|
| research/paley-343-audit-density-rank-check.py | cfb2fd0c1e72b39da56b32a1fba771b67e99d4cacc661bb05437a7ee8b26fbcd | 03caa1c1d7a1cca17a0cb664c6af25b1f42412ab02223886cff1dc84f6490b14 |
| research/paley-343-audit-density-thm3-check.py | 2c48f9888c3981fbf05ad9976a53a093cbefbb136d92bc2bccd56ff35cbf714e | 06fdd0ccf86951d805b80d65e3fe86f086de592ec9ac9be3eb64aa522b585378 |
| research/paley-343-audit-density-diagnostic.py | a2442ae2b32541cbf939fa13aa817de322a6947cc62c3ffd42bc21f3f904a5d4 | 1ba71dc8201241225e3d6d974bbe80648e9353351e845a25b1820a0e10fbbac3 |
| research/paley-343-audit-density-square-check.py | bcf1de40d0a32cc0f6b498869b0e1535cdd7f8d1de834db6749f243fad573ab5 | bdca4c06380ca1458442d64215179b02bc1d9b8cb099fef366d273fada08f56f |

The square script imports `count_far` and `local_search` from the diagnostic script. Exact integer arithmetic: ranks mod ell, Lemma 1 minors at p = 13 (determinants of 7 x 7 sign matrices, at most 907 in absolute value, rounded from binary64), Corollary 2 enumerations, all row sums (FFT convolution rounded, maximum rounding error 5e-12, cross-checked by direct products for p <= 3000). Eigenvalues are binary64 diagnostics. Local search is a heuristic and gives upper bounds on the minimum count only.

Key readings:

- Rank: ((ell+1)/2)^e confirmed at 11 primes and 5 squares; Lemma 1 exhaustive at p = 13 (2,944,656 pairs), random at 101, 401, 1009.
- Corollary 2: exhaustive at 7 primes up to 61, always >= (p-1)/4, equality at 13, 17, 37.
- Square failure: zero disagreements at 6 squares up to 361.
- Theorem 3 construction: at 21 progression primes from 401 to 8,168,161 (L = 2 to 17), chi(k) = 1 for k <= L, m >= d/25, sum h = 0, |sum f| <= 1, |B| <= p/16 all hold; the left side of (4) is 0.48 to 1.80 and always below 50p/(Lm); the extra-column count always exceeds |R| - |B| - n (by a factor of 2.5 to 3.5). The uncompleted f has exterior energy about 0.75 and three-cell count far above p/32 in every case. Fourier bound max |hat h(k)| |k|/sqrt p = 1.22 to 1.30 against 2.5.
- Diagnostic at p = 4001: Section 4 numbers; lambda_max(M) = 0.8753, lambda_min(M) = -0.8620.

## 7. Verdicts per claim

1. **Input and target: correct, with corrections.** The cited Proposition is stated correctly; prime-specificity (binomials are units) and the square drop to ((r+1)/2)^2 are verified. The payment 1/4096 is correct. Corrections: (S-1) the target's b = 0 consequence is two-sided, and the lower edge is not on record; (S-2) its all-vector second-moment form is a filter-13 restatement; the target appears true at squares (Section 4), so it is not a prime-specific step.
2. **Lemma 1 and Corollary 2 with (1) to (3): proved, correct.** Small addition: for b = 0 and odd m parity alone beats (2) on every field.
3. **Theorem 3: proved, correct.** Scope: along a sparse sequence (least non-residue > L, L of order 3200/epsilon), invisible at computable primes; mechanism already on record (row A4, filter 3); extra columns essential (T3-c).
4. **Stop rule met: correct**, though foreseeably met by a recorded device. **Open lemma: correctly stated; not decidable in one round; implies flat-class U(c) and its lower-edge mirror; not implied by U(c); numerically true at squares, hence not the prime-specific step.**

Minor: the report's "record scope correction" on R342 line A2 Theorem B (constants above 0.001 at its main point) is already the scope written in `research/claude-weighted-wronskian-342.md` (Theorem B consequences and summary); it corrects only a brief-level paraphrase, not the record.

## 8. Effect on the record

In the vocabulary of `docs/ROUND_REVIEW.md` [J]:

- U(c): **unchanged.** Nothing proves U(c) or a uniform gap on any density-scale class.
- New proved facts: Lemma 1 and Corollary 2 (a new qualitative prime-specific density-scale input with an O(1/m) rate on the flat class), and Theorem 3. Effect for the extra-column upgrade of the rank method: **new_obstruction**, scoped, close to filter 3. The open lemma is a **reformulation**-type sub-class target whose remainder is U(c), with finite evidence only.
- No removed or weakened obligation. This round's line N should be counted as making no progress toward U(c) under the stall rule.

## 9. Route judgment

[J] Three lines now agree on one picture. R342 B2 and A2 control supports of at most about sqrt p points (with a proved barrier for the degree-profile class at sqrt p). R343 line N shows that the only prime-specific density-scale inputs available (Chebotarev and Tao, Brouwer and van Eijl) are exact-vanishing statements with no rate, and that their quantitative forms (Proposition D1; the least singular value of T restricted to R x D, i.e. (S-2)) are restatements of U(c). The flat-class target of line N appears to hold on squares, so it cannot carry the prime-specific content, and the congruence device behind Theorem 3 cannot reach the actual D (T3-c).

My single recommendation: **stop line N**. Do not assign its open lemma or any density-scale rank or Chebotarev upgrade; each is a restatement or a sub-class statement that holds on squares. Whether the campaign continues should depend only on the scale question that line S of R343 is answering: does any argument carry a gap from supports of K sqrt p points, with a constant independent of K, to the spread near-top eigenvectors on D? If line S shows that square-root-scale inputs cannot reach U(c), I see no non-restatement question toward U(c) left on record, and I would recommend stopping the U(c) campaign and reporting to the user. In that case the next decision is the user's: change the target, or stop. I did not read line S, so this recommendation is conditional on its outcome.

## Judgment

The report is mathematically sound. Lemma 1, Corollary 2 with (1) to (3), and Theorem 3 are correct as stated, the citation is accurate, and the stop rule is met. Corrections, none of which invalidates a proof: the target is two-sided and its all-vector form is a filter-13 restatement; Theorem 3 holds only along a sparse and computationally invisible sequence of primes and reuses the recorded congruence device; the open lemma is numerically true on squares, so it is not a prime-specific step, and its proof would not advance U(c) beyond the flat class. U(c) is unchanged, and line N should stop. Agent audit only; not a human acceptance or mathematical certification.
