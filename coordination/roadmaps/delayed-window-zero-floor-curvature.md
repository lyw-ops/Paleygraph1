# Early velocity and zero-floor curvature on the credited receiver

This draft continues the [unfiltered curvature balance](delayed-window-covariance-thresholds.md#time-curvature-in-the-original-unfiltered-covariance) for the first ordered estimate. The velocity charge in the original window is controlled by the energy through the start of that window. The actual covariance and negative occupation admit a comparison with zero-floor quantities at an error below the target scale in the critical-energy regime. The mask, terminal hinge and positive credit in the comparison come from the original positive-floor orbit.

## The early energy controls the whole velocity charge

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(\tau=1/T\). For \(\rho=\tau\) or \(0\), let \(z_t^\rho\) be the orbit with bulk weight \(\rho/n\), root weight one and zero start. Write \(v_t^\rho=z_{t+1}^\rho-z_t^\rho\) and \(E_\rho(h)=\max_{t\le h}\|z_t^\rho\|^2\). All spatial norms use counting measure.

The firmly nonexpansive update gives, for \(j\ge1\),
\[
\sum_{k=r}^{s}\|v_{k+j}^\rho-v_k^\rho\|^2
\le\|z_{r+j}^\rho-z_r^\rho\|^2\le\|z_j^\rho\|^2.
\]
This is the [lag budget](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6) applied starting at time \(r\), retaining just its squared velocity loss. For \(1\le h\le a+1\), take the backward velocity average
\[
u_{t,h}^\rho=\frac1h\sum_{j=0}^{h-1} v_{t-j}^\rho
=\frac{z_{t+1}^\rho-z_{t-h+1}^\rho}{h},\qquad a\le t<b.
\]
Its squared norm is at most \(\|z_h^\rho\|^2/h^2\) by nonexpansiveness. Jensen and the lag budget give \(\sum_{t=a}^{b-1}\|v_t^\rho-u_{t,h}^\rho\|^2\le h^{-1}\sum_{j=1}^{h-1}\|z_j^\rho\|^2\). Consequently
\[
\boxed{\quad
\sum_{t=a}^{b-1}\|v_t^\rho\|^2
\le \frac{2d}{h^2}\|z_h^\rho\|^2+\frac2h\sum_{j=1}^{h-1}\|z_j^\rho\|^2
\ll E_\rho(a)\quad(h=a).
\quad}
\tag{1}
\]
In the last step \(a^2\asymp d\). In particular the sum is \(O(\sqrt T)\) by the ordinary energy bound \(\|z_h^\rho\|^2\le 2(1+\rho)h\). The stronger hypothesis \(E_0(a)=o(\sqrt T)\) makes the velocity variance term \(o(T^{-1/2})\) for every mask with weights in \([0,1]\), for either floor. Indeed \(E_\tau(a)\le 2E_0(a)+4a\tau\) by the cross-floor bound. Conversely, critical-size velocity variance forces \(\|z_h^\rho\|^2\gg h\) at an actual \(h\asymp\sqrt T\) with \(h\le a\).

This obstruction would already give a fixed mean shortfall on the early prefix. Use \(u_t\) proportional to \((a/(a+1))^t\) on \(0\le t<a\), \(g_t=\sum_i\phi_t^\tau(i)/(2\sqrt n)\), \(g_u=\sum_{t<a}u_tg_t\). The early-prefix form of (1) in the [masked covariance draft](delayed-window-masked-covariance.md#an-explicit-dual-pair-from-the-finite-prefix) gives
\[
1+\tau(1-1/n)-g_u^2
\ \ge\ \frac1{2a}\sum_{t<a}u_t\|z_t^\tau\|^2.
\tag{2}
\]
If the large state occurs at \(h\asymp a\), subadditivity of the norm from nonexpansiveness gives \(\|z_h^\tau\|\le\|z_t^\tau\|+\|z_{h-t}^\tau\|\) for \(0\le t\le h\). It follows that \(\sum_{t=0}^h\|z_t^\tau\|^2\ge (h+1)\|z_h^\tau\|^2/4\gg a^2\), with the possible omitted endpoint \(t=a\) costing \(O(a)\). Thus (2) gives \(g_u\le1-c\) for a fixed \(c>0\). The zero-floor alternative gives the same shortfall because \(\|z_h^\tau-z_h^0\|^2\le2h\tau=o(1)\) at this earlier horizon. Proving \(g_u\ge1-o(1)\) at the earlier horizon would suffice to eliminate the speed term without the full-horizon energy estimate.

The shortfall gives two explicit nonnegative rows. Set \(U=\sum_{t<a}u_t A_{+,t}^\tau\), \(V=\sum_{t<a}u_t A_{-,t}^\tau\), and divide them by \(\rho_*=\sqrt{U(0)V(0)}\ge1\). The two new root entries have product one and both rows have scalar mass \(g_u/\rho_*\le1-c\). The same geometric-prefix calculation as (2) in the masked covariance draft, now with \(\delta=a/(a+2)\), gives
\[
\|(I-J+\delta K)V+(I-J-\delta K)U\|=O(a^{-1/2}).
\]
Here the endpoint term has coefficient \(O(1/a)\), and the averaged and terminal states have norm \(O(\sqrt a)\). Replacing \(\delta\) by one costs \(O(a^{-1/2})\), since \(U-V=\sum_{t<a}u_tz_t^\tau\). For \(P_\pm=(I-J\pm K)/2\) this proves \(\|P_+(V/\rho_*)\|+\|P_-(U/\rho_*)\|=O(a^{-1/2})\) by orthogonality. A speed obstruction therefore has a fixed mass shortfall and vanishing forbidden-sector norms on the genuine early prefix.

The [audited pair-distance inequality](../../research/gpt-isolated-audit-220.md#b-proof-report) supplies another sufficient test for this step. For a nonnegative opposite-cone pair \(u',v'\) with masses \(\sqrt n\) and root product \(\pi\), it gives \(E_0(a)\le4(\|u'-v'\|^2+2a(1-\sqrt\pi))\). Thus \(\|u'-v'\|^2=o(a)\) and \(\pi\to1\) already remove the velocity charge. In the capped construction a cap \(c_p=o(a)\) and relative product gap \(o(1)\) suffice for this part. The whole-horizon static criterion still requires the \(o(1/a)\) gap.

## Transport to zero floor with the actual credit

Write \(m=m_\eta\), \(B=B_\eta\), \(C_i=\sum_{a<t<b}A_{+,t}^\tau(i)\), \(S=\{B>0\}\), and let \(\mathcal M=1+\max_{t\le b}\|z_t^\tau\|^2\). Use the time-mean quantities
\[
\beta_i^0=\overline{(-z_t^0(i))_+},\qquad
\operatorname{Var}_m(v^\rho)=d^{-1}\sum_{t=a}^{b-1}\|v_t^\rho-\overline v^\rho\|_m^2 .
\]
Let \(\mathscr C^\rho\) denote the temporal second-difference sum of the [curvature balance](delayed-window-covariance-thresholds.md#time-curvature-in-the-original-unfiltered-covariance) for the indicated orbit.

The [same-time cross-floor identity](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) gives
\[
\max_{t\le b}\|z_t^\tau-z_t^0\|^2\le2b\tau,\qquad
\sum_{t<b}\|v_t^\tau-v_t^0\|^2\le2b\tau .
\tag{3}
\]
The endpoint and mean formula for \(\mathscr C^\rho\) shows \(\|\mathscr C^\tau-\mathscr C^0\|\ll d\), so its pairing with \(B\) changes by \(O(\sqrt{\mathcal M}/d)\) in the covariance. By (1) and (3), the difference of the two masked velocity variances is \(O(T^{-3/4})\). For this step subtracting the time mean is an orthogonal projection on the time array with a fixed spatial mask.

On \(S\), \(C_i\le(-z_b^\tau(i))_+\) and \(\overline A_{+,i}^\tau=(C_i+A_{+,a}^\tau(i))/d\). Thus \(\|\overline A_+^\tau\mathbf1_S\|\ll\sqrt{\mathcal M}/d\). Off the root \(0\le A_{-,t}^\tau-(-z_t^\tau)_+\le\sqrt{\tau/n}\). Together with (3) this gives \(\|(\overline A_-^\tau-\beta^0)\mathbf1_S\|=O(1)\), and the bulk \(\sum_i m_i w_i\le\tau\). Inserting these bounds in the exact curvature balance proves
\[
\boxed{\quad
\Gamma^\tau(m)=
\frac4d\sum_i m_i(C_i+A_{+,a}^\tau(i))\beta_i^0
+2\operatorname{Var}_m(v^0)
-\frac{2}{d^2}\langle B,\mathscr C^0\rangle
+O\!\left(\frac{\sqrt{\mathcal M}}d+T^{-3/4}\right).
\quad}
\tag{4}
\]
The error is \(O(T^{-3/4})\) when \(\mathcal M=O(\sqrt T)\). In that regime, if \(E_0(a)=o(\sqrt T)\), both the velocity and the \(A_{+,a}^\tau\beta^0\) contribution are \(o(T^{-1/2})\). The latter follows by Cauchy–Schwarz with \(\|A_{+,a}^\tau\mathbf1_S\|\le\sqrt{E_\tau(a)}+\sqrt\tau\).

The excess negative occupation can use the same \(\beta^0\). On \(S\), the difference between \(-\bar z^\tau\) and \(\beta^0\) is \(O(1)\) in counting norm, using (3) and \(\|\overline{(z^\tau)_+}\mathbf1_S\|\le\|\overline A_+^\tau\mathbf1_S\|\). By the Lipschitz property of positive parts,
\[
\left\|\mathbf1_S\left(Q_\eta^\tau-(2\beta^0-C-\eta d/\sqrt n)_+\right)\right\|=O(1).
\tag{5}
\]
At critical energy this changes the squared occupation term by \(O(T^{1/4})=o(\sqrt T)\). The actual selection \(S\) and deduction \(C\) in (4) and (5) are unchanged.

## The overlap needs separated positive and negative times

For any integer \(L\) with \(0\le L<d\), the near-diagonal part of the overlap in (4) satisfies
\[
\frac4{d^2}\sum_{\substack{a\le t,s<b\\|s-t|\le L}}
\sum_i m_i A_{+,t}^\tau(i)(-z_s^0(i))_+
\le\frac2{d^2}
\left((2L+1)\,2b\tau+\sum_{h=1}^L(\|z_h^\tau\|^2+\|z_h^0\|^2)\right).
\tag{6}
\]
For a fixed signed lag, the nonnegative cross-floor loss in (1) of the [zero-floor transport draft](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) bounds \(2A_{+,t}^\tau(-z_s^0)_+\) off the root. Start one of the two trajectories at time zero and shift the other by the lag magnitude. Summing the loss along the two trajectories costs at most the squared norm of the shifted initial state plus \(2b\tau\). The ordering of the floors only determines which squared norm enters. Summing over the lags gives (6). At critical energy the right side is \(o(T^{-1/2})\) whenever \(L=o(T)\). Taking \(L=\lfloor\epsilon d\rfloor\) gives \(O(\epsilon T^{-1/2})+O(T^{-3/2})\). Thus a critical positive overlap must have a contribution from pairs separated by a fixed fraction of the original window.

## Curvature as a signed comparison of endpoint lags

For a fixed mask and a single orbit \(z\), write \(D=z_a-z_b\). The endpoint formula gives
\[
\langle mD,\mathscr C\rangle
=\sum_{h=1}^{d-1}\left(\|z_{a+h}-z_a\|_m^2-\|z_b-z_{b-h}\|_m^2\right).
\tag{7}
\]
Indeed expanding the two squares before reindexing the second term gives \(\sum_{j=1}^{d-1}\langle mD,z_a+z_b-2z_{a+j}\rangle\). With \(m=1\) each summand on the right of (7) is nonnegative by nonexpansiveness. For the actual mask on the zero-floor orbit, replacing \(mD^0\) by \(B=mD^\tau\) costs \(O(\sqrt{\mathcal M}/d)\) after multiplying by \(2/d^2\), using (3), \(\|\mathscr C^0\|\ll d\sqrt{\mathcal M}\) and the bounded mask.

Thus after excluding critical velocity through (1), it suffices in (4) to compare this **local difference of early and late lag energies** to the long-lag overlap (6). The unmasked lag comparison does not give this on the selected prime coordinates. The prime-uniform early energy, the signed receiver comparison and the excess negative occupation are open. The deductions await independent review.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-zero-floor-curvature-check.py --primes 997 12553 22769 100049 1000033 --square-roots 31 151 313
```

The checker evolves both floors from zero and uses the actual positive-floor receiver at \(\eta=0.005\). Five primes and both orientations of three prime-square orders passed the early velocity, prefix deficit and same-time cross-floor checks. The maximum absolute residual of the direct unfiltered covariance against its exact curvature decomposition was below \(5.4\cdot10^{-16}\). The numerical checks are floating point.

| Prime \(p\) | \(E_\tau(a)/\sqrt T\) | \(\sum_{t=a}^{b-1}\|v_t^\tau\|^2/\sqrt T\) | \(\sqrt T\,\Gamma^\tau(m)\) | \(\sqrt T\) times the retained expression in (4) |
| ---: | ---: | ---: | ---: | ---: |
| 997 | 0.7662 | 0.08103 | \(-0.017042\) | \(0.024500\) |
| 12553 | 0.8632 | 0.03619 | \(-0.001571\) | \(0.003208\) |
| 100049 | 0.7493 | 0.02117 | \(-0.0004863\) | \(0.0005720\) |
| 1000033 | 0.5595 | 0.01282 | \(-7.3293\cdot10^{-6}\) | \(1.6959\cdot10^{-6}\) |

The two covariance readings have opposite signs in the prime replay. The scale of the transport error in (4) allows these finite differences. In particular at \(p=1000033\), the early mean is \(g_u=0.65548\) with \(a=8\), so that calculation does not approximate a verified early-prefix limit.
