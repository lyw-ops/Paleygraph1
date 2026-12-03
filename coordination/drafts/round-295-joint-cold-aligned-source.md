# The joint comparison with a nonnegative cold source aligned with the Paley column

Use the genuine R294 decision family, both original zero starts, the same receiver, both lag windows and the complete warm price. Take the qualifying-prime limsup first at each sufficiently large fixed \(M\). Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\) and \(m=b-q\). This is an exploratory calculation awaiting independent review. [Audited decision and price](../../research/gpt-independent-audit-294.md) · [Projected cold representation](round-294-joint-positive-cold-support.md)

## Keep the full joint score and change the affine split

Let \(p_0=e_0-\mathbf1/n\), \(q_0=Ke_0\) and \(P\) be the orthogonal projection perpendicular to \(\mathbf1,p_0,q_0\). This space is \(K\)-invariant. Put \(z_s=Px_s\) for the projected true cold state and \(h_s=(I-P)x_s=\gamma_sp_0+\xi_sq_0\). Keep the same gathered bank and pulled-back bare comparator tests \(f_j\) through \(m\). The preceding calculation gives
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+\sum_{j\le m}\langle Pf_j,z_j\rangle+O_M(1+N/G+T^{1/8}),\qquad \sum_j\|f_j\|=O_M(1).                       \tag{1}
\]
The pullback of the original comparator suffix and all original warm gates were already included in these tests and in \(V\). The formula also applies when the retained bank is empty.

For any choice \(\epsilon_s\in\{-1,+1\}\), add the invisible field \(\epsilon_s h_s\) to the cold activation. Set \(w_s=\phi^0(x_s)+\epsilon_s h_s\). The exact projected step is
\[
 z_{s+1}=\tfrac12(z_s+PKw_s),\qquad
 w_s(i)=|x_s(i)|+\epsilon_s h_s(i)\quad(i\ne0),                         \tag{2}
\]
since \(PKh_s=0\). At each bulk site split \(w=dz+r\) by setting \(d=w/z\), \(r=0\) when \(|w|\le|z|\), with \(d=0\) when both are zero. When \(|w|>|z|\), set \(d=z/w\), \(r=(w^2-z^2)/w\). Then \(|d|\le1\) and \(r^2/(1-d^2)=[w^2-z^2]_+\) with zero ratio when both numerator and denominator vanish. At the mark set \(d=0\), \(r=w\); its drive is killed by \(PK e_0=0\).

For the **positive cold support** choose \(\epsilon_s=+1\). Then \(w^2-z^2=4[x]_+ h\) on the bulk since \(z=x-h\). Thus the nonzero residual is supported precisely where \(x>0\) and \(h>0\). Its exact formula and weighted energy there are
\[
 r=\frac{4 x h}{x+h}>0,\qquad \frac{r^2}{1-d^2}=4 x h.                \tag{3}
\]
At every other bulk site the full activation in (2) is propagated by the fitted slope with zero residual. For times \(a_0<s<m\), the original receiver \(S\) has \(x_s\le0\) and contributes no bulk residual. The sign of the source (3) is nonnegative even where the original unprojected Paley column changes sign.

## Dissipation pays the small and opposite-sign regions

Let \(D_s=\operatorname{diag}d_s\), \(L_s=(I+KD_s)/2\), \(\lambda_m=Pf_m\), and \(\lambda_s=Pf_s+PL_s^*\lambda_{s+1}\). Use this adjoint, computed for the **full** slope from (2), and write \(k_s=K\lambda_{s+1}\) as a spatial vector. The midpoint norm identity with \(\|K\|\le1\), followed by orthogonal projection, gives squared loss at least \(\|\sqrt{I-D_s^2}K\lambda\|^2/2\) for a homogeneous backward step at \(\lambda\in\operatorname{ran}P\). Telescope per injection and use the space-time triangle inequality to get \(\sum_s\|\sqrt{I-D_s^2}k_s\|^2=O_M(1)\). The mark pairs to zero. From the genuine zero start, the tested state sum in (1) is exactly \(\frac12\sum_{s,i\ne0}r_s(i)k_s(i)\). For any spacetime region \(E\), (3) bounds the absolute work there by
\[
 \tfrac12\sum_E |r_s(i)k_s(i)|
 \ll_M \left(\sum_E[x_s(i)]_+[h_s(i)]_+\right)^{1/2}.                \tag{4}
\]

