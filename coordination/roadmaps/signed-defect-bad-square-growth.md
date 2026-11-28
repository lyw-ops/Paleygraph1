# Iterated product growth for near-negative squared frequencies

The [orbit splitting](signed-defect-orbit-thinning.md) gives an exterior sample when the orbit diagonal is sufficiently large. Iterated product growth controls the possible loss of that diagonal from squared frequencies whose opposite coefficients approach \(-1\). Together with a uniform probability estimate for the split, this gives a subpower lower bound on the exterior negative sample of an overlap-carrying submask, including when its full energy grows arbitrarily slowly. The deductions await independent review.

## An energy cap from repeated products

Let \(\Phi=\widehat u_d\) be the characteristic function of the later contact probability and let \(\Psi\) be the characteristic function of any nonnegative opposite probability. Only positivity and opposite Fourier support are used in this section. Write \(K=\|\Psi\|_2^2\). For \(0\le\delta<1\), let \(C\subset D_\sigma\) be a nonempty set with \(\Psi(\xi^2)\le-1+\delta\) for each \(\xi\in C\). Put

\[
 E_C=\sum_{\xi\in C}|\Phi(\xi)|^2,\qquad
 A=\{\xi^2:\xi\in C\},\qquad U=A/A,\qquad H_j=U^j .
\]

Under the opposite probability row, each character from \(A\) is within \(\sqrt{2\delta}\) in second norm of the constant \(-1\). Thus each character in \(U\) is within \(2\sqrt{2\delta}\) of one. By telescoping products, every character in \(H_j\) is within \(2j\sqrt{2\delta}\) of one. If \(j\le(8\sqrt\delta)^{-1}\), every ratio in \(H_j/H_j\) has real characteristic value at least \(1-16j^2\delta\ge3/4\). Thus its nonidentity ratios are all in \(D_{-\sigma}\).

Use \(H_j\) as the unweighted reference set in the [product bound](signed-defect-multiple-frequency-references.md#product-growth-and-a-bound-for-repeated-translates). It gives \(|H_jC|\ge |H_j|E_C\). Squaring has fibers of size at most two and takes \(H_jC\) into \(H_{2j}A\). For any \(a_0\in A\), \(A\subset a_0 U\), so

\[
 |H_{2j+1}|\ge \tfrac12 |H_j|E_C
       \qquad\left(j\le(8\sqrt\delta)^{-1}\right).       \tag{1}
\]

Starting at \(H_1\), whose size is at least \(|A|\ge|C|/2\), iterate with indices \(j_i=2^{i+1}-1\). For an integer \(k\ge1\) and \(0\le\delta\le 2^{-2k-8}\), the final index \(j_k\) still satisfies the displayed cutoff. Since \(\Psi\) has real part at least \(1/2\) on \(H_{j_k}\), Parseval bounds its size by \(4K\). Consequently

\[
 \frac{|C|}{2}\left(\frac{E_C}{2}\right)^k\le 4K
        \qquad(0\le\delta\le 2^{-2k-8}).                \tag{2}
\]

At exact coefficient \(-1\) this holds for every \(k\) and yields \(E_C\le2\). For fixed \(\delta>0\), using only one growth step recovers a product restriction. The iterated bound gives an energy restriction once the near-negative cutoff decreases.

## A lower bound on the full orbit diagonal

Return to an actual even joint mask \(B\) with \(J(B)\gg E_d\), \(s/d=\rho\to0\), and \(\Lambda\to\infty\) on a bounded-defect subsequence. Take the exact opposite endpoint or a positive opposite row \(v\) of mark one and normalized mass \(a=r_\sigma+O(T^{-1/2})\), with \(q=v-e_0\ge0\) and \(\Psi=\widehat v/a\). Since \(m_s\sqrt n/E_d\ll\rho\) and \(|\Phi_s|\le1\), one has \(E_B\gg\rho^{-1}\to\infty\).

For sufficiently large primes define

\[
 k_B=\left\lceil\frac{\log(16(K+1))}{\log(E_B/4)}\right\rceil,
 \qquad \delta_B=2^{-2k_B-8}.
\]

If the part of \(B\) with \(\Psi(\xi^2)\le-1+\delta_B\) carried \(E_C\ge E_B/2\), then (2) would give a contradiction because \((E_B/4)^{k_B}\ge16(K+1)\). Hence at least half the energy is on orbits with \(1+\Psi(\xi^2)>\delta_B\), including any self-inverse orbit. The elementary bound \(K\le n\) implies

\[
 \log(1/\delta_B)
    =O\left(1+\frac{\log(K+1)}{\log E_B}\right)=o(\log n).
                                                               \tag{3}
\]

Since \(\delta_B\gg n^{-1/2}\), the [exact inverse-orbit diagonal](signed-defect-orbit-thinning.md#the-diagonal-contribution-of-each-inversion-orbit) then gives \(D_B\gg\delta_B E_B\). This applies to the full mask \(B\), without requiring the good-square subset to carry a prescribed fraction of \(J(B)\).

## A split with a subpower exterior sample

Give the inverse orbits independent signs as in the orbit splitting, put \(R=\sum_o\varepsilon_o w_o\), and write \(V_i=\sum_o w_o(i)^2\). The second and fourth moment bounds give \(\mathbb E|R(i)|\ge\sqrt{V_i/3}\) and \(\mathbb E|R(i)|^2=V_i\). For \(X=\langle q,|R|\rangle\) let \(Y=\sum_iq_i\sqrt{V_i}\). Cauchy–Schwarz over the random signs, separately for each pair of row indices, gives

\[
 \mathbb E X\ge Y/\sqrt3,\qquad
 \mathbb E X^2\le Y^2,\qquad
 Y\ge D_B/\sqrt{2E_B}.
\]

The last inequality uses \(V_i\le2E_B/n\). Thus \(X\ge Y/(2\sqrt3)\) has probability at least \(1/12\), uniformly even when \(D_B/E_B\) tends to zero. Each orbit contributes only \(O(\rho E_d)\) to \(J\), so both halves retain at least \(J(B)/4\) except with probability \(O(\rho)\), by the variance calculation from the orbit splitting. Choose a split with both properties and take a part \(B'\) with \(\langle q,|P_{B'}u_d|\rangle\ge X/2\). For \(y'=u_d-P_{B'}u_d\), exact opposite pairing bounds its signed sample by \(O(T^{-1/2})\) and gives

