# R327 independent audit of the matching near-clique report

Auditor: a fresh Claude Opus 5.5 subagent in the campaign's audit role. I did not write the candidate. The Codex weekly quota is at its gate, so this audit replaces the usual GPT check. This is an agent audit. It is not human acceptance and not mathematical certification. Date: 2026-12-08.

Dispatch context: coordination/user-hold.json is in force. R327 is one of the rounds 325 to 335 that the user authorized for the named dispatcher session, and this audit is the in-flight R327 audit call. I dispatched nothing, edited no other file and committed nothing. I did not run the full checker; the coordinator replays it. All my computations are independent scripts in the scratchpad (appendix).

Audited bytes (SHA-256):

| File | SHA-256 |
|---|---|
| research/claude-matching-near-clique-327.md | ff5e6233b589cc0c138b53049da0621d0fd05d1bcf545bdbb294175b9b981793 |
| research/paley-327-matching-near-clique-check.py | 717054ef40379e4b9739fc276f5df61f2609ff3eaba8b8ce4ad6d09cc30a1a4b |
| research/paley-327-matching-near-clique-check.jsonl | cc8568f2912e8ace7dd665e5906ab95bec59c2fbb85e0820c269cd9c5619be4a |

Notation follows the candidate: p = 1 mod 4 prime, d = (p-1)/2, chi the quadratic character, n = |A|, N(b) the bad neighbours of b in A, a' the partner of a in a perfect matching, nabla_a^k G = (t-a)^{-d} D^k[(t-a)^d G], R_k = sum_a (nabla_a^k - D^k) G_a, F = sum_a G_a ((t-a)^d - 1). "Regime I/II/III" are the candidate's section 5.1 regimes.

## Summary of verdicts

| Item | Verdict |
|---|---|
| 1. Proposition R | **Confirmed** (proved; re-derived line by line, and checked directly against 2 G_{b'} (t-b')^d mod (t-b)^kappa on a genuine set). |
| 1. Corollary R1 | **Confirmed.** Scope stated precisely in section 1: schemes linear in the character values (t-a)^d with polynomial coefficients, shifts equal to points, chi-free companion vanishing at the points. |
| 2. Theorem A | **Confirmed** (proved). The explicit bound is in fact n <= 4 + sqrt(2p-6). **One correction to a remark**: Theorem A is not "essentially field-general" in any useful sense. Over F_q of characteristic r its hypothesis 2(m+D) <= r makes it vacuous unless r is of order sqrt(q) or more, so it is effectively a prime-field statement, with the same prime-specific input as R326 Lemma 3. |
| 2. Yip's device at source | **Confirmed.** Yip, arXiv:2309.10950v2, Proposition 3.1: the m-th Hasse derivative at a_j equals c_j (2a_j)^m ((2a_j)^{(q-1)/d} - 1), and c_j != 0 by a Vandermonde argument. Theorem A Step 2 is the same device for an arbitrary perfect matching. |
| 3. Lemma P | **Confirmed** (proved, equal degrees only, as stated). |
| 3. Proposition C (a), (b), (c) | **Confirmed** (proved). |
| 3. "NV is only a reformulation" | **Confirmed for a fixed set, with a qualification.** For a fixed genuine set, NV is equivalent to exclusion by the scheme. But S_A and K_A do not involve chi, so the universal statement over all position sets with a fixed-point-free involution is a chi-free strengthening of M1 for perfect matchings, not a reformulation (section 3.3). |
| 4. Complete search p <= 241 | **Confirmed** for all 24 primes by an independent algorithm (different normalization and bound): maximum exists at M(p), not at M(p)+1, and every witness is valid. The brief asked for two primes; p = 101 and p = 241 are the spot checks, and the other 22 came at no extra cost. |
| 4. Rank attainment | **Confirmed** on 4 abstract instances at p = 1009 and 3 parameter choices on a genuine set at p = 101. One addition: at structured matchings (subgroup matched by negation) the regime III identity rank drops below the count (p = 197: 272 instead of 279). This is the Yip-type collapse. |
| 4. NV finite tests | **Confirmed** and extended to multiplicative subgroups and cosets (the R309 single-defect shape): no configuration with S contained in K was found (15 new configuration-prime pairs). For every p <= 241 the smallest regime III admissible size exceeds M(p), so no genuine set can be tested (section 4.4). |
| 5. Campaign | **Recommend stopping.** The obstruction is now located exactly: it is one chi-free nonvanishing statement, and the multiplicity cost alone is not fatal at the level of counts (section 5.1). The only non-restatement lemma I can name (UNV, section 5.3) cannot be decided in a round. Even if proved it gives only M1 for perfect matchings, and RNC is strictly weaker than U(c). |

## 1. Proposition R and Corollary R1

### 1.1 Proof check

