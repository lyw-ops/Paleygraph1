# Cross-scale activation covariance and the energy of a prefix

This draft uses a triangular time average on an actual prefix and a rectangular average on the following interval. Their mixed contact gives an upper bound on the maximum prefix energy in terms of a single centered activation covariance. The original delayed window is one of the resulting tests. The deductions await independent review.

## A finite covariance bound

Use the original orbit \(z_0=0\), \(z_{t+1}=(z_t+K\phi_t)/2\), \(\phi_t(i)=\sqrt{z_t(i)^2+4w_i}\), with \(w_0=1\), \(w_i=\tau/n\) off the root. Write \(W=\sum_iw_i\), \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(H=I-J\), \(K^2=H\), and \(g_t=\langle j,\phi_t\rangle/2\). The floor remains fixed during any continuation of this orbit. For integers \(h,L\ge1\), set

\[
E(h)=\max_{0\le t\le h}\|z_t\|^2,\qquad
\Psi_0=h^{-1}\sum_{t=0}^{h-1}\phi_t,\qquad
\Psi_1=L^{-1}\sum_{t=h}^{h+L-1}\phi_t,\qquad
\mathcal C_{h,L}=\langle H\Psi_0,H\Psi_1\rangle .
\]

There are absolute constants \(c,C>0\) such that, for \(L\ge ch\),

\[
\boxed{\quad
E(h)+h\Delta_0\le C\left[(\mathcal C_{h,L})_+
                  +W\left(\frac{h^2}{L}+\frac{h+L}{h^2}\right)\right],
\qquad
\Delta_0=W-\left(\sum_{t<h}\omega_tg_t\right)^2,
\quad \omega_t=\frac{2(h-t)}{h(h+1)} .\quad}
\tag{1}
\]

The same bound holds with the covariance centered on the \(n-1\) unmarked sites, at an additional \(O(W)\) cost. The assertion uses actual activations at both scales. No estimate on the maximum late energy is assumed.

### The triangular mass identity

Write \(A_{\pm,t}=(\phi_t\pm z_t)/2\), \(v_t=z_{t+1}-z_t\). Average over the early weights \(\omega\) and over the later rectangular window, with subscripts \(0\omega,1\), respectively. For each average let \(U_i,V_i,Z_i,D_i,g_i\) denote the averages of \(A_+,A_-,z,v,g\). In what follows the index \(0\omega\) is shortened to \(0\) on these five quantities. The triangular weights give

\[
D_0=\frac{2}{h(h+1)}\sum_{t=1}^{h}z_t,
\qquad D_1=\frac{z_{h+L}-z_h}{L} .
\]

The energy increment \(\|z_{t+1}\|^2-\|z_t\|^2+\|v_t\|^2=2(W-g_t^2)\), summed with the same triangular weights, gives

\[
2\Delta_0=\frac{2}{h(h+1)}\sum_{t=1}^{h}\|z_t\|^2
                  +\sum_{t<h}\omega_t\|v_t\|^2+2\operatorname{Var}_{\omega}(g_t).
\tag{2}
\]

In particular \(\Delta_0\ge E(h)/(8h)\). To see this, take \(m\le h\) attaining \(E(h)\). If \(m\ge h/2\), use \(\|z_m\|\le\|z_t\|+\|z_{m-t}\|\) for \(0\le t\le m\), a consequence of nonexpansiveness and the zero start. Otherwise use \(\|z_m\|\le\|z_{m+t}\|+\|z_t\|\) for \(0\le t\le h-m\), by the same nonexpansiveness. Squaring and summing gives \(\sum_{t=1}^h\|z_t\|^2\ge(h+1)E(h)/8\) in both cases.

### The two-window contact

