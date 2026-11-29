# R269 · Two velocity tests for the genuine centered mean

## Verdict

**Hold `cand:delayed-window-negative-tail`.** On the genuine critical branch the binary resolvent acting on the shortened real Schur left input can be evaluated at zero shift. The multiplied price is \(O_\eta(T^{-1/4}/G)\). This gives three real coordinate tests with the full normalized Schur solve intact. It is an additional payment within the R268 real numerator.

For the whole mean, the two proposed velocity criteria are sufficient. Once the negative velocity condition holds, the positive velocity can instead be tested in a single signed pairing against the actual hinge, with different retained intervals for its real and imaginary parts. The negative velocity condition and the remaining joint sign both lack uniform prime estimates. This is the sole investigator's assessment.

## Starting comparison

Fix \(\eta>0\) along primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(d=b-a\), \(m=d-1\), \(I=\{l,\ldots,b-1\}\), and \(s_t=3T\). Both actual trajectories start at zero and iterate \(x\mapsto(x+K\phi(x))/2\) with unit root weight. In \(\phi_i(x)=\sqrt{x_i^2+4w_i}\) the cold bulk floor is zero and the warm bulk floor is \(1/(nT)\). The real symmetric Paley convolution has symbol \(\chi_p(1-g_*^{2k})\) for a primitive root \(g_*\), with \(K^2=P\). Use counting norm, \(j=\mathbf1/\sqrt n\), \(P=I-jj^\mathsf T\), and the outgoing \(\delta_b=x_{b+1}-x_b\). For the warm activation \(c_t=(z_t+\phi^w(z_t))/2\) put \(\theta=\eta d/\sqrt n\). Set \(g_0=0\) and \(g_i=[-x_b(i)-|x_a(i)|-\sum_I c_t(i)-\theta]_+\) off the mark. Take \(H=\|g\|\), \(v=g/H\) (zero for \(H=0\)), \(w=Pv\). Keep
\[
 Z=\theta\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,
 \qquad E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle .
\]
The first subclass has critical energy \(E_b=\|x_b\|^2\asymp\sqrt T\), no strictly positive cold visit to the hinge support during \(I\), and either \(m\|Y\|=o(T^{1/4})\) or the matching smooth scalar activity payment. A partial payment retains all other activity on the same receiver. Other donors may switch. The ledger itself holds on all visits.

Use the terminal bulk signs with minus at ties, and \(M(0)=x_b(0)/\sqrt{x_b(0)^2+4}\). The binary slope \(D\) sets the mark to plus, and \(N\) is its negative bulk block. Write \(C=KPMP,\ A=(I+C)/2,\ \Lambda=(K-PMP)(K+jj^\mathsf T)(K-PMP),\ L_r=r^2(\Lambda^2+r^2I)^{-1}\). Set \(G=\log(2+T),\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2},\ u=\delta_{3T},\ Y=\delta_b-A^T u\), where \(T\) is an exponent. The genuine central sum and activity are
\[
 \mathcal A_c=-m\!\sum_{|i-T/2|\le\sqrt{T\log T},\ 0\le i\le T}
 2^{-T}\binom{T}{i}\langle C^i K L_\tau K u,L_\tau(I-L_\rho)w\rangle,
 \quad Y_s=-m\langle Y,(I-L_\rho)w\rangle .
\]
Write \(f=\phi^0(x_b),\ \mu=j^\mathsf Tf/2,\ h=PMj\). The physical ledger gives
\[
 H=\mathcal A_c+\mathcal M+Y_s-Z-E_v+O(T^{1/4}/G+T^{-5/4}),
 \qquad \mathcal M=m\mu\langle h,L_\rho w\rangle .
\]
R268 shortens the real Schur left input alone to \(-2(I_N-P_\varepsilon)P_{N\setminus S}j\) at \(S=\{i\in N:-x_b(i)\ge G\theta\}\), \(P_\varepsilon=\mathbf1_{[0,\varepsilon]}(P_NQ_+P_N)\), \(\varepsilon=T^{-3/2}G^{-2},\ Q_+=(I+K+jj^\mathsf T)/2\). Its multiplied price is \(O_\eta(T^{1/4}/G)\).

## The shortened real numerator admits a real left input before the normalized solve

