# Positive activation trials for the first delayed window

This draft continues the [damped energy comparison](delayed-window-damped-energy.md) at the prescribed \(T=\lceil n^{1/3}\rceil\), \(b=4T\) and \(r=1/(b+1)\). It gives a single convex trial problem equivalent to the sufficient energy estimate, with an option to price a trial's actual bulk negativity. The derivation awaits independent mathematical review. The uniform prime estimate remains open.

## A mean-constrained positive trial

Use counting norms, \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(H=I-J\), and \(K^2=H\). Set

\[
\delta=\frac{1-r}{1+r}=\frac b{b+2},\qquad
\alpha=\frac{1-\delta^2}{4}=\frac{r}{(1+r)^2}.
\]

Let \(w=\delta K\Phi(w)\) be the true damped fixed point and put \(u_*=\Phi(w)\), \(g_*=\langle j,u_*\rangle/2\). Its two nonnegative factors \(X_*=(u_*+w)/2,\ Y_*=(u_*-w)/2\) satisfy \(X_{*,0}Y_{*,0}=1\). The energy relation is

\[
1-g_*^2=\alpha\|Hu_*\|^2,\qquad
\|w\|^2=\delta^2\|Hu_*\|^2 .
\tag{1}
\]

Take a real even trial \(u\) and put \(X=(u+\delta Ku)/2,\ Y=(u-\delta Ku)/2\), with \(g=\langle j,u\rangle/2\). This pair has the exact reciprocal linear relation \(Y=(J+rP_++r^{-1}P_-)X\). At the root require \(X_0,Y_0\ge0\), and write \(\rho=\sqrt{X_0Y_0}\). For the strict trial impose

\[
g\le1,\qquad X_i,Y_i\ge0\quad(i\ne0),\qquad \rho\ge1.
\tag{2}
\]

These are linear inequalities and a rotated second-order cone at the root. Equivalently \(u\) dominates \(\Phi(\delta Ku)\) coordinatewise and has normalized mass at most one. The mass can be set to one by adding a nonnegative constant, which preserves all inequalities and the centered norm.

The two cross pairings satisfy

\[
\frac{\langle X,Y_*\rangle+\langle Y,X_*\rangle}{2}
=g g_*+\alpha\langle Hu,Hu_*\rangle .
\tag{3}
\]

This follows by expanding and using \(K^2=H\). Nonnegative bulk terms and the root arithmetic–geometric mean inequality bound (3) from below by \(\rho\). Thus (2) implies

\[
1-g_*\le \alpha\|Hu\|\|Hu_*\|,\qquad
\|Hu_*\|\le(1+g_*)\|Hu\|\le2\|Hu\|.
\tag{4}
\]

The true activation \(u_*\) is itself feasible. Therefore the minimum of \(\|Hu\|^2\) in (2) lies between \(\|w\|^2/(4\delta^2)\) and \(\|w\|^2/\delta^2\). In particular, finding these positive trials with \(\|Hu\|^2=o(\sqrt T)\) uniformly along eligible primes is equivalent to the sufficient damped estimate. It implies the first credited tail via the damped comparison and D2. There is no endpoint theta value in (2).

### An exact dual at mass one

Let \(C\) be the minimum of \(\|Hu\|\) in (2), with \(g=1\). For any two nonnegative even rows \(f_+,f_-\) with \(f_{+,0}f_{-,0}=1\), set

\[
g_f=\tfrac12\langle j,f_++f_-\rangle,\qquad
W_f=(H+\delta K)f_+ +(H-\delta K)f_- .
\]

Then

\[
C=\sup_{f_+,f_-}\frac{4(1-g_f)_+}{\|W_f\|}.
\tag{4a}
\]

A pair with \(W_f=0\) has \(g_f\ge1\) and contributes zero. For weak duality take \(u=2j+h\), \(h=Hu\), in (2). Nonnegativity on the bulk and the root arithmetic–geometric mean inequality give

\[
2\le \langle X,f_+\rangle+\langle Y,f_-\rangle
=2g_f+\tfrac12\langle h,W_f\rangle .
\]

For equality, the mass-one trial problem has a strict feasible point. Indeed \(w\ne0\) since \(Ke_0\ne0\), and (1) yields \(0<g_*<1\). Then \(u_*/g_*\) has a strict root inequality. Mixing a sufficiently small fraction of \(2j\) into it makes all bulk inequalities strict as well. Write the primal as the minimum of \(\|h\|^2/2\) under the linear bulk inequalities and \(1-\sqrt{X_0Y_0}\le0\). The root entries of every feasible point are strictly positive. The minimizer has \(\rho=1\), since with strict root slack one could move a short way toward \(h=0\) while preserving every inequality and reducing the norm.

