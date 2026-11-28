# Relative frequency classes in the terminal mixed fourth moment

The terminal mixed moment factors at each relative frequency into two complete two-column sums. Completing the frequency coincidences works in each class separately. On arbitrary disjoint flat sets of the required size, summing the absolute values of the remaining classes can exceed the critical scale by order \(\sqrt T\). The deductions await independent review.

## The two factors in a relative frequency class

Use \(p\equiv1\bmod4\), \(Q=(\mathbf F_p^\times)^2\), \(n=|Q|\asymp T^3\), and \(\kappa(z)=\chi(1-z)\). The [terminal mixed test](delayed-window-terminal-flat-fourth.md#four-disjoint-sparse-samples-with-one-common-plateau) uses four disjoint sets \(S_j\subset\widehat Q\) of size \(\asymp \sqrt T\) inside the actual high-credit band. Its physical quartets may omit all nonzero translation-invariant relations with coefficients bounded by \(J\ge1\), in the range specified there. Write \(\mathcal A_J\) for the physical quartets surviving this cut in the whole group. In particular

\[
 i_1-i_3\ne \pm(i_2-i_4).
 \tag{1}
\]

Here the character group is written additively in relations. The complete phase sum for \(n^2m_4\) has \(z_1z_2=z_3z_4\). Put \(r=z_1/z_3=z_4/z_2\) and \((z_1,z_2,z_3,z_4)=(rt,u,t,ru)\). For characters \(i,j\) put

\[
 A_{ij}(r)=\sum_{t\in Q}\kappa(rt)\kappa(t)\overline{i(rt)}j(t),\qquad
 B_{\mathbf i}(r)= A_{i_1 i_3}(r)\overline{A_{i_4 i_2}(r)}.
 \tag{2}
\]

Then \(B_{\mathbf i}(r)\) is the entire raw sum in class \(r\). The [complete two-column bound](delayed-window-passage-receiver-static-diagonals.md#the-complete-multiplier-on-each-physical-offset) gives \(|A_{ij}(r)|\ll\sqrt p\) for \(r\ne1\). Write \(B^\circ_{\mathbf i}(r)\) for the same sum with all four positional inversion orbits distinct.

## Completing the frequency coincidences in each class

For \(r^2\ne1\) and \(\mathbf i\in\mathcal A_J\), one has the uniform bound

\[
 B^\circ_{\mathbf i}(r)=B_{\mathbf i}(r)+O(\sqrt p).
 \tag{3}
\]

An inverse match inside either of the pairs \((rt,t)\) and \((u,ru)\) fixes \(t\) or \(u\) to at most two possibilities. The other pair still sums to \(O(\sqrt p)\) by (2). An equality inside either pair is impossible at these \(r\). A match across the two pairs has the form \(r^b u=(r^a t)^\sigma\), where \(a,b\in\{0,1\}\) and \(\sigma\in\{1,-1\}\). The matched sign product is a square and excludes at most one value of \(t\). After using \(\kappa(z^{-1})=\kappa(z)\), the remaining sign product is

\[
 \kappa(r^{1-a}t)\kappa(r^{a+\sigma(1-2b)}t).
\]

If the two multipliers differ, the same complete two-column bound applies, after rescaling \(t\). If they agree, the remaining signs square too. The phase in \(t\) is a nontrivial character by (1), since its exponent is \(-i_1+i_3+\sigma(-i_2+i_4)\). The complete sum then vanishes up to the at most two omitted values. Intersecting two different constraints either leaves \(O(1)\) pairs \((t,u)\), gives the empty set, or repeats the same cross-pair equation. For two cross-pair equations this follows because both have the form \(u=c t^{\pm1}\). Inclusion–exclusion proves (3). At \(r=-1\), the same list of constraints and the trivial bound on a single constrained sum give \(B^\circ_{\mathbf i}(-1)=O(p)\). At \(r=1\) the positional-distinct sum vanishes.

Thus \(|B^\circ_{\mathbf i}(r)|\ll p\) uniformly. For the actual four sparse sets, any \(o(\sqrt p)\) entire relative frequency classes may be removed from the mixed moment at subcritical cost. In fact the normalized signed sum uses the factor \(\sqrt p/(n^2s^4)\) when the sets have common size \(s\), and each class before normalization costs \(O(p s^4)\).

The complete estimate also holds with a Mellin twist in \(r\). Multiplication by \(\overline{\omega(r)}\) for \(\omega\in\widehat Q\) translates \(i_1,i_3\) by \(\omega\), with \(i_2,i_4\) fixed. By (1) this creates at most one repeated pair of physical centers. The independent-angle term in the [four-shift comparison](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) still vanishes because there is a singleton. The total correction from (3) and the self-inverse classes is \(O(n^{3/2})\). Hence

\[
 \sup_{\omega\in\widehat Q}
 \left|\sum_{r\in Q}B^\circ_{\mathbf i}(r)\overline{\omega(r)}\right|
 \ll n^{3/2}\qquad(\mathbf i\in\mathcal A_J).
 \tag{4}
\]

Summing (4) with absolute weights over the physical quartets gives the critical scale.

## Absolute summation over the classes can lose a factor \(\sqrt T\)

The following construction concerns arbitrary flat sets on the genuine prime kernel. It uses \(J^4=o(n)\), which includes the short physical cuts in the terminal test. For each \(r^2\ne1\), orthogonality in the physical difference \(j-i\) gives

\[
 \sum_{i,j}|A_{ij}(r)|^2=n^2(n-2),\qquad
 \sum_{\mathbf i}|B_{\mathbf i}(r)|^2=n^4(n-2)^2.
 \tag{5}
\]

The factor \(n-2\) counts the nonzero products \(\kappa(rt)\kappa(t)\). The \(O(J^4n^3)\) removed physical tuples cost \(O(J^4n^5)=o(n^6)\) in the second sum, by the pointwise bound \(|B_{\mathbf i}|\ll n\). On the remaining tuples, (3) changes the square root of the sum by at most \(O(n^{5/2})\) by the triangle inequality. Consequently

\[
 \sum_{\mathbf i\in\mathcal A_J}|B^\circ_{\mathbf i}(r)|^2\asymp n^6 .
 \tag{6}
\]

Choose four uniformly random disjoint sets \(U_j\subset\widehat Q\) of size \(s\asymp\sqrt T\). For each \(r\) write \(Y_r\) for the sum in (6) restricted to \(U_1\times\cdots\times U_4\). A distinct quartet has inclusion probability \(s^4/(n)_4\). Thus \(\mathbb E Y_r\gg n^2 s^4\), while \(Y_r\ll n^2s^4\) deterministically. In particular \(\mathbb E\sqrt{Y_r}\gg n s^2\).

Independently mark each \(U_j\) by iid signs of mean zero and let \(Z_r\) be its mixed sum of \(B^\circ_{\mathbf i}(r)\), with the product of the four marks. Conditional on the sets, \(\mathbb E|Z_r|^2=Y_r\) and \(\mathbb E|Z_r|^4\le 3^4Y_r^2\). For the latter, the fourth moment of a linear sign sum is at most three times the square of its squared coefficient norm. Apply this successively in the four independent sets and use the triangle inequality for the second norm of the conditional squared sum. Interpolation gives \(\mathbb E|Z_r|\gg\sqrt{Y_r}\). Each sign on each \(U_j\) occurs between \(s/4\) and \(3s/4\) times except on an event of probability \(O(1/s)\), by the binomial variance. By Cauchy–Schwarz the exceptional event removes \(O(s^{-1/2}\sqrt{Y_r})\) from \(\mathbb E|Z_r|\).

Sum over \(r^2\ne1\) and average over the support sets. There is a balanced choice of signs and sets with \(\sum_r|Z_r|\gg n^2s^2\). Expand this signed sum into the sixteen patterns of sign subsets. The triangle inequality implies that for at least one pattern the four unweighted, disjoint sign subsets \(S_j\) of sizes \(\asymp s\) have

\[
 \sum_{r^2\ne1}
 \left|\sum_{\substack{i_j\in S_j\\\mathbf i\in\mathcal A_J}} B^\circ_{\mathbf i}(r)\right|
 \gg n^2s^2.
 \tag{7}
\]

The critical scale of the original signed total is \(n^{3/2}s^4\) before normalization, so (7) is larger by \(\sqrt n/s^2\asymp\sqrt T\). The inequality survives deletion of any \(o(n/s^2)\) relative frequency classes, by the pointwise class cap. The support sets in this construction are arbitrary and the inequality concerns the moduli of the completed class sums. The remaining goal in this approach is cancellation across the relative frequency classes with the signed sums and the original terminal high-credit supports.

## Finite replay

The [checker](../../research/paley-delayed-terminal-fourth-ratios-check.py) directly enumerates the raw relative frequency classes for three prescribed physical quartets at each of \(p=29,37,41,97,229\). It checks (2), the eight oriented cross-pair completions in each class, the exact squared column sum (5), and the shift of two centers under a Mellin twist. The unnormalized factorization discrepancy was below \(1.4\times10^{-12}\), and the normalized moment and relative squared-sum discrepancies were below \(4.0\times10^{-16}\). The absolute-mass construction (7) uses the uniform estimates and the sign argument above.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-terminal-fourth-ratios-check.py
~~~
