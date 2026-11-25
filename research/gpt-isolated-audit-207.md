## Dispatch-blind assessment

The central shared estimate is the **joint Mellin law at the old extremal modes**. The study needs enough control to find both signs of the new slope near each of the four old corners. One product law and one mixed first-moment estimate serve all eight witnesses. If those estimates and the reduction to slopes are validated, the argument gives \(c_3(q)/q\to1/8\) through all eligible odd prime powers, even when the three coefficients depend arbitrarily on \(q\). The unrestricted prime completion and the ordinary prime Lovász theta limit remain open.

### Shared dependencies and possible duplication

| Input | Where it enters | What the comparison establishes |
|---|---|---|
| R6 and R201 identities | The same codegree row \(C\), nonedge mask \(B\), and old coordinates \(X,T,Y\) enter the expansion of \(S\), the lower-bound witnesses, and the feasible upper bound \(H=C-B\). | The three-column argument extends the R201 two-column problem. Its upper bound reuses an old feasible point. R23 is also cited, but the enclosure does not identify its precise contribution. |
| Symmetric-square Mellin traces | The new slope is determined by \(2\Re m_D-m_P-m_{P^\chi}\), with the factor \(1/4\) and the boundary correction in (1). | The two signed terms are conjugates at each lift. Treating them as independent would change the problem. The earlier smoothing calculation overlaps in its signed symmetric-square observable, but an unconditioned mean can vanish by cancellation between different corners. |
| R194 field construction and R201 certificate routines | Both finite LPs use the same field indexing and exact rows. The checker reruns the old optimum and reuses dual rounding and projection routines. | This gives a direct comparison on matched inputs. The cubic-sum calculation checks the codegree convolution by a different calculation while sharing the field representation. The special \(q=49\) calculation adds an equality witness that the generic brackets cannot supply. |
| R202 sparse-change result and R201 square-order control | R202 motivates testing a dense column. At square orders the subfield-annihilator dual already bounds even the unrestricted completion from below. | Neither result supplies the prime lower bound for the dense family. The square control tests both square-root congruence classes. |

The proof for the positive and negative witnesses, and for all four corners, shares the same field-uniform moment argument. Re-deriving it separately for each sign or treating \(D^\chi\) as a second convolution-group calculation would duplicate mathematical work. The enclosure establishes common dependencies and an explicit baseline rerun. It does not establish duplicated assignments.

### Claims needing independent validation

1. **The exact slope identity and its boundary term.** Check the normalization \(C=\tau/8+c\) on nonedges, the use of the entrywise square in \(S\), and the two-lift mask in (1). At \(x=1\) the formula uses \(t_P(1)=-q^{-3/2}\) and \(t_D(1)=0\). The checker explicitly sets the nodal value before testing the mask. That checks the algebra with the stated value; the invariant-stalk calculation still needs a mathematical review. The inversion identity for traces and the claimed arithmetic convolution duality also warrant separate checks.

2. **The joint law and its uniformity in the field.** The decisive claims are the product law for \(V=(z,m_N,m_{N^\chi},m_P,m_{P^\chi})\) and \(\mathbb E[f(V)m_D]\to0\) for fixed continuous \(f\). Check the local inertia and Mellin dimensions, the hypotheses for the four joint \(\mathrm{SL}_2\) factors, and the \(\mathrm{SL}_3\) subgroup fixing the other coordinates. Integration over that subgroup must kill the trace on each relevant arithmetic coset, even if \(\det D\) depends on \(z\). For the all-fields conclusion, the fixed-word rank, weight, exceptional-character and stalk estimates must be uniform as the characteristic varies. A fixed-characteristic extension limit alone would leave the prime sequence untreated.

