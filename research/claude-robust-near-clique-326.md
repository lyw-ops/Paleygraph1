# R326: the robust near-clique bound RNC. Partial results and a located obstruction

Worker: Claude Fable 5.2 subagent, assigned by difficulty in place of the usual GPT worker (the Codex weekly quota is at its gate). This is a worker report, not an acceptance and not an audit. Date: 2026-12-08.

**Verdict: RNC is not proved and not refuted. Outcome: inconclusive.**

- **Not proved:** RNC with constant eps_0; RNC with eps_0 = p^{-delta} for any delta < 1/2; any Stepanov or Hanson-Petridis argument that tolerates more than O(|A|) exceptional pairs.
- **Proved (Theorem 1, uses Hanson-Petridis as a black box):** RNC holds with eps_0 = delta/sqrt(p) for every fixed delta < 2 - sqrt(2). This is the exponent 1/2, the trivial one.
- **Proved (Proposition 2, combinatorial):** the exponent 1/2 is sharp for every black-box use of Hanson-Petridis. A bad graph that is a perfect matching (|A| exceptional ordered pairs) already makes all such inequalities vacuous up to |A| = sqrt(2p).
- **Proved (Lemmas 3, 4, 5):** an exact dimension formula for the Stepanov spaces at primes (false on squares); the Hanson-Petridis ansatz itself tolerates no exception; a "forced vanishing" variant is valid but pays the full multiplicity for each exceptional pair.
- **Count and exact finite computation (not a theorem):** the forced-vanishing variant reaches |A| about sqrt(p) for a perfect matching, the same threshold as the second-moment bound, and not below it.
- **Proved from cited theorems (Theorem S; Chang 2008 and Balog-Szemeredi-Gowers):** a tolerant, prime-specific statement for additively structured sets. A set with additive energy at least |A|^3/K and size at least p^{0.49} has at least eps_K |A|^2 exceptional pairs. Hence RNC is equivalent to RNC for sets of additive energy below |A|^3/K, for any fixed K.
- **Plain answer to the brief's question:** I found no mechanism by which a Stepanov-type or Hanson-Petridis-type polynomial tolerates a positive proportion, or even |A|^{1+gamma}, of exceptional pairs. Theorem 1 is not such a mechanism. Theorem S does tolerate a positive proportion of exceptions and is false on squares, but it is a literature input that acts only on additively structured sets; it does not scale to the unstructured case, where the difficulty at primes lies. Under the R325 audit's stop rule as written, my reading is that the stop condition is met. Section 8 records the one observation that might change that judgment; it is for the coordinator and the user to weigh.

Checker: [script](paley-326-robust-near-clique-check.py), [saved output](paley-326-robust-near-clique-check.jsonl). All arithmetic in the checker is exact (ranks over F_p), plus one seeded greedy search. No binary64 quantity enters any proof.

## 0. Notation and the statement

p is a prime with p = 1 mod 4, d = (p-1)/2, chi the quadratic character, Q the nonzero squares. For A in F_p, n = |A|. A pair (a,b) in A x A with a != b is *bad* if chi(a-b) = -1, *good* if chi(a-b) = +1. Since chi(-1) = 1 this is symmetric. E = E(A) is the number of bad ordered pairs, so the *bad graph* H on A has E/2 edges. nu(H) is its matching number and alpha(H) its independence number, which is the clique number of A in the Paley graph.

**RNC.** There are eps_0, c_0 > 0 such that for all large p, every A with E(A) <= eps_0 n^2 has n <= (1 - c_0) sqrt(p).

**Hanson-Petridis (HP), used as a cited theorem** (arXiv:1905.09134; statement as recorded in research/native-claude-ordinary-gp-sector-constancy-literature-191.md and coordination/drafts/round-309-near-clique-literature.md):

- (HP1) if X - X is contained in Q union {0}, then |X|(|X|-1) <= d, so |X| <= K_p := (1 + sqrt(2p-1))/2;
- (HP2) if X - Y is contained in Q union {0}, then |X||Y| <= d + |X cap Y|.

**Second-moment bound (standard, field-general).** With the Gauss sum sum_x chi(x) e(x xi/p) = chi(xi) sqrt(p) and Parseval,
n(n-1) - 2E = sum_{a != b} chi(a-b) = (sqrt(p)/p) sum_{xi != 0} chi(xi) |hat 1_A(xi)|^2 <= sqrt(p) (n - n^2/p).
So n - 1 - 2E/n <= sqrt(p). With E <= eps n^2 this is n <= (sqrt(p) + 1)/(1 - 2 eps). RNC asks to replace 1 + O(eps) by 1 - c_0.

