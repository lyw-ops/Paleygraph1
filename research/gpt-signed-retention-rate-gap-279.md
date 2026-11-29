# R279 · Which physical senders can change signed retention?

Sole investigator's assessment for `cand:delayed-window-negative-tail`. Scope ends at the critical first tail.

## Verdict

**Inconclusive on R278 (9).** I obtain a two-sided localization in the *original* normalized remainder. At fixed \(M\), the last height filter has a signed cost \(O_\eta(M^{-1})\) in units of \(T^{1/4}\) after the prime limit, even if each receiver's sign is chosen after observing the flux. The time filter has a different effect. Its uncompensated signed increment, up to the same price, comes only from terminal deep senders with a much smaller cold prefix, with an explicit upper bound on their actual positive occupation. The possible **positive** increment there is at most half the excess of that row's original signed threshold density above its lower envelope in (10). Whether the remaining signed flux exceeds its remaining debit is open.

Equation (11) gives a necessary condition for failure using just a common sender mask, a specified deep field, and the original receiver allocation. The comparison has two-sided normalized error \(O_\eta(M^{-1/2})\) after taking primes first. The two finite leads about the centered time increment have opposite signs in outward arithmetic.

## Class and exact score

Fix \(\eta>0\) and both constants in \(\|x_b\|^2\asymp\sqrt T\). Take qualifying genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ \ell=\log(2+G)\), \(a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ m=d-1,\ I=[l,b)\cap\mathbb Z\). Norms are counting norms. The real symmetric convolution \(K\) has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive generator, \(K^2=P=I_n-j_*j_*^*\), \(j_*=\mathbf1/\sqrt n,\ Q_\pm=(P\pm K)/2,\ L_K=\sqrt n\|Ke_0\|_\infty=O(1)\).

Both physical orbits start at zero and iterate \((x+K\phi(x))/2,\ \phi_i(x)=\sqrt{x_i^2+4w_i}\), with common unit mark and respective bulk weights zero and \(1/(nT)\). Write \(x,z\) for cold and warm, \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t)+z_t)/2,\ U=A_b-A_a,\ \Omega=\sum_I c_t,\ \theta=\eta d/\sqrt n\). Use the off-mark hinge \(g=[-x_b-|x_a|-\Omega-\theta]_+\), zero at the mark, \(H=\|g\|,\ v=g/H\) if \(H>0\), otherwise \(v=0\). On \(S=\operatorname{supp}v\), let \(r_i=-x_b(i)>\theta\). The positive cold visits on \(I\) are honestly empty there. The original activity and signed first-rectangle conditions apply as specified below. All prime limits are through this class with \(M\ge1\) held fixed.

On \(S\), \(\beta_i\) sums \((z_t(i))_+\) over \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor,\ |x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{s=0}^{J-1}|x_{t+s}(i)|<r_i/G,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). Set it zero off \(S\). Keep \(V=\langle\beta,v\rangle\) on all of \(S\). Use \(u_0,u_1,u_2\) equal to the actual values of \(A_b\) on \([0,t_0],(t_0,t_1],(t_1,\infty)\) respectively, \(t_0=(TG^2)^{-1}\), \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\). Set \(E=(A_a-u_1)_+\), \(B=(E-s)_+\) with the least \(s\ge0\) such that \(L_K\|B\|_1\le\eta d/4\). Then \(F=u_1-A_a+B=\gamma(u_1-A_a)\), \(0\le\gamma\le1\) with zero at zero denominator.

For any of the time intervals \(J'\), let \(Z_{J'}\) be the mean of \(C_t+c_t\) there. The actual time statistic is \(W=a(Z_{[0,a)}+Z_{[b-a,b)}+\alpha Z_I)\), \(\alpha=\min(1,T^{1/4}/(1+\|Z_I\|))\). On block \(R\le r_i<2R,\ R=2^j\theta,\ j\ge0\), denote the restricted receiver by \(w_R\). Take \(h_0=M^{-3}/T,\ h_R=\max(h_0,M^2 T^{-3/2}/R^2)\). Define the successive multipliers
\[
 m_0=\gamma\mathbf1_{|F|>h_0},\quad m_1=m_0\mathbf1_{W\le G^3|F|},
 \quad m_{2,i}=\Gamma_{R_i}=m_1\mathbf1_{|F|\le h_{R_i}}.
\]
Let \(y=\sum_R\Gamma_R Kw_R,\ k=Q_-y\). The actual charge is
\(b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i,\ B_{\rm th}=\sum v_i b_i\).

