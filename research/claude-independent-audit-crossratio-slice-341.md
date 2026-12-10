# R341 independent audit, line C: the cross-ratio slice lemma

Auditor: a fresh Claude Opus subagent launched by the Paley coordinator for round 341, line C. I took no part in the round. This is an agent audit. It is not human acceptance and not mathematical certification.

Candidate audited: research/gpt-crossratio-slice-341.md, SHA-256 7e62b00e14f0878b500e51806027c82e0996b0bc66903e330130fe3e16aab96b. From its heading "## 1. Verdict" on, the text is byte-identical to coordination/drafts/round-341-gpt-crossratio-slice-raw-output.md (SHA-256 978909c7b74943c16d736229fd79c3ac6e28b34ed02029275cb052c23ae50b05). Worker brief: coordination/missions/round-341/gpt-crossratio-slice-341.brief.md (f50aadeb...). Audit brief: coordination/missions/round-341/audit-c-341.brief.md (e5d9268a...). Background read: research/gpt-campaign-target-340.md and research/claude-independent-audit-campaign-target-340.md (Lemma P, Proposition Q, correction D1).

Notation as in the report: p prime, m = floor(0.99 sqrt p), A in F_p with |A| = m, h_g = |A cap gA| for g in PGL_2(p), (h)_4 the falling factorial, k = m/K the richness level.

## Verdict table

| Claim | Verdict |
|---|---|
| 1. Outcome (A): dyadic claim (1) with a = 21/1000, s = 1/1000 (condition 46a + 9s < 1), hence the slice bound (11) `sum_{h_g >= m^(1-21/1000)} (h_g)_4 <= m^(6 - 1/2000)` for all large p, from PRNRW Theorem 2.3, Stevens-de Zeeuw Theorem 4 and audit Lemma P | **Confirmed with minor corrections.** I find no gap. Every cited statement matches its source, every size hypothesis holds at m about sqrt p, every exponent checks, and the product lemma was also verified by exhaustive computation on full pencils. Corrections F1 to F5 below are presentational or about scope; none affects the conclusion. |
| 2. Regime II: a = 1/30 (29a + 9s < 1) using Lewko arXiv:2609.27023 Theorem 1, Miao-Xie arXiv:2609.35190, Zhi arXiv:2611.26661 Lemma 2.1 | **Confirmed, conditional on Lewko's Theorem 1 (prime-field case), an unrefereed preprint.** All three preprints exist with the stated content. Zhi's Lemma 2.1 is a short consequence of Lewko's theorem that I checked line by line; Miao-Xie is not used in any step. |
| 3. Mechanism: pencils extracted from rich maps; three pencils with two separators; product law with point mass <= 2 D^-3 outside an exceptional event of mass O(rho + 1/D); path lower bound E h_W >> m/K^5 | **Confirmed.** Product lemma (7) checked by hand and by exact enumeration in PGL_2(p) for p = 31, 61, 101 (fibres <= 2 after at most 4 exclusions in every good-separator trial). |
| 3'. Square control (Section 4: the distinction at squares is in "finding the large pencils, bounding the point-image probabilities, and bounding the number of rich product outputs") | **Confirmed with correction F3.** The proofs of all three inputs fail at q = r^2, but in both square counterexamples (subfield set, Proposition Q) the pencil extraction (2) and the point-image bound (6) remain true as statements. The only step whose statement is false at those squares is the rich-count input in (9): Lemma P (regime I) or Zhi's Lemma 2.1 (regime II). |
| 4. Line plan: line continues under the stop rule; open ranges `7 <= h < sqrt m` and `sqrt m <= h < m^(29/30)`; next lemma on `[m^(24/25), m^(29/30))` | **Confirmed with correction F4.** The stop rule is met by regime I alone (published inputs). The open range `[7, m^(29/30))` presupposes regime II; on published inputs only, it is `[7, m^(1-a))` for any fixed a < 1/46. The next lemma is well posed. |
| Effect on the record | Estimate (4) of R340 (the open obligation of this line) is **weakened**: its range shrinks from `[7, m^(1-eta))`, eta ineffective, to `[7, m^(1-21/1000))` with the same budget 0.49 m^6 (published inputs), or `[7, m^(1-a))`, any a < 1/29 (with Lewko). RNC, M1, U(c), C24 and (G) are unchanged. |

## 1. Source checks (public pages only; no repository content sent)

