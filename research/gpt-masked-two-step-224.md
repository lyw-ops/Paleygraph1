# Large two-step transfers on deterministic Paley masks

The R224 test concerns the actual R223 contact bands under \(E_d/T\to\infty\). For every deterministic mask, an arithmetic fourth-moment comparison bounds the total squared mass of transfers above a threshold of order \(m^{3/4}n^{-7/8}\), where \(m\) is the mask size. The proof also gives a small vertex cover for these pairs. On the actual contact bands, the resulting necessary pairing is supported on positive off-diagonal transfers between that upper threshold and a growing multiple of \(\sqrt m/n\). [R223 energy band](gpt-fast-vanishing-energy-223.md) · [R223 audit](gpt-independent-audit-223.md)

## Normalization and character moments

Let \(p\equiv1\bmod4\) be prime, \(n=(p-1)/2\), \(Q=\mathbb F_p^{\times 2}\), and \(G=\widehat Q\cong\mathbb Z/n\). With \(\chi\) the quadratic character, the R223 kernel has entries
\[
 K_{ik}=\frac1n\sum_{x\in Q}\chi(1-x)(i-k)(x),\qquad
 \phi_i(k)=\frac{n}{\sqrt p}K_{ik}.
\]
Here \((i-k)(x)\) denotes evaluation of the quotient character \(i-k\) on \(x\). The kernel is real symmetric, \(K^2=I-J\), and \(|\phi_i(k)|\le1\).

For a list of \(D\) centers, repeated centers allowed, the complete mean of the product of the corresponding \(\phi_i\) differs from the product moment of independent \(\cos\Theta_i\), with one uniform angle per distinct center, by \(O_D(p^{-1/2})\). To see this, lift the averaging character to \(\mathbb F_p^\times\), where each quotient character has two lifts. Outside at most \(2D\) full-field exceptions, the two Jacobi sums at each center are \(\sqrt p\) times reciprocal unit Gauss-sum quotients. Their average, divided by \(\sqrt p\), is the real part of one quotient. Choosing the inverse of the averaging character if needed gives a common full-field variable at every center. Distinct centers give disjoint pairs of twists because their restrictions to \(Q\) differ. Thus each monomial in the real-part expansion has positive and negative degree at most \(D\), on at most \(2D\) twists. For a nontrivial exponent vector the complete mean has error \(O_D(p^{-1/2})\) by Katz's theorem. The trivial exponent vector gives the Haar term, and the disjoint pairs give independent Haar quotients. The previously excluded characters cost \(O_D(p^{-1})\), using the uniform bound on the true columns. [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [R223 fourth-moment normalization](gpt-fast-vanishing-energy-223.md#truncating-the-actual-contact)

## A vertex cover for large off-diagonal transfers

Take a nonempty deterministic \(A\subset G\), \(m=|A|\), and form the compression \(K_A\) and its square
\[
 H_{ij}=(K_A^2)_{ij}=\frac p{n^2}\sum_{k\in A}\phi_i(k)\phi_j(k)\qquad(i,j\in A).
\]
For a threshold \(\delta>0\), place an edge between distinct \(i,j\in A\) when \(|H_{ij}|\ge (pm/n^2)\delta\). For a matching \(\mathcal M\) of \(r\ge1\) such edges, choose \(\epsilon_{ij}=\operatorname{sgn}(H_{ij})\) and put
\[
 X(k)=\frac1r\sum_{\{i,j\}\in\mathcal M}\epsilon_{ij}\phi_i(k)\phi_j(k).
\]
Then \(\mathbb E_{k\in A}X(k)\ge\delta\). For each fixed integer \(s\ge1\), the \(2s\)-th power expands into an average of products of \(4s\) columns with coefficient absolute sum \(1\). The character moment comparison gives an error \(O_s(p^{-1/2})\) for the complete mean, uniformly over all choices and sizes of the matching. In the Haar comparison the summands are independent centered variables bounded by \(1\) because the matching has disjoint endpoints. In the expansion only tuples where every edge index occurs at least twice can give a nonzero moment, so their total contribution to \(\mathbb E X^{2s}\) is \(O_s(r^{-s})\). Jensen on \(A\) and the nonnegativity of \(X^{2s}\) give
\[
 \delta^{2s}\le \mathbb E_{k\in A}X(k)^{2s}
 \le C_s\frac nm(r^{-s}+p^{-1/2}).                         \tag{1}
\]
In particular, if \(\delta^{2s}\ge 2C_s n/(m\sqrt p)\), every matching satisfies \(r\le (2C_s n/m)^{1/s}\delta^{-2}\). The endpoints of a maximal matching meet every edge.

Take \(s=2\), with \(C_2\) as in (1), and define
\[
 \delta_*(m)=\left(\frac{2C_2 n}{m\sqrt p}\right)^{1/4},
 \qquad b_m=\frac{pm}{n^2}\delta_*(m)\asymp\frac{m^{3/4}}{n^{7/8}}.
\]
At this threshold the maximum matching has \(r\le p^{1/4}\), hence a vertex cover has size at most \(2p^{1/4}\). If \(\delta_*(m)>1\), the graph is empty by the entry bound. Because \(0\preceq H\preceq I\), one has
\[
 \sum_{j\in A}|H_{ij}|^2=(H^2)_{ii}\le H_{ii}\le pm/n^2.
\]
Charging the ordered exceptional entries to the rows and columns of the cover gives the counting estimate
\[
 \sum_{\substack{i,j\in A,\ i\ne j\\|H_{ij}|\ge b_m}}|H_{ij}|^2
 \le 4p^{1/4}\frac{pm}{n^2}
 =O\!\left(\frac m{n^{3/4}}\right).                         \tag{2}
\]
This is \(o(1)\) throughout the R223 size range. The estimate applies to every deterministic mask and is independent of its contact geometry. At \(m\asymp\sqrt n\) the cutoff can lie above the elementary entry bound. For \(m/\sqrt n\to\infty\) one has \(b_m=o(m/n)\).

