# R347 independent audit: the route selection and the target EH (bounded Fourier extension with an exact spectral hole)

Role: independent auditor of round 347 (Claude, fresh context, no part in the round). This is an agent audit. It is not human acceptance and not mathematical certification. I read AGENTS.md, the audit brief, the worker report `research/gpt-route-selection-347.md` in full, and the background files named below. I wrote only this file and the scripts `research/paley-347-audit-*.py`.

Notation as in the report and `research/fourier.md`: p = 1 mod 4 prime, r = sqrt p, n = (p-1)/2, Q the squares, s(x) = chi(1-x), D_+/- = {x in Q : s(x) = +/-1}, d = |D_-| = n/2, S = {1} union D_+, k(j) = r^{-1} sum_Q s(x) eta_j(x), b_j the singular multiplier of the cross-block B, E_t = {j : b_j <= t}, L_t(a) the extension price (8).

## 0. Verdicts in brief

| Claim | Verdict |
|---|---|
| Lemma 1 (b_0 = 0, b_j^2 = 1 - k(j)^2) | **Correct**, field-general. Re-derived; numerically the singular values of the explicit 2000 x 2000 block at p = 4001 match sqrt(1 - k^2) to 2.4e-13. |
| Lemma 2 (rank n - 1 mod p, product of b_j >= p^{-(n-1)/2}) | **Correct.** But it is a per-sum statement plus an integrality bound, not a density-scale input about S (Section 2.1, point (a)). The mask S does not enter. |
| Proposition 3 (square obstruction via 1_Z) | **Correct.** |
| Equivalence (8) <=> (9), consequence (10) | **Correct.** |
| Theorem 4 (EH-type extension pays theta: epsilon = t^2/(4C)) | **Correct**, including the constant mode and the modes with k near -1. This is the report's main positive contribution: a clean, direct sufficient criterion for (G). |
| Proposition 5 and its withdrawal | **Correct**; the withdrawal of the strip-dispersion claim of Section 2 is right. |
| Lemma 6 (coherence extension below about r/2 deleted modes) | **Correct**, field-general (the mask enters only through the Weil-type mask identity). |
| Theorem 7 (price <= 3 at width p^{-ceil(sqrt p)}) | **Correct but empty in practice**: at every prime tested (p = 4001 to 64013, and 222 primes up to 1.2e5) E at that width is {0}, so Theorem 7 reduces to removing the constant mode, which h = delta_a - 1_{D_-}/d does with price 1 + (r+1)/n. Heuristically this holds for all large p. Point (b). |
| Corollary 8, (22) | **Correct.** New as an explicit unconditional rate against sqrt p - 1, and asymptotically better than the provable rate of R200 (5); numerically weaker than the optimized Hoffman value H_p itself by hundreds of orders of magnitude at every tested prime. Not a fixed gain. |
| Theorem 9 (no cardinality-only extension) | **Correct.** It is the Fejer construction of `research/square-order-control.md` (row A4, filter 3) re-read through the dual (9); a scoped restatement of filter 3 for this problem, not a new barrier of substance. |
| Controls 5.1 to 5.3 | **Correct** (5.1 and 5.2 conditional on the cited Katz joint equidistribution, as on record in `fourier.md`). Confirmed numerically for X_4 (exact infeasibility at the (35) width). |
| (33), (34) (count of E_t via Xi) | **Correct**; observed |E_t| / main term = 0.92 to 1.04. |
| Filter-13 claim ("EH is not a restatement") | **Partly incorrect.** EH is not a literal restatement of U(c), but its natural proof route is: the Gram bound the report's construction needs at fixed width implies U(c) (Section 4, new Proposition G), and (35) itself implies a polynomial-rate quantitative Chebotarev gap for T_{D_+} that is not on record (Proposition P). Same wall as U(c). |
| Stop rule and (35) | Well posed and not met by trivial or recorded bounds, but (35) is not a one-round question (Section 6). |

## 1. Claims of the report (listed by me)

1. Target EH: for all large p, L_{10^-3} <= 10 (every a in S), with dual form (9).
2. Chain: EH => theta_+ <= (1 - t^2/(4C))(r - 1) by Theorem 4, hence (G) with c = 1 - 10^{-8}; no other obligation for (G); Conjecture 26 untouched. (The claimed chain to strip dispersion is withdrawn in Section 4.5.)
3. Scale test: prime input = the cross-block determinant (Lemma 2) at n points; target needs bounded extension after deleting a positive proportion of modes; the gap is admitted ("only a logarithmic singular-value budget").
4. Controls: squares (Proposition 3, circle (31)), X_4 and punctured X_4 (5.1), log interval (5.2), subgroup unions (32).
5. First step: Theorem 7 (width p^{-ceil r}, price <= 3), Corollary 8, and the barrier Theorem 9.
6. Stop rule: one round on (35) (width p^{-1/5}, |E| about p^{4/5}/pi, constant 10); stop unless proved.
7. Open lemma (35); (37) would be its payment.

