# R216. Signed Gram minima on an antipodal core

**The uniform prime question remains open.** We obtain a gap in both actual prime sectors from the multiplicities of paired quotients. A near-null sequence at \(h/\sqrt p\to1/4\) would have to satisfy \(|D/D|=o(p)\). Across the full window it must place at least \((1/1400-o(1))p\) ordered pairs beyond the first twenty occurrences per nonidentity quotient class. A separate deletion estimate on actual cores shows how any fixed overshoot of the absolute row threshold would produce surviving cores with the same row failure and a positive signed gap.

Research draft for `cand:antipodal-core-signed-gap`. The R215 coordinator and its ten named input hashes agree with the mission. Let \(p\equiv1\pmod8\) be prime, \(Q,N\) the nonzero squares and nonsquares, and \(n=(p-1)/2\). Let \(D=X\sqcup(-X)\subset Q\) have all distinct differences square, \(h=|X|\), \(k=2h\), \(k(k+1)\le n\). Use all rows of \(M_{z,x}=\chi(z-x)\), \(z\in N\), with \(\chi(0)=0\). Write \(G=M^\top M\), \(A=G_{X,X}\), \(F=G_{X,-X}\) in paired order, and \(H^\sigma=A+\sigma F\) in the unit orbit basis. Write \(\tau(u)=\sum_t\chi(t(t-1)(t-u))\). For distinct representatives the two sector entries are
\[
 H^\sigma_{ij}=-(1+\sigma)-\tfrac12\{\tau(x_j/x_i)+\sigma\tau(-x_j/x_i)\}.
\]
The diagonal is \(n+\sigma G_{1,-1}\). Reversing a representative leaves the even block fixed and conjugates the odd block by its coordinate sign. All sector assertions must therefore allow arbitrary real coefficients across pairs.

If the maximum absolute paired trace row is at most \((1-\gamma)p\), Gershgorin gives \(\lambda_{\min}(H^\sigma)\ge\gamma p/2-O(\sqrt p)\) for both signs. The error includes the sector diagonal correction and at most \(2(h-1)\) from the constant entries. The residual range is \(h\ge(1/4-\xi)\sqrt p\) for fixed small \(\xi>0\). Passing back to a partly invariant clique requires the R215 union-size margin.

## A deletion estimate on actual prime cliques

Write \(R_{i,\sigma}\) for the absolute paired trace row with the diagonal omitted. Retain its anchor pair. Delete \(s\) of the other pairs, where \(0\le s\le h-1\). The loss in this row is at most \(4s\sqrt p\) for *every* deletion. There is a choice for which **both** remaining signed sector minima are large. In increasing eigenvalue order put \(d=n-(2k/3-1)(1+\sqrt p)\). R215 gives \(\lambda_2(G_D)\ge d\), and \(d/p\ge c_2-o(1)\), where \(c_2=1/2-\sqrt2/3>0\).

If \(\lambda_1(G_D)>p/4\), every deletion already preserves that lower bound. Otherwise take a real unit minimum eigenvector \(v\). The zero-diagonal matrix \(nI-G_D\) has entries bounded by \(1+\sqrt p\), hence
\[
 m_i=|v_{x_i}|^2+|v_{-x_i}|^2
 \le 2k(1+\sqrt p)^2/(n-\lambda_1)^2=O(p^{-1/2}).
\]
Delete the \(s\) nonanchor pairs with the largest total squared coefficient. Their mass \(m\) is at least \(s(1-m_i)/(h-1)\) for \(h>1\). Every unit vector supported on the survivors has squared inner product at most \(1-m\) with \(v\), so its energy is at least \(m\lambda_2(G_D)\). This holds even if the first eigenvalue is multiple. It is a statement about the entire surviving Gram and requires no signs for its trial vectors.

