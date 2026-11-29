# Independent R280 mathematical audit

## Verdict

**R280 proves the two-sided reduction (C) for the exact R279 (11) score. The critical first-tail sign is open.** The fixed sending-height restriction costs \(O_\eta(M^{-1/2})\) in normalized units. Keeping only the even bottom modes of the stated Schur complement costs \(O_\eta(M^{-1/4})\) in total. A vanishing relative rank and a necessary lower bound on the number of senders do not control the signed overlap. The separate projected version of R279 (12) is sufficient in one direction. This is an agent assessment of the sole study for `cand:delayed-window-negative-tail`. The frozen blind verdict survives the byte and mathematical checks below. The ordinary theta limit remains open.

### Class and original physical score

Fix \(\eta>0\) and both constants in \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). Take genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ \ell=\log(2+G)\). Put \(a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ m=d-1,\ I=[l,b)\cap\mathbb Z\). Use counting norms. Every inner limsup is over qualifying primes tending to infinity at fixed \(M\). Only then take the outer limsup as \(M\to\infty\). Constants may depend on the fixed energy constants. A prime threshold for an eventual inequality may depend on \(M\).

The primitive-generator multiplier \(\chi_p(1-g_*^{2k})\) gives the real symmetric circulant \(K\) with \(K^2=P=I_n-j_*j_*^*,\ j_*=\mathbf1/\sqrt n,\ Q_\pm=(P\pm K)/2\). Its entry bound is genuinely arithmetic. A kernel entry is a character sum over the nonzero squares divided by \(n\). Extending the frequency character to the multiplicative group and inserting the squares indicator expresses it as the sum of two Jacobi sums divided by \(2n\). Each has absolute value at most \(\sqrt p\), including the exceptional characters. Thus \(L_K=\sqrt n\max_{ij}|K_{ij}|=O(1)\). The operator-norm bound \(\|K\|\le1\) follows separately from the multiplier.

Both starts are zero and both updates are \((u+K\phi(u))/2\), with \(\phi_i(u)=\sqrt{u_i^2+4w_i}\), unit mark and respective cold and warm bulk weights \(0,1/(nT)\). Use \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t^w)+z_t^w)/2,\ U=A_b-A_a,\ \Omega=\sum_I c_t\). With \(\theta=\eta d/\sqrt n\), use the off-mark \(g=[-x_b-|x_a|-\Omega-\theta]_+\), \(g(0)=0,\ H=\|g\|\), \(v=g/H\) for \(H>0\), zero otherwise. Require \(x_t(i)\le0\) at every actual visit \(t\in I\) on \(S=\operatorname{supp}v\). Donors elsewhere may switch. On \(S\), \(r_i=-x_b(i)>\theta\), so \(\|v\|_1\le\sqrt{|S|}\le\|x_b\|/\theta\ll_\eta T^{3/4}\). The timed \(\beta_i\) sums \((z_t^w(i))_+\) on \(S\) over \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor\), with both \(|x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{h=0}^{J-1}|x_{t+h}(i)|<r_i/G\), \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). It is zero off \(S\).

For the actual means \(Z_J=\operatorname{mean}_{t\in J}(C_t+c_t)\), use \(W=a(Z_{[0,a)}+Z_{[b-a,b)}+\alpha Z_I)\), \(\alpha=\min(1,T^{1/4}/(1+\|Z_I\|))\). The time set is \(\mathcal P=\{W\le M^3|U|\}\). Split \(A_b\), mark included, into \(u_0,u_1,u_2\) at \(t_0=(TG^2)^{-1}\) and \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\), ties lower. Clip \(B=((A_a-u_1)_+-s)_+\) at the least \(s\ge0\) with \(L_K\|B\|_1\le\eta d/4\). Then \(F=u_1-A_a+B=\gamma(u_1-A_a)\) with zero quotient at zero. For \(h_0=M^{-3}/T\), \(h_R=\max(h_0,M^2T^{-3/2}/R^2)\), use
\[
 m_0=\gamma\mathbf1_{|F|>h_0},\qquad
 \Gamma_R=m_0\mathbf1_{W\le G^3|F|}\mathbf1_{|F|\le h_R}.
\]
Use the unrenormalized \(w_R=v\mathbf1_{R\le r<2R}\), \(R=2^j\theta,\ j\ge0\), \(y=\sum_R\Gamma_RKw_R,\ k=Q_-y\).

Write \(h=(T\ell^6)^{-1},\ h^+=\ell^2T^{-1/4}\). The physical \((D_j,s_j)\) are \((U_j,|U_j|)\) on \(S^c\cap\{h<|U|\le h^+\}\), \((g_j+\theta+\beta_j,r_j)\) on \(S\cap\{r\le h^+\}\), and \((0,0)\) elsewhere. The edge is \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\). Let \(A_i,N_i\) be its gross positive (adverse) and negative (favorable) magnitudes, \(p_i,n_i\) their \(\Gamma_{R_i}\)-weighted counterparts, and \(\sigma_i=A_i-N_i=g_i+\theta+\beta_i+e_i\). The error satisfies \(\sum_Sv_i|e_i|\ll_\eta T^{1/4}/\ell\). Compute once, on the full original rows,
\[
 \begin{aligned}
 b_i&=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i,\\
 t_i&=\min\{p_i/A_i,n_i/N_i,1-\delta_M,(b_i+\beta_i)/(\theta+\beta_i)\},
       \qquad \delta_M=1/(2\sqrt M),\\
 c_M&=\sum_S t_iv_i^2,\qquad \rho_i=b_i+\beta_i-t_i(\theta+\beta_i)\ge0 .
 \end{aligned}
\]
An empty sign receives fraction one. The matched hinge is \(c_M H\). The slack used in the test is \(1-c_M\). Write \(N_M=(1-c_M)T^{1/4}\). The bound \(1-c_M\ge\delta_M\) is used to price errors.

The time correction is \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\). Within \(\mathcal P\), \(X\) requires \(|F|>h_0,\ W>G^3|F|,\ \gamma>1/G,\ U>0,\ 0<u_2\le Mt_1,\ A_a\le M^3u_2/G^2\). Deletion of a negative-kernel flux explains the **plus** \(d_i^*\) in the following score. On that rectangle \(t_1<A_b\le Mt_1,\ \theta<r_i\le M\theta,\ s_j\le u_2(j)\), so \(r_i s_j\le M^2\theta t_1=O_{\eta,M}(T^{-1})<\ell/T\) eventually. The starting point of this audit is exactly
\[
 \widehat{\mathcal R}_M=\sum_S v_i
 \left[\sum_{j\in\mathcal P} f_{ij}\bigl(m_0(j)-t_i\bigr)+d_i^*-\rho_i\right]
 +\langle u_0,y\rangle .
\]
Every subsequent restriction acts on the indicated flux. For \(H=0\), all tested scores vanish, even if the exterior field survives. [R279 mathematical audit, (11) and reconstructed (12)](gpt-independent-audit-279.md)

