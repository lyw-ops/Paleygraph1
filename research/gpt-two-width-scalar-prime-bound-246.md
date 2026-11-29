# R246 two-width scalar increment and the sign of mass transport

The balanced energy increment is comparable to a finite-width transport defect plus a positive cubic energy cost. On the actual Paley family the angular part of the defect can be restricted to two middle-amplitude rows, with explicit errors. The coherent Walsh control gives a stationary increment of order \(\sqrt T\) and mass transport with the opposite sign from the increasing rapidity branch, even though no bulk site changes sign on the interval. The prime-uniform upper bound remains open. [R246 mission](../coordination/missions/round-246/two-width-scalar-prime-bound.md)

## Exact scale of the endpoint increment

Use eligible primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_+=t_*=\frac12\log(4T+1)\), \(h=1/16\), \(t_-=t_+-h\), and \(I=[t_-,t_+]\). All vector norms are counting norms. At a width \(t\), let
\[
 r=e^{-2t},\quad \rho=1-r,\quad \alpha=1+r,\quad
 \kappa=1-r^2,\quad\delta=\rho/\alpha,
\]
and use the actual hard row \(w=\delta Ku\), with \(u_i=|w_i|\) off the root and \(u_0=\sqrt{w_0^2+4}\). Put \(E=\|w\|^2\), \(E_*=E(t_+)\), \(r_*=r(t_+)\), \(j=n^{-1/2}\mathbf1\), \(g=\langle j,u\rangle/2\), \(y=1-g^2=rE/\rho^2\), \(\beta=\operatorname{atanh}g\), and \(k=\sqrt y\). Write \(q=(\operatorname{sech}t)(I-jj^{\mathsf T})u/2\) and \(e=q/k\). The R232 speed identity gives \(|\beta'|\le1\), so \(|(\log k)'|\le1\), and \(E(t)\asymp E_*\), \(r(t)\asymp r_*\) on \(I\). The root/entry argument of R236 gives \(g\gtrsim1\). Since \(u_0\ge2\) and \(\|(I-jj^{\mathsf T})u\|^2=E/\delta^2\), one also has \(E\gtrsim1\) on \(I\). All comparability constants below are independent of the prime. [R232 two-width identities](gpt-moving-width-mass-growth-232.md#canonical-family-and-the-two-width-identities) · [R236 entry bound](gpt-paired-ridge-signed-term-236.md#absorption-at-the-actual-paley-parameters)

Define the candidate balanced scalar
\[
 B(t)=\frac{\alpha}{\rho}\frac{E}{1-rE/(2\rho)}.
\]
Put \(U=1-rE/(2\rho)=1-\rho y/2\) and use \(E=4\sinh^2(t)k^2\), so \(E'=2E(\alpha/\rho-g\beta')\) almost everywhere. Direct differentiation, using \((r/\rho)'=-2r/\rho^2\), gives
\[
\begin{aligned}
 B'&=\frac{\alpha}{\rho U^2}
       \left(E'-\frac{rE(E+4)}{\kappa}\right)\\
   &=\frac{\alpha E}{\rho U^2}
       \left[2g(1-\beta')+(1-g)^2+(1-\delta)y+\frac{4r^2}{\kappa}\right].
\end{aligned}                                                          \tag{1}
\]
For the last equality use \(rE/\kappa=\delta y\) and \(2(1-g)-y=(1-g)^2\). All four terms are nonnegative. The last three have sum comparable to \(r^2(1+E)^2\), since \(1-g=y/(1+g)\), \(y\asymp rE\), and \(1-\delta\asymp r\). The prefactor without \(E\) is bounded above and below. Therefore, with \(\Delta\beta=\beta(t_+)-\beta(t_-)\) and \([B]_I=B(t_+)-B(t_-)\),
\[
 \boxed{\quad
  [B]_I\asymp E_* \left(h-\Delta\beta+r_*^2(1+E_*)^2\right).
 \quad}                                                                 \tag{2}
\]
This also shows that the candidate upper bound itself forces \(E_*=o(\sqrt T)\). At \(E_*\asymp\sqrt T\) the last term of (2) alone contributes order \(T^{-1/2}\); at \(E_*/\sqrt T\to\infty\) it exceeds that scale. In particular even a proof of transport at speed \(\beta'=1\) without an energy estimate would not give the required upper bound.

## Actual crossed factors and orientation

Use \(X=(u+w)/2\), \(Y=(u-w)/2\), \(\xi=\log X_0\), and
\[
 C=\frac12\sum_{i\ne0:w(t_+,i)w(t_-,i)<0}|w(t_+,i)w(t_-,i)|,\qquad
 \Delta\xi=\xi(t_+)-\xi(t_-).
\]
The exact R232 angular identity is
\[
 \cosh h-\cosh(\Delta\beta)
 =\frac{\cosh h}{2}\|e(t_+)-e(t_-)\|^2
     +\frac{\cosh(\Delta\xi)-1+C}{k(t_+)k(t_-)}.                         \tag{3}
\]
For fixed \(h>0\), \(\cosh h-\cosh z\asymp_h h-z\) on \(0\le z\le h\), by convexity. Use this with \(z=|\Delta\beta|\) and then \(h-\Delta\beta=h-|\Delta\beta|+2(-\Delta\beta)_+\). Because \(k(t_+)k(t_-)\asymp r_*E_*\), and \(|\Delta\xi|\) is bounded, (2) becomes
\[
 \boxed{\quad
 [B]_I\asymp
    E_*\|e(t_+)-e(t_-)\|^2
    +r_*^{-1}\big(C+|\Delta\xi|^2\big)
    +E_*(-\Delta\beta)_+
    +r_*^2 E_*(1+E_*)^2 .
 \quad}                                                                 \tag{4}
\]
All terms in (4) are nonnegative. In particular, the required scale for the physical crossed product is \(C=o(T^{-3/2})\), and the root-log term requires \(|\Delta\xi|=o(T^{-3/4})\). The known R232 bound gives \(|\Delta\xi|\lesssim r_*E_*\), which does not attain the latter rate at critical energy. The unsigned data in (3) determine \(|\Delta\beta|\). A negative \(\Delta\beta\) carries an additional cost in (4).

An equivalent local sign test can be obtained directly from the R232 projector. At a differentiability width let \(P_A,P_{A^\perp}\) be its deformed coordinate projections, let \(x=gj+ke\), and put \(R=P_A-P_{A^\perp}-xx^{\mathsf T}\). Here \(x\in A\), so \(R^2=I-xx^{\mathsf T}\). With \(\sigma=(j-gx)/k\), one has \(\|\sigma\|=1\), \(\beta'=\langle\sigma,RKe\rangle\), and
\[
 2(1-\beta')=\|\sigma-RKe\|^2+y\langle e,Ke\rangle^2.                    \tag{5}
\]
Indeed \(\|RKe\|^2=1-y\langle e,Ke\rangle^2\). Thus estimating the signed speed through the projections requires alignment with the actual vector \(\sigma\). The square of the velocity in the R232 speed identity does not encode this alignment. The argument uses the real support at each differentiability width.

## Prime Jacobi trim of the angular term

For the actual eligible-prime rows, set \(a=\varepsilon E_*/\sqrt n\), and choose \(b=A((1+E_*)/\sqrt p)^{1/4}\) with a sufficiently large absolute constant \(A\). Let
\[
 F(t)=\frac{w(t)}{\sqrt{E(t)}},\qquad
 F_M(t)=F(t)\mathbf1_{\{i\ne0,\ a<|w(t,i)|<b\}}.
\]
The centered isometry gives \(F(t)=Ke(t)\). At either endpoint the discarded small amplitudes have energy \(O(\varepsilon E_*)\), by \(\|w\|_1\le 2g\sqrt n\). The actual-column fourth-moment estimate R236 (3) bounds the discarded large amplitudes by \(O(\sqrt{1+E_*})\); the entry bound pays \(O(1)\) at the root. Hence
\[
 \left|\|e(t_+)-e(t_-)\|-\|F_M(t_+)-F_M(t_-)\|\right|
 \ \lesssim\ \sqrt{\varepsilon}+(1+E_*)^{-1/4}.                         \tag{6}
\]
The cutoff can be common to both widths because their energies are comparable. This is a prime-specific consequence of the Jacobi comparison for the actual positive activation, and it is uniform for the actual selected sets. For example at any growing \(E_*\), a positive lower bound on the angular separation forces a positive lower bound on the separation of these middle-band rows after taking \(\varepsilon\) sufficiently small. On a critical sequence \(E_*\asymp\sqrt T\), the angular rate needed in (4) is \(o(T^{-1/2})\) in norm, while the available large-amplitude error in (6) is \(O(T^{-1/8})\). Consequently this trim alone cannot justify the required fine difference estimate, even if the retained angular term is small. It supplies no bound on the actual crossed product or on the signed term \((-\Delta\beta)_+\). [R236 prime-specific upper cutoff](gpt-smoothed-high-sign-drift-236.md#a-prime-specific-upper-trim)

## Exact stationary comparison for the coherent Walsh control

The orientation issue also occurs on actual stationary states for a centered coherent involution. Use the specific Walsh control of the [signed-sector draft](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window), on \(n=2m^2\), \(m=2^\ell\). This is a general-kernel control, with no prime Paley assertion. Use its two \(m\)-point sets \(A_0,A_1\), root \(0\in A_0\), and exterior size \(N=n-2m\), evenly divided into the two \(W_0\) signs. Write \(V,U_0,W_0,V_1\) as in the draft, with \(V_1\) positive on \(A_1\). The centered vectors are orthonormal and \(KV=-V\), \(KU_0=W_0\), \(KW_0=U_0\), \(KV_1=V_1\). The five-cell subspace is invariant under \(K\) and the hard activation. Picard iteration from zero therefore gives a true stationary point in it. The contraction at \(\delta<1\) makes this the unique full stationary point. In particular
\[
 w=aV+bU_0+cW_0+dV_1,\qquad
 a=-\delta\langle V,u\rangle,\quad b=\delta\langle W_0,u\rangle,\quad
 c=\delta\langle U_0,u\rangle,\quad d=\delta\langle V_1,u\rangle .
\]
For clarity, use \(v_a=\sqrt{(1-m/n)/m}\) and \(v_o=-(m/(n-m))v_a\) for the values of \(V\) on \(A_0\) and its complement. On \(A_0\setminus\{0\}\), \(U_0=-1/(m\sqrt{1-1/m})\), and at the root \(U_0=\sqrt{1-1/m}\). On \(A_1\), \(V_1=s_a=\sqrt{N/(m(n-m))}\), and on the exterior \(V_1=s_o=-m s_a/N\).

The same canonical mass identity gives \(E=O(T)=O(m^{2/3})\) uniformly on \(I\); thus \(a,b,c,d=O(m^{1/3})\). On the exterior the two values of \(w\) are \(L\pm c/\sqrt N\), with \(L=av_o+ds_o=O(m^{-7/6})\). The two absolute activations differ by at most \(2|L|\), so \(b=O(m^{-1/6})\). The root and the bulk on \(A_0\) then have values \(O(m^{-1/6})\) before activation, and \(u_0=2+o(1)\). The equation for \(c\) gives \(c=2+o(1)\), since the \(U_0\) coefficient on the constant \(A_0\) bulk activation is bounded. In particular the two exterior signs are fixed, and their average activation is \(\bar u=c/\sqrt N\).

On \(A_1\) write \(z_1=av_o+ds_a\). Its coefficient equation gives
\[
 z_1=av_o+\delta\,\frac{N}{n-m}(|z_1|-\bar u).
\]
The forcing \(av_o-\delta N\bar u/(n-m)\) is negative for large \(m\), since \(av_o=O(m^{-7/6})=o(\bar u)\). As \(1-\delta N/(n-m)>0\), \(z_1\) cannot be nonnegative. In the negative case its equation gives \(z_1=O(\bar u)\), and then \(d=O(m^{-1/2})\).

Let \(z\) denote \(w\) on \(A_0\setminus\{0\}\) and write \(u_b=U_0|_{A_0\setminus\{0\}}\). The \(V\) equation reads
\[
 z=-\delta v_a^2\left((m-1)|z|+u_0-\frac{m}{n-m}
                          (m|z_1|+\sqrt N\,c)\right)+b u_b .
\]
The bracket without \((m-1)|z|\) tends to \(2-\sqrt2>0\), and \(b u_b=O(m^{-7/6})\). Thus \(z<0\) for large \(m\). The coefficient of \(z\) after moving \(|z|=-z\) to the left is \(1-\delta v_a^2(m-1)=(1-\delta)+O(m^{-1})\sim1-\delta\). This proves, uniformly on \(I\),
\[
 z=-\frac{2-\sqrt2+o(1)}{m(1-\delta)},\qquad
 E(t)\sim\frac{(2-\sqrt2)^2}{m(1-\delta(t))^2}.                          \tag{7}
\]
In the energy formula all cells outside the \(A_0\) bulk contribute \(O(1)\), while that bulk contributes order \(\sqrt T\). Its sign, the sign on \(A_1\), and both exterior signs stay fixed, so \(C=0\) exactly. Also \(rE\to0\), \(B(t)\sim E(t)\), and \(E(t_-)/E(t_+)\to e^{-4h}\). Hence
\[
 [B]_I\sim(1-e^{-4h})E_*\asymp\sqrt T,\qquad
 \Delta\beta\longrightarrow-h.
\]
For the last limit use \(y(t_+)/y(t_-)\to e^{2h}\) from (7) and \(\beta=\log(1+g)-\frac12\log y\). The unsigned sides of (3) tend to zero. The signed deficit \(h-\Delta\beta\) tends to \(2h\). This is a stationary obstruction to proving the scalar upper bound from the width identities and coherence alone, even with constant bulk signs. It does not give a prime or a Paley counterexample.

## Remaining estimate

The actual Paley bound \([B]_I=o(T^{-1/2})\) remains open. Equations (4)–(6) specify the corresponding crossed products, signed orientation, and the loss in a fixed-moment angular trim, with the nonnegative cubic term retained. No numerical evidence enters these conclusions. The original credited first tail and the subsequent ordered nonzero-frequency Jacobi pairing remain open.
