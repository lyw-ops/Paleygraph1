# R278 · Signed endpoint changes and the shallow hinge

Sole investigator's assessment for `cand:delayed-window-negative-tail`.

## Verdict

**Inconclusive for the critical first tail.** Equations (4)–(8) pay a common fraction of adverse and favorable endpoint flux on each actual hinge receiver. The price uses that receiver's own timed and threshold debit and an explicitly bounded fraction of the physical hinge. On some receivers the entire retained adverse flux is matched. What remains is a signed excess on specified receivers with its original remaining debit. The weighted positive part in (9) is equivalent to the assigned iterated test. I have neither bounded it by little-oh nor obtained a qualifying prime sequence with positive excess.

Two unconditional estimates make the comparison more local. In (3) an edge from the joint endpoint field at height \(s_j\) to receiver depth \(r_i\) costs subcritical total mass when \(r_i s_j>\ell/T\). In (10) the actual sum of masked Paley rows is within \(O(1/M)\) in counting norm of one masked row after the prime limsup. This also yields a two-sided localization estimate for a specified positive-shift test in (12).

## Hypotheses and the score

Fix \(\eta>0\) and both constants in \(\|x_b\|^2\asymp\sqrt T\). Take genuine primes \(p\equiv1\pmod4\), counting norms, \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ m=d-1,\ I=[l,b)\cap\mathbb Z\). Write \(j_*=\mathbf1/\sqrt n,\ P=I_n-j_*j_*^*,\ Q_\pm=(P\pm K)/2\). The real symmetric convolution \(K\) has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive generator, \(K^2=P\), and \(\max_{ij}|K_{ij}|=L_K/\sqrt n\) with \(L_K=O(1)\). Use the original norm or matching smooth scalar activity and first-rectangle adjoint hypotheses for the transfer below. Constants can depend on the fixed energy constants throughout.

The cold \(x\) and warm \(z\) start at zero with a common unit mark and bulk weights zero and \(1/(nT)\) respectively. Their map is \((u+K\phi(u))/2\), \(\phi_i(u)=\sqrt{u_i^2+4w_i}\). Write \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t)+z_t)/2,\ U=A_b-A_a,\ \Omega=\sum_I c_t,\ \theta=\eta d/\sqrt n\). The actual hinge is \(g=[-x_b-|x_a|-\Omega-\theta]_+\) off the mark and zero at it. Write \(H=\|g\|,\ v=g/H\) for \(H>0\), otherwise \(v=0\), and \(S=\operatorname{supp}v,\ O=S^c\). On \(S\), \(r_i=-x_b(i)>\theta\), and every cold positive visit on \(I\) is honestly empty. With \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\), \(\beta_i\) sums \((z_t(i))_+\) over \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor\) with \(|x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{s=0}^{J-1}|x_{t+s}(i)|<r_i/G\). It is zero off \(S\), equals the original \(d_i/v_i\) on \(S\), and \(V=\langle\beta,v\rangle\).

Use \(u_0,u_1,u_2\) equal to the actual \(A_b\) heights on \([0,t_0],(t_0,t_1],(t_1,\infty)\), where \(t_0=1/(TG^2),\ t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\). For \(E=(A_a-u_1)_+\) choose the least \(s\ge0\) with \(L_K\|(E-s)_+\|_1\le\eta d/4\). Put \(B=(E-s)_+,\ F=u_1-A_a+B,\ \gamma=F/(u_1-A_a)\) with zero at zero denominator. Let \(w_R=v\mathbf1_{R\le r<2R}\) on \(S\), \(R=2^j\theta,\ j\ge0\), and write \(R_i\) for the block of \(i\). At fixed \(M\ge1\) take \(h_0=M^{-3}/T,\ h_R=\max(h_0,M^2T^{-3/2}/R^2)\). Writing \(U_J\) for the mean of \(C_t+c_t\) on a time interval, the actual selector uses \(W=a(U_{[0,a)}+U_{[b-a,b)}+\alpha U_I)\) with \(\alpha=\min(1,T^{1/4}/(1+\|U_I\|))\). Form
\[
 \Gamma_R=\gamma\mathbf1_{W\le G^3|F|}\mathbf1_{h_0<|F|\le h_R},
 \quad y=\sum_R\Gamma_R Kw_R,\quad k=Q_-y .
\]
Every \(\Gamma_R\) is a diagonal multiplier in \([0,1]\). The signed threshold density on each receiving site is
\[
 b_i=\theta-(KB)_i+\big(K[(1-\Gamma_{R_i})u_2]\big)_i,
 \quad B_{\rm th}=\sum_{i\in S}v_i b_i
 =\langle\theta\mathbf1+Ku_2-KB,v\rangle-\langle u_2,y\rangle.
\]
Indeed \(b_i\ge\theta/4\) by the two original flatness budgets \(\theta/4,\theta/2\).

