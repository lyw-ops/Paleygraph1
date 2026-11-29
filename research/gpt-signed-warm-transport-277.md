# R277 · Signed warm transport outside the hinge

Sole investigator's report for `cand:delayed-window-negative-tail`.

## Verdict

**The critical first tail remains open.** At each fixed \(M\), the entire off-hinge adverse warm sum minus its favorable counterpart equals a pairing of intermediate cold endpoint changes with the original \(k\), plus an explicit hinge correction, up to \(o(T^{1/4})\). Equation (6) gives the correction and prices both excluded height ranges. Equation (8) retains just the intermediate changes, a shallow hinge field and the original debits. Its normalized positive part has the same prime limsup as R276 (11). A sign estimate for this remaining scalar, or a qualifying prime sequence with positive iterated limsup, is missing.

There is also a local cancellation estimate. Any \(O(T/G^2)\) exterior sites, even selected for the largest adverse products, can be removed if the explicit signed field in (3) is carried to their exterior complement. A larger set has the signed endpoint price (5). Both estimates preserve the timed debit for the comparison that still needs it.

## Original score and hypotheses

Fix \(\eta>0\) and both constants in \(E_b=\|x_b\|^2\asymp\sqrt T\). Use counting norms and genuine primes \(p\equiv1\bmod4\), with \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ I=[l,b)\cap\mathbb Z,\ m=d-1\). Let \(j=\mathbf1/\sqrt n,\ P=I_n-jj^*,\ Q_\pm=(P\pm K)/2\), where the real symmetric Paley convolution has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive generator and \(K^2=P\). Write \(L_K=\sqrt n\|Ke_0\|_\infty=O(1)\).

The zero-start cold and warm orbits \(x,z\) use the midpoint \((y+K\phi(y))/2\), with \(\phi_i(y)=\sqrt{y_i^2+4w_i}\), a common unit mark and respective bulk floors zero and \(1/(nT)\). Let \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t)+z_t)/2,\ \Omega=\sum_{t\in I}c_t,\ \theta=\eta d/\sqrt n\). The off-mark hinge is \(g=[-x_b-|x_a|-\Omega-\theta]_+\), with \(g(0)=0,\ H=\|g\|,\ v=g/H\) for \(H>0\) and \(v=0\) otherwise. Write \(S=\operatorname{supp}v,\ O=S^c\). On \(S\), \(r_i=-x_b(i)>\theta,\ \Omega_i\le r_i\), and \(x_t(i)\le0\) at **every** \(t\in I\). The mark belongs to \(O\).

Keep the actual terminal pieces \(u_0,u_1,u_2\) of \(A_b\) on \([0,t_0],(t_0,t_1],(t_1,\infty)\), where \(t_0=(TG^2)^{-1}\) and \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\). Put \(E=(A_a-u_1)_+\), choose the least \(s\ge0\) with \(L_K\|(E-s)_+\|_1\le\eta d/4\), and set \(B=(E-s)_+,\ F=(u_1-A_a)_+-\min(E,s),\ \Theta=\theta\mathbf1+Ku_2-KB\). For \(R=2^j\theta,\ j\ge0\), use \(w_R=\mathbf1_{\{R\le r<2R\}}v\). Fix \(M\ge1\), \(h_0=M^{-3}/T,\ h_R=\max(h_0,M^2T^{-3/2}/R^2),\ J_R=\mathbf1_{\{h_0<|F|\le h_R\}}\). In R276 (1), \(U_J\) is the mean of \(C_t+c_t\) on \(J\), \(\alpha=\min(1,T^{1/4}/(1+\|U_I\|))\) and \(W=a(U_{[0,a)}+U_{[b-a,b)}+\alpha U_I)\). Freeze the actual rows
\[
 \gamma=F/(u_1-A_a),\qquad
 \Gamma_R=J_R\mathbf1_{\{W\le G^3|F|\}}\gamma,\qquad
 y=\sum_R\Gamma_R Kw_R,\qquad k=Q_-y ,
\]
with zero ratio at zero denominator. The \(d_i\) sum \(v_i(z_t(i))_+\) on the original selected site-times specified below (7), and vanish off \(S\). Let \(V=\sum_i d_i,\ P_i=\Omega_i(-k_i)_+,\ V_{\rm use}=\sum_i\min(P_i,d_i)\). The **main score** is exactly
\[
 \mathcal W_M=\sum_i(P_i-d_i)_+-\langle\Omega,k_+\rangle
 -(V-V_{\rm use})-B_{\rm th}+\langle u_0,y\rangle .                 \tag{1}
\]
Here \(B_{\rm th}=\langle\Theta,v\rangle-\langle u_2,y\rangle
=\sum_R\langle\theta\mathbf1-KB+K[(1-\Gamma_R)u_2],w_R\rangle
\ge(\theta/4)\|v\|_1\). The shallow return is \(O(T^{1/4}/\sqrt G)\). Their actual signed values enter all comparisons. We use \(\mathcal W_M=-\langle\Omega,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle\). The matched activity and first-rectangle hypotheses for transfer are recorded below. [R276 score and audit](gpt-independent-audit-276.md)

