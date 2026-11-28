# Spread of the negative exterior sample at an endpoint

The [iterated orbit argument](signed-defect-bad-square-growth.md) forces a large exterior negative sample on an overlap-carrying submask. An endpoint second-moment bound also forces the negative sample to occupy many coordinates when the joint mask has subpolynomial energy. The deductions await independent review.

## A deterministic comparison for an orbit split

Use a positive exact opposite endpoint \(v_0=e_0+q\) with normalized mass \(r=r_\sigma\), and let \(u=u_d\). Work on the row group and write \(q(S)=\sum_{i\in S}q_i\), \(Q=\sum_iq_i\). For an even high Fourier mask \(B\) let \(w=P_Bu\) and \(y_B=u-w\). Split it into even parts \(B_+,B_-\) and put \(R=P_{B_+}u-P_{B_-}u\), so \(P_{B_+}u=(w+R)/2\). Define

\[
 L_B=\sqrt n\langle q,w^2\rangle,\quad
 L_R=\sqrt n\langle q,R^2\rangle,\quad
 Z=\langle q,R_+\rangle-\langle q,u+y_B\rangle
   =\langle q,R_+\rangle-2\langle q,u\rangle-w(0).
\]

If \(Z>0\), put \(h=Z/(16Q)\). At least one of \(S=B,B_+\) satisfies

\[
 q\bigl(\{(u-P_Su)_->h\}\bigr)
   \ge \frac{Z^2\sqrt n}{8\max\{L_B,L_R\}}.             \tag{1}
\]

To prove this, first take \(\langle q,(y_B)_-\rangle\ge Z/2\). Since \((y_B)_-\le\max(w,0)\), its squared sample is at most \(L_B/\sqrt n\). The contribution from heights at most \(h\) is at most \(Z/16\). Cauchy–Schwarz on the remaining part then gives (1) for \(B\).

Otherwise \(\langle q,(y_B)_-\rangle<Z/2\). The nonnegative vector \(V=(R_+-(u+y_B)_+)_+\) has \(\langle q,V\rangle\ge Z-\langle q,(u+y_B)_-\rangle\ge Z/2\), since \(u\ge0\). It obeys \(V\le R_+\) and \(V\le2(u-P_{B_+}u)_-\), using \(2(u-P_{B_+}u)=u+y_B-R\) wherever \(V>0\). On \(V\le2h\) the contribution is at most \(Z/8\), and \(\langle q,V^2\rangle\le L_R/\sqrt n\). Cauchy–Schwarz now gives (1) for \(B_+\).

## A split that retains the joint overlap

Work on a bounded-defect subsequence with \(F(D)\le M\), \(0<d<D\) fixed. Suppose \(B\) is a [joint mask](signed-defect-joint-overlap-mask.md) with \(J(B)\gg E_d\), \(s/d=\rho\to0\), and later cutoff \(\Lambda\to\infty\). Write \(E_B=\|P_Bu_d\|^2\). With \(D_B\) the sum of the individual inverse-orbit diagonals, put

\[
 \kappa=\min(1,D_B/E_B).
\]

By the [iterated growth bound](signed-defect-bad-square-growth.md#a-lower-bound-on-the-full-orbit-diagonal), \(\kappa\ge n^{-o(1)}\). Under independent inverse-orbit signs, the refined absolute-sample estimate gives \(\langle q,|R|\rangle\gg\kappa\sqrt{E_B}\) with fixed positive probability. Also \(\mathbb E L_R=D_B=O(E_B)\), since the sum of the squared orbit polynomials is pointwise at most \(2E_B/n\). Markov's inequality with a sufficiently large constant yields \(L_R=O(E_B)\) on a split satisfying the absolute-sample bound and the two overlap bounds \(J(B_\pm)\ge J(B)/4\). Here the overlap bounds fail with probability \(O(\rho)\), as in the same orbit argument.

The signed sample \(\langle q,R\rangle=-R(0)\) is \(O(T^{-1/2})\), because \(|R(0)|\le m_dE_B/\Lambda\). The same bound holds for \(|w(0)|\) and \(\langle q,u\rangle\). Thus \(Z\gg\kappa\sqrt{E_B}\). Applying (1) and decreasing its height threshold if necessary gives a submask \(S\subseteq B\) with

\[
 \begin{aligned}
 J(S)&\ge J(B)/4,\
 q\left(\left\{(u-P_Su)_-\ge c\kappa\sqrt{E_B/n}\right\}\right)
   &\ge c\frac{\kappa^2}{1+L_B/E_B}\sqrt n .
 \end{aligned}                                               \tag{2}
\]

All constants can be chosen uniformly along the bounded-defect subsequence. This is a bound on the distribution of the actual negative sample, with its height specified.

## The subpolynomial-energy case

Suppose in addition that the incoming joint mask has energy \(n^{o(1)}\). Remove the modes with early amplitude below \(\beta=J(B)/(2m_s\sqrt n E_B)\), which leaves at least half the overlap. Here \(0<\beta\le1/2\) and \(\beta\gg1/(\rho E_B)\ge n^{-o(1)}\). Use the remaining mask as the input to (2). Its energy is still at least a constant times \(1/\rho\), and the [endpoint Gram contraction](signed-defect-internal-external-ratios.md#locating-the-marked-term-at-the-exact-endpoint) gives \(L_B/E_B\ll\beta^{-2}\le n^{o(1)}\) for this input. Thus there is a submask carrying a fixed fraction of the original overlap such that its signed exterior row is negative by at least \(n^{-1/2-o(1)}\) on a set of endpoint mass at least \(n^{1/2-o(1)}\).

Since \(q_i\le1\) at an exact endpoint, this also means at least \(n^{1/2-o(1)}\) negative sites in the actual positive complement. More generally a set of \(q\)-mass \(A\) contains at least \(A^2/\|q\|_2^2\) sites by Cauchy–Schwarz. In particular an endpoint with \(\|q\|_2^2=O(\sqrt T)\) requires at least \(n^{5/6-o(1)}\) such sites in this small-mask regime.

For any fixed \(\eta>0\), an upper bound \(O(n^{1/2-\eta})\) on the endpoint mass of the negative exterior level set at height \(n^{-1/2-\eta}\), uniformly over the contributing submasks, would exclude this regime.

The remaining prime estimates concern the actual exterior negative set and the physical dip alternative. The uniform first credited tail remains open.

## Finite replay

The [checker](../../research/paley-signed-defect-exterior-spread-check.py) uses the two exact endpoints at \(p=997\), offsets \(1/16,1/2\), and the secondary joint thresholds \((1/50,1/5)\). It proposes an inversion-orbit split in floating point and certifies (1) with interval arithmetic. The selected submasks retain approximately \(43.58\%\) and \(32.41\%\) of the original overlap. Their certified negative level sets above the respective heights \(0.00054957\) and \(0.00060642\) contain 84 and 92 endpoint sites with total positive-complement masses above \(8.2658\) and \(9.2221\). The deterministic lower bounds from (1) are approximately \(0.06128\) and \(0.09685\) in these finite cases.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-exterior-spread-check.py
~~~