**Only now** set \(\ell=\log(2+G),\ B_0=\ell^2,\ h=(TB_0^3)^{-1},\ h^+=B_0T^{-1/4}\). Use \(U_{\rm mid}=\mathbf1_{O\cap\{h<|U|\le h^+\}}U,\ S_0=S\cap\{r\le h^+\}\). Our starting scalar is exactly R277 (8),
\[
 D=U_{\rm mid}+\mathbf1_{S_0}(g+\theta\mathbf1_S+\beta),\qquad
 \mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle.       \tag{1}
\]
The \(\theta\) on the shallow support has unit weight before testing by \(k\). The debit includes all of \(S\), even where \(D\) vanishes. [R277 study](gpt-signed-warm-transport-277.md) · [R277 audit](gpt-independent-audit-277.md)

## Transport to the genuine signed rows

Write \(\delta_t=x_{t+1}-x_t\) and \(\mu_t=j_*^*\phi^0(x_t)/2\). The cold midpoint gives \(Q_+ A_t=Q_+\delta_t\) and \(j_*^* A_t=\mu_t\), since the states are centered. Consequently
\[
 (I-Q_-)U=Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j_*,
 \qquad (I+K)U=2Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j_* .
\]
Both norms are \(O(1+T^{1/16})\) by the R276 prefix speed and mean estimates. On \(S\), \(0\le D_i\le r_i\) and \(U_i=g_i+\theta+\Omega_i+(x_a(i))_+\le r_i\). The positive prefix on \(S\) is bounded in norm by \(\|\delta_a\|\) using the first visit at \(l\). R277 (7) gives \(\|\mathbf1_S\Omega-\beta\|\ll_\eta 1+T^{1/4}/G\). Also \(\|U\|+\|D\|\ll T^{1/4}\), \(\|v\|_1\ll_\eta T^{3/4}\), and \(\|y\|_\infty\le L_K\|v\|_1/\sqrt n\) by positivity and the disjoint receiver sum.

For later use the following estimates are uniform in all *real* site weights \(|m_i|\le1\). At fixed \(M\),
\[
 |\langle D,y-k\rangle|\ll_{\eta,M} T^{1/4}/\ell^2,\qquad
 \sum_{i\in S} v_i\,|-(KD)_i-(g_i+\theta+\beta_i)|
       \ll_\eta T^{1/4}/\ell^2 .                                    \tag{2}
\]
For the first, replace \(D\) by \(U\) on each test, then use the displayed sector identity. The small exterior changes have norm \(O(T^{1/4}/B_0)\) by R275 (5) with \(q\asymp a/B_0^2\) and the terminal first norm. Here clipping the prefix at height \(h\) costs at most \(\sqrt{2q}+(h\sqrt n)^{1/2}(a/q)^{1/4}\) by averaging its last \(q\) negative factors, using nonexpansivity and the prefix energy budget. The large exterior and deep hinge together occupy a set \(X\) of \(O(T/B_0^2)\) sites. For sufficiently large primes at fixed \(M\), (10) below gives \(\|y\|+\|k\|=O_{\eta,M}(1)\) independently of (2). To bound \(k_X\), use \(2k=y-Ky-j_*j_*^*y\) and \(\mathcal A=\{|F|>h_0\}\) of size \(O(M^6 T^{5/2})\). For a unit \(f\) supported on \(X\), the R275 fourth moment gives \(\|\mathbf1_{\mathcal A}K f\|\ll M^{3/2}(T^{-1/8}+\sqrt{|X|/T})\). By duality this bounds \(\|(Ky)_X\|/\|y\|\) when \(y\ne0\). The direct term costs \(\sqrt{|X|}\|y\|_\infty\), the mean costs \(\sqrt{|X|/n}\|y\|\), and hence \(\|k_X\|\ll_{\eta,M}1/\ell^2\). Their pairing with the discarded heights costs \(O_{\eta,M}(T^{1/4}/\ell^2)\). Tested on \(y\), their first norm is at most \((\|U\|^2+\|x_b\|^2)/h^+\), multiplied by \(\|y\|_\infty\). The shallow difference uses the timed and prefix norm estimates above. For the second assertion, test the same difference \(U-D\) against \(K(mv)\). Its norm is at most one and its sup norm at most \(L_K\|v\|_1/\sqrt n\). Use \(KU=-U+(I+K)U\) and the hinge formula for \(U_i\). Taking the supremum over \(|m_i|\le1\) proves the weighted absolute bound on receiver errors. Absolute values here are taken *after* the signed kernel sum. This argument would fail for a general vector of the same norm as \(U\). [R275 prefix estimate](gpt-signed-middle-height-pairing-275.md) · [R276 endpoint estimates](gpt-signed-depth-band-comparison-276.md)

