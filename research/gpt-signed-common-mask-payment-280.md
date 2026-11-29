# R280 · Signed common-mask payment on the original receivers

Investigator's report for `cand:delayed-window-negative-tail`. The comparison concerns the critical first tail. The R280 mission exported from the R279 record and its supplementary brief have 19 distinct source paths including the coordinator record. Their SHA-256 digests matched the supplied values.

## Verdict

**The uniform sign in R279 (11) remains open.** On the actual time set, the paired flux outside the fixed sending band costs \(O_\eta(M^{-1/2})\) after normalization. Inside the band, (C) pays all but a specified bottom spectral subspace at normalized cost \(O_\eta(M^{-1/4})\). Its relative dimension tends to zero at each sufficiently large fixed \(M\). A failure requires at least square-root order many retained senders and a decision-size signed overlap after the actual debits. The finite controls below include both signs of the reduced score.

## Original class and frozen ledger

Fix \(\eta>0\) and constants \(0<c_*\le C_*\) in \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). Take genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(\ell=\log(2+G)\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(d=b-a\), \(I=[l,b)\cap\mathbb Z\), \(m=d-1\). Norms are counting norms. For the real symmetric convolution with multiplier \(\chi_p(1-g_*^{2k})\) at a primitive generator, \(K^2=P=I_n-j_*j_*^*\), \(j_*=\mathbf1/\sqrt n\), \(Q_\pm=(P\pm K)/2\), and \(L_K=\sqrt n\max|K_{ij}|=O(1)\).

The original cold and warm zero starts \(x,z^{w}\) iterate \((u+K\phi(u))/2\), \(\phi_i(u)=\sqrt{u_i^2+4w_i}\), with unit mark and respective bulk weights zero and \(1/(nT)\). Set \(A_t=(\phi^0(x_t)-x_t)/2\), \(C_t=(\phi^0(x_t)+x_t)/2\), \(c_t=(\phi^w(z^w_t)+z^w_t)/2\), \(U=A_b-A_a\), \(\Omega=\sum_I c_t\), \(\theta=\eta d/\sqrt n\). Off the mark use \(g=[-x_b-|x_a|-\Omega-\theta]_+\), set \(g(0)=0\), and take \(H=\|g\|\), \(v=g/H\) if positive, zero otherwise. On \(S=\operatorname{supp}v\) use \(r_i=-x_b(i)>\theta\) and require honest \(x_t(i)\le0\) throughout \(I\). Here \(\|v\|_1\le\|x_b\|/\theta\ll_\eta T^{3/4}\). Constants throughout can also depend on the two fixed energy constants.

For an interval \(J\), let \(Z_J\) be the actual mean of \(C_t+c_t\). Use
\[
 W=a(Z_{[0,a)}+Z_{[b-a,b)}+\alpha Z_I),\qquad
 \alpha=\min(1,T^{1/4}/(1+\|Z_I\|)).
\]
Use the three actual pieces \(u_0,u_1,u_2\) of \(A_b\) at thresholds \(t_0=(TG^2)^{-1}\), \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\), assigning ties to the lower piece. Put \(B=((A_a-u_1)_+-s)_+\) at the least \(s\ge0\) with \(L_K\|B\|_1\le\eta d/4\), and \(F=u_1-A_a+B=\gamma(u_1-A_a)\) with zero quotient at zero. Use \(m_0=\gamma\mathbf1_{|F|>h_0}\), \(h_0=M^{-3}/T\), \(h_R=\max(h_0,M^2T^{-3/2}/R^2)\),
\(\Gamma_R=m_0\mathbf1_{W\le G^3|F|}\mathbf1_{|F|\le h_R}\). The original blocks have \(R=2^j\theta\), \(j\ge0\), \(w_R=v\mathbf1_{R\le r<2R}\), and \(y=\sum_R\Gamma_R K w_R\), \(k=Q_-y\).

