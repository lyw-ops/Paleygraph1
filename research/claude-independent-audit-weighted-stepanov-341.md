# R341 line A: independent audit of the Wronskian Stepanov inequality (Theorem W) and its corollaries

Auditor: Claude subagent, independent of the worker, round 341, line A. This is an audit report. It is not an acceptance record and not a mathematical certification. Date: 2026-12-10.

**Completion note.** The first auditor (a Claude Opus subagent of the generation-6 coordinator session 9d4eda9c) stopped at 2026-12-10 19:52 CST when its account reached its five-hour limit, with Sections 3.3, 3.4 and 8 unfinished. The audit was completed by a second auditor (a Claude subagent, brief coordination/missions/round-341/audit-a-341-resume.brief.md), who did not take the first auditor's verdicts on trust: Lemma 1, Lemmas 2 to 4, the non-vanishing and order count of Section 4.5 and the derivations of Corollaries M, R and RNC were re-derived independently (Section 1.6), all first-auditor scripts were replayed, a new search script was written, and Sections 3.3, 3.4 and 8 were written. Statements changed by the second auditor are marked "[changed by the second auditor]" and listed in Section 8.

Object of audit: `research/claude-weighted-stepanov-341.md` (SHA-256 a651a2a9968fe4c916b8ff4eac0bbd6964439b32ebaff5903fc6e3f9fcfa3043), checker `research/paley-341-stepanov-wronskian-check.py` (SHA-256 d7ac6a65c411a97de1da7bd25804b9c51dd91e8b6ac6d10db1e90d73e3b3a940), brief `coordination/missions/round-341/audit-a-341.brief.md`.

Labels: [P] verified by my own derivation; [N] finite computation (exact integer or finite-field arithmetic unless stated); [C] cited.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| 1. Theorem W (general form, Section 4.1, and Paley form (W)) | **Confirmed.** Every step re-derived; no gap found. Characteristic-p issues checked one by one (Section 1.4). |
| 2. Lemma 1, Lemma 2, Lemmas 3 and 4, proof in Section 4.5 including W != 0 | **Confirmed.** Lemma 1 failure at q = r^2 reproduced exactly (Section 3.2). |
| 3. Corollary M (M1) | **Confirmed.** Family inequality and closed form n <= sqrt(d) + d^{1/4} + 2 (p >= 13) re-derived; this is M1 of R327 Section 0 with every c_0 < 1 - 1/sqrt(2). |
| 4. Corollary R, Corollary RNC, Corollary S | **Confirmed, with two precision corrections** to the wording of Corollary S (Section 2.3). RNC of R326 Section 0 holds for every eps_0 < (2 - sqrt 3)/4. |
| 5. Section 4.8 (escape from R327 Proposition R) | **Confirmed** as a methodological statement; Proposition R itself remains correct (Section 4). |
| 6. Lemma 2L and its stop rule | Lemma 2L is correctly stated as open and the [N] argument that it is not a corollary is correct. **The stop rule is defective**: it can be met by known tools alone (Section 6.3). |

The second auditor re-derived claims 1 to 4 independently (Section 1.6) and agrees with these verdicts. It changed correction C1 (a wording correction only) and the effect of the result on C24 and U(c) (Section 6.1: unchanged obligations, one barrier removed), and found no error in the worker's mathematics.

No violation of any claim was found in any test (Section 3). The worker's literature statement is consistent with my own search: no robust or exception-tolerant Hanson-Petridis bound and no Wronskian form of it was found (Section 5).

## 1. Theorem W, line by line [P]

### 1.1 Normalizations

Y in F_p, |Y| = n, omega = prod_{y in Y}(t - y), c_{s,y} = y^s/omega'(y), N := d + kappa, rho + kappa = n - 1, f_s = sum_y c_{s,y}(t-y)^N for s < rho, f_rho the same minus (-1)^kappa. Bad shifts of x: N(x) = {y in Y, y != x, (x-y)^d != 1}. Hypotheses: rho, kappa >= 0, rho <= d, d + kappa <= p - 1. Note that d | p - 1 is not assumed and not used; the proof is valid for every integer d >= 1 (I tested such d, Section 3.1). In the Paley case d + kappa <= p - 1 is exactly kappa <= d.

(L): for j <= n - 1, sum_y y^j/omega'(y) is the coefficient of t^{n-1} in the Lagrange interpolant of t^j, so it is 0 for j <= n - 2 and 1 for j = n - 1. Correct.

### 1.2 Lemma 1 (exact degrees)

Expanding (t-y)^N = sum_i binom(N,i)(-y)^i t^{N-i}, the coefficient of t^{N-i} in g_s = sum_y c_{s,y}(t-y)^N is (-1)^i binom(N,i) sum_y y^{s+i}/omega'(y). By (L) it vanishes for s + i <= n - 2 and equals (-1)^{n-1-s} binom(N, n-1-s) at i = n - 1 - s (which is <= N because rho - s <= d). Since N <= p - 1 the binomial coefficient is a unit mod p. So deg f_s = N - (n-1-s) = d - rho + s. For s = rho the degree is d >= 1, and subtracting a constant does not change it. Confirmed. This is the only place where d is compared with the characteristic in the degree count; the comparison is genuinely needed (Section 3.2).

### 1.3 Lemma 2 (jets in the span of the bad shifts)

For k < m_x = kappa + tau_x: g_s^{(k)}(x) = (N)_k sum_y c_{s,y}(x-y)^{N-k}; the term y = x vanishes since N - k >= d >= 1. For y != x, (x-y)^{N-k} = (x-y)^{kappa-k} + ((x-y)^d - 1)(x-y)^{kappa-k}, kappa - k >= 0. The first part summed over y != x equals the sum over all of Y (if x in Y then k < kappa so the y = x term is 0^{kappa-k} = 0), and y^s (x-y)^{kappa-k} has degree s + kappa - k <= n - 1 in y with equality iff (s,k) = (rho,0), leading coefficient (-1)^kappa. By (L) that part is (-1)^kappa at (rho,0) and 0 otherwise, and the constant in f_rho cancels it. The congruence f_s = sum_{y in N(x)} c_{s,y} e_{x,y} mod (t-x)^{m_x} follows because the derivatives of order k < m_x agree and k <= kappa <= p - 1 - d < p makes k! invertible. Confirmed. Consequence: the reduction map U -> F_p[t]/(t-x)^{m_x}, U = span(f_0..f_rho), has image inside the span of the classes of e_{x,y}, y in N(x), so its rank is at most delta_x. I also checked this rank bound directly (exact ranks over F_p) at all 3,942 points of the 409 instances (Section 3.1).