3. **Exact cancellation for unbounded coefficients.** Positive limiting bump mass and the mixed moment must yield actual modes of both \(W\) signs in every sufficiently large eligible field at each fixed width. The two-stage interpolation then has a concrete check. First cancel \(W\) exactly at each corner. Next verify from (2) that the four projected points approach the vertices of \([-1/16,3/16]\times[-1/2,1/2]\) while their mean \(\widehat H/q\) approaches \(1/8\). The origin lies strictly inside that rectangle, giving room to cancel the other two slopes exactly after perturbation. An approximate cancellation would leave an uncontrolled error for arbitrarily large coefficients. The upper bound separately needs the trivial eigenvalue as well as the nontrivial-mode estimate.

4. **The finite certificates and their comparisons.** The reported equality at \(25\) follows from two nonedge levels. At \(49\) there are three independent columns, so equality needs the exact mode-\(6\)/mode-\(12\) tie, the feasible common primal, and the positive four-mode dual. Matching rounded endpoints alone cannot decide it. The study reports strict improvement at the six other tabulated orders, including a crossing below \(1/8\) at \(97\). Independent replay should check the imported rows and mode indexing, outward DFT bounds, exact dual annihilations, and diagonal repair and normalization. The direct cubic-sum check covers the tabulated fields through \(401\). The \(1009\) and \(9413\) brackets rely on the imported rows without that cross-check. None of the finite threshold comparisons determines an asymptotic saving.

### Dispatch and timing

The enclosure documents mathematical comparisons with R201 and earlier smoothing work, and reports a frozen-input hash match. It supplies no pre-dispatch comparison, recorded candidate ID, launch record, or timing evidence. Whether anyone recognized the overlap before dispatch, whether work ran concurrently, and whether a recorded comparison would have changed an assignment are all **unknown**. This assessment is based on the enclosed text alone and supplies neither an independent replay nor mathematical certification.

---

## Post-lock mathematical review

# Independent audit of R207

**Verdict. The three-parameter obstruction is supported.** For every sequence of odd prime powers \(q\equiv1\pmod4\) tending to infinity,
\[
\frac1q\inf_{t,b,s\in\mathbb R}\lambda_{\max}(E+tF+bB+sS)\longrightarrow\frac18,
\qquad S=B\circ C\circ C/\sqrt q .
\]
The coefficients may vary arbitrarily with the field. I independently reproduced all eight finite intervals and obtained an exact expression for the common two- and three-column optimum at \(49\).

One qualification matters in the varying-field proof. Negative Laurent powers of the Jacobi coordinate may be evaluated as reciprocals on **good** characters. Reinstating them as literal reciprocals at the two bad characters can give an order-one error. Using the convolution dual repairs that step and preserves the full limit. The frozen final manuscript contains no further theorem excluding higher-degree polynomials, sparse changes added to the quadratic family, or unrestricted prime completions. The ordinary prime theta limit remains open. [R207 manuscript](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:5>)

## Dispatch and dependencies

The pre-dispatch snapshot records one selected call, `dense-codegree-square`, and an assessed comparison. Its cross-call candidate list is empty. The mission names `cand:free-codegree-prime-saving` as the broader obligation for which this family would suffice. The inflight record separately identifies one completed research lane. The comparison was captured at 16:15:54.386 UTC on November 25, the manifest labels its later start sample as **prior to the request**, and the recorded research final is at 16:22:26.981 UTC. The blind assessment finished at 16:25:19.043 UTC. I verified the mission, comparison, coordinator, checkpoint, ten mission-source hashes, and the frozen manuscript and checker hashes against the packet. [Pre-dispatch comparison](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/coordination/shared-obligations/round-207-before.json:16>) · [Mission](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/coordination/missions/round-207/dense-codegree-square.md:8>) · [Inflight and blind-lock record](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/coordination/round-207-inflight.json:21>)

The blind assessment correctly identified the old slopes, the common upper certificate, the square control, the shared field and certificate code, and the single mixed estimate serving all eight sign witnesses. The dispatch record adds two distinctions. The R202 referee had already proposed this precise dense column and recorded an endpoint-mass criterion for the unrestricted problem. R206’s calculation at \(125\) concerned a matching relaxation with a different objective. The overlap was recognized before the single research call. I find no duplicated research assignment or evidence for changing that dispatch. The later referee replay is a separate verification. [R202 referee’s proposal](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/native-claude-audit-202.md:99>) · [R206 checkpoint](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/coordination/checkpoints/round-206.md>)

