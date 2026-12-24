---
title: What degree captures half the gain?
short_title: Certificate degree
description: Certified degree thresholds at 18 primes for a family of Fourier certificates and a conditional bound at low degree.
---

:::{div}
:class: paley-classic-intro

At $p=14{,}897$, a polynomial of degree 12 captures at least 5% of the improvement available over the Hoffman reference. To capture half in the same family, the first successful degree lies between 893 and 901.
:::

(half-gain)=
## Measuring the gain

A larger value in the [minus program](./certificates.md#gain-identity) gives a better upper bound on $\vartheta_+$ because $\vartheta_+\vartheta_-=(p-1)/2$. Start at the explicit reference $H=(\sqrt p+1)/2$. Let $M_d$ be the best minus value available with a polynomial of degree at most $d$ in the family below. The full minus program reaches $\vartheta_-$. We measure the fraction of that improvement recovered at degree $d$ by
$$
S_d=\frac{M_d-H}{\vartheta_- - H}.
$$

Higher degrees keep all the earlier options, so $S_d$ cannot decrease. Write $d_\alpha$ for the first degree with $S_d\ge\alpha$. For comparison, $N$ counts the independent entries a general minus row can choose before imposing Fourier positivity, after identifying each $x$ with $x^{-1}$.

(degree-sample)=
## What the 18 primes show

{span .paley-status}`Finite interval certificates · R398` The table gives selected thresholds. A range includes both endpoints. At $p=14{,}897$, for example, degree 892 falls short of half and degree 901 suffices.

| $p$ | $N$ | 5% | 10% | 25% | 50% |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1009 | 126 | 3 | 3 | 16 | 45 |
| 1013 | 127 | 3 | 4 | 27 | 71 |
| 1973 | 247 | 5 | 10 | 41 | 114–115 |
| 3881 | 485 | 5 | 16 | 81 | 238–241 |
| 7537 | 942 | 8 | 23 | 136 | 423–427 |
| 14797 | 1850 | 16 | 58 | 337 | 856–864 |
| 14897 | 1862 | 12 | 66 | 341 | 893–901 |

Across all 18 primes, degree 16 sufficed for 5%. At the 14 sampled primes from $1973$ through $14{,}897$, the first degree for half the gain was greater than $44.3\%$ and at most $49.7\%$ of $N$. Since $N$ is about $p/8$, these observations raise a question about growth. Does half the gain continue to require a degree proportional to $p$? The sample leaves that question open.

The R398 review independently checked all 194 saved witnesses using Arb interval arithmetic. The download contains the degree bounds for the eight primes used to fit models and the ten held out for comparison.

{span .paley-sources}`[Degree thresholds for all 18 primes (JSON)](./assets/degree-brackets.json)`

(degree-family)=
## Which polynomials are allowed?

For a prime $p\equiv1\pmod4$, let $Q$ be the nonzero squares and $\chi$ the quadratic character. On $Q$ put $s(x)=\chi(1-x)$ and $D_-=\{x:s(x)=-1\}$. Use the counting Fourier transform $F$ on $Q$, with inverse normalized by $1/|Q|$. Set $X=Fs/\sqrt p$.

Apply a real polynomial $P$ to each entry of $X$, transform back, and keep its contribution only on $D_-$. The precise family is
$$
f=\delta_1+1_{D_-}\bigl(a+F^{-1}P(X)\bigr),
\qquad \deg P\le d.
$$
The constant $a$ and all coefficients may depend on $p$. Require $Ff\ge0$ at every frequency and maximize $(Ff)(0)$. Taking $P=0$ and $a=2/(\sqrt p+1)$ gives the reference value $H$. The count $N$ of inversion classes in $D_-$ is $(p-1)/8$ for $p\equiv1\pmod8$ and $(p+3)/8$ for $p\equiv5\pmod8$.

(degree-ceiling)=
## A conditional bound at low degree

{span .paley-status .status-open}`Conditional · R396–397` Under the inputs below, as $p$ grows through these primes,
$$
2\le d(p)=o(p^{1/6})
\quad\Longrightarrow\quad
M_{d(p)}=H+o(\sqrt p).
$$

This would rule out improving the leading coefficient of $H$ within this degree range. The argument controls the polynomial coefficients and estimates the high Chebyshev modes uniformly in their index. For the remaining fixed modes it uses qualitative convergence, so it gives no rate for the error relative to $\sqrt p$.

The implication uses the corrected R396 argument and three external inputs. The hypergeometric irreducibility and monodromy assumptions (E2) still need a source check. The fixed even-mode law and bounds (E4) received preliminary review. The convolution and trace estimates (E5) received an initial source reading, with further verification pending. The bound leaves larger degrees and unrestricted minus certificates open.

{span .paley-sources}`[Other certificate families](./certificates.md#character-pairs) · [Data and replay](./evidence.md#certified-data) · [Research chronology](./progress.md#r398-degrees) · [Review labels](./about.md#how-to-read)`
