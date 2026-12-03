# Paying the moving mark-direction term using true slope variation

Use the genuine R292 decision class and original retained window, marked comparator and receiver price. The qualifying-prime limit comes first at fixed sufficiently large \(M\). This calculation refines the moving-projection representation and awaits independent review. [Common mark coefficient](round-293-common-mark-coefficient.md) · [R289 loss identities](../../research/gpt-signed-receiver-defect-289.md)

## A time variation bound on the actual chord at the mark

Write \(\chi_s=x_s(0)=2\sinh a_s^0\) and \(y_s(0)=2\sinh a_s^w\). Let \(d_s=D_s(0,0)=\tanh((a_s^0+a_s^w)/2)\). The same-orbit dissipative step on each true trajectory bounds its hyperbolic velocity. Indeed, for two marked heights \(X=2\sinh A\), \(Y=2\sinh B\),
\[
 (Y-X)^2-(\sqrt{Y^2+4}-\sqrt{X^2+4})^2
 =16\sinh^2((A-B)/2)\ge4(A-B)^2 .                                  \tag{1}
\]
By the midpoint norm identity for successive increments, starting the sum at any \(t\) bounds the corresponding sum of squared hyperbolic increments by a constant times the squared velocity at \(t\). For both true trajectories the velocity is \(O((1+t)^{-1/4})\). For the warm orbit this follows by the same firmly nonexpansive lag proof as cold, since its total weight is at most two and \(\|y_h\|^2\le4h\). Therefore, using the 1-Lipschitz hyperbolic tangent,
\[
 \sum_{s\ge t}^{b-1}|d_{s+1}-d_s|^2\ll (1+t)^{-1/2},\qquad
 \sum_{s<b}|d_{s+1}-d_s|=O(N_T).                                     \tag{2}
\]
For the second bound, sum Cauchy–Schwarz on dyadic time intervals. This improves on multiplying the full square sum by \(\sqrt b\).

## Choose a threshold so the direction has no near-zero denominator

Let \(\epsilon=T^{-3/20}\). Choose \(r\in[\epsilon,2\epsilon]\) so that the number of strict crossings of \(-r\) by \(d_s,d_{s+1}\) is \(O(N_T/\epsilon)\), avoiding equality with the finitely many values \(d_s\). Such a choice follows by averaging over the interval, since a pair contributes on a set of thresholds of length at most \(|d_{s+1}-d_s|\). Define
\[
 \widetilde d_s=\begin{cases}d_s,&d_s<-r,\\\max(d_s,\epsilon),&d_s>-r.\end{cases}
\]
Thus \(|\widetilde d_s|\ge\epsilon\), and modification occurs only at \(|d_s|\le2\epsilon\). On a pair of times that does not cross the threshold, the change in the modified slope is bounded by \(|d_{s+1}-d_s|\). Across it add at most \(3\epsilon\). It follows that
\[
 \sum_{s<b}|\widetilde d_{s+1}-\widetilde d_s|^2\ll 1+\epsilon N_T.   \tag{3}
\]

Use the moving projection onto the complement of \(\widetilde\zeta_s=q_0-\widetilde d_s p_0\), with \(q_0=Ke_0\) and \(p_0=e_0-\mathbf1/n\), throughout the bank adjoint. Its displacement from the true direction changes the state coefficient by \((d_s-\widetilde d_s)\chi_s\). To bound this error let \(c_s=(a_s^0+a_s^w)/2\) and \(\tau_s=(a_s^0-a_s^w)/2\). By (1) used across the two floors at the common mark and the R289 cross-floor budget, \(\sum_{s<b}\sinh^2\tau_s=O(1)\). On modified times \(|c_s|=O(\epsilon)\), so \(|\chi_s|=2|\sinh(c_s+\tau_s)|\ll\epsilon+|\sinh\tau_s|\). Hence
\[
 \|(d_s-\widetilde d_s)\chi_s\|_{\ell^2_{s<b}}=O(\epsilon^2\sqrt T+\epsilon)=O(T^{1/5}). \tag{4}
\]
The tracked state coefficient still equals \(2\alpha_s\) with \(O(T^{1/5})\) error in time norm, by (4) and the earlier \(O(T^{1/8})\) trace-tracking error.

