# Independent R275 mathematical audit

## Verdict

The bound R275 report establishes a prime-uniform reduction of R274 (14) at the scale \(T^{1/4}\). It pays the common prefix height with the original absolute prefix, caps the unmatched excess with a specified share of the threshold, and removes two ranges of signed height changes at explicit absolute prices. The remaining correlation can have either source sign. The uniform upper bound on its positive part, a qualifying prime counterexample, and the ordinary prime Lovász theta limit remain open. This is an independent agent assessment of the bound report. The launch evidence is recorded separately below. [R275 report](gpt-signed-middle-height-pairing-275.md) · [R274 baseline](gpt-independent-audit-274.md)

### Class, receiver and the R274 starting score

Fix \(\eta>0\) and both constants in \(E_b=\|x_b\|^2\asymp\sqrt T\) through genuine primes \(p\equiv1\bmod 4\). In counting norms put \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ m=d-1,\ I=[l,b)\cap\mathbb Z\). The real symmetric convolution \(K\) has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive generator, \(j=\mathbf1/\sqrt n,\ K^2=P=I_n-jj^*,\ Q_c=(P+K)/2\). Its uniform column bound is \(L_K=\sqrt n\|Ke_0\|_\infty=O(1)\). The two Jacobi sums obtained by resolving the square indicator give this entry bound, including the exceptional lifts.

The cold \(x\) and warm \(z\) start at zero and use \((y+K\phi(y))/2,\ \phi_i(y)=\sqrt{y_i^2+4w_i}\), with common unit mark and respective bulk floors \(0,1/(nT)\). Set \(f_k=\phi^0(x_k),\ A_k=(f_k-x_k)/2,\ \mu_k=j^*f_k/2,\ \delta_k=x_{k+1}-x_k,\ c_k=(z_k+\phi^w(z_k))/2,\ \Omega=\sum_Ic_k,\ \theta=\eta d/\sqrt n\). The receiver is exactly \(g=[-x_b-|x_a|-\Omega-\theta]_+\) off the root, \(g(0)=0,\ H=\|g\|,\ v=g/H\) for \(H>0\), and \(v=0\) otherwise. On its support \(r_i=-x_b(i)>\theta\), all \(x_k(i)\le0\) throughout \(I\), and \(\theta\|v\|_1\le\sum r_iv_i\le\|x_b\|\). All restrictions inherit \(v\)'s normalization. The terminal bounds use the inherited late speed \(\|\delta_k\|\ll T^{-1/4}\) on \([3T,b]\). Activity and the adjoint comparison enter the whole-score transfer below. No extra spectral-mass assumption enters the spatial estimates.

Write \(u_-=A_b\). Use its actual values on \([0,t_0],(t_0,t_1],(t_1,\infty)\) for \(u_0,u_1,u_2\), respectively, where
\[
 t_0=(TG^2)^{-1},\qquad t_1=\max\{t_0,2L_K\|A_b\|^2/(\eta d)\}.
\]
The midpoint gives \(\mu_b^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2=O(1)\). Thus \(\|u_0\|\le(t_0\mu_b\sqrt n)^{1/2}\ll T^{1/4}/G\) and \(\|Ku_2\|_\infty\le L_K\|A_b\|^2/(\sqrt n\,t_1)\le\theta/2\). The whole deep field enters \(\theta_{\rm eff}=\theta\mathbf1+Ku_2\), including the soft root when deep.

For \(L=\lfloor\sqrt T/G\rfloor,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor),\ \kappa=G^2/\sqrt T\), \(V\) is the sum of \(v_i(z_k(i))_+\) over the original support and \(k\in I,\ k<b-L\), subject to **both** \(|x_k(i)|<\kappa r_i\) and \(J^{-1}\sum_{h=0}^{J-1}|x_{k+h}(i)|<r_i/G\). The equality cases are discarded. In R274 (2), the endpoint loss, squared mean differences and \(\sum_{I,i\in\operatorname{supp}v}|x_k(i)|c_k(i)\) are controlled from the same zero start. The suffix comparison uses the true image \(x_b+\delta_b\), and the forward comparisons use \(x_{k+h+1}\). Their respective costs on \(v\) are \(O(1+LT^{-1/4})\) and \(O(\sqrt{G(J+1)})\); the depth and soft-positive replacements cost \(O(\kappa^{-1/2})\) and \(O_\eta(T^{-1/4})\). Consequently \(0\le\langle\Omega,v\rangle-V\ll_\eta 1+T^{1/4}/G\). No size or sign cancellation for \(V\) beyond its physical nonnegativity follows.

With \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\), the exact terminal identity is \(H=-\langle KA_b,v\rangle-D_v+e_b\), \(e_b=2\langle Q_c\delta_b,v\rangle+\mu_b\langle j,v\rangle=O_\eta(T^{-1/4})\). Thus the assigned
\[
 S=-\langle Ku_1,v\rangle-\langle\theta_{\rm eff}+|x_a|,v\rangle-V
\]
has \(|S-H|\ll_\eta 1+T^{1/4}/G\). This step accounts for the timed occupation once. [R274 (2)–(5), (12)–(14)](gpt-signed-real-mark-warm-ledger-274.md)

### Prefix identity, common height and the threshold allocation

The cold orbit is centered. With \(Q_-=(P-K)/2,\ u_{+,k}=(f_k+x_k)/2\), its step gives \(\delta_k=Q_cA_k-Q_-u_{+,k}\). Therefore \(Q_cA_k=Q_c\delta_k,\ j^*A_k=\mu_k\), and \((I+K)A_k=2Q_c\delta_k+\mu_kj\). Off the root \(|x_a|-A_a=(x_a)_+\). At the root the receiver is zero. These facts give the exact equality
\[
 e_a=\langle |x_a|+KA_a,v\rangle
     =\langle(x_a)_++2Q_c\delta_a+\mu_a j,v\rangle .
\]
Since the first visit is \(a+1\), \((x_a(i))_+\le|\delta_a(i)|\) on the hinge. The cold map is nonexpansive, \(\|\delta_a\|\le\|\delta_0\|\le1\), and \(\|x_a\|^2\le2a\) gives \(\mu_a\le\|A_a\|\ll T^{1/4}\). The mean pairing costs \(O_\eta(T^{-1/2})\) by the physical \(\ell^1\) bound. Hence \(|e_a|\le3\|\delta_a\|+O_\eta(T^{-1/2})\) uniformly down to the zero receiver.

