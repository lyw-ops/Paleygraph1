The main shared dependency is the description of an arbitrary conflict clique by its central rectangle and two arms. The study uses it twice, to compute the maximum clique mass of a specific row at \(q=125\) and to bound clique mass for the R205 sign-class row on large primes. Agreement between those conclusions cannot independently validate the description. The one-letter stable-set profiles have a separate justification, and the small-prime results distinguish their strength from that of the clique cuts.

## Shared inputs and possible duplication

- **Finite computations.** The profile tests, cross-cut duals, direct clique enumeration and weighted recursion share the R205 orbit program and its coordinate conventions. The Fourier checks also depend on the imported cosine enclosures. Agreement can expose an error specific to one algorithm while preserving a common error in adjacency, orbit labels, support or the marked identity. The R204 matching witnesses supply reusable lower bounds.
- **Nested tests.** Exact profile membership implies every rectangle inequality, since an independent set meets a column clique at most once. Every cross is itself a conflict clique. Separate rectangle and cross checks therefore overlap with stronger tests on the same row. The cross-only dual still answers a distinct question: it identifies a small family sufficient to exclude saturation. Likewise, the large-prime proof of survival under all clique cuts uses the cross estimate as an exceptional case.
- **Shared prime-field estimate.** The common-neighborhood bound \((a+1)(a+|N(C)|)\le n\) and the bound \((|X|+1)(|Y|+1)\le n+1\) for disjoint, completely joined shores use the same Hanson–Petridis sumset theorem. Their overlap terms differ. The uniform \(q/8+O(\sqrt q)\) count used to price a cross arm is a separate character-sum estimate.

## What the finite comparisons establish

| Order | Comparison and scope reported in the study |
|---|---|
| \(17\) | The quadratic size-8 row passes every one-letter profile. A cross-cut dual using Fourier positivity excludes every full-size row under the stated constraints. The size-7 matching attains the joint relaxation bound. |
| \(29\) | The denominator-\(10^6\) size-14 row passes every profile. The cross-cut contradiction here works even without Fourier positivity. A **different**, denominator-\(1{,}300{,}000\) size-13 row passes every clique cut and profile together. The earlier denominator-40,000 row that failed a rectangle is a third input. The displayed size-12 matching witnesses attainment of 12; its optimality needs the earlier integer upper bound. |
| \(25,49\) | The square-field matching witnesses attain 9 and 16. The checker compares their sizes with the stated theta cap and then exits these cases. Exactness depends on that cap applying to the relaxation. These are controls for field-general claims. |
| \(125\) | One size-52 row passes both full families simultaneously. With the origin weight set to zero, the reported maximum clique mass is \(991565/10^6\). Restoring unit weight gives mass one on every clique through the origin by the support zeros. This preserves the reported integer interval \([32,52]\). It establishes fractional feasibility at 52, without determining the fractional maximum or constructing a size-52 matching. |

At 17 and 29 the dual contradictions apply **only at \(k=n\)**. The step to fractional maxima 7 and 13 also needs the marginal bound at the row’s actual objective. Summing it gives \(k\ge 1+(n-1)(2-n/k)\) for \(k>n/2\), hence \((k-n)(k-(n-1))\ge0\). Together with \(k\le n\), this excludes the open interval that the endpoint dual leaves untreated.

## Claims requiring independent validation

1. **Profile certificates and duals.** Check that each translated matching really induces an independent-set indicator on a row clique, and that the code’s orbit-total compression uses genuine independent coordinate automorphisms. Check coverage of all translates and both coordinate orders, keeping exponent zero distinct from field zero. For 17, the two rational endpoint tests transfer profile membership by affinity and convexity. Fourier positivity needs the separate check on the same quadratic row in the same orbit order. For the duals, verify the direction of the Fourier enclosures, the rational residual bound and the fixed-\(k\) marginals. The LP supplies candidate coefficients.
2. **Clique structure and maximization.** Verify that every nonuniversal row has a single column universal in the column projection, that the two arms can be optimized independently, and that every multicolumn assignment extends across a biclique split examined by the recursion. Check empty cores, orbit reductions and the origin restoration. The direct comparisons against 416 and 18,648 maximal cliques use one deterministic nonconstant probe at each small prime. They test the implementation on those weights. The order-125 result still depends on completeness of the recursion.
3. **Large-prime survival.** Verify the hypotheses and overlap terms in both sumset applications, the corner bound with \(n=w(w+1)\), and the axis and cross exceptions. The sign-class argument also needs the imported R205 coefficients, the eventual entry bound \(Aw^2<1\), and uniform character-sum control away from the exceptional shifts. Its conclusion concerns all clique cuts with an additive square-root gain. Simultaneous asymptotic STAB-profile feasibility, fixed-proportion matching gain, the ordinary theta limit and the prime free-completion strict limsup remain open in the supplied account. Matching-specific profile inequalities rely on injective projections.

