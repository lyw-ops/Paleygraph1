# R328 independent audit of the route-selection report

**Overall verdict: confirmed, with minor corrections. No candidate on either line passes the convergence-rule filters, and I also recommend keeping the pause.** Proposition P is correct as stated. Readings X1 and X2 are correct derivations from R20 (5) and R20 (7). X2 does settle the subgroup case of M1, conditional on R20 and on the theorems R20 cites. The finite rows I spot-checked reproduce. Every rejection in the report stands. For L1-a the decisive reasons are the missing input and the missing test case; the restatement reason (filter 5) is weaker than the report says.

Role and status. I am a fresh Claude Opus subagent, the R328 independent auditor. I did not write the candidate. The GPT quota is exhausted, so this audit replaces the usual GPT check. It is an agent audit. It is not human acceptance and it is not mathematical certification. I dispatched nothing, committed nothing and edited no coordination record. I wrote only this file. My spot-check scripts are in my session scratchpad, and their hashes are listed in the appendix.

Frozen inputs. research/claude-route-select-328.md, SHA-256 f88c6175268c4e27cfb0ad31d976adebde15fc456be66c52d06d7355a1e39032, which matches the brief. Checker research/paley-328-route-select-check.py, f9dea071d522d0dad9ff668868797c48940cb88ed6a3a2439a48e69ef2345198. Saved output research/paley-328-route-select-check.jsonl, a578f7cb56f9fff860d4a13dd3bcb77f0fad118fc49a93a764be0d25ec78a9b1. R20 research/parallel-rectangle-20.md, 5a2bab72af7de9f1b9abdae5091172ce1375f93e6a3a7480633ea142a612d333. That is the hash bound in research/round-322-acceptance.json. I did not run the full checker; the coordinator replays it.

What I read. AGENTS.md, docs/WORKFLOW.md, the mission and both briefs, coordination/user-hold.json, the convergence rules (coordination/drafts/round-296-convergence-rules.md), the candidate, its checker and output, and R20 sections 1 to 5. Also: the R323 worker report (definitions and tables) and its checker's `structure` function; the notation and route (b) of the R324 report; R326 in full, sections 0 to 3 and 5 to 8; the M1 statement and the controls of R327; the R326 audit (Proposition A and Lemma W); the R327 audit lines that mention subgroups; the round-322 and round-326 acceptances; the R309 near-clique literature note; the R321 checkpoint; and the R320 independent check, items 1, 3 and 6 and its recommendation. I read no web source. I did not re-read the theorems R20 cites (Katz's bound as stated in Xi, Lemma 2.2; Xi's Theorem 1.1; Mit'kin's bound as stated in Macourt-Shkredov-Shparlinski, Lemma 2.1) at their sources.

Labels. **Checked** means I verified the argument line by line. **Conditional** means correct given a named input that has not been audited. **Finite** means my own binary64 computation. **Heuristic** means neither.

## Verdict table

| Item | Verdict |
|---|---|
| 1. Proposition P | **Checked, correct.** The definitions agree with R323 and R324. Two cosmetic corrections (section 1.3). |
| 2a. X1 (bounded multiplicative ratio energy excludes near-cliques) | **Correct, conditional on R20 (1).** It is a field-general L2 form of the rich-ratio criterion already stated in R20 section 4 and R324 route (b), step 3. It is new only on the R326 and R327 record. |
| 2b. X2 (subgroup case of M1 from R20 (7)) | **Correct, conditional on R20 (7)**, that is, on R20 (1), (3) to (6) and the theorems cited there. It proves the subgroup case of M1 qualitatively. It contradicts the parenthetical example in the round-326 acceptance. It does not make M1, R326 or R327 redundant. |
| 2c. X2 side claims (positive-density subsets of a coset; Proposition N) | **Correct, conditional on R20 (7).** Proposition N is covered only in a thin top slice of its window. |
| 3a. Capped LP rows, prime and square | **Reproduced** by an independent unfolded LP on five rows: two at p = 2017 and three at squares (29^2, 43^2, 59^2). |
| 3b. `l2_minimal_law` rows | **Reproduced** on 8 rows. Largest difference 3.7e-14. The arcsine limits 3.70 and 8.40 are confirmed. |
| 3c. `r323_density` rows | **Reproduced** exactly (34 of 34 rows) from the saved R323 JSONL. The density statements in the text are accurate, apart from one rounding (9.37 is given as 9.3). |
| 4a. Reject L1-a | **Correct.** Reasons (ii) and (iii) hold and are decisive. Reason (i) is overstated (section 4.1). |
| 4b. Reject the multiplicative-ratio-energy route | **Correct.** |
| 4c. Reject L2-d | **Correct.** |
| 4d. Reject L2-e | **Correct.** |
| 4e. Reject the outside routes | **Correct.** The trace-function probe argument is heuristic, as the report labels it. |
| 4f. Independent judgment | **No passing candidate, including ones the selector did not name. Keep the pause.** |

