# Four-cycle restriction at the fast-vanishing contact scale

This research pass follows the R223 energy-cap assignment for cand:static-signed-defect. On a prime subsequence with \(E_d/T\to\infty\), the genuine contact yields an even bulk band of size \(o(n^{2/3})\) whose signed Paley four-cycle sum stays at least \(1-o(1)\) after discarding repeated vertices and every short translation-invariant affine relation. When \(E_d=o(\sqrt n)\), Katz's fourth-moment comparison places this entire band below a height tending to zero. The energy cap remains open.

## The defect scale and the energy scale

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\), and \(T=\lceil n^{1/3}\rceil\). Fix either sign \(\sigma\) and an offset \(d>0\). Use the actual uncapped endpoint \(r_\sigma\), \(a_d=r_\sigma-d/\sqrt T\), and the normalized contact \(u_d\in U_\sigma\) with counting mass \(\sqrt n\). Write \(x_d=u_d(0)\), \(E_d=\sum_{i\ne0}u_d(i)^2\) and \(F(d)=\sqrt n\min\|(v_{\rm bulk})_-\|_2^2\) on the actual opposite root-one slice. All norms below count coordinates. The endpoint bound \(x_d\le r_\sigma=O(1)\) is uniform. The reviewed R222 sandwich, applied at offsets \(D/2,D\), reads

\[
\frac{\sqrt n\,D^2}{4T E_{D/2}}\ \le\ F(D)\
\le\ \frac{\sqrt n\,D^2}{T E_D}.
\]

Here \(\sqrt n/T\asymp\sqrt T\). Thus \(E_d=O_d(T)\) for every fixed \(d>0\) is equivalent, sign by sign, to \(F(D)\gg_D T^{-1/2}\) for every fixed \(D>0\). Along a subsequence, \(F(D)=o(T^{-1/2})\) implies \(E_{D/2}/T\to\infty\), and \(E_D/T\to\infty\) implies \(F(D)=o(T^{-1/2})\) at the same offset. The stronger \(S^-\) criterion requires \(E_d=o(\sqrt T)\). [Corrected R222 audit](gpt-independent-rooted-audit-222.md)

## Truncating the actual contact

Work on a subsequence with \(q_p=E_d/T\to\infty\). Let \(j=\mathbf1/\sqrt n\) and \(J=jj^\mathsf T\). Denote the real symmetric Paley multiplier by \(K\), so \(K^2=I-J\), \(\|K\|_{\rm op}\le1\), and \((I-\sigma K)u_d=j\). Its entries have the uniform Jacobi sum bound \(|K_{ij}|\le \sqrt p/n=O(n^{-1/2})\). Write \(u=u_d\), \(E=E_d\), and \(M=\|u\|_2^2=E+x_d^2\).

Set \(\alpha=q_p^{-1/2}\) and \(\ell=\alpha E/\sqrt n\). The coordinates below \(\ell\) carry at most \(\ell\|u\|_1=\alpha E\) squared mass. Accordingly the even bulk set \(\{i\ne0:u_i\ge\ell\}\) has cardinality at most \(n/(\alpha E)\).

In the intermediate regime \(E=o(\sqrt n)\), there is also an upper cutoff. The shifted Jacobi fourth-moment comparison gives, for any real counting vector \(z\),

\[
\|Kz\|_4\le C\, n^{-1/4}\bigl(\|z\|_2+p^{-1/8}\|z\|_1\bigr).
\]

The normalized kernel columns are real parts of unit Gauss quotients with disjoint lifted character pairs at distinct shifts, except at the finitely many trivial lifts per tuple. In the fourth power, Katz's fixed-degree bound yields \(O(p^{-1/2})\) termwise error from the independent-angle moment. The independent term is \(O(\|z\|_2^4)\) and the total error is \(O(p^{-1/2}\|z\|_1^4)\) in the normalized fourth moment. Converting to the counting norm gives the displayed inequality. [Four-shift calculation](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) · [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84)

For \(g=u\mathbf1_{\{u>h\}}\), write \(\|g\|_2^2=\langle g,u\rangle=\langle g,j\rangle+\sigma\langle Kg,u\rangle\) and use \(\|u\|_{4/3}\le n^{1/4}M^{1/4}\). This gives

\[
\|g\|_2^2\le C M^{1/4}\|g\|_2+
 \bigl(n^{-1/2}+C M^{1/4}p^{-1/8}\bigr)\|g\|_1.
\]

