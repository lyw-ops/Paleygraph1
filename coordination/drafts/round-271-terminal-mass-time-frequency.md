# Localizing the centered mass in time and in the negative compression

Post-dispatch calculation pending independent review. Use the genuine cold zero start, fixed terminal negative bulk mask \(N\), and critical energy \(E_b\asymp\sqrt T\) of the [historical activation criterion](round-271-terminal-mass-activation.md). In particular \(C_c=P_NQ_cP_N\), \(A=P_NQ_c\), \(t=\rho/4\) with \(\rho=T^{-2}G^{-2}\), and \(B_t^2=t(C_c^2+t^2I)^{-1/2}\). Here \(G=\log(2+T)\), \(I=\{a+1,\ldots,b-1\}\), and \(m=|I|\). Let \(P_{<h}=\mathbf1_{[0,h)}(C_c)\).

Take a set \(D\subset I\) which is a disjoint union of integer intervals \([u_r,v_r)\), put \(I'=I\setminus D\), and form the actual restricted mean with the original denominator,
\[
 F_{I',N}=\frac1m\sum_{k\in I'}P_Nc_k^0,\qquad c_k^0=(x_k+\phi^0(x_k))/2.
\]
If \(\sum_r\sqrt{v_r-u_r}=o(\sqrt{T/G})\) and \(h=T^{-3/2}\), the weak centered mass condition is equivalent to the following smaller test.
\[
 \frac{s}{\sqrt\rho}\longrightarrow\infty
 \quad\Longleftrightarrow\quad
 \|B_t P_{<h}F_{I',N}\|=o(t^{1/4}).                 \tag{1}
\]
In particular \(D\) may contain an initial and a terminal block of length \(\lfloor T/G^2\rfloor\) each. If the earlier positive activation on all of \(N\) is confined to those two blocks, the full time estimate gives \(s\gg T^{-1}\).

## The time restriction

Set \(l=a+1\), \(f_k=\phi^0(x_k)\), \(\mu_k=j^{\mathsf T}f_k/2\), \(\mu'=m^{-1}\sum_{I'}\mu_k\), and \(f'=m^{-1}\sum_{I'}f_k\). Summing the exact centered midpoint identity on \(I'\) gives
\[
 \mu'j_N=F_{I',N}+\frac1mP_N
 \left(x_b-x_l-\sum_r(x_{v_r}-x_{u_r})\right)-Af'.    \tag{2}
\]
Since the same-floor update is nonexpansive, \(\|x_{v_r}-x_{u_r}\|\le\|x_{v_r-u_r}\|\le\sqrt{2(v_r-u_r)}\). The endpoint difference is \(O(T^{1/4})\), using \(E_l\le 2l\) and critical \(E_b\). The middle term of (2) therefore has norm \(o(t^{1/4})\). The original lag and energy identities give \(\bar\mu\asymp1\) and \(m^{-1}\sum_I\mu_k^2=1+o(1)\) as in the activation criterion. Here \(|D|\le(\sum_r\sqrt{v_r-u_r})^2=o(T/G)\), so Cauchy–Schwarz gives \(|\mu'-\bar\mu|=o(1)\). Also \(\|f'\|\ll\sqrt T\) and \(\|B_t A\|\le\sqrt t\), which gives \(\|B_t A f'\|=O(T^{-1/2}/G)=o(t^{1/4})\). In particular
\[
 \|B_t P_{<h}(\mu'j_N-F_{I',N})\|=o(t^{1/4}).         \tag{3}
\]
The same proof works with \(|I'|\ge c_0m\) for a fixed \(c_0>0\) and \(\|B_tP_{<h}P_N\sum_r(x_{v_r}-x_{u_r})\|=o(m t^{1/4})\) if this actual displacement can be estimated with its signs. For this version the uniform lower bound \(\mu_k\gg1\) on \(I\) follows from the marked-value argument below, since \(\max_{k\in I}\|\delta_k\|\ll T^{-1/8}\).

## The upper spectral part

Write \(u=(f_b+x_b)/2\), \(w=(f_b-x_b)/2\), and \(Q_-=(P-K)/2\). Both \(u,w\) are nonnegative, \(j^{\mathsf T}u=j^{\mathsf T}w=\mu_b\), and \(u(0)w(0)=1\). The terminal velocity satisfies \(\delta_b=Q_cw-Q_-u\), so \(\|Q_-u\|,\|Q_cw\|\le\|\delta_b\|=O(T^{-1/4})\). The identities \(u=Ku+\mu_bj+2Q_-u\) and \(w=-Kw+\mu_bj+2Q_cw\), together with the genuine Paley column bound \(\sqrt n\|Ke_0\|_\infty=O(1)\), bound both marked values by \(O(\mu_b)+O(T^{-1/4})\). At least one marked value is at least one. Consequently \(\mu_b\gg1\).

At the terminal mask, \(P_Nc_b^0=0\) exactly and \(\delta_N=P_N\delta_b=\mu_b j_N+Af_b\). On the paid band \(P_{\ge h}=I_N-P_{<h}\),
\[
 \|B_tP_{\ge h}j_N\|
 \ll \sqrt{t/h}\,\|\delta_b\|+\sqrt t\,\|f_b\|
 \ll T^{-1/2}/G=o(t^{1/4}) .                         \tag{4}
\]
The first bound follows from the spectral weight and \(\|B_tP_{\ge h}A\|\le\sqrt t\). The second uses \(h=T^{-3/2}\), the late speed and critical energy. More generally \(h/(\sqrt t\,T^{-1/2})\to\infty\) suffices. The omitted band includes equality at \(h\). The spectral mass relation \(s^{-1}\asymp1+t^{-1}\|B_t j_N\|^2\) and (3)–(4) give (1).

The test in (1) includes the exact zero mode and the positive spectrum near zero of the true fixed compression. It changes only the hypothesis used for the centered comparison. The original marked coefficients, central annulus, activity and signed debit are carried at their original definitions. Uniform control of the retained activation and the joint upper bound are open.

A finite binary64 diagnostic used the packaged primitive generators, the cold orbit in all counting coordinates, and the even compression from its orthonormal real cosine factors at \(p=53,97,181,389,997,2417\). Each example discards one step at each end with \(\lfloor T/G^2\rfloor\). The residual of (2) was below \(4.4\cdot10^{-16}\) and the numerically evaluated upper-band norm satisfied the first bound in (4) with factor one after division by \(\mu_b\). The retained weighted activation was nonzero at all six inputs. These calculations check the finite formulas with rounding and give no uniform smallness rate.
