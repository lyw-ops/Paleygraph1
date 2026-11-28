# Rooted inverse across contact support changes

The rooted inverse and homogeneous mass of an actual R221 contact satisfy an exact exchange law at a support change. The contact mark and its bulk energy are nonincreasing in the offset. Outward certificates show that the rooted inverse itself can increase, for both signs at \(p=997\). The deductions await independent review.

## Evolution on a fixed support

Use the [signed-defect contact and inverse](signed-defect-contact-resolvent.md#decomposition-on-the-actual-contact-support) for one sign and write \(a=a_d=r_\sigma-d/\sqrt T>0\). Put \(y_d=m_du_d=b_d+\tau_d e_0\) with \(\tau_d=m_dx_d>0\). For a support \(S=\operatorname{supp} b_d\), let \(W_S\) be the subspace of \(U_\sigma\) supported on \(S\). Set \(h_S=\Pi_{W_S}j\) and \(\mathcal H_S=\|h_S\|^2\). Let \(z_S\) be the full minimum-norm row in \(U_\sigma\) with mark one supported on \(\{0\}\cup S\). It is orthogonal to \(W_S\). Write \(\mathcal R_S=\|z_S\|^2-1\) and \(B_S=\langle j,z_S\rangle\). The [complementary equations](signed-defect-contact-resolvent.md#the-simultaneous-equation-for-the-opposite-positive-part) give

\[
 y_d=\tau_d z_S-a_d h_S,\qquad
 \tau_d\mathcal R_S=1-a_dB_S,\qquad
 m_d=\tau_dB_S-a_d\mathcal H_S.                                     \tag{1}
\]

On compact intervals of positive offsets and positive means, the [two-offset slack identity](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) gives continuity of \(b_d\) using the subgradient bound on \(m_d\) from a later offset. The mark \(\tau_d\) is continuous as well, since \(P_{-\sigma}y_d=0\) gives

\[
 \tau_d=-\frac{\langle P_{-\sigma}e_0,b_d\rangle}{(P_{-\sigma})_{00}}.
\]

Taking the mass of \(y_d\) then gives continuity of \(m_d\), so \(x_d=\tau_d/m_d\) and \(E_d=\|b_d\|^2/m_d^2\) are continuous. The [fixed-support interval argument](signed-defect-contact-support-exits.md#curvature-across-all-support-intervals) leaves finitely many boundaries for each \(p\).

On each open fixed-support interval, differentiating (1) yields

\[
 \tau'_d=\frac{B_S}{\sqrt T\,\mathcal R_S},\qquad
 m'_d=\frac{B_S^2/\mathcal R_S+\mathcal H_S}{\sqrt T},\qquad
 F'(d)=\frac{2\sqrt n}{\sqrt T}m_d.                                 \tag{2}
\]

For the third identity, differentiate \(F(d)=\sqrt n(\tau_d^2\mathcal R_S+a_d^2\mathcal H_S)\). The one-sided values of \(F'\) agree at each boundary by continuity of \(m_d\). Differentiating \(x_d=\tau_d/m_d\) and applying (1) gives

\[
 x'_d=-\frac{\mathcal H_S}{m_d^2\sqrt T\,\mathcal R_S},\qquad
 E'_d=-\frac{2\mathcal H_S}{m_d^3\sqrt T\,\mathcal R_S}.             \tag{3}
\]

For the second formula, \(u'_d\) has mass zero and is supported on \(\{0\}\cup S\). Pair it with \(v_d=(1+\tau_d)e_0+q_d-m_du_d\). The pairing vanishes by the opposite affine sectors. Since \(q_d\) vanishes on the support, this yields \(x'_d=m_d E'_d/2\).

Equations (2) and (3) show that \(\tau_d,m_d\) increase and \(x_d,E_d\) are nonincreasing. Where \(\mathcal H_S=0\), the full normalized contact is constant because \(u_d=x_d z_S\). From \(a_d\le x_d\le r_\sigma\) and continuity at the interior boundaries one obtains the improper integral

\[
 \sqrt T\,(r_\sigma-x_d)
   =\int_0^d \frac{\mathcal H(t)}{m_t^2\mathcal R(t)}\,dt\le d.      \tag{4}
\]

## Exchange at a support boundary

At a boundary \(d_*\), take \(S_-,S_+\) from the adjacent open intervals. Use \(\Delta\) for the right-minus-left change and take \(a,\tau\) at the boundary. Continuity of \(y\), together with (1), gives

\[
 \tau\Delta z=a\Delta h,\qquad
 \tau^2\Delta\mathcal R+a^2\Delta\mathcal H=0,\qquad
 \Delta B=-\frac{\tau}{a}\Delta\mathcal R.                           \tag{5}
\]

The second identity equates the two expressions for \(\|y-\tau e_0\|^2\) by orthogonality. The third subtracts the rooted mark equations. These identities allow arbitrary simultaneous changes of the support.

With \(k(d)=(a_d/\tau_d)^2\), the jumps of \(\mathcal R+k\mathcal H\) vanish and its ordinary derivative is \(k'\mathcal H\). Thus for two offsets inside fixed-support intervals,

\[
 \mathcal R(d_2)+k(d_2)\mathcal H(d_2)
 =\mathcal R(d_1)+k(d_1)\mathcal H(d_1)
   +\int_{d_1}^{d_2} k'(t)\mathcal H(t)\,dt.                        \tag{6}
\]

Since \(k\) decreases by (2), \(\mathcal R(d_2)-\mathcal R(d_1)\le k(d_1)\mathcal H(d_1)\). In particular \(\mathcal H(d_1)=0\) bounds every subsequent rooted inverse on a stable support by \(\mathcal R(d_1)\). The combination on the left of (6) is \(E_{d_2}/x_{d_2}^2\).

For a nested exit, write \(S_{\rm small}=S_{\rm big}\setminus I\). Let \(L_I\) restrict a row to \(I\), \(\Pi=\Pi_{W_{S_{\rm big}}}\), and \(D=L_I\Pi L_I^*\). In the formulas below the subscript \(I\) means restriction. The norm changes are

\[
 \begin{aligned}
 \mathcal R_{\rm small}-\mathcal R_{\rm big}
   &=\langle (z_{\rm big})_I,D^+(z_{\rm big})_I\rangle,\\
 \mathcal H_{\rm big}-\mathcal H_{\rm small}
   &=\langle (h_{\rm big})_I,D^+(h_{\rm big})_I\rangle.
 \end{aligned}                                                     \tag{7}
\]

Indeed, \(z_{\rm small}-z_{\rm big}\) is the least-norm correction in \(W_{S_{\rm big}}\) with restriction \(-(z_{\rm big})_I\). The correction is orthogonal to \(z_{\rm big}\) and equals \(-\Pi L_I^* D^+(z_{\rm big})_I\). For the second formula, project \(h_{\rm big}\) onto the kernel of the restriction in \(W_{S_{\rm big}}\) and take the squared norm of the removed component. At an actual nested exit \(b_I=0\) at the boundary, so \(\tau(z_{\rm big})_I=a(h_{\rm big})_I\), in agreement with (5).

## Outward checks at the actual endpoints

The [replay](../../research/paley-signed-defect-switch-law-check.py) reuses the [outward support certificate](signed-defect-contact-support-exits.md#outward-support-certificates-at-p997) to enclose the bulk norm of the rooted row on each certified support. Both means range over the whole enclosure of their actual endpoint shifts. The later support in each comparison is the earlier support with one inversion orbit removed.

| Sign | Offsets | Removed indices | Certified lower bound for \(\mathcal R(d_2)-\mathcal R(d_1)\) |
| --- | --- | --- | --- |
| Plus | \(860/1000,862/1000\) | \(72,426\) | \(0.0014\) |
| Minus | \(960/1000,963/1000\) | \(21,477\) | \(0.0115\) |

These comparisons refute monotone decrease of the rooted inverse. The all-prime small-rooted-inverse estimate in measure and the first credited delayed tail remain open.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-switch-law-check.py
~~~
