# An affine-fiber energy bound for the retained quadratic character

The two indices of the clipped quadratic form can be recovered from an affine ratio and a multiplicative ratio. The injectivity gives a power saving in the mean-square estimate for the additive parameter groups. It also permits a third deletion on the actual clipped form. The signed estimate at the quadratic character still needs cancellation. The deductions await independent review.

## Two ratios on the clipped form

Keep \(n,T,q\), the original positive floor, the actual source \(A=A_{-,b}\), and the credited receiver \(F\) from the [joint clipped calculation](delayed-window-clipped-affine-groups.md#the-actual-clipped-weight). The stationary overlap is also allowed with its corresponding source. Work on a critical subsequence with \(M=O(\sqrt T)\), \(R=\|F\|\), and \(R^2\gg\sqrt T\). Put \(u=F/R\). Then \(\|u\|=1\), \(m=\|u\|_1=O_\eta(T^{3/4})\), and \(\|\widehat u\|_\infty\le m/\sqrt n\). The actual clipped output weight \(W\) from (1) of that calculation is nonnegative and satisfies \(\|W\|=O(T^{1/4})\). It contains the amplitude subtraction and the output deletions. Let \(D_z^\circ\) and \(E=D_1^\circ-\mathbb E_\mu D_z^\circ\) be the matrices in the [positive averaging step](delayed-window-clipped-affine-groups.md#a-positive-matrix-and-a-difference-cutoff-that-preserves-its-trace-bound). Use an amplitude-pruned receiver and a Fejér cutoff, or the subgroup cutoff described there, supported on \(o(T^{3/4})\) differences. The conclusion is \(s^*Es\gg\sqrt T\).

For \(x,y\in Q\setminus\{1\}\), \(x\ne y\), set
\[
 c=\frac{x-1}{y-1},\qquad t=\frac xy .
\]
We have \(c,t\ne1\) and \(t\ne c\), since \(t=c\) would force \(x=y\). Conversely
\[
 y=\frac{1-c}{t-c},\qquad x=\frac{t(1-c)}{t-c}.                       \tag{1}
\]
Thus for fixed \(c\) the multiplicative ratios along a fiber are distinct. The admissible pairs are those for which (1) lies in \((Q\setminus\{1\})^2\). Define
\[
 P_B(c)=\sum_{(x-1)/(y-1)=c}B(x,y),\qquad c\in\mathbb F_p^\times ,
\]
for matrices supported on \((Q\setminus\{1\})^2\). In particular \(P_B(1)=\operatorname{tr}B\). For \(c\ne1\), Cauchy–Schwarz along the fiber gives
\[
 |P_{D_z^\circ}(c)|^2\le \|W\|^2
 \sum_{(x-1)/(y-1)=c}|\widehat u(zx)|^2|\widehat u(zy)|^2.             \tag{2}
\]
Indeed \(D_z^\circ(x,y)=\widehat u(zx)\overline{\widehat u(zy)}\overline{\widehat W(t)}\), and by (1) the last factors have total squared norm at most \(\|W\|^2\) on this fiber. The inequality remains valid after arbitrary restrictions on the pairs of this fiber.

Summing (2) costs at most \(\|W\|^2\), since the pairs partition and \(\|\widehat u\|=1\). On a single fiber the second factor is at most \(m^2/n\), by taking one factor in supremum norm and using injectivity in the other coordinate. The triangle inequality through the positive average now gives
\[
 \sum_{c\ne1}|P_E(c)|^2\le4\|W\|^2,
 \qquad \sup_{c\ne1}|P_E(c)|\le 2m\|W\|/\sqrt n = O(T^{-1/2}).       \tag{3}
\]
More precisely for any selected ratio set \(C_0\subseteq\mathbb F_p^\times\setminus\{1\}\), define
\(e_z(C_0)=\sum_{(x-1)/(y-1)\in C_0}|\widehat u(zx)|^2|\widehat u(zy)|^2\) on the same unmarked support. Its entire signed contribution is bounded by
\[
 \|W\|\sqrt{|C_0|}\left(\sqrt{e_1(C_0)}+\mathbb E_\mu\sqrt{e_z(C_0)}\right).
\]
In particular any \(o(T)\) affine ratios may be deleted from \(\sum_c\chi(c)P_E(c)\) at cost \(o(\sqrt T)\), even after the input-pair difference cutoff. The ratios may be selected from the actual data. The diagonal baseline is still \(O(T^{-3/2})\) by the trace cancellation in the joint calculation.

## The improved additive mean square and the quadratic character

For \(c\ne1\), the additive parameter in the [earlier expansion](delayed-window-clipped-affine-groups.md#additive-groups-of-the-jointly-retained-form) is \(\alpha=(1-c)^{-1}\). The map takes \(\mathbb F_p^\times\setminus\{1\}\) bijectively to \(\mathbb F_p\setminus\{0,1\}\). Therefore
\[
 \sum_{k\in\mathbb F_p}|Z_E(k)|^2
 =p\sum_{c\ne1}|P_E(c)|^2\le4p\|W\|^2 .                            \tag{4}
\]
By the complete quadratic character sum bound \(|\widetilde f(k)|\le2\sqrt p\) for \(k\ne0\), the signed additive terms satisfy
\[
 \boxed{\qquad\sum_{k\ne0}\left|\frac{\widetilde f(k)}p Z_E(k)\right|^2
 \le16\|W\|^2=O(\sqrt T).\qquad}                                   \tag{5}
\]
This replaces the \(O(\sqrt p)\) bound in the previous draft. The argument uses Parseval on the actual fiber profile, with the same clipping and difference cutoff. The bound is unchanged after deleting any affine ratio subset. The uniform \(O(1)\) bound on each additive term also survives a deletion of \(o(T)\) affine ratios. Indeed (3) changes each additive term by at most \(O(|C_0|T^{-1/2}/\sqrt p)\). Thus the three deletions can be made together, in order: input-pair differences, affine ratios, and nonzero additive parameters. At the sizes \(o(T^{3/4})\), \(o(T)\), and \(o(\sqrt T)\) proved here the signed remaining sum still has order at least \(\sqrt T\) on a failing subsequence. [Quadratic character sum and Weil II](https://numdam.org/articles/10.1007/BF02684780/)

On the multiplicative group, the coefficient \(\nu_\psi(E)=(p-1)^{-1}\sum_cP_E(c)\overline{\psi(c)}\) is the same translated diagonal as in the preceding calculation. Its critical value is \(s^*Es=(p-1)\nu_\chi(E)\). Multiplicative Parseval and (3) give
\[
 \sum_\psi |\nu_\psi(E)|^2\le \frac{4\|W\|^2+|\operatorname{tr}E|^2}{p-1}
      = O(T^{-5/2}).                                               \tag{6}
\]
In particular the average per-character square is \(O(T^{-11/2})\), and at most \(O_\varepsilon(T^{5/2})\) of the \(p-1\) characters can have magnitude at least \(\varepsilon T^{-5/2}\). A critical failure forces the quadratic character to belong to that exceptional set for some fixed \(\varepsilon>0\). The uniform estimate (6) alone does not locate \(\chi\) relative to it.

## Restricting the size of the clipped outputs

The top of the output range can be cut using the actual input norm \(m\). The [four-shift bound](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) gives \(\mathbb E X^4=O(1+m^4/\sqrt n)\). Thus the linear pairing lost on \(Y>\Xi\) is at most
\[
 \frac1{\sqrt n}\sum_{Y>\Xi} A_iY_i
 \le\|A\|\big(\mathbb E Y^2\mathbf1_{Y>\Xi}\big)^{1/2}
 \ll \|A\|(1+m^2/n^{1/4})/\Xi .
\]
With \(\Xi=B(1+m^2/n^{1/4})\) and sufficiently large fixed \(B\), the lost amount is a small fraction of \(R\), so (1) of the joint clipped calculation still gives a critical pairing with this additional cut. The same fourth-moment argument gives \(m^2\gg T\) on a failing subsequence. Using \(Y\le\Xi\) in the retained linear pairing, one finds \(\langle A,\mathbf1_I\rangle/\sqrt n\gg T/m^2\) and \(|I|\gg n^{3/2}/m^4\) for the new retained set \(I\), by Cauchy–Schwarz. If \(m^2=O(T)\), the moderate range \(Y=O(R)\) is sufficient by itself, since \(\Xi=O(R)\).

There is a quantitative split between broad moderate outputs and larger ones. Suppose first that the retained clipping pairing on \(Y\le L R\) supplies \(\gg\sqrt T\) for some fixed \(L\ge1\). Here \(Y=(-\sqrt nKu)_+\) and the mask already imposes \(Y\ge\sigma R\). On this part \(H_{\gamma R}(Y)\le2\gamma LR^2\), so it must carry \(\gg_L\sqrt n\) mass of the actual terminal source \(A\). The number of sites in this part is \(O(n/R^2)\) by \(\mathbb E Y^2\le1\) and \(\Omega_L(n/R^2)\) by Cauchy–Schwarz with \(\|A\|=O(R)\). Thus moderate outputs require a positive fraction of the source mass on an explicitly selected set of order \(T^{5/2}\) sites.

On the part \(Y>L R\), the clipped factor in \(W_i/A_i\) is at most \(2\gamma/L\), so \(g_W=O(L^{-1})\) and \(\|W\|=O(T^{1/4}/L)\) there, also for varying \(L\ge1\). The mean-square bounds (5)–(6) gain \(L^{-2}\) on this part. In the amplitude-pruned regime the three deletion budgets improve to \(o(LT^{3/4})\), \(o(LT)\), and \(o(L\sqrt T)\), respectively. The input-difference and additive bounds follow from the smaller norm and trace. For the affine deletion use (3), which now has supremum bound \(O(T^{-1/2}/L)\). Its effect on one additive term is \(O(|C_0|/(L T^2))=o(T^{-1})\) for the indicated deletion size. In applying the last budget one can instead count the whole joint error for a chosen additive set \(U_0\): the correction is \(O(|U_0||C_0|/(L T^2))\). A nonempty large-output part has \(L=O(T^{1/2})\) by \(\|X\|_\infty\ll T^{3/4}\) and \(R\gg T^{1/4}\), so this correction is negligible at the claimed sizes. The mean-square and deletion gains are proved on the genuinely large outputs, even when their own signed total remains critical.

The needed next estimate is to exclude a critical quadratic-character coefficient for these precise profiles. The original floor, receiver and clipping are kept in this reduction. Uniform control outside the critical energy regime and the second ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-affine-fiber-energy-check.py) forms the affine fibers of the retained matrix and independently computes the difference-cutoff value in the physical coordinates. It verifies the signed sum, its additive Fourier representation, (4), and the multiplicative coefficient at \(\chi\). Six finite prime cases through 12553 were replayed, with three repeated on \(Y>2R\). The maximum residual of the signed and additive representations was below \(5.6\cdot10^{-17}\). At 12553 the additive term energy was about \(4.57\cdot10^{-6}\) on the full mask and \(7.21\cdot10^{-7}\) on \(Y>2R\). At 997 the retained signed value was about \(-0.0652\) on the full mask and \(0.0178\) on \(Y>2R\), illustrating that restricting the output size need not preserve the sign. These diagnostics use floating-point arithmetic.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-affine-fiber-energy-check.py \
  --primes 29 61 401 997 1009 12553
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-affine-fiber-energy-check.py \
  --primes 61 997 12553 --high-band 2
```
