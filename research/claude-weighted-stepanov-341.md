# R341 line A: a Wronskian Stepanov inequality. RNC and M1 follow

Worker: Claude Fable 5.2 subagent, round 341, line A (exception-tolerant or weighted Stepanov methods). This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. Date: 2026-12-10.

Labels: [P] proved in this report in full; [C] cited, with the place; [N] numerical, finite or heuristic. Brief: coordination/missions/round-341/fable-weighted-stepanov-341.brief.md. Checker: [script](paley-341-stepanov-wronskian-check.py) (exact arithmetic, about ten seconds, deterministic; section 6).

## 1. Verdict

- **Target chosen:** Theorem W below, an inequality for the Wronskian determinant of rho + 1 Hanson-Petridis polynomials. It is a product-of-characters scheme (multilinear of degree rho + 1 in the character values), so it lies outside the class barred by R327 Proposition R.
- **First step:** the case rho = 1 (two polynomials, a 2 x 2 Wronskian), which gives n(n-3) <= p - 3 for every M1 set, with nonvanishing proved by a degree count.
- **Outcome (A): proved, for the first step and for the whole target.** [P] Theorem W holds for every rho. [P] Corollary M: every set with at most one bad neighbour per point has n <= sqrt(d) + d^{1/4} + 2, d = (p-1)/2. This is **M1**, with any c_0 < 1 - 1/sqrt(2). [P] Corollary R: every A in F_p with E bad ordered pairs, eps = E/n^2, has n^2 (1 - 2 sqrt(eps(1-eps))) <= d + 2n. This is **RNC** (R326 Section 0) for every eps_0 < (2 - sqrt(3))/4 = 0.0669..., for example eps_0 = 0.05 and c_0 = 0.05.
- The proofs are self-contained (no cited theorem is used; rho = 0 is the Hanson-Petridis bound itself). The one step that fails at squares is the exact degree of the polynomials, which needs d + kappa < characteristic.
- Exact finite checks agree: orders of vanishing and degrees on genuine sets, the inequality on all 2^17 subsets of F_17, and the bound of Corollary M equals the exhaustive maximum M(p) of R327 at p = 5, 17, 37, 101.
- **Not claimed:** (G), U(c), anything about weighted (non-indicator) test functions, or novelty beyond a web search. RNC is a barrier input toward (G), not (G). The result is unaudited; it contradicts no bound on record, but it closes a statement that R324 to R340 recorded as open, so it needs an independent audit before it is used.

## 2. Line plan

1. **Target lemma (Theorem W, Paley case).** For A in F_p, n = |A|, delta_b the number of bad neighbours of b in A, integers rho, kappa >= 0 with rho + kappa = n - 1, kappa <= d, and r_b = max(0, rho + 1 - delta_b): sum_b r_b (kappa - rho - 1 + r_b) <= (rho + 1)(d - rho).
2. **Payment.** It implies M1 (research/claude-matching-near-clique-327.md, section 0) and RNC (research/claude-robust-near-clique-326.md, Section 0), both in full, with explicit constants. Toward (G) the chain is the recorded one and no more: RNC is the robust clique bound that R324 Proposition D (research/claude-dispersion-proof-route-324.md, section 2.2) showed to be a necessary consequence of U(c), and the prime-specific step 3 of route (b) there for general near-cliques; the route table row C24 (research/claude-route-status-audit-332.md) lists RNC among the missing inputs of the structured half. No implication from RNC to (G) is claimed.
3. **Input that fails at squares.** The polynomials f_s have exact degree d - rho + s because binom(d + kappa, i) is nonzero modulo p, which needs d + kappa < p = characteristic. On F_{r^2} with A = F_r one has d > r and the f_s vanish identically (checked, section 5). The statement is false there: the subfield is a clique of size sqrt(q).
4. **Not a restatement (filter 13), and filters 1 to 12.** Theorem W contains no hypothesis about the set and is not M1, RNC, NV, UNV or GS; it is a new inequality from which M1 and RNC follow by elementary steps. Filter 1: one step fails at squares (item 3). Filter 2: the complexity rho + 1 grows with p (rho of order p^{1/4} for M1, of order sqrt(eps) n for RNC). Filter 5: the scheme is not linear in the character values; the cost of an exceptional pair is one row of a determinant, not the multiplicity (section 4.8). Filter 6: no statement about theta or about weights is made. Filters 3, 4, 7 to 12 concern other objects.
5. **First step.** rho = 1: W = f_0 f_1' - f_0' f_1 is nonzero of degree 2(d-1) and vanishes to order kappa - 1 = n - 3 at each point with one bad neighbour. Decidable in a round: it is a proof or a failed order count.
6. **Next two steps.** (a) General rho and the passage from a degree bound per point to a bound on the number of bad pairs (convexity). Done here. (b) Beyond indicators: the first non-flat test function (Lemma 2L, section 8). Open.
7. **Stop rule, fixed before the attack.** The line stops if the Wronskian cannot be certified nonzero, or if the order count gives no constant below 1 for perfect matchings. **Check against known bounds:** for a perfect matching the known tools give n <= sqrt(p) + 3 (second moment), n <= 1 + sqrt(2p-1) (black box), n <= 4 + sqrt(2p-6) (R327 Theorem A), n <= sqrt(p) + 2 for reflection matchings only (Yip), and the conditional regimes II and III of R327 need GS or NV. R326 Proposition 2 and R327 section 5 record that none of these goes below sqrt(p). So a constant below 1 for arbitrary matchings cannot be met by known tools alone. The rule is not met: the line produced (1/sqrt(2) + o(1)) sqrt(p).

