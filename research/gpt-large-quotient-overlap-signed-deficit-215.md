# R215. A repeated quotient and the signed nonsquare Gram minimum

Research worker draft for the single call exported from round 214. The coordinator record and all eight assigned research inputs match the SHA-256 values in the mission. The question is uniform over primes and multipliers. Fix a small positive ε and a fixed 0<η≤1. Write Q and N for the nonzero squares and nonsquares, n=(p−1)/2, and χ(0)=0. The columns are an actual clique K in Q (all distinct differences square), with (1/2−ε)√p ≤ k and k(k+1)≤n. The tested statistic is the smallest eigenvalue of the ordinary real Gram G_K of all rows χ(z−x), z∈N, x∈K, divided by p.

**Result.** The full question remains open. The second Gram eigenvalue has a uniform gap throughout the window. Applying this rank-two bound to \(K\cup aK\) gives a first-eigenvalue gap when the union is smaller than \(3\sqrt p/4\) by a fixed margin and the vertices on long chains or complete orbits occupy fewer than \(\sqrt p/2\) vertices by a fixed margin. A separate finite prime example rules out the shortcut of assigning fixed overlap mass to every minimizer.

## What multiplication gives exactly

On the spaces of all square columns and all nonsquare rows let U_a and V_a send the coordinate at t to the coordinate at the product a·t, for a∈Q. Since χ(a)=1, M U_a=V_a M. Thus G commutes with U_a, and the Gram on aK is a permuted copy of the Gram on K. For real v extended by zero from K the two transported vectors have exactly the same energy. In particular,
\[
 |\langle Mv,MU_av\rangle|\le \|Mv\|^2,\qquad
 \langle v,U_av\rangle=\sum_{x\in K,\ ax\in K}v_xv_{ax}.
\]
The second expression is signed, and the first inequality gives the same bound for every multiplier. If \(K\) is only partially invariant, restricting the transported vector back to \(K\) discards coordinates.

For distinct square columns \(x,y\) put \(\tau(y/x)=\sum_t\chi(t(t-1)(t-y/x))\). Splitting the full two-character correlation \(-1\) into \(t=0\) and the two nonzero square classes gives
\[
 G_{xx}=n,\qquad G_{xy}=-1-\tfrac12\tau(y/x).
\]
The contribution at zero is one, and square energy minus nonsquare energy is the cubic sum after scaling by \(x\). This holds on arbitrary square columns. The clique assumption identifies the R208 objective. For every real unit \(v\),
\[
 h_* - v^\top C_{KK}v=(1+1/n)(\sum_xv_x)^2+\tfrac14 v^\top G_Kv,\qquad h_*=p/8+7/8+1/n.
\]
The first summand is at most \((1+1/n)k=o(p)\), uniformly in the window. A cofinal \(o(p)\) Gram minimum in this class would therefore produce a signed clique-supported witness. [R208, Sections 2–3](gpt-clique-supported-completion-dual-208.md)

## Exact failure of overlap mass at a prime

Take \(p=73,\ K=(1,3,9,70),\ a=-1\). The four labels and all distinct differences are squares. Both the source and target of the internal multiplication edges equal \(O=\{3,70\}\). No nonidentity multiplier has greater overlap. Here \(k/\sqrt p=4/\sqrt{73}>0.45\) and \(k(k+1)=20\le36\). Directly on all 36 nonsquares,
\[
 G_K=32 I+4 uu^\top,\qquad u=(1,-1,1,1)^\top .
\]
Thus \(v=(1,0,-1,0)/\sqrt2\) is a unit **minimum** eigenvector, with zero mass on \(O\), even though \(|O|/k=1/2\). It has zero signed autocorrelation at \(a\). Another minimum eigenvector has nonzero overlap mass, since the minimum eigenspace has dimension three. This refutes a lower bound on overlap mass for every minimizing vector at every eligible prime. It does not refute an eventual assertion for near-null vectors, or even an existential choice of favorable minimizer. The normalized minimum here is \(32/73\).

