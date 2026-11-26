# Dispatch-blind dependency review

The study’s strongest general conclusion concerns the **second** eigenvalue. For every eligible prime clique \(K\), the stated bound gives \(\liminf \lambda_2(G_K)/p\ge 1/2-\sqrt2/3>0\). One signed direction can still have energy \(o(p)\). The study excludes that direction under additional conditions on \(K\cup aK\) and the components of \(x\mapsto ax\). The implication from a fixed positive overlap fraction alone, and the ordinary prime Lovász theta limit, remain open.

## Shared estimates and possible duplication

| Shared input or estimate | Where it is reused | What still requires separate work |
|---|---|---|
| The Gram formula on square columns and Hasse’s bound \(\lvert G_{xy}\rvert\le 1+\sqrt p\) for \(x\ne y\) | The rank-two estimate, the small-support lower bound, and the \(O(\sqrt p)\) norm bound for the two reciprocal-quotient diagonals | A frequent quotient controls the locations of entries. A leading-order improvement from matched rows needs information across the other columns. |
| The real rank-two projection inequality \(\sum_{ij}\lvert P_{ij}\rvert\le 4s/3\) | The lower bound on \(\lambda_1(G_K)+\lambda_2(G_K)\) and the same bound on \(S=K\cup aK\) | These are two applications of one estimate. Beyond the \(3\sqrt p/4\) cutoff, the bound loses its positive margin. A stronger union estimate must account for the cross Gram between the two exclusive parts of \(S\), which need not form a clique. |
| Dilation covariance and the equal energies of \(v,U_av\) | The signed autocorrelation inequality, concentration on both overlaps, the chain argument, and the bounded-order sector reduction | \(G_{aK}\) is a permuted copy of \(G_K\). The additional information comes from placing both vectors in the same union and controlling their angle. |
| The small-support Gram bound together with \(\|M\|\le\sqrt p\) | Positive mass on an overlap when its complement is small, and exclusion of a near-null vector when the long-chain and cycle core is small | Both arguments split the same vector and control the discarded part. Counting vertices in a large core and bounding signed energies on that core are distinct obligations. |

The central dependency is explicit. Writing \(b=\langle v,U_av\rangle\), the two-vector argument gives
\[
\|Mv\|^2\ \ge\ \tfrac12\bigl(\lambda_1(G_S)+\lambda_2(G_S)\bigr)(1-|b|).
\]
A uniform order-\(p\) bound on the union sum forces a near-null vector to be approximately invariant up to sign. Since \(G_S\) is positive semidefinite, an order-\(p\) lower bound on its **second eigenvalue** would settle the same union estimate, within a factor of two. Those two proposed tests substantially overlap. Either leaves the almost invariant direction to resolve. For bounded multiplier order this calls for the allowed \(H^\sigma\) minima on complete orbits, including signed combinations across orbits. For growing order, the fixed-chain-length argument leaves mass on increasingly long chains possible.

The matched-row budget \(J_a\) is a different sufficient test. It acts directly on \(K\) and could yield a first-eigenvalue gap without a union estimate. Its raw Frobenius term and determinant savings use the same rows and should be compared on the same input and matching. The guarantee of at least \(m/3\) disjoint pairs supplies neither their non-collinearity nor a margin below \(n^2\). Likewise, one large \(m(a)\) and large total multiplicative energy are distinct hypotheses. The counting inequality in the draft forces unbounded maximum multiplicity from diverging normalized energy, but supplies no fixed positive overlap fraction.

## What the controls distinguish

- **The two examples at \(p=73\) test different claims.** In the first, the displayed \(v\) is orthogonal to \(u\), so \(G=32I+4uu^\top\) makes it a minimizer with zero mass on the two matched vertices. This defeats an assertion about *every* minimizer at eligible primes. Its energy is \(32/73\) after normalization, leaving the cofinal near-null question untouched. The other clique tests both sign-sector matrices on two complete orbits.
- **The prime chain examples and census have finite scope.** The examples at 61 and 229 exhibit partial chains and failure of square-image clique closure. At 457 the analytic union bound loses its margin while the reported union spectrum retains one. The census counts rooted cliques at the listed primes with \(\epsilon=1/20,\eta=1/2\) and at least two directed pairs. Its counts, the four selected examples, and the two earlier route comparisons answer different questions.
- **Square-order controls distinguish size, invariance, and choice of vector.** The full subfield has an exact indicator null outside the upper size window. Trimmed subfield sets have the claimed limit \((1-c)/2\) for \(k/r\to c\), conditional here on the cited R211 operator estimate. The half-subgroup illustrates complete overlap with a positive limiting minimum. The order-four example at \(q=49\) distinguishes signed completion score from Gram nullity. At \(61^2\) and \(71^2\), the matched budget crosses below one on the very input where the raw budget exceeds one. That last comparison demonstrates a finite saving; a uniform saving on prime cliques remains unproved.

