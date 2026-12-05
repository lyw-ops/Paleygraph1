# The warm receiver price has a time-dependent spectral weight

Use the genuine cold and warm zero starts, original receiver \(S\), original probe \(v=g/\|g\|\), \(l=a_0+1\), \(h=b-l\), \(I=[l,b)\), \(N=T^{1/4}\), and \(G=\log(2+T)\). Keep the complete original price and every correction in the R287–R295 transfer. This draft studies the original physical hinge and awaits independent review. [Persistent receiver and cold terminal reduction](round-296-persistent-receiver-spectral-reduction.md) · [Original signed first gate](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## The warm receiver propagates its own debit

Put \(B=(I-K_{SS})/2\), \(C=I-B\), and \(A=K_{S,S^c}/2\), using the original \(S\). Write \(R_s=-y_s|_S\), \(c_s=C_s^y|_S\), and \(\Phi_s=\phi^F(y_s)|_{S^c}\). Since \(\phi^F(y_s)|_S=R_s+2c_s\), the exact warm step and priced hinge are
\[
 R_{s+1}=B R_s-A\Phi_s-K_{SS}c_s,
\]
\[
 \begin{aligned}
 H={}&\langle(B^h-I)v,R_l\rangle
     -\sum_{s\in I}\langle A^*B^{k_s}v,\Phi_s\rangle
     -\theta\|v\|_1\\
    &-\sum_{s\in I}\langle (I+B^{k_s}K_{SS})v,c_s\rangle+\epsilon,
            \qquad k_s=b-1-s .
 \end{aligned}                                                         \tag{1}
\]
Here \(\epsilon=\langle v,-x_b|_S-|x_{a_0}||_S-(R_b-R_l)\rangle=O(1)\). This uses the two same-start endpoint gaps and the genuine first cold step into \(I\), where the cold receiver is nonpositive. Thus the warm price has a second occurrence through the receiver dynamics. Its coefficient is \(I-B^{k_s}+2CB^{k_s}\), because \(K_{SS}=2C-I\).

## Replace the full timed occupation by the original gated debit

Let \(\beta_s\) denote the original gated nonnegative warm summands, as vectors on \(S\), with \(\beta=\sum_s\beta_s\). Keep their three physical gates and original times. They satisfy
\[
 0\le\beta_s\le c_s,\qquad
 \left\|\sum_{s\in I}(c_s-\beta_s)\right\|\ll_\eta 1+N/G .
\]
Also \(\|\sum c_s\|\ll N\) from the hinge, and \(\beta_s=0\) for \(k_s<J_*\), where \(J_*=\lfloor\sqrt T/G\rfloor\) is the original right cutoff written in lag coordinates. [Audited counting estimate and original timed gates](../../research/gpt-independent-audit-277.md)

The following maximal bounds use \(0\le B\le I\) as an operator. Absolute values and maxima in them are coordinatewise:
\[
 \left\|\max_{0\le k\le h}|B^k u|\right\|\ll\sqrt{\log(2+h)}\|u\|,\qquad
 \left\|\sup_{k\ge D}|CB^k u|\right\|\ll (D+1)^{-1}\|u\|.                \tag{2}
\]
For the first bound, include \(k=0\) and the dyadic samples \(B^{2^j}u\), bounding their maximum by their square sum. On a block \(2^j\le k<2^{j+1}\), the coordinatewise squared variation from its initial sample is at most \(2^j\) times the sum of the squared adjacent differences. Summing across the blocks is bounded by \(\sum_{k\ge1} k\|CB^k u\|^2\ll\|u\|^2\), because \(\sum_{k\ge1} k c^2(1-c)^{2k}\le1\) for \(c\in[0,1]\). For the second estimate, use the sample at \(D\) and the sum of subsequent adjacent differences, with \(\|CB^D\|\ll(D+1)^{-1}\) and \(\sum_{k\ge D}\|C^2B^k\|\ll (D+1)^{-1}\). No entrywise positivity of \(B\) is used.

For any nonnegative vectors \(d_s\) and time probes \(w_s\), \(|\sum_s\langle w_s,d_s\rangle|\le\|\max_s|w_s|\|\,\|\sum_s d_s\|\). Apply this inequality and (2) to the missed positive occupation \(c_s-\beta_s\). Its price pairing with \(I-B^{k_s}\) costs \(O_\eta(1+N/\sqrt G)\). The \(2CB^{k_s}\) term costs \(O_\eta(1+N/G+N/(J_*+1))\) using \(D=0\) on the missed occupation and \(D=J_*\) on the gated occupation. Consequently the exact price in (1) obeys
\[
 \boxed{\displaystyle
 \sum_{s\in I}\langle(I+B^{k_s}K_{SS})v,c_s\rangle
   = \sum_{s\in I}\langle (I-B^{k_s})v,\beta_s\rangle
       +O_\eta(1+N/\sqrt G).}                                          \tag{3}
\]
These bounds are uniform for \(\|v\|\le1\) on the original receiver. In particular (3) does not replace a signed spectral projection by the absolute value of its times or rows. Each eigenvalue \(c\) of \(C\) weights its original gated summand by \(1-(1-c)^{k_s}\).

## Isolate a bounded-dimensional filtered price and exterior work

Take \(u=1/(TG)\), \(w=8G^2/\sqrt T\) for sufficiently large primes, and decompose \(v=v_L+v_M+v_H\) into the \(C\)-spectral ranges \([0,u]\), \((u,w)\), \([w,1]\). On \(v_L\) the price in (3) costs \(O(N/G)\): the maximal norm of \((I-B^k)v_L\) is at most \(\sum_{j<h}\|CB^jv_L\|\le hu\|v_L\|\). On \(v_H\), the difference from the original full gated price costs \(o(N/G)\). In fact
\[
 \left\|\max_{J_*\le k\le h}|B^k v_H|\right\|
  \ll\sqrt G\,(1-w)^{J_*}\|v_H\|,
\]
by starting (2) at \(J_*\), and \(wJ_*\ge4G\) eventually. Every low or intermediate eigenvalue has \(|2c-1|\ge1-2w\). Paley flatness and \(|S|\theta^2\le\|x_b\|^2=O(N^2)\) give
\[
 {\rm rank}\,\mathbf1_{[0,w)}(C)\le
 \frac{\|K_{SS}\|_{\rm F}^2}{(1-2w)^2}=O_\eta(1).
\]
The intermediate price consists of at most this many signed scalar filter sums.

The high exterior history can be replaced by the genuine cold stationary expression from the persistent receiver equation. In fact define
\[
 \mathcal S_H=-\langle A^*C^{-1}v_H,\phi^0(x_b)|_{S^c}\rangle
                       -\langle v_H,-x_l|_S\rangle ,
\]
where \(C^{-1}\) is used only on the high subspace. The cold terminal step gives the signed displacement on \(v_H\) within \(O(1/(wN))\) of \(\mathcal S_H\). Here the actual warm and cold endpoints differ by \(O(1)\), and the actual high price is the original gated one to the error stated above. Equations (1)–(3) therefore yield
\[
 \boxed{\begin{aligned}
 H={}&\mathcal S_H+\langle (B^h-I)v_M,R_l\rangle
      -\sum_{s\in I}\langle A^* B^{k_s}(v_L+v_M),\Phi_s\rangle\\
     &-\theta\|v\|_1-\langle v_H,\beta\rangle
      -\sum_{s\in I}\langle(I-B^{k_s})v_M,\beta_s\rangle
        +O_\eta(1+N/G).
 \end{aligned}}                                                       \tag{4}
\]
For the sharper error in (4), use (3) only on \(v_L+v_M\). On a subspace with orthonormal eigenbasis \(e_j\) of cardinality \(r=O_\eta(1)\), a vector \(u=\sum_j u_j e_j\) has \(\|\sup_k |B^ku|\|\le\sum_j |u_j|\le\sqrt r\|u\|\). The same bound holds for \(I-B^k\), and for \(CB^k\) it improves by the factor \(w\). Thus the missed prices on this subspace cost \(O_\eta(1+N/G)\) and the \(2CB^k\) term costs \(O_\eta(wN)\). The high part uses the original gated price directly with the same counting error, and the low prefix costs \(O(N/G)\) by \(\|R_l\|=O(N)\).

This places all unresolved warm exterior history in a bounded-dimensional receiver subspace and shows exactly how the intermediate original price reduces or offsets its signed work. A uniform joint upper bound for (4) at scale \(o(N)\) remains open. The first-gate transfer retains its original exceptional corrections and all row prices.

## Only the positive-sector occupation carries the warm exterior difference

For \(f=v_L+v_M\), let \(I_S,I_E\) extend the receiver and its exterior by zero, and let \(P,Q,J\) be the spatial positive, negative and constant projections. Put \(Z_s=C_s^y-C_s^x\) and \(\Delta\Phi_s=\phi^F(y_s)-\phi^0(x_s)\) on the full space. The exact identities \(P I_E A^*u=P I_S Bu\) and \(Q I_E A^*u=-Q I_S Cu\) give
\[
 \sum_{s\in I}\langle A^*B^{k_s} f,\Delta\Phi_s|_{S^c}\rangle
   =\sum_{s\in I}\langle P I_S B^{k_s+1} f,PZ_s\rangle+O_\eta(1).        \tag{5}
\]
For proof, test one eigenvector \(e_j\) of \(C\) at a time. Its negative projection has the factor \(c_j(1-c_j)^{k_s}\), whose sum is at most one. The full activation gap has uniformly bounded norm, by the genuine same-start comparison. The constant projection has norm \(O(\sqrt{|S|/n})\) and the actual time square sum of constant activation gaps is bounded, so its contribution costs \(O_\eta(\sqrt{T|S|/n})=O_\eta(N^{-1})\). Finally the positive projection of the warm–cold negative-activation difference is \(P[(y_{s+1}-x_{s+1})-(y_s-x_s)]\). Its geometric weight is monotone with total variation at most one. Summation by parts bounds that contribution by the same-start endpoint gap and its uniform bound throughout the interval. Sum over the bounded-dimensional set of eigenvectors.

Subtracting the exact two receiver recurrences and using their same-start endpoint gaps also gives
\[
 \sum_{s\in I}\langle A^*B^{k_s} f,\Delta\Phi_s|_{S^c}\rangle
       = \sum_{s\in I}\langle B^{k_s}f,\beta_s\rangle+O_\eta(1+N/G).
\]
Indeed the warm-only forcing on the receiver is \(-K_{SS}c_s\), and \(-B^{k_s}K_{SS}=B^{k_s}-2CB^{k_s}\). The missed prices and \(2CB^{k_s}\) cost the same as in (4). Thus the removed fraction \(B^{k_s}\) of the original self-price is carried back by the warm positive-sector exterior difference, to the stated error. Estimating those two warm pieces as independent can lose this cancellation. [Spatial projection of the exterior receiver probe](round-296-priced-receiver-positive-sector-extension.md#an-exact-sector-formula-for-the-exterior-probe)

## Finite replay

The 1024-bit Arb replay checks the warm recurrence, exact price filter and all signed restorations of (4) and (5), with illustrative spectral thresholds on the genuine \(p=389\) and \(p=2069\) fixtures. It uses the actual reflective symmetry of the receiver, including the original timed gates.

| Prime | Ranks of the three bands on even rows | Full timed price in (1) | Gated price filtered by \(I-B^k\) | Intermediate gated price | Restored hinge |
| --- | ---: | ---: | ---: | ---: | ---: |
| 389 | 1, 2, 6 | 0.153947 | 0 | 0 | 0.290227 |
| 2069 | 1, 7, 25 | 0.178303 | \(4.3794721\cdot10^{-5}\) | \(-1.6226224\cdot10^{-5}\) | 0.210845 |

At \(p=2069\), the full filtered gated price is positive while its intermediate component is negative. The measured finite exterior and missed-price corrections are kept in the reconstruction. The asymptotic error bounds concern the original growing-prime class. [Replay script](round-296-receiver-time-filtered-price-check.py)
