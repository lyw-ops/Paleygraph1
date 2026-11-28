# A prime bound for the marked value under frequency concentration

At energies \(o(\sqrt p)\), the Paley sector and a positive marked value prevent the contact from placing nearly all its mass in a sparse set of bounded doubling. In particular, at the positive bounded-defect scale this removes the modes near unit modulus from the mixed-convolution criterion, on both signs. The proof allows a small wrong-sign component and awaits independent review.

## A projected test supported on the wrong sign

Let \(p\equiv1\bmod4\) be prime, \(Q=(\mathbb F_p^\times)^2\), \(n=|Q|\), and \(s(y)=\chi(1-y)\) on \(Q\). Use the unitary Fourier transform from the frequency group \(\widehat Q\) to \(Q\). Let \(u\ge0\) have mass \(\sqrt n\), let \(x=u_0\), \(M=\|u\|^2\), and put \(\Phi=\widehat u\), \(\mu=u/\sqrt n\). For the nominal sign \(\sigma\), set \(e=\|\mathbf1_{D_{-\sigma}}\Phi\|\). In particular \(\Phi(1)=1\).

Fix \(C\subset\widehat Q\) and a multiplier \(0\le \alpha\le1\) equal to one on \(C\). Use the operator \(P_\alpha\) on \(Q\) which acts by the multiplier \(\alpha\) in frequency coordinates. Its convolution formula and two kernel bounds are

\[
 (P_\alpha g)(y)=\sum_{a\in Q}g(ya)A(a),\qquad
 A(a)=\frac1n\sum_{i\in\widehat Q}\alpha_i\overline{i(a)},\qquad
 \Lambda=\sum_a|A(a)|,\quad \lambda=A(1)=\max_a|A(a)|.
 \tag{1}
\]

Write \(P_C\) for the orthogonal projection on \(Q\) corresponding to restriction to \(C\) in frequency coordinates. Since \(P_C P_\alpha=P_C\), for an integer \(k\ge1\) we can use the test

\[
 Z_0=P_\alpha s,\qquad Z_{j+1}=\sigma P_\alpha(s Z_j),\qquad
 w=(1-\sigma s)\sum_{j=0}^{k-1}Z_j,\qquad r=Z_k.
 \tag{2}
\]

Then \(P_C w=P_C(s-r)\) by telescoping, since \(\sigma P_C(s Z_j)=P_C Z_{j+1}\). Also \(w=0\) on \(D_\sigma\), \(|w(1)|\ll_{k,\Lambda}1\) by (1), and \(\|w\|\le2k\sqrt n\) by the contraction of \(P_\alpha\) and multiplication by \(s\). It follows that

\[
 |\langle w,\Phi\rangle|/\sqrt n\ll_{k,\Lambda}n^{-1/2}+e .
 \tag{3}
\]

## Bounds from complete character sums

