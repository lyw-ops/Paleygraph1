# R342 line A2: independent audit of the switched Wronskian inequality and the degree-profile barrier

Auditor: Claude Opus subagent, independent auditor of round 342, line A2, 2026-12-11. This is an agent audit. It is not a human acceptance and not a mathematical certification. I took no part in the round. This report replaces a seven-line stub left by an earlier auditor session that recorded no work; everything below was derived and computed in this session.

Brief: coordination/missions/round-342/audit-a2-342.brief.md (SHA-256 714b5ca97f9ee07483b789b06fcfd312960959d7ee5037b6b2aed269e830ecd3, checked).

Under audit: research/claude-weighted-wronskian-342.md, SHA-256 38b699b2a34d37f934f021f7427c846a73793d81a4b3fcef45fe702b42c60572, with scripts research/paley-342-wronskian-*.py (hashes in Section 6, equal to the report's table). Sources read: R341 line A (research/claude-weighted-stepanov-341.md, Sections 4.1 to 4.7 and 8) and its audit (research/claude-independent-audit-weighted-stepanov-341.md, correction C3); line B2 (research/gpt-weighted-redei-342.md) and its audit (research/claude-independent-audit-weighted-redei-342.md); the filters of research/claude-route-status-audit-332.md, Section 3; docs/ROUND_REVIEW.md. Section 0 of research/claude-a2-spectral-edge-325.md defines U(c), D and M; I used it only through the worker's notation T, M = T_D.

Labels: [P] checked by my own derivation; [N] finite or numerical; [C] cited.

## 0. Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Target F_2(K), first step K = 2 | **Confirmed as stated.** Well defined; strictly larger than indicators; its nonnegative part is R341 Lemma 2L; not a restatement of U(c). |
| 2a | Lemma E | **Confirmed.** Correct in characteristic p; N <= p - 1 is necessary (Section 1.1). |
| 2b | Theorem W^s | **Confirmed.** Every hypothesis of Theorem W survives switching; the prime step is replaced by Lemma 1^s plus Lemma E; the cost is rho + kappa = n - 2 (Section 1.2). |
| 2c | Corollary F (and R^s) | **Confirmed**, every constant checked (Section 1.3). |
| 2d | Proposition J | **Confirmed** (Section 1.4). |
| 3 | Theorem B (barrier) with Lemma N and the certificate | **Confirmed for the class as stated**, with remarks R1 to R4 (Section 2): the proof covers slightly more than claimed (R1); "sufficiently large p" is astronomically large in the proof (R2) but a finite simulation satisfies all tested inequalities already at p = 22817; the other two certified points need A and B exchanged, and the third also a switching (R3). The certificate is sound and covers the domain. The barrier is about the whole local degree-profile class, not only about the relaxation, but it is local (Section 2.5). |
| 4 | Stop rule met; open Lemma H | **Confirmed**, with corrections C1 (the comparison threshold 0.707 for the separate bounds is the threshold of one example; numerically the separate bounds already reach about 1 at alpha about 0.64) and C2 (Lemma H mixes an unsigned hypothesis with an arbitrary sign function). Lemma H is neither U(c) nor B2's lemma (6) (Section 4). |

No error was found in any proof. The corrections concern a numerical comparison and the statement of the open lemma; they change no claimed theorem.

## 1. Proofs line by line (brief check 1)

### 1.1 Lemma E [P]

Statement: g_0, ..., g_rho in F_p[t] linearly independent, degrees at most N <= p - 1; then W = det(g_i^{(j)}) != 0 and deg W <= (rho+1)(N - rho).

- Echelon step. The span U has dimension rho + 1; the set of degrees of nonzero elements of U has exactly rho + 1 values (the filtration by degree drops by at most one at each step, the analogue at infinity of R341 Lemma 4). Choosing one element of each degree gives h = C g with C invertible and distinct degrees e_0 < ... < e_rho <= N. W(h) = det(C) W(g) (multilinearity in rows), so W(g) != 0 iff W(h) != 0. Correct.
- Top coefficient. Entry h_s^{(j)} has degree at most e_s - j with coefficient of t^{e_s - j} equal to lc(h_s)(e_s)_j (this is also correct when j > e_s, both sides being 0). Every permutation term has degree at most sum e_s - rho(rho+1)/2, and the coefficient there is prod lc(h_s) det((e_s)_j). Since (e)_j is monic of degree j in e, column operations give det((e_s)_j) = det(e_s^j) = prod_{s<s'}(e_{s'} - e_s) over Z. Each factor lies in [1, N] and N <= p - 1, so the product is a unit mod p. Correct.
- Degree. e_s <= N - rho + s gives sum e_s - rho(rho+1)/2 <= (rho+1)(N - rho). Correct.
- Necessity of N <= p - 1: {t, t^{p+1}} is independent and has Wronskian t (p+1) t^p - t^{p+1} = p t^{p+1} = 0. Checked exactly at p = 31 [N]. So the bound is exactly the prime-specific input.

### 1.2 Theorem W^s [P]

Hypotheses rho + kappa = n - 2, rho <= d - 1, d + kappa <= p - 1; N = d + kappa.