## 1. Controls

| Control | Prediction for RNC | What is known or measured here |
|---|---|---|
| Ordinary prime | Pass | Not proved. Theorem 1 gives the range E <= 0.58 n. Greedy near-cliques with eps = 0.05 (seeded heuristic, lower bounds only): n = 14, 17, 21, 26 at p = 1009, 4001, 16001, 64013, that is n/sqrt(p) = 0.44, 0.27, 0.17, 0.10. |
| Reversed prime | Pass, and equivalent to the ordinary prime | x -> t x with chi(t) = -1 maps near-cliques to near-independent sets bijectively and preserves sizes. No separate statement exists. |
| Ordinary square q = r^2 | Fail | F_r is an exact clique of size sqrt(q) (checker: 0 bad pairs for r = 31, 59, 103). Greedy with eps = 0.05 reaches n/sqrt(q) = 1.03, 1.05, 1.05 by adding a few points to the subfield. |
| Reversed square | Fail | t F_r with chi(t) = -1 is an exact independent set of size sqrt(q). |
| Odd prime powers q = p^{2s+1} | Pass | Theorem 1 transfers with Yip's bound (arXiv:2004.01175, abstract: omega <= min(p^s ceil(sqrt(p/2)), sqrt(q/2) + (p^s+1)/4 + (sqrt(2p)/32) p^{s-1})), whose ratio to sqrt(q) is at most about 0.83 for p >= 5 and large q. Theorem S does not transfer (Chang's theorem is for prime fields). Greedy, eps = 0.05: n/sqrt(q) = 0.72, 0.34, 0.29 at q = 5^3, 13^3, 17^3. |

**Where a proof must use primality.** Three places were identified, each tested or sourced:

1. In any Stepanov argument: the nonvanishing of the auxiliary polynomial. Lemma 3 below is the exact statement; it needs degree < characteristic. On F_{r^2} with A = F_r the Hanson-Petridis combination sum_a c_a (x-a)^{d+r-1} is itself a polynomial of degree < r, so the auxiliary polynomial is identically zero (checker rows `span_lemma`, `field: square`: rank 2r - 1 instead of 2r for r = 5, 7, 11, 13).
2. In black-box arguments: HP itself.
3. In Theorem S: Chang's character sum bound, a sum-product result in F_p.

## 2. Theorem 1: what cleaning gives

**Theorem 1.** Let p = 1 mod 4 be prime, A in F_p, n = |A|, E the number of bad ordered pairs. Then

(a) n <= K_p + E/2, and (b) n^2/(n + E) <= K_p.

Consequently, if E <= eps n^2 and eps K_p < 1, then n <= K_p/(1 - eps K_p). In particular, for every fixed delta < 2 - sqrt(2) = 0.5857..., the hypothesis E <= (delta/sqrt(p)) n^2 implies n <= (1/(sqrt(2) - delta) + o(1)) sqrt(p), which is (1 - c_0) sqrt(p) with c_0 > 0.

*Proof.* An independent set of the bad graph H is a clique of the Paley graph, so alpha(H) <= K_p by (HP1). (a) Deleting one endpoint of each edge of H leaves an independent set of size at least n - E/2. (b) By the Caro-Wei bound and convexity, alpha(H) >= sum_v 1/(1 + deg v) >= n/(1 + E/n) = n^2/(n+E). With E <= eps n^2, (b) reads n/(1 + eps n) <= K_p, that is n (1 - eps K_p) <= K_p. Finally K_p = sqrt(p/2)(1 + o(1)) and eps K_p -> delta/sqrt(2). QED

This is RNC with eps_0 = delta p^{-1/2}: about 0.58 n exceptional ordered pairs in total. It is not a mechanism that tolerates exceptions; it discards them. It does not scale, by Proposition 2.

## 3. Proposition 2: the black box is exhausted at a perfect matching

**Lemma 2.** Let H be a graph on n vertices with matching number nu. If X, Y are vertex sets with no edge of H joining a vertex of X to a vertex of Y, then |X| + |Y| <= 2n - 2 nu, hence |X||Y| <= (n - nu)^2.