## Removing selected exterior sites with their compensation

Choose \(D\subset O\) after observing the orbit and \(k\), write \(d_D=|D|\), and let \(E_D\) extend by zero. For restrictions indexed by \(D\), use the following real interpolation in the negative sector.
\[
 C_D=E_D^*Q_-E_D,\quad t=C_D^{-1}k_D,\quad q=Q_-E_Dt,\quad
 u=KE_Dt+\frac{\sum_{i\in D}t_i}{n}\mathbf1 .                     \tag{2}
\]
Use \(q=u=0\) on the empty set. Whenever \((L_K/\sqrt n+1/n)d_D\le1/2\), the row-sum bound on \(2C_D-I_D=-E_D^*(K+jj^*)E_D\) gives \(\|C_D^{-1}\|\le4\). Thus \(\|q\|^2=\langle k_D,C_D^{-1}k_D\rangle\le4\|k_D\|^2\). We have \(q_D=k_D\) and \(q=-u/2\) outside \(D\). The remaining test \(k-q\) vanishes on \(D\).

Summing \(Q_-c_t=-Q_-(z_{t+1}-z_t)\) gives \(\|Q_-\Omega\|\le\|z_b-z_l\|\ll T^{1/4}\) by zero-start growth at \(l\), critical energy at \(b\) and the same-start cross-floor bound. Also \(\|\Omega_S\|\le\|x_b\|\). Therefore
\[
 \begin{aligned}
 \mathcal E_D
   &=-\langle\Omega_D,k_D\rangle+\tfrac12\langle\Omega_{O\setminus D},u_{O\setminus D}\rangle
     =-\langle\Omega,q\rangle+\langle\Omega_S,q_S\rangle,\\
 |\mathcal E_D|&\ll T^{1/4}\|k_D\| .
 \end{aligned} \tag{3}
\]
In fact the full exterior scalar is \(\mathcal E_D-\langle\Omega_{O\setminus D},(k+u/2)_{O\setminus D}\rangle\). The mean in \(u\) compensates the exterior correction. Even if every selected site is adverse, the correcting field can take both signs. Only the whole signed grouping has the stated price.

Put \(\mathcal A=\{|F|>h_0\}\). Since \(\|F\|^2\ll\sqrt T\), \(|\mathcal A|\ll M^6T^{5/2}\). The row \(y\) is supported there and \(\|y\|_\infty\le L_K\|v\|_1/\sqrt n\ll_\eta T^{-3/4}\) by flatness, \(0\le\Gamma_R\le1\) and \(\theta\|v\|_1\le\|x_b\|\). For every unit row \(f\) supported on \(D\), the genuine R275 (6) fourth moment gives
\[
 \|\mathbf1_{\mathcal A}Kf\|\le|\mathcal A|^{1/4}\|Kf\|_4
 \ll M^{3/2}T^{-1/8}(1+T^{-3/8}\sqrt{d_D}).
\]
Duality bounds \(\|(Ky)_D\|\) by this expression times \(\|y\|\). Since \(2k=y-Ky-jj^*y\),
\[
 \|k_D\|\ll_\eta T^{-3/4}\sqrt{d_D}
 +\|y\|\left[\sqrt{d_D/n}+M^{3/2}(T^{-1/8}+\sqrt{d_D/T})\right].  \tag{4}
\]
This bound applies to **any** coordinate set, including subsets of the hinge. Already \(\|y\|\ll_\eta\sqrt G\) by summing the disjoint block norms. For \(d_D=O(T/G^2)\), (3) therefore costs \(O_{\eta,M}(T^{1/4}/\sqrt G)\) on the exterior, even if \(D\) consists of the largest adverse products there. [R275 fourth-moment input](gpt-signed-middle-height-pairing-275.md)

