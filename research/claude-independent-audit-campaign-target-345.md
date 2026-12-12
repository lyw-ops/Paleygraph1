# R345 independent audit: the Jacobi rectangle target JR and Theorem R345

Role: independent auditor of round 345 (Claude Opus 5.5 subagent, fresh context, no part in the round). Agent audit, not human acceptance and not mathematical certification. Audited: `research/gpt-campaign-target-345.md` (GPT Astra 6.3), against its brief `coordination/missions/round-345/gpt-campaign-target-345.brief.md` and the repository sources; supplementary draft `coordination/drafts/round-345-gpt-campaign-target-astra62-raw-output.md` (Section 8). Labels: [P] derived here, [C] checked against a cited source, [N] finite numerical evidence (binary64), [J] judgment.

## 0. Verdicts in brief

| Claim | Verdict |
|---|---|
| 1. Target JR and its chain (Sections 2, 4.7) | **Reduction correct** (Proposition 5: JR implies a law-general, kappa-free S1 at N_eff <= r/2, then R324 Proposition A). Correction C2: "S1(1/2)" is outside R324's stated range K >= 1 and is exactly the core size; the payment covers only laws at least as concentrated as the square packet. Correction C5: JR is sandwiched between core-size S1 forms (it is implied by the two-sided law-general S1 at K = 1), so it is close to the recorded C24 item "an inverse theorem at the core size"; not a restatement of U(c). |
| 2. Theorem R345 (Sections 4.2 to 4.6) | **Correct**, conditional on the agent-accepted R342 Corollary F, every constant checked. Correction C1: Corollary F is one-sided as stated; the absolute form (24) needs a dilation by a nonsquare (one line). The B2 fallback is unnecessary. |
| 3. Section 4.8 | (34) withdrawn by the worker, rightly; **(38) correct** given Jacobi-sum equidistribution (Katz, as recorded in `research/fourier.md`); it is weak (normalized energy above 10^5/m, which tends to 0). (39) correct. |
| 4. Section 4.9 | **Correct.** Addition C4: a sharper square family gives |R(A,B)| = 1 exactly with |A| = |B| = m and A, B disjoint (the norm-one circle with its quadratic character); it realizes exactly the real-character case of Lemma 4. |
| 5. Sections 4.10, 4.11 | Correct as far as they go; the quartic multiplier violates the entry cap, so it is a weak control (C7); filter 13 passed only narrowly (C5). |
| 6. Sections 5.2 to 5.4, 6 | (42) to (46) correct and field-general. The stop rule cannot be met or failed by known bounds alone; but the 0.45 threshold is justified only as a limit of the single-translate method: the report's own random-half-subgroup example is excluded for JR rectangles by R342 inputs (C6). |

Effect on the record: (a) S1 at core size and the structured half of C24: `unchanged`. (b) JR: `reformulated` (a new sufficient statement for core-size S1, open), with a proved partial step (high-energy exclusion) that discharges no recorded obligation. Not `weakened`.

## 1. Cited inputs (check 1)

**R342 Corollary F** [C]. Original: `research/claude-weighted-wronskian-342.md`, Section 4.3: "Let K >= 1/sqrt 2, p >= 17, and f : F_p -> {-1, 0, 1} with n = |supp f| <= min(K sqrt p, d + 1). Then RQ(f) <= (1 - 1/(4K^2) + 7K/sqrt p)^{1/2}", with RQ(f) = <f, T f>/||f||^2, T = [chi(x - y)/sqrt p] on F_p, d = (p-1)/2. Confirmed by its audit (`research/claude-independent-audit-weighted-wronskian-342.md`, row 2c and Section 1.3) and accepted in `coordination/checkpoints/round-342.md` (agent acceptance). The quotation in `research/claude-independent-audit-density-scale-input-343.md` Section 3 ("flat vectors on K sqrt p points, bound (1 - 1/(4K^2) + 7K/sqrt p)^{1/2}") matches.

Comparison with the use in Section 4.6:

- Hypotheses. f = xi 1_Y, Y a multiplicative subgroup of Q of order v = n/h, values in {-1, 1} on Y: flat signed, support v <= n <= d + 1. K is any number with v <= K sqrt p and K >= 1/sqrt 2: take K = max(v/r, 1). The bound (K = v/r) <= 10001 is correct: h >= 10^{-4} m gives v/r = M/h <= 10^4 M/m <= 10001 for large p. Covered. The lower side (K >= 1 - tau) is irrelevant; K = 1 may be used, so the report's appeal to B2 for K < 1 is unnecessary (and B2 in `research/gpt-weighted-redei-342.md` Section 4.4 is stated for A in D, with the mask form (4) on the whole field; Y is not in D).
- Quantifier and sign (**correction C1**). Corollary F bounds RQ from above only ("If S_s <= 0 there is nothing to prove"). The report's (24) bounds the absolute quotient. Fix [P]: for a nonsquare g, f_g(x) = f(x/g) has the same support size and <f_g, T f_g> = chi(g) <f, T f> = -<f, T f>; apply Corollary F to f_g. `research/gpt-independent-audit-scale-barrier-343.md` already notes this. With the fix, the accepted statement covers the use.
- Constants. At K <= 10001 the bound is at most (1 - 1/(4 * 10001^2) + 70007/r)^{1/2} < 1 - 6 * 10^{-10} for large r, against (23) |RQ| > 1 - 2 * 10^{-17}. Correct.

**R324 S1 and Proposition A** [C] (`research/claude-dispersion-proof-route-324.md` Sections 2.1, 2.2). S1(K) is stated for fixed K >= 1, conjugation-invariant mu on G \ {0}, with hypotheses kappa(mu) >= 1 - c_K and ||mu||^2 >= 1/(K r), conclusion sum_{D_-} g^2 >= c_K r. Proposition 5 proves, from JR, the conclusion with c = 10^{-90} for every probability mu on G with ||mu||^2 >= 2/r, with no kappa and no invariance hypothesis. That is stronger than S1 in the law class and weaker in range (K = 1/2, outside the stated K >= 1; see C2). Proposition A then applies verbatim with c_K = 10^{-90} (V >= c/2 - 1/r).

**`research/fourier.md`** [C]. "Fourier formulas": 2 1_{D_sigma} = 1 + sigma s - delta_1, matching (25) with sigma = -1. "Joint distribution on the even modes": lambda_l / sqrt p = (1/2)(G(psi)/G(psi chi) + G(psi chi)/G(psi)), so k(j) = lambda_j / r is the cosine of the angle of a Gauss-sum quotient, |k(j)| <= 1 for j != 0, k(0) = -1/r; Katz, Theorem 9.5, gives the Haar limit. The report's (2) and the |k| <= 1 bound agree; I re-derived both (Section 2.1).

**`research/square-order-control.md`**, "The Fourier frequencies carrying the discrepancy" [C]: lambda_0 = -1, lambda_k = r on A \ {0} (A the annihilator of F_r^x, |A| = (r + 1)/2), i.e. k(0) = -1/r and k = 1 on H_0 \ {0}. Matches (40). Checked numerically at r = 31, 43, 59, 67, 101 (Section 6).

**Katz; Kunisky arXiv:2303.16475 Theorem 3.9** [C, not read at source here]. Used only for (38): the empirical law of k(j) tends to that of cos(theta), theta uniform. This is the single-family equidistribution of Gauss-sum quotients G(psi)/G(psi chi), which `research/fourier.md` derives from Katz Theorem 9.5 and which R344 cites as "Kunisky Theorem 3.9, nonzero exponent vector". The required exponent vector (1, -1) is nonzero. The use is consistent with the record; I did not read Katz or Kunisky at source in this audit.

## 2. Proofs line by line (check 2)

### 2.1 Section 4.1 [P]

k(j) = r^{-1} sum_{x in Q} s(x) j(x). With e_x = (j(x))_{j in G}, (1/n) sum_x e_x e_x^* = I, and L = (1/n) sum_{x in Q} s(x) e_x e_x^* (using r M = n). So L is unitarily equivalent to diag(s): eigenvalues s(x) in {-1, 0, 1}, the 0 only at x = 1 (eigenvector the all-ones vector). Hence ||L|| = 1, L^2 = I - J/n, L real symmetric (k real and even, since s is inversion-invariant on Q). |k(j)| <= 1: k(j) is the eigenvalue of T_Q (multiplicative convolution by s/r on Q, since chi(x - y) = chi(1 - y/x) for x in Q) at the character j, and T_Q is a compression of the contraction T. Correct, field-general. The structural fact behind the whole proof is that L is, up to rank one, a symmetric involution: a near-maximal rectangle means L u_B is nearly sigma u_A and conversely.

