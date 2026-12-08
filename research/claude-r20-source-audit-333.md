# R333: source audit of R20 (research/parallel-rectangle-20.md)

Auditor: a fresh Claude Opus subagent, R333 call r20-source-audit-333. I did not write R20. This is an agent audit. It is not human acceptance and not mathematical certification.

Audited bytes: research/parallel-rectangle-20.md, SHA-256 5a2bab72af7de9f1b9abdae5091172ce1375f93e6a3a7480633ea142a612d333 (the same bytes bound by research/round-322-acceptance.json).

Checker: research/paley-333-r20-source-audit-check.py (SHA-256 2f4afac84fc892691c940a115822f00f3fbaba2c8f50c0f1bd11f1c6eacef601), saved output research/paley-333-r20-source-audit-check.jsonl (SHA-256 d9bd0ff2b4801adcaded7d0cdc2fd314813a8c2d6be7d4a0e49edc53f254f2dd, 164 lines). Replay:

    .venv/bin/python -B research/paley-333-r20-source-audit-check.py | cmp - research/paley-333-r20-source-audit-check.jsonl

Read for this audit: AGENTS.md, docs/WORKFLOW.md, the exported mission and brief, R20 in full, research/claude-route-select-328.md section 3.2, research/claude-independent-audit-route-select-328.md section 2, the R322 report and audit where they cite R20, research/round-322-acceptance.json, research/claude-robust-near-clique-326.md sections 0 and 7 (definitions of RNC and M1), and coordination/drafts/round-309-near-clique-literature.md (Proposition N). Sources read at source: Xi, arXiv:1809.04286v1, and Macourt-Shkredov-Shparlinski (MSS), arXiv:1701.06192v2 (details in section 1).

## 0. Verdict

**Supported.** R20 displays (1) and (3) to (7), and the section 3 argument through (8) and (9), are correct as stated. Each cited theorem says what R20 uses, and R20 meets its hypotheses. I found no failing step. I found two cosmetic imprecisions (section 6) and one remark on the proof inside one source (section 1.1). None of these affects a display.

Consequences (section 5):

- R322's use of R20 section 3, X1, X2, the positive-density coset statement and the Proposition N slice are all **proved from the three cited published results**, read at source, with no project hypothesis left. Each is qualitative: no numerical constant is proved.
- X1 can be made explicit cheaply: M(C) = ceil(16 C^2) for p >= 10^8 C^4, C >= 1. This uses Xi's Theorem 1.3 and avoids Theorem 1.1.
- X2's M cannot be made explicit from the sources. MSS states Mit'kin's bound with an unspecified implied constant K. I give M as an explicit function of K: even K <= 4 gives M about 2.7 * 10^10, so the X2 bound improves on sqrt(p) + 5 only by a negligible fraction.

Unchanged: M1 for general perfect matchings, RNC, U(c), and every other open item in research/round-332-acceptance.json. All the restricted results above carry a coset or subgroup hypothesis.

## 1. The cited theorems, read at source

Method: WebFetch could not read either PDF. I saved the arXiv PDF bytes it returned and extracted the text streams with a small zlib script in the scratchpad. Greek letters and some relation symbols are lost in that extraction. Where a symbol was lost, I took its meaning from how the source uses it, and I say so below. I restate the statements in my own notation.

### 1.1 Xi, "Equidistributions of Jacobi sums", arXiv:1809.04286v1

- **Setting.** G(lambda) is the set of all multiplicative characters of F_q except 1 and conj(lambda). So for lambda = chi quadratic it excludes 1 and chi, and has q - 3 elements.
- **Hypergeometric sum** (Katz). For tuples chi = (chi_1..chi_m) and rho = (rho_1..rho_n):

      H(t; chi, rho; q) = (-1)^{m+n-1} q^{-(m+n-1)/2} * sum over x in (F*)^m, y in (F*)^n with N(x) = t N(y) of chi(x) conj(rho)(y) psi(T(x) - T(y)),

  where N is the product of the coordinates and T their sum.
