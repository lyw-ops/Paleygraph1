# Interior occupation of the low-height Jacobi outputs

The low-height output set can be split by its full positive credit relative to the endpoint height. Low relative credit yields an exterior expression for the centered velocity with subcritical squared error. High relative credit forces small mean activation in the window interior and a signed projected flux in a sublinear interval next to the occupied endpoint. The deductions await independent review.

## The same output set and full credit

Use the positive-floor orbit, the original window \(a,b\) and the [low-height signed transfer](delayed-window-low-height-transfer.md) at critical energy \(\mathcal M=1+\max_{t\le b}\|z_t\|^2=O(\sqrt T)\). Write \(R=T^{1/4}\), \(I_c=\{a+1,\ldots,b-1\}\), \(m=|I_c|\), \(C=\sum_{t\in I_c}U_t\), and \(\ell=\log(2+T)\). Here \(\phi_t=U_t+V_t\), \(v_t=z_{t+1}-z_t\), \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(P_\pm=(I-J\pm K)/2\), and \(g_t=\langle j,V_t\rangle=\langle j,U_t\rangle\). The short endpoint blocks still have length \(\lfloor T^{7/16}\rfloor\). Use \(M_*\) for their joint negative-activation maximum and \(Y=KF\) for the Jacobi output of the actual credited receiver.

On one retained sign set \(\Omega\), let \(W=|Y|\mathbf1_\Omega\) be the fixed nonnegative weight and let \(S\) be the corresponding growth or decline row. The following bounds are those of (5)–(6) in the low-height draft:

\[
\langle W,S\rangle\gg R^2,\qquad
 W_i\asymp S_i\asymp M_*(i)\ge c/T,\qquad C_i\le A\sqrt T M_*(i)
 \quad(i\in\Omega).
                                                               \tag{1}
\]

Here and below constants may depend on the fixed critical lower bound. In particular \(|\Omega|/n=O(T^{-1/2})\) by \(\|M_*\|=O(R)\). The early endpoint block has \(V_s\ge S\) on a decline set. The late endpoint block has \(V_s\ge S\) on a growth set. The same arguments apply to the terminal lower-envelope contact with the late block in the latter role.

Split \(\Omega\) at \(C_i=T^{1/12}M_*(i)\). At least one part retains a fixed fraction of \(\langle W,S\rangle\) by nonnegativity. In each argument below restrict \(W\) to that part. The split concerns output selection. The receiver \(F\) continues to charge the complete original \(C\).

## Low relative credit and centered exterior motion

