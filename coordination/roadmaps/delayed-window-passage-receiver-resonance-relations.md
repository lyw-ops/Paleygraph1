# Removing bounded-degree frequency relations at the common product

In the smallest first-norm range, the complete weighted sixth moment retains its critical lower bound after deleting any set of \(o(T)\) common products and any relation of maximum degree \(o(\sqrt T)\) between individual frequencies on opposite sides of the resonance. The relation may depend on the common product and on the actual data. The deductions await independent review.

## Conditioning on the common product

Keep the [actual receiver and the selected triples](delayed-window-passage-receiver-double-distinct-sixth.md#the-actual-comparison-and-an-array-estimate). In particular \(R=T^{1/4}\), \(n\asymp T^3\), \(\beta\asymp T^{-1/4}\), \(A=\|g\|_1=O(T^{3/4})\), \(\|g\|=O(R)\), and the actual cubic \(X\) on the family \(\mathcal T\) satisfies \(\|X\|^2\gg T^{-7/2}\). The Fourier expansion uses \(\kappa(z)=\chi(1-z)\) on the group \(Q\). Write \(d=z_1z_2z_3=w_1w_2w_3\) for the common product of the two triples.

For a Hilbert-valued coefficient array \(q\) as in the [preceding reduction](delayed-window-passage-receiver-double-distinct-sixth.md#the-actual-comparison-and-an-array-estimate), take the cubic with all three inversion orbits distinct inside its positional triple. For a nonempty slot set \(I\subseteq\{1,2,3\}\) and specified values \(\mathbf z_I\), let \(F_{q,I}(d,\mathbf z_I)\) be the unitary physical Fourier coefficient at \(d\) of the cubic restricted to those values. Equivalently, it is the sum over the compatible positional triples having product \(d\), including the factor \(n^{-5/2}\). The [slice bounds](delayed-window-passage-receiver-double-distinct-sixth.md#positional-collisions-between-the-two-triples) and Parseval give

\[
 \sum_{d,\mathbf z_I}\|F_{q,I}(d,\mathbf z_I)\|^2\ll
 \begin{cases}
 T^{-4},& |I|=1,\\
 T^{-9/2},& |I|=2,3 .
 \end{cases}                                                     \tag{1}
\]

These bounds hold for all such arrays, independently of the Hilbert dimension. When all three slots are specified, the slice vanishes unless their product is \(d\).

## Relations across the two triples

For each \(d\) and slot pair \((a,b)\), let \(E_{d,ab}\subseteq Q\times Q\) be a relation with all row and column degrees at most \(D\). Consider the signed energy of terms for which \((z_a,w_b)\in E_{d,ab}\) for at least one of the nine slot pairs. First allow any physical labels in the two triples and retain distinct inversion orbits within each positional triple.

For a nonempty set of enforced slot pairs, let \(I,J\) be the incident slots in the two triples and put \(k=|I|\), \(\ell=|J|\). At fixed \(d\), the intersection belongs to a bipartite graph on the specified tuples \(\mathbf z_I,\mathbf w_J\). From a fixed left tuple, each active right slot has at most \(D\) choices by any one of its incident edges. For \(\ell=3\), the last slot is determined by the product once two are specified. Thus the graph has row degree at most \(D^{\min(\ell,2)}\) and column degree at most \(D^{\min(k,2)}\). By Cauchy–Schwarz on its edges, its sum of inner products of the two slices is at most

\[
 D^{(\min(k,2)+\min(\ell,2))/2}
 \left(\sum_{\mathbf z_I}\|F_{q,I}(d,\mathbf z_I)\|^2\right)^{1/2}
 \left(\sum_{\mathbf w_J}\|F_{q',J}(d,\mathbf w_J)\|^2\right)^{1/2}.\tag{2}
\]

The same argument applies with any restriction on \(d\). Sum in \(d\) by Cauchy–Schwarz and use (1). The costs are \(O(DT^{-4})\) when \(k=\ell=1\), \(O(D^{3/2}T^{-17/4})\) when one of the sizes is one and the other is larger, and \(O(D^2T^{-9/2})\) when both are larger. Inclusion–exclusion over the nine slot pairs therefore costs \(O(DT^{-4})\) for \(1\le D\le\sqrt T\). This includes intersections with several relation edges incident to the same slot. The common product condition in the degree count is what gives this bound through \(D=\sqrt T\).

## The simultaneous restriction with the actual weights

The preceding estimate holds inside any prescribed matching of physical slots across the triples. In fact, group the matched physical labels as a Hilbert coordinate, as in the [double-distinct deletion](delayed-window-passage-receiver-double-distinct-sixth.md#simultaneous-physical-and-positional-deletion). The inner product in (2) then enforces the matching. Inclusion–exclusion over physical matches gives the same order of error when the relation is deleted conditional on six distinct physical centers.

For completeness, the cost of first removing the overlapping physical labels remains \(O(T^{-4})\) on any subset of common products. For one prescribed matching of \(m\ge1\) physical slots, group both full cubics by the matched labels \(\lambda\). Their total squared energy on each side is \(O(n^{-2}[R^6+p^{-1/2}R^{2m} A^{6-2m}])\), by the six-shift estimate. Here the independent-angle bound uses the squared coefficient norm and the error uses the sum of the squared first norms of the groups. This last sum is at most \(\|g\|^{2m}A^{6-2m}\). The displayed error is \(O(T^{-4})\) for every \(1\le m\le3\). Orthogonal projection onto any subset of common products can only reduce the two squared norms in Cauchy–Schwarz. The same observation with the internally repeated cubic gives its previous \(O(T^{-17/4})\) cost on those modes.

Moreover, the [twisted cubic bound](delayed-window-passage-receiver-unaveraged-cubic.md#distinct-triples-and-short-relations) gives \(|\mathcal F X(d)|\ll\beta^3\) in the nonunitary convention, uniformly including \(d=1\). Removing any subset \(S\subset Q\) of common products from the full energy costs at most \(O(|S|\beta^6/n)=O(|S|T^{-9/2})\). We may include \(w_b=z_a\) and \(w_b=z_a^{-1}\) in every \(E_{d,ab}\), at an increase of at most two in degree. This enforces the earlier cross-orbit separation along with the new restrictions. On the actual fixed data the total error in counting energy is

\[
 O\big((1+D)T^{-4}+|S|T^{-9/2}\big).                             \tag{3}
\]

In particular for \(D=o(\sqrt T)\) and \(|S|=o(T)\) this is \(o(T^{-7/2})\). The normalized signed lower bound of order \(T^{5/2}\) in [equation (7)](delayed-window-passage-receiver-double-distinct-sixth.md#simultaneous-physical-and-positional-deletion) survives these simultaneous deletions. For example, with \(L=o(\sqrt T)\), it survives forbidding \(w_b/z_a=d^j\) or \(w_bz_a=d^j\) for **any** \(|j|\le L\) and any pair of opposing slots. More generally the bound allows the forbidden neighbors to be chosen using the actual coefficients, subject to the degree caps on both sides. A signed arithmetic bound for the remaining sum and the original first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-resonance-relations-check.py) enumerates the common-product pairs at \(p=29,37,41\) with two prescribed triples of physical centers and the prime Paley signs. It checks six intersection patterns, including several edges incident to one slot and graphs using all three slots on both sides. The relation uses up to four neighbors on either side and varies with \(d\). The sliced sums agreed with direct enumeration to within \(7.3\times10^{-20}\), and the claimed row and column degree bounds held in every case. The replay checks the finite grouping and degree count with prescribed centers.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-resonance-relations-check.py
~~~
