# Physical diagonals in the short-block receiver contrast

The fixed short-block contrast can retain a nonnegative inverse probe and a sharper source height depending on its first norm. Positive-sector interpolation then gives a bounded-height representative for the two-pass arithmetic sum. A complete character sum controls each physical diagonal of its centered matrix, and an exact squared-sum identity describes the limitation of that control. The deductions await independent review.

## A nonnegative inverse probe and a sharper source band

Use the [short-block exterior contrast](delayed-window-passage-receiver-short-block-resolvent.md) at critical energy, with the fixed actual receiver \(f\le B_\eta\), \(R=T^{1/4}\), and \(\|f\|_1=\beta T\). Impose \(c_1T^{-1/2}\le f_i\le C_1/R\) on its support before the fixed refinement, by the original receiver cuts. Refine by both cardinality and first norm, with each piece having size at most \(c\sqrt n\) and first norm at most \(\beta_0T\) for fixed small \(c,\beta_0>0\). A bounded number of pieces suffices, so one has the signed growth of order \(R^2\). Use that piece for the short-block construction. It has \(\|f\|\asymp R\) and \(T^{-1/4}\ll\beta\le\beta_0\).

For its support \(G\) the inverse probe \(g=(I_G+K_{G,G})^{-1}f_G\), extended by zero, satisfies \(\|g\|_1\ll\beta T\) and \(\|g\|\ll R\). Pointwise on \(G\), \(|g-f|=|K_{G,G}g|\ll\beta T/\sqrt n\). Thus \(f/2\le g\le3f/2\) for fixed sufficiently small \(\beta_0\), and \(\|g\|_\infty=O(R^{-1})\). Write \(h=Kg\). The [prime fourth-moment bound](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) gives \(\|h\|_4\ll\beta T^{-1/8}\), using the lower bound on \(\beta\). Consequently the norm on \(|h|>B\beta^2T^{-1/2}\) is \(O(R/B)\). These sites cost an arbitrarily small fixed fraction of the signed test for fixed large \(B\).

For each retained comparison put \(Y=V_{t+H}-V_t\) and \(V_* =\max(V_t,V_{t+H})\). On its actual mask from the short-block test, discard \(hY\ge0\), which can only help \(-\langle h,MY\rangle\). Discard \(|h|<c_2/T\) at cost \(O(c_2 R^2)\) using the normalized first mass of the two rows. The sites \(|h|\le\epsilon V_*\) or \(V_*\le\epsilon |h|\) cost \(O(\epsilon R^2)\) using the second norms of \(h,V_*\), and \(|Y|\le V_*\). The relative change cut on \(Y\) was already available. The resulting mask \(M\subset G^c\) satisfies
\[
 -\langle h,MY\rangle\gg R^2,\quad
 |h|\asymp |Y|\asymp V_*,\quad
 c_3/T\le |h|,|Y|,V_*\le C_3\beta^2T^{-1/2}\qquad\text{on }M.             \tag{1}
\]
In particular \(T^{3/2}/\beta^4\ll |M|\ll T^{5/2}\), by the signed lower bound and the squared norm of \(V_*\). Also \(\|MY\|_1\gg T/\beta^2\). The mask keeps the actual joint positive-height cuts at both endpoints and the block means. These restrictions hold on the same positive fraction of aligned starts as in the short-block comparison.

## Capping a representative of the full negative projection

