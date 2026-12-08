# R326 independent audit of the robust near-clique report

Auditor: a fresh Claude Opus 5.5 subagent in the campaign's audit role. I did not write the candidate. The Codex weekly quota is at its gate, so this audit replaces the usual GPT check. This is an agent audit. It is not human acceptance and not mathematical certification. Date: 2026-12-08.

Dispatch context: coordination/user-hold.json is in force. R326 is one of the rounds 325 to 335 that the user authorized for the named dispatcher session. This audit is the in-flight R326 audit call. I dispatched nothing, edited no other file and committed nothing.

Audited bytes (SHA-256):

| File | SHA-256 |
|---|---|
| research/claude-robust-near-clique-326.md | f10c58cde9d6235535fcb4326e629735deb7d103f039ad6ca624e3e3e2ee007b |
| research/paley-326-robust-near-clique-check.py | 2201c4618bd4120b23a5618191f7a9db0558d204d89d7d5e8f983730d4028b25 |
| research/paley-326-robust-near-clique-check.jsonl | 4c88f726b3e307700ba9851e52ea35d3c012dfe99ec49408956a6f9efe42eded |

Notation follows the candidate: p = 1 mod 4 prime, d = (p-1)/2, chi the quadratic character, Q the nonzero squares, n = |A|, E = E(A) the number of bad ordered pairs (a != b, chi(a-b) = -1), H the bad graph, K_p = (1 + sqrt(2p-1))/2, E_+ the additive energy.

## Summary of verdicts

| Item | Verdict |
|---|---|
| Theorem 1 (a), (b) | Confirmed (proved here from Hanson-Petridis). |
| Theorem 1, constant 2 - sqrt(2) | **Corrected.** The stated derivation from (b) gives only delta < sqrt(2) - 1 = 0.414. For delta in [sqrt(2) - 1, 2 - sqrt(2)) the displayed bound 1/(sqrt(2) - delta) is at least 1. The conclusion for every delta < 2 - sqrt(2) is true, but it needs (a) plus an averaging step that the report omits. Proof in section 1. |
| Lemma 2, Proposition 2 | Confirmed. The scope is HP applied to subsets of A. That is narrower than "every black-box use", which the summary line claims. |
| Lemma 3 (span lemma) | Confirmed (proved here). Primality enters through N <= p. The failure on F_r in F_{r^2} is confirmed: the HP auxiliary polynomial is identically zero there (checked exactly for r = 5, 7, 11, 13). |
| Lemma 4 | Confirmed. |
| Lemma 5 | Confirmed, with an unstated hypothesis m <= p (always true in the range used). |
| Section 4.3 count and computation | Correctly labelled as count and finite computation. One wording caveat is in section 4. |
| Chang's theorem | **Checked at source** (author's preprint, Theorem 6). The statement used is correct. |
| BSG step | Confirmed. The single-set form follows from the standard two-set form and Ruzsa's triangle inequality. |
| Theorem S | Confirmed, **proved from cited theorems** (Chang Theorem 6, BSG). |
| Corollary S1 (RNC equivalent to RNC for E_+ < n^3/K) | Confirmed, proved from cited theorems. Trivial correction: eps_0 must be strictly below eps_K. |
| Audit addition, Proposition A | RNC holds for sets with E_+ <= (3 - delta) n^2 over every finite field of odd order (proved here, field-general). The open energy window is therefore (3 - delta) n^2 < E_+ < n^3/K. Random-like sets of size sqrt(p) sit at the lower edge, E_+ about 3 n^2. |
| Checker replay | Byte-identical, 4.8 s. Two cosmetic docstring mismatches. Interpretation caveats are in section 4. |
| Worker's suggestion (low-energy half over every field) | Plausible and consistent with a small finite search (squares and primes look alike once the energy is capped). It is a reformulation, not progress. Section 5. |
| Stop rule | **Met.** Recommend stopping the U campaign after R326 and returning the route to the user. Section 6. |

## 1. Theorem 1 and the constant

### 1.1 Parts (a) and (b): confirmed

Hanson-Petridis (arXiv:1905.09134), for d | p - 1 and A + B contained in the d-th roots of unity together with 0, gives |A||B| <= d + |A cap (-B)|. With d = (p-1)/2 and B = -X this is (HP1): X - X contained in Q union {0} implies |X|(|X| - 1) <= d. (HP2) is the same statement with B = -Y. An independent set of H is a clique of the Paley graph, so alpha(H) <= K_p.

