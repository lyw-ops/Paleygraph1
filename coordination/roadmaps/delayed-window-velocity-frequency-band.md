# The kinetic time band and the low modes of unfiltered curvature

This draft continues the [exterior velocity comparison](delayed-window-exterior-velocity.md#an-exterior-formula-for-the-remaining-velocity-variance) for the original credited tail. At critical total energy, velocity variance is tight in time-mode number divided by \(\sqrt T\). The signed curvature can instead be evaluated from a fixed number of sine modes to prescribed accuracy at the covariance scale. Both estimates use the unfiltered orbit and its original receiver.

## A cosine–sine relation on the original time window

Keep \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(d=b-a\). The orbit starts from zero with root weight one and bulk weight \(1/(Tn)\). Use counting norms and the actual \(m=m_\eta\), \(B=B_\eta\), \(S=\{B>0\}\) from the credited window. Write \(J\) for spatial constant projection and \(P_\pm=(I-J\pm K)/2\). Put \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\). Write
\[
y_j=z_{a+j}-(1-j/d)z_a-(j/d)z_b,\qquad 0\le j\le d .
\]
Then \(y_0=y_d=0\) and \(y_{j+1}-y_j=v_{a+j}-\bar v\). Denote by \(\widetilde y_r\) the coefficients in the orthonormal sine basis \(\sqrt{2/d}\sin(\pi rj/d)\) on \(1\le j<d\), and by \(\widetilde v_r\) the coefficients of \(v_{a+j}\) in the orthonormal cosine basis \(\sqrt{2/d}\cos(\pi r(j+1/2)/d)\) on \(0\le j<d\) for \(1\le r<d\). The cosine constant has coefficient \(\sqrt d\,\bar v\). Since differences of the sine basis vectors are cosine basis vectors multiplied by \(s_r=2\sin(\pi r/(2d))\), one has
\[
\widetilde v_r=s_r \widetilde y_r,\qquad
\sum_{r=1}^{d-1}s_r^2\|\widetilde v_r\|_m^2
=\sum_{j=0}^{d-2}\|v_{a+j+1}-v_{a+j}\|_m^2 .
\tag{1}
\]
For the last formula the difference of a cosine basis vector at \(j+1\) and \(j\) is \(-s_r\) times the sine basis vector at \(j+1\); its constant difference vanishes.

Since \(\sum_j\|y_j\|^2\ll d\mathcal M\), for \(0<\epsilon\le1\),
\[
\sum_{1\le r<\epsilon\sqrt T}\|\widetilde v_r\|_m^2
\ll \epsilon^2\mathcal M .
\tag{2}
\]
These bounds also apply with \(m=1\).

## A high-mode bound using the late part of the velocity

The [uniform velocity bound](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6) gives \(\|v_t\|^2\ll(t+1)^{-1/2}\). Firm nonexpansiveness gives \(\sum_{t=u}^{b-2}\|v_{t+1}-v_t\|^2\le\|v_u\|^2\). For \(L\ge1\), cut at \(u=\max(a,\lceil T/L^2\rceil)\). The discarded early array has squared norm \(O(\sqrt T/L)\), using the speed bound if \(u>a\). Pad the remaining array by zeros for \(a\le t<u\). Its squared first differences sum to \(O((u+1)^{-1/2})\), including a possible jump of size \(\|v_u\|^2\) at the cut. By (1), with \(s_r\gg r/d\), its cosine power above \(L\sqrt T\) is bounded by \(O(T/(L^2\sqrt{u+1}))=O(\sqrt T/L)\). Adding back the early array by the triangle inequality proves
\[
\boxed{\qquad \sum_{r>L\sqrt T}\|\widetilde v_r\|_m^2\ll\sqrt T/L .\qquad}
\tag{3}
\]
If the upper cutoff exceeds the available modes the sum is zero. This proof gives (3) for all \(L\ge1\) with a uniform constant. It does not require critical total energy.

