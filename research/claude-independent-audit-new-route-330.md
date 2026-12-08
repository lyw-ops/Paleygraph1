# R330 independent audit of the GPT new-route proposal

Auditor: a fresh Claude Opus subagent launched by the Paley coordinator (Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411) under the brief coordination/missions/round-330/audit-330.brief.md. I did not write the candidate. This is an agent audit, not human acceptance or mathematical certification.

Candidate: research/gpt-new-route-330.md, SHA-256 91efac020040cdfd2d672bab7309ae3c8544985c3fd285d8f407355f162fbe95 (hash re-computed before reading; it matches the brief). Mission: coordination/missions/round-330/gpt-new-route-330.md. A user hold file is present (coordination/user-hold.json); this audit dispatches nothing and edits no coordination record.

Files written by this audit: this report, research/paley-330-new-route-check.py and its saved output research/paley-330-new-route-check.jsonl.

Notation. q = 1 mod 4 an odd prime power, P_q the ambient Paley graph (ordinary: x ~ y iff x - y is a nonzero square; reversed: x ~ y iff x - y is a nonsquare), Q the nonzero squares, H = P_q[Q] (ordinary), n = (q-1)/2, theta_- = theta(H), theta_+ = theta(complement of H). Reversal changes the ambient adjacency to the complement and keeps the vertex set Q, so the reversed local graph is the complement of H inside Q.

## Verdict table

| Item | Claim | Verdict | Level |
|---|---|---|---|
| 1a | Restriction of an independent set of P_q boxtimes P_q to Q^2 is independent in H boxtimes H | Confirmed | Proof (H is induced) |
| 1b | theta(H) >= sqrt(alpha(H boxtimes H)) >= sqrt(m(C)) | Confirmed | Proof (Lovasz 1979: alpha <= theta and strong-product multiplicativity) |
| 1c | theta_+ <= n/sqrt(m(C)) | Confirmed, via theta_+ theta_- = n | Proof (Lovasz 1979 vertex-transitive product theorem; H vertex-transitive) |
| 2a | K = I + 2A/(1+sqrt q) is PSD, constant eigenvalue sqrt q, positive on one nontrivial class, zero on the other, both orientations | Confirmed | Proof |
| 2b | v*(K tensor K)v = p for an independent set of size p, so every mode with kappa_a kappa_b > 0 vanishes, including axis modes | Confirmed | Proof; exact check on every enumerated maximum code (q <= 17) and the q = 25 witnesses |
| 2c | Cyclotomic step: integer fibres with one vanished axis coefficient are constant, so C is a permutation graph | Confirmed (prime p only) | Proof |
| 2d | Every secant slope is a nonsquare | Confirmed | Proof |
| 2e | Direction theorem gives collinearity | Confirmed, with an attribution correction | Proof; statement checked at source |
| 2f | A line y = ax + b, chi(a) = -1, b != 0 has exactly (p-1)/4 words in Q^2 | Confirmed | Proof |
| 3 | Finite maxima of m(C) and alpha = q | All predictions confirmed exactly | Exact finite computation |
| 4a | Route is new against the record | Not new as a route: it is a subfamily of the R203 to R206 strong-square construction route, and its optimum n/2 is below the recorded n/2 + 1 | Record search |
| 4b | Scope statement (retires only restriction of maximum ambient codes) | Correct, and in fact the retired family was already dominated by R204 | Record search |
| 4c | Nearby variant passing the filters | None found | Assessment |
| 5 | Pause | Confirmed | Assessment |

## 1. The implication

**Restriction.** Two distinct words of P_q boxtimes P_q are adjacent iff in each coordinate they are equal or adjacent. A set C is independent iff every two distinct words differ, in at least one coordinate, by a nonadjacent pair of distinct symbols. In the ordinary orientation this means a nonzero nonsquare difference. H is an induced subgraph of P_q, so H boxtimes H is the induced subgraph of P_q boxtimes P_q on Q^2, and C intersect Q^2 is independent in it. In the reversed orientation the same argument gives an independent set of (complement of H) boxtimes (complement of H).

**Theta.** Lovasz (IEEE Trans. Inform. Theory 25 (1979)) gives alpha(G) <= theta(G) and theta(G boxtimes G) = theta(G)^2 (standard results, recalled; I did not re-read the source). Hence m(C) <= alpha(H boxtimes H) <= theta(H)^2, that is theta_- >= sqrt(m(C)). In the reversed orientation, theta_+ >= sqrt(m(C)).

**Product identity.** The identity used is

