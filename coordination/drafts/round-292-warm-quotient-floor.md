# Warm quotient transport with the ordinary floor paid by dissipation

Use the genuine R291 decision class, original R292 signed tests and complete receiver price. Limits take qualifying primes first at fixed sufficiently large \(M\). This calculation changes the representation of the retained bank and awaits independent review. [R292 signed state tests](../../research/gpt-joint-pooled-window-credit-292.md) · [Cold quotient comparison](round-292-quotient-sign-cancellation.md) · [R291 audit](../../research/gpt-independent-audit-291.md)

## Transfer the state tests to the actual warm orbit

Let \(b_j\) be R292 (3), \(b_{e,j}=\Pi_e b_j\) its exact-order components, and \(k\) the number of tested orders. Write \(B_e=2\|g_{e,-}\|+4\|g_{e,+}\|/d_w\) for the variation bound on the test of order \(e\), with the original window length \(d_w\). Thus \(\sum_j\|b_j\|=O_M(1)\) and \(\sum_e B_e^2=O_M(1)\). The true cold and warm zero starts satisfy \(\|y_j-x_j\|^2\le 2j/T\) through \(b=4T\). Consequently
\[
 B_{\mathcal H}=\sum_j\langle b_j,y_j\rangle+O_M(1).                 \tag{1}
\]
This uses the same signed tests on both orbits before bounding the difference. In particular the spatial term, original receiver, retained classes and the pooled marked score remain those of R292. [Same-start orbit estimate](../../research/gpt-independent-audit-276.md)

Put \(f=1/(nT)\), \(\phi_f(u)=\sqrt{u^2+4f}\), and \(z_{e,s}=\mathcal A_e y_s\). The actual mark excess is \(m_s=\sqrt{y_s(0)^2+4}-\phi_f(y_s(0))\in[0,2]\). Define the pointwise nonnegative convexity defect
\[
 J^w_{e,s}=\mathcal A_e\phi_f(y_s)-\phi_f(z_{e,s}).                   \tag{2}
\]
It uses the uniform bulk floor across the class, with the marked excess removed explicitly. Set \(d_{e,s}=z_{e,s}/\phi_f(z_{e,s})\), \(D_{e,s}=\operatorname{diag}(d_{e,s})\), and \(r_f(u)=4f/\phi_f(u)\). On the whole residue grid define \(L_{e,s}=(I+KD_{e,s})/2\). The exact quotient recurrence is
\[
 z_{e,s+1}=L_{e,s}z_{e,s}+\tfrac12K\big(J^w_{e,s}+r_f(z_{e,s})+m_s\mathcal A_e e_0\big). \tag{3}
\]
All expressions in (3) before applying \(K\) are periodic. Start \(\lambda_{e,b}=b_{e,b}\), and propagate \(\lambda_{e,s}=b_{e,s}+L_{e,s}^*\lambda_{e,s+1}\). Put \(q_{e,s}=K\lambda_{e,s+1}\). As in the cold version, \(\|\lambda_{e,s}\|\le B_e\), and the actual mark term in the summed adjoint work is \(O_M(\sqrt k\,T^{-1/4})\) absolutely, by the Fourier rank \(e\) and Cauchy–Schwarz across orders. All signs of the two original windows are in the tests \(b_j\).

## Pay the baseline floor using the actual quotient adjoints

For a backward step, contraction of \(K\) and the midpoint identity give
\[
 \|v\|^2-\|L_{e,s}^*v\|^2\ge\tfrac12\|\sqrt{1-d_{e,s}^2}\,Kv\|^2.
\]
Telescope for each injected terminal test, then add their loss vectors using the triangle inequality. Thus \(\sum_{e,s}\|\sqrt{1-d_{e,s}^2}\,q_{e,s}\|^2\le2\sum_e B_e^2=O_M(1)\). Pointwise,
\[
 \frac{r_f(z_{e,s})^2}{1-d_{e,s}^2}=4f.
\]
Summing over all quotient lifts, times and orders gives \(4fbnk=O(k)\) under counting norm. The baseline floor work in (3) is therefore \(O_M(\sqrt k)\) in absolute value. After (1), the retained signed bank equals \(\tfrac12\sum_{e,s}\langle J^w_{e,s},q_{e,s}\rangle+o_M(N_T)\). This pays all the baseline floor without using any receiver price. The nonnegative remaining source consists of the excess warm activation over the activation of its own class mean.