The mathematical inputs are R6’s cubic convolution identity, R23’s full-character treatment of the old Jacobi and Legendre coordinates, R201’s completion normalization and upper certificate, and Katz’s original theorems. The earlier smoothing argument bounds an unconditioned signed symmetric-square sum. Cancellation there could occur between different old corners, so it cannot supply R207’s conditioned witnesses. The submitted finite checker imports R201’s rows, baseline, rounding and projection, and uses R194 field construction A. These dependencies matter when counting independent evidence. [R6](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/parallel-witness-6.md:52>) · [R23](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/parallel-graph-shapes-23.md:38>) · [Earlier smoothing estimate](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/smoothing.md:50>) · [Submitted checker](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/paley-207-codegree-check.py:16>)

## Exact finite-field reduction

**The positional identity, scales, and boundary correction are correct.** Write \(Q=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\), \(r=\sqrt q\), and \(\sigma(x)=\chi(1-x)\). For \(x\in Q\setminus\{1\}\), expanding the square indicator in \(\sigma*\sigma\) gives one cubic sum \(\tau(x)\) and one quadratic sum over nonzero arguments. The complete quadratic sum is \(-1\), and deleting the argument zero subtracts another \(1\). Thus \(2(\sigma*\sigma)(x)=\tau(x)-2\). At the identity the convolution is \(n-1\).

Expanding \(2A=J-I+\sigma\) gives, off the diagonal,
\[
 C(x)=\frac{\tau(x)-2}{8}-\frac{\sigma(x)}2-\frac1n.
\]
Consequently \(C=\tau/8+c\) on nonedges with \(c=1/4-1/n\). Squaring this **entry** gives exactly
\[
 S=\frac q{64}U+\frac{2c}{r}F+\frac{q/64-c^2}{r}B,
 \qquad U=B\,\frac{\tau^2-q}{q^{3/2}} .
\]
All rows here have zero diagonal. The nonzero coefficient of \(U\) makes \((\widehat F/q,\widehat B/r,\widehat U)\) valid slope coordinates for the normalized problem. The rank is \(\min(3,m)\) on \(m\) distinct nonedge codegree levels, by evaluation of \(1,C,C^2\). This covers every field-dependent polynomial of degree at most two on nonedges. [Positional reduction](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:11>)

On the smooth locus the elliptic eigenvalues have sum \(-\tau\) and product \(q\), so their symmetric-square trace is \(\tau^2-q\). The perverse shift changes its sign. At \(1\), the invariant line of the single size-three block is the square of the nodal invariant line, with unnormalized Frobenius eigenvalue \(1\). The sign twist kills the invariant stalk. Hence \(t_P(1)=-q^{-3/2}\) and \(t_D(1)=0\). Expanding the full-field mask and deleting the identity gives, for **either** lift \(\alpha\) of **every** \(k\),
\[
 W_k=\widehat U(k)
 =\frac{m_D(\alpha)+m_{D^\chi}(\alpha)-m_P(\alpha)-m_{P^\chi}(\alpha)}4
   -\frac1{2q^{3/2}}.
\]
The last term cancels the spurious identity contribution from the mask. Substitution \(u\mapsto u/x\) in the cubic sum gives \(\tau(x^{-1})=\chi(x)\tau(x)\). Together with \(\chi(1-x^{-1})=\chi(x)\chi(1-x)\), this proves \(m_{D^\chi}=\overline{m_D}\), including at the bad characters. At the sheaf level, the normalized smooth local system is self-dual with the Verdier Tate twist, inversion supplies the ordinary \(x\)-quadratic twist, and middle extension gives the arithmetic convolution dual \(D^\vee\simeq D^\chi\). [Masked Mellin identity](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:21>)

