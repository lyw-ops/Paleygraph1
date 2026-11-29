# R268 · The retained Schur numerator and the positive marked band

## Verdict

**Hold cand:delayed-window-negative-tail.** At critical energy the deeply negative terminal sites in the left exterior test cost \(O_\eta(T^{1/4}/G)\) in the retained real Schur numerator, with the full inverse and hinge receiver fixed. Their contribution is nonzero at both bound primes. Removing it reverses the finite comparison in both rows.

For the same **whole centered mean**, the terminal negative activation gives \(|\omega|=O(s_c)\) already for \(s_c=|\alpha_\rho|\gtrsim T^{-1/2}\). Eliminating the constant direction in the plus resolvent then pays the negative activation at \(O(T^{1/4}/G)\) in the mean bound. The remaining sufficient moment tests the actual **outgoing velocity** on
\[
  T^{-5/2}G^{-2}<\lambda<T^{-1}G^{-1}.
\]
Its two complementary intervals cost \(O(T^{1/4}/\sqrt G)\) in that bound. Both the velocity moment and the smoothed constant mass premise still need a uniform prime estimate. Paying the whole mean would leave the central annulus at the original signed debit. This is a sole-investigator assessment.

## The comparison at its original debit

Fix \(\eta>0\) through primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ s_t=3T,\ d=b-a,\ m=d-1,\ I=\{l,\ldots,b-1\},\ G=\log(2+T)\). Use counting norm, \(j=\mathbf1/\sqrt n,\ e=e_0,\ P=I_n-jj^\mathsf T,\ Q=K+jj^\mathsf T\). The symmetric Paley convolution has Fourier symbol \(\chi_p(1-g_*^{2k})\) and \(K^2=P\). Both orbits start at zero and iterate \(x\mapsto(x+K\phi(x))/2,\ \phi_i(x)=\sqrt{x_i^2+4w_i}\). Both marks have weight one. The cold orbit \(x_t\) has bulk floor zero, the warm orbit \(z_t\) has bulk floor \(1/(nT)\). Write \(c_t=(z_t+\phi^w(z_t))/2,\ \theta=\eta d/\sqrt n\). Set \(g_0=0,\ g_i=[-x_b(i)-|x_a(i)|-\sum_I c_t(i)-\theta]_+\) off the root, \(H=\|g\|,\ v=g/H\) for \(H>0\), \(v=0\) otherwise, and \(w=Pv\). For \(\delta_t=x_{t+1}-x_t\) retain
\[
 Z=\theta\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,\qquad
 E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle .
\]
Thus the outgoing \(\delta_b\), signed prefix, all \(d\) threshold units and all \(m\) warm activations enter.

Use the true marked slope \(M(0)=x_b(0)/\sqrt{x_b(0)^2+4}\), with the terminal bulk signs, minus at ties on inversion atoms. The binary \(D\) differs only at the positive mark \(D(0)=1\). Put \(C=KPMP,\ A=(I+C)/2,\ L=K-PMP,\ \Lambda=LQL\) with the centered pencil zero on \(j\), \(L_t=t^2(\Lambda^2+t^2I)^{-1},\ \tau=G/\sqrt T,\ u_s=\delta_{s_t},\ Y=\delta_b-A^T u_s\) (\(T\) an exponent). Set \(h=PMj,\ f=\phi^0(x_b),\ \mu=j^\mathsf T f/2\). With \(J_T=\{0\le i\le T:|i-T/2|\le\sqrt{T\log T}\}\), the inherited identity reads
\[
\begin{split}
 \mathcal A_c&=-m\sum_{i\in J_T}2^{-T}\binom Ti
  \langle C^i K L_\tau K u_s,L_\tau(I-L_\rho)w\rangle,\\
 \mathcal M&=m\mu\langle h,L_\rho w\rangle,\qquad Y_s=-m\langle Y,(I-L_\rho)w\rangle,\\
 H&=\mathcal A_c+\mathcal M+Y_s-Z-E_v+O(T^{1/4}/G+T^{-5/4}).
\end{split} \tag{1}
\]
The first test takes \(E_b=\|x_b\|^2\asymp\sqrt T\), honest empty visits (no strictly positive cold height on the hinge support during \(I\)), and \(m\|Y\|=o(T^{1/4})\) or an absolute payment of this order on the matching \(Y_s\). A partial payment leaves the other activity on this same receiver. Other donors may switch.

| Energy | \(\rho\) | \(\rho_0\) | exterior Gram \(\gamma\) | full real inverse \(b_*\) |
|---|---|---|---|---|
| \(E_b\asymp\sqrt T\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) | \(T^{3/2}G^2\) | \(T^{3/4}G\) |
| \(\sqrt T\ll E_b\le8T\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) | \(T^{3/2}G^4\) | \(T^{7/8}G\) |

