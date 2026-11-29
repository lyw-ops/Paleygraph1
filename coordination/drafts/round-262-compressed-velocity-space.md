# A compressed slow-space test on the actual terminal receiver

Coordinator calculation pending independent review. Keep the true prime setup and original charged hinge of R261. This note uses the terminal freeze of [the R262 draft](round-262-outgoing-velocity-freeze.md), with one explicit choice of the full-space reflection completion.

Write \(P_\pm=(I-J\pm K)/2\). Set \(Q_-=K-J=I-2(P_-+J)\). Use terminal binary signs off the mark and assign minus at the mark, so \(D=I-2Z\), where \(Z\) is the coordinate projection onto all assigned terminal-negative sites including the mark. Let \(U=Q_-D\) and \(B=(I+U)/2\). The normalized hinge \(v=g/H\) is in \(\operatorname{ran}Z\). With \(Q_-\) in the freeze the mean term in (2) of the starting draft changes to \(+\tfrac12 JD\delta_t\). The marked term, Abel defect and actual orbit are unchanged.

For the angular projector \(\mathsf P_\omega\) of \(U\), one has
\[
 (I-U)^*(I-U)=4\mathcal L,\qquad \mathcal L=(Z-P_--J)^2.
\]
Indeed \(I-U=Q_-(Q_--D)\), and \(Q_--D=2(Z-P_--J)\). The square of the difference of two orthogonal projections commutes with each. On \(\operatorname{ran}Z\), \(\mathcal L\) is exactly the compression \(C=ZP_+Z\). This follows by expanding \((Z-R)^2\) with \(R=P_-+J\). Thus for \(u\in\operatorname{ran}Z\),
\[
 \mathsf P_\omega u=\mathbf1_{[0,\sin^2(\omega/2)]}(C)u .
 \tag{1}
\]
In particular the slow receiver can be probed with a real positive contraction on the actual terminal negative spatial set. Formula (1) concerns spectral projectors, which need not have entrywise nonnegative kernels.

Put \(A=(\phi_b^0-x_b)/2\). It is pointwise nonnegative, belongs to \(\operatorname{ran}Z\) and \(A\ge g\). The marked activation stays in \(A\) because the mark was assigned minus in the completed operator. The exact sector identity \(\delta_b=P_+A-P_-A_{+,b}^0\) gives \(\|P_+ A\|\le\|\delta_b\|\), while \(\|A\|^2\le E_b+2\) follows from the sum of the squared activations. Therefore
\[
 \|(I-\mathsf P_\omega)A\|
 \le \frac{\|P_+A\|}{\sin(\omega/2)},\qquad
 \|\mathsf P_\omega v\|
 \ge \frac{\big[H-\|\delta_b\|/\sin(\omega/2)\big]_+}{\sqrt{E_b+2}},
 \tag{2}
\]
for \(0<\omega\le\pi\) and \(H>0\). The first estimate applies the positive form of \(C\) to the high-angle part. The second uses \(\langle A,v\rangle\ge H\) and \(\|v\|=1\). The choice \(Q_-=K-J\) omits the activation's constant mass from \(\|P_+A\|\) in (2). With \(Q_+=K+J\), the corresponding compressed positive projection is \(P_++J\), which adds that mass to the bound.

With \(\|\delta_b\|\ll T^{-1/4}\) and \(H\ge cT^{1/4}\), a fixed sufficiently large \(A_0(c)\) and \(\omega=A_0(c)/\sqrt T\) give
\[
 \|\mathsf P_\omega v\|\ge \frac{H}{2\sqrt{E_b+2}} .
\]
In the critical branch \(E_b=O(\sqrt T)\) this is a positive lower bound. Across \(E_b\le8T\), the displayed normalized height is retained. Conversely an upper \(o(T^{1/4}/\sqrt{E_b+2})\) for \(\|\mathsf P_\omega v\|\) at \(\omega\asymp\sqrt{\log T/T}\), with the original \(v\), would prove the charged first tail, by (2). These are scale-specific necessary and sufficient tests, without a proved prime bound on the restricted projector.

For an exact zero mode \(w\in\operatorname{ran}Z\cap\ker P_+\), the signed velocity is reduced further. Let \(\mu=\langle j,A\rangle=\langle j,A_{+,b}^0\rangle\) with \(j=\mathbf1/\sqrt n\), and \(a_0=A_{+,b}^0(0)\). Then
\[
 \langle\delta_b,w\rangle=-a_0 w(0)+\mu\langle j,w\rangle .
 \tag{3}
\]
This is because \(P_-=I-J-P_+\) and \(A_{+,b}^0\) vanishes on the negative bulk. For the genuine low-angle projected \(v\), the same formula has the additional exact term \(\langle P_+(\phi_b^0),\mathsf P_\omega v\rangle\) and evaluates the mark and mean on \(\mathsf P_\omega v\). The projected vector can change sign and acquire a marked entry. Accordingly (3) does not give a one-sided velocity estimate, even when the true terminal originally vanishes at the mark. The full original debit and, when used, the signed drift substitution stay in the comparison.

## One frozen operator for both the outgoing and mean velocities

