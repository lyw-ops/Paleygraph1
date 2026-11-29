# R251 · The prime root column under a fixed marked bias

**Research verdict.** For the family in the checked mission, removing the additive root bias and the positive scale cancels the entire column response at every eligible prime. Before removing the scale, the symmetric difference is exactly one quarter of the square of a single unbiased marked value in the normalization below. The bulk sign conclusion follows from solving the two stationary problems. [Mission and shared candidate](../coordination/missions/round-251/prime-biased-root-column.md)

## The actual rows

Let \(p\equiv1\bmod4\) be prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\tfrac12\log(4T+1)\), \(r=(4T+1)^{-1}\), and \(\delta=\tanh(t_*)=2T/(2T+1)\). All inner products and norms use counting measure. Let \(e=e_0,\ j=\mathbf1/\sqrt n,\ P=I-jj^\top\), and take the actual real symmetric centered Paley operator \(K\), with \(K^2=P,\ Kj=0,\ |K_{ij}|\le\sqrt p/n\). Write \(k=Ke\). Use the positive marked square root, zero bulk floor, and a bias \(h\) in any fixed compact subinterval of \((-2,2)\). For the odd difference take the fixed pair \(h,-h\), \(0<h<2\). This removes the even part of the scale exactly. The formulas also cover zero and one nonzero bias.

Write \((w,u)=(W_0,U_0)\), \(m=w(0)\), \(s=u(0)=\sqrt{4+m^2}\). At bias \(h\), set \(\Phi_h(W)_i=|W_i|\) off the mark and \(\Phi_h(W)_0=\sqrt{W(0)^2+4-h^2}\). The map \(W\mapsto\delta K\Phi_h(W)+he\) is a counting-norm contraction of constant at most \(\delta\), since every scalar activation is 1-Lipschitz. It has exactly one fixed point. With \(c_0=1\), the full solution is
\[
 c_h=\frac{hm}{4}+\sqrt{1+(hm/4)^2},\qquad
 U_h=c_h u,\qquad W_h=c_h w+he.                                      \tag{1}
\]
Indeed a positive multiple satisfies every bulk equation. At the mark its prescribed equation becomes \(c_h^2(m^2+4)=(c_h m+h)^2+4-h^2\), giving \(4c_h^2-2hmc_h-4=0\) and the displayed positive root. Substitution proves existence of this candidate and uniqueness identifies it with the actual row. In particular the marked product of \((U_h\pm W_h)/2\) is \(1-h^2/4\). All bulk zeros persist and every nonzero bulk sign is preserved. Both ordered bulk overlaps of opposite factors therefore vanish, as do their signed difference and their nonnegative sum. The sign of the marked \(W_h(0)\) can change and is retained in (1).

## Exact signed column and scale

Put \(R_h=W_h(0)-h=\delta\langle k,U_h\rangle=c_hm\). For **cand:fixed-bias-antisymmetric-root**, the pre-scaling observable and its exact weight are
\[
 B_h=\frac{R_h-R_{-h}}{2h}
    =\delta\left\langle k,\frac{U_h-U_{-h}}{2h}\right\rangle
    =\frac{m^2}{4},\qquad
 \frac{U_h-U_{-h}}{2h}=\frac m4\,u .                                \tag{2}
\]
Here \(c_h-c_{-h}=hm/2\) and \(c_hc_{-h}=1\). Thus the raw marked divided difference of the two \(W\)'s is \(1+B_h\). If the convention divides the difference by \(h\) instead of \(2h\), the bias-subtracted answer is \(m^2/2\). For comparison to zero, \((R_h-R_0)/h=m^2 c_h/[2(c_h+1)]\), also valid if \(m=0\), by the quadratic equation. All scale factors and their reciprocals are uniformly bounded here. Indeed \(g=\langle j,u\rangle/2\le1\) by the hard mass identity and \(|m|\le\delta\|k\|_\infty\|u\|_1\le 2\delta\sqrt{p/n}\).

The measurable scale \(c_h=U_h(0)/s\) can equally be read from the total activation mass. Once this scale is removed, the signed amplitude \(U_h/c_h-U_{-h}/c_{-h}\) is the zero vector. With unit marked activation the corresponding amplitude \(U_h/U_h(0)-U_{-h}/U_{-h}(0)\) is also zero. These equalities hold before taking a scalar product with \(k\), including at any marked sign switch. Dividing by the square root of the prescribed marked product alone leaves the same factor at \(h,-h\), so it only multiplies (2) by a fixed constant.

With only the additive drift removed, \(B_h=o(T^{-1/2})\) is **equivalent to**
\[
 \left|\sum_i k_i u_i\right|=o(T^{-1/4}).
                                                                         \tag{3}
\]
The root contribution \(k_0s=O(n^{-1/2})\) is negligible at this scale. The remaining signed weight is exactly \(|w_i|\) on the bulk of the unbiased stationary row. Equivalently the odd comparison samples the square of this one weighted sum, including its original root term. The entry and mass bounds above give only \(O(1)\) for (3). The 1-Lipschitz contraction and the unweighted moments of \(k\) supply no cancellation against these actual amplitudes by themselves.

