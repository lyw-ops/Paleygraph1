# R334 independent audit: GPT code-gain route proposal

Auditor: a fresh Claude Opus subagent, launched by the Paley coordinator for round 334. I did not write the candidate. This is an agent audit. It is not human acceptance and not mathematical certification.

Candidate audited: research/gpt-code-gain-334.md, SHA-256 4524758e2641749a6421ab3699724729e402257f0631f550c29287859bf26205. I checked the hash before reading the file. Mission: coordination/missions/round-334/gpt-code-gain-334.md and its brief. Route: C18 of research/claude-route-status-audit-332.md (R203 to R206, R330).

Files written by this audit:

- research/claude-independent-audit-code-gain-334.md (this report)
- research/paley-334-code-gain-check.py, SHA-256 707659852d4d21444e5656440cce8679f762ec82cf1dbf7383c2e5cac51d7e43
- research/paley-334-code-gain-check.jsonl, SHA-256 5bb4dd29901167d91c6e0e963ca68760111d7dac3e13842953389d60afa72a9c

Replay (runs in about 25 s, pure Python, integer arithmetic only): `.venv/bin/python -B research/paley-334-code-gain-check.py | cmp - research/paley-334-code-gain-check.jsonl`. I ran this replay and it matched byte for byte.

## Verdict table

| Item | Claim | Verdict | Level |
|---|---|---|---|
| 1 | theta_+/sqrt p <= sqrt((1 - 1/p)/(1 + 2 eps)) from m >= (1/2 + eps) n | Confirmed. Agrees word for word with R204 | Proof (Lovasz theta, vertex transitivity) |
| 2a | B = binom(d,2) - e_G(U) - e_G(V); cleaned set S has only nonsquare slopes and misses at most d(d+1)/2 points | Confirmed | Proof |
| 2b | Szonyi extension (Yip, Theorem 2.6), giving a permutation graph Gamma_f with sign-reversing f; a line at primes | Confirmed. Hypotheses checked at source (ar5iv). The thresholds sqrt(q)/2 and (p+45)/20 and the direction-set hypothesis are as GPT states | Proof plus external theorem, statement read at source |
| 2c | Outsider count (q-1)/4; C contained in Gamma_f; readout n/2 | Confirmed for every eligible q >= 9 with d <= h(q), in both orientations | Proof |
| 2d | abs(Gamma_f intersect Q^2) = abs(Q intersect (f(0) + N)), which is 0 or n/2 | Confirmed (order-2 cyclotomic numbers) | Proof |
| 2e | "Primality enters the rigidity step" | Correction. The cap n/2 needs no primality and no direction theorem; step 2d gives it at every eligible q >= 9. Primality only widens the deficiency range and identifies Gamma_f as a line | Proof |
| 3 | Restricted maxima 3, 4, 6, 12 at q = 13, 17, 25, 49, both orientations; unrestricted controls 4 and 9 at q = 5, 13 | All confirmed exactly. Extra exact values at q = 5 and 9 also equal n/2 | Exhaustive exact search, witnesses re-verified |
| 4 | New relative to R204, R330 and R332; closes nothing | New only as an exact statement. The R330 audit had already anticipated a stability version worth n/2 + O(1). Closes no registered obligation | Assessment |
| 4' | No second decidable C18 candidate now | Agree | Assessment |
| 5 | Assign no R335 proof round | Confirmed. I name no replacement question | Assessment |

## 1. Payoff normalization

In the ordinary orientation, C intersect Q^2 is an independent set of H boxtimes H. This holds because H = P_p[Q] is an induced subgraph, and so is its strong square. By Lovasz, m <= alpha(H boxtimes H) <= theta(H)^2 = theta_-^2. Vertex transitivity gives theta_+ theta_- = n. If m >= (1/2 + eps) n, then theta_+ <= n/sqrt((1/2 + eps) n) = sqrt(2n/(1 + 2 eps)). With 2n = p - 1 this is theta_+/sqrt p <= sqrt((1 - 1/p)/(1 + 2 eps)). R204 (research/gpt-partial-matching-gain-204.md, first section) states the same formula. R203 states the same direction of use: a fixed fractional excess over n words would refute theta_-/sqrt n -> 1, while (1/2 + eps) n words only pay the fixed gain. In the reversed orientation, the restricted code is independent in Hbar boxtimes Hbar. That gives a lower bound on theta_+, which is no payoff. GPT claims none for that orientation. Confirmed.

