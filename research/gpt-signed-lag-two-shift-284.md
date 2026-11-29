# R284 · Which cold occupation can drive the signed two-shift excess?

**Investigator verdict: inconclusive on the uniform payment.** The two actual lag blocks admit a signed reduction to cold forcing on bulk sites outside the hinge where the original occupation statistic \(W\) is bounded by a constant. The mark and all sites above that cutoff can be eliminated together. The cost is \(O_{\eta,\varepsilon}(T^{5/28})\) for this spatial projection, before the separate lag-endpoint and arithmetic errors. The projection accounts for cancellations between the excluded sites and the rest of the orbit. Simply setting their forcing to zero has a different cost.

The unpaid term is (10) below. Its time weights come from the late lag block, its signed test from the early block and the original Schur-positive receiver. An upper payment would rule out a decision-size critical family. I have neither that payment nor a qualifying family with positive excess. This is the sole R284 investigation of \(\texttt{cand:delayed-window-negative-tail}\).

## The comparison held fixed

Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\). Take the genuine \(p\equiv1\bmod4\) primes, \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ N_T=T^{1/4},\ G=\log(2+T),\ a_0=\lfloor\sqrt T\rfloor,\ l=a_0+1,\ b=4T,\ d_0=b-a_0,\ I=[l,b)\cap\mathbb Z\). Use counting norms. For the true real symmetric convolution \(K\), \(j=\mathbf1/\sqrt n,\ K^2=P=I_n-jj^*,\ Q_\pm=(P\pm K)/2,\ L_K=\sqrt n\max |K_{ij}|=O(1)\). Both orbits start at zero and iterate \((u+K\phi(u))/2,\ \phi_i(u)=\sqrt{u_i^2+4w_i}\), with a unit mark and respective cold and warm bulk floors \(0,1/(nT)\). Write \(A_t,C_t=(\phi^0(x_t)\mp x_t)/2,\ c_t=(\phi^w(x^w_t)+x^w_t)/2,\ U=A_b-A_{a_0},\ \Omega=\sum_I c_t,\ \theta=\eta d_0/\sqrt n\). Use \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). The off-mark hinge is \(g=[-x_b-|x_{a_0}|-\Omega-\theta]_+\), zero at the mark, \(H=\|g\|\ge\varepsilon N_T,\ v=g/H,\ S=\operatorname{supp}v\). The genuine visits have \(x_t(i)\le0\) throughout \(I\) on \(S\).

With \(Z_D=\operatorname{mean}_{t\in D}(C_t+c_t)\), keep \(W=a_0(Z_{[0,a_0)}+Z_{[b-a_0,b)}+\alpha Z_I)\), \(\alpha=\min(1,N_T/(1+\|Z_I\|))\). Use the R283 gate \(\{W\le M^3|U|\}\), its original \(E,C,L\), the donor multiplier \(a=\mathbf1_E m_0\), the even Schur lift at \(\lambda=M^{-2}\log^2(2+M)\), and its original coefficient and displacement cuts. In particular \(z=L^\top u\) uses the cut matrix. Keep
\[
 \nu_i=\mathbf1_{i\in S,\ z_i>0}\frac{v_i}{\max(g_i+\pi_i,z_i)},\qquad
 \pi_i=\beta_i+b_i-d_i^*,\qquad P_M^*=\sum_{i\in S}v_i\pi_i .
\]
Set the weight to zero outside the selected rows. Here \(b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i\), and \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\) with \(r_i=-x_b(i)\) on \(S\). The timed \(\beta_i\) uses the original warm-positive heights, cold depth and forward-depth cuts and suffix exclusion. Every one of these fields, including \(\nu\), is computed once on the original operands. The signed rectangle gives \(\pi_i\ge\beta_i+\theta/4\), hence \(0\le\nu_i\le1/H\). Take the qualifying-prime limsup at each sufficiently large fixed \(M\), then \(M\to\infty\). Constants may use the two energy constants. [Original operands and finite compensation](gpt-signed-priced-donor-pairs-283.md) · [audit of the charge](gpt-independent-audit-283.md)