The first-order multiplier of the root constraint is positive. Otherwise stationarity and bulk complementarity would make the minimizer optimal for the bulk-only problem, whose minimum is \(h=0\). At \(\rho=1\), the root derivatives with respect to \(X_0,Y_0\) are \(1/(2X_0),1/(2Y_0)\) for \(\rho\). Divide both bulk multiplier rows by half the positive root multiplier and complete them at zero with \(f_{+,0}=1/X_0,\ f_{-,0}=1/Y_0\). In the mean-zero space stationarity now makes \(h\) a positive multiple of \(W_f\). On the active bulk sites the cross terms vanish, and at the root each contributes one. This realizes equality in (4a). Restriction to even rows preserves the formula since both \(K\) and the primal constraint set preserve reversal, and the multipliers can be averaged with their reversals.

Thus a second form of the remaining arithmetic task is to bound the ratio in (4a) by \(o(T^{1/4})\). Its numerator measures a mass shortfall of positive rows with reciprocal roots. Its denominator keeps the exact two damped projections together:

\[
\begin{aligned}
P_+W_f&=(1+\delta)P_+f_++(1-\delta)P_+f_-,\\
P_-W_f&=(1-\delta)P_-f_++(1+\delta)P_-f_- .
\end{aligned}
\]

Orthogonality between two exact opposite cones would forbid \(g_f<1\). The required estimate is a quantitative bound on how small the displayed paired projection can be while \(g_f<1\).

Put \(Q^2=\|P_-f_+\|^2+\|P_+f_-\|^2\). Expanding the ordinary inner product in the two sectors gives a constraint on every candidate with \(g_f<1\):

\[
1-g_f^2+rQ^2\le \frac{\|W_f\|Q}{1+\delta}.
\tag{4b}
\]

In fact the root product and nonnegativity give \(\langle f_+,f_-\rangle\ge1\). The constant contribution is at most \(g_f^2\), and the two sector contributions sum to
\((\langle P_+W_f,P_+f_-\rangle+\langle P_-W_f,P_-f_+\rangle)/(1+\delta)-rQ^2\).
This proves (4b). Along a family where the ratio in (4a) is \(\gg T^{1/4}\), let \(\Delta=1-g_f\). Then

\[
\|W_f\|\ll \Delta T^{-1/4},\qquad Q^2\gg \sqrt T,\qquad \Delta\gg T^{-1/2}.
\]

The second inequality follows by dropping \(rQ^2\) in (4b). For the third, maximize \(\|W_f\|Q/(1+\delta)-rQ^2\) over \(Q\ge0\) and use \(r\asymp T^{-1}\). The Paley entry estimate also gives
\(\|f_++f_-\|_\infty\le\|W_f\|+2g_f/\sqrt n+2\delta g_f\sqrt{p/n}=O(1)\) on such a family. These restrictions apply to one paired certificate, including the cancellation between its projections.

## Pricing bulk violations without solving the fixed-point equation

Allow \(X,Y\) to be signed off the root. Take any \(m\ge0\) with \(m_i\ge\max(-X_i,-Y_i,0)\) there. Assume \(g+\langle j,m\rangle>0\) and rescale \(u,m\) by this common denominator so that \(g+\langle j,m\rangle=1\). Use the rescaled quantities in

\[
L=\left\|Hu+\frac{Hm}{2\alpha}\right\|,\qquad d_0=(1-\rho)_+ .
\]

At each bulk coordinate the two terms of the cross-pairing numerator are bounded below by \(-m_i(X_{*,i}+Y_{*,i})\). The root terms give \(2\rho\). Hence (3) gives

\[
\rho\le (g+\langle j,m\rangle)g_*+
\left\langle\alpha Hu+\tfrac12 Hm,Hu_*\right\rangle .
\]

With (1), this proves the outward bound

\[
\boxed{\ \|w\|^2\le
\delta^2\left(L+\sqrt{L^2+2d_0/\alpha}\right)^2 .\ }
\tag{5}
\]

The signed sum inside \(L\) retains directions of the correction. The weaker criteria \(L^2=o(\sqrt T)\) and \(d_0=o(T^{-1/2})\) already suffice. The factor \(1/(2\alpha)\) is essential for the centered correction. The inequalities selecting \(m\) are linear, and minimizing \(L^2+2d_0/\alpha\), with \(d_0\ge0\) and \(X_0Y_0\ge(1-d_0)_+^2\), is convex. With exact \(u_*\) and \(m=(1-g_*)j\), this relaxed objective is \(\|Hu_*\|^2\). By (5) every feasible objective is at least \(\|Hu_*\|^2/4\).

## A positive trial from the genuine undamped orbit

Let \(z_0=0\), \(z_{t+1}=(z_t+K\Phi(z_t))/2\) at zero floor. With \(\lambda_t=r(1-r)^t\) define

\[
u^{\mathrm A}=\sum_{t\ge0}\lambda_t\Phi(z_t),\qquad
v^{\mathrm A}=\sum_{t\ge0}\lambda_t z_t.
\]