## 3. Literature findings

- [C] Hanson and Petridis, "Refined estimates concerning sumsets contained in the roots of unity", arXiv:1905.09134 (Proc. London Math. Soc. 2021): if A + B lies in mu_d union {0} then |A||B| <= d + |A cap (-B)|. Statement as recorded in R326 section 0 and its audit, and as quoted by a later arXiv paper in a search result. Not re-read at source in this round. Theorem W at rho = 0 is this inequality, and the proof here does not use it.
- [C] Yip, "Restricted sumsets in multiplicative subgroups", arXiv:2309.10950 (Canad. J. Math.): Theorem 1.6, |A| <= sqrt(2(p-1)/k + 1) + 1 when the restricted sumset of A lies in the subgroup of index k (as read at source in the R327 audit, section 2.3). For squares this is about sqrt(p). Remark 4.9 below gives sqrt(p/2) + O(p^{1/4}).
- [C, abstract and fetched summary only] Cochrane, Yip and Yoo, "Additive decompositions of multiplicative subgroups via differential identities", arXiv:2608.02568v3 (2026): Hanson-Petridis-type polynomials with exact containment; its stability results are of additive-constant type (for example omega(P_p) <= (1 + sqrt(2p-17))/2 for p > 41, n(n-1) <= d - 2). No exceptional pairs in positive proportion, no determinant of several auxiliary polynomials. Rudnev and Tyrrell, arXiv:2607.24270; Yip and Yoo, arXiv:2607.25711; Kim, Yip and Yoo, arXiv:2602.20919: abstracts only, same scope.
- Web searches on 2026-12-10 for a robust or near-clique version of Hanson-Petridis, for a constant-factor improvement of the bilinear bound sqrt(p|A||B|) for arbitrary sets, and for Wronskians in this context returned nothing. This is "not found", not "does not exist". R324 section 2.2 and the R326 report recorded the same negative finding.
- [C, from memory, not checked at source] Wronskian determinants are classical in the Stepanov circle of ideas: Stohr and Voloch (Proc. London Math. Soc. 1986) bound points on curves through Wronskians and order sequences. The order-sequence argument of Lemma 4 is of that type. I do not know of a use for sumsets in subgroups.
- If Theorem W or Corollary R is in the literature, I did not find it; the audit should repeat the search. (G) itself was not found proved anywhere.

## 4. Statements and proofs

### 4.0 Notation

p is a prime, d >= 1 an integer. In the Paley case p = 1 mod 4, d = (p-1)/2, and x^d = chi(x) for x != 0. For a finite set Y in F_p put omega(t) = prod_{y in Y} (t - y). (m)_k = m(m-1)...(m-k+1) is the falling factorial. ord_x g is the order of vanishing of a polynomial g at x. D is d/dt and g^{(k)} = D^k g.

For A in F_p: n = |A|; N(b) = {a in A : chi(b-a) = -1}; delta_b = |N(b)|; E = E(A) = sum_b delta_b, the number of bad ordered pairs, as in R326 Section 0.

### 4.1 Theorem W

**Theorem W [P].** Let p be an odd prime and d >= 1 an integer. Let Y in F_p with |Y| = n >= 1, let X be a subset of F_p, and let rho, kappa >= 0 be integers with

rho + kappa = n - 1,  rho <= d,  d + kappa <= p - 1.

For x in X put N(x) = {y in Y : y != x, (x-y)^d != 1}, delta_x = |N(x)|, tau_x = 1 if x is not in Y and tau_x = 0 if x is in Y, and r_x = max(0, rho + 1 - delta_x). Then

sum_{x in X} r_x max(0, kappa + tau_x - rho - 1 + r_x) <= (rho + 1)(d - rho).

Paley case, X = Y = A: with kappa = n - 1 - rho <= d,

(W) sum_{b in A} r_b max(0, kappa - rho - 1 + r_b) <= (rho + 1)(d - rho),  r_b = max(0, rho + 1 - delta_b).

X is the set of points, Y the set of shifts. rho = 0 and no bad pair gives |X||Y| - |X cap Y| <= d, the Hanson-Petridis inequality.

Worked instance: p = 17, A = {0,1,2,3,4}. The bad pairs are {0,3} and {1,4}; 2 has none. With rho = 1, kappa = 3: four points contribute 1(3 - 2 + 1) = 2 and one contributes 2(3 - 2 + 2) = 6, total 14 = (rho+1)(d-rho) = 2 x 7. Equality.

**The polynomials.** For 0 <= s <= rho let c_{s,y} = y^s / omega'(y) and

f_s(t) = sum_{y in Y} c_{s,y} (t - y)^{d+kappa}  (s < rho),   f_rho(t) = sum_{y in Y} c_{rho,y} (t - y)^{d+kappa} - (-1)^kappa.

W(t) = det( f_s^{(j)}(t) )_{0 <= s, j <= rho} is their Wronskian.

