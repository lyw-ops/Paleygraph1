# R270 · Smaller real Gram support and the centered constant on the actual hinge

## Verdict

Hold `cand:delayed-window-negative-tail`. This is the sole investigator's assessment. On genuine critical primes, deleting left Gram values at or above \(T^{-1/2}\) costs \(O_\eta(T^{1/4}/G)\) in the original signed comparison. For the centered formula, retaining the full complex marked coefficient \(K_*'\) permits both original marked phase cuts under the weaker mass hypothesis \(s/\sqrt\rho\to\infty\). The constant pairing also admits a smaller upper spectral cutoff. Its exact-zero contribution takes both signs on finite prime masks. The complete bound with the genuine annulus and the growing-energy comparison remain open.

## The original comparison and the real Gram support

Fix \(\eta>0\) along primes \(p\equiv1\bmod4\). Set \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ m=d-1,\ I=\{l,\ldots,b-1\},\ s_t=3T\). Use counting norm, \(j=\mathbf1/\sqrt n,\ P=I-jj^\mathsf T\). The real symmetric \(K\) has Fourier symbol \(\chi_p(1-g_*^{2k})\) for a primitive root \(g_*\), and \(K^2=P\). Both midpoint orbits start at zero, with update \((x+K\phi(x))/2\), \(\phi_i(x)=\sqrt{x_i^2+4w_i}\), and unit root weight. Cold bulk weights are zero, warm bulk weights \(1/(nT)\). Write \(x_t\) for cold, \(z_t\) for warm, \(c_t=(z_t+\phi^w(z_t))/2,\ \delta_t=x_{t+1}-x_t,\ \theta=\eta d/\sqrt n\). Off the mark the hinge is \(g_i=[-x_b(i)-|x_a(i)|-\sum_I c_t(i)-\theta]_+\), with \(g_0=0,\ H=\|g\|,\ v=g/H\) for \(H>0\) and zero otherwise, \(w=Pv\). Put \(f=\phi^0(x_b),\ \mu=j^\mathsf Tf/2\). Take \(E_b=\|x_b\|^2\asymp\sqrt T\), no positive cold visit on the hinge support throughout \(I\), and the inherited norm or matching smooth scalar activity price. Other donors may switch.

The terminal slope \(M\) has bulk signs (minus at ties) and root \(x_b(0)/f(0)\). The binary \(D\) sets the root to plus, and \(N\) is its negative block. Set \(C=KPMP,\ Q=K+jj^\mathsf T,\ \Lambda=(K-PMP)Q(K-PMP),\ L_r=r^2(\Lambda^2+r^2 I)^{-1},\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\). The actual annulus and debits are
\[
\begin{aligned}
u&=\delta_{3T},\quad Y=\delta_b-((I+C)/2)^T u,\quad w'=(I-L_\rho)w,\quad Y_s=-m\langle Y,w'\rangle,\\
\mathcal A_c&=-m\!\sum_{0\le i\le T,\ |i-T/2|\le\sqrt{T\log T}}
2^{-T}\binom Ti\langle C^i K L_\tau K u,L_\tau w'\rangle,\\
Z&=\theta\|v\|_1+\sum_I\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,\quad
E_v=\langle x_b-x_l-m\delta_b,v\rangle .
\end{aligned}
\]
The superscript T on the midpoint map is the time exponent. Put \(h=PMj,\ h'=h-(1-j^\mathsf TMj)j\). The first-tail identity is \(H=\mathcal A_c+\mathcal M+Y_s-Z-E_v+O(T^{1/4}/G+T^{-5/4})\), with physical mean \(\mathcal M=m\mu\langle h,L_\rho w\rangle\). A norm payment is \(m\|Y\|=o(T^{1/4})\). A scalar payment applies to its own stream tested on \(w'\). Retain any unpaid activity there with its sign.

