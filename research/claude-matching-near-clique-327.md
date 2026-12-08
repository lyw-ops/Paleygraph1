# R327: matching bad graphs (statement M1). A certified tolerant Stepanov bound and the located gap

Worker: Claude Fable 5.2 subagent, assigned by difficulty in place of the usual GPT worker (the Codex weekly quota is at its gate). This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. Date: 2026-12-08.

**Verdict: M1 is not proved and not refuted. Outcome: inconclusive.**

- **Not proved:** M1 with any constant below 1, for perfect matchings or for any other shape outside the range already covered by R326 Theorem 1.
- **Proved (Proposition R):** in every polynomial-identity scheme, the jet of the auxiliary polynomial at a point b is exactly twice the contribution of the shifts that are bad for b. At a matching this makes forced vanishing necessary as well as sufficient, and the order of vanishing at b equals the order of the partner's coefficient at b.
- **Proved (Theorem A):** a complete Stepanov proof that a set whose bad graph is a perfect matching has n < sqrt(2p-2) + 4. All points and all shifts stay in the argument, and the bad pairs are what certifies that the polynomial is not zero. The constant is sqrt(2): the black-box constant, and worse than the second moment's constant 1.
- **Proved (Lemma P):** when a point has two or more bad shifts, their contributions can cancel, but only if their total coefficient degree exceeds the order of cancellation.
- **Counts, not theorems:** three variants of the certified scheme (mixed deletion, two-clique asymmetric, larger identity range) return the same product n^2/4.
- **Conditional (Proposition C):** the forced-vanishing scheme proves n <= (1 + o(1)) sqrt(p) if a generalized span lemma (GS) holds, and n <= (1 + o(1)) sqrt(p/2) if a nonvanishing statement (NV) holds. NV for a set A is an exact reformulation of "A is excluded by this scheme", so it is not a reduction.
- **Finite, exact:** complete search for p <= 241; Theorem A replayed on genuine sets; the rank count is attained on abstract point sets; NV holds on every abstract configuration tested, down to n = 0.88 sqrt(p) at p = 1009.
- **Plain answer to the brief's question:** Theorem A is a mechanism that keeps the exceptional pairs inside a Stepanov argument, but it pays the full multiplicity for each of them and does not beat the second moment. It does not scale to bounded degree in any useful way and says nothing about the energy window. The gap is located precisely: it is the nonvanishing of the auxiliary polynomial once the coefficient degree exceeds the range of the identities.

Checker: [script](paley-327-matching-near-clique-check.py), [saved output](paley-327-matching-near-clique-check.jsonl). All arithmetic is exact, modulo primes. A second run reproduced the saved output byte for byte (about 100 seconds).

## 0. Notation and the statement

p is a prime with p = 1 mod 4, d = (p-1)/2, chi is the quadratic character, Q the nonzero squares. For A in F_p put n = |A|. A pair a != b in A is *bad* if chi(a-b) = -1. N(b) is the set of bad neighbours of b in A. K_p = (1 + sqrt(2p-1))/2.

**M1.** There is c_0 > 0 such that for all large primes p = 1 mod 4, every A in F_p with |N(a)| <= 1 for all a in A has n <= (1 - c_0) sqrt(p).

A *perfect matching* means |N(a)| = 1 for every a; then a' denotes the partner of a, and u_a = a - a'.

Known before this round (R326 and its audit):

- Hanson-Petridis (HP1): a clique X has |X|(|X|-1) <= d, so |X| <= K_p.
- Black box: if A has k bad pairs, deleting one endpoint of each leaves a clique, so n <= K_p + k. For a perfect matching this is n <= 2 K_p, about sqrt(2p).
- Second moment: n - 1 - 2E/n <= sqrt(p) with E the number of bad ordered pairs. For a matching E <= n, so n <= sqrt(p) + 3.

So M1 holds already when k <= (1 - 1/sqrt(2) - c) n, and the open range is k/n in (0.293, 0.5]. The extreme case is a perfect matching: A is the disjoint union of two cliques X and Y of size n/2 whose cross pairs are all good except a perfect matching. M1 asks for n/2 <= (1/2 - c) sqrt(p), while (HP1) gives each clique only 0.707 sqrt(p).

Derivative notation: D is d/dt. For a polynomial G divisible by (t-a)^k,