*Proof.* Fix a maximum matching. For a matching edge {u,v}, of the four memberships u in X, v in X, u in Y, v in Y at most two hold, since u in X and v in Y cannot both hold, nor v in X and u in Y. Each of the n - 2 nu unmatched vertices contributes at most 2. Total at most 2 nu + 2(n - 2 nu). QED

**Proposition 2.** Let A have bad graph H. Every inequality obtained by applying (HP1) or (HP2) to subsets X, Y of A all of whose cross pairs are good has left side at most (n - nu(H))^2 and right side at least d. So whenever (n - nu(H))^2 <= d, the whole family of such inequalities holds automatically and gives no information about A. If H contains a perfect matching (which needs only E = n), this is the range n <= sqrt(2p - 2).

*Proof.* (HP1) for X is (HP2) for X = Y up to the diagonal term. For (HP2), X x Y having no bad pair means no edge of H between X and Y, so |X||Y| <= (n - nu)^2 by Lemma 2, while the right side is at least d. QED

The checker confirms Lemma 2 by brute force for perfect matchings on 4, 6, 8, 10 vertices (maximum product exactly n^2/4).

**Consequences.**

- The exponent 1/2 in Theorem 1 is sharp for the black box, and so is the constant up to a factor: E = n already defeats it, E <= 0.58 n is covered.
- For denser bad graphs the situation is worse. If H is random-like of density eps, the largest sets X, Y with all cross pairs good have |X||Y| of order n log n / eps, far below d. This repeats the R325 audit's scope advice; Proposition 2 shows that the failure starts already at one exception per vertex.
- I do not know whether a perfect matching is realizable as the bad graph of a set of size near sqrt(p) at primes. The single-defect subgroup of the R309 note (U a subgroup, the only defect u = -1) is exactly this configuration. The R309 scan found no such subgroup for p > 313.

## 4. Inside the Stepanov argument

### 4.1 The general ansatz and what is rigorous

Fix m >= 1 and polynomials G_a (a in A), each divisible by (x-a)^m. Put

F(x) = sum_{a in A} G_a(x) ((x-a)^d - 1).

For a polynomial G divisible by (x-a)^m and k <= m define nabla_a^k G := (x-a)^{-d} D^k [ (x-a)^d G ], which is a polynomial; on the basis (x-a)^j, j >= m, it is nabla_a^k (x-a)^j = (j+d)(j+d-1)...(j+d-k+1) (x-a)^{j-k}.

**Lemma 5 (vanishing).** Suppose (i) for every bad pair (a,b), G_a is divisible by (x-b)^m, and (ii) the polynomial identities

I_k: sum_{a in A} (nabla_a^k - D^k) G_a = 0, for 1 <= k <= m-1,

hold. Then F vanishes to order at least m at every point of A. Hence F = 0 or n m <= deg F.

*Proof.* Fix b in A and 0 <= k < m. D^k [G_a (x-a)^d] = (x-a)^d nabla_a^k G_a. If a != b and (a,b) is good, its value at b is (nabla_a^k G_a)(b). If (a,b) is bad, the value is -(nabla_a^k G_a)(b), and nabla_a^k G_a = sum_i binom(k,i) d(d-1)...(d-i+1) (x-a)^{-i} D^{k-i} G_a vanishes at b because G_a vanishes there to order m > k. If a = b, both D^k[G_b (x-b)^d] and nabla_b^k G_b vanish at b since k < m. So in all cases D^k [G_a (x-a)^d](b) = (nabla_a^k G_a)(b), and D^k F(b) = sum_a ((nabla_a^k - D^k) G_a)(b) = 0 by I_k (trivially for k = 0). QED

Hanson-Petridis is the case of an empty bad graph, G_a = c_a (x-a)^m with m = n-1: the identities reduce to sum_a c_a a^i = 0 for i < m, a one-dimensional solution space, and deg F = d by a binomial coefficient that is nonzero modulo p.

**Lemma 3 (span lemma; the place where primality enters).** Let p be prime, A in F_p with |A| = n, and e, D >= 1, H >= 0 integers with N := e + D <= p and H <= N. Let W be the space of all sum_a g_a(x)(x-a)^e + h(x) with deg g_a < D and deg h < H. Then dim W = min(N, nD + H). In particular the parametrization (g_a, h) -> F is injective if and only if nD + H <= N, and W is the whole space P_{<N} of polynomials of degree < N if and only if nD + H >= N.

