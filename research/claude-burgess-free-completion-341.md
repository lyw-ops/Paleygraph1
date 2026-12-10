# R341 line D: Burgess short sums and sum-product inputs against the free codegree completion (C16)

Role: R341 line D research worker (Claude Opus, re-dispatch after the first worker stopped on a rate limit; see `coordination/missions/round-341/fable-burgess-free-completion-341-redispatch.note.md`). Agent work, not human acceptance or certification. Labels: [P] proved here in full, [C] cited (file and place, or published theorem), [N] numerical or heuristic. Gaps are marked GAP.

## 1. Verdict in brief

- Target chosen: inside C16, the structured (concentrated) half. Lemma 2 below reduces C16, field-generally, to its part on concentrated spectral mass (Conc_K). The first step is **S1**: no coset of a subgroup of the character group of Q, of size d in the critical window sqrt(p)/8 <= d <= sqrt(p), lies on average in the near-real Jacobi set. Equivalently, for every subgroup G of Q with sqrt(p)/2 <= |G| <= 4 sqrt(p) and every character psi of G, Re sum_{t in G, t != 1} psi(t) tau(t) <= (1 - delta) p, where tau(t) is the Legendre-family trace. S1 gives a fixed saving for every subgroup-supported dual of the free completion. It fails at q = r^2 (G = F_r^*).
- Outcome **(C)**, with one proved method barrier (a small (B)). Proved here: the Schur-square lemma, which is sharp at squares (Lemma 1); the spread reduction (Lemma 2); the exact coset-average form of S1 and its payment on subgroup-supported duals (Lemma 3); S1 below the critical window, and all but O(1) characters inside it (Proposition 4). Also proved: no uniform bound on shifted-subgroup character sums weaker than square-root cancellation relative to |G| can give S1. This bars Burgess-type and Weil-type sup bounds (Proposition 5). Per-frequency Deligne bounds give exactly the trivial value p (Proposition 6).
- Open: S1 inside the window. Known tools stop at |G| < sqrt(p)/2, while at squares the extremal subgroup has |G| = sqrt(q). The crux of C16 is the inverse step S3 (concentrated near-real mass forces coset structure), and S3 is not a Burgess statement.
- Numerics [N]: c_free(p)/p was computed (binary64 LP) at 117 primes from 113 to 9949. It stays in [0.053, 0.075], with mean 0.0628, and in [0.0589, 0.0652] for p > 5000. The record has this at only 41, 97 and 401. Squares are forced up to 1/8 - O(q^(-1/2)). The prime optimizers are spread: maximal spectral density at most 9.4/n, and ||f||_2^2 about 3.

## 2. Line plan

**Literature check first.** (G) is not known. The best published bound on the clique number at primes is Hanson-Petridis, (sqrt(2p-1)+1)/2 [C: Hanson and Petridis, arXiv:1905.09134, Corollary 1.5]. The local theta asymptotic sqrt(p/2) is an open conjecture [C: Magsino, Mixon and Parshall, arXiv:1907.05971; it is Conjecture 26 in the project]. The 2024-2025 exact-subgraph-hierarchy work reports no improvement at prime orders [C: arXiv:2412.12958]. I found no published treatment of the free codegree completion or of S1.

**Correction to the brief.** The brief says no round has applied Burgess or sum-product inputs to C16. The files show otherwise, though only on the clique subclass (C17). R213 used the Fouvry-Kowalski-Michel-Sawin Type II bound on short affine intervals (`research/gpt-signed-translated-interval-columns-213.md`). R214 used the Pierce-Xu Burgess bound for forms (`research/gpt-prime-quadratic-image-clique-intersection-214.md`, (3)). R331 route 1 used Burgess block means (`research/gpt-five-routes-331.md`, section 1). No round has applied this family to the non-clique part of the dual cone, which is where the numerical prime optimizers live (section 5). I follow the files.

**Target lemma (S1).** Let p = 1 mod 4 be prime, Q the nonzero squares, n = (p-1)/2, chi(0) = 0, tau(t) = sum_{c in F_p} chi(c(c-1)(c-t)), s(t) = chi(1-t) on Q, and X_k = s-hat(k)/sqrt p for characters k of Q. S1(delta): for all large p, every subgroup G <= Q of order m with sqrt(p)/2 <= m <= 4 sqrt(p), and every character psi of G,

    M_psi(G) := Re sum_{t in G, t != 1} psi(t) tau(t) <= (1 - delta) p.            (S1)