## 2. The three-step deduction

**(a) Defect identity.** Let M be a matching of size q - d inside an independent set C, and let U, V be the omitted rows and columns. Two words of M have distinct rows and distinct columns. Such a pair is adjacent in the strong square only if both coordinates are adjacent, and independence forbids that. So every pair of M is an edge in at most one coordinate. The number of pairs that are edges in the row coordinate is e_G(F_q \ U), and in the column coordinate it is e_G(F_q \ V). Hence B = binom(q-d, 2) - e_G(F_q \ U) - e_G(F_q \ V). By regularity, e_G(F_q \ U) = q(q-1)/4 - d(q-1)/2 + e_G(U). Expanding binom(q-d, 2) = q(q-1)/2 - qd + d(d+1)/2 gives B = binom(d,2) - e_G(U) - e_G(V). I verified this algebra.

A defect is a nonedge in both coordinates, so its two differences have the same quadratic character. In the ordinary orientation both are nonsquares; in the reversed orientation both are squares. Every other pair has one edge and one strict nonedge, so its characters are opposite and its slope is a nonsquare. This holds in both orientations. Deleting one endpoint per defect leaves S, with at most d + binom(d,2) = d(d+1)/2 points missing from q. If d <= h(q), then d(d+1) <= sqrt q and at most sqrt(q)/2 points are missing. Confirmed. The step uses only the independence of M, not of C.

**(b) Extension and direction theorems.** I read the statement through ar5iv (arXiv:2302.00745, C. H. Yip, "Erdos-Ko-Rado theorem in Peisert-type graphs", Canad. Math. Bull. 67 (2024)), Section 2.2. The fetch tool returned short quotations and paraphrase.

- Definition. D(U) is the set of directions [a-c : b-d] over distinct pairs of points of U, as a subset of PG(1,q). So a vertical direction appears when two points share an x-coordinate. U is a "D-set" if D(U) = D, with equality.
- Theorem 2.6, attributed to Szonyi, J. Combin. Theory Ser. A 74 (1996) 141-146. Let U be a D-set with abs(U) = q - n and 1 <= n <= sqrt(q)/2. If abs(D) < (q+1)/2, then U extends to a D-set V with abs(V) = q. For q = p prime, the bound on n can be weakened to n < (p+45)/20. The paper credits this to Szonyi's Remark 3, which uses Stohr-Voloch in place of Hasse-Weil.

Application: take D = D(S). Every direction of S is a nonsquare slope, so abs(D) <= (q-1)/2 < (q+1)/2. Then V has q points with D(V) = D(S), so V has no vertical and no horizontal direction. Hence V is the graph of a bijection f, and every slope of V is a nonsquare, so f reverses the quadratic character of every nonzero difference. The case n = 0 needs no extension. GPT's phrase "directions in a prescribed set" matches the theorem once D is taken to be D(S). At primes, f determines at most (p-1)/2 < (p+3)/2 directions, so f is affine (Redei, Lovasz-Schrijver). The R330 audit already read the general Blokhuis-Ball-Brouwer-Storme-Szonyi theorem at source. Gamma_f is then a line y = ax + b with a a nonsquare.

GPT's extended prime range also checks out. Take d = floor(sqrt(p)/4). Then d(d+1)/2 <= p/32 + sqrt(p)/8, which is below (p+45)/20 for every p, and below (p-1)/4 for p >= 13. Confirmed.

**(c) Outsider exclusion and readout.** Take a word (x, f(z)) of C with z != x. Look at the points t with t ~ x, t != z and t not adjacent to z. Then f(t) ~ f(z) by sign reversal. So (t, f(t)) is adjacent to (x, f(z)) in both coordinates, and it is a different word. To count such t, use the Paley parameters lambda = (q-5)/4 and mu = (q-1)/4. The reversed graph is isomorphic to P_q (multiply by a nonsquare), so the same parameters hold there.

- If x ~ z, the count is (q-1)/2 - (q-5)/4 - 1 = (q-1)/4.
- If x and z are not adjacent, the count is (q-1)/2 - (q-1)/4 = (q-1)/4.