*Proof.* On P_{<N} define B(f,g) = sum_{i=0}^{N-1} (-1)^i f^{(i)}(x) g^{(N-1-i)}(x). Its derivative in x telescopes to f g^{(N)} + (-1)^{N-1} f^{(N)} g = 0, and it has degree at most N - 1 < p, so it is a constant: B is a bilinear form on P_{<N}. Evaluating at x = a gives B((x-a)^i, (x-a)^j) = (-1)^i i! j! if i + j = N - 1 and 0 otherwise; these values are nonzero because N <= p. So B is nondegenerate, and for every a the basis (x-a)^i is dual, up to units, to the reversed basis. V_a := (x-a)^e P_{<D} = span{(x-a)^i : e <= i < N} therefore has orthogonal complement span{(x-a)^j : j >= D} = (x-a)^D P_{<N-D}. In the same way (basis x^i) the complement of P_{<H} is P_{<N-H}. The complement of W is the intersection: the polynomials of degree < N - H divisible by prod_a (x-a)^D, a space of dimension max(0, N - H - nD). QED

The checker confirms the formula on 80 random instances over F_101 and F_197 and shows its failure for A = F_r in F_{r^2} (exponent above the characteristic).

**Consequence for any Stepanov scheme of this type.** Let S be the space of parameters satisfying the identities and the forced divisibility. A contradiction with n m > deg needs a nonzero F. If the parametrization is injective, one needs only dim S > 0, and the degree bound N. If instead the spaces span P_{<N}, the identities carry no information beyond pointwise vanishing. So the argument lives in the range (number of free coefficients) <= N, and the entire question is the rank of the identities I_k.

### 4.2 Lemma 4: the Hanson-Petridis ansatz tolerates no exception

**Lemma 4.** Let m <= n - 1, d + m < p, and let (c_a) satisfy sum_a c_a a^i = 0 for 0 <= i < m (the HP identities), with F = sum_a c_a (x-a)^{d+m} - sum_a c_a (x-a)^m. Let b in A have bad neighbour set N(b) with 1 <= |N(b)| <= m. If F vanishes to order m at b, then c_a = 0 for every a in N(b).

*Proof.* As in Lemma 5, D^k F(b) = (d+m)(d+m-1)...(d+m-k+1) [ sum_a chi_ab c_a (b-a)^{m-k} ] - D^k[sum_a c_a (x-a)^m](b) for k < m, where chi_ab = chi(b-a), and the HP identities make the all-plus version vanish. So D^k F(b) = -2 (d+m)...(d+m-k+1) sum_{a in N(b)} c_a (b-a)^{m-k}. The prefactor is nonzero modulo p. Vanishing for k = 0, ..., m-1 gives sum_{a in N(b)} c_a (b-a)^j = 0 for j = 1, ..., m, a Vandermonde system in the distinct nonzero nodes b - a with at most m unknowns. QED

So within the HP ansatz, a shift a may be used only if it has no bad partner among the points: this is exactly the black box of section 3.

### 4.3 Forced vanishing: valid, but the cost is the full multiplicity per bad pair

Lemma 5 suggests the tolerant ansatz G_a = g_a(x) (x-a)^m prod_{b in N(a)} (x-b)^m with deg g_a < Dt. The following is a count, not a theorem.

- Each bad pair costs m in the degree of G_a. Since a contradiction with n near sqrt(p) needs n m > d, that is m > n/2 roughly, one exception at a vertex costs as much degree as half of all the shifts provide.
- For a perfect matching: free coefficients n Dt; the identities I_k, organised by the moments sum_a gamma_{a,j} a^i of the coefficients of G_a in powers of (x-a), have rank at most about m^2 + m Dt; degree bound N = d + 2m + Dt. Solvability needs Dt (n - m) > m^2; injectivity in the sense of Lemma 3 holds at least when n Dt is at most about d (generic count; Lemma 3 itself guarantees it only for n (Dt + m) <= d); a contradiction needs n m >= N. With n^2 = lambda p, m = theta n: theta < 1/2 from the first two and theta > 1/(2 lambda) from the third. So lambda > 1: the scheme reaches n about sqrt(p) and not below. The same threshold lambda = 1 appears for the bipartite variant (points on one side of the matching, shifts on both) and for the subgroup version (sections of g(y)(y+1)^m (y-1)^{d+m} in residue classes modulo the order).
- **Exact finite computation** (checker rows `stepanov`; abstract sets A, random with seed 7, exact ranks over F_p; success means a nonzero solution of the identities with n Dt <= d, injective parametrization on the instance, and n m at least the degree bound):