**A signed price on a larger set.** Put \(U=A_b-A_a\) in full physical coordinates. For \(d_D\le\sqrt n/G^2,\ D\subset O\),
\[
 \mathcal E_D=-2\langle U_D,k_D\rangle+O_\eta(T^{1/4}/\sqrt G).    \tag{5}
\]
To check the full-endpoint transport, let \(\delta_t=x_{t+1}-x_t,\ e_t=z_t-x_t,\ \mu_t=j^*\phi^0(x_t)/2\). The midpoint gives \(Q_+A_t=Q_+\delta_t,\ Q_-C_t=-Q_-\delta_t,\ j^*A_t=\mu_t\). Since \(x=C-A\), \(Q_-(A_{t+1}-A_t)=Q_-C_{t+1}\). Summing from \(a\) through \(b-1\) includes the final \(C_b\). Combined with the warm telescope this gives
\[
 Q_-(\Omega-U)=Q_-(\delta_b-e_b+e_l),\qquad
 (I-Q_-)U=Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j .
\]
In particular \(\|Q_-(\Omega-U)\|\ll1\). The full norm \(\|Q_-\Omega-U\|\ll1+T^{1/16}\) uses R276's prefix speed and energy identity. Only this endpoint identity from the supplementary direction is used. The terminal cuts and \(\Gamma_R\) remain those of (1). [R276 endpoint and speed estimates](gpt-signed-depth-band-comparison-276.md)

In (2), \(\|t-2k_D\|\ll G^{-2}\|k_D\|\). Thus replacing \(-\langle(Q_-\Omega)_D,t\rangle\) by \(-2\langle U_D,k_D\rangle\) costs \(O((1+T^{1/16})\sqrt G+T^{1/4}G^{-3/2})\). The hinge satisfies \(|S|\theta^2\le\|x_b\|^2\) and \(\|\Omega_S\|_1\le\sqrt{|S|}\|x_b\|\ll_\eta T\). Flatness gives \(\|u\|_\infty\le(L_K/\sqrt n+1/n)\sqrt{d_D}\|t\|\). As \(D\cap S=\varnothing\), this prices \(|\langle\Omega_S,q_S\rangle|\ll_\eta T^{1/4}/\sqrt G\), proving (5). In particular one may select \(O(T/G^2)\) arbitrary sites and fill the larger allowance with sites satisfying \(U_i\operatorname{sgn}(k_i)\ge-T^{-1/2}\). To obtain the subcritical **upper** price, apply (4) and \(\|U\|\ll T^{1/4}\) on the arbitrary group, and use \(T^{-1/2}\sqrt{d_D}\|k\|\) for the adverse endpoint products on the other group. Retaining the signed term in (5) gives a two-sided estimate without this selection rule.

## Cancellation on the entire exterior

Define \(\ell=\log(2+G)\). The nested masks give \(\|k\|\le\|y\|\ll_\eta\ell\). Indeed, order the \(O_\eta(G)\) nonempty blocks by increasing \(R\). At any donor coordinate \(\Gamma_R(i)\) is a common value in \([0,1]\) on a prefix and zero afterwards, since \(h_R\) decreases to \(h_0\). Pad the list with zero rows to a power of two. Every prefix is the disjoint union of at most one dyadic interval from each level. At a fixed level,
\[
 \sum_{D'\ {\text{in level}}}\left\|K\sum_{R\in D'}w_R\right\|^2
 \le\sum_{D'\ {\text{in level}}}\left\|\sum_{R\in D'}w_R\right\|^2\le1.
\]
The pointwise maximum of the absolute block sums at this level therefore has norm at most one. Summing these maxima over the levels bounds all prefix sums simultaneously and proves the claim. This argument also covers an empty receiver.

