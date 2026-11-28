# Dilation bounds for the receiver time-frequency rows

On the receiver-growth branch, the weighted power of the actual nearby time-frequency rows has a nonnegative dilation profile. Each nonzero Fourier coefficient of this profile is \(O(H/T^{5/2})\), uniformly over the target primes. This gives a subcritical bound for short-arc averages and a necessary dispersion inequality for a critical comparison. The undilated power remains open. These deductions await independent review.

## The physical-coordinate quadratic form

Use the original positive floor and the hypotheses of the [nearby time-frequency test](delayed-window-passage-receiver-nearby-time-modes.md). Here \(G_{\rm amb}=\widehat Q\) is the physical index group of order \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), and \(H\gg\sqrt T\) with \(H=o(T)\). Refine the earlier fixed receiver partition by cardinality before selecting a piece. Since its support has size \(O(\sqrt n)\), a bounded number of parts of size at most \(c\sqrt n\) suffices for any fixed \(c>0\). Select a part retaining a fixed fraction of the positive signed pairing, and perform the spatial-frequency deletions with that part's first norm. Write \(f\) for this piece, \(\|f\|_1=\beta T\) with \(T^{-1/4}\ll\beta=O(1)\), and \(\|f\|\ll R\). The lower bound on \(\beta\) uses the same raw pairing and terminal fourth-moment argument as the [spatial-band test](delayed-window-passage-receiver-spatial-band.md). All constants may depend on the fixed refinement.

