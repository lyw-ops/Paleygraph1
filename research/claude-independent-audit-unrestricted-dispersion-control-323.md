# R323 independent audit of the unrestricted dispersion control

**Verdict: confirmed, with two interpretive corrections.** The checker solves the LP the brief defines, the reported values are the raw statistic, and an independent unfolded primal LP reproduces every saved row I recomputed to within 3e-13. The positive label follows the recorded rule and is insensitive to where the extension stopped. Two corrections: the minimizer table supports a narrower inference than "packet inverse theorems are the wrong target", and the rule as written cannot tell a positive limit from a slow power decay with exponent below 0.12. Both are noted in sections 3 and 5. The unrestricted dispersion estimate remains unproved. Everything below about its truth at large primes is finite binary64 evidence or heuristic.

Role: I am a Claude (Opus 5.5) agent acting as the independent auditor for R323. The coordinator used a Claude auditor in place of the usual GPT auditor because the GPT quota is near its cap. I did not write the candidate. This is an agent audit. It is not human acceptance and not a mathematical certification.

Audited bytes (SHA-256):

- research/gpt-unrestricted-dispersion-control-323.md: 7e330aa45b11ddf409a537979ea3290a7ea542e8a9483cc25c0466e9e970d22a
- research/paley-323-unrestricted-dispersion-check.py: 6fd4a44be7796dec2df21e1937eb93f23bca3d898502fd8e5962b4ebf2858167
- research/paley-323-unrestricted-dispersion-check.jsonl: 8039ebf55731f6e4dd7a5ebc0ae15c810ce39caaa66c8272343f977cf1f4ca4b (matches the hash quoted in the candidate)
- Mission export: b421ea21faf73c576994f8328667af3f1e467ca987c80f1eff79b7bd1b14fd16. Worker brief: 1f603007fe7abdf3f5ccf2a6c3fbdd0b32537e273d7cb6ca3abf5ea5926ea47b

As instructed, I did not run the full checker. The coordinator is replaying it separately. My recomputations used my own scripts in the session scratchpad, which is not saved in the repository. They build their own field tables and import no repository module.

Notation follows the brief: Q the nonzero squares, n=(q-1)/2, r=sqrt(q), s(x)=chi(1-x), D_- and D_+, b_j = r^{-1} sum_{x in D} Re j(x), and k(j) = r^{-1} sum_Q s(x) j(x). On D_- these satisfy 2 r b_j = -1 - r k(j) for j nonzero.

## 1. LP formulation: confirmed

**Folding of conjugate pairs.** Q is cyclic of order n, and n is even because q = 1 mod 4. A conjugation-invariant law has mu_k = mu_{-k}, so g(a) = sum_k nu_k cos(2 pi k a/n) with nu_k = mu_k + mu_{-k} for 1 <= k < n/2 and nu_{n/2} = mu_{n/2}. The nu range over the full simplex, and each simplex point unfolds to exactly one invariant law. The checker unfolds with mu[k] = nu_k/2 except at k = n/2. Correct.

**Inverse-pair rows.** For x in Q, s(1/x) = chi(x-1)/chi(x) = chi(-1) s(x) = s(x), so D is inversion-invariant. g is even in the exponent, so g(x) = g(1/x). Rows are the exponents a in [1, n/2] with the required sign. The weight is 2/r, or 1/r at a = n/2 (x = -1). The point x = 1 has s = 0 and lies in neither set. The assertion `mult.sum() == domain.sum() == (n-1-side)//2` checks the counts |D_-| = n/2 and |D_+| = n/2 - 1. These follow from sum_{x in Q} s(x) = -1. Hence sum_i w_i |g(a_i) - m| = r^{-1} sum_{x in D} |g(x) - m|, which is the raw statistic of the brief.