In particular, if an actual cofinal prime family has a row at least \((1+\delta)p\) for fixed \(\delta>0\), take \(s=\lfloor\delta\sqrt p/8\rfloor\). The row still exceeds \((1+\delta/2)p\) up to the harmless possibility of equality. The surviving size is in the residual window since this row alone requires more than \(\sqrt p/4\) pairs. The original upper size bound persists. As \(h\le\sqrt p/(2\sqrt2)\), both surviving minima divided by \(p\) have liminf at least \(\min(1/4,c_2\delta\sqrt2/4)>0\). Thus any fixed overshoot on actual cores would supply actual cores with **both a failing row test and a positive signed gap**, whether or not the original cores were near-null. Existence of such an overshoot on actual window prime cliques is open. Approach to the threshold from below alone does not fund a fixed-size deletion while preserving failure.

## The joint law needed for the paired ratios

Let \(S(t)=\tau_p(t)/\sqrt p\), with the negative Frobenius trace convention, and put \(Z_\sigma(t)=S(t)+\sigma S(-t)\) on \(t\ne0,\pm1\). On the full smooth line the limiting law of \((S(t),S(-t))\) is that of independent semicircular random variables \(U,V\) on \([-2,2]\), each with density \(\sqrt{4-u^2}/(2\pi)\). The same law holds, with total mass \(1/8\) relative to \(p\), on the prime mask
\[
 \mathcal T_p=\{t:\chi(t)=\chi(1-t)=\chi(1+t)=1\}.
\]
This joint assertion needs more than the individual trace bounds or marginal laws.

