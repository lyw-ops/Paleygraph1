# Joint difference and affine-parameter bounds for the clipped pairing

The clipping in the negative-output test can be included in a nonnegative weight on the actual terminal source. This keeps the quadratic term and amplitude subtraction together before any frequency deletion. A positive average of multiplicative translations then removes a band of input-pair differences while preserving a trace bound for every additive parameter group. The remaining signed sum must be large for a critical failure. The deductions await independent review.

## The actual clipped weight

Use \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(q=d/\sqrt n\), and the original positive floor \(\tau=1/T\). Assume \(M=1+\|w\|^2=O(\sqrt T)\). Write \(A=A_{-,b}\) and choose \(F=B_\eta\), or an amplitude-pruned subrow of it as in the [fourth-moment restriction](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites). Here \(\eta>0\) is fixed and \(B_\eta\) includes all original credit. The same calculation applies to the stationary overlap with \(A=N_w\) described in the [negative-sector test](delayed-window-negative-square-pairing.md). In either case \(0\le F\le A\), \(|\operatorname{supp}F|=O_\eta(\sqrt n)\), \(\|A\|=O(T^{1/4})\), \(g=\langle A,j\rangle=O(1)\), and \(\|P_+A\|=O(T^{-1/4})\).

On a critical subsequence let \(R=\|F\|\), \(R^2\ge k\sqrt T\) for fixed \(k>0\), \(u=F/R\), \(X_i=\sqrt n(Ku)_i\), and \(Y=(-X)_+\). Fix small positive constants \(\gamma,\sigma\) and a large fixed \(C\), chosen in terms of the energy and lower-tail constants. Set \(\Lambda=\gamma R\) and keep the outputs
\[
 I=J_0^c\cap\{Y\ge\sigma R\}\cap\{A\le Cq\},\qquad
 h=\mathbf1_I H_\Lambda(Y),\qquad
 W_i=\begin{cases} A_i H_\Lambda(Y_i)/Y_i^2 &i\in I,\\0&i\notin I.\end{cases}
\]
Here \(H_\Lambda(y)=y^2-(y-\Lambda)_+^2\), and \(|J_0|=o(\sqrt n)\) may include the mark. There is no change to the credit in \(F\). From the [linear pairing](delayed-window-negative-square-pairing.md#retaining-only-the-negative-sector-of-a-weighted-square), \(n^{-1/2}\langle A,Y\rangle\ge R-O(T^{-1/4})\). The deletion of \(J_0\) costs \(o(R)\) and that of \(Y<\sigma R\) costs at most \(g\sigma R\). The deletion of \(A>Cq\) costs
\[
 \frac{\|X\|_\infty}{\sqrt n}\frac{\|A\|^2}{Cq}=O_\eta(R/C),
\]
using \(\|X\|_\infty\ll\|u\|_1=O_\eta(T^{3/4})\). Choose \(\sigma\) small and \(C\) large so that \(n^{-1/2}\langle A,\mathbf1_I Y\rangle\ge R/2\) eventually. Now use \(H_\Lambda(y)\ge\Lambda y-\Lambda^2\) with sufficiently small \(\gamma\). We obtain
\[
 \mathcal B = n^{-1/2}\langle A,h\rangle
             = n^{-1/2}\sum_i W_i X_i^2
             \gg_{k,\gamma}\sqrt T .                               \tag{1}
\]
In particular the unclipped square in (1) is used with the exact new weight, which includes the amplitude subtraction pointwise. We have \(0\le W\le(2\gamma/\sigma)A\), \(\|W\|_\infty\le(2\gamma/\sigma)Cq\), and \(g_W=\langle W,j\rangle=O(\gamma/\sigma)\). The negative-sector pairing of the original source \(A\) with \(h\) differs from (1) by \(O_\gamma(1)\), since \(0\le \mathbb E h\le1\) and \(\|h\|_{2,n}\le2\Lambda\). Thus it is possible to use the full positive weight \(W\) in (1) while still testing the original negative sector.

## A positive matrix and a difference cutoff that preserves its trace bound

Take the unitary Fourier transform from the character group to \(Q\) with the convention \(\widehat u(x)=n^{-1/2}\sum_i u_i i(x)\). On \(Q\times Q\) let
\[
 D_z(x,y)=\widehat u(zx)\overline{\widehat u(zy)}\,\overline{\widehat W(x/y)},\qquad z\in Q.
\]
For each \(z\), \(D_z\) is positive semidefinite with trace \(g_W\). It is the sum of the outer products of \(r_i(x)=\widehat u(zx)\overline{i(x)}\), with weights \(W_i/\sqrt n\). Moreover \(s^*D_1s=\mathcal B\) by Fourier inversion. Let \(D_z^\circ\) erase the row and column of \(1\), so \(s^*D_z^\circ s=s^*D_zs\) and the trace stays at most \(g_W\).

Let \(\mu\) be a probability on \(Q\) with multiplier \(\theta(\ell)=\sum_z\mu(z)\ell(z)\) supported on a set \(D\) of input differences. Put
\[
 \overline D^\circ=\sum_z\mu(z)D_z^\circ,\qquad
 E=D_1^\circ-\overline D^\circ .
\]
In the expansion by input pairs \(i,j\), this removes the multiplier \(\theta(i-j)\). For example the Fejér probability with density proportional to \(|\sum_{r=0}^{L-1}r(z)|^2\), for additive indices \(r\) and \(2L\le n\), has multiplier \((1-|\ell|/L)_+\) on the short cyclic interval. A uniform probability on a multiplicative subgroup exactly erases the differences in its annihilator. These choices preserve a difference of two positive matrices of traces at most \(g_W\).

The absolute discarded pairing obeys
\[
 |s^*\overline D^\circ s|\ll g_W+\|W\|\sqrt{|D|\vartheta_D},\qquad
 \vartheta_D=\sum_{\ell\in D,i}u_i^2u_{i+\ell}^2.                    \tag{2}
\]
Indeed the product grouping for the actual quadratic term applies with \(L_\ell(t)V_\ell(t)\) multiplied by \(\theta(\ell)\) and with Fourier weight \(\widehat W(t)\). The identity term \(t=1\) costs at most \(g_W\), since each dilated \(\widehat u\) has norm one. Off identity, use the [complete-sum bound and Parseval](delayed-window-negative-square-pairing.md#deleting-a-growing-family-of-pair-differences). If the input is amplitude-pruned so that \(\|u\|_\infty^2=O(T^{-1})\), then any such cutoff supported on \(|D|=o(T^{3/4})\) gives \(s^*E s\gg\sqrt T\). This erasure applies to the **combined clipped pairing**, since the same weight \(W\) is used in both matrices.

## Additive groups of the jointly retained form

Extend the matrices by zero to \(\mathbb F_p\). For a matrix \(B\) supported away from the row and column of \(1\), write
\[
 Z_B(k)=\sum_{x\ne y}B(x,y)e_p\!\left(k\frac{y-1}{y-x}\right),\qquad
 f(\alpha)=\chi(\alpha(\alpha-1)),\quad
 \widetilde f(k)=\sum_\alpha f(\alpha)e_p(-k\alpha).
\]
For distinct indices in the support, \(\chi((x-1)(y-1))=f((y-1)/(y-x))\). Thus the exact identity for our Hermitian \(E\) is
\[
 s^*Es=\operatorname{tr}E-\frac{Z_E(0)}p
           +\Re\sum_{k\ne0}\frac{\widetilde f(k)}p Z_E(k),             \tag{3}
\]
since \(\widetilde f(0)=-1\). For a positive summand of \(E\), \(|\operatorname{tr}B|+|Z_B(0)|/p=O(g_W)\) by the trace and Cauchy–Schwarz. The same follows for \(E\). For \(k\ne0\), \(\widetilde f(k)\) is a unit phase times a Kloosterman sum of magnitude \(\le2\sqrt p\). Also the matrix paired with \(B\) in \(Z_B(k)\), after translating by \(1\), is multiplicative convolution on \(\mathbb F_p^\times\), with eigenvalues
\[
 \lambda_\psi(k)=\sum_{c\ne0,1}\psi(c)e_p\big(k/(1-c)\big),\qquad |\lambda_\psi(k)|\le 2\sqrt p .
\]
The bound is the complete mixed character sum after \(t=(1-c)^{-1}\). It follows from the tame character at \(0,1\) and the additive character with one simple pole at infinity, as in the [earlier product-group calculation](delayed-window-covariance-products.md#a-uniform-bound-for-an-entire-product-group). [Deligne, Weil II](https://numdam.org/articles/10.1007/BF02684780/)

For the retained difference of positive matrices this gives \(|Z_E(k)|\ll\sqrt p\,g_W\), so each term in (3) costs \(O(g_W)\). On a critical subsequence with the cutoff in (2), deleting **also** any \(o(\sqrt T)\) of the nonzero additive parameter groups still leaves a signed sum \(\gg\sqrt T\). The second deletion is made on the already filtered matrix \(E\). Both choices may depend on the actual receiver. By using the positive dilation average this estimate avoids the trace-norm cost of a general entrywise signed deletion.

## A mean-square bound on the arithmetic groups

Translate by \(1\) and embed each \(D_z^\circ\) in matrices indexed by \(\mathbb F_p^\times\). Let \(\nu_\psi(B)\) be its diagonal in the unitary multiplicative character basis. For positive \(B\), \(\nu_\psi(B)\ge0\) and \(\sum_\psi\nu_\psi(B)=\operatorname{tr}B\). For \(D_z^\circ\) and nontrivial \(\psi\), the expansion of \(r_i\) gives
\[
 \nu_\psi(D_z^\circ)\ll g_W\|u\|_1^2/n=O_\eta(g_W/\sqrt n).          \tag{4}
\]
Indeed the inner product with the unit vector \(\psi(x-1)/\sqrt{p-1}\) is bounded by \(O(\|u\|_1/\sqrt n)\) uniformly in \(i,z\). Each term after expanding \(\widehat u(zx)\) is the sum on \(Q\) of a character of \(x\) times the nontrivial character \(\overline{\psi}(x-1)\). The two lifts reduce it to two Jacobi sums, each of magnitude at most \(\sqrt p\), including any trivial-lift cases. The expansion has factor \((n(p-1))^{-1/2}\).

For the trivial \(\psi\), the inner product instead equals \((\sqrt n\,u_i i(z)-\widehat u(z))/\sqrt{p-1}\). Hence \(\nu_1(D_z^\circ)\ll \|W\|_\infty/\sqrt n+g_W\|u\|_1^2/n^2=O_{\eta,C,\gamma,\sigma}(T^{-2})\). This uses the actual cap \(A\le Cq\) in the formation of \(W\). Thus \(\sum_\psi|\nu_\psi(E)|^2=O(1/\sqrt n)\), by (4), the trace, and the same bounds after positive averaging. Orthogonality of the additive phase and the bijection \(c\mapsto(1-c)^{-1}\) from \(\mathbb F_p^\times\setminus\{1\}\) to \(\mathbb F_p\setminus\{0,1\}\) give the exact identity
\[
 \sum_{k\in\mathbb F_p}|Z_E(k)|^2
 =p\left((p-1)\sum_\psi|\nu_\psi(E)|^2-\left|\sum_\psi\nu_\psi(E)\right|^2\right).
\]
Consequently the sum of squares of the nonzero terms in (3) is \(O(\sqrt p)\) for fixed cutoffs and critical constants. In particular only \(O_\epsilon(\sqrt p)\) additive groups can have coefficient of magnitude at least any fixed \(\epsilon>0\), even after the input-difference cutoff. This is a distributional bound. The signed sum over the retained groups at scale \(\sqrt T\), the energy regime outside \(M=O(\sqrt T)\), and the second ordered Jacobi estimate are still open.

The constant part of (3) actually tends to zero for this difference of positive matrices. The full traces of \(D_1\) and its average are both \(g_W\), so \(\operatorname{tr}E=g_W(\mathbb E_\mu|\widehat u(z)|^2-|\widehat u(1)|^2)=O(T^{-3/2})\). Also \(Z_E(0)=(p-1)\nu_1(E)-\operatorname{tr}E\) by the multiplicative convolution at \(k=0\). The cap bound on \(\nu_1\) then makes the whole constant part \(O(T^{-3/2})\). Summing all additive parameter groups together recovers the exact spectral identity \(s^*Es=(p-1)\nu_\chi(E)\), since \(s(x)=\chi(x-1)\) on the support. In these coordinates the remaining estimate asks for \((\nu_\chi(E))_+=o(T^{-5/2})\) on the actual clipped form. The uniform per-character estimate (4) is at scale \(T^{-3/2}\).

## Finite replay

The [checker](../../research/paley-delayed-clipped-affine-groups-check.py) computes the actual clipped weight and verifies the joint cutoff, the affine-group expansion, and the multiplicative-character mean-square identity in floating-point arithmetic. A scan of all 89 target primes through 1100 produced 84 nonempty receivers at \(\eta=0.005\). Its largest numerical residual for the character reconstruction of \(Z_E\) was below \(6.1\cdot10^{-16}\). With \(\gamma=0.2\), \(\sigma=0.05\), source ceiling \(4q\), deletion of the mark and the top \(T\) negative outputs, and Fejér length \(\lfloor\sqrt T\rfloor\), the only positive retained pairings in the scan were at primes 29 and 61. The separate Arb replay encloses them respectively in \((0.00186674,0.00186676)\) and \((0.00208125,0.00208128)\), and encloses the retained pairing at 997 in \((-0.06519269,-0.06519267)\). It encloses the actual trajectory, verifies the output selections, and evaluates the retained value directly by the short Fejér sum. These first two cases rule out a pointwise nonpositivity assertion for this retained pairing at every prime.

At the larger orders the script replays the clipped weight, without the dense affine expansion. At \(p=1000033\) the physical pairing for this weight is about \(0.000783\). At the reverse square \(997^2\) it is about \(5.37\). These larger readings are floating-point diagnostics and concern the weight before the difference cutoff.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-clipped-affine-groups-check.py \
  --primes 29 61 997 --interval-check
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-clipped-affine-groups-check.py \
  --primes 12553 100049 1000033 --square-roots 313 997
```
