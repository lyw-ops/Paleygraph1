# Pay the full endpoint occupation on the original Paley sender

Use the genuine R294 decision family, the two physical zero starts, both original lag windows and the complete R283 price. Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\), \(U=A_b-A_{a_0}\), and \(v=g/H\) with \(H\ge\varepsilon N\). Put \(I_j=[j-q,j-1]\cap\mathbb Z\) for \(j=a_0,b\). For \(r=0,1\) write \(x^0=x,x^1=y\) and \(A_s^r,C_s^r=(\phi^r(x_s^r)\mp x_s^r)/2\), with \(A_s=A_s^0\). Use the original R283 sender \(a=\mathbf1_E m_0\), with \(W(i)\le M^3|U_i|\) on \(E\). The order of limits is qualifying primes at fixed sufficiently large \(M\), then \(M\to\infty\). This draft awaits independent review. [Original sender and price](../../research/gpt-independent-audit-283.md) · [Astra's route assessment](round-295-astra-route-assessment.md)

The original full-width intervals admit the following cumulative bound:
\[
 P_i=\mathbf1_{E\setminus\{0\}}(i)
       \sum_{j\in\{a_0,b\}}\sum_{s\in I_j}\big(C_s^0(i)+C_s^1(i)\big),
 \qquad
 \boxed{\ \|P\|\ll_M (N\sqrt q)^{1/2}\ll_M N G^{-1/4}.\ }             \tag{1}
\]
This sums the nonnegative heights themselves on both floors and both windows, so it also covers arbitrarily selected bounded signed parts of this cumulative source. Previous full-width estimates in this route covered the positive \(U\) donors or selected per-lag strips. The stronger bound over all donor signs there used a shorter lag window. [Previous full-width and shorter-window estimates](round-284-lag-window-full-forcing.md)

## Pair every observation with a cold reference in its own or the opposite endpoint window

Fix two endpoint indices \(j,k\in\{a_0,b\}\) and either floor \(r\). For a fixed integer offset \(h\), compare the actual warm or cold observation \(x_s^r\) with the actual cold reference \(x_{s+h}\) on \(D_h=I_j\cap(I_k-h)\). Put \(d_s=x_s^r-x_{s+h}\). The cross-floor activation deficit on the bulk is exactly
\[
 d_s(i)^2+4w_i^r-\big(\phi^r(x_s^r)(i)-\phi^0(x_{s+h})(i)\big)^2
   =4\big(A_{s+h}(i)C_s^r(i)+C_{s+h}^0(i)A_s^r(i)\big).
\]
At the mark the same-floor Lipschitz inequality gives a nonnegative deficit. As \(K^2=I-\mathbf1\mathbf1^*/n\), the exact midpoint comparison therefore gives
\[
 2\langle A_{s+h},C_s^r\rangle_{\rm bulk}
 \le \|d_s\|^2-\|d_{s+1}\|^2+2/T.                                   \tag{2}
\]
For the cold observation the last term is zero. The orientation in (2) permits negative as well as positive offsets, since both physical trajectories advance by one step. [Original cross-floor identity](../../research/gpt-signed-real-mark-warm-ledger-274.md)

The pair and its successor have norm \(O(N)\) in these two endpoint ranges, using the zero-start bound on the early range, the critical terminal bound and the true same-floor lag bound near \(b\), and the bounded cold–warm gap. If \(D_h=[l,u]\), then \(\|d_{u+1}-d_l\|=O(\sqrt q)\). Thus summing (2) over the actual interval \(D_h\) gives \(O(N\sqrt q+q/T)\). There are at most \(2q-1\) offsets connecting any fixed ordered pair of endpoint windows. Expand the following sum and group by these offsets to obtain
\[
 \bar A_k=\frac1q\sum_{t\in I_k}A_t,
 \qquad
 \sum_{s\in I_j}\langle \bar A_k,C_s^r\rangle_{\rm bulk}\ll N\sqrt q.     \tag{3}
\]
This bound applies across the two windows in either time direction. It uses the norm drop over the actual length-\(q\) comparisons, even when their absolute time separation is of order \(T\). With both windows early, the same-floor lag estimate and the bounded cross-floor gap give \(\|d_l\|=O(\sqrt q+1)\), so dropping the terminal term gives \(O(q)\) in (3). With both windows late, the late speed gives \(\|d_l\|=O(1+q/N)\), hence \(O((1+q/N)^2)\) in (3).

## Use the original occupation mask once

Both endpoint windows fit inside the endpoint sums in \(W\). In particular \(P\le M^3|U|\) on its support. Also \(|U|\le A_{a_0}+A_b\), and \(\|A_k-\bar A_k\|\ll\sqrt q\) by the same physical lag estimate and Lipschitz negative factor. Combining these gives
\[
 \|P\|^2\le M^3\langle P,|U|\rangle
 \le O_M(N\sqrt q)+O_M(\sqrt q)\|P\|.
\]
Here (3) is applied before the restriction because all products in it are nonnegative. Absorb half the last term by the quadratic inequality and use \(q\le N^2\) to prove (1). At the sites of \(U<0\) the early part of \(P\) alone has norm \(O_M(\sqrt q)\) by \(|U|\le A_{a_0}\) there and the early same-window bound. At sites of \(U>0\) the late part alone has norm \(O_M(1+q/N)\) by \(|U|\le A_b\), late same-window bound and the sharper \(\|A_b-\bar A_b\|\ll q/N\). The marked site is eventually outside \(E\) at each fixed \(M\), by \(W(0)\ge2\) and the original bound \(|U(0)|\le M/(4\sqrt T)\) that membership would require.

## Cumulative forcing with a Paley operator before the mask

For either fixed floor define \(B_k^r=C^r_{b-k}-C^r_{a_0-k}\) for \(1\le k\le q\). A sum with arbitrary site-and-time coefficients of modulus at most one, **masked before any further transform**, is bounded in norm by (1). For a scalar sequence \(\alpha_k\) with bounded supremum and total variation, set \(B_\alpha=\sum_k\alpha_k B_k^r\). The original paired-lag loss with \(d_k^r=x^r_{b-k}-x^r_{a_0-k}\) gives
\[
 Q_-^0 B_k^r=-Q_-^0(d_{k-1}^r-d_k^r),\qquad
 \sum_{k=1}^q\|J B_k^r\|^2\ll N\sqrt q,
 \qquad J=\mathbf1\mathbf1^*/n.
\]
These are the exact negative-sector step and squared mean term of the actual same-floor lag. Abel summation after subtracting \(d_0^r\) gives \(\|Q_-^0 B_\alpha\|=O(\sqrt q)\). The mean sum has norm \(O(N^{1/2}q^{3/4})\) by Cauchy–Schwarz, and \(\|a\mathbf1/\sqrt n\|=O_M(N^{-1})\) from the original sender support bound. Using \(K=I-2Q_-^0-J\) and \(Q_+^0=I-Q_-^0-J\), we obtain
\[
 \|K(a K B_\alpha)\|+\|K(a Q_+^0 B_\alpha)\|\ll_M N/G^{1/4}.           \tag{4}
\]
The mask here acts after the first operator. Thus both transforms in the previous cumulative forcing test are paid through the original full-width lag range, using the masked occupation bound (1). [Paired-lag dissipation and original positive-sector remainder](round-284-lag-dissipation-priced-forcing.md)

## A stronger sender restriction for Astra's row test

Let \(E_* = \{i\in E\setminus\{0\}:P_i\le G^{-1/8}|U_i|\}\). The bound (1) gives
\[
 \|\mathbf1_{E\setminus E_*}aU\|\le G^{1/8}\|P\|\ll_M N/G^{1/8}.
\]
Starting with the corrected sender \(Y=-K(a_{\rm keep}U)\), put \(Y_*=-K(\mathbf1_{E_*}a_{\rm keep}U)\). Then \(\|Y-Y_*\|\ll_M N/G^{1/8}\). Define \(b_\delta(Y)=\sum_S v_i^2\mathbf1_{Y_i\le \pi_i+(1-\delta)g_i}\) from Astra's assessment. For \(0<\delta<\delta+\sigma<1\),
\[
 b_{\delta+\sigma}(Y_*)\le b_\delta(Y)+\frac{\|Y-Y_*\|^2}{\sigma^2 H^2}.   \tag{5}
\]
Indeed a newly counted row not counted at the lower margin must have \(|Y_i-Y_{*,i}|>\sigma g_i\). The analogous inequality with \(Y\) and \(Y_*\) exchanged follows from the same test. The error in (5) is \(O_{M,\varepsilon,\sigma}(G^{-1/4})\). The test for failed receiver mass can therefore use only senders whose **total** positive occupation is a vanishing fraction of \(|U_i|\) across both original lag windows. The rest of the signed comparison keeps the full original bank correction, the original warm gates and all price rows. The uniform positive lower bound for \(b_\delta\) remains open. [Corrected receiver transfer](round-295-sender-uniform-endpoint-occupation.md)

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=181\) cold and warm trajectories, the archived illustrative lag width two, and the original 26 active sender sites. It checks 24 offset telescopes in the two observation floors and four ordered window pairs, including offsets in both directions. The largest averaged cross-floor or cold overlap in (3) is about \(0.57593702\). Both signs of \(U\) occur in the active sender. The cumulative occupation there has norm about \(0.68868440\) and \(\langle P,|U|\rangle\) is about \(0.30045665\). The check also verifies both exact pre-mask operator decompositions in (4) and tests (5) in each direction at three illustrative nontrivial relative cuts on the original sender. The equalities enclose zero with absolute residual below \(10^{-50}\). [Replay script](round-295-sender-full-window-positive-occupation-check.py)