The entries at just the two reciprocal quotients cannot by themselves give a leading improvement on an entrywise bound. In \(B=nI-G_K\) they form at most two partial permutation matrices, with operator norm in total at most \(2|1+\tau(a)/2|\le 2(1+\sqrt p)\); count the involution only once. Removing all of them costs \(o(p)\), even for complete overlap. This stops the construction based on saving only those entries. The action on *other* columns in the two matched rows is the next quantity to test.

## Two low-energy directions require more columns

**Uniform second-eigenvalue bound.** Let \(S\subset Q\) have \(s\ge2\) elements, without imposing any adjacency condition on \(S\). With Gram eigenvalues in increasing order,
\[
 \lambda_2(G_S)\ \ge\ d_p(s):=n-(\tfrac23s-1)(1+\sqrt p).                         \tag{1}
\]
In fact the sum of the two smallest eigenvalues is at least \(2d_p(s)\). In the mission window (1) leaves room for at most one exceptional signed direction:
\[
 \liminf \lambda_2(G_K)/p\ \ge\ \tfrac12-\tfrac{\sqrt2}{3}>0.
\]
R208 gives full column rank at each prime for proper subsets of \(Q\), which includes the window with a nontrivial repeated quotient. Hence any uniform positive liminf here gives a positive constant after inclusion of the finitely many smaller eligible primes. The first eigenvalue can still be small relative to \(p\). The proof uses real rank two; a Frobenius bound alone gives zero at the upper window endpoint.

