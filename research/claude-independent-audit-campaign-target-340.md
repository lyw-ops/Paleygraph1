# R340 independent audit: campaign target (fourth moment of Moebius overlaps) and its first step

Auditor: a fresh Claude Opus subagent launched by the Paley coordinator for round 340. I took no part in the round. This is an agent audit. It is not human acceptance and not mathematical certification.

Candidate audited: research/gpt-campaign-target-340.md, SHA-256 8c664ddd53c94ccb5644dee5d171c6864f6f324920868b424ba9945d69810c80. Below its header the text is byte-identical to coordination/drafts/round-340-gpt-raw-output.md (SHA-256 4af6cf9182e6067ecf40f7592fc4cb1d8fa6ba6d162972199edbdf5940b61de4). Worker brief: coordination/missions/round-340/gpt-campaign-target-340.brief.md (335a7577...). Audit brief: coordination/missions/round-340/audit-340.brief.md (60e4614b...).

Notation as in the report: p = 1 mod 4 prime, m = floor(0.99 sqrt p), A a subset of F_p with |A| = m, h_g = |A cap gA| for g in PGL_2(p) acting on the projective line, (h)_j = h(h-1)...(h-j+1), M_4(A) = sum_g (h_g)_4.

## Verdict table

| Claim | Verdict |
|---|---|
| 1. Target `M_4(A) <= 3.5 m^6` implies RNC with eps_0 = 10^-3, c_0 = 0.01; identity (1), triple identity, D_+ step, (2), sampling | Confirmed. Correction A1 (eps_0 can be taken up to about 0.009; optional). Scope note A2 (the D_+ observation is the projective form of R324 Proposition D). |
| 2. Theorem (3): `#{g : h_g >= m^(1-eta)} = O(m^(3/2))` | Confirmed: proved, given Bourgain's Proposition 1 as a cited black box. Minor corrections B1 to B4 (none affects the conclusion). |
| 2'. "Neither intermediate bound has to fail on squares: the removed tail already does" | Not confirmed. False for the range of the proposed next lemma and for (4): Proposition Q below. |
| 3. Square example `h_g >= 2m - (r+1)`; low range `(h)_4 <= 3 (h)_3` for h <= 6; budget 0.49 | Confirmed (numerically too at q = 961). Optional sharpening C1. |
| 3'. Section 5: "Triple transitivity alone gives at best m^(1-eta) (m)_3^2" as the comparison bound | Confirmed but incomplete: a known argument (pinning plus Stevens-de Zeeuw) already gives `sum_{h_g >= K} (h_g)_4 << m^7/K` for K >= C sqrt m, hence `M_4 << m^(13/2)` (Lemma P). This defeats the stop rule as written (correction D1). |
| 4. Literature: Rudnev arXiv:1508.05142, Warren-Wheeler arXiv:2107.12286 | Warren-Wheeler confirmed. Rudnev: the paper is withdrawn; the arXiv comment says its main proposition was false as stated (correction E1). |
| Novelty (filter 13) | New on record: not a restatement. It is strictly stronger than RNC, and its intermediate range is at least as hard as an open F_p incidence problem (Section 5). |
| Effect on recorded obligations | Nothing removed or weakened. New stronger sufficient criterion for RNC (reformulated), plus a proved partial step on that new criterion only. |

## 1. The implication to RNC

**Identity (1).** PGL_2(p) is sharply 3-transitive on the projective line, so a pair of ordered triples of distinct points determines exactly one g; this gives `sum_g (h_g)_3 = (m)_3^2`. The cross-ratio is a complete invariant of ordered quadruples of distinct points under PGL_2, and for fixed (a, b, c) it is a fractional linear function of d. Hence a pair of ordered quadruples is matched by some g iff their cross-ratios agree, and `sum_g (h_g)_4 = sum_z R(z)^2`. Both identities were verified exactly, by two independent computations, for every set in Section 4. Confirmed. A is a subset of F_p, so the point at infinity never lies in A cap gA; the projective convention is harmless.

**z and 1 - z are squares.** With z = (a-c)(b-d)/((a-d)(b-c)), expansion gives (a-d)(b-c) - (a-c)(b-d) = (a-b)(d-c), so 1 - z = (a-b)(d-c)/((a-d)(b-c)). If all six differences are squares then z and 1 - z are nonzero squares (chi(-1) = 1, and z != 0, 1 for distinct points). So z lies in D_+ = {x in Q : chi(1-x) = 1}. Confirmed.

