# A positive resolvent bound for the genuine centered frozen power

Unreviewed calculation for the centered freeze in [R263](round-263-centered-root-mean-response.md). It applies the angular cut to the genuinely centered contraction \(U=KPMP\) on \(P\mathbb R^n\), with \(A=(I+U)/2\), rather than to the normal completion with separate streams. The original debit, signed drift and any unpriced activity in the comparison are not modified.

## A positive measure constructed from finite-dimensional resolvents

Work on the complexification of the centered space and use the adjoint convention induced by the usual Hermitian norm. For \(0<r<1\), \(\alpha\in[-\pi,\pi]\), put
\[
 R_{r,\alpha}=(I-r e^{i\alpha}U)^{-1},\qquad
 W_r(\alpha)=R_{r,\alpha}^*(I-r^2 U^*U)R_{r,\alpha}.
\]
The inverse exists by the convergent geometric series, and \(W_r(\alpha)\) is positive. Multiplying on the left and right by the inverse resolvents shows
\[
 W_r(\alpha)=R_{r,\alpha}+R_{r,\alpha}^*-I
 =I+\sum_{k\ge1}r^k(e^{ik\alpha}U^k+e^{-ik\alpha}(U^*)^k).
\]
Write \(d\alpha/(2\pi)\) for normalized measure. The total matrix mass is \(I\), and therefore
\[
 \int_{-\pi}^{\pi}
       \left(\frac{1+e^{-i\alpha}}2\right)^L W_r(\alpha)\,\frac{d\alpha}{2\pi}
      =\left(\frac{I+rU}2\right)^L.
 \tag{1}
\]
At each prime one can let \(r\uparrow1\) in this identity. No assumption about diagonalizability, eigenvector conditioning or norms of separately propagated corrections enters. On \(|\alpha|>\omega\) the scalar multiplier in (1) is at most \(\exp(-L\omega^2/8)\) in absolute value. For any centered real \(u,w\), positivity and Cauchy–Schwarz bound the high-angle integral paired with \(u,w\) by this exponential times \(\|u\|\|w\|\), uniformly in \(r\).

For \(0<\omega<1\), choose \(\rho=1-\omega\). The scalar Poisson kernel \(\mathcal P_\rho(\alpha)=(1-\rho^2)/(1-2\rho\cos\alpha+\rho^2)\) is at least \(1/(2\omega)\) for \(|\alpha|\le\omega\), since the denominator is at most \((1-\rho)^2+\rho\alpha^2\le2\omega^2\). Its absolutely convergent Fourier series gives
\[
 \int\mathcal P_\rho(\alpha)W_r(\alpha)\,\frac{d\alpha}{2\pi}
     =W_{\rho r}(0).
\]
Consequently \(\int_{|\alpha|\le\omega} W_r(\alpha)\,d\alpha/(2\pi)\preceq 2\omega W_{\rho r}(0)\) in quadratic form order. Applying Cauchy–Schwarz in (1) and then letting \(r\uparrow1\) establishes
\[
 |\langle A^L u,w\rangle|
 \le e^{-L\omega^2/8}\|u\|\|w\|
 + 2\omega\sqrt{\langle u,W_\rho(0)u\rangle
                  \langle w,W_\rho(0)w\rangle}.
 \tag{2}
\]
In particular the expression involving the block power and the true terminal is localized without referring to the eigenvalues of the nonnormal centered operator.

## The exact two-column price at a real resolvent

With \(C=PMP\), \(q=Pe_0\), \(j=\mathbf1/\sqrt n\), \(h=PMj\), and \(\varepsilon_b^2=1-M(0)^2\), the true terminal bulk slopes give
\[
 I-U^*U=I-C^2=\varepsilon_b^2 q q^*+ h h^*
\]
on the centered space. If \(R_\rho=(I-\rho U)^{-1}\), then
\[
 \langle w,W_\rho(0)w\rangle=
 (1-\rho^2)\|R_\rho w\|^2
 +\rho^2\!\left(\varepsilon_b^2|\langle q,R_\rho w\rangle|^2+
                           |\langle h,R_\rho w\rangle|^2\right).
 \tag{3}
\]
This uses one actual resolvent for the marked and mean directions. Also \(R_\rho=(K-\rho C)^{-1}K\) on \(P\), so the inverse in (3) is that of a real self-adjoint pencil, with inverse norm at most \(1/(1-\rho)\). This pencil uses \(U\), whereas the older static rooted resolvent used \(A\); the conclusions here concern the outgoing power at the angular scale of (2), not an estimate on that older window mean.

In the R262 phase-controlled comparison, put \(s=b-L\), \(u=\delta_s\), \(w=Pv\), \(L\asymp T\), and \(\omega=\sqrt{8\log T/L}\) for large \(T\). The first term of (2), after multiplying by \(d-1\), is \(O(T^{-1/4})\) by the actual late speed. A sufficient absolute dynamical estimate is
\[
 \omega\sqrt{\langle\delta_s,W_\rho(0)\delta_s\rangle
                    \langle Pv,W_\rho(0)Pv\rangle}=o(T^{-3/4}).
 \tag{4}
\]
Then the joint outgoing velocity is subcritical if the controlled phase difference has its stated error. To infer the first tail in this subclass one may use \((E_v)_-=o(T^{1/4})\) and the exact lower bound \(Z\ge -O(1)\). A signed estimate can be weaker than (4), and without those conditions (2) leaves the actual signed phase and window terms in the comparison. The contraction resolvent norm alone does not imply (4). This calculation derives a test by an exact positive resolvent, with no estimate asserting its uniform prime decay.

