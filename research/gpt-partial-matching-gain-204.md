# R204 — Partial matchings and growing-degree algebraic curves

Fresh GPT research draft. The unrestricted fixed-proportion prime matching question remains open.

Let $q$ be an odd prime power congruent to 1 modulo 4, $Q$ its nonzero squares, $n=(q-1)/2$, and $H=P_q[Q]$. A partial matching $M$ in $Q^2$ uses every row and column at most once. It is an independent set in $H\boxtimes H$ precisely when no two distinct words have both differences square. Two nonsquares are allowed. In this report $m=|M|$.

## An explicit extra word for every eligible field

Choose $a$ nonsquare and the line $y=ax+1$. For $x\in Q$ the condition $y\in Q$ is exactly that $y\in Q$ and $y-1$ is nonsquare. There are $n/2$ such $y$: the local degree of 1 is $(q-5)/4=n/2-1$, and $1$ itself has difference zero. The line reverses all nonzero signs and hence gives a matching. The column $1$ is unused. Choose any unused row $u\in Q$ and add $(u,1)$. Its second-coordinate difference with every old word is nonsquare. This constructs exactly $n/2+1=(q+3)/4$ words, including at $q=5$. Thus $\vartheta(H)\ge\sqrt{q+3}/2$ and $\vartheta(\overline H)\le(q-1)/\sqrt{q+3}$. This improvement over the bare affine construction has vanishing relative size. For a hypothetical $m\ge(1/2+\epsilon)n$, transitivity and theta multiplicativity would give $\vartheta(\overline H)/\sqrt p\le\sqrt{(1-1/p)/(1+2\epsilon)}$ at precisely the primes in the hypothesis.

## A cross estimate from the one-sided sign rule

For arbitrary submatchings $A,B\subset M$ of sizes $k,b$, write $h=|A\cap B|$ and let $D$ count the ordered double nonsquares in $A\times B$. Put $L_{zw}=\chi((x_z-x_w)(y_z-y_w))$. Coordinate equality between two different words is impossible. Summing the two signs and their product separately gives
$$
 2D=-\sum_{z,w}(\chi(x_z-x_w)+\chi(y_z-y_w)),\qquad
 \sum_{z,w}L_{zw}=-kb+h+2D.
$$
The field character matrix has squared Gram $qI-J$. Each coordinate projection is injective, so $D\le\sqrt{qkb}$. For $A=B=M$ this says that scaling one output coordinate by a nonsquare makes the signs agree except on at most $\sqrt q\,m$ ordered pairs. It also yields, even for disjoint submatchings of very unequal size,
$$
 kb\le h+2\sqrt{qkb}+\left|\sum_{A\times B}L_{zw}\right|. \tag{1}
$$

## Intersection theorem on the prime plane

**Theorem.** For all sufficiently large primes $p\equiv1\pmod4$, let $m\ge n/2+2$. There is an absolute constant $K$ such that for every nonzero plane polynomial $F$ over $\mathbb F_p$ of total degree $D\ge1$,
$$
 |M\cap Z(F)|\le K D^2\sqrt p.                                      \tag{2}
$$
More precisely, if $d_i,g_i$ are the degrees and geometric genera of the absolutely irreducible components defined over $\mathbb F_p$, then in the range $D=o(\sqrt p)$ the bound is
$$
 O\!\left(D^2+\sqrt p\sum_i(g_i+d_i)\right).                          \tag{3}
$$
A fixed fraction of such a matching requires degree $\Omega(p^{1/4})$ for general plane curves. For curves whose field-defined components all have genus zero it requires degree $\Omega(\sqrt p)$. In particular, for $2\le D=o(p^{1/4})$ the maximum size of a matching *contained* in a curve of degree at most $D$ is eventually **exactly $n/2+1$**. The construction is contained in $(y-ax-1)(y-1)=0$. This conclusion also holds up to $D=o(\sqrt p)$ in the genus-zero class, which includes unions of varying rational graphs. The curves and their coefficients may change with the prime.

### Summing over a component against external words

First take an absolutely irreducible field-defined component $X$ of degree $d<p$ on which both coordinate functions are nonconstant. Choose the $x$-projection with degree $e=\deg_y F_X\ge2$ when possible (exchange coordinates if needed). A component with both projection degrees one has $y$ a Möbius function of $x$ and will also be treated below. The primitive irreducible equation $F_X$ in $\mathbb F_p[x,y]$ is separable in $y$: $0<e<p$. Delete at most $O(d^2)$ values of $x$ over the algebraic closure, the zeros of the $y$-leading coefficient and of $\operatorname{Res}_y(F_X,\partial_yF_X)$. The resultant is nonzero and its Sylvester determinant bounds its $x$-degree by $2d^2$. All remaining fibres consist of $e$ distinct finite affine points, each smooth with $x-u$ a uniformizer there. This removes at most $O(d^2)$ words from *each* submatching by injectivity, even if a discarded row contains a singular point. Scalar multiplicities of components will never be used.