Let \(E\) be the low-credit part. Then \(\|\mathbf1_E C\|^2=O(T^{2/3})\). Apply the block estimates of the [exterior velocity calculation](delayed-window-exterior-velocity.md#temporal-estimates-paid-for-by-the-positive-credit) with this squared credit in place of the squared small receiver credit there. Those estimates use a fixed spatial set, nonnegative \(U_t\), and
\(\sum_{t=a}^{b-3}\|\Delta^2 U_t\|^2=O(\|v_a\|^2)=O(T^{-1/4})\).
For the activation itself use blocks of length \(\asymp T^{11/60}\), and for its first difference blocks of length \(\asymp T^{11/48}\). This gives

\[
\sum_{t\in I_c}\|\mathbf1_E U_t\|^2
 \ll T^{2/3-11/60}+T^{44/60-1/4}=O(T^{29/60}),
\qquad
\sum_{t=a}^{b-2}\|\mathbf1_E\Delta U_t\|^2=O(T^{5/24}).
                                                               \tag{2}
\]

The term \(\Delta U_a\) costs at most \(\|v_a\|^2\) by the scalar Lipschitz bound.

For \(a\le t\le b-2\), the exact sector identities are

\[
V_{t+1}-V_t=P_-U_{t+1}+P_+(v_{t+1}-v_t)
                               +\tfrac12 J(\phi_{t+1}-\phi_t).
                                                               \tag{3}
\]

The one-lag loss bounds the squared array norm of the last two terms by \(O(T^{-1/4})\). Splitting off \(\mathbf1_EU_{t+1}\) inside \(P_-\) costs \(O(T^{29/60})\) in squared array norm by (2) and contraction. On \(E\) the exterior projection is exactly \(-\tfrac12(K+J)(\mathbf1_{E^c}U_{t+1})\).

Both its constant part and its marked source can be removed after temporal centering. To see this, the [same-window rectangle loss](delayed-window-schur-moments-and-source.md#deleting-sources-with-large-opposite-time-average) is \(O(mR^2)\) on \(I_c\times I_c\). Its nonnegative summands include \(2(g_s-g_t)^2\) and the marked contribution
\[
2\big(U_s(0)V_t(0)+U_t(0)V_s(0)-2\big)
 =2\frac{(U_s(0)-U_t(0))^2}{U_s(0)U_t(0)}.
\]
Since \(U_t(0)=O(\ell)\), this gives \(\sum_{I_c}|g_t-\bar g|^2=O(R^2)\) and \(\sum_{I_c}|U_t(0)-\bar U(0)|^2=O(R^2\ell^2)\). The first bound also holds for the normalized mass of \(\mathbf1_{E^c}U_t\): the removed part has squared mass at most \((|E|/n)\sum_{I_c}\|\mathbf1_EU_t\|^2\). Consequently the centered constant output costs \(O((|E|/n)R^2)=O(1)\) in squared array norm. The entry bound on \(K+J\) shows the centered marked source costs \(O((|E|/n)R^2\ell^2)=O(\ell^2)\). Finally replacing \(U_t\) by \((z_t)_+\) off the mark costs \(O(m\tau)=O(1)\) in squared array norm by contraction.

Let \(\widetilde{A_t}=A_t-\operatorname{av}_{a\le s\le b-2}A_s\) denote the temporal centering of any indexed array, and set \(f_t=\mathbf1_{E^c\setminus\{0\}}(z_{t+1})_+\). Equations (2)–(3) and \(\Delta V_t=\Delta U_t-v_t\) prove

\[
\boxed{\quad
\sum_{t=a}^{b-2}\left\|\mathbf1_E\left(\widetilde{\Delta V_t}
                              +\tfrac12 K\widetilde{f_t}\right)\right\|^2
\;+\!
\sum_{t=a}^{b-2}\left\|\mathbf1_E\left(\widetilde{v_t}
                              -\tfrac12 K\widetilde{f_t}\right)\right\|^2
=O(T^{29/60}).\quad}                                           \tag{4}
\]

The whole velocity array has squared norm \(O(R^2)\). Thus the two centered variances on \(E\), for \(\Delta V_t\) and \(v_t\), each equal one fourth of the centered variance of \(Kf_t\) there up to \(O(T^{-61/120})=o(T^{-1/2})\). This transfers any critical kinetic contribution on this part of the actual output to the exterior bulk. The net endpoint displacement remains a separate quantity; temporal centering removes the mean velocity.

## High relative credit and endpoint intervals

Now let \(E\) be the high-credit part and assume its pairing is critical. The full charged-window estimate \(\langle C,\overline V\rangle_{\mathrm{bulk}}=O(R^2)\), with \(\overline V=m^{-1}\sum_{I_c}V_t\), gives

\[
 \frac1m\sum_{t\in I_c}\langle W,V_t\rangle\ll T^{-1/12} R^2 .
                                                               \tag{5}
\]

Indeed \(W\ll M_*\ll T^{-1/12} C\) on \(E\). Also \(\langle W,\bar U\rangle=O(R^2/\sqrt T)\) by (1). Therefore (5) holds with \(V_t\) replaced by \(|z_t|\) as well. It is an estimate for the same fixed output weight, throughout the original charged times.

The small intermediate state can also be required coordinatewise for most times. Put \(\theta_T=T^{-1/36}\). On sites where \(|z_t(i)|>\theta_T M_*(i)\) at more than \(\theta_T m\) charged times, use \(W_i\gg M_*(i)\) and the bound for \(|z_t|\) to obtain
\[
\sum_{\text{these sites}} M_*(i)^2
 \ll \theta_T^{-2}T^{-1/12}R^2=O(T^{-1/36}R^2).
\]
Deleting those sites costs \(o(R^2)\) in the original contact. Each remaining site has \(|z_t(i)|\le T^{-1/36}M_*(i)\) for all but \(T^{-1/36}m\) charged times. The exceptional times may differ between sites.

For each endpoint there is a time within \(O(T^{11/12})\) of it with \(\langle W,V_t\rangle\) smaller than any prescribed fixed fraction of the retained pairing. To prove this, take an adjacent interval of length \(\lceil D T^{11/12}\rceil\) in \(I_c\) and use the sum bound in (5), with \(D\) sufficiently large. Equivalently, intervals of length \(\lceil T^{23/24}\rceil\) contain times \(r_a,r_b\) with \(\langle W,V_{r_a}\rangle+\langle W,V_{r_b}\rangle=O(T^{-1/24}R^2)\).

The endpoint contact has an exact short-window source expression. For \(a\le s<t<b\), (3) telescopes to

\[
\langle W,V_t-V_s\rangle
=\left\langle P_-W,\sum_{s<j\le t}U_j\right\rangle
+\langle W,P_+(v_t-v_s)+J(V_t-V_s)\rangle .                        \tag{6}
\]

The last term is \(o(R^2)\), uniformly: \(\|W\|=O(R)\), \(\|v_s\|=O(T^{-1/8})\), \(\|W\|_1=O(\sqrt n)\) by comparability with \(S\), and \(g_s=O(\ell)\). With the fixed-fraction choice of times in (5), a critical growth pairing imposes
\(\langle P_-W,\sum_{r_b<j<b}U_j\rangle\gg R^2\), and a critical decline pairing imposes
\(\langle P_-W,\sum_{a<j\le r_a}U_j\rangle\ll-R^2\).
The signed transfer on this branch therefore reduces to a projected positive source in an actual endpoint interval of length \(O(T^{11/12})\). By Cauchy–Schwarz in space and time, that interval also carries squared velocity at least of order \(T^{-5/12}\) on \(E\). Indeed its displacement tested against \(W\) is \(\gg R^2\), \(\|W\|=O(R)\), and \(\|\mathbf1_E\Delta V_t\|\le\|\mathbf1_E v_t\|\).

The high relative credit itself also forces appreciable positive-state occupation away from the occupied endpoint. First \(\langle W,C\rangle\gg T^{1/12}R^2\), since \(M_*\ge S\). Off the mark \(m\sqrt{\tau/n}=O(1/T)\ll M_*\) on \(E\). Thus replacing \(C\) by \(\sum_{I_c}(z_t)_+\) changes this pairing by only \(O(R^2)\). Second, let \(I_*\) be the fixed short block at the occupied endpoint, and let \(J_*\subseteq I_c\) be the adjacent interval of length \(\lceil T^{49/96}\rceil\). The rectangle switching loss on \(I_*\times J_*\) is \(O((|I_*|+|J_*|)R^2)\), by cancellation of all common interior pairs after shifting both intervals by one. On \(E\), \(W\ll\operatorname{av}_{I_*} V_s\) pointwise by (1) and the lower endpoint envelope. Therefore

\[
 \left\langle W,\sum_{t\in J_*}U_t\right\rangle
 \ll R^2(1+|J_*|/|I_*|)+|J_*|\tau
 = O(T^{7/96}R^2)=o(T^{1/12}R^2).
                                                               \tag{7}
\]

Thus a dominant part of the weighted positive-state occupation is more than \(T^{49/96}\) times away from the occupied endpoint. The bounds concern the actual orbit and a fixed output mask. The prime-uniform signed estimate in (6), the net displacement on low-credit outputs, and the full first tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-output-interior-occupation-check.py) replays the projected prefix identity at every original charged time, checks the interior rarity bound and the nearby occupation bound, and compares the actual centered velocity and activation change to the exterior formula. In six prime cases and both orientations of three square orders the maximum projected prefix residual was below \(2.8\cdot10^{-15}\). A second run used single-time endpoint blocks and tighter credit cuts to exercise both parts in prime cases. At \(p=100049\), the low part had 114 sites and squared centered velocity error about \(1.97\cdot10^{-5}\). The high decline part had 4,262 sites, early projected flux about \(-0.005057\), and weighted nearby and full positive occupations about \(0.0009104\) and \(0.03208\). Its interior contact was about \(0.008265\), compared with \(0.01301\) at the start. The finite interior value can remain a substantial fraction of the endpoint value. These quantities are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-output-interior-occupation-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-output-interior-occupation-check.py \
  --block 1 --credit-cap .35 --band-factor 512 --split-factor .1 \
  --primes 997 12553 100049 --square-roots 31 313
~~~