## 1. Proposition P

### 1.1 Definitions checked against R322 to R324

From R323 ("What was minimized") and R324 section 0: Q is the group of nonzero squares of F_q, n = (q-1)/2, r = sqrt(q), s(x) = chi(1-x), D_- = {x in Q : s(x) = -1}, and the probability mu is conjugation invariant on the nonzero characters. g = sum_j mu_j j is real. B = r^{-1} sum_{D_-} g and V = r^{-1} min_m sum_{D_-} |g - m|. ||mu|| is the unfolded counting-measure norm, which is the convention of the R323 `structure` function (effective_support = 1/(mu.mu) on the unfolded vector). R324 also gives sum_Q g^2 = n ||mu||^2. The candidate uses the same objects.

### 1.2 Proof, line by line

- S is the intersection of the simplex on the nonzero characters, the linear subspace of conjugation-invariant vectors, and the half-space B <= -1/2 + e, because B is linear in mu. S is convex and compact. When it is nonempty, the least-norm element mu_e exists and is unique. **Checked.**
- mu_e is the projection of 0 onto S, so <mu_e, mu - mu_e> >= 0 for every mu in S. Expanding ||mu||^2 = ||mu_e + delta||^2 gives ||delta||^2 <= ||mu||^2 - ||mu_e||^2. **Checked.**
- N(h) = min_m sum_{D_-} |h - m| is the quotient l^1 seminorm modulo constants. It is subadditive (take m = m_1 + m_2) and absolutely homogeneous. V(mu) = r^{-1} N(g_mu), and mu -> g_mu is linear, so V(mu) >= V(mu_e) - r^{-1} N(g_delta). **Checked.**
- N(g_delta) <= sum_{D_-} |g_delta| (take m = 0), which is at most sqrt(d) (sum_{D_-} g_delta^2)^{1/2} by Cauchy-Schwarz, which is at most sqrt(d) (sum_Q g_delta^2)^{1/2} = sqrt(d n) ||delta||, by Parseval with counting measure on Q. **Checked.**
- d = |D_-|. For q = 1 mod 4 the cyclotomic number gives d = (q-1)/4 exactly; R324 writes d = n/2. So sqrt(d)/r = sqrt((q-1)/(4q)) < 1/2 for every odd q = 1 mod 4, prime or not. **Checked.**
- Combining: V(mu) >= V(mu_e) - (1/2) sqrt(n ||delta||^2) >= V(mu_e) - (1/2) sqrt(n ||mu||^2 - n ||mu_e||^2). **Checked.** QED.

The closed form of mu_e is also right. R324 gives sum_{D_-} j = -(1 + r k(j))/2 for j != 0, so the strip constraint is sum_j mu_j k(j) >= 1 - 2e - 1/r. The KKT conditions for minimizing ||mu||^2 under the simplex constraint and one active linear inequality give mu_j proportional to (k(j) - k_0)_+. Conjugation invariance is automatic because k is real and even. The implication stated in L2-d (V >= e whenever n ||mu||^2 <= n ||mu_e||^2 + 4 (v - e)^2) is the same inequality rearranged. **Checked.**

