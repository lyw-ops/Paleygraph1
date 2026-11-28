# Weighted complementary sampling at a signed-defect contact

The bulk energy of the actual R221 contact can be recovered from sampling a known affine template on the positive part of the pinned opposite row. Contact optimality removes the sampling kernel, even when that kernel has positive dimension. The same opposite row supplies two bounded vectors related by the sampling Gram matrix, which localizes the inverse energy to a two-sided spectral window. These deductions await independent review.

## The minimum-norm continuation of explicit sample data

Fix a sign \(\sigma\) and an offset \(d>0\) with \(a=r_\sigma-d/\sqrt T>0\). Use the [actual contact equations](signed-defect-contact-resolvent.md#decomposition-on-the-actual-contact-support). Thus \(u=x e_0+f\) has normalized mass one, \(E=\|f\|^2\), and the pinned opposite minimizer is \(v=e_0+q-mf\) with \(q\ge0,\ qf=0,\ g=x-a=mE\). Write \(V_\sigma=\operatorname{ran}P_\sigma\) and \(p_\sigma=P_\sigma e_0\). Set

\[
 t=j+\frac{x-1/\sqrt n}{(P_\sigma)_{00}}p_\sigma,\qquad
 h=u-t,\qquad L=V_\sigma\cap e_0^\perp .
\]

The calculations may be performed on the even part of \(L\). The template shares the mark and mass of \(u\), so \(h\in L\). Also \(h\perp t\). The diagonal projector bound and the Paley off-diagonal entry bound give \(\|t\|=O(1)\) and \(|t_i|=O(n^{-1/2})\) off the mark. Consequently \(H:=\|h\|^2=E+O(1)\).

Put \(D_q=\operatorname{diag}(\sqrt q)\) and define the sampling operator, data, and mass vector by

\[
 B=n^{1/4}D_q|_L,\qquad
 z=-n^{1/4}D_qt,\qquad
 y=n^{-1/4}\sqrt q,\qquad M=BB^* .
\]

Where \(q>0\) the contact \(u\) is zero, so \(Bh=z\). The additional identity comes from the exact opposite affine constraint. In fact \(q=v+m u-(1+mx)e_0\) and \(P_L v=P_L e_0=0\), so

\[
 B^*y=P_Lq=m h,\qquad My=mz .                                      \tag{1}
\]

It follows that \(h\perp\ker B\). Thus \(h\) is the unique least-norm solution of \(Bh=z\), even when many vectors in \(L\) vanish on the positive complement. These statements hold for every choice of minimizing opposite row at the same offset.

For reference the even observation matrix is the restriction of

\[
 M=\sqrt n\,D_q\left(P_\sigma-
       \frac{p_\sigma p_\sigma^{\mathsf T}}{(P_\sigma)_{00}}\right)D_q
\]

to even observation vectors. The rank-one subtraction removes the marked direction. The mass formula \(\|q\|_1=(a+m)\sqrt n-(1+mx)\) gives \(\|y\|^2=O(1)\) and \(\|z\|^2=\sqrt n\sum_i q_i|t_i|^2=O(1)\) uniformly for fixed bounded offsets. Here \(m=O(1)\) follows from \(mE\le d/\sqrt T\) and \(E\gg1\) by the contact's bulk mass.

## Two-sided localization at the critical scale

For a vector \(w\) in the observation space write \(\mu_w\) for its spectral measure under \(M\). There is no atom of \(\mu_z\) at zero, and (1) gives the exact identities

\[
 \begin{aligned}
 H&=\langle z,M^+z\rangle
      =\int_{(0,\infty)}\lambda^{-1}\,d\mu_z(\lambda)
      =m^{-2}\int_{(0,\infty)}\lambda\,d\mu_y(\lambda),\\
 d\mu_z(\lambda)&=m^{-2}\lambda^2\,d\mu_y(\lambda).
 \end{aligned}                                                      \tag{2}
\]

Indeed the first inverse representation is the minimum-norm sampling solution. The first moment on \(y\) is the squared norm of \(B^*y=mh\). The change of measure follows from \(z=My/m\).

The contribution to \(H\) from \(0<\lambda\le \ell\) is at most \(O(\ell/m^2)\) by the bounded mass of \(\mu_y\). The contribution from \(\lambda\ge b\) is at most \(O(1/b)\) by the bounded mass of \(\mu_z\). In particular, if \(H>0\), then for any fixed sufficiently small \(\epsilon>0\) all but \(O(\epsilon H)\) of the inverse energy is carried by

\[
 \epsilon m^2 H<\lambda<\frac{1}{\epsilon H} .                     \tag{3}
\]

On a bounded-defect subsequence, at any fixed interior offset \(d<D\) one has \(E\gg\sqrt T\) by [the later-offset pairing](../../research/codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint). The positive bounded-defect branch has \(H\asymp\sqrt T\) and \(m\asymp T^{-1}\), so (3) localizes the necessary inverse energy between constant multiples of \(T^{-3/2}\) and \(T^{-1/2}\). The moving lower scale \(m^2H\sim F(d)/\sqrt n\) remains valid if the defects vanish. A uniform \(o(\sqrt T)\) bound for the integral in (2) over \(0<\lambda\le A/\sqrt T\) for every fixed \(A\) at an interior offset would give \(E=o(\sqrt T)\), by the upper-tail bound and then \(A\to\infty\). This would contradict the bounded-defect subsequence. A bound on the smallest positive eigenvalue alone is a stronger sufficient condition.

## Changing the sampling weights on the same complement

Let \(w\ge0\) have precisely the support of \(q\). Keep \(h\) and \(t\) and replace \(q\) by \(w\) in \(B,z,M\). Take \(y_w=n^{-1/4}q/\sqrt w\) on the sample sites and zero elsewhere. The two equations in (1) still hold with these choices, so the inverse integral still recovers \(H\). Its two tail bounds now use

\[
 \|z_w\|^2\ll n^{-1/2}\|w\|_1,\qquad
 \|y_w\|^2=n^{-1/2}\sum_{q_i>0}\frac{q_i^2}{w_i}.
\]

For example, at any \(\Lambda\ge1\) the weights \(w_i=\mathbf1_{q_i>0}/\sqrt n+\min(q_i,\Lambda/\sqrt n)\) give \(\|M_w\|\le1+\Lambda\), \(\|z_w\|^2=O(1)\), and \(\|y_w\|^2\le O(1)+\|q\|^2/\Lambda\). This follows by separating \(q_i\le\Lambda/\sqrt n\) and its complement in the mass sum. Thus the observation weights can be bounded above and below on their support, with an explicit price for the large original positive coordinates in the lower spectral cutoff.

## A signed Fourier form of the same constraint

Let \(D_\sigma=\{\xi\in Q:s(\xi)=\sigma\}\) and let the hat be the unitary Fourier transform from the frequency group to \(Q\). Define

\[
 C=\sum_{\substack{\xi,\eta\in D_\sigma\\ \xi/\eta\in D_{-\sigma}}}
      \widehat v(\xi/\eta)\widehat h(\xi)\overline{\widehat h(\eta)} .
\]

The transform of \(h\) is supported in \(D_\sigma\). Since \(v\) is in the opposite affine space with normalized mass \(a\), expansion of \(\sqrt n\langle v,|h|^2\rangle\) gives \(aH+C\). On the other hand \(v=(1+mx)e_0+q-mu\), \(h_0=0\), and \(h=-t\) on the sample sites. Thus

\[
 C=-aH-m\sqrt n\sum_i u_i |h_i|^2+\|z\|^2 .
\]

The nonlinear term has a lower bound. Indeed \(\sum_i u_i |h_i|^2=\sum_{i\ne0} f_i(f_i-t_i)^2\ge\sum_i f_i^3-O(E/\sqrt n)\). Cauchy–Schwarz gives \(\sum_i f_i^3\ge E^2/\sqrt n\). As \(H=E+O(1)\) and \(mE=g=x-a\), it follows for \(E\) large that

\[
 C/H\ \le\ -x+O(H^{-1}).                                           \tag{4}
\]

This tests cancellation over opposite-sign ratios of positions carrying the same-sign response, with the actual pinned opposite row as the coefficient. In particular, the response cannot have all its positional support in a set whose nonidentity ratios have sign \(\sigma\) when \(E\to\infty\).

## Finite replay

The [checker](../../research/paley-signed-defect-weighted-sampling-check.py) uses the existing outward support certificate for \(p=997\) at \(d=1/2,3/4\) on both signs. The exact support sizes imply a sampling kernel of dimension at least 10 in each case. The sampling and adjoint identities and the two energy evaluations in (2) agree to absolute error below \(1.4\cdot10^{-13}\) in a floating-point replay. The numerically smallest positive eigenvalues range from about \(2.13\cdot10^{-5}\) to \(9.84\cdot10^{-4}\). Eigenvalues at most \(0.01\) account for about \(15\%\) to \(33\%\) of the inverse energy in the four cases. The kernel lower bound uses the certified orbit counts. The positive eigenvalue estimates and the computed overlaps are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-weighted-sampling-check.py
~~~

An all-prime bound on the inverse energy of the actual data in (2), and the original first credited delayed tail, remain open.
