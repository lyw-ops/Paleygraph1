# Synchronized switching loss in the receiver comparison

Critical receiver growth forces actual dissipation of the state difference at the comparison lag. A decomposition into one-sided averages keeps all times inside the charged window and uses nonnegative triangular weights. The same lag loss pays for deleting positive sources that have high negative activation at the opposite endpoint. The deductions await independent review.

## Triangular weights on the actual comparison lag

Use the [fixed credited receiver](delayed-window-passage-receiver-dyadic-endpoints.md#isolating-a-band-from-the-actual-displacement), with actual pair \(u<v\), \(H=v-u=o(T)\), \(R=T^{1/4}\), \(f\ge0\), \(\|f\|\asymp R\), and \(\|f\|_1=\beta T\). Work at critical energy. Keep the receiver, full credit and pair from the positive-floor orbit. Write \(z_t,U_t,V_t,v_t=z_{t+1}-z_t\) below for the zero-bulk-floor orbit with marked floor one. The [same-time cross-floor bound](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) changes each activation row by \(O(1)\) in counting norm by time \(b\), including the bulk correction. The signed receiver pairing changes by \(O(R)\). The constant contribution is \(O(R\|f\|_1/\sqrt n)\) and the positive sector of each \(V_t\) equals \(P_+v_t\), costing \(O(R)\). Thus for
\[
 D_s=P_-(V_{s+H}-V_s)=-P_-(z_{s+H+1}-z_{s+1})
\]
we still have \(\langle f,D_u\rangle\gg R^2\). The exact identity uses \(P_-v_s=-P_-U_s\) and \(z_s=U_s-V_s\).

Let \(L_0=\lfloor c_0\sqrt T\rfloor\), \(L_j=2^jL_0\), and let \(J\) be the first index with \(L_J\ge C_0 H\). Here \(c_0>0\) is small and \(C_0\) large, both fixed, and \(J=O(\log(2+H/\sqrt T))\). Choose one direction \(\sigma\in\{1,-1\}\) from \(u\) so that all \(L_J\) consecutive lag starts belong to \([a,r-H]\). Such a direction exists for large \(T\) since \(H=o(T)\). The averages are
\[
 M_j=L_j^{-1}\sum_{k=0}^{L_j-1}D_{u+\sigma k} .
\]
Lag contraction gives \(\|M_0-D_u\|\ll\sqrt{L_0}\). Also \(\|M_J\|\ll RH/L_J\) by cancellation of all shared times in the two consecutive negative-activation sums. The choices of constants give \(\langle f,M_0-M_J\rangle\gg R^2\).

For \(0\le j<J\), on the \(2L_j-1\) steps between consecutive starts define
\[
 t_h=u+\sigma h+(1+\sigma)/2,\qquad
 w_j(t_h)=\frac{\min(h+1,2L_j-1-h)}{2L_j},\qquad 0\le h\le 2L_j-2 .
\]
Set the weights to zero on all other charged times. The sum \(\sum_j w_j(t)\) is bounded by an absolute constant at every \(t\): for a given \(h\), sum \((h+1)/(2L_j)\) over the dyadic lengths with \(2L_j\ge h+2\). For each \(j\) put
\[
 C_j=\sum_t w_j(t)(U_{t+H}-U_t),\qquad W_j=M_j-M_{j+1}.
\]
Summation by parts in the two means gives
\[
 W_j=-\sigma P_-C_j=\sigma\sum_t w_j(t)P_-(v_{t+H}-v_t).
 \tag{1}
\]
All times in the two positive sources are actual charged times. The same \(H\) is used in every band.

## A switching deletion paid once across the scales

Write \(Y_t=z_{t+H}-z_t\) and \(g_t=\|U_t\|_1/\sqrt n\). Let \(I\) be the interval of charged times covered by the weights and set \(\mathcal D=\|Y_{\min I}\|^2-\|Y_{\max I+1}\|^2\). The [same-floor lag identity](delayed-window-temporal-modes.md#a-signed-lag-sum-with-the-actual-occupation) gives
\[
 \sum_{t\in I}\bigl(\|v_{t+H}-v_t\|^2+2|g_{t+H}-g_t|^2+\sum_i q_{t,H}(i)\bigr)=\mathcal D\le O(R^2).
 \tag{2}
\]
Off the mark \(q_{t,H}(i)=2(U_t(i)V_{t+H}(i)+V_t(i)U_{t+H}(i))\). In the \(K\) term of each \(C_j\), remove the mark and remove \(U_t(i)\) when \(V_{t+H}(i)>\lambda\), and \(U_{t+H}(i)\) when \(V_t(i)>\lambda\), for \(i\ne0\). Call the resulting difference \(C'_j\). The sum of absolute transport errors from the bulk cuts, over all scales, is at most
\[
 O\!\left(\frac{\beta}{\sqrt T}\frac{\mathcal D}{\lambda}\right).
 \tag{3}
\]
Indeed the removed total first mass of the two sources is at most the sum of \(q_{t,H}(i)/(2\lambda)\) and the combined time weights are bounded. Flatness then gives (3). Every retained positive source is on a coordinate where its own negative activation is zero and the aligned opposite activation is at most \(\lambda\).

The sum of absolute constant-sector errors is \(O(\beta\sqrt{H\mathcal D}/\sqrt T)=o(R^2)\) by (2). For the mark, on the orbit \(|z_t(0)|=O(R)\), so the derivative of \(x\mapsto\sqrt{x^2+4}\) on the relevant interval has square at most \(1-c/R^2\) for a fixed \(c>0\). The scalar loss identity \(2q_{t,H}(0)=(\Delta_H z_t(0))^2-(\Delta_H\phi_t(0))^2\) then gives \(\sum_{t\in I}|U_{t+H}(0)-U_t(0)|^2\ll R^2\mathcal D\), using the Lipschitz positive activation. With flatness and the weight bound, the marked cost is \(O(\beta R\sqrt{H\mathcal D}/\sqrt T)=O(\beta\sqrt H)=o(R^2)\).

Choose \(\lambda\ge C\beta\mathcal D/T\) for a sufficiently large fixed \(C\). One can take \(\lambda=C' T^{-1/2}\) uniformly. If \(\mathcal D=o(R^2)\), one may take \(\lambda=o(T^{-1/2})\) by the same estimate. Select a scale after charging all errors in (2)–(3), the mark, and the constant sectors. There is an index \(j\) at which both \(\langle f,W_j\rangle\gg R^2/J\) and
\[
 -\frac{\sigma}{2}\langle f,C_j-K C'_j\rangle\gg R^2/J .
 \tag{4}
\]
The local debit in (4) uses all original terms in \(C_j\). The nearby-negative restriction applies inside the transported term.

## Necessary local loss and the physical phase

For the selected scale, let \(\mathcal D_j\) be the squared lag-norm drop on the interval supporting \(w_j\), defined as in (2). By (1), Cauchy–Schwarz and \(\sum_t w_j(t)^2=O(L_j)\),
\[
 \sum_{t:w_j(t)>0}\|P_-(v_{t+H}-v_t)\|^2\gg R^2/(L_j J^2),\qquad
 \mathcal D_j\gg R^2/(L_j J^2).                       \tag{5}
\]
For the full interval, use (1) summed over scales and \(\sum_t(\sum_j w_j(t))^2=O(H)\). The resulting necessary total loss is \(\mathcal D\gg R^2/H\), without the logarithmic factor.

Put \(\gamma=\min(1,L_j\mathcal D_j/R^2)\), so \(J^{-2}\ll\gamma\le1\) and \(\|W_j\|^2=O(\gamma R^2)\). This uses (1) and (2), or the bound on the norms of the two means. On the same selected scale delete \(\lfloor c_1 T^{3/2}/(\beta^2 J^2\gamma)\rfloor\) spatial frequencies from \(W_j\), with small fixed \(c_1\). The signed cost is bounded by the square root of the number deleted times \(\beta T/\sqrt n\) times \(\|W_j\|\). The remaining row \(\zeta\) retains the signed margin, and \(\|F^{1/2}\zeta\|^2\gg1/(\beta J^2)\), with \(F=\operatorname{diag}(f)\).

Use the [positive-sector interpolant and four-shift cutoff](delayed-window-passage-receiver-packet-gram.md) on this single row. Its representative \(S\) has \(\|S\|^2=O(\gamma R^2)\), \(\|S\|_\infty^2=O(\gamma R^2n^{-1/2})\), and vanishes on the receiver. The undilated power is \(\|F^{1/2}KS\|^2=4\|F^{1/2}\zeta\|^2\). The large entries of \(KFK\) cost \(O(\gamma T^{-3/2})\) in total, and on each physical difference the remaining entries cost \(O(\gamma T^{-3/2})\) by Cauchy–Schwarz. The diagonal costs \(O(\beta\gamma T^{-3/2})\). Thus the original phase test survives deletion of \(o(T^{3/2}/(\beta J^2\gamma))\) physical differences. Its signed upper bound must still use the paired histories in (1) or (4). The other compensation branches and the first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-synchronized-loss-check.py) constructs the credited receiver at the positive floor and evolves the zero-bulk-floor orbit separately. It checks both directions of (1), the complete lag loss (2), the removed first-mass bound, and the flat transport bound for the removed bulk inputs. At \(p=997,12553,100049\) the maximum loss identity residual was below \(5.3\times10^{-15}\), and the shift and triangular identities had residuals below \(1.4\times10^{-16}\) across the two settings. At \(p=100049\), the default early comparison \((7,20)\) removed about \(35.94\) units of weighted bulk first mass, within its measured switching budget of \(103.30\). The selected raw and pruned scores were about \(0.00215\) and \(0.00184\). The checks use floating-point arithmetic and finite settings. They do not assume the asymptotic critical margin.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-synchronized-loss-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-synchronized-loss-check.py --primes 997 12553 100049 \
  --width-factor .65 --height-factor .003 --block 2 --credit-cap 1
~~~
