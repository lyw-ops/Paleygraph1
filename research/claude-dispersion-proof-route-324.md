# R324 route review: an L2 form of the structured half, its spectral strengthening, and the missing diffuse input

**Verdict: partial ranking.** One statement is ranked, for the structured half. No diffuse-half statement meets the brief's control requirement, and I name the missing input instead. In the mission's terms this is the **inconclusive** outcome: record the partial ranking for the user's decision, not a proof assignment.

- **Rank 1 (structured half): the L2 transfer statement S1(K)**, with a stronger form U that depends on no law. U says the Paley matrix restricted to the common neighbourhood D_+ of 0 and 1 has top eigenvalue at most (1-c)sqrt(p). I prove below that U implies S1(K) for every fixed K, and that S1(K) implies the target for every law with effective support at most K sqrt(p). At the core size, S1 is itself implied by the target. All three readings come out as required. In binary64, the ordinary prime edge sits at 0.863 to 0.875 for eight primes from 4001 to 512009 (the free-probability prediction is sqrt(3)/2 = 0.8660). The ordinary square has an isolated outlier at 1 - 0.54/r. The reversed orientation passes on primes and squares. **It is not ready for a proof round.** U is, up to normalization, an instance of an open conjecture of Kunisky on the edges of localized Paley spectra. U also implies a robust clique bound below sqrt(p), which I believe is open. The route through positivity needs an inverse step that nobody has supplied.
- **Rank 2: none ready (diffuse half).** Given the L2 input, the remaining step is flatness of g on D_- (an L1 bound in terms of L2). That statement holds trivially on the ordinary square, so it is field-general and cannot pass the four-control rule by itself. There is also no proof plan for it.

Role: I am a Claude (Opus 5.5) subagent acting as the R324 route reviewer. The coordinator used me in place of the usual GPT reviewer because the Codex weekly quota reached its 90 percent gate. This is an agent review. It is not an audit, a human acceptance or a mathematical certification. Sections 1 and 2.2 contain short proofs written here. They are **unaudited conditional results**. The tables are binary64 diagnostics, not interval certificates. Nothing here proves the dispersion target or limsup theta_+/sqrt(p) < 1.

Sources read: the exported mission, R322 review and audit, R322 and R323 acceptances, the R323 worker report and its Claude audit (section 6 in particular), R20, fourier.md, the R296 convergence rules and the R320 literature scan. Abstract-level check of one outside source: Kunisky, arXiv 2303.16475 (abstract only, read 2026-12-08).

## 0. Notation

p = 1 mod 4 is prime, r = sqrt(p), Q is the group of nonzero squares, n = (p-1)/2, s(x) = chi(1-x), D_pm = {x in Q : s(x) = pm 1}, d = |D_-| = n/2, and G is the character group of Q. For a conjugation-invariant probability mu on G\{0}, put g = sum_j mu_j j (real, |g| <= 1, g(1) = 1, sum_Q g = 0). Write B, V as in the brief, and k(j) = r^{-1} sum_Q s(x) j(x), which lies in [-1,1] with k(0) = -1/r. Write kappa(mu) = sum_j mu_j k(j). Since 1_{D_-} = (1 - s - delta_1)/2 on Q, every j != 0 satisfies sum_{D_-} j = -(1 + r k(j))/2. Hence rB = -(1 + r kappa)/2, so the strip B <= -1/2 + e is kappa >= 1 - 2e - 1/r. The effective support is N_eff = 1/||mu||_2^2, and sum_Q g^2 = n ||mu||_2^2. T is additive convolution by chi/r on F_p. It is symmetric, has norm 1, and T_S denotes its compression to a set S. For g supported on Q, <g, T g> = n sum_j mu_j^2 k(j).

## 1. Four elementary facts (proved here, unaudited)

**(F1) Second moment.** 2rV >= sum_{D_-} (g - gbar)^2 = sum_{D_-} g^2 - (rB)^2/d >= sum_{D_-} g^2 - 2, where gbar = rB/d. *Proof.* The median m lies in [-1,1], so |g - m| <= 2 and (g-m)^2 <= 2|g-m|. The least-squares centre is gbar. Finally |rB| <= (1+r)/2, so (rB)^2/d <= (r+1)/(r-1) <= 2.

