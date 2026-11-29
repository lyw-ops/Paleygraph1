# R235 moving-mask damping budget

A single R233 root drift and an averaged damping bound over the preceding logarithmic widths suffice for the first credited tail. If the Fourier energy at the endpoint is sufficiently balanced, it remains balanced on that interval and R234 forces damping there. The rooted inverse height can jump when a bulk coordinate changes sign. Adding an explicit multiple of the constant ridge cost cancels those jumps, and an exact integral identity accounts for the remaining signed derivative and ridge residual. The prime-uniform damping integral and drift bounds remain open. [R235 mission](../coordination/missions/round-235/moving-mask-damping-budget.md)

## Width-averaged first-tail test

Use eligible primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), and \(t_*=(\log(b+1))/2\). At each finite real width \(t>0\), let \(w=w(t)=(\tanh t)K\Phi(w)\) be the actual zero-floor stationary row of R232, \(u=\Phi(w)\), \(A_s=(u+s w)/2\), \(g=\langle j,u\rangle/2\), and \(E(t)=\|w(t)\|^2\). Use counting norms, \(j=\mathbf1/\sqrt n\), \(H=I-jj^{\mathsf T}\), \(K^2=H\), and \(P_s=(H+sK)/2\). The actual stationary quantities at width \(t\) use
\[
 r=e^{-2t},\qquad \rho=1-r,\qquad \alpha=1+r,\qquad
 \kappa=1-r^2,\qquad h=2r,\qquad \delta=\rho/\alpha=\tanh t.
\]
Let \(k(t)^2=1-g(t)^2=rE(t)/\rho^2\). The R232 centered direction \(e(t)=(\operatorname{sech}t)Hu(t)/(2k(t))\) has unit norm and is 1-Lipschitz in width. In particular
\[
 d(t)=\langle e(t),K e(t)\rangle,\qquad |d(t)-d(v)|\le 2|t-v|,
 \qquad B(t)=\min_s\|P_sw(t)\|^2=\tfrac12 E(t)(1-|d(t)|).
\]
The last equality uses \(w=\delta KHu\), since \(K\) acts by the sign on each sector. Write \(I=[t_*-1/16,t_*]\), \(E_*=E(t_*)\), and
\[
 \mathcal B_I=\int_I \max_s\mathcal D_s(t)\,dt,
\]
where each \(\mathcal D_s(t)\) is the original-width damping at that actual zero-floor mask, with width parameter \(h(t)\). Assign each bulk zero consistently to one of the signs, using a fixed convention at zeros and respecting inversion symmetry. Let \(L_\tau\) be either R233 drift \(\Delta_{1/8}\xi_0(t_*,\tau)\) or \(\Delta_{1/8}\Psi_\tau(t_*)\) at positive bulk floor \(\tau/n\), with the floor kept fixed at both endpoints. [R232 width and sector identities](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width) · [R233 floor transfer](gpt-positive-floor-root-drift-233.md#absolute-and-relative-transport-near-the-prescribed-width)

The unconditional cap is
\[
 \boxed{\quad E_*\lesssim 1+(T^2\mathcal B_I)^{1/3}+T|L_\tau|+T\tau.\quad}      \tag{1}
\]
Indeed, when \(|d(t_*)|\ge3/4\), the R232 drift inequality with \(\ell=1/8\le (3/4)/4\) gives \(|L_0|\gtrsim k(t_*)^2\asymp E_*/T\). R233 bounds \(|L_0-L_\tau|\lesssim\sqrt\tau\,k(t_*)+\tau\). Multiplying by \(T\) and absorbing \(O(\sqrt{T\tau E_*})\) by Young's inequality gives this branch of (1).

When \(|d(t_*)|\le3/4\), \(|d(t)|\le7/8\) throughout \(I\). R232 gives \(|(\log k)'|\le1\), so \(E(t)\asymp E_*\) there by \(E(t)=4\sinh^2(t)k(t)^2\). Also \(r(t)\asymp T^{-1}\) and \(E(t)=O(T)\). Thus \(B(t)\gtrsim E_*\). The cubic maximum bound of R234 applies at each \(t\). Its proof uses the actual state and \(\alpha,\rho,\kappa,h\) at that width. The Paley entry bound keeps both root factors uniformly bounded above and below on \(I\), and the constants are uniform since \(\rho,\kappa\asymp1\). If \(E_*\) exceeds a sufficiently large absolute constant, the bound implies either \(\max_s\mathcal D_s(t)\gtrsim E_*\) or \(\max_s\mathcal D_s(t)\gtrsim h(t)^2 E_*^3\). Since \(E_*=O(T)\), either conclusion implies \(\max_s\mathcal D_s(t)\gtrsim E_*^3/T^2\). Integration over the fixed-length interval proves the remaining branch of (1). [R234 rooted damping bound](gpt-adaptive-paired-damping-234.md#adaptive-width-comparison-and-the-original-width-refinement)

In particular, \(\mathcal B_I=o(T^{-1/2})\) and \(L_\tau=o(T^{-1/2})\) at \(\tau=o(T^{-1/2})\) imply \(E_*=o(\sqrt T)\). At \(\tau=\epsilon/\sqrt T\), the same damping assumption and \(\lim_{\epsilon\downarrow0}\limsup_{p\to\infty}\sqrt T|L_{\epsilon/\sqrt T}|=0\) suffice by dividing (1) by \(\sqrt T\) and taking the limits in that order. Both tests use the original credited tail through R227 and R220 D2. [R227 first-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

## An exact combination across the moving masks

Fix a sign \(s\) and suppress the width parameter. Let \(C=C_s\) project onto the opposite bulk sign, \(P=P_s\), \(q=P e_0\), \(x=P A_s\), \(a_0=A_{-s}(0)\), \(\eta=PCj\), and \(N=r^2 I+\kappa PCP\) on \(\operatorname{ran}P\). In particular \(C A_s=0\) and \(j_0=1/\sqrt n\). Put
\[
 f=N^{-1}q,\qquad v=\kappa N^{-1}\eta,\qquad
 m=\min_{z\in\operatorname{ran}P}\big[r^2\|z\|^2+\kappa\|C(z-j)\|^2\big].
\]
The minimizer is \(v\), and \(m=\kappa(\|Cj\|^2-\langle\eta,v\rangle)\). The R234 definitions give \(\mathcal Z=\langle q,f\rangle/4\) and \(\mathcal D=r^2\|f\|^2/4\). [Constant ridge fit](../coordination/roadmaps/delayed-window-root-band.md#the-exact-input-in-each-observation-band)

The projections of \(A_s,A_{-s}\) obey \(P A_{-s}=r x\) and \(P_{-s} A_s=rP_{-s}A_{-s}\). Both rows have mean \(g\). Eliminating the opposite sector on \(C\) gives
\[
 r C A_{-s}=-\rho g Cj-\kappa Cx,\qquad Nx=r a_0 q-\rho g\eta.
\]
The second equality also uses \(P A_{-s}=a_0 q+P C A_{-s}\). Pairing \(x=r a_0 f-(\rho g/\kappa)v\) with \(\eta\) and using \(\langle j,C A_{-s}\rangle=g-a_0j_0\) gives
\[
 r a_0\langle\eta,f\rangle=-\frac{\rho g}{\kappa^2}m
     -\frac r\kappa(g-a_0j_0).
\]
The root relation \(A_s(0)=1/a_0\) and the two projected factor identities give \(x(0)=(a_0^{-1}-r a_0)/\kappa-gj_0/\alpha\). Pairing \(x\) with \(q\) and substituting, then using \(1-\rho g^2=r(1+E/\rho)\), yields
\[
 \boxed{\quad F_s:=\mathcal Z_s+\lambda_s m_s
     =\frac{1+E/\rho-a_{0,s}^2}{4\kappa a_{0,s}^2},\qquad
     \lambda_s=\frac{\rho^2 g^2}{4\kappa^2 r^2 a_{0,s}^2}.\quad}              \tag{2}
\]
Here the subscripts denote the fit for each sign, with \(a_{0,s}=A_{-s}(0)\). The right side depends only on the continuous stationary row and the width.

The cancellation can also be checked at each zero. If \(i\ne0\) has \(w_i=0\), then \(A_s(i)=A_{-s}(i)=0\). Their projected expressions give \(x_i=-g j_i/(1+r)\), for either sign. For the addition of coordinate \(i\) to \(C\), put \(b_i=P e_i\), \(\nu_i=\langle b_i,N^{-1}b_i\rangle\). The change of \(N\) is \(\kappa b_i b_i^{\mathsf T}\) and that of the stationary right side is \(-\rho g j_i b_i=\kappa x_i b_i\), leaving the same \(x\). The rank-one inverse and the completed ridge square give
\[
 \Delta\mathcal Z=-\frac{\kappa f_i^2}{4(1+\kappa\nu_i)},\qquad
 \Delta m=\frac{\kappa(j_i-v_i)^2}{1+\kappa\nu_i}.
\]
The root/constant fit relation at the zero gives \(r a_0 f_i=(\rho g/\kappa)(v_i-j_i)\). Thus \(\Delta\mathcal Z+\lambda_s\Delta m=0\). Removal reverses the calculation. Multiple simultaneous zeros may be toggled successively in the full coordinate space. Formula (2) holds for every choice on that zero set, including the inversion-symmetric choices on both sides of a switch.

## Exact derivative and interval identity

The masks have a finite piecewise description for each fixed field on compact width intervals. For each fixed bulk diagonal \(S\) with entries \(\pm1\) and with \(S_{00}=0\), the stationary equation on its sign branch gives
\[
 u/u_0=(I-\delta S K)^{-1}e_0,\qquad
 w/u_0=\delta K(I-\delta S K)^{-1}e_0.
\]
The inverse exists for \(0<\delta<1\) since \(\|S K\|\le1\). Each coordinate of the second expression is rational in \(\delta\). Take the union of the finite zero sets of the nonidentically-zero coordinates over the finitely many choices of \(S\). Outside this set a continuous \(w_i/u_0\) cannot move between zero and a nonzero sign. At any point where it vanishes all possible rational expressions that vanish there are identically zero, and the finite collection of other expressions stays away from zero locally. The fixed convention on identically zero coordinates makes the masks constant on the resulting open intervals. This argument needs no bound uniform in the field on the number of switches. The stationary parameters in the right side of (2) are locally Lipschitz at positive widths by R232, and division there is by positive quantities. Thus \(F_s\) is absolutely continuous on \(I\).

Here primes denote width derivatives taken within a fixed mask. Differentiate \(r'= -2r\), \(\kappa'=4r^2\), and the inverse defining \(f\). This gives \(\mathcal D=r^2\mathcal Z+(\kappa/4)\mathcal Z'\). At the unique ridge minimizer the derivative in the trial direction vanishes, so
\[
 m'=4r^2(\|C(v-j)\|^2-\|v\|^2)
    =\frac{4r^2}{\kappa}(m-\|v\|^2).
\]
Combining with the derivative of \(\lambda_s\) in (2) yields
\[
 \boxed{\quad
 \mathcal D_s=\left(\frac{\kappa F_s}{4}\right)'
        -\lambda_s\kappa\|C_s(v_s-j)\|^2
        -\lambda_s m_s\left[r+\frac\kappa2\left(\frac{g'}g-\frac{a_{0,s}'}{a_{0,s}}\right)\right].\quad}      \tag{3}
\]
For example, substituting \(\mathcal Z=F_s-\lambda_s m_s\) in \(\mathcal D_s\) uses \(\lambda_s'/\lambda_s=4+4r/\rho-8r^2/\kappa+2(g'/g-a_{0,s}'/a_{0,s})\) and \(r^2\|v_s\|^2=m_s-\kappa\|C_s(v_s-j)\|^2\). The last bracket in (3) is \((\kappa/4)(\log(\delta g^2/a_{0,s}^2))'\). With \(\beta=\operatorname{atanh}g\) and the ordinary zero-floor log \(\xi\), it also equals \(r+(\kappa k^2/2)(\beta'/g+s d)\), since \(g'=k^2\beta'\) and \(a_{0,s}'/a_{0,s}=-s\xi'=-s k^2 d\).

In particular the damping integral has an exact boundary expression
\[
 \begin{split}
 \int_I\mathcal D_s(t)\,dt={}&
   \left[\frac{1+E/\rho-a_{0,s}^2}{16a_{0,s}^2}\right]_{t_*-1/16}^{t_*}
   -\int_I\lambda_s\kappa\|C_s(v_s-j)\|^2\,dt\\
  &-\int_I\frac{\lambda_s m_s\kappa}{4}
           (\log(\delta g^2/a_{0,s}^2))'\,dt .
 \end{split}                                                     \tag{4}
\]
There are no jump terms in (4) because \(\kappa F_s/4\) is absolutely continuous. Its endpoint values require only the genuine energies and root factors. The ridge residual is nonnegative, and the signed logarithmic term couples the actual mass velocity to the signed sector imbalance.

## Quantitative control and the remaining scale

There is a uniform upper bound in terms of the actual energy increment. Indeed, at widths in \(I\) the Paley row bound and \(Kw=\delta Hu\) give
\[
 \delta(2-2g/\sqrt n)\le |(Kw)_0|\le C\|w\|_1/\sqrt n\le 2 Cg ,
\]
so \(g\gtrsim1\). The first bound also gives \(E=\delta^2\|Hu\|^2\gtrsim1\) directly from \(u_0\ge2\) and \(g\le1\). And \(w_0=O(1)\) by \(w=\delta Ku\) and the same row bound, giving \(a_{0,s}\asymp1\). From \(E=4\sinh^2(t)k^2\), \(k'=-k g\beta'\), and \(|\beta'|\le1\),
\[
 E'=2E(\alpha/\rho-g\beta')\ge 2E(\alpha/\rho-g)\gtrsim E(r+k^2) .          \tag{5}
\]
Also \(|g'/g|+|a_{0,s}'/a_{0,s}|\lesssim k^2\). Equation (2), with \(\mathcal Z_s,m_s\ge0\), gives \(0\le\lambda_s m_s\le F_s\lesssim E\). Differentiating its explicit right side gives \(|(\kappa F_s/4)'|\lesssim E'+E(r+k^2)\lesssim E'\). Dropping the nonnegative ridge term in (3) and using (5) therefore yields
\[
              \mathcal D_s(t)\lesssim E'(t)\quad\text{a.e. on }I,
 \qquad      \mathcal B_I\lesssim E(t_*)-E(t_*-1/16).                       \tag{6}
\]
The bound (6) alone cannot establish the required damping scale on a hypothetical critical branch. In fact (5) and comparability of \(E(t)\) on \(I\) give \(E(t_*)-E(t_*-1/16)\gtrsim E_*(1+E_*)/T\), already of order at least one when \(E_*\gtrsim\sqrt T\). In (4) the signed correction is bounded in absolute value by \(O(E_*(1+E_*)/T)\), which also fails to reach \(o(T^{-1/2})\) at critical energy. A uniform bound at that finer scale therefore needs control of the actual signed correction and/or cancellation with the ridge residual, beyond estimating the terms by these magnitudes.

Since the two damping norms are nonnegative, \(\mathcal B_I=o(T^{-1/2})\) is equivalent to each right side of (4) being \(o(T^{-1/2})\). Formula (4) isolates this precise prime-uniform estimate with all sign changes accounted for. No prime-uniform estimate of either quantity at that scale is proved here. The independent drift requirement in (1), the first credited tail, and the ordinary theta limit remain open. This round uses no finite numerical evidence, and ordered nonzero-frequency Jacobi pairing is outside its scope.
