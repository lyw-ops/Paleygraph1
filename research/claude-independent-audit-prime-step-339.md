# R339 independent audit: the prime step, milestone (G)

Auditor: a fresh Claude Opus subagent, launched by the Paley coordinator for round 339. I did not take part in the round. This is an agent audit. It is not human acceptance and not mathematical certification.

Candidate audited: research/gpt-prime-step-339.md, SHA-256 16d4b947ba9777631f2ee054c40184cf14f42330508623191cfa104cdaceb8ec. Below its rule the text agrees with coordination/drafts/round-339-gpt-raw-output.md (the only difference is one leading blank line). Brief answered: coordination/missions/round-339/gpt-prime-step-339.brief.md. Audit brief: coordination/missions/round-339/audit-339.brief.md.

Scripts (session scratchpad, not in the repository; repository .venv Python, numpy 2.3.5, scipy):

| Script | SHA-256 | Purpose |
|---|---|---|
| prime_test.py | 0551bffea439b61c693291bbf6b6bb1a0209f72e651b4716d893280ec152c907 | exact integer conflict count at a prime |
| square_test.py | 0445314d5377b4bd5eadc8912821e1ea5036e09c9f418c4d5411071b17a628cd | the same count over F_{r^2} |
| minscan.py | 2cbda83f935f5bdddf4e62610358af008b62cf5ae453bb9afa6ed23ad27661ec | minimum count at all primes p = 1 mod 4 below 1200 |
| small_cap.py | c156b9e4e0d02d693b5f8b4209f702a6fd83b02364db7b3eef64b7aeeafb74ed | small-order code maxima (HiGHS MILP, witnesses re-verified in integers) |
| theta_lp.py | 232aeb000d858f8d115da4a67e48b007183bd4767f75702e4263dae96b5c7675 | floating circulant theta LP (sanity check only) |

They lived in /private/tmp/claude-501/s/666787715413/scratchpad/audit-339/ and may be cleared by the system.

## Verdict table

| Item | Claim | Verdict |
|---|---|---|
| 1 | Literature: finite LP/SDP bounds exist, no published proof of (G) or of a uniform fixed-factor local-theta saving | Confirmed with corrections (C1, C2, C3) |
| 1' | p = 13: H = C_6, 1 + theta_+ = 3 < sqrt 13 | Confirmed; correction C4 (it is vacuous as evidence) |
| 2 | Formula (1): for large q, codes keeping >= 8192 sqrt q words of the normalized line have optimum exactly n/2 + alpha(H), over every field q = 1 mod 4 | Confirmed, with minor corrections C5 to C7 (constants conservative; the threshold makes (1) vacuous below q about 1.07 * 10^9) |
| 2' | Consequence: a fixed-gain C18 code keeps fewer than 8192 sqrt p words of every normalized line | Confirmed; scope note C8 (a barrier only for near-line constructions) |
| 3 | p = 4001, a = 3: the minimum count exceeds 200 | Confirmed: minimum 216, attained at 12 admissible pairs |
| Novelty | Extension of R204's line rigidity from matchings to codes | Extension, not a restatement; tools on record (R203, R204); pays nothing |

## 1. Section 3 of the report, step by step

Notation as in the report: q = 1 mod 4 an odd prime power, r = sqrt q, n = (q-1)/2, a a nonsquare, L = {(x, ax+1) : x, ax+1 in Q}. A code is an independent set of H boxtimes H on Q^2; two distinct words conflict when in each coordinate they are equal or have square difference.

**Independence of L and of L union (I x {1}).** Two line words have differences d and ad, of opposite characters, so they never conflict. The second coordinates of L are the y in Q with chi(y-1) = -1; there are n - 1 - (q-5)/4 = (q-1)/4 = n/2 of them. For a line word (x, ax+1) and (i, 1): the second difference is ax, a nonsquare, so no conflict even when x = i. (i, 1) is not on L because ax + 1 = 1 forces x = 0. Words in column 1 conflict exactly when their first coordinates are adjacent, so I x {1} needs I independent in H. Confirmed: |L union (I x {1})| = n/2 + alpha(H).

