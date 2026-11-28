# Physical overlap and dips at the earlier offset

The earlier actual positive row from the [fixed-receiver test](signed-defect-two-offset-mixed-test.md) also gives a pointwise comparison. It keeps the signs of the convolution deviations and measures them on the later contact itself. The deductions await independent review.

## Exact comparison on the later contact

Use the actual rows and normalizations from the fixed-receiver test. Work on the cyclic row index group with counting convolution. Fix \(0<s<d<D\), put \(j=\mathbf1/\sqrt n\), and define

\[
 h=u_d-j,\qquad H=h_+,qquad C=u_s*u_d,\qquad
 L=\mu\mathbf1-q_s*u_d,qquad
 \mu=\langle j,q_s\rangle .
\]

The ordinary mean of \(C\) is one and the ordinary mean of \(q_s*u_d\) is \(\mu\). The opposite exact sectors give \(v_s*u_d=a_s\mathbf1\). Substituting \(v_s=(1+m_sx_s)e_0+q_s-m_su_s\) and centering gives

\[
 L+m_s(C-\mathbf1)=(1+m_sx_s)h.                         \tag{1}
\]

In particular, a site of height \(H(i)>0\) either has a dip \(L(i)\ge H(i)/2\) in the positive-row convolution or it has excess contact overlap \(C(i)>1+H(i)/(2m_s)\). Both statements concern the same later contact sites. The overlap is nonnegative before centering, and \(\|H\|^2=E_d+O(1)\) since \(0\le h_-\le j\) and \(\|h\|^2=E_d+x_d^2-1\).

For a clipped version at all heights define

\[
 \mathcal P_{s,d}=\sum_i H(i)\min\{H(i),L(i)_+\},\qquad
 \mathcal R_{s,d}=\sum_i H(i)\min\{H(i),m_s(C(i)-1)_+\}.
\]

Each belongs to \([0,\|H\|^2]\), and

\[
 \mathcal P_{s,d}+\mathcal R_{s,d}\ge\|H\|^2.             \tag{2}
\]

For \(H(i)>0\), equation (1) says the two unclipped, signed terms sum to at least \(H(i)\). The sum of their positive parts clipped at \(H(i)\) is still at least \(H(i)\). The same argument shows that the sites where \(L<H/2\) carry at most \(2\mathcal R_{s,d}\) of squared \(H\)-mass.

Fix \(s/d\in(0,1)\). By (2), an \(o(\sqrt T)\) upper bound for the sum of the two tests at every fixed \(d\) and both signs is equivalent to \(E_d=o(\sqrt T)\) at those offsets. The [later-offset pairing](../../research/codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint) then gives \(F(D)\to\infty\) for every fixed \(D>0\), by taking \(d=D/2\). Conversely, \(F(d)=\sqrt n(x_d-a_d)^2/E_d\) and \(x_d-a_d\le d/\sqrt T\) show that bilateral divergence forces the energy bound and hence the two clipped upper bounds.

## A fourth-moment obstruction to suppressing the dips

Write

\[
 Q_d=\left(\sum_{\xi\in D_\sigma}|\widehat u_d(\xi)|^4\right)^{1/2},
 \qquad
 A_d=\frac{n^{1/4}\sqrt{F(d)}}{E_d}Q_d.
\]

There is a one-sided estimate which uses the fourth moment only of the later row. In fact

\[
 \begin{aligned}
  \mathcal R_{s,d}
  &\le m_s\langle H,(C-\mathbf1)_+\rangle\\
  &\le m_s\langle h,C-\mathbf1\rangle+2m_s\sqrt n\\
  &\le n^{1/4}\sqrt{F(s)}\sqrt{1+x_s^2/E_s}\,Q_d
          +2m_s\sqrt n.
 \end{aligned}                                           \tag{3}
\]

For the second line use \((C-\mathbf1)_-\le\mathbf1\), \(h_-\le j\), \(\sum_i C(i)=n\), and \(\|H\|_1\le\sqrt n\). For the third line the scalar in the second line is exactly

\[
 \langle h,C-\mathbf1\rangle
   =\sqrt n\sum_{\xi\in D_\sigma}
       \widehat u_s(\xi)|\widehat u_d(\xi)|^2.
\]

Apply Cauchy–Schwarz, the unitary norm bound \(\|\widehat u_s\|^2=E_s+x_s^2\), and \(F(s)=\sqrt n m_s^2E_s\).

