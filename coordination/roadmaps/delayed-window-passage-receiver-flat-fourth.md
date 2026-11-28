# A flat fourth-moment test on the actual high-credit coordinates

At the smallest receiver first norm, the original block comparison forces a set of order \(T\) high-credit receiver coordinates whose unweighted Paley transport has a signed plateau of order \(T^{5/2}\) sites. The plateaus can be tested by a complete fourth moment on the same unweighted receiver set. The deductions await independent review.

## Flattening the two sides of the signed comparison

Use the [clipped linear score](delayed-window-passage-receiver-unaveraged-cubic.md#a-signed-cubic-from-the-linear-comparison) on the original positive floor. Keep the same \(0\le f\le B_\eta\), support \(G\), nonnegative inverse probe \(g=(I_G+K_{GG})^{-1}f_G\), and two actual blocks of length \(L\asymp\sqrt T\) at the actual lag \(H\). Let \(R=T^{1/4}\), \(n\asymp T^3\), and assume \(\beta=\|f\|_1/T\asymp T^{-1/4}\). In particular \(\|g\|_1=O(R^3)\), \(\|g\|=O(R)\), \(0\le g\le C/R\), and \(g\asymp f\) on \(G\). Write \(h=Kg\) and \(b=\mathbf1_N(\bar V_1-\bar V_0)\) for the fixed mask \(N\) just before the cubic cutoff. The retained score and the thin-range heights give

\[
 -\langle h,b\rangle\gg R^2,\qquad
 \|b\|\ll R,\quad |b|\le C/T,\quad |N|\ll T^{5/2}.                 \tag{1}
\]

Indeed \(c/T\le |h|\le C/T\) on \(N\), and each negative mean is at most \(O(|h|)\). The two positive block means are \(O(\beta/T)\) there. The mask lies off \(G\) and the mark.

For a small fixed \(a>0\), discard \(g_i<a/R\), at a cost \(O(\sqrt a R^2)\) in (1). This follows from contraction of \(K\) and the bound \(\|g\mathbf1_{g<a/R}\|^2\le (a/R)\|g\|_1\). Denote the retained row by \(g_*\). Represent it as the integral of its upper level indicators \(\mathbf1_{\{g_*>s\}}\) for \(0<s<C/R\). Hence one such set \(S\) has

\[
 -\langle K\mathbf1_S,b\rangle\gg R^3,\qquad
 |S|\asymp T,\qquad B_\eta(i)\gg R^{-1}\quad(i\in S).              \tag{2}
\]

The upper bound for \(|S|\) follows from the lower height of \(g_*\) and the first norm of \(g\). The lower bound follows from \(\|K\mathbf1_S\|\le\sqrt{|S|}\) and \(\|b\|\ll R\). The inequality \(f\le B_\eta\) retains the original full credit on \(S\).

In (2), discard \(|b|<a'/T\) for a small fixed \(a'>0\). Its second norm is \(O(a'R)\) by the size of \(N\), so its cost is \(O(a'R^3)\). Express each of the resulting positive and negative parts as an integral of upper level indicators, with integration length \(O(1/T)\). There is a set \(D_0\subset N\) on one sign of \(b\) and a sign \(\sigma=-\operatorname{sgn}(b|_{D_0})\) such that

\[
 \sigma\langle K\mathbf1_S,\mathbf1_{D_0}\rangle
 \gg T R^3=T^{7/4}.                                                \tag{3}
\]

Here \(a'/T\le|\bar V_1-\bar V_0|\le C/T\) on \(D_0\). The sign and the block labels are those of the original comparison.

## A plateau and a saturated fourth moment

Put \(v=K\mathbf1_S\). The [complete four-shift estimate](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) gives

\[
 \sum_x |v(x)|^4 \ll n^{-1}(|S|^2+p^{-1/2}|S|^4)\ll T^{-1/2}.
                                                                         \tag{4}
\]

In (3) discard sites with \(\sigma v\le0\), and then the sites with \(0<\sigma v<c_1 T^{-3/4}\). The latter cost at most \(c_1 T^{-3/4}|N|=O(c_1T^{7/4})\). Sites with \(|v|>C_1 T^{-3/4}\) cost at most \((C_1 T^{-3/4})^{-3}\sum|v|^4\ll C_1^{-3}T^{7/4}\). For fixed small \(c_1\) and large \(C_1\), the resulting \(D\subset D_0\) therefore satisfies

\[
 |D|\asymp T^{5/2},\qquad c_1 T^{-3/4}\le \sigma v(x)\le C_1 T^{-3/4}
 \quad(x\in D).                                                     \tag{5}
\]

The size lower bound uses the retained score and the imposed upper height. In particular \(\sum_x |v(x)|^4\gg T^{-1/2}\), attaining the order of (4).

Write \(m_4(i_1,\ldots,i_4)=n^{-1}\sum_x\prod_{\nu=1}^4\sqrt n K_{x,i_\nu}\). Expansion gives \(n\sum_x|v(x)|^4=\sum_{S^4}m_4\). The repeated-center contribution is \(O(|S|^2+p^{-1/2}|S|^3)=O(T^2)\) by the same fourth-moment comparison. Consequently

\[
 \frac{\sqrt p}{|S|^4}
 \sum_{\substack{i_1,\ldots,i_4\in S\\\text{all distinct}}}
 m_4(i_1,\ldots,i_4)\gg1.                                         \tag{6}
\]

This is a positive average of the normalized moments against equal weights. For any \(J=o(T^{1/4})\), (6) survives deletion of every translation-invariant relation \(\sum_\nu a_\nu i_\nu=0\) with \(\sum_\nu a_\nu=0\) and \(0<\max_\nu|a_\nu|\le J\). There are \(O(J^3)\) coefficient vectors. Fixing three coordinates leaves at most \(J\) choices for the remaining one with nonzero coefficient, by the fiber bound for multiplication in the cyclic group. Hence at most \(O(J^4|S|^3)=o(|S|^4)\) distinct quartets are deleted, and each has \(|m_4|\ll p^{-1/2}\).

The same support \(S\) also gives an opposite-sign plateau of size \(\gg T^{5/2}\) at height \(\asymp T^{-3/4}\). By (5) the cubic mass of the first sign is \(\gg T^{1/4}\). The [twisted cubic bound at the identity](delayed-window-passage-receiver-cubic-twists.md#twisted-moments-of-the-complete-jacobi-columns) gives \(|\sum_x v(x)^3|\ll n^{-1/2}p^{-1/2}|S|^3=O(1)\). Thus the opposite sign has the same lower order of cubic mass. The low-height part costs \(O(c_2T^{1/4})\) using \(\|v\|^2\le |S|\), and the high-height part costs \(O(T^{1/4}/C_2)\) using (4), at thresholds \(c_2T^{-3/4}\) and \(C_2 T^{-3/4}\). The per-site cubic bound on the middle band then gives its asserted cardinality. The location of this opposite plateau need not meet the original block mask.

## Remaining prime estimate

A prime-uniform bound \(\sum_x|K\mathbf1_S(x)|^4=o(T^{-1/2})\) for all subsets of the actual high-credit band with \(|S|\asymp T\) excludes this smallest-first-norm short-block obstruction. The needed weaker alternative is \(o(T^{5/2})\) sites above \(cT^{-3/4}\) for every fixed \(c>0\) and such \(S\). In particular a bound over all sets of order \(T\) would suffice. This restriction estimate and the original first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-flat-fourth-check.py) takes the finite masks and two actual three-time means used by the earlier cubic checker. It replays the two level-set integrals before the asymptotic height deletions, and compares the selected rectangle with a direct sum of kernel entries. At \(p=997,12553,100049,1000033\), the two integral discrepancies were at most \(3.9\times10^{-16}\), and the direct rectangle discrepancy at most \(1.1\times10^{-12}\). The selected receiver sizes were \(1,4,13,42\). For the three sets with at least four sites, the measured normalized distinct means in (6) were approximately \(-0.114,-0.0562,-0.00233\), respectively. These finite samples exercise the flattening identities and report the fourth-moment split at the chosen cutoffs.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-flat-fourth-check.py --primes 997 12553 100049 1000033
~~~
