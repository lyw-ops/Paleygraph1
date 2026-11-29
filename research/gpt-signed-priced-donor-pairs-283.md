# R283 · Signed priced donor pairs at two actual times

**Investigator verdict. The signed upper bound remains open.** I obtain a two-sided reduction of the **slack-corrected** R282 observable. After its actual price and slack, the signed contribution on every receiver subset agrees, at decision scale, with twice that subset’s hinge energy divided by \(H\). On the original positive receiver rows a smaller, explicit multiplier is bounded by \(1/H\). Its quadratic observation recovers \(H+P_M^*\) with vanishing iterated normalized error. This permits using two different actual endpoint lags in the two donor factors, keeping one receiver weight and every unit of the original charge. In the resulting single-Paley product one can simultaneously delete \(o(T^{3/2})\) donor separations, \(o(T^{3/2})\) Fourier differences, and any further \(o(n)\) pairs of the two indices. The sign of the remaining genuine two-shift sum against the actual orbit is the gap in (12).

This is the sole R283 investigator assessment for \(\texttt{cand:delayed-window-negative-tail}\). Its scope is the critical first tail. The exact R282 test and the stronger sufficient test against the price alone are both undecided. Independent audit is pending.

## Physical operands and order of limits

Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\). Use \(p\equiv1\bmod 4\) prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(\ell=\log(2+G)\), \(a_0=\lfloor\sqrt T\rfloor,\ b=4T,\ d_0=b-a_0,\ I=[a_0+1,b)\cap\mathbb Z\). All norms count sites unless explicitly averaged. The symmetric cyclic convolution \(K\) has symbol \(s(k)=\chi_p(1-g_*^{2k})\) for a primitive generator, \(K^2=P=I_n-j_*j_*^*\), \(j_*=\mathbf1/\sqrt n,\ Q_\pm=(P\pm K)/2\), and \(L_K=\sqrt n\max|K_{ih}|=O(1)\).

Cold \(x\) and warm \(x^w\) start at zero and iterate \((x+K\phi(x))/2,\ \phi_i(x)=\sqrt{x_i^2+4w_i}\), with unit mark and bulk floors \(0,1/(nT)\), respectively. Use \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). Let \(A_t,C_t=(\phi^0(x_t)\mp x_t)/2\), \(c_t=(\phi^w(x^w_t)+x^w_t)/2,\ U=A_b-A_{a_0},\ \Omega=\sum_I c_t,\ \theta=\eta d_0/\sqrt n\). The off-mark hinge is \(g=[-x_b-|x_{a_0}|-\Omega-\theta]_+\), with \(g(0)=0,\ H=\|g\|,\ v=g/H,\ S=\operatorname{supp}v,\ r_i=-x_b(i)\) there. Use the actual \(x_t(i)\le0\) for \(t\in I,\ i\in S\). The decision families satisfy \(H\ge\varepsilon T^{1/4}\). An empty receiver has zero observations. Take the qualifying-prime limsup on the family at **each sufficiently large fixed \(M\)** before \(M\to\infty\). Write \(N_T=T^{1/4}\), \(e_M=M^{-1}+1/\log(2+M)\). Implied constants may use the two fixed energy constants.

In \(W=a_0(Z_{[0,a_0)}+Z_{[b-a_0,b)}+\alpha Z_I)\), \(Z_J\) averages \(C_t+c_t\) on \(J\) and \(\alpha=\min(1,N_T/(1+\|Z_I\|))\). Use \(\mathcal P=\{W\le M^3|U|\},\ q_0=M^{-3}/T,\ q_1=M/(4\sqrt T)\), \(s'=|U|\) off \(S\), \(s'=r\) on \(S\). The actual sets are \(E=\mathcal P\cap\{q_0<s'\le q_1\},\ C=\mathcal P\cap\{s'>\max(q_0,q_1)\},\ L=(E\cup C)^c\).
Split \(A_b=u_0+u_1+u_2\) at \(t_0=(TG^2)^{-1},\ t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d_0))\), ties lower. Put \(B=((A_{a_0}-u_1)_+-s)_+\) at the least \(s\ge0\) with \(L_K\|B\|_1\le\eta d_0/4\). Then \(F=u_1-A_{a_0}+B=\gamma(u_1-A_{a_0})\), zero quotient at zero. The mask is \(a=\mathbf1_E m_0,\ m_0=\gamma\mathbf1_{|F|>q_0}\).

For dyadic \(R=2^j\theta\) write \(w_R=v\mathbf1_{R\le r<2R}\), \(h_R=\max(q_0,M^2T^{-3/2}/R^2)\), \(I_R=\mathbf1_{q_0<|F|\le h_R,\ W\le G^3|F|}\), \(\Gamma_R=\gamma I_R,\ y=\sum_R\Gamma_R Kw_R,\ k=Q_-y\). The timed \(\beta_i\) sums \((x^w_t(i))_+\) on \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor,\ |x_t(i)|<G^2 r_i/\sqrt T,\ J^{-1}\sum_{j=0}^{J-1}|x_{t+j}(i)|<r_i/G,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor)\).
Keep
\[
 b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i,\qquad
 d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i,\qquad
 \pi_i=\beta_i+b_i-d_i^*,\quad P_M^*=\sum_Sv_i\pi_i .
\]
Here \(X\subset\mathcal P\) imposes \(|F|>q_0,\ W>G^3|F|,\ \gamma>1/G,\ U>0,\ 0<u_2\le Mt_1,\ A_{a_0}\le M^3u_2/G^2\). The genuine rectangle payment gives \(\pi_i\ge\beta_i+\theta/4\). We use \(\|v\|_1\le\|x_b\|/\theta=O_\eta(T^{3/4})\), \(P_M^*\ll_\eta N_T\) from \(\beta\le r,\ |b_i|+|d_i^*|\ll\theta\). The deep warm debit is part of \(P_M^*\) in every formula. [R279 audit](gpt-independent-audit-279.md) · [R280 band estimates](gpt-signed-common-mask-payment-280.md)

