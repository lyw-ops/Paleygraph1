---
title: How many large entries can survive?
short_title: Reflected ratios
description: A conditional bound for repeated quotients after reflection and its application to signed Paley theta rows at fixed heights.
---

:::{div}
:class: paley-classic-intro

At $p=257$, take the subgroup of order $16$ in the nonzero squares. Keep the seven elements $x$ for which $1-x$ is also a nonzero square. Among the $42$ ordered pairs with $x\ne y$, the ratio $(1-x)/(1-y)$ takes $38$ values once and two values twice. How much mass can repeated ratios carry in general?
:::

{span .paley-status .status-open}`Conditional result · R421 and R429` A counting estimate for sets with few quotients gives a restriction on any sequence approaching the [Hoffman coefficient](./obstacles.md#fixed-gap). The counting step and its application require different external estimates. Human review is pending.

(ratio-tail)=
## Counting reflected ratios

Let $p$ be prime. Fix $C>0$ and $K\ge1$. Take a nonempty set $B\subseteq\mathbb F_p\setminus\{0,1\}$ with
$$
m=|B|\le C\sqrt p,\qquad |B/B|\le Km,
$$
where $B/B$ is the set of quotients of elements of $B$. Write $r(u)$ for the number of ordered pairs $(x,y)\in B^2$ satisfying $1-x=u(1-y)$. We omit $u=1$, which accounts for all $m$ diagonal pairs.

**Incidence assumption.** Use [Lewko, Theorem 1, version 3](https://arxiv.org/abs/2609.27023v3) in the following form. For any set $P$ of points and $\ell$ distinct affine lines in the prime plane, with no cutoff on their sizes, assume the incidence count satisfies
$$
I\le 3(|P|\ell)^{2/3}+|P|+\ell+|P|\ell/p.
$$

Under this assumption, for every real $R\ge1$, the set $U_R=\{u\ne0,1:r(u)\ge R\}$ satisfies
$$
|U_R|\ll_{C,K}\frac{m^2}{R^2},\qquad
\sum_{u\in U_R}r(u)\ll_{C,K}\frac{m^2}{R}.
$$
In the opening example the second sum is four at $R=2$.

(ratio-lines)=
## Why repeated lines matter

For each $u\in U_R$ and $a,b\in B$, scale the coordinates independently by writing $X=x/a$ and $Y=y/b$. The equation becomes a line
$$
\alpha X+\beta Y=1,\qquad
\alpha=\frac{a}{1-u},\quad \beta=\frac{-ub}{1-u}.
$$
Several triples $(u,a,b)$ can produce the same line. Let $\ell$ count distinct lines. Use the grid $P=(D\cup V)^2$, where $D=B/B$ and $V=\{1/a:a\in B\}$.

- Each line contains at least $R$ points of $D^2$, so $R\ell\le I$.
- Every triple producing a given line gives a point $(1/a,1/b)$ on it in $V^2$. From the point and line one recovers $a,b$ and $u=1-a/\alpha$. Hence $m^2|U_R|\le I$.

Apply these two inequalities separately. For $2(1+(K+1)^2C^2)\le R\le m$, we have $|P|\le(K+1)^2m^2$. The last two terms of the incidence bound together are at most $R\ell/2$. This gives $\ell\ll_{C,K}m^4/R^3$. Substitution back into the incidence bound gives the count estimate. At bounded $R$ use $\sum_u r(u)=m^2$, and for $R>m$ the set is empty. Summing the count bound over successive doubled thresholds gives the mass bound.

(fixed-height)=
## From sets to signed rows

Take primes $p\equiv1\pmod4$, put $t=\sqrt p$, and let $f$ be a [feasible plus row](./problem-26.md#two-complementary-linear-programs) on the nonzero squares $Q$. Suppose that $Y=\sum_Q f$ satisfies $Y/t\to1$ at any rate. The entries of $f$ may have either sign.

**Additional assumptions.** Use the Jacobi angle discrepancy and trace bounds from [Xi, version 1, Theorem 1.1 and Lemma 2.2](https://arxiv.org/abs/1809.04286v1). The discrepancy sum omits the trivial and quadratic lifts. The trace bound is used only away from $0,1$, with disjoint lists of $j$ trivial and $j$ quadratic characters. Both these inputs and the incidence bound above remain assumptions in this account.

**Conclusion under these assumptions.** For every fixed $b>0$,
$$
\#\{x\in Q:|f(x)|\ge b\}=o(t).
$$
Consequently any $O(t)$ sites carry $o(t)$ absolute mass and $M_4=\sum_Q f^4=o(t)$.

**Proof idea.** If at least $dt$ entries exceeded a fixed height in absolute value for fixed $d>0$, [R421](./progress.md#r421) would extract a set $B$ of one sign with size comparable to $t$ and $|B/B|=O(t)$. Delete the identity. The support condition puts $1-B$ inside $Q$.

Reflect the full row by $x\mapsto1-x$ after extending it by zero, then remove the entry at zero. Its restriction to $1-B$ has correlations bounded in absolute value by $r(u)$. The argument approximates the **full** reflected row and pairs it with that restriction. It needs no approximation hypothesis on the restriction itself.

The count estimate gives a truncated second moment of order at most $m^2\log(2R)$ away from the diagonal. The mass estimate controls the larger correlations. With the Xi bounds, the resulting normalized quadratic form on the restriction is bounded in the prime limit by a constant times
$$
M^{-1/2}+M^{-1/4}\sqrt{\log(2R)}+\sqrt M/R
$$
for a fixed smoothing power $M$ and threshold $R$. Set $R=M$ and let $M$ grow **after** taking the prime limit. Positivity and Cauchy–Schwarz then give $\sum_B f^2=o(t)$, contradicting $b^2|B|$ as a lower bound.

(signed-limit)=
## What remains open

The height $b$ must stay fixed as $p$ grows. If $\sum_Q |f|=O(t)$, splitting at height $b$ and then letting $b$ decrease gives $m_2=\sum_Q f^2=o(t)$. Without that extra bound, high energy can still be spread among small entries of both signs.

The [signed correlation question](./obstacles.md#high-energy) asks for a bound on the actual weighted row. The estimate for $B$ alone does not supply it. The [diffuse case](./obstacles.md#diffuse) and [both sharp bounds](./obstacles.md#sharp-comparison) remain open.

{span .paley-sources}`[Chronology](./progress.md#r429) · [Local positivity tests](./local-tests.md) · [Review scope](./about.md#how-to-read)`
