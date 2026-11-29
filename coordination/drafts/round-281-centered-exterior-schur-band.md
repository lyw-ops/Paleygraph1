# Moving the positive Schur band to the centered exterior row

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. Use the full original physical class, sets \(E,C,L\), paired cut adjoint \(z_E\), Schur complement \(B_E\), and original signed ledger of [R280 (A)–(C)](../../research/gpt-signed-common-mask-payment-280.md). Here \(M\) is sufficiently large and fixed through the limit along qualifying genuine primes. Keep the exact signed time correction, all original match coefficients, every original debit, the shallow return and the finite compensation through \(H\).

On the full counting space let \(A=I+K\) and \(j=\mathbf 1/\sqrt n\). For \(h\) supported on \(E\), use the minimizing Schur completion \(\iota h=(h,-A_{CC}^{-1}A_{CE}h,0_L)\). Then write
\[
 A\iota h=(B_Eh,0_C,N h),\qquad
 N=A_{LE}-A_{LC}A_{CC}^{-1}A_{CE},\qquad \xi=\iota^*j.
\]
Empty \(C\) makes the high-block terms zero. The following identities hold before taking limits.
\[
 N^*N=2B_E-B_E^2-\xi\xi^*,\qquad N^*j_L=\xi-B_Ej_E.             \tag{1}
\]
Indeed \(A^2=2A-jj^*\), \(Aj=j\), and \(\iota^*A\iota=B_E\). Therefore the exterior vectors \(Ne_\nu/\sqrt{\lambda_\nu(2-\lambda_\nu)}\) for orthonormal even Schur modes with \(0<\lambda_\nu<2\) have Gram equal to the identity minus the rank-one term with coefficients \(\langle \xi,e_\nu\rangle/\sqrt{\lambda_\nu(2-\lambda_\nu)}\). Their squared pairings with any one exterior row sum to at most the squared norm of that row. Modes of eigenvalue zero have both \(Ne_\nu=0\) and \(\langle\xi,e_\nu\rangle=0\).

Set \(u=T^{-2/3}\), \(\Lambda=M^{-1/2}\), \(Q_{\le u}=\mathbf1_{[0,u]}(B_E)\) and \(Q_{\rm band}=\mathbf1_{(u,\Lambda]}(B_E)\) on the even subspace. These intervals partition the original spectral interval for sufficiently large primes at fixed \(M\). In the band let \(B_E^{-1}Q_{\rm band}\) invert only the positive eigenvalues it retains. For \(\mu=\langle j,U\rangle\) put \(U^\circ=U-\mu j\). The proposed signed comparison is
\[
 \begin{split}
 \mathcal T_M={}&-\langle D_E,Q_{\le u}z_E\rangle
  +\langle U_L^\circ,N B_E^{-1}Q_{\rm band}z_E\rangle\\
 &-\sum_{i\in S}v_i(\rho_i-d_i^*)+\langle u_0,y\rangle .
 \end{split}                                                       \tag{2}
\]
At each fixed \(M\), this differs from \(R_M^{\rm spec}\) in R280 by \(o_{\eta,M}(T^{1/4})\). Thus the original iterated positive-part test is equivalent after the same normalization by \((1-c_M)T^{1/4}\). The part of the low spectrum above \(u\) now uses the actual exterior row. On the exterior the two uncentered pieces are the rejected time set and the retained time set below the lower height. Its centering is exact and may affect the amplified pairing. The part at and below \(u\) still uses its original signed inner product. By (1), its Schur completions have exterior leakage and constant overlap bounded by \(\sqrt{2u}\) per unit norm on \(E\). A signed estimate on the sum of the two terms with the original debit remains open.

## Justification of the signed transfer

Use \(U=A_b-A_a\) and the true endpoint identity from [R278 (2)](../../research/gpt-signed-endpoint-shallow-hinge-278.md). Since \(Aj=j\), its centered version is
\[
 A U^\circ=2Q_+(\delta_b-\delta_a),\qquad
 \|A^{1/2}U^\circ\|=O(T^{-1/8}).
\]
For \(w=B_E^{-1}Q_{\rm band}z_E\), pair this version with \(\iota w\) and use \(A\iota w=(B_Ew,0,Nw)\). This gives
\[
 -\langle U^\circ_E,Q_{\rm band}z_E\rangle
   =\langle U^\circ_L,Nw\rangle-\langle A^{1/2}U^\circ,A^{1/2}\iota w\rangle .
\]
The cost of the last term is \(O(T^{-1/8}u^{-1/2}\|z_E\|)=O_\eta(T^{5/24})\) because \(\|A^{1/2}\iota w\|^2=\langle w,B_E w\rangle\), and the cut adjoint has bounded counting norm by R280 (B). The same comparison works for any \(u\to0\) with \(uT^{3/4}\to\infty\), for instance \(T^{-3/4}G^2\). On \(E\), \(\|D_E-U_E\|=o_{\eta,M}(T^{1/4})\) by the original exterior identity and warm timed estimate on the shallow hinge. Also \(\|\mu j_E\|=O_{\eta,M}(T^{-3/16})\) by \(\mu=O(1+T^{1/16})\) and the count of \(E\). Pairing both with the orthogonal band projection times \(z_E\) costs \(o_{\eta,M}(T^{1/4})\). This proves the comparison. The identity \(N^*j_L=\xi-B_E j_E\) keeps the exterior centering visible if one uses the two exterior pieces separately.

## Finite checks

An in-memory replay used the exact R279 constructor and the R280 sender partition at \(M=2,4\). On 12 finite cases with all three sets nonempty through \(p=389\), 1024-bit Arb arithmetic verified entry by entry both identities in (1), and verified the signed transfer against a shifted Schur solve with the actual masked adjoint \(m_0Kv\). A separate binary64 eigensolve checked the signed decomposition for the illustrative interval \((0.03,M^{-1/2}]\) on the same physical fields. At \(p=97,M=2\), six modes entered this finite interval. The centered inner contribution, exterior contribution and centered endpoint-speed pairing were approximately \(0.10624750,-0.00907760,-0.11532509\), with the speed pairing subtracted. These are finite identities and diagnostic magnitudes. The asserted asymptotic price uses the actual speed bound and the analytic cutoff \(u=T^{-2/3}\).