At a sending index \(j\) use \(s_j=|U_j|\) on the retained exterior band, \(s_j=r_j\) on \(S_0\), and zero otherwise. Thus \(\sum_j s_j|D_j|\le\|U\|^2+\|x_b\|^2\). Trim the edges by
\[
 f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\quad(i\in S).
\]
Both the masked and the unmasked edge deletions cost in total variation at most
\[
 \sum_{i,j:\ r_i s_j>\ell/T}v_i|K_{ij}D_j|
 \le \frac{L_K T}{\ell\sqrt n}\langle r,v\rangle\sum_j s_j |D_j|
 \ll_\eta T^{1/4}/\ell .                                            \tag{3}
\]
In particular the remaining sending height is at most \(O_\eta(\ell T^{-1/2})\), and is smaller for deeper receivers. This bound concerns the joint field in (1). The R275 rule \(R^2|F(j)|\le M^2T^{-3/2}\) on active blocks concerns a different height. No endpoint cut was used to construct \(\Gamma_R\).

## Matching the two signs within a Paley row

For each original receiver, including \(i\notin S_0\), calculate
\[
 A_i=\sum_j(f_{ij})_+,\quad N_i=\sum_j(-f_{ij})_+,\qquad
 p_i=\sum_j\Gamma_{R_i}(j)(f_{ij})_+,\quad
 n_i=\sum_j\Gamma_{R_i}(j)(-f_{ij})_+ .
\]
Here \(A_i,N_i\) are scalar edge sums, while \(A_t\) above is a cold orbit row indexed by time. The part of the sign cancellation furnished by the genuine orbit is
\[
 e_i=A_i-N_i-(g_i+\theta+\beta_i),\qquad
       \sum_i v_i |e_i|\ll_\eta T^{1/4}/\ell .                       \tag{4}
\]
This follows from (2) and (3). It gives the same error price if the common fraction of both signs is chosen *after* observing their sizes. Inserting absolute values into \(KU\) would leave \(A_i+N_i\) and would lose this estimate.

Set \(a_i^+=p_i/A_i,\ a_i^-=n_i/N_i\), assigning fraction one to an empty sign class. Define
\[
 \delta_M=1/(2\sqrt M),\qquad
 t_i=\min\!\left(a_i^+,a_i^-,1-\delta_M,
                   \frac{b_i+\beta_i}{\theta+\beta_i}\right),\quad
 c_M=\sum_i t_i v_i^2,\quad \rho_i=b_i+\beta_i-t_i(\theta+\beta_i).  \tag{5}
\]
All sums involving receiver weights run over \(S\). The threshold ratio uses the actual signed \(b_i\), and \(\rho_i\ge0\). The two remaining fluxes \(p_i-t_i A_i\) and \(n_i-t_i N_i\) are nonnegative. These are the largest simultaneously matched fractions subject to the two stated caps at each site. The slack \(\delta_M\) is a choice for transferring through \(H\) with a controlled error. No cap is a hypothesis on a prime.

The common part of adverse flux, \(t_i A_i\), is matched by \(t_i N_i\) from that same physical row and \(t_i(\theta+\beta_i)\) from its own debit, up to \(t_i e_i\) and **exactly** \(t_i g_i\). The last quantity contributes \(c_M H\) after weighting by \(v_i\). When \(a_i^+\) attains the minimum the entire retained adverse flux at that site has been matched in this sense. If the favorable fraction attains the minimum strictly below the adverse fraction, the favorable flux is exhausted and adverse flux can remain. At either of the other two caps both signs can remain. Thus the surviving adverse flux requires an actual difference of sign-retention fractions or a binding debit or hinge cap. The matched count alone provides no sign bound for the sum of the surviving receivers.

