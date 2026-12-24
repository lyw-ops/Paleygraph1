---
title: What can local positivity detect?
short_title: Local positivity
description: A relaxed row passes every sublinear support test for the nonsquare Schur complement while retaining a negative Fourier coefficient.
---

:::{div}
:class: paley-classic-intro

Can we detect a negative Fourier coefficient by inspecting small principal submatrices? R433 gives an example where every block up to the chosen size passes, even though the full spectrum has a negative entry.
:::

{span .paley-status}`Limit of a method · R433` For any sequence $k=o(\sqrt p)$, the example can be adjusted to pass all the tests on at most $k$ sites. It is **infeasible for ordinary theta**. The test at $k=\lfloor\sqrt p/2\rfloor$ remains open.

(local-matrix)=
## The matrix being tested

Use primes $p\equiv1\pmod4$, $t=\sqrt p$, $n=(p-1)/2$ and the group $Q$ of nonzero squares. Recall the [plus program](./problem-26.md#two-complementary-linear-programs). A real row $f$ satisfies $f(1)=1$, $f(x)=f(x^{-1})$ and $f=0$ on $D_-$. Its counting Fourier transform is $y$, with $Y=y(0)$. Feasibility requires $y\ge0$.

Write $A_f[x,z]=f(x/z)$, $C[x,z]=\chi(x-z)/t$ for $x,z\in Q$ and $P_0=J/n$, with $J$ the all-ones matrix. Consider
$$
B_f=(I-C)(A_f-YP_0).
$$
For $Y>0$ this is the scaled Schur complement obtained by removing the zero frequency from the additive Fourier block on zero and the nonsquares. The displayed formula defines the test directly.

The eigenvalues of $C$ lie in $[-1,1]$. The matrices share a multiplicative Fourier basis, so $B_f$ has eigenvalue zero on the constants and $(1-c_j)y_j$ elsewhere, where $c_j$ are the eigenvalues of $C$. Every feasible row therefore passes every principal-block positivity test.

Define $D_k(f)$ as the largest negative part of $v^*B_fv$ over unit vectors supported on at most $k$ sites. Passing all those tests means $D_k(f)=0$.

(flat-trial)=
## A row that fails globally

Relax Fourier positivity while retaining $|f|\le1$, $|y_j|\le t-1$, $0<Y\le t-1$ and the original symmetry, normalization and support. Take $e=\delta_1$ and, for sufficiently large primes, set
$$
f_0=e+\frac{4(t-2)}{p-5}1_{D_+}.
$$
There are $(p-5)/4$ sites in $D_+$. Thus $Y=t-1$ and
$$
m_2=\sum_Q f_0^2=1+\frac{4(t-2)^2}{p-5}\longrightarrow5.
$$
This row has the objective and energy one would look for in the [diffuse case](./obstacles.md#diffuse). A complete character sum calculation gives a nonzero frequency with $y_j\le-1/4+O(1/t)$. The failure persists as the field grows.

(local-mixing)=
## Why small blocks pass after mixing

For this trial $B_{f_0}$ has zero diagonal. A pointwise character sum estimate bounds every off-diagonal entry by $(7+o(1))/t$ in absolute value. Consequently
$$
D_k(f_0)\le(7+o(1))(k-1)/t.
$$

For $k\le\lfloor t/2\rfloor$, every such block of $B_e$ has least eigenvalue at least
$$
\ell_k=1-\frac{k-1}{t}-(1+1/t)\frac{k}{n}\ge\frac12-o(1).
$$
With $D=D_k(f_0)$, mix the rows by taking
$$
u=\frac{D}{D+\ell_k},\qquad f=(1-u)f_0+ue.
$$
Linearity gives $D_k(f)=0$. For $k=o(t)$ we have $u=o(1)$, so the objective loses only $o(t)$ and the energy stays bounded. Since $\widehat e$ is identically one, the negative Fourier entry stays negative. The mixed row depends on the chosen support size.

(local-cutoff)=
## The open scale

At $k=\lfloor t/2\rfloor$, the upper bound for $D_k(f_0)$ no longer tends to zero. The argument gives neither a vanishing subsequence nor a positive lower bound there. Even a positive lower bound for this trial would leave general relaxed rows to study.

A uniform positive lower bound on the defect at that scale for **all** relaxed sequences with $Y/t\to1$ and $m_2=o(t)$ would exclude diffuse saturation. Every genuine feasible row has zero defect.

{span .paley-sources}`[R433 in the chronology](./progress.md#r433) · [The conditional fourth moment bound](./reflections.md#fixed-height) · [Review scope](./about.md#how-to-read)`