The two equal copies of \(\min(A_a,u_1)\) cancel before applying \(K\). For \(E=(A_a-u_1)_+\) use the least \(s\ge0\) with \(L_K\|(E-s)_+\|_1\le\eta d/4\), and put \(B=(E-s)_+\). Continuity gives the least level; \(s=0\) if the budget covers \(E\), and the mass constraint is tight for \(s>0\). Since \((z-s)_+\le z^2/(4s)\), \(s\le L_K\|E\|^2/(\eta d)\ll_\eta T^{-1/2}\), including \(E=0\). The signed identity, with the allocation visible, is
\[
 F=(u_1-A_a)_+-\min(E,s)=u_1-A_a+B,\quad
 \Theta=\theta\mathbf1+Ku_2-KB,\quad
 S=-\langle KF,v\rangle-\langle\Theta,v\rangle-V-e_a .
\]
The bound \(\|KB\|_\infty\le\theta/4\) leaves \(\Theta_i\ge\theta/4\). Replacing either signed threshold by its lower bound gives only a sufficient upper estimate. Positive \(F\) is a genuine increase on the terminal middle support, with the soft negative factor at a marked middle site. Capped excess can extend to any coordinate. Its field has the opposite source sign and may increase the score. The common norm on a qualifying prime sequence is undetermined.

### Small changes and the genuine four-shift price

The cold energy identity
\[
 \|x_{k+1}\|^2+\|\delta_k\|^2+2\mu_k^2=\|x_k\|^2+2
\]
bounds \(\sum_{k<a}\mu_k^2\le a\). For the mean \(\bar A\) of the preceding \(q\) rows, \(1\le q\le a\), positivity gives \(\|\bar A\|_1\le\sqrt n\sqrt{a/q}\). Same-map contraction yields \(\|x_a-x_k\|\le\sqrt{2(a-k)}\); the negative-factor map, including the soft mark, and \(C_h(z)=\min(z,h)\) on nonnegative rows are 1-Lipschitz. Comparing \(C_h(A_a)\) to \(C_h(\bar A)\) gives
\[
 \|C_h(A_a)\|\le\sqrt{2q}+(h\sqrt n)^{1/2}(a/q)^{1/4}.
\]
Take \(q\asymp aG^{-4/3}\) at \(h=t_0\), or \(q\asymp a\epsilon^{2/3}\) at \(h=\epsilon/T\) with fixed \(0<\epsilon\le1\), rounding for sufficiently large \(T\). These give \(O(T^{1/4}G^{-2/3})\) and \(O(T^{1/4}\epsilon^{1/3})\). The terminal clipping costs \(O((h\sqrt n)^{1/2})\) since \(\|A_b\|_1=\mu_b\sqrt n\). The pointwise majorant \(C_h(|F|)\le C_h(A_a)+C_h(A_b)\) pays \(|F|\le h\) at the same two prices, even for differences of two larger entries. This uses contraction of \(K\) on the entire signed shallow pairing and spends no debit.

For the arithmetic input, set \(\phi_i(j)=nK_{ij}/\sqrt p\) and \(U_w(j)=\sum_iw_i\phi_i(j)\). The R226 complete moment compares each ordered quartet, with one uniform angle per **distinct** center, to the corresponding product of independent cosines. The two lifts form a Gauss-quotient pair; distinct centers have disjoint pairs. The zero exponent gives the cosine moment. The inherited fixed-degree Katz estimate on the other exponents costs \(O(p^{-1/2})\) per quartet, with \(O(p^{-1})\) from trivial-lift exceptions. Uniformity permits actual orbit-dependent signed weights after expansion. For \(X=\sqrt n Kw\) the normalization gives
\[
 \mathbb E X^4=\frac{p^2}{4n^2}\left(3\|w\|_2^4-\tfrac32\sum_i w_i^4\right)
                 +O(p^{-1/2}\|w\|_1^4).
\]
Indeed \(\mathbb E\cos^2=1/2,\ \mathbb E\cos^4=3/8\), and \(X=\sqrt{p/n}\,U_w\). Also \(\sum|Kw|^4=n^{-1}\mathbb E X^4\), so \(\|Kw\|_4\ll n^{-1/4}(\|w\|_2+p^{-1/8}\|w\|_1)\). This invokes the supplied, reviewed character estimate; it requires no joint independence of donors and receivers. The earlier receiver-concentration and distinct-center tests have different inputs. [R226 moment](gpt-actual-opposite-leakage-226.md) · [R237 counting argument](gpt-middle-band-bilinear-237.md) · [R237 review](gpt-independent-audit-237.md) · [Four-shift normalization](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md)

Let \(R=2^k\theta,\ k\ge0,\ w_R=v\mathbf1_{R\le r_i<2R},\ h_R=\max(h_0,M^2T^{-3/2}/R^2)\). Split \(F\) into \(|F|\le h_0,\ h_0<|F|\le h_R,\ |F|>h_R\); call the last two rows \(F_R,f_R\). At \(h_R=h_0\) the middle row is empty. For \(f=F\mathbf1_{|F|>h}\), \(\sum|f|^{4/3}\le h^{-2/3}\|F\|_2^2\). Since \(\|F\|_2\ll T^{1/4}\), self-adjointness and Hölder give
\[
 |\langle Kf_R,w_R\rangle|\ll h_R^{-1/2}
      \big(T^{-3/8}\|w_R\|_2+T^{-3/4}\|w_R\|_1\big).
\]
Here \(p,n\asymp T^3\). For \(h_R>h_0\) the reciprocals increase by four across successive dyadic scales up to \(1/h_0\), so their sum is at most \(4/(3h_0)\), also for skipped empty blocks. Cauchy–Schwarz uses \(\sum\|w_R\|_2^2\le1\). At the floor, form a single row with each disjoint block multiplied by the sign of its shared-tail pairing. Its norm is at most one and its \(\ell^1\) norm is the sum of the block norms. In both ranges \(T^{-3/4}h_R^{-1/2}\le R/M\), giving a total second term \(\ll M^{-1}\sum_i r_iv_i\). Thus
\[
 \sum_R|\langle Kf_R,w_R\rangle|\ll T^{-3/8}h_0^{-1/2}+T^{1/4}/M .
\]
This covers the whole strict tail on each block, or either source sign separately. Absolute values are taken after spatial summation on the block. The argument supplies no estimate of the analogous sum with \(|K_{ij}|\) inside it. The endpoint \(r_i=2R\) belongs to the next block, and \(|F|=h_R>h_0\) stays in the retained pairing.

### Residual and quantitative equivalence

The remaining signed score and its exact reconstruction are
\[
 D(M,h_0)=-\sum_R\langle KF_R,w_R\rangle-\langle\Theta,v\rangle-V,\qquad
 S-D=-\langle K(F\mathbf1_{|F|\le h_0}),v\rangle-\sum_R\langle Kf_R,w_R\rangle-e_a.
\]
Every retained pair obeys \(r_i^2|F(j)|<4M^2T^{-3/2}\). With \(M=G,\ h_0=t_0\), the high price is \(O(T^{1/8}G+T^{1/4}/G)\). Together the errors are \(O_\eta(1+T^{1/4}G^{-2/3}+T^{1/8}G)=o(T^{1/4})\). Taking \(M=G^{2/3}\) also attains this bound. On the union \(w\) of floor blocks the retained forcing is empty. The exact hinge pairing there is \(\langle g,w\rangle\), and the warm replacement loses only a nonnegative sitewise subsum bounded by the original loss. All other errors use \(\|w\|\le1,\ w\le v\) or the same block estimate. This proves
\[
 0\le\langle g,w\rangle+\langle\Theta,w\rangle+V(w)
 \ll_\eta 1+T^{1/4}G^{-2/3}+T^{1/8}G
\]
at \((G,t_0)\). It covers the matching debit on those sites even when \(H\) is small. The displayed \(D\) retains all original charges on \(v\).

