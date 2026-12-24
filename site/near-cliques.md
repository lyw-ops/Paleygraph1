---
title: Near-cliques and spectral gaps
short_title: Near-cliques and spectra
description: A robust clique bound for prime Paley graphs and an operator norm bound for every set of at most 1.03 times the square root of the field size.
---

:::{div}
:class: paley-classic-intro

How many edges can a nearly complete subgraph of a Paley graph lose before it can grow to $\sqrt p$ vertices? Counting missing edges gives a bound that also controls arbitrary complex weights on small sets.
:::

Let $p\equiv1\pmod4$ be prime. Write $\chi$ for its quadratic character, with $\chi(0)=0$, and $d=(p-1)/2$. Vertices $x,y\in\mathbb F_p$ are adjacent when $\chi(x-y)=1$. For a nonempty set $A$ of size $m$, let $E(A)$ count **ordered** pairs with $\chi(x-y)=-1$. Thus each missing edge counts twice. Put $\varepsilon=E(A)/m^2$.

{span .classic-meta}`12 December 2026 · Independent AI review of the main bounds · Human review pending`

(near-clique-bound)=
## How large can a near-clique be?

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Near-cliques).` If $m\le d+1$ and $\varepsilon\le 1/2$, then

$$
m^2\bigl(1-2\sqrt{\varepsilon(1-\varepsilon)}\bigr)
\le d+2m.
$$
:::

In particular, for fixed $0\le\varepsilon_0<(2-\sqrt3)/4$, any set with $E(A)\le\varepsilon_0 m^2$ satisfies

$$
m\le \frac{\sqrt p}{\sqrt{2-4\sqrt{\varepsilon_0(1-\varepsilon_0)}}}+O(1).
$$

The size restriction disappears here. For $m>d+1$, a uniformly chosen subset of size $d+1$ has expected error fraction at most $\varepsilon_0$. The theorem would bound that subset by $O(\sqrt p)$, a contradiction for large $p$.

At zero error we recover the leading constant of [Hanson and Petridis](https://arxiv.org/abs/1905.09134). Even at $\varepsilon_0=0.05$ the coefficient of $\sqrt p$ is below $0.942$.

(error-levels)=
### The effect of missing edges

For a fixed upper bound $\varepsilon_0$ on the error, write the conclusion as $m\le c\sqrt p+O(1)$. The coefficient reaches one at $\varepsilon_0=(2-\sqrt3)/4\approx6.70\%$. The table gives $c=(2-4\sqrt{\varepsilon_0(1-\varepsilon_0)})^{-1/2}$ to four decimals.

| Error bound $\varepsilon_0$ | Coefficient $c$ |
| ---: | ---: |
| 0% | 0.7071 |
| 1% | 0.7901 |
| 3% | 0.8712 |
| 5% | 0.9415 |
| 6.70% | 1.0000 |

(small-support-gap)=
## What changes when vertices carry weights?

Let $T_{xy}=\chi(x-y)/\sqrt p$ on the full field. The matrix is real symmetric and $T^2=I-J/p$, where $J$ is the all-ones matrix. Thus its norm is one. Restricting the support of a vector gives a uniform improvement.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Small supports).` For every $A\subseteq\mathbb F_p$ with $|A|\le1.03\sqrt p$ and every complex vector $f$ supported on $A$,

$$
|\langle f,Tf\rangle|\le\frac{199}{200}\lVert f\rVert_2^2.
$$
:::

