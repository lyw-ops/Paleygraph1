# Removing large Gram directions from the actual signed inner correction

Unreviewed starting calculation for R266. Keep the genuine prime inputs and every term in the [R265 signed comparison](../checkpoints/round-265.md). Use its actual smooth annular score \(\mathcal A_c\), exact mean \(\mathcal M=m\mu\langle h,L_\rho Pv\rangle\), matching complementary activity \(\mathcal Y\), debit \(Z\), and signed speed error \(E_v\). At critical energy use \(G=\log(2+T)\), \(\rho=T^{-2}G^{-2}\). Nothing here substitutes a binary projector for the true signed correction or changes a charged receiver.

## Fixed physical columns and a positive Gram matrix

Let \(j=\mathbf1/\sqrt n\), \(Q=K+J\), \(D_b\) the positive-root binary terminal diagonal, \(L_0=Q-D_b\), \(q=Pe_0\), \(y=PD_bj\), \(c=\langle j,D_bj\rangle\), \(\ell=1-M_b(0)\). Set
\[
 V=[\,j,y,q,L_0Qy,L_0Qq\,],\quad V_3=[\,j,y,q\,],\quad
 W=\begin{pmatrix}c-1&1&0\\1&0&0\\0&0&\ell\end{pmatrix}.
\]
Then \(E=(K-PM_bP)-L_0=V_3WV_3^\mathsf T\). The true first factor \(K-PM_bP\) annihilates \(j\), so its quadratic pencil is \((L_0+E)Q(L_0+E)\). The binary pencil is \(L_0QL_0\). Since \(L_0Qj=(1-c)j-y\), the difference is \(V\Gamma_0V^\mathsf T\), where
\[
 B_0=\binom{I_3}{0_{2\times3}},\quad
 B_1=\begin{pmatrix}1-c&0&0\\-1&0&0\\0&0&0\\0&1&0\\0&0&1\end{pmatrix},\quad
 \Gamma_0=B_0WB_1^\mathsf T+B_1WB_0^\mathsf T
               +B_0W(V_3^\mathsf T Q V_3)WB_0^\mathsf T .
\]
These are the explicit bounded columns and symmetric coefficients of the pending R265 five-column note, following directly by expanding the quadratic product. They do not require a well-conditioned orthonormal basis of their span.

Put \(R_0=(\Lambda_0-i\rho I)^{-1}\), \(\mathscr H=\operatorname{Im}(V^\mathsf T R_0 V)\), and work on the support \(S_{\mathscr H}\) of this real positive semidefinite Gram matrix. Its kernel is \(\ker V\), since \(\mathscr H=\rho V^\mathsf T R_0^*R_0 V\). On that support let
\[
 U=\sqrt\rho\,R_0V\mathscr H^{-1/2},\quad
 \Theta=\mathscr H^{-1/2}\operatorname{Re}(V^\mathsf T R_0V)\mathscr H^{-1/2},\quad
 \Gamma=\mathscr H^{1/2}\Gamma_0\mathscr H^{1/2}.
\]
Define \(J_\Gamma\) to be the orthogonal projector onto \(\operatorname{ran}\Gamma\), and define
\[
 \mathcal K=J_\Gamma
    \big(\Gamma_{\rm ran}^{-1}+J_\Gamma\Theta J_\Gamma+iI_{\rm ran}\big)^{-1}
 J_\Gamma
\]
on \(S_{\mathscr H}\), zero at rank zero. Then \(U^*U=I_{S_{\mathscr H}}\), \(\|\mathcal K\|\le1\), and Woodbury gives exactly
\[
 \rho\big[(\Lambda-i\rho I)^{-1}-R_0\big]=-U\mathcal K U^\mathsf T .
 \tag{1}
\]
For example, after compressing to \(S_{\mathscr H}\) the coefficient is \(\Gamma[I+(\Theta+iI)\Gamma]^{-1}\). Restricting its inverse expression to \(\operatorname{ran}\Gamma\) verifies the formula even when \(\Gamma_0\) or the five columns are singular. The complex exterior pairings use ordinary transpose. Both \(\mathscr H\) and the real inverse normalization are used, with no assertion that their spectral projectors commute.

## The high Gram directions have small external weights

Write \(P_N\) for the binary negative coordinate block and \(\mathcal Q=(Q+I)/2\). Each of the five columns \(v_i\) of \(V\) has \(P_N v_i=P_N\mathcal Q b_i\) for a bounded-norm \(b_i\). This uses the bounded combinations of \(j,D_bj,e_0,D_bQD_bj,D_bk\), and on \(N\),
\[
 P_ND_bQD_bj=-2P_N\mathcal Q D_bj-P_Nj,\qquad
 P_ND_bk=-2P_N\mathcal Q e_0+P_N j/\sqrt n.
\]
The block pencil there is \(4P_N\mathcal Q P_N\). The bound of its positive spectral form against its resolvent gives
\[
 \|V^\mathsf T R_0v\|\ll\rho^{-1/2}\|v\|.
\]
Here the actual uncentered hinge \(v\) is supported in \(N\) and excludes the marked root. For the left test put \(h'=h-(1-c_M)j=-2P_N j-\ell e_0/\sqrt n\), where \(c_M=\langle j,M_bj\rangle\). The negative term has the same block bound, and the marked term costs \(O((\sqrt n\rho)^{-1})\), so that \(\|V^\mathsf T R_0h'\|\ll\rho^{-1/2}\) at the audited critical radius. This proof uses the specified five columns. It does not deduce the same estimate for an arbitrary normalized basis of their span.

Let \(J_{\rm lo}=\mathbf1_{(0,\gamma]}(\mathscr H)\) and \(\gamma=T^{3/2}G^2\). Then both high Gram components, \((I-J_{\rm lo})U^\mathsf T v\) and \((I-J_{\rm lo})U^\mathsf T h'\), have norm \(O(\gamma^{-1/2})\) on \(S_{\mathscr H}\). As \(\mathcal K\) is a contraction, they can be removed on the two exterior tests alone at multiplied cost \(O(m\mu/\sqrt\gamma)=O(T^{1/4}/G)\). Since \(\Lambda j=0\), the true inner mean satisfies
\[
 \mathcal M
 =m\mu(1-c_M)\langle j,v\rangle
   -m\mu\,\mathrm{Im}\big[(J_{\rm lo}U^\mathsf T h')^\mathsf T
                     \mathcal K(J_{\rm lo}U^\mathsf T v)\big]
   +O(T^{1/4}/G).
 \tag{2}
\]
The unperturbed binary \(h'\)-pair costs \(O(m\mu\sqrt\rho)\) by its negative-block form and its separate marked position. The explicit constant part in (2) is kept, and can have decision-scale size. One may also apply the R265 cutoff to the large eigenvalues of the actual normalized real inverse operator inside \(\mathcal K\), at the same scale. Formula (2) does not justify inverting a smaller block after the exterior projection: intermediate mixing remains in \(\mathcal K\).

Across the higher-energy branch use its own \(\rho=T^{-5/2}G^{-2}\) and \(\gamma=T^{3/2}G^4\). Then \(n\rho\to\infty\) still controls the marked exterior, and the audited \(\mu=O(G)\) yields the same multiplied \(O(T^{1/4}/G)\) Gram price. This does not pay activity or the retained response in that branch.

Replace \(\mathcal M\) by (2) only in the joint comparison with \(\mathcal A_c+\mathcal Y-Z-E_v\). The smooth activity keeps its original complementary weight. An independent test can seek actual prime control of the simultaneous retained weights, or a precise obstruction to a proposed additional deletion. These exterior deletions do not give the signed prime comparison or change the original target.