Set \(q=\lfloor a_0/G\rfloor,\ B_f=[1,\lfloor q/4\rfloor],\ B_h=[\lceil3q/4\rceil,q]\) in integers, eventually both nonempty. Use \(f,h\) equal to the respective means of \(a(x_{a_0-k}-x_{b-k})\). Every pair of lags is separated by at least \(q/2\). Start from \(b_d(s)=f_s h_{s+d}\), the negative-sign unnormalized DFT, and the genuine symbol \(s_*(k)=\chi_p(1-g_*^{2k})\). With cyclic intervals \(\mathcal D=\mathcal T\) of radius \(\lfloor T^{3/2}/G\rfloor\), use exactly
\[
 Y_{\rm rem}=\Re\sum_{d\notin\mathcal D,\ t\notin\mathcal T}
 \frac{\overline{\widehat b_d(t)}\,\widehat\nu(t)}{n}\,
 \frac1n\sum_k s_*(k)s_*(k+t)e_n(-kd).
 \tag{1}
\]
Write \(Q_\nu(Kf,Kh)=\sum_i\nu_i(Kf)_i(Kh)_i\) and \(\Delta_{\rm lines}=Y_{\rm rem}-Q_\nu(Kf,Kh)\). The signed Fourier lines, absolute physical donor lines, their intersection and the zero atom have the R283 (11) prices, here \(O_{\eta,\varepsilon}(N_T/G)\) eventually at fixed \(M\). There are no extra cells. The complete kernel bound is used only at its complete-sum scope. All time and space operations below act **after** (1) has been compared to its full mixed product. They require no new line or cell deletion.

## Exact time evolution of the right leg