**Dual LP and weighted-median duality.** For fixed values z_i, min_m sum w_i |z_i - m| = max { sum y_i z_i : |y_i| <= w_i, sum y_i = 0 }. The primal is a bilinear min-max over two compact polytopes, with the strip as a linear side constraint. The strip is strictly feasible, because the checker asserts min_k b_k < c. LP duality then gives V* = max over y, lambda >= 0 and t of (t - c lambda), subject to t <= lambda b_k - A_k^T y for every column. This is the checker's system after substituting y -> -y. The objective vector (0, c, -1), minimized, is the negated dual objective. Correct.

**Column generation.** The initial set is the columns with b_k <= c, with at least 20 columns. After each solve every column is priced, and columns violating by more than 1e-9 are added in batches. The loop ends only when no column violates. Even with that 1e-9 slack, the returned lower bound is valid. The probe is recentered so that sum y = 0, rescaled so that |y_i| <= w_i, and t is recomputed as the minimum over **all** columns. Weak duality then gives, for every feasible nu and every m, sum w_i |A_i nu - m| >= -y^T A nu >= t - lambda b.nu >= t - c lambda. So `dual_lower` is a lower bound on V* in exact arithmetic for the repriced probe.

**Primal recovery and re-evaluation.** The law is the negated marginals of the active constraints, with zero on inactive columns. That law is feasible for the full problem. It is unfolded, and g is recomputed on **every** element of D by FFT: fft(mu).real at exponent a equals sum_j mu_j cos(2 pi j a/n). The median there is the unweighted median over elements, which is correct for the raw statistic. B is recomputed in the same way. The checker asserts B <= c + 1e-8 and |V - dual_lower| < 1e-7. Thus each saved V is the raw dispersion of an explicit law in the strip, up to a strip residual of at most 4.1e-15, and it sits within at most 6.2e-12 of a valid dual bound. I checked the quoted maxima against the JSONL. The largest gap occurs at p = 16001, e = .01, and there are 46 solves in total. This is a primal-dual sandwich, but computed in binary64. It is not an interval certificate, and the candidate says so.

**Annihilator bookkeeping.** The spatial subgroup of order h is generated by exponent n/h. Character j is trivial on it iff h divides j. So the annihilator is the multiples of h, of size n/h, as the candidate states.

Minor points, none affecting the values: the candidate's description of the dual signs is correct but terse. The 1e-9 support threshold in the structure table is arbitrary, which the candidate acknowledges.

## 2. Independent recomputation: confirmed

I wrote a separate primal LP. It solves with HiGHS dual simplex rather than interior point and does no folding. Its variables are one weight per nonzero character (n-1 of them), with explicit equalities mu_j = mu_{n-j}, a free median m, and one absolute-deviation variable per **element** of D. The objective is r^{-1} sum_x u_x, subject to u_x >= |g(x) - m|, sum mu = 1 and r^{-1} sum_x g(x) <= c.

The field tables are my own. For primes I used my own primitive root and Euler's criterion. For q = r^2 I used F_r[t]/(t^2 - nu), with the quadratic character of F_{r^2} computed as the Legendre symbol of the norm, and my own generator of F_q^x. After solving, I recomputed g, B and the raw median dispersion directly on every x in D.

