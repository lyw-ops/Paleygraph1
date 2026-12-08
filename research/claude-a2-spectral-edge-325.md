# R325: the a = 2 spectral edge U(c). Partial results and a precise obstruction

**Verdict: U(c) is not proved. Outcome: inconclusive, with four proved partial results and one named obstruction.**

- **Not proved:** U(c), lambda_2 <= 1 - c, U(c) on a subfamily of primes, or any moment bound at growing degree.
- **Proved (Theorems A and B, elementary, field-general):** the all-ones direction and the rank-one J term never create an outlier near 1. For every unit f on D_+, <f, M f> <= 1 - (3/2) |sum f|^2 / q. Consequently 1 - lambda_max(M) >= (1 - mu)/(1 + 4a), with a = (8/3) q/(q-5), where mu is the top of M on the orthogonal complement of the all-ones vector. So U(c) for some c > 0 is **equivalent** to the same statement for the centred matrix, and to a non-sharp form of the "min" half of Kunisky's Conjecture 1.9 at a = 2. This corrects the R324 audit, section 3.1 item 2, which said that Conjecture 1.9 at a = 2 does not imply U.
- **Proved modulo two cited Deligne-type inputs (Theorem C):** (lambda_1 - e)(lambda_1 - mu) <= m^2 with e = O(1/r) and m^2 <= 1/16 + O(1/r). Hence Conjecture 1.9 at a = 2 would give limsup lambda_max(M_p) <= (sqrt(3)/2 + 1)/2 = 0.9330. The two inputs are verified in exact integer arithmetic on the 17 fields of the checker.
- **Proved (Theorem D, primes only, qualitative):** lambda_max(M_p) < 1 for every prime p = 1 mod 4, by the Chebotarev-Tao uncertainty principle. This is the only step in the report that is false on squares, and it has no rate. U(c) is exactly a uniform quantitative form of it: 1 - lambda_max lies between sigma^2 and 2 sigma^2, where sigma is the least singular value of one explicit minor of the unitary Fourier matrix.
- **Obstruction (Proposition E):** a trace proof needs degree k >= log|D| / log 4 (rigorous), and at any degree k = o(r) the trace on q = r^2 is at least 1 - 6k/r while every individual character sum in the expansion obeys the same Weil-Deligne bound on primes and on squares. So no term-by-term bound that is valid over all finite fields can prove U. The brief's plan (Weil or Katz on non-degenerate sums, count degenerate configurations) cannot work as stated. Kunisky's a = 1 proof is not a template for the edge: read at source, his a = 1 edge upper bound is the trivial bound ||A_{G_{p,I}}|| <= ||A_{G_p}||.

Role: I am a Claude Fable subagent acting as the R325 worker. The coordinator assigned this spectral problem to Fable by difficulty, in place of the usual GPT worker, because the Codex weekly quota is at its 90 percent gate. This is an agent report. It is not an audit, a human acceptance or a mathematical certification. Nothing here proves U(c), the dispersion target, limsup theta_+/sqrt(p) < 1, or Conjecture 26.

Status labels:

- **Proved here** means a complete elementary argument written in this report. It is unaudited.
- **Proved modulo (E1), (E2)** means the argument is complete given two cited estimates that I state precisely and did not re-derive from first principles.
- **Finite** means a binary64 or exact-integer reading at the stated sizes.

Sources read: AGENTS.md, docs/WORKFLOW.md, the exported mission, the R324 review and its audit, the R324 acceptance, fourier.md, the R324 checker. Kunisky, arXiv:2303.16475v1, read from the arXiv TeX source (main.tex, 1760 lines), 2026-12-08: Conjectures 1.8 (weak convergence), 1.9 (minimum eigenvalue), 1.14 (necklace sums), Theorems 1.17 to 1.19, Section 5 (proof at a = 1), Section 7 (challenges at the edge), Appendix B.1 (one special degree 2 estimate).

## 0. Notation

q = 1 mod 4 is a prime p or the square r_0^2 of an odd prime, r = sqrt(q), chi is the quadratic character of F_q with chi(0) = 0, so chi(-1) = 1. S = [chi(x-y)] on F_q and T = S/r. Then S 1 = 0 and S^2 = q I - J, so

    T^2 = I - J/q,   ||T|| = 1.                                            (0.1)

D = D_+ = {x : chi(x) = chi(1-x) = 1}, |D| = (q-5)/4. M = T_D is the compression of T to D, that is M = [chi(x-y)/r] for x, y in D. u = 1_D / sqrt|D|. J_D is the all-ones matrix on D. I write

    lambda_1 = lambda_max(M),
    lambda_0 = lambda_max(M - J_D / r),
    mu       = max { <w, M w> : w on D, ||w|| = 1, <w, u> = 0 },
    e        = <u, M u>,     m^2 = ||M u||^2 - e^2.

U(c) is the statement lambda_1 <= 1 - c for all large primes. The reversed orientation uses D_- = {chi(x) = 1, chi(1-x) = -1} and the matrix -T_{D_-}. All inner products are real; M is real symmetric.

