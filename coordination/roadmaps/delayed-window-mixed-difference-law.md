# A mixed difference law on the actual credited receiver

This draft studies a diffuse spatial obstruction to the first delayed-window estimate. It centers the mixed difference profile of the original receiver and the clipped terminal source, then identifies the exact minimum-energy shape. The arithmetic input is Jacobi equidistribution. The deductions await independent review.

## The off-diagonal mixed difference identity

Use counting norms, \(G=\widehat Q\), \(n=(p-1)/2\), and the actual positive-floor orbit of the original delayed window. Put \(q=d/\sqrt n\), \(x=(-z_b)_+\), and write

\[
B=B_\eta=(x-|z_a|-C-\eta q)_+,\qquad
C=\sum_{a<t<b} A_{+,t},\qquad
f=(x-\ell)_+,\quad \ell=\frac{\sqrt T}{\sqrt n\log^2(2+T)} .
\]

Both \(B\) and \(f\) are set to zero at the root. Thus \(B\) uses the full original credit and \(f\) is the same light clipping as in the [signed transport reduction](delayed-window-signed-sector-obstruction.md#the-actual-signed-convolution), here at the positive-floor endpoint. The [floor comparison](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) changes \(f\) from the clipped zero-floor endpoint by \(O(1)\) in norm. Equation (2) of the signed transport draft then gives

\[
\epsilon=\|P_+ f\|=O\big(T^{1/4}/\sqrt{\log(2+T)}\big),
\qquad P_+=(I-J+K)/2 .
\tag{1}
\]

Define the mixed difference profile \(D_h=\sum_i B_i f_{i+h}\), its mean \(\bar D=\|B\|_1\|f\|_1/n\), and the centered zero-shift value \(A=D_0-\bar D\). At each fixed \(\eta>0\), eventually \(\ell<\eta q\). Then on \(\{B>0\}\) the clipped source equals \(B+|z_a|+C+\eta q-\ell\). In particular

\[
D_0=\|B\|^2+\langle B,|z_a|+C\rangle+(\eta q-\ell)\|B\|_1,
\qquad \bar D\le\frac{\|f\|_1}{n(\eta q-\ell)}D_0.
\tag{2}
\]

The [logarithmic instantaneous mass bound](../../research/astra-iterate-8.md#a-logarithmic-bound-for-instantaneous-mass) gives \(\|f\|_1=O(\sqrt n\log(2+T))\), so \(A=(1-o(1))D_0\) whenever \(B\ne0\).

Use \(k=Ke_0\) and let the superscript \(\circ\) mean orthogonal projection away from \(\mathbf1\) and \(e_0\) in the space of shifts. Thus \(D^\circ_0=k^\circ_0=0\), and for \(h\ne0\) subtract the respective off-diagonal means. The multiplier is even and \(\sum_hk_h=0\), \(k_0=-1/n\), \(\|k\|^2=1-1/n\). The diagonal value follows by summing \(s(x)=\chi(1-x)\) over the nonzero squares. Put \(\zeta=(n-2)/(n-1)\), so \(\|k^\circ\|^2=\zeta\). Then

\[
\begin{aligned}
\langle k,D\rangle&=\langle B,Kf\rangle=-A+2e,
& e&=\langle B,P_+f\rangle,\\
\langle k^\circ,D^\circ\rangle&=-\zeta A+2e.
\end{aligned}
\]

The first line uses \((I+K)f=Jf+2P_+f\). The second line subtracts the inner product of the two zero-shift components, which equals \(-A/(n-1)\). For \(A>0\) define \(\gamma=1-2e/(\zeta A)\). For \(h\ne0\) set \(Y_h=\sqrt n D_h^\circ/A\), \(X_h=-\gamma\sqrt n k_h^\circ\). The exact square decomposition is

\[
\boxed{\qquad
\frac{\|D^\circ\|^2}{A^2}=
\zeta\gamma^2+\frac1n\sum_{h\ne0}(Y_h-X_h)^2 .
\qquad}
\tag{3}
\]

On any subsequence on which \(\|B\|^2\ge c\sqrt T\) with fixed \(c>0\), (1)–(2) give \(|e|/A=O_c(1/\sqrt{\log(2+T)})\) and \(\gamma\to1\). Thus the off-diagonal centered difference energy has to be at least \((1-o(1))A^2\), with \(A\ge(1-o(1))\|B\|^2\). In particular an \(o(T)\) bound on \(\|D^\circ\|^2\) at each fixed threshold suffices for the original tail. This uses no hypothesis on \(M\) or early velocity beyond (1).

## The law forced by minimum energy

For \(h\ne0\), lift \(h\) from \(Q\) to a multiplicative character \(\alpha\) of \(\mathbb F_p^\times\). Inserting the square indicator writes \(nk_h\) as \((J(\alpha,\chi)+J(\alpha\chi,\chi))/2\). Inversion in the second Jacobi sum gives \(J(\bar\alpha,\chi)\), the conjugate of the first. The two lifts therefore give the same real value, with the trivial pair excluded exactly when \(h=0\). The [uniform angular discrepancy theorem of Xi](https://arxiv.org/abs/1809.04286), Theorem 1.1, implies interval discrepancy \(O(p^{-1/4})\) between the off-diagonal law of \(\sqrt n k_h^\circ\) and the law of

\[
\sqrt{p/n}\cos\Theta-1/(\sqrt n(n-1)),\qquad \Theta\text{ uniform on }[0,2\pi].
\]

For each interval in the real line, the inverse image on the circle is at most two intervals. Along a failing sequence \(\gamma\to1\), so the empirical law of \(X\) converges in quadratic transport distance to the centered arcsine law \(\mathcal A\) on \([-\sqrt2,\sqrt2]\). Its variance is one.

Let \(\mu_Y,\mu_X\) denote the two empirical laws on the \(n-1\) nonzero shifts. Pairing by the actual shift is one coupling, so (3) yields

\[
\frac{\|D^\circ\|^2}{A^2}\ge\zeta\gamma^2+(1-1/n)\,W_2(\mu_Y,\mu_X)^2 .
\tag{4}
\]

Thus if a failing sequence has \(\|D^\circ\|^2/A^2\to1\), it must have \(W_2(\mu_Y,\mathcal A)\to0\). A diffuse model with unit-variance Gaussian or centered unit-Poisson difference law cannot have this minimum energy. This is a test of the weighted difference law. The argument uses no support bound or small-sumset assumption. With equally weighted empirical laws the \(W_2\) term in (4) is the mean squared difference of their increasingly sorted values, by the one-dimensional rearrangement inequality.

There is a sorted-law test that still applies when the variances are large. Use \(X_h^0=-\sqrt n k_h^\circ\) here. The exact projection gives \(n^{-1}\sum_{h\ne0}Y_hX_h^0=\zeta\gamma\to1\). The quantile of the law of \(X^0\) differs uniformly from \(Q_{\mathcal A}(t)=-\sqrt2\cos(\pi t)\) by \(O(p^{-1/4})\). In fact the discrepancy brackets the empirical quantile between continuous quantiles at \(t\pm O(p^{-1/4})\), with the parameters clipped to \([0,1]\) since the support lies in the comparison interval. The continuous quantile is uniformly Lipschitz, and changing its amplitude from \(\sqrt{p/n}\) to \(\sqrt2\) costs \(O(n^{-1})\).

For \(u=\sqrt n\,\bar D_{\ne0}/A\) we have \(Y_h\ge-u\) and mean zero off the diagonal, so \(\mathbb E|Y|\le2u\) for the empirical law. Equation (2) gives \(u=O_\eta(\sqrt T\log(2+T))\); hence the quantile replacement costs \(O_\eta(p^{-1/4}\sqrt T\log(2+T))=o(1)\). Rearrangement now gives the necessary condition

\[
\boxed{\qquad
\mathcal R(Y):=\int_0^1Q_{\mu_Y}(t)Q_{\mathcal A}(t)\,dt
=\frac{\sqrt2}{\pi}\int_{\mathbb R}\sin\big(\pi F_{\mu_Y}(v)\big)\,dv
\ \,\ge1-o(1) .\qquad}
\tag{4a}
\]

Here \(F_{\mu_Y}\) is the cumulative distribution of the empirical law. For the second equality write an integrable quantile by its positive and negative layers and integrate \(Q_{\mathcal A}\) on the intervals cut by the cumulative distribution. The constant term cancels because \(\mathcal A\) has mean zero. At finite orders the integral is the sum of successive gaps of the increasingly sorted values, with gap \(j\) weighted by \((\sqrt2/\pi)\sin(\pi j/(n-1))\). In particular a uniform upper bound \(\mathcal R(Y)\le1-c\), for a fixed \(c>0\) on purported failing subsequences, rules them out even without control of the second moment.

If \(\mu_Y\) converges in \(W_1\) to the law of \(\sigma(P-1)\), with \(P\) Poisson of mean one and \(\sigma\ge0\), (4a) gives

\[
1\le\sigma J_P,
\qquad J_P=\frac{\sqrt2}{\pi}\sum_{j=0}^\infty\sin\big(\pi\Pr(P\le j)\big).
\]

For the formula apply (4a) to the stepwise Poisson distribution. The first eight terms and the bound \(\sin(\pi F)\le\pi(1-F)\) on the rest give \(0.889510<J_P<0.889513\). For the upper tail, \(\sum_{j\ge8}\Pr(P>j)=e^{-1}\sum_{k\ge9}(k-8)/k!\le100e^{-1}/(81\cdot9!)\). The finite terms are enclosed by the replay. Thus a \(W_1\) limit of this shape requires \(\sigma^2>1.263\), irrespective of any additional variance in rare shifts. With \(W_2\) convergence, the variance of the normalized profile itself converges to \(\sigma^2\).

## Two quantitative obstructions to saturation

The nonnegative mixed profile gives \(Y_h\ge-u\), where \(u=\sqrt n\,\bar D_{\ne0}/A\) and \(\bar D_{\ne0}=(\|B\|_1\|f\|_1-D_0)/(n-1)\). Apply the squared distance to \([-u,\infty)\) in (3) to obtain the finite bound

\[
\frac{\|D^\circ\|^2}{A^2}\ge\zeta\gamma^2+
\frac1n\sum_{h\ne0}(\gamma\sqrt n,k_h^\circ-u)_+^2 .
\tag{5}
\]

Consequently if \(\limsup u\le u_0<\sqrt2\) on a failing sequence, then \(\liminf\|D^\circ\|^2/A^2\ge1+\int (x-u_0)_+^2\,d\mathcal A(x)\). For \(u_0=1\) the gain is \(1/2-3/(2\pi)\), about \(0.0225\), by integrating \((\sqrt2\cos\theta-1)^2/\pi\) over \([0,\pi/4]\). This example only uses the baseline and nonnegativity.

There is also a quantitative obstruction for repeated difference values. Let \(\Lambda\subset\mathbb R\) be a set of at most \(r\) levels, and \(d_\Lambda=\big((n-1)^{-1}\sum_{h\ne0}\operatorname{dist}(Y_h,\Lambda)^2\big)^{1/2}\). If \(r=o(p^{1/4})\) and \(1/2\le\gamma\le2\), then uniformly in \(\Lambda\), for an absolute \(c_0>0\),

\[
\frac{\|D^\circ\|^2}{A^2}\ge
\zeta\gamma^2+(1-1/n)(c_0/r-d_\Lambda)_+^2 .
\tag{6}
\]

Indeed on a fixed central interval, for example \([-1/4,1/4]\), the comparison law of \(X\) has density bounded above and below by positive absolute constants. The union of radius \(c_1/r\) neighborhoods of the levels occupies at most \(2c_1\) length of that interval. By interval discrepancy, the empirical mass discarded there is \(O(c_1+rp^{-1/4})\). Choose \(c_1\) small enough to leave a fixed positive fraction of the \(X\)'s at distance at least \(c_1/r\) from every level. The triangle inequality for distances and (3) give (6). One may allow a different set of levels at every prime. In particular exact or asymptotically accurate bounded-level profiles require a fixed surplus above the minimum along a failing sequence. Flat packets with bounded mixed difference multiplicities are one instance when their approximation in the normalized off-diagonal counting norm has vanishing error.

The lower bounds isolate a range of diffuse profiles that cannot realize the minimum. A prime-uniform upper bound on the actual off-diagonal energy, or an upper bound on its signed Jacobi pairing at higher energy, is still needed for the first tail.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-mixed-difference-check.py \
  --primes 5 53 997 12553 22769 100049 1000033 \
  --square-roots 31 151 313 --poisson-certificate
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-mixed-difference-check.py \
  --primes 53 997 22769 --eta 0.05
```

The [replay](../../research/paley-delayed-mixed-difference-check.py) uses the actual positive-floor receiver, both the clipped source and the full terminal negative activation, and the original multiplier sign. The floating-point checks compare the FFT correlations with direct shifts, the diagonal-removed decomposition, the sorted-law and half-line lower bounds, and the two finite evaluations of (4a). At \(p=1000033,\eta=0.005\), the clipped profile has \(A=0.0002268434\) and \(\|D^\circ\|^2/A^2\approx573.66\). Its absolute \(\|D^\circ\|^2/T\) is about \(3.69\cdot10^{-7}\). This finite example has small absolute energy and a large ratio. The minimum-energy classification is stated on sequences with a critical credited hinge. The separate 128-bit Arb calculation encloses the eight-term Poisson expression and its analytic tail, with lower and upper endpoints approximately \(0.8895104668625707\) and \(0.8895122368593013\).
