# A resolvent correction on the exterior with small endpoint changes

Post-dispatch calculation pending independent review. Use the exact R276 (11) test at fixed \(M\), the full endpoints \(U=A_b-A_a\), the genuine \(k=Q_-y\), and \(S=\operatorname{supp}v\). Keep the original \(V\), \(B_{\rm th}\) and the shallow return against the original \(y\). The R277 full-endpoint identity gives \(\|Q_-\Omega-U\|=O(1+T^{1/16})\), and the nested masks give \(\|y\|+\|k\|=O(G_2)\), \(G_2=\log(2+G)\).

## Correction at arbitrary cardinality

For any \(D\subset S^c\), let \(P_D\) be the diagonal coordinate restriction followed by zero extension, and let \(C=Q_-P_DQ_-\) act on \(\operatorname{ran}Q_-\). For \(\lambda>0\), set
\[
 k_\lambda=\lambda(C+\lambda I)^{-1}k,\qquad z=(C+\lambda I)^{-1}k.
\]
Both vectors lie in the actual negative sector, so the constant mode is zero. The removed field is the exact \(k-k_\lambda=Q_-P_Dz\). Spectral calculus for \(C\) gives
\[
 \|P_D k_\lambda\|\le \tfrac12\sqrt\lambda\,\|k\|,\qquad
 \|P_D z\|\le \tfrac{1}{2\sqrt\lambda}\|k\|.
\]
Indeed the relevant norm squares use the multipliers \(s\lambda^2/(s+\lambda)^2\) and \(s/(s+\lambda)^2\). Therefore the signed whole-score correction is
\[
 -\langle\Omega,k-k_\lambda\rangle
 =-\langle P_D Q_-\Omega,P_D z\rangle,\qquad
 |\langle\Omega,k-k_\lambda\rangle|
 \ll \lambda^{-1/2}G_2\big(\|P_D U\|+1+T^{1/16}\big).                \tag{1}
\]
This uses the complete warm overlap. The restriction of \(Q_-P_Dz\) to the hinge is part of the correction. The exact site allocation in R276 has already combined into the single original \(-V\), which stays in the new score.

## The entire low-change exterior

Take \(\lambda=G_2^{-6}\) and \(D=\{i\notin S:|U_i|\le T^{-1}G_2^{-15}\}\). The R275 prefix averaging estimate with \(q\asymp aG_2^{-10}\), together with the terminal first-norm bound, gives \(\|P_D U\|=O(T^{1/4}G_2^{-5})\). Thus
\[
 \mathcal W_M=-\langle\Omega,k_\lambda\rangle
                 -V-B_{\rm th}+\langle u_0,y\rangle
                 +O_{\eta,M}(T^{1/4}/G_2),\qquad
 \|P_D k_\lambda\|=O(G_2^{-2}).                                     \tag{2}
\]
The complement satisfies \(|D^c|=O_\eta(T^{5/2}G_2^{30})=o(n)\) by the squared norm of \(U\) and the hinge support bound. The modified negative-sector row is consequently concentrated on the original hinge and the exterior with changes above the lower cutoff. This works on the full low-change set, regardless of its size. The R277 bound on large changes was proved against the original \(k\); using it against \(k_\lambda\) would require another estimate.

The exact energy identity
\[
 \|k_\lambda\|^2+\lambda^{-1}\|P_D k_\lambda\|^2
       =\langle y,k_\lambda\rangle
\]
gives one sufficient use of the new restriction. If \(\|P_{D^c}y\|=o(1)\) on the original class at fixed \(M\), then \(\|k_\lambda\|=o(1)\): the other contribution to \(\langle y,k_\lambda\rangle\) costs \(O(G_2^{-1})\) by (2). As \(\|Q_-\Omega\|=O(T^{1/4})\), this would settle the corresponding signed test. This additional condition on the actual donor field is open. The identity (2) imposes no new mass premise.

## Finite spot checks

An in-memory extension of the frozen [R277 interval replay](../../research/paley-277-signed-warm-transport-check.py) selected the half of the exterior with the smallest endpoint changes at \(p=13,53,97,181\), at the archived nonempty-hinge parameter values. It used \(\lambda=1/8\), the genuine principal compression of \(Q_-\), and the identity \(k_\lambda=k-Q_-E_D(C_D+\lambda I_D)^{-1}E_D^*k\). The check enclosed the energy identity, the signed warm correction and both spectral norm bounds. The \(p=53,97,181\) leakage squares had midpoints \(0.00312731,0.00328147,0.00444533\), and the corresponding original score minus corrected score had midpoints \(0.03933332,0.01993902,0.03582275\). At \(p=13\) both were enclosed near zero. These controls test the exact finite correction at a fixed shift.
