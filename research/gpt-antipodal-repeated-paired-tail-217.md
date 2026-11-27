# R217. Testing repeated quotients against the whole antipodal clique

**Prime verdict — open.** A repeated quotient gives a saturated character sum against *every other pair* of the core. Squaring this sum gives a test whose diagonal contribution alone is strictly below $3/400$. The remaining term averages signed, complete character sums over ordered triples of distinct clique representatives. The square-root estimate for each triple leaves a constant-order error in the mission window. On square subfields one can compute the limiting excess-weighted hinge itself. Both signs can exceed $3/400$ throughout a range where both signed sector minima have proportional gaps.

Sole research-worker draft for `cand:antipodal-repeated-paired-tail`, under `coordination/round-216.json` (SHA-256 `c984ffe8d4802c93ce62ba4cc5c1a37678da29e4bd5056b1e52954c3e50ff0b6`). The coordinator record and all nine assigned source hashes matched. The last accepted round at the start of this investigation was R216.

## A pointwise use of mutual adjacency

Let $p\equiv1\pmod 8$ be prime, $Q=(\mathbb F_p^\times)^2$, and $D=X\sqcup(-X)\subset Q$ with every distinct difference in $Q$. Take $h=|X|\ge(1/4-\xi)\sqrt p$ for fixed $0<\xi<1/4$, and $2h(2h+1)\le(p-1)/2$. All asymptotics below are uniform over these cores. Write $\chi(0)=0$, $\sigma\in\{+1,-1\}$, $\tau(t)=\sum_v\chi(v(v-1)(v-t))$, $Z_\sigma(t)=(\tau(t)+\sigma\tau(-t))/\sqrt p$, and $f(v)=(v^2-11/2)_+$. Hasse gives $|Z_\sigma|\le4$ on the smooth parameters. The physical mask is $T=\{t:\chi(t)=\chi(1-t)=\chi(1+t)=1\}$. Every occupied nonidentity quotient class is in $T/\{\pm1\}$. For $t\in T$, $m([t])$ counts the $x\in X$ with $x/t\in D$, one for each ordered pair of classes with quotient $[t]$. Thus
$$
 J_\sigma=\frac1{2p}\sum_{t\in T} f(Z_\sigma(t))(m([t])-20)_+ .
$$
The factor two here accounts for the two physical lifts of a class.

For $x,y\in X$, $x\ne y$, put
$$
 L_{xy}(t)=\chi(x-ty)+\chi(x+ty)+\chi((x-ty)(x+ty)),\qquad
 s_x(t)=\sum_{y\in X\setminus\{x\}}L_{xy}(t).
$$
For a matched $x$, the vertex $z=x/t\in D$ belongs to a pair different from the pair of $x$. At the unique pair of $z$, one argument vanishes and the other has character one because $2x\in Q$. At each of the other $h-2$ pairs both differences $z\pm y$ are squares, and $t\in Q$. Consequently $s_x(t)=3h-5$ **exactly**, including the zero of the character. This is where adjacency between the matched vertex and all other members of the actual core enters. Checking the ratio against $1,-1$ alone gives no such equality.

For $h\ge2$ define
$$
 U(t)=\frac{\sum_{x\in X}s_x(t)^2}{(3h-5)^2}.
$$
Each matched source contributes one and each unmatched source contributes a nonnegative quantity. Hence $m([t])\le U(t)$. The sums $L_{xy}$ are invariant under changing the sign of either representative since $\chi(-1)=1$. The test therefore has no preferred orientation. Unmatched sources can contribute even if all they see are common neighbors outside $D$.

## What the diagonal pays and what the triples must pay

Take any fixed even polynomial $P\ge f$ on $[-4,4]$, put $P_t=P(Z_\sigma(t))$, and let $\mu_P=\mathbb E P(V_1+V_2)$ for independent semicircular $V_i$ on $[-2,2]$. Both signs have this mean. Put $N_3=h(h-1)(h-2)$. For $h\ge3$ define
$$
\begin{aligned}
 K_\sigma(x,y,z)&=p^{-1/2}\sum_{t\in T}P_t L_{xy}(t)L_{xz}(t),\\
 \overline K_\sigma&=N_3^{-1}\sum_{\substack{x,y,z\in X\\x,y,z\ \mathrm{pairwise\ distinct}}}K_\sigma(x,y,z),\\
 C_\sigma&=(2p)^{-1}\sum_{t\in T}P_t\min(20,U(t)).
\end{aligned}
$$
All three quantities depend on $P$. In particular $C_\sigma\ge0$ retains the credit for the first twenty copies at the level of the majorant. Expansion of $P_t(U(t)-20)_+$ yields
$$
\boxed{\displaystyle
 J_\sigma\ \le\ \frac{\mu_P}{48}
       +\frac{N_3}{2\sqrt p(3h-5)^2}\overline K_\sigma
       -C_\sigma+o_P(1).}                                                    \tag{1}
