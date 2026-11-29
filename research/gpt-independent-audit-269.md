# R269 independent mathematical audit

## Verdict

**Hold \(\texttt{cand:delayed-window-negative-tail}\).** R269 gives an additional uniform critical-energy price \(O_\eta(T^{-1/4}/G)\) for evaluating the already shortened real Schur input at zero shift. The three real input coordinates leave the full normalized solve intact. The two actual outgoing-velocity tests suffice to pay the complete true mean. The negative test alone permits a signed replacement on the actual receiver with separate spectral intervals for its real and imaginary parts. Uniform prime control of the negative test, the positive norm test, and the remaining joint signed comparison is open. This assessment follows the frozen zero-tool turn and uses only the bound mathematical package. It is an independent agent review.

## General identities and inherited prices

Fix \(\eta>0\) through \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(d=b-a\), \(m=d-1\), \(I=\{l,\ldots,b-1\}\), and \(G=\log(2+T)\). Use counting norm, \(j=\mathbf1/\sqrt n\), \(P=I_n-jj^{\mathsf T}\), \(Q=K+jj^{\mathsf T}\). The Paley symbol \(\chi_p(1-g_*^{2k})\) is even and vanishes only at zero, so \(K^2=P\), \(Kj=0\), and \(Q^2=I_n\). The column bound used below is inherited genuine arithmetic. For each Fourier coefficient, extend the corresponding character of the nonzero squares to \(\mathbb F_p^\times\) and insert the square indicator. The coefficient before division by \(n\) is half the sum of the two Jacobi sums with first characters \(\psi,\psi\chi_p\) and second character \(\chi_p\). The usual Gauss-sum product gives magnitude \(\sqrt p\) when both characters and their product are nontrivial. The exceptional sums have magnitude one, by character orthogonality or the bijection \(z\mapsto z/(1-z)\). At the trivial Fourier character both sums equal \(-1\), since \(\chi_p(-1)=1\). This yields \(\sqrt n\|Ke\|_\infty=O(1)\) and \(e^{\mathsf T}Ke=q^{\mathsf T}Qq=-1/n\) for \(e=e_0,\ q=Pe\).

Both trajectories start at zero and iterate \((x+K\phi(x))/2\), with \(\phi_i(x)=\sqrt{x_i^2+4w_i}\), root weight one in both cases, cold bulk weights zero and warm bulk weights \(1/(nT)\). Write \(c_t=(z_t+\phi^w(z_t))/2\) and \(\theta=\eta d/\sqrt n\). Off the root take \(g_i=[-x_b(i)-|x_a(i)|-\sum_I c_t(i)-\theta]_+\), set \(g_0=0\), \(H=\|g\|\), \(v=g/H\) for \(H>0\) and zero otherwise, and \(w=Pv\). The hinge is supported on the terminal negative bulk. Centering and pairing the hinge, including at \(H=0\), give
\[
\begin{aligned}
 Z&=\theta\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,\\
 E_v&=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle
      =\langle x_b-x_l-m\delta_b,v\rangle,\\
 H&=-m\langle\delta_b,w\rangle-Z-E_v,\qquad \delta_b=x_{b+1}-x_b .
\end{aligned}
\]
The threshold has \(d\) units, the warm sum has \(m\), and \(x_l=x_a+\delta_a\) gives a signed prefix. The signed drift includes \(x_{3T}-x_l-(m-T)\delta_b\). Negative \(E_v\) increases the excess.

