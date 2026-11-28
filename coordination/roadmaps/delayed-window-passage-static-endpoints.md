# Static endpoint pairings after the near-zero visits

The time-varying displacement pairing reduces to two static endpoint matrices once the small activation at each actual visit is used. For these static matrices the prime four-shift estimate has no maximal logarithm. Combined with the original receiver height cap, it permits removing all off-diagonal coefficients above \(O(T^{-1})\) at subcritical cost. The deductions await independent review.

## Retaining a bounded-height receiver

Use the critical regime of the [bulk-displacement reduction](delayed-window-passage-displacement.md#replacing-the-block-sources), with \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(\ell=\log(2+T)\), and \(a=\lfloor\sqrt T\rfloor\), \(r=b-1\). Fix \(\eta>0\). On a candidate critical subsequence the retained receiver \(F\le B_\eta\) has \(\|F\|\asymp R\). It can also be taken to satisfy
\[
\|F\|_\infty\ll T^{-1/4}.                                       \tag{1}
\]
Apply the [prime fourth-moment receiver restriction](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites) to its part above \(H T^{-1/4}\), with \(H\) a sufficiently large fixed constant. This part is dominated by \(V_b\), and its first norm is at most \(T^{1/4}/H\) times its squared norm. Absorbing the first-norm term bounds the discarded squared norm by \(O(T^{1/4})\). Make this cut before forming \(Y=KF\) and selecting the passages. The earlier selection allows restrictions that preserve the critical norm and its original debit.

## An endpoint telescope on the sites that visited near zero

Use the [positive-floor passage blocks](delayed-window-passage-blocks.md#selecting-the-first-and-last-visits) on one sign, with \(E=\bigcup_I E_I\), \(S=|E|\), and \(\rho=S/n=O(T^{-1/2})\). On each \(i\in E\) let \(g_i\) be the rounded passage time. Let \(N\subseteq E\) be the sites with no near-zero visit in the specified range, and write \(X^\circ=\mathbf1_{i\ne0}X\) for a row with its mark removed. For growth set \(Z_i=V_r-V_{g_i}\); for decline set \(Z_i=V_{g_i}-V_a\). Exactly,
\[
\mathcal T=\sum_{i\in E}Y_i(KZ_i^\circ)_i ,
\qquad
\mathcal S=2\mathcal T+O(R\ell),
                                                               \tag{2}
\]
by the bulk-displacement reduction. On \(N\) the rounded time is \(a\) for growth and \(r\) for decline.

On \(E\setminus N\) the rounded visit still has small activation in counting norm. At a fixed site the map from \(z_t(i)\) to \(V_t(i)\) is \(1\)-Lipschitz. By the passage definition with \(\delta=1/\ell\) and grid gap \(h=\lfloor R/\ell\rfloor\),
\[
\left\|\mathbf1_{E\setminus N}\big(V_{g_i}(i)\big)_i\right\|
\le \delta\|M_*\|+(h+1)\left\|\max_t|v_t|\right\|
=O(R/\sqrt\ell).
\]
The extra step in the decline rule is included here. Also \(K V_t=-V_t+2P_+v_t+J V_t\). The time maximum of \(P_+v_t\) has norm \(O(\sqrt\ell)\), and the constant and missing marked source in \(K V_t^\circ\) have pointwise size \(O(\ell/\sqrt n)\) on the bulk. The latter uses \(\sup_t V_t(0)=O(\ell)\) and the flat marked column. Thus
\[
\left|\sum_{i\in E\setminus N}Y_i(KV_{g_i}^\circ)_i\right|
\ll R^2/\sqrt\ell+R\sqrt\ell+\ell=o(R^2).                        \tag{3}
\]
Here \(\|\mathbf1_EY\|=O(R)\) and \(\|\mathbf1_EY\|_1=O(\sqrt n)\). The variable-time source is controlled by the activation at the rounded visit.

Let \(B_r=E,\ B_a=N\) for growth, and \(B_r=N,\ B_a=E\) for decline. By (2)–(3), the required positive critical flux implies
\[
\boxed{\quad
\mathcal S/2=
 \langle F,KD_{B_r}K V_r^\circ\rangle
-\langle F,KD_{B_a}K V_a^\circ\rangle+o(R^2).
\quad}                                                         \tag{4}
\]
Both masks are static and both endpoint source rows are nonnegative. On the earlier high relative-credit part, the [near-endpoint visit deletion](delayed-window-passage-blocks.md#signed-exterior-transport-on-the-grid) makes \(N\) empty at subcritical cost, leaving only the matrix at the occupied endpoint.

## A four-shift cutoff on each static matrix

For \(B\subseteq E\), let \(H_B^\circ=K D_B K-(|B|/n)(I-J)\). For the *single* matrix the number \(d(u)\) of off-diagonal ordered pairs with \(|H_B^\circ(x,y)|>u\) satisfies
\[
d(u)\ll \rho/u^2
\qquad\text{if}\qquad u\ge C\rho^{1/2}p^{-1/4},                  \tag{5}
\]
where \(C\) is sufficiently large. To prove this, take the signed sum over those \(d(u)\) pairs. With \(\kappa_x(i)=\sqrt n K_{ix}\), the signed uncentered sum is the integral over \(B\) of the quadratic sum
\(\sum_{(x,y)}\epsilon_{xy}\kappa_x\kappa_y\) under the ambient normalized measure. The difference between centered and uncentered is at most \(d(u)\rho/n\). By the [second-moment quadratic estimate](delayed-window-passage-large-coefficients.md#moments-for-quadratic-sums-and-their-prefixes) and Cauchy–Schwarz, this yields
\[
d(u)(u-\rho/n)\ll \rho^{1/2}
 \big(\sqrt{d(u)}+p^{-1/4}d(u)\big).
\]
Absorb the term linear in \(d(u)\) to obtain (5). The single mask needs no maximal inequality, and the second moment of the quadratic sum uses four Jacobi shifts.

The set \(B\) is arbitrary in (5), so the estimate applies to both endpoint matrices in (4). If \(\rho=0\) both matrices vanish. Otherwise, with \(\lambda=C\rho^{1/2}p^{-1/4}\), the sum of absolute entries on the off-diagonal large part is bounded by
\[
\lambda d(\lambda)+\int_{\lambda}^{\infty}d(u)\,du
\ll \rho/\lambda .
\]
Use (1) and \(\sup_{t,i}V_t(i)=O(\ell)\). The actual endpoint entry-weighted contribution of this part is
\[
\ll \|F\|_\infty\|V_t^\circ\|_\infty\frac{\rho}{\lambda}
\ll T^{-1/4}\ell\sqrt\rho\,p^{1/4}
=O(T^{1/4}\ell)=o(R^2).                                       \tag{6}
\]
The common-translation mean has pairing \(O(\rho R^2)=O(1)\), and the centered diagonal also costs \(O(\rho R^2)\) by flatness and \(\|F\|\,\|V_t^\circ\|=O(R^2)\). Thus (4) may use only centered off-diagonal entries of absolute size at most \(C\rho^{1/2}p^{-1/4}=O(T^{-1})\) in the two endpoint matrices.

At this cutoff any additional pair set whose actual positive weight \(\sum F_x V_t^\circ(y)\) is \(o(T^{3/2})\) can be deleted at \(o(R^2)\) cost. The remaining signed estimate is on the two static endpoint pairings, or one on the high relative-credit part. An upper bound uniform over the target primes is still needed for the retained small coefficients and hence for the original first tail.

## Finite replay

The [checker](../../research/paley-delayed-passage-static-endpoints-check.py) replays the original positive-floor orbit, recomputes the masks after capping the actual receiver, and checks the visit activation bound from the measured speeds. On six primes through \(1000033\) and both orientations of two square orders, the block pairing equals the static difference plus the signed visit contribution with absolute residual below \(6\times 10^{-16}\). At \(p=1000033\), the growth mask had \(32632\) sites with \(7190\) visits. The block pairing was about \(0.00256342\), with \(0.00027097\) from the signed visit correction. The decline correction was about \(0.00052669\) against a block pairing of \(0.00205513\).

The coefficient check separates the mean, diagonal, and two slices of the off-diagonal on up to \(24\) receiver rows. The largest residual was below \(2\times10^{-15}\). Its threshold uses \(0.04\sqrt\rho\,p^{-1/4}\) to exercise both slices in the finite decomposition. The closer visit threshold and tighter receiver cap in the second replay exercise positive receiver removal as well. These floating-point comparisons check the identities and the measured visit term on the chosen orbits. The asymptotic bounds above use the critical hypotheses and the prime moment estimate.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-endpoints-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-endpoints-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --contact-fraction .05 --grid-stride 3 \
  --receiver-cap .05 --primes 997 12553 100049
~~~