**(F2) Atom bound.** For every j0 != 0, mu_{j0} <= 2(rV + r + 1)/n. In particular V <= 1 forces max mu <= C_0/r with C_0 about 8. *Proof.* rV >= |sum_{D_-} (g-m) conj(j0)|. The j0 term contributes mu_{j0} d. Every other character contributes at most (1+r)/2 in absolute value, by the mask identity. The m term contributes at most (1+r)/2. The checker's `atom_ok` column confirms this inequality on the LP minimizers.

**(F3) The L2 identity.** sum_{D_-} g^2 = (n/2)||mu||^2 - (r/2) sum_{j,j'} mu_j mu_{j'} k(j-j') - 1/2. Equivalently, sum_{D_-} g^2 = (1/2) sum_Q (1-s)|g|^2 - 1/2. Hence the structured half is a statement about whether |g|^2 can concentrate on D_+.

**(F4) Squaring trick: the target implies an L2 statement at the core size.** Suppose the target holds with constant e. Then every conjugation-invariant mu on G\{0} with ||mu||^2 >= (1 - e/3) r/n satisfies sum_{D_-} g^2 > e r/3. No alignment hypothesis is needed. *Proof.* F = g^2 is positive definite with Fourier law nu = mu*mu >= 0 and nu_0 = ||mu||^2 <= 1/2. (The single self-conjugate atom is excluded because it gives sum_{D_-} g^2 = d.) Put g' = (F - nu_0)/(1 - nu_0), the off-root law of F. On D_-, g' - m' = F/(1-nu_0) with m' = -nu_0/(1-nu_0), and F >= 0 there. Hence V' <= 2 sum_{D_-} F / r. Also B' <= sum_{D_-}F/r - nu_0 d/r <= sum_{D_-}F/r - (1 - e/3)/2. If sum_{D_-} F <= er/3, then B' <= -1/2 + e/2 and V' <= 2e/3 < e. That contradicts the target. On the ordinary square the subfield packet gives ||mu||^2 = 2/(r-1) and sum_{D_-} g^2 = (r+1)/(r-1). This is the exact failure, and the checker's `subfield` rows record it.

## 2. Rank 1: the L2 transfer statement for the structured half

### 2.1 Statements

**S1(K).** Fix K >= 1. There are c_K > 0 and p_K such that for every prime p = 1 mod 4 with p >= p_K, every conjugation-invariant probability mu on G\{0} satisfies the following. If kappa(mu) >= 1 - c_K and ||mu||_2^2 >= 1/(K r), then sum_{x in D_-} g(x)^2 >= c_K r.

**U (spectral form, no law).** There are c > 0 and p_0 such that for every prime p = 1 mod 4 with p >= p_0, lambda_max(T_{D_+}) <= 1 - c. Here T_{D_+} = [chi(x-y)/sqrt(p)] for x, y in D_+. Equivalently, every f : D_+ -> C has <f, T f> <= (1-c)||f||^2.

D_+ is the common neighbourhood of the edge {0,1} of the Paley graph, so T_{D_+} is the normalized Seidel matrix of that induced subgraph. The reversed analogues are S1^- (the forbidden set is D_+, laws aligned at k = -1, conclusion sum_{D_+} g^2 >= c r) and U^- : lambda_min(T_{D_-}) >= -(1-c).

### 2.2 What is proved about them (unaudited)

**Proposition A.** S1(K) implies the target for laws with N_eff <= K r. If B <= -1/2 + e with e <= c_K/2 - 1/(2r) and ||mu||^2 >= 1/(Kr), then (F1) gives V >= (c_K r - 2)/(2r) = c_K/2 - 1/r.

**Proposition B.** U(c) implies S1(K) for every fixed K, with c_K of order c^2/K. *Proof sketch.* Argue by contradiction with V < e <= 1, so (F2) gives max mu <= C_0/r. Put delta = c/2 and A = {j : k(j) >= 1 - delta}. Split mu = mu_A + mu_R. The mass eta of mu_R is at most (2e + 1/r)/delta, since sum mu (1-k) = 1 - kappa.

- *The aligned part.* g_A = sum_A mu_j j has <g_A, T g_A> >= (1-delta)||g_A||^2. Write g_A = phi + beta delta_1 + psi with phi on D_+, psi on D_- and |beta| <= 1. Then (T delta_1)(1) = 0, and |(T(phi+psi))(1)| <= r^{-1} sqrt(n) ||g_A||. Apply U to phi and use ||T|| <= 1 on the cross terms. This gives (c - delta)||phi||^2 <= 2||phi|| ||psi|| + delta ||psi||^2 + sqrt(2)||g_A||. Hence ||psi|| > (c/8)||g_A|| once ||g_A||^2 >= X_0(c).
- *The remainder.* ||g_R||^2 = n sum_R mu_j^2 <= n eta C_0/r. In the regime ||mu||^2 >= 1/(Kr), we have ||g||^2 >= n/(Kr), about r/(2K). Taking e of order c^3/(K C_0) makes ||g_R|| <= (c/32)||g||.
- *Conclusion.* Then sum_{D_-} g^2 >= (||psi|| - ||g_R||)^2 >= (c^2/124)||g||^2. This is at least c^2 r/(250K) for large p, and (F1) gives V >= c^2/(500K) - 1/r > e. That is a contradiction.

The point x = 1 is handled by the bounded cross term. This is why U is stated on D_+ rather than on D_+ together with {1}.

**Proposition C (consistency).** By (F4), S1 near the core size (||mu||^2 near r/n, N_eff near r/2, the size of the square packet) is a necessary condition for the target. Larger K is not covered by (F4).

**Proposition D (U is at least as strong as a robust clique bound).** Suppose U(c) holds and A is a subset of F_p with at most eps|A|^2 ordered pairs having a nonsquare difference. Then |A| <= (1 - c + O(eps)) sqrt(p) + O(1). *Proof.* Pick an adjacent pair u, v in A, each with at most 2 eps |A| non-neighbours in A. Apply the graph automorphism x -> (x-u)/(v-u). Then 0 and 1 lie in the image, and all but 4 eps |A| + 2 points of the image lie in D_+. The Rayleigh quotient of the indicator of these points is at least (|A'| - 1 - 2 eps|A|^2/|A'|)/sqrt(p). The Delsarte eigenvalue bound gives only (1 + O(eps)) sqrt(p). Hanson-Petridis gives about sqrt(p/2) for exact cliques only. I know of no robust bound below sqrt(p), and the R320 scan found none. U would therefore break what looks like the square-root barrier for near-cliques. S1 does not obviously imply Proposition D, because it applies only to positive-definite g with nonnegative spectra.

### 2.3 Proof plan, tools and the step most likely to fail

**Route (a), spectral (prove U).**

1. *Bulk law.* Show that the empirical spectral distribution of T_{D_+} converges to the free compression of a symmetric plus-or-minus-one operator by a projection of trace 1/4. Its support is [-sqrt(3)/2, sqrt(3)/2]. The tool is the moment method: Tr T_{D_+}^m expands into mixed multiplicative character sums in m variables, and Weil and Deligne bounds remove the non-main terms. Kunisky's abstract says he proved the analogous bulk law in the a = 1 case (the vertex neighbourhood Q, where Katz's arcsine law applies) and gives only numerical evidence for a >= 2. The edge sqrt(3)/2 agrees with the Kesten-McKay edge 2sqrt(d-1)/d at d = 2^a = 4, as his parameter suggests. I have not checked his normalization (adjacency matrices of independent-set extensions versus our Seidel matrix of a clique extension). Treat the identification as a pointer.
2. *Edge.* Exclude outlier eigenvalues above 1 - c. **This step is most likely to fail.** Fixed moments cannot see one eigenvalue, and on squares the obstruction is exactly a single outlier (table below). The prime input therefore has to exclude a structured eigenvector. Proposition D shows that this step is at least as hard as a robust clique bound at the scale sqrt(p). Kunisky states edge convergence as a conjecture.

