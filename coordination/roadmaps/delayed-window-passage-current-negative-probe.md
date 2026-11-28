# A current negative probe for the two-row contrast

A smooth height cutoff produces a time-dependent output probe supported on the current negative state. The zero-floor localized source then has exactly zero local charge on the probe. The critical high-credit comparison forces many candidate times with this property. The deductions await independent review.

## Testing each increment on its current negative activation

Use the [localized high-credit test](delayed-window-passage-localized-debit.md) and [zero-floor comparison](delayed-window-passage-zero-floor-sampling.md), with \(R=T^{1/4}\), \(h\asymp T/\kappa\), \(\kappa\to\infty\), and \(\kappa=O(\sqrt T)\). The original positive-floor probe \(W\) has \(W_i\asymp M_*(i)\) on its support, which excludes the mark. Unless indicated, \(U_t,V_t,z_t,v_t\) below are on the zero-bulk-floor orbit. The original receiver and high-credit selection remain those of the positive-floor orbit.

Write \(t_*\) for the occupied endpoint and \(s=1\) for late growth, \(s=-1\) for early decline. The positive-floor weighted contact at \(t_*\) is \(\gg R^2\). The high-credit occupation bound gives a time \(t'\) within \(O(h)\) of it, toward the window interior, with contact smaller than a fixed fraction of the lower bound at \(t_*\). Indeed, on an interval of length \(A h\) the mean is \(O(R^2/A)\), using the full-window occupation sum. Take the fixed \(A\) sufficiently large. The two contacts change by \(O(R)\) on the zero bulk floor, by the uniform cross-floor state and activation bound.

Choose a small fixed \(\theta>0\), and let \(\psi(u)\) equal \(0\) for \(u\le\theta\), increase linearly to \(1\) on \([\theta,2\theta]\), and equal \(1\) above that. Write \(\varphi(u)=\int_0^u\psi(v)\,dv\) for \(u\ge0\). Thus \(0\le u-\varphi(u)\le 2\theta\). At sites with \(W_i>0\) define
\[
Y_t(i)=M_*(i)\varphi(V_t(i)/M_*(i)),\qquad
W_t(i)=W_i\psi(V_t(i)/M_*(i)),
\]
and set these rows to zero on other sites. At \(t_*\) the loss in \(\langle W,Y_{t_*}\rangle\) is at most \(2\theta\langle W,M_*\rangle=O(\theta R^2)\). At \(t'\) the cutoff can only reduce the contact. On the intervening charged steps \(I\) the signed change of \(\langle W,Y_t\rangle\) is therefore \(\gg R^2\).

Expand each scalar difference at the **current** state \(V_t(i)\), rather than the preceding state. The Lipschitz constant of \(\psi\) and \(W_i\asymp M_*(i)\) give
\[
\left|\langle W,Y_t-Y_{t-1}\rangle-
                 \langle W_t,V_t-V_{t-1}\rangle\right|
\ll_\theta \|v_{t-1}\|^2 .
\]
The squared speed bound \(O((t+1)^{-1/2})\) gives summed error \(O_\theta(\sqrt h)=o(R^2)\) early, and \(O_\theta(h/\sqrt T)=o(R^2)\) late. This current-time expansion works with either sign of the net change. In particular \(W_t\lesssim_\theta V_t\) on its support, and
\[
U_t(i)W_t(i)=0\quad\text{for every }i .
                                                               \tag{1}
\]
Here the mark is outside the probe and the bulk floor is zero.

The exact sector decomposition is
\[
V_t-V_{t-1}=P_-U_t+P_+(v_t-v_{t-1})+J(V_t-V_{t-1}).
\]
The last two terms are subcritical with these time-dependent probes. On a dyadic time interval beginning at \(b_0\), firm nonexpansiveness and the lag-one mass loss give
\[
\sum_t \big(\|\Delta v_{t-1}\|^2+2|g_t-g_{t-1}|^2\big)
\ll b_0^{-1/2}.
\]
Cauchy–Schwarz bounds the sum of the norms and absolute differences there by \(O(b_0^{1/4})\). In the early interval sum geometrically up to \(O(h)\), since \(h\gg a\). Using \(\|W_t\|=O(R)\) and \(\|W_t\|_1/\sqrt n=O(1)\) gives error \(O(Rh^{1/4})=o(R^2)\). In the late interval apply Cauchy–Schwarz directly to \(O(h)\) times and the loss \(O(T^{-1/2})\); the error is \(O(\sqrt h)=o(R^2)\). Hence
\[
\boxed{\quad
\sum_{t\in I}s\langle W_t,P_-U_t\rangle\gg R^2 .
\quad}                                                         \tag{2}
\]
By (1), every uncentered localized term is exactly \(-\tfrac12\langle W_t,(K+J)U_t\rangle\). Its source is exterior to the current negative probe, with zero local positive mass.

## Robust choices of the two times

Use the [two-row contrast](delayed-window-passage-sampled-reference.md#two-actual-times-suffice-for-the-signed-test), with its late reference interval \(J_*\) and nearby-negative deletion at both times. Let \(D_t^*\) and \(D_t^J\) be the removed first masses on \(I\) and \(J_*\), respectively, with the same zero-floor lag and height choices as in that test. Their bounds give \(\sum_{I}D_t^*=o(R^2)\) and \(\sum_{J_*}D_t^J=o(\kappa R^2)\). The early speed applies from the actual start of \(I\); the late interval \(I\) is still within \(o(T)\) of \(r\). Put \(B_W=\max_{x,y}|K_{xy}|\|W\|_1=O(1)\), which also pays transport against any \(W_t\).

Set \(\delta=\kappa/\sqrt T\). The marked mass on \(I\) is \(O(h)\), by the block mass and marked recursion. For a sufficiently small fixed \(c>0\), remove all localized times with
\[
\frac{s\langle W_t,P_-U_t\rangle-B_W D_t^*}{U_t(0)}
   < c\delta .
                                                               \tag{3}
\]
They contribute at most \(O(c\delta h)=O(cR^2)\) to the signed penalized sum. The remaining times therefore supply \(\gg R^2\) in that sum. Each remaining summand is at most \(O(RT^{-1/8})=O(T^{1/8})\) early and \(O(1)\) late, by \(P_-U_t=-P_-v_t\) and the actual speed. Thus there are at least order \(T^{3/8}\) eligible times early and \(\sqrt T\) late.

For each eligible \(\xi\), freeze the probe \(W_\xi\). The reference ratios are
\[
B_t(\xi)=
\frac{s\langle W_\xi,P_-U_t\rangle+B_W D_t^J}{U_t(0)}\qquad(t\in J_*).
\]
Their marked-weighted mean is \(o(\delta)\), uniformly in \(\xi\), by the full reference telescope, \(\|W_\xi\|=O(R)\), and the reference deletion bound. They are bounded below by a constant \(-C\) by the terminal speed and \(U_t(0)\asymp1\) there. Therefore at least \(\gg T\delta=\kappa\sqrt T\) reference times satisfy \(B_t(\xi)\le c\delta/2\). To see this, use the lower bound on this set and the bound \(c\delta/2\) on its complement in the marked mean. The mark weights are bounded above and below, and \(\delta=O(1)\).

Each such pair has a penalized normalized gap \(\gg\delta\) with \(W_\xi\) on the negative support of its localized row. Match the two marked coefficients and subtract the bulk mean as in the two-row test. The complementary reflection coloring can be fixed for all \(W_t\) and all reference times together, by the polynomial-size union bound. At the \(h\) normalization of the original comparison its error is \(O(h\log^2(2+T)/T)=o(R^2)\). Prune the transported terms using the two penalties. The complete local debit of the two-row contrast is retained; its localized raw contribution is exactly zero by (1). The centering and reference debit contributions are still present.

In particular, one may omit arbitrary \(o(T^{3/8})\) early localized times or \(o(\sqrt T)\) late localized times, and \(o(\kappa\sqrt T)\) reference times per probe, before selecting the pair. The remaining estimate is a prime-uniform upper bound on this sign-specific comparison with a current negative probe. The low-credit branch and the later ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-current-negative-probe-check.py) uses original-floor probes and chooses the low-contact comparison time from the original orbit. It replays the smooth cutoff and checks the Taylor bound, the zero same-time product, and the sector identity on the zero bulk floor. It measures localized and reference ratios before the optional nearby-negative penalties. Six primes through \(1000033\) and both orientations of two square orders passed. The maximum sector identity residual was below \(7\times10^{-17}\).

At \(p=1000033\), the finite decline test used the interval \([8,26]\). Its smoothed decline was about \(0.00211133\) and its signed exterior contribution about \(0.00216276\). All \(18\) localized steps and \(81\) reference times passed the measured finite ratio thresholds before pruning. The growth probe had no positive signed change at the chosen finite cutoff. These checks do not test that the asymptotic critical premise is attained.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-current-negative-probe-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-current-negative-probe-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 --distance-factor 4 \
  --theta .08 --primes 997 12553 100049
~~~