Here is the original R269 excess. Let \(L_0=Q-D,\ R_0=(L_0QL_0-i\rho I)^{-1}\), \(y=PDj,\ q=Pe,\ e=e_0\), \(V=[j,y,q,L_0Qy,L_0Qq]\), \(\mathscr H=\operatorname{Im}(V^\mathsf TR_0V)\), \(U=\sqrt\rho R_0V\mathscr H^{-1/2}\) with zero inverse on the kernel. Keep the original active range projection \(J\), \(D_g=\mathbf1_{(0,T^{3/2}G^2]}(\mathscr H)\), \(E=\operatorname{ran}(JD_g)\) and \(b_*=T^{3/4}G\). The inherited inverse cutoff is \(\mathbf1_{[-b_*,b_*]}(B)\) on the **full** normalized \(B\), at price \(O(m\mu/\sqrt{1+b_*^2})\); extending back to its full inverse inside the exterior calculation has this same bound. The original Gram-tail price is \(O(m\mu/\sqrt{T^{3/2}G^2})\). Both are \(O(T^{1/4}/G)\). The optional fixed-cut price for the single marked quadratic is inherited; here the two marked linear couplings and the full solve are used. For the full real normalized matrix \(B\) of R266 take \(A_E=B_{EE}+iI\), complementary active space \(D'\), \(W_E=B_{ED'}\), \(D_{\rm eff}=B_{D'D'}+iI-W_E^\mathsf TA_E^{-1}W_E\), \(H_D=\operatorname{Im}D_{\rm eff}\). Write \(J_D=H_D^{-1/2}W_E^\mathsf TA_E^{-1}\), \(T_D=J_D JD_g\), and let \(\Pi_\kappa\) project onto eigenvalue \(\kappa\) of \(H_D^{-1/2}\operatorname{Re}D_{\rm eff}H_D^{-1/2}\). The complementary contribution vanishes for empty \(D'\). These are the original maps of the full solve with both linear marked couplings. With \(v_E=JD_gU^\mathsf Tv,\ x_E=JD_gU^\mathsf Th'\), put
\[
 t_\kappa(x)=(T_D x)^\mathsf T\Pi_\kappa T_D U^\mathsf Tv,\qquad
 S_0(x)=m\mu\sum_{|\kappa|\le\sqrt{b_*}}\frac{\operatorname{Re}t_\kappa(x)}{1+\kappa^2},\qquad
 S_\phi=-m\mu\sum_{1/b_*<|\kappa|\le b_*}
 \frac{\kappa\operatorname{Im}t_\kappa(U^\mathsf Th')}{1+\kappa^2}.
\]
The scalar to bound above at \(o(T^{1/4})\), to the inherited subcritical prices, is
\[
 \mathcal L(x)=S_0(x)+S_\phi-m\mu\operatorname{Im}(x_E^\mathsf TA_E^{-1}v_E)
 +m\mu(1-j^\mathsf TMj)\langle j,v\rangle+m\mu\rho\operatorname{Im}(h'^\mathsf TR_0v)
 +\mathcal A_c+Y_s-Z-E_v. \tag{1}
\]
R269 uses \(x=x_0\) below. The zero inverse eigenvalue parameter \(\kappa=0\) has unit real weight.

Write \(Q_c=(P+K)/2,\ Q_+=Q_c+jj^\mathsf T,\ C_N=P_NQ_+P_N\) on \(N\), \(j_N=P_Nj,\ u_e=P_NQ_ce\). Put \(S=\{i\in N:-x_b(i)\ge G\theta\}\), \(j_S=P_Sj\), \(\varepsilon=T^{-3/2}G^{-2}\), \(E_>=\mathbf1_{(\varepsilon,1]}(C_N)\), \(D_\varepsilon=C_N^{-1}E_>\) with zero extension. Then \(z=-2E_>(j_N-j_S)\), \(k=-D_\varepsilon(j_N-j_S)/2\), \(x_0=\sqrt\rho\mathscr H^{-1/2}V^\mathsf Tk\). Zero-extend physical vectors from \(N\). The R268 shortening costs \(O_\eta(T^{1/4}/G)\); the R269 identity \(U^\mathsf Tz-x_0=i\rho U^\mathsf Tk\) costs another \(O_\eta(T^{-1/4}/G)\) after multiplication.

For \(A=P_N|_{\operatorname{ran}Q_+}\), \(AA^*=C_N\), \(Aj=j_N\), \(AQ_ce=u_e\), so \(\|D_\varepsilon^{1/2}A\|\le1\) by singular values. The count \(\|j_S\|\le\sqrt{E_b}/(G\eta d)=O_\eta(\sqrt\varepsilon)\) gives \(\|D_\varepsilon^{1/2}j_S\|=O_\eta(1)\). Thus \(a'=j_N^\mathsf Tk\) and \(b'=u_e^\mathsf Tk\) are \(O_\eta(1)\) by weighted Cauchy–Schwarz, and \(|c'|=|j_N^\mathsf Tz|\le2\). For \(c=j^\mathsf TDj\), the five real columns give
\[
 V^\mathsf Tk=(a',-(1+c)a',-a'/\sqrt n,2(1-c)a'-c',2b')^\mathsf T,
 \qquad \|V^\mathsf Tk\|=O_\eta(1).
\]
For any \(\gamma_0>0\), put \(P_<^{\mathscr H}=\mathbf1_{(0,\gamma_0)}(\mathscr H)\). Functional calculus, \(\|T_D\|\le1\) from \(J_DJ_D^*=I-H_D^{-1}\), and the contraction of the real inverse weights imply
\[
 |\mathcal L(x_0)-\mathcal L(P_<^{\mathscr H}x_0)|
 \le m\mu\sqrt{\rho/\gamma_0}\,\|V^\mathsf Tk\|\,\|v\|
 =O_\eta(1/(G\sqrt{\gamma_0})). \tag{2}
\]
Here the transpose bilinear pairing is bounded in the complex Euclidean norm. Critical \(\mu=O(1)\) follows from \(\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2\) and the inherited late speed \(\|\delta_b\|\ll T^{-1/4}\). At \(\gamma_0=T^{-1/2}\) the multiplied price is \(O_\eta(T^{1/4}/G)\). In fact the smaller \(\gamma_0=T^{-1/2}/G\) costs \(O_\eta(T^{1/4}/\sqrt G)\), and any \(\gamma_0\sqrt T G^2\to\infty\) gives a little-o price. The tested left vector is exactly \(J_D J D_g P_<^{\mathscr H}x_0\); the right stays \(J_D J D_g U^\mathsf Tv\). The full exterior space, inverse, diagonal, phase, binary baseline and explicit constant in (1) keep their original definitions. A smaller exterior space would change the inverse and is not justified by (2).

## Two signed centered receiver terms

On \(N\) put \(A_n=P_N|_{\operatorname{ran}Q_c},\ C_c=A_nA_n^*,\ F_c=A_n^*A_n,\ t=\rho/4,\ R_n=(C_c-itI)^{-1}\). In particular \(C_N=C_c+j_Nj_N^\mathsf T\). Write \(v\) for its restriction in these pairings. Let \(L_c=K-PDP,\ R_c=(L_cQL_c-i\rho I)^{-1},\ a_m=L_cQq,\ \ell=1-M(0)\). Use full boundary scalars
\[
\begin{aligned}
 \alpha^{-1}&=1+j_N^\mathsf TR_nj_N,& p_\omega=\omega/\alpha&=n^{-1/2}-j_N^\mathsf TR_nu_e,\\
 r_B&=j_{N^c}^\mathsf TR_0j_{N^c},& r_N&=j_N^\mathsf TR_0j_N,\qquad D_*=\alpha r_B+r_N,\\
 r&=q^\mathsf TR_cq,& r_a&=a_m^\mathsf TR_ca_m,\qquad k_0=q^\mathsf TQq=-1/n,\\
 A_m&=1+\ell q^\mathsf TR_ca_m,&\Delta&=A_m^2-\ell^2r(r_a-k_0),\\
 \xi_B&=i\bar\omega/\rho,&D_u&=(r_B\omega+r_N\bar\omega)/D_*,\quad D_z=2r_N\xi_B/D_* .
\end{aligned}
\]
Define \(z_u=D_u A_m-D_z\ell(r_a-k_0),\ z_z=D_z A_m-D_u\ell r,\ d_1=-\xi_B/D_*,\ d_2=(p_\omega-\bar\omega)/(2D_*)\). In R269's physical row the direct term is \(-2r_B\beta/D_*\), the correction is \(-\ell(z_u g_1+z_z g_2)/\Delta\), and the entries are \(\beta=\alpha j_N^\mathsf TR_nv/4,\ g_1=d_1\beta,\ g_2=u_e^\mathsf TR_nv/2+d_2\beta\). Multiplying by \(m\mu\rho\) and taking the imaginary part gives **exactly**
\[
\begin{aligned}
 \mathcal M&=\operatorname{Im}\{G_* j_N^\mathsf TR_nv+K_*'u_e^\mathsf TR_nv\},\\
 G_*&=\frac{m\mu\rho\alpha}{4}
 \left[-\frac{2r_B}{D_*}-\frac{\ell}{\Delta}(z_ud_1+z_zd_2)\right],
 &K_*'&=-\frac{m\mu\rho\ell z_z}{2\Delta}. \tag{3}
\end{aligned}
\]
All four resolvents and pivots here use their full shifted spectra. This is a replacement for the *sum* of the five mean sectors in (1), including its recentering constant. The original hinge and the annulus/debit in (1) still enter once each.

### Price at the proposed mass scale and a weaker rate

Let \(s=|\alpha|,\ W=|p_\omega|,\ L=1+W^2,\ X=\sqrt\rho|r|,\ \epsilon_0=\sqrt\rho/s\), \(A_R=\operatorname{Re}A_m\). In this section assume \(s\ge cT^{-3/4}/G\) for fixed \(c>0\), so \(\epsilon_0=O_c(T^{-1/4})\). R269's determinant proof uses the speed, \(\mu=O(1)\), and the actual prime column bound \(\sqrt n\|Ke\|_\infty=O(1)\) to bound \(|x_b(0)|\) and hence keep \(\ell,2-\ell\) bounded below. Its remaining mass input for the determinant is just \(\epsilon_0=o(1)\). In detail, \(\rho D_*=t(1-s^2)+is^2\), \(4r_N=1-\alpha\), \(\rho|r|\le1\), and the centered mixed and quadratic rows give
\[
 A_R\asymp L,\quad |A_m-A_R|\ll\sqrt\rho X+\epsilon_0^2L,\quad
 |r_a-k_0+i\rho\bar r|\ll\rho L/s,\quad
 \Delta=A_R^2+i\ell^2X^2+O(\epsilon_0(L^2+X^2)).
\]
For example the error from the last quadratic row in the determinant is \(O(\epsilon_0 LX)\); squaring the error of the mixed row obeys the same relative scale. Thus \(|\Delta|\gg L^2+X^2\).

The first-order coefficient is useful for both frequency rows. From the formulas for \(D_*\) and \(r_N\),
\[
 D_u=p_\omega+O(W\epsilon_0^2),\quad D_z=O(W/s),\quad
 \alpha d_1=-\bar p_\omega(1+O(\epsilon_0^2)),\quad
 |\alpha d_2|\ll W\rho/s,\quad -2\alpha r_B/D_*=-2+O(\epsilon_0^2).
\]
In particular \(|z_z|\ll W(L/s+|r|)\). In \(\alpha(z_ud_1+z_zd_2)/\Delta\), the terms outside \(D_uA_m\alpha d_1/\Delta\) are bounded by a constant times
\[
 \frac{W^2}{L^2+X^2}
 \left(\frac{\sqrt\rho X}{s}+\frac{\rho L}{s^2}
                 +\frac{\rho |r|}{s}\right)=O(\epsilon_0).
\]
Replacing \(A_m\) by \(A_R\) and \(\Delta\) by its leading value in the retained term has the same error, since \(W^2\le L\) and \(LX/(L^2+X^2)\le1/2\). It follows that
\[
 \frac{G_*}{m\mu\rho}
 =-\frac12+\frac{\ell W^2 A_R}{4(A_R^2+i\ell^2X^2)}+O(\epsilon_0),
 \qquad |G_*|\ll m\mu\rho. \tag{4}
\]
The genuine mixed row \(q^\mathsf TR_ca_m=-(1+i\rho r)/2+i|\omega|^2/(2\rho D_*)\) gives, since \(\operatorname{Im}r\ge0\),
\[
 A_R\ge 1-\ell/2+\frac{\ell W^2}{2}
 \frac{s^4}{s^4+t^2(1-s^2)^2}.
\]
Hence the real part of the correction in (4) is at most \(\ell W^2/(4A_R)\le 1/2+O(\epsilon_0^4)\), also for unbounded \(W\). In particular \(\operatorname{Re}G_*\le O(m\mu\rho\epsilon_0)\). The leading imaginary correction in (4) is nonpositive as well. An error bound on a coefficient alone must still be multiplied by its tested resolvent.

For the marked part set \(K_*=m\mu\rho\ell^2D_u r/(2\Delta)\), \(\chi(X)=WX/(L^2+X^2)\), \(w_c=Q_ce\), \(\widehat r=w_c^\mathsf T(F_c-itI)^{-1}w_c\). One has \(|K_*|\ll (\mu/G)\chi(X)\). Singular-value transfer and the full R269 transfer estimate give
\[
 |u_e^\mathsf TR_nv|\le\sqrt{\operatorname{Re}\widehat r}
 \ll\sqrt{L/s}+\rho^{-1/4}\sqrt X .
\]
Indeed \(|\widehat r|\ll |r|+L/s\). Multiply this bound by \(|K_*'-K_*|\ll m\mu\rho WL/[s(L^2+X^2)]\). Using \(W/\sqrt L\le1\) and \(WL\sqrt X/(L^2+X^2)\ll1\) gives the **tested** price
\[
 O\!\left(\frac{\mu}{G}
       [\sqrt\rho\,s^{-3/2}+\rho^{1/4}/s]\right). \tag{5}
\]
At \(s\ge cT^{-3/4}/G\) the two terms are respectively \(O_c(\mu T^{1/8}/\sqrt G)\) and \(O_c(\mu T^{1/4}/\sqrt G)\). The larger rate is subcritical. The absolute direct-row estimate \(O(\mu/(G\sqrt s))\) from R269 would allow \(O(T^{3/8}/\sqrt G)\) at this threshold, which is why the signed constant row remains.

For the transfer of \(K_*\), write \(c_-=(f(0)-x_b(0))/2\asymp1\), \(B^\circ\) for strictly positive terminal bulk, \(\xi=Q_cP_{B^\circ}\delta_b/c_-\), \(\delta_N=P_N\delta_b,\ f_N=P_Nf\). Applying \(Q_c\) to \(\delta_b=(Kf-x_b)/2\) gives \(Q_c\delta_b=Q_c(f-x_b)/2\). Its negative restriction yields exactly
\[
 (c_--\delta_b(0))u_e^\mathsf TR_nv
 =(P_NQ_cP_{B^\circ}\delta_b)^\mathsf TR_nv
 +(\delta_N-f_N)^\mathsf TC_c R_nv . \tag{6}
\]
The second pairing is \(O(T^{1/4})\) by contraction. Thus the absolute receiver-specific sufficient test of the terminal draft follows under the R269 negative criterion after multiplying by \((\mu/G)\chi(X)\) and using \(c_--\delta_b(0)\asymp1\). Keeping the phase gives more information. In terms of \(b(J)=v^\mathsf T\mathbf1_J(C_c)R_n A_n\xi\), put
\[
 J_m=(T^{-5/2}G^{-2},(TG)^{-1}),\quad
 b_{\rm cut}=\operatorname{Re} b(J_m\cap(tT^{-1/6},\infty))
       +i\operatorname{Im} b(J_m\cap(-\infty,(t^2/(TG))^{1/3})).
\]
The price for \(K_* u_e^\mathsf TR_nv\mapsto K_*b_{\rm cut}\) is \(O(T^{1/4}/\sqrt G)\). To check independence from the old negative criterion, \(\chi^2|\widehat r|\ll1/\sqrt\rho\) follows from \(\chi^2 X,\chi^2 L=O(1)\) and \(s\gg\sqrt\rho\). In (6), dividing by \(c_-\) and moving the root velocity costs weighted square \(O(T^{-1/2}/\sqrt\rho)=O(\sqrt T G)\). The \(C_cR_n\) source costs \(O(\sqrt T)\) in square on every band for either component. For \(\lambda\le\inf J_m\) the marked transfer density is bounded by \((\inf J_m/t)\,t/(\lambda^2+t^2)\); for \(\lambda\ge\sup J_m\) use \(\|\xi\|^2/\sup J_m=O(\sqrt T G)\). For the low real component, its squared transfer density divided by \(t/(\lambda^2+t^2)\) is at most \((\lambda/t)^3\le T^{-1/2}\). For the high imaginary component the squared density against \(\xi\) is bounded by \(t^2/\lambda^3\le TG\). Each weighted square costs at most \(O(\sqrt T G)\); take its square root before multiplying by \(\mu/G\). These estimates use \(X\) of the actual full pivot. The root velocity is outgoing, with no homogeneous substitution.

A weaker sufficient mass rate for the same signed reduction **at little-o accuracy** is
\[
                     s\,T^{3/4}G^{3/2}\longrightarrow\infty. \tag{7}
\]
Writing the left side as \(q_T\), one has \(\epsilon_0=T^{-1/4}\sqrt G/q_T=o(1)\). After division by \(T^{1/4}\), (5) is \(O(\mu[T^{-1/8}G^{1/4}q_T^{-3/2}+q_T^{-1}])=o(1)\). All marked band prices above still apply. A bounded positive \(q_T\) alone gives only a decision-scale bound from the second term of (5). Equation (7) is a sufficient prime *hypothesis* for using the two signed rows, not a lower bound derived for every prime. At \(\mu\asymp1\), the R269 negative-velocity norm instead requires \(s\sqrt T G^2\to\infty\); if \(\mu\to0\), the exact R269 criterion is \(\mu^2/(s\sqrt T G^2)\to0\) and is a separate available route. The five-cell Walsh scale \(s\asymp T^{-1/2}G^{-2}\) fits (7) while its old test is borderline at order-one \(\mu\). Its gapped centered band has no authority over a prime mask.

### A smaller constant band and the one-sided overlap

For \(P_J=\mathbf1_J(C_c)\), write \(c(J)=j_N^\mathsf TP_J R_nv\). The draft cutoff \(h_d=T^{-5/4}/G\) pays \(|G_*c([h_d,1])|\ll m\mu\rho/h_d=O(T^{1/4}/G)\). The full rank-one pivot gives a stronger price at the same receiver. If \(d\nu\) is the \(C_c\)-spectral measure of \(j_N\), positivity of both resolvent components implies
\[
 \int\frac{d\nu}{\lambda+t}
 \le\int\frac{\lambda+t}{\lambda^2+t^2}\,d\nu
 \le \sqrt2/s .
\]
Thus \(\|P_{[h,1]}R_nj_N\|^2\ll 1/(s h)\), by \((\lambda+t)/(\lambda^2+t^2)\le2/\lambda\). Taking either the unit-norm or weighted price gives
\[
 |G_*c([h,1])|\ll m\mu\rho\min\{h^{-1},(s h)^{-1/2}\}.
 \tag{8}
\]
At the proposed mass threshold even **\(h=T^{-7/4}/G\)** costs \(O_c(T^{1/4}/G)\). More generally use \(h=\min\{h_d,T^{-5/2}G^{-2}/s\}\) under (7) with the same price. Equality belongs to the paid upper band. This shrinks a hypothesis on a genuine prime pairing through its own full mass; no spectral gap is assumed.

Let \(P_0=P_{\{0\}}\), \(a_0=\langle P_0j_N,v\rangle\). Since \(u_e=A_nQ_ce\) is in \(\operatorname{ran}C_c\), the exact zero term of (3) is
\[
 M_0= (\operatorname{Re}G_*/t)\,a_0 .
\]
The terminal relation \(\delta_N-\mu j_N=A_nQ_cf\) gives \(P_0\delta_N=\mu P_0j_N\). Taking the imaginary part of \(\alpha^{-1}\) gives \(\|P_0j_N\|^2\le t/s\). By (4), for \(a_0\ge0\) the upper price is \(O(m\mu\epsilon_0\sqrt{\rho/s})=O((\mu/G)\sqrt\rho\,s^{-3/2})\). This is little-o at either mass rate. For \(a_0<0\) one has \(M_0\le O(m\mu[-a_0]_+)\). Hence \(\mu[-a_0]_+=o(T^{-3/4})\) suffices for **upper** payment. A favorable contribution can have decision-scale negative magnitude and may still be combined with the annulus. R269's norm premise would charge \(\mu^2\|P_0j_N\|^2=o(T^{-3/2})\) in both signs.

The same one-sided test extends to a short interval adjoining zero. This uses the fact that it is the *receiver pairing* that has to be controlled. At \(s\ge cT^{-3/4}/G\) take \(h_0=tT^{-1/8}\) and \(a_{\le}=\langle P_{[0,h_0]}j_N,v\rangle\). For \(0\le\lambda\le h_0\le t\),
\[
 |(\lambda-it)^{-1}-i/t|\le h_0/t^2,\qquad
 \|P_{[0,h_0]}j_N\|^2\le 2t\operatorname{Im}(\alpha^{-1})\le2t/s.
\]
Therefore replacing the low constant row by \((\operatorname{Re}G_*/t)a_{\le}\) costs in absolute value
\[
 O\big((\mu/G)s^{-1/2}h_0/t\big)=O_c(T^{1/4}/\sqrt G).
\]
Its positive part has the same one-sided payment under \(\mu[-a_{\le}]_+=o(T^{-3/4})\). This is an alternative condition on the combined low-band overlap, which permits cancellation across the atom and positive modes. The exact atom condition alone gives no such control on the positive modes. At (7) one can keep the exact pairing down to zero, with the atom split off as above.

In particular, at the proposed threshold one form of the actual remaining signed comparison, at absolute error \(O_{c,\eta}(T^{1/4}/\sqrt G)\) including the inherited prices, is
\[
 \left[\mathcal A_c+Y_s-Z-E_v+
 \frac{\operatorname{Re}G_*}{t}a_{\le}
 +\operatorname{Im}\{G_*c((h_0,T^{-7/4}/G))+K_*b_{\rm cut}\}\right]_+
 =o(T^{1/4}). \tag{9}
\]
The ordering of these endpoints holds for sufficiently large \(T\). Under (7) use \(\operatorname{Im}\{G_*c([0,h))+K_*b_{\rm cut}\}\) for the whole mean, with (5) and (8) as priced above. Neither representation needs the R269 negative-velocity norm assumption. Both still require the signed comparison with the genuine annulus.

## Combined terminal and averaged identities

Put \(B=I-P_N\) in this paragraph and \(\alpha_v=j^\mathsf Tv\). Since \(Q_cf=(f+x_b)/2+\delta_b-\mu j\), pairing on the hinge support where \(f+x_b=0\), and using \(H=-m\langle\delta_b,w\rangle-Z-E_v\), gives exactly
\[
 H+m\mu\alpha_v+Z+E_v=-m\langle f,Q_cv\rangle
 =-m(\langle f_N,C_cv\rangle+\langle Bf,BQ_cv\rangle). \tag{10}
\]
This holds with any visit history. Since \(\|Q_cP_{[0,\sigma]}v\|^2=\langle P_{[0,\sigma]}v,C_cP_{[0,\sigma]}v\rangle\le\sigma\), its low term costs \(m\sqrt{E_b+4}\sqrt\sigma=O(T^{1/4}/G)\) for \(\sigma=T^{-2}G^{-2}\). The exact kernel is killed inside (10); the finite examples below show why that cancellation cannot be transferred to the constant row in (3).

Write \(B_{\rm rec}=\theta\|v\|_1+\sum_I\langle c_t,v\rangle+\langle |x_a|,v\rangle\ge0\), \(\lambda_v=\langle v,C_cv\rangle\). The hinge gives \(H+B_{\rm rec}=\langle f_N,v\rangle\). With \(H>0\),
\[
 H+B_{\rm rec}+\mu\alpha_v
 =\langle\delta_b,v\rangle+\langle f,(I-Q_c)v\rangle
 \le\|\delta_b\|+\sqrt{E_b+4}\sqrt{1-\lambda_v}.
\]
Thus \(\lambda_v\to1\) pays the critical tail. Along a decision-scale failure (after restricting to \(H/T^{1/4}\ge c'>0\)) one has \(1-\lambda_v\gtrsim1\); there \(\alpha_v\le\|v\|_1/\sqrt n\le\sqrt{E_b}/(\eta d)=O_\eta(T^{-3/4})\), so \(v\) has positive norm squared in the centered minus Fourier projection. This gives a necessary spectral location on such a subsequence.

On honest empty visits \(\langle f_t+x_t,v\rangle=0\) at every \(t\in I\). Summing the same identity at those times gives
\[
 H+Z+\alpha_v\sum_I\mu_t=-\langle\sum_I f_t,Q_cv\rangle,
 \qquad f_t=\phi^0(x_t),\quad \mu_t=j^\mathsf Tf_t/2.
\]
Here \(\sum_I\delta_t=x_b-x_l\) carries the actual signed drift. The inherited \(E_t\le2t\) gives \(\|\sum_I f_t\|=O(T^{3/2})\); \(\sigma=T^{-5/2}G^{-2}\) now gives the same upper price. If the receiver is entirely in this band, use \(Z\ge-\|\delta_a\|\) from \(x_l=x_a+\delta_a\), and \(\sum_I\mu_t\ge0\), to obtain the first tail there (\(\|\delta_a\|\le\|\delta_0\|\le1\) by midpoint nonexpansiveness). Equations (6) and (10) preserve their actual donor and receiver. Cutting individual annular or Schur terms by this argument would lose the identity.

## Keeping the entire marked coefficient further weakens the mass hypothesis

There is a way to avoid the most expensive term of (5) while retaining the *same* phase-specific bands on the true positive bulk velocity. Keep \(K_*'\) of (3) as the coefficient of \(b_{\rm cut}\). Assume only
\[
                        s/\sqrt\rho=sTG\longrightarrow\infty . \tag{11}
\]
In fact the following estimates hold once \(\epsilon_0\) is below a sufficiently small fixed constant depending on the inherited critical bounds. From the exact decomposition \(K_*'=K_*-m\mu\rho\ell D_z A_m/(2\Delta)\), using just the determinant estimate and \(m\sqrt\rho\ll1/G\),
\[
 |K_*'|\ll(\mu/G)\,\Psi,\qquad
 \Psi=\frac{W(X+\epsilon_0 L)}{L^2+X^2}.
\]
Unlike \(\chi\), this upper weight need not vanish at \(X=0\). With \(x=X/L\) its exact form is \((W/L)(x+\epsilon_0)/(1+x^2)\). Consequently \(\Psi=O(1),\ \Psi^2 L=O(1),\ \Psi^2 X=O(1)\): for the last estimate use \(W^2/L\le1\) and boundedness of \(x(x+1)^2/(1+x^2)^2\) on \([0,\infty)\). Hence
\[
 \Psi^2|\widehat r|\ll\Psi^2(|r|+L/s)\ll\rho^{-1/2}.
\]
These are precisely the two weight estimates needed for (6), the outgoing root term and the low-real/high-imaginary cuts. More explicitly the negative source on every band costs weighted square \(O(\Psi^2\|\delta_N-f_N\|^2)=O(\sqrt T)\), the root costs \(O(T^{-1/2}\Psi^2\operatorname{Re}\widehat r)=O(\sqrt T G)\), and the low marked and low real densities multiply \(\Psi^2\operatorname{Im}\widehat r\) by at most \(O(T^{-1/2})\). The two upper cuts use \(\Psi=O(1)\) and \(\|\xi\|\ll T^{-1/4}\). Thus the absolute tested error from replacing the marked input by \(b_{\rm cut}\) is \(O(T^{1/4}/\sqrt G)\) even at (11). There is no approximation to \(K_*'\) in this step. By (4) and (8), on the same primes,
\[
 \boxed{\mathcal M=
 \operatorname{Im}\{G_*c([0,h))+K_*' b_{\rm cut}\}
 +O(T^{1/4}/\sqrt G),\qquad h=\min\{T^{-5/4}/G,\ T^{-5/2}G^{-2}/s\}.} \tag{12}
\]
In particular the fixed \(h=T^{-3/2}/G\) also suffices under (11), by (8). Both rows keep their genuine complex phases, including the \(D_z A_m\) part. This enlarges the class on which a band-restricted signed comparison is valid. For example the *rate* \(s\asymp T^{-7/8}/G\) meets (11) and fails (7); existence of a genuine sequence at this rate is unknown. Equation (12) keeps the atom signed. To use the unweighted one-sided condition on \(a_0\), its positive-overlap error still has to be paid. A sufficient additional rate, from (4), is \(sT^{5/6}G^{4/3}\to\infty\) for bounded \(\mu\). No such extra rate is needed when the exact signed atom stays in (12).

## Exact prime masks and finite signed tests

The tested masks are inversion-invariant. An even representative \(i\) has multiplicity \(d_i=1\) at \(0,n/2\) and \(2\) otherwise. In orthonormal counting coordinates use the rows \(i\in N\) and nonzero plus frequencies \(k\) of the real cosine transform,
\[
 A_{ik}=\sqrt{d_i d_k/n}\cos(2\pi ik/n),\quad
 (j_N)_i=\sqrt{d_i/n},\quad C_c=AA^\mathsf T .
\]
In this paragraph \(A\) is the restricted Fourier matrix. The even kernel contains the entire constant projection, since inversion commutes with both projections. Removing invertible row/column factors leaves doubled cosines and an augmented column of ones. In characteristic \(p\), \(g_*^2\) has exact order \(n\), \(p\nmid n\), and the reduction \(\zeta_n\mapsto g_*^2\) therefore respects the cyclotomic relation. A nonzero modular minor certifies a characteristic-zero minor. The base rank saturates the smaller dimension in all six cases. Full row rank proves zero even kernel. In each full-column deficient case the augmented rank rises by one, proving an actual nonzero projection of the constant. Nothing about odd kernel dimension is needed.

All six rows below use exactly \(\eta=1/200\), both zero starts and the full warm window. The program encloses all non-root terminal signs, hinge decisions and all visited cold heights on support. There are zero positive visits in every row. The ranks are exact. Numerical columns below are rounded from outward intervals in the JSONL.

| Prime | \(T\) | Even rows × columns | Rank / augmented | \(\|P_0j_N\|^2\) | \(H\) | \(\langle P_0j_N,v\rangle\) |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | 3 | 6 × 6 | 6 / 6 | 0 | 0.64058609 | 0 |
| 97 | 4 | 13 × 12 | 12 / 13 | 0.000091247144 | 0.16082374 | −0.0049680960 |
| 181 | 5 | 21 × 22 | 21 / 21 | 0 | 0.51728279 | 0 |
| 389 | 6 | 50 × 48 | 48 / 49 | 0.000237639160 | 0.29022720 | +0.0012786087 |
| 997 | 8 | 131 × 124 | 124 / 125 | 0.000111434806 | 0.39435431 | −0.0030792927 |
| 2417 | 11 | 305 × 302 | 302 / 303 | 0.000021071105 | 0.28574074 | +0.0001174996 |

For a full-column case the Arb normal-equation residual \(r_0=j_N-A(A^\mathsf TA)^{-1}A^\mathsf Tj_N\) encloses the exact \(P_0j_N\). The replay checks \(A^\mathsf Tr_0=0\), \(r_0^\mathsf T\delta_N=\mu\|r_0\|^2\), squares its counting norm and pairs it with the true normalized hinge. The nonzero scaled squared masses \(T^{3/2}\|P_0j_N\|^2\) are about \(0.0007300,0.0034926,0.0025215,0.0007687\) in prime order. These tests refute an exact orthogonality assertion at finite primes. They provide no subsequential rate.

The physical row signs use the full complex coefficients of (3). In particular the sign of the overlap alone cannot decide the sign of the mean.

| Prime | \(\eta\) | \(\operatorname{Re}G_* /(m\mu\rho)\) | Exact-zero mean | Full constant row | Full marked row | Physical mean |
|---:|---:|---:|---:|---:|---:|---:|
| 97 | 1/200 | −0.2476099568 | +0.0636205116 | +0.0706833220 | +0.0025247572 | +0.0732080793 |
| 389 | 1/200 | −0.2480728798 | −0.0267862624 | −0.0269418452 | +0.0028626550 | −0.0240791902 |
| 53 | 119/1000 | −0.2539180866 | 0 | −0.0185816037 | +0.0045335641 | −0.0140480396 |
| 181 | 119/1000 | −0.2532080609 | 0 | −0.0047778669 | −0.0015000593 | −0.0062779261 |

At \(p=97\) the low interval in (9) contains one positive mode besides the exact zero. Its overlap is \(-0.0057559211\), and its physical constant-row contribution is \(+0.0737101677\). Replacing its resolvent by \(i/t\) changes the mean by \(-9.1421\,10^{-7}\). The middle interval in (9) contains one positive mode. In a separate evaluation of (12) at this same input, the retained marked row is \(-0.0000142181\). The genuine central annulus, smooth activity, \(Z,E_v\) are respectively \(-0.0161919763,+0.0257446657,+0.1907782852,-0.3074320311\). Combining them with the physical mean gives \(+0.1994145145\), and with (12)'s retained mean gives \(+0.1999023849\), before the inherited signed annular remainders. The hinge is \(0.1608237405\). This is a finite comparison including the unpaid activity, not a violation of a little-o bound.

At \(p=53,181\), \(\eta=119/1000\), the norms \(\|V^\mathsf Tk\|\) are \(0.3801425611,0.4831783634\). The deleted left norms in (2) are \(0.0004278657,0.0001321471\), below their bounds \(0.1036170748,0.0742603842\). In each original Gram spectrum the top eigenvalue exceeds \(T^{3/2}G^2\) and the penultimate one is below \(T^{-1/2}\). Thus the deleted left component is nonzero before \(D_g\) and already absent afterward. The R269 real scores \(1.1332981751,1.0243897320\) and the signed exterior comparisons \(+0.1224685930,-0.0687546697\) before the inner/outer remainders agree exactly under this extra cut at these inputs. With the inherited remainders the comparisons are about \(-0.04043990,-0.11247416\). This equality at two primes cannot establish spectral redundancy in general. In (10) the combined scores are \(2.6105236053,2.5472448611\); the respective \(\lambda_v\) are \(0.3391170386,0.4097500724\).

The seven real-shift velocity diagnostics of the terminal draft were also recomputed for \(p=53,181,997,5077,10009,40009,100049\). Their normalized negative/positive values are in the final seven JSONL rows. At \(p=181\) the direct Arb solve gives \(D_B/(\sqrt T G^2)=0.02998317988527879\) to the digits shown. The draft displays \(0.02998320\); the corrected eight-decimal value is \(0.02998318\). The other entries agree at the draft's displayed rounding. These are squared tests at the real shift, where \(D_B=t^{-1}(\|\xi\|^2-\langle A_n\xi,(C_c+tI)^{-1}A_n\xi\rangle)\) includes any zero atom of \(F_c\). The bound \(\lambda/(\lambda^2+t^2)\le2/(\lambda+t)\) gives an upper diagnostic on a positive band. None of the seven samples supplies a rate for the outgoing velocity or a sign for the full ledger.

## Remaining estimate

The discriminating test is the positive part of (1), with \(x=P_<^{\mathscr H}x_0\), divided by \(T^{1/4}\) on the original fixed-\(\eta\), critical, honest-empty-visit primes with matching activity payment. A positive limsup on a qualifying sequence violates the first-tail bound there. A uniform limit zero settles that subclass. On primes satisfying (11), (12) gives the same test by combining the two signed receiver rows with \(\mathcal A_c+Y_s-Z-E_v\). Neither the mass hypothesis nor the residual annular cancellation has been proved uniformly. A sign on an isolated mode, a replaced diagonal solve, or an estimate on an alternate receiver cannot decide this test.

At \(E_b=o(\sqrt T)\), \(H\le\sqrt{E_b}\) pays the first tail. The critical branch retains its separately priced outgoing radius \(\rho_0=T^{-3}G^{-4}\). For \(\sqrt T\ll E_b\le8T\), keep the original comparison with \(\rho=T^{-5/2}G^{-2},\ \rho_0=T^{-7/2}G^{-4},\ \gamma=T^{3/2}G^4,\ b_*=T^{7/8}G\). Both active energy branches and the original ordinary prime Lovász theta limit remain open. The investigator recommends holding the candidate.

## Replay and byte receipts

Run from the repository root with the supplied environment. The new source verifies both R270 mission files and all fifteen coordinator, research and supplemental references. The R269 helper also checks its own bound inputs. The rank and orbit checks in the two scripts use different coordinates and rank implementations. The supplemental script uses unnormalized orbit representatives, exact modular elimination in signed 64-bit integers (all products are below \(2417^2\)), and 384-bit Arb. The owned replay uses normalized even counting coordinates, constructs the real convolution from an interval cosine transform of integer Legendre symbols, and uses FLINT modular ranks. Integer trial division and generator/order checks specify the fields. Root and Nyquist have multiplicity one; warm squared bulk floors in these coordinates are \(4d_i/(nT)\), and the hinge threshold has factor \(\sqrt{d_i}\).

The first eight owned rows use python-flint 0.9.0 on Python 3.12.11. The four physical-pivot rows use 1024-bit Arb/Acb, the other four use 384-bit Arb. The physical checks test both complex parts against the direct shifted inverse before taking imaginary parts. Equality residuals must enclose zero with absolute upper bound below \(10^{-40}\); newly printed finite interval radii must be below \(10^{-40}\) before outward display at 16 significant digits. Strict interval comparisons determine all invoked masks and spectral cuts. Where needed, Rump eigenvalue enclosures and Lagrange projectors are used on separated symmetric spectra; the \(p=97\) positive modes are computed from the full-column matrix \(A^\mathsf TA\) and transferred through \(A\). Modular rank decides exact zeros without a numerical eigenvalue tolerance. The two inherited R269 score fields are linked by equality of the ordered Gram projections and the byte-for-byte R269 replay.

The last seven rows use NumPy 2.3.5, SciPy 1.16.3, binary64 FFTs and two conjugate-gradient solves with relative tolerance \(2\cdot10^{-12}\), absolute tolerance zero. Entries labelled residual effects use \(\|b\|\|b-(C_c+tI)y\|/t\), with another factor \(1/t\) for the positive diagnostic. They are below \(3\cdot10^{-11}\) and \(4\cdot10^{-9}\) respectively, before the final normalization, and cover only computed solve residuals. The floating output may depend on the numerical libraries. The supplied environment reproduces the saved rows.

~~~sh
set -eu
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call schur-centered-constant-atoms | cmp - coordination/missions/round-270/schur-centered-constant-atoms.md
.venv/bin/python -B coordination/drafts/round-270-centered-constant-atoms.py
.venv/bin/python -B research/paley-269-schur-two-velocity-tests-check.py | cmp - research/paley-269-schur-two-velocity-tests-prime.jsonl
.venv/bin/python -B research/paley-270-schur-centered-constant-atoms-check.py | cmp - research/paley-270-schur-centered-constant-atoms-prime.jsonl
shasum -a 256 research/gpt-schur-centered-constant-atoms-270.md research/paley-270-schur-centered-constant-atoms-{check.py,prime.jsonl}
~~~

| Owned companion | SHA-256 |
|---|---|
| paley-270-schur-centered-constant-atoms-check.py | 1c251eb7852ebf9abbd49948af7132ca2e9b827ebf14eff6523f2f2b8834c401 |
| paley-270-schur-centered-constant-atoms-prime.jsonl | 13ccd66770c107308739660fd7b016721893d747557fd2619eca6b8c1f97864b |

The delivery message gives the digest of the complete final report bytes alongside the companion digests.
