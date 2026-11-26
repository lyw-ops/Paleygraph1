## Dispatch-blind assessment

The study gives an internally consistent argument for a fixed asymptotic gap for odd-order subgroup clique indicators at primes \(p\equiv5\pmod 8\). Its decisive step is a comparison of **two bounds on the same count**: the number of nonsquare dilation cosets that produce at most three repeated quotient values. The finite scan supplies examples and controls. The all-prime conclusion rests on the mathematical bounds.

### Shared estimates and inputs

| Dependency | Where it enters |
|---|---|
| For \(U=L\cup(-L)\), the only nonsquare differences are the antipodal differences \(2U\), each with one ordered representation. | This gives both the old Rayleigh bound \(m-N\le5\) and the new mixed-energy identity. The Rayleigh bound is used again to close the \(m>N\) and small-\(N\) cases. |
| The mixed energy of \(U\) and \(cU\) counts collisions among \((1+ca)^m\). | Dividing the off-diagonal energy by \(2m\) counts unordered pairs of equal quotient values. This bounds the excess \(e_c\), with possible strict inequality at multiplicity three or higher. Summing over the \(N/2\) nonsquare parameters gives \(\sum e_c\le m-2\), hence \(G\ge N/2-(m-2)/4\) parameters with \(e_c\le3\). This is an average estimate. |
| Every one of those \(G\) parameters is a root of the same Hankel determinant. | The duplicate factors give a kernel vector. The degree bound and nonvanishing at \(T=0\) give \(G\le4(\max(N-m,0)+7)\). Only the implication from low excess to a root is needed. |
| The signed codegree formula, Hasse bound and subgroup character decomposition convert size into score. | They yield the indicator bound \(\limsup\lambda/p\le\sqrt{14/15}/8\) and control the nontrivial modes separately. The leakage consequence reuses the exact score identity. Neither a uniform subgroup trace estimate nor the cited one-shift theorem is needed for the size bound. |

### Controls and possible duplication

The two checkers overlap at the collision identity. The field checker counts representations of \(x+cy\) directly on small controls. The Hankel checker counts pairs of equal quotient values against \(r_U(2c)+r_U(2/c)\) on actual prime cliques. The example \(p=2269,\ |L|=9\) also appears in the signed-score data and as \(m=18\) in the determinant test. These comparisons exercise different consequences of a common input. Likewise, reconstructing selected subgroups as roots of \(X^k-1\) cross-checks the generator-based scan, and comparing Newton sums with direct factor products cross-checks the polynomial implementation.

The actual clique tests at \(p=2269,10253\) report that all \(63,233\) nonsquare parameters, respectively, have low excess. Both examples have \(N\) much larger than \(m\). The four near-critical **nonclique** controls exercise the algebra for \(N=m\) and both signs of \(N-m\). The synthetic lists exercise each excess \(0,1,2,3\) without requiring that the list arise from a dilation. Together these tests cover distinct parts of the argument. The reported scan of 19,623 primes through \(10^6\) gives finite evidence only. I did not replay either checker.

The earlier optimization values are separate comparisons. At \(37\), the indicator gives \(-28/333\) and each nontrivial mode gives \(14/333\), while the quoted full-dual interval is near \(0.083843\). At \(49\), the subfield indicator gives \(19/1176\), while the quoted full and clique optima are \(73/1176\). The square fields \(25,49\) test subfield behavior with \(\chi(2)=1\). The field of order \(125\) tests the distinction between field order and characteristic even when the order is \(5\bmod8\). Its indicator calculation does not replay the earlier full-versus-clique separation.

### Claims requiring independent validation