## 2. Check 1: cited inputs and literature

- `fourier.md`: the theta LP (f(1) = 1, supp in {1} union D_sigma, all Fourier coefficients >= 0, objective hat f(0)), theta_+ theta_- = n, the mask formula 2 1_{D_sigma} = 1 + sigma s - delta_1, and the Katz Theorem 9.5 four-torus law for (psi, psi chi, psi rho, psi rho chi). All used correctly in Theorem 4, Lemma 6 and 5.1.
- `square-order-control.md`: the annihilator A = Z^perp of size (r+1)/2 with k = 1 (used for Proposition 3) and the Dirichlet/reciprocity prime sequence with s(4^{+-j}) = 1 (Theorem 9). Used correctly; Theorem 9 reproduces that section's Fejer kernel construction.
- `claude-a2-spectral-edge-325.md` (0.1): T^2 = I - J/q. Correct use in (2).
- R345 audit Section 2.7 (circle character identity, coset with k = -chi_r(-1)): used correctly for (31).
- R346 audit (scope of the harmonic tools, correction K3): cited correctly in the table of 5.4.
- R324 Section 0 (g, kappa, B, V, the identity rB = -(1 + r kappa)/2): Proposition 5 uses it correctly.
- R200 (`research/gpt-hoffman-strictness-200.md`, read here; not inlined for the worker): strictness theta_+ < H_p for p >= 13, with the additive gap bound (5), H_p - theta_+ >= (n/(m+L))(1 - 158/(sqrt p + 1)) p^{-(d-1)/2}, d = phi(n)/2. Its arithmetic devices are the same as Lemma 2's: reduction of Jacobi sums modulo a prime above p via the binomial expansion of (1-x)^n, and a norm bound for a nonzero algebraic integer. See point (b) below for the comparison.
- R341, R342 (B2, Corollary F): cited only to say they do not give (9); correct (they are statements at about sqrt p points).
- Literature. Xi, arXiv:1809.04286, Theorem 1.1 (angles of J(psi, chi)/sqrt q equidistribute, discrepancy O(q^{-1/4}), any finite field): I fetched the abstract (field-general equidistribution, fixed nontrivial character; the abstract does not state the rate); the O(q^{-1/4}) rate is as read at source by the R346 audit. Kunisky arXiv:2303.16475 and Katz GKM Theorem 9.5: used as on record in `fourier.md`; not re-read. Wu, C. R. Math. 359 (2021): cited only as related literature, not used in any proof; I could not extract its text and did not rely on it. Bandeira (Conjecture 26) and Magsino-Mixon-Parshall: as on record. The report's claim that EH and (G) are not found in the literature is a search statement; I have no evidence against it. (G) is open on record.

## 3. Check 2: the chain

Theorem 4 re-derived. With h real and inversion-even (lossless averaging; S and E_t are inversion-invariant because k is real and even), w = delta_1 + (2/(r+1)) 1_{D_-} has hat w(0) = (r+1)/2 and hat w(j) = r(1 - k(j))/(r+1) for j != 0 (from 2 1_{D_-} = 1 - s - delta_1, hat s = r k). w' = (w - eps h)/(1 - eps) has w'(1) = 1 and support in {1} union D_- (h vanishes on D_+). On E_t: hat h = 0, hat w >= 0 (this covers j = 0, since b_0 = 0, and the modes with k near -1, where hat w is about 2). Off E_t: 1 - k >= (1 - k^2)/2 > t^2/2, so hat w > t^2/4 >= eps C >= eps |hat h|. So w' is a feasible theta_- row, theta_- >= (r+1)/(2(1-eps)), theta_+ = n/theta_- <= (1 - eps)(r - 1). The constant t^2/(4C) is right (r/(r+1) >= 1/2 is used). At t = 10^-3, C = 10: eps = 2.5e-8. So **EH implies (G)** with no other obligation, as claimed. Nothing on this chain is refuted or capped in the route table: it is a direct feasible-row construction for the ordinary theta LP, not a certificate of fixed complexity (filter 2 does not apply since h has growing support).

Which obligations remain after the target: none for (G); both sharp-constant halves for Conjecture 26 (correctly stated). EH does not discharge or reduce any recorded obligation (S1, C24 halves, U(c), JR); it bypasses them with a new, stronger-looking sufficient statement.

## 4. Check 3 and 4: scale test, controls, filters; points (a) and (c)

### 4.1 Point (a): Lemma 2 is not a density-scale input about S

By R200 (2), k(j) = Re J_a / sqrt p for either lift a of j, so r b_j = |Im J_a|. Hence:

- The complex rank statement (b_j != 0 for all j != 0) says exactly that no normalized Jacobi sum J(omega^a, chi)/sqrt p is real of absolute value 1. This is a per-sum statement and it is classical: J_a = +-sqrt p would put sqrt p in Q(zeta_{p-1}), where p is unramified, while p ramifies in Q(sqrt p).
- The product bound (4) is prod_{j != 0} |Im J_a|^2 >= 1 (Cauchy-Binet with integer minors); equivalently an integrality/norm bound. It is a statement about the product of per-character quantities 1 - k(j)^2, invariant under any permutation of the characters.
- The spatial mask S does not enter Lemma 2 at all; it concerns the full cross-block, a multiplicative convolution, whose rank is just the number of nonzero multipliers. It therefore holds verbatim with S replaced by X_4 or by an interval, where EH fails (5.1, 5.2).
- Compared with filter 10: the record (row A10) rejects per-sum repulsion as ill-posed because near-aligned sums are abundant; Lemma 2 respects this (it only says aligned sums are not exactly aligned, plus the product). But it carries no information about the placement of E_t relative to S, which Theorem 9 shows is exactly what a proof needs.
- Scale: the proved first step acts at |E| - 1 <= (n-1)/(2 ceil r), about r/4 modes, below the field-general coherence threshold r/2 of Lemma 6. So the prime input is used at square-root scale, like R341 and R342, while (35) needs about p^{4/5}/pi modes and EH a positive density. The report's "density-scale prime determinant" is density-scale only in the size of the matrix, not in what it controls. The plan loses by scale in the same way as the R344 pair counts and the R346 product test; the report says so itself (Section 5.5, "What is not avoided").

### 4.2 Point (c): EH against U(c), and the filter-13 question

Let U2(c, t) denote the two-sided ell_2 statement "every f supported on S has at most a fraction 1 - c of its spectral ell_2 mass in E_t". I prove (elementary; Parseval):

**Proposition G.** Let A_t be the Gram matrix of Lemma 6 for E = E_t and P_E the orthogonal projection onto the span of the characters in E_t. For g = sum_{i in E} x_i eta_i one has ||1_{D_-} g||^2 = d x*A_t x and ||g||^2 = n ||x||^2, so min ||1_{D_-} g||^2/||g||^2 = lambda_min(A_t)/2 and ||P_E 1_S||^2 = ||1_S P_E||^2 = 1 - lambda_min(A_t)/2. Hence lambda_min(A_t) >= c is equivalent to U2(c/2, t). Moreover lambda_min(A_t) >= c at a fixed width t implies U(c t^2/4): lambda_max(T_{D_+}) <= 1 - c t^2/4.

Proof of the last step: if f on D_+ is a unit vector with <f, T f> >= 1 - delta, then (1/n) sum (1 - k_j)|hat f_j|^2 <= delta, so the spectral mass outside {1 - k <= t^2/2} is at most 2 delta/t^2; the set {1 - k <= t^2/2} lies in E_t because b^2 = (1-k)(1+k) <= t^2; and lambda_min(A_t) >= c caps the mass in E_t at 1 - c/2. Hence delta >= c t^2/4.

**Proposition P.** (35) implies lambda_max(T_{D_+}) <= 1 - p^{-7/5}/50 (and the same for the reversed orientation through the k near -1 modes). Proof: apply (9) with constant 10 at t = p^{-1/5} to a unit f on D_+; Cauchy-Schwarz gives max|f| <= 10 eta^{1/2} with eta the spectral ell_2 mass off E_t, and max|f| >= (2/n)^{1/2}, so eta >= 1/(50 n); then 1 - <f, T f> >= (t^2/2) eta >= p^{-2/5}/(50 p) for large p.

Consequences.
- EH (ell_infinity against deleted Fourier ell_1) and U(c) (ell_2) are not formally equivalent: norm comparison loses a factor of the support size in either direction, and I find no implication with constants either way. In that literal sense the brief's exclusion ("a target that needs U(c)") is not violated.
- But the only sufficient construction the report proposes, (26)-(27) through A^{-1}, needs control of A_t at width t, and a uniform lambda_min(A_t) >= c at fixed width is a two-sided strengthening of U(c) (Proposition G). The report's own estimate (29) shows that even this is not enough.
- (35), the stop-rule lemma, implies a polynomial-rate quantitative form of R325 Theorem D (Chebotarev-Tao strictness for the compression of the Paley matrix to D_+). The record has Theorem D with no rate, U(c) as its uniform form, and only exponentially small rates from norm arguments (R200 (5), and Corollary 8 here). I know of no polynomial lower bound for the least singular value of density-scale minors of the prime Fourier matrix. So (35) is at least as hard as an open quantitative uncertainty statement of the same type that filter 13 lists for U(c) ("the quantitative Chebotarev ... forms of U(c)").
- The quartic control fails EH exactly (5.1) and fails (35) at accessible primes (Section 8: 34 pairs (j, j + n/2) inside E_{p^{-1/5}} at p = 4001; the LP on the mask X_4 is infeasible). So any proof of (35) or EH must separate D_+ from X_4 at density scale: the same wall as R342 to R344. At squares the single direction 1_Z kills A_t exactly (lambda_min(A_t) = 0 for every t), which is the U(c) outlier obstruction again (R325 (1.1), filter 4: moment methods cannot exclude one direction).