theta(H) theta(complement of H) = |V(H)| = n, that is theta_+ theta_- = n,

which is Lovasz's 1979 theorem for graphs with a vertex-transitive automorphism group (Theorem 8 in the original numbering, as I recall it). H is vertex-transitive: multiplication by s in Q maps Q onto Q and preserves square differences, and Q acts transitively on itself. In the repository the identity is recorded in research/fourier.md (line 5: "Lovasz's product identity gives theta_+ theta_- = n", with the averaging argument that makes the theta LP translation invariant), in research/gpt-new-route-review-322.md section 1 ("Their product is n"), research/square-order-control.md ("the complementary product identity"), research/gpt-local-strong-square-fibres-203.md (last section) and research/native-claude-audit-203.md (the post-lock screen, which already writes theta_+/sqrt n <= (1/2+eps)^{-1/2} from a code of size (1/2+eps)n). With theta_- >= sqrt(m), theta_+ = n/theta_- <= n/sqrt(m(C)). For m >= (1/4+delta)p this gives theta_+ <= ((p-1)/2)/sqrt((1/4+delta)p) < sqrt(p)/sqrt(1+4 delta), the candidate's coefficient. The sign conventions agree with the R322 record (theta_+ = theta(complement of H), theta_- = theta(H)). Confirmed.

Remark. At m = (p-1)/4 the bound is theta_+ <= sqrt(p-1), weaker than the recorded Hoffman ceiling sqrt(p) - 1 (R198, R200). This matches R204, where the n/2 + 1 matching gives (q-1)/sqrt(q+3), also weaker than sqrt(q) - 1.

## 2. The refutation, line by line

**Kernel.** For a nontrivial additive character psi_a the ambient ordinary eigenvalue is lambda_a = sum over s in Q of psi(as) = (-1 + chi(a) sqrt p)/2 at primes p = 1 mod 4 (Gauss sum equal to +sqrt p), and the constant eigenvalue is d = (p-1)/2. Then kappa_0 = 1 + 2d/(1+sqrt p) = 1 + (sqrt p - 1) = sqrt p; for lambda = (-1+sqrt p)/2, kappa = 2 sqrt p/(1+sqrt p) > 0; for lambda = (-1-sqrt p)/2, kappa = 0. So K is PSD, positive on the class chi(a) = +1 and zero on chi(a) = -1. In the reversed orientation A' = J - I - A has nontrivial eigenvalues -1 - lambda_a = (-1 - chi(a) sqrt p)/2, the same two values with the classes exchanged, and the same constant eigenvalue d; so K' is PSD with positive class chi(a) = -1. Over F_{r^2} the same holds with lambda_a in {(-1+r)/2, (-1-r)/2}; the script computes lambda_a exactly as an integer and checks this. Confirmed.

**Equality.** For v = 1_C, v*(K tensor K)v = sum over pairs (x, y) in C^2 of K(x_1,y_1)K(x_2,y_2). The diagonal gives |C|. For x != y in C some coordinate i has x_i != y_i nonadjacent, so K(x_i,y_i) = 2A(x_i,y_i)/(1+sqrt p) = 0 and the term vanishes. Hence the value is |C| = p. With the unitary Fourier basis e_{a,b} = psi_{a,b}/p, v*(K tensor K)v = p^{-2} sum over (a,b) of kappa_a kappa_b |vhat(a,b)|^2 with every term nonnegative. The (0,0) term is p^{-2} p p^2 = p. So every other term with kappa_a kappa_b > 0 has vhat(a,b) = 0, in particular (a,0) and (0,a) for a in the positive class (kappa_0 > 0). Confirmed. Note that alpha(P_p boxtimes P_p) <= theta(P_p)^2 = p, so size p is the equality case; it is attained by the line y = ax with a nonsquare. The script checks the vanishing of all such modes exactly for every enumerated maximum code at q = 5, 9, 13, 17, 25 in both orientations.

**Cyclotomic step.** With c_t the fibre sizes of one coordinate, the axis zero is sum c_t zeta_p^{at} = 0 for a nonzero a. As t runs over F_p so does at, and zeta_p has minimal polynomial 1 + X + ... + X^{p-1} over Q; a polynomial of degree at most p - 1 with integer coefficients vanishing at zeta_p is a rational multiple of it, so all c_t are equal, and sum c_t = p gives c_t = 1. Both coordinates are bijective, so C is the graph of a permutation f. This step uses that F_p has prime order: over F_{r^2} a vanished coefficient only equidistributes Tr(a t) over F_r, which is what the script observes at 9 and 25 (marginals need not be uniform there). Confirmed.