1. **The passage from differences to good parameters.** Check the antipodal uniqueness, the two contributions to the mixed energy, the factor \(2m\), and the passage from nonsquare elements \(c\) to distinct \(c^m\). A normalization error here changes the coefficient in the final gap.
2. **The uniform determinant obstruction.** Check the degree bound in \(T\), the missing-factor degree \(N-m+e_c\), and the coefficient window through \(s+6<N\). The crucial nonvanishing claim requires that the row scalings be invertible modulo \(p\) and that the four scaled cubics be independent. Sample determinants cannot establish this for all \(m,N\). The characteristic bound is essential.
3. **The finite cases and the score conclusion.** Comparing the two bounds on \(G\) gives \(15m\le14N+110\) when \(m\le N\). When \(m>N\), it gives only \(2N-m\le110\), so the threshold \(13801\) also depends on \(m-N\le5\). For the score, independently check the sign of the cubic sum, the zero diagonal, the normalization by \(p\), and the bound for every nontrivial character. The claim covering primes \(1\bmod8\) additionally depends on the cited earlier argument.
4. **The proposed extensions.** For a bounded union of cosets, the repeat count needs its own normalization by the subgroup size \(g\), and the specialization at zero has several factors. Uniform determinant nonvanishing remains open there. The proposed weighted second-moment loss for general high-energy cliques is a separate estimate. The unrestricted completion gain and ordinary prime theta limit remain open.

**Dispatch and timing are unknown.** The text identifies mathematical overlap and deliberate implementation cross-checks. It supplies no recorded candidate ID, selected missions, launch record, timestamps or pre-dispatch comparison. Whether separate workers duplicated an estimate, whether anyone recognized the overlap before launch, and whether a comparison would have changed dispatch are all unknown. The workflow describes how such evidence would be recorded. This assessment establishes neither execution history nor independent mathematical certification.

---

## Post-lock mathematical review

# Paley R209 independent referee report

**I recommend accepting R209’s refutation of indicator saturation for the assigned family.** For primes \(p\equiv5\pmod8\), uniformly over odd-order multiplicative subgroups \(L\subset Q\) that are local cliques, the centered R208 indicator score satisfies
\[
\limsup_{p\to\infty}\max_L\frac{\lambda(L)}p
\le \frac{\sqrt{14/15}}8 < \frac18.
\]
The proof excludes the necessary subgroup *size* before any estimate on the signed mean elliptic trace is needed. I independently derived the finite inequality, obtained a closed formula for the decisive determinant, and reproduced the reported finite results with two fresh exact programs.

I found no mathematical correction needed for the submitted bound. One citation should credit **Shkredov and Vyugin** jointly. Below I also give a separate referee argument for the proposed bounded-coset follow-up. That extension goes beyond the submitted theorem and merits its own review. The unrestricted prime completion saving and the ordinary theta limit remain open.

## Dispatch and inherited comparisons

The pre-dispatch snapshot selected exactly `odd-subgroup-indicator-deficit`. The inflight manifest records exactly that research lane as started and completed. On November 25 UTC, the assessed snapshot was captured at 16:59:57, the pre-spawn timestamp was sampled at 17:01:32, session metadata followed at 17:01:41, and the research final arrived at 17:17:13. The independent blind request followed at 17:17:27 and its final was locked at 17:18:49. I verified the bound hashes for the coordinator, checkpoint, snapshot, mission, mission inputs, and frozen research files. [Pre-dispatch snapshot](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r209-independent-jmi58sc_/sources/coordination/shared-obligations/round-209-before.json) · [Inflight manifest](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r209-independent-jmi58sc_/sources/coordination/round-209-inflight.json)

The empty per-call candidate list and empty `known_shared` list agree with the single-lane selection. The snapshot explicitly recognized R208’s subgroup block, exclusion of nontrivial modes, opposing size coefficients \(1/2\), and exact \(p=37\) comparison. It also identified the two square-field controls and \(125\) before launch. R208’s original prime table used \(41,97,401\), all \(1\bmod8\). Its referee had already added \(37\equiv5\bmod8\). Reproducing that case was deliberate.

The mixed **additive** energy of \(U,cU\) in R209 serves a different purpose from R208’s proposed **multiplicative** quotient-energy bound on general cliques. Neither that broader bound nor the weighted trace-second-moment option was dispatched alongside R209. The two submitted checkers cross-check parts of one argument. The records give no discovery times for its energy identity, interpolation step, or individual implementations. **I find no missed between-call overlap and would make no change to the R209 dispatch.**

## Centering, sign and the necessary endpoint

