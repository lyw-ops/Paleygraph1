# The warm bank reduces to two guarded negative endpoint fields

Use the genuine R294 decision class, original bank orders, receiver and both zero starts. Preserve both original successor windows and the original positive-sector boundary differences in the bank injections, the two physical lag legs, spatial Gram and complete pooled price. Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(a=a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a/G\rfloor\), \(m=b-q\), \(d=\lceil\sqrt T/G^2\rceil\), and \(f=1/(nT)\). All norms count physical sites. Take qualifying primes first at fixed sufficiently large \(M\). This independent draft awaits review. [R294 full readout](../../research/gpt-independent-audit-294.md) · [Preceding endpoint-minority formula](round-295-warm-quotient-block-endpoint-minima.md)

## Use both signs in the warm forcing

Write \(\widetilde b_j\) for the original gathered bank injections, and \(\widetilde b_{e,j}=\Pi_e\widetilde b_j\) for their original exact-order components. Their combined norm satisfies \(\sum_j\|\widetilde b_j\|=O_M(1)\). In an exact warm quotient, the class minority satisfies \(2(e/n)U=\mathcal A_e|y_s|-|\mathcal A_e y_s|\). Combining this equality with the original centered scalar target cancels the class-mean absolute value. Equivalently one may propagate the quotient with homogeneous part \(I/2\) and forcing
\[
 \tfrac12K\bigl(\mathcal A_e|y_s|+\xi_{e,s}+m_s^{\rm w}\mathcal A_e e_0\bigr),
 \qquad 0\le\xi_{e,s}=\mathcal A_e\bigl(\sqrt{y_s^2+4f}-|y_s|\bigr)\le2\sqrt f,
 \quad 0\le m_s^{\rm w}\le2 .                                          \tag{1}
\]
There is no scalar minority or switch in this forcing. The original warm trajectory and the actual source at the mark are used. The adjoint for (1) is the explicit geometric kernel
\[
 Q_{e,s}^{\rm g}=K\sum_{j=s+1}^m2^{-(j-s-1)}\widetilde b_{e,j} .          \tag{2}
\]
This propagation commutes with exact-order projections. Thus the readout pairs the **combined** probe with \(|y_s|\) itself, since \(\mathcal A_e Q_{e,s}^{\rm g}=Q_{e,s}^{\rm g}\). In particular \(\sum_s\|\sum_eQ_{e,s}^{\rm g}\|\le2\sum_j\|\widetilde b_j\|=O_M(1)\). The absolute floor cost in (1) is \(O_M(T^{-1/2})\) by this bound. The marked cost is \(O_M((\sum_e e/n)^{1/2})\) since the combined probe is supported on the original exact orders and a coordinate restriction to them has squared norm at most \(\sum_e e/n\). These errors are for the exact summed readout. [Original full warm quotient and exact-order injections](../../research/gpt-warm-class-signed-mixing-294.md)

## Fold the geometric weights onto two actual endpoints

At large primes \(d<q\), so the gathered late readout is a single injection at \(m\). Its value is \(-g_-\): gathering preserves the sum of the negative tests and cancels the two late positive boundary tests exactly. The early injections remain on \([a-d,a]\) and sum to \(+g_-\); the two positive boundary tests there have zero sum. Keep them until replacing the source by a common field on their time span.

Put \(R=\lceil4\log_2(2+T)\rceil\). For each injection, truncate (2) to \(1\le j-s\le R\). The omitted absolute contribution to the readout is \(O_M(2^{-R}\sqrt T)\), by zero-start growth and the sum of the original injection norms. Both original windows then have a real source span: \([a-d-R,a-1]\) and \([m-R,m-1]\). Set \(r_a=a-1\), \(r_m=m-1\). At every retained early source time, the true orbit satisfies \(\|y_s-y_{r_a}\|\ll\sqrt{d+R}=O(N/G)\) by nonexpansiveness and zero-start growth. At a late source time it satisfies \(\|y_s-y_{r_m}\|\ll R/N\) by the genuine warm speed. Absolute value is 1-Lipschitz in these norms. The total geometric weight of each original injection in (1) is \(1-2^{-R}\), and no injection meets the zero boundary after truncation for large primes. Hence the exact full warm readout \(\mathcal B\) satisfies
\[
 \mathcal B=\langle g_-,|y_{r_m}|-|y_{r_a}|\rangle+O_M(N/G),             \tag{3}
\]
using \(K g_-=-g_-\). The cancellation of the early positive sector in (3) is made only after the common endpoint approximation to its signed window. The marked comparator continues to use its original propagation. [Original two signs in the bank readout](../../research/gpt-warm-class-signed-mixing-294.md)

## Retain only negative height with long actual sign support

