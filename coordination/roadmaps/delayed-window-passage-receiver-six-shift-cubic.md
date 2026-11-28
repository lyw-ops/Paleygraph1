# Six-shift cancellation in the original cubic comparison

The signed cubic against the actual two-block displacement admits a stronger deletion bound from the sixth moment. The remaining critical score forces a signed contribution from six distinct receiver centers in a complete moment with receiver weights. The deductions await independent review.

## A larger deletion bound for the same-position score

Keep the [actual original-position cubic](delayed-window-passage-receiver-unaveraged-cubic.md#a-signed-cubic-from-the-linear-comparison), including its positive-floor lag, two blocks, full original credit, inverse probe \(g\), fixed mask and signed row \(\omega\). Thus \(R=T^{1/4}\), \(n=(p-1)/2\asymp T^3\), \(\|g\|_1\ll\beta T\), \(\|g\|\ll R\), \(\|g\|_\infty\ll R^{-1}\), \(\|omega\|\ll T^{-5/4}\), and \(\|omega\|_1=O(1)\). With \(h=Kg\), the retained score satisfies \(-\langle h^3,\omega\rangle\gg T^{-3}\). The repeated-center terms already cost \(O(T^{-7/2})\) in this normalization.

Write \(k_i(x)=\sqrt n K_{x,i}\). For a set \(\mathcal A\) of ordered triples of distinct centers and any real coefficients \(q_{ijk}\) on it, the [prime fixed-degree Jacobi moment comparison](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts) gives
\[
 \left(\frac1n\sum_x\left|\sum_{(i,j,k)\in\mathcal A}q_{ijk}k_i(x)k_j(x)k_k(x)\right|^2\right)^{1/2}
 \ll \|q\|_2+p^{-1/4}\|q\|_1.                                  \tag{1}
\]
In the independent-angle moment, the two unordered triples must agree for a nonzero contribution. This gives at most a fixed permutation factor times \(\|q\|_2^2\). The complete six-shift bound gives the remaining squared cost \(O(p^{-1/2}\|q\|_1^2)\), including when the two triples share one or two centers. All moments are over the original prime character group.

Apply (1) with \(q_{ijk}=g_i g_j g_k\), and put \(A_{\mathcal A}=\sum_{\mathcal A}|g_i g_j g_k|\). If \(X_{\mathcal A}=\sum_{\mathcal A}g_i g_j g_k K_{\cdot,i}K_{\cdot,j}K_{\cdot,k}\), then
\[
 |\langle X_{\mathcal A},\omega\rangle|
 \ll \frac{\|\omega\|}{n}\left(R^3+p^{-1/4}A_{\mathcal A}\right)
 =O(T^{-7/2}+T^{-5}A_{\mathcal A}).                               \tag{2}
\]
Consequently any family of absolute weight \(o(T^2)\) can be erased. The entrywise bound used in the linear-to-cubic reduction gives a budget of \(o(T^{3/2})\). The height cap on \(g\) makes any \(o(T^{11/4})\) ordered triples removable by (2).

For translation-invariant integer relations among the three centers with coefficient bound \(J\), the [weighted relation count](delayed-window-passage-receiver-unaveraged-cubic.md#distinct-triples-and-short-relations) gives \(A_{\mathcal A}\ll J^3\beta T^{3/2}\). Thus (2) permits \(J^3\beta=o(T^{1/2})\). At \(\beta\asymp T^{-1/4}\) this removes every such relation with \(J=o(T^{1/4})\).

There is also a global cutoff on the actual signed source coefficients. For distinct ordered triples put
\[
 D_{ijk}=\sum_x\omega(x)k_i(x)k_j(x)k_k(x).
\]
If \(d(u)\) coefficients exceed \(u\) in absolute value, sum them with their actual signs and use (1). Because \(\sqrt n\|\omega\|\ll R\),
\[
 u d(u)\ll R\big(\sqrt{d(u)}+p^{-1/4}d(u)\big).
\]
For \(u\ge\lambda=C R p^{-1/4}\) and sufficiently large fixed \(C\), this implies \(d(u)\ll R^2/u^2\). Their total absolute coefficient mass above \(\lambda\) is \(O(Rp^{1/4})\) by integration. Its score with the actual receiver is at most \(O(n^{-3/2}R^{-3}\cdot Rp^{1/4})=O(T^{-17/4})\). Thus the retained same-position score can use only \(|D_{ijk}|=O(T^{-1/2})\), even when the omitted set is chosen using the two actual means.

## A complete moment on six distinct centers

Let \(\mathcal T\) retain the triples after these deletions, and keep \(X_{\mathcal T}\). Any additional family allowed by (2) can be deleted simultaneously. From the resulting score and Cauchy–Schwarz,
\[
 \|X_{\mathcal T}\|^2\gg T^{-7/2}.
\]
For \(\mathbf i=(i_1,i_2,i_3)\in\mathcal T\) put \(a_{\mathbf i}=\prod_{r=1}^3 g_{i_r}\). Expansion gives
\[
 n^2\|X_{\mathcal T}\|^2
 =\sum_{\mathbf i,\mathbf j\in\mathcal T}
     a_{\mathbf i}a_{\mathbf j}
     \frac1n\sum_x\prod_{r=1}^3 k_{i_r}(x)k_{j_r}(x)
 \gg T^{5/2}.                                                     \tag{3}
\]
If the triples share a center, their total absolute weight is at most \(9\|g\|^2\|g\|_1^4\) by fixing the match. The independent-angle contribution requires equality of the unordered triples and costs \(O(\|g\|^6)\). Hence the overlapping pairs in (3) cost at most \(O(T^{3/2}+\beta^4 T^3)\), subcritical for \(\beta=o(T^{-1/8})\). In particular a critical cubic in the thinnest range requires a positive complete six-shift sum over disjoint triples of order \(T^{5/2}\). The actual signed source has been used to select \(\mathcal T\) and establish the lower bound. Every summand of the remaining estimate is a complete prime moment weighted only by the retained receiver triples.

One can also erase pairs of disjoint triples satisfying a translation-invariant integer relation among their six centers with coefficient bound \(L\). For each of the \(O(L^5)\) relations, sum over two coordinates with nonzero coefficients by Cauchy–Schwarz on their pushforwards and fix the other four. This costs \(O(L\|g\|^2\|g\|_1^4)\) in absolute weight. Since all six centers are distinct, the independent moment vanishes, and the error per moment is \(O(p^{-1/2})\). The total deletion in (3) is \(O(L^6\beta^4 T^3)\), which is \(o(T^{5/2})\) when \(L^6\beta^4=o(T^{-1/2})\). At \(\beta\asymp T^{-1/4}\) this includes \(L=o(T^{1/12})\). The termwise bound still allows order \(T^3\) on the unrestricted disjoint six-center sum in that range.

## Scale of individual six-center moments

For an ordered sextuple \(\mathbf i\) of the entire physical group write \(m_6(\mathbf i)=n^{-1}\sum_x\prod_{r=1}^6k_{i_r}(x)\). The exact row Gram \(\sum_j k_j(x)k_j(y)=n\mathbf1_{x=y}-1\) gives
\[
 \sum_{\mathbf i} m_6(\mathbf i)^2
 =\frac{(n-1)^6+n-1}{n}.                                         \tag{4}
\]
The repeated sextuples with nonzero independent moment number \(O(n^3)\). The other repeated sextuples number \(O(n^5)\) and have squared moment \(O(1/n)\). Removing the repeated sextuples therefore costs \(O(n^4)\) in (4). There are \(O(L^6 n^5)\) sextuples with the short relations above, by fixing the first five free coordinates and bounding the size of the fiber of the remaining coefficient by \(L\). This count applies by choosing a coordinate with nonzero coefficient for each relation. The distinct ones among them cost \(O(L^6 n^4)\) in (4). If \(L^6=o(n)\), the remaining unweighted family has root mean square \((1+o(1))/\sqrt n\).

The total signed sum of all moments is zero because \(K\mathbf1=0\). The deleted family's absolute sum is \(O(n^3+(1+L^6)n^{9/2})\), so the surviving normalized moments \(\sqrt n m_6\) have mean \(o(1)\), second moment \(1+o(1)\), and bounded maximum absolute value. Both signs occur at magnitude \(\gg n^{-1/2}\) on positive fractions of the geometric family. A better uniform termwise bound on this family is therefore ruled out. The signed weighted estimate in (3), with the actual receiver and its selected triples, remains open, as does the first credited tail.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-six-shift-cubic-check.py) uses one inverse probe and two actual three-time blocks. It compares the complete moment Gram to the independent-angle diagonal envelope and splits the squared cubic into pairs of triples with shared or disjoint centers. Inclusion–exclusion in the receiver centers independently verifies the shared-center term. It also checks the same-position coefficient reconstruction. Both settings at \(p=997,12553,100049\) passed with absolute squared-energy identity residual below \(1.2\times10^{-19}\). The measured disjoint sum at \(p=100049\) was about \(3.24\times10^{-13}\) in the default setting and \(-2.91\times10^{-13}\) in the second. These floating-point checks exercise the identities on small finite pieces of the receiver. The lower bound for the disjoint part requires the asymptotic critical margin in (3).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-six-shift-cubic-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-six-shift-cubic-check.py --primes 997 12553 100049 \
  --centers 7 --height-factor .04 --block 2 --credit-cap 1
~~~