- Lemma 1^s. The coefficient of t^{N-i} in sum_y b_y (t - y)^N is (-1)^i binom(N, i) sum_y b_y y^i. For i <= n - 1 one needs n - 1 <= N, that is rho + kappa + 1 <= d + kappa, that is rho <= d - 1: this is why the hypothesis is rho <= d - 1 and not rho <= d. binom(N, i) is a unit for N <= p - 1. The n x n Vandermonde matrix is invertible, so b -> sum_y b_y (t-y)^N is injective. The vectors b^{(j)} = diag(s_y / omega'(y)) (y^j)_y, j <= rho <= n - 2, are independent. So f_0, ..., f_rho are independent of degree at most N. Correct. This replaces R341 Lemma 1 (exact distinct degrees), which is lost under switching (R341 Remark 4.9 records exactly this obstacle); Lemma E then gives W != 0 and deg W <= (rho+1)(d + kappa - rho). This is the prime-specific step and it survives switching: **every hypothesis of Theorem W is preserved, at the cost of one unit in rho + kappa.**
- Lemma 2^s. For k < m_x = kappa + tau_x: k <= kappa, and k <= kappa - 1 if x is in Y. The term y = x vanishes (N - k >= d >= 1). For y != x, (x-y)^{N-k} = s_x s_y (x-y)^{kappa-k} + ((x-y)^d - s_x s_y)(x-y)^{kappa-k}. The first part sums to s_x sum_{y != x} y^j (x-y)^{kappa-k}/omega'(y) (using s_y^2 = 1); if x is in Y the missing term is 0^{kappa-k} = 0 since kappa - k >= 1; the summand is a polynomial in y of degree j + kappa - k <= rho + kappa = n - 2, so the sum is 0 by the Lagrange moments (L) of R341 Section 4.1 (re-derived: sum_y y^i/omega'(y) = 0 for i <= n - 2). This is exactly why rho + kappa must be n - 2 here: R341 used the extra degree n - 1 and cancelled it with a constant subtracted from f_rho; with nonconstant s the leftover s_x (-1)^kappa depends on x, as the worker says. The congruence modulo (t - x)^{m_x} with the polynomials (1 - s_x s_y (x-y)^{-d})(t-y)^N, y in N_s(x), follows since k! is a unit (k <= kappa <= p - 1 - d). Correct.
- Assembly. Lemma 4 (orders of a space of dimension rho + 1) and Lemma 3 (order of a Wronskian) of R341 are field-general; I re-derived both. The kernel of U -> F_p[t]/(t-x)^{m_x} has dimension at least r_x, so ord_x W >= r_x (m_x - rho - 1 + r_x) and >= 0; summing over distinct x in X and using W != 0 gives (W^s). Correct.
- The general-d form (bad meaning (x-y)^d != s_x s_y) is also correct as stated; the Paley case and the orientation nu = -1 (dilation by a nonresidue g, with sign function s o g^{-1}) are correct.

Numerical confirmation [N, exact]: Section 6.2 (polynomial level, 150 instances, and exhaustive inequality checks at p = 13 and 17, 43 million instances, 0 violations, slack 0 attained).

### 1.3 Corollaries R^s and F [P]

Corollary R^s. R = max(1, ceil(gamma n)), rho = R - 1, kappa = n - 1 - R, so rho + kappa = n - 2. kappa >= 0: R <= n - 1 for n >= 2 because gamma <= 1/2 (n = 2: R = 1; n >= 3: ceil(n/2) <= n - 1). kappa <= d (n <= d + 1), rho <= d - 1 (R <= n - 1 <= d), d + kappa <= 2d = p - 1. The small case n - 1 < 2R gives n < 2 gamma n + 3, so n^2(1 - 2 gamma) < 3n. In the main case c = n - 1 - 2R >= 0, g(r) = r(c + r) is convex increasing on r >= 0, r_b >= (R - delta_b)_+, and the mean of R - delta_b is R - eps n >= 0 (R >= gamma n >= eps n). Jensen gives n(R - eps n)(n - 1 - R - eps n) <= R(d + n - 2R) <= R(d + n). With a = 1 - eps n/R >= 1 - eps/gamma >= 0 and b >= n(1 - gamma - eps) - 2 (R <= gamma n + 1), and the identity (1 - eps/gamma)(1 - gamma - eps) = 1 - 2 gamma, the sign case analysis of R341 Corollary R gives n(1 - eps/gamma)(n(1 - gamma - eps) - 2) <= d + n, hence n^2(1 - 2 gamma) <= d + n + 2n(1 - eps/gamma) <= d + 3n. Correct.

Corollary F. With s = f on A = supp f: sqrt(p) <f, T f> = S_s and ||f||^2 = n. If S_s <= 0 the bound is trivial (its right side is positive). If n = 1, S_s = 0. Otherwise eps < 1/2.
- Case D_n = d + 3n > n^2: RQ <= (n-1)/sqrt p < sqrt(D_n/p) <= sqrt(1/2 + 3K/sqrt p), and 1/2 <= 1 - 1/(4K^2) for K >= 1/sqrt 2. Correct.
- Case D_n <= n^2: (S_s + n)^2 = n^4 (1 - 2 eps)^2 = n^4 (1 - 4 gamma^2) = n^4 u(2 - u), u = 1 - 2 gamma in [0, D_n/n^2], u(2-u) increasing on [0,1]; so S_s <= sqrt(D_n(2n^2 - D_n)) and RQ^2 <= 2D_n/p - D_n^2/(n^2 p). 2D_n/p = (p - 1 + 6n)/p <= 1 + 6K/sqrt p. D_n^2/(n^2 p) >= d^2/(K^2 p^2) = (1 - 1/p)^2/(4K^2) >= (1 - 2/p)/(4K^2). So RQ^2 <= 1 - 1/(4K^2) + 6K/sqrt p + 1/(2K^2 p), and 1/(2K^2 p) <= K/sqrt p iff 2K^3 sqrt p >= 1, true for K >= 1/sqrt 2 and p >= 17 (2K^3 >= 0.707, sqrt 17 > 4). Correct.

