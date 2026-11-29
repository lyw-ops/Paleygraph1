# R281 · Signed overlap on the genuine even bottom spectrum

**Investigator verdict.** The signed excess on the nonsparse actual time sets remains open. On the exact R280 bottom space the paired flux admits a second genuine Paley factor, with an explicit Schur extension and no spectral approximation. The resulting two-shift sums permit deleting **any** \(o(T^{3/4})\) donor–receiver displacement classes on a decision-size hinge subsequence. This includes the largest measured classes. A spatial-mean approximation to the resulting Gram matrix has an order-one error on every nonzero even bottom space in the stated asymptotic regime. The obstruction concerns a quadratic test on that space. The actual receiver still has to be paired with its own debit. Equations (8) and (10) below give the remaining signed tests.

This is a study of the critical first-tail candidate \(\texttt{cand:delayed-window-negative-tail}\). Independent audit is pending.

## Physical class and transfer

Fix \(\eta>0\) and \(0<c_*\le C_*\) with \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). All prime limsups below run through the genuine qualifying \(p\equiv1\bmod4\) at each fixed sufficiently large \(M\), followed by \(M\to\infty\). Constants marked \(\eta\) may depend on both energy constants. Put \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ \ell=\log(2+G),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ I=[l,b)\cap\mathbb Z\). Norms use counting measure. The real symmetric convolution \(K\) has symbol \(s(k)=\chi_p(1-g_*^{2k})\), satisfies \(K^2=P=I-j_*j_*^*\), \(j_*=\mathbf1/\sqrt n\), and \(Q_\pm=(P\pm K)/2\).

Both cold \(x\) and warm \(z^w\) start at zero and iterate \((u+K\phi(u))/2\), with \(\phi_i(u)=\sqrt{u_i^2+4w_i}\), unit mark, respective bulk weights zero and \(1/(nT)\). Write \(A_t,C_t=(\phi^0(x_t)\mp x_t)/2\) for the cold negative and positive factors and \(c_t=(\phi^w(z^w_t)+z^w_t)/2\). On the off-mark hinge \(g=[-x_b-|x_a|-\Omega-\theta]_+\), \(\Omega=\sum_I c_t,\ \theta=\eta d/\sqrt n,\ g(0)=0,\ H=\|g\|,\ v=g/H\) for positive \(H\) and zero otherwise. On \(S=\operatorname{supp}v\) require \(x_t(i)\le0\) for every \(t\in I\), and let \(r_i=-x_b(i)\). The empty hinge contributes zero.

Use \(U=A_b-A_a\), \(W=a(Z_{[0,a)}+Z_{[b-a,b)}+\alpha Z_I)\) with \(Z_J\) the mean of \(C_t+c_t\) and \(\alpha=\min(1,T^{1/4}/(1+\|Z_I\|))\). Put \(\mathcal P=\{W\le M^3|U|\},\ q_0=M^{-3}/T,\ q_1=M/(4\sqrt T)\). Use \(s'=|U|\) off \(S\), \(s'=r\) on \(S\), \(E=\mathcal P\cap\{q_0<s'\le q_1\},\ C=\mathcal P\cap\{s'>\max(q_0,q_1)\}\), \(L=(E\cup C)^c\). Keep the R278 physical \(D,s\) on every edge. Off \(S\) use \((U,|U|)\) on \(1/(T\ell^6)<|U|\le\ell^2 T^{-1/4}\), and on \(S\) use \((g+\theta+\beta,r)\) at \(r\le\ell^2T^{-1/4}\), with zero pairs elsewhere. Here \(\beta_i\) is the original timed warm positive return on its cold-visit and forward-mean tests. In particular \(V=\sum_S v_i\beta_i\) includes the deep receivers. [R278 definitions and bounds](gpt-signed-endpoint-shallow-hinge-278.md)

