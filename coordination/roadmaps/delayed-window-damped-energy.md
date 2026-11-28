# Damped energy and the first delayed window

This draft continues the first ordered estimate after [R220](../checkpoints/round-220.md). It gives a constant-factor comparison between the zero-floor orbit on its prescribed horizon and a contractive stationary problem. It also gives an equivalent test on the **centered mean of the actual positive-floor activation**. The uniform prime estimate remains open. The deductions await independent mathematical review.

## Comparison at the prescribed horizon

Let \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\) and \(\tau=1/T\). Norms are counting norms, and \(J\) projects onto the constants. Let \(\Phi(x)_0=\sqrt{x_0^2+4}\) and \(\Phi(x)_i=|x_i|\) off the root. Write

\[
G(x)=\tfrac12(x+K\Phi(x)),\qquad z_0=0,\quad z_{t+1}=G(z_t).
\]

Here \(z_t\) is the zero-floor orbit. The multiplier \(K\) satisfies \(K^2=I-J\) and is self-adjoint. Both \(\Phi\) and \(G\) are nonexpansive. At quadratic width \(r=1/(b+1)\), let \(w\) be the unique fixed point of

\[
D(x)=\frac{1-r}{1+r}K\Phi(x)=\frac b{b+2}K\Phi(x).
\]