| p | bad graph | smallest n with success | n / sqrt(p) | reference thresholds |
|---|---|---|---|---|
| 197 | empty | 11 | 0.78 | HP excludes n >= 11 |
| 401 | empty | 16 | 0.80 | HP excludes n >= 15 (HP uses the exact degree d, this criterion the bound d + m + 1) |
| 197 | perfect matching | 18 (16 fails) | 1.28 | second moment excludes n >= 18; black box excludes n >= 22 |
| 401 | perfect matching | 24 (22 fails) | 1.20 | second moment excludes n >= 24; black box excludes n >= 30 |

The empty-graph rows calibrate the code against Hanson-Petridis. For the matching, forced vanishing beats the black box but only matches the second-moment bound. The computation is on abstract sets and a finite grid of (m, Dt); it is evidence about this ansatz, not a bound on all Stepanov schemes, and the rank at special A can only be smaller.

**Reading.** Three independent computations (bi-independent pairs, the forced-vanishing count, the second moment) meet at n = sqrt(p) for the perfect matching. I could not turn this into a barrier theorem. What is established is that each known way of letting the Hanson-Petridis polynomial see an exceptional pair costs degree proportional to the multiplicity, and the multiplicity must be about n/2.

## 5. Theorem S: the additively structured half (from cited theorems)

Additive energy: E_+(A) = #{(a,b,c,e) in A^4 : a + b = c + e}.

**Cited inputs.**

- (Chang) M.-C. Chang, Duke Math. J. 145 (2008) 409-442: for A, B in F_p (p prime) with |A|, |B| > p^{4/9 + eta} and |B + B| < K|B|, and chi a nontrivial multiplicative character, |sum_{x in A, y in B} chi(x+y)| < p^{-tau} |A||B| with tau = tau(eta, K) > 0 and p > p(eta, K). **Source status:** statement taken from the zbMATH review recorded in the R191 literature note; I could not extract the paper's text in this round, so the statement was not re-read at the Duke source.
- (BSG) Balog-Szemeredi-Gowers (for example Tao-Vu, Additive Combinatorics, section 2.5): there are absolute constants c_1, C_1 > 0 such that E_+(A) >= |A|^3/K implies a subset A' of A with |A'| >= c_1 K^{-C_1} |A| and |A' + A'| <= C_1 K^{C_1} |A'|.

**Theorem S.** For every K >= 1 there are eps_K > 0 and p_K such that for every prime p > p_K and every A in F_p with |A| >= p^{0.49} and E_+(A) >= |A|^3/K, the number of bad ordered pairs of A is at least eps_K |A|^2 (and so is the number of good ordered pairs).

*Proof.* Take A' from BSG and put K' = C_1 K^{C_1}. For large p, |A'| >= c_1 K^{-C_1} p^{0.49} > p^{4/9 + 0.04}. Apply Chang with eta = 0.04 to the pair (A', -A'), noting |(-A') + (-A')| = |A' + A'| <= K'|A'|: |sum_{a, a' in A'} chi(a - a')| <= p^{-tau} |A'|^2. The sum equals (good ordered pairs) - (bad ordered pairs), and their total is |A'|^2 - |A'|. So each count is at least (|A'|^2 - |A'| - p^{-tau}|A'|^2)/2 >= |A'|^2/3 for large p, which is at least (c_1^2 K^{-2 C_1}/3) |A|^2 =: eps_K |A|^2. Bad pairs of A' are bad pairs of A. QED

**Corollary S1.** For any fixed K, RNC is equivalent to RNC restricted to sets with E_+(A) < |A|^3/K (with eps_0 at most eps_K). Near-cliques at primes are additively unstructured.

**Remarks.**