Use \(h=(T\ell^6)^{-1},\ h^+=\ell^2T^{-1/4}\). The joint field \(D\) is \(U\) on \(S^c\cap\{h<|U|\le h^+\}\), \(g+\theta+\beta\) on \(S_0=S\cap\{r\le h^+\}\), and zero otherwise. The sending height \(s_j\) on those two parts is \(|U_j|\) and \(r_j\), zero elsewhere. Form \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\) on the original receivers. Throughout the argument,
\[
 A_i=\sum_j(f_{ij})_+,\quad N_i=\sum_j(-f_{ij})_+,\quad
 p_i=\sum_j m_{2,i}(j)(f_{ij})_+,\quad n_i=\sum_j m_{2,i}(j)(-f_{ij})_+ .
\]
In particular \(\sigma_i=A_i-N_i=g_i+\theta+\beta_i+e_i\), with \(\sum v_i|e_i|\ll_\eta T^{1/4}/\ell\) by R278 (4). The sign fraction on an empty sign class is one. Freeze
\[
 t_i=\min\!\left\{p_i/A_i,n_i/N_i,1-\delta_M,
             (b_i+\beta_i)/(\theta+\beta_i)\right\},\quad
 \delta_M=1/(2\sqrt M),\quad c_M=\sum_i t_i v_i^2,\quad
 \rho_i=b_i+\beta_i-t_i(\theta+\beta_i).
\]
Each of the two unmatched fluxes and \(\rho_i\) is nonnegative. With \(\mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle\) and \(\mathcal R_M=\sum_i v_i(p_i-n_i-t_i\sigma_i-\rho_i)+\langle u_0,y\rangle\), the exact finite comparison is
\[
 (1-c_M)\mathcal J_M=\mathcal R_M+\langle D,y-k\rangle
 +E_{\rm cut}+\sum_i v_i t_i e_i+c_M(H-\mathcal J_M).                  \tag{1}
\]
Here \(E_{\rm cut}=-\sum_{r_i s_j>\ell/T}v_i\Gamma_{R_i}(j)K_{ij}D_j\) is signed. R278 (8) prices the transfer in (1), after division, at \(O_\eta(M^{-1/2})\) in normalized prime limsup. The empty hinge gives zero on both sides. [R278 study, (2)–(10)](gpt-signed-endpoint-shallow-hinge-278.md) · [R278 independent audit](gpt-independent-audit-278.md)

## Row increments and the height filter

For stage \(s=0,1,2\), let \(P_i^s,N_i^s\) denote its adverse and favorable retained masses, \(J_i^s=P_i^s-N_i^s\), \(q_i^s=(P_i^s+N_i^s)/(A_i+N_i)\), and \(C_i^s=J_i^s-q_i^s\sigma_i\). Set \(q_i^s=0\) on an empty row. For two nonempty signs, \(C_i^s=2A_iN_i(P_i^s/A_i-N_i^s/N_i)/(A_i+N_i)\), and it vanishes on a one-sign or empty row. At stage 2 the brace in \(\mathcal R_M\) is exactly \(C_i^2+(q_i^2-t_i)\sigma_i-\rho_i\). For either transition \(s\to s+1\),
\[
 C_i^{s+1}-C_i^s=(q_i^s-q_i^{s+1})\sigma_i+(J_i^{s+1}-J_i^s).       \tag{2}
\]
The share loss is nonnegative and at most one. Its coefficient may be replaced by the physical \(g_i+\theta+\beta_i\) with weighted absolute error \(O_\eta(T^{1/4}/\ell)\). The original \(t_i\) continues to refer to stage 2.