Write \(m_0=\gamma\mathbf1_{|F|>q_0}\) with the original endpoint clipping, and \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\). The original gross and \(\Gamma_{R_i}\)-masked sign masses are \(A_i,N_i,p_i,n_i\). On these full rows
\[
 t_i=\min\{p_i/A_i,n_i/N_i,1-1/(2\sqrt M),(b_i+\beta_i)/(\theta+\beta_i)\},
 \quad c_M=\sum_S t_i v_i^2,\quad \rho_i=b_i+\beta_i-t_i(\theta+\beta_i),
\]
with fraction one for an empty sign, \(b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i\), \(B_{\rm th}=\sum_Sv_i b_i\). The physical correction is \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\). Here \(X\subset\mathcal P\) requires \(|F|>q_0,\ W>G^3|F|,\ \gamma>1/G,\ U>0,\ 0<u_2\le Mt_1,\ A_a\le M^3u_2/G^2\). The threshold \(t_1\), cap \(B\), weights \(\Gamma_{R_i}\), \(y=\sum_R\Gamma_R K w_R\) and \(k=Q_-y\) use the original endpoints. [R279 and its signed rectangle](gpt-signed-retention-rate-gap-279.md)

Let \(A=I+K\), \(B_E=A_{EE}-A_{EC}A_{CC}^{-1}A_{CE}\), \(\lambda_0=M^{-1/2}\), \(\Pi_M=\mathbf1_{[0,\lambda_0]}(B_E)\) on the even subspace. An empty high block contributes zero, and an empty \(E\) gives zero flux. Eventually at large fixed \(M\), \(\|A_{CC}^{-1}\|\le2\). With the **cut** adjoint \(z_j=\sum_{i\in S:r_i s_j\le\ell/T}K_{ij}v_i(m_0(j)-t_i)\), start from R280 (C),
\[
 R_M=-\langle\Pi_M D_E,z_E\rangle-\sum_Sv_i(\rho_i-d_i^*)+\langle u_0,y\rangle .
 \tag{1}
\]
Its difference from the actual paired score on \(\mathcal P\) costs \(O_\eta(M^{-1/4})\) in prime limsup after division by \(\sigma_M=(1-c_M)T^{1/4}\). The sparse subfamily \(L_K(|E|+|C|)\le(1-\varepsilon)\sqrt n\) is already paid at fixed \(\varepsilon>0\). The calculations below apply also on its complement. [R280 (A)–(E)](gpt-signed-common-mask-payment-280.md)

For later use put \(h_p=H/T^{1/4}\). In particular \(h_p=O_\eta(1)\) and
\[
 \limsup_p |R_M/\sigma_M-h_p|\ll_\eta M^{-1/4}.                       \tag{2}
\]
Indeed, for the unlocalized remainder \(\mathcal R_M\), set \(e_i=A_i-N_i-g_i-\theta-\beta_i\), \(L_D=\langle D,y-k\rangle\), and let \(E_{\rm cut}\) be the signed omitted masked edge sum from R278. Its finite identity is
\[
 (1-c_M)\mathcal J_M=\mathcal R_M+L_D+E_{\rm cut}+\sum_S v_it_ie_i
                         +c_M(H-\mathcal J_M),
 \qquad \mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle .
\]
Combine R278 (8), \(\limsup_p T^{-1/4}|H-\mathcal J_M|\ll_\eta M^{-1}\), R279 (11) and R280 (C). This uses both signs of the recorded approximation errors.

