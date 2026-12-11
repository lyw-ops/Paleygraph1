# R342 line A2: a switched Wronskian inequality, and a barrier for weighted extensions by degree profiles

Worker: Claude Opus subagent, round 342, line A2 (Wronskian, Stepanov and Hanson-Petridis methods). This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. Date: 2026-12-11.

Labels: [P] proved here in full; [C] cited, with the place; [N] numerical, finite or heuristic. Brief: coordination/missions/round-342/opus-weighted-wronskian-342.brief.md; mission export: coordination/missions/round-342/opus-weighted-wronskian-342.md (coordinator record coordination/round-341.json, SHA-256 9f9ebbb7fe4b...). Scripts (section 7): research/paley-342-wronskian-switched-check.py (exact), research/paley-342-wronskian-barrier-certificate.py (exact rational branch and bound), research/paley-342-wronskian-relaxation.py (an exact part and a binary64 part), research/paley-342-wronskian-paley-search.py (binary64 heuristic).

Notation. p = 1 mod 4 prime, d = (p-1)/2, s_p = sqrt(p), chi the quadratic character, T = [chi(x-y)/sqrt p] on F_p (so ||T|| <= 1, R325 (0.1)), RQ(f) = <f, T f>/||f||^2 for real f != 0. D = D_+ and M = T_D as in R325 Section 0. A *sign function* is s : F_p -> {+1, -1}; for nu in {+1, -1} the pair (x, y), x != y, is *(s, nu)-bad* if chi(x - y) != nu s_x s_y. The case s = 1, nu = 1 is the bad relation of R326 and R341; nu = -1 is the image under multiplication by a nonresidue.

## 1. Verdict

- **Target.** U for the class F_2(K): real f on F_p (in particular on D) whose absolute value takes at most two nonzero values on a support of at most K sqrt(p) points, any signs, uniformly in the ratio of the two values: RQ(f) <= 1 - c_K. Its nonnegative part is Lemma 2L of R341; its one-level part is the flat class F_1(K) of functions with values in {-1, 0, 1}.
- **First step.** Decide whether F_2(2) (|A| = |B| = sqrt p, the size of Lemma 2L, uniformly in theta) follows from the full family of Wronskian degree-profile inequalities (R341 Theorem W for all point sets X, shift sets Y, rho; the switched form W^s below for all sign functions; both orientations) together with ||T|| <= 1. The separate bounds recorded in R341 already fail there (R341 section 8, audit section 6.2).
- **Outcome (B): refuted for that method class, by a proved barrier (Theorem B).** At |A| = |B| = sqrt p there are symmetric sign patterns on A union B that satisfy every inequality of the class and have ||.|| <= sqrt p, with a nonnegative two-level vector 1_A + theta 1_B (theta about 0.46) of Rayleigh quotient at least 0.999 - O(p^{-1/4}). The proof uses an exact rational branch-and-bound certificate. [N] The class gives a constant below 1 at ratio 1 only for |A| = |B| <= about 0.78 sqrt p, against 0.707 sqrt p for the separate bounds.
- **Also proved [P].** Theorem W^s: Theorem W holds for every Seidel switching of the pattern; non-vanishing comes from linear independence alone (Lemma E). Corollary F: every f with values in {-1, 0, 1} and support n <= K sqrt p has RQ(f) <= (1 - 1/(4K^2) + 7K/sqrt p)^{1/2}. So signs cost nothing at the flat level. Proposition J: the closed-form two-level inequalities that W and W^s give.
- **Not claimed:** U(c); F_2(K) at any size where the separate bounds fail; the existence of the barrier configurations at primes; (G). The barrier patterns are abstract sign patterns, not Paley patterns.

## 2. Line plan