In the weighted absolute row norm \(\|h\|_{v,1}=\sum_{i\in S}v_i|h_i|\),
\[
 \limsup_p T^{-1/4}\|J^2-J^1\|_{v,1}\ll_\eta M^{-1}.                \tag{3}
\]
To see this, first undo the product cut in this **difference** at cost \(O_\eta(T^{1/4}/\ell)\) by R278 (3), since \(0\le m_1-\Gamma_R\le1\). Test with any \(|z_i|\le1\) on the receivers. The uncut difference in magnitude is bounded by
\(\|D\|\ \|\sum_R m_1\mathbf1_{|F|>h_R}K(z w_R)\|\).
In the R278 (10) proof the genuine column fourth moment allows real coefficients. The block square norms of \(zw_R\) sum to at most one and \(\sum R\|zw_R\|_1\le\langle r,v\rangle\). For blocks tied at \(h_0\) use their signed disjoint union. Thus the vector norm is \(O_\eta(M^{3/2}T^{-1/8}+M^{-1})\), uniformly in \(z\). Take the row signs attaining the absolute sum. Equations (2)–(3) price the depth change of the *centered* contrast only after the lost unsigned share is accounted for.

## Pricing the time filter against the joint sending field

Put \(L=M^3\) and \(\mathcal P=\{j:W_j\le L|U_j|\}\). This cutoff compares actual occupation to the full endpoint *change*, whereas the R278 time filter compares it to \(|F_j|\). Two estimates explain the choice of \(\mathcal P\).

First, on any sender, \(D_+\le U_+\le A_b\) and \(D_-\le U_-\le A_a\). On the shallow hinge this uses \(U=g+\theta+\Omega+(x_a)_+\) and \(\beta\le\Omega\). For any fixed \(L\ge1\), for sufficiently large \(p\),
\[
 \|\mathbf1_{\mathcal P^c}D_+\|\ll T^{1/4}L^{-1/2},\qquad
 \|\mathbf1_{\mathcal P^c}D_-\|\ll T^{1/4}L^{-1/3}.                 \tag{4}
\]
Here and below the implied constants preceding prime limits are uniform in \(L\) in these powers. With \(Z=W/a\), the actual time averages satisfy
\(\|Z\|\ll T^{1/4},\ |j_*^*Z|\ll1,\ \|Q_-Z\|\ll T^{-1/4}\) and \(\langle A_b,Z\rangle\ll1\). These follow from the two-orbit time telescopes and the terminal cold speed in R276 (2)–(3). On \(\mathcal P^c\), \(U_+^2\le a A_b Z/L\). For the other sign average \(A_t\) on the last \(q=\lfloor aL^{-2/3}\rfloor\) prefix times before \(a\), calling the result \(A'\). With fixed \(L\) we eventually have \(q\asymp aL^{-2/3}\). Zero-start contraction gives \(\|A_a-A'\|\le\sqrt{2q}\). The prefix energy and midpoint telescope give \(j_*^* A'\le\sqrt{a/q}\), \(\|Q_+ A'\|\le\sqrt{2/q}\), \(\|A'\|\ll T^{1/4}\). Pairing the three orthogonal sectors with \(Z\) gives \(0\le\langle A',Z\rangle\ll L^{1/3}\). Where \(A'<U_-/2\), \(U_-\le2|A_a-A'|\). Elsewhere on \(\mathcal P^c\), \(U_-^2\le 2a A' Z/L\). This proves (4) with the *full* change in the selection rule. [R276 time and prefix estimates](gpt-signed-depth-band-comparison-276.md)

For any common sender multiplier \(|m'|\le1\), any donor set \(E'\), and arbitrary \(|z_i|\le1\), the row sum with edges \(f_{ij}m'_j\mathbf1_{E'}(j)\) can be tested against \(z_iv_i\). Replacing the cut edges by all edges costs \(O_\eta(T^{1/4}/\ell)\) in absolute value. The uncut pairing costs at most \(\|m'D\mathbf1_{E'}\|\) by contraction of \(K\) and \(\|zv\|\le1\). This proves a bound in \(\|\cdot\|_{v,1}\), including when \(z_i\) incorporates \(t_i\). By (4), all of \(\mathcal P^c\) costs \(O_\eta(T^{1/4}(M^{-1}+\ell^{-1}))\) for each common stage and for the signed matched term. These are absolute values **after** summing signed edges at each receiver. The separate gross sign masses can be much larger.