Cross-check with the record: an element sum_s a_s f_s in the kernel has shift coefficients b_y = sum_s a_s c_{s,y} with sum_y b_y y^i = 0 for i <= kappa - 1, i.e. it is a Hanson-Petridis polynomial of multiplicity kappa with b_y = 0 on N(x). This is exactly what R326 Lemma 4 forces, so Lemma 2 is consistent with it: no single member vanishes at x unless its bad coefficients vanish, but a (rho + 1 - delta_x)-dimensional subfamily does.

### 1.4 Lemmas 3 and 4, and the characteristic

- Lemma 3: ord_x g^{(j)} >= ord_x g - j holds in every characteristic (it can only be larger in characteristic p, which is harmless for a lower bound); each term of the Leibniz expansion has order >= sum_i ord_x g_i - rho(rho+1)/2. Correct. The usual characteristic-p failure of Wronskians is that linearly independent polynomials can have W = 0 (for example 1 and t^p); this lemma does not assert any non-vanishing, so it is unaffected.
- Lemma 4: the filtration U_j = {g : ord_x g >= j} drops by at most one dimension per step (kernel of one coefficient functional), so there are exactly rho + 1 jump indices, the orders o_0 < ... < o_rho; a subspace K whose nonzero elements have order >= m has dim K distinct orders, all >= m. Field-independent and correct.
- Change of basis multiplies the Wronskian by a nonzero constant (multilinear and alternating in the rows). Correct over any field.

### 1.5 Proof of Theorem W (Section 4.5)

- Step 1 (W != 0, deg W). Each Leibniz term prod_s f_s^{(sigma(s))} has degree <= sum_s e_s - rho(rho+1)/2 with top coefficient prod_s lc(f_s)(e_s)_{sigma(s)}. The top coefficient of W is prod lc(f_s) det((e_s)_j). As (e)_j is monic of degree j in e, the determinant is the Vandermonde product prod_{s<s'}(e_{s'} - e_s) = prod_{s<s'}(s' - s) over Z, whose prime factors are <= rho <= d < p. So it is a unit mod p and W != 0, deg W = sum_s e_s - rho(rho+1)/2 = (rho+1)(d-rho). Correct. This is the step that replaces the non-vanishing problem NV of R327: the non-vanishing comes from the distinct degrees, which come from Lemma 1.
- Step 2. dim ker >= rho + 1 - delta_x, so at least r_x orders are >= m_x; since the orders are distinct integers, o_i >= i and the top r = r_x orders are >= m_x, m_x + 1, ..., m_x + r - 1. Lemma 3 on the adapted basis gives ord_x W >= sum_{i<=rho-r} i + sum_{j<r}(m_x + j) - rho(rho+1)/2 = r(m_x - rho - 1 + r) (identity e(e-1)/2 + r(r-1)/2 - (e+r)(e+r-1)/2 = -er with e = rho + 1 - r, checked). With ord >= 0 this is r_x max(0, m_x - rho - 1 + r_x). Correct.
- Step 3. A nonzero polynomial of degree D has at most D roots counted with multiplicity over any field. Correct.

**Verdict on Theorem W: proved.** I found no gap. The worked instance (p = 17, A = {0..4}, rho = 1: 2+2+6+2+2 = 14 = 2 x 7) is correct.

### 1.6 Second auditor: independent re-check of the central step [P]

I re-derived the following from the worker's text alone, before reading Sections 1.1 to 1.5 above, and agree with them.