nabla_a^k G := (t-a)^{-d} D^k[(t-a)^d G] = sum_{i=0}^{k} binom(k,i) d(d-1)...(d-i+1) (t-a)^{-i} D^{k-i} G,

a polynomial, with nabla_a^k (t-a)^j = (d+j)_k (t-a)^{j-k} for j >= k, where (x)_k = x(x-1)...(x-k+1).

## 1. Controls

| Control | Prediction for M1 | What is known or measured here |
|---|---|---|
| Ordinary prime | Pass | Not proved. Exact maxima M(p) for p <= 241 (section 6): M(p)/sqrt(p) falls from 1.34 (p = 5) to about 0.71 (p near 240). M(p) exceeds sqrt(p) at p = 5, 13, 17, 37 and equals 10 at p = 101, so M1 can only hold for large p. |
| Reversed prime | Pass, equivalent to the ordinary prime | x -> t x with chi(t) = -1 exchanges "at most one nonsquare difference" with "at most one square difference" and preserves sizes. |
| Ordinary square q = r^2 | Fail | The subfield F_r has size sqrt(q) and an empty bad graph, which M1 allows. |
| Reversed square | Fail | t F_r with chi(t) = -1. |
| Odd prime powers | Pass | Nothing new. Black box with Yip's clique bound and the second moment both apply; neither gives a constant below 1. |

**Where primality must enter.** A proof of M1 has to fail on F_r inside F_{r^2}, where no point has a bad partner. So the prime-specific step is the treatment of unmatched points, that is of the clique part. In a Stepanov argument this is the nonvanishing of the auxiliary polynomial, and for cliques it is R326 Lemma 3 (the span lemma, which needs N <= p).

Theorem A below assumes that every point is matched. Its proof uses the field only through "the characteristic exceeds 4m - 1" (inverting j! and falling factorials (j)_k for j < 4m). It is therefore essentially field-general, and no perfect-matching counterexample on squares is known to me. This is consistent with its constant being above 1. I did not test perfect matchings on squares.

## 2. Proposition R: what an identity scheme sees at a bad pair

Fix kappa >= 1 with kappa <= d and kappa <= p, and polynomials G_a (a in A), each divisible by (t-a)^kappa. Put

F(t) = sum_{a in A} G_a(t) ((t-a)^d - 1),   R_k(t) = sum_{a in A} (nabla_a^k - D^k) G_a  (0 <= k < kappa).

R_0 = 0. The R_k are polynomials that do not depend on chi.

**Proposition R.** Let b in A and suppose R_k(b) = 0 for all 0 <= k < kappa. Then

F(t) = 2 sum_{a in N(b)} G_a(t) (t-a)^d   mod (t-b)^kappa.

Equivalently D^k F(b) = -2 sum_{a in N(b)} (nabla_a^k G_a)(b) for 0 <= k < kappa.

*Proof.* D^k[G_a (t-a)^d] = (t-a)^d nabla_a^k G_a. For a != b its value at b is chi(b-a) (nabla_a^k G_a)(b). For a = b, both D^k[G_b (t-b)^d](b) and (nabla_b^k G_b)(b) are 0: the first because d >= 1 and nabla_b^k G_b is a polynomial, the second because G_b is a combination of (t-b)^j with j >= kappa > k. Hence

D^k F(b) = sum_{a != b} chi(b-a) (nabla_a^k G_a)(b) - sum_a D^k G_a(b) = R_k(b) - 2 sum_{a in N(b)} (nabla_a^k G_a)(b).

With R_k(b) = 0 this is the second form. For a in N(b), D^k[G_a (t-a)^d](b) = -(nabla_a^k G_a)(b), so the k-th derivatives at b of F and of 2 sum_{a in N(b)} G_a (t-a)^d agree for k < kappa. Since k! is invertible for k < kappa <= p, the two polynomials agree modulo (t-b)^kappa. QED

