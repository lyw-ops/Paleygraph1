# R285 · Which signed cold visits can survive a return to negative depth?

**Verdict.** R284 (10) reduces to a signed test on visits whose nearby negative depths are small at every scale up to the actual lag radius. After compensating the large adjoint coordinates, the *sum of the two gross signs* removed by the time test is \(O_{\eta,\varepsilon}(N_T/G)\). The proof compares the true cold orbit with its own time translate and sums the resulting loss of squared distance. The signed comparison to the full \(P_M^*\) on the surviving visits is open. I have neither a uniform payment nor a qualifying family with positive excess. This is the sole investigator's assessment for **cand:delayed-window-negative-tail**.

## The signed comparison and its physical inputs

Start with R284 (10). In counting norms write \(Q=Q_-\), \(D_f=aK(\nu Kf)\), \(d=QO_h\), \(w_J=R_JD_f\). Its net before charging is exactly
\[
 B_0=\sum_{t\in I}\gamma_h(t)\sum_{i\notin J\cup S}
 C_t(i)\big([w_J(i)]_+-[-w_J(i)]_+\big)=\langle w_J,O_h\rangle .       \tag{1}
\]
The last equality uses the two physical facts \(w_J|_J=0,\ C_t|_S=0\) for \(t\in I\). The first step below pays a *net* projection correction in (1). The second pays the discarded positive and negative visits separately in their sum, for the new adjoint.

Fix \(\eta,\varepsilon>0,\ 0<c_*\le C_*<\infty\). Use genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ N_T=T^{1/4},\ a_0=\lfloor\sqrt T\rfloor,\ l=a_0+1,\ b=4T,\ d_0=b-a_0,\ I=[l,b)\cap\mathbb Z\). \(K\) is the genuine real symmetric convolution, \(j=\mathbf1/\sqrt n,\ K^2=P=I_n-jj^*,\ Q_\pm=(P\pm K)/2,\ L_K=\sqrt n\max|K_{ij}|=O(1)\). Cold \(x\) and warm \(x^w\) start at zero and iterate \((y+K\phi(y))/2,\ \phi_i(y)=\sqrt{y_i^2+4w_i}\), with unit mark and respective bulk floors \(0,1/(nT)\). Put \(A_t,C_t=(\phi^0(x_t)\mp x_t)/2,\ c_t=(\phi^w(x_t^w)+x_t^w)/2,\ U=A_b-A_{a_0}\). The original hinge off the mark is \(g=[-x_b-|x_{a_0}|-\sum_I c_t-\theta]_+\), \(\theta=\eta d_0/\sqrt n\asymp_\eta T^{-1/2}\), \(g(0)=0,\ H=\|g\|\ge\varepsilon N_T,\ v=g/H,\ S=\operatorname{supp}v\). Require \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). All prime limits below are along the qualifying family at sufficiently large **fixed** \(M\), followed by \(M\to\infty\).