On a subsequence with \(F(D)\le M\), the later-offset pairing gives \(E_s,E_d\gg_{D,d,M}\sqrt T\) uniformly for \(0<s\le d\). For \(s=\rho d\) with fixed \(0<\rho<1\), use \(\sqrt{F(s)}\le\rho\sqrt{F(d)}\) in (3). In particular \(m_s\sqrt n/E_d=n^{1/4}\sqrt{F(s)}/(\sqrt{E_s}E_d)\ll_{D,d,M}\rho\). Consequently

\[
 \mathcal R_{s,d}\ll_{D,d,M}\rho(1+A_d)E_d,
 \qquad
 \mathcal P_{s,d}\ge E_d-O(1)-O_{D,d,M}(\rho(1+A_d)E_d).     \tag{4}
\]

This holds also when \(F(d)\) vanishes along the subsequence. Whenever \(A_d\) stays bounded, one sufficiently small fixed \(\rho\) forces the clipped downward dips to account for a positive fraction of the later energy. Conversely, on any bounded-\(F(D)\) subsequence on which \(\mathcal P_{\rho d,d}=o(E_d)\) for every fixed \(\rho\), equation (4) implies \(A_d\to\infty\). Indeed a subsequence of bounded \(A_d\) would give a fixed \(\rho\) violating that assumption. In the positive bounded-defect regime \(F(d)\asymp1\), this necessary condition reads

\[
 n^{1/6}\sum_{\xi\in D_\sigma}|\widehat u_d(\xi)|^4\longrightarrow\infty.
\]

There is a second restriction independent of the fourth moment. Put \(B_d=n^{-1/4}\sqrt{F(d)E_d}\). Pointwise Cauchy–Schwarz and convexity give, uniformly over the row index,

\[
 m_s(C(i)-1)\le m_s\|u_s\|\|u_d\|
              \le (1+o(1))\rho B_d .
\]

Here the relative error comes from the bounded marks and the lower bounds for \(E_s,E_d\). By (1) every site with \(H(i)\ge4\rho B_d\) has \(L(i)\ge H(i)/2\) for large primes, so its squared height is at most twice its contribution to \(\mathcal P_{s,d}\). If \(\mathcal P_{\rho d,d}=o(E_d)\) for every fixed \(\rho\), then the sites with \(H\ge\epsilon B_d\) carry \(o(E_d)\) for every fixed \(\epsilon>0\). At positive bounded defect, \(B_d\asymp T^{-1/2}\). In this case any set of \(O(T^{3/2})\) sites carries \(o(E_d)\) of squared \(H\)-mass. Split the set at height \(\epsilon T^{-1/2}\) and let \(\epsilon\) decrease after taking the prime limit. Thus suppressing the dips at every early offset requires both a large Fourier fourth moment and this spatial spreading.

There is also a quantitative site count in this regime when \(A_d\) stays bounded. Choose fixed \(\rho\) so small that \(\mathcal R_{s,d}\le E_d/16\). By the [physical height bounds](signed-defect-contact-transport.md#near-unit-transport-with-the-proportional-weights), for sufficiently small fixed \(\lambda>0\) and sufficiently large fixed \(B\), the unmarked band \(\lambda/T\le f_d\le BT^{-1/4}\) carries at least \(3E_d/4\) of squared \(f_d\)-mass for large primes. Replacing \(f_d\) by \(H\) on the band costs \(O(\sqrt{E_d})\) in squared mass, by \(\|j\|=1\). Discard sites with \(L<H/2\) at a further cost at most \(E_d/8\). The remaining sites carry \(\gg E_d\) of squared \(H\)-mass and each has \(H^2\le B^2 T^{-1/2}\). There are therefore \(\gg T\) unmarked sites with

\[
 (q_s*u_d)(i)\le\mu-\frac{\lambda}{4T}.
\]

This is a necessary pattern for bounded defect with bounded \(A_d\). A prime-uniform exclusion of that pattern, control of the branch with large \(A_d\), and the original first credited tail remain open.

## Finite verification

The [checker](../../research/paley-signed-defect-physical-overlap-check.py) uses the certified contact solver and saved endpoint enclosures at \(p=997\) and offsets \(1/16,1/2\) on both signs. It computes both convolutions directly in the row index group and checks (1) and the scalar Fourier identity in (3), with maximum normalized residual below \(6.1\cdot10^{-9}\). The clipped dip fractions lie between \(0.9823\) and \(0.9831\), while the clipped overlap fractions lie between \(0.0246\) and \(0.0256\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-physical-overlap-check.py
~~~
