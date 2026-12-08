# R331 independent audit of the GPT five-route proposal

Auditor: a fresh Claude Opus subagent launched by the Paley coordinator (Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411) under the brief coordination/missions/round-331/audit-331.brief.md. I did not write the candidate. This is an agent audit, not human acceptance or mathematical certification.

Candidate: research/gpt-five-routes-331.md, SHA-256 2897d75ac4ffccffe9ce86db10b3200424fc4b795eba52570056b022e180f768 (recomputed before reading; it matches the brief). Mission: coordination/missions/round-331/gpt-five-routes-331.md. The user hold file coordination/user-hold.json is present; this audit dispatches nothing, exports no mission and edits no coordination record.

Files written by this audit: this report, research/paley-331-five-routes-check.py and its saved output research/paley-331-five-routes-check.jsonl (71 lines). Replay:

    .venv/bin/python -B research/paley-331-five-routes-check.py | cmp - research/paley-331-five-routes-check.jsonl

The script writes only to standard output. Script SHA-256 e8cd43005892baf77bb6a44bade131367f32ca3a681a85f4b56cf12310ed2b23, output SHA-256 08b4643078a790a85f26df4a8d4e9b231a6dc6ea8ea3da1706aef2c2d6df829d; two consecutive runs were byte-identical; run time about 12 s.

Notation as in the candidate and the R330 audit: q = 1 mod 4, P_q the ambient Paley graph (ordinary: x ~ y iff x - y is a nonzero square; reversed: the complement), Q the nonzero squares, H = P_q[Q], n = (q-1)/2, theta_- = theta(H), theta_+ = theta(complement of H), theta_+ theta_- = n. M1, RNC and U(c) are as in research/claude-matching-near-clique-327.md, research/claude-robust-near-clique-326.md and research/claude-a2-spectral-edge-325.md. In particular M1: there is c_0 > 0 such that for large primes every A in F_p whose bad graph (pairs with nonsquare difference) has maximum degree at most 1 has |A| <= (1 - c_0) sqrt(p).

## Verdict table

| Route | Key deduction | Audit verdict on the deduction | Level | Novelty against the record | Passes convergence filters? |
|---|---|---|---|---|---|
| 1. Progression compression | ||1_I T 1_I|| <= C p^{-delta} for every additive progression I of length <= p^{2/3}; hence t(t-1) - 2B <= C p^{1/2-delta} t | Confirmed. Explicit exponent: any delta < 1/168 (r = 6 or 7); GPT's r = 8, h = p^{3/10} gives delta = 3/1280 - o(1). Extends to lengths up to p^{3/4 - eps} | Proof (Burgess (1.2), read at source) | New as a statement; nearest R218 (Burgess on progressions for a different vector), R324 U, R326 Theorem S, progression-gap (frequency side) | No: a necessary condition for concentrated sets only; pays no registered branch. Diagnostic |
| 2. Ambient optimal face | The ambient theta optimizer at a prime is unique (Chebotarev-Tao), so L = (sqrt p + 1)/2 | Confirmed, including all four local readouts | Proof; exact check of nullity 1 at p = 5, 13, 17 (nullity 2, 3 at q = 9, 25) | Uniqueness is new to the record; the value is the recorded Hoffman benchmark sqrt(p) - 1 (R198, R200) | No: proved negative, closes nothing registered |
| 3. Homomorphism into P_s | Both destination signs occur among short source differences (Burgess for the conductor ps) | Confirmed | Proof (Burgess r = 2 for composite modulus, recalled, not read); exact check: 0 homomorphisms among all tested maps at 101, 401, 121, 361 | New to the record | No: proved negative of a narrow encoding family |
| 4. Stabilizer packings | Wigner indicator formula collapses every odd-prime stabilizer packing to a classical independent set | Confirmed; the statement holds for every graph | Proof (Gross Lemma 9 and Theorem 6, read at source); exact one-qutrit check | New to the record | No: graph-general, no prime step (GPT says so) |
| 5. Capped grid directions | Sum over nonsquare u of C_A(u) = 2B(m(m-1) - B); capped inequality implies M1 with c_0 = 0.01; DSW gives only order p | All three confirmed | Proof (DSW Theorem 1, read at source); exact counts | The collision count and the DSW limitation are already on record (R326 section 6); the cap is a new formulation of a strengthening of M1 | No: not definite in one round; first question strictly stronger than the open M1 |