Remark 4.4 (chi(1/u - 1/v) = chi(u) chi(v) chi(u - v), using chi(-1) = 1): correct; checked exhaustively at p = 101 [N]. The worker's assessment that Corollary F is a modest extension of R341 Corollary S is fair.

### 1.4 Proposition J [P]

X = A u B, Y = Y_A u Y_B, rho = R - 1, kappa = n - 1 - R. Hypotheses: R <= (n-1)/2 gives kappa >= R >= 1, kappa <= n - 2 <= d - 1, so d + kappa <= p - 1, and rho <= d - 1. Dropping tau_x >= 0 and using kappa - rho - 1 = n - 1 - 2R >= 0, each term is at least G(R - delta_x) with G(r) = r_+(n - 1 - 2R + r_+); the right side is R(d + n - 2R). delta -> G(R - delta) is convex (G convex nondecreasing composed with a convex function). For x in A, E delta_x = (n_A/|A|) deg_A(x) + (n_B/|B|) deg_B(x) over uniform Y_A, Y_B (the term y = x is not bad by definition, and P(y in Y_A) = n_A/|A|). Jensen in Y, then in x over A and over B; the means of deg_A, deg_B over A are E_AA/|A| and E_AB/|A|, and over B are E_AB/|B| (the bad relation is symmetric since chi(-1) = 1 and s_x s_y is symmetric) and E_BB/|B|. Correct. Checked exactly on Paley data in Section 6.4 (independently of the worker's run).

## 2. The barrier (brief check 2)

### 2.1 The method class

The class is stated precisely enough to be checked: (i) the inequalities of Theorem W (Paley form) and W^s (all sign functions, both orientations) with X, Y inside S = A u B, closed under averaging, Jensen and nonnegative combination; (ii) ||T_S|| <= 1. Explicitly excluded: points X outside S, the identity T^2 = I - J/p beyond (ii), and polynomial information not a function of the switched bad-degree profiles. Every inequality of the class is a function of the pattern (Sigma_xy) on S and of d alone, so replacing chi(x - y) by an abstract symmetric sign pattern is legitimate.

### 2.2 Lemma N [P]

<u, R u> = sum_{x<y} 2 R_xy u_x u_y; each term has range of width 2|u_x u_y| * 4 = 8|u_x u_y|; sum of squared widths is 64 sum_{x<y} u_x^2 u_y^2 <= 32; Hoeffding gives 2 exp(-2t^2/32) = 2 exp(-t^2/16). A 1/4-net has at most 9^m points; for a top eigenvector v and u in the net with ||u - v|| <= 1/4, ||R|| = |<v, R v>| <= |<u, R u>| + 2||R||/4. With t = 16 sqrt m the bound is 2 * 9^m e^{-16 m} <= 2 e^{-13.8 m}. Correct. The application uses R_xy = Sigma_xy - mu with |R_xy| <= 2 and mean 0, entries independent above the diagonal. Correct.

### 2.3 The proof of Theorem B [P]

- (a) Sigma = Bk - Dg + R; ||Bk|| = |A| max(|lambda_max|, |lambda_min|) of the 2 x 2 matrix (|A| = |B|), ||Dg|| <= 1. Correct; needs eta s >= 1 + 32 sqrt(2s).
- (c) <f, Bk f>/||f||^2 equals |A| times the 2 x 2 Rayleigh quotient at (1, theta); correct. At the main point theta = 0.4605 [N], in [0, 1].
- (b) reduction. I re-derived: delta_x = sum_{y in Y, y != x} (1 - nu s'_x s'_y Sigma_xy)/2 = (n - nu s'_x M_{b(x)})/2 + eps_x + theta_x with |theta_x| <= 1 (the y = x correction) and eps_x = -(nu s'_x/2)(R (s' 1_Y))_x. Cauchy-Schwarz gives sum |eps_x| <= (1/2)||R|| sqrt(|X| n) <= 16 m^{3/2}. Both W (kappa = n - R0, right side R0(d - R0 + 1)) and W^s (kappa = n - 1 - R0, right side R0(d + n - 2R0)) have left side at most sum_x H((R0 - delta_x)_+), H(r) = r(n - 2R0 + 1 + r)_+, and right side at least R0(d - n). H is (n+1)-Lipschitz on [0, R0] (the report's 3n + 1 is generous). For an out-of-Y point the better sign gives the smallest delta*, and H is decreasing in delta, so the group "weight alpha - y_A at (1 - |M|)/2" is an upper bound. H((R0 - n zeta)_+) <= n^2 g(zeta) + R0 with g(z) = (t - z)_+(1 - t - z)_+: checked. The mirror t -> 1 - t: g is symmetric and y/t < y/(1-t) for t > 1/2, so Psi(t) <= Psi(1 - t); correct, including t = 1 (both sides give sum 0). Main range: the final inequality R0(mu0 s^2 - 2m - 1) >= 112 m^{5/2} + 7 m^2 holds for R0 >= R1 = 200 m^{5/2}/(mu0 s^2) once s is large, since 200 > 112. Small range: |M_Z| <= (1 - 2 e_min) n gives delta*_x >= e_min n; a contributing point needs |eps_x| >= e_min n/2, so at most 32 m^{3/2}/(e_min n) of them; both subcases give O(R0 s^{3/2}) against R0(s^2/2 - O(s)). Correct.
- R1 (the proof covers more than claimed). The H bound does not use which form or which sign function is involved, so the proof also covers Theorem W in its stronger form rho + kappa = n - 1 for every switching of Sigma. In particular Theorem W applied to Moebius images x -> 1/(x - a0) with a0 in S (Remark 4.4: the image pattern is Sigma switched by Sigma_{x a0}) is in the barred class. Only base points outside S escape it.
- R2 (size of "sufficiently large"). (a) needs 32 sqrt(2s) + 1 <= eta s with eta = 4.92e-4 (Section 6.3), i.e. s above about 8.6e9 (p above about 7e19); the main range is nonempty only when R1 <= 2s with R1 about 5.7e4 s^{1/2}, i.e. s above about 8e8. The theorem says "sufficiently large", so this is not an error. But the finite simulation of Section 6.3 shows the random pattern itself working much earlier: at p = 22817 (s = 151) one sample Sigma has ||Sigma|| = 0.99987 sqrt p, two-level quotient 0.992 at theta = 0.46, and satisfies every tested inequality of W and W^s (structured families and 400 random (Y, sign, nu), all R0), with largest ratio left/right 0.953. At p = 3733 it fails (norm 1.019 sqrt p, and W at X = Y = S is violated). Finite evidence only.
- R3 (other certified points). At the second point (eA = 0.414, eB = 0.091) the top eigenvector has v/u = 2.18 and at the third point (mu_AB = -0.31) v/u = -2.24. Both are covered after exchanging the names of A and B (ratio 0.459, respectively 0.446), and for the third also switching B. For F_2 this is allowed as stated. For Lemma 2L (nonnegative f) the third point needs the switched pattern; (S) is invariant under (mu_AB, lambda_B) -> (-mu_AB, 1 - lambda_B), and the proof of (b) is switching-invariant by R1, so the claim stands; the report should say this.
- R4 (minor). The binding constraint is X = Y = A u B with all signs equal, nu = +1, as the report says, with normalized slack 0.0335 [N]; my refinement puts it at t about 0.38, the report says about 0.44 (the maximum is flat in t). Immaterial.

### 2.4 The branch-and-bound certificate [P on the code, N on the run]

What it certifies, in exact rational arithmetic: (E) both eigenvalues of [[alpha mu_AA, c], [c, beta mu_BB]], c^2 = alpha beta mu_AB^2, lie in (-1, 1) and the top one is at least the target (sign tests of the characteristic polynomial: correct); (S) Psi <= -mu0 for all (y_A, y_B, lambda_A, lambda_B, t, nu) in [0, alpha] x [0, beta] x [0,1]^2 x (0, 1/2] x {+1, -1}.

Line-by-line review of the code:
- The substitution phi = y_A/y makes every zeta a function of (phi, lambda_A, lambda_B) and Psi = (1/t)[y^2(phi c_A + (1-phi) c_B) + y(alpha g_A^o + beta g_B^o)] - 1/2 with c_X = lambda g^+ + (1 - lambda) g^- - g^o <= 0 (g nonincreasing in zeta and zeta^o = min(zeta^+, zeta^-)). I re-derived this identity from the group description; my exact evaluation in the original variables agrees with the worker's bound on degenerate boxes (Section 6.3, 12000 points, the upper bound minus the exact value is never negative). y = 0 is outside the substitution but there Psi = -1/2.
- Interval bounds: g_bounds uses (t1 - z0)_+(1 - t0 - z0)_+ and (t0 - z1)_+(1 - t1 - z1)_+, valid; c_hi uses lambda_1 g^+_hi + (1 - lambda_0) g^-_hi - max(g^o_lo, g^+_lo, g^-_lo), valid, then min(0, .); the bound on the quadratic coefficient uses phi_0 c_A,hi and (1 - phi_1) c_B,hi in effect (c <= 0), valid; y is bounded by min(alpha + beta, alpha/phi_0, beta/(1 - phi_1)), valid; max over [0, Y] of Q y^2 + L y is nondecreasing in Q, L and Y, so quad_max of upper bounds is an upper bound; division by t uses t_1 if the bound is <= 0 and t_0 otherwise, valid; t_0 = 0 with a positive bound forces a split; boxes with small t_1 are closed because g^o_hi = 0 once t_1 is below e_min (zeta^o >= e_min), giving -1/2.
- Coverage: the root box [0,1]^3 x [0,1/2] is split into closed halves along one coordinate, both orientations are run, and the loop ends only when every leaf has bound <= -mu0 or a cell limit returns failure. The decomposition covers the domain. All decisions are Fraction comparisons; floats are printed only.
- Replay: identical stdout (SHA-256 b200c7...f209), 102,918 cells, largest leaf bound -0.020001; the other points 86,730 and 52,554 cells, both certified (Section 6.1).
- Non-vacuity: with mu0 = 1/25 (more slack than exists) and at a point with a strong near-clique (eA = 1/20, mu0 = 0, where Corollary R is violated) the same code fails to certify within 150,000 cells (Section 6.3).
- Sampling in exact arithmetic of Psi in the original variables (121,000 grid points per certified point) and binary64 refinement: largest values -0.0335, -0.0424, -0.0471, all below -mu0, consistent with the certified bounds.

Gap 2 of the report (the script certifies (S) for the relaxation; that the relaxation dominates every inequality of the class is step (b)) is correctly identified; I checked step (b) in Section 2.3.

### 2.5 Is the barrier informative?

It is a statement about the whole local degree-profile class, not only about the binary64 relaxation Lambda: step (b) reduces every inequality of the class to (S), and (S) is certified. So it is not merely "a specific relaxation is weak". Two limits bound its value:
- It is local. Theorem W allows X anywhere in F_p, and the pattern Sigma does not extend to F_p; Moebius images with base points outside S, the global identity T^2 = I - J/p and any other arithmetic structure are outside the class. The worker says this (Section 4.5 and gap 3).
- It is robust against the other line of this round. The block-mean pattern also satisfies the conclusions of line B2 at its own scale (Section 6.3, binary64 grid over the block fractions): every subset of S with at most 1.03 sqrt p points has block norm at most 0.830 sqrt p (< 0.995), the triangle and pair ratios rho1, rho2 on subsets of size 0.99 to 1.03 sqrt p are at most 0.825 and 0.561 (< 0.88), and every subset of at least 0.99 sqrt p points has both signs in proportion at least 0.0877 (> 0.06). The fluctuations R add o(1) after normalization. So adding B2's theorem to the class does not break the barrier.

My assessment: an informative, correctly scoped negative result. It shows that the R341 Lemma 2L programme, as a black-box application of the Wronskian inequalities to level sets inside the support, cannot reach total support 2 sqrt p, and it locates the first missing input (points outside the support).

## 3. Consistency with line B2 (brief check 3)

- No contradiction. B2 (audit E1, E4) proves ||T_A|| <= 0.995 for all A in F_p with |A| <= 1.03 sqrt p at every prime p = 1 mod 4, hence Lemma 2L at K = 1.03 for every theta. Theorem B concerns total support 2 floor(sqrt p) and only line A's class; and the barrier pattern satisfies B2's conclusions at B2's scale (Section 2.5). The two results are logically compatible, not only compatible by scale.
- Which two-level cases are settled (for f = sigma(1_A + theta 1_B), |A| + |B| <= K sqrt p):
  - B2: every theta, every sign function, every split, for K <= 1.03 (indeed every amplitude), constant 1/200, every prime.
  - Line A (R341 Corollary S, here Corollary F): theta in {0, 1}, every K (with n <= d + 1), constant 1 - sqrt(1 - 1/(4K^2)) - O(K p^{-1/2}); with signs for flat vectors by Corollary F.
  - Perturbation (R341 audit C3): theta <= c/(4 sqrt(|B|/|A|)), any fixed K; with signs as well (Corollary F for sigma 1_A and the bilinear bound).
  - Remaining open: middle theta on total supports above 1.03 sqrt p. At ratio 1, |A| = |B| = alpha sqrt p: proved only for alpha <= 0.515 (B2). Numerically [N] the separate bounds give a value below 1 up to alpha about 0.63 (Section 4.1), the full class up to about 0.79 (worker, binary64), and the class provably cannot go beyond (Theorem B at alpha = 1, 1.2). None of the numerical values is a theorem.
- Corollary F against B2. For flat signed vectors on at most 1.03 sqrt p points both apply. Corollary F is asymptotically stronger (0.874 at K = 1.03 against 0.995) but only once 7K/sqrt p is small: its bound is below 0.995 at K = 1.03 only for p >= 1021 (exact threshold of 1 - 1/(4K^2) + 7K/sqrt p <= 0.995^2). Asymptotically Corollary F is below 0.995 for every K < 5.006. B2 holds for every amplitude, not only flat vectors, at every prime, but only up to K = 1.03 (to about 1.04 by its audit). Beyond K = 1.04 only Corollary F applies, and only to flat vectors. Neither implies the other.

## 4. Stop rule and open lemma (brief check 4)

### 4.1 The stop rule

The rule (stop the black-box weighted extension if the degree-profile class does not give a constant below 1 for F_2 at ratio 1, |A| = |B| = sqrt p, uniformly in theta) is a rule about a method class; its positive side would be a constant c > 0 at that point. I checked that no known tool gives that: the indicator case (Corollary S/F) covers theta in {0, 1}; ||M|| <= 1 gives c = 0; R325 Theorem A gives 1 - O(p^{-1/2}) here (the worker's estimate (sum f)^2/q <= |supp f| ||f||^2/q is right), Theorem B concerns the all-ones direction, C is conditional, D has no rate; perturbation covers small theta only; B2's theorem stops at 1.03 sqrt p, and averaging it over subsets of size 1.03 sqrt p of a support of size 2 sqrt p gives only 0.995 (m - 1)/(v - 1) > 1. So the rule cannot be met by known tools and it is informative. It is met in the negative direction by Theorem B, a proved theorem. **Confirmed.**

**Correction C1 (numerical comparison).** The report says the separate bounds give 1 from alpha = 1/sqrt 2 on, so that Proposition J moves the threshold only from 0.707 to about 0.79 (Sections 1 and 4.4). The value 0.707 is the threshold of the R341 example (a = phi, b = -phi, c = sqrt(1 - phi^2)), which needs mu_AB = 1/(2 alpha^2) <= 1. Other configurations reach the value 1 earlier. On a binary64 grid (Section 6.4, part sep), the separate asymptotic bounds (Corollary S for A, B, 1_A + 1_B, 1_A - 1_B, the bipartite bound, eigenvalues in [-1, 1], and in addition every averaged sub-block 1_A' +- 1_B' with |A'| = x|A|, |B'| = y|B|) give 0.975 at alpha = 0.6, 0.995 at 0.62 and about 1 from alpha about 0.64 on, at configurations with B a near-clique, A balanced and nearly all cross pairs bad (for example a = 0, b = 0.64, c = -0.6 at alpha = 0.64). So the window in which Proposition J adds information at ratio 1 is about (0.64, 0.79), not (0.707, 0.79), and the worker's Lambda(0.65) = 0.954 and Lambda(0.7) = 0.972 are improvements over the separate bounds. The stop-rule check itself is stated for alpha >= 1/sqrt 2 and remains correct; the barrier is unaffected. Both thresholds are numerical.

### 4.2 Lemma H

- Not a restatement of U(c): it concerns supports of size 2 sqrt p and two levels; even proved it gives nothing about vectors spread over D (the R2 reduction of the report's Section 2 would still be missing, and the report says so).
- Not a restatement of B2's open lemma (6). (6) is a sufficient condition (a fourth-trace aggregate over A in D, sqrt p <= |A| <= 2 sqrt p) whose payoff is a gap for every amplitude on such supports; for A, B in D its payoff would imply Lemma H, and much more. Lemma H is a two-level special case with an extra hypothesis, stated in F_p. So Lemma H is strictly weaker than the payoff of (6) on D and is not implied by anything on record.
- **Correction C2 (statement).** Lemma H assumes E(A) <= 0.09|A|^2 with E the unsigned bad count, and concludes for every sign function s. For s nonconstant on A the hypothesis is not the switched profile that the barrier uses, so the hypothesis and the sign generality do not match. Two consistent versions: (H+) s = 1 (Lemma 2L at |A| = |B| = sqrt p for near-cliques A), which is exactly what the barrier configuration needs; or (Hs) the hypothesis E_s(A) <= 0.09|A|^2 for the same s. As written the statement is well defined but mixed; it should be restated before it is assigned. Also |A| = |B| = sqrt p should read floor(sqrt p) (or a range).
- Known for Lemma H: theta in {0, 1} (Corollary F), small theta (C3). B2 does not reach it. The worker's heuristic search at p <= 2017 found no two-level quotient near 0.95 at |S| = 2 sqrt p; my independent search agrees (Section 6.4).

## 5. Squares and filters (brief check 5)

Square control [P]. At q = r^2, f = 1_{F_r} has S = r(r - 1), so RQ = (r - 1)/r; Corollary F at K = 1 would give sqrt(3/4 + 7/r), which is smaller than (r - 1)/r for r >= 37. So Corollary F (and F_2) is false at large squares, as required. The step that fails is Lemma E / Lemma 1^s: the degree N = d + kappa exceeds the characteristic r. The worker's exact square rows (all f_j identically zero for Y = F_r at r = 7, rho = 0, 1, and at r = 5, rho = 0) were replayed (Section 6.1). Theorem B is field-free; at squares the class inequalities are themselves false (the subfield violates Hanson-Petridis: r^2 - r > (r^2 - 1)/2 for r >= 2), so the square case is not a test of the barrier.

Filters 1 to 13 of research/claude-route-status-audit-332.md [P]:
1. Square control: passed (Lemma E needs N <= p - 1; Corollary F is false at large squares).
2. Fixed complexity: rho grows like sqrt p; the Wronskian has size growing with p. Passed.
3. Unrestricted small-set gap (row A4): Corollary F and F_2 concern T on supports of size K sqrt p, not the frequency operator K on sets of size eps n. The worker's remark on an additive analogue is labelled heuristic. Not applicable.
4. Trace and moment methods: none used. Passed.
5. Stepanov with exceptions: W^s is a determinant of degree rho + 1 in the character polynomials and does not force one polynomial linear in the character values to vanish; outside R327 Proposition R and R326 Lemmas 3 to 5, as for R341 Theorem W. Passed.
6. Exact-shape clique arguments for theta_+: the results concern T and M, not theta_+. Not applicable.
7 to 12: not used.
13. Restatement: F_2(K), Corollary F and Lemma H are not restatements of U(c), of its Chebotarev, approximate-inverse or inverse-theorem forms, or of RNC. Theorem B is a new scoped barrier and could be added as a filter: "Wronskian degree-profile inequalities with points and shifts inside the support (any switching, both orientations) plus ||T_S|| <= 1 do not prove a two-level gap at total support 2 sqrt p."

## 6. Numerics (brief check 6) [N]

### 6.1 Replay of the worker's scripts

| Script | SHA-256 | Replay |
|---|---|---|
| research/paley-342-wronskian-switched-check.py | 464e2b04673add63be8bb738b24be56bfe5ca584cabcca8579280705f51a843c | all_ok true; stdout SHA-256 dd46d8ef5f9e7cb0cd81f8cae6ea1cce66beaa09a8de860cd51933be72c239f3, equal to the report |
| research/paley-342-wronskian-barrier-certificate.py | f157abc0f74125be900c8d01912478a65d475bfc3605e75dfe795af59dd0b6ad | default point certified, stdout SHA-256 b200c7...f209 equal to the report; 5,343 + 97,575 = 102,918 cells, largest leaf -0.020001; second point 6,379 + 80,351 = 86,730 cells, leaf -0.025001; third point 5,035 + 47,519 = 52,554 cells, leaf -0.025002; all ok |
| research/paley-342-wronskian-relaxation.py | 495c5a71fcf8c008a8db49ccde2e3f44e686e43fdb6433e85958be56b9ac4961 | Proposition J: 2852 and 2496 instances at p = 1009, 2017, 0 violations; Lambda values equal to the report's table |
| research/paley-342-wronskian-paley-search.py | 47985af1470f03b22c1f6765c2b43085a1d2ecf4ab6074609383581c35e4009b | p = 401, 200 s, seed 7: lambda_max 0.9063, two-level 0.8676 (report 0.906, 0.864; the search is time-limited, so not bit-reproducible) |

### 6.2 research/paley-342-audit-wronskian-poly.py (exact)

Independent implementation from the statements (python-flint over F_p).
- Lemma E: 90 random independent families (p = 31, 61, 101, rho <= 3, N <= p - 1): W != 0 and deg W <= (rho+1)(N - rho) in all; {t, t^{p+1}} at p = 31 has W = 0.
- Theorem W^s at polynomial level: 150 instances (p = 61, 101, 157, 229; random signed sets and greedy switched near-cliques; four points outside Y in X; rho <= 3): independence, W != 0, degree bound, ord_x W >= r_x(m_x - rho - 1 + r_x) at every point, jet rank <= delta_x: all pass.
- Inequality (W^s) exhaustively with X = F_p (each outside point given its better sign) and with X = Y: p = 13, every Y containing 0 and every sign vector (s_0 = 1), every admissible rho: 2,467,464 instances; p = 17, |Y| <= 9: 40,512,864 instances. 0 violations; minimum slack 0, attained in 39,775 and 359,004 instances.
- Remark 4.4 identity at p = 101: exhaustive, true.

### 6.3 research/paley-342-audit-wronskian-barrier.py

- (E) exactly at the three points: lambda_max 0.999508, 0.990686, 0.998873; lambda_min -0.000108, -0.000686, -0.000473; eta = 4.92e-4, 9.31e-3, 1.13e-3; theta 0.4605 (main), 2.18 and -2.24 (others; Section 2.3, R3).
- Psi exactly in the original variables on 121,000 rational grid points per point, plus 60,000 binary64 samples and refinement: maxima -0.0338 / -0.0335 (main, at X = Y = A u B, all signs +, nu = +1), -0.0428 / -0.0424, -0.0485 / -0.0471.
- Soundness spot-check of the worker's psi_upper against the exact Psi: 12,000 points, never below.
- Non-vacuity: certify() fails (cell limit 150,000) at mu0 = 1/25 and at eA = 1/20.
- B2 compatibility (binary64 grid 401^2 over block fractions): block norm on supports <= 1.03 sqrt p at most 0.8298; rho1 at most 0.8246, rho2 at most 0.5607 on supports 0.99 to 1.03 sqrt p; minority sign proportion at least 0.0877 on supports >= 0.99 sqrt p.
- Finite random Sigma (seeded): s = 61 (p = 3733): norm 1.019 sqrt p, W at X = Y = S violated (ratio 1.030); s = 101 (p = 10253): all tested inequalities hold (ratio 0.995), norm 1.012 sqrt p; s = 151 (p = 22817): all hold (ratio 0.953), norm 0.99987 sqrt p, two-level quotient 0.992.

### 6.4 research/paley-342-audit-wronskian-flat.py

Seeded heuristic searches; every found vector verified exactly.

- Flat signed vectors (local search over support and signs maximizing S_s; exact integer verification of Corollary R^s and of Corollary F with the tightest admissible K = max(n/sqrt p, 1/sqrt 2)): 16 cases, all pass. RQ is the Rayleigh quotient of the best vector found; "bound" is Corollary F at finite p; "limit" is sqrt(1 - 1/(4K^2)).

| p | K | n | S_s | RQ | Cor. F bound | limit |
|---|---|---|---|---|---|---|
| 101 | 0.75 | 7 | 38 | 0.5402 | 0.9963 | 0.7071 |
| 101 | 1.00 | 10 | 74 | 0.7363 | 1.2002 | 0.8646 |
| 101 | 1.50 | 15 | 130 | 0.8624 | 1.3883 | 0.9422 |
| 101 | 2.00 | 20 | 180 | 0.8955 | 1.5241 | 0.9679 |
| 401 | 0.75 | 15 | 178 | 0.5926 | 0.9035 | 0.7446 |
| 401 | 1.00 | 20 | 276 | 0.6891 | 1.0481 | 0.8657 |
| 401 | 1.50 | 30 | 474 | 0.7890 | 1.1884 | 0.9427 |
| 401 | 2.00 | 40 | 664 | 0.8290 | 1.2789 | 0.9682 |
| 1009 | 0.75 | 23 | 390 | 0.5338 | 0.8263 | 0.7233 |
| 1009 | 1.00 | 31 | 610 | 0.6195 | 0.9760 | 0.8588 |
| 1009 | 1.50 | 47 | 1026 | 0.6872 | 1.1009 | 0.9412 |
| 1009 | 2.00 | 63 | 1486 | 0.7426 | 1.1720 | 0.9677 |
| 2017 | 0.75 | 33 | 768 | 0.5182 | 0.8071 | 0.7328 |
| 2017 | 1.00 | 44 | 1200 | 0.6073 | 0.9446 | 0.8600 |
| 2017 | 1.50 | 67 | 1902 | 0.6321 | 1.0584 | 0.9422 |
| 2017 | 2.00 | 89 | 2724 | 0.6815 | 1.1159 | 0.9676 |

  At these primes the 7K/sqrt p term makes Corollary F weak (above 1 in most rows); the found quotients decrease with p and stay far below the limit. The search is weaker than an exhaustive one, so this tests the inequalities, not their sharpness.
- Two-level signed vectors at |A| = |B| = floor(alpha sqrt p) (eigen-guided support of size 2k, then annealing on sides and signs; integers exact, maximum over theta in [0, 1] in binary64): best two-level quotients 0.877, 0.817, 0.695, 0.620 at alpha = 0.75 and 0.937, 0.841, 0.768, 0.660 at alpha = 1, for p = 101, 401, 1009, 2017, with theta between 0.51 and 0.68; lambda_max(T_S) on the same supports 0.906, 0.829, 0.708, 0.636 and 0.973, 0.858, 0.788, 0.702. Nothing near 0.95 at p >= 401; decreasing in p. My search is somewhat weaker than the worker's (0.823 against my 0.788 for lambda_max at p = 1009, |S| = 2 sqrt p); both are heuristic and prove nothing.
- Proposition J, exactly, on every found pair (s = 1 on A and +-1 on B, both nu, grid of (n_A, n_B, R)): 708, 580, 976, 1300, 1300, 2020, 2020, 2740 instances, 0 violations.
- Separate bounds (binary64 grid 161^3, part sep): values 0.883, 0.929, 0.975, 0.995 at alpha = 0.5, 0.55, 0.6, 0.62, and 1.000 (to five digits) at every alpha in {0.64, 0.66, 0.68, 0.7, 0.7071, 0.75, 0.8, 1}; adding the averaged sub-block constraints changes nothing. Basis of correction C1.

### 6.5 Hashes of the audit scripts

| Script | SHA-256 | Run | stdout SHA-256 |
|---|---|---|---|
| research/paley-342-audit-wronskian-poly.py | 90f458107ed2968ac0ab60a095a1a98dc7c5b465c0e3203c13ccb2c33da69c9d | finished, all_ok true | 322a9e467914ef599f27fdb836846f283fe2ae24b5aceea61c0d35e3bc304eb4 |
| research/paley-342-audit-wronskian-barrier.py | 907c2bc3d5555634e939397fce88f2dd2634f1b8604358de0994c6036b3b0d29 | finished; eig, psi, sound, mutate, b2 as expected; sim holds at s = 101, 151, fails at s = 61 (finite size) | 22b3992b193e9f799074d724696849050cc06ea349ccd509cb72a35965080af1 |
| research/paley-342-audit-wronskian-flat.py | b38a15b34b3593bbf5d19abf5bc54d6d66a2a8cc94973524ed1f4e4da3bdce06 | finished; exact checks all pass | 63639e31cef0e781d9b274057d26948f280be3cf7f9cc6ff643e2264faf44221 |

All runs use the repository .venv (python-flint 0.9.0, numpy 2.3.5, scipy 1.16.3) and seeded randomness; the barrier and flat scripts are deterministic given the seeds, but their binary64 parts are not claimed to be bit-reproducible across platforms. Replay: `.venv/bin/python -B research/paley-342-audit-wronskian-poly.py` (about 3 minutes), `.venv/bin/python -B research/paley-342-audit-wronskian-barrier.py` (about 4 minutes), `.venv/bin/python -B research/paley-342-audit-wronskian-flat.py` (about 4 minutes).

## 7. Effect on the record (brief check 7, terms of docs/ROUND_REVIEW.md)

- B3, U(c): **unchanged.** The round's line A2 proves a flat signed special case (Corollary F) of the small-support statement and a barrier; neither touches vectors spread over D.
- R341 Lemma 2L (if recorded as a sub-obligation): removed at K <= 1.03 by line B2 (its audit, E4); at K = 2 (|A| = |B| = sqrt p) **new_obstruction** for line A's method class: Theorem B, scoped to Wronskian degree-profile inequalities with points and shifts inside the support plus ||T_S|| <= 1. Lemma 2L itself remains open there; Lemma H (after correction C2) is the precise open case.
- Proved additions (no change of obligation): Lemma E, Theorem W^s, Corollaries R^s and F, Proposition J. Corollary F is the signed analogue of R341 Corollary S with the same constant.
- Numerical only: Lambda(alpha, alpha) and the thresholds 0.79 and (C1) 0.64.
- Recommended effect for the line: `new_obstruction`, not `removed` or `weakened`. The finite certificate is part of a proof (exact, with a correct reduction), not finite evidence about primes.

## Judgment

I started from the assumption that a barrier theorem with a computer certificate contains an error, and looked for it in five places: Lemma E in characteristic p (where Wronskians of independent polynomials can vanish), the parity of rho + kappa in Theorem W^s (where R341 used a constant correction that switching destroys), the reduction (b) of every class inequality to the relaxation (in-Y and out-of-Y signs, the y = x term, the mirror t -> 1 - t, the small range), Lemma N, and the soundness and coverage of the branch and bound. I found no error. Lemma E is exactly the prime input (degrees at most p - 1) and is sharp; Theorem W^s keeps every hypothesis of Theorem W under switching at the cost of one unit in rho + kappa; Corollaries R^s and F and Proposition J are correct with the stated constants. Theorem B is correct for the class as stated, and its proof in fact covers Theorem W in the stronger form for every switching (R1). The certificate is sound, exact, covers the domain, reproduces bit for bit, and fails when asked for more than is true.

My judgment: **claims 1, 2 and 3 are correct as stated** (with the presentational remarks R2 to R4 on Theorem B), and **claim 4 is correct with corrections C1 and C2**: the separate bounds already reach about 1 at alpha about 0.64 (numerical), so the window in which the class beats them is about (0.64, 0.79), not (0.707, 0.79); and Lemma H should be restated with matching sign generality (s = 1, or the hypothesis on E_s(A)) and floor(sqrt p). Neither correction affects a theorem.

On value: the positive content (Lemma E, W^s, Corollary F) is a modest, correct extension of R341 to switched patterns; at K <= 1.03 it is dominated for general amplitudes by line B2, and beyond that it covers flat vectors only. The main content is a correctly scoped and informative negative result: the black-box extension of R341 line A to two-level functions through degree-profile Wronskian inequalities inside the support cannot reach total support 2 sqrt p, even with line B2's theorem added; the next input must come from points outside the support or from structure that is not a degree profile. U(c) is unchanged; the recommended effect is `new_obstruction` for the line. As with R341, everything here is an agent result with an agent audit and needs a human reading before any outside use.
