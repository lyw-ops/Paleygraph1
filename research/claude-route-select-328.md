# R328 route selection after the U(c) campaign

**Verdict: no candidate passes the filters. I recommend keeping the pause.** On both open lines the strongest question I could form is either a restatement of an obligation already on record, or a field-general partial statement with no prime-specific companion that closes the rest, or a statement with no realistic chance of a definite outcome in one round. Rounds 329 to 335 should stay unused unless the user decides otherwise.

Role and status. I am a Claude Fable 5.2 subagent acting as the R328 route selector. Route choice is normally delegated to GPT; the user delegated it to Claude Fable for this round because the Codex quota is exhausted (coordination/user-hold.json, amendment of 2026-12-08). This is an agent review. It is not human acceptance, not an audit of any earlier round and not a mathematical certification. I dispatched nothing, committed nothing and edited no coordination record. I wrote this file, one checker and its saved output.

What I read. AGENTS.md, docs/WORKFLOW.md, the exported mission and brief, the convergence rules, the ledger head (R315 to R327) and its route table of 2026-11-18, checkpoints 315 to 327, the campaign log, R287 (display (7) and its hypotheses), R315, R320 with its independent check, R321 with its audit, R322 with its audit, the audits of R323 to R327, the R324 and R326 reports in part, the literature scan, R20 (parallel-rectangle-20.md), the R195 summary and the R309 near-clique note. I read no web source in this round. Two remarks below rely on my recollection of published incidence bounds; they are marked and should not be cited as checked.

Labels. **Proved here** means an elementary argument written out in this note and not audited. **Reading** means a consequence of an earlier note as that note is written, without a new audit of the earlier note. **Finite** means binary64 readings from the checker of section 5. **Heuristic** means neither.

## 1. The two lines as they stand

**L1, the delayed credited first tail.** The obligation is R287 (7): the positive part of U_R - V_R + int_C b_{d(y)}(y) dy - P_M^*, divided by N_T, tends to zero along qualifying primes, with the limit in p taken first at each fixed large M. R315 registered the high common-mass branch M(f) >= ||f||^2 / 2 of the full credited receiver. R316 to R319 produced audited diagnostics and parked the R314 (10) line. R320 and R321 reduced the high branch to one missing input: an estimate from the priced ordinary prime orbit for the odd-displacement correlations c(d) = sum_i f_i f_{i+d} of the fully credited receiver at E >= c sqrt(T), strong enough after clipping at 2E to give I_2 >= (1/2 + delta) E. The reopening condition is that estimate. Nothing in R322 to R327 concerns the priced orbit.

**L2, the static Fourier LP route to limsup theta_+ / sqrt(p) < 1.** The sufficient statement is the unrestricted strip dispersion estimate: for some fixed e > 0 and all large primes p = 1 mod 4, every conjugation-invariant probability mu on the nonzero characters of Q with B <= -1/2 + e has V >= e. R324 split it by effective support. For N_eff <= K sqrt(p) it follows from U(c). R325 showed U(c) equivalent to the non-sharp edge half of Kunisky's Conjecture 1.9 at a = 2 and barred trace methods with field-general term bounds. R326 and R327 examined the weakest consequence RNC and its minimal instance M1, and stopped twice under the R325 stop rule. For N_eff >> sqrt(p) there is no plan (R324 audit, section 4). The R324 reopening conditions are: a robust near-clique bound below sqrt(p); the a = 2 edge including the all-ones direction (the all-ones part was removed by R325); a proof plan for the order-one variance bound; an inverse theorem at the core size.

## 2. L1: strongest candidate and why it is rejected