**Inequality (4).** For an outsider (u, v) in Q^2 put t = (v-1)/a; v != au + 1 gives t != u. For x in S \ {u, t}, the second difference is a(x - t), so a conflict occurs exactly when chi(x-u) = 1 and chi(x-t) = -1. Independence makes (1 + chi(x-u))(1 - chi(x-t)) vanish on S \ {u, t}. At x = u the expanded term is 1 - chi(u-t), at x = t it is 1 + chi(t-u); each has absolute value at most 2. So |k + A_u - A_t - B_{u,t}| <= 4, which is sharper than the report's 8. With 8, at least one of the three sums has magnitude >= (k-8)/3 >= k/4 for k >= 32. Confirmed.

**Exceptional single labels.** Sum over z in F_q of A_z^2 = k(q-1) - k(k-1) = qk - k^2, using sum_z chi((x-z)(x'-z)) = -1 for x != x'. Hence #{z : |A_z| >= k/4} <= 16(qk - k^2)/k^2 < 16q/k. Confirmed.

**Exceptional pairs.** h_{z,w}(x) = chi((x-z)(x-w)) has squared norm q - 2 <= q. For disjoint pairs, the product of four distinct linear factors is not a constant times a square, and Weil (Lidl-Niederreiter, Theorem 5.41) gives |sum| <= 3r. For pairs sharing a root z, the sum equals -1 - chi((z-w)(z-w')), of magnitude at most 2. With signs making each eps_e B_e >= k/4, Cauchy-Schwarz gives (hk/4)^2 <= k(hq + 3r h(h-1)), that is h(k/16 - 3r) <= q. For k >= 128 r, k/16 - 3r >= 5k/128, so h <= 25.6 q/k <= 32 q/k. Confirmed.

**|I|^2 <= q.** If I has only nonsquare nonzero differences and d is a nonsquare, a collision i + dj = i' + dj' with (i,j) != (i',j') forces j != j' and i - i' = d(j' - j), a nonsquare equal to a square. So (i,j) -> i + dj is injective. Confirmed, valid over every odd field.

**Outsider bound (3).** A word with u = z lies in row z, and the second coordinates of a row form an independent set of H, at most r words. A word with t = z has v = az + 1, a fixed column, at most r words. So each exceptional label carries at most 2r words. An ordered pair (u, t) determines v, so an unordered pair carries at most 2 words. Every outsider has an exceptional label or an exceptional pair when k >= 128 r. Hence b <= 2r(16q/k) + 2(32q/k) = (32r + 64) q/k. Confirmed. The labels t range over all of F_q, which the Gram count over F_q covers.

**Conflict bound (5).** For v != 1 the roots 0, -1/a, u, (v-1)/a are pairwise distinct: u != 0; -1/a is a nonsquare (chi(-1) = 1) while u is a square; (v-1)/a != 0 since v != 1; (v-1)/a != -1/a since v != 0; u != (v-1)/a since the outsider is off the line. Expanding the product of the four (1 + chi(l_i))/2 over all of F_q: single sums vanish; the six pair sums equal -chi(product of leading coefficients), magnitude 1; the four triple sums are at most 2r; the quadruple sum is at most 3r. So the full sum is at least (q - 6 - 11r)/16. At each of the four roots the summand is 0 or 1/2, so removing them costs at most 2, not 4. The report's D(q) = (q - 6 - 11r)/16 - 4 is a valid, conservative lower bound for the number of strict conflicts with the full line. Confirmed.

**Final step to (1).** If |C| < n/2 there is nothing to prove. If |C| >= n/2 then n/2 - k <= b. With k >= 8192 r, (3) gives b <= q/256 + r/128. This is below D(q) as soon as 15 r^2/256 > 89 r/128 + 35/8, which holds for r >= 17. An outsider with v != 1 strictly conflicts with at least D(q) > n/2 - k line words, so at least one of them is in C: contradiction. Every outsider is in column 1, whose first coordinates form an independent set of H, so there are at most alpha(H) of them. Together with the construction, (1) follows. Confirmed. The case v = 1 is handled correctly: such outsiders never conflict with L, by the attainment argument.

**"For all sufficiently large q".** Justified, with an explicit range (correction C6 below). The upper bound holds whenever k >= 8192 r and r >= 17. But the family in (1) is empty unless n/2 = (q-1)/4 >= 8192 r, that is r >= 32768 (q about 1.07 * 10^9 or more). Below that, (1) is vacuous rather than false. The report says the constant is not optimized; with its own estimates, any constant above 512 works for large q (the condition is (32r + 64)q/k < D(q), about q/16).

**Square orders.** Every step above is field-general; primality is never used. At q = r^2, alpha(H) <= theta(H) = (r+1)/2 (research/square-order-control.md), so (1) is consistent with the exact ceiling (r+1)^2/4 = n/2 + (r+1)/2, and the line-plus-column construction meets that ceiling whenever alpha(H) = (r+1)/2 (the R204 table shows 9 at q = 25 and 16 at q = 49, the theta ceilings). The prime-specific remark (alpha(H) <= omega(P_p) <= (1 + sqrt(2p-1))/2 by Hanson-Petridis, after scaling by a nonsquare) is correct and, as the report says, not needed for (1).

## 2. Novelty against the record

- **R204** ("An explicit extra word", "Rigidity at a Moebius component"): for matchings, a Moebius component with k_0 > C sqrt p forces b_0 = O(1) via estimate (6), which uses injective projections; the same four-root count then puts every outsider in column 1, which a matching can use once, so m <= n/2 + 1. R339 replaces (6) by (3), which survives repeated coordinates by charging each exceptional label at most 2 alpha(H) words. Column 1 now holds alpha(H) words, and the optimum becomes n/2 + alpha(H).
- **R203** (research/gpt-local-strong-square-fibres-203.md, "Two-coordinate mixing and disjoint fibre pairs") already has the Gram identity KK* = qI - J and the second moment of pair products chi((t-u)(t-v)) with the bounds q, 2 and 3 sqrt q followed by Cauchy-Schwarz. The R339 pair count is that same tool.
- **R205, R206**: fractional relaxations and clique cuts for matchings. Their objects are upper certificates for matchings, not word lists; nothing there treats a code concentrated on a line.
- **R330, R334** and their audits: maximum and near-full ambient codes restrict to at most n/2 words on Q^2. R339's codes need not extend to any ambient code, so R334 does not contain (1). Conversely (1) is about a single line, not about ambient extension.

Assessment: **an extension, not a restatement.** It extends R204's line case from matchings to arbitrary codes (repeated coordinates allowed), with the exact value n/2 + alpha(H) in place of n/2 + 1. It is narrower than R204 in the curve class: it covers lines only (all nonsquare-slope lines with nonzero intercept reduce to the normalized one by coordinate exchange and square output scaling, and square-slope lines carry at most r words of any code), not the other Moebius graphs or the low-degree curves of R204 (2) and (3). The tools are the R203 Gram bounds and the R204 four-root count. Under filter 13 of research/claude-route-status-audit-332.md, it is not one of the listed restatements and restates no open obligation. It is a closed subfamily of C18, of the same kind as A7, and it closes no registered obligation.

## 3. Tests

### 3a. p = 4001, a = 3 (exact, integers modulo 4001)

Checks: 4001 = 1 mod 4 and 4001 = 5 mod 12, so chi(3) = -1. |S_0| = 1000 = n/2. The count matrix N(u,v) = #{x in S_0 : x - u in Q, 3x + 1 - v in Q} was computed as an int32 product of 0/1 matrices over all u, v in Q (3,997,000 admissible pairs after removing v = 1 and v = 3u + 1). Twenty random entries and every minimizer were recounted in pure Python.

| Quantity | Value |
|---|---|
| minimum | **216** |
| maximum | 283 |
| mean | 249.69 (p/16 = 250.06) |
| D(4001) (report) | 202.20 |
| minimizers | 12 pairs, for example (u,v) = (1043, 2127), (1349, 79), (1349, 2229), (1624, 3899), (1955, 1874) |
| column v = 1 | 0 conflicts for every u, as the construction requires |

So the minimum exceeds 200 and exceeds D(4001). Exact finite consequence: at p = 4001, every code keeping at least 1000 - 215 = 785 words of L has all its outsiders in column 1, so |C| <= 1000 + alpha(H) <= 1000 + 45 (Hanson-Petridis), against n = 2000. Running a = 6 gives the same minimum, maximum and number of minimizers. That is expected: (x, y) -> (sx, y) with s a square maps L_a onto L_{a/s}, so the count distribution does not depend on the nonsquare a.

Additional exact scan (minscan.py): over all primes p = 1 mod 4 with p < 1200, the minimum count is 0 exactly at p = 5, 13, 17, 29, 37, 41, 53, and positive from p = 61 on (2 at 101, 16 at 401, 47 at 1009, 57 at 1193). So for 61 <= p < 1200, every code containing the whole normalized line has at most n/2 + alpha(H) words.

### 3b. Square orders (exact, quadratic extension implemented)

F_{r^2} = F_r[w]/(w^2 - 2), since 2 is a nonsquare mod 61 and mod 67. chi_q(z) = chi_r(N(z)) with N(c0 + c1 w) = c0^2 - 2c1^2, which is valid because N(z)^((r-1)/2) = z^((q-1)/2). I checked it against the power test on 500 random elements and checked multiplicativity on 2000 random pairs. Three nonsquare slopes a were tried at each order and gave identical results. (Correction to the audit brief: 61^2 = 3721 = 1 mod 4, like every odd square, so q = 61^2 is usable.)

| q | n/2 = abs(S_0) | min | max | mean | q/16 | D(q) | minimizers |
|---|---|---|---|---|---|---|---|
| 3721 = 61^2 | 930 | **200** | 267 | 232.19 | 232.56 | 186.25 | 16 |
| 4489 = 67^2 | 1122 | **245** | 314 | 280.19 | 280.56 | 230.13 | 42 |

The minimum exceeds D(q) at both squares, and the column-1 count is 0 everywhere. The conflict count behaves at squares as at primes, as the report claims: the obstruction is field-general.

### 3c. Small orders (supplementary; values from HiGHS MILP, witnesses verified in exact integers)

With K = n/2 (the whole line kept), the maximum code size is 8 at q = 13 (n/2 + alpha(H) = 6), 10 at q = 17 (7) and 13 at q = 29 (11). Each excess is witnessed by an explicit code checked pairwise in integers. This does not contradict (1). It shows that the asymptotic regime is needed: at these orders some outsiders with v != 1 have no strict conflict with the line (see the scan above).

## 4. Literature check (public arXiv pages and search results only)

| Reference | Exists | Says what the report attributes |
|---|---|---|
| Magsino-Mixon-Parshall, arXiv:1907.05971 | yes | Yes: omega <= 1 + theta (eq. 2), Schrijver variant (eq. 3), circulant LP (Prop. 2; Prop. 3 for the Schrijver variant); floor(LS) = floor(HP) - 1 for 17 primes below 3000; Conjecture 6 (improvement infinitely often) concerns the Schrijver-strengthened program. See C1. |
| Hanson-Petridis, arXiv:1905.09134 | yes | Yes: Proc. London Math. Soc. (3) 121 (2020) 287-292; clique bound about sqrt(p/2) + 1, equivalent form omega(omega - 1) <= (p-1)/2 |
| Di Benedetto-Solymosi-White, arXiv:2001.06994 | yes | Yes: direction bound for Cartesian products, recovers the HP clique bound |
| Yip, arXiv:2004.01175 | yes | Yes: q = p^(2s+1), bound includes p^s ceil(sqrt(p/2)) |
| Yip, arXiv:2010.01784 | yes | Yes: directions over prime powers, generalized Paley bounds |
| Yip, arXiv:2304.13213 | yes | Yes: omega <= sqrt(abs(S/S)) + sqrt(q/p) for odd powers, S = -S, S/S != F_q^* |
| Yip, Restricted sumsets in multiplicative subgroups | yes (arXiv:2309.10950; Canad. J. Math., DOI 10.4153/S0008414X24000920) | Yes: squares are not a restricted sumset for q > 13. Volume 78 (2026) 594-618 is how citing papers give it; the journal page carries a 2025 online date. |
| Gvozdenovic-Laurent-Vallentin, arXiv:0712.3079 | yes | Yes: Paley computations reported |
| Kobzar-Mody, arXiv:2304.08615 | yes | Yes: L2 values for p between 821 and 997 |
| Kunisky-Yu, arXiv:2211.02713 | yes | Yes: degree-4 SOS value Omega(p^{1/3}) |
| Wang-Shen-Kobzar | partly | A paper by these authors on lower bounds for block-diagonal relaxations of Paley graphs and their localizations exists (author pages, poster). I could not find the title the report gives ("... for Seidel Spectrum Bounded Graphs"), and I did not verify Theorem 3.4 or Corollary 3.10. See C3. |
| Gaar-Pucher | yes (arXiv:2412.12958, DOI 10.1016/j.dam.2025.09.014) | Yes: the ESH stays at theta up to a threshold level for Paley graphs; vertex-transitive variant. I did not verify volume 379, pages 523-541. |
| Kunisky, arXiv:2303.16475 | yes | Yes: clique consequences conditional on minimum-eigenvalue convergence; a >= 3 would improve HP |
| arXiv:2603.29571 | yes | "Randomstrasse101: Open Problems of 2025" (Bandeira, Dmitriev, Lucca, Nizic-Nikolac, Roedder). Conjecture 26 (entry by A. S. Bandeira) states that theta of the complement of the 1-localization is asymptotically sqrt(p/2). See C2. |
| Chen-Hu-Hu-Wang-Yang, arXiv:2610.22971 | yes | Yes: sharp expectation asymptotics for random circulants of all odd orders |
| Lidl-Niederreiter, Theorem 5.41 | standard | Weil bound (d-1) sqrt q for the quadratic character of a non-square polynomial; correct input |

I searched for a proof of (G) or of a uniform fixed-factor local-theta saving and found none. Like the report's, this is a search finding.

## 5. The p = 13 example

Q = {1, 3, 4, 9, 10, 12}, 4 has order 6, and D_+ = {t in Q, t != 1 : chi(1-t) = 1} = {4, 10} with 10 = 4^{-1}. So H = C_6. C_6 is perfect, so theta(H) = alpha(H) = 3 and theta_+ = theta(complement of H) = omega(C_6) = 2, and the product is 6 = n. The floating LP confirms theta_+ = 2.000000. 1 + theta_+ = 3 < 3.606. Confirmed.

## Corrections

- **C1 (literature, MMP).** The report suggests that only the Schrijver-strengthened bound goes below the Hanson-Petridis floor. In fact the ordinary bound 1 + theta_+ already has a smaller floor than HP at some primes: my floating LP gives 11.902 vs 12.343 at p = 281, 13.723 vs 14.147 at p = 373, and 31.998 vs 32.253 at p = 2017. This does not affect (G). These are finite improvements; theta_+/sqrt p is about 0.65 to 0.69 at these primes, consistent with the conjectured 1/sqrt 2.
- **C2 (attribution).** Conjecture 26 is in the open-problem list "Randomstrasse101: Open Problems of 2025", in an entry by A. S. Bandeira that credits the observation to Magsino-Mixon-Parshall. "Posed by Randomstrasse101" names the list, not an author.
- **C3 (unverified citation).** I could not confirm the Wang-Shen-Kobzar title the report gives, or its theorem numbers. The work exists under a related title. Treat the specific statements as unverified.
- **C4 (p = 13 is vacuous as evidence).** Hoffman gives theta_+ <= sqrt p - 1, so 1 + theta_+ <= sqrt p at every prime (strictly, since sqrt p is irrational). The "finite positive answer" at p = 13 is therefore automatic. What carries content is the ratio theta_+/sqrt p, which is 2/sqrt 13, about 0.555, at p = 13.
- **C5 (constants).** In (4) the error is at most 4, not 8. In (5) removing the roots costs at most 2, not 4. Any threshold constant above 512 works in (1) for large q. None of this changes the conclusions.
- **C6 (range).** The upper bound in (1) holds for every q with r >= 17 once k >= 8192 r. The family is nonempty only when r >= 32768, so (1) is a statement about q >= about 1.07 * 10^9. The finite test at 4001 replaces the asymptotic threshold by the exact retention threshold 785 of 1000.
- **C7 (scope of "every normalized line").** By coordinate exchange and square scaling of either coordinate, (1) covers every line of nonsquare slope and nonzero intercept. Square-slope lines carry at most r words of a code. So the consequence holds for every line. It does not cover the other Moebius graphs or the curves of R204.
- **C8 (scope of the barrier).** The obstruction applies only to codes with at least C sqrt p words on one line. A code of size about n/2 in general position meets a typical line in O(1) words, so the result says nothing about unstructured or pseudorandom C18 constructions.

## Judgment

**Payment toward (G) or Conjecture 26: none.** Formula (1) is correct, field-general, and holds equally at squares, where (G) is false. By the brief's own rule, no step of it can be the step that gives (G). It upper-bounds one construction class: codes concentrated on a line. It is a barrier for near-line constructions only, not for C18 as a whole. C18 remains open in the same state as after R204 and R334: no construction with fixed gain, and no barrier for general codes.

**The coordinator's working view.** The claim is that every route to (G) needs an exception-tolerant or weighted Hanson-Petridis method. The record supports something weaker. (G) fails at squares, so any proof needs an input that fails at squares. Weil/Deligne equidistribution, fixed-complexity trace functions and low-degree algebraic constructions provably do not separate the two (R337, R338, and now R339 for line-based codes). Inputs that are known to fail at squares do exist besides the polynomial method: Redei/direction theorems at primes, the Stohr-Voloch range in Szonyi's extension, Burgess-type short-sum bounds, and sum-product or energy bounds in F_p with no subfields. The record has no proof that a weighted HP method is necessary, and R339 neither supports nor refutes that. I agree with the report that its result does not justify the necessity claim. I would restate the view as "every route on record has stalled at a missing prime-specific estimate; the weighted HP form is the most concrete candidate, not a proven necessity".

**One question for a future round.** I see no question that a single round can plausibly prove or refute and that would pay toward (G). Each paying statement on record (C16 strict saving, a (1/2 + eps)n code in C18, C24/RNC/M1) needs a prime-specific estimate for which no technique is named, and R339 adds no new lever. If the user wants a cheap diagnostic rather than a payment, the natural one is the premise of C18 itself: compute exact or certified maxima of alpha(H boxtimes H)/n at moderate primes, to see whether codes of size (1/2 + eps)n are even plausible. That would inform whether C18 deserves further rounds. It would not pay toward (G). I support pausing dispatch after this round.

Levels, kept separate:

- Proved (audited): Section 1 items, i.e. formula (1) with corrections C5 to C7.
- Exact finite: tests 3a and 3b, and the scan in 3a.
- Solver-based finite: the small-order maxima in 3c (the excesses are witnessed exactly).
- Floating point: the theta LP values in C1 and Section 5.
- Assessment: Section 2 and the judgment.