**Nonsquare slopes.** For distinct words both coordinates differ. Independence (ordinary) says: not both x - y and f(x) - f(y) are squares. The relation "difference is a square" is symmetric because chi(-1) = 1, and the unordered edge pairs and nonedge pairs of P_p both number p(p-1)/4. The map {x,y} -> {f(x), f(y)} is a bijection of unordered pairs sending edges into nonedges; by equal cardinality it sends edges onto nonedges and hence nonedges onto edges. So chi(x-y) chi(f(x)-f(y)) = -1 for all x != y: every secant slope is a nonsquare. The reversed case is the same with the roles exchanged and gives the same conclusion. Confirmed.

**Direction theorem.** I retrieved the cited PDF at web.mat.upc.edu/simeon.michael.ball/direction.pdf and read Theorem 1.1. Attribution correction: the paper is by A. Blokhuis, S. Ball, A. E. Brouwer, L. Storme and T. Szonyi, "On the number of slopes of the graph of a function defined on a finite field" (J. Combin. Theory Ser. A 86 (1999)), hosted on Ball's page; it is not a single-author Ball theorem. The statement read at source: U a point set of size q in AG(2,q), q = p^n, containing the origin, D the set of secant slopes (in K union {infinity}), N = |D|, e (0 <= e <= n) maximal such that every line with slope in D meets U in a multiple of p^e points; then (i) e = 0 and (q+3)/2 <= N <= q+1, or (ii) e = 1, p = 2, or (iii) p^e > 2, e | n, q/p^e + 1 <= N <= (q-1)/(p^e - 1), or (iv) e = n and N = 1. For q = p prime (n = 1): (ii) needs p = 2; (iii) needs e = 1 and then reads 2 <= N <= 1, impossible; so N >= (p+3)/2 or N = 1. The origin hypothesis is harmless (translate). For the permutation graph, D consists of nonsquare slopes only, so N <= (p-1)/2 < (p+3)/2 and N = 1: C is a line y = ax + b with chi(a) = -1. For primes the needed bound is also the classical Redei / Lovasz-Schrijver bound (recalled, not re-read). Confirmed.

**Count.** For b != 0, sum over x in F_p of (1+chi(x))(1+chi(ax+b))/4 = (p + 0 + 0 - chi(a))/4 = (p+1)/4, using sum chi(ax^2+bx) = -chi(a) for a quadratic with nonzero discriminant b^2. The two roots x = 0 and x = -b/a each contribute a spurious 1/4 (1 + chi(b)) and 1/4 (1 + chi(-b/a)) = 1/4 (1 - chi(b)), total 1/2. So the count is (p+1)/4 - 1/2 = (p-1)/4 = n/2. For b = 0, x in Q forces ax a nonsquare: count 0. The computation holds over every F_q with q = 1 mod 4. This agrees with R204 (line y = ax + 1 has n/2 words in Q^2). Confirmed.

**Conclusion of item 2 (proof).** For every prime p = 1 mod 4, the maximum independent sets of P_p boxtimes P_p, in either orientation, are exactly the p(p-1)/2 lines y = ax + b with chi(a) = -1, and max m(C) = (p-1)/4. The candidate's first decidable question has a negative answer at every such prime, not only eventually. I found no gap.

## 3. Finite check (exact)

Script: research/paley-330-new-route-check.py, output research/paley-330-new-route-check.jsonl. Replay:

    .venv/bin/python -B research/paley-330-new-route-check.py

Replay note. Run without arguments, the script prints one short summary line per case on standard output and writes the full rows to research/paley-330-new-route-check.jsonl, overwriting that file. Check the file after the run, not the standard output. The printed summary of the current script has SHA-256 618730e8c840d6c6e1aa9869315d44da85b9a1300aef60c153dc135f58887d99. It is a subset of the rows and does not equal the saved file. Run with arguments (a subset of q), the script prints only and leaves the file untouched.

Method. Exact branch and bound over integer bitsets, no floating point. For each q and orientation it enumerates all independent sets of size q in P_q boxtimes P_q containing (0,0), and searches for one of size q + 1 (none exists, as also implied by alpha <= theta(P_q)^2 = q). The pruning bound is a clique-partition bound: words above a clique of P_q in one coordinate have distinct pairwise nonadjacent symbols in the other, so contribute at most alpha of that symbol set (exact table over all subsets of F_q). Every maximum code has a translate through (0,0), so translating the enumerated codes gives all maximum codes; m(C) is evaluated on all of them and the witness is re-verified by pair enumeration. At primes every maximum code is tested for the form y = ax + b with chi(a) = -1. For every enumerated code the vanishing of all modes (a,b) != (0,0) with kappa_a kappa_b > 0 is checked exactly (a cyclotomic sum with integer coefficients over Z[zeta_r] vanishes iff its coefficient vector is constant).