Use the R266–268 objects at their original critical cuts. Let \(L_0=Q-D,\ Q=K+jj^\mathsf T,\ R_0=(L_0QL_0-i\rho I)^{-1}\), \(y=PDj,\ q=Pe\), and \(V=[j,y,q,L_0Qy,L_0Qq]\). Set \(\mathscr H=\operatorname{Im}(V^\mathsf TR_0V)\), \(U=\sqrt\rho R_0V\mathscr H^{-1/2}\) on its support, with inverse square root zero on the kernel. Then \(U\) is an isometry on that support. In the normalized active coefficient space take the original range projection \(J\), Gram projection \(D_g=\mathbf1_{(0,T^{3/2}G^2]}(\mathscr H)\), exterior space \(E=\operatorname{ran}(JD_g)\) and \(b_*=T^{3/4}G\) for the original full inverse cut. Write \(B\) for the R266 full real normalized matrix. The Schur solve uses \(A_E=B_{EE}+iI\), coupling \(W_E=B_{ED'}\) on the complementary active space \(D'\), and \(D_{\rm eff}=B_{D'D'}+iI-W_E^\mathsf TA_E^{-1}W_E\). With \(H_D=\operatorname{Im}D_{\rm eff}\), let \(J_D=H_D^{-1/2}W_E^\mathsf TA_E^{-1}\). Use the true spectral projections \(\Pi_\kappa\) of \(H_D^{-1/2}\operatorname{Re}(D_{\rm eff})H_D^{-1/2}\). Thus the correction to the exterior diagonal of the full inverse is \(J_D^\mathsf T\sum_\kappa(\kappa+i)^{-1}\Pi_\kappa J_D\). An empty complementary space gives zero. Set \(T_D=J_D JD_g\), a contraction since \(J_DJ_D^*=I-H_D^{-1}\). These formulas preserve both internal linear marked couplings.

Let \(C_N=P_NQ_+P_N\) on the binary negative coordinates and \(z=-2(I_N-P_\varepsilon)P_{N\setminus S}j\). Coordinate vectors on \(N\) are extended by zero when used in physical space. Define the **real** negative-coordinate vector
\[
 k=(4C_N)^{-1}_{(\varepsilon,1]} z,\qquad
 x_0=\sqrt\rho\,\mathscr H^{-1/2} V^\mathsf T k .
\]
The inverse here acts only above the indicated cutoff. The identity \(R_0|_N=(4C_N-i\rho I_N)^{-1}\) gives, before either exterior projection,
\[
 U^\mathsf Tz-x_0=i\rho U^\mathsf T k,\qquad
 \|U^\mathsf T z-x_0\|\le\rho\|k\|.                              \tag{1}
\]
For \(A=P_N|_{\operatorname{ran}Q_+}\), \(C_N=AA^*,\ P_Nj=Aj\). By singular values, \(\|(C_N)^{-1}_{(\varepsilon,1]}P_Nj\|\le\varepsilon^{-1/2}\). The terminal orbit gives \(\|P_Sj\|\le\sqrt{E_b}/(G\eta d)=O_\eta(T^{-3/4}/G)\). Splitting the input *inside* the same inverse thus costs
\[
 \|k\|\le\tfrac12(\varepsilon^{-1/2}+\varepsilon^{-1}\|P_Sj\|)
 =O_\eta(T^{3/4}G).
\]
Equation (1) and the real sum's contraction \(\sum_{|\kappa|\le\sqrt{b_*}}\Pi_\kappa/(1+\kappa^2)\) give the new multiplied error \(m\mu\rho\|k\|\,\|v\|=O_\eta(T^{-1/4}/G)\). This estimates the complete difference in a bilinear transpose pairing even though the right exterior data and \(T_D\) are complex. The previous depth and low-spectrum prices still apply at their own larger scale.

Only three real scalars enter \(V^\mathsf T k\). Set \(c=j^\mathsf TDj,\ j_n=P_Nj,\ u_e=P_N(Q_+-jj^\mathsf T)e\), \(a'=\langle j_n,k\rangle,\ b'=\langle u_e,k\rangle,\ c'=\langle j_n,z\rangle\). Then
\[
 V^\mathsf T k=(a',-(1+c)a',-a'/\sqrt n,\ 2(1-c)a'-c',\ 2b')^\mathsf T .
\]
Indeed \(y=(1-c)j-2j_n\), \(P_NL_0Q=2P_N Q_+\), and \(4 C_N k=z\). The remaining complex phase can come from the actual exterior solve and the hinge receiver.

For precision, set \(h'=h-(1-j^\mathsf TMj)j\), \(x_E=JD_gU^\mathsf T h',\ v_E=JD_g U^\mathsf Tv\). Write \(t_\kappa(d)=(T_Dd)^\mathsf T\Pi_\kappa T_DU^\mathsf Tv\). The resulting retained scores are
\[
 S_0=m\mu\sum_{|\kappa|\le\sqrt{b_*}}\frac{\operatorname{Re}t_\kappa(x_0)}{1+\kappa^2},
 \quad S_\phi=-m\mu\sum_{b_*^{-1}<|\kappa|\le b_*}
 \frac{\kappa\operatorname{Im}t_\kappa(U^\mathsf Th')}{1+\kappa^2}.
\]
At \(\kappa=0\) the full real numerator survives. The genuine joint excess to bound above at \(o(T^{1/4})\) is
\[
 S_0+S_\phi-m\mu\operatorname{Im}(x_E^\mathsf TA_E^{-1}v_E)
 +m\mu(1-j^\mathsf TMj)\langle j,v\rangle
 +m\mu\rho\operatorname{Im}(h'^\mathsf TR_0v)+\mathcal A_c+Y_s-Z-E_v.       \tag{2}
\]
The R265–268 finite-radius, sector and Gram errors are those of the original comparison. Equation (1) changes the left source of \(S_0\) alone.

## A receiver-specific row of the true pivot

Let \(\Pi=(P+K)/2,\ L_c=K-PDP\), and let \(B^\circ\) be the strictly positive terminal bulk. On the negative coordinates put \(C_n=P_N\Pi P_N,\ A_n=P_N|_{\operatorname{ran}\Pi},\ j_n=P_Nj,\ u_e=P_N\Pi e\). Thus \(A_n A_n^\mathsf T=C_n,\ F_c=A_n^\mathsf TA_n\) and \(C_N=C_n+j_nj_n^\mathsf T\). Write \(t=\rho/4,\ R_n=(C_n-itI)^{-1}\). Identify vectors supported on \(N\) isometrically with their coordinate restrictions. For \(R_c=(L_c Q L_c-i\rho I)^{-1}\) on centered inputs put \(a_m=L_c Qq\). In R267 notation \(\beta=j_n^\mathsf T(4C_N-i\rho I_N)^{-1}v,\ D_*=r_B\alpha+r_N\), where \(r_B=j_{N^c}^\mathsf TR_0j_{N^c},\ r_N=j_n^\mathsf TR_0j_n\). With the boundary data defined below I obtain the exact complex equation
\[
 a_m^{\mathsf T}R_c w=\tfrac12 u_e^{\mathsf T}R_n v+
       \frac{\omega/\alpha-\bar\omega}{2D_*}\,\beta.                 \tag{3}
\]
Its first term uses the actual hinge. The eigenvalue contributions add with their signs before the marked pivot takes an imaginary part.

To derive (3), use \(g'=(I-DQ)e,\ d_0=1/\sqrt n\) and \(a_m=Pg'+d_0y\). The R267 centered correction tested on \(v\) uses \((0,\beta)\) in the two binary coordinates. Its \(d_0\) row at \(g'\) cancels \(d_0\) times the \(y\) row by R267 (8). The remaining correction is \(-[\bar\omega+(4r_B-1)\omega]\beta/(2D_*)\). On \(N\), \(P_Ng'=2u_e+2d_0j_n\). The rank-one inverse gives \(\alpha^{-1}=1+j_n^\mathsf TR_nj_n\) and \(\omega/\alpha=d_0-j_n^\mathsf TR_nu_e\). Indeed transfer through \(P_N Q_+\) gives \(\alpha=1-j_n^\mathsf T(C_N-itI)^{-1}j_n\) and \(\omega=d_0-j_n^\mathsf T(C_N-itI)^{-1}(u_e+d_0j_n)\). Consequently the binary direct term is \(u_e^\mathsf TR_nv/2+2(\omega/\alpha)\beta\). Finally \(4D_*/\alpha=4r_B+1/\alpha-1\), giving (3).

## The centered-plus dependency and the first velocity test

Let \(w_c=\Pi e,\ w_0=Q_+e,\ F=Q_+P_NQ_+\) on the full plus space, \(V_t=-it(F-itI)^{-1}\). The boundary data are \(\alpha=j^\mathsf TV_tj,\ \omega=j^\mathsf TV_tw_0,\ s=|\alpha|>0,\ W=|\omega|/s,\ L_*=1+W^2\). These use the entire spectrum. With \(\widehat r=w_c^\mathsf T(F_c-itI)^{-1}w_c\), the constrained resolvent identity is
\[
 w_0^\mathsf TV_tw_0-\omega^2/\alpha=-it\widehat r .
\]
Indeed \(V_t(w_0-\omega j/\alpha)\perp j\); projecting its equation onto \(\operatorname{ran}\Pi\) and testing against \(w_c\) proves the equality. At real shift \(+t\) the identical constrained solve gives the centered quadratic form by minimizing the full form over the constant coefficient. This identity is for the full form. Each band below uses its stated centered operator. For \(r=q^\mathsf TR_cq\), R268's exact binary scalar expression gives
\[
 |r+\overline{\widehat r}/4|\ll 1+W^2/s .
\]
In detail, with \(k_0'=w_0^\mathsf TV_tw_0\), \(\rho r=(i\bar k_0'-t)/(1+it)+
 \alpha\bar\omega^2/[t(1-s^2)+is^2]\). The difference of the latter coefficient of \(\bar\omega^2\) from \(-i/\bar\alpha\) is at most \(t/s^3\); also \(|k_0'|\le1\). This verifies the phase and normalization of the transfer.

Write \(B_T=\sqrt T G^2\) for the squared test scale. Because \(C_N=C_n+j_nj_n^\mathsf T\), the constant formula above and quadrant positivity give
\[
 s^{-1}=|1+j_n^\mathsf TR_nj_n|\asymp 1+\|(C_n+tI)^{-1/2}j_n\|^2 .
\]
The scalar comparison uses \((\lambda+t)^{-1}\le(\lambda+t)/(\lambda^2+t^2)\le2/(\lambda+t)\), including zero. For \(\delta_n=P_N\delta_b\) the outgoing identity \(Kf=x_b+2\delta_b\) gives \(\Pi f=(f+x_b)/2+\delta_b-\mu j\), hence
\[
 \delta_n-\mu j_n=A_n\Pi f,\qquad
 \|(C_n+tI)^{-1/2}(\delta_n-\mu j_n)\|\le\|f\|=\sqrt{E_b+4}.\tag{4}
\]
The triangle inequality in both directions proves that the first draft condition
\[
 D_-:=\|(C_n+tI)^{-1/2}\delta_n\|^2=o(B_T)                              \tag{5}
\]
is equivalent on critical primes to \(a_T:=\mu^2/(s B_T)\to0\). Here \(\mu=O(1)\) by the critical orbit energy and late speed. No positive lower bound on \(\mu\) enters. The range \(\lambda\ge1/(TG)\) in (5) costs \(O(\sqrt T G)\) by \(\|\delta_b\|\ll T^{-1/4}\). At zero the test requires \(\|\mathbf1_{\{0\}}(C_n)\delta_n\|^2=o(T^{-3/2})\), with the exact identity \(\mathbf1_{\{0\}}\delta_n=\mu\mathbf1_{\{0\}}j_n\). No such atom may be dropped on the strength of the positive marked transfer. The inherited five-cell Walsh constant scale \(s\asymp T^{-1/2}G^{-2}\) illustrates the borderline for \(\mu\asymp1\); this is model evidence only.

## From the determinant to a signed velocity contribution

Assume (5) on a sequence. Where \(\mu<T^{-1/4}\sqrt G\, a_T^{1/4}\), the whole mean costs \(O(T^{1/4}a_T^{1/4})\). To check this directly, for \(z=(\Lambda-i\rho I)^{-1}w\) one has \(\|z\|\le\rho^{-1}\), \(\|(I-C)^2z\|\le1\). Telescoping \(I-C^k\) at \(k=\lceil\rho^{-1/2}\rceil\) gives \(\|(I-C)z\|\ll\rho^{-1/2}\). The actual slope loss gives \(|h^\mathsf Tz|^2\le\|z\|^2-\|Cz\|^2\le2\|z\|\|(I-C)z\|\). Multiply the resulting \(O(\rho^{-3/4})\) bound by \(m\mu\rho\).

On the remaining primes \(\sqrt\rho/s\le\sqrt{a_T}=o(1)\). Put
\[
 X=\sqrt\rho |r|,\quad \widehat X=\sqrt\rho|\widehat r|/4,\quad
 \chi(x)=Wx/(L_*^2+x^2),\quad P_r=[-\operatorname{Re}r]_+ .
\]
Let \(\ell=1-M(0),\ r_a=a_m^\mathsf TR_ca_m,\ k_0=q^\mathsf TQq=-1/n,\ A_m=1+\ell q^\mathsf TR_ca_m\). In the exact marked determinant and left row set
\[
 \Delta=A_m^2-\ell^2r(r_a-k_0),\quad
 D_u=(r_B\omega+r_N\bar\omega)/D_*,\quad D_z=2r_N\xi_B/D_*,
 \quad \xi_B=i\bar\omega/\rho .
\]
The actual prime column bound \(\sqrt n\|Ke\|_\infty=O(1)\), \(f\ge0\), \(\mu=O(1)\), and \(Kf=x_b+2\delta_b\) give \(|x_b(0)|=O(1)\). Thus both \(\ell\) and \(2-\ell\) are bounded below. This supplies the prime marked nondegeneracy for the determinant estimate.

Here are the estimates needed from the centered-plus draft, including their dependence on the boundary ratio. R267 gives \(4D_*=1-s^2+is^2/t\), \(4r_B=1+(i/t-1)\bar\alpha\), \(4r_N=1-\alpha\), \(|\beta|\ll\sqrt{s/\rho}\). Its mixed entry is \(-(1+i\rho r)/2+i|\omega|^2/(2\rho D_*)\). The real part of the last term is comparable to \(W^2\) when \(\sqrt\rho/s=o(1)\). Its imaginary part is \(O((\rho/s^2)W^2)\). In the last row of R267 (9), the error in \(r_a-k_0+i\rho\bar r\) is bounded by the sum of \(\rho^2|r|/2\), \(|\omega|^2/(2|D_*|)\) and \(s|\omega|^2/(2\rho |D_*|^2)\). These give
\[
 \operatorname{Re}A_m\asymp L_*,\quad
 |\operatorname{Im}A_m|\ll\sqrt\rho X+(\rho/s^2)L_*,\quad |A_m|\ll L_*,
 \quad |r_a-k_0+i\rho\bar r|\ll\rho L_*/s .
\]
Here \(\rho|r|\le1\) and \(\operatorname{Im}r\ge0\). Consequently \(\Delta=(\operatorname{Re}A_m)^2+i\ell^2X^2+o(L_*^2+X^2)\) uniformly, since the mixed error is \(O((\sqrt\rho/s)L_*X)\). In particular \(|\Delta|\gg L_*^2+X^2\). Let \(g_1=-\xi_B\beta/D_*,\ g_2=a_m^\mathsf TR_cw\). One has
\[
 |D_u|\ll W,\quad |D_z|\ll W/s,\quad |g_1|\ll W/\sqrt{\rho s},
 \quad |g_2|\le\|R_ca_m\|\ll \sqrt{L_*/s}+\sqrt{P_r}.
\]
The final inequality follows by taking \(\operatorname{Im}r_a/\rho\). The signed row after exact two-by-two inversion is
\[
 h^\mathsf T(\Lambda-i\rho I)^{-1}w=-2r_B\beta/D_*
 -\frac{\ell}{\Delta}
 \{[D_uA_m-D_z\ell(r_a-k_0)]g_1+[D_zA_m-D_u\ell r]g_2\}.             \tag{6}
\]

Retain the following **complex coefficient**, including its sign,
\[
 K_* = \frac{m\mu\rho\,\ell^2D_u r}{2\Delta},\qquad
 |K_*|\ll (\mu/G)\chi(X).
\]
The direct row and both terms at \(g_1\) cost \(O(\mu/(G\sqrt{s}))\) after multiplication by \(m\mu\rho\). Indeed \(|r_a-k_0|\ll\sqrt\rho X+\rho L_*/s\), \(W^2\le L_*\), \(L_*X/(L_*^2+X^2)\le1/2\), and \(m\sqrt\rho\ll1/G\). For the \(D_z A_m g_2\) term, the \(\sqrt{L_*/s}\) part costs \(O((\mu/G)(\sqrt\rho/s)s^{-1/2})\). Its \(\sqrt{P_r}\) part costs \(O((\mu/G)\rho^{1/4}/s)\) by \(\sqrt{P_r}\le\rho^{-1/4}\sqrt X\) and \(WL_*\sqrt X/(L_*^2+X^2)\ll1\). Finally, (3)'s correction to the remaining row is \(O(W\sqrt\rho/s^{3/2})\) before its multiplier. Use \(\chi(X)W\ll1\). We have proved
\[
 \mathcal M=\operatorname{Im}(K_* u_e^\mathsf T R_n v)
   +O\!\left(\frac{\mu}{G\sqrt s}\left[1+
               (\sqrt\rho/s)^{1/2}\right]\right).                      \tag{7}
\]
The error is \(O(T^{1/4}\sqrt{a_T}(1+a_T^{1/4}))\). This identity is for the complete centered physical mean. In (2) the explicit constant, baseline, diagonal and Schur terms together account for that mean to the inherited accuracy.

## Which parts of the two velocity tests survive

Set \(c_-=(f(0)-x_b(0))/2\asymp1,\ A_-=(f-x_b)/2,\ b_n=-P_N A_-/c_-\), and let \(\xi=\Pi P_{B^\circ}\delta_b/c_-\). The centered-plus activation identity \(\Pi\delta_b=\Pi A_-\) gives
\[
 \xi=(1-\delta_b(0)/c_-)w_c-A_n^\mathsf T(b_n+\delta_n/c_-),
 \qquad \|b_n\|\ll T^{1/4},\quad \|\xi\|\ll T^{-1/4}.                 \tag{8}
\]
Thus a trial source of the form \(A_n^\mathsf T b'\) in \(R_n A_n\) costs at most \(\|b'\|\), since \(\|R_n C_n\|\le1\). This holds on every band and for each real or imaginary part. The squared unweighted cost is \(O(\sqrt T)\) for the negative activation and \(O(T^{-1/2})\) for the negative-coordinate velocity. Also
\[
 \|R_n A_n w_c\|^2=\operatorname{Re}\widehat r,\qquad
 \chi(X)^2 |\widehat r|\ll 1/\sqrt\rho .
\]
For the latter use \(|\widehat r|\ll |r|+L_*/s\) and \(\chi(X)^2X\ll1,\ \chi(X)^2 L_*\ll1\). The same bound at \(\widehat X\) follows directly. The actual root velocity costs \(O(\sqrt T G)\) in the weighted square since \(|\delta_b(0)|^2\ll T^{-1/2}\). Multiplication by \(\mu/G\) **after taking square roots** prices these three source changes at \(O(T^{1/4}/\sqrt G)\) in the mean.

Let \(L_1=T^{-5/2}G^{-2},\ L_2=(TG)^{-1},\ J_m=(L_1,L_2)\), with cuts intersected with \([0,1]\). At \(\lambda\le L_1\), the full squared transfer for \(w_c\) has integrand \(\lambda/(\lambda^2+t^2)\le(L_1/t)t/(\lambda^2+t^2)\) against its \(F_c\)-spectral measure. Using the full imaginary part in \(\widehat r\) gives weighted cost \(O(\sqrt T G)\); transfer this price to \(\xi\) by (8). At \(\lambda\ge L_2\) the velocity bound pays \(\|\xi\|^2/L_2=O(\sqrt T G)\). Hence the second draft condition
\[
 \mu^2\chi(\widehat X)^2\|\mathbf1_{J_m}(C_n)R_n A_n\xi\|^2=o(B_T)      \tag{9}
\]
suffices together with (5) for \(|\mathcal M|=o(T^{1/4})\). The norm equals the proposed positive \(\lambda/(\lambda^2+t^2)\) moment by singular values, including annihilation of the exact zero singular space by \(A_n\). All atoms still enter the full pivots.

To check the prefactor in (9), the two arguments divided by \(L_*\) differ by \(O(\sqrt\rho/s)\). Outside a fixed multiple of this size the values of \(x/(1+x^2)\) at those normalized arguments are comparable. Inside it \(|\widehat r|\ll L_*/s\), and the product \(\mu^2\chi(X)^2|\widehat r|\ll\mu^2\rho/s^3=o(B_T)\), by (5) and \(\sqrt\rho/s=o(1)\). The analogous bound holds at \(\widehat X\). For the substituted source (8) adds at most \(O(\mu^2\sqrt T)\) to these upper bounds up to an absolute constant. This verifies the substitution for the little-o condition. Mere comparability of the two arguments would not justify substituting one coefficient into the signed identity (7).

There is a further price *inside* the proposed middle band. For a Borel set \(J'\) write
\[
 b(J')=v^\mathsf T\mathbf1_{J'}(C_n)R_n A_n\xi,\quad
 L_R=\max\{L_1,tT^{-1/6}\},\quad U_I=\min\{L_2,(t^2/(TG))^{1/3}\}.
\]
An interval with reversed endpoints is empty. Define the complex number
\[
 b_{\rm cut}=\operatorname{Re} b\big(J_m\cap(L_R,\infty)\big)
        +i\operatorname{Im}b\big(J_m\cap(-\infty,U_I)\big).
\]
The low real-part squared transfer at \(w_c\) has integrand \(\lambda^3/(\lambda^2+t^2)^2\). Relative to the imaginary marked-resolvent density \(t/(\lambda^2+t^2)\), its ratio is at most \((\lambda/t)^3\). Thus up to \(tT^{-1/6}\) its \(\chi(X)^2\)-weighted square costs \(O(T^{-1/2}/\sqrt\rho)=O(\sqrt T G)\). Apply (8) on the very same band. The high imaginary-part squared transfer at \(\xi\) has density \(\lambda t^2/(\lambda^2+t^2)^2\le t^2/\lambda^3\). Above \((t^2/(TG))^{1/3}\) its square costs \(O(TG\|\xi\|^2)=O(\sqrt T G)\). The endpoint inequalities include equality in the paid sectors. These bounds survive the final pairing with \(v\), since \(v\) is real and \(\|v\|\le1\). They keep the full coefficient in (7). Asymptotically the lower real cutoff gains a factor of order \(T^{1/3}\) and the upper imaginary cutoff decreases by a factor of order \((TG)^{2/3}\).

On the branch of (7) this proves
\[
 \mathcal M=\operatorname{Im}(K_* b_{\rm cut})
      +O\!\left(T^{1/4}\left[\sqrt{a_T}(1+a_T^{1/4})+G^{-1/2}\right]\right).       \tag{10}
\]
On the small-\(\mu\) branch define the retained contribution to be zero and use the earlier \(O(T^{1/4}a_T^{1/4})\) price. This is a conditional signed replacement on primes satisfying (5), with **no** assumption (9). One may combine it directly with the original annulus and debit. A sufficient second condition implied by (9) is \(|\operatorname{Im}(K_* b_{\rm cut})|=o(T^{1/4})\) on the nontrivial branch. It only sees the component tested by the actual hinge and the actual phase of the marked solve. The weighted square — or an absolute value before summing modes — can lose both cancellations.


## Exact-input finite enclosures

The two prime rows use generator 2, \(\eta=119/1000\), and the critical cut prescription at their finite \(T\). Every entry below rounds an outward enclosure stored in the output. Both true hinges have strictly negative cold visits throughout \(I\). Their ordinary supports are \(\{3,23\}\) and \(\{26,64\}\). Both central binomial windows contain every index. The retained Schur phase sector happens to be empty in these rows since \(|\kappa|<1/b_*\). The full inverse and the original phase condition were used to determine this.

| Prime | \(T\) | R268 shortened real score | Real score after (1) | Change | Complete expression (2) |
|---:|---:|---:|---:|---:|---:|
| 53 | 3 | 1.133225391 | 1.133298175 | +0.00007278421 | +0.122468593 |
| 181 | 5 | 1.024231822 | 1.024389732 | +0.00015790998 | −0.068754670 |

The finite bound \(m\mu\rho\|k\|\) in (1) is 0.209209 and 0.288586, respectively. One eigenvalue of the even uncentered negative compression lies below the R268 cutoff in each row. Before (1), the shortened joint expressions are +0.122395809 and −0.068912580. Adding the two signed R265 inner and outer remainders to those expressions gives −0.0405126845 and −0.1126320710. The same remainders apply after (1) with the displayed change added. These latter comparisons concern the retained exterior terms at finite cuts. The recomputed physical hinge norms are 0.2864357072 and 0.0020063711. Quantitative Schur, exterior and input-replacement errors matter here. The signs of individual finite comparisons give no normalized limsup.

| Prime | Full negative test (5) | Negative test below \(L_2\) | Positive norm test (9) | Same weight on \(\lvert b(J_m)\rvert^2\) |
|---:|---:|---:|---:|---:|
| 53 | 0.009170300943 | 0.007251091347 | 2.510012504 × 10⁻⁷ | 1.516283492 × 10⁻⁷ |
| 181 | 0.014873924884 | 0.013156064265 | 2.014106568 × 10⁻⁵ | 3.852583390 × 10⁻⁶ |

The centered even negative blocks have dimensions 6 and 21, each positive definite at these inputs. Their middle bands have ranks 1 and 5. All these modes survive the finite real-part cut and none survive the finite imaginary-part cut. The discarded imaginary parts of \(b(J_m)\) are +0.0007755381 and +0.0184858913. The full marked pair \(u_e^\mathsf TR_nv\), the row \(g_2\), and both parts of \(K_*\) are enclosed separately in the output. In particular the retained \(\operatorname{Im}(K_* b_{\rm cut})\) is positive, +0.0001370063 and +0.0007114480, whereas the exact physical means are −0.0140480396 and −0.0062779261. This rules out exact deletion of the priced terms in these finite rows. Neither finite row establishes the asymptotic premises.

## Remaining estimate and ranked proposal

**Rank 1.** Test the sign of (2) on the original fixed-\(\eta\), critical, honest-empty-visit sequence with matching smooth activity payment. Its real left data now need only \((a',b',c')\) on the actual negative mask. Keep the phase, compressed diagonal, constant, baseline, original smooth endpoints and any unpaid signed activity. On subsequences satisfying (5), (10) permits the same sign test with \(\mathcal A_c+Y_s+\operatorname{Im}(K_* b_{\rm cut})-Z-E_v\), with the stated small-\(\mu\) convention. This gives a way to test annular cancellation even when the positive velocity norm has not been paid. A uniform upper bound of \(o(T^{1/4})\) for the corresponding excess settles this subclass. A strictly positive normalized limsup of the full excess on qualifying primes violates the bound there.

The draft's two velocity hypotheses together pay the entire centered mean, including its explicit recentering constant internally. Under both hypotheses the remaining estimate is exactly \([\mathcal A_c+Y_s-Z-E_v]_+=o(T^{1/4})\) up to the inherited subcritical prices. The size of (5), including its possible zero atom, and the signed estimate are still open on primes. In the inherited five-cell model the small full-plus line has a constant overlap bounded away from zero and the rest of the spectrum is bounded below. A unit vector perpendicular to the constant therefore has a uniformly positive fraction of its mass away from that line. This explains how the centered marked band can be empty while the constant test is borderline in that model.

At \(E_b=o(\sqrt T)\) the hinge bound \(H\le\sqrt{E_b}\) applies. For \(\sqrt T\ll E_b\le8T\) keep \(\rho=T^{-5/2}G^{-2},\ \rho_0=T^{-7/2}G^{-4},\ \gamma=T^{3/2}G^4,\ b_*=T^{7/8}G\) and its own original comparison. The critical branch retains \(\rho_0=T^{-3}G^{-4}\) for the separately priced smaller-radius outgoing score. The critical velocity and depth estimates above use \(E_b\asymp\sqrt T\). The growing-energy branch and the ordinary prime Lovász theta limit remain open. This report proposes no dispatch.

## Arithmetic, replay and hashes

Run from the repository root under zsh. The R269 script hashes both exported mission files and verifies all 17 coordinator, research and supplementary references, including both drafts. It reconstructs both actual trajectories in the orthonormal even inversion basis. The square root of the orbit size converts a common coordinate into its counting-norm coordinate; the warm square-root floor and the hinge threshold carry the corresponding multiplicities. Integer trial division and modular powers verify primality and the generator. Integer Legendre symbols and a ball-enclosed cosine DFT construct the actual real convolution.

The computation uses Python 3.12.11 and python-flint 0.9.0 at 1024-bit Arb/Acb precision, without random inputs. Rump eigenvalue enclosures for real symmetric matrices are ordered by binary64 and then separated by interval checks. Lagrange polynomials give the projectors; every tested cutoff is separated at these primes. The program checks the true centered mean against the full normalized inverse, the two-by-two row against the physical resolvent, both sides of (1), the three real columns, the sign masks and signed ledger. Equality residuals must contain zero and have absolute upper bound below \(10^{-40}\). Newly evaluated scalars have radii below \(10^{-40}\) before 16-significant-digit outward printing. Intersections with previously printed intervals use those intervals' own uncertainties. The finite expression with inherited remainders is printed separately with 14 significant digits. These enclosures concern the orbits from exact prime inputs.

~~~sh
set -eu
set -o pipefail
.venv/bin/python -B research/paley-265-smooth-mean-rank-correction-check.py | cmp - research/paley-265-smooth-mean-rank-correction-prime.jsonl
.venv/bin/python -B research/paley-266-gram-resonant-weights-check.py | cmp - research/paley-266-gram-resonant-weights-prime.jsonl
.venv/bin/python -B research/paley-267-signed-schur-annulus-check.py | cmp - research/paley-267-signed-schur-annulus-prime.jsonl
.venv/bin/python -B research/paley-268-schur-positive-marked-band-check.py | cmp - research/paley-268-schur-positive-marked-band-prime.jsonl
.venv/bin/python -B research/paley-269-schur-two-velocity-tests-check.py | cmp - research/paley-269-schur-two-velocity-tests-prime.jsonl
shasum -a 256 research/gpt-schur-two-velocity-tests-269.md research/paley-269-schur-two-velocity-tests-{check.py,prime.jsonl}
~~~

| New artifact | SHA-256 |
|---|---|
| paley-269-schur-two-velocity-tests-check.py | e29b6e5dce00b7c149278ca96b57847b769fa921a4f0630e927c6a1a782c0171 |
| paley-269-schur-two-velocity-tests-prime.jsonl | e723eb8a6164f8e6ad9f3ba429c65933bb04d280914c636302451329c2364a53 |

The delivery message gives the SHA-256 of the final report bytes alongside both companion hashes.