## Claims needing independent validation

1. **The rank-two and transport proofs carry the new general conclusion.** Check the weighted planar majorant, the treatment of zero rows, the subtraction of the projection diagonal, and the factor of two in passing from the eigenvalue sum to signed energy. Check the smooth-cubic hypotheses and normalization for Hasse at distinct ratios. The planar calculation is supplied in the draft and can be reviewed directly.
2. **The first-eigenvalue conclusions depend on their quantifiers.** Check that the union margin and chain cutoff are fixed, that two-cycles count as complete orbits, and that the small-core argument controls cancellation with the complement. For the bounded-order reduction, verify the common sign, the restriction \(\sigma^d=1\), and the unit-orbit normalization in (5). For (6), verify the disjoint matching count with directed involution edges and the determinant-over-trace bound. Failure of either sufficient test would leave the prime gap undecided.
3. **The imported results have distinct roles.** R208 supplies the bridge to the signed completion objective and the finite-prime full-rank claim used to turn a positive liminf into an all-primes constant. R211 supplies the quantitative operator error for subfield subsets; the full-subfield null alone does not give the trimmed limit. The comparisons with R209 and R210 require checking their precise coset and square-image hypotheses. The cited source texts are outside the enclosure.
4. **The numerical evidence warrants independent reconstruction.** The checker builds the Gram from every nonsquare row and cross-checks entries by cubic sums, but both computations share the field implementation. A replay should verify the field encoding, union columns, rooted enumeration, and strict endpoint convention for eigenvalue ticks. One precise distinction matters at \(q=49\): the checker exhibits an eigenvalue exactly equal to 16 and puts the minimum in the same tick. Exact minimality also needs an exact comparison at 16 or the integral spectrum calculation for that symmetric four-cycle Gram. The replay exit and hashes are reported by the draft; I did not independently reproduce them.

## Dispatch and timing

The draft reports one exported call and eight matching research inputs. The workflow distinguishes export from launch. The enclosure provides no pre-dispatch comparison, recorded shared-candidate ID for these estimates, or launch chronology. The dependencies above identify calculations that could be shared and controls worth comparing. Actual duplicated labor, prior recognition of an overlap, its timing, and whether a comparison would have changed dispatch are all **unknown**.

---

## Post-lock mathematical review

# R215 independent referee report

**Scoped verdict.** I recommend accepting the rank-two theorem, the signed transport inequality, and the first-eigenvalue gap under the stated union-size and component-size margins. The independent checker reproduced every displayed finite table. The R214 question for an arbitrary fixed positive overlap fraction remains open. I found one small-field qualification to the square controls and one difference between the finite census and the mission’s eligible class.

## Dispatch and inherited dependencies

The pre-dispatch comparison was captured on **2026-11-25 at 19:29:02.941 UTC**. It records one selected research lane, an assessed comparison, and empty shared-candidate lists. The inflight manifest records the request on **2026-11-26 at 05:15:21.673 UTC**, actual task start at **05:15:23.318**, and research final at **05:28:11.199**. The blind referee final was locked later, at **10:11:11.266**. I matched the coordinator, mission, comparison, checkpoint, all eight assigned inputs, and frozen research-file hashes against the packet.

This resolves the dispatch uncertainty in my frozen assessment. There was one recorded research assignment and no concurrent research lane in the comparison. The rank-two estimate on \(K\) and on \(K\cup aK\) was reuse within that assignment. The prior comparison explicitly recognized the R208 signed transform and objective, the narrower R209–210 structures, R214’s exclusion of bounded short-power capture, and intentional reuse of prime and square controls. In particular, R214 had already used the same ten-vertex clique at 457 for a different statistic. R211’s signed subfield operator estimate is an additional inherited dependency of the finished study. Its cited hash matches, although it was outside the eight-item mission list. The packet does not date the worker’s recognition of that dependency. I found no documented overlap that called for a dispatch change.

## Mathematical verification

