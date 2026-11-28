# Coset concentration at the defect offset and two small quotients

The reciprocal-count repair for a frequency coset extends to a row with a small wrong-sign projection. Applied to the actual normalized positive opposite row, it compares the coset mass directly with the offset \(d/\sqrt T\). Separately, simultaneous coset concentration of the contact and this opposite row is impossible when their frequency subgroups intersect in order two or three. The order-three exclusion uses a finite cyclotomic check. The deductions await independent review.

## Linear repair for an approximately feasible row

Use the notation of the [critical coset rounding](signed-defect-critical-coset-rounding.md#retaining-the-exactly-favorable-positional-cosets). Let \(u\ge0\) have mass \(\sqrt n\), sign error \(e=\|\mathbf1_{D_{-\sigma}}\widehat u\|\), and outside mass \(\epsilon=\|u\mathbf1_{C^c}\|_1/\sqrt n\) on the frequency coset \(C=i_0+H^\perp\), where \(h=|H|\). Assume \(2\epsilon+e<1\). Put \(t=h/\sqrt n\). Unlike the previous rounding by sparse trigonometric polynomials, the following estimate keeps its dependence on \(t\) when \(t\) is small.

The identity coset \(H\) is exactly favorable because \(|\widehat{u\mathbf1_C}|>\epsilon+e\) there. On each positional coset \(\Omega\) put \(B_\Omega=\Omega\cap D_{-\sigma}\) and \(k_\Omega=|B_\Omega|\). Let \(v\) be obtained from \(u\mathbf1_C\) by deleting the positional cosets with \(k_\Omega>0\). As before \(v\) is real and supported in \(C\), the mass is \((1-\epsilon)\sqrt n\), and \(v\) is in \(U_\sigma\). For \(i\in C\), the product \(\overline{i(y)}\widehat{u\mathbf1_C}(y)\) is constant on each \(\Omega\). Thus

\[
 v_i-u_i=\frac h{\sqrt n}\sum_{\Omega:k_\Omega>0}
       \frac1{k_\Omega}\sum_{y\in B_\Omega}\overline{i(y)}
                       \bigl(\widehat{u\mathbf1_{C^c}}(y)-\widehat u(y)\bigr).
 \tag{1}
\]

The exact sign second moment in the previous note implies there are \(O(p/h^2)\) cosets with \(0<k_\Omega<h/4\). Consequently \(\sum_{k_\Omega>0}1/k_\Omega=O(p/h^2)\). Cauchy–Schwarz bounds the second term in (1) by \(O(e)\), including on the sparsely forbidden cosets.

For the exterior term, use the [reciprocal-count bound of R47](../../research/astra-secant-47.md#recovering-a-positive-quotient-row-from-the-exact-face). For clarity, if \(j\notin C\) and \(i\in C\), the character \(\gamma=j-i\) is nontrivial on \(H\). On a coset with \(k_\Omega>0\), the identity point is absent and

\[
 F_\Omega=\sum_{y\in\Omega}s(y),\qquad
 G_\Omega=\sum_{y\in\Omega}s(y)\gamma(y),\qquad
 k_\Omega=\frac{h-\sigma F_\Omega}{2},\quad
 \sum_{y\in B_\Omega}\gamma(y)=-\frac{\sigma}2G_\Omega.
\]

Replacing \(1/k_\Omega\) by \(2/h\) costs \(O(|F_\Omega G_\Omega|/h^2)\) on \(k_\Omega\ge h/4\) and \(O(1)\) otherwise. By Parseval on \(Q/H\), both sums of squares \(\sum_\Omega |F_\Omega|^2,\sum_\Omega |G_\Omega|^2\) are at most \(p\), using the uniform Jacobi coefficient bound on the characters of \(Q\). The main sum is \(2h^{-1}\sum_{D_{-\sigma}}\gamma(y)=O((\sqrt p+1)/h)\), by the same bound and \(\gamma\ne0\). Summing the errors gives \(O(\sqrt p/h+p/h^2)\) for the tested reciprocal sum. Expand \(\widehat{u\mathbf1_{C^c}}\) in (1) to conclude

\[
 \sup_{i\in C}|v_i-u_i|\ll \epsilon(1+t^{-1})+e.
 \tag{2}
\]

Adding \(\|v_-\|_\infty\mathbf1_C\) and renormalizing gives \(w\ge0\) in the exact sector, of mass \(\sqrt n\) and supported on \(C\). The normalized first norm of the change is bounded by \(O(\epsilon+t^{-1}\sup_C|v-u|)\), since \(|C|=n/h\). The uniform cap follows from \(u-w=\sigma K(u-w)+2P_{-\sigma}u\) and the Jacobi entry bound. Since exact monochromaticity of \(H\) gives \(h(h-1)\le n\), we have \(t\le2\). Thus

\[
 \boxed{\quad
  \|u-w\|_1/\sqrt n+\|u-w\|_\infty
       \ll \epsilon(1+t^{-2})+e/t .
 \quad} \tag{3}
\]

This applies to an unmarked \(C\) as well. At \(h\asymp\sqrt n\) the error in (3) is linear in the outside mass and wrong-sign norm. The proof for a nonzero \(e\) uses the weighted norm bound in (1), and requires no pointwise cap on the input row.

## Application to the actual positive opposite row

Fix the nominal contact sign \(\sigma\) and the offset \(d>0\), with \(\delta=d/\sqrt T\), \(a=r_\sigma-\delta\), \(v=e_0+q-b\) the minimizing opposite row, and \(F(d)=\sqrt n\|b\|^2\). Set \(U=(e_0+q)/\beta\), with \(\beta=a+\langle j,b\rangle\). Then \(U_0=1/\beta\) and its wrong-sign norm for the opposite sector is at most \(\|b\|/\beta\).

At a coset \(C\) as above, let \(\epsilon\) be the outside mass of \(U\) divided by \(\sqrt n\). The exact opposite row obtained in (3) has mark at most \(1/r_\sigma\). If \(\beta<r_\sigma\), the excess of \(1/\beta\) is \((\delta-\langle j,b\rangle)/(r_\sigma\beta)\). If \(\beta\ge r_\sigma\), then \(\delta\le\|b\|\). In particular whenever \(2\epsilon+e<1\), the two cases give

\[
 \delta\ll\epsilon(1+t^{-2})+\|b\|/t .
 \tag{4}
\]

For \(t\asymp1\), a sufficiently small outside mass \(\epsilon\le c\delta\) forces \(F(d)\gg \sqrt n\,\delta^2\asymp d^2\sqrt T\). The same conclusion holds if the condition \(2\epsilon+e<1\) fails at such small \(\epsilon\), since then \(\|b\|\gg1\) from \(e\le\|b\|/\beta\) and \(\beta\ge a\asymp1\). This is a lower bound on the defect of the actual pinned opposite row under the indicated concentration hypothesis.

For a quantitative near-unit consequence, suppose \(F(D)\) is bounded along a prime subsequence and \(d\) is in a fixed compact subinterval of \((0,D)\). Let \(B_\eta=\{y:|\widehat U(y)|\ge1-\eta\}\) for \(0<\eta<1/8\) and put \(c=|B_\eta|/\sqrt n\). The [positive part cap](signed-defect-critical-coset-rounding.md#pairing-with-the-actual-opposite-row) gives \(\|U\|^2=O(\sqrt n)\), so \(c=O(1)\). If \(c\) exceeds a sufficiently large constant times \(\sqrt\eta\), take a product length \(j\asymp 1+c^{-1}\) in the near-unit packing argument. All its products have modulus at least \(1-j^2\eta\); choosing \(j\) large enough compared to \(c^{-1}\) rules out a length-\(j\) geodesic by Parseval. Thus the generated subgroup has order at least \(c\sqrt n\), and the mean-square modulus on it gives a coset with \(\epsilon=O(\eta/c^2)\). With the constant in \(c\gg\sqrt\eta\) chosen large enough, this is in the range \(2\epsilon+e<1\) for large \(p\). Inserting \(t\ge c\) in (4) gives \(\delta\ll\eta/c^4+\|b\|/c\). The case \(c=O(\sqrt\eta)\) is covered by the first term below. Hence

\[
 \frac{|B_\eta|}{\sqrt n}
    \ll (\eta/\delta)^{1/4}+\frac{\|b\|}{\delta}.
 \tag{5}
\]

Since \(\|b\|=O(n^{-1/4})\), the second term is \(O(n^{-1/12})\) on this offset interval. In particular \(\eta=o(T^{-1/2})\) makes \(|B_\eta|=o(\sqrt n)\) on all target primes under bounded defect. For any integers \(k_p\) with \(k_p/\sqrt T\to\infty\), one can choose \(\eta=o(T^{-1/2})\) with \(k_p\eta\to\infty\). Using (5) above \(1-\eta\) and Parseval below it gives \(\sum_y|\widehat U(y)|^{2k_p}=o(\sqrt n)\).

## Exact restrictions at intersection orders two and three

Suppose both actual rows from the [previous paired construction](signed-defect-critical-coset-rounding.md#pairing-with-the-actual-opposite-row) concentrate on critical-sized cosets. Write \(H_\pm\) for the marked positional subgroups and \(h_\pm\) for their orders, \(A_\pm=H_\pm^\perp\) and \(D=A_+\cap A_-\). Let \(d_0=|D|=n/(h_+h_-)\), and \(J=H_+H_-=D^\perp\). For each sign and each frequency \(D\)-coset, the exactly rounded rows restrict, after normalization, to probability rows on \(D\). Every opposite pair of these restrictions convolves to the uniform row on \(D\). In particular, when \(d_0=2\) or \(3\), one entire rounded row is uniform on its marked coset \(A_\pm\). Indeed there is only one nontrivial inversion orbit of characters of \(D\). If some restriction has a nonzero transform on that orbit, all opposite restrictions have zero there. The equal total weights on the \(D\)-cosets make the opposite row uniform across its support.

The original marks give \(w_{+,0} w_{-,0}\to1\), so the other row is nonuniform in both cases. There are no exactly favorable nonidentity \(H_\sigma\)-cosets for sign \(\sigma\) inside \(J\): each such coset meets \(H_{-\sigma}\) at exactly one point, which has the opposite sign. This uses the trivial intersection of the positional subgroups.

More generally, let \(k_\pm\) be the clique numbers in the two quotient graphs on \(Q/H_\pm\) whose allowed differences are the exactly favorable nonidentity cosets. A quotient clique lifts to \(k_\pm h_\pm\) points with all nonzero differences of the prescribed sign. Write \(X=k_+h_+\), \(Y=k_-h_-\). Adjoining \(0\) to the positive clique gives \(X(X+1)\le n\), and the strict prime clique bound gives \(Y(Y-1)<n\) for the negative clique after nonsquare dilation. If \(k_+k_-\ge d_0\), then \(XY\ge n\), forcing \(X+1\le Y\le X\). Thus \(k_+k_-<d_0\). In particular two nonuniform rows require \(d_0\ge5\), since each needs a second exactly favorable coset. [Cochrane–Yip–Yoo, Corollary 4.6](https://arxiv.org/html/2608.02568v3#S4)

For \(d_0=2\), the nonuniform side needs a two-clique and the other has a one-clique. This contradicts the strict product bound. For \(d_0=3\), the same bound forbids a quotient triangle on either side.

At \(d_0=3\), write \(h_u,h_v\) for the uniform and nonuniform subgroup orders and let \(b\) count the exactly favorable \(H_v\)-cosets. If the uniform sign is positive, \(h_u+1\le3h_v\) and \(b h_v^2\le n+h_v\) give \(b\le8\), since \(9h_v\ge3h_u+3\). If the uniform sign is negative, the [antipodal bound](signed-defect-critical-coset-rounding.md#pairing-with-the-actual-opposite-row) gives \(h_u\le(1/\sqrt2+o(1))\sqrt n\) and the same rectangle bound gives \(b\le4\) eventually. The identity coset \(H_v\) supplies the only favorable \(H_v\)-coset in \(J\), and inversion pairs the other two \(J\)-cosets. In both cases each nonidentity \(J\)-coset contains at most three favorable \(H_v\)-cosets.

Fix such a nonidentity \(J\)-coset and choose representatives \(y_j\) of its favorable \(H_v\)-cosets. For \(i\in A_v\), let \(Z(i)=\sum_j a_j\overline{i(y_j)}\), with \(a_j=\widehat w_v(y_j)\) real by evenness. Then \(w_v(i)=(h_v/\sqrt n)(1+2\Re Z(i))\) and \(\sum_j a_j=1+o(1)\) by the mark product. On each frequency \(D\)-coset the three values are represented by \(Z,\omega Z,\omega^2 Z\), with \(\omega=e^{2\pi\mathrm i/3}\). Their nonnegativity gives pointwise

\[
 1-3|Z|^2+2\Re(Z^3)
       =\prod_{b=0}^2\bigl(1+2\Re(\omega^b Z)\bigr)\ge0 .
 \tag{6}
\]

There are no triples of representatives, allowing repetitions, with product in \(H_v\). Such a triple \(y_1,y_2,y_3\) would make \(H_v,y_1H_v,y_1y_2H_v\) a lifted clique of size \(3h_v\). Therefore \(\mathbb E_i Z(i)^3=0\) and (6) gives \(\sum_j a_j^2=\mathbb E_i|Z(i)|^2\le1/3\). Since \(\sum_j a_j\to1\), there must be three terms and each coefficient tends to \(1/3\).

## The finite order-three check

Take a limit of the three phases on the cyclic frequency group \(A_v\). The laws of the phases are Haar measures on cyclic subgroups of \(\mathbb T^3\). Each integer Fourier coefficient of such a law is zero or one, so after a subsequence the weak limit is Haar measure on a closed subgroup \(L\le\mathbb T^3\). The coordinate characters are distinct on \(L\), and no product of three is trivial, since these properties are witnessed by Fourier coefficients equal to zero throughout the sequence. The diagonal point \((\omega,\omega,\omega)\) belongs to \(L\), as it belongs to every approximating group after choosing a generator of \(D\). This is the [phase compactness used in the critical-coset reduction](../../research/critical-coset-phases.md#from-all-the-mass-to-an-exact-finite-quotient).

For \(z=(z_1+z_2+z_3)/3\) on \(L\), all three factors of (6) are nonnegative and their product has Haar integral zero. Thus the product is zero everywhere. On the identity component one factor must vanish identically by real analyticity. Averaging that factor on the component gives \(1+2(r/3)\Re(\omega^b)=0\), where \(r\) counts the coordinate characters trivial on the component. This requires \(r=3\). Thus the component is trivial and \(L\) is finite. A finite generating set of its annihilator is eventually trivial on the approximating groups, so the groups lie in \(L\) eventually. Convergence of their Haar measures on this finite set forces equality eventually, and \(L\) is cyclic.

For a generator \((\xi_1,\xi_2,\xi_3)\) of \(L\), the vanishing of one factor gives a vanishing sum of nine roots of unity,

\[
 3+\sum_{j=1}^3(\omega^b\xi_j+\omega^{-b}\overline{\xi_j})=0 .
 \tag{7}
\]

By Mann's theorem each minimal vanishing subsum lies in a single class modulo roots of order dividing \(210=2\cdot3\cdot5\cdot7\). Partition into minimal subsums, so the terms in each class sum to zero. The identity class contains the three explicit \(1\)'s and needs at least three of the other terms to cancel them. At most three terms lie outside that class. Each nonidentity class is invariant under inversion, since conjugation permutes the terms and two paired distinct nonidentity classes would require at least four terms. Thus the square of each of its terms has order dividing \(210\). All \(\xi_j\) have order dividing \(420\). [Mann, *On linear relations between roots of unity*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-linear-relations-between-roots-of-unity/346C7FE8D77A7D987662F7310265271D)

Write \(m=|L|\mid420\) and \(\xi_j=\exp(2\pi\mathrm i r_j/m)\). Because \(L\) contains the diagonal point of order three, \(3\mid m\) and we can orient the generator so that all \(r_j\equiv1\bmod3\). The \(r_j\) are distinct modulo \(m\), satisfy \(\gcd(m,r_1,r_2,r_3)=1\), and have no three-term sum zero modulo \(m\), allowing repetitions. The exact check modulo cyclotomic polynomials rejects (7) for every such triple and each \(b=0,1,2\). This excludes \(d_0=3\).

The bound at \(h\asymp\sqrt n\) addresses outside mass sufficiently small relative to \(d/\sqrt T\). Larger outside mass, higher intersection orders, and dispersed contacts still require estimates for the first credited tail.

## Verification

The [checker](../../research/paley-signed-defect-coset-offset-check.py) searches all divisors \(m\mid420\) divisible by three. For each \(b\), it tabulates the integer remainders of \(X^{r+b m/3}+X^{-r-b m/3}\) modulo \(\Phi_m(X)\), with exponents reduced modulo \(m\). The exact search checks every ordered pair \(r_1<r_2\) in the allowed residue class and looks up every \(r_3>r_2\) whose remainder would complete (7). The gcd and three-term restrictions are applied using integers. Across the 12 orders the search made 40,446 lookups and returned zero surviving triples. Separately the reciprocal-count identity (1) replayed with maximum absolute residual below \(3.1\cdot10^{-16}\) on three floating-point fixtures at \(p=13,193\), including a marked and an unmarked coset at \(p=193\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-coset-offset-check.py
~~~