Let $A$ consist of the remaining words on $X$, $k=|A|$. Take as probes $B$ all words of $M$ in the remaining rows if $e\ge2$. For a Möbius component take only the remaining words **outside** $X$. For each probe $w=(u,v)$ choose one point $P_w=(u,t_w)$ of the fibre with $t_w\ne v$, over the algebraic closure. If $e\ge2$ there is always one, even for $w$ on the component. For a Möbius graph this step uses $w\notin X$. On the smooth projective normalization $Y$ consider $f_w=(x-u)(y-v)$. At $P_w$ it has valuation one. For any other probe $z=(u',v')$ its factor $f_z$ is nonzero and regular at $P_w$ unless $v'=t_w$, since $u'\ne u$. There is at most one such $z$ per $w$ by injectivity of column labels, including the possibility of no rational label $t_w$. Together with $z=w$, at most $2b$ ordered pairs of probes are exceptional. For all other pairs $f_w f_z$ has an odd valuation and so is geometrically nonsquare. No assertion about the remaining valuations is needed.

Take $Y^\circ$ to omit the poles of $x,y$. For a nonexceptional pair,
$$
 \left|\sum_{P\in Y^\circ(\mathbb F_p)}\chi(f_w(P) f_z(P))\right|
       \ll (g+d)\sqrt p,\qquad g=g(Y).                                  \tag{4}