- **Lemma 2.2** (Katz, Theorem 8.4.2 of Katz's 1990 book). If chi and rho are disjoint (chi_i != rho_j for all i, j), there is a geometrically irreducible middle-extension sheaf on A^1 whose trace function is t -> H(t). It is pointwise pure of weight 0 and of rank max{m, n}. It is lisse on G_m if m != n, and lisse on G_m minus {1}, of rank m, if m = n. At a lisse point t, purity of weight 0 and rank m give |H(t)| <= m.
- **Theorem 1.1.** Let lambda be nontrivial. Uniformly for intervals I in ]-pi, pi]:

      #{chi in G(lambda) : arg J(chi, lambda) in I} / (q - 3) = |I|/(2 pi) + O(q^{-1/4}).

  Xi proves 1.1 and 1.2 by the same argument. Theorem 1.2 states that its implied constant is absolute, with error O(3^s q^{-1/(2(s+1))}), which is q^{-1/4} at s = 1.
- **Theorem 1.3** (used in section 5.1 below). For nontrivial disjoint tuples lambda, mu and exponent vectors with alpha = |alpha|_1, beta = |beta|_1:

      |sum over chi in G(lambda, mu) of prod J(chi, lambda_i)^{alpha_i} prod conj J(chi, mu_j)^{beta_j}| <= 3 (alpha + beta) q^{(alpha+beta+1)/2}.

  s = 0 (no mu) is allowed by Xi's notation M_alpha(lambda).

**Remark on Xi's own proof (not a defect of R20).** In proving Theorem 1.3, Xi applies Lemma 2.2 at t = 1 with m = n. That point is outside the lisse locus stated in the lemma. The bound |H(1)| <= rank still holds by the standard fact that a middle extension's stalk at a non-lisse point has dimension at most the generic rank and weights at most 0 (Deligne, Weil II). I did not check that fact in Katz's book. It concerns the proofs of Xi's Theorems 1.1 and 1.3, which R20 cites as stated. R20's own use of Lemma 2.2 in (2) is at t = x != 1, which is in the lisse locus.

### 1.2 MSS, "Multiplicative energy of shifted subgroups and bounds on exponential sums with trinomials in finite fields", arXiv:1701.06192v2