The inherited transfer is through the physical \(H\). In R273 use the actual terminal negative bulk with ties and no mark, \(A_N=P_N|_{\operatorname{ran}Q_+}\), \(q_N=P_NQ_+e_0\), \(R_\xi=(A_NA_N^*+\xi I)^{-1}\), \(\xi=G^2/T\) on both legs. Its test is \(\langle \xi P_NA_b-A_b(0)q_N,R_\xi v_N\rangle-D_v+\langle Q_+\delta_b,A_N^*R_\xi v_N\rangle=H\), \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\), including the ordinary zero atom and \(O(T^{1/4}/G)\) speed price. With \(m=d-1\) the R272 whole bracket is
\[
 -m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z_v-(E_v-E_r)+\langle x_l,t_r\rangle
 =H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Keep \(r=G/T,\tau=G/\sqrt T,\rho=T^{-2}G^{-2},\rho_0=T^{-3}G^{-4}\), both smoothed donors, the central binomial polynomial, the norm activity \(m\|Y\|=o(T^{1/4})\) or the original matched smooth signed activity, the unpaid increments through exponent zero, and the actual signed first-rectangle adjoint prefix with its corresponding payments. Here \(Y=\delta_b-((I+C_b)/2)^T\delta_{3T}\) uses the time power. Activity tests \(w'-t_r\), drift tests \(w-t_r\). The honest affine defect vanishes under the inherited premises and static Abel costs \(O(1+G^2)\). The full \(\mathcal S_{270}\) retains both Schur-coupled exterior legs, the small left Gram projection before coupling, the original right leg, both linear marked terms and the marked quadratic, real weight with unit atom, signed phase, diagonal, recentering and baseline. Equations (1)–(2) draw the threshold and prefix payments once. [R273 physical solve](gpt-augmented-negative-receiver-273.md) · [R272 bracket](gpt-signed-annulus-defect-pairing-272.md) · [audited transfer](gpt-independent-audit-280.md)

## An exact second Paley factor

Let \(w=\Pi_M D_E\). On \(\operatorname{ran}\Pi_M\) invert \(I_E-B_E\) and put \(w'=(I_E-B_E)^{-1}w\) there. Extend it to the full space by
\[
 u_E=w',\qquad u_C=-A_{CC}^{-1}A_{CE}w',\qquad u_L=0 .
\]
All these vectors are even. The block equations give \((Au)_C=0\) and \((Au)_E=B_Ew'\). Consequently
\[
 (Ku)_E=-w,\qquad \|u\|\le \sqrt5(1-\lambda_0)^{-1}\|D_E\| .
 \tag{3}
\]
The first identity is exact, including an eigenvalue at either endpoint of the closed spectral interval. It uses the Schur minimizer on \(C\) and the inverse on the bottom subspace alone.

For a scalar mask \(a'\) write \(G(a')=K\,{\rm diag}(a')K\), \(\bar a'=n^{-1}\sum a'\), and \(G^\circ(a')=G(a')-\bar a'P\). Use the two actual masks \(m=\mathbf1_E m_0,\ b'=\mathbf1_E\) and the receiver \(tv=(t_i v_i)\), extended by zero. With \(z^u=m_0 Kv-K(tv)\),
\[
 -\langle w,z_E\rangle
 =\langle u,G(m)v\rangle-\langle u,G(b')\,tv\rangle+e_{\rm edge},
 \qquad e_{\rm edge}=-\langle w,(z-z^u)_E\rangle .                  \tag{4}
\]
Thus the signed product cut stays in the finite equality. By R280 (B) its displayed error is \(O_\eta(T^{1/4}/\ell)\). The constant spatial means contribute exactly \(e_{\rm mean}=\bar m\langle u,Pv\rangle-\bar b'\langle u,P(tv)\rangle\). This costs \(O_\eta(T^{1/4}|E|/n)\), and \(|E|/n=O_{\eta,M}(T^{-1/2})\). Both errors divided by \(\sigma_M\) vanish in the prime limit at fixed \(M\). No independence between masks and vectors is used.

## Two genuine shifts and the size of a displacement class

Use cyclic physical indices and \(K_{ji}=k(j-i)\). Define
\[
 C_d=\sum_h u_h\left[v_{h+d}G^\circ(m)_{h,h+d}
                       -(tv)_{h+d}G^\circ(b')_{h,h+d}\right] .
\]
Here and below a subscript \(d\) on \(C_d\) in this section is a cyclic displacement, distinct from the time duration \(b-a\). Equations (1), (4) give the exact signed flux \(e_{\rm edge}+e_{\rm mean}+\sum_{d\in\mathbb Z/n} C_d\) before the original debit and shallow return.

For either mask \(a'\), put \(m'=a'-\bar a'\mathbf1\). There is a uniform estimate on each displacement, including zero,
\[
 \left(\sum_h |G^\circ(a')_{h,h+d}|^2\right)^{1/2}
 \le {2\sqrt p\over n}\,\|m'\| .                                    \tag{5}
\]
Indeed the diagonal is \(\sum_j m'_j k(j-h)k(j-h-d)\). The nonconstant multipliers of this correlation operator are, up to conjugation or a unit phase,
\[
 {1\over n}\sum_{k=0}^{n-1}s(k)s(k+t)e^{2\pi i dk/n},\qquad t\ne0 .
\]
This follows by Fourier inversion of the product and \(s(-k)=s(k)\). On the square torus \(y=g_*^{2k}\), the symbol product is \(\chi(1-y)\chi(1-g_*^{2t}y)\); the last exponential is a character of that torus. Lift it to \(\mathbb F_p^\times\) and insert \((1+\chi(y))/2\). Each complete sum has distinct simple nonzero roots \(1,g_*^{-2t}\), with quadratic inertia unaffected by the character at zero. The two-shift Weil bound is \(2\sqrt p\). At \(t=0\) the multiplier would be \(\delta_{d0}-1/n\); centering removes this mode exactly. Counting-norm Plancherel proves (5). [Complete twisted translate bound, split case](parallel-torus-8.md#a-uniform-bound-for-twisted-translate-correlations)

For any set \(\Delta\) of \(k_\Delta\) displacements, (5), \(0\le t_i\le1\) and Cauchy–Schwarz give
\[
 \sum_{d\in\Delta}|C_d|\ll\sqrt{|E|/n}
            \sum_{d\in\Delta}\|u_{\cdot}\,v_{\cdot+d}\|_2 .
 \tag{6}
\]
The two centered masks have norm at most \(\sqrt{|E|}\). Already the last sum is at most \(\sqrt{k_\Delta}\|u\|\|v\|\), since summing the squared product norms over all \(d\) gives \(\|u\|^2\|v\|^2\). This pays any \(o(n/|E|)\) displacements at fixed \(M\) for the unscaled receiver.

There is a stronger bound for the **actual** hinge. The cold terminal factor satisfies \(\|A_b\|_1\ll\sqrt n,\ \|A_b\|\ll T^{1/4},\ Q_+A_b=Q_+\delta_b,\ \|\delta_b\|\ll T^{-1/4}\). For \(0\le f\le A_b\), pair \(A_b=-KA_b+j_*j_*^*A_b+2Q_+A_b\) against \(f\), and use the genuine R275 fourth moment
\(\|Kf\|_4\ll n^{-1/4}(\|f\|+p^{-1/8}\|f\|_1)\). Since \(\|A_b\|_{4/3}\le\|A_b\|_1^{1/2}\|A_b\|^{1/2}\), this gives
\[
 \|f\|^2\le\langle f,A_b\rangle
 \ll_\eta T^{1/8}\|f\|+T^{-1/4}\|f\|_1 .
\]
Take \(f=A_b\mathbf1_{A_b>B T^{-1/4}}\) for a sufficiently large fixed \(B\); then \(\|f\|_1\le T^{1/4}\|f\|^2/B\). Absorption gives \(\|f\|\ll_\eta T^{1/8}\). This uses the cold factor and the original mark. On \(S\), \(g_i\le r_i=A_b(i)\). Hence \(\tilde v=h_p v=g/T^{1/4}\) has sup norm \(O_\eta(T^{-1/2})\) on \(r\le B T^{-1/4}\) and counting 2-norm \(O_\eta(T^{-1/8})\) on the complement. The same statements hold for \(t\tilde v\). [R275 genuine fourth moment (6)](gpt-signed-middle-height-pairing-275.md) · [terminal concentration argument](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md)

On the shallow portion each product in (6), multiplied by \(h_p\), costs \(O_\eta(T^{-1/2}\|u\|)\). On the deep portion sum the squares first to get \(O_\eta(\sqrt{k_\Delta}T^{-1/8}\|u\|)\) over the family. By \(\sqrt{|E|/n}\ll_{\eta,M}T^{-1/4}\), (3) and (6),
\[
 {h_p\over T^{1/4}}\sum_{d\in\Delta}|C_d|
 \ll_{\eta,M} {k_\Delta\over T^{3/4}}+
                    \sqrt{{k_\Delta\over T^{3/4}}}.                  \tag{7}
\]
This holds also at \(H=0\). On a family \(H\ge\varepsilon T^{1/4}\) divide by \(h_p\ge\varepsilon\) to obtain an unweighted estimate. The prime limit is first, so the \(M\)-dependent constant in (7) causes no loss when \(k_\Delta=o(T^{3/4})\) at each fixed \(M\). The choice of \(\Delta\) may use all computed signs and magnitudes.

Define the remaining signed comparison with its actual debit by
\[
 R_M^\Delta=\sum_{d\notin\Delta} C_d-\sum_Sv_i(\rho_i-d_i^*)+\langle u_0,y\rangle .
\]
Then on every such family of deletions
\[
 \limsup_M\limsup_p [h_p R_M^\Delta/\sigma_M]_+
 = \left(\limsup_M\limsup_p h_p\right)^2.                            \tag{8}
\]
In fact at fixed \(M\), \(h_p(R_M^\Delta-R_M)/\sigma_M\to0\) by (4), (7) and the two explicit errors. Multiply (2) by the bounded \(h_p\), use positive-part Lipschitz continuity and then take the outer limsup. The unweighted comparison also holds up to \(o_{p;\eta,M,\varepsilon}(1)\) against \(R_M/\sigma_M\) on \(h_p\ge\varepsilon\). The multiplier \(h_p\) in (8) keeps the equivalence uniform when \(v=g/H\) has a small denominator. All stored rows and allocations still use \(v\). In particular (8) has value zero exactly when the assigned iterated positive-part test in (1) has value zero.

There is also a single **unweighted** version on all qualifying primes. At each input delete the largest \(k_*=\lfloor T^{3/4}\min(1,h_p^2)/G\rfloor\) absolute displacement contributions (or any family of at most that size). For \(h_p>0\), division of the right side of (7) by \(h_p\) now costs only \(O_{\eta,M}(G^{-1/2})\). At \(h_p=0\) the weights vanish. Thus at each fixed \(M\),
\[
 (R_M^{\Delta_*}-R_M)/\sigma_M\longrightarrow0.                     \tag{8a}
\]
This keeps the exact normalized positive-part test of the mission, permits choosing the deleted classes after seeing the orbit and leaves a comparison on the nonsparse time sets. On \(h_p\ge\varepsilon\) the allowance is at least \(\lfloor T^{3/4}\min(1,\varepsilon^2)/G\rfloor\). For very small hinges (6) separately allows \(\lfloor\sqrt T/G\rfloor\) classes uniformly, so the larger of the two allowances can also be used.

## Obstruction to replacing the gated Gram matrix by its spatial mean

Let \(J\) be the linear lift in (3) on the *entire* even bottom space \(W_0=\operatorname{ran}\Pi_M\). For \(f,g'\in W_0\) the following finite identities hold:
\[
 \langle Jf,G(b')Jg'\rangle=\langle f,g'\rangle,\qquad
 \langle Jf,G(m)Jg'\rangle=\langle f,m_0 g'\rangle_E .
\]
Indeed the gate in the middle sees exactly \((KJf)_E=-f\). On the same vectors the spatial mean of the first matrix gives at most \((|E|/n)\|J\|^2\|f\|\|g'\|\). In particular for \(f\ne0\)
\[
 \frac{\langle Jf,G^\circ(b')Jf\rangle}{\|Jf\|^2}
 \ \ge\ (1-\lambda_0)^2/5-|E|/n .                                   \tag{9}
\]
This rules out a vanishing operator-norm replacement \(G(b')\simeq (|E|/n)P\) on the actual lifted bottom space whenever it is nonzero at large \(M,p\). It also rules out locating this quadratic obstruction in only \(o(n/|E|)\) displacements, by (5)–(6) applied to the two copies of \(Jf/\|Jf\|\) and the single mask \(b'\). An assertion that all these spaces eventually vanish would require its own proof. In the matched term of (4) the second vector is \(tv\), so (9) makes no sign claim about that term. The first identity for \(m\) prices the analogous self-test by its *actual* masked energy.

There is a second precision check on any proposed improvement of (5). For every mask, even one chosen from the orbit,
\[
 \sum_{d,h}|G^\circ(a')_{h,h+d}|^2
 =\operatorname{tr}({\rm diag}(m')P\,{\rm diag}(m')P)
 =(1-2/n)\|m'\|^2 .
\]
The last equality uses \(\sum m'=0\). For every nonconstant mask and \(n\to\infty\), (5) and this identity force a positive fraction of displacements to have diagonal norm \(\gg\|m'\|/\sqrt n\). In particular an \(o(n^{-1/2})\|m'\|\) bound uniform outside \(o(n)\) exceptional displacements fails on the genuine kernel. This norm calculation uses full physical diagonals. The separate self-test (9) already acts on the even space. Neither result supplies a lower bound for the signed \(C_d\) with the actual two receiver weights.

## Narrower single-factor comparison with the exact time charge

The supplementary inverse-square estimate has a two-sided form when the exact charge is kept. Put
\[
 P_M^*=V+\sum_S v_i(b_i-d_i^*),\qquad
 P_M^{\rm lo}=V+\tfrac12\sum_S v_i(b_i+b_i^{\rm lo}).
\]
Here \(b_i^{\rm lo}=\theta-(KB)_i-\sum_j|K_{ij}|(1-\Gamma_{R_i}(j))(u_2)_j\ge\theta/4\). R279 (10) gives \(P_M^*\ge P_M^{\rm lo}\ge V+(\theta/4)\|v\|_1\), also for a negative signed \(d_i^*\). With \(J_i^2=p_i-n_i\), \(J_i^0=\sum_{j\in\mathcal P}m_0(j)f_{ij}\), the exact finite substitution is
\[
 \mathcal R_M+c_MH=\mathcal J_M-L_D-E_{\rm cut}-\sum_S v_it_ie_i .
\]
In the direct expansion of its left side,
\(t_i(A_i-N_i)+\rho_i=t_i g_i+t_i e_i+b_i+\beta_i\).
The signed row errors therefore cancel *before* taking any inequality. In particular
\[
 H+P_M^*=\sum_S v_iJ_i^0+\langle u_0,y\rangle+(H-\mathcal J_M)
           + L_D+E_{\rm cut}+\sum_Sv_i(J_i^2-J_i^0-d_i^*) .
\]
R278 bounds the lift and signed edge errors by \(o_{\eta,M}(T^{1/4})\); the actual shallow return has the same price by \(\|u_0\|\ll T^{1/4}/G\) and R278 (10). The last sum has absolute prime-limsup price \(O_\eta(T^{1/4}/M)\) in the sense of normalization by \(T^{1/4}\), by the R279 gate estimates and the retained rectangle. The same price applies to \(H-\mathcal J_M\).

In \(\sum v_iJ_i^0\) the single-factor band restriction costs \(O_\eta(M^{-1})\) in \(T^{1/4}\) units by the R280 high absolute row bound and low counting-norm bound. Undoing the product cut *in this comparison* costs \(O_\eta(1/\ell)\) in those units. For any \(0<\lambda\le1/2\) held fixed at each prime limit, write \(Q_\lambda=\mathbf1_{[0,\lambda]}(B_E)\) on the even space. R280 gives \(\limsup_p T^{-1/2}\langle U_E,B_EU_E\rangle\ll_\eta M^{-2}\) by trial completion with the actual \(U_C\) and the \(U_L\) price. Also \(\|D_E-U_E\|=o_{\eta,M}(T^{1/4})\). Thus testing the high spectral complement against \((m_0Kv)_E\) of norm at most one costs \(O_\eta((M\sqrt\lambda)^{-1})\) in normalized prime limsup. This proves
\[
 \limsup_p T^{-1/4}
 \left|H+P_M^*+\langle Q_\lambda D_E,(m_0Kv)_E\rangle\right|
 \ll_\eta M^{-1}+(M\sqrt\lambda)^{-1}.                               \tag{10}
\]
There is no slack division in (10). Lowering \(P_M^*\) to \(P_M^{\rm lo}\) gives precisely the supplementary one-sided inequality; the lost slack is \(\sum_S v_i[(b_i-b_i^{\rm lo})/2-d_i^*]\). Its positive upper score alone leaves the target open. [R279 reconstruction of (12)](gpt-independent-audit-279.md#primary-comparison-11-and-reconstructed-12) · [bound supplementary calculation](../coordination/drafts/round-280-inverse-square-spectral-payment.md)

For \(\lambda_M=M^{-2}\log^2(2+M)\), (10) is a two-sided reduction of the actual \(H/T^{1/4}\) with error tending to zero in the prescribed order. On \(H\ge\varepsilon T^{1/4}\), choose \(\lambda=C_{\eta,\varepsilon}/M^2\) with the constant sufficiently large, then \(M\) sufficiently large and fixed. On all sufficiently large primes of that sequence the single projected negative overlap exceeds \(P_M^*+(\varepsilon/2)T^{1/4}\), after choosing the error margin strictly smaller than \(\varepsilon/2\). In particular \(\|Q_\lambda(m_0Kv)_E\|\gg_\eta\varepsilon\). This verifies the necessary inverse-square-width condition by the signed finite substitution. More generally (10) and \(\|D_E\|\ll_\eta T^{1/4}\) show that vanishing of the unsigned projected norm at \(\lambda_M\) would also force vanishing of \(\theta\|v\|_1/T^{1/4}\) in the iterated limit. Thus an actual family with \(\|v\|_1\gtrsim T^{3/4}\) would obstruct that stronger shortcut even if its hinge were small. Existence of such a family is open.

The same exact lift (3) using \(w=Q_\lambda D_E\) expresses the overlap in (10) as \(\langle u,G(m)v\rangle\), with **positive** sign on this Gram pairing for the negative overlap. Equations (5)–(7) also apply to its single centered mask. Consequently at each sufficiently large fixed \(M\) on such a failing sequence, even after removing any \(o(T^{3/4})\) displacements, the remaining signed centered sum must exceed \(P_M^*+(\varepsilon/3)T^{1/4}\) eventually. The mean, deleted terms and finite comparison errors each enter at the stage indicated above. This required excess involves the actual positive charge \(P_M^*\). No qualifying family realizing it has been established.

## Finite controls and reproducibility

The [checker](paley-281-signed-even-bottom-overlap-check.py) verifies the 17 distinct mission input hashes, uses the pinned constructors and rebuilds every archived R280 case with a bottom-flux interval. There are ten such cases at \(p=13,53,97,181\), including an empty hinge. At 1024-bit Arb/Acb precision it encloses the matrix sign projector, solves \((I-B_E\Pi_M)w'=w\), checks (3) entry by entry, reconstructs the cut scalar and original ledger against the archived enclosures, and checks the finite compensated substitution. It explicitly sums the centered matrices over cyclic displacements, verifies (5) for each displacement, the exact total squared norm, and the quadratic \(b'\) identity. In the computation the full projector acts on an even input, giving the same result as its even restriction. Each rational matrix sign iterate \(X\) preserves eigenvalue signs; the entrywise enlargement \(\|X^2-I\|_\infty/2\) of \((I-X)/2\) covers the true projector by the scalar spectral bound and symmetry. The R280 inertia checks exclude an eigenvalue at the threshold in these ten cases.

Three illustrative interval midpoints are shown below. The finite mean term can be material, and the centered sums have both signs. [Interval archive](paley-281-signed-even-bottom-overlap-interval.jsonl)

| \(p,\eta,M\) | Physical cut flux | Spatial mean term | Sum of centered displacements | Displacement zero |
|---|---:|---:|---:|---:|
| \(53,119/1000,2\) | 0.04180321 | 0.01040795 | 0.03139527 | 0.01540133 |
| \(97,1/200,2\) | 0.03641211 | 0.03213298 | 0.00427913 | −0.00211879 |
| \(181,119/1000,2\) | 0.01560670 | 0.02032440 | −0.00471771 | 0.00620511 |

All ten cases have nonempty middle and high blocks. All ten cut-error enclosures contain zero, and R280 found \(X\) empty in all archived cases. The nonempty-rectangle payment here rests on R279's analytic bounds. These finite inputs check the decomposition only. For byte replay from the repository root run

~~~sh
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-281-signed-even-bottom-overlap-check.py \
  | cmp - research/paley-281-signed-even-bottom-overlap-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-even-bottom-overlap-281.md > /dev/null
shasum -a 256 research/gpt-signed-even-bottom-overlap-281.md \
  research/paley-281-signed-even-bottom-overlap-check.py \
  research/paley-281-signed-even-bottom-overlap-interval.jsonl
~~~

Checker SHA-256 is `f6afe38f1338480eb5df683baeebb8be77db72ca34e4f32cae7ab807a21d47fa`. Interval archive SHA-256 is `859926230b37d126cf1a9119b042c03ac9a5d2d8717a62a2607c4602877f2fa6`. The delivery message supplies the digest of the closed report.

## One ranked next test

**1. Test the signed sum over the remaining displacements against \(P_M^*\) in (10).** Use the single-mask lift at \(\lambda_M\). For example remove the \(\lfloor T^{3/4}/\log(2+T)\rfloor\) largest absolute centered displacement contributions, with arbitrary tie breaking. On any \(h_p\ge\varepsilon\) family (7) pays their entire signed sum. For the rest the data to compare are the two-shift multipliers in (5) against the Fourier coefficients of the actual centered mask and of \(h\mapsto u_hv_{h+d}\). A signed upper bound by \(P_M^*+o(T^{1/4})\) in the iterated sense on every such family would contradict the necessary excess for every \(\varepsilon>0\) and settle (1). The missing estimate concerns cancellation across these displacements at the undilated physical receiver. Equations (5), (7) and (9) explain why termwise absolute estimates or spatial-mean replacement leave that comparison open.
