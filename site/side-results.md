---
title: Further results
short_title: Further results
description: Statements, proof references and review notes for spectral bounds, cliques, additive combinatorics and Jacobi sums.
---

For a short overview, see [Results by topic](./highlights.md). This reference collects precise statements, assumptions and source links.

Throughout, $p\equiv1\pmod4$ is prime, $\chi$ is the quadratic character, $Q$ is the set of nonzero squares, $n=|Q|$, and a *local clique* is a clique in $H_p$, the graph induced on $Q$. *Audited* means an independent AI agent checked the argument. Human review is pending.

(side-theta)=
## Theta and spectral bounds

(side-sparse-spectrum)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Small supports).` Let $T_{xy}=\chi(x-y)/\sqrt p$ on $\mathbb F_p$. For every set $A$ of at most $1.03\sqrt p$ vertices the principal submatrix $T_A$ has operator norm at most $199/200$. For real signs of equal magnitude the proof gives a gap on every fixed multiple of $\sqrt p$.

{span .classic-meta}`Audited · [The bounds](./near-cliques.md#small-support-gap) · [Proof](./near-cliques.md#triangle-proof) · [Finite check](./near-cliques.md#finite-gap-check)`
:::

(side-hoffman)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Hoffman strictness).` For every eligible prime $p\ge13$, $\vartheta_+(p)<B_p=nL/(n/2+L)$, where $L$ is minus the least eigenvalue of the complementary adjacency. Equality holds at $p=5$ and over odd square orders. For primes starting at $13$, the proof rules out the Fourier support required by equality. It is analytic for $p>157^2$ and uses exact modular checks below that cutoff. The resulting bound has the same leading constant.

{span .classic-meta}`Audited · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-hoffman-strictness-200.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-200.md)`
:::

(side-hoffman-limit)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(The Hoffman limit).` $B_p/\sqrt n\to\sqrt2$. In particular no Hoffman-type ratio bound reaches the conjectured constant $1$.

{span .classic-meta}`Audited · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-neighbourhood-projectors-198.md) · [Kunisky](https://arxiv.org/abs/2303.16475)`
:::

(side-square-order)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Square orders).` For $q=r^2$ with $r$ an odd prime power, $\vartheta(\overline{H_q})=r-1$ and $\vartheta(H_q)=(r+1)/2$, with the plus value attained by the subfield clique. For odd prime $r$ the optimal plus spectrum is unique. Hence the normalized limit there is $\sqrt2$, and a proof of the conjecture must use primality.

{span .classic-meta}`Audited · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-order-control.md) · [Uniqueness](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-endpoint-uniqueness.md)`
:::

**Regularization and square orders.** The reciprocal quadratic values converge to one at [fixed positive width](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/parallel-fixed-width-13.md), and uniformly down to [slowly shrinking widths](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/parallel-complexity-14.md) with $s_q\log_2^*q\to\infty$. These results hold even at square orders. See also the [proof of uniqueness for odd prime $r$](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/square-endpoint-uniqueness.md).

(side-codegree)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Codegree completion).` Complete a second-moment certificate from centered codegrees on edges, with two global coefficients on nonedges. Over growing prime powers its normalized cost tends to exactly $1/8$, and a saving of $\delta$ below $1/8$ requires at least $c_\delta\sqrt q$ freely chosen nonedge orbits per row.

{span .classic-meta}`Audited · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-codegree-completion-test-201.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-201.md)`
:::

(side-two-vertex)=
:::{div}
:class: classic-result

{span .classic-label}`Proposition` {span .classic-title}`(Two-vertex localization).` For any graph $G$ with signed adjacency $S_G$, $\vartheta(\overline G)\le1+\lambda_{\max}(S_G)$. Consequently, if the common neighbourhood of $0$ and $1$ has spectral edge $\lambda_{\max}\le(1-c)\sqrt p$, then $\vartheta(\overline{G_{p,2}})\le(1-c)\sqrt p+1$, and local near-cliques stay below $\sqrt p$. The [edge bound](./campaign.md) remains open. The near-clique result below has a separate proof.

{span .classic-meta}`Audited; conditional · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/claude-independent-audit-dispersion-proof-route-324.md)`
:::

(side-cliques)=
## Cliques

