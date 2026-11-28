# Support exits forced by a small rooted inverse

Comparing a rooted contact response to the actual opposite minimizer at a later offset gives a signed lower bound on coordinates that have left the defect support. This comparison also applies when the later defect tends to zero. The deductions await independent review.

## Testing the rooted extension against a later offset

Keep the notation of the [complementary support inverse](signed-defect-contact-resolvent.md#decomposition-on-the-actual-contact-support) for one sign \(\sigma\). At the earlier offset \(d\) write \(a=a_d=r_\sigma-d/\sqrt T\), \(S=S_d\), \(x=x_d\), \(m=m_d\), and put

\[
 z=e_0+z_S,\qquad z_S=-L^{\mathsf T}G^+e_0,\qquad
 B_0=\langle j,z\rangle,\qquad {\cal R}=\|z_S\|^2 .
\]

The bulk row is zero off \(S\). This is the minimum-energy extension in \(U_\sigma\) of the marked column with all other complement coordinates fixed at zero. In particular \(B_0\in[1/x,1/a]\) by the actual contact equations.

Let \(e>d\) denote a later offset, and use its own pinned opposite minimizer \(v_e=e_0+q_e-b_e\) with mean \(a_e\). The complementary affine pairing gives the identity

\[
 \boxed{\quad 1-a_e B_0=\langle z_S,b_e\rangle-\langle z_S,q_e\rangle
              \ \ge\ \frac{e-d}{a\sqrt T}.\quad}                  \tag{1}
\]

The inequality uses \(a_e>0\). Since \(q_e,b_e\ge0\), (1) gives

\[
 \frac{e-d}{a\sqrt T}
 \ \le\ \sqrt{\cal R}\,\|b_e\|
 +\sum_{i\in S_d\setminus S_e}(z_S(i))_-\,q_e(i).                \tag{2}
\]

The second term is a positive part of the opposite row on coordinates with \(b_d>0\) and \(b_e=0\). If the supports are nested at this pair of offsets, or if \(z_S\) is nonnegative, (2) gives the quantitative lower bound

\[
 {\cal R}\ \ge\ \frac{(e-d)^2\sqrt n}{a^2 T F(e)}.               \tag{3}
\]

More generally, whenever \({\cal R}F(e)=o(\sqrt T)\) for fixed separated offsets, a signed-negative part of the rooted extension must meet the positive part of \(v_e\) on the exited sites with weight \(\gg T^{-1/2}\). This conclusion includes bounded \(F(e)\) with \({\cal R}=o(\sqrt T)\) and vanishing \(F(e)\) with \({\cal R}=O(\sqrt T)\).

The [two-offset slack identity](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) also gives

\[
 \sum_{i\in S_d}f_d(i)q_e(i)
 \le \left(\frac{m_e}{m_d}-1\right)\frac{e-d}{\sqrt T}.
 \tag{4}
\]

For any \(\lambda\ge0\), the part of the overlap in (2) on \((z_S)_-\le\lambda f_d\) is at most \(\lambda\) times (4). Thus in the small-product regime of (2) the overlap remains of order \(T^{-1/2}\) after deleting those sites whenever \(\lambda(m_e/m_d-1)\) is sufficiently small. This restriction uses the actual contact at both offsets.

There is a feasible-row version. If \((z_S)_-\le\xi f_d\), then \(w=(z+\xi u_d)/(B_0+\xi)\) belongs to \(\mathcal C_\sigma\), and \(w_0\ge a\). Pairing this \(w\) with \(v_e\) and bounding its bulk norm gives

\[
 F(e)\ \ge\
 \frac{(e-d)^2\sqrt n\,(B_0+\xi)^2}
 {T(\sqrt{\cal R}+\xi\sqrt{E_d})^2}.                             \tag{5}
\]

Thus even a signed rooted extension can exclude bounded later defect if it has a sufficiently cheap relative positivity repair.

## Direction of the defect on an interval with fixed support

On an interval of offsets with the same exact bulk support \(S\), keep \(z_S,B_0,{\cal R}\) fixed and put \(h=\Pi_{\ker A}j_S\) for this support. The contact formula in the [rooted inverse calculation](signed-defect-contact-resolvent.md#the-simultaneous-equation-for-the-opposite-positive-part) gives

\[
 b_d=\frac{1-a_dB_0}{\mathcal R}\,z_S-a_d h .
 \tag{6}
\]

Here \({\cal R}>0\) since \(P_{00}>0\) and the rooted measure has no kernel atom. Differentiating within the fixed support interval yields

\[
 \frac{d}{dd}b_d(i)=\frac{z_S(i)/{\cal R}-b_d(i)}{a_d\sqrt T}.
 \tag{7}
\]

In particular each active coordinate with \(z_S(i)\le0\) strictly decreases while this support persists. For \(z_S(i)<0\), the extrapolated exit is at offset distance \(a_d\sqrt T\,b_d(i)/(b_d(i)+|z_S(i)|/{\cal R})\).

## Curvature across all support intervals

For each finite field, a support can occur only on an interval of offsets. To see this, take two fixed-mean minimizers with the same \(S\) and interpolate the pinned rows and their nonnegative contact rows \(m_du_d\) linearly. On \(S\) the interpolated pinned row stays negative with magnitude equal to the interpolated contact's bulk, and off \(S\) the pinned bulk stays nonnegative. For any competitor at the interpolated mean, its difference from the interpolated pinned row pairs to zero with the interpolated contact. Its mark difference is zero, so Cauchy–Schwarz against the contact bulk proves that the interpolated defect is minimizing. This retains the same \(S\) by uniqueness of the negative part. There are finitely many supports, so apart from finitely many offset boundaries one can differentiate (6).

The rooted and kernel rows in (6) are orthogonal, with squared norms \({\cal R}\) and \({\cal H}\). Consequently, on each support interval one has

\[
 \begin{aligned}
 F(d)&=\sqrt n\left[\frac{(1-a_dB_0)^2}{\mathcal R}+a_d^2{\cal H}\right],\\
 F''(d)&=\frac{2\sqrt n}{T}\left(\frac{B_0^2}{\mathcal R}+{\cal H}\right),\\
 \big(\sqrt F\big)''(d)&=\frac{n\,{\cal H}}{T{\cal R}\,F(d)^{3/2}} .
 \end{aligned}                                                   \tag{8}
\]

The last formula follows by differentiating the Euclidean norm of the two affine components in the first line. It detects the homogeneous mass term on that interval.

Fix \(0<d_1<d_2<D\), all at positive means for large \(p\). Convexity and monotonicity of \(F\) bound the integral of its ordinary second derivative over this interval by \(F(D)/(D-d_2)\). Any slope jumps at boundaries are nonnegative and leave this bound valid. Since \(B_0\ge1/x_d\gg1\), (8) gives

\[
 \boxed{\quad
 \int_{d_1}^{d_2}\frac{\sqrt T}{{\cal R}(d)}\,dd
           \ll \frac{F(D)}{D-d_2}.
 \quad}                                                          \tag{9}
\]

In particular the length of the set on which \({\cal R}(d)\le\eta\sqrt T\) is \(O(\eta F(D)/(D-d_2))\). If \(F(D)\to0\), then \({\cal R}(d)/\sqrt T\) diverges in measure on any fixed such interval. Conversely, a prime estimate giving \({\cal R}(d)/\sqrt T\to0\) in measure on an interior interval of fixed positive length along each putative bounded-defect subsequence would suffice to prove \(F(D)\to\infty\). This averaged test needs a rooted upper bound without a separate upper bound for \({\cal H}\).

The all-prime rooted estimate and the original first delayed tail remain open.

## Outward support certificates at \(p=997\)

The [checker](../../research/paley-signed-defect-support-exit-certificate.py) uses a numerical solver only to propose \(S\). Given that support, it computes the exact Paley projection by Arb Fourier evaluation and encloses the two solves \(G^{-1}e_0,G^{-1}j_C\). The input \(a\) ranges over the entire enclosure from both certified theta endpoints at the stated offset. Put \(\tau_0=(1-aB_0)/{\cal R}\) and choose \(Q_C=G^{-1}(a j_C+\tau_0 e_0)\). The certificate checks \(\tau_0>0\), positivity of \(Q_C\) off the mark, and strict positivity of \(b_S=-L^{\mathsf T}Q_C-a j_S\). The formula gives \(Q_C(0)=1+\tau_0\) exactly.

Extend \(Q_C\) by zero and put \(y=(I-P)Q_C-a j\), \(v=Q_C-y\). Then \(y=\tau_0 e_0+b_S\) belongs to \(U_\sigma\), and \(v\in U_{-\sigma}\) has mean \(a\), mark one and negative part \(b_S\). For any rival \(\tilde v\) at the same mean and mark, pairing its difference with \(y\) gives \(\langle b_S,(\tilde v)_-\rangle\ge\|b_S\|^2\). Thus this certifies the minimizing defect, including the selected support, by Cauchy–Schwarz.

From \(d=3/4\) to \(d=1\), the plus sign has four certified exits at indices \(72,230,268,426\), and the minus sign has two at \(21,477\), in the generator indexing of the existing Paley sign routine. All six have strict negative earlier \(z_S\) and positive later \(q_e\). The sums of their products \((z_S)_-q_e\) exceed \(1.95\times10^{-4}\) and \(7.15\times10^{-5}\), respectively. These finite certificates refute nested support for these two contacts at the actual endpoint offsets.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-support-exit-certificate.py
~~~