Define the signed remainder
\[
 \mathcal R_M=\sum_{i\in S}v_i\{(p_i-t_i A_i)-(n_i-t_i N_i)-\rho_i\}
                     +\langle u_0,y\rangle .                          \tag{6}
\]
The receiving weights of the *difference* in sign retention can also be isolated without subtracting gross fluxes left by a binding cap. Put \(s_i^*=\min(a_i^+,a_i^-)\) and \(h_i^{\rm phys}=g_i+\theta+\beta_i\). The exact brace in (6) is
\[
 A_i[a_i^+-a_i^-]_+ - N_i[a_i^--a_i^+]_+
 +(s_i^*-t_i)(h_i^{\rm phys}+e_i)-\rho_i .                          \tag{6a}
\]
When the caps are slack there is just one sign at each receiver. If a cap binds, the unmatched *common* fraction multiplies the physical height, with weighted error bounded by (4). Even very large nearly equal edge sums are priced at their signed difference in this term. In particular the adverse sign imbalance receives weight \(v_i A_i\), and the opposite imbalance receives weight \(v_i N_i\). The residual physical cost and its matching \(-v_i\rho_i\) both matter when using this expression.

For finite inputs let \(L_D=\langle D,y-k\rangle\) and let \(E_{\rm cut}\) be the **signed** sum of \(-v_i\Gamma_{R_i}(j)K_{ij}D_j\) on the deleted edges of (3). Exactly,
\[
 \mathcal J_M=c_M H+\mathcal R_M+L_D+E_{\rm cut}+\sum_i v_i t_i e_i .
                                                                         \tag{7}
\]
Indeed the masked flux before matching is \(\sum_i v_i(p_i-n_i)\), up to \(E_{\rm cut}\), and \(\sum_i v_i(\beta_i+b_i)=V+B_{\rm th}\). This explains why the deep share of \(V\) and the original shallow return must both be kept even after the edge cut. The total absolute price of the last three terms of (7) is \(O_{\eta,M}(T^{1/4}/\ell)\). In particular one may drop receivers with \(p_i=t_i A_i\) from an *upper* estimate of the brace in (6), retaining them for its two-sided value.

R275–277 give \(\limsup_p T^{-1/4}|H-\mathcal J_M|\ll_\eta M^{-1}\) at each fixed \(M\). Since \(0\le c_M\le1-\delta_M\), transferring (7) gives
\[
 \limsup_{p\to\infty}T^{-1/4}
 \left|\mathcal J_M-\frac{\mathcal R_M}{1-c_M}\right|
 \ll_\eta \frac{1}{M\delta_M}=\frac{2}{\sqrt M}.                     \tag{8}
\]
The compensating finite term before division is \(+c_M(H-\mathcal J_M)\). Dropping it at fixed \(M\), or comparing the bare remainder when \(1-c_M\) is small, would give a different claim. For the empty hinge all scores, including \(c_M\), vanish.

**Ranked test 1.** Bound
\[
 \limsup_{M\to\infty}\limsup_{p\to\infty}
 \frac{[\mathcal R_M]_+}{(1-c_M)T^{1/4}}.                            \tag{9}
\]
The desired value is zero. Only the actual residual adverse weights \(v_i(p_i-t_iA_i)\) can supply new positive flux. The exact opposite weights, unused local debits \(v_i\rho_i\), and original shallow return appear in (6). A sufficient extra sign test would place every adverse retention fraction below the favorable one and both caps, so every residual adverse flux vanishes. The estimates above require no such ordering. The positive-part Lipschitz bound and (8) prove equivalence in the prescribed order of limits. They do not give the missing sign.

## A counting-norm estimate for the actual masked test