**(L) Lagrange moments [P].** sum_{y in Y} y^j / omega'(y) is 0 for 0 <= j <= n-2 and 1 for j = n-1. *Proof.* For j <= n-1 the polynomial sum_y y^j omega(t)/((t-y) omega'(y)) has degree at most n-1 and agrees with t^j at the n points of Y, so it equals t^j. Compare the coefficients of t^{n-1}. QED

### 4.2 Lemma 1: exact degrees. This is the step that fails at squares

**Lemma 1 [P].** deg f_s = d - rho + s for 0 <= s <= rho, with leading coefficient (-1)^{n-1-s} binom(d+kappa, n-1-s), which is nonzero in F_p.

*Proof.* The coefficient of t^{d+kappa-i} in sum_y c_{s,y} (t-y)^{d+kappa} is (-1)^i binom(d+kappa, i) sum_y y^{s+i}/omega'(y). By (L) it is 0 for s + i <= n - 2, and for i = n - 1 - s it is (-1)^i binom(d+kappa, i). Here 0 <= i = kappa + rho - s <= d + kappa <= p - 1, so the binomial coefficient is a quotient of products of integers in [1, p-1] and is nonzero modulo p. The degree is d + kappa - (n-1-s) = d - rho + s >= 0. The constant subtracted from f_rho does not change its degree d >= 1. QED

*At squares.* Over F_{r^2} with d = (r^2-1)/2 the top index d + kappa exceeds the characteristic r and the binomial coefficients can vanish. For Y = F_r every f_s is identically zero for r = 7, 11, 13 and rho <= 2 (section 5). Lemma 1 is the only place where the characteristic is compared with d.

### 4.3 Lemma 2: the jets at a point lie in the span of the bad shifts

**Lemma 2 [P].** Let x in X and m_x = kappa + tau_x. For 0 <= s <= rho and 0 <= k < m_x,

f_s^{(k)}(x) = (d+kappa)_k sum_{y in N(x)} c_{s,y} ((x-y)^d - 1) (x-y)^{kappa-k}.

Consequently f_s = sum_{y in N(x)} c_{s,y} e_{x,y} modulo (t-x)^{m_x}, where e_{x,y}(t) = (1 - (x-y)^{-d}) (t-y)^{d+kappa}. In particular the classes of f_0, ..., f_rho modulo (t-x)^{m_x} span a space of dimension at most delta_x.

*Proof.* Let g_s = sum_y c_{s,y}(t-y)^{d+kappa}. Then g_s^{(k)}(x) = (d+kappa)_k sum_y c_{s,y} (x-y)^{d+kappa-k}, and d + kappa - k >= d >= 1 since k <= kappa. If x is in Y the term y = x is 0. For y != x write (x-y)^{d+kappa-k} = (x-y)^d (x-y)^{kappa-k} with kappa - k >= 0, and (x-y)^d = 1 + ((x-y)^d - 1); the second summand is 0 unless y is in N(x). Hence

g_s^{(k)}(x) = (d+kappa)_k [ S_0 + sum_{y in N(x)} c_{s,y}((x-y)^d - 1)(x-y)^{kappa-k} ],  S_0 = sum_{y in Y, y != x} c_{s,y} (x-y)^{kappa-k}.

S_0 equals the sum over all of Y: this is trivial if x is not in Y, and if x is in Y then tau_x = 0, so k < kappa and the term y = x is (x-x)^{kappa-k} = 0. Now y^s (x-y)^{kappa-k} is a polynomial in y of degree s + kappa - k <= rho + kappa = n - 1, with equality exactly when s = rho and k = 0, where its leading coefficient is (-1)^kappa. By (L), S_0 = (-1)^kappa if (s,k) = (rho,0) and S_0 = 0 otherwise. For (s,k) = (rho,0) the factor (d+kappa)_0 is 1 and the constant in the definition of f_rho cancels S_0; for k >= 1 the constant has derivative 0. This proves the formula.

For the congruence: e_{x,y}^{(k)}(x) = (1 - (x-y)^{-d}) (d+kappa)_k (x-y)^{d+kappa-k} = (d+kappa)_k ((x-y)^d - 1)(x-y)^{kappa-k}. So f_s and sum_{y in N(x)} c_{s,y} e_{x,y} have the same derivatives of order k < m_x at x. Since k <= kappa <= p - 1 - d < p, k! is invertible, the Taylor coefficients agree, and the two polynomials are congruent modulo (t-x)^{m_x}. QED

For c_{s,y} of general form this is R326 Lemma 4 and R327 Proposition R with scalar coefficients. The new point is how it is used: not to force one polynomial to vanish, but to bound the dimension of the jet space of a whole family.

*At squares.* Lemma 2 holds over every finite field of odd order as long as kappa is below the characteristic.

### 4.4 Lemmas 3 and 4: orders of a Wronskian

**Lemma 3 [P].** For polynomials g_0, ..., g_rho over a field and a point x, ord_x det(g_i^{(j)})_{0 <= i,j <= rho} >= sum_i ord_x g_i - rho(rho+1)/2.