$$
The error in (1) comes only from evaluating the diagonal. For each fixed $P$, each individual $K_\sigma(x,y,z)$ is bounded by a constant depending only on $P$.

To verify these assertions, use the product Legendre monodromy on the four-punctured line from R216. In $L_{xy}$ the two new roots $\pm x/y$ avoid $0,1,-1$. When $x,y,z$ are distinct representatives, the four roots $\pm x/y,\pm x/z$ are distinct. Relative to $T$, the two extra quadratic signs for $y$ each have values $+1,-1$ with equal limiting weights, independently of each other and the trace pair. Their constants at the linear factors do not change those weights. Thus $L_{xy}$ has values $3,-1$ with weights $1/4,3/4$, respectively, away from the two roots. Its mean square is $3$. In particular,
$$
 \sum_{t\in T}P_t L_{xy}(t)^2=3p\mu_P/8+O_P(\sqrt p),\qquad
 \sum_{t\in T}P_t L_{xy}(t)L_{xz}(t)=O_P(\sqrt p).
$$
For uniformity in the moving roots, expand the mask at $0,\pm1$, expand $P$ in the two symmetric-power characters, and expand the extra quadratic signs. Positive symmetric-power bidegree gives a geometrically irreducible representation of rank greater than one, with no coinvariants after a rank-one twist. At bidegree zero every surviving nonconstant squarefree Kummer product has no coinvariants either. In a cross term at least one new root from *each* of two disjoint pairs occurs to odd order, so no constant survives. On the open line with all these roots and infinity removed, the compactly supported groups $H_c^0,H_c^2$ vanish for those summands. With $s$ punctures, tameness gives $\dim H_c^1=(s-2)\operatorname{rank}$ for each of these summands. The weight bound gives the stated square-root errors, uniformly also in either sign. Restoring the finitely many nonsingular test values at removed roots costs $O_P(1)$ per term. There are $h(h-1)$ diagonal terms. After division by $2p(3h-5)^2$ their main term tends to $\mu_P/48$, and the errors tend to zero. This uses complete equidistribution only for the individual kernels. [R216 paired monodromy](gpt-antipodal-core-signed-deficit-216.md) · [Katz, Chapter 15](https://web.math.princeton.edu/~nmk/mellin331.pdf#page=73) · [Deligne, Weil II, Corollary 3.3.4](https://publications.ias.edu/sites/default/files/Number40.pdf)

A low-degree version has entirely explicit coefficients. Take $P(v)=16v^6/3267$. The maximum of $(u-11/2)_+/u^3$ for $0<u\le16$ occurs at $u=33/4$ and equals $16/3267$. The semicircle moments give $\mathbb E(V_1+V_2)^6=2\cdot5+30\cdot2=70$. Thus the diagonal pays $70/9801<3/400$. The degree-512 Bernstein polynomial for the same $f$ in the R216 audit gives the stronger $\mu_P<61/250$, hence diagonal cost strictly below $61/12000$. These are different polynomial tests with different triple kernels. [R216 integral certificate and audit](gpt-isolated-audit-216.md)

For the latter polynomial a concrete sufficient estimate, even after dropping the credit, is
$$
 \limsup_{p\to\infty}\max_\sigma\overline K_\sigma
      < 87\sqrt2/1000.                                                        \tag{2}
$$
Indeed the coefficient of the mean is $h/(18\sqrt p)+o(1)\le1/(36\sqrt2)+o(1)$, and $3/400-61/12000=29/12000$. In particular, $\liminf J_\sigma\ge3/400$ along any sequence forces $\liminf\overline K_\sigma\ge87\sqrt2/1000$ for that polynomial. For either fixed polynomial the bound on each kernel then forces a positive fraction of triples with positive normalized kernel bounded away from zero (for the sextic use its own positive margin). A sharper sufficient test in (1) keeps $C_\sigma$, the actual $h$, and compares the entire right side to $1-(11/2)h(h-1)/p-(20/16)\mathbb E f(V_1+V_2)$ with fixed slack. The pointwise replacement of membership by $U$ loses information, so these are one-way tests.

The estimate loses its saving at square-root size. There are order $h^3$ cross terms of individually allowed size $O_P(\sqrt p)$. After normalization their total bound is $O_P(h/\sqrt p)$. The complete-sum argument controls their sizes. To obtain (2) one needs a one-sided bound on their signed mean over the triples selected by the clique. In particular, inserting zero for their average would assume the missing estimate. At the lower endpoint a near-null sector would require much more. By R216, $f(Z_\sigma)\to21/2$ in ordered-pair mean and the first twenty copies account for $o(h^2)$ pairs. Hence $J_\sigma\to21/32$. Formula (1) then requires $\liminf\overline K_\sigma\ge72(21/32-\mu_P/48)$ at $h/\sqrt p\to1/4$. We have neither an upper bound to contradict this nor a fixed deficit in R216's signed triangle moment on the sparse quotient sets.

## Square controls for this particular hinge

Let $q=r^2$ with $r$ an odd prime in either class modulo four, and take **any** antipodal $D\subset\mathbb F_r^\times$ with $h/r\to a>0$. These are actual local cliques upstairs. Write $J^{(q)}_\sigma$ for the mission statistic with $q$ in place of $p$. Put
$$
 V_+=4-V_1^2-V_2^2,\qquad V_-=V_2^2-V_1^2,\qquad
 I_\sigma^{\rm sq}=\mathbb E f(V_\sigma).
$$
Then, uniformly for subsets at each fixed positive limiting density,
$$
             J^{(q)}_\sigma \longrightarrow a^2 I_\sigma^{\rm sq}.               \tag{3}
$$
Indeed, the first twenty copies on every class together cost at most $20(21/2)(r-1)/(2q)=O(1/r)$. To sum the remaining kernel with its actual multiplicities, work on the multiplicative group downstairs. At $t\ne\pm1$, Frobenius squaring gives $\tau_q(t)/r=2-\tau_r(t)^2/r$. Approximate $f(V_\sigma)$ on the trace square by a fixed polynomial in the two *downstairs* traces. Expand in their symmetric-power basis. For each nonconstant bidegree, product monodromy and the preceding tame argument give $O_P(\sqrt r)$ for the complete sum against **every multiplicative character**, including the trivial character. Such a twist has rank one and is tame at $0,\infty$. Set the smooth kernel to zero at $\pm1$. The nonconstant polynomial terms therefore have multiplicative convolution norm $O_P(\sqrt r)$. Their pairing with $1_X$ on each side costs $O_P(h\sqrt r)$, which is $o(h^2)$. The constant term contributes its product mean times $h(h-1)$. Uniform polynomial approximation costs at most its uniform error times $h(h-1)$ before normalization. This proves (3) by first taking $r$ large. This paired use of the weighted-convolution argument from R212 requires no independence assumption on quotients selected by the subfield subset. [R212 dense-subfield argument](gpt-clique-trace-tail-counts-212.md) · [R216 two-factor law and Frobenius convention](gpt-antipodal-core-signed-deficit-216.md)

Two elementary lower bounds explain the overshoot. $\mathbb EV_+^2=6$, so $I_+^{\rm sq}\ge1/2$. Put $Y=V_-^2\in[0,16]$. Its second and third moments are $12,100$, by binomial expansion with $\mathbb E V_i^{2j}=\binom{2j}{j}/(j+1)$. The pointwise bound $(Y-11/2)_+\ge Y^2(Y-11/2)/256$ gives $I_-^{\rm sq}\ge17/128$. Consequently at every $1/4\le a\le1/(2\sqrt2)$ both limiting hinges exceed $3/400$, including the odd lower bound $17/2048$ at $a=1/4$. For subsets obeying the numerical window, the sector minima divided by $q$ tend to $(1-2a)/2$ and $1/2$ by the R216 subfield spectral estimate. Both have a fixed gap here, and R216's paired absolute-row test also passes.

At the largest numerical size, both hinges even exceed the **numerical value** of the exact prime size-adapted budget $5/16-(5/4)\mathbb E f(V_1+V_2)$. This comparison follows from the exact lower Riemann sums below. The budget is at most $5/16-(5/4)(222421/10^6)<0.03448$, while the smaller limiting square hinge exceeds $0.327617/8>0.04095$. The prime masked law in R216 was proved over primes. Formula (3) supplies the actual square law.

For the full subfield $D=\mathbb F_r^\times$, $a=1/2$ lies outside the numerical window. The hinges converge to $I_\sigma^{\rm sq}/4$. Here the even indicator is an exact null on every nonsquare row, while the odd minimum divided by $q$ approaches $1/2$. The different outcomes of the signed test on full and trimmed subfields illustrate why a prime hinge overshoot would require a separate eigenvalue analysis. [R215 Gram calculation](gpt-large-quotient-overlap-signed-deficit-215.md) · [R216 independent square audit](gpt-isolated-audit-216.md) · [Square-order theta control](square-order-control.md)

## Exact replay

Run from the repository root with standard-library Python.

~~~sh
python3 -B research/paley-217-paired-tail-check.py
~~~

The program counts prime traces directly, uses the smooth Frobenius-square identity on subfield parameters, verifies cliquehood, and checks the pointwise saturation and majorization, including the zero at a matched representative. At the two primes it also expands the cross products independently over distinct indices. For the square rows the selected representatives are those of the R216 audit, ordered by the absolute even trace at anchor 1 with ties broken by the smaller representative. The finite hinges are exact rationals. The prime examples have $h<21$, so their zero excess checks only the normalization.

| Field | Core | $h$ | $J_+$ | $J_-$ |
|---|---|---:|---:|---:|
| 113 | Window | 3 | 0 | 0 |
| 137 | Window | 3 | 0 | 0 |
| $103^2$ | Window | 36 | $7625360/112550881$ | $158103/112550881$ |
| $103^2$ | Full subfield | 51 | $41130490/112550881$ | $891126/112550881$ |
| $109^2$ | Window | 38 | $8424884/141158161$ | $518763/141158161$ |
| $109^2$ | Full subfield | 54 | $45612785/141158161$ | $2519706/141158161$ |

On these same two finite window subsets the R216 audit gives lower bounds $141/1000,429/1000$ and $145/1000,431/1000$ for the normalized even and odd minima, respectively. The even hinge overshoots at both finite orders. The odd hinge at these orders is below the threshold, consistent with (3) being an eventual assertion. [R216 finite spectral certificates](gpt-isolated-audit-216.md)

For the budget comparison the checker partitions each semicircle variable into cells $[j/n,(j+1)/n]$ at $n=128$. Since $\pi<22/7$, a lower bound for the cell mass is $7\lfloor\sqrt{4n^2-\max(j^2,(j+1)^2)}\rfloor/(44n^2)$. The minimum absolute value on the interval enclosing each sum, or each sum or difference of squares, gives a lower hinge on the rectangle. All products and sums use integer or rational arithmetic. The floors per million of the three **lower bounds** for $\mathbb E f(V_1+V_2), I_+^{\rm sq}, I_-^{\rm sq}$ were $222421,2324644,327617$. The replay exited zero. The SHA-256 values are `bda68a9d388e7b89dd5abedc5400fb6c8a7de29bbc0cd26ec76782da94c25a33` for the checker and `29c6c8ab9f966fadfd4122cf0e0c81358df4cb6dbbfc5786f1c49e60a3139a53` for stdout. [Exact checker](paley-217-paired-tail-check.py)

## Decision and scope

The original least sufficient arithmetic estimate remains the R216 bound on the actual $J_\sigma$ with fixed uniform slack in both signs. Equation (1) offers a concrete alternative using every mutual adjacency, with an explicit diagonal allowance and a signed cross term. The signed triple mean in (1), with its cap credit, is the unresolved step of this method. I would stop the term-by-term complete-sum argument here. At the endpoint the sparse-quotient signed triangle deficit remains open. The square overshoots establish an obstruction to carrying the numerical hinge test across fields. Neither they nor the finite prime checks furnish a cofinal prime example.

A successful prime estimate would pass through R216's Frobenius bound to the actual minima of $A+F,A-F$ for arbitrary real coefficients. Transfer to a partly invariant clique $K$ for the involution still requires $|K\cup(-K)|\le(3/4-\delta)\sqrt p$ for fixed $\delta>0$ and a core covered by the proved bound. Larger unions, other periods, long chains, and diffuse quotient energy retain their prior status. [R215 acceptance](round-215-acceptance.json) · [R216 acceptance](round-216-acceptance.json)

For comparison, the full-PSD route has a concrete test on a different, larger feasible family. Average a trace-one feasible matrix under square dilations and let $w_j$ be its nonnegative Fourier eigenvalues, summing to one. Write $C$ for the centered codegree matrix and $E$ for its edge restriction. Use the completion $C-B$ from R208, where $B$ is the nonedge adjacency matrix, and $X_j=\widehat{\chi(1-\cdot)}(j)/\sqrt p$ on $Q$. The pairing with $B$ vanishes by support. The same Fourier diagonalization as R208 equation (5) gives
$$
 \frac{h_*-\langle E,Z\rangle}{p}
 =\frac{p+1}{2p}w_0+
   \frac14\sum_{j\ne0}w_j(1-X_j^2),\qquad h_*=p/8+7/8+1/n,\quad n=(p-1)/2.
$$
A fixed mass $w_0+\sum_{j\ne0:\,1-X_j^2\ge e}w_j\ge\delta$ with fixed $0<e,\delta<1$ for **every** such probability whose inverse Fourier coefficients vanish on nonedges would give a full-PSD saving of at least $e\delta/4$ after normalization. This test avoids selecting clique triples and requires a prime estimate for the larger class of positive Fourier measures. R208's finite examples separate its optimum from that of clique mixtures. Even a full-PSD saving here would address the intermediate completion milestone. Both leading-constant bounds for ordinary prime theta remain open. [R208 full feasible cone and spectral formula](gpt-clique-supported-completion-dual-208.md) · [R215 roadmap review](../coordination/roadmaps/roadmap-v2-r215-review-2026-11-26.md)