Let \(F_{a+j}=\mathbf1_{S^c} A_{+,a+j+1}\) for \(0\le j\le d-2\), and \(F_{b-1}=0\). To transfer the same cosine basis to the exterior source, retain the squared time-array comparison that precedes the variance argument of (7) in the [exterior velocity draft](delayed-window-exterior-velocity.md#an-exterior-formula-for-the-remaining-velocity-variance). Its (5) first compares \(v_t\) to \(-P_-A_{+,t+1}\) on the receiver. The squared array error there is \(O(T^{1/8})\) when \(\mathcal M=O(\sqrt T)\), including the last velocity. Deleting the inside input gives squared error \(O(T^{7/20})\). On \(S\), \(-P_-F_t=(K+J)F_t/2\); the constant sector costs \(O_\eta(T^{-1/2})\) in squared array norm. Therefore
\[
\sum_{t=a}^{b-1}\|v_t-KF_t/2\|_m^2=O_\eta(T^{7/20}).
\tag{4}
\]
Since the whole velocity has power \(O(\sqrt T)\), for every set \(R\) of temporal modes,
\[
\left|\sum_{r\in R}\|\widetilde v_r\|_m^2
-\tfrac14\sum_{r\in R}\|\widetilde{KF}_r\|_m^2\right|
=O_\eta(T^{17/40}).
\tag{5}
\]
Here the cosine transform of the padded array uses the same length \(d\). This follows from (4), orthogonal projection onto \(R\), and Cauchy–Schwarz. With \(R_{\epsilon,L}=\{r:\epsilon\sqrt T\le r\le L\sqrt T,\ 1\le r<d\}\), (2)–(5) show
\[
\operatorname{Var}_{m}(v)
=\frac1{4d}\sum_{r\in R_{\epsilon,L}}\|\widetilde{KF}_r\|_m^2
+O_\eta\!\left((\epsilon^2+L^{-1})T^{-1/2}+T^{-23/40}\right)
\qquad(\mathcal M=O(\sqrt T)).
\tag{6}
\]
For example a contribution \(\ge cT^{-1/2}\) along a critical-energy sequence persists on one band with fixed positive \(\epsilon\) and finite \(L\) depending on \(c\) and the energy bound. Conversely a bound \(o(T^{-1/2})\) on the displayed band energy for every such fixed band suffices for the original variance by taking \(\epsilon\downarrow0\) and \(L\to\infty\) after the prime limit.

## A test using actual negative increments at lags of order \(\sqrt T\)

There is a version that uses no temporal transforms in the quantity to be estimated. Write \(N_t^0=(-z_t^0)_+\) on the zero-floor orbit from the same zero start, and keep the mask \(m\) of the positive-floor orbit. For fixed \(\alpha>0\) let \(h=2\lfloor\alpha\sqrt T\rfloor+1\). At critical total energy the velocity bound \(o(T^{-1/2})\) is equivalent to
\[
\frac1d\sum_{t=a}^{b-h}\|N_{t+h}^0-N_t^0\|_m^2=o(\sqrt T)
\tag{6a}
\]
for every sufficiently small fixed \(\alpha>0\). It is also enough to have (6a) for a sequence of fixed \(\alpha>0\) tending to zero.

To prove this first use \(\Delta_h z_t\) on the positive-floor orbit. The block Cauchy–Schwarz inequality and the fact that each \(v_t\) occurs at most \(h\) times give \(\sum_t\|\Delta_h z_t\|_m^2\le h^2\sum_t\|v_t\|_m^2\). The constant velocity contributes \(d\|\bar v\|_m^2=O(\mathcal M/d)\), so negligible variance implies the asserted lag bound. Conversely suppose the variance is at least \(c/\sqrt T\). By (3) all but at most \(O(\sqrt T/L)\) of its time-array power is below \(L\sqrt T\). Choose \(L\) large for this \(c\). Evenly reflect the centered velocity to the cyclic array of length \(2d\) and average over the centered block of length \(h\). On the cosine mode \(r\) this average has multiplier \(\sin(\pi r h/(2d))/(h\sin(\pi r/(2d)))\). Choose a sufficiently small fixed \(\alpha\) so the multiplier is bounded below by a positive constant for all \(r\le L\sqrt T\). The averaged array on the original interval then has squared norm \(\gg_c\sqrt T\).

The first and last \((h-1)/2\) entries of that averaged array together have squared norm \(O(T^{1/4})\). Indeed Jensen bounds these entries by a constant times the velocity energy within distance \(2h\) of the two endpoints, using \(\|v_t\|^2\ll(t+1)^{-1/2}\), plus \(O(h\|\bar v\|^2)\). At each remaining time the centered block average is \(\Delta_h z_t/h-\bar v\), after reindexing its starting time. The constant velocity has negligible squared norm as above. Thus \(\sum_{t=a}^{b-h}\|\Delta_h z_t\|_m^2\gg_{c,\alpha} T^{3/2}\).

To pass to \(N^0\), use \(-z_t=N_t^\tau-(z_t)_+\), where \(N_t^\tau=(-z_t)_+\). Over all original times \(a\le t\le b\), the squared receiver norm of the positive part sums to \(O(\mathcal M+T^{7/20})\) by (4) of the exterior velocity draft, including the endpoint states separately. The cross-floor bound \(\|z_t-z_t^0\|=O(1)\) changes the negative part by \(O(1)\) per time. Consequently the arrays \(-\Delta_h z_t\) and \(\Delta_h N_t^0\) differ in squared receiver norm by \(O(T)=o(T^{3/2})\). Both arrays have squared norm \(O(T\mathcal M)\), so (6a) and the corresponding state-increment test have the same little-oh criterion. Finally, if (6a) fails at a fixed lag constant, the individual squared increments are \(O(\sqrt T)\), so a positive fraction of times have squared increment \(\gg\sqrt T\).

The lag test also has an exact negative-sector version. In (6a), drop the last term at \(t=b-h\) and replace the remaining increment by \(P_-\Delta_h A_{-,t}^0\), where \(A_{-,t}^0\) has the true positive root floor and zero bulk floor. The last term costs \(O(\sqrt T/d)\) in the time average. On \(S\), \(A_{-,t}^0=N_t^0\). For \(t+h<b\), the exact relation \(P_+A_{-,t}^0=P_+v_t^0\) and the constant part \(J\Delta_h A_{-,t}^0=J\Delta_h\phi_t^0/2\) give
\[
\sum_{t=a}^{b-h-1}\|(I-P_-)\Delta_h A_{-,t}^0\|^2
\ll \|z_h^0\|^2=O(\sqrt T).
\]
Here the summed squared lag difference of velocities and the summed constant part of the activation are both charged to the [unmasked lag loss](delayed-window-temporal-modes.md#a-signed-lag-sum-with-the-actual-occupation). This squared array error is below \(T^{3/2}\). Thus the two tests have the same little-oh criterion on the prescribed mask.

## The signed curvature has a fixed-mode approximation

For the same \(y\) the [curvature sum](delayed-window-covariance-thresholds.md#time-curvature-in-the-original-unfiltered-covariance) is \(\mathscr C=-2\sum_{j=1}^{d-1} y_j\), because the interior affine part sums to \((d-1)(z_a+z_b)/2\). The elementary finite sine sum is zero for even \(r\), and is \(\cot(\pi r/(2d))\) for odd \(r\). Hence exactly
\[
\mathscr C=-2\sqrt{2/d}\sum_{\substack{1\le r<d\\r\ {\rm odd}}}
\cot(\pi r/(2d))\,\widetilde y_r .
\tag{7}
\]
Let \(\mathscr C_{\le J}\) retain only \(r\le J\) here. The squared sum of the omitted coefficients, including the factor \(2\sqrt{2/d}\), is \(O(d/J)\), since \(\cot(\pi r/(2d))\le 2d/(\pi r)\). Cauchy–Schwarz and \(\|B\|\le\sqrt{\mathcal M}\) give
\[
\left|\frac{2}{d^2}\langle B,\mathscr C-\mathscr C_{\le J}\rangle\right|
\ll \frac{\mathcal M}{d\sqrt J} .
\tag{8}
\]
For each fixed accuracy a fixed \(J\) therefore suffices for the curvature contribution on a critical-energy sequence.

In the original balance \(\Gamma(m)=4\sum_i m_i(O_i-w_i)+2\operatorname{Var}_{m}(v)-2\langle B,\mathscr C\rangle/d^2\), one can retain the full overlap, use (6) for the variance and (8) for the signed curvature. The two time-mode ranges can be disjoint at the stated precision. Neither their separation nor the norm estimates give the arithmetic sign comparison needed for the credited-tail bound. The prime-uniform band transport, the signed low-mode comparison against the actual overlap, and excess negative occupation remain open. The deductions await independent review.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-velocity-frequency-check.py --primes 5 997 12553 22769 100049 1000033 --square-roots 31 151
```

The replay uses the actual receiver at \(\eta=0.005\), with \(\epsilon=1/2\), \(L=2\), \(J=3\), and \(\alpha=1/4\). It checks the two identities in (1), the numerical low and high power bounds with the actual early/suffix split, the reflected block multiplier and its interior time-lag identity, and the full sine expression (7). The largest absolute identity residual across six primes and four square orientations was below \(2.5\cdot10^{-15}\). It also evolves the zero-floor trajectory independently for the readings in (6a), keeping the original positive-floor mask. All checks are floating point.

| \(p\) | Velocity variance \(\times\sqrt T\) | Retained band contribution \(\times\sqrt T\) | Exterior contribution in (6) \(\times\sqrt T\) | Time average in (6a) divided by \(\sqrt T\) |
| ---: | ---: | ---: | ---: | ---: |
| 12553 | \(1.2379\cdot10^{-4}\) | \(6.2007\cdot10^{-5}\) | \(5.7993\cdot10^{-5}\) | \(7.3890\cdot10^{-5}\) |
| 100049 | \(2.4623\cdot10^{-5}\) | \(1.0876\cdot10^{-5}\) | \(9.6056\cdot10^{-6}\) | \(7.3451\cdot10^{-6}\) |
| 1000033 | \(2.8752\cdot10^{-7}\) | \(1.3344\cdot10^{-7}\) | \(1.3004\cdot10^{-7}\) | \(8.3006\cdot10^{-8}\) |

At \(p=1000033\) the scaled full curvature term is \(-7.9971\cdot10^{-6}\), and the scaled \(J=3\) term is \(-7.5410\cdot10^{-6}\). The displayed finite ratios do not bound either term through primes.