### 2.2 Section 4.3: dichotomy and subgroup [P]

- <u_A, C u_B> = (m/M) sigma R >= (1 - 1/M)(1 - eps) >= 1 - 2 eps once M >= 10^{40} (p above about 4 * 10^{80}; purely asymptotic, as the report says).
- (6): ||C u_B - u_A||^2 <= 1 + 1 - 2(1 - 2 eps) = 4 eps. Correct; the second estimate by symmetry of L.
- Good rows: the total row deficit is m^2 (1 - sigma R) <= eps m^2, so at most 10^{-35} m rows have deficit above 10^{-5} m. Correct.
- (8): (C u_B)_x = (sqrt m / M) rho(x), rho(x) the row mean; summing over x not in A gives sum rho^2 <= 4 eps M^2/m, so at most 4 * 10^{-30} (M/m)^2 m <= 16 * 10^{-30} m exceptional exterior rows. Correct.
- (9): for x = a + t, the columns b in B cap (B + t) give entries sigma k(a - (b - t)) with b - t ranging injectively over B cap (B - t); their sum is at least d_B(t) - 10^{-5} m; the rest at least -(m - d_B(t)). Correct. If alpha_B(t) > 0.5001 the mean exceeds 0.00019 > 10^{-5}, so x is in A or exceptional, and fewer than 10^{-26} m elements a of A have a + t outside A. Correct.
- H is a subgroup: |A sym (A + t)| = 2(m - d_A(t)) < 2 tau m; the triangle inequality and translation invariance give |A sym (A + t + u)| < 4 tau m, so alpha_A(t + u) > 1 - 2 tau > 0.5001. Correct. Lines 2 and 3 of (4) hold over every field order, squares included.

### 2.3 Section 4.4: rounding and the integral identity [P]