## Localize the smoothing part of the class defect

Write \(\ell_f(u)=\phi_f(u)-|u|\), so \(0\le\ell_f(u)\le r_f(u)\), and put
\[
 J^{\rm abs}_{e,s}=\mathcal A_e|y_s|-|z_{e,s}|=2\min\{\mathcal A_e(y_s)_+,\mathcal A_e(-y_s)_+\}.
\]
The identity \(J^w=J^{\rm abs}+\mathcal A_e\ell_f(y)-\ell_f(z)\) keeps the original signs of all signed adjoint work. One can combine \(r_f(z)-\ell_f(z)\) with the baseline floor and pay it at \(O_M(\sqrt k)\) by the same dissipation estimate. Define, on each actual class,
\[
 H_{e,s}(c)=\phi_f(z_{e,s}(c))\bigl(\mathcal A_e(1/\phi_f(y_s))\bigr)(c).
\]
Since \(\ell_f(u)\le4f/\phi_f(u)\), the ratio of the class smoothing source to the dissipation coefficient satisfies
\[
 \frac{\mathcal A_e\ell_f(y_s)}{\sqrt{1-d_{e,s}^2}}\le2\sqrt f\,H_{e,s}.
\]
For any \(L\ge1\), the absolute work of this source on \(H_{e,s}\le L\), over all times and orders, is \(O_M(L\sqrt k)\). Choosing \(L=G\), this is \(o_M(N_T)\). In particular with the original spatial correction \(e_J[\tau]\), there is a two-sided substitution
\[
 \begin{aligned}
 S_\sharp[\tau]+D_{\rm sep}
 &=e_J[\tau]+D_{\rm sep}+\tfrac12\sum_{e,s}
 \left\langle J^{\rm abs}_{e,s}+
 \mathbf1_{H_{e,s}>G}\mathcal A_e\ell_f(y_s),\ q_{e,s}\right\rangle\\
 &\quad+O_M(N_T/G+G\sqrt k+1),                                     \tag{4}
 \end{aligned}
\]
using the R292 paired-window error and \(k=T^{o(1)}\). All terms in the source are nonnegative. On classes with a uniform sign and controlled \(H_{e,s}\), both retained sources vanish. A class with \(H_{e,s}>G\) has \(\phi_f(z)>2G\sqrt f\) and contains at least one site with \(\phi_f(y)<\phi_f(z)/G\), directly from the reciprocal mean. There is no count bound here on such classes. The remaining task is the signed sum on the true sign-mixed classes and the stated high-ratio smoothing classes, pooled with the original marked work. No uniform estimate for that sum is assumed.

## Finite physical replay

The 1024-bit Arb replay reuses the nonzero enlarged R292 control at \(p=181\), including its original retained pair \((2,1)\) and all signed window tests. It checks (1) before its bound, the quotient recurrence and both source decompositions, the finite dissipation inequality, and all cold and warm pairing identities. The cold and warm windows are \(+0.000595971837\) and \(+0.001385866399\). The warm convexity defect works at \(-0.000797819513\), divided into \(-0.000269564593\) from sign mixing and \(-0.000528254920\) from smoothing at controlled ratio. The direct warm mark contributes \(+0.002183685912\). On this order-2 quotient the per-class state means are opposite and the floor numerator is constant across its two classes, so its direct signed work vanishes. Among the 40 finite class-time pairs, 38 mix signs and none meet \(H>G\). Equalities are tested with outward residuals of absolute bound below \(10^{-50}\). The widened finite control supplies no asymptotic sign or count bound. [Replay script](round-292-warm-quotient-floor-check.py)