Here are the details. Use the ordinary rank-two Legendre local system at \(t\) and its pullback by \(t\mapsto-t\) on the four-punctured line. Each geometric projection is \(\mathrm{SL}_2\). At \(t=1\) the first inertia has a nontrivial unipotent block and the second is unramified. Thus the kernel of projection to the second factor contains \((u,1)\) for a nonidentity unipotent \(u\). Its Zariski closure in the first factor is normal under the full first projection and contains a one-parameter unipotent subgroup (powers of \(u\)). The conjugates generate \(\mathrm{SL}_2\). Surjectivity to the second factor now gives the full product. This works in every odd characteristic, with an auxiliary characteristic-zero coefficient field of residue characteristic distinct from the field characteristic. [Katz, Chapter 15, opening paragraph](https://web.math.princeton.edu/~nmk/mellin331.pdf#page=73)

For fixed symmetric powers of degrees \(a,b\), their external tensor product is geometrically irreducible and has rank \((a+1)(b+1)\). If \(a+b>0\), it has no geometric coinvariants even after any quadratic Kummer twist. On an open line with \(s\) geometric punctures including infinity, these systems and twists are tame. Compactly supported \(H^0,H^2\) vanish, so the dimension of \(H_c^1\) is \((s-2)(a+1)(b+1)\). The trace formula and Weil II bound the complete sum after weight normalization by this dimension times \(\sqrt p\). For \(a=b=0\) the same bound holds for each nonconstant squarefree Kummer product, while the empty product counts the smooth parameters. Expanding the three distinct linear square masks, with their roots excluded, gives the factor \(1/8\). The symmetric powers span the one-variable polynomials and have semicircle mean zero at positive degree. The sign convention multiplies their traces by \((-1)^{a+b}\) and leaves the product law unchanged. Polynomial approximation proves the stated limits for continuous tests and for rectangles with null boundary. The same argument with any fixed list of distinct linear roots gives their independent square masks. [Deligne, Weil II, Corollary 3.3.4](https://publications.ias.edu/sites/default/files/Number40.pdf)

## A prime gap under a quotient-multiplicity condition

Work in the quotient group \(Q/\{\pm1\}\). For a nonidentity class \(b\) let \(m(b)\) count **ordered** distinct pairs of representatives with \([x_j/x_i]=b\), and set \(d=h(h-1)\). Thus \(\sum m=d\), \(m\le h\), and \(m_D(t)=2m([t])\) at a physical nonantipodal quotient. Every occupied class belongs to \(\mathcal T_p/\{\pm1\}\). Both square differences \(x_i-x_j,x_i+x_j\) are needed here. They also imply that the \(h\) distinct labels \(x_i^2\) form a local clique. The hypothesis on \(D\) says nothing comparable about the square image of an original partly invariant clique.

Put \(B_L=\sum_b(m(b)-L)_+\), for a fixed integer \(L\ge1\). For \(0\le t<16\) define \(I(t)=\mathbb E[((U+V)^2-t)_+]\). Both signs have the same limiting hinge mean. For the zero-diagonal matrix \(P^\sigma_{ij}=Z_\sigma(x_j/x_i)\) off the diagonal, we get the uniform estimate
\[
 \frac{\|P^\sigma\|_F^2}{p}
 \le t\frac{d}{p}+\frac{L}{16}I(t)+(16-t)\frac{B_L}{p}+o_{L,t}(1).                 \tag{1}
\]
Indeed charge \(t\) to every ordered pair. For the excess \((Z_\sigma^2-t)_+\) charge at most \(L\) copies of each class against the **complete paired** measure and the remaining copies at cost \(16-t\). Squaring removes the orientation sign, so there are two physical parameters per class. This halves the mask factor \(1/8\). Uniformity in \(D\) follows because the only error is in the complete sum. In particular the two traces are *not* assumed independent on the ratios selected by the clique. The use of capped multiplicities is related to the R212 single-trace tail bound. The independent factors, the double-adjacency mask, and the quotient by antipodes change its input, constants, and conclusion. [R212 prime count estimate](gpt-clique-trace-tail-counts-212.md)

As \(H^\sigma=nI-\sqrt p\,P^\sigma/2+O_{\rm op}(\sqrt p)\), an upper bound \(b<1\) on the limsup in (1) gives \(\liminf\lambda_{\min}(H^\sigma)/p\ge(1-\sqrt b)/2\) for arbitrary sector signs. The error includes the off-diagonal constant \(-(1+\sigma)\) and the antipodal diagonal correction. Since \(d/p\le1/8\), taking \(L=20,t=11/2\) gives
\[
  \limsup\max_\sigma\|P^\sigma\|_F^2/p
  \le 397/400+(21/2)\limsup B_{20}/p .                                  \tag{2}
\]
We used \(I(11/2)<61/250\), certified below. Thus \(\limsup B_{20}/p<1/1400\) suffices for a fixed gap in **both** sectors. In particular, \(B_{20}=o(p)\) permits arbitrarily large multiplicities and gives a lower bound \((1-\sqrt{397/400})/2\) on the normalized minima. No bounded-energy hypothesis is imposed. Conversely any cofinal near-null sequence must have \(\liminf B_{20}/p\ge1/1400\) by applying (2) on subsequences. This is a positive fraction of ordered pairs *after* the first twenty occurrences of each nonidentity quotient class. Neither the identity nor the obligatory antipodal quotient contributes.

At the more delicate endpoint \(h/\sqrt p\to1/4\), any hypothetical near-null sequence satisfies, for **every fixed** \(L\),
\[
                    B_L/d\longrightarrow 1.                                  \tag{3}
\]
Indeed \(\|P^\sigma\|_{\rm op}\ge(1-o(1))\sqrt p\) in the near-null sector, and \(16d/p\to1\). Therefore the pair-weighted mean of \(16-Z_\sigma^2\) tends to zero. For each fixed \(e>0\) only \(o(d)\) pairs have \(Z_\sigma^2\le16-e\). Capped copies on the other classes are at most \(L(p/16)(\Pr((U+V)^2>16-e)+o_e(1))\). The probability tends to zero with \(e\) because the product law has no endpoint atom. Divide by \(d\sim p/16\) and send \(e\) down to zero. This proves (3), also when the exceptional sector switches sign along the sequence. In contrast, an extremal absolute row at this endpoint controls only \(h-1\) pairs.

The relation to the normalized cross-Gram is exact. The half Gram satisfies \(A\preceq pI\) and \(A/p\succeq(1/2-1/(2\sqrt2)-o(1))I\) by full-field correlation and the size of a transversal. For invertible \(A\),
\[
 \min_{\sigma}\lambda_{\min}(A^{-1/2}H^\sigma A^{-1/2})
 =1-\|A^{-1/2}FA^{-1/2}\|.
\]
Consequently the positive gaps from (1) and the deletion estimate also give a fixed gap from one in this norm. R208 full column rank on proper prime subsets rules out a zero minimum at any isolated eligible prime. It gives no asymptotic estimate of this order.

There is a simple set-level consequence at this endpoint. Taking \(L=1\) in (3) yields \(\#\{b:m(b)>0\}=o(h^2)\), equivalently \(|D/D|=o(p)\). Thus **a fixed positive density of distinct physical quotients rules out a signed near-null sequence at \(h/\sqrt p\to1/4\)**, even if the usual multiplicative energy divided by \(k^2\) diverges. This statement is uniform for each fixed lower density, by contradiction on a subsequence. It is stronger than a conclusion about the one root row or a bounded-energy assumption at this endpoint.

In fact this gives a fixed strip **above** the old size threshold. Suppose at least \(\theta p\) distinct nonidentity quotient classes occur, for fixed \(\theta>0\). Choose \(e>0\) small enough that \(\Pr((U+V)^2>16-e)/16<\theta/2\). For all sufficiently large primes, fewer than \(\theta p/2\) admissible classes are in that tail, for each sign. Thus at least \(\theta p/2\) occupied classes each cost at least \(e\) in the Frobenius deficit \(16d-\|P^\sigma\|_F^2\). Whenever \(h\le\frac14\sqrt{1+e\theta/4}\,\sqrt p\), both normalized minima have liminf at least \((1-\sqrt{1-e\theta/4})/2>0\). This uses only the number of distinct quotients of the actual core, allowing arbitrary multiplicities on the others.

One can also read the sign requirement without an optimizer here. Put \(W=P^\sigma/4\). Since \(|W_{ij}|\le1\) and \(4h/\sqrt p\to1\), sector near-nullity is equivalent to \(\lambda_{\max}(W)/h\to1\). This is equivalent to
\[
 h^{-3}\sum_{i,j,l}W_{ij}W_{jl}W_{li}\longrightarrow1 .
\]
For necessity, the squared sum of the other eigenvalues is at most \(h^2-\lambda_{\max}^2=o(h^2)\), so their cubes sum to \(o(h^3)\). Conversely \(\operatorname{tr}W^3\le\lambda_{\max}(W)\operatorname{tr}W^2\le\lambda_{\max}(W)h^2\). A fixed positive fraction of triples with product bounded away from one therefore gives a gap at the endpoint, even for very few distinct quotients. The product is invariant under sign changes of representatives. We have no prime estimate forcing that fraction when the ratio set is sparse.

## What an extremal prime row can detect

The joint law shows that fixing the anchor at \(1\) and requiring all individual orbit and anchor adjacencies permits a fixed positive density of classes with \(Z_+(t)>4-e\), for every fixed \(e>0\). For the odd sector choose the rectangle where one trace is near 2 and the other near \(-2\), orienting each class as needed. The absolute value is well defined on the class. This eliminates a pointwise saving in the paired Hasse bound on the admissible mask. It gives two more precise obstructions.

*Actual cliques below the window.* Fix one of those open trace rectangles and the sign. Starting with the anchor, after choosing \(j\) representatives insist that \(z\) and all \(z\pm x_l\), \(1\le l\le j\), are squares. The \(2j+1\) roots are distinct, and \(\chi(2)=\chi(-1)=1\), so this enforces every adjacency of the enlarged antipodal clique. There is a fixed polynomial minorant of the rectangle indicator with strictly positive product-semicircle integral: approximate a nonnegative continuous bump supported inside it uniformly by a polynomial and subtract the approximation error. The expanded square mask against this polynomial counts at least
\[
     c_e\,2^{-(2j+1)}p-O_e((j+1)\sqrt p)
\]
candidates, by the preceding tame estimate on the line punctured also at these roots. The coefficients of the expanded mask have absolute sum one, and the smooth-count error for the trivial term is absorbed above. For every fixed \(b<1/4\), this is positive through \(j\le b\log_2 p\) for sufficiently large eligible primes. We obtain actual antipodal cliques of logarithmically growing size with *every* nonanchor term of the chosen row above \((4-e)\sqrt p\) in absolute value. The normalized row sum itself tends to zero here, and both sector minima divided by \(p\) tend to \(1/2\) by the size bound. This obstructs saving a fixed factor from local pair compatibility alone, even if any fixed number of mutual clique constraints are imposed.

*Prime sets at the requested size with only anchor adjacency.* Take any \(1/4<a<1/(2\sqrt2)\) and \(e>0\) with \((4-e)a>1\). Use a reservoir of one representative per eligible pair from the positive-density rectangle for the even sign. A set of \(h=\lfloor a\sqrt p\rfloor\) pairs including the anchor has a row exceeding \(p\) by a fixed fraction. There exist such **anchor-adjacent sets** with *both* true minima \((1/2+o(1))p\) and normalized cross-Gram norm \(o(1)\). The following argument does not enforce adjacency between distinct nonanchor pairs.

On the full reservoir, for either sign subtract the constant sector diagonal from \(H^\sigma\) and divide by \(p\), giving a symmetric zero-diagonal matrix \(B\) of order \(m\asymp_e p\). Since the original sector is a compression of a Gram between 0 and \(pI\), \(\|B\|\le1\). Entries are \(O(p^{-1/2})\). Choose exactly \(h-1\) pairs without replacement. In the expansion of \(\operatorname{tr} B_{\rm sample}^4\), each term with \(l\) distinct indices receives the factor \((h-1)_l/(m)_l\), using falling factorials. Terms with two or three indices are nonnegative. The unweighted two-index sum is \(O(1)\) by the entry bound. The three-index sum is at most \(2\sum_i(\sum_j B_{ij}^2)^2\le2m\), and the signed four-index sum is at most \(\operatorname{tr} B^4\le m\). The expectation is consequently \(O_e(p^{-1/2})\). Applying this to the sum for both sectors gives a sample with both operator norms \(o(1)\). Restoring the single anchor contributes at most \(O(\sqrt{h/p})=o(1)\) to either centered norm. Now \(A=(H^++H^-)/2=(p/2)I+o_{\rm op}(p)\) and \(F=(H^+-H^-)/2=o_{\rm op}(p)\). This is a cofinal prime separation on a relaxation with the correct numerical size. It identifies the missing role of *mutual* adjacency at square-root size. A finite instance with a directly verified missing edge is given below.

## Square subfield controls in both root classes

Take \(q=r^2\), \(r\) an odd prime in either class modulo four, and antipodal subsets of \(\mathbb F_r^\times\). They are all actual local cliques upstairs. This is a control on the subfield family only. On smooth base parameters,
\[
 \tau_q(t)/r=2-(\tau_r(t)/\sqrt r)^2.
\]
The full-line joint law just proved applies downstairs, including at \(r\equiv3\pmod4\) because it used independent inertia at \(1,-1\). There is no downstairs square mask in this control. The absolute paired trace divided by \(r\) has limiting distribution \(|V_+|=|4-U^2-V^2|\) or \(|V_-|=|V^2-U^2|\), the same on the pairs modulo sign. Removing \(0,\pm1\) costs \(O(1)\) parameters. For a fixed anchor, its other pair ratios form a subset of these \((r-3)/2\) pairs. For any fixed cutoff \(s\ge0\), summing the hinge on the full set yields
\[
  R_{i,\sigma}/q\le s(h-1)/r+\tfrac12\mathbb E[(|V_\sigma|-s)_+]+o(1).
\]
It holds for **every** anchor and subset simultaneously since the complete upper sum is independent of them. At fixed limiting size the top order statistics at anchor 1 actually attain the optimal trimmed sum: choose the pairs with largest values. Thus controlling the worst row here requires trimming the distribution, even though signed operator control follows separately.

In the numerical window \(h/r\le1/(2\sqrt2)\), the plus bound at \(s=7/5\) is at most \(7/(10\sqrt2)+489/1000+o(1)<0.985+o(1)\). For minus, Cauchy–Schwarz and \(\mathbb E[V_-^2]=2\) give \(R_{i,-}/q\le\sqrt{h/r}+o(1)\le2^{-3/4}+o(1)\). Thus the paired **absolute** test itself passes uniformly on the in-window subfield controls in both root classes. In particular this family cannot refute the prime row proposal at the required size.

For the true spectra, R211 gives, on any subfield subset, an operator error at most \(3r^{3/2}/2\) from the model \(nI-(1+r/2)(J-I)\), by the Gram formula. For \(2h/r\to c>0\), its even minimum divided by \(q\) tends to \((1-c)/2\), and the whole odd block divided by \(q\) tends in operator norm to \(I/2\). The reason is that the ordinary all-ones direction is even and \(J\) vanishes on the odd subspace. [R211 subfield operator estimate](gpt-weighted-clique-trace-second-moment-211.md)

Outside the numerical window there is a **cofinal separation on actual cliques**. Write \(\eta=\mathbb E|V_+|-2>0\): the mean of \(V_+\) is 2 and \(V_+<0\) on an open set of positive measure. For the full subfield every even row ratio \(R_{i,+}/q\to1+\eta/2\). Fix \(0<\delta<\min(\eta/4,1-1/\sqrt2)\) and retain any antipodal subset with \(2h/r\to1-\delta\). Every retained even row loses at most \(2\delta q+o(q)\), since an omitted pair costs at most \(4r\). These rows still exceed \(q\) by a fixed fraction while the normalized sector minima tend to \(\delta/2\) and \(1/2\), respectively. The normalized cross-Gram also stays uniformly below one since \(A\preceq qI\). At the **full** subfield the even indicator is an exact null vector: the norm quadratic of a nonsquare row sums to \(-1\) over the base field, of which the zero-coordinate contribution is already \(-1\). The odd sector retains its asymptotic minimum \(q/2+o(q)\). The full null and the near-full positive gap have different sizes and conclusions. [R215 full-subfield calculation](gpt-large-quotient-overlap-signed-deficit-215.md) · [Square-order scope](square-order-control.md)

## Rational estimates and finite replay

For the two hinge integrals above we used polynomial **upper bounds**. For convex \(f\) on \([-4,4]\) let \(B_m f(v)=\mathbb E f(8J/m-4)\) with \(J\sim\operatorname{Binomial}(m,(v+4)/8)\). Jensen gives \(f\le B_m f\) pointwise. The semicircle has odd moments zero and even moments \(\mathbb E U^{2j}=\binom{2j}{j}/(j+1)\), by integration of its density. Independence and binomial expansion therefore evaluate the polynomial integrals exactly. With \(f(v)=(v^2-11/2)_+\), \(v=U+V\), the floor of \(10^6\mathbb E B_{512}f\) is 243091. With \(f(v)=(|v|-7/5)_+\), \(v=4-U^2-V^2\), the floor of \(10^6\mathbb E B_{128}f\) is 977760. These rational inequalities justify (2) and the positive absolute-row margin on in-window square controls.

The checker constructs every nonsquare character row. Over the quadratic extension the character of \(a+bu\) is computed as the base character of \(a^2-db^2\) for \(u^2=d\) a nonsquare. Every Gram entry is checked against the separate cubic sum formula, using exact integer additive convolution for the prime traces and the smooth Frobenius-squared relation in the extension. The two true minimum columns are floors in units of \(q/1000\), and the cross column is the **ceiling** of \(1000\|A^{-1/2}FA^{-1/2}\|\). The latter uses \(tA\pm1000F\succeq0\). Positive semidefiniteness is tested by nonnegativity of all coefficients of \(\det(TI+M)\) for symmetric integer \(M\), whose roots are real. All square-window sizes are the largest even sizes satisfying the numerical upper bound, and all in-window examples satisfy \(h\ge\sqrt q/4\).

| Field order | Set | Pairs | Max even row | Max odd row | Even min | Odd min | Cross |
|---:|---|---:|---:|---:|---:|---:|---:|
| 113 | Actual prime, \(X=(1,8,52)\) | 3 | 32 | 32 | 353 | 495 | 324 |
| 137 | Actual prime, \(X=(1,8,17)\) | 3 | 24 | 16 | 326 | 525 | 262 |
| 12289 | Prime anchor-adjacent set, fails cliquehood | 38 | 12596 | 5536 | 417 | 420 | 124 |
| \(103^2=10609\) | Subfield window | 36 | 10196 | 4192 | 141 | 429 | 565 |
| \(103^2\) | Omit one subfield pair, outside window | 50 | 11564 | 5280 | 9 | 411 | 963 |
| \(103^2\) | Full subfield | 51 | 11576 | 5280 | 0 | 411 | 1000 |
| \(109^2=11881\) | Subfield window | 38 | 11180 | 4608 | 145 | 431 | 555 |
| \(109^2\) | Omit one subfield pair, outside window | 53 | 12656 | 6016 | 9 | 415 | 965 |
| \(109^2\) | Full subfield | 54 | 12668 | 6016 | 0 | 415 | 1000 |

At 113 the exact spectra are \((40,40,64)\) and \((56,56,80)\). At 12289 the construction chooses the largest even absolute terms at anchor 1, breaking ties by increasing positive representative below \(p/2\). All anchor edges and antipodal edges exist, but \(2024-613=1411\) is a nonsquare. Its failing row coexists with \(\|A^{-1/2}FA^{-1/2}\|\le0.124\). For the nonfull square controls we use the same ordering at anchor 1 among base-field pairs. These are selected examples, with no assertion about maxima over prime cliques.

Replay from the checkout root:
```sh
.venv/bin/python -B research/paley-216-antipodal-controls.py
```

The replay exited zero with Python 3.12.11 and python-flint 0.9.0. Checker SHA-256 is `5db3b0f95a26e0a587a2c2e8d46075219f9065584df395df130db51aa534b856`; stdout SHA-256 is `6d06d0d05affd6e12d52452ac31f957a1f21340ac077472ed26470a2ac741dea`. [Exact checker](paley-216-antipodal-controls.py)

## Verdict and remaining estimate

**Partial positive result for the true prime sectors. The uniform absolute row test and the unrestricted antipodal prime gap remain open.** Both sectors have a uniform positive minimum when the excess beyond twenty occurrences per nonidentity quotient class has limsup below \(p/1400\) in the normalized sense of (2). A positive density of distinct quotients gives another signed gap in a fixed strip above \(h=\sqrt p/4\). At the endpoint a near-null sequence would require \(|D/D|=o(p)\) and near-maximal signed triangle products in its chosen sector. The deletion theorem shows exactly how a strict row overshoot could persist after removing any near-null direction on actual prime cores. The explicit prime row overshoot at 12289 uses a relaxed set. None of the controls gives cofinal row failure or a near-null witness on eligible actual prime cliques.

For the full residual window the strongest remaining sufficient estimate from (1) retains the actual trace on the repeated classes. For either sign and any fixed \(L,t\) as there, it suffices to bound
\[
 \frac1p\sum_b(m(b)-L)_+\,(Z_\sigma(b)^2-t)_+
 \;<\; 1-t\frac{h(h-1)}p-\frac{L}{16}I(t)
\]
by a fixed margin, eventually, for both signs. With \(L=20,t=11/2\), a limsup of the left side strictly below \(3/400\) suffices throughout the window. Conversely a near-null sequence needs liminf at least \(3/400\) for its chosen sign. Thus the remaining arithmetic input concerns the alignment of *excess quotient multiplicity* with the upper *paired* trace tail on actual cores. Failure of this moment bound would still leave signed cancellation available. A fixed row needs its own cancellation among just the \(h-1\) ratios anchored at one vertex. The dense prime reservoir and the logarithmic actual cliques show why complete equidistribution cannot be transferred to that row at square-root size.

R215 transfers a core gap to a partly invariant \(K\) with multiplier \(-1\) only under \(|K\cup(-K)|\le(3/4-\delta)\sqrt p\) for fixed \(\delta>0\), using concentration on the complete pairs in a single real sign sector and \(\|M\|\le\sqrt p\). The partial results transfer when the actual core meets their hypotheses, together with the already controlled smaller-core range. No closure of \(K\) under squaring is required. In the opposite direction an eligible cofinal actual prime core with a sector minimum \(o(p)\) would give full overlap \(\eta=1\) and an R208 signed clique-supported completion witness. The larger-union estimate, other orders, long chains, diffuse multiplicities, the full prime PSD completion and ordinary prime theta remain open. This is a researcher assessment for the named candidate.
