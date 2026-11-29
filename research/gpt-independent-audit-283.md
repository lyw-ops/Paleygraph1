# Independent mathematical audit of R283

## Verdict

**R283 establishes a two-sided reduction of the slack-corrected R282 (7)–(8) observable on the genuine critical decision class. The signed upper bound remains open.** The new ingredient is a weighted absolute error *after summing signed donors at each receiver*. It identifies the charged excess on every receiver subset. A second ingredient, a cap of \(1/H\) on the original positive rows, allows different actual endpoint lags on the two legs of a single-Paley product. The resulting sum still has to be compared to the orbit's own price. The price-only sufficient test also remains open. This is an independent agent assessment of one study under `cand:delayed-window-negative-tail`. [Frozen R283 study](gpt-signed-priced-donor-pairs-283.md)

### What is held fixed

Fix \(\eta,\varepsilon>0\), \(0<c_*\le C_*<\infty\), genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ N_T=T^{1/4}\). Require \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and test \(H\ge\varepsilon N_T\). Use counting norms. Below a normalized price \(O(e_M)\) means a bound on the qualifying-prime limsup of the absolute error divided by \(N_T\) at each sufficiently large fixed \(M\), with \(e_M=M^{-1}+1/\log(2+M)\). Only then take the outer limsup in \(M\). Constants can depend on the energy constants and \(\eta\), and on \(\varepsilon\) where division by \(H\) is used. None of the necessities asserts the existence of an infinite decision family.

Use \(G=\log(2+T),\ell=\log(2+G), a_0=\lfloor\sqrt T\rfloor,b=4T,d_0=b-a_0\). Both orbits start at zero, use \((x+K\phi(x))/2\), \(\phi_i(x)=\sqrt{x_i^2+4w_i}\), and have a unit mark. Cold and warm bulk floors are \(0,1/(nT)\). The real even symbol of \(K\) is \(s(k)=\chi_p(1-g_*^{2k})\) for a primitive generator, \(K^2=P=I-j_*j_*^*\), \(Q_\pm=(P\pm K)/2\), and \(L_K=\sqrt n\max|K_{ij}|=O(1)\). Use cold negative and positive factors \(A_t,C_t\), warm positive factor \(c_t\), \(U=A_b-A_{a_0}\), \(I=[a_0+1,b)\cap\mathbb Z\), and \(\Omega=\sum_I c_t\). The threshold \(\theta=\eta d_0/\sqrt n\) counts \(d_0\) steps. The occupation counts \(m_I=d_0-1\). Set \(g=[-x_b-|x_{a_0}|-\Omega-\theta]_+\) off the mark and zero at the mark, \(H=\|g\|,\ v=g/H,\ S=\operatorname{supp}v\). On \(S\), \(r_i=-x_b(i)>\theta\) and all cold visits on \(I\) are nonpositive. Empty receivers have zero scores. Other donors may change sign.

The mask uses \(W=a_0(Z_{[0,a_0)}+Z_{[b-a_0,b)}+\alpha Z_I)\), with \(Z_J\) the average of \(C+c\) and \(\alpha=\min(1,N_T/(1+\|Z_I\|))\). Keep \(\mathcal P=\{W\le M^3|U|\}\), \(q_0=M^{-3}/T,\ q_1=M/(4\sqrt T)\), and \(s'=r\) on \(S\), \(|U|\) elsewhere. The middle \(E\) is \(q_0<s'\le q_1\) inside \(\mathcal P\), the high \(C\) is \(s'>\max(q_0,q_1)\) inside it, and \(L=(E\cup C)^c\). Split \(A_b=u_0+u_1+u_2\) with ties lower at \(t_0=1/(TG^2)\) and \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d_0))\). Use the least \(s\ge0\) for which \(B=((A_{a_0}-u_1)_+-s)_+\) obeys \(L_K\|B\|_1\le\eta d_0/4\). Then \(F=u_1-A_{a_0}+B=\gamma(u_1-A_{a_0})\). Water clipping gives \(0\le\gamma\le1\) with zero quotient at zero. Set \(m_0=\gamma\mathbf1_{|F|>q_0},\ a=\mathbf1_E m_0\). For \(R=2^j\theta\), \(w_R=v\mathbf1_{R\le r<2R}\), \(h_R=\max(q_0,M^2T^{-3/2}/R^2)\), use \(I_R=\mathbf1_{q_0<|F|\le h_R,\ W\le G^3|F|}\), \(\Gamma_R=\gamma I_R,\ y=\sum_R\Gamma_RKw_R,\ k=Q_-y\).

The actual warm payment \(\beta_i\) sums \((x^w_t(i))_+\) at \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor\) subject to both \(|x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{j<J}|x_{t+j}(i)|<r_i/G\), \(j=0,\ldots,J-1,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). The charge is
\[
 b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i,\quad
 d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i,\quad
 P_M^*=\sum_S v_i(\beta_i+b_i-d_i^*)=\sum_Sv_i\pi_i .
\]
Here \(X\) requires \(\mathcal P,\ |F|>q_0,\ W>G^3|F|,\ \gamma>1/G,\ U>0,\ 0<u_2\le Mt_1,\ A_{a_0}\le M^3u_2/G^2\). This time deletion removes an edge of sign \(-K_{ij}\), hence adds \(d_i^*\) to the gate difference. Its charge has a minus sign. On the rectangle the product cut is inactive eventually because \(r_i s_j\le M^2\theta t_1<\ell/T\). Subtracting absolute deep edges gives \(b_i^{\rm lo}\ge\theta-\theta/4-\theta/2=\theta/4\). The excess \(b_i-b_i^{\rm lo}\) is twice the positive deep field and covers \(2[d_i^*]_+\), since \(m_0\mathbf1_X\le1-\Gamma_{R_i}\). Thus \(\pi_i\ge\beta_i+\theta/4\), including negative corrections. The upper bounds \(\beta_i\le\Omega_i\le r_i,\ |b_i|+|d_i^*|\ll\theta,\ \|v\|_1\le\sqrt{|S|}\le\|x_b\|/\theta\) give \(P_M^*\ll N_T\). Division uses the floor. Every comparison uses the actual charge, including the deep share of \(V=\langle v,\beta\rangle\). [R279 signed rectangle](gpt-signed-retention-rate-gap-279.md)

### Direct linear comparison and the rowwise draft

Use the physical pair \((D_j,s_j)=(U_j,|U_j|)\) off \(S\) for \(1/(T\ell^6)<|U_j|\le\ell^2T^{-1/4}\), and \((g_j+\theta+\beta_j,r_j)\) on \(S\) for \(r_j\le\ell^2T^{-1/4}\), zero elsewhere. On \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\) freeze the gross and final masked sign magnitudes \(A_i,N_i,p_i,n_i\) before any further clipping. The matched fraction \(t_i\) is the minimum of \(p_i/A_i,n_i/N_i,1-1/(2\sqrt M),(b_i+\beta_i)/(\theta+\beta_i)\) with empty fractions one. With \(\rho_i=b_i+\beta_i-t_i(\theta+\beta_i)\), \(e_i=A_i-N_i-g_i-\theta-\beta_i\), \(c_M=\sum t_iv_i^2\), the two exact cancellations are
\[
 t_i(A_i-N_i)+\rho_i=t_ig_i+t_ie_i+b_i+\beta_i,\qquad
 \sum_S v_it_i g_i=c_MH.
\]
Inserting them into the finite compensation, including \(+c_M(H-\mathcal J_M)\), cancels the signed row defects. With \(J_i^2=p_i-n_i,\ J_i^0=\sum_{j\in\mathcal P}m_0(j)f_{ij}\), this gives
\[
 H+P_M^*=\sum v_iJ_i^0+\langle u_0,y\rangle+(H-\mathcal J_M)
 +\langle D,y-k\rangle+E_{\rm cut}+\sum v_i(J_i^2-J_i^0-d_i^*).
\]
Here \(\mathcal J_M=-\langle D,k\rangle-V-\sum v_i b_i+\langle u_0,y\rangle\), and \(E_{\rm cut}\) sums the signed \(-v_i\Gamma_{R_i}(j)K_{ij}D_j\) on the omitted edges. The shallow return appears once. There is no \(1-c_M\) loss. The absolute prime-limsup prices for \(H-\mathcal J_M\) and the gate are each \(O_\eta(1/M)\) in \(N_T\) units. The shallow return, lift, and cut vanish in these units at fixed \(M\). In particular the lift uses the actual endpoint sign sector.