**Overall: no route, and no sharpened version I could find, passes the filters as one decidable question with a useful payoff. I do not recommend a proof round for R333. The pause stands.** Routes 1 to 4 each yield a result worth recording (one restricted bound and three proved negatives); see section 7.

## Sources read

- Heath-Brown and Pierce, arXiv:1404.1677, read through the ar5iv rendering (the PDF fetch returned compressed bytes). Inequality (1.2): |S(N,H)| << H^{1-1/r} q^{(r+1)/(4r^2)} log q for chi primitive to a prime modulus q, any integer r >= 1, uniform in N. This is the form used below.
- Tao, arXiv:math/0308286, abstract: |supp f| + |supp fhat| >= p + 1 on Z/pZ, sharp.
- Di Benedetto, Solymosi and White, arXiv:2001.06994, read through ar5iv. Theorem 1: if A, B in GF(p) each have at least two elements and |A||B| < p, then A x B determines at least |A||B| - min(|A|,|B|) + 2 directions. Corollary 2: if A - A is contained in the squares and 0, then |A|(|A|-1) <= (p-1)/2. The paper counts distinct directions only and states no multiplicity version (the page tool returns summaries; the theorem statements were returned as quotations).
- Gross, arXiv:quant-ph/0602001, read through ar5iv. Definition 5 (d odd; W_rho(a) = d^{-n} tr(A(a) rho)), Theorem 6 item 1 (d^{-n} tr(rho sigma) = sum_v W_rho(v) W_sigma(v)), Lemma 9 (the Wigner function of a stabilizer state |M,v> is d^{-n} times the indicator of M + v).
- Not read: Trevino's cubefree Burgess paper (the fetch returned undecodable PDF bytes) and Roberson's thesis. For route 3 I use the Burgess bound for arbitrary moduli with r = 2 (Burgess 1963; Iwaniec-Kowalski Theorem 12.6), recalled. For route 4 I prove the packing inequality directly and do not need Roberson.

## 1. Route 1: additive progression compression

**(a) The deduction.** Let T(x,y) = chi(x-y)/sqrt(p) on F_p, p = 1 mod 4 prime. With the Gauss sum equal to sqrt(p), T is diagonal in the additive characters with eigenvalue chi(k) at frequency k (and 0 at k = 0), so for f on F_p and unitary transform fhat, <f, T f> = sum_k chi(k) F(k) with F = |fhat|^2, sum F = ||f||^2. The script confirms this normalization numerically (difference 0 to 6 decimals at five primes).

*Affine reduction.* For I = {a + jd : 0 <= j < L}, the compressed matrix is chi(d) times the matrix of [0, L): chi((a+id) - (a+jd)) = chi(d) chi(i-j). Exact entrywise check at five primes, five random (a, d) each. So norms are uniform in a, d.

*Variation inequality.* For f supported on [0, L) and unit, fhat(k+1) - fhat(k) is the transform of f(x)(e(-x/p) - 1), whose sup-factor is at most 2 pi L/p, so ||fhat(.+1) - fhat||_2 <= 2 pi L/p. Then sum_k |F(k+1) - F(k)| <= sum |u_k - v_k| (|u_k| + |v_k|) <= ||u - v||_2 (||u||_2 + ||v||_2) <= 4 pi L/p. Correct; it uses no pointwise smoothness of fhat. Numerically the variation of the top eigenvector is 0.10 to 0.44 against the bounds 0.58 to 2.61.

*Block partition.* Partition Z/p into consecutive blocks J of lengths in [h, 2h). On J, |F(k) - avg_J F| is at most the variation of F inside J, so the total replacement error is at most (max |J|) times the total variation, at most 2h * 4 pi L/p. The main term is sum_J (mass of F on J) * avg_J chi, bounded by max_J |avg_J chi| because the masses sum to 1. Correct. The script checks the split error against max|J| times the variation at five primes (all satisfied).

*Burgess exponents.* By (1.2), |avg_J chi| << h^{-1/r} p^{(r+1)/(4r^2)} log p, valid for intervals containing 0 (chi(0) = 0) and uniform in the start. With h = p^theta the total is << p^{theta - 1/3} + p^{-theta/r + (r+1)/(4r^2)} log p for L <= p^{2/3}. GPT's choice r = 8, theta = 3/10: the Burgess exponent is -3/80 + 9/256 = -3/1280 and the error exponent is -1/30, so delta = 3/1280 - o(1); this is a genuine but tiny power saving, as GPT says. Optimizing, theta = r/(3(r+1)) + 1/(4r) balances the two terms at delta(r) = (r-3)/(12 r (r+1)), maximal at r = 6 or 7 with delta = 1/168 (theta = 55/168 for r = 6). So:

**Proposition 1 (proof, confirmed).** For every prime p = 1 mod 4, every progression I of length L <= p^{2/3}, ||1_I T 1_I|| << p^{-1/168} log p, with an absolute implied constant. More generally for L <= p^{3/4 - eps} one gets a power saving depending on eps (one needs h > p^{1/4 + 1/(4r)} and hL = o(p)).

*Consequence.* Testing on the normalized indicator of A cap I (t points, B_I wrong-sign ordered pairs inside it, B_I <= B) gives t(t-1) - 2B_I <= t sqrt(p) ||1_I T 1_I||, that is t(t-1) - 2B <= C p^{1/2 - delta} t. Correct. If B = o(p) and t >= eps sqrt(p), then eps^2 p (1 - o(1)) <= o(p), a contradiction; so t = o(sqrt p). For M1 (B <= |A|) this gives t << p^{1/2 - delta}. The reversed orientation is the same with -chi.

**(b) Novelty.** Not on record as a statement. Nearest: R218 (research/gpt-delayed-window-tail-prime-input-218.md, (D)-(E)) uses Burgess on arbitrary additive progressions, but for single character sums against the vector chi(1-x) in the delayed-window problem, not for the compression of chi(x-y). R324 U is the compression of the same T to the common neighbourhood D_+ (a set, not a progression). R326 Theorem S excludes additively structured near-cliques (energy at least |A|^3/K) via Chang; a set with t ~ sqrt(p) points in a progression of length p^{2/3} has energy only >= p^{4/3}/2, far below |A|^3 ~ p^{3/2}, so Route 1 covers a class Theorem S does not. research/progression-gap.md and the bounded-doubling entries are on the frequency side (Jacobi kernel on Q), as GPT says. So route 1 is a new structured-class exclusion of the same type as Theorem S.

**(c) Controls.** Ordinary and reversed prime: same norm (a sign). Ordinary square: the additive line F_r = {0, 1, ..., r-1} is a progression of length r <= q^{2/3}, all its differences are squares, so the compression is (J - I)/r with eigenvalue (r-1)/r: exact at q = 121 (10/11) and 361 (18/19). Reversed square: the nonsquare dilate has all differences nonsquares (exact). The prime-specific step (Burgess for a character of prime modulus on a cyclic additive group) is named and correct; over F_{r^2} progressions have at most r distinct terms and the subfield defeats the bound.

**(d) Finite readings (binary64 diagnostics).** Norm at L = floor(p^{2/3}): 0.895 (p = 101, L = 21), 0.846 (401, 54), 0.896 (1009, 100), 0.676 (4001, 252), 0.644 (10009, 464). At L = floor(sqrt p): 0.54, 0.46, 0.61, 0.30, 0.33. The decay is slow and roughly like 2 sqrt(L/p) = 2 p^{-1/6}; finite norms neither confirm nor refute the tiny proved exponent, which is what GPT predicted.

**Assessment.** Correct and proved here, but it is a necessary condition excluding concentration in progressions; dispersed near-cliques, which are the open case of RNC and M1, are untouched. Under the convergence rules it is a diagnostic (restricted to a structured class, pays no fixed fraction of R287 (7), closes no branch). No proof round is needed: the proof is complete above.

## 2. Route 2: the ambient optimal face

**(a) The deduction.** With K = I + 2A/(1 + sqrt p), A the ambient ordinary adjacency, the R330 eigenvalue calculation (confirmed in research/claude-independent-audit-new-route-330.md, item 2a) gives W = sqrt(p) K - J PSD with kernel spanned by the constant and the additive characters with chi(k) = -1, dimension (p+1)/2. For a primal optimizer X (trace 1, zero on edges, <J,X> = sqrt p), <sqrt(p) K, X> = sqrt(p) tr X = sqrt p, so <W, X> = 0 and WX = 0: every column has Fourier support in {0} union N. Column y is supported on {y} union {x : x - y in N}, size (p+1)/2. Two linearly independent such columns would give a nonzero combination vanishing at a further point of the support, with |supp f| + |supp fhat| <= (p-1)/2 + (p+1)/2 = p, contradicting Tao. So each column space has dimension at most one (equivalently, by Chebotarev it is exactly one).