**Petridis, Roche-Newton, Rudnev, Warren, "An Energy Bound in the Affine Group", arXiv:1911.03401v2 (6 May 2020), IMRN 2022 (2), 1154-1172.** Read from the arXiv PDF.

- Theorem 2.1: A a finite set of affine transformations, no line containing more than M points of A, no vertical line more than m points of A (coordinates (g_1, g_2) for x -> g_1 x + g_2). In characteristic p assume m|A| <= p^2. Then max{E(A), E*(A)} << m^(1/2) |A|^(5/2) + M |A|^2, where E(A) = #{(g,h,u,v) in A^4 : g^-1 h = u^-1 v}. The report's statement (with V for the vertical occupancy and the condition VL <= p^2) is accurate.
- Theorem 2.3: |A| = n, k non-horizontal non-vertical lines meeting A x A in at least alpha n points, n^(-1/2) << alpha <= 1, and in characteristic p also p >> max{k, alpha^-2 n}. With C = 16 over F_p: either >> alpha^C n^-2 k^3 of the lines are parallel, or >> alpha^(C/2) n^-1 k^2 are concurrent. The report's statement (with L for the number of lines) is accurate.

**Lewko, "A Szemeredi-Trotter Theorem in Arbitrary Fields", arXiv:2609.27023** (v1 22 Sep 2026, v3 7 Oct 2026). Theorem 1: P a finite point set, L a finite set of distinct affine lines, m = |P|, n = |L|. In characteristic p, I <= 3(mn)^(2/3) + m + n + 2mn/p; if k = F_p, I <= 3(mn)^(2/3) + m + n + mn/p for all m, n. The report quotes the F_p form correctly. Unrefereed; the author states that the inequalities are formalized in Lean (I did not check the formalization).

**Miao and Xie, "The Szemeredi-Trotter Estimate in Finite Field with its Applications", arXiv:2609.35190** (v1 28 Sep 2026, v2 30 Sep 2026). Exists; abstract claims a sharp Szemeredi-Trotter estimate over prime fields. Not used in any step of the report.

**Zhi, "Moebius expansion and pointwise energy transfer over arbitrary fields", arXiv:2611.26661v1** (19 Nov 2026). Lemma 2.1: for S in F with |S| = M, i(g) = #{x in S : g(x) in S} (this is h_g), and k >= C(1 + M^2/p): #{g : i(g) >= k} << M^6/k^4. The proof pins a pair (a, b), moves both points to infinity, applies Lewko's bound to h distinct lines on an (M-1)^2 grid, absorbs the linear terms when k >= C(1 + M^2/p), gets h << M^4/k^3 per pin, and divides the pin count by k. I checked each step; it is correct given Lewko. The report's statement is accurate.

**Stevens-de Zeeuw Theorem 4 (arXiv:1609.06284)** and **audit Lemma P**: as read and proved in the R340 audit, Section 2.2 and 2.3. I rechecked Lemma P's derivation; it is correct. A search summary reports that Rudnev-Wheeler, arXiv:2104.10534, state the same intermediate bound O(|A|^7/k^5) for |A| < sqrt p and k > sqrt|A|; I did not read that paper, and nothing depends on it.

Not checked and not load-bearing: Rudnev-Shkredov Theorem 8, Shkredov, Rudnev-Wheeler, Warren-Wheeler, MPRRS (Section 2 of the report, context only).

## 2. The proof of the dyadic claim, step by step

Assume N = |S| >= m^(2-s) K^4 with every g in S k-rich, 1 <= K <= m^a.

**Pinning (3.2).** Sum over pins (x, y) in A^2 of #{g in S_0 : g(x) = y} = sum h_g >= k N/2, so some pin carries >= kN/(2m^2) = m^(1-s) K^3/2 maps. Conjugating x and y to infinity gives distinct affine maps (non-horizontal, non-vertical lines) with >= k - 1 points on X x Y, |X|, |Y| <= m - 1. Correct.

**Extraction, regime I.** U = X cup Y, n = |U| in [m - 1, 2m - 2], alpha = (k-1)/n in about [1/(2K), 1/K]. Hypotheses: alpha >> n^(-1/2) since K <= m^0.021; p >> L since L <= m^(1-s+3a) = m^1.062; p >> alpha^-2 n = O(K^2 m). Parallel alternative: alpha^16 n^-2 L^3 >> K^-16 m^-2 m^(3-3s) K^9 = m^(1-3s) K^-7; concurrent: alpha^8 n^-1 L^2 >> m^(1-2s) K^-2. So D_I = c m^(1-3s) K^-7. Parallel lines in the pinned coordinates are affine maps with a fixed slope, a coset of the translation group fixing infinity; concurrent lines through (x_0, y_0) are maps with x_0 -> y_0 that also fix infinity, a coset of a split torus. Back in the original coordinates both are cosets of conjugates. Correct.

