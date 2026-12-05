# Actual dual rows and a masked covariance test for the credited window

This draft returns to the actual positive-floor trajectory for the first ordered estimate. It constructs an explicit dual witness from the same prefix if the first tail fails. A separate identity on the original rectangular window isolates which temporal covariance would be needed for failure at sites with low mean negative activation. The prime-uniform estimate and independent mathematical review remain open.

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(\tau=1/T\). The orbit starts from zero and uses weights \(w_0=1,\ w_i=\tau/n\) off the root. Write \(W_0=\sum_iw_i\), \(\phi_t(i)=\sqrt{z_t(i)^2+4w_i}\), \(A_{\pm,t}=(\phi_t\pm z_t)/2\), \(g_t=\langle j,\phi_t\rangle/2\), \(j=\mathbf1/\sqrt n\), \(H=I-jj^{\mathsf T}\), and \(v_t=z_{t+1}-z_t\). Norms are counting norms. The update is \(z_{t+1}=(z_t+K\phi_t)/2\).

## An explicit dual pair from the finite prefix

On \(0\le t<b\) take \(\omega_t=q^t/\sum_{s=0}^{b-1}q^s\) with \(q=b/(b+1)\), and put \(\beta=\omega_{b-1}\asymp1/b\). A subscript \(\omega\) denotes this average. Let \(Z_\omega=(z_t)_\omega\), \(g_\omega=(g_t)_\omega\), and define the measured deficit \(\mathcal D=W_0-g_\omega^2\). The exact energy increment is

\[
\|z_{t+1}\|^2-\|z_t\|^2+\|v_t\|^2=2(W_0-g_t^2).
\]

Summation with the decreasing weights gives

\[
\mathcal D=\tfrac{\beta}{2}\|z_b\|^2+
\tfrac1{2b}\sum_{t<b}\omega_t\|z_t\|^2+
\tfrac12\sum_{t<b}\omega_t\|v_t\|^2+\operatorname{Var}_\omega(g_t).
\tag{1}
\]

In particular \(\mathcal D\ge0\) even at the actual positive floor.