By Lemma 3 this is equivalent to: for every coset C of a subgroup of size d = n/m of the character group of Q, the average of 2 X_k^2 - 1 over C is at most 1 - delta + O(1/p).

**Chain to (G).** The completion formula theta_+ <= 2 + sqrt(p/2 + 4c) holds for any spectral bound c of a completion [C: `research/gpt-codegree-completion-test-201.md`; `coordination/roadmaps/psd-fourier-reassessment-after-r217.md`, first section]. With c_free <= (1/8 - delta')p it gives theta_+ <= sqrt(1 - 4 delta') sqrt p + 2, which is (G). Next, c_free <= (p/8)(2 Lambda - 1) + 1, where Lambda = sup over the dual polytope W of E_w X^2 (section 4.1). Lemma 2 gives Lambda <= 1 - epsilon eta from Conc_K(epsilon, eta). The chain is then S1 (subgroup cosets), S2 (smaller d and bounded unions of cosets), and S3 (concentrated near-real mass forces correlation with such cosets); together these give Conc_K. S1 alone pays only on the subgroup-supported dual class (Lemma 3(c)), not on C16.

**Input that fails at squares.** At q = r^2, take G = F_r^* (order r - 1 = sqrt q - 1) and psi = 1. The subfield dual is uniform on the annihilator of F_r^*, and all its Jacobi coordinates equal +1 [C: `research/native-claude-audit-202.md`, paragraph after item 8; `research/square-order-control.md`, last section]. So the coset average of 2X^2 - 1 is 1 and M_1(G) = q - O(sqrt q). S1 is false at squares for m = sqrt q - 1. Every line-D input invoked here (shifted-subgroup sums, Burgess) also fails there, because chi_q is identically 1 on F_r^*.

**Not a restatement; filters.**
- Filter 13: S1 is a strict subcase. It concerns the subgroup-supported dual class only, and it implies neither C16 nor any of U(c), RNC or M1. The R202 audit records the equivalence of C16 with an interior-mass bound for all of W. Lemma 2 is close to that equivalence and is labelled as a reduction, not as progress.
- Filter 1: fails at squares (above).
- Filter 2: S1 concerns about sqrt(n) frequencies per coset, a growing family, not a fixed-complexity certificate.
- Filter 3: S1 is stated for actual cosets of subgroups, not for all sets of size eps n.
- Filters 5 and 6: S1 is not a clique-shape statement, and the class includes non-clique subgroups.
- Filter 10: S1 is exactly the "structured family of about sqrt n frequencies" that the R332 audit (row A10) says "was never formulated". It is a family statement, not a per-sum one.
- Filter 12: the line aims at (G) only.
- Filters 4, 7, 8, 9 and 11 do not apply.
- Overlap: R209 (`research/gpt-odd-subgroup-indicator-deficit-209.md`) proves a gap for the indicator rows of odd-order clique subgroups at p = 5 mod 8. S1 also covers twisted characters, non-clique subgroups and p = 1 mod 8, but its open window is not narrowed by R209.

**First step.** S1 in the window sqrt(p)/2 <= m <= 4 sqrt(p): prove it, or refute it by a cofinal sequence of primes and subgroups with M_psi(G)/p -> 1.

**Next two steps.**
- S2: extend S1 to p^eta <= d <= sqrt(p)/8, that is, m up to p^(1-eta), and to unions of a bounded number h of cosets. Bounded d must be excluded: at d = 2 to 5, M/p reaches 0.97 to 1.00 at primes below 6000 (section 5).
- S3, an inverse step: if w in W has mass at least 1 - 2 eta on S_eps intersected with Big_K (Lemma 2), then w correlates with a coset family covered by S1 and S2.

**Stop rule.** Stop the line if either (i) after one more round S1 is neither proved nor reduced to a published estimate with checked hypotheses, or (ii) exact or interval computation at primes up to 10^5 finds max over the window of M_psi(G)/p >= 0.95 at primes in at least three different dyadic ranges.

