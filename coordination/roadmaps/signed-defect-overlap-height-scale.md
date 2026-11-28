# Dip depth and spectral localization at small defect

The [physical overlap test](signed-defect-physical-overlap-dips.md) gives a mass bound independent of the fourth Fourier moment. It forces deep dips when the later defect is of order \(T^{-1/2}\) or smaller. In the remaining range, suppressing the dips imposes a stronger spatial spreading condition and requires positive contributions from a specific early Fourier mask. The deductions await independent review.

## A pointwise bound from the earlier defect

Keep the actual rows and notation of the physical overlap test. For fixed \(0<s<d<D\), let \(H=(u_d-j)_+\), \(L=\mu\mathbf1-q_s*u_d\), and \(C=u_s*u_d\), so that

\[
 L+m_s(C-\mathbf1)=(1+m_s x_s)(u_d-j).
\]

Put \(B_{s,d}=n^{-1/4}\sqrt{F(s)E_d}\). Assuming \(F(D)\le M\) on a subsequence, the [later-offset pairing](../../research/codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint) gives \(E_d\gg_{D,d}\sqrt T/F(D)\) and the same lower bound for \(E_s\) with a constant uniform over \(0<s\le d\). Pointwise Cauchy–Schwarz gives

\[
 m_s(C(i)-1)\le m_s\|u_s\|\|u_d\|
    =(1+o(1))B_{s,d}.
 \tag{1}
\]

The error is uniform over the indicated earlier offsets since the marks are bounded. In particular, \(B_{d,d}=m_dE_d=x_d-a_d\), the exact root gap. The clipped dip test from the preceding note consequently satisfies

\[
 \mathcal P_{s,d}
 \ge \sum_i H(i)\bigl(H(i)-(1+o(1))B_{s,d}\bigr)_+
 \ge E_d-O(1)-(1+o(1))B_{s,d}\|H\|_1 .                \tag{2}
\]

Indeed on \(H>0\), equation (1) bounds the amount by which \(L\) can fall below \(H\).

Fix any reference offset \(0<t\le d\). For \(s=\rho t\), with fixed \(0<\rho<1\), convexity of \(\sqrt F\) gives \(B_{s,d}\le\rho B_{t,d}\). Suppose that \(\mathcal P_{s,d}=o(E_d)\) on the same subsequence for every fixed \(0<s<d\). Then for every fixed \(t\),

\[
 \frac{B_{t,d}\|H\|_1}{E_d}\longrightarrow\infty,
 \qquad
 \frac{\|H\|_1^2}{\|H\|^2}\bigg/\frac{\sqrt n}{F(t)}
          \longrightarrow\infty.                     \tag{3}
\]

If the first ratio were bounded on a further subsequence, take a fixed sufficiently small \(\rho\) in (2). This would give \(\mathcal P_{\rho t,d}\ge E_d/2\) on that subsequence. The second limit is the squared first ratio up to a factor tending to one. Since \(\|H\|_1\le\sqrt n\), (3) implies \(E_d=o(\sqrt n F(t))\). Comparing with the later-offset lower bound gives

\[
 T F(t)F(D)\longrightarrow\infty
 \quad\text{for every fixed }0<t\le d.
 \tag{4}
\]

In particular \(\sqrt T F(D)\to\infty\) is necessary for suppressing all fixed earlier dips.

The same argument is local in height. For each fixed \(\epsilon>0\), use \(s=\rho t\) with \(\rho<\epsilon/4\) in (1). Every site with \(H\ge\epsilon B_{t,d}\) then has \(L\ge H/2\) and contributes at least \(H^2/2\) to \(\mathcal P_{s,d}\). Its set of such sites therefore carries \(o(E_d)\) under the suppression assumption. Since \(B_{t,d}^2=F(t)E_d/\sqrt n\), any set of \(O(\sqrt n/F(t))\) sites carries \(o(E_d)\). Bound its contribution below the height threshold by \(O(\epsilon^2 E_d)\) and then decrease \(\epsilon\) after the prime limit. This extends the \(O(\sqrt n)\) scale of the positive bounded-defect branch when \(F(t)\) tends to zero.

## Deep dips when the defect is at most \(O(T^{-1/2})\)

Suppose \(F(D)\sqrt T\le M\) along a prime subsequence. At each fixed \(0<d<D\), the pairing gives \(E_d\gg_{D,d,M} T\), and

