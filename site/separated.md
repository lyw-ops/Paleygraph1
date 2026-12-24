---
title: When small entries control the theta bound
short_title: The separated row bound
description: A sharp upper coefficient for a class of Paley theta rows, the role of near-cliques, and the missing estimate for an unrestricted optimum.
---

:::{div}
:class: paley-classic-intro

Can a collection of tiny entries change the leading term of a theta bound? In one feasible row every positive entry away from the identity tends to zero, yet together they contribute about $\sqrt p/2$. The bound isolates where this sum enters.
:::

{span .paley-status}`R410 · Restricted upper bound` The argument uses the prime [near-clique estimate](./near-cliques.md#near-clique-bound). It does not depend on the external hypotheses in the [projective spectral estimate](./progress.md#r409-gap). Human review is pending.

(separated-example)=
## Many small terms

Let $p\equiv1\pmod4$ be prime, $t=\sqrt p$ and $Q$ the group of $n=(p-1)/2$ nonzero squares. Write $s(x)=\chi(1-x)$ for the quadratic character evaluated at $1-x$, and $D_\pm=\{x\in Q:s(x)=\pm1\}$.

In the [plus program](./problem-26.md#two-complementary-linear-programs) a row $f$ is real, satisfies $f(x)=f(x^{-1})$, has $f(1)=1$, vanishes on $D_-$ and has nonnegative counting Fourier transform $y=\widehat f$. The objective is $V=y(0)=\sum_{x\in Q}f(x)$. The maximum is $\vartheta_+$.

Take
$$
g=\delta_1+\frac{2}{t+1}1_{D_+}.
$$
At nonzero frequencies $\widehat g(k)=(t+\widehat s(k))/(t+1)\ge0$, since $|\widehat s(k)|\le t$. There are $(p-5)/4$ points in $D_+$. Their total contribution is $(p-5)/(2(t+1))\sim t/2$.

(separated-bound)=
## A bound for one separated level

Choose $K\ge1$ real and $L\ge0$ integral, possibly depending on $p$, with
$$
K^2\log(2K(L+1))=o(\log t).
$$
For $x\ne1$ classify the **scaled** entries as follows.

| Class | Test |
| --- | --- |
| Strong | $\lvert Kf(x)-1\rvert\le 1/(100K)$ |
| Weak | $Kf(x)\le 1/(2K)$ |
| Exceptional | All remaining entries, at most $L$ of them |

Every negative entry is weak. Only the positive weak entries contribute to the error term, in the **original** scale,
$$
W=\sum_{\substack{x\ne1\\ Kf(x)\le1/(2K)}}\max(f(x),0).
$$
With $K=1$ the row $g$ above has no exceptional entries for large $p$, but $W/t\to1/2$.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(R410).` Along any sequence of feasible plus rows satisfying this separation as $p\to\infty$, the number $d$ of strong entries and the objective satisfy
$$
d\le(\sqrt2+o(1))t,\qquad
V\le\frac{t}{\sqrt2}+W+o(t).
$$
:::

- If $W=o(t)$, the upper coefficient is $1/\sqrt2$, the one predicted by [Conjecture 26](./problem-26.md#the-conjecture).
- To stay a fixed fraction below $t$, it suffices that $\limsup W/t<1-1/\sqrt2\approx0.292893$.

**What is open?** We do not know whether for every large prime we can choose an optimal row with this separation and sufficiently little weak positive mass. An optimum may have several positive levels, or too much mass at the small ones. Even an upper bound with the conjectured coefficient would leave the [matching lower bound](./obstacles.md#sharp-comparison) to prove.

(separated-proof)=
## Two groups share the Fourier mass

Join distinct $x,z\in Q$ when $Kf(x/z)$ is strong. Such a pair has $\chi(x-z)=1$ because $z$ is a square and $f$ vanishes on $D_-$. Multiplication by elements of $Q$ preserves this graph. Its neighbors at $1$ are exactly the strong entries.

The [cover argument below](#separated-cover) gives at most two subgroups $H_i$ of $Q$ covering all but $o(t)$ of these neighbors. Put $D=K^2(L+1)=t^{o(1)}$. Each subgroup has size $h_i>100D n^{1/3}$, each point misses at most $30D$ other points in its subgroup, and two distinct subgroups intersect in at most $61D$ points.

**The size of a subgroup.** Its fraction of missing ordered Paley edges is at most $30D/h_i=o(1)$. The [Wronskian bound](./near-cliques.md#wronskian-proof) therefore gives
$$
h_i^2(1-o(1))\le n+2h_i,\qquad
h_i\le(1/\sqrt2+o(1))t.
$$
Adding the two sizes proves the bound on $d$. To bound $V$ we need to avoid paying both sizes in full.

**How the Fourier mass is shared.** Since $\sum_k y(k)=n$, the weights $\mu(k)=y(k)/n$ form a probability distribution. Write $P_i=H_i^\perp$ for the characters that are identically one on $H_i$. Orthogonality gives
$$
\sum_{x\in H_i} f(x)=h_i\mu(P_i).
$$
The square of the full field matrix $(\chi(x-z)/t)$ is $I-J/p$, with $J$ the all-ones matrix. Its restriction to $Q$ has eigenvalues $\widehat s(k)/t$, hence $|\widehat s(k)|\le t$. Transforming $sf=f-\delta_1$ gives $y(k)-1=\sum_j\mu(j)\widehat s(k-j)\le t$.

If both subgroups occur, $P_1\cap P_2$ annihilates their product. Thus
$$
\mu(P_1\cap P_2)
\le\frac{(t+1)|H_1\cap H_2|}{h_1h_2}
=o(1).
$$
The two weights sum to at most $1+o(1)$. Also $|f|\le1$ by Fourier inversion. This bounds the error from counting the intersection twice, the $L$ exceptional entries and the uncovered strong entries by $o(t)$ in total. The remaining positive contribution is at most $W$. Consequently
$$
V\le W+\sum_i h_i\mu(P_i)+o(t)
\le W+t/\sqrt2+o(t).
$$

(separated-cover)=
## Where the subgroups come from

**Enlarging a clique.** The matrix $Kf(x/z)$ is positive semidefinite by Fourier positivity. Take real Gram vectors $b_x$ of squared norm $K$. Put
$$
\begin{aligned}
e&=1/(100K), & \ell&=1/(2K),\\
h&=\lceil1000D\rceil, & R&=\lceil1000K^2 h\rceil.
\end{aligned}
$$
For a strong clique $S$ of size $R$, let $a_S$ be its mean vector and $A_S$ the set of vertices with at least $h$ neighbors in $S$. This includes $S$ itself.

For disjoint subsets $I,J$ of $S$ of size at least $h$, the mean vectors satisfy $\|a_I-a_J\|^2\le4e+2K/h\le0.042/K$. If a vertex in $A_S$ has at least $h$ nonneighbors in $S$, split $S$ into its neighbors and the rest. The inner products of $b_x$ with the two means are respectively at least $1-e$ and at most $\ell+K(L+1)/h\le0.501/K$. Their difference exceeds $\sqrt{0.042}$, contradicting Cauchy–Schwarz. Hence fewer than $h$ points are missed. Averaging gives
$$
\langle b_x,a_S\rangle
\begin{cases}
\ge 1-0.012/K & x\in A_S,\\
\le 0.51/K & x\notin A_S.
\end{cases}
$$

**Few missing edges.** For $Z\subseteq A_S$ of size $m$, expanding the square gives
$$
\left\|\sum_{z\in Z}(b_z-a_S)\right\|^2
\le5mK(L+1)+0.05m^2/K.
$$
Indeed $\|a_S\|^2\le1+0.011/K$, so each nonexceptional off-diagonal inner product of residuals is at most $0.05/K$. Each remaining pair costs at most $5K$. For $x$ inside $A_S$, take $Z$ to be its weak neighbors there, excluding $x$. For $x$ outside, take its strong neighbors there. In either case the residuals have inner products with $b_x$ of one sign and magnitude at least $0.48$. Thus $0.48^2m^2\le5mD+0.05m^2$. Including exceptional pairs, an insider misses at most $30D$ others and an outsider meets at most $30D$ neighbors. Applying both estimates to a vertex in the difference shows that distinct enlargements intersect in at most $61D$ points.

**Coverage.** Keep one center per distinct enlargement. For two such sets, averaging over their seeds gives
$$
\begin{aligned}
\langle a_S,a_T\rangle
&\le\ell+\frac{(1+e)30D+K(L+61D)}R\\
&\le0.51/K.
\end{aligned}
$$
Here at most $61D$ points of $S$ are in $A_T$, and the rest obey the outsider bound. If $r$ enlargements contain $x$, projecting the sum of their centers onto $b_x$ gives $(0.988^2-0.51)r^2\le1.011Kr$. Hence $r\le3K$.

Among the neighbors of $x$, an independent set of $m$ vertices with no exceptional pairs has $m^2(1-e)^2\le K(mK+m^2\ell)$ by projecting their sum onto $b_x$. Thus $m\le3K^2$. Put $b=\lceil3K^2\rceil+1$. From $(L+1)\binom{R+b}{b}$ neighbors we can greedily select $\binom{R+b}{b}$ with no exceptional pairs. The elementary Ramsey bound then gives an $R$-clique. Its enlargement contains $x$ and the clique. So fewer than $(L+1)\binom{R+b}{b}=t^{o(1)}$ neighbors can remain uncovered, by the growth condition on $K,L$.

**From sets to subgroups.** For an enlargement $A$ with multiplicative stabilizer $P$, its translates contribute $n|A|/|P|$ incidences, at most $3Kn$. When $|A|>100D n^{1/3}$ this forces $|P|>61D$ for large $p$. Translates are unions of $P$-cosets, so two that meet must coincide. Hence $A$ is one coset and is a subgroup when it contains $1$.

Three such subgroups through $1$ would have orders dividing $n$ with pairwise greatest common divisors at most $61D$, since $Q$ is cyclic. Their least common multiple would be at least the product of their orders divided by the product of the three pairwise greatest common divisors, exceeding $n$. At most two remain. All smaller enlargements through $1$ together cover at most $300KD n^{1/3}=o(t)$ points. This proves the cover.

{span .paley-sources}`[Near-clique proof](./near-cliques.md#wronskian-proof) · [Other approaches](./routes.md) · [The later fixed-height result](./reflections.md#fixed-height)`