- **Well-definedness.** By Leibniz, nabla_a^k G = sum_i binom(k,i) (d)_i (t-a)^{-i} D^{k-i} G. If (t-a)^kappa divides G and k <= kappa, every term is a polynomial. On the basis (t-a)^j it acts as (d+j)_k (t-a)^{j-k}. Correct.
- **The point a = b.** D^k[G_b (t-b)^d](b) = 0 because d >= 1 and the cofactor nabla_b^k G_b is a polynomial. Also (nabla_b^k G_b)(b) = 0 because every j >= kappa > k. Correct.
- **The points a != b.** (b-a)^d = chi(b-a) since b - a != 0. Hence D^k F(b) = sum_{a != b} chi(b-a)(nabla_a^k G_a)(b) - sum_a D^k G_a(b) = R_k(b) + sum_{a != b} (chi(b-a) - 1)(nabla_a^k G_a)(b) = R_k(b) - 2 sum_{a in N(b)} (nabla_a^k G_a)(b). Correct.
- **The congruence.** The k-th derivative at b of 2 sum_{a in N(b)} G_a (t-a)^d is -2 sum (nabla_a^k G_a)(b). The two jets agree for k < kappa. Since k! is invertible for k < kappa <= p, the polynomials agree mod (t-b)^kappa. Correct.
- **Corollary R1.** (t-b')^d is a unit at b and 2 is invertible. So ord_b of the right side is mu = ord_b G_{b'} when mu < kappa, and the right side is 0 mod (t-b)^kappa otherwise. Correct.

Independent check (appendix, scheme.py). I computed R_k from the Leibniz definition with exact polynomial division. For the genuine perfect-matching set A = {0,1,4,17,18,23,24,37,82,88} in F_101 and (m,D) = (2,2), (1,3), (2,3), I compared the first kappa Taylor coefficients of F and of 2 G_{b'} (t-b')^d at all 10 points for every basis vector of S. They agree everywhere. For a random family that does not satisfy the identities, the pointwise formula D^k F(b) = R_k(b) - 2 (nabla_{b'}^k G_{b'})(b) also holds at all points for k < 3.

### 1.2 What "necessary and sufficient" and "full multiplicity" mean

Within the class, for a point b with exactly one bad neighbour and any m <= kappa: ord_b F >= m if and only if (t-b)^m divides G_{b'}. That is m linear conditions on G_{b'} per exceptional point. A naive interpolation count would also impose m conditions at b, so the exceptional point gets none of the Stepanov economy. This is the precise sense of "a bad pair costs exactly the full multiplicity", and it is correct. For |N(b)| >= 2 the condition is no longer forced on each shift separately (Lemma P), but the number of conditions is still rho per point.

### 1.3 Scope

Proposition R covers auxiliary polynomials of the form

F = sum_{a in A} G_a(t) (t-a)^d + H(t), with (t-a)^kappa dividing G_a,

where the "chi-free companion" sum_a nabla_a^k G_a + D^k H vanishes at the points of A to order kappa. The candidate takes H = -sum_a G_a. The proof is unchanged for any H, and the companion only has to vanish at the points, not identically. The statement extends verbatim in three directions: to bipartite schemes (points X, shifts Y), to any F_q of odd order with kappa <= char, and to all kappa if Hasse derivatives replace D^k. Hanson-Petridis, Yip's Propositions 3.1 and 3.2, R326 Lemmas 4 and 5, and Theorem A all lie in this class.

Outside the class, and not covered:

- **Paired schemes.** The companion does not vanish at the points. The candidate discusses these in section 2 and finds no mechanism; that is "not found", not "impossible".
- **Schemes nonlinear in the character.** For example, coefficients of (t-a)^d (t-c)^d. The same computation gives "companion minus 2 times the terms whose character value flips". I expect the same cost structure, but this is not proved here.
- **Schemes that count zeros outside A**, Redei or direction polynomials, and all non-polynomial methods (character sums, spectral and energy arguments).

So the correct scope line is: "every Stepanov-type scheme linear in the values chi(b-a), with the chi-free part vanishing at the points". It does not cover "every polynomial scheme".

## 2. Theorem A

### 2.1 Line-by-line check

