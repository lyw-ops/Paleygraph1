# A filtered prefix paired with the original delayed window

The velocity term in the [cross-scale activation bound](delayed-window-cross-scale-activation.md) combines with the energy increment into a signed endpoint distance. This gives a covariance test for the first credited tail using only states through the original end time. One of the two averages uses precisely the original delayed window. The covariance estimate over primes is open, and the deductions await independent review.

## An exact identity for overlapping windows

Use the positive-floor trajectory and counting norms of the cross-scale bound. Thus \(z_0=0\), \(z_{t+1}=(z_t+K\phi_t)/2\), \(v_t=z_{t+1}-z_t\), \(H=I-\mathbf1\mathbf1^{\mathsf T}/n=K^2\), \(A_{\pm,t}=(\phi_t\pm z_t)/2\), \(W=\sum_iw_i\), and \(g_t=\sum_i\phi_t(i)/(2\sqrt n)\). Fix an integer \(h\ge1\). On times \([0,h)\) use triangular weights \(\omega_t=2(h-t)/(h(h+1))\). On \(I=[r,r+L)\) use uniform weights, with \(r\ge0,L\ge1\). Use subscripts \(0,1\) for these two averages of \(A_+,A_-,z,v,g\), denoted \(U_i,V_i,Z_i,D_i,g_i\). Write

\[
Y=h(W-g_0^2),\qquad E(h)=\max_{t\le h}\|z_t\|^2,
\qquad R=\langle U_0,V_1\rangle+\langle V_0,U_1\rangle-2W\ge0 .
\]

