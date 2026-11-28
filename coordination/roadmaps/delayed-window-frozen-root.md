# Full root response and the frozen tangent

The full centered root response can be compared to a frozen tangent through a single spatial resolvent and a signed time-dependent defect. For the frozen response, the operator and Hilbert–Schmidt norms have the same order after scaling. A finite replay indicates that freezing introduces a small difference, while a bound that charges each slope difference separately can be much larger. The deductions await independent review.

## The full response and a static resolvent

Keep the original \(T,a,b,d,w_i\), trajectory, centered space \(H\mathbb R^n\), and matrices \(B_t=(I+KM_t)/2\) from the [root response](delayed-window-root-response.md). Let \(e_0\) be the spatial coordinate vector at the root, \(q=He_0\), and \(k=K e_0\). To distinguish it from \(e_0\), write \(\varepsilon_t(i)=2\sqrt{w_i}/\phi_t(i)\) for the diagonal attenuation. Let \(C:\mathbb R^b\to H\mathbb R^n\) take a scalar root input history \(c\) to the mean over state times \(j=a+1,\ldots,b\) of

\[
X_{t+1}=B_tX_t+\varepsilon_t(0) k c_t,\qquad X_0=0 .
\]

This is the adjoint of the full root observation map in the previous note. The original delayed mean differs from \(C\mathbf1\) by at most \(\sqrt8\) in counting norm. Hence \(\|C\mathbf1\|^2=o(\sqrt T)\) suffices for the whole-window energy bound and the first credited tail. The operator estimate \(\|C\|_{\rm op}^2=o(T^{-1/2})\) is sufficient as well.

Choose a constant real diagonal \(M_\star\) with entries in \([-1,1]\), and \(B_\star=(I+K M_\star)/2\) on the centered space. The frozen map \(C_\star\) uses \(B_\star\) at every step and retains the actual root attenuations \(\varepsilon_t(0)\). Fix \(\rho=1-1/b\) and put \(y=(I-\rho B_\star)^{-1}k\). The column from source time \(t\) is

\[
(C_\star)_t=\frac{\varepsilon_t(0)}{d}\sum_{j=u_t}^{v_t-1} B_\star^j k,
\quad u_t=\max(a-t,0),\quad v_t=b-t .
\]

Because \(k=(I-B_\star)y+(1-\rho)B_\star y\), the power sum is the difference of two powers applied to \(y\) plus a sum of \(v_t-u_t\) powers multiplied by \(1-\rho\). As \(\|B_\star\|\le1\), this gives \(\|C_\star\|_{\rm HS}^2\ll \|y\|^2/T\).