| q | side | e | Independent V | Saved V | Difference |
|---:|---:|---:|---:|---:|---:|
| 101 | D_- | .01 / .05 | 0.4995911478 / 0.1793497517 | same | -1.3e-14 / 2.5e-15 |
| 229 | D_- | .01 / .05 | 0.1891262908 / 0.0659868784 | same | -3.2e-15 / 2.1e-15 |
| 401 | D_- | .01 / .05 | 0.3251294138 / 0.1386811060 | same | -1.3e-14 / 5.5e-15 |
| 613 | D_- | .01 / .05 | 0.1882041821 / 0.0767120428 | same | 1.1e-14 / 1.3e-14 |
| 1009 | D_- | .01 / .05 | 0.3618762536 / 0.1546521934 | same | 4.4e-16 / 1.6e-14 |
| 2017 | D_- | .01 / .05 | 0.4293909755 / 0.1665790994 | same | -8.6e-14 / 1.8e-14 |
| 3037 | D_- | .01 / .05 | 0.4062687156 / 0.1489423311 | same | 1.0e-13 / 6.0e-14 |
| 4001 | D_- | .01 / .05 | 0.4048816021 / 0.1536627502 | same | 1.9e-13 / 8.9e-14 |
| 6029 | D_- | .01 / .05 | 0.4331457618 / 0.1468298943 | same | 2.5e-13 / 1.7e-13 |
| 8009 | D_- | .01 / .05 | 0.4536370403 / 0.1572713295 | same | 2.9e-13 / 3.4e-14 |
| 121 | D_- | .01 / .05 | LP value 0 (eval 7e-15) | ~1e-15 | below 1e-13 |
| 361 | D_- | .01 / .05 | LP value 0 (eval 6e-14) | ~1e-15 | below 1e-13 |
| 841 | D_- | .01 / .05 | LP value 0 (eval 9e-14) | ~4e-14 | below 1e-13 |
| 101 | D_+ | .01 / .05 | 0.0779334787 / LP value 0 | same | 2.9e-15 / 2.9e-15 |
| 401 | D_+ | .01 / .05 | 0.2086525220 / 0.0905292769 | same | 2.3e-15 / 9.0e-15 |
| 1009 | D_+ | .01 / .05 | 0.2922177532 / 0.1084443903 | same | 7.3e-14 / 3.0e-14 |
| 121 | D_+ | .01 / .05 | 0.2759156487 / 0.1497840535 | same | 3.7e-15 / 5.0e-15 |
| 361 | D_+ | .01 / .05 | 0.3463975477 / 0.1567294881 | same | 8.7e-15 / 1.0e-14 |
| 841 | D_+ | .01 / .05 | 0.2600340665 / 0.1140981721 | same | -9.6e-15 / 1.4e-14 |

Every recomputed saved LP row agrees to within 3e-13. That covers ten ordinary primes through 8009, all three ordinary squares and all six reversed controls. Agreement through an unfolded formulation with independent field tables rules out an error in the folding, the inverse-pair weights, the R194 field constructor or the column generation. I did not recompute the five rows above 8009. A run at 12037 was still in progress when this report was written, and the coordinator's replay covers those rows.

I also checked the selection of primes. Each prime beyond the R322 three is the first prime of its designated class mod 8 above a round threshold (200, 600, 2000, 3000, 4000, 6000, 8000, 12000, 16000, 24000, 32000). I found no sign of selection by outcome.

## 3. Pre-registered decision rule: confirmed as applied, with one limitation

**Timing.** I cannot verify when the rule was written. The checker hard-codes the same thresholds and computes the label mechanically, consistent with the report. The report openly records one change during the runs: an extension budget rule added with the 8009 rows available. That change governs only how far to extend, not the thresholds, but it does choose which four primes form the tail. I therefore recomputed the label for every stopping point from 3037 to 32009, with the reference fixed at the first three primes. Every window gives "supports a fixed positive lower limit" at both widths. The windowed tail slopes range from -0.10 to +0.45. The label does not depend on the extension decision.

**Correct application.** At e = .01 the tail is 0.4868, 0.4888, 0.4751, 0.4892, so R = 1.500 and b = -0.0061. At e = .05 the tail is 0.1643, 0.1710, 0.1595, 0.1680, so R = 1.198 and b = -0.0058. Every tail value exceeds e, R >= 0.75 and b >= -0.12. The label is correct. The full-range slopes are positive at both widths, as are least-squares slopes over p >= 1009 and over p >= 4001.

**Reasonableness.** The rule is reasonable as a screen. It has three weaknesses the coordinator should record.

- **It cannot detect slow decay.** The positive branch admits a tail slope as low as -0.12, and a law like p^{-0.1} tends to zero. No finite rule can separate a positive limit from, say, decay like 1/log log p. The label means "no visible decay over a factor of 317 in p". It does not estimate a limit.
- **The reference is weak.** It is the median of the first three primes, 101, 229 and 401, and the low reading at 229 depresses that median. The verdict survives if the reference is instead the largest early value, 0.4996 at e = .01, which gives R = 0.976.
- **The decay branch is strict.** It requires both R <= 0.60 and b <= -0.15, so a sizeable "neither" region separates the two labels. That design is conservative in the right direction for a go/stop decision.