Use \(\delta=b/(b+2)\) as in the [activation-trial dual](delayed-window-activation-majorant.md#an-exact-dual-at-mass-one). Put \(U=(A_{+,t})_\omega,\ V=(A_{-,t})_\omega\), and \(\rho=\sqrt{U_0V_0}\ge1\) by Cauchy–Schwarz at the root. Take \(f_+=V/\rho,\ f_-=U/\rho\). Both rows are nonnegative and their roots multiply to one. Summing \(K\phi_t=2z_{t+1}-z_t\) with the finite weights gives

\[
K(\phi_t)_\omega=\delta^{-1} Z_\omega+2\beta z_b .
\]

Thus the paired projection of these specific dual rows, before division by \(\rho\), is

\[
W_{\rm raw}=(H+\delta K)V+(H-\delta K)U
=K\big((\delta^{-1}-\delta)Z_\omega+2\beta z_b\big).
\tag{2}
\]

By (1) and \(\delta^{-1}-\delta=O(1/b)\), \(\|W_{\rm raw}\|\ll\sqrt{\mathcal D/b}\). Whenever \(\mathcal D\ge2(W_0-1)\) and \(\mathcal D>0\), the dual deficit \(1-g_\omega/\rho\ge1-g_\omega\gg\mathcal D\). The ratio in the activation-trial dual for this pair is therefore \(\gg\sqrt{b\mathcal D}\). In particular, failure of the first credited tail forces \(\|z_b\|^2\gg\sqrt T\) along a prime subsequence by D2, so \(\mathcal D\gg T^{-1/2}\). The above genuine weighted activations then give a dual ratio \(\gg T^{1/4}\). The [coset and pair restrictions](delayed-window-dual-cosets.md) consequently apply to these explicit rows from times \(0,\ldots,b-1\).

The scalar \(\mathcal D\) is comparable to the damped energy up to \(O(1/b)\):

\[
\frac{c\|w\|^2-C}{b}\le\mathcal D\le\frac{C(1+\|w\|^2)}{b},
\tag{3}
\]

where \(w\) is the zero-floor damped fixed point at \(\delta=b/(b+2)\) and \(c,C>0\) are absolute. For the lower bound, nonexpansiveness and \(z_0=0\) imply that \(b^{-1}\sum_{t=0}^b\|z_t\|^2\) controls \(\max_{t\le b}\|z_t\|^2\) up to a constant. If the maximum occurs at \(m\ge b/2\), average \(\|z_m\|\le\|z_t\|+\|z_{m-t}\|\) for \(0\le t\le m\). Otherwise average \(\|z_m\|\le\|z_{m+t}\|+\|z_t\|\) for \(0\le t\le b-m\). Now use (1), the cross-floor \(O(1)\) distance through \(b\), and the [damped norm comparison](delayed-window-damped-energy.md#comparison-at-the-prescribed-horizon).

For the upper bound let \(C_{\rm tr}\) be the primal norm in (4a) of the activation-trial dual. Weak duality gives \(4(\rho-g_\omega)\le C_{\rm tr}\|W_{\rm raw}\|\), and \(C_{\rm tr}\le\|w\|/\delta\). On the actual trajectory through \(b\), the same cross-floor and damped comparisons give \(\max\|z_t\|\le3\|w\|+O(1)\). Equation (2) now yields \(W_0-g_\omega^2\ll(1+\|w\|^2)/b\), using \(g_\omega\le\sqrt{W_0}\). Thus \(\mathcal D=o(T^{-1/2})\) is an equivalent scalar test for the sufficient damped estimate using only the finite actual orbit. The explicit witness implication above starts with failure of the credited tail.

## A local identity on the unchanged rectangular window

Here bars denote the original uniform average on \(a\le t<b\). Set \(Z=\bar z\) and \(D_z=\bar v=(z_b-z_a)/d\). For \(S\) off the root write \(\|x\|_S^2=\sum_{i\in S}|x_i|^2\), and define

\[
\begin{aligned}
O(S)&=\sum_{i\in S}\overline A_+(i)\overline A_-(i),\\
\Gamma(S)&=\frac1d\sum_{t=a}^{b-1}
\left(\|K(\phi_t-\bar\phi)\|_S^2-\|\phi_t-\bar\phi\|_S^2\right).
\end{aligned}
\]

The exact local balance is

\[
O(S)+\frac{1}{2d}\sum_{t=a}^{b-1}\|v_t\|_S^2+
\frac{\|z_b-Z\|_S^2-\|z_a-Z\|_S^2}{2d}
=\frac{\tau|S|}{n}+\|D_z\|_S^2+\frac14\Gamma(S).
\tag{4}
\]

Indeed the update and the identity \(\phi_t(i)^2-z_t(i)^2=4w_i\) give the local energy increment

\[
\|z_{t+1}\|_S^2-\|z_t\|_S^2+\|v_t\|_S^2
=2\tau|S|/n+\tfrac12(\|K\phi_t\|_S^2-\|\phi_t\|_S^2).
\]

Also \(4O(S)=\|\bar\phi\|_S^2-\|Z\|_S^2\) and \(K\bar\phi=Z+2D_z\). Expand \(\|K\bar\phi\|_S^2\), subtract the averaged local energy identity, and use \(2d\langle Z,D_z\rangle_S=\|z_b\|_S^2-\|z_a\|_S^2+\|z_a-Z\|_S^2-\|z_b-Z\|_S^2\). The difference of the two quadratic terms in \(\phi\) is exactly \(\Gamma(S)\) by centering in time. Hence (4) holds for masks selected using the entire trajectory as well as predetermined masks.

## A dichotomy for the first credited tail

At nonroot coordinates define the counting-unit hinge on the actual positive-floor orbit

\[
B_\eta(i)=\left((-z_b(i))_+-|z_a(i)|
-\sum_{a<t<b} A_{+,t}(i)-\eta d/\sqrt n\right)_+ .
\]

The [terminal identity](delayed-window-terminal-occupation.md#%E5%9B%BA%E5%AE%9A%E9%98%88%E5%80%BC%E4%B8%8B%E7%9A%84%E7%AD%89%E4%BB%B7%E6%9D%A1%E4%BB%B6) identifies the desired all-threshold tail with \(\|B_\eta\|_{\mathrm{bulk}}^2=o(\sqrt T)\) for every fixed \(\eta>0\). Using the positive-floor endpoints in this hinge is valid in the stated terminal identity. Equivalently they can be replaced by the zero-floor endpoints at an \(O(1)\) counting-norm cost, keeping the actual positive occupations.

Let

\[
S_\eta=\{i\ne0:B_{2\eta}(i)>0,\ \overline A_-(i)\le B_\eta(i)/4\}.
\]

On \(S_\eta\), put \(x=-z_b(i)>0\). The credit gives \(x-|z_a(i)|\ge B_\eta(i)\), and \(Z_i\ge-\overline A_-(i)\ge-B_\eta(i)/4\). Therefore

\[
|z_b(i)-Z_i|^2-|z_a(i)-Z_i|^2
=(x+z_a(i))(x-z_a(i)+2Z_i)\ \ge B_\eta(i)^2/2 .
\]

Apply (4) and drop its nonnegative overlap and speed terms. The endpoint displacement bound \(\|z_b-z_a\|^2\le2W_0d\) gives \(d\|D_z\|^2=O(1)\), and \(d\tau=O(1)\). Hence \(\|B_{2\eta}\|_{S_\eta}^2\le O(1)+d\,\Gamma(S_\eta)_+\). On the remaining sites with \(B_{2\eta}>0\), \(\overline A_->B_\eta/4=(B_{2\eta}+\eta d/\sqrt n)/4\). Adding the two bounds gives

\[
\boxed{\quad
\|B_{2\eta}\|_{\mathrm{bulk}}^2
\le16\|(\overline A_--\eta d/(4\sqrt n))_+\|_{\mathrm{bulk}}^2
+d\,\Gamma(S_\eta)_++O(1).
\quad}
\tag{5}
\]

In particular a failing sequence must have squared negative-occupation tail \(\gg\sqrt T\), or positive masked covariance transfer \(\Gamma(S_\eta)\gg T^{-1/2}\), on a subsequence at a fixed threshold. The latter is tested on the actual low-occupation receiver, with \(|S_\eta|=O_\eta(n/T)\) by the unconditional terminal energy bound. In operator form it is the pairing of \(K1_{S_\eta}K-1_{S_\eta}\) with the covariance of the *centered* activation history, where \(1_{S_\eta}\) is the diagonal projection. The original positive credit remains in \(S_\eta\), and a large mean of the positive sector alone does not occur in either term in (5).

### A receiver weight that keeps the credit explicitly

All terms in (4) are linear in the coordinate mask, so it also holds for weights \(0\le m_i\le1\) with \(m_0=0\), replacing \(|S|\) by \(\sum_i m_i\). On the positive support of \(B=B_\eta\) put \(x_i=-z_b(i)\), \(C_i=\sum_{a<t<b}A_{+,t}(i)\), and

\[
m_i=\frac{B_i}{x_i+z_a(i)}.
\]

Put \(m_i=0\) elsewhere. On that support \(x_i+z_a(i)\ge x_i-|z_a(i)|\ge B_i>0\). Multiplying the difference of endpoint squares in (4) by \(m_i\) gives exactly \(B_i(x_i-z_a(i)+2Z_i)\). Since \(x_i-z_a(i)\ge B_i+C_i+\eta d/\sqrt n\), (4) implies

\[
\begin{aligned}
\sum_{i\ne0} B_i\big(B_i+C_i+\eta d/\sqrt n+
2\overline A_+(i)-2\overline A_-(i)\big)
+2d\,O(m)+\sum_{t=a}^{b-1}\|v_t\|_m^2
\le 2d\,\frac{\tau}{n}\sum_i m_i+2d\|D_z\|_m^2+\frac d2\Gamma(m).
\end{aligned}
\tag{6}
\]

In particular, with \(Q_\eta(i)=(2\overline A_-(i)-C_i-\eta d/\sqrt n-2\overline A_+(i))_+\),

\[
\|B_\eta\|^2\le
\|Q_\eta\mathbf1_{\{B_\eta>0\}}\|^2+d\,\Gamma(m)_++O(1).
\tag{7}
\]

Here Cauchy–Schwarz and \(2uv\le u^2+v^2\) bound the retained occupation pairing. Formula (7) only charges negative mean activation on the actual receiver and after deducting its positive occupation. It uses one threshold.

### The opposite-sector term at near-critical energy

Let \(U_t=P_+(\phi_t-\bar\phi)\), \(V_t=P_-(\phi_t-\bar\phi)\), and \(c_t=2(g_t-\bar g)\). Then \(K(\phi_t-\bar\phi)=U_t-V_t\) and \(\phi_t-\bar\phi=U_t+V_t+c_t j\). For any receiver weight \(m\) as in (5) or (6),

\[
\Gamma(m)=
-4\,\overline{\langle U_t,mV_t\rangle}
-2\,\overline{c_t\langle j,m(U_t+V_t)\rangle}
-\overline{c_t^2}\langle j,mj\rangle .
\tag{8}
\]

Write \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\). On these receivers \(\sum m_i/n=O_\eta(\mathcal M/T^2)\) by the terminal threshold. The rectangular variance of \(g_t\) is at most a constant times its geometrically weighted prefix variance, since \(\omega_t\asymp1/b\) through the prefix and the best constant for the rectangular variance minimizes its squared error. By (1), (3) and the damped comparisons this variance is \(O(\mathcal M/T)\). Also \(\overline{\|U_t+V_t\|^2}=O(\mathcal M)\). Cauchy–Schwarz thus bounds the middle term of (8) by \(O_\eta(\mathcal M^{3/2}/T^{3/2})\). Its final term is \(O_\eta(\mathcal M^2/T^3)\). In the branch \(\mathcal M=o(T^{2/3})\) these two terms are both \(o(T^{-1/2})\). There, if the first term of (7) is \(o(\sqrt T)\) and the credited tail fails, the signed pairing \(-\overline{\langle U_t,mV_t\rangle}\) must be \(\gg T^{-1/2}\). This isolates the opposite-sector covariance within the first tail problem.

The missing bounds concern the genuine excess negative occupation on the receiver and the true signed covariance transfer. These identities do not give either prime-uniform estimate by themselves.

## Finite replay and a positive covariance control

The [replay](../../research/paley-delayed-masked-budget-check.py) checked (1), (2) and the local equality (4) throughout four prime runs and four square controls for each orientation. At \(\eta=0.005\) the largest prefix discrepancy was below \(4.0\cdot10^{-15}\) and the largest coordinate discrepancy in (4) was below \(3.0\cdot10^{-17}\). All low-occupation masks \(S_\eta\) were empty in these runs. Selected values of the weighted receiver statistic are:

| Order and sign of the multiplier | \(\mathcal D\) | \(\|B_{2\eta}\|^2/\sqrt T\) | \(\sqrt T\,\Gamma(m)\) |
| --- | ---: | ---: | ---: |
| \(997,\ K\) | 0.166698 | 0.027692 | \(-0.0170422\) |
| \(22769,\ K\) | 0.074856 | 0.00309276 | \(-0.00513478\) |
| \(100049,\ K\) | 0.048502 | \(2.86816\cdot10^{-5}\) | \(-4.86323\cdot10^{-4}\) |
| \(1000033,\ K\) | 0.023662 | 0 | \(-7.32930\cdot10^{-6}\) |
| \(997^2,\ K\) | 0.044717 | 0 | \(-4.47486\cdot10^{-6}\) |
| \(997^2,\ -K\) | 0.044717 | 1.665459 | \(-0.00559375\) |

The last two rows have the same scalar deficit by exact reversal symmetry and different observed credited tails. The values are floating-point diagnostics. An additional floating-point sweep over all 329 eligible primes through 5,000 at \(\eta=0.005\) and \(\eta=0.0001\) found no positive \(\sqrt T\,\Gamma(m)>10^{-10}\) and no nonempty \(S_\eta\).

The sign \(\Gamma(m)\le0\) does not follow for a general symmetric reflection with \(K^2=H\). The checker supplies a rational control at \(n=16\). In the nine-dimensional even coordinates with counting weights \(1,2,2,2,2,2,2,2,1\), it projects four explicit integer columns off the constants, then takes \(K=H-2P\) where \(P\) is the counting-orthogonal projector onto their span. Extend \(K\) by the identity on odd coordinates to obtain a reflection on \(\mathbb R^{16}\). Rational arithmetic verifies the reflection identities, and Arb192 verifies the actual positive-floor trajectory at \(a=1,b=12,\eta=1/200\). Only frequency \(8\) has \(m_i>0\). The interval for \(\Gamma(m)\) lies inside \([0.00024307001420693513,0.00024307001420693515]\). This rejects a sign argument using only the reflection identities and actual iteration. A Paley-specific sign estimate or the weaker required scale \(o(T^{-1/2})\) remains open.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-masked-budget-check.py \
  --primes 997 22769 100049 1000033 --square-roots 31 151 313 997 \
  --reflection-control
~~~