For a reverse bound, use the input \(c_t=\varepsilon_t(0)^{-1}\). Its squared norm is \(b+\frac14\sum_{t<b}|z_t(0)|^2=O(T)\) by the [root square-mean bound](delayed-window-cross-scale-activation.md#a-finite-covariance-bound). Its output is the delayed mean of \(x_{t+1}=B_\star x_t+k\) from zero. Put \(y_0=\rho y\) and \(c=\rho^{-1}-1\). The affine map sends \(y_0\) to \((1+c)y_0\), and by nonexpansiveness \(\|x_a-y_0\|\le (1+ac)\|y_0\|\). Expanding \(\|x_{t+1}-(1+c)y_0\|^2\le\|x_t-y_0\|^2\) and summing from \(a\) to \(b-1\) gives

\[
2dc\,\langle y_0,C_\star(\varepsilon(0)^{-1})\rangle
\ge \big(d(2c+c^2)-(1+ac)^2\big)\|y_0\|^2 .
\]

The coefficient on the right tends to one. Thus, for sufficiently large \(T\), uniformly in the frozen diagonal,

\[
\boxed{\quad \|C_\star\|_{\rm op}^2\asymp
       \|C_\star\|_{\rm HS}^2\asymp T^{-1}\|y\|^2 .\quad}
\tag{1}
\]

The same comparison is insensitive to a root attenuation that is small at a few times, because only the sum of its inverse squares was used.

## A scalar spatial condition

The nonnormal power sum in (1) can be replaced by a self-adjoint spatial resolvent. On the centered space define

\[
A_\star=(2-\rho)K-\rho HM_\star H,\qquad h=2(1-\rho).
\]

Indeed \(2K(I-\rho B_\star)=A_\star\), so \(A_\star y=2q\). Since \(K\) is an isometry on this space and \(\|B_\star\|\le1\), the spectrum of \(A_\star\) excludes \((-h,h)\). By the spectral theorem,

\[
\frac{h}{8}\|y\|^2\ \le\
-\Im\langle q,(A_\star+ih I)^{-1}q\rangle\
\le\frac{h}{4}\|y\|^2 .
\tag{2}
\]

Here the complex inner product is linear in its second argument. Let \(\mu_\star\) be the spectral measure of \(A_\star\) at \(q\), so \(\mu_\star([-u,u])=\|\mathbf1_{[-u,u]}(A_\star)q\|^2\). A sufficient spatial estimate is \(\mu_\star([-u,u])\ll u^{3/2+\delta}\) uniformly for \(h\le u\le1\), for any fixed \(\delta>0\). In fact, for \(0<\delta<1/2\) the dyadic sum for \(\|y\|^2=4\int\lambda^{-2}\,d\mu_\star(\lambda)\) would give \(O(T^{1/2-\delta})\). One may decrease any larger \(\delta\) to fit that range.

The contraction by itself gives a weaker estimate. For unit \(v\) in the spectral interval \([-u,u]\), one has \(2-\rho\le \rho\|M_\star v\|+u\). For \(u\le1\) and large \(T\) it follows that \(\sum_i(1-M_\star(i)^2)|v_i|^2\ll u\). Taking the largest root coefficient in that spectral space yields

\[
(1-M_\star(0)^2)\,\mu_\star([-u,u])\ll u .
\tag{3}
\]

Thus a further rooted spectral estimate would be needed even when the root slope stays away from \(\pm1\). The frozen choice \(M_\star=M_1\) is already a function of a single column of \(K\), since \(z_1=(1-1/\sqrt{Tn})K e_0\). Choosing a macroscopic time instead uses more of the actual orbit.

## The signed freezing defect

For the unit input at time \(s\) let \(X^{\star,s}_t=0\) for \(t\le s\), and \(X^{\star,s}_t=\varepsilon_s(0)B_\star^{t-s-1}k\) after \(s\). Subtract the two linearized evolutions. For each test vector \(v\), the difference in the delayed output in this column is exactly

\[
\langle v,(C-C_\star)_s\rangle
=\frac12\sum_{t>s}
\left\langle K r_{t+1}(v),(M_t-M_\star)X^{\star,s}_t\right\rangle ,
\tag{4}
\]

where \(r\) is the actual adjoint from the [weighted root identity](delayed-window-root-response.md#control-of-every-time-coordinate-input). In particular the original first-tail energy criterion follows if the scalar in (2) is \(o(T^{-1/2})\) and the signed defect \(\|(C-C_\star)\mathbf1\|\) is \(o(T^{1/4})\). Controlling \(\|C-C_\star\|_{\rm HS}^2=o(T^{-1/2})\) would suffice even for the full operator comparison.

An unsigned upper bound on that last squared norm is

\[
Q_\star=
\frac12\sum_{s=0}^{b-1}\sum_{t>s}\beta_t
  \inf_{c\in\mathbb R}\sum_i
\frac{|((M_t-M_\star)X^{\star,s}_t)_i-c|^2}{\varepsilon_t(i)^2},
\qquad \beta_t=\min\left(1,\frac{b-t}{d}\right).
\tag{5}
\]

This follows by Cauchy–Schwarz and the weighted adjoint loss, using that \(K r_{t+1}\) is centered. The subtracted constant is free separately for each term. Equation (4) preserves cancellation across time and space. The bound (5) spends that cancellation, even with the optimal constant.

## Finite replay

The [checker](../../research/paley-delayed-frozen-root-check.py) propagates all root impulse columns and computes the frozen resolvent using a linear solve. It also computes the centered defect charge (5). The results are floating point.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-frozen-root-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-frozen-root-check.py \
  --freeze first --primes 997 8209 22769 --square-roots 97
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-frozen-root-check.py \
  --primes 100049 --square-roots
```

With \(M_\star=M_{2T}\), the seven prime runs had \(T\|C\|_{\rm op}^2\) between \(1.165\) and \(1.471\). The constant time input captured between \(95.7\%\) and \(97.5\%\) of the top gain in the normalization \(\|C\mathbf1\|^2/(b\|C\|_{\rm op}^2)\). The exact freezing difference is computed by subtracting the two floating response matrices. Its nominal bound \(Q_\star\) can be much larger even with centering in (5).

| Field order | \(T\) | \(T\|C\|_{\rm op}^2\) | \(\|y\|^2\) | \(T\|C-C_\star\|_{\rm HS}^2\) | \(T Q_\star\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 997 | 8 | 1.2871 | 4.9205 | 0.01519 | 3.764 |
| 8209 | 17 | 1.4078 | 5.3068 | 0.01686 | 35.890 |
| 22769 | 23 | 1.4705 | 5.6455 | 0.02046 | 106.535 |
| 100049 | 37 | 1.4595 | 5.6122 | 0.01901 | 257.284 |
| \(97^2\) | 17 | 2.0007 | 12.5657 | 0.01979 | 41.885 |
| \(151^2\) | 23 | 2.0134 | 13.2389 | 0.01954 | 76.367 |

Freezing at the first iterate increased the scaled differences at \(p=997,8209,22769\) to \(0.0881,0.2008,0.2725\), respectively. The corresponding squared resolvent norms were \(4.6757,5.7705,6.4543\). These finite values motivate testing the rooted spectral measure for the explicit first-iterate diagonal. They also indicate why a freezing proof should retain the signed defect in (4). The uniform scalar and defect estimates are open.
