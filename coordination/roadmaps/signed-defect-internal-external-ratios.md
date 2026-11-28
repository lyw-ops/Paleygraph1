# Internal and external opposite-sign ratio sums

The [pointwise ratio formula](signed-defect-high-mode-opposite-ratios.md) keeps the full later donor. The positivity of the actual opposite row's positive part distinguishes cancellation within a high mask from cancellation with the frequencies outside it. At an exact endpoint, the [complementary Gram contraction](signed-defect-endpoint-gram-contraction.md) also locates the leading marked term outside the frequencies with large early amplitude in a specified regime. The deductions await independent review.

## Splitting the signed cancellation

Fix \(0<d<D\) and one sign. Work on a subsequence with \(F(D)\le M\) and use the actual contact notation, with \(v_s=(1+\tau_s)e_0+q_s-m_su_s\) for \(0<s\le d\). At \(s=0\) take any exact opposite endpoint and put \(v_0=e_0+q_0\), \(m_0=\tau_0=0\), as in the pointwise formula. For an inversion-invariant set \(B\subset D_\sigma\) with \(|\sqrt n m_d\Phi_d|>\Lambda\ge1\) on \(B\), put

\[
 w=P_Bu_d,\qquad y=u_d-w,\qquad E_B=\|w\|^2,
 \quad S_B=\sum_B\Phi_d,\quad M_B=\sum_B|\Phi_d|.
\]

Here \(P_B\) denotes Fourier projection in the row group, and \(\Phi_d=\widehat u_d\). Let \(I_s(B)\) be the opposite-sign ratio sum

\[
 I_s(B)=\sum_{\substack{\xi,\eta\in B\\\xi/\eta\in D_{-\sigma}}}
       \Phi_d(\xi)\Phi_d(\eta)\widehat v_s(\xi/\eta),
\]

and let \(O_s(B)\) be the same sum with \(\xi\in B\) and \(\eta\in D_\sigma\setminus B\). Define the nonnegative quantity \(L_s(B)=\sqrt n\langle q_s,w^2\rangle\). Direct expansion gives

\[
 \begin{aligned}
 I_s(B)&=L_s(B)-a_sE_B+(1+\tau_s)\sqrt n\,w(0)^2
                           -m_s\sqrt n\langle u_s,w^2\rangle,\\
 O_s(B)&=(1+\tau_s)x_dS_B-L_s(B)-(1+\tau_s)\sqrt n\,w(0)^2
           +\sqrt n\langle q_s,u_dw\rangle
           -m_s\sqrt n\langle u_s,wy\rangle .
 \end{aligned}                                                   \tag{1}
\]

Indeed \(\sqrt n\langle v_s,w^2\rangle=a_sE_B+I_s(B)\) by Fourier expansion. For \(wy\), the identity ratio is absent since the Fourier supports of \(w,y\) are disjoint. The constant coefficient of \(y\) contributes zero since \(\widehat v_s\) vanishes on \(B\). Thus \(\sqrt n\langle v_s,wy\rangle=O_s(B)\). Substituting the actual row and using \(\sqrt n\,w(0)=S_B\) gives the second equality.

Set \(\epsilon=\sqrt{F(d)F(D)}/\Lambda\). The height bound \(\|w\|_\infty\le m_d E_B/\Lambda\) and the bounded marks give

\[
 \begin{aligned}
 \sqrt n\,w(0)^2
 &\le \frac{F(d)}{\Lambda^2}\frac{E_B^2}{E_d}
       \ll \epsilon E_B,\\
 \sqrt n\,|\langle q_s,u_dw\rangle|
 &\le \sqrt n\,\|w\|_\infty\langle q_s,u_d\rangle
       \ll \epsilon E_B .
 \end{aligned}
\]

For the second estimate use \(\langle q_s,u_d\rangle\le d/\sqrt T\) and \(\sqrt n m_d/\sqrt T\ll\sqrt{F(d)F(D)}\), including at the endpoint. If \(s>0\), both nonlinear terms in (1) are at most \(m_s\sqrt n\|w\|_\infty\sqrt{M_sM_d}\) in absolute value, with \(M_t=\|u_t\|^2\). This is \(O(\epsilon E_B)\) by the exact defect formula and \(\|w\|,\|y\|\le\|u_d\|\). At the endpoint they vanish. Since \(\tau_s=O(T^{-1})\), (1) therefore becomes

\[
 I_s(B)=L_s(B)-a_sE_B+O(\epsilon E_B),\qquad
 O_s(B)-(1+\tau_s)x_d S_B=-L_s(B)+O(\epsilon E_B).          \tag{2}
\]

The constants are uniform over earlier offsets and allowable choices of opposite row. Consequently when \(\epsilon\to0\), either the internal ratio sum or the external ratio sum after subtracting its explicit marked term must be negative of order \(E_B\). If \(I_s(B)=o(E_B)\), the latter has value \(-a_sE_B+o(E_B)\). In this case the outside Fourier component also satisfies

\[
 \sqrt n\langle q_s,y^2\rangle\ge L_s(B)-O(\epsilon E_B)
                                =a_sE_B-o(E_B).             \tag{3}
\]