The same calibration holds for a marked factor logarithm. Put \(d=\sqrt{4-h^2}\), \(\xi_h=\operatorname{asinh}(W_h(0)/d)\), and \(\xi_0=\operatorname{asinh}(m/2)\). Equation (1) gives
\[
 \sinh(\xi_h-\xi_0)=\frac{sW_h(0)-m U_h(0)}{2d}=\frac{hs}{2d}.
\]
Hence \((\xi_h-\xi_{-h})/2=\operatorname{asinh}(hs/(2d))\). Subtracting the value \(\operatorname{atanh}(h/2)\) at \(m=0\) leaves a quantity comparable to \(m^2\) for fixed \(0<h<2\), since \(s-2=m^2/(s+2)\) and the derivative in \(s\) is bounded above and below on the bounded range of \(s\). Removing the entire measured drift leaves zero.

## A control keeping the exact prime column, even at critical energy

For every sufficiently large eligible prime there exists a real symmetric operator \(K'\) with
\[
 K'j=0,\qquad (K')^2=P,\qquad K'e=k
\]
whose own unique hard stationary row has \(m'=0\) and \(E'=\|w'\|^2=\sqrt T\). One can also prescribe \(E'=T\). Thus even the precise prime column, its pairing with both actual stationary rows of the comparison operator, and the centered reflection identities admit a vanishing (2) at critical or greater energy. The construction changes the other columns. In particular it does not preserve the Paley Fourier multiplier or assert its entry bound on the full matrix.

**Choose the bulk masses.** Fix \(L=\sqrt T\) or \(L=T\). Set
\[
 g_L=\sqrt{1-(\delta^{-2}-1)L/4},\qquad
 \ell=g_L-1/\sqrt n,\qquad S=\ell\sqrt n,\qquad x_i=\sqrt n\,k_i .
\]
Here \(\delta^{-2}-1=1/T+1/(4T^2)\). Thus \(\ell\) tends to \(1\) or \(\sqrt3/2\), respectively. We seek two nonnegative bulk weights \(v_+,v_-\) on disjoint supports of mass \(S\) each, with their probability averages of \(x_i\) equal to
\[
 b_\pm=-k_0/\ell\ \pm\ \frac{\delta}{2\ell}
                  \left(2-\frac{2+2S}{n}\right).
\]
For \(w'=v_+-v_-\), \(u'=2e+v_++v_-\), these choices ensure
\[
 \langle j,w'\rangle=0,\quad \langle j,u'\rangle=2g_L,\quad
 \langle k,u'\rangle=2k_0+\ell(b_++b_-)=0,\quad
 \langle k,w'\rangle=\ell(b_+-b_-)=\delta(Pu')_0.                 \tag{4}
\]

