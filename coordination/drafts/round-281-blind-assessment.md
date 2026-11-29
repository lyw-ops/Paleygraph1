**Verdict.** R281’s second Paley factor and signed displacement decomposition are exact for the physical even-bottom flux. The deletion estimates preserve the normalized test under the stated size conditions. Neither the quadratic obstruction nor the finite controls determine the sign against the actual receiver and its debit. The nonsparse signed excess for `cand:delayed-window-negative-tail` remains open.

**1. Exact paired score.** With \(A=I+K\), the relevant operator is the physical Schur complement
\[
B_E=A_{EE}-A_{EC}A_{CC}^{-1}A_{CE},\qquad
\Pi_M=\mathbf1_{[0,M^{-1/2}]}(B_E)
\]
on the even subspace of the actual time-retained middle block. Empty \(C\) contributes zero. The R280 bottom score is exactly
\[
R_M=-\langle\Pi_M D_E,z_E\rangle
       +\sum_{i\in S}v_i(d_i^*-\rho_i)+\langle u_0,y\rangle,
\qquad
z_j=\sum_{\substack{i\in S\\r_i s_j\le\ell/T}}
 K_{ij}v_i\bigl(m_0(j)-t_i\bigr).
\]
The allocations \(t_i,c_M,\rho_i\) come from the full original rows. The signed correction \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\) uses the actual rejected-time rectangle \(X\) and enters with a plus sign. The timed \(V=\sum_Sv_i\beta_i\) includes deep receivers. The shallow return enters once with its displayed plus sign.

Equality with the *unprojected* physical score is asymptotic. With \(\sigma_M=(1-c_M)T^{1/4}\) and \(h_p=H/T^{1/4}\), the finite compensation is
\[
(1-c_M)\mathcal J_M
=\mathcal R_M+L_D+E_{\rm cut}+\sum_Sv_it_ie_i+c_M(H-\mathcal J_M).
\]
The last term has either sign. Using the baseline’s two-sided error bounds gives \(\limsup_p|R_M/\sigma_M-h_p|\ll_\eta M^{-1/4}\). Throughout, the qualifying-prime limsup comes first at each sufficiently large fixed \(M\), with both energy constants fixed. Equality of the outer tests allows an error at fixed \(M\). R280 already pays the subfamily \(L_K(|E|+|C|)\le(1-\varepsilon)\sqrt n\) for each fixed \(\varepsilon>0\).

**2. Second factor and deletion.** For \(w=\Pi_MD_E\), set \(u_E=(I_E-B_E)^{-1}w\) on the bottom space, \(u_C=-A_{CC}^{-1}A_{CE}u_E\), and \(u_L=0\). Then \((Au)_E=B_Eu_E\), so \((Ku)_E=-w\) exactly, including spectral endpoint ties. The bound \(\|u\|\le\sqrt5(1-M^{-1/2})^{-1}\|D_E\|\) follows from \(\|A_{CC}^{-1}\|\le2\) and \(\|A_{CE}\|\le1\).