The exceptional modes do not change these identities. At trivial \(k\) the two lifts \(1,\chi\) both give \(J/r=-1/r\), while \(\widehat B_0=n/2\) and \(\widehat H_0=-h-n/2\). At order-two \(k\), the quartic lifts are inverses. The inversion-even \(N\) and \(P\) traces therefore agree with their respective \(x\)-twists there. That coincidence imposes no positive-density identification. Both lifts are included in the positional checks, and the finite LPs retain the trivial and order-two modes. The position \(-1\) is included whenever its nonedge mask is one, in particular at \(125\). [Exceptional-mode formulas](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:38>)

## Katz groups, determinants, and uniformity

I checked the 185-page packet PDF with SHA-256 `af8a4d93b7795a046480949464621224424060e16d26a3fcca3bcecf12d0aa14` and its supplied text. Page numbers below are printed pages. The common coefficient prime \(\ell=2\) is permitted in all the odd characteristics under consideration. [Original Katz PDF](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.pdf>)

| Claim | Verification |
|---|---|
| Local ranks and conductors | For \(L,N,P,D\), generic ranks are \(1,2,3,3\), and Mellin dimensions are \(1,2,2,3\). Swan conductors vanish. With \(U_j\) a single block, inertia at \(0,1,\infty\) is respectively \((U_1,-U_1,-U_1)\), \((U_2,-U_2,U_2)\), \((U_3,U_3,U_3)\), and \((U_3,-U_3,-U_3)\). Twisting by \(\chi(x)\) switches the two boundary signs and preserves the interior block. The tame drop at \(1\) gives the stated Mellin dimension. |
| Four \(\mathrm{SL}_2\) factors | Theorems 15.1–15.2 apply to TwLeg in odd characteristic with \(-1\) square and distinct twists \(1,\chi\). Theorems 15.3–15.4 apply to the ordinary symmetric square in odd characteristic. All four have Mellin dimension two, arithmetic symplectic self-duality, and individual arithmetic and geometric group \(\mathrm{Sp}_2\). For Theorem 13.1, distinct generic ranks separate an \(N\)-object from a \(P\)-object, inertia at zero separates each twist pair, and translation by \(-1\) moves the unique interior singularity. The combined product is \(\mathrm{SL}_2^4\) both arithmetically and geometrically. See pp. 65–66 and 73–75. |
| The signed factor and Jacobi line | For Theorem 17.1, use the weight-zero smooth input \(\operatorname{Sym}^2(\mathrm{Leg})(1)\otimes\mathcal L_{\chi(1-x)}\) before the final half twist and shift. It is geometrically irreducible, non-Kummer, and fixed by no nonidentity multiplicative translation. Its unipotent part at zero is one \(U_3\) and at infinity is zero. The theorem gives \(\mathrm{GL}_3\) geometrically and arithmetically. The same test with \(U_1\) gives \(\mathbb G_m\) for \(L\). The signed \(x\)-twist contributes the dual representation. See pp. 81–82. |

**There is a shared determinant.** Theorem 16.1 gives the weight lists at \(1,\chi\), respectively,
\[
 N:(-2,2),(0,0),\quad P:(-3,3),(0,0),\quad
 D:(-3,0,0),(0,0,3),\quad L:(-1),(1).
\]
These are fiber-functor weights. In fact \(\det D\) and \(L^{\star3}\) agree geometrically. Their Tannakian quotient has weight zero at both exceptional characters by these lists, and at every other character by goodness, also after extension. Theorem 4.1 and Corollary 16.3 make this line geometrically punctual. Lemma 19.3 with \(\Gamma=\{1\}\) forces its support to be \(1\). An arithmetic scalar can remain. Since \(D^\chi=D^\vee\) and \(L^\chi=L^\vee\), twisting takes the quotient to its dual while fixing its arithmetic punctual line at \(1\). Its scalar is therefore a sign. The proof needs no choice of that sign. [Katz on fiber weights](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.txt:2537>) · [Rank-one classification](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.txt:2609>) · [Support lemma](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.txt:3587>)