**|D_+|.** research/fourier.md, "Feasible parameters and objective": |D_sigma| = (n - 1 - sigma)/2 with n = (p-1)/2, so |D_+| = (p-5)/4. Confirmed (also recomputed in the scripts: 251 at p = 1009, 503 at p = 2017).

**Union bound and (2).** Each of the six position pairs of a uniformly random ordered quadruple of distinct elements is a uniformly random ordered pair of distinct elements. A bad fraction f among distinct ordered pairs leaves at least (1 - 6f)(m)_4 good quadruples; f <= 0.002 gives 0.988 (m)_4. Cauchy-Schwarz over D_+ gives `M_4 >= (0.988)^2 (m)_4^2 / |D_+| = 4 (0.988)^2 (m^2/p) m^6 (1 + o(1))`, and m^2/p -> 0.9801. The constant is 4 x 0.976144 x 0.9801 = 3.8268 > 3.5. Confirmed.

**RNC and E(A).** In research/claude-robust-near-clique-326.md Section 0, E(A) counts ordered bad pairs and RNC reads: every A with E(A) <= eps_0 n^2 has n <= (1 - c_0) sqrt p. If n > 0.99 sqrt p then n >= m. The fraction among distinct ordered pairs is E/(n(n-1)) <= 10^-3 n/(n-1) <= 0.002. A uniform m-subset has the same expected fraction, so some m-subset satisfies (2) and contradicts the target. Confirmed: target implies RNC with eps_0 = 10^-3, c_0 = 0.01.

- **A1 (constant, optional).** Since n/(n-1) -> 1, the argument works for any eps_0 with 4 (1 - 6 eps_0)^2 (0.99)^2 > 3.5, that is eps_0 < 0.00919 for large p. The report's value is valid and conservative.
- **A2 (scope).** The observation that a near-clique pushes cross-ratios into D_+ is the projective, all-quadruples form of R324 Proposition D (the automorphism x -> (x-u)/(v-u) puts all but O(eps n) points of a near-clique into D_+). What is new is the L^2 form over all quadruples. Its leverage comes from the density: D_+ has density 1/4 among cross-ratio values, so a near-clique forces M_4 to about 4 times the random value m^8/p, while the diagonal terms are only O(m^5). The additive analogue fails for exactly this reason: in R326 Section 5 the trivial additive solutions are of the same order as the random term at |A| about sqrt p.
- The report is right that R324 Proposition D goes from U(c) to RNC and that no RNC-to-(G) implication exists on record. RNC pays only toward the structured half of C24 (research/claude-route-status-audit-332.md, row C24), and implies M1 (rows B4, B5).

## 2. Theorem (3)

### 2.1 Bourgain, Proposition 1, at the source

C. R. Acad. Sci. Paris, Ser. I 350 (2012) 793-796, read from the numdam PDF. Statement, in substance: for all eps > 0 and r > 1 there is delta > 0 such that, for p a large prime, A a subset of F_p and S a subset of SL_2(p) with

- (2) 1 << |A| < p^(1-eps),
- (3) log |A| < r log |S|,
- (4) |S cap gH| < |S|^(1-eps) for every proper subgroup H of SL_2(p) and every g in SL_2(p) (left cosets),

and Gamma_g the curve cxy - ax + dy - b = 0 (that is y = (ax+b)/(cx+d)), the number of triples (x, y, g) in A x A x S with (x, y) on Gamma_g is less than |A|^(1-delta) |S|. One set A carries both coordinates. delta depends only on eps and r and is not explicit. Section 3 of the note is titled "Sketch of the proof of Proposition 1".

### 2.2 Check of each step