Here is the elementary projection bound needed for (1). For any real rank-two orthogonal projection \(P\) in \(s\) coordinates,
\[
                    \sum_{i,j}|P_{ij}|\le 4s/3.                               \tag{2}
\]
Factor \(P=XX^\top\) with \(X\) having two orthonormal columns and rows \(r_i(\cos\theta_i,\sin\theta_i)\), omitting zero rows. Thus \(\sum r_i^2=2\) and \(\sum r_i^2 e^{2i\theta_i}=0\). Use probability weights \(w_i=r_i^2/2\). For \(t=|\cos u|\), the polynomial majorant
\[
 |\cos u|\le \tfrac23+\tfrac7{18}\cos(2u)-\tfrac1{18}\cos(4u)
\]
follows because nine times the difference equals \((1-t)(t+2)(2t-1)^2\). On \(L^2(w)\) each difference kernel \(\cos(j(\theta_i-\theta_l))\) is positive semidefinite with trace one, hence norm at most one. For \(j=2\) it annihilates constants by the second-moment identity. For nonnegative \(f\), use the pointwise majorant in the quadratic form, drop the nonpositive fourth term, and subtract the mean in the second term. The result is at most \((2/3)(\mathbb E_w f)^2+(7/18)\operatorname{Var}_w(f)\le(2/3)\mathbb E_w f^2\). Taking \(f_i=1/r_i\) and multiplying by four gives (2), since \(\mathbb E_w f^2\le s/2\). The constant is attained by three equally spaced directions with equal weights (or equally many copies of each). The same planar constant occurs in the classical maximal projection-constant problem; the calculation here proves the specific entrywise inequality used in (1). [Basso, 2019, v1](https://arxiv.org/abs/1901.07866v1)

Set \(B_S=nI-G_S\). Its diagonal vanishes and each off-diagonal entry has magnitude at most \(1+\sqrt p\). For the latter input we use Hasse in Sutherland's Fall 2023 notes, Theorem 7.3. At every off-diagonal ratio the three roots \(0,1,y/x\) are distinct in odd characteristic. The smooth projective cubic has its rational point at infinity and \(p+1+\tau(y/x)\) points, so \(|\tau(y/x)|\le2\sqrt p\). The diagonal is evaluated directly. For the projection on the two largest eigenvectors of \(B_S\), the sum of their eigenvalues is \(\operatorname{tr}(B_SP)\le(1+\sqrt p)(4s/3-2)\), since the omitted diagonal of \(P\) sums to two. Subtract from \(2n\) and use the ordering of the Gram eigenvalues to obtain (1). The size inequality used for \(K\) is a hypothesis of the assignment. [Pinned Hasse theorem and proof](https://math.mit.edu/classes/18.783/2023/LectureNotes7.pdf)

## A signed inequality from a genuine overlap

Let \(m=|K\cap aK|\), \(S=K\cup aK\), \(s=2k-m\). Regard \(v,U_av\) as two unit vectors on \(S\) and set \(b=\langle v,U_av\rangle\), \(E=\|Mv\|^2\). Both energies are \(E\). The nonzero spectrum of their sum of outer products consists, allowing a zero endpoint, of \(1+|b|,1-|b|\). For \(|b|<1\), their sum of outer products dominates \(1-|b|\) times the projection onto their two-dimensional span. The trace of \(G_S\) on that span is at least the sum of its two smallest eigenvalues. Positivity and the sum bound in (1) give the inequality below; the endpoints \(|b|=1\) follow from positivity.
\[
 \boxed{\displaystyle E\ \ge\ [d_p(2k-m)]_+\,(1-|b|).}              \tag{3}
\]
There is no assumption on the mass or signs on matched vertices. In particular, whenever \(2k-m\le(3/4-\delta)\sqrt p\) with fixed \(\delta>0\), \(d_p(2k-m)/p\ge 2\delta/3-o(1)\). At the top of the mission window this holds for every fixed \(\eta>2-3\sqrt2/4\) (about 0.93934); for a specified smaller \(k\), the actual union-size test is stronger. A cofinal near-null vector in this subwindow must have
\[
       |\langle v,U_av\rangle|\to1,\qquad
       \min_{\sigma=\pm1}\|v-\sigma U_av\|^2=2(1-|b|)\longrightarrow0.
\]
In particular its mass tends to one on **both** \(K\cap aK\) and \(K\cap a^{-1}K\): the parts outside the other support contribute directly to the squared difference. Positive overlap mass alone does not bound \(1-|b|\) from below. A uniform bound \(|b|\le1-\beta\) on candidate near-null vectors would suffice in this subwindow.

**A weaker mass conclusion at a lower threshold.** Set \(O=K\cap aK\) or \(K\cap a^{-1}K\), \(R=K\setminus O\) and \(\mu=\|v_O\|^2\). When \(|R|\le(1/2-\kappa)\sqrt p\), the entrywise estimate gives \(G_R\succeq(\kappa-o(1))pI\) on a nonempty \(R\). Since \(\|M\|\le\sqrt p\) by full-field correlation, the triangle inequality gives
\[
 \sqrt{\kappa-o(1)}\sqrt{1-\mu}\ \le\ \|Mv\|/\sqrt p+\sqrt{\mu}.
\]
For a near-null sequence this forces \(\liminf\mu\ge\kappa/(1+\kappa)\); empty \(R\) has \(\mu=1\). In particular \(\kappa=1/2-(1-\eta)/\sqrt2>0\) works throughout the size window for every \(\eta>1-1/\sqrt2\). This is an application of the existing small-support bound to the complement. It supplies positive mass where available, without controlling cancellation between overlap and complement or the signs in \(b\). It does not contradict the finite example at 73, whose minimum is a fixed positive fraction of its field order.

**A class with a proved first-eigenvalue gap.** In addition to the union-size margin suppose every component of the graph \(x\mapsto ax\) inside \(K\) is an open chain of at most \(L\) vertices, for fixed \(L\); isolated vertices count as chains. On a chain of length \(j\), \(b\) is the quadratic form of the tridiagonal matrix with \(1/2\) on both off-diagonals. Its eigenvectors have coordinates \(\sin(t i\pi/(j+1))\) for \(1\le t,i\le j\) and its spectral radius is \(\cos(\pi/(j+1))\). Consequently every signed unit vector satisfies \(|b|\le\cos(\pi/(L+1))\), and
\[
 \liminf \lambda_{\min}(G_K)/p
     \ \ge\ \tfrac{2\delta}{3}\big(1-\cos(\pi/(L+1))\big)>0.                 \tag{4}
\]
All constants are uniform in \(a,p,K\) under these extra hypotheses. No complete cycle is allowed in (4), including two-cycles. For a fully invariant clique, \(G_K\) and \(U_a\) commute. If the minimum lies below the bound on the second eigenvalue it is simple, so a real minimizing vector is exactly in the \(+1\) or \(-1\) sector (\(+1\) only for odd order). All nonreal rotation modes have the uniform second-eigenvalue gap, since a nonreal mode and its conjugate yield two real independent eigenvectors. Neither sign sector is eliminated in general. An invariant indicator has \(b=1\) exactly.

The finite-chain criterion uses no pointwise-square clique closure, subgroup coset cover, or congruence assumption modulo eight. It addresses partial orbits directly. R209 treats odd-order subgroup clique cosets and R210 imposes square-image closure and a bounded coset count on the symmetrization in its \(p=5\bmod8\) theorem. Equation (4) is a different sufficient class; it does not imply those results for complete orbits. No cofinal prime examples attaining the hypothesized sizes in the new class are asserted. [R209](gpt-odd-subgroup-indicator-deficit-209.md) · [R210 accepted scope](round-210-acceptance.json)

**Allowing complete and long components.** Fix \(L\). Write \(D\) for the vertices on cycles or on open chains of length greater than \(L\), and \(R=K\setminus D\). The same path calculation gives
\[
 1-|b|\ge (1-\cos(\pi/(L+1)))\|v_R\|^2.
\]
Any near-null sequence with the union-size margin therefore has \(\|v_R\|^2=o(1)\), without a mass assumption. If additionally \(|D|\le(1/2-\kappa)\sqrt p\) for fixed \(\kappa>0\), the full first-eigenvalue gap follows. Indeed, on a nonempty \(D\) the entry bound gives \(G_D\succeq [n-(|D|-1)(1+\sqrt p)]I\succeq(\kappa-o(1))pI\). The full-field correlation \(pI-J\) gives \(\|M\|\le\sqrt p\), so \(\|M v_D\|\le \|Mv\|+\sqrt p\,\|v_R\|\). A near-null sequence would thus force both pieces of the unit vector to have vanishing norm. Together with (4) for empty \(D\), the contradiction is uniform for fixed \(\delta,\kappa,L\). Equivalently every near-null sequence with the union-size margin requires \(\liminf |D|/\sqrt p\ge1/2\) for each fixed \(L\).

For bounded \(\operatorname{ord}(a)\), this gives a sharper next test. Take \(L\) at least that bound; \(D\) now consists exactly of the full orbits. The norm convergence \(v-\sigma U_av\to0\) in (3), choosing the better sign in each field, implies that the mass on those orbits is asymptotically in their common \(\sigma\) sector: diagonalize the cyclic shift, whose other eigenvalues are a fixed positive distance from \(\sigma\) for bounded orders. If \(-1\) is unavailable this sign cannot survive. With orbit representatives \(x_i\) and \(d=\operatorname{ord}(a)\), the remaining Gram to test is explicitly
\[
       H^\sigma_{ij}=\sum_{t=0}^{d-1}\sigma^t\,G_{x_i,a^t x_j},
       \qquad \sigma\in\{+1,-1\},\quad \sigma^d=1.                         \tag{5}
\]
The unit orbit basis has coefficients \(\sigma^t/\sqrt d\); simultaneous dilation in the double sum proves (5), including its diagonal. Uniform positive minima of both allowed matrices on these cores would suffice in this subwindow, by \(\|M\|\le\sqrt p\). Conversely a near-null unit vector in a core sector extends by zero to \(K\). An indicator tests just one vector in one sector. This reduction allows arbitrarily many full orbits with signed coefficients across them; the size of this core and its two minima are different tests.

For unbounded order the core may instead consist of long open chains. For instance, finding a fixed \(1\le j\le L\) with \(\chi(1-a^j)=-1\) excludes any chain of \(j+1\) vertices and every full cycle: \(x\) and \(a^j x\) would be distinct vertices with nonsquare difference. This is a sufficient arithmetic way to check the path hypothesis for a given multiplier. It is not known here that every heavy multiplier of unbounded order meets it.

## A joint row test when the union is larger

For \(B=nI-G_K\), let \(b_x\) denote its entire row on \(K\). Choose a disjoint matching of internal edges \(x,ax\). One can select at least \(m/3\) pairs: a maximal matching covers all edges by incidence, and each chosen edge accounts for at most three directed edges on a path or on a cycle of length at least three, and two on a two-cycle. Write \(h_x=\|b_x\|^2\) and \(t_{xy}=\langle b_x,b_y\rangle\), including all columns. Consider the rational budget
\[
 J_a=\|B\|_F^2-
 \sum_{\{x,y\}\ \mathrm{matched}}
       \frac{h_xh_y-t_{xy}^2}{h_x+h_y},                                      \tag{6}
\]
using zero for a zero denominator. For a pair of rows, the squared operator norm is the trace of their two-by-two row Gram minus its smaller eigenvalue. That eigenvalue is at least determinant divided by trace. Partitioning the output coordinates into the paired rows and remaining singletons proves \(\|Bv\|^2\le J_a\) for **every** unit \(v\). Thus \(G_K\succeq(n-\sqrt{J_a})I\). This argument makes no supposition about input mass on the matching. A fixed margin \(J_a/n^2\le1-\gamma\) would suffice. The numerator is the sum of the squared two-column minors of the row pair; the missing information is non-collinearity of the two trace rows *over the other clique columns*, together with control of the raw Frobenius budget. The number of pairs does not estimate either term. Replacing every determinant by zero recovers the Frobenius bound, at which point the one-quotient argument stops.

There is a second test with a direct structural interpretation. In (3) one can use \((\lambda_1(G_S)+\lambda_2(G_S))/2\) in place of \([d_p(s)]_+\), by the same proof. A uniform positive lower bound after division by \(p\) for that **two-eigenvalue sum on the union** would extend the sign and orbit reduction beyond the \(3/4\) size cutoff. The cross Gram between \(K\setminus aK\) and \(aK\setminus K\) then matters even though their union need not be a clique. Even a successful union test alone leaves almost invariant vectors to be checked.

## Square-order controls

Use \(q=r^2\) with \(r\) an odd prime, in either residue class modulo four. Every member of \(B_0=\mathbb F_r^\times\), and every nonzero difference in the subfield, is a square upstairs. The covariance and the Gram formula apply with \(q\) in place of \(p\).

*Full subfield, exact saturation.* For \(K=B_0\) and every nonidentity \(a\in B_0\), \(m=k=r-1\). At each nonsquare \(z\), \(\chi_q(z-x)=\chi_r((z-x)(z^r-x))\). Its sum over the base field is \(-1\): the monic quadratic has distinct roots since \(z\) lies outside the base field, and completing the square reduces the count to \((u-v)(u+v)=c\ne0\), which has \(r-1\) solutions. The term at zero is \(-1\) already. Hence \(M1_K=0\) and the **full minimum is zero**. This clique exceeds the numerical upper window for \(r>1\), since \(r(r-1)>(r^2-1)/2\). It gives an exact obstruction to a field-general overlap-only gap without the size constraint. Its indicator has signed score divided by \(q\) tending to \(1/8\) under R208.

*Subfield subsets inside the numerical window.* Use the R211 square-control operator estimate for arbitrary \(K\subset B_0\), odd prime \(r\), \(q=r^2\), and the smooth off-diagonal trace with zeroed diagonal. In its notation \(\|T_K-r(J-I)\|\le3r^{3/2}\) follows by multiplying its centered-block estimate by eight. This is the prime-*root* subfield estimate, applied only to actual subfield columns. Our Gram formula gives
\[
 \left\|G_K-\left[nI-(1+r/2)(J-I)\right]\right\|\le 3r^{3/2}/2 .
\]
Consequently, if \(k/r\to c>0\), then \(\lambda_1(G_K)/q\to(1-c)/2\) uniformly in the choice of the subsets at that size. In particular the largest numerical size \(k=\lfloor(\sqrt{2q-1}-1)/2\rfloor\) has positive limit \((1-1/\sqrt2)/2\), although every such set satisfies \(m(-1)\ge2k-(r-1)\), asymptotic fraction at least \(2-\sqrt2\). Even exact invariance is compatible with a positive gap in the window: take the downstairs squares, of size \((r-1)/2\), and choose any nonidentity multiplier among them. This has \(m=k\) and limiting minimum \(1/4\). These two controls include both root classes. The full-subfield null and the positive trimmed minima test different sizes. [R211 square-control estimate, SHA-256 507e74e01b1f87a189b21114e3828f3e315820edc75b5f4ade34dc1626b10989](gpt-weighted-clique-trace-second-moment-211.md) · [Square-order theta control](square-order-control.md)

## Exact finite computations and replay

The program builds the integer matrix from **every nonsquare row**. For the main controls it checks the row permutation under multiplication and the distinct-column cubic formula by separate full-field sums. Spectral entries below are the integer floors of \(10^6\lambda_j/q\): a tick \(t\) certifies \([t,t+1)\) in those units. It counts eigenvalues strictly below each rational endpoint by coefficient sign changes of the translated real-rooted characteristic polynomial (zeros omitted); a zero root is treated as equality. All sign tests and reported budget comparisons use integers or rational arithmetic.

| Prime | \(K\) | \(a,m\) | First two ticks on \(K\) | First two ticks on \(K\cup aK\) |
|---:|---|---|---:|---:|
| 61 | \(1,15,16,57\) | 15, 3 | 393442, 524590 | 360655, 524590 |
| 73 | \(1,3,9,70\) | −1, 2 | 438356, 438356 | 328767, 392962 |
| 229 | \(1,12,15,26,147,184,193\) | 173, 5 | 342163, 366549 | 313129, 340012 |
| 457 | \(1,2,8,9,58,65,116,152,262,408\) | 51, 3 | 357471, 390597 | 329103, 347469 |

Each listed multiplier maximizes the nonidentity overlap for that clique. At 61 the chain is \(16,57,1,15\), with \(k>\sqrt{61}/2,\ s=5<3\sqrt{61}/4\) and \(d_{61}(5)>0\). At 229 the two chains are \(26,147,12,15\) and \(193,184,1\); again \(d_{229}(9)>0\). Both fail pointwise-square clique closure. Thus the new sufficient criterion applies to actual finite inputs outside the R209 single-coset / R210 square-image hypotheses (at 61 and 229 the exhibited chains are partial, and a square coset of an odd subgroup would have a square-image clique). At 457, \(s=17\) gives \(d_{457}(17)<0\), even though the computed union's second eigenvalue exceeds \(0.347p\).

At 73 the separate invariant clique \(K=(1,2,-1,-2)\) has two complete orbits under \(-1\). Equation (5) gives \(H^+=\left(\begin{smallmatrix}32&-8\\-8&32\end{smallmatrix}\right)\) and \(H^-=40I\) in representatives \(1,2\). Its full minimum is \(24/73\) after normalization. This tests both sectors. It is a different clique from the zero-overlap-mass example.

For a finite census we imposed \(\epsilon=1/20,\ \eta=1/2\) and at least two directed quotient pairs. The program enumerates every clique of every eligible size containing \(1\) at each listed prime by increasing labels and intersection of all adjacency conditions. Scaling any nonempty clique by the inverse of one label reaches a rooted clique and preserves all the statistics. Counts are of distinct rooted cliques, with no further orbit division. The minimum tick is taken over the entire class at that prime.

| \(p\) | 17 | 29 | 37 | 41 | 53 | 61 | 73 | 89 | 97 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rooted cliques | 1 | 6 | 4 | 8 | 20 | 20 | 40 | 0 | 20 |
| Smallest Gram tick | 470588 | 344827 | 282594 | 269651 | 261579 | 393442 | 328767 | — | 351995 |

For the square controls, the checker uses \(\mathbb F_r[u]/(u^2-d)\) with \(d\) the least positive nonsquare, and encodes \(x+yu\) as \(x+ry\). At \(r=5,7,13,19,29,31,41,43\) the full subfield Gram has zero row sums. On the first \(k\) downstairs labels at the largest numerical size, the first Gram ticks are respectively 160000, 135496, 181054, 173883, 152497, 154221, 153520, 151880. For the half subgroups at \(r=29,31\) they are 199762 and 299687 with complete overlap. At \(q=49\), the separate order-four orbit of \(a=21\) in this encoding has Gram minimum 16, attained by the alternating unit vector; its R208 centered score is \(73/1176\) after normalization. Its Gram minimum is positive even though that signed score attains the finite completion optimum recorded in R208.

For (6), take the first \(k\) labels at the maximal numerical window and match all antipodal pairs. These exact finite budgets distinguish the joint test from the raw estimate.

| \(q,\ k,\ m\) | Matched pairs | Floor of \(10^6\|B\|_F^2/n^2\) | Floor of \(10^6 J_{-1}/n^2\) | Full minimum tick |
|---|---:|---:|---:|---:|
| \(61^2,42,24\) | 12 | 1031712 | 901730 | 150884 |
| \(71^2,49,28\) | 14 | 1025991 | 894941 | 145417 |

In both cases the raw budget exceeds one and the matched budget is strictly below one. This is a finite test of the inequality. The positive cofinal subfield limit above uses the separate signed operator estimate from R211.

Replay from the checkout root, using Python 3.12.11, NumPy 2.3.5 and python-flint 0.9.0:

~~~sh
.venv/bin/python -B research/paley-215-quotient-controls.py
shasum -a 256 research/paley-215-quotient-controls.py
set -o pipefail
.venv/bin/python -B research/paley-215-quotient-controls.py | shasum -a 256
~~~

The complete replay exited zero. Source SHA-256 is \(\texttt{2e33665de0c99a05c5b562dbeacd939bd1eaf52827a9203a2cb4ae08e22eeab8}\); stdout SHA-256 is \(\texttt{c203c4e81317fec14aef36e936dcee70de0864c6b93cc6cb29d6530033148026}\). [Replay program](paley-215-quotient-controls.py)

## Verdict

**The implication for every fixed positive overlap fraction remains open.** The rank-two bound excludes a second near-null direction on every clique in the window. Under the additional union-size margin, a near-null vector must be approximately invariant up to sign under the actual dilation and must put asymptotically all its mass on cycles or increasingly long chains (in the sense of the fixed-\(L\) test). This proves a uniform first-eigenvalue gap if those components occupy at most \((1/2-\kappa)\sqrt p\) vertices for some fixed cutoff and margin. Where this applies the mass conclusion is derived. The finite \(p=73\) example precludes assigning overlap mass to arbitrary minimizers from occupancy alone.

Two obligations remain. In the union-size subwindow, test the signed orbit sums (5) on a large core for bounded order, or rule out near-null mass on long chains at growing order. Outside that subwindow, the first discriminating test is a uniform two-smallest-eigenvalue sum on the union; the sufficient test (6) asks directly whether matched trace rows save a fixed margin in the squared norm budget. Failure of either sufficient test would concern that construction. A refutation of the proposed prime gap requires a cofinal sequence of actual eligible prime cliques and signed vectors of energy \(o(p)\); none was obtained.

Finally, one repeated quotient supplies only one term \(m(a)^2\) in the multiplicative energy. Conversely \(\mathcal E_\times(K)\le k^2+\max_{a\ne1}m(a)(k^2-k)\) forces unbounded nonidentity multiplicity when \(\mathcal E_\times/k^2\to\infty\), with no linear lower bound supplied by that counting argument. The diffuse high-energy case, the unrestricted completion, and the ordinary prime theta limit remain open.