Second, identify the part of \(\mathcal P\) on which the time rejection can still matter. Define the physical donor set
\[
 \begin{split}
 X=\{j\in\mathcal P:\ &|F_j|>h_0,\ W_j>G^3|F_j|,\ \gamma_j>1/G,\ U_j>0,\\
 &0<(u_2)_j\le M t_1,\quad A_a(j)\le L(u_2)_j/G^2\}.
 \end{split}                                                         \tag{5}
\]
Thus \(t_1<A_b(j)\le M t_1\) on \(X\). The sending endpoint becomes substantially more negative than at the prefix. The restriction is on actual negative factors, so at the soft mark it has the same definition. Put
\[
 d_i^X=(K[m_0\mathbf1_X u_2])_i,\qquad
 d_i^{\rm edge}=-\sum_{j\in X}m_0(j) f_{ij}.
\]
The plus sign in \(d_i^X\) results from *deleting* edges with sign \(-K_{ij}D_j\). Then
\[
 \limsup_p T^{-1/4}\left(\|J^1-J^0-d^{\rm edge}\|_{v,1}
                       +\|d^{\rm edge}-d^X\|_{v,1}\right)
 \ll_\eta M^{-1}.                                                     \tag{6}
\]
In fact the second norm alone is \(o_{\eta,M}(T^{1/4})\).

For the first norm use (4) outside \(\mathcal P\). On a rejected site inside \(\mathcal P\), \(|F|<L|U|/G^3\). Wherever \(u_2=0\), \(\gamma U=F+\gamma u_0\); thus the norm of \(m_0D\) on these sites is \(O(T^{1/4}(L/G^3+G^{-1}))\), using \(|D|\le|U|\) and R275's \(\|u_0\|\ll T^{1/4}/G\). On a terminal-deep site \(u_1=u_0=0,\ F=-\gamma A_a,\ U=u_2-A_a\). If \(U\le0\) then \(\gamma|U|\le |F|\). If \(\gamma\le1/G\) use \(\|D\|/G\). On the rest, \(A_a=|F|/\gamma<L|U|/G^2\le Lu_2/G^2\). The only omitted condition from (5) is its upper cutoff \(u_2\le M t_1\). Where this fails, \(0\le D\le U\le u_2\), and, even with the edge cut in place,
\[
 \sum_{u_2>Mt_1}|K_{ij}|D_j\ \mathbf1_{\{U_j>0\}}
 \le \frac{L_K}{\sqrt n}\frac{\|A_b\|^2}{M t_1}\le\frac{\theta}{2M}.
                                                                         \tag{7}
\]
Since \(\theta\|v\|_1\ll T^{1/4}\), this costs \(O(T^{1/4}/M)\). All the other sets in this proof are common sender sets and their norm prices just proved apply by contraction and the product-cut bound.

For the second norm in (6) undo the product cut on \(X\) at the same \(O(T^{1/4}/\ell)\) cost. At fixed \(M\), on \(X\) we have \(U>G^3 h_0/L>h\) eventually and \(U\le u_2\le M t_1\ll_{\eta,M}T^{-1/2}<h^+\). Hence the whole exterior \(U\) on \(X\) is in \(D\). Any hinge sender there has \(r=u_2\le M t_1<h^+\); its change differs from \(D\) by \(\Omega-\beta+(x_a)_+\). The norm of this difference on the hinge is \(O_\eta(1+T^{1/4}/G)\) by R277 (7) and the first cold visit. Finally \(\|\mathbf1_X(U-u_2)\|\le L\|u_2\|/G^2\). Contraction proves the assertion including either sign of \(d^X\). [R275 shallow and deep budgets](gpt-signed-middle-height-pairing-275.md) · [R277 physical endpoint estimates](gpt-signed-warm-transport-277.md)

In particular, the new term in the *centered* time increment is described at the true receiver scale by
\[
 \limsup_p T^{-1/4}
 \left\|(C^1-C^0)-(q^0-q^1)(g+\theta+\beta)-d^X\right\|_{v,1}
 \ll_\eta M^{-1}.                                                       \tag{8}
\]
For the centered depth increment the same estimate holds with \(1,0\) replaced by \(2,1\) and with no \(d^X\). Both statements follow from (2), (3), (6) and the weighted physical row error. A change in \(C\) also changes \((q-t)\sigma\) in the original brace. The latter cancels the share-loss term there.

## Receiver range and the original remaining debit

