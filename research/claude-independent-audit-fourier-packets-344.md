# R344: independent audit of the signed multiplicative Fourier packets report

Auditor: Claude subagent (Opus 5.5), independent auditor of round 344, brief `coordination/missions/round-344/audit-344.brief.md`. I took no part in the round. This is an agent audit. It is not a human acceptance and not a mathematical certification.

Audited report: `research/gpt-fourier-packets-344.md` (SHA-256 4b815b2d33d05cb51efe1ff538abe3d5ac3b2560ee5a98907635c20ccfb434ed). Its body is identical to the raw output `coordination/drafts/round-344-gpt-fourier-packets-raw-output.md` (SHA-256 df100c2e173abff3c05f2cfd647e28404fc547282f6c5b0b7c8d5550ca7dc1d0) apart from the added header line. The sources named in the mission export have the bytes listed there (checked: `research/fourier.md` ce9f0f27..., `research/claude-a2-spectral-edge-325.md` 8d065181..., `research/gpt-weighted-redei-342.md` e38bfbc8..., `research/gpt-independent-audit-scale-barrier-343.md` 41909e5d..., `research/claude-route-status-audit-332.md` 9b5d9784..., `research/claude-independent-audit-weighted-redei-342.md` 989345c9...).

Notation as in the report: r = sqrt p, Q the nonzero squares, n = |Q| = (p-1)/2, w(u) = chi(1-u) on Q, H = X_4 the nonzero fourth powers, m = |H| = (p-1)/4, C = aH with a in Q \ H, X = C \ {z}, k = floor((r+1)/4).

## Verdict per claim