Let \(D_f=aK(\nu Kf)\), with multiplication by a field interpreted pointwise. The bound \(\|f\|+\|h\|\ll N_T\) and the frozen cap give \(\|D_f\|\ll_{\eta,\varepsilon}1\). For an average over \(B_h\) write \(\mathbb E_h\). Define the nonnegative row
\[
 O_h=\mathbb E_h\sum_{t=l}^{b-k-1}C_t
     =\sum_{t\in I}\frac{\#\{k\in B_h:k<b-t\}}{|B_h|}\, C_t.
 \tag{2}
\]
In particular the coefficient at \(t=b-k\) for that particular \(k\) is zero. Define two signed boundary contributions through the vectors
\[
 P_h=Q_-\mathbb E_h\sum_{t=a_0-k}^{l-1}C_t,\qquad
 D_h^+=Q_+\mathbb E_h(C_{a_0-k-1}-C_{b-k-1}).
\]
At a zero state time the positive-sector preceding factor represents zero, as used in the finite checks. The asymptotic indices are all positive. Since the states are centered, the midpoint update gives
\(Q_-x_{t+1}=Q_-x_t-Q_-C_t\) and \(Q_+x_{t+1}=Q_+C_t\). Thus, exactly,
\[
 Y_{\rm rem}=\langle D_f,Q_-O_h\rangle+\langle D_f,P_h+D_h^+\rangle
                  +\Delta_{\rm lines}.                                  \tag{3}
\]
This integrates the cold forcing along each actual interval before averaging. It retains the full early-block dependence in \(D_f\).

Telescoping first gives \(\|P_h\|\le\sqrt{2(q+1)}\) from \(\|x_{s+r}-x_s\|\le\|x_r\|\le\sqrt{2r}\). For either boundary average \(V_s=\mathbb E_h C_{s-k-1}\), \(s=a_0,b\), all the times lie in the corresponding endpoint interval of \(W\) eventually. Thus \(\|aV_s\|\le M^3\|U\|/|B_h|\). The average is on consecutive times, so \(\|Q_-V_s\|\le \sqrt{2/|B_h|}\) by the same telescope. The cold energy inequality averaged over this interval gives \(|j^*V_s|\ll\sqrt{1+\sqrt T/|B_h|}\), since its starting state has norm \(O(N_T)\). For the earlier interval this follows from zero-start growth, and for the later one from the terminal norm and the lag bound. Decompose \(Q_+V_s=V_s-Q_-V_s-jj^*V_s\); only \(aQ_+V_s\) is tested. Since \(\|K(\nu Kf)\|\ll_{\eta,\varepsilon}1\),
\[
 |\langle D_f,P_h\rangle|+|\langle D_f,D_h^+\rangle|
 \ll_{\eta,\varepsilon}\sqrt{q+1}+M^3N_T/q+\sqrt{1+\sqrt T/q}
 =o_{\eta,M,\varepsilon}(N_T).                                        \tag{4}
\]
On \(S\), \(O_h=0\) by the honest cold visits. This statement applies after the prefix strip in (3) has been accounted for.

## Endpoint mass on sites of large actual occupation

Set
\[
 B_p=\max\{1,\sqrt{8(1+L_K)}\,\|W\|/n^{1/4}\},\qquad
 J=\{0\}\cup\{i:W_i>B_p\}.
 \tag{5}
\]
R276 (2) gives, for \(V=W/a_0\), \(\|V\|\ll N_T,\ |j^*V|\ll1,\ \|Q_-V\|\ll1/N_T,\ \alpha\gg T^{-1/4}\), by the endpoint energy and the projected positive-factor telescopes. In particular \(1\le B_p\ll1\) uniformly in \(p,M\), and \(|J|\le1+\sqrt n/[8(1+L_K)]\). This is a new set of **forcing** sites. Membership in \(E\) and the original receiver selector have their original definitions. [Occupation estimates](gpt-signed-depth-band-comparison-276.md)

We need the following actual-orbit bounds:
\[
 \|\mathbf1_J A_{a_0}\|\ll T^{5/28},\qquad
 \sup_{0\le k\le q}\|\mathbf1_J A_{b-k}\|\ll T^{1/8}.                  \tag{6}
\]
Here is the prefix estimate, for which the longer averaging length of the statistic \(W\) matters. Put \(m=\lfloor T^{5/14}\rfloor,\ D=(a_0/m)^{1/2}\asymp T^{1/14}\). Let \(A'\) be the mean of \(A_t\) on \([a_0-m,a_0)\). The factor is 1-Lipschitz, so \(\|A_{a_0}-A'\|\le\sqrt{2m}\). Further,
\[
 \|A'\|\ll N_T,\qquad j^*A'\ll D,\qquad \|Q_+A'\|\le\sqrt{2/m}.
\]
Indeed \(j^*A_t=\mu_t=j^*\phi^0(x_t)/2\), \(\sum_{t<a_0}\mu_t^2\le a_0\) from the energy identity, and \(Q_+A_t=Q_+(x_{t+1}-x_t)\). Applying these three estimates in the \(j,Q_+,Q_-\) sectors against \(V\) gives \(0\le\langle A',V\rangle\ll D\). For \(F=\mathbf1_J A'\), nonnegativity and (5) yield
\(\|F\|_1\le A'(0)+\langle A',W\rangle/B_p\ll\sqrt T D\).

Use \(A'=-KA'+jj^*A'+2Q_+A'\), symmetry and the genuine counting inequality \(\|KF\|_4\ll n^{-1/4}(\|F\|+p^{-1/8}\|F\|_1)\). It is the full fourth-column estimate, valid for these real coefficients. Hölder gives \(\|A'\|_{4/3}\le\|A'\|_1^{1/2}\|A'\|^{1/2}\ll n^{1/4}D^{1/2}T^{1/8}\). Pair the identity with \(F\). As \(\langle A',F\rangle=\|F\|^2\),
\[
 \|F\|^2\ll (T^{1/8}D^{1/2}+m^{-1/2})\|F\|
       +(T^{-1/4}D^{1/2}+D/\sqrt n)\|F\|_1 .
\]
Consequently \(\|F\|\ll T^{1/8}D^{3/4}\). Both this bound and \(\sqrt m\) have order \(T^{5/28}\). For the terminal estimate apply the same argument directly to \(A_{b-k}\). Uniformly on the stated interval its norm is \(O(N_T)\), the cold speed is \(O(1/N_T)\), and \(\mu_{b-k}=O(1)\) by \(\mu_t^2=1-\langle x_t,\delta_t\rangle-\|\delta_t\|^2\), \(\delta_t=x_{t+1}-x_t\). Hence \(\langle A_{b-k},V\rangle\ll1\), and the same quadratic inequality holds with \(D=1\) and \(m^{-1/2}\) replaced by \(O(1/N_T)\). This proves (6) including the mark. [Fourth-column inequality](gpt-signed-middle-height-pairing-275.md) · [cold speed at arbitrary time](gpt-signed-depth-band-comparison-276.md) · [terminal height argument](gpt-signed-even-bottom-overlap-281.md)

## Eliminating the mark and the high-occupation forcing

Write \(I_J:\mathbb R^J\to\mathbb R^n\) for coordinate inclusion and \(G_J=I_J^*Q_-I_J\). Since \(2G_J=\operatorname{Id}_{\mathbb R^J}-I_J^*(jj^*+K)I_J\), flatness and (5) imply \(\|I_J^*(jj^*+K)I_J\|\le |J|/n+L_K|J|/\sqrt n<1/2\) eventually. Define
\[
 \Pi_J=Q_-I_JG_J^{-1}I_J^*Q_-,\qquad R_J=Q_--\Pi_J,\qquad
 w_J=R_J D_f.                                                         \tag{7}
\]
The first operator is the orthogonal projection onto \({\rm ran}(Q_-I_J)\). The second projects onto the negative-sector fields vanishing on \(J\). In particular \(R_JI_J=0\), and for \(d\in{\rm ran}\,Q_-\),
\(\|\Pi_J d\|^2=\langle I_J^*d,G_J^{-1}I_J^*d\rangle\le4\|\mathbf1_Jd\|^2\). The inverse and inner products are in full physical space and preserve the true even symmetry when \(J\) is even.

To apply (6) to the **total** forcing in (2), telescope before restricting its entries. The exact relation \(Q_-x_l=-Q_-A_{a_0}\) gives
\[
 Q_- O_h=Q_-\mathbb E_h(A_{b-k}-A_{a_0}-C_{b-k}).
\]
For the last term \(Q_-C_t=-Q_-\delta_t\). The nonnegative factors \(A_{b-k},A_{a_0}\) have complementary components \(Q_+A_t=Q_+\delta_t\) and \(jj^*A_t=\mu_tj\). At \(a_0\), \(\|\delta_{a_0}\|\ll T^{-1/8}\) and \(\mu_{a_0}\ll1+T^{1/16}\). Thus \(Q_-O_h\) differs in full norm from \(\mathbb E_h A_{b-k}-A_{a_0}\) by \(O(1+T^{1/16})\). Equations (6)–(7) give
\[
 \|Q_-O_h\|\ll N_T,\qquad \|\Pi_J Q_-O_h\|\ll T^{5/28}.
 \tag{8}
\]
This prices the complete signed component along the excluded columns. The scalar \(\langle D_f,Q_-(\mathbf1_J O_h)\rangle\) can include a large marked impulse and has no such bound from (8). Its compensation comes from the \(J^c\) columns inside \(\Pi_J Q_-O_h\).

Define \(O_h^{\rm bulk}=\mathbf1_{(J\cup S)^c}O_h\). We have \(R_JO_h=R_JO_h^{\rm bulk}\) exactly. Each retained site has \(W_i\le B_p\), so the cold plus warm occupation sums on the two original endpoint strips are individually at most \(B_p\) there. Also
\[
 0\le O_h^{\rm bulk}(i)/|I|\le W_i/(a_0\alpha)\ll T^{-1/4}
 \quad(i\notin J\cup S).
\]
This is a bound on time-averaged occupation. Large individual visits in the middle are still allowed.

Combining (3) and (7) gives the exact signed error formula
\[
 Y_{\rm rem}-\langle w_J,O_h^{\rm bulk}\rangle
 =\Delta_{\rm lines}+\langle D_f,P_h+D_h^+\rangle
                   +\langle D_f,\Pi_J Q_-O_h\rangle .                  \tag{9}
\]
The right side divided by \(N_T\) tends to zero on the family at each fixed sufficiently large \(M\), by (4) and (8). Hence the iterated normalized positive-part test in the assignment has exactly the same value with \(Y_{\rm rem}\) replaced by this scalar. Across all these substitutions the price is \(P_M^*\) on **all** \(S\). The absence of \(S\) in \(O_h^{\rm bulk}\) expresses an exact zero of the cold interior forcing at those spatial sites. It removes no physical receiver or charge.

The same construction on the early leg gives a joint constraint on the two forcing rows. Define \(O_f\) by (2) with \(B_f\), and remove \(J\cup S\) to obtain \(O_f^{\rm bulk}\). Write \(X_s=\sqrt\nu\,K(aR_J O_s^{\rm bulk})\) for \(s=f,h\). The proof of (4) bounds \(\|a(P_s+D_s^+)\|\) itself by the right side of (4); (8) holds on both blocks. Thus \(Y_{\rm rem}=\langle X_f,X_h\rangle+o_{\eta,M,\varepsilon}(N_T)\) at fixed \(M\), since each projected source has norm \(O(N_T)\) and \(\|\nu\|_\infty\le1/H\). The difference \(O_f^{\rm bulk}-O_h^{\rm bulk}\) is coordinatewise nonnegative. More precisely, in \(Q_-(O_f-O_h)\) every early/late pair telescopes to \(Q_-(x_{b-k_h}-x_{b-k_f})\), of norm \(O(q/N_T)\) by the terminal speed. Since \(R_J\) kills the excluded columns, the same bound holds for \(R_J(O_f^{\rm bulk}-O_h^{\rm bulk})\). In particular
\[
 0\le \left\|\tfrac12(X_f+X_h)\right\|^2-\langle X_f,X_h\rangle
 =\tfrac14\|X_f-X_h\|^2\ll_{\eta,\varepsilon} N_T/G^2 .
\]
This quantifies what the lag separation alone can save by polarization in the compensated product. The common time history can still contribute on the \(N_T\) scale.

There is a consistency check on the early factor. With \(u_i^\circ=g_i+\pi_i\), one has \(\|\nu z-v\|^2\le H^{-1}\sum_S v_i|z_i-u_i^\circ|\): on \(0<z_i<u_i^\circ\) use \(v_i/u_i^\circ\le1/H\); on \(z_i\le0\) use \(g_i\le u_i^\circ\); and on \(z_i\ge u_i^\circ\) the difference vanishes. R283 (4), (8) and its full field bound then give \(\limsup_p\|\nu Kf+v\|\ll_{\eta,\varepsilon}\sqrt{e_M}+e_M\), \(e_M=M^{-1}+1/\log(2+M)\). By (8), replacing \(\nu Kf\) by \(-v\) in the net scalar has normalized prime-limsup error \(O_{\eta,\varepsilon}(\sqrt{e_M}+e_M)\). This bound is for the net signed scalar only. Formula (9) and the ranked test keep the actual early factor.

## One ranked discriminating test

**Test the net positive and negative forcing on the surviving cold bulk against its physical price.** With the actual \(w_J=R_JaK(\nu Kf)\) and time weights \(\gamma_h(t)=\#\{k\in B_h:k<b-t\}/|B_h|\), the comparison is
\[
 \limsup_{M\to\infty}\limsup_{p}\frac{1}{N_T}
 \left[
   \sum_{t\in I}\gamma_h(t)\!\!\sum_{i\notin J\cup S} C_t(i)[w_J(i)]_+
   -\sum_{t\in I}\gamma_h(t)\!\!\sum_{i\notin J\cup S} C_t(i)[-w_J(i)]_+
   -P_M^*
 \right]_+=0.                                                         \tag{10}
\]
Both inner sums use physical cold visit heights. They distinguish a positive excess generated by visits on the positive adjoint from one apparently generated by an uncompensated mark. The magnitude bound \(|\langle w_J,O_h^{\rm bulk}\rangle|\le\|D_f\|\|R_J O_h\|\ll_{\eta,\varepsilon}N_T\) does not compare its coefficient to \(P_M^*/N_T\). The cap on the unsigned site means gives no signed allocation between these two sums. This is the first remaining comparison in this argument.

Here \(X_\Xi\) retains the original ordered \(u_hu_{h'}L_{hi}L_{h'i}\) pairs with \(h'-h\notin\Xi\), at weight \(\mathbf1_{i\in S,z_i>0}v_i/\pi_i\); one uses the original symmetric \(\Xi\) of radius \(\lfloor\sqrt T/G\rfloor\). The exact slack is \(\mathcal V=\sum_S v_i\{([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\}\). By R283 (12) and (9), the signed difference between \(X_\Xi-P_M^*-\mathcal V\) and twice the excess inside (10) has normalized prime-limsup absolute error \(O_{\eta,\varepsilon}(e_M)\). A uniform payment in (10) excludes the decision-size hinge, while genuine positive iterated excess transfers with that slack. The stronger test without \(\mathcal V\) has its own obligation. No subset version of R283 (5a) or saturated-square supplement is needed.

## Inherited transfer to the first tail

R283's finite compensation is used with the shallow return \(\langle u_0,y\rangle\), \(H-\mathcal J_M\), the lift \(L_D\), edge cut, and signed gate difference \(\sum_Sv_i(J_i^2-J_i^0-d_i^*)\) in its equation (2). The warm and deep charges are included once. For R273 let \(N\) be terminal negative bulk with ties, excluding the mark, \(A_N=P_N|_{\mathrm{ran}Q_+}\), \(q_N=P_NQ_+e_0\), \(R_\xi=(A_NA_N^*+\xi I)^{-1}\). Both exterior receiver terms use \(\xi=G^2/T\) in
\[
 H=\langle\xi P_N A_b-A_b(0)q_N,R_\xi v_N\rangle
   -\langle\theta\mathbf1+|x_{a_0}|+\Omega,v\rangle
   +\langle Q_+\delta_b,A_N^*R_\xi v_N\rangle .
\]
Retain the ordinary \([0,G^3/T)\) range including zero, marked \((G/T,G^2/\sqrt T)\) range and \(O(N_T/G)\) speed price. The marked receiver term here keeps its original coefficient after the cold forcing projection in (9).

For R272 put \(m_I=d_0-1,\ r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2},\ \rho_0=T^{-3}G^{-4}\). Use its full bracket
\[
 -m_I\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_l,t_r\rangle
 =H+O(N_TG^{-1/4}+T^{-5/4}).
\]
Both smoothed donors, the central binomial polynomial, and \(m_I\|\delta_b-((I+C_b^{\rm lin})/2)^T\delta_{3T}\|=o(N_T)\) (time power, terminal linearization) or its matched smooth signed activity on \(w'-t_r\) are required. Drift uses \(w-t_r\) including the pre-\(3T\) drift. Keep unpaid marked and bulk increments including exponent zero, and the first rectangle's actual signed adjoint prefix with all matching payments. The honest affine defect vanishes under the inherited premises and the static Abel price is \(O(1+G^2)\). In \(\mathcal S_{270}\) retain both Schur-coupled exterior legs, the small real left Gram projection on \((0,T^{-1/2})\) before coupling, the right cut \((0,T^{3/2}G^2]\), both marked linear terms, marked quadratic, real weight with its unit atom, signed phase, diagonal, recentering and signed baseline. The growing-energy branch and the ordinary prime theta limit remain open. [R272 signed bracket](gpt-signed-annulus-defect-pairing-272.md) · [R273 receiver](gpt-augmented-negative-receiver-273.md) · [R282 transfer audit](gpt-independent-audit-282.md) · [R283 transfer audit](gpt-independent-audit-283.md)

## Finite evidence and replay

The checker binds the two R284 mission files and all 19 distinct input paths including the coordinator record. It reuses the pinned R283 constructor for the physical mask, original positive rows and full price on all ten archived allocations. At 1024-bit Arb/Acb precision it evaluates (1) with the prescribed arithmetic radius and no extra cells, telescopes the actual states coordinatewise, solves the restricted Gram system, and checks the signed decomposition (9), including both temporal boundary terms. It also checks the terminal telescope for the difference of the two occupation rows, both projected legs and their polarization identity. Each asserted zero must lie in a ball containing zero with absolute size below \(10^{-50}\).

The archived primes have \(a_0\le2\). For the main finite controls the two lags are \(1,\min(2,a_0)\); they coincide when \(a_0=1\). They exercise the exact identities with the inherited illustrative finite Schur cuts. The analytic cutoff (5) gives \(J=\{0\}\) on all ten. A second finite solve includes an illustrative reflection pair in addition to the mark when \(n\ge20\). These are forcing coordinates in (7). All receivers and their full prices are kept.

| \(p,\eta,M\) | \(P_M^*\) | \(Y_{\rm rem}\) | Interior before (7) | With (7) | Direct omission of \(J\) |
|---|---:|---:|---:|---:|---:|
| \(53,119/1000,4\) | .309438 | −.004321 | .266619 | .273312 | .423682 |
| \(97,1/200,2\) | .011018 | −.046342 | .139709 | .143525 | .510208 |
| \(181,119/1000,2\) | .289455 | .006249 | .029108 | .029696 | .089583 |

The last three columns use (2) with the same timing. At \(p=53,M=4\) raw omission would reverse the sign of the interior comparison to the full price. At \(p=97,M=2\) the compensated value is the difference of .770015 and .626490 in raw units; individual signs of the two gross contributions supply no asymptotic payment. A further timing control at \(p=181\) uses the same genuine orbit, original \(\nu\), mask and price, with auxiliary prefix time 9, early lags \(\{1,2\}\) and late lags \(\{6,7,8\}\). The rounded mixed product .01303934 equals the sum of interior .00733084, prefix .00968240 and positive-sector boundary −.00397390 to rounding precision. With both legs compensated, the same control gives mixed product .00627683 and polarization debit .00163840. This checks distinct non-singleton blocks and the tapered right endpoint. None of these finite parameters certifies a qualifying asymptotic family.

From the repository root:

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-284-signed-lag-two-shift-check.py \
  | cmp - research/paley-284-signed-lag-two-shift-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-lag-two-shift-284.md > /dev/null
shasum -a 256 research/gpt-signed-lag-two-shift-284.md \
  research/paley-284-signed-lag-two-shift-check.py \
  research/paley-284-signed-lag-two-shift-interval.jsonl
~~~

Checker SHA-256: `8a7c0bbecfb99e922705629e5e6aac08cd60197f92c9fa0d5f1f0be194e6c810`. Interval archive SHA-256: `1e0e33bf137562eea643ab49327686d67f949ce2a9ebd131586144d17c9c5520`. The delivery message gives the final digest of this report.
