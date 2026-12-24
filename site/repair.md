---
title: Repairing a Fourier witness
short_title: Fourier witness repair
description: Why the first few multiples of the square root of p matter, what the five prime controls show, and which uniform estimate is missing.
---

{span .paley-status .status-open}`Paused · conditional route to (G)` Can we beat the Hoffman bound by a fixed fraction at every sufficiently large prime $p\equiv1\pmod4$? A candidate Fourier witness has a useful value at frequency zero, but some of its other entries are negative. Removing those entries costs part of the advantage. **How much survives all the corrections?**

For $p=6089$ the initial margin is about $0.891488$. The corrections cost about $0.441042$, leaving $0.450446$. Over the field of order $79^2=6241$ the same construction uses up the entire positive margin. The challenge is to explain why a positive margin should persist as primes grow.

(repair-gain)=
## What a positive margin buys

Write $r=\sqrt p$ and $n=(p-1)/2$. The [two Fourier programs](./problem-26.md#two-complementary-linear-programs) satisfy $\vartheta_+\vartheta_-=n$. A feasible witness for the minus program with objective at least $(1+\eta)n/(r-1)$ for a fixed $\eta>0$ gives
$$
\vartheta_+(p)\le \frac{r-1}{1+\eta}.
$$
This would prove the [fixed gap **(G)**](./obstacles.md#fixed-gap), $\limsup_p\vartheta_+(p)/\sqrt p<1$. [Conjecture 26](./problem-26.md#the-conjecture) asks for the specific limit $1/\sqrt2$ in this normalization.

R351 gives a second way to recognize such witnesses when their counting norms stay bounded. Take real inversion-even functions $f$ on the nonzero squares $Q$ with $f(1)=1$, $\widehat f\ge0$ and $\widehat f(0)=r-1$. For $D_-=\{x\in Q:\chi(1-x)=-1\}$ define
$$
\gamma_p=\min_f\left(\sum_{x\in D_-}|f(x)|^2\right)^{1/2}.
$$
This measures how much of $f$ must remain on the forbidden set for the plus program at the prescribed objective. A positive $\liminf\gamma_p$ is equivalent to the existence of the bounded minus witnesses above. Whether (G) implies this criterion remains open.

(repair-step)=
## How the correction works

Let $F$ be the counting Fourier transform on $Q$, $s(x)=\chi(1-x)$, $k=Fs/r$, and $J$ the projection onto constants. The projection
$$
P=\tfrac12(I-K+J),\qquad K=F\operatorname{diag}(s)F^{-1}
$$
enforces the support constraint for the minus program. The starting row is $Z_0=a-U$, where $U=Ka$ and $a_i=\sqrt{4t_i+\min(U_i^2,4)}$ with $t_0=n$ and $t_i=1/4$ elsewhere. At each step set
$$
h_j=(-Z_j)_+,\qquad Z_{j+1}=P(Z_j)_+=Z_j+P h_j.
$$
Clipping gives nonnegative entries. Projection restores the support constraint and can make some entries negative again. At each fixed field the rows converge to a feasible Fourier row after normalization by its mean.

Use the uniform frequency mean $\mathbb E$ and assume $n\ge50$. The zero frequency stays positive along this iteration. Define the margin
$$
D_j=\frac{2Z_j(0)-(r+1)\mathbb E Z_j}{r}.
$$
The update gives $D_j-D_{j+1}=\mathbb E[(1+k)h_j]\ge0$. Every step counts, even when the same entry stays negative. At the limit the objective of the normalized witness is
$$
\frac{Z_\infty(0)}{\mathbb E Z_\infty}
=\frac{r+1}{2}+\frac{rD_\infty}{2\mathbb E Z_\infty}.
$$
The first term is $n/(r-1)$ and $1\le\mathbb E Z_\infty\le6$. Thus a positive $\liminf_p D_\infty$ suffices for (G).

{span .paley-sources}`[Original iteration, R108](https://github.com/lyw-ops/Paleygraph1/blob/03d79832b58804446f914574cd1516d9e9088811/research/iterated-sector-projection-108.md) · [Fourier formulation](./problem-26.md#two-complementary-linear-programs)`

(repair-panel)=
## Five primes and five square fields

{span .paley-status}`Finite evidence · R351 and R353` The middle columns measure different quantities. The first minimizes leakage over all admissible functions. The second follows one specific repair. The last column gives the first depth where the residual estimate $D_d-4\|h_d\|_\infty$ certifies a positive terminal margin.

| Prime $p$ | $\gamma_p$ | $D_\infty$ | First depth |
| ---: | ---: | ---: | ---: |
| 101 | 0.289328005 | 0.596167 | 0 |
| 1009 | 0.248999824 | 0.485333 | 6 |
| 4001 | 0.249839825 | 0.467615 | 7 |
| 6089 | 0.252252025 | 0.450446 | 9 |
| 10009 | 0.256980111 | 0.485948 | 7 |

The leakage intervals lie within $10^{-9}$ of the numbers shown. The terminal margins are rounded to six places. The repair computation used a 192-bit interval enclosure for the kernel, integer convolution and explicit bounds on the remaining loss.

At orders $11^2,31^2,61^2,79^2,101^2$ the subfield indicator gives $\gamma_q=0$ exactly. The repair margins lie in $[-4.1\times10^{-11},0]$. These controls show why a proof needs an input that distinguishes prime fields from square fields. The five positive examples give no uniform lower bound.

(repair-tail)=
## How far the iteration must be followed

For a fixed $C>2$ set $d=\lceil C\sqrt p\rceil$. R360 gives a sufficient threshold $M_C=\sqrt{5.40}\,e^{-C/0.61}$ for the ordinary iteration.
$$
\liminf_p D_d>M_C
\quad\Longrightarrow\quad \liminf_p D_\infty>0.
$$

The proof argues by contradiction. Along a sequence with $D_\infty\le o(1)$ the energy available for later corrections is restricted. The resulting upper bound on the loss after $d$ is the threshold $M_C$, in the limit superior. This use of the failure assumption matters.

| Fixed $C$ | R359 threshold | R360 threshold |
| ---: | ---: | ---: |
| 3 | 0.22278782 | 0.01699505 |
| 5 | 0.03011434 | 0.00064033 |

Both columns are **sufficient thresholds** for the same prefix margin, rounded to eight places. At $C=5$ it would now suffice to exclude any sequence of increasing eligible primes with $D_d\le0.002$. The first $d$ steps still require an estimate uniform in $p$.

(repair-residual)=
## Where 0.0293 enters

R361–R368 study what would have to happen on such a sequence. They group the early corrections and count the later steps individually, including repetitions. After allowing for the energy already lost, the remaining quantity is
$$
R_p=(Z_e-0.31 E_d^H)+\sum_i p_i^* .
$$
Here $Z_e$ is the remaining early cost, $E_d^H$ is the terminal energy orthogonal to the Hoffman direction, and the $p_i^*$ are nonnegative late costs. The terminal energy can be counted only once. These terms use the specific partition and discounts of R368.

:::{admonition} The missing inequality
Under the reviewed seed and arithmetic hypotheses, $D_d\le0.002$ along a sequence of growing primes forces $\liminf R_p>0.029318$. Proving $\limsup R_p\le0.0293$ on every such sequence would give a contradiction. **The upper bound is open.**
:::

The assumptions include the fixed-complexity character estimates with the R335 qualifications, fixed-accuracy seed approximations, the all-frequency arcsine marginal, and the R342 bound only for the specified prime-field indicators. Fixed-depth information alone gives no equidistribution statement through $d$ steps.

The inequality splits into two problems. If the net early contribution alone exceeds $0.0293$ by a fixed amount, that case must be excluded. Otherwise the late costs must fit within the remaining allowance, even when it tends to zero.

R369 narrows the search in two ways.

- **Early corrections.** Write $c_i=(I-P)h_i$. In the span of all the early differences $c_i-c_0$, the Cauchy–Schwarz bound for the remaining component is attained. A strict improvement needs information about the signs of the actual Jacobi sums.
- **Late corrections.** Split the late steps at the prescribed change of branch into blocks $[a,j)$ of length at most $m_0$, where $m_0\to\infty$ and $m_0=o(\sqrt r)$. Let $B$ be the set of frequencies negative throughout the block and at the next step $j$. Put $s_a=r\|Ph_a\|^2/\|h_a\|^2$ for a nonzero correction. Blocks for which the compression $P_{BB}$ has no eigenvalue in $[s_a/(200r),200s_a/r]$ contribute only $o(1)$ in total. For the other blocks the signs and the preceding history still matter.

(repair-signs)=
## What information about signs is missing?

R370 considers the frequencies that actually become negative after a fixed prefix. For $t=2.5\times10^{-8}$ the early segment ends just before the first nonzero correction with $\|h_i\|^2/(r\|Ph_i\|^2)\ge t$ for $1\le i<d$, or at $d$ if there is no such step.

Take a fixed $c\ge1$ strictly before that endpoint. From step $c$ through the rest of the early segment, write $S$ for the union of the negative sites, $A_c$ for the sum of the negative parts and $F_{\rm tail}$ for the drop in $\mathbb E[Z_i^2]$. For $V,w$ in the range of $P$ and $\lambda>0$, the comparison is
$$
\begin{aligned}
2\lambda\langle V,PA_c\rangle+F_{\rm tail}
&\le \|w\|^2+2\sqrt{rtF_{\rm tail}}\,\|e\|,\\
e&=1_S(\lambda V-Z_c-w)_+.
\end{aligned}
$$
The inner product uses the frequency mean. Errors outside $S$ do not enter the bound. The difficulty is that the set $S$ itself depends on later corrections.

For the late blocks, a second comparison tracks the average of $K(2k^2-1)$ against the correction weights at every preceding step, including step zero. Controlling this average for a fixed test function would leave the dependence on the evolving weights unresolved.

(repair-reflection)=
## What reflection changes

A separate experiment replaces clipping with reflection, $X_{j+1}=P|X_j|$. At order $2209$ the strengthened two-step estimate gives a positive starting margin, but the contraction test fails later. At $p=13109$ an earlier sufficient test using a single input row fails at indices $10,12,14$. The R370 alternative passes every required pair through the stop at $17$, as well as the starting and single-step checks. The original two-row test also passes there. These finite checks distinguish the tests. A prime-uniform proof would still have to control both the start and the full growing window.

(repair-record)=
## Scope of the record

The R384 review paused this approach. The prefix estimate remains open. Later work considers the [spectrum of a true optimum](./certificates.md#entropy-criterion) and [limits on short witnesses](./certificates.md#character-pairs).

These results underwent scoped AI review. Human review is pending. The [mathematical record for R350–R370](./assets/repair-record.json) collects the hypotheses, finite evidence and corrections from the round reports. The [round-by-round account](./progress.md#earlier-fourier-witness-estimates) distinguishes the conditional implications from the computations.

{span .paley-sources}`[R335 character inputs](https://github.com/lyw-ops/Paleygraph1/blob/03d79832b58804446f914574cd1516d9e9088811/research/claude-conjecture-26-reduction-335.md) · [R342 bounds](./near-cliques.md#small-support-gap)`