X_0 = p^{-1}(I + 2 A_N/(1 + sqrt p)), A_N the nonedge adjacency: trace 1; zero on edges; eigenvalues sqrt(p)/p on the constant, 0 on chi(k) = +1, (2 sqrt p/(sqrt p + 1))/p on chi(k) = -1, so PSD; <J, X_0> = 1 + (p-1)/(1 + sqrt p) = sqrt p. Its columns are nonzero (diagonal 1/p), so any optimizer is X = X_0 D with D diagonal; symmetry forces c_x = c_y whenever x - y is in N (where X_0 is nonzero); the nonedge graph is connected, and trace 1 gives D = I. **The ambient optimizer is unique at every prime p = 1 mod 4 (proof, confirmed).** In the reversed orientation the same holds with the classes exchanged.

*Local readouts.* For x in Q the number of y in Q, y != x, with x - y in N is n - 1 - (p-5)/4 = (p-1)/4, so <J, (X_0)_QQ> = (n/p)(1 + (sqrt p - 1)/2) and L(X_0) = (sqrt p + 1)/2. Reversed: the count is (p-5)/4 and L = (sqrt p + 1)/2 - 2/(sqrt p + 1). Ordinary square: the canonical readout is (r+1)/2, equal to theta_- = (r+1)/2, so the face maximum is (r+1)/2. Reversed square: 1_{F_r} 1_{F_r}^T / r is ambient optimal (F_r is independent in the reversed ambient graph, size r = theta) and its block on F_r^x gives L = r - 1 = theta_+, the reversed local ceiling. All four table entries are correct. Small remark: in the ordinary square the nonsquare dilate of F_r is also ambient optimal but misses Q entirely (inadmissible, tr X_QQ = 0); the script records this.

So the first question has answer **no** at every large prime: theta_- >= L = (sqrt p + 1)/2 gives only theta_+ <= (p-1)/(sqrt p + 1) = sqrt(p) - 1, exactly the Hoffman benchmark of R198 and R200.

**(b) Novelty.** The uniqueness of the ambient theta optimizer at primes is not on record (searched research/ for ambient optimizer uniqueness; R325 Theorem D uses Chebotarev-Tao for a different minor, rows N union {0} and columns D_+). The resulting value is the recorded Hoffman benchmark. The R330 eigenvalue calculation is reused, as GPT says.

**(c) Controls and prime step.** The prime step (Chebotarev-Tao) is named and correct, and it works against the gain, as GPT says. A structural remark that makes the negative unsurprising: the conjectured local optimizer, extended by zero, is ambient-feasible with ambient value theta_- ~ sqrt(p/2), about 0.707 of the ambient optimum. Any ambient route must give up about 30 percent of the ambient objective, so neither the exact face nor a quantitative stability version of it (which would need the open quantitative Chebotarev bound of R325) can reach the target.

**(d) Exact checks.** At p = 5, 13, 17, both orientations, every column constraint space (support S_y, kernel of W, computed as the realified rank over Q of the Q(sqrt p) system) has dimension exactly 1; the columns of X_0 lie in it with the right support; the nonedge graph is connected; L(X_0) equals the predicted element of Q(sqrt p) exactly (for example 2/3 + (1/3) sqrt 13 reversed at 13, 5/8 + (3/8) sqrt 17 reversed at 17). Square controls: nullity 2 at q = 9 and 3 at q = 25 (the face is not a point); L(X_0) = 2, 3/2 (q = 9) and 3, 8/3 (q = 25); subfield witness L = 2 (q = 9) and 4 (q = 25) in the reversed orientation.

**Assessment.** Proved negative. It closes no registered branch.

## 3. Route 3: homomorphism into a smaller Paley graph