- **Determinant classes and dilation.** For the nonsquare class, left multiplication by x -> tx (t a nonsquare) gives maps of square determinant, rescaled into SL_2(p), sending at least k points of A into B = tA; left multiplication is a bijection on cosets, so the coset counts transfer. Correct.
- **Single set.** U = A cup B has m <= |U| <= 2m < p^(9/10), and log |U| < 2 log N for N = ceil(m^(3/2)). Hypotheses (2) and (3) hold with eps = 1/10, r = 2. Correct.
- **Point-image cosets (Borel).** A left coset of the stabilizer of u is the set of maps sending u to a fixed v. Moving u and v to infinity (independently on the two sides) turns the maps into distinct non-vertical, non-horizontal lines with at least k - 1 incidences on (phi(A) minus infinity) x (psi(B) minus infinity), at most one incidence (x = u) being lost. Stevens-de Zeeuw Theorem 4 (Bull. London Math. Soc. 49 (2017), arXiv:1609.06284v4, read at source): if |A| = a <= b = |B|, a b^2 <= n^3 and, in characteristic p, a n << p^2, then I(A x B, L) << a^(3/4) b^(1/2) n^(3/4) + n. With a = b <= m: the case L < m is harmless; otherwise a b^2 <= L^3, and a L <= m N = m^(5/2) << p^2. This gives (k-1) L << m^(5/4) L^(3/4) + L, so L << m^5/k^4 = m^(1+4 eta) < N^(9/10) = m^(1.35). Correct.
- **Split torus normalizer.** Its cosets are covered by two point-image conditions. Correct.
- **Nonsplit torus normalizer.** Nontrivial elements of the nonsplit torus T fix no rational point, so in a coset gT at most one element sends a given x to a given y; a normalizer coset is two T-cosets, giving at most 2 m^2/k = 2 m^(1+eta) rich elements. Correct. (The normalizer contains involutions with rational fixed points when p = 1 mod 4; the argument rightly uses only T-cosets.)
- **Exceptional subgroups.** At most 60 projective elements per coset. Correct.
- **Dickson.** Every proper subgroup of PSL_2(p), p >= 5 prime, lies in a Borel subgroup, in the normalizer of a split or nonsplit torus, or is isomorphic to A_4, S_4 or A_5; no subfield subgroups exist at prime order. Counting in a maximal overgroup suffices since S cap gH lies in S cap gM for H in M. Correct.
- **Central lift.** A proper subgroup of SL_2(p) projecting onto PSL_2(p) would have to avoid -I and map isomorphically, impossible since the projective involution [[0,-1],[1,0]] lifts only to elements of order 4. With one lift per map, |S cap gH| <= |image(S) cap image(gH)|. Correct.
- **Contradiction.** Each retained map gives at least k incidences in U x U, so k N <= I < |U|^(1-delta) N, i.e. m^(1-eta) < (2m)^(1-delta); with eta <= delta/2 this fails for large m. Each class has fewer than N rich maps, the total is < 2N = O(m^(3/2)), and their moment is O(m^(11/2)). Correct.

**Verdict: Theorem (3) is proved**, with Bourgain's Proposition 1 and Stevens-de Zeeuw Theorem 4 as cited black boxes. Minor corrections:

- **B1.** The proof of Bourgain's Proposition 1 is printed as a sketch in the cited note. This is a citation-strength caveat, not a gap in the report.
- **B2.** Padding the two sides to size m is unnecessary: Theorem 4 needs only a <= b, a b^2 <= n^3 and a n << p^2.
- **B3.** "These exhaust the possible proper projective subgroup types" should read "every proper subgroup lies in one of these" (cyclic and dihedral subgroups sit inside torus normalizers or Borel subgroups).
- **B4.** eta = min(1/100, delta/2) is ineffective (Bourgain's delta is not explicit). The theorem therefore says nothing at any specific prime, and the test at p = 1009 cannot see its range (at m = 31 the range h >= m^(1-eta) is h = 31, only the identity-like maps).

### 2.3 Lemma P: what known tools give below the Bourgain range (added by the auditor)

**Lemma P.** There are absolute constants C, C' such that for every prime p larger than an absolute constant, every A in F_p with m = |A| <= sqrt p, and every k >= C sqrt m,
`#{g in PGL_2(p) : h_g >= k} <= C' m^7 / k^5`. Consequently, for K >= C sqrt m, `sum_{h_g >= K} (h_g)_4 <= 32 C' m^7/K`, and `M_4(A) <= C'' m^(13/2)`.

*Proof.* This is the pinning argument of Warren-Wheeler (proof of their Theorem 2), applied with Stevens-de Zeeuw Theorem 4 as in the report's own point-image step. For q = (q1, q2) in A x A let n_q be the number of k-rich g with g(q1) = q2. As above these are distinct lines with at least k - 1 incidences on a product of two sets of size m - 1. Put n_0 = floor(c p^2/m), where c is the admissible constant in "a n << p^2"; n_0 >= m. If n_q > n_0, Theorem 4 applied to n_0 of the lines gives n_0 << m^5/k^4, which is false once k^4 > C_1 m^6/p^2; since m^6/p^2 <= m^2 this holds for k >= C sqrt m. So n_q <= n_0, and Theorem 4 gives n_q << m^5/k^4 (or n_q < m <= m^5/k^4). Each k-rich g is counted at least k times in sum_q n_q, so the count is at most m^2 C' m^5/k^5. Dyadic summation gives the moment bound; below K use sum_{h < K} (h)_4 <= K (m)_3^2 and take K = C sqrt m. QED.

The exponent 13/2 matches the record bound n^(9/4) for collinear triples in an n-point Cartesian product (Aksoy Yazici, Murphy, Rudnev, Shkredov, arXiv:1512.06613, abstract): indeed `M_4(A) = sum_{q in A x A} T*(P_q)`, where P_q is the projective image of (A minus q1) x (A minus q2) used above and T* counts ordered collinear triples on lines of nonzero finite slope. So the target asks for an average collinear-triple count O(m^4), against the known m^(9/2), at the threshold |A| about sqrt p. Lemma P holds only in characteristic p with the condition a n << p^2; at q = r^2 that condition fails at this scale, consistent with Proposition Q.

### 2.4 Proposition Q: the intermediate range fails at squares (added by the auditor)

The report says the subfield obstruction lives in the removed tail and that the intermediate bounds need not fail on squares. That is false for the range [sqrt m, m^(1-eta)) of the proposed next lemma, and so for (4).

**Proposition Q.** Fix 0 < eta < 1/7. For all large primes r, with q = r^2 and m = floor(0.99 r), there is A in F_q with |A| = m and
`sum_{sqrt m <= h_g < m^(1-eta)} (h_g)_4 >= c m^(7 - 7 eta)` (g in PGL_2(q)), with an absolute c > 0 (c = 3^-7/2 works for large r). In particular the next lemma's bound m^6/5, and (4), fail at every large square.

*Construction and proof.* Let t = ceil(2 m^eta). Take t distinct Baer sublines L_1, ..., L_t (images of P^1(F_r) under PGL_2(q)), none through infinity. Three points determine a subline, so distinct sublines share at most two points. Choose disjoint A_i in L_i, avoiding the other sublines and infinity, of sizes s_i in {floor(m/t), ceil(m/t)} summing to m; A is their union. Let G_i, isomorphic to PGL_2(r), be the stabilizer of L_i.

1. *Lower bound inside one subline.* Identity (1) for G_i acting on L_i, and Cauchy-Schwarz over the r - 2 possible cross-ratios (they lie in F_r minus {0, 1}), give `sum_{g in G_i} (|A_i cap gA_i|)_4 >= (s_i)_4^2/(r-2)`. The part with |A_i cap gA_i| < sqrt m is at most sqrt m (s_i)_3^2.
2. *Upper bound on h_g.* For g in G_i: A_j cap gA_i is empty for j != i (A_j avoids L_i = gL_i); |A_i cap gA_k| <= 2 for k != i; and |A_j cap gA_k| <= 2 for j, k != i unless gL_k = L_j. Call such g bad. For good g, h_g <= ceil(m/t) + 2t + 2t^2 < m^(1-eta) for large m, because m/t <= m^(1-eta)/2 and t^2 = O(m^(2 eta)) with 2 eta < 1 - eta. Also h_g >= |A_i cap gA_i|.
3. *Bad elements and overlaps between stabilizers.* For distinct sublines, |G_i cap G_k| <= 2(r+1) once r >= 29. Proof: G_i cap G_k is a proper subgroup of G_i = PGL_2(r) that preserves L_k. It cannot contain PSL_2(r), whose orbits off L_i have size r(r-1) > r + 1. If it lies in a Borel subgroup fixing u and has order divisible by r, it contains all r translations fixing u; then L_k passes through u and, in a coordinate with u at infinity and L_i = F_r cup {infinity}, L_k = (F_r + d) cup {infinity} with d not in F_r, which no non-translation of the Borel subgroup preserves, so the order is r. Otherwise the subgroup is cyclic of order dividing r - 1, dihedral of order at most 2(r+1), or of order at most 60. Hence each G_i has at most 2t^2(r+1) bad elements, and sum_{i<j} |G_i cap G_j| <= t^2 (r+1).
4. *Total.* Summing over i and discarding small-overlap maps, bad maps and double counts, `sum_{sqrt m <= h_g < m^(1-eta)} (h_g)_4 >= sum_i [(s_i)_4^2/(r-2) - sqrt m (s_i)_3^2 - 2t^2(r+1)(s_i+1)^4] - t^2(r+1) m^4`. The main term is about t (m/t)^8/m = m^7 t^-7 >= 3^-7 m^(7-7 eta). The error terms are O(m^(6.5-5 eta)), O(m^5/t) and O(m^(5+2 eta)), all of smaller order when eta < 1/7. QED.

So at squares the near-subfield structure can be spread over t = m^eta subline stabilizers, each contributing overlaps of order m/t^2, which lands the excess inside [sqrt m, m^(1-eta)). The legitimate consequence: the next lemma is prime-specific, as the worker brief's rule requires. The cost: Theorem (3) did not isolate the square obstruction. What remains needs a prime-specific input in the intermediate range, where Bourgain's proposition gives nothing (it bounds only average richness above |U|^(1-delta)) and Lemma P falls short by m/K.

## 3. Square example and low range

- For A in F_r of size m = floor(0.99 r) inside F_{r^2}, each g in PGL_2(r) permutes the r + 1 points of the subline, so h_g >= 2m - (r+1). Confirmed; with m = 0.99 r this is about 0.98 m, above m^(1-eta) for large r, giving at least r(r^2-1), of order m^3, rich maps and a tail moment of order m^7. The subfield elements have square determinant in F_{r^2}, so they lie in PSL_2(r^2). Confirmed. At q = 961, A a 30-subset of F_31: every g with h_g >= 3 lies in PGL_2(31), with h in {28, 29, 30} for 26100, 3600 and 60 maps (total 29760 = |PGL_2(31)|), and M_4/m^6 = 20.46.
- For h <= 6, (h)_4 = (h-3)(h)_3 <= 3 (h)_3, so the range h <= 6 costs at most 3 (m)_3^2 <= 3 m^6; with the O(m^(11/2)) tail this leaves (4) with 0.49 m^6 for large p. Confirmed.
- **C1 (optional sharpening).** Applying (h)_4 = (h-3)(h)_3 to all h and subtracting gives `M_4 <= 3 (m)_3^2 + sum_{h_g >= 7} (h_g - 6)(h_g)_3`, so it suffices that `sum_{7 <= h_g < m^(1-eta)} (h_g - 6)(h_g)_3 <= 0.49 m^6`, slightly weaker than (4). The real slack is larger: the low range actually carries 0.60 to 0.72 m^6 at the primes tested, not 3 m^6, but bounding it sharply needs the same kind of estimate as the rest.

## 4. Numerical probe (finite evidence only)

Exact integer computation in the repository .venv (Python 3.12.11, numpy 2.3.5). Method: for each ordered triple T = (a, b, c) of A let f_T send a, b, c to infinity, 0, 1 and S_T = f_T(A); then |A cap g^-1 A| = |S_T1 cap S_T2| for g = f_T2^-1 f_T1, and each g with h_g = h arises from C(h,3) pairs (T1 increasing, T2 ordered). This is the report's Section 6 method in an equivalent form, with each g keyed by its normalized triple images. Counts for h = 0, 1, 2 follow from sum_g 1, sum_g h_g = m^2 p(p-1) and sum_g (h_g)_2 = (m)_2^2 (p-1). Every run checks sum (h)_3 = (m)_3^2 and sum (h)_4 = sum_z R(z)^2 (independent cross-ratio count); all checks passed.

Scratch directory (outside the repository; may be cleared): /private/tmp/claude-501/s/718020250587/scratchpad/r340-audit/

| File | SHA-256 |
|---|---|
| scripts/moebius_moment.py | 8458a542f5313d756cfa3e0d936dac6b8eb3f1cdb4fdd06f7066b6a977e9e572 |
| scripts/run_extra.py | 67e9697920085679f5e270fef30c7db09cb8cb2589909ea37db7567f988c4506 |
| scripts/run_probe.py | 1e703d093c0fe8072c4163bf8fee1c8016fd693af32b09798d4c464439c5e57a |
| scripts/scaling.py | 3a3d431bb78f6c3951c4d35b2183a31ba6bb4d04ad9f419fa1e7e245a7e8d9e4 |
| out/p1009.jsonl | e6e9b71d75401139d43d477633842ac9ba003108f4f6835aa2fba1343b664d02 |
| out/p1009_extra.jsonl | 13cf7f297141598b8f9830f8f38c458c05ae30770d71a8c7f60e35683fb1178d |
| out/p1009_probe.jsonl | a0f658e85f4b0cc879e51a14285d9b5159a0f3f3b0cb35c98332739bb2a706f3 |
| out/p2017.jsonl | 99e5b9cd553d156393cc0ad46e82cb9e86a78bf5c68473d697b5c458d51c0989 |
| out/q961.jsonl | a56cf96fff9b0c1d9f6b02fd34fe1d14ce8c48e7b9bddf1c3105b6bd9d41366b |
| out/scaling.jsonl | 286d61701750df38d7ab29223ceecb7f9e915c42df46dab7111885bb53418154 |

(p1009.jsonl was produced before two edits to moebius_moment.py that do not change results: the matrix-product chunk size, and appended helper functions. The jsonl files contain the full h-histograms and the sets.)

Columns: E = ordered bad pairs (fraction among m(m-1)); M_4/m^6; ratio to the random baseline (m)_4^2/(p-2); and the mass, divided by m^6, in h <= 6, in 7 <= h < m^0.99, in h >= m^0.99, and in the next lemma's window sqrt m <= h < m^0.99 (eta = 1/100).

**p = 1009, m = 31** (sqrt m = 5.57, so the range 7 <= h < sqrt m is empty and the window is h = 6..30; baseline 0.638 m^6; crude low-range bound 3 (m)_3^2 = 2.459 m^6):

| Set | E (frac) | M_4/m^6 | /baseline | h<=6 | 7..30 | h=31 | window 6..30 |
|---|---|---|---|---|---|---|---|
| random, seeds 1, 2, 3 | 484, 484, 446 (0.48 to 0.52) | 0.641, 0.642, 0.641 | 1.004 to 1.005 | 0.618 | 0.022 | 0.001 | 0.106 |
| interval 1..31 | 172 (0.185) | 0.763 | 1.195 | 0.619 | 0.139 | 0.005 | 0.253 |
| geometric progression 11^i | 462 (0.497) | 0.692 | 1.084 | 0.632 | 0.055 | 0.005 | 0.161 |
| 31 powers of an element of order 36 (no subgroup of order 31 exists) | 480 (0.516) | 0.745 | 1.168 | 0.640 | 0.100 | 0.005 | 0.233 |
| subgroup of order 28 plus 3 random points | 570 (0.613) | 0.732 | 1.146 | 0.651 | 0.079 | 0.001 | 0.222 |
| tabu near-clique, random starts (best of 8) | 172 (0.185) | 0.764 | 1.197 | 0.618 | 0.144 | 0.002 | 0.257 |
| earlier local search (5 seeds) | 190 (0.204) | 0.712 | 1.115 | 0.606 | 0.105 | 0.001 | 0.199 |
| annealed hill climb maximizing M_4, random start (15000 proposals) | 488 (0.525) | 0.649 | 1.017 | 0.618 | 0.030 | 0.001 | 0.117 |
| same, interval start | 172 (0.185) | 0.763 | 1.195 | (no improving move found) | | | |

The best near-cliques found have about 18.5 percent bad ordered pairs and are AP-like (max |A cap (A+d)| = 29). For them the Cauchy-Schwarz bound (2) evaluates to 0.32 m^6, far below the actual 0.76: at this size no set is close enough to a clique for (2) to bite.

**p = 2017, m = 44** (sqrt m = 6.63, window h = 7..42; baseline 0.726 m^6; crude low-range bound 2.611 m^6):

| Set | E (frac) | M_4/m^6 | /baseline | h<=6 | 7..42 | h>=43 |
|---|---|---|---|---|---|---|
| random, seeds 1, 2, 3 | 942 to 1010 (0.50 to 0.53) | 0.728 | 1.002 | 0.695 | 0.032 | 0.000 |
| interval 1..44 | 566 (0.299) | 0.861 | 1.186 | 0.684 | 0.174 | 0.003 |
| geometric progression 5^i | 944 (0.499) | 0.808 | 1.113 | 0.700 | 0.105 | 0.003 |
| 44 powers of an element of order 48 | 1126 (0.595) | 0.842 | 1.160 | 0.707 | 0.133 | 0.003 |
| subgroup of order 42 plus 2 random points | 914 (0.483) | 0.895 | 1.232 | 0.714 | 0.179 | 0.001 |
| local-search near-clique (5 seeds) | 418 (0.221) | 0.806 | 1.110 | 0.678 | 0.127 | 0.000 |

**Scaling of M_4/m^6** (cross-ratio count only, p = 509 to 32009, m = 22 to 177): random sets 0.541, 0.641, 0.728, 0.790, 0.843, 0.887, 0.914 (ratio to baseline 1.009 down to 1.0001; the baseline tends to 0.98); intervals 0.647, 0.763, 0.861, 0.915, 0.964, 0.992, 1.002 with ratio 1.206 falling to 1.096 and excess over the baseline about 0.11 to 0.135 m^6 up to m = 44, then falling to 0.088 m^6 at m = 177; geometric progressions ratio 1.095 falling to 1.019; the set of squares {i^2 : i <= m} ratio about 1.001.

**Square control, q = 961, m = 30**: 30-subset of F_31: M_4/m^6 = 20.46 (33 times the baseline); random 30-subset of F_961: 0.622 (ratio 1.005).

**Answers.** No tested set at a prime comes near 3.5: the maximum is 0.895 m^6 (1.23 times the random value), and the structured excess decays with m in the scaling runs. Where the moment sits: about 80 to 96 percent in h <= 6 (mostly h <= 5), 3 to 20 percent in 7 <= h < m^0.99, at most 0.7 percent at h >= m^0.99. The range 7 <= h < sqrt m is empty at both primes (it needs m >= 64, p about 4200). The next lemma's constant 1/5 is exceeded at p = 1009 by the interval, the tabu near-clique, the truncated subgroup and the subgroup-plus-points set (0.22 to 0.26), only because h = 6 lies inside the window at m = 31; at p = 2017 the window maximum is 0.179. This is finite evidence about small m, not about the asymptotic statements.

## 5. Novelty, filters and literature

**Record.** The target is not on the filter 13 restatement list. It is not C25 (an affine direction-multiplicity count). It is not a theta-strip obligation. It is strictly stronger than RNC (it constrains every m-set). Earlier rounds used cross-ratios and Moebius maps in other roles (R21, R22, R155, R180 cell and J-sum counts; research/mobius.md); none of them states this moment. Filter 1: the target fails at squares (Section 3). Filters 2 to 12 do not apply. The R339 audit lists "sum-product or energy bounds in F_p with no subfields" as unexhausted square-failing inputs, and this target is of that kind. So the target is new on record.

**Literature (public pages only; no repository content sent).**

| Reference | Finding |
|---|---|
| Bourgain, C. R. Math. 350 (2012) 793-796 | Proposition 1 as in 2.1; proof given as a sketch. The report's use is correct. |
| Stevens-de Zeeuw, arXiv:1609.06284v4, Bull. LMS 49 (2017) 842-858 | Theorem 4 as in 2.2. Correct use. |
| Rudnev, arXiv:1508.05142 | The Omega(\|A\|^2) distinct cross-ratio claim for \|A\| < sqrt p is in a withdrawn paper; the arXiv comment says the main proposition was false as stated and points to arXiv:1512.06613. (E1: the report cites it without noting the withdrawal; not load-bearing.) |
| Aksoy Yazici, Murphy, Rudnev, Shkredov, arXiv:1512.06613 | Abstract: n^(9/4) collinear triples for a Cartesian product of n points (sides below p^(2/3)). This corresponds to M_4 << m^(13/2), the Lemma P baseline. |
| Warren-Wheeler, arXiv:2107.12286, Discrete Comput. Geom. (2022) | Theorem 3 rich count \|T_k\| << \|A\|^4 \|B\|^3/k^5 + \|A\|^2 \|B\|^2/k^2 needs \|A\|^3 \|B\|^2 <= p^2, i.e. m <= p^(2/5) here: report confirmed. Theorem 2's rich count needs \|P\| <= p^(15/26) and P = A x A has about p points: also inapplicable. Their proof method nevertheless gives Lemma P for k >= C sqrt m. |
| Solymosi-Tardos, SoCG 2007 | As cited by later papers (I did not read the original): O(\|A\|^6/k^5) k-rich Moebius transformations over C, which gives an O(\|A\|^6) cross-ratio energy over C. |
| Rudnev, arXiv:1705.01830 | Distinct cross-ratios over C and R only (exponent 2 + 2/11); nothing over F_p. |

I found no published bound giving the intermediate range, no bound of order |A|^6 for the cross-ratio energy in F_p at |A| about sqrt p, and nothing showing the target false at primes. Over F_p the best I can locate or derive is m^(13/2). The target is the F_p analogue, at the critical size and with an explicit constant, of a bound known over C. This is a search finding, not a proof of absence.

## Corrections (summary)

- A1. eps_0 may be any value below about 0.0091 (optional).
- B1 to B4. Bourgain's proof is a sketch; padding unnecessary; read the Dickson step as "contained in"; eta is ineffective and invisible at testable sizes.
- C1. Optional weaker sufficient form of (4): sum over 7 <= h < m^(1-eta) of (h-6)(h)_3 <= 0.49 m^6.
- **Q (substantive).** The claim that the intermediate bounds need not fail on squares is false: Proposition Q. The next lemma and (4) fail at every large square for each fixed eta < 1/7.
- **D1 (substantive, stop rule).** The stop rule lets the campaign continue if a round proves "a strictly smaller exponent than the trivial triple-count estimate on a fixed power-width subinterval". Lemma P already does this with known tools: on [m^a, m^b] with 1/2 < a < b < 1 and a + b > 1 it gives m^(7-a) < m^(6+b). The rule can therefore never fire on that branch. A sound continuation criterion must beat Lemma P, e.g. o(m^6), or an exponent below 7 - a, on a fixed power-width subinterval of [sqrt m, m^(1-eta)).
- E1. Rudnev arXiv:1508.05142 is withdrawn.

## Judgment

**Is the first step proved?** Yes. Theorem (3) is proved, given Bourgain's Proposition 1 (published with a sketched proof) and Stevens-de Zeeuw Theorem 4. Its cutoff eta is ineffective, and it removes a slice of size O(m^(11/2)) = o(m^6) of the moment.

**Effect on recorded obligations.** Nothing is removed or weakened in the sense of docs/ROUND_REVIEW.md. The round adds a new sufficient criterion for RNC that is strictly stronger than RNC (effect `reformulated` for the RNC line, B4/C24 structured half), plus a proved partial result on that new criterion only (Theorem (3)), plus finite evidence. RNC, M1, U(c) and C24 are exactly as open as before. By the ROUND_REVIEW rule, this round makes no progress.

**Is the target well chosen?**

- Plausibly true at primes: yes. Random sets give about 0.98 m^6 asymptotically. Intervals, progressions and subgroup-like sets add excesses that shrink relative to m^6 in the runs up to p = 32009. The maximum observed is 0.895 m^6. Near-cliques are the only known mechanism above 3.5, and that is the point of the target.
- False at squares: yes, for the stated reason, and also in the intermediate range (Proposition Q), contrary to the report.
- Pays toward (G) only through RNC: yes. RNC is a barrier input for the structured half of C24, not a sufficient statement for (G).
- Difficulty: the target implies an O(m^6) cross-ratio energy bound at |A| about sqrt p, with an explicit constant. The best F_p bound I can find or derive is m^(13/2) (Lemma P; AYMRS collinear triples). The next lemma needs, for K in [sqrt m, m^(1-eta)), a count of K-rich maps better than the known m^7/K^5 by roughly a factor m/K, in a range where Bourgain's expansion gives nothing. Proposition Q shows that this improvement must be prime-specific.
- Budget and stop rule: two rounds for an open power-saving problem of this kind is not a realistic budget. The stop rule is unsound as written (D1).

**Recommendation: stop the campaign now in its current form.** The next lemma has no named technique, and its stated continuation clause is already met by known bounds, so the campaign could not stop on that clause. Record the target (with corrections A1, Q, D1), Theorem (3), Lemma P and Proposition Q as the state of this line.

If the user nevertheless wants one more round on this target, I would dispatch only the minimal prove-or-barrier question at the edge of the proved range, with a sound stop rule:

> **Lemma (next slice below Bourgain).** Let p = 1 mod 4 be prime, m = floor(0.99 sqrt p), A in F_p with |A| = m, h_g = |A cap gA| for g in PGL_2(p), and eta the constant of Theorem (3). Prove that there are absolute constants eta' with 2 eta < eta' < 2/7 and epsilon > 0 such that `sum_{m^(1-eta') <= h_g < m^(1-eta)} (h_g)_4 <= m^(6-epsilon)` for all large p. Alternatively, prove that no argument using Bourgain's Proposition 1 as a black box together with point-line incidence bounds can give o(m^6) on any such slice. Known: Lemma P gives m^(6+eta'). The statement fails at squares: run the construction of Proposition Q with m^eta < t < m^(eta'/2), so that every overlap inside one subline is below m^(1-eta) and the mass below m^(1-eta') is negligible; the slice then carries about m^7/t^7, which is much larger than m^6. Stop rule: stop the campaign unless the round proves a bound o(m^6) on a fixed power-width slice. Bounds that only improve the trivial K m^6 estimate do not count, because Lemma P already does that.

Even success there would not reach the range [7, m^(1-eta')) that (4) requires. I expect this round to end in a barrier or an inconclusive result, and I would not spend more than one round on it.

Levels, kept separate:

- Proved in the report and confirmed here: identity (1), the implication to RNC, Theorem (3) (given the cited theorems), the square example, the low-range bound.
- Proved here (auditor additions): Lemma P (given Stevens-de Zeeuw Theorem 4), Proposition Q, the eps_0 range in A1, the sharpened form C1.
- Exact finite: all numbers in Section 4 (integers; exact identity checks passed).
- Heuristic or search: the hill-climb and tabu searches (lower bounds on what sets can do, not maxima), and the literature search.
- Assessment: the verdict table and this judgment.