For the allowed symmetric pair deletions, let \(B\) be \(K_A\) with at most \(D=o(\sqrt n)\) entries removed in each row. Then \(\|B\|\le1+o(1)\), \((B^2)_{ii}\le pm/n^2\), and the pointwise change in a two-step entry is at most \(2Dp/n^2\). When \(m\gtrsim\sqrt n\), this change is \(o(b_m)\). Hence the transfers of \(B^2\) above \(b_m+2Dp/n^2\) have a cover of the same size by comparison with \(H\). Their squared mass has the same order as in (2), using \((B^2)^2\preceq\|B\|^2B^2\).

## The positive transfer range forced by an actual contact

Fix \(d>0\) and either sign, use the actual uncapped endpoint, and suppose the R223 ratio \(q=E_d/T\to\infty\), \(T=\lceil n^{1/3}\rceil\). Take the even bulk band \(A\) from R223 and \(w=u_d\mathbf1_A\). Its properties give
\[
 m\lesssim \frac n{T\sqrt q},\quad m\gtrsim\sqrt n,\quad
 \|w\|^2=(1-o(1))E_d,\quad
 \langle w,\sigma K_Aw\rangle\ge(1-o(1))\|w\|^2,
 \quad \|w\|_1\le\sqrt n.
\]
The squared operator satisfies \(\langle w,Hw\rangle=\|K_Aw\|^2\ge(1-o(1))E_d\). The diagonal contributes \(O(m/n)E_d=o(E_d)\). By (2) and Cauchy–Schwarz over ordered pairs the absolute contribution of \(|H_{ij}|\ge b_m\) is \(o(E_d)\).

Put \(a_m=q^{1/4}\sqrt m/n\). The combined contribution of positive entries at most \(a_m\) is at most
\[
 a_m\|w\|_1^2\le q^{1/4}\sqrt m
 =O(E_d/q)
\]
by the size bound and \(T^{3/2}\ge\sqrt n\). Negative entries only decrease the pairing. Consequently the transfers in the remaining positive interval satisfy
\[
 \boxed{\displaystyle
 \sum_{\substack{i,j\in A,\ i\ne j\\a_m<H_{ij}< b_m}}
             H_{ij}w_iw_j\ \ge\ (1-o(1))E_d.}              \tag{3}
\]
The sum is over ordered pairs and \(E_d\) is a counting squared norm. Thus the exceptional transfers relevant to the contacting vector must lie in the indicated intermediate range.

There is also a site-deletion form. For even \(A\), adjoin the negatives of the vertices in the cover to make an even cover \(C\), still of size \(O(n^{1/4})\). For each \(i\), the average of the translates of \(u_d\) by \(i\) and \(-i\) is an even nonnegative row of the same mass in the same sector, since \(K\) is circulant. Its mark is \(u_d(i)\), so \(u_d(i)\le r_\sigma=O(1)\) by the uncapped endpoint bound. Removing \(C\) costs \(O(n^{1/4})=o(E_d)\) in squared mass, so \(A'=A\setminus C\) still retains the R223 near-unit signed Rayleigh quotient. For \(i,j\in A'\) the two-step entry changes by at most \(|C|p/n^2=O(n^{-3/4})\), which is \(O(\sqrt m/n)\) at \(m\gtrsim\sqrt n\). Every off-diagonal entry of \(K_{A'}^2\) therefore has modulus \(\le b_m+O(n^{-3/4})\). This deletion acts on the actual support and preserves evenness.

## Scope of the remaining estimate

An arbitrary even mask can have an individual transfer of order \(m/n\). Choose two centers \(i,j\) with \(i,-i,j,-j\) distinct. The joint distribution of those four columns converges to independent arcsine laws by the same Gauss-pair argument and Katz's equidistribution theorem. Thus on a positive fraction of the possible \(k\) all four normalized entries exceed \(1/2\). This set is even since \(\phi_i(-k)=\phi_{-i}(k)\). For any growing even \(m=o(n)\) include \(\{i,-i,j,-j\}\) and fill the remaining sites using the good inversion orbits, omitting the mark and any other singleton orbit. Then \(H_{ij}\ge (p/n^2)((m-4)/4-4)\). A single such pair only contributes \(O(m^2/n^2)\) to the counting fourth trace, consistent with (2). [Katz, Theorem 9.5](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84)

A decisive remaining input for the actual contact would be an upper bound \((1-\eta)E_d\) for the left side of (3), for some fixed \(\eta>0\), uniformly along the hypothetical \(E_d/T\to\infty\) subsequence. A sufficient unweighted estimate would bound the squared Frobenius mass of these positive intermediate-size transfers strictly below \(1\). Neither follows from the arithmetic matching estimate, whose threshold is determined by the complete moment error amplified by \(n/m\). The deductions reduce the range to be tested in the weaker \(E_d=O_d(T)\) question. The stronger static criterion and the first credited tail remain open. This pass used exact inequalities and the cited fixed-degree moments without numerical replays.
