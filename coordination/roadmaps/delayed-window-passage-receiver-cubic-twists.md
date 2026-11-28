# Twisted cubic cancellation for the actual receiver probe

The signed cube of the short-block Jacobi transport has a square-root bound at every Fourier mode. Its original same-position pairing with the signed source law is still large. Averaging that pairing against another actual source or block mean gives a subcritical upper bound throughout the physical group in the small-first-norm range. The deductions await independent review.

## Twisted moments of the complete Jacobi columns

Use \(p\equiv1\bmod4\) prime, \(Q=(\mathbf F_p^\times)^2\), \(X=\widehat Q\), \(n=|Q|\), and Fourier convention \(\mathcal F u(z)=\sum_{x\in X}u(x)\overline{x(z)}\) for \(z\in Q\). Put \(k_a(x)=\sqrt n K_{x,a}\). For every fixed degree \(d\) and centers \(a_1,\ldots,a_d\in X\), including repetitions, one has
\[
 \left|\frac1n\sum_{x\in X}\overline{x(z)}\prod_{j=1}^d k_{a_j}(x)\right|
 \ll_d p^{-1/2}\quad (z\ne 1).
 \tag{1}
\]
For odd \(d\) the same estimate holds at \(z=1\). For even \(d\) the identity-mode main term is the [independent-angle moment](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts).

To prove (1), let \(\chi\) be the quadratic character and write \(\gamma(\lambda)=G(\lambda)/\sqrt p\) for the normalized Gauss sum with additive character \(\psi=e_p\). Lift \(x\) to \(\lambda\) and each center \(a\) to \(\tilde a\) on \(\mathbf F_p^\times\). The two lifts of \(x-a\) give
\[
 k_a(x)=\frac{G(\chi)}{\sqrt n}\operatorname{Re}\!\left[
    \gamma(\lambda\overline{\tilde a})
    \overline{\gamma(\lambda\chi\overline{\tilde a})}\right].      \tag{2}
\]
This is the Gauss quotient formula on nontrivial arguments. If one of the two lifted arguments is trivial, both Jacobi sums in the two-lift average equal \(-1\), and (2) still gives the exact column value. The weight \(\overline{\lambda(z)}\) is invariant under the quadratic twist for \(z\in Q\), so the average can be taken over all \(p-1\) lifts.

