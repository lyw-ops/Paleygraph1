---
title: Open estimates
description: The two sharp bounds for Conjecture 26, the weaker fixed gap, and the high-energy and diffuse cases that a uniform argument must cover.
---

:::{div}
:class: paley-classic-intro

Suppose we could bound $\vartheta_+$ by $0.9\sqrt p$ at every sufficiently large prime in the problem. That would give the [fixed gap](#fixed-gap). The [conjectured coefficient](#sharp-comparison) is about $0.7071$, and we would still need a lower bound.
:::

Write $t=\sqrt p$ and $n=(p-1)/2$ for primes $p\equiv1\pmod4$. The [two Fourier programs](./problem-26.md#two-complementary-linear-programs) give $\vartheta_+$ for the complement of the neighborhood graph and $\vartheta_-$ for the graph itself. All the questions below concern ordinary theta.

(sharp-comparison)=
## The two sharp bounds

Since $\vartheta_+\vartheta_-=n$, the [target limit](./problem-26.md#the-conjecture) $\vartheta_+/\sqrt n\to1$ is equivalent to $\vartheta_+/\vartheta_-\to1$. A direct comparison would settle the question. One [permutation test](./routes.md#permutation-cost) would give both upper bounds. Another option is to prove them separately.

**Plus side.** Show $\vartheta_+\le(1+o(1))\sqrt n$. The [separated row bound](./separated.md#separated-bound) gets the right coefficient if an optimum has one separated band and the smaller positive entries contribute $o(t)$. We lack this control for an unrestricted optimum.

**Minus side.** Show $\vartheta_-\le(1+o(1))\sqrt n$. By the product identity this supplies the *lower* bound for $\vartheta_+$. The [delayed-window argument](./first-gate.md#what-crossing-the-gate-would-establish) describes sufficient estimates for this direction. Constructing a feasible minus witness gives a lower bound on $\vartheta_-$ and therefore an upper bound on $\vartheta_+$.

(fixed-gap)=
## The fixed gap

The [explicit minus witness](./certificates.md#gain-identity) gives $\vartheta_+\le t-1$. Even [strict improvement for every eligible prime $p\ge13$](./highlights.md#highlights-hoffman) allows the relative improvement to vanish. The intermediate goal is
$$
\text{(G)}\qquad \limsup_{p\to\infty}\frac{\vartheta_+(p)}{t}<1.
$$

Take a [feasible plus row](./problem-26.md#two-complementary-linear-programs) $f$ on the nonzero squares $Q$. Its entries may have either sign. Its Fourier transform must be nonnegative. Write
$$
Y=\sum_Q f,\qquad m_2=\sum_Q f^2,\qquad M_4=\sum_Q f^4.
$$

Failure of (G) would give a sequence of such rows with $Y/t\to1$ at some rate. Call this **saturation**. After passing to a subsequence we can distinguish [high energy](#high-energy) from [diffuse rows](#diffuse). Ruling out both would prove (G).

(high-energy)=
### High energy

Can saturation occur with $m_2\ge\delta t$ for some fixed $\delta>0$? One test asks how often a reflected row correlates strongly with its dilates. The signs of the actual entries matter.

:::{dropdown} A quantitative test when the fourth moment is small

Additionally assume $M_4=o(t)$. Extend $f$ by zero outside $Q$, and put $v(z)=f(1-z)$ for $z\in Q$. Define
$$
\begin{aligned}
A(u)&=\sum_{z\in Q} v(z)v(uz),\\
L(R)&=\sum_{\substack{u\in Q\setminus\{1\}\\ |A(u)|\ge R}} |A(u)|.
\end{aligned}
$$
Can one find a finite $C_\delta$ such that for every fixed real $R\ge1$,
$$
\limsup_{p\to\infty}\frac{R\,L(R)}{p}\le C_\delta\,?
$$
Fix $R$ before taking the limit superior. The proposed test needs a bound on the total size of the exceptional correlations. Counting how many exceed each fixed threshold alone leaves their sizes uncontrolled. Under the [Xi assumptions](./reflections.md#fixed-height), this estimate would [exclude high-energy saturation](./progress.md#r431) with $M_4=o(t)$. Extending that conclusion by R429 would also require the incidence assumption.
:::

(diffuse)=
### Diffuse rows

Can saturation occur with $m_2=o(t)$? Even tiny positive entries can have a large sum. In [one explicit row](./separated.md#separated-example) they contribute about $t/2$ in total. This illustrates accumulation, well below saturation.

The [small-support spectral gap](./near-cliques.md#small-support-gap) controls vectors on at most $1.03t$ sites. A diffuse row can spread over many more. Consider the extreme case $m_2=o(t/\log t)$. How could a method that examines only $O(t\log t)$ entries control the mass on the rest, without assuming a split into levels? An answer for this range would still leave the rest of the diffuse case open.

The [R433 example](./local-tests.md) shows exactly where one approach fails. All tests on blocks of size $k=o(t)$ of the nonsquare Schur complement can pass despite a genuine violation of Fourier positivity. The [larger cutoff](./local-tests.md#local-cutoff) is still open.

(fourth-moment)=
## Small fourth moments

Can we exclude saturation whenever $M_4=o(t)$? This condition cuts across [both energy cases](#fixed-gap). In the high-energy case it asks about energy spread over many small entries. The [R429 argument](./reflections.md#fixed-height) gives $M_4=o(t)$ for every saturating sequence under the stated Lewko and Xi assumptions. Excluding this class would thus give (G) under those assumptions. The [fourth moment penalty](./progress.md#r430) and [Gaussian sign test](./progress.md#r432) both leave this exclusion open.

The [square-order example](./side-results.md#side-square-order) helps check the scope of an argument. The subfield row has $Y=m_2=M_4=t-1$ for a field of order $t^2$. It tests arguments that apply equally to these fields. It falls outside both the prime setting and the small fourth moment assumption.

(shared-inputs)=
## Reusing a bound

The [near-clique bound](./near-cliques.md#near-clique-bound) limits the size of each subgroup in the [separated row proof](./separated.md#separated-proof). Fourier positivity then controls their combined contribution. The sum $W$ of the smaller positive entries remains. For the sharp upper coefficient the argument needs $W=o(t)$. For a fixed gap it suffices to have $\limsup W/t<1-1/\sqrt2$ under the [same separation conditions](./separated.md#separated-bound) on an optimum at each large prime.

The [research framework](./about.md#about-workflow) after R433 groups methods by the estimate they need and the conclusion it would support. The [chronology](./progress.md) covers published summaries through R433.

{span .paley-sources}`[Results by topic](./highlights.md) · [Methods by goal](./routes.md) · [Computations and data](./evidence.md)`
