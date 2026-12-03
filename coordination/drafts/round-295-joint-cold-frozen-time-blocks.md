# Freeze the joint cold propagation on growing time blocks

Use the genuine R294 decision family, two original zero starts, the same receiver and both lag windows. Write \(N=T^{1/4}\), \(G=\log(2+T)\) and \(m=b-q\). Take qualifying primes first at each sufficiently large fixed \(M\). This calculation gives a blockwise constant alternative to the time-dependent cold adjoint and awaits independent review. [Original audited comparison](../../research/gpt-independent-audit-294.md) · [Aligned cold comparison](round-295-joint-cold-aligned-source.md)

Use the original common-time combined tests \(f_j\) and projector \(P\) perpendicular to \(\mathbf1,p_0=e_0-\mathbf1/n,q_0=Ke_0\). Thus \(PK=KP\), \(z_s=Px_s\) for the actual cold orbit, and \(h_s=x_s-z_s=\gamma_s p_0+\xi_s q_0\). As in the aligned cold comparison,
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+\sum_{j\le m}\langle Pf_j,z_j\rangle+O_M(1+N/G),\qquad \sum_{j\le m}\|f_j\|=O_M(1).                 \tag{1}
\]
In particular the original suffix pullback and original price are used. The other inputs are \(\sum_{s<D}(\|h_s\|^2+\mu_s^2)\ll D\), where \(\mu_s=j_0^*\phi^0(x_s)/2\), \(j_0=\mathbf1/\sqrt n\), and \(\|\xi-2g\|_{\ell^2(s<m)}=O(1)\) for \(g_s=\sqrt{x_s(0)^2+4}/2\). [Two-column Gram solve and mark trace](round-294-joint-positive-cold-support.md)

## Constant cold slopes and the cost of sign changes

Let \(L=\lfloor\sqrt T/G^2\rfloor\), \(H_*=\max(1,\lfloor(4T)^{1/8}/G\rfloor)\). On the middle interval \([L,m-2H_*)\), use dyadic slabs \([R,2R)\), \(R=2^jL\), and divide each slab into consecutive blocks of length at most \(H_R=\max(1,\lfloor R^{1/8}/G\rfloor)\). Add cuts at each injection time \(j\) with \(f_j\ne0\) and at \(a_0+1\). The actual tests have at most \(O(q+d+1)=O(\sqrt T)\) injection times, because the two early windows have width at most \(q+d\) and late tests have gathered at \(m\). Here \(d=\lceil\sqrt T/G^2\rceil\) is the retained bank window width. The total number of blocks is \(O(G T^{7/8})\). [Common-time test support](../../research/gpt-warm-class-signed-mixing-294.md)

On such a block \(B=[u,v)\), let \(R_B^+\) indicate the off-mark coordinates that are strictly positive at **every** \(s\in B\). Let \(R_B^*\) indicate the bulk coordinates with both a strictly positive and a nonpositive sample in the block. On the remaining bulk coordinates all samples are nonpositive. With \(\epsilon_R=H_R^2R^{-3/4}\in(0,1]\) for large \(T\), choose bulk slope \(+1\) on \(R_B^+\), \(-1+\epsilon_R\) on \(R_B^*\), and \(-1\) on the rest. Set the marked slope to zero, and call the resulting constant diagonal \(D_B\). For \(s\in B\), let \(\rho_s=\phi^0(x_s)-D_Bx_s\). Its bulk part is supported on \(R_B^*\) and satisfies \(|\rho_s(i)|\le2|x_s(i)|\) there. The exact forward projected step on \(B\) is
\[
 z_{s+1}=A_Bz_s+PK R_B^+h_s+\tfrac12 PK R_B^*(\rho_s+\epsilon_R h_s),
 \qquad A_B=P(I+KD_B)P/2\big|_{\operatorname{ran}P}.                  \tag{2}
\]
This is the cold update, using \(PKh_s=PK e_0=0\). On the omitted early and late time strips represent the true projected update with the original plus-oriented fitted slope and aligned residual. These choices give one actual piecewise backward recurrence with the original \(Pf_j\). Write \(k_s=K\lambda_{s+1}\) for this recomputed joint field. The midpoint loss and projection loss apply at every step, including time cuts. Applied to each injection and combined by the space-time triangle inequality they give
\[
 \sum_s\|\sqrt{I-D_s^2}\,k_s\|^2+\sum_s\|(I-P)L_s^*\lambda_{s+1}\|^2=O_M(1),\qquad
 L_s=(I+KD_s)/2 .                                                       \tag{3}
\]
The prefix aligned work is \(O_M(\sqrt L)\), and the last \(2H_*\) aligned times cost \(O_M(\sqrt{H_*})\) by the true terminal energy and speed, as in the persistent source calculation. These bounds use (3) for the new joint field. [Prefix and terminal strip estimates](round-295-joint-cold-persistent-source.md)

