# A negative-sector pairing for the clipped square of the receiver output

At critical energy the original credited receiver forces a positive pairing in the negative Paley sector. The test uses the negative output of the actual receiver, with quadratic weight at small amplitudes and linear weight at large amplitudes. This makes the endpoint projection leakage bounded. The quadratic term can then be organized by input-pair differences, and a growing family of those differences can be removed. The deductions await independent review.

## Retaining only the negative sector of a weighted square

Use the original \(T,a,b,d,\tau\), the counting norms, and the positive-floor orbit of the [receiver fourth-moment draft](delayed-window-receiver-fourth-moment.md). Let \(M=1+\|w\|^2=O(\sqrt T)\), \(j=\mathbf1/\sqrt n\), and \(P_\pm=(I-jj^{\mathsf T}\pm K)/2\). Take \(A=A_{-,b}\) and \(0\le F\le B_\eta\), including the full original credit in \(B_\eta\), or take \(A=N_w\) and \(F\) dominated by the bulk stationary negative amplitude. In the stationary case restrict to the same fixed-threshold hinges or overlaps as in the [previous draft](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites), so \(|\operatorname{supp}F|=O_\eta(\sqrt n)\). Both choices give \(0\le F\le A\). Write \(R=\|F\|\), \(g=\langle A,j\rangle\), \(u=F/R\) when \(R>0\), and \(X_h=\sqrt n(Ku)_h\). The previous mass estimate and exact projection identity give
\[
 g=O(1),\qquad \|A\|=O(T^{1/4}),\qquad \|P_+A\|=O(T^{-1/4}).
\]
For any fixed \(\gamma>0\), set \(\Lambda=\gamma R\), \(Y=(-X)_+\), and define
\[
 H_\Lambda(y)=y^2-(y-\Lambda)_+^2\quad(y\ge0),\qquad
 h=\mathbf1_{J_0^c} H_\Lambda(Y).
\]
Here \(J_0\) is any set of \(o(\sqrt n)\) output coordinates, including any set selected using \(X\) or \(A\). Set \(h=0\) when \(R=0\). In particular the mark can be included in \(J_0\). The bounds \(0\le H_\Lambda(y)\le y^2\), \(H_\Lambda(y)\le2\Lambda y\), and \(H_\Lambda(y)\ge\Lambda y-\Lambda^2\) hold for all \(y\ge0\).

Suppose \(R^2\ge k\sqrt T\) for fixed \(k>0\). Self-adjointness and \(-K A=A-JA-2P_+A\) give
\[
 \frac1{\sqrt n}\langle A,-X\rangle
 =\frac{\langle A,F\rangle}{R}-g\langle u,j\rangle-2\langle P_+A,u\rangle
 \ge R-O(T^{-1/4}).                                                  \tag{1}
\]
In this error, \(\langle u,j\rangle=O_\eta(T^{-3/4})\) follows from the support size. Passing to \(Y\) improves the lower bound. Deleting \(J_0\) from \(Y\) costs, in (1), at most \(\|X\|_\infty\|A\|\sqrt{|J_0|/n}=o(R)\), because \(\|X\|_\infty\ll\|u\|_1=O_\eta(T^{3/4})\). It follows that
\[
 \frac1{\sqrt n}\langle A,h\rangle
 \ge \Lambda(1-o(1))R-g\Lambda^2
 \gg_{k,\gamma}\sqrt T                                               \tag{2}
\]
for a sufficiently small fixed \(\gamma>0\), using the uniform upper bound on \(g\).

Write \(\widehat A(t)=n^{-1/2}\sum_i A_i i(t)\) and \(\mathcal T h(t)=n^{-1}\sum_i h_i i(t)\) for \(t\in Q\). Since \(\mathbb E X^2=\|Ku\|^2\le1\), we have \(0\le \mathcal T h(1)\le1\) and \(\|\mathcal T h\|=\|h\|_{2,n}\le2\Lambda\). In (2) the constant contribution is \(O(1)\), and the whole positive sector costs at most \(\|P_+A\|\|\mathcal T h\|=O_\gamma(1)\). Hence
\[
 \boxed{\qquad \Re\sum_{s(t)=-1}\overline{\widehat A(t)}\,\mathcal T h(t)
       \gg_{k,\gamma}\sqrt T .\qquad}                                  \tag{3}
\]
In particular \(\|\mathbf1_{s=-1}\mathcal T h\|\gg_{k,\gamma} T^{1/4}\). Removing the positive sector here uses only the actual outgoing velocity bound. It needs no improvement of the positive sector of the **unclipped** square, whose norm can be much larger.

For \(F=B_\eta\) and \(A=A_{-,b}\) this is an equivalent test of the first credited tail within the critical energy regime. Namely, for every fixed \(\eta,\gamma>0\), ask that the positive part of the pairing in (3) be \(o(\sqrt T)\), or equivalently for this purpose that \(\|\mathbf1_{s=-1}\mathcal T h\|^2=o(\sqrt T)\). Either family of conditions rules out a critical failure by (2)–(3). If the original tail is \(o(\sqrt T)\) in squared norm, then \(2\Lambda=2\gamma\|B_\eta\|=o(T^{1/4})\) already yields the latter condition. The same implications hold with any prescribed output deletions of size \(o(\sqrt n)\).