Use the actual terminal slope \(M\), with minus at bulk ties and \(M(0)=x_b(0)/\sqrt{x_b(0)^2+4}\). Let \(f=\phi^0(x_b)\), \(\mu=j^{\mathsf T}f/2\), \(h=PMj\), \(C=KPMP\), \(N_1=I_n-C\), \(A=(I_n+C)/2\), \(L=K-PMP\), \(\Lambda=LQL=KN_1^2\) on \(j^\perp\), with zero extension on \(j\). From \(Mf=x_b\), \(Kf=x_b+2\delta_b\) and \(K^2=P\) one obtains
\(\delta_b=N_1^*Kf/2-\mu h\) and \(\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2\).
Put \(u=\delta_{3T}\), \(Y=\delta_b-A^Tu\) with \(T\) an exponent, \(\tau=G/\sqrt T\), \(L_\sigma=\sigma^2(\Lambda^2+\sigma^2I_n)^{-1}\) and \(w'=(I_n-L_\rho)w\). The genuine central score is
\[
\mathcal A_c=-m\sum_{\substack{0\le i\le T\\|i-T/2|\le\sqrt{T\log T}}}
       2^{-T}\binom Ti\,\langle C^i KL_\tau K u,L_\tau(I_n-L_\rho)w\rangle .
\]
The two original outer weights occur on their indicated sides. The whole original inner \(L_\rho\) is used in \(\mathcal M=m\mu\langle h,L_\rho w\rangle\). For \(\mathcal A\) the unrestricted time sum, the exact ledger is
\[
\begin{aligned}
 H&=\mathcal A_c+\mathcal M+Y_s-Z-E_v+e_{\rm out}+e_{\rm time}+e_{\rm in},\\
 Y_s&=-m\langle Y,w'\rangle,\qquad e_{\rm out}=-m\langle A^T u,w'\rangle-\mathcal A,\\
 e_{\rm time}&=\mathcal A-\mathcal A_c,\qquad e_{\rm in}=-m\langle Kf,N_1L_\rho w\rangle/2 .
\end{aligned}
\]
Writing \(B_\tau=\Lambda(\Lambda^2+\tau^2 I_n)^{-1}\) and \(S_\tau=KL_\tau K\), the complements on \(j^\perp\) are \(I-S_\tau=N_1^2B_\tau K\) and \(I-L_\tau=B_\tau K N_1^2\). Expand the outer difference using first \(A^T(I-S_\tau)\) and then \(A^TS_\tau\) against the right complement. Polynomial commutation gives \(N_1^2A^T\) in the first term. In the second, self-adjointness rewrites \(I-L_\tau=(N_1^2)^*KB_\tau\), giving \(N_1^2A^TS_\tau u\) in the left entry of the pairing. The norm \(\|N_1^2A^T\|\) is \(O(T^{-1})\), since the second differences of the binomial weights are a convolution of the first differences for two half-length binomials, each of \(\ell^1\)-norm \(O(T^{-1/2})\). The inherited \(\|u\|\ll T^{-1/4}\) and \(\|B_\tau\|\le(2\tau)^{-1}\) give \(O(T^{1/4}/G)\). The binomial mass outside the central window is at most \(2T^{-2}\), giving \(O(T^{-5/4})\).

For centered \(z\) and contraction \(C\), telescoping gives \(\|(I-C)z\|\le 2\|z\|/k+(k-1)\|(I-C)^2z\|/2\). With \(z=L_\sigma w\), the second norm is at most \(\sigma/2\) for \(\|w\|\le1\). Also
\[
 |h^{\mathsf T}z|^2\le\|z\|^2-\|Cz\|^2
 \le2\|z\|\|(I-C)z\|.
\]
Thus \(\|N_1L_\sigma P\|\ll\sqrt\sigma\), \(\|L_\sigma h\|\ll\sigma^{1/4}\), and the inner remainder costs \(O(m\sqrt{E_b+4}\sqrt\rho)\). The separate score at \(\rho_0\) costs \(O(m\sqrt{E_b+4}\sqrt{\rho_0}+m\mu\rho_0^{1/4})\) for the **whole** outgoing score there.

| Energy | \(\rho\) | \(\rho_0\) | Gram \(\gamma\) | Full inverse \(b_*\) |
|---|---|---|---|---|
| \(E_b\asymp\sqrt T\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) | \(T^{3/2}G^2\) | \(T^{3/4}G\) |
| \(\sqrt T\ll E_b\le8T\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) | \(T^{3/2}G^4\) | \(T^{7/8}G\) |

The inner costs are \(O(T^{1/4}/G)\) with the inherited \(\mu=O(1)\) on the critical branch and \(\mu=O(T^{1/8})\) on the growing branch. The smaller radius leaves the original annulus unchanged. If \(2r_t=\phi^0(x_t)-f-M(x_t-x_b)\), the two activity streams are obtained by splitting \(r_{t+1}-r_t\) at the root before applying \(A^{b-1-t}K\), \(3T\le t<b\). The last exponent is zero. Each unpaid part keeps its sign against \(w'\). A norm payment \(m\|Y\|=o(T^{1/4})\) or an absolute scalar payment on the matching receiver absorbs the part actually controlled. A sharp or unsmoothed scalar requires a separate comparison. The ledger holds for all visits. The first subclass assumes critical energy, no strictly positive cold visits on the hinge support during \(I\), and the applicable activity payment. Donors elsewhere can switch. The first-rectangle interpretation retains the inherited adjoint hypotheses.

## Support-aware Schur comparison and the real input

Take \(D\) to be binary with positive root and the actual terminal bulk signs, \(N\) its negative block, \(y=PDj\), \(L_0=Q-D\), \(R_0=(L_0QL_0-i\rho I_n)^{-1}\) and \(R=(\Lambda-i\rho I_n)^{-1}\). The exact pencil difference lies in \(V=[j,y,q,L_0Qy,L_0Qq]\), by
\[
 L-L_0=(j^{\mathsf T}Dj-1)jj^{\mathsf T}+jy^{\mathsf T}+yj^{\mathsf T}+\ell qq^{\mathsf T},
 \qquad \ell=1-M(0).
\]
In the notation of the baseline the coefficient is \(\Gamma_0\). For \(\mathscr H=\Im(V^{\mathsf T}R_0V)=\rho V^{\mathsf T}R_0^*R_0V\), \(U=\sqrt\rho R_0V\mathscr H^{-1/2}\) is isometric on \((\ker V)^\perp\); the inverse square root is zero on the kernel. Woodbury gives \(\rho(R-R_0)=-UJ(B+iI)^{-1}JU^{\mathsf T}\), where \(J\) projects onto the range of \(\mathscr H^{1/2}\Gamma_0\mathscr H^{1/2}\) and \(B\) is real symmetric on that range. The right transpose is bilinear.

Write \(c_M=j^{\mathsf T}Mj\), \(h'=h-(1-c_M)j=-2P_Nj-\ell e/\sqrt n\), \(a_v=\langle j,v\rangle\). Since \(L_\rho j=j\), the tested mean in this formula has the **positive constant** \(m\mu(1-c_M)a_v\), plus \(M'_0=m\mu\rho\Im(h'^{\mathsf T}R_0v)\), minus the imaginary normalized inverse score. The threshold is \(\eta d a_v\) and \(a_v\le\sqrt{E_b}/(\eta d)\). The constant can be decision-scale. On \(N\) the binary pencil is \(4C_N\), \(C_N=P_NQ_+P_N\) with \(Q_+=(I_n+Q)/2\). The bound \(\sup_{\lambda\ge0}\sqrt\lambda\,\rho^2/(16\lambda^2+\rho^2)=O(\sqrt\rho)\) applied through \(P_Nj=P_NQ_+j\) pays the binary baseline at \(O(m\mu\sqrt\rho)\), \(O(1/G)\) at critical energy and \(O(T^{-1/8}/G)\) at the growing radius. The marked summand of \(h'\) has zero binary baseline pairing with \(v\) by block invariance.

The original \(D_g=\mathbf1_{(0,\gamma]}(\mathscr H)\) gives \(E=\operatorname{ran}(JD_g)\), \(x_E=JD_g U^{\mathsf T}h'\), \(v_E=JD_g U^{\mathsf T}v\). The two projections can fail to commute. The inherited Gram tail price is \(O(m\mu/\sqrt\gamma)\). In fact all five \(P_NV\) columns factor through \(P_NQ_+\) with bounded plus inputs, using \(P_NL_0Q=2P_NQ_+\). The singular transfer gives \(\|\sqrt\rho V^{\mathsf T}R_0|_N\|=O(1)\). The root part of \(h'\) costs \(O(m\mu/\sqrt n)\) by contraction and fits the Gram price. The other original cut is on **full** \(B\), \(\mathbf1_{[-b_*,b_*]}(B)\), at price \(O(m\mu/\sqrt{1+b_*^2})\). Both prices are \(O(T^{1/4}/G)\). The inherited fixed-cut deletion of the single marked quadratic \(-\ell^2/n\) is optional here. The slope-loss estimate with \((1-M(0)^2)|z(0)|^2\) gives \(\|Rq\|\ll (1-M(0)^2)^{-1/2}\rho^{-3/4}\). The rank-one denominator differs from one by \(O((n\rho)^{-1})\). Using the inherited \((1-M(0)^2)^{-1/2}=O(G)\), with \(\mu=O(1)\) or the separate growing bound \(\mu=O(G)\), gives the two prices \(O(T^{-1}G^3)\) and \(O(T^{-3/4}G^4)\). This uses the fixed original cuts. R269 uses the full inverse and retains both linear marked couplings.

Let \(D'=\operatorname{ran}J\ominus E\), of dimension at most two by the inherited Gram min–max bound. Put \(A_E=B_{EE}+iI\), \(W_E=B_{ED'}\), \(D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E\), \(H_D=\Im D_{\rm eff}\), and \(K_D=H_D^{-1/2}\Re(D_{\rm eff})H_D^{-1/2}\). Then
\[
 J_D=H_D^{-1/2}W_E^{\mathsf T}A_E^{-1},\qquad
 J_DJ_D^*=I-H_D^{-1},\qquad
 (B+iI)^{-1}_{EE}=A_E^{-1}+J_D^{\mathsf T}(K_D+iI)^{-1}J_D .
\]
This follows from block inversion and the adjoint product of \(A_E^{-1}\). The correction is zero for an empty exterior or complement. With \(T_D=J_DJD_g\) and the true spectral projectors \(\Pi_\kappa\) of \(K_D\), set \(t_\kappa(d)=(T_Dd)^{\mathsf T}\Pi_\kappa T_DU^{\mathsf T}v\). The real and phase signed weights are \(1/(1+\kappa^2)\) and \(-\kappa/(1+\kappa^2)\). Retain \(|\kappa|\le\sqrt{b_*}\) in the real part and \(b_*^{-1}<|\kappa|\le b_*\) in the phase. Both omitted weights are bounded by \(b_*^{-1}\) on their omitted sets. Cauchy–Schwarz and the two contractions give the total price \(O(m\mu/b_*)=O(T^{1/4}/G)\). A zero \(\kappa\) has real weight one. The \(K_D\), \(B\), physical \(\Lambda\), and binary or centered compressions are different spectra.

**Inherited R268 shortening.** Put \(S=\{i\in N:-x_b(i)\ge G\theta\}\), \(\varepsilon=T^{-3/2}G^{-2}\), \(P_\varepsilon=\mathbf1_{[0,\varepsilon]}(C_N)\). Then \(\|P_Sj\|\le \sqrt{E_b}/(\eta dG)\) and \(\|P_\varepsilon P_Nj\|\le\sqrt\varepsilon\), including exact zero kernel overlap for \(P_Nj\). For \(z=-2(I_N-P_\varepsilon)P_{N\setminus S}j\), the difference between \(P_Nj\) and its shortened version before the factor \(-2\) is \(P_\varepsilon P_Nj+(I_N-P_\varepsilon)P_Sj\). This accounts for noncommutation. The real-price bound is \(m\mu(2\sqrt{\varepsilon+\|P_Sj\|^2}+\ell/\sqrt n)=O_\eta(T^{1/4}/G)\) at critical energy.

**New R269 replacement.** With \(k=(4C_N)^{-1}_{(\varepsilon,1]}z\) extended by zero and \(x_0=\sqrt\rho\,\mathscr H^{-1/2}V^{\mathsf T}k\),
\[
 U^{\mathsf T}z-x_0=i\rho U^{\mathsf T}k,\qquad
 \|k\|\le\tfrac12(\varepsilon^{-1/2}+\varepsilon^{-1}\|P_Sj\|)
        =O_\eta(T^{3/4}G).
\]
The identity follows from \(R_0|_N=(4C_N-i\rho I_N)^{-1}\), \(4C_Nk=z\), and symmetry of \(R_0\). For the first term, write \(C_N=AA^*\) with \(A=P_N|_{\operatorname{ran}Q_+}\), \(P_Nj=Aj\), and use the singular values of \(A\); the second uses the inverse norm on the same spectral set. The real filtered Schur multiplier is a contraction and so are \(T_D\) and \(U^{\mathsf T}\) in the complex norm. The exact upper price in the bilinear tested difference is \(m\mu\rho\|k\|\|v\|\), hence \(O_\eta(T^{-1/4}/G)\). No shift was removed from the pivot, right input, or phase.

For \(c=j^{\mathsf T}Dj\), \(j_n=P_Nj\), \(\Pi=(P+K)/2\), \(u_e=P_N\Pi e\), and \(a'=\langle j_n,k\rangle,\ b'=\langle u_e,k\rangle,\ c'=\langle j_n,z\rangle\), the five entries are
\[
 V^{\mathsf T}k=(a',-(1+c)a',-a'/\sqrt n,\ 2(1-c)a'-c',\ 2b')^{\mathsf T}.
\]
The first is immediate by support. The second uses \(y=(1-c)j-2j_n\); the third uses \(P_Ne=0\). The fourth follows from \(P_NL_0Qy=2(1-c)j_n-4C_Nj_n\) and \(4C_Nk=z\). For the fifth \(P_NL_0Qq=2P_NQ_+q=2P_N\Pi e\). The complex phase can still come from the exterior solve and the hinge.

Thus \(S_0=m\mu\sum_{|\kappa|\le\sqrt{b_*}}\Re t_\kappa(x_0)/(1+\kappa^2)\) and \(S_\phi=-m\mu\sum_{b_*^{-1}<|\kappa|\le b_*}\kappa\Im t_\kappa(U^{\mathsf T}h')/(1+\kappa^2)\) give the critical signed comparison
\[
 \mathcal E=S_0+S_\phi-m\mu\Im(x_E^{\mathsf T}A_E^{-1}v_E)
     +m\mu(1-c_M)a_v+M'_0+\mathcal A_c+Y_s-Z-E_v .
 \tag{A}
\]
The goal is \([\mathcal E]_+=o(T^{1/4})\), equivalent to \(H=o(T^{1/4})\) on the specified subclass by the absolute prices above and the Lipschitz positive part. There is no further uniform deletion of a part of the true central spectrum in R269.

## Centered marked pivot, its two bound drafts, and the actual prime conditions

Use \(L_c=PL_0P\), \(R_c=(L_cQL_c-i\rho I)^{-1}\) on centered inputs, \(a_m=L_cQq\), \(r=q^{\mathsf T}R_cq\), \(w_a=q^{\mathsf T}R_ca_m\), \(r_a=a_m^{\mathsf T}R_ca_m\), \(k_0=-1/n\), \(d_0=1/\sqrt n\). This is a representation of the same mean because \(\mathcal M=m\mu\rho\Im(h^{\mathsf T}Rw)\). Its whole-mean estimate includes the explicit recentering constant in (A).

Put \(t=\rho/4\), \(F=Q_+P_NQ_+\) on the full plus space, \(w_0=Q_+e\), \(V_t=-it(F-itI)^{-1}\), \(\alpha=j^{\mathsf T}V_tj\), \(\omega=j^{\mathsf T}V_tw_0\), \(s=|\alpha|>0\), and \(W=|\omega|/s\). The plus-space spectral terms give \(V_t^*V_t=\Re V_t\), \(\Re\alpha>0\), and \(|\omega|^2\le\Re\alpha\le s\le1\). With \(r_B=j_{N^c}^{\mathsf T}R_0j_{N^c}\), \(r_N=j_n^{\mathsf T}R_0j_n\), \(D_*=r_B\alpha+r_N\), \(\xi_B=j_{N^c}^{\mathsf T}R_0e\), and \(\beta=j_n^{\mathsf T}R_0v\) (embedded coordinate vectors), the inherited boundary identities are
\[
 4r_N=1-\alpha,\qquad 4r_B=1+(i/t-1)\bar\alpha,\qquad
 \rho D_*=t(1-s^2)+is^2,\qquad
 \xi_B=i\bar\omega/\rho,\qquad |\beta|^2\le-\Im\alpha/(16t).
\]
The binary block on \(N^c\) is \(-4(I_{N^c}-P_{N^c}Q_+P_{N^c})\). Transporting the two block inverses through \(P_NQ_+\) and \(P_{N^c}Q_+\) gives the first, second and fourth identities, and the third follows by substitution. The last is Cauchy–Schwarz and singular-value transport on \(N\).

Let \(A_n=P_N|_{\operatorname{ran}\Pi}\), \(C_n=A_nA_n^{\mathsf T}\), \(F_c=A_n^{\mathsf T}A_n\), \(w_c=\Pi e\), \(R_n=(C_n-itI_N)^{-1}\), and \(\widehat r=w_c^{\mathsf T}(F_c-itI)^{-1}w_c\). Here \(C_N=C_n+j_nj_n^{\mathsf T}\). The rank-one inverse gives \(\alpha^{-1}=1+j_n^{\mathsf T}R_nj_n\) and \(\omega/\alpha=d_0-j_n^{\mathsf T}R_nu_e\), using \(P_Nw_0=u_e+d_0j_n\). The actual complex row and both centering conditions can be checked on this same \(C_n\).

For \(k_b=w_0^{\mathsf T}V_tw_0\) and \(z_c=w_0-(\omega/\alpha)j\), \(V_tz_c\perp j\). Its projected equation gives \(V_tz_c=-it(F_c-itI)^{-1}w_c\), so \(k_b-\omega^2/\alpha=-it\widehat r\). At positive real shift the minimizer of the corresponding real quadratic in the constant coefficient is characterized by the same centering condition and has value \(w_c^{\mathsf T}(F_c+tI)^{-1}w_c\). These are full forms. Each restricted band uses its own operator's projectors. From the positive binary block inverse and the centered correction,
\[
 \rho r=\frac{i\bar k_b-t}{1+it}
       +\frac{\alpha\bar\omega^2}{t(1-s^2)+is^2}.
\]
The two errors in replacing the first term by \(i\bar k_b\) and the coefficient of \(\bar\omega^2\) by \(-i/\bar\alpha\) are bounded by \(O(t)\) and \(t/s^3\), respectively. This proves
\[
 |r+\overline{\widehat r}/4|\ll 1+W^2/s .
 \tag{B}
\]
The real part of \(\widehat r\) uses the positive density \(\lambda/(\lambda^2+t^2)\), and its full imaginary part uses \(t/(\lambda^2+t^2)\), including zero. Keep \(X=\sqrt\rho|r|\) and \(\widehat X=\sqrt\rho|\widehat r|/4\) with their full imaginary mass.

The extent of inheritance is as follows.

- The accepted R267 pivot and exact marked cancellation are the source of the scalar and matrix identities. Its weaker-than-fixed-mass premise \(s\ge cT^{-1/6}\) came with a signed middle moment. The accepted R268 positive band uses the full-plus residual \(z_c\), the band \((sT^{-5/2}G^{-2},T^{-1/2}/(s^2G))\), clipped to \([0,1]\), and error \(O_c(s\sqrt T G)\) in the \(\psi(X)^2\)-weighted square, \(\psi(x)=x/(1+x^2)\). The accepted R268 refinement uses \(s\ge cT^{-1/2}\), the terminal trial, \(\zeta=\Pi\delta_b/c_-\), and a centered band \((T^{-5/2}G^{-2},(TG)^{-1})\). In that range \(W=O_c(1)\) follows from the orbit, with no extra overlap hypothesis: \(w_0=(\mu/c_-)j+P_{+}b_n+\zeta\), where \(P_+=Q_+\) and \(b_n=-P_N A_-/c_-\) is embedded, gives \(|\omega/\alpha-\mu/c_-|\ll T^{-1/4}/\sqrt{s}\) by \(V_t^*V_t=\Re V_t\) and \(F\Re V_t=-t\Im V_t\). Its whole-mean bound is \(O_c(G^{-1}(s^{-1/2}+\psi(X)\sqrt{[-\Re r]_+}))\). In particular \(|r|=o(T^{5/6}G^{4/3})\) suffices under its mass premise, by \(\psi^2[-\Re r]_+\le\rho|r|^3\). R269 has no extra small- or large-\(|r|\) premise.
- The bound **centered-plus marked-band draft** already contains the exact constrained forms, (B) with its fixed/general overlap errors, the rank-one constant formula and real minimization, and the \(s\)-dependent fixed real marked band \((sT^{-5/2}G^{-2},T^{-1/2}/(sG))\) at \(s\ge cT^{-1/6}\). The high band is bounded by the reciprocal upper endpoint, the low band by its upper endpoint divided by \(t\) times the full imaginary part. Weighting by \(\psi^2\) gives the stated \(O(s\sqrt T G)\) on both. The scalar-transfer error \(O(s^{-2})\) fits this scale. The draft also has the \(s\ge cT^{-1/2}\), bounded-\(W\) alternative, then the determinant with \(1+W^2\) retained under \(T^{-1/2}G^{-2}=o(s)\). Its fixed real marked source uses upper endpoint \(T^{-1/2}/G\). The trial \(\|b_n\|^2=O(\sqrt T)\) and the actual \(\zeta\) tail reduce the upper endpoint to \((TG)^{-1}\). The restriction to strictly positive bulk and its two source prices already appear in this draft.
- The bound **two-velocity spectral-tests draft** already substitutes the outgoing negative velocity for the mass premise at the \(\mu^2/s\) scale, splits off the small-\(\mu\) branch, keeps the \(\mu\)-weighted determinant bound, and proposes the weighted positive-bulk moment on the same centered compression. Its two finite rows use these actual sources. The study's extra centered result is the hinge-specific row and the signed receiver pairing with the two further spectral cuts. Together with the real-input replacement these are advances beyond the draft formulas. They give conditional spectral savings, without a new uniform prime arithmetic estimate for \(s\), \(r\), or the velocity moment. The inherited root column bound is only used for the stated marked nondegeneracy.

For the original R267 signed moment, the outer tail above \(T^{-1/2}/(sG)\) in absolute eigenvalue has absolute real moment at most \(s\sqrt T G\). The inner tail up to \(sT^{-5/2}G^{-2}\) is bounded by that endpoint divided by \(\rho\) times \(\Im r\). With \(\psi(X)^2\), this also costs \(O(s\sqrt T G)\), since \(X^3/(1+X^2)^2\) is bounded. In the R268 full-plus positive transfer the residual norm obeys \(\|z_c\|^2=O(s^{-1})\), giving the same outer price at its larger upper endpoint. The low price uses the full positive resolvent filter and the scalar transfer error \(O(s^{-2})=O_c(s\sqrt T)\). For the bound centered-plus draft's fixed real marked source, the norm is at most one, so its upper endpoint can use \(T^{-1/2}/(sG)\). At \(s\ge cT^{-1/6}\), the argument difference for \(\psi(X)\) and \(\psi(\widehat X)\) is \(O(\sqrt\rho/s^2)\). Where both arguments are of that order, the product with the marked real form costs \(O(\rho/s^6)=o(s\sqrt T G^2)\); elsewhere the weights are comparable. This checks the change of full pivot in the draft's little-oh condition and does not identify the spectral projectors in the two forms.

In the centered-plus draft the constant resolvent expectation equals
\(\inf_{u\in\operatorname{ran}\Pi}(\|u\|^2+t^{-1}\|P_Nu-j_n\|^2)\) by the normal equations. The trial \(-\Pi f/\mu\) costs at most \(\mu^{-2}(\|\Pi f\|^2+t^{-1}\|P_N\delta_b\|^2)\). At critical energy the second term can have scale \(\mu^{-2}T^{3/2}G^2\), so the trial by itself supplies no claimed uniform mass bound. The draft's further depth restriction holds with the true \(C_n\) fixed:
\[
 \|(C_n+tI)^{-1/2}P_Sj\|^2\le t^{-1}\|P_Sj\|^2
       \le 4T^2G^2 E_b/(\eta^2 d^2G^2)=O_\eta(\sqrt T).
\]
The triangle inequality preserves the \(o(\sqrt T G^2)\) test and the \(O(\sqrt T)\) version on replacing \(j_n\) by \(P_{N\setminus S}j\). Only the source is restricted. The logarithmic test also pays \(\lambda\ge T^{-1/2}/G\) for the constant at \(O(\sqrt T G)\). These gains leave the shallow low-spectrum constant estimate open on actual primes.

### Mass condition and actual negative velocity

On the negative coordinates \((f+x_b)/2=0\), including terminal ties. The exact outgoing identity \(\Pi f=(f+x_b)/2+\delta_b-\mu j\) gives
\[
 (C_n+tI)^{-1/2}(\delta_n-\mu j_n)
       =(C_n+tI)^{-1/2} A_n\Pi f,\qquad
 \|(C_n+tI)^{-1/2} A_n\Pi f\|\le\sqrt{E_b+4}.
\]
By quadrant positivity in \(\alpha^{-1}\), and
\(1/(\lambda+t)\le(\lambda+t)/(\lambda^2+t^2)\le2/(\lambda+t)\) on \([0,1]\),
\(s^{-1}\asymp1+\|(C_n+tI)^{-1/2}j_n\|^2\).
With \(B_T=\sqrt T G^2\) and \(a_T=\mu^2/(sB_T)\), the reverse triangle inequality yields
\[
 D_-=\|(C_n+tI)^{-1/2}\delta_n\|^2=o(B_T)\quad\Longleftrightarrow\quad a_T\to0 .
 \tag{C}
\]
Here the additive norm error is \(O(T^{1/4})\), and \(\mu=O(1)\). For \(\mu\asymp1\), (C) has the centered-plus draft's logarithmic lower rate \(T^{-1/2}G^{-2}=o(s)\); (C) itself needs no positive lower bound on \(\mu\). At \(\lambda\ge L_2=(TG)^{-1}\) the squared cost is \(O(\sqrt T G)\) using the inherited actual outgoing speed \(O(T^{-1/4})\). The exact zero condition is \(\|\mathbf1_{\{0\}}(C_n)\delta_n\|^2=o(T^{-3/2})\), since \(tB_T=T^{-3/2}/4\). The projection there is exactly \(\mu\mathbf1_{\{0\}}(C_n)j_n\). It is independent of the vanishing zero weight in the positive velocity transfer.

### Hinge row, determinant, and all multiplied errors

On the branch \(\mu<T^{-1/4}\sqrt G\,a_T^{1/4}\), use \(z=Rw\), \(\|z\|\le1/\rho\) and \(\|N_1^2z\|\le1\) in the earlier contraction interpolation with \(k=\lceil\rho^{-1/2}\rceil\). The bound \(|h^{\mathsf T}Rw|\ll\rho^{-3/4}\) gives a whole-mean price \(O(T^{1/4}a_T^{1/4})\). On the other branch \(\epsilon_s=\sqrt\rho/s\le\sqrt{a_T}=o(1)\). The genuine column estimate gives \(|x_b(0)|=O(1)\) from \(Kf=x_b+2\delta_b,\ f\ge0,\ j^{\mathsf T}f=2\mu,\ \|\delta_b\|\ll T^{-1/4}\), so \(\ell,2-\ell\gg1\) and \(c_-=(f(0)-x_b(0))/2\asymp1\).

The inherited exact marked matrix has rows \((A_m,\ell r)\), \((\ell(r_a-k_0),A_m)\), where \(A_m=1+\ell w_a\). It follows by testing the resolvent identity for \(L=L_c+\ell qq^{\mathsf T}\) in the variables \(q^{\mathsf T}Rw,\ q^{\mathsf T}QLRw\). Its right entries are \(g_1=-\xi_B\beta/D_*\), \(g_2=a_m^{\mathsf T}R_cw\). The inherited mixed and diagonal entries are
\[
\begin{aligned}
 w_a&=-(1+i\rho r)/2+i|\omega|^2/(2\rho D_*),\\
 r_a-k_0&=-i\rho\bar r-\rho^2\Re r/2
       +|\omega|^2/(2D_*)+i\bar\alpha\omega^2/(2\rho|D_*|^2).
\end{aligned}
\]
The centered correction to the two binary boundary coordinates is \(D_*^{-1}\bigl(\begin{smallmatrix}-\alpha&-1\\-1&4r_B-1\end{smallmatrix}\bigr)\). In the marked row \(a_m=P(I-DQ)e+d_0y\), the \(d_0\) boundary term cancels the \(d_0y\) correction. Since \(v\) is supported on \(N\), the remaining centered correction against \(v\) is \(-[\bar\omega+(4r_B-1)\omega]\beta/(2D_*)\). The negative block of \((I-DQ)e\) is \(2(u_e+d_0j_n)\). Applying the rank-one inverse to it gives the binary direct term \(u_e^{\mathsf T}R_nv/2+2(\omega/\alpha)\beta\). Combining these using \(4D_*/\alpha=4r_B+1/\alpha-1\) proves the new exact row
\[
 g_2=\tfrac12 u_e^{\mathsf T}R_nv+\frac{\omega/\alpha-\bar\omega}{2D_*}\,\beta .
 \tag{D}
\]

Let \(L_*=1+W^2,\ X=\sqrt\rho|r|,\ P_r=[-\Re r]_+\), and \(\Delta=A_m^2-\ell^2 r(r_a-k_0)\). The real part of \(i|\omega|^2/(2\rho D_*)\) is comparable to \(W^2\) when \(\epsilon_s=o(1)\), and the imaginary part is \(O(\epsilon_s^2 W^2)\). Since \(\rho|r|\le1\) and \(\Im r\ge0\), this yields \(\Re A_m\asymp L_*\), \(|A_m|\ll L_*\), and \(|\Im A_m|\ll\sqrt\rho X+\epsilon_s^2L_*\). The three errors in \(r_a-k_0+i\rho\bar r\) are bounded by \(O(\rho^2|r|+|\omega|^2/|D_*|+s|\omega|^2/(\rho|D_*|^2))=O(\rho L_*/s)\). The sign in the leading product is \(+i\ell^2X^2\), and
\[
 \Delta=(\Re A_m)^2+i\ell^2X^2+o(L_*^2+X^2),\qquad
 |\Delta|\gg L_*^2+X^2 .
\]
Indeed the marked error is \(O(\epsilon_s L_*X)\), and the error replacing \(A_m^2\) by \((\Re A_m)^2\) uses the displayed imaginary bound. This proof allows \(W\) to grow. The identity \(\|R_ca_m\|^2=\Im r_a/\rho\) gives \(|g_2|\ll\sqrt{L_*/s}+\sqrt{P_r}\). These bounds use the full complex \(r,\alpha,\omega\), with no projection of their imaginary mass.

With \(D_u=(r_B\omega+r_N\bar\omega)/D_*\) and \(D_z=2r_N\xi_B/D_*\) the left row, after cancellation of the explicit \(d_0q\) term in \(h\), becomes
\[
 h^{\mathsf T}Rw=-2r_B\beta/D_*-\ell\,
 \frac{(D_u A_m-D_z\ell(r_a-k_0))g_1+(D_z A_m-D_u\ell r)g_2}{\Delta}.
\]
The bounds \(|D_u|\ll W,\ |D_z|\ll W/s,\ |g_1|\ll W/\sqrt{\rho s}\) follow directly from the boundary formulas. After multiplication by \(m\mu\rho\), the direct row and the two \(g_1\) terms cost \(O(\mu/(G\sqrt s))\). For the latter, bound \(|r_a-k_0|\ll\sqrt\rho X+\rho L_*/s\) and use \(W^2\le L_*\) and \(L_*X/(L_*^2+X^2)\le1/2\). In the \(D_zA_mg_2\) term the two parts cost \(O((\mu/G)\epsilon_s/\sqrt s)\) and \(O((\mu/G)\rho^{1/4}/s)\), respectively. The second follows from \(\sqrt{P_r}\le\rho^{-1/4}\sqrt X\) and \(WL_*\sqrt X/(L_*^2+X^2)=O(1)\).

Taking absolute values at \(g_2\) in the remaining term, the \(\sqrt{L_*/s}\) part is also \(O(\mu/(G\sqrt s))\) because \(\chi(X)\sqrt{L_*}\) is bounded. This recovers the centered-plus draft's bound \(G^{-1}O(s^{-1/2}+\chi(X)\sqrt{P_r}+\rho^{1/4}/s)\) under its logarithmic mass premise and the velocity draft's bound with \(\mu\) in the multiplier on the nontrivial branch. The exact left-row cancellation removes the need for the drafts' additional \(O(m\mu/\sqrt n)\) allowance for the tested root contribution. Even if that allowance is used, it is \(O(T^{-1/2})\). With \(W=O(1)\) the weighted residual is bounded using \(\psi(X)\), and at \(s\ge cT^{-1/2}\) one has \(\rho^{1/4}/s=O_c(1)\), giving the centered-plus draft's earlier bounded-ratio alternative.

The retained complex coefficient is
\[
 K_*=\frac{m\mu\rho\,\ell^2D_u r}{2\Delta},\qquad
 |K_*|\ll(\mu/G)\chi(X),\qquad \chi(x)=\frac{Wx}{L_*^2+x^2}.
\]
The correction in (D) has size \(O(W\sqrt\rho/s^{3/2})\) before multiplication by the remaining coefficient. Its multiplied cost is \(O((\mu/G)\epsilon_s/\sqrt s)\), since \(W\chi(X)=O(1)\). This checks the residual scale including its \(s\) dependence. Together the errors prove
\[
 \mathcal M=\Im(K_*u_e^{\mathsf T}R_nv)+
 O\!\left(\frac{\mu}{G\sqrt s}(1+\epsilon_s^{1/2})\right).
 \tag{E}
\]
The error is \(O(T^{1/4}\sqrt{a_T}(1+a_T^{1/4}))\) under (C). The bound in the velocity draft instead takes an absolute value in the residual marked moment before the hinge pairing. The exact sign and phase in (E) provide the new alternative.

### Positive outgoing velocity and the restricted signed projections

Set \(A_-=(f-x_b)/2\), \(b_n=-P_NA_-/c_-\), \(B^\circ=\{i\ne0:x_b(i)>0\}\), and \(\xi=\Pi P_{B^\circ}\delta_b/c_-\). From \(\Pi\delta_b=\Pi A_-\) and the actual terminal partition,
\[
 \xi=(1-\delta_b(0)/c_-)w_c-A_n^{\mathsf T}(b_n+\delta_n/c_-).
\]
Each \(A_n^{\mathsf T}\) source costs at most its negative-coordinate input norm in \(R_nA_n\), including on every spectral band and after taking either real or imaginary part, since \(\|R_n C_n\|\le1\). The squared costs are \(O(\sqrt T)\) for \(b_n\) and \(O(T^{-1/2})\) for \(\delta_n/c_-\). The root velocity has weighted squared cost \(O(\sqrt T G)\) because \(\|R_nA_nw_c\|^2=\Re\widehat r\), \(\chi(X)^2|\widehat r|\ll\rho^{-1/2}\), and \(|\delta_b(0)|^2=O(T^{-1/2})\). The bound with \(X\) follows from (B) and the bounded rational functions \(\chi(X)^2X,\chi(X)^2L_*\) on the nontrivial branch. The bound with \(\widehat X\) follows directly. After square roots and multiplication by \(\mu/G\), the total source change is \(O(T^{1/4}/\sqrt G)\).

Let \(L_1=T^{-5/2}G^{-2}\), \(L_2=(TG)^{-1}\), and \(J_m=(L_1,L_2)\) clipped to \([0,1]\). The low band including \(L_1\) for \(w_c\) is bounded by \((L_1/t)\Im\widehat r\) before weighting. The high band including \(L_2\) for \(\xi\) is bounded by \(\|\xi\|^2/L_2\) using \(\|\xi\|\ll T^{-1/4}\). Both weighted squares are \(O(\sqrt T G)\), including the source transfer to \(\xi\) on the low band. By singular values, the actual positive test is
\[
 \mu^2\chi(\widehat X)^2\|\mathbf1_{J_m}(C_n)R_nA_n\xi\|^2
 =\mu^2\chi(\widehat X)^2\int_{J_m}\frac{\lambda}{\lambda^2+t^2}\,d\nu_\xi(\lambda)
 =o(B_T).
 \tag{F}
\]
The measure on the right is for \(F_c\). Exact zero contributes zero because of \(A_n\), regardless of the imaginary mass at zero in the pivots. The prefactor substitution is valid for this little-oh criterion: \(X/L_*\) and \(\widehat X/L_*\) differ by \(O(\epsilon_s)\). Away from that small range the weights are comparable. Inside it, \(|\widehat r|\ll L_*/s\) and the weighted marked product is \(O(\mu^2\rho/s^3)=o(B_T)\) by (C); the triangle inequality adds at most \(O(\mu^2\sqrt T)\) for the trial-source changes. In particular an additive error in substituting \(P_r\) by \(\Re\widehat r/4\) costs \(O(\mu^2/s)=o(B_T)\) after weighting. These comparisons justify the norm test only. Equation (E) keeps the original \(K_*\). A norm activity payment permits the inherited homogeneous velocity substitution at its tested norm scale since \(t^{-1/2}\|Y\|=o(T^{1/4}G)\). A smooth scalar on \(w'\) alone supplies no such estimate.

For \(b(J)=v^{\mathsf T}\mathbf1_J(C_n)R_nA_n\xi\), let
\[
 L_R=\max(L_1,tT^{-1/6}),\qquad U_I=\min(L_2,(t^2/(TG))^{1/3}),\qquad
 b_{\rm cut}=\Re b(J_m\cap(L_R,\infty))+i\Im b(J_m\cap(-\infty,U_I)).
\]
A reversed interval is empty. On the real part, at \(w_c\) the squared density is \(\lambda^3/(\lambda^2+t^2)^2\), bounded relative to \(t/(\lambda^2+t^2)\) by \((\lambda/t)^3\). Up through \(tT^{-1/6}\) the \(\chi(X)^2\)-weighted cost is \(O(T^{-1/2}/\sqrt\rho)=O(\sqrt T G)\). Transfer to \(\xi\) by the same source estimate on that band. For the imaginary part at \(\xi\), the squared density is \(\lambda t^2/(\lambda^2+t^2)^2\le t^2/\lambda^3\) against \(\nu_\xi\). At and above \((t^2/(TG))^{1/3}\) the cost is \(O(TG\|\xi\|^2)=O(\sqrt T G)\). Since \(v\) is real, scalar real and imaginary parts pair with the corresponding real vectors. These estimates apply to the genuine compression on each actual prime subject to (C). The retained endpoints gain factors asymptotic in order to \(T^{1/3}\) and \((TG)^{2/3}\), respectively. This gives narrower intervals and a subcritical discarded cost. It supplies no bound on the retained signed sum on a prime sequence. Precisely,
\[
 \mathcal M=\Im(K_*b_{\rm cut})+
 O\!\left(T^{1/4}\left[\sqrt{a_T}(1+a_T^{1/4})+G^{-1/2}\right]\right)
 \tag{G}
\]
on the nontrivial branch of (C), with the small-\(\mu\) convention of setting the retained contribution to zero and paying \(O(T^{1/4}a_T^{1/4})\). This reduction needs no (F). The norm condition (F) implies \(|\Im(K_*b_{\rm cut})|=o(T^{1/4})\) by contraction and the prefactor comparison. The signed criterion can exploit intermode cancellation and cancellation against the other physical ledger terms. Under both velocity conditions the remaining test is \([\mathcal A_c+Y_s-Z-E_v]_+=o(T^{1/4})\), including any unpaid matching activity.

The calculations for the physical mean use the genuine critical orbit, actual outgoing step, terminal mask, and hinge receiver. The visit and activity hypotheses govern the proposed joint first-tail test. No prime-uniform bound for the retained low negative spectrum, positive-bulk moment, or joint signed score follows from the stated speed and energy estimates.

## Finite prime evidence

The checks below independently use a unitary complex Fourier matrix with integer quadratic residues and both full-coordinate exact-input orbits. I reuse the exact bound R267 independent numerical block as a base and extend its two-prime loop, without importing a frozen study checker for the independent calculation. It evaluates the two original smooth weights, both signed activity streams and both smooth remainders, the marked forms and Schur correction, and isolates the actual finite projectors by strict outward ball comparisons. The finite joint comparison in (A) drops the R265 remainders until they are included explicitly. R269 uses the full inverse on restricted exteriors. The independent base also checks the finite obstruction to compressing or deleting inverse information at the original cuts.

| \(p\) | \(H\) | \(\mathcal A_c\) | \(Z\) | \(E_v\) | Root \(Y_s\) | Bulk \(Y_s\) |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | 0.2864357072 | −0.0023572311 | 0.4682103558 | −0.9183849281 | −0.00174995 | 0.01732485 |
| 181 | 0.0020063711 | 0.0530862977 | 0.3703864572 | −0.3514107002 | −0.00027899 | 0.01817223 |

Generator 2 and \(\eta=119/1000\) give \(T=3,5\), supports \(\{3,23\}\) and \(\{26,64\}\), and strictly negative charged cold visits. The central window contains every index, so \(e_{\rm time}=0\). Both normalized supports are full, the Gram cut discards one direction, the original full-\(B\) cut keeps two, and the sole \(\kappa\simeq0.03163580,0.00859419\), respectively, is retained in the real sector and paid in the phase sector. The R268 depth deletion strictly lowers the real score on these inputs and the subsequent small-spectrum deletion raises it, with rank one deleted per even binary block. Their combined price is quantitative.

At the original inputs and including the signed remainders, the two full-\(B\)-cut exterior excesses are \(+0.51832900,+0.09449418\). Applying that cutoff after compressing \(B\) instead gives \(-1.17209162,-1.13605519\). Compressing the perturbation coefficient first is a different operation and gives positive excess in both rows. This reproduces the inherited obstruction at its finite scope.

| \(p\) | R268 shortened real | R269 zero-shift real | Change | Bound \(m\mu\rho\|k\|\) | (A) | (A) with signed remainders |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | 1.133225391 | 1.133298175 | \(+7.278421210\times10^{-5}\) | 0.209209 | 0.122468593 | −0.0404399003 |
| 181 | 1.024231822 | 1.024389732 | \(+1.579099835\times10^{-4}\) | 0.288586 | −0.068754670 | −0.1124741610 |

The corresponding shortened finite comparisons before the zero-shift change and with those remainders are \(-0.0405126845,-0.1126320710\). These are exterior-restricted signed comparisons. The physical values of \(H\) require the unrestricted inverse, phase, and input, with the errors as above. Thus the finite signs do not settle (A) asymptotically.

| \(p\) | \(s\) | Full \(D_-\) | \(D_-\) below \(L_2\) | Weighted positive norm square | Same weight on \(|b(J_m)|^2\) |
|---:|---:|---:|---:|---:|---:|
| 53 | 0.4318663588 | 0.009170300943 | 0.007251091347 | \(2.510012504\times10^{-7}\) | \(1.516283492\times10^{-7}\) |
| 181 | 0.3496997772 | 0.014873924884 | 0.013156064265 | \(2.014106568\times10^{-5}\) | \(3.852583390\times10^{-6}\) |

The centered even negative blocks have dimensions \(6,21\) and are positive definite. The actual middle ranks are \(1,5\), all survive the finite real cut and none the imaginary cut. The discarded imaginary pairings are \(0.0007755381,0.0184858913\). The new signed contributions are positive, \(0.0001370063,0.0007114480\), while the physical means are negative, \(-0.0140480396,-0.0062779261\). The zero-shift score changes and the imaginary pairings are nonzero, so these finite cuts are priced replacements. The weighted receiver square is strictly smaller than the norm square here. Neither finite block rules out exact zero modes on other primes or establishes the conditional premises uniformly. The independent calculation also checks both drafts' displayed finite quantities with absolute tolerance \(6\cdot10^{-13}\).

## Walsh model scope and open energy branches

The bound R268 audit supplies the five-cell reflection-model inputs at \(q=2^k\), \(n=2q^2\), including the eventual mask and the restricted reflection determinant \(\det R_B=-(1-1/\sqrt2)/(2\sqrt q)+O(q^{-3/2})\). The two nontrivial full-plus eigenvalues of \(F\) come from the complementary Gram products. The larger tends to \(3/4\) from the limiting nonzero column \((1/\sqrt2,-1/2)^{\mathsf T}\). The determinant squared divided by the large eigenvalue gives \(\lambda_q\sim(1-1/\sqrt2)^2/(3q)\), with the third eigenvalue one. The small vector on the positive block tends to \((1,\sqrt2)^{\mathsf T}/\sqrt3\); lifting by \(Q_+/\sqrt{1-\lambda_q}\) gives constant and marked overlaps each tending to \(1/\sqrt3\). At \(tq\to0\) this gives \(|\alpha|/(tq)\to(1-1/\sqrt2)^{-2}\), \(\omega/\alpha\to1\), and the borderline \(s\asymp T^{-1/2}G^{-2}\). Orthogonality to \(j\) forces a centered unit vector to have a fraction at least \(1/3+o(1)\) of its mass on the gapped complement of the small line. The centered model \(F_c\) has a uniform lower bound, and the model positive marked and velocity middle bands are eventually empty. The nonzero \(C_n\) lines then give an \(O(1)\) contribution to \(j_n^{\mathsf T}R_nj_n\). From \(\alpha^{-1}=1+j_n^{\mathsf T}R_nj_n\), the exact zero mass at \(j_n\) is asymptotic to \(t/s\sim(1-1/\sqrt2)^2/q\). This verifies the draft's constant obstruction and its velocity interpretation when \(\mu\asymp1\). It uses the inherited model orbit inputs and places no lower bound on any prime velocity or constant atom.

The inherited Walsh obstruction to one Taylor insertion is distinct. Under its model activity, drift and debit assumptions for \(0<\eta<\sqrt2-1\), the true small line is of order \(T^{-3}\), the binary small lines are opposite of order \(q^{-1}\), and the even-filter divided difference between them vanishes. The inherited diagonal insertion bound \(O((\rho/q^{-1})^2)\) after multiplication by \(m/T^{1/4}\) is \(O(q^{-1/6}G^{-4})\). The resulting opposing normalized excess signs concern that model substitution. The two finite prime compression examples concern their specified inverse and input substitutions, and neither model conclusion refutes the prime target.

Below critical energy \(H\le\sqrt{E_b}\) gives \(o(T^{1/4})\) when \(E_b=o(\sqrt T)\). The higher-energy branch \(\sqrt T\ll E_b\le8T\) retains the original radii and comparison in the table. The critical R269 depth and velocity payments have been checked at \(E_b\asymp\sqrt T\). The growing branch and the ordinary prime Lovász theta limit remain open.

## Receipts, dependence and ranked next test

The mission and brief bind 16 reference lines plus the coordinator digest. Both supplements are in the study prompt as unreviewed inputs to the one assigned lane \(\texttt{schur-two-velocity-tests}\). The before snapshot, separate dependency assessment and preserved hold agree on the inherited negative-tail question. The snapshot lists no same-batch shared candidate IDs or active parallel route, even though the mission continues the existing \(\texttt{cand:delayed-window-negative-tail}\). The recorded comparison supports a single dependency-linked continuation. Other alternatives' timing and overlap are unknown. The archived hold records prior plan state and the export records assignment scope. The launch evidence comes from the exact bound CLI and rollout first turns. I matched the manifest prompt digests directly to user messages in those turns.

| Recorded event on 2026-11-29 | UTC |
|---|---|
| R268 scoped agent acceptance | 13:26:55.216173 |
| Before snapshot captured | 13:29:33.074198 |
| Study requested | 13:31:02.072172 |
| Study CLI start observed | 13:31:02.234168 |
| Study rollout task started | 13:31:04.023 |
| Study rollout task completed | 13:43:49.856 |
| Blind turn requested | 13:44:19.490588 |
| Blind CLI start observed | 13:44:19.704547 |
| Blind rollout task started | 13:44:21.203 |
| Blind rollout task completed | 13:45:44.823 |

The study thread is 01a22780-7e80-7672-ac5f-10a8d9eac579, with exit zero recorded in the manifest. Its final CLI message matches the rollout and names the three verified output digests. The blind thread is 01a2278c-a9b8-7561-8260-bd3747ce4191, with zero tool calls in that first turn. Its final text matches the frozen prefix. The current audit follows that frozen stage. The pre-dispatch comparison was recorded before the study request. These records establish the documented dependency and chronology, with no inference of mathematical precedence.

**Rank 1.** On fixed-\(\eta\) genuine critical primes with honest empty visits and the matching activity payment, test the upper sign of (A) on the original true receiver. It couples the three-scalar real input to the full Schur solve and genuine central annulus with the original smooth weights, phase, diagonal, positive constant, baseline, full signed debit and any unpaid activity. On subsequences satisfying (C), use the equivalent joint test with \(\Im(K_*b_{\rm cut})+\mathcal A_c+Y_s-Z-E_v\) under the small-\(\mu\) convention of (G). This remains one test of the same target. A uniform \(o(T^{1/4})\) upper bound settles that subclass. A strictly positive normalized limsup of the full excess on qualifying primes violates it there. No dispatch was made.

## Replay commands

Run from the isolate root under zsh, using Python 3.12.11, python-flint 0.9.0, NumPy 2.3.5 and SciPy 1.16.3. The frozen report gives these five numerical commands. R265, R266, R267 and R269 matched byte for byte here. The frozen R268 invocation stops in \(\texttt{check_inputs()}\) because the R268 mission and brief required by that older guard are absent from the R269 bound package. Run the lines individually if replaying all four available comparisons after that failure.

~~~sh
set -o pipefail
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-265-smooth-mean-rank-correction-check.py | cmp - research/paley-265-smooth-mean-rank-correction-prime.jsonl
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-266-gram-resonant-weights-check.py | cmp - research/paley-266-gram-resonant-weights-prime.jsonl
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-267-signed-schur-annulus-check.py | cmp - research/paley-267-signed-schur-annulus-prime.jsonl
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-268-schur-positive-marked-band-check.py | cmp - research/paley-268-schur-positive-marked-band-prime.jsonl
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-269-schur-two-velocity-tests-check.py | cmp - research/paley-269-schur-two-velocity-tests-prime.jsonl
shasum -a 256 research/gpt-schur-two-velocity-tests-269.md research/paley-269-schur-two-velocity-tests-{check.py,prime.jsonl}
~~~

The separate R268 numerical-body replay below also matched byte for byte. It checks the R269-bound source hash, elides only the unavailable historical input guard in memory, and makes no changes to any bound file. This comparison verifies reproduction of the numerical output within the R269 binding. The original R268 source gate retains the scope of its own audit.

~~~sh
set -o pipefail
/Users/lyuyuwei/Paley/.venv/bin/python -B - <<'PY' | cmp - research/paley-268-schur-positive-marked-band-prime.jsonl
from pathlib import Path
from hashlib import sha256
p = Path("research/paley-268-schur-positive-marked-band-check.py").resolve()
raw = p.read_bytes()
assert sha256(raw).hexdigest() == "1a3f74314398f25766cddd3143c13d0ae63e19c271b372d8bbaf5ecc5ed00516"
source = raw.decode("utf-8")
assert source.count("\ncheck_inputs()\n") == 1
body = source.replace("\ncheck_inputs()\n", "\n", 1)
exec(compile(body, str(p), "exec"), {"__name__":"__main__", "__file__":str(p)})
PY
~~~

Run the three independent Python blocks from the isolate root without extracting files. The first needs the exact manifest-bound receipt paths. The numerical block only uses the local binding. The final block checks UTF-8 and math delimiters and prints the audit SHA-256.

~~~sh
/Users/lyuyuwei/Paley/.venv/bin/python -B - <<'PY'
import re
from pathlib import Path
p = Path("audit-269.md")
blocks = re.findall(r"^~~~python\n(.*?)^~~~$", p.read_text(encoding="utf-8"), re.M|re.S)
assert len(blocks) == 3
for number, code in enumerate(blocks, 1):
    exec(compile(code, f"{p}:block-{number}", "exec"), {"__name__":"__main__"})
PY
shasum -a 256 audit-269.md
~~~

### Binding and recorded receipts

~~~python
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import re

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def bind(obj):
    if isinstance(obj, list):
        for item in obj:
            bind(item)
    if isinstance(obj, dict):
        if {"path", "sha256"} <= obj.keys():
            assert digest(obj["path"]) == obj["sha256"], obj["path"]
        else:
            for key, value in obj.items():
                if key != "prompt":
                    bind(value)

manifest = read("coordination/round-269-inflight.json")
bind(manifest)
study, = manifest["lanes"]
review = manifest["independent_review"]
blind = review["blind_stage"]
mission = "\n".join(Path(study[k]["path"]).read_text(encoding="utf-8") for k in ("mission","brief"))
refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission, re.M)
assert len(refs) == len(dict(refs)) == 16
for path, expected in refs:
    assert digest(path) == expected, path
coordinator = re.search(r"^Coordinator record: (.+)\nRecord SHA-256: ([0-9a-f]{64})$", mission, re.M)
assert coordinator.groups() == (manifest["coordinator"]["path"], manifest["coordinator"]["sha256"])
before = read(manifest["shared_obligations_before"]["path"])
pre = read(manifest["pre_dispatch_dependency_assessment"]["path"])
hold = read(manifest["preserved_hold"]["path"])
assert hold["decision"] == "hold" and not hold["next_calls"]
assert before["coordinator_sha256"] == coordinator[2]
assert before["call_ids"] == [study["call_id"]]
assert before["candidate_ids_by_call"] == {study["call_id"]: []}
assert before["comparison_status"] == "assessed"
assert before["comparison"] == pre["comparison"] and "cand:delayed-window-negative-tail" in pre["comparison"]
assert before["known_shared"] == pre["known_shared"] == [] and not pre["active_routes"]
assert study["events_local"] == study["final_events"]["path"]
assert blind["events_local"] == blind["events"]["path"]

def utc(t):
    return datetime.fromtimestamp(t, timezone.utc)

def receipt(info, expected_thread, started, completed):
    cli = [json.loads(line) for line in Path(info["events_local"]).read_text(encoding="utf-8").splitlines()]
    start, = [row for row in cli if row["type"] == "thread.started"]
    assert start["thread_id"] == expected_thread
    assert cli[-1]["type"] == "turn.completed" and sum(row["type"]=="turn.completed" for row in cli)==1
    assert all(row["type"] != "turn.failed" for row in cli)
    messages = [row["item"]["text"] for row in cli if row["type"] == "item.completed"
                and row["item"].get("type") == "agent_message"]
    first = []
    with Path(info["rollout_local"]).open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            first.append(row)
            if row["type"] == "event_msg" and row["payload"].get("type") == "task_complete":
                break
    assert first[0]["type"] == "session_meta" and first[0]["payload"]["id"] == expected_thread
    lo, hi = [row for row in first if row["type"]=="event_msg" and
              row["payload"].get("type") in ("task_started","task_complete")]
    assert [x["payload"]["type"] for x in (lo,hi)] == ["task_started","task_complete"]
    assert lo["payload"]["turn_id"] == hi["payload"]["turn_id"]
    assert (lo["timestamp"], hi["timestamp"]) == (started, completed)
    assert messages[-1].strip() == hi["payload"]["last_agent_message"].strip()
    payloads = [row["payload"] for row in first if row["type"] == "response_item"]
    calls = [item for item in payloads if item.get("type", "").endswith("_call")]
    candidates = [c["text"] for item in payloads if item.get("role")=="user"
                  for c in item.get("content",[]) if "text" in c]
    prompts = [s for s in candidates if any(sha256(text.encode("utf-8")).hexdigest() ==
               info["prompt"]["sha256"] for text in (s,s+"\n",s.rstrip()+"\n"))]
    prompt, = prompts
    when = (utc(info["requested_utc_epoch"]), utc(info["thread_started_observed_utc_epoch"]),
            datetime.fromisoformat(started), datetime.fromisoformat(completed))
    assert when[0] < when[1] < when[2] < when[3]
    print(expected_thread, *(x.isoformat() for x in when), "recorded tool calls", len(calls))
    return when, messages, calls, prompt

st, messages, calls, prompt = receipt(
    study, study["codex_thread_id"], study["actual_started_utc"], study["actual_completed_utc"])
assert study["execution"] == study["codex_thread_id"] and study["exit_code"] == 0
assert study["final_report_digest_confirmed"] and calls
for item in (study["report"], *study["output_artifacts"]):
    assert item["sha256"] in messages[-1]
for draft in ("round-269-two-velocity-spectral-tests.md", "round-268-centered-plus-marked-band.md"):
    assert draft in prompt and any(path.endswith(draft) for path, _ in refs)
bt, messages, calls, _ = receipt(
    blind, review["codex_thread_id"], blind["started_utc"], blind["completed_utc"])
assert not calls and len(messages) == 1 and blind["zero_tool_calls_verified"]
assert messages[0].strip() == Path("blind-assessment.md").read_text(encoding="utf-8").strip()
blind_cli = [json.loads(line) for line in Path(blind["events_local"]).read_text(encoding="utf-8").splitlines()]
assert all(row.get("item",{}).get("type") in (None,"agent_message","error") for row in blind_cli)
accepted = read(manifest["accepted_checkpoint"]["path"])["accepted_at_utc"]
assert datetime.fromisoformat(accepted) < datetime.fromisoformat(before["captured_at_utc"]) < st[0]
assert st[-1] < bt[0]
print("17 mission and coordinator references, artifacts, bound first turns and blind prefix verified")
~~~

### Independent outward numerical check

The extension reuses the independent full-coordinate DFT and ball-arithmetic program in the exact mission-bound R267 audit. It checks R265–267 listed quantities at the base tolerance and extends the same two-prime loop for the R269 data. Precision is 768 bits. Identity residuals must contain zero and have absolute upper bound below \(10^{-45}\), scalar radii are below \(10^{-45}\), and interval comparisons use the published outward intervals. The displayed supplemental draft numbers are compared with absolute tolerance \(6\cdot10^{-13}\) and zero relative tolerance. All cutoff comparisons are strict at these finite inputs. The Walsh conclusions above are algebraic consequences of the bound model parameters. This finite program concerns genuine primes.

~~~python
from hashlib import sha256
from pathlib import Path
import re
from textwrap import indent

base = Path("research/gpt-independent-audit-267.md").read_bytes()
assert sha256(base).hexdigest() == "8a7bd209a8d6568b6b33e2961f021aca77f481ee109fa63048de9a4e8a46273d"
blocks = re.findall(r"^\x60{3}python\n(.*?)^\x60{3}$", base.decode("utf-8"), re.M|re.S)
assert len(blocks) == 2 and "for p, wanted in" in blocks[-1]
extension = r"""
def saved(round_id):
    path, = Path("research").glob(f"paley-{round_id}-*prime.jsonl")
    row, = [rj for rj in map(json.loads,path.read_text(encoding="utf-8").splitlines()) if rj["p"] == p]
    return row

def norm2(x):
    return sum(abs(z)*abs(z) for z in x.entries())

def real_form(x, solve):
    return dot(x,solve*x)

def band(spec, lower, upper):
    assert all((lam < lower or lam > lower) and (lam < upper or lam > upper) for lam,_ in spec)
    return [(lam, pr) for lam,pr in spec if lower < lam < upper]

row268, row269 = saved(268), saved(269)
assert row269["ordinary_support"] == wanted and row269["T"] == T
N = [k for k in range(1,n) if Nblock[k,k] == 1]
reps = [k for k in N if k <= n//2]
assert set(N) == set(reps) | {(-k)%n for k in reps}
emb = M([[1/arb(1 if k == n//2 else 2).sqrt() if row in (k,(-k)%n) else 0
          for k in reps] for row in range(n)])
nc = len(reps)
Ineg = eye(nc)
check(emb.transpose()*emb,Ineg)
Pi = plus-j*j.transpose()
Cn = emb.transpose()*Pi*emb
CN = emb.transpose()*plus*emb
jn,dn,vn = (emb.transpose()*vec for vec in (j,delta,v))
check(CN,Cn+jn*jn.transpose())
wc,w0 = Pi*e,plus*e
ue = emb.transpose()*wc
Rn = shifts(Cn,t)
check(alpha,1/(1+pair(jn,Rn,jn)))
check(omega/alpha,d0-pair(jn,Rn,ue))
Fc = Pi*Nblock*Pi
rhat = pair(wc,shifts(Fc,t),wc)
Vplus = -i*t*Rplus
kmark = pair(w0,Vplus,w0)
check(kmark-omega**2/alpha,-i*t*rhat)
check(rho*r,(i*kmark.conjugate()-t)/(1+i*t)
      +alpha*omega.conjugate()**2/(t*(1-abs(alpha)**2)+i*abs(alpha)**2))
realsolve = (Fplus+t*ident).inv()
realcoef = pair(j,realsolve,w0).real/pair(j,realsolve,j).real
check(pair(w0-realcoef*j,realsolve,w0-realcoef*j).real,real_form(wc,(Fc+t*ident).inv()))
check(real_form(jn,(Cn+t*Ineg).inv()),
      norm2(Pi*emb*(Cn+t*Ineg).solve(jn))+t*norm2((Cn+t*Ineg).solve(jn)))
check(Pi*f[b],(f[b]+x[b])/2+delta-mu*j)
check(dn-mu*jn,emb.transpose()*Pi*f[b])
Gneg = (Cn+t*Ineg).inv()
negative = real_form(dn,Gneg)
constant_test = real_form(jn,Gneg)
assert real_form(dn-mu*jn,Gneg) < norm2(f[b])
s_c = abs(alpha)
Wratio = abs(omega/alpha)
Xhat = rho.sqrt()*abs(rhat)/4
pref = (mu*Wratio*Xhat/((1+Wratio**2)**2+Xhat**2))**2
g2full = pair(am,Rc,w)
root_pair = pair(ue,Rn,vn)
check(g2full,root_pair/2+(omega/alpha-omega.conjugate())*beta/(2*Dstar))
du,dz = (rB*omega+rN*omega.conjugate())/Dstar,2*rN*xi/Dstar
g1 = -xi*beta/Dstar
det = pivot.det()
full_row = yv-ell*((du*Am-dz*ell*(ra-k0))*g1+(dz*Am-du*ell*r)*g2full)/det
check(full_row,pair(h,R,w))
Kstar = m*mu*rho*ell**2*du*r/(2*det)
cminus = (f[b][0,0]-x[b][0,0])/2
Aminus = (f[b]-x[b])/2
bn = -emb.transpose()*Aminus/cminus
vel = Pi*(ident-Nblock-e*e.transpose())*delta/cminus
check(Pi*delta,Pi*Aminus)
check(vel,(1-delta[0,0]/cminus)*wc-Pi*emb*(bn+dn/cminus))
src = emb.transpose()*vel
check(norm2(Rn*C(ue)),rhat.real)
L1,L2 = 1/(arb(T)**arb("2.5")*G**2),1/(T*G)
Lr,Ui = max(L1,t/arb(T)**(arb(1)/6)),min(L2,(t*t/(T*G))**(arb(1)/3))
cen = spectral(Cn)
assert all(lam > 0 and (lam < L2 or lam > L2) for lam,_ in cen)
low_negative = sum(norm2(pr*dn)/(lam+t) for lam,pr in cen if lam < L2)
middle = band(cen,L1,L2)
real_band = band(cen,Lr,L2)
imag_band = band(cen,L1,Ui)
def restricted_pair(selected):
    return sum((dot(vn,pr*src)/(lam-i*t) for lam,pr in selected),acb(0))
b_mid = restricted_pair(middle)
b_cut = acb(restricted_pair(real_band).real,restricted_pair(imag_band).imag)
pos_norm = pref*sum(norm2(pr*src)/(lam*lam+t*t) for lam,pr in middle)
pos_receiver = pref*abs(b_mid)**2
assert 0 < pos_receiver < pos_norm and mean < 0 < (Kstar*b_cut).imag
assert b_mid.imag > 0 and b_cut.imag.is_zero()
assert (nc,len(middle),len(real_band),len(imag_band)) == tuple(
    row269[key] for key in ("even_negative_dimension","even_mid_rank","real_rank","imaginary_rank"))

# Independent inclusion of both inherited real-input deletions, then zero shift.
depth_cut = G*theta
assert all(-x[b][k,0] < depth_cut or -x[b][k,0] > depth_cut for k in N)
deep = [k for k in N if -x[b][k,0] > depth_cut]
assert row268["deep_sites"] == deep
deep_vec = col(j[k,0] if k in deep else 0 for k in range(n))
deep_n = emb.transpose()*deep_vec
assert norm2(deep_vec)*depth_cut**2 < norm2(x[b])
assert real_form(deep_n,Gneg) < norm2(deep_n)/t
eps = 1/(arb(T)**arb("1.5")*G**2)
binary = spectral(CN)
assert all(lam > 0 and (lam < eps or lam > eps) for lam,_ in binary)
binary_low = [pr for lam,pr in binary if lam < eps]
assert len(binary_low) == row269["even_low_uncentered_rank"] == 1
assert norm2(binary_low[0]*jn) < eps
survive = [(lam,pr) for lam,pr in binary if lam > eps]
z_negative = -2*sum((pr*(jn-deep_n) for _,pr in survive),col([0]*nc))
k_negative = sum((pr*z_negative/(4*lam) for lam,pr in survive),col([0]*nc))
check(4*CN*k_negative,z_negative)
assert norm2(k_negative).sqrt() < (eps**(-arb("0.5"))+norm2(deep_n).sqrt()/eps)/2
k,z_phys = emb*k_negative,emb*z_negative
aa,bb,cc = dot(jn,k_negative),dot(ue,k_negative),dot(jn,z_negative)
c = dot(j,D*j)
cols3 = col([aa,-(1+c)*aa,-d0*aa,2*(1-c)*aa-cc,2*bb])
check(V.transpose()*k,cols3)
static_input = rho.sqrt()*C(ih*cols3)
check(U.transpose()*C(z_phys)-static_input,i*rho*U.transpose()*C(k))
def real_score(lift):
    return m*mu*((jw*C(lo)*lift)[0,0]*tz).real/(1+kc**2)
pre_score = real_score(U.transpose()*C(z_phys))
new_score = real_score(static_input)
static_price = m*mu*rho*norm2(k).sqrt()*norm2(v).sqrt()
real_original = m*mu*(tx*tz).real/(1+kc**2)
deep_loss = real_score(U.transpose()*C(-2*deep_vec))
assert real_original-deep_loss < pre_score < real_original
assert 0 < new_score-pre_score < static_price
assert abs(pre_score-real_original) < m*mu*norm2(hp-z_phys).sqrt()
overlap(real_original,row268["intervals"]["real_schur"])
overlap(deep_loss,row268["intervals"]["deep_real"])
ex_no_remainders = pre_score+const+baseline+short+Ac+Ys-Z-Ev
short_finite = ex_no_remainders+eo+ei
overlap(short_finite,row269["finite_short_with_inherited_remainders"])
assert short_finite < 0 and short_finite+new_score-pre_score < 0

# The original full-B cut and the finite compression-first shortcut differ.
compressed_cut = M(5,5)
for lam,proj in spectral(lo*B*lo):
    assert abs(lam) < bstar or abs(lam) > bstar
    if abs(lam) < bstar:
        compressed_cut += proj
wrong_excess = common+const+baseline-m*mu*pair(xe,Di*C(compressed_cut),ze).imag
assert wrong_excess < 0 < common+const+baseline+exterior_cut
overlap(wrong_excess,saved266[p]["intervals"]["compressed_with_inverse_cut_excess"])
hh = sum((proj*lam.sqrt() for lam,proj in gh),M(5,5))
glo = C(lo*hh*coeff*hh*lo)
thlo = C(lo*ih*Gtest.real*ih*lo)
first_coeff = glo*(C(I5)+(thlo+i*C(I5))*glo).inv()
coeff_excess = common+const+baseline-m*mu*pair(xp,first_coeff,zp).imag
assert coeff_excess > excess > 0
overlap(coeff_excess,saved266[p]["intervals"]["coefficient_first_excess"])

values = dict(H=H,energy=norm2(x[b]),mu=mu,constant_mass=s_c,
              constant_test=constant_test,negative_test=negative,low_negative_test=low_negative,
              positive_norm_test=pos_norm,positive_receiver_test=pos_receiver,
              band_pair_real=b_mid.real,band_pair_imag=b_mid.imag,
              cut_pair_real=b_cut.real,cut_pair_imag=b_cut.imag,
              marked_pair_real=root_pair.real,marked_pair_imag=root_pair.imag,
              full_rhs_real=g2full.real,full_rhs_imag=g2full.imag,
              coefficient_real=Kstar.real,coefficient_imag=Kstar.imag,
              mean=mean,retained_velocity_mean=(Kstar*b_cut).imag,
              short_real=pre_score,static_real=new_score,static_change=new_score-pre_score,
              static_cost_bound=static_price,static_signed=ex_no_remainders+new_score-pre_score,
              annulus=Ac,Y_s=Ys,Z=Z,E_v=Ev,short_signed=ex_no_remainders)
assert values.keys() == row269["intervals"].keys()
for name,value in values.items():
    overlap(value,row269["intervals"][name])
draft_cases = {
    53: ("2.174156108112","0.128709511398","2.264935640685","0.009170300943","2.510012503882e-7"),
    181: ("2.497608561252","0.236757930205","2.830121329268","0.014873924884","2.014106567558e-5"),
}
for value,decimal in zip((rhat.real,rhat.imag,1+constant_test,negative,pos_norm),draft_cases[p]):
    assert abs(value-arb(decimal)) < arb("6e-13")
print(p,"R269 outward checks",
      *(value.str(13,radius=False) for value in
        (new_score-pre_score,ex_no_remainders+new_score-pre_score,
         short_finite+new_score-pre_score,negative,pos_norm,(Kstar*b_cut).imag,mean)))
"""
code = blocks[-1].rstrip()+"\n"+indent(extension.strip(),"    ")+"\n"
exec(compile(code, "R267 independent base plus R269 extension", "exec"), {"__name__":"__main__"})
~~~

### UTF-8 and balanced mathematics

~~~python
from pathlib import Path
from hashlib import sha256
import re

raw = Path("audit-269.md").read_bytes()
source = raw.decode("utf-8", errors="strict")
assert raw == source.encode("utf-8") and source.endswith("\n")
assert not source.startswith("\ufeff") and "\ufffd" not in source
assert all(ord(c) >= 32 or c in "\n\t" for c in source)
prose, fence = [], False
for line in source.splitlines():
    if re.fullmatch(r"~~~(?:sh|python)?", line):
        assert fence == (line == "~~~")
        fence = not fence
    elif not fence:
        prose.append(line)
assert not fence
text = "\n".join(prose)
assert prose.count("## Verdict") == 1
assert prose.count("## Receipts, dependence and ranked next test") == 1
assert "$" not in text
tokens = re.compile(r"\\(?:[\[\]()]|(?:begin|end)\{[A-Za-z*]+\})|(?<!\\)[{}]")
stack = []
starts = {r"\(": r"\)", r"\[": r"\]", "{": "}"}
for match in tokens.finditer(text):
    token = match[0]
    if token in starts:
        if token != "{":
            assert not stack
        stack.append(starts[token])
    elif token.startswith(r"\begin"):
        assert stack and stack[0] in (r"\)",r"\]")
        stack.append(token.replace(r"\begin", r"\end", 1))
    else:
        assert stack and stack.pop() == token, (token,text[max(0,match.start()-35):match.end()+35])
assert not stack
print("Strict UTF-8, fences and balanced math delimiters verified")
print(sha256(raw).hexdigest(), " audit-269.md")
~~~