The connected geometric derived group nevertheless contains \(\mathrm{SL}_2^4\times\mathrm{SL}_3\), trivially on \(L\). It surjects onto both derived images, whose Lie algebras have no common nonzero simple quotient. On \(L\) and the four two-dimensional factors alone the projection is the full product. Thus \(V=(z,m_N,m_{N^\chi},m_P,m_{P^\chi})\) has the product Haar limit claimed in R207. On any relevant arithmetic coset the kernel fixing those coordinates contains \(\mathrm{SU}_3\). For its standard representation, \(\int h\,dh=0\), hence \(\int\operatorname{tr}(gh)\,dh=0\) for any fixed \(g\). This proves the required vanishing mixed Haar moment for \(m_D\) and its conjugate even with the determinant relation.

**The varying-characteristic step has a uniform bound.** Katz’s Theorem 7.2 concerns extensions of a fixed field in specified degree classes, with finite arithmetic quotient. Applying that theorem alone would leave the prime claim open. For a word
\[
 z^a\prod_{i=1}^4\operatorname{tr}\operatorname{Sym}^{j_i}(g_i)
\]
with optionally one standard \(D\) or \(D^\vee\) factor, let \(J_N=j_1+j_2,\ J_P=j_3+j_4\), and let \(e=0\) or \(1\) record that last factor. The actual representation dimension is \(d_w=3^e\prod_i(j_i+1)\). Iterating Theorem 27.2 on the ambient tensor word and passing to the summand gives the explicit generic-rank bound
\[
 R_w\le 2^{J_N+J_P}3^e
 \left(|a|+J_N+\tfrac32J_P+e\right).
\]
Both constants are independent of the characteristic. Lemma 3.3 gives exactly two bad characters for the direct sum. Corollary 4.2, on **p. 31** of this PDF, gives tensor evaluation on the other \(q-3\). For a word without geometric invariants, character orthogonality averages its raw compact Mellin trace to its stalk at \(1\). There is no geometric \(\delta_1\) constituent, so that stalk has trace of modulus at most \(R_w/\sqrt q\). Each deleted raw trace has modulus at most \(d_w\) by Lemma 2.1 and compact-support weights. Consequently
\[
 \left|\frac1{q-3}\sum_{\alpha\ {\rm good}}\operatorname{tr}_w(\alpha)\right|
 \le \frac{(q-1)R_w/\sqrt q+2d_w}{q-3}.
\]
The relevant nonconstant words have no invariant by the product projection, or by the \(\mathrm{SL}_3\) kernel when \(e=1\). This proves convergence for each fixed polynomial test across the fields in the statement. Compact approximation gives convergence for continuous tests, with no shrinking-window rate. [Katz’s good-character functor](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.txt:1013>) · [Fixed-field theorem and its proof](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.txt:1349>) · [Generic-rank inequality](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/references/mellin331.txt:6082>)

The qualification about negative powers is consequential. At both bad lifts the raw \(z=-q^{-1/2}\), so literally reinserting \(z^{-2}\) adds \(2q/(q-1)\) to an all-character normalized sum. The repaired argument evaluates negative powers by the convolution dual on good characters and reinstates only the **raw compact trace of the convolution object** in the orthogonality step. Equivalently, for bounded coordinate tests one can use \(\bar z\) in place of \(z^{-1}\) on the good circle. This qualification preserves the product law, mixed first moment, eight sign witnesses, and all finite claims. It rules out the literal all-character reciprocal-moment interpretation. [R207 uniformity paragraph](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:75>)

## Attainable slopes and exact cancellation

