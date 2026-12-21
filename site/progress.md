---
title: Progress and evidence
short_title: Progress and evidence
description: A dated snapshot of the reviewed reductions, obstructions, and reproducible finite evidence.
---

{span .paley-status}`Selected results · 20 December 2026` The [first gate](./first-gate.md#what-the-first-gate-asks), the [fixed gain (G)](./campaign.md#why-this-target) over the Hoffman coefficient and [Conjecture 26](./problem-26.md#the-conjecture) remain open.

(recent-results)=
## Most recent work

Through R419, the main new upper bound applies to [rows with one separated positive level](./separated.md). The [polynomial degree experiment](./degree.md) measures a different restriction on the opposite side of the theta problem. These are selected working results with scoped AI reviews. Human review is pending.

(r419-cutoff)=
### R419 {span .paley-status}`Conditional obstruction`

**A large objective can hide a negative coefficient.** At $p=53$, one candidate for the [minus program](./problem-26.md#two-complementary-linear-programs) has value about $4.34752$. Yet the Fourier coefficients at indices $11$ and $12$ are about $-0.42070$ and $-0.15809$, using generator $4$ of the squares. This is a floating-point illustration.

For the general test put $t=\sqrt p$, $n=(p-1)/2$, $B=D_-$ and $b=|B|=n/2$. Restrict $(\chi(x-y)/t)$ to $B$ and take its spectral projector $P$ on $[-1,-2/3]$. Start with
$$
K=\frac{I}{8b}+\frac{7P}{8\operatorname{tr}P}.
$$
Add a constant to every entry so that the sum over pairs with $y/x\in D_+$ vanishes. Sum by ratio $y/x$, set each forbidden ratio sum to zero, and normalize the identity entry to one.

Under the fixed-length character sum estimate of [Hexagon 2612.03978v1](https://hexagonmath.org/pdf/2612.03978v1), Theorem 3.1, the resulting objective divided by $t$ tends to about $0.663065$. With the additional commuting Mellin marginal of Theorem 23.1, more than $n/5000$ Fourier coefficients are below $-1/200$ for every sufficiently large eligible prime. Thus this particular choice fails positivity even after averaging. Both external results are hypotheses here. Other projectors, weights and unrestricted minus rows remain open.

(r418-torus)=
### R418 {span .paley-status}`Finite separation`

At $p=53$ the ordinary minus optimum is at least $1111431/200000=5.557155$. Restricting to feasible probability mixtures of characters on the norm-one torus, pushed forward by the squared half trace and averaged under inversion, gives a value strictly below $111/20=5.55$. Rational bounds separate the two optima at this prime. They leave the asymptotic question open.

(r416-averaging)=
### R416–417 {span .paley-status}`Two limits of averaging and interpolation`

Averaging a plus row on $D_+$ under inversion and $x\mapsto1-x$ preserves its objective. It can destroy Fourier positivity. At $p=17$ the unique inversion-even optimum acquires mean negative part $(3\sqrt2-4)/12$. At large primes there are feasible rows within $o(\sqrt p)$ of the optimum whose mean negative part after averaging diverges. The large-prime statement leaves the behavior of exact optima open.

A separate attempt to construct a bounded operator on the additive Fourier side fails at frequency zero for the minimum Frobenius norm interpolant. Fixing that block leaves the other frequencies uncontrolled.

(r411-interpolation)=
### R411–415 {span .paley-status}`Sufficient conditions`

R411 interpolates from a random choice of allowed inverse pairs to the Paley set $D_+$. Reoptimizing after a pair is added measures its influence on log theta. The endpoint contributions vanish, but the signed sum over the interior still needs a bound. R412–414 tested density bounds and sign choices for certificates. R415 returned to the [overlap criterion](./certificates.md#entropy-criterion) via a determinant ratio for an optimal basis. No uniform lower bound on this ratio is known.

(r410-rows)=
### R410 {span .paley-status}`Restricted upper bound`

For a feasible plus row with [one separated positive level](./separated.md#separated-bound), let $W$ sum the positive weak entries. Then
$$
\widehat f(0)\le\sqrt{p/2}+W+o(\sqrt p).
$$
The [proof](./separated.md#separated-proof) uses prime near-clique bounds and the Fourier mass shared by at most two subgroups. It requires no assumption that the row is already close to optimal. Extending the conclusion to an unrestricted optimum remains open.

(r409-gap)=
### R409 {span .paley-status}`Conditional spectral gap`

Assume Theorem 1.3 of [Hexagon 2612.03978v1](https://hexagonmath.org/pdf/2612.03978v1) and the R342 [signed Wronskian bound](./near-cliques.md#wronskian-proof). Let $U$ be the matrix $(\chi(x-y)/\sqrt p)$ with one extra row and column at infinity, each equal to $1/\sqrt p$ off the diagonal and zero on it. There are constants $\varepsilon,\eta>0$ such that for all sufficiently large eligible primes and every complex unit vector $v$ supported on at most $(\sqrt2+\varepsilon)\sqrt p$ points,
$$
|v^*Uv|\le1-\eta.
$$
Under the additional hypothesis of Theorem 3.1 of the same preprint, a uniform gap also holds for real unit vectors with $\|v\|_1^2\le1.209\sqrt p$, regardless of support size.

Why does this matter? For a feasible plus row $f$ of value $V$, put $B_{xy}=f(x/y)$ on the squares $Q$. The restriction $U_Q$ satisfies
$$
\frac{\operatorname{tr}((I-U_Q)B)}{n}
=1-\frac{V-1}{\sqrt p}.
$$
If $V/\sqrt p\to1$, this trace ratio tends to zero. In any real factorization $B=\sum_i v_i v_i^{\mathsf T}$, each nonzero column whose normalization meets the applicable gap condition contributes at least $\eta\|v_i\|_2^2/n$. Their combined share of the squared norms must therefore vanish. To exclude this limit one still needs a factorization in which they carry a fixed positive share.

(r400-masks)=
### R400–408 {span .paley-status}`Tests of generality`

Changing which entries a row may use exposed limits of arguments based only on the size of that set or the concentration of a few frequencies. R403 and R408 checked the relevant character sum inputs. The examples with artificial allowed sets do not settle the question for the Paley set.

(r398-degrees)=
### R396–399 {span .paley-status}`Conditional bound and finite certificates`

Under [three external inputs](./degree.md#degree-ceiling), degrees $d=o(p^{1/6})$ in one polynomial family cannot improve the leading minus coefficient. Separately, among the [18 primes tested](./degree.md#degree-sample), degree 16 always recovered at least 5% of the available improvement. At $p=14{,}897$ the first degree to recover half lies between 893 and 901. The finite results give no growth law.

(r392-overlap)=
### R391–395 {span .paley-status}`Optimal spectra`

R392 expressed the best overlap with the uniform law on the optimal plus face as a dual optimization over minus rows. R393 compared the two optimal spectral laws at eight primes and two square orders. R394 refined the loss estimate for a fixed small density of [character pairs](./certificates.md#character-pairs) under the stated Katz input. The uniform gain remains open.

(r390-face)=
### R389–390 {span .paley-status}`Finite certificates`

Seven primes have unique real inversion-even optima on both sides. At $97$ the plus optima form a [two-dimensional quadrilateral](./certificates.md#face-97). Two vertices have relative entropy below $0.94$ and two exceed it. Each of the [eight primes](./certificates.md#eight-primes) therefore admits at least one optimum below that threshold.

{span .paley-sources}`[Selected interval data and active sets](./assets/optimal-spectra.json)`

(r388-entropy)=
### R388 {span .paley-status .status-open}`Conditional gain`

A [bounded relative entropy](./certificates.md#entropy-criterion) of the nonzero Fourier distribution for one plus optimum per sufficiently large prime would give a fixed gain over the Hoffman coefficient. Even a uniform positive overlap with the uniform distribution suffices. Establishing either premise on the prime optima remains open.

(r387-pairs)=
### R386–387 {span .paley-status}`Restricted certificates`

R386 treats fixed joint classes of two multiplicative characters. R387 lets the characters move with the field. A fixed fractional gain in the [minus program](./certificates.md#character-pairs) requires at least order $\sqrt q$ character pairs on the allowed set. This is a necessary condition.

(r385-identity)=
### R385 {span .paley-status}`Exact identity`

The gap from $\sqrt p-1$ is a [sum of nonnegative terms](./certificates.md#gain-identity) weighted by the plus spectrum. Computations at selected primes and square orders were inconclusive on whether a single structured family accounts for a fixed fraction of the gain.

(r384-review)=
### R371–384 {span .paley-status}`Limits of the repair approach`

The reflected iteration still needs a starting estimate and contraction over a growing window. The ordinary iteration led to counting nonsquare differences on two multiplicative cosets. Some arithmetic cases were excluded, but the uniform count and the full [correction cost](./repair.md#repair-residual) remain open. The R384 review paused these approaches and redirected the comparison to optimal certificates.

## Earlier Fourier witness estimates

The R350–370 entries examine how much of a [Fourier witness](./repair.md) survives repeated corrections. An estimate for the tail reduces the task to a growing initial segment. The remaining inequality must hold uniformly over sufficiently large primes.

{span .paley-sources}`[Why this would give a fixed gain](./repair.md#repair-gain) · [Mathematical record and review qualifications](./assets/repair-record.json)`

(r370-jacobi)=
### R370 {span .paley-status}`Signed Jacobi estimates`

One test tracks [which frequencies become negative](./repair.md#repair-signs) after a fixed number of steps. A second uses the Jacobi row $K(2k^2-1)$ and the entire history of corrections. These tests constrain how the witness could lose its margin. The necessary uniform upper bound on the combined loss is still missing.

For the separate [reflected iteration](./repair.md#repair-reflection), a new test passes at $p=13109$ where an earlier test fails at three indices. This distinguishes two sufficient tests on one field.

(r369-spectrum)=
### R369 {span .paley-status}`Spectral restriction`

A later block of corrections can matter in aggregate only if the projection on the persistently negative coordinates has an eigenvalue in a [specified range](./repair.md#repair-residual). Blocks outside this range cost $o(1)$ in total. Inside the range, the signed contribution still depends on which directions the iteration actually reaches. For the early corrections, the full family of observed directions gives equality in the proposed Cauchy–Schwarz estimate.

(r368-residual)=
### R361–R368 {span .paley-status}`Conditional criterion`

At $d=\lceil5\sqrt p\rceil$ a hypothetical sequence with $D_d\le0.002$ would force a residual cost with limit inferior above $0.029318$, under the stated seed and arithmetic hypotheses. An upper bound of $0.0293$ in the limit superior would rule this out. [This upper bound is missing](./repair.md#repair-residual). A separate reflected iteration needs both a positive starting margin and contraction across a growing window.

(r360-threshold)=
### R354–R360 {span .paley-status}`Smaller sufficient margin`

The correction loss after $\lceil C\sqrt p\rceil$ steps can be bounded on a sequence where the terminal margin fails. At $C=3$, R360 lowers the [sufficient prefix margin](./repair.md#repair-tail) from about $0.22279$ to $0.01700$. The earlier part can incur repeated costs wherever the same entries stay negative.

(r353-checks)=
### R351–R353 {span .paley-status}`Reduction and finite evidence`

R351 characterizes a uniform positive leakage bound by bounded witnesses for the complementary Fourier program. R352 identifies the scalar margin needed by a particular construction. At the [five primes tested](./repair.md#repair-panel) the terminal margin exceeds $0.4504$. At the five square orders it lies between $-4.1\times10^{-11}$ and zero. A positive limit inferior over primes remains open.

(r350-sampling)=
### R350 {span .paley-status}`Sampling criterion`

A proposed sampling inequality for sparse integer polynomials would give a fixed gain on a set of primes of relative density one. The partial estimates restrict the Fourier coefficients of the magnitude profile. They leave open the case where the profile can depend on the sample set. Even the proposed conclusion would allow exceptional primes.

## Earlier spectral results

(r349-sampling)=
### R349 {span .paley-status}`Scoped independent agent review`

A [rectangular rank criterion](./side-results.md#side-fourier-rank) gives injectivity on the Jacobi hole at width $p^{-1/5}$ for every fixed $C>41/6$ and all sufficiently large primes $p\equiv1\pmod4$ for which $(p-1)/2$ has a prime factor at least $C\sqrt p$. The result is qualitative. The argument for relative lower density at least $(25-\sqrt{17})/38$ awaits specialist review. The question for all large primes remains open.

{span .paley-sources}`[Statement and finite evidence](./side-results.md#side-jacobi-injectivity) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/round-349-acceptance.json) · [Checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/coordination/checkpoints/round-349.md)`

(r348-compression)=
### R348 {span .paley-status}`Same-model agent audit`

At every sufficiently large square order the top eigenvalue on $D_+$ is strictly below one, though it tends to one. At nonsquare orders the explicit lower bound for the gap decays faster than any inverse power. A second-moment estimate explains why the absolute Gram determinant alone gives too little information about the least eigenvalue. The worker and auditor both used GPT Astra 6.3. The square-order argument still awaits an independent line-by-line check.

{span .paley-sources}`[Compression bounds](./side-results.md#side-jacobi) · [Determinant bound](./side-results.md#side-gram) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/round-348-acceptance.json) · [Checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/coordination/checkpoints/round-348.md)`

### R343–R344 {span .paley-status}`Method limitation`

A multiplicative coset can satisfy the one-sided count of ratios outside the set and still carry vectors with Rayleigh quotient tending to one. That count alone cannot give the desired uniform gap. The [actual common neighbourhood](./campaign.md#campaign-target) has additional arithmetic structure.

### R341–R342 {span .paley-status}`Scoped independent agent review`

A Wronskian argument bounds the size of near-cliques even when some edges are missing. A Rédei polynomial argument counts the two signs among differences. Inverting about each vertex converts the latter count to a bound on signed triangles and hence to a spectral gap on supports of size at most $1.03\sqrt p$.

{span .paley-sources}`[Near-cliques and spectral gaps](./near-cliques.md) · [Proofs](./near-cliques.md#wronskian-proof) · [Finite check](./near-cliques.md#finite-gap-check)`

(r325-campaign)=
### R325 {span .paley-status}`Scoped independent agent review`

The top eigenvalue is strictly below one at each eligible prime with a nonempty common neighbourhood. The all-ones direction cannot by itself destroy a uniform gap for the centred problem. This corrects the earlier reading of Kunisky's conjecture. A bound uniform in the prime is still missing. {span .paley-sources}`[Spectral edge](./campaign.md#campaign-literature) · [Review record](https://github.com/lyw-ops/Paleygraph1/blob/91328198d0256f567d7210e5e8de8f96762d47c8/research/round-325-acceptance.json)`

(r324-spectral-edge)=
### R324 {span .paley-status}`Scoped independent agent review`

A route review for the unrestricted dispersion estimate. The structured half reduces to the spectral-edge statement U(c): the matrix $\chi(x-y)/\sqrt p$ on the common neighbourhood $D_+$ of $0$ and $1$ has top eigenvalue at most $1-c$, including the all-ones direction. Under U(c), laws with effective support at most $K\sqrt p$ satisfy the dispersion bound with a constant of order $c^3/K$; the audit corrected the constant from $c^2/K$ and narrowed the implication. The later R325 analysis corrects the implication concerning Kunisky's degree-two edge conjecture. On ordinary primes from $4001$ to $512009$ the top eigenvalue reads $0.863$ to $0.875$, near $\sqrt3/2$. Ordinary squares show one subfield outlier tending to $1$. The diffuse half has no plan, and the review and audit both recommended pausing the route. {span .paley-sources}`[Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-324-acceptance.json) · [Review](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-dispersion-proof-route-324.md) · [Independent audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-dispersion-proof-route-324.md)`

(r322-r323-static-lp)=
### R322–R323 {span .paley-status}`Scoped independent agent review`

R322 leaves the delayed-window framework for the static Fourier LP of $\vartheta_+$. A feasible row whose off-root law satisfies a dispersion estimate at level $e$ has objective below $(1-2e)\sqrt p$. The audit proves the estimate for mixtures of deleted or shifted coset packets with at most $p^{1/3}$ exceptional characters, from the within-set gap of R20. No inverse theorem places general near-optimal rows in that class. R323 solves the unrestricted problem by column generation on 14 ordinary primes from $101$ to $32009$. At $e=0.01$ the minimum stays between $0.475$ and $0.489$ on the four largest, and it is exactly zero on ordinary squares. An independent LP recomputed 38 rows to within $3\cdot10^{-13}$. The minimizers are diffuse. Finite data cannot exclude very slow decay. {span .paley-sources}`[R322 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-322-acceptance.json) · [R322 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-new-route-review-322.md) · [R323 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-323-acceptance.json) · [R323 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-unrestricted-dispersion-control-323.md)`

(r315-r321-credited)=
### R315–R321 {span .paley-status}`Scoped independent agent review`

Four audited diagnostics on the one-sided cold energy. R315 proves a full-price three-frequency inequality on every ordinary prime orbit, from $s(u)s(-u)=s(u^2)$, that fails on reversed squares. R316 localizes the signed return to a few dominant frequencies. R317 proves that the low algebraic degree part of the bulk commutator is $T^{9/20+o(1)}$ on ordinary primes, by a mod-$p$ reduction of Jacobi sums that fails on square fields. R318 shows the marked-minus-mean work cannot concentrate on a few Jacobi levels. R319, the decisive test $F_p\to0$, is inconclusive, so the R314 (10) line is parked. R320 and R321 review the credited receiver and the literature inputs and find no estimate ready for a proof round. {span .paley-sources}`[R315 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-route-select-315.md) · [R317 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-bulk-commutator-317.md) · [R319 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-late-positive-increments-319.md) · [R321 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-literature-route-review-321.md)`

## Public milestones

:::{div}
:class: paley-milestones

- **R310–R314.** R310 audits the recovered R309 prime report and verifies its conditional criteria at $h=b=4T$. R311 confirms the one-sided criterion $N_b=o(\sqrt T)$ as sufficient for the credited tail. R312 and R313 study the genuine-square controls. R314 bounds the temporal mark and sign-crossing terms and leaves one signed combination, its equation (10). [R310 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-310-acceptance.json) · [R314 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-314-acceptance.json)
- **R306–R309.** R306 bounds the cold prefix by a hard-soft gap that square orders keep too large. R307 rules out an additive Fourier extension budget. R308 bounds the orbit by the [two-dual norm estimate](./first-gate.md#r308-two-dual-norm), which square orders violate at the widest window. R309 builds abstract matrices with the kernel, square, sign ranks and entry cap of the Paley convolution whose credited hinge stays critical. [R308 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-308-acceptance.json) · [R309 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-309-acceptance.json)
- **R303–R305.** On a logarithmic Abel window, the prefix-energy criterion is equivalent to a norm bound on a response selected by a variational inequality (R303). Square and fourth-power displacement weights change the cumulative same-time deficit by $O(T^{-1/2})$ on every admissible field (R304). On square orders a product bound gives $M_b\gtrsim T^{1/10}$. On primes a conditional source criterion and six interval certificates are reviewed (R305). [Ledger entries](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/ledger.md#current-delayed-window-checkpoint)
- **R298–R302.** The search turns to the cold terminal energy $E_b=\|x_b\|_2^2$ itself. The unconditional envelope improves to $E_{4T}\le4T+4+8T/(\sqrt q+1)$ (R298). A uniform bound on a marked-window sum would give $E_b=O(\log T)$ on every prime (R301). R302 isolates two sufficient prime estimates for the terminal energy, the first implying the second. [R298 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-298-acceptance.json) · [R301 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-301-acceptance.json) · [R302 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-302-acceptance.json)
- **R296–R300.** In the critical-energy branch, the receiver-mass upper bound sharpens to $O(M^{-2})$ and is independently reviewed (R296). Under the original two-sided comparison, a fixed fraction of the hinge can be paid exactly when the qualifying prime fibers are finite at every large $M$ (R300). Whether qualifying primes are cofinal is open. R297 and R299 record restricted receiver estimates and finite controls. [R296 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-296-acceptance.json) · [R300 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-300-acceptance.json)
- **R288–R295.** Successive reductions control parts of the periodic endpoint term, the low Fourier orders, and recent warm-orbit terms. R295 removes further recently sign-changing warm contributions at total cost $O_M(N_T/G)$, with $N_T=T^{1/4}$ and $G=\log(2+T)$. The surviving signed contributions still use one shared comparison. [Round-by-round ledger](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/ledger.md#current-delayed-window-checkpoint) · [R295 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/0434c17fab3ff28926884e17745dd32cd503615f/research/round-295-acceptance.json)
- **R287.** The signed score reduces to two remaining crossings and a signed quotient term, with normalized error $O(1/\log(2+T))$. The [joint comparison with the full price](./first-gate.md#r287-equation-7) is open. [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-287-acceptance.json)
- **R221.** The static estimate has a signed-defect formulation in each Fourier sector. A uniform estimate on the actual minimizing rows is open. [Checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-221.md)
- **R218–R220.** The first negative tail transfers to a terminal hinge with credit. A static pair minimum gives a sufficient bound. The prime-uniform endpoint estimate is open. [Independent audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md)
- **R200.** The ordinary clique-bounding theta is strictly below the optimized Hoffman bound for every eligible prime $p\ge13$. A saving in the leading constant remains open. [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-200-acceptance.json)
:::

{span .paley-sources}`[How to read the record](./about.md#how-to-read)`
