# The signed warm bank uses heavy negative source classes with small positive occupation

Use the genuine R294 decision family, both zero starts, original bank orders \(\mathscr D_\sharp\), actual receiver and original gathered injections. Keep both original lag windows, full spatial Gram and complete pooled price. Put \(N=T^{1/4}\), \(G=\log(2+T)\), \(k=|\mathscr D_\sharp|\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(m=b-\lfloor a/G\rfloor\), and \(d=\lceil\sqrt T/G^2\rceil\). The empty bank has zero work. All norms count physical sites. Qualifying primes are taken at each fixed sufficiently large \(M\) before the outer limit. This independent draft awaits review. [Original signed comparison](../../research/gpt-independent-audit-294.md) · [Two guarded warm endpoints](round-295-warm-bank-two-guarded-negative-endpoints.md)

## Use nonnegative warm means without changing the physical guard

Use the actual warm activations \(A_s=(\phi^w(y_s)-y_s)/2\), \(C_s=(\phi^w(y_s)+y_s)/2\), and \(j_*={\bf1}/\sqrt n\). Their mean is the same at each time because the true warm orbit is centered. On the real windows \([a-d,a-1]\) and \([m-d,m-1]\), let \(F_a,F_m\) average \(A_s\), and \(H_a,H_m\) average \(C_s\). Let \(H_I\) average \(C_s\) on \(I=[a,b-1]\). These are nonnegative fields. The exact warm projection identities are \(Q_+^0 A_s=Q_+^0(y_{s+1}-y_s)\) and \(Q_-^0 C_s=-Q_-^0(y_{s+1}-y_s)\). By telescoping and the genuine nonexpansive growth and terminal conditions,
\[
 \begin{aligned}
 &\|F_r\|+\|H_r\|=O(N),\qquad
   \|Q_+^0F_r\|+\|Q_-^0H_r\|=O(G/N),\qquad r\in\{a,m\},\\
 &\|H_I\|=O(\sqrt T),\qquad \|Q_-^0 H_I\|=O(N/T),\qquad j_*^* H_I=O(1).
 \end{aligned}                                                          \tag{1}
\]
For the last mean bound use the genuine warm mean-energy identity from zero through \(b\) and Cauchy–Schwarz. The late windows have uniformly bounded means by the terminal norm and speed. The early means satisfy \(j_*^*F_a=j_*^*H_a=O(\sqrt G)\). Indeed, in the earlier paired-lag mean argument the total squared difference of the true early and late means on \([a-d,a-1]\) is \(O(N\sqrt d)\), and the corresponding late means are \(O(1)\). Averaging the squared differences gives \(O(G)\). [Warm mean and speed estimates](../../research/gpt-warm-class-signed-mixing-294.md) · [Paired warm mean loss](round-295-warm-bank-two-guarded-negative-endpoints.md)

Let \(G_r\) be the precise endpoint guard from the previous note at \(r-1\), including its lower height threshold and its strict negative sign at all compared times. Put \(F_r^{\rm g}=\mathbf1_{G_r}F_r\) for \(r=a,m\). These fields keep the same physical guard and satisfy \(0\le F_r^{\rm g}\le F_r\). Each differs from the guarded negative endpoint height there by \(O(N/G+1)\) in norm. In fact the true warm activation is 1-Lipschitz in the physical state, so averaging it over the actual width \(d\) costs \(O(\sqrt d)\), and replacing the marked activation and bulk floor by the raw negative height costs \(O(1)\). The bank form is therefore still \(W'=\langle g_-,F_m^{\rm g}-F_a^{\rm g}\rangle+O_M(N/G)\).

## A single collection of large source classes suffices

For a physical field \(F\) write \(F(C)=\sum_{i\in C}F_i\), a raw sum over a residue class of the stated order \(e\). Set \(\rho=(kG^4)^{-1}\) and keep only the genuine source classes
\[
 \mathcal T_{e,r}=\{C\bmod e:F_r^{\rm g}(C)\ge\rho\sqrt n\},\qquad r\in\{a,m\} .          \tag{2}
\]
Use \(P_e^-\) for the negative exact-order projector. Since \(P_e^-\) factors through \(\mathcal A_e\), the discarded norm squared of the lifted source on either window is bounded by
\[
 \sum_e\big\|P_e^-(\mathbf1_{\mathcal T_{e,r}^c}F_r^{\rm g})\big\|^2
 \le \sum_e \frac en\sum_{C\notin\mathcal T_{e,r}}F_r^{\rm g}(C)^2
 \le \rho\,(j_*^*F_r)\sum_e e
 \ll N^2 G^{-7/2}.                                                      \tag{3}
\]
Here a class mask denotes its lift to the actual physical sites. Pair (3) with the prescribed \(g_-\) by exact-order orthogonality. It costs \(O_M(N/G)\) on the full bank. In total the source lists in (2) have \(O(k^2G^{9/2})\) class-window entries because \(j_*^* F_r\ll\sqrt G\). No fixed fraction on any single order is required.

Keep the actual R291 class weights \(\omega_{e,c}\) and receiver-test list \(\mathcal H\) in \(g_-=\sum_eP_e^-h_e\), \(h_e=(e/n)\sum_{c:(e,c)\in\mathcal H}\omega_{e,c}\mathbf1_c\). If \(\kappa_e^-(c-d)\) denotes the real sum of the phases at frequencies of exact order \(e\) with negative symbol, the signed bank is now
\[
 W'=\frac1n\sum_{e,(e,c)\in\mathcal H}\omega_{e,c}\sum_{d\bmod e}\kappa_e^-(c-d)
 \left[\mathbf1_{d\in\mathcal T_{e,m}}F_m^{\rm g}(d)-\mathbf1_{d\in\mathcal T_{e,a}}F_a^{\rm g}(d)\right]
 +O_M(N/G).                                                             \tag{4}
\]
The normalization is the exact convolution kernel \(\kappa_e^-/n\); there is no divisor-closure replacement. The original shallow priced receiver and all signs in \(\omega\) stay fixed. [Actual covariance weights and heavy receiver-test classes](../../research/gpt-weighted-shallow-receiver-load-291.md)

## Positive occupation is small on that same physical union

The averaging projector \(\mathcal A_e\) commutes with both centered Fourier sectors and keeps \(j_*\). Therefore, without any physical sign assumption on its kernel other than actual class averaging,
\[
 \frac en\sum_C F_r(C)H(C)
 =\langle\mathcal A_eF_r,\mathcal A_eH\rangle
 \le (j_*^*F_r)(j_*^*H)+\|Q_+^0F_r\|\|H\|+\|F_r\|\|Q_-^0 H\| .           \tag{5}
\]
The left side is a sum of nonnegative actual class products. For \(H=H_a,H_m\), the right side is \(O(G)\) by (1) and the endpoint means. For \(H=H_I\) it is \(O(GN)\). Each retained source class in (2) has \(F_r(C)\ge\rho\sqrt n\). Consequently
\[
 \sum_{C\in\mathcal T_{e,r}}H(C)/\sqrt n
 \ll \begin{cases}G/(\rho e),&H=H_a,H_m,\\ GN/(\rho e),&H=H_I.\end{cases}        \tag{6}
\]
On the original residual bank, \(e\ge M_e^->\sqrt T/(d(n)G^4)\), where \(d(n)\) is the divisor count. Also \(k,d(n)=T^{o(1)}\). The **one physical union** \(\mathcal T\) of all classes in (2) has counting density at most \(\sum_{e,r}|\mathcal T_{e,r}|/e=T^{-1/2+o(1)}\) as an upper bound. Summing (6) gives
\[
 \|\mathbf1_{\mathcal T}H_a\|_1/\sqrt n+\|\mathbf1_{\mathcal T}H_m\|_1/\sqrt n
 \ll T^{-1/2+o(1)},\qquad
 \|\mathbf1_{\mathcal T}H_I\|_1/\sqrt n\ll T^{-1/4+o(1)} .                \tag{7}
\]
The second estimate controls the original entire positive warm occupation **as a time average**. The positive part of the physical state is bounded by \(C_s\), so the same estimates apply to the averaged positive heights. These bounds concern the actual classes that supply the signed bank in (4). Multiplying by the horizon length would change the scale. Equation (7) does not bound the nonlocal signed kernel in (4) or pay any portion of the original warm debit. The first gate still compares (4) against the unchanged pooled price with the original spatial Gram and both lag legs. [Original residual-order cutoff](../../research/gpt-independent-audit-289.md) · [Original pooled comparison](../../research/gpt-warm-class-signed-mixing-294.md)

There is also a counting-norm version on the selected classes of each order. For fixed \(r\), use the square of the normalized class sum in (6) to bound the sum of squares, obtaining
\[
 \sum_e\bigl\|\mathcal A_e(\mathbf1_{\mathcal T_{e,r}}H)\bigr\|^2
 \ll\begin{cases}T^{-1/2+o(1)},&H=H_a,H_m,\\ T^{o(1)},&H=H_I.\end{cases}
\]
Indeed the class normalization leaves the factors \(G^2/(\rho^2 e)\) and \(G^2N^2/(\rho^2 e)\) per order. Thus any direct same-class test of these time-averaged positive occupations against probes with bounded aggregate squared norm has cost \(o(N)\). The bank pairs negative mass through \(\kappa_e^-\), for which this same-class estimate supplies no cancellation by itself.

## Finite replay

At \(p=181\) the 1024-bit Arb replay uses the genuine warm orbit, illustrative early and late windows \([0,1]\) and \([16,17]\), and the enlarged original parity probe. It verifies the warm sector telescopes, exact three-sector decomposition of each class product on orders \(2,3,5,6,10\), the discarded mass bound, and the negative exact-order kernel for the signed parity bank. At illustrative normalized threshold \(0.20\), the early parity source keeps class zero and the late source keeps both classes. The signed retained late-minus-early work is \(-0.00327898042887024\). The finite physical union is all 90 sites for these settings. Equality residuals enclose zero with absolute bound below \(10^{-50}\). The small-density and positive-occupation estimates are the growing-prime conclusions of (2)–(7). [Replay script](round-295-warm-bank-heavy-source-classes-check.py)