**Answer to (c):** EH is not a restatement of U(c) in the letter, but it is the ell_infinity/ell_1 sibling of a two-sided U(c) on S, its proposed attack passes through a two-sided U(c), and its stop-rule lemma implies a quantitative Chebotarev gap not on record. Filter 13 applies in substance; the wall is the same as R342 to R344.

### 4.3 Controls (check 4, point (f))

- Squares: Proposition 3 re-derived (Z = F_r^x lies in S; for x in N, sum over t in F_r of chi_r(N(x - t)) = -1 and the t = 0 term is chi_q(x) = -1, so B 1_Z = 0). Numerically Z^perp (22 resp. 30 characters) lies in E_0 at q = 43^2, 59^2, and 1_Z is an exact dual infeasibility certificate (Section 8). Theorem 7's arithmetic (21) fails there; Lemma 6 still holds but E_0 has at least (r+1)/2 elements. Circle (31), (32): correct (projection onto a character coset is the twisted Y-average; the coset has k = -chi_r(-1) because the Rayleigh quotient of xi 1_Y equals that extreme value).
- 5.1 quartic: correct given the Katz four-torus law (exactly the use in `fourier.md`). The punctured variant is correct (two independent modulated indicators, one combination vanishing at x_0).
- 5.2 log interval: correct (cos^{2L} has 2L + 1 frequencies; runs of 2L + 1 consecutive modes in E_t have positive limiting probability by the joint law of 2(2L+1) Gauss sums; the C^2 tail estimate and aliasing argument are right). It is a multiplicative-log interval; the report says so. At finite p the run lengths are only 3 to 8 (Section 8), so the interval failure is purely asymptotic; the LP price on the interval mask is finite (3.79 at p = 4001, t = p^{-1/5}).
- Square dilate: EH is invariant under multiplicative dilation (|hat f| is unchanged), so a dilate aS is not a separate control; the relevant dilate control is aX_4, covered by 5.1.
- Filters: 1 (square) passed: Proposition 3. 2: passed (growing support). 3: Theorem 9 is filter 3 restated for this problem; EH itself uses the actual E_t. 4: the target does not claim a moment proof, but Proposition G shows the obvious route needs to exclude a single direction, which filter 4 says moment methods cannot. 10: Lemma 2 is per-sum plus a product (4.1). 13: Section 4.2.

## 5. Check 5: proofs line by line; point (b)