## From finite compensation to physical row errors

First form the **linear** single-factor field \(\psi=aU,\ Z=-K\psi\). The following comparison precedes every projection and every priced square:
\[
 \limsup_p N_T^{-1}|\langle v,Z\rangle-H-P_M^*|\ll_\eta M^{-1},
 \qquad
 \limsup_p N_T^{-1}\sum_S v_i|Z_i-g_i-\pi_i|\ll_\eta M^{-1}.             \tag{1}
\]
Here are the cancellations and the additional argument required for the second inequality.

Use the R278 field \((D_j,s_j)=(U_j,|U_j|)\) off \(S\) at \(1/(T\ell^6)<|U_j|\le\ell^2T^{-1/4}\), and \((g_j+\theta+\beta_j,r_j)\) on \(S\) at \(r_j\le\ell^2T^{-1/4}\), zero pairs elsewhere. On \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\), let \(A_i,N_i\) and \(p_i,n_i\) be gross and \(\Gamma_{R_i}\)-masked sign magnitudes. Freeze \(t_i=\min(p_i/A_i,n_i/N_i,1-1/(2\sqrt M),(b_i+\beta_i)/(\theta+\beta_i))\) with empty fractions one, \(c_M=\sum_S t_i v_i^2,\ \rho_i=b_i+\beta_i-t_i(\theta+\beta_i)\). Write \(e_i=A_i-N_i-g_i-\theta-\beta_i,\ J_i^2=p_i-n_i,\ J_i^0=\sum_{j\in\mathcal P}m_0(j)f_{ij}\). The superscript 2 labels the final gate stage. With \(V=\sum_S v_i\beta_i\),
\[
\begin{aligned}
 \mathcal J_M&=-\langle D,k\rangle-V-\sum_Sv_i b_i+\langle u_0,y\rangle,\\
 \mathcal R_M&=\sum_Sv_i[J_i^2-t_i(A_i-N_i)-\rho_i]+\langle u_0,y\rangle,\\
 (1-c_M)\mathcal J_M&=\mathcal R_M+L_D+E_{\rm cut}+\sum_Sv_i t_i e_i+c_M(H-\mathcal J_M).
\end{aligned}
\]
Here \(L_D=\langle D,y-k\rangle\), \(E_{\rm cut}=-\sum_{r_is_j>\ell/T}v_i\Gamma_{R_i}(j)K_{ij}D_j\). Move \(c_MH\) to the remainder side and substitute \(t_i(A_i-N_i)+\rho_i=t_i g_i+t_i e_i+b_i+\beta_i\), \(\sum v_i t_i g_i=c_MH\). The \(t_ie_i\) cancel with their signs, giving the finite equality
\[
 H+P_M^*=\sum_Sv_iJ_i^0+\langle u_0,y\rangle+(H-\mathcal J_M)
       +L_D+E_{\rm cut}+\sum_S v_i(J_i^2-J_i^0-d_i^*).                 \tag{2}
\]
The shallow return, lift and edge cost \(o_{\eta,M}(N_T)\). In \(N_T\) units the prime-limsup prices for \(H-\mathcal J_M\) and the gate error are each \(O_\eta(1/M)\). The gate estimate in fact bounds \(\sum v_i|J_i^2-J_i^0-d_i^*|\), by R279 (3), (4), (6), (9), including stage zero outside \(\mathcal P\). No \(1-c_M\) division is made. [R278](gpt-signed-endpoint-shallow-hinge-278.md) · [R281 finite substitution and audit](gpt-independent-audit-281.md#the-narrower-test-and-the-exact-time-charge)

To replace \(J^0\) by \(Z\), undo the single product cut at total absolute edge cost \(O_\eta(N_T/\ell)\). The high \(s'>q_1\) row costs at most \(L_K\sum s_j|D_j|/(\sqrt n\,q_1)\ll 1/(M\sqrt T)\). The lower tail has counting norm \(O_\eta(N_T/M)\) in prime limsup by the two endpoint clipping estimates of R280 (D). On \(E\), \(D-U\) vanishes off \(S\) eventually and on \(S\) its absolute norm is \(O_\eta(1+N_T/G)\) by the timed warm and first-visit prices. Both counting-norm estimates work against \(K(mv)\) with arbitrary real \(|m_i|\le1\). This proves the first part of (1) from (2), and also prices \(\|J^0-Z\|_{v,1}\), where \(\|u'\|_{v,1}=\sum_Sv_i|u'_i|\).

For the rowwise assertion put \(\widetilde J_i=-[K(\Gamma_{R_i}U)]_i,\ e_i^0=[K(\Gamma_{R_i}u_0)]_i,\ \Theta=\theta\mathbf1+Ku_2-KB\). Two exact identities are
\[
 \widetilde J_i-b_i+e_i^0=-[K(I_{R_i}F)]_i-\Theta_i,\qquad
 -KF-\Theta=-KU+Ku_0-\theta\mathbf1.                                  \tag{3}
\]
Indeed \(\Gamma_R U=I_R F+\Gamma_R(u_0+u_2)\). The excluded deep field in \(b_i\) completes \(Ku_2\).

For completeness, test (3) with \(m_i v_i\), taking the supremum over \(|m_i|\le1\) *after* summing signed donor entries. The cut-adjoint \(\sum_R\Gamma_R K(mw_R)\) has bounded counting norm at fixed \(M\) by R278 (10). Its proof uses disjoint blocks, \(\sum\|mw_R\|^2\le1\) and \(\sum R\|mw_R\|_1\le\langle r,v\rangle\). Its sup norm is \(\le L_K\|v\|_1/\sqrt n\). Hence \(\|e^0\|_{v,1}=o_{\eta,M}(N_T)\). Undoing the product cut in \(J^2\) costs \(O_\eta(N_T/\ell)\). In replacing \(D\) by \(U\) use the small exterior clipping norm \(O(N_T/\ell^2)\), the \(O(T^{3/4}/\ell^2)\) first norm of the upper exterior and deep hinge (energy divided by \(\ell^2T^{-1/4}\)), and the timed shallow difference just used. These give \(\|J^2-\widetilde J\|_{v,1}=o_{\eta,M}(N_T)\).

The price of restoring \(I_RF\) to \(F\), divided by \(N_T\), has prime limsup \(O_\eta(1/M)\). More explicitly, the lower cut is paid by R275 (5). The upper cut in R275 (7) costs \(O_\eta(M^{3/2}T^{1/8}+N_T/M)\) using the same disjoint signed blocks. R276 (3)–(4) with occupation ratio \(G^3\) prices the time rejection on those depth bands at \(o_{\eta,M}(N_T)\). The signed tests obey the same two norm inequalities above, including for the union of tied blocks. Finally \(\|(I+K)U\|\ll1+T^{1/16}\), \(\|u_0\|\ll N_T/G\), and \(U_i=g_i+\theta+\Omega_i+(x_{a_0}(i))_+\) on \(S\). In that last identity \(\Omega+(x_{a_0})_+\) can be replaced by \(\beta\) at counting-norm cost \(O_\eta(1+N_T/G)\) on \(S\). Combining (3), the rowwise gate price and the single-factor band price proves the second part of (1). [R275 fourth moment and depth tail](gpt-signed-middle-height-pairing-275.md) · [R276 time rejection](gpt-signed-depth-band-comparison-276.md) · [R278 signed tests](gpt-signed-endpoint-shallow-hinge-278.md) · [bound rowwise proposal](../coordination/drafts/round-282-rowwise-single-factor-compensation.md)

## Original Schur field, exact slack and a bounded multiplier

Let \(A=I+K,\ B_E=A_{EE}-A_{EC}A_{CC}^{-1}A_{CE},\ \lambda=M^{-2}\log^2(2+M)\). Form \(w=\mathbf1_{[0,\lambda]}(B_E)D_E\) on even vectors, \(u_E=(I_E-B_E)^{-1}w\) on this window, \(u_C=-A_{CC}^{-1}A_{CE}u_E,\ u_L=0\). The high inverse is bounded by two eventually, an empty \(C\) contributes no correction, and an empty window gives zero. Then \((Ku)_E=-w,\ \|u\|\ll_\eta N_T\). Use \(G^\circ=K\operatorname{diag}(a-\bar a)K,\ \kappa=|E|/n,\ \delta=\|a-\bar a\|/\sqrt n,\ q_c=D_0\delta p^{-1/4}\) with the R282 fourth-moment constant. Keep exactly
\[
 L_{hi}=G^\circ_{hi}\mathbf1_{h\ne i,\ |G^\circ_{hi}|\le2q_c,\ i-h\notin\Delta},
 \quad z=L^*u,\quad \omega_i=\mathbf1_{i\in S,\ z_i>0}v_i/\pi_i .
\]
Here \(\Delta\) is the R282 donor–receiver deletion, allowing adaptive \(o(T)\) whole displacements. The matrix and the exterior site set use \(L\) in their respective original senses. The coefficient cutoff uses the original centered mask. [R282](gpt-signed-retained-displacements-282.md) · [R282 audit](gpt-independent-audit-282.md)

In fact the **full fields** satisfy
\[
 \limsup_p \|z-Z\|/N_T\ll_\eta e_M,\qquad
 \limsup_p \|z-(g+\pi)\|_{v,1}/N_T\ll_\eta e_M .                      \tag{4}
\]
To see this, R282 (4)–(5) give \(\|L-G^\circ\|\le (L_K^2+1)\kappa+2D_0\delta+2q_c|\Delta|=o_{\eta,M}(1)\), by diagonal, Frobenius and row/column norm bounds on their respective pieces. These apply to the transpose even for an asymmetric deletion. Also \(G^\circ u=-K(aw)-\bar a Pu\), extending \(w\) by zero, and \(\bar a\le\kappa\). The high projection estimate
\[
 \|w-U_E\|\le\|D_E-U_E\|+\lambda^{-1/2}\|B_E^{1/2}U_E\|
\]
uses the complement of the closed window. Trial completion with the actual \(U_C\) gives \(\|B_E^{1/2}U_E\|\le\|(I+K)^{1/2}U\|+\sqrt2\|U_L\|\), with normalized prime-limsup \(O_\eta(1/M)\) by R280 (D). This proves the first inequality. For the second use (1) and \(\|v\|=1\). In particular (4) does not assert that the two fields have the same positive rows.

For symmetric \(0\in\Xi,\ |\Xi|=o(\sqrt T)\), let \(D_\Xi\) sum the omitted ordered pairs with the **original** \(\omega\) and the signed products \(u_hu_{h'}L_{hi}L_{h'i}\). Let \(X_\Xi\) sum the remaining pairs as in the mission. The R282 bound \(|D_\Xi|\le(2q_c)^2\|u\|^2\|\omega\|_1|\Xi|=o_{\eta,M}(N_T)\) includes the diagonal. With \(F_{\rm ret}=\sum_Sv_i z_i\),
\[
 X_\Xi+D_\Xi-P_M^*-\mathcal V=2(F_{\rm ret}-P_M^*),\qquad
 \mathcal V=\sum_S v_i\left(\frac{([z_i]_+-\pi_i)^2}{\pi_i}+2[-z_i]_+\right).
                                                                         \tag{5}
\]
Use the original \(\Xi\), for example the cyclic interval of radius \(\lfloor\sqrt T/G\rfloor\).

There is a uniform upper and lower comparison directly on the **original signed pairs**. Write \(X_{\Xi,i}\) and \(\mathcal V_i\) for the \(i\)-summands in (5), with their receiver weights included. The sum of absolute summands over the discarded ordered pairs is \(d_{\rm abs}\le(2q_c)^2\|u\|^2\|\omega\|_1|\Xi|\). Rowwise expansion yields
\[
 \sum_{i\in S}|X_{\Xi,i}-v_i\pi_i-\mathcal V_i-2H v_i^2|
       \le 2\|z-g-\pi\|_{v,1}+d_{\rm abs}.                             \tag{5a}
\]
Indeed each residual before the donor cut is \(2v_i(z_i-g_i-\pi_i)\). Thus on *any* adaptively chosen receiver subset the exact charged excess equals \(2H\) times its squared \(v\)-mass, up to prime-limsup error \(O_\eta(e_M)\) in \(N_T\) units. This accounts for the part of \(X_\Xi\) on rows with little hinge mass even if their original squared observation is large.

For example, take \(B_{\rm bad}=\{i\in S:|z_i-g_i-\pi_i|>\sqrt{e_M}(g_i+\pi_i)\}\). Its full \(P_M^*\)-charge plus \(H\sum_{B_{\rm bad}}v_i^2\) is at most \(\|z-g-\pi\|_{v,1}/\sqrt{e_M}\). By (4)–(5a) the total of \(X_{\Xi,i}-\mathcal V_i\) on these rows has normalized prime-limsup absolute value \(O_\eta(\sqrt{e_M})\). One may remove those two contributions together **while retaining the full \(P_M^*\)**. For large \(M\) the complementary rows have \(z_i>0\) and relative error at most \(\sqrt{e_M}\) against their actual \(g_i+\pi_i\). No estimate of the discarded squares alone was used.

Here is the change of multiplier. On \(S\) put \(t_i^\circ=g_i+\pi_i\), distinct from the matching fractions \(t_i\), and define
\[
 \nu_i=\mathbf1_{z_i>0}\frac{v_i}{\max(t_i^\circ,z_i)},\qquad
 Q_\nu(f,h)=\sum_i\nu_i f_i h_i .                                      \tag{6}
\]
Set \(\nu=0\) off \(S\). It uses all the original positive rows, \(0\le\nu\le\omega\), \(\|\nu\|_1\le(4/\theta)\|v\|_1=O_\eta(T^{5/4})\), and **\(\|\nu\|_\infty\le1/H\)** since \(t_i^\circ\ge g_i=Hv_i\). The price in the tested inequality is still \(P_M^*\).

For \(t>0\) set \(f_t(x)=[x]_+^2/\max(t,[x]_+)\). It equals \(x\) on \(x\ge t\), is 2-Lipschitz and satisfies \(|x-f_t(x)|\le|x-t|\) also on \(x\le0\). Thus
\[
 \begin{split}
 |Q_\nu(z,z)-(P_M^*+H)|&\le2\|z-t^\circ\|_{v,1},\\
 |X_\Xi-P_M^*-\mathcal V-2(Q_\nu(z,z)-P_M^*)|
    &\le |D_\Xi|+2\|z-t^\circ\|_{v,1}.                               \tag{7}
 \end{split}
\]
The second bound follows by subtracting the capped observation from (5) **before** estimating. It accounts for potentially large squares in both the original price-weighted observation and its slack. Bounding \(Q_\nu\) can resolve the exact target via (7). It gives no corresponding upper bound on the stronger \(X_\Xi-P_M^*\) by itself.

Keep (6) frozen, including its original selector \(z_i>0\). For any \(f,h\) with norms \(O_\eta(N_T)\), the change in \(Q_\nu(f,h)\) under an \(L^2\) change \(s\) of either factor is \(O_{\eta,\varepsilon}(\|s\|)\) when the other factor has that norm. In particular \(Q_\nu(z,z)\) and \(Q_\nu(Z,Z)\) differ by \(O_{\eta,\varepsilon}(e_M N_T)\) in prime limsup by (4). Equivalently, at the square-root scale the field error is at most \(H^{-1/2}\|z-Z\|=O_{\eta,\varepsilon}(e_M T^{1/8})\) in prime limsup. The possible sign changes from \(z\) to \(Z\) cause no reselection.

### Check with the original single-factor price

One may instead start from the first part of (1). On \(S_0=\{i\in S:r_i\le B_*T^{-1/4}\}\), use the actual \(Z_i>0\) and \(\omega^Z_i=v_i/\pi_i\) on those positive rows, zero elsewhere. R281's terminal fourth-moment estimate gives \(\|v\mathbf1_{S\setminus S_0}\|\ll_{\eta,\varepsilon}T^{-1/8}\) and \(\|v\mathbf1_{S_0}\|_\infty\ll_{\eta,\varepsilon}T^{-1/2}\). Since \(\|Z\|\le\|\psi\|\ll N_T\), the trimmed linear flux \(F_0\) still exceeds \(P_M^*+(\varepsilon/2)N_T\) eventually at sufficiently large fixed \(M\). If \(P_0,P_1\) are the original charges on \(S_0,S\setminus S_0\), expansion gives
\[
 2(F_0-P_M^*)=Q_{\omega^Z}(Z,Z)-P_0-2P_1
  -\sum_{S_0}v_i\left(([Z_i]_+-\pi_i)^2/\pi_i+2[-Z_i]_+\right).
\]
Thus the square is at least \(P_M^*+\varepsilon N_T\). Each ordered donor separation has absolute price at most \(L_K^2\|\psi\|^2\|\omega^Z\|_1/n=O_\eta(T^{-5/4})\), verifying the proposed \(o(T^{3/2})\) allowance with both signs retained elsewhere. The argument also works for \(\nu\) and two real sources of bounded \(N_T\)-normalized norm as detailed below. [Single-factor proposal](../coordination/drafts/round-282-single-Paley-priced-quadratic.md)

On \(Z_i\le0\), (1) prices \(\sum v_i(g_i+\pi_i+|Z_i|)\). For \(|Z_i|\le B\pi_i\) there it also prices \(\sum v_i Z_i^2/\pi_i\) at \(O_\eta(BN_T/M)\) in prime limsup. Large wrong-sign squares in the original price remain unbounded by this argument. For example, in a counting array take \(T^{3/2}\) unit-normalized equal receiver weights \(v_i=T^{-3/4}\), \(H=N_T,\ g_i=\pi_i=T^{-1/2}\) (use suitable integer powers for \(T\)). Put \(Z=g+\pi\) except on \(T^{1/2}\) sites with \(Z=-1\). The weighted absolute error is \(O(T^{-1/4})\), the counting norm of \(Z\) is \(O(N_T)\), and the wrong-sign priced squares equal \(N_T\). This tests only the purported implication from those norm estimates. The wrapped Paley field and the prime orbit are additional constraints. In (6) the wrong-sign question for \(Z\) never requires putting an absolute value in the original R282 selector.

## Mixed products of actual lags with one frozen receiver

For integers \(1\le k\le q\le a_0\) use \(\psi_k=a(x_{a_0-k}-x_{b-k})\). The two endpoint lags are synchronized within each source. Different sources can now be used on opposite legs. A counting-norm estimate suffices:
\[
 \sup_{1\le k\le q}\|\psi_k-\psi\|
       \ll M^3 N_T/q+\sqrt q .                                         \tag{8}
\]
Indeed \(U+x_b-x_{a_0}=C_b-C_{a_0}\). For \(s=a_0,b\), the preceding \(q\) cold positive factors have pointwise sum at most \(W\). This uses containment in the two original endpoint blocks and nonnegativity of the warm and middle contributions. On \(E\), \(\|\mathbf1_E W\|\le M^3\|U\|\). Average the Lipschitz estimate \(\|C_s-C_{s-j}\|\le\|x_s-x_{s-j}\|\le\|x_j\|\le\sqrt{2j}\) over \(1\le j\le q\). This bounds \(\|\mathbf1_E C_s\|\) by \(O(M^3N_T/q+\sqrt q)\). The two state variations obey the same \(\sqrt{2k}\) estimate. Multiplication by \(a\) is contractive and supported on \(E\), proving (8) uniformly in \(k\). This argument concerns a supremum of norms, so it requires no bound on the norm of a coordinatewise time maximum.

For the ordinary shallow \(\omega^Z\) above, taking \(q=\lfloor T^{1/6}\rfloor\) gives \(O_{\eta,M}(T^{1/12})=o(T^{1/8})\) in (8). Its bounded sup norm transfers the lower bound through \(\|\sqrt{\omega^Z}K\psi_k\|\) by the triangle inequality: subtract the error from \(\sqrt{P_M^*+\varepsilon N_T}\), then square. This retains, for example, half the decision margin. It holds with \(\omega^Z\) fixed from the unshifted \(Z\) across all these \(k\). The \(o(T^{3/2})\) removal also applies, since the lag norms are \(O_\eta(N_T)\) eventually.

For the multiplier \(\nu\) of (6) choose \(q=\lfloor a_0/G\rfloor\), which tends to infinity. From (8), \(\sup_k\|\sqrt\nu K(\psi_k-\psi)\|=o_{\eta,M,\varepsilon}(T^{1/8})\), and all the weighted images themselves have norm \(O_{\eta,\varepsilon}(T^{1/8})\). Thus their **mixed inner products** differ from \(Q_\nu(Z,Z)\) by \(o_{\eta,M,\varepsilon}(N_T)\) uniformly over both lags. The same holds for any convex averages on the two legs, with independent choices of averaging times. More generally a fixed \(q=\lfloor c a_0\rfloor,\ 0<c\le1\), has normalized prime-limsup change \(O_{\eta,\varepsilon}(\sqrt c)\), with constant independent of \(M,c\), by (8) and \(H\ge\varepsilon N_T\). A sufficiently small fixed prefix fraction therefore preserves a positive decision margin. For the two-sided reduction below use the growing \(a_0/G\) window.

There are actual endpoint sign restrictions available at this longer window. For a given \(k\le q=\lfloor a_0/G\rfloor\) let \(e_k\) be the sum over \(s=a_0,b\) of the following nonnegative rows:
\[
 C_s,\quad |x_{s-k}-x_s|,\quad |x^w_{s-k}-x_{s-k}|.
\]
The preceding argument and the same-zero-start floor comparison \(\|x^w_j-x_j\|^2\le2j/T\) give \(\|\mathbf1_E e_k\|\ll M^3 N_T/q+\sqrt q+1\). On \(E\) off the mark keep \(R_k=\{U\ne0,\ e_k\le\kappa'|U|\}\), \(\kappa'=G^{-1/4}\). The \(U\)-norm discarded there is at most \(\|\mathbf1_E e_k\|/\kappa'=o_{\eta,M}(N_T)\), uniformly in \(k\); deleting a marked site in \(E\) costs at most \(q_1\) more. By (8), \(\|\psi_k\mathbf1_{R_k}-\psi\|=o_{\eta,M}(N_T)\) as well. Each of the cold and warm endpoint differences \(x_{b-k}-x_{a_0-k}\), \(x^w_{b-k}-x^w_{a_0-k}\) is within \(\kappa'|U|\) of \(-U\) on \(R_k\), by the endpoint identity and the definition of \(e_k\).

For \(U>0\), \(A_b\ge U\), so both states at \(b-k\) are at most \(-(1-\kappa')U\). For \(U<0\), use \(A_{a_0}\ge |U|\) at \(a_0-k\). The cold positive factor vanishes at that endpoint. The warm positive factor is at most \(2/(nT|U|)\) there eventually by the product of its two factors. Consequently \(U(C_{b-k}-C_{a_0-k})\le0\) and \([U(c_{b-k}-c_{a_0-k})]_+\le2/(nT)\) on \(R_k\). The retained sets here may vary with \(k\). The **receiver \(\nu\) never varies**. Either raw or separately restricted lag sources preserve the mixed observation. The sign restriction is on a physical product at the donor and gives no sign for a \(K\)-transported pair. This verifies the restrictions used here directly. [Cold and warm same-start comparison](gpt-signed-real-mark-warm-ledger-274.md) · [endpoint-strip proposal](../coordination/drafts/round-282-low-occupation-endpoint-strips.md) · [synchronized-pair proposal](../coordination/drafts/round-282-synchronized-priced-donor-pairs.md)

## Two simultaneous arithmetic deletions

For definiteness take the raw source means \(f=\operatorname{mean}_{1\le k\le\lfloor q/4\rfloor}\psi_k\) and \(h=\operatorname{mean}_{\lceil3q/4\rceil\le k\le q}\psi_k\), for \(q=\lfloor a_0/G\rfloor\) eventually at least four. Every pair in the two means has distinct times separated by at least \(q/2\). Both means satisfy \(\|f\|+\|h\|\ll_\eta N_T\) eventually at fixed \(M\). The agreement in (7)–(8) gives
\[
 \limsup_p N_T^{-1}\left|X_\Xi-P_M^*-\mathcal V
           -2\{Q_\nu(Kf,Kh)-P_M^*\}\right|\ll_{\eta,\varepsilon}e_M . \tag{9}
\]
Both minus signs from \(Z=-K\psi\) cancel. The same estimate holds with the \(R_k\)-restricted means. In particular replacing the original positive-row field by an independent sample plays no role.

Put \(b_d(j)=f_j h_{j+d}\), with cyclic indices, \(\widehat f(t)=\sum_j f_j e_n(-jt)\). The **ordered mixed** expression is
\[
 Q_\nu(Kf,Kh)=\sum_{d,t} A_{d,t},\quad
 A_{d,t}=\frac1n\,\overline{\widehat b_d(t)}\,\widehat\nu(t)J_d(t),
 \qquad J_d(t)=\frac1n\sum_k s(k)s(k+t)e_n(-kd).                       \tag{10}
\]
Indeed the column-pair function at donor \(j\) equals \(\sum_x\nu_{j+x}K_{0x}K_{0,x-d}\). Its Fourier transform in \(j\) equals \(\widehat\nu(t)J_d(t)\) by inversion and \(s(-k)=s(k)\). This also fixes the phase for different real inputs \(f,h\). For \(t\ne0\), the complete sum of \(\chi_p((1-y)(1-g_*^{2t}y))\) twisted by the torus character has two distinct simple nonzero roots. Inserting the square-subgroup indicator gives R281's \(|J_d(t)|\le2\sqrt p/n\). For \(t=0\) the exact value is \(\mathbf1_{d=0}-1/n\). The Weil bound is used for this **complete kernel** with its phase still present in the paired sum. [R281 two-shift derivation](gpt-signed-even-bottom-overlap-281.md#two-genuine-shifts-and-the-size-of-a-displacement-class)

Let \(\mathcal D,\mathcal T\) be any sets of donor separations and Fourier differences of respective sizes \(o(T^{3/2})\) at fixed \(M\), and include zero in both. Also allow any set \(\mathcal A\) of \(o(n)\) other cells \((d,t)\). All choices may use the physical orbit. Let \(Y_{\rm rem}\) be the real part of the sum (10) outside their union of lines and cells. Then
\[
 |Y_{\rm rem}-Q_\nu(Kf,Kh)|=o_{\eta,M,\varepsilon}(N_T).              \tag{11}
\]

* Each full \(d\)-line in physical coordinates costs in absolute donor-receiver summands at most \(L_K^2 n^{-1}\|\nu\|_1\sum_j|f_jh_{j+d}|\ll T^{-5/4}\). This proves the \(o(T^{3/2})\) donor allowance even for mixed times. Each full \(t\)-line sums to \(n^{-1}\widehat\nu(t)\overline{\widehat{(Kf)(Kh)}(t)}\), of modulus at most \(n^{-1}\|\nu\|_1\|Kf\|\|Kh\|\ll T^{-5/4}\). This second estimate is on the signed line sum.
* Subtracting both sets of lines requires paying their intersection. For \(t\ne0\), every individual cell has modulus at most \(2\sqrt p\,\|f\|\|h\|\|\nu\|_1/n^2\ll_\eta T^{-11/4}\). The intersection has \(o(T^3)\) cells, and \(n\asymp T^3\). Its nonzero-frequency part and all \(\mathcal A\) therefore cost \(o(N_T)\) in absolute value. At \(t=0\), even the sum of absolute values over **all** \(d\) is at most \(2\|\nu\|_1\|f\|\|h\|/n\ll T^{-5/4}\). This handles the exceptional atom in the intersection. Taking real parts allows asymmetric deletions too.

The larger donor-separation allowance in (11) is for the mixed single-factor expression (10). The original \(D_\Xi\) in (5) still uses \(|\Xi|=o(\sqrt T)\). Nothing in (11) bounds the sum of absolute values within all the deleted Fourier lines at once. The intersection estimate explains why restrictions on both variables can be made on the same physical input.

On every decision-size family this yields
\[
 \limsup_p N_T^{-1}|Y_{\rm rem}-(H+P_M^*)|\ll_{\eta,\varepsilon}e_M,
 \qquad
 \limsup_p N_T^{-1}|X_\Xi-P_M^*-\mathcal V-2(Y_{\rm rem}-P_M^*)|
       \ll_{\eta,\varepsilon} e_M .                                    \tag{12}
\]
Thus zero iterated positive-part limsup for the last retained arithmetic excess \(Y_{\rm rem}-P_M^*\) is equivalent to the requested exact upper test. A decision-size family would eventually require \(Y_{\rm rem}>P_M^*+(\varepsilon/2)N_T\) for every sufficiently large fixed \(M\). The contraction estimate \(|Q_\nu(Kf,Kh)|\le\|f\|\|h\|/H\) is only \(O_{\eta,\varepsilon}(N_T)\). Its constant supplies no comparison to the orbit-dependent \(P_M^*/N_T\). The per-cell arithmetic estimate likewise exhausts decision-scale error already at order \(n\) arbitrary cells, while the unremoved sum can have order \(n^2\) cells. The full fourth-column moment controls the R282 cut. It supplies no signed decorrelation between \(\widehat b_d(t)\), \(\widehat\nu(t)\) and \(J_d(t)\) after these selections.

## Inherited transfer

The result concerns \(H\) on the stated critical class. R273 uses the negative terminal bulk \(N\) including ties, excluding the mark, \(A_N=P_N|_{\operatorname{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\xi=(A_NA_N^*+\xi I)^{-1}\). Keep the two legs at the same real \(\xi=G^2/T\):
\[
 H=\langle\xi P_N A_b-A_b(0)q_N,R_\xi v_N\rangle
 -\langle\theta\mathbf1+|x_{a_0}|+\Omega,v\rangle
 +\langle Q_+\delta_b,A_N^*R_\xi v_N\rangle,\qquad \delta_t=x_{t+1}-x_t.
\]
The ordinary \([0,G^3/T)\) range includes the zero atom, the marked range is \((G/T,G^2/\sqrt T)\), and the speed price is \(O(N_T/G)\). For R272 put \(m_I=d_0-1,\ r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2},\ \rho_0=T^{-3}G^{-4}\). Its full signed bracket is
\[
 -m_I\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_{a_0+1},t_r\rangle
   =H+O(N_T G^{-1/4}+T^{-5/4}).
\]
Retain both originally smoothed donors and the central binomial polynomial, the norm activity \(m_I\|\delta_b-((I+C_b)/2)^T\delta_{3T}\|=o(N_T)\) (time power) or matching smooth signed activity on \(w'-t_r\), drift on \(w-t_r\), and the increments including exponent zero. The first rectangle requires its actual signed adjoint prefix and all corresponding adjoint payments. Under the inherited premises the honest affine defect vanishes and static Abel costs \(O(1+G^2)\). The two Schur-coupled exterior legs in \(\mathcal S_{270}\) retain the small real left Gram projection before coupling, original right cut, both marked linear terms and marked quadratic, real weight with its unit atom, signed phase, diagonal, recentering and baseline. All flux substitutions above keep that single ledger. The growing-energy branch and original prime theta limit remain open. [R272 full bracket](gpt-signed-annulus-defect-pairing-272.md) · [R273 marked transfer](gpt-augmented-negative-receiver-273.md) · [R282 transfer audit](gpt-independent-audit-282.md#transfer-through-the-original-hinge)

## Finite evidence and replay

The checker verifies the two mission files, all 19 distinct bound paths including the coordinator record, and the reused R282 checker and archive. It reconstructs the ten archived allocations on \(p=13,53,97,181\) with 1024-bit Arb/Acb intervals, including two empty receivers. The physical constructor and narrow projector are inherited from the pinned R279–R282 replays. The direct R283 calculations check (2), both identities in (3), the original signed ordered split and exact slack (5), the rowwise total variation bound (5a), and both inequalities in (7). They also compare every \(J_d(t)\) to the transform of the two physical kernel entries, every \(d\)-marginal to the direct donor sum, and every \(t\)-marginal to the transform of the product of the two actual output fields. The archive includes the physical-source square, mixed lags, and the square of a time mean cross-checked against the average of all the mixed inner products. Each zero check requires an enclosure containing zero of absolute size below \(10^{-50}\).

Here are rounded raw units. The Schur-side finite coefficient cutoff is the inherited illustrative \(\min(1/T,\max_{h\ne i}|G^\circ_{hi}|/2)\), with the R282 largest-displacement deletion. The displayed \(X_\Xi\) uses the mission's cyclic interval. For the finite last column take \(q=\min(a_0,2)\), lags \(1,q\), \(\mathcal D=\mathcal T=\{0,\pm1\}\), and two extra cells \((2,\pm2)\). These finite choices exercise the identities.

| \(p,\eta,M\) | \(P_M^*\) | \(X_\Xi\) | \(\mathcal V\) | \(D_\Xi\) | capped \(Q_\nu(Z,Z)\) | retained mixed sum |
|---|---:|---:|---:|---:|---:|---:|
| \(13,3/1000,2\) | .006430 | .119322 | .166730 | .119322 | .208005 | .019144 |
| \(53,119/1000,2\) | .309438 | .003678 | .234751 | .001607 | .040363 | −.007243 |
| \(97,1/200,2\) | .011018 | −.175094 | .018509 | .215151 | .112585 | −.054917 |
| \(97,1/200,4\) | .011018 | 0 | .038828 | 0 | 0 | 0 |

At \(p=13,M=2\), \(X_\Xi-P_M^*>0\) while \(X_\Xi-P_M^*-\mathcal V<0\). The omitted pairs are sizeable in these raw finite units. At \(p=97,M=4\) the original clipped Schur field has zero positive receivers but the physical single-factor field has two. Recomputing the selector after changing fields would change the measured object. Keeping all actual \(Z>0\) rows instead reproduces the single-factor draft's \(p=97,M=2\) distinct sum \(0.75842422\) after deleting \(\{0,\pm1\}\). All archived signed rectangles are empty, and the tested physical \(Z\) has no wrong-sign square of positive size on these inputs. The analytic rectangle payment and the scope of (1) matter for the prime limit. No finite row certifies the critical asymptotic hypotheses or any asymptotic sign. [Checker](paley-283-signed-priced-donor-pairs-check.py) · [Outward intervals](paley-283-signed-priced-donor-pairs-interval.jsonl)

From the repository root:

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-283-signed-priced-donor-pairs-check.py \
  | cmp - research/paley-283-signed-priced-donor-pairs-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-priced-donor-pairs-283.md > /dev/null
shasum -a 256 research/gpt-signed-priced-donor-pairs-283.md \
  research/paley-283-signed-priced-donor-pairs-check.py \
  research/paley-283-signed-priced-donor-pairs-interval.jsonl
~~~

The checker SHA-256 is \(\texttt{56eb6e1dcc736540f7c39091007e9015986f6a1b989ccc07a2ee6607ead5adad}\). The interval archive SHA-256 is \(\texttt{e17d63ce151f7772fb3d6ba7f60450ccd2dded33f8d34d159e4e550feb704958}\). The delivery message supplies the final whole-file digest of this report.

## One ranked discriminating test

**1. Bound the remaining signed two-shift sum for the early and late lag means in (9)–(12) by the full \(P_M^*+o(N_T)\) in iterated positive-part limsup.** Fix \(q=\lfloor a_0/G\rfloor\), \(\nu\) from (6) on the original clipped Schur-positive rows, and take \(\mathcal D=\mathcal T\) to be the cyclic interval of radius \(\lfloor T^{3/2}/G\rfloor\), with \(\mathcal A=\varnothing\). Use the actual two separated time blocks, the signed \(J_d(t)\), and the frozen receiver transform \(\widehat\nu(t)\). Equation (12) makes an upper payment on these operands sufficient for the critical transfer and converts genuine positive normalized excess back to the original observable after its slack. The unresolved term is the signed overlap on the remaining donor separations **and** Fourier differences for the same charged rows. Its sign has not been determined.