**Extraction, regime II.** (3): r(y) = #{(f, x) : f(x) = y}, sum_y r(y) >= L(k-1), Cauchy-Schwarz over |Y| <= m, and f_1(x_1) = f_2(x_2) iff x_1 = f_1^-1 f_2 x_2, so sum r(y)^2 <= sum_u w(u) i_X(u). Correct. Lewko with |P| = |X|^2 <= m^2: t N <= 3(m^2 N)^(2/3) + m^2 + N + (m^2/p) N, m^2/p < 1, so N << m^4/t^3 + m^2/t << m^4/t^3 for C <= t <= m. With t_0 = (k-1)^2/(2m) about m/(2K^2), the part i <= t_0 contributes at most t_0 L^2, half of the left side; Cauchy-Schwarz and dyadic summation give sum_{i > t_0} i^2 << m^4/t_0, hence E >> L^4 k^6/m^7. Correct. PRNRW Theorem 2.1 with VL <= L^2 << p^2: V >> L^3 k^12/m^14 = m^(1-3s) K^-3 or M >> L^2 k^6/m^7 = m^(1-2s). A vertical line in (u, v) coordinates is a fixed slope; v = bu + c is the condition -b -> c. So D_II = c m^(1-3s) K^-3. Correct.

**Greedy decomposition.** While |T| < N/2 the residual has >= N/2 maps and the pinning gives the same L. mu = (unif(T) + unif(T^-1))/2 is symmetric, supported on k-rich maps, and a mixture of uniform measures on blocks of size >= D (inverses of cosets of conjugates are cosets of conjugates). Correct.

**Separators (6).** For any u, v in P^1(F_p), the k-rich maps with g(u) = v become >= (k-1)-rich lines on a product of two sets of size <= m. Stevens-de Zeeuw Theorem 4 with a = b = m and ell >= m lines needs a b^2 <= ell^3 and a ell << p^2; testing at most m^2 lines gives m ell <= m^3 << p^2 and the bound (k-1) ell << m^(5/4) ell^(3/4) + ell, so ell << m^5/k^4 = m K^4 = o(m^2), which also rules out the truncation. Dividing by |T| >= N/2 gives rho = O(m^(-1+s)); inversion swaps u and v. Correct.

**Product lemma (7).** Write block 1 inside H_1 d_1, block 5 inside d_3 H_3, the middle block on a projective line through a rank-one R, b(z) = d_1 g_2 z g_4 d_3, W = h_1 b(z) h_3. With l_1, l_2 the left eigen-covectors of H_1 and v_1, v_2 the eigenvectors of H_3 (repeated in the unipotent case), J(B) = l_1(B v_1) l_2(B v_2)/det B is invariant under B -> h_1 B h_3 (the two eigenvalues multiply to the determinant on each side) and projectively well defined. With R = x y^T, l_i(b(R) v_j) = l_i(d_1 g_2 x) (y^T g_4 d_3 v_j); each factor vanishes only under a point-image condition on g_2 or g_4 with points fixed by the conditioning, so the bad-separator probability is <= 4 C rho by (6). For good separators N(z) - J(W) det b(z) is a nonzero binary quadratic form (it is N(R) != 0 at R), so at most two middle parameters per W. After excluding the at most four z with some l_i(b(z) v_j) = 0 (each a linear form nonzero at R), the fixed-point sets of H_1 and b H_3 b^-1 are disjoint, so their intersection is trivial and (h_1, h_3) is unique. Hence ||nu_good||_inf <= 2 D^-3 and ||nu_bad||_1 << rho + 1/D. Correct, and field-general.

Exact check (research/paley-341-audit-crossratio-product.py): random full pencils of both types in PGL_2(p) at p = 31 (300 trials), 61 (150), 101 (40), all products enumerated. In every good-separator trial the largest fibre is 2 after the exclusions; without the exclusions it can be p (when both outer pencils are translation pencils, one middle element gives a whole coincident family), which is exactly what the 4/D term pays for. Bad separators occurred in 23/300, 6/150, 0/40 trials, consistent with O(1/p).