- Lemma 1: T^2 = I - J/q compressed to Q x Q; the coordinate 0 contributes J_Q/q, so T_Q^2 + B*B = I - 2J_Q/q; T_Q and B are multiplicative convolutions (chi(ux - y) = chi(u - y/x) for x in Q); k real because the kernel is inversion-symmetric; k(0) = -1/r since sum_Q chi(1 - x) = -1; b_0^2 = 1 - (q-1)/q - 1/q = 0. Correct.
- Lemma 2: Euler expansion (ux - y)^n; the l = 0 and l = n terms are u^n x^n = -1 and (-1)^n y^n = 1 and cancel; the n - 1 middle coefficients are nonzero mod p (n < p); x -> x^m, 1 <= m <= n-1, are the nonconstant characters of the cyclic Q mod p, independent by Vandermonde; rank n - 1. Cauchy-Binet gives prod s_i^2 = sum of squared (n-1)-minors >= 1. The remark that all cofactors agree (adj C = c 1 1^T) is right and gives the extra factor n. At squares n = (r-1)/2 (1 + r) and Lucas kills coefficients. Correct. Numerically at p = 4001: sum log b_j = -0.697 n against the bound -(n-1)/2 log p = -4.15 n: the bound is far from the truth, as the report says.
- Lemma 6: A_ij = (-1 - r k(i-j))/n for i != j from the mask identity, |A_ij| <= (r+1)/n; Neumann bound; v = -(1/d) F* A^{-1} z solves (18); off E each row of (1/d) F_{j,D_-} F*_{E,D_-} has entries of size <= (r+1)/n. Correct.
- Theorem 7: b_j <= 1 and (4) give p^{-L(e-1)} >= p^{-(n-1)/2}, e - 1 <= (n-1)/(2L); then rho and e(r+1)/n are 1/2 + O(1/r); price 2 + O(1/r) <= 3. Correct.
- **Point (b), vacuity.** min over j != 0 of b_j: 4.96e-4 (p = 4001), 2.28e-3 (8009), 1.30e-4 (16001), 1.11e-4 (32009), 1.81e-6 (64013); over 222 primes up to 1.2e5, n min b ranges from 0.022 to 14.8 (median 2.2), smallest min b 2.2e-6. The width p^{-ceil r} is 10^{-230} at p = 4001. So E at that width is {0} at every tested prime, and Theorem 7 reduces to removing the constant mode, done by h = delta_a - 1_{D_-}/d with |hat h(j)| = |eta_j(a) + (1 + r k(j))/n| <= 1 + (r+1)/n. Heuristically (n min b of order 1) this holds for all large p; it is not provable from what is known, which is the only reason Theorem 7 is not literally trivial.
- **Corollary 8 against R200.** Theorem 4 with E = {0}, t just below min b and C = 1 + (r+1)/n gives, at each prime, the relative gain (min b)^2/(4C): 6.0e-8 at p = 4001, 1.3e-6 at 8009, 4.1e-9 at 16001, 8.1e-13 at 64013. The optimized Hoffman value of R198/R200 already gives 1 - H_p/(r-1) = 4.5e-7, 1.0e-5, 8.2e-9, 4.8e-8 at the same primes. (22) gives 10^{-462} at p = 4001. So (22) is numerically weaker than H_p at every tested prime by hundreds of orders. As a provable statement, (22) (relative gain p^{-2 ceil sqrt p}/12 below sqrt p - 1) is new and asymptotically stronger than the provable rate of R200 (5) (about p^{-phi(n)/4}, measured below H_p <= sqrt p - 1); against H_p itself it is incomparable (no individual lower bound on 1 - max k is known beyond the norm bound). It is a rate for strictness, not a fixed gain, and it pays nothing toward (G). The report's own statement of this (Section 4.6) is accurate.
- Theorem 9: support of the Fejer function lies in S by the reciprocity construction; hat f is the Fejer kernel in k(4); off the arc it is at most 1/((L+1) sin^2(pi delta/4)); the dual bound gives L(E,1) >= (L+1) sin^2(pi delta/4). Correct.
- Section 4.7: (23), (24) correct (limit 1 + 1/(2 alpha - 1)). Section 4.9: (26) to (29) correct; at squares A_t is singular for every t (1_Z gives a dependence). (28): (M_t - 1)(r+1)/n of order p^{3/10} at M_t of order p^{4/5}. Correct.
- (33), (34): correct (four arcs of length arcsin t; two lifts with conjugate Jacobi sums; error O(p^{3/4})); numerically |E_t|/(1 + 2(n-1) arcsin(t)/pi) = 0.92 to 1.04 for t in {p^{-1/5}, 0.1, 0.2, 0.3}, p from 4001 to 64013.

## 6. Check 6: stop rule; point (g)

- Can it be met by trivial or recorded bounds? No. Lemma 6 covers at most about r/2 deleted modes; (4) gives e - 1 <= (5/2)(n-1) at width p^{-1/5}; R341, R342, R346 give nothing for (18). Can it be failed by them? Not decided by them either. So the rule is not vacuous, unlike the R340 rule.
- Is (35) a one-round question? No. By Proposition P it implies a polynomial-rate quantitative Chebotarev gap for T_{D_+}, which is not on record and which I do not know in the literature. A proof must use the placement of about p^{4/5} modes relative to S (Theorem 9), must separate S from X_4 (X_4 fails (35) at p = 4001 already), and must exclude a single near-kernel direction (the square has exactly the direction 1_Z). The known techniques: coherence (r/2 modes), Gram-matrix moment bounds (cannot see one direction; filter 4), Xi/Katz equidistribution (counts, not interpolation), the determinant (permutation-invariant). None addresses a placement-sensitive extension over p^{4/5} modes. Refutation is also not plausible in one round: numerically (35) holds with large room (Section 8).
- Would a proof pay? (37) is a relative gain p^{-2/5}/40, tending to zero; it pays nothing toward (G). It would be a new polynomial-rate strictness theorem (better than Corollary 8 and R200 by far), which has value only as evidence that the arithmetic can be made to act at more than sqrt p modes.
- Is the step from (35) to fixed width the same wall? Yes. At fixed width the hole has positive density and, by Proposition G, the Gram route needs a two-sided U(c); in ell_infinity form the obstruction is the same structured-vector exclusion at density scale that stopped R342 to R344.

## 7. Check 7

Not applicable: the report chose a target.

## 8. Check 8: numerics (finite evidence only)