At most d(d+1)/2 points of Gamma_f are missing from S. If this is strictly less than (q-1)/4, some such (t, f(t)) lies in S, which is inside C, and that excludes the outsider. With d <= h(q), the condition sqrt(q)/2 < (q-1)/4 holds exactly when sqrt q > 1 + sqrt 2, that is, for q >= 9. At q = 5 the inequality is an equality and the proof does not apply. In the prime range, (p+45)/20 < (p-1)/4 for p >= 13. So C is contained in Gamma_f. A by-product: M itself is defect-free, so B = 0 a posteriori. The finite check confirms this; it found no matching with a defect.

**(d) Square-control computation.** If x is in Q, then f(x) - f(0) is a nonsquare, so f(Q) is contained in f(0) + N. Since abs(Q) = abs(N), f(Q) = f(0) + N. Hence abs(Gamma_f intersect Q^2) = abs(f(Q) intersect Q) = abs(Q intersect (f(0) + N)). If f(0) = 0, this is 0. If c = f(0) != 0, rescale by c. The count becomes a cyclotomic number of order 2 for q = 1 mod 4: (1,0) when c is a square and (0,1) when c is a nonsquare. Both equal (q-1)/4 = n/2. The line y = ax + b with a a nonsquare and b != 0 is an independent code containing a full matching, and it attains n/2. Confirmed.

**(e) Correction on where primality enters.** Steps (a), (b) with the general sqrt(q)/2 threshold, (c) and (d) together give max abs(C intersect Q^2) = n/2 exactly. This holds for every eligible q >= 9, prime or prime power, in both orientations, whenever C contains a matching of size >= q - h(q). The direction theorem, and so primality, is not needed for the value. It only identifies Gamma_f as a line at primes, and the Stohr-Voloch range only widens the allowed deficiency at primes. GPT's statement "for all sufficiently large eligible primes" is therefore true but weaker than what the argument gives. Its four-control table (n/2 in every column) is consistent with this correction. The family has no prime-specific behaviour at all in its value.

GPT's other square statements check out:

- Ordinary square: theta_- = (r+1)/2 gives m/n <= (r+1)/(2(r-1)).
- Reversed square: (F_r^x)^2 is independent in Hbar boxtimes Hbar, because F_r^x lies inside Q and its differences are squares. It has size (r-1)^2 = theta(Hbar)^2. This matches the R330 values 9 and 16 at q = 25.
- The R204 augmented line cannot extend to such an ambient code. Its extra word (u, 1) conflicts with (q-1)/4 words of the ambient line, by the count in (c).

## 3. Exact finite check

Method: exhaustive search, not a solver. The script makes no use of the R334 deduction.

1. A code containing a matching of size >= q - d contains one of size exactly q - d. By translations of rows and columns, we may assume that matching contains the word (0,0). Translations are automorphisms of P_q in each coordinate, and the objective is later maximised over all translates.
2. Columns are scaled by y -> s y^sigma, with s a square and sigma the Frobenius. This fixes 0 and Q and commutes with translation. It normalises the first used row after 0 to column 1 or a fixed nonsquare.
3. Rows are processed in a fixed greedy order. Each row gets an admissible unused column or is skipped, with at most d skips. Forward checking prunes the search.
4. For each matching M, the script lists every word compatible with all of M and enumerates every maximal independent extension T. The objective is maximised over all q^2 translates of each code C = M union T.
5. Each maximum is re-verified on an explicit witness: pairwise independence, maximum bipartite matching size >= q - d, and restricted count.

Unrestricted controls are exact maximum independent sets of H boxtimes H and Hbar boxtimes Hbar on Q^2, found by bitset branch and bound.

Validation of the enumerator (scratch runs, not saved): I closed the normalised output under the column-scaling group. It equalled an unpruned naive enumeration of all independent matchings through (0,0) in every case tested: q = 9 with d = 2, 3; q = 13 with d = 2 (both orientations); and q = 25 with d = 1 (ordinary).

Results (research/paley-334-code-gain-check.jsonl):

