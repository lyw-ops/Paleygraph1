---
title: Methods by goal
short_title: Methods by goal
description: How different arguments use the two theta programs, which bounds each would give and why some approaches stopped.
---

The [open estimates](./obstacles.md) describe what would settle the problem. Here the arguments are grouped by what they try to do. Several methods can depend on the same missing bound. A failed construction leaves other ways of proving it open.

(bound-plus)=
## Bound a plus row

A bound for every feasible plus row, or for an actual optimum, controls $\vartheta_+$. The key distinction is between a [fixed gap](./obstacles.md#fixed-gap) below $\sqrt p$ and the [sharp upper coefficient](./obstacles.md#sharp-comparison) of $1/\sqrt2$.

(separated-route)=
### Positive entries in one band

{span .paley-status}`Restricted bound · R410` A [near-clique cover](./separated.md#separated-proof) gives the predicted upper coefficient when the small positive entries of a separated plus row have total mass $o(\sqrt p)$. Even a limit superior below $1-1/\sqrt2$ after division by $\sqrt p$ would rule out approaching the Hoffman coefficient. Two cases remain difficult. The small entries could carry too much mass, or there could be no [admissible split](./separated.md#separated-bound) into two ranges.

(saturating-rows)=
### Reflections and local positivity

The [reflected ratio bound](./reflections.md) conditionally limits how many large entries a saturating row can have. The next step would have to address many small entries. [Signed correlations](./obstacles.md#high-energy) test their combined effect in the high-energy case. For [diffuse rows](./obstacles.md#diffuse), local positivity is too weak at [sublinear support sizes](./local-tests.md#local-mixing).

(optimal-spectra)=
### Optimal spectra and certificate size

{span .paley-status .status-open}`Conditional criterion · R385–390` A [positive sum](./certificates.md#gain-identity) expresses the improvement over the explicit Hoffman reference. A bounded [relative entropy](./certificates.md#entropy-criterion) on one plus optimum for each large prime would imply a fixed gain. The [eight finite examples](./spectra.md#eight-prime-table) leave this premise open. On the minus side, [short sums of character pairs](./certificates.md#character-pairs) cannot achieve that gain.

(static-fourier-lp)=
### Static Fourier LP

{span .paley-status .status-open}`Open · spectral approach paused` Work on the Fourier linear program of $\vartheta_+$ itself, without a trajectory. The first milestone is a fixed gain $\limsup_p\vartheta_+(p)/\sqrt p<1$ over the Hoffman coefficient $1$. The conjecture asks for $1/\sqrt2$. R322 reduces the gain to an unrestricted dispersion estimate on conjugation-invariant laws over the nonzero characters and proves it for coset-packet mixtures. R323 finds no decay of the unrestricted minimum on ordinary primes up to $32009$ and exact failure on ordinary squares. R324 reduces the structured half to the spectral-edge bound U(c) on the common neighbourhood of $0$ and $1$. The [small-support result](./near-cliques.md#small-support-gap) leaves the full spectral edge and the diffuse half open. {span .paley-sources}`[Campaign on U(c)](./campaign.md) · [R322 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-new-route-review-322.md) · [R324 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-dispersion-proof-route-324.md)`

{span .paley-status}`Orientation of the controls` Unlike the first gate, this milestone must fail on the ordinary square, where the subfield clique attains $\vartheta_+=r-1$, and is predicted to pass on the reversed square. {span .paley-sources}`[R322 acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-322-acceptance.json)`

(build-minus)=
## Construct a minus witness

By the [product identity](./problem-26.md#two-complementary-linear-programs), a lower bound on $\vartheta_-$ gives an upper bound on $\vartheta_+$. The witness must have the prescribed support and nonnegative Fourier coefficients. The [degree experiment](./degree.md#degree-sample) measures how much a restricted polynomial family can gain.

(direct-certificates)=
### Direct Fourier certificates

{span .paley-status}`Restricted-family obstruction` The simplest feasible row places the same weight on every allowed nonidentity ratio. Adding a second weight depending on $\chi(1+x)$ can improve finite examples. The best value in this two-parameter family, normalized by $\sqrt n$, still tends to $1/\sqrt2$ on each side. Jacobi-sum phases supply the simultaneous Fourier extremes that restrict the weights. A sharp direct certificate therefore requires additional structure beyond these two columns. {span .paley-sources}`[Fourier witness calculation](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/fourier.md)`

{span .paley-status}`Pointwise result` R200 establishes a strict improvement over the optimized finite Hoffman bound for the clique-bounding theta on eligible primes $p\ge13$. Its argument excludes equality at each prime. The two bounds can still have the same leading constant. {span .paley-sources}`[R200 proof and acceptance](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-200-acceptance.json)`

(averaging-route)=
### Averaging and spectral projections

A minus row of value at least $(1/2+c)\sqrt p$ for fixed $c>0$ at every large eligible prime would give a fixed gain. One can enforce the support by averaging over multiplicative ratios and deleting forbidden ratios. The difficulty is keeping every Fourier coefficient nonnegative. [R418](./progress.md#r418-torus) separates one family from the optimum at a single prime. [R419](./progress.md#r419-cutoff) gives a conditional obstruction for one choice of spectral projector and weights. Other minus rows remain possible.

(repair-route)=
### Repairing a Fourier witness

{span .paley-status .status-open}`Paused · open` A feasible row for $\vartheta_-$ gives an upper bound on $\vartheta_+$ by the product identity. Starting from a row with a large value at frequency zero, alternate clipping negative entries and projecting back onto the allowed Fourier subspace. The [loss after a fixed multiple of $\sqrt p$ steps](./repair.md#repair-tail) admits a useful estimate on a hypothetical failure sequence. Repeated corrections during the [initial segment](./repair.md#repair-residual) still need a bound uniform over primes.

(compare-programs)=
## Compare the two programs

The [delayed-window approach](./first-gate.md#proof-roadmap) follows two iterations and tries to prove the upper bound for $\vartheta_-$. Its first step is a bound on a negative tail. Even if all the steps on this side succeed, the corresponding [plus upper bound](./first-gate.md#theta-plus-upper-bound) remains a separate question.

(permutation-cost)=
### Completing a partial permutation

{span .paley-status}`Sufficient condition · R431` In either Fourier program, take an optimal row $h$ of sum $H$ and put $A[x,z]=h(x/z)$. For a nonsquare $a$, the map $x\mapsto1+ax$ reverses the square class of differences on the part of $Q$ it maps into $Q$. Extend this partial map to a permutation $\pi$ of $Q$. Then
$$
H^2\le n+\sum_{x\ne z} A[x,z]A[\pi(x),\pi(z)].
$$
The bound comes from projecting the indicator of the permutation graph onto the constant vector for $A\otimes A$. Pairs within the original domain contribute zero. Write $L$ for the sum with the first point outside the domain and the second inside, and $T$ for the sum with both outside. The off-diagonal sum is $2L+T$.

Finding one completion with $2L+T\le o(n)$ for each sign would give [both sharp bounds](./obstacles.md#sharp-comparison). The two costs must be small enough **together**. At $H\sim\sqrt n$, their combined mean over uniform completions is asymptotic to $3n/4$.

(smoothing)=
### Smoothing, iteration and complex continuation

{span .paley-status}`Fixed-parameter results · uniform estimate open` A reciprocal positive-floor regularization links the two complementary Fourier cones. At a fixed scale, it yields contraction, moment identities and controlled marked responses. Lowering the floor or letting the number of iterations grow exposes energy estimates that fixed-depth arguments cannot supply. {span .paley-sources}`[Smoothing](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/smoothing.md) · [Fixed-width argument](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/parallel-fixed-width-13.md)`

{span .paley-status}`Exact square-order control` In the analogous localization over $\mathbb F_q$ at square orders $q=r^2$, the clique-bounding theta is $r-1$. The nonzero elements of the subfield give a clique in the neighborhood and the spectral upper bound matches it. The normalized limit is $\sqrt2$. A proof through the smoothing identities must therefore use arithmetic information specific to primes at the scale of the final estimate. {span .paley-sources}`[Square-order proof and computations](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/square-order-control.md)`

{span .paley-status}`Related public route` Jig's complex continuation approach reduces a key step to ruling out concentration of genuine complex Hessian null vectors on small sets, uniformly through primes. The project has also studied finite complex branches. The uniform estimate remains open. {span .paley-sources}`[Jig research record](https://jig.so/p/7?s=1) · [Paley complex-branch study](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/complex-branches-34.md)`

(static-pair)=
### Static pair and signed defect

{span .paley-status}`Sufficient criterion` R220 controls the zero-floor endpoint by a static convex minimum. For nonnegative spectra $u,v$ in the two opposite Fourier cones, each of mass $\sqrt n$, set
$$
\mathcal E_p(\lambda)=
\min_{u,v}\left(\|u-v\|_2^2+\lambda(1-\sqrt{u_0v_0})\right).
$$
The audited bound is $\|z^0_{4T}\|_2^2\le4\mathcal E_p(8T)$ at $T=\lceil n^{1/3}\rceil$. Thus $\mathcal E_p(8T)=o(n^{1/6})$ would give the first tail. R221 identifies an equivalent signed-defect criterion for that static estimate. The project has finite LP data and certified instances of loss at a fixed coefficient cap. The prime-uniform static estimate remains open. {span .paley-sources}`[R220 audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md) · [R221 checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-221.md)`

(damped-optimizer)=
### Damped static optimizer

{span .paley-status .status-open}`Parked · first gate open` Compare the cold orbit with the fixed point of a damped iteration. That fixed point comes from the minimizer of a quadratic form that weights the two Fourier sectors by $t$ and $t^{-1}$, over nonnegative rows with root entry one. R306 bounds the squared norm of the orbit by the gap between this soft minimum and its hard counterpart. R308 bounds it directly by the squared bulk norms of two dual rows. A bound of $o(\sqrt T)$ on those norms at every eligible prime would give the first tail with no energy or hinge qualification. {span .paley-sources}`[Two-dual norm estimate](./first-gate.md#r308-two-dual-norm) · [Earlier milestones](./progress.md#public-milestones)`

{span .paley-status}`Obstructions on controls` On square orders the subfield forces the negative dual load to order $\sqrt T$ at the widest allowed window, and the hard-soft gap stays above the required size at its prescribed width. R307 shows that an additive Fourier extension budget fails for the actual prime optimizer. R309 gives abstract matrices with the kernel, square, sign ranks and entry cap of the Paley convolution whose credited hinge stays at the critical size. The missing input is arithmetic of the prime-field symbol that these controls lack. {span .paley-sources}`[What the controls show](./first-gate.md#direct-estimate-controls)`

(delayed-window)=
### Delayed-window signed comparison

{span .paley-status .status-open}`Parked · open on the critical-energy class` Keep the true cold and warm trajectories, the two signed endpoint contributions, and the credit in the terminal inequality. One can remove some terms at a controlled cost and combine others by residue class. This produces a smaller test of the joint score, with its signs and its original shared price. The necessary arithmetic control on the surviving score is still missing. {span .paley-sources}`[R287 equation (7)](./first-gate.md#r287-equation-7) · [Delayed-window chronology](./progress.md#r287-r302)`

{span .paley-status}`R310–R321` R311 to R319 replace the credited tail by the one-sided cold energy $N_b$ and narrow it with audited diagnostics. The strongest uses a mod-$p$ reduction of Jacobi sums that fails on square fields (R317). None pays a fixed fraction of R287 (7). R319 was a decisive test and came back inconclusive, so the R314 (10) line is parked. R320 and R321 found no credited estimate or literature input ready for a proof round. {span .paley-sources}`[R317 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-bulk-commutator-317.md) · [R319 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-late-positive-increments-319.md) · [R320 check](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-check-credited-route-review-320.md)`

(matrix-methods)=
## Complete a matrix

A matrix certificate can bound the plus side directly. The choice of entries left free affects how strong the bound can be.

(codegree-completion)=
### Codegree completion

{span .paley-status}`Conditional bound and obstruction` In a second-moment certificate, prescribe centered common-neighbor counts on the edges of $H_p$ and choose the entries on nonedges. If the completed matrix has top eigenvalue at most $c$, the public Jig result gives the upper bound $2+\sqrt{p/2+4c}$. Jig also reports a linear-in-$p$ obstruction to achieving $c=o(p)$ with these prescribed entries. Paley R201 establishes a barrier for the more restricted family with two global coefficients. The obstruction concerns that certificate construction. {span .paley-sources}`[Jig bound](https://jig.so/p/7?s=6) · [Jig completion obstruction](https://jig.so/p/7?s=18) · [R201 checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-201.md)`