- **Lemma 1.** The coefficient of t^{N-i} in g_s is (-1)^i binom(N,i) sum_y y^{s+i}/omega'(y), N = d + kappa. For s + i <= n - 2 it vanishes by (L), at s + i = n - 1 it is (-1)^i binom(N,i), and for s + i >= n it is a complete homogeneous symmetric function of Y (not needed). Since 0 <= i = n - 1 - s <= N <= p - 1, binom(N,i) is a ratio of products of integers in [1, p - 1], a unit mod p. So deg f_s = N - (n - 1 - s) = d - rho + s exactly. This is the only place where the size of d against the characteristic enters the degrees, and over F_{r^2} it is precisely what fails (N > r; replayed in Section 3.2). The constant subtracted from f_rho does not touch the top coefficient because d >= 1.
- **Lemma 2.** For k < m_x one has k <= kappa (if x is not in Y, k <= kappa = m_x - 1; if x is in Y, k <= kappa - 1). The y = x term vanishes because N - k >= d >= 1; for x in Y the extended sum over all of Y picks up 0^{kappa-k} = 0 since then k < kappa. The polynomial y^s (x - y)^{kappa-k} has degree s + kappa - k <= n - 1, with equality only at (s,k) = (rho,0), so by (L) the good part is (-1)^kappa delta_{(s,k),(rho,0)}, cancelled by the constant. The passage from equal derivatives to congruence mod (t - x)^{m_x} needs k! invertible for k < m_x <= kappa + 1 <= p - d, true. Image of U in F_p[t]/(t - x)^{m_x} lies in a delta_x-dimensional span. Agreed.
- **Lemmas 3 and 4 in characteristic p.** ord_x g^{(j)} >= ord_x g - j holds over every field (in characteristic p the order can only be larger, e.g. D (t - x)^p = 0); the product of the factors has order at least the sum, also when some ord_x g_i - sigma(i) is negative. Lemma 4 is linear algebra on a filtration with one-dimensional steps. Neither lemma asserts non-vanishing, which is the step where Wronskians genuinely fail in characteristic p (1 and t^p are independent with zero Wronskian). Agreed.
- **Non-vanishing (Step 1).** The coefficient of t^{e_s - j} in f_s^{(j)} is lc(f_s)(e_s)_j over any ring (and (e_s)_j = 0 as an integer when j > e_s, matching f_s^{(j)} = 0 when j > e_s). The top coefficient of W is prod_s lc(f_s) det((e_s)_j), and det((e_s)_j) = prod_{s<s'}(e_{s'} - e_s) = prod_{k=1}^{rho} k! over Z, whose prime factors are at most rho <= d < p. So W != 0 precisely because the degrees are distinct and the exponents stay below p; this is where Lemma 1 pays for the characteristic-p Wronskian problem. Agreed.
- **Order count (Step 2).** The kernel of the reduction has dimension at least r_x and its nonzero elements have order at least m_x; the orders of U at x are rho + 1 distinct integers o_0 < ... < o_rho, so o_i >= i and the top r_x of them are at least m_x, m_x + 1, ..., m_x + r_x - 1. Lemma 3 on an adapted basis gives ord_x W >= r_x(m_x - rho - 1 + r_x) by the identity e(e-1)/2 + r(r-1)/2 - (e+r)(e+r-1)/2 = -er. Agreed.
- **Corollaries.** I re-derived Corollary M (both the family inequality and the closed form, including (n' - (rho+2)/2)^2 <= d + d/rho + rho^2/4 and the bound d + d^{3/4} + (d^{1/4}+1)^2/4 = (sqrt d + (d^{1/4}+1)/2)^2 - sqrt d), Corollary R (Jensen on g(r) = r(c + r), the identity (gamma - eps)(1 - gamma - eps) = gamma - 2 gamma^2, the degenerate case n < 2R) and Corollary RNC (Lemma A, B <= 2/theta_0 + sqrt(d/theta_0) < sqrt(2d) + 4 <= d for d >= 8, theta_0 > 1/2 iff eps_0 < (2 - sqrt 3)/4). All correct. The hypotheses match M1 (R327 Section 0: |N(a)| <= 1 for all a, all large p = 1 mod 4) and RNC (R326 Section 0: E(A) <= eps_0 n^2 with E the number of bad ordered pairs) exactly.

I found nothing to change in Sections 1.1 to 2.2.

## 2. The corollaries [P]

### 2.1 Corollary M

With delta_b <= 1, a point with delta_b = 1 contributes rho(kappa - 1), a point with delta_b = 0 contributes (rho+1)kappa >= rho(kappa-1); kappa = n - 1 - rho >= 1 for rho <= n - 2. So n rho(n - 2 - rho) <= (rho+1)(d - rho). Closed form: with n' = floor(B) + 1, B = sqrt(d) + d^{1/4} + 2, rho = ceil(d^{1/4}): admissibility (rho <= n' - 2, kappa <= sqrt(d) + 2 <= d for d >= 6) checked; completing the square gives (n' - (rho+2)/2)^2 <= d + d/rho + rho^2/4 < (sqrt d + (d^{1/4}+1)/2)^2 - sqrt d, whence n' < B. Every algebraic step checked; the strict inequality uses rho < d^{1/4} + 1. Subsets of an M1 set are M1 sets, so passing to n' is legitimate. The statement is M1 exactly as in `research/claude-matching-near-clique-327.md` Section 0 (|N(a)| <= 1 for all a, n <= (1 - c_0) sqrt p), for every c_0 < 1 - 1/sqrt 2, since sqrt(d) + d^{1/4} + 2 = sqrt(p/2) + O(p^{1/4}). [N] The closed form dominates the family bound at every prime p = 1 mod 4, 13 <= p <= 20000 (script `tables`).

### 2.2 Corollary R and Corollary RNC

Corollary R: R = max(1, ceil(gamma n)), rho = R - 1, kappa = n - R <= d (needs n <= d + 1). The degenerate case n < 2R gives n^2(1 - 2 gamma) < 2n. Otherwise c = n - 2R >= 0, g(r) = r(c + r) is convex and increasing on r >= 0, r_b >= R - delta_b, so Jensen gives LHS >= n g(rbar) with rbar >= R - eps n >= 0 (R >= gamma n >= eps n because gamma >= eps for eps <= 1/2). Then n(R - eps n)(n - R - eps n) <= R(d - R + 1) <= R d; the bounds a >= 1 - eps/gamma, b >= n(1 - gamma - eps) - 1 and the identity (1 - eps/gamma)(1 - gamma - eps) = 1 - 2 gamma are correct (I expanded (gamma - eps)(1 - gamma - eps) = gamma - gamma^2 - eps(1 - eps) = gamma - 2 gamma^2). Result n^2(1 - 2 gamma) <= d + n, stated as d + 2n to absorb the degenerate case. Correct.

Corollary RNC: Lemma A (random n'-subset) is correct; B = (1 + sqrt(1 + theta_0 d))/theta_0 <= sqrt(2d) + 4 <= d for d >= 8 (p >= 17); monotonicity of eps -> sqrt(eps(1 - eps)) on [0, 1/2] used correctly; theta_0 > 1/2 iff eps_0(1 - eps_0) < 1/16 iff eps_0 < (2 - sqrt 3)/4 = 0.066987. This is RNC exactly as in `research/claude-robust-near-clique-326.md` Section 0 (E(A) <= eps_0 n^2 implies n <= (1 - c_0) sqrt p), for every such eps_0 with c_0 < 1 - 1/sqrt(2 theta_0). The constants in the Section 4.7 table (0.7306, 0.7901, 0.8333, 0.9068, 0.9415, 0.9759) are reproduced (script `tables`).

### 2.3 Corollary S: two corrections of wording

The algebra (S + n = n^2(1 - 2 eps), (1 - 2 eps)^2 = 1 - 4 gamma^2 = u(2 - u), u <= D/n^2) is correct. Corrections:

- **C1.** [changed by the second auditor] The exact inequality S(A) + n <= sqrt(D(2n^2 - D)) is proved under n <= d + 1, S(A) >= 0 and D = d + 2n <= n^2, that is n >= 1 + sqrt(d + 1). The prose "every set with n >= sqrt(p/2)" should name these hypotheses. The asymptotic form S(A) <= n sqrt(p)(sqrt(1 - p/(4n^2)) + o(1)) is nevertheless true for every n >= sqrt(p/2), uniformly: for sqrt(p/2) <= n < 1 + sqrt(d + 1) the trivial bound S(A) <= n(n - 1) <= n sqrt(p/2) + n gives it with o(1) = 1/sqrt p, for n > d + 1 the second-moment bound S(A) <= sqrt(p)(n - n^2/p) does, and S(A) < 0 is trivial. (The first auditor wrote that the stated inequality is "not proved" in the range sqrt(p/2) <= n < 1 + sqrt(d+1); that is right for the exact display and wrong for the o(1) form, so C1 is a wording correction only.)
- **C2.** The improvement factor sqrt(1 - p/(4n^2)) tends to 1 for n much larger than sqrt p. "A constant-factor improvement of the second-moment bound" holds only uniformly for n <= K sqrt p with constant depending on K, which is how Section 4.7 states the Rayleigh-quotient form; the Section 1 and Verdict wording should carry the same restriction.

Neither correction affects Theorem W, M1 or RNC.

## 3. Numerical tests [N]

All scripts use `.venv/bin/python`; integer or exact finite-field arithmetic except where a float is used only to steer a search (every final set is tested exactly).

| Script | SHA-256 | Content | Result |
|---|---|---|---|
| research/paley-341-audit-stepanov-orders.py | d8828d6d... (Section 3.4) | own construction of f_s and W (python-flint), orders via W(t+x), jet ranks | 409 instances, 3,942 points: all degrees, W != 0, deg W, orders >= Step 2 bound, jet rank <= delta_x, inequality: all pass |
| research/paley-341-audit-stepanov-exhaustive.py | 2ff1fe60... (Section 3.4) | every subset of F_p containing {0,1} (all sets with a good pair up to affine equivalence) and all sets with no good pair; all admissible rho; Corollaries R and M | p = 5, 13, 17, 29: 0 violations (p = 29: 2^27 sets, 1,732,449,720 instances of (W), replayed by the second auditor in 156 s) |
| research/paley-341-audit-stepanov-climb.py | da6bcc6f... (Section 3.4) | first auditor's annealing toward violations of (W), Corollary M, Corollary R; exact clique numbers p <= 200 | run by the second auditor at 1.5 s per search: 0 violations (Section 3.3) |
| research/paley-341-audit-stepanov-search.py | 7c174de9... (Section 3.4) | second auditor: exact clique numbers p <= 400 with (W) slack on the clique and the clique plus one point; incremental annealing toward violations of (W), Corollary M, Corollary R, RNC at eps_0 = 0.05 | 0 violations (Section 3.3) |
| research/paley-341-audit-stepanov-square.py | 1a538418... (Section 3.4) | q = 25, 49, 121 controls | (Section 3.2) |
| research/paley-341-audit-stepanov-tables.py | 3731fe5a... (Section 3.4) | tables of Sections 4.6 and 4.7, closed form vs family bound | all reproduced |

### 3.1 Orders and degrees (the proof, not only the statement)

Instance classes (seed 341001): Paley random sets at p = 29 to 149 (172 instances); greedy near-cliques at p = 101 to 257, n = 8, 11, 14, rho = 0..4 (75); sets with bad degree <= 1 found by search at p = 101, 149, 197, 241 (20); bipartite X != Y with points outside Y (57); general exponents d, including d not dividing p - 1, at p = 31 to 97 (79); the full neighbourhood of a point (6, equality in all). In every instance deg f_s = d - rho + s, W != 0 with deg W = (rho+1)(d-rho), ord_x W >= r_x max(0, m_x - rho - 1 + r_x) at every point, and the rank of the jets modulo (t-x)^{m_x} is at most delta_x. The order bound is attained at 3,786 of the 3,942 points. Replay of the worker checker: 148 rows, "all_ok": true, output SHA-256 fde90e933d5d077d240a14248e78d4c4fcd1dd79c7f55fb419cfe57ae391bff2, identical to the report.

What the worker checker does and does not test: it tests the degrees, deg W and the order bound on 4 genuine and 12 random sets plus bipartite and general-exponent rows, the inequality on all subsets of F_5, F_13, F_17, greedy sets and the tables. It does not test the jet-rank statement of Lemma 2 directly, does not test exponents d not dividing p - 1, does not search adversarially, and its square rows test only the vanishing of f_s. My scripts cover these.

### 3.2 Square control (q = 25, 49, 121)

For A = F_r in F_{r^2}, d = (r^2 - 1)/2 > r - 1, so the hypothesis d + kappa <= char - 1 fails for every kappa >= 0: Theorem W does not apply on squares at all. The inequality (W) is false there: at rho = 0 the left side is r(r - 1) = 20, 42, 110 against d = 12, 24, 60. Lemma 1 fails as reported: all f_s vanish identically for (r, rho) = (5, 0), (5, 1), (7, 0..2), (11, 0..2), so W = 0. At (r, rho) = (5, 2) the f_s happen to have the prime-field degrees 10, 11, 12, W has degree 30 and the inequality holds with equality 30 = 30, exactly as the worker says. A random search over subsets of F_25 found a further violation of (W) by a set that is not the subfield (one in 13,486 instances); none in 16,441 instances at q = 49. Every recorded square control (subfield, reversed subfield) violates the hypothesis d + kappa < char, as it must.

### 3.3 Searches and extremal examples [N] (second auditor)

All tests of a claim are exact integer comparisons; floats only steer the annealing. No violation of (W), Corollary M, Corollary R or the eps_0 = 0.05 case of Corollary RNC was found anywhere. This is finite evidence only.

**Exact clique numbers** (script `search`, part `clique`, bitset branch and bound with the edge {0,1} fixed, deterministic). For all 37 primes p = 1 mod 4 with 5 <= p <= 397: omega(P_p) = 2, 3, 3, 4, 4, 5, 5, 5, 5, 5, 6, 5, 6, 7, 7, 7, 7, 8, 7, 7, 8, 9, 7, 7, 7, 8, 8, 7, 8, 8, 9, 9, 9, 9, 8, 9, 9 (p = 5, 13, 17, ..., 397), in agreement with the first auditor's script `climb` for the 21 primes p <= 200. omega(omega - 1) <= d holds throughout, with equality (zero slack of (W) at rho = 0) exactly at p = 5, 13, 41. On every maximum clique the minimum over rho of the slack of (W) equals the rho = 0 slack, d - omega(omega - 1). Adding the outside point with fewest bad neighbours (1 or 2 bad edges) never violates (W) or Corollary R; the largest Corollary R ratio n^2(1 - 2 gamma)/(d + 2n) on these sets is 0.537 (p = 173). The extremal examples of Theorem W are therefore the Hanson-Petridis equality cliques and the small configurations of Section 3.1 (worked instance, full neighbourhood of a point); all attain equality and none exceeds it.

**Adversarial searches** (script `search`, 6 s per run, 2 restarts per objective, seed 3410341, primes 61, 101, 149, 197, 257, 313, 353, 401; and the first auditor's `climb` at 1.5 s per run, 3 restarts, primes 61 to 401). Closest approach per objective:

| p | (W): max LHS/RHS found (rho, n) | M1: largest bad-degree <= 1 set found | Corollary M family bound / closed form | R: max n^2(1 - 2 gamma)/(d + 2n) | largest n with E <= 0.05 n^2 found / RNC bound |
|---|---|---|---|---|---|
| 61 | 0.913 (7, 17) | 7 (= M(61)) | 8 / 9.82 | 0.625 (clique) | 5 / 9.28 |
| 101 | 0.864 (10, 23) | 10 (= M(101)) | 10 / 11.73 | 0.571 | 5 / 11.35 |
| 149 | 0.872 (8, 21) | 10 (= M(149)) | 12 / 13.54 | 0.557 | 8 / 13.36 |
| 197 | 0.834 (13, 30) | 10 (= M(197)) | 14 / 15.05 | 0.561 | 9 / 15.07 |
| 257 | 0.830 (16, 36) | 11 | 15 / 16.68 | 0.429 | 9 / 16.94 |
| 313 | 0.771 (16, 37) | 13 | 17 / 18.02 | 0.516 | 11 / 18.50 |
| 353 | 0.801 (15, 36) | 12 | 17 / 18.91 | 0.442 | 11 / 19.53 |
| 401 | 0.803 (19, 43) | 13 | 18 / 19.90 | 0.380 | 11 / 20.69 |

(M(p) is the exhaustive maximum of R327 Section 6, available for p <= 241; the search reaches it at every such prime tested.) Combined with Section 3.1 and the exhaustive runs: the closest approach to a violation of (W) is equality (slack 0), attained on 23,246 of 243,432 instances at p = 17, on 87,168,186 of 1,732,449,720 at p = 29, and by the Hanson-Petridis equality cliques; at p >= 61 the searches stay at or below 0.913 of the right side. Corollary M is attained (bound = M(p)) at p = 5, 17, 37, 101 and the searches never exceed it. Corollary R's ratio never exceeded 0.63 at p >= 61 (all subsets checked exactly at p <= 29). The RNC bound at eps_0 = 0.05 is not approached closely (the best near-cliques found have n between 0.55 sqrt p and 0.66 sqrt p, against bounds of about 1.03 sqrt p at these primes). The searches are heuristic: annealing at a few hundred points cannot certify maxima, and the R and E05 objectives tend to return exact cliques.

**Square controls** (Section 3.2, replayed): the subfield violates (W) at q = 25, 49, 121 for rho = 0, 1 (and rho = 0..2 at q = 49, 121), because the f_s vanish identically; it satisfies the hypothesis-free inequality only at (q, rho) = (25, 2), with equality 30 = 30. Every square control violates the hypothesis d + kappa <= char - 1, so none is a counterexample.

### 3.4 Hashes and replay

Run by the second auditor with `.venv/bin/python -B` on 2026-12-10. Outputs were written to a scratch directory only (this round's file rules allow the report and scripts only); their SHA-256 values are given for comparison.

| Script (SHA-256) | Command | Output SHA-256 | Time | Result |
|---|---|---|---|---|
| paley-341-stepanov-wronskian-check.py (d7ac6a65c411a97de1da7bd25804b9c51dd91e8b6ac6d10db1e90d73e3b3a940), worker | no arguments | fde90e933d5d077d240a14248e78d4c4fcd1dd79c7f55fb419cfe57ae391bff2 (identical to the worker report) | 4 s | 148 rows, all_ok true |
| paley-341-audit-stepanov-orders.py (d8828d6dcb5bd327baeb3c70f3cb28552994a72f987429d7c92f2773340b0817) | no arguments | 29fd4eaac3f71995104805f074e18ec145714b9f4875d51d5be1cf1ce3c77964 | 1 s | 409 instances, 3,942 points, 3,786 tight, all_ok true |
| paley-341-audit-stepanov-exhaustive.py (2ff1fe60c89d06aae06959222900a107b12eec9095387afc01009f3810ab1403) | no arguments (p = 5, 13, 17, 29) | 09e6406f039bafaae8b1dd3870438634b348b05caebf0be3e0d4e19a23aa6a0d | 156 s | 0 violations, all_ok true |
| paley-341-audit-stepanov-square.py (1a538418659ffa6d5cea2bac7557801a99e4d3bff4ca73c83b02251625ba88c8) | no arguments | fbc025a85d1e34bc848e008cbf6eef2c758790cec766abc43db33a7486ddfcc0 | 1 s | as in Section 3.2 |
| paley-341-audit-stepanov-tables.py (3731fe5a25a61a02f8e0d234d152c3dbdcd90b01dd4c1239da622104235637e8) | no arguments | 7aa901bb683ca75943d04d7ad727a93f832c85faa3df9996a59e5d75ea050c3a | under 1 s | all tables reproduced; closed form >= family bound for all p <= 20000 |
| paley-341-audit-stepanov-search.py (7c174de9bfeb8e2e27accd107e2c31a2f7da50065fecb8acedacbd1218a4f988) | `0` (cliques) and `6 61 101 149 197 257 313 353 401` | 5e13247e055764f72fbacdcd3a9db1c07a4e49e62fdc58204892fa6ad39e1439 (cliques, deterministic); fe6bf4d0130bbf067cf2f4010a49c78137a44287170b3df3a16b1d3b5f5afc30 (search) | about 1 min and 9 min | all_ok true in both |
| paley-341-audit-stepanov-climb.py (da6bcc6f93a49071c05f15a7f6e44a44c75ff322f76903dd7617aec3eb1250af) | `1.5` | 6c09a14725f843d60f3d678b11d8425b5770804be7d73d87e0845e22e4cf374a | 132 s | all_ok true |

The annealing runs stop on wall-clock time, so their outputs are not byte-reproducible; the clique part and all other scripts are deterministic. The first auditor's background run of `climb` (default 20 s per search) was killed at the quota stop and left no output; the shorter run above and the new script replace it.

## 4. Consistency with the record's barriers [P]

- **R327 Proposition R and Corollary R1** remain correct: they concern a single polynomial F = sum_a G_a((t-a)^d - 1) whose vanishing at b is certified by the identities R_k(b) = 0; at a matching the order at b equals the order of the partner's coefficient. Theorem W does not ask any one polynomial of that class to vanish on A. The members of U that vanish at x form a subspace depending on x (for a matching, f_s - b'^s f_0 with b' the partner of x, whose coefficient at b' is zero, in agreement with Corollary R1), and the Wronskian, which is of degree rho + 1 in the shift polynomials and not of the form sum G_a((t-a)^d - 1) with identity-certified vanishing, collects all of them. The record already scoped B5 to schemes linear in the character values and said it does not cover products of characters; W lies in the uncovered part. The escape is real and Proposition R is not contradicted.
- **R326 Proposition 2** (black-box use of HP) is not touched: Theorem W is not an application of (HP1) or (HP2) to subsets. **Lemma 4** (HP ansatz tolerates no exception) is consistent with Lemma 2 (Section 1.3). **Lemma 5** (forced vanishing) is a different scheme. **Lemma 3** (span lemma) uses the same prime input N <= p.
- The cost accounting of Section 4.8 is correct: at a point with one bad neighbour, ord W >= rho(kappa - 1) against (rho+1)kappa at a clean point, so the exception costs about a fraction 1/(rho+1) of the zeros.
- The R327 audit's conditional count ("conditional on NV, RNC with c_0 close to 1 - 1/sqrt 2") is now unconditional through a different mechanism; it does not prove NV or UNV and does not need them.
- Square controls: Section 3.2. Extremal examples: Section 3.3.

## 5. Literature

Searches on 2026-12-10 (public pages only, no repository content sent): Stepanov method with Wronskians for Paley cliques; robust or near-clique Hanson-Petridis bounds; restricted sumsets in multiplicative subgroups; several auxiliary polynomials or Wronskians in Stepanov arguments for sumsets. Found: Hanson and Petridis (arXiv:1905.09134), Yip on prime powers (arXiv:2004.01175) and on restricted sumsets (arXiv:2309.10950, Canad. J. Math.), Di Benedetto, Solymosi and White (arXiv:2010.01784 and 2001.06994), Kim, Yip and Yoo (arXiv:2602.20919), Yip and Yoo "Multiplicative subgroups are not restricted sumsets" (arXiv:2607.25711, search-result summary: Stepanov with Lagrange interpolation and Hasse derivatives), a Stepanov paper in arbitrary finite fields (arXiv:2611.28533, title and summary only), and a Stepanov-type argument with a Wronskian for polynomial maps (arXiv:1811.08930, summary only, not about sumsets or cliques), plus the LP bounds paper arXiv:1907.05971. None states a robust, exception-tolerant or Wronskian form of the Hanson-Petridis bound, nor RNC or M1. This is "not found", not "does not exist"; the 2026 papers were seen as summaries only.

Known constructions: no known set at primes contradicts Corollaries M, R or RNC; exact clique numbers (Section 3.3) satisfy n(n-1) <= d; the exhaustive M(p) of R327 never exceed the Corollary M bound (equal at p = 5, 17, 37, 101). Remark 4.9 (restricted sumsets) would imply that the subgroup of order d is not a restricted sumset A +^ A once |A|(|A|-1)/2 >= d forces |A| above sqrt(d) + d^{1/4} + 2, which is in the direction of arXiv:2607.25711 and of Yip's theorem that the squares are not a restricted sumset; no contradiction. Its argument (Theorem W with X = A, Y = -A, delta_x <= 1, tau_x >= 0) is correct as indicated, but it is a by-product and I did not test it separately.

## 6. Effect on the record

### 6.1 Obligations (terms of docs/ROUND_REVIEW.md)

If an acceptance follows this audit:

- **B4 (RNC): removed.** RNC of R326 Section 0 is proved for every eps_0 < (2 - sqrt 3)/4 with c_0 < 1 - 1/sqrt(2 theta_0), by a method outside the R326 barrier class. The barrier statements of B4 stay true as statements about their method class.
- **B5 (M1): removed.** M1 of R327 Section 0 is proved with every c_0 < 1 - 1/sqrt 2 (the general statement, not only perfect matchings).
- **UNV:** no longer needed for M1 (an obligation only as a reduction of M1); it is not proved. Record it as obsolete for M1, not as proved.
- **C25:** not proved here. C25 was recorded as a sufficient (strictly stronger) statement for M1; as a route to M1 it becomes unnecessary. Line B claims it separately.
- **Structured half of C24:** [changed by the second auditor] **unchanged as an obligation; one barrier to it removed.** The C24 row of research/claude-route-status-audit-332.md lists "U(c), or RNC, or an inverse theorem at the core size" as the missing input of the structured half. Read literally this would make RNC sufficient, but R324 contains no such implication: Proposition D is the converse (U(c) implies a robust clique bound), RNC entered the record as "strictly weaker than U" and "a step toward U(c)" (coordination/round-325.json), and step 3 of route (b) in R324 is a rich-ratio bound |{u != 1 : |X cap uX| >= t}| << p/t^{1+delta}, delta > 1/2, for the reflected set produced by the inverse step, not RNC. So the C24 row overstates the role of RNC, and the structured half (S1(K), or U(c)) is still open. What does change: the R324 remark that route (a) is blocked because "no robust bound below sqrt(p)" is known no longer applies (R324 Section 5, item 2, says that if a robust clique bound below sqrt(p) is known, "Proposition D is no barrier and route (a) becomes a realistic proof target"). RNC can replace step 3 of route (b) only if the missing inverse step 2 outputs a near-clique of size above (1 - c_0) sqrt p with bad density below 0.0669; R324 does not say that it does. (The first auditor wrote "weakened" and "route (b) step 3 is available"; I replace that by the statement above. If the coordinator wants an effect label, the accurate one for C24 is `reformulated` or `unchanged`, with the barrier removal recorded under B4.)
- **U(c):** [changed by the second auditor] **unchanged as an obligation; a special case proved.** Corollary S bounds the Rayleigh quotient of the indicator of any set of at most K sqrt(p) points (in particular any subset of D_+) by sqrt(1 - 1/(4K^2)) + o(1). This is exactly the indicator case that Proposition D extracts from U(c), so the necessary condition is now known to hold; U(c) itself is a statement about all vectors on D_+ (and Proposition B needs general laws), and nothing about non-indicator vectors is proved. The indicator bound tends to 1 as K grows, so it does not even give U(c) for indicators of unrestricted size.

What remains between this and (G): U(c) for general (non-indicator) test functions or S1(K) directly (route (b) steps 1 and 2: the inverse step), and the diffuse half of C24 (prime cancellation on D_-). RNC and M1 are barrier inputs, not (G).

### 6.2 Character-sum form and Lemma 2L

Corollary S is a statement about indicators; it does not give the C24 strip dispersion estimate, which is about laws mu and their Fourier transforms g. Lemma 2L is a correctly identified smallest non-flat case. The worker's [N] argument that 2L does not follow from the separate bounds is correct: with |A| = |B|, a = phi, b = -phi, c = sqrt(1 - phi^2) satisfy every listed constraint and the 2 x 2 form has top eigenvalue 1 at theta^2 = (1 - phi)/(1 + phi).

### 6.3 Stop rules

- The worker's own stop rule for this line (no constant below 1 for perfect matchings) is correctly checked against known bounds: second moment sqrt p + 3, black box 1 + sqrt(2p - 1), R327 Theorem A 4 + sqrt(2p - 6). It was not met; the line produced 1/sqrt 2.
- **Correction C3: the stop rule for Lemma 2L can be met by known tools alone.** It asks for "some theta strictly between 0 and 1 and some fixed ratio |B|/|A|" with c_K > 0. For a fixed ratio lambda = |B|/|A| and |A| + |B| <= K sqrt p, Corollary S (or the trivial bound S(A) <= |A|^2 when |A| < 1 + sqrt(d+1)) gives S(A) <= (1 - c) sqrt(p)|A| with c = c(K) > 0; the bilinear bound |S(A,B)| <= sqrt(p |A||B|) and S(B) <= sqrt(p)|B| then give, for 0 < theta <= c/(4 sqrt lambda),
  S(A) + 2 theta S(A,B) + theta^2 S(B) <= sqrt(p)[(1 - c/2)|A| + theta^2 |B|] <= (1 - c/(2(1 + lambda theta^2))) sqrt(p)(|A| + theta^2 |B|).
  So the rule is met at every small theta by perturbation from theta = 0. The same holds near theta = 1 by perturbation from A union B only if the cross term is controlled, so the genuine difficulty is the middle range. A sound rule: require c_K > 0 at a theta with theta^2 >= (1 - phi)/(1 + phi) for the ratio 1 (where the separate bounds allow the value 1, as in the worker's own example), or uniformly in theta in [0,1], as Lemma 2L itself states.

## 7. Line B, for comparison only (not audited)

[Rewritten by the second auditor after line B's second audit, research/claude-second-audit-direction-theorems-341.md, confirmed line B's claims 1 to 5.] Line B (`research/gpt-direction-theorems-341.md`) works with a (k+1)-column minor of high coefficients of Redei remainders of (X^p - X) X^i modulo prod_{a,b in A}(X - a + Y b): its rank at Y = 0 is full by a Redei-Szonyi argument (the prime-specific step: a polynomial of degree below p with zero derivative is constant), so one determinant in Y of controlled degree vanishes at directions with rank deficiency, and the deficiencies are counted as zeros. As confirmed by its second audit: C25 for p > 1709, M1 with c_0 = 0.01, and RNC with eps_0 = 1/40, c_0 = 1/100 for p >= 2700. Its second auditor's sharpening (1') gives RNC for every eps < (2 - sqrt 3)/4 with constant c(eps) = (2 - 4 sqrt(eps(1 - eps)))^{-1/2}, and M1 with every c_0 < 1 - 1/sqrt 2.

Comparison. (i) Architecture: both lines take one determinant of rho + 1 (resp. k + 1) auxiliary objects, prove it is nonzero through a degree statement that needs exponents below the characteristic, and count the rank deficiency at each point (resp. direction) as order of vanishing; both reduce to Hanson-Petridis (resp. Di Benedetto, Solymosi and White) at rho = 0 (k = 0). They act on different objects (Stepanov shift polynomials (t - a)^{d+kappa} in one variable, versus Redei polynomials of A x A over directions) and neither uses the other. (ii) Constants: line A's RNC constant 1/sqrt(2 theta_0) = (2 - 4 sqrt(eps(1 - eps)))^{-1/2} is identical to the constant of line B's sharpened form (1'), with the same threshold (2 - sqrt 3)/4; line A obtains it directly from the worker's statement with explicit range p >= 17, and M1 as n <= sqrt(d) + d^{1/4} + 2 for p >= 13. Line B as reported (without the auditor's sharpening) gives the weaker c_0 = 0.01. (iii) Strength in kind: line B's C25 (capped direction multiplicities for every set, no character hypothesis) and its positive-density sign statement are not implied by line A. Line A's Theorem W is a family of inequalities for any exponent d with weights r_b depending on the bad degree of each point, and gives the bipartite and restricted-sumset forms of Remark 4.9; it does not give C25. So for RNC and M1 the two lines give the same asymptotic constants (line A with simpler explicit ranges and with no dependence on a sharpening introduced in an audit), and line B is the stronger result for C25. Two independent proofs of RNC and M1 now exist, by different polynomials; this is the strongest evidence the round provides that the statements are right.

## 8. Judgment

Written by the second auditor, last, after Sections 1.6, 3.3 and 3.4.

**Verdict per claim.**

| Claim | Verdict |
|---|---|
| 1. Theorem W | **Confirmed.** Proved as stated, for every d >= 1 and every rho, under rho + kappa = n - 1, rho <= d, d + kappa <= p - 1. |
| 2. Lemma 1, Lemma 2, Lemmas 3 and 4, Section 4.5 with W != 0 | **Confirmed.** Lemma 1 is the prime-specific step and fails at q = r^2 exactly as claimed; the characteristic-p dangers of Wronskians (non-vanishing; orders and factorials at p) are each avoided by the hypotheses (distinct degrees below p, k <= kappa < p - d, rho < p). |
| 3. Corollary M (M1) | **Confirmed.** n <= sqrt(d) + d^{1/4} + 2 for p >= 13; M1 for every c_0 < 1 - 1/sqrt 2. |
| 4. Corollary R, RNC, Corollary S | **Confirmed with wording corrections** (C1, C2 of Section 2.3). RNC for every eps_0 < (2 - sqrt 3)/4 = 0.0670 with c_0 < 1 - 1/sqrt(2 theta_0), p >= 17. |
| 5. Section 4.8 (escape from R327 Proposition R) | **Confirmed.** Proposition R and Corollary R1 remain correct for their class; W is of degree rho + 1 in the shift polynomials and outside it. NV, UNV and GS are not proved and not needed. |
| 6. Lemma 2L and its stop rule | Lemma 2L correctly stated as open; **the stop rule is defective** (C3, Section 6.3): it is met by known tools at small theta. |

**Substantive corrections (all of them).**

- C1 (Corollary S, wording): the exact display needs n >= 1 + sqrt(d + 1), n <= d + 1, S(A) >= 0; the o(1) form holds for all n >= sqrt(p/2). [Second auditor: the first auditor's "not proved" in the gap range is replaced by "true by the trivial bound".]
- C2 (Corollary S, wording): "constant-factor improvement" only uniformly for n <= K sqrt p.
- C3 (Lemma 2L stop rule): replace by c_K > 0 at a theta with theta^2 >= (1 - phi)/(1 + phi) at ratio 1, or uniformly in theta.
- C4 [second auditor] (effect on the record, against the worker's Section 8 and the first auditor's Section 6.1): RNC does not discharge the structured half of C24, and R324 route (b) step 3 is a rich-ratio bound, not RNC; the C24 row of research/claude-route-status-audit-332.md overstates RNC as a sufficient input. What RNC removes is the R324 Proposition D barrier to route (a).
- No correction to Theorem W, its lemmas, or Corollaries M, R, RNC.

**Numerical evidence (finite only).** Worker checker replayed byte-identically (output fde90e93...). Polynomial-level checks of every proof step: 409 instances, 3,942 points, 0 failures. (W) on all subsets up to affine equivalence at p = 5, 13, 17, 29 (1.73 x 10^9 instances at p = 29): 0 violations, equality frequent. Exact omega(P_p) for all 37 primes p = 1 mod 4 up to 397, with equality in Hanson-Petridis only at p = 5, 13, 41. Adversarial annealing at 8 primes up to 401: best (W) ratio 0.913, M1 sets reach the exhaustive M(p) and never exceed the Corollary M bound, Corollary R ratio at most 0.63. Square controls fail as they must, through the hypothesis d + kappa < char.

**Effect on the record (subject to acceptance).**

- **B4 (RNC): removed.** RNC of R326 Section 0 is proved (eps_0 < 0.0670).
- **B5 (M1): removed.** M1 of R327 Section 0 is proved with every c_0 < 1 - 1/sqrt 2.
- **UNV:** no longer needed for M1; not proved. **C25:** not touched by line A (strictly stronger than M1; proved by line B).
- **U(c):** unchanged as an obligation; its indicator case for supports of size at most K sqrt p, the necessary condition extracted by R324 Proposition D, is proved.
- **C24:** structured half unchanged as an obligation (C4); the barrier "no robust clique bound below sqrt p is known" that R324 put on route (a) is gone. Diffuse half unchanged.
- **(G), limsup theta_+/sqrt p < 1: open.** What remains is unchanged in kind: the structured half through U(c) for general vectors on D_+ or S1(K) directly (in route (b), the inverse step 2, and a step 3 in whatever form step 2 makes necessary), and the diffuse half of C24 (prime cancellation on D_-). Corollary S and Lemma 2L are the first steps from indicators toward general test functions; neither bears on the diffuse half.

**Line A against line B.** Line B's claims 1 to 5 are confirmed by its second audit. The two lines are independent proofs of RNC and M1 by the same architecture (one determinant of several auxiliary polynomials, non-vanishing from degrees below the characteristic, rank deficiency counted as order of vanishing) on different objects. Line A gives the sharp constants (1/sqrt 2 for M1; (2 - 4 sqrt(eps(1 - eps)))^{-1/2} for RNC) directly in the worker's statement with explicit small ranges; line B reaches the same constants only through its second auditor's sharpening (1'), and as reported gives c_0 = 0.01. Line B alone proves C25 and the positive-density sign statement. For B4 and B5 either line suffices; having both is strong evidence that the results are right.

**Judgment.** I looked for an error on the assumption that there was one and found none. Theorem W is a correct and short argument: Lagrange moments give exact distinct degrees below p (the prime input, false at squares), distinct degrees make the Wronskian nonzero in characteristic p, and the jet-space dimension count of Lemma 2 converts each exceptional pair into the loss of one row of the determinant instead of the full multiplicity. Corollaries M, R and RNC follow by elementary and correct steps and match the recorded statements M1 and RNC exactly. I recommend acceptance of claims 1 to 5 with corrections C1 and C2, replacement of the Lemma 2L stop rule (C3), and recording the effect on C24 and U(c) as in C4 rather than as the worker's Section 8 and the first auditor's draft suggested. This is an agent audit, not a human acceptance or a mathematical certification; the literature check is "not found", not "does not exist".
