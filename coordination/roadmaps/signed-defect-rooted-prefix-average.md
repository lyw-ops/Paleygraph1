# An endpoint-prefix average of the rooted inverse

The fixed-mean defect of an actual R221 contact is given, up to a relative error tending to zero, by a weighted integral of the reciprocal rooted inverse. The required growth of this average can be tested on prime-dependent shrinking prefixes of the offset axis. The argument also identifies the initial contact and certifies its first support interval for both signs at \(p=997\). The deductions await independent review.

## Integral from the actual endpoint

Fix the sign \(\sigma\), write \(r=r_\sigma\), and let \(a_d=r-d/\sqrt T>0\). Use the [contact switch law](signed-defect-contact-switch-law.md#evolution-on-a-fixed-support) with marked contact weight \(\tau_d=m_dx_d\), rooted inverse \(\mathcal R(d)>0\), and rooted mass \(B(d)\). On stable support intervals,

\[
 \tau'_d=\frac{B(d)}{\sqrt T\,\mathcal R(d)},\qquad
 F'(d)=\frac{2\sqrt n}{\sqrt T}\frac{\tau_d}{x_d},\qquad
 a_d\le x_d\le r,\qquad \frac{1}{x_d}\le B(d)\le\frac{1}{a_d}.
\]

The extension to the endpoint has \(F(0)=0\) and \(\tau_0=0\). Indeed the slice at \(d=0\) admits a nonnegative row. Interpolating this row with a minimizer at any positive offset bounds \(\|b_d\|=O(d)\) near zero at fixed \(p\), and \(\tau_d\) is linear in \(b_d\). Both derivatives can now be integrated across the finitely many support intervals. Exchanging the integrals gives the exact identity

\[
 F(d)=\frac{2\sqrt n}{T}
      \int_0^d\frac{B(s)}{\mathcal R(s)}
                \left(\int_s^d\frac{dt}{x_t}\right)ds.                \tag{1}
\]

In particular, putting \(I(d)=\int_0^d(d-s)/\mathcal R(s)\,ds\),

\[
 \frac{2\sqrt n}{Tr^2} I(d)
 \ \le\ F(d)\ \le\
 \frac{2\sqrt n}{T a_d^2} I(d).                                      \tag{2}
\]

For bounded \(d\), the ratio of the two coefficients is \(1+O(d/\sqrt T)\), uniformly over the target primes and signs. The estimate is relative to the actual defect and applies also when the defect tends to zero. There is no separate homogeneous mass estimate in (2).

## A criterion on shrinking prefixes

For \(d>0\) define

\[
 A_p(d)=\frac{\sqrt T}{d}\int_0^d\frac{ds}{\mathcal R(s)}.
\]

When \(2d<r\sqrt T\), the inequalities \(I(d)\le d\int_0^d ds/\mathcal R(s)\) and \(I(2d)\ge d\int_0^d ds/\mathcal R(s)\), together with (2), give

\[
 \frac{F(d)}{d^2}\ll A_p(d)\ll\frac{F(2d)}{(2d)^2}                    \tag{3}
\]

uniformly for bounded offsets and all sufficiently large \(p\). Here \(\sqrt n/T\sim\sqrt T\). Also, \(\sqrt F\) is convex by interpolating the pinned rows and using the triangle inequality for their negative parts. Since \(F(0)=0\), \(F(d)/d^2\) is nondecreasing. It follows that for each fixed \(D>0\),

\[
 \boxed{\quad
 \sup_{0<d\le D/2} A_p(d)\ll \frac{F(D)}{D^2}.
 \quad}                                                            \tag{4}
\]

In particular, when \(F(D)\to0\), the fraction of any prefix \((0,d)\), \(0<d\le D/2\), on which \(\mathcal R\le L\sqrt T\) is \(O(LF(D)/D^2)\). This holds for shrinking prefixes too.

The condition \(F(D)\to\infty\) at every fixed \(D>0\) is equivalent to the existence of \(d_p\to0\) with \(A_p(d_p)\to\infty\). One implication follows from (4), since eventually \(d_p\le D/2\) for each fixed \(D\). For the other, (3) gives \(A_p(1/k)\to\infty\) for each fixed positive integer \(k\). Choose \(d_p=1/k\) with \(k\) increasing slowly enough to retain \(A_p(d_p)\ge k\). The two signs can use the same sequence by taking a common prime cutoff for each \(k\).

For example, it suffices to find an interval \(J_p\subset(0,d_p)\) with \(\mathcal R(s)\le R_p\) in its interior, where

\[
 \frac{|J_p|}{d_p}\frac{\sqrt T}{R_p}\longrightarrow\infty.
\]

This permits absolute lengths tending to zero. The bound tests the actual contact support and the fraction of its prefix covered by the interval.

## The first support interval and its rooted energy

At each fixed field order the finiteness of the support intervals gives an initial interval with constant support \(S\). Write \(y_d=\tau_d z_S-a_d h_S\) as in the [rooted decomposition](signed-defect-contact-switch-law.md#evolution-on-a-fixed-support). Here \(y_d=b_d+\tau_de_0\to0\) and \(\tau_d\to0\), so \(h_S=0\) because \(a_d\to r>0\). It follows that \(u_d=x_d z_S\) on this interval. Its mass fixes \(x_d=1/B_S\), and \(a_d\le x_d\le r\) then implies \(x_d=r\).

Let \(X\) be the least-bulk-norm spectrum at the exact endpoint, and set \(E_*=\|X_{\rm bulk}\|^2\). The ratio formula for \(F\) compares \(X\) and this constant contact at equal mark \(r\). It shows that the contact has the least bulk norm, so strict convexity identifies it with \(X\). Consequently the exact initial values are

\[
 \mathcal R(0^+)=E_*/r^2,\qquad
 F(d)=\frac{\sqrt n}{T E_*}d^2
 \quad\text{on the first support interval}.                          \tag{5}
\]

Since \(\mathcal H=0\) there, the [support change law](signed-defect-contact-switch-law.md#exchange-at-a-support-boundary) gives \(\mathcal R(d)\le E_*/r^2\) on every subsequent stable support at positive mean. A bound \(E_*=o(\sqrt T)\) on both signs would already suffice by (5) and monotonicity of \(F(d)/d^2\). The prefix criterion also allows estimates on supports after the first change.

## Outward certificate at \(p=997\)

The [replay](../../research/paley-signed-defect-endpoint-prefix-certificate.py) works on the even coordinate orbits. It certifies that \(G=I_C-(P_{-\sigma})_{C,C}\) is invertible for the proposed complement \(C\) and that \(|C|\) equals the dimension of the even \(U_\sigma\). Thus restriction from even \(U_\sigma\) to \(C\) is injective and there is no even homogeneous row supported on \(S\). The exact Paley projection gives a strictly positive rooted row on \(S\), with root one, and \(B=(G^{-1}j_C)_0\), \(\mathcal R=(G^{-1}e_0)_0-1\). The identity for \(B\) uses self-adjointness in the orbit-size weighted inner product.

Put \(r=1/B\). The even row with values \(Q_C(0)=G^{-1}(rj_C)\) on \(C\) and zero on \(S\) has mark one and \(\langle j,Q(0)\rangle=r\). It belongs to \(U_{-\sigma}\) and is strictly positive on \(C\). The normalized rooted row \(rz_S\) is a nonnegative witness in \(U_\sigma\) with mark \(r\). Complementarity therefore certifies the exact endpoint. For positive offsets the replay uses the affine row

\[
 Q_C(d)=G^{-1}\left[\left(r-\frac d{\sqrt T}\right)j_C+
                                 \frac{dB}{\sqrt T\,\mathcal R}e_0\right].
\]

Its mark is \(1+\tau_d\). The corresponding \(y=(I-P_{-\sigma})Q-a_d j\) has mark \(\tau_d=dB/(\sqrt T\,\mathcal R)\) and is supported on \(\{0\}\cup S\). Injectivity gives \(y=\tau_d z_S\). While the complement stays nonnegative, the row \(v=Q-y\) and the contact \(y\) certify the minimizing defect \(b=\tau_d(z_S)_{\rm bulk}\). The replay encloses the first offset where an unmarked value of \(Q_C(d)\) reaches zero and verifies that every other unmarked complement value is still positive. Beyond that offset the same support is impossible because the solve on its complement is unique. The first orbit listed is the complement orbit that reaches zero.

| Sign | \(\mathcal R(0^+)\), rounded | First support boundary \(d\), rounded | Orbit representative |
| --- | ---: | ---: | ---: |
| Plus | 2.5384664367 | 0.0005652780 | 14 |
| Minus | 3.1010506784 | 0.0163731412 | 180 |

These intervals and energies concern a single prime. The prime-uniform bound on \(A_p(d_p)\) and the original first credited delayed tail remain open.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-endpoint-prefix-certificate.py
~~~