Scripts (hashes in Section 11):
- `research/paley-347-audit-common.py`: field data for primes and prime squares (conventions of `fourier.md`).
- `research/paley-347-audit-spectrum.py` (run with /opt/homebrew/bin/python3.13, numpy): Lemma 1, product bound, min b, |E_t| against (33), quartic pairs, Hoffman comparison, square controls, scan of 222 primes.
- `research/paley-347-audit-extension-lp.py` (run with the repository's `.venv/bin/python`, which has scipy 1.16.3; LP by scipy.optimize.linprog/HiGHS): the exact price L_t(1) for real inversion-even h (lossless at a = 1), with a primal certificate (feasible h rebuilt on Z/n, hole residual and sup norm by FFT) and a dual certificate (f on the mask rebuilt from the LP multipliers, masked, ratio n|f(1)| / sum_{j not in E}|hat f(j)| recomputed by FFT); the Gram matrix A of Lemma 6 and the price of (26) for a = 1 and the maximum over a in S; controls.

Spectrum (script `spectrum`): see Sections 4 and 5 for min b, |E_t| and the Hoffman comparison. The number of quartic pairs (j, j + n/2) inside E_t at t = p^{-1/5}: 34 (p = 4001), 48 (8009), 68 (16001), 80 (32009), 196 (64013); longest run of consecutive modes inside E_t at t = 0.3: 4 to 8. Squares: |E_0| = 46 at 43^2 and 58 at 59^2; Z^perp (22, 30 characters) lies in E_0.

Extension prices (script `extension-lp`). For every feasible LP the primal certificate (h rebuilt and transformed by FFT, hole residual at most 7.4e-13) and the dual certificate (f rebuilt from the multipliers, leak off the mask at most 2.3e-12, then masked) agree with the LP value to four decimals, so the numbers below are the exact L_t(1) up to rounding. Columns: |E_t|; lambda_min of the Gram matrix A of Lemma 6; price of the particular solution (26) at a = 1 and its maximum over a in S (all of S for p <= 4001, a = 1 plus 200 random a at 8009); the LP price L_t(1).

| p | t | abs(E_t) | lambda_min(A) | (26), a = 1 | (26), max a | L_t(1) |
|---|---|---|---|---|---|---|
| 1009 | p^-1/5 = 0.251 | 89 | 0.291 | 2.91 | 3.14 | 1.958 |
| 1009 | 0.2 | 71 | 0.338 | 2.48 | 2.82 | 1.798 |
| 2017 | p^-1/5 = 0.218 | 129 | 0.331 | 2.44 | 2.70 | 1.598 |
| 2017 | 0.2 | 127 | 0.336 | 2.45 | 2.66 | 1.598 |
| 4001 | 10^-3 | 5 | 0.935 | 1.14 | 1.14 | 1.050 |
| 4001 | 0.1 | 127 | 0.516 | 1.86 | 2.16 | 1.364 |
| 4001 | p^-1/5 = 0.190 | 225 | 0.360 | 2.48 | 2.68 | 1.583 |
| 4001 | 0.2 | 249 | 0.344 | 2.97 | 2.97 | 1.656 |
| 4001 | 0.3 | 397 | 0.210 | 3.27 | 3.97 | 2.078 |
| 8009 | 0.1 | 249 | 0.525 | 1.96 | 2.06 | 1.354 |
| 8009 | p^-1/5 = 0.166 | 413 | 0.407 | 2.53 | 2.53 | 1.524 |
| 8009 | 0.2 | 493 | 0.359 | 2.84 | 2.84 | 1.637 |
| 8009 | 0.3 | 745 | 0.224 | 3.78 | 3.78 | 1.953 |

Controls at the same |E| (LP value L(E, 1)):

| p, t | actual E_t | random holes (2) | levels k near 0, 0.5, -0.5 | mask X_4 | log interval mask |
|---|---|---|---|---|---|
| 4001, 10^-3 | 1.050 | 1.053, 1.053 | 1.053, 1.055, 1.050 | 2.000 | 1.347 |
| 4001, 0.1 | 1.364 | 1.373, 1.366 | 1.387, 1.407, 1.365 | infeasible | 3.777 |
| 4001, 0.190 | 1.583 | 1.572, 1.577 | 1.626, 1.676, 1.641 | infeasible | 3.795 |
| 4001, 0.2 | 1.656 | 1.663, 1.587 | 1.678, 1.732, 1.728 | infeasible | 3.867 |
| 4001, 0.3 | 2.078 | 2.035, 2.033 | 2.130, 2.230, 2.176 | infeasible | 8.526 |
| 8009, 0.1 | 1.354 | 1.364, 1.357 | 1.344, 1.389, 1.361 | infeasible | 3.358 |
| 8009, 0.166 | 1.524 | 1.515, 1.564 | 1.529, 1.586, 1.552 | infeasible | 3.780 |
| 8009, 0.2 | 1.637 | 1.624, 1.625 | 1.627, 1.685, 1.645 | infeasible | 3.789 |
| 8009, 0.3 | 1.953 | 2.080, 2.052 | 1.986, 2.050, 1.987 | infeasible | 134.8 |

Squares q = 43^2, 59^2 at t = 0, q^{-1/5} and 0.2: the LP is infeasible, and f = 1_Z is an exact dual certificate (Z in S; sum over j outside E_t of |hat f| = 3e-13 resp. 1e-12, i.e. zero).

What this shows and does not show.
- At p <= 8009 the price of the actual hole is about 1.3 to 2.1, far below 10, with no visible growth in p at fixed t or at t = p^{-1/5} (1.96, 1.60, 1.58, 1.52 for p = 1009 to 8009). (35) and the fixed-width EH look true with a large margin. Finite evidence only: it cannot show (35) asymptotically, and at fixed width 10^{-3} the hole has at most a few modes at every accessible prime (5 at p = 4001; Lemma 6 alone covers EH at t = 10^{-3} until the hole has about r/2 modes, roughly p of order 10^6), so the stated EH is not tested numerically in its own regime.
- The actual hole is not special: random symmetric holes and holes at other levels of k of the same size have the same price within about 0.1. The Gram matrix is equally well conditioned (lambda_min 0.2 to 0.5). The difficulty of EH is not visible at these sizes; it lies in proving that the actual E_t is not adversarial for S (Theorem 9), which the data are consistent with but cannot certify.
- The quartic mask fails at every width t >= 0.1 at both primes (exact Katz pairs), and at t = 10^{-3} its price is already 2. The log interval mask has finite but larger prices (3.4 to 8.5) and 134.8 at p = 8009, t = 0.3, consistent with its asymptotic failure.
- The particular solution (26) costs 1.5 to 2 times the optimal price but stays below 4 throughout; its cost grows mildly with t, and its growth with p at fixed t is not visible (3.27 to 3.78 at t = 0.3). This does not bear on the asymptotic bound (29).

## 9. Check 9: effect on the record

Following `docs/ROUND_REVIEW.md` (the effect follows the mathematics; `weakened` needs a recorded remaining obligation that is now strictly smaller, with its hypotheses).

- **r345-jacobi-rectangles (JR): `unchanged`.** The report does not address JR (the campaign was stopped at the user's word). Nothing here bears on the Fourier-peaked class.
- **r345-s1-core-size (S1 at the core size, structured half of C24): `unchanged`.** EH bypasses C24 by Theorem 4 instead of paying S1; nothing proved reduces S1, either half of C24 or the off-aligned remainder. The report correctly withdraws its claim that EH pays the strip criterion (Proposition 5 loses a factor r).
- **r342-uc-small-support (U(c)): `unchanged`.** Nothing is proved about Rayleigh quotients on D_+. This audit adds two relations, not reductions: a uniform Gram bound for A_t at fixed width implies U(c t^2/4) (Proposition G), and (35) implies a polynomial-rate gap 1 - lambda_max(T_{D_+}) >= p^{-7/5}/50 (Proposition P).
- **New target EH (proposed id `r347-exact-hole-extension`): `reformulated`.** A new sufficient criterion for (G) is proved correct (Theorem 4: an exact-hole extension of price C at width t gives theta_+ <= (1 - t^2/(4C))(sqrt p - 1)). The proved first step (Theorem 7) discharges no recorded obligation and is, at every tested prime, the removal of the constant mode; Corollary 8 is a new explicit vanishing rate of strictness (better than R200 (5) as a provable rate, numerically far weaker than H_p); Theorem 9 is filter 3 restated for this problem. Not `weakened`: no recorded remaining obligation is smaller. Not `new_obstruction`: Theorem 9 and the controls are re-readings of recorded obstructions (square-order-control Fejer construction, the subfield annihilator, the Katz quartic pairs). Remaining for EH: (35) and then the fixed-width statement; both need a density-scale prime-specific input that separates D_+ from X_4 and excludes a single near-kernel direction (Section 4.2).
- Round-level: no `removed` or `weakened` assessment. This round makes no progress in the sense of the round-review tool (R346 did, so the run of rounds without progress would be one).

## 10. Check 10: route judgment

- **Is a further round on (35) worth it?** I do not recommend it as posed. The target is honest and its payment (Theorem 4) is real and direct, and the numerics say EH is very likely true with a small constant. But the proposed next step is not a one-round question: (35) implies an unrecorded polynomial-rate quantitative Chebotarev gap (Proposition P), its natural proof passes through a two-sided U(c) at the relevant width (Proposition G), it must separate D_+ from X_4 at density scale, and the only prime-specific input the report brings (Lemma 2) is mask-free, per-sum plus a norm, and acts at about r/4 modes. The campaign meets the same wall as the R340 target, U(c) and JR: a missing density-scale prime-specific input that excludes structured near-extremal vectors. The report concedes this itself (Section 5.5).
- **The right question, if a round is spent here.** Not (35) at constant 10, but the weakest statement that would show the arithmetic acting above sqrt p modes and that is not trivially implied by coherence: a lower bound lambda_min(A_E) >= p^{-K} (any fixed K) for E = E_t at width t = p^{-1/5}, or even any polynomial lower bound on 1 - lambda_max(T_{D_+}) (a polynomial-rate Theorem D). Either is a clean prove-or-refute statement; neither is known to me, and the second is a well-known type of open problem (quantitative uncertainty for density-scale minors of the prime Fourier matrix). A proof would itself be a new input of the kind the record lacks; a failure to find one in one round should stop the campaign.
- **Plain statement.** With the inputs on record (R341, R342 at sqrt p points; field-general Weil, Katz, Xi, Deligne tools; the per-sum arithmetic of R200 and Lemma 2), I see no route on record that can make progress toward (G). The new input needed is a quantitative, prime-specific uncertainty principle at density scale: a lower bound, uniform or at least polynomial in p, for the least singular value of minors of the prime-order Fourier matrix between a Paley-defined support (D_+ or S) and a Jacobi-defined frequency set (the endpoint modes), which must fail at q = r^2 (the direction 1_Z) and for X_4.

## 11. Scripts and hashes

| Script | SHA-256 | Interpreter |
|---|---|---|
| research/paley-347-audit-common.py | e007505bb53dd5a673a24b3fc36105fd3e0202c853a946e3845d6a19411edf56 | helper, imported by the other two |
| research/paley-347-audit-spectrum.py | 3bea28633130ffb3967454c57c3104b271a94c807677cece869ccfad5656f2a3 | /opt/homebrew/bin/python3.13 (numpy) |
| research/paley-347-audit-extension-lp.py | e5b4e5c247fbc127ea090f44ca1586f0f0e8758392d67852708a8f2c757dafe3 | .venv/bin/python (scipy 1.16.3, HiGHS LP; numpy) |

Both runs finished. Total LP run time about 25 minutes. All numbers are binary64; the LP values are confirmed by independent primal and dual certificates, not by interval arithmetic.

## Judgment

The report's mathematics is correct line by line. Lemmas 1, 2 and 6, Proposition 3, the duality (9), Theorem 4, Proposition 5 with its withdrawal, Theorem 7, Corollary 8, Theorem 9, the controls 5.1 to 5.3 and the count (33)-(34) all check; I found no false statement. Its genuine contribution is Theorem 4: a direct, verified sufficient criterion EH => (G) that bypasses S1, C24 and U(c). Its first step adds nothing in practice. Theorem 7 acts at width p^{-ceil sqrt p}, where the hole is {0} at every tested prime, so it reduces to removing the constant mode. Corollary 8 is an explicit vanishing strictness rate: better than R200 (5) as a provable rate, but weaker than the optimized Hoffman value by hundreds of orders at every tested prime. Theorem 9 is filter 3 re-read in the dual.

Substantive corrections:
1. Lemma 2 is not a density-scale input about S. It is per-sum non-reality of Jacobi sums (classical by ramification) plus a norm bound. It is mask-free, and it acts at about r/4 modes.
2. EH is not a literal restatement of U(c), but it does not avoid U(c). A fixed-width Gram bound for the report's construction implies U(c t^2/4) (Proposition G). The stop-rule lemma (35) implies a polynomial-rate quantitative Chebotarev gap 1 - lambda_max(T_{D_+}) >= p^{-7/5}/50 (Proposition P), which is not on record. Filter 13 applies in substance.
3. (35) is not a one-round question. Its payment (37) vanishes.

Numerically EH and (35) look true with prices about 1.3 to 2.1 at p <= 8009 and no growth in p. The actual hole behaves like a random hole of the same size. X_4 fails exactly, squares fail exactly (1_Z), and the interval mask degrades.

Effect: JR, S1/C24 and U(c) `unchanged`; the new target EH `reformulated`; no `weakened` assessment, so this round makes no progress.

Route judgment: the campaign meets the same wall as R340, U(c) and JR, namely a missing density-scale prime-specific input that excludes structured near-extremal vectors and separates D_+ from X_4. I recommend not authorizing a round on (35) as posed. If one round is spent, the question should be a polynomial lower bound for 1 - lambda_max(T_{D_+}), or for lambda_min(A_t) at t = p^{-1/5}, stated as prove or stop. My plain assessment is that no route on record can progress with the inputs on record. The new input needed is a quantitative prime-specific uncertainty principle for density-scale minors of the prime Fourier matrix, false at q = r^2 and for X_4.