**Low readings at 229 and 613.** Both primes are 5 mod 8, as are 101, 3037, 6029, 12037 and 24029, which read normally. So the dips are not a residue-class effect in this sample. I examined the structure of the returned minimizers at both primes (see section 5). Neither is concentrated on an annihilator. At 229 the minimizer puts 4.1 percent on the multiples of 19, against 5.3 percent for uniform. At 613 the most overweighted annihilator, multiples of 34, carries 6.8 percent against 2.6 percent for uniform. The near-aligned set {k(j) >= 0.99} is unusually large at 229, about 7.0 percent of the folded columns. The arcsine prediction is arccos(0.99)/pi, about 4.5 percent. That is one plausible small-field cause, not a demonstrated one. Readings this low at small primes, recovering by 1009, show that finite minima at moderate p are noisy at the factor-of-two level. That noise is a further reason not to read a limit value off the tail.

## 4. Square witness and reversed orientation: confirmed

**Ordinary squares.** For q = r^2 with r an odd prime, H = F_r^x lies in Q, since every element of F_r is a square in F_{r^2}. For x in H with x != 1, 1 - x is a nonzero element of F_r, so s(x) = +1. Hence D_- and H are disjoint. The deleted uniform law on the annihilator of H, which has (r+1)/2 elements, has transform (a 1_H - 1)/(a - 1) with a = (r+1)/2. That transform is identically -2/(r-1) on D_-. Thus V = 0 exactly, and B = -(n/2)(2/(r-1))/r = -(r+1)/(2r), which lies in both strips. This is an exact algebraic witness, independent of any optimizer. The checker evaluates it separately, and my LP returns objective exactly 0 at 121, 361 and 841.

**Reversed orientation.** The raw reversed values are at least the R322 cell-averaged values at every common size, as Jensen's inequality requires, and the checker asserts this. The candidate correctly labels every reading as raw or cell-averaged. At p = 101 with e = .05 the raw reversed minimum is zero: my primal objective is exactly 0 and the checker's dual is 0. The reversed prime readings at .05 are 0, 0.0905 and 0.1084 at 101, 401 and 1009. Three sizes support no trend claim, and the candidate makes none. The reversed squares are positive at both widths, consistent with the R322 audit's prediction that the reversed square passes. The reversed orientation concerns theta_-, not the theta_+ target, so it is a control only.

## 5. Minimizer structure and the inverse-theorem route: report confirmed, stronger inference partly justified

**What the candidate claims.** The candidate itself is careful. It reports one returned minimizer per LP and says the measurements "do not bound mass on shifted cosets, test the full packet-mixture model, or characterize all minimizers". It also notes that the window is empty at 24029 and 32009, so the zero union mass there is automatic. Those statements are confirmed.

**Additional checks.** I ran three checks that go beyond single returned minimizers. They cover p <= 2017 at both widths, except check (c), which reached 4001.

- (a) **Uniqueness signal.** My dual-simplex primal and the checker's interior point with crossover returned laws with identical effective support at every common size: 7.5, 21.3, 28.3, 42.1, 70.6, 108.8, 124.6 and 222.5. This is consistent with a unique minimizer, though it does not prove uniqueness.
- (b) **Near-optimal face.** I maximized two quantities subject to V <= 1.02 V* and the strip. The first was the mass on the union of annihilators of all subgroups with order h in [r/2, 2r]. Its maximum was 0.152 at p = 101 (uniform 0.08), 0.119 and 0.047 at 229 (uniform 0.053), 0.112 and 0.108 at 613 (uniform 0.111), 0.214 and 0.209 at 1009 (uniform 0.143), and 0.121 and 0.135 at 2017 (uniform 0.103). The second was the largest single folded mass among the five heaviest columns. It rises at most from 0.031 to 0.047 at 2017, e = .01. So no near-optimal law at these sizes is a packet mixture or concentrated, not merely the returned vertex.
- (c) **Where the mass sits.** At e = .01 the minimizer puts 90 percent of its mass at 2017 on columns with k(j) >= 0.9. Those columns are 13.3 percent of all columns, and the arcsine law predicts arccos(0.9)/pi = 14.4 percent. The effective support is about 0.11 n at e = .01 and about 0.20 n at e = .05 from 4001 to 32009 (checker rows). That is of order r^2/18 and r^2/10, not of order r.