Here are energy bounds for (4) using the actual trajectory. With \(\mu_s=j_0^*\phi^0(x_s)/2\), \(j_0=\mathbf1/\sqrt n\), one has \(\sum_{s<m}\mu_s^2=O(T)\), \(\sum_i[x_s(i)]_+\le\sqrt n\mu_s\) and \(\sum_{s<m}(\gamma_s^2+\xi_s^2)=O(T)\). The last bound follows from the two stable scalar recursions for \(\chi_s=x_s(0)\) and \(u_s=(Kx_s)(0)\), with \(g_s=\sqrt{\chi_s^2+4}/2\), and the uniformly conditioned two-column Gram solve. Indeed \(|\chi_{s+1}|\le|\chi_s|/2+L_K\mu_s\), and \(u_{s+1}=u_s/2+g_s-\mu_s/\sqrt n\). The same squared-sum bounds with \(O(L)\) hold on any prefix of length \(L\). Also \(\xi_s>0\) for all \(1\le s<m\) at sufficiently large primes. In fact \(g_s\ge1\), \(\sup_s\mu_s=O(T^{1/8})\), so the scalar recurrence gives \(u_s\ge 1-o(1)\) for \(s\ge1\). The Gram formula and \(\sup_s(|\gamma_s|+|\xi_s|)=O(T^{1/8})\) give \(\xi_s=u_s+o(1)\) uniformly. At \(s=0\) the cold bulk source is zero.

At a bulk site \(h_s(i)=\xi_s q_0(i)-\gamma_s/n\). For \(\sqrt n q_0(i)\le \rho\) with \(\rho\ge0\), one has \([h_s(i)]_+\le\rho\xi_s/\sqrt n+|\gamma_s|/n\). Multiplying by \([x_s(i)]_+\) and using the squared sums above gives
\[
 \sum_{s<m,\,\sqrt n q_0(i)\le\rho,\,i\ne0}[x_s(i)]_+[h_s(i)]_+
 \ll \rho T+T/\sqrt n.                                                \tag{5}
\]
Thus the complete nonpositive-column region is paid for \(O_M(T^{-1/4})\) in (4). A second deletion pays all shallow positive states with \(0<x_s(i)\le \rho/\sqrt n\). Indeed \(\sum_i[h_s(i)]_+\le\sqrt n\|h_s\|\) and \(\sum_{s<m}\|h_s\|=O(T)\), so their sum in (4) is \(O(\rho T)\). A prefix of length \(L\) has sum in (4) at most \(O(L)\), using the prefix bounds for \(\gamma,\xi,\mu\) and the flat column. All these deletions are valid for arbitrary subsets and use the same \(k_s\).

In particular let \(L=\lfloor\sqrt T/G^2\rfloor\) and \(\rho=1/(\sqrt T G^2)\). The remaining exact source can be tested just on
\[
 \mathcal A=\{(s,i):L\le s<m,\ i\ne0,\ \sqrt n x_s(i)>\rho,\ \sqrt n q_0(i)>\rho\}.
\]
On this region \(h_s(i)>0\) for sufficiently large primes, since \(\xi_s\ge1-o(1)\) and \(|\gamma_s|/n=O(T^{1/8}/n)=o(\rho/\sqrt n)\). The result is
\[
 \boxed{\displaystyle
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+
 \frac12\sum_{(s,i)\in\mathcal A} k_s(i)\frac{4x_s(i)h_s(i)}{x_s(i)+h_s(i)}+O_M(1+N/G).}                                                        \tag{6}
\]
The same signed comparison is now carried by a nonnegative source on a single aligned quadrant. The propagated probes use the full (2), including slopes at deleted source sites. No part of the original warm gate is replaced by a cold test.

## A second choice of quadrant

If \(\epsilon_s=-1\) in (2), the same algebra at a bulk site gives \([w^2-z^2]_+=4[-x]_+[-h]_+\). The nonzero residual is again positive, now on \(x<0,h<0\). Either sign can be chosen separately at each time and frozen before the backward step. For example let \(A_s^+=\sum_{i\ne0}[x_s(i)]_+[h_s(i)]_+\) and \(A_s^-=\sum_{i\ne0}[-x_s(i)]_+[-h_s(i)]_+\). Choosing the smaller source energy at each time bounds the absolute tested state sum in (1) by \(O_M((\sum_s\min(A_s^+,A_s^-))^{1/2})\) with its recomputed joint adjoint. Choosing the plus branch in \(a_0<s<m\) retains the exact receiver exclusion there. The signed bound of (6) against the net original price is still needed. A small aligned energy would give an additional absolute payment, but no such uniform rate is proved here.

## Finite replay

On the existing enlarged \(p=181\) physical control with \(m=18\), both orientations recover the same projected pairing \(+0.03916960947735\) with the original price \(0.3193105071870\). The positive orientation has 731 strictly positive bulk site-times, 667 nonzero aligned source site-times and 661 surviving the two magnitude cuts. Its entire removed signed work is \(-0.00011470640763\), with absolute work \(0.00019013753405\). This checks that the cut must use an absolute error bound even though the fitted source is nonnegative. The original two receiver sites have zero residual at every tested time in \(a_0<s<m\). At 1024-bit Arb precision the checker verifies the full projected forward step, scalar weighted residual identity, backward loss and both signed telescoping sums. Its equality residuals enclose zero with absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-aligned-source-check.py)