\[
 J(B')\ge J(B)/4,\qquad
 \langle q,y'_+\rangle,\ \langle q,y'_-\rangle
      \gg\delta_B\sqrt{E_B}.                              \tag{4}
\]

Indeed \(\langle q,u_d\rangle=a-x_d=O(T^{-1/2})\), and projection changes the mark by at most \(m_d E_B/\Lambda=O(T^{-1/2})\). These errors are negligible by (3). Thus the weighted exterior negative sample is at least \(n^{-o(1)}\sqrt{E_B}\) on a submask carrying a fixed fraction of the joint overlap. A polynomially decaying upper bound of any fixed positive exponent on all those sampled negative parts would exclude the joint-overlap obstruction.

If \(E_B\ge n^\gamma\) for a fixed \(\gamma>0\), then \(\delta_B\) has a positive lower bound depending on \(\gamma\), and (4) has the full \(\sqrt{E_B}\) scale. In that case the squared sample on \(P_{B'}u_d\) is \(\gg E_B\) by Cauchy–Schwarz, so the centered external ratio sum is negative of order \(E_{B'}\) by the earlier split. For smaller \(E_B\), (4) gives the signed first mass even when the error in the centered external ratio identity is larger than the squared-sample lower bound.

The uniform exterior upper bound and the physical dip estimate still need prime arithmetic. The first credited tail remains open.

## Finite checks

The [checker](../../research/paley-signed-defect-bad-square-growth-check.py) uses an exact model at \(p=113\) with the four odd powers of \(18\) as receiver frequencies. Their squares lie in the two negative phases of the opposite order-four subgroup. The first characteristic function equals \(1/4\) on the four receivers and one at the identity, so its inverse is nonnegative by the triangle bound. The opposite probability is uniform on a row coset with phase \(-1\) at \(18^2\). The reference layers at indices \(1,3,7,15,31\) each have size two, and the product and energy inequalities hold in exact arithmetic.

At \(p=997\) the checker takes six certified inverse orbits in each of the two contact signs at offsets \(1/16,1/2\) and enumerates all 64 signs in the refined sample estimate. The outward first moments divided by \(Y\) are about \(0.81929\) and \(0.81769\). The second moments divided by \(Y^2\) are about \(0.67354\) and \(0.67274\). All 64 sign choices exceed \(Y/(2\sqrt3)\) in both finite cases.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-bad-square-growth-check.py
~~~