**What follows, and what does not.**

- *Justified.* At the tested sizes, the laws that come closest to small dispersion are diffuse laws on the near-aligned set {k(j) close to 1}. That set has positive density, by Katz equidistribution of the Gauss-sum angles in [fourier.md](fourier.md), and no subgroup structure. Any proof of the unrestricted estimate must therefore control diffuse laws by an analytic estimate. A packet-only inverse theorem plus the R322 exclusion cannot be the whole argument, because the diffuse regime is not a residual to be reduced. It is where the near-extremal laws are.
- *Not justified as stated.* The inverse theorem the route needs concerns laws with V < e. At every tested prime V* exceeds e: at e = .01 by a factor of at least 18, and at e = .05 by at least 1.3 (at 229), and about 3 from 1009 on. So the data contain no such laws at all. The shape of a minimizer at V around 0.16 to 0.49 does not determine what a hypothetical small-V law at a much larger prime would look like. The only known small-V laws, the square subfield packets, are exactly coset packets. "Minimizers are diffuse, so a packet inverse theorem is the wrong target" overstates the evidence. The accurate statement: an inverse theorem can serve only as the structured half of a dichotomy. Its target class should probably be wider than exact subgroup-coset packets, see section 6. The diffuse half needs its own estimate.

## 6. Route judgment and the shape of an argument

**Keep the unrestricted dispersion estimate as the active target.** The finite evidence is consistent with it and gives no sign of decay. The estimate reads: for some fixed e > 0 and all large primes p = 1 mod 4, every conjugation-invariant probability on nonzero characters of Q with B <= -1/2+e has V >= e. The readings at e = .05 exceed e by a factor of about 3 at every prime from 1009 to 32009. The estimate is a **sufficient** condition for a fixed gain, via the bounded-coefficient row of R322. It is open, and R323 is finite binary64 evidence only. Under the R296 convergence rules the next step should be a GPT route review of how to prove it, not a proof draft. The review should take the following structural facts as its starting data. They are heuristics and finite observations, not proof steps.