Finite (my own `minlaw.py`). On 1009 and 31^2, at both widths, I checked Proposition P on 2 x 3 capped-LP minimizers and on 2 x 2 x 40 random strip mixtures, keeping only those that land in the strip (129 laws in all). The smallest slack V - RHS was 0.056, so no law came close to violating it.

### 1.3 Corrections (cosmetic)

- The candidate says the transform of mu_e is "a fixed combination of hypergeometric trace functions". (k - k_0)_+ is not a polynomial in k. It is an infinite Chebyshev series, or a uniform limit of finite combinations. The phrase should read "a uniformly convergent series of".
- In section 3.3 (ii) the R323 minimizer at p = 32009, e = .01 has n ||mu||^2 = 9.37, not 9.3. Section 3.3, reading 3, should say "9.0 to 9.4". With 9.37 the right side of Proposition P is 0.604 - 0.70 < 0, so the conclusion (vacuous on the near-extremal laws) is unchanged.

## 2. R20 and readings X1, X2

### 2.1 R20 sections 1 and 2, as far as X1 and X2 need them

- **(1), off-identity bound.** The binomial expansion of P_{M,rho}(Re z) has absolute coefficients summing to one, and the weighted sum of |l| is at most sqrt(M/2) by the binomial variance. With the moment bound (2), and 2/(p-1) for j = 0 plus 2/(p-1) for the two omitted lifts, this gives sqrt(M/(2p)) + 4/(p-1). **Checked, conditional on (2).** (2) is Katz's bound for a hypergeometric sum of type (l, l) at a lisse parameter. The rank is l, the weight is 2l - 1, and the parameter is x != 1. That is the stated l p^{(2l-1)/2}. I did not re-read Xi, Lemma 2.2. The x = 1 bound rests on Xi's Theorem 1.1, which I also did not re-read.
- **(1), the other two bounds.** Parseval with P_M^2 = P_{2M} gives ||a_M||_2^2 = n^{-1} sum_j P_{2M}(k(j)). With the arcsine constant term 4^{-M} binom(2M, M), this is << M^{-1/2}. **Checked, given the discrepancy input.**
- **(5).** sum_j P(k(j)) |ghat(j)|^2 = sum_u a_M(u) c_g(u^{+-1}) with c_g(u) = sum_x g(ux) conj(g(x)) and |c_g(u)| <= r_X(u) whenever supp g lies in X. Splitting at R and using Cauchy-Schwarz on the low part gives the candidate's display. **Checked.** The derivation uses the shape of X only through r_X, as the candidate says.
- **(3) and (4).** For u != 1, solutions of 1 - x = u(1 - y) with x, y in B correspond to alpha x + beta y = 1 with alpha = 1/(1-u) and beta = 1 - alpha, so r(u) + 1 = N(alpha B, beta B). A cell with N solutions contains exactly N values of u. Mit'kin's bound gives |Theta_t| << b^2/t^3 for t above a fixed t_0, so |{u : r(u) >= t}| << b^2/t^2, which is of order p/t^2. (4) follows by summation by parts. **Checked, conditional on the cited Mit'kin bound and its range condition**, which I did not re-read.
- **(6) and (7).** With ||g||^2 >= c' sqrt(p) and R = M, the normalized error is O(M^{-1/2} + M^{-1/4} sqrt(log 2M)). The step 1 - ((1 + rho u)/2)^M <= M(1 - rho u)/2 on [-1, 1], with Parseval, gives (7). **Checked.**
- **Finite (my own `r20cap.py`).** At p = 1009 and 4001, and at 31^2, for both signs and M = 1, 4, 16, 64, the off-identity bound in (1) holds. The largest ratio of max |a_M(x)| to the bound is 0.69, at M = 4 on 31^2. The pairing identity behind (5) holds to 7e-15 on random g. The square rows agree with the candidate's remark that (1) is not the prime-specific step.

