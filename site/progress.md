---
title: Research chronology
short_title: Research chronology
description: Find a Paley research result by round, from Hoffman strictness in R200 to the limits of local positivity in R433.
---

{span .paley-status}`Selected rounds through R433 · 24 December 2026` Each entry records what the argument or computation established at that stage. [AI reviews](./about.md#how-to-read) cover the stated claims. Human review is pending.

For a mathematical overview, see [Results by topic](./highlights.md) and [Open estimates](./obstacles.md). For saved examples and replay instructions, see [Computations and data](./evidence.md).

(recent-results)=
## R428–433 · Limits of saturation

For a [feasible plus row](./problem-26.md#two-complementary-linear-programs) $f$ at a prime $p\equiv1\pmod4$, write $t=\sqrt p$, $n=(p-1)/2$, $Y=\sum f$, $m_2=\sum f^2$ and $M_4=\sum f^4$. The [fixed gap](./obstacles.md#fixed-gap) would rule out saturation, meaning $Y/t\to1$ at any rate. Both energy cases remain open.

(r433)=
### R433 · What small blocks miss

{span .paley-status}`Limit of a local test` For any $k=o(t)$, a relaxed row can pass every positivity test on at most $k$ sites of the nonsquare Schur complement while retaining a negative Fourier coefficient. Its value satisfies $Y/t\to1$ and its energy stays bounded. The [construction](./local-tests.md#local-mixing) fails the full theta constraints. At $k=\lfloor t/2\rfloor$ the [test remains inconclusive](./local-tests.md#local-cutoff).

(r432)=
### R432 · Gaussian signs and fourth moments

{span .paley-status}`Restricted obstruction` Take signs of a centered Gaussian vector with covariance $f(x/z)$. The sign correlation is $b=(2/\pi)\arcsin f$. At saturation with $M_4=o(t)$, $\sum b/t\to2/\pi$. A proposed rule for fourth moments sums the three products of pair correlations on four distinct sites and reduces repeated signs using $S_x^2=1$. With this prescription the positive semidefinite moment test caps the limiting ratio at $1/\sqrt3$, below $2/\pi$. Actual joint fourth moments need not obey that rule.

(r431)=
### R431 · Signed correlations and permutations

{span .paley-status}`Two sufficient tests` Under the [Xi hypotheses](./reflections.md#fixed-height), the [signed correlation bound](./obstacles.md#high-energy) would exclude saturation with $m_2\ge\delta t$ and $M_4=o(t)$. Estimating by absolute values loses a factor of order $p^{1/4}$ at the required scale. The signed estimate remains open.

Separately, [completing a partial permutation](./routes.md#permutation-cost) gives $H^2\le n+2L+T$ for an optimum of value $H$ in either program. A sharp comparison needs the two costs on the same completion. Neither a uniform saving nor the sharp estimate is known.

(r430)=
### R430 · A penalty for large entries

{span .paley-status}`Reduction and corrected control` For fixed $A>0$, maximize $Y-A(M_4-1)$ over feasible plus rows. If saturation with $M_4=o(t)$ occurs, the maximizing rows also saturate and have $M_4=o(t)$, though their energy class may change. At some zero of their Fourier transform, the Fourier transform of $f^3$ must reach at least $1+o(1)$. The upper estimate $\sqrt{m_2 M_4}=o(t)$ is too large to contradict this.

The corrected square-field comparison distinguishes constant from variable weights on a subfield. For varying nonnegative weights bounded by $C/t$, the upper estimate uses the positive part of the row on the subfield. Cancellation in its signed sum alone does not suffice. The floating-point calculations establish no general attainment claim.

(r429)=
### R429 · Reflected ratios and fixed heights

{span .paley-status .status-open}`Conditional reduction` Under [Lewko's incidence estimate](./reflections.md#ratio-tail), a set $B$ of size $m=O(t)$ with $|B/B|=O(m)$, avoiding $0,1$, has at most $O(m^2/R)$ ordered pairs whose nonidentity reflected ratio occurs at least $R$ times. The application to signed rows also requires [Xi's estimates](./reflections.md#fixed-height) and the [R421 extraction](#r421). Then saturation forces $M_4=o(t)$, leaving open both diffuse rows and high energy spread among small entries.

(r428)=
### R428 · Detecting high energy

{span .paley-status}`Conditional test` Normalize the spectrum to the probability law $\mu=\widehat f/n$. For two independent samples let $r(h)$ be the probability of difference $h$ and $E=\sum_{h\ne0}r(h)^2$. Parseval gives $M_4=n\sum_h r(h)^2$. A lower bound $E\ge c_\delta/t$ for high-energy saturation would contradict the [conditional small fourth moment](#r429). The general lower estimate is only of order $t^{-2}$. A fourth-trace approach still requires cancellation on a set chosen from the actual spectrum. Tests on random sets leave this step open.

(rows-420-427)=
## R420–427 · Rows and witnesses

For primes $p\equiv1\pmod4$ put $t=\sqrt p$ and $n=(p-1)/2$. For a [feasible plus row](./problem-26.md#two-complementary-linear-programs) $f$, write $y=\widehat f$ and $m_2=\sum_x f(x)^2$. Saturation means $y(0)/t\to1$ at any rate. Ruling it out would give a fixed gain.

(r427)=
### R427 · A restriction on one coset

{span .paley-status}`Finite separation` At $p=29,37,53,73$ an unrestricted minus witness exceeds $0.71t$. Requiring a common nonnegative value on the allowed sites outside the fourth powers puts the maximum strictly below that mark. Away from the identity, values on allowed fourth powers can still have either sign. The [four comparisons](./evidence.md#finite-425-427) leave open a smaller uniform gain in this family.

(r426)=
### R426 · Two earlier bounds revisited

{span .paley-status}`Review of R200 and R409` A replay checked the finite part of [Hoffman strictness](./highlights.md#highlights-hoffman) through $24{,}649$. The argument above that cutoff is analytic. Pointwise strictness permits a vanishing relative gain. The [sparse spectral estimates](#r409-gap) retain their external hypotheses. The review compared the cited statements without verifying their proofs. [Both working papers](./highlights.md#highlights-groups) have since been revised.

(r425)=
### R425 · Testing the rank of active constraints

{span .paley-status}`Provisional diagnostics` The [numerical tests](./evidence.md#finite-425-427) probed how much the spectrum could vary when minimizing squared leakage on $D_+$ at sums below, at and above the ordinary minus optimum. The review was only partially blind. A fresh independent review is needed before relying on these findings. The probes certify neither exact rank nor optimality.

(r424)=
### R424 · Holding spectral pair totals fixed

{span .paley-status}`Restricted obstruction` In one construction, after subtracting a spike at zero frequency, the prescribed sums of coefficients at $j$ and $j+n/2$ fix the inverse transform on fourth powers. At a fixed gain, the squared mass on forbidden sites then stays bounded away from zero. Other choices of pair totals remain open.

(r423)=
### R423 · Two ways to relax a minus witness

{span .paley-status}`Sufficient conditions` At every sufficiently large eligible prime, seek a real inversion-even row $g$ with $g(1)=1$ and sum at least $(1/2+c)t$ for fixed $c>0$. With $g=0$ on $D_+$, mean negative Fourier part $O(1/t)$ would exclude saturation when $\max_{j\ne0}y(j)=o(t)$. With nonnegative spectrum, $\sum_{D_+}g^2=O(1/t)$ would exclude it whenever $m_2=o(t)$. Both constructions remain open.

(r422)=
### R422 · Choosing among optimal spectra

{span .paley-status}`Comparison` Let $a=\vartheta_+$ and $b=(n-a)/(n-1)$. Among optimal plus spectra, maximizing $\sum_{j\ne0}y(j)/(b+y(j))$ selects a spectrum with at least half the best possible [overlap with the uniform distribution](./certificates.md#entropy-criterion). The best overlap could still tend to zero.

(r421)=
### R421 · Extracting a set with few quotients

{span .paley-status}`Input to R429` Suppose a saturating row has at least $dt$ sites with $|f(x)|\ge b$, for fixed $b,d>0$. Among them one can find a set $B$ of size comparable to $t$ with $|B/B|=O(t)$. The [reflected grid argument](./reflections.md) uses this extraction. The constants depend on the chosen height and density.

(r420)=
### R420 · The contribution of small entries

{span .paley-status}`Conditional estimate` Assume the character sum estimates of Xi and the subgroup incidence estimate as stated by Macourt, Shkredov and Shparlinski. Then the strong entries in an [R410 split](./separated.md#separated-bound) contribute $o(t)$ at saturation. The signed weak sum must then be $t+o(t)$. This gives a lower bound on positive weak mass. The upper saving remains open.

(rows-400-419)=
## R400–419 · Row structure

The main upper bound here applies to [rows with one separated positive level](./separated.md). Other tests ask when averaging or interpolation preserves feasibility.

(r419-cutoff)=
### R419 · A test of spectral projection

{span .paley-status}`Conditional obstruction` **A large objective can hide a negative coefficient.** At $p=53$, one candidate for the [minus program](./problem-26.md#two-complementary-linear-programs) has value about $4.34752$. Yet the Fourier coefficients at indices $11$ and $12$ are about $-0.42070$ and $-0.15809$, using generator $4$ of the squares. This is a floating-point illustration.

For the general test put $t=\sqrt p$, $n=(p-1)/2$, $B=D_-$ and $b=|B|=n/2$. Restrict $(\chi(x-y)/t)$ to $B$ and take its spectral projector $P$ on $[-1,-2/3]$. Start with
$$
K=\frac{I}{8b}+\frac{7P}{8\operatorname{tr}P}.
$$
Add a constant to every entry so that the sum over pairs with $y/x\in D_+$ vanishes. Sum by ratio $y/x$, set each forbidden ratio sum to zero, and normalize the identity entry to one.

Under the fixed-length character sum estimate of [Hexagon 2612.03978v1](https://hexagonmath.org/pdf/2612.03978v1), Theorem 3.1, the resulting objective divided by $t$ tends to about $0.663065$. With the additional commuting Mellin marginal of Theorem 23.1, more than $n/5000$ Fourier coefficients are below $-1/200$ for every sufficiently large eligible prime. Thus this particular choice fails positivity even after averaging. Both external results are hypotheses here. Other projectors, weights and unrestricted minus rows remain open.

(r418-torus)=
### R418 · A torus restriction at 53

{span .paley-status}`Finite separation` At $p=53$ the ordinary minus optimum is at least $1111431/200000=5.557155$. Restricting to feasible probability mixtures of characters on the norm-one torus, pushed forward by the squared half trace and averaged under inversion, gives a value strictly below $111/20=5.55$. Rational bounds separate the two optima at this prime. They leave the asymptotic question open.

(r416-averaging)=
### R416–417 · Lost positivity and the zero frequency

{span .paley-status}`Two limits of averaging and interpolation` Averaging a plus row on $D_+$ under inversion and $x\mapsto1-x$ preserves its objective. It can destroy Fourier positivity. At $p=17$ the unique inversion-even optimum acquires mean negative part $(3\sqrt2-4)/12$. At large primes there are feasible rows within $o(\sqrt p)$ of the optimum whose mean negative part after averaging diverges. The large-prime statement leaves the behavior of exact optima open.

A separate attempt to construct a bounded operator on the additive Fourier side fails at frequency zero for the minimum Frobenius norm interpolant. Fixing that block leaves the other frequencies uncontrolled.

(r411-interpolation)=
### R411–415 · From random pairs to the Paley set

{span .paley-status}`Sufficient conditions` R411 interpolates from a random choice of allowed inverse pairs to the Paley set $D_+$. Reoptimizing after a pair is added measures its influence on log theta. The endpoint contributions vanish, but the signed sum over the interior still needs a bound. R412–414 tested density bounds and sign choices for certificates. R415 returned to the [overlap criterion](./certificates.md#entropy-criterion) via a determinant ratio for an optimal basis. No uniform lower bound on this ratio is known.

(r410-rows)=
### R410 · Rows with one separated level

{span .paley-status}`Restricted upper bound` For a feasible plus row with [one separated positive level](./separated.md#separated-bound), let $W$ sum the positive weak entries. Then
$$
\widehat f(0)\le\sqrt{p/2}+W+o(\sqrt p).
$$
The [proof](./separated.md#separated-proof) uses prime near-clique bounds and the Fourier mass shared by at most two subgroups. It requires no assumption that the row is already close to optimal. Extending the conclusion to an unrestricted optimum remains open.

(r409-gap)=
### R409 · A conditional gap for sparse vectors

{span .paley-status}`Conditional spectral gap` Assume Theorem 1.3 of [Hexagon 2612.03978v1](https://hexagonmath.org/pdf/2612.03978v1) and the R342 [signed Wronskian bound](./near-cliques.md#wronskian-proof). Let $U$ be the matrix $(\chi(x-y)/\sqrt p)$ with one extra row and column at infinity, each equal to $1/\sqrt p$ off the diagonal and zero on it. There are constants $\varepsilon,\eta>0$ such that for all sufficiently large eligible primes and every complex unit vector $v$ supported on at most $(\sqrt2+\varepsilon)\sqrt p$ points,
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
### R400–408 · Changing the allowed ratios

{span .paley-status}`Tests of generality` Changing which entries a row may use exposed limits of arguments based only on the size of that set or the concentration of a few frequencies. R403 and R408 checked the relevant character sum inputs. The examples with artificial allowed sets do not settle the question for the Paley set.

(fourier-certificates)=
## R385–399 · Fourier certificates

The [polynomial degree experiment](./degree.md) measures how much of the available gain a restricted minus witness captures. The [entropy criterion](./certificates.md#entropy-criterion) asks how spread out a plus optimum can be.

(r398-degrees)=
### R396–399 · Polynomial degree and the minus optimum

{span .paley-status}`Conditional bound and finite certificates` Under [three external inputs](./degree.md#degree-ceiling), degrees $d=o(p^{1/6})$ in one polynomial family cannot improve the leading minus coefficient. Separately, among the [18 primes tested](./degree.md#degree-sample), degree 16 always recovered at least 5% of the available improvement. At $p=14{,}897$ the first degree to recover half lies between 893 and 901. The finite results give no growth law.

(r392-overlap)=
### R391–395 · Overlap with the uniform law

{span .paley-status}`Optimal spectra` R392 expressed the best overlap with the uniform law on the optimal plus face as a dual optimization over minus rows. R393 compared the two optimal spectral laws at eight primes and two square orders. R394 refined the loss estimate for a fixed small density of [character pairs](./certificates.md#character-pairs) under the stated Katz input. The uniform gain remains open.

(r390-face)=
### R389–390 · Eight primes and the optimal face at 97

{span .paley-status}`Finite certificates` Seven primes have unique real inversion-even optima on both sides. At $97$ the plus optima form a [two-dimensional quadrilateral](./spectra.md#optimal-face). Two vertices have relative entropy below $0.94$ and two exceed it. Each of the [eight primes](./spectra.md#eight-prime-table) therefore admits at least one optimum below that threshold.

{span .paley-sources}`[Selected interval data and active sets](./assets/optimal-spectra.json)`

(r388-entropy)=
### R388 · An entropy bound for a fixed gain

{span .paley-status .status-open}`Conditional gain` A [bounded relative entropy](./certificates.md#entropy-criterion) of the nonzero Fourier distribution for one plus optimum per sufficiently large prime would give a fixed gain over the Hoffman coefficient. Even a uniform positive overlap with the uniform distribution suffices. Establishing either premise on the prime optima remains open.

(r387-pairs)=
### R386–387 · How many character pairs are needed?

{span .paley-status}`Restricted certificates` R386 treats fixed joint classes of two multiplicative characters. R387 lets the characters move with the field. A fixed fractional gain in the [minus program](./certificates.md#character-pairs) requires at least order $\sqrt q$ character pairs on the allowed set. This is a necessary condition.

(r385-identity)=
### R385 · A decomposition of the Hoffman gap

{span .paley-status}`Exact identity` The gap from $\sqrt p-1$ is a [sum of nonnegative terms](./certificates.md#gain-identity) weighted by the plus spectrum. Computations at selected primes and square orders were inconclusive on whether a single structured family accounts for a fixed fraction of the gain.

(earlier-fourier-witness-estimates)=
## R350–384 · Witness repair

The R350–370 entries examine how much of a [Fourier witness](./repair.md) survives repeated corrections. An estimate for the tail reduces the task to a growing initial segment. The remaining inequality must hold uniformly over sufficiently large primes.

{span .paley-sources}`[Why this would give a fixed gain](./repair.md#repair-gain) · [Mathematical record and review qualifications](./assets/repair-record.json)`

(r384-review)=
### R371–384 · Two cosets and the cost of corrections

{span .paley-status}`Limits of the repair approach` The reflected iteration still needs a starting estimate and contraction over a growing window. The ordinary iteration led to counting nonsquare differences on two multiplicative cosets. Some arithmetic cases were excluded, but the uniform count and the full [correction cost](./repair.md#repair-residual) remain open. The R384 review paused these approaches and redirected the comparison to optimal certificates.

(r370-jacobi)=
### R370 · Frequencies that turn negative

{span .paley-status}`Signed Jacobi estimates` One test tracks [which frequencies become negative](./repair.md#repair-signs) after a fixed number of steps. A second uses the Jacobi row $K(2k^2-1)$ and the entire history of corrections. These tests constrain how the witness could lose its margin. The necessary uniform upper bound on the combined loss is still missing.

For the separate [reflected iteration](./repair.md#repair-reflection), a new test passes at $p=13109$ where an earlier test fails at three indices. This distinguishes two sufficient tests on one field.

(r369-spectrum)=
### R369 · Persistent negative coordinates

{span .paley-status}`Spectral restriction` A later block of corrections can matter in aggregate only if the projection on the persistently negative coordinates has an eigenvalue in a [specified range](./repair.md#repair-residual). Blocks outside this range cost $o(1)$ in total. Inside the range, the signed contribution still depends on which directions the iteration actually reaches. For the early corrections, the full family of observed directions gives equality in the proposed Cauchy–Schwarz estimate.

(r368-residual)=
### R361–368 · The residual cost threshold

{span .paley-status}`Conditional criterion` At $d=\lceil5\sqrt p\rceil$ a hypothetical sequence with $D_d\le0.002$ would force a residual cost with limit inferior above $0.029318$, under the stated seed and arithmetic hypotheses. An upper bound of $0.0293$ in the limit superior would rule this out. [This upper bound is missing](./repair.md#repair-residual). A separate reflected iteration needs both a positive starting margin and contraction across a growing window.

(r360-threshold)=
### R354–360 · How much initial margin suffices?

{span .paley-status}`Smaller sufficient margin` The correction loss after $\lceil C\sqrt p\rceil$ steps can be bounded on a sequence where the terminal margin fails. At $C=3$, R360 lowers the [sufficient prefix margin](./repair.md#repair-tail) from about $0.22279$ to $0.01700$. The earlier part can incur repeated costs wherever the same entries stay negative.

(r353-checks)=
### R351–353 · Five primes and five square orders

{span .paley-status}`Reduction and finite evidence` R351 characterizes a uniform positive leakage bound by bounded witnesses for the complementary Fourier program. R352 identifies the scalar margin needed by a particular construction. At the [five primes tested](./repair.md#repair-panel) the terminal margin exceeds $0.4504$. At the five square orders it lies between $-4.1\times10^{-11}$ and zero. A positive limit inferior over primes remains open.

(r350-sampling)=
### R350 · Sampling sparse polynomials

{span .paley-status}`Sampling criterion` A proposed sampling inequality for sparse integer polynomials would give a fixed gain on a set of primes of relative density one. The partial estimates restrict the Fourier coefficients of the magnitude profile. They leave open the case where the profile can depend on the sample set. Even the proposed conclusion would allow exceptional primes.

(earlier-spectral-results)=
## R322–349 · Spectral bounds

(r349-sampling)=
### R349 · Large prime factors and Fourier rank

{span .paley-status}`Scoped independent agent review` A [rectangular rank criterion](./side-results.md#side-fourier-rank) gives injectivity on the Jacobi hole at width $p^{-1/5}$ for every fixed $C>41/6$ and all sufficiently large primes $p\equiv1\pmod4$ for which $(p-1)/2$ has a prime factor at least $C\sqrt p$. The result is qualitative. The argument for relative lower density at least $(25-\sqrt{17})/38$ awaits specialist review. The question for all large primes remains open.

{span .paley-sources}`[Statement and finite evidence](./side-results.md#side-jacobi-injectivity) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/round-349-acceptance.json) · [Checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/coordination/checkpoints/round-349.md)`

(r348-compression)=
### R348 · The gap on square and nonsquare fields

{span .paley-status}`Same-model agent audit` At every sufficiently large square order the top eigenvalue on $D_+$ is strictly below one, though it tends to one. At nonsquare orders the explicit lower bound for the gap decays faster than any inverse power. A second-moment estimate explains why the absolute Gram determinant alone gives too little information about the least eigenvalue. The worker and auditor both used GPT Astra 6.3. The square-order argument still awaits an independent line-by-line check.

{span .paley-sources}`[Compression bounds](./side-results.md#side-jacobi) · [Determinant bound](./side-results.md#side-gram) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/round-348-acceptance.json) · [Checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/coordination/checkpoints/round-348.md)`

(r343-r344-method-limitation)=
### R343–344 · The limit of counting ratios

{span .paley-status}`Method limitation` A multiplicative coset can satisfy the one-sided count of ratios outside the set and still carry vectors with Rayleigh quotient tending to one. That count alone cannot give the desired uniform gap. The [actual common neighbourhood](./campaign.md#campaign-target) has additional arithmetic structure.

(r341-r342-scoped-independent-agent-review)=
### R341–342 · Near-cliques and sparse supports

{span .paley-status}`Scoped independent agent review` A Wronskian argument bounds the size of near-cliques even when some edges are missing. A Rédei polynomial argument counts the two signs among differences. Inverting about each vertex converts the latter count to a bound on signed triangles and hence to a spectral gap on supports of size at most $1.03\sqrt p$.

{span .paley-sources}`[Near-cliques and spectral gaps](./near-cliques.md) · [Proofs](./near-cliques.md#wronskian-proof) · [Finite check](./near-cliques.md#finite-gap-check)`

(r325-campaign)=
### R325 · Strictness at the spectral edge

{span .paley-status}`Scoped independent agent review` The top eigenvalue is strictly below one at each eligible prime with a nonempty common neighbourhood. The all-ones direction cannot by itself destroy a uniform gap for the centred problem. This corrects the earlier reading of Kunisky's conjecture. A bound uniform in the prime is still missing. {span .paley-sources}`[Spectral edge](./campaign.md#campaign-literature) · [Review record](https://github.com/lyw-ops/Paleygraph1/blob/91328198d0256f567d7210e5e8de8f96762d47c8/research/round-325-acceptance.json)`

(r324-spectral-edge)=
### R324 · A spectral condition for dispersion

{span .paley-status}`Scoped independent agent review` The structured half of the unrestricted dispersion estimate reduces to the spectral-edge statement U(c). This asks that the matrix $\chi(x-y)/\sqrt p$ on the common neighbourhood $D_+$ of $0$ and $1$ have top eigenvalue at most $1-c$, including the all-ones direction. Under U(c), laws with effective support at most $K\sqrt p$ satisfy the dispersion bound with a constant of order $c^3/K$. The audit corrected the constant from $c^2/K$ and narrowed the implication. The later R325 analysis corrects the implication concerning Kunisky's degree-two edge conjecture. On ordinary primes from $4001$ to $512009$ the top eigenvalue reads $0.863$ to $0.875$, near $\sqrt3/2$. Ordinary squares show one subfield outlier tending to $1$. The diffuse half has no plan, and the review and audit both recommended pausing the route. {span .paley-sources}`[Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-324-acceptance.json) · [Review](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-dispersion-proof-route-324.md) · [Independent audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-dispersion-proof-route-324.md)`

(r322-r323-static-lp)=
### R322–323 · Dispersion in the static Fourier program

{span .paley-status}`Scoped independent agent review` R322 leaves the delayed-window framework for the static Fourier LP of $\vartheta_+$. A feasible row whose off-root law satisfies a dispersion estimate at level $e$ has objective below $(1-2e)\sqrt p$. The audit proves the estimate for mixtures of deleted or shifted coset packets with at most $p^{1/3}$ exceptional characters, from the within-set gap of R20. No inverse theorem places general near-optimal rows in that class. R323 solves the unrestricted problem by column generation on 14 ordinary primes from $101$ to $32009$. At $e=0.01$ the minimum stays between $0.475$ and $0.489$ on the four largest, and it is exactly zero on ordinary squares. An independent LP recomputed 38 rows to within $3\cdot10^{-13}$. The minimizers are diffuse. Finite data cannot exclude very slow decay. {span .paley-sources}`[R322 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-322-acceptance.json) · [R322 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-new-route-review-322.md) · [R323 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-323-acceptance.json) · [R323 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-unrestricted-dispersion-control-323.md)`

(public-milestones)=
## R200–321 · Earlier milestones

The [first gate](./first-gate.md#what-the-first-gate-asks), the [fixed gain (G)](./campaign.md#why-this-target) over the Hoffman coefficient and [Conjecture 26](./problem-26.md#the-conjecture) remain open.

(r315-r321-credited)=
### R315–321 · Four tests of the cold energy

{span .paley-status}`Scoped independent agent review` For the one-sided cold energy, R315 proves a full-price three-frequency inequality on every ordinary prime orbit, from $s(u)s(-u)=s(u^2)$, that fails on reversed squares. R316 localizes the signed return to a few dominant frequencies. R317 proves that the low algebraic degree part of the bulk commutator is $T^{9/20+o(1)}$ on ordinary primes, by a mod-$p$ reduction of Jacobi sums that fails on square fields. R318 shows the marked-minus-mean work cannot concentrate on a few Jacobi levels. R319, the decisive test $F_p\to0$, is inconclusive, so the R314 (10) line is parked. R320 and R321 review the credited receiver and the literature inputs and find no estimate ready for a proof round. {span .paley-sources}`[R315 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-route-select-315.md) · [R317 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-bulk-commutator-317.md) · [R319 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-late-positive-increments-319.md) · [R321 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-literature-route-review-321.md)`

(r303-r314)=
### R303–314 · Bounds for the initial steps

:::{div}
:class: paley-milestones

- **R310–R314.** R310 audits the recovered R309 prime report and verifies its conditional criteria at $h=b=4T$. R311 confirms the one-sided criterion $N_b=o(\sqrt T)$ as sufficient for the credited tail. R312 and R313 study the genuine-square controls. R314 bounds the temporal mark and sign-crossing terms and leaves one signed combination, its equation (10). [R310 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-310-acceptance.json) · [R314 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-314-acceptance.json)
- **R306–R309.** R306 bounds the cold prefix by a hard-soft gap that square orders keep too large. R307 rules out an additive Fourier extension budget. R308 bounds the orbit by the [two-dual norm estimate](./first-gate.md#r308-two-dual-norm), which square orders violate at the widest window. R309 builds abstract matrices with the kernel, square, sign ranks and entry cap of the Paley convolution whose credited hinge stays critical. [R308 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-308-acceptance.json) · [R309 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-309-acceptance.json)
- **R303–R305.** On a logarithmic Abel window, the prefix-energy criterion is equivalent to a norm bound on a response selected by a variational inequality (R303). Square and fourth-power displacement weights change the cumulative same-time deficit by $O(T^{-1/2})$ on every admissible field (R304). On square orders a product bound gives $M_b\gtrsim T^{1/10}$. On primes a conditional source criterion and six interval certificates are reviewed (R305). [Ledger entries](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/ledger.md#current-delayed-window-checkpoint)
:::

(r287-r302)=
### R287–302 · Terminal energy and signed comparisons

:::{div}
:class: paley-milestones

- **R298–R302.** The search turns to the cold terminal energy $E_b=\|x_b\|_2^2$ itself. The unconditional envelope improves to $E_{4T}\le4T+4+8T/(\sqrt q+1)$ (R298). A uniform bound on a marked-window sum would give $E_b=O(\log T)$ on every prime (R301). R302 isolates two sufficient prime estimates for the terminal energy, the first implying the second. [R298 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-298-acceptance.json) · [R301 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-301-acceptance.json) · [R302 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-302-acceptance.json)
- **R296–R300.** In the critical-energy branch, the receiver-mass upper bound sharpens to $O(M^{-2})$ and is independently reviewed (R296). Under the original two-sided comparison, a fixed fraction of the hinge can be paid exactly when the qualifying prime fibers are finite at every large $M$ (R300). Whether qualifying primes are cofinal is open. R297 and R299 record restricted receiver estimates and finite controls. [R296 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-296-acceptance.json) · [R300 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-300-acceptance.json)
- **R288–R295.** Successive reductions control parts of the periodic endpoint term, the low Fourier orders, and recent warm-orbit terms. R295 removes further recently sign-changing warm contributions at total cost $O_M(N_T/G)$, with $N_T=T^{1/4}$ and $G=\log(2+T)$. The surviving signed contributions still use one shared comparison. [Round-by-round ledger](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/ledger.md#current-delayed-window-checkpoint) · [R295 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/0434c17fab3ff28926884e17745dd32cd503615f/research/round-295-acceptance.json)
- **R287.** The signed score reduces to two remaining crossings and a signed quotient term, with normalized error $O(1/\log(2+T))$. The [joint comparison with the full price](./first-gate.md#r287-equation-7) is open. [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-287-acceptance.json)
:::

(r200-r221)=
### R200–221 · Static bounds and strictness

:::{div}
:class: paley-milestones

- **R221.** The static estimate has a signed-defect formulation in each Fourier sector. A uniform estimate on the actual minimizing rows is open. [Checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-221.md)
- **R218–R220.** The first negative tail transfers to a terminal hinge with credit. A static pair minimum gives a sufficient bound. The prime-uniform endpoint estimate is open. [Independent audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md)
- **R200.** The ordinary clique-bounding theta is strictly below the optimized Hoffman bound for every eligible prime $p\ge13$. A saving in the leading constant remains open. [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-200-acceptance.json)
:::

{span .paley-sources}`[How to read the record](./about.md#how-to-read)`