For \(Z=-K\psi,\ \psi=aU\), undo the product cut at absolute cost \(\le L_K T\langle r,v\rangle\sum s_j|D_j|/(\ell\sqrt n)=O_\eta(N_T/\ell)\). The high tail costs \(L_K\sum s_j|D_j|/(\sqrt n\,q_1)=O_\eta(1/(M\sqrt T))\) per row, or \(O_\eta(N_T/M)\) after weighting. For the low tail use \(|D|\le|U|\) and \(|U|\le s'\) on its support. Clipping the terminal and prefix factors at \(h=q_0\) costs \(O(N_T M^{-3/2})\) and \(O(N_T/M)\), respectively. The prefix uses the average of the preceding \(\asymp a_0/M^2\) factors in R275 (5). On \(E\) off \(S\), \(D=U\) eventually. On \(E\cap S\), \(U-D=\Omega-\beta+(x_{a_0})_+\) costs \(O_\eta(1+N_T/G)\) in counting norm by the timed warm bound and the first visit after \(a_0\). Pairing against \(K(mv)\), \(|m_i|\le1\), pays these last two errors. This proves the scalar flux estimate in (1) directly from the finite identity. [R278 signed rows](gpt-signed-endpoint-shallow-hinge-278.md) · [R280 band prices](gpt-signed-common-mask-payment-280.md)

For the stronger weighted absolute assertion write \(\|h\|_{v,1}=\sum_S v_i|h_i|\). The gate price in this norm follows by combining R279 (3), (4), (6), (9). The stage-zero term on \(\mathcal P^c\) is included by testing its common mask against arbitrary signed \(mv\) after paying the product cut. The receiver tail of \(d^X\) costs at most \(\|x_b\|/(2M)\). The preceding band estimates also give \(\|J^0-Z\|_{v,1}\). These facts alone would still leave the rowwise target for \(J^2\).

Expand \(\Gamma_R U=I_RF+\Gamma_R(u_0+u_2)\). With \(\Theta=\theta\mathbf1+Ku_2-KB,\ \widetilde J_i=-[K(\Gamma_{R_i}U)]_i,\ e_i^0=[K(\Gamma_{R_i}u_0)]_i\), this gives exactly
\[
 \widetilde J_i-b_i+e_i^0=-[K(I_{R_i}F)]_i-\Theta_i,\qquad
 -KF-\Theta=-KU+Ku_0-\theta\mathbf1 .
\]
The complementary deep part of \(b_i\) completes \(Ku_2\). For real \(|m_i|\le1\) the cut adjoint \(\sum_R\Gamma_RK(mw_R)\) has bounded counting norm at fixed \(M\) and sup norm \(\le L_K\|v\|_1/\sqrt n\). In R278 (10), the common-mask error is \(O_\eta(M^{3/2}T^{-1/8}+M^{-1})\) for these multipliers. The fourth-moment proof uses \(\sum\|mw_R\|^2\le1\), \(\sum R\|mw_R\|_1\le\langle r,v\rangle\), and one signed union for blocks tied at \(h_R=q_0\). Thus \(e^0\) costs \(o(N_T)\). After restoring the edge cut, pairing \(D-U\) against this adjoint costs \(o_{\eta,M}(N_T)\). Use \(O(N_T/\ell^2)\) in counting norm on the lower exterior, \(O(T^{3/4}/\ell^2)\) in first norm on the high exterior and deep hinge, and the timed bound on the shallow hinge.

Restoring \(I_RF\) to \(F\) costs \(O(N_T/M)\) on the low tail by the prefix clipping just used. On the high tail, \(\|F\mathbf1_{|F|>h_R}\|_{4/3}\le h_R^{-1/2}\|F\|^{3/2}\). Pair the genuine counting fourth moment against \(mw_R\). Summing the geometric inverse cutoffs and combining the tied blocks gives \(O_\eta(M^{3/2}T^{1/8}+N_T/M)\). For the time rejection \(W>G^3|F|\), R276 (3) bounds the two rejected norms divided by \(N_T\) by \(e=O(G^{-3/2})\) and \(O(G^{-1})\). Its (4) then costs \(O(N_T e+e^{3/2}(M^{3/2}T^{1/8}+N_T/M))=o_{\eta,M}(N_T)\) for either sign. The bounds are uniform in \(m\). Finally \(\|(I+K)U\|\ll1+T^{1/16}\), \(\|u_0\|\ll N_T/G\), and \(U_i=g_i+\theta+\Omega_i+(x_{a_0}(i))_+\) on \(S\). Taking the supremum of the signed tests now gives \(\|J^2-g-b-\beta\|_{v,1}\), then \(\|Z-g-\pi\|_{v,1}\), each at normalized price \(O_\eta(M^{-1})\). This independently verifies the part of the rowwise draft used in R283. [R275 (5)–(7)](gpt-signed-middle-height-pairing-275.md) · [R276 (3)–(4)](gpt-signed-depth-band-comparison-276.md) · [R277 timed debit](gpt-signed-warm-transport-277.md)

### Original Schur field, signed receiver and quadratic prices

For \(A=I+K\), complete the high block of \(A\) at zero exterior data. Its Schur complement \(B_E\ge0\) has the even closed projector \(Q_\lambda=\mathbf1_{[0,\lambda]}(B_E)\), \(\lambda=M^{-2}\log^2(2+M)<1/2\) eventually. Let \(w=Q_\lambda D_E,\ u_E=(I-B_E)^{-1}w\) on the window, \(u_C=-A_{CC}^{-1}A_{CE}u_E,\ u_L=0\). The high count gives \(\|A_{CC}^{-1}\|\le2\) eventually. Thus \(\|u\|\ll N_T,\ (Ku)_E=-w\), including the zero atom. Empty \(C\) omits the high solve, and an empty window has zero projected flux.

Trial completion with \(U_C\) bounds \(\|B_E^{1/2}U_E\|\le\|A^{1/2}U\|+\sqrt2\|U_L\|\); R280 (D) includes the time-rejected part of \(L\). Above the closed window, multiply by \(\lambda^{-1/2}\). Together with \(\|D_E-U_E\|=o_{\eta,M}(N_T)\), the normalized price for \(w-U_E\) is \(O_\eta(1/(M\sqrt\lambda))\). With \(\kappa=|E|/n=O_{\eta,M}(T^{-1/2}),\ \delta=\|a-\bar a\|/\sqrt n\le\sqrt\kappa,\ q_c=D_0\delta p^{-1/4}\), the diagonal, exceptional Frobenius norm and remaining deleted displacements cost in operator norm at most
\[
 (L_K^2+1)\kappa+2D_0\delta+2q_c|\Delta|=o_{\eta,M}(1),\qquad |\Delta|=o(T).
\]
The last inequality uses both row and column sums and holds for adaptive asymmetric deletions. In \(G^\circ=K\operatorname{diag}(a-\bar a)K\), the intact field is \(G^\circ u=-K(aw)-\bar a Pu\), with \(\bar a\le\kappa\). Thus \(z=L^*u\), with the original centered coefficient cutoff \(|G^\circ_{hi}|\le2q_c,\ h\ne i,\ i-h\notin\Delta\), satisfies \(\|z-Z\|/N_T=O_\eta(e_M)\) in prime limsup. Cauchy–Schwarz and (1) give the same normalized price for \(\|z-g-\pi\|_{v,1}\). This proves (4) using a difference of operators and the transpose. It supplies no equality of sign selectors. [R282 coefficient cuts and direct test](gpt-signed-retained-displacements-282.md)

The original receiver weight is \(\omega_i=\mathbf1_{i\in S,\ z_i>0}v_i/\pi_i\). Expand the square at every original receiver, including \(z_i=0\). With \(F_{\rm ret}=\sum v_i z_i\), the finite identities before and after the ordered donor split are
\[
 \mathcal V=\sum_Sv_i\left(\frac{([z_i]_+-\pi_i)^2}{\pi_i}+2[-z_i]_+\right)\ge0,\qquad
 X_\Xi+D_\Xi-P_M^*-\mathcal V=2(F_{\rm ret}-P_M^*).
\]
The residual at a nonpositive row is \(2v_i(z_i-\pi_i)\). On a symmetric \(\Xi\ni0\) the absolute discarded sum is at most
\(d_{\rm abs}=(2q_c)^2\|u\|^2\|\omega\|_1|\Xi|\), since \(\sum_h|u_hu_{h+e}|\le\|u\|^2\). Each separation costs \(O_{\eta,M}(T^{-1/4})\). Thus \(|\Xi|=o(\sqrt T)\) pays even the squares. Rowwise subtraction gives
\[
 \sum_S |X_{\Xi,i}-v_i\pi_i-\mathcal V_i-2Hv_i^2|
 \le 2\|z-g-\pi\|_{v,1}+d_{\rm abs}.
\]
In particular the two-sided limiting comparison on any adaptive \(B\subset S\) is with \(2\sum_Bg_i^2/H\). For \(B=\{|z_i-g_i-\pi_i|>\sqrt{e_M}(g_i+\pi_i)\}\), its charge plus \(H\sum_B v_i^2\) is bounded by \(\|z-g-\pi\|_{v,1}/\sqrt{e_M}\). Removing \(X_{\Xi,i}-\mathcal V_i\) jointly on \(B\) costs \(O_\eta(\sqrt{e_M})\) in normalized prime limsup and retains all of \(P_M^*\). Complementary rows are positive for large \(M\). The discarded square alone can be large.

For \(t_i^\circ=g_i+\pi_i>0\) freeze \(\nu_i=\mathbf1_{i\in S,z_i>0}v_i/\max(t_i^\circ,z_i)\). Pointwise \(\nu\le\omega,\ H\nu_i\le1\) by \(g_i=Hv_i\). Also \(\sum\nu_i\le4\|v\|_1/\theta=O_\eta(T^{5/4})\). For \(t>0\), the scalar function \(F_t(x)=[x]_+^2/\max(t,[x]_+)\) is zero on \(x\le0\), quadratic up to \(t\), and exactly \(x\) above \(t\). Its largest one-sided slope is 2, \(F_t(t)=t\), and \(|x-F_t(x)|\le|x-t|\) on all branches. Therefore, with \(Q_\nu(f,h)=\sum\nu_i f_i h_i\),
\[
 |Q_\nu(z,z)-P_M^*-H|\le2\|z-t^\circ\|_{v,1},\qquad
 |X_\Xi-P_M^*-\mathcal V-2(Q_\nu(z,z)-P_M^*)|
 \le |D_\Xi|+2\|z-t^\circ\|_{v,1}.
\]
The second price follows by subtracting the saturated observation in the *exact* identity before estimating. For either leg of norm \(O_\eta(N_T)\), changing the other by \(s\) costs \(\|s\|O_\eta(N_T)/H=O_{\eta,\varepsilon}(\|s\|)\). At the square-root scale the change \(z\mapsto Z\) costs at most \(H^{-1/2}\|z-Z\|\), or \(O_{\eta,\varepsilon}(e_MT^{1/8})\) in prime limsup. This is the quadratic comparison on the original selector. An upper bound on it would pay the slack-corrected test. A positive \(X_\Xi-P_M^*\) alone may be spent entirely on \(\mathcal V\).

**Separate single-Paley square.** On \(S_0=\{r_i\le B_*T^{-1/4}\}\cap S\), R281 bounds \(\|v\mathbf1_{S_0^c}\|\ll_{\eta,\varepsilon}T^{-1/8}\) and \(\|v\mathbf1_{S_0}\|_\infty\ll_{\eta,\varepsilon}T^{-1/2}\). In its fourth-moment inequality \(\|f\|^2\ll T^{1/8}\|f\|+T^{-1/4}\|f\|_1\), the terminal high part has \(\|f\|_1\le T^{1/4}\|f\|^2/B_*\), so a fixed large \(B_*\) absorbs the last term. Use \(g\le A_b\) and divide by \(H\). Since \(\|Z\|\le\|\psi\|\ll N_T\), trimming just the linear test costs \(o(N_T)\). The scalar (1) then gives \(F_0=\sum_{S_0}v_iZ_i>P_M^*+(\varepsilon/2)N_T\) eventually on a decision family at sufficiently large fixed \(M\). With \(\omega^Z=\mathbf1_{S_0,Z_i>0}v_i/\pi_i\) and \(P_0,P_1\) the original two pieces of the price,
\[
 2(F_0-P_M^*)=Q_{\omega^Z}(Z,Z)-P_0-2P_1-\mathcal V_{S_0}(Z).
\]
This verifies the full-charge square lower bound \(P_M^*+\varepsilon N_T\) and \(\|\omega^Z\|_\infty=O_{\eta,\varepsilon}(1)\). Each omitted single-Paley donor displacement costs at most \(L_K^2\|\omega^Z\|_1\|\psi\|^2/n=O_\eta(T^{-5/4})\) in absolute summands. This route establishes a conditional necessity using the positive rows of \(Z\). It does not lift an \(L^2\) field error through an uncapped Schur square. [Single-Paley draft](../coordination/drafts/round-282-single-Paley-priced-quadratic.md) · [Synchronized-pair draft](../coordination/drafts/round-282-synchronized-priced-donor-pairs.md)

On \(Z\le0\) the linear price covers \(\sum v_i(g_i+\pi_i+|Z_i|)\). In particular it controls the wrong-sign \(v\)-mass at scale \(T^{3/4}/M\) and squared \(v\)-mass at scale \(1/(\varepsilon M)\). Where \(|Z_i|\le B\pi_i\), \(v_i Z_i^2/\pi_i\le Bv_i|Z_i|\). There is no resulting bound for larger wrong-sign squares with the uncapped price. In the counting example with \(T^{3/2}\) equal rows \(v_i=T^{-3/4}\), \(g_i=\pi_i=T^{-1/2}\), the \(T^{1/2}\) rows at \(Z=-1\) contribute \(T^{1/2}T^{-3/4}T^{1/2}=N_T\) to that square. Their weighted absolute error is \(O(T^{-1/4})\), and both parts of \(\|Z\|^2\) are \(O(T^{1/2})\). This tests a norm implication only. The positive selector excludes those entries in its own field. [Rowwise draft](../coordination/drafts/round-282-rowwise-single-factor-compensation.md)

### The two actual lags and their restrictions

For \(1\le k\le q\le a_0\) let \(\psi_k=a(x_{a_0-k}-x_{b-k})\). From the midpoint energy identity and same-map contraction, \(\|x_s-x_{s-j}\|\le\|x_j\|\le\sqrt{2j}\). The cold positive-factor map, including the soft mark, is 1-Lipschitz. At each endpoint the preceding \(q\) positive factors have sum \(\le W\). On \(E,\ W\le M^3|U|\). Averaging the preceding factors therefore bounds \(\|\mathbf1_E C_s\|\le M^3\|U\|/q+\sqrt{2q}\). The exact endpoint identity \(U+x_b-x_{a_0}=C_b-C_{a_0}\) and the two state differences give
\[
 \sup_{k\le q}\|\psi_k-\psi\|\le 2M^3\|U\|/q+4\sqrt{2q}.
\]
This is a supremum of counting norms. It needs no norm bound for the pointwise maximum.

* With \(q=\lfloor T^{1/6}\rfloor\) this costs \(O_{\eta,M}(T^{1/12})=o(T^{1/8})\). The ordinary shallow \(\sqrt{\omega^Z}K\) is bounded. From the lower bound on its original norm, subtract the error **before squaring**. Since \(P_M^*=O_\eta(N_T)\), half the decision margin survives. This uses a lower threshold of order \(T^{1/8}\) without assuming an upper bound of that order on the original uncapped observation.
* With \(q=\lfloor a_0/G\rfloor\), the raw error divided by \(N_T\) is \(O_\eta(M^3/q+G^{-1/2})=o_{\eta,M}(1)\). Multiplication by \(\sqrt\nu K\) costs at most \(H^{-1/2}\). Thus every weighted image is \(O_{\eta,\varepsilon}(T^{1/8})\) and every difference is \(o_{\eta,M,\varepsilon}(T^{1/8})\). Cauchy–Schwarz on the two differences gives a uniform \(o(N_T)\) change in mixed products. Convex means on the two legs can be chosen separately. For \(q=\lfloor ca_0\rfloor\) the normalized raw price is \(O_\eta(\sqrt c)\) in prime limsup at fixed \(M,c>0\), and the bilinear price is \(O_{\eta,\varepsilon}(\sqrt c+c)\). Since \(0<c\le1\), a sufficiently small fixed fraction preserves a margin. Vanishing error in (9) uses the \(a_0/G\) window.
* For each lag use \(e_k=\sum_{s=a_0,b}(C_s+|x_{s-k}-x_s|+|x^w_{s-k}-x_{s-k}|)\), with the sum over the two endpoints. The same-zero-start floor estimate \(\|x^w_j-x_j\|^2\le2j/T\) follows from the common marked Lipschitz deficit and the bulk activation deficit of R274 (2). Hence \(\|\mathbf1_Ee_k\|\ll_\eta M^3N_T/q+\sqrt q+1\). On the bulk keep \(U\ne0,\ e_k\le\kappa'|U|,\ \kappa'=G^{-1/4}\), defining \(R_k\subset E\). The discarded \(U\)-norm on offending sites is at most \(\|\mathbf1_E e_k\|/\kappa'=o_{\eta,M}(N_T)\). The mark in \(E\) has \(|U|\le q_1\). Combine this with (8) on \(R_k\) to replace the raw leg by the restricted leg. This argument allows the retained donor set to vary by lag.
* Both cold and warm late-minus-early differences on \(R_k\) are within \(\kappa'|U|\) of \(-U\). For \(U>0\), \(x_b=C_b-A_b\le C_b-U\) gives cold and warm states at \(b-k\) at most \(-(1-\kappa')U\). For \(U<0\), use \(A_{a_0}\ge |U|\) at \(a_0-k\). At the corresponding bulk endpoint the cold positive factor is zero. The warm negative factor is at least \((1-\kappa')|U|\), so its positive partner is at most \(2/(nT|U|)\) eventually. Checking the two signs gives \(U\Delta C_k\le0\) and \([U\Delta c_k]_+\le2/(nT)\). These inequalities constrain the donor endpoint. They give no sign for a product on transport through \(K\).

This verifies the parts of both endpoint drafts that enter the study. R283 uses its own per-lag proof at \(a_0/G\). It does not import the common good set of the strip draft at \(a_0/G^8\), its secant recurrence, or a fixed physical-lift selector into the new mixed product. The short-window square-root argument above verifies the relied-on step of the synchronized draft at its own scale. [Endpoint-strip draft](../coordination/drafts/round-282-low-occupation-endpoint-strips.md) · [Same-start comparison](gpt-signed-real-mark-warm-ledger-274.md)

### Joint arithmetic deletion and the remaining sign

For the early mean \(f\) on \(1\le k\le\lfloor q/4\rfloor\) and late mean \(h\) on \(\lceil3q/4\rceil\le k\le q\), every lag pair differs by at least \(q/2\). Each individual lag shifts both endpoints synchronously. The two minus signs in \(Z=-K\psi\) cancel. Conditional on the decision class, (7) and the lag estimates price the difference between \(X_\Xi-P_M^*-\mathcal V\) and \(2(Q_\nu(Kf,Kh)-P_M^*)\) at \(O_{\eta,\varepsilon}(e_M)\) in normalized prime limsup. The same estimate holds after the separate donor restrictions.

Take the unnormalized negative-sign DFT, \(b_d(j)=f_jh_{j+d}\). Fourier transformation in \(j\) of \(\sum_x\nu_{j+x}K_{0x}K_{0,x-d}\) supplies \(\widehat\nu(t)\), two frequencies summing to \(-t\), and the phase \(e_n(-kd)\) from the shifted column. Since \(s(-k-t)=s(k+t)\), the exact ordered expression is
\[
 Q_\nu(Kf,Kh)=\sum_{d,t}n^{-1}\overline{\widehat b_d(t)}\,\widehat\nu(t)J_d(t),
 \qquad J_d(t)=n^{-1}\sum_k s(k)s(k+t)e_n(-kd).
\]
For \(t\ne0\) the two polynomial roots on the torus are simple and distinct. Extending the cyclic twist and inserting the square-subgroup indicator gives the complete character bound \(|J_d(t)|\le2\sqrt p/n\). For \(t=0\), \(s(k)^2=\mathbf1_{k\ne0}\) gives \(J_d(0)=\mathbf1_{d=0}-1/n\). The receiver mask need not be centered, so this atom must be paid. The phase and complex conjugation matter for unequal inputs. [R281 complete two-shift calculation](gpt-signed-even-bottom-overlap-281.md)

| Deleted portion | Price and reason |
|---|---|
| Whole \(d\)-line | Absolute physical summands \(\le L_K^2 n^{-1}\|\nu\|_1\sum_j|f_jh_{j+d}|\ll_\eta T^{-5/4}\). |
| Whole \(t\)-line | Its signed sum is \(n^{-1}\widehat\nu(t)\overline{\widehat{(Kf)(Kh)}(t)}\). Its modulus is \(\le n^{-1}\|\nu\|_1\|Kf\|\|Kh\|\ll_\eta T^{-5/4}\). |
| One cell at \(t\ne0\) | Absolute price \(\le 2\sqrt p\,\|\nu\|_1\|f\|\|h\|/n^2\ll_\eta T^{-11/4}\). |
| All \(d\) at \(t=0\) | Sum of absolute values at most \(2\|\nu\|_1\|f\|\|h\|/n\ll_\eta T^{-5/4}\). |

Subtract each collection of whole lines and add back their intersection. Two sets of \(o(T^{3/2})\) lines intersect in \(o(T^3)=o(n)\) cells. The table pays those cells and any additional \(o(n)\) cells, also for adaptive choices. Taking real parts handles asymmetric deletions. At \(T^{3/2}\) lines or order \(n\) nonzero-frequency cells, multiplication of these bounds already permits an \(O(N_T)\) cost. This is saturation of the **estimate**. No example proves optimality on the critical orbit. The potentially \(O(n^2)\) remaining cells require a signed estimate. In particular no bound has been proved on the sum of absolute cells in the omitted Fourier lines. The \(o(T^{3/2})\) allowance belongs to the single-Paley representation, while \(|\Delta|=o(T)\) and \(|\Xi|=o(\sqrt T)\) retain their original roles for R282.

Consequently \(Y_{\rm rem}\) agrees with \(H+P_M^*\) at normalized price \(O_{\eta,\varepsilon}(e_M)\), and \(X_\Xi-P_M^*-\mathcal V\) agrees with \(2(Y_{\rm rem}-P_M^*)\) at the same price. Positive part is 1-Lipschitz. This proves the two-sided equivalence in (12) after the prescribed limits. Any decision family would eventually force \(Y_{\rm rem}>P_M^*+(\varepsilon/2)N_T\) for sufficiently large fixed \(M\). The estimate \(|Q_\nu(Kf,Kh)|\le\|f\|\|h\|/H\) has size \(O_{\eta,\varepsilon}(N_T)\) with no corresponding payment by \(P_M^*\). The complete fourth-column law pays the original coefficient cut. Conditional independence of \(\widehat b_d(t),\widehat\nu(t),J_d(t)\) on these rows has no justification. Distinct lags remain functions of one orbit.

### Transfer through the original hinge

For R273, use terminal negative bulk \(N\) including ties and excluding the mark, \(A_N=P_N|_{\operatorname{ran}Q_+}\), \(q_N=P_NQ_+e_0\), \(R_\xi=(A_NA_N^*+\xi I)^{-1}\). The mark, threshold and prefix enter with their original signs in
\[
 H=\langle \xi P_NA_b-A_b(0)q_N,R_\xi v_N\rangle
 -\langle\theta\mathbf1+|x_{a_0}|+\Omega,v\rangle
 +\langle Q_+\delta_b,A_N^*R_\xi v_N\rangle .
\]
Both legs use \(\xi=G^2/T\). Keep the ordinary \([0,G^3/T)\) window including zero, the marked \((G/T,G^2/\sqrt T)\) window (\(q_N\) annihilates the zero atom), and \(\|\delta_b\|/(2\sqrt\xi)=O(N_T/G)\). [R273 marked transfer](gpt-augmented-negative-receiver-273.md)

For R272 use \(r=G/T,\tau=G/\sqrt T,\rho=T^{-2}G^{-2},\rho_0=T^{-3}G^{-4}\), \(C_b=KPM_bP\) with true marked slope and negative bulk ties. Write \(D_2=(I-C_b)^2,\ P_r=\mathbf1_{[0,r^2]}(D_2^*D_2)\), \(w=Pv,\ w'=(I-L_\rho)w,\ v_o=L_\tau w',\ t_r=(I-P_r)w'\). Retain the signed bracket
\[
 -m_I\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_{a_0+1},t_r\rangle
 = H+O(N_TG^{-1/4}+T^{-5/4}).
\]
Keep the smoothed input \(KL_\tau K\delta_{3T}\), low donor at \(T^{-3/4}\sqrt G\), original exceptional high donor, and central binomial polynomial on \(|k-T/2|\le\sqrt{T\log T}\). Use \(m_I\|\delta_b-((I+C_b)/2)^T\delta_{3T}\|=o(N_T)\) (time power), or the matching smooth signed activity on \(w'-t_r\). Drift uses \(w-t_r\), including pre-\(3T\) drift. Split unpaid marked and bulk increments before \(K\) with time powers \(b-1-t\) including zero. The actual signed adjoint prefix and matching adjoint payments are required on the first rectangle. Under the inherited premises the honest affine defect vanishes and the static Abel price is \(O(1+G^2)\).

Both Schur-coupled exterior legs in \(\mathcal S_{270}\) are needed. Apply the small real left Gram projection on \((0,T^{-1/2})\) before coupling and retain the original right cut \((0,T^{3/2}G^2]\). Bilinear transposes give both marked linear terms and the marked quadratic. With \(b_*=T^{3/4}G\), keep \(1/(1+\kappa^2)\) through \(|\kappa|\le\sqrt{b_*}\) with its unit atom, and \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\). Keep the exterior diagonal \(-\Im(x_E^{\mathsf T}A_E^{-1}v_E)\), recentering \((1-j_*^*M_bj_*)\langle j_*,v\rangle\), and signed baseline \(+\rho\Im(h'^{\mathsf T}R_0v)\). The flux substitutions spend the one original hinge ledger. No independent sign for an exterior leg follows. The growing-energy branch, ordered Jacobi and ordinary prime theta limit remain open. [R272 bracket](gpt-signed-annulus-defect-pairing-272.md) · [R282 transfer audit](gpt-independent-audit-282.md)

## Receipts, dependence and ranked next test

The frozen study report hashes to **9ae9008e396cecc857e03e12f9d050326ef6ffe3073c1d76294636c567ecd879**. Its checker hashes to **56eb6e1dcc736540f7c39091007e9015986f6a1b989ccc07a2ee6607ead5adad**. The inventory check covered all **319** frozen input files, including the four named R282 drafts, the R282 acceptance and coordinator record, and both mission files with their 19 distinct cited paths. The copied inflight manifest has SHA-256 **ddbcf3ee1ca62e0d7d5bc80d5ed8c966b466863e86aeb51509786affa77a2114**. The original execution manifest outside the isolate supplies the later inventory and resume receipt. All mathematical reads in the checks use the isolate.

**Execution order.** Times below are UTC on 2026-11-29. The R282 study, blind and mathematical CLI streams were terminal before the before-snapshot at 20:36:41.610336. The R283 snapshot identifies one selected lane. Its comparison is assessed, with an empty machine candidate-ID list for this call and the shared candidate explicitly named in the text. Other overlap and timing remain unknown. The ordering below comes from original execution records.

| Stage | Request | CLI thread observed | Rollout task start | Rollout completion |
|---|---|---|---|---|
| R283 study | 20:36:41.773819 | 20:36:41.981146 | 20:36:43.161 | 20:50:20.994 |
| Fresh blind review | 20:51:03.653205 | 20:51:03.869317 | 20:51:05.216 | 20:51:59.841 |
| Same-thread mathematics | 20:52:10.719606 | 20:52:11.046728 | 20:52:12.190 | Current reporting turn |

The investigator ran as **01a22906-32f0-7711-8873-21b6d8c40b1c**, turn **01a22906-37fe-7310-9fdd-892f26a7b6e2**. The reviewer ran as **01a22913-59cb-7b22-8b8c-699bebf24969**, blind turn **01a22913-5f75-7d91-a74c-1b4c2eabf669** and mathematical turn **01a22914-6515-7101-99eb-c082a9b9d9a2**. All three turn contexts record gpt-6.2-astra / high. The two completed CLI stages exited 0 and agreed with their rollout terminal messages. The blind read-only prefix had zero tool calls and its saved final bytes hash to **05e9aeffddf824b20a6d46e957728ba09d7b00ffcc81ee01f8a2a7c3dad5f00c**. The detailed audit resumed with workspace write access. The exact study, blind and math prompt hashes are respectively **a513fc68f2b660be19b19ae1b6ae82b1a455121ca15541e9dc4cd42ea822c986**, **ab6975e870c57cb98138cc34d6dfe7676dbaadd20481e3e000a45a7e81ddd9ff**, and **6ce564f31623a911f81f7e008847a506c226516c86eb33d51c3d87059565cd78**. Each submitted prompt was compared to its user item within the corresponding rollout turn. [Frozen blind assessment](../coordination/drafts/round-283-blind-assessment.md)

**Official replays.** The R282 archive reproduced in 6,793 bytes and ten records, SHA-256 **0232b2420fd210e197368aa55425fcd234722437d598bd85d8120f5f90df7804**. The declared R283 interval replay reproduced in 10,572 bytes and ten records, SHA-256 **e17d63ce151f7772fb3d6ba7f60450ccd2dded33f8d34d159e4e550feb704958**. The declared Pandoc parse reproduced 160,109 bytes, SHA-256 **38af51cb5c5db8756046f78cd77c6b27058e888aff4e01e01276351652cae0a1**. The provenance block also checks the saved successful coordinator replay outputs. Prior inherited replay receipts are evidence at their recorded scope.

**Independent finite controls.** The third block imports the pinned earlier orbit constructor and earlier sign-projector routine. It verifies both zero-start trajectories with a rebuilt dense Paley convolution, recomputes the true time and height gates, finite matched fractions, charge, row identities and signed cuts, and solves the narrow projection in normalized **even reflection coordinates**. It checks the archived deleted displacement against the other classes, rebuilds the ordered products directly, and constructs the Fourier cells from the physical column pair against a separate transform of the shifted integer symbols. It compares both marginals, the zero atom, the two line prices, the lagged mean and mixed products, and the irregular cell deletion. There were 44 retained donor–lag sites for the finite per-lag strip comparisons. For these small primes the verified warm upper price is \(1/((1-\kappa')nT)\), improving to \(2/(nT)\) when the endpoint error is at most half the change. In the asymptotic proof \(\kappa'\le1/2\) eventually. The independently reconstructed scalar radii are below \(10^{-50}\). The interval identities require zero containment and absolute size below \(10^{-50}\). The 210 reconstructed scalar observables on ten allocations overlap the saved rounded enclosures at 1024 bits. The official run and independent calculation share earlier physical and numerical components. Their agreement tests the new constructions on those inputs.

| Finite control | Observation in raw units |
|---|---|
| \(p=13,\eta=3/1000,M=2\) | \(X_\Xi=0.1193223,\ P_M^*=0.0064299,\ \mathcal V=0.1667301\). The bare excess is positive and the slack-corrected excess is \(-0.0538377\). The omitted sum is \(+0.1193223\). |
| \(p=97,\eta=1/200,M=2\) | The original \(X_\Xi\) is negative. All-positive-\(Z\) distinct sum \(0.75842422\) after deleting \(\{0,\pm1\}\) uses a different selector. The retained capped mixed sum is \(-0.05491684\). |
| \(p=97,\eta=1/200,M=4\) | The clipped Schur field has zero positive receiver rows. The physical field has two. The frozen capped observation is zero. |
| \(p=53,\eta=1\), both \(M\) | Empty receivers have zero charge and zero observations. |

All archived signed rectangles are empty. None of the tested physical fields has a positive wrong-sign priced square on \(S\). The illustrated Schur entry cutoff is \(\min(1/T,\max_{h\ne i}|G^\circ_{hi}|/2)\), with the archived largest-displacement deletion. The finite mixed leg uses \(q=\min(a_0,2)\), lags \(1,q\), \(\mathcal D=\mathcal T=\{0,\pm1\}\) and extra cells \((2,\pm2)\). In seven allocations \(q=1\), so only three exercise distinct lag indices. The asymptotic argument uses the growing \(a_0/G\) window and its own coefficient threshold. These finite checks supply neither a uniform rate nor a sign on a qualifying family. The four earlier drafts enter only through the claims derived above. No additional finite examples from those drafts are needed for the conclusion.

**1. Bound the retained signed excess for the actual separated means.** Fix \(q=\lfloor a_0/G\rfloor\), the original Schur-positive \(\nu\), and the early and late means of (9). In (10) delete the cyclic interval of radius \(\lfloor T^{3/2}/G\rfloor\) in each variable, with no extra cells. Prove
\[
 \limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
 N_T^{-1}[Y_{\rm rem}-P_M^*]_+=0 .
\]
By (12) this would pay R282's exact slack-corrected test and exclude a decision-size hinge on the stated critical class. A genuine positive iterated excess would transfer back to the same observable with its original slack. The missing estimate is the signed correlation between the two actual lag sources, the frozen receiver transform and the two-shift kernel on the surviving cells.

### Execution provenance

Run the three blocks from the frozen isolate with `/Users/lyuyuwei/Paley/.venv/bin/python -B -`. All subprocess output is held in memory.

~~~python
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json, re

def data(path):
    return json.loads(Path(path).read_bytes())

def verified(ref):
    raw = Path(ref['path']).read_bytes()
    assert sha256(raw).hexdigest() == ref['sha256'], ref['path']
    return raw

def events(path):
    return [json.loads(line) for line in Path(path).read_bytes().splitlines() if line.strip()]

def started(row):
    return row['type'] == 'event_msg' and row['payload']['type'] == 'task_started'

def epoch(stamp):
    return datetime.fromisoformat(stamp.replace('Z', '+00:00')).timestamp()

frozen = data('coordination/round-283-inflight.json')
# Only this external execution manifest supplies the post-copy inventory and resume receipt.
run = data('/Users/lyuyuwei/Paley/coordination/round-283-inflight.json')
s = Path(frozen['scratch_local'])
assert s / 'isolate' == Path.cwd()
lane, = frozen['lanes']
review = run['independent_review']
blind, math = review['blind_stage'], review['math_stage']
sid, rid = lane['codex_thread_id'], review['codex_thread_id']
assert sid == '01a22906-32f0-7711-8873-21b6d8c40b1c'
assert rid == '01a22913-59cb-7b22-8b8c-699bebf24969'
assert len({sid, rid, frozen['coordinator_chat']}) == 3
inputs = {r['path']: r['sha256'] for r in review['math_inputs']}
assert len(inputs) == len(review['math_inputs']) == 319
for ref in review['math_inputs']:
    verified(ref)
dispatch = data(s / 'dispatch.json')
for key in ('mission','brief'):
    assert lane[key] == dispatch[key]
for key in ('coordinator','accepted_checkpoint','preserved_hold','pre_dispatch_dependency_assessment',
            'shared_obligations_before','supplements','unreviewed_calculations'):
    assert frozen[key] == dispatch[key]
    for ref in dispatch[key] if isinstance(dispatch[key], list) else [dispatch[key]]:
        verified(ref)
mission, brief = (verified(lane[k]) for k in ('mission','brief'))
refs = re.findall(rb'^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$', mission + b'\n' + brief, re.M)
refs.append(re.search(rb'Coordinator record: (\S+)\nRecord SHA-256: (\w+)', mission).groups())
assert len(dict(refs)) == len(set(refs)) == 19
for path, digest in refs:
    assert inputs[path.decode()] == digest.decode()
report = verified(lane['report']).decode()
for ref in lane['output_artifacts'] + [lane['final_events'], blind['events']]:
    verified(ref)
study_prompt, blind_prompt, math_prompt = [verified(stage['prompt']).decode() for stage in (lane, blind, math)]
assert study_prompt.endswith((mission+b'\n'+brief).decode())
base = Path('research/gpt-independent-audit-282.md').read_text().split('\n### Class, floors and signed time payment',1)[1].split('\n## Receipts, dependence and ranked next test',1)[0]
def visible(txt):
    return '\n'.join(line for line in txt.splitlines() if not line.lower().startswith(
        ('author:', 'thread:', 'coordinator:', 'agent research assessment')))
assert blind_prompt.split('--- New study ---\n\n',1)[1] == visible(report)+'\n\n--- Mathematical baseline ---\n\n'+visible(base)+'\n'
for name, digest in data(s/'pending-drafts.json').items():
    assert name not in inputs and not Path(name).exists()
    for txt in (report,study_prompt,blind_prompt,math_prompt):
        assert Path(name).name not in txt and digest not in txt

def split_turns(path, ident):
    rows = events(path)
    meta = next(x['payload'] for x in rows if x['type']=='session_meta')
    assert (meta['id'],meta['source'],meta['cli_version']) == (ident,'exec','0.171.0-alpha.13.2')
    cuts = [i for i,x in enumerate(rows) if started(x)]
    return [rows[i:j] for i,j in zip(cuts,cuts[1:]+[len(rows)])]

st, = split_turns(lane['rollout_local'],sid)
bt, mt = split_turns(blind['rollout_local'],rid)[:2]
times = []
for stage, label, ident, turn, prompt in [(lane,'study',sid,st,study_prompt),
        (blind,'blind',rid,bt,blind_prompt),(math,'math',rid,mt,math_prompt)]:
    turn_id = turn[0]['payload']['turn_id']
    context = next(x['payload'] for x in turn if x['type']=='turn_context' and x['payload']['turn_id']==turn_id)
    assert (context['model'],context['effort']) == ('gpt-6.2-astra','high')
    if label != 'study':
        assert Path(context['cwd']).resolve() == Path.cwd()
        assert context['sandbox_policy']['type'] == {'blind':'read-only','math':'workspace-write'}[label]
    else:
        assert turn_id == lane['launch_evidence']['turn_id']
    submitted = [c['text'] for x in turn if x['type']=='response_item' and x['payload'].get('role')=='user'
                 for c in x['payload']['content'] if c['type']=='input_text']
    assert submitted.count(prompt) == 1
    cli = events(s/(label+'.events.jsonl'))
    assert [e['thread_id'] for e in cli if e['type']=='thread.started'] == [ident]
    times += [stage['requested_utc_epoch'],stage['thread_started_observed_utc_epoch'],epoch(turn[0]['timestamp'])]
    if label != 'math':
        end, = [x for x in turn if x['type']=='event_msg' and x['payload']['type']=='task_complete']
        last = [x['item']['text'] for x in cli if x.get('item',{}).get('type')=='agent_message'][-1]
        assert end['payload']['turn_id']==turn_id and end['payload']['last_agent_message']==last
        assert cli[-1]['type']=='turn.completed' and int((s/(label+'.exit')).read_text())==0
        times.append(epoch(end['timestamp']))
        if label == 'study':
            assert all(ref['sha256'] in last for ref in [lane['report'],*lane['output_artifacts']])
        else:
            assert {x['payload']['type'] for x in turn if x['type']=='response_item'} <= {'message','reasoning','additional_tools'}
            assert {x['item']['type'] for x in cli if 'item' in x} <= {'agent_message','reasoning','error'}
            assert (last.rstrip()+'\n').encode()==verified(blind['frozen_prefix'])
    print(label,ident,turn_id,turn[0]['timestamp'],sha256(prompt.encode()).hexdigest())
before = data(frozen['shared_obligations_before']['path'])
assert before['call_ids']==[lane['call_id']] and before['coordinator_sha256']==frozen['coordinator']['sha256']
prior = data('coordination/round-282-inflight.json')
for a in [prior['lanes'][0],prior['independent_review']['blind_stage'],prior['independent_review']['math_stage']]:
    cli = events(a['events_local'])
    assert cli[-1]['type']=='turn.completed'
    end_time = a.get('completed_utc', a.get('actual_completed_utc'))
    ends=[r for r in events(a.get('rollout_local') or prior['independent_review']['blind_stage']['rollout_local'])
          if r['type']=='event_msg' and r['payload']['type']=='task_complete' and r['timestamp']==end_time]
    terminal,=ends
    assert terminal['payload']['last_agent_message']==[e['item']['text'] for e in cli if e.get('item',{}).get('type')=='agent_message'][-1]
    assert epoch(end_time) < epoch(before['captured_at_utc'])
times.insert(0,epoch(before['captured_at_utc']))
assert all(x<y for x,y in zip(times,times[1:]))
for ref in data(s/'coordinator-study-replays.json'):
    assert ref['exit_code']==0
    verified(ref['output'])
    if 'frozen_reference' in ref:
        assert verified(ref['frozen_reference'])==verified(ref['output'])
print(len(inputs),'frozen input hashes;',len(set(refs)),'mission references; order verified')
~~~

### Official replay

~~~python
import json, subprocess
from pathlib import Path
from hashlib import sha256
python = '/Users/lyuyuwei/Paley/.venv/bin/python'
def replay(cmd):
    return subprocess.run(cmd,check=True,stdout=subprocess.PIPE).stdout
root = Path.cwd()
scratch = root.parent
old, = (root/'research').glob('paley-282-*-check.py')
ref, = (root/'research').glob('paley-282-*-interval.jsonl')
raw = replay([python,'-B',str(old)])
assert raw == ref.read_bytes()
print('R282',len(raw),len(raw.splitlines()),sha256(raw).hexdigest())
jobs = json.loads((scratch/'new-study-replays.json').read_text())
receipts = json.loads((scratch/'coordinator-final-study-replays.json').read_text())
assert {x['name'] for x in receipts} == {x['name'] for x in jobs} | {'pandoc'}
for receipt in receipts:
    cmd, = receipt['commands']
    if cmd[0]=='.venv/bin/python':
        job, = [j for j in jobs if j['name']==receipt['name']]
        assert job['command']==cmd and job['frozen_reference']==receipt['frozen_reference']['path']
        cmd=[python,*cmd[1:]]
    raw=replay(cmd)
    if 'frozen_reference' in receipt:
        assert raw==Path(receipt['frozen_reference']['path']).read_bytes()
    else:
        assert json.loads(raw)['blocks']
    assert raw==Path(receipt['output']['path']).read_bytes()
    assert sha256(raw).hexdigest()==receipt['output']['sha256']
    print(receipt['name'],len(raw),sha256(raw).hexdigest())
lane,=json.loads(Path('coordination/round-283-inflight.json').read_text())['lanes']
for ref in [lane['report'],*lane['output_artifacts']]:
    assert sha256(Path(ref['path']).read_bytes()).hexdigest()==ref['sha256']
~~~

### Independent finite reconstruction

~~~python
from fractions import Fraction
from math import isqrt
from pathlib import Path
from runpy import run_path
import json
from flint import arb, acb, arb_mat, ctx

ctx.prec = 1024
zero, one, tol = arb(0), arb(1), arb('1e-50')
def strict(x,y):
    if x>y:
        return True
    assert x<=y, (x,y)
    return False
def near(x):
    assert x.contains(0) and abs(x)<tol, x
def small_le(x,y):
    assert x<y+tol
def dot(a,b):
    return sum((x*y for x,y in zip(a,b,strict=True)),zero)
def norm(a):
    return dot(a,a).sqrt()
def col(a):
    return arb_mat([[x] for x in a])
def eye(n):
    return arb_mat([[int(i==j) for j in range(n)] for i in range(n)])
def ld(suffix):
    return next(Path('research').glob(suffix))
def rows(path):
    return [json.loads(l) for l in path.read_text().splitlines()]

# The prior interval orbit and verified sign-projector are the only imported numerical
# constructors. All receiver, donor, lag and Fourier observables below are rebuilt.
build = run_path(str(ld('paley-279-*-check.py')))['setup']()
project = run_path(str(ld('paley-281-*-check.py')))['projector']
def inspect(rec, old):
    p,M,eta = (rec[k] for k in ('p','M','eta'))
    assert (p,M,eta)==tuple(old[k] for k in ('p','M','eta'))
    n=(p-1)//2
    T=next(t for t in range(1,n+1) if t**3>=n)
    a,b,G=isqrt(T),4*T,arb(T+2).log()
    ell=(2+G).log()
    s=build(dict(p=p,eta=eta,T=T))
    gen=next(k for k in range(2,p) if len({pow(k,j,p) for j in range(2*n)})==2*n)
    sym=[pow((1-pow(gen,2*j,p))%p,n,p) for j in range(n)]
    sym=[-1 if x==p-1 else x for x in sym]
    ker=[x.real for x in acb.dft(sym,inverse=True)]
    K=arb_mat([[ker[(i-j)%n] for j in range(n)] for i in range(n)])
    def apply(f):
        return list(K*col(f))
    x,y=s['x'],s['z']
    for warm,traj in ((False,x),(True,y)):
        assert all(v==0 for v in traj[0])
        for t in range(b):
            phi=[(traj[t][0]**2+4).sqrt()]+[
                (v**2+4*one/(n*T)).sqrt() if warm else abs(v) for v in traj[t][1:]]
            for prev,nxt,force in zip(traj[t],traj[t+1],apply(phi)):
                near(2*nxt-prev-force)
    C,c,A=s['cold'],s['warm'],s['neg']
    rat=Fraction(eta)
    theta=arb(rat.numerator)*(b-a)/(rat.denominator*arb(n).sqrt())
    U=[end-start for end,start in zip(A[b],A[a])]
    whole=[sum((C[t][j]+c[t][j] for t in range(a+1,b)),zero)/(b-a-1) for j in range(n)]
    alpha=one.min(arb(T).sqrt().sqrt()/(1+norm(whole)))
    W=[sum((C[t][j]+c[t][j] for t in [*range(a),*range(b-a,b)]),zero)+a*alpha*whole[j] for j in range(n)]
    g=[(-x[b][i]-abs(x[a][i])-sum(c[t][i] for t in range(a+1,b))-theta).max(zero) if i else zero for i in range(n)]
    H=norm(g)
    S=[i for i,val in enumerate(g) if strict(val,zero)]
    v=[val/H for val in g] if S else [zero]*n
    flat=max(abs(val) for val in ker)*arb(n).sqrt()
    t0=one/(T*G**2)
    t1=t0.max(2*flat*dot(A[b],A[b])/(theta*arb(n).sqrt()))
    u0=[val if not strict(val,t0) else zero for val in A[b]]
    u2=[val if strict(val,t1) else zero for val in A[b]]
    diff=[u-l-h for u,l,h in zip(U,u0,u2)]
    excess=[(-val).max(zero) for val in diff]
    budget=theta*arb(n).sqrt()/(4*flat)
    # Exact simplex threshold via max of the prefix-average candidates.
    descending=sorted(excess,key=lambda val:float(val.mid()),reverse=True)
    level=zero
    for j in range(1,n+1):
        level=level.max((sum(descending[:j],zero)-budget)/j)
    B=[(val-level).max(zero) for val in excess]
    F=[d+bb for d,bb in zip(diff,B)]
    KB=apply(B)
    q0,q1=one/(M**3*T),M/(4*arb(T).sqrt())
    m=[val/d if strict(abs(val),q0) else zero for val,d in zip(F,diff)]
    pool=[not strict(w,M**3*abs(u)) for w,u in zip(W,U)]
    ht=[-x[b][j] if j in S else abs(U[j]) for j in range(n)]
    E=[j for j in range(n) if pool[j] and strict(ht[j],q0) and not strict(ht[j],q1)]
    high=[j for j in range(n) if pool[j] and strict(ht[j],q0.max(q1))]
    mask=[m[j] if j in E else zero for j in range(n)]
    bad=[strict(w,G**3*abs(z)) for w,z in zip(W,F)]
    X=[j for j in range(n) if pool[j] and bad[j] and strict(m[j],one/G)
       and strict(U[j],zero) and strict(u2[j],zero) and not strict(u2[j],M*t1)
       and not strict(A[a][j],M**3*u2[j]/G**2)]
    assert not X
    corr=apply([m[j]*u2[j] if j in X else zero for j in range(n)])
    lag=int((arb(T).sqrt()/G).floor().unique_fmpz())
    J=max(1,int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    beta=[zero]*n
    for i in S:
        assert all(x[t][i]<=0 for t in range(a+1,b))
        for t in range(a+1,b-lag):
            if strict(G**2*ht[i]/arb(T).sqrt(),abs(x[t][i])) and strict(
                  ht[i]/G,sum(abs(x[t+j][i]) for j in range(J))/J):
                beta[i]+=y[t][i].max(zero)
    lo,hi=one/(T*ell**6),ell**2/arb(T).sqrt().sqrt()
    D=[(g[j]+theta+beta[j] if j in S else U[j]) if not strict(ht[j],hi)
       and (j in S or strict(ht[j],lo)) else zero for j in range(n)]
    height=[ht[j] if j in S and not strict(ht[j],hi) or
            j not in S and strict(ht[j],lo) and not strict(ht[j],hi) else zero for j in range(n)]
    pi=[zero]*n
    yadj=[zero]*n
    j0=delta_gate=cut=total_b=matched=defect=rem=zero
    for i in S:
        r=ht[i]
        R=theta
        while r>=2*R:
            R*=2
        h=q0.max(M**2/(T*arb(T).sqrt()*R**2))
        band=[not failed and strict(abs(val),q0) and not strict(abs(val),h) for failed,val in zip(bad,F)]
        gate=[val if keep else zero for val,keep in zip(m,band)]
        line=[K[i,j] for j in range(n)]
        deep=dot(line,[(1-t)*u for t,u in zip(gate,u2)])
        bi=theta-KB[i]+deep
        di=corr[i] if not strict(r,M*theta) else zero
        pi[i]=bi+beta[i]-di
        small_le(beta[i]+theta/4,pi[i])
        th=theta+dot(line,u2)-KB[i]
        near(-dot(line,[t*u for t,u in zip(gate,U)])-bi+dot(line,[t*u for t,u in zip(gate,u0)])
             +dot(line,[val if keep else zero for val,keep in zip(F,band)])+th)
        near(-dot(line,F)-th+dot(line,U)-dot(line,u0)+theta)
        raw=[-val*d for val,d in zip(line,D)]
        parts=[val if not strict(r*hj,ell/T) else zero for val,hj in zip(raw,height)]
        ad=[t.max(zero) for t in parts]
        fav=[(-t).max(zero) for t in parts]
        aa,nn=sum(ad,zero),sum(fav,zero)
        pp,mm=dot(gate,ad),dot(gate,fav)
        frac=(pp/aa if strict(aa,zero) else one).min(mm/nn if strict(nn,zero) else one)
        frac=frac.min(one-one/(2*arb(M).sqrt())).min((bi+beta[i])/(theta+beta[i]))
        rho=bi+beta[i]-frac*(theta+beta[i])
        base=sum((parts[j]*m[j] for j in range(n) if pool[j]),zero)
        j0+=v[i]*base
        delta_gate+=v[i]*(pp-mm-base-di)
        cut+=v[i]*(dot(raw,gate)-dot(parts,gate))
        total_b+=v[i]*bi
        matched+=frac*v[i]**2
        defect+=v[i]*frac*(aa-nn-g[i]-theta-beta[i])
        rem+=v[i]*(pp-mm-frac*(aa-nn)-rho)
        yadj=[t+v[i]*kj*mj for t,kj,mj in zip(yadj,line,gate)]
    k=[(val-sum(yadj,zero)/n-kval)/2 for val,kval in zip(yadj,apply(yadj))]
    ret=dot(yadj,u0)
    jm=-dot(D,k)-dot(v,beta)-total_b+ret
    lift=dot(D,[val-w for val,w in zip(yadj,k)])
    P=dot(v,pi)
    near((1-matched)*jm-(rem+ret+lift+cut+defect+matched*(H-jm)))
    near(H+P-j0-ret-(H-jm)-lift-cut-delta_gate)
    Aop=K+eye(n)
    def sub(I,J):
        return arb_mat([[Aop[i,j] for j in J] for i in I])
    sch=sub(E,E)
    if high:
        ext=-sub(high,high).solve(sub(high,E))
        sch+=sub(E,high)*ext
    # Work on normalized reflection orbits rather than the full E eigenspace.
    reps=sorted({min(i,(-i)%n) for i in E})
    V=arb_mat([[one/arb(len({j,(-j)%n})).sqrt() if i in {j,(-j)%n} else zero
                for j in reps] for i in E])
    small=V.transpose()*sch*V
    pr=project(small,(arb(M+2).log()/M)**2)
    w=pr*V.transpose()*col([D[i] for i in E])
    ue=V*(eye(len(reps))-small*pr).solve(w)
    u=[zero]*n
    for i,val in zip(E,ue): u[i]=val
    if high:
        for i,val in zip(high,ext*ue): u[i]=val
    for i,wi in zip(E,V*w): near(apply(u)[i]+wi)
    mean=sum(mask,zero)/n
    gram=K*arb_mat([[(mask[i]-mean)*K[i,j] for j in range(n)] for i in range(n)])
    cutoff=(one/T).min(max(abs(gram[i,j]) for i in range(n) for j in range(n) if i!=j)/2)
    ds=[sum((u[j]*v[(j+d)%n]*gram[j,(j+d)%n] for j in range(n)),zero) for d in range(n)]
    removed=old['removed']
    assert len(removed)==int((arb(T).sqrt().sqrt()**3/G).floor().unique_fmpz())
    for d in removed:
        for e in range(n):
            if e not in removed and S and min(d,(-d)%n)!=min(e,(-e)%n):
                assert abs(ds[d])>abs(ds[e])
    xi={e%n for e in range(-lag,lag+1)}
    assert sorted(xi)==rec['Xi']
    psi=[m*u0j for m,u0j in zip(mask,U)]
    Z=[-val for val in apply(psi)]
    nu=[zero]*n
    flux=slack=omitted=kept=abs_om=tv=zerr=Zerr=capped=wrong=wrong2=plain=plaincut=zero
    for i in S:
        terms=[u[j]*gram[j,i] if i!=j and (i-j)%n not in removed
               and not strict(abs(gram[j,i]),cutoff) else zero for j in range(n)]
        z=sum(terms,zero)
        t=g[i]+pi[i]
        charge=v[i]*pi[i]
        row_sl=v[i]*((z.max(zero)-pi[i])**2/pi[i]+2*(-z).max(zero))
        flux+=v[i]*z
        slack+=row_sl
        omega=v[i]/pi[i] if strict(z,zero) else zero
        nu[i]=v[i]/z.max(t) if strict(z,zero) else zero
        small_le(nu[i],omega)
        small_le(nu[i]*H,one)
        capped+=nu[i]*z*z
        zerr+=v[i]*abs(z-t)
        Zerr+=v[i]*abs(Z[i]-t)
        row_in=row_out=zero
        for j,left in enumerate(terms):
            for l,right in enumerate(terms):
                pair=omega*left*right
                if (l-j)%n in xi:
                    row_out+=pair
                    abs_om+=abs(pair)
                else:
                    row_in+=pair
        near(row_out+row_in-charge-row_sl-2*v[i]*(z-pi[i]))
        tv+=abs(row_in-charge-row_sl-2*H*v[i]**2)
        kept+=row_in
        omitted+=row_out
        if strict(Z[i],zero):
            weights=[psi[j]*K[i,j] for j in range(n)]
            plain+=v[i]/pi[i]*Z[i]**2
            plaincut+=v[i]/pi[i]*sum(weights[j]*weights[l] for j in range(n) for l in range(n)
                                     if (l-j)%n not in {0,1,n-1})
        else:
            wrong+=v[i]*abs(Z[i])
            wrong2+=v[i]*Z[i]**2/pi[i]
    near(kept+omitted-P-slack-2*(flux-P))
    small_le(tv,2*zerr+abs_om)
    small_le(abs(capped-P-H),2*zerr)
    small_le(abs(kept-P-slack-2*(capped-P)),abs(omitted)+2*zerr)
    assert sum(strict(val,zero) for val in nu)==rec['positive_schur']
    assert sum(strict(Z[i],zero) for i in S)==rec['positive_physical']
    q=min(a,2)
    lags=[[mask[j]*(x[a-k][j]-x[b-k][j]) for j in range(n)] for k in range(1,q+1)]
    avg=[sum(z,zero)/q for z in zip(*lags)]
    def mixed(f,h):
        return dot(nu,[v*w for v,w in zip(apply(f),apply(h))])
    near(mixed(avg,avg)-sum(mixed(f,h) for f in lags for h in lags)/q**2)
    strip_tests=0
    for k,lagrow in enumerate(lags,1):
        small_le(norm([t-u for t,u in zip(lagrow,psi)]), 2*M**3*norm(U)/q + 4*arb(2*q).sqrt())
        errvec=[sum((C[end][j]+abs(x[end-k][j]-x[end][j])+abs(y[end-k][j]-x[end-k][j]) for end in (a,b)),zero) if j in E else zero for j in range(n)]
        small_le(norm(errvec),2*M**3*norm(U)/q+4*arb(2*q).sqrt()+2*arb(2*b).sqrt()/arb(T).sqrt())
        kp=one/G.sqrt().sqrt()
        lost=[j for j in E if j and abs(U[j])>0 and strict(errvec[j],kp*abs(U[j]))]
        small_le(kp*norm([U[j] for j in lost]),norm(errvec))
        for j in E:
            for end in [a,b]:
                small_le(sum(C[t][j] for t in range(end-q,end)),W[j])
            near(U[j]+x[b][j]-x[a][j]-C[b][j]+C[a][j])
            err=sum((C[end][j]+abs(x[end-k][j]-x[end][j])+abs(y[end-k][j]-x[end-k][j]) for end in (a,b)),zero)
            if j and strict(abs(U[j]),zero) and err<=kp*abs(U[j]):
                strip_tests+=1
                assert kp<1
                small_le(abs(x[b-k][j]-x[a-k][j]+U[j]),kp*abs(U[j]))
                small_le(abs(y[b-k][j]-y[a-k][j]+U[j]),kp*abs(U[j]))
                endpoint=b if U[j]>0 else a
                for traj in (x,y): small_le(traj[endpoint-k][j],-(1-kp)*abs(U[j]))
                small_le(U[j]*(C[b-k][j]-C[a-k][j]),zero)
                small_le(U[j]*(c[b-k][j]-c[a-k][j]),one/((1-kp)*n*T))
                if err<=abs(U[j])/2:
                    small_le(U[j]*(c[b-k][j]-c[a-k][j]),2*one/(n*T))
    def spectral(f,h):
        # Build each cell from the physical column product. Verify the symbol phase
        # separately, then compare the two marginals to the direct physical sums.
        wh=acb.dft(nu)
        price=sum(nu,zero)*norm(f)*norm(h)/n
        freqs=[acb(0) for _ in range(n)]
        kernels=[acb.dft([sym[k]*sym[(k+t)%n] for k in range(n)]) for t in range(n)]
        kept=acb(0)
        for d in range(n):
            physical=[ker[j]*ker[(j-d)%n] for j in range(n)]
            Jd=[z.conjugate() for z in acb.dft(physical)]
            bpair=[f[j]*h[(j+d)%n] for j in range(n)]
            line=acb(0)
            for t,bhat in enumerate(acb.dft(bpair)):
                near(Jd[t]-kernels[t][d]/n)
                if t: small_le(abs(Jd[t]),2*arb(p).sqrt()/n)
                else: near(Jd[t]-int(d==0)+one/n)
                cell=bhat.conjugate()*wh[t]*Jd[t]/n
                freqs[t]+=cell
                line+=cell
                if d not in (0,1,n-1) and t not in (0,1,n-1) and (d,t) not in ((2,2),(2,n-2)):
                    kept+=cell
            direct=sum((nu[i]*dot(bpair,[physical[(i-j)%n] for j in range(n)]) for i in S),zero)
            near(line-direct)
            absolute=sum((nu[i]*dot(list(map(abs,bpair)),[abs(physical[(i-j)%n]) for j in range(n)]) for i in S),zero)
            small_le(absolute,flat**2*price)
        image=[v*w for v,w in zip(apply(f),apply(h))]
        for val,wt,ft in zip(freqs,wh,acb.dft(image)):
            near(val-wt*ft.conjugate()/n)
            small_le(abs(val),price)
        near(sum(freqs)-mixed(f,h))
        near(kept.imag)
        return kept.real
    values=dict(charge=P, original_flux=flux, original_X=kept, original_omitted=omitted,
        original_slack=slack, exact_excess_with_cut=kept-P-slack, residual_variation=tv,
        omitted_absolute=abs_om, capped_schur=capped, capped_physical=mixed(psi,psi),
        weighted_schur_error=zerr, weighted_physical_error=Zerr, wrong_linear=wrong,
        wrong_square=wrong2, physical_positive_square=plain, physical_positive_distinct=plaincut,
        lag_average=mixed(avg,avg), lag_mixed=mixed(lags[0],lags[-1]),
        physical_two_shift_kept=spectral(psi,psi), lag_mixed_kept=spectral(lags[0],lags[-1]),
        lag_average_kept=spectral(avg,avg))
    for key,val in values.items():
        if rec[key]=='0': near(val)
        assert val.rad()<tol and arb(rec[key]).overlaps(val), (p,M,key)
    return len(S),len(values),strip_tests

r283,r282=rows(ld('paley-283-*-interval.jsonl')),rows(ld('paley-282-*-interval.jsonl'))
results=[inspect(new,old) for new,old in zip(r283,r282,strict=True)]
assert len(results)==10 and sum(count==0 for count,_,_ in results)==2
print('Allocations',len(results),'empty',sum(count==0 for count,_,_ in results),
      'reconstructed interval observables',sum(k for _,k,_ in results),
      'retained donor-lag sites',sum(k for _,_,k in results))
~~~