| q | h(q) | n | predicted n/2 | max, ordinary | max, reversed | normalised matchings | with defect | all codes inside a sign-reversing permutation |
|---|---|---|---|---|---|---|---|---|
| 5 | 1 | 2 | 1 | 1 | 1 | 4 | 0 | yes |
| 9 | 1 | 4 | 2 | 2 | 2 | 16 | 0 | yes |
| 13 | 1 | 6 | 3 | 3 | 3 | 12 | 0 | yes |
| 17 | 1 | 8 | 4 | 4 | 4 | 16 | 0 | yes |
| 25 | 1 | 12 | 6 | 6 | 6 | 48 | 0 | yes |
| 49 | 2 | 24 | 12 | 12 | 12 | 2256 | 0 | yes |

Unrestricted controls: alpha(H boxtimes H) = 4 at q = 5 and 9 at q = 13, as predicted. For reference, alpha(Hbar boxtimes Hbar) = 1 at q = 5 and 4 at q = 13.

At every order in the table, the largest code in the family has exactly q words, never repeats a coordinate, and lies on the graph of a full sign-reversing permutation. At q = 49 the deficiency is d = 2. Defects are possible there a priori (B <= 1), but none occurs.

A deficiency scan, saved for information only, shows where the cap fails in this finite range:

- q = 13: the readout stays at n/2 for d <= 3. At d = 4 it is 5 (ordinary) and 4 (reversed), against n/2 = 3.
- q = 17: the readout stays at n/2 for d <= 4. At d = 5 it is 5 in both orientations, against 4.

So the near-full hypothesis does real work in this range. The theorem's threshold h(q) is far from sharp at small q. These are finite facts and say nothing about the asymptotic family.

## 4. Novelty and scope

- **Relative to R330.** R330 classifies maximum ambient codes, of size p, at primes. Its audit (research/claude-independent-audit-new-route-330.md, "Nearby variants") already anticipated "near-maximum ambient codes (size p - O(1))" and a stability version giving n/2 + O(1). It judged that version dominated and worth nothing.
- **What R334 adds.** R334 makes this exact: the value is n/2, not n/2 + O(1). It allows deficiency up to h(q), about q^{1/4}, and at primes up to about sqrt(p)/4 or more. It assumes only a near-full matching inside an otherwise arbitrary C. This is new as a precise record statement. The method is the standard Szonyi-extension stability argument; Yip's Section 4 uses the same theorem for the stability of canonical cliques. I make no literature-priority claim.
- **Relative to R204.** The family maximum n/2 is below R204's n/2 + 1. The R204 code is a matching of only about q/4 words, far from near-full.
- **Relative to R332.** The result fits row C18 as a closed subfamily, like A7. It closes no registered obligation, and no proof obligation in coordination/round-333.json changes.

GPT says no second candidate is decidable now, and I agree, for these reasons:

- Any version of this family in which the cap provably holds pays nothing.
- A version that could pay needs deficiency linear in q, about 3q/4 omitted symbols. There the identity B <= binom(d,2) controls nothing, and the question becomes the original open C18 construction question with extra constraints.
- No recorded theorem forces a large local code to admit any ambient extension.
- The R205-R206 relaxations give upper certificates, not word lists.

One question is decidable but pays nothing: the largest deficiency d(q) for which the cap n/2 persists. Its finite values (3 at q = 13, 4 at q = 17) are above. I do not propose it.

## 5. Verdict

Every load-bearing step of the GPT deduction is correct. The extension theorem's statement and thresholds match the source. Every finite prediction (3, 4, 6, 12 in both orientations, and controls 4 and 9) is confirmed exactly by exhaustive search.

One correction: the cap n/2 holds at every eligible q >= 9, not only at large primes. Primality is not needed for it. So the family has no prime-specific behaviour, and GPT's "named prime-specific step" is not load-bearing for the negative result.

The result is a correct diagnostic negative for a narrow subfamily of C18. It sharpens a variant the R330 audit had already anticipated. It retires no live candidate and changes no proof obligation.

**No R335 proof round should be assigned on this route.** C18 stays open and paused. The target, limsup theta_+/sqrt p < 1 via a (1/2 + eps) n local code, and the original theta limit remain open.

Levels, kept separate:

- Proved: items 1 and 2(a) to 2(e), relying on Szonyi's extension theorem as an external input, read at statement level.
- Finite and exact: section 3, at q <= 49 only.
- Assessment: section 4 and the verdict.