| Claim | Verdict |
|---|---|
| 1. Family and target (Section 2) | **Accept, with one wording correction.** The family, the constant 0.99, the comparison with the recorded bounds and the stated mechanism are correct. Section 1's phrase "distinct ordered ratios ... counted with multiplicity" should read "ordered pairs of distinct points whose ratio lies outside X". The target inequality is neither proved nor refuted on the genuine D by this round. |
| 2. Coset mask passes (1) (Section 4.1) | **Accept.** Exact and elementary; |X| = (p-5)/4; v(v-2)/2 >= 0.06 v(v-1) exactly for v >= 3. |
| 3. Positive proportion of near-one quartic modes (Section 4.2) | **Accept, with a sharpening.** The eigenvalue formula holds for every nontrivial character of H: the four excluded full-field characters are exactly the four extensions of the trivial character of H. The citation is correctly scoped (Kunisky Theorem 3.9 as restated from Katz 9.6, with "not all exponents zero" added, which Kunisky's display omits). |
| 4. Spread signed packets on X; spread signed packets on D (Section 4.3) | **Accept.** All constants check. On D the claim is existence of spread signed members of the family; it says nothing about their quotient, and the report says so. |
| 5. Square failure (Section 4.4) | **Accept.** The packet identity f_D = (1/2) 1_D (h 1_B - 1) is exact; it needs r = 1 mod 4 (which the report assumes) so that k = (r-1)/4 equals the number of nonreal pairs in the annihilator. Numerically r(1 - RQ) is about 1.03 to 1.18 for r = 13 to 53. |
| 6. Identity (3), failure point, scope (Section 4.5) | **Identity accepted; scope accepted with two corrections.** (a) The sentence "applying the same test to a union also gives a lower, not an upper, constraint" is true only for the one-sided form. The two-sided form actually proved in R342 B2 (1) does give an upper bound on the mixed term through the union; that bound is however no better than the trivial one beyond about r points (Section 3 below). (b) The refuted class is in fact slightly wider than stated: the coset model also satisfies the genuine two-sided B2 (1) read as a statement about kernel signs (it is ambient), so the class "genuine T, ambient B2 in sign form, one-sided ratio deficit of the support mask" is refuted. |
| 7. Verdict: stop the one-sided method as a stand-alone bridge | **Accept.** I add a scale statement: the only mechanism on record for turning counts at the square-root scale into a bound on a quadratic form (sampling and averaging) loses a factor (N-1)/(s-1), about 0.24 sqrt p at N = |D| and s = 1.03 r, whatever the counts are. |

## 1. Cited inputs

**Kunisky, arXiv:2303.16475, Theorem 3.9** (read from the arXiv HTML version, 2026-12-12). Setting: the prime field F_p, p = 1 mod 4 assumed throughout the paper. For distinct multiplicative characters phi_1, ..., phi_s of F_p^* and integers m_i, the sum over psi in the full character group minus {conj phi_1, ..., conj phi_s} of the product of normalized Gauss sums g(phi_i psi)^(m_i) has modulus at most (sum |m_i|) sqrt p + 2s. It is attributed to Katz [Kat88, Theorem 9.6]. The display places no condition on the exponent vector; it is false for the zero vector (the sum is then about p), so "not all m_i zero" must be added, as the R343 line S audit already noted and as the R344 report does. The shifts may be any distinct characters of F_p^*, so they may depend on p; the bound is uniform. Proposition 3.10 (Jacobi sum as a Gauss quotient when phi, psi, phi psi are nontrivial) and Proposition 3.8 (G(chi) = sqrt p at p = 1 mod 4) are as used.

**Katz, Gauss Sums, Kloosterman Sums, and Monodromy Groups, Ch. 9, Theorems 9.5 and 9.6.** I could not read the original: the PDF at the author's site is a scanned image and no renderer was available. I rely on Kunisky's restatement above and on the R343 line S audit (Section 3), which reports the original as checked: field size tending to infinity, a fixed nontrivial additive character, distinct multiplicative shifts, the inverses of the shifts excluded, and a nontrivial torus monomial. The R344 application needs only the prime-field case with four fixed-pattern shifts (1, chi, rho, rho^3) and fixed exponent vectors (a, -a, b, -b), (a, b) not (0, 0); the excluded characters are {1, rho^3, chi, rho} = the four extensions of the trivial character of H. This is within Kunisky's statement.

**Finite check of the cited bound** (script below): for all (a, b) with |a|, |b| <= 3, not both zero, the observed |sum| is at most 0.13, 0.19 and 0.33 of the bound (2|a| + 2|b|) sqrt p + 8 at p = 4001, 9973, 10009.

The Weyl criterion with this uniform O(1/sqrt p) bound gives weak convergence of the empirical law of (z_1, z_2) to Haar measure on the 2-torus, hence positive limiting mass on every open set; this is all Section 4.2 uses.

## 2. Proofs line by line

**4.1.** Ratios of two points both in H or both in C lie in H, and H is disjoint from X. The ordered off-diagonal mass is s_0^2 + s_1^2 - sum h^2 >= s^2/2 - sum h^2. Deleting z only removes ratios from X. Correct for every nonnegative weight. Finite check: the weighted inequality with mask X holds with positive margin on 20 random weights at each prime; ratio fractions for random A in X_4 and in C at v = ceil(0.99 r) and 2r are exactly 1.000 outside X and 0.000 inside X.

**4.2, eigenvalue formula.** For x, y in H, chi(x - y) = w(y/x), so T_H is multiplicative convolution and the characters xi of H are eigenvectors with eigenvalue (1/r) sum_{u in H} w(u) xi(u). Expanding 1_H = (1/4) sum_j rho^j on F_p^* gives (1/(4r)) sum_j J(psi rho^j, chi), and J(alpha, chi)/r = gamma(alpha)/gamma(alpha chi) when alpha, alpha chi are nontrivial. The terms j and j + 2 are reciprocal unit complex numbers, hence conjugate; the eigenvalue is (1/2)(Re z_1 + Re z_2). The formula fails only when psi rho^j is in {1, chi} for some j, that is psi in {1, rho, chi, rho^3}, exactly the extensions of the trivial character of H. So the formula holds for **every nontrivial** character of H. Checked to 2e-15 at three primes against the FFT transform, and the FFT transform against a direct eigensolver to 8e-15.

**4.2, counting.** Fibers of restriction have size 4; conjugate characters have the same eigenvalue (w is inversion invariant on Q); at most two real characters of H. Since k = o(m), the k-th best pair exceeds 1 - eps eventually for every eps. Orthogonality of the 2k distinct characters on H gives quotient equal to the arithmetic mean of the k eigenvalues for every phase choice. Dilation by a in Q preserves T. All correct. Finite: the quotient on C equals the mean to machine precision for all six phase choices at each prime.

**Orthogonality.** On C the 2k restricted characters are exactly orthogonal. On X they are not (each inner product changes by one term of modulus 1 against norm m); the report correctly handles deletion by perturbation instead. On D they are not orthogonal: the Gram entries are 2 hat(1_D)(psi_i conj psi_j) = hat w - 1, of modulus at most (r+1)/2, against diagonal |D|. The bound is attained in the data (max off-diagonal / |D| = 0.0322 = (r+1)/(2|D|) at p = 4001); the Gram matrix divided by |D| has spectrum in [0.78, 1.22] at p = 4001 and [0.80, 1.18] at p = 10009. With 2k about r/2 entries per row of size up to (r+1)/2, a Gershgorin bound would allow off-diagonal mass comparable to the diagonal, so near-orthogonality on D is not provable this way. The report's D statement does not use orthogonality: E Z = dk/2 holds pointwise. Correct.

**4.3, fourth moment.** At fixed x the k cosines are independent, centered, E cos^2 = 1/2, E cos^4 = 3/8, so E f^4 = 3k/8 + 3k(k-1)/4 <= 3k^2/4. Then sum_C f^4 <= 3mk^2/4 for some choice, and Cauchy-Schwarz gives ||1_B f||^2/||f||^2 <= sqrt(3b/m). Correct. Deletion: |f(z)|^2 / ||f||^2 <= sqrt(3/m) (also <= 2k/m trivially). Both signs: if f_C 1_X were one-signed, the mean-zero condition gives ||f_C 1_X||_2 <= ||f_C 1_X||_1 = |f_C(z)|, so |f_C(z)|^2 >= ||f_C||^2/2, contradicting (2) once sqrt(3/m) < 1/2. Correct. The decay of (2) is only p^(-1/4): the bound at b = 1.03 r is 0.44 at p = 4001 and 0.35 at p = 10009; the observed top-block fractions are 0.30 to 0.34 and 0.23 to 0.26.

**4.3, packets on D.** Paley-Zygmund gives P(Z >= dk/4) >= 1/12; Markov gives P(sum f^4 > 12 dk^2) <= 1/16; both hold with probability >= 1/48. Then (2) holds with sqrt(192) in place of sqrt 3. Hoelder gives sum |f| >= Z^(3/2)/(sum f^4)^(1/2) >= d sqrt k/(8 sqrt 12). The mean bound |sum_D f| <= k(r+1)/2 uses 2 hat(1_D)(eta) = hat w(eta) - 1 and |hat w| <= r for nontrivial eta on Q (operator norm of T_Q). Correct.

**4.4.** B = F_r^* has index h = (r+1)/2 in Q, odd when r = 1 mod 4, so the annihilator has (h-1)/2 = (r-1)/4 = k nonreal pairs. The sum of the annihilator is h 1_B; subtracting the trivial term and halving gives the identity. D cap B = F_r \ {0, 1}, and every difference in F_r is a square of F_{r^2}, so RQ(1_{D cap B}) = (r-3)/r. The leading term has norm of order r^(3/2), the correction of order r; contraction gives RQ -> 1. Correct. Finite (exact field arithmetic, binary64 linear algebra): the identity holds to 1.6e-12 for r = 13, 17, 29, 37, 41, 53; RQ(f) = 0.909, 0.936, 0.964, 0.972, 0.974, 0.981, so r(1 - RQ) = 1.18, 1.09, 1.06, 1.03, 1.05, 1.03 (the full packet beats its leading term). For r = 3 mod 4 the annihilator contains a real character and k = (r+1)/4 exceeds the number of nonreal pairs; the report's restriction to r = 1 mod 4 is needed but sufficient (a cofinal family of squares).

**4.5, identity (3).** For distinct x, y in Q, y/x is in Q \ {1}, so w(y/x) = +-1 and w = 1 - 2K off the diagonal; T and K vanish on the diagonal. K is symmetric because D is inversion invariant (chi(1 - 1/x) = chi(x - 1) = chi(1 - x) for x in Q). Expanding K[f, f] with f = f_+ - f_- gives (3). Correct for every q = 1 mod 4 and every f supported on Q. Finite residual at most 2e-8 on all tested packets.

**Rate.** The report's rate limitation is correct as a statement of what is proved: the fixed-eps argument excludes any fixed gap, not a loss of order omega(p^(-1/2)). With the explicit bound of Theorem 3.9 and Fejer smoothing one gets a power rate as in the R343 line S audit, Section 3; I did not optimize it. Finite and heuristic: the Haar heuristic at scale 1/r predicts r(1 - mean of the best k eigenvalues) close to pi and r(1 - k-th best) close to 2 pi; observed 2.52 / 5.43 (p = 4001), 4.10 / 6.84 (9973), 3.85 / 7.94 (10009). If the heuristic holds at that scale, the coset model would also defeat the one-sided method at the L343 rate. This is evidence only.

## 3. Scope of the barrier

**What the construction refutes.** The coset model is the quartic control of R343 dilated by a square: T_C is unitarily equivalent to T_H. The spectral question is invariant under x -> ax for a in Q, but the one-sided ratio test of the support mask is not: H fails it and aH passes it. Hence no argument of the form "the support mask S passes the one-sided ratio test, therefore lambda_max(T_S) <= 1 - c" can be valid, by any method, since it would apply to aH and so to H. The model keeps the genuine T, the genuine kernel signs (so identity (3) with mask D, the contraction, the one-anchor bound for subsets of Q, and every ambient statement including B2 (1) to (4) in sign form) and the exact size |D|.

**Two-sided form.** R342 B2 (1) proves that both signs occur in proportion at least 0.06. There are two readings.
- As a statement about kernel signs (ratio mask D, any A in Q): it is ambient and holds verbatim for subsets of X and of X_4. The coset model satisfies it, so it is covered; R343's relaxed-list quartic control already covered it.
- As a property of the support mask (for every A in Q, at least 0.06 v(v-1) pairs with ratio in S and at least as many outside S): the coset fails the inside half (A in H). So the barrier does **not** cover this reading. Every union of cosets of a subgroup of order at least 0.99 r fails it the same way, so no subgroup-structured countermodel exists for it; I have no countermodel and no proof.

**Correction to Section 4.5.** For indicator levels A_+, A_- of sizes v/2, the two-sided union test gives K[A_+ cup A_-] <= 0.94 v(v-1), hence an upper bound on the mixed term. Combined with the self-pair lower bounds it yields r<f, Tf> <= 1.76 v^2 + O(v), weaker than the trivial r<f, Tf> <= v(v-1); the trivial bound on the mixed term with the self-pair deficits gives RQ <= 0.94 v/r + O(1/r). The self-pair deficits apply only to levels of at least 0.99 r points, so v >= 1.98 r, and there both bounds already exceed 1. So the report's conclusion stands, but the reason is scale, not the direction of the inequality.

**Other recorded properties of D exclude the coset.** For the order-two character eps of Q/H, sum_X eps = -|X|, against |hat(1_D)| <= (r+1)/2 from 2 1_D = 1 + w - delta_1. The row-sum variance m^2 = 1/16 + O(r^(-1)) of the R343 line S audit (item 3) is 0 on C and O(1/p) on X. The two-sided support-mask test fails. The second anchor (D = Q cap (1 - Q)) fails. This limits the barrier to methods that use the one-sided count and nothing that sees these properties; it does not invalidate it, and the report states the Fourier exclusion itself (Section 5). It matters for the route: a successful method must use the multiplicative Fourier identity or the defining relation of D, both of which hold at squares, together with a prime-specific input. That is the conjunction already identified in R343; the round adds no estimate for it.

**Can fixed-proportion pair counts bound a signed form on vectors spread over about p/4 points?** Through the only mechanism on record, no. Let f be supported on N points and suppose every sub-support S of size s satisfies <f 1_S, T f 1_S> <= beta ||f 1_S||^2 (R342 B2 (4) gives beta = 0.995 for s <= 1.03 r). Averaging over uniform S (zero diagonal) gives E<f 1_S, T f 1_S> = s(s-1)/(N(N-1)) <f, Tf> and E||f 1_S||^2 = (s/N)||f||^2, hence

    <f, Tf> <= beta (N-1)/(s-1) ||f||^2.

At N = (p-5)/4 and s = 1.03 r this is about 0.24 sqrt p times the trivial bound ||M|| <= 1. Any statement that bounds the form by a fixed fraction of sum_{x != y} |f(x) f(y)| (which is what a fixed-proportion pair count controls) loses the same factor N/r for flat vectors. The loss sets in at support size about r. To be useful at N of order p, a pair-count statement would have to beat the operator bound sum_{A x A} chi(x - y) <= r|A| at density scale, which is an indicator form of the edge problem itself. I state this as a limitation of the mechanism, not a theorem about every conceivable use of the counts.

## 4. Controls and filters

- **Squares:** the target fails (claim 5, proved and checked). The barrier itself holds over squares too; a countermodel need not fail there.
- **Quartic block X_4:** the target fails on H itself (Section 4.2), unconditionally at every large prime; this is the relaxed-list R343 result in packet form.
- **Intervals:** the report leaves the comparison open. Numerically the same family is far from the edge on the interval [1, (p-5)/4]: random-phase RQ median 0.019, 0.007, 0.007 and maximum over the whole span of the selected modes 0.18, 0.15, 0.15, while lambda_max(T_I) is 0.999. So the interval is not a failing control for this family. It does not matter for a barrier; for a positive route the brief's requirement ("fail or unproved") is met by "unproved".
- **Genuine D (finite only):** the same packets have RQ 0.42 to 0.52 over 200 random phases at p = 4001 and 0.44 to 0.51 at p = 10009; the maximum over the whole real span of the 2k selected functions (all amplitudes) is 0.60, 0.58, 0.59; with the k best characters of Q itself instead, 0.62, 0.61, 0.60. lambda_max(M) = 0.875, 0.853, 0.854. Single restricted characters give RQ = Lambda_Q/2 within 0.011, consistent with the R343 line S audit (item 4). So the report's target inequality (b) holds on D with a wide margin at these primes; this is finite evidence and says nothing asymptotic.
- **Filters of `research/claude-route-status-audit-332.md`.** 1: the target fails at squares, so any proof of (b) must be prime-specific; the barrier need not fail there. 2: the family grows (k about r/4). 3: not used; the coset is one explicit set. 4: the fourth moment is a pointwise random-phase moment for spreading, not a trace bound. But note: an entrywise bound on the 2k x 2k cross matrix of (b) valid over all fields cannot prove (b), since the square packet reaches 1; this is the filter 4 obstruction restricted to the family. 5 to 9, 11, 12: not applicable. 10: joint equidistribution is used to find aligned angles, not repulsion. 13: the barrier is not a restatement. Inequality (b) is not a restatement of U(c) (it concerns a subspace of dimension 2k, about r/2), but I see no technique for it; see Section 6.

## 5. Numerics

Run with `/opt/homebrew/bin/python3.13` (numpy 2.4.1), binary64 linear algebra, exact integer field arithmetic for the inputs. Finite evidence only.

- `research/paley-344-audit-packets.py` (SHA-256 863a4d40e8c472cc50c1a9f24437c20be0b62127c6b8318ed088c0b482e07466), run at p = 4001, 9973, 10009 (each a few seconds).
- `research/paley-344-audit-squares.py` (SHA-256 b21779f1f403478f167aeede1e2a3b42f32a8481cb2a2996681525d401b1cb36), run at r = 13, 17, 29, 37, 41, 53.

| Quantity | p = 4001 | p = 9973 | p = 10009 |
|---|---|---|---|
| m, k, block 1.03r | 1000, 16, 65 | 2493, 25, 102 | 2502, 25, 103 |
| transform vs eigvalsh on H; formula 4.2 vs transform | 4e-15; 9e-16 | 8e-15; 2e-15 | 4e-15; 1e-15 |
| lambda_max(T_H) = lambda_max(T_X) | 0.99894 | 0.99831 | 0.99342 |
| best k pairs: min / mean eigenvalue | 0.9142 / 0.9602 | 0.9315 / 0.9589 | 0.9206 / 0.9615 |
| RQ on C (all phases) | 0.960150 | 0.958941 | 0.961486 |
| RQ on X, 4 random phases | 0.9596 to 0.9601 | 0.9585 to 0.9589 | 0.9604 to 0.9615 |
| RQ on X, all ones / aligned at z | 0.943 / 0.928 | 0.951 / 0.939 | 0.953 / 0.942 |
| top-block mass on X (random phases); bound sqrt(3B/m) | 0.32 to 0.34; 0.44 | 0.23 to 0.24; 0.35 | 0.24 to 0.25; 0.35 |
| signs on X (random phases) | about 500 / 500 | about 1250 / 1250 | about 1250 / 1250 |
| mask-X version of (3), divided by r||f||^2 | 0.016 | 0.010 | 0.010 |
| same packets on D, RQ range (200 phases) | 0.42 to 0.52 | 0.45 to 0.52 | 0.44 to 0.51 |
| D, max RQ over span (quartic modes / best Q-modes) | 0.60 / 0.62 | 0.58 / 0.61 | 0.59 / 0.60 |
| lambda_max(M) | 0.8753 | 0.8528 | 0.8538 |
| ratio fraction outside D, random A in Q, v = ceil(0.99r) | 0.48 to 0.52 | 0.49 to 0.51 | 0.48 to 0.51 |

The mask-X row shows the report's point: on the coset support every ratio is outside X, and the formula (3) with X as ratio mask gives about 1/r, not the Paley quotient 0.96. Fraction of nontrivial H-modes with eigenvalue above 1 - eps against Haar: at eps = 0.1, 0.041 / 0.033 / 0.023 observed against 0.033.

## 6. Effect on the record and route judgment

| Item | Effect (docs/ROUND_REVIEW.md) |
|---|---|
| B3, U(c) | `unchanged`. |
| R343 reopening question (ratio deficit to signed packets) | `new_obstruction`: the one-sided ratio-deficit property of the support mask, alone or with the genuine T and all ambient statements, cannot give any fixed gap (coset model, every large prime, given Katz as cited). Scope as in Section 3: the two-sided support-mask reading, the Fourier identity and the defining relation are not covered. |
| Packet inequality (b) on D | `evidence_only` at three primes (holds with margin, max over span about 0.6); proved to fail at squares (r = 1 mod 4) and on X_4 and the coset. Open. |
| Square annihilator packet | Part of the `new_obstruction`: an exact packet form of R325 (1.1) inside a growing multiplicative family. |

No item is `removed` or `weakened`. R343's coordinator record has none either, so R344 would be the second consecutive record without progress in the sense of `docs/ROUND_REVIEW.md`.

**Route judgment.** I find no question toward U(c) on record that is decidable in one round and is not a restatement under filter 13.
- The one-sided ratio method is closed by this round.
- The two-sided support-mask reading and a dilation-invariant ratio version escape the coset model, but both are pair counts of sets of about r points and fall under the scale loss of Section 3; no mechanism on record carries them to vectors spread over p/4 points.
- Inequality (b) for the specified family is the only candidate that is not a restatement: a 2k-dimensional subspace with k about r/4, false at squares and on X_4, numerically true on D. But it sits exactly at the size where field-general entrywise bounds on its cross matrix stop (at squares the cross terms add up to the full edge), so it needs prime-specific cancellation among about k^2 two-variable character sums, for which the record has no technique. I do not consider it decidable in one round.
- R342 open (6) and L343 were already judged not assignable by the R343 audit; nothing here changes that.

So the U(c) campaign should stop, per the mission's refutation branch: the user decides between a route selection for another target and a pause.

## Judgment

The report's mathematics is correct. The coset mask X = aX_4 minus a point has exactly |D| points and passes the one-sided ratio test, also in weighted form, while T_X carries signed, spread members of the specified family with quotient 1 - o(1). The eigenvalue formula, its exceptions (exactly the extensions of the trivial character of H), the Katz and Kunisky inputs with the nonzero-exponent condition, the fourth-moment spreading, the deletion step, the exact square packet and identity (3) all check, by derivation and at p = 4001, 9973, 10009 and r = 13 to 53. Two corrections. First, the two-sided B2 (1) does bound the mixed term through the union; it fails for spread vectors because of scale (a factor about 0.24 sqrt p), not because of the direction of the inequality. Second, the barrier is a dilated quartic control. It refutes every method that uses the one-sided ratio property of the support mask together with the genuine T and ambient statements. It does not reach the two-sided support-mask reading, the multiplicative Fourier identity or the defining relation of D, and other recorded properties of D exclude the coset. I accept outcome (B) as a scoped `new_obstruction`; U(c) is unchanged. On the genuine D the target inequality holds numerically with a wide margin and remains open. My route judgment is that no one-round question toward U(c) remains on record, and the campaign should stop for the user's decision.