For the early endpoint use \(H_a=\lfloor T^{3/8}/G\rfloor\); for the late use \(H_m=\lfloor q/4\rfloor\). At either endpoint \(r\), if a nonzero site lacks the same strict sign at some time in \([r-H_r,r+H_r]\), then \(|y_r(i)|\) is bounded by the sum of the actual absolute increments at that coordinate in this interval. Its counting norm over these sites is at most \(2H_r\sup_{|t-r|\le H_r}\|y_{t+1}-y_t\|\). The genuine speeds on these two intervals are \(O(T^{-1/8})\) and \(O(T^{-1/4})\), respectively, so both deletions cost \(O(N/G)\) in norm. All compared samples lie on the orbit through \(b\).

The positive-height part of either endpoint already has a small signed pairing with \(g_-\). Put \(C_r=(\phi^w(y_r)+y_r)/2\). The exact warm step gives \(Q_-^0 C_r=-Q_-^0(y_{r+1}-y_r)\). The difference \(C_r-[y_r]_+\) costs at most \(O_M(T^{-1/2}+(\sum_e e/n)^{1/2})\) against \(g_-\), by the bulk floor bound and the single marked coordinate. Thus the positive parts may be removed in (3); discarding their unstable signs first only changes this cost by the above norm error. [Physical warm step and speed](../../research/gpt-warm-class-signed-mixing-294.md)

The negative bulk height can also be restricted above \(\tau_a=T^{-1}G^{-5/2}\) and \(\tau_m=T^{-1}G^{-2}\) at the respective endpoints. For the late endpoint the exact warm mean-energy identity and terminal norm and speed give \(\mu_r=\langle j_*,\phi^w(y_r)\rangle/2=O(1)\). Since \(\|y_r\|_1\le2\sqrt n\mu_r\), the subthreshold squared mass is at most \(O(\tau_m\sqrt n)=O(N^2/G^2)\).

For the early endpoint compare actual warm lags \(v_s=y_{s+b-a}-y_s\) on \(s\in[a-d,a]\). Pairing two same-floor physical steps gives the nonnegative loss \(\|v_s\|^2-\|v_{s+1}\|^2\ge2(\mu_{s+b-a}-\mu_s)^2\). Both end lag norms are \(O(N)\) by early zero-start growth and the given terminal energy, with the cold–warm gap bounded. The lag drift by time \(d\) costs \(O(\sqrt d)\). Thus the sum of the losses for \(s\in[a-d,a-1]\) is \(O(N\sqrt d)\). The late warm means are uniformly \(O(1)\) there by terminal norm, speed and the same mean-energy identity. There is an actual early reference \(t_*\) with \(\mu_{t_*}=O(\sqrt G)\). Its lag to the required early state satisfies \(\|y_{r_a}-y_{t_*}\|=O(\sqrt d)=O(N/G)\). For \(|y_{r_a}(i)|\le\tau_a\), either \(|y_{t_*}(i)|\le2\tau_a\) or \(|y_{r_a}(i)|\le|y_{r_a}(i)-y_{t_*}(i)|\). This bounds the small-height norm at the actual early endpoint by
\[
 (2\tau_a\|y_{t_*}\|_1)^{1/2}+O(N/G)=O(N/G).
\]
This reference is for the norm estimate. The retained signed test still uses \(y_{r_a}\) itself. [Paired mean-loss and first-norm transfer](round-295-joint-cold-receiver-lower-displacement-cut.md)

Define \(A_r^{\rm g}(i)=[-y_r(i)]_+\) on sites with \(-y_r(i)>\tau_r\) and \(y_t(i)<0\) for every integer \(t\in[r-H_r,r+H_r]\), zero elsewhere. The estimates give
\[
 \boxed{\quad W'=\langle g_-, A_{r_m}^{\rm g}-A_{r_a}^{\rm g}\rangle+O_M(N/G).\quad}       \tag{4}
\]
Here the original R294 \(W'\) and (1) represent the same \(\mathcal B\) up to the already paid R294 prefix, floor and caps. This form eliminates the minority-switch moments of the preceding representation. It uses two actual warm endpoint fields, each with a strict negative sign throughout its indicated interval. The original bank probe still uses the same shallow receiver \(\tau_{\rm bank}\); its spatial Gram and full pooled price \(L-e_J[\tau_{\rm bank}]-\sum_{s<b}w_s\) stay in the comparison. A signed upper bound on (4) against that price, and hence the first gate, remains open. [Original first-gate comparison](../../research/gpt-warm-class-signed-mixing-294.md)

## Finite replay

On the genuine \(p=181\) enlarged parity bank, the 1024-bit Arb replay checks the fixed geometric recursion against its explicit sum and the physical mean step at every time. It uses endpoints \(1,17\), illustrative sign spans zero and two, and threshold \(0.006\). Each retained negative endpoint field has 47 sites. Its signed endpoint difference is \(+0.000380673658207510\). Restoring the actual height, positive, drift, initial, floor and mark corrections gives the unchanged warm readout \(+0.00135200848128930\), with equality residual below \(10^{-50}\) in absolute value. The check also verifies the constant-mode loss on the two actual lag-18 pairs at starts 0 and 1. The prescribed bank is empty on this fixture. The asymptotic pruning estimates and geometric localization are proved above. [Replay script](round-295-warm-bank-two-guarded-negative-endpoints-check.py)
