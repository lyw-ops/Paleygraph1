# R325 independent audit of the a = 2 spectral-edge report

**Verdict: confirmed, with minor corrections.** Every proved statement in the candidate checks line by line: Theorems A and B, Corollaries B1 and B2, Lemmas C1 and C2, Theorem D, Proposition D1, identity (1.1) and Proposition E (a), (b). So does the correction to the R324 audit. Kunisky's Conjecture 1.9 at a = 2 does imply U(c) for every c < 3(1 - sqrt(3)/2)/35 = 0.01148. Theorem C is better than "proved modulo (E1), (E2)". Both inputs follow correctly from Deligne's Weil II and the SL_2 monodromy of the Legendre family, so Theorem C rests only on published theorems and on no open statement. The corrections are small:

- a sign slip in Corollary B2 that only weakens the stated bound;
- the witness offered for "Theorem D is false on squares" is not a witness, although the claim is true (a correct witness is given in section 2.3);
- the description of Kunisky's a = 1 edge bound copies a factor-2 slip in Kunisky's own displayed line.

Proposition E (c) and its "Consequence" are a sound barrier argument about a class of methods. They are not a theorem, and the candidate labels them that way. U(c) remains open.

**Campaign judgment (section 6).** None of the decidable lemmas I found is both prime-specific and a step whose proof would bring U materially closer. The quantitative-Chebotarev, approximate-inverse and inverse-theorem formulations are restatements of U. Moment and bulk-law lemmas are field-general and are blocked by Proposition E and the square control. I recommend at most one further round, on a robust near-clique lemma (RNC, section 6.3). U implies RNC, but RNC is strictly weaker than U and fails on squares. Run it as a go/no-go test of whether any prime-specific tool tolerates a positive fraction of exceptions. If R326 neither proves RNC nor exhibits a concrete tolerant mechanism, stop the U campaign and return the route to the user.

Role: I am a fresh Claude Opus 5.5 subagent acting as the independent R325 auditor. I did not write the candidate. The campaign assigns audits to Opus while the Codex weekly quota is at its 90 percent gate. This is an agent audit. It is not human acceptance or a mathematical certification. Nothing here proves U(c), the dispersion target, limsup theta_+/sqrt(p) < 1, or Conjecture 26.

Audited bytes (SHA-256):