**Lemma 2.1** (attributed to Mit'kin, Theorem 2, extending Heath-Brown-Konyagin, Lemma 5).

- Hypotheses: G and H are subgroups of F_p^*, and M_G, M_H are complete sets of coset representatives. Theta is an arbitrary subset of M_G x M_H with

      |Theta| <= min{ |G| |H|, p^3 / (|G|^2 |H|^2) }.

- Conclusion:

      sum over (u, v) in Theta of #{(x, y) in G x H : u x + v y = 1} << (|G| |H| |Theta|^2)^{1/3}.

- The implied constant is not specified.
- The relation symbol before "min" is lost in extraction. I read it as <= from MSS's own application in section 2.3, conditions (2.9) |G|^4 |Xi_tau| <= p^3 and (2.10) |Xi_tau| <= |G|^2, where (2.10) is checked as an upper bound.

With G = H = B this is exactly R20's form: sum of N(D, E) << (b |Theta|)^{2/3} for |Theta| <= min(b^2, p^3/b^4). I did not read Mit'kin's original paper. The brief asks for the statement as given in MSS.

## 2. R20 section 1: display (1) and (2)

Setting. p = 1 mod 4 is prime, Q is the set of squares, G = hat Q, n = (p-1)/2, s(x) = chi(1-x), k(j) = p^{-1/2} sum over x in Q of s(x) j(x), and P_{M,rho}(u) = ((1 + rho u)/2)^M.

**Jacobi lift.** For j != 0 with lifts eta and eta chi:

    sum over x in Q of s(x) j(x) = (1/2)(J(eta, chi) + J(eta chi, chi)).

From J = tau tau / tau with tau(chi) = sqrt(p) (p = 1 mod 4), I get J(eta chi, chi) = conj J(eta, chi). So k(j) = Re z_eta with |z_eta| = 1, and |k| <= 1. For j = 0, k = -1/sqrt(p). **Checked by hand and numerically** (rows s1_lift: deviations below 1e-9 at six primes up to 100049).

**Binomial expansion.** For |z| = 1, (1 + rho Re z)/2 = (1 + rho z)(1 + rho conj z)/4 = rho z^{-1} (1 + rho z)^2 / 4. Hence

    P_{M,rho}(Re z) = 4^{-M} sum over l of binom(2M, M+l) rho^l z^l.

The coefficients are nonnegative and sum to 1. **Checked.**

**(2).** Fix x != 1. Extend z_eta to eta = 1 and eta = chi by tau(eta) conj(tau(eta chi))/p. This equals J/sqrt(p) times the unit tau(chi)/sqrt(p) = 1, and has modulus p^{-1/2} at the two omitted characters. Then, summing over all eta:

    (1/(p-1)) sum over eta of z_eta^l conj(eta(x)) = p^{-l} * sum over u in (F*)^l, v in (F*)^l with prod u = x prod v of chi(prod v) psi(sum u - sum v).

- This is Katz's sum with t = x, first list l trivial characters, second list l copies of chi.
- The lists are disjoint, since chi != 1.
- With m = n = l and t = x != 1, the point is lisse. So the inner sum has modulus at most l p^{(2l-1)/2}, and the full moment at most l p^{-1/2}.
- Removing the two omitted characters costs at most 2/(p-1).
- Negative l: conjugation turns x into x^{-1}, which is also != 1.
- l = 0: the sum over eta != 1, chi of conj eta(x) equals -1 - chi(x), so it is at most 2/(p-1).

**(2) checked**, including the parameter change from 1 to x and the disjointness. Finite rows s1_display2: the largest ratio to l p^{-1/2} + 2/(p-1) over 1 <= l <= 64 and all x != 1 is 0.85 to 0.995 at p from 101 to 100049. The ratio approaches 1, so the rank bound is nearly sharp at small l.

**(1), off-identity bound.** For x in Q with x != 1, the term j = 0 contributes at most 1/n = 2/(p-1). The other j give

    (1/(p-1)) sum over eta != 1, chi of sum over l of c_l rho^l z_eta^l conj(eta(x)).

By (2) and E|l| <= sqrt(Var l) = sqrt(M/2) (l is a centered Binomial(2M, 1/2)), this is at most sqrt(M/(2p)) + 2/(p-1). Total: sqrt(M/(2p)) + 4/(p-1). **Checked.** Rows s1_display1: max |a_M(x)| / bound is at most 0.73 over M = 1, 4, 16, 64, both signs and six primes.

**(1), the bound at x = 1.**

    a_M(1) = P(k_0)/n + (1/(p-1)) * sum over eta in G(chi) of F(arg J(eta, chi)), with F(theta) = P_{M,rho}(cos theta) in [0, 1].

- By layer cake, the average of F over the p - 3 angles is the integral over 0 <= s <= 1 of the proportion of angles in {F > s}.
- Each superlevel set is an arc. For rho = +1 it is centred at 0. For rho = -1 it is centred at pi, which in ]-pi, pi] is a union of two intervals. Theorem 1.1 therefore applies with error at most 2 * O(p^{-1/4}) for each s, uniformly.
- The circle average is the constant term c_0 = 4^{-M} binom(2M, M) <= (pi M)^{-1/2}.
- The normalizations (p-3)/(p-1) and P(k_0)/n cost O(1/p).
- So |a_M(1)| << M^{-1/2} + p^{-1/4} with an absolute constant. **Checked**, with the two-interval remark of section 6(a).