The \(\rho_0\) price is for the complete smaller-radius outgoing score. Use the full filter at \(\rho\) in (1). At \(E_b=o(\sqrt T)\), \(H\le\sqrt{E_b}\) suffices.

Take \(L_0=Q-D,\ \Lambda_0=L_0QL_0,\ R_0=(\Lambda_0-i\rho I)^{-1},\ y=PDj,\ q=Pe\). For \(V_5=[j,y,q,L_0Qy,L_0Qq]\), use the R266 coefficient in \(\Lambda-\Lambda_0=V_5\Gamma_0 V_5^\mathsf T\). Write \(\mathscr H=\operatorname{Im}(V_5^\mathsf TR_0V_5),\ U=\sqrt\rho R_0V_5\mathscr H^{-1/2}\) on \((\ker V_5)^\perp,\ \Gamma=\mathscr H^{1/2}\Gamma_0\mathscr H^{1/2}\) and \(J\) for its range projector. On that range \(B=\Gamma_{\rm ran}^{-1}+J\mathscr H^{-1/2}\operatorname{Re}(V_5^\mathsf TR_0V_5)\mathscr H^{-1/2}J\). Let \(D_g=\mathbf1_{(0,\gamma]}(\mathscr H),\ E=\operatorname{ran}(JD_g)\). The original cutoff \(\mathbf1_{[-b_*,b_*]}(B)\) is taken on the full active range. Its tail and the exterior Gram price cost \(O(T^{1/4}/G)\) each. R266's deletion of the sole coefficient \(-(1-M(0))^2/n\) costs \(O(T^{-1}G^3)\) and \(O(T^{-3/4}G^4)\) at the two respective rows with the original cuts fixed. We use the full \(B\) in the Schur calculation.