- Lemma 2: ||P_H 1_A||^2 = (1/h) sum_{t in H} d_A(t), so ||1_A - P_H 1_A||^2 < tau m; per coset the rounding error h min(z, 1 - z) <= 2 h z (1 - z). |A'| - |B'| is a multiple of h of size at most 4 tau m < h, hence 0. 1 <= l <= (1 + 2 tau) 10^4 < 10001. Correct.
- (14): 2 sqrt(2 tau m) + 2 sqrt(eps m) < 4 sqrt(tau m). Correct.
- Transform: F 1_{A'} = (h/sqrt n) P_I 1_Y; ||F(C 1_{B'} - 1_{A'})||^2 = (h^2/n)|Y| E_Y |P_I - sigma s P_J|^2 = h E_Y |...|^2, so (15) E_Y < 16 tau m/h <= 1.6 * 10^{-21}. Correct.
- (16): for x != 1, P_I^2 - P_J^2 = (P_I - sigma s P_J)(P_I + sigma s P_J) and |P_I + sigma s P_J| <= 2 l; at x = 1 both sides vanish. E_Y |P_I^2 - P_J^2|^2 <= 4 * 10001^2 * 1.6 * 10^{-21} < 10^{-12} < 1. Parseval over the characters of Y (the group U = G/H) gives sum_u ((1_I * 1_I)(u) - (1_J * 1_J)(u))^2 < 1, integers, hence (13). Correct.

### 2.4 Section 4.5: the real character [P]

- Mod 2, (sum_{i in I} [i])^2 = sum_i [2i] in F_2[U], so the doubling counts (18) agree mod 2. |U| odd: doubling is injective, I = J, and i = j works (then xi is trivial and f = 1_Y). |U| even (U cyclic as a quotient of the cyclic G): fibers are {i, i + v}; a fiber meeting I once meets J once (2(i - j) = 0); otherwise I + v = I, and a lift t of v (t not in H) has |A sym (A + t)| <= 2|A sym A'| <= 4 tau m, so alpha_A(t) >= 1 - 2 tau, i.e. t in H, a contradiction. Correct.
- (19): deficits on (A' x B') \ (A x B) cover at most about 4 tau m^2 pairs, each deficit at most 2. Correct.
- (20): (eps + 10 tau)(m/h)^2 <= 10^{-25} * 10^8 = 10^{-17}. Correct (the report's 2 * 10^{-17} is safe).
- (21): averaging over H projects onto Y = H^perp: (1/h) sum_{t in H} k(a - b + t) = (1/r) sum_{x in Y} s(x)(a - b)(x). 2(a - b) in H makes xi = (a - b)|_Y real. (22): with y = xz (x, y in Y in Q), chi(x - y) = chi(1 - z), xi(x) xi(y) = xi(z), each z counted |Y| times; RQ(xi 1_Y) = (1/r) sum_Y s xi. Correct.
- Section 4.6: (23) against Corollary F with C1 gives h < 10^{-4} m. Energy: E(A)/m^3 = (1/m) sum alpha^2 <= h/m + 0.5001 < 0.5002. Correct.

**Theorem R345 is correct** at all sufficiently large primes p = 1 mod 4, conditional on R342 Corollary F (agent acceptance), with C1. The only prime-specific step is Corollary F, applied to a flat real-signed vector on a multiplicative subgroup of order at most 10001 r. Weil alone does not give this: writing Y as a set of d-th powers, the Weil bound for sum_Y chi(1 - x) xi(x) is about sqrt p, i.e. the trivial |RQ| <= 1 + O(1/r).

### 2.5 Section 4.7: JR implies the core-size S1 [P]

(25) follows from 2 1_{D_-} = 1 - s - delta_1 on Q and sum_Q s |g|^2 = r sum mu_i mu_j k(i - j). (28), the identity <mu, L mu> = a - (1 + 2S)/n, (29) (using ||L mu|| <= ||mu||), (L mu)_j <= 1/M <= 1/m, sum b_j^2 <= (2 + 4S)/n, beta <= (m(2 + 4S)/n)^{1/2}, which is about 2 sqrt c: all correct. Clipping to cap 1/m, the hypersimplex description of {0 <= nu <= 1/m, sum nu = 1}, and JR on each pair of vertices give sum nu nu k <= 1 - delta; changing one measure at a time costs at most 4 beta <= 12 sqrt c. (33): (n a - 1 - 2S)/r >= 2n/r^2 - 1/r - 2c = 1 - 1/p - 1/r - 2c. 12 sqrt c + 2c = 1.2 * 10^{-44} < delta/2. Correct.

**Correction C2 (scope).** ||mu||^2 >= 2/r means N_eff <= r/2 = M + 1/(2r): the core size of R324 (F4) and Proposition C, nothing larger; R324 defines S1(K) only for K >= 1. The law uniform on m characters already has N_eff = m <= M. The R323 near-extremal laws have N_eff/r between 2.2 and 18 (R324 Section 3 table), so none of the observed extremal laws lies in the range paid. The report says this itself (Section 5.3: "no claim ... covers N_eff > r/2"). The payment toward (G) is therefore: JR implies strip dispersion only at the core size, which by (F4) is a necessary condition of the target.

**Correction C5 (how close JR is to S1).** [P] The converse direction holds at K = 1 for law-general, kappa-free S1 in both orientations. Let R(A, B) >= 1 - eps (sigma = +1), w = 1_A + 1_B, mu = w/(2m) (a probability, ||mu||^2 >= 1/(2m) > 1/r). By (25), 2 sum_{D_-} |g|^2 = (n/(4m^2))(||w||^2 - <w, L w>) - 1, and (6) gives ||L w - w|| <= 4 sqrt(eps m), so sum_{D_-} |g|^2 <= sqrt(eps) n/m, about sqrt(eps) r. Thus "every probability mu with ||mu||^2 >= 1/r has sum_{D_-} |g|^2 >= c r" implies JR for sigma = +1 with eps of order c^2, and the reversed statement (forbidden set D_+) gives sigma = -1. So JR lies between the law-general S1 at K = 1/2 (which it implies) and at K = 1 (which implies it). It is not a restatement of U(c) and not literally of S1, but it is a two-sided, law-general version of the core-size structured statement, in the slot that row C24 of `research/claude-route-status-audit-332.md` names "an inverse theorem at the core size". The novelty of the round is the inverse method, not the target.

### 2.6 Section 4.8 [P, given equidistribution]

(35): pairs with sigma k <= 1 - 10^{-16} number at most eps m^2/10^{-16} = 10^{-24} m^2. Arc mass arccos(1 - 10^{-16})/pi, about 4.5 * 10^{-9}; the arc count converges (arc boundaries have limit measure 0). (36) by Cauchy-Schwarz with m^2/n -> 1/2. sum_t w(t)^2 = sum_t d_A(t) d_B(t) <= max(E(A), E(B)). So (38) is correct. (34) is not proved and the worker withdraws it; the paragraph between (37) and (38) is an abandoned argument and should be read as such (**correction C3**). (38) says only that the normalized energy is at least 10^5/m, which tends to 0; it excludes the Sidon-like extreme. (39) follows from Cauchy-Schwarz and (5). Field-general apart from equidistribution, which also holds at squares as the report says.

### 2.7 Section 4.9 and a sharper square family [P]

Verified: |H_0| = (r + 1)/2 = m + 1, R(A, A) = 1 - (1 + 1/r)/m, E(A) = m^3 - m^2 + m, RQ(1_Z) = (r - 2)/r. Exact at r = 31, 43, 59, 67, 101 [N].

**Addition C4.** At q = r^2 let Y = mu_{r+1} (norm one; Y is in Q since r + 1 divides n) and xi(x) = x^{(r+1)/2} its quadratic character. For x = z^{r-1} in Y \ {1}: s(x) = chi_r(N(1 - x)) = chi_r(2 - Tr x), and 2 - Tr x = -(z^r - z)^2 / N(z) with (z^r - z)^2 = nu c^2 (nu a nonsquare of F_r, c in F_r^x), so s(x) = -chi_r(-1) chi_q(z) = -chi_r(-1) xi(x). Hence RQ(xi 1_Y) = (1/r) sum_{Y \ {1}} s xi = -chi_r(-1) exactly, on r + 1 points (K = 1 + 1/r). Taking H = Y^perp, of order n/(r + 1) = (r - 1)/2 = m exactly, and A, B two cosets of H with a - b restricting to xi: R(A, B) = -chi_r(-1) exactly, |A| = |B| = m, A and B disjoint, E(A) = E(B) = m^3. This is precisely the configuration of Lemma 4 with xi nontrivial (I != J), so the real-character step of the proof is not vacuous at squares; it also shows the square failure of JR occurs in both signs (sigma = +1 for r = 3 mod 4, sigma = -1 for r = 1 mod 4; at r = 1 mod 4 the annihilator gives the other sign). The rectangle optimizer found these exact maxima unprompted at r = 31, 43, 59, 67 (sigma = +1) and 101 (sigma = -1) [N].

### 2.8 Sections 4.10, 4.11 [J]

JR does not involve D, so D -> X_4, aX_4 or an interval leaves it unchanged, as stated; the payment identity (25) does depend on the genuine mask. The quartic multiplier s' = zeta gives k' = M delta_zeta, |R'| = M/m >= 1: correct, but k' violates the entry cap |k| <= 1, so this control is weak (**C7**); the interval multiplier was not executed (any additive-interval or log-interval multiplier also loses the entry cap, by Polya-Vinogradov-size transforms). The more informative controls are the two square families above. Section 4.11's list of extra content is accurate for the proof; for the statement, see C5.

### 2.9 Sections 5.2 to 5.4 and 6 [P]

(42) is (9). (43): on C_t union C_u the deficits total at most 2 * 10^{-5} m, so rho(x) >= (2|C_t union C_u| - m - 2 * 10^{-5} m)/m, and |rho(x)| <= 10^{-5} gives |C_t union C_u|/m <= 1/2 + 1.5 * 10^{-5}. (44) is inclusion-exclusion. (46): j deficits plus the row bound give 1/2 + (j + 1) 10^{-5}/2. (45) is the energy computation of Section 4.6. All correct and field-general. The finite analogue (with actual deficits) holds with zero violations on all optimizers (Section 6).

## 3. Is the first step vacuous or already known? (check 3)

[P, C] For |R(A, B)| at this size the record gives: trivially |R| <= max|k| = 1; the ambient contraction gives |R| = (M/m)|<u_A, L u_B>| <= M/m = 1 + O(1/m). The bilinear (Parseval) bound is exactly this: R = (m^2 r)^{-1} sum_Q s phi_A conj(phi_B), |R| <= n m/(m^2 r) = M/m, so m about sqrt p / 2 is precisely the scale at which orthogonality is trivial. R341 (RNC, M1, C25) and R342 B2 concern point sets of about sqrt p points of F_p; the spatial functions phi_A are spread over Q, so neither applies to a general rectangle. Corollary F applies only to flat signed vectors, and reaches rectangles only after the extraction of Sections 4.3 to 4.5. None of these gives JR or excludes the family in (3). So Theorem R345 is not a two-line consequence and its hypothesis family is not known to be empty; it is, however, conjecturally empty (that is JR), and the theorem is an inverse statement about a hypothetical counterexample.

Numerically [N] the largest rectangle averages found are 0.4686 (p = 4001), 0.3971 (p = 9973), 0.4424 (p = 10009), far from 1, against exactly 1 at every square tested. JR is plausible at primes, with a large margin at these sizes.

## 4. Controls and filters (check 4)

- Squares: JR, (4), (5) and Corollary F all fail (Section 2.7); the failing step is Corollary F (degree above the characteristic), as required by filter 1. The first step is field-general apart from that one input (and the optional equidistribution for (38)). Passed.
- Quartic block, square dilate, interval: JR does not see D; the payment does (C7). Passed, with a weak multiplier control.
- Filter 2 (fixed complexity): sets of size m grow. Filter 3 (unrestricted small-set gap): JR is a statement on arbitrary sets of m characters, a growing family, but it is a statement about all such sets, i.e. an unrestricted bilinear bound at the square-root scale. Row A4's Fejer obstruction does not refute it (its laws have N_eff of order n/L, far above m), so filter 3 is not triggered. Filters 4 to 12: not applicable (no trace method, Stepanov scheme, clique shape, coding, endpoint measurement or completion).
- Filter 13: JR is not a restatement of U(c), of its Chebotarev or inverse forms, or of RNC. It is within a factor 2 in N_eff of a law-general core-size S1 in both directions (C5), i.e. a sharpened form of the recorded C24 obligation "an inverse theorem at the core size". Passes narrowly; Theorem R345 is not a restatement of anything on record.

## 5. Stop rule (check 5)

[P] Rule: JR45 (energy at most 0.45 m^3 on rectangles with |R| >= 1 - 10^{-40}) proved next round, else stop. Against known bounds: elementary counting gives 1; the overlap argument with the entry cap alone permits a subgroup of almost-periods of order comparable to m (the square annihilator realizes energy about 1); R341 and B2 say nothing about translation energies of character sets; Theorem R345 (R342 Corollary F after the extraction) gives 0.5002. So the rule can be neither met nor failed by those alone. Correct, unlike R340.

The 0.45 threshold: (45) and the random-subset example show the single-translate method stops at 1/2. Confirmed [N]: random 500-subsets of a subgroup of order 1000 in Z/4000 have normalized energy 0.5010 (31-subsets of order 62: 0.516; of order 80: 0.412). **Correction C6**: this example is a limit of the method, not a candidate rectangle. If A, B are random m-subsets of cosets of a subgroup S of order about 2m, R(A, B) is, heuristically, within O(m^{-1/2}) of the coset-pair average (1/r) sum_{Y_S} s xi with |Y_S| = n/|S|, about r/2, where B2 (0.995) and Corollary F (about 0.71) already apply. Measured: max |R| 0.177 at p = 4001 (|S| = 80) and 0.109 at p = 65537 (|S| = 256). So the energy band (0.45, 0.5] is populated, in the cases this example covers, by sets that R342 already excludes; the residual difficulty in JR45 is the Freiman-type structure other than subgroups (progressions and Bohr sets of characters, whose spatial transforms are Fejer-type kernels on geometric progressions of Q), for which no prime input is on record. JR45 is a well-posed statement that one round can plausibly prove or refute; meeting it would say nothing about the low-energy range.

## 6. Numerics (check 6)

Scripts (run with `/opt/homebrew/bin/python3.13 -B`, numpy, binary64; finite evidence only):

- `research/paley-345-audit-rectangles.py` (SHA-256 3ad19d426dceb8846c32a062cb430dc6d8e5732cbcac44d8ffc0bc331750ebcf): kernel k by FFT in discrete-log order; alternating top-m optimization of A and B with single-swap polishing, both signs, 300 random starts at p = 4001, 150 at p = 9973 and 10009, 60 to 100 at squares, plus structured starts (interval, subgroups, top of sigma k); overlap arrays, energies, H(0.5001), finite (9)/(46); abstract controls of Section 6.2 item 5. Seed 345, 14 s. Output (scratchpad) SHA-256 ecb9b7a57cce36c84c43095b701ebc92af5ad62109c75aa3accd7bafc689fbe8; a rerun differs only in the elapsed-time line. A second seed (7) gives the same picture (best 0.4632, 0.3971, 0.4424 at the three primes).
- `research/paley-345-audit-cosets.py` (SHA-256 49e17953b0c54aa795344d77a0463e467b7c06fb8c7fe81b9fb3aca21b5892dd): coset-pair averages (1/r) sum_Y s xi for all subgroups with |Y| <= 12 r, against Corollary F; the norm-one circle at squares; random-half-subgroup rectangles. Output SHA-256 5e8f41a01a82d9d2901f8dc23a3538d038465489fa806733db18e8a1cb17a155.

Results:

| Field | m | best sigma R, sigma = +1 | best sigma R, sigma = -1 | energies of best (E(A), E(B), E(A,B))/m^3 | max nonzero overlap | |H(0.5001)| |
|---|---|---|---|---|---|---|
| p = 4001 | 31 | 0.4686 | 0.4600 | 0.077, 0.077, 0.053 (+) | 0.13 | 1 |
| p = 9973 | 49 | 0.3893 | 0.3971 | 0.232, 0.207, 0.205 (-) | 0.76 | 9 |
| p = 10009 | 50 | 0.3854 | 0.4424 | 0.150, 0.154, 0.147 (-) | 0.46 | 1 |
| q = 31^2 | 15 | 1 (exact) | 0.6404 | 1, 1, 1 (+) | 1 | 15 |
| q = 43^2, 59^2, 67^2 | 21, 29, 33 | 1 (exact) | 0.53, 0.47, 0.54 | 1, 1, 1 (+) | 1 | m |
| q = 101^2 | 50 | 0.9802 | 1 (exact) | 1, 1, 1 (-) | 1 | 50 |

At primes the finite deficits are large (1 - sigma R between 0.53 and 0.61, against the floor 1 - m/M of 0.02), so Lemma 1's mechanism is not triggered: exterior row means reach 0.30 to 0.42 in absolute value, the overlap set H is trivial except at p = 9973, sigma = -1 (a set of 9 translations with overlaps 0.71 to 0.76, at a rectangle far from near-maximal). Finite (9) and (46) (j = 1, 2, with actual deficits): zero violations in every case; at the prime optimizers the margin is at least 0.13. Coset-pair averages at primes with |Y| <= 12 r: real characters at most 0.51 (p = 10009, |Y|/r = 5.6), all characters at most 0.90 (p = 4001, cosets of order 4, irrelevant to m-rectangles); Corollary F at p <= 10009 is above 1 for |Y|/r >= 1.5 and so vacuous there, as the R342 audit already noted. At squares the circle value is exactly -chi_r(-1) at r = 31, 43, 101, 103, and further flat real-character vectors on larger subgroups containing the circle have |RQ| = 1 exactly.

## 7. Effect on the record (check 7)

- (a) The obligation the chain names, S1 at the core size and the structured half of C24 (row C24 of `research/claude-route-status-audit-332.md`; R324 Section 2): **unchanged**. Nothing about S1 is proved; Proposition 5 is conditional on JR, and Theorem R345 is a structural statement about counterexamples to JR. No recorded obligation is smaller.
- (b) The new target JR: **reformulated**. JR (for all large primes p = 1 mod 4, all A, B in G with |A| = |B| = m = floor(n/r): |m^{-2} sum k(a - b)| <= 1 - 10^{-40}) is a new sufficient statement for the law-general, kappa-free S1 at N_eff <= r/2 (Proposition 5, proved), hence for strip dispersion at that size (R324 Proposition A). It is open. Proved partial results on JR (agent proof, one agent audit): Theorem R345 (common almost-period subgroup of order < 10^{-4} m, overlaps <= 0.5001 m outside it, energies < 0.501 m^3), conditional on R342 Corollary F with C1; and (38) (mixed energy > 10^5 m^2), conditional on Jacobi-sum equidistribution. These are partial steps on a new target, not a weakening of any recorded obligation.
- Not `new_obstruction`: the square families are expected controls, not barriers to a method.

## 8. Route judgment (check 8)

[J] The JR campaign has a clean, correct first step, but it works at the easy end. Theorem R345 and any successor such as JR45 exclude additively structured rectangles (energy a fixed fraction of m^3); the generic rectangle has normalized energy about 2/m + m/n, i.e. o(1), and for those sets JR is an unrestricted bilinear estimate for a Jacobi-sum kernel at |A||B| of order p, exactly where orthogonality is trivial (Section 3). That is the square-root barrier in bilinear form, the same barrier that blocks robust clique bounds; the plan's step 2 ("multiplicities of differences in a thin Jacobi arc") names no input that crosses it. The budget of three rounds reaches that regime at step 2 with no technique on record. JR45 is a legitimate one-round question, but its success would not change the assessment of the campaign, so it is not the right next question.

If one more round is spent on JR, the more informative question is the opposite end: a fixed loss for rectangles with E(A), E(B) <= eta m^3 for some fixed eta > 0 (or a proof that no method using only the entry cap, the near-isometry (6), equidistribution of k and R341/R342 inputs can give it, i.e. a barrier for low-energy rectangles). A refutation-oriented alternative that one round can decide: whether the law-general S1 at K = 1 fails at primes for some explicit family (finite search for probability laws with N_eff <= r and small D_- mass), which would bound how much JR can pay. Otherwise I recommend stopping the JR campaign after this round and recording JR as a sharpened core-size form of the C24 structured half with the proved high-energy exclusion.

**Supplementary draft (GPT Astra 6.2, retained-line exchange toward C18)** [P, checked].
- (1) alpha(H boxtimes H) >= n/2 + alpha(H): correct. The line L = {(x, a(x - 1))} has parameter set {x in Q : chi(x - 1) = -1} (size n/2), is independent, and the row {1} x Q has no conflict with L (first difference x - 1 nonsquare), so L union ({1} x I) is independent for I independent in H.
- New against C18? Only marginally: R204 (`research/gpt-partial-matching-gain-204.md`) already augments the same line by one word in the free column for matchings (n/2 + 1); allowing repeated coordinates turns the free column into an independent set of H, giving + alpha(H) = O(sqrt p) = o(n). It is irrelevant to C18's (1/2 + eps) n.
- Lemma (2): correct. Encoding (u, v = 1 + y/a) puts L on the diagonal; each value occurs at most alpha(H) times per slot, so greedy extraction gives k >= m/(4 alpha(H)) words with 2k distinct roots; Z_i(t) = 1 forces a conflict; Weil for at most four distinct roots gives E Z_i = 1/4 + O(p^{-1/2}) and covariances O(p^{-1/2}); Chebyshev gives #{W = 0} << p/k + sqrt p. Field-general.
- Theorem (4): correct. With >= p^{3/5} retained line words, (2) forces |E| << p^{9/10}; a single word off the free row costs p/16 + O(sqrt p) line words (the four roots 0, 1, u, v are distinct as stated; this count is already in R204 Section 4); otherwise E lies on the free row. Equality by {1} x I.
- Effect on record: none. It refutes a self-chosen exchange class whose hypothesis (retaining a growing part of one line) C18 does not impose, as the draft itself says; C18 and its candidates are unchanged. At most it could be recorded as a scoped remark under row C18.

## Judgment

The round's mathematics is sound. Theorem R345 is correct as stated, conditional on the agent-accepted R342 Corollary F, which covers the use once its one-sided bound is made two-sided by a nonsquare dilation (C1). The reduction JR => S1 at N_eff <= r/2 is correct and even law-general, but it pays only the core size, which is a necessary condition of the target and contains none of the observed near-extremal laws (C2). JR is close to the recorded C24 item "an inverse theorem at the core size": law-general S1 at K = 1 in both orientations implies it (C5). The square failure is sharper than reported: the norm-one circle with its quadratic character gives |R| = 1 exactly with disjoint A, B of size exactly m (C4). Section 4.8 proves only (38), not (34) (C3). The stop rule is sound against known bounds, but the 0.45 threshold is justified only as a method limit, and the report's own extremal example is already excluded by R342 inputs (C6). Finite evidence: best |R| at primes 0.47, 0.40, 0.44 (p = 4001, 9973, 10009); exactly 1 at every square tested. Effect: S1 at core size and the structured half of C24 unchanged; JR recorded as `reformulated`, a new open sufficient target with a proved high-energy partial step; nothing `weakened`. Route: JR45 is decidable but uninformative; the campaign's real obstacle is the low-energy range at the bilinear square-root barrier, which has no technique on record; I recommend either one round on the low-energy question or barrier, or stopping the campaign now. The Astra 6.2 draft is correct and changes nothing on record.
