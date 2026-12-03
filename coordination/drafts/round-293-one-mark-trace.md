# A single actual marked trace for the signed bank

Use the genuine R292 decision class, retained signed state tests and original pooled marked work. The qualifying-prime limit is taken before the outer \(M\)-limit. This calculation changes the representation of the bank and awaits independent review. [R292 independent audit](../../research/gpt-independent-audit-292.md) · [R293 signed comparison](../../research/gpt-signed-cross-order-chord-transfer-293.md)

## Remove just the direct marked direction from the bank adjoint

Write \(q_0=Ke_0\) in this note, the real kernel column of the physical mark, and \(a_q=\|q_0\|^2=1-1/n\). Let \(Q\) be the orthogonal projection onto \(q_0\) and \(P=I-Q\). The bank tests \(b_j\) of R292 have exact-order support in a union of rank \(\le k\sqrt T\), with \(\sum_j\|b_j\|=O_M(1)\). The counting-orthonormal Fourier coefficients of \(q_0\) are the genuine Paley signs divided by \(\sqrt n\), so
\[
 \sum_j\|Qb_j\|\ll_M\sqrt{k\sqrt T/n}.
\]
Since \(\sup_{j\le b}\|x_j\|\le\sqrt{2b}\), replacing \(b_j\) by \(Pb_j\) in \(B_{\mathcal H}\) costs \(O_M(\sqrt k\,T^{-3/4})\). The new projection has a large range. Direct mark suppression comes from its null direction, \(P Ke_0=0\), rather than a bound on that rank.

Keep the original physical chord \(L_s=(I+KD_s)/2\) and let
\[
 \lambda_b=Pb_b,\qquad \lambda_s=Pb_s+PL_s^*\lambda_{s+1},\qquad
 h_s=Q L_s^*\lambda_{s+1}=\tfrac12 Q D_s K\lambda_{s+1}.
\]
The last identity follows from \(Q\lambda_{s+1}=0\) and does not require \(P\) to commute with \(K\). Projected midpoint dissipation and superposition of the tests give \(\sum_s\|h_s\|^2=O_M(1)\) and \(\sum_s\|\sqrt{1-D_s^2}K\lambda_{s+1}\|^2=O_M(1)\). The true bulk affine work is \(O_M(1)\) by the R289 bulk ratio. The direct common-mark drive pairs with \(\lambda_{s+1}\) to zero. Telescoping the actual state and restoring the small test projection gives
\[
 B_{\mathcal H}=\sum_{s<b} u_s r_s + O_M(1),\qquad
 u_s=(Kx_s)(0),\quad r_s=\langle q_0,h_s\rangle/a_q,\quad
 \sum_s r_s^2=O_M(1).                                                \tag{1}
\]
The coefficient \(r_s\) still uses the entire original physical chord and the signed tests in both endpoint windows. The state coefficient on its side is a single observed scalar.

## Track the true marked activation with subscale accumulated error

Write \(\chi_s=x_s(0)\), \(g_s=\sqrt{\chi_s^2+4}\), and \(\mu_s=j^*A_s\). The exact physical iteration and \(K^2=I-jj^*\) give
\[
 u_{s+1}=\tfrac12(u_s+g_s)-\mu_s/\sqrt n .                           \tag{2}
\]
The genuine global speed bound \(\|\delta_s\|=O((1+s)^{-1/4})\), where \(\delta_s=x_{s+1}-x_s\), and \(\|x_s\|\le\sqrt{2s}\) give \(\mu_s^2\le1+\|x_s\|\|\delta_s\|=O((1+s)^{1/4})\) by the exact cold energy identity. Also
\[
 |\chi_{s+1}|\le\tfrac12|\chi_s|+L_K\mu_s
\]
by the true kernel column bound and \(\|\phi^0(x_s)\|_1=2\sqrt n\,\mu_s\). Geometric summation gives \(\sup_{s\le b}|\chi_s|=O(T^{1/8})\).

Use the *same-orbit time secant* \(E_s\) between \(x_s\) and \(x_{s+1}\), so \(\delta_{s+1}=(I+KE_s)\delta_s/2\). This secant is only used to estimate the trace, and is distinct from the cold–warm chord in (1). At the mark the bounding derivative of the smooth cold activation gives \(1-E_s(0,0)^2\gg T^{-1/4}\) uniformly for \(s<b\). Forward midpoint dissipation gives
\[
 \|\delta_s\|^2-\|\delta_{s+1}\|^2
 \ge\tfrac12\|\sqrt{1-E_s^2}\,\delta_s\|^2,
 \qquad \sum_{s<b}|\chi_{s+1}-\chi_s|^2=O(T^{1/4}),                 \tag{3}
\]
using \(\|\delta_0\|=\|q_0\|\le1\). The activation \(g\) is 1-Lipschitz in \(\chi\), so its increments satisfy the same bound. The mean forcing satisfies \(\sum_{s<b}\mu_s^2\le b\) by the exact cold energy identity summed from the zero start. Subtract \(g_{s+1}\) from (2) and solve the stable scalar recursion for \(u_s-g_s\). The kernel \((2^{-j})_{j\ge0}\) has bounded \(\ell^1\) norm and the initial error is \(-2\). Thus
\[
 \left(\sum_{s<b}|u_s-g_s|^2\right)^{1/2}
   \ll 1+\left(\sum_{s<b}|g_{s+1}-g_s|^2\right)^{1/2}
          +\sqrt{b/n}=O(T^{1/8}).                                   \tag{4}
\]

Apply (4) to the signed sequence \(r_s\) by Cauchy–Schwarz. With the original spatial and pooled marked terms, the joint statistic is therefore
\[
 S_\sharp[\tau]+D_{\rm sep}
 =e_J[\tau]+D_{\rm sep}+\sum_{s<b}\sqrt{x_s(0)^2+4}\,r_s
     +O_M(N_T/G+T^{1/8}+1).                                        \tag{5}
\]
This is a two-sided substitution. The direct mark is already included in the original pooled comparator, and the bank spends no part of its price. One can also first gather the bank tests at \(m\) using the common-time ledger, and apply (1)–(4) on the shortened interval. The remaining estimate is the signed work of the actual chord coupling \(r_s\) against the marked activation and the original pooled credit. Neither positivity of the activation nor its scalar recurrence determines that sign. [Common-time ledger](round-293-common-time-window-and-comparator.md) · [Cold speed](../../research/gpt-independent-audit-276.md)

## Finite replay

The 1024-bit Arb replay uses the nonzero enlarged R292 window at \(p=181\). At every step it verifies the direct mark vanishes for the reprojected adjoint, the rank-one expansion, (2), and the same-orbit marked dissipation bound at the available times. The original window is \(+0.000595971837\). Its test projection changes it by \(+0.001790173514\) in original-minus-projected orientation. The projected value is \(-0.001194201677\), exactly the actual scalar work \(-0.001007748112\) plus bulk \(-0.000186453565\). Replacing the scalar by the activation gives \(-0.001519021317\), with the finite error enclosed by the Cauchy–Schwarz bound. All equality residuals have outward absolute bounds below \(10^{-50}\). The sign change from projecting the tests on this widened finite control is accounted for and does not represent asymptotic payment. [Replay script](round-293-one-mark-trace-check.py)