Define \(d_i^*=\mathbf1_{\{r_i\le M\theta\}}d_i^X\). On the omitted receivers,
\(\|d^X\|_\infty\le L_K\|u_2\|_1/\sqrt n\le\theta/2\), while
\(\sum_{r_i>M\theta}v_i\le\sqrt{\#\{r_i>M\theta\}}\le\|x_b\|/(M\theta)\). Thus
\[
 \|d^X-d^*\|_{v,1}\le \|x_b\|/(2M).                                 \tag{9}
\]
The remaining physical time correction runs from \(t_1<A_b(j)\le Mt_1\) to \(\theta<r_i\le M\theta\). At each fixed \(M\), all these pairs from \(X\) satisfy the original product cut for sufficiently large primes. Indeed \(s_j\le(u_2)_j\) there, and \(M^2\theta t_1=O_{\eta,M}(1/T)<\ell/T\) eventually. The product cut still applies to every other edge in the score.

There is a signed payment at each receiving site. Compute the lower envelope from its actual row,
\[
 b_i^{\rm lo}=\theta-(KB)_i-\sum_j|K_{ij}|(1-\Gamma_{R_i}(j))(u_2)_j
 \ \ge\ \theta/4.
\]
The last inequality uses the original two flatness budgets. The difference \(b_i-b_i^{\rm lo}\) is exactly twice the \(K_{ij}>0\) portion of this excluded deep field. On \(X\) the original time filter is zero, hence \(0\le m_0\mathbf1_X\le1-\Gamma_{R_i}\) on each row. It follows that
\[
 \begin{split}
 2[d_i^*]_+&\le b_i-b_i^{\rm lo},\\
 [d_i^*-\rho_i]_+&\le
 \tfrac12[\,t_i(\theta+\beta_i)-\beta_i-b_i^{\rm lo}-\rho_i\,]_+ .
 \end{split}                                                         \tag{10}
\]
The second line substitutes the original definition of \(\rho_i\) into the first. In particular \(t_i(\theta+\beta_i)\le b_i^{\rm lo}+\beta_i\) pays the entire adverse time correction at that site from its remaining debit, even allowing twice its positive size. Both \(d_i^*\) and \(-\rho_i\) retain their signed values when computing the test. Equation (10) uses part of the *same* \(b_i\) already in the ledger. Adding this allowance as another credit would count it twice.

As a separate necessary condition **for a decision-size time correction**, \(\|d^*\|_{v,1}\ll_\eta M T^{-5/4}|X|\) by \(\|v\|_1\ll_\eta T^{3/4}\), flatness and \(\|u_2\mathbf1_X\|_\infty\le Mt_1\ll_\eta M T^{-1/2}\). A positive correction of size \(\varepsilon(1-c_M)T^{1/4}\) therefore requires at least \(c_\eta\varepsilon(1-c_M)T^{3/2}/M\) such senders. The base signed flux may cause failure even with \(X\) empty.

## One ranked next test

**1. Compare the common-mask signed flux on \(\mathcal P\) with its actual matched fraction and remaining debit, including the time correction on (5), (9).** Define
\[
 \widehat{\mathcal R}_M =
 \sum_{i\in S}v_i\left[
    \sum_{j\in\mathcal P} f_{ij}\big(m_0(j)-t_i\big)
      +d_i^*-\rho_i\right]+\langle u_0,y\rangle .
\]
Then
\[
 \limsup_p
 \frac{|\mathcal R_M-\widehat{\mathcal R}_M|}
 {(1-c_M)T^{1/4}}\ll_\eta M^{-1/2}.                                 \tag{11}
\]
Indeed (3) and (6) replace \(J^2\) by \(J^0+d^X\), (9) restricts the paying receivers, and (4) removes the part of the signed stage-zero **and matched** flux on \(\mathcal P^c\). Each step has weighted absolute row cost \(O_\eta(T^{1/4}/M)+o_{\eta,M}(T^{1/4})\). The term \(t_i\) can enter the dual receiver weight in (4) since \(0\le t_i\le1\). Finally \(1-c_M\ge1/(2\sqrt M)\). None of \(A_i,N_i,p_i,n_i,t_i,c_M,b_i,\beta_i,\rho_i,y\) is recomputed after this localization.

On a failure there must therefore be \(\varepsilon>0\), arbitrarily large fixed \(M\), and arbitrarily large qualifying primes at each such \(M\) on which the physical sum in \(\widehat{\mathcal R}_M\), including the shallow return, exceeds \(\varepsilon(1-c_M)T^{1/4}\). Conversely, such an excess implies failure by (11) with the same limit order (decreasing \(\varepsilon\) if necessary). This follows from the Lipschitz property of positive part. I cannot bound the signed Paley sums on \(\mathcal P\) against \(\rho_i-d_i^*\) at this scale. The remaining test has an actual time restriction on *both* signs of the baseline flux, a time correction with a rowwise payment rule, and the same exact denominator as R278 (9).

There is also a necessary inequality involving only the baseline signed flux as a possible source of excess. Put (J_i^{0,mathcal P}=sum_{jinmathcal P}m_0(j)f_{ij}). Leaving the matched subtraction over the full row in the proof of (11) gives
[
 mathcal R_Mle
 sum_i v_i!left[J_i^{0,mathcal P}-eta_i
                   -	frac12(b_i+b_i^{
m lo})
ight]
 -c_M H+langle u_0,y
angle+mathrm{err}_M,qquad
 limsup_p T^{-1/4}|mathrm{err}_M|ll_eta M^{-1}.                  	ag{12}
]
Indeed (t_isigma_i+
ho_i=t_i g_i+t_i e_i+b_i+eta_i), and (10) gives (b_i-d_i^*ge(b_i+b_i^{
m lo})/2). The weighted (e_i) has the original product-cut price. In particular, even if a receiver's unused debit alone is too small for (d_i^*), the joint payment in (12) leaves the **whole** timed debit, (c_MH), and at least half of the signed threshold surplus above its lower envelope against the baseline flux. A failure requires that flux to exceed these terms (with the original shallow return) by decision size on a qualifying subsequence. This one-sided consequence of (11) gives no reverse implication for a failed upper bound.

## Original transfer through \(H\)

Equation (11) applies to the original finite (1). R273 uses the actual terminal negative bulk \(N\), ties included and mark excluded, \(A=P_N|_{\mathrm{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\lambda=(AA^*+\lambda I_N)^{-1}\), \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\). With \(\delta_b=x_{b+1}-x_b\), at the same real \(\lambda=G^2/T\) on both legs,
\[
 H=\langle\lambda P_NA_b-A_b(0)q_N,R_\lambda v_N\rangle-D_v
     +\langle Q_+\delta_b,A^*R_\lambda v_N\rangle .
\]
The terminal-speed term costs \(O(T^{1/4}/G)\). The ordinary zero atom and signed marked term remain. [R273 real shift](gpt-augmented-negative-receiver-273.md) · [R274 timed ledger](gpt-signed-real-mark-warm-ledger-274.md)

For R272 (11) use \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2},\ \rho_0=T^{-3}G^{-4}\) outgoing, \(w=Pv,\ w'=(I-L_\rho)w,\ v_o=L_\tau w',\ t_r=(I-P_r)w'\). The full bracket with the R273 smoothed low and exceptional high donors and central binomial polynomial is
\[
 -m\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_l,t_r\rangle
   =H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Here \(Z_v=D_v+\langle x_l,v\rangle\), \(C_b=KPM_bP\) uses bulk ties minus and the true soft mark slope, \(Y=\delta_b-((I+C_b)/2)^T\delta_{3T}\) uses a time power, \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle\). \(E_v,E_r\) test \(x_b-x_l-m\delta_b\) on \(v,t_r\). Activity thus tests \(w'-t_r\), drift tests \(w-t_r\), and the signed prefix returns on \(t_r\). Retain \(m\|Y\|=o(T^{1/4})\) or the inherited matching smooth scalar activity on its signed stream, including all unpaid bulk and marked increments through exponent zero. The first rectangle requires its signed adjoint prefix and matching adjoint payments, the vanishing honest affine defect and \(O(1+G^2)\) static Abel cost.

In \(\mathcal S_{270}\) the mean is \(m\mu_b\langle PM_bj_*,L_\rho w\rangle\). With \(A_E=B_{EE}+iI,\ W_E=B_{ED'}\), the complement uses the full \(D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E\). Write \(H_D=\Im D_{\rm eff},\ K_D=H_D^{-1/2}(\Re D_{\rm eff})H_D^{-1/2}\); its inverse is \(H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2}\). Both exterior legs use \(H_D^{-1/2}W_E^{\mathsf T}A_E^{-1}\), the small real left Gram projection precedes the couplings, and the right leg keeps its original \(J_gD_gU_{\rm Gram}^{\mathsf T}v\) with cut \((0,T^{3/2}G^2]\). Retain bilinear transposes, both linear marked terms and the marked quadratic. For \(b_*=T^{3/4}G\) keep the original real weight, including the unit zero atom through \(|\kappa|\le\sqrt{b_*}\), the phase weight \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\), and the original diagonal, recentering and signed baseline once. Only the comparison through \(H\) is used. The optional centered Gram draft supplies no input to (3)–(11). [R272 signed Schur ledger](gpt-signed-annulus-defect-pairing-272.md) · [R277 transfer audit](gpt-independent-audit-277.md)

## Finite evidence and replay

The replay binds the two exported mission files, all 18 references including the coordinator record, and the frozen R278 orbit constructor. It rebuilds the genuine inputs in 1024-bit Arb/Acb arithmetic. It computes both sign masses at every stage after the original product cut, checks (2), the compensated finite identity (1), and agreement with the archived residual, \(c_M,\rho\) sum, \(\mathcal J_M\) and all three signed finite errors. The seven original inputs are exercised at \(M=1,2\), including the empty hinge. The final line is one additional genuine orbit at \(p=53,\eta=1/20,M=1\), selected to exercise a nonzero depth increment on edges that survive the product cut. All cutoffs and caps have their analytic values. Rounded midpoints follow; the archive supplies outward intervals.

| \(p,\eta,M\) | Step | \(\sum v_i\Delta J_i\) | \(\sum v_i(q_i^{\rm old}-q_i^{\rm new})\sigma_i\) | \(\sum v_i\Delta C_i\) |
|---|---|---:|---:|---:|
| \(53,119/1000,2\) | time | −0.02979224 | +0.02466272 | −0.00512952 |
| \(2069,1/200,2\) | time | +0.00055554 | +0.00113566 | +0.00169120 |
| \(13,3/1000,2\) | time | −0.16452336 | +0.16452336 | 0 (within \(10^{-50}\)) |
| \(53,1/20,1\) | depth | −0.18460263 | +0.13150042 | −0.05310221 |

Thus neither one-sided sign for the centered time increment holds on all these finite physical rows. The share-loss term explains why the centered and raw time tests can differ even on a single input. At \(2069,1/200,2\), the original normalized positive remainder is approximately \(0.13329131\). On the supplementary row the physical remainder is approximately \(-0.13835651\) and the localized scalar is \(+0.04624613\); (11) is an asymptotic bound. All checked \(X\) are empty. The finite data exercise the sign split and the last height cutoff; the exceptional-deep payment for a nonempty \(X\) rests on the analytic proof. These rows establish neither the activity premises along a family nor the qualifying iterated limit.

From the repository root in zsh, the following commands replay the archived input and the new tests and print the delivery hashes.

~~~sh
cd /Users/lyuyuwei/Paley
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-278-signed-endpoint-shallow-hinge-check.py \
  | cmp - research/paley-278-signed-endpoint-shallow-hinge-interval.jsonl
.venv/bin/python -B research/paley-279-signed-retention-rate-gap-check.py \
  | cmp - research/paley-279-signed-retention-rate-gap-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-retention-rate-gap-279.md > /dev/null
shasum -a 256 research/gpt-signed-retention-rate-gap-279.md \
  research/paley-279-signed-retention-rate-gap-check.py \
  research/paley-279-signed-retention-rate-gap-interval.jsonl
~~~

The bound coordinator record is `0a5952dcb5e70687511a5befd6c5acad2105e97bae667b1bce9163836e1d3ba6` and the R278 acceptance is `35b9525edce3e5bd875294afcbf22715e7788742d6f89df4723b4b578e85b16b`. The replay source SHA-256 is `569e2997abc8a74f76818596956e99b320e801d3404cbfa04b00652031bd43ed`; the interval archive SHA-256 is `22d7b06e2423768e84d385b74bf7660b4d5631b23ff91479b1ff044cb625d4ad`. The delivery message records the SHA-256 of the final report bytes. Independent review is separate.