**Dispatch and timing are unknown.** The text identifies reused inputs, mathematically overlapping tests and an explicit comparison of two algorithms. It supplies no recorded `cand:` ID, selected calls, launch record or pre-dispatch comparison. Whether anyone duplicated work, when the overlap was recognized, and whether recognizing it earlier would have changed a dispatch are all unknown. This assessment is based on the supplied text alone, without a checker replay or independent certification.

---

## Post-lock mathematical review

## Verdict

I support the R206 mathematical conclusions. With both actual-size overlap margins, all conflict-clique cuts and all one-letter STAB profiles, the fractional maxima are **7 at \(q=17\)** and **13 at \(q=29\)**. At \(q=125\), I independently verified the size-52 row and the exact maximum **\(991565/10^6\)** with the origin weight set to zero. The upper verification used a direct search of the weighted conflict graph, independent of the study’s clique decomposition, biclique recursion and symmetry quotient.

The integral matching interval at 125 remains **\([32,52]\)**. The large-prime all-clique survival theorem also holds with the stated prime-field and sufficiently-large-order hypotheses. I found one useful sharpening at 17 and one qualification to the predispatch description of upper certificates.

## Autocorrelation, margins and separation

For a nonempty matching \(M\) of size \(k\),
\[
a(z)=\frac1k\sum_{m\in M}\mathbf 1_{M-m}(z),\qquad
\widehat a(\xi)=\frac{|\widehat{\mathbf 1_M}(\xi)|^2}{k}.
\]
Translation on the exponent group preserves \(J\). Thus \(a(0,0)=1\), its punctured axes and double-positive block vanish, its sum is \(k\), and its transform is nonnegative. Each translated matching meets a conflict clique at most once. Over any clique of rows of \(H\), its occupied columns form an independent set of \(H\), with each column counted once. Averaging gives the full STAB-profile assertion in both coordinate directions.

If \(S\) is the first projection, the marginal at displacement \(t\) is \(|S\cap(t+S)|/k\). Injectivity gives \(|S|=k\), so this marginal lies in \([\max(0,2-n/k),1]\). The second projection gives the other margin. The identity marginal equals one. Consequently \(k\le n\), and for \(k>n/2\),
\[
k\ge 1+(n-1)(2-n/k)
\quad\Longrightarrow\quad
(k-n)(k-n+1)\ge0 .
\]
This excludes the whole open interval \((n-1,n)\). At \(k=n\) every marginal is exactly one. An endpoint contradiction and a witness at \(n-1\) therefore suffice to determine the fractional maximum.