### Band, cut adjoint and the true time rejection

Take \(q_0=M^{-3}/T,\ q_1=M/(4\sqrt T)\), keeping \(q_0<s_j\le q_1\). Eventually \(h<q_0<q_1<h^+\) and \(q_0<\theta\) at each fixed \(M\). The test on \(s_j\) leaves the separate test on \(|F_j|\) in \(m_0\) in force. On \(s_j>q_1\), each original receiver pays at most
\[
 \frac{L_K}{\sqrt n\,q_1}\sum_j s_j|D_j|
 \le \frac{L_K}{\sqrt n\,q_1}\bigl(\|U\|^2+\|x_b\|^2\bigr)
 \ll (M\sqrt T)^{-1}.
\]
Indeed \(0\le D_j\le U_j\le r_j\) on active hinge senders and \(|m_0(j)-t_i|\le1\). The bound holds with the time and product cuts and gives \(O_\eta(T^{1/4}/M)\) against \(v\).

Use the sender adjoint \(z_j=\sum_{i\in S:r_i s_j\le\ell/T}K_{ij}v_i(m_0(j)-t_i)\), so the flux on a sender set \(J\) is \(-\langle D_J,z_J\rangle\). Its uncut counterpart is \(z^u=m_0Kv-K(tv)\), \((tv)_i=t_iv_i\) on \(S\), zero elsewhere. If \(s_j>0\), at most \(\|x_b\|^2(Ts_j/\ell)^2\) receivers are deleted. Entry flatness and Cauchy–Schwarz against \(v\) give
\[
 |z_j-z_j^u|\le L_K\|x_b\|Ts_j/(\sqrt n\,\ell),\qquad
 \|z-z^u\|\ll_\eta1/\ell,\qquad \|z\|\le2+O_\eta(1/\ell).
\]
For \(s_j=0\) deletion is empty. The norm price uses \(\|s\|\ll T^{1/4}\) and \(n\asymp T^3\). This argument permits either multiplier alone and arbitrary extra receiver signs bounded by one. It controls signed sums at each sender. On \(r_i\le M\theta,\ s_j\le q_1\) the cut is eventually automatic. On deeper receivers the proof keeps it.

Extend the height to \(s'_j=|U_j|\) off \(S\) and \(r_j\) on \(S\). Put \(E=\mathcal P\cap\{q_0<s'\le q_1\},\ C=\mathcal P\cap\{s'>\max(q_0,q_1)\},\ L=(E\cup C)^c\). At fixed \(M\), \(s=s'\) on \(E\) eventually. Outside \(E\) an inactive physical sender contributes zero. There are two costs in \(\|U_L\|\).