1. **Target lemma.** F_2(K) as in section 1: for every K there are c_K > 0 and p_K with RQ(f) <= 1 - c_K for every p >= p_K and every f = sigma (1_A + theta 1_B), A, B disjoint, |A| + |B| <= K sqrt p, sigma a sign function, theta in [0, 1]. Class strictly larger than indicators (it contains signed and two-level vectors). The R341 Lemma 2L is the case sigma = 1.
2. **Chain to U(c).** Three reductions separate indicators from U(c).
   - (R0) signs. Every inequality of the Wronskian family holds for every switching (Theorem W^s), so in this method sign changes cost nothing; at the flat level this is Corollary F. Done here.
   - (R1) levels, on supports of size K sqrt p: from F_1 to F_2, then to boundedly many levels, then to all f supported on K sqrt p points (the small-support statement U_K: lambda_max(T_S) <= 1 - c_K for all |S| <= K sqrt p). Not a restatement of U(c): U_K is about all small sets, U(c) about one set of size p/4. Theorem B blocks the first step of R1 for the degree-profile class.
   - (R2) support size, from K sqrt p to |D| = (p-5)/4. Even U_K for every K would not give U(c): its constant must tend to 0 as K grows (already sqrt(1 - 1/(4K^2)) for flat vectors), and at primes the top eigenvectors of M are delocalized (R325 section 7). A reduction would need a localization statement (a vector on D with RQ >= 1 - c has a piece on K(c) sqrt p points with RQ >= 1 - c'), which is an inverse-theorem form of U(c), recorded as a restatement by filter 13. So this line can supply at most the small-support (structured) input; R2 is not addressed and I do not claim it is reachable.
3. **Input that fails at squares.** Exact degrees below the characteristic: Lemma E needs every polynomial of the family to have degree at most d + kappa <= p - 1. At q = r^2 the target is false already for F_1: f = 1_{F_r} has RQ(f) = (r - 1)/r (R325 (1.1)); there d + kappa >= r = characteristic and the polynomials of the subfield vanish identically (section 5).
4. **Filters.** Filter 13: F_2(K) is not U(c), not one of the recorded restatements (quantitative Chebotarev, approximate inverse, inverse theorem), and not RNC. Filter 1: section 5. Filter 2: rho grows like sqrt p. Filter 3 (row A4: no gap for all sets of size eps n): F_2 and U_K concern supports of size K sqrt p; the A4 construction concerns the multiplicative matrix K on frequency sets of size eps n. Its additive analogue for T needs the first L integers to be squares, so L < n_2(p) (least nonresidue), and gives supports of size about p/L, far above K sqrt p [heuristic]. Filter 4: no trace or moment argument. Filter 5: Theorem W^s is of degree rho + 1 in the shift polynomials, outside the class of R327 Proposition R (as R341 line A, audit section 4). Filters 6 to 12 concern other objects.
5. **First step:** section 1. It is decidable in one round: a proof from the listed inequalities, or a sign pattern satisfying all of them with a two-level Rayleigh quotient near 1.
6. **Next two steps (had the first step succeeded):** F_2(K) for all K; then boundedly many levels. After the barrier the next step is instead the open lemma of section 6.
7. **Stop rule, fixed before the attack.** Stop the black-box weighted extension (Wronskian inequalities applied to level sets) if the degree-profile class does not give a constant below 1 for F_2 at ratio 1, |A| = |B| = sqrt p, uniformly in theta. **Check against known bounds:** at |A| = |B| = alpha sqrt p with alpha >= 1/sqrt 2, the indicator bounds (Corollary S for A, for B, for A union B), the bipartite bound sqrt(p|A||B|), ||T|| <= 1, and R325 Theorems A to D allow the value 1: the R341 example a = phi, b = -phi, c = sqrt(1 - phi^2), phi = sqrt(1 - 1/(4 alpha^2)), satisfies all of them (R341 section 8; audit section 6.2; re-checked here, including the switched union, whose Rayleigh quotient is -c). Theorem A gives at most 1 - (3/2)(sum f)^2/q, and (sum f)^2/q <= |supp f| ||f||^2/q = O(p^{-1/2}) ||f||^2 here; Theorem B concerns the all-ones direction; Theorem C is conditional; Theorem D has no rate. Perturbation from theta = 0 gives c > 0 only for theta <= c/(4 sqrt(lambda)) (audit correction C3), not uniformly in theta. So a positive answer could not come from those tools, and the rule is informative. **The rule is met** (Theorem B): the line in its black-box form stops.

## 3. Literature

- Searches on 2026-12-11 (public pages only, no repository content sent): weighted or exception-tolerant Hanson-Petridis bounds; spectral gaps of induced subgraphs of Paley graphs on small sets; Kunisky's localization conjectures and their status. Found again: Kunisky, arXiv:2303.16475 (Conjecture 1.9 still a conjecture as far as the search shows); Hanson and Petridis, arXiv:1905.09134; Yip, arXiv:2004.01175; Magsino, Mixon and Parshall, LP bounds, arXiv:1907.05971; Randomstrasse101 open problems, arXiv:2603.29571 (lists a theta bound for the 2-localization as a conjecture); arXiv:2512.19312 (exact subgraph hierarchy for Paley stable sets, search summary only); arXiv:2412.12958 (summary only). None states a weighted Stepanov inequality, a small-support spectral gap for T, or F_2(K). "Not found", not "does not exist".
- The switching invariance used in section 4.2 is elementary. The Paley two-graph and its 2-transitive automorphism group PSL(2, p) acting on F_p union {infinity} are classical [C, from memory, e.g. Seidel's work on two-graphs; not re-read]; Remark 4.4 uses only the identity chi(1/u - 1/v) = chi(u) chi(v) chi(u - v), checked in one line.
- Random symmetric sign matrices have norm O(sqrt m) (e.g. Vershynin, High-Dimensional Probability, 2018, section 4.4 [C, from memory]); Lemma N below proves the bound needed, so nothing rests on the citation.

## 4. Statements and proofs

### 4.1 Lemma E: non-vanishing of a Wronskian from linear independence [P]

**Lemma E.** Let g_0, ..., g_rho in F_p[t] be linearly independent over F_p, each of degree at most N <= p - 1. Then their Wronskian W = det(g_i^{(j)})_{0 <= i, j <= rho} is nonzero and deg W <= (rho + 1)(N - rho).

*Proof.* Gaussian elimination on leading coefficients gives an invertible matrix C with h = C g having distinct degrees e_0 < ... < e_rho <= N; W(g) = det(C)^{-1} W(h). The coefficient of t^{sum e_s - rho(rho+1)/2} in W(h) is prod_s lc(h_s) det((e_s)_j)_{s,j} with (e)_j the falling factorial, and det((e_s)_j) = prod_{s < s'} (e_{s'} - e_s) over Z (R341 section 4.5 Step 1; its audit, section 1.5, checked this Vandermonde identity and the top-coefficient computation). Each factor lies in [1, N] subset [1, p - 1], so it is a unit mod p and W(h) != 0. Since the e_s are distinct integers at most N, e_s <= N - rho + s, so deg W = sum e_s - rho(rho+1)/2 <= (rho+1)(N - rho). QED

In R341 the degrees were prescribed (Lemma 1 there) and gave deg W exactly. Here only independence and the bound N <= p - 1 are used; this is what allows signs.

### 4.2 Theorem W^s: the switched Wronskian inequality [P]

**Theorem W^s.** Let p be an odd prime, d >= 1, Y in F_p with |Y| = n >= 2, X in F_p, s a sign function on X union Y, and rho, kappa >= 0 integers with

rho + kappa = n - 2,  rho <= d - 1,  d + kappa <= p - 1.

For x in X let N_s(x) = {y in Y : y != x, (x - y)^d != s_x s_y}, delta_x = |N_s(x)|, tau_x = 1 if x is not in Y and 0 otherwise, r_x = max(0, rho + 1 - delta_x). Then

(W^s)  sum_{x in X} r_x max(0, kappa + tau_x - rho - 1 + r_x) <= (rho + 1)(d + kappa - rho).

In the Paley case d = (p-1)/2 and (x - y)^d = chi(x - y), so N_s(x) is the set of (s, +1)-bad shifts of x. Applying the theorem to gX, gY with chi(g) = -1 gives the same inequality for the (s, -1)-bad relation.

*Polynomials.* N = d + kappa, omega(t) = prod_{y in Y}(t - y), b^{(j)}_y = s_y y^j / omega'(y), and f_j(t) = sum_{y in Y} b^{(j)}_y (t - y)^N for 0 <= j <= rho. Let U = span(f_0, ..., f_rho).

*Lemma 1^s (independence).* The map b -> sum_y b_y (t - y)^N from F_p^Y to F_p[t] is injective, and f_0, ..., f_rho are linearly independent of degree at most N. *Proof.* The coefficient of t^{N-i} is (-1)^i binom(N, i) sum_y b_y y^i. For 0 <= i <= n - 1 <= N (n - 1 <= N because rho <= d - 1) the binomial coefficient is a unit since N <= p - 1, and the n x n Vandermonde matrix (y^i) is invertible; so the image determines b. The vectors b^{(j)} are an invertible diagonal matrix (s_y / omega'(y)) times the rows (y^j)_y, j <= rho <= n - 2, which are independent. QED

*Lemma 2^s (jets).* For x in X, m_x = kappa + tau_x and 0 <= k < m_x,

f_j^{(k)}(x) = (N)_k sum_{y in N_s(x)} b^{(j)}_y ((x - y)^d - s_x s_y)(x - y)^{kappa - k}.

Hence the image of U in F_p[t]/(t - x)^{m_x} lies in the span of the classes of (t - y)^N, y in N_s(x), and has dimension at most delta_x.

*Proof.* k < m_x gives k <= kappa, and k <= kappa - 1 when x is in Y. Now f_j^{(k)}(x) = (N)_k sum_y b_y (x - y)^{N - k}; the term y = x vanishes since N - k >= d >= 1. For y != x, (x - y)^{N-k} = (x - y)^d (x - y)^{kappa - k} = s_x s_y (x - y)^{kappa - k} + ((x - y)^d - s_x s_y)(x - y)^{kappa - k}, and the second term vanishes unless y is in N_s(x). Since s_y^2 = 1, the first terms sum to s_x sum_{y != x} y^j (x - y)^{kappa - k}/omega'(y). If x is in Y the missing term y = x is 0^{kappa - k} = 0 (kappa - k >= 1), so this is s_x times sum over all y of a polynomial in y of degree j + kappa - k <= rho + kappa = n - 2, which is 0 by the Lagrange moments (L) of R341 section 4.1 (sum_y y^i/omega'(y) = 0 for i <= n - 2). This proves the formula. The k-th derivative at x of b_y (1 - s_x s_y (x - y)^{-d})(t - y)^N is (N)_k b_y ((x - y)^d - s_x s_y)(x - y)^{kappa - k}, so f_j and sum_{y in N_s(x)} b_y (1 - s_x s_y (x - y)^{-d})(t - y)^N have the same derivatives of order < m_x at x; as k! is a unit (k < p), they are congruent mod (t - x)^{m_x}. QED

*Proof of Theorem W^s.* By Lemma 1^s and Lemma E, W = det(f_i^{(j)}) is nonzero of degree at most (rho + 1)(N - rho) = (rho + 1)(d + kappa - rho). By Lemma 2^s the kernel of U -> F_p[t]/(t - x)^{m_x} has dimension at least r_x and its nonzero elements vanish to order at least m_x at x. R341 Lemmas 3 and 4 (field-general; audit sections 1.4 and 1.6) then give, exactly as in R341 section 4.5 Step 2, ord_x W >= r_x (m_x - rho - 1 + r_x), and ord_x W >= 0. Sum over the distinct points of X. QED

*What changes against R341 Theorem W.* With s = 1, W^s has rho + kappa = n - 2 instead of n - 1 and the right side (rho+1)(d + kappa - rho) instead of (rho+1)(d - rho): the constant subtracted from f_rho in R341 cannot be used when s is not constant, because the leftover term s_x (-1)^kappa depends on x. The loss is one point's worth of zeros and is invisible asymptotically.

[N, exact] research/paley-342-wronskian-switched-check.py: polynomial-level checks (independence, W != 0, deg W <= bound, ord_x W >= the bound at every point, jet rank <= delta_x) on Moebius images of cliques (exact signed cliques), random signed sets with outside points and greedy switched near-cliques at p = 61 to 229, rho <= 4: all pass. The inequality (W^s) on every subset of F_5 and F_13 containing 0 with every sign vector (s_0 = 1), all admissible rho: 0 violations; on seeded random signed sets at p = 17, 29, 101: 0 violations (section 7).

### 4.3 Corollaries R^s and F: flat signed vectors [P]

For A in F_p, |A| = n, and a sign function s let E_s = #{(a, b) in A^2 : a != b, chi(a - b) != s_a s_b} and S_s(A) = sum_{a != b in A} s_a s_b chi(a - b) = n(n - 1) - 2E_s.

**Corollary R^s.** If 2 <= n <= d + 1, eps = E_s/n^2 <= 1/2 and gamma = sqrt(eps(1 - eps)), then n^2 (1 - 2 gamma) <= d + 3n.

*Proof.* As R341 Corollary R, with W^s in place of W. Let R = max(1, ceil(gamma n)), rho = R - 1, kappa = n - 1 - R; then kappa >= 0 (gamma <= 1/2), kappa <= d and rho <= d - 1. If n - 1 < 2R then n - 1 < 2 gamma n + 2 and n^2(1 - 2 gamma) < 3n. Otherwise c := kappa - rho - 1 = n - 1 - 2R >= 0; with X = Y = A, tau = 0, the function g(r) = r(c + r) is convex and increasing on r >= 0, r_b >= R - delta_b, and Jensen gives n (R - eps n)(n - 1 - R - eps n) <= R (d + n - 2R) <= R (d + n), with R - eps n >= 0 because R >= gamma n >= eps n. Dividing by R, n a b <= d + n with a = 1 - eps n/R >= 1 - eps/gamma >= 0 and b >= n(1 - gamma - eps) - 2 (R <= gamma n + 1). As in R341, (1 - eps/gamma)(1 - gamma - eps) = 1 - 2 gamma (read eps/gamma = 0 at eps = 0), so n^2 (1 - 2 gamma) <= d + n + 2n. QED

**Corollary F (flat signed vectors).** Let K >= 1/sqrt 2, p >= 17, and f : F_p -> {-1, 0, 1} with n = |supp f| <= min(K sqrt p, d + 1). Then

RQ(f) <= (1 - 1/(4K^2) + 7K/sqrt p)^{1/2}.

*Proof.* With s = f on A = supp f, sqrt(p) <f, T f> = S_s(A) and ||f||^2 = n. If S_s <= 0 there is nothing to prove; otherwise eps < 1/2. Put D_n = d + 3n. If D_n > n^2 then RQ(f) <= (n - 1)/sqrt p < (D_n/p)^{1/2} <= (1/2 + 3K/sqrt p)^{1/2}, which is at most the claim because 1/2 <= 1 - 1/(4K^2). If D_n <= n^2, the computation of R341 Corollary S with D_n in place of d + 2n gives (S_s + n)^2 = n^4 u(2 - u) with u = 1 - 2 gamma <= D_n/n^2 <= 1, hence S_s <= (D_n (2n^2 - D_n))^{1/2} and RQ(f)^2 <= 2D_n/p - D_n^2/(n^2 p). Here 2D_n/p <= 1 + 6K/sqrt p and D_n^2/(n^2 p) >= d^2/(K^2 p^2) >= (1 - 2/p)/(4K^2), so RQ(f)^2 <= 1 - 1/(4K^2) + 6K/sqrt p + 1/(2K^2 p), and 1/(2K^2 p) <= K/sqrt p for K >= 1/sqrt 2. QED

So the indicator case of R341 extends to all flat signed vectors with the same constant. Every subset of D is a subset of F_p, so this holds for f on D.

**Remark 4.4 (what known tools give for F_1).** For u, v != 0, chi(1/u - 1/v) = chi(u) chi(v) chi(u - v). Hence for a0 in A, the map x -> 1/(x - a0) sends G = {x in A \ {a0} : chi(x - a0) = s_x s_{a0}} to a set whose ordinary bad pairs are exactly the (s, +1)-bad pairs of G. Exact signed cliques of size n therefore correspond to cliques of size n - 1, and the signed case of RNC follows from RNC after discarding the at most E_s/n bad neighbours of the best a0. This gives part of Corollary F from R341 alone, with a loss growing in eps (eps becomes about eps/(1 - eps)^2 and n becomes n(1 - eps)), and nothing once that exceeds 1/2. Corollary F gives the full range with the sharp constant. I count Corollary F as a modest extension, not as the payment of the round.

### 4.4 Proposition J: what W and W^s say about two levels [P]

**Proposition J.** Let A, B in F_p be disjoint and nonempty, s a sign function constant on A and on B, nu in {+1, -1}, and call a pair bad if it is (s, nu)-bad. Let E_AA (ordered bad pairs in A), E_BB, and E_AB (bad pairs (a, b) in A x B) be the counts. For integers 0 <= n_A <= |A|, 0 <= n_B <= |B|, n = n_A + n_B with 3 <= n <= d + 1, and 1 <= R <= (n - 1)/2, put

D_A = (n_A/|A|)(E_AA/|A|) + (n_B/|B|)(E_AB/|A|),  D_B = (n_A/|A|)(E_AB/|B|) + (n_B/|B|)(E_BB/|B|),

G(r) = r_+ (n - 1 - 2R + r_+). Then |A| G(R - D_A) + |B| G(R - D_B) <= R (d + n - 2R).

*Proof.* For subsets Y_A in A, Y_B in B of sizes n_A, n_B apply W^s (orientation nu as in 4.2) with X = A union B, Y = Y_A union Y_B, rho = R - 1, kappa = n - 1 - R (hypotheses: kappa >= R >= 1, kappa <= d - 1, rho <= d - 1). Drop tau_x >= 0: since kappa - rho - 1 = n - 1 - 2R >= 0, the left side is at least sum_x G(R - delta_x(Y)). The function delta -> G(R - delta) is convex (G is convex and nondecreasing, r -> (R - delta)_+ convex). Average over uniformly random (Y_A, Y_B): E delta_x = (n_A/|A|) deg_A(x) + (n_B/|B|) deg_B(x) with deg the bad degree, Jensen in Y, then Jensen over x in A and over x in B. The averages of E delta_x over A and over B are D_A and D_B. QED

The same statement holds with X a subset of A union B and with s nonconstant (Y then splits into four sign classes); section 4.5 uses this general form only through the relaxation below.

**The asymptotic relaxation.** Put |A| = alpha sqrt p, |B| = beta sqrt p, eA = E_AA/|A|^2, eB = E_BB/|B|^2, eAB = E_AB/(|A||B|) for (s, nu) = (1, 1), and mu_XY = 1 - 2e_XY. For f = 1_A + theta 1_B,

RQ(f) <= lambda_max [[a, c], [c, b]] + O(p^{-1/2}),  a = alpha mu_AA, b = beta mu_BB, c = sqrt(alpha beta) mu_AB.

Switching B replaces mu_AB by -mu_AB, and nu = -1 replaces every mu by -mu. Normalizing n = y sqrt p, n_A = y_A sqrt p, R = t n, Proposition J reads, up to O(p^{-1/2}),

Psi := (y/t) sum_k w_k g(zeta_k) - 1/2 <= 0,  g(z) = (t - z)_+ (1 - t - z)_+,

where for a Y with y_A lambda_A, y_A (1 - lambda_A) points of A of sign +, - (and the same for B), M_A/y = nu(mu_AA y_A (2 lambda_A - 1) + mu_AB y_B (2 lambda_B - 1))/y, M_B similarly, the groups of A are: weight y_A lambda_A at zeta = (1 - M_A/y)/2, weight y_A (1 - lambda_A) at zeta = (1 + M_A/y)/2, and weight alpha - y_A (points outside Y, with their better sign) at zeta = (1 - |M_A/y|)/2; the same for B. Here zeta is the bad degree of a point divided by n. For t > 1/2 the term g is the same as at 1 - t and the factor y/t is smaller, so t <= 1/2 suffices. Every degree-profile inequality on X, Y in A union B reduces to one of these in the limit (section 4.5, step (b)).

Define Lambda(alpha, beta) as the supremum of lambda_max [[a, c], [c, b]] over (eA, eB, eAB) in [0,1]^3 satisfying all these constraints and with both eigenvalues in [-1, 1].

[N, binary64, research/paley-342-wronskian-relaxation.py] Lambda(alpha, alpha) is found as 0.932, 0.954, 0.972, 0.979, 0.989, 0.996 at alpha = 0.6, 0.65, 0.7, 0.72, 0.75, 0.78, and 1 at alpha = 0.8, 0.9, 1.0, 1.2 (feasible with slack on a fine grid); also 0.975 at (1, 0.5) and 1 at (1, 0.7), (2, 0.3). The separate bounds give 1 from alpha = 1/sqrt 2 = 0.707 on. So the joint information of Proposition J moves the threshold at ratio 1 only from 0.707 to about 0.79. Proposition J itself is checked exactly on Paley data at p = 1009, 2017 (0 violations, section 7).

### 4.5 Theorem B: the barrier [P, with an exact certificate]

**The method class.** Arguments that bound RQ(f) for f supported on S = A union B using only (i) the inequalities of R341 Theorem W (all X, Y in S, all rho, Paley form) and of Theorem W^s (all X, Y in S, all sign functions on S, both orientations), and anything derived from them by averaging, Jensen or linear combination (this contains R341 Corollaries M, R, RNC, S, Lemma A, the bipartite forms, Corollary F and Proposition J); and (ii) the compression bound ||T_S|| <= 1. Not in the class: Wronskian inequalities with points X outside S, the global identity T^2 = I - J/p beyond (ii), and polynomial information that is not a function of the bad-degree profile.

**Theorem B.** Let (alpha, beta, eA, eB, eAB) = (1, 1, 877/10000, 2063/5000, 3101/10000) and mu_XY = 1 - 2e_XY. For every sufficiently large integer p = 1 mod 4 (only d = (p-1)/2 and sqrt p enter) there is a symmetric matrix Sigma with zero diagonal and entries +-1 off the diagonal, indexed by A union B with |A| = |B| = floor(sqrt p), such that

(a) ||Sigma|| <= sqrt p;
(b) every inequality of Theorem W (Paley form, any X, Y in A union B, any rho) and of Theorem W^s (any X, Y, any sign function, both orientations) holds with Sigma_{xy} in place of chi(x - y);
(c) f = 1_A + theta 1_B with theta = v/u for the top eigenvector (u, v) of [[mu_AA, mu_AB], [mu_AB, mu_BB]] (theta = 0.46...) satisfies <f, Sigma f> >= (0.999 - C p^{-1/4}) sqrt p ||f||^2.

Consequently no argument of the class proves F_2(2), nor Lemma 2L of R341 at |A| = |B| = sqrt p, with any constant c > 0.001 at theta near 0.46. The same holds with 0.998 at |A| = |B| = 1.2 sqrt p and 0.99 at |A| = |B| = sqrt p for the other certified points of section 7.

The certificate (research/paley-342-wronskian-barrier-certificate.py, exact rational arithmetic) proves:
- (E) both eigenvalues of the 2 x 2 matrix [[mu_AA, mu_AB], [mu_AB, mu_BB]] lie in (-1, 1) and the top one is at least 999/1000 (lambda_max is about 0.9995, lambda_min about -0.0001);
- (S) Psi <= -1/50 on the whole domain (y_A, y_B, lambda_A, lambda_B, t, nu) in [0,1]^2 x [0,1]^2 x (0, 1/2] x {+1, -1}.

In the configuration, A is a near-clique of size sqrt p with 8.8 percent bad ordered pairs (allowed by Corollary R: 1 - 2 sqrt(eA(1 - eA)) = 0.434 <= 1/2), B is a set of the same size with 41 percent bad pairs, and the cross pairs are 31 percent bad. The constraints closest to binding (binary64 grid, slack about 0.033) are X = Y = A union B with all signs equal at t about 0.44 (nu = +1), and the same with B or A switched at t about 0.38 (nu = -1): the whole two-level support used as its own shift set.

**Lemma N [P].** Let m >= 1 and let R be a random symmetric m x m matrix with zero diagonal whose entries R_xy, x < y, are independent, of mean zero and |R_xy| <= 2. Then P(||R|| > 32 sqrt m) <= 2 e^{-13 m}.

*Proof.* For a unit vector u, <u, R u> = sum_{x<y} 2 R_xy u_x u_y is a sum of independent mean-zero terms with ranges of width 8|u_x u_y|, and sum_{x<y} 64 u_x^2 u_y^2 <= 32; Hoeffding gives P(|<u, R u>| > t) <= 2 exp(-t^2/16). Let N be a 1/4-net of the unit sphere with |N| <= 9^m. If v is a top unit eigenvector and u in N has ||u - v|| <= 1/4 then ||R|| = |<v, R v>| <= |<u, R u>| + 2 ||R||/4, so ||R|| <= 2 max_N |<u, R u>|. With t = 16 sqrt m, P(||R|| > 32 sqrt m) <= 2 * 9^m e^{-16 m} <= 2 e^{-13 m}. QED

*Proof of Theorem B.* Write s = sqrt p, m = |A| + |B| <= 2s, and let b(x) in {A, B} be the block of x. Choose the entries Sigma_xy, x < y, independently with P(Sigma_xy = 1) = (1 + mu_{b(x)b(y)})/2, symmetric, zero diagonal; put R_xy = Sigma_xy - mu_{b(x)b(y)} (x != y), so R is as in Lemma N. Fix an outcome with ||R|| <= 32 sqrt m.

(a) Sigma = Bk - Dg + R where Bk has constant blocks mu_{XY} and Dg is the diagonal with entries mu_{b(x)b(x)}. The nonzero eigenvalues of Bk are those of [[mu_AA |A|, mu_AB |A|], [mu_AB |B|, mu_BB |B|]], that is |A| times those of the matrix in (E) (|A| = |B|), so ||Bk|| <= (1 - eta) s with eta = 1 - max(|lambda_max|, |lambda_min|) > 0 by (E). Hence ||Sigma|| <= (1 - eta)s + 1 + 32 sqrt(2s) <= s for large s.

(c) <f, Sigma f> >= <f, Bk f> - ||f||^2 - ||R|| ||f||^2, and with (u', v') = (u sqrt|A|, v sqrt|B|) the top eigenvector, <f, Bk f>/||f||^2 = |A| lambda_max >= (s - 1)(999/1000). So <f, Sigma f>/(s ||f||^2) >= 0.999 - O(s^{-1/2}).

(b) Fix X, Y in A union B, n = |Y| >= 1, a sign function s', nu, and R0 = rho + 1 in [1, n]. Let delta_x be the number of y in Y, y != x, with Sigma_xy != nu s'_x s'_y. Every inequality of the class has, for its R0, left side at most sum_{x in X} H(r_x) with r_x = (R0 - delta_x)_+ and H(r) = r (n - 2R0 + 1 + r)_+, and right side at least R0 (d - n): for W (kappa = n - R0) the term is r max(0, n - 2R0 + tau_x + r) and the right side R0(d - R0 + 1); for W^s (kappa = n - 1 - R0) the term is r max(0, n - 1 - 2R0 + tau_x + r) and the right side R0 (d + n - 2R0). So it suffices to show

(*) sum_{x in X} H((R0 - delta_x)_+) <= R0 (d - n).

Write delta_x = delta*_x + eps_x + theta_x with delta*_x = (n - nu s'_x M_{b(x)})/2, M_X = sum_{Z in {A,B}} mu_XZ S_Z, S_Z = sum_{y in Y cap Z} s'_y, eps_x = -(nu s'_x/2) sum_{y in Y, y != x} s'_y R_xy, and |theta_x| <= 1 (the term y = x). By Lemma N and Cauchy-Schwarz, sum_{x in X} |eps_x| <= (1/2) ||R|| |X|^{1/2} n^{1/2} <= 16 m^{3/2}. H is (3n+1)-Lipschitz on [0, R0], and r -> (R0 - delta)_+ is 1-Lipschitz.

Main range, R0 >= R1 := 200 m^{5/2}/(mu0 s^2) with mu0 = 1/50. Then sum_x H((R0 - delta_x)_+) <= sum_x H((R0 - delta*_x)_+) + (3n+1)(16 m^{3/2} + m). In the first sum, a point x of block Z with x in Y has delta*_x = (n -+ nu M_Z)/2 according to its sign, and a point outside Y contributes at most H at (n - |M_Z|)/2. Writing zeta = delta*/n and t = R0/n, H((R0 - n zeta)_+) <= n^2 g(zeta) + R0, so the first sum is at most s n^2 sum_k w_k g(zeta_k) + R0 m with the weights and zetas of section 4.4 for y_Z = |Y cap Z|/s, lambda_Z the fraction of + signs, y_A <= alpha, y_B <= beta. By (S) (for t > 1/2 use the mirror t -> 1 - t of 4.4), s n^2 sum_k w_k g(zeta_k) <= s n^2 (1/2 - mu0) t/y = (1/2 - mu0) R0 s^2. Altogether the left side of (*) is at most (1/2 - mu0) R0 s^2 + R0 m + (3n+1)(16 m^{3/2} + m), and the right side is at least R0 (s^2/2 - 1/2 - m). The difference is at least mu0 R0 s^2 - R0(2m + 1) - 7 m (16 m^{3/2} + m) >= 0 for R0 >= R1 and s large (m <= 2s).

Small range, R0 < R1 = O(s^{1/2}). Let e_min = min over XY of min(e_XY, 1 - e_XY) = 877/10000. Since |M_Z| <= (1 - 2 e_min) n, every delta*_x >= e_min n. A point contributes to (*) only if delta_x < R0. If n >= 4 R1/e_min, this forces |eps_x| >= e_min n - R0 - 1 >= e_min n/2 (s large), so at most 32 m^{3/2}/(e_min n) points contribute, each at most H(R0) <= 3 R0 (n + 1); the total is O(R0 m^{3/2}/e_min) = O(R0 s^{3/2}), below R0 (s^2/2 - 1/2 - m) for s large. If n < 4 R1/e_min = O(s^{1/2}), the left side is at most m * 3 R0 (n+1) = O(R0 s^{3/2}), again below the right side.

So for all large p every inequality of the class holds for Sigma. Since (S) is uniform, the thresholds in "large p" are explicit (polynomial in 1/mu0 and 1/e_min). QED

**What Theorem B does and does not say.** It says that the information "number of (s, nu)-bad shifts at each point, for subsets of the support" is consistent with a two-level Rayleigh quotient 0.999 at |A| = |B| = sqrt p, whatever polynomial argument produced that information. It says nothing about primes: Sigma is random-like inside blocks, and I do not know whether F_p contains such a configuration (section 6). The barrier is local: Wronskian inequalities with points outside S, which W allows (X is arbitrary in F_p), are not in the class, and Sigma does not come with an extension to F_p.

### 4.6 What is left of the positive direction [N]

By Proposition J and Corollary F, for every two-level f with |A| = |B| = alpha sqrt p one has RQ(f) <= Lambda(alpha, alpha) + o(1) once Lambda is computed rigorously; Lambda was only computed in binary64 (section 4.4), and the window where it improves on the separate bounds is alpha in (0.707, about 0.79), i.e. total support between 1.41 sqrt p and about 1.58 sqrt p, with constants at most a few hundredths. I do not claim this as a theorem; it is the full reach of the class, and Theorem B shows that it is essentially sharp.

## 5. Square control, and where each step fails

| Statement | Prime | Ordinary square q = r^2 |
|---|---|---|
| Lemma E | needs degrees <= p - 1: holds for N = d + kappa <= p - 1 | the polynomials have degree d + kappa >= r = characteristic in every case; for Y = F_r and s = 1 all f_j vanish identically at r = 7 (rho = 0, 1) and r = 5, rho = 0, while at r = 5, rho = 1 some f_j survive but Lemma 1^s no longer applies ([N, exact], script rows `square`) |
| Lemma 1^s | injectivity needs binom(N, i) units, N <= p - 1 | fails as above |
| Lemma 2^s, Lemmas 3 and 4, Proposition J's averaging, Lemma N | field-general | hold |
| Corollary F | proved | false: f = 1_{F_r} has RQ = (r - 1)/r (R325 (1.1)) |
| F_2(K) | open | false (theta = 0) |
| Theorem B | field-free (abstract patterns) | the subfield pattern violates (b) (Hanson-Petridis fails), so it is not a barrier example there; consistent |

The reversed orientation (nu = -1) is built into every statement. Odd prime powers were not examined.

## 6. The open lemma for the next round

Theorem B says that a proof of F_2 at |A| = |B| = sqrt p must use information that is not a function of the switched bad-degree profiles inside the support. The nearest such information inside this method family is Theorem W itself with points outside the support (X arbitrary in F_p), which Sigma does not see. The configuration of Theorem B needs a near-clique A (|A| = sqrt p, 8.8 percent bad pairs) with a second set B of sqrt p points, internally almost balanced (41 percent bad pairs), each with about 31 percent bad pairs into A.

**Open Lemma H (two-level bound at primes).** There are c > 0 and p_0 such that for every prime p = 1 mod 4, p >= p_0, every A in F_p with |A| = sqrt p and E(A) <= 0.09 |A|^2, every sign function s, and every set B disjoint from A with |B| = sqrt p,

S_s(A) + 2 theta S_s(A, B) + theta^2 S_s(B) <= (1 - c) sqrt p (|A| + theta^2 |B|) for all theta in [0, 1],

where S_s(A, B) = sum_{a in A, b in B} s_a s_b chi(a - b). In particular the configuration (eA, eB, eAB) near (0.088, 0.41, 0.31) of Theorem B does not occur at large primes.

- *Known:* everything in the class of Theorem B gives c = 0 (Theorem B). Corollary F handles theta in {0, 1}; perturbation handles small theta (C3).
- *Exact failing inequality.* The constraint that the configuration comes closest to saturating is Proposition J with X = Y = A union B (n = |A| + |B|, n_A = |A|, n_B = |B|), R about 0.44 n: |A| G(R - eA |A| - eAB |B|) + |B| G(R - eAB |A| - eB |B|) <= R (d + n - 2R); its normalized slack at the certified point is about 0.033, against 0.5. A proof must beat it, for instance by adding the contribution sum_{x outside A union B} G(R - delta_x(A union B)) of all other points of F_p (Theorem W allows X = F_p): at R about |A|/2 this sum is controlled from above and below by the second moment sum_x (sum_{y in A} chi(x - y))^2 = |A| (p - |A|) [heuristic], so the question is whether the halo B uses up so much of that moment that the rest of F_p cannot supply its share.
- *Squares.* False at q = r^2 (theta = 0, A = F_r).
- *Test case at primes p <= 10^4.* Search for pairs (A, B) with two-level Rayleigh quotient above 0.95 at |A| = |B| = sqrt p, or for near-cliques of size sqrt p with E(A) <= 0.09 |A|^2 and many attached points. [N] Heuristic annealing (research/paley-342-wronskian-paley-search.py) found, for |S| = 2 sqrt p (200 s, seed 7), top eigenvalues of T_S of 0.906, 0.823, 0.710 and best two-level Rayleigh quotients 0.864, 0.790, 0.681 at p = 401, 1009, 2017; earlier runs at |S| = 2.4 sqrt p gave 0.931, 0.842, 0.747. Nothing near 0.95 was found; the search is weak at larger p and proves nothing.

## 7. Cited inputs, gaps, numerics and replay

**Cited inputs.** R341 Lemmas 3 and 4 and the Vandermonde step of its section 4.5 (audited, research/claude-independent-audit-weighted-stepanov-341.md sections 1.4 to 1.6); the Lagrange moments (L) of R341 section 4.1; the algebra of R341 Corollaries R and S (audited, section 2.2). Nothing else is used in a proof. The relaxation values Lambda are [N] only.

**Gaps.**
1. Unaudited. Theorem W^s, Corollary F, Proposition J and Theorem B need an independent audit; in Theorem B the reduction of every inequality of the class to the relaxation (step (b), including the in-Y and out-of-Y sign bookkeeping and the mirror t -> 1 - t) is the step to check line by line.
2. The certificate proves (S) for the relaxation as written in section 4.4; that this relaxation upper-bounds the mean part of every inequality is the argument of step (b), not part of the script.
3. Theorem B is a barrier for a stated class only. It does not exclude Wronskian arguments with points outside the support, or non-degree-profile polynomial information.
4. The threshold alpha about 0.79 and the values of Lambda are binary64 optimisation outputs.

**Numerics.**

| Script | What | Result |
|---|---|---|
| paley-342-wronskian-switched-check.py (exact) | Theorem W^s at polynomial level; (W^s) on all signed subsets of F_5, F_13; random signed sets at 17, 29, 101; square rows | all_ok true (section 7 replay) |
| paley-342-wronskian-barrier-certificate.py (exact rationals) | (E) and (S) at (1, 1, 877/10000, 2063/5000, 3101/10000), mu0 = 1/50, lambda >= 999/1000 | certified; 102,918 boxes, largest leaf bound -0.020001; about 20 s |
| same, other points | (1, 1, 207/500, 91/1000, 39/125), mu0 = 1/40, lambda >= 99/100; (6/5, 6/5, 431/1000, 153/1000, 131/200), mu0 = 1/40, lambda >= 499/500 | both certified (86,730 and 52,554 boxes; 17 s and 11 s) |
| paley-342-wronskian-relaxation.py | Proposition J on Paley data (exact; 2852 and 2496 instances at p = 1009, 2017); Lambda (binary64) | 0 violations; Lambda as in section 4.4 (about 3 minutes) |
| paley-342-wronskian-paley-search.py | heuristic search at primes | see section 6 |

Script SHA-256 at the time of writing, and stdout SHA-256 where the output is deterministic:

| File | SHA-256 |
|---|---|
| research/paley-342-wronskian-switched-check.py | 464e2b04673add63be8bb738b24be56bfe5ca584cabcca8579280705f51a843c |
| its stdout (59 lines, all_ok true, about 16 s) | dd46d8ef5f9e7cb0cd81f8cae6ea1cce66beaa09a8de860cd51933be72c239f3 |
| research/paley-342-wronskian-barrier-certificate.py | f157abc0f74125be900c8d01912478a65d475bfc3605e75dfe795af59dd0b6ad |
| its stdout with default arguments | b200c71bb6390d7438b311a45b0fe34c0b33d84b5a232d2c5fdb85517bf3f209 |
| research/paley-342-wronskian-relaxation.py | 495c5a71fcf8c008a8db49ccde2e3f44e686e43fdb6433e85958be56b9ac4961 |
| research/paley-342-wronskian-paley-search.py | 47985af1470f03b22c1f6765c2b43085a1d2ecf4ab6074609383581c35e4009b |

The certificate's float columns (max_leaf_upper_bound) are reporting only; every decision in the script is in exact rationals. An attempted certificate at (4/5, 4/5, 73/5000, 4243/10000, 2309/10000), mu0 = 1/100, certified (S) but failed the eigenvalue target 99/100 (the rational point was rounded below it), so it is not used.

Replay:

~~~sh
.venv/bin/python -B research/paley-342-wronskian-switched-check.py
.venv/bin/python -B research/paley-342-wronskian-barrier-certificate.py
.venv/bin/python -B research/paley-342-wronskian-barrier-certificate.py 1 1 207/500 91/1000 39/125 1/40 99/100
.venv/bin/python -B research/paley-342-wronskian-barrier-certificate.py 6/5 6/5 431/1000 153/1000 131/200 1/40 499/500
.venv/bin/python -B research/paley-342-wronskian-relaxation.py
.venv/bin/python -B research/paley-342-wronskian-paley-search.py 401 2 200 7
~~~

## Verdict

**Outcome (B): a proved barrier for the stated method class, with two proved extensions.**

- **Target:** F_2(K), U for two-level signed test functions on supports of K sqrt p points; first step at K = 2 (Lemma 2L size), uniformly in theta.
- **Proved [P]:** Lemma E (Wronskian non-vanishing from independence and degrees below p); Theorem W^s (Theorem W for every Seidel switching, both orientations); Corollary F (flat signed vectors: RQ <= (1 - 1/(4K^2) + 7K/sqrt p)^{1/2}); Proposition J (two-level degree-profile inequalities); Theorem B (with an exact rational certificate): degree-profile Wronskian inequalities plus ||T_S|| <= 1 cannot prove F_2(2) or Lemma 2L at |A| = |B| = sqrt p with a constant above 0.001.
- **Stop rule:** met. The black-box weighted extension of R341 line A stops here.
- **Open:** Lemma H (section 6), which needs non-local or non-degree-profile input; U(c); the reduction R2 from small supports to D, an inverse-theorem form of U(c).
- **Status:** unaudited worker result.