**Signed rows and Hasse.** For distinct \(x,y\in Q\), put \(f(t)=\chi(t-x)\chi(t-y)\). Full-field correlation gives \(\sum_t f(t)=-1\), and \(f(0)=1\). Thus the sums on \(Q\) and \(N\) add to \(-2\). Their difference is \(\sum_t\chi(t)f(t)=\tau(y/x)\), by scaling by the square \(x\). The nonsquare-row entry is consequently \(G_{xy}=-1-\tau(y/x)/2\). On the diagonal each of the \(n\) nonsquare rows contributes one. For the off-diagonal ratio \(u=y/x\), the roots \(0,1,u\) are distinct in odd characteristic. The smooth projective curve \(Y^2=T(T-1)(T-u)\) has one rational point at infinity and \(p+1+\tau(u)\) points. Its Frobenius trace is therefore **\(-\tau(u)\)**, and \(|\tau(u)|\le 2\sqrt p\). This is exactly the finite-field elliptic-curve hypothesis and normalization of the pinned theorem. [Sutherland, MIT 18.783, Fall 2023, Theorem 7.3](https://math.mit.edu/classes/18.783/2023/LectureNotes7.pdf#page=1)

Square dilation gives \(MU_a=V_aM\), preserving energy on the full row set. The signed inner product is \(\sum_{x,ax\in K}v_xv_{ax}\). On an actual clique the matrix identity is
\[
h_*I-C_{KK}=(1+1/n)J+\tfrac14G_K.
\]
The first term in its unit-vector quadratic form is \(O(k)=o(p)\). Thus a cofinal near-null Gram vector would give the R208 signed clique witness. Also, the entries at \(a,a^{-1}\) alone have norm at most \(2(1+\sqrt p)\) as weighted partial permutations, with only one permutation for an involution.

**Sharp rank-two constant.** For \(t=|\cos u|\), nine times the proposed majorant minus nine times \(t\) is
\[
2-9t+11t^2-4t^4=(1-t)(t+2)(2t-1)^2\ge0.
\]
With \(w_i=r_i^2/2\), orthonormality gives \(\sum w_i=1\) and \(\sum w_i e^{2i\theta_i}=0\). The second- and fourth-harmonic difference kernels are positive semidefinite with trace one. The second annihilates constants. On nonnegative \(f\), the majorant therefore bounds the quadratic form by
\[
\tfrac23(\mathbb E f)^2+\tfrac7{18}\operatorname{Var}(f)
\le \tfrac23\mathbb E f^2.
\]
Taking \(f_i=1/r_i\) on nonzero rows gives \(\sum_{ij}|P_{ij}|\le4s/3\), including zero rows in the stated bound. Sharpness already occurs at \(s=3\) for \(P=I-J/3\), whose absolute entry sum is four. This proof is self-contained.

Subtracting the diagonal trace **two** gives the Ky Fan bound
\[
\lambda_1(G_S)+\lambda_2(G_S)\ge2d_p(s),\qquad
d_p(s)=(1+\sqrt p)\left(\frac{\sqrt p+1}{2}-\frac{2s}{3}\right).
\]
Hence \(\lambda_2\ge d_p(s)\), and \(k\le\sqrt{p/2}\) gives the claimed limiting constant \(1/2-\sqrt2/3>0\). The finite positivity cutoff for \(d_p(s)\) is \(s<3(\sqrt p+1)/4\). An order-\(p\) conclusion uses a fixed leading margin. R208’s prime full-rank argument covers the finitely many smaller eligible fields when promoting a positive liminf to a uniform constant: \(k<n\), and the middle coefficients of a putative column relation modulo \(p\) give a Vandermonde system. A singleton cannot have positive overlap under a nonidentity multiplier.

**Transport, paths, and cores.** Write \(b=\langle v,U_av\rangle\) and \(E=\|Mv\|^2\). The two outer products have span eigenvalues \(1\pm|b|\). Taking the Gram trace against their sum gives
\[
2E\ge(1-|b|)\bigl(\lambda_1(G_S)+\lambda_2(G_S)\bigr).
\]
This verifies the factor in (3). Using only the stated lower bound on \(\lambda_2\) would lose a factor of two. The endpoints \(|b|=1\) follow from positivity. The union cutoff gives \(d_p(s)/p\ge2\delta/3-o(1)\), and the sufficient overlap fraction at the top of the window is strictly \(\eta>2-3\sqrt2/4\). Near-nullity then forces \(\min_\sigma\|v-\sigma U_av\|^2=2(1-|b|)\to0\), so mass tends to one on both the source and target overlaps. The separate complement estimate gives the weaker \(\liminf\mu\ge\kappa/(1+\kappa)\) for \(\kappa=1/2-(1-\eta)/\sqrt2>0\), with threshold \(\eta>1-1/\sqrt2\).

An open path on \(j\) vertices has correlation radius \(\cos(\pi/(j+1))\). A complete two-cycle contributes \(2v_xv_{-x}\) and has radius one. Counting it as an open path would invalidate the gap. With fixed \(L\), near-nullity under the union margin forces mass onto cycles and chains longer than \(L\). If their vertex set \(D\) satisfies \(|D|\le(1/2-\kappa)\sqrt p\), entrywise coercivity on \(D\) and \(\|M\|\le\sqrt p\) give the claimed contradiction. For bounded order, the other shift eigenvalues are uniformly separated from the chosen sign. The normalized orbit basis gives exactly \(\sum_t\sigma^tG_{x_i,a^tx_j}\), including the diagonal and with no extra factor of the orbit length. The minus sector requires even order. For growing order the fixed-\(L\) argument leaves long chains open. A nonsquare \(1-a^j\) with \(j\le L\) really does exclude chains of \(j+1\) vertices and all full cycles.

**Matching.** A maximal matching covers the \(m\) directed edges, with at most three charged to a chosen pair and two on a complete two-cycle. For each pair its smaller row-Gram eigenvalue is at least determinant divided by trace. Summing the resulting upper bounds over disjoint **output** blocks proves \(\|B\|^2\le J_a\), with zero contribution at zero trace. The normalization is \(J_a/n^2\). A bound \(J_a/n^2\le1-\gamma\) gives \(\lambda_{\min}(G_K)\ge n(1-\sqrt{1-\gamma})\). The number of matched pairs alone supplies no such margin.

## Square orders and exact evidence

R211 explicitly bounds \(\|C_{KK}-(r/8-b)(J-I)\|\) by \(3r^{3/2}/8\) for arbitrary subfield subsets, using the zero-diagonal smooth trace block, for odd prime roots in **both** classes modulo four. Multiplication by eight gives the stated bound on \(T_K-r(J-I)\). The Gram error is half of that, \(3r^{3/2}/2\). The model minimum is \(n-(1+r/2)(k-1)\). Division by \(q=r^2\) gives \((1-c)/2\) when \(k/r\to c>0\), uniformly over the subsets. Thus the largest numerical size has limit \((1-1/\sqrt2)/2\), and the downstairs half-subgroup has limit \(1/4\). Inclusion-exclusion gives the claimed antipodal overlap fraction \(2-\sqrt2-o(1)\) at maximal size.

For the **full** subfield, summing the character of the norm quadratic over the base field gives \(-1\) at each nonsquare row. Removing \(x=0\) removes \(-1\), so the remaining row sum is zero. This full clique exceeds the numerical upper window for every \(r>1\). At **\(r=3\)** the full Gram is \(\left(\begin{smallmatrix}4&-4\\-4&4\end{smallmatrix}\right)\), the largest trimmed Gram is \([4]\), and the half-subgroup is \(\{1\}\). Its nonidentity multiplier exists only for \(r\ge5\). The half-subgroup also meets the mission’s lower cutoff only once \(r\ge1/(2\epsilon)\). These qualifications preserve both cofinal statements.

The independent checker constructs every signed nonsquare row, uses Euler characters over primes and norm characters over quadratic extensions, and certifies spectral ticks by integer symmetric inertia at both rational endpoints. It uses neither the worker’s program nor its characteristic-polynomial sign algorithm.

| Control | Independent result |
|---|---|
| Primes \(61,73,229,457\) | All sixteen clique and union ticks and all four maximum overlaps agree. The two partial-chain examples fail square-image cliquehood as reported. At 457 the analytic union bound is negative while the second union tick is 347469. |
| Rooted census | All nine counts and every reported minimum agree, including the empty class at 89. The extra filter \(m\ge2\) matters at small primes. At \(p=13,\ K=\{1,4\}\) satisfies the literal mission with \(\eta=1/2,\epsilon=1/20\), has maximum \(m=1\), and has Gram eigenvalues \(4,8\). |
| Two prime controls at 73 | On the first clique, \(G=32I+4uu^\top\), and the exhibited vector is orthogonal to \(u\) with zero mass on \(\{3,70\}\). On the separate invariant clique, the sector spectra are \((24,40)\) and \((40,40)\). |
| Square controls | All eight displayed maximal-trim ticks, both half-subgroup ticks, and the full-subfield nulls agree. At 49 the order-four Gram has first row \((24,0,-8,0)\). Exact inertia at **16** and the alternating eigenvector settle the endpoint left open by a tick alone. The normalized score is \(73/1176\). I also reconstructed the R208 primal completion and checked its matching PSD upper bound. |
| Matched budgets | At \(61^2\), the 12-pair raw and corrected ticks are \(1031712,901730\). At \(71^2\), the 14-pair ticks are \(1025991,894941\). The corresponding minimum ticks are \(150884,145417\). |

The first example at 73 refutes the **every-minimizer occupancy proxy**. Its normalized minimum is \(32/73\), and its minimum eigenspace has dimension three. It leaves open both a favorable choice of minimizer and every assertion restricted to cofinal near-null vectors. Similarly, one linear-sized quotient contributes order \(k^2\) to multiplicative energy. Calling it “stronger” than divergent normalized energy should not be read as a proved implication in either direction.

## Strategic assessment for R216

**The antipodal core is a distinct class with a cheaper test. Compression alone supplies no new uniform estimate.** Take \(p\equiv1\bmod8\) and an actual antipodal core \(D=X\sqcup(-X)\subset Q\), with \(h=|X|\) and unbounded \(h\). At \(p\equiv5\bmod8\) even one antipodal pair is impossible since \(\chi(2x)=-1\). There is a qualification to “no squaring closure”: for the core itself, \(D^{(2)}\) is automatically a clique, since both \(x-y\) and \(x+y\) are squares for distinct nonantipodal representatives. It has only \(h\) labels. R208’s doubling bound applied to \(D=-D\) gives the existing size cutoff again. R209’s odd subgroup coset and R210’s fixed coset budget at \(5\bmod8\) do not cover this family. No closure assumption is needed on the original partly invariant \(K\).

Write \(A=G_{X,X}\) and \(F=G_{X,-X}\) with paired ordering. Then \(H^\pm=A\pm F\). Since \(h\le\sqrt p/(2\sqrt2)\), the entrywise bound already gives
\[
A/p\succeq \bigl(1/2-1/(2\sqrt2)-o(1)\bigr)I .
\]
Also \(A\preceq pI\). Thus a gap in both sectors is equivalent, up to uniform constants, to the **single** bound \(\|A^{-1/2}FA^{-1/2}\|\le1-\rho\). This identifies precisely what could fail: near-perfect signed correlation between the two well-conditioned halves. The size test already handles \(h\le(1/4-\xi)\sqrt p\) for fixed \(\xi>0\).

A cheaper sufficient R216 test on the remaining cores uses only absolute row sums. With \(u_{ij}=x_j/x_i\), ask whether some fixed \(\gamma>0\) gives
\[
\max_{i,\ \sigma=\pm1}\ \sum_{j\ne i}
\left|\tau(u_{ij})+\sigma\tau(-u_{ij})\right|
\ \le\ (1-\gamma)p .
\]
The sector diagonal is \(n+\sigma G_{1,-1}=n+O(\sqrt p)\). Each off-diagonal is \(-(1+\sigma)-[\tau(u_{ij})+\sigma\tau(-u_{ij})]/2\). Gershgorin therefore gives **both minima at least \(\gamma p/2-O(\sqrt p)\)**. A uniform positive result would settle the antipodal core and, by R215 transport, the partly invariant \(a=-1\) class with the union margin. A failed row test identifies where absolute values lose cancellation. Even cofinal failure of that sufficient test would still require checking the signed sector spectrum. A cofinal eligible core with a sector minimum \(o(p)\) would instead refute the R214 gap already at \(\eta=1\). None of these outcomes alone decides the ordinary prime theta limit.

## Reproduction

From the isolated packet’s `sources` directory, the following command exited zero with `All independent exact checks passed.` The checker was the only file I added. [Independent checker](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r215-independent-_6g5epyv/sources/research/paley-215-audit-inertia.py)

```sh
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-215-audit-inertia.py
shasum -a 256 research/paley-215-audit-inertia.py
```

Checker SHA-256: `09139e72986992a067e988b6d825d5fa9cb72fd28658451ce46f7a0782dcaeeb`.