R20 has no acceptance record of its own. Its section 3 is the input of the proved R322 exclusion, and the round-322 acceptance binds the same bytes I read.

### 2.2 X1

What is proved. Take g = 1_X in the identity behind (5), with no split (R = infinity) and rho = +1. The left side is at most |X| (|a_M(1)| + sqrt(C) ||a_M||_2) = |X| O(M^{-1/2} + sqrt(C) (M^{-1/4} + p^{-1/8})). This is below |X|/2 for M of order C^2 and p large. Then (7)'s last step gives <1_X, (I - T) 1_X> >= |X|/M. **Correct, conditional on R20 (1)** (the off-identity bound is not used; only |a_M(1)| and ||a_M||_2 enter). Two remarks:

- The hypothesis |X| >= sqrt(p)/2 is not needed, because the energy is normalized by |X|^2.
- The near-clique consequence is right. At an anchor b of bad degree at most eps' n, X = (A - b) cap Q has |X| >= n - 1 - eps' n and <1_X, T 1_X> >= (|X|^2 - |X| - 2 eps n^2)/r, so n <= (1 - 1/M(C) + O(eps)) sqrt(p). The constant "2 eps_0" in the contrapositive depends on how "good anchor" is defined. It is absorbed by the unspecified c up to a bounded factor.

Novelty. X1 is the L2-energy form of the rich-ratio criterion in R20 section 4 and R324 route (b), step 3, specialized to anchored translates of near-cliques. The candidate cites route (b). R326 and R327 indeed do not mention R20 (I searched both reports, both audits, both acceptances and both checkpoints). So "new on the R326 to R327 record" is accurate. It is not a new mechanism for the project.

Field-general. The candidate says X1 holds over every field once R20 (1) does. I agree that (1)'s off-identity part is field-general; Katz's bound holds over every F_q, and my 31^2 rows are consistent with it. X1 needs only |a_M(1)| and ||a_M||_2, that is, the arcsine discrepancy over F_q. I did not check that over F_{r^2}. On squares, X = F_r^x at the anchor 0 of the subfield clique has sum_{u != 1} r_X(u)^2 of order r^3 = |X|^3, so X1 is not contradicted there.

### 2.3 X2

What is proved, and by which display. Let p = 1 mod 4 be prime, and let B be a subgroup of Q of order b in [sqrt(p)/2, 2 sqrt(p)] with chi(1 - u) = +1 for every u in B other than 1 and -1. Put Y' = {1 - u : u in B, chi(1 - u) = 1}, which lies in Q cap (1 - B), and g = 1_{Y'}.

1. ||g||^2 >= b - 2, with equality in the matching case -1 in B, chi(2) = -1. **Checked.**
2. For distinct u, w, chi((1-u) - (1-w)) = chi(w - u) = chi(u) chi(w/u - 1) = chi(1 - w/u), using chi(-1) = 1 and u in Q. This is +1 unless w/u = -1 (or w = u). So <g, T g> >= (b-2)((b-4) - 1)/r = (b-2)(b-5)/r. **Checked.**
3. **R20 (7)** with c = 1/2, C = 2, c' about 1/2, rho = +1 and v = 1 gives (b-2) - (b-2)(b-5)/r >= (b-2)/M, that is, b <= (1 - 1/M) sqrt(p) + 5. **Checked.**
4. Orders below sqrt(p)/2 satisfy M1 trivially. Orders above 2 sqrt(p) are excluded by the second-moment bound n <= sqrt(p) + 3. So M1 holds for every subgroup of Q whose bad graph is the negation matching, with c_0 slightly less than 1/M and large p, where M = M(1/2, 2, 1/2) is the fixed constant of R20. **Proved, conditional on R20 (7)** and, through it, on R20 (1), (3) to (6), Katz's bound, Xi's Theorem 1.1 and Mit'kin's bound.

The result is qualitative. M and the prime threshold are not explicit, so no finite scan can test it.