The energy bound \(\|z_t\|^2\le2t\) guarantees convergence. Because \(2\delta\lambda_{t-1}-\delta\lambda_t=\lambda_t\) for \(t\ge1\), the update and \(z_0=0\) give \(\delta K u^{\mathrm A}=v^{\mathrm A}\). Coordinatewise convexity gives \(u^{\mathrm A}\ge\Phi(v^{\mathrm A})\).

The mass bound follows from the exact zero-floor energy identity. With \(E_t=\|z_t\|^2\) and \(g_t=\langle j,\Phi(z_t)\rangle/2\), it reads

\[
2(1-g_t^2)=E_{t+1}-E_t+\|z_{t+1}-z_t\|^2 .
\]

Summing with the decreasing weights \(\lambda_t\) gives
\(\sum_{t\ge0}\lambda_t(E_{t+1}-E_t)=\sum_{s\ge1}(\lambda_{s-1}-\lambda_s)E_s\ge0\). Thus \(\sum_t\lambda_t g_t\le(\sum_t\lambda_t g_t^2)^{1/2}\le1\), proving feasibility in (2). The centered norm of this particular trial is \(\|v^{\mathrm A}\|/\delta\).

Conversely, let \(M=\max_{t\le b}\|z_t\|\). Nonexpansiveness of the \(t\)-fold update gives \(\|z_{t+s}-z_t\|\le\|z_s\|\), hence \(\|z_t\|\le (1+t/b)M\). The geometric mean time is \(\sum_t t\lambda_t=b\), so \(\|v^{\mathrm A}\|\le2M\le6\|w\|\) by the damped comparison. Equations (2)–(4) give the other direction \(\|w\|\le2\|v^{\mathrm A}\|\). The Abel average therefore gives an equivalent single trial based on the true orbit. Proving uniform small centered energy still needs input on primes.

For a finite proposal one can replace every \(z_t\) with \(t\ge\ell\) by \(z_\ell\) in the two averages. With this convention \(\delta K u^{\mathrm A,\ell}-v^{\mathrm A,\ell}=2\delta(1-r)^\ell(z_{\ell+1}-z_\ell)\). Apply (5) directly to the finite \(u^{\mathrm A,\ell}\), using the true pointwise bulk violation of this trial. This avoids requiring an interval enclosure of a trajectory of length \(\ell\).

## Square control for trials with a balanced root

At \(q=h^2\), let \(A\) be the frequency annihilator of \(\mathbb F_h^\times\), of size \(s=(h+1)/2\). The [square subfield identity](../../research/square-order-control.md#the-fourier-frequencies-carrying-the-discrepancy) is \(K\mathbf1_A=H\mathbf1_A\). For any trial in (2) this gives

\[
Y_0\le\sum_{i\in A}Y_i
=g\,\frac{s}{\sqrt n}+\frac{1-\delta}{2}\langle H\mathbf1_A,Hu\rangle .
\]

If \(Y_0\ge 1-o(1)\), then \(s/\sqrt n\to1/\sqrt2\) forces \(\|Hu\|^2\gg ((1-\delta)^2 s)^{-1}\asymp\sqrt T\), uniformly along those squares. This excludes small-energy **balanced** positive trials there. The true square damped mark at the moving width has no proved balance estimate here.

## Finite outward checks

The verifier uses the finite Abel average as a floating-point proposal. It rounds \(u\) to an exact even row and evaluates \(Ku\), \(m_i=\max(-X_i,-Y_i,0)\) off the root, the normalized root product and (5) in Arb. The interval bound therefore applies to the actual damped energy regardless of the numerical trajectory error. Selected records use \(\ell=b\). The root shortfall \(d_0\) is exactly zero in these four enclosures.

| Order | \(\ell\) | Upper bound on \(L^2\) | Upper bound on damped energy |
| ---: | ---: | ---: | ---: |
| 997 | 32 | 5.572204 | 19.743726 |
| \(31^2\) | 32 | 9.081267 | 32.177220 |
| 22769 | 92 | 5.837186 | 22.365750 |
| \(151^2\) | 92 | 11.742410 | 44.992195 |

These broad finite enclosures are a check of the trial construction and use a different energy upper bound from the earlier fixed-point residual certificates. They supply no uniform prime bound.

As a floating-point check of (4a), dense constrained norm minimization at \(p=5,13,29,97\) and a separate nonnegative fit of its active normals gave primal and dual values agreeing within \(5.0\cdot10^{-14}\). The largest fitted stationarity residual was \(2.6\cdot10^{-7}\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-damped-majorant-check.py \
  --primes 997 22769 --square-roots 31 151
~~~

[Outward verifier](../../research/paley-damped-majorant-check.py) · [Damped comparison](delayed-window-damped-energy.md)