**Corollary R1 (one bad partner).** In the situation of Proposition R let N(b) = {b'} and mu = ord_b(G_{b'}), with mu = infinity if G_{b'} = 0. Then ord_b(F) >= min(mu, kappa), and ord_b(F) = mu if mu < kappa.

*Proof.* (t-b')^d is a unit at b, so ord_b(G_{b'} (t-b')^d) = mu. QED

So at a matching, an identity scheme obtains multiplicity m at b if and only if (t-b)^m divides G_{b'}. This sharpens R326 Lemma 4 (which treated the Hanson-Petridis ansatz) and is the converse of R326 Lemma 5. Two consequences:

1. The cost of a bad pair in such a scheme is exactly the multiplicity. There is no cheaper pairing inside the class "R_k vanishes on A".
2. The bad pair is useful once: if G_{b'} != 0 has order below kappa at b, then F has a finite order at b, so F != 0. This is the nonvanishing device of Yip's Proposition 3.1 (arXiv:2309.10950), where the exceptional pairs are (a, -a) and the m-th derivative at a equals c_a (2a)^m ((2a)^{(q-1)/d} - 1). Corollary R1 extends it to an arbitrary matching.

**Schemes outside the class (idea (a) of the brief).** If R_k does not vanish on A, the proof above gives F = Phi_b + 2 G_{b'} (t-b')^d mod (t-b)^kappa with Phi_b = sum_{k<kappa} R_k(b) (t-b)^k / k!. A paired scheme would ask Phi_b = -2 G_{b'} (t-b')^d mod (t-b)^m at every b. These are n m scalar conditions. In the identity class they collapse to O((m+D)^2) conditions because both sides are zero. I found no mechanism that collapses them when the right side is not zero: it depends on b through the arbitrary partner b'. When the matching is algebraic (b' = -b) and G_a depends polynomially on a, both sides become polynomials in b, but the count then returns the thresholds of section 5 and the bottleneck is again nonvanishing. This is "not found", not "impossible".

## 3. Theorem A: a certified tolerant Stepanov bound

**Theorem A.** Let p = 1 mod 4 be prime and let A in F_p be a set whose bad graph is a perfect matching, n = |A|. Let m, D >= 1 be integers with

n D >= (m + D)^2 and 2(m + D) <= p.

Then n m <= d + 2m + 2D - 1. In particular (take D = m = floor(n/4)) every such set has

n < sqrt(2p - 2) + 4.

*Proof.* Put kappa = m + D and L = 2 kappa. The second hypothesis gives kappa <= d and L <= p, and n D >= kappa^2 >= 4 m D gives 4m <= n.

*Parameters.* Let P be the space of families (g_a)_{a in A} of polynomials of degree < D; dim P = n D. Put G_a = (t-a)^kappa (t-a')^m g_a, of degree at most L - 1, and define F and R_k as in section 2. Let S be the subspace of P on which R_k = 0 identically for 1 <= k <= kappa - 1.

*Step 1: dim S >= n D - (kappa^2 - 1) >= 1.* Write G_a = sum_{j=kappa}^{L-1} gamma_{a,j} (t-a)^j; the gamma_{a,j} are linear in (g_a). Then (nabla_a^k - D^k)(t-a)^j = w_{j,k} (t-a)^{j-k} with w_{j,k} = (d+j)_k - (j)_k. Let Gamma_j(t) = sum_a gamma_{a,j} (t-a)^j = sum_i Gamma_{j,i} t^i. Since D^k Gamma_j = (j)_k sum_a gamma_{a,j} (t-a)^{j-k} and (j)_k is invertible (j <= L - 1 < p),

R_k = sum_{j} (w_{j,k}/(j)_k) D^k Gamma_j,

and the coefficient of t^{i-k} in R_k is (i)_k sum_{j >= max(i,kappa)} (w_{j,k}/(j)_k) Gamma_{j,i} for k <= i <= L - 1. So S contains the common kernel of the linear forms

E_{k,i} = sum_{j >= max(i,kappa)} (w_{j,k}/(j)_k) Gamma_{j,i},   1 <= k <= min(i, kappa-1),  1 <= i <= L-1.

For fixed i these forms lie in the span of the forms Gamma_{j,i} with max(i,kappa) <= j <= L-1. So they span a space of dimension at most min(min(i,kappa-1), L - max(i,kappa)). This is i for 1 <= i <= kappa-1, it is kappa-1 for i = kappa, and it is 2 kappa - i for kappa < i <= 2 kappa - 1. The sum is kappa(kappa-1)/2 + (kappa-1) + kappa(kappa-1)/2 = kappa^2 - 1.

*Step 2: F != 0 for every nonzero element of S.* Take (g_a) in S, not zero, and a with g_a != 0. Put b = a', so b' = a. Since (t-a)^kappa is a unit at b, ord_b(G_a) = m + ord_b(g_a) <= m + D - 1 < kappa. By Corollary R1 (its hypothesis holds because R_k = 0 identically), ord_b(F) = ord_b(G_a) is finite. So F != 0.

*Step 3: zeros.* For every b in A, G_{b'} is divisible by (t-b)^m, so ord_b(F) >= m by Corollary R1 (m < kappa). Hence n m <= deg F <= d + L - 1 = d + 2m + 2D - 1.

*The explicit bound.* If n <= 3 there is nothing to prove. Otherwise m = D = floor(n/4) >= 1 satisfies n D >= 4 m^2 and 4m <= n <= p. Then m(n-4) <= d - 1 and m >= (n-3)/4 give (n-4)^2 <= (n-3)(n-4) <= 4d - 4 < 4d. QED

**Remarks.**

- The sign of the bad pairs is used, in Step 2 only. Step 3 would hold for "do not care" pairs.
- The choice D = m is optimal: n D >= (m+D)^2 forces n >= (m+D)^2/D >= 4m, so the theorem never gives more than n^2/4 <= d + O(n). The constant sqrt(2) is the black-box constant (n/2 <= K_p). Theorem A is weaker than the second moment.
- The count kappa^2 - 1 is attained on abstract point sets (section 6): rank = min(n D, kappa^2 - 1) on all tested instances with m >= 2. So there is no hidden slack in Step 1 at generic positions.
- Unmatched points are excluded because Step 2 has no certificate for them. For a set with unmatched points one needs the span lemma for the clique part, the prime-specific step.

## 4. Lemma P: cancellation at a point with several bad shifts

**Lemma P.** Let a_1, ..., a_delta, b be distinct elements of F_p, and e, E, rho integers with E >= 1, N := e + E <= p, 0 <= rho <= N and delta E <= rho. If polynomials h_1, ..., h_delta of degree < E satisfy sum_i h_i(t) (t-a_i)^e = 0 mod (t-b)^rho, then all h_i are 0. If instead rho < delta E <= N, nonzero solutions form a space of dimension delta E - rho.

*Proof.* Use the bilinear form B of R326 Lemma 3 on the space P_{<N} of polynomials of degree < N; it is nondegenerate, and for every c the basis (t-c)^i is dual, up to units, to the reversed basis. Let W be the span of the (t-a_i)^e P_{<E} and V = (t-b)^rho P_{<N-rho}. By R326 Lemma 3 (with H = 0, and delta E <= N) the parametrization of W is injective and the complement of W is prod_i (t-a_i)^E P_{<N - delta E}. The complement of V is (t-b)^{N-rho} P_{<rho}. Their intersection consists of the multiples of prod_i (t-a_i)^E (t-b)^{N-rho} of degree < N, a space of dimension max(0, rho - delta E). So the sum of the two complements has dimension (N - delta E) + rho - max(0, rho - delta E) = min(N, N + rho - delta E), and dim(W cap V) = max(0, delta E - rho). QED

The checker confirms the dimension formula on 80 seeded instances, also with unequal degrees E_i (then with sum E_i in place of delta E; only the equal case is proved here).

**Reading.** Apply Lemma P with e = d + kappa and h_a = G_a/(t-a)^kappa to the congruence of Proposition R. At a point with delta >= 2 bad shifts the exceptional contributions can cancel to order rho without any of them vanishing to order rho, but only if their total coefficient degree exceeds rho. So the price of an exceptional *point* is still the multiplicity; it can be shared among the delta shifts. At a matching (delta = 1) there is nothing to share. Two further points:

- Such a cancellation is a set of rho scalar conditions at each point, not a polynomial identity. No reduction of these conditions is known.
- For bad graphs of maximum degree Delta >= 2, the certificate of Theorem A has to exclude this cancellation and needs Delta (Lam - m) <= kappa - m in the notation of section 5. The resulting bound is weaker than the black box already for Delta = 2 (a count, not carried out as a theorem).

## 5. Where the constant is lost

Notation for this section: G_a = (t-a)^sigma (t-a')^m g_a with deg g_a < D, identities R_k = 0 for 1 <= k < kappa <= sigma, Lam = m + D the number of coefficient levels. The count of Step 1 gives rank at most about Lam kappa in general.

### 5.1 Three regimes of the forced-vanishing scheme

| Regime | Identity range | Nonvanishing of F | Parameter conditions | Result at a perfect matching |
|---|---|---|---|---|
| I, certified | kappa = m + D | Proved (Corollary R1), needs D <= kappa - m | n D >= (m+D)^2 | n <= (sqrt(2) + o(1)) sqrt(p). **Theorem A.** |
| II, injective | kappa = m | Would follow from GS below; needs n D <= d | D(n-m) > m^2 roughly, n D <= d, n m > d | n <= (1 + o(1)) sqrt(p). Conditional on GS. |
| III, free | kappa = m | NV below | D(n-m) > m^2 roughly, n m > d | n <= (1/sqrt(2) + o(1)) sqrt(p). Conditional on NV. |

Regime II is the count of R326 section 4.3 (m < n/2). Regime III drops the requirement n D <= d: then m can be any fixed fraction of n below 1, and D is about m^2/(n-m).

For regimes II and III let S_A(m, D) be the space of families (g_a), deg g_a < D, such that G_a = (t-a)^m (t-a')^m g_a satisfy R_k = 0 for 1 <= k <= m-1, and let K_A(m, D) be the space of families with F = 0. By the count of Step 1 (levels m, ..., 2m+D-1, identity range m), dim S_A(m,D) >= n D - (m-1)(m+D+1).

**(GS), open.** For A in F_p with a fixed-point-free involution a -> a', the map (g_a, h) -> sum_a (t-a)^{d+m} (t-a')^m g_a + h, with deg g_a < D and deg h < H, has rank min(N, n D + H), where N = d + 2m + D <= p.

**(NV) for (A, m, D), open.** S_A(m, D) is not contained in K_A(m, D).

**Proposition C (conditional).** Let A have a perfect matching as bad graph, and let m, D >= 1 with 2m + D <= d and n D > (m-1)(m+D+1).

(a) If NV holds for (A, m, D), then n m <= d + 2m + D - 1.

(b) If GS holds for A with H = 2m + D and n D <= d, then NV holds for (A, m, D).

(c) Conversely, if n m >= d + 2m + D, then NV fails for (A, m, D).

*Proof.* (a) S_A(m,D) is not zero by the count. Take an element with F != 0. By Corollary R1 with kappa = m, F vanishes to order at least m at every point of A, and deg F <= d + 2m + D - 1. (b) F = sum_a (t-a)^{d+m}(t-a')^m g_a - sum_a G_a is the image of (g_a, h) with h = -sum_a G_a, deg h < 2m + D. With N = d + 2m + D and n D + H <= N the map of GS is injective, so F = 0 forces all g_a = 0. (c) Every element of S_A(m,D) gives an F of degree < n m vanishing to order m at n points, so F = 0. QED

**What Proposition C says and does not say.**

- By (a) and (c), for a set A with a perfect matching as bad graph, "NV holds for some admissible (m, D) with n m >= d + 2m + D" is impossible, and "A is excluded by the scheme" is the same as NV. So NV is an exact reformulation, not a reduction.
- S_A and K_A depend on the positions of A and on the matching only, not on chi. So a perfect-matching set with n >= (1/sqrt(2) + eps) sqrt(p) would have to lie in the algebraic set Z(m, D) of configurations with S contained in K, for every admissible (m, D). The checker finds Z(m, D) proper in every tested case (section 6), including structured configurations. That is all the finite evidence can say.
- GS is true at generic positions by dimension count. With the form B of R326 Lemma 3 it is equivalent to the independence of the following n D conditions on polynomials g of degree < N - H: for each a, the Taylor coefficients of g(t) (t-a')^{d+1-m-D} at a vanish in the window [m, m+D). (The complement of (t-a)^{d+m}(t-a')^m P_{<D} is (t-a)^{m+D} P_{<d+m} + (t-a')^{d+m+D} P_{<m}, a direct sum; this decomposition is proved by the two inclusions and a dimension count.) This is a lacunary interpolation problem and I could not prove it. Its proof would give a Stepanov proof of n <= (1 + o(1)) sqrt(p), which is the second-moment bound again.

### 5.2 The product n^2/4 is stable (counts, not theorems)

I tried three ways to improve regime I. Each is a parameter count using the rank bound "levels times identity range" and a rigorous certificate.

1. **Mixed with deletion.** Keep both endpoints of a fraction of the pairs (forced shifts), and only one endpoint of the others as a point (free shifts, no forced factor, nonvanishing by R326 Lemma 3). With y n pairs of the second kind the conditions reduce to m < n/(4(1-y)) at the best D, while the number of points is (1-y) n. Zeros: less than n^2/4 for every y.
2. **Two cliques, asymmetric certificate.** Certify only the shifts in Y by their jets at X, and the shifts in X by R326 Lemma 3 (they form a clique shift family, s(m + D_X) <= d with s = n/2). With theta = m/s the three conditions (solvability, s(m + D_X) <= d, and 2 s m > d) force theta < 1/2 and then s^2 > d: again n > sqrt(2p).
3. **Smaller identity range with a filtration.** Using identities only up to kappa_1 < m + D and bounding the solutions with F = 0 level by level gives the same inequality n D > (m+D)^2 at best.

So within "identity scheme plus a certificate from Corollary R1 or from the span lemma", the number of certified zeros is at most the bi-independent product n^2/4 of R326 Lemma 2. I do not have a theorem saying this must be so.

### 5.3 Ideas (b) and (c) of the brief

- **(b) Clique plus shifted or partial copy.** For subsets X, Y of A this is R326 Proposition 2. For X' = X minus j points one gains the j partners in the common neighbourhood: (s-j)(s+j) <= d + s - j, best at j = 0. I found no residue information for translates or dilates of Y against X.
- **(c) Weighted bipartite inequality.** The bipartite form of Theorem A (points X, shifts Y disjoint, |X| = |Y| = s, cross pairs good except a perfect matching) is proved by the same three steps and gives s^2 <= 4d + O(s). This equals the black box for that problem (s/2 times s/2 <= d).
- **Reflection matchings.** If a' = -a for all a (or a' = c - a after a translation), then t -> t^2 sends A to a clique of size n/2, because a^2 - b^2 = (a-b)(a+b) is a product of two good differences when b is not a or -a: the black box again. Yip's Proposition 3.2 (arXiv:2309.10950) applies to such an A directly (A +^ A lies in Q and 0, and 2a = a - a' is a nonsquare) and gives n <= sqrt(p) + 2 by forced vanishing with m about n/2. Matchings given by other involutions of PGL_2(F_p) were not examined. That is regime II made rigorous for this one shape, and it equals the second moment. Yip's Theorem 1.6, the published state of the art for one exception per point (restricted sumsets), has the constant sqrt(2p/d), which is sqrt(p) for squares.

## 6. Finite checks (exact)

**Complete search (rows `exhaustive`).** M(p) is the largest set with bad graph of maximum degree at most 1; omega is the clique number.

| p | 5 | 13 | 17 | 29 | 37 | 41 | 53 | 61 | 73 | 89 | 97 | 101 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| omega | 2 | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 6 | 5 |
| M(p) | 3 | 4 | 5 | 5 | 7 | 6 | 7 | 7 | 8 | 9 | 8 | 10 |
| M/sqrt(p) | 1.34 | 1.11 | 1.21 | 0.93 | 1.15 | 0.94 | 0.96 | 0.90 | 0.94 | 0.95 | 0.81 | 1.00 |

| p | 109 | 113 | 137 | 149 | 157 | 173 | 181 | 193 | 197 | 229 | 233 | 241 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| omega | 6 | 7 | 7 | 7 | 7 | 8 | 7 | 7 | 8 | 9 | 7 | 7 |
| M(p) | 8 | 9 | 9 | 10 | 9 | 9 | 10 | 11 | 10 | 11 | 11 | 11 |
| M/sqrt(p) | 0.77 | 0.85 | 0.77 | 0.82 | 0.72 | 0.68 | 0.74 | 0.79 | 0.71 | 0.73 | 0.72 | 0.71 |

This is evidence at small p only. It shows that M1 fails as an inequality for small p and that M(p) is well above omega (11 against 7 at p = 193, 233, 241).

**Theorem A on genuine sets (rows `theoremA_real`).** A = {0,1,2,3,33,34,35,36} in F_97 and A = {0,...,9} in F_193 have perfect matchings as bad graphs. For (m, D) in {(1,1), (1,2), (2,2)} and {(1,1), (2,2), (2,3), (2,4)}: the identity rank equals the bound kappa^2 - 1 in every row; for every basis solution and their sum, F != 0, and min(ord_b F, kappa) = min(ord_b G_{b'}, kappa) at every b; deg F is within d + 2 kappa - 1. No contradiction arises because n m is far below d here; the rows check the chain of the proof, not the bound.

**Rank count (rows `rank_frontier`).** Abstract sets at p = 1009 (seeded positions, consecutive pairs matched). For m = D = 2, 3, 4: the solution space is 0 at n = 4m - 2, has dimension 1 at n = 4m and dimension 2m + 1 at n = 4m + 2, exactly max(0, n D - (kappa^2 - 1)). The same formula holds for (m, D) = (3,2), (2,3), (4,2). For m = 1 the rank is below the bound.

**NV on abstract configurations (rows `nv_test`).** Regime III, kappa = m. Configurations: seeded random set, interval with two matchings, symmetric interval matched by negation, geometric progression. None of them is a perfect-matching set (the residue pattern is not imposed); the rows test the algebraic statement only.

| p | n | n/sqrt(p) | m | D | n m | N = d+2m+D | dim S | dim of S with F = 0 |
|---|---|---|---|---|---|---|---|---|
| 101 | 12 | 1.19 | 8 | 13 | 96 | 79 | 2 | 0 (5 configurations) |
| 101 | 12 | 1.19 | 9 | 26 | 108 | 94 | 24 | 0 (5 configurations) |
| 197 | 16 | 1.14 | 11 | 21 | 176 | 141 | 6 | 0 (5 configurations) |
| 1009 | 28 | 0.88 | 23 | 89 | 644 | 639 | 6 | 0 (2 configurations) |

In all rows n D exceeds N, so the parametrization is far from injective, and still no nonzero solution of the identities has F = 0. If this held for a genuine perfect-matching set of size 28 in F_1009, that set would be excluded. For genuine sets it cannot be tested: no such set of that size is known and the search does not reach p = 1009.

**Lemma P (row `pade`).** 80 seeded instances, 0 mismatches.

## 7. Assessment

1. **M1:** open. No proof, no counterexample.
2. **What is new and proved:** Proposition R and Corollary R1 (exact jets and orders at exceptional points in identity schemes); Theorem A (the first complete Stepanov argument here in which exceptional pairs remain, with nonvanishing proved); Lemma P.
3. **What it is worth:** Theorem A does not improve any known bound. Its use is diagnostic. R326 recorded forced vanishing as a count that stops at sqrt(p). This round shows that the count splits into a solvability part, which is sharp and unproblematic, and a nonvanishing part, which is the whole difficulty: certified nonvanishing gives sqrt(2p), generic injectivity would give sqrt(p), and nonvanishing without injectivity would give sqrt(p/2), the Hanson-Petridis constant.
4. **Scaling.** Theorem A tolerates exceptions only by paying the multiplicity for each exceptional point (Proposition R, Lemma P). It does not scale to bounded degree with a useful constant and gives no entry into the energy window (3-delta) n^2 < E_+ < n^3/K.
5. **The single statement that would change the picture:** nonvanishing of F for genuine perfect-matching sets in regime III, or any structural reason why a set with the matching pattern cannot lie in the algebraic set Z(m, D). Proposition C(c) shows this is equivalent to M1 for the set in question, so I do not present it as a reduction. A possible next lemma that is not a restatement is GS: it is a pure interpolation statement about arbitrary point sets, true at generic positions, and it would make regime II rigorous. But it would only reprove the second-moment bound by Stepanov's method.
6. **Sources.** Yip, arXiv:2309.10950 (version 2, HTML), read at source: Lemma 2.5, Theorem 2.6 as quoted there, Propositions 3.1 and 3.2 with proofs, Theorem 1.6. Hanson-Petridis (arXiv:1905.09134): the PDF was fetched into a new scratchpad directory but its text was not extracted; (HP1) is used as recorded in R326 and its audit and as quoted in Yip's Theorem 2.6. No downloaded file was executed.

## 8. Replay

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-327-matching-near-clique-check.py \
  > research/paley-327-matching-near-clique-check.jsonl
~~~

About 100 seconds, deterministic; 67 rows. A second run reproduced the saved output byte for byte.