For fixed \(M\ge1,\ h_0=M^{-3}/T\), only the **change** cutoff varies. The small-change price divided by \(T^{1/4}\) is \(O(M^{-1})\); the two high terms divided by \(T^{1/4}\) are \(O(M^{3/2}T^{-1/8}+M^{-1})\). Taking the prime limsup first gives \(\limsup_p T^{-1/4}|S-D|\ll_\eta M^{-1}\), with the fixed critical constants understood. Nonempty retained bands require \(r_i<2M^{5/2}T^{-1/4}\). A failure \(H\ge cT^{1/4}\) would force \(\|F\|_2\gtrsim_c T^{1/4}\) by contraction, \(\Theta\ge0\) and \(V\ge0\). For every sufficiently large fixed \(M=M(c)\) or larger, the retained forcing would have to exceed \(\langle\Theta,v\rangle+V\) by at least \(cT^{1/4}/2\) eventually on that subsequence. No lower bound on the middle-band energy alone establishes that signed inequality.

### Real-shift comparison at its original shift

Let \(N\) be the actual terminal minus bulk including bulk ties, excluding the mark. With zero extension, write \(A=P_N|_{\operatorname{ran}Q_c}\), \(C_c=AA^*\), \(\xi=Q_ce_0,\ q=A\xi,\ R_\lambda=(C_c+\lambda I_N)^{-1}\), \(n_N=P_NA_b,\ c_-=A_b(0)>0\). The receiver is \((v_N,0)\) on the augmented mask. Applying the restricted cold identity \(C_cn_N+c_-q=AQ_c\delta_b\) to \(R_\lambda v_N\) gives R273 (9) and R274 (5) in the same units:
\[
 H=\lambda\langle n_N,R_\lambda v_N\rangle
     -c_-q^*R_\lambda v_N-D_v
     +\langle Q_c\delta_b,A^*R_\lambda v_N\rangle .
\]
For \(a_\lambda=q^*R_\lambda v_N,\ b_\lambda=\lambda v_N^*R_\lambda v_N\), the last term costs at most \(\|\delta_b\|\min\{1/(2\sqrt\lambda),\sqrt{b_\lambda/\lambda}\}\), hence \(O(T^{1/4}/G)\) at \(\lambda=G^2/T\). With \(s_\lambda=\lambda(1+\langle\xi,(A^*A+\lambda I)^{-1}\xi\rangle)\) and \(\beta_\lambda=\sqrt{\lambda/s_\lambda}\,a_\lambda\), augmented mass is \(b_\lambda+\beta_\lambda^2\). The score retains \(-c_-\sqrt{s_\lambda/\lambda}\,\beta_\lambda\). In particular, the ordinary row keeps the zero atom, which the marked row annihilates. R274's paid spectral tails leave the ordinary interval \([0,G^3/T)\) and the marked interval \((G/T,G^2/\sqrt T)\), with their excluded endpoints assigned to the paid tails. No spatial deletion removes a standalone part of either row.

At the separate shift \(\lambda_0=1/T\) the estimate is \(T^{-1/4}|H+c_-a_{\lambda_0}+D_v|\ll\sqrt{b_{\lambda_0}}\). A mark-only comparison follows on the sufficient branch \(b_{\lambda_0}\to0\). The optional bound base-shift draft contributes no step to R275 (2)–(10); its extra spectral cuts and warm-difference estimate are unnecessary for this audit's conclusion. Its \(W\)-payment overlaps R274 (9). [R273 (7)–(10)](gpt-augmented-negative-receiver-273.md) · [Bound supplementary note](../coordination/drafts/round-274-base-mark-intermediate-band.md)

### The R272 (11) ledger and its Schur term

On \(j^\perp\) put \(M_b(i)\) equal to the actual terminal bulk sign, minus at ties, and \(M_b(0)=x_b(0)/f_b(0)\). Use \(S_b=PM_bP,\ C=KS_b,\ A'=(I+C)/2,\ D_2=(I-C)^2,\ S_i=D_2D_2^*,\ S_o=D_2^*D_2\). With \(\Lambda=(K-S_b)(K+jj^*)(K-S_b)\), \(L_t=t^2(\Lambda^2+t^2I)^{-1}\). The exact scales are \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\) and outgoing \(\rho_0=T^{-3}G^{-4}\). Use \(w=Pv,\ w'=(I-L_\rho)w,\ v_o=L_\tau w',\ P_r=\mathbf1_{[0,r^2]}(S_o),\ t_r=(I-P_r)w'\). The input \(u_i=KL_\tau K\delta_{3T}\) has its low projection \(x_L\) through singular radius \(\sigma=T^{-3/4}\sqrt G\) and its high projection \(x_H\) onto the R273 (1) filtered exceptional range \(\operatorname{ran}(S_i^{-2}\mathbf1_{(\sigma^2,\infty)}(S_i)[S_i^2-D_2^2(D_2^*)^2])\). The two projections are applied after smoothing. The original \(B_c\) sums \(2^{-T}\binom Tk C^k\) over \(0\le k\le T,\ |k-T/2|\le\sqrt{T\log T}\).