*Proof.* If g = (t-x)^o h then g' = (t-x)^{o-1}(o h + (t-x) h'), so ord_x g^{(j)} >= ord_x g - j in every characteristic. The determinant is a signed sum of products prod_i g_i^{(sigma(i))} over permutations sigma of {0, ..., rho}, each of order at least sum_i (ord_x g_i - sigma(i)) = sum_i ord_x g_i - rho(rho+1)/2. QED

**Lemma 4 [P].** Let U be a space of polynomials of dimension rho + 1 and x a point. The set {ord_x g : g in U, g != 0} has exactly rho + 1 elements o_0 < o_1 < ... < o_rho, and U has a basis g_0, ..., g_rho with ord_x g_i = o_i. If a subspace K of U has all its nonzero elements of order at least m, then at least dim K of the o_i are at least m.

*Proof.* Let U_j = {g in U : ord_x g >= j}. This is a decreasing chain of subspaces from U_0 = U to 0, and dim U_j - dim U_{j+1} <= 1 because U_{j+1} is the kernel on U_j of the coefficient of (t-x)^j. So exactly rho + 1 indices j have U_j != U_{j+1}; these are the orders, and g_i is any element of U_{o_i} outside U_{o_i + 1}. The same count inside K gives dim K distinct orders of elements of K; they are orders of elements of U and are at least m. QED

### 4.5 Proof of Theorem W

Let U be the span of f_0, ..., f_rho. By Lemma 1 the degrees e_s = d - rho + s are distinct, so dim U = rho + 1.

*Step 1: W is not zero and deg W = (rho+1)(d-rho).* The entry f_s^{(j)} has degree at most e_s - j, and the coefficient of t^{e_s - j} in it is lc(f_s) (e_s)_j. So the coefficient of t^{sum_s e_s - rho(rho+1)/2} in W is prod_s lc(f_s) times det((e_s)_j)_{s,j}. Since (e)_j is a monic polynomial of degree j in e, this determinant is the Vandermonde product prod_{s < s'} (e_{s'} - e_s) = prod_{s < s'} (s' - s), an integer whose prime factors are at most rho <= d < p. With Lemma 1 the coefficient is nonzero. Finally sum_s e_s - rho(rho+1)/2 = (rho+1)(d-rho) + rho(rho+1)/2 - rho(rho+1)/2.

*Step 2: ord_x W >= r_x (kappa + tau_x - rho - 1 + r_x) for every x in X.* By Lemma 2 the reduction map from U to F_p[t]/(t-x)^{m_x} has image of dimension at most delta_x. Its kernel K has dimension at least rho + 1 - delta_x, hence at least r_x, and its nonzero elements have order at least m_x. By Lemma 4 the orders o_0 < ... < o_rho of U at x satisfy o_i >= i for all i, and the r_x largest satisfy o_{rho - r_x + 1 + j} >= m_x + j for 0 <= j < r_x. For the basis g_i of Lemma 4, det(g_i^{(j)}) = c W with c != 0 the determinant of the change of basis. Lemma 3 gives, with r = r_x,

ord_x W >= sum_{i=0}^{rho-r} i + sum_{j=0}^{r-1} (m_x + j) - rho(rho+1)/2 = r m_x - r(rho + 1 - r).

(With e = rho + 1 - r: e(e-1)/2 + r(r-1)/2 - (r+e)(r+e-1)/2 = -r e.) Also ord_x W >= 0.

*Step 3.* W != 0 has at most deg W zeros with multiplicity, and the points of X are distinct. QED

**What the proof uses.** The field enters through Lemma 1 (d + kappa < p) and through the invertibility of k! for k <= kappa and of the integers up to rho. Nothing else is prime-specific. The relation p = 1 mod 4 is not used in Theorem W; it only makes the bad relation symmetric in the corollaries.

### 4.6 Corollary M: the statement M1

**Corollary M [P].** Let p = 1 mod 4 be prime, d = (p-1)/2, and let A in F_p have delta_b <= 1 for every b in A. Then for every integer rho with 1 <= rho <= n - 2 and n - 1 - rho <= d,

n rho (n - 2 - rho) <= (rho + 1)(d - rho).

Consequently, for p >= 13, n <= sqrt(d) + d^{1/4} + 2 = sqrt(p/2) + O(p^{1/4}). So M1 holds with every c_0 < 1 - 1/sqrt(2) = 0.2928...

*Proof.* Apply (W) with kappa = n - 1 - rho >= 1. A point with delta_b = 1 has r_b = rho and contributes rho(kappa - 1) >= 0. A point with delta_b = 0 has r_b = rho + 1 and contributes (rho+1) kappa >= rho(kappa - 1). So the left side of (W) is at least n rho (kappa - 1) = n rho (n - 2 - rho).

For the explicit bound let B = sqrt(d) + d^{1/4} + 2 and suppose n > B. Subsets of A satisfy the hypothesis, so we may replace A by a subset of size n' = floor(B) + 1 > B. Let rho = ceil(d^{1/4}) >= 1. Then n' - 2 - rho > sqrt(d) - 1 >= 0 and n' - 1 - rho <= B - d^{1/4} = sqrt(d) + 2 <= d (as d >= 6). The inequality reads n'^2 - (rho+2) n' <= (1 + 1/rho)(d - rho) = d + d/rho - rho - 1, that is