Write \(L=\gamma\mathbf1_{W\le G^3|F|}\mathbf1_{|F|>h_0}\). It is common to all blocks. The same genuine fourth moment used in R275 to estimate a *scalar* tail gives a *vector* comparison here,
\[
 \|L Kv-y\|\ll_\eta M^{3/2}T^{-1/8}+M^{-1}.                         \tag{10}
\]
Indeed \(L Kv-y=\sum_R L\mathbf1_{|F|>h_R}K w_R\). For each block Hölder, \(\#\{|F|>s\}\ll\sqrt T/s^2\), and the counting fourth moment \(\|Kw\|_4\ll n^{-1/4}(\|w\|+p^{-1/8}\|w\|_1)\) bound the summand's norm by
\[
 C T^{-5/8}h_R^{-1/2}(\|w_R\|+T^{-3/8}\|w_R\|_1).
\]
For \(h_R>h_0\) the inverse cutoffs form a geometric progression with sum \(\le4/(3h_0)\), and \(\sum\|w_R\|^2\le1\). Treat all blocks tied at \(h_0\) by applying their one common multiplier to the sum of their receivers. This bounds all the first terms together by \(O(M^{3/2}T^{-1/8})\). For the first-norm terms use \(h_R^{-1/2}\le T^{3/4}R/M\) and \(\sum R\|w_R\|_1\le\langle r,v\rangle\ll T^{1/4}\), also on the tied group. This proves (10). In particular \(\limsup_p\|k\|\le\limsup_p\|y\|\le 1+C_\eta/M\) at fixed \(M\). The error in using the common row against a norm-\(O(T^{1/4})\) test can still be of order \(T^{1/4}/M\). Equations (4)–(9) use the actual masks throughout.

The dyadic prefix bound \(O_\eta(\ell)\) and R277's endpoint band are shared inputs from R277. Estimate (10) uses the genuine Paley fourth moment and the actual relation between \(h_R\) and \(R\), beyond nesting. No receiver-mean shift is made. The compensated exterior-mean draft's quadratic and its fractional allocation of the threshold are consequently not credits in (5).

### Simultaneous low- and large-change control for a positive shift

Here is an application of (10) to the direction suggested by the low-change draft. We specify a different positive shift and low cutoff, and prove the large-change estimate directly on the shifted row. Put
\[
 E_0=O\cap\{|U|\le T^{-1}\ell^{-3}\},\quad C=Q_-P_{E_0}Q_-,
 \quad\lambda=\ell^{-1},\quad z_\lambda=(C+\lambda I)^{-1}k,
 \quad k_\lambda=\lambda z_\lambda
\]
on the actual negative sector, with \(P_E\) a physical coordinate projector. From \(k-k_\lambda=Q_-P_{E_0}z_\lambda\) the exact correction to the whole warm score is
\[
 -\langle\Omega,k-k_\lambda\rangle
   =-\langle P_{E_0}Q_-\Omega,P_{E_0}z_\lambda\rangle .              \tag{11}
\]
The spectral multipliers \(s/(s+\lambda)^2\le1/(4\lambda)\) and \(\lambda/(s+\lambda)\le1\) give \(\|P_{E_0}z_\lambda\|\le\|k\|/(2\sqrt\lambda),\ \|P_{E_0}k_\lambda\|\le\sqrt\lambda\|k\|/2,\ \|k_\lambda\|\le\|k\|\). For \(e_t=z_t-x_t\), telescoping the two actual steps gives \(Q_-(\Omega-U)=Q_-(\delta_b-e_b+e_l)\), of norm \(O(1)\) by the same-start comparison. Together with the endpoint identity before (2), this gives \(\|Q_-\Omega-U\|\ll1+T^{1/16}\). The terminal first norm and R275 (5) with \(q\asymp a/\ell^2\) give \(\|P_{E_0}U\|\ll T^{1/4}/\ell\). Using (10), the absolute price of (11) at fixed \(M\) is \(O_{\eta,M}(T^{1/4}/\sqrt\ell)\).

Let \(X=(O\cap\{|U|>h^+\})\cup(S\setminus S_0)\). Then \(|X|\ll T/\ell^4\) and \(|E_0^c|\ll_\eta T^{5/2}\ell^6\) by endpoint energy and \(|S|\ll_\eta T^{3/2}\). For any unit test \(f\) supported on \(X\),
\[
 \|P_{E_0^c}Kf\|
 \le |E_0^c|^{1/4}\|Kf\|_4
 \ll_\eta \ell^{3/2}(T^{-1/8}+\sqrt{|X|/T})
 \ll_\eta \ell^{-1/2}.
\]
Since \(Kk_\lambda=-k_\lambda\), use duality on \(P_{E_0^c}k_\lambda\) and contraction on its complement. This proves
\[
 \|P_Xk_\lambda\|+\|P_{E_0}k_\lambda\|\ll_{\eta,M}\ell^{-1/2}.
                                                                         \tag{12}
\]
This derivation uses a fourth-moment test in the reverse direction on the complement of the low-change set. Merely inserting \(k_\lambda\) into R277 (4) would miss that argument.

For example, at fixed \(M\) take \(D'\) equal to \(D\) on \(S_0\) and the exterior \(T^{-1}\ell^{-3}<|U|\le h^+\), and zero elsewhere. Then
\[
 \mathcal J_M=-\langle D',k_\lambda\rangle - V-B_{\rm th}
                 +\langle u_0,y\rangle+O_{\eta,M}(T^{1/4}/\sqrt\ell).
\]
To see this, first restore the R277 warm score at \(O_{\eta,M}(T^{1/4}/\ell)\) price, use (11), then pair \(Q_-\Omega\) with \(k_\lambda\). Replacement by \(U\) in that pairing costs \(O_{\eta,M}(1)\) by the negative-sector telescope. The discarded parts of \(U\) cost \(\|U\|(\|P_Xk_\lambda\|+\|P_{E_0}k_\lambda\|)\), and the shallow change from \(U\) to \(D\) uses (2)'s timed and prefix norm estimates. All three original payment terms retain their values. This auxiliary bound does not establish a sign for (9), or a large-change estimate for the draft's different pair \((\ell^{-6},T^{-1}\ell^{-15})\). [Bound low-change draft](../coordination/drafts/round-277-low-change-dual-resolvent.md)

## Transfer through the physical hinge

Use (8) only with the original comparison through \(H\). In R273 let \(N\) be the actual terminal negative bulk including ties, without the mark, \(A=P_N|_{\mathrm{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\sigma=(AA^*+\sigma I_N)^{-1}\), and \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\). At \(\sigma=G^2/T\),
\[
 H=\langle\sigma P_N A_b-A_b(0)q_N,R_\sigma v_N\rangle-D_v
     +\langle Q_+\delta_b,A^*R_\sigma v_N\rangle .
\]
The last term costs \(O(T^{1/4}/G)\). The ordinary zero atom and signed soft mark use the same shift, retaining the ordinary \([0,G^3/T)\) and marked \((G/T,G^2/\sqrt T)\) ranges after the inherited paid cuts. [R273 real shift](gpt-augmented-negative-receiver-273.md)

At \(r=G/T\) use the original R272 centered \(C_b=KPM_bP\), minus at bulk ties and the true marked slope. Write \(w=Pv,\ w'=(I-L_\rho)w,\ t_r=(I-P_r)w',\ v_o=L_\tau w'\), with \(\rho=T^{-2}G^{-2},\ \tau=G/\sqrt T\) and outgoing \(\rho_0=T^{-3}G^{-4}\). Here \(P_r\) is the original low output projection and \(L_t\) the original smooth pencil cut. For the true smoothed low and exceptional high inputs \(x_L,x_H\) at radius \(T^{-3/4}\sqrt G\) and central binomial polynomial \(B_c\), the full bracket is
\[
 -m\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z-(E_v-E_r)+\langle x_l,t_r\rangle
 =H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Specifically \(Y=\delta_b-((I+C_b)/2)^T\delta_{3T}\) uses a time power, \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle\). The drift \(x_b-x_l-m\delta_b\) tests \(v,t_r\) in \(E_v,E_r\) and \(Z=D_v+\langle x_l,v\rangle\). Thus the complementary activity tests \(w'-t_r\), the drift tests \(w-t_r\), and the prefix on \(t_r\) returns with plus sign. Retain \(m\|Y\|=o(T^{1/4})\) or the matching smooth scalar activity on its own signed stream, with every unpaid bulk and marked increment through exponent zero. The first-rectangle reading carries the signed adjoint prefix and all matching adjoint payments, vanishing honest affine defect and \(O(1+G^2)\) static Abel cost.

In \(\mathcal S_{270}\) the scored mean is \(m\mu_b\langle PM_bj_*,L_\rho w\rangle\). For \(A_E=B_{EE}+iI,\ W_E=B_{ED'}\), use
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2},
\]
\(H_D=\Im D_{\rm eff},\ K_D=H_D^{-1/2}(\Re D_{\rm eff})H_D^{-1/2}\). Both legs carry \(H_D^{-1/2}W_E^{\mathsf T}A_E^{-1}\). The small real left Gram projection precedes its couplings. The right leg keeps the original \(J_gD_g U_{\rm Gram}^{\mathsf T}v\) with the \((0,T^{3/2}G^2]\) cut. Keep bilinear transposes, the two linear marked terms and the marked quadratic. At \(b_*=T^{3/4}G\) the real weight includes its unit atom through \(|\kappa|\le\sqrt{b_*}\), with signed phase weight \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\). The diagonal, recentering and signed baseline retain their original signs and coefficients once. The allocation (5) spends only the indicated units of the physical comparison. [R272 full ledger](gpt-signed-annulus-defect-pairing-272.md) · [R277 transfer specification](gpt-independent-audit-277.md)

## Finite evidence and replay

The checker binds both R278 mission files and their 17 input references including the coordinator record. It reconstructs the genuine cold and warm orbits in 1024-bit Arb/Acb arithmetic, compares (1) at \(M=2\) with all seven R277 interval rows, and checks (7) with the three *finite signed* error terms at \(M=1,2\). It verifies the common-mask difference vector coordinate by coordinate. On the smaller orders through 181 it also checks the exact shifted warm correction, leakage equation and negative-sector relation. The archived quantities enclose finite physical-orbit values. The table shows rounded midpoints at \(M=2\).

| Prime | \(\eta\) | Retained adverse \(\sum v_i p_i\) | Matched adverse \(\sum v_it_iA_i\) | Remaining favorable | Remaining debit | \(\mathcal R_M\) | Original (1) |
|---:|:---|---:|---:|---:|---:|---:|---:|
| 13 | 3/1000 | 0 | 0 | 0 | .006430 | −.006430 | .023111 |
| 53 | 119/1000 | .390030 | .317662 | .026771 | .074745 | −.016383 | .143934 |
| 97 | 1/200 | .347582 | .226788 | .036698 | .001781 | .083196 | .185610 |
| 181 | 119/1000 | .423077 | .295653 | .049038 | .083038 | .001667 | −.001624 |
| 389 | 1/200 | .558349 | .368379 | .106731 | .004456 | .089850 | .225953 |
| 2069 | 1/200 | .981822 | .670018 | .218574 | .010731 | .085823 | .205154 |
| 53 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

At 53 with a nonempty hinge the edge cutoff removes a signed \(+.159022\) and the weighted row defect is approximately \(-.155561\). Either would be misleading in isolation. At 2069 and \(M=1\), 16 of 66 receivers attain the adverse-retention minimum strictly, \(c_M\simeq.007951\), and \(\mathcal R_M\simeq-.011365\). At \(M=2\) on that prime the hinge cap binds and \(c_M\simeq.646447\). In (6a) at \(M=2\), the signed imbalance at 2069 is \(+.022452\) and the cap leaves a further physical cost \(+.066636\), before its finite row defect and the debit. All seven primary controls have an empty deep hinge at the analytic cutoff. A supplementary 2069 run takes the upper cut halfway between the least hinge depth and the largest depth with positive timed payment, using the smaller of the original lower cut and half the new upper cut. The masks remain the original ones. This puts 62 of 66 sites in the deep hinge, carrying the full timed debit of approximately \(4.37964\times10^{-5}\). The finite identities (6a) and (7) hold with those modified heights at both values of \(M\). These controls check matching, clipping and compensation. They do not verify a uniform sign, the critical activity hypotheses, or the prime limsup.

Run from the repository root in zsh. The pipes compare stdout directly with the saved intervals.

~~~sh
cd /Users/lyuyuwei/Paley
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-277-signed-warm-transport-check.py \
  | cmp - research/paley-277-signed-warm-transport-interval.jsonl
.venv/bin/python -B research/paley-278-signed-endpoint-shallow-hinge-check.py \
  | cmp - research/paley-278-signed-endpoint-shallow-hinge-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-endpoint-shallow-hinge-278.md > /dev/null
shasum -a 256 research/gpt-signed-endpoint-shallow-hinge-278.md \
  research/paley-278-signed-endpoint-shallow-hinge-check.py \
  research/paley-278-signed-endpoint-shallow-hinge-interval.jsonl
~~~

Replay source SHA-256 `add716076ed5f9cb3bfa3af54f34920c5b46532b3481ae8fd5d27f08588bf7e3`.
Interval archive SHA-256 `00e028ebf35474e24a56fc050f540fb475389eb491ec96386498aab2748e262d`.
The delivery message supplies the final whole-file digest of this report. Independent review is separate.