- Theorem S is false on squares: the subfield has E_+ = |A|^3 and no bad pair. It is prime-specific and it tolerates a positive proportion of exceptions.
- It uses no threshold: it holds for every size above p^{0.49}. It therefore cannot see the scale sqrt(p), and it says nothing about sets of small energy.
- For sets of small energy the only general information I have is the second moment. With r(x) the number of representations of x as a difference, sum_{x in Q} r(x) >= (1 - eps) n^2 - n, so by Cauchy-Schwarz E_+(A) - n^2 >= 2((1-eps) n^2 - n)^2/(p-1). A Sidon set (E_+ = 2n^2 - n) with at most eps n^2 bad pairs thus has n <= (1 + O(eps)) sqrt(p/2): the extreme unstructured case is easy. A set with the energy of a random set, (2 + n^2/p) n^2, gives back only n <= (1 + O(eps)) sqrt(p). The open range is energy between about 3 n^2 and n^3/K.

## 6. What was tried and did not work

- **Dependent random choice and Turan-type cleaning:** covered by Proposition 2 and the remark after it.
- **Weighted or fractional Hanson-Petridis:** a convex (weighted) relaxation of the clique bound cannot go below the Lovasz theta number, which is sqrt(p) for the Paley graph, so no weighted inequality of theta type can prove RNC. A weighting inside the polynomial (different multiplicities at different points) reduces to Lemma 4: a point with a bad partner contributes zeros exactly equal to the linear conditions it costs.
- **Directions and Redei polynomials** (Di Benedetto-Solymosi-White): for a near-clique the set A x A determines a nonsquare direction for about a 2 eps fraction of its point pairs. A typical nonsquare direction then has about eps p collisions, while the Redei-Szonyi argument needs directions that are exactly not determined. Counting collisions over nonsquare directions returns the second-moment bound.
- **Energy and character sums:** section 5. The energy dichotomy isolates the unstructured case but supplies no tool for it; that case sits at the |A| = sqrt(p) boundary of the Paley graph conjecture.

## 7. Model problem

The smallest instance not covered by anything above:

**(M1)** Sets A in F_p whose bad graph is a perfect matching (E = n). Show n <= (1 - c) sqrt(p). Known here: n <= sqrt(p) + 3 (second moment) and n <= sqrt(2p) + 2 (black box). The subgroup case is: U a subgroup of Q of even order t with chi(u - 1) = +1 for all u in U except u = 1 and u = -1.

Any tolerant Stepanov mechanism has to solve (M1) first. I could not.

## 8. Assessment for the campaign

1. **RNC as stated:** open. No proof, no counterexample, no change in the numerical picture (greedy near-cliques at primes are far below sqrt(p) and their ratio to sqrt(p) falls with p; finite evidence only).
2. **Stop rule.** The R325 audit's condition for continuing was a mechanism by which a prime-specific tool tolerates eps_0 |A|^2 exceptions. For Stepanov and Hanson-Petridis tools the answer of this round is negative, with the failure located: one exception per vertex already costs the full multiplicity (Lemma 4, section 4.3, Proposition 2). Theorem 1 is not a scalable mechanism. I judge the stop condition to be met for the Stepanov route.
3. **The one item that might weigh against stopping.** Theorem S is a tolerant, prime-specific statement, and the square obstruction (the subfield) lies entirely on its side of the energy dichotomy. If the complementary statement, "a set with E_+(A) < |A|^3/K and at most eps |A|^2 bad pairs has |A| <= (1 - c) sqrt(q)", were true over every field, then the R325 barrier against field-general methods (Proposition E there) would not apply to it. I have not tested this on squares and do not claim it. A decidable test exists: search F_{r^2} for near-cliques of size near r with small additive energy (equivalently, test whether near-cliques near size r must be close to an affine image of the subfield). This is a reformulation, not progress on the unstructured case, and it does not by itself meet the stop rule's condition.
4. **Dependence on sources.** Theorems 1 and S depend on cited theorems (Hanson-Petridis; Chang; BSG). Chang's statement should be checked at source by the audit. Everything else in sections 2 to 4 is proved in this report.

## 9. Replay

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-326-robust-near-clique-check.py \
  > research/paley-326-robust-near-clique-check.jsonl
~~~

About five seconds; deterministic (a second run reproduced the saved output byte for byte).

Sources consulted on the web, 2026-12-08: arXiv:1905.09134 (Hanson-Petridis, abstract page); arXiv:2004.01175 (Yip, abstract page); a web search for robust or near-clique versions of Hanson-Petridis, which found none ("not found", not "known open"); Chang's Duke paper could not be read (the PDF text could not be extracted and the journal page returned no text).