| q | Orientation | alpha(P_q boxtimes P_q) | Maximum codes | max m(C) | Prediction | Method |
|---|---|---|---|---|---|---|
| 5 | ordinary | 5 | 10, all lines y = ax + b, chi(a) = -1 | 1 | (p-1)/4 = 1 | full enumeration |
| 5 | reversed | 5 | 10, all such lines | 1 | 1 | full enumeration |
| 9 | ordinary | 9 | 8784 | 4 | at most 4 | full enumeration |
| 9 | reversed | 9 | 8784 | 4 | at least 4 (and at most (r-1)^2 = 4) | full enumeration |
| 13 | ordinary | 13 | 78, all such lines | 3 | 3 | full enumeration |
| 13 | reversed | 13 | 78, all such lines | 3 | 3 | full enumeration |
| 17 | ordinary | 17 | 136, all such lines | 4 | 4 | full enumeration |
| 17 | reversed | 17 | 136, all such lines | 4 | 4 | full enumeration |
| 25 | ordinary | 25 | not enumerated | 9 | at most 9 | witness attaining the proved bound theta(H)^2 = 9 |
| 25 | reversed | 25 | not enumerated | 16 | 16 | witness attaining the proved bound theta(Hbar)^2 = 16 |

At every prime the number of maximum codes equals p(p-1)/2, every one is a nonsquare-slope line, and the histogram of m(C) is (p-1)/2 lines with value 0 (the zero-intercept lines y = ax) and p(p-1)/2 - (p-1)/2 lines with value (p-1)/4. The size q + 1 search finds nothing in all ten cases. The positive-mode lemma of item 2 holds exactly on every enumerated code at q <= 17 and on the q = 25 witnesses (at 9 and 25 it holds with nonuniform marginals, as expected over F_{r^2}). The q = 9 witness-mode result agrees with full enumeration. Witnesses (field elements indexed a + r b for a + b i, i^2 a nonresidue mod r): q = 25 ordinary has restricted part {1, 1+i, 1+4i}^2, a product of two 3-element independent sets of H; q = 25 reversed has restricted part F_5^x times F_5^x from the code F_5 times F_5. Run time about 4 s; the output file is byte-identical on rerun (SHA-256 94fb7d24371d5115af25d9cff03c142bf6315d7f148e4ef6d04dbfb281bb0770; script SHA-256 f20c5f8bb7963ddd7761b0c0b38645ea1f24050398df1e8bfd63308c1c65ccc8).

Scope of the q = 25 rows: the maximum is exact because the witness meets an upper bound that is a theorem (theta multiplicativity and the exact square-order theta values of research/square-order-control.md), not because all maximum codes were enumerated; a pure-Python enumeration of all maximum codes at 25 did not finish in several minutes and was stopped.

Readings against the predictions:

- Primes 5, 13, 17: the maximum is exactly (p-1)/4 in both orientations, as predicted; zero-intercept lines give 0.
- q = 9: ordinary maximum 4 equals the theta bound ((r+1)/2)^2 = 4 and exceeds the line count (q-1)/4 = 2; reversed maximum 4 equals (r-1)^2, attained (among others) by F_3 times F_3.
- q = 25: ordinary 9 = ((r+1)/2)^2, reversed 16 = (r-1)^2 from F_5 times F_5. So the ordinary-square observable is exactly ((r+1)/2)^2 / q at 9 and 25, consistent with the candidate's "tends to 1/4", and the reversed one is (r-1)^2 / q, consistent with "tends to 1".
- alpha of the strong square equals q in all ten cases (exact search plus the theorem alpha <= theta(P_q)^2 = q).

The finite check confirms the arithmetic and the theorem at small orders. It does not by itself prove the prime statement; the proof in item 2 does.

## 4. Scope and novelty