**Route (b), through positivity (prove S1 directly).**

1. Use (F3): failure of S1(K) means |g|^2 sits on D_+ while sum_Q |g|^2 >= r/(2K).
2. *Inverse step* (missing). Extract a set E in Q of size comparable to r with multiplicative structure (a Bohr set or coset progression of the cyclic group Q) on which g is large, mostly inside D_+, and nearly a Paley clique. At the core size, (F4) turns such a law into a nonnegative positive-definite row F = g^2 that nearly vanishes on D_-. That is a Schrijver-type robust row near the Hoffman value.
3. *Prime-specific step.* Extend R20 section 3 from coset unions to these sets. R20 section 4 states the needed form: a rich-ratio bound |{u != 1 : |X cap uX| >= t}| << p/t^{1+delta} with delta > 1/2 for the reflected set X. Mit'kin's bound supplies this for shifted subgroups. Prime-field incidence theorems (Rudnev's point-plane bound, Stevens and de Zeeuw for point-line incidences) fail on F_{r^2} exactly through subfields, so they are the natural candidates. I have not checked that their exponents reach delta > 1/2 at the scale sqrt(p).
4. **Most likely failure:** the inverse step at intermediate value levels. Closure for positive-definite functions is standard only near level 1, as the R323 audit already noted, and a large L2 norm does not force large values.

Tools common to both routes: Weil and Katz bounds (R20 (1), Xi's arcsine law and twisted moments), Cauchy-Schwarz, and the second-moment identity (F3). LP duality is not needed: S1 is quadratic in mu and needs no median.

### 2.4 Predicted and measured readings

The edge statistic is lambda_max(T_{D_+}) in the ordinary orientation and -lambda_min(T_{D_-}) in the reversed orientation. U holds for a sequence of fields if this stays below 1 - c.

| Control | Prediction for S1 and U | Binary64 reading |
|---|---|---|
| Ordinary prime | Pass. The edge tends to sqrt(3)/2. | 0.8195 (1009), 0.8753 (4001), 0.8732 (9001), 0.8635 (16001), 0.8702 (32009), 0.8728 (64013), 0.8681 (128021), 0.8673 (256021), 0.8690 (512009). No outlier: the top three eigenvalues agree to within 0.017 from 4001 on. |
| Reversed prime | Pass. The edge tends to sqrt(3)/2. | 0.8574 (1009), 0.8604 (4001), 0.8671 (9001), 0.8651 (16001), 0.8656 (32009), 0.8688 (64013), 0.8671 (128021), 0.8660 (256021), 0.8669 (512009). |
| Ordinary square q = r^2 | **Fail, exactly.** The subfield F_r minus {0,1} lies in D_+ and has Rayleigh quotient (r-3)/r. The S1 packet has sum_{D_-} g^2 = (r+1)/(r-1) = o(r). | Top eigenvalue 0.9514, 0.9760, 0.9793, 0.9819, 0.9909, 0.9900, 0.9946, 0.9948, 0.9973, 0.9974, 0.9983, 0.9982 for r = 11, 19, 29, 31, 59, 61, 101, 103, 199, 211, 307, 313. The quantity r(1 - lambda) lies between 0.46 and 0.61 throughout. The second eigenvalue lies between 0.82 and 0.89 for r >= 19 (0.71 at r = 11), so the top one is a single isolated outlier. The subfield Rayleigh quotient matches (r-3)/r exactly. |
| Reversed square | Pass. The affine line 1 + nu F_r is an independent set, but only about half of it lies in Q, which gives a quotient of about -1/2, inside the bulk. | 0.8582, 0.8543, 0.8558, 0.8887, 0.8646, 0.8702, 0.8712, 0.8771, 0.8778, 0.8713, 0.8711, 0.8680 for the same r. No outlier. Both residue classes of r mod 4 are sampled. |

In every passing orientation the readings at small sizes lie below the limit. From 4001 on the prime readings fluctuate within 0.01 above it, while the reversed squares reach 0.889 at r = 31 and 0.878 at r = 199. This is consistent with edge fluctuations of finite size. These are finite readings. They do not show that the limit is sqrt(3)/2, or that U holds for all large p.

### 2.5 What it pays, and what a negative answer decides

- **Positive (S1(K) for every fixed K, for example via U).** This proves the dispersion target on every law with N_eff <= K sqrt(p), with e(K) of order c^3/K, under no structural hypothesis on mu. It also gives the L2 lower bound sum_{D_-} |g_A|^2 >= (c/8)^2 sum_Q |g_A|^2 for the aligned part of every strip law, which is the L2 input of the diffuse half (section 3). It does not pay the range N_eff >> sqrt(p). The R323 minimizers move into that range as p grows: N_eff/r is 2.2 to 6.4 at p <= 4001 (checker rows) and about 9.5 to 18 at p = 32009 (R323 rows).
- **Negative for U** (an outlier near 1 at cofinally many primes). Route (a) is dead, and the eigenvector would be a concrete candidate obstruction to inspect. S1 could survive, because U ignores positivity.
- **Negative for S1 near the core size** (cofinal laws with ||mu||^2 >= (1-eta) r/n and sum_{D_-} g^2 <= eta r, with eta -> 0). By (F4), the target fails. The whole dispersion route would then be refuted, not just this half.
- **Negative for S1(K) with K > 1/2 only.** The proof route fails in that range, but the target is not refuted.

### 2.6 Why this is not a restatement of the target or of a retired route

- **The target.** The target is an L1 statement with a median over all laws. S1 is quadratic, restricted to N_eff <= K sqrt(p), and has a sufficient form U that involves no law. Honestly, though, in the structured range S1 is close in strength to the target. (F1) gives S1 => target there, and (F4) gives target => S1 at the core size. The gain is the form: a spectral question about one explicit matrix, testable to p = 5 x 10^5 in three minutes, which ties the structured half to a published open conjecture and to a specific barrier (Proposition D). The difficulty is not reduced.
- **R322's (Q).** (Q) assumed coset packets and an exceptional set, and the audit rejected it because the class restriction was structural. S1 assumes no structure. The only restriction is on N_eff, and the diffuse complement is named explicitly as the other half.
- **R20.** R20 section 3 is the special case of flat laws on coset unions near size m_0 = n/r. Its quantity (9) is exactly 1 - rho for rho = sum_Q s|g|^2 / sum_Q |g|^2.
- **R199, R217 and the opposite-point families.** These are explicit dual or primal families, and S1 makes no claim about them.

## 3. Diffuse half: no statement is ready

With (F1) and the L2 input, the diffuse range needs the L1 norm of h = g - m on D_- to be comparable to sqrt(d) times its L2 norm. Since sqrt(d)/r is about 1/2, V is about (kappa_flat/2) sqrt(sum_{D_-} h^2).

**F (flatness, not ranked).** There are kappa_0 > 0 and e_0 > 0 such that for all large p, every strip law with max mu <= C_0/r satisfies sum_{D_-} |g - m| >= kappa_0 (d sum_{D_-} (g - m)^2)^{1/2}.

Readings on the returned R323-type minimizers (checker rows, primal LP, values agree with R323 to the printed digits):

| p | e | V | N_eff/n | N_eff/r | Fraction of sum_Q g^2 on D_- | sum_{D_-} g^2 | Mean part (rB)^2/d | Centered L2 | Flatness kappa |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | .01 | 0.3619 | 0.140 | 2.22 | 0.326 | 2.329 | 0.961 | 1.368 | 0.618 |
| 2017 | .01 | 0.4294 | 0.124 | 2.78 | 0.338 | 2.735 | 0.961 | 1.774 | 0.644 |
| 4001 | .01 | 0.4049 | 0.121 | 3.83 | 0.307 | 2.528 | 0.961 | 1.567 | 0.645 |
| 1009 | .05 | 0.1547 | 0.216 | 3.42 | 0.266 | 1.230 | 0.811 | 0.420 | 0.476 |
| 2017 | .05 | 0.1666 | 0.221 | 4.95 | 0.271 | 1.229 | 0.810 | 0.418 | 0.514 |
| 4001 | .05 | 0.1537 | 0.202 | 6.39 | 0.235 | 1.162 | 0.810 | 0.352 | 0.518 |

What the readings say, as finite evidence only:

- |g|^2 is biased toward D_+ but far from concentrated there. The D_- fraction is 0.23 to 0.34, against 1/2 for no bias.
- The mean part, about 2(1/2 - e)^2 r^2/n, consumes most of sum_{D_-} g^2 at e = .05. This is why the L2 margin there is thin.
- The flatness kappa is 0.48 to 0.65, below the Gaussian value sqrt(2/pi) = 0.80 but stable.

**Why F is not ranked.**

1. *It passes the ordinary square.* On the subfield packet h = 0 on D_-, so F reads 0 >= 0. For the diffuse laws of squares I see no reason for F to fail. F is field-general by design: the square obstruction is structured. The brief requires the ordinary square to fail, and rule 2 of the convergence rules forbids a proof draft on an estimate that passes the bad control. As one half of a dichotomy whose other half carries the prime input, F would be legitimate. It still cannot be ranked under the stated requirement.
2. *There is no proof plan.* F fails exactly when g - m has L2 mass on D_- at heights much larger than 1/r, that is, when g has spikes on D_-. Hoelder's inequality with the fourth moment controls this through the additive energy of mu, E(mu) - 1/n = n^{-1} sum_{x != 1} |g(x)|^4. That bound is false for laws on long progressions inside the aligned set, which have spikes on small multiplicative Bohr sets. A truncated version, sum over x in D_- with |h(x)| <= T/r of h(x)^2 >= eT, avoids small spike sets. It is equivalent to the target up to constants, so it is a restatement.
3. *A gap in the L2 input as well.* In the diffuse range the off-aligned remainder g_R can have L2 norm up to n eta C_0 / r, much larger than sum_Q |g_A|^2. Proposition B handles this only when ||g|| is large. Excluding cancellation of g_R against g_A on D_- needs a separate argument.

**Missing input (named).** An anti-concentration estimate for positive-definite combinations of near-aligned characters on D_-: g - m has no substantial L2 mass at heights above C/r except on a set of size o(r). This should be paired with control of the off-aligned remainder. The sign-probe reformulation (R323 audit, section 6, item 1) is the dual of this statement. The R323 audit found no explicit probe among the simple algebraic candidates. Katz independence suggests why: for any probe built from fixed algebraic characters other than s, the joint law of (k(j), the probe transform at j) tends to a product. Such a probe cannot then be uniformly positive on {k near 1}. I state this as a heuristic, not a proof.

## 4. Finite checks

The checker is [paley-324-dispersion-proof-route-check.py](paley-324-dispersion-proof-route-check.py), with saved output [paley-324-dispersion-proof-route-check.jsonl](paley-324-dispersion-proof-route-check.jsonl) (67 lines). It is self-contained: it builds its own prime and F_{r^2} tables and imports no repository module.

- **Edge rows.** For |S| <= 2500 the checker uses dense symmetric eigenvalues. Above that it runs Lanczos (scipy `eigsh`, deterministic start vector, tolerance 1e-8) on an FFT matrix-vector product. A method-check row repeats p = 1009 by Lanczos and matches the dense values to all six printed digits. Repeated eigenvalues in the prime rows (for example 0.819481 twice) reflect the symmetries x -> 1/x and x -> 1-x of D_+.
- **Subfield rows.** These verify that F_r minus {0,1} lies in D_+ on every square tested, with Rayleigh quotient (r-3)/r.
- **Minimizer rows.** These re-solve the raw strip LP by a primal HiGHS dual simplex and check (F1) and (F2) on the returned law. LP minimizers may not be unique, so the rows describe the returned vertex.

All values are rounded to six decimals.

Replay from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-324-dispersion-proof-route-check.py
```

The saved run took 179 s of CPU time (2 min 59 s wall). A second run was compared byte for byte (see the end of this section). The prime p = 1000033 was dropped from the plan after a timing test, to keep the replay well under ten minutes.

A second full run, piped through `cmp` against the saved file, reproduced all 67 lines byte for byte on the same machine. SHA-256: checker 8297db51b6c234b50daf157e57478cb629fdc3d67a0a412522a293a539bec646, saved output b205cb2724c8b9d6611b527c4f4287d4eeb022c92b52a295342c61e0c4d8898a.

## 5. Recommendation

1. **Record the partial ranking.** The structured half has a proved L2 reduction (Propositions A to C) and a law-free sufficient form U. U is numerically clean and separates all four controls as required. It is an instance of an open published conjecture and lies at least at the level of a robust clique bound below sqrt(p). The diffuse half lacks a named input (section 3), and its natural statement is field-general.
2. **Do not assign a proof draft in R325.** Neither half has a step that known tools close. Under rule 4, the next call should be an **independent audit** of this review: Propositions A, B and D, fact (F4), and the four-control table. It should also check, at the source rather than the abstract, whether Kunisky's a = 2 case matches U, and whether any robust clique bound below sqrt(p) is known. If one is known, Proposition D is no barrier and route (a) becomes a realistic proof target.
3. **What would change the plan.**
   - An outlier near 1 in T_{D_+} at a prime would kill U, and its eigenvector would be the first concrete prime candidate obstruction.
   - A proof of the inverse step in route (b) at the core size would make S1-core, a necessary condition for the target by (F4), the natural proof assignment.
   - An explicit diffuse law with V -> 0 analytically would retire the route, as the R323 audit already said.