**Lower bound (8).** P(x, y) = Pr_mu[g(x) = y] is symmetric (mu is), substochastic, with total mass E_mu h_g >= k. Deleting vertices of current row sum < 1/(4K) removes < 2/(4K) each, at most m/(2K) in all; the rest has mass >= m/(2K) and minimum row sum >= 1/(4K), so five-step paths inside A carry >= m/(2K) (4K)^-4, and E h_W = sum_{x in A} Pr[W x in A] is at least that. Correct.

**Comparison (9), (10).** E h_W <= m ||nu_bad||_1 + C sqrt m + integral over t >= C sqrt m of min(1, 2 D^-3 C' m^7/t^5) dt << m(rho + 1/D) + sqrt m + (m^7/D^3)^(1/5) in regime I, and similarly with Zhi's m^6/t^4 above t >= C in regime II. Against m/K^5:

- rho K^5 = m^(-1+s+5a) -> 0; K^5/D_I = m^(-1+3s+12a) -> 0; K^5/D_II = m^(-1+3s+8a) -> 0; sqrt m K^5/m -> 0 since 5a < 1/2.
- Regime I: (m^7/D_I^3)^(1/5) K^5/m = (m^(-1+9s) K^46)^(1/5); with K <= m^a this is <= m^((46a+9s-1)/5) = m^(-0.005) at a = 21/1000, s = 1/1000 (46a + 9s = 0.975).
- Regime II: (m^6/D_II^3)^(1/4) K^5/m = (m^(-1+9s) K^29)^(1/4); 29/30 + 0.009 = 0.97567 < 1.

The contradiction holds for all sufficiently large p. Correct.

**Dyadic summation (11).** Each [k, 2k) with k >= m^(1-a) contributes <= (2k)^4 m^(2-s) (m/k)^4 = 16 m^(6-s); there are about a log_2 m such intervals, and 16 a log_2 m m^(6-1/1000) <= m^(6-1/2000) for large m. Correct.

**Corrections and remarks (none changes a conclusion).**

- **F1 (thresholds).** The final inequality has margin m^(-0.005) (regime I) and must beat products of absolute constants (c in D, C' in Lemma P, the factor 512 in (8), the constants in Theorem 2.3); the summation needs m^(1/2000) > 16 a log_2 m. "Sufficiently large" is therefore astronomically large. The constants are effective in principle, unlike Bourgain's delta, but nothing here says anything at testable primes.
- **F2 (where eta enters).** The proof never uses Bourgain's Proposition 1 or eta. Claim (1) covers every h_g >= m^(1-a), so for this slice it supersedes R340 Theorem (3) with explicit exponents (its count m^(2-s) K^4 is weaker than Theorem (3)'s O(m^(3/2)) on the top range, but the moment bound is what matters). The phrase "for the original eta <= 1/100" is right but understated: the conclusion needs only 2 eta < 21/1000 for the slice to be nonempty, and the tail above m^(1-a) no longer needs eta at all.
- **F3 (square control).** See Section 3.
- **F4 (open ranges).** "Open ranges 7 <= h < sqrt m and sqrt m <= h < m^(29/30)" holds only with regime II (Lewko). On published inputs only, the remaining range of (4) is [7, m^(1-a)) for any fixed a < 1/46 (choosing s < (1 - 46a)/9), not [7, m^(29/30)).
- **F5 (labels).** The report labels (1) for regime II as [P]; it is [P] given the [C] preprint input Lewko Theorem 1 (and Zhi Lemma 2.1, itself a consequence). PRNRW Theorem 2.3 is cited as "Theorems 2.1 and 2.3 in the arXiv numbering"; the arXiv v2 numbering matches what is used.

## 3. Square control

The slice bound is false at q = r^2 (subfield example; Proposition Q with m^eta < t < m^(eta'/2)). The proof does not survive there, and the failing steps are as follows.

- Proofs that fail at q = r^2 (characteristic r about m): PRNRW Theorem 2.3 needs r >> L, but L is about m^(1-s) K^3 > r; Stevens-de Zeeuw in (6) needs a ell << r^2 about m^2, false for ell >= m; Lemma P needs the same; Zhi's Lemma 2.1 needs k >= C(1 + m^2/r), about C m; Lewko's (4) is stated over F_p only and the general form has mn/r about m.
- Statements that are false at q = r^2: only the rich counts used in (9). In the subfield example (A a 0.99 r-subset of F_r) the rich maps are PGL_2(r), about m^3 maps with h about 0.98 m, against Lemma P's m^2 and Zhi's m^2. In Proposition Q (t sublines, s_i about m/t points each) about t r^3 maps have h about m/t^2, against m^7/(m/t^2)^5 = m^2 t^10, false once t^9 < m.
- Statements that remain true at those squares: in both examples the pinned rich maps contain affine subgroups of F_r of size about r^2, whose slope classes are pencils of size about r >= D, so (2) and (5) hold; the point-image probability is |coset of a stabilizer| / |PGL_2(r)| about 1/r <= m^(-1+s), so (6) holds; (7) and (8) are field-general.

So the decisive prime-specific input is the rich-count bound of Lemma P (or Zhi), applied to the spread-out product law. This is consistent with the brief's requirement: the proof uses an input that fails at squares, and the step that breaks is identified. The report's Section 4 sentence is correct as a statement about proofs but overstates where the counterexamples live (F3).

## 4. Numerical sanity (finite evidence only)

Script research/paley-341-audit-crossratio-richcount.py (hash in the table at the end of this section), exact integer histograms of h_g over all of PGL_2(p) by the R340 audit's triple-normalization method; every run checks sum_g (h_g)_3 = (m)_3^2 exactly (all checks passed). N(K) = #{g : h_g >= ceil(m/K)}.

What this can show: whether small structured sets already have counts far above the scale m^2 K^4. What it cannot show: anything about claim (1), whose range K <= m^(21/1000) is K <= 1.07 at m = 31 and K <= 1.08 at m = 44 (only the trivial K = 1), and whose thresholds (F1) are astronomically large.

Largest N/(m^2 K^4) over the tested sets (interval; geometric progression; subgroup of order 28 (p = 1009) or 42 (p = 2017) plus random points; first m powers of an element of order 36 or 48; two-dimensional progression; Farey-type set {i/j}; random; the R340 near-cliques):

| p, m | K = 1 | 1.25 | 1.5 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|---|---|
| 1009, 31 | 0.0021 (N = 2) | 0.031 (72, truncated cyclic group) | 0.015 | 0.0085 (130, tabu near-clique) | 0.022 | 0.105 (25928, interval) | 0.32 (398164, subgroup + points) |
| 2017, 44 | 0.0010 (N = 2) | 0.020 (96, truncated cyclic group) | 0.0098 | 0.0088 (274, interval) | 0.0078 | 0.044 (21772, interval) | 0.12 |

For K <= 3 every tested set has N(K) below 0.031 m^2 K^4, and the ratio is smaller at m = 44 than at m = 31. Also N/(m K^5), the scale of the Solymosi-Tardos bound over C, stays below 0.82 for K <= 4 at both primes. For K >= 4 (h <= 11) the counts are dominated by generic small overlaps (random sets have tens of thousands such maps), outside any asymptotic regime. The top-range moment sum_{h >= m/2} (h)_4 is at most 0.033 m^6 (p = 1009) and 0.031 m^6 (p = 2017). Nothing contradicts claim (1) in spirit; nothing confirms it.

Outputs (scratchpad, may be cleared): /private/tmp/claude-501/s/543937361803/scratchpad/out/p1009.jsonl (cf5a356f...), p2017.jsonl (00415fec...), p1009.txt (e287c414...), p2017.txt (d5495604...). The jsonl files contain each set and its full histogram.

| Script | SHA-256 |
|---|---|
| research/paley-341-audit-crossratio-richcount.py | e9eccfba020da6e32b497c4c121b27d3e467fbb7acca4b9b6014b615ac85f01b |
| research/paley-341-audit-crossratio-product.py | 9721f73da275d1bec5108957e06d8d1390aec5e5bc552291d1c625969f9fca3e |

## 5. Stop rule and effect on the record

**Stop rule.** The fixed rule continues the line only on o(m^6) over a fixed power-width slice of [sqrt m, m^(1-eta)). Regime I gives m^(6-1/2000) on [m^(1-21/1000), m^(1-eta)), a slice of power width at least 21/1000 - 1/100 = 0.011. Met, on published inputs alone.

**Is it already known?** Not by the bounds I can find. Lemma P gives m^(6+a) on that slice. Zhi's Lemma 2.1 (preprint) gives O(m^6) per dyadic level, hence O(m^6 log m), not o(m^6). Bourgain's Proposition 1 covers only h >= m^(1 - delta/2) with an ineffective delta; it would cover this slice only if delta >= 0.042, which nothing known guarantees. I found no published power saving below m^6/k^4 for rich Moebius maps in F_p at |A| about sqrt p. The round therefore does not merely restate known bounds. (Search finding, not proof of absence.)

**Obligations (docs/ROUND_REVIEW.md).** The open obligation of this line is R340's estimate (4): sum_{7 <= h_g < m^(1-eta)} (h_g)_4 <= 0.49 m^6. Since the low range and the tail above m^(1-a) now cost 3 m^6 + o(m^6), the target M_4 <= 3.5 m^6 follows for large p from (4'): sum_{7 <= h_g < m^(1-a)} (h_g)_4 <= 0.49 m^6, with a = 21/1000 (published) or any a < 1/29 (with Lewko). (4) implies (4'), so (4) is **weakened** (smaller range, same budget, and the ineffective eta drops out of the chain). Hypotheses unchanged: p prime, m = floor(0.99 sqrt p), every A in F_p with |A| = m, all large p. RNC is the paying statement and is **unchanged**; M1, U(c), C24 and (G) are unchanged. Finite evidence in Section 4 is evidence only.

**Proposed next lemma.** "sum_{m^(24/25) <= h_g < m^(29/30)} (h_g)_4 <= m^(6 - eps_1)" is well posed and fails at squares (Proposition Q with t about m^(1/50)). It presupposes Lewko for its upper endpoint; on published inputs the matching statement starts at m^(1-a), a < 1/46. Known tools there: Lemma P gives m^(6+1/25); Zhi gives O(m^6 log m); the present mechanism gives the factor m^(29/25 - 1 + 9s) before the fourth root in (10), which is > 1, so no contradiction. The report's own limit is right: with five independent steps the method stops at K^29 m^(9s) about m, and saving one step (four steps) gives 25, exactly the endpoint and not past it. Covering the whole remaining range [sqrt m, m^(1-a)) needs a rich count essentially sharper than m^6/k^4 or a much larger pencil size; this method's exponent is capped at 1/29.

## 6. Context: line B

Line B claims RNC by another method (not audited here). If RNC were proved, line C's target M_4(A) <= 3.5 m^6 would lose its only payoff in the record (RNC; the target was chosen as a sufficient criterion for RNC and is strictly stronger). The slice lemma would remain a genuine incidence result (a power saving below the m^6/k^4 count for rich Moebius maps near k about m, at primes, failing at squares), but further rounds on line C would not move (G) and should then stop.

## Judgment

**Is the slice lemma proved?** Yes, on published inputs, as far as I can check: claim (1) with a = 21/1000, s = 1/1000, and the slice bound (11) with epsilon = 1/2000, for all sufficiently large primes, given PRNRW Theorem 2.3 (IMRN 2022), Stevens-de Zeeuw Theorem 4 (Bull. LMS 2017) and Lemma P (a short consequence of the latter). I looked for the error and did not find one: the citations match their sources, all size hypotheses hold with room, the product lemma is right (and checked exhaustively on full pencils), and the exponent arithmetic is right. The square obstruction is located at the rich-count input of (9), as it must be. The stronger regime a = 1/30 is proved conditionally on Lewko's unrefereed Theorem 1.

**Caveats.** This is an agent audit of an argument written by another agent in one call; a short argument with this strength, built from published tools, deserves a second independent check, ideally by a specialist, before it is relied on. The thresholds are astronomically large. The result covers only the top range h >= m^0.979 of (4); the rest, [7, m^0.979), is as open as before, and this method cannot pass exponent 1/29.

**Effect:** (4) weakened (range), stop rule met, RNC unchanged. **Recommendation:** accept regime I as a weakening of (4) with corrections F1 to F5; record regime II as conditional on Lewko arXiv:2609.27023 Theorem 1. Continue the line only if the coordinator wants the next slice for its own sake: the method's ceiling (1/29) means that line C cannot reach [7, sqrt m) or most of [sqrt m, m^(29/30)) by this route, and if line B's RNC claim survives audit, line C should stop.

Levels, kept separate:

- Proved in the report and confirmed here: claim (1) and (11) in regime I; regime II conditional on Lewko.
- Proved here (auditor): the line-by-line checks of Section 2, the square-control localization of Section 3, the weakening of (4) in Section 5.
- Exact finite: Section 4 tables; the product-lemma enumeration.
- Heuristic or search: literature novelty, the remark on Rudnev-Wheeler, the context paragraph on line B.