**Stop rule against known bounds.** Hasse gives M_psi(G) <= 2 sqrt(p)(m-1), which is at least p throughout the window (m >= sqrt(p)/2). The Mellin bound |X_k| <= 1 gives M_psi(G) <= p + 1. Weil-type or Burgess-type uniform bounds on shifted-subgroup sums cannot do better (Proposition 5). Per-frequency Deligne bounds give exactly p (Proposition 6). So the bound in (i) cannot be met by known tools alone. As for (ii): the data so far show at most 0.893 in the window at p <= 10^4 (a single pair with small index d = 5), so the numerical branch is not triggered by existing data. It is not far from it, however, and small-d pairs inside the window at small p should be watched.

## 3. Literature and cited inputs

- [C] Hanson and Petridis, "Refined estimates concerning sumsets contained in the roots of unity", arXiv:1905.09134, Corollary 1.5. Every clique K of the Paley graph at a prime satisfies |K| <= (sqrt(2p-1)+1)/2. Used only for context.
- [C] Magsino, Mixon and Parshall, arXiv:1907.05971, Proposition 2: the Fourier LP for theta on the local graph. It is used through `research/fourier.md`, together with Lovasz's product identity theta_+ theta_- = n for vertex-transitive graphs.
- [C] Hoffman benchmark theta_+ <= sqrt(p) - 1 (`research/claude-route-status-audit-332.md`, notation paragraph; R198 and R200).
- [C] Joint and arcsine laws of X_k over all characters of Q: R202, section 1 (`research/gpt-free-nonedge-support-202.md`), resting on R6, R23, Katz (Convolution and Equidistribution, Theorem 15.2) and Xi (arXiv:1809.04286, Theorem 1.1). Lemma 2 uses only the one-dimensional consequence: the proportion of k with |X_k| >= 1 - eps tends to mu_eps = (2/pi) arccos(1 - eps).
- [C] Positional coefficient bound, R202 (3): for a fixed real polynomial P in (X, Z), sup over a != 1 of |E_k P(X_k, Z_k) conj(k(a))| <= C_P/sqrt q. Used in Proposition 6.
- [C] Burgess-type and shifted-subgroup literature, used only to state what such bounds are and to note that Proposition 5 bars them:
  - Burgess's bound for intervals (Heath-Brown and Pierce, arXiv:1404.1677, (1.2));
  - Pierce and Xu, arXiv:1907.03108, Theorem 1.1 (forms on boxes);
  - Shkredov and Vyugin, "On additive shifts of multiplicative subgroups", Mat. Sb. 203 (2012), arXiv:1102.1172 (Stepanov-method intersection bounds; |R +- R| >> |R|^(5/3) for subgroups of size << p^(1/2)).

  I did not reread their proofs, since no result here depends on their exact exponents. Proposition 5 shows that any uniform bound weaker than square-root cancellation relative to |G| is insufficient, whatever its exponent.

## 4. Statements and proofs

### 4.1 Set-up and the objective in Fourier form

W is the set of probabilities w on the characters of Q, with w(k) = w(-k), whose inverse transform f(t) = sum_k w(k) k(t) vanishes on D_- = {t in Q : 1-t in N}. Then f(1) = 1 and f-hat = n w >= 0, so W is exactly the feasible set of the theta_+ Fourier LP [C: `research/fourier.md`]. By the R202 audit, c_free = max over W of E_w H, where H_k = p(2X_k^2 - 1)/8 + 7/8 + 1/n for k != 0 and H_0 < 0 [C: `research/native-claude-audit-202.md`, "Consequence for subsequent work"]. Write Ob(f) = sum_{t != 1} f(t) tau(t).

**Identity A [P].** For w in W,

    E_w X^2 = (n-1)/p + Ob(f)/(2p) - (n w(0))/p + 1/p,   in particular   E_w X^2 = 1/2 + Ob(f)/(2p) + O(p^(-1/2)).