The cross centered at \((i,j)\) is a clique. Its mass is \((Aa+aA+a)_{ij}\), with the center counted once. At saturation the entrywise slack has row and column sums \(n-(2\deg H+1)=1\). The source’s dual direction is correct. For nonnegative variables an upper enclosure of a Fourier coefficient gives a weaker necessary positivity constraint. For \(A'z\le b'\), \(y\ge0\) and \(0\le z\le1\), the objective residual is bounded above by \(\sum_j\max(0,c_j-(A'^{T}y)_j)\). The search slack can be set to zero for every candidate being excluded. Even a negative conditional objective bound is consistent with an empty endpoint slice. Independent inversion, Frobenius and exchange preserve the entire translated family at fixed \(k\), so the source’s symmetrization is valid.

I separately assembled the endpoint systems in **individual allowed cells**, with both sets of marginal equalities and every cross. There were 40 variables at 17 and 133 at 29. For the integer inequalities \(Ax\le b\), rounded nonnegative Farkas multipliers gave the following strictly positive gaps
\(\sum_j\min(0,(A^Ty)_j)-b^Ty\), which are impossible for \(0\le x\le1\).

| Order | Fourier assumptions used | Exact gap |
|---|---|---:|
| 17 | Outward real-part inequalities on the full frequency grid | \(37157113/1250000000\) |
| 29 | None | \(136986267/10^{10}\) |

**PSD genuinely matters to the cross-only spatial test at 17.** With the prescribed support and unit origin, the seven allowed symmetric orbit numerators \((3,1,0,0,2,2,2)\), in the packet’s order and divided by 8, give unit marginals and satisfy every cross. Their Fourier coefficient at \((3,4)\) is exactly \(1-\sqrt2<0\).

## Finite witnesses and controls

| Order | Independent check | Consequence |
|---|---|---|
| 17 | The full-size quadratic row has nonnegative Fourier transform on all 64 modes, with 31 exact zeros. Both rational interpolation endpoints pass every profile. The cross at \((4,4)\) has mass \(4-2\sqrt2>1\) on the quadratic row. I checked the seven-word matching and counted 416 maximal conflict cliques. | Profiles permit 8. The joint overlap maximum and matching maximum are 7. |
| 29 | The denominator-\(10^6\) size-14 row passes every profile and the Fourier test. Its cross at \((7,7)\) has mass \(1129068/10^6\). The denominator-\(1300000\) size-13 row passes every profile and all 18,648 maximal conflict cliques. I checked the 12-word matching and independently excluded 13 words by coloring the compatibility graph after anchoring one word. | Profiles permit 14. The joint maximum is 13 and the matching maximum is 12. The older denominator-40000 row is a third row. I recovered its rectangle mass \(42684/40000\). |
| 25, 49 | The R204 witnesses have sizes 9 and 16. The cosets of \(\mathbb F_r^\times\) partition \(H\) into \((r+1)/2\) cliques for \(q=r^2\). Their Cartesian products give clique covers of \(J\) of sizes 9 and 16. | The witnesses meet even the ordinary theta upper bounds. Both square-root congruence classes give exact controls. |
| 125 | I checked the 32-word augmented line, both margins of the size-52 fractional row at \(k=52\), its support, every Fourier mode, all profiles and the weighted clique maximum. | The joint fractional optimum is at least 52. R205 supplies the upper bound \(52.77216\). Its integer part is therefore exactly 52, while the largest known integral witness here has 32 words. |

For the rational rows I used Arb enclosures on the full frequency grid. At saturated order 29 the 26 singly axial modes vanish exactly by the constant marginals. At 125 the certified lower bound on **every** normalized Fourier coefficient was \(5866641019/40000000000000>0\). At 17 I used exact arithmetic in \(\mathbb Q(\sqrt2)\) for PSD. Convex interpolation between rational endpoints applies to the profiles because their coordinates depend affinely on \(\sqrt2\).

The source’s orbit-total STAB test is sound. Averaging a maximal independent-set indicator over the actual identity-fixing column group makes it constant on each orbit. Domination of orbit totals then implies coordinatewise domination of an invariant target. Downward closure follows by deleting individual vertices. Rational elimination verifies the convex coefficients, normalization and downward slack selected by the numerical LP. My check used the **full column coordinates** and reconstructed the coefficients by exact rational linear algebra. At 125 it used 1,674 maximal independent sets and verified 186 distinct full profile vectors. Equal targets were identified after forming them. Nonnegativity extends the test from maximal row cliques to all their subsets, and exchange gives the other orientation.

These distinctions determine the scope of the result. Rectangle tests put a nonnegative profile in \(\mathrm{QSTAB}(H)\), with
\[
\mathrm{STAB}(H)\subseteq\mathrm{TH}(H)\subseteq\mathrm{QSTAB}(H).
\]
A theta-body test is an intermediate relaxation. Individual STAB decompositions may differ between row cliques. Full conflict-clique cuts constrain the two-coordinate row directly. Ordinary \(\vartheta(J)\) allows signed spatial rows and does not impose these matching-profile or clique-mass tests on its difference row. It remains 8 and 14 at the small primes. At 125 I replayed R205’s overlap, entrywise-nonnegative and ordinary brackets, respectively \([52.77215,52.77216]\), \([53.40898,53.40899]\) and \([58.32508,58.32509]\). Their upper endpoints give successive integer matching caps 52, 53 and 58. The historical cap 67 concerns unrestricted two-letter codes, whose projections may repeat. I reused that older cap.

## Clique structure and the independent order-125 certificate

If an occupied row \(x\) has a nonneighboring occupied row \(x'\), every cell on either row must have the same column \(u\). An occupied column nonadjacent to \(u\) would have to share a row with both \((x,u)\) and \((x',u)\), which is impossible. Thus \(u\) is universal in the occupied column projection. Transposition proves the other assertion. This gives the central rectangle on the universal sets \(C,D\), with a one-column assignment for each extra row and a one-row assignment for each extra column. Cross-arm conflicts hold because the extra coordinates lie in the respective common neighborhoods. Repeated use of one assigned column is allowed. Missing central cells can be filled when maximizing nonnegative weights.

Universal means adjacent to every **other** occupied vertex, so a singleton projection is universal. If \(C=\varnothing\), all occupied rows are assigned to columns in \(D\), and \(D\ne\varnothing\) for a nonempty clique. A single occupied column gives an axis. The empty clique has zero mass. Open neighborhoods keep each nonempty core disjoint from its extras, with \(N(\varnothing)=Q\). The converse construction requires only that the specified cores are cliques. Completion may enlarge the universal sets without affecting the maximum formula.

For the arm recursion, partition the distinct assigned columns of a multicolumn solution into two nonempty classes. Their row preimages are completely joined. They extend to nonempty maximal shores inside the allowed row set, and assignments on the extended shores can be combined. An unused row can remain unused. A maximal shore is an intersection of relative open neighborhoods, with its partner obtained by taking the relative common neighborhood. The shores are disjoint and strictly smaller than the parent. This proves the recurrence, including the single-column and empty-column cases. The source quotient acts by actual graph and weight automorphisms. Inside an arm, columns with the same weight vector may share one representative because there is no capacity limit on reuse of that column. I also compared the decomposition, the shore recursion and direct product-clique enumeration on all 75 labeled simple graphs of orders one through four.

For the decisive 125 computation I bypassed that structure. I rebuilt \(\mathbb F_{125}\) by polynomial multiplication, formed the dense numerator matrix and compared it cellwise with the source expansion. With the origin set to zero, the cross at exponent coordinates \((56,31)\) attains
\[
44150+508452+438963=991565.
\]
For the upper bound, I searched the explicit conflict graph on all **2,821 positive cells**, anchoring each possible earliest cell without a symmetry quotient. Each search node covers residual vertex weights by weighted independent sets. A clique takes at most one vertex from each such set. If the cover budget is exhausted, a heavier clique must use a still-uncovered vertex, and the search branches over each possibility. The integer search closed after **184,862 nodes**. Omitting zero-weight cells preserves the maximum. Restoring the origin gives mass exactly one to every clique containing it, since every other cell of such a clique is a support zero. Thus \(991565/10^6\) is the exact off-origin maximum, and **one** is the exact maximum for the original row.

## Prime-field argument

Take a prime \(p\equiv1\pmod4\) and \(n=(p-1)/2\). The squares are the \(n\)-th roots of unity, \(n\) properly divides \(p-1\), and \(-1\) is a square. For a local clique \(C\) of size \(a\ge1\), take \(A=\{0_{\rm field}\}\cup C\) and \(B=-(\{0_{\rm field}\}\cup C\cup N(C))\). Open neighborhoods give \(C\cap N(C)=\varnothing\). Sums involving field zero have the required sign because the labels and their negatives are squares. Remaining nonzero differences are squares by clique adjacency or common-neighbor adjacency. The overlap term \(|B\cap(-A)|\) is \(a+1\). Theorem 1.2 therefore gives
\[
(a+1)(1+a+|N(C)|)\le n+a+1.
\]
Corollary 1.5 on the clique padded by field zero gives \(a(a+1)\le n\). Both applications use the prime-field hypothesis. [Hanson–Petridis, Theorem 1.2 and Corollary 1.5](https://arxiv.org/pdf/1905.09134)

Write \(w(w+1)=n\) and \(f(a)=n/(a+1)-a\). For two nonempty cores of sizes \(a,b\), the size bound is \(ab+f(a)+f(b)\). The case \(a=b=1\) lies in a cross. Otherwise exchange coordinates to put \((a,b)\) in \([2,w]\times[1,w]\). Separate convexity suffices for the corner maximum. The differences between \(w^2\) and the three other corner values are
\[
\frac{(w-2)(w-3)}6,\qquad
\frac{(2w-3)(w-2)}3,\qquad
\frac{(w-1)(w-2)}2 .
\]
All are nonnegative for \(w\ge3\). For an empty row core and at least two occupied columns, partition the columns into two classes. Their row preimages \(X,Y\) are nonempty, disjoint and completely joined. Padding both by field zero now gives overlap **one**, so \((|X|+1)(|Y|+1)\le n+1\). Since \((|X|-1)(|Y|-1)\ge0\), the clique has size at most \((n+1)/2\le w^2\). Transposition covers the empty column core. This proves the axis, cross or size-\(\le w^2\) classification for every eligible prime \(p\ge29\).

For the explicit R205 row let \(r=\sqrt p\), \(D=r^2+3r-2\). Substitution gives mixed weight \(A=n^{-1}(1+(r+1)/D)\), double-negative weight \(B=4(r+1)/((r-1)^2D)=O(r^{-3})\), and zero on the forbidden support. The R205 PSD argument uses the Jacobi modulus bound and bilinear corner tests. Its nontrivial marginals are \(1/2+O(1/r)\), while the required lower margin is \(O(1/r)\). Since \(w^2=n-w\),
\[
Aw^2=1-(\sqrt2-1)/r+O(r^{-2})<1
\]
eventually. This is an entry bound for this witness. Objective size alone would not give it.

For an unmarked coordinate with field label \(s\ne1\), a member of \(N(s)\cap D_\pm\) has the three signs \(\chi(y)=1,\ \chi(1-y)=\pm1,\ \chi(s-y)=1\). The roots \(0,1,s\) are distinct. Removing them costs \(O(1)\). The character expansion has main term \(p/8\), bounded quadratic errors and a squarefree cubic error \(O(\sqrt p)\), uniformly in \(s\). Each unmarked cross arm therefore costs at most \(A(p/8+O(\sqrt p))+O(pB)+O(A)=1/4+O(p^{-1/2})\). On a marked axis, a cross containing the exponent origin has mass one by support. If it misses the origin, its marked-axis arm has zero mass and the other arm is bounded by its marginal. Axes themselves satisfy the marginal upper bound.

It follows that **all conflict-clique cuts** admit this row of value \(n/2+r/2+O(1)\) on every sufficiently large eligible prime. The finite STAB certificates do not extend to an asymptotic STAB assertion. Averaging a maximum row clique gives the scalar profile consequence \(k\omega(H)/n\le\alpha(H)\). Replacing \(\alpha(H)\) by \(\vartheta(H)\) weakens it. The prime fixed-proportion matching question, the ordinary theta limit and the free-completion strict limsup remain open.

## Reproduction and comparison with dispatch

The supplied R206 checker and the independent checker both completed successfully. The added artifact is `research/paley-206-audit-check.py`, SHA-256 `770d3a33f2454c89b6f48227b96c419bcbb7930f2cd59336459627fe53ad4349`. It reads the claimed witness literals from the packet. No supplied source was changed. Replay from the packet root with

```sh
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-206-audit-check.py
```

I verified the frozen research, mission and predispatch hashes against the inflight manifest. One historical mission input, `research/paley-205-audit-spectral.py`, is absent from the packet. I used the included R205 referee report for its historical role, independently recovered its exhibited rectangle violation, and replayed the included R205 checker for the order-125 brackets.

The dispatch record resolves the uncertainty in my blind assessment. The predispatch comparison was marked **assessed** and recorded one selected call, `matching-clique-profiles`, with no active R205 research or audit comparator and no cross-call shared candidate. It explicitly grouped rectangles and one-letter profiles because they use the same average of translated matchings. The R205 referee had already proved the translated clique inequality and exhibited one failing rectangle. The R206 assignment asked about **all candidate rows** at the thresholds and already proposed the STAB-profile argument. The inflight manifest identifies a completed research session. Its start marker is labeled as captured before the actual request.

The structural decomposition, its use in both the finite and prime arguments, and the two applications of the Hanson–Petridis estimate are dependencies within that one study. The broader `cand:partial-matching-prime-gain` appears as an open obligation, while the call’s shared-candidate list is empty. I found no evidence of duplicated concurrent assignments or a missed comparison that would have changed dispatch. One qualification applies to the predispatch wording: a **surviving witness** must pass its entire claimed cut family, whereas an **exclusion** may use any valid subfamily. The translated crosses are precisely such a subfamily here.