# R221 direct static signed-defect test

The question is `cand:static-signed-defect`. Take primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), and \(T=\lceil n^{1/3}\rceil\). Write \(U_\sigma=\ker P_{-\sigma}\) in the even Fourier spectrum, where \(P_\sigma=(I-J+\sigma K)/2\), \(J=\mathbf1\mathbf1^{\mathsf T}/n\), and \(K\\) is the Paley multiplier. Let \(\mathcal C_\sigma\) be the nonnegative vectors in this sector with mass \(\sqrt n\). Write \(r_\sigma=\max_{u\in\mathcal C_\sigma}u_0=\vartheta_\sigma/\sqrt n\). The two actual uncapped endpoints satisfy \(r_+r_-=1\) and \(r_\sigma\asymp1\). See the [Fourier LP](fourier.md) and the [R220 audit](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate).

For \(d>0\) set \(a=r_\sigma-d/\sqrt T\) and minimize
\[
F_{p,\sigma}(d)=\sqrt n\min_v\|(v_{\rm bulk})_-\|_2^2,
\qquad v\in U_{-\sigma},\quad v_0=1,\quad
\sqrt n\,\operatorname{mean}(v)=a.
\]
The root coordinate is indexed by zero and all norms below are counting norms. The eventual range \(0<a<r_\sigma\) is understood. This is a coordinator derivation and numerical check. Independent mathematical review is pending.

## Recheck of the direct criterion

For \(t>0\) set \(R_\sigma(t)=\max_{u\in\mathcal C_\sigma}(u_0-\|u_{\rm bulk}\|^2/t)\). The uniform spectrum gives strict feasibility relative to the sector and mass constraints. The Lagrange multipliers for those constraints fill \(U_{-\sigma}\). Maximizing over the nonnegative orthant gives the root constraint \(v_0\ge1\), the mean term and the bulk penalty \(t\|(v_{\rm bulk})_-\|^2/4\). At \(t=T\) the Jacobi feasible rows have normalized root bounded below and bounded bulk energy, so \(R_\sigma(T)>0\) eventually. Dividing a dual vector by \(v_0>1\) gives a feasible dual vector and bounds its new objective by the old positive objective divided by \(v_0\). Thus the dual can use \(v_0=1\), yielding
\[
\sqrt T[r_\sigma-R_\sigma(T)]
=\sup_{d\ge0}\left[d-\frac{T^{3/2}}{4\sqrt n}F_{p,\sigma}(d)\right].
\]
The slice at \(d=0\) admits a nonnegative opposite optimizer rescaled to root one. The slices at \(d<0\) contribute at most zero. Convexity and \(F(0)=0\) make \(F(d)/d\) nondecreasing on \(d>0\). If \(F(d_0)\to\infty\) at each fixed \(d_0>0\), the supremum is at most \(d_0\) eventually. Conversely, suppose the supremum tends to zero and \(F(D)\le M\) at some fixed \(D>0\) on a subsequence. Use square-root convexity at smaller fixed offsets. The triangle inequality applied to affine interpolants gives \(\sqrt{F(d)}\le (d/D)\sqrt{F(D)}\) for \(0<d<D\). Choosing a fixed sufficiently small \(d\) makes the bracket at least \(d/2\). This proves the equivalence sign by sign.

For a pair of cone rows the cross pairing is one, so the square distance is the sum of the two squared norms minus two. Each row has norm at least one. The root product gap is comparable to the sum of the two individual shortfalls since \(r_+r_-=1\) and both endpoints are bounded above and below. Also \(\sqrt T\sim n^{1/6}\). It follows that \(\mathcal E_p(8T)=o(n^{1/6})\) is equivalent to these two regularized endpoint gaps being \(o(T^{-1/2})\). Therefore the [signed-defect formulation](../coordination/roadmaps/optimal-pair-uncapping-signed-defect.md) is valid at the stated scale.

## A necessary constraint on the actual contact