Set \(B_0=\ell^2,\ h=(TB_0^3)^{-1},\ h^+=B_0T^{-1/4}\). Let \(U_{\rm mid}=\mathbf1_{O\cap\{h<|U|\le h^+\}}U\). These are cuts on the *exterior endpoint test* after the actual \(k\) has been formed. At each fixed \(M\),
\[
 \boxed{\displaystyle
 -\langle\Omega_O,k_O\rangle
 =-\langle U_{\rm mid},k\rangle-\langle g+\theta\mathbf1_S,k\rangle
       +O_{\eta,M}(T^{1/4}/\ell).}                                   \tag{6}
\]
The term \(\theta\mathbf1_S\) tests every hinge site with weight \(k_i\). It is distinct from the threshold debit on \(v\).

For the exact identity before cutting \(U\), \(U_i-\Omega_i=g_i+\theta+(x_a(i))_+\) on \(S\), including arbitrarily small positive \(v_i\). Subtracting the hinge from the full-sector transport gives the right side of (6) with \(\mathbf1_O U\) and the extra terms
\[
 -\langle\mathbf1_S(x_a)_+,k\rangle-\langle\delta_b-e_b+e_l,k\rangle .
\]
The first costs at most \(\|\delta_a\|\|k\|\) by the first honest empty visit at \(l\), and both cost \(O_\eta(\ell)\) together. Equivalently, if one centers \(\Omega\) by a constant \(c\) on \(O\), the negative exterior pairing requires the added \(+c\sum_{i\in S}k_i\). The corresponding constant in the negative hinge pairing is \(-c\sum_{i\in S}k_i\). In the net test \(k+v\), centering the hinge also requires \(-c\sum_{i\in S}v_i\). Formula (6) uses physical, uncentered occupations throughout.

For the small changes, \(\min(|U|,h)\le\min(A_b,h)+\min(A_a,h)\). The terminal squared norm of the clipped row is at most \(h\mu_b\sqrt n\). For the prefix use R275 (5) with \(q_0=\lfloor a/B_0^2\rfloor\ge1\) eventually. It bounds the clipped norm by \(\sqrt{2q_0}+(h\sqrt n)^{1/2}(a/q_0)^{1/4}\ll T^{1/4}/B_0\). The pairing costs \(O(T^{1/4}\ell/B_0)\). For the large changes \(\|U\|^2\ll\sqrt T\) gives at most \(O(T/B_0^2)\) sites. On that many sites (4) with the nested-mask bound gives \(\|k_D\|\ll_{\eta,M}1/\ell\) for sufficiently large primes. This proves (6). Both absolute prices hold on arbitrary subsets of their respective tails. Another valid choice is \(B_0=G\), with the wider band and error \(O_{\eta,M}(T^{1/4}/\sqrt G)\) already from \(\|y\|\ll\sqrt G\).

## What the timed charge pays