* On \(s'\le q_0\) there are eventually no hinge sites. The absolute difference of the nonnegative endpoints is at most \(\min(A_b,q_0)+\min(A_a,q_0)\) there, including when both endpoints exceed \(q_0\). The terminal clipped norm is at most \((q_0\|A_b\|_1)^{1/2}\ll T^{1/4}M^{-3/2}\). Averaging the last \(q=\lfloor a/M^2\rfloor\) prefix times bounds the other clipped norm by \(\sqrt{2q}+(q_0\sqrt n)^{1/2}(a/q)^{1/4}\ll T^{1/4}/M\). This is the R275 prefix bound at the actual lower cutoff.
* On \(\mathcal P^c\), write \(Z=W/a\). The actual two-orbit means give \(\langle A_b,Z\rangle\ll1\), so \(U_+^2\le a A_b Z/M^3\) there costs \(O(T^{1/4}M^{-3/2})\) in norm, hinge included. For \(U_-\le A_a\) the same prefix average \(A'\) satisfies \(\|A_a-A'\|\le\sqrt{2q}\), \(\langle A',Z\rangle\ll M\). Where \(U_->2A'\) pay twice the first norm. Elsewhere \(U_-^2\le2aA'Z/M^3\) on the rejected time set. The negative norm costs \(O(T^{1/4}/M)\). The R276 sector and speed estimates here use the specified interior weight, prefix and suffix.

Thus \(\limsup_p T^{-1/4}\|U_L\|\ll_\eta M^{-1}\). Since \(|D|\le|U|\), the low physical term is bounded against the cut adjoint. Equivalently one can undo the cut at \(O_\eta(T^{1/4}/\ell)\) and use contraction for the two tests \(v,tv\). Together with the pointwise upper tail this gives absolute two-sided band error \(O_\eta(M^{-1})\) in \(T^{1/4}\) units and \(O_\eta(M^{-1/2})\) in \(N_M\) units after the inner limsup. This verifies the fixed-height proposal and its correction only to the extent used here. Its alternative hinge split and any additional draft diagnostics are outside this assessment. [Prefix clipping](gpt-signed-middle-height-pairing-275.md) · [Actual time means](gpt-signed-depth-band-comparison-276.md)

### Schur energy, normalization and support

Let \(A=I+K\). The endpoint identity is
\[
 AU=2Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j_*,
 \qquad \delta_t=x_{t+1}-x_t,\quad \mu_t=j_*^*\phi^0(x_t)/2 .
\]
It follows from \(Q_+A_t=Q_+\delta_t\) and \(j_*^*A_t=\mu_t\). The R276 endpoint estimates yield \(\|AU\|\ll1+T^{1/16}\). The eigenvalues \(0,1,2\) give \(\|A^{1/2}U\|\le\|AU\|\) and \(\|A^{1/2}\|\le\sqrt2\). The small residual pertains to \(U\) on the full space.

Energy and height counting give \(|E|\ll_\eta M^6T^{5/2}+T^{3/2}\), \(|C|\ll_\eta T^{3/2}/M^2\). Thus \(\|K_{CC}\|\le L_K|C|/\sqrt n\ll_\eta M^{-2}\le1/2\) for sufficiently large fixed \(M\) and eventually in \(p\). Completing the square in the positive definite \(A_{CC}\) gives
\[
 B_E=A_{EE}-K_{EC}A_{CC}^{-1}K_{CE},\quad
 \langle u,B_Eu\rangle=\min_h\|A^{1/2}(u\oplus h\oplus0_L)\|^2.
\]
The minimizer is \(-A_{CC}^{-1}K_{CE}u\). Empty \(C\) contributes zero. In particular \(0\le B_E\le A_{EE}\le2I_E\). Taking \(u=U_E\) and the actual trial \(h=U_C\) bounds the square root by \(\|A^{1/2}U\|+\sqrt2\|U_L\|\). This retains the middle–high coupling even when \(U_C\) is large. For \(\Pi_M=\mathbf1_{[0,M^{-1/2}]}(B_E)\) the complement has eigenvalues greater than \(M^{-1/2}\), so
\[
 \limsup_p T^{-1/4}\|(I-\Pi_M)U_E\|\ll_\eta M^{1/4}/M=M^{-3/4}.
\]
On \(E\setminus S\), eventually \(D=U\). On \(E\cap S\), \(U-D=\Omega-\beta+(x_a)_+\). The timed estimate and the first honest cold visit at \(a+1\) bound its norm by \(O_\eta(1+T^{1/4}/G)\). Cauchy–Schwarz against \(z_E\) now proves (C) with the physical \(D_E\):
\[
 \begin{aligned}
 R_M^{\rm spec}&=-\langle D_E,\Pi_Mz_E\rangle+
                  \sum_Sv_i(d_i^*-\rho_i)+\langle u_0,y\rangle,\\
 \limsup_p T^{-1/4}|\widehat{\mathcal R}_M-R_M^{\rm spec}|&\ll_\eta M^{-3/4},\qquad
 \limsup_p |\widehat{\mathcal R}_M-R_M^{\rm spec}|/N_M\ll_\eta M^{-1/4}.
 \end{aligned}
\]
For cutoff \(0<\kappa_M\le1/2\) the corresponding prices are \(O_\eta(1/(M\sqrt{\kappa_M}))\) and \(O_\eta(1/\sqrt{M\kappa_M})\). Thus \(M\kappa_M\to\infty\) suffices. The projection acts on the exact paired adjoint. Positive part is 1-Lipschitz, giving equal **outer** limsups of the normalized positive parts. The inner limsups may differ for a fixed \(M\). [Endpoint identity](gpt-signed-endpoint-shallow-hinge-278.md) · [Warm discrepancy](gpt-signed-warm-transport-277.md)

On the bottom subspace \(I_E-B_E\) has eigenvalues at least \(1/2\) for the stated cutoffs. Its Hilbert–Schmidt norm is at most \(\|K_{EE}\|_{\rm HS}+2\|K_{EC}\|_{\rm HS}\), since \(\|K_{CE}\|\le1\). Consequently
\[
 \operatorname{rank}\Pi_M\le4\|I_E-B_E\|_{\rm HS}^2
 \ll L_K^2 |E|(|E|+|C|)/n .
\]
For nonempty \(E\), the fraction is \(O_{\eta,M}(T^{-1/2})\) as \(p\to\infty\) for each sufficiently large fixed \(M\). The bound allows growing absolute rank. Simultaneous reflection fixes the kernel, starts, mark, floors and hence both trajectories. It fixes the physical field, all selectors, \(E,C\), and both receiver weights. The cut adjoint is even, and the Schur complement commutes with reflection. Only the even part of the bottom eigenspace contributes, including at eigenvalue ties.

For fixed \(0<\varepsilon<1\), if \(L_K(|E|+|C|)/\sqrt n\le1-\varepsilon\), the union block of \(A\) is at least \(\varepsilon I\) by entry flatness. The true truncated vector on \(E\cup C\) then has norm at most \((\|A^{1/2}U\|+\sqrt2\|U_L\|)/\sqrt\varepsilon\). Adding \(U_L\) gives \(\limsup_p\|U\|/T^{1/4}\ll_{\eta,\varepsilon}1/M\) on that subfamily. The original paired flux costs at most \(\|U\|\|z\|\). On \(X\), \(U=u_2-A_a\ge(1-M^3/G^2)u_2\) gives \(|\langle v,d^*\rangle|\le2\|U\|\) eventually. The remaining debit has favorable sign and the shallow return is \(o_{\eta,M}(T^{1/4})\). Hence the original normalized positive part there has prime limsup \(O_{\eta,\varepsilon}(M^{-1/2})\). For any fixed excess size and \(\varepsilon\), once \(M\) is sufficiently large, arbitrarily large primes sustaining that excess must exceed \((1-\varepsilon)\sqrt n/L_K\) sites in \(E\cup C\), of which \(O_\eta(\sqrt n/M^2)\) can be in \(C\). This is a necessary support condition for failure. It counts time-retained sites of the extended height and establishes no universal bound on their number.

### Finite compensation, one-sided upper test and physical transfer

The exact \(V=\sum_Sv_i\beta_i\) and \(B_{\rm th}=\sum_S v_i b_i\) cover the full receiver. Set
\[
 \mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle,\qquad
 \mathcal R_M=\sum_S v_i(p_i-n_i-t_i\sigma_i-\rho_i)+\langle u_0,y\rangle .
\]
The signed lift, deletion, defect and compensation are
\[
 (1-c_M)\mathcal J_M=\mathcal R_M+\langle D,y-k\rangle+E_{\rm cut}
          +\sum_Sv_it_ie_i+c_M(H-\mathcal J_M),\qquad
 E_{\rm cut}=-\sum_{r_is_j>\ell/T}v_i\Gamma_{R_i}(j)K_{ij}D_j .
\]
This follows by restoring the uncut masked sum and using \(t_i\sigma_i+\rho_i=t_i g_i+t_ie_i+b_i+\beta_i\). The compensation enters with a plus and can take either sign. At fixed \(M\), the first three error terms cost \(O_{\eta,M}(T^{1/4}/\ell^2), O_\eta(T^{1/4}/\ell), O_\eta(T^{1/4}/\ell)\). The bound \(\limsup_p|H-\mathcal J_M|/T^{1/4}\ll_\eta M^{-1}\) prices the last one. R279 (11) gives \(\limsup_p|\mathcal R_M-\widehat{\mathcal R}_M|/N_M\ll_\eta M^{-1/2}\). Consequently the normalized comparison from \(\widehat{\mathcal R}_M/N_M\) to \(\mathcal J_M/T^{1/4}\), and through it to \(H/T^{1/4}\), costs \(O_\eta(M^{-1/2})\). The shallow return occurs once with its actual sign.

For the **separate sufficient test**, restore \(t_i\sigma_i\) over its full row before expanding. Define \(b_i^{\rm lo}=\theta-(KB)_i-\sum_j|K_{ij}|(1-\Gamma_{R_i}(j))(u_2)_j\ge\theta/4\). The difference \(b_i-b_i^{\rm lo}\) equals twice the excluded positive deep sum. On \(X\), \(m_0\le1-\Gamma_{R_i}\). Hence \(2[d_i^*]_+\le b_i-b_i^{\rm lo}\). With \(J_i^{0,\mathcal P}=\sum_{j\in\mathcal P}m_0(j)f_{ij}\) and \(J_i^2=p_i-n_i\), the reconstructed (12) has upper score
\[
 U_M^{\rm aud}=\sum_Sv_i[J_i^{0,\mathcal P}-\beta_i-(b_i+b_i^{\rm lo})/2]
       -c_MH+\langle u_0,y\rangle .
\]
For \(\operatorname{err}_M=\sum_Sv_i(J_i^2-J_i^{0,\mathcal P}-d_i^*-t_ie_i)\), the difference \(U_M^{\rm aud}+\operatorname{err}_M-\mathcal R_M=\sum_Sv_i[(b_i-b_i^{\rm lo})/2-d_i^*]\ge0\). R279 gives \(\limsup_p T^{-1/4}|\operatorname{err}_M|\ll_\eta M^{-1}\). The threshold has paid the correction once. Apply the same band, adjoint and Schur bounds with \(z_j^0=m_0(j)\sum_{i\in S:r_is_j\le\ell/T}K_{ij}v_i\). Replace only \(\sum_Sv_iJ_i^{0,\mathcal P}\) by \(-\langle D_E,\Pi_M z_E^0\rangle\), at absolute prime-limsup price \(O_\eta(M^{-3/4})\) in \(T^{1/4}\) units. A vanishing iterated normalized positive part of this upper score suffices. Its positivity is compatible with positive row slack. The two-sided test in (C) retains the signed \(d_i^*-\rho_i\) and the paired adjoint.

For R273 let \(N\) be the terminal negative bulk including ties, excluding the mark, \(A_N=P_N|_{\operatorname{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\lambda=(A_NA_N^*+\lambda I)^{-1}\). Restriction of \(Q_+A_b=Q_+\delta_b\) gives \(A_NA_N^*P_NA_b+A_b(0)q_N=A_NQ_+\delta_b\). With \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\), the original receiver obeys
\[
 H=\langle\lambda P_NA_b-A_b(0)q_N,R_\lambda v_N\rangle-D_v+
       \langle Q_+\delta_b,A_N^*R_\lambda v_N\rangle,\qquad \lambda=G^2/T .
\]
The same positive real shift applies to both legs. The ordinary \([0,G^3/T)\) cut includes the zero atom. The signed marked coefficient is \(-A_b(0)\). Here \(q_N\in\operatorname{ran}A_N\) kills its zero atom and the inherited marked window is \((G/T,G^2/\sqrt T)\). The speed term costs \(\|\delta_b\|/(2\sqrt\lambda)=O(T^{1/4}/G)\). [R273 real shift](gpt-augmented-negative-receiver-273.md)

For R272 keep \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2},\ \rho_0=T^{-3}G^{-4}\), \(w=Pv,\ w'=(I-L_\rho)w,\ v_o=L_\tau w',\ t_r=(I-P_r)w'\), with the original smooth cuts and output projection. With \(C_b=KPM_bP\) (bulk ties minus, soft marked slope), the whole bracket is
\[
 -m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_l,t_r\rangle
 =H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Both components of \(KL_\tau K\delta_{3T}\) enter, the low input at singular radius \(T^{-3/4}\sqrt G\) and the exceptional high input, with the central binomial polynomial retaining \(|k-T/2|\le\sqrt{T\log T}\). In this bracket \(D_2=(I-C_b)^2,\ S_i=D_2D_2^*,\ S_o=D_2^*D_2,\ P_r=\mathbf1_{[0,r^2]}(S_o)\), and the exceptional high range is that of \(S_i^{-2}\mathbf1_{(\sigma'^2,\infty)}(S_i)[S_i^2-D_2^2(D_2^*)^2]\) at \(\sigma'=T^{-3/4}\sqrt G\). Here \(Z_v=D_v+\langle x_l,v\rangle\), \(Y=\delta_b-((I+C_b)/2)^T\delta_{3T}\) uses a **time power**, and activity is \(-m\langle Y,w'-t_r\rangle\). Drift \(E_v-E_r\) tests \(x_b-x_l-m\delta_b\) against \(w-t_r\). The prefix returns with plus sign on \(t_r\). Retain \(m\|Y\|=o(T^{1/4})\) or its matched smooth scalar activity on the original signed stream. Unpaid marked and bulk increments keep \(((I+C_b)/2)^{b-1-t}\) for \(3T\le t<b\), including exponent zero. The first rectangle requires its actual signed adjoint prefix **and** corresponding adjoint payments for the other signed costs. Under these premises the honest affine defect vanishes and the static Abel cost is \(O(1+G^2)\).

In \(\mathcal S_{270}\) the complementary Schur inverse acts on both exterior legs, with the real left Gram projection on \((0,T^{-1/2})\) before coupling and the original right leg \(J_gD_gU_{\rm Gram}^{\mathsf T}v\) cut to \((0,T^{3/2}G^2]\). Both linear marked terms and the marked quadratic remain. The real weight \(1/(1+\kappa^2)\) includes the unit atom through \(|\kappa|\le\sqrt{b_*}\). The signed phase is \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\), \(b_*=T^{3/4}G\). The exterior diagonal \(-\Im(x_E^{\mathsf T}A_E^{-1}v_E)\), recentering \((1-j_*^*M_bj_*)\langle j_*,v\rangle\) and signed baseline \(+\rho\Im(h'^{\mathsf T}R_0v)\) enter once, in the original R272 block notation. The new spatial compression tests only the localized flux. The transfer supplies neither a second debit nor a sign for an individual Schur summand. [R272 whole bracket](gpt-signed-annulus-defect-pairing-272.md) · [R279 audit of its transfer](gpt-independent-audit-279.md)

## Receipts, dependence and ranked next test

**1. Test the signed overlap on nonsparse actual time sets.** In any orthonormal even eigenbasis of \(B_E\), prove that the positive part of
\[
 -\sum_{\lambda_\nu\le M^{-1/2}}
       \langle D_E,e_\nu\rangle\langle e_\nu,z_E\rangle
 -\sum_Sv_i(\rho_i-d_i^*)+\langle u_0,y\rangle
\]
divided by \(N_M\) has zero iterated limsup. By (C) this is equivalent to the assigned sign target. A fixed positive normalized excess for arbitrarily large fixed \(M\), and arbitrarily large qualifying primes at each such \(M\), refutes that target. The relevant quantity is the excess after the actual payments. Neither the necessary sender count nor the rank bound estimates its sign. The time correction may matter even though all finite examples below have \(X=\varnothing\). The activity and signed adjoint premises for the inherited transfer remain as stated.

### Provenance and dispatch

All mathematical reads and both replays used the frozen isolate. The receipt check reads the original CLI streams and bounded rollout turns by absolute path, recovers the actual prompts from those turns, and verifies the two supplied blind texts and the frozen blind answer. The frozen `coordination/round-280-inflight.json` has SHA-256 `d1a382ad57cd0771ba4bd4ea1fcdd088efd160b6dc0ee973aa2760babe670ec6`. The fingerprint below covers **every one of the 265 input files** in the isolate, including the inherited audits and code. It hashes each file independently, then hashes the sorted relative-path/digest records. All 249 file hashes in the bound R279 acceptance also match their supplied values.

| Turn | Thread / turn ID | Actual start in UTC on 2026-11-29 | Completion in UTC |
|---|---|---|---|
| Study | `01a228bc-27f3-7db0-bf20-b60f3398fa80` / `01a228bc-2da2-7d60-8c49-bd43c3f23dcd` | 19:15:50.844 | 19:28:00.166 |
| Read-only blind | `01a228c8-7d8b-7352-adba-2cbd78433579` / `01a228c8-827d-7693-9d86-15d0e4af9168` | 19:29:18.982 | 19:30:15.333 |
| Workspace-write resume | same reviewer thread / `01a228ca-4c69-7bd3-808d-aba09ade1da7` | 19:31:16.211 | This report binds the start only |

All three turn contexts identify `gpt-6.2-astra`, high effort. The study CLI thread and rollout session match. The final CLI message equals the rollout completion and contains all three frozen output digests. The study task export SHA-256 is `d6d44a5cbcf2e3bd62b42478a63b1795e3173e43fa0b1196baa1c292e6efc11d`, the supplementary brief `91a6265cf7fa3757a0915c659a4da549729269c0b2a7f0499a7b259eccca26d3`, and the actual full study prompt `5f057ef44d54eaa4bece35d134f284df8243cb700bad34d537d3250e136608ce`. Both exports occur verbatim in that prompt. All 19 distinct cited source paths, including the coordinator, match. The frozen study digest is `b8b0f66bce959e3ab2b881b5ec5fd10c00542193a92ff288be51f5e8200681e6`.

The blind CLI has three diagnostic items and one final agent message. Its bounded rollout has only message, reasoning and tool-availability response items. **Both streams show zero tool calls in the blind turn.** Its prompt SHA-256 is `e3c02aa2a5a10bf510a1d229455474d40b7531ea7bf41df20933c7f457e1bf8a` and its final text matches `blind-assessment.md`, SHA-256 `f58903663b04360d7c5b7be08b5056fd7ca13a80773f761b40b7b6c195c62e8c`. The workspace-write CLI resumed the same reviewer, distinct from study and coordinator. The new turn has its own task start and prompt. The original study and blind CLI stream hashes are `a73eb9be16edb06e73587d360914afb7b95e171fe71e55c42182ebf6557bd36c` and `976f6cc6815c7405ec07f6e6f87deafc64678299b8c93d7494dee163a01819af`. The executable check resolves their absolute paths and the two original rollout paths from the frozen manifest.

The frozen before-dispatch snapshot (`d6ebe3381897f053801eb3812c2ed759d02366d6c085569e1caccf4b51d1892f`) records 19:15:49.056913 UTC, before the study request at 19:15:49.220648, observed CLI thread start at 19:15:49.430101 and actual rollout start above. It names one call, `signed-common-mask-payment`, and describes the shared `cand:delayed-window-negative-tail` obligation in prose. Its structured per-call candidate-ID list and known-shared list are empty. The dependency record has no active sibling. The optional height notes and the upper test concern the same residual. Neither was dispatched as a second R280 study. Timing and overlap for unassessed alternatives remain unknown. This ordering comes from the original receipts. The two blind reports alone could not establish it.

### Byte replay and independent finite checks

The R279 archive reproduced all 15,556 bytes, SHA-256 `22d7b06e2423768e84d385b74bf7660b4d5631b23ff91479b1ff044cb625d4ad`. R280 reproduced all 8,888 bytes, SHA-256 `143d79767dcaa8c65c132e330588a7df11ce18a4528ca0ba230ff7921c593ff6`. The R280 checker digest is `154eb8d14454b9d7b7bc82ef551170ae79d752bd312ea265f3226c75c8be588f`. Its 1024-bit Arb/Acb constructor comes through R279 and the physical R278 fields. The sign and cutoff decisions use separated interval comparisons or certified weak comparisons. The checker aggregates physical cut edges and compares direct receiver sums with the three signed sender pieces. For \(q_1<q_0\) it assigns low first. Its finite high-row and adjoint inequalities allow an additive \(10^{-50}\), as do the energy inequality checks. The estimates without that tolerance have the analytic proofs above. The computed energies and projected scalars have outward enclosures.

For the small blocks, strict congruence pivots certify positive definiteness of the nonempty high block and the negative inertia of \(J_0=B_E-M^{-1/2}I\), excluding a threshold atom. Restricting the **shifted form** by unnormalized reflection-orbit indicators gives the even inertia by congruence. The exact minimum is the Schur quadratic form. For each enclosed scalar, the rational iteration \(J\mapsto(J+J^{-1})/2\) preserves scalar eigenvalue signs, including for repeated eigenvalues away from zero. Symmetry and \(\big||x|-1\big|\le |x^2-1|\) give projector error at most \(\|J_k^2-I\|_\infty/2\). The checker takes the maximum absolute row sum, certifies a residual below \(10^{-70}\), and widens the bilinear value by this half-residual times both tested norms. This encloses the genuine projector of the exact finite orbit.

The independent calculation below uses the earlier **768-bit real-cosine** orbit solve, with reflection multiplicities and its own affine clipping solve. It reconstructs both trajectories, actual visits, timed credit and original ledgers on **all eight inputs**, covering all six primes and 23 parameter cases (15 archived cases plus eight \(M=4\) cases). I also reran the earlier independent R279 calculation of the 15 original finite compensation identities and upper-score slacks. The new calculation uses physical receiver and sender indices and reconstructs all three band pieces, the full score, band score, and \(c_M\). For all 11 archived Schur controls it also solves for the minimizing extension and verifies that the trial-minus-minimum equals the positive quadratic form of the extension error. For \(p=53,\eta=119/1000,M=2\), minimum and actual trial round to \(0.1558836564469533\) and \(0.4588869668754810\). Simply setting the exterior high extension to its true value would lose this distinction.

An independent **polynomial** check starts with \(Y=(B_E-M^{-1/2}I)/2\) and uses \(Y\gets Y(3I-Y^2)/2\). The exact spectrum begins in \([-1,1]\). On that interval this map preserves sign and stays in the interval. A certified residual \(\|I-Y^2\|_\infty<10^{-70}\) excludes a zero mode. It bounds the bottom projector error by half the residual. The trace gives the rank, and half the sum of the trace and the reflection-weighted trace gives the even rank. Enclosing the unique integer certifies both. The independent interval scalars for the ten archived projections lie inside the published decimal balls. These checks do not depend on a floating eigensolver. The inherited clipping routine uses floating midpoints only to propose an order and verifies the active set with interval comparisons. The decimal values here are rounded illustrations.

| Genuine prime | \(\eta_H\), rounded | \(\eta_D\), rounded |
|---:|---:|---:|
| 13 | 0.046286390 | 0.856398881 |
| 53 | 0.212887148 | 0.930119227 |
| 97 | 0.061276586 | 0.636941167 |
| 181 | 0.119747730 | 0.608728371 |
| 389 | 0.124854523 | 0.449196894 |
| 2069 | 0.075225520 | 0.253712871 |

Here \(\eta_H=(\sqrt n/d)\max_{i\ne0}[-x_b(i)-|x_a(i)|-\Omega_i]_+\) and \(\eta_D=2L_K\|A_b\|^2/(d\|A_b\|_\infty)\). Both depend only on the prime orbit in these runs. A positive hinge requires \(\eta<\eta_H\). A deep donor requires \(\eta>\eta_D\) because threshold ties go to the lower piece. The strict interval separation on each prime excludes their coexistence for **every** \(\eta,M\) there. All 23 sampled sets \(X\) are empty. More generally the argument on these six primes precludes a nonzero correction on the original receiver. It need not exclude an exterior \(X\) when that receiver is empty.

Among the 10 projected scores six are positive, two negative and two zero. For \(M=2\) at \(p=53,\eta=119/1000\), the bottom/even ranks are \(6/3\) and the projected/physical scores round to \(-0.02017620,\ +0.01340964\). At \(97,\eta=1/200\) they are \(7/3\) and \(+0.03551211,\ +0.08319607\). At \(181,\eta=119/1000\) they are \(11/5\) and \(-0.06111289,\ +0.00166696\). These sign changes rule out treating the finite comparison as an identity. They give no evidence of a decision-size excess along a qualifying prime family.

### Executable verification

Run each Python block separately from the frozen isolate with `/Users/lyuyuwei/Paley/.venv/bin/python -B`. The blocks use in-memory data and write no files.

**Provenance, dispatch order and bounded blind turn**

~~~python
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json, re
def H(b):
    return sha256(b).hexdigest()
def compact(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
files = sorted(p for p in Path(".").rglob("*") if p.is_file() and p != Path("audit-280.md"))
inventory = [dict(path=str(p),sha256=H(p.read_bytes())) for p in files]
assert len(inventory)==265
assert H(compact(inventory))=="8317b97cbbdaf795d6ca1c5befe4151eeacd7eacc8d195321bef3390282930ca"
# To print the individual input hashes, use print(json.dumps(inventory,indent=2)).
mp = Path("coordination/round-280-inflight.json")
assert H(mp.read_bytes())=="d1a382ad57cd0771ba4bd4ea1fcdd088efd160b6dc0ee973aa2760babe670ec6"
m=json.loads(mp.read_bytes())
lane,=m["lanes"]
review=m["independent_review"]
blind=review["blind_stage"]
def local(ref):
    path=Path(ref["path"])
    assert not path.is_absolute()
    data=path.read_bytes()
    assert H(data)==ref["sha256"], path
    return data
for k in ("coordinator","accepted_checkpoint","preserved_hold","pre_dispatch_dependency_assessment"):
    local(m[k])
accepted=json.loads(local(m["accepted_checkpoint"]))
assert len(accepted["proof_and_code_sha256"])==249
for path,h in accepted["proof_and_code_sha256"].items():
    local({"path":path,"sha256":h})
local({"path":accepted["previous"],"sha256":accepted["previous_sha256"]})
local(accepted["previous_coordinator_assessment"])
for ref in m["supplements"]+m["unreviewed_calculations"]+[lane["report"]]+lane["output_artifacts"]:
    local(ref)
mission,brief=(local(lane[k]).decode() for k in ("mission","brief"))
refs=re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$",mission+"\n"+brief,re.M)
refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)",mission).groups())
assert len(set(refs))==len(dict(refs))==19
for path,h in refs:
    local({"path":path,"sha256":h})
before=json.loads(local(m["shared_obligations_before"]))
assert before["call_ids"]==[lane["call_id"]]
assert before["coordinator_sha256"]==m["coordinator"]["sha256"]
assert before["comparison_status"]=="assessed"
deps=json.loads(local(m["pre_dispatch_dependency_assessment"]))
assert before["comparison"]==deps["comparison"] and deps["active_routes"]=={}
assert before["candidate_ids_by_call"]=={lane["call_id"]:[]} and not before["known_shared"]
assert "cand:delayed-window-negative-tail" in before["comparison"]
def utc(s):
    return datetime.fromisoformat(s.replace("Z","+00:00")).timestamp()
def rows(path):
    # The ongoing CLI and rollout can grow; discard an incomplete final line.
    assert Path(path).is_absolute()
    return [json.loads(x) for x in Path(path).read_bytes().split(b"\n")[:-1] if x]
def tagged(row,t):
    return row["type"]=="event_msg" and row["payload"]["type"]==t
def phases(path,tid):
    arr=rows(path)
    meta,=[r["payload"] for r in arr if r["type"]=="session_meta"]
    assert meta["id"]==tid and meta["source"]=="exec"
    starts=[i for i,r in enumerate(arr) if tagged(r,"task_started")]
    return [arr[i:j] for i,j in zip(starts,starts[1:]+[len(arr)])]
sid,rid=lane["codex_thread_id"],review["codex_thread_id"]
assert len({sid,rid,m["coordinator_chat"]})==3
study=phases(lane["rollout_local"],sid)[0]
first,resume=phases(blind["rollout_local"],rid)[:2]
assert utc(before["captured_at_utc"]) < lane["requested_utc_epoch"] < lane["thread_started_observed_utc_epoch"] < utc(study[0]["timestamp"])
assert utc(lane["actual_completed_utc"]) < blind["requested_utc_epoch"] < utc(first[0]["timestamp"])
assert utc(blind["completed_utc"]) < utc(resume[0]["timestamp"])
assert lane["execution"]==sid and lane["launch_evidence"]["turn_id"]==study[0]["payload"]["turn_id"]
math_cli=Path(blind["events_local"]).with_name("math.events.jsonl")
prefix=Path("blind-assessment.md").read_bytes()
assert H(prefix)==blind["frozen_prefix"]["sha256"]
for stage,turn,tid,cli_path,prompt_hash in [
    ("study",study,sid,Path(lane["events_local"]),lane["prompt"]["sha256"]),
    ("blind",first,rid,Path(blind["events_local"]),blind["prompt"]["sha256"]),
    ("math",resume,rid,math_cli,"3b3a9cb1b0a60c627a9ea21ff3e4a9c7d19507521b0b86a4b76b9704f15486bf")]:
    cli=rows(cli_path)
    assert cli[0]=={"type":"thread.started","thread_id":tid}
    begin=turn[0]
    turn_id=begin["payload"]["turn_id"]
    ctx=next(r["payload"] for r in turn if r["type"]=="turn_context" and r["payload"]["turn_id"]==turn_id)
    assert (ctx["model"],ctx["effort"])==("gpt-6.2-astra","high")
    assert ctx["sandbox_policy"]["type"]==("read-only" if stage=="blind" else "workspace-write")
    assert ctx["cwd"]==("/Users/lyuyuwei/Paley" if stage=="study" else str(Path.cwd()))
    items=[r["payload"] for r in turn if r["type"]=="response_item"]
    prompt,=[c["text"] for i in items if i.get("role")=="user" for c in i["content"]
             if c.get("type")=="input_text" and H(c["text"].encode())==prompt_hash]
    if stage=="math":
        assert begin["timestamp"]=="2026-11-29T19:31:16.211Z"
        assert turn_id=="01a228ca-4c69-7bd3-808d-aba09ade1da7"
        continue
    ref=lane if stage=="study" else blind
    assert begin["timestamp"]==ref.get("actual_started_utc",ref.get("started_utc"))
    end,=[r for r in turn if tagged(r,"task_complete")]
    assert end["timestamp"]==ref.get("actual_completed_utc",ref.get("completed_utc"))
    assert end["payload"]["turn_id"]==turn_id
    assert cli[-1]["type"]=="turn.completed"
    ci=[r["item"] for r in cli if "item" in r]
    final=[i["text"] for i in ci if i["type"]=="agent_message"][-1]
    assert final==end["payload"]["last_agent_message"]
    if stage=="study":
        assert H(cli_path.read_bytes())==lane["final_events"]["sha256"]
        assert prompt.endswith(mission+"\n"+brief)
        assert all(r["sha256"] in final for r in [lane["report"]]+lane["output_artifacts"])
    else:
        assert H(cli_path.read_bytes())==blind["events"]["sha256"]
        assert {i["type"] for i in ci}=={"error","agent_message"}
        assert {i["type"] for i in items}=={"reasoning","message","additional_tools"}
        assert (final.rstrip()+"\n").encode()==prefix
        a,b=prompt.split("\n--- New study ---\n\n")[1].split("\n--- Mathematical baseline ---\n\n")
        baseline=Path("research/gpt-independent-audit-279.md").read_text().split(
            "### Class, receiver and exact allocation",1)[1].split("## Receipts, dependence and ranked next test",1)[0]
        assert a.strip()==local(lane["report"]).decode().strip() and b.strip()==baseline.strip()
print("265 frozen inputs, 19 distinct source references, three identified turns, zero blind calls")
~~~

**Byte replays of the two study archives**

~~~python
from pathlib import Path
from hashlib import sha256
import os, subprocess, sys
env=dict(os.environ,OPENBLAS_NUM_THREADS="1",VECLIB_MAXIMUM_THREADS="1")
for n,h in [(279,"22d7b06e2423768e84d385b74bf7660b4d5631b23ff91479b1ff044cb625d4ad"),
            (280,"143d79767dcaa8c65c132e330588a7df11ce18a4528ca0ba230ff7921c593ff6")]:
    checker,=Path("research").glob(f"paley-{n}-*-check.py")
    archive,=Path("research").glob(f"paley-{n}-*-interval.jsonl")
    out=subprocess.check_output([sys.executable,"-B",str(checker)],env=env)
    assert out==archive.read_bytes() and sha256(out).hexdigest()==h
    print(n,len(out),h)
~~~

**Inherited finite compensation and reconstructed upper-score slack**

~~~python
from pathlib import Path
from hashlib import sha256
import re
p=Path("research/gpt-independent-audit-279.md")
raw=p.read_bytes()
assert sha256(raw).hexdigest()=="58ebbc95524b1d1489f16fefedd90dfa9dae9ce59242ebaa1d3eee325b033160"
code,=[s for s in re.findall(r"^~~~python\n(.*?)^~~~$",raw.decode(),re.M|re.S)
       if "def evaluate(row, q, archived):" in s]
exec(compile(code,"frozen-r279-independent-solve","exec"),{})
~~~

**Independent physical orbit, signed ledger, variational energy and spectral enclosure**

~~~python
from pathlib import Path
from hashlib import sha256
from flint import arb, arb_mat
import re

# Load only the earlier independent real-cosine orbit and capped-prefix solve.
p = Path("research/gpt-independent-audit-279.md")
raw = p.read_bytes()
assert sha256(raw).hexdigest() == "58ebbc95524b1d1489f16fefedd90dfa9dae9ce59242ebaa1d3eee325b033160"
src, = [s for s in re.findall(r"^~~~python\n(.*?)^~~~$", raw.decode(), re.M|re.S)
        if "def evaluate(row, q, archived):" in s]
env = {}
exec(src.split("def evaluate(row, q, archived):")[0], env)
old, previous, read = (env[k] for k in ("old", "new", "read_round"))
gt, Z, same = (env[k] for k in ("gt", "Z", "same"))
one, tol = arb(1), arb("1e-55")
def match(value, saved):
    assert value.rad() < tol and arb(saved).contains(value), (value, saved)
def column(values):
    return arb_mat([[a] for a in values])
def inner(a, b):
    return (a.transpose()*b)[0,0]
def identity(n):
    return arb_mat([[int(i == j) for j in range(n)] for i in range(n)])

def spectral(entry, E, C, U, D, z, M, row, balance, n):
    def block(rows, cols):
        return arb_mat([[entry(i-j)+int(i==j) for j in cols] for i in rows])
    B = block(E,E)
    u = column([U[i] for i in E])
    cu = column([U[i] for i in C]) if C else None
    minimum = inner(u,B*u)
    trial = minimum
    if C:
        high, cross = block(C,C), block(C,E)
        h = -high.solve(cross*u)
        trial += 2*inner(cu,cross*u)+inner(cu,high*cu)
        minimum += 2*inner(h,cross*u)+inner(h,high*h)
        same(trial-minimum, inner(cu-h,high*(cu-h)))
        B -= cross.transpose()*high.solve(cross)
    same(minimum,inner(u,B*u))
    match(minimum,row["minimum"])
    match(trial,row["trial"])
    # Independent polynomial sign approximation. PSD completion gives 0 <= B <= 2I.
    I = identity(len(E))
    Y = (B-I/arb(M).sqrt())/2
    for step in range(100):
        residual = I-Y*Y
        radius = max(sum(abs(residual[i,j]) for j in range(len(E))).upper()
                     for i in range(len(E)))
        if radius < arb("1e-70"):
            break
        Y = Y*(2*I+residual)/2
    else:
        raise AssertionError("unresolved spectral gap")
    P = (I-Y)/2
    trace = sum(P[i,i] for i in range(len(E)))
    tr_reflect = sum(P[i,E.index((-j)%n)] for i,j in enumerate(E))
    for val, key in [(trace,"rank"), ((trace+tr_reflect)/2,"even_rank")]:
        assert (val+arb(0,len(E)*radius/2)).unique_fmpz() == row[key]
    if "bottom_flux" in row:
        a, b = column([D[i] for i in E]), column([z[i] for i in E])
        flux = -inner(a,P*b) + arb(0,radius*(inner(a,a)*inner(b,b)).sqrt()/2)
        # A zero receiver has exactly zero flux, including the error term.
        match(flux,row["bottom_flux"])
        match(flux+balance,row["spectral_score"])

def check_case(q, rec):
    reps, sites, n, T, a, b, theta, G, A, v, entry, dot = (q[k] for k in
        ("reps","sites","n","T","a","b","theta","G","A","v","entry","dot"))
    idx = [min(i,(-i)%n) for i in range(n)]
    phys = range(n)
    M = rec["M"]
    U = [A[b][j]-A[a][j] for j in idx]
    xend = q["x"][b]
    r = [-xend[j] for j in idx]
    on = [j in sites for j in idx]
    beta = [q["Vsite"][j]/v[j] if j in sites else Z for j in idx]
    ell, rt = (2+G).log(), arb(T).sqrt()
    q0, q1 = one/(M**3*T), M/(4*rt)
    F, W = ([q[k][j] for j in idx] for k in ("F","W"))
    m0 = [F[i]/q["diff"][j] if gt(abs(F[i]),q0) else Z for i,j in enumerate(idx)]
    pool = [not gt(w,M**3*abs(u)) for w,u in zip(W,U)]
    timed = [not gt(w,G**3*abs(f)) for w,f in zip(W,F)]
    X = [i for i,j in enumerate(idx) if pool[i] and not timed[i] and gt(m0[i],one/G)
         and gt(U[i],Z) and gt(q["u2"][j],Z) and not gt(q["u2"][j],M*q["t1"])
         and not gt(A[a][j],M**3*q["u2"][j]/G**2)]
    assert len(X) == rec["X"] == 0
    ext = [r[i] if on[i] else abs(U[i]) for i in phys]
    E = [i for i in phys if pool[i] and gt(ext[i],q0) and not gt(ext[i],q1)]
    C = [i for i in phys if pool[i] and gt(ext[i],q0.max(q1))]
    assert (len(E),len(C)) == (rec["E"],rec["C"])
    D, s = [], []
    for i,j in enumerate(idx):
        active = (on[i] or gt(ext[i],one/(T*ell**6))) and not gt(ext[i],ell**2/rt.sqrt())
        s.append(ext[i] if active else Z)
        value = q["hinge"][j]+theta+beta[i] if on[i] else U[i]
        D.append(value if active else Z)
    kb = q["K"](q["B"])
    cap = one-one/(2*arb(M).sqrt())
    z, full, y = ([Z]*n for _ in range(3))
    cost = c = direct = Z
    budget = sum(sj*abs(dj) for sj,dj in zip(s,D))
    cut_price = q["flat"]*q["norm"](xend)*T/(arb(n).sqrt()*ell)
    for i in (j for j in phys if on[j]):
        vi = v[idx[i]]
        R = theta
        while not gt(2*R,r[i]):
            R *= 2
        hR = q0.max(M**2/(rt**3*R**2))
        mask = [m0[j] if timed[j] and not gt(abs(F[j]),hR) else Z for j in phys]
        kernel = [entry(i-j) for j in phys]
        keep = [not gt(r[i]*sj,ell/T) for sj in s]
        f = [-k*u if ok else Z for k,u,ok in zip(kernel,D,keep)]
        charge = theta-kb[idx[i]]+sum(k*(1-m)*q["u2"][j] for k,m,j in zip(kernel,mask,idx))
        t = cap.min((charge+beta[i])/(theta+beta[i]))
        for sign in (1,-1):
            masses = [(sign*fj).max(Z) for fj in f]
            gross = sum(masses,Z)
            t = t.min(sum(x*m for x,m in zip(masses,mask))/gross if gt(gross,Z) else one)
        c += vi**2*t
        rho = charge+beta[i]-t*(theta+beta[i])
        correction = sum((kernel[j]*m0[j]*q["u2"][idx[j]] for j in X),Z)
        cost += vi*((Z if gt(r[i],M*theta) else correction)-rho)
        direct += vi*sum(f[j]*(m0[j]-t) for j in phys if pool[j])
        high = sum(abs(f[j]*(m0[j]-t)) for j in phys if pool[j] and gt(s[j],q1))
        assert high <= q["flat"]*budget/(arb(n).sqrt()*q1)+tol
        for j,k in enumerate(kernel):
            tmp = vi*k*(m0[j]-t)
            full[j] += tmp
            z[j] += tmp if keep[j] else Z
            y[j] += vi*k*mask[j]
    balance = cost+sum(q["u0"][k]*yj for k,yj in zip(idx,y))
    pieces = [Z]*3
    for j in phys:
        assert abs(z[j]-full[j]) <= cut_price*s[j]+tol
        if pool[j]:
            group = 0 if not gt(s[j],q0) else 2 if gt(s[j],q1) else 1
            pieces[group] -= D[j]*z[j]
    same(sum(pieces),direct)
    for x,txt in zip(pieces,rec["height_pieces"]):
        match(x,txt)
    for x,key in [(c,"c"),(direct+balance,"score"),(pieces[1]+balance,"band_score")]:
        match(x,rec[key])
    if "rank" in rec:
        spectral(entry,E,C,U,D,z,M,rec,balance,n)

counts = [0,0,0]
for key, row in read(280).items():
    base = previous[key]
    seed = old.get(key,dict(p=base["p"],T=base["T"],eta=base["eta"],hinge_sites=base["sites"]))
    q = env["ns"]["check"](seed)
    a,b = q["a"],q["b"]
    bare = [(-q["x"][b][i]-abs(q["x"][a][i])-q["omega"][i]).max(Z) for i in list(q["reps"])[1:]]
    peak = max(u.upper() for u in q["A"][b]).union(max(u.lower() for u in q["A"][b]))
    hinge = max(u.upper() for u in bare).union(max(u.lower() for u in bare))
    etaH = hinge*arb(q["n"]).sqrt()/(b-a)
    etaD = 2*q["flat"]*q["dot"](q["A"][b],q["A"][b])/((b-a)*peak)
    assert etaH < etaD
    match(etaH,row["eta_bounds"]["hinge_upper"])
    match(etaD,row["eta_bounds"]["deep_lower"])
    for rec in row["cases"]:
        check_case(q,rec)
        for i,cond in enumerate([True,"rank" in rec,"bottom_flux" in rec]):
            counts[i] += int(cond)
assert counts == [23,11,10]
print("8 inputs, 6 primes, 23 signed ledgers, 11 energies and parity counts, 10 projected scalars")
~~~