Use \(Z_D=\operatorname{mean}_{t\in D}(C_t+c_t)\),
\(W=a_0(Z_{[0,a_0)}+Z_{[b-a_0,b)}+\alpha Z_I)\),
\(\alpha=\min(1,N_T/(1+\|Z_I\|))\), and \(\mathcal P=\{W\le M^3|U|\}\). With \(s'=|U|\) off \(S\) and \(s'=r_i=-x_b(i)\) on \(S\), \(E=\mathcal P\cap\{M^{-3}/T<s'\le M/(4\sqrt T)\}\). Freeze \(a=\mathbf1_E m_0\) with R283's endpoint clipping, its even Schur lift at \(\lambda=M^{-2}\log^2(2+M)\), the original coefficient and displacement cuts in \(L\), and \(z=L^*u\). Use
\[
 \pi_i=\beta_i+b_i-d_i^*,\qquad
 \nu_i=\mathbf1_{\{i\in S,\ z_i>0\}}\frac{v_i}{\max(g_i+\pi_i,z_i)},\qquad
 P_M^*=\sum_{i\in S}v_i\pi_i .
\]
The quotient is evaluated only on the selected rows. \(b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i\) uses the original clipped prefix \(B\) and deep field. \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\) keeps the signed time rectangle with \(\theta<r_i\le M\theta,\ t_1<A_b(j)\le Mt_1\) and all original conditions on \(X\). The payment \(\beta_i\) sums the warm positive state on its cold-depth and forward-mean tests with the original suffix exclusion, including deep receivers. The row inequality \(2[d_i^*]_+\le b_i-b_i^{\rm lo}\), \(b_i^{\rm lo}\ge\theta/4\), gives \(\pi_i\ge\beta_i+\theta/4\) and \(\|\nu\|_\infty\le1/H\). [R274 warm payment](gpt-signed-real-mark-warm-ledger-274.md) · [R279 rectangle](gpt-signed-retention-rate-gap-279.md) · [R281 even lift](gpt-signed-even-bottom-overlap-281.md) · [R283 frozen operands](gpt-signed-priced-donor-pairs-283.md)

Take \(q=\lfloor a_0/G\rfloor\), \(B_f=[1,\lfloor q/4\rfloor]\), \(B_h=[\lceil3q/4\rceil,q]\) in integers, eventually both nonempty. \(f,h\) are the corresponding means of \(a(x_{a_0-k}-x_{b-k})\) on the same orbit.
\(\gamma_h(t)=\#\{k\in B_h:k<b-t\}/|B_h|,\ O_h=\sum_{t\in I}\gamma_h(t)C_t\).
Both arithmetic deletion intervals have radius \(\lfloor T^{3/2}/G\rfloor\), with no additional cells in \(Y_{\rm rem}\). All operations below take place in its physical comparison. Put \(B_p=\max(1,\sqrt{8(1+L_K)}\|W\|/n^{1/4})\), \(J=\{0\}\cup\{W>B_p\}\). Thus on the surviving sites \(W_i\le B_p=O(1)\). On all sets with invertible compression write
\[
 G_D=I_D^*Q I_D,\quad \Pi_D=QI_DG_D^{-1}I_D^*Q,\quad R_D=Q-\Pi_D
\]
with coordinate inclusion \(I_D\). R284 gives \(\|D_f\|\le\|f\|/H\ll_{\eta,\varepsilon}1\).

## The adaptive spatial cut

I rederive the optional cut because its sup estimate will multiply an unsigned space-time mass. Write \(\tau_p=G/\sqrt T\),
\[
 B_1=\{i\notin J:|w_J(i)|>\tau_p\},\qquad J'=J\cup B_1,\qquad w'=R_{J'}D_f .
\]
Then \(|B_1|\le\|w_J\|^2/\tau_p^2\ll_{\eta,\varepsilon}T/G^2\). The bounds below apply to data-dependent sets of this size.

For any such set \(D\), let \(m=\lfloor a_0/G^2\rfloor\) and \(V\) be the mean of \(A_t\) on \([a_0-m,a_0)\). The cold factor is 1-Lipschitz, the zero-start lag growth is \(\|x_{t+h}-x_t\|\le\sqrt{2h}\), and \(Q_+A_t=Q_+(x_{t+1}-x_t)\). The prefix energy gives \(\sum_{t<a_0}(j^*A_t)^2\le a_0\). Hence
\[
 \|A_{a_0}-V\|\ll\sqrt m,\quad \|V\|\ll N_T,\quad
 0\le j^*V\ll G,\quad \|Q_+V\|\ll m^{-1/2}.
\]
For \(u=\mathbf1_D V\), test \(V=-KV+jj^*V+2Q_+V\) against \(u\). The genuine complete fourth-column estimate is \(\|Ku\|_4\ll n^{-1/4}(\|u\|+p^{-1/8}\|u\|_1)\). Positivity and interpolation give \(\|V\|_{4/3}\le\|V\|_1^{1/2}\|V\|^{1/2}\ll n^{1/4}\sqrt G\,T^{1/8}\). Divide by \(\|u\|\) if nonzero and use \(\|u\|_1\le\sqrt{|D|}\|u\|\). This yields
\[
 \|u\|\ll T^{1/8}\sqrt G(1+p^{-1/8}\sqrt{|D|})
       +G\sqrt{|D|/n}+m^{-1/2}.
\]
Since \(n,p\asymp T^3\), this is \(O(N_T/\sqrt G)\) and the smoothing costs \(O(N_T/G)\). For \(A_{b-k}\), \(0\le k\le q\), use the same test directly. Its norm is \(O(N_T)\) by the terminal energy and lag bound. The cold speed \(\|\delta_t\|\ll t^{-1/4}\), \(\delta_t=x_{t+1}-x_t\), gives \(\|Q_+A_{b-k}\|\ll N_T^{-1}\) and \(j^*A_{b-k}=O(1)\) by \((j^*A_t)^2=1-\langle x_t,\delta_t\rangle-\|\delta_t\|^2\). The same display with \(\sqrt G,G\) replaced by constants and \(m^{-1/2}\) by \(N_T^{-1}\) gives \(O(N_T/G)\). [R275 fourth moment](gpt-signed-middle-height-pairing-275.md) · [R276 speed and energy](gpt-signed-depth-band-comparison-276.md)

In particular these estimates price the restriction of the **total signed** \(d\). Indeed \(d=Q\,\mathbb E_h(A_{b-k}-A_{a_0}-C_{b-k})\) by the actual telescope, \(QC_t=-Q\delta_t\), and R284 (8) bounds \(\|d-(\mathbb E_h A_{b-k}-A_{a_0})\|\ll1+T^{1/16}\). R284 also bounds \(\|\mathbf1_Jd\|\le\|\Pi_Jd\|\ll T^{5/28}\). We obtain
\[
 \|\mathbf1_{J'}d\|\ll_{\eta,\varepsilon} T^{5/28}+N_T/\sqrt G.        \tag{2}
\]
By (5) of R284, \(|J|\le1+\sqrt n/(8(1+L_K))\), and \(|B_1|=o(\sqrt n)\). Thus \(\|I_{J'}^*(jj^*+K)I_{J'}\|\le |J'|/n+L_K |J'|/\sqrt n<1/2\) eventually. In particular \(G_{J'}\succeq I/4\). The projection formula gives \(\|\Pi_{J'}d\|^2=\langle I_{J'}^*d,G_{J'}^{-1}I_{J'}^*d\rangle\le4\|\mathbf1_{J'}d\|^2\). The even physical sets and the full counting-space inverses respect reflection.

For nonempty \(B_1\), \(H_1=I_{B_1}^*R_J I_{B_1}\) is the Schur complement of \(G_J\) in \(G_{J'}\). Its quadratic form is obtained by minimizing the full form over the \(J\) coordinates, so \(H_1\succeq I/4\). Subtracting the projection onto the residual columns \(R_J I_{B_1}\) inside \({\rm ran}\, R_J\) gives exactly
\[
 w_J-w'=R_J I_{B_1}H_1^{-1} I_{B_1}^* w_J .                            \tag{3}
\]
For \(i\notin J'\), \(k\in B_1\), the \(i,k\) entry of \(R_J\) is bounded by \(|Q_{ik}|+\|Q_{i,J}\|\|G_J^{-1}\|\|Q_{J,k}\|\ll n^{-1/2}+|J|/n\ll n^{-1/2}\). All three kernel restrictions here use off-diagonal entries. Outside \(J'\), (3) has size \(O_{\eta,\varepsilon}(\sqrt{|B_1|/n})=O_{\eta,\varepsilon}(1/(TG))\) entrywise. On \(J'\), \(w'\) is zero. This proves
\[
 \|w'\|\ll_{\eta,\varepsilon}1,\qquad
 \|w'\|_\infty\le\tau_p+O_{\eta,\varepsilon}(1/(TG)).                  \tag{4}
\]
For empty \(B_1\) the correction vanishes.

The exact compensation, including the change on the complement, is
\[
 \begin{aligned}
 B_0-\langle w',O_h\rangle
 &=\langle D_f,(R_J-R_{J'})d\rangle\\
 &=\sum_{i\in B_1}w_J(i)O_h(i)
   +\sum_{i\notin J'\cup S}(w_J(i)-w'(i))O_h(i).                       \tag{5}
 \end{aligned}
\]
The nested difference is an orthogonal subprojection of \(\Pi_{J'}\). Equations (2) and (5) price their *sum* by \(O_{\eta,\varepsilon}(T^{5/28}+N_T/\sqrt G)\). This verifies the counting, endpoint, nesting, sup and compensated scalar assertions used from the optional draft. Equation (4) also gives its stated \(o(N_T)\) price for an additional raw mass \(o(T^{3/4}/G)\). To obtain an actual time restriction we next estimate a specific mass of this kind in its weighted form. [R284 source and boundary identities](gpt-signed-lag-two-shift-284.md) · [R284 audit](gpt-independent-audit-284.md) · [Optional calculation](../coordination/drafts/round-284-adaptive-forcing-adjoint-cut.md)

## A two-time cost for the cold visits

For \(i\ne0\), write \(A_t^I(i)=\mathbf1_{\{t\in I\}}A_t(i)\), extended by zero. Define the following depth on the actual cold trajectory, before any time selections,
\[
 r(t)^2=\frac{N_T\sqrt t}{G^4},\qquad
 L_t(i)=r(t)^2\sum_{s=1}^{q}\frac{A^I_{t-s}(i)+A^I_{t+s}(i)}{s^3}.
                                                                         \tag{6}
\]
Here \(r(t)\) is a time scale, distinct from the receiver depth \(r_i\). The statistic uses only partners inside \(I\), for positive and negative time offsets. The taper stays on the tested visit at \(t\). I claim
\[
 \sum_{t\in I}\sum_{i\ne0} C_t(i)L_t(i)\ll N_T/G^2 .                   \tag{7}
\]

**Single lag.** Put \(e_j(s)=\|x_{j+s}-x_j\|^2\), \(u=x_{j+s}-x_j\), \(v'=K(\phi^0(x_{j+s})-\phi^0(x_j))\). The midpoint step gives
\[
 e_j(s)-e_{j+1}(s)=\tfrac12(\|u\|^2-\|v'\|^2)+\|(u-v')/2\|^2
 \ \ge\ 2\sum_{i\ne0}\big(C_j(i)A_{j+s}(i)+A_j(i)C_{j+s}(i)\big).
                                                                         \tag{8}
\]
Indeed on each hard bulk coordinate \((y-z)^2-(|y|-|z|)^2=4(y_+z_-+y_-z_+)\), where \(y_\pm=[\pm y]_+\). The soft marked coordinate is 1-Lipschitz, and \(K^2=I_n-jj^*\) subtracts a nonnegative mean square in \(\|v'\|^2\). This compares two realizations of the *same update on the same orbit*. In particular it controls both orientations of a positive visit and a negative return.

**Summing with time weights.** For \(s\le q\), use (8) on \(l\le j\le m_s=b-1-s\). Take the weight \(v_j=\sqrt{j+s}\), which dominates the two possible weights \(\sqrt j,\sqrt{j+s}\) of the positive visit in this pair. By the actual speed estimate \(e_j(s)\ll s^2/\sqrt j\) on this interval. Summation by parts gives
\[
 \sum_{j=l}^{m_s}v_j(e_j-e_{j+1})
 =v_l e_l+\sum_{j=l+1}^{m_s}(v_j-v_{j-1})e_j-v_{m_s}e_{m_s+1}
 \ll s^2\big(1+\log(b/l)\big).
\]
Here \(s\le q\le l\), \(v_l\ll\sqrt l\) and \(v_j-v_{j-1}\ll j^{-1/2}\). Thus the numerator of the \(s\)-summand of (7), with its \(\sqrt t\) weight, is \(O(s^2G)\). Multiplying by \(N_T/(G^4s^3)\) and summing \(\sum_{s\le q}1/s=O(G)\) proves (7). This proof needs the interior speed decay, available by R276 from the same-map lag budget. It only uses the terminal energy band in the spatial and inherited comparisons. No uniform \(O(N_T)\) norm assumption on interior states is required.

## The remaining signed estimate

Use the physical height \(\theta\) and the compensated amplitude to set
\[
 \theta_i'=\theta\min(1,|w'(i)|/\tau_p),\qquad
 \mathcal K_t=\{i\notin J'\cup S:L_t(i)\le\theta_i'\}.
\]
Equality is kept. Zero adjoint sites may be included with zero contribution. On a discarded site with \(w'(i)\ne0\),
\[
 |w'(i)|\le\frac{\max(\tau_p,\|w'\|_\infty)}{\theta}L_t(i).
\]
For each sign define \(D_\pm=\sum_t\gamma_h(t)\sum_{i\notin J'\cup S,\ i\notin\mathcal K_t} C_t(i)[\pm w'(i)]_+\), summing on \(I\). Now (4), (7), \(0\le\gamma_h\le1\), and \(\theta\asymp_\eta T^{-1/2}\) show that
\[
 D_++D_-\ll_{\eta,\varepsilon}G\cdot N_T/G^2
             =O_{\eta,\varepsilon}(N_T/G).                              \tag{9}
\]
For the uniform threshold \(\theta\) alone, (7) would price the discarded raw cold mass at \(O_\eta(T^{3/4}/G^2)\). The extra relative-amplitude cut in \(\theta_i'\) gets its price directly from (9).

For a retained positive visit, each direction and *every* integer \(1\le h\le q\) obeys
\[
 \frac1h\sum_{s=1}^h A^I_{t\pm s}(i)\le \theta_i'\,h^2/r(t)^2.
\]
Indeed \(s^{-3}\ge h^{-3}\) in (6). In particular the neighboring mean negative depth up to \(h\le r(t)\) is at most \(\theta_i'\), with a quadratic improvement on shorter intervals. Near \(l\) this time scale is of order \(T^{1/4}/G^2\), and for \(t\asymp T\) it reaches \(T^{3/8}/G^2\). The conclusion allows isolated negative visits and uses the displayed boundary convention. It supplements the existing site bound \(W_i\le B_p\), which by itself controls only time averages.

**Rank 1.** On each specified family test whether
\[
 \limsup_{M\to\infty}\limsup_{p}\frac{[\,B_{\rm keep}-P_M^*\,]_+}{N_T}=0,\qquad
 B_{\rm keep}=\sum_{t\in I}\gamma_h(t)
 \left(\sum_{i\in\mathcal K_t}C_t(i)[w'(i)]_+
       -\sum_{i\in\mathcal K_t}C_t(i)[-w'(i)]_+\right).                 \tag{10}
\]
This is a smaller time-site comparison on both signs. The exact relation is
\[
 B_0-P_M^* = B_{\rm keep}-P_M^*+(D_+-D_-)
                         +\langle D_f,(R_J-R_{J'})d\rangle .             \tag{11}
\]
By (2), (5) and (9) the absolute difference of the excesses is \(O_{\eta,\varepsilon}(T^{5/28}+N_T/\sqrt G+N_T/G)\). The normalized error vanishes already at fixed \(M\), so (10) is also necessary for the original payment. The spatial correction in (11) can have either sign.

The gap is the allocation of positive cold height between the two signs of \(w'\) where the neighboring negative depth is small. For example, a cold coordinate positive throughout its tested neighborhood supplies zero to the depth cost (7) while its retained visit carries its full signed height in (10). This explains the limitation of (7) without asserting that an arbitrary pattern of such visits is a true critical orbit. On a genuine decision family the inherited transfer forces \(B_{\rm keep}\ge P_M^*+\varepsilon N_T/2\) eventually for sufficiently large fixed \(M\). By (4), this would require at least \(c_{\eta,\varepsilon}T^{3/4}/G\) of tapered *positive-adjoint* retained cold mass, as well as enough signed weight to cover the negative-adjoint visits. The mass condition alone gives no converse.

## Transfer with the full price and slack

For clarity, the finite identity through the arithmetic comparison is
\[
 \begin{aligned}
 Y_{\rm rem}-B_{\rm keep}
  &=\Delta_{\rm lines}+\langle D_f,P_h+D_h^+\rangle
       +\langle D_f,\Pi_{J'}d\rangle+D_+-D_-,\\
 P_h&=Q\,\mathbb E_h\sum_{t=a_0-k}^{a_0}C_t,\qquad
 D_h^+=Q_+\mathbb E_h(C_{a_0-k-1}-C_{b-k-1}).
 \end{aligned}
\]
Here \(\Delta_{\rm lines}=Y_{\rm rem}-\sum_i\nu_i(Kf)_i(Kh)_i=O_{\eta,\varepsilon}(N_T/G)\). The prefix and positive-sector endpoint scores cost \(O_{\eta,\varepsilon}(\sqrt{q+1}+M^3N_T/q+\sqrt{1+\sqrt T/q})\). These are the R284 charges with the exact individual endpoint \(t=b-k\) omitted from the interior. All new cuts were applied after transfer to the physical product. The projector was calculated against total \(d\) before the time truncation. Applying a Gram estimate to the truncated occupation would require a separate argument. [R284 (3)–(9)](gpt-signed-lag-two-shift-284.md)

Let \(\Xi\) be the original symmetric interval of radius \(\lfloor\sqrt T/G\rfloor\). \(X_\Xi\) retains the original ordered \(u_hu_{h'}L_{hi}L_{h'i}\) pairs with \(h'-h\notin\Xi\) at weight \(\mathbf1_{i\in S,z_i>0}v_i/\pi_i\). With \(\mathcal V=\sum_Sv_i\{([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\}\) and \(e_M=M^{-1}+1/\log(2+M)\), R283 (12) and (11) give
\[
 \limsup_p\frac{|B_{\rm keep}-P_M^*-H|}{N_T}\ll_{\eta,\varepsilon}e_M,\qquad
 \limsup_p\frac{|X_\Xi-P_M^*-\mathcal V-2(B_{\rm keep}-P_M^*)|}{N_T}
 \ll_{\eta,\varepsilon}e_M .
\]
Positive part is 1-Lipschitz. Thus a uniform payment in (10) excludes a decision-size hinge here, and genuine positive iterated excess transfers back with factor two and the exact slack. The stronger comparison of \(X_\Xi\) against the price alone remains open. [R282 slack audit](gpt-independent-audit-282.md) · [R283 transfer audit](gpt-independent-audit-283.md)

In particular the physical finite compensation used here is R283 (2),
\[
 H+P_M^*=\sum_Sv_iJ_i^0+\langle u_0,y\rangle+(H-\mathcal J_M)
       +L_D+E_{\rm cut}+\sum_Sv_i(J_i^2-J_i^0-d_i^*).
\]
It keeps the shallow return, sector lift and edge price at \(o_M(N_T)\), and the \(H-\mathcal J_M\) and signed gate differences at normalized prime-limsup cost \(O_\eta(1/M)\). No allocation is recomputed and the deep and warm payments enter once.

The first-tail interpretation retains R273's terminal negative bulk including ties, excluding the mark. With \(A_N=P_N|_{\mathrm{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\xi=(A_NA_N^*+\xi I)^{-1}\), both exterior terms use \(\xi=G^2/T\) in
\[
 H=\langle \xi P_N A_b-A_b(0)q_N,R_\xi v_N\rangle
 -\langle \theta\mathbf1+|x_{a_0}|+\Omega,v\rangle
 +\langle Q_+\delta_b,A_N^*R_\xi v_N\rangle,\qquad \Omega=\sum_I c_t .
\]
The ordinary range \([0,G^3/T)\), marked range \((G/T,G^2/\sqrt T)\) and \(O(N_T/G)\) speed price apply. Removal of a marked forcing column in (5) has no effect on the marked receiver coefficient in this identity. [R273 receiver](gpt-augmented-negative-receiver-273.md)

For R272 keep \(m_I=d_0-1,\ r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2},\ \rho_0=T^{-3}G^{-4}\) and the full bracket
\[
 -m_I\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_l,t_r\rangle
 =H+O(N_TG^{-1/4}+T^{-5/4}).
\]
It uses both smoothed donors, the central binomial polynomial, the terminal time-power approximation \(m_I\|\delta_b-((I+C_b^{\rm lin})/2)^T\delta_{3T}\|=o(N_T)\) or its matched smooth signed activity on \(w'-t_r\) in **R272 notation**. Drift tests \(w-t_r\) including its pre-\(3T\) contribution. The marked and bulk increments include exponent zero, and the first rectangle needs the actual signed adjoint prefix and every matching payment. Under the inherited premises the honest affine defect vanishes and static Abel costs \(O(1+G^2)\). Inside \(\mathcal S_{270}\) keep both Schur exterior legs, the real left Gram cut \((0,T^{-1/2})\) before coupling, the right cut \((0,T^{3/2}G^2]\), both marked linear terms, marked quadratic, real weight and its unit atom, signed phase, diagonal, recentering and signed baseline. Equation (10) supplies no new estimate for those premises, the growing-energy branch or the ordinary prime theta limit. [R272 bracket](gpt-signed-annulus-defect-pairing-272.md) · [Audited inherited conditions](gpt-independent-audit-284.md)

## Finite evidence and replay

The checker binds the two mission files and 21 source paths including the coordinator record. It uses the pinned R283 physical constructor for the mask, original receiver and charge. At 1024-bit Arb precision it checks the joint Gram solve against (3), the two summands in (5), and the signed identity (11) on ten archived allocations and one additional timing control. For each tested lag and time pair it checks (8) by restoring the three exact residuals: the squared difference of the two step velocities, the squared mean of the change in \(\phi\) divided by two (normalized \(j\)), and the soft-mark deficit divided by two. It compares the mass in (7) with its finite telescoping upper bound and the sum of removed gross signs with its finite upper bound from (9). Each asserted zero enclosure contains zero and has absolute size below \(10^{-50}\).

The finite prefixes have \(a_0\le2\), so they use the R284 illustrative early/late blocks and the inherited finite Schur choices. The main controls use depth radius \(\max(1,\lfloor a_0/G\rfloor)\). At \(p=181\) the auxiliary timing uses prefix time 9, lags \(\{1,2\},\{6,7,8\}\), and depth radius 8 with the same original physical price and \(\theta\). The analytic amplitude cut adds no sites in these small controls. A separate reflected-pair solve exercises the nonempty Schur complement on the larger inputs. None of these finite rows is evidence of a qualifying prime family.

| Finite control | Positive kept | Negative kept | Positive removed | Negative removed | Full price |
|---|---:|---:|---:|---:|---:|
| \(p=97,\ \eta=1/200,\ M=2\), level cut | .767649 | .625672 | .002366 | .000818 | .011018 |
| Same input, auxiliary pair \(B_1=\{16,32\}\) | 1.015125 | 1.013434 | .006745 | .000189 | .011018 |
| \(p=53,\ \eta=119/1000,\ M=4\), level cut | .466530 | .192788 | 0 | .000430 | .309438 |

At \(p=97\) the auxiliary pair changes the sup from .164624 to .117987. Its raw contribution is zero while its signed complement correction is .135278. At \(p=53,\eta=1/20,M=4\), the pair's raw contribution is \(-.013233\), its complement is \(+.203406\), and the total correction is \(+.190173\). These directly distinguish the two operations in (5). The temporal filter removes both gross signs at \(p=97\), and removes only negative weight in the last table row. The retained net may increase.

From the repository root:

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-285-signed-cold-bulk-occupation-check.py \
  | cmp - research/paley-285-signed-cold-bulk-occupation-interval.jsonl
.venv/bin/python -B research/paley-284-signed-lag-two-shift-check.py \
  | cmp - research/paley-284-signed-lag-two-shift-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-cold-bulk-occupation-285.md > /dev/null
shasum -a 256 research/gpt-signed-cold-bulk-occupation-285.md \
  research/paley-285-signed-cold-bulk-occupation-check.py \
  research/paley-285-signed-cold-bulk-occupation-interval.jsonl
~~~

Checker SHA-256 **04505af079e90c0674ec2bd2e23687595214216b467ff14aab50ae1aacee5101**. Interval archive SHA-256 **349bd28768e6224968e458dde91829d6afbcebb62b727504dfe18c34d1a29645**. The delivery message records the digest of this report's final bytes.
