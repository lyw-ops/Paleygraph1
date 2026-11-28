# Distinct receiver centers and frequency inversion orbits in the same sixth moment

At the smallest first-norm scale, the original receiver comparison forces a complete sixth-moment contribution with six distinct physical centers and six distinct frequency inversion orbits. Completing the repeated frequency phases pays for both deletions in the same sum. The deductions await independent review.

## The actual comparison and an array estimate

Keep the [unaveraged receiver cubic](delayed-window-passage-receiver-six-shift-cubic.md#a-complete-moment-on-six-distinct-centers) with the original positive floor, actual two-block source, full credited receiver and its selected family \(\mathcal T\) of distinct-center triples. Write \(R=T^{1/4}\), \(n\asymp T^3\), and use the range \(\beta\asymp T^{-1/4}\). For its inverse probe \(g\) put \(A=\|g\|_1=O(T^{3/4})\), with \(\|g\|=O(R)\). The retained cubic is
\[
 X(x)=\sum_{\mathbf i\in\mathcal T}a_{\mathbf i}\prod_{r=1}^3K_{x,i_r},
 \qquad a_{\mathbf i}=\prod_{r=1}^3g_{i_r},\qquad
 \|X\|^2\gg T^{-7/2}.                                            \tag{1}
\]
The family can keep the earlier per-triple relation deletions with coefficient bound \(o(T^{1/4})\). We use counting norms and the physical group \(\widehat Q\), written additively. The frequency group is \(Q\), written multiplicatively. Put \(\kappa(z)=\chi(1-z)\), so \(\kappa(z^{-1})=\kappa(z)\) and \(\kappa(z)^2=1-\mathbf1_{z=1}\). Use
\[
 K_{x,i}=\frac1n\sum_{z\in Q}\kappa(z)x(z)\overline{i(z)} .         \tag{2}
\]
An inversion orbit in \(Q\) is \([z]=\{z,z^{-1}\}\), which may be a singleton.

To handle coincident physical centers across two triples, allow a finite-dimensional Hilbert-valued array \(q_{ijk}\) supported on physical triples with distinct centers and satisfying \(\|q_{ijk}\|_{\mathscr H}\le |g_i g_j g_k|\). Write \(X_q\) for its cubic. The vector version of the [six-shift bound](delayed-window-passage-receiver-six-shift-cubic.md#a-larger-deletion-bound-for-the-same-position-score) gives
\[
 \|X_q\|_{\ell^2_x(\mathscr H)}^2
 \ll n^{-2}(R^6+p^{-1/2}A^6)=O(T^{-3}).                            \tag{3}
\]
To see this, expand the squared Hilbert norm and bound each inner product of coefficients by the product of their norms. The independent-angle part pairs equal unordered triples. This argument will also be used at degree four.

## Positional collisions inside a triple

An equality in two positional slots of one cubic gives the kernel factor
\[
 \frac{1}{n^2}\sum_z\kappa(z)^2(2x-i-j)(z)
  =\frac1n\mathbf1_{2x=i+j}-\frac1{n^2}.                           \tag{4}
\]
The first part of its cubic has norm at most \(C n^{-3/2} A\|( |g|*|g|)(2\cdot)\|\), by flatness of the third column. Doubling has fibers of size at most two and Young's inequality gives \(\||g|*|g|\|\le A\|g\|\). The constant part of (4) costs \(O(n^{-2}A^3)\). For an inverse pair, the same factor is \(n^{-1}\mathbf1_{i=j}-n^{-2}\). Physical distinctness removes the first term. The overlap of the equality and inverse conditions fixes the positional value to at most two choices, also costing \(O(n^{-2}A^3)\).

For all three frequencies in one inversion orbit, write the last two as \(z^{\pm1}\) relative to the first. Each of the resulting single sums uses \(\kappa^3=\kappa\) and has the form \(n^{-2}K_{y,0}\) for a physical index \(y\) formed from \(x,i,j,k\). By flatness its counting norm is \(O(n^{-2}A^3)\), with the duplicated singleton values bounded separately. Inclusion–exclusion for the three pairs therefore bounds the entire internally repeated-orbit cubic by
\[
 O(n^{-3/2}A^2R+n^{-2}A^3)=O(T^{-11/4})                            \tag{5}
\]
in counting norm. Let \(X_q^\circ\) use three different inversion orbits within each triple. Formula (5) and (3) change any full bilinear cubic energy \(\langle X_q,X_{q'}\rangle\) by \(O(T^{-17/4})\) when both cubics are replaced by their internally distinct versions.

## Positional collisions between the two triples

First specify one positional slot in \(X_q^\circ\) and fix its value \(z\). Up to the common factor \(n^{-1}\kappa(z)x(z)\), its row is a quadratic with coefficients \(q_{ijk}\overline{i(z)}\). Before the positional restrictions on the quadratic, denote it by \(B_z(x)=\sum_{i,j,k}q_{ijk}\overline{i(z)}K_{x,j}K_{x,k}\). Orthogonality in the first physical center and the four-shift bound give
\[
 \frac1{n^2}\sum_z\|B_z\|^2
 =\frac1n\sum_i\left\|\sum_{j,k}q_{ijk}K_{\cdot,j}K_{\cdot,k}\right\|^2
 \ll n^{-2}R^2(R^4+p^{-1/2}A^4)=O(T^{-4}).                       \tag{6}
\]
For a quadratic with one frequency fixed to a value in \([z]\), the remaining counting norm is \(O(A^2R/n)\) by contraction of \(K\). For two fixed values it is \(O(A^3/n^{3/2})\). If the two quadratic frequencies share an orbit, (4) bounds the counting norm by \(O(A^2R/n+A^3/n^{3/2})\), including the inverse and singleton terms. All intersections of these restrictions either use two fixed values or are already included in this orbit-pair calculation. Summing their squared bounds with the factor \(n^{-2}\) in (6) costs \(O(A^4R^2/n^3+A^6/n^4)=O(T^{-11/2})\). Thus (6) also holds with all internal restrictions. Fixing the orbit of the specified slot gives the same total bound, since each orbit has at most two values.

With two slots specified, first leave the last positional label unrestricted. Parseval in the two fixed values and contraction of the remaining column give a total squared bound \(O(R^6/n^2)\). With those two values fixed, removing the at most four forbidden frequencies from the last positional label costs \(O(A^3/\sqrt n)\) before the first two factors \(n^{-1}\). Its squared cost summed over both values is \(O(A^6/n^3)\). Both bounds are \(O(T^{-9/2})\). For three specified slots, Parseval on the full triple coefficient array gives \(O(R^6/n^2)=O(T^{-9/2})\). Grouping the fixed values into their orbits incurs at most a constant factor in each case.

When two internally distinct triples share a positional orbit, the shared slots form a partial matching. For any prescribed matching of one, two or three slots, group the energy by the specified orbits and apply Cauchy–Schwarz across those groups. The bounds just proved give a total of \(O(T^{-4})\) for one matched slot and \(O(T^{-9/2})\) for two or three. The two arrays may have different slot orderings. Inclusion–exclusion over the nine possible matches between the two triples now costs \(O(T^{-4})\) for the entire positional overlap. Along with (5), this proves that restricting a bilinear energy of any two such arrays to six distinct positional inversion orbits changes it by \(O(T^{-4})\).

## Simultaneous physical and positional deletion

The original sum over physical pairs with some shared center costs \(O(T^{-4})\) in counting energy by the [complete sixth-moment overlap estimate](delayed-window-passage-receiver-six-shift-cubic.md#a-complete-moment-on-six-distinct-centers) in this first-norm range. To keep the positional deletion inside that physical family, fix one partial matching of the shared physical slots. Group both cubic arrays by the values of the matched centers, and take that group label as the Hilbert-space coordinate in the array estimate. For each triple, only one label is active, so its coefficient norm is at most \(\prod_r|g_{i_r}|\), on both sides. The positional deletion costs \(O(T^{-4})\) on this entire matching. Inclusion–exclusion over physical matches gives the same bound on the physical overlap family. This justifies using the two distinctness constraints together.

Inserting (2) into (1), the restricted sum in counting energy is \(n^{-5}\) times the complete sum below. Both deletion errors are \(o(T^{-7/2})\). Equivalently the required remaining phase satisfies
\[
 \boxed{\quad
 \frac1{n^3}\Re\sum_{\substack{\mathbf i,\mathbf j\in\mathcal T\\
                         \text{six distinct physical centers}}}
 a_{\mathbf i}a_{\mathbf j}
 \sum_{\substack{z_1z_2z_3=w_1w_2w_3\\
                  [z_1],[z_2],[z_3],[w_1],[w_2],[w_3]\ \text{distinct}}}
 \prod_{r=1}^3\kappa(z_r)\kappa(w_r)\,
            \overline{i_r(z_r)}j_r(w_r)
 \gg T^{5/2}.\quad}                                              \tag{7}
\]
All inner frequencies belong to \(Q\). This is a necessary bound for the original short-block cubic, with its actual receiver weights and its chosen family \(\mathcal T\). Equation (7) retains the multiplicative resonance and the full Paley sign product. A prime-uniform signed upper at this scale and the original first credited tail remain open.

## Finite replay

Run `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-delayed-passage-receiver-double-distinct-sixth-check.py` from the repository root. For \(p=29,37,41\), the script compares direct frequency enumeration against the formulas for repeated orbits within one triple, full cubic energy, orbit overlap across two triples, and deletion of shared physical centers after the orbit restriction. The maximum absolute discrepancy over these comparisons was \(3.4\times10^{-17}\). The replay uses the prime Paley kernel with prescribed probe weights on 26 physical triples per prime. It checks the finite identities; the error estimate in the proof uses the counting-norm and moment bounds above.
