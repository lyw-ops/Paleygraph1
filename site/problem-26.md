---
title: Problem 26
description: The Paley neighborhood, the ordinary theta conjecture, and its Fourier formulation.
---

## Start with six vertices

The nonzero squares modulo $13$ are $\{1,3,4,9,10,12\}$. Connect two of these when their difference is a nonzero square. The result is the six-cycle
$$
1\longleftrightarrow4\longleftrightarrow3\longleftrightarrow12
\longleftrightarrow9\longleftrightarrow10\longleftrightarrow1.
$$
Its theta is $3$. An independent triple gives the lower bound and a partition into three adjacent pairs gives the upper bound. The product identity for vertex-transitive graphs then gives theta $2$ on the complement. At this prime the two numbers bracket $\sqrt6$. The conjecture asks whether the two ratios to $\sqrt{(p-1)/2}$ both approach $1$ as the prime grows. [Check the numbers with Python](./evidence.md#replay-example).

(the-conjecture)=
## The conjecture

For a prime $p\equiv1\pmod4$, the Paley graph $G_p$ has vertex set $\mathbb F_p$. Distinct vertices $a,b$ are adjacent when $a-b$ is a square. Write $Q=\mathbb F_p^{\times 2}$ for the nonzero squares, $H_p=G_p[Q]$, $n=(p-1)/2$, and
$$
\vartheta_+(p)=\vartheta(\overline{H_p}),\qquad
\vartheta_-(p)=\vartheta(H_p).
$$

:::{admonition} Conjecture 26 · Open
Through all primes $p\equiv1\pmod4$, prove or disprove
$$
\frac{\vartheta_+(p)}{\sqrt n}\longrightarrow 1.
$$
The original statement uses the equivalent normalization $\sqrt{p/2}$. {span .paley-sources}`[Randomstrasse101 statement](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Open problem index](https://clopen.solutions/OP-00041/)`
:::

The convention here is $\vartheta(G)\geq\alpha(G)$, with positive semidefinite matrices of trace $1$ constrained to vanish on edges of $G$. All values on this site use ordinary theta. Translate a maximum clique to contain $0$. Its other vertices form a clique in $H_p$, so $\omega(G_p)\leq 1+\vartheta_+(p)$. The conjecture would recover the leading $\sqrt{p/2}$ in the Hanson–Petridis clique bound through this relaxation and determine its leading constant. {span .paley-sources}`[Hanson–Petridis](https://doi.org/10.1112/plms.12322)`

(two-complementary-linear-programs)=
## Two complementary linear programs

Multiplication by an element of $Q$ acts transitively on $H_p$. Averaging a theta matrix over this action gives a circulant matrix of the form $X_{a,b}=f(b/a)/n$. Let $\chi$ be the quadratic character with $\chi(0)=0$, and set
$$
D_{\pm}=\{x\in Q:\chi(1-x)=\pm1\}.
$$
With the unnormalized Fourier transform on $Q$, each theta value is
$$
\vartheta_\sigma(p)=
\max\left\{\widehat f(0):
f(1)=1,\ \operatorname{supp}(f)\subseteq\{1\}\cup D_\sigma,\
\widehat f(k)\geq 0\text{ for every }k\right\},
$$
where $f$ is real and inversion-even. The zero frequency is denoted by $0$. The support fixes the required zero entries. Fourier positivity is exactly positive semidefiniteness. {span .paley-sources}`[Magsino–Mixon–Parshall, Proposition 2](https://arxiv.org/html/1907.05971#S3) · [Fourier conventions and witness calculations](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/fourier.md)`

Lovász's vertex-transitive identity gives $\vartheta_+\vartheta_-=n$. An upper bound $(1+o(1))\sqrt n$ on **each** side therefore gives the corresponding lower bounds. This is why the search tracks both Fourier cones and why a proof plan for one upper half still needs an argument for the other.

{span .paley-status}`Proof and verification` {span .paley-sources}`[Published Fourier LP proof, Proposition 2](https://arxiv.org/html/1907.05971#S3) · [Lovász's product theorem](https://doi.org/10.1109/TIT.1979.1055985) · [Lean-checked finite Fourier extraction on both sides](https://jig.so/p/7?s=20) · [Lean-checked Paley product identity](https://jig.so/p/7?s=11)`

Continue to the [two sharp bounds](./obstacles.md#sharp-comparison) or see how the [fixed gap](./obstacles.md#fixed-gap) would improve the clique bound.