**(a) The deduction.** Theta of the complement is monotone under homomorphisms, so H_p -> P_s would give theta_+ <= theta(complement of P_s) = sqrt s <= sqrt(2p/3) (correct, the claimed coefficient). For the obstruction: fix the source sign sigma. For 1 <= d <= p/16 there are at least #{y in Q : y + d in Q} - d >= (p-5)/4 - d > 0 pairs with [x] = [y] + d (nonwrapping), so every such d with chi_p(d) = sigma is a source edge with image difference u d mod s, nonzero since d < s. A homomorphism needs chi_s(u) chi_s(d) = 1 for all these d, so chi_s must be constant on {d <= p/16 : chi_p(d) = sigma}. The joint counts expand as X/4 + O(|S_p| + |S_s| + |S_ps|) with X = p/16. Polya-Vinogradov bounds S_p and S_s by O(sqrt(p) log p). For chi_p chi_s, primitive of conductor ps ~ p^2, Polya-Vinogradov gives only O(p log p), which is not enough; Burgess with r = 2 (valid for every modulus; ps is squarefree in any case) gives X^{1/2} (ps)^{3/16 + eps} = O(p^{7/8 + eps}) = o(p), uniformly in s since the implied constant depends only on r and eps. So both destination signs occur and no such map exists for large p. **Confirmed (proof, with the composite-modulus Burgess bound recalled, not read).** v is immaterial and only chi_s(u) matters, as GPT says.

**(b) Novelty.** No graph-homomorphism route is on record ("homomorphism" occurs in the record only for ring and group homomorphisms). The R203 to R206 code route and R330 are different, as GPT says.