These identities work with either sign on the constant direction and either completed marked sign. Put \(Q_\sigma=K+\sigma J\), \(\sigma=\pm1\), \(U=Q_\sigma D\), \(B=(I+U)/2\), and \(R_0=\tfrac12[K(M_b-D)-\sigma JD]\). With \(r_t\) from the starting draft, let \(Y_t=Kr_t+R_0(x_t-x_b)\), so \(Y_b=0\). The rank corrections in the velocity recurrence are differences of their own primitive. It follows that \(\delta_{t+1}=B\delta_t+Y_{t+1}-Y_t\). For \(s=b-L\), set
\[
 \xi_s=\delta_s-Y_s,\quad
 \Sigma_s=\sum_{t=s}^{b-1}B^{b-1-t}Y_t,\quad
 S_L(B)=\sum_{j=0}^{L-1}B^j .
\]
Then the exact joint formulas are
\[
 \delta_b=B^L\xi_s+(B-I)\Sigma_s,\qquad
 x_b-x_s=S_L(B)\xi_s+\Sigma_s.
 \tag{4}
\]
For the first equation apply the recurrence to \(\delta_t-Y_t\) and use \(Y_b=0\). For the second sum that recurrence in time. The factors \((B-I)\sum_{j=0}^{h-1}B^j=B^h-I\) cancel all but the displayed propagated primitive after \(\sum Y_t\) is restored. Thus its contribution to the signed drift error is precisely \((I-L(B-I))\Sigma_s\), with the endpoint source term \(-[S_L(B)-LB^L]Y_s\) also retained.

Consider only the homogeneous contribution with input \(\delta_s\), keeping the entire contributions of \(Y_s,\Sigma_s\) signed. On \(|\alpha|>\omega\) the geometric-series bound gives
\[
 \|S_L(B)(I-\mathsf P_\omega)\|\le 2/\sin(\omega/2),
 \qquad
 \|LB^L(I-\mathsf P_\omega)\|\le L e^{-L\omega^2/8}.
\]
For the whole original charged window \(s=l,\ L=d-1\), take \(\omega=T^{-3/8}\log(2+T)\) for large \(T\). The early speed \(\|\delta_l\|\ll T^{-1/8}\) implies that the high-angle homogeneous contribution to the drift error paired with \(v\) is \(O(T^{1/4}/\log(2+T))\). The high-angle homogeneous contribution to the outgoing comparison at the same multiplied scale is no larger. On a late block with \(s\asymp T\), \(L\asymp T\), one can take \(\omega\asymp\sqrt{\log T/T}\), with a large fixed constant, and get \(O(T^{1/4}/\sqrt{\log T})\) from the two bounds. These dimension-free estimates do not bound either propagated primitive. The late-block estimate also does not pay the signed contribution outside that block.

## A fixed-moment sufficient test for the critical branch

For the negative-constant completion of (1), set \(R=I_Z-C\) on \(\operatorname{ran}Z\). It is a positive self-adjoint contraction in the quadratic form sense. For an integer \(q\ge1\), spectral calculus and \(1-(1-\lambda)^q\le\min(1,q\lambda)\le\sqrt{q\lambda}\) for \(\lambda\in[0,1]\) give
\[
 \|(I_Z-R^q)A\|\le \sqrt q\,\|P_+ A\|
       \le \sqrt q\,\|\delta_b\|.
\]
In particular
\[
 H\le \sqrt{E_b+2}\,
       \langle v,R^{2q}v\rangle^{1/2}
       +\sqrt q\,\|\delta_b\|.
 \tag{5}
\]
This uses the genuine terminal activation and hinge with their exact debit. It uses neither a no-visit condition nor an outgoing velocity replacement.

On any critical branch \(E_b=O(\sqrt T)\), a sufficient prime test is
\[
 \lim_{q\to\infty}\ 
 \limsup_{\substack{p\to\infty\\p\equiv1\ (4)}}
        \langle v,R^{2q}v\rangle=0
 \tag{6}
\]
along that branch. The inner limit is at fixed \(q\), so the error in (5) divided by \(T^{1/4}\) tends to zero before increasing \(q\). Equivalently one can work with the spectral mass of \(C\) near zero; (6) excludes mass concentrating at zero in the spectral measures of the actual \(v\). This can be tested with powers of \(R=(I_Z-K_{ZZ}+J_{ZZ})/2\), where every restricted site is drawn from the same true terminal sign set. In the growing-energy branch a stronger bound \(\langle v,R^{2q}v\rangle=o(T^{1/2}/(E_b+2))\) for some \(q=o(T)\) suffices. Neither the angular cut on the outgoing homogeneous term nor a fixed finite collection of moment evaluations supplies (6). The unresolved arithmetic problem is a return bound with the actual terminal mask, including correlations of that mask with \(K\) and \(v\).

## Exact joint coefficient of the root and mean streams

For the general completion \(Q_\sigma\) above, let \(d_0=D(0)\) and \(\zeta_t=(M_b(0)-d_0)\delta_t(0)/2\). Since \(Ue_0=d_0 Q_\sigma e_0\), \(k=d_0 Ue_0-\sigma j/\sqrt n\). Substituting this exact identity in the two scalar forcing streams yields
\[
 f_t=d_0\zeta_t Ue_0-\frac{\sigma}{2}\langle j,M_b\delta_t\rangle j .
 \tag{7}
\]
Thus the combined mean coefficient uses the genuine terminal tangent slope, rather than the completed binary root. Since \(U=2B-I\), \(\langle B^h U e_0,v\rangle=2\langle B^{h+1}e_0,v\rangle-\langle B^h e_0,v\rangle\). The two terms of (7) still need a signed quantitative comparison on the actual prime.

For \(Q_+=K+J,\ d_0=+1\), an exact fixed mode \(w=P_0v\) lies in \(\operatorname{ran}P_-\) and on the assigned negative bulk sites. Then \(w_0=0\) and \(\langle j,w\rangle=0\), so the separate root and mean streams vanish identically on that mode. The genuine incoming velocity gives \(\langle\delta_s,w\rangle=-\langle A_{+,s}^0,w\rangle=-\langle r_s,w\rangle=\langle Kr_s,w\rangle\). This cancels the initial activity term in the frozen formula exactly. Neither this calculation nor (7) gives a sign at a nonzero modal angle.
