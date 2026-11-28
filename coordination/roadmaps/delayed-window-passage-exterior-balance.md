# Simultaneous exterior transfer for a high-credit endpoint

The positive-sector velocity identity forces a second transfer on the same pair of actual times as a critical high-credit endpoint transfer. This second transfer comes either from growth of the negative activation on the credited receiver or from a disjoint low-height output. If the second output also has high relative credit, it moves in the same direction as the original output and has the opposite sign of the Jacobi response. The first delayed tail remains open. The deductions await independent review.

## A comparison time with low contact on all high-credit outputs

Use the original positive-floor orbit with \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(r=b-1\) and \(q=(b-a)/\sqrt n\). Work at critical energy \(\mathcal M=O(R^2)\). Keep the full original positive credit \(C=\sum_{a<t<b}U_t\) and the actual receiver \(0\le F\le B_\eta\), with \(\|F\|\asymp R\). Write \(Y=KF\) and \(\alpha=\|F\|_1/T\). The [receiver and low-height estimates](delayed-window-low-height-transfer.md#the-output-band-for-the-signed-transfer) give
\[
\alpha\gg T^{-1/4},\quad \alpha=O(1),\qquad
\|Y\|_4\ll \alpha T^{-1/8}.
                                                               \tag{1}
\]

Use the [high-credit branch](delayed-window-passage-temporal-band.md#a-fixed-high-credit-probe-and-its-endpoint). Thus \(E\) is one polarity of the original output, \(\sigma=\operatorname{sign}Y\) on \(E\), \(W=\mathbf1_E|Y|\), and \(\langle W,V_{t_*}\rangle\gg R^2\) at \(t_*=a\) for decline or \(t_*=r\) for growth. In these cases \(\sigma=+1\) and \(-1\), respectively. The original envelope satisfies \(|Y|\asymp M_*\) and \(C\ge\kappa M_*\) on \(E\), where \(\kappa\to\infty\) and \(\kappa=O(\sqrt T)\). Fix \(\mu>0\) sufficiently small so that \(C\ge\mu\kappa |Y|\) on \(E\).

Put \(h=T/\kappa\). The first block consists of times within \(c\sqrt T\) of \(t_*\) into the window, with \(c>0\) fixed and small. On this whole block the contact remains \(\gg R^2\), by the same-orbit bound \(|\langle W,V_t-V_{t_*}\rangle|\ll R\sqrt{|t-t_*|}\). Take a second block at distances between \(A h\) and \(2A h\) from \(t_*\) into the window. For every sufficiently large fixed \(A\) the blocks are disjoint and contained in \([a,r]\) at large \(T\).

Write \(g_t=\|V_t\|_1/\sqrt n\). The energy identity bounds the average of \(g_t^2\) on either block by \(O(1)\), since each block has length \(\gg\sqrt T\). The [two-window overlap bound](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows) bounds the average of \(\langle C,V_t\rangle_{\rm bulk}\) on the first block by \(O(T)\). Indeed its signed distance term has numerator \(O(R^2)\). The [whole-window overlap bound](delayed-window-output-interior-occupation.md#high-relative-credit-and-endpoint-intervals) gives a sharper average on the second block:
\[
\frac{1}{|J|}\sum_{t\in J}\langle C,V_t\rangle_{\rm bulk}
\ll \frac{T R^2}{A h}=\frac{\kappa R^2}{A}.
\]
The constants for the second block are independent of \(A\ge1\). By choosing a time from each block at which both of its averages are bounded by a fixed multiple of the corresponding mean, obtain \(t_{\rm occ},t_{\rm int}\) with
\[
\begin{aligned}
g_{t_{\rm occ}}+g_{t_{\rm int}}&=O(1),\\
\langle C,V_{t_{\rm occ}}\rangle_{\rm bulk}&=O(T),\\
\langle C,V_{t_{\rm int}}\rangle_{\rm bulk}&=O(\kappa R^2/A).
\end{aligned}                                                    \tag{2}
\]
In particular, every nonnegative bulk weight \(W'\) supported where \(C\ge\mu\kappa W'\) satisfies \(\langle W',V_{t_{\rm int}}\rangle=O_\mu(R^2/A)\). This holds even for weights chosen after both times. It applies to \(W\), so its contact difference between the two times is \(\gg R^2\).

## Compensation on the same ordered pair

Let \(u<v\) be the two times in increasing order and \(D=V_v-V_u\). On the decline branch \(u=t_{\rm occ}\) and \(v=t_{\rm int}\). On the growth branch \(u=t_{\rm int}\) and \(v=t_{\rm occ}\). In both cases
\[
-\langle \mathbf1_E Y,D\rangle\gg R^2.
                                                               \tag{3}
\]
The positive-sector identity \(P_+V_t=P_+v_t\), where \(v_t=z_{t+1}-z_t\), gives the exact comparison
\[
\begin{aligned}
\langle F+Y,D\rangle
 &=2\langle P_+F,v_v-v_u\rangle
      +\frac{\|F\|_1}{\sqrt n}(g_v-g_u)\\
 &=O(T^{1/8})
\end{aligned}                                                     \tag{4}
\]
at the early pair and \(O(1)\) at the late pair. Here \(I+K=2P_++J\), and the speeds are \(O(T^{-1/8})\) on the early pair and \(O(T^{-1/4})\) on the late pair. Equation (4) uses the positive-sector constraint at both actual times. By (3)–(4),
\[
\boxed{\quad
\langle F,D\rangle+\langle\mathbf1_{E^c}Y,D\rangle\gg R^2 .
\quad}                                                           \tag{5}
\]
Thus at least one of the following contributions is critical.

1. \(\langle F,D_+\rangle\gg R^2\). This requires \(\|\mathbf1_{\operatorname{supp}F}D_+\|\gg R\). On the early pair \(D_+\le V_{t_{\rm int}}\), so (2) allows removal of the sites \(C\ge\mu\kappa F\) at cost \(O_\mu(R^2/A)\).
2. \(\langle\mathbf1_{E^c}(YD)_+,\mathbf1\rangle\gg R^2\). This requires favorable transport outside the original output \(E\) on the same actual displacement \(D\).

## Both transfers can use the same height and credit cuts

Set \(M=\max(V_u,V_v)\) coordinatewise. Equations (2) and the energy bound give
\[
\|M\|=O(R),\qquad \|M\|_1=O(\sqrt n),\qquad
\langle C,M\rangle_{\rm bulk}=O(T).
\]
The constants can be chosen independently of large \(A\). The mark costs \(o(R^2)\) in any \(Y D\) pairing, by flatness and \(|D(0)|=O(R)\). Put \(\lambda=B\alpha^2 q\) with \(B\) sufficiently large and fixed. The following deletions in a favorable \(Y D\) pairing have the indicated cost.

- \(|Y|>\lambda\) costs \(O(R^2/B)\), by \(\|Y\mathbf1_{|Y|>\lambda}\|\le \|Y\|_4^2/\lambda\) and \(\|D\|=O(R)\).
- \(M>\lambda\) costs \(O(R^2/\sqrt B)\), by \(\|M\mathbf1_{M>\lambda}\|_1\ll R^2/\lambda\), interpolation with its second norm, and (1).
- \(|Y|<c_0/T\) costs \(O(c_0 R^2)\) by the first norm of \(M\).
- \(C>A_1\sqrt T M\) costs \(O(R^2/\sqrt{A_1})\), since the deleted squared norm of \(M\) is at most \(\langle C,M\rangle_{\rm bulk}/(A_1\sqrt T)\).
- \(|D|<\gamma |Y|\) or \(|Y|<\gamma M\) costs \(O(\gamma R^2)\), by the second norms of \(Y\) and \(M\).

Take \(B,A_1\) large and \(c_0,\gamma\) small. The favorable part of (3) survives these cuts, and so does the favorable exterior transfer whenever the second contribution in (5) is critical. On each retained transfer,
\[
\frac{c_0}{T}\le |Y|\le B\alpha^2q,\qquad
|D|\asymp |Y|\asymp M,\qquad C\le A_1\sqrt T M=O(\alpha^2).
                                                               \tag{6}
\]
Each such transfer needs at least \(\gg\sqrt n/\alpha^4\) sites and first mass \(\sum |D_i|\gg T/\alpha^2\), by its \(\gg R^2\) size and the upper height in (6).

Split the retained exterior contribution according to \(C<\mu\kappa |Y|\) or \(C\ge\mu\kappa |Y|\). At least one range must contribute \(\gg R^2\). In the second range, the sites where \(M=V_{t_{\rm int}}\) cost only \(O_\mu(R^2/A)\), by (2). Thus \(A\) can be fixed large enough to leave a critical exterior transfer on sites where \(M=V_{t_{\rm occ}}\). There \(D\) has the same sign as on the favorable primary output, whereas \(YD\) has the opposite sign. On the early pair the two transfers are declines on disjoint positive and negative lobes of \(Y\). On the late pair both are growth, again on opposite lobes. Their common comparison time satisfies the simultaneous low-contact bound (2) for both. The original output still uses its full credit throughout.

## A common small state on both high-credit outputs

There is a version with \(A=\sqrt\kappa\) tending to infinity and \(L=\sqrt A\). The comparison block is still at distance \(o(T)\) from the endpoint, and is contained in the original charged times. Add the following nonnegative quantity to the comparison-time selection:
\[
Z_t=\langle |Y|\mathbf1_{\{C\le L\sqrt T |Y|\}\setminus\{0\}},U_t\rangle .
\]
Its sum over the whole charged window is at most \(L\sqrt T\|Y\|^2=O(LT)\), directly from the definition of \(C\). Thus its average on the comparison block is \(O(L\kappa/A)=O(R^2/\sqrt A)\). Choosing the comparison time with all three nonnegative quantities bounded by, for example, four times their respective averages preserves (2) and adds \(Z_{t_{\rm int}}=O(R^2/\sqrt A)\).

Every output remaining after (6) has \(C\le L\sqrt T|Y|\) for sufficiently large \(T\). If it also has high relative credit, (2) and the bound on \(Z_{t_{\rm int}}\) imply
\[
\sum_{\substack{i\ne0\\\mu\kappa|Y_i|\le C_i\le L\sqrt T|Y_i|}}
             |Y_i|\bigl(U_{t_{\rm int}}(i)+V_{t_{\rm int}}(i)\bigr)
\ll_\mu R^2/\sqrt A .
\]
On the two high-credit outputs discard the sites where \(U_{t_{\rm int}}+V_{t_{\rm int}}>A^{-1/4}M\). Their favorable transport costs at most \(O_\mu(R^2 A^{-1/4})\), since \(|D|\le M\). At all surviving sites the two activations at the comparison time are \(o(M)\) uniformly, and \(|D|=(1-O(A^{-1/4}))V_{t_{\rm occ}}\). In the high-credit alternative this is a simultaneous small-state comparison on both signs of \(Y\) with the same two times.

The remaining high-credit test can therefore use the three alternatives of receiver growth, exterior low-relative-credit transfer, and two synchronized high-relative-credit transfers. Ruling out the critical alternatives uniformly over target primes would complete this branch. The deductions do not give a uniform upper bound for any of them.

## Finite replay

The [checker](../../research/paley-delayed-passage-exterior-balance-check.py) chooses actual pairs on the original floor using the normalized mass, the full-credit overlap and the positive-activation comparison charge. It checks the exact signed balance, the finite-window charge sum, and the common comparison-time bound. It uses finite comparison distances proportional to \(\sqrt T\) to exercise the formulas. At \(p=1000033\), the decline pair was \((9,43)\). Its primary transfer was about \(0.002167\), its signed receiver growth about \(0.004640\), and its signed exterior contribution about \(-0.002281\). The positive part of the admissible high-credit exterior transfer on the occupied side was about \(0.0007764\). The largest balance residual was below \(1.5\times10^{-17}\). These are floating-point checks and do not verify that the asymptotic critical premise is reached.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-exterior-balance-check.py \
  --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-exterior-balance-check.py \
  --primes 997 12553 100049 --block 2 --credit-cap 1 --split-factor .6 \
  --band-factor 64 --distance-factor 3
~~~