For each spatial coordinate, \(U_iV_i\ge w\) for either time window by Cauchy–Schwarz and the pointwise product \(A_{+,t}A_{-,t}=w\). The symmetrized product of opposite rows across the two windows is therefore at least \(2w\). Sum over spatial coordinates. The projection identity of the [block contact calculation](delayed-window-block-contact.md#the-mixed-contact-identity) is linear in each time weight and gives

\[
2W\le\langle U_0,V_1\rangle+\langle V_0,U_1\rangle
=2g_0g_1+\langle D_0,Z_1\rangle+\langle Z_0+2D_0,D_1\rangle .
\tag{3}
\]

The rectangular energy telescope gives \(g_1^2\le W+E(h)/(2L)\), using Jensen. Since \(2g_0g_1\le g_0^2+g_1^2\), (3) then yields

\[
h\Delta_0\le\langle hD_0,Z_1\rangle
                   +\frac{h}{2L}E(h)+h\langle Z_0+2D_0,D_1\rangle .
\tag{4}
\]

Here \(\|Z_0+2D_0\|\le(1+4/(h+1))\sqrt{E(h)}\) and \(\|D_1\|\le\sqrt{2W/L}\) by nonexpansiveness. With (2), Young's inequality bounds the final two terms in (4) by a small fixed fraction of \(h\Delta_0\) plus \(O(Wh^2/L)\) whenever \(L/h\) exceeds an absolute constant.

Let \(F_0=0\), \(F_{t+1}=(F_t+\phi_t)/2\), so \(z_t=KF_t\) and \(Kz_t=HF_t\). These are actual nonnegative filtered activations. Telescoping the scalar filter gives

\[
h KD_0=\frac{2h}{h+1}H\Psi_0-\frac{2}{h+1}H F_h,
\qquad KZ_1=H\Psi_1-2 KD_1 .
\tag{5}
\]

For the first identity use \(\sum_{t=1}^{h}F_t=\sum_{t=0}^{h-1}\phi_t-F_h\); for the second use \(\phi_t-F_t=2(F_{t+1}-F_t)\). Both \(D_0,Z_1\) are mean zero. Consequently, with \(\kappa=2h/(h+1)\),

\[
\langle hD_0,Z_1\rangle=\kappa\mathcal C_{h,L}
                       -\frac{2}{h+1}\langle z_h,Z_1\rangle
                       -2\kappa\langle H\Psi_0,KD_1\rangle .
\tag{6}
\]

Here \(\|Z_1\|\le\sqrt{2W(h+L)}\), and \(\|H\Psi_0\|=\|K\Psi_0\|\le(1+2/h)\sqrt{E(h)}\) by the update telescoped on \([0,h)\). Apply Young's inequality to the last two terms of (6) and absorb a further small fraction of \(h\Delta_0\). This costs \(O(W[(h+L)/h^2+1/L])\) and gives (1) since \(E(h)\le8h\Delta_0\).

One can keep the measured displacement in place of its generic estimate. For \(L\ge16h\), (4) and (6) give

\[
h\Delta_0\le4(\mathcal C_{h,L})_+ +16R_{h,L}^2,
\qquad
R_{h,L}=\left[h\left(1+\frac4{h+1}\right)+2\kappa\left(1+\frac2h\right)\right]\|D_1\|
       +\frac{2\|Z_1\|}{h+1} .
\tag{7}
\]

Indeed \(Y=h\Delta_0\) satisfies \(Y\le2(\mathcal C_{h,L})_++(4h/L)Y+\sqrt{8Y}R_{h,L}\), and \(\sqrt{8Y}R_{h,L}\le Y/4+8R_{h,L}^2\).

For the unmarked version, the entry bound gives \(|(K\phi_t)(0)|\le2\sqrt{p/n}\,g_t\). The root update is a geometric filter with weights of sum at most one, so summing its squared values on any full prefix of length \(N\) costs \(O(\sum_{t<N}g_t^2)=O(WN)\). With \(L\ge h\), the means of \(\phi_t(0)\) on the two intervals are therefore \(O(\sqrt W)\). The bulk coordinate means of \(\Psi_0,\Psi_1\) are \(O(\sqrt{W/n})\) by the same mass bound. If \(\bar\Psi_{i,\mathrm{bulk}}\) denotes a coordinate mean, changing from full to bulk centering subtracts

\[
\frac{n-1}{n}\big(\Psi_0(0)-\bar\Psi_{0,\mathrm{bulk}}\big)
                \big(\Psi_1(0)-\bar\Psi_{1,\mathrm{bulk}}\big),
\]

which is \(O(W)\).

## Consequences on the original scales

Use \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(\tau=1/T\).

- With \(h=a,L=d\), the error term in (1) is \(O(1)\). The outside covariance is just the actual average before the window paired with the actual average in it. Thus \((\mathcal C_{a,d})_+=o(\sqrt T)\) suffices for early energy \(E(a)=o(\sqrt T)\) and for the late kinetic charge to be \(o(\sqrt T)\) by the [backward velocity bound](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge). This implication requires no bound on \(E(b)\) beyond the elementary energy increment. At \(E(b)=O(\sqrt T)\) the early-energy criterion is equivalent to the covariance criterion, by Cauchy–Schwarz and \(\|H\Psi_0\|\le(1+2/a)\sqrt{E(a)}\), \(\|H\Psi_1\|=O(\sqrt{E(b)})\).
- With \(h=b,L=b^2\) the deterministic error is \(O(1)\), and with \(L=\lceil b^{7/4}\rceil\) it is \(O(T^{1/4})\). In either case \((\mathcal C_{b,L})_+=o(\sqrt T)\) suffices for the original first credited tail by \(\|B_\eta\|^2\le E(b)\) at every fixed threshold. The same conclusion holds for \(b^{3/2}=o(L)\) and \(L=o(b^{5/2})\). The continuation runs at the original floor. The bounded tail is still measured at time \(b\) with its original credit.
- At \(h=b\), (7) also allows a window \(L=16b\) if the measured squared displacement \(\|z_{b+L}-z_b\|^2=o(\sqrt T)\) and the centered covariance has the same little-oh upper bound. Here \(\|Z_1\|^2/(h+1)^2=O(W/T)\), so only the displacement and covariance require additional control.

In the first test, the covariance in (1) pays for the full early triangular mass loss, including the variance and velocity terms in (2). In the second, the required long-window correlation bound is open. The estimates use only the general reflection identities and the entry bound for eliminating the marked coordinate. Prime arithmetic must still control the centered covariance.

## Floating-point replay

From the repository root, run

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-cross-scale-activation-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-cross-scale-activation-check.py --extended --primes 5 53 997 12553 22769 --square-roots 31 151
```

The first command checks seven primes through \(1000033\) and three prime squares on the original window. The second checks five primes and two prime squares on the longer continuation. At \(p=22769\) and \(q=151^2\), both have the same horizon \(b=92\). Their original-window bulk covariances divided by \(\sqrt T\) are \(0.07075\) and \(0.07793\), respectively. On the longer continuation they are \(0.29762\) and \(3.13124\). The replay uses the exact finite-field signs and floating-point trajectories.