- research/claude-a2-spectral-edge-325.md: 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23
- research/paley-325-a2-spectral-edge-check.py: fb072dbc8aecc517581ca72dea2b3ec2d99df92905651c8c0b03265ec15cdbe2 (matches the candidate's quoted hash)
- research/paley-325-a2-spectral-edge-check.jsonl: f520a83db3ec01277d027da2ea9a345681e3009ea804e907f68f2272dce9786d (matches)
- Mission export coordination/missions/round-325/a2-spectral-edge-325.md: 8fdcfebf0b516834d0c2333b4140babcf1477a1549665fe661c6ab7cda631292. Worker brief: 00e1dd9ba0b2ee2998f50ef6f5ec0618173391a1ecaa11655d3363c9aad46aa0. Audit brief: 30723d8ade33c17c6314c66a76a5c4cf0d2d1de5b375d52f61c0d559837e9b28

As instructed, I did not run the full checker; the coordinator replays it. I wrote my own scripts in the session scratchpad (not saved in the repository). They build their own tables and import no repository module:

- F_p by squaring residues;
- F_{r^2} as F_r[t]/(t^2 - n) with chi the Legendre symbol of the norm;
- F_{p^3} by an irreducible cubic, with chi computed as z^{(q-1)/2}.

Kunisky arXiv:2303.16475 was read from the downloaded TeX source as data. Nothing from it was executed.

Status labels:

- **Proved here** means an argument checked line by line in this audit. It is still an agent check.
- **Proved from cited theorems** means a complete argument whose only external inputs are published theorems, which I checked are applied within their hypotheses.
- **Conditional** means the result depends on an open statement.
- **Finite** means a binary64 reading, or an exact integer computation, at the stated sizes.

## 1. Theorems A and B, Corollary B2, and the correction to the R324 audit

### 1.1 Notation and (0.2): confirmed

- S^2 = qI - J holds on every F_q with chi(-1) = 1, because sum_y chi((x-y)(y-z)) = -1 for x != z. Hence (0.1).
- |D_+| = (q-5)/4. Note that |D_-| = (q-1)/4, not (q-5)/4. This matters only for the constant in section 1.3.
- **Map to Kunisky's localization.** For a nonsquare nu and I = {0, nu}, Kunisky defines V(G_{p,I}) as the vertices adjacent to no vertex of I. It equals {chi(x) = chi(x - nu) = -1} = nu D_+, and chi(nu x - nu y) = -chi(x-y). So M is unitarily equivalent to (J - I - 2A')/r, and M - J_D/r is equivalent to (-I - 2A')/r.
- **Formula (0.2).** This gives lambda_0 = -(1 + 2 lambda_min(A'))/r and (8/r) lambda_min(A') = -4 lambda_0 - 4/r.
- **Conjecture 1.9 at a = 2.** Read at source (main.tex, Conjecture "Minimum eigenvalue, degree a", and Remark "Symmetry in low-degree localizations"), it is exactly lambda_0 -> sqrt(3)/2.

### 1.2 Theorem A: confirmed (proved here)

- ||Tf||^2 = 1 - s^2/q, by (0.1).
- ||Tf - f||^2 = 2 - 2 lambda - s^2/q.
- f(0) = f(1) = 0. On D_+, chi(-y) = chi(y) = 1 and chi(1-y) = 1, so (Tf)(0) = (Tf)(1) = s/r.
- Discarding all other coordinates gives 2 s^2/q <= 2 - 2 lambda - s^2/q, which is the claim.
- **D_- case.** The case -T on D_- is identical: there (Tf)(1) = -s/r and ||Tf + f||^2 = 2 - 2 lambda - s^2/q.
- **Operator form.** Theorem A is equivalent to lambda_max(M + (3/2) J_D/q) <= 1.

**Finite, operator form.** My computation of lambda_max(M + 1.5 J_D/q) gives:

- p = 1009 and 4001: 0.8195 and 0.8761 on D_+, 0.8574 and 0.8604 on D_-;
- q = 11^2, 19^2 and 31^2 on D_+: 0.9555, 0.9782 and 0.9842.

All are at most 1.

### 1.3 Theorem B: confirmed (proved here)

- **(i).** For w orthogonal to u, J_D w = 0, so mu <= lambda_0. Since J_D is positive semidefinite, lambda_0 <= lambda_1.
- **(ii), the bound on alpha.** Theorem A applied to the top eigenvector gives s^2 <= (2/3) q eps. With alpha^2 = s^2/|D| and |D| = (q-5)/4 this is alpha^2 <= (8/3) q eps/(q-5) = a eps.
- **(ii), case a eps > 1/2.** Then eps > 1/(2a) = 2/(4a) > 2/(1+4a) >= (1-mu)/(1+4a).
- **(ii), case a eps <= 1/2.** Expanding <f - alpha u, M (f - alpha u)> with M f = lambda_1 f gives (1 - alpha^2)(lambda_1 - mu) <= alpha^2 (lambda_1 - e), which is (3.2). Then lambda_1 - e <= 2 and alpha^2/(1-alpha^2) <= 2 alpha^2 <= 2 a eps. So lambda_1 - mu <= 4 a eps and 1 - mu <= (1 + 4a) eps.
- **Constants.** At q = 101, a = (8/3)(101/96) = 2.8056 and 1 + 4a = 12.22. As q -> infinity, a -> 8/3 and 1 + 4a -> 1 + 32/3 = 35/3. Both are confirmed.
- **Minor: D_-.** For D_-, |D_-| = (q-1)/4, so the natural constant is a_- = (8/3) q/(q-1) < a. The statement with a holds a fortiori, so "the same holds" is correct.

Finite (my own tables, dense eigenvalues): mu <= lambda_0 <= lambda_1 and lambda_1 <= 1 - (1-mu)/(1+4a) at p = 1009 and 4001 and q = 11^2, 19^2 and 31^2, in both orientations. The values of lambda_1, lambda_0, mu, r e and 16 ||Mu||^2 agree with the candidate's tables to the printed digits.

### 1.4 Corollaries B1 and B2: confirmed, with one sign slip

- B1 follows from B (i) and (ii).
- **B2, sign slip.** Assume (8/r) lambda_min(A') >= -4(1 - c_0). By (0.2), lambda_0 <= 1 - c_0 - 1/r. The candidate writes "+ 1/r", which is weaker and therefore still true.
- **B2, conclusion.** Then mu <= 1 - c_0 - 1/r, and Theorem B gives 1 - lambda_1 >= c_0/(1 + 4a), so U(c) holds for every c < 3 c_0/35 for large p.
- **The constant.** The conjecture gives the hypothesis for every c_0 < 1 - sqrt(3)/2 = 0.133975. Hence c can be any number below 0.0114836. The candidate rounds this to "c = 0.0114", which is correct in the sense "every c < 0.01148".

### 1.5 The correction to the R324 audit (section 3.1, item 2): confirmed

The R324 audit said that Conjecture 1.9 at a = 2 does not imply U, because the rank-one term J could create an outlier. Interlacing alone does not exclude that. Theorem A does: an eigenvector with eigenvalue 1 - eps has alpha^2 <= a eps, so it is nearly orthogonal to the all-ones direction, and its top eigenvalue is controlled by mu. The R324 audit's item 2 is therefore wrong. Its item 1 (U implies the non-sharp min half) stands. U(c) for some c > 0 is equivalent to the non-sharp "min" half of Conjecture 1.9 at a = 2, that is to liminf (8/sqrt(p)) lambda_min(A_{G_{p,I}}) > -4. The sharp constants differ: the conjecture gives c up to 0.01148, while the observed gap is about 0.13. The R324 audit was written by a different Opus subagent. I checked its text against the new argument and did not defend it.

## 2. Theorem D and Proposition D1

### 2.1 The cited theorem: confirmed

Tao, "An uncertainty principle for cyclic groups of prime order", Math. Res. Lett. 12 (2005), arXiv math/0308286. The statement I checked, from the arXiv abstract: for p prime and nonzero f on Z/pZ, |supp(f)| + |supp(f^)| >= p + 1. It is equivalent to Chebotarev's theorem that every minor of the prime-order Fourier matrix is nonzero. The candidate states it correctly.

### 2.2 Theorem D: confirmed (proved here)

- **Diagonalization.** (T e_a)(x) = e_a(x) chi(-a) G/r, where G = sqrt(p) is the quadratic Gauss sum for p = 1 mod 4. Since chi(-1) = 1, T e_a = chi(a) e_a, and T e_0 = 0. This gives (5.1).
- **Equality case.** If <f, T f> = ||f||^2 = 1, then sum_a (1 - chi(a)) |f^(a)|^2 = 0. So f^ vanishes on N union {0}, and |supp f^| <= (p-1)/2.
- **Contradiction.** With |supp f| <= (p+1)/2 this contradicts Tao's bound. The case -1 is symmetric.
- **Strict inequality.** The top eigenvalue of a finite matrix is attained, so it is strictly below 1. There is no rate, as the candidate says.
- **Prolate remark, finite.** The remark that a minor with X an interval of length p/4 and frequencies outside an interval of length p/2 has an exponentially small least singular value is confirmed. At p = 101, 401 and 1009, sigma_min is 5e-10, 2e-15 and 2e-15 (the last two at machine precision), with 3, 37 and 110 singular values below 1e-6.

### 2.3 "Theorem D is false on squares": the claim is true, the witness is corrected

The candidate's witness, 1_H - 1/r, is an exact +1 eigenvector of T, but its support is all of F_q. So it does not contradict the statement "lambda_max(T_X) < 1 for |X| <= (q+1)/2". A correct witness (proved here): on q = r_0^2, F_{r_0}^x consists of squares, so chi is constant on each punctured line t F_{r_0}^x. Let epsilon in {+1, -1} be the sign with T e_a = epsilon chi(a) e_a. By Hasse-Davenport, epsilon = +1 for r_0 = 3 mod 4 and -1 for r_0 = 1 mod 4. Choose two distinct lines L_1, L_2 through 0 with epsilon chi = +1 on L_i minus 0, and put f = 1_{L_1^perp} - 1_{L_2^perp}. Then f^ is r (1_{L_1} - 1_{L_2}), which vanishes at 0 and is supported where epsilon chi = +1. So T f = f, with |supp f| = 2(r_0 - 1), far below (q+1)/2.

Finite (exact integer arithmetic): T f = f on q = 11^2, 19^2, 31^2, 13^2 and 29^2, with supports 20, 36, 60, 24 and 56. So Theorem D fails on every square of an odd prime, for both residues of r_0 mod 4. The candidate's structural conclusion stands: D is the only step that fails on squares.

### 2.4 Proposition D1: confirmed (proved here and checked at two primes)

- 1 - <f, Tf> = 2 tau_N + tau_0 and ||Phi f||^2 = tau_N + tau_0, so ||Phi f||^2 <= 1 - <f, Tf> <= 2 ||Phi f||^2.
- Minimizing over unit f gives sigma^2 <= 1 - lambda_1 <= 2 sigma^2.
- Phi has (p+1)/2 rows and (p-5)/4 columns, so sigma is its least singular value as a map on functions on D_+. Complex f give the same minimum, because T is real symmetric.
- Equivalently, U(c) holds iff ||Phi_{Q, D_+}|| <= 1 - c' uniformly, where Phi_{Q, D_+} is the minor with rows Q.

Finite (my own SVD of the unitary Fourier minor):

| q | rows | columns | 1 - lambda_1 | sigma^2 | 2 sigma^2 | (1 - lambda_1)/sigma^2 |
|---|---:|---:|---:|---:|---:|---:|
| 1009 | 505 | 251 | 0.180519 | 0.090259 | 0.180519 | 2.0000 |
| 4001 | 2001 | 999 | 0.124661 | 0.062437 | 0.124875 | 1.9966 |

The upper end is nearly attained at primes. The top eigenvector is almost orthogonal to the all-ones vector, so tau_0 is negligible and 1 - lambda_1 is close to 2 tau_N. At p = 1009 the top eigenvector lies in a nontrivial isotypic component, so alpha = 0 exactly and the ratio is exactly 2.

Square controls. The same identity holds on F_{r_0^2} with additive characters psi(Tr(a x)), rows {epsilon chi = -1} union {0} and the Gauss sign epsilon. There sigma^2 = 0.0250, 0.0124 and 0.0094 at 11^2, 19^2 and 31^2, and 0.0328 at 13^2. This is of order 1/r, as the subfield outlier requires.

## 3. Identity (1.1): confirmed (proved here and checked exactly)

- **On H.** For x in H, the r - 1 differences x - y with y in H, y != x, lie in F_{r_0}^x, which is contained in the squares. So (T 1_H)(x) = (r-1)/r.
- **Off H.** For x outside H, chi_q(x - y) is the Legendre symbol of N(x - y) = y^2 - (x + x^{r_0}) y + x^{r_0+1}. This is a monic quadratic with discriminant (x - x^{r_0})^2, a nonsquare in F_{r_0}, so the sum over y in H is -1.
- **Conclusion.** Hence T 1_H = 1_H - (1/r) 1. Together with T 1 = 0 this gives T(1_H - 1/r) = 1_H - 1/r.
- **Support in D_+.** H minus {0, 1} lies in D_+ because 1 - x is in F_{r_0}^x.
- **Small correction.** The transform of 1_H - 1/r is supported on H^perp minus {0}, which has r - 1 points, not r. The equality case of |supp||supp^| = q is attained by 1_H itself.

Finite: S 1_H = r 1_H - 1 in exact integers on q = 11^2, 13^2, 19^2, 29^2 and 31^2, and H minus {0,1} lies in D_+ on all five. The identity holds for r_0 = 1 mod 4 as well as for r_0 = 3 mod 4.

## 4. Theorem C: proved from cited theorems (stronger than the candidate's label)

### 4.1 Lemmas C1 and C2: confirmed (proved here)

- **C1.** Pairing M f = lambda_1 f with u and with w gives beta m_w = alpha(lambda_1 - e) and alpha m_w = beta(lambda_1 - mu_w). Multiplying gives the identity. Since mu_w <= mu, lambda_1 >= e and m_w^2 <= ||Mu - e u||^2 = m^2, the inequality follows, and the quadratic is solved correctly.
- **C2, the vector Mu.** The indicator expansion is right: at y = 0 and y = 1 the product term equals 1/2 and is cancelled. For x in D_+:
  - sum chi(x-y) = 0;
  - sum chi(y(x-y)) = -1 and sum chi((1-y)(x-y)) = -1 (quadratics with nonzero discriminant, leading coefficient -1 or 1, and chi(-1) = 1);
  - the boundary terms contribute -(chi(x) + chi(x-1))/2 = -1.
  This gives (a_x - 6)/4.
- **C2, the moments.** sum_x a_x = 0, sum chi(x) a_x = sum chi(1-x) a_x = 1, a_0 = a_1 = -1 and S_2 = (q-1)(q-2) - [1 - (q-2)] = q^2 - 2q - 1. The formulas for e and ||Mu||^2 follow.
- **Theorem C arithmetic.**
  - |e| <= (2q+8)/(4r(q-5)) + 3/(2r), which is about 2.05/r at q = 101.
  - 16 q |D| ||Mu||^2 <= (q^2 + 9 q^{3/2} + 61 q - 227)/4.
  - The excess over 1/16 is (9 q^{3/2} + 66 q - 227)/(16 q (q-5)) <= 2/r for q >= 101, with ratio decreasing to 9/32.
  - Phi(t) = (t + sqrt(t^2 + 1/4))/2 < 1 iff t < 15/16, and Phi(sqrt(3)/2) = (sqrt(3)/2 + 1)/2 = 0.93301.
  - The bound in Lemma C1 is nondecreasing in e, mu and m, as used.

### 4.2 The cited inputs (E1), (E2): the argument is correct

The candidate's argument, checked step by step:

- **The sheaf F.** It is R^1 pi_! Q_l of the Legendre family Y^2 = y(y-1)(y-x) over U = P^1 minus {0, 1, infinity}. It is lisse of rank 2 and pure of weight 1, with Frobenius trace q + 1 - #E_x = -a_x. Note that y(1-y)(x-y) = y(y-1)(y-x).
- **Ramification.** Reduction is multiplicative at 0 and 1 and potentially multiplicative with an order-2 twist at infinity, so F is tame in odd characteristic. The Kummer sheaves of quadratic characters are tame.
- **Irreducibility.** The j-invariant is nonconstant, so the geometric monodromy is SL_2 (Katz and Sarnak, ch. 10). So F tensor L (rank 2) and Sym^2 F tensor L (rank 3) are geometrically irreducible and nontrivial.
- **Cohomology.** H^0_c = 0 because U is affine. H^2_c is the coinvariants twisted by (-1), which vanish.
- **Dimension count.** With tame ramification and chi_c(U) = -1, the Euler-Poincare formula gives h^1_c = rank.
- **Weights.** By Deligne (Weil II, 3.3.1) the weights of H^1_c are at most 2 and 3 respectively.
- **The two bounds.** Hence |sum_{x in U} chi(x(1-x)) a_x| <= 2q. Also a_x^2 = tr(Sym^2 F)(x) + q, because Lambda^2 F = Q_l(-1). So |sum_U (a_x^2 - q) psi(x)| <= 3 q^{3/2}.
- **Boundary terms.** For (E1) they vanish, since chi(0) = 0 for psi = chi(x(1-x)). So |W| <= 2q, slightly better than the stated 2q + 2. For (E2), q |sum_U psi| = q and the boundary contributes at most 1, so |R_i| <= 3 q^{3/2} + q + 1. The stated + 2 has room.

Status: (E1) and (E2) are proved from cited published theorems (Deligne's Weil II and the SL_2 monodromy of the Legendre family). They hold for every odd q. Theorem C is therefore proved, not conditional. The "Conjecture 1.9 implies limsup lambda_1 <= 0.9330" part is conditional only on the conjecture.

### 4.3 Independent finite checks, and a closed form for W

**Exact integers, 1124 primes.** For all 1124 primes p = 1 mod 4 with 13 <= p < 20000:

- **W.** Writing p = A^2 + B^2 with A odd, W = 4A^2 - 2p exactly. This gives |W| <= 2p, and the extreme reading is |W|/p = 1.99978.
- **R_i and S_2.** |R_i| <= 3 p^{3/2} + p + 2 holds, with max |R_i|/p^{3/2} = 1.9999. Also S_2 = p(p-2) - 1.

The closed form is the known evaluation of the finite-field hypergeometric value p^2 3F2(phi, phi, phi; epsilon, epsilon | 1). It is attributed in the literature to Greene and to Ono. I could not retrieve the exact published statement at source, so the attribution is unverified. The identity itself is verified here by exact computation only.

**Exact integers, squares.** Here W = alpha^2 + beta^2, where alpha + beta = W(r_0) are the Frobenius eigenvalues at r_0. For r_0 = 3 mod 4 this gives W = 2q. For r_0 = 1 mod 4 it gives W = 2 Re((A + iB)^4). It agrees exactly on 11^2, 13^2, 19^2, 29^2, 31^2, 37^2 and 43^2, and on the candidate's readings at 61^2 (-1.86993) and 101^2 (1.84315). This is exactly the structure Deligne's argument predicts: H^1_c of rank 2 and weight 2. (E2) holds on all seven squares.

**Remark.** The near-equality R_3 = R_1 + O(1) persists in all my rows (differences of 1). It is unexplained and unused, as the candidate says.

## 5. Proposition E and Kunisky's a = 1 edge argument

**(a) and (b): confirmed (proved here).** The power-mean bound and the logarithmic inequality hold. On q = r_0^2, the subfield witness gives tr M^{2k} >= (1 - 3/r)^{2k} >= 1 - 6k/r.

**(c) and "Consequence": confirmed as a barrier argument, not a theorem.**

- **The expansion.** It has 4 terms per vertex, Z_i subsets of {0,1}, and normalization (16q)^{-k}. The empty Z_i are included; they carry the large Tr S^{2k}-type terms.
- **The logic.** The conclusion needs one tacit assumption. A field-general bound B(q, k) must be comparable at a prime p and at a square r_0^2 of nearly the same size, for example monotone in q, as all Weil-Deligne-Katz bounds are.
- **What it establishes.** Under that reading, the argument correctly shows that term-by-term field-general bounds cannot give U at any degree. The candidate labels it "an accounting of a method", which is accurate.
- **Odd prime powers (finite).** On q = p^3, with no subfield of size about sqrt(q), I find no outlier: lambda_1 = 0.8095 at 5^3 and 0.8565 at 13^3, with lambda_2 = lambda_1. So the obstruction is specifically a subfield of size about sqrt(q). This supports the candidate's reading and matters for section 6.

**Kunisky's a = 1 edge upper bound: confirmed, with a slip in the source.** In the TeX source (proof of Theorem 1.18, paragraph "The minimum eigenvalue"), the "<=" direction at a = 1 is a single line: -lambda_min(A_{G_{p,{z}}}) <= ||A_{G_{p,{z}}}|| <= ||A_{G_p}||. The Remark after it ("Gp0-edges") says the edge of the localization equals the edge of the full graph.

That displayed line contains a factor-2 slip:

- ||A_{G_p}|| is (p-1)/2, the Perron eigenvalue, not sqrt(p) + 1.
- The limit stated just before it should be 1/2, not 1, under the normalization 4/sqrt(p) and the edge -2 of KM(2).

The intended argument is Cauchy interlacing, lambda_min(A_{G_{p,{z}}}) >= lambda_min(A_{G_p}) = -(sqrt(p) + 1)/2. In the candidate's normalization it is ||T_X|| <= ||T|| = 1. So the substance of the candidate's claim is right: it is the trivial compression bound, and it has no analogue at a = 2, where the conjectured edge sqrt(3)/2 is inside the trivial bound. The candidate quotes the slipped form verbatim, and it should be read as the interlacing bound.

**Kunisky Section 7: confirmed at source.** It uses Theorem 1.12 of his MANOVA paper (k >> log N, error exp(o(k))). It observes that Conjecture 1.14 cannot supply this, and it asks for "soft" square-root cancellation among necklace sums. Proposition E (b) adds the square control, which shows that this cancellation is not field-general.

## 6. Campaign judgment

### 6.1 What R325 changed

- **Removed.** The all-ones and rank-one item of the R324 reopening condition is removed (Theorem B).
- **Equivalences.** U(c) is equivalent to:
  - limsup mu < 1;
  - the non-sharp min half of Kunisky's Conjecture 1.9 at a = 2;
  - a uniform lower bound for the least singular value of the Fourier minor (rows N union {0}, columns D_+).
- **Ruled out.** Field-general trace or moment methods cannot prove U (Proposition E, a barrier argument).
- **Unconditional.** The bound limsup lambda_1 <= Phi(limsup mu) is proved (Theorem C).
- **Free fact (proved here).** At primes, exact-clique test vectors cannot approach 1. If A is a clique of G_p inside D_+, the normalized indicator has Rayleigh quotient (|A| - 1)/r. Hanson-Petridis gives |A| <= (sqrt(2p-1) + 1)/2, so the quotient is at most 0.7072 + O(1/r). In particular, no multiplicative subgroup K with K minus {1} inside D_+ comes near 1, because such a K is a clique. So the square obstruction, an exact clique of size sqrt(q) made by the subfield, is excluded at primes in exact form. What is missing is a robust or weighted version.

### 6.2 Candidate lemmas considered

| Candidate | Prime-specific? | Not a restatement of U? | Decidable in one round? | Assessment |
|---|---|---|---|---|
| Quantitative Chebotarev for (D_+, N union {0}) | yes | **no**: it is U (D1) | no | Restatement. No quantitative Chebotarev theorem for density sets is known. The algebraic-norm argument behind Chebotarev gives only sigma >= p^{-O(p)}. The literature found (Tao; small-index-subgroup and pq-order generalizations) is exact-support only. |
| Lower bound for sigma by an explicit approximate inverse or test-vector family | yes | **no**: a lower bound for sigma is U | no | Restatement. Test vectors give upper bounds for sigma, so they bear only on refuting U. |
| Reduction of sigma to a character-sum statement false on squares | possibly | unclear | no | In multiplicative coordinates on Q, M is P A P with A the diagonal of Jacobi values k(j) and P the projection onto D_+, a circulant whose symbol is the same k. U is a self-referential bilinear statement about the k(j). It sits at the bilinear Jacobi square-root barrier of the R323 and R324 audits. No clean statement emerged. |
| Moment bound tr M^{2k} at growing k; bulk law (Kunisky 1.8 and 1.14 at a = 2) | **no** | yes | possibly, for the bulk law | Field-general. The bulk law holds on squares too, where the outlier is a single eigenvalue, and it does not bound the edge. Proposition E blocks the moment route. Under the convergence rules it cannot be ranked as progress on U. |
| Inverse theorem: near-1 eigenvectors of M correlate with near-cliques | via the second step | yes | no | Right shape, two open steps. It needs an inverse theorem (open) plus a robust near-clique bound (open). |
| **Robust near-clique bound (RNC)** | **yes** | **yes**: strictly weaker than U | **yes** (a proof, or a located failure of the tolerant mechanism) | Recommended, as a go/no-go test. |

### 6.3 Recommended R326 lemma

**Lemma RNC (robust clique bound below sqrt(p)).** There exist absolute constants eps_0 > 0, c_0 > 0 and p_0 with the following property. For every prime p = 1 mod 4 with p >= p_0 and every A contained in F_p with

    #{ (x, y) in A x A : x != y, chi(x - y) = -1 } <= eps_0 |A|^2,

one has |A| <= (1 - c_0) sqrt(p).

**Predicted controls.**

- **Ordinary prime.** True. Hanson-Petridis gives the exact case (eps_0 = 0) with constant 1/sqrt(2). The spectral bound gives only |A| <= (1 + O(eps_0)) sqrt(p).
- **Reversed prime.** Near-independent sets: the same statement after x -> nu x with nu a nonsquare, so also true.
- **Ordinary square.** False for every eps_0: F_{r_0} is an exact clique of size sqrt(q).
- **Reversed square.** False: t F_{r_0} with chi(t) = -1 is an exact independent set of size sqrt(q).
- **Extra control, odd prime powers q = p^{2s+1}.** Predicted true. Yip (arXiv:2004.01175) extends the Stepanov method to these fields, and my readings on p^3 show no outlier.
- **Where a proof must break.** On F_{r_0^2}. A Stepanov-type proof breaks there because the auxiliary-polynomial degrees exceed what the characteristic allows. Burgess-type input breaks because subfields defeat it.

**Why it is not a restatement of U.**

- **U implies RNC.** By R324 Proposition D (audited), U(c) implies RNC with c_0 of order c.
- **RNC is strictly weaker.** RNC constrains only 0/1 vectors with a small fraction of bad pairs and sizes near sqrt(p). U constrains every real vector on D_+.
- **No converse.** RNC does not imply U. There is no level-set rounding from a near-1 eigenvector to a set that keeps a gap of order eps.

**What its outcomes decide.**

- **Proved.** This would be the first robust, prime-specific bound of the kind U requires, and a new theorem in its own right (a robust Hanson-Petridis bound). The next lemma would then be U restricted to indicator vectors of arbitrary size, then U itself.
- **Refuted.** A family of near-cliques of size (1 - o(1)) sqrt(p) at primes would refute U (by R324 Proposition D) and close the campaign. I expect this outcome to be very unlikely.
- **Inconclusive, the expected hard case.** If the round cannot make any prime-specific tool (Stepanov multiplicities, Burgess, Hanson-Petridis-type polynomials) tolerate eps_0 |A|^2 exceptions, then no known input can yield U. **Stop rule:** in that case stop the U campaign after R326 and return the route to the user. Record U as equivalent to the non-sharp edge half of Kunisky's Conjecture 1.9 at a = 2, and to the quantitative uncertainty statement of Proposition D1.

**Scope advice for R326.**

- Literature first. The R324 audit searched and found no robust version of Hanson-Petridis. My search on 2026-12-08 found none either. That is "not found", not "known open".
- Then attempt a tolerant Stepanov argument. The natural attempt starts from the Hanson-Petridis inequality |A||B| <= (p-1)/2 + |A cap (-B)| for A + B contained in Q union {0}. It asks whether the auxiliary polynomial can be made to vanish to high order on the good part of B when each b has at most eps |A| bad partners.
- Do not attempt to find a clean sub-rectangle by Turan-type or dependent-random-choice arguments. In a bad graph of density eps they give complete good rectangles of area far below p/2, so they cannot reach the Hanson-Petridis threshold.

**Alternative, if the coordinator prefers to spend no round on a consequence of U:** stop now. The reasons are those above. U is cleanly equivalent to a published conjecture's edge half that its author describes as significantly harder than the bulk law. No quantitative uncertainty principle for density-1/4 sets is known. Field-general methods are provably insufficient. The remaining routes all pass through RNC or an inverse theorem.

## Summary of verdicts

| Item | Verdict |
|---|---|
| Theorem A | Confirmed (proved here). Holds on every odd q = 1 mod 4 and on D_-. |
| Theorem B, a = (8/3) q/(q-5), 1 + 4a -> 35/3 | Confirmed (proved here). On D_- the natural constant is (8/3) q/(q-1), which is smaller, so the statement holds a fortiori. |
| Corollary B2: Conjecture 1.9 at a = 2 implies U(c) for every c < 0.01148 | Confirmed. Minor sign slip: lambda_0 <= 1 - c_0 - 1/r, which is stronger than the stated + 1/r. |
| Correction to R324 audit, section 3.1 item 2 | Confirmed. U(c) is equivalent to the non-sharp min half of Conjecture 1.9 at a = 2. |
| Theorem D and Tao's theorem | Confirmed (proved here). The precise statement was checked at source (arXiv abstract). |
| "Theorem D false on squares" | Confirmed with a corrected witness: f = 1_{L_1^perp} - 1_{L_2^perp}, T f = f, support 2(r_0 - 1). |
| Proposition D1, sigma^2 <= 1 - lambda_1 <= 2 sigma^2 | Confirmed (proved here). Checked at p = 1009 and 4001, where the upper end is nearly attained, and on squares with the Gauss-sign analogue. |
| Identity (1.1) | Confirmed. Exact on five squares. The transform has r - 1 support points, not r. |
| Lemmas C1, C2 and Theorem C | **Proved from cited theorems** (Deligne's Weil II, SL_2 monodromy), not merely "modulo". (E1) holds with 2q. At primes W = 4A^2 - 2p, finite on 1124 primes, and \|W\| <= 2p. |
| Proposition E (a), (b) | Confirmed (proved here). |
| Proposition E (c), "Consequence" | Confirmed as a barrier argument about a class of methods. Not a theorem about U. |
| Kunisky's a = 1 edge is the trivial compression bound | Confirmed at source. The source line has a factor-2 slip: the intended bound is interlacing with lambda_min(A_{G_p}) = -(sqrt(p)+1)/2. |
| U(c) | Open. |
| R326 | At most one round, on Lemma RNC, with the stop rule above. Otherwise stop the campaign now. |

Sources consulted on the web, 2026-12-08:

- [Tao, arXiv:math/0308286](https://arxiv.org/abs/math/0308286) (abstract);
- [Diaz Padilla and Ochoa Arango, arXiv:2310.09992](https://arxiv.org/html/2310.09992v2) (an exact-support uncertainty principle for index-3 subgroups, not quantitative);
- [Hanson and Petridis, arXiv:1905.09134](https://arxiv.org/abs/1905.09134);
- [Yip, arXiv:2004.01175](https://arxiv.org/pdf/2004.01175) (search listing);
- [Tripathi and Barman, arXiv:2006.11866](https://arxiv.org/abs/2006.11866) (abstract only; the 3F2(1) evaluation was not found there).

Kunisky arXiv:2303.16475 was read from its TeX source (main.tex), read as data only.