The even test \(h=\mathbf1_{J_0^c}H_\Lambda(|X|)\) has the same implications. Its full spatial pairing is larger because \(A\ge0\). The same bounds on its mean and its norm still remove the constant and positive sectors with \(O_\gamma(1)\) error. This version has just one amplitude subtraction in the following formula, replacing \(X_+^2+(Y-\Lambda)_+^2\) by \((|X|-\Lambda)_+^2\).

## A product grouping of the quadratic term

The clipped test keeps two exact subtractions and the deleted outputs. With \(s(t)=\chi(1-t)\), extend the unitary transform to \(u\) as above. Define counting convolution on \(Q\) by \((f*g)(t)=\sum_{x\in Q}f(x)g(t/x)\). Then
\[
 \mathcal T h(t)=S_u(t)-\mathcal T\big(X_+^2+(Y-\Lambda)_+^2+\mathbf1_{J_0}H_\Lambda(Y)\big)(t),
 \qquad S_u=(s\widehat u)*(s\widehat u).                             \tag{4}
\]
Indeed \(\mathcal T(X^2)=S_u\) by the Fourier product rule. For \(\ell\in\widehat Q\) (additive indexing) set
\[
 L_\ell(t)=\frac1n\sum_{x\in Q}\ell(x)\chi((x-1)(x-t)),\qquad
 V_\ell(t)=\sum_i u_{i+\ell}u_i\,i(t).
\]
Because \(x,t\in Q\), \(s(x)s(t/x)=\chi((x-1)(x-t))\). Expand the two copies of \(\widehat u\) to obtain the exact grouping
\[
 S_u(t)=\sum_\ell L_\ell(t)V_\ell(t).                               \tag{5}
\]
For \(t\ne1\), \(|L_\ell(t)|=O(p^{-1/2})\) uniformly in \(\ell\). To obtain it, lift \(\ell\) to the full multiplicative group and use its two lifts with the quadratic character to restrict to \(Q\). Each complete sum is a rank-one multiplicative character sum, tame away from the at most four points \(0,1,t,\infty\), with nontrivial quadratic monodromy at \(1\) and \(t\). The compactly supported middle dimension is at most two, with the extreme groups zero. The weight bound gives \(O(\sqrt p)\) before dividing by \(n\). This is also the ordinary Weil bound applied to the product with a generator character and the exponents \((p-1)/2\) at \(1,t\). [Deligne, Weil II](https://numdam.org/articles/10.1007/BF02684780/)

## Deleting a growing family of pair differences

For any set \(D\subseteq\widehat Q\), put \(\vartheta_D=\sum_{\ell\in D,i}u_{i+\ell}^2u_i^2\le1\). Parseval gives \(\sum_{t\in Q}|V_\ell(t)|^2=n\sum_i u_{i+\ell}^2u_i^2\). Cauchy–Schwarz in (5) and the bound on \(L_\ell\) therefore give
\[
 \left\|\mathbf1_{s=-1}\sum_{\ell\in D}L_\ell V_\ell\right\|
 \ll (|D|\vartheta_D)^{1/2}.                                       \tag{6}
\]
Thus deleting those differences from the quadratic term in (3) costs \(O(T^{1/4}\sqrt{|D|\vartheta_D})\). The two clipping subtractions and the deleted-output term in (4) are kept in full.

By [the amplitude pruning bound](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites), a critical tail survives with \(F\le H T^{-1/4}\) for a fixed sufficiently large \(H\). For that receiver \(\|u\|_\infty^2=O(T^{-1})\), yielding \(\vartheta_D=O(|D|/T)\). In (3) the loss is then \(O(|D|T^{-1/4})\). In particular one may delete all input pairs whose difference lies in **any** set of \(o(T^{3/4})\) frequency differences, even a set selected from the full actual receiver. This includes the exact diagonal and an interval of that many short differences. The same proof allows arbitrary subsets of pairs with the indicated difference budget, since Parseval can be applied with the unused weights set to zero for each \(\ell\).

The remaining bound is cancellation in the negative-sector pairing of (4), with the wide pair-difference sum from (5) and the explicit subtractions. The argument leaves open the estimates outside the critical energy regime and the second ordered Jacobi step.

## Finite replay

The [checker](../../research/paley-delayed-negative-square-pairing-check.py) measures the split in (3)–(4) on the original trajectory. At small prime orders it also forms (5) from the quadratic character at each field product parameter and checks the convolution identity independently. Its arithmetic is floating point.

At \(\eta=0.005\), \(\gamma=0.2\), and after deleting the mark and the largest \(\min(T,n-1)\) negative outputs, the actual tail at \(p=1000033\) gives a negative-sector clipped pairing of about \(3.69\cdot10^{-5}\). The unclipped quadratic term in (4) is about \(0.108\) there. The reverse square \(997^2\) gives a clipped pairing of about \(5.33\), with quadratic term about \(130.48\) and oversized-output subtraction about \(124.08\). The maximum split residual on the twelve prime and square cases was below \(4.8\cdot10^{-14}\). The separately computed field-product grouping at \(97,997\) agreed in norm to below \(1.9\cdot10^{-15}\). These computations illustrate the signed cancellation with the amplitude subtraction in place.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-negative-square-pairing-check.py \
  --primes 997 12553 100049 1000033 --square-roots 31 127 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-negative-square-pairing-check.py \
  --primes 97 997
```