$$
Indeed each coordinate map has degree at most $d$ by the generic fibre count. The zeros and poles of the four factors have total support at most $8d$. The quadratic cover $s^2=f_w f_z$ on $Y$ is geometrically connected by the odd valuation and is tame in odd characteristic. Its smooth projective model has genus $2g-1+r/2$ with $r\le8d$ geometric points of odd valuation. Away from zeros and poles the number of rational points above a rational point is $1+\chi(f_w f_z)$. At the omitted zeros or poles the adjustment is $O(d)$, including the poles removed in defining $Y^\circ$ even if orders cancel. Subtract the Hasse–Weil point counts for the two smooth curves to get (4). For an exceptional pair the trivial bound is $p+1+2g\sqrt p$. These estimates also handle singular curves, as the summation takes place on the smooth normalization. [Hasse–Weil bound](https://doi.org/10.1016/j.ffa.2014.09.008) · [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)

Each point of $A$ has its own rational lift in $Y^\circ$. Complete the nonnegative variance after Cauchy–Schwarz, expanding it over all ordered probe pairs. With absolute implied constants,
$$
 \left|\sum_{A\times B} L\right|^2
 \le k\sum_{P\in Y^\circ(\mathbb F_p)}
                \left(\sum_{w\in B}\chi(f_w(P))\right)^2
 \ll k\{b(p+g\sqrt p)+(g+d)\sqrt p\,b^2\}.                             \tag{5}
$$
No restriction on the algebraic complexity of $B$ occurs. In (1), $h\le\sqrt{kb}$. For positive $k,b$, division by $b\sqrt k$ and then squaring, absorbing $g\sqrt p/b$ into $(g+d)\sqrt p$, gives the quantitative inequality
$$
 k\ll p/b+(g+d)\sqrt p.                                                  \tag{6}
$$
For a non-Möbius component $b\ge m-O(d^2)$. If $d^2\le c p$ for a sufficiently small absolute $c>0$ we have $b\gg p$ and consequently
$$
 |M\cap X|\ll d^2+(g+d)\sqrt p.                                          \tag{7}
$$
When $D=o(\sqrt p)$ this holds simultaneously for every such component, uniformly along the growing primes. A vertical or horizontal component contains at most one word.

### Rigidity at a Möbius component

For a Möbius graph $y=f(x)$ of degree at most two in the plane, let $k_0=|M\cap X|$ and $b_0=m-k_0$. The row deletion in (6) costs only $O(1)$. Consequently, for a sufficiently large absolute $C$, $k_0>C\sqrt p$ implies $b_0=O(1+p/k_0)=O(\sqrt p)$, including the possibility that no regular probes are left. Then $k_0=m-O(\sqrt p)\gg p$, so a second application gives **$b_0=O(1)$**. This pinning uses words from the whole matching. It addresses contributions spread over other components without summing all pairs of components separately.

We now classify the Möbius functions that can have $k_0\ge n/2-O(1)$. Write $f(x)=(A x+B)/(C x+E)$ and $\Delta=AE-BC\ne0$. For any two finite distinct inputs away from the pole the sign of the output difference equals the input sign times $\chi(\Delta)\chi(Cx+E)\chi(Cx'+E)$. If all four entries of the matrix are nonzero, the roots of $x,Ax+B,Cx+E$ are distinct. In either denominator-sign class $\sigma$, input-output admissibility requires precisely the three fixed signs $+1,\sigma,\sigma$ for these three factors. Counting by product expansion and the one-variable Weil bound gives at most $p/8+O(\sqrt p)$ inputs per class. If $\chi(\Delta)=1$, within each class all input differences must be nonsquares. Each such independent set has size at most $\sqrt p$, by the same character matrix bound on the centered indicator (or $1+\sqrt p$ without centering). If $\chi(\Delta)=-1$, all *cross*-class input differences must be nonsquares. The character matrix bound gives $k_+ k_-\le p$ and hence a smaller part of size at most $\sqrt p$. Altogether $k_0\le p/8+O(\sqrt p)$, incompatible with $k_0\ge n/2-O(1)$ for growing primes.

If an entry is zero, inversion of either the input or output interchanges the columns or rows of the matrix. Inversion on $Q$ preserves every difference sign since $-1$ and all products of two labels are squares. Move a zero to position $C$ to reduce to $y=ax+s$. For square $a$ an independent matching on the line has at most $\sqrt p$ words. For nonsquare $a$ and $s=0$, the line has no words in $Q^2$. In the remaining case $s\ne0$, scale the output by $s^{-1}$ when $s$ is square. If $s$ is nonsquare, exchange the coordinates first: the new intercept $-s/a$ is square. These operations preserve both matching and independence. Thus normalize to $y=ax+1$ with $a$ nonsquare.

The full local part $L_0$ of this line has size $n/2$. Every outsider $(u,v)\in Q^2$ with $v\ne1$ conflicts with $p/16+O(\sqrt p)$ words of $L_0$, uniformly. Indeed the four linear factors $x,ax+1,x-u,ax+1-v$ must all have positive sign for a strict edge in each coordinate. The roots $0,-1/a,u,(v-1)/a$ are distinct: $u\ne-1/a$ since the latter is nonsquare, $v\notin\{0,1\}$, and the outsider is off the line. The character expansion with the roots removed gives the count. If $b_0=O(1)$ and $m\ge n/2+2$, then $L_0$ lacks at most $O(1)$ of its words in $M$. No outsider with $v\ne1$ can then belong to $M$. Column 1 holds at most one word, giving $m\le n/2+1$, a contradiction. We have proved $|M\cap X|\ll\sqrt p$ for *every* Möbius graph when $m\ge n/2+2$. The additional word in the construction meets this classification sharply.

### Reducible curves and growing parameters

Factor $F$ geometrically after dropping repeats. For any component not defined over the base field, each rational point also lies on a distinct Frobenius conjugate component. Bézout gives at most $d_i^2$ such points on this component and at most $D^2$ in total. For a base-defined component assign its rational words to it or just sum the upper bounds, which permits coincidences between components. Combining (7) with the Möbius and constant-coordinate cases proves (3). Since a degree-$d$ plane component has $g\le(d-1)(d-2)/2$, the sum of $g_i+d_i$ is $O(D^2)$. For (2) it is enough to prove the nontrivial case $D<p^{1/4}$, when the projections used above are separable and $D^2\le\sqrt p$. For larger $D$, $m\le n<p$ proves (2) directly. For (3) any fixed sufficiently small $c$ and $D^2\le cp$ work, proving the stated degree lower bound for the rational class as well. No inseparable or unbounded-degree assertion is inferred over fixed positive characteristic. [Plane-curve arithmetic genus](https://stacks.math.columbia.edu/tag/0BYD)

## Monomial graphs with no degree bound

There is also an obstruction outside the increasing-degree range in (2). Let $q\ge13$ be any eligible odd prime power and $e$ an arbitrary integer, interpreted modulo $n$ on $Q$. Every independent matching on $y=c x^e$ has at most $n/2$ words. For $c\notin Q$ there are no admissible outputs (this includes $c=0$). For $c\in Q$ and $\gcd(e,n)>1$ there are at most $n/2$ distinct outputs. It remains to consider units $e$ and $c\in Q$.

If the domain $S$ has more than $n/2$ elements, then $S\cap t S$ is nonempty for all $t\in Q$. Write $s(t)=\chi(1-t)$. For $t\ne1$ two distinct words with row ratio $t$ have difference signs $s(t),s(t^e)$, since the two base coordinates are squares. Independence thus forbids $s(t)=s(t^e)=1$ for *every* $t\ne1$. The positive set has size $n/2-1$ and the negative set $n/2$. As exponentiation permutes $Q$, there must be exactly one ratio having both signs negative. The unit $e$ is odd, so $-1$ is fixed. If $s(-1)=1$ there is already a forbidden ratio. Otherwise $-1$ is the unique double negative and
$$
 s(t^e)=-s(t)\qquad (t\ne 1,-1).                                         \tag{8}
$$
Take $t$ of order $n\ge6$. Apply (8) at $t,-t,t^2$, all different from $\pm1$. The identity $s(t)s(-t)=s(t^2)$ and the oddness of $e$ give $s((t^2)^e)=s(t^2)$ by multiplying the first two instances, contrary to the third. This argument uses the exact one-sided prohibition, including the permissible double negative.

In fact a positive fraction of all ratios force conflicts for every unit exponent. Put $a(t)=s(t)s(t^e)$ for $t\ne1$ and let $F_e=\{t:s(t)=s(t^e)=1\}$. For each of the $n-2$ choices $t\ne\pm1$ the exact identity $a(t)a(-t)=a(t^2)$ requires a positive sign among these three entries. Every positive entry can occur at most four times when the triples are counted with multiplicity (once in each of the first two slots and at most twice in the third). Therefore $|\{t:a(t)=1\}|\ge(n-2)/4$. The negative class of $s$ is larger than the positive class by one, so the number of double negatives equals $|F_e|+1$. It follows that $|F_e|\ge(n-6)/8$. A domain of size $k>n/2$ on this full graph has at least $(2k-n)|F_e|$ ordered conflicting pairs. This gives a quadratic number of conflicts for a fixed excess even as the exponent varies without restriction.

For $y=c x^e+b$ with $b\ne0$ and $c\ne0$ the same $n/2$ upper bound holds by symbol counting alone. A nonunit has at most $n/2$ image symbols. A unit maps onto a translate of either square class when its full domain is $Q$. Its intersection with $Q$ has at most $n/2$ elements by the local two-shift counts: $|Q\cap(b+Q)|=(q-3-2\chi(b))/4$, and the translate of the nonsquares contributes the other elements of $Q\setminus\{b\}$. The same size obstruction up to $O(\sqrt q)$ applies to $y=f(x^e)$ for arbitrary $e$ and any Möbius $f$. For unit $e$ count $z\in Q$ with $f(z)\in Q$. Away from the zeros and poles, the count is $q/4+O(\sqrt q)$ by the one-variable character bound unless $zf(z)$ is a constant times a square. On the projective line the latter condition identifies the zero and pole of $f$ with $0,\infty$ as an unordered pair, giving precisely $az,a/z$. These two cases are monomials already treated. Inputs at a pole are omitted. High exponent by itself therefore cannot supply a fixed gain in this family.

## Relation to rigidity and directions

After a nonsquare scaling of the outputs, the map preserves difference signs on its domain of density roughly $1/4+\epsilon/2$ in $\mathbb F_p$, with at most $\sqrt p\,m$ ordered errors. The Carlitz–McConnel theorem needs a permutation of the whole field preserving signs for **all** pairs. Muzychuk and Kovács classify exact automorphisms of the full local graph. Neither hypothesis is implied here. In particular, the two local degrees of $H$ and $\overline H$ differ by one. Even a matching of size $n$ may place a perfect matching of double nonsquares between the two edge-disjoint copies of $H$. At $p=13$ this happens in the supplied witness. [Lenstra, Theorem 1](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1990a/art.pdf) · [Muzychuk–Kovács](https://cris.bgu.ac.il/en/publications/a-solution-of-a-problem-of-a-e-brouwer-2/)

A square slope for a secant of the original matching corresponds to two nonsquares; the constraints bound their total number of ordered occurrences and yield no missing square direction by counting alone. Even if every secant had nonsquare slope, the noncollinear prime direction bound $(m+3)/2$ would be below the available $(p-1)/2$ directions near $m=p/4$. Near-full-field extension theorems also have the wrong density. Kim–Yip–Yoo, Theorem 1.4, gives quasi-randomness for a family of admissible bivariate polynomials defining undirected graphs at fixed degree. Estimate (5) instead allows arbitrary probes and a changing smooth normalization, isolates when a probe product has odd valuation, and keeps the degree and genus explicit. The bounded-degree rational-graph screen alone was proposed in the R203 audit supplement. [Szőnyi](https://doi.org/10.1006/jcta.1996.0042) · [Dona, discussion of the prime direction bound](https://link.springer.com/article/10.1007/s00454-021-00284-6) · [Kim–Yip–Yoo](https://arxiv.org/pdf/2405.09319)

An inverse theorem showing that a matching at any fixed gain must have positive density on a curve of degree $o(p^{1/4})$, or more generally with $D^2+\sqrt p\sum_i(g_i+d_i)=o(p)$, would now contradict (2)–(3). Algebraic interpolation alone only guarantees a curve of degree $O(\sqrt m)$ by counting free coefficients; it gives no sufficient genus control. The degree-unrestricted monomial argument uses the output ratio being a function of the input ratio. Arbitrary partial bijections have neither this property nor the low-degree concentration needed in (2). The success of a completely unstructured matching, or of other codes and theta certificates, is still undecided.

## Finite checks and the theta ceiling

From the repository root run

```sh
python3 -B research/paley-204-matching-check.py
```

The script uses the archived R203 polynomial-basis field arithmetic and independently checks injective rows and columns, membership in $Q^2$, and every pair of signs. Its search fixes one word to $(1,1)$ using independent square dilations. For each unassigned row it either skips the row or tries every currently feasible unused column. It prunes only when the number of remaining nonempty rows plus the current size cannot improve the best witness. The two supplied anchors have fibre degrees $(1,1)$ and three unordered double nonsquares each. All displayed optima concern partial matchings.

| $q$ | affine + one | Best verified size | Status | Unordered double nonsquares in the best witness |
|---:|---:|---:|---|---:|
| 5 | 2 | 2 | exact by the row count | 1 |
| 13 | 4 | 6 | supplied anchor, exact by the row count | 3 |
| 17 | 5 | 7 | supplied anchor, exhaustive (98 states) | 3 |
| 25 | 7 | 9 | exhaustive (4,643 states), also square-order theta | 6 |
| 29 | 8 | 12 | exhaustive (1,088 states) | 6 |
| 37 | 10 | 13 | exhaustive (190,980 states) | 9 |
| 41 | 11 | 13 | exhaustive (1,904,537 states) | 12 |
| 49 | 13 | 16 | listed matching and square-order theta | 15 |
| 125 | 32 | 32 | verified lower bound, injectivity gives upper bound 62 | 13 |

For $q=r^2$ with $r$ an odd prime, the earlier exact certificate $\vartheta(H)=(r+1)/2$ gives the upper bound $(r+1)^2/4$ for every independent two-letter code. The archived argument and the two verified matchings establish equality at both $r=5$ and $r=7$, covering the two odd square-root classes modulo 4. Across growing square orders this upper bound and the augmented line give $\max_M |M|/n\to1/2$. At the odd extension $q=5^3$, the R194 rational theta interval implies the unrestricted cap 67; injectivity gives the better matching cap 62, whose attainment is open here. Small square fields and odd extensions do not settle a prime limit. [Square-order calculation](square-order-control.md) · [R194 table](paley-194-nsuniv-table.csv)

The augmented line's theta bound $(q-1)/\sqrt{q+3}$ is weaker than the existing ceiling $\sqrt q-1$: their ratio is $(\sqrt q+1)/\sqrt{q+3}>1$ for $q>1$. The advance is the additive construction and the structural upper bound for matchings in the specified classes. R200's strict comparison with the optimized prime Hoffman value and its additive estimate (5) retain their original hypotheses.

## Verdict

**Unrestricted fixed gain unresolved.** For every eligible odd prime power the line construction has an exact one-word improvement. Across growing eligible primes, the final optimum among matchings supported on arbitrary varying plane curves of total degree $2\le D=o(p^{1/4})$ is $n/2+1$, extending to $D=o(\sqrt p)$ for unions of genus-zero components. Above this optimum the intersection estimates apply to arbitrary matchings, including when their off-curve words have unbounded complexity. The separate monomial obstruction holds for arbitrary exponents already at each eligible $q\ge13$. The finite checks are exact within their stated scopes. No fixed proportional theta improvement on all primes or on an infinite prime subsequence is established by these arguments.