- (a) H has E/2 edges. Deleting one endpoint of each edge leaves an independent set of size at least n - E/2. Correct.
- (b) Caro-Wei gives alpha(H) >= sum_v 1/(1 + deg v). Since sum_v deg v = E, convexity gives alpha(H) >= n^2/(n + E). Correct.
- From (b): if E <= eps n^2, then n^2/(n + E) >= n/(1 + eps n), so n(1 - eps K_p) <= K_p. Correct.

### 1.2 The constant: corrected

With eps = delta/sqrt(p) we have eps K_p -> delta/sqrt(2), and (b) gives n <= (1/(sqrt(2) - delta) + o(1)) sqrt(p). This is below sqrt(p) if and only if delta < sqrt(2) - 1 = 0.4142. The report claims it for every delta < 2 - sqrt(2) = 0.5858, where it fails. For example, delta = 0.5 gives 1/(sqrt(2) - 0.5) = 1.094.

The threshold 2 - sqrt(2) comes from (a), not (b). (a) is the stronger of the two here because E/n is about delta < 1. Comparing n/(1 + t) with n(1 - t/2) for t = E/n, the deletion bound wins for t < 1. However, (a) alone is not monotone in n. It cannot exclude very large sets directly, because n - delta n^2/(2 sqrt(p)) decreases once n > sqrt(p)/delta. An averaging step closes the gap.

**Theorem 1' (corrected statement, proved here from HP).** Fix delta < 2 - sqrt(2). Choose lambda_0 < 1 with lambda_0 - delta lambda_0^2/2 > 1/sqrt(2). This is possible because the left side tends to 1 - delta/2 > 1/sqrt(2) as lambda_0 -> 1. Then for all large p, every A in F_p with E(A) <= (delta/sqrt(p)) n^2 has n < lambda_0 sqrt(p) + 1. In particular RNC holds with eps_0 = delta p^{-1/2} and any c_0 < 1 - lambda_0.