(side-robust-cliques)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Near-cliques).` If $A\subseteq\mathbb F_p$ has $m\le n+1$ vertices and $\varepsilon m^2$ ordered nonsquare differences with $0\le\varepsilon\le1/2$, then $m^2(1-2\sqrt{\varepsilon(1-\varepsilon)})\le n+2m$. A fixed error fraction below $(2-\sqrt3)/4$ still gives a leading coefficient below one in units of $\sqrt p$.

{span .classic-meta}`Audited · [Statement](./near-cliques.md#near-clique-bound) · [Wronskian proof](./near-cliques.md#wronskian-proof)`
:::

(side-quadratic-image)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Short quadratic images).` Fix $C>0$ and let $N=\lfloor C\sqrt p\rfloor$. The matrix $\chi(t-s)\chi(t+s)$ on $[1,N]$ has operator norm $O_C(p^{1/2-1/224}(\log p)^{5/4})$. Hence a local clique meets any nonzero dilate $d\cdot\{t^2:1\le t\le N\}$ in at most $O_C(p^{1/2-1/224}(\log p)^{5/4})$ points.

{span .classic-meta}`Audited · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-prime-quadratic-image-clique-intersection-214.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-214.md)`
:::

(side-structured-cliques)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Structured cliques).` Let $p\equiv5\pmod8$. (i) If $p>13801$ and a local clique is an odd-order subgroup $L\subset Q$, then $m=2|L|$ satisfies $m\le10$ or $15m^2\le14(p-1)+110m$. (ii) If $K$ and its square image are local cliques and $K\cup(-K)$ is a union of $B$ cosets, then $2|K|\le\max\bigl(80B,\sqrt{(1-1/(16B-1))(p-1)}+5\bigr)$.

{span .classic-meta}`Audited · [Subgroups](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-odd-subgroup-indicator-deficit-209.md) · [Cosets](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-bounded-coset-rectangular-audit-210.md)`
:::

(side-additive)=
## Additive combinatorics