The bound holds at both ends of the spectrum. The entries of $f$ can have different magnitudes and arbitrary phases. The support bound improves the constant at the square-root scale. The exponent remains $1/2$. The [proof by triangle counts](#triangle-proof) gives the result for all large primes. The [finite check](#finite-gap-check) completes the stated range.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Equal magnitudes and real signs).` Fix $K\ge1/\sqrt2$. For $p\ge17$ and $f$ taking values in $\{-1,0,1\}$ on the field, with at most $\min(K\sqrt p,d+1)$ nonzero entries,

$$
|\langle f,Tf\rangle|
\le \sqrt{1-\frac{1}{4K^2}+\frac{7K}{\sqrt p}}\,\lVert f\rVert_2^2.
$$
:::

At $K=1$ the limiting upper bound is $\sqrt3/2$. The proof allows every fixed $K$, at the cost of a smaller gap as $K$ grows.

These results leave [Conjecture 26](./problem-26.md#the-conjecture) open. The [common neighbourhood](./campaign.md#campaign-target) of $0$ and $1$ has $(p-5)/4$ vertices. The estimates above leave open the case of general weights spread across that set. Over a square field of order $r^2$, the indicator of the subfield has Rayleigh quotient $(r-1)/r$. This explains why it matters that $p$ is prime.

(wronskian-proof)=
## A polynomial proof of the near-clique bound

The idea is to let each missing neighbour cost at most one dimension in a space of polynomials. This lets many polynomials vanish to high order at a vertex even if some neighbours are missing.

### Two polynomial families

Set $\omega(t)=\prod_{y\in A}(t-y)$. For $0\le j<R$, form

$$
P_j(t)=\sum_{y\in A}\frac{s_y y^j}{\omega'(y)}(t-y)^{d+\kappa}.
$$

Use either of the following choices, with $1\le R\le m$ in the first case and $1\le R\le m-1$ in the second.

- **Ordinary pairs.** Take $s_y=1$, $\kappa=m-R$, and subtract $(-1)^\kappa$ from $P_{R-1}$.
- **Signed pairs.** Take arbitrary $s_y\in\{-1,1\}$, set $\kappa=m-1-R$, and keep the polynomials as written.

In both cases $d+\kappa<p$. Lagrange interpolation gives $\sum_y y^i/\omega'(y)=0$ for $0\le i<m-1$ and $1$ at $i=m-1$. In the ordinary case the degrees are therefore $d-R+1+j$, with nonzero leading coefficients. In the signed case the first $m$ coefficients of the powers $(t-y)^{d+\kappa}$ form a Vandermonde matrix times invertible diagonal factors, so the $P_j$ are independent. Here $m-1\le d+\kappa<p$ guarantees the required binomial coefficients are units.

Let $W$ be the Wronskian with derivative orders $0,\ldots,R-1$. A basis of distinct degrees below $p$ gives a nonzero leading coefficient by the Vandermonde determinant of the degrees. Subtracting the derivative orders from their sum gives

$$
\deg W\le
\begin{cases}
 R(d-R+1)&\text{ordinary},\\
 R(d+m-2R)&\text{signed}.
\end{cases}
$$

### Counting the zeros

For $x\in A$ let $\delta_x$ count the $y\ne x$ with $\chi(x-y)\ne s_xs_y$. Modulo $(t-x)^\kappa$, the polynomial space has dimension at most $\delta_x$. Indeed, in every derivative of order $i<\kappa$ replace $(x-y)^d$ by $s_xs_y$. The resulting sum vanishes by interpolation applied to $y^j(x-y)^{\kappa-i}$. The sole degree-$m-1$ term in the ordinary case cancels the subtracted constant. Each exceptional $y$ restores at most one dimension, since its corrections across all derivatives are multiples of the Taylor coefficients of $(t-y)^{d+\kappa}$.

Consequently at least $r_x=(R-\delta_x)_+$ independent polynomials vanish to order $\kappa$ or higher. Choose a basis with distinct vanishing orders at $x$. Its largest $r_x$ orders are at least $\kappa,\ldots,\kappa+r_x-1$, and the others are at least $0,\ldots,R-r_x-1$. Subtracting $R(R-1)/2$ for the derivatives gives

$$
\sum_{x\in A} r_x(\kappa-R+r_x)_+\le\deg W.
$$

Write $\varepsilon=\sum_x\delta_x/m^2\le1/2$, $\gamma=\sqrt{\varepsilon(1-\varepsilon)}$ and $R=\max(1,\lceil\gamma m\rceil)$. The singleton case is immediate. Put $h=0$ for ordinary pairs and $h=1$ for signed pairs. If $m-h<2R$, then $m^2(1-2\gamma)<(2+h)m$. Otherwise convexity and the mean bound $\bar r\ge R-\varepsilon m$ give

$$
m(R-\varepsilon m)(m-h-R-\varepsilon m)\le\deg W.
$$

Divide by $R$ and use $\gamma m\le R\le\gamma m+1$. The identity $(1-\varepsilon/\gamma)(1-\gamma-\varepsilon)=1-2\gamma$ (with the ratio taken as zero at zero error) yields $m^2(1-2\gamma)\le d+2m$ in the ordinary case and $\le d+3m$ in the signed case.

### Passing to a signed vector

Take $s_x=f(x)$ on its support. Dilation by a nonsquare reverses the sign of the quadratic form, so assume it is nonnegative. Write $D=d+3m$ and $u=1-2\gamma$. The unnormalized signed sum $S=\sqrt p\langle f,Tf\rangle$ satisfies

$$
(S+m)^2=m^4 u(2-u),\qquad m^2u\le D.
$$

If $D\le m^2$, monotonicity on $[0,1]$ bounds the squared Rayleigh quotient by $2D/p-D^2/(m^2p)$. If $D>m^2$, the trivial bound $(m-1)^2/p$ suffices. Substituting $m\le K\sqrt p$ gives the third theorem.

(triangle-proof)=
## From directions to a spectral gap

We give a second way to count missing edges. This one keeps track of how often a direction occurs and provides the constants used in the finite check.

### A minor of Rédei remainders

Take $V\subset\mathbb F_p$ with $t=|V|\ge2$, $t^2<p$. Put $L=t(t-1)$ and $j(u)=t^2-|V-uV|$. For integers $k\ge0$ with $2k<L$ we have

$$
\sum_{u\in\mathbb F_p}(k+1-j(u))_+
\le(k+1)(p-L+k-1).
$$

To see this, divide $(X^p-X)X^i$ for $0\le i\le k$ by $\prod_{a,b\in V}(X-a+Yb)$ in $X$. Keep the coefficients in degrees $L-k+1$ through $t^2-1$ as column $i$.

At $Y=0$ the columns are independent. Otherwise some nonzero $D$ of degree at most $k$ gives a remainder $E$ of degree at most $L-k$, with $E\equiv(a-X)D\pmod{(X-a)^t}$ for all $a\in V$. Then $E'D-ED'+D^2$ is divisible by $\prod_a(X-a)^{t-1}$ and has degree below $L$, so it vanishes. The derivative of $(E+XD)/D$ is zero. Its reduced numerator and denominator have degrees below the characteristic, so the quotient is a constant $c$. This forces $(X-a)^t\mid D$ for every $a\ne c$ in $V$, contradicting $\deg D\le k$.

Choose a maximal square minor nonzero at zero. Its entry in row $\ell$ and column $i$ has $Y$-degree at most $p+i-\ell$ by monic division. Summing along permutations of the distinct rows gives the stated degree bound. At $Y=u$ every remainder vanishes on $V-uV$, so the full remainder space there has dimension at most $j(u)$. Constant column operations therefore give at least $(k+1-j(u))_+$ columns vanishing at $u$. Counting the zeros of the minor proves the inequality.

### Counting signs and triangles

Let $B$ count ordered nonsquare differences in $V$. For each nonsquare slope $u$, every fibre of size $s$ under $(x,y)\mapsto x-uy$ contributes $s(s-1)\ge2(s-1)$ ordered collisions. Over all nonsquare slopes the total is $2B(L-B)$, since the two nonzero differences have opposite signs. The minor bound yields

$$
B(L-B)\ge\Phi=(k+1)\bigl(L-(p-1)/2-k\bigr).
$$

Take $t=\lfloor0.99\sqrt p\rfloor$, $k=\lfloor0.24p\rfloor$. For $p>60000$ we have $2k<L$ and $\Phi\ge0.057624p^2-0.7128p^{3/2}>0.06\cdot0.94L^2$. Thus each sign accounts for at least six percent of the ordered distinct pairs. Averaging over $t$-subsets transfers this proportion to every larger set.

For each $a\in A$ send $x\ne a$ to $(x-a)^{-1}$. The character of a difference in this chart is $\chi((a-x)(x-y)(y-a))$. Summing the sign bound over anchors therefore controls the third trace of $T_A$, the principal submatrix on $A$. Write $v=|A|$. If $v\ge t+1$,

$$
|\operatorname{tr}T_A^3|\le
0.88\frac{v(v-1)(v-2)}{p^{3/2}}
\le0.88\cdot1.03^3<0.962.
$$

But $b=\operatorname{tr}T_A^2=v(v-1)/p\le1.03^2$. An eigenvalue of magnitude $u>0.995$ would force $v\ge t+1$ and

$$
|\operatorname{tr}T_A^3|\ge u^3-(b-u^2)^{3/2}>0.966,
$$

since the sum of the absolute cubes of the other eigenvalues is at most their squared mass to the power $3/2$. This contradiction proves the bound for large primes.

(finite-gap-check)=
### The remaining primes

For $p\le60000$ replace $0.88^2$ by the upper bound $1-4\max(0,\Phi)/L^2$ on the squared sign imbalance. The largest allowed $v$ gives the largest upper bounds for both traces. Smaller sets with $v\le t$ satisfy the second-trace test directly. This Python check uses integer arithmetic only. It evaluates the inequalities for every eligible prime in the range without sampling vertex sets.

```python
from math import isqrt

for p in range(5, 60001, 4):
    if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
        continue
    v = isqrt(10609 * p // 10000)
    if 40000 * v * (v - 1) <= 39601 * p:
        continue  # The second trace alone suffices.
    t = isqrt(9801 * p // 10000)
    L = t * (t - 1)
    a = L - (p - 1) // 2
    k = max(0, min((L - 1) // 2, (a - 1) // 2))
    assert t >= 2 and 2 * k < L
    phi = max(0, (k + 1) * (a - k))
    triangles = v * (v - 1) * (v - 2)
    assert 0 <= L**2 - 4 * phi
    assert (1000 * triangles)**2 * (L**2 - 4 * phi) < (
        966**2 * p**3 * L**2
    )
```

(twisted-sums)=
## An application awaiting review

{span .paley-status .status-open}`Provisional deduction` The following application of the signed bound has yet to receive independent review. It concerns the [twisted sums studied earlier](https://github.com/lyw-ops/Paleygraph1/blob/91328198d0256f567d7210e5e8de8f96762d47c8/research/twisted-coset-defect-40.md).

Let $B$ be an even-order subgroup of the nonzero squares, $b=|B|\le C\sqrt p$ with $C\ge1$ fixed, and $\eta$ its order-two character. Uniformly for $a\in\mathbb F_p^\times$, the proposed bound is

$$
\frac{1}{\sqrt p}\left|\sum_{x\in B}\eta(x)\chi(1-ax)\right|
\le\sqrt{1-\frac1{16C^2}}+o(1).
$$

Let $f(x)=\eta(x)$ on $B$ and $g(ax)=\eta(x)$ for $x\in B$, extending each by zero. Changing variables in the double sum gives $\langle f,Tg\rangle=b\sum_{x\in B}\eta(x)\chi(1-ax)/\sqrt p$. If the cosets differ, $f+g$ and $f-g$ each have $2b$ nonzero entries of magnitude one. Apply the third theorem with $K=2C$ to both vectors and subtract the two quadratic forms. Their difference is $4\langle f,Tg\rangle$. If the cosets coincide, $g=\pm f$ and the same bound follows directly.

{span .classic-meta}`[All side results](./side-results.md) · [The open spectral question](./campaign.md#campaign-target) · [Problem 26](./problem-26.md)`
