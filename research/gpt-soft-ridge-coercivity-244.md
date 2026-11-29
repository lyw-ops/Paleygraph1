# R244 soft scalar pairing and the root-overlap defect

The genuine R243 soft ridge minima have an exact two-sign scalar pairing with an explicit weighted mixed-root term. At the polynomial stationary floor \(0<\tau\le T^{-8}\), the other terms are \(O(T^{-3/2})\) uniformly. The strict R236 pointwise absorption is stable under this defect. The requisite weighted mixed-root estimate stays open. [R244 mission](../coordination/missions/round-244/soft-ridge-coercivity.md)

## Definitions

Use eligible primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\tfrac12\log(4T+1)\), and \(I=[t_*-1/16,t_*]\). Set \(r=e^{-2t}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), \(\delta=\rho/\alpha\), and \(\gamma=1-1/n\). Take the actual positive-floor family from R242 at \(\omega_0=1\) and \(\omega_i=\tau/n\) in the bulk, with \(\tau\) fixed in width. Write \(u,A_s,w,x_s,g,a_s,b_s,E_s,E\) as in R242, where here \(b_s=a_s^2\), \(E=E_++E_-\), and \(x_s=P_s A_s\) is a vector. Put \(J_0=jj^{\mathsf T}\), \(P_s=(I-J_0+sK)/2\), and \(e=e_0\). Use the genuine soft masks \(C_s\), ridge minima \(m_s\), minimizers \(v_s\), inverse probes \(f_s\), harmonic corrections \(z_s\), and observations \(\mathcal D_s,\mathcal Z_s\) of R242. The vector \(\ell\) is \(\omega_i/u_i\) on the bulk and zero at the root. In particular \(C_++C_-=I-ee^{\mathsf T}\) and \(C_+C_-=\operatorname{diag}_{i\ne0}(\omega_i/u_i^2)\). Throughout all bounds are uniform in \(t,p,\tau\) on the stated schedule.