(side-twisted-sums)=
{span .classic-runin}`Twisted character sums.` Polarizing the equal-magnitude bound gives a proposed fixed proportional saving for an order-two character on a subgroup of the squares of size $O(\sqrt p)$. [Read the calculation awaiting review](./near-cliques.md#twisted-sums).

(side-energy)=
:::{div}
:class: classic-result

{span .classic-label}`Lemma` {span .classic-title}`(Popular quotients).` Over $\mathbb F_p$ there is a popular-quotient lemma that avoids Balog–Szemerédi–Gowers, with doubling cost $K$ in place of $K^4$ at a size loss of $K^{-1/2}$. Combined with a theorem of Murphy, Petridis, Roche-Newton, Rudnev and Shkredov it gives $E^\times(I-1)\ll|I|^{32/13+o(1)}$ for geometric progressions of length about $\sqrt p$.

{span .classic-meta}`Audited; a human reading is advised · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-prime-level-pair-energy-187.md) · [Application](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-gp-shifted-energy-literature-190.md) · [Review](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-review-lemma-mprime-theorem-a-193.md)`
:::

(side-intervals)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Quotient collisions).` Let $J$ be an interval of length $L$ and $2H<p$. The number of solutions of $n_1/u_1\equiv n_2/u_2$ with $n_i\in J$ and $u_i\in[H,2H)$ is $O((1+HL/p)\,HL\log2H)$, uniformly in the position of $J$.

{span .classic-meta}`Audited · [Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-signed-translated-interval-columns-213.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-213.md)`
:::

(side-reflection-matrices)=
:::{div}
:class: classic-result

{span .classic-label}`Construction` {span .classic-title}`(Reflection matrices).` For $n=16^k+2$ there are non-circulant symmetric matrices with $K\mathbf1=0$, $K^2=I-J$, sign ranks $(n/2-1,n/2)$ and entries at most $\sqrt{2n+1}/n$. They share these properties with the Paley convolution, and so test any argument that uses only them.

{span .classic-meta}`Audited · [Construction](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-review-cofinal-reflection-budgets-309.md)`
:::

(side-jacobi)=
## The spectral gap and the Jacobi hole

:::{admonition} Scope of review

The coordinators accepted the following five results after separate agent audits. In R348 the only auditor used the worker's own model, GPT Astra 6.3. An independent line-by-line check of Lemma 8 through Theorem 11 is still pending. An independent Claude Opus agent audited R349. These are agent acceptances. Human certification is pending. All proof obligations remain unchanged for [the fixed gain (G)](./campaign.md#why-this-target) or [Conjecture 26](./problem-26.md#the-conjecture).

{span .paley-sources}`[R348 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/round-348-acceptance.json) · [R349 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/round-349-acceptance.json) · [R349 summary](./progress.md#r349-sampling)`
:::

In this section $q\equiv1\pmod4$ is a prime power, $Q$ is the group of nonzero squares in $\mathbb F_q$ and $n=(q-1)/2$. Put $s(x)=\chi(1-x)$ and $D_\pm=\{x\in Q:s(x)=\pm1\}$. For $T_{xy}=\chi(x-y)/\sqrt q$ and $D_+\ne\varnothing$ write

$$
\Delta_q=1-\lambda_{\max}(T_{D_+}).
$$

How much can one learn about this gap by sampling on $D_-$? For a character $j$ of $Q$ write $k(j)=q^{-1/2}\sum_{x\in Q}s(x)j(x)$ for the normalized Jacobi sum. Including the constant character $0$ separately, we define the *Jacobi hole* by

$$
E_t=\{0\}\cup\{j\ne0:k(j)^2\ge1-t^2\}.
$$

On square orders a single point separates the two questions. A function in the span of $E_0$ can vanish on $D_-$ and still be nonzero at $1$. A function supported on $D_+$ must also vanish at $1$.

(side-square-gap)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Strictness at square orders).` For every sufficiently large $q=r^2$ with $r$ an odd prime power, $\lambda_{\max}(T_{D_+})<1$. For an absolute constant $C_1$,

$$
\frac{q^{-C_1r}}{r}\le\Delta_q\le\frac{3/4+o(1)}{r}.
$$

{span .classic-meta}`Same-model audit · [R348, Theorems 10–12](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-polynomial-gap-348.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-independent-audit-polynomial-gap-348.md) · [R325, (E1)](https://github.com/lyw-ops/Paleygraph1/blob/91328198d0256f567d7210e5e8de8f96762d47c8/research/claude-a2-spectral-edge-325.md)`
:::

The lower bound uses Stickelberger's valuation formula to study the characters $\psi$ of $\mathbb F_q^\times$ with Jacobi sum $J(\psi,\chi)=\pm r$. On the span of $E_0$ the kernel of restriction to $D_-$ is exactly the line spanned by the indicator of $\mathbb F_r^\times$. This indicator takes the value one at $1$. The upper bound uses the estimate (E1) of R325 and the indicators of $\mathbb F_r\setminus\{0,1\}$ and of the remaining points of $D_+$.

(side-nonsquare-gap)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(The gap at nonsquare orders).` At primes and all other nonsquare prime powers,

$$
\Delta_q\ge\exp\bigl(-(1+o(1))\sqrt q\log q\bigr).
$$

{span .classic-meta}`Same-model audit · [R348, Theorem 6 and (37)](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-polynomial-gap-348.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-independent-audit-polynomial-gap-348.md)`
:::

This lower bound decays faster than every inverse power of $q$. Even a polynomial lower bound would leave the [uniform gap](./campaign.md#campaign-target) open.

(side-gram)=
### What the determinant can tell us

Write $F_{j,x}=j(x)$ for the unnormalized Fourier matrix on $Q$. For a set $E$ of $e$ characters put $A_E=(2/n)F_{E,D_-}F_{E,D_-}^*$. For $e>0$ its least eigenvalue is positive precisely when the samples on $D_-$ determine every function in the span of $E$.

:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Second moment and determinant).` For every such field and every $E$,

$$
\begin{aligned}
V_E&=\operatorname{tr}\bigl((A_E-I)^2\bigr)
    =\frac{e^2}{n}+O\bigl(e/\sqrt q\bigr),\\
\det A_E&\le\exp(-V_E/4).
\end{aligned}
$$

{span .classic-meta}`Same-model audit · [R348, Theorems 1–2 and Corollary 3](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-polynomial-gap-348.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-independent-audit-polynomial-gap-348.md)`
:::

At $t=q^{-1/5}$ the hole has $(1/\pi+o(1))q^{4/5}$ characters. Thus even the exact determinant is at most $\exp(-(1/(2\pi^2)+o(1))q^{3/5})$. Dividing it by an upper bound for the product of the other eigenvalues obtained from the trace and dimension alone, or from $A_E\le2I$, cannot give a polynomial lower bound for the least eigenvalue. This limitation on *absolute determinant extraction* leaves estimates by ratios of minors open.

(side-fourier-rank)=
### When do the samples determine the function?

Choose a generator of $Q$ to index both rows and columns by $\mathbb Z/n\mathbb Z$. The following test applies to any cyclic group of the stated order.

:::{div}
:class: classic-result

{span .classic-label}`Lemma` {span .classic-title}`(Rectangular Fourier matrices).` Let $n=mL$ with $L$ prime and $L\nmid m$. For $E,D\subseteq\mathbb Z/n\mathbb Z$ let $h_a$ count the elements of $E$ in class $a$ modulo $m$ and $d_u$ the elements of $D$ in class $u$ modulo $m$. Then

$$
\max_a h_a\le\min_u d_u
\quad\Longrightarrow\quad
\operatorname{rank}_{\mathbb C} F_{E,D}=|E|.
$$

{span .classic-meta}`Audited · [R349, Lemma 1](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/codex-jacobi-injectivity-349.md) · [Audit and literature search](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-jacobi-injectivity-349.md)`
:::

The proof takes divided differences of the rows within each class before reducing at a prime over $L$. It uses the method of Frenkel and Loukaki. The auditor did not find the rectangular criterion in the literature. We make no claim of priority.

(side-jacobi-injectivity)=
:::{div}
:class: classic-result

{span .classic-label}`Theorem` {span .classic-title}`(Sampling the Jacobi hole).` Fix $C>41/6$. Let $p\equiv1\pmod4$ be a sufficiently large prime for which $(p-1)/2$ has a prime factor at least $C\sqrt p$. At $t=p^{-1/5}$ the only function on $Q$ with Fourier support in $E_t$ that vanishes on $D_-$ is the zero function. Among primes $p\equiv1\pmod4$ this class has relative lower density at least

$$
\frac{25-\sqrt{17}}{38}\approx0.5494.
$$

{span .classic-meta}`Audited · [R349, Theorems 3–4](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/codex-jacobi-injectivity-349.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-jacobi-injectivity-349.md)`
:::

{span .classic-runin}`Why this threshold?` Take $L$ to be the largest prime factor of $n$. Then $L^2>n$, so $L\nmid m=n/L$. For $E=E_t$ and $D=D_-$ Lemma 2 of R349 gives

$$
\min_u d_u-\max_a h_a
\ge\frac{12L-82\sqrt p}{50}-o(L).
$$

The right side is positive for all sufficiently large $p$ since $C>82/12=41/6$. The rank criterion applies.

{span .classic-runin}`Scope.` The injectivity result is qualitative. The question for all sufficiently large primes remains open, as does a polynomial lower bound for the least eigenvalue.

{span .classic-runin}`Density.` No specialist has reviewed the agent proof of the density bound. The estimate concerns primes congruent to one modulo four. The proof counts the logarithmic weight of small prime factors of $p-1$. Bombieri–Vinogradov supplies the first two moments up to the required cutoffs, and Brun–Titchmarsh bounds the intervening range. A covariance estimate gives $2-3z\le\sqrt{z(1-z)/2}$ for the limiting lower proportion in the proof. Solving this inequality gives the constant above.

For comparison, [Yang's 2026 preprint](https://arxiv.org/abs/2609.24347) gives a lower bound above $0.5436$ among all primes for $P^+(p-1)\ge\sqrt p$. The two statements have different thresholds and populations.

{span .classic-runin}`Finite evidence.` For every prime $p\equiv1\pmod4$ with $17\le p\le20000$, the audit certified full row rank over $\mathbb F_p$ for the selected $E_t$, including primes outside the stated class. The rank calculation was exact. The selection of $E_t$ used binary64 arithmetic without interval certification. {span .classic-meta}`[Finite checks](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/paley-349-audit-checks.py) · [Audit, section 7](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-jacobi-injectivity-349.md)`

(side-data)=
## Computations

The data catalogue separates [certified bounds](./evidence.md#certified-data) from [floating-point experiments](./evidence.md#numerical-tests). To check the two theta conventions, [run the six-vertex example](./evidence.md#replay-example).