If \(i\) is unstable in a block and \(x_s(i)\ne0\), an opposite closed half-line sample occurs within \(H_R\) steps in one direction or the other. The signed version of the two-sided scalar height bound, using orientation \(\operatorname{sgn}(x_s(i))\), followed by the true cold lag-\(4H_R\) and lag-one midpoint telescopes, gives
\[
 \sum_{B\subset[R,2R)}\sum_{s\in B,\,i\in R_B^*}|x_s(i)|^2\ll H_R^4 R^{-1/2}.                \tag{4}
\]
Indeed the scalar bound uses the product \([-x_{s-2H_R}(i)x_{s+2H_R}(i)]_+\) and the squared second differences on that interval, with coefficient \(O(H_R^3)\). Each second difference is counted at most \(4H_R\) times. The telescopes start no earlier than \(R-2H_R\ge R/2\) and use squared initial speed \(O(R^{-1/2})\). All endpoints are within \([0,m]\). The sign-reversed scalar inequality follows by replacing the whole coordinate path in the earlier proof by its negative. [Two-sided height bound](round-295-joint-cold-persistent-source.md)

Since \(1-D_B(i)^2\ge\epsilon_R\) on \(R_B^*\), the last term in (2), evaluated against the true new joint field, has total absolute work on the slab at most
\[
 O_M\left(\epsilon_R^{-1/2} H_R^2R^{-1/4}+\epsilon_R^{1/2} R^{1/2}\right)
 =O_M(H_R R^{1/8}).                                                    \tag{5}
\]
The first term is (4) and the second uses \(\sum_{s<2R}\|h_s\|^2\ll R\). The dyadic sum is \(O_M(N/G)\). Thus relative to (1) all changing-sign sites in the frozen representation are paid, without estimating their number.

## One fixed operator and one force per block

Let \(r_s=\langle R_B^+q_0,k_s\rangle\) on \(B\). Because \(\lambda_{s+1}\) and \(k_s\) are perpendicular to \(q_0\), one has
\[
 r_s=\langle q_0,(I-P)L_s^*\lambda_{s+1}\rangle
             -\tfrac12\epsilon_R\langle q_0,R_B^* k_s\rangle .         \tag{6}
\]
The last term has bounded time square sum by the damped part of (3), since \(\epsilon_R\le1\). Hence \(\|r\|_{\ell^2}=O_M(1)\). In the stable term of (2), replacing \(h_s\) by \(\xi_s q_0\) costs \(O_M(T/\sqrt n)=o_M(1)\) in absolute work, because \(p_0=-1/n\) on bulk sites, \(\sup_s\|k_s\|=O_M(1)\), and \(\sum_s|\gamma_s|=O(T)\). Replacing \(\xi_s\) by \(2g_s\) then costs \(O_M(1)\).

Let \(\bar g_B\) be the mean of \(g_s\) over \(B\). The actual mark estimate \(\sum_{R\le s<2R}|g_{s+1}-g_s|^2\ll R^{-1/4}\) and the elementary block approximation by a mean bound the squared error on a slab by \(O(H_R^2R^{-1/4})=O(G^{-2})\) whenever the blocks are nonsingletons. Singletons have zero error. The total error in the signed work after replacing \(g_s\) by \(\bar g_B\) is \(O_M(G^{-1/2})\) by (6). [Marked increments](round-294-clamped-mark-time-localization.md)

Finally put \(a_B=PKR_B^+q_0\) and \(U_B=\sum_{j=0}^{v-u-1}A_B^j a_B\). There is no injection at any \(u<j<v\), so \(\lambda_{s+1}=(A_B^*)^{v-1-s}\lambda_v\) for \(s\in B\). The exact block identity \(\sum_{s\in B}r_s=\langle U_B,\lambda_v\rangle\) gives
\[
 \boxed{\displaystyle S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+\sum_B 2\bar g_B\langle U_B,\lambda_v\rangle+O_M(1+N/G).}                    \tag{7}
\]
For blocks in the original occupation interval \(a_0<s<m\), the positive mask excludes the original receiver. The blocks use the same original tests, projected onto the same space, and one full warm price in (7). The joint signed comparison now concerns a time-ordered product of fixed block operators, with one constant force per block. Bounding this block sum against \(\Theta+V-e_J[\tau]\) remains the first-gate obligation.

## Finite replay

On the enlarged \(p=181\), \(m=18\) physical fixture, the illustrative block endpoints are \(0,1,2,3,6,10,14,18\), including the original injections, with \(\epsilon_R=1/8\). The checker uses the frozen rule throughout this short fixture. Ten block-coordinate pairs have a sign change. Forward summation of the powers of each block operator reproduces the backward probe sum, giving signed block work \(+0.05058749606526\). The exact projected pairing is \(+0.03916960947735\) after restoring the mark trace replacement, within-block averaging, flat mean and unstable work. The unstable work is \(-0.00128714646182\) here. The 1024-bit Arb replay checks the projected forward recurrence, the combined backward loss and the signed identities, with equality residuals enclosing zero and absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-frozen-time-blocks-check.py)