*Proof.* Use Parseval, sum_k w(k) g-hat(k) = sum_t f(t) g(t) for even g, with g = s*s, the multiplicative autocorrelation (s*s)(t) = sum_u s(u) s(t/u). Its transform is lambda_k^2 = p X_k^2. Next, (s*s)(1) = sum_{u in Q} chi((1-u)(1-1/u)) = sum_{u != 1} chi(-u) = n - 1. For t != 1, 2(s*s)(t) = tau(t) - 2 [C: `research/native-claude-audit-202.md`, Arithmetic paragraph; checked in exact integers by `research/paley-341-burgess-completion-structure.py`, part A, at p = 401, 1009 and 2957]. Finally sum_{t != 1} f(t) = n w(0) - 1, and 0 <= n w(0) <= theta_+ <= sqrt p. QED.

Hence c_free <= (p/8)(2 Lambda - 1) + 1, with Lambda = sup_W E_w X^2.

### 4.2 Lemma 1 (Schur square) [P]

For every w in W and every set S of characters of Q,

    n sum_k w(k)^2 = sum_t f(t)^2 <= theta_+,     w(S) <= sqrt(|S| theta_+/n) = sqrt(|S|/theta_-).

In particular |supp w| >= theta_- >= n/(sqrt p - 1). Equality holds at q = r^2 for the subfield dual, whose support has size (r+1)/2 = theta_-.

*Proof.* The pointwise square f^2 has transform (1/n)(f-hat * f-hat) >= 0, satisfies f^2(1) = 1, and vanishes on D_-. So f^2 is feasible, and its LP value sum_t f(t)^2 is at most theta_+. Parseval gives sum_t f(t)^2 = (1/n) sum_k f-hat(k)^2 = n sum_k w(k)^2. Cauchy-Schwarz gives w(S) <= sqrt(|S| sum w^2). The product identity gives theta_+/n = 1/theta_-, and the Hoffman bound gives the last inequality. At squares the subfield dual is uniform on a set of size (r+1)/2 = theta_- [C: `research/square-order-control.md`], so all three bounds are equalities. QED.

This is field-general and sharp at squares. It also shows that the mass at density above K/n is at most theta_+/K.

### 4.3 Lemma 2 (spread reduction) [P, with the cited arcsine count]

Let S_eps = {k : |X_k| >= 1 - eps}, mu'_eps = limsup_p |S_eps|/n, and Big_K(w) = {k : n w(k) > K}. For every w in W,

    E_w X^2 <= 1 - eps (1 - K |S_eps|/n - w(S_eps intersect Big_K(w))).

Hence if, for some K, eps, eta > 0 with K mu'_eps <= eta/2,

    Conc_K(eps, eta):  sup over w in W of w(S_eps intersect Big_K(w)) <= 1 - 2 eta   for all large p,

then Lambda <= 1 - eps eta/2 + o(1) and limsup c_free/p <= 1/8 - eps eta/8. By [C] (arcsine law), mu'_eps = (2/pi) arccos(1 - eps), which is of order sqrt(eps).

*Proof.* Since |X_k| <= 1 and (1-eps)^2 <= 1 - eps, E_w X^2 <= w(S_eps) + (1 - eps)(1 - w(S_eps)) = 1 - eps(1 - w(S_eps)). Off Big_K the density is at most K/n, so w(S_eps) <= w(S_eps intersect Big_K) + K|S_eps|/n. QED.

Conversely, C16 implies Conc_K for every K and small eps. So Conc_K for suitable parameters is equivalent to C16; this is the R202 audit's interior-mass equivalence, sharpened so that only the concentrated mass counts. The content of the lemma is that **spread spectral mass is handled field-generally, and only mass at density above K/n on near-real frequencies has to be excluded by a prime-specific input.** At squares the subfield dual has all its mass at density (2n/(r+1))/n on X = 1, so Conc_K fails there for every fixed K.

### 4.4 Lemma 3 (subgroup-supported duals and coset averages) [P]

Let G <= Q have order m and index d = n/m. Let psi be a character of G, and C_psi the set of d characters of Q restricting to psi.

(a) For every function g on Q: sum_{t in G} psi(t) g(t) = (1/d) sum_{k in C_psi} g-hat(k), with g-hat(k) = sum_t g(t) k(t). The pairing convention for psi and its conjugate is the one making this orthogonality relation hold.

