# A joint Fourier mask for suppressing the convolution dips

The [positive multiplier test](signed-defect-overlap-height-scale.md#positive-overlap-on-an-early-fourier-mask) can also require large receiver amplitudes at the later offset. If the dips are suppressed at every fixed earlier offset, a joint mask of size \(o(\sqrt n F(d))\) must carry an overlap of order \(E_d\). The size and contribution refer to the same set of modes. The deductions await independent review.

## Keeping large modes at both offsets

Use the [physical overlap and contact notation](signed-defect-physical-overlap-dips.md#exact-comparison-on-the-later-contact) for a fixed sign and fixed \(0<d<D\). Suppose \(F(D)\le M\) on a prime subsequence. For \(0<s\le d\) write \(Z_s=\sqrt n m_s\widehat u_s\) on \(D_\sigma\). For \(\Lambda\ge1\) define

\[
 A_{s,d}(\Lambda)
 =\{\xi\in D_\sigma: Z_s(\xi)>1/4,\ |Z_d(\xi)|>\Lambda\},
 \qquad
 J_{s,d}(\Lambda)
 =\sum_{\xi\in A_{s,d}(\Lambda)} Z_s(\xi)|\widehat u_d(\xi)|^2 .
\]

Both cutoffs are dimensionless. The early test uses a positive multiplier and the later cutoff allows both signs. The dip estimate and the signed cubic bound in the physical overlap test give

\[
 \mathcal P_{s,d}
  +\sum_{\xi\in D_\sigma} Z_s(\xi)|\widehat u_d(\xi)|^2
 \ge E_d-O(1)-2m_s\sqrt n.                                   \tag{1}
\]

On \(|Z_d|\le \Lambda\), Cauchy–Schwarz bounds the absolute contribution of the whole set by

\[
 \begin{aligned}
 \frac{\Lambda}{\sqrt n m_d}\|Z_s\|_2
           \left(\sum_{D_\sigma}|\widehat u_d|^2\right)^{1/2}
 &\le (1+o(1))\Lambda E_d\sqrt{F(s)/F(d)} .
 \end{aligned}                                                \tag{2}
\]

Here Parseval gives \(\|Z_s\|_2\le\sqrt n m_s\sqrt{E_s+x_s^2}\), and \(E_s,E_d\gg_{D,d,M}\sqrt T\) by the later-offset pairing. The error is uniform in \(0<s\le d\). On the remaining set with \(Z_s\le1/4\) the signed contribution is at most \((E_d+O(1))/4\). Consequently, for \(s=\rho d\) with fixed \(0<\rho<1\),

\[
 \mathcal P_{s,d}+J_{s,d}(\Lambda)
 \ge \left(\tfrac34-(1+o(1))\Lambda\rho
                       -O_{D,d,M}(\rho)\right)E_d-O(1).         \tag{3}
\]

For the last error use \(m_s\sqrt n/E_d\ll_{D,d,M}\sqrt{F(s)}\) and convexity of \(\sqrt F\), as in the physical overlap test. Parseval separately gives

\[
 |A_{s,d}(\Lambda)|\le(1+o(1))\sqrt n
                      \min\{16F(s),F(d)/\Lambda^2\}.           \tag{4}
\]

In particular, assume \(\mathcal P_{s,d}=o(E_d)\) on the same subsequence for every fixed \(0<s<d\). Choose a sufficiently small constant \(c>0\) depending on \(D,d,M\). For each fixed \(\Lambda\ge1\), at \(s=cd/\Lambda^2\), equations (3) and (4) give

\[
 J_{s,d}(\Lambda)\ge E_d/2,
 \qquad
 |A_{s,d}(\Lambda)|\ll_{D,d,M}\Lambda^{-4}\sqrt n F(d)
 \tag{5}
\]

for all sufficiently large primes on the subsequence. A diagonal choice over integer \(\Lambda\) gives one sequence \(\Lambda_p\to\infty\) for which both conclusions hold, with \(s_p=cd/\Lambda_p^2\). Choose the growth slowly enough that the bounds for every preceding fixed cutoff have taken effect. This consequence does not give a rate for \(\Lambda_p\) or uniform control over arbitrary shrinking offsets.

## The projected row and its actual complement

Let \(A=A_{s,d}(\Lambda)\), \(w=P_Au_d\), \(E_A=\|w\|^2\), and \(g_d=m_dE_d\). The mask is closed under inversion, so \(w\) is even and real. It has mean zero, and Fourier inversion gives

\[
 \|w\|_\infty
 \le\frac{1}{\sqrt n}\sum_{\xi\in A}|\widehat u_d(\xi)|
 \le \frac{m_d E_A}{\Lambda}\le (1+o(1))\frac{g_d}{\Lambda}.
 \tag{6}
\]

The last error uses \(E_A\le E_d+x_d^2-1\). The sharper middle bound uses only the energy retained by this very mask. Substituting \(v_s=(1+\tau_s)e_0+q_s-m_su_s\), with \(\tau_s=m_sx_s\), into the opposite-sector pairing against \(w*w\) gives the exact autocorrelation identity

\[
 \langle q_s,w*w\rangle=J_{s,d}(\Lambda)-(1+\tau_s)E_A .
 \tag{7}
\]

Indeed \(w*w\) is a centered same-sector row with root \(E_A\), and \(m_s\langle u_s,w*w\rangle=J_{s,d}(\Lambda)\). If (5) holds and \(E_A\le E_d/8\), then (7) gives \(\langle q_s,w*w\rangle\ge E_d/3\) for all sufficiently large primes. Thus even a mask with a small share of the late second norm must have an order-\(E_d\) autocorrelation sample against the earlier actual positive complement.

For a mask carrying a substantial share of \(E_d\), a different constraint concerns deleting it. Since \(q_du_d=0\) pointwise, the same opposite-sector pairing against \(w\) gives

\[
 \langle q_d,(u_d-w)_-\rangle
 \ge \langle q_d,w\rangle
 =m_d E_A-(1+\tau_d)w(0)
 \ge m_d E_A\left(1-\frac{1+\tau_d}{\Lambda}\right).
 \tag{8}
\]

In particular, spectral deletion at \(\Lambda>1+\tau_d\) creates negativity on the actual positive complement whenever \(E_A>0\). This weighted loss uses the sharper energy-dependent bound in (6).

More generally, for every mass-normalized feasible same-sector row \(u'\), with root \(x'\) and bulk \(f'\), the exact pairing with \(v_d\) gives

\[
 \|f'\|^2-E_d
  =\|f'-f_d\|^2+\frac{2}{m_d}
                      \bigl(x'-x_d+\langle q_d,u'\rangle\bigr).
 \tag{9}
\]

If \(\|f'\|^2\le E_d\) and \(x_d-x'\le g_d/\Lambda\), then \(0\le x_d-x'\le g_d/\Lambda\) and \(\|u'-u_d\|^2\le 2E_d/\Lambda+(g_d/\Lambda)^2\). For a growing cutoff in (5), any such row must therefore retain \(\sqrt{E_A}-o(\sqrt{E_d})\) of norm on \(A\). When \(E_A\ge E_d/8\), a repair that maintains both the mark to this precision and the bulk-energy bound must retain a fixed fraction of the high-mode norm.

Equations (3) and (5) localize the signed contribution that could replace the physical dips. Equations (7) and (8) specify two constraints on the actual complementary rows. The prime-uniform upper bounds for these patterns, and the first credited tail, remain open.

## Finite replay

The [outward checker](../../research/paley-signed-defect-joint-mask-check.py) uses the actual certified contacts at \(p=997\), both signs, and offsets \(1/16,1/2\). The mask with thresholds \((1/4,1)\) is empty for both signs at this prime. The secondary thresholds \((1/50,1/5)\) keep respectively 54 and 38 modes, from early masks of 92 and 72 modes. On these nonempty masks the replay takes the inverse Fourier projection and computes its autocorrelation directly. The energy, two complementary samples, and cross-contact energy identity have residual enclosures below \(7.7\cdot10^{-8}\). The finite cases also pass the discarded-mode bound (2) and the height bound (6).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-joint-mask-check.py
~~~