The inequality for \(R\) follows at each spatial coordinate from \(U_iV_i\ge w\), by Cauchy–Schwarz in time and \(A_{+,t}A_{-,t}=w\). The [triangular mass identity](delayed-window-cross-scale-activation.md#the-triangular-mass-identity) gives

\[
Y\ge\frac{1}{h+1}\sum_{t=1}^h\|z_t\|^2\ge \frac{E(h)}8.
\tag{1}
\]

Set \(F_0=0\), \(F_{t+1}=(F_t+\phi_t)/2\), so \(z_t=K F_t\). Define

\[
\widetilde\Psi_0=\frac1h\sum_{t=1}^h F_t
 =\frac1h\sum_{t=0}^{h-1}(1-2^{-(h-t)})\phi_t,\qquad
\Psi_1=\frac1L\sum_{t\in I}\phi_t,\qquad
\widetilde{\mathcal C}_{h,I}=\langle H\widetilde\Psi_0,H\Psi_1\rangle,
\qquad \kappa=\frac{2h}{h+1}.
\]

The triangular displacement is \(hD_0=\kappa K\widetilde\Psi_0\). From \(K Z_1=H\Psi_1-2 K D_1\), we get \(\kappa\widetilde{\mathcal C}_{h,I}=\langle hD_0,Z_1+2D_1\rangle\). Substitute into the exact mixed contact

\[
2W+R=2g_0g_1+\langle D_0,Z_1\rangle+\langle Z_0+2D_0,D_1\rangle .
\]

This cancels the entire term pairing \(D_0\) with \(D_1\). Now use \(2W-2g_0g_1=(W-g_0^2)+(W-g_1^2)+(g_0-g_1)^2\) and sum the energy increment on \(I\). Completing the endpoint distance gives

\[
\boxed{\begin{aligned}
\kappa\widetilde{\mathcal C}_{h,I}
={}&Y+\frac{h}{2L}\left(\|z_{r+L}-Z_0\|^2-\|z_r-Z_0\|^2\right)\\
&+\frac{h}{2L}\sum_{t\in I}\|v_t\|^2
+h\operatorname{Var}_I(g_t)+h(g_0-g_1)^2+hR .
\end{aligned}}
\tag{2}
\]

In particular the late displacement is kept with its sign through the endpoint energy telescope. Overlap of the time windows does not change (2).

For \(0\le r\le h\), nonexpansiveness gives \(\|z_r-z_t\|\le\|z_{|r-t|}\|\). Jensen and \(\omega_t\le2/(h+1)\) give

\[
\|z_r-Z_0\|^2\le\sum_{t<h}\omega_t\|z_{|r-t|}\|^2
\le \frac4{h+1}\sum_{t=1}^h\|z_t\|^2\le4Y .
\]

At \(r=h\) every positive lag occurs just once, giving \(2Y\) in place of \(4Y\). Thus

\[
\kappa\widetilde{\mathcal C}_{h,I}\ge(1-2h/L)Y\quad(0\le r\le h),
\qquad
\kappa\widetilde{\mathcal C}_{h,I}\ge(1-h/L)Y\quad(r=h).
\tag{3}
\]

## An equivalent whole-prefix energy test within the original horizon

Now take \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(\tau=1/T\), and \(I=[a,b)\). For \(h=T\) we have \(r=a\le T\) and \(d\ge3T\). Nonexpansiveness gives \(\|z_t\|\le4\sqrt{E(T)}\) for \(0\le t\le4T\) by partitioning the lag into at most four pieces. Also \(\|H\widetilde\Psi_0\|\le\sqrt{E(T)}\) by \(K F_t=z_t\), and \(\|H\Psi_1\|\le (1+4/d)\sqrt{E(b)}\) by the update telescope. Equations (1) and (3) give the two-sided comparison

\[
E(4T)\asymp\widetilde{\mathcal C}_{T,[a,b)} .
\tag{4}
\]

The ordinary prefix average \(\Psi_0=h^{-1}\sum_{t<h}\phi_t\) differs from \(\widetilde\Psi_0\) by \(F_h/h\). At \(h=T\) this changes the covariance by \(O(E(4T)/T)=O(W)\). Centering over just the unmarked sites costs \(O(W)\) by the [root square-mean bound](delayed-window-cross-scale-activation.md#a-finite-covariance-bound), using \(0\le\widetilde\Psi_0\le\Psi_0\) coordinatewise and \(b/d\le4/3\). Hence any of these covariance versions can be used at the little-oh scale. At \(h=a\), the second inequality of (3) instead bounds \(E(a)\), with the original time order of the two windows. Combining (4) with \(\|B_\eta\|^2\le E(4T)\) gives a sufficient condition for the original credited tail at every fixed threshold. Equation (4) is an equivalence for the energy criterion.

## Retaining only products in the matching Paley sectors

Take \(h=T\) and \(I=[a,b)\). Let \(f_\sigma=h^{-1}\sum_{t<h}(1-2^{-(h-t)})A_{\sigma,t}\), \(g_\sigma=L^{-1}\sum_{t\in I}A_{\sigma,t}\), and \(P_\sigma=(H+\sigma K)/2\), for \(\sigma=\pm1\). Each row is nonnegative and has mass \(O(\sqrt{nW})\) by the energy budget. Its norm is \(O(\sqrt{WT})\) by \(\|\phi_t\|^2=\|z_t\|^2+4W\) and \(\|z_t\|^2\le2Wt\). The forbidden projections satisfy

\[
\|P_{-\sigma} f_\sigma\|\le\frac{\sqrt{E(T)}}{T},
\qquad
\|P_{-\sigma}g_\sigma\|\le\frac{\|z_b-z_a\|}{d} .
\tag{5}
\]

For the first use \(P_{-\sigma}A_{\sigma,t}=-\sigma P_{-\sigma}v_t\) and summation by parts. The weights are nonincreasing and their first weight is at most \(1/T\), so the norm of their weighted velocity sum is at most \(\sqrt{E(T)}/T\). The second uses the same projection identity and the rectangular telescope.

Write \(Q\) for the nonzero squares, use the unitary Fourier transform from the coordinates \(\widehat Q\) to \(Q\), and put \(s(x)=\chi(1-x)\). Equations (5) and Cauchy–Schwarz show that the total absolute error of retaining only the correct sign product at each nontrivial position is \(O(W)\). In particular

\[
\widetilde{\mathcal C}_{T,[a,b)}
=\sum_{\sigma=\pm1}\sum_{s(x)=\sigma}
 \Re\big(\overline{\widehat f_\sigma(x)}\widehat g_\sigma(x)\big)+O(W).
\tag{6}
\]

The error bound applies after restricting both sums to any selected positions. Each retained product has magnitude \(O(W)\) by the mass bounds. Thus any \(o(\sqrt T)\) positions can be erased at \(o(\sqrt T)\) cost. A failing prime sequence must have a positive sum at the \(\sqrt T\) scale on the remaining positions of at least one sign. The terms of that sum depend on the two actual histories. A uniform upper bound after this reduction is still needed.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-filtered-prefix-check.py
```

The [replay](../../research/paley-delayed-filtered-prefix-check.py) checks (2), (3), and the sector projection and absolute error bounds in (5)–(6) at \(h=a,T\) for seven primes and three square controls. The maximum absolute residual of (2) was below \(2.6\cdot10^{-12}\). For example, the \(h=T\) rows below give the covariance and its two retained sector sums, each divided by \(\sqrt T\).

| Field order | Covariance | Plus sum | Minus sum |
| ---: | ---: | ---: | ---: |
| 22,769 | 1.004278 | 0.482624 | 0.471042 |
| \(151^2\) | 1.067237 | 0.576348 | 0.433041 |
| 100,049 | 0.829516 | 0.405356 | 0.399532 |
| \(313^2\) | 0.928991 | 0.508126 | 0.389504 |
| 1,000,033 | 0.595800 | 0.294337 | 0.293596 |

The field signs are exact and the trajectories and reported sums are floating point.
