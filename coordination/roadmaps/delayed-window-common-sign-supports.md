# A common sign partition for the two activation windows

This draft retains the individual activation factors in the [signed difference test](delayed-window-signed-window-differences.md). The actual time-lag loss controls how much of each factor must be removed to put the two windows on common disjoint sign supports off the root. This yields a test on those specific supports and on how densely their differences cover the frequency group. The deductions await independent review.

## The shared sign partition from the time-lag budget

Keep \(T,a,b,d,\tau\), \(f_\sigma,g_\sigma\), \(K\), \(P_\sigma\), and \(M=1+E(b)\) from the [filtered-prefix test](delayed-window-filtered-prefix-contact.md#retaining-only-products-in-the-matching-paley-sectors). Put \(L_\sigma=f_\sigma+g_\sigma=\sum_{t<b}\eta_t A_{\sigma,t}\), where

\[
\eta_t=\frac{1-2^{-(T-t)}}{T}\mathbf1_{t<T}+\frac1d\mathbf1_{a\le t<b} .
\]

Thus \(0\le\eta_t\le4/(3T)\) and \(\sum_t\eta_t\le2\). Write \(\Delta=\sum_{i\ne0}L_+(i)L_-(i)\) for their actual overlap away from the marked coordinate. The positive switching loss \(q_{t,s}(i)=\phi_t(i)\phi_s(i)-z_t(i)z_s(i)-4w_i\) gives

\[
\Delta=\tau(1-1/n)\Big(\sum_t\eta_t\Big)^2
      +\frac14\sum_{t,s<b}\eta_t\eta_s\sum_{i\ne0}q_{t,s}(i).
\]

Indeed \(A_{+,t}A_{-,s}+A_{-,t}A_{+,s}=2w+q_{t,s}/2\) coordinatewise, and the two time weights in the overlap are the same. By the [lag loss identity](delayed-window-temporal-modes.md#a-signed-lag-sum-with-the-actual-occupation), \(\sum_{t<b-\ell}\sum_iq_{t,t+\ell}(i)\le\|z_\ell\|^2\). Therefore

\[
0\le \Delta\le4\tau+\frac8{9T^2}\sum_{\ell=1}^{b-1}\|z_\ell\|^2\ll M/T .
\tag{1}
\]

For a prescribed \(\kappa>1\) define

\[
S_\sigma=\{i\ne0:L_\sigma(i)\ge\kappa L_{-\sigma}(i)\},\qquad
S_\sigma^*=S_\sigma\cup\{0\},\qquad
f_\sigma'=\mathbf1_{S_\sigma^*}f_\sigma,\quad g_\sigma'=\mathbf1_{S_\sigma^*}g_\sigma .
\]

The sets \(S_+,S_-\) are disjoint since the positive floor makes both rows positive. For either sign write \(r=f_\sigma-f_\sigma'\), \(u=g_\sigma-g_\sigma'\). On the removed sites \(L_\sigma^2\le\kappa L_\sigma L_{-\sigma}\). Hence

\[
\|r\|^2+\|u\|^2\le\kappa\Delta,qquad
\langle f_\sigma,g_\sigma\rangle-\langle f_\sigma',g_\sigma'\rangle
\le\kappa\Delta/4 .
\tag{2}
\]

The second bound uses \(4f_\sigma g_\sigma\le L_\sigma^2\) on the deleted coordinates. The original projection bounds give the following squared errors for the truncated factors:

\[
\|P_{-\sigma}f_\sigma'\|^2+\|P_{-\sigma}g_\sigma'\|^2
\ll \kappa\Delta+M/T^2 .
\tag{3}
\]

## Preserving the Jacobi pairing

Set \(R_\sigma=\sigma K+J=I-2P_{-\sigma}\), keeping the constant term in the bilinear form. For any sign, (2) and (3) directly give

\[
\big|\langle f_\sigma,R_\sigma g_\sigma\rangle
       -\langle f_\sigma',R_\sigma g_\sigma'\rangle\big|
\ll \kappa\Delta+M/T^2.
\tag{4}
\]

Indeed expand each form into its ordinary product pairing minus twice its forbidden-sector product pairing. Use (2) for the ordinary pairing, and Cauchy–Schwarz with the original and truncated forbidden bounds for the other terms. The estimate avoids an error proportional to the norm of an entire factor times the norm of its deleted portion.

In the full centered covariance \(\widetilde{\mathcal C}_{T,[a,b)}=\langle H(f_++f_-),H(g_++g_-)\rangle\), each of the two opposite-sign centered pairings is \(O(M/T)\) by (5) of the filtered-prefix draft and orthogonality of the two sectors. Thus

\[
\widetilde{\mathcal C}_{T,[a,b)}
=\sum_\sigma \langle f_\sigma',R_\sigma g_\sigma'\rangle-2\mu_f\mu_g
  +O(\kappa\Delta+M/T) .
\tag{5}
\]

Here \(\mu_f,\mu_g\) are the original sign-independent masses. In particular the error is bounded for fixed \(\kappa\), and for \(M=O(\sqrt T)\) it is \(o(1)\). If one also deletes the mark from the two truncated rows in the bilinear form, the cost is \(O(1)\), by their total masses \(O(\sqrt n)\), the bounded marked values, and the entry bound for \(R_\sigma\).

Equivalently, put \(X'_{\rm bulk}=D'_{++,{\rm bulk}}-D'_{--,{\rm bulk}}\), using the probabilities restricted to the new supports and omitting the mark. For any set of shifts \(H_0\) the complete Jacobi pairing in the signed-difference draft becomes

\[
\frac{\widetilde{\mathcal C}_{T,[a,b)}}{\mu_f\mu_g}
=\sum_{h\notin H_0} k_h X'_{\rm bulk}(h)
 +O\left(1+\kappa\Delta+M/T+\frac{M|H_0|}{\sqrt n}\right).
\]

The constant terms in (5) are bounded. Each truncated profile has sup norm \(O(M)\) by Cauchy–Schwarz on the two probability factors, which pays for the deleted shifts.

For \(S\subset\widehat Q\) define the support-dependent nonnegative gap

\[
\gamma_\sigma(S)=\inf_{u\ge0,\,\operatorname{supp}u\subset S,\,\|Hu\|>0}
\frac{\|P_{-\sigma}u\|^2}{\|Hu\|^2} .
\]

Suppose \(M\to\infty\) and \(\kappa=o(T)\). By (1) and (5), and the comparability \(\widetilde{\mathcal C}_{T,[a,b)}\asymp E(b)\), at least one sign has \(\|H f_\sigma'\|,\|H g_\sigma'\|\gg\sqrt M\). To see this, each uncentered factor has norm \(O(\sqrt M)\), and the constants in their product pairings cost \(O(1)\). Hence a term of size \(\gg M\) forces both centered norms to have the asserted lower bound. In that sign (3) implies

\[
\gamma_\sigma(S_\sigma^*)\ll \frac{\kappa\Delta}{M}+T^{-2}\ll\frac\kappa T.
\tag{6}
\]

Thus a prime-uniform lower gap with \(T\min_\sigma\gamma_\sigma(S_\sigma^*)/\kappa\to\infty\) would already bound the whole-window energy by a constant and give the first credited tail. It suffices to have that lower bound along a putative failing sequence. The support sets are selected from the common actual activations and the infimum uses nonnegative vectors. The first bound in (6) permits a smaller gap when the actual overlap \(\Delta\) is small.

## An opposite-sign restriction on the same supports

Normalize \(f_\sigma',g_\sigma'\) by the original denominators \(\sqrt n\mu_f,\sqrt n\mu_g\), giving nonnegative subprobabilities \(\nu_{f,\sigma}',\nu_{g,\sigma}'\). Let

\[
D_{\sigma,-\sigma}'(h)=n\sum_i\nu_{f,\sigma}'(i)\nu_{g,-\sigma}'(i+h).
\]

From (2) their masses differ from one by \(O(\sqrt{\kappa\Delta})\). At every nonidentity position in the Fourier formula for this opposite-sign product, at least one factor is in its forbidden sector, and each factor is bounded in magnitude by one. Thus Parseval and (3) give

\[
\frac1n\sum_h|D_{\sigma,-\sigma}'(h)-1|^2\ll \kappa\Delta+M/T^2.
\tag{7}
\]

The bound also holds after deleting the mark from both rows in the profile. The removed terms have counting norm \(O(\sqrt M)\), since each is an entire normalized row times \(n\) times the other marked atom of size \(O(n^{-1/2})\). The additional squared error in normalized counting norm is \(O(M/n)\), below \(M/T^2\). In particular the unmarked supports satisfy

\[
|\widehat Q\setminus(S_{-\sigma}-S_\sigma)|\ll n(\kappa\Delta+M/T^2) .
\tag{8}
\]

At critical energy the missing fraction is \(O(\kappa/\sqrt T)\). For example, with \(\kappa=T^{1/4}\) both the missing fraction and the covariance error in (5) are \(O(T^{-1/4})\), while the required sign ratio of the retained sites grows. Equations (6) and (8) jointly require a near-eigenvector on one actual sign support and opposite supports whose differences cover almost all shifts. These restrictions use the factorization into activation rows and their common time-lag budget. A prime-uniform incompatibility or a direct upper bound for (5) remains open.

## Finite replay

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-common-sign-supports-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-common-sign-supports-check.py \
  --kappa 8 --primes 997 22769 100049 1000033 --square-roots 151 313 997
```

The [replay](../../research/paley-delayed-common-sign-supports-check.py) checks the overlap, restriction errors, bilinear comparison, and the opposite-sign difference bound. The partitions use floating-point trajectories. At both tested ratios the resulting unmarked supports covered every nonzero shift in every replayed case. At \(p=1000033\) the full covariance divided by \(\sqrt T\) was \(0.595800\). The comparison on the common trimmed supports, with the original mass baseline subtracted, was \(0.587513\) at ratio 2 and \(0.585914\) at ratio 8. There \(T\Delta\) was \(5.230061\), versus \(5.218256\) at \(997^2\). The output reports trial upper bounds on the support-dependent gaps from the trimmed prefix factors. It gives no lower bound on those gaps.
