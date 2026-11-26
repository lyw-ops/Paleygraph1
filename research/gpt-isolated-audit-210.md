## Dispatch-blind assessment

The main shared estimate is the count of **distinct nonsquare dilation parameters with few repeated output cosets**. The R209 referee argument and the sharpened R210 argument, as described in the study, obtain a lower and an upper bound on the same count. The R210 refinement changes the cutoff and the determinant degree estimate, which yields an explicit loss uniform over \(1\le h\le B\). The enclosed derivation supports that conclusion under its stated prime-field, square-image clique and full-coset hypotheses. The ordinary Lovász theta limit remains open.

### Shared inputs and possible duplication

| Dependency | Where it is reused | What needs independent validation |
|---|---|---|
| Antipodal difference counts | Both the Rayleigh bound \(M-N<6h\) and the mixed-energy calculation use \(r(z)=1_{2U}(z)\) on nonsquares. | Check that the two clique hypotheses force every non-antipodal difference in \(U\) to be square, and that each \(2x\) has exactly one ordered representation. The two later uses share this premise. |
| Count of good parameters | Both cutoffs use the exact total \(\sum_T\sum_y\binom{\nu_c(y)}2=h(M-2h)\) to bound \(R_d=\#\{T:e_c\le d\}\) from below. | Check the factor \(2\) for unordered collisions and the two factors of \(g\), one for output orbits and one for parameter fibers. Duplicate excess can be strictly smaller than collision count. Formula (5) uses an **integer** cutoff \(d\), as both applications do. |
| Rectangular rank and root count | Both cutoffs use the missing-factor identity to force a kernel at good \(T\), then full column rank at \(T=0\) to select a nonzero minor. | Check the window endpoint for both signs of \(N-M\), the truncation order in the derivative argument, and \(M+S-1<p\). In characteristic \(p\), a rational function with zero derivative can be nonconstant. The degree test is essential. |
| Conversion to a score | The support bound feeds the estimate for every complex unit vector on \(K\), then the convex-hull claim follows by linearity and the triangle inequality. | Check the imported R208 entrywise Hasse bound and the normalization of \(C\) against their source. Given that input, \(\|v\|_1^2-1\le |K|-1\) gives the stated absolute score estimate. |

The strongest candidate for duplicated work is a second derivation of the entire rectangular argument for \(d=4h\) and \(d=4h-1\). A common derivation can keep \(d\) symbolic through the rank step. The cutoff-specific work then has a precise purpose. For \(d=4h-1\), summing the actual row and column indices gives degree at most \(4h((N-M)_++5h-1)\). Combining this with the collision bound gives (7). Its \(M\le N\) branch yields the coefficient \(1-1/(16h-1)\), while its \(M>N\) branch bounds \(u\) in terms of \(h\). Both branches and the small cases are needed for the finite claim. Recovering the leading \(h=1\) constant is a comparison with the reported R209 single-coset result. The study attributes the rectangular extension separately to the referee.

### What the controls distinguish

- **The \(p=853\) example connects the combinatorics to the polynomial argument.** It compares direct field counts, quotient multiplicities and difference convolution on the same admissible two-coset union, then tests the window on all 71 parameter orbits. These are cross-checks on one input. The reported equality of total excess and total collisions, both 40, is specific to this example.
- **The \(p=397\) and \(941\) examples test the choice of minor.** The inherited singular first minor at \(397\) and the new one at \(941\) distinguish full rectangular rank from invertibility of the first square block. This matters at both cutoffs. The specified singular tuples fail the antipodal condition, so their evidential scope is the rank argument.
- **The \(p=157,197,757\) examples test positive, zero and negative \(N-M\).** They compare formal parameter coefficients with direct specialization. At \(157\), the reported 19 determinant roots include seven good nonsquare parameters. At \(197\) and \(757\), there are no actual good parameters. The synthetic lists still test the missing-factor identity at excess seven and show why collision count cannot replace excess by equality. They supply no clique or good-dilation existence evidence.

The supplied checker uses only standard-library imports and several exact calculation methods, but its tests share field setup and window conventions. I inspected the text without executing it. Exact histograms, singular-minor counts and determinant residues remain reported outputs. The cited controls at orders \(25,49,125\) are outside this checker. The first two lack the required nonsquare premise, and at order \(125\) the derivative argument must use characteristic five.

### Remaining obligations and dispatch limits

The proposed weighted trace second moment is a **separate open estimate**. High unweighted multiplicative energy supplies neither the square-image clique condition nor an exact bounded-coset decomposition. For the proposed route, independent validation must establish the trace-block normalization and prove a fixed-\(\eta\) moment bound on the intended general class. The displayed consequence concerns the largest signed eigenvalue. Failure of the sufficient moment bound would still require a signed spectral test to produce a score witness. Neither route settles the general PSD completion dual.

The text identifies mathematical reuse and comparisons worth making. It contains no recorded candidate ID, pre-dispatch comparison, launch record or timing evidence. Whether the overlap was recognized beforehand, whether anyone actually duplicated the work, and whether a comparison would have changed dispatch are all **unknown**.

---

## Post-lock mathematical review

## Referee verdict

**The R210 bounded-coset extension is valid under the unchanged mission’s hypotheses.** Let \(p\equiv5\pmod 8\) be prime, let \(K\subset Q\) be a nonempty clique whose square image is a clique, and suppose \(U=K\sqcup(-K)\) is a union of \(h\le B\) distinct full cosets of some \(G\le Q\). For every integer \(B\ge1\), with \(\alpha_B=1-1/(16B-1)\), the report proves
\[
2|K|\le \max\{80B,\sqrt{\alpha_B(p-1)}+5\}.
\]
The uniform absolute score limsup for complex unit vectors on these supports is at most \(\sqrt{\alpha_B}/8\). I verified the explicit eventual losses and their common threshold. One wording correction applies to (5): its denominator \(d+1\) requires an **integer** cutoff. Both cutoffs used in the proof satisfy this requirement.

This is an independent mathematical referee assessment. The finite computations below check the controls separately from the proof.

## Dispatch and timing

I matched the exported mission against the R209 coordinator’s question, scope, remaining obligation and decision branches. Its SHA-256 is `998c70e518f53b6e619e3b9acb7741d9957d4d7ce55d70ee4c524a772e2dfe6a`. All nine mission-input hashes match. The inflight record binds that mission and the exact pre-dispatch snapshot. The dependency draft’s comparison agrees verbatim with the snapshot. [Unchanged mission](coordination/missions/round-210/bounded-coset-rectangular-audit.md) · [Pre-dispatch snapshot](coordination/shared-obligations/round-210-before.json) · [Inflight record](coordination/round-210-inflight.json) · [Dependency draft](coordination/drafts/round-210-dependency-assessment.json)

| Recorded event on 2026-11-25 | UTC |
|---|---:|
| R209 acceptance | 17:29:55.872214 |
| R210 comparison captured | 17:30:41.525853 |
| Timestamp sampled immediately before the spawn request | 17:30:45.598522 |
| Research session metadata | 17:30:56.706 |
| Research final | 17:38:15.340 |
| Blind review requested | 17:38:27.550890 |
| Blind review final | 17:39:28.980 |

The comparison preceded the pre-spawn sample by **4.073 seconds**. Both records name one research lane, `bounded-coset-rectangular-audit`. The comparison was assessed, with an empty candidate-ID list and an empty `known_shared` list. The mixed-collision estimate, rectangular argument, and \(853\) and \(397\) inputs were recognized R209 dependencies before launch. Reproducing them was the assignment. The derivative argument was already present in the R209 referee’s extension and lay outside R209’s accepted one-orbit theorem. [R209 referee extension](research/gpt-isolated-audit-209.md) · [R209 acceptance](research/round-209-acceptance.json)

The locked blind review correctly identified mathematical reuse between the two cutoffs. The disclosed records resolve the timing question: there was one research dispatch, followed by independent review. No concurrent duplicate assignment or dispatch change is evidenced. The weighted trace investigation was explicitly deferred. The sharper cutoff and \(941\) comparator appear in the closed report; their individual discovery times are unrecorded.

## Mathematical verification

**1. Antipodes and collision normalization.** Write \(g=|G|\), \(u=hg=2|K|\), \(N=(p-1)/g\), and \(M=hu\). Here \(\chi(-1)=1\) and \(\chi(2)=-1\). An antipodal pair in \(K\) would have nonsquare difference \(2x\), so squaring is injective on \(K\). For distinct \(x,y\in K\), both \(x-y\) and \(x^2-y^2\) are nonzero squares. Their quotient \(x+y\) is square. Consequently every nonsquare difference of \(U\) comes from an ordered antipodal pair, and each \(2x\), \(x\in U\), occurs once. Thus
\[
r(0)=u,\qquad \sum_{\rm NS}r=u,\qquad \sum_Q r=u^2-2u.
\]
The indicator Rayleigh quotient of the full sign matrix is therefore \(u-3\). Quadratic-character correlation gives the matrix square \(pI-J\), hence \((u-3)^2\le p\) and \(M-N\le6h-8/g<6h\). The proof needs a subgroup whose full cosets partition \(U\). It requires neither the full stabilizer nor \(-1\in G\).

I checked the collision average by counting slopes in \(U\times U\). Two distinct grid points with equal \(x+cy\) have two nonzero coordinate differences, and they determine \(c\) uniquely. This \(c\) is nonsquare exactly when the differences have opposite quadratic characters. Summing over all nonsquare \(c\) therefore gives \(2u(u^2-2u)\) **ordered** collisions. Division by \(2\) forgets their order, by \(g\) removes the output-orbit multiplicity, and by a second \(g\) passes from \(c\) to \(T=c^g\). The exact result is
\[
\sum_T\sum_y\binom{\nu_T(y)}2=h(M-2h).
\]
Indeed, for fixed input cosets the grid points have the unique form \((u_i b,u_jab)\), \(a,b\in G\). Their sums for fixed \(i,j,a\) run once through a nonzero output coset. This verifies the quotient letters and both orbit factors. There are \(N/2\) parameters arising from nonsquare \(c\); \(T\) itself can be square. At each parameter, excess is at most the unordered collision count. An integer cutoff \(d\) now gives (5).

**2. Coefficients, window and full rank.** The substitution \(c\mapsto ac\), \(a\in G\), permutes the factors of \(P\) as a polynomial identity. A \(W^j\) coefficient has \(c\)-degree at most \(gj\), and invariance forces each exponent to be divisible by \(g\). Writing \(P=\sum P_j(T)W^j\), the recurrence
\[
A_0=1,\qquad A_j=-\sum_{k=1}^j P_k A_{j-k}
\]
gives \(\deg_T A_j\le j\). At a good parameter the excess-factor polynomial \(E\) has constant term one. The missing-factor polynomial \(D\) has degree \(N-M+e\ge0\), and \(E/P=D/(1-W^N)\). With \(S=(N-M)_++d+1\) and \(L=h+d\), this supplies the kernel through \(S+L-1\) whenever that index is below \(N\). For \(d=4h-1\) the exact condition is \(\min(N,M)>9h-2\). It covers \(M>N\) as well.

At zero, \(P_0=B_0^u\), with \(\deg B_0=h\) and \(B_0(0)=1\). I checked the report’s rational derivative step. A putative kernel gives nonzero \(E,D\) with \(\deg E\le d\), \(\deg D<S\), and \(E/B_0^u-D=O(W^{S+L})\). The differentiated polynomial has order at least \(S+L-1\) and degree at most \(S+L-2\). Thus \((DB_0^u/E)'=0\). In reduced form, coprimality forces both numerator and denominator to divide their derivatives. Both degrees are below the **characteristic** by \(M+S-1<p\), so both polynomials are constant. This contradicts \(\deg(DB_0^u)\ge M>d\).

I also obtained a separate **unsupervised referee derivation** of full rank. Put \(m=S+L\), \(s=\deg D\), \(e=\deg E\) and write \(P=B_0^uD=E+W^mJ\). Since \(M+s>e\), \(J\ne0\). The polynomial \(EP'-E'P\) is divisible by \(B_0^{u-1}\). Removing its factor \(W^{m-1}\), coprime to \(B_0\), shows that \(B_0^{u-1}\) divides
\[
(mJ+WJ')E-WJE'.
\]
The latter polynomial has degree at most \(M+s-m+e\le M-h-1\), while the divisor has degree \(M-h\). Yet its leading coefficient is \((M+s-e)\operatorname{lc}(J)\operatorname{lc}(E)\), nonzero because \(0<M+s-e<p\). This gives the contradiction directly and independently identifies where characteristic matters.

**3. Root count and finite inequalities.** Full rank selects a maximal minor nonzero at zero. If its rows are \(i_a\), every determinant product has degree at most
\[
(d+1)S+\sum_a i_a-\frac{d(d+1)}2\le(d+1)(S+h-1).
\]
Every good parameter is a root of this same minor. With the original \(d=4h\), a hypothetical critical sequence \(u/\sqrt p\to1\) at fixed \(h\) has \(M/N\to1\), \(M,N\to\infty\), a fitting window, and minor degree \(o(N)\). Equation (5) gives \(R/N\ge 1/2-h/(4h+1)+o(1)\). This verifies the original referee contradiction.

For the sharper cutoff, \(g\ge2\) and \(\min(M,N)\ge10h\) ensure \(M>d\) and
\[
M+S-1=\max(M,N)+4h-1<2N+1\le p.
\]
Combining the two counts gives \(2N-M+2h\le16h((N-M)_++5h-1)\). I checked each branch:

- If \(M\le N\), rearrangement gives \(u^2\le\alpha_h(p-1)+(5-13/(16h-1))u\). Since \(\alpha_h\le\alpha_B\), the positive root is at most \(\sqrt{\alpha_B(p-1)}+5\).
- If \(M>N\), using \(M-N<6h\) gives \(N<16h(5h-1)+4h\), then \(u<80h-6\).
- If \(g=1\), \(u=h\). If \(M<10h\), \(u<10\). If \(N<10h\), \(M<N+6h\) gives \(u<16\). These cover the omitted parameters, including the smallest eligible prime.

**4. Score and explicit losses.** On a distinct edge a direct common-neighbor expansion gives \(8(A^2)_{xy}=p-15+\tau(y/x)\). Centering gives \(C_{xy}=\tau(y/x)/8-b\), where \(b=3/4+1/n\) and \(n=(p-1)/2\). The inherited Hasse bound \(|\tau|\le2\sqrt p\), the zero diagonal, and \(\|v\|_1^2-1\le |K|-1\) give the claimed **absolute** bound for every complex unit vector. Linearity and the triangle inequality extend it to convex mixtures. [R208 score normalization](research/gpt-clique-supported-completion-dual-208.md)

Set \(a=\sqrt{\alpha_B}\), \(\delta=1-a\). At the stated threshold
\[
p\ge\max\{5,(80B)^2/\alpha_B,(32/\delta)^2\},
\]
the size inequality gives \(|K|\le a\sqrt p/2+5/2\). Thus \(|K|/\sqrt p\le1/2-\delta/4\). Using \(|K|-1\le a\sqrt p/2+3/2\) and \(b\le5/4\), the normalized score exceeds its leading upper bound \(a/8\) by at most \(1/\sqrt p+15/(8p)\le2/\sqrt p\le\delta/16\). This proves the reported eventual score bound \(1/8-\delta/16\). All estimates hold simultaneously for \(1\le h\le B\). The loss tends to zero if the allowed budget grows.

## Independent finite replay

The new executable imports only the Python standard library. It counts grid slopes directly, evaluates zero-parameter coefficients via \(B_0A'+uB_0'A=0\), and computes integer Bareiss determinants before modular reduction. For the full-parameter tables it uses subgroup-filtered power sums, Newton identities and full-field Lagrange interpolation. It imports neither earlier checker. [Independent replay executable](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r210-independent-rnqv62o1/sources/research/paley-210-audit-replay.py)

| Control | Independently reproduced result |
|---|---|
| \(853,\ g=6,\ h=2\) | Of 70 possible second square cosets, precisely two work, with least representatives \(56,57\). Both have full stabilizer of order six. For \(56\), \(K=\{1,56,220,221,378,419\}\). All 426 nonsquare dilations were counted, with 71 fibers of size six. Excess frequencies were \(43,16,12\) at \(0,1,2\); total pairs were 40. All 71 kernels passed. |
| Same \(853\) union, proper subgroup | The \(56\) union is also four orbits of a subgroup of order three. The 142 parameters had excess \(0,2,4\) with frequencies \(86,32,24\). The exact collision total was \(160=4(48-8)\). This directly exercises a presentation with \(-1\notin G\). |
| \(397,\ g=6,\ h=3\) | All 496 normalized configurations have full rank at both cutoffs. At \(d=12\), exactly \((1,34,362)\) has singular first minor; rows \(0,\ldots,11,14\) give \(322\bmod397\). At \(d=11\), every first minor is nonzero. |
| \(941,\ g=10,\ h=3,\ d=11\) | All 1,035 configurations have full rank; three first minors vanish. At \((1,428,557)\), rows \(0,\ldots,10,12\) give \(645\bmod941\). Both designated singular tuples fail the antipodal condition. |
| \(157,197,757\) | For \(N-M=2,0,-2\), respectively, the triples **(degree, all field roots, good dilation parameters)** are \((80,19,7),(64,0,0),(64,0,0)\). In each synthetic window the excess is seven and the unordered pair count is 28. |
| Small primes | Exhaustive enumeration of nonempty admissible doubled sets and their subgroup presentations through \(157\) exercised 957 trivial-subgroup presentations and 999 other small-window presentations. All satisfied the finite inequalities. |

From the isolated packet root, both commands exited zero. The second was a separate replay of the frozen worker program; its stdout hash matched the inflight receipt.

```sh
python3 -B research/paley-210-audit-replay.py
python3 -B research/paley-210-coset-controls.py
```

Independent executable SHA-256: `4055e01ec5804a9f8ea51db053bc6c4569b79465f97f06ec8c96bee640b9b067`. Independent stdout SHA-256: `0ddbf35a27ff671cfa6ba3554eac0dfb1023315fde6e1a0d3f66ffbcf1ae7464`. The audit checker was the only file written. All launched processes exited.

## Remaining problem and next mission

R209’s accepted theorem treated odd-order subgroup clique cosets. R210 extends the exclusion to the stated bounded presentations under square-image closure. At square orders \(25,49\), \(2\) is square and the antipodal nonsquare argument fails. At \(125\), the characteristic is five, so a degree bound below 125 cannot justify the rational derivative step. High normalized multiplicative energy supplies neither square-image closure nor a bounded full-coset presentation.

**The next mission should test the weighted elliptic-trace second moment on the remaining large, high-energy prime cliques.** Seek fixed \(\delta,\eta>0\) and a fixed energy cutoff \(A\) such that, on the residual supports with \(k\ge(1/2-\delta)\sqrt p\) and \(\mathcal E_\times(K)>Ak^2\),
\[
\sum_{a\ne1}|K\cap aK|\,\tau(a)^2\le(1-\eta)p^2.
\]
The left side is exactly the squared Frobenius norm of the zero-diagonal trace block. Since the centered constant block is \(bI-bJ\), success would give \(\lambda_{\max}(C_{KK})\le b+p\sqrt{1-\eta}/8\) without either R210 structural hypothesis. A cofinal failure would identify actual supports on which to test the top signed eigenvalue; the moment alone cannot supply a witnessing vector. The unrestricted PSD completion problem and the ordinary prime Lovász theta limit remain open.