Set \(c_M=j^\mathsf TMj,\ h'=h-(1-c_M)j,\ M'_0=m\mu\rho\,\operatorname{Im}(h'^\mathsf T R_0v),\ x_E=JD_g U^\mathsf T h',\ z_E=JD_g U^\mathsf T v\). On \(E\oplus D'\) with \(D'=\operatorname{ran}\Gamma\ominus E\), put \(A_E=B_{EE}+iI,\ W=B_{ED'}\),
\[
 D_{\rm eff}=B_{D'D'}+iI-W^\mathsf T A_E^{-1}W,\quad H_D=\operatorname{Im}D_{\rm eff},\quad
 K_D=H_D^{-1/2}\operatorname{Re}(D_{\rm eff})H_D^{-1/2},\quad
 J_D=H_D^{-1/2}W^\mathsf T A_E^{-1}.
\]
For real spectral projectors \(\Pi_\kappa\) of \(K_D\), define \(t_\kappa=(J_Dx_E)^\mathsf T\Pi_\kappa J_Dz_E\). These are bilinear transposes. \(\dim D'\le2,\ J_DJ_D^*=I-H_D^{-1}\). Empty spaces give zero correction. The exterior restriction of the full inverse is \(A_E^{-1}+J_D^\mathsf T(K_D+iI)^{-1}J_D\). The retained score and its signed slack are
\[
\begin{split}
 S_{\rm ret}
 &=m\mu\!\sum_{|\kappa|\le\sqrt{b_*}}\frac{\operatorname{Re}t_\kappa}{1+\kappa^2}
 -m\mu\!\sum_{b_*^{-1}<|\kappa|\le b_*}\frac{\kappa\operatorname{Im}t_\kappa}{1+\kappa^2},\\
 D_{\rm slack}
 &=Z+E_v-\mathcal A_c-m\mu(1-c_M)\langle j,v\rangle-M'_0
  +m\mu\operatorname{Im}(x_E^\mathsf T A_E^{-1}z_E)-Y_s .
\end{split} \tag{2}
\]
The obligation is \([S_{\rm ret}-D_{\rm slack}]_+=o(T^{1/4})\). The R267 omitted Schur sectors cost \(O(T^{1/4}/G)\). In particular \(\kappa=0\) retains its full real numerator.

## A payable part of the retained real numerator

Let \(N\) be the negative binary bulk and \(S=\{i\in N:-x_b(i)\ge G\theta\}\). The left vector is \(h'=-2P_Nj-(1-M(0))e/\sqrt n\). Split out \(h'_S=-2P_Sj\) in the **real sum only**. Its entire contribution is bounded by
\[
 m\mu\|h'_S\|\|v\|\le 2m\mu\sqrt{|S|/n}
 \le \frac{2m\mu\sqrt{E_b}}{\eta d G}
 =O_\eta(T^{1/4}/G). \tag{3}
\]
The second inequality counts energy at the actual terminal depths. The first applies the isometry on the Gram support, the two exterior projections, \(J_D\), and the real contraction \(\sum_{|\kappa|\le\sqrt{b_*}}\Pi_\kappa/(1+\kappa^2)\). It is valid for complex exterior tests. We used \(\mu=O(1)\) at critical energy. The root exterior summand costs \(O(m\mu/\sqrt n)\) as in R267. Thus (2) can use just \(-2P_{N\setminus S}j\) in the retained real numerator, with these errors. Keep the original \(x_E\) in the phase and compressed diagonal. The receiver, masks and both internal linear marked couplings are fixed. The middle expression in (3) shows where the critical energy hypothesis enters.

The actual negative compression also pays a spectral slice of this left test. On \(N\) put \(C_N=P_N\mathcal Q_+P_N,\ \mathcal Q_+=(I+Q)/2,\ \epsilon=T^{-3/2}G^{-2},\ P_\epsilon=\mathbf1_{[0,\epsilon]}(C_N)\). For \(A_N=P_N|_{\operatorname{ran}\mathcal Q_+}\) one has \(A_NA_N^*=C_N,\ A_Nj=P_Nj\). Hence \(\|P_\epsilon P_Nj\|\le\sqrt\epsilon\), including exact orthogonality on the kernel. After the depth split, \(\|P_\epsilon P_{N\setminus S}j\|\le\sqrt\epsilon+\|P_Sj\|\). The same contractions as in (3) therefore permit \(-2(I_N-P_\epsilon)P_{N\setminus S}j\), extended by zero, as the real numerator's left input at total cost \(O_\eta(T^{1/4}/G)\). This ordering accounts for possible noncommutation of the depth mask and the spectral projector. It prices part of each tested retained mode. It does not move the \(\kappa\) thresholds of \(K_D\).

## Checking the positive-band reduction

Write \(\mathcal Q_+=(I+Q)/2,\ C_+=\mathcal Q_+|_N,\ F=C_+C_+^*\) on the full plus space, \(w_0=\mathcal Q_+e,\ t=\rho/4\). Let
\[
 V_t=-it(F-itI)^{-1}=H_0-iJ_0,\qquad
 H_0=\frac{t^2}{F^2+t^2I},\quad J_0=\frac{tF}{F^2+t^2I}.
\]
Set \(\alpha=j^\mathsf TV_tj,\ s_c=|\alpha|,\ \omega=j^\mathsf TV_tw_0,\ k=w_0^\mathsf TV_tw_0,\ z=w_0-(\omega/\alpha)j\). The real part of \(\alpha\) is positive, \(V_t^*V_t=H_0\), and \(|\omega|^2\le\operatorname{Re}\alpha\le s_c\le1\). The mark lies on \(B_+=N^c\), the uncentered \(v\) on \(N\). For \(L_c=PL_0P,\ R_c=(L_cQL_c-i\rho I)^{-1}\) on \(j^\perp\) put \(r=q^\mathsf TR_cq,\ X=\sqrt\rho|r|,\ \psi(X)=X/(1+X^2)\).

The binary pencil is \(4P_N\mathcal Q_+P_N\) on \(N\) and \(-4(I_{B_+}-P_{B_+}\mathcal Q_+P_{B_+})\) on \(B_+\). Transferring the positive-coordinate block resolvent through \(D_1=P_{B_+}\mathcal Q_+\) from the plus space, whose opposite Gram is \(I-F\), gives \(\bar k=-i\rho(1+it)e^\mathsf TR_0e-it\). Indeed use \((aI-D_1D_1^*)^{-1}=a^{-1}(I+D_1(aI-D_1^*D_1)^{-1}D_1^*)\) at \(a=1+it\). R267 (6)–(9) give \(\xi=i\bar\omega/\rho,\ \rho D_*=t(1-s_c^2)+is_c^2,\ r=e^\mathsf TR_0e-\alpha\xi^2/D_*\). Hence
\[
 \rho r=\frac{i\bar k-t}{1+it}+
       \frac{\alpha\bar\omega^2}{t(1-s_c^2)+is_c^2}
       =i\overline{z^*V_tz}+O(t+t|\omega|^2/s_c^3). \tag{4}
\]
Indeed \(j^\mathsf TV_tz=0\) gives \(z^*V_tz=k-\omega^2/\alpha\); the error in the second coefficient relative to \(-i/\bar\alpha\) is at most \(t/s_c^3\). The spectral measure at \(z\) uses its Hermitian pairing. With the elementary overlap bound the error is \(O(t/s_c^2)\). Thus \(-\operatorname{Re}r=(1/4)\int h_t(\lambda)d\sigma_z+O(s_c^{-2})\), \(h_t(\lambda)=\lambda/(\lambda^2+t^2)\), and \(z^*H_0z\le\rho|r|+O(t/s_c^2)\). The exact zero atom contributes zero to \(h_t\) and can contribute to \(X\).

For the draft's \(s_c\ge cT^{-1/6}\) take \(l_-=s_cT^{-5/2}G^{-2},\ l_+=T^{-1/2}/(s_c^2G)\). The spectrum lies in \([0,1]\); intersect each interval with this support even when \(l_+>1\) in a finite row. Since \(\|z\|^2\ll1/s_c\), the upper tail costs \(O(1/(s_cl_+))=O(s_c\sqrt T G)\) in the moment. On \(\lambda\le l_-\) use \(h_t(\lambda)\le(l_-/t^2)H_0(\lambda)\). After multiplication by \(\psi^2\) the cost is
\[
 O\!\left((l_-/\rho^{3/2})\frac{X^3}{(1+X^2)^2}+l_-/(\rho s_c^2)\right)=O_c(s_c\sqrt T G).
\]
Also \(s_c^{-2}\ll_c s_c\sqrt T\). Thus \(\psi^2[-\operatorname{Re}r]_+\) differs from \(\tfrac14\psi^2\int_{l_-<\lambda<l_+}h_t\,d\sigma_z\) by \(O_c(s_c\sqrt T G)\). R267 (13) gives the same accuracy relative to \(\psi^2[-R_{\rm mid}]_+\) for the signed centered **pencil** moment on \(s_cT^{-5/2}G^{-2}<|\lambda|<T^{-1/2}/(s_cG)\). This verifies equivalence of the two proposed sufficient moment tests at scale \(s_c\sqrt T G^2\).

On the negative coordinates \(C_N=C_+^*C_+\), the positive middle moment equals \(\|\mathbf1_{(l_-,l_+)}(C_N)(C_N-itI)^{-1}P_N z\|^2\). This follows by the singular-value identity \(C_+^*h(F)=h(C_N)C_+^*\), including the factor \(\lambda\) in the squared measure. The right side uses \(P_Nz=P_NKe/2+(1/(2\sqrt n)-\omega/\alpha)P_Nj\). It uses the complete complex coefficient and the uncut resolvent in the definition of \(X\).

## Removing the constant on the plus space

Put \(\Pi=\mathcal Q_+-jj^\mathsf T\), the centered plus projection, \(F_c=\Pi P_N\Pi\) on \(\operatorname{ran}\Pi,\ C_c=\Pi|_N,\ u=\Pi e,\ V_c=-it(F_c-itI)^{-1}\). In particular \(C_c^*C_c=C_N-j_Nj_N^\mathsf T,\ j_N=P_Nj\). The compressions \(F,F_c\) generally have different individual bands. Their **full** pivot obeys
\[
 z^*V_tz=u^\mathsf T V_c u. \tag{5}
\]
Indeed \(V_tz\perp j\); projecting \((F-itI)V_tz=-it z\) by \(\Pi\) gives \((F_c-itI)V_tz=-it u\). Pair with \(u\). This also checks the root-observability dependency. The real minimum over \(\lambda\) of \((w_0-\lambda j)^\mathsf T(F+tI)^{-1}(w_0-\lambda j)\) equals \(u^\mathsf T(F_c+tI)^{-1}u\) by the same constrained solve. Duality gives the supremum of \(|v'(0)|^2/(\|P_Nv'\|^2+t\|v'\|^2)\) over nonzero \(v'\in\operatorname{ran}\Pi\), with value zero on a trivial space. Completing the square gives the infimum of \(\|b'\|^2+t^{-1}\|u-C_cb'\|^2\) over negative-coordinate \(b'\). Writing \(V_c=H_c-iJ_c\) with \(H_c,J_c\succeq0\) the two functions \(H_0,J_0\) evaluated at \(F_c\), the modulus of the pivot is comparable to \(u^\mathsf T(H_c+J_c)u\), and \(t(F_c+tI)^{-1}\preceq H_c+J_c\preceq2t(F_c+tI)^{-1}\). This yields the two-sided absolute root-observability comparison to \(|r|\) with an additive \(O(1+s_c^{-2})\) from (4), including possible zero modes.

Set \(A_-=(f-x_b)/2,\ c_-=A_-(0),\ b_N=-P_NA_-/c_-,\ \zeta=\Pi\delta_b/c_-\). For centered plus tests \(Kv'=v'\), and \(x_b+2\delta_b=Kf\) gives \(\langle v',A_-\rangle=\langle v',\delta_b\rangle\). The off-root support of \(A_-\) is negative. Consequently
\[
 u=C_cb_N+\zeta,\qquad
 w_0=(\mu/c_-)j+C_+b_N+\zeta . \tag{6}
\]
The constant coefficient equals \(\langle j,e-b_N\rangle=\mu/c_-\) because \(x_b\) is centered. The critical prime bounds \(\sqrt n\|Ke\|_\infty=O(1)\), \(f\ge0,\ \mu=O(1)\) and \(\|\delta_b\|\ll T^{-1/4}\) imply \(|x_b(0)|=O(1)\) by the outgoing identity. Hence \(c_-^{-1}=O(1),\ \|b_N\|\ll T^{1/4},\ \|\zeta\|\ll T^{-1/4}\). The bound on \(b_N\) uses \(\|P_NA_-\|^2\le E_b\).

Write \(a_0=j^\mathsf TH_0j,\ b_0=j^\mathsf TJ_0j\), both at most \(s_c\). Since \(FH_0=tJ_0\), \(\|C_+^*V_t^*j\|^2=t b_0\); also \(\|V_t^*j\|^2=a_0\). Pairing (6) with \(j^\mathsf TV_t\) gives the orbit estimate
\[
 \left|\frac{\omega}{\alpha}-\frac{\mu}{c_-}\right|
 \le\frac{\sqrt{t b_0}\|b_N\|+\sqrt{a_0}\|\zeta\|}{s_c}
 \ll \frac{T^{-1/4}}{\sqrt{s_c}} . \tag{7}
\]
For the rest of the calculation assume **\(s_c\ge cT^{-1/2}\)** for a fixed \(c>0\). Then \(|\omega|\ll_c s_c\), and (4)'s error improves to \(O_c(t/s_c)\). Equation (7) bounds the coefficient while keeping its exact value in the inverse.

## Re-estimating the full marked pivot at the weaker mass scale

For clarity, this step re-estimates the **second unknown** in the two-by-two solve as well as the first. Simply inserting (7) into the final R267 bound would retain a larger inverse power of \(s_c\). All constants below may depend on \(c\) and the fixed critical energy constants. Put \(s=s_c,\ D_r=[-\operatorname{Re}r]_+,\ \ell=1-M(0),\ d_0=n^{-1/2},\ k_0=q^\mathsf TQq=-1/n,\ a_m=L_cQq,\ R=(\Lambda-i\rho I)^{-1}\). Both \(\ell\) and \(2-\ell\) are bounded below by (6)'s marked height bound. Use the exact quantities \(r_B=j_{B_+}^\mathsf TR_0j_{B_+},\ r_N=j_N^\mathsf TR_0j_N,\ \beta=j_N^\mathsf TR_0v\) and \(D_*=r_B\alpha+r_N\). The binary blocks give \(4r_N=1-\alpha,\ 4r_B=1+(i/t-1)\bar\alpha,\ |\beta|^2\le-\operatorname{Im}\alpha/(16t)\). Thus \(|r_B|\ll s/\rho,\ |D_*|\ge s^2/\rho,\ |\operatorname{Re}D_*|\le1/4,\ |\xi|\ll s/\rho\). Here \(s\gg \sqrt\rho\) for large \(T\).

With \(w_a=q^\mathsf TR_ca_m,\ r_a=a_m^\mathsf TR_ca_m\), the exact cancellations of R267 (9) give
\[
\begin{split}
 w_a&=-(1+i\rho r)/2+i|\omega|^2/(2\rho D_*),\\
 r_a-k_0+i\rho\bar r
 &=-\rho^2\operatorname{Re}r/2+
       |\omega|^2/(2D_*)+i\bar\alpha\omega^2/(2\rho |D_*|^2)
   =O(\rho/s).
\end{split} \tag{8}
\]
In the last equality use (7) and \(\rho|r|\le1\). Hence \(\|R_ca_m\|^2=\operatorname{Im}r_a/\rho\ll s^{-1}+D_r\). Let \(A_m=1+\ell w_a\). We have \(\operatorname{Re}A_m\ge1-\ell/2\gg1,\ |A_m|\ll1,\ |\operatorname{Im}A_m|\ll\sqrt\rho X+\rho/s^2\). The first bound uses \(\operatorname{Im}r\ge0\) and \(\operatorname{Re}(i/D_*)\ge0\). The imaginary part of \(i|\omega|^2/(\rho D_*)\) costs \(O(\rho/s^2)\) by the real part bound on \(D_*\).

For \(U_m=q^\mathsf TRw,\ Z_m=q^\mathsf TQLRw\), the exact matrix has rows \((A_m,\ell r),(\ell(r_a-k_0),A_m)\). Its right side is \(g_1=-\xi\beta/D_*,\ g_2=a_m^\mathsf TR_cw\), so
\[
 |g_1|\ll(s\rho)^{-1/2},\qquad |g_2|\ll s^{-1/2}+\sqrt{D_r}.
\]
The determinant is \(A_m^2+i\ell^2X^2+O(\sqrt\rho\,X/s)\). The error and \(|A_m^2-(\operatorname{Re}A_m)^2|\) are \(o(1+X^2)\) uniformly because \(\sqrt\rho/s=o(1)\), \(\rho/s^2=o(1)\), and \(|A_m|\ll1\). The positive real and imaginary leading terms imply \(|\det|\gg1+X^2\). Inverting the first row gives
\[
 \rho|U_m|\ll\sqrt\rho(s^{-1/2}+\psi(X)\sqrt{D_r}).
\]
For the second row use \(|r_a-k_0|\ll\sqrt\rho X+\rho/s\), \(D_r\le|r|=X/\sqrt\rho\). Then
\[
 |Z_m|\ll
 \frac{s^{-1/2}+\rho^{-1/4}\sqrt X+(X+\sqrt\rho/s)s^{-1/2}}{1+X^2}
 \ll s^{-1/2}+\rho^{-1/4},\qquad
 \frac{\rho}{s}|Z_m|\ll\frac{\sqrt\rho}{\sqrt s}.
\]
In the last inequality \(s\ge\sqrt\rho\) suffices.

The exact left row is
\[
 h^\mathsf TRw=-2r_B\beta/D_*-\ell\left[
 \frac{r_B\omega+r_N\bar\omega}{D_*}U_m+
 \frac{2r_N\xi}{D_*}Z_m\right].
\]
This uses the cancellation of the explicit \(d_0U_m\) with the \(-d_0\) in \(y^\mathsf TR_ca_m\). The three coefficients, counting the first term with \(\beta\), are \(O((s\rho)^{-1/2}), O(1), O(1/s)\), respectively. Since \(\mathcal M=m\mu\rho\operatorname{Im}(h^\mathsf TRw)\) and \(m\mu\sqrt\rho\ll1/G\), we obtain
\[
 \boxed{\ |\mathcal M|\ll_c G^{-1}\big(s^{-1/2}+\psi(X)\sqrt{D_r}\big).\ } \tag{9}
\]
At \(s\ge cT^{-1/2}\) the first term costs \(O_c(T^{1/4}/G)\). Equation (9) removes the \(s^{-1/2}\) multiplying the moment in the R267 bound.

## Which positive mass still needs a prime estimate

For a subset \(J'\subseteq[0,1]\) put \(W_{J'}=\mathbf1_{J'}(F_c)h_t(F_c)^{1/2}\), and use \(W_*\) for the whole support. Equations (4), (5), (7) give
\[
 \left|D_r-\tfrac14\|W_*u\|^2\right|\ll_c s^{-1},\qquad
 u^\mathsf T H_c u\le \rho|r|+O_c(t/s). \tag{10}
\]
Taking a positive part changes the first estimate by at most the same error. There is a uniform price for the terminal trial on **every** spectral set:
\[
 \|W_{J'} C_cb_N\|\le\|b_N\|=O(T^{1/4}), \tag{11}
\]
since \(\lambda h_t(\lambda)\le1\). Thus in the *square root* of the positive moment on any band, replacing \(u\) by \(\zeta\) costs at most \(O(T^{1/4})\) by (6). The mixed term is accounted for by the triangle inequality. Multiplication by \(\psi/G\) pays this error at decision scale even for \(s\asymp T^{-1/2}\).

Use \(L_1=T^{-5/2}G^{-2},\ L_2=T^{-1}G^{-1},\ J_m=(L_1,L_2)\). On the lower part bound the **marked source \(u\)** first, using (10):
\[
 \psi^2\|W_{[0,L_1]}u\|^2
 \ll (L_1/\rho^{3/2})\,X^3/(1+X^2)^2+ L_1/(\rho s)
 \ll_c \sqrt T G .
\]
On the upper part use the **velocity**: \(\|W_{[L_2,1]}\zeta\|^2\le L_2^{-1}\|\zeta\|^2\ll\sqrt T G\). Add (11) there to cover \(u\). Taking square roots in (10), splitting into these spectral sets and using (11) on the middle band gives the two-sided error estimate
\[
 \left|\psi(X)\sqrt{D_r}-
 \tfrac12\psi(X)\|W_{J_m}\zeta\|\right|
 \ll_c T^{1/4}\sqrt G. \tag{12}
\]
Both thresholds belong to the paid sides. The \(s^{-1/2}\) error from (10) is \(O_c(T^{1/4})\). No imaginary pole or positive eigenvalue is removed from \(R_c\), \(V_t\), or the marked inverse used in (8)–(9).

In particular a sufficient critical prime condition, beyond the original activity and visit premises, is
\[
 s_c\ge cT^{-1/2},\qquad
 \psi(\sqrt\rho |r|)^2\,
 \left\|\mathbf1_{J_m}(\widehat C_N)(\widehat C_N-itI)^{-1}P_N\Pi\delta_b/c_-\right\|^2
 =o(\sqrt T\,G^2),\qquad
 \widehat C_N=P_N\Pi P_N|_N . \tag{13}
\]
The squared norm is exactly \(\|W_{J_m}\zeta\|^2\) by the same singular-value transfer as before. This criterion is equivalent, at these scales, to the moment condition \(\psi^2 D_r=o(\sqrt T G^2)\) in (9). It is sufficient for paying the physical mean. The equality of the *full* pivots in (5) does not identify band projectors of \(F\) with those of \(F_c\). An equivalent sufficient condition in the norm-paid activity subclass may use \(\Pi A^T\delta_{s_t}/c_-\) in place of \(\zeta\): \(\|W_{J_m}\|\le(2t)^{-1/2}\), and \(m\|Y\|=o(T^{1/4})\) gives an error \(o(T^{1/4}G)\) in the tested norm. A scalar payment on the smooth complementary receiver alone gives no such norm replacement.

The elementary bound \(\|W_{J_m}\zeta\|^2\le(2t)^{-1}\|\zeta\|^2=O(T^{3/2}G^2)\) misses the required size near \(X\asymp1\). It leaves a specific missing prime estimate: concentration of the projected outgoing velocity against the actual small positive spectrum of the centered negative block at the full pivot's \(X\). The critical norm bounds alone in this argument do not supply that estimate. A bound for (13) pays the **sum** of the explicit recentering constant, binary baseline, compressed diagonal and signed Schur contributions in (2) up to the inherited prices. One must then prove \([\mathcal A_c+Y_s-Z-E_v]_+=o(T^{1/4})\) with the true annulus.

One simpler sufficient rate is \(\|\Pi\delta_b\|=o(T^{-7/12}G^{-1/3})\) under the same mass premise. Indeed (4)–(7) and the real trial bound give \(|r|\ll_c 1+s^{-1}+\|b_N\|^2+t^{-1}\|\zeta\|^2=o(T^{5/6}G^{4/3})\) at this rate. Then \(\psi^2D_r\le\rho|r|^3=o(\sqrt T G^2)\). The band condition (13) permits large velocity outside its tested spectrum and large imaginary contributions to the full marked resolvent.

The optional Walsh draft uses its inherited five-cell terminal mask at \(n=2q^2\). Its small line \(\lambda_q\sim(1-1/\sqrt2)^2/(3q)\) carries asymptotic constant mass \(1/3\), while its two other lines are bounded away from zero. Thus at this same \(t\), \(|\alpha|\sim tq/(1-1/\sqrt2)^2\asymp T^{-1/2}G^{-2}\) by evaluating \(-it/(\lambda-it)\) with \(tq\to0\). Even the weaker mass premise in (13) is outside that model asymptotic. This observation uses the model eigenvalue and weight calculation; it gives no prime obstruction to (13).

## Finite prime obstruction and positive-band checks

Both rows use genuine zero-start orbits, generator \(2\), \(\eta=119/1000\), the critical-radius prescription and the R265–267 finite ledger. Visits are strictly negative on the hinge support at every time in \(I\). The original central time window includes every binomial index at these \(T\). “Slack” is the right side of (2) with the signed finite outer and inner remainder terms subtracted. The full Schur score adds the displayed phase to the real score. In both rows \(|\kappa|<b_*^{-1}\), so the R267 retained score is just the displayed real score. The two comparisons use the same slack. Rounded values below come from the saved outward intervals.

| \(p,T\) | Hinge support | Retained real | Full phase contribution | Deep left part | Real after deep deletion | Finite slack |
|---|---|---:|---:|---:|---:|---:|
| 53, 3 | 3, 23 | 1.69217539 | −0.00175300 | 0.64773093 | 1.04444447 | 1.17373808 |
| 181, 5 | 26, 64 | 1.23074624 | −0.00019629 | 0.24089237 | 0.98985386 | 1.13686389 |

In particular at 53 the full-mode excess is \(>0.5166\), while subtracting just the deep real part makes it \(<-0.1310\). At 181 the respective bounds are \(>0.0936\) and \(<-0.1471\). At both primes the same strict sign reversal holds for the retained score by the table. Deleting the whole retained real numerator also gives the wrong finite sign. These are enclosures for the *original exterior-restricted comparison*. Its excess is distinct from the physical \(H\). The sign reversal does not bound a normalized limsup as the prime grows.

| \(p\) | \(s_c\) | \(\mu/c_-\) | \(\lvert\omega/\alpha-\mu/c_-\rvert\) | Draft positive middle moment | Centered marked middle moment | Centered velocity middle moment |
|---|---:|---:|---:|---:|---:|---:|
| 53 | .43186636 | .93030703 | .03731251 | 2.17335848 | 1.91459305 | .00239848 |
| 181 | .34969978 | .98481515 | .01529888 | 2.49760856 | .90585316 | .07695229 |

The last two columns use the same \(F_c\) and \(J_m\) but different sources \(u,\zeta\). The draft column uses \(F,z,(l_-,l_+)\), including its actual \(l_+>1\) at these primes. On the even negative-coordinate space the counts inside the draft interval are 5 and 21, and inside the centered interval 1 and 5. These ranks concern the even test space only. Both velocity moments are strictly positive; setting either to zero is not an exact identity for these prime inputs. Their finite magnitudes give no asymptotic rate.

## Decision and ranked future test

**Rank 1, hold without dispatch.** On the original fixed-\(\eta\) critical subclass, test (2) with the real numerator's shallow negative left part above the physical negative-compression cutoff in (3) and its following paragraph. Leave the phase, compressed diagonal, explicit constant, binary baseline, true central binomial scores, full \(Z\), signed \(E_v\) and matching unpaid activity in the same comparison. A uniform \(o(T^{1/4})\) upper error proves this first-tail subclass. A positive normalized limsup of the full excess on qualifying primes violates it there. For the same comparison, (13) isolates a smaller sufficient prime test on the outgoing velocity and reduces the required smoothed constant mass. A proof of both premises removes the whole mean and still requires the annular estimate following (13).

For \(\sqrt T\ll E_b\le8T\) keep (1)–(2), its own radii, original endpoint weights and matching activity hypothesis. The depth price retains its explicit energy dependence; (7)–(13) use critical energy and its prime marked-height bound. No higher-energy payment of that size or decision on the ordinary prime Lovász theta limit follows.

## Replay and provenance

Run from the repository root with the existing environment. The R268 script first checks all 15 named mission and supplementary references plus the coordinator record against the exported hashes. R265–267 outputs were replayed byte for byte. The R268 computation uses Python 3.12.11, python-flint 0.9.0, 1024-bit Arb/Acb, NumPy 2.3.5 and SciPy 1.16.3 in the repository environment. Integer checks establish primality and the generator, and a real cosine DFT encloses the Paley kernel. The script advances both orbits, including the cold outgoing step, checks exact sign or strict interval separation for the masks, and reconstructs the debit and drift. The finite slack is checked against the inherited annulus, activity, binary baseline, constant, diagonal and both signed remainder intervals. The same exterior block solve is tested with the full and deep left inputs.

For the positive forms, inversion symmetry reduces the tests exactly to even real Fourier cosines, with singleton frequencies normalized by \(1/\sqrt n\) and paired ones by \(\sqrt{2/n}\); restricting to the negative coordinate pairs uses their counting multiplicity. Working on the even negative side avoids a repeated zero on the full plus side. The inherited Rump eigensolver encloses each real symmetric negative-block eigenvalue. Binary64 only orders the enclosures. Strict interval separation, the Lagrange projector polynomial and an Acb solve then enclose each band. The full pivot, both full negative-coordinate norm transfers, the exact constant and the velocity split are checked by differences containing zero of modulus below \(10^{-40}\). Newly computed scalar radii before outward decimal formatting are below \(10^{-40}\). The inherited printed slack retains its own larger enclosure. All inputs are fixed and no random choices enter.

~~~sh
set -eu
set -o pipefail
.venv/bin/python -B research/paley-265-smooth-mean-rank-correction-check.py | cmp - research/paley-265-smooth-mean-rank-correction-prime.jsonl
.venv/bin/python -B research/paley-266-gram-resonant-weights-check.py | cmp - research/paley-266-gram-resonant-weights-prime.jsonl
.venv/bin/python -B research/paley-267-signed-schur-annulus-check.py | cmp - research/paley-267-signed-schur-annulus-prime.jsonl
.venv/bin/python -B research/paley-268-schur-positive-marked-band-check.py | cmp - research/paley-268-schur-positive-marked-band-prime.jsonl
shasum -a 256 research/gpt-schur-positive-marked-band-268.md research/paley-268-schur-positive-marked-band-{check.py,prime.jsonl}
~~~

| New companion artifact | SHA-256 |
|---|---|
| paley-268-schur-positive-marked-band-check.py | 1a3f74314398f25766cddd3143c13d0ae63e19c271b372d8bbaf5ecc5ed00516 |
| paley-268-schur-positive-marked-band-prime.jsonl | 3cd9a54cc8d7c8dddec951a4c0f28500a355c35da29be56235cac838b19b02fc |

The delivery supplies the SHA-256 of the final report bytes alongside both companion hashes.