**(1), the L2 bound.** Parseval in counting measure gives ||a_M||_2^2 = n^{-1} sum over j of P_M(k_j)^2. Since P_M^2 = P_{2M}, this equals a_{2M}(1) << M^{-1/2} + p^{-1/4}. So ||a_M||_2 << M^{-1/4} + p^{-1/8}. **Checked**; the Parseval identity holds to below 1e-9 in rows s1_display1.

## 3. R20 section 2: displays (3) to (7)

**Rich cells.** Fix u in F_p^* with u != 1, and put alpha = 1/(1-u), beta = -u/(1-u) = 1 - alpha.

- The equation 1 - x = u(1 - y) with x, y in B is equivalent to alpha x + beta y = 1. Its solutions are (1, 1) and one solution for each point of Y cap uY. So the count is r(u) + 1 = N(alpha B, beta B).
- u -> alpha is a bijection from F_p minus {1} to F_p^*, and u != 0 corresponds to alpha != 1.
- So the values of u in the cell (D, E) correspond to the alpha in D with 1 - alpha in E. There are exactly N(D, E) of them, and the cells hold p - 2 values in total.

**Checked.** Rows s2_subgroup: exact integer checks for 92 subgroups B of F_p^* with sqrt(p)/2 <= b <= 2 sqrt(p), at p = 1009, 2017, 4001, 8009, 16001, 30241 and 65521. The identity was checked for all u when p < 20000, and for about 4300 values of u at the two larger primes. The cell partition was checked for all u.

**(3).** Let Theta_t be the set of cells with N >= t. Then |Theta_t| <= (p-2)/t. MSS's cutoff L = min(b^2, p^3/b^4) is at least min(c^2, C^{-4}) p, so the cutoff is >> p, as R20 claims. Hence for t >= t_0 = 1/min(c^2, C^{-4}), MSS applies to Theta_t:

- t |Theta_t| <= K (b |Theta_t|)^{2/3}, so |Theta_t| <= K^3 b^2/t^3.
- Then #{u : N(u) >= t} = sum over Theta_t of N <= K^3 b^2/t^2 <= K^3 C^2 p/t^2.
- For t < t_0 the trivial bound p <= t_0^2 p/t^2 applies.

**(3) checked**, with a constant depending on c, C and Mit'kin's constant K. Finite rows: L/p >= 0.065 for all 92 subgroups. The empirical ratio of sum N to (b |Theta_t|)^{2/3} over admissible t lies between 1.47 and 1.63. The tail constant max_t t^2 #{r >= t}/p is at most 2.3 (b/sqrt(p))^2. These rows are diagnostics only.

**(4).** Sum by parts from (3):

- sum over r(u) <= R of r^2 <= sum over t <= R of (2t - 1) #{r >= t}, which is << p log(2R);
- sum over r(u) > R of r <= R #{r > R} + sum over t > R of #{r >= t}, which is << p/R.

**Checked.** Scaling Y by v != 0 leaves r unchanged. **Checked.**

**Operator facts.**

- T^2 = I - J/p, using chi(-1) = 1, and ||T|| = 1.
- On Q, setting y = xv gives sum over y in Q of chi(x - y) f(y) = sum over v in Q of s(v) f(xv). So the compression is a multiplicative convolution with multiplier k(j).

**Checked** by hand and densely at p = 101 and 401 (rows s2_dense).

**(5).** Let g be supported in Q cap vY with |g| <= 1, and c_g(u) = sum over y of g(uy) conj g(y). Then

    sum over j of P(k_j) |hat g(j)|^2 = sum over u in Q of a_M(u) c_g(u), with |c_g(u)| <= r(u).

- Take the u = 1 term separately.
- Apply Cauchy-Schwarz to the u with r(u) <= R.
- Use the off-identity bound of (1) on the u with r(u) > R. The extra 4/(p-1) times p/R is O(1/R), which the sqrt(Mp)/R term absorbs.

**(5) checked.** As R20 says, the u = 1 term must be kept separate, since r(1) = |Y| is about b.

