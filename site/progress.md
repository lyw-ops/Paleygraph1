---
title: Progress and evidence
description: A dated snapshot of the reviewed reductions, obstructions, and reproducible finite evidence.
---

{span .paley-status}`Selected results · 14 December 2026` The [first gate](./first-gate.md#what-the-first-gate-asks), the [fixed gain (G)](./campaign.md#why-this-target) over the Hoffman coefficient and [Conjecture 26](./problem-26.md#the-conjecture) remain open.

(recent-results)=
## Most recent work

The [research highlights](./highlights.md) collect results by topic. The chronology here runs through R390. Statements have scoped AI reviews, with human review pending. The latest entries summarize working results and include selected numerical evidence.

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

## How to read the record

- **Scoped agent review** means an independent agent checked the stated argument and recorded its hypotheses. The scope of each review is in the archive.
- **Conditional criterion** means the stated implication is available within its hypotheses. Its remaining hypothesis is listed as a proof obligation.
- **Finite evidence** includes exact checks, outward interval certificates, and floating-point diagnostics. The source record states which kind was used and which inputs were checked. The R220 census through $p=25{,}000$ is floating point. Specific cap-loss examples and the [R287 example at $p=181$](./first-gate.md#r287-example-181) use outward intervals.
- **Obstruction** concerns its specified construction or family. Square-order fields and abstract matrix families test arguments that would apply to them equally. A lower bound there shows where prime-order input is required and does not refute the estimate on primes. An estimate toward the first gate is expected to fail on reversed squares. The static LP milestone and U(c) must instead fail on ordinary squares.

{span .paley-sources}`[Public research index](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/README.md) · [R220 census and methods](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-optimal-pair-spread-census-220.md) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/docs/REPLAY.md)`
