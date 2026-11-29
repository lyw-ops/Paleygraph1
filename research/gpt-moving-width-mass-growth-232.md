# R232 moving-width mass and signed root transport

The genuine damped factors give two exact cross-pair identities across distinct logarithmic widths. Their local form splits the rate of mass growth into the rotation of the centered energy direction and a signed root term. A nonvanishing Fourier-sector imbalance persists on a fixed nearby interval and forces motion of the actual marked logarithm at the critical energy scale. Under the earlier two-sign stationary damping assumptions, a single two-width root-drift bound suffices for the first credited tail. A separate prime calculation gives positive mass growth on an absolute initial width interval.

## Canonical family and the two-width identities

Use the [R232 mission](../coordination/missions/round-232/moving-width-mass-growth.md) and the real Paley operator (K=K^{\mathsf T}) with (K^2=H=I-jj^{\mathsf T}) and (j=\mathbf1/\sqrt n), where (p\equiv1\pmod4), (n=(p-1)/2) and (T=\lceil n^{1/3}\rceil). All norms are counting norms. For (t\ge0) set
\[
\delta_t=\tanh t,\quad w_t=\delta_t K\Phi(w_t),\quad u_t=\Phi(w_t),
\quad X_t=(u_t+w_t)/2,\quad Y_t=(u_t-w_t)/2.
\]
Here \(\Phi(w)_i=|w_i|\) off root and \(\Phi(w)_0=(w_0^2+4)^{1/2}\). Contraction gives the unique fixed point at each finite \(t\). Put
\[
g_t=\langle j,u_t\rangle/2,\quad h_t=Hu_t,\quad
q_t=(\operatorname{sech}t)h_t/2,\quad
k_t=\|q_t\|,\quad e_t=q_t/k_t,\quad
\beta_t=\operatorname{atanh}g_t,\quad \xi_t=\log X_t(0).
\]
The factors are nonnegative and \(X_tY_t=e_0\) pointwise, so \(Y_t(0)=e^{-\xi_t}\). Squaring the activation shows \(g_t^2+k_t^2=1\). Since \(g_t>0\) and \(h_t\ne0\), \(0<g_t<1\) and the definitions are valid. In fact \(h_t=0\) would give \(w_t=0\) and \(u_t=2e_0\), whose centered part is nonzero. The centered activation energy is
\[
E_t=\|h_t\|^2=4\cosh^2 t\,\operatorname{sech}^2\beta_t .
\]
The prescribed width is \(t_*=(\log(4T+1))/2\). Consequently \(E_{t_*}=o(\sqrt T)\) is equivalent to \(\beta_{t_*}-t_*/2\to+\infty\). [Canonical normalization](gpt-canonical-factor-autocorrelation-229.md#canonical-mass-budget) · [First-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

Write \(C_{ts}=\sum_{i\ne0}X_t(i)Y_s(i)\), \(C=(C_{ts}+C_{st})/2\), and \(C_{\mathrm{sk}}=(C_{ts}-C_{st})/2\). Thus \(C\ge |C_{\mathrm{sk}}|\). Expanding the two factors and using \(K^2=H\) gives
\[
\langle X_t,Y_s\rangle=g_tg_s+\cosh(t-s)\langle q_t,q_s\rangle
  +\sinh(t-s)\langle q_t,Kq_s\rangle .
\]
Indeed, the coefficients before rescaling by the two \(\operatorname{sech}\) factors are \((1-\delta_t\delta_s)/4\) and \((\delta_t-\delta_s)/4\), respectively. The reciprocal roots contribute \(e^{\xi_t-\xi_s}\) to the left side. The symmetric and antisymmetric parts are therefore
\[
\begin{aligned}
g_tg_s+\cosh(t-s)\langle q_t,q_s\rangle &=\cosh(\xi_t-\xi_s)+C,\\
\sinh(t-s)\langle q_t,Kq_s\rangle &=\sinh(\xi_t-\xi_s)+C_{\mathrm{sk}}.
\end{aligned} \tag{1}
\]
The bulk cost is exactly \(C=\tfrac12\sum_{i\ne0:w_t(i)w_s(i)<0}|w_t(i)w_s(i)|\). In particular, taking \(x_t=g_tj+q_t\) with \(\|x_t\|=1\) gives
\[
\tfrac12\|x_t-x_s\|^2+\cosh(\xi_t-\xi_s)-1+C
   =(\cosh(t-s)-1)\langle q_t,q_s\rangle . \tag{2}
\]
Divide the first line of (1) by \(k_tk_s\) and use \((1-g_tg_s)/(k_tk_s)=\cosh(\beta_t-\beta_s)\) to obtain the global angular identity.
\[
\cosh(t-s)\langle e_t,e_s\rangle
=\cosh(\beta_t-\beta_s)+\frac{\cosh(\xi_t-\xi_s)-1+C}{k_tk_s} . \tag{3}
\]
In particular \(|\beta_t-\beta_s|\le|t-s|\). All losses in (2) are bounded by \((\cosh(t-s)-1)k_tk_s\), uniformly in the number and positions of changed signs.

## Local derivative on the actual moving family

On every compact finite time interval the fixed point is Lipschitz. To see this, subtract the two fixed point equations and move the term bounded by \(\max\delta_t\) times the difference to the left. The remaining term is Lipschitz in the parameter because \(\|u_t\|\le2/\sqrt{1-\delta_t^2}\), which follows from \(\|u_t\|^2=4+\|w_t\|^2\) and \(\|w_t\|\le\delta_t\|u_t\|\). Thus all displayed functions are locally Lipschitz, including \(e_t\) and \(\beta_t\) by their nonzero denominators.

At each fixed \(t\) for a given field, the finite collection of nonzero bulk values of \(w_t\) retains its signs for all sufficiently near \(s\). At a bulk zero of \(w_t\), both factors of width \(t\) vanish, so that site contributes zero to both cross terms, regardless of its signs at \(s\). Hence \(C_{ts}=C_{st}=0\) for \(s\) in a neighborhood of each fixed \(t\). This neighborhood can shrink with the prime. Divide the antisymmetric identity in (1) by \(t-s\) and let \(s\to t\). This gives the continuous derivative everywhere at finite width, with a right derivative at zero.
\[
\dot\xi_t=\langle q_t,Kq_t\rangle=k_t^2\langle e_t,Ke_t\rangle . \tag{4}
\]
At points where \(x_t\) is differentiable, (2) similarly gives \(\|\dot x_t\|^2+\dot\xi_t^2=k_t^2\). Since \(g=\tanh\beta\) and \(k=\operatorname{sech}\beta\), \(\dot g^2+\dot k^2=k^2\dot\beta^2\) and \(\|\dot q\|^2=\dot k^2+k^2\|\dot e\|^2\). The exact speed identity is
\[
\boxed{\dot\beta_t^2+\|\dot e_t\|^2+k_t^2\langle e_t,Ke_t\rangle^2=1}\qquad\text{a.e. }t . \tag{5}
\]
It implies global unit Lipschitz bounds for \(e\) and \(\beta\) on finite intervals, with constants independent of the field. It retains the square of the signed mass velocity.

The signed velocity itself has a projector formula. The common unit row is \(x=e^{-tK}X=e^{tK}Y\), as follows from the action on \(j\) and the two spectral subspaces. At a differentiability point take a coordinate set \(S\) that contains the root and the positive bulk support of \(X\) and excludes the positive bulk support of \(Y\). Assign the simultaneous zeros to either side. Write \(A=e^{-tK}\mathbb R^S\) and \(B=e^{tK}\mathbb R^{S^c}\), where \(\mathbb R^S\) denotes the coordinate subspace. These spaces are orthogonal complements because the two exponentials are self-adjoint inverses. The automatically zero derivative of a differentiable nonnegative factor at any of its zero sites gives \(\dot X\in\mathbb R^S\) and \(\dot Y\in\mathbb R^{S^c}+\mathbb Re_0\). In particular \(x\in A\), \(x=Y_0\Pi_A e^{tK}e_0\), and
\[
\Pi_B\dot x=-\Pi_BKx,\qquad \Pi_A\dot x=\Pi_AKx-\dot\xi\,x .
\]
Equivalently, with \(R=\Pi_A-\Pi_B-xx^{\mathsf T}\), \(\dot x=R Kx\) and
\[
\dot\beta=\left\langle\frac{j-g x}{k}, R K e\right\rangle . \tag{6}
\]
This follows from \(\dot x\perp x\), \(Kx=kKe\), and \(\dot g=k^2\dot\beta\). Equation (6) describes the orientation that must be controlled to obtain positive mass growth. It uses the sign partition of the actual row at the differentiation point.

## Prime-uniform growth at the start of the family

Use \(\delta\) as parameter in this paragraph, and let a prime denote its a.e. derivative. Off root, \(u_i=\delta |(Ku)_i|\). From \(w'=Ku+\delta Ku'\) and the 1-Lipschitz activation, \(\|u'\|\le\|Ku\|/(1-\delta)\le 2/((1-\delta)\sqrt{1-\delta^2})\). Also \(\|u-2e_0\|\le\|w\|\le2\delta/\sqrt{1-\delta^2}\). Differentiating the mass, using the bulk absolute-value derivative bound and applying Cauchy–Schwarz, gives uniformly for \(0\le\delta\le1/8\)
\[
\frac{dg}{d\delta}\ge M_p-\frac{\delta}{\sqrt{1-\delta^2}}
  -\frac{\delta}{(1-\delta)\sqrt{1-\delta^2}}-O(n^{-1/2}),
\qquad M_p=\frac{\|\mathbf1_{i\ne0}Ke_0\|_1}{\sqrt n} . \tag{7}
\]
For the first term of the bulk derivative, \(\|(Ku)_{i\ne0}\|_1/(2\sqrt n)\ge M_p-\|u-2e_0\|/2\). The second bulk term costs at most \(\delta\|u'\|/2\), and the root derivative at most \(\|u'\|/(2\sqrt n)\), which accounts for all terms in (7). The fixed-degree prime column moments give \(M_p\to 2\sqrt2/\pi\) by uniform polynomial approximation to the absolute value on the bounded column range. The limiting bound at \(\delta=1/8\), multiplied by \(1-\delta^2\), is greater than \(3/5\). Therefore for all sufficiently large eligible primes \(\dot\beta_t\ge3/5\) a.e. on \(0\le t\le\operatorname{atanh}(1/8)\), since \(\dot\beta=(1-\delta^2)(dg/d\delta)/(1-g^2)\). This interval has fixed length. It provides no accumulated gain on its own at \(t_*\to\infty\). [Prime column moments](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns)

## Root drift detects a persistent sector imbalance at the prescribed width

Let \(P_\pm=(H\pm K)/2\). The sector imbalance is \(d_t=\langle e_t,Ke_t\rangle=\|P_+e_t\|^2-\|P_-e_t\|^2\). By (5), \(|d_t-d_s|\le2\|e_t-e_s\|\le2|t-s|\). Further, \(|(\log k_t)'|=|g_t\dot\beta_t|\le1\). For any \(0<\epsilon\le1\), \(\sigma\in\{1,-1\}\), and \(0<\ell\le\epsilon/4\) with \(t\ge\ell\), if \(\sigma d_t\ge\epsilon\) then \(\sigma d_s\ge\epsilon/2\) on \([t-\ell,t]\). Integrating (4) yields
\[
\boxed{\quad
\sigma(\xi_t-\xi_{t-\ell})\ge \frac{\epsilon\ell}{2}e^{-2\ell}k_t^2 .
\quad} \tag{8}
\]
Without any sign hypothesis, \(|\xi_t-\xi_{t-\ell}|\le\ell e^{2\ell}k_t^2\). Thus for any fixed width difference, \(E_{t_*}=o(\sqrt T)\) implies the prime-uniform root drift \(o(T^{-1/2})\). In the other direction, if for every member of some fixed sequence \(\ell_j\downarrow0\) the bound
\[
|\xi_{t_*}-\xi_{t_*-\ell_j}|=o(T^{-1/2}) \tag{9}
\]
holds through eligible primes, then on any subsequence with \(E_{t_*}\ge c\sqrt T\), \(d_{t_*}\to0\). Indeed \(k_{t_*}^2=(b+1)E_{t_*}/(b+2)^2\) for \(b=4T\), and a subsequence with imbalance bounded below would contradict (8) for a fixed sufficiently small \(\ell_j\). This conclusion gives equal normalized limiting shares in the two Fourier sectors on that critical subsequence. It uses no stationary damping bound. For one fixed \(\ell\), (8) excludes any imbalance bounded below by \(4\ell\) on the critical subsequence if the corresponding root drift is \(o(T^{-1/2})\).

There is also a conditional single-width test using the [archived two-sign obstruction](../coordination/roadmaps/delayed-window-intermediate-root.md#a-two-sign-obstruction-to-a-balanced-failure). To align its notation, write \(\rho=b/(b+1)\), \(a_{\mathrm{stat}}=2-\rho\), \(h_{\mathrm{stat}}=a_{\mathrm{stat}}-\rho\), and \(\kappa=a_{\mathrm{stat}}\rho\). Its stationary \(w\) solves \(w=(\rho/a_{\mathrm{stat}})K\Phi(w)\) using the same zero bulk floor and the same true signs at \(t_*\), since \(\rho/a_{\mathrm{stat}}=\delta_{t_*}\). Its energy is \(E_{\mathrm{stat}}=\|w_{t_*}\|^2=\delta_{t_*}^2 E_{t_*}\), and the exact mass deficiency is \(k_{t_*}^2=(b+1)E_{\mathrm{stat}}/b^2\). The two small-width damping assumptions there are \(\mathcal D_\sigma=O(T^{-1})\) for both \(\sigma\), with
\[
\mathcal D_\sigma=h_{\mathrm{stat}}^2\left\|(h_{\mathrm{stat}}^2 I+4\kappa P_\sigma Q_\sigma^\perp P_\sigma)^{-1}P_\sigma e_0\right\|^2
\]
on the sector, where \(Q_\sigma^\perp\) observes the opposite true bulk signs at \(t_*\) with zeros assigned consistently. The archived implication under these assumptions gives \(E_{\mathrm{stat}}=O(\sqrt T)\) and a sector of size \(\|P_\sigma w_{t_*}\|^2=O(T^{1/4})\) on any failing subsequence \(E_{\mathrm{stat}}\ge c\sqrt T\). Since \(w_{t_*}=\delta_{t_*}Kh_{t_*}\) and \(K\) commutes with \(P_\sigma\), the normalized share in that same sector is \(O(T^{-1/4})\) for \(e_{t_*}\). Thus \(|d_{t_*}|\to1\). In this conditional branch, (8) with \(\epsilon=1/2\) and \(\ell=1/8\) forces \(|\xi_{t_*}-\xi_{t_*-1/8}|\gg T^{-1/2}\). Consequently both damping bounds and the single prime-uniform estimate
\[
\left|\log X_{t_*}(0)-\log X_{t_*-1/8}(0)\right|=o(T^{-1/2}) \tag{10}
\]
would imply \(E_{t_*}=o(\sqrt T)\), hence the first credited tail by R227 and R220 D2. The signs in (10) may move with the width. The comparison takes place between actual canonical marked values, while the hypotheses \(\mathcal D_\sigma\) use the one stationary mask and retain the prior open bounds. [Stationary width](../coordination/roadmaps/delayed-window-stationary-root.md#selecting-the-sign-diagonal) · [Damping and signs](../coordination/roadmaps/delayed-window-root-band.md)

The two-width geometry, (7), and the drift implication (8) are mathematical deductions. The conditional route (10) uses the stated archived one-sector implication, which its source identifies as awaiting independent review. This round proves neither the two damping bounds nor the prime-uniform root drift. The remaining unconditional growth question is a lower bound on the signed integral of (6) beyond the initial interval. An estimate solely on the rotation term in (5) controls the size of the mass velocity where the other term is small, while the orientation in (6) is still needed for its sign. The uniform energy criterion and first credited tail remain open. Ordered nonzero-frequency Jacobi pairing was outside scope.