Relation to Kunisky's matrices (R324 audit, section 3.1, re-derived). Let nu be a nonsquare and I = {0, nu}. The map x -> nu x carries D onto V(G_{p,I}) and turns chi(x-y) into -chi(x'-y'). With A' the 0/1 adjacency matrix of G_{p,I}, M is unitarily equivalent to (J - I - 2A')/r. Hence

    lambda_0 = -(1 + 2 lambda_min(A'))/r,   (8/r) lambda_min(A') = -4 lambda_0 - 4/r.       (0.2)

Conjecture 1.9 at a = 2 says (8/sqrt(p)) lambda_min(A') -> -2 sqrt(3). By (0.2) it is exactly the statement lambda_0 -> sqrt(3)/2. (At a = 2 all localizations are isomorphic, so its min and max over I coincide.)

## 1. Controls first

Predictions, stated before the R325 checker was run (the R324 edge readings were already known), then the readings (section 7).

| Control | Prediction for U and for the centred edge mu | Which statements of this report hold | Reading |
|---|---|---|---|
| Ordinary prime | lambda_1, lambda_0 and mu all tend to sqrt(3)/2; lambda_1 - mu -> 0; e -> 0; 16 norm(Mu)^2 -> 1 | A, B, C, D, E | lambda_1 = 0.8635 to 0.8753 for p from 4001 to 256021; lambda_1 - mu <= 0.0009; 16 norm(Mu)^2 in [0.995, 1.040] |
| Reversed prime (bottom edge on D_-) | same, for -T_{D_-} | A, B (same proofs), D | 0.8604 to 0.8688 for p from 4001; lambda_1 - mu <= 0.0001 |
| Ordinary square | **Must fail**: outlier 1 - (about 0.5)/r. The outlier must survive centring: mu and lambda_0 also tend to 1, because A and B hold on every field | A, B, C, E hold verbatim. **D fails** | lambda_1 = 0.9514 to 0.9983 for r = 11 to 307, r(1 - lambda_1) in [0.45, 0.61]; mu follows within 0.007; lambda_2 in the bulk |
| Reversed square | Pass, no outlier | A, B hold; D fails but nothing forces an outlier | 0.854 to 0.889, as in R324 |

**Which step of any proof must break on ordinary squares.** On q = r_0^2 let H = F_{r_0}. Then

    T (1_H - 1/r) = 1_H - 1/r     exactly.                                 (1.1)

*Proof.* For x in H, sum_{y in H} chi(x-y) = r - 1, because H \ {0} consists of squares of F_q. For x outside H, chi(x-y) is the Legendre symbol of F_r at the norm N(x-y), which is an irreducible quadratic polynomial in y over F_r, so the sum over y in H is -1. Hence T 1_H = 1_H - 1/r, and T 1 = 0. (Checker rows `subfield`, residual 0.) So T has an exact eigenvector for the eigenvalue +1 which is, up to the constant -1/r, supported on r points, all but two of them (0 and 1) in D_+. Its Fourier transform is supported on the annihilator of H, again a set of r points. This is the equality case |supp f| |supp f^| = q of the uncertainty principle for the additive group of F_q, which has the subgroup H.

Therefore a proof of U must contain a statement of the following kind, false on F_{r_0^2}: *no function supported on D_+ has its additive Fourier transform nearly supported on the squares*. On a prime field the exact form of this statement is true by the Chebotarev-Tao theorem (Theorem D), which uses that Z/p has no proper subgroup. Every other tool considered here (Weil, Deligne, Katz, Hasse, exact Jacobi and Gauss sum identities, the identities (0.1)) holds verbatim on F_{r_0^2}. A proof assembled only from those tools proves nothing, by Proposition E.

In the brief's proposed plan, the step that would have to break on squares is "count the degenerate configurations". It does not break there. The subfield contribution to tr M^{2k} comes from the r^{2k} tuples with all coordinates in F_{r_0}; it equals about 1 after normalization. This set is cut out by the Frobenius equations x^{r_0} = x, of degree r_0. It is not a degenerate subvariety of bounded degree, and it is invisible to any count of algebraic degeneracies at fixed complexity. It shows up only as the failure of cancellation among the 16^k character sums (Proposition E (c)).

## 2. Theorem A: a Rayleigh bound that sees the points 0 and 1 (proved here)

**Theorem A.** Let q = 1 mod 4 be an odd prime power. For every real f supported on D_+ with ||f|| = 1 and s = sum_x f(x),

    <f, T f> <= 1 - (3/2) s^2 / q.

The same holds for -T on D_-: for unit f supported on D_-, <f, -T f> <= 1 - (3/2) s^2/q.

*Proof.* By (0.1), ||T f||^2 = ||f||^2 - s^2/q = 1 - s^2/q. Put lambda = <f, T f>. Then

    ||T f - f||^2 = ||T f||^2 - 2 lambda + 1 = 2 - 2 lambda - s^2/q.

The points 0 and 1 are not in D_+, so f(0) = f(1) = 0. Every y in D_+ has chi(-y) = chi(y) = 1 and chi(1-y) = 1. Hence

    (T f)(0) = r^{-1} sum_y chi(-y) f(y) = s/r,    (T f)(1) = r^{-1} sum_y chi(1-y) f(y) = s/r.

So ||T f - f||^2 >= |(Tf)(0)|^2 + |(Tf)(1)|^2 = 2 s^2/q, which gives 2 - 2 lambda - s^2/q >= 2 s^2/q. For D_-, replace T by -T: ||T f + f||^2 = 2 - 2 lambda - s^2/q with lambda = <f, -T f>, and (Tf)(0) = s/r, (Tf)(1) = -s/r. QED.

Remarks. (i) The same argument gives, for any set X disjoint from D_+, sum_{x in X} |(Tf)(x)|^2 <= 2 - 2 lambda - s^2/q. (ii) Theorem A is field-general. On q = r_0^2 the normalized indicator of F_{r_0} \ {0,1} has s^2 = r - 2 and Rayleigh quotient (r-3)/r, against the bound 1 - 1.5 (r-2)/q. (iii) Checker: `thmA_ok` on the computed top eigenvector, and the columns `Tf0_times_r_over_s`, `Tf1_times_r_over_s`, which read 1 and 1 on D_+, 1 and -1 on D_-.

## 3. Theorem B: the all-ones direction does not matter (proved here)

**Theorem B.** Let q = 1 mod 4 be an odd prime power with q >= 13, and a = (8/3) q/(q-5). Then

    (i)   mu <= lambda_0 <= lambda_1,
    (ii)  1 - lambda_1 >= (1 - mu) / (1 + 4a).

For q >= 101, 1 + 4a <= 12.23, and 1 + 4a -> 35/3. The same holds for -T_{D_-} with its own lambda_1, lambda_0, mu.

*Proof.* (i) For w orthogonal to u, J_D w = 0, so <w, (M - J_D/r) w> = <w, M w>. Hence mu <= lambda_0. Since J_D is positive semidefinite, M - J_D/r <= M and lambda_0 <= lambda_1.

(ii) Put eps = 1 - lambda_1. Let f be a real unit eigenvector, M f = lambda_1 f, and alpha = <f, u>, so alpha^2 = s^2/|D|. Since <f, T f> = <f, M f> = lambda_1, Theorem A gives s^2 <= (2/3) q eps, hence

    alpha^2 <= (2/3) q eps / |D| = a eps.                                  (3.1)

*Case a eps > 1/2.* Then eps > 1/(2a) > 2/(1 + 4a) >= (1 - mu)/(1 + 4a), because mu >= -1.

*Case a eps <= 1/2.* Then alpha^2 <= 1/2. Put w = (f - alpha u)/sqrt(1 - alpha^2), a unit vector orthogonal to u. Using M f = lambda_1 f,

    (1 - alpha^2) <w, M w> = <f, M f> - 2 alpha <u, M f> + alpha^2 <u, M u>
                           = lambda_1 (1 - 2 alpha^2) + alpha^2 e.

Since <w, M w> <= mu,

    lambda_1 - mu <= alpha^2 (lambda_1 - e) / (1 - alpha^2).               (3.2)

Now lambda_1 <= 1 and e >= -1 because ||M|| <= ||T|| = 1, and alpha^2/(1 - alpha^2) <= 2 alpha^2 <= 2 a eps. So lambda_1 - mu <= 4 a eps and 1 - mu = eps + (lambda_1 - mu) <= (1 + 4a) eps. For D_- the proof is identical with -T. QED.

**Corollary B1 (equivalence of the three edges).** For a sequence of fields q -> infinity, the following are equivalent: limsup lambda_1 < 1; limsup lambda_0 < 1; limsup mu < 1. Quantitatively, mu <= lambda_0 <= lambda_1 <= 1 - (1 - mu)/(1 + 4a).

**Corollary B2 (Kunisky's Conjecture 1.9 at a = 2 implies U).** Suppose that for all large primes p = 1 mod 4, (8/sqrt(p)) lambda_min(A_{G_{p,I}}) >= -4(1 - c_0) for some fixed c_0 > 0 (the conjecture asserts this with every c_0 < 1 - sqrt(3)/2). Then by (0.2) lambda_0 <= 1 - c_0 + 1/r, and U(c) holds with every c < c_0/(35/3) for large p. With the conjectured sharp value c_0 = 1 - sqrt(3)/2 this gives c = 0.0114. Conversely U(c) gives lambda_0 <= 1 - c, a non-sharp form of the "min" half of the conjecture (this direction is in the R324 audit).

What this changes. The R324 audit (section 3.1, item 2) said that Conjecture 1.9 at a = 2 does not imply U, because the rank-one term J has norm about sqrt(p)/4 and the wrong sign. By interlacing alone that is right. Theorem A supplies the missing fact: an eigenvector with eigenvalue near 1 must be nearly orthogonal to the all-ones vector, because T f must nearly vanish at the two points 0 and 1 where it equals s/r. So U is neither stronger nor weaker than the non-sharp edge half of Conjecture 1.9 at a = 2. They are the same statement up to the constant. The sharp limit of lambda_1 is not settled by this: Corollary B2 gives 1 - 0.0114, and Theorem C gives 0.9330, against the observed 0.868.

Theorem B is field-general. On ordinary squares it says the outlier survives centring, as predicted in section 1 and as observed (mu = 0.9446 to 0.9983).

## 4. Theorem C: a sharper bound through M u (proved modulo (E1), (E2))

### 4.1 The exact two-dimensional relation (proved here)

**Lemma C1.** For every q as above, lambda_1 >= e and

    (lambda_1 - e)(lambda_1 - mu) <= m^2,
    lambda_1 <= ( e + mu + sqrt( (mu - e)^2 + 4 m^2 ) ) / 2.

*Proof.* lambda_1 >= e and lambda_1 >= mu by the Rayleigh principle. Let f, alpha be as in Theorem B and beta = sqrt(1 - alpha^2). If alpha = 0 then f is orthogonal to u and lambda_1 = <f, M f> <= mu, so lambda_1 = mu. If beta = 0 then f = +-u and lambda_1 = e. In both cases the left side is 0. Otherwise write f = alpha u + beta w with w a unit vector orthogonal to u, and put m_w = <w, M u>, mu_w = <w, M w>. Pairing M f = lambda_1 f with u and with w gives

    alpha e + beta m_w = lambda_1 alpha,     alpha m_w + beta mu_w = lambda_1 beta.

Multiplying, alpha beta m_w^2 = alpha beta (lambda_1 - e)(lambda_1 - mu_w), so (lambda_1 - e)(lambda_1 - mu_w) = m_w^2. Now mu_w <= mu and lambda_1 - e >= 0, and m_w is the pairing of w with the component of M u orthogonal to u, whose squared norm is ||Mu||^2 - e^2 = m^2. The second display is the solution of the quadratic inequality. QED.

### 4.2 The vector M u in terms of the Legendre family (proved here)

For x in F_q put a_x = sum_y chi( y (1-y) (x-y) ). For x not in {0, 1}, -a_x is the trace of Frobenius of the Legendre curve Y^2 = y(y-1)(y-x), and a_0 = a_1 = -1.

**Lemma C2.** For x in D_+, sum_{y in D_+} chi(x-y) = (a_x - 6)/4. Hence

    (M u)(x) = (a_x - 6)/(4 r sqrt|D|)  on D_+,
    e = (W + 6)/(16 r |D|) - 3/(2r),
    ||M u||^2 = ( sum_{x in D_+} (a_x - 6)^2 ) / (16 q |D|),
    4 sum_{D_+} a_x = W + 6,     4 sum_{D_+} a_x^2 = S_2 + R_1 + R_2 + R_3 - 4,

where W = sum_x chi(x(1-x)) a_x, S_2 = sum_x a_x^2 = q(q-2) - 1, and R_1, R_2, R_3 are the sums of a_x^2 against chi(x), chi(1-x), chi(x(1-x)).

*Proof.* For all y, 1_{D_+}(y) = (1 + chi(y))(1 + chi(1-y))/4 - (1/2)[y = 0] - (1/2)[y = 1]. For x in D_+ (so x is not 0 or 1): sum_y chi(x-y) = 0; sum_y chi(y(x-y)) = sum_y chi(y^2 - xy) = -1; sum_y chi((1-y)(x-y)) = -1; and the two boundary terms contribute -(chi(x) + chi(x-1))/2 = -1. This gives (0 - 1 - 1 + a_x)/4 - 1 = (a_x - 6)/4. Next, sum_x a_x = sum_y chi(y(1-y)) sum_x chi(x-y) = 0. Also sum_x chi(x) a_x = sum_y chi(y(1-y)) sum_x chi(x(x-y)) = - sum_{y != 0} chi(y(1-y)) = 1, using sum_y chi(y(1-y)) = -1; likewise for chi(1-x). Summing a_x and a_x^2 against the same expansion of 1_{D_+}, with a_0 = a_1 = -1, gives the last line. Finally S_2 = sum_{y,y'} chi(y(1-y)y'(1-y')) sum_x chi((x-y)(x-y')) = (q-1)(q-2) - [ (-1)^2 - (q-2) ] = q(q-2) - 1. QED.

All of these identities are checked in exact integer arithmetic (checker rows `sums`: `h_formula_ok`, `sumD_a_ok`, `sumD_a2_ok`, `S2_ok`, and the columns `sum_a`, `sum_a_chi`, `sum_a_om`, `a0`, `a1`).

### 4.3 The two cited inputs

- **(E1)** |W| <= 2q + 2.
- **(E2)** |R_i| <= 3 q^{3/2} + q + 2 for i = 1, 2, 3.

*Justification (cited, not re-derived).* Let F be the l-adic Legendre sheaf on U = P^1 minus {0, 1, infinity}: lisse of rank 2, pure of weight 1, tamely ramified for odd characteristic, with trace of Frobenius -a_x at x, determinant q, and geometric monodromy group SL_2 (the j-invariant is not constant; Deligne, Weil II, 3.5.5; Katz and Sarnak, Random Matrices, Frobenius Eigenvalues and Monodromy, chapter 10). Let L be the Kummer sheaf of one of the three characters chi(x), chi(1-x), chi(x(1-x)). F tensor L is geometrically irreducible of rank 2, and Sym^2 F tensor L is geometrically irreducible of rank 3, so both have H^0_c = H^2_c = 0. By the Euler-Poincare formula with tame ramification, dim H^1_c = rank times (-chi_c(U)) = rank. By Deligne's theorem the weights of H^1_c are at most 2 and 3. Hence |sum_{x in U} a_x psi(x)| <= 2q and |sum_{x in U} (a_x^2 - q) psi(x)| <= 3 q^{3/2}. Adding the two boundary points and the term q sum psi gives (E1) and (E2). The argument is field-general.

I flag this as a citation an auditor should check. Finite: (E1) and (E2) hold exactly on all 17 fields of the checker (`E1_ok`, `E2_ok`). The extreme readings are W/q = 2.00000 (to the printed digits) on seven of the nine squares and 1.99975 at p = 64013, and R_i/q^{3/2} = 1.994 at q = 199^2, so the constant 2 in (E1) is attained up to lower-order terms and the constant 3 in (E2) is within a factor 1.5. I did not find an elementary proof of (E2). The substitution x -> 1/x maps the twisted moment to itself and gives nothing.

### 4.4 Statement

**Theorem C (proved modulo (E1), (E2)).** For every odd prime power q = 1 mod 4, q >= 101,

    |e| <= 4/r,     ||M u||^2 <= 1/16 + 2/r,     m^2 <= 1/16 + 2/r,

and therefore lambda_1 <= ( e + mu + sqrt( (mu - e)^2 + 4 m^2 ) )/2. In particular, along any sequence q -> infinity, limsup lambda_1 <= Phi(limsup mu) with Phi(t) = (t + sqrt(t^2 + 1/4))/2, and Phi(t) < 1 exactly when t < 15/16. If lambda_0 -> sqrt(3)/2 (Conjecture 1.9 at a = 2), then limsup lambda_1 <= (sqrt(3)/2 + 1)/2 = 0.93302.

*Proof.* By Lemma C2 and (E1), |e| <= (2q + 8)/(16 r |D|) + 3/(2r) = (2q+8)/(4r(q-5)) + 3/(2r) <= 4/r for q >= 101. By Lemma C2, 4 sum_{D_+} a_x^2 = S_2 + R_1 + R_2 + R_3 - 4 <= q^2 + 9 q^{3/2} + q + 1 by (E2) and S_2 = q^2 - 2q - 1; -12 sum_{D_+} a_x = -3(W + 6) <= 6q - 12 by (E1); and 36|D| = 9q - 45. Hence

    16 q |D| ||M u||^2 = sum_{D_+} a_x^2 - 12 sum_{D_+} a_x + 36 |D|
                       <= (q^2 + 9 q^{3/2} + 61 q - 227)/4.

Since 16 q |D| = 4q(q-5), this gives ||Mu||^2 <= (q^2 + 9 q^{3/2} + 61 q - 227)/(16 q (q-5)). The right side minus 1/16 equals (9 q^{3/2} + 66 q - 227)/(16 q (q-5)), which is at most (9 r + 66)/(16 (q-5)) <= 2/r for q >= 101 (at q = 101: 0.1004 against 0.1990; for larger q the ratio to 2/r decreases to 9/32). Also m^2 <= ||Mu||^2. Lemma C1 gives the eigenvalue bound, and Phi is increasing in t, e and m. Since mu <= lambda_0 (Theorem B (i)), lambda_0 -> sqrt(3)/2 gives limsup mu <= sqrt(3)/2. QED.

Finite: 16 ||M u||^2 lies in [0.995, 1.040] on the eight primes and in [0.990, 1.049] on squares with r >= 59. r e lies in [-1.97, -0.96] on all 17 fields, consistent with r e = W/(4q) - 3/2 + O(1/q) and (E1). The inequality of Lemma C1 holds with the measured values (`thmC_ok`), and m^2 - (lambda_1 - e)(lambda_1 - mu) is 0.061 to 0.065 at primes: the bound has room because the top eigenvector is almost orthogonal to u (alpha^2 <= 0.0012).

Theorems B and C are complementary. C is better when mu is below about 0.9 (it gives 0.933 at the conjectured edge, B gives 0.9885). B is the only one that works for mu near 1 (C needs mu < 15/16).

**What would be needed for the sharp statement lambda_1 - lambda_0 -> 0.** The eigenvalues of M above lambda_0 solve 1 = (|D|/r) <u, (lambda - M_0)^{-1} u> with M_0 = M - J_D/r. The spectral measure of M_0 at u has mass 1 - O(1/q) near -|D|/r and mass about 1/q in the bulk, where it is the spectral measure of the vector M u. Excluding a J-outlier strictly above the bulk edge needs the Stieltjes transform of that bulk part, that is all fixed moments <M u, M_0^k M u>. Those are necklace sums of the type in Conjecture 1.14 and are not available. This is not needed for U.

## 5. Theorem D: strictness at primes, and U as a quantitative Chebotarev statement (proved here)

**Theorem D.** Let p = 1 mod 4 be prime and X a subset of F_p with |X| <= (p+1)/2. Then -1 < lambda_min(T_X) and lambda_max(T_X) < 1. In particular lambda_max(M_p) < 1 and lambda_min(T_{D_-}) > -1 for every such prime.

*Proof.* For a in F_p let e_a(x) = exp(2 pi i a x/p). Then (T e_a)(x) = r^{-1} sum_y chi(x-y) e_a(y) = e_a(x) r^{-1} sum_z chi(z) e_a(-z) = chi(a) e_a(x) for a != 0, by the evaluation sqrt(p) of the quadratic Gauss sum for p = 1 mod 4 and chi(-1) = 1; and T e_0 = 0. So with f^(a) = sum_x f(x) e_a(-x),

    <f, T f> = p^{-1} sum_{a != 0} chi(a) |f^(a)|^2,    ||f||^2 = p^{-1} sum_a |f^(a)|^2.     (5.1)

If f is supported on X, ||f|| = 1 and <f, T f> = 1, then f^ vanishes off the set Q of nonzero squares, so |supp f| + |supp f^| <= (p+1)/2 + (p-1)/2 = p. This contradicts the Chebotarev-Tao uncertainty principle |supp f| + |supp f^| >= p + 1 for nonzero f on Z/p (Tao, An uncertainty principle for cyclic groups of prime order, Math. Res. Lett. 12 (2005); equivalently Chebotarev's theorem that every minor of the Fourier matrix of prime order is nonzero). The compression T_X is a finite symmetric matrix, so its top eigenvalue is attained and is therefore strictly below 1. The case -1 is the same with the nonsquares. QED.

**On squares Theorem D is false as a statement about T**: (1.1) is an exact +1 eigenvector whose support, up to a constant function, has r points. The uncertainty principle on (Z/r_0)^2 is only |supp f| |supp f^| >= q.

**Proposition D1 (U as a conditioning statement; proved here).** Let p = 1 mod 4 be prime, N the set of nonsquares, and let Phi be the ((p+1)/2) x |D_+| submatrix of the unitary Fourier matrix [p^{-1/2} e_a(-x)] with rows a in N union {0} and columns x in D_+. Let sigma be its least singular value. Then

    sigma^2 <= 1 - lambda_max(M_p) <= 2 sigma^2.

So U(c) holds if and only if sigma is bounded below uniformly in p.

*Proof.* For unit f on D_+, (5.1) gives 1 - <f, T f> = 2 tau_N + tau_0, where tau_N = p^{-1} sum_{a in N} |f^(a)|^2 and tau_0 = p^{-1} |f^(0)|^2, while ||Phi f||^2 = tau_N + tau_0. Hence ||Phi f||^2 <= 1 - <f, T f> <= 2 ||Phi f||^2, and one minimizes over f. QED.

Theorem D says sigma > 0 for each prime. It gives no rate, and none can come from Chebotarev's theorem in general: for X and Y intervals of lengths p/4 and p/2 the corresponding minor has least singular value exponentially small in p (prolate concentration). A uniform lower bound must use the arithmetic of the pair (D_+, N), and must fail for the pair on F_{r_0^2}. I know of no such quantitative theorem. The fractal uncertainty principle of Bourgain and Dyatlov is of this shape but assumes porosity at all scales, which D_+ and N do not have.

## 6. Proposition E: what the trace method cannot do

**Proposition E.** Let q = 1 mod 4 be an odd prime power and k >= 1.

(a) (Proved here.) tr M^2 = |D|(|D|-1)/q, and tr M^{2k} >= |D| ((|D|-1)/q)^k. Consequently the bound lambda_1 <= (tr M^{2k})^{1/(2k)} can give lambda_1 <= 1 - c only if

    k >= log|D| / ( log( q/(|D|-1) ) + 2 log(1-c) ) >= log|D| / log 4 - O(1).

(b) (Proved here.) If q = r_0^2 then tr M^{2k} >= (1 - 3/r)^{2k} >= 1 - 6k/r.

(c) (Accounting, following Kunisky's Section 7.) Expanding the indicator of D_+ as (1 + chi(x))(1 + chi(1-x))/4 writes tr M^{2k}, up to boundary terms at x_i in {0, 1}, as (16 q)^{-k} times the sum of the 16^k necklace sums Sigma(Z_1, ..., Z_{2k}) with Z_i a subset of {0, 1}. For U one needs this total to be at most (1-c)^{2k}, which at the degree required by (a) is a negative power of q. So the average of the 16^k signed sums must be smaller than q^k (1-c)^{2k}, below the square-root-cancellation size q^k of a single generic sum in 2k variables. This is cancellation among the sums, not within them.

*Proof of (a).* tr M^2 = q^{-1} #{(x,y) in D^2 : x != y}. The eigenvalues lambda_i of M satisfy sum lambda_i^{2k} >= |D| ( |D|^{-1} sum lambda_i^2 )^k by the power mean inequality. If tr M^{2k} <= (1-c)^{2k} then |D| ((|D|-1)/q)^k <= (1-c)^{2k}; take logarithms. *Proof of (b).* The normalized indicator of F_{r_0} \ {0,1} is supported on D_+ and has Rayleigh quotient (r-3)/r (R324; checker rows `subfield`), so lambda_1 >= 1 - 3/r, and tr M^{2k} >= lambda_1^{2k}. QED.

**Consequence.** Let B(q, k) be any upper bound for tr M_q^{2k} obtained by bounding each necklace sum by an estimate that holds over every finite field of odd characteristic with the same constants. Weil's bound, Deligne's bound, Katz's bounds for monomials in Gauss sums, and every exact evaluation of a degenerate sum by identities such as sum_x chi((x-y)(x-y')) = -1 are of this kind. Then B(r_0^2, k) >= 1 - 6k/r by (b). Such a bound depends on q only through its size, so it cannot be at most (1-c)^{2k} at primes of the same size once k is at the degree required by (a). So:

- the trace method with term-by-term Weil-Deligne-Katz bounds cannot prove U at any degree;
- the moment it cannot control is the first one that matters, k of order log q, where the 16^k = q^{O(1)} sums must cancel against each other;
- this cancellation among sums is provably absent on squares, so it is not a field-general phenomenon and cannot follow from a field-general equidistribution theorem.

Checker rows `trace` list the least k allowed by (a): 8 to 10 for c <= 0.1 at q = 128021 and 256021. With the conjectured bulk edge in place of the power mean the degree becomes log|D| / (2 log((1-c)/0.866)), about 57 to 60 at c = 0.05.

**Kunisky's a = 1 proof is not a template for an edge upper bound (read at source).** At a = 1 the localization is circulant on the multiplicative group, its eigenvalues are explicit Jacobi-type sums, and the necklace sums reduce to sum_psi J(chi, psi)^k, bounded by Katz's theorem; this proves the bulk law (arcsine, KM(2)). For the edge, his proof of the "<=" direction is the single line -lambda_min(A_{G_{p,{z}}}) <= ||A_{G_{p,{z}}}|| <= ||A_{G_p}||, the trivial compression bound read off the Paley spectrum, and the Remark after it explains that at a = 1 the edge of the localization coincides with the edge of the full graph. At a = 2 the conjectured edge sqrt(3)/2 is strictly inside the trivial bound 1, so the a = 1 argument has no analogue. His Section 7 states the requirement at a >= 2 as a trace bound with k >> log N and total error exp(o(k)) (through Theorem 1.12 of his companion paper), observes that Conjecture 1.14 cannot supply it, and asks for "soft" square-root cancellation among necklace sums. Proposition E (b) adds the control: on squares that cancellation fails. His Appendix B.1 proves only the single degree 2 sum with all Z_i = {z, z'}, by reduction to degree 1.

## 7. Finite checks

Checker: [paley-325-a2-spectral-edge-check.py](paley-325-a2-spectral-edge-check.py), saved output [paley-325-a2-spectral-edge-check.jsonl](paley-325-a2-spectral-edge-check.jsonl). It is self-contained. Fields: primes 1009, 4001, 9001, 16001, 32009, 64013, 128021, 256021 and squares of 11, 19, 31, 59, 61, 101, 103, 199, 307. Eigenvalues are dense for sizes up to 2500 and Lanczos (scipy `eigsh`, deterministic start vector, tolerance 1e-9) above; they are binary64 diagnostics rounded to six decimals. The `sums` rows are exact integers.

Ordinary orientation (D_+), top of M:

| q | lambda_1 | lambda_2 | lambda_0 | mu | r e | 16 norm(Mu)^2 | alpha^2 | Thm B bound | Thm C bound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 0.819481 | 0.819481 | 0.819481 | 0.819481 | -1.777 | 1.0399 | 0.000000 | 0.9846 | 0.8852 |
| 4001 | 0.875339 | 0.859702 | 0.874491 | 0.874448 | -1.399 | 1.0102 | 0.001127 | 0.9893 | 0.9396 |
| 9001 | 0.873184 | 0.863482 | 0.873176 | 0.873176 | -1.711 | 1.0179 | 0.000012 | 0.9891 | 0.9393 |
| 16001 | 0.863469 | 0.862867 | 0.863469 | 0.863469 | -1.961 | 1.0346 | 0.000001 | 0.9883 | 0.9315 |
| 32009 | 0.870227 | 0.869243 | 0.870203 | 0.870203 | -1.512 | 0.9999 | 0.000034 | 0.9889 | 0.9363 |
| 64013 | 0.872778 | 0.871218 | 0.872777 | 0.872777 | -1.000 | 1.0071 | 0.000000 | 0.9891 | 0.9395 |
| 128021 | 0.868131 | 0.867300 | 0.868101 | 0.868101 | -1.639 | 1.0077 | 0.000043 | 0.9887 | 0.9351 |
| 256021 | 0.867271 | 0.866020 | 0.867271 | 0.867271 | -1.066 | 0.9952 | 0.000000 | 0.9886 | 0.9337 |
| 11^2 | 0.951403 | 0.709150 | 0.946377 | 0.944584 | -0.966 | 1.2402 | 0.007206 | 0.9954 | 1.0083 |
| 19^2 | 0.975956 | 0.874401 | 0.973225 | 0.972698 | -0.989 | 1.3067 | 0.003593 | 0.9977 | 1.0447 |
| 31^2 | 0.981857 | 0.874784 | 0.978647 | 0.978259 | -0.996 | 1.1232 | 0.003850 | 0.9981 | 1.0426 |
| 59^2 | 0.990939 | 0.886499 | 0.989238 | 0.989132 | -0.999 | 0.9946 | 0.001967 | 0.9991 | 1.0473 |
| 61^2 | 0.990031 | 0.873746 | 0.987817 | 0.987679 | -1.968 | 1.0486 | 0.002486 | 0.9989 | 1.0474 |
| 101^2 | 0.994576 | 0.876076 | 0.993461 | 0.993421 | -1.039 | 0.9901 | 0.001254 | 0.9994 | 1.0516 |
| 103^2 | 0.994756 | 0.887922 | 0.993694 | 0.993656 | -1.000 | 1.0344 | 0.001197 | 0.9995 | 1.0543 |
| 199^2 | 0.997316 | 0.893925 | 0.996759 | 0.996749 | -1.000 | 1.0304 | 0.000620 | 0.9997 | 1.0573 |
| 307^2 | 0.998250 | 0.887356 | 0.997879 | 0.997875 | -1.000 | 1.0196 | 0.000411 | 0.9998 | 1.0579 |

Reversed orientation (D_-), top of -T_{D_-}:

| q | lambda_1 | lambda_2 | lambda_0 | mu | 16 norm(Mu)^2 | alpha^2 |
|---|---:|---:|---:|---:|---:|---:|
| 1009 | 0.857389 | 0.849126 | 0.857389 | 0.857389 | 1.0025 | 0.000000 |
| 4001 | 0.860374 | 0.857395 | 0.860363 | 0.860363 | 1.0006 | 0.000015 |
| 9001 | 0.867129 | 0.863659 | 0.867068 | 0.867066 | 0.9958 | 0.000084 |
| 16001 | 0.865081 | 0.862087 | 0.865056 | 0.865056 | 0.9895 | 0.000034 |
| 32009 | 0.865636 | 0.864424 | 0.865636 | 0.865636 | 1.0005 | 0.000000 |
| 64013 | 0.868817 | 0.866960 | 0.868817 | 0.868817 | 0.9979 | 0.000000 |
| 128021 | 0.867116 | 0.865908 | 0.867113 | 0.867113 | 0.9976 | 0.000003 |
| 256021 | 0.866021 | 0.865775 | 0.866020 | 0.866020 | 1.0017 | 0.000001 |
| 11^2 | 0.858249 | 0.754449 | 0.858249 | 0.858249 | 1.0490 | 0.000000 |
| 19^2 | 0.854346 | 0.839998 | 0.854346 | 0.854346 | 0.9426 | 0.000000 |
| 31^2 | 0.888682 | 0.867155 | 0.888682 | 0.888682 | 0.9757 | 0.000000 |
| 59^2 | 0.864594 | 0.862659 | 0.864594 | 0.864594 | 1.0064 | 0.000000 |
| 61^2 | 0.870204 | 0.865104 | 0.870204 | 0.870204 | 0.9881 | 0.000000 |
| 101^2 | 0.871167 | 0.867407 | 0.871149 | 0.871148 | 1.0049 | 0.000025 |
| 103^2 | 0.877061 | 0.872228 | 0.877061 | 0.877061 | 0.9900 | 0.000000 |
| 199^2 | 0.877780 | 0.872805 | 0.877780 | 0.877780 | 0.9903 | 0.000000 |
| 307^2 | 0.871107 | 0.870424 | 0.871107 | 0.871107 | 0.9936 | 0.000000 |

Exact character sums:

| q | W/q | R_1/q^{3/2} | R_3/q^{3/2} | max abs(a_x) / (2r) |
|---|---:|---:|---:|---:|
| 1009 | -1.10803 | -0.1259 | -0.1259 | 0.9759 |
| 4001 | 0.40040 | 0.0339 | 0.0339 | 0.9960 |
| 9001 | -0.84413 | 0.3938 | 0.3938 | 0.9803 |
| 16001 | -1.84376 | 1.2978 | 1.2978 | 0.9882 |
| 32009 | -0.04742 | -0.0803 | -0.0803 | 0.9893 |
| 64013 | 1.99975 | 0.5762 | 0.5762 | 1.0000 |
| 128021 | -0.55571 | 0.8765 | 0.8765 | 0.9978 |
| 256021 | 1.73596 | -0.8191 | -0.8191 | 0.9981 |
| 11^2 | 2.00000 | 0.4545 | 0.4538 | 1.0000 |
| 19^2 | 2.00000 | 1.6651 | 1.6650 | 1.0000 |
| 31^2 | 2.00000 | 1.1084 | 1.1084 | 1.0000 |
| 59^2 | 2.00000 | -0.1896 | -0.1896 | 1.0000 |
| 61^2 | -1.86993 | 0.6509 | 0.6509 | 1.0000 |
| 101^2 | 1.84315 | -0.3901 | -0.3901 | 1.0000 |
| 103^2 | 2.00000 | 1.1328 | 1.1328 | 1.0000 |
| 199^2 | 2.00000 | 1.9940 | 1.9940 | 1.0000 |
| 307^2 | 2.00000 | 1.9913 | 1.9913 | 1.0000 |

Readings.

- Every `_ok` flag in the saved output is true: Theorem A on the top eigenvector and on u; the order mu <= lambda_0 <= lambda_1; relation (3.2); the bounds of Theorems B and C; Lemma C2; (E1), (E2); the Hasse bound; (1.1) on every square.
- At primes lambda_1 - mu is at most 0.0009 and alpha^2 at most 0.0012: no outlier in the all-ones direction, as Theorem B requires and far inside its constant. Entries with alpha^2 = 0 are eigenvectors in a nontrivial isotypic component of the symmetry group generated by x -> 1-x and x -> 1/x, which preserves D_+ and commutes with M.
- On ordinary squares the outlier survives centring (mu within 0.007 of lambda_1) and Theorem C's bound exceeds 1, as it must.
- R_1 = R_2 exactly (the substitution x -> 1-x), and R_3 agrees with them to about 1e-3 in the normalized units. I have no proof of the near-equality with R_3 and do not use it.
- These are finite readings. They do not show that the limit is sqrt(3)/2 or that U holds.

Replay from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-325-a2-spectral-edge-check.py > research/paley-325-a2-spectral-edge-check.jsonl
```

The saved run took 3 min 55 s of wall time (226 s CPU) on this machine. A second full run, piped through `cmp` against the saved file, reproduced all 78 lines byte for byte (4 min 4 s). SHA-256: checker fb072dbc8aecc517581ca72dea2b3ec2d99df92905651c8c0b03265ec15cdbe2, saved output f520a83db3ec01277d027da2ea9a345681e3009ea804e907f68f2272dce9786d.

## 8. What is and is not established

| Statement | Status |
|---|---|
| U(c) for all large primes | **Open.** Not proved here |
| lambda_2 <= 1 - c; U on a positive-density subfamily; a moment bound at degree k(p) -> infinity | Not obtained. Each needs the same missing input |
| Theorem A, Theorem B, Corollaries B1 and B2, Lemma C1, Lemma C2, Theorem D, Proposition D1, Proposition E (a), (b), identity (1.1) | Proved here, unaudited. A, B, C1, C2, E are field-general; D and D1 are for primes |
| Theorem C | Proved modulo the cited inputs (E1), (E2); both verified exactly on 17 fields |
| Conjecture 1.9 at a = 2 implies U(c) for c < 0.0114 (and limsup lambda_1 <= 0.9330 modulo (E1), (E2)) | Conditional on an open conjecture |
| Edge readings, absence of an outlier at primes up to 256021 | Finite, binary64 |
| Proposition E (c) and the "Consequence" | An accounting of a method, not a theorem about U. It rules out a class of proofs, not the statement |

Remaining gap, stated precisely. By Corollary B1 and Proposition D1 the following are equivalent, and one of them must be proved: (i) U(c); (ii) limsup mu < 1; (iii) limsup lambda_0 < 1, the non-sharp "min" half of Kunisky's Conjecture 1.9 at a = 2; (iv) a uniform lower bound for the least singular value of the Fourier minor with rows N union {0} and columns D_+. The proof must use an input that fails on F_{r_0^2}. The only such inputs I know are Chebotarev-Tao (exact, no rate), Stepanov's method as in Hanson-Petridis (exact cliques only; by R324 Proposition D, U would give a robust version), Burgess-type bounds, and sum-product estimates (designed for small sets, not for sets of density 1/4). None of them is known to give (iv).

## 9. Recommendation

1. Record Theorems A to D and Proposition E for audit. The audit should check the proofs of A, B and C1 line by line, the citation behind (E1) and (E2), and the correction to the R324 audit's section 3.1 item 2.
2. Keep the dispersion route paused. This round removes one item from the R324 reopening condition (the all-ones direction is now handled: U is equivalent to the centred edge), but the edge itself is open and sits exactly at a published conjecture.
3. Do not assign a trace-method proof of U. Proposition E shows that the plan in the R325 brief cannot work with field-general character-sum bounds, and that the square control already refutes the needed cancellation.
4. If the user wants one more probe on this route, the well-posed question is (iv): is there any quantitative Chebotarev-type theorem for the pair (D_+, N), or for pseudorandom pairs of densities 1/4 and 1/2 in Z/p, in the literature? That is a literature question with a yes or no answer, not a proof round.