Let \(n=(p-1)/2\), \(d=(p-5)/4\), and \(A\) be the local adjacency matrix on the nonzero squares \(Q\). The R208 matrix is
\[
C=A^2-\frac{d^2}{n}J-\left(d-\frac{d^2}{n}\right)I .
\]
Set \(S_{xy}=\chi(x-y)\) on \(Q\). Then \(2A=S+J-I\) and \(SJ=-J\). For \(a\in Q\setminus\{1\}\), restricting the quadratic correlation to square rows gives
\[
(S^2)_{1a}=\frac{\tau(a)-2}{2}.
\]
The unrestricted two-character sum is \(-1\), and its term at field zero is \(+1\). Expanding \(A^2\) on an edge therefore gives
\[
(A^2)_{1a}=\frac{\tau(a)}8+\frac{n-7}{4},
\qquad
C_{1a}=\frac{\tau(a)}8-\left(\frac34+\frac1n\right).
\]
The diagonal is zero by definition. Counting points on \(y^2=t(t-1)(t-a)\), including the point at infinity, gives \(\#E_a=p+1+\tau(a)\). Thus the conventional Frobenius trace is **\(-\tau(a)\)**. Hasse applies at every \(a\in L\setminus\{1\}\), where the cubic has three distinct roots. I checked the theorem and its normalization against Sutherland’s proof. [Hasse’s theorem, Theorem 8.1](https://math.mit.edu/classes/18.783/2015/LectureNotes8.pdf)

Write \(k=|L|\), \(v=1_L/\sqrt k\), and \(b=3/4+1/n\). Each subgroup ratio occurs \(k\) times among ordered pairs, so
\[
\lambda=v^*Cv=\frac18\sum_{a\ne1}\tau(a)-b(k-1),
\]
where the sum is over \(L\). For \(F(t)=\sum_{a\in L}\chi(t-a)\), quadratic correlation gives \(\sum_tF(t)^2=pk-k^2\), and \(F(0)=k\). Expanding the signed sum and scaling each ordered pair by its first subgroup element gives \(k^{-1}\sum_t\chi(t)F(t)^2=\sum_{a\ne1}\tau(a)-1\). The \(-1\) is the singular diagonal cubic sum. Splitting the rows at zero, squares and nonsquares yields
\[
\sum_{a\ne1}\tau(a)=p+1-2k-2\|Mv\|^2,\qquad
h_*-\lambda=(1+1/n)k+\tfrac14\|Mv\|^2,
\quad h_*=(p+7)/8+1/n .
\]

Since \(k\) is odd, squaring permutes \(L\) and \(-1\notin L\). For distinct \(x,y\in L\), both \(x-y\) and \(x^2-y^2\) are nonzero squares, hence so is \(x+y\). This sum observation appears explicitly in Lev’s 2014 question. Here \(-1\) is a square and \(2\) is a nonsquare. Consequently \(U=L\cup(-L)\) is a subgroup of \(Q\) of size \(m=2k\), and its only nonsquare differences are \(2u\), each represented by the single ordered pair \((u,-u)\). The full sign matrix squares to \(pI-J\), while its unit indicator quotient on \(U\) is \(m-3\). For \(m\ge3\), this gives \((m-3)^2\le p\) and, writing \(p=mN+1\), \(m-N\le5\) by integrality. [Lev’s subgroup-clique question](https://mathoverflow.net/questions/180697/subgroup-cliques-in-the-paley-graph)

The old size bound and Hasse now give the exact endpoint test. Along a cofinal saturating sequence, \(k/\sqrt p\to1/2\) and the mean of \(\tau(a)/(2\sqrt p)\) over \(L\setminus\{1\}\) tends to **\(+1\)**. Conversely those two limits imply \(\lambda/p\to1/8\). This follows directly by multiplying the signed mean by \((k-1)/(4\sqrt p)\) in the normalized score.

## Mixed energy and the count of distinct parameters

Let \(r(z)\) count ordered differences from \(U\). It is constant on each nonzero \(U\)-coset, \(r(0)=m\), its nonsquare restriction is \(1_{2U}\), and \(\sum_{z\in Q}r(z)=m^2-2m\). For every nonsquare \(c\),
\[
\mathcal E(U,cU)=\sum_z r(z)r(z/c)
=m^2+m r(2/c)+m r(2c).
\]
Indeed, the nonzero nonsquare \(z\) contributing to the sum run through \(2U\). The square \(z\) contributing run through \(2cU\). This accounts separately for the inverse dilation even when the two resulting \(r\)-values coincide.

No \(x+cy\) vanishes, since that would give \(c=-x/y\in Q\). For fixed \(z\ne0\), write \(a=y/x\). A representation with this ratio exists exactly when \(z/(1+ca)\in U\), and then \(x,y\) are unique. Thus the number of representations is \(\nu_c(z^m)\), where \(\nu_c\) counts the list \((1+ca)^m\), \(a\in U\). Each output coset has \(m\) elements. Subtracting the \(m^2\) identical-pair collisions and dividing by \(2m\) gives
\[
e_c=m-|\operatorname{supp}\nu_c|
\le\sum_y\binom{\nu_c(y)}2
=\tfrac12\bigl(r(2c)+r(2/c)\bigr).
\]

Both \(c\mapsto2c\) and \(c\mapsto2/c\) biject nonsquares with squares. The mean of the right side is \(2(m-2)/N\). The power map has kernel \(U\subset Q\), so the nonsquares give exactly \(N/2\) distinct parameters \(t=c^m\), with equal fiber sizes. Summed over those parameters, the unordered collision-pair count is **exactly \(m-2\)**. The excess sum is at most \(m-2\). Therefore the number \(G\) with \(e_c\le3\) satisfies
\[
G\ge N/2-\lfloor(m-2)/4\rfloor.
\]
Here \(m=2k\equiv2\bmod4\), so the displayed lower bound in R209 loses nothing to rounding.

I also checked the optional one-shift comparison. Shkredov–Vyugin, Corollary 1.2 with one shift, gives \(r(z)\le8(m^{1/3}+1)^2\) for **every** nonzero \(z\), subject to its fixed lower cutoff on \(m\) and \(p\ge4m(m^{1/3}+1)\). Both conditions eventually hold under hypothetical \(m\sim\sqrt p\). The energy excess is then \(O(m^{5/3})=o(p)\) uniformly in nonsquare \(c\). Since a multiplicity \(j\ge2\) contributes at least \(j\) to \(j(j-1)\), there would be \(p-o(p)\) uniquely represented values for every such \(c\). This verifies the application of the published result. The root-count proof uses only the elementary average above. [Shkredov and Vyugin, Corollary 1.2](https://arxiv.org/pdf/1102.1172)

## Polynomial restriction and a separate determinant evaluation

Work with indeterminate \(c\). The coefficient of \(W^j\) in \(\prod_{a\in U}(1-(1+ca)^mW)\) has \(c\)-degree at most \(mj\). Multiplying \(c\) by a generator of \(U\) permutes the factors as a polynomial identity. Thus every surviving exponent is divisible by \(m\), giving a coefficient of degree at most \(j\) in \(T=c^m\). Since the constant term in \(W\) is one, inversion gives \(A_0=1\) and
\[
A_j=-\sum_{\ell=1}^{j}([W^\ell]P_T)A_{j-\ell},
\qquad \deg_T A_j\le j.
\]

At a good parameter, the duplicate-factor polynomial \(E\) has degree \(e_c\le3\), with \(E(0)=1\). The missing-factor polynomial \(D\) has degree \(N-m+e_c\), since \(m-e_c\) distinct members of \(\mu_N\) occur. Hence \(E/P_t=D/(1-W^N)\). With \(s=(N-m)_++4\), one has \(\deg D<s\). Also \(s+6<N\) whenever \(\min(m,N)>10\), on either side of \(m=N\). The coefficients at \(s+3,\ldots,s+6\) vanish. They give the four row equations for \(H_{ij}=A_{s+i+j}\) with nonzero kernel vector \((E_3,E_2,E_1,1)\). Every determinant term has degree at most \(4s+12\).

I obtained the following independent specialization:
\[
\boxed{\displaystyle
\det H(0)=12\prod_{j=0}^3
\frac{(m+s+j-1)!}{(m-1-j)!\,(s+j+3)!}\pmod p.}
\]
Indeed, \(A_x(0)=\binom{m+x-1}{m-1}\). Replace row \(i\) by the \(i\)-th forward difference from the first row. This triangular operation preserves the determinant and leaves entry \(\binom{m+s+j-1}{m-1-i}\). After extracting the row and column factorials in the formula, the remaining row polynomials, evaluated at \(x=s+j\), are \((x+i+1)_{3-i}\) in rising-factorial notation. They are monic of degrees \(3,2,1,0\). Their determinant is the four-point Vandermonde \(12\), since reversing four rows has positive sign.

All factorial arguments in the original entries are at most \(m+s+5<p=mN+1\). The extracted factorials also have nonnegative arguments below \(p\), and \(12\ne0\bmod p\). This proves nonvanishing for every admissible pair in the stated window. Replacing the characteristic \(p\) by the cardinality of an extension field would invalidate that argument.

The distinct good parameters are therefore roots of a nonzero polynomial, giving
\[
N/2-(m-2)/4\le4\bigl((N-m)_++7\bigr).
\]
For \(m\le N\) this gives \(15m\le14N+110\), which is precisely \(15m^2\le14(p-1)+110m\). For \(m>N\) it gives \(2N-m\le110\). Combining with \(m-N\le5\) gives \(N\le115\), \(m\le120\), and \(p\le13801\). If \(N\le10<m\), the old bound gives \(m\le15\) and \(p\le151\). Finally, \(m\le10\) contributes vanishing normalized score as \(p\) grows.

These cases cover **every** large eligible prime, including sequences moving between size regimes. Uniformly,
\[
\frac{k}{\sqrt p}\le \frac12\sqrt{14/15}+O(p^{-1/2}),\qquad
\frac{\|Mv\|^2}{p}\ge \frac{1-\sqrt{14/15}}2-o(1).
\]
Any fixed score loss smaller than \((1-\sqrt{14/15})/8\) holds eventually for all the indicators. The quantifier is stronger than a pointwise strict inequality or a density-one assertion.

## Signed modes, square controls and completion scope

On odd \(L\), inversion symmetry permits taking real parts in a character eigenvalue. For nontrivial \(\psi\), \(\psi^2\) is nontrivial, so \(\sum_L(\Re\psi)^2=k/2\), while \(\sum_{a\ne1}\psi(a)=-1\). Hasse and Cauchy–Schwarz give \(\lambda_\psi\le b+\sqrt p\,k/(4\sqrt2)\). This recovers R208’s exclusion of those modes. A square multiplier transports the entire block to its coset, and an arbitrary complex unit vector has a convex combination of its character eigenvalues as its score.

At primes \(1\bmod8\), \(2\) is square, so \(U\cup\{0\}\) is a clique. Hanson–Petridis Corollary 1.5 with \(d'=(p-1)/2\) gives \(m(m+1)\le(p-1)/2\). This is a prime-field theorem with the hypothesis on **all nonzero differences**. Together with the absolute trace bound it gives the inherited normalized limsup \(1/(8\sqrt2)\) for these cosets. I verified the statement and application, without reproving Hanson–Petridis. [Hanson and Petridis, Theorem 1.2 and Corollary 1.5](https://arxiv.org/pdf/1905.09134)

For \(q=r^2\), the full subfield indicator behaves differently for a concrete reason. For nonsquare \(t\), the base-field character sum of \((x-t)(x-t^r)\) over \(x\in\mathbb F_r\) is \(-1\) by quadratic correlation. Its \(x=0\) term is already \(-1\), since \(\chi_r(Nt)=\chi_q(t)\). Hence \(M1_{\mathbb F_r^\times}=0\). Substituting \(k=r-1\) in the deficit gives the score \(h_*-(q+1)/(r+1)\) for either odd root class.

A cofinal saturating *prime* indicator would have supplied a feasible trace-one clique dual lower bound, squeezed against R201’s upper bound \(h_*/p\to1/8\) on the same sequence. R209 removes that witness mechanism. An upper bound on this family supplies no upper bound on the full PSD dual. [R208 independent mathematical review](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r209-independent-jmi58sc_/sources/research/gpt-isolated-audit-208.md)

## Independent exact computation

Both audit programs use the Python standard library. They ran to completion with exit code zero. These are the exact commands from the packet root.

```sh
python3 -B research/paley-209-audit-fields.py --limit 1000000
python3 -B research/paley-209-audit-algebra.py
```

The field audit generated the odd part of each prime multiplicative group and tested **all 146,383 nontrivial odd orders** across 19,623 eligible primes. It included the 82,915 orders outside the old Rayleigh cut. Among the 2,996 candidates inside that cut with \(k\ge(2/5)\sqrt p\), only \((37,3)\) was a clique. The largest observed \(k^2/p\) was \(9/37\), and the largest order was \(21\), attained at eleven primes. Selected subgroups were reconstructed as roots of \(X^k-1\). I evaluated centered entries by direct common-neighbor bit counts, cubic signs by parity of three sign masks, and leakage by counting nonsquare rows with each possible number of negative columns. [Executable field audit](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r209-independent-jmi58sc_/sources/research/paley-209-audit-fields.py)

| \(q\) | \(k\) | Signed mean \(\tau\) | \(\lambda/q\) | \(\|Mv\|^2\) |
|---:|---:|---:|---:|---:|
| 25 | 4 | \(6\) | \(-1/100\) | 0 |
| 49 | 6 | \(38/5\) | \(19/1176\) | 0 |
| 49 | 3 | \(14\) | \(23/588\) | 8 |
| 125 | 1 | empty | \(0\) | 62 |
| 37 | 3 | \(-6\) | \(-28/333\) | 22 |
| 541 | 5 | \(18\) | \(808/73035\) | 230 |
| 2,269 | 9 | \(18\) | \(6800/1286523\) | 1,054 |
| 10,253 | 11 | \(-294/5\) | \(-207608/26278439\) | 5,410 |
| 12,781 | 15 | \(-162/7\) | \(-162952/40835295\) | 6,538 |
| 107,101 | 21 | \(-166/5\) | \(-524792/573525855\) | 53,862 |
| 963,397 | 21 | \(-606/5\) | \(-76589992/232033204053\) | 482,890 |

At \(37\), both nontrivial modes give \(14/333\). At \(125=5^3\), the order-31 subgroup fails cliquehood. The earlier \(37\) full-dual interval, the exact \(49\) full and clique optimum \(73/1176\), and the \(125\) full/clique separation are prior R208 certificates. I checked the comparisons against the accepted report and did not rerun those optimizations.

For the near-critical algebra controls, I computed \(P_t(w)\) as the resultant of \(X^m-t\) and \(1-w(1+X)^m\). This works even when \(t\) has no \(m\)-th root in the field. I interpolated in \(w\), computed the inverse coefficients, and checked the degree-bounded interpolants and determinants at **every field element**. Separate direct products tested the allowed cosets. Synthetic lists tested excesses \(0,1,2,3\), including concentrating all three duplicates in a single letter. [Executable algebra audit](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r209-independent-jmi58sc_/sources/research/paley-209-audit-algebra.py)

| Nonclique \((p,m,N)\) | Determinant degree | Constant mod \(p\) | Roots in \(\mathbb F_p\) |
|---|---:|---:|---:|
| \((197,14,14)\) | 28 | 121 | 4 |
| \((397,18,22)\) | 44 | 380 | 2 |
| \((397,22,18)\) | 28 | 113 | 2 |
| \((677,26,26)\) | 28 | 464 | 2 |

For the actual cliques \((p,m)=(2269,18),(10253,22)\), direct ordered-pair counts reproduced total excesses \(16,20\), good-parameter counts \(63,233\), and determinant constants \(1604,6136\). Every nonsquare coset was tested, including the exchange \(r(2c)\leftrightarrow r(2/c)\) under inversion. These actual examples are far from \(m=N\). The nonclique controls test the polynomial argument at the critical scale without supplying clique-energy evidence there.

## Referee extension and next task

**The fixed-number-of-cosets test admits a rectangular-matrix argument.** Suppose \(p\equiv5\bmod8\), \(K\subset Q\) and its square image are cliques, and \(U=K\cup(-K)\) is the union of \(h\) distinct cosets of a subgroup of order \(g\), with \(h\) fixed. Put \(u=hg\), \(N'=(p-1)/g\), and \(M'=h^2g\). The antipodal difference property still holds. A saturating sequence would require \(u\sim\sqrt p\) by the signed entry bound and the Rayleigh bound on \(U\). Hence \(M'\sim N'\).

For a nonsquare \(c\), the quotient list consists of the \(M'\) letters \((u_i+cu_j a)^g\), \(a\in G\), over ordered coset pairs \(i,j\). Grouping the representations of \(x+cy\) by output \(G\)-coset divides the excess energy by \(2g\). Before averaging, its numerator is \(\sum_{x\in U}(r(2cx)+r(2x/c))\). Thus the mean duplicate excess is at most
\[
\frac{2h(u^2-2u)}{p-1}=2h+o(1).
\]
With \(d_0=4h\), a positive fraction of the \(N'/2\) nonsquare parameters have excess at most \(d_0\). As before, the inverse coefficient \(A_j(T)\) has degree at most \(j\) in \(T=c^g\).

Set \(S=(N'-M')_++d_0+1\) and \(\ell=h+d_0\). Use the matrix
\[
\bigl(A_{S+i-j}(T)\bigr)_{0\le i<\ell,\ 0\le j\le d_0}.
\]
Every good parameter gives it a kernel vector by the missing-factor identity. The window fits since \(S=o(N')\) and \(h,d_0\) are fixed. At zero the inverse series is \(B^{-u}\), where \(B(W)=\prod_i(1-u_i^gW)\).

To see full column rank at zero, suppose a nonzero polynomial \(E\) of degree at most \(d_0\) annihilates the window. Truncating below \(S\) gives a nonzero \(D\) of degree \(<S\) such that \(E/B^u=D+O(W^{S+\ell})\). The polynomial
\[
BE D'-(BE'-uB'E)D
\]
then vanishes to order at least \(S+\ell-1\), while its degree is at most \(S+\ell-2\). It is identically zero. Therefore \((DB^u/E)'=0\). Along the proposed critical sequence both numerator and denominator have degree \(<p\), so a rational function of zero derivative must be constant. This is impossible because \(\deg(DB^u)\ge hu>d_0\). Some maximal minor is consequently nonzero at zero. Its degree in \(T\) is at most \((d_0+1)(S+\ell-1)=o(N')\), contradicting its positive proportion of distinct roots. This excludes the endpoint for each fixed \(h\).

The distinction between one prescribed minor and full column rank matters in exact arithmetic. At \((p,g,h)=(397,6,3)\), the normalized letters \((1,34,362)\) made the first square minor singular, while the rectangular matrix retained full column rank. All 496 normalized configurations there passed the rank test. These are algebra controls. Separately, an actual doubled clique at \((853,6,2)\) gave total excess \(40\) over 71 nonsquare parameters.

**I would first have the short rectangular argument reviewed as a separate extension, then prioritize R208’s weighted second moment on general large, high-energy prime cliques.** For \(m_K(a)=|K\cap aK|\), the target
\[
\sum_{a\ne1}m_K(a)\tau(a)^2\le(1-\eta)p^2
\]
with a fixed \(\eta>0\) bounds the squared Frobenius norm of the zero-diagonal trace block. It would give \(\lambda_{\max}(C_{KK})\le b+\sqrt{1-\eta}\,p/8\) without a coset decomposition or square-image hypothesis. A violation would identify supports for a signed spectral test. It would still take a witnessing vector to establish saturation. Even a uniform exclusion of all clique-supported witnesses leaves general PSD duals and the original ordinary Lovász theta limit to be decided.