*Proof.*
- **Averaging.** For 2 <= n' <= n, a uniformly random n'-subset A' of A contains a given ordered pair of distinct elements with probability n'(n'-1)/(n(n-1)). So some A' has E(A') <= E n'(n'-1)/(n(n-1)) <= eps n'(n'-1) n/(n-1) <= eps n'^2. The last step uses n' <= n.
- **Contradiction.** Suppose n >= lambda_0 sqrt(p) + 1 and put n' = ceil(lambda_0 sqrt(p)) <= n. Then E(A') <= delta n'^2/sqrt(p). By (a), g(n') := n' - delta n'^2/(2 sqrt(p)) <= K_p. Now g is increasing on [0, sqrt(p)/delta], and lambda_0 sqrt(p) <= n' <= lambda_0 sqrt(p) + 1 < sqrt(p)/delta for large p, because lambda_0 < 1 < 1/delta. So g(n') >= sqrt(p)(lambda_0 - delta lambda_0^2/2) > K_p = sqrt(p/2)(1 + o(1)) for large p. This is a contradiction. QED

So the report's headline (RNC with eps_0 = delta/sqrt(p) for every delta < 2 - sqrt(2)) is true, but its displayed proof proves only delta < sqrt(2) - 1. The same correction applies to the odd prime power transfer in the controls table. With Yip's ratio of about 0.83, (a) plus averaging gives delta < 0.34, and (b) gives delta < 0.20. Both are positive, so "transfers" stands. I agree with the report's reading that Theorem 1 discards exceptions rather than tolerating them, and that it does not scale.

## 2. Proposition 2 and Lemmas 2 to 5

### 2.1 Lemma 2 and Proposition 2: confirmed, with a scope note

Lemma 2:
- Take a matching edge {u, v}. The forbidden pairs are (u in X, v in Y) and (v in X, u in Y). A case check shows at most two of the four memberships can hold.
- An unmatched vertex contributes at most 2.
- Edges outside the matching only add constraints.
- So |X| + |Y| <= 2n - 2 nu, and AM-GM gives the product bound.

Proposition 2 follows: for subsets X, Y of A with no bad cross pair, the left side of (HP2) is at most (n - nu)^2 and the right side is at least d. For a perfect matching (E = n ordered pairs) every such inequality is vacuous while n <= sqrt(2p - 2).

Scope: the proposition covers HP applied to subsets of A. It does not cover HP applied to auxiliary sets built from A, such as A cap (A + t), dilates, or sets combined with averaging over t. The summary line "sharp for every black-box use" should read "for every application of HP to subsets of A".

On constants, the gap is [2 - sqrt(2), 1/sqrt(2)] = [0.586, 0.707] in delta. Below 0.586 the black box works (Theorem 1'). For delta >= sqrt(p)/n with n up to sqrt(2p), that is delta >= about 0.707, a perfect matching defeats it. So "sharp up to a constant" is right.

The random-graph remark ("|X||Y| of order n log n/eps") is a heuristic. A direct optimization gives order n/eps, with |X| about 1/eps and |Y| about n e^{-1}. Either way it is far below d, and the conclusion is unaffected.

The checker's brute force (rows `biclique`) confirms max |X||Y| = n^2/4 for perfect matchings on 4, 6, 8, 10 vertices. I re-derived this by hand.

### 2.2 Lemma 3 (span lemma): confirmed (proved here)

- The derivative of B(f,g) = sum_{i<N} (-1)^i f^{(i)} g^{(N-1-i)} telescopes to f g^{(N)} - (-1)^N f^{(N)} g. This is 0 on P_{<N}.
- B has degree <= N - 1 <= p - 1, so B' = 0 forces B to be constant. **This is the first use of N <= p.**
- At x = a, B((x-a)^i, (x-a)^j) = (-1)^i i! j! when i + j = N - 1, and 0 otherwise. These values are nonzero because i, j < p. **This is the second use of N <= p.**
- The orthogonal complements are (x-a)^D P_{<N-D} and P_{<N-H}. Their intersection is the multiples of prod_a (x-a)^D of degree < N - H.
- Hence dim W = min(N, nD + H). Every step checks.

Square control. With A = F_r inside F_{r^2} and e = (r^2-1)/2 + r - 1, the relevant polynomials have coefficients in F_r. I computed sum_{a in F_r} (x-a)^e in F_r[x] exactly for r = 5, 7, 11, 13: it is the constant -1 in each case. The term sum_a (x-a)^{r-1} is also -1. So the HP polynomial F = sum_a (x-a)^{d+m} - sum_a (x-a)^m with c_a = 1 is identically zero. This confirms the report's claim "the auxiliary polynomial is identically zero", and the checker's rank 2r - 1 instead of 2r.

Primality enters exactly through N <= p, that is, through d + m < p. On F_{r^2} the exponent d + m exceeds the characteristic r.

### 2.3 Lemma 4: confirmed

For a != b, (b-a)^{d+m-k} = chi(b-a)(b-a)^{m-k}. The HP identities make sum_a c_a (x-a)^j vanish identically for 1 <= j <= m-1. For k = 0, the all-plus combination cancels against the second term. So D^k F(b) = -2 (d+m)(d+m-1)...(d+m-k+1) sum_{a in N(b)} c_a (b-a)^{m-k}. The falling factorial is nonzero because d + m < p. The system for j = 1, ..., m in at most m unknowns with distinct nonzero nodes is diag(nodes) times a Vandermonde matrix, which is invertible. Correct.

### 2.4 Lemma 5: confirmed, with one unstated hypothesis

- The Leibniz expansion of nabla_a^k is right.
- The case analysis (good pair, bad pair, a = b) gives D^k[G_a (x-a)^d](b) = (nabla_a^k G_a)(b) in all three cases. Hence D^k F(b) = sum_a ((nabla_a^k - D^k) G_a)(b).
- Passing from "D^k F(b) = 0 for k < m" to "(x-b)^m divides F" needs k! invertible for k < m, that is m <= p. The lemma does not state this. It holds wherever the lemma is used (m < n < p).

The HP specialization is also correct. With c_a satisfying the moment conditions, deg F = d, the leading coefficient is binom(d+m, m) sum_a c_a a^m, which is nonzero, and n m <= d recovers (HP1).

## 3. Theorem S

### 3.1 Chang's theorem at source: confirmed

I read the author's preprint of M.-C. Chang, "On a question of Davenport and Lewis and new character sum bounds in finite fields" (math.ucr.edu/~mcc/paper/131 DL6.pdf; published in Duke Math. J. 145 (2008) 409-442; the Duke typeset version itself was not read). I extracted the text from the PDF with my own stream parser and did not execute the file.

- **Theorem 6.** Hypotheses: A, B subsets of F_p with (a) |A| > p^{4/9+eps} and |B| > p^{4/9+eps}, and (b) |B + B| < K|B|. Conclusion: |sum_{x in A, y in B} chi(x+y)| < p^{-tau}|A||B|, where tau = tau(eps, K) > 0, p > p(eps, K), and chi is a non-principal multiplicative character of F_p. The same statement is item (2) of the abstract.
- **Hypotheses.** p is prime. Only B needs small doubling, and A is arbitrary. tau and p(eps, K) are not explicit.
- **Context.** In the same paper Chang writes that the problem is open even when |A| and |B| are both about p^{1/2}. Section 3 adds that even for |A|, |B| > p^{1/2} a bound of the Paley-graph-conjecture form seems unknown. (Paraphrased. This bears on section 6.)

The candidate's statement matches the source. The candidate's own label ("statement from the zbMATH review, not re-read at source") can now be upgraded to "checked at source (preprint)".

### 3.2 The BSG step: confirmed

The usual statement (Tao-Vu, Additive Combinatorics, Theorem 2.29) is two-set: from E_+(A) >= |A|^3/K it gives A', B' in A with |A'|, |B'| >> K^{-1}|A| and |A' + B'| << K^4 |A|. A single set with small doubling then follows from Ruzsa's triangle inequality for sums, |A' + A'||B'| <= |A' + B'|^2. This gives |A' + A'| << K^{10}|A'|. So the cited polynomial single-set form, with absolute c_1, C_1, holds.

### 3.3 The proof of Theorem S: confirmed (proved from cited theorems)

- For large p, |A'| >= c_1 K^{-C_1} p^{0.49} > p^{4/9 + 0.04}, since 4/9 + 0.04 = 0.4844 < 0.49. Both sets in Chang's theorem have size |A'|.
- Apply Theorem 6 to (A', -A') with K replaced by K' + 1, because the source has a strict inequality.
- The character sum is (good ordered pairs) - (bad ordered pairs) over A'. The diagonal contributes chi(0) = 0.
- The two counts sum to |A'|^2 - |A'|, so each is at least |A'|^2/3 for large p.
- Bad pairs of A' are bad pairs of A.

The argument is complete. The size range p^{0.49} is only a convenience: any fixed exponent above 4/9 works, and the range covers the scale sqrt(p).

### 3.4 Corollary S1: confirmed (proved from cited theorems)

Take RNC restricted to E_+ < n^3/K, with constants (eps_1, c_0), and put eps_0 = min(eps_1, eps_K/2). Let A satisfy E <= eps_0 n^2. There are three cases:
- If n < p^{0.49}, then n <= (1 - c_0) sqrt(p) for large p.
- If n >= p^{0.49} and E_+ >= n^3/K, Theorem S gives E >= eps_K n^2 > eps_0 n^2, which is impossible.
- Otherwise the restricted statement applies.

The converse is trivial. So "RNC is equivalent to RNC for sets of additive energy below |A|^3/K" is proved, for each fixed K, from Chang Theorem 6 and BSG. The only correction: eps_0 must be strictly below eps_K, not "at most eps_K".

### 3.5 Audit addition: the lower end of the energy window (proved here, field-general)

**Proposition A.** Let F_q have odd order q = 1 mod 4, and let A be a subset of F_q with |A| = n, at most eps n^2 bad ordered pairs, and E_+(A) <= C n^2. Then ((1 - eps) n - 1)^2 <= (C - 1)(q - 1)/2. In particular, for fixed C < 3 and eps small, n <= (1 - c) sqrt(q) with c = c(C, eps) > 0.

*Proof.* Let r(x) = #{(a,b) in A^2 : a - b = x}. Then sum_{x in Q} r(x) is the number of good ordered pairs, at least (1 - eps) n^2 - n. Also sum_{x != 0} r(x)^2 = E_+ - n^2. By Cauchy-Schwarz over Q, which has (q-1)/2 elements, ((1 - eps) n^2 - n)^2 <= ((q-1)/2)(C - 1) n^2. Divide by n^2. QED

This generalizes the candidate's Sidon and random-energy remarks. No primality is used, and the statement holds on squares, where the subfield has E_+ = n^3 and lies outside its range.

Together with Corollary S1, for every fixed K and delta > 0, the open part of RNC at primes is the window (3 - delta) n^2 < E_+(A) < n^3/K. A random set of size sqrt(p) has E_+ about 2n^2 + n^4/p, about 3n^2. So the field-general bound stops exactly at random-like energy.

Equality in Proposition A at n = sqrt(q) forces r(x) to be about 2 on Q and 0 on nonsquares, in L^2. An RNC counterexample of near-minimal energy would be an approximate "difference set" whose difference function is 2 times the indicator of Q. This is a heuristic description of the extremal case, not a theorem.

## 4. Finite computations and controls

**Replay.** `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-326-robust-near-clique-check.py` took 4.8 s on this machine. The output is byte-identical to the saved research/paley-326-robust-near-clique-check.jsonl (cmp). All rows match the tables in the report.

| Row group | What it shows | Audit reading |
|---|---|---|
| `span_lemma`, prime | 80 random instances over F_101 and F_197, 0 mismatches with min(e+D, nD+H) | Consistent with Lemma 3, which is proved, so the rows are a code check. |
| `span_lemma`, square | Rank 2r - 1 instead of 2r for A = F_r, r = 5, 7, 11, 13 | Confirmed independently: the HP polynomial is identically zero (section 2.2). |
| `biclique` | max product n^2/4 for perfect matchings, n <= 10 | Consistent with Lemma 2. |
| `stepanov`, exact | First success at n = 11 (p = 197) and n = 16 (p = 401) | Calibration is correct. HP excludes n >= 11 and n >= 15. The one-step lag at 401 is explained by the degree bound d + L versus d. |
| `stepanov`, matching | First success at n = 18 (p = 197) and n = 24 (p = 401), exactly where the second moment already excludes | Correct as stated: forced vanishing does not beat the second moment on these instances. |
| `greedy`, primes | n/sqrt(p) = 0.44, 0.27, 0.17, 0.10 at eps = 0.05 | Correct as heuristic lower bounds. Caveat below. |
| `greedy`, squares | ratio 1.03 to 1.05; subfield has 0 bad pairs | Correct. Caveat below. |
| `greedy`, cubes | 0.72, 0.34, 0.29 | Correct as heuristic lower bounds. |

Interpretation caveats (none affects a theorem):

- **Prime greedy rows.** The falling ratios mainly reflect the weakness of greedy search. Greedy cliques in Paley graphs have logarithmic size. The rows are not evidence about near-cliques at the scale sqrt(p). My annealing (section 5) finds sets of size about sqrt(p) at primes 113 to 353 with bad fraction 0.13 to 0.17. That says nothing either way for a fixed small eps_0.
- **Square greedy rows.** The first greedy run starts from {0, 1} and breaks ties by smallest index. The indices 0 to r - 1 are exactly the subfield, so the subfield is found by construction. As a control this is fine, but it is not a search result.
- **Stepanov rows.** The sets A are random and do not carry the chi pattern. The identities depend only on the positions of A. "Success at n" therefore means: a set at these positions with this bad graph would be excluded. The report's phrase "the rank at special A can only be smaller" is right by lower semicontinuity, but its effect is two-sided. A smaller identity rank gives more solutions, which helps. A smaller injectivity rank can make F vanish, which hurts. So the computation is evidence about the ansatz at generic positions only, as the report says.
- **Docstrings (cosmetic).** The docstring says replay takes "about two minutes" (it takes 5 s) and calls the Stepanov rows a "Section 5 experiment" (they are section 4.3).

Controls table, section 1 of the report: confirmed.
- Reversed prime: the reduction to the ordinary prime is exact.
- Ordinary and reversed square: F_r and t F_r are exact witnesses.
- Odd prime powers: I re-read Yip's bound in the arXiv abstract of 2004.01175. The ratio to sqrt(q) is at most 0.828, attained at p = 5. It is 0.78 at p = 13 and 0.73 at p = 17.

## 5. The worker's suggestion: the low-energy half over every field

**The claim.** The known square obstructions (affine images of F_r) have maximal energy, n^3. So the square counterexample does not refute "low-energy RNC" over F_{r^2}. If low-energy RNC held over every field, the R325 barrier would not apply to it. That barrier is Proposition E: methods valid on every field cannot prove a statement that fails on squares.

**Assessment.**

1. **The logic is right.** Moreover, a field-general proof of low-energy RNC at the scale sqrt(q), with any fixed K, would prove RNC at primes by Corollary S1. Proposition A shows that such field-general statements exist and are easy below energy 3n^2.
2. **It does not reduce the difficulty.** At primes the low-energy class contains every candidate of interest, because random-like sets have E_+ about 3n^2. Chang's paper describes the symmetric case |A| about |B| about sqrt(p) as open even in the p^{-tau} form. RNC needs only a constant-factor gain in the near-extremal regime, which is weaker. But no method is known for it, and neither R326 nor this audit found one.
3. **Over F_{r^2} the suggestion is a robust, low-energy stability version of Blokhuis's theorem** (maximum cliques of P(r^2) are affine images of F_r). Note a calibration fact, taken from secondary sources only (the arXiv listings of Goryainov et al. and Brouwer et al. describing Baker, Ebert, Hemmeter and Woldar 1996): P(r^2) has maximal cliques of size (r+1)/2 or (r+3)/2 built off the subfield. These are exact cliques at about half of sqrt(q). Their energy was not checked here. They do not contradict the suggestion.
4. **Line pieces cannot build counterexamples (heuristic).** Over F_{r^2} viewed as AG(2, r), whether a difference is a square depends only on its direction. A point off a line sees the points of the line in distinct directions, about half of them bad. So a near-clique made of a line piece of relative size theta and a remainder R has about theta(1 - theta) n^2 bad cross pairs, and R must itself be a low-energy near-clique. Structured pieces push the problem back to the unstructured core. This is consistent with the suggestion but proves nothing.

**Finite test (heuristic search only, not a bound).** Seeded simulated annealing: 4 restarts of 60000 swap moves for each row. The objective was the bad count plus a penalty mu times the energy excess over a cap. Sets have size n = r in F_{r^2} for r = 11, 13, 17, 19, with prime controls p = 113, 173, 293, 353 near r^2. Each entry is the smallest bad-ordered-pair fraction found under the cap, so it is an upper bound for the true minimum. Script and data are in the appendix and the scratchpad.

| q (n) | cap 1.0 n^3 (none) | 0.6 n^3 | 0.45 n^3 | 0.35 n^3 | 5 n^2 | 4 n^2 | 3.5 n^2 | 3 n^2 |
|---|---|---|---|---|---|---|---|---|
| 11^2 (11) | 0 (subfield) | 0.132 | 0.132 | 0.132 | 0.132 | 0.132 | 0.132 | 0.132 |
| 13^2 (13) | 0 (subfield) | 0.118 | 0.142 | 0.142 | 0.142 | 0.142 | 0.142 | 0.154 |
| 17^2 (17) | 0 (subfield) | 0.125 | 0.138 | 0.145 | 0.145 | 0.159 | 0.159 | 0.166 |
| 19^2 (19) | 0 (subfield) | 0.116 | 0.133 | 0.133 | 0.155 | 0.155 | 0.166 | 0.161 |
| p = 113 (11) | 0.149 | 0.149 | 0.149 | 0.149 | 0.149 | 0.149 | 0.149 | 0.165 |
| p = 173 (13) | 0.130 | 0.130 | 0.130 | 0.130 | 0.130 | 0.130 | 0.130 | 0.130 |
| p = 293 (17) | 0.145 | 0.145 | 0.145 | 0.145 | 0.152 | 0.145 | 0.152 | 0.166 |
| p = 353 (19) | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.161 | 0.161 | 0.166 |

Reading:

- Once the energy is capped below the subfield's n^3, the best sets found in F_{r^2} are no better than at primes of the same size. The bad fraction is 0.12 to 0.17 in both. Heuristic non-monotonicities, such as 19^2 at 3.5 n^2 versus 3 n^2, are search noise.
- Under the n^3 caps, the best square sets are a long line piece plus extra points. For caps 0.6 and 0.45 n^3 at r = 13, 17, 19 the longest collinear run is 10 to 16 of n points. These are not "low energy" in the asymptotic sense.
- At primes, the best unconstrained sets of size about sqrt(p) have E_+ about 3 to 5 n^2. That is far below n^3/K at these sizes, so the structured side of Theorem S is invisible in this range.
- **Limits.** n <= 19, where 3n^2 and n^3/K differ by a small factor. Annealing finds upper bounds only. No asymptotic conclusion follows. The test neither supports nor refutes low-energy RNC at the level needed. It shows only that no small square-field low-energy near-clique stands out.

## 6. Campaign judgment under the R325 stop rule

The R325 audit's rule (section 6.3 there): if the round cannot make any prime-specific tool (Stepanov multiplicities, Burgess, Hanson-Petridis-type polynomials) tolerate eps_0 |A|^2 exceptions, stop the U campaign after R326 and return the route to the user.

What R326 established, by type:

- **Proved from HP (corrected).** RNC with eps_0 = delta p^{-1/2}, delta < 2 - sqrt(2). This discards exceptions and does not tolerate them.
- **Proved.** The HP black box (applied to subsets of A) is vacuous already at one exception per vertex (Proposition 2). The HP ansatz tolerates no exception (Lemma 4). Forced vanishing is valid but pays the full multiplicity per bad pair (Lemma 5).
- **Finite.** The forced-vanishing ansatz only matches the second moment on the tested instances.
- **Proved from cited theorems.** Theorem S and Corollary S1: Chang's Burgess-plus-sum-product bound tolerates a positive proportion of exceptions, but only on sets with E_+ >= n^3/K.
- **Proved here, field-general.** Proposition A: RNC holds below energy (3 - delta) n^2.

**Does Theorem S count as a mechanism tolerating exceptions?** Literally, it is a prime-specific (Burgess-type) tool tolerating eps |A|^2 exceptions. But it acts only on additively structured sets, the prime-field shadow of "no subfield". The rule's purpose was to decide whether some known input can act on the sets that matter for U. For RNC those are the sets in the window (3 - delta) n^2 < E_+ < n^3/K, which contains all random-like candidates. No R326 result acts there. Theorem S does not scale into the window: Chang's method needs small doubling of one set, and Chang himself calls the unstructured sqrt(p) case open. So Theorem S does not meet the rule's intent.

**Verdict: the stop condition is met.** I recommend stopping the U campaign after R326 and returning the route to the user, as the worker also judged.

**What is left on record** (for the coordinator record and the user):

1. **U(c): open.** By R325 (audited), U(c) is equivalent to the non-sharp edge half of Kunisky's Conjecture 1.9 at a = 2, and to the quantitative uncertainty statement of R325 Proposition D1. Field-general trace methods are barred (R325 Proposition E).
2. **RNC: open.** Proved partial statements:
   - (a) eps_0 = delta p^{-1/2} with delta < 2 - sqrt(2) (Theorem 1', from HP);
   - (b) sets with E_+ <= (3 - delta) n^2, over every field (Proposition A);
   - (c) sets with E_+ >= n^3/K and n >= p^{0.49}, at primes (Theorem S, from Chang and BSG).
   - The open core is the energy window (3 - delta) n^2 < E_+ < n^3/K at the scale sqrt(p). RNC is implied by the symmetric sqrt(p) case of the Paley graph conjecture, and needs only a constant-factor gain over it. Chang describes that case as open.
3. **Located failure of polynomial methods** (proved). HP-type polynomials pay the full multiplicity (about n/2) per exceptional pair (Lemmas 4 and 5, Proposition 2). The smallest uncovered model is (M1), a perfect matching as bad graph.
4. **Finite evidence only.**
   - Greedy near-cliques at primes are far below sqrt(p).
   - Under energy caps, square fields show no low-energy near-cliques better than primes (n <= 19).
   - Forced vanishing matches the second moment at p = 197 and 401.

**If the user chooses to fund one more round anyway** (not recommended, and not a substitute for the stop rule): the least-restatement lemma I can name pushes Proposition A past random energy. It is decidable in the sense of a proof or a finite counterexample search.

*Lemma W.* There exist C > 3, eps > 0, c > 0 and q_0 such that for every odd q = 1 mod 4 with q >= q_0 and every A in F_q with E_+(A) <= C|A|^2 and at most eps|A|^2 ordered pairs (a, b), a != b, with a - b a nonsquare, one has |A| <= (1 - c) sqrt(q).

- **Predicted controls:** true at primes, at reversed primes (by dilation), at squares (the subfield and its nonsquare dilates have energy n^3 and are excluded), and at odd prime powers.
- **Not a restatement:** by Corollary S1, RNC needs every energy up to n^3/K, and Lemma W covers only up to C n^2.
- **Where it could fail:** a field-general construction of approximate difference sets with r_A about 2 times the indicator of Q. A proof would need a stability version of the equality case of Proposition A.
- **Why not recommended:** proving Lemma W would not prove RNC, so it would not reverse the stop rule.

## Sources consulted on the web, 2026-12-08

- [Chang, author's preprint, math.ucr.edu/~mcc/paper/131 DL6.pdf](https://math.ucr.edu/~mcc/paper/131%20DL6.pdf). Theorem 6 and abstract item (2) were read from text I extracted myself. The file was saved by the fetch tool, copied into a new empty scratchpad directory and parsed, never executed. Bibliographic data: [Duke Math. J. 145 (2008) 409-442](https://projecteuclid.org/journals/duke-mathematical-journal/volume-145/issue-3/On-a-question-of-Davenport-and-Lewis-and-new-character/10.1215/00127094-2008-056.full).
- [Yip, arXiv:2004.01175](https://arxiv.org/abs/2004.01175) (abstract; the bound min(p^s ceil(sqrt(p/2)), sqrt(q/2) + (p^s+1)/4 + (sqrt(2p)/32) p^{s-1})).
- Secondary listings for Baker-Ebert-Hemmeter-Woldar (1996): [arXiv:2503.09914](https://arxiv.org/html/2503.09914v1), [arXiv:2102.03822](https://ar5iv.labs.arxiv.org/html/2102.03822) (search snippets only; used only as calibration in section 5, item 3).
- Hanson-Petridis (arXiv:1905.09134) and Tao-Vu Theorem 2.29 were used as cited in the candidate and the R325 audit. I did not re-read them in this audit.

## Appendix: replay of the audit's own computations

Scratchpad files (session-specific, may be cleared):
- /private/tmp/claude-501/s/847047562944/scratchpad/audit326_search.py (SHA-256 4636ad97b9569fba90e36a2fbc4d3a25fe2302e9632a67759857125e3ba848d7)
- its output /private/tmp/claude-501/s/847047562944/scratchpad/audit326_search.jsonl (SHA-256 fa9cde8482d09214162ed0afe7992dfaf426c67ec3f2f95efa3e1154619c41c7)

Run with `.venv/bin/python -I`, about 50 s, deterministic (a second run reproduced the output byte for byte). The script is reproduced here so that the record survives the scratchpad.

~~~python
"""R326 audit, item 5. Seeded simulated annealing for sets of size n with few bad
ordered pairs under an additive-energy cap, in F_{r^2} and in primes p near r^2.
Heuristic: each row is the smallest bad count FOUND, an upper bound only."""
import json, math, random, sys

def nonsq(p):
    sq = {(x * x) % p for x in range(1, p)}
    return [x != 0 and x not in sq for x in range(p)]

def field(kind, r):
    if kind == "prime":
        q = r; ns = nonsq(r)
        return q, [[(i - j) % q for j in range(q)] for i in range(q)], ns
    nsr = nonsq(r); g = next(x for x in range(2, r) if nsr[x]); q = r * r
    # F_{r^2} = F_r(w), w^2 = g; index c0 + r c1; chi_q(z) = chi_r(norm z)
    bad = [i != 0 and nsr[((i % r) ** 2 - g * (i // r) ** 2) % r] for i in range(q)]
    assert sum(bad) == (q - 1) // 2
    sub = [[(i % r - j % r) % r + r * ((i // r - j // r) % r) for j in range(q)] for i in range(q)]
    return q, sub, bad

def anneal(q, sub, bad, n, cap, mu, rng, iters):
    A = rng.sample(range(q), n); inA = [False] * q
    for a in A: inA[a] = True
    cnt = [0] * q; B = 0
    for a in A:
        for b in A:
            if a != b: x = sub[a][b]; cnt[x] += 1; B += bad[x]
    En = n * n + sum(c * c for c in cnt)
    obj = lambda B, En: B + mu * max(0, En - cap)
    cur = obj(B, En); best = None
    for it in range(iters):
        T = 3.0 * (0.05 / 3.0) ** (it / iters)
        k = rng.randrange(n); u = A[k]; v = rng.randrange(q)
        if inA[v]: continue
        dB = dE = 0; ch = []
        for a in A:
            if a == u: continue
            for x in (sub[a][u], sub[u][a]):
                dB -= bad[x]; dE += -2 * cnt[x] + 1; cnt[x] -= 1; ch.append((x, 1))
        for a in A:
            if a == u: continue
            for x in (sub[a][v], sub[v][a]):
                dB += bad[x]; dE += 2 * cnt[x] + 1; cnt[x] += 1; ch.append((x, -1))
        nB, nE = B + dB, En + dE; new = obj(nB, nE)
        if new <= cur or rng.random() < math.exp((cur - new) / T):
            A[k] = v; inA[u] = False; inA[v] = True; B, En, cur = nB, nE, new
        else:
            for x, s in ch: cnt[x] += s
        if En <= cap and (best is None or B < best[0]): best = (B, En, sorted(A))
    return best

plans = [("square", 11, 11), ("square", 13, 13), ("square", 17, 17), ("square", 19, 19),
         ("prime", 113, 11), ("prime", 173, 13), ("prime", 293, 17), ("prime", 353, 19)]
experiments = [("n3", [1.0, 0.6, 0.45, 0.35], 0.05, lambda r, c: 1000003 * r + int(100 * c)),
               ("n2", [3.0, 3.5, 4.0, 5.0], 0.2, lambda r, c: 1000003 * r + int(1000 * c) + 7)]
for unit, caps, mu, seed in experiments:
    for kind, r, n in plans:
        q, sub, bad = field(kind, r)
        for c in caps:
            cap = c * n ** (3 if unit == "n3" else 2); rng = random.Random(seed(r, c)); best = None
            for rep in range(4):
                b = anneal(q, sub, bad, n, cap, mu, rng, 60000)
                if b and (best is None or b[0] < best[0]): best = b
            print(json.dumps({"field": kind, "q": q, "n": n, "cap_unit": unit, "cap": c,
                              "min_bad_ordered_pairs_found": best[0],
                              "energy": best[1], "set": best[2]}, sort_keys=True))
            sys.stdout.flush()
~~~

The exact square-field computation of section 2.2 is two lines. For r in (5, 7, 11, 13), with e = (r^2-1)/2 + r - 1, the coefficient of x^{e-k} in sum_{a in F_r} (x-a)^e is binom(e, k)(-1)^k sum_a a^k mod r. Only k = e survives, with value -1.