1. **Exact dual reformulation, valid at each p by LP duality.** V*(p,e) >= e holds iff there exist z on D_- with |z| <= 1 and sum z = 0, and lambda >= 0, such that every nonzero character j satisfies r^{-1} sum_{D_-} z(x) Re j(x) >= e + lambda (e + 1/(2r) - (1 - k(j))/2). So the target is equivalent to a uniform family of bounded "dual probes". Their transforms must be at least about e(1+lambda) on the near-aligned characters, and they may be negative where k(j) is small. Data at 1009 to 4001: the optimal lambda is 8.9, 13.2 and 13.1 at e = .01 and 3.1, 3.6 and 3.3 at e = .05, with no sign of growth in p. Between 63 and 67 percent of the optimal z values are exactly +1 or -1 at e = .01, which looks like a sign function of g - m. The optimal probes showed no notable correlation with chi(1+x), the quartic character on Q, chi(2-x), chi(1-4x) or chi(4-x): every absolute correlation was below 0.09 at 2017 and 4001. So no simple explicit probe suggests itself from these candidates.
2. **Regime split by effective support.** The R322 audit's second-moment step gives V >= (d/(2r)) ||mu||_2^2 - 1/4 - O(1/r). So V < e forces N_eff = 1/||mu||_2^2 to be at least about r/(2(1+4e)). This is an elementary, proof-grade bound, but it is vacuous for the observed optimizers: I computed it negative at every size. A single centered packet with h near r has N_eff near n/h, about r/2, right at this threshold, which is why the squares saturate it. The open range is r/2 << N_eff <= n.
3. **Diffuse half: an L2 statement on D_- plus an L1-from-L2 step.** Expanding sum_{D_-} |g - mean|^2 gives the diagonal (n/2)||mu||^2 minus (r/2) sum_{j != j'} mu_j mu_j' k(j - j'), up to O(1). An L2 lower bound of order n||mu||^2 is equivalent to |g|^2 not putting most of its mass on D_+ and {1}. For mu spread over the near-aligned set, this is a bilinear, large-sieve-type statement about the Jacobi kernel k(j - j') on that set. The trivial Weil bound on each off-diagonal term loses a factor of about r, so cancellation across pairs is required. Converting L2 to L1 then needs either a fourth-moment bound, where the trivial bound again fails and cancellation in the quadrilinear sums is needed, or a clipped-sign dual probe as in item 1. A Gaussian heuristic for the sign of a random character polynomial on the near-aligned set gives V of order 0.2/sqrt(alpha), where alpha is that set's density. With alpha around 0.1 to 0.15, this matches the observed size at e = .01 in order of magnitude. At e = .05 the same heuristic overestimates the observed value by about a factor of three, so the optimizer finds cancellation beyond the random model. That supports the sign-probe route as the natural one for diffuse laws, but only as a heuristic, not an estimate.
4. **Structured half: a physical-space inverse step feeding an R20-type gap.** In the square witness, |g|^2 lives on a multiplicative subgroup H of size about r inside D_+ and {1}. The natural generalization of R322's exclusion is therefore in physical space. If |g|^2 concentrates on D_+, the large-value set of the positive-definite g should be approximately closed under multiplication, an approximate subgroup of Q of size about r. The condition that 1 - E lies mostly in the squares is then what R20's rich-intersection bound, or a Hanson-Petridis-type bound, controls for exact subgroups over prime fields. Two inputs are missing. The first is an inverse step at intermediate value levels: closure for positive-definite functions is standard only near level 1. The second is an R20-type gap for approximate rather than exact subgroups. R322's exact-subgroup packet class is the special case where both are trivial.

**What would change the plan.** Suppose a GPT review finds that item 3 already fails for some explicit diffuse family at large p. Examples would be a law built from the near-aligned set whose V tends to zero analytically, or a proof that every probe in item 1 must have lambda growing with p. Then the route should be retired despite the finite data. Conversely, an explicit probe family with bounded lambda, verified by Weil and Katz bounds alone, would settle the diffuse half outright. The data do not yet suggest its form.

## Summary of verdicts

| Item | Verdict |
|---|---|
| 1. LP formulation, folding, weights, dual, column generation, primal recovery | Confirmed. The reported V is the raw statistic of the brief, sandwiched between a feasible primal law and a repriced dual bound (binary64). |
| 2. Independent recomputation | Confirmed. 38 saved rows recomputed by an unfolded primal with independent field tables, all differences at most 3e-13. Rows above 8009 not recomputed. |
| 3. Decision rule | Confirmed as applied, and robust to the stopping point. Corrected in interpretation: the rule cannot exclude slow decay (exponent below 0.12), and the 229 and 613 dips show factor-two noise at moderate p. |
| 4. Square witness and reversal | Confirmed. The witness is exact and algebraic. Raw and cell-averaged labels are correct. Reversed rows are controls only. |
| 5. Minimizer structure | Candidate's caveated statements confirmed, and near-optimal faces at p <= 2017 are also not packet-concentrated. The inference "packet inverse theorem is the wrong target" is corrected to: an inverse theorem can only be the structured half of a dichotomy, and the diffuse half needs its own estimate. |
| 6. Route | Keep the unrestricted estimate as the active target for a GPT route review, not a proof draft. Its truth at large p remains open. |