**(6).** Divide (5) by ||g||^2 >= c' sqrt(p) and take R = M. This gives

    |a_M(1)| + O_{c,C,c'}( (M^{-1/4} + p^{-1/8}) sqrt(log 2M) + M^{-1/2} ) + O(p^{-1/4}).

Its limsup at fixed M is as displayed. **Checked.** For fixed M the convergence is uniform over all B, v and g in the class.

**(7).** Choose M with limsup below 1/4. Then for p >= p_0(M, c, C, c') the left side of (5) is at most ||g||^2/2, so sum over j of (1 - P(k_j)) |hat g|^2 >= ||g||^2/2. With w = (1 + rho u)/2 in [0, 1], 1 - w^M <= M(1 - w) = M(1 - rho u)/2. Hence <g, (I - rho T) g> >= ||g||^2/M. **Checked**, for both signs with the same constants. The extension to a shifted coset s - aB with s in aB is a rescaling of 1 - B. **Checked.**

## 4. R20 section 3: (8), (9) and the within-set gap

**Anchor.** U is a union of at most r_0 cosets of H, with m ~ m_0. The row deficits average to d_sigma(U), so some anchor i_0 has deficit at most d_sigma.

**The function f.** f = m^{-1} times the sum over j in U of (j - i_0) has |f| <= 1 and ||f||^2 = n/m. Each coset sum is c(x) |H| 1_{H^perp}(x), so f is supported on B = H^perp with n/m <= |B| <= r_0 n/m. Its Rayleigh quotient for I - sigma T equals the anchor deficit. **Checked.**

**(9).** Expanding |f|^2 and using s(1) = 0 consistently with the definition of k gives

    numerator = n/m - sqrt(p)(1 - d_sigma), so the ratio is 1 - (m/m_0)(1 - d_sigma).

**Checked.**

**Reflection.** Let Rf(x) = f(1 - a x) with chi(a) = sigma.

- Substituting w = 1 - a y gives T R = sigma R T (checked densely at p = 101 and 401 for both signs). Since R is a permutation, <Rf, (I - T) Rf> = <f, (I - sigma T) f>.
- The points of supp Rf outside Q are x = 0 (mass |f(1)|^2 = 1) and the x = (1 - y)/a with sigma s(y) = -1. Their mass is (1/2) times the sum over y != 1 of (1 - sigma s(y)) |f(y)|^2, which is o(||f||^2) by (9).
- So g = 1_Q Rf has ||g||^2 ~ sqrt(p), |g| <= 1, and support in Q cap a^{-1} Y.
- B is a subgroup with b in [n/m, r_0 n/m], so (7) applies with c = 1/2, C = 2 r_0 and c' = 1/2 for large p.
- The triangle inequality for the seminorm of I - T, with ||I - T|| <= 2, gives <g, (I - T) g> = o(||g||^2). This contradicts (7) with rho = +1.

**Checked.**

**The "in particular" statement.** There exist epsilon(r_0), eta(r_0) > 0 and a threshold such that |m/m_0 - 1| < eta forces d_sigma >= epsilon. This follows by the stated contradiction along a sequence p_k -> infinity. **Checked.** The constants are not explicit, since they depend on M = M(1/2, 2 r_0, 1/2).

## 5. Constants, range of p, and the consequences

**Range of p.**

- (1), (2) and the identity behind (5) hold for every prime p = 1 mod 4, with absolute implied constants. The constants come from Xi's Theorem 1.1, Katz's rank bound and binomial facts.
- (3) and (4) hold for every such p, with a constant depending on c, C and Mit'kin's K.
- (6) and (7) hold for p >= p_0(M, c, C, c'). Section 3 holds for p >= p_0(r_0).
- None of these thresholds is explicit.
- Only (3) uses that p is prime. Xi's results are stated over F_q.

### 5.1 An explicit form of (1) at x = 1, and explicit X1

Apply Xi's Theorem 1.3 with r = 1, s = 0, lambda_1 = chi and alpha_1 = l. It gives |sum over eta in G(chi) of z_eta^l| <= 3 l sqrt(p). Then the expansion of section 2 gives, for every prime p = 1 mod 4:

    |a_M(1) - 4^{-M} binom(2M, M)| <= 3 sqrt(M/2) sqrt(p)/(p-1) + 2/(p-1),
    ||a_M||_2^2 = a_{2M}(1) <= 4^{-2M} binom(4M, 2M) + 3 sqrt(M) sqrt(p)/(p-1) + 2/(p-1).

This proves R20's first two bounds in (1) again, with explicit constants and without Theorem 1.1. Rows s1_display1: a_M(1) lies below this bound in all cases (largest ratio 0.987, at M = 1).

**Explicit X1.** Let X be a subset of Q with sum over u != 1 of r_X(u)^2 <= C |X|^2, where C >= 1.

- Take g = 1_X with no split. The left side of (5) is at most |X| (|a_M(1)| + sqrt(C) ||a_M||_2).
- With M = ceil(16 C^2), the limit terms are at most (16 pi)^{-1/2} + (32 pi)^{-1/4} < 0.4573.
- For p >= 10^8 C^4, the remaining terms are below 0.037. Rows x1_explicit give totals 0.492, 0.421, 0.365 and 0.352 at C = 1, 2, 10 and 100.
- So the left side is below |X|/2, and <1_X, (I - T) 1_X> >= |X| / ceil(16 C^2).

This is R328's X1 with M(C) of order C^2, now explicit. R328's hypothesis |X| >= sqrt(p)/2 is not needed, as the R328 audit noted. The near-clique corollary follows as in the R328 audit, section 2.2.

### 5.2 X2 and why its M is not explicit

**Hypotheses.** B is a subgroup of Q of order b in [sqrt(p)/2, 2 sqrt(p)], with chi(1 - u) = +1 for u in B minus {1, -1}.

**Pair count.** Let S = {1 - u : u in B minus {1}, chi(1 - u) = 1}, a subset of Q cap Y, of size s >= b - 2.

- For x = 1 - u and y = 1 - w in S, chi(x - y) = chi(1 - w/u), using chi(-1) = 1 and u in Q.
- This value is -1 only when w = -u (and chi(2) = -1). So the sum over x != y in S of chi(x - y) is at least s(s - 3).
- (7) with rho = +1, v = 1, c = 1/2, C = 2 and c' = 1/2 gives 1 - (s - 3)/sqrt(p) >= 1/M. So b <= s + 2 <= (1 - 1/M) sqrt(p) + 5. **Checked.**

**M as a function of K.** Make the chain explicit, where K is Mit'kin's implied constant:

- The cutoff is at least p/16, so t_0 = 16 suffices.
- #{u : N(u) >= t} <= A p/t^2 for all t >= 1, with A = max(4 K^3, 256).
- sum over r <= R of r^2 <= 2 A p ln(R + 1), and sum over r > R of r <= 2 A p/R.
- The normalized left side of (5) tends, as p -> infinity, to at most

      Lambda(M) = 1/sqrt(pi M) + 2 (2 pi M)^{-1/4} sqrt(2 A ln(R + 1)) + 4 A sqrt(M/2)/R.

- With R = M^2, the least M with Lambda(M) <= 0.49 is about 2.67 * 10^10 for every K <= 4 (A = 256), and about 1.0 * 10^13 for K = 10 (rows x2_M_in_terms_of_mitkin_K).

MSS gives no value of K. Finding one requires Mit'kin's original argument, which I did not read. So M, and the prime threshold, stay non-explicit. Even with a small K, the gain over the second-moment bound is about 4 * 10^{-11} sqrt(p). X2 is therefore a qualitative closure of the subgroup case of M1, with no finite test.

### 5.3 Positive-density subsets of a shifted coset

**Statement.** Fix delta in (0, 1]. There are epsilon_0(delta), c_0(delta) > 0 and p_0(delta) with the following property. Let B be a subgroup of F_p^*, s != 0, and A a subset of s B + a_0 with |A| >= delta |B| and at most epsilon_0 |A|^2 bad ordered pairs. Then |A| <= (1 - c_0) sqrt(p).

**Proof.**

- Suppose n = |A| > (1 - c_0) sqrt(p). The second-moment bound gives n <= (sqrt(p) + 1)/(1 - 2 epsilon_0), so b lies in [sqrt(p)/2, 3 sqrt(p)/delta].
- Choose an anchor a_1 = a_0 + s u_0 in A with bad degree at most epsilon_0 n.
- Then A - a_1 lies in -s u_0 (1 - B). Let g be the indicator of (A - a_1) cap Q. It has size s_g >= (1 - epsilon_0) n - 1, and its pair sum is at least s_g(s_g - 1) - 2 epsilon_0 n^2.
- (7) with c = 1/2, C = 3/delta and c' = 1/2 gives n(1 - 5 epsilon_0) - 2 <= (1 - 1/M) sqrt(p).
- With epsilon_0 = 1/(10 M) and c_0 = 1/(3 M), this holds for large p.

**Supported**, qualitatively. M depends on delta through C.

### 5.4 The Proposition N slice

**Setting.** U is a subgroup of Q of order d in Proposition N's window sqrt(n) < d <= sqrt(2n), and k is its minority defect count.

**Count.** Let sigma be the majority sign and S = {1 - u : chi(1 - u) = sigma}, of size s = d - 1 - k >= sqrt(p)/4. If sigma = -1, multiply S by a nonsquare.

- The sign-adjusted pair sum is at least s(s - 1) - 2 s k.
- (7) with c = 1/2, C = 1 and c' = 1/4 gives d - 2 - 3k <= (1 - 1/M') sqrt(p), with M' = M(1/2, 1, 1/4).

**Conclusions.**

- k >= (d - 2 - (1 - 1/M') sqrt(p))/3.
- Proposition N (at least omega(p^{1/6}) defects) holds for d >= (1 - 1/M') sqrt(p) + omega(p^{1/6}).
- A positive proportion of defects holds for d >= (1 - 1/M' + delta) sqrt(p).
- Since sqrt(2n) < sqrt(p) and M' is huge, this covers only a thin top slice of the window.

**Supported**, qualitatively. Finite rows (76 subgroups of Q at the seven primes) show defect fractions of at least 1/3 and majority-class Rayleigh quotients between 0.68 and 1.05, far from 0. This is finite evidence only.

### 5.5 R322

R322's audit (section 3) uses R20 section 3 with one coset (r_0 = 1), for sign + and, in the reversed analogue, for sign -. Section 4 above verifies exactly the "in particular" statement it uses, with both signs and the same constants. **Supported**: R322's structural exclusion now rests on audited inputs and the three cited results. No numerical e follows, as R322 already states.

## 6. Imprecisions in R20 (none affects a display)

- (a) Section 1 says the superlevel sets of P_{M,rho}(cos theta) "are arcs". For rho = -1 the arc contains theta = pi, so in ]-pi, pi] it is two intervals, and the discrepancy error doubles.
- (b) The constant in (3) depends on Mit'kin's unspecified absolute constant as well as on c and C. R20's "<<_{c,C}" leaves this implicit.

## 7. Finite checks (binary64 FFT and exact integer counts; not proofs)

Rows in the saved output:

- **s1_lift.** The Jacobi lift identity, conjugate lifts and |z| = 1 at p = 101, 401, 1009, 4001, 10009 and 100049.
- **s1_display2.** Display (2) for 1 <= l <= 64 and all x != 1, plus the t = 1 moments against Xi's Theorem 1.3. The largest ratio to 3 l sqrt(p) is 0.22.
- **s1_display1.** All three bounds of (1) and the Parseval identity, for M = 1, 4, 16, 64 and both signs.
- **s2_dense.** Compression multiplier, T^2, ||T|| and T R = sigma R T at p = 101 and 401.
- **s2_subgroup.** For 92 subgroups at seven primes: exact r(u) + 1 = N(alpha B, beta B) and the cell partition, the empirical constants of (3) and (4), the empirical ratio in MSS Lemma 2.1, and for subgroups of Q the defect counts and Rayleigh quotients.
- **x1_explicit** and **x2_M_in_terms_of_mitkin_K.** Evaluation of the explicit formulas of section 5.

Floats are printed to 6 significant digits, and deviations below 1e-9 are printed as a flag. These checks concern identities and normalizations at moderate primes. They give no estimate of the asymptotic gap.

## 8. Verdict tables

**Displays of R20**

| Display | Content | Verdict | Inputs |
| --- | --- | --- | --- |
| (1), off-identity | \|a_M(x)\| <= sqrt(M/(2p)) + 4/(p-1), x != 1 | Correct | (2), binomial variance |
| (1), x = 1 | \|a_M(1)\| << M^{-1/2} + p^{-1/4} | Correct (two-interval remark 6(a)); also explicit via Xi Thm 1.3 | Xi Thm 1.1 as stated |
| (1), L2 | \|\|a_M\|\|_2 << M^{-1/4} + p^{-1/8} | Correct | Parseval, P_M^2 = P_{2M} |
| (2) | l p^{-1/2} + 2/(p-1) | Correct; t = x != 1 is a lisse point, lists disjoint | Xi Lemma 2.2 (Katz) |
| (3) | #{r >= t} << p/t^2 | Correct; cutoff >= min(c^2, C^{-4}) p | MSS Lemma 2.1 (Mit'kin), K unspecified |
| (4) | log and 1/R sums | Correct | (3) |
| (5) | cap pairing bound | Correct | (1), (4), compression identity |
| (6) | limsup O(M^{-1/2} + M^{-1/4} sqrt(log 2M)) | Correct, uniform in B, v, g | (5) |
| (7) | <g,(I - rho T)g> >= \|\|g\|\|^2/M | Correct for p >= p_0(M,c,C,c'), both signs; M, p_0 not explicit | (6) |
| (8), (9), section 3 | within-set gap on bounded coset unions | Correct; epsilon(r_0), eta(r_0) not explicit | (7), reflection identity |

**Consequences**

| Consequence | Before R333 | After R333 |
| --- | --- | --- |
| R322 use of R20 section 3 (r_0 = 1, both signs) | proved from unaudited R20 | Proved from audited R20 and the three cited results; qualitative |
| X1 (bounded ratio energy, not a near-clique) | conditional on R20 (1) | Proved; explicit M(C) = ceil(16 C^2) for p >= 10^8 C^4 via Xi Thm 1.3 |
| X2 (subgroup case of M1: b <= (1 - 1/M) sqrt(p) + 5) | conditional on R20 (7) | Proved, qualitative; M is explicit only as a function of Mit'kin's unspecified K (about 2.7e10 if K <= 4) |
| Positive-density subsets of a shifted coset (RNC there) | conditional | Proved, qualitative; constants depend on delta |
| Proposition N slice, d >= (1 - 1/M' + delta) sqrt(p) | conditional | Proved, qualitative; thin top slice of the window |
| M1 for general perfect matchings, RNC, U(c), and the other open items of R332 | open | Open; unchanged |

## 9. Remaining gaps

- **Mit'kin's constant.** It is not given in MSS. Making X2, the coset statement, the Proposition N slice or R322's e numerical would need Mit'kin's original argument with constants, or another rich-cell bound with explicit constants.
- **Points I did not verify.** Katz's book, Mit'kin's paper, and the middle-extension weight fact behind Xi's own use of Lemma 2.2 at t = 1. The last enters only through the proofs of Xi's Theorems 1.1 and 1.3, which R20 cites as stated.
- **No progress on the open core.** None of the restricted results reaches a set without coset structure.