With \(Y=\delta_b-(A')^T\delta_{3T}\) (time power), \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle,\ Z=D_v+\langle x_l,v\rangle\), and \(E_v,E_r\) the pairings of \(x_b-x_l-m\delta_b\) with \(v,t_r\), the transferred score is
\[
 \mathcal B_r=-m\langle B_c(x_L+x_H),P_r v_o\rangle
       +\mathcal S_{270}+Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle .
\]
In particular a negative \(E_v\) raises the score. \(Y_s-Y_r\) tests the complementary receiver \(w'-t_r\); drift uses \(w-t_r\). The norm premise is \(m\|Y\|=o(T^{1/4})\). The smooth scalar alternative pays its matching signed stream on \(w'\). Keep all unpaid marked and bulk increments with powers \((A')^{b-1-k}\), including exponent zero, and retain the restoring prefix. For the first rectangle the inherited signed adjoint prefix and other adjoint payments still apply, with vanishing honest affine defect and \(O(1+G^2)\) static Abel comparison. Donors elsewhere may switch. In the R273 (2) alternative, the annular term is \(-m\langle B_c x_d,y\rangle+m\langle U_{\rm bdry}x_0,y\rangle\) at \(y=P_rv_o,\ h_d=T^{-3/4}G^{1/3}\), up to \(O(T^{1/4}G^{-1/4})\). It retains the deep low donor \(x_d\), both signed pairs of boundary columns, and \(x_0=S_o^{-1}K(x_L-x_d+x_H)\) on the strict high band. Re-projecting that inverse would change the comparison.

For clarity, the Schur score transferred here starts from \(m\mu_b\langle PM_bj,L_\rho w\rangle\). In its binary baseline use \(Q=K+jj^*,\ D_{\rm bin}\) with plus at the mark, \(L_0=Q-D_{\rm bin}\), \(R_0=(L_0QL_0-i\rho I)^{-1}\). With \(y_0=PD_{\rm bin}j,\ q_e=Pe_0,\ V_s=[j,y_0,q_e,L_0Qy_0,L_0Qq_e]\), put \(\mathscr H=\Im(V_s^{\mathsf T}R_0V_s),\ U=\sqrt\rho\,R_0V_s\mathscr H^{-1/2}\) using the original support inverse. For \(N_s=\{i\in N:r_i\ge G\theta\}\) here \(r_i=-x_b(i)\) on the whole \(N\). Let \(C_N=P_N(Q_c+jj^*)P_N\), \(k=-\tfrac12 C_N^{-1}\mathbf1_{(T^{-3/2}G^{-2},1]}(C_N)(P_N-P_{N_s})j\), with zero extension. The small real left input is \(x_{\rm Gram}=\mathbf1_{(0,T^{-1/2})}(\mathscr H)\sqrt\rho\,\mathscr H^{-1/2}V_s^{\mathsf T}k\) **before** \(D_g=\mathbf1_{(0,T^{3/2}G^2]}(\mathscr H)\) and the original active projection \(J_g\) (called \(J\) in the Schur source). The original right input is \(J_gD_gU^{\mathsf T}v\).

On \(E=\operatorname{ran}(J_gD_g),\ D'=\operatorname{ran}J_g\ominus E\), write \(A_E=B_{EE}+iI,\ W_E=B_{ED'}\) for the original normalized Schur matrix \(B\). Its full complementary inverse is
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2},
\]
where \(H_D=\Im D_{\rm eff},\ K_D=H_D^{-1/2}(\Re D_{\rm eff})H_D^{-1/2}\). Both exterior legs use \(J_D=H_D^{-1/2}W_E^{\mathsf T}A_E^{-1}\). Put \(T_D=J_DJ_gD_g,\ t_\alpha(z)=(T_Dz)^{\mathsf T}\Pi_\alpha T_DU^{\mathsf T}v\), where \(\Pi_\alpha\) is the \(K_D\) atom. Use bilinear complex transposes, \(h'=PM_bj-(1-j^*M_bj)j,\ x_E=J_gD_gU^{\mathsf T}h',\ v_E=J_gD_gU^{\mathsf T}v,\ b_*=T^{3/4}G\). In these units the term kept in the bracket is
\[
\begin{aligned}
 \mathcal S_{270}={}&m\mu_b\sum_{|\alpha|\le\sqrt{b_*}}
          \frac{\Re t_\alpha(x_{\rm Gram})}{1+\alpha^2}
 -m\mu_b\sum_{1/b_*<|\alpha|\le b_*}
          \frac{\alpha\,\Im t_\alpha(U^{\mathsf T}h')}{1+\alpha^2}\\
 &-m\mu_b\Im(x_E^{\mathsf T}A_E^{-1}v_E)
 +m\mu_b(1-j^*M_bj)\langle j,v\rangle
 +m\mu_b\rho\,\Im(h'^{\mathsf T}R_0v).
\end{aligned}
\]
This preserves the two linear marked couplings, the marked quadratic, unit real weight at zero, signed phase, compressed diagonal, explicit recentering and signed baseline. Neither the soft real solve nor the physical height cuts act on this mean. The separate centered complex alternative at \(t=\rho/4\) requires its own \(sTG\to\infty\) with \(s=|1+j_N^*(C_c-itI)^{-1}j_N|^{-1}\).

On the stated transfer class R272 (11) yields \(\mathcal B_r=H+O(T^{1/4}G^{-1/4}+T^{-5/4})\). Adding the physical errors through \(H\) gives the same normalized decision for \(\mathcal B_r,S,D(G,t_0)\), or for \(D\) after the stated iterated limits. The ledger still contains \(-Z\); repeating any prefix, threshold or warm debit in it would count the same units twice. The spatial four-shift argument yields no standalone Schur, activity, drift or marked-row payment. [R272 (11)](gpt-signed-annulus-defect-pairing-272.md) · [Schur mean (1)](gpt-schur-terminal-activation-271.md) · [R273 (1), (2), (9)](gpt-augmented-negative-receiver-273.md)

## Receipts, dependence and ranked next test

**Finite evidence.** The frozen R275 checker reconstructs the genuine zero starts with 1024-bit Acb transforms. It uses midpoint values to propose a cap set, then outward comparisons to certify membership and the mass equation. It independently evaluates both orientations of the high pairing inside that checker. Its equality discrepancies enclose zero and have absolute size below \(10^{-50}\); stored decimal intervals are rounded outward from the internally narrower values. I reproduced its six rows byte for byte and cross-checked every reported scalar by a separate direct-cosine, full-coordinate calculation. The latter is binary64. A separate 512-bit outward cosine-sum calculation also verifies the sign-sensitive \(p=181\) row without importing either study checker.

| \(p\) | \(\eta\) | Hinge sites | \(D(G,t_0)\) | Original \(S\) | Deleted signed score at \(M=1/2,\ h_0=t_0\) |
|---:|---:|---:|---:|---:|---:|
| 53 | 119/1000 | 2 | .215114 | .270270 | .405654 |
| 97 | 1/200 | 2 | .274871 | .220280 | .073098 |
| 181 | 119/1000 | 2 | .043350 | −.007353 | .356206 |
| 389 | 1/200 | 18 | .365237 | .285219 | 0 |
| 2069 | 1/200 | 66 | .334562 | .235979 | 0 |
| 53 | 1 | 0 | 0 | 0 | 0 |

At 181, gain minus threshold and \(V\) is below \(-.0333\); the excess contributes \(+.0766911\). At 2069 the two retained warm positives at time 4, sites 166 and 868, give \(V\) around \(4.379640047729907\times10^{-5}\). The common norms on the five nonempty rows range from 1.1378 to 1.4997. All five have empty deep terminal donors and zero deleted high field at \(M=G\). The last row exercises the sole deep soft root and the empty-receiver convention. The half-parameter test exercises the strict tail at finite parameters; (10) uses a different lower cutoff and an iterated limit.

I reran R265–273's nine archived numerical outputs, the bound six-row centered-atom script, both R274 modes (nine binary64 diagnostics and five outward rows), the R275 interval checker, and the study's frozen Pandoc parse in the isolate. The numerical suite comprises 13 processes. Twelve matched saved research outputs and the atom script matched its bound scratch output. These replays reuse the original code and helpers. R274's projected high debit can be negative; its binary64 mark-only diagnostics and the finite warm events do not establish cofinal activity or signed failure. R273's positive-contraction unit atoms at \(G/T,G^3/T,2G^2/T\) obstruct converses among fixed-scale, moving-cut, field-first and same-shift sufficient tests. They do not produce primes. The prime fourth-moment proof uses the R226–237 character comparison independently of these controls. [R275 intervals](paley-275-signed-middle-height-pairing-interval.jsonl) · [R274 interval controls](paley-274-signed-real-mark-warm-ledger-interval.jsonl) · [R274 diagnostics](paley-274-signed-real-mark-warm-ledger-prime.jsonl)

**Execution and independence.** The study report SHA-256 is **9744cb777a349238bf027660d89dc7ce3a5cd3aaf5433c5a9d0c559e725ebdab**. The checker is **ecd75933566814ccc64daa3d099401d9c6893699b7725239f1d8f9da0e631428** and its interval output is **9aff6760da9f1db5e453b7f04519b0bd8879b52a854bd2b3ba8adb739b97c34b**. All three match the investigator's recorded final message. The frozen pre-archive inflight manifest is **8f8cbf90f3a0acdf887e426e1ce70b85881925d3610cc0d8d6888f53fc3092bb**. The frozen blind answer is **3751cca0399e2dbeeddb5cc5266a8ec9758c7dedf4611b709ba06b99c86c13a7**.

| Stage | Request UTC, 2026-11-29 | CLI thread observed | Rollout task start | Rollout task complete |
|---|---|---|---|---|
| Study | 16:44:39.826379 | 16:44:39.984831 | 16:44:41.425 | 16:58:53.257 |
| Blind assessment | 16:59:28.932868 | 16:59:29.037655 | 16:59:30.367 | 17:00:30.522 |
| Detailed resume | 17:01:07.350952 | 17:01:07.565888 | 17:01:08.840 | Outside this running turn's receipt |

The study thread **01a22831-c454-74b0-a704-105daf1370dc** and independent review thread **01a2283f-556a-7461-becb-aec195954905** differ from each other and the coordinator. The CLI launch events, rollout session IDs, task boundaries, delivered prompts and final texts agree. Study completion precedes blind start by 37.110 seconds. Blind completion precedes resume start by 38.318 seconds. Both completed stages exited zero. The blind prompt contains the bound R275 report and the designated mathematical excerpt of the R274 audit. Its turn has one assistant answer and zero tool-call or tool-result items in the rollout and CLI evidence. The CLI's startup error items are outside its mathematical work. The detailed audit resumed the same review thread in turn **01a22840-db5f-72f1-9829-228cd4bc4cb5**. Its own turn context records **gpt-6.2-astra, high**. The two reports alone could not establish any launch time. [Frozen blind answer](../coordination/drafts/round-275-blind-assessment.md) · [Bound manifest](../coordination/round-275-inflight.json)

The provenance check binds all 175 copied math inputs, including the pre-archive manifest, the mission, brief, coordinator, and the 15 named research and supplementary references. During this audit the live blind stage equalled the frozen stage, without an archive reference. The executable check below permits only addition of the named archived-report field and verifies both its exact file bytes and its SHA-256 against the frozen blind answer if present. The before snapshot at 16:44:19.991741 UTC predates the study request. It selects one call; its prose identifies **cand:delayed-window-negative-tail**, while the structured per-call candidate list is empty. No sibling is recorded. The optional draft is an input to the same comparison. Timing and overlap for other unassessed alternatives remain unknown. [Before snapshot](../coordination/shared-obligations/round-275-before.json) · [Dependency assessment](../coordination/drafts/round-275-dependency-assessment.json)

**Rank 1 — test both signed sources against the matching full debit.** On the original class and with all underlying physical cutoffs fixed as above, decide whether
\[
 \limsup_{M\to\infty}\ \limsup_{p\to\infty}
 T^{-1/4}\big[D(M,M^{-3}/T)\big]_+=0 .
\]
The positive-part map is 1-Lipschitz, so the inner normalized limsup differs from that of \([S]_+\) by at most \(C_\eta/M\). This identifies the decision even without monotonicity in \(M\). A uniform payment settles the assigned critical first tail. A refutation needs a qualifying genuine-prime sequence with positive normalized limsup of the **net** gain and capped-excess forcing after subtracting \(\langle\theta\mathbf1+Ku_2-KB,v\rangle+V\), persisting at sufficiently large fixed \(M\). The open comparison is on those surviving depth-dependent bands.

### Executable audit checks

From the isolate, run the following command with the repository virtual environment. It checks strict UTF-8, balanced math and Pandoc's math nodes, then executes each Python block in its own process. Each Python block also runs on its own with the same interpreter, working directory and single-thread BLAS settings. The replay environment used Python 3.12.11, python-flint 0.9.0, NumPy 2.3.5 and SciPy 1.16.3.

~~~sh
/Users/lyuyuwei/Paley/.venv/bin/python -I -B - <<'PY'
from pathlib import Path
import collections, json, os, re, subprocess, sys
path = Path('audit-275.md')
raw = path.read_bytes()
body = raw.decode('utf-8', errors='strict')
assert body.encode('utf-8')==raw and raw.endswith(b'\n')
assert all(b>=32 or b in (9,10) for b in raw)
fences = re.compile(r'^~~~(python|sh)\n(.*?)^~~~$', re.M|re.S)
parts = fences.findall(body)
assert [lang for lang,_ in parts] == ['sh','python','python','python','python']
prose = fences.sub('',body)
count = collections.Counter()
stack = []
for token in re.findall(r'\\[()\[\]]',prose):
    if token in (r'\(',r'\['):
        assert not stack
        stack.append(token)
        count[token] += 1
    else:
        assert stack.pop()=={r'\)':r'\(',r'\]':r'\['}[token]
assert not stack
ast = json.loads(subprocess.check_output(['pandoc','-f',
    'markdown+tex_math_single_backslash+tex_math_dollars','-t','json',str(path)]))
def nodes(x):
    if isinstance(x,dict):
        if x.get('t')=='Math': yield x['c'][0]['t']
        for value in x.values(): yield from nodes(value)
    elif isinstance(x,list):
        for value in x: yield from nodes(value)
actual = collections.Counter(nodes(ast))
assert actual == {'InlineMath':count[r'\('], 'DisplayMath':count[r'\[']}
print('Verified math nodes',dict(actual),flush=True)
env = dict(os.environ, OPENBLAS_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1')
for lang,code in parts:
    if lang=='python':
        subprocess.run([sys.executable,'-I','-B','-'], input=code.encode(),env=env,check=True)
PY
~~~

#### 1. Bound bytes, chronology, permitted archive addition and turn model

~~~python
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json, re

here = Path.cwd()
repo = Path('/Users/lyuyuwei/Paley')
name = Path('coordination/round-275-inflight.json')
read = lambda p: json.loads(Path(p).read_bytes())
def bound(ref, base=here):
    raw = (base/ref['path']).read_bytes()
    assert sha256(raw).hexdigest() == ref['sha256'], ref['path']
    return raw
frozen, live = read(name), read(repo/name)
assert sha256(name.read_bytes()).hexdigest() == '8f8cbf90f3a0acdf887e426e1ce70b85881925d3610cc0d8d6888f53fc3092bb'
lane, = frozen['lanes']
assert live['lanes'] == [lane]
review = frozen['independent_review']
blind = review['blind_stage']
current = dict(live['independent_review']['blind_stage'])
archive = current.pop('archived_report', None)
assert current == blind and 'archived_report' not in blind
prefix = bound(blind['frozen_prefix'])
assert Path('blind-assessment.md').read_bytes() == prefix
if 'archived_report' in live['independent_review']['blind_stage']:
    assert archive['path'] == 'coordination/drafts/round-275-blind-assessment.md'
    assert archive['sha256'] == blind['frozen_prefix']['sha256']
    assert bound(archive, repo) == prefix
assert live['independent_review']['codex_thread_id']==review['codex_thread_id']
assert len(live['independent_review']['math_inputs'])==175
for ref in live['independent_review']['math_inputs']:
    bound(ref)
for key in ('coordinator','accepted_checkpoint','preserved_hold',
            'shared_obligations_before','pre_dispatch_dependency_assessment'):
    bound(frozen[key])
snapshot = json.loads(bound(frozen['shared_obligations_before']))
ts = lambda s: datetime.fromisoformat(s).timestamp()
assert snapshot['call_ids'] == [lane['call_id']]
assert ts(snapshot['captured_at_utc']) < lane['requested_utc_epoch']
for ref in frozen['supplements']:
    bound(ref)
for n, files in [(226, ['actual-opposite-leakage-226','independent-audit-226']),
                 (237, ['middle-band-bilinear-237','independent-audit-237',
                        'actual-opposite-leakage-226'])]:
    refs = read(f'research/round-{n}-acceptance.json')['proof_and_code_sha256']
    for stem in files:
        path = f'research/gpt-{stem}.md'
        bound({'path':path, 'sha256':refs[path]})
study_prompt = bound(lane['prompt'])
for ref in (lane['mission'], lane['brief']):
    raw = bound(ref)
    assert raw.strip() in study_prompt
    for path, digest in re.findall(rb'^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$',raw,re.M):
        bound({'path':path.decode(), 'sha256':digest.decode()})
report = bound(lane['report']).decode()
assert lane['report']['sha256'] == '9744cb777a349238bf027660d89dc7ce3a5cd3aaf5433c5a9d0c559e725ebdab'
baseline = Path('research/gpt-independent-audit-274.md').read_text().split(
    '\n## Original class and real signed solve',1)[1].split(
    '\n## Receipts, dependence and ranked next test',1)[0]
def excerpt(s):
    return '\n'.join(line for line in s.splitlines() if not line.lower().startswith(
        ('author:', 'thread:', 'coordinator:', 'agent research assessment')))
blind_prompt = bound(blind['prompt']).decode()
assert blind_prompt.split('--- New study ---\n\n',1)[1] == (
    excerpt(report)+'\n\n--- Mathematical baseline ---\n\n'+excerpt(baseline)+'\n')
ids = [lane['codex_thread_id'], review['codex_thread_id']]
assert len(set(ids + [frozen['coordinator_chat']])) == 3
def events(path):
    return [json.loads(line) for line in Path(path).read_bytes().splitlines() if line.strip()]
def tagged(r, kind):
    return r['type']=='event_msg' and r['payload'].get('type') == kind
def texts(rows, role):
    return [c['text'] for r in rows if r['type']=='response_item'
            and r['payload'].get('role')==role for c in r['payload'].get('content',[])
            if 'text' in c]
for i, (label, stage) in enumerate([('study',lane),('blind',blind)]):
    bound(stage['final_events' if i==0 else 'events'])
    cli = events(stage['events_local'])
    assert [e['thread_id'] for e in cli if e['type']=='thread.started'] == [ids[i]]
    assert cli[-1]['type']=='turn.completed' and Path('../'+label+'.exit').read_text().strip()=='0'
    log = events(stage['rollout_local'])
    assert log[0]['type']=='session_meta' and log[0]['payload']['id']==ids[i]
    start = next(k for k,r in enumerate(log) if tagged(r,'task_started'))
    turn = log[start]['payload']['turn_id']
    end = next(k for k,r in enumerate(log[start:],start) if tagged(r,'task_complete')
               and r['payload']['turn_id']==turn)
    span = log[start:end+1]
    assert bound(stage['prompt']).decode() in texts(span,'user')
    a,b = span[0]['timestamp'],span[-1]['timestamp']
    assert (a,b)==((stage['actual_started_utc'],stage['actual_completed_utc']) if i==0
                   else (stage['started_utc'],stage['completed_utc']))
    assert stage['requested_utc_epoch'] <= stage['thread_started_observed_utc_epoch'] < ts(a) < ts(b)
    msgs = [e['item']['text'] for e in cli if e['type']=='item.completed'
            and e['item']['type']=='agent_message']
    assert msgs[-1] == span[-1]['payload']['last_agent_message']
    ctx, = [r['payload'] for r in span if r['type']=='turn_context' and r['payload']['turn_id']==turn]
    print(label,ids[i],a,b,ctx['model'],ctx['effort'])
    if i==0:
        for ref in [lane['report'], *lane['output_artifacts']]:
            bound(ref)
            assert ref['sha256'] in msgs[-1]
    else:
        assert all(e['item']['type'] in {'agent_message','reasoning','error'}
                   for e in cli if e['type'].startswith('item.'))
        assert {r['payload']['type'] for r in span if r['type']=='response_item'} <= {
            'additional_tools','reasoning','message'}
        assert len(msgs)==1 and (msgs[0].rstrip()+'\n').encode()==prefix
assert ts(lane['actual_completed_utc']) < blind['requested_utc_epoch']
resume = '01a22840-db5f-72f1-9829-228cd4bc4cb5'
ctx, = [r for r in log if r['type']=='turn_context' and r['payload']['turn_id']==resume]
start, = [r for r in log if tagged(r,'task_started') and r['payload']['turn_id']==resume]
assert ts(blind['completed_utc']) < ts(start['timestamp']) <= ts(ctx['timestamp'])
assert ctx['payload']['model']=='gpt-6.2-astra' and ctx['payload']['effort']=='high'
assert Path(ctx['payload']['cwd']).resolve()==here
math_stage = live['independent_review']['math_stage']
assert bound(math_stage['prompt']).decode().strip() in [t.strip() for t in texts(log[end+1:],'user')]
assert [e['thread_id'] for e in events(math_stage['events_local']) if e['type']=='thread.started']==[ids[1]]
assert math_stage['requested_utc_epoch'] <= math_stage['thread_started_observed_utc_epoch'] < ts(start['timestamp'])
if 'worker_report' in math_stage:
    assert bound(math_stage['worker_report'],repo)==Path('audit-275.md').read_bytes()
    bound(math_stage['report'],repo)
print('resume',resume,start['timestamp'],ctx['payload']['model'],ctx['payload']['effort'])
~~~

#### 2. Byte-for-byte replay of the frozen numerical and format outputs

~~~python
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json, os, subprocess

root = Path.cwd()
py = Path('/Users/lyuyuwei/Paley/.venv/bin/python')
env = dict(os.environ, OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1',
           PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=str(root/'python'))
receipt_bytes = Path('../coordinator-study-replays.json').read_bytes()
assert sha256(receipt_bytes).hexdigest() == 'b657ac589e81a1e35563b9f1e5939c63120d71458749c318a48276b6b5c7918d'
receipts = json.loads(receipt_bytes)
expected_names = {f'inherited-{n}' for n in range(265, 274)} | {
    'inherited-274-prime', 'inherited-274-interval', 'interval', 'bound-draft-atoms'}
jobs = [r for r in receipts if r['name'] in expected_names]
assert {r['name'] for r in jobs} == expected_names and len(jobs) == 13
def replay(row):
    command, = row['commands']
    assert row['exit_code']==0
    assert command[:2] == ['.venv/bin/python', '-B']
    out = subprocess.check_output([str(py), '-B', *command[2:]], env=env, cwd=root)
    ref = row['output']
    assert out == Path(ref['path']).read_bytes()
    assert sha256(out).hexdigest() == ref['sha256']
    if 'frozen_reference' in row:
        ref = row['frozen_reference']
        assert out == Path(ref['path']).read_bytes() and sha256(out).hexdigest() == ref['sha256']
    else:
        assert row['name'] == 'bound-draft-atoms'
    return row['name'], len(out.splitlines()), sha256(out).hexdigest()
with ThreadPoolExecutor(max_workers=2) as pool:
    for result in pool.map(replay, jobs):
        print(*result)
format_job, = [r for r in receipts if r['name']=='pandoc']
command, = format_job['commands']
assert command[0]=='pandoc'
ast = subprocess.check_output(command, cwd=root)
ref = format_job['output']
assert ast == Path(ref['path']).read_bytes() and sha256(ast).hexdigest()==ref['sha256']
assert json.loads(ast)['blocks'] and b'"Math"' in ast
print('R275 study Pandoc AST',sha256(ast).hexdigest())
~~~

#### 3. Independent binary64 reconstruction of all six controls

This block forms the real convolution matrix directly and solves the ordinary shifted system at both shifts. Its active-set bisection, per-site partition and approximate comparisons serve as numerical cross-checks.

~~~python
from pathlib import Path
import json, math, numpy as np
from flint import arb

def same(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=3e-10)
def calc(row):
    p, T = row['p'], row['T']
    n, a, b = (p-1)//2, math.isqrt(T), 4*T
    numerator, denominator = map(int, row['eta'].split('/'))
    eta = numerator/denominator
    G = math.log(2+T)
    j = np.full(n,1/math.sqrt(n))
    gen = next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    symbol = np.array([{0:0,1:1,p-1:-1}[pow(1-pow(gen,2*k,p),n,p)] for k in range(n)])
    ix = np.arange(n)
    col = np.cos(2*np.pi*np.outer(ix,ix)/n) @ symbol / n
    K = col[(ix[:,None]-ix)%n]
    P = np.eye(n)-np.outer(j,j)
    Q = (P+K)/2
    same(K@col, P[:,0])
    floor = np.zeros(n)
    floor[0] = 1
    warm = np.full(n,1/(n*T))
    warm[0] = 1
    def orbit(floors):
        history = [np.zeros(n)]
        for k in range(b+1):
            y = history[-1]
            history.append((y+K@np.sqrt(y*y+4*floors))/2)
        return np.array(history)
    x,z = orbit(floor),orbit(warm)
    indices = range(a+1,b)
    occ = ((z[a+1:b]+np.sqrt(z[a+1:b]**2+4*warm))/2).sum(axis=0)
    theta = eta*(b-a)/math.sqrt(n)
    gap = np.maximum(0,-x[b]-abs(x[a])-occ-theta)
    gap[0] = 0
    H = np.linalg.norm(gap)
    v = gap/H if H else gap.copy()
    r = -x[b]
    mask = v>0
    assert mask.sum()==row['hinge_sites'] and np.all(x[a+1:b,mask]<=0)
    L,J = int(math.sqrt(T)/G),max(1,int(math.sqrt(T)/G**3))
    V = 0.
    events = []
    for k in indices:
        if k<b-L:
            keep = mask & (abs(x[k])<G**2*r/math.sqrt(T)) & (abs(x[k:k+J]).mean(axis=0)<r/G)
            hits = np.flatnonzero(keep & (z[k]>0))
            events.extend((k,int(i)) for i in hits)
            V += v[hits]@z[k,hits]
    if p==2069:
        assert events==[(4,166),(4,868)]
    A = (np.sqrt(x*x+4*floor)-x)/2
    flat = math.sqrt(n)*max(abs(col))
    t0 = 1/(T*G**2)
    t1 = max(t0,2*flat*(A[b]@A[b])/(eta*(b-a)))
    middle = A[b]*((A[b]>t0)&(A[b]<=t1))
    deep = A[b]*(A[b]>t1)
    assert np.count_nonzero(deep)==row['deep_donors'] and bool(deep[0])==row['deep_root']
    eff = theta+K@deep
    E = np.maximum(A[a]-middle,0)
    lo, hi = 0.,max(E)
    for _ in range(80):
        mid = (lo+hi)/2
        if flat*np.maximum(E-mid,0).sum()>eta*(b-a)/4:
            lo = mid
        else:
            hi = mid
    B = np.maximum(E-hi,0)
    F = middle-A[a]+B
    same(F,np.maximum(middle-A[a],0)-np.minimum(E,hi))
    net = eff-K@B
    assert np.min(net)>=theta/4-1e-11
    err = v@(abs(x[a])+K@A[a])
    same(err,v@(np.maximum(x[a],0)+2*Q@(x[a+1]-x[a])+(j@A[a])*j))
    S = -v@(K@middle+eff+abs(x[a]))-V
    tiny = -v@K@(F*(abs(F)<=t0))
    def bands(M):
        gain=excess=tail=0.
        for i in np.flatnonzero(mask):
            R=theta*2**math.floor(math.log2(r[i]/theta))
            assert R<=r[i]<2*R
            cut = max(t0,M*M*T**(-1.5)/R**2)
            mid = F*((abs(F)>t0)&(abs(F)<=cut))
            gain -= v[i]*(K[i]@np.maximum(mid,0))
            excess += v[i]*(K[i]@np.maximum(-mid,0))
            tail -= v[i]*(K[i]@(F*(abs(F)>cut)))
        D = gain+excess-v@net-V
        same(S,D+tiny+tail-err)
        return gain,excess,tail,D
    gain,excess,tail,D = bands(G)
    _,_,half,Dhalf = bands(.5)
    observed = dict(H=H,V=V,s=hi,R274_score=S,R275_score=D,
                    common_norm=np.linalg.norm(np.minimum(A[a],middle)),
                    gain=gain,loss=excess,tiny=tiny,high_interaction=tail,
                    prefix_error=err,net_threshold=v@net,prefix_field=v@K@B,
                    half_parameter_high=half,half_parameter_score=Dhalf)
    assert observed.keys()==row['values'].keys()
    for key,value in observed.items():
        same(value,float(arb(row['values'][key]).mid()))
    # Real-shift identity in ordinary, full counting coordinates.
    N = np.flatnonzero((ix!=0)&(x[b]<=0))
    paid = v@(theta+abs(x[a])+occ)
    for lam in (G**2/T,1/T):
        t = np.linalg.solve(Q[np.ix_(N,N)]+lam*np.eye(len(N)),v[N])
        ordinary = lam*(A[b,N]@t)
        marked = -A[b,0]*(Q[N,0]@t)
        endpoint = (Q@(x[b+1]-x[b]))[N]@t
        same(H,ordinary+marked-paid+endpoint)
    print(p,row['eta'],len(events),round(D,9),round(S,9))
path = next(Path('research').glob('paley-275-*-interval.jsonl'))
for line in path.read_bytes().splitlines():
    calc(json.loads(line))
~~~

#### 4. Independent outward sign check on the discriminating finite row

This block uses a direct cosine sum with Arb balls at 512 bits, an independent construction of the prime symbol, and an affine cap equation on a verified active set. Both cold and warm histories are recomputed. For this row every warm height on the hinge is negative, which gives the exact timed debit zero.

~~~python
from pathlib import Path
from math import isqrt
import json
from flint import arb, ctx
ctx.prec = 512
p,n,T,a,b = 181,90,5,2,20
assert (T-1)**3<n<=T**3 and a==isqrt(T)
gen = next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
squares = {k*k%p for k in range(1,p)}
args = [(1-pow(gen,2*k,p))%p for k in range(n)]
symbol = [0 if t==0 else 1 if t in squares else -1 for t in args]
cos = [(2*arb.pi()*k/n).cos() for k in range(n)]
col = [sum(s*cos[(h*k)%n] for k,s in enumerate(symbol))/n for h in range(n)]
def K(y):
    return [sum(col[(i-k)%n]*y[k] for k in range(n)) for i in range(n)]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def path(bulk):
    x = [arb(0)]*n
    rows = []
    for k in range(b+1):
        f = [(t*t+4*(bulk if i else 1)).sqrt() if (bulk or i==0) else abs(t)
             for i,t in enumerate(x)]
        rows.append((x,f))
        x = [(t+s)/2 for t,s in zip(x,K(f))]
    return rows
x,z = path(arb(0)),path(arb(1)/(n*T))
def gt(x,y):
    if x>y: return True
    assert x<=y
    return False
def pos(x):
    return x.max(0)
def negative(k):
    return [(s-t)/2 if i==0 else pos(-t) for i,(t,s) in enumerate(zip(*x[k]))]
early,last = negative(a),negative(b)
G,rootn = arb(T+2).log(),arb(n).sqrt()
theta = arb(119)*(b-a)/(1000*rootn)
t0 = 1/(T*G**2)
flat = max(abs(t).upper() for t in col)*rootn
# Enclose the actual maximum even when multiple column entries can tie.
flat_lo = max(abs(t).lower() for t in col)*rootn
flat = flat.union(flat_lo)
t1 = t0.max(2*flat*dot(last,last)/(theta*rootn))
u = [t if gt(t,t0) and not gt(t,t1) else arb(0) for t in last]
assert all(t<=t1 for t in last)
r = [-t for t in x[b][0]]
gap = [r[i]-abs(x[a][0][i])-theta-sum((z[k][0][i]+z[k][1][i])/2 for k in range(a+1,b))
       for i in range(n)]
support = [i for i in range(1,n) if gt(gap[i],0)]
assert len(support)==2
H = sum(gap[i]**2 for i in support).sqrt()
v = [gap[i]/H if i in support else arb(0) for i in range(n)]
assert all(x[k][0][i]<0 and z[k][0][i]<0 for i in support for k in range(a+1,b))
E = [pos(q-t) for q,t in zip(early,u)]
budget = theta*rootn/(4*flat)
# Bisection selects a candidate index set. The affine mass equation and
# strict interval membership determine the level on that set.
lo, hi = 0., max(float(t.mid()) for t in E)
for _ in range(65):
    m = (lo+hi)/2
    if sum(max(float(t.mid())-m,0) for t in E)>float(budget.mid()): lo=m
    else: hi=m
active = [i for i,t in enumerate(E) if float(t.mid())>hi]
s = (sum(E[i] for i in active)-budget)/len(active)
assert s>0 and all((E[i]>s if i in active else E[i]<s) for i in range(n))
B = [pos(t-s) for t in E]
assert (sum(B)-budget).contains(0)
F = [t-q+v for t,q,v in zip(u,early,B)]
net = [theta-t for t in K(B)]
assert all(t>theta/4 for t in net)
gain=excess=arb(0)
for i in support:
    R=theta
    while gt(r[i],2*R): R=2*R
    assert R<=r[i]<2*R
    cut = t0.max(G**2/(T*arb(T).sqrt()*R**2))
    use = [f if gt(abs(f),t0) and not gt(abs(f),cut) else arb(0) for f in F]
    gain -= v[i]*sum(col[(i-k)%n]*pos(f) for k,f in enumerate(use))
    excess += v[i]*sum(col[(i-k)%n]*pos(-f) for k,f in enumerate(use))
debit = dot(v,net)
D = gain+excess-debit
S = -dot(v,K(u))-theta*sum(v)-dot(v,[abs(t) for t in x[a][0]])
assert gain-debit < arb('-.0333') and D>arb('.0433') and S<arb('-.0073')
row, = [q for q in map(json.loads,next(Path('research').glob('paley-275-*-interval.jsonl'))
                        .read_bytes().splitlines()) if q['p']==181]
for name,value in dict(H=H,gain=gain,loss=excess,s=s,net_threshold=debit,
                       R275_score=D,R274_score=S).items():
    assert value.rad()<arb('1e-90') and arb(row['values'][name]).contains(value)
print('p=181 direct outward cosine sum',D.str(17),S.str(17))
~~~