The zero mixed first moment alone would allow the signed trace to vanish throughout a neighborhood. The two-sided bound for **\(W\)** comes from the two unrestricted \(P\)-traces. Fix an old corner \((\epsilon,2\eta)\). A nonnegative bump placing \(\Re z\) near \(\epsilon\), both \(N\)-traces near \(2\eta\), and both \(P\)-traces within \(\delta\) of \(-2\) has positive limiting mass. The weighted \(D\)-term tends to zero. The weighted mean of \(W\) is at least \(1-\delta/2-o_\delta(1)\). Moving both \(P\)-traces near \(+2\) gives a mean at most \(-1+\delta/2+o_\delta(1)\). Each bump therefore supplies an actual mode, with \(W_+\ge1/2\) or \(W_-\le-1/2\). Taking the maximum of eight field thresholds at each fixed width, then letting the widths decrease successively, gives all witnesses simultaneously on every sufficiently large eligible field. [Corner argument](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:79>)

At each corner give the positive witness weight \(-W_-/(W_+-W_-)\) and the negative witness the remainder. This kills the actual \(W\) exactly. For the interpolated law, R201’s exact identities give
\[
 \left(\mathbb E\widehat F/q,\ \mathbb E\widehat B/r,\ \mathbb E\widehat H/q\right)
 =\left((1-2\eta)/16,\ -\epsilon/2,\ 1/8\right)+o(1).
\]
The four limiting slope vertices surround the origin with margin \(1/16\). For sufficiently small perturbations the four actual projected points still contain zero in their convex hull. A second convex mixture therefore kills \(\widehat F,\widehat B\) exactly, retains zero mean for \(W\), and kills \(\widehat S\) by the positional identity. Its mean objective is \(q(1/8+o(1))\). Since \(H=E+F-B\), this is the **same mean for every** \(E+tF+bB+sS\), regardless of coefficient size.

For the reverse bound, the old primal \(H=C-B\) is feasible. Its nontrivial eigenvalues are \(q(2X_k^2-1)/8+7/8+1/n\), with \(|X_k|\le1\), and its trivial eigenvalue is \(-h-n/2\). This proves the claimed limit. The precise scope of the dual is *guaranteed annihilation on* \(\operatorname{span}(F,B,S)\). The manuscript’s closing “only a three-dimensional family” should not be read as identifying the entire kernel of one linear functional. Unrestricted feasibility would require vanishing on every nonedge inverse pair. [R201 upper certificate](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-codegree-completion-test-201.md:26>) · [R207 mixing and verdict](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-dense-codegree-square-207.md:88>)

## Independent finite certificates

The independent checker imports no project code or saved rows. It builds prime fields by modular arithmetic and extension fields with FLINT, evaluates quadratic characters by Euler’s criterion, counts codegrees by integer intersections of translated neighbor sets, and computes full-field cubic sums at **all eight orders**, including \(9413\). It checks the positional identities, the unsquared inversion identity, the exceptional lifts, and the separate zero-mode term. The supplied checker’s direct inversion assertions concern the symmetric-square and signed traces. Its check of the nodal value assigns the theoretically derived stalk before testing the mask.

For the LP certificate, I used integer enclosures of real cosine sums and solved for positive dual weights on a proposed frequency support by outward interval linear algebra. This avoids the submitted checker’s inverse FFT, positional Gram–Schmidt projection, and PSD repair. The two computations share the problem definitions, field list, symmetry, reported tie to test, Paley Python environment, HiGHS proposal solver, and FLINT/Arb library. Neither certificate relies on HiGHS for feasibility. The new checker and the supplied R207, R201, and R202 checkers all exited successfully. [Independent checker](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/paley-207-audit-check.py>) · [Submitted certificate construction](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/paley-207-codegree-check.py:75>)

Both columns below are independently reproduced outward intervals for \(10^8c/q\). The threshold in these units is \(12{,}500{,}000\).