Let \(\beta_i=d_i/v_i\) on \(S\) and zero elsewhere. Thus \(\beta_i\) sums \((z_t(i))_+\) for \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor\) with \(|x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{s=0}^{J-1}|x_{t+s}(i)|<r_i/G,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). In counting norm,
\[
 0\le\mathbf1_S\Omega-\beta\quad\text{entrywise},\qquad
 \|\mathbf1_S\Omega-\beta\|\ll_\eta 1+T^{1/4}/G .                   \tag{7}
\]
Indeed, any discarded portion with accumulated row \(f\) on \(S\) satisfies \(\|f\|^2\le\sum r_i f_i\) since \(f_i\le\Omega_i\le r_i\). R274's fixed-terminal comparison bounds this weighted sum on the last \(L'=\lfloor\sqrt T/G\rfloor\) times by \(O((1+L'T^{-1/4})^2+L'/T)\). On the preceding times R274 (2) gives \(\sum |x_t(i)|c_t(i)=O(1)\) over the hinge, so the sites failing the instantaneous cutoff cost \(O(T^{1/4}/G)\) in norm. The shifted comparison, averaged over \(J\) steps, bounds the sum weighted by mean future depth by \(O(J+1)\). Hence the remaining sites failing the future cutoff cost \(O(\sqrt{G(J+1)})\) in norm. On the selected times the floor correction is at most \(1/\sqrt{nT}\) per site-time, hence \(m\sqrt{|S|}/\sqrt{nT}\ll_\eta T^{-1/4}\) in norm. This proves (7) even when the receiver is very small. [R274 warm comparison](gpt-signed-real-mark-warm-ledger-274.md)

**Ranked test 1.** Take \(S_0=S\cap\{r_i\le h^+\}\) and the narrower \(U_{\rm mid}\) from (6). Estimate the positive part of the single scalar
\[
 \mathcal J_M=-\langle U_{\rm mid},k\rangle
 -\langle\mathbf1_{S_0}(g+\theta\mathbf1_S+\beta),k\rangle
 -V-B_{\rm th}+\langle u_0,y\rangle .                               \tag{8}
\]
The complete hinge ledger in (1) is exactly
\(\sum_{i\in S}(P_i-d_i)_+-\langle\mathbf1_S\Omega,k_+\rangle-(V-V_{\rm use})
=-\langle\mathbf1_S\Omega,k\rangle-V\).
Also \(|S\setminus S_0|\le\|x_b\|^2/(h^+)^2=O(T/B_0^2)\), so (4) prices the *whole* deep-hinge pairing of \(g+\theta+\Omega\) against \(k\) at \(O_{\eta,M}(T^{1/4}/\ell)\), using \(0\le g_i+\theta+\Omega_i\le r_i\). On \(S_0\), (7) allows replacement of \(\Omega\) by \(\beta\) against \(k\). In particular
\[
 |\mathcal W_M-\mathcal J_M|\ll_{\eta,M}T^{1/4}/\ell .
\]
The entire \(V=\langle\beta,v\rangle\) remains in (8), including sites outside \(S_0\). Using \(-\langle\Omega,k+v\rangle\) instead in (1) would introduce \(+\langle\Omega,v\rangle-V\) once. Equation (8) keeps \(V\) exact. The local interpolation (3) is a separate way to price selected sites and provides no additional credit to (8).

The precise gap is whether the adverse intermediate endpoint changes and the adverse shallow hinge field exceed their favorable counterparts and \(V+B_{\rm th}-\langle u_0,y\rangle\) by order \(T^{1/4}\). The reduction (8) is two-sided. Thus the sought \(\limsup_{M\to\infty}\limsup_{p\to\infty}T^{-1/4}[\mathcal J_M]_+=0\) is equivalent to the assigned comparison. The constants depending on \(M\) are used only before taking the prime limsup at that fixed \(M\).

## Transfer through the physical hinge

R275–276 give \(\limsup_p T^{-1/4}|H-\mathcal W_M|\ll_\eta M^{-1}\) at fixed \(M\). In R273's real shift let \(N\) be the actual terminal negative bulk including ties and excluding the mark, \(A=P_N|_{\operatorname{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\lambda=(AA^*+\lambda I_N)^{-1}\). Keep \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\). At \(\lambda=G^2/T\),
\[
 H=\langle\lambda P_N A_b-A_b(0)q_N,R_\lambda v_N\rangle-D_v
   +\langle Q_+\delta_b,A^*R_\lambda v_N\rangle .
\]
The final term costs \(O(T^{1/4}/G)\). The ordinary zero atom and the signed soft mark use the same shift. This transfer is unrestricted by additional mass conditions. [R273 real-shift comparison](gpt-augmented-negative-receiver-273.md)

At \(r=G/T\) the original **whole** R272 (11) bracket is
\[
 -m\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
 +(Y_s-Y_r)-Z-(E_v-E_r)+\langle x_l,t_r\rangle
 =H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Here \(w=Pv,\ w'=(I-L_\rho)w,\ t_r=(I-P_r)w',\ v_o=L_\tau w',\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\), with outgoing \(\rho_0=T^{-3}G^{-4}\). The centered \(C=KPM_bP\) uses minus on bulk ties and the true marked slope. Keep the original smoothed input cuts \(x_L,x_H\), the actual central binomial polynomial \(B_c\), \(Y=\delta_b-((I+C)/2)^T\delta_{3T}\), \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle\). The drift \(x_b-x_l-m\delta_b\) tests \(v,t_r\) in \(E_v,E_r\), and \(Z=D_v+\langle x_l,v\rangle\). Thus the complementary activity tests \(w'-t_r\), the complementary drift tests \(w-t_r\), and the prefix on \(t_r\) is restored with its sign. Keep all unpaid marked and bulk increments through exponent zero under the original norm activity \(m\|Y\|=o(T^{1/4})\) or its matching smooth scalar hypothesis. The first-rectangle reading retains its signed adjoint prefix and matching adjoint payments, vanishing honest affine defect and \(O(1+G^2)\) static Abel cost.

Both exterior legs of \(\mathcal S_{270}\) use the full complementary inverse
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2}.
\]
Keep the small real left Gram projection before the couplings, original right leg, both linear marked terms and marked quadratic. At \(b_*=T^{3/4}G\), the real weight includes the unit atom through \(|\kappa|\le\sqrt{b_*}\). The signed phase weight is \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\). The diagonal, explicit recentering and signed baseline enter once. The interpolation inverse (2) acts only on the exterior warm test. All transfers here use the complete scores through \(H\). [R272 signed ledger](gpt-signed-annulus-defect-pairing-272.md) · [R273 whole bracket](gpt-augmented-negative-receiver-273.md)