**(c) Controls.** Ordinary and reversed prime: fail (proved above). Ordinary square: any map fails once r - 1 > sqrt(2q/3), since the subfield clique of size r - 1 would need a clique in P_s, whose clique number is at most sqrt s (true at r = 11 and 19). Reversed square, digit map a + b w' -> a + r b with w' a nonsquare outside F_r: the steps h w' are reversed edges (chi(h w') = chi(w') = -1, h in F_r^x being a square), image differences r h, and Burgess at modulus s ~ r^2 on h <= r/16 ~ s^{1/2} gives both signs. Correct. Note that over F_{r^2} with r = 3 mod 4 the element theta with theta^2 a nonresidue of F_r is a square, so w' must be chosen separately; the script does this.

**(d) Exact enumeration.** For p = 101 and 401 (least residues) and q = 121 and 361 (digit map), every target prime s = 1 mod 4 in [q/3, 2q/3] (4, 11, 4 and 9 primes) and both classes of u, in both orientations, the script tests every edge: 0 homomorphisms, with a failing edge saved for each map. The short-difference mechanism alone already shows both signs for 4/4, 3/4, 11/11, 11/11 targets (p = 101 ordinary and reversed, 401 ordinary and reversed).

**Assessment.** Proved negative of a narrow family (affine post-processing of one integer encoding). Low value; it carries no theta information beyond the family.

## 4. Route 4: stabilizer projective packings

**(a) The deduction.** The packing inequality: M_xy = tr(E_x E_y) is a PSD Gram matrix, zero on edges, with tr M = R = sum rank E_x and <J, M> = tr((sum E_x)^2) >= R^2/D, so theta(H) >= R/D = w. Correct. Collapse: for odd ell and D = ell^k, Gross's Lemma 9 gives W = D^{-1} 1_{M+v} for a stabilizer state; a stabilizer code projector is a sum of orthogonal stabilizer states from one maximal isotropic subspace, whose supports are disjoint parallel translates, so by linearity W_E = D^{-1} 1_{S_E} with |S_E| = rank(E) D. By Theorem 6, tr(E_x E_y) = D sum W W = |S_x cap S_y|/D, so orthogonality on an edge forces disjoint supports. For a uniform point a of F_ell^{2k}, {x : a in S_x} is independent and has expected size sum rank(E_x) D / D^2 = w. Hence w <= alpha(H), with equality from identity/zero projectors. **Confirmed (proof).** The argument never uses Paley structure: for every graph G and every odd prime ell, the odd-prime stabilizer packing value equals alpha(G).

**(b) Novelty.** No quantum, projective-packing or Wigner material is on record (the "stabilizer" hits in research/ are group stabilizers). New to the record; I did not check the quantum-information literature, where this may be known.

**(c) Controls.** Advantage zero in all four cases, as GPT says; the raw values are bounded by theta (<= (r+1)/2 ordinary square, r - 1 attainable reversed square by the subfield independent set). **The prime-specific filter fails**, and GPT says so correctly: ell prime is not p prime.

**(d) Exact check.** One qutrit in Q(omega): all 12 stabilizer states (eigenprojectors of the four Weyl directions, Gross's phase convention) are distinct rank-one projectors; every Wigner function, and that of the identity, is (1/3) times an indicator of the right size; each rank-one support is an affine line of F_3^2; tr(rho sigma) = 3 sum W_rho W_sigma for all 169 ordered pairs; orthogonality holds exactly when supports are disjoint. I did not run two qutrits; the lemma is Gross's and the collapse argument is dimension independent.

**Assessment.** Proved negative, graph-general.

## 5. Route 5: capped grid directions

**(a) The deductions.** *Identity.* The nonsquare-slope solutions of a - b = u(c - d) are exactly the ordered pairs of nonzero ordered differences (delta_1, delta_2) with chi(delta_1) != chi(delta_2); with B ordered differences of one sign and m(m-1) - B of the other this is 2B(m(m-1) - B). Correct; exact at every tested set. *Reduction.* A bad graph of maximum degree at most 1 has B <= m, and 2B(m(m-1) - B) is increasing for B < m(m-1)/2, so the capped sum is at most the uncapped sum, at most 2m * m(m-1) < 2m^3. Subsets keep maximum degree at most 1, so any larger example trims to size m. Hence the capped inequality implies M1 with c_0 = 0.01. Correct. (M1 as recorded in R327 already allows partial matchings, since it assumes only maximum bad degree at most 1; "including partial matchings" adds nothing beyond M1.) *DSW gives order p.* With m^2 < p, Theorem 1 gives at least m^2 - m + 2 determined directions among p + 1, so at most p - m^2 + m - 1 nonsquare directions are undetermined, at least m^2 - m - (p-1)/2 (about 0.48 p) are determined, and each determined u has C_A(u) >= 2 (the pair (a,b,c,d), (b,a,d,c)). This gives a capped sum of order p = order m^2, against the needed 2m^3, order p^{3/2}. Confirmed; the paper states no multiplicity version.

**(b) Novelty.** The collision count over nonsquare directions and the limitation of the Redei/DSW argument are already on record: R326 section 6 (research/claude-robust-near-clique-326.md, "Directions and Redei polynomials") records that the Redei-Szonyi argument needs directions that are exactly not determined, and that counting collisions over nonsquare directions returns the second-moment bound. The cap is a new formulation. It is a strengthening of M1, which R327 left open with its stop rule met; the named missing input, a multiplicity estimate for repeated roots of the prime-grid Redei polynomial, is the same gap R326 located. GPT's reading of R326-R327 and R330 is accurate; I did not verify its description of R21-R25.

**(c) Controls.** Squares: any m-subset of F_r has no nonsquare slope, and so has its nonsquare dilate; exact zero at q = 121 (m = 10) and 361 (m = 18). The statistic is invariant under reversal (B and m(m-1) - B enter symmetrically). The prime-specific step is named but not supplied, as GPT says.

**(d) Exact counts (m = floor(0.99 sqrt q)).**

| q | m | 2m^3 | random sets (5) | interval | geometric progression | subgroup sample | seeded local-search minimum | verdict on sets found |
|---|---|---|---|---|---|---|---|---|
| 101 | 9 | 1458 | 2464 to 2592 | 1816 | 2560 | 2560 | 1024 (B = 64) and 1240 (B = 10) | fails at p = 101 |
| 401 | 19 | 13718 | 38000 (saturated) | 23344 | 38000 | 38000 | 32664 | all pass |
| 1009 | 31 | 59582 | 156240 (saturated) | 131456 | 156240 | 156240 | 156240 | all pass |
| 121 | 10 | 2000 | 3808 to 4048 | - | - | - | - | subfield line and dilate: 0 |
| 361 | 18 | 11664 | 32400 (saturated) | - | - | - | - | subfield line and dilate: 0 |

The failure at 101 is consistent with R327's exact M(101) = 10 >= m (a 9-subset of a matching set has B <= 9); the question asks only for p >= p_0. At 401 and 1009 the smallest values found are 4.76 m^3 and 4.41 m^3; random sets sit at the cap on every nonsquare direction. The local search is a seeded heuristic, so these are upper bounds on the minimum; at 1009 the interval was lower than the search output. Finite evidence only; it does not separate an eventual positive answer from a slow failure.

**Assessment.** The reduction is correct and the payoff would be real (M1 closed), but the first question is strictly stronger than an open obligation whose stop rule was met in R327, the only cited input provably falls short by a factor of about p^{1/2}, and no method for the multiplicity amplification is known. It fails "definite in one round" and is close to "restatement of an open obligation". GPT ranks it last for assignment; I agree.

## 6. Convergence-rule assessment and sharpened variants

Against coordination/drafts/round-296-convergence-rules.md (progress requires a statement that holds at primes, fails on the relevant square control, holds for general sets without coset, subgroup or progression assumptions, and pays a fixed fraction of R287 (7) or closes a registered branch):

| Route | One quantified sentence | Four controls with correct prime step | No structural assumption | Payment or refutation meaning | Not a restatement | Definite in one round |
|---|---|---|---|---|---|---|
| 1 | Yes | Yes | No: concentrated sets only (necessary condition) | No payment; a diagnostic | Yes | Already decided here |
| 2 | Yes | Yes, but the prime step refutes the gain | Yes (on the certificate) | Refutation closes no branch | Yes | Already decided here |
| 3 | Yes | Yes, but the prime step refutes the map | Restricted encoding | Refutation closes no branch | Yes | Already decided here |
| 4 | Yes | No prime step (graph-general) | Restricted family | Refutation closes no branch | Yes | Already decided here |
| 5 | Yes | Square controls right; prime step missing | Yes | Would close M1; failure need not refute M1 | Strengthening of open M1; DSW limitation on record (R326) | No |

Sharpened variants I considered:

- Route 1 at longer lengths (up to p^{3/4 - eps}) or rank-two progressions: still a concentration exclusion of a structured class, same role as R326 Theorem S; no payment.
- Route 1 combined with Theorem S as a dichotomy for RNC: the complementary case (dispersed, low-energy near-cliques) is exactly the open window R326 identified; no new input.
- Route 2 with near-optimal ambient matrices: requires giving up about 30 percent of the ambient objective (section 2c) and a quantitative Chebotarev bound (the open R325 statement); not one round.
- Route 5 with a larger cap or a different threshold: any version strong enough to imply M1 needs the same multiplicity amplification; weaker versions pay nothing.

None passes. R332 is reserved by the user for a full-ledger route status audit; I find no confirmed candidate to consider for R333.

## 7. Results worth recording even without a round

- **Proof (route 1, Proposition 1):** for every prime p = 1 mod 4 and every additive progression I of length at most p^{2/3}, ||1_I (chi(x-y)/sqrt p) 1_I|| << p^{-1/168} log p (power saving up to length p^{3/4 - eps}); consequently every A in F_p satisfies |A cap I|(|A cap I| - 1) - 2B <= C p^{1/2 - 1/168} log p |A cap I|, so near-cliques with o(p) bad pairs (in particular M1 sets) have o(sqrt p) points in every such progression. Fails on both square controls through the subfield line. Diagnostic, not progress.
- **Proof (route 2):** at every prime p = 1 mod 4 the optimizer of the ambient theta SDP of P_p is unique, X_0 = p^{-1}(I + 2A_N/(1 + sqrt p)), in both orientations; its local readout is (sqrt p + 1)/2 (ordinary) and (sqrt p + 1)/2 - 2/(sqrt p + 1) (reversed), so restricting the ambient optimum reproduces exactly the Hoffman benchmark sqrt(p) - 1. Squares have a larger face (exact nullities 2 and 3 at 9 and 25).
- **Proof (route 3):** for large primes there is no homomorphism H_p -> P_s of the form x -> u[x] + v mod s with s prime in [p/3, 2p/3], s = 1 mod 4, in either orientation. Exact: none at 101 and 401, nor for the digit map at 121 and 361.
- **Proof (route 4):** for every graph and every odd prime ell, stabilizer-code projective packings have value at most alpha(G); the odd-stabilizer implementation of projective packing cannot beat the independence number.
- **Proof plus record note (route 5):** the identity sum_{chi(u) = -1} C_A(u) = 2B(m(m-1) - B), the implication capped inequality => M1 with c_0 = 0.01, and that DSW Theorem 1 yields only order p. The latter two restate, in sharper form, the R326 section 6 note. Finite: the capped inequality fails at p = 101 (consistent with R327's M(101) = 10) and holds on all sets tested at 401 and 1009.

## 8. Verdict

All five key deductions are correct. Routes 2, 3 and 4 are proved negatives (GPT predicted each correctly); route 1 is a correct restricted positive bound with an explicit exponent 1/168 (GPT's own choice gives 3/1280); route 5's reduction and its limitation are correct and the limitation was already on record. GPT's own recommendation (keep the pause, assign none as a proof round) is confirmed. **No route merits a proof round; no candidate is proposed for R333; the pause stands.**