| \(q\) | Nonedge levels | Two columns | Three columns | Verdict |
|---:|---:|---:|---:|---|
| 25 | 2 | [10999999, 11000001] | [10999999, 11000001] | Equal by the two-level identity |
| 49 | 3 | [7973918, 7973919] | [7973918, 7973919] | Exactly equal despite rank three |
| 125 | 5 | [6666394, 6666395] | [6541039, 6541040] | Strict improvement |
| 41 | 3 | [9813427, 9813428] | [9642565, 9642566] | Strict improvement, both below threshold |
| 97 | 5 | [12500977, 12500978] | [12100367, 12100368] | Crosses below threshold |
| 401 | 10 | [12572276, 12572277] | [12553650, 12553651] | Strict improvement, both above |
| 1009 | 16 | [12578591, 12578592] | [12572678, 12572679] | Strict improvement, both above |
| 9413 | 49 | [12507615, 12507616] | [12506889, 12506890] | Strict improvement, both above |

**The order-49 tie is exact.** Put \(u=\sqrt2\), and on nonedges let \(v\) be the uncentered codegree minus \(5\). In the independently built cyclic indexing the active modes are \(6,8,9,12\). Integer cosine periods give the following exact values.

| Mode | \(\widehat{24E}\) | \(\widehat B\) | \(\widehat{Bv}\) | \(\widehat{Bv^2}\) |
|---:|---:|---:|---:|---:|
| 6 | 69 | −4 | 0 | 0 |
| 8 | 25 | 0 | −6 | 2 |
| 9 | \(73+50u\) | \(2u\) | \(2u\) | \(2u\) |
| 12 | 69 | −4 | 0 | −8 |

The old primal tying \(6,8,9\) also ties \(12\) by the first three columns. The independent interval solve certifies normalized slack greater than \(0.02649\) at every other mode modulo inversion. In the displayed order the exact dual probabilities are
\[
 \frac{(u,\,2u,\,6,\,2u)}{6+5u}.
\]
They are strictly positive and annihilate all three directions. Their pairing with the first column proves
\[
 \frac{c_2(49)}{49}=\frac{c_3(49)}{49}
 =\frac{438+557\sqrt2}{24\cdot49(6+5\sqrt2)}
 =0.0797391870837095787\ldots .
\]
[Independent tie calculation](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/paley-207-audit-check.py:188>)

**Square and prime controls.** At \(q=r^2\), the subfield-unit row is PSD and vanishes at every nonedge. Its Fourier probability is uniform on an annihilator of size \((r+1)/2\), with mass \(2/(r+1)\) at zero. The zero mean of \(\widehat B\) forces every other supported mode to attain \(X=1\). Writing \(h_*=q/8+7/8+1/n\), the resulting unrestricted sandwich is
\[
 h_*-\frac{q+1}{r+1}\le c_{\rm free}(q)\le c_3(q)\le h_*.
\]
The independent positional pairings at \(25\) and \(49\) are respectively \(-1/4\) and \(19/24\) in **unnormalized** units. These check both root congruence classes. At the nonsquare \(125\), the dense column beats even R202’s reported two-pair optimum, while the R201 unrestricted cost is lower still, about \(0.058418q\). At \(401\) and \(1009\), one R202 free pair crosses below \(q/8\) while the dense quadratic family stays above. These comparisons distinguish the families at finite orders. [Square control](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-codegree-completion-test-201.md:41>) · [R202 finite comparisons](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r207-independent-k0hx6rwn/sources/research/gpt-free-nonedge-support-202.md:86>)

The \(97\) crossing proves a strict inequality for one prime. A fixed proportional improvement through R201’s prime implication \(\theta_+(p)\le 2+\sqrt{p/2+4c_{\rm free}(p)}\) requires a fixed gap in the prime limsup. R207 rules that out for quadratic nonedge codegree completions. R202’s earlier obstruction for \(o(\sqrt q)\) modified inverse pairs around the two-column family survives independently. The frozen R207 final supplies no combined sparse-plus-quadratic obstruction and no resolution of the unrestricted prime limsup.

Reproduce the independent check from the packet root with `/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-207-audit-check.py`. Its SHA-256 is `8e313e73cf49d231521e14a9f9bce7ea11fb3a796809cb872f5d3e4bb143e3e2`.