(b) sum_{t in G, t != 1} psi(t) tau(t) = (p/d) sum_{k in C_psi, k != 0} (2 X_k^2 - 1) + O(1). So S1 is equivalent to the coset-average statement: (1/d) sum over C_psi of (2X_k^2 - 1) <= 1 - delta + O(1/p).

(c) Let W_G be the set of w in W whose f vanishes off G. If S1(delta) holds for G, then every w in W_G has E_w X^2 <= 1 - delta/2 + O(p^(-1/2)). This needs no feasibility on G: it holds for every positive-definite f supported on G with f(1) = 1.

*Proof.*
- (a) By orthogonality, sum_{k in C_psi} k(t) = d psi(t) 1_G(t).
- (b) For k != 0, sum_{t != 1} tau(t) k(t) = sum_{t != 1}(2(s*s)(t) + 2) k(t) = 2(p X_k^2 - (n-1)) - 2 = p(2X_k^2 - 1) + 1. At k = 0 the same sum is 2 lambda_0^2 = 2. Apply (a) to g = tau 1_{Q \ {1}}.
- (c) Restricted to the subgroup G, f is positive definite on G, so f|_G = sum_psi c_psi psi with c_psi >= 0 and sum_psi c_psi = f(1) = 1. Pair up psi and its conjugate, since f is real. Then Ob(f) = sum_psi c_psi Re sum_{t != 1} psi(t) tau(t) <= max_psi M_psi(G). Conclude with Identity A.

QED.

Lemma 3(b) is the precise sense in which S1 is a statement about a family of about sqrt n Jacobi frequencies. A coset-uniform dual (f = psi on G) has density m on C_psi, so it is a concentrated dual in the sense of Lemma 2.

### 4.5 Proposition 4 (what is proved toward S1) [P]

(i) If m <= (1/2 - kappa) sqrt p + 1, then M_psi(G) <= (1 - 2 kappa) p for every psi.

(ii) For every G and every delta in (0,1), the number of characters psi of G with |sum_{t in G \ 1} psi(t) tau(t)| >= (1 - delta) p is at most 4 m^2/((1-delta)^2 p). In the window m <= 4 sqrt p this is at most 64/(1-delta)^2. So at most a bounded number of characters can violate S1 for each G.

(iii) Exact failing inequality. Both arguments stop at m = sqrt(p)/2 (for (ii): fewer than one bad character requires 4m^2 < (1-delta)^2 p). S1 needs them up to m = 4 sqrt p. At squares the extremal subgroup has m = sqrt q - 1, inside the window. The gap is the factor 2 in the subgroup size, between sqrt(p)/2 and sqrt(p).

*Proof.* (i) Hasse: |tau(t)| <= 2 sqrt p, and there are m - 1 terms. (ii) Parseval on G: sum_psi |sum_{t in G \ 1} psi(t) tau(t)|^2 = m sum_{t in G \ 1} tau(t)^2 <= 4 p m^2. Then apply Chebyshev's inequality. QED.

### 4.6 Proposition 5 (barrier for uniform shifted-subgroup bounds) [P]

Let S_G(c) = sum_{g in G} chi(c - g). Then

    sum_{t in G, t != 1} tau(t) = (1/m) sum_{c in F_p} chi(c) |S_G(c)|^2 + 1,     sum_{c in F_p} |S_G(c)|^2 = p m - m^2.    (5.1)

More generally, for psi a character of G and S_{G,psi}(c) = sum_g psi(g) chi(c-g), sum_{t in G \ 1} psi(t) tau(t) = (1/m) sum_c chi(c) |S_{G,psi}(c)|^2 + 1.

Consider any argument that uses only (5.1), the trivial bounds |S_G(c)| <= m, and a uniform bound |S_G(c)| <= B for c outside G and 0 (or the psi-twisted analogue). Unless B^2 <= 2m(1 + o(1)), such an argument cannot prove sum_{t in G \ 1} tau(t) <= (1 - delta) p for any fixed delta > 0. Burgess-type bounds B <= m^(1 - eta), and the Weil bound B <= sqrt p (since m <= p), all have B^2 > 2m in the window. So this method class cannot prove S1.

*Proof of (5.1).*
- For a, b in Q, sum_c chi(c) chi(c-a) chi(c-b) = tau(b/a) if a != b; substitute c = a c' and use chi(a) = 1. The diagonal value a = b is -chi(a) = -1. Hence sum_c chi(c)|S_{G,psi}(c)|^2 = sum_{g,h} psi(g) conj(psi(h)) L(g,h), with L(g,h) = tau(g/h) off the diagonal and -1 on it. This equals m sum_{t in G \ 1} psi(t) tau(t) - m, by grouping the pairs according to t = g/h.
- The second identity is sum_c chi(c-g) chi(c-h) = p delta_{gh} - 1.

*Barrier.* The quantity (1/m) sum_c chi(c) sigma(c) is bounded only through two constraints. The profile sigma(c) = |S_G(c)|^2 must have total sum pm - m^2, and must satisfy sigma <= B^2 off G and 0. On G and at 0, sigma takes the values |S_G(1)|^2 and m^2, both at most m^2. The profile that puts B^2 on as many square c as needed meets both constraints once the n square points can carry the total, that is, once n B^2 >= pm - O(m^2), or B^2 >= 2m(1 + O(m/p)). Its value is (1/m)(pm - O(m^2)) = p - O(m). So the constraints admit the value p - o(p). QED.

*What is needed instead.* Not cancellation in each S_G(c), but the absence of correlation between the profile |S_G(c)|^2 and chi(c). Equivalently, the nonsquare shifts must carry a fixed share: sum_{c in N} |S_G(c)|^2 >= delta p m. At q = r^2 and G = F_r^* the nonsquare share is exactly 0, because S_G(c) = 0 for every nonsquare c [C: `research/gpt-clique-supported-completion-dual-208.md`, end of section 2].

A useful structural fact [P]: S_G(1/h) = chi(h) S_G(h) for h != 0. Indeed chi(1/h - g) = chi(h) chi(1/g - h), and G is closed under inversion. So |S_G|^2 is invariant under multiplication by G and under inversion, and sum_c chi(c)|S_G(c)|^2 is a sum of chi over the coset space F_p^*/G, a cyclic group of order 2d, against a G-invariant weight. Burgess's method has no purchase on such a sum, which runs over the quotient group rather than over an interval.

### 4.7 Proposition 6 (per-frequency and fixed-polynomial bounds) [P]

(i) Bounding each term of Lemma 3(b) by |X_k| <= 1, which is the Weil, Deligne or Mellin bound for each individual Jacobi sum, gives M_psi(G) <= p + 1. This is the trivial value, for every m.

(ii) For a fixed real polynomial P, R202 (3) gives (1/d) sum_{k in C_psi} P(X_k, Z_k) = E P + O(m C_P/sqrt p) [C for (3); the deduction is (a) of Lemma 3]. The error is o(1) only for m = o(sqrt p), and is at least a constant times C_P once m >= sqrt p/C_P. For P = x^2, C_P = 1 by Hasse, and this recovers Proposition 4(i) exactly. So the fixed-test equidistribution of R202, used through positional coefficients, reaches no further than the Hasse range, and the window m >= sqrt(p)/2 is outside it.

*Proof.* (i) is immediate. For (ii), apply Lemma 3(a) to g = the inverse transform of P(X, Z): g(1) = E P + o(1), and |g(t)| <= C_P/sqrt p for t != 1. QED.

Remark (outside line D, recorded because it gives a prime-specific inequality). Let beta be a character of order e dividing p - 1, and let J = J(beta, chi), an element of Z[zeta_e] with |J|^2 = p under every embedding.
- J^2 != p at every prime, since sqrt p is not in Q(zeta_e) when p does not divide e. At q = r^2 the analogue J = +-r occurs. So alpha = J^2 - p is a nonzero algebraic integer at primes and vanishes in the subfield case.
- p splits completely in Q(zeta_e), and J J-bar = p, so exactly half of the primes above p divide J. Each divides alpha exactly once, and the others do not divide alpha. Hence |N(alpha)| >= p^(phi(e)/2).
- With gamma = J^2/p, this gives prod_sigma |sigma(gamma) - 1| >= p^(-phi(e)/2) over the Galois orbit. Each Galois orbit of such characters lies in a union of the cosets of Lemma 3.