Side claims. (a) RNC for subsets of positive density delta of a shifted coset s B + a_0 with |B| comparable to sqrt(p): anchor at b = a_0 + s u_0 in A. Then A - b lies in -s u_0 (1 - B) union {0}, so R20 (7) applies with v = -s u_0 after scaling, and M depends on delta and the comparison constants. **Correct, conditional.** (b) Proposition N of the R309 note: with k defects, <g, T g> >= ((b-1-k)(b-2-k) - 2k(b-1-k))/r, so k >= (b - 2 - (1 - 1/M) sqrt(p))/3. That is a positive proportion when b >= (1 + delta)(1 - 1/M) sqrt(p). If the majority sign is -1, scale by a nonsquare v; the same count applies with rho = +1. **Correct, conditional.** The covered orders are only (1 + delta)(1 - 1/M) sqrt(p) < b <= sqrt(p - 1), a thin slice at the top of Proposition N's window sqrt(n) < d <= sqrt(2n), because M is large. The candidate's wording ("orders that exceed (1 - 1/M) sqrt(p) by a fixed factor") is accurate. The note should add that the slice is thin.

Relation to R326 and R327.

- **Contradicted (conditionally):** research/round-326-acceptance.json lists "Minimal open instance M1: bad graph a perfect matching (for example a subgroup whose only defect is u = -1); only n <= sqrt(p) + 3 is known." For the subgroup example, R20 (7) gives n <= (1 - 1/M) sqrt(p) + 5. R326 section 7 presents the subgroup case as part of "the smallest instance not covered by anything above", and R326 section 3 says it is unknown whether the single-defect subgroup is realizable near sqrt(p). Both are superseded for subgroups at large p, conditional on R20.
- **Not contradicted:** R326 section 4.3 (the forced-vanishing count reaches lambda = 1 also for the subgroup version) is a statement about that method, and it stands. R327's M1 is the general statement |N(a)| <= 1, which remains open. Its "not proved" list describes R327's own work. The R327 audit's NV tests on subgroup configurations concern NV for abstract configurations, not M1.
- **Not made redundant:** general perfect matchings, which are the open core of M1, have no coset structure, so X2 does not reach them. R326 Theorem S, Proposition 2, Lemma 4 and R327 Theorem A are unaffected.

The correction belongs in the record as a conditional statement. Under the convergence rules it is a diagnostic, because it carries a subgroup hypothesis.

## 3. Finite data

All my computations are binary64, with independent field tables (`fields.py`). For F_{r^2} I used F_r[t]/(t^2 + t + c) and Euler's criterion in the field, not the norm. The LP uses unfolded variables, explicit conjugation equalities, and every point of D_- as a row, so the formulation differs from the candidate's folded one. Solver: HiGHS through scipy.

| Row | Candidate V (saved) | My LP objective | My re-evaluated V | HiGHS dual objective |
|---|---|---|---|---|
| p = 2017, e = .05, L = 6 | 0.16971963709 | 0.16971963708 | 0.16971963708 | 0.16971963708 |
| p = 2017, e = .05, L = inf | 0.16657910309 | 0.16657909942 | 0.16657909942 | 0.16657909942 |
| q = 29^2, e = .05, L = 12 | 0.04323619981 | 0.04323619981 | 0.04323619981 | 0.04323619981 |
| q = 43^2, e = .01, L = 16 | 0.14694802596 | 0.14694802569 | 0.14694802569 | 0.14694802569 |
| q = 59^2, e = .05, L = 5 | 0.14330685023 | 0.14330685022 | 0.14330685022 | 0.14330685022 |

The largest difference is 3.7e-9, at the uncapped 2017 row, within the candidate's stated solver tolerance. My uncapped 2017 value equals the R323 value 0.166579 and returns the same n max mu = 8.289. On the saved file, all 117 capped rows are status ok. The largest strip residual is 1.04e-7 and the largest V versus objective gap is 6.9e-7, as stated. The dual objectives are HiGHS's binary64 values, not certified bounds.

