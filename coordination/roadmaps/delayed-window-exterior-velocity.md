# The exterior positive activation in the receiver velocity

This draft concerns the velocity term in the [original curvature balance](delayed-window-covariance-thresholds.md#time-curvature-in-the-original-unfiltered-covariance). The given positive credit limits the temporal variation of the positive activation on the actual receiver. At critical total energy it also permits deleting those receiver sites from the positive activation that drives the velocity. The remaining velocity test is a variance transported from the exterior by the actual Paley multiplier.

## A second-difference budget for the actual activation

Keep \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and the positive floor \(1/T\). All variables below are on that orbit. Let \(v_t=z_{t+1}-z_t\), \(e_t=v_{t+1}-v_t\), and \(\Delta\) denote a forward time difference. The one-lag squared-distance identity gives
\[
\sum_{t=a}^{b-2}\left(\|e_t\|^2+\tfrac12\|J\Delta\phi_t\|^2\right)
\le\|v_a\|^2 .
\tag{1}
\]
Indeed \(v_{t+1}=(v_t+K\Delta\phi_t)/2\), \(K^2=I-J\), and \(\|\Delta\phi_t\|\le\|v_t\|\). Also \(K\Delta^2\phi_t=2e_{t+1}-e_t\). The constant part of \(\Delta^2\phi_t\) is the difference of the corresponding \(J\Delta\phi\)'s. Consequently, since \(A_{\pm,t}=(\phi_t\pm z_t)/2\),
\[
\sum_{t=a}^{b-3}\|\Delta^2 A_{\pm,t}\|^2\ll\|v_a\|^2.
\tag{2}
\]
For the original \(a\), the [terminal speed estimate](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6) gives \(\|v_a\|^2=O(T^{-1/4})\). The [backward average bound](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge) gives \(\sum_{a\le t<b}\|v_t\|^2=O(\sqrt T)\), independently of any improvement at the earlier horizon.

## Temporal estimates paid for by the positive credit

Use the original \(B=B_\eta\), \(S=\{B>0\}\), \(m=B/(z_a-z_b)\) on \(S\), and \(C_i=\sum_{a<t<b}A_{+,t}(i)\). On \(S\), \(0\le C_i\le(-z_b(i))_+\), so \(\|C\mathbf1_S\|^2\le\|z_b\|^2\). Let \(E=\|z_b\|^2\).

The following two block bounds use the charged interval \(a+1,\ldots,b-1\). For integer \(h\) with \(2\le h\le d-2\),
\[
\begin{aligned}
\sum_{t=a+1}^{b-2}\|\mathbf1_S\Delta A_{+,t}\|^2
 &\ll E/h^2+h^2\|v_a\|^2,\\
\sum_{t=a+1}^{b-1}\|\mathbf1_S A_{+,t}\|^2
 &\ll E/h+h^4\|v_a\|^2 .
\end{aligned}
\tag{3}
\]
For the first bound partition the derivative sequence into blocks of length between \(h\) and \(2h\), combining a final short block if necessary. On a block of length \(k\), the derivative mean is the difference of its activation endpoints divided by \(k\). Its squared norm summed over time is at most \(2/k\) times the sum of the endpoint squares. Any endpoint is used at most twice, and the sum of the squared activation values at a receiver is at most the square of its credit. The squared deviations from the derivative mean are at most \(k^2\) times the squared first differences of the derivative on that block, by writing the variance as a sum over time pairs.

For the second bound, partition the activation sequence into comparable blocks and project in time onto affine functions on each block. At a fixed site, nonnegativity implies the affine projection has squared norm at most \(O(1/k)\) times the square of the sum on that block. In the slope coefficient use the centered time coordinate, with maximum \(O(k)\) and square sum \(\asymp k^3\). The affine residual has squared norm bounded by \(O(k^4)\) times the squared second differences, by comparing to the affine extension of the first two values and summing the second differences twice. The squares of the block sums add to at most \(C_i^2\). Now apply (2).

The unconditional \(E=O(T)\), with \(h\asymp T^{5/16}\) in the first bound, shows that the squared receiver norm of the positive activation derivative on the charged interval is \(O(T^{3/8})=o(\sqrt T)\). At critical energy \(E=O(\sqrt T)\), \(h\asymp T^{3/16}\) improves that estimate to \(O(T^{1/8})\). With \(h\asymp T^{3/20}\), the second bound gives
\[
\sum_{t=a+1}^{b-1}\|\mathbf1_S A_{+,t}\|^2=O(T^{7/20})
\qquad (E=O(\sqrt T)).
\tag{4}
\]
The single uncharged derivative at \(t=a\) costs at most \(\|v_a\|^2\) since \(z\mapsto(z+\sqrt{z^2+4w_i})/2\) is 1-Lipschitz.

## An exterior formula for the remaining velocity variance

For an interval \(I\) write \(\operatorname{Var}_{m,I}(u)=|I|^{-1}\sum_{t\in I}\|u_t-\bar u_I\|_m^2\), with the squared norm in counting units. Use \(I=\{a,\ldots,b-1\}\) and \(I'=\{a+1,\ldots,b-1\}\).

The exact projections of the state update give \(P_+v_t=P_+ A_{-,t}\) and \(P_-v_t=-P_- A_{+,t}\). Hence \(P_+\Delta A_{-,t}=P_+e_t\), \(P_-\Delta A_{-,t}=P_-A_{+,t+1}\), and
\[
v_t+P_-A_{+,t+1}
=\Delta A_{+,t}-P_+e_t-\tfrac12 J\Delta\phi_t .
\tag{5}
\]
This is used for \(a\le t\le b-2\). The right side has squared norm summed over the receiver \(O(T^{3/8})\) unconditionally and \(O(T^{1/8})\) at critical energy, by (1) and (3). The last velocity \(v_{b-1}\) costs at most \(\|v_a\|^2\). Comparing the centered time arrays by Cauchy–Schwarz gives
\[
\operatorname{Var}_{m,I}(v)
=\operatorname{Var}_{m,I'}(P_-A_+)+O(T^{-9/16})
\tag{6}
\]
unconditionally. The error is \(O(T^{-11/16})\) at critical energy. For this comparison append a zero to the shorter array before centering. Since its total squared norm is \(O(\sqrt T)\) by (5) and the velocity bound, altering the divisor and deleting the zero changes the variance by \(O(T^{-3/2})\).

Now let \(\mathcal M=1+\max_{t\le b}\|z_t\|^2=O(\sqrt T)\) and \(f_t=\mathbf1_{S^c} A_{+,t}\) on \(I'\). Projecting out the interior inputs costs \(O(T^{7/20})\) in squared time-array norm by (4) and \(\|P_-\|\le1\). Since both arrays have total squared norm \(O(\sqrt T)\) on the receiver, the change in variance is \(O(T^{-23/40})\). On \(S\), \(P_- f_t=-(K+J)f_t/2\). The constant projection has squared time-array norm on the receiver at most
\[
(|S|/n)\sum_{t\in I'}g_t^2
\ll_\eta T^{-1/2}.
\]
Here \(0\le f_t\le A_{+,t}\), \(\sum g_t^2=O(T)\) by the energy telescope, and \(|S|/n=O_\eta(\mathcal M/T^2)\). Removing this projection changes the variance by \(O_\eta(T^{-1})\). The result is
\[
\boxed{\quad
\operatorname{Var}_{m,I}(v)
=\tfrac14\operatorname{Var}_{m,I'}(K f)+O_\eta(T^{-23/40})
\qquad(\mathcal M=O(\sqrt T)).
\quad}
\tag{7}
\]
The receiver, the credit, and both time intervals are determined by the original orbit. No early-energy little-oh assumption is used in (7). A kinetic contribution at the covariance scale requires transport of centered exterior positive activation into the actual receiver. The prime-uniform upper bound for that transport, the original signed curvature comparison, and the excess negative occupation remain open. The deductions await independent review.

The coherent entry bound \(|K_{ij}|\le\sqrt p/n\) permits one further deletion. If \(F_t\subseteq S^c\) has at most \(k\) positions at each time, then
\[
\frac1{|I'|}\sum_{t\in I'}\|K(\mathbf1_{F_t}A_{+,t})\|_m^2
\le \frac{p}{n}\frac{|S|}{n}k\frac1{|I'|}\sum_{t\in I'}\|A_{+,t}\|^2
=O_\eta(k/T)
\]
at critical energy. The sets may be selected from the full trajectory. Centering only reduces this bound, and the complete transported variance is \(O(T^{-1/2})\) by (7). Thus any \(k=o(\sqrt T)\) exterior source coordinates per time may be deleted at cost \(o(T^{-1/2})\) in the variance. In particular the marked site can be removed from the exterior source.

## A critical kinetic term needs both directions of negative activation variation

Put \(L_i=\sum_{t=a}^{b-1}|v_t(i)|\). Partition the velocity sequence into blocks of length between \(h\) and \(2h\). As in the first bound of (3), use the block mean and the squared differences. Here the mean numerator on a block is bounded by the sum of absolute velocities on that block, so (1) gives
\[
\sum_{t=a}^{b-1}\|v_t\|_m^2
\le h^{-1}\|L\|_m^2+4h^2\|v_a\|^2.
\tag{8}
\]
If \(\operatorname{Var}_{m,I}(v)\ge c/\sqrt T\) along a sequence, the left side is \(\gg_c\sqrt T\). Choose \(h\asymp_c T^{3/8}\) with a sufficiently small constant so the second term in (8) is less than half the required energy. This forces \(\|L\|_m^2\gg_c T^{7/8}\).

At critical total energy the net displacement has squared norm \(\|z_b-z_a\|_m^2=O(\sqrt T)\). Since the time-sums of the positive and negative velocities are \((L+(z_b-z_a))/2\) and \((L-(z_b-z_a))/2\), each must have squared masked norm \(\gg_c T^{7/8}\). The same conclusion holds for the positive and negative increments of \(A_{-,t}\). Indeed, \(v_t=\Delta A_{+,t}-\Delta A_{-,t}\) and at each receiver
\[
\sum_{t=a}^{b-1}|\Delta A_{+,t}(i)|\le 2 C_i+A_{+,a}(i)+A_{+,b}(i).
\]
The right side has squared receiver norm \(O(\mathcal M)\), by the credit, the start energy, and \(A_{+,b}(i)\le\sqrt{\tau/n}\) on \(S\). Taking positive or negative parts of the derivative is 1-Lipschitz, so the two directional sums for \(A_-\) differ from those for \(-v\) by only \(O(T^{1/4})\) in masked norm. This gives a separate test for kinetic obstructions on the actual credited receiver.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-credited-velocity-check.py --primes 5 997 12553 22769 100049 1000033 --square-roots 31 151
```

The script uses the actual mask at \(\eta=0.005\). At six primes and both orientations of two prime squares it verifies the one-lag budget, the positive-activation block bounds, the squared residual bound in (5), and (8) numerically. It independently evaluates the original velocity, the full opposite projection and the exterior transport. Selected prime readings are:

| \(p\) | \(\sqrt T\operatorname{Var}_{m,I}(v)\) | \(\sqrt T\operatorname{Var}_{m,I'}(P_-A_+)\) | \(\sqrt T\operatorname{Var}_{m,I'}(K f)/4\) |
| ---: | ---: | ---: | ---: |
| 997 | \(1.2557\cdot10^{-3}\) | \(6.6314\cdot10^{-4}\) | \(4.6392\cdot10^{-4}\) |
| 12553 | \(1.2379\cdot10^{-4}\) | \(9.6467\cdot10^{-5}\) | \(8.2129\cdot10^{-5}\) |
| 100049 | \(2.4623\cdot10^{-5}\) | \(2.1058\cdot10^{-5}\) | \(1.8979\cdot10^{-5}\) |
| 1000033 | \(2.8752\cdot10^{-7}\) | \(2.5610\cdot10^{-7}\) | \(2.4248\cdot10^{-7}\) |

These are floating-point readings on the stated finite orders. They do not settle whether the exterior transport is \(o(T^{-1/2})\) through primes.
