# One static matrix for the full endpoint displacement

The critical signed endpoint change yields a single mask for both ends of the delayed window. Its source is the signed displacement of the actual negative activation. The prime fourth moment allows a height cap on this displacement for the pairing. After capping both rows and discarding all large coefficients, any \(o(T^2)\) ordered pairs or \(o(T)\) relative offsets can be removed. The deductions await independent review.

## Keeping the signed displacement in one pairing

Use \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(r=b-1\), and \(\ell=\log(2+T)\). Assume \(\mathcal M=O(R^2)\) on a subsequence where the first delayed tail at some fixed \(\eta>0\) carries critical squared mass. Take the actual robust receiver \(0\le F\le B_\eta\) of norm \(\asymp R\), with the [height cut](delayed-window-passage-static-endpoints.md#retaining-a-bounded-height-receiver) \(\|F\|_\infty=O(T^{-1/4})\) made before forming \(Y=KF\).

Write \(D=V_r-V_a\), with \(D^\circ=D-D(0)e_0\). The [low-height output restriction](delayed-window-low-height-transfer.md#relative-changes-and-the-full-positive-occupation-on-the-output) gives an actual mask \(E\) on which \(Y D<0\) and
\[
-\langle Y,D_E D\rangle\gg R^2,\qquad
\rho=\frac{|E|}{n}=O(T^{-1/2}),\qquad
\|\mathbf1_EY\|_1=O(\sqrt n).
\]
Here \(D_E\) is the coordinate projection. Either retained polarity alone works, and their disjoint union is also allowed. The strict endpoint sign and the lower pairing follow from the relative endpoint change and comparability on the retained sites. The density follows from the \(c/T\) lower height there and \(\|M_*\|=O(R)\).

The identity \(K D=-D+2P_+(v_r-v_a)+JD\) gives, by flatness of the marked column,
\[
\left|\langle F,KD_EK D^\circ\rangle+\langle Y,D_E D\rangle\right|
\ll R\bigl(\|v_a\|+\|v_r\|\bigr)+\ell
=O(T^{1/8}+\ell).
\]
The constant and marked sources cost \(O(\ell)\) by \(\|\mathbf1_EY\|_1=O(\sqrt n)\). The velocity norms are \(O(T^{-1/8})\) at \(a\) and \(O(T^{-1/4})\) at \(r\). With the centered matrix
\[
H_E=KD_EK-\rho(I-J)
\]
the mean costs \(O(\rho R^2)=O(1)\), so the necessary pairing is
\[
\boxed{\langle F,H_E D^\circ\rangle\gg R^2.}                       \tag{1}
\]
This direct test uses the signed difference inside the same matrix. The receiver and mask still use the complete positive credit on the original orbit.

## Capping the displacement within the pairing

For every real row \(u\), Hölder on \(E\) and the [prime fourth-moment estimate](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) imply
\[
\|D_E K u\|
\ll \rho^{1/4}\big(\|u\|+p^{-1/8}\|u\|_1\big).                   \tag{2}
\]
In particular the contribution of any \(u\) dominated in absolute value by \(D^\circ\) is at most
\[
|\langle F,H_Eu\rangle|
\ll R\rho^{1/4}\big(R+p^{-1/8}\|u\|_1\big)+O(\rho R^2).
\]
The same estimate applies with the two input rows exchanged, whenever the other row has norm \(O(R)\).

Let \(D_H=D^\circ\mathbf1_{\{|D^\circ|\le H T^{-1/4}\}}\). The high part has first norm at most \(\|D^\circ\|^2/(H T^{-1/4})=O(T^{3/4}/H)\). By (2), replacing \(D^\circ\) by \(D_H\) in (1) costs at most \(O(R^2(\rho^{1/4}+H^{-1}))\). Thus a sufficiently large fixed \(H\), chosen from the critical lower bound, keeps (1) critical, and any \(H=H_T\to\infty\) gives a little-oh error. The restriction concerns this pairing and requires no corresponding upper bound on the discarded squared norm.

There is also a support form of the same estimate. A restriction of either input row to \(m\) sites costs
\[
O\!\left(R^2\min\{1,\rho^{1/4}(1+p^{-1/8}\sqrt m)\}\right).
\]
Consequently arbitrary \(o(p^{1/4}\rho^{-1/2})\) whole receiver rows or whole source columns are removable at \(o(R^2)\) cost. At the largest allowed density this includes any \(o(T)\) rows or columns, with all coefficients on them.

## Which ordered pairs can still contribute

Take \(\lambda=C\sqrt\rho\,p^{-1/4}\), with \(C\) as in the [static four-shift count](delayed-window-passage-static-endpoints.md#a-four-shift-cutoff-on-each-static-matrix). Its layer-cake bound gives a total absolute sum \(O(\rho/\lambda)\) on the off-diagonal entries above \(\lambda\). With the caps on \(F\) and \(D_H\), their weighted contribution is
\[
O\big(H T^{-1/2}\rho/\lambda\big)=O(H).
\]
The centered diagonal costs \(O(\rho R^2)\). Thus for sufficiently large fixed \(H\), (1) remains critical after both deletions. The same conclusion holds for \(H_T\to\infty\) with \(H_T=o(R^2)\).

On the remaining entries let \(\Lambda\) be any, possibly data-dependent, relation on the ordered pairs \((x,y)\). Write \(A_\Lambda(x,y)=\mathbf1_\Lambda(x,y)\). Their absolute weighted contribution is at most
\[
\lambda\langle F,A_\Lambda|D_H|\rangle
\ll \lambda R\min\{\|A_\Lambda^{\mathsf T}F\|,
                         \|A_\Lambda|D_H|\|\}
\ll\lambda R^2\|A_\Lambda\|_{2\to2}.                              \tag{3}
\]
Therefore any relation of norm \(o(1/\lambda)\) is removable. Since \(1/\lambda\gg T\), this includes any \(o(T^2)\) ordered pairs by the Frobenius bound, any \(o(T)\) prescribed relative offsets \(y-x\) by their permutation matrices, and any relation whose maximal row and column degrees have geometric mean \(o(T)\). For example the union of congruences \(kx+\ell' y\in L\) modulo \(n\) has norm at most \(|L|\sqrt{\gcd(n,k)\gcd(n,\ell')}\) by its row and column degrees.

In particular the pairs with \(F_x H_E(x,y)D_H(y)>0\) and \(0<|H_E(x,y)|\le\lambda\), \(x\ne y\), must themselves number \(\gg 1/\lambda^2\). The same necessary condition holds after any deletion allowed by (3). At a fixed sufficiently large \(H\), each such pair has absolute weight bounded by \(O(H T^{-1/2}\lambda)\). These restrictions leave a signed estimate on the actual \(F\) and \(D_H\) with the single mask \(E\). A prime-uniform upper \(o(R^2)\) for that retained pairing would exclude the first-tail failure in the critical regime.

## Finite replay

The [checker](../../research/paley-delayed-passage-static-relations-check.py) forms both endpoint polarities from the original positive-floor orbit. It verifies the exact projected displacement and both passes of the single-mask pairing, separates the high source, and checks the centered offset coefficients against direct sums. The replays cover six primes through \(1000033\) and both orientations of two square orders. The maximum residual was below \(6\times10^{-15}\).

At \(p=1000033\) the union mask has \(45210\) growth and \(35084\) decline sites. The measured double-pass pairing is about \(0.00561523\) before centering. The absolute contribution of the retained small coefficients at offsets \(1\le |y-x|\le 6\) is about \(3.80\times10^{-6}\). The narrower second replay activates the high-source cutoff at \(p=100049\): it splits the centered pairing about \(0.00635611\) into \(0.00511576\) on the capped source and \(0.00124035\) above the cap. The finite coefficient factors below are chosen to exercise the split and the relation bound. The replay is floating point and checks these identities on the listed orbits.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-relations-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-relations-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --source-height .02 \
  --coefficient-factor .045 --offset-radius 15 --primes 997 12553 100049
~~~
