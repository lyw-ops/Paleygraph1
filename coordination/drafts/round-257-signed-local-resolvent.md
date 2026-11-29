# A signed transfer from each terminal piece to its actual exterior

Coordinator calculation for R257, awaiting independent review. It keeps the original prime D2 orbit, time window, threshold and full charge, including on the branch \(E_b/\sqrt T\to\infty\). Use \(P,K,P_+,k,S,v,q_t\) from R256, with \(q_t=A_{-,t}(0)\), and let \(M_t=\operatorname{diag}(z_t/\phi_t)\) on the actual warm row. For any terminal \(v'\) use its own adjoint, set \(h_t=K u_{t+1}\), and write \(\Delta_t=u_{t+1}-u_t\). The actual warm equation gives the exact identity
\[
 h_t=K M_t h_t+2K\Delta_t,\qquad \|h_t\|\le\|v'\|,\qquad
 \sum_{t\in I}\|\Delta_t\|^2\le\|v'\|^2.                     \tag{1}
\]
The plus signed bulk contribution at time \(t\) is \(q_t\langle (I+M_t)k,h_t\rangle_{\rm bulk}\), in the exact conventions of R255–R256.

## Eliminate each matching terminal support

Partition the actual receiver \(S\) into disjoint sets \(B_j\), each of size at most \(\rho n/\sqrt p\), where \(0<\rho\le1/2\), and put \(v^j=1_{B_j}v\). For each piece run (1) from its own terminal \(Pv^j\) at time \(b\), with all the same forward warm slopes and the same marked weights. A partition merely decomposes the original terminal input; in particular \(\sum_j\|v^j\|^2=\|v\|^2\le1\), and the signed prefix, threshold and full occupation may still be paired with the original \(v\).

Write \(B=B_j\), \(F=\{i\ne0\}\setminus B\), \(C_B=K_{BB}\). The Jacobi entry bound gives \(\|C_B\|\le\rho\). Define the true signed local response
\[
 g_{B,t}=(I-M_{t,B} C_B)^{-1}(I+M_{t,B})k_B .
\]
The interior summand on the adjoint for \(v^j\) satisfies the exact equality
\[
 \begin{split}
 q_t\langle (I+M_{t,B})k_B,h_{t,B}^{\,j}\rangle
 &= q_t\langle M_{t,F}K_{FB}g_{B,t},h_{t,F}^{\,j}\rangle\\
 &\quad+q_t\,M_t(0)\,h_t^{j}(0)\langle k_B,g_{B,t}\rangle
       +2q_t\langle g_{B,t},(K\Delta_t^j)_B\rangle .          \tag{2}
 \end{split}
\]
Indeed restrict (1) to \(B\), solve for \(h_{t,B}^j\), and transpose the inverse in the pairing. The middle term is the actual mark contribution. The sum of absolute errors from this and the increment in (2) is bounded by
\[
 O\left(T\|k_S\|^2+\sqrt T\|k_S\|\right)
   =O_\eta(E_b/T+\sqrt{E_b/T})=O_\eta(1).
\]
For the mark use \(\|g_{B,t}\|\le4\|k_B\|\), \(\sum_t q_t=O(T)\), and \(|h^j_t(0)|\le\|v^j\|\le1\). For the increment apply Cauchy in time using (1) and the actual \(\sum_tq_t^2=O(T)\), then \(\sum_j\|k_{B_j}\|\|v^j\|\le\|k_S\|\). The threshold bound gives \(\|k_S\|^2\ll_\eta E_b/T^2\) at all energies. These costs have no factor equal to the number of pieces.

By linearity one may apply (2) to the original whole signed plus bulk term one piece at a time. In the exact \(H\) comparison the new signed bulk source, up to the same subcritical errors as before, is
\[
 \mathcal X=\sum_j\sum_{t\in I} q_t
 \left\langle
   (I+M_{t,F_j})k_{F_j}+M_{t,F_j}K_{F_j B_j}g_{B_j,t},
   h_{t,F_j}^{\,j}\right\rangle .                            \tag{3}
\]
Thus \(H=-B_{\rm prefix}-D_{\rm threshold}-C_v-\mathcal X+o(T^{1/4})\). This retains all debit and keeps each correction tied to the exterior response of the same terminal piece. In (3), the exterior of a piece includes the other original receiver pieces. The displayed estimate does not discard their effects.

## A single signed correction suffices at every energy

The geometric inverse can be replaced by its leading term \((I+M_{t,B})k_B\). The extra absolute error over all pieces and times is \(O(\rho T\|k_S\|)=O_\eta(\rho\sqrt{E_b})\), using \(\|K_{FB}\|\le1\), \(\sum q_t=O(T)\), and the same sum of terminal norms weighted by \(\|k_B\|\). For example \(\rho=T^{-1/3}\) at large \(T\) allows pieces of order \(T^{7/6}\) and gives \(O_\eta(T^{1/6})\) error at unrestricted energy. The corrective exterior coefficient then has the explicit two-column form
\[
 M_{t}(i)\sum_{j\in B}K_{ij}(1+M_t(j))k_j\qquad(i\in F).
\]
Any proposed use of this formula must keep its sign with the first exterior term and with the original prefix and credits. It avoids imposing a separate projected norm on the activated mask inside \(B\).

For a larger support where \(C_B\) may have norm near one, one can alternatively use \(R_B=\sqrt{|M_{t,B}|}\) and \(D_B=\operatorname{sgn}(M_{t,B})\), with either sign at zero. The symmetric part of \(I-R_B C_B R_B D_B\) has no cross term between opposite slope signs. Its two diagonal blocks are \(I-R_+ K_{++}R_+\) and \(I+R_- K_{--}R_-\). If they both have lower bound \(gI\), then the inverse on the whole support costs at most \(g^{-1}\) for this matrix and \(1+g^{-1}\) for \(I-C_BM_{t,B}\) by the identity for \(I-AB\) and \(I-BA\). No lower bound on a soft slope is needed. This is a possible mechanism for avoiding many pieces. The prime lower bounds for these same-sign compressions have not been established here.

Together with the opposite-column control, (2)–(3) identify a signed arithmetic question distinct from completing all the projected masks: estimate the effective exterior column against the actual adjoint on each piece and sum with the exact debit. Neither an arbitrary exterior test vector nor a separate norm bound on the correction supplies that result. The original first tail remains open.