The timed \(\beta_i\) sums \((z^w_t(i))_+\) on \(S\) over \(t\in I\) with \(t<b-\lfloor\sqrt T/G\rfloor\), \(|x_t(i)|<G^2r_i/\sqrt T\), and \(J^{-1}\sum_{h'=0}^{J-1}|x_{t+h'}(i)|<r_i/G\), \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). It is zero off \(S\). Set \(h=(T\ell^6)^{-1}\), \(h^+=\ell^2T^{-1/4}\). Use \((D_j,s_j)=(U_j,|U_j|)\) on \(S^c\cap\{h<|U|\le h^+\}\), \((g_j+\theta+\beta_j,r_j)\) on \(S\cap\{r\le h^+\}\) and \((0,0)\) elsewhere. The original edges are \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\). Let \(A_i,N_i\) be the sums of their positive and negative magnitudes, and \(p_i,n_i\) the same sums weighted by \(\Gamma_{R_i}\). Use fraction one on an empty sign. Freeze
\[
 b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i,\quad
 t_i=\min\{p_i/A_i,n_i/N_i,1-\delta_M,(b_i+\beta_i)/(\theta+\beta_i)\},\quad
 \delta_M=1/(2\sqrt M),\quad c_M=\sum_S t_i v_i^2,\quad
 \rho_i=b_i+\beta_i-t_i(\theta+\beta_i).
\]
Both \(V=\langle v,\beta\rangle\) and \(B_{\rm th}=\sum_S v_i b_i\) cover the full receiver. Empty hinge gives zero for every score.

On \(\mathcal P=\{W\le M^3|U|\}\), the exceptional set \(X\) additionally requires \(|F|>h_0,\ W>G^3|F|,\ \gamma>1/G,\ U>0,\ 0<u_2\le Mt_1,\ A_a\le M^3u_2/G^2\). Keep \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\). Its rectangle has \(t_1<A_b\le Mt_1\) and \(\theta<r_i\le M\theta\). On its physical edges \(s_j\le u_2(j)\), so \(r_i s_j\le M^2\theta t_1=O_{\eta,M}(1/T)\). Its threshold payment is specified below.

## The fixed sending-height band

Take the qualifying-prime limsup at each fixed \(M\ge1\), then send \(M\to\infty\). The target is
\[
 \limsup_{M\to\infty}\limsup_p\frac{[\widehat{\mathcal R}_M]_+}{(1-c_M)T^{1/4}}=0,\qquad
 \widehat{\mathcal R}_M=\sum_{i\in S}v_i\left[\sum_{j\in\mathcal P} f_{ij}(m_0(j)-t_i)
                +d_i^*-\rho_i\right]+\langle u_0,y\rangle .
\]
Every subsequent restriction acts on the tested sum only. The sign masses, matching fractions, debits, shallow return and slack all refer to the original rows.

To test the [fixed-height proposal](../coordination/drafts/round-279-fixed-sending-heights.md) with its [pointwise correction](../coordination/drafts/round-279-fixed-sending-heights-correction.md), set \(q_0=M^{-3}/T\), \(q_1=M/(4\sqrt T)\). On \(s_j>q_1\), the absolute row contribution of the paired difference, with the time and product cuts in place, is at most
\[
 (L_K/\sqrt n)q_1^{-1}\sum_j s_j|D_j|\ll (M\sqrt T)^{-1}.
\]
Here \(|m_0(j)-t_i|\le1\), and the height budget is at most \(\|U\|^2+\|x_b\|^2\ll\sqrt T\). Summing against \(v\) costs \(O_\eta(T^{1/4}/M)\). At the lower endpoint, the exterior small change is bounded by the two clipped endpoint factors. Undo the product cut at its original total variation price before applying contraction to the two signed low-height terms. Their receiver tests are \(v\) and \(tv\) respectively. This gives the same price in the prime limsup. Both signed tests also admit the cut-adjoint proof below, with the time correction on its original rectangle.

## A spectral estimate on the actual time set

There is a further restriction on the signed pairing inside the band. Only the bottom spectral subspace of an explicit positive semidefinite matrix on the retained senders can contribute at the decision scale. Its dimension is a vanishing fraction of the number of retained senders, uniformly in the prime limit at each sufficiently large fixed \(M\).

