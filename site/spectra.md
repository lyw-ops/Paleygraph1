---
title: Optimal spectra at eight primes
short_title: Optimal spectra
description: At prime 97 four vertices share the optimal value but differ in entropy. Compare the interval bounds and optimal rows at eight primes.
---

:::{div}
:class: paley-classic-intro

At $p=97$ two optimal rows give the same theta value, yet one passes an entropy test that the other fails. The [entropy criterion](./certificates.md#entropy-criterion) needs just one qualifying optimum at each sufficiently large prime.
:::

{span .paley-status}`Finite evidence · R389–390` The [Fourier programs](./problem-26.md#two-complementary-linear-programs) have values $\vartheta_+$ and $\vartheta_-$ with product $n=(p-1)/2$. For an optimal plus row $f$, let $y=\widehat f$. On nonzero frequencies, $D$ measures the relative entropy of $y(k)/(n-\vartheta_+)$ against the uniform distribution. Lower values indicate less concentration. We test the example budget $D\le0.94$.

(optimal-face)=
## Four vertices at 97

{span .paley-status}`Exact face and interval bounds · R390` At $p=97$, the plus program has twelve variables after identifying inverse pairs. Ten independent equalities hold throughout the optimal face. The two remaining coordinates are the nonnegative Fourier entries $T=y(10)$ and $U=y(21)$, indexed using the generator $5^2$ of $Q$.

:::{figure} assets/optimal-face-97.svg
:class: paley-face
:alt: A trapezoid of optimal spectra. The lower vertices have relative entropies 0.90567 and 0.92315. The upper vertices have 1.00399 and 1.01493, respectively. The top edge is shorter.
:width: 540px

{span .classic-runin}`Figure 1.` Each point in the quadrilateral gives the same optimal plus value. Labels show relative entropy at the vertices, rounded to five places. The two axes use different scales.
:::

Two dual multipliers vanish, at frequencies $10$ and $21$. The inequalities at $3$ and $19$ cut out the upper and sloping edges. Exact field arithmetic verifies all four vertices and all remaining inequalities. The minus optimum is unique.

The common plus value lies in $[6.948258655255,6.948258655259]$. By convexity, relative entropy attains its maximum at a vertex. Interval arithmetic puts the maximum at $V_{11}$ in $[1.014927445669,1.014927445673]$. Thus **some** optima at this prime pass the $0.94$ test and **some** fail it. A single example cannot separate asymptotic hypotheses.

(eight-prime-table)=
## Certified values at eight primes

At the seven primes other than $97$, strict primal and dual signs certify unique real inversion-even rows on both sides. At $97$ the table uses the vertex $V_{00}$. Both theta values have interval widths below $10^{-8}$ at each prime. The displayed theta values are rounded and the entropy bounds are rounded upward.

| $p$ | $\vartheta_+$ | $\vartheta_-$ | $D$ upper bound |
| ---: | ---: | ---: | ---: |
| 97 | 6.94826 | 6.90821 | 0.90568 |
| 101 | 6.29026 | 7.94880 | 0.75067 |
| 193 | 9.50576 | 10.09914 | 0.93927 |
| 197 | 9.65169 | 10.15366 | 0.89880 |
| 257 | 10.55776 | 12.12379 | 0.85780 |
| 269 | 11.30671 | 11.85136 | 0.80853 |
| 401 | 13.92667 | 14.36093 | 0.88923 |
| 509 | 15.57956 | 16.30342 | 0.88249 |

{span .paley-sources}`[Selected numerical evidence, including bases, active sets and interval endpoints (JSON)](./assets/optimal-spectra.json)`

For a strict basis, take $g$ as listed in the data and form the cosine matrix with entries $\cos(2\pi kj/n)$ for $1\le j\le n/2$ with $g^{2j}\in D_+$, the [allowed nonidentity ratios](./problem-26.md#two-complementary-linear-programs). The listed active rows $B$ give $C_B x=-\mathbf1$ and $C_B^{\mathsf T}z=-\mathbf1$. Strict positivity of $z$ and of the remaining slacks, together with invertibility, certifies the optimum. At $97$ the two vanishing multipliers require the separate face calculation above. The seven bases and the face calculation were replayed without the LP solver.

All eight primes admit a selected optimum with $D\le0.94$. The [conditional estimate](./certificates.md#entropy-criterion) would require a single entropy bound at every sufficiently large eligible prime.

{span .paley-sources}`[Review scope](./certificates.md#what-remains) · [Larger primes and other data](./evidence.md#certified-data) · [Polynomial degree experiment](./degree.md)`