## Finite controls and replay

The checker verifies the two mission files and their sixteen bound inputs, then rebuilds the physical zero-start orbits with 1024-bit Arb/Acb arithmetic. At \(M=2,\ L=G^3\), it checks (1) against all seven frozen rows, including \(V_{\rm use}\) and \(B_{\rm th}\). It verifies the interpolation, its exterior redistribution and its endpoint correction, the full signed exterior identity with the mean compensation, and the exact finite difference between (8) and (1). Rounded midpoints from outward enclosures follow. The favorable column is the positive magnitude subtracted from the adverse column.

| \(p\) | \(\eta\) | Exterior adverse | Exterior favorable | Exterior net | Original (1) | Reduced (8) |
|---:|:---|---:|---:|---:|---:|---:|
| 13 | 3/1000 | 0.152657 | 0.162035 | −0.009378 | 0.034354 | 0.023111 |
| 53 | 119/1000 | 1.306982 | 1.088040 | 0.218942 | 0.034862 | 0.143934 |
| 97 | 1/200 | 1.566428 | 1.544392 | 0.022035 | 0.105482 | 0.185610 |
| 181 | 119/1000 | 1.893750 | 1.744846 | 0.148904 | −0.090722 | −0.001624 |
| 389 | 1/200 | 2.285507 | 2.113154 | 0.172353 | 0.284754 | 0.225953 |
| 2069 | 1/200 | 4.034126 | 3.900352 | 0.133774 | 0.215714 | 0.205154 |
| 53 | 1 | 0 | 0 | 0 | 0 | 0 |

For (3) the finite selection takes the mark and the first other certified adverse exterior site if available. At 2069 these sites are \(\{0,2\}\). Their raw term \(+0.529812\) has exterior compensator \(-0.529442\), while the original \(V_{\rm use}=V\) is about \(4.38\times10^{-5}\). At 97 the raw term is \(-0.487773\) and the compensator \(+0.487359\). These signs illustrate why imposing a sign on the compensator would discard part of the comparison. Two depth blocks occur at 389 and 2069. All seven main finite controls have an empty deep hinge at the analytic \(h^+\). Additional finite cutoffs at 389 exercise both a split hinge and removal of large exterior changes. Their identities include the actual omitted terms. The finite constants and rows do not establish an asymptotic sign or an activity hypothesis.

From the repository root, these commands replay both the baseline and the new interval archive byte-for-byte, check that the report parses, and print all three final file hashes.

~~~sh
cd /Users/lyuyuwei/Paley
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-276-signed-depth-band-comparison-check.py \
  | cmp - research/paley-276-signed-depth-band-comparison-interval.jsonl
.venv/bin/python -B research/paley-277-signed-warm-transport-check.py \
  | cmp - research/paley-277-signed-warm-transport-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-signed-warm-transport-277.md > /dev/null
shasum -a 256 research/gpt-signed-warm-transport-277.md \
  research/paley-277-signed-warm-transport-check.py \
  research/paley-277-signed-warm-transport-interval.jsonl
~~~

The replay source SHA-256 is `25ab58c9374f96696a14806d7205bb413306d36b1094a9f95912064e1ffa9a89`. The interval archive SHA-256 is `db60983da41e0ede269c7ed7c76d6c662e4507789a71b8849236dea169196e6a`. The delivery message records the digest of this completed report. This is the sole investigator's assessment. Independent review is pending.