\[
 \frac{B_{d,d}\sqrt n}{E_d}
     =\sqrt{\frac{\sqrt n F(d)}{E_d}}
     \ll_{D,d} \sqrt{T F(d)F(D)}\ll_{D,d,M}1.
\]

Take fixed \(0<\lambda<1/4\) and fixed \(\rho>0\) small enough that \((1+o(1)) B_{\rho d,d}\le \lambda E_d/(2\sqrt n)\). At \(s=\rho d\) all sites with \(H\ge\lambda E_d/\sqrt n\) then have \(L\ge H/2\). They carry at least \((1-\lambda-o(1))E_d\) of squared height, because \(\|H\|_1\le\sqrt n\).

The existing [prime Jacobi fourth-moment bound](signed-defect-complement-shift-rigidity.md#peak-counts-from-growing-jacobi-moments) improves the count. For \(M_d=\|u_d\|^2\), take \(k=2\) in its estimate (2). The set with \(u_d>B(M_d/\sqrt n)^{1/4}\), for a sufficiently large absolute \(B\), carries \(O(M_d^{1/2})\) squared height. To see this, use the restriction \(z\) to that set and \(\|z\|_1\le\|z\|^2/[B(M_d/\sqrt n)^{1/4}]\) to absorb the last term of the estimate. The root also costs only \(O(1)\). The remaining deep-dip sites have squared height at most \(O((E_d/\sqrt n)^{1/2})\) each and carry \(\gg E_d\) in total. This proves at least \(\gg n^{1/4}\sqrt{E_d}\), in particular \(\gg n^{5/12}\), unmarked sites with

\[
 (q_s*u_d)(i)\le\mu-\frac{\lambda E_d}{2\sqrt n}.
 \tag{5}
\]

Their guaranteed depth is at least of order \(T^{-1/2}\) in this range. The result uses one fixed earlier offset and applies at vanishing defect.

## Positive overlap on an early Fourier mask

Under the original bound \(F(D)\le M\), define

\[
 Z_s(\xi)=\sqrt n\,m_s\widehat u_s(\xi),\qquad
 S_s=\{\xi\in D_\sigma:Z_s(\xi)>1/4\}.
\]

In the suppression case above, \(\mathcal R_{s,d}\ge(1-o(1))E_d\) by the clipped comparison. Its [signed cubic upper bound](signed-defect-physical-overlap-dips.md#a-fourth-moment-obstruction-to-suppressing-the-dips) gives

\[
 \sum_{\xi\in D_\sigma} Z_s(\xi)|\widehat u_d(\xi)|^2
   \ge \mathcal R_{s,d}-2m_s\sqrt n .
\]

For \(s=\rho d\) the error is \(O_{D,d,M}(\rho E_d)\). On \(D_\sigma\setminus S_s\) the signed sum is at most \((E_d+O(1))/4\), even if some terms are negative. Thus for every sufficiently small fixed \(\rho>0\) and large primes on the subsequence,

\[
 \sum_{\xi\in S_s} Z_s(\xi)|\widehat u_d(\xi)|^2\ge E_d/2,
 \qquad
 |S_s|\le (16+o(1))\sqrt n F(s).
 \tag{6}
\]

The cardinal bound follows from Parseval and \(n m_s^2\|u_s\|^2=(1+o(1))\sqrt n F(s)\). Thus the overlap that can replace the dips must pass a signed, two-offset test on a positive multiplier mask. The mask identifies which earlier coefficients can account for the necessary overlap.

Prime-uniform bounds on the dip test and on (6), and the first credited tail, remain open.

## Finite replay

The [outward checker](../../research/paley-signed-defect-overlap-height-check.py) reuses the certified contact solver at \(p=997\) for both signs and offsets \(1/16,1/2\). The first lower bound in (2), evaluated with the exact norm cap in (1), accounts for more than \(80.6\%\) of the squared height on both signs. There are 74 and 85 unmarked sites with height above twice the exact cap, and all have certified dip at least half their height. The Fourier mask at threshold \(1/4\) is empty on these samples. A secondary threshold \(1/50\) exercises nonempty masks and gives 92 and 72 modes, respectively. The replay checks the low-multiplier bound and cardinal bound at both thresholds.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-overlap-height-check.py
~~~