- **Setup.** kappa = m + D and L = 2kappa. Here deg G_a = kappa + m + D - 1 = L - 1, and the levels of G_a in powers of (t-a) are kappa, ..., L-1. The hypothesis 2kappa <= p gives L - 1 < p and kappa <= d, because kappa is an integer and p is odd. From nD >= kappa^2 >= 4mD we get 4m <= n. Correct.
- **Step 1.** Here (j)_k is a product of integers in [1, p-1], hence invertible. The identity R_k = sum_j (w_{j,k}/(j)_k) D^k Gamma_j holds, and the coefficient of t^{i-k} in R_k is (i)_k E_{k,i}. So S is exactly (not only contained in) the common kernel of the E_{k,i}. For fixed i the forms lie in the span of the Gamma_{j,i} with max(i,kappa) <= j <= L-1, so their rank is at most min(min(i, kappa-1), L - max(i,kappa)). Summing: kappa(kappa-1)/2 for i < kappa, then kappa - 1 for i = kappa, then kappa(kappa-1)/2 for i > kappa. Total kappa^2 - 1. Correct.
- **Step 2.** Take a with g_a != 0 and put b = a'. In a perfect matching N(b) = {a} exactly. Also ord_b G_a = 0 + m + ord_b g_a <= m + D - 1 < kappa. Corollary R1 applies because R_k = 0 identically. So ord_b F is finite and F != 0. Correct.
- **Step 3.** Every b has G_{b'} divisible by (t-b)^m and m < kappa, so ord_b F >= m. Also deg F <= d + L - 1 = d + 2m + 2D - 1. Correct.
- **The explicit bound.** Take m = D = floor(n/4) >= 1 for n >= 4. Then m(n-4) <= d - 1 and m >= (n-3)/4, so (n-4)^2 <= (n-3)(n-4) <= 4d - 4 = 2p - 6. Thus n <= 4 + sqrt(2p-6), which is slightly stronger than the stated n < sqrt(2p-2) + 4. Correct.

Theorem A is proved. I agree with the candidate's remarks:

- the sign of the bad pairs is used only in Step 2;
- D = m is optimal, because nD >= (m+D)^2 forces n >= 4m and hence a ceiling of n^2/4 <= d + O(n);
- the theorem improves no known bound.

It is in fact weaker than the black box n <= 2K_p = 1 + sqrt(2p-1) by an additive constant, and weaker than the second moment n <= sqrt(p) + 3.

### 2.2 Correction: Theorem A is effectively prime-field

The candidate writes that the proof uses the field only through "the characteristic exceeds 4m - 1" and is "essentially field-general". The first part is literally true. The conclusion drawn from it is misleading. Over F_q of characteristic r, the hypothesis 2(m+D) <= r caps m at r/4. A contradiction needs n m > (q-1)/2, hence n > 2(q-1)/r. For q = r^2 this means n > 2r - o(r), above the black-box bound sqrt(2q) + 1, so the theorem says nothing. For q = p^{2s+1} with p small it says nothing either. Theorem A therefore uses primality, in the same way and through the same input as R326 Lemma 3: all levels must lie below the characteristic. This does not affect the proof, only the controls paragraph.

### 2.3 Yip's device, checked at source

I read arXiv:2309.10950v2 (C. H. Yip, "Restricted sumsets in multiplicative subgroups") in its HTML version through a fetch tool; no file was downloaded or executed. What I confirmed (paraphrased):

- **Proposition 3.1.** A subset of F_q with A +^ A in S_d, n = N or N - 1, m = (n-1)/2. The auxiliary polynomial is f = -(-1)^m + sum_i c_i (x + a_i)^{m + (q-1)/d} (x - a_i)^m. The coefficients satisfy the Vandermonde moment system sum c_i a_i^j = 0 for j <= n-2 and sum c_i a_i^{n-1} = 1, so every c_i != 0. Each a_j is a root of multiplicity at least m. The m-th Hasse derivative at a_j is c_j (2a_j)^m ((2a_j)^{(q-1)/d} - 1). Since some 2a_{j0} lies outside S_d union {0}, f is not identically zero, and deg f <= (q-1)/d.
- **Proposition 3.2.** It handles A' +^ A' in S_d union {0} by removing one element, which gives |A'| <= sqrt(2(q-1)/d + 1) + 2.
- **Theorem 1.6.** For prime p, |A| <= sqrt(2(p-1)/d + 1) + 1, plus 1 more when 0 is allowed in the restricted sumset.

Comparison with Theorem A:

- In difference language, Yip's points are A and the shifts are -A. The exceptional pairs are (point a_j, shift -a_j), so the matching is the reflection b' = -b. The forced factor (x - a_i)^m sits on the coefficient of the shift -a_i and vanishes at its partner point. The identity range is effectively m + 1, and the order at an exceptional point is exactly m (Corollary R1 with mu = m < kappa). The candidate's description is accurate.
- **The structural difference matters.** For a reflection, (x + a)^m (x - a)^m = (x^2 - a^2)^m depends on a through one polynomial parameter. The identities therefore collapse to about 2m univariate moments. For an arbitrary matching the factor (t - a')^m brings in the second, unrelated parameter u_a = a - a'. The moments become bivariate and the rank is about kappa^2, which is attained (section 4.2). This is why Yip reaches sqrt(p) (regime II made rigorous) for reflections, while Theorem A stops at sqrt(2p).

The candidate's section 5.3 claim is also confirmed. A reflection-matched set satisfies A +^ A in Q union {0} after translating to a' = -a, with 2a = a - a' a nonsquare. So Yip's Proposition 3.2 gives n <= sqrt(p) + 2.

## 3. Lemma P and Proposition C

### 3.1 Lemma P: confirmed (equal degrees)

- With N = e + E <= p, R326 Lemma 3 (with H = 0) makes the parametrization of W injective when delta E <= N. It also gives W-perp = prod_i (t-a_i)^E P_{<N - delta E}.
- V = span{(t-b)^i : i >= rho} has complement span{(t-b)^j : j >= N - rho} = (t-b)^{N-rho} P_{<rho}. I re-derived this from the pairing rule i + j = N - 1.
- The intersection of the complements has dimension max(0, rho - delta E). Hence dim(W cap V) = max(0, delta E - rho).

All steps check. For unequal degrees E_i the complement of (t-a_i)^e P_{<E_i} inside P_{<e + max E_i} is not of the form (t-a_i)^k P, so the proof does not extend directly. The candidate correctly marks that case as checked but not proved.

### 3.2 Proposition C: confirmed

- **(a)** An element of S not in K gives F != 0. Corollary R1 with kappa = m gives ord_b F >= m at every point, and deg F <= d + 2m + D - 1. The count hypothesis is not needed for (a).
- **(b)** N = d + 2m + D <= p. With H = 2m + D, the condition nD + H <= N is exactly nD <= d. Injectivity forces g = 0 when F = 0, and S != 0 by the count.
- **(c)** Every element of S gives F of degree < nm that vanishes to order m at n points, so F = 0.
- **The count.** dim S >= nD - (m-1)(m+D+1). I re-derived it: levels m..2m+D-1 with identity range m-1 give m(m-1)/2 + (D+2)(m-1) + (m-1)(m-2)/2 = (m-1)(m+D+1).
- **The GS remark.** The complement decomposition (t-a)^{m+D} P_{<d+m} + (t-a')^{d+m+D} P_{<m} was checked: orthogonality at a and at a', dimensions summing to N - D, and a trivial intersection by degree. It is used nowhere.

### 3.3 Is NV only a reformulation?

For a fixed genuine perfect-matching set: yes. By (a) and (c), "NV holds for some admissible (m,D)" is the same as "A is excluded by the scheme", and every genuine admissible set satisfies S contained in K. The candidate is right that this is not a reduction.

There is one qualification the coordinator should record. S_A(m,D) and K_A(m,D) depend only on the positions and the involution, never on chi (the candidate says so). The **universal** statement is a different object: NV for every position set of the given size with every fixed-point-free involution. Section 5.3 states it as UNV.

- It is a chi-free statement about the polynomials (t-a)^d - 1 = prod_{y in a+Q} (t-y).
- It implies M1 for perfect matchings with constant 1/sqrt(2) + o(1), by (c).
- It is not implied by M1.

So NV is a reformulation set by set, but its universal form is a genuine, strictly stronger target.

### 3.4 An audit addition: the top coefficients of F

**Lemma T (proved here).** In any scheme of section 5 with levels kappa..L-1 and L <= d, write G_a = sum_j gamma_{a,j} (t-a)^j and Gamma_{j,i} for the coefficient of t^i in sum_a gamma_{a,j} (t-a)^j. Then for 0 <= i <= L-1 the coefficient of t^{d+i} in F is

T_i = sum_{j >= max(i,kappa)} binom(d+j, j-i) binom(j,i)^{-1} Gamma_{j,i}.

*Proof.* deg(sum_a G_a) <= L - 1 < d, so these coefficients come from sum_a sum_j gamma_{a,j} (t-a)^{d+j}. The coefficient of t^{d+i} in (t-a)^{d+j} is binom(d+j, j-i)(-a)^{j-i}. Also Gamma_{j,i} = binom(j,i) sum_a gamma_{a,j} (-a)^{j-i}, and binom(j,i) is invertible since j < p. QED

So the top coefficients of F are level-i forms in the same span as the identity forms E_{k,i}. This is the multi-level analogue of the Hanson-Petridis degree drop, where the identities kill all coefficients above t^d and the coefficient of t^d is a nonzero Vandermonde moment.

**Observation (exact finite computation, not a theorem).** In every instance I computed, regimes I and III, at p = 101, 109, 197 and 1009, generic positions gave deg F = d + L - kappa exactly. That is d + m + D in both regimes. So the identities kill exactly the top kappa - 1 coefficients, and T_{L-kappa} survives on S. At the subgroup-negation configuration at p = 197 the degree drops by at most 2. In all regime III tests the top block alone already has full rank on S: rank of (T_i)_i restricted to S equals dim S (topcoef.out). A dimension count explains the observation. For i > L - kappa the block has L - i <= kappa - 1 coordinates and kappa - 1 identity forms, while for i = L - kappa it has one more coordinate than forms. Whether the explicit, position-free matrices (w_{j,k}/(j)_k) have full rank in each block was not proved here.

This suggests how a nonvanishing proof could be organized: show T_{L-kappa} is not identically zero on S, the analogue of Hanson-Petridis's leading coefficient. It does not prove anything about genuine sets. For genuine admissible sets T_{L-kappa} must vanish on S, by Proposition C(c).

## 4. The finite data

### 4.1 Complete search

My search (appendix, search.py) differs from the candidate's in three ways.

- **Normalization.** It fixes {0,1} in A. This is valid for n >= 3: 0 has at most one bad neighbour, so A contains a nonzero square x, and multiplying by x^{-1} preserves chi.
- **Branching.** It branches by inclusion and exclusion.
- **Bound.** It prunes with a colouring bound: a clique of the bad graph meets a feasible set in at most 2 points.

For each of the 24 primes p <= 241 it finds a set of size M(p), proves that none of size M(p)+1 exists, and checks the candidate's witness: distinct, maximum bad degree <= 1, and the same number of unmatched points. All 24 values of M(p) in the candidate's tables are confirmed. The two requested spot checks are p = 101 (M = 10, perfect matching, 5601 search nodes for nonexistence at 11) and p = 241 (M = 11, the interval {0, ..., 10}, 455865 nodes at 12). The total run time was a few seconds. I did not recheck the clique numbers omega(p); they agree with the values I remember from published tables, but this is not a verification.

### 4.2 Rank attainment and Theorem A chain

My implementation (scheme.py) uses the monomial basis t^i for g_a, while the candidate uses (t-a)^i, and it computes R_k from the definition.

| Instance | unknowns | identity rank | kappa^2 - 1 | dim S | F != 0 on basis | deg F |
|---|---|---|---|---|---|---|
| genuine, p = 101, n = 10, (m,D) = (2,2) | 20 | 15 | 15 | 5 | yes | 54 = d+4 |
| genuine, p = 101, n = 10, (1,3) | 30 | 15 | 15 | 15 | yes | 54 |
| genuine, p = 101, n = 10, (2,3) | 30 | 24 | 24 | 6 | yes | 55 |
| abstract, p = 1009, n = 10, (2,2) | 20 | 15 | 15 | 5 | yes | 508 |
| abstract, p = 1009, n = 12, (3,3) | 36 | 35 | 35 | 1 | yes | 510 |
| abstract, p = 1009, n = 16, (4,4) | 64 | 63 | 63 | 1 | yes | 512 |
| abstract, p = 1009, n = 14, (3,2) | 28 | 24 | 24 | 4 | yes | 509 |

The genuine rows also verify the Proposition R congruence at every point and min ord_b F = m. The claim "rank = min(nD, kappa^2 - 1) at generic positions for m >= 2" is confirmed on these instances. It is finite evidence about generic positions only.

### 4.3 NV tests, including structured configurations

I wrote a second, Taylor-basis implementation of regime III (nvtest.py). I cross-checked it against the direct one on a random configuration at p = 101, n = 12, (8,13): rank 154 and dim S = 2 in both, with S cap K = 0. I then tested five configurations at three primes. The configurations were: random; the multiplicative subgroup H of order n matched by x -> -x; H matched by the fixed-point-free involution x -> h/x (h a generator of H); the nonsquare coset gH matched by negation; and an interval matched by reflection.

| p | n | n/sqrt(p) | (m, D) | count bound for dim S | dim S | dim (S cap K) |
|---|---|---|---|---|---|---|
| 109 | 12 | 1.15 | (6, 6) | 7 | 7 in all five | 0 in all five |
| 197 | 14 | 1.00 | (10, 20) | 1 | 1, 8, 2, 8, 1 | 0 in all five |
| 1009 | 28 | 0.88 | (23, 89) | 6 | 6 in all five | 0 in all five |

So no configuration in Z(m,D) was found. The new observation is at p = 197: the subgroup and coset matched by negation have identity rank 272 instead of 279, a rank drop. This is the reflection collapse of section 2.3. It gives more solutions, but none of them has F = 0. These rows are abstract configurations; none of them is a genuine perfect-matching set.

### 4.4 No genuine set reaches regime III at searchable primes

Let n_min(p) be the smallest n for which integers m, D >= 1 exist with 2m + D <= d, nD > (m-1)(m+D+1) and nm >= d + 2m + D (admiss.py).

| p | 101 | 149 | 193 | 197 | 241 | 409 | 1009 | 4001 | 16001 | 100003 |
|---|---|---|---|---|---|---|---|---|---|---|
| n_min | 11 | 13 | 14 | 14 | 15 | 19 | 28 | 53 | 100 | 240 |
| n_min/sqrt(p) | 1.10 | 1.07 | 1.01 | 1.00 | 0.97 | 0.94 | 0.88 | 0.84 | 0.79 | 0.76 |
| M(p) | 10 | 10 | 11 | 10 | 11 | - | - | - | - | - |

For every p <= 241, n_min(p) > M(p), so no genuine set, perfect matching or not, is in regime III. The threshold approaches 1/sqrt(2) = 0.707 only slowly. This confirms the candidate's statement that NV cannot be tested on genuine sets. It also means finite search can never test UNV against genuine configurations at the primes where search is possible.

### 4.5 Perfect matchings on squares (control, finite)

The candidate did not test perfect matchings on squares. I did (squares_pm.py), with the same {0,1} normalization in F_{r^2} = F_r(w).

| q | 25 | 49 | 121 | 169 | primes: 101 | 113 | 173 |
|---|---|---|---|---|---|---|---|
| max set, bad degree <= 1 | 6 | 7 | 11 | 13 | 10 | 9 | 9 |
| max set, bad graph a perfect matching | 6 | 6 | 8 | 10 | 10 | 8 | 8 |
| sqrt(q) | 5 | 7 | 11 | 13 | 10.05 | 10.63 | 13.15 |

The subfield gives exactly sqrt(q) in the first row. The perfect-matching row stays below sqrt(q) for r = 7, 11, 13. So in this small range the square obstruction lives in the clique part (unmatched points), not in the perfect-matching part. M1 restricted to perfect matchings has no visible square counterexample, and a lemma about perfect matchings alone is not forced to use primality. This is finite evidence at r <= 13 only.

### 4.6 Checker

I did not run the checker. Reading it: the five row kinds match the report's tables, all arithmetic is exact modulo p, and the only randomness is seeded. One cosmetic mismatch: the docstring says replay takes about two and a half minutes, while the report says about 100 seconds.

## 5. Campaign judgment

### 5.1 What the three rounds established

- **R325 (audited).** Trace methods with field-general term bounds cannot prove U(c) (Proposition E).
- **R326 (audited).** RNC holds at the trivial exponent (Theorem 1'), for additively structured sets (Theorem S) and below energy (3-delta) n^2 (Proposition A). The open core is the window (3-delta) n^2 < E_+ < n^3/K, with minimal instance M1. By the R325 record, RNC is strictly weaker than U(c).
- **R327 (this audit).**
  - Proved: Proposition R, Corollary R1, Theorem A (n <= 4 + sqrt(2p-6) for perfect matchings, no improvement on known bounds), Lemma P, Proposition C, Lemma T.
  - Conditional: regime III gives n <= (1/sqrt(2) + o(1)) sqrt(p) for perfect matchings if NV holds.
  - Finite: no configuration in Z found; no genuine set is admissible at p <= 241.

One refinement of the campaign narrative ("polynomial schemes pay full multiplicity per exception"). The multiplicity cost is real, but it is fatal only together with the requirement that nonvanishing be certified (regime I) or come from injectivity (regime II). At the level of counts, regime III absorbs it:

- for a perfect matching the forced factors add m to deg F and about m^2 to the identity rank, and the count still reaches the Hanson-Petridis constant 1/sqrt(2);
- the same count with forced factors prod_{c in N(a)} (t-c)^m works for any bad graph H of maximum degree Delta. The identity rank is about m(Delta m + D), and the degree bound is d + m + Delta m + D.

With Delta = eta n and m = theta n, the solvability and zero-count conditions give n^2 theta (1 - eta/(1-theta)) > d (1 + o(1)). Optimizing theta near 1 - sqrt(eta) gives n <= (1 + O(sqrt(eta))) sqrt(p/2). For a set with at most eps n^2 bad ordered pairs, deleting the at most sqrt(eps) n points of degree above sqrt(eps) n leaves maximum degree at most about sqrt(eps) times the remaining size. So, **as a count conditional on NV for bounded-degree-fraction forced-vanishing schemes**, RNC would follow with c_0 close to 1 - 1/sqrt(2). This is a parameter count, not a theorem. It shows that the whole difficulty of RNC for this class of schemes is one chi-free nonvanishing statement.

### 5.2 Why I still recommend stopping

The brief asks for one decidable lemma that attacks the gap and is not a restatement of M1 or RNC. The universal nonvanishing statement below meets "attacks the gap" and "not a restatement". It does not meet "decidable" in the sense of the convergence rules (coordination/drafts/round-296-convergence-rules.md, rule 1: proved, or a concrete reason it fails, within the round):

1. **No proof technique.** Every interpolation tool on record certifies nonvanishing only through injectivity (R326 Lemma 3, GS) or through a single exceptional jet (Corollary R1, Yip). Regime III lies outside both. Lemma T reduces the question to a top-coefficient functional, but showing that functional is nonzero on S for all positions is the same kind of problem.
2. **No genuine test case.** By section 4.4, no genuine set reaches regime III at searchable primes. Falsification is possible only on abstract configurations, and 32 configuration-prime pairs (candidate and audit) found none.
3. **Narrow payoff.** UNV for perfect matchings gives M1 only for perfect matchings. Sets with unmatched points need the clique part, which is where the square obstruction lives (section 4.5) and where the candidate's mixed counts lose the constant (its section 5.2). The dense version that would give RNC is at least as strong as RNC itself, and RNC does not imply U(c).

**Verdict: the R325 stop rule remains met, and nothing in R327 reverses it. I recommend stopping the U(c) campaign and returning the route to the user. Rounds 328 to 335 should stay unused unless the user decides otherwise.**

### 5.3 If the user funds one more round anyway (not recommended)

**Lemma UNV (universal nonvanishing for perfect matchings).** For every eps > 0 there is p_0 such that the following holds. Take any prime p >= p_0 with p = 1 mod 4, any set A in F_p of even size n with (1/sqrt(2) + eps) sqrt(p) <= n <= 2 sqrt(p), and any fixed-point-free involution a -> a' of A. Then there are integers m, D >= 1 with 2m + D <= d, nD > (m-1)(m+D+1) and nm >= d + 2m + D such that the following holds. Some family (g_a), deg g_a < D, satisfies sum_a (nabla_a^k - D^k)[(t-a)^m (t-a')^m g_a] = 0 identically for 1 <= k <= m-1, and has sum_a (t-a)^m (t-a')^m g_a ((t-a)^d - 1) != 0.

Sufficient form (Lemma T): the coefficient of t^{d+m+D} of that polynomial is not identically zero on the solution space.

- **Consequence (proved from Proposition C(c)).** Every A in F_p whose bad graph is a perfect matching has n < (1/sqrt(2) + eps) sqrt(p) for p >= p_0. Admissible (m,D) exist in this range for large p by the count.
- **Not a restatement.** UNV never mentions chi and quantifies over all positions and all involutions. It implies M1 for perfect matchings and is not implied by M1.
- **Predicted controls:**
  - Ordinary prime: true. No counterexample in 32 configuration-prime pairs.
  - Reversed prime: equivalent after t -> gt with chi(g) = -1, which turns (t-a)^d - 1 into -(t-a)^d - 1 up to a unit. Predicted true.
  - Squares F_{r^2}: formulable when m < r, and Proposition C(c) holds there. It would assert perfect-matching sets below (1/sqrt(2) + eps) r. The finite data of section 4.5 (8 and 10 at r = 11 and 13) neither supports nor refutes this, so the prediction is "unknown, possibly true". Either way UNV does not separate squares from primes, because the square obstruction lies in the clique part.
  - Odd prime powers: formulable with Hasse derivatives; no prediction.
- **Outcomes.**
  - A proof gives M1 for perfect matchings with c_0 = 1 - 1/sqrt(2) - eps, which is new.
  - A configuration in Z(m,D) at admissible size refutes the universal form and shows that nonvanishing must use the residue pattern.
  - Expected outcome: inconclusive.

### 5.4 What is on record after R327

1. **U(c): open.** Field-general trace methods are barred (R325 Proposition E).
2. **RNC: open.** Proved partial statements are R326 Theorem 1', Theorem S with Corollary S1, and Proposition A. The open window is (3-delta) n^2 < E_+ < n^3/K.
3. **M1: open.** Known: n <= sqrt(p) + 3 (second moment), n <= 1 + sqrt(2p-1) for perfect matchings (black box), n <= sqrt(p) + 2 for reflection matchings (Yip, Proposition 3.2), and n <= 4 + sqrt(2p-6) for perfect matchings (Theorem A, a mechanism, not an improvement).
4. **Located obstruction (proved).** In schemes linear in the character with vanishing chi-free part, each exceptional point costs its full multiplicity (Proposition R, Corollary R1, Lemma P). The remaining gap is the nonvanishing of the auxiliary polynomial outside the injective range (Proposition C, Lemma T). The multiplicity cost alone is not fatal at the level of counts (section 5.1).
5. **Finite evidence.**
   - M(p) for p <= 241, independently confirmed.
   - Rank attainment at generic positions, with a rank drop at reflection matchings.
   - No configuration in Z among 32 configuration-prime pairs.
   - No genuine set reaches regime III at p <= 241.
   - Perfect-matching sets on squares r <= 13 stay below r.

## Sources consulted on the web, 2026-12-08

- [Yip, arXiv:2309.10950v2](https://arxiv.org/html/2309.10950v2), HTML. Read through a fetch tool for Propositions 3.1 and 3.2 (statements and proof structure, including the derivative formula and the Vandermonde system), Lemma 2.5, Theorem 2.6 and Theorem 1.6. No file was downloaded or executed.
- Hanson-Petridis (arXiv:1905.09134) was not re-read. No R327 theorem depends on it; it enters only through the black-box comparison (HP1), which was checked in the R326 audit.

## Appendix: the audit's own computations

Scratchpad directory /private/tmp/claude-501/s/847047562944/scratchpad/a327/ (session-specific, may be cleared). Run with /Users/lyuyuwei/Paley/.venv/bin/python -I. Every result above comes from these files.

| File | SHA-256 | Purpose, run time |
|---|---|---|
| search.py | d75901c3915b7dde084387b6a01ef880bc9617e123b9f204fca1d50eee6e86bb | complete search, one (p, target) per call |
| fulltable.py | 6e4063563d381ce395f407ad5b69444f079f068d35b835835bde62a0ea8bc7b8 | runs search.py at M(p) and M(p)+1 for all 24 primes, checks witnesses; about 10 s |
| fulltable.out | 829079cca488989e1d5ec0c22a8e895b7891a465e827ed46474cfef00ce7a39e | 24 lines, all confirmed |
| scheme.py | c6e0968e3ab4e73e4956bbdad880ecc7950819cb907cdb498c6c6473a9511a69 | direct-definition scheme, Proposition R, rank attainment; 3 s |
| scheme.out | 6cd46a5a9ec429fde55a9238bcd17c649c255cf47313f7252fae742d4a26052a | section 4.2 |
| nvtest.py | 2810496462ef93453b16282d8a1b3fcbf8baf68d75b4614c7a3b1d2e1338f52d | regime III NV on structured configurations; about 3 min |
| nvtest.out | 9842020b7261fe04991ef98a555a89808246fb6d8fe52368e8b662ab9bbab603 | section 4.3 (contains timings, so the hash is not reproducible) |
| topcoef.py | a864067dad3344218a28e367ba07c95a544d84552d45b6718022e2b3e0d908b9 | rank of top coefficients on S |
| topcoef.out | 031274dcf731e078a0389edeac9afe33a74b1784e4a4e576cb5343e64eca7d16 | section 3.4 |
| admiss.py | 937f858a448226a397c43f854e4665867e7afb7a965dcac566e3b2ed164985be | n_min(p) |
| admiss.out | 5c79ee044b9effe46a53092eec1af3cb1151a710eb0cb74825df79b635e1376b | section 4.4 |
| squares_pm.py | 9515bd5ff0b5e4163cceba0940c844deb454f758fecca5996320b5eb119297a5 | perfect matchings on squares |
| squares_pm.out | 3465ef96efcc94aafabd09a138590ecb623c90355560d376a22d4203a0682a55 | section 4.5 (contains timings) |

The search script is reproduced here because it carries item 4.

~~~python
"""Audit R327: independent complete search for the largest A in F_p whose bad graph
(pairs with nonsquare difference) has maximum degree <= 1.
Different method from the worker: normalize {0,1} in A (valid for n >= 3: if A-{0}
contains no square, 0 has n-1 bad neighbours), include/exclude branching with a
colouring bound (a bad-clique meets a feasible set in at most 2 points)."""
import sys, json, time
p = int(sys.argv[1]); target = int(sys.argv[2])
sq = [False]*p
for x in range(1, p): sq[x*x % p] = True
good = [0]*p; bad = [0]*p
for x in range(p):
    for y in range(p):
        if y != x:
            if sq[(x-y) % p]: good[x] |= 1 << y
            else: bad[x] |= 1 << y
def bits(m):
    while m:
        l = m & -m; yield l.bit_length()-1; m ^= l
def colour_bound(C):
    k = 0; rest = C
    while rest:
        k += 1; cls = 0; avail = rest
        while avail:
            v = (avail & -avail).bit_length()-1
            cls |= 1 << v; avail &= ~(1 << v); avail &= bad[v]
        rest &= ~cls
    return 2*k
nodes = [0]; found = []
def rec(chosen, size, deg, C):
    nodes[0] += 1
    if size >= target:
        found.append(chosen); return True
    if size + bin(C).count('1') < target: return False
    if size + colour_bound(C) < target: return False
    v = (C & -C).bit_length()-1
    nb = bad[v] & chosen
    ok = True
    if nb:
        u = nb.bit_length()-1
        if nb & (nb-1) or deg[u] >= 1: ok = False
    if ok:
        nd = dict(deg); nd[v] = 0
        if nb:
            u = nb.bit_length()-1; nd[u] = 1; nd[v] = 1
        newchosen = chosen | (1 << v)
        NC = 0
        for w in bits(C & ~(1 << v)):
            bw = bad[w] & newchosen
            if bw == 0: NC |= 1 << w
            elif bw & (bw-1) == 0 and nd[bw.bit_length()-1] == 0: NC |= 1 << w
        if rec(newchosen, size+1, nd, NC): return True
    return rec(chosen, size, deg, C & ~(1 << v))
t = time.time()
start = 1 | 2
deg = {0: 0, 1: 0}
C = 0
for w in range(2, p):
    bw = bad[w] & start
    if bw == 0 or bw & (bw-1) == 0: C |= 1 << w
res = rec(start, 2, deg, C)
out = {"p": p, "target": target, "exists": res, "nodes": nodes[0], "sec": round(time.time()-t, 1)}
if found: out["witness"] = [i for i in range(p) if found[0] >> i & 1]
print(json.dumps(out))
~~~

(The saved search.py also contains an unused helper, feasible_cands, which is omitted above. The hash in the table refers to the saved file.)