This is the zero-bulk-width damping of [the reciprocal quadratic programs](../../research/quadratic-theta.md#damped-fixed-point-and-an-exact-residual-bracket). It gives exactly \(G(w)=(1+1/b)w\). More generally write \(c=r/(1-r)\), so \(G(w)=(1+c)w\).

By induction, \(\|z_t-w\|\le(1+tc)\|w\|\). Therefore

\[
\max_{0\le t\le b}\|z_t\|\le(2+bc)\|w\|=3\|w\| .
\tag{1}
\]

For the reverse comparison, nonexpansiveness applied to \(z_t,w\) gives
\(\|z_{t+1}-(1+c)w\|^2\le\|z_t-w\|^2\). Expanding and summing over \(a\le t<b\) yields

\[
2dc\left\langle w,\frac1d\sum_{t=a}^{b-1}z_{t+1}\right\rangle
\ge \bigl(d(2c+c^2)-(1+ac)^2\bigr)\|w\|^2+\|z_b-w\|^2 .
\tag{2}
\]

At \(c=1/b\) and \(a=o(b)\) the coefficient of \(\|w\|^2\) tends to one. Thus the norm of the delayed average on the left is at least \((1/2-o(1))\|w\|\), while (1) bounds it above. For the whole prefix \(a=0\), the coefficient is \(1+1/b\), and the reverse norm constant can be taken to be \(2/(1+1/b)\).

## The activation statistic in the actual window

Averaging the exact update gives

\[
K\overline{\Phi(z)}_{[a,b)}-\bar z_{[a,b)}=2(z_b-z_a)/d .
\]

The zero-floor energy identity implies \(\|z_t\|\le\sqrt{2t}\). In particular the right side and the difference between the left- and right-endpoint averages of \(z_t\) are \(O(T^{-1/2})\) in counting norm. Since \(\|Kf\|=\|(I-J)f\|\), the zero-floor version of the activation statistic is equivalent to the left side of (2) in the range relevant here.

Now use the **actual** floor \(\tau=1/T\). Write \(\Phi_t^\tau\) for its total activation and \(\Phi^0_t=\Phi(z_t)\). The [cross-floor budget](../../research/gpt-isolated-audit-220.md#a-the-r219-audits-section-e) gives \(\|z_t^\tau-z_t\|^2\le2t\tau(1-1/n)\). The Euclidean length in the two coordinates \((z_i,2\sqrt{w_i})\) is 1-Lipschitz, so

\[
\|\Phi_t^\tau-\Phi_t^0\|^2
\le \|z_t^\tau-z_t\|^2+4\tau(1-1/n)
\le 2(t+2)\tau .
\]

The norm error between the two window averages is \(O(1)\). In particular, at the original floor and window the following three propositions are equivalent:

\[
\begin{aligned}
&\|w\|^2=o(\sqrt T),\\
&\max_{0\le t\le4T}\|z_t\|^2=o(\sqrt T),\\
&\left\|(I-J)\frac1d\sum_{t=a}^{b-1}\Phi_t^\tau\right\|^2=o(\sqrt T).
\end{aligned}
\tag{3}
\]

Each gives the uncredited terminal hinge bound and hence the first **credited** tail by D2. The squared hinge at any fixed \(\eta>0\) is bounded by \(n\|z_b\|^2=o(n^{7/6})\) before normalization. D2 retains its stated threshold and transfers to the positive-floor \(o(\sqrt n)\) tail. Equivalence of (3) to the credited tail is open. [R220 audit of D2 and the two tails](../../research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

The centered-activation test in (3) can omit the root. Let \(g_t^\tau=\sum_i\Phi_t^\tau(i)/(2\sqrt n)\). At this floor the energy budget gives \(\sum_{t<b}(g_t^\tau)^2\le (1+\tau)b\). The root recursion is the convolution of \((K\Phi_t^\tau)_0\) with nonnegative weights of sum at most one, and the entry bound gives \(|(K\Phi_t^\tau)_0|\le 2\sqrt{p/n}\,g_t^\tau\). Consequently \(\sum_{t<b}|z_t^\tau(0)|^2=O(b)\), so the delayed root activation has average \(O(1)\). Its centered squared contribution is \(O(1)=o(\sqrt T)\).

The quadratic certificate can instead target a scalar. Put \(g_r=\sum_i\Phi(w)_i/(2\sqrt n)\). The fixed-point equation and \(\|\Phi(w)\|^2=\|w\|^2+4\) give

\[
1-g_r^2=\frac{r}{(1-r)^2}\|w\|^2.
\]

Thus the new stationary estimate is \(1-g_r^2=o(T^{-1/2})\), with no estimate of the marked activation required at this step. Bounded energy at a wider width \(r_p=o(n^{-1/4})\) would also give (3) by the general comparison \(2+bc\) in (1).

There is a separate link to the ordinary theta endpoint. The [quadratic cross-secant comparison](../../research/parallel-quadratic-limit-9.md#exactly-which-theta-witnesses-the-path-selects) gives \(|\log M_+(r)-\log M_+(0)|\ll r n^{1/4}\sqrt{H_r}\). In that notation \(H_r=M_+(r)\|w\|^2/(1-r)^2\). The comparison is therefore \(o(1)\) at this width provided (3) holds. In that case the ordinary theta limit reduces to the **separate** marked test \(M_+(r)\to1\). Neither assertion is supplied by the other alone. The ordered nonzero-frequency Jacobi estimate retains its separate status.

## Finite residual certificates

For a rounded trial \(x\) the contraction estimate is

\[
\|x-w\|\le\frac{b+2}{2}\left\|x-\frac b{b+2}K\Phi(x)\right\|.
\]

The checker proposes an even trial by the R220 FFT multiplier. It computes the residual via Parseval in 128-bit Arb from the exact integer-rounded trial and its corresponding activation, including the nonlinear root value. The distance interval then encloses the energy of the actual unique fixed point. The undamped diagnostic columns are floating point.

| Prime \(p\) | \(T\) | \(\|w\|^2/\sqrt T\), outward upper | Nearby square | \(\|w\|^2/\sqrt T\), outward upper |
| ---: | ---: | ---: | ---: | ---: |
| 997 | 8 | 1.571850 | \(31^2\) | 2.722334 |
| 22769 | 23 | 1.118146 | \(151^2\) | 2.593818 |
| 100049 | 37 | 0.889774 | \(313^2\) | 2.640134 |
| 1000033 | 80 | 0.618980 | \(997^2\) | 2.448154 |

The unscaled energy at the four primes is between 4.4458 and 5.5364. The first three prime–square pairs replayed with identical displayed output at 192 bits. These are finite enclosures and show different behavior from the displayed finite square controls. A uniform prime estimate, for example via the centered activation or the common mass in (3), is still needed.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-damped-window-certificate.py \
  --primes 997 22769 100049 1000033 --square-roots 31 151 313 997
```

[Verifier](../../research/paley-damped-window-certificate.py) · [Outward records](../../research/paley-damped-window-certificates.jsonl)
