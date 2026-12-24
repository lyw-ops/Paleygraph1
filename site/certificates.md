---
title: Theta certificates and entropy
short_title: Theta certificates
description: Why a short character expansion cannot yield a fixed gain, what a diffuse spectrum would imply, and how to test the entropy criterion.
---

:::{div}
:class: paley-classic-intro

How much can a feasible minus row improve the bound on $\vartheta_+$? Short character expansions have a limit. On the other side, the spread of an optimal plus spectrum gives a possible way to prove a [fixed gap](./obstacles.md#fixed-gap).
:::

{span .paley-status}`R385–390 · 14 December 2026` We use ordinary Lovász theta. The [two Fourier programs](./problem-26.md#two-complementary-linear-programs) have values $\vartheta_+=\vartheta(\overline{H_p})$ and $\vartheta_-=\vartheta(H_p)$ with product $n=(p-1)/2$. Their rows are real and invariant under $x\mapsto x^{-1}$. We use the counting Fourier transform throughout.

(gain-identity)=
## The gain identity

Let $Q$ be the nonzero squares and $D_\pm=\{x\in Q:\chi(1-x)=\pm1\}$. Put $t=\sqrt p$. A simple minus row
$$
f_H=\delta_1+\frac{2}{t+1}1_{D_-}
$$
has mass $H=(t+1)/2$. It gives $\vartheta_+\le t-1$. We use this explicit bound as our reference here. The [optimized finite Hoffman bound](./highlights.md#highlights-hoffman) also uses the actual least eigenvalue.

Write $\lambda_k$ for the Fourier transform of $x\mapsto\chi(1-x)$ on $Q$. At $k\ne0$ we have $\widehat f_H(k)=(t-\lambda_k)/(t+1)\ge0$. A feasible plus row $f$ meets $f_H$ only at $1$, where both equal one. Thus Parseval gives $\sum_k\widehat f(k)\widehat f_H(k)=n$. With $y=\widehat f$, separating the zero mode gives the R385 identity
$$
t-1-y(0)=\frac{2\sum_{k\ne0}y(k)(t-\lambda_k)}{(t+1)^2}.
$$

Every term is nonnegative. For a plus optimum $y(0)=\vartheta_+$, a small relative gain forces most nonzero spectral mass onto frequencies where $\lambda_k/t$ is close to one. This observation suggests two questions. How complicated must a successful minus witness be? How concentrated can a true plus optimum become?

(character-pairs)=
## Certificate size

{span .paley-status .status-proved}`Restricted family · R386–387` Here $q\equiv1\pmod4$ may be any prime power. Use $t=\sqrt q$, $H=(t+1)/2$ and define $Q,D_-$ over $\mathbb F_q$. Consider feasible minus rows $f=\delta_1+t^{-1}1_{D_-}w$. On $D_-$ write the weight as
$$
w(x)=\sum_{i=1}^K a_i\alpha_i(x)\beta_i(1-x).
$$
The $\alpha_i,\beta_i$ are full-field multiplicative characters. They and the complex coefficients $a_i$ may depend on the field. Only $w|_{D_-}$ must be real and inversion-even. Feasibility requires $\widehat f\ge0$. Count the fewest pairs among **all** representations agreeing on $D_-$.

Let $M_K$ be the largest mass $\widehat f(0)$ with at most $K$ pairs. For integers $1\le K\le10^{-3}t$ the quantitative estimate is
$$
\begin{aligned}
W&=\min\{K,\sqrt K+K^2/t\},\\
H&\le M_K\le H+12000\sqrt{tW}.
\end{aligned}
$$

In particular $K=o(\sqrt q)$ gives $M_K=(1/2+o(1))\sqrt q$. A mass of $(1+\delta)H$ or more requires at least $c_\delta\sqrt q$ pairs for each fixed $\delta>0$. Whether that many terms suffice is open. The [degree experiment](./degree.md) measures the cost of a different family, built from polynomials of the normalized spectrum.

For fixed even $m\mid q-1$, suppose $w$ depends only on the pair of values $\rho(x),\rho(1-x)$ for a character $\rho$ of order $m$. The optimal mass is then $H+O_m(q^{1/4})$. Expanding the two coordinates uses at most $m^2$ pairs, so even $m=o(q^{1/4})$ leaves the leading coefficient unchanged. Square orders attain $H$ exactly without any sparsity constraint.

To see why moving characters are tractable, express the Jacobi sums in the Fourier constraints as ratios of Gauss sums. Many terms share a phase. A nonnegative trigonometric test isolates the ratio between the trivial and quadratic twists, which controls the leading term of the objective. Estimating the resulting low moments keeps the number of twists bounded even when $K$ grows. The argument uses the moment bound in Katz's Theorem 9.6 with at most four distinct twists for the leading estimate and six for the refinement.

{span .paley-sources}`[R199 one-variable proof](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/gpt-sparse-character-dual-199.md) · [Katz input and normalization](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/native-claude-audit-199.md) · [Katz, Chapter 9](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf)`

(entropy-criterion)=
## The entropy criterion

{span .paley-status .status-open}`Conditional theorem · R388` Return to primes. Choose a genuine optimal plus row, with spectrum $y$. On the nonzero frequencies compare the probability distribution $\mu$ to the uniform law $u$. Use natural logarithms for their relative entropy.
$$
\begin{aligned}
\mu(k)&=\frac{y(k)}{n-\vartheta_+},\\
u(k)&=\frac{1}{n-1},\\
D(\mu\Vert u)&=\sum_{k\ne0}\mu(k)\log\frac{\mu(k)}{u(k)}.
\end{aligned}
$$
We take $0\log0=0$. Lower relative entropy means less concentration relative to the uniform distribution.

**Suppose that for every sufficiently large prime $p\equiv1\pmod4$ there exists at least one optimal plus row with $D(\mu\Vert u)\le B$**, for one fixed finite $B$. Then
$$
\limsup_p\frac{\vartheta_+(p)}{\sqrt p}
\le \inf_{s>0}\frac{B+\log I_0(s)}{s}<1,
$$
where $I_0(s)=(2\pi)^{-1}\int_0^{2\pi} e^{s\cos v}\,dv$.

The [gain identity](#gain-identity) reduces the problem to bounding the $\mu$-average of $\lambda_k/t$. The entropy inequality bounds this average by $(B+\log\mathbb E_u e^{s\lambda_k/t})/s$. At each fixed $s$, the Jacobi angle law gives $I_0(s)$ in the limit. The optimized constant is sharp for this relaxation over probabilities. Actual Fourier optima have additional constraints.

:::{admonition} What a bound of 0.94 would give

If $B=0.94$ worked uniformly, taking $s=3.5$ would already give an upper coefficient below $0.84$. Optimizing gives approximately $0.839574$. The [eight certified examples](./spectra.md#eight-prime-table) satisfy this budget for a selected optimum. The required uniform bound remains open. [Conjecture 26](./problem-26.md#the-conjecture) asks for the precise limit $1/\sqrt2\approx0.707107$.
:::

Even the weaker hypothesis that $\sum_{k\ne0}\min(\mu(k),u(k))$ stays above a fixed positive constant for one such optimum per prime would give a fixed gain. On square orders $q=r^2$, by contrast, **every** plus optimum has relative entropy at least $\tfrac14\log q-O(1)$. For the canonical subfield row the exact value is $\log((r^2-3)/(r-1))$.

(certificate-examples)=
## Testing the criterion

(face-97)=
**Four vertices at 97.** On the [optimal face](./spectra.md#optimal-face), relative entropy ranges across the proposed budget of $0.94$. Every vertex gives the same theta value.

(eight-primes)=
**Eight certified examples.** The [table of interval bounds](./spectra.md#eight-prime-table) lists a qualifying optimum at each prime together with both theta values and the data for checking the bases.

(computations)=
**Larger orders.** See [direct interval bounds](./evidence.md#certified-data) up to $p=1{,}000{,}033$ and the [floating-point census](./evidence.md#numerical-tests). Finite checks cannot establish a uniform entropy bound.

(what-remains)=
## What remains open

[Pointwise strictness](./highlights.md#highlights-hoffman) holds at every eligible prime from $13$ onward. We still lack a uniform positive fraction of the gain for all large primes. The [entropy criterion](#entropy-criterion) would suffice for that intermediate goal. The [two sharp bounds](./obstacles.md#sharp-comparison) remain open.

{span .paley-status}`Scope of review` R385 had a separate AI review. R386–390 used separate reviews with fresh inputs to the same model. The numerical reviewers inspected the code and outputs, and the project coordinator ran the verifiers. These pages summarize the reviewed statements and selected data. Human verification is pending.