The minimum defining \(F(d)\) is attained. The polyhedron of nonnegative majorants of \(-v_{\rm bulk}\) is a linear projection of a polyhedron, hence closed. Minimizing its squared norm gives a unique majorant \(b=(v_{\rm bulk})_-\), extended by zero at the root. Stationarity on the affine slice gives \(b+\gamma e_0\in U_\sigma\). For example, \(P_{-\sigma}b\) is proportional to \(P_{-\sigma}e_0\), since \(b\) is orthogonal to the tangent space. Pairing with \(v\) gives
\[
\gamma-\|b\|^2=(a/\sqrt n)(\gamma+\|b\|_1).
\]
As \(F(d)>0\), this implies \(\gamma>0\). Normalize \(b+\gamma e_0\) to a row \(u\in\mathcal C_\sigma\), put \(x=u_0\), \(E=\|u_{\rm bulk}\|^2\), and write \(b=m u_{\rm bulk}\). Then \(m>0\) and \(mE=x-a\). This agrees with the [contact formula](../coordination/roadmaps/signed-defect-contact-profile.md#the-exact-contact-spectrum), which uses the row \(Y=\sqrt n\,v\).

Let \(q=(v_{\rm bulk})_+\) also be extended by zero to the root. Translation of \(u\) preserves its full real sign sector and mass. The complementary pairing therefore equals \(a\) at every translate, even when the translate is not even. With \(u^{(h)}_i=u_{i-h}\), expanding \(v=e_0+q-mu_{\rm bulk}\) gives
\[
\langle q,u^{(h)}\rangle=(1+mx)(x-u_h)-\frac m2\|u-u^{(h)}\|^2.
\tag{1}
\]
Here evenness gives \(u_{-h}=u_h\), and \(a=x-mE\) fixes the constant. Consequently \(u_h\le x\) at every \(h\), its ties with the root are exactly its periods, and every near-tie gives the uniform quantitative estimate
\[
\frac12\|u-u^{(h)}\|^2\le (m^{-1}+x)(x-u_h).
\]
This controls frequencies with height close to \(x\). Wide collections of heights vanishing with \(p\) can still carry critical bulk energy.

## What a bounded defect forces off the diagonal

Suppose \(F_{p,\sigma}(d)\le M^2\) on a subsequence, with \(M>0\) fixed. This part uses any admissible \(v\) achieving that bound and any row \(u\in\mathcal C_\sigma\) with \(r_\sigma-u_0\le d/(2\sqrt T)\). Set \(b=(v_{\rm bulk})_-\). Then \(\|b\|\le M n^{-1/4}\), and complementarity gives
\[
\langle u_{\rm bulk},b\rangle\ge u_0-a\ge d/(2\sqrt T).
\]
Choose fixed \(\lambda,\beta>0\), and define
\[
w=(u_{\rm bulk}-\lambda n^{-1/3})_+,\qquad
c=(b-\beta n^{-2/3})_+,
\]
both zero at the root. The clipped part of \(u\) has squared norm at most \(u_0^2+\lambda n^{1/6}\), since \(\|u\|_1=\sqrt n\). In particular \(\|P_{-\sigma}w\|\le u_0+\sqrt\lambda n^{1/12}\). Removing the low part of \(b\) from the pairing costs at most \(\beta n^{-1/6}\). Since \(\|Jw\|\le1\) and \(\|c\|\le M n^{-1/4}\), the sector identity gives
\[
\begin{split}
\langle \sigma Kw,c\rangle
&=\langle w,c\rangle-\langle Jw,c\rangle
    -2\langle P_{-\sigma}w,c\rangle\\
&\ge (d/2-3M\sqrt\lambda-\beta-o(1))n^{-1/6}.
\end{split}
\tag{2}
\]
Choose \(\lambda,\beta\) so that the constant is positive. The supports have sizes at most \(n^{5/6}/\lambda\) and \(M^2 n^{5/6}/\beta^2\), respectively.

The same lower scale can be retained on disjoint even supports. An optional simultaneous deletion of any set of ordered pairs of maximum row and column degree \(D=o(n^{1/3})\) costs \(O(Dn^{-1/2})=o(n^{-1/6})\). Indeed \(|K_{ij}|\le\sqrt p/n\), \(\|w\|\le O(n^{1/4})\) and \(\|c\|\le M n^{-1/4}\). For the bound on \(w\), average the two opposite translations of \(u\) to test every \(u_i\le r_\sigma\) against the actual endpoint. Add all pairs \(i=\pm j\) to the deletion list. Color each inversion orbit with one of two colors independently and keep \(w\) on the first color and \(c\) on the second. Each surviving term has probability \(1/4\) of being retained, so some split retains a positive constant times \(n^{-1/6}\) in the signed sum. The statement holds for the same actual weights on the selected disjoint sets.

## An obstruction to using just the cut sizes and disjointness

Even on the genuine prime multiplier one cannot bound every such two-support signed test by \(o(n^{-1/6})\) from its pointwise weights and sizes alone. For an explicit existence argument, take a set \(A\) of \(k\asymp\sqrt n\) nontrivial two-element inversion orbits and let \(g_j=e_j+e_{-j}\) denote their indicators. Choose \(k\le\sqrt n/2\). For independent signs \(\epsilon_j\), set \(Z=K\sum_{j\in A}\epsilon_j g_j\). The variance \(S_i=\sum_{j\in A}|(Kg_j)_i|^2\) is \(O(k/n)\) uniformly. Its sum over \(i\) is \(k(2-4/n)\), since \(K^2=I-J\). Remove the input orbits and the self-inverse coordinates. The removed variance is \(O(k^2/n)=O(1)\). The fourth-moment bound \(\mathbb E|Z_i|^4\le3S_i^2\) and interpolation give \(\mathbb E|Z_i|\ge\sqrt{S_i/3}\). Summing and using the uniform variance cap gives some sign choice with exterior \(\ell^1\) norm \(\gg\sqrt{kn}\asymp n^{3/4}\).

Split the signed input into its two nonnegative indicator parts. One part \(w'\) has exterior \(\ell^1\) output \(\gg n^{3/4}\). Since \(K\mathbf1=0\) and the omitted \(O(\sqrt n)\) sites have uniformly \(O(1)\) output by coherence, the positive and negative exterior outputs each have first mass \(\gg n^{3/4}\). For either \(\sigma\) retain the largest \(O(n^{5/6})\) positive values of \(\sigma Kw'\) on whole two-element inversion orbits, or all positive values if fewer occur. This retains \(\gg n^{7/12}\) first mass. Let \(c'\) be \(n^{-2/3}\) on those orbits and zero elsewhere. Then \(w',c'\) are even, nonnegative and disjoint, \(\|w'\|_1\le\sqrt n\), \(\|c'\|\ll n^{-1/4}\), and
\[
\langle\sigma Kw',c'\rangle\gg n^{-1/12}.
\]
At the same norm scales the optional sparse pair deletions in (2) leave this example above the critical scale too. The constructed rows satisfy the size, disjointness and amplitude constraints of the cut test. The actual cone and affine constraints supply additional structure, including the bound on the forbidden sector of the clipped primal row. The construction therefore obstructs a generic estimate based on the cut constraints alone.

## Status and checks

The missing step in this direct argument is a saving at the \(n^{-1/6}\) scale for the genuine signed interaction in (2), using the sector constraint and the fact that \(b\) comes from the pinned opposite affine row at the actual endpoint. Formula (1) gives one additional constraint for the minimizing contact. The elementary \(L^2\) operator bound, the individual-entry bound, and cut sizes with disjointness do not supply that saving. Neither bilateral divergence nor a bounded-defect subsequence of eligible primes is proved.

For a numerical algebra check I reused the [existing solver](paley-signed-defect-profile.py) with 8,192 steps and the midpoints of the existing certified endpoint intervals at \(d=1/2\). The contact proportionality and (1) were checked for both signs at \(p=997,22769\). The largest relative error in \(b=m u_{\rm bulk}\) was \(4.1\cdot10^{-8}\), and the largest absolute error in (1) was \(2.4\cdot10^{-9}\) to the displayed precision. These are floating-point checks of the identities with approximate contacts. The conclusions above follow from the algebra and do not use the finite values.