Expand the real parts. Each monomial has two equally long lists of fixed character parameters, for the Gauss sums and for their conjugates, respectively. Cancel their multiset intersection. The cancellation changes the normalized average by \(O_d(p^{-1})\), since a common pair has squared modulus one except when its argument is trivial. Distinct centers have disjoint pairs of lifts. Thus when \(d\) is odd the two reduced lists cannot both be empty. If they are empty, the entire reduced average is \(\mathbf1_{z=1}\). Otherwise the reduced lists \(A_1,\dots,A_m\) and \(B_1,\dots,B_m\) are disjoint, with \(1\le m\le d\). Opening the Gauss sums and averaging \(\lambda\) gives exactly
\[
 p^{-m}\!!\sum_{\substack{u_i,v_i\in\mathbf F_p^\times\\
                            \prod_i u_i=z\prod_i v_i}}
   \psi\left(\sum_i u_i-\sum_i v_i\right)
                 \prod_i A_i(u_i)\overline{B_i(v_i)} .             \tag{3}
\]
At \(z\ne1\) this is \(p^{-1/2}\) times a normalized hypergeometric trace, up to a sign. The disjoint-parameter sheaf has rank \(m\) and weight zero after normalization, so the term has magnitude at most \(m/\sqrt p\). At \(z=1\) the character average of the reduced nontrivial monomial is bounded by the ordinary Gauss moment theorem. These are [Katz, Theorems 8.4.2 and 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). The hypergeometric normalization and the disjointness condition are also stated in [Fouvry, Kowalski and Michel, §3.4](https://people.math.ethz.ch/~kowalski/sums-of-products.pdf). The prefactor in (2) is bounded absolutely. This proves (1), with the indicated identity-mode exception. The fully canceled monomials at that mode are precisely those surviving in the independent-angle model.

## Uniform cancellation after averaging against the actual sources

Return to the [actual signed source law](delayed-window-passage-receiver-source-correlations.md#a-common-majorant-for-the-signed-contributions) at critical energy. Retain its positive-floor orbit, same inverse probe \(g\), \(h=Kg\), time lag \(H\), mass parameter \(\|f\|_1=\beta T\), and normalized favorable source laws \(\nu_t\). These laws use the full original credit in selecting \(f\). Expanding the cube and applying (1) at degree three gives the uniform bound
\[
 \boxed{\qquad \sup_{z\in Q}|\mathcal F(h^3)(z)|
       \ll n^{-1/2}p^{-1/2}\|g\|_1^3\ll\beta^3.\qquad}            \tag{4}
\]
The earlier square bound did not give this signed estimate. Define \(\zeta_t=\operatorname{sgn}(h)\nu_t\), with sign zero at zero, and \(C_t=h^3*\check\zeta_t\), using counting convolution and \(\check u(x)=u(-x)\). No additional sign cut is needed. The original same-position test has
\[
 C_t(0)=\sum_x|h(x)|^3\nu_t(x)\gg T^{-3},                         \tag{5}
\]
since every retained output has \(|h|\ge c/T\). Also \(\|\zeta_t\|=\|\nu_t\|\ll\beta^2 T^{-3/4}\), by the height bound and total mass of the law. Fourier inversion and Cauchy–Schwarz give for every counting row \(b\), including signed rows,
\[
 \|C_t*b\|_\infty\ll\beta^3\|\nu_t\|\|b\|.                       \tag{6}
\]
In particular \(b=\nu_{t'}\) or \(\check\nu_{t'}\) gives the upper bound \(O(\beta^7 T^{-3/2})\) simultaneously for all translations and all pairs of retained times. This is \(o(T^{-3})\) if \(\beta=o(T^{-3/14})\). Alternatively take \(b\) to be either of the two actual positive or negative block means divided by its first norm, or its reflection. Their first norms are \(\asymp\sqrt n\) by the short-block mass upper bound and the pointwise lower bound from the root product and the sector identities. Their second norms are \(O(T^{1/4})\). Thus (6) gives \(O(\beta^5 T^{-2})\), which is \(o(T^{-3})\) if \(\beta=o(T^{-1/5})\). At \(\beta\asymp T^{-1/4}\) both estimates are \(O(T^{-13/4})\). These estimates quantify which averaging operations lose the signal in (5).

There is also a normalized comparison of the two signs of the cubic transport. On one retained \(M_t\), comparability with \(Y_t\) and the actual signed score imply \(\sum_{x\in M_t}|h(x)|^2\gg T^{1/2}\), and therefore \(\sum_x|h(x)|^3\gg T^{-1/2}\). If \(\beta=o(T^{-1/6})\), (4) at the identity forces both \(m_\pm=\|h_\pm^3\|_1\gg T^{-1/2}\) and \(|m_+-m_-|=O(\beta^3)\). For the probabilities \(\rho_\pm=h_\pm^3/m_\pm\), it follows that
\[
 \sup_z|\mathcal F(\rho_+-\rho_-)(z)|\ll\beta^3 T^{1/2}.            \tag{7}
\]
In the range \(\beta=O(T^{-3/16})\) the [two-source correlation bound](delayed-window-passage-receiver-source-correlations.md#correlation-across-actual-times) gives \(\|\nu_t*\check\nu_{t'}\|\ll n^{-1/2}\). Applying Plancherel to (7) then yields
\[
 \| (\rho_+-\rho_-)*\nu_t*\check\nu_{t'}\|_1
   \ll\beta^3 T^{1/2}=O(T^{-1/16}).                              \tag{8}
\]
The sum version with \(\nu_{t'}\) also holds. In the narrower range \(\beta\asymp T^{-1/4}\), each sign has \(\gg T^{5/2}\) outputs with height between \(c_0/T\) and \(C_0/T\), for suitable fixed constants. Indeed the cubic mass at heights below \(c_0/T\) is at most \((c_0/T)\|h\|^2=O(c_0 T^{-1/2})\). The [four-shift bound](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) gives \(\|h\|_4^4=O(T^{-3/2})\) in this range. The cubic mass above \(C_0/T\) is at most \((T/C_0)\|h\|_4^4=O(T^{-1/2}/C_0)\). Both ends cost arbitrarily small fractions of the lower bound for \(m_\pm\). Each kept point carries at most \((C_0/T)^3\) cubic mass, giving the stated count for either sign. The favorable law \(\nu_t\) continues to depend on the sign of the actual displacement at the original position. A bound for the same-position pairing using the actual orbit, as well as the original first credited tail, remains open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-cubic-twists-check.py) replays (2) and compares (3) with direct averages of the reduced Gauss monomials for repeated and distinct columns at \(p=29,97,997\). It also verifies the deleted exceptional-lift contribution against its theoretical envelope. The largest column discrepancy was below \(1.3\times10^{-14}\) and the largest Mellin identity discrepancy was below \(3.8\times10^{-16}\). Two actual-orbit settings at \(p=997,12553,100049,1000033\) verify the Fourier envelope and the spatial averaging identity using two consecutive aligned starts. At \(p=1000033\) the default all-shift upper after averaging against the second source law was about \(0.000316\) of the original local score. With the actual negative mean as the weight it was about \(0.00165\). These are floating-point checks with finite positive-height cuts, on samples selected without assuming the hypothetical asymptotic critical margin.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-cubic-twists-check.py --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-cubic-twists-check.py --primes 997 12553 100049 1000033 \
  --height-factor .04 --block 2 --credit-cap 1
~~~
