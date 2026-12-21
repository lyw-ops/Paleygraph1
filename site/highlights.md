---
title: Research highlights
short_title: Highlights
description: Results from the search for the Paley theta limit, their proof ideas, and the difference between a strict and a uniform gain.
---

:::{div}
:class: paley-classic-intro

How much of a clique bound survives missing edges? How many character pairs does a theta certificate need? Both questions grew out of [Conjecture 26](./problem-26.md#the-conjecture). The conjecture remains open.
:::

{span .paley-status}`Through R419 · 20 December 2026` AI reviewers checked the arguments within the stated scopes. Human review and checks of priority are pending.

Let $p\equiv1\pmod4$ be prime and put $n=(p-1)/2$. Write $\chi$ for the quadratic character with $\chi(0)=0$. Two distinct vertices of the Paley graph are adjacent when their difference is a square.

(highlights-separated)=
## A sharp upper coefficient for a class of rows

**How much can the small entries add?** In the [plus program](./problem-26.md#two-complementary-linear-programs), suppose the positive entries away from $1$ split into a narrow band and much smaller values, with a controlled number of exceptions. Write $W$ for the sum of those smaller positive values. Under the [precise separation conditions](./separated.md#separated-bound), R410 gives
$$
\widehat f(0)\le\sqrt{p/2}+W+o(\sqrt p).
$$

The proof covers almost all entries in the band by at most two multiplicative subgroups. Each is a near-clique, so each has size at most $(1+o(1))\sqrt{p/2}$. Fourier positivity limits their **combined** contribution to the same leading term. The argument allows negative entries. Its open step is finding an optimum with the required separation and small enough $W$.

{span .paley-sources}`[Example and proof](./separated.md) · [Why two subgroups suffice](./separated.md#separated-cover) · [Certificate degrees at 18 primes](./degree.md#degree-sample)`

(highlights-cliques)=
## Cliques with missing edges

**Even with 5% missing pairs, the size bound stays below $0.942\sqrt p+O(1)$.** Count a missing edge twice, once in each direction, and divide by $m^2$ for a set of $m$ vertices. Call the resulting fraction $\varepsilon$.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(R341).` For $1\le m\le n+1$ and $0\le\varepsilon\le1/2$,
$$
m^2\bigl(1-2\sqrt{\varepsilon(1-\varepsilon)}\bigr)\le n+2m.
$$
:::

At zero error this recovers the leading constant of [Hanson and Petridis](https://arxiv.org/abs/1905.09134). The proof uses a family of polynomials. At each vertex, each missing neighbor costs at most one dimension in the space of polynomials that vanish there to high order. A Wronskian counts these zeros simultaneously.

For a fixed upper bound $\varepsilon_0$ on the error, write the conclusion as $m\le c\sqrt p+O(1)$. The coefficient reaches one at $\varepsilon_0=(2-\sqrt3)/4\approx6.70\%$. The table gives $c=(2-4\sqrt{\varepsilon_0(1-\varepsilon_0)})^{-1/2}$ to four decimals.

| Error bound $\varepsilon_0$ | Coefficient $c$ |
| ---: | ---: |
| 0% | 0.7071 |
| 1% | 0.7901 |
| 3% | 0.8712 |
| 5% | 0.9415 |
| 6.70% | 1.0000 |

{span .paley-sources}`[Statement and asymptotic range](./near-cliques.md#near-clique-bound) · [Wronskian proof](./near-cliques.md#wronskian-proof) · [R341 review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-weighted-stepanov-341.md)`

(highlights-spectrum)=
## Sparse vectors

The matrix $T_{xy}=\chi(x-y)/\sqrt p$ has norm one on the whole field. How small must the support be to force a gap from one, even when the entries of a vector have arbitrary phases and magnitudes?

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(R342).` For every $A\subseteq\mathbb F_p$ with $|A|\le1.03\sqrt p$, the principal submatrix satisfies
$$
\|T_A\|_{\rm op}\le 199/200.
$$
:::

The bound controls both ends of the spectrum. A Rédei polynomial argument counts differences of each sign. Inverting about each vertex turns these counts into a bound on signed triangles, and the second and third traces then exclude a large eigenvalue. Exact finite checks complete the small-prime range.

For vectors with entries in $\{0,1,-1\}$ and at most $K\sqrt p$ nonzero entries, a second argument gives a limiting upper bound of $\sqrt{1-1/(4K^2)}$ on the absolute Rayleigh quotient for every fixed $K\ge1/\sqrt2$. At $K=1$ this is $\sqrt3/2$. For general complex vectors the support exponent remains $1/2$. The [common neighborhood](./campaign.md#campaign-target) has $(p-5)/4$ vertices, well outside this range.

{span .paley-sources}`[Weighted bounds](./near-cliques.md#small-support-gap) · [Triangle argument](./near-cliques.md#triangle-proof) · [Finite check](./near-cliques.md#finite-gap-check) · [R342 review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-weighted-redei-342.md)`

(highlights-primes)=
## Large prime factors

The nonzero squares form a cyclic group of order $n$. A large prime divisor of $n$ lets us prove that certain Fourier samples determine a function uniquely. How often is such a divisor available?

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(R349, pending specialist review).` Fix $C>41/6$. Among primes $p\equiv1\pmod4$, the class with largest prime factor $P^+(n)\ge C\sqrt p$ has relative lower density at least
$$
\frac{25-\sqrt{17}}{38}=0.5493919\ldots
$$
:::

This is a lower bound on the proportion of primes satisfying the **factorization condition**. For sufficiently large primes in that class, the [rectangular Fourier rank criterion](./side-results.md#side-fourier-rank) proves [injectivity for the Jacobi frequency set](./side-results.md#side-jacobi-injectivity) at width $p^{-1/5}$. The conditioning of that sampling problem and the theta limit remain open even on this class.

The proof counts the logarithmic weight of small prime factors of $p-1$. Bombieri–Vinogradov supplies the first two moments up to the required cutoffs, and Brun–Titchmarsh bounds the intervening range. A covariance estimate gives $2-3z\le\sqrt{z(1-z)/2}$ for the limiting lower proportion in the proof. Solving this inequality gives the constant above.

[Yang's 2026 preprint](https://arxiv.org/abs/2609.24347) gives a lower bound above $0.5436$ for $P^+(p-1)\ge\sqrt p$ among **all** primes. Both the population and the threshold differ. We make no claim of a record.

{span .paley-sources}`[Injectivity on the Jacobi hole](./side-results.md#side-jacobi-injectivity) · [R349, Theorems 3 and 4](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/codex-jacobi-injectivity-349.md) · [Review and literature comparison](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-jacobi-injectivity-349.md)`

(highlights-hoffman)=
## Hoffman strictness

Let $H_p$ be the graph on the neighbors of zero, and write $\vartheta_+=\vartheta(\overline{H_p})$ for the ordinary Lovász theta number of its complement. Write $L$ for minus the least eigenvalue of the adjacency matrix of $\overline{H_p}$.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(R200).` At every eligible prime $p\ge13$,
$$
\vartheta_+(p)<\frac{nL}{n/2+L}.
$$
Equality holds at $p=5$ and over every odd square order.
:::

The proof rules out the Fourier support required by equality. It is analytic for $p>157^2$ and uses exact modular checks below that cutoff. The right side divided by $\sqrt p$ tends to one. Strictness at each prime leaves room for the relative gap to shrink to zero.

{span .paley-sources}`[Proof and finite verification](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/gpt-hoffman-strictness-200.md) · [R200 review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/native-claude-audit-200.md) · [Square-order comparison](./side-results.md#side-square-order)`

(highlights-pairs)=
## Character pairs

The two [Fourier linear programs](./problem-26.md#two-complementary-linear-programs) satisfy $\vartheta_+\vartheta_-=n$. A lower bound for the minus program thus gives an upper bound for the plus program. Consider minus witnesses whose weights on the allowed nonidentity ratios are sums of $K$ terms of the form $a_i\alpha_i(x)\beta_i(1-x)$.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(R386–R387, restricted family).` Over prime powers $q\equiv1\pmod4$, the maximum mass in this family is $(1/2+o(1))\sqrt q$ whenever $1\le K=o(\sqrt q)$. For each fixed $\delta>0$, achieving mass at least $(1+\delta)(\sqrt q+1)/2$ requires
$$
K\ge c_\delta\sqrt q
$$
for some $c_\delta>0$, even if the characters and complex coefficients vary with the field.
:::

This rules out an entire family of short certificates. It leaves open whether enough terms can produce the desired gain. The [spectral entropy criterion](./certificates.md#entropy-criterion) approaches the same question by studying a genuine plus optimum.

{span .paley-sources}`[Precise family and quantitative bound](./certificates.md#character-pairs) · [Earlier one-variable result](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/gpt-sparse-character-dual-199.md) · [Eight certified examples](./certificates.md#eight-primes)`

(highlights-other)=
## Related results

- **Short quadratic images.** For fixed $C>0$, a local clique meets any nonzero dilate of $\{t^2:1\le t\le C\sqrt p\}$ in at most $O_C(p^{1/2-1/224}(\log p)^{5/4})$ points. The [fourth-trace proof](./side-results.md#side-quadratic-image) applies a character-sum estimate on a short box.
- **Multiplicative energy.** A [popular-quotient lemma](./side-results.md#side-energy) controls doubling without invoking Balog–Szemerédi–Gowers. A separate application of a theorem of Murphy, Petridis, Roche-Newton, Rudnev and Shkredov gives $E^\times(I-1)\ll |I|^{32/13+o(1)}$ for geometric progressions of length about $\sqrt p$. The [review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/native-claude-review-lemma-mprime-theorem-a-193.md) records a repair to a cited argument.
- **Jacobi sums.** The [spectral gap estimates](./side-results.md#side-jacobi) include explicit rates at nonsquare orders and strictness at large square orders. The [determinant estimate](./side-results.md#side-gram) explains why a direct bound from the determinant and trace loses too much. R348 still needs a separate line-by-line check of part of its square-order proof.
- **Regularization and square orders.** The reciprocal quadratic values converge to one at [fixed positive width](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/parallel-fixed-width-13.md), and uniformly down to [slowly shrinking widths](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/parallel-complexity-14.md) with $s_q\log_2^*q\to\infty$. These results hold even at square orders, where $\vartheta_+(r^2)=r-1$ and the [optimal plus spectrum is unique for odd prime $r$](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/square-endpoint-uniqueness.md).

(highlights-groups)=
## Result groups

These groups show which research notes belong together. The titles are working titles. Human review and a literature comparison are pending.

1. [Robust Clique Bounds and Sparse Spectral Gaps in Paley Graphs](./near-cliques.md) · R341–342
2. [A Lower Density Bound for Shifted Primes with Large Prime Factors](#highlights-primes) · R349
3. [Strictness of the Hoffman Bound for Paley Neighborhoods](#highlights-hoffman) · R198–200
4. [Sparsity Barriers for Fourier Certificates of Localized Paley Graphs](./certificates.md#character-pairs) · R199, R386–387
5. [Spectral Entropy and Certified Computations for Paley Localizations](./certificates.md#entropy-criterion) · R29, R220, R385, R388–390
6. [Polynomial Degrees for Minus Certificates](./degree.md) · R396–398
7. [Near-Clique Covers for Separated Plus Rows](./separated.md) · R410

{span .paley-sources}`[Numerical evidence](./certificates.md#computations) · [Research chronology](./progress.md#recent-results) · [Open questions](./certificates.md#what-remains)`