## The projection-change term is subscale

Let \(\lambda_s\) now denote the actual bank adjoint with these modified projections, and let \(\alpha_s=(\sqrt{\chi_s^2+4}-d_s\chi_s)/2\) be the original mark intercept. In the factor multiplying \(\alpha_s\), the projection-change contribution is
\[
 \frac{(\widetilde d_{s+1}-\widetilde d_s)\langle p_0,\lambda_{s+1}\rangle}
      {\|\widetilde\zeta_s\|^2}.
\]
By orthogonality \(\langle q_0,\lambda_{s+1}\rangle=\widetilde d_{s+1}\langle p_0,\lambda_{s+1}\rangle\). The R289 marked loss and the moving projected dissipation still give \(\sum_s\alpha_s^2|\langle q_0,\lambda_{s+1}\rangle|^2=O_M(1)\). Thus (3) bounds the **absolute sum of projection-change work** by
\[
 O_M\bigl(\epsilon^{-1}\sqrt{1+\epsilon N_T}\bigr)=O_M(T^{1/5}).     \tag{5}
\]
Every recurrence here uses the original physical chord inside the projection. The smallness in (5) is for the explicit moving-direction term, with the adjoint recomputed for the selected threshold.

The remaining bank coefficient multiplying \(\alpha_s\) can be written as \(2\langle L_s q_0,\lambda_{s+1}\rangle/\|\widetilde\zeta_s\|^2\) at an additional absolute work error \(O_M(T^{1/5})\). In fact its exact expression after (5) is
\[
 \frac{\langle \|\widetilde\zeta_s\|^2q_0+KD_s\widetilde\zeta_s,\lambda_{s+1}\rangle}
      {\|\widetilde\zeta_s\|^2}.
\]
Now \(KD_s p_0=d_s q_0-K\mathbf d_s/n\), with \(\mathbf d_s\) the spatial diagonal of \(D_s\). The difference of the two numerator vectors is
\[
 (\|\widetilde\zeta_s\|^2-1-\widetilde d_s d_s)q_0
      +\widetilde d_s K\mathbf d_s/n.
\]
The scalar factor is \(\widetilde d_s(\widetilde d_s-d_s)+O(n^{-1/2})=O(\epsilon^2+n^{-1/2})\). Cauchy–Schwarz against the mark loss bounds its work by \(O_M(\epsilon^2\sqrt T+\sqrt{T/n})\). The last vector has norm at most \(n^{-1/2}\), so costs \(O_M(T/\sqrt n)\) by contraction and bounded \(\alpha_s\).

With \(\mu^{\rm cmp}\) the original pooled comparator adjoint, the resulting joint score is
\[
 e_J[\tau]-L+\sum_{s<b}\alpha_s\left(
 \frac{2\langle L_s q_0,\lambda_{s+1}\rangle}{\|\widetilde\zeta_s\|^2}
       +\mathbf1_{s<m}\langle q_0,\mu^{\rm cmp}_{s+1}\rangle\right)
       +O_M(N_T/G+T^{1/5}+1).                                        \tag{6}
\]
This keeps the original test-projection error and physical bulk work as in the earlier ledger. The two remaining signed traces are the actual propagated mark against the projected bank adjoint and the original mark against the full comparator. Their sum against the real shortage is still the unpaid comparison. [Common-time option](round-293-common-time-window-and-comparator.md)

## Finite replay

The 1024-bit Arb replay uses the enlarged R292 physical control at \(p=181\). It checks (1) in the cold and warm steps, the exact moving-direction ledger for the original slope, and the clipped version at the illustrative choices \(\epsilon=1/250\), \(r=3/500\). There are three threshold crossings for those choices. With the clipped direction the projected window is \(-0.001161517391477\); the projected-direction change contributes \(+0.000008935476331\) and the unrotated common-coefficient work is \(-0.001501582213313\). Rewriting the latter as propagated mark work gives \(-0.001501791596605\), with the exact finite rewrite difference enclosed independently. These checks include the state-trace and bulk residuals, and test equality with outward residuals of absolute bound below \(10^{-50}\). The finite threshold is illustrative. The rates in (4)–(6) use the growing-prime choice and the true time bounds. [Replay script](round-293-mark-direction-variation-check.py)