At a retained start, \(Y_- = P_-Y\) differs from \(Y\) by \(O(1)\) in norm. This uses the selected mass bounds and the positive-sector velocity identity. Use the [positive-sector interpolation](delayed-window-passage-receiver-packet-gram.md#the-physical-coordinate-quadratic-form) on \(Y_-\), with holes containing \(G\), the mark, and sites above a sufficiently large fixed multiple of \(R n^{-1/4}\). It gives a real row \(S\) satisfying
\[
 P_-S=Y_-,\quad J_0S=0,\quad S|_G=0,\quad
 \|S\|=O(R),\quad \|S\|_\infty=O(T^{-1/2}).
\]
The norm and cardinality arguments for the interpolation use the full \(Y_-\). In particular the amplitude bound in (1) need only hold on \(M\). Put \(\rho=|M|/n\) and \(H_M=KMK-\rho(I-J_0)\). Since \(2Y_-=S-KS\), (1) gives
\[
 \langle g,(H_M-KM)S\rangle=-2\langle h,MY_-\rangle\gg R^2.             \tag{2}
\]
The centered mean vanishes because \(S|_G=0\) and \(J_0S=0\), and the diagonal gives zero. The [four-shift exceptional-entry estimate](delayed-window-passage-static-endpoints.md#a-four-shift-cutoff-on-each-static-matrix) bounds the sum of absolute off-diagonal entries of \(H_M\) above \(C\sqrt\rho\,p^{-1/4}\) by \(O(\sqrt\rho\,p^{1/4})\). Their score error is \(O(T^{-3/4}\sqrt\rho\,p^{1/4})=O(\sqrt\rho)\) with the two input caps. Keep \(KM\) in full. The retained combined coefficients are bounded by
\[
 b_M=C(\sqrt\rho\,p^{-1/4}+n^{-1/2})=O(T^{-1}).
\]
Any relation of maximal row degree \(o(1/(\beta b_M))\) is removable by bounding its absolute score by its degree times \(b_M\|g\|_1\|S\|_\infty\). Thus any \(o(T/\beta)\) given physical offsets are removable. The two height bounds also allow deletion of any \(o(T^{5/4}/b_M)\) ordered pairs, including \(o(T^{9/4})\) at the maximal coefficient scale. This test uses the complete actual negative projection via the capped representative.

## The complete multiplier on each physical offset

Write the physical group as \(\widehat Q\), where \(Q\) is the group of nonzero squares and \(n=|Q|\). Let \(k(x)=K_{x,0}\) and \(\kappa(z)=\chi(1-z)\) for \(z\in Q\). Use the unitary transform \(\widehat a(z)=n^{-1/2}\sum_x a(x)\overline{x(z)}\). Since the real kernel is even, the function \(H_M(x,x+d)\) is the convolution of \(\mathbf1_M-\rho\) with \(k(x)k(x+d)\). Its multiplier is
\[
 m_d(z)=\frac1n\sum_{v\in Q}\kappa(v)\kappa(z/v)d(v).                    \tag{3}
\]
At \(z=1\), it is \(\mathbf1_{d=0}-1/n\). For \(z\ne1\), extend \(d\) to a character of \(\mathbb F_p^\times\), and expand the indicator of \(Q\) as \((1+\chi(v))/2\) on nonzero \(v\). Each complete sum has a character at \(v\) times \(\chi((1-v)(v-z))\), possibly with another quadratic character at \(v\). In terms of a character of order \(p-1\), the polynomial exponents at the distinct points \(1,z\) are both \((p-1)/2\). The resulting polynomial is therefore no \((p-1)\)-st power and has at most three distinct roots. Divide the exponents and the character order by their common gcd, if needed, to apply the pure multiplicative [character-sum bound of Weil, in the form of Cochrane and Pinner, Theorem 1.2](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf#page=4). The bound gives \(|m_d(z)|\ll p^{-1/2}\) for every \(d\) and every \(z\ne1\).

In particular the following counting-norm bound holds on each entire diagonal before the exceptional-entry cutoff:
\[
 \|H_M(\cdot,\cdot+d)\|_2\ll\sqrt\rho .                                 \tag{4}
\]
For the actual input pair in (2), if \(\mathcal L\) is a set of physical offsets, their untrimmed two-pass score has absolute value at most
\[
 O\left(\sqrt{\rho|\mathcal L|}
        \Big(\sum_{d\in\mathcal L}\sum_x g(x)^2 S(x+d)^2\Big)^{1/2}\right).
 \tag{5}
\]
This uses Cauchy–Schwarz first on each diagonal and then across offsets. Hence (5) can remove a larger family if its actual squared row overlap is small. The one-pass part in (2) is bounded separately by flatness and the row-degree or cardinality bounds above.

The complete squared norm in (4) is fixed up to the mask norm. Orthogonality in \(d\) gives \(\sum_d|m_d(z)|^2=(n-2)/n\) for every \(z\ne1\). Thus
\[
 \sum_d\|H_M(\cdot,\cdot+d)\|_2^2=(1-2/n)n\rho(1-\rho).                \tag{6}
\]
Combining (4) and (6), a positive fraction of all nonzero diagonals have squared norm of order \(\rho\) for every nonempty mask with \(\rho\to0\). A smaller uniform diagonal norm cannot supply the missing bound. The estimate still needs cancellation against the actual signed receiver and displacement in (2), and the original first tail remains open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-static-diagonals-check.py) constructs the inverse probe, a low-positive-activation mask, and the interpolated negative projection on the original orbit. It checks (2) and compares (3) and the diagonal convolution to direct sums. It verifies the squared multiplier sum on sampled modes at all three primes and the full matrix squared sum at \(p=997\). Both settings at \(p=997,12553,100049\) give maximum reconstruction residual below \(6\times10^{-16}\). Across the sampled nonconstant modes and offsets, the largest value of \(n|m_d(z)|/\sqrt p\) was about \(1.99805\). These floating-point checks concern the identities and the finite caps. The uniform estimate uses the complete character-sum bound above.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-static-diagonals-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-static-diagonals-check.py --primes 997 12553 100049 \
  --height-factor .15 --block 2 --credit-cap 1
~~~