(n' - (rho+2)/2)^2 <= d + d/rho + rho^2/4 < d + d^{3/4} + (d^{1/4} + 1)^2/4 = (sqrt(d) + (d^{1/4}+1)/2)^2 - sqrt(d).

Hence n' < (rho+2)/2 + sqrt(d) + (d^{1/4}+1)/2 < (d^{1/4}+3)/2 + sqrt(d) + (d^{1/4}+1)/2 = B, a contradiction. QED

The case rho = 1 is n(n-3) <= p - 3: the first step of the plan. It is already slightly better than the second moment (n <= sqrt(p) + 3) and is a certified Stepanov proof of that strength for arbitrary matchings, which R327 had only under the open statement GS.

[N, exact finite] Against the exhaustive maxima M(p) of R327 section 6 (audited there): the largest n allowed by Corollary M is 3, 5, 5, 6, 7, 7, 8, 8, 9, 10, 10, 10 for p = 5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, against M(p) = 3, 4, 5, 5, 7, 6, 7, 7, 8, 9, 8, 10. It equals M(p) at p = 5, 17, 37 and 101 and is never below M(p) for the 24 primes up to 241.

| p | Hanson-Petridis, exact cliques | Corollary M, bad degree <= 1 | second moment, bad degree <= 1 |
|---|---|---|---|
| 101 | 7 | 10 | 13 |
| 1009 | 22 | 28 | 34 |
| 10009 | 71 | 80 | 103 |
| 100049 | 224 | 239 | 319 |
| 1000033 | 707 | 734 | 1003 |

(Each entry is the largest n the bound allows; integer arithmetic.)

### 4.7 Corollary R: the statement RNC, and the character-sum form

**Lemma A (averaging) [P; this is the step of the R326 audit, section 1.2].** If A has E bad ordered pairs and 2 <= n' <= n, some subset A' of size n' has E(A') <= E n'(n'-1)/(n(n-1)) <= (E/n^2) n'^2. *Proof.* A uniformly random n'-subset contains a given ordered pair with probability n'(n'-1)/(n(n-1)), and (n'-1) n <= n'(n-1). QED

**Corollary R [P].** Let p = 1 mod 4 be prime, d = (p-1)/2, A in F_p with n <= d + 1, E = E(A), eps = E/n^2 <= 1/2, and gamma = sqrt(eps(1-eps)). Then

n^2 (1 - 2 gamma) <= d + 2n.

*Proof.* Let R = max(1, ceil(gamma n)), rho = R - 1 and kappa = n - R. Then 0 <= kappa <= d (as n <= d + 1) and rho <= d. If n - 2R < 0 then n < 2 gamma n + 2, so n^2(1 - 2 gamma) < 2n and we are done. Otherwise c := kappa - rho - 1 = n - 2R >= 0. The function g(r) = r(c + r) is convex, nonnegative and increasing on r >= 0, and r_b >= R - delta_b, so by Jensen the left side of (W) is at least n g(rbar) with rbar the mean of the r_b, and rbar >= R - E/n = R - eps n >= 0 (because R >= gamma n >= eps n for eps <= 1/2). Hence

n (R - eps n)(n - R - eps n) <= R (d - R + 1) <= R d.

Both factors on the left are nonnegative (the second is c + (R - eps n)). Divide by R: n a b <= d with a = 1 - eps n/R and b = n - R - eps n. Here a >= a_0 := 1 - eps/gamma >= 0 because R >= gamma n (read eps/gamma as 0 when eps = 0), and b >= b_0 := n(1 - gamma - eps) - 1 because R <= gamma n + 1. If b_0 >= 0 then n a_0 b_0 <= n a b <= d; if b_0 < 0 then n a_0 b_0 <= 0 <= d. So in all cases n (1 - eps/gamma)(n(1 - gamma - eps) - 1) <= d. Since (gamma - eps)(1 - gamma - eps) = gamma - gamma^2 - eps(1 - eps) = gamma - 2 gamma^2, we have (1 - eps/gamma)(1 - gamma - eps) = 1 - 2 gamma, and therefore n^2 (1 - 2 gamma) <= d + n(1 - eps/gamma) <= d + n. QED

**Corollary RNC [P].** Let 0 <= eps_0 < (2 - sqrt(3))/4 = 0.06698..., gamma_0 = sqrt(eps_0(1 - eps_0)) < 1/4 and theta_0 = 1 - 2 gamma_0 > 1/2. For every prime p = 1 mod 4 with p >= 17 and every A in F_p with E(A) <= eps_0 n^2,

n <= (1 + sqrt(1 + theta_0 d))/theta_0 <= sqrt(p/(2 theta_0)) + 4,  and 1/sqrt(2 theta_0) < 1.

So RNC holds with this eps_0 and every c_0 < 1 - 1/sqrt(2 theta_0).

*Proof.* Let B = (1 + sqrt(1 + theta_0 d))/theta_0, the positive root of theta_0 z^2 - 2z - d. B <= sqrt(d/theta_0) + 2/theta_0 < sqrt(2d) + 4 <= d for d >= 8. If n > B, Lemma A gives a subset A' of size n' = floor(B) + 1 <= d + 1 with eps' <= eps_0. As eps -> sqrt(eps(1-eps)) increases on [0, 1/2], Corollary R gives theta_0 n'^2 <= d + 2n', so n' <= B, a contradiction. QED

| eps_0 | 0.001 | 0.01 | 0.02 | 0.04 | 0.05 | 0.06 |
|---|---|---|---|---|---|---|
| lim sup n/sqrt(p) at most (this report) | 0.7306 | 0.7901 | 0.8333 | 0.9068 | 0.9415 | 0.9759 |
| second moment 1/(1 - 2 eps_0) | 1.0020 | 1.0204 | 1.0417 | 1.0870 | 1.1111 | 1.1364 |

(binary64 evaluation of the closed forms.) As eps_0 tends to 0 the constant tends to 1/sqrt(2), the Hanson-Petridis constant.

**Corollary S (character-sum form) [P].** For A as in Corollary R with S(A) = sum_{a != b in A} chi(a-b) = n(n-1) - 2E >= 0 and D = d + 2n <= n^2:

S(A) + n <= sqrt( D (2 n^2 - D) ),  that is  S(A) <= n sqrt(p) ( sqrt(1 - p/(4n^2)) + o(1) ).

*Proof.* Put u = 1 - 2 gamma. Then (S + n)^2 = n^4 (1 - 2 eps)^2 = n^4 (1 - 4 gamma^2) = n^4 u(2 - u), and u(2-u) increases on [0,1]. Corollary R gives u <= D/n^2 <= 1. QED

So the second-moment (Hoffman-type) bound S(A) <= n sqrt(p) is improved by the factor sqrt(1 - p/(4n^2)) for every set with n >= sqrt(p/2), whatever its density of bad pairs. In the notation of R324: the Rayleigh quotient of the indicator of any set of at most K sqrt(p) points for the normalized Paley matrix is at most sqrt(1 - 1/(4K^2)) + o(1). This is U(c) restricted to indicator test functions, and nothing more (section 8).

*Sanity checks on the corollaries [N].* A point with its full neighbourhood (|X| = 1, |Y| = d, no bad pair) gives equality in Theorem W at rho = 0; W then has all its d zeros at that point (checked at p = 29, 37). The heuristic annealing of the R326 audit found sets with n = sqrt(p) and eps about 0.13 to 0.17 at p = 113 to 353; Corollary R allows n up to about 1.24 sqrt(p) at eps = 0.13, so there is no conflict. By the identity 2(1 - 2 gamma) - (1 - 2 eps)^2 = (1 - 2 gamma)^2 >= 0, Corollary R is asymptotically at least as strong as the second moment n(1 - 2 eps) <= sqrt(p) for every eps, with equality only at eps = 1/2.

### 4.8 How the scheme escapes R327 Proposition R, and what replaces NV

- R327 Proposition R concerns one polynomial F = sum_a G_a (t-a)^d + H with vanishing chi-free part: its jet at b is 2 sum_{a in N(b)} G_a (t-a)^d, so F vanishes to order m at b only if the bad shifts are killed there, at the cost of the multiplicity. Lemma 2 is the same computation. Theorem W does not ask any one member of the family to vanish at all points. It uses that the jets at b of the whole (rho+1)-dimensional family lie in a space of dimension delta_b, so rho + 1 - delta_b independent members vanish at b, a different combination at each b (for a matching, f_s - b'^s f_0 with b' the partner of b). The Wronskian is the one polynomial that vanishes wherever some combination does.
- W is multilinear and alternating in f_0, ..., f_rho, and each f_s is linear in the (t-a)^{d+kappa}. So W is a form of degree rho + 1 in the character polynomials: a product-of-characters scheme with determinantal weights. Its degree is (rho+1)(d-rho), and at a point with one bad neighbour its order is rho(kappa-1): the exceptional pair costs the fraction 1/(rho+1) of the zeros, not the multiplicity.
- R327 section 2 looked for a paired scheme and found that the pairing b -> b' gives n m scalar conditions with no mechanism to collapse them. Here nothing has to be collapsed: no linear system is solved, and the partner enters only through the dimension count.
- Nonvanishing, the located gap of R327 (NV, UNV, GS), is not needed. W != 0 follows from the distinct degrees d - rho, ..., d of Lemma 1. For perfect matchings Corollary M reaches the constant 1/sqrt(2) that regime III of R327 would give under NV, and the count of the R327 audit, section 5.1 ("conditional on NV, RNC with c_0 close to 1 - 1/sqrt(2)") is now a theorem with the same numerology: loss 1 + O(sqrt(eps)).

### 4.9 Remarks

- **Restricted sumsets [P, by-product].** Let d divide p - 1, S the subgroup of order d, and A in F_p with a + a' in S union {0} for all a != a' in A. Take X = A, Y = -A in Theorem W: (x-y)^d = 1 unless y = -x, so delta_x <= 1, and as in Corollary M, n rho (n - 2 - rho) <= (rho+1)(d - rho) whenever d + n <= p. For squares this is |A| <= sqrt(p/2) + O(p^{1/4}), against sqrt(p) + O(1) in Yip's Theorem 1.6 [C, section 3]. Checked numerically only through the general-exponent rows of section 6.
- **Bipartite form.** For disjoint X and Y the same convexity argument gives |X||Y|(1 - 2 sqrt(eps(1-eps))) <= d + |X|, eps the fraction of bad pairs in X x Y (need |Y| <= d + 1). I state this without writing the proof out; it is not used.
- **Not covered: signed patterns.** If the good pattern is chi(a-b) = s_a s_b for a sign vector s taking both values, the natural polynomials sum_a s_a c_a (t-a)^{d+kappa} keep the jets of Lemma 2 but lose Lemma 1: the moments of s_a c_a do not vanish, the degree is d + kappa, and the distinct-degree certificate is gone. Imposing two families of moment conditions returns n <= sqrt(p). So "signed near-cliques" (two cliques with all cross pairs bad) are not bounded below sqrt(p) here. A constant sign is fine (independent sets, by dilation).
- **Odd prime powers** were not examined.

## 5. Controls, and where each step fails at squares

| Control | Prediction for RNC and M1 | Here |
|---|---|---|
| Ordinary prime | Pass | Proved (Corollaries M, R, RNC). |
| Reversed prime | Pass, equivalent | x -> g x with chi(g) = -1 exchanges good and bad; sizes are preserved. |
| Ordinary square q = r^2 | Fail | The subfield is a clique of size r. Lemma 1 fails: [N, exact] for Y = F_r in F_{r^2} and rho = 0, 1, 2 all f_s are identically 0 at r = 7, 11, 13 (and at r = 5 for rho <= 1), so W = 0. At r = 5, rho = 2 the three f_s happen to have the prime-field degrees and the inequality holds with equality 30 = 30. |
| Reversed square | Fail | g F_r with chi(g) = -1. |
| Odd prime powers | Pass expected | Not examined. |

Step by step: (L), Lemma 2, Lemma 3, Lemma 4, the convexity step and Lemma A hold over every finite field of odd order (Lemma 2 for kappa below the characteristic). Lemma 1 and Step 1 of the proof (W != 0) need d + kappa < characteristic and are false at squares. This is the same input as Hanson-Petridis and as R326 Lemma 3.

## 6. Exact finite checks

Script: research/paley-341-stepanov-wronskian-check.py. Polynomial arithmetic over F_p with python-flint; determinants by cofactor expansion; orders by repeated exact division. Seeded randomness only. 148 rows, all pass. SHA-256 of the script: d7ac6a65c411a97de1da7bd25804b9c51dd91e8b6ac6d10db1e90d73e3b3a940. The rows test the statements, not the proofs.

| Rows | Content | Result |
|---|---|---|
| wronskian, genuine | Perfect-matching sets {0,1,4,17,18,23,24,37,82,88} in F_101, {0,1,2,3,33,34,35,36} in F_97, {0..9} in F_193, and the M1 set {0..10} in F_241; rho = 0..4 (0..3 at p = 97) | deg f_s = d - rho + s; deg W = (rho+1)(d-rho); ord_b W equals the bound of Step 2 at every point (sums 70, 120, 150, 160 at p = 101, n = 10, rho = 1..4, against degrees 98, 144, 188, 230) |
| wronskian, random | 12 seeded sets at p = 101, 197, 229, 401, n = 6, 9, 12, rho = 0..4 | ord_b W >= bound at every point; the sums are equal in 38 of the 60 rows |
| bipartite | 16 rows, disjoint random X, Y | same |
| general_d | 31 rows with d = (p-1)/3, (p-1)/4 and symmetric or bipartite sets; one point and its neighbourhood | same; the last is the equality case of Hanson-Petridis |
| inequality, all subsets | every subset of F_5, F_13, F_17 and every admissible rho: 41, 39521 and 871013 instances | 0 violations of (W); minimal slack 0; Corollary R checked exactly (squared form) on 20, 5538 and 83572 subsets, 0 violations |
| inequality, greedy | seeded greedy near-cliques at p = 101, 229, 401, 1009, 4001 | 0 violations |
| table_m1, table_bounds | Corollary M against M(p), p <= 241, and at larger primes | section 4.6 |
| square | section 5 | f_s = 0 |

Test case at primes p <= 10^4 where the theorem could have been refuted: any set with ord_b W below the bound, or any subset of F_17 violating (W). None occurred.

## 7. Cited inputs, status and gaps

- **Used in proofs: none.** Theorem W and Corollaries M, R, RNC and S are proved here from the definitions; the only tools are Lagrange interpolation, Taylor expansion, binomial coefficients modulo p, the Wronskian determinant, and Jensen's inequality.
- **Used for comparison only:** the second-moment bound (R326 section 0); Hanson-Petridis as recorded there [C, not re-read]; Yip's Theorem 1.6 [C, as read in the R327 audit]; the exhaustive maxima M(p) of R327 section 6 [C, audited there, finite]; the annealing data of the R326 audit [C, heuristic].
- **Used for the payment chain only:** R324 Proposition D and route (b) step 3; the route table row C24 of R332. I did not re-derive how RNC enters the structured half of C24 and I make no claim beyond what those files state.
- **Gaps and limits.**
  1. Unaudited. Because RNC and M1 were recorded as open through R340, and R324 stated that no robust bound below sqrt(p) was known, an independent line-by-line audit of sections 4.1 to 4.7 is needed before anything rests on this.
  2. Novelty is "not found in a web search", with several 2026 papers read only as abstracts or fetched summaries.
  3. Remark 4.9 (restricted sumsets, bipartite form) is a by-product; its proof is indicated, not written out, and it is not needed for RNC or M1.
  4. Nothing is proved about weighted or signed test functions, about U(c), about the diffuse half of C24, or about (G).

## 8. The open lemma for the next round

Theorem W settles the indicator case. The record's remaining distance to U(c) and to the structured half is the passage from sets to functions. The smallest instance that Theorem W does not reach:

**Lemma 2L (two-level test functions; open).** For every K >= 1 there are c_K > 0 and p_K such that for all primes p = 1 mod 4 with p >= p_K, all disjoint A, B in F_p with |A| + |B| <= K sqrt(p), and all theta in [0,1],

S(A) + 2 theta S(A,B) + theta^2 S(B) <= (1 - c_K) sqrt(p) (|A| + theta^2 |B|),

where S(A) = sum_{a != a' in A} chi(a - a') and S(A,B) = sum_{a in A, b in B} chi(a-b).

- **Known.** c_K = 0 is the spectral bound (the normalized Paley matrix has norm 1). theta = 0 and theta = 1 hold with c_K = 1 - sqrt(1 - 1/(4K^2)) - o(1) by Corollary S applied to A and to A union B [P].
- **Why it is not a corollary [N].** Write a = S(A)/(sqrt(p)|A|), b = S(B)/(sqrt(p)|B|), c = S(A,B)/sqrt(p|A||B|). The constraints available are a, b, c below their Wronskian bounds, the bound for the union, and c^2 <= (1-a)(1-b) from the spectral bound. Take |A| = |B| and let phi < 1 be the bound of Corollary S for a set of that size (phi^2 >= 1/2). The values a = phi, b = -phi, c = sqrt(1 - phi^2) satisfy all of these constraints, and then the form has top eigenvalue sqrt(phi^2 + 1 - phi^2) = 1, attained at theta = sqrt((1-phi)/(1+phi)). So the separate bounds do not imply the lemma, and a joint inequality for the pair (A, B) is needed: a clique-like A together with an independent-like B that is strongly attached to it. I do not know whether such pairs exist.
- **Square control.** False at q = r^2 (theta = 0, A = F_r). Any proof must again use Lemma 1 or another prime-specific input.
- **A way to attack it in this tool family.** Theorem W with points A union B and shifts chosen separately for the two levels, or a Wronskian of two families of Hanson-Petridis polynomials (shifts in A and shifts in B) whose jets at a point are compared; the obstacle is the one of Remark 4.9: mixed signs destroy the exact degrees.
- **Stop rule for that round.** Stop unless some theta strictly between 0 and 1 and some fixed ratio |B|/|A| is proved with c_K > 0. Checked against known bounds: the spectral bound gives c_K = 0 and Corollary S gives only the endpoints, so the rule cannot be met by tools on record.
- **Why it pays.** It is the first non-flat case of U(c) for nonnegative test functions of effective support K sqrt(p) (R324 section 2: S1(K) and U). It is not a restatement of U(c): it has two levels only.

Before that, the coordinator should (1) have Theorem W and its corollaries audited, and (2) reassess row C24 and R324 Proposition D with RNC available: Proposition D is no longer a barrier for route (a), and step 3 of route (b) is available for arbitrary near-cliques of density of bad pairs below 0.0669.

## 9. Replay

~~~sh
.venv/bin/python -B research/paley-341-stepanov-wronskian-check.py
~~~

About ten seconds; 149 lines of JSON on stdout (148 rows and a summary line that must read "all_ok": true). Two runs gave byte-identical output (SHA-256 of the output fde90e933d5d077d240a14248e78d4c4fcd1dd79c7f55fb419cfe57ae391bff2). No output file is saved in the repository, because this round's file rules allow only the report and scripts.

Sources consulted on the web, 2026-12-10 (public pages only; no repository content was sent): arXiv abstract pages for 1905.09134, 2607.24270, 2607.25711, 2608.02568, 2602.20919; the HTML of arXiv:2608.02568v3 through a fetch tool (summary only); five web searches described in section 3.

## Verdict

**Outcome (A): proof.** Target: Theorem W, a Wronskian form of the Hanson-Petridis Stepanov argument, outside the class of R327 Proposition R.

- **Proved here [P]:** Theorem W; Corollary M (M1: bad degree at most 1 implies n <= sqrt(d) + d^{1/4} + 2, d = (p-1)/2); Corollary R (n^2 (1 - 2 sqrt(eps(1-eps))) <= d + 2n for every set with eps n^2 bad ordered pairs and n <= d + 1); Corollary RNC (RNC for every eps_0 < 0.0669, with n <= sqrt(p/(2 theta_0)) + 4); Corollary S (a constant-factor improvement of the second-moment bound for indicators of sets of size at least sqrt(p/2)).
- **Prime-specific input:** exact degrees of the polynomials f_s (Lemma 1), false at squares.
- **Evidence beyond the proof [N]:** exact checks of degrees and orders on genuine and random sets; no violation among all subsets of F_5, F_13, F_17; equality with the exhaustive M(p) at p = 5, 17, 37, 101.
- **Open:** Lemma 2L (two-level test functions), U(c), the diffuse half of C24, (G). RNC is a barrier input, not (G).
- **Status:** unaudited worker result. It needs an independent audit and a repeat of the literature search before the record treats RNC or M1 as proved.