Indeed \(\sqrt n\langle q_s,wy\rangle=-L_s+O(\epsilon E_B)\). If \(L_s\) exceeds the error bound, Cauchy–Schwarz gives \(\sqrt n\langle q_s,y^2\rangle\ge (L_s-O(\epsilon E_B))^2/L_s\) with the nonnegative lower estimate on the absolute mixed pairing. For smaller \(L_s\), the bound up to a constant in the error follows from positivity.

For a mask with \(\Phi_d\) everywhere negative, (2) further shows \(O_s(B)\le -(1+\tau_s)x_dM_B+O(\epsilon E_B)\), even if the internal ratio sum is large. If \(\zeta=\max_B|\Phi_d|\), then \(M_B\ge E_B/\zeta\). This larger scale concerns the marked term in the uncentered external sum.

## Locating the marked term at the exact endpoint

Now use \(s=0\) on the opposite side and let \(t\in(0,d)\) be an actual early contact of the same sign as \(u_d\). Write \(H(\xi,\eta)=\widehat v_0(\xi/\eta)/a_0\). The endpoint Gram bound with \(\Phi_t\) gives the positive contraction \(D_{\Phi_t}HD_{\Phi_t}^*\preceq I\). For \(\beta>0\) put \(S_\beta=\{\xi\in D_\sigma:|\Phi_t(\xi)|\ge\beta\}\) and suppose \(B\subset S_\beta\). Then

\[
 L_0(B)\le \sqrt n\langle v_0,w^2\rangle
       \le a_0\sum_B\frac{\Phi_d(\xi)^2}{|\Phi_t(\xi)|^2}
       \le a_0\beta^{-2}E_B .                              \tag{4}
\]

For the cross block from \(B\) into \(S_\beta\setminus B\), the same contraction gives

\[
 \left|\sum_{\substack{\xi\in B,\ \eta\in S_\beta\setminus B\\
                       \xi/\eta\in D_{-\sigma}}}
      \Phi_d(\xi)\Phi_d(\eta)\widehat v_0(\xi/\eta)\right|
     \le \frac{a_0}{2\beta^2}\sqrt{E_B(E_d+O(1))}.        \tag{5}
\]

The cross block of any positive contraction \(P\) between disjoint coordinate sets has norm at most \(1/2\), since \(2P-I\) has norm at most one. Divide the two coefficient vectors by \(\Phi_t\) before applying this bound. The block has no identity ratios, and \(\widehat v_0\) vanishes on the same-sign ratios.

Consequently if \(\epsilon\to0\) and \(\zeta\beta^{-2}\sqrt{E_d/E_B}\to0\), equations (2), (4), and (5) give

\[
 \sum_{\substack{\xi\in B,\ \eta\in D_\sigma\setminus S_\beta\\
                       \xi/\eta\in D_{-\sigma}}}
      \Phi_d(\xi)\Phi_d(\eta)\widehat v_0(\xi/\eta)
       =x_d S_B+o(M_B).                                    \tag{6}
\]

Thus if the later coefficients on \(B\) all have one sign, the marked term of magnitude \(x_d M_B\) must come from donors below the early amplitude cutoff. Formula (2) still identifies the cancellation after subtracting this marked term.

For example, suppose \(F(d)\) stays bounded below on the bounded-defect subsequence. Take the regime of a growing later cutoff, \(t/d=\rho\to0\), and a joint mask \(A\) carrying \(J_{t,d}(A)\gg E_d\) with \(E_A=O(\rho^{-1})\) and \(\max_A|\Phi_d|=O(n^{-1/12})\). The uniform bound \(m_t\sqrt n/E_d\ll\rho\) shows that deleting \(\Phi_t<\beta\) for a sufficiently small fixed \(\beta>0\) retains a fixed fraction of the overlap. Split the remaining mask by the sign of \(\Phi_d\) and keep a piece \(B\) retaining a fixed fraction. Then \(E_B\gg\rho^{-1}\) by \(|\Phi_t|\le1\). Since \(E_d\asymp n^{1/6}\), the error requirement for (6) holds. This identifies the part of the opposite-sign sum that must come from lower early amplitudes in the small-energy, moderate-amplitude regime.

The remaining prime estimate concerns the combined centered cancellation in (2) or a separate exclusion of its internal and external alternatives. The uniform first credited tail remains open.

## Finite replay

The [outward checker](../../research/paley-signed-defect-internal-external-check.py) uses the exact endpoints at \(p=997\) and actual contacts at \(1/16,1/2\). The secondary joint thresholds \((1/50,1/5)\) give two receiver masks of sizes 54 and 38. Both signed identities in (1) replay with residual enclosures below \(2.1\cdot10^{-48}\), and the complementary weighted-energy and endpoint cross-block bounds pass. At the exact endpoints the two internal sums divided by \(E_B\) are about \(1.91312\) and \(1.11327\). The centered external sums divided by \(E_B\) are about \(-2.92228\) and \(-2.10966\). These finite cases realize the cancellation outside the selected mask.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-internal-external-check.py
~~~