**Candidate L1-a (the R320 check's own suggestion, made into one sentence).** For every fixed eta > 0 and c > 0 there are delta > 0 and p_0 such that for every prime p = 1 mod 4 with p >= p_0, on the ordinary zero-start cold and warm orbits with unit mark, bulk floors 0 and 1/(nT), T = ceil(n^{1/3}), a = floor(sqrt(T)), b = 4T and the full off-mark receiver f of R321, if E = ||f||^2 >= c sqrt(T) then there is an odd displacement h with c(h) - (1/n) sum_k (|A(k)| - 2E)_+ >= (1/2 + delta) E.

- Controls. Ordinary prime: predicted vacuously true, because the expected truth is E = o(sqrt(T)). Reversed square: false (the receiver sits on the even-index subfield comb, all odd correlations vanish, D / sqrt(T) is 0.84 to 0.92). Reversed prime and ordinary square: predicted vacuously true.
- Payment. By the R320 check, items 1 and 6, it closes the R315 high branch. It pays no fixed fraction of R287 (7) on the low branch.
- **Reason for rejection.** (i) On the branch it would close it is equivalent to the small-energy obligation E = o(sqrt(T)); R320 and R321 already established this for the clipped contrast, and choosing one shift h does not change it. Filter 5 fails. (ii) No input on record controls a product of two priced hinges. R317 (mod-p reduction of Jacobi sums) bounds cold bulk flux at low algebraic degree, R318 bounds marked work by Jacobi level, R20 and Hanson-Petridis act on static sets. The prime-specific step would have to enter where the warm price is subtracted before the positive part, and no tool is named for that step. (iii) No test case exists. On the saved ordinary primes E / sqrt(T) is at most 0.0187, so the hypothesis E >= c sqrt(T) is empty at every reachable size and a round cannot end with a definite refutation either. Filter 6 fails.

**Candidate L1-b, paying a fraction of R287 (7) directly.** I found no statement that is not one of the R314 to R319 diagnostics under a new name. The record after R319 is that each such reformulation was caught by its auditor.

**L1 judgment.** The reopening condition of R320 and R321 is not met by anything in R322 to R327 or in this review. Keep L1 paused.

## 3. L2: candidates and reasons

I list every candidate I considered seriously. None is ranked.

### 3.1 Restatements already named by the audits

- **U(c) in another form** (quantitative Chebotarev for the minor with rows N union {0} and columns D_+; approximate inverse; inverse theorem plus RNC). The R325 audit, section 6.2, classified these as restatements or as two open steps. I have nothing to add. Filter 5 fails.
- **UNV** (R327 audit, section 5.3). It is not a restatement, but the auditor found no proof technique, no genuine test case at searchable primes, and a payoff limited to M1 for perfect matchings. It also does not separate squares from primes. Filters 2 and 6 fail. I agree.
- **Lemma W** (R326 audit, section 6): push the field-general bound of Proposition A past random additive energy. It is predicted true on all four controls, and with Theorem S it still leaves the window between C n^2 and n^3/K. Filter 2 asks for a named prime-specific step that closes the remainder; none exists. Filter 4 fails.

### 3.2 A multiplicative companion to Proposition A, read off R20 (reading, new on the R326 to R327 record)

R326 and R327 describe the open core of RNC through additive energy only. R20 already contains a second mechanism, and R326 and R327 do not cite it.

**Reading of R20 (1) and the identity behind R20 (5).** Let p = 1 mod 4 be prime, X a subset of Q, g a function supported on X with |g| <= 1, and r_X(u) = |X cap uX|. For integers M >= 1 and real R >= 1,

    sum_j P_M(k(j)) |ghat(j)|^2  <=  |a_M(1)| ||g||^2
        + ||a_M||_2 ( sum_{u != 1, r_X(u) <= R} r_X(u)^2 )^{1/2}
        + ( sqrt(M/(2p)) + 4/(p-1) ) sum_{u != 1, r_X(u) > R} r_X(u),

with |a_M(1)| << M^{-1/2} + p^{-1/4} and ||a_M||_2 << M^{-1/4} + p^{-1/8}. R20 states this for X inside a shifted subgroup, but its derivation uses the shape of X only through the bound |sum_x g(ux) conj(g(x))| <= r_X(u). R20 says that only its (3) uses the prime field. I did not re-derive R20 (1) and did not check it over F_{r^2}.

Two consequences, both readings.

- **(X1) Sets with bounded multiplicative ratio energy are not near-cliques.** For every C there is M(C), of order C^2, such that for large p every X in Q with |X| >= sqrt(p)/2 and sum_{u != 1} r_X(u)^2 <= C |X|^2 has <1_X, (I - T) 1_X> >= |X| / M(C). Hence a set A with at most eps n^2 bad ordered pairs, one of whose good anchors b gives X = (A - b) cap Q with that energy bound, has n <= (1 - 1/M(C) + O(eps)) sqrt(p). Equivalently, a counterexample to RNC with constants (eps_0, c_0) must have sum_{u != 1} r_X(u)^2 >= c (c_0 + 2 eps_0)^{-1/2} n^2 for the anchored translate at **every** good anchor. This is the multiplicative analogue of R326 Proposition A. Unlike Proposition A it works at every constant C, with a tolerance that shrinks like C^{-2}.
- **(X2) The subgroup case of M1 is already covered by R20 (7).** Let B be a subgroup of Q of order b in [sqrt(p)/2, 2 sqrt(p)] with chi(1 - u) = +1 for all u in B except u = 1 and u = -1 (the configuration of R326 section 7 and of the R309 note). Take g the indicator of {1 - u : u in B, chi(1 - u) = 1}. Then ||g||^2 = b - 2 and <g, T g> >= (b - 2)(b - 5)/sqrt(p), so R20 (7) gives b <= (1 - 1/M) sqrt(p) + 5 with the fixed M of R20. The same argument gives RNC for subsets of positive density of a shifted subgroup of order comparable to sqrt(p), and, for subgroup orders that exceed (1 - 1/M) sqrt(p) by a fixed factor, it gives Proposition N of the R309 note with a positive proportion of defects. The R309 note reports that no such statement was found in the literature. The R322 audit found no acceptance record for R20 itself, and I did not audit R20.

**Why this is not a candidate.** (X1) holds over every field once R20 (1) does: the subfield has r_X(u) of order r for about r values of u and is outside its range. So it is a field-general necessary condition, a diagnostic in the sense of the convergence rules. The prime-specific step would be a bound of the R20 (3) type, |{u != 1 : r_X(u) >= t}| << p / t^{1+delta} with delta > 1/2 at bounded t, for the anchored translates of an arbitrary near-clique. For shifted subgroups Mit'kin's bound supplies it. For arbitrary near-cliques it is as hard as RNC. The R324 report (section 2.3, route (b), step 3) left open whether prime-field incidence theorems reach that exponent at the scale sqrt(p). My recollection (not checked at source) is that they do not: the point-line bound of Stevens and de Zeeuw for Cartesian products gives about n^5 / t^4 rich lines under a size condition that fails for bounded t at n = sqrt(p), and the collinear-triple bound of order n^{9/2} leaves a factor n^{1/2} above the random count n^4, while the cap argument needs the count within a constant of random. So the open core of RNC is now described from both sides: additive energy between about 3 n^2 and n^3/K (R326), and anchored multiplicative ratio energy above a large constant times n^2 at every good anchor (X1). It is still open, RNC is still strictly weaker than U(c), and U(c) still covers only N_eff <= K sqrt(p). (X2) is a restricted case with a subgroup hypothesis, and its payoff is a correction of the record, not a step of L2. Filters 3 and 4 fail for an assignment.

### 3.3 The diffuse half: one elementary inequality, one finite control, one candidate

The R324 audit records that the near-extremal laws at primes are diffuse and that the diffuse half has no plan. I looked for a first statement there.

**Proposition P (proved here, every odd q = 1 mod 4, every e for which the strip is nonempty).** Let S be the set of strip laws (conjugation-invariant probabilities on the nonzero characters with B <= -1/2 + e) and let mu_e be the element of S of least Euclidean norm. Then for every mu in S,

    V(mu) >= V(mu_e) - (1/2) sqrt( n ||mu||^2 - n ||mu_e||^2 ).

*Proof.* S is convex, so <mu_e, mu - mu_e> >= 0 and ||mu - mu_e||^2 <= ||mu||^2 - ||mu_e||^2. The map g -> r^{-1} min_m sum_{D_-} |g - m| is a seminorm. For the transform g_delta of delta = mu - mu_e it is at most r^{-1} sqrt(d) (sum_Q g_delta^2)^{1/2} = (sqrt(d)/r) sqrt(n) ||delta||, by Cauchy-Schwarz and Parseval, and sqrt(d)/r < 1/2. The triangle inequality finishes. QED

The minimizer is explicit: mu_e(j) is proportional to (k(j) - k_0)_+ off j = 0, with k_0 fixed by the strip. It is a function of the Jacobi value alone, so its transform is a fixed combination of hypergeometric trace functions (the functions whose Mellin transforms are the Chebyshev polynomials T_l(k(j)); the first is s itself).

**Finite (checker rows `l2_minimal_law`).** Each cell gives n times the squared norm of mu_e, then V(mu_e).

| Field | e = .05 | e = .01 |
|---|---|---|
| p = 1009 | 3.33, 0.263 | 5.61, 0.479 |
| p = 4001 | 3.42, 0.275 | 6.18, 0.534 |
| p = 16001 | 3.59, 0.291 | 7.29, 0.595 |
| p = 32009 | 3.59, 0.292 | 7.40, 0.604 |
| q = 31^2 | 3.05, 0.210 | 4.76, 0.372 |
| q = 59^2 | 3.32, 0.253 | 5.49, 0.457 |
| q = 61^2 | 3.51, 0.285 | 6.17, 0.492 |
| q = 101^2 | 3.46, 0.273 | 6.66, 0.542 |

The square readings follow the prime readings, as they should for a law that is a function of k(j). The arcsine limits of n ||mu_e||^2 are 3.70 and 8.40 (my quadrature, not in the checker); the finite values approach them slowly from below.

**Candidate L2-d.** For e = 1/100 there are v > 1/100 and q_0 such that for every odd prime power q = 1 mod 4 with q >= q_0 the least-norm strip law has V(mu_e) >= v. With Proposition P this gives V >= e for every strip law with n ||mu||^2 <= n ||mu_e||^2 + 4 (v - e)^2, over every field, with no hypothesis on the shape of mu.

- Controls. Predicted true on all four (field-general). On the ordinary square the subfield packet has n ||mu||^2 of order r and lies far outside the range, so there is no conflict with V = 0 there.
- Decidability. This is the most tractable statement in this review: one explicit law per field, a second moment and a sup bound of a fixed combination of trace functions, with inputs of the Katz and Deligne type already used in R20 (1) and R325 Theorem C. I would give a proof from cited theorems a fair chance in one round.
- **Reason for rejection.** (i) It is field-general and I can name no prime-specific step for the complement. Laws with n ||mu||^2 above the radius and N_eff >> sqrt(p) are covered neither by it nor by U(c). Filter 2 asks where the prime-specific step enters; here it does not enter. (ii) The radius does not reach the laws that matter. At p = 32009 and e = .01 the R323 minimizer has n ||mu||^2 = 9.3 against 7.40, so the right side of Proposition P is 0.604 - 0.69 < 0. At e = .05 it is 5.03 against 3.59, and 0.292 - 0.60 < 0. The inequality is vacuous exactly on the near-extremal laws. (iii) So it would pay a corner of the diffuse half, not a named step. Under the convergence rules that is a diagnostic. Filter 4 fails.

**Finite control run for this review (checker rows `capped_lp`).** To see whether the diffuse half is a field-general statement at all, I solved the strip problem with a pointwise cap mu_j <= L/n. The cap forces N_eff >= n/L and removes the subfield packet, whose atoms are 2/(r-1). V_cap is the minimum of V under the cap; L = inf is the R323 problem.

e = .05:

| Field | L = 5 | 6 | 8 | 12 | 20 | 40 | inf |
|---|---|---|---|---|---|---|---|
| p = 1009 | 0.171 | 0.159 | 0.156 | 0.155 | 0.155 | 0.155 | 0.155 |
| p = 2017 | 0.181 | 0.170 | 0.167 | 0.167 | 0.167 | 0.167 | 0.167 |
| p = 4001 | 0.176 | 0.163 | 0.155 | 0.154 | 0.154 | 0.154 | 0.154 |
| q = 19^2 | 0.054 | 0.040 | 0.022 | 0 | 0 | 0 | 0 |
| q = 29^2 | 0.128 | 0.106 | 0.082 | 0.043 | 0 | 0 | 0 |
| q = 31^2 | 0.099 | 0.082 | 0.064 | 0.034 | 0 | 0 | 0 |
| q = 43^2 | 0.115 | 0.096 | 0.082 | 0.058 | 0.016 | 0 | 0 |
| q = 59^2 | 0.143 | 0.127 | 0.114 | 0.093 | 0.054 | 0 | 0 |
| q = 61^2 | 0.193 | 0.173 | 0.156 | 0.129 | 0.081 | 0 | 0 |

e = .01:

| Field | L = 10 | 12 | 16 | 24 | 40 | inf |
|---|---|---|---|---|---|---|
| p = 1009 | 0.365 | 0.362 | 0.362 | 0.362 | 0.362 | 0.362 |
| p = 2017 | 0.441 | 0.432 | 0.429 | 0.429 | 0.429 | 0.429 |
| p = 4001 | 0.419 | 0.410 | 0.405 | 0.405 | 0.405 | 0.405 |
| q = 19^2 | 0.062 | 0.033 | 0 | 0 | 0 | 0 |
| q = 29^2 | 0.198 | 0.162 | 0.101 | 0.007 | 0 | 0 |
| q = 31^2 | 0.176 | 0.148 | 0.093 | 0.014 | 0 | 0 |
| q = 43^2 | 0.203 | 0.184 | 0.147 | 0.080 | 0 | 0 |
| q = 59^2 | 0.284 | 0.263 | 0.227 | 0.161 | 0.055 | 0 |
| q = 61^2 | 0.379 | 0.354 | 0.312 | 0.229 | 0.087 | 0 |

Entries printed 0 are below 1e-6. The uncapped prime rows agree with R323 to the printed digits.

Readings, all finite and binary64:

1. On ordinary squares the capped minimum at fixed L rises with r toward the prime values. At L = 5 and e = .05 it is 0.054, 0.128, 0.099, 0.115, 0.143, 0.193 for r = 19 to 61, against 0.171 to 0.181 at the three primes. The mass the capped minimizer puts on the subfield annihilator stays near its ceiling L/(r-1) (for example 0.078 at r = 59 and 61 with L = 5). So at these sizes the square obstruction enters only through atoms above the cap, and its effect at fixed L shrinks roughly like L/r.
2. At primes the cap stops binding at L between 8 and 24. The saved R323 minimizers have n max_j mu_j between 10.7 and 12.4 at e = .05 for the eight primes from 3037 to 32009, with no trend, and between 15.8 and 23.2 at e = .01, rising slowly (rows `r323_density`). So the uncapped prime minimizers are laws of bounded density at e = .05 on this range.
3. Their n ||mu||^2 is 5.0 at e = .05 and 9.0 to 9.3 at e = .01 from 12037 on, about 1.25 to 1.4 times the least possible value in the strip. They are close to as diffuse as the strip allows, but outside the radius of Proposition P.

What this changes: the finite picture now supports reading the diffuse half as a field-general statement about laws of bounded density, with the prime input needed only for atoms above a fixed multiple of 1/n. It does not supply a proof plan for bounded-density laws beyond the corner of Proposition P. For those laws a probe built from mu_e fails on a positive proportion of the near-aligned characters by the same independence heuristic the R324 report gives, and the law-dependent correction is the bilinear Jacobi problem again. It also does not cover laws with a few atoms between L/n and 1/sqrt(p), where neither a cap statement nor U(c) applies.

**Candidate L2-e, extending this control** (larger r, primes to 32009, a registered rule). It is decidable as finite evidence and cheap. I reject it as the next round: the trend is already visible above, its outcome would not start a proof assignment, and under the rules a control whose result leads to no proof draft is recorded, not dispatched.

### 3.4 Routes outside both lines

- **An exact polynomial argument for feasible rows.** The milestone concerns rows that vanish exactly on D_-, which is weaker than any robust statement, so an exact Stepanov-type argument could in principle avoid U(c). R195 examined exactly this (a Hanson-Petridis inequality for positive-definite functions) and refuted it for the method: the auxiliary polynomial detects exact adjacency only, the weighted statement is trivial on the clique-decomposable cone, and the LP optimizers are far from that cone. I found no new input. Retired route, filter 5.
- **An explicit dual probe from trace functions.** By the product identity the milestone is equivalent to a positive-definite function on Q supported on D_- and {1} with sum at least (1/2 + c) sqrt(p). Any family built from finitely many fixed trace functions has Fourier coefficients governed by a joint equidistribution law that is the same on every field, and on ordinary squares the optimum is exactly (r+1)/2. Heuristic: the limiting value of such a family cannot exceed 1/2, which matches the route table's entry that the three-column family gives no fixed leading improvement. A probe must have complexity growing with p, and I can name no construction. No candidate.
- **A different milestone.** The original target needs both theta_+ and theta_- at (1 + o(1)) sqrt(n). Every upper-bound route on record passes through one of the two lines. I found no third.

## 4. Filter table for the strongest candidate on each line

| Filter | L1-a (odd-shift correlation on the high branch) | L2-d (least-norm law, with Proposition P) |
|---|---|---|
| 1. One decidable sentence, original hypotheses | Yes | Yes |
| 2. Four controls and a named prime-specific step | Controls as required (fails on the reversed square). No tool named for the step where the warm price enters. | True on all four. No prime-specific step for the complement. **Fails.** |
| 3. No coset, subgroup or progression assumption | Yes | Yes (a norm restriction, not a shape restriction) |
| 4. Payment | Closes the R315 high branch if true | A corner of the diffuse half; no named step. **Fails.** |
| 5. Not a restatement or retired | Equivalent to small energy on the branch. **Fails.** | New |
| 6. Decidable in one round | No proof input and no reachable test case. **Fails.** | Plausibly yes |

## 5. Checker

[paley-328-route-select-check.py](paley-328-route-select-check.py), saved output [paley-328-route-select-check.jsonl](paley-328-route-select-check.jsonl). It builds its own prime and F_{r^2} tables and imports no repository module; it reads the saved R323 JSONL for the `r323_density` rows. The capped problem is a primal LP in folded variables solved with HiGHS, and V, B and N_eff are re-evaluated from the returned law on every point of D_-. Over the 117 capped rows the largest strip residual is 1.1e-7 and the largest gap between the re-evaluated V and the LP objective is 6.9e-7. These are binary64 primal values. There is no dual bound and no interval certificate, so each V_cap is an upper bound for the true capped minimum up to solver tolerance. Sizes are small (r <= 61 for the LP), and the readings are noisy at the factor seen between r = 59 and r = 61. No asymptotic statement follows.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-328-route-select-check.py \
  | cmp - research/paley-328-route-select-check.jsonl
~~~

About three minutes. A second run of the capped rows reproduced them exactly.

## 6. What would reopen each line

- **L1.** Unchanged from R320 and R321: a prime estimate, derived from the priced orbit, for the odd-displacement correlations of the fully credited receiver at critical energy.
- **L2, structured half.** Unchanged from R324 to R327, with one sharpening from section 3.2: a bound of the R20 (3) type at bounded multiplicity for the anchored translates of an unstructured near-clique would give RNC by the R20 cap argument, without any Stepanov scheme on the set itself. I know of no route to such a bound.
- **L2, diffuse half.** A statement for laws of bounded density that goes beyond the least-norm corner, that is, a way to handle probes that depend on the law. Section 3.3 suggests it may be sought over every field, which admits Katz-type tools, but I have no plan for it.

## 7. If a round is funded anyway

Not recommended, and not a ranking of passing candidates. In order of cost:

1. **An independent audit of R20 sections 1 to 3 together with (X1) and (X2).** It is decidable with a definite outcome. R322's proved exclusion rests on R20, R20 has no acceptance record of its own, and (X2) would correct the R309 and R326 record on the subgroup case of M1. It advances neither line.
2. **Candidate L2-d as a proof round.** It would give the first proved statement in the diffuse half, field-general and partial. Under the convergence rules it would be recorded as a diagnostic.

## Report in three lines

- **Proved or refuted:** none toward the target. Proved here (elementary, unaudited): Proposition P. Readings of R20: (X1), (X2). Finite: the capped dispersion minimum on ordinary squares approaches the prime values as r grows at fixed cap, and the R323 prime minimizers have bounded density at e = .05.
- **Retired or rejected:** L1-a (restatement, no input, no test case); UNV and Lemma W (as the audits found); the multiplicative ratio route to RNC as an assignment (as hard as RNC for unstructured sets); L2-d and L2-e as assignments (field-general corner, diagnostic); explicit trace-function probes (heuristic).
- **Next single question:** none. Keep the pause; rounds 329 to 335 stay unused unless the user decides otherwise.