So the geometric mean of |gamma - 1| over a Galois orbit is at least p^(-1/2) [P]. S1 needs it at least a constant. The p-adic information is exhausted by this bound, and the missing factor is sqrt p in the geometric mean.

## 5. Numerical evidence [N]

All LP numbers are binary64 (HiGHS through SciPy), not certified intervals. The tau tables are exact integers.

1. **Free completion scan.** `research/paley-341-burgess-cfree-scan.py` was written by the first worker. I read it, checked its dual LP against the R202 audit's formula, and reran it as `13 3000 4 8` and `3000 10000 6 10`.
   - It reproduces the certified R202 value c_free(401)/401 = 0.072568 (certified interval [0.0725679054, 0.0725679055]).
   - Over 117 primes 113 <= p <= 9949: c_free/p lies in [0.0531, 0.0753], mean 0.0628. Over the 47 primes 5000 <= p <= 9949: [0.0589, 0.0652], mean 0.0627.
   - At squares the proved sandwich forces c_free(q)/q >= 1/8 - (q+1)/((r+1)q) [C: R202 "Controls"], which is above 0.115 at q near 10^4.
   - If the prime values held asymptotically, limsup c_free/p would be about 1/16. The completion formula would then give theta_+ <= sqrt(3p/4) + 2, consistent with the recorded cap c > p/192.
   - The optimal dual has n w(0) = 0 (to solver precision), sum_t f(t)^2 about 3.05 on average, max_k n w(k) <= 9.41, and mass about 0.55 on {X^2 >= 0.81}. **The prime optimizers are spread, not concentrated.** By contrast the square extremizer has sum f^2 = r - 1 and density (r+1)/2 relative to uniform.
2. **Primal structure.** `research/paley-341-burgess-completion-structure.py` (new) checks the identities 2(s*s)(t) = tau(t) - 2, tau(1/t) = tau(t), tau(1-t) = tau(t) and Hasse exactly at p = 401, 1009 and 2957. It also solves the primal completion LP: the same c_free/p to six digits. The optimal completion g on the nonedges is fitted at R^2 0.42, 0.48 and 0.51 by about -0.11 tau to -0.12 tau, close to -tau/8. That is the R201 two-column completion with t = -1, which is asymptotically worthless by R202 (it gives cost 1/8). The other half of the variance is not explained by:
   - Chebyshev functions U_0 to U_15 of the Legendre angle at t;
   - chi(1+t) times those;
   - tau(-t) or tau(t^2).

   R^2 rises at most to 0.53 (p = 1009 and 2957). This agrees with the audited necessary condition that a saving needs a dense residual of total size of order p^(3/2) [C: R202 audit, "Consequence"]. Here the residual has root-mean-square about 0.085 sqrt p.