Write \(\zeta_h=X_h^\circ\) for the resulting negative-sector rows. They are obtained from the actual states, with the window phases from (5) of the nearby time-frequency test and its subsequent spatial deletions. Set \(a_h=\|\zeta_h\|\), \(F=\operatorname{diag}(f)\), and \(G=\operatorname{supp}f\). The test yields
\[
 \sum_h a_h^2\ll H/\sqrt T,\qquad
 E=\sum_h\|F^{1/2}\zeta_h\|^2\gg 1/(\beta H).
 \tag{1}
\]
For each nonzero row let \(D_h\) contain \(G\), the mark, and every site with \(|\zeta_h(i)|>L_0 a_hn^{-1/4}\), where \(L_0\) is sufficiently large and fixed. Then \(|D_h|\le(c+L_0^{-2})\sqrt n+1\). With \(I_D\) the coordinate restriction, use the [positive-sector interpolation](delayed-window-passage-positive-sector-height-cap.md#exact-removal-of-the-high-input-sites)
\[
 S_h=\zeta_h-P_+I_{D_h}^*(I_{D_h}P_+I_{D_h}^*)^{-1}I_{D_h}\zeta_h .
 \tag{2}
\]
For sufficiently small \(c\), the inverse has bounded norm by \(P_+=(I-J+K)/2\) and flatness. This also holds on complex vectors. Set \(S_h=0\) for a zero row. We have \(JS_h=0\), \(P_-S_h=\zeta_h\), and \(S_h=0\) on \(D_h\). Off \(D_h\), the interpolation costs \(O(n^{-1/2}\sqrt{|D_h|}\,a_h)\) per site. Thus
\[
 \|S_h\|\ll a_h,\qquad \|S_h\|_\infty\ll a_hn^{-1/4},\qquad
 4E=\sum_h\langle S_h,KFK S_h\rangle .
 \tag{3}
\]
The identity uses \(KS_h=S_h-2\zeta_h\) and \(S_h|_G=0\). Once its holes are chosen, the interpolation acts on one time-frequency row at a time. It introduces no new original time frequencies into that row.

## Uniform bounds on the dilation coefficients

Put \(B=KFK\) and \(A=\|f\|/\sqrt n\). Flatness gives \(0\le B_{ii}\ll\|f\|_1/n\). Let \(d(u)\) count ordered pairs \(x\ne y\) with \(|B_{xy}|>u\). With \(\kappa_x(i)=\sqrt nK_{ix}\), sum the entries of \(B\) over these pairs with their actual signs. Cauchy–Schwarz in normalized counting measure, followed by the [second moment for weighted Jacobi column products](delayed-window-passage-large-coefficients.md#moments-for-quadratic-sums-and-their-prefixes) at \(s=1\), gives
\[
 u,d(u)\ll A\bigl(\sqrt{d(u)}+p^{-1/4}d(u)\bigr).
\]
Here the arithmetic input is the four-shift moment comparison from the two lifts and [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). For \(\lambda=C A p^{-1/4}=O(T^{-2})\) with \(C\) sufficiently large, \(d(u)\ll A^2/u^2\) for \(u\ge\lambda\). It follows that
\[
 \sum_{x\ne y:\,|B_{xy}|>\lambda}|B_{xy}|
 \le \lambda d(\lambda)+\int_\lambda^\infty d(u)\,du
 \ll A p^{1/4}=O(T^{-1/2}).
 \tag{4}
\]
Against \(\overline{S_h(x)}S_h(y)\), these exceptional entries cost \(O(n^{-1/2}T^{-1/2}\sum_h a_h^2)=O(H/T^{5/2})\) in total. The diagonal costs \(O(\beta H/T^{5/2})\). Both are \(o(1/(\beta H))\).

For \(z\in Q\), write \((D_z S)(i)=i(z)S(i)\) and define the nonnegative profile
\[
 \mathcal Q(z)=\sum_h\|F^{1/2}K D_z S_h\|^2 .
\]
At the identity \(\mathcal Q(1)=4E\). In normalized Fourier coefficients on \(Q\), using additive notation in \(G_{\rm amb}\),
\[
 \widehat{\mathcal Q}(d)=\sum_h\sum_{y-x=d}B_{xy}\overline{S_h(x)}S_h(y),\qquad
 \widehat{\mathcal Q}(0)\ll\beta H/T^{5/2}.
 \tag{5}
\]
For a nonzero \(d\), the retained entries cost at most \(\lambda\sum_h\|S_h\|^2\) by Cauchy–Schwarz on a single shift. Add the total exceptional cost from (4). This proves
\[
 \sup_{d\ne0}|\widehat{\mathcal Q}(d)|\ll H/T^{5/2}.
 \tag{6}
\]
In particular a relation of retained off-diagonal pairs of power-weighted adjacency norm \(o(T^{5/2}/(\beta H^2))\) is removable. The weights can be taken proportional to \(a_h^2\) and the adjacency norm is on physical indices. The same is true of a relation of power-weighted cardinality \(o(T^4/(\beta H^2))\), by the height cap in (3).

## Short arcs and the undilated row

Set \(D_*=T^{5/2}/(\beta H^2)\). For every probability \(\omega\) on \(Q\) let \(\omega_d=\sum_z\omega(z)d(z)\). Then (5) and (6) give
\[
 0\le\sum_z\omega(z)\mathcal Q(z)
 \ll \frac{\beta H}{T^{5/2}}+\frac{H}{T^{5/2}}\sum_{d\ne0}|\omega_d|.
 \tag{7}
\]
This estimate is subcritical if the sum of the nontrivial Fourier magnitudes is \(o(D_*)\). For any generator \(g\) of \(G_{\rm amb}\), use the Fejér probability
\[
 \omega_L(z)=\frac1{nL}\left|\sum_{j=0}^{L-1}g(z)^j\right|^2,
 \qquad 1\ll L=o(D_*).
\]
Here \(2L<n\) eventually. The Fourier mass off zero is \(L-1\), also for all translates. On the arc \(\|\arg g(z)/(2\pi)\|_{\mathbb R/\mathbb Z}\le1/(4L)\), the probability is at least a fixed multiple of \(L/n\). Positivity gives a mean \(o(1/(\beta H))\) of \(\mathcal Q\) on every translate of this arc. Uniform averaging over \(Q\) bounds the fraction of critical dilations by \(O(\beta^2H^2/T^{5/2})\), for any fixed threshold in units of \(1/(\beta H)\).

For the undilated comparison, fix arbitrary centers \(i_h\in G_{\rm amb}\), write \(|i-i_h|_g\) for the least absolute representative in generator \(g\), and put \(b=\|f\|_\infty\). Multiplying each \(D_z S_h\) by the unit scalar \(\overline{i_h(z)}\) preserves \(\mathcal Q(z)\). Apply the squared triangle inequality after \(F^{1/2}K\), using \(\|F^{1/2}K\|^2\le b\). By the exact Fejér identity
\[
 \sum_z\omega_L(z)|i(z)\overline{i_h(z)}-1|^2
 =2\min\{1,|i-i_h|_g/L\},
\]
the critical lower bound \(\mathcal Q(1)\gg1/(\beta H)\) and (7) imply
\[
 \sum_h\sum_i |S_h(i)|^2\min\{1,|i-i_h|_g/L\}
 \gg \frac{1}{b\beta H}
 \tag{8}
\]
for every generator and every choice of centers. An upper bound of order \(o(1/(b\beta H))\) in (8) for one generator and one set of centers would exclude critical receiver growth. The existing bounds only control the averaged power and total row norms. The first fixed-threshold negative-spectrum tail and the other compensation branches remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-packet-gram-check.py) constructs nearby time frequencies from the actual negative states on the original floor and takes four or eight rows per comparison. It uses a cardinality cap for the finite receiver piece, checks the interpolation and undilated power, and evaluates all dilations by FFTs on the weighted output sites. Selected Fourier coefficients are independently evaluated by the physical Gram diagonals. Two settings on the early and late pairs at \(p=997,12553,100049\) give absolute residuals below \(5\times10^{-18}\) for these identities and the Fejér formulas. At \(p=100049\), on the early pair \((7,18)\) in the four-row replay, \(\mathcal Q(1)\) was about \(1.48\times10^{-8}\) and the Fejér mean at \(L=55\) was about \(3.13\times10^{-9}\). These floating-point checks concern the identities on finite rows. The prime-uniform estimates use the four-shift bound above.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-packet-gram-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-packet-gram-check.py --primes 997 12553 100049 \
  --rows 8 --frequency-cut 12 --block 2 --credit-cap 1
~~~