For a tuple of a fixed number of multiplicative shifts \(b_j\in Q\), consider the average of \(\prod_j s(yb_j)\) over \(y\in Q\), optionally multiplied by \(i(y)\) for \(i\in\widehat Q\). If at least one shift occurs with odd multiplicity, the average is \(O(p^{-1/2})\). To see this, lift the twist to \(\mathbb F_p^\times\) and insert the square indicator. In each of the two complete sums a nonzero root of odd multiplicity gives nontrivial quadratic inertia, unaffected by the possible extra multiplicative character at zero. The Weil bound applies with a constant depending only on the number of distinct zeros, uniformly in the order of the twist. If all multiplicities are even and the twist is nontrivial on \(Q\), it sums to zero apart from the finitely many removed roots. With the trivial twist, these tuples may contribute an average of order one. [Weil, *On Some Exponential Sums*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

In the expansion of \(Z_j(y)\), the sign factors are \(s(yb_\ell)\) for the partial products \(b_\ell=a_1\cdots a_\ell\), \(1\le\ell\le j+1\). For absolute estimates on the weights, take independent steps \(a_\ell\) with probability \(|A(a)|/\Lambda\), giving an outer factor \(\Lambda^{j+1}\). Each next partial product has conditional point probabilities at most \(\lambda/\Lambda\). To estimate \(\|r\|^2/n\), expand two independent paths of length \(k+1\). If all their shifts occur an even number of times, the positions admit a matching by equal values. For any fixed matching reveal the first path and then the second, each in chronological order. Each later member of a pair must hit its already revealed value. The probability of the matching is at most \((\lambda/\Lambda)^{k+1}\). There are \(O_k(1)\) matchings. The other terms cost \(O_k(p^{-1/2})\) by the complete character bound. Thus

\[
 \|r\|/\sqrt n\ll_{k,\Lambda}\lambda^{(k+1)/2}+p^{-1/4}.
 \tag{4}
\]

For the frequency coefficients of \(w\), expand separately the \(Z_j\) and \(s Z_j\) terms. For any nontrivial twist the complete bound applies to every tuple, including the all-even tuples with the removed-root error. This proves

\[
 \left|\frac1n\sum_{y\in Q}w(y)\overline{i(y)}\right|
       \ll_{k,\Lambda}p^{-1/2}\qquad(i\ne0).
 \tag{5}
\]

At \(i=0\), an all-even tuple for \(Z_j\) has a repeated pair of partial products and one for \(s Z_j\) has a partial product equal to \(1\). Their probabilities are both \(O_k(\lambda/\Lambda)\) by the conditional point bound. Thus (5) at \(i=0\) holds with \(\lambda+p^{-1/2}\) on the right.

## The marked value and the near-unit modes

Write \(\Phi_C=P_C\Phi\), \(\Phi_{C^c}=(I-P_C)\Phi\), and \(\epsilon=\mu(C^c)\). By Plancherel and (2),

\[
 \langle s,\Phi_C\rangle
   =\langle w,\Phi\rangle-\langle w,\Phi_{C^c}\rangle
     +\langle r,\Phi_C\rangle .
\]

Equation (5) bounds the middle term after division by \(\sqrt n\) by \(O_{k,\Lambda}(\epsilon+x\lambda)\). Equations (3) and (4) bound the first and third terms. The full sign coefficient enters the marked value through \(I=J+\sigma K+2P_{-\sigma}\). In particular

\[
 x\le n^{-1/2}+|\langle s,\Phi\rangle|/\sqrt n+2e.
\]

The contribution of \(\Phi_{C^c}\) to this pairing is \(O(\epsilon)\) by the [uniform Jacobi entry bound](../../research/fourier.md#joint-distribution-on-the-even-modes). Absorb \(O_{k,\Lambda}(x\lambda)\) when \(\lambda\) is small in terms of \(k,\Lambda\). For the other values of \(\lambda\), use \(x\le\sqrt M\) in the remainder below. This proves

\[
 \boxed{\qquad
 x\ll_{k,\Lambda} \mu(C^c)+e+\sqrt M\bigl(\lambda^{(k+1)/2}+p^{-1/4}\bigr).
 \qquad} \tag{6}
\]

If \(C\) is a union of \(L\) cosets of \(H^\perp\), with \(h=|H|\), the sharp multiplier \(\alpha=\mathbf1_C\) has \(\Lambda\le L\) and \(\lambda=L/h\), by the exact Fourier kernel of each coset. In general one can use the smoother plateau

\[
 \alpha=\frac{\mathbf1_{C-C}*\mathbf1_C}{|C|},
 \qquad
 \lambda=\frac{|C-C|}{n},\qquad
 \Lambda\le\sqrt{\frac{|C-C|}{|C|}} .
 \tag{7}
\]

Here convolution on the frequency group is the unnormalized sum. The multiplier is one on \(C\) because \(i-c\in C-C\) for all \(i,c\in C\), and it is everywhere at most one. The kernel norm bound follows by Cauchy–Schwarz and Plancherel on the product of the transforms of the two indicators.

In particular, suppose \(x\ge x_*>0\), \(e=o(1)\), and \(M=o(\sqrt p)\). For \(|C-C|\le K_0|C|\) at fixed \(K_0\), the outside mass is bounded below once \(|C-C|/n\le c_{k,K_0,x_*}M^{-1/(k+1)}\). Thus this holds for every sublinear progression of length at most \(n^{1-\nu}\) with \(\nu>0\) fixed, by taking \(k\) sufficiently large and fixed. It also holds for any fixed-doubling \(C\) at that size. For the union of \(L\) cosets the same conclusion holds when \(h\ge C_{k,L,x_*}M^{1/(k+1)}\).

For \(0<\delta\ll_{k,x_*}1\), let \(B_\delta=\{y:|\Phi(y)|\ge1-\delta\}\). The distance \(\inf_{|z|=1}\|i(y)-z\|_{L^2(i\sim\mu)}=\sqrt{2(1-|\Phi(y)|)}\) is subadditive under multiplication of \(y\). Thus \(|\Phi|\ge1-j^2\delta\) on \(B_\delta^j\). Use \(j=\lfloor c_{k,x_*}/\sqrt\delta\rfloor\) with a sufficiently small fixed \(c_{k,x_*}>0\). Then \(|B_\delta^j|\ll M\) by Parseval. If the word graph generated by \(B_\delta\) has diameter at least \(j\), the disjoint one-step neighborhoods along a geodesic, centered at every third vertex before the last vertex, give \(|B_\delta|\ll M/j\). Otherwise \(H=\langle B_\delta\rangle\) is contained in \(B_\delta^j\), so averaging \(|\Phi|^2\) over \(H\) gives

\[
 \sum_{C\in\widehat Q/H^\perp}\mu(C)^2
          \ge (1-c_{k,x_*}^2)^2.
\]

Consequently one coset carries almost all the mass to a precision depending on \(c_{k,x_*}\). Equation (6) with a single coset rules this out for \(h\ge C_{k,1,x_*}M^{1/(k+1)}\) by choosing \(c_{k,x_*}\) small enough. In the remaining case \(|B_\delta|\le |H|\). Hence for \(x\ge x_*\), \(e=o(1)\), and \(M=o(\sqrt p)\),

\[
 |B_\delta|\ll_{k,x_*} \sqrt\delta\,M+M^{1/(k+1)} .
 \tag{8}
\]

The geodesic step is the [near-unit packing argument of R158](../../research/ordinary-prime-near-unit-slope-spread-158.md#from-the-near-unit-set-to-a-large-genuine-subgroup). Equation (6) supplies the contradiction directly from the marked value and the Paley signs, without a sign-constant subgroup assumption.

## Application to the mixed convolution

For an actual R221 contact \(u_t\), \(x_t\asymp1\), \(e=0\), and \(M_t=E_t+x_t^2\). In the [mixed-convolution integral](signed-defect-mixed-convolution-action.md#the-mixed-convolution-on-one-sign), each mode contributes at most one, since \(|\widehat f_t|\le\|f_t\|_1/\sqrt n\le1\). Thus the part on \(|\widehat u_t|\ge1-\delta\) is bounded by (8). At \(E_t\asymp\sqrt T\) it is \(o(\sqrt T)\) for every \(\delta\to0\), on both signs. This bound is uniform on an offset interval with uniform bounds \(E_t\asymp\sqrt T\). For \(E_t=o(\sqrt p)\) more generally, \(k=3\) and \(\delta=p^{-3/4}\) bound this part by \(O(p^{1/8})\).

In the positive bounded-defect branch, take a fixed \(d<D\) with \(F(d)\) bounded below. The [integrated lower bound](signed-defect-mixed-convolution-action.md#an-integrated-lower-bound) gives a set of offsets in \([d/100,d]\) of measure bounded below on which \(F(t)\gg1\) and \(W(t)\gg E_t\asymp\sqrt T\). On that set, choose a sufficiently small fixed \(\delta_*>0\) in (8) to make the contribution of \(|\widehat u_t|\ge1-\delta_*\) smaller than a fixed fraction of \(W(t)\). The contribution of \(|\widehat f_t|<a_* n^{-5/12}\) is at most \(a_*^2 n^{1/6}\) by counting modes, and the contribution of \(|z_\xi(t)-1|<a_*\) is at most \(a_*^2 E_t\). Taking \(a_*>0\) sufficiently small leaves order \(\sqrt T\) of mixed-convolution energy at intermediate amplitudes with \(|z_\xi(t)-1|\ge a_*\). The constants here depend on the defect bounds and on the offsets.

The coset bound also applies to the normalized nonnegative row \(u'=(e_0+q_t)/\langle j,e_0+q_t\rangle\) on the opposite nominal sign. Its mark is bounded below at fixed interior offsets on a bounded-defect subsequence, and its wrong-sign norm is at most \(O(n^{-1/4}\sqrt{F(t)})\) because \(v_t=e_0+q_t-b_t\) is in the exact opposite sector. For a choice of \(q_t\) with \(\|u'\|^2=o(\sqrt p)\), (8) also applies to this row.

The mixed-convolution bound still requires control at amplitudes away from unit modulus, as well as the possibility of energy at the \(\sqrt p\) scale. Thus the first credited tail stays open.

## Finite replay

The [checker](../../research/paley-signed-defect-coset-mark-check.py) uses the outward support reconstruction at \(p=997\), both signs and offsets \(1/2,3/4\). It checks one to three cosets with subgroup orders \(3,83,166\) at depths \(1,3\), and a smoothed progression of length \(41\) at depth \(3\). The convolution representation and telescoping in (1)–(2) had maximum absolute discrepancies below \(1.5\cdot10^{-15}\), the normalized marked pairing below \(8.1\cdot10^{-17}\). The progression has \(\lambda=81/498\) and replayed \(\Lambda\) approximately \(1.26565\). These are floating-point replays of the stated identities using the contact interval midpoints.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-coset-mark-check.py
~~~