3. **Feasible mass on near-real frequencies.** `research/paley-341-burgess-edge-compression.py` (first worker; read and rerun at 401, 1009 and 2017) computes max over W of w(S_eps). Results: 0.18 to 0.23 at eps = 0.002, 0.31 to 0.38 at eps = 0.01, and 0.51 to 0.59 at eps = 0.05. These track the worker's random-model value mu + sqrt(mu(1-mu)/2) within 0.02 to 0.08. This is evidence that Conc_K and C16 hold, with mass on S_eps well below 1.
4. **S1 data.** `research/paley-341-burgess-subgroup-sums.py` (new) computes M(m)/p = max_psi M_psi(G_m)/p for every divisor m of n, at every third prime p = 1 mod 4 in [1000, 10000].
   - In the window m in [sqrt(p)/2, 2 sqrt p): the maximum observed is 0.80 (p = 2281), typically 0.3 to 0.65.
   - Over the whole S1 window m in [sqrt(p)/2, 4 sqrt p] (655 pairs (p, m) at 177 primes in [1000, 10000]; a scratch rerun of the same script's `run` function): the maximum is 0.893, at p = 1481, m = 148 (index d = 5, which is inside the window d >= sqrt(p)/8 at this small p). The mean is 0.36.
   - For bounded index the maximum is close to 1: at primes in [1000, 6000], d = 2, 3, 4, 5 give max M/p = 1.000, 0.997, 0.974, 0.985. From d = 6 to 16 the maximum decreases from 0.87 to 0.50, with some fluctuation (0.91 at d = 9).

   So S1 must exclude bounded d, as stated in S2. The window values are well below 1 at these sizes, but the decay in d is slow, and data at p <= 10^4 cannot separate a fixed saving from a slowly vanishing one.

The scripts named `research/paley-341-burgess-window-search.py` and the "U" and "U2" parts of the edge-compression script were not used in any conclusion here.

## 6. Cited inputs with status, and the place of every gap

| Item | Status | Gap |
|---|---|---|
| Identity A, Lemmas 1 to 3, Propositions 4 to 6, Remark | [P] here | none in the proofs; Lemma 2 uses the arcsine count [C, R202 section 1] |
| c_free = max_W E_w H, and the completion formula to (G) | [C] R201, R202 audit, roadmap after R217 | none for this use |
| Square extremal values | [C] square-order-control.md; R202 audit; R208 section 2 | none |
| S1 in the window sqrt(p)/2 <= m <= 4 sqrt p | open | GAP 1: the first step |
| S2, d between p^eta and sqrt(p)/8, and bounded unions of cosets | open | GAP 2 |
| S3, inverse step from Conc_K to coset correlation | open, not a line-D statement | GAP 3: the crux of C16 |
| Numerical limit c_free/p near 1/16 | [N], binary64 | not a bound; interval certification not done |

## 7. Open lemma for the next round

**S1 (critical window).** There is delta > 0 such that for all large primes p = 1 mod 4, every subgroup G of the nonzero squares with sqrt(p)/2 <= |G| <= 4 sqrt(p), and every character psi of G,

    Re sum_{t in G, t != 1} psi(t) tau(t) <= (1 - delta) p,   tau(t) = sum_{c in F_p} chi(c(c-1)(c-t)).

Equivalent forms:
- Coset averages: for every coset C of a subgroup of the character group of Q of size d in [sqrt(p)/8, sqrt(p)], the average of 2 X_k^2 - 1 over C is at most 1 - delta.
- Profile form, by (5.1): for psi = 1, the shifted-subgroup profile |sum_{g in G} chi(c - g)|^2 puts at least delta p |G| of its total mass p|G| - |G|^2 on nonsquare c.

Test cases: every divisor m of (p-1)/2 in the window, at primes p <= 10^4, by the script above. Exact integer evaluation is easy there, since the tau table is exact and only the final FFT over G is floating point. A refutation needs a cofinal sequence with M/p -> 1, which no data so far suggests. Proposition 5 shows that a proof must bound a correlation over the coset space F_p^*/G, not individual shifted sums. Per-frequency and fixed-polynomial inputs stop at |G| = sqrt(p)/2 (Proposition 6).

## Verdict

Outcome (C), with a small (B). The target is the structured half of C16, isolated by the field-general Lemmas 1 and 2. Its first step S1 is the first formulation of the "structured family of about sqrt n Jacobi frequencies" that the record left unformulated (row A10).

- Proved: the Schur-square bound w(S) <= sqrt(|S|/theta_-), sharp at squares; the spread reduction of C16 to concentrated near-real mass; the exact coset-average form of S1 and its saving on all subgroup-supported duals; S1 for |G| <= (1/2 - kappa) sqrt p, and for all but O(1) characters in the window.
- Barriers proved: uniform shifted-subgroup sup bounds, Burgess-type or Weil-type, cannot give S1 unless they reach square-root cancellation relative to |G|; per-frequency and fixed-polynomial inputs stop at |G| = sqrt(p)/2.
- Exact failing inequality: every known argument needs |G| < sqrt(p)/2, while S1 needs |G| up to 4 sqrt p, and the square extremizer sits at |G| = sqrt q.
- Line D therefore cannot reach C16 by itself. Its tools act only on structured or concentrated duals, and the numerical prime optimizers are spread (density at most 9.4/n). Closing C16 needs the inverse step S3, which is not a Burgess statement.
- Numerically, c_free/p stays in [0.053, 0.075] at 117 primes up to 9949 (mean 0.063, about 1/16), against at least 0.115 at squares of the same size.