With \(G(a')=K\operatorname{diag}(a')K\), \(m=\mathbf1_E m_0\), \(b'=\mathbf1_E\), and \(z^u=m_0Kv-K(tv)\), the exact flux is
\[
-\langle w,z_E\rangle
=\langle u,G(m)v\rangle-\langle u,G(b')tv\rangle
  -\langle w,(z-z^u)_E\rangle
=\sum_d C_d+e_{\rm mean}+e_{\rm edge}.
\]
Both the edge correction and the two spatial means belong in the finite equality. Each vanishes after normalization in the fixed-\(M\) prime limit.

The centered diagonal estimate (5) is uniform in the displacement, including zero. Centering removes the constant Fourier mode, and the two shifted symbol factors have distinct roots at every remaining frequency. Summed Cauchy–Schwarz pays any \(o(n/|E|)\) classes for the unit receiver when \(E\ne\varnothing\). Using the stated fourth-moment input for the cold terminal factor gives the stronger hinge-weighted estimate
\[
\frac{h_p}{T^{1/4}}\sum_{d\in\Delta}|C_d|
\ll_{\eta,M}\frac{|\Delta|}{T^{3/4}}+
                 \sqrt{\frac{|\Delta|}{T^{3/4}}}.
\]
Thus **any** \(o(T^{3/4})\) classes, including the largest measured ones, may be deleted in the unweighted test on \(h_p\ge\varepsilon>0\). Across all hinges the same allowance gives the weighted identity (8), with value \((\limsup_M\limsup_p h_p)^2\). The all-hinge *unweighted* conclusion (8a) uses the adaptive allowance \(\lfloor T^{3/4}\min(1,h_p^2)/G\rfloor\), or the larger of this and the separately justified \(\lfloor\sqrt T/G\rfloor\). These estimates leave the original debit and shallow return in place.

**3. Scope of the obstructions.** On a nonzero lifted even-bottom space, the gate gives the finite self-test \(\langle Jf,G(b')Jf\rangle=\|f\|^2\). The centered Rayleigh quotient is consequently at least \((1-M^{-1/2})^2/5-|E|/n\). This excludes a vanishing spatial-mean approximation there, and \(o(n/|E|)\) displacements cannot carry that order-one self-test. For \(m\), the self-test is the actual masked energy \(\langle f,m_0f\rangle_E\).

Separately, the full-space identity \(\sum_{d,h}|G^\circ(a')_{h,h+d}|^2=(1-2/n)\|a'-\bar a'\|^2\), together with (5), forces a positive fraction of diagonals to reach the \(n^{-1/2}\|a'-\bar a'\|\) scale for a nonconstant mask. Neither obstruction proves persistence of a nonzero even-bottom space, a lower bound on the signed \(C_d\), or an excess for the pairings with \(v,tv\).

**4. Exact charge and separate sufficient route.** Restoring \(t_i(A_i-N_i)\) on the full row cancels the signed \(t_ie_i\) terms in the finite substitution. With \(P_M^*=V+\sum_Sv_i(b_i-d_i^*)\), the resulting single-factor comparison is two-sided:
\[
\limsup_p T^{-1/4}
 \left|H+P_M^*+\langle Q_\lambda D_E,(m_0Kv)_E\rangle\right|
 \ll_\eta M^{-1}+(M\sqrt\lambda)^{-1}.
\]
There is no division by \(1-c_M\) here. At \(\lambda_M=M^{-2}\log^2(2+M)\) the error vanishes in the prescribed order. A decision-size hinge would therefore require the remaining single-mask signed sum to exceed its **actual** charge by order \(T^{1/4}\), even after the allowed deletions. The lift gives the negative overlap as \(+\langle u,G(m)v\rangle\). R281 establishes this necessary condition and leaves its realization open.

Lowering the charge to \(P_M^{\rm lo}\) loses precisely
\[
P_M^*-P_M^{\rm lo}
=\sum_Sv_i\bigl[(b_i-b_i^{\rm lo})/2-d_i^*\bigr]\ge0.
\]
This inequality also covers negative \(d_i^*\). The baseline’s compensated upper score keeps \(-c_MH\) and the shallow return. Vanishing of its iterated normalized positive part suffices. A positive upper score can arise from the displayed slack and does not establish failure. Likewise, the proposed obstruction to vanishing of the unsigned projected norm requires an actual family with \(\|v\|_1\gtrsim T^{3/4}\). Its existence remains open.

**5. Transfer and finite evidence.** Transfer continues through the physical \(H\). R273 keeps the tied terminal negative bulk excluding the mark, the same shift \(G^2/T\) on both resolvent legs, the ordinary zero atom, the signed marked coefficient \(-A_b(0)\), and the speed price. R272 keeps the whole bracket with both smoothed donors, the central binomial polynomial, the time power in \(Y\), activity against \(w'-t_r\), drift against \(w-t_r\), increments through exponent zero, and the signed adjoint prefix with its corresponding payments. Both exterior Schur legs, the left projection before coupling, the original right leg, the marked terms, atom, phase, diagonal, recentering and baseline remain in \(\mathcal S_{270}\). The inherited activity premises still apply. Spatial compression supplies no additional threshold or prefix payment.

R281 reports ten interval controls at four primes, including an empty hinge and centered sums of both signs. Every reported cut-error enclosure contains zero, and \(X\) was empty in every archived case. Those controls support the finite decomposition. The nonempty-rectangle payment rests on the inherited analytic estimate. This assessment used only the two supplied texts, with no file access or replay. They establish no actual dispatch timing.
