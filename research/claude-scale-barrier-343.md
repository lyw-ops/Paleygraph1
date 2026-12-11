# R343 line S: can square-root-scale inputs reach U(c)?

Worker: Claude Fable subagent, round 343, line S. Date: 2026-12-11. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. Nothing here is audited.

Labels: [P] proved here in full; [C] cited (place given; hypotheses stated); [N] numerical or heuristic. Notation: p = 1 mod 4 prime, r = sqrt p, chi the quadratic character, Q the nonzero squares, n = (p-1)/2, T = [chi(x-y)/r] on F_p, T_X the block of T on a set X, D = D_+ = {chi(x) = chi(1-x) = 1}, M = T_D, u = u_X the normalized all-ones vector on X, e(X) = <u, T u>, RQ(f) = <f, T f>/||f||^2.

## 1. Verdict in ten lines

1. Class C: (i) every statement on record about the Paley sign pattern on arbitrary point sets or masks, at every size and in every Moebius chart; (ii) the recorded field-general facts about (T, D): the identities of T, ||M|| <= 1, tr M^2, the conclusions of R325 Theorems A, B, C, D.
2. Outcome: **partial, on the barrier side.** No bridging constraint exists inside C as listed. A barrier in the full sense of (a) is proved at the explicit primes p = d^4 + 1 and, as an infinite family, only under the open conjecture that d^4 + 1 is prime infinitely often.
3. [P] Model: the genuine pattern T_p with the set X_4 of nonzero fourth powers, |X_4| = (p-1)/4 = |D| + 1, in place of D. At p = d^4 + 1 the flat vector f = +1 on eighth powers, -1 on the other fourth powers satisfies T_{X_4} f = ((d^2-1)/sqrt(d^4+1)) f, so RQ(f) >= 1 - 1.1/sqrt p; every listed member of C holds, with e(X_4) in {0, -1/r} and T_{X_4} u = e u.
4. [C, second-hand, and N] At every prime p = 1 mod 4 the block T_{X_4} is a circulant with eigenvalues (cos alpha + cos beta)/2 for pairs of Jacobi angles; lambda_max(T_{X_4}) -> 1 (Katz), and it is at least 0.9994 at all 26195 such primes in [3*10^5, 10^6]. There the list holds except the two numerical bounds |e| <= 4/r and ||M u||^2 <= 1/16 + 2/r.
5. [P] At every large prime an interval of (p-5)/4 points has lambda_max >= 1 - 138/L^3, L about (1/4) log_2 p (modulated Fejer kernel on a run of residues). It satisfies (i) and the identities, but not Theorems A and C.
6. [P] The coordinator's planted candidate with independent entries has norm about 1.25 with probability 1 - O(1/p), so it violates ||M|| <= 1. A flat near-eigenvector forces rigid signed row sums.
7. [P] Part 3: the mask bound 0.88 s^3 is weaker than the field-general bound sqrt(p) s^2 once s > 1.14 sqrt p, and cannot exclude an eigenvalue 1 once s > 1.05 sqrt p. At density scale the Wronskian family gives only RQ^2 <= 1 - 2/n + 4/p for flat vectors.
8. Consequence: square-root-scale inputs together with the listed facts cannot prove U(c), nor even 1 - lambda_max(M) > 1.1/sqrt p. A proof needs a fact about D that fails for X_4. The unlisted field-general facts that separate them (row-sum variance 1/16, fourth trace 7/64 against 9/64, the character test) all hold at squares.
9. Open lemma: sqrt(p) (1 - lambda_max(M_p)) -> infinity. It is weaker than U(c), false at squares (3/r) and false in the model (about 1/r), and no input on record gives any rate.
10. Not reached: a barrier for the class enlarged by all field-general facts about D; a bridging inequality. The exact failing step is the cross term in section 7.2.

## 2. The class C and the stop rule

### 2.1 The class

C(i), prime-specific. Every inequality on record that holds for the pattern chi(x - y) on F_p for all point sets, weights or masks, after any Moebius change of chart:

- R341 Theorem W and Corollaries M, R, RNC, S (`research/claude-weighted-stepanov-341.md`, sections 4.1 to 4.7); the Redei minor (1) and (1') (`research/gpt-direction-theorems-341.md`, section 4.1, with correction D1 of its audit).
- R342 line B2 (`research/gpt-weighted-redei-342.md`): sign balance (1) for |V| >= t = floor(0.99 r), the signed triangle bound (2), the mask form (3), the operator bound (4): ||T_A|| <= 199/200 for |A| <= 1.03 r.
- R342 line A2 (`research/claude-weighted-wronskian-342.md`): Lemma E, Theorem W^s, Corollary F, Proposition J.

I enlarge (i) to **all sizes**: Theorems W and W^s are stated for every |Y| = n with rho + kappa = n - 2, rho <= d - 1, d + kappa <= p - 1, so for n up to p - 1; (1) and (2) hold for every |V| >= t. Section 4.1 says what they give above the square-root scale. The models of sections 4.4 to 4.7 use the field F_p itself, so they satisfy every member of (i), including members not yet found.

C(ii), field-general facts about the pair (T, X) with X = D, as listed in the brief:

1. T is symmetric with zero diagonal and entries +-1/r, and T^2 = I - J/p.
2. ||T_X|| <= 1.
3. tr T_X^2 = |X| (|X| - 1)/p (R325 Proposition E (a)). This is the only exact trace of M on record; see 2.3.
4. Theorem A, conclusion: <f, T f> <= ||f||^2 - (3/2) s^2/p for real f on X, s the sum of f.
5. Theorem B, conclusions: mu <= lambda_0 <= lambda_1 and 1 - lambda_1 >= (1 - mu)/(1 + 4a), a = (8/3) p/(p-5), mu the top eigenvalue on the orthogonal complement of u.
6. Theorem C: |e| <= 4/r, ||T_X u||^2 <= 1/16 + 2/r, m^2 <= 1/16 + 2/r, and the conclusion lambda_1 <= (e + mu + sqrt((mu - e)^2 + 4 m^2))/2.
7. Theorem D: -1 < lambda_min(T_X), lambda_max(T_X) < 1.

Added by me, and satisfied by the main model: 8. Fourier uniformity, |sum_{x in X} e(-a x/p)| <= r + 1 for a != 0. 9. One anchor: X lies in the neighbourhood of 0, so (T f)(0) = s/r.

Not in the class (D-specific facts on record or derivable that the brief did not list): X is the common neighbourhood of two points; Lemma C2 (row sums (a_x - 6)/4); the two-sided form ||M u||^2 = 1/16 + O(1/r), which follows from Lemma C2, (E1), (E2) but is not stated in R325; the symmetry of D under x -> 1 - x; any trace of degree above 2.

### 2.2 The stop rule, checked against known bounds

Rule. Stop with (a) when a pair (pattern, X), |X| = p/4 + O(1), is exhibited for which every member of C is verified and some unit vector h on X has sup |h|^2 <= 2/|X| and RQ(h) >= 1 - o(1). Stop with (b) when an inequality is proved that bounds RQ(h) by 1 - c(Lambda) for every unit h on D with sup |h|^2 <= Lambda/|D|.

What known bounds give for the quantity sup {RQ(h) : h unit on D, sup |h|^2 <= Lambda/|D|}:

- ||M|| <= 1 gives 1. Theorem D gives < 1 with no rate.
- Theorem A gives nothing for h of sum zero, and Theorem B says the sum-zero case is the whole problem.
- Line B2 gives 199/200 only for vectors within l2 distance 10^-3 of a vector on 1.03 r coordinates (`research/gpt-weighted-redei-342.md`, section 5). A vector with sup |h|^2 <= Lambda/|D| has mass at most 4.2 Lambda/r on any 1.03 r coordinates.
- Corollary F is at least 1 once n > 0.329 p^(2/3) (7K/r > 1/(4K^2)). The best consequence of Theorem W^s at n = p/4 that I can derive is 1 - (2 - o(1))/p, for flat vectors only (section 4.1).

None gives 1 - c, and none gives a lower bound near 1, so the rule cannot be met by these tools alone.

### 2.3 Where the brief and the sources disagree

- The brief says the mask bound |H(h)| <= 0.88 s^3 + O(p) holds for every mass above sqrt p. The source states (3) only for 0.995 r <= s <= 1.03 r. The source's proof does give the wider range (section 4.8 (a)).
- The brief speaks of "the exact low traces of M" and "the exact third trace". Only tr M^2 is exact on record. I found no formula for tr M^3 or tr M^4 in R325 or in the R341 and R342 notes.
- The brief calls Theorem C "conditional on Kunisky's Conjecture 1.9". In the source, Theorem C is proved modulo the cited inputs (E1), (E2); the conjecture enters only its last sentence.

## 3. Literature

- [C] Jacobi and Gauss sums: K. Ireland and M. Rosen, A Classical Introduction to Modern Number Theory, 2nd ed., chapter 8: |g(psi)| = sqrt p for nontrivial psi (Proposition 8.2.2); J(psi_1, psi_2) = g(psi_1) g(psi_2)/g(psi_1 psi_2) when psi_1, psi_2, psi_1 psi_2 are nontrivial, hence |J| = sqrt p (section 3, Theorem 1 and its Corollary). Used in Lemma Q (e), (f). Quoted from memory of a standard text; the statements are classical.
- [C] The evaluations J = c + e sqrt(-2) at order 8 and J = a + b i at order 4 are classical (B. Berndt, R. Evans, K. Williams, Gauss and Jacobi Sums, Wiley 1998, chapter 3). I did not read the book; section 4.3 proves what is used, including the sign c = 3 mod 4.
- [C] D. Kunisky, Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs, arXiv:2303.16475. Read through a text rendering of the arXiv page, not line by line. Section 5 treats the degree 1 localization as a circulant on the multiplicative group whose eigenvalues are "Jacobi sums restricted to summing over quadratic residues"; this is Lemma Q (a) below. Theorem 1.18 proves his conjectures only at degree 1; at degree 2 (the set D) they are open. His Theorem 3.9 quotes N. Katz, Gauss Sums, Kloosterman Sums, and Monodromy Groups, Annals of Math. Studies 116 (1988), Theorem 9.6 as reported by the rendering: for distinct characters phi_1, ..., phi_k and integers m_i not all zero, the sum over psi outside {conj phi_i} of prod (g(phi_i psi)/sqrt p)^(m_i) has modulus at most (sum |m_i|) sqrt p + 2k. Used only in Theorem 3. Second-hand: neither the theorem number nor the exact hypotheses were checked in Katz's book.
- [C] N. Katz and Z. Zheng, On the uniform distribution of Gauss sums and Jacobi sums, Progress in Math. 139 (1996), 537 to 558: equidistribution of Jacobi sums when both characters vary. Not used; Kunisky's Remark 5.1 notes it does not cover one character fixed.
- [C] Weil's bound in the form of R. Lidl and H. Niederreiter, Finite Fields, Theorem 5.41: for psi of order m > 1 and f not an m-th power with d distinct roots, |sum_x psi(f(x))| <= (d - 1) sqrt q. Used in Theorem 4. Weil's bound 2 sqrt p for Kloosterman sums is used in Remark 4.9.1. Both quoted from memory.
- [C] Efron-Stein inequality: S. Boucheron, G. Lugosi, P. Massart, Concentration Inequalities, Oxford 2013, Theorem 3.1. Used in Proposition P.
- [C] Primes d^4 + 1: OEIS A000068 lists d = 1, 2, 4, 6, 16, 20, 24, 28, 34, 46, 48, 54, 56, 74, 80, ... (checked on the public page; my own list agrees). Infinitude is the Bunyakovsky conjecture for x^4 + 1, open.
- [C, from memory, not checked at source] W. Bridges and R. Mena, Rational circulants with rational spectra and cyclic strongly regular graphs, Ars Combin. 8 (1979); S. L. Ma, Partial difference sets, Discrete Math. 52 (1984): a nontrivial strongly regular circulant on p points is the Paley graph. A web search confirmed the statement and the attribution, not the page data. Consequence: a barrier of the kind the coordinator proposed (a different pattern with T^2 = I - J/p) cannot be translation-invariant, and I know no construction of non-Paley symmetric conference matrices of order p + 1 for an infinite family of primes p. So the "other pattern" route to a barrier would need new conference matrices. This is why the models below keep the pattern and change the set.
- [C, from memory, not checked] G. Harman and P. Lewis, Gaussian primes in narrow sectors, Mathematika 48 (2001): infinitely many primes p = a^2 + b^2 with a < p^0.119. Not used in a proof; quoted in Remark 4.6.2.
- Not found: a published statement that the block of the Paley matrix on the quartic residues has norm near 1, or any published gap for the block on D. This is not a priority claim.

## 4. Statements and proofs

### 4.1 What "square-root scale" means for the members of C(i)

**Lemma S1 [P].** Let Sigma be any symmetric matrix with zero diagonal and entries +-1 off the diagonal, and t >= 2. If |sum_{x,y in V} Sigma_xy| <= beta t (t-1) for every set V of t indices, then the same holds with v (v-1) for every V of size v >= t.

*Proof.* Average over a uniform t-subset of V: every ordered pair of distinct points is included with probability t(t-1)/(v(v-1)). QED

This is how the source proves (1) for v > t (`research/gpt-weighted-redei-342.md`, section 4.1, last lines of the proof), and (2) is (1) applied in each anchor chart to v - 1 points. So (1), (2), (3) at sizes above t are consequences of the size-t statements for any pattern whatever. "Square-root scale" for line B2 means exactly: the information is carried by sets of t = floor(0.99 r) points. At density scale the bounds are far from the truth: for V = D, (1) gives 0.88 |D|^2 while |sum_{x,y in D} chi(x-y)| = r |D| |e| <= 4 |D| (R325 Theorem C).

**Lemma S2 [P, from Theorem W^s as cited].** Let p be an odd prime, Y a set of n points, 4 <= n <= p - 1, s a sign vector on Y, g_x = sum_{y in Y, y != x} s_y chi(x - y). If n is even,

    sum_{x in Y, s_x g_x > 0} (g_x^2 - 1) <= (n - 2)(p + 3),   hence   RQ(s 1_Y)^2 <= 1 - 2/n + 4/p.

If n is odd, sum_{x in Y, s_x g_x > 0} g_x^2 <= (n - 1)(p + 1), hence RQ(s 1_Y)^2 <= 1 - 1/n + 1/p.

*Proof.* Apply Theorem W^s (`research/claude-weighted-wronskian-342.md`, section 4.2) with d = (p-1)/2, X = Y, and for n even rho = n/2 - 2, kappa = n/2. The hypotheses rho + kappa = n - 2, rho <= d - 1, d + kappa <= p - 1 hold for n <= p - 1. For x in Y, delta_x = (n - 1 - s_x g_x)/2, tau_x = 0, r_x = max(0, (s_x g_x - 1)/2), and kappa - rho - 1 + r_x = 1 + r_x. Since s_x g_x is odd, the summand r_x (1 + r_x) is (g_x^2 - 1)/4 when s_x g_x > 0 and 0 otherwise. The right side is (rho + 1)(d + kappa - rho) = (n/2 - 1)((p-1)/2 + 2). For the Rayleigh quotient, r n RQ = sum_x s_x g_x <= sum_{s_x g_x > 0} |g_x| <= (n ((n-2)(p+3) + n))^(1/2) by Cauchy-Schwarz, so RQ^2 <= (1 - 2/n)(1 + 3/p) + 1/p. For n odd take rho = (n-3)/2, kappa = (n-1)/2: r_x = max(0, s_x g_x/2), the summand is g_x^2/4 and the right side is ((n-1)/2)((p+1)/2). QED

[N, exact] `models-check.py s2check`: no violation among all 791752 signed subsets of F_13 with 4 <= n <= 12 (equality in 2743 cases, so the inequality is tight there), nor in 44000 random signed sets at p = 29, 101, 257.

Reading. The field-general identity T^2 = I - J/p gives sum_{x in F_p} g_x^2 = p n - (sum s)^2, so RQ^2 <= 1 - (sum s)^2/(p n). Lemma S2 improves this by 2/n. Optimizing rho instead of taking it balanced gives Corollary F, a gap of order p/(8 n^2). So the Wronskian family is valid at every size, but the gap it gives decays like p/n^2: constant at n = K r, of order 1/p at n = p/4. This is the precise sense in which it is a square-root-scale input. The model of Theorem 2 has n = (p-1)/4 and RQ^2 = 1 - 2 d^2/p, about 1 - 2/r, which is consistent with Lemma S2, as it must be.

### 4.2 The planted candidate with independent entries violates ||M|| <= 1

**Proposition P [P].** Let n >= 10, p = 4n + 1 (primality plays no role), s a sign vector on n points, and let eps_xy = eps_yx, x < y, be independent signs with P(eps_xy = 1) = 1/2 + 2 s_x s_y/r. Put B = [eps_xy/r] with zero diagonal. Then E ||B s||^2/n = 16 (n-1)^2/p^2 + (n-1)(1 - 16/p)/p = 5/4 - O(1/p), and P(||B|| <= 1) <= 300/n for large n.

*Proof.* (B s)_x = g_x/r with g_x = sum_{y != x} eps_xy s_y, a sum of n - 1 independent signs, and eps_xy s_y has mean 4 s_x/r. So E g_x = 4 s_x (n-1)/r, Var g_x = (n-1)(1 - 16/p), and E g_x^2 = 16 (n-1)^2/p + (n-1)(1 - 16/p) <= 5n. This gives the expectation of Z/(p n), Z = sum_x g_x^2. Replacing one eps_xy by an independent copy changes g_x and g_y by at most 2 each and no other g, so it changes Z by at most 4 |g_x| + 4 |g_y| + 8, whose square has expectation at most 3 (16 * 5n + 16 * 5n + 64) <= 500 n. By the Efron-Stein inequality [C], Var Z <= (1/2)(n(n-1)/2)(500 n) <= 125 n^3. Now ||B|| <= 1 implies Z <= p n, while E Z - p n = n^2 (1 - o(1)). Chebyshev gives P(Z <= p n) <= 125 n^3/(n^4 (1 - o(1))). QED

[N] `paley-343-scale-models-check.py planted 2500 5`: lambda_max = 1.261, 1.245, 1.240, 1.242, 1.269; second eigenvalue 0.991 to 0.996; ||B s||^2/n = 1.22 to 1.30 against the predicted 1.2485. The noise alone already has norm about 2 sqrt(n/p) = 1, and the planted direction sits at the outlier value theta + 1/(4 theta) = 5/4 for theta = 1.

**Proposition R (rigidity) [P].** Let B be a real symmetric matrix with ||B|| <= 1, entries eps_xy/r off the diagonal, and s a sign vector on its n indices with RQ(s) >= 1 - eps. Then sum_x (g_x - r s_x)^2 <= 2 eps n p, where g_x = sum_y eps_xy s_y.

*Proof.* ||B s - s||^2 = ||B s||^2 - 2 <s, B s> + n <= 2 eps n, and (B s - s)_x = (g_x - r s_x)/r. QED

So a flat near-eigenvector needs signed row sums s_x g_x equal to r up to a root mean square error sqrt(2 eps p), while independent entries give fluctuations sqrt(n) = r/2. A barrier pattern must therefore be rigid in this sense. The model of Theorem 2 is: there s_x g_x = d^2 - 1 for every x.

Square control: Propositions P and R do not involve the field.

### 4.3 The multiplicative diagonalization, and Theorem A with one anchor

Put w(u) = chi(1 - u) for u in Q, so w(1) = 0. For x, y in Q, chi(x - y) = chi(x) chi(1 - y/x) = w(y/x), and w(1/u) = chi(u) chi(u - 1) = w(u).

**Lemma Q [P; (e), (f) use the cited facts on Jacobi sums].** Let q = 1 mod 4 be an odd prime power, T, Q, n, w as above.

(a) For every character psi of the group Q, T_Q psi = Lambda(psi) psi with Lambda(psi) = r^-1 sum_{u in Q} w(u) psi(u), and Lambda(psi) is real, Lambda(conj psi) = Lambda(psi), |Lambda(psi)| <= 1.

(b) Lambda(1) = -1/r.

(c) For every real f supported on Q with sum s: <f, T f> <= ||f||^2 - (1 + 1/r) s^2/n and <f, -T f> <= ||f||^2 - (1 - 1/r) s^2/n. The first is an equality for f = 1_Q.

(d) Consequently the conclusion of R325 Theorem A holds on every subset of Q with the constant 2 (1 + 1/r) q/(q-1) > 2 in place of 3/2. For -T on a subset of Q, and so for T on a subset of the nonsquares, it holds with the constant 2 (1 - 1/r) q/(q-1), which is at least 3/2 for q >= 17.

(e) If theta is a character of F_q^* with theta^2 != 1, then Lambda(theta|_Q) = Re J(chi, theta)/r, where J(chi, theta) = sum_u chi(1 - u) theta(u).

(f) Let q = p = 1 mod 4 be prime, g a primitive root, and N_k = sum over u with ind_g(u) = k mod 4 of chi(1 - u). Then N_0 + N_2 = -1, N_3 = -N_1, and (2 N_0 + 1)^2 + 4 N_1^2 = p. If p = 1 mod 8 and N'_k is the same sum over ind_g(u) = k mod 8, then c = N'_0 - N'_4 and e = N'_1 + N'_3 satisfy c^2 + 2 e^2 = p, and c = 3 mod 4.

*Proof.* (a) (T_Q psi)(x) = r^-1 sum_{y in Q} w(y/x) psi(y) = psi(x) r^-1 sum_{u in Q} w(u) psi(u), with y = x u. The complex conjugate of Lambda(psi) is r^-1 sum_u w(u) psi(1/u) = Lambda(psi) by w(1/u) = w(u); the same substitution gives Lambda(conj psi) = Lambda(psi). The characters are an orthogonal basis of the functions on Q, so the Lambda(psi) are the eigenvalues of T_Q, a compression of T, and ||T|| <= 1 because T^2 = I - J/q.

(b) sum_{u in Q} chi(1-u) = (1/2) sum_{u != 0} (1 + chi(u)) chi(1-u) = (1/2)((0 - 1) + sum_u chi(u - u^2)) = (1/2)(-1 - 1) = -1, using sum_u chi(a u^2 + b u + c) = -chi(a) for nonzero discriminant.

(c) Write f = (s/n) 1_Q + f' with f' orthogonal to 1_Q. By (a), (b) the vector 1_Q is an eigenvector of the symmetric matrix T_Q, so <f, T f> = (s/n)^2 n (-1/r) + <f', T_Q f'> <= -s^2/(n r) + ||f'||^2 and ||f'||^2 = ||f||^2 - s^2/n. For -T the first term changes sign.

(d) n = (q-1)/2. For 2 (1 - 1/r) q/(q-1) >= 3/2 it suffices that 1 - 1/r >= 3/4.

(e) sum_{u in Q} chi(1-u) theta(u) = (1/2)(J(chi, theta) + J(chi, chi theta)). The characters chi, theta, chi theta are nontrivial, so [C] J(chi, theta) = g(chi) g(theta)/g(chi theta), J(chi, chi theta) = g(chi) g(chi theta)/g(theta), their product is g(chi)^2 = chi(-1) q = q, and |J(chi, theta)|^2 = q. Hence J(chi, chi theta) is the complex conjugate of J(chi, theta).

(f) The classes with k even make up Q, so N_0 + N_2 = -1 by (b). The map u -> 1/u sends class k to class -k and multiplies chi(1 - u) by chi(u) = (-1)^k; so N_{-k} = (-1)^k N_k, and likewise N'_{-k} = (-1)^k N'_k. Let theta_4(g) = i. Then J(chi, theta_4) = sum_k N_k i^k = (N_0 - N_2) + i (N_1 - N_3) = (2 N_0 + 1) + 2 i N_1, and |J|^2 = p [C]. For p = 1 mod 8 let theta_8(g) = zeta = exp(2 pi i/8). Then J(chi, theta_8) = sum_k N'_k zeta^k. The terms k = 2, 6 give N'_2 (zeta^2 + zeta^6) = 0; k = 1, 7 give N'_1 (zeta - conj zeta) = i sqrt 2 N'_1; k = 3, 5 give N'_3 (zeta^3 - conj zeta^3) = i sqrt 2 N'_3. So J(chi, theta_8) = c + i sqrt 2 e and c^2 + 2 e^2 = p. For the congruence, c = sum_{u in X_4} w(u) f(u) with f = +1 on class 0 and -1 on class 4 mod 8. The involution u -> 1/u of X_4 preserves w and f. Its fixed points are u = 1, where w = 0, and u = -1, where w(-1) = chi(2) = 1 and f(-1) = (-1)^((p-1)/8). The other (p-1)/4 - 2 points form pairs, each contributing +-2. Hence c = (-1)^((p-1)/8) + (p-1)/4 - 2 mod 4, which is 3 in both cases of the parity of (p-1)/8. QED

Remarks. (i) Lemma Q (a) is in Kunisky's Section 5 in other notation. (c), (d) and the use of (f) below are, as far as I know, not on record in this project. (ii) Lemma Q (c) improves R325 Theorem A on D itself, and its proof uses only the anchor 0. So Theorem A carries no information about the second anchor. (iii) [N] `models-check.py qsharp 101 257 1009 4001`: the least eigenvalue of I - T - kappa J/p on Q with kappa = 2(1 + 1/r) p/(p-1) is 0 to within 2*10^-15, as (c) says.

Square control: Lemma Q (a) to (e) hold on every F_q. They are not steps toward U(c).

### 4.4 Theorem 1: the block on the fourth powers

Let p = 1 mod 4 be prime, g a primitive root, X_4 = {g^(4j)} the group of nonzero fourth powers, |X_4| = (p-1)/4, and theta the character of F_p^* with theta(g) = i, so that theta = +-1 on Q and X_4 = {x in Q : theta(x) = 1}.

**Theorem 1 [P].** (a) For every character xi of the group X_4, T_{X_4} xi = lambda(xi) xi with lambda(xi) = r^-1 sum_{u in X_4} w(u) xi(u), real, and lambda(conj xi) = lambda(xi). If psi is a character of Q extending xi, lambda(xi) = (Lambda(psi) + Lambda(psi theta))/2.

(b) Every row sum of [chi(x-y)] on X_4 equals rho = N_0, and |2 rho + 1| = a where p = a^2 + b^2 with a odd. So T_{X_4} u = (rho/r) u, e(X_4) = rho/r, ||T_{X_4} u||^2 = rho^2/p, and m = 0 in the notation of R325 Lemma C1.

(c) The pair (T_p, X_4) satisfies every member of C(i), and members 1, 2, 3, 4, 5, 7, 8, 9 of C(ii), and the conclusion of Theorem C in member 6. The two numerical bounds of member 6 read |rho| <= 4 and rho^2 <= p/16 + 2 r. They hold when |rho| <= 4.

*Proof.* (a) As in Lemma Q (a) with the group X_4, which is closed under u -> 1/u. On Q, 1_{X_4} = (1 + theta)/2, so r lambda(xi) = sum_{u in Q} w(u) psi(u)(1 + theta(u))/2. (b) The row sum at x is sum_{u in X_4} w(u), the sum over the class 0 mod 4; apply Lemma Q (f). An exact eigenvector u gives <w', T u> = 0 for w' orthogonal to u. (c) C(i): the field is F_p. Members 1, 2, 3, 7 hold for every set of at most (p+1)/2 points. Member 4 is Lemma Q (d), since X_4 lies in Q. Member 5: the first line is linear algebra for any set. For the second, u is an eigenvector, so lambda_1 = max(rho/r, mu); if lambda_1 = mu the inequality is trivial, and otherwise 1 - rho/r >= 1/2 (because 2 rho + 1 <= r) while (1 - mu)/(1 + 4a) <= 2/11.6. Member 6: R325 Lemma C1 is linear algebra valid for every real symmetric matrix and unit vector u; with m = 0 it reads lambda_1 = max(e, mu). Member 8: sum_{x in X_4} e(-a x/p) = (1/4)(-1 + sum_{j=1,2,3} conj(theta^j)(-a) g(theta^j)) has modulus at most (3 r + 1)/4. Member 9: X_4 lies in Q. QED

Where (T_p, X_4) differs from (T_p, D): X_4 is not a common neighbourhood of two points; |X_4| = |D| + 1 (removing one point changes RQ(f) by a factor 1 - 1/(|X_4| - 1) and the row sums by 1); T_{X_4} is a circulant; its row sums are constant, so ||T u||^2 = rho^2/p instead of 1/16 + O(1/r); its fourth moment per point is about 9/64 instead of about 7/64 (section 4.9).

### 4.5 Theorem 2: the explicit primes p = d^4 + 1

**Theorem 2 [P, with the uniqueness of p = x^2 + y^2 and of p = x^2 + 2 y^2 cited as classical].** Let d be even and p = d^4 + 1 prime. Let f = +1 on the eighth powers and -1 on the other fourth powers. Then

    T_{X_4} f = lambda f,   lambda = (d^2 - 1)/sqrt(d^4 + 1) >= 1 - 1.1/sqrt p   (d >= 4),

and rho is 0 or -1. So (T_p, X_4) satisfies **every** member of C as listed in 2.1, with |e| <= 1/r, ||T u||^2 <= 1/p, m = 0, and carries the flat real vector f/|X_4|^(1/2) with Rayleigh quotient lambda.

*Proof.* p = 1 mod 8, so the eighth powers have index 2 in X_4 and f is a character of the group X_4. By Theorem 1 (a), lambda = c/r with c = sum_{u in X_4} w(u) f(u) = N'_0 - N'_4. By Lemma Q (f), c^2 + 2 e^2 = p and c = 3 mod 4. Since p = (d^2 - 1)^2 + 2 d^2 and the representation of a prime as x^2 + 2 y^2 is unique up to signs [C: Z[sqrt(-2)] is a unique factorization domain with units +-1], |c| = d^2 - 1; and d^2 - 1 = 3 mod 4, so c = d^2 - 1. Since p = 1 + (d^2)^2 and the representation as a sum of two squares is unique [C], a = 1 and 2 rho + 1 = +-1. Finally sqrt(d^4 + 1) <= d^2 + 1/(2 d^2), so lambda >= 1 - (1 + 1/(2 d^2))/d^2 and d^2 = sqrt(p - 1). The members of C: Theorem 1 (c) with |rho| <= 1. QED

[N, exact where marked] `paley-343-scale-quartic-check.py`:

| p | d | c (exact) | rho (exact) | S f = c f (exact) | lambda = c/r | lambda_max(T_{X_4}) | lambda_max(M) | (1 - lambda) r |
|---|---|---|---|---|---|---|---|---|
| 257 | 4 | 15 | -1 | true | 0.93567 | 0.93567 | 0.72966 | 1.031 |
| 1297 | 6 | 35 | -1 | true | 0.97185 | 0.98865 | 0.82859 | 1.014 |
| 65537 | 16 | 255 | -1 | true | 0.99609 | 0.99983 | 0.86333 | 1.002 |

At 65537 the eigen-equation and the row sums were checked on the full 16384 x 16384 integer matrix; the eigenvalues of T_{X_4} and M there are Lanczos values on a binary32 copy. Mode `fermat 2000` lists the 204 even d <= 2000 with d^4 + 1 prime (p up to 1.58 * 10^13) and checks (d^2 - 1)^2 + 2 d^2 = p in integers; lambda = 0.99999975 at d = 1994 (for d > 16 the eigen-equation is covered by the proof, not by a matrix check). Mode `jacobi 10000` checks c^2 + 2 e^2 = p, c = 3 mod 4 and |2 rho + 1| = a at all 295 primes p = 1 mod 8 below 10^4: no failure.

The family is infinite only if d^4 + 1 is prime infinitely often, which is open.

### 4.6 Theorem 3: every prime p = 1 mod 4

**Theorem 3 [C, second-hand: Katz as quoted in Kunisky's Theorem 3.9; see section 3].** For all sufficiently large primes p = 1 mod 4 there is a character xi of X_4 with lambda(xi) >= 1 - 10 p^(-1/8). So lambda_max(T_{X_4}) -> 1, with eigenvectors of constant modulus; the real and imaginary parts of xi are real eigenvectors with sup^2 at most 2/|X_4| times their squared norm when xi^2 != 1.

*Proof.* Let gamma(phi) = g(phi)/r. For psi outside E = {1, chi, theta, conj theta}, Lemma Q (e) and its proof give Lambda(psi|_Q) = Re z_1, Lambda((psi theta)|_Q) = Re z_2 with z_1 = gamma(psi)/gamma(chi psi), z_2 = gamma(theta psi)/gamma(conj(theta) psi), using g(chi) = r and chi theta = conj theta. For integers (a, b) != (0, 0), z_1^a z_2^b is a monomial in the four normalized Gauss sums at psi, chi psi, theta psi, conj(theta) psi with exponents (a, -a, b, -b), so by the cited bound |sum_{psi not in E} z_1^a z_2^b| <= (2|a| + 2|b|) r + 8. Let F_m be the Fejer kernel of degree m - 1 and h = F_m(alpha) F_m(beta)/m^2 at z_1 = e^(i alpha), z_2 = e^(i beta): h >= 0, its Fourier coefficients are nonnegative with sum 1, the constant one is 1/m^2, and the constant coefficient of h (cos alpha + cos beta)/2 is (1 - 1/m)/m^2. With N = p - 5 terms, A = sum h <= N/m^2 + 4 m r + 8 and B = sum h (cos alpha + cos beta)/2 >= N (1 - 1/m)/m^2 - 4 m r - 8. Some psi has (Re z_1 + Re z_2)/2 >= B/A >= 1 - 1/m - 2 m^2 (4 m r + 8)/N. Take m the least integer above p^(1/8). By Theorem 1 (a) the left side is lambda(psi|_{X_4}). QED

[N] `models-check.py circ 13 1000000` (kernel and row sums exact, spectrum by FFT in binary64), all 39174 primes p = 1 mod 4 up to 10^6:

| range of p | primes | min lambda_max(T_{X_4}) | median | median (1 - lambda_max) p | mean fourth moment |
|---|---|---|---|---|---|
| 1000 to 3000 | 131 | 0.93389 (p = 1289) | 0.99005 | 18.6 | 0.14002 |
| 3000 to 10^4 | 398 | 0.96572 (p = 3089) | 0.99696 | 20.2 | 0.14034 |
| 10^4 to 3*10^4 | 1002 | 0.98501 | 0.99912 | 16.7 | 0.14055 |
| 3*10^4 to 10^5 | 3172 | 0.99418 | 0.99972 | 17.6 | 0.14060 |
| 10^5 to 3*10^5 | 8197 | 0.99730 | 0.99991 | 17.4 | 0.14062 |
| 3*10^5 to 10^6 | 26195 | 0.99941 | 0.99997 | 17.5 | 0.14062 |

So in practice 1 - lambda_max(T_{X_4}) is about 17/p, and the fourth moment converges to 9/64 = 0.140625, the value for (cos alpha + cos beta)/2 with independent uniform angles.

Remark 4.6.1 (all constants at once, more primes) [N]. Mode `landau 3000000`: there are 789 primes p <= 3 * 10^6 with |rho| <= 4 (they are of the form a^2 + b^2 with a <= 9). For these the whole list of 2.1 holds literally, by Theorem 1 (c). Among the 290 of them above 10^6 the least lambda_max(T_{X_4}) is 0.99990; among the 46 in [10^3, 10^4] it is 0.95765; among the 121 in [10^4, 10^5] it is 0.99073.

Remark 4.6.2. For a general prime, e(X_4) = rho/r can be as large as 1/2 in modulus. Then the literal bound |e| <= 4/r of Theorem C fails, although its conclusion holds with m = 0. Primes with |rho| <= 4 are of Landau type (b^2 + 1, b^2 + 9, ...), and their infinitude is open. Unconditionally one has e(X_4) -> 0 along the primes of Harman and Lewis [C, not checked].

### 4.7 Theorem 4: intervals, at every large prime

**Theorem 4 [P; the existence of the run uses Weil's bound, cited].** Let p = 1 mod 4 be prime, L >= 6, and b in F_p with b + j in Q for all |j| <= L - 1. Let X be a set containing an interval {x_0 - R, ..., x_0 + R} with R >= p/9; for example any interval of (p-5)/4 consecutive points when p >= 117. Put g(x) = sum_{|j| < L} (1 - |j|/L) e((b + j)(x - x_0)/p) and h = g 1_X. Then T g = g on F_p,

    RQ(h) >= 1 - 138/L^3,     sup |h|^2 <= (2.25 L/p) ||h||^2.

Such b exists when 2^(2L-1) (2L - 1) < sqrt p, so L can be taken at least (1/4) log_2 p - (1/2) log_2 log_2 p - 1, and lambda_max(T_X) >= 1 - O((log p)^-3).

*Proof.* T e_a = chi(a) e_a (R325 section 5), so T g = g. |g(x)| = F_L(x - x_0) with F_L(x) = L^-1 (sin(pi L x/p)/sin(pi x/p))^2. By Parseval ||g||^2 = p sum_{|j|<L} (1 - |j|/L)^2 = p (2 L^2 + 1)/(3L) >= 2 p L/3. For R < |x| <= p/2, F_L(x) <= L^-1 (p/(2|x|))^2, so the mass of g outside X is at most (p^4/(16 L^2)) * 2 sum_{x > R} x^-4 <= p^4/(24 L^2 R^3). Hence the fraction tau of the mass outside X is at most p^3/(16 L^3 R^3) <= 46/L^3 < 1/3. Let k = g - h. Then <h, T h> = <g, T g> - 2 Re <k, T g> + <k, T k> >= ||g||^2 - 2 ||k||^2 - ||k||^2, because T g = g, <k, g> = ||k||^2 and ||T|| <= 1. With ||h||^2 = ||g||^2 - ||k||^2 this gives RQ(h) >= (1 - 3 tau)/(1 - tau) >= 1 - 3 tau. Also |h| <= L and ||h||^2 >= (2/3)(2 p L/3). For the run: the number of b with b + j in Q for |j| < L is at least p/2^m - (m - 1) sqrt p - m/2 with m = 2L - 1, by expanding prod (1 + chi(b + j))/2 and applying Weil's bound [C] to each product of at least two distinct linear factors. T is real symmetric, so a complex h bounds lambda_max(T_X) from below. QED

**Proposition 4.7.1 [P].** For X an interval of N = (p-5)/4 points, e(X) >= 8/pi^2 - 3/4 - 10.3/p > 0.05 for p >= 1000. So the bound |e| <= 4/r of Theorem C fails for p > 6400.

*Proof.* By (5.1) of R325, e(X) = (p N)^-1 sum_{a != 0} chi(a) |1_X^(a)|^2, and sum_{a != 0} |1_X^(a)|^2 = p N - N^2. Since chi(1) = chi(-1) = 1, e(X) >= (p N)^-1 (4 |1_X^(1)|^2 - p N + N^2), and |1_X^(1)| = sin(pi N/p)/sin(pi/p) >= (p/pi)(2^(-1/2) - 3.93/p). QED

[N] `models-check.py interval ...` (binary64), X = (p-5)/4 consecutive points:

| p | lambda_max(T_X) | longest residue run | RQ of the truncated Fejer vector | proved bound 1 - 3 tau | e(X) | Theorem A conclusion on X |
|---|---|---|---|---|---|---|
| 1009 | 0.999981 | 10 | 0.99490 | 0.9488 | 0.712 | fails (-0.114) |
| 2689 | 1.000000 | 12 | 0.99907 | 0.9822 | 0.722 | fails (-0.118) |
| 4001 | 0.999523 | 11 | 0.99689 | 0.9822 | 0.579 | holds (0.0005) |
| 8089 | 1.000000 | 16 | 0.99958 | 0.9881 | 0.731 | fails (-0.121) |
| 9973 | 0.998682 | 11 | 0.99734 | 0.9823 | 0.211 | holds (0.0013) |

(The last column is the least eigenvalue of I - T - (3/2) J/p on X; tau is the measured tail fraction. Also run: 401, 2017, 5009, 9001, with the same pattern. The entry 1.000000 is a rounding of a value below 1.) The interval satisfies C(i) and members 1, 2, 3, 7 of C(ii). It fails the bounds of member 6 at all nine primes and member 4 at six of the nine, and its indicator is not Fourier-uniform. It is the additive analogue of row A4 and filter 3 of `research/claude-route-status-audit-332.md`, now for the operator T itself and at every large prime: there is no gap for all sets of p/4 points.

Square control: Theorem 4 is about prime fields; an interval is not defined on F_{r_0^2}, where the subfield already gives the conclusion. It is not a step toward U(c).

### 4.8 Part 3: the mask bound at large mass

Let h : F_p -> [0, 1], s = sum h, L_h = h^(1/2) T h^(1/2), H(h) = sum h(a) h(x) h(y) chi((a-x)(x-y)(y-a)) = p^(3/2) tr L_h^3.

(a) [P, by the source's proof] For every s >= 0.995 r, |H(h)| <= 0.88 s^3 + O(r^2). The source's sampling argument gives |H(h)| <= 0.88 s^3 + 0.12 t^3 P(Z <= t) with P(Z <= t) <= s/(s - t)^2. For 0.995 r <= s <= 2t this is O(1/r) as in the source; for s > 2t it is at most 4/s, and t^3 * 4/s <= 2 t^2.

(b) [P, field-general] |H(h)| <= r s^2 for every mask on every F_q. Indeed ||L_h|| <= ||T|| <= 1, tr L_h^2 = q^-1 sum_{x != y} h(x) h(y) <= s^2/q, and |tr L_h^3| <= ||L_h|| tr L_h^2.

(c) [P] 0.88 s^3 >= r s^2 exactly when s >= 1.136 r. So above mass 1.14 r the mask bound follows from a field-general bound and carries no prime-specific information. It also cannot exclude an eigenvalue 1 of L_h once s >= 1.05 r: a spectrum with one eigenvalue 1 and the remaining squared mass spread over many small eigenvalues has tr L_h^3 = 1 + o(1) <= 0.88 (1.05)^3. The source's own argument stops at 1.03 r for this reason (its section 4.4).

(d) At mass of order p. For h = 1_D: the mask bound gives |tr M^3| <= 0.88 |D|^3/p^(3/2), about 0.0137 p^(3/2); (b) gives |tr M^3| <= |D|^2/p, about p/16; and [N] the actual values are tr M^3 = -1.40, -3.34, 3.42, -4.87, 1.20, -7.17, -0.52, -6.83 at p = 257, 1297, 2609, 3257, 4001, 6569, 7577, 9833, that is |tr M^3| <= 0.1 r (exact integer triangle sums divided by p^(3/2)). An eigenvalue lambda of M contributes lambda^3 <= 1. So at density scale the mask bound is weaker than the trivial bound by a factor 0.22 r, and all three quantities are blind to a single eigenvalue near 1.

(e) For h = |f|^2/sup|f|^2 with f a real unit vector on D and sigma = sign f: <sigma, L_h sigma> = RQ(f) s and ||sigma||^2 = |supp f| >= s. So L_h inherits a Rayleigh quotient near 1 only if f is nearly flat on its support, and then (c) applies with s = |supp f|: nothing once |supp f| >= 1.05 r.

No exact third trace of M is on record (2.3). Square control: (b) is field-general; (a) fails at squares as in the source.

### 4.9 What separates D from the models

Remark 4.9.1 (short additive spectra are impossible on D) [P, with Weil's bounds cited]. For a != 0, |1_D^(a)| <= r + 1: expand 1_D = (1 + chi(x))(1 + chi(1-x))/4 minus the two boundary terms; the Gauss sums have modulus r, and sum_x chi(x(1-x)) e(-a x/p) is, after completing the square and inserting the Gauss sum, a Kloosterman sum, of modulus at most 2r. If f is supported on D with Fourier support S, then f^ = p^-1 (1_D^ * f^) on S gives (1 - |D|/p) ||f^|| <= p^-1 (|S| - 1)(r + 1) ||f^||, so |S| >= 1 + (3p + 5)/(4(r + 1)), about 0.75 r. This is field-general and nearly sharp at squares (the subfield vector has |S| = r). It excludes the mechanism of Theorem 4 on D, where |S| = 2L - 1. It does not exclude spread vectors with large spectra.

Remark 4.9.2 (the character test) [N; a proof needs a Deligne-type bound that I do not supply]. For a character psi of Q, <1_D psi, T 1_D psi> = r^-1 sum_{u in Q} w(u) psi(u) N(u), N(u) = #{x : x, x u in D} = n/4 + O(r) by Weil. The main term gives RQ(1_D psi) = Lambda(psi)/2 + (error); the error is O(1/r) if sum_u w(u) psi(u) (N(u) - n/4) = O(p), a twisted first moment of the Legendre family of the same kind as (E1) of R325. Mode `chartest`: max over psi of RQ(1_D psi) lies in [0.5032, 0.5141] at the 398 primes in [3000, 10^4] and in [0.5021, 0.5081] at the 4174 primes in [10^4, 10^5]. For X_4 the same test gives lambda(xi) exactly, with maximum at least 0.9657 and 0.9850 on the same ranges. So cutting a character of Q down to D halves its Rayleigh quotient, while cutting it down to X_4 can keep it. This is a field-general property of D (it is equally true at squares, where the near-eigenvector is a sum of about r/2 characters), so it is not the step that gives U(c).

Remark 4.9.3 (moments) [N]. The fourth moment tr T_X^4/|X| is 0.1085 to 0.1100 for D at the primes of the table in 4.10 above 2000 (7/64 = 0.1094) and 0.1392 to 0.1447 for X_4 (9/64 = 0.1406). The second moments agree (1/4). ||T u||^2 is 1/16 + O(1/r) for D (Lemma C2 with (E1), (E2)) and rho^2/p for X_4. These bounded-degree statistics separate D from X_4, are field-general, and hold for D at squares.

### 4.10 Finite checks

Scripts (the only files written besides this report; nothing else in the repository was changed):

- `research/paley-343-scale-quartic-check.py`, SHA-256 9af8f7a2e493b468e8a87f1ccc214da0c29e10a9ba276a014bda874277d3e546. Modes `jacobi 10000`, `fermat 2000`, `full 257 1297 2609 3257 4001 6569 7577 9833 1009 9001`, `big 65537`.
- `research/paley-343-scale-models-check.py`, SHA-256 ccec84c3443a0db431d4c91794f64881a1548b5d3e6f9e4449449d09926c157b. Modes `circ 13 1000000`, `landau 3000000`, `chartest 13 10000`, `chartest 10001 100000`, `interval 401 1009 2017 2689 4001 5009 8089 9001 9973`, `planted 2500 5`, `qsharp 101 257 1009 4001`, `s2check`.

Run with `.venv/bin/python -B`. All runs finished (the longest, `circ 13 1000000`, took 5 minutes 7 seconds). Outputs were read from standard output and are summarized in the tables of this report; no output file is stored in the repository. Exact (integer) quantities: the eigen-equation S f = c f, c, e, rho, the row sums, tr S^2, tr S^3, tr S^4, the circulant kernel. Binary64: every eigenvalue and Rayleigh quotient. Lanczos on a binary32 matrix: the four extreme eigenvalues at p = 65537.

Mode `full` (X = X_4; "A" is the least eigenvalue of I - T - (3/2) J/p on X_4, so A >= 0 is the conclusion of Theorem A; m4 is the fourth moment per point):

| p | c | e | rho | lambda = c/r | lambda_max(T_{X_4}) | lambda_min(T_{X_4}) | lambda_max(M) | A | abs(e(X_4)) <= 4/r | m4(X_4) | m4(D) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 257 | 15 | 4 | -1 | 0.93567 | 0.93567 | -0.85011 | 0.7297 | 0.0643 | yes | 0.1269 | 0.1020 |
| 1297 | 35 | 6 | -1 | 0.97185 | 0.98865 | -0.96143 | 0.8286 | 0.0113 | yes | 0.1373 | 0.1079 |
| 2609 | 51 | 2 | 23 | 0.99847 | 0.99847 | -0.99470 | 0.8793 | 0.0015 | no | 0.1422 | 0.1100 |
| 3257 | -57 | 2 | 5 | -0.99877 | 0.99998 | -0.99877 | 0.8489 | 0.00002 | no | 0.1395 | 0.1093 |
| 4001 | 63 | 4 | -25 | 0.99599 | 0.99894 | -0.99302 | 0.8753 | 0.0011 | no | 0.1413 | 0.1088 |
| 6569 | -81 | 2 | -7 | -0.99939 | 0.99812 | -0.99939 | 0.8604 | 0.0019 | no | 0.1392 | 0.1092 |
| 7577 | 87 | 2 | 29 | 0.99947 | 0.99947 | -0.99956 | 0.8805 | 0.0005 | no | 0.1447 | 0.1099 |
| 9833 | 99 | 4 | -19 | 0.99837 | 0.99998 | -0.99054 | 0.8519 | 0.00002 | no | 0.1402 | 0.1085 |
| 1009 | 19 | 18 | 7 | 0.59815 | 0.96313 | -0.96698 | 0.8195 | 0.0369 | no | 0.1351 | 0.1070 |
| 9001 | -17 | 66 | 25 | -0.17919 | 0.99916 | -0.99487 | 0.8732 | 0.0008 | no | 0.1428 | 0.1093 |

In every row the eigen-equation and the constancy of the row sums hold exactly, tr S^2 = |X|(|X|-1), and the conclusions of Theorems A and B hold on X_4. When c < 0 the vector f has eigenvalue near -1; then the set nu X_4 with nu a nonsquare has the block -T_{X_4} and Lemma Q (d) gives Theorem A's conclusion there.

## 5. Square control

| Statement | At q = r_0^2 |
|---|---|
| Lemma S1 | no field involved |
| Lemma S2 | uses Theorem W^s, which needs degrees below the characteristic; the inequality itself is not violated by Y = F_{r_0}, s = 1 (it reads r_0 (r_0 - 1)^2 <= (r_0 - 1)(q + 1)); Corollary F, from the same theorem with rho optimized, is violated there |
| Propositions P, R | no field involved |
| Lemma Q (a) to (e) | hold verbatim |
| Theorem 1 | holds verbatim for the fourth powers of F_q^*; if r_0 = 3 mod 4 then F_{r_0}^* lies in X_4 and lambda_max(T_{X_4}) -> 1 through the subfield, a concentrated vector |
| Theorem 2 | a statement about primes d^4 + 1; its mechanism (a Jacobi sum of small angle) is not prime-specific |
| Theorem 3 | Katz's bound is field-general |
| Theorem 4 | prime fields only (intervals); on squares the subfield gives the conclusion |
| 4.8 (b) | field-general; 4.8 (a) fails at squares (source) |
| Remarks 4.9.1 to 4.9.3 | field-general; hold for D at squares |

No statement of this report is a step toward U(c), and none fails at squares except through its cited prime-specific input. The report's conclusion is negative: it shows which inputs cannot give U(c).

## 6. Cited inputs and gaps

| Input | Used in | Status |
|---|---|---|
| R342 Theorem W^s (`claude-weighted-wronskian-342.md` 4.2) | Lemma S2 | project proof, agent audit, not human certification |
| R342 line B2 (1), (2), (3), (4) | 4.1, 4.8 | same |
| R325 Lemma C1, (5.1), Theorems A to D | Theorem 1 (c), 4.7.1 | project proofs; Theorem C modulo (E1), (E2) |
| abs(g) = sqrt p, J = g g/g, g(chi) = sqrt p | Lemma Q (e), (f), Theorem 3 | classical; quoted from memory of Ireland and Rosen |
| uniqueness of p = x^2 + y^2 and p = x^2 + 2 y^2 | Theorem 2 | classical; at 257, 1297, 65537 the script finds c and rho directly, without it |
| Katz's bound for monomials in Gauss sums | Theorem 3 only | **second-hand**: from a rendering of Kunisky's Theorem 3.9; theorem number and hypotheses (in particular that the bound holds for exponents of both signs, not all zero, with exactly the stated exceptional set) not checked in Katz's book |
| Weil's bound | Theorem 4 (existence of the run), 4.9.1 | classical; quoted from memory |
| Efron-Stein | Proposition P | classical |

Gaps, each at its exact place:

1. **Infinite family for the full list.** Theorem 2 needs primes d^4 + 1; Remark 4.6.1 needs primes with |rho| <= 4. Both families are conjecturally infinite, and neither is proved infinite. Unconditionally (modulo gap 2) the model satisfies the list with the bounds |e| <= 4/r and ||T u||^2 <= 1/16 + 2/r of member 6 replaced by Theorem C's conclusion.
2. **Theorem 3 rests on a second-hand citation.** The tables of 4.6 support it to 10^6.
3. **The barrier is for the class as listed.** I did not construct a model that also satisfies the unlisted field-general facts about D (two-sided ||M u||^2, fourth trace, the character test), and with the pattern fixed and X different from D such a model cannot satisfy "X is the common neighbourhood of two points". A model with another pattern would need new conference matrices (section 3).
4. **Remark 4.9.2** is numerical; its proof needs a Deligne-type bound for a twisted moment of the Legendre family.
5. Constants in Theorem 3 (10 p^(-1/8)) and Theorem 4 (138/L^3) are crude and were not optimized. "Sufficiently large" in Theorem 3 and in Proposition P is not made explicit.
6. Not read this round: the R325 audit, `research/fourier.md`, the two acceptance JSON files named in the mission export. Nothing in this report depends on them.

## 7. Consequence for the campaign and the open lemma

### 7.1 Consequence

- The question of the round has the answer **no** for the class as listed. Every prime-specific input on record, at every size and in every chart, together with the identities of T, ||M|| <= 1, tr M^2 and the conclusions of R325 Theorems A to D, holds for (T_p, X_4) at p = 257, 1297, 65537 and the other primes d^4 + 1, where a flat vector has Rayleigh quotient 1 - (1 + o(1))/sqrt p. So these inputs cannot prove U(c). They cannot even prove 1 - lambda_max > 1.1/sqrt p.
- The reason is not the one in the coordinator's heuristic (a different pattern that small sets cannot tell from Paley), which fails ||M|| <= 1 in its independent form and would otherwise need new conference matrices. The reason is that the listed facts do not pin down D. The mean of w f over X_4 is 4 c/(p - 1), about 4/r: a bias of relative order p^(-1/2), invisible on K sqrt p points, exactly as the heuristic wanted, but realized inside the genuine Paley pattern.
- Statements about sets of at most K sqrt p points in arbitrary position (lemma (6) if it is true for all A in F_p, Lemma H) hold in the model whenever they hold at all. By the mission export's branch for a barrier, they should not be assigned as steps toward U(c) on their own.
- What a proof of U(c) must contain: (1) a fact that fails for (T_{r_0^2}, D), and (2) a fact about D that fails for (T_p, X_4) and for intervals. Every member of C(i) is of type (1) only. Every field-general fact about D is of type (2) at best. The statements of type (2) found here (4.9) are bounded-degree and hold at squares.

### 7.2 The exact failing step of a bridge

Suppose one had both a gap on small supports, <a, T a> <= (1 - c_2(K)) ||a||^2 for a on K r points (type (1); proved for K <= 1.03, and for flat a with c_2 about 1/(8 K^2)), and a gap for spread vectors on D, <b, T b> <= (1 - c_1) ||b||^2 for sup |b|^2 <= ||b||^2/(K_0 r) (type (2); plausibly field-general, since at squares the only known obstruction has sup^2 = 1/r; not proved, and not known to be provable without a trace argument of degree log p). For a unit f on D write f = a + b with a the K r largest coordinates. Then

    <f, T f> <= (1 - c_2) ||a||^2 + (1 - c_1) ||b||^2 + 2 <a, T b>,

and the conclusion needs **|<a, T b>|^2 <= kappa c_1 c_2 ||a||^2 ||b||^2 with kappa < 1**. Nothing on record bounds |<a, T b>| below ||a|| ||b|| (1 - RQ(a)^2)^(1/2), which is no restriction when RQ(a) is small. This is the inequality at which outcome (b) fails. A finite diagnostic at p <= 10^4: for the top eigenvector f of M and K = 1, 2, 4, 8, compute ||a||^2, RQ(a), RQ(b) and <a, T b>/(||a|| ||b||). I did not run it; R325 section 7 already shows that ||a||^2 is small there.

### 7.3 Open lemma for the next round

**Lemma L343 (rate separation; open).** sqrt(p) (1 - lambda_max(M_p)) -> infinity along the primes p = 1 mod 4. Equivalently: for every C there is p_0 such that no unit f on D has <f, T f> >= 1 - C/sqrt p for p >= p_0.

- It is implied by U(c) and is much weaker, so it is not a restatement of U(c).
- It is false at squares: 1 - lambda_max <= 3/r (R325 (1.1)).
- Its analogue is false for (T_p, X_4) at p = d^4 + 1: 1 - lambda_max <= 1.1/r (Theorem 2). So no argument from the class C can prove it.
- Nothing on record gives any rate for D at primes: Theorem D is qualitative, and Lemma S2 gives 2/p for flat vectors only.
- Numerically it is not in doubt (lambda_max(M) is 0.82 to 0.88 at the nine primes of the table in 4.10 above 1000, and 0.8633 at 65537), so the test is of methods: a proposed density-scale input is first asked to prove L343.

**Two-control test for any proposed density-scale input Phi** (a finite check): evaluate Phi on (T_p, X_4) at p = 257, 1297, 65537, where the whole list of 2.1 holds, on an interval of (p-5)/4 points, and on (T_q, D) at a square q. An input that holds in the first two controls cannot give the D-specific part; one that holds in the third cannot give the prime-specific part. `paley-343-scale-quartic-check.py` builds the first control.

A structural remark, recorded as a reformulation and not as progress (filter 13): M = P T_Q P with P = (1 + W)/2, where T_Q is r^-1 times convolution by w on the cyclic group Q and W is multiplication by the same function w. U(c) says that multiplication by w does not nearly preserve the top spectral subspace of convolution by w. In the model, multiplication by w is replaced by multiplication by the character theta, which commutes with the group structure.

## Verdict

- **Class C:** every statement on record about the Paley pattern on arbitrary point sets or masks (all sizes, all Moebius charts: R341 W, (1'); R342 B2 (1) to (4); R342 W^s, Corollary F), plus T symmetric with T^2 = I - J/p, ||M|| <= 1, tr M^2, and the conclusions of R325 Theorems A, B, C, D; I added Fourier uniformity and the single anchor at 0.
- **Outcome: partial, on the barrier side.** Outcome (b) is excluded for this class. Outcome (a) is proved at the explicit primes p = d^4 + 1 (257, 1297, 65537, ...; 204 values d <= 2000), and as an infinite family only under the open conjecture that d^4 + 1 is prime infinitely often.
- **Proved [P]:** Theorem 2 (the block of T_p on the fourth powers has the exact flat eigenvector f with eigenvalue (d^2 - 1)/sqrt(d^4 + 1), with every listed member of C satisfied); Theorem 1 (circulant structure, constant row sums, Theorem A on every subset of Q with constant above 2); Theorem 4 (intervals of (p-5)/4 points have lambda_max >= 1 - O((log p)^-3) at every large prime, modulo Weil's bound for the run); Propositions P and R (the independent planted candidate has norm about 5/4; rigidity of signed row sums); Lemma S2 (the Wronskian family at density scale: RQ^2 <= 1 - 2/n + 4/p for flat vectors); 4.8 (the mask bound is void above 1.14 sqrt p).
- **Cited or numerical:** lambda_max(T_{X_4}) -> 1 at every prime p = 1 mod 4 rests on a second-hand citation of Katz; numerically it is at least 0.9994 at all primes in [3 * 10^5, 10^6].
- **Not proved:** an unconditional infinite family for the list with its exact constants; a barrier for the class enlarged by the unlisted field-general facts about D; any bridging inequality. The failing step of a bridge is the cross term of 7.2.
- **Open lemma for R344:** L343, sqrt(p) (1 - lambda_max(M_p)) -> infinity; false at squares and false for (T_p, X_4), so it needs an input that is at once prime-specific and D-specific at density scale. U(c) is unchanged by this round.
