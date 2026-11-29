# The two exterior directions that can make the Gram matrix large

Post-dispatch calculation pending independent review. Retain the five physical columns \(V=[j,y,q,a_1,a_2]\), \(a_1=L_0Qy\), \(a_2=L_0Qq\), and their Gram matrix \(\mathscr H=\operatorname{Im}(V^\mathsf T R_0 V)\) from the [R266 starting calculation](round-266-gram-resonant-weights.md). This note concerns their exterior weights only. The exact middle inverse and original charged comparison stay in place.

Write \(P_N\) for the negative coordinate block of \(D_b\), \(P_B=I-P_N\) for its positive block, and \(\mathcal Q_\pm=(I\pm Q)/2\). The binary pencil restricts to \(4P_N\mathcal Q_+P_N\) on \(N\) and to \(-4P_B\mathcal Q_-P_B\) on \(B\). The last two physical columns satisfy
\[
 P_N a_i=2P_N\mathcal Q_+ b_i,\qquad
 P_B a_i=2P_B\mathcal Q_- b_i,\qquad b_1=y,\quad b_2=q,
\]
since \(L_0Q=I-D_bQ\). The first three columns on \(N\) are multiples of \(P_Nj=P_N\mathcal Q_+j\). On \(B\) they are respectively \(j_B\), \((1-c)j_B\), and \(e_0-j_B/\sqrt n\), where \(j_B=P_Bj\). Thus the only unfactored plus-block inputs are \(j_B,e_0\), with coefficient map on the five columns
\[
 \mathcal R=\begin{pmatrix}1&1-c&-1/\sqrt n&0&0\\0&0&1&0&0\end{pmatrix}.
 \tag{1}
\]

In either sign block let \(B_s\ge0\) be one quarter of the absolute pencil there. A supported vector of the form \(P_s\mathcal Q_{\pm} b\), with the appropriate projection from above, can be written \(B_s^{1/2}b'\) with \(\|b'\|\le\|b\|\) by polar decomposition. Its imaginary-resolvent quadratic form is at most a constant times \(\|b\|^2\), because
\(\rho\lambda/(16\lambda^2+\rho^2)\le1/8\) for \(\lambda\ge0\). By (1), any coefficient \(x\in\ker\mathcal R\) has that form with bounded inputs in both blocks, hence
\[
 x^\mathsf T\mathscr H x\ll\|x\|^2\quad(x\in\ker\mathcal R).
 \tag{2}
\]
In particular at most two Gram eigenvalues can exceed an absolute constant. No comparison of the true and binary spectral projectors is needed for (2).

There is a converse sufficient condition for both directions to be removed by the R266 exterior cutoff. Let \(Z_B^0\) denote the binary zero-eigenvalue projector on \(B\) (extended by zero elsewhere). Then
\[
 Z_B^0V=[\,Z_B^0j,\ Z_B^0e_0\,]\mathcal R,\qquad
 \mathscr H\succeq \rho^{-1}\mathcal R^\mathsf T
       \operatorname{Gram}(Z_B^0j,Z_B^0e_0)\mathcal R .
 \tag{3}
\]
The least eigenvalue of \(\mathcal R\mathcal R^\mathsf T\) is bounded below by an absolute constant. If \(\operatorname{Gram}(Z_B^0j,Z_B^0e_0)\) has two eigenvalues \(\gg\rho\gamma\), then at least two eigenvalues of \(\mathscr H\) exceed the cutoff \(\gamma\), and by (2) exactly two do for large \(T\). In the critical branch \(\rho\gamma=T^{-1/2}\). This gives a concrete binary fixed-space test that would leave at most three exterior directions. It still would not give the sign of their interaction through the actual inverse.

The binary constant/mark Gram lower bound is a proposed condition, not an established prime estimate. Even when it holds, the two high exterior directions may participate internally through the middle inverse. A proof of a further reduction must pay that induced interaction at the full original debit, signed velocity replacement, and matching activity.