Take \(h=2(n^{-1/2}+C M^{1/4}p^{-1/8})\). Since \(\|g\|_1\le \|g\|_2^2/h\), the squared energy removed above \(h\) is at most \(4C^2 M^{1/2}=o(E)\). In the intermediate regime \(h=o(1)\). This calculation uses the same moment inequality as the earlier contact-transport height restriction, with \(M\) kept variable. [Contact transport](../coordination/roadmaps/signed-defect-contact-transport.md#near-unit-transport-with-the-proportional-weights)

Use \(A=\{i\ne0:\ell\le u_i\le h\}\) in that regime. Outside it, take the lower-cutoff set alone. With \(w=u\mathbf1_A\), \(e=u-w\) and \(m=|A|\), the construction gives

\[
\|e\|_2^2=o(E),\qquad
m\le \frac{n}{T\sqrt{q_p}}=o(n^{2/3}).
\]

The allocation is at the actual contact and uses no frozen support. Since \(e\ge0\),

\[
\langle w,(I-\sigma K)w\rangle
=1-2\langle e,j\rangle+\langle e,(I-\sigma K)e\rangle
\le1+2\|e\|_2^2.
\]

Consequently \(\langle w,\sigma K w\rangle/\|w\|_2^2\ge1-o(1)\). The entry bound gives \(m\gg\sqrt n\) because the operator norm of the compression to \(A\) is at most \(m\sqrt p/n\).

## A necessary signed sum over four distinct vertices

Let \(K_A\) be the compression to \(A\). One may set to zero a symmetric set \(R\) of ordered pairs in \(A\) of maximum row degree \(o(\sqrt n)\). Write \(B\) for the resulting real symmetric matrix. The row-sum norm bound gives \(\|B-K_A\|_{\rm op}=o(1)\). Its signed Rayleigh quotient on \(w\) is still at least \(1-o(1)\), so \(\operatorname{tr}B^4\ge1-o(1)\).

Identify the character group with \(\mathbb Z/n\). Call an ordered quadruple \((i_1,i_2,i_3,i_4)\) admissible when the indices are in pairwise distinct inversion orbits and they satisfy no relation \(\sum_{k=1}^4 c_k i_k=0\) in \(\mathbb Z/n\) with \(\sum_{k=1}^4c_k=0\), \(0<\max_k|c_k|\le L\). Take \(L=\max(1,\lfloor q_p^{1/4}\rfloor)\). A pair in the same inversion orbit costs \(O(m^3)\) quadruples. For a fixed nonzero affine relation, choose an index with nonzero coefficient. For every choice of the other three indices it has at most \(L\) possibilities even when \(n\) is composite. There are \(O(L^3)\) coefficient vectors. Every term in the trace expansion is \(O(n^{-2})\), so omitting all the inadmissible quadruples costs at most

\[
O\!\left(\frac{L^4m^3}{n^2}\right)=O(q_p^{-1/2})=o(1).
\]

This gives the necessary inequality

\[
\boxed{\quad
\sum_{\substack{(i_1,i_2,i_3,i_4)\in A^4\\
                 (i_1,i_2,i_3,i_4)\ {\rm admissible}}}
 B_{i_1i_2} B_{i_2i_3} B_{i_3i_4} B_{i_4i_1}
 \ \ge\ 1-o(1). \quad}
\]

In particular, contributions supported on equality of two vertices, opposite vertices, parallelograms, or any other fixed affine relation cannot account for this lower bound. Since the vertices have distinct inversion orbits, independently coloring the orbits with four colors retains each admissible ordered term with probability \(4^{-4}\) when position \(k\) must have color \(k\). Some four disjoint even parts therefore retain a signed sum at least \(4^{-4}(1-o(1))\). The inequality works for either contact sign, which enters the Rayleigh quotient before taking the fourth power.

There is an exact random-mask comparison. Select each inversion orbit of the bulk group independently with a common probability \(\rho\), and call the resulting even mask \(A'\). In the trace expansion for the full bulk group, the absolute sum over tuples visiting exactly \(r\le3\) distinct orbits is \(O(n^{r-2})\). Each such tuple survives with probability \(\rho^r\). The signed sum over the four-orbit tuples is \(O(n)\), since the full fourth trace is at most \(n\) by the contraction bound and the discarded three-orbit contribution is \(O(n)\). Those tuples survive with probability \(\rho^4\). For \(m_0=\rho n\ge1\) this proves

\[
0\le \mathbb E\,\operatorname{tr} K_{A'}^4
\ll \frac{m_0^3+m_0^2+m_0}{n^2}+\frac{m_0^4}{n^3}.
\]

When \(m_0=o(n^{2/3})\) the expectation tends to zero. The admissible sum then tends to zero in probability as well when \(L^4m_0^3/n^2\to0\), by the same relation count and the third moment bound for \(|A'|\). The random comparison quantifies a property that the actual high-energy masks would have to violate.

## Remaining prime estimate

One decisive input would be a uniform upper bound strictly below \(1\) for the displayed signed sum for the genuine contact bands, with \(R\) empty or with an identified admissible sparse deletion. This would prohibit a subsequence with \(E_d/T\to\infty\) at the tested offset and sign. In the intermediate regime it suffices to treat the band with \(\ell\le u_i\le h=o(1)\). The entrywise bound controls the removed relations and the random-mask mean. It gives no saving on the remaining signed sum for a deterministic contact band. A direct application of the entrywise bound there yields \(O(m^4/n^2)\), which can be much larger than one. The argument supplies no eligible-prime high-energy construction. It leaves the prime energy cap, \(S^-\), and the credited negative-tail estimate unresolved.

This pass used exact inequalities and the fixed-degree prime moment estimate. No new numerical computation or finite certificate is claimed.