`l2_minimal_law`: I recomputed p = 4001 and 32009 and q = 59^2 and 101^2 at both widths from my own tables, getting the same k_0, n ||mu_e||^2 and V(mu_e) to 3.7e-14. That the law does not depend on the generator is expected. The arcsine limits of n ||mu_e||^2 are 3.7004 (e = .05) and 8.3995 (e = .01), matching the candidate's 3.70 and 8.40.

`r323_density`: I parsed research/paley-323-unrestricted-dispersion-check.jsonl myself. The 34 side -1 LP rows give the same V, n max mu and n ||mu||^2 as the candidate's rows, with a largest difference of 0. The text's ranges (n max mu 10.7 to 12.4 at e = .05 and 15.8 to 23.2 at e = .01 for 3037 to 32009) are right. These describe the returned LP vertices, which need not be unique minimizers, so "the uncapped prime minimizers are laws of bounded density" should read "the returned minimizers".

Interpretive caution (heuristic, not an error of fact). Reading 1 says that on squares the capped minimum at fixed L "rises with r toward the prime values". At L = 5, e = .05 the sequence 0.054, 0.128, 0.099, 0.115, 0.143, 0.193 is not monotone, and r = 61 exceeds all three prime values. The candidate does flag the noise. The L/r scaling is a description of six fields, not a law.

## 4. The verdict

### 4.1 The rejected candidates

- **L1-a.** I checked it against the R320 independent check. Item 1 gives D >= E/32 on the high branch and I_2 <= E/2 there. Item 6 states the c(h) - B route as an illustration of what would change the recommendation. On saved ordinary primes E/sqrt(T) <= 0.018706. Reasons (ii) (no tool controls the correlations after the nonlinear warm price; R317, R318, R20 and Hanson-Petridis do not) and (iii) (the hypothesis is empty at every reachable size, so a round cannot end in a definite refutation) are correct, and each alone fails filter 6. Reason (i) is overstated. As a statement, L1-a is implied by the global small-energy obligation and implies the high-branch one, and it constrains low-branch receivers too. It is the R320 auditor's own sufficient form, not a restatement of a retired route. What is missing is an input that derives it from the priced orbit. That is the recorded reopening condition, and it is unmet. **Rejection correct.**
- **The multiplicative-ratio-energy route (X1 as an assignment).** The prime-specific step would be an anchored ratio-energy bound within a constant of random, for the translates of an arbitrary near-clique of size sqrt(p). The power-saving sum-product energy bounds for shifted sets that I know are far from a constant times |X|^2. This is my recollection, not checked at source. Such a bound would be at least as strong as RNC for the sets it covers. RNC itself pays no named step of L2: it is the weakest necessary consequence of U(c) on record. So filters 2, 4 and 6 fail. The candidate's "as hard as RNC" is a judgment, not an equivalence. The rejection does not depend on it. **Rejection correct.**
- **L2-d.** It is field-general and predicted true on all four controls, with no prime-specific companion (filter 2). Its radius misses the near-extremal laws: the slack is -0.10 at p = 32009, e = .01, and about -0.31 at e = .05 (filter 4). It pays a corner of the diffuse half. **Rejection correct.** I agree that it is the most decidable statement in the review. That is not enough under the rules.
- **L2-e.** It is a finite control with no proof assignment downstream. The rules record such a control; they do not dispatch it. **Rejection correct.**
- **Outside routes.** The exact polynomial route was retired by R195, as stated. The trace-function probe argument is labeled heuristic, and the label is accurate. I found no third milestone. **Rejection correct.**

### 4.2 Independent search

Candidates I considered that the selector did not name, or named only in passing:

1. **The bounded-density dispersion statement over every F_q.** For every L there is v(L) > 0 such that for every large odd q = 1 mod 4, every strip law with max mu <= L/n has V >= v(L). The capped LP rows make it plausible on all four controls. It fails filter 4: it does not cover laws with a few atoms between L/n and 1/sqrt(p), so with U(c) it still leaves a gap. It also fails filter 6: R324 recorded no proof plan for the diffuse half, and nothing since supplies one.
2. **The X1 and Proposition A combination.** A counterexample to RNC must have additive energy at least (3 - delta) n^2 (R326 audit, Proposition A) and anchored multiplicative ratio energy above C n^2 at every good anchor (X1). Proving that no set of size near sqrt(p) has both, with additive energy below n^3/K (Theorem S), needs a sum-product statement at constant-times-random energy. That is open and of Paley-graph-conjecture strength (filter 6). Over squares the subfield is excluded only by the additive-structure step, so the prime-specific step would be Theorem S plus an unknown bridge.
3. **M1 for general perfect matchings through anchored translates.** This needs the same ratio-energy input as X1 for unstructured sets. Same failure.
4. **An audit of R20 sections 1 to 3 together with X1 and X2** (the candidate's section 7, item 1). This audit has done the derivation part. What remains is checking the three cited theorems at source. That is a literature check and a record correction, not a research round, and it advances neither line.

I find no candidate on either line that meets all six filters and is decidable in one round. A pause is the correct outcome. I recommend no round.

### 4.3 Recommended record corrections (for the coordinator; I edited nothing)

- Record X2 as a conditional diagnostic: "the subgroup case of M1 follows from R20 (7), conditional on R20 and its cited theorems". Amend the parenthetical example in the round-326 open-obligation line accordingly. M1 for general perfect matchings remains open.
- Record X1 as the field-general L2 form of the R20 section 4 and R324 route (b) criterion, specialized to near-cliques.
- Record Proposition P as an elementary, field-general statement, now audited, that is vacuous on the R323 near-extremal laws.

## Report in three lines

- **Proved or refuted:** none toward the target. Audited here: Proposition P (correct); X1 and X2 (correct derivations from R20 (5) and (7), conditional on R20 and its cited theorems). X2 settles the subgroup case of M1 qualitatively. Finite rows reproduced.
- **Retired or rejected:** I confirm the rejections of L1-a, the multiplicative-ratio-energy route, L2-d, L2-e and the outside routes. For L1-a the decisive reasons are the missing input and the missing test case, not the restatement.
- **Next single question:** none. Keep the pause; rounds 329 to 335 stay unused unless the user decides otherwise.

## Appendix: scripts and hashes

All are in /private/tmp/claude-501/s/847047562944/scratchpad/a328/ (session scratchpad, not durable). Run with `OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B <script>` from that directory. They import no repository module and only read the saved R323 JSONL.

| File | SHA-256 | Purpose |
|---|---|---|
| fields.py | 88cdef561d089e1b56f96ddd6c8874acc912e843c92c13eda052b3b3dac0fcc4 | prime and F_{r^2} sign tables (Euler's criterion; t^2 + t + c model) |
| caplp.py | 4a6503e50e858a91d321d8f68ec5ec7a1f0db3d1563dd1bba2937ae742ced303 | unfolded capped strip LP, five spot rows (about 13 s) |
| minlaw.py | aa67a5a317b0dd39772c52e83ef5e6c175d68d45cc7a6744fdf8c7c4733dadd6 | least-norm law, arcsine limits, Proposition P test, R323 density parse |
| minlaw.out | cefa141e80795998507e9f788b94c05c184c5e61a993afc13a9fa466cba19379 | output of minlaw.py |
| r20cap.py | 461083f0844a95002a789e05183f410baf65c70499665b2d9b70bccc3676ea56 | R20 (1) bounds and the pairing identity behind (5) |
| r20cap.out | 409169aef8ca518bd05619cdd448b02cb9850392aa701ebd4a2deb66f16de69a | output of r20cap.py |

Repository inputs read by hash: research/paley-323-unrestricted-dispersion-check.jsonl 8039ebf55731f6e4dd7a5ebc0ae15c810ce39caaa66c8272343f977cf1f4ca4b; the candidate, checker, output and R20 as listed at the top.