Let \(S_s=\rho^2 m_s/(\kappa r^2)\) be exactly the R243 coefficient and define the nonnegative scalars
\[
 \chi_s=\frac{S_s}{1+(r/\rho)S_s},\qquad
 d_s=r\alpha+m_s,\qquad
 \Theta=\langle C_+C_- f_+,f_-\rangle .
\]
Here \(1-r\chi_s/\rho=r\alpha/d_s\). R242 (4) gives \(S_s=O(1+E)\) for \(0<\tau\le T^{-8}\), using \(g,a_s\asymp1\), \(\lambda_s m_s=g^2 S_s/(4\kappa b_s)\), and \(E=O(T)\). Thus \(d_s\asymp r\) and \(1-r\chi_s/\rho\gtrsim1\). There is no top-energy premise. [R242 state and fit equations](gpt-soft-damping-all-amplitudes-242.md) · [R243 proxy](gpt-thin-floor-hard-transport-243.md#transport-of-the-r236-paired-integrand)

## Exact scalar linearization

Introduce \(\widehat C_s=C_s(rI+\rho C_s)^{-1}\), an entrywise function of the actual soft mask. The symmetric operator
\[
 L_s=\alpha(K+sJ_0)-\rho s(I-2\widehat C_s)
\]
has smallest singular value at least \(2r\) by the reverse triangle inequality. Set \(G_s=s\langle j,L_s^{-1}j\rangle\) and \(U_s=L_s^{-1}j/(sG_s)\). They have exact formulas
\[
 2G_s=\frac{1}{\alpha}\left(1+\frac{r}{r^2+m_s}\right),\qquad
 U_s=\frac{\alpha(rI+\rho C_s)}{d_s}(j-v_s),\qquad
 \chi_s=\rho\left(\frac{1}{2rG_s}-1\right).                 \tag{1}
\]
Indeed on writing \(Q=P_s+J_0\) and \(B=I-\rho\widehat C_s=r(rI+\rho C_s)^{-1}\), one has \(sL_s/2=-B+\alpha Q\). With \(M=QB^{-1}Q|_{\operatorname{ran} Q}\), its inverse compressed to \(\operatorname{ran} Q\) is
\((\alpha I-M^{-1})^{-1}=\alpha^{-1}[I+(\alpha M-I)^{-1}]\).
Here \(\alpha M-I=r^{-1}Q(r^2 I+\kappa C_s)Q|_{\operatorname{ran} Q}\). The Schur complement in \(\operatorname{ran} Q=V_s\oplus\mathbb R j\) yields
\[
 [Q(r^2 I+\kappa C_s)Q]^{-1}j=(j-v_s)/(r^2+m_s);
\]
the complement is \(r^2+\kappa\langle j,C_s j\rangle-\kappa^2\langle P_sC_s j,N_s^{-1}P_sC_s j\rangle=r^2+m_s\). This gives \(G_s>0\) and its stated value. Applying \(B^{-1}\) to \(\alpha Q U_s-j/(2G_s)\) gives the full vector. Substitution in the last formula yields \(\rho m_s/[r(r\alpha+m_s)]\), the stated \(\chi_s\).

The difference \(L_+-L_-=2\alpha J_0-2\rho ee^{\mathsf T}+2\rho \mathcal A\) uses the diagonal \(\mathcal A=\widehat C_++\widehat C_- - I+ee^{\mathsf T}\). Since \(\langle j,U_s\rangle=1\), its pairing between \(U_-\) and \(U_+\) yields
\[
 \chi_++\chi_-=\frac{\rho^2}{r}
 \bigl[1-U_+(0)U_-(0)+\langle U_-,\mathcal A U_+\rangle\bigr].
                                                               \tag{2}
\]
At a bulk coordinate \(c=C_s(i)\) one has
\[
 u_i-s(1-2\widehat C_s(i))w_i=\frac{2\alpha\ell_i}{r+\rho c}.
\]
Therefore \(L_s w=2\rho a_s e-2\rho g j+2\rho\alpha(rI+\rho C_s)^{-1}\ell\). Pairing with \(U_s\) and using \(w\perp j\) gives
\[
 U_s(0)=\frac{g}{a_s}
   -\frac{\alpha^2}{a_s d_s}\langle \ell,j-v_s\rangle
 =\frac{g}{a_s}+O(\sqrt{\tau/r}).
\]
For the error, apply the R242 estimate \(\|C_s^{-1/2}\ell\|\le\sqrt\tau\) and use \(\|C_s^{1/2}(j-v_s)\|\le\sqrt{m_s/\kappa}\) and \(\sqrt{m_s}/d_s\le1/(2\sqrt{r\alpha})\).

On the bulk, the exact expression for the new diagonal is
\[
 \mathcal A=\frac{\kappa C_+ C_-}{(r I+\rho C_+)(r I+\rho C_-)} .
\]
Its root value vanishes. Thus the last term in (2) equals
\[
 \frac{\alpha^2\kappa}{d_+d_-}
       \langle C_+C_-(j-v_+),j-v_-\rangle .
\]
Put \(W=(C_+C_-)^{1/2}\), \(X_s=r a_s f_s\), and
\(B_s=x_s+\rho g j/\kappa=(A_s-rA_{-s})/\kappa\).
R242 (2) gives \(j-v_s=(\kappa/(\rho g))(B_s-X_s-z_s)\).
Since \(W_i u_i=\sqrt{\omega_i}\) in the bulk, \(\|W B_s\|\lesssim\sqrt{\tau}\). Also \(W\le C_s^{1/2}\) and \(N_s\ge\kappa P_sC_sP_s\) imply \(\|Wz_s\|\lesssim\sqrt{\tau}\) via the R242 inverse-square-root bound. The rooted equations give
\[
 \|W X_s\|\le \|C_s^{1/2}X_s\|
 =2 r a_s\sqrt{(\mathcal Z_s-\mathcal D_s)/\kappa}
 \lesssim r\sqrt{1+E}.
\]
Hence the product of the two \(X_s\) gives the only remaining mixed term. The other products are \(O(r\sqrt{\tau(1+E)}+\tau)\) before dividing by \(d_+d_-\). Using \(a_+a_-=1\) and \(g^2=1+\gamma\tau-rE/\rho^2\), (2) becomes
\[
 \boxed{\ \chi_++\chi_--E
  =\frac{\alpha^2\kappa^3 r}{g^2 d_+d_-}\,\Theta
    +O\bigl(\sqrt\tau\,r^{-5/2}+\tau r^{-3}\bigr).\ }           \tag{3}
\]
The displayed coefficient is positive and of order \(r^{-1}\). The error includes the root-factor error \(O(\sqrt\tau r^{-3/2}+\tau r^{-2})\). The floor schedule \(0<\tau\le T^{-8}\) makes the total error \(O(T^{-3/2})\).

## Strict absorption with the defect kept

Let \(D_b=\sum_s b_s\mathcal D_s\), \(\Delta_E=E_+-E_-\), \(y=1-g^2\), and \(\xi=\log A_+(0)\). The exact R243 integrand is
\[
 H^\tau=D_b+\frac{g^2\xi'}8(S_+-S_-)
           -\frac{y'}{16}(S_++S_--S_{\rm bal}),\qquad
 S_{\rm bal}=\frac{E}{1-rE/(2\rho)}.
\]
Write \(\Sigma=\chi_++\chi_-\) and distribute \(E\) proportionately as \(\zeta_s=E\chi_s/\Sigma\) when \(\Sigma>0\), and \(\zeta_s=E/2\) otherwise. Then \(\zeta_++\zeta_-=E\) and \(|\chi_s-\zeta_s|\le|\Sigma-E|\). The two old and new denominators \(1-r\chi_s/\rho,1-r\zeta_s/\rho\) are bounded below. Indeed the first was bounded following the definitions, and the second follows from \(k^2=rE/\rho^2\le0.501\) for sufficiently large eligible primes. The latter uses the R236 Paley entry argument \(g\ge\delta/(\sqrt{p/n}+\delta/\sqrt n)\) and the R242 mass equation.

R233 gives \(\xi'=r\Delta_E/\rho^2+O(\sqrt\tau)\). Its exact speed identity also gives \(|g'|\le k^2/\sqrt{1+\gamma\tau}\le k^2\). To see this, use the centered row \(q\) of norm \(k\) in R233, \(g g'=-\langle q,q'\rangle\) and \(g'^2+\|q'\|^2\le k^2\). At \(k=0\) the conclusion follows from this last estimate. Thus \(|y'|\le2gk^2\). Change \(S_s\) to \(\zeta_s/(1-r\zeta_s/\rho)\) in \(H^\tau\), and replace \(\xi'\) by \(r\Delta_E/\rho^2\). The change costs \(O(|\Sigma-E|+\sqrt\tau(1+E))\), because \(z\mapsto z/(1-rz/\rho)\) has uniformly bounded derivative on the relevant segments.

For the fit comparison, R242 (2) and \(m_s\ge r^2\|v_s\|^2\) imply
\[
 \sqrt{E_s}\le\sqrt{\delta g^2 S_s}
      +2\rho\sqrt{b_s\mathcal D_s}+O(\sqrt\tau/r).
\]
At \(\zeta_s\), the first term is bounded by \(\sqrt{\zeta_s}+O(\tau\sqrt E)\), since \(1-r\zeta_s/\rho\ge g^2-\gamma\tau\) and \(\delta\le1\). The error for changing from \(\chi_s\) to \(\zeta_s\) inside the square root is \(O(\sqrt{|\Sigma-E|})\). It follows that
\[
 \sqrt{E_s}\le\sqrt{\zeta_s}+2\rho\sqrt{\widetilde D_s},\qquad
 \widetilde D_s=1.01\,b_s\mathcal D_s+
  C\bigl(|\Sigma-E|+\tau/r^2+\tau^2E\bigr)                 \tag{4}
\]
for an absolute constant \(C\). This step is Young's inequality with the fixed slack \(0.01\).

The R236 signed algebra now applies to the changed integrand. Write \(u_s^*=1-r\zeta_s/\rho\), \(u_{\rm bal}=1-rE/(2\rho)\), \(\Delta_\zeta=\zeta_+-\zeta_-\), and \(\nu=\rho y'/(4u_{\rm bal})\). Its signed part is exactly
\[
 \frac{r}{8\rho^2 u_+^*u_-^*}
   (g^2\Delta_E\Delta_\zeta-\nu\Delta_\zeta^2).
\]
Here \(g^2=1+\gamma\tau-k^2\) and \(|y'|\le2gk^2\) give \(\nu/g^2\le k^2/[g(2-k^2)]<12/25\). Reserve \(r g^2\Delta_\zeta^2/(400\rho^2u_+^*u_-^*)\ge r\Delta_\zeta^2/1000\) as in R236. For \(\Delta_\zeta\ne0\) set \(d=|\Delta_\zeta|/E\), \(e_*=\operatorname{sgn}(\Delta_\zeta)\Delta_E/E\), using this \(d\) only in the ratio computation. If \(e_*<d/2\), (4) on the smaller \(\zeta_s\) gives \(\widetilde D_s\ge E(\sqrt{(1-e_*)/2}-\sqrt{(1-d)/2})^2/(4\rho^2)\). Dividing the adverse part by \(\widetilde D_s\) gives at most
\[
 (1+\gamma\tau)^2\frac{(2-d-e_*)b(1-b/2)}{2u_+^*u_-^*},
 \qquad b=\frac{d}{d-e_*}.
\]
The factor \((1+\gamma\tau)^2\) follows from \(rEg^2\le\rho^2(1+\gamma\tau)^2/4\). The four bounds in R236 (5) apply to the fraction using \(k^2\le0.501\) and are strictly below \(19/20\). The extra factor tends to one uniformly, so \(19/20\) remains valid for large primes. If \(e_*\ge d/2\) or \(\Delta_\zeta=0\) the adverse part vanishes. Finally (4) yields \(|\Delta_E-\Delta_\zeta|\le 8\rho \sqrt{E\sum_s\widetilde D_s}\), using the sector with \(E_s\ge\zeta_s\). Hence \(r\Delta_E^2\le2r\Delta_\zeta^2+128rE\sum_s\widetilde D_s\). With \(rE\le0.501\) the coefficient slack gives
\[
 H^\tau\ge\frac{D_b}{40}+\frac{r\Delta_E^2}{16000}
       -C\bigl(|\Sigma-E|+\sqrt\tau(1+E)+\tau/r^2\bigr).
\]
Combining with (3) yields the direct polynomial-floor conditional inequality
\[
 \boxed{\quad H^\tau\ge
 \frac{D_b}{40}+\frac{r\Delta_E^2}{16000}
 -C\bigl(r^{-1}|\Theta|+\sqrt\tau\,r^{-5/2}+\tau r^{-3}\bigr).
 \quad}                                                       \tag{5}
\]
The argument uses only actual soft quantities at the positive stationary floor, without a comparison of individual signs. [R236 strict absorption](gpt-paired-ridge-signed-term-236.md#absorption-at-the-actual-paley-parameters)

## Size of the remaining mixed-root term

There is a further exact formula for \(\Theta\) in uniform scalar data. Write \(F_s=f_s(0)=4\mathcal Z_s\), \(c_s=\langle j,C_s f_s\rangle=v_s(0)/\kappa\), and \(j_0=j(0)\). The rooted equations and the orthogonal Fourier sector decomposition give
\[
 \kappa\Theta=-\frac{\gamma-r^2(F_++F_-)}{\kappa}
       -j_0(c_++c_-)+r^2F_+F_-+\kappa c_+c_- .
                                                               \tag{6}
\]
In fact put \(A=C_+f_+\), \(B=C_-f_-\) and expand
\(\langle A,B\rangle=\langle P_+ A,B\rangle+\langle A,P_-B\rangle+c_+c_-\).
Use \(P_s C_s f_s=(q_s-r^2 f_s)/\kappa\), \(A(0)=B(0)=0\), and
\(\langle f_+,B\rangle+\langle A,f_-\rangle=-F_+F_-\).
The identity for \(c_s\) is the symmetry of \(N_s^{-1}\).
R242 (2) gives
\[
 c_s=\frac{r a_s F_s-x_s(0)+z_s(0)}{\rho g}.
\]
In particular \(\Theta=O(1)\) uniformly from (6), since \(x_s(0)=O(1)\), \(r F_s=O(1)\), and \(z_s(0)=O(\sqrt\tau/r)\). The same formulas give \(\Theta=O(r(1+E)+\sqrt\tau/r)\) by keeping the cancellation between \(-\gamma/\kappa\) and the product of the leading terms \(-a_s^{-1}/(\kappa\rho g)\) in \(c_s\). The direct weighted Cauchy–Schwarz estimate is
\[
 |\Theta|\le\frac4\kappa\sqrt{(\mathcal Z_+-\mathcal D_+)
                                  (\mathcal Z_--\mathcal D_-)}.
\]
These estimates reach neither the uniform \(o(T^{-3/2})\) size for \(\Theta\) needed to make the error in (5) \(o(T^{-1/2})\), nor the corresponding absolute width-integral estimate. Formula (3) identifies the exact replacement for hard scalar mass conservation and retains the sign of the defect before using the absolute value in (5). An additional bound for \(\Theta\), or a tighter use of its sign in the proxy, is needed for unconditional polynomial-floor coercivity. This calculation does not estimate signed integrated mask motion or bound the residual itself. The original R220 orbit floor remains \(1/T\). The first credited squared tail and the ordered nonzero-frequency Jacobi pairing remain open. No numerical data enter the argument.