**Against the record.** The route is not new. The record already contains the same certificate and the same payoff: an independent set of size m in H boxtimes H gives theta_+ <= n/sqrt(m), and m >= (1/2+eps)n = (1/4+eps/2)p would give a fixed coefficient below 1 (research/native-claude-audit-203.md, post-lock screen; round-203 acceptance, failed_paths: "A code attaining a fixed relative gain above n/2 would yield a proportional upper theta gain"). R204 (research/gpt-partial-matching-gain-204.md, round-204 acceptance) constructs n/2 + 1 words in Q^2 for every eligible q by augmenting the nonsquare-slope line, and proves that matchings on curves of degree 2 <= D = o(p^{1/4}) (genus-zero components up to o(sqrt p)) eventually have at most n/2 + 1 words; R205 and R206 study the fractional matching-conflict theta. The open items cand:partial-matching-prime-gain and cand:matching-conflict-fractional-gain are on record, and coordination/round-204.json notes that the two-letter certificate may also use codes with repeated coordinates. R203 proves the upper side alpha(H boxtimes H) <= (1+o(1))n. The candidate's appended record did not include R203 to R206, so its "Pass against the appended record" is accurate for what it saw but not for the repository.

**What is new.** The classification of maximum ambient codes at primes (item 2) does not appear in the record. The R204 audit (research/native-claude-audit-204.md) notes that direction theorems "have stronger hypotheses"; the candidate supplies the missing bridge (equality in the theta bound forces a full permutation with only nonsquare slopes), after which the direction theorem applies. I did not search the literature for a prior statement of this classification; it may be known.

**Scope statement.** Correct. The refutation retires only "take a maximum ambient code of size p and restrict it to Q^2". It says nothing about codes built inside Q^2, nor about restrictions of nonmaximum ambient codes (for |C| = p - 1 the constant mode leaves slack 1 - 1/p and no axis zero is forced). In addition, the retired family was already dominated: its optimum n/2 is one word below the recorded R204 construction n/2 + 1, so the refutation removes no live candidate. It closes no registered branch.

**Nearby variants.** I considered three and none passes the filters of coordination/drafts/round-296-convergence-rules.md as one decidable question.

- Unrestricted codes in H boxtimes H with m >= (1/2+eps)n for all large primes. This is the recorded open question (general-code form of cand:partial-matching-prime-gain). It has the right control orientation for the theta_+ milestone (fails on the ordinary square, since m <= ((r+1)/2)^2; the reversed square attains (r-1)^2), but no prime-specific mechanism is known, R204 already excludes low-degree algebraic constructions, and the recorded small-prime matching optima (n = 6, 8, 14, 18, 20 giving 6, 7, 12, 13, 13 at q = 13, 17, 29, 37, 41) have ratios m/n of 1, 0.875, 0.857, 0.72, 0.65, declining and undecided; finite data at this size do not indicate either outcome. Not new, and no reason to expect a definite outcome in one round.
- Restriction of maximum ambient codes in higher strong powers P_p^{boxtimes k}, k >= 4 even, of size p^{k/2}, asking for |C intersect Q^k| >= ((1/4+delta)p)^{k/2}. The equality argument still forces all positive axis modes to vanish, but marginals are then uniform with fibres p^{k/2-1}, not permutations, so the direction theorem no longer applies and the refutation does escape. However this is a subcase of the k-th power version of the same recorded construction question, products of planar codes give only alpha(H boxtimes H)^{k/2}, and generic linear codes give density 4^{-k} + O(p^{-1/2}) by character sums (heuristic). No prime-specific step, no evidence, and no definite one-round outcome. I record it only as the formal escape; I do not propose it.
- Near-maximum ambient codes (size p - O(1)) restricted to Q^2. A stability version of the classification would put them within O(1) words of a line, giving n/2 + O(1); this is again dominated by the recorded question and pays nothing.

## 5. Verdict

The implication is correct; the refutation is correct at every prime p = 1 mod 4, in both orientations, with one attribution correction (the direction theorem is Blokhuis-Ball-Brouwer-Storme-Szonyi 1999, Theorem 1.1; its prime case is Redei / Lovasz-Schrijver); the finite check confirms every stated prediction exactly. The route is a subfamily of the recorded R203 to R206 strong-square construction route, its optimum n/2 is below the recorded n/2 + 1, and the refutation retires no live candidate and closes no registered branch. No nearby variant passes the convergence-rule filters as a single decidable question with a prime-specific step.

**Confirm the pause.** No R331 question is proposed. Items worth recording: (proof) the classification of maximum independent sets of P_p boxtimes P_p at primes as nonsquare-slope lines, with max m(C) = (p-1)/4; (finite evidence) the exact maxima in the table above; (record correction) the candidate's route is not new against the full repository.