Use a height \(s'_j=|U_j|\) off \(S\) and \(s'_j=r_j\) on \(S\), including sites where the original field is zero. This auxiliary extension is used only to find the spectral subspace. Define disjoint coordinate sets
\[
 E=\mathcal P\cap\{q_0<s'\le q_1\},\qquad C=\mathcal P\cap\{s'>\max(q_0,q_1)\},\qquad L=(E\cup C)^c .
\]
At fixed \(M\), eventually \(h<q_0<q_1<h^+\) and \(q_0<\theta\). Thus on \(E\) the original field uses its physical band and \(s=s'\). At finite parameters all restrictions of the physical score below use its original \(s,D\). A subscript on a matrix denotes the indicated coordinate block. Write \(A=I+K\) in this section only. Define on \(E\)
\[
 B_E=I_E+K_{EE}-K_{EC}(I_C+K_{CC})^{-1}K_{CE},\qquad
 \Pi_M=\mathbf1_{[0,M^{-1/2}]}(B_E).                                  \tag{A}
\]
An empty \(C\) contributes zero. Below, (A) only needs sufficiently large fixed \(M\). In particular
\[
 |E|\ll_\eta M^6 T^{5/2}+T^{3/2},\quad
 |C|\ll_\eta T^{3/2}/M^2,\quad
 \|K_{CC}\|\le L_K|C|/\sqrt n\ll_\eta M^{-2}.
\]
These follow from \(\|s'\|^2\le\|U\|^2+\|x_b\|^2\ll\sqrt T\), the cutoff heights and entry flatness. We may take \(\|K_{CC}\|\le1/2\). The inverse in (A) exists then and has norm at most two.

Use the **signed adjoint of the physical cut pair** on all senders,
\[
 z_j=\sum_{i\in S:r_i s_j\le\ell/T} K_{ij} v_i\big(m_0(j)-t_i\big),\qquad
 z^u=m_0 Kv-K(tv).
\]
The superscript denotes the uncut adjoint. For every \(j\) with \(s_j>0\), the deleted receivers have depth larger than \(\ell/(Ts_j)\), so their number is at most \(\|x_b\|^2(Ts_j/\ell)^2\). Cauchy–Schwarz with \(\|v\|\le1\) and entry flatness give
\[
 |z_j-z^u_j|\le L_K\|x_b\|Ts_j/(\sqrt n\,\ell),\qquad
 \|z-z^u\|\ll_\eta 1/\ell,\qquad \|z\|\le2+O_\eta(1/\ell).              \tag{B}
\]
For \(s_j=0\) the difference vanishes. We used \(\|s\|\ll T^{1/4}\) and \(\|K\|\le1\). Each summand in \(z^u\) has norm at most one. The same argument works with either multiplier alone or with extra receiver signs. This control acts on the sum at each sender and permits retaining the original cut even on the projected test. In particular on \(E\) with \(r_i\le M\theta\) one has \(r_i s_j\le M^2\theta/(4\sqrt T)=O_{\eta,M}(1/T)<\ell/T\) eventually. No such redundancy is assumed on all receivers.

With \(D_E\) the actual field restricted to \(E\), put
\[
 R_M^{\rm spec}=-\langle D_E,\Pi_M z_E\rangle+
       \sum_{i\in S}v_i(d_i^*-\rho_i)+\langle u_0,y\rangle .
\]
I obtain the two-sided bound
\[
 \limsup_p T^{-1/4}|\widehat{\mathcal R}_M-R_M^{\rm spec}|\ll_\eta M^{-3/4},
 \qquad
 \limsup_p\frac{|\widehat{\mathcal R}_M-R_M^{\rm spec}|}
 {(1-c_M)T^{1/4}}\ll_\eta M^{-1/4}.                                  \tag{C}
\]
The bounds for the fixed band alone, with the identity in place of \(\Pi_M\), are respectively \(O_\eta(M^{-1})\) and \(O_\eta(M^{-1/2})\). All coefficients in both scores still come from the original receivers. In particular the projection acts on the **difference** of their two signed tests.

### Proof of (C)

First control the discarded endpoint mass in \(L\). The two sign estimates in the proof of [R279 (4)](gpt-signed-retention-rate-gap-279.md) apply to \(U_+,U_-\) themselves, including the hinge. To recall the dependence on the *actual* time statistic, write \(Z=W/a\). On \(W>M^3|U|\), \(U_+^2\le a A_b Z/M^3\) and \(\langle A_b,Z\rangle\ll1\). For the other sign, average \(A_t\) over the last \(q=\lfloor a/M^2\rfloor\) prefix times to obtain \(A'\). Eventually \(q\asymp a/M^2\), \(\|A_a-A'\|\le\sqrt{2q}\), and \(\langle A',Z\rangle\ll M\) by the two-orbit mean, speed and projected telescope bounds of [R276 (2)–(3)](gpt-signed-depth-band-comparison-276.md). Where \(2A'<U_-\) pay the norm by \(2\|A_a-A'\|\). Else \(U_-^2\le2aA'Z/M^3\) on the rejected time set. This gives norm costs \(O(T^{1/4}M^{-3/2})\) and \(O(T^{1/4}M^{-1})\) respectively.

On the low-height set \(s'\le q_0\) there are eventually no hinge receivers. The absolute change there is bounded by \(\min(A_b,q_0)+\min(A_a,q_0)\), also when the individual heights exceed the cutoff. The first term has norm at most \((q_0\|A_b\|_1)^{1/2}\ll T^{1/4}M^{-3/2}\). The second has norm at most \(\sqrt{2q}+(q_0\sqrt n)^{1/2}(a/q)^{1/4}\ll T^{1/4}/M\), by [R275 (5)](gpt-signed-middle-height-pairing-275.md) with the same \(q\). Therefore
\[
 \limsup_p T^{-1/4}\|U_L\|\ll_\eta 1/M.                              \tag{D}
\]
For the physical low cut use \(|D|\le|U|\) where \(D\ne0\) and (B). Together with the pointwise high bound above this proves the two-sided fixed-band comparison. The cutoff on sending height does not modify the separate condition \(|F|>h_0\).

Next, \(A\) is positive semidefinite with eigenvalues \(0,1,2\) on the negative, constant and positive sectors. By the endpoint identity preceding [R278 (2)](gpt-signed-endpoint-shallow-hinge-278.md),
\(\|A^{1/2}U\|\le\|AU\|\ll 1+T^{1/16}\). In particular this residual is negligible compared with \(T^{1/4}\) at each fixed \(M\). Completing the square on \(C\) gives the variational identity
\[
 \langle U_E,B_E U_E\rangle
 =\min_{h_C}\|A^{1/2}(U_E\oplus h_C\oplus0_L)\|^2
 \le (\|A^{1/2}U\|+\sqrt2\|U_L\|)^2 .
\]
The trial extension is the **true** \(U_C\). The minimization keeps its possible coupling to the middle band. In particular \(B_E\ge0\). On eigenvalues above \(M^{-1/2}\) the squared norm is at most \(M^{1/2}\) times this quadratic form. Equation (D) now yields
\[
 \limsup_p T^{-1/4}\|(I-\Pi_M)U_E\|\ll_\eta M^{-3/4}.
\]
On \(E\setminus S\), \(D=U\) eventually. On \(E\cap S\), \(U-D=\Omega-\beta+(x_a)_+\). Its norm is \(O_\eta(1+T^{1/4}/G)\) by [R277 (7)](gpt-signed-warm-transport-277.md) and the first cold visit at \(a+1\). Thus the same prime-limsup bound holds with \(D_E\). Cauchy–Schwarz against (B) finishes (C). More generally, for a spectral cutoff \(0<\kappa_M\le1/2\) in (A), the same proof gives pre-division price \(O_\eta(T^{1/4}/(M\sqrt{\kappa_M}))\) in the prime-limsup sense. In particular any \(M\kappa_M\to\infty\) suffices to discard its complement in the iterated normalized test. The rank bound below applies at each of these cutoffs. The fixed hinge slack \(1-c_M\ge1/(2\sqrt M)\) was used only to price errors.

### How many directions survive?

For \(M\) large enough that \(M^{-1/2}\le1/2\), each surviving eigenvector is a direction on which \(I_E-B_E\) has eigenvalue at least \(1/2\). The squared Hilbert–Schmidt norm bounds their count. Since \(\|K_{CE}\|\le1\), the inverse bound and entry flatness give
\[
 \operatorname{rank}\Pi_M\le4\|I_E-B_E\|_{\rm HS}^2
 \ll L_K^2 |E|(|E|+|C|)/n .                                          \tag{E}
\]
Indeed the two Hilbert–Schmidt norms before squaring are bounded by \(\|K_{EE}\|_{\rm HS}\) and \(2\|K_{EC}\|_{\rm HS}\), respectively. For nonempty \(E\) the rank fraction is \(O_{\eta,M}(T^{-1/2})\). This gives no smallness of the signed overlap with those particular directions.

There is also a size obstruction on a failing prime family. For any fixed \(0<\varepsilon<1\), suppose \(L_K(|E|+|C|)/\sqrt n\le1-\varepsilon\). On the union, entry flatness then gives \(I+K_{E\cup C,E\cup C}\ge\varepsilon I\). The trial vector in the variational argument gives
\(\sqrt\varepsilon\|U_{E\cup C}\|\le\|A^{1/2}U\|+\sqrt2\|U_L\|\).
Consequently \(\|U\|/T^{1/4}\ll_{\eta,\varepsilon}M^{-1}+o_{\eta,M,\varepsilon}(1)\) there. The original baseline costs at most \(\|D\|\|z\|\le\|U\|\|z\|\). On \(X\), \(U=u_2-A_a\ge(1-M^3/G^2)u_2\), so \(|\langle v,d^*\rangle|\le\|u_2\mathbf1_X\|\le 2\|U\|\) eventually. Also \(\rho\ge0\) and \(|\langle u_0,y\rangle|=o_{\eta,M}(T^{1/4})\) by R275 and R278 (10). On this sparse subfamily the original normalized positive part is therefore \(O_{\eta,\varepsilon}(M^{-1/2})\) after the prime limsup. A decision-size excess at arbitrarily large fixed \(M\) must have more than \((1-\varepsilon)\sqrt n/L_K\) time-retained sites above the lower extended height cutoff along the excess subsequence, for each fixed \(\varepsilon\) once \(M\) is large enough. Only \(O_\eta(\sqrt n/M^2)\) of those can lie in \(C\). This argument uses the genuine time restriction for (D) and genuine entry flatness for the sparse compression. A cardinality bound of that strength on all qualifying primes remains open.

Reflection further restricts the signed test. The genuine real symmetric circulant is invariant under simultaneous reflection \((i,j)\mapsto(-i,-j)\). Both zero starts, the mark and the bulk floors are invariant, hence all the selectors, \(D\), and the two receiver weights are even. Thus \(E,C\) are reflection-invariant, \(B_E\) commutes with reflection, and only its **even** bottom modes appear in (C).

## The audited upper score and the original transfer

Write \(\sigma_i=A_i-N_i=g_i+\theta+\beta_i+e_i\), where \(\sum v_i|e_i|\ll_\eta T^{1/4}/\ell\). Restore the full matched subtraction before expanding it. Its combination with the *original* unused debit is \(t_i\sigma_i+\rho_i=t_i g_i+t_i e_i+b_i+\beta_i\). The alternative upper test uses
\[
 b_i^{\rm lo}=\theta-(KB)_i-\sum_j |K_{ij}|(1-\Gamma_{R_i}(j))(u_2)_j\ge\theta/4,
 \qquad 2[d_i^*]_+\le b_i-b_i^{\rm lo}.
\]
On \(X\), \(m_0\le1-\Gamma_{R_i}\), and the positive entries of the excluded deep field sum to exactly \((b_i-b_i^{\rm lo})/2\). This pays the correction once. With \(J_i^{0,\mathcal P}=\sum_{j\in\mathcal P}m_0(j)f_{ij}\), the original upper score is
\[
 U_M^{\rm aud}=\sum_i v_i[J_i^{0,\mathcal P}-\beta_i-(b_i+b_i^{\rm lo})/2]
                 -c_M H+\langle u_0,y\rangle .
\]
The bound is \(\mathcal R_M\le U_M^{\rm aud}+\operatorname{err}_M\), with \(\limsup_p T^{-1/4}|\operatorname{err}_M|\ll_\eta M^{-1}\). The time payment slack in this upper test can itself be positive. [Independent reconstruction of R279 (12)](gpt-independent-audit-279.md#primary-comparison-11-and-reconstructed-12)

There is a projected version of this sufficient test. With \(z^{0}_j=m_0(j)\sum_{i:r_i s_j\le\ell/T}K_{ij}v_i\), one may replace **only** \(\sum_i v_i J_i^{0,\mathcal P}\) in \(U_M^{\rm aud}\) by \(-\langle D_E,\Pi_M z^{0}_E\rangle\) at absolute prime-limsup cost \(O_\eta(M^{-3/4})\) in \(T^{1/4}\) units. The proof of (B)–(D) applies with this single multiplier. This is an implication toward the main test in one direction. For the two-sided score in (C), the complete signed \(d_i^*-\rho_i\) is retained.

For clarity, put \(\mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle\), \(\mathcal R_M=\sum_i v_i(p_i-n_i-t_i\sigma_i-\rho_i)+\langle u_0,y\rangle\), and let \(E_{\rm cut}\) be the signed omitted sum of \(-v_i\Gamma_{R_i}(j)K_{ij}D_j\) over \(r_i s_j>\ell/T\). The exact finite comparison is
\[
 (1-c_M)\mathcal J_M=\mathcal R_M+\langle D,y-k\rangle+E_{\rm cut}
           +\sum_i v_i t_i e_i+c_M(H-\mathcal J_M).
\]
R278 (8) and R279 (11) transfer this score through \(H\) at normalized prime-limsup price \(O_\eta(M^{-1/2})\). Equation (C) is applied subsequently. The physical \(\widehat{\mathcal R}_M\) and \(R_M^{\rm spec}\) thus have the same *outer* limsup of their normalized positive parts, since positive part is 1-Lipschitz. This comparison gives no sign for their common limit superior.

The inherited real shift is \(\lambda=G^2/T\) on both legs. With actual terminal negative bulk \(N\) including ties and excluding the mark, \(A_N=P_N|_{\operatorname{ran}Q_+}\), \(q_N=P_N Q_+e_0\), \(R_\lambda=(A_N A_N^*+\lambda I_N)^{-1}\), \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\), and \(\delta_t=x_{t+1}-x_t\), use
\[
 H=\langle\lambda P_N A_b-A_b(0)q_N,R_\lambda v_N\rangle-D_v
   +\langle Q_+\delta_b,A_N^*R_\lambda v_N\rangle .
\]
The terminal speed term costs \(O(T^{1/4}/G)\). The ordinary leg includes its zero atom, and the marked leg uses the signed physical coefficient. The spatial compression (A) only tests the newly restricted flux. [R273 real shift and original receiver](gpt-augmented-negative-receiver-273.md)

Use the original R272 bracket, with \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\), outgoing \(\rho_0=T^{-3}G^{-4}\), \(w=Pv,\ w'=(I-L_\rho)w,\ v_o=L_\tau w',\ t_r=(I-P_r)w'\):
\[
 -m\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_l,t_r\rangle
 = H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Keep the two smoothed donors and central binomial polynomial, \(Z_v=D_v+\langle x_l,v\rangle\), and \(Y=\delta_b-((I+C_b)/2)^T\delta_{3T}\) with time exponent. Here \(C_b=KPM_bP\) includes the soft marked slope and minus on bulk ties. Activity uses \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle\). Drift uses \(E_v,E_r\) testing \(x_b-x_l-m\delta_b\) on \(v,t_r\). The complementary tests are \(w'-t_r\) and \(w-t_r\), respectively. The norm premise \(m\|Y\|=o(T^{1/4})\) or the matching smooth scalar activity on the signed stream remains, with unpaid marked and bulk increments through exponent zero. The first rectangle retains its signed adjoint prefix and matching adjoint payments, the vanishing honest affine defect and \(O(1+G^2)\) static Abel cost. The full \(\mathcal S_{270}\) uses its original complementary Schur inverse on both exterior legs, small real left Gram projection before coupling, original right leg, two linear marked terms and marked quadratic, real weight with unit atom, signed phase, diagonal, explicit recentering and signed baseline. No second debit is drawn from this transfer. [R272 (11)](gpt-signed-annulus-defect-pairing-272.md) · [R279 audit of the transfer](gpt-independent-audit-279.md#transfer-through-the-original-hinge)

## Finite evidence

The replay reconstructs the cold and warm orbits with the byte-bound R279 constructor at 1024-bit Arb/Acb precision. It checks 23 cases on eight inputs, including all 15 archived R279 parameter cases and eight additional \(M=4\) controls. All 15 original localized scores and matching coefficients lie inside their archived outward intervals. Each case checks the signed low, band and high sum against a direct receiver computation, the absolute high bound on each receiver and (B)'s pointwise cutoff price on each sender. At finite \(q_1<q_0\) the middle band is empty and the partition assigns the low region first. The supplementary R279 notes' alternative hinge split is outside these controls.

For 11 small nonempty middle bands the replay verifies the high-block inverse by positive inertia and the variational bound against the actual high trial. Strict interval congruence pivots give the rank at the stated threshold, including the count on the even subspace. For 10 cases it also encloses the actual signed projected score. For \(J_0=B_E-M^{-1/2}I\), the iteration \(J_{k+1}=(J_k+J_k^{-1})/2\) preserves each eigenvalue's sign. Since the pivots exclude a threshold atom, \((I-J_k)/2\) differs from the bottom projector in operator norm by at most \(\|J_k^2-I\|_\infty/2\) (maximum absolute row sum). This follows on each real eigenvalue from \(\big||x|-1\big|\le|x^2-1|\) and symmetry. The checker includes this residual times both tested norms in the scalar enclosure. The numerical cut for this residual is \(10^{-70}\). Here are rounded midpoints from those enclosures.

| \(p,\eta,M\) | \(|E|,|C|\) | Bottom rank, even rank | Signed bottom flux | \(R_M^{\rm spec}\) | Original \(\widehat{\mathcal R}_M\) |
|---|---:|---:|---:|---:|---:|
| \(53,119/1000,2\) | 11, 4 | 6, 3 | 0.04180321 | −0.02017620 | 0.01340964 |
| \(97,1/200,2\) | 18, 3 | 7, 3 | 0.03641211 | 0.03551211 | 0.08319607 |
| \(181,119/1000,2\) | 26, 10 | 11, 5 | 0.01560670 | −0.06111289 | 0.00166696 |

In the first row the minimized energy is about 0.155884 versus 0.458887 on the true high trial. All 23 exceptional sets \(X\) are empty. In fact on these six prime orbits **varying either \(\eta\) or \(M\) cannot exercise a nonzero rectangle correction**. Both zero starts and \(\Omega\) are independent of \(\eta\). A nonempty hinge requires \(\eta<\eta_H\), and any terminal deep donor requires \(\eta>\eta_D\), where
\[
 \eta_H=\frac{\sqrt n}{d}\max_{i\ne0}[-x_b(i)-|x_a(i)|-\Omega_i]_+,
 \qquad \eta_D=\frac{2L_K\|A_b\|^2}{d\|A_b\|_\infty}.
\]
The second requirement follows from \(A_b(j)>t_1\ge 2L_K\|A_b\|^2/(\eta d)\). The checker certifies \(\eta_H<\eta_D\) separately at all six primes. For example at 2069 the two values are approximately 0.075226 and 0.253713. Thus either the original receiver is empty or \(u_2=0\) for every choice of these parameters there. The nonempty rectangle payment in the general comparison rests on its analytic proof. The opposite signs in the first and third score comparisons also show the finite error cannot generally be discarded. These controls certify the calculations on their displayed inputs. The prime-family activity and limiting signed estimate remain open.

From the repository root the following commands reproduce the input comparison, the new archive, the document parse and the final digests.

~~~sh
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-279-signed-retention-rate-gap-check.py \
  | cmp - research/paley-279-signed-retention-rate-gap-interval.jsonl
.venv/bin/python -B research/paley-280-signed-common-mask-payment-check.py \
  | cmp - research/paley-280-signed-common-mask-payment-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-common-mask-payment-280.md > /dev/null
shasum -a 256 research/gpt-signed-common-mask-payment-280.md \
  research/paley-280-signed-common-mask-payment-check.py \
  research/paley-280-signed-common-mask-payment-interval.jsonl
~~~

The checker SHA-256 is `154eb8d14454b9d7b7bc82ef551170ae79d752bd312ea265f3226c75c8be588f`. The interval archive SHA-256 is `143d79767dcaa8c65c132e330588a7df11ce18a4528ca0ba230ff7921c593ff6`. The delivery message records the SHA-256 of the closed report.

## One ranked next test

**1. Bound the signed overlap with the even bottom modes on the nonsparse actual time sets.** In an orthonormal even eigenbasis of (A), the unpaid flux is exactly
\[
 -\!\sum_{\lambda_\nu\le M^{-1/2}}\langle D_E,e_\nu\rangle
                  \langle e_\nu,z_E\rangle .
\]
Compare this sum to \(\sum_S v_i(\rho_i-d_i^*)-\langle u_0,y\rangle\), allowing an upper excess whose positive part divided by \((1-c_M)T^{1/4}\) has zero iterated limsup. The cut adjoint \(z\) uses \(m_0(j)-t_i\) on the actual time-retained band. Equation (C) proves that this signed bound settles the assigned comparison. A positive excess of fixed normalized size persisting for arbitrarily large fixed \(M\) and arbitrarily large qualifying primes at each such \(M\) refutes it. Estimate (E) counts eligible directions. It supplies no bound on the alignment of these two orbit-dependent vectors within them.
