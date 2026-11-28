# A time-frequency band for the high-credit endpoint pairing

On the high relative-credit outputs, a critical endpoint pairing forces a signed contribution at temporal frequencies between a small multiple of the relative-credit threshold and a large multiple of \(\sqrt T\). The estimate holds at the early decline endpoint and at the late growth endpoint with the same upper frequency scale. The band is an exact signed sum of the original positive activations after reflection in time. The deductions await independent review.

## A fixed high-credit probe and its endpoint

Use \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(\ell=\log(2+T)\), \(a=\lfloor\sqrt T\rfloor\), and \(r=b-1\). Work at critical energy \(\mathcal M=O(R^2)\), on the original positive-floor trajectory. Let \(E\) be one polarity of the [retained low-height output](delayed-window-low-height-transfer.md#relative-changes-and-the-full-positive-occupation-on-the-output), with \(C_i\ge\kappa M_*(i)\) on \(E\), where \(\kappa\to\infty\). The previous high-credit split uses \(\kappa=T^{1/12}\). On an active high-credit branch \(\kappa=O(\sqrt T)\) by the upper relative-credit cut. Let \(W=|KF|\mathbf1_E\), so \(W_i\asymp M_*(i)\) on \(E\), \(\|W\|=O(R)\), and \(\|W\|_1=O(\sqrt n)\).

The signed endpoint change is \(\gg R^2\). One can use the original \(W\), or enforce the [disjoint receiver and mask](delayed-window-passage-static-cross-sector.md#a-disjoint-receiver-and-mask-from-the-actual-orbit) on this polarity before defining \(W\). In the latter case \(f\le F\), \(M\subseteq E\) is disjoint from \(\operatorname{supp}f\), and \(W=|Kf|\mathbf1_M\). To recover comparability, discard \(|Kf|>L M_*\) at cost at most \(L^{-1}\|Kf\|^2\) in the displacement paired with \(W\), since \(|V_r-V_a|\le M_*\). Discard \(|Kf|<c M_*\) at cost at most \(c\|M_*\|^2\). A sufficiently large fixed \(L\) and small fixed \(c\) keep the pairing critical. The sign of \(Kf\) on \(M\) is fixed since the original polarity has a strict sign of \(V_r-V_a\).

For the occupied endpoint \(t_*=r\) on growth or \(t_*=a\) on decline, put \(X_t=\langle W,V_t\rangle\). The [high-credit occupation bound](delayed-window-output-interior-occupation.md#high-relative-credit-and-endpoint-intervals), using \(\langle C,\overline V\rangle_{\rm bulk}=O(R^2)\) and \(W\ll C/\kappa\) on the mask, gives
\[
X_t\ge 0,\qquad X_{t_*}\gg R^2,\qquad
\frac1{r-a+1}\sum_{t=a}^r X_t=O(R^2/\kappa).
                                                               \tag{1}
\]
The addition of \(t=a\) to the charged-time mean costs \(O(R^2/T)\). Also
\[
|X_s-X_t|\ll R\sqrt{|t-s|}.
                                                               \tag{2}
\]
Indeed, \(V\) is 1-Lipschitz in the state, and same-orbit lag contraction from zero bounds \(\|z_s-z_t\|\) by \(\|z_{|t-s|}\|\ll\sqrt{|t-s|}\). The one-step energy identity bounds the growth of \(\|z_t\|^2\) by a constant per step. This argument works at the early endpoint as well as the late one.

## A signed band with an exact positive-activation source

Reflect \(X_a,\ldots,X_r\) across both endpoints to a cyclic array \(X(j)\) of period \(N=2(r-a)\), so \(j=0\) and \(j=r-a\) correspond to \(a\) and \(r\). Write \(j_*\) for the occupied endpoint. Use convolution with a counting-normalized kernel. For \(1\le K<N/4\), let \(J_K(j)\) be the fourth power of \(\left|\sum_{s=0}^{K-1}e^{2\pi i s j/N}\right|\), divided by its sum over \(j\). It is nonnegative, has sum one, and has Fourier support \(|k|\le 2(K-1)\) in cyclic distance from zero. Its normalizing sum is \(N(2K^3+K)/3\), by counting the ordered pairs with a given sum. The finite geometric sum gives
\[
J_K(j)\ll \frac{K}{N}\min\{1,(N/(K|j|))^4\},\qquad
\sum_j J_K(j)\sqrt{|j|}\ll \sqrt{N/K},
\]
where the value at zero uses the first branch and \(|j|\) is cyclic distance. Therefore (2) shows \((J_K*X)(j_*)=X(j_*)+O(R\sqrt{N/K})\).

Let \(F_m\) denote the counting-normalized Fejér kernel with Fourier multiplier \((1-|k|/m)_+\), and \(L_m=2F_{2m}-F_m\). Its multiplier equals one for \(|k|\le m\), and \(\|L_m\|_1\le3,\ \|L_m\|_\infty\le 5m/N\). The signed kernel
\[
B=J_K-J_K*L_m
\]
has \(\|B\|_1\le4\), and its Fourier support lies in \(m<|k|\le2(K-1)\). By (1) and positivity of \(J_K\),
\[
|(J_K*L_m*X)(j_*)|\ll (m/\kappa)R^2 .
\]
Choose \(K=\lceil A\sqrt T\rceil\) and \(m=\lfloor\epsilon\kappa\rfloor\), with \(A\) sufficiently large and \(\epsilon>0\) sufficiently small relative to the critical lower bound in (1). It follows that
\[
\boxed{\ (B*X)(j_*)\gg R^2.\ }                                   \tag{3}
\]
The comparison has errors \(O(R^2(A^{-1/2}+m/\kappa))\), uniform over the prime subsequence.

Let \(X_-(j)\) be the reflected \(t\mapsto\langle W,P_-V_t\rangle\). The velocity identity \(P_+V_t=P_+v_t\), the instantaneous mass bound \(g_t=O(\ell)\), and the norms of \(W\) give
\[
\|X-X_-\|_{\ell^\infty}\ll T^{1/8}+\ell,\qquad
(B*X_-)(j_*)=(B*X)(j_*)+o(R^2).
\]
The second statement uses the bounded \(\ell^1\) norm of \(B\). Put \(G(j)=X_-(j)-X_-(j-1)\). At \(1\le j\le r-a\),
\[
G(j)=\langle P_- W,U_{a+j}\rangle.
\]
On the reflected part, these are the same fluxes with reversed order and opposite sign, including \(G(0)=-G(1)\). For the unnormalized cyclic Fourier transform, the required signed quantity is exactly
\[
\boxed{\quad
(B*X_-)(j_*)=
\frac1N\sum_{m<|k|\le2(K-1)}
  e^{2\pi i k j_*/N}\,\widehat B(k)
  \frac{\widehat G(k)}{1-e^{-2\pi i k/N}} .
\quad}                                                         \tag{4}
\]
This uses the exact sector telescope at each charged time. A uniform \(o(R^2)\) upper bound on (4) for the actual high-credit probes would rule out the high-credit endpoint branch.

There is a necessary power bound on the same band. On it \(|\widehat B(k)|\le4\) and \(|1-e^{-2\pi i k/N}|\gg |k|/N\). The squared sum of the latter inverse weights, including \(1/N\), is \(O(N/m)\). Applying Cauchy–Schwarz in (4) gives
\[
\frac1N\sum_{m<|k|\le2(K-1)}|\widehat G(k)|^2
\gg \frac{mR^4}{N}\asymp m\asymp\kappa .
\]
Thus a sufficient estimate for this branch is \(o(\kappa)\) for this specific band power, with \(A\) and \(\epsilon\) chosen as in (3).

With the disjoint input \(f\) and the mask \(M\), let \(s\in\{1,-1\}\) be the sign of \(Kf\) on \(M\). Then \(W=sM(2P_+f+Jf)\). If \(\mathcal B V(j_*)\) denotes convolution of the reflected activation vectors with \(B\), the left side of (4) equals
\[
2s\langle P_+f,M P_-(\mathcal B V)(j_*)\rangle+o(R^2).
\]
Indeed \(\|Jf\|=O(T^{-1/2})\) and \(\|\mathcal B V(j_*)\|=O(R)\). This is the opposite-sector form with the actual displacement replaced by the endpoint time band on the high-credit branch. The low relative-credit branch still needs its net signed displacement bound. Both are parts of the original first tail, before the separate ordered Jacobi estimate.

## Finite replay

The [checker](../../research/paley-delayed-passage-temporal-band-check.py) uses the original high-credit growth and decline probes without the optional disjoint cut. It checks the exact reflected sector telescope, the Fourier support of the band, the reconstruction from positive activation, and the power upper bound on the reconstructed value. Six primes through \(1000033\) and both orientations of two square orders passed. The maximum identity residual was below \(6\times10^{-16}\).

At \(p=1000033\), the decline mask had \(34912\) sites. Its early contact was about \(0.00708326\), and the band of projected activation from modes \(2\) through \(34\) gave \(0.00114000\). The growth mask had a band contribution about \(-0.00008996\), while its time mean and endpoint contact were comparable at this finite size. The second replay chooses a different credit threshold, bandwidth and output band. The finite comparisons check the identities with those cutoffs and do not test the asymptotic critical premise in (1).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-temporal-band-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-temporal-band-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 \
  --upper-factor 3 --low-modes 2 --primes 997 12553 100049
~~~