## A one-scale estimate without the logarithmic cut

Set \(\omega=L^{-1/2}\) for \(L\ge2\), and retain \(\rho=1-\omega\). On the whole circle,
\[
 \omega\mathcal P_\rho(\alpha)\ge(1+\alpha^2/\omega^2)^{-1},
 \qquad
 \left|\frac{1+e^{-i\alpha}}2\right|^L\le e^{-L\alpha^2/8}.
\]
Taking the supremum of \((1+x)e^{-x/8}\) shows that the latter multiplier is bounded by \(4\omega\mathcal P_\rho(\alpha)\). Positivity, the Poisson identity, and Cauchy–Schwarz in (1) therefore give the sharper logarithm-free sufficient bound
\[
 |\langle A^L u,w\rangle|
 \le 4L^{-1/2}\sqrt{\langle u,W_{1-L^{-1/2}}(0)u\rangle
                     \langle w,W_{1-L^{-1/2}}(0)w\rangle}.
 \tag{5}
\]
If a fixed factor \((I-A)^k\) occurs in the input or the filter, its symbol adds \(|\sin(\alpha/2)|^k\), giving the same bound with \(C_k L^{-(k+1)/2}\). In the original outgoing test \(u=\delta_s\) and \(w=Pv\), \(k=0\), decay \(o(T^{-1/2})\) of the product of the two displayed resolvent forms suffices at \(L\asymp T\). The scale \(1-\rho\asymp T^{-1/2}\) is a consequence of midpoint propagation and is separate from the older \(1/T\) static damping. The inequality discards signs in the measure, so a signed method can be materially stronger.

The same construction bounds the \(L\)-step displacement filter \(S_L(A)=\sum_{h=0}^{L-1}A^h\) with dyadic real resolvents. Define \(\omega_j=2^j/L\) for \(j=0,\ldots,J_*\), with \(J_*\) the first index for which \(\omega_j\ge1/2\). The geometric-series magnitude of \(S_L((1+e^{-i\alpha})/2)\) is at most \(\min(L,2/|\sin(\alpha/2)|)\), hence \(O(\min(L,1/|\alpha|))\) on the circle. For \(|\alpha|\le1/L\) the smallest-scale Poisson kernel is \(\gg L\). For \(1/L<|\alpha|\le1/2\) a scale \(\omega_j\) between \(|\alpha|\) and \(2|\alpha|\) gives a kernel \(\gg1/|\alpha|\). For larger angles the last scale has a positive absolute minimum. For \(L\ge2\) it follows that
\[
 |\langle S_L(A)u,w\rangle|
 \ll \sum_{j=0}^{J_*}
     \sqrt{\langle u,W_{1-\omega_j}(0)u\rangle
                 \langle w,W_{1-\omega_j}(0)w\rangle}.
 \tag{6}
\]
This preserves the same actual pencil at each scale. The polynomial drift filter \(S_L(A)-LA^L\) can use (5) and (6) for the homogeneous part of the joint formulas. Neither estimate removes the original prefix or activity term.

## Joint bound on inputs from the marked and mean defect columns

Let \(D=(I-U^*U)^{1/2}\), \(D_*=(I-UU^*)^{1/2}\); these \(D,D_*\) are defect operators, distinct from the binary slope \(D_b\). The block matrix
\[
 \mathcal J=\begin{pmatrix}U&D_*\\D&-U^*\end{pmatrix}
\]
is unitary, as follows from the singular value decomposition of \(U\) or \(UD=D_*U\). For \(a\) in the complex centered space and \(y=R_\rho D_*a\), the first component of \(\mathcal J(\rho y,a)\) is exactly \(y\). Unitarity gives
\[
 (1-\rho^2)\|y\|^2+\|\rho D y-U^*a\|^2=\|a\|^2.
\]
In particular \(\langle D_*a,W_\rho(0)D_*a\rangle\le5\|a\|^2\), since \(\rho\|Dy\|\le2\|a\|\).

Here \(UU^*=KC^2K\), so \(D_*^2=X X^*\) for the true two spatial columns \(X=[\varepsilon_b k,Kh]\). The polar decomposition gives \(X=D_*V\) for a partial isometry \(V\) of norm at most one from the two-dimensional coefficient space. Consequently the joint defect input obeys
\[
 \langle Xc,W_\rho(0)Xc\rangle\le5\|c\|^2
       \qquad (0<\rho<1).
 \tag{7}
\]
In particular the real-resolvent form of the intercept \(\varepsilon_b k\) is bounded by 5 independent of the angular scale. This is a bound for selected inputs, while the actual incoming velocity \(\delta_s\) also contains the signed centered position term and the phase source of its own tangent expansion. Formula (7) does not assert an outgoing estimate for their sum.

For completeness, let \(P_{\mathrm{fix}}\) be the orthogonal projector onto \(\ker(I-U)\). A contraction has a reducing fixed space, since \(Uy=y\) implies \(U^*y=y\). The identity for \(D_*^2\) then gives \(P_{\mathrm{fix}}X=0\). The true terminal outgoing identity \(\delta_b=(A-I)x_b+\varepsilon_b k\) shows \(P_{\mathrm{fix}}\delta_b=0\) in the centered space, with no terminal visit or observation restriction. This removes an exact atom, leaving near-fixed angles to be estimated.