**Realize the means and the energy simultaneously.** The fixed-degree single-column moment law for the actual prime \(k\) gives \(x_i\) limiting distribution \(\sqrt2\cos\Theta\), with \(\Theta\) uniform on the circle. Bounded support and polynomial approximation give this weak limit, hence each fixed interval strictly inside \((-\sqrt2,\sqrt2)\) of positive length has \(\gg n\) sites. Only this single-column consequence is used. [Prime column moments](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns) · [Application to the marked column](gpt-root-column-moment-trial-231.md#exact-mass-and-root-match)

Take bands \([0.80,0.85]\), \([1.25,1.30]\) and their negatives, off the mark. They strictly bracket \(b_+\) and \(b_-\) in the respective signs for all sufficiently large primes, since \(|k_0|=O(n^{-1/2})\) and the two positive limiting target values are \(1\) and \(2/\sqrt3\). For each sign, a convex mixture of the uniform probability measures on its two bands gives mean exactly \(b_\pm\). There is a second such mixture using one site from each band, or the uniform measure on its inversion orbit to preserve evenness. Each orbit has at most two sites and \(x\) is even. Multiply by \(S\) to obtain the prescribed masses. The diffuse construction has \(\|w'\|^2=O(S^2/n)=O(1)\). The concentrated one has \(\|w'\|^2\gg S^2\asymp n\) by Cauchy–Schwarz on its bounded support. Interpolating the two mixtures with the same parameter for both signs preserves (4), positivity, disjointness and evenness. Continuity gives a parameter with \(\|w'\|^2=L\).

**Complete the operator.** In the centered space put \(q=Pe,\ X=Pu',\ Y=w'/\delta\). Then \(\|q\|=\|k\|\) by the actual column identity. Also
\[
 \|X\|^2=L+4-4g_L^2=L/\delta^2=\|Y\|^2.
\]
Equation (4) says \(\langle q,X\rangle=\langle k,Y\rangle\) and \(\langle q,Y\rangle=\langle k,X\rangle=0\). These are all the cross conditions needed for simultaneous exchanges \(q\leftrightarrow k,\ X\leftrightarrow Y\). The exchange preserves the Gram matrix of the four vectors, so it defines a linear isometry even in the presence of dependencies. Squaring gives the identity. Extend it by the identity on the orthogonal complement in \(j^\perp\) and by zero on \(j\). This yields the claimed self-adjoint \(K'\), also preserving the inversion-even subspace. Now \(\delta K'u'=w'\), and \(u'\) is exactly the hard activation of \(w'\) at every site. Contraction establishes that this is the stationary row of \(K'\). Its two biased rows follow from (1) with \(m'=0\), making (2) identically zero. This control demonstrates the missing dependence on how the genuine operator acts beyond its marked column. It gives no prime-order counterexample for the actual \(K\).

## What would transfer to the original window

There is a spectral distinction even on the genuine prime operator. Use the hard stationary diagonal \(D\) with \(D_0=m/s\) and \(D_i=\operatorname{sgn}(w_i)\) on the bulk, allowing either sign at a zero. Put \(A=K-\delta PDP\) on \(j^\perp\), \(q=Pe\), and let \(\mu_q\) be the spectral measure of \(A\) at \(q\). The gap of \(A\) is at least \(1-\delta\). From \(Kw=\delta Pu\) and \(Dw=u-4e/s\) one gets \(Aw=4\delta q/s\). Consequently the two quantities in question have the following actual representations.
\[
 m=\frac{4\delta}{s}\int\lambda^{-1}\,d\mu_q,\qquad
 E=\|w\|^2=\left(\frac{4\delta}{s}\right)^2\int\lambda^{-2}\,d\mu_q.
\]
Opposite signs can cancel in the first integral. Cauchy–Schwarz gives \(m^2\le\|q\|^2E\), in the direction that bounds the root by the energy. Equation (3) gives no bound on the second integral by this argument. It would require an additional prime-specific implication to use (3) for the credited tail. The control above prevents deriving such an implication from the full marked column and the centered reflection identities alone. [R248 hard endpoint identities](gpt-hard-root-schur-reduction-248.md#hard-endpoint-identities)

Using a biased row to measure the **whole** centered response would give \(\|W_h-he\|^2/c_h^2=E\) identically. The earlier sufficient criterion \(E=o(\sqrt T)\) thus survives with precisely its old strength. For \(a=\lfloor\sqrt T\rfloor,\ b=4T\), the R227 comparison yields \(\max_{t\le b}\|z_t^0\|\le3\sqrt E\) for the zero-floor orbit. R220 D2 then gives the unscaled credited squared tail \(o(n^{7/6})\) on \([a,b)\) for the original orbit started at zero with floor \(1/T\) and each fixed positive threshold. The R250 signed flat mean pairing on its true two-sided spectral window remains equivalent to \(E=o(\sqrt T)\). This lane leaves that estimate, (3) for the real primes, and the original asymptotic tail open. The ordered nonzero-frequency Jacobi phase was outside the calculation. [R227 first-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R250 retained pairing](gpt-prime-mixed-boundary-saturation-250.md) · [R250 independent review](gpt-independent-audit-250.md)

## Reproducible checks

At \(p=5\) one can verify the constants by hand. The Fourier signs are \(0,-1\), so \(K=-P\). Here \(T=2,\ \delta=4/5\); \(w=(-v,v)\) with \(v=\delta\sqrt{4+v^2}/(2+\delta)\). Thus \(m^2=v^2=\delta^2/(1+\delta)=16/45\), giving \(B_1=4/45\).

The checker solves the three stationary problems independently at each prime, with \(h=-1,0,1\). It rounds the proposed rows to rationals, evaluates their Fourier residuals using 128-bit Arb balls and the integer Paley signs, and divides the counting residual norm by \(1-\delta\) to enclose the true stationary rows. It tests that the independently enclosed difference \(B_1-m^2/4\) contains zero and has absolute upper bound below \(10^{-9}\). The largest counting-norm error bound for any of the fifteen rows was below \(5.6\cdot10^{-13}\). The displayed values are rounded. All five enclosures have \(W_{-1}(0)<0<W_1(0)\). This is a finite check of the marked sign switch and the normalization. [Finite checker](paley-251-prime-biased-root-column-check.py)

| Prime | \(T\) | Unbiased \(m\) | \(B_1\) from the two biased solves |
|---:|---:|---:|---:|
| 5 | 2 | −0.596284794 | 0.0888888889 |
| 13 | 2 | −0.270921292 | 0.0183495866 |
| 97 | 4 | 0.008881776 | 0.0000197215 |
| 997 | 8 | 0.023332313 | 0.0001360992 |
| 4093 | 13 | −0.029918345 | 0.0002237768 |

Run from the canonical checkout. The mission export matched the saved same-stem mission byte for byte, and the coordinator record and seven named inputs matched the hashes in the assignment. This report is an agent research assessment.

~~~sh
python3 scripts/round_review.py check --current
python3 scripts/round_review.py mission --call prime-biased-root-column | diff - coordination/missions/round-251/prime-biased-root-column.md
PYTHONPATH=python .venv/bin/python -B research/paley-251-prime-biased-root-column-check.py
~~~
