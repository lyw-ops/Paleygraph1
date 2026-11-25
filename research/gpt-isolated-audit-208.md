The study gives two simultaneous necessary conditions for clique-supported scores approaching \(p/8\) along eligible primes. A witnessing clique must have size between \((1/2-o(1))\sqrt p\) and \((1/\sqrt2+o(1))\sqrt p\), and its normalized multiplicative energy \(\mathcal E_\times(K)/|K|^2\) must tend to infinity. The study leaves open whether such cliques exist and whether their signed weights can attain the threshold. The unrestricted free-completion saving and the ordinary Lovász theta limit remain open.

### Shared estimates and possible duplication

- **Equations (1) and (5) measure the same deficit.** A clique-supported vector vanishes on the nonedge contribution to the quadratic form, so it has the same score against \(C\) and the R201 completion \(C-B\). Equation (1) expresses the deficit through the coefficient sum and the nonsquare transform \(Mv\). Equation (5) expresses it through Fourier weights. At prime clique sizes, \(|\sum_xv_x|^2\le |K|=O(\sqrt p)\), so a proportional loss in (1) ultimately requires control of \(\|Mv\|^2\) on the scale of \(p\). The prime rank argument gives only \(p^{1-|K|}\).
- **The size and energy arguments share an entry bound.** The Hasse bound on the R207/R6 cubic sum gives both the size test (2) and the top-eigenvector coordinate bound (3). The energy argument also uses Hanson–Petridis for the upper size bound, Plancherel for the quotient correlations, and the R23 full-character marginal with the R202 Fourier normalization. Endpoint concentration, energy divergence (6), and fixed-budget slack (7) are successive uses of this chain. The simultaneous common-neighbor estimate supplies no weighted transform bound.
- **The proposed quotient estimate is one open obligation.** Since \(m_K(1)=|K|\), bounding \(\sum_{a\ne1}m_K(a)^2\) by \(O(|K|^2)\) is equivalent to bounding normalized energy. It suffices to do this for prime local cliques with \(|K|\ge(1/2-\epsilon)\sqrt p\) for some fixed \(\epsilon>0\), because (2) handles smaller cliques. Failure would identify high-energy supports for a signed spectral test. It would supply no witnessing vector by itself.
- **Some computational work is reusable.** The clique and full-optimum calculations share the R201 rows and underlying R194 field implementation. The checker explicitly reruns the R201 full certifier. That is identifiable method reuse. Whether an earlier run certified the same instances is unknown. R195 concerns the same clique-decomposable cone with a different objective, so its optimum cannot substitute for this comparison.

### Comparisons and controls

The reported intervals strictly separate \(c_{\rm cl}\) from \(c_{\rm free}\) at \(25,125,41,97,401\). At \(49\), matching displayed intervals alone would leave equality undecided. The separate argument pairs an alternating four-vertex dual witness with a full primal completion of the same value, \(73/1176\) after division by \(49\). Equality for that objective establishes no equality of cones.

The square-field subfield indicator is a different witness, including at \(49\). It has \(Mv=0\), maximal normalized energy for its size, and asymptotically reaches the threshold along squares. It tests extensions of a prime argument to general fields. Order \(125\) supplies a nonsquare extension comparison. The square-image and odd-order coset tests require additional structure. High multiplicative energy alone implies neither hypothesis, and the \(5\bmod 8\) size test reaches only the necessary leading constant \(1/2\).

### Claims needing independent validation

1. **Clique reduction and analytic identities.** Check the dual normalization, the decomposition into clique-supported rank-one terms, and the diagonal correction in the cubic-sum derivation of (1). Check the trivial Fourier mode and the nonnegative deficits in (5) against the R201 spectrum. These steps connect the signed block eigenvalue to both deficit formulas. For a near-optimal mixture, the reduction guarantees a near-optimal atom, without imposing the size and energy conclusions on every atom.
2. **Prime asymptotics and structured cases.** Verify the Hanson–Petridis hypotheses after adjoining field zero, the eigenvector and Plancherel constants in (3)–(7), and the order of limits. The endpoint density is used at fixed \(e\) before \(p\) grows. The rank claim needs the proper-column Vandermonde argument in characteristic \(p\) and its transfer by an integer minor. The square-field cancellation and the two congruence cases for square-image closure need their own character calculations.
3. **Finite certificates.** Verify the field rows and edge mask, completeness of rooted maximal-clique enumeration, stabilizer counts, and the \(nq\) scaling in each integer eigenvalue enclosure. A strict gap requires a certified upper bound over **every** clique orbit below a certified full-dual lower bound. At \(49\), independently check the signed block, the completion’s prescribed entries, and the slack polynomial. Both finite routes use the same field row, so agreement cannot detect an error in that input. The imported implementations and replay output are absent from the enclosure.

The thread label and round references establish what the study attributes to earlier work. They do not establish which calls were selected, whether any work ran concurrently, when an overlap was recognized, or whether recognizing it would have changed dispatch. No pre-dispatch comparison or candidate record is enclosed. Actual duplication, timing, and dispatch impact are unknown.

---

## Post-lock mathematical review

# Round 208 independent referee report

**I support the study’s stated inconclusive verdict and its six finite conclusions.** Along any sequence of eligible primes on which a clique-supported unit vector scores \((1/8-o(1))p\), its containing clique \(K\) must satisfy both
\[
 (1/2-o(1))\sqrt p\le |K|\le(1/\sqrt2+o(1))\sqrt p,
 \qquad
 \frac{\mathcal E_\times(K)}{|K|^2}\longrightarrow\infty.
\]
The energy conclusion is a genuine restriction on the unweighted support. It uses an eigenvector estimate beyond the inherited Jacobi law. Neither condition supplies a witness. I found no missing term that changes the submitted conclusions.

I independently rebuilt the graphs and certified both optima at every reported order. Five gaps are strictly positive. At \(49\), the signed clique witness and the full primal completion give the exact common value \(73/1176\) after division by field order. The audit also gives a more specific follow-up for odd-order subgroup cliques at primes \(5\bmod 8\). [Independent checker](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r208-independent-62h_w1hd/sources/research/paley-208-audit-check.py>)

## Dispatch comparison and realized reuse

The released manifest records one completed research lane, `clique-supported-completion-dual`. The assessed snapshot was captured at 16:40:15 UTC on November 25, before the pre-spawn timestamp at 16:40:18. The session metadata is dated 16:40:26 and the research final 16:48:52. The independent blind request followed at 16:49:00. The packet hashes match the bound snapshot, mission, coordinator record, research study and submitted checker. The snapshot has an empty per-call candidate-ID list and an empty `known_shared` list. `cand:free-codegree-prime-saving` names the parent obligation. **No concurrent research duplication or omitted between-call comparison is evidenced.** The timestamps do not date the discovery of individual arguments.

The released sources resolve several questions that were unknown in the blind assessment.

- **R201 had already certified the full optimum at all six orders.** R208 reran that certifier on the same centered objective and field orders. This was a deliberate same-order comparison. The new finite work was maximizing the codegree score over all clique blocks and, at \(49\), finding an exact matching pair.
- **R195 had already studied signed clique-supported factors** and recorded maximum clique sizes at several of these orders. Its objective was the all-ones pairing. A maximum-size calculation cannot replace the present principal-block calculation. At \(49\), a four-vertex block attains the optimum while the six-vertex subfield indicator scores much less.
- **R202 supplied the exact full-dual deficit**, including its separate trivial-frequency term. R23/R6 supplied the full-character Jacobi marginal. R207 supplied the cubic trace identity through R6. Its restricted three-column dual cancels only those columns and cannot supply the full-dual lower bound. The predispatch assessment identified this distinction correctly.
- One further archived overlap is that **R6’s strict prime inequality \(|X_j|<1\) at nontrivial frequencies already implies qualitative real injectivity on proper supports**, once the spatial matrix identity below is written down. R208 gives a separate modular proof and a determinant bound. Also, all three primes in the submitted finite table are \(1\bmod8\). The \(125\) comparison covers a nonsquare extension, but leaves the \(5\bmod8\) *prime* case unsampled. I added \(p=37\) as a finite control. Neither observation calls for a different dispatch.

## The objective and its two SDP directions

Let \(Q\) be the nonzero squares, \(n=(q-1)/2\), and \(A\) the adjacency matrix on \(Q\) with \(A_{xy}=1_{\{x-y\in Q\}}\). Write \(B=J-I-A\), \(d=(q-5)/4\), \(h=d-d^2/n\), \(C=A^2-(d^2/n)J-hI\), and \(E=A\circ C\). Here \(A^2\) counts local common neighbors and \(C_{xx}=0\).

The R201 primal minimizes \(\lambda_{\max}(R)\) with diagonal zero and the edge entries prescribed. Every feasible completion gives an **upper** bound. The full dual maximizes \(\langle E,Z\rangle\) over PSD matrices of trace one with every off-diagonal nonedge entry zero. Every such \(Z\) gives a **lower** bound, since \(\langle E,Z\rangle=\langle R,Z\rangle\le\lambda_{\max}(R)\). Strict primal feasibility gives equality of the optimal values. In particular, a finite separation requires a clique upper bound below a full **lower** bound.

The absolute support of \(v\) is a set \(K\subset Q\). The positional support condition on the averaged matrix concerns **ratios** \(y/x\). Multiplication by \(a\in Q\) preserves the graph and \(C\), and the translation average of \(vv^*\) has trace one and vanishes at every forbidden ratio. There is no requirement that the absolute labels of \(K\) all be neighbors of the label \(1\). Addition of an exponent is multiplication in the field. The exponent zero used in the enumeration is the field element \(1\), distinct from the field zero adjoined in the clique bound.

On a clique \(E_{KK}=C_{KK}\). The Rayleigh maximum is the largest **algebraic** eigenvalue, with arbitrary signs allowed. For \(v=u+iw\), the score is \(u^\top C u+w^\top Cw\), and the two squared norms sum to one. A real top eigenvector suffices. Spectrally decomposing each PSD block and using its trace as its mixture weight proves
\[
 c_{\rm cl}=\max_{K\ \mathrm{maximal}}\lambda_{\max}(C_{KK})\le c_{\rm free}.
\]
Zero extension justifies taking maximal cliques. On the primal side, averaging a completion preserves its fixed entries and cannot increase its largest eigenvalue. On the dual side, averaging preserves the objective. A near-optimal mixture must have a near-optimal atom. Its low-weight atoms need not satisfy the near-saturation conclusions. [R201 objective and square control](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r208-independent-62h_w1hd/sources/research/gpt-codegree-completion-test-201.md>) · [R202 full-dual dispersion formula](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r208-independent-62h_w1hd/sources/research/native-claude-audit-202.md>)

## Independent spatial derivation, prime rank, and square controls

Put \(S_{xy}=\chi(x-y)\) on \(Q\), and \(M_{t,x}=\chi(t-x)\) with rows indexed by nonsquares and columns by \(Q\). The full-field sign matrix has square \(qI-J\). Restrict its columns to \(Q\) and split its rows into \(Q\), the nonsquares, and \(\{0\}\). The row at zero is all ones because \(\chi(-1)=1\). Hence
\[
 M^*M=qI-2J-S^2,\qquad S=2A-J+I.
\]
Substitution, using \(AJ=dJ\), gives the **global matrix identity**
\[
 C-B=h_*I-(1+1/n)J-\tfrac14M^*M,\qquad
 h_*=(q+7)/8+1/n .
\]
For a unit vector on a clique, \(v^*Bv=0\). Its deficit is therefore exactly
\[
 h_*-v^*Cv=(1+1/n)\Big|\sum_xv_x\Big|^2+\tfrac14\|Mv\|_2^2 .
\]
This checks the sign of the trivial mass and the factor \(1/4\) independently of the elliptic-trace derivation. For general supports the global identity applies to \(C-B\).

The entry calculation agrees. For distinct \(x,y\in Q\), the unrestricted two-character correlation is \(-1\) and its \(t=0\) term is \(+1\). Restricting to square \(t\) gives \((S^2)_{xy}=(\tau(y/x)-2)/2\). On an edge the resulting entry is \(\tau(y/x)/8-b\), where \(b=3/4+1/n\). At \(x=y\) the cubic sum is \(-1\), whereas \(C_{xx}=0\). Substituting the off-diagonal expression on the diagonal would give a wrong constant. The checker verified the global matrix identity entrywise and the cubic identity at every edge ratio of each tested field.

**Prime rank.** For \(q=p\), take any \(K\subsetneq Q\) of size \(k\), with no clique assumption. A column relation for \(M_K\) over \(\mathbb F_p\) gives a polynomial \(P(T)=\sum_{x\in K}a_x(T-x)^n\) vanishing on the \(n\) roots of \(T^n+1\). Its degree is at most \(n\), so \(P=c(T^n+1)\). The intermediate binomial coefficients are nonzero modulo \(p\). Comparing coefficients gives \(\sum a_xx^j=0\) for \(1\le j\le n-1\). The first \(k\) equations are an invertible Vandermonde system times a nonzero diagonal. A \(k\)-minor is consequently nonzero modulo \(p\), hence nonzero as an integer. This proves real and complex column independence. The full matrix has the constant vector in its kernel. For \(k\ge1\), the positive integer Gram determinant is at least one and every Gram eigenvalue is at most \(p\). Thus \(\lambda_{\min}(M_K^*M_K)\ge p^{1-k}\). A proportional deficit would need leakage squared of order \(p\) on the relevant vectors. This determinant estimate does not approach that scale.

**Squares.** For \(q=r^2\) and any odd prime-power root \(r\), let \(K=\mathbb F_r^\times\). For every nonsquare \(t\), the quadratic \(N(t-x)=(t-x)(t^r-x)\) in \(x\in\mathbb F_r\) has nonzero discriminant and leading coefficient one. Its quadratic-character sum is \(-1\). Its term at \(x=0\) is already \(-1\), so \(M1_K=0\) exactly. This holds for both \(r\equiv1,3\bmod4\). The unit indicator has \(|\sum v|^2=r-1\), so its score is \(h_*-(q+1)/(r+1)\). Its Fourier mass at zero is \(2/(r+1)\). It lies in the exact leakage kernel and still pays the trivial-mode loss. Its normalized score tends to \(1/8\) in both root classes. At \(25\) and \(49\) I obtained \(-1/100\) and \(19/1176\), respectively. Order \(125=5^3\) is a nonsquare extension and receives neither this subfield conclusion nor the prime-field rank and clique arguments.

## Size, energy, and the order of limits

Hasse gives \(|\tau(a)|\le2\sqrt q\) on the distinct edges. The constant offset contributes **exactly** \(b(1-|\sum v|^2)\), which can be positive for signed weights. Consequently
\[
 v^*Cv\le \frac{\sqrt q}{4}(\|v\|_1^2-1)+b.
\]
A score at least \((1/8-\delta)q\) requires
\[
 k\ge\|v\|_1^2\ge 1+\frac{4((1/8-\delta)q-b)}{\sqrt q}.
\]
This gives the leading lower coefficient \(1/2\).

In the enclosed Hanson–Petridis paper, Theorem 1.2 gives \(|A'||B'|\le d'+|B'\cap(-A')|\) if \(A'+B'\subset Z_{d'}\cup\{0\}\) over a **prime** field, with \(d'\) a proper divisor of \(p-1\). Corollary 1.5 applied to \(K\cup\{0\}\), with \(d'=n\), gives \(k(k+1)\le n\). For \(U\subseteq K\), take \(A'=U\cup\{0\}\) and \(B'=-(U\cup\{0\}\cup N_H(U))\). The intersection term has size \(u+1\), giving \((u+1)(u+|N_H(U)|)\le n\). The guaranteed \(k-u\) clique neighbors recover at most the original size bound. There is no weighted leakage estimate in this count. [Hanson–Petridis, Theorem 1.2 and Corollary 1.5](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r208-independent-62h_w1hd/sources/references/hanson-petridis.pdf>)

For the energy implication, use \(\widehat v(j)=\sum_{x\in Q}v_x\overline{j(x)}\), inverse factor \(1/n\), and \(w_j=|\widehat v(j)|^2/n\). Then \(\sum_jw_j=1\), \(w_0=|\sum v|^2/n\le k/n=O(p^{-1/2})\), and \(X_0=-1/\sqrt p\). The trivial eigenvalue of \(C-B\) is \(-h-n/2\). Its deficit from \(h_*\) is \((p+1)/2\). The nontrivial eigenvalues give the exact formula
\[
 \frac{h_*-v^*Cv}{p}
 =\frac{p+1}{2p}w_0+\frac14\sum_{j\ne0}w_j(1-X_j^2).
\]
Replacing the trivial summand by \(w_0(1-X_0^2)/4\) gives a lower bound on the deficit. No assumption that the two endpoints carry equal mass is needed.

For **fixed** \(0<e<1\), the inherited full-character arcsine law gives density \(\rho_e=(2/\pi)\arcsin\sqrt e\) for \(F_e=\{j:1-X_j^2<e\}\). Near-saturation forces \(w(F_e)\to1\). Cauchy–Schwarz gives \(\liminf n\sum_jw_j^2\ge1/\rho_e\). First take \(p\to\infty\) on the witness sequence, then \(e\downarrow0\). Thus the collision factor \(n\sum w_j^2\) diverges, or equivalently the order-two entropy deficit \(\log n-H_2(w)\) diverges. The effective support \(1/\sum w_j^2\) is \(o(n)\) and can still grow. No shrinking-band equidistribution theorem is used.

**The new step converts this weighted statement into an unweighted support restriction.** Replace a witness inside the same \(K\) by a unit top eigenvector. Its score \(\lambda\) remains squeezed between the original score and \(h_*\). With \(D_p=\sqrt p/4+b\), the signed eigenvector equation gives \(\|v\|_\infty\le D_p\sqrt k/\lambda\) for \(\lambda>0\). The Fourier transform of \(r(a)=\sum_x\overline{v_x}v_{ax}\) is \(|\widehat v(j)|^2\). Therefore
\[
 n\sum_jw_j^2=\sum_a|r(a)|^2
 \le \|v\|_\infty^4\sum_a m_K(a)^2
 \le (16+o(1))\frac{k^4}{p^2}\frac{\mathcal E_\times(K)}{k^2}
 \le (4+o(1))\frac{\mathcal E_\times(K)}{k^2}
\]
when \(\lambda/p\to1/8\). This proves divergence along the entire sequence. The conversion uses both delocalization of the top eigenvector and the square-root upper bound on \(k\). Arcsine density by itself gives neither.

For each fixed energy budget \(\mathcal E_\times(K)\le Mk^2\), \(M\ge1\), the factor is eventually at most \(8M\) when \(\lambda\ge p/9\), since \((9/4)^4/4<8\). With \(e=\sin^2(\pi/(128M))\), the limiting band density is \(1/(64M)\), eventually at most \(1/(32M)\). Its mass is at most \(1/2\), yielding normalized loss at least \(e/8\) in the limsup. The discarded scores below \(p/9\) obey the same upper bound. This validates (7) for fixed \(M\), including mixtures from that class. The loss depends on \(M\).

There is a concrete reason to retain the size window in any proposed energy theorem. The packet’s geometric-progression construction gives primes \(p>4^{2L}\) for which \(4^j-1\) is a square for \(1\le j\le L\), by its stated progression, Dirichlet’s theorem and quadratic reciprocity. Then \(K=\{1,4,\ldots,4^{L-1}\}\) is a prime local clique. Its distinct quotient multiplicities give
\[
 \mathcal E_\times(K)=L^2+2\sum_{j=1}^{L-1}j^2=(2L^3+L)/3.
\]
Its energy ratio diverges, while its normalized score tends to zero by the size bound. Thus an unrestricted constant energy bound for **all** prime cliques is false, and high energy alone has no converse. The proposed estimate at square-root size survives this example. Whether any prime cliques satisfy both necessary conditions there and attain the threshold remains open. [Geometric-progression construction in the packet](</var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r208-independent-62h_w1hd/sources/research/square-order-control.md>)

## Square images and subgroup cliques

If \(K^{(2)}\) is a clique, \((x^2-y^2)/(x-y)=x+y\) handles distinct nonantipodal pairs. At \(p\equiv1\bmod8\), \(\chi(2)=1\) handles the remaining distinct antipodal vertices in \(K\cup(-K)\). Writing \(i=|K\cap(-K)|\), Hanson–Petridis gives \((2k-i)(2k-i+1)\le n\). Near-saturation then requires \(i\ge(1-1/\sqrt2-o(1))\sqrt p\). An odd-order subgroup coset in \(Q\) has \(i=0\) and its square image is a square-multiplier translate. Its normalized signed score has limsup at most \(1/(8\sqrt2)\).

At \(p\equiv5\bmod8\), the intersection is empty for every clique, since \(2x\) is a nonsquare. Under square-image closure, the union has exactly one negative neighbor per vertex, its antipode. The ambient sign matrix has square \(pI-J\), so the indicator Rayleigh quotient \(2k-3\) gives \(k\le(\sqrt p+3)/2\). This reaches the necessary leading coefficient \(1/2\) without giving strict slack. Neither square-image closure nor subgroup structure follows from divergent energy.

## Independent finite certificates

The table gives closed outward intervals in units of \(10^{-8}\). Each objective and each difference has already been divided by \(q\). The differences were bounded before display rounding.

| \(q\) | All maximal cliques | Size × number of multiplier orbits | \(c_{\rm cl}/q\) | \(c_{\rm free}/q\) | \((c_{\rm free}-c_{\rm cl})/q\) |
|---:|---:|---|---:|---:|---:|
| 25 | 15 | 2×1, 4×1 | [8333333, 8333334] | [10999999, 11000001] | [2666666, 2666667] |
| 49 | 34 | 4×2, 6×1 | [6207482, 6207483] | [6207482, 6207483] | **0 exactly** |
| 125 | 1,364 | 4×5, 5×3, 6×14 | [3184184, 3184185] | [5841791, 5841792] | [2657606, 2657607] |
| 41 | 25 | 4×2 | **5000000 exactly** | [7279404, 7279405] | [2279404, 2279405] |
| 97 | 1,152 | 4×11, 5×14 | [7237972, 7237973] | [8042790, 8042791] | [804818, 804819] |
| 401 | 504,500 | 4×13, 6×1866, 7×576, 8×74 | [4569282, 4569283] | [7256790, 7256791] | [2687508, 2687509] |
| 37, extra control | 60 | 3×4 | [6576501, 6576502] | [8384303, 8384304] | [1807802, 1807803] |

I built the fields with FLINT, formed \(Q\) by squaring field elements, tested actual differences for adjacency, and computed the full integer matrix \(nA^2-d^2J-nhI\). I enumerated increasing cliques on the **whole graph**, testing maximality against all vertices, before partitioning the result into complete multiplier orbits. Each principal-block enclosure used exact shifted integer characteristic polynomials. For a real symmetric matrix all roots are real, and the shifted polynomial has no positive root exactly when all its coefficients are nonnegative. The constant coefficient distinguishes equality at the upper endpoint. This gives the exact tick at \(41\).

For the full optimum I solved separate floating primal and positional-dual LPs to propose rows. I bounded every mode of the rounded rational primal using integer enclosures of elementary cosines. The rational dual row has exact nonedge zeros. An integer diagonal correction verified against every mode gives PSD, and division by the repaired trace yields the rational lower bound. Inverse-pair multiplicities are one at the identity and the order-two position, two elsewhere. The code checks all frequencies, including zero. Rounding changes only the proposed free variables and dual witness. The certificates apply to the exact field graph.

**Exact \(49\) check.** In the stated exponent coordinates the four-vertex block of \(nC\) has first row \((0,-25,23,-25)\). Its product with \((1,-1,1,-1)\) is \(73(1,-1,1,-1)\), giving the normalized dual lower bound \(73/(24\cdot49)\). I filled the six nonedge inverse pairs with the submitted integers and checked every fixed entry and symmetry. For that completion I obtained
\[
 \det(xI+73I-nR)=x^{13}(x+216)(x+192)^2(x^2+288x+16128)^4.
\]
It is positive for every \(x>0\). A negative eigenvalue of \(73I-nR\) would give a positive root, so \(nR\preceq73I\). This supplies the opposite, full-primal bound. Equality of these values does not establish equality of the two feasible classes.

I also replayed the submitted checker successfully. The two computations share the field orders, objective, multiplier symmetry, numerical libraries, HiGHS proposals, and FLINT/Arb arithmetic. The displayed \(49\) witness and completion are shared inputs. My checker imports no project module, field row, clique list, LP result or spectrum. Its graph construction, full enumeration, block tests and rational full bounds are separate implementations. The finite claims have all been replicated. The asymptotic review uses the archived Jacobi marginal as an inherited theorem. It does not independently reprove that equidistribution theorem.

## Next test and status of the prime target

The study’s broad proposal is to bound \(\sum_{a\ne1}m_K(a)^2=O(k^2)\) for prime local cliques with \(k\ge(1/2-\epsilon)\sqrt p\), for some fixed \(\epsilon>0\). Success, combined with (7) and the size estimate below the window, would exclude every clique mixture uniformly. A cofinal failure would produce high-energy supports on which to test the spatial leakage.

A more targeted test for general large cliques is the weighted trace sum
\[
 \sum_{a\ne1}m_K(a)\tau(a)^2.
\]
This is exactly the squared Frobenius norm of the zero-diagonal matrix with entries \(\tau(y/x)\) on \(K\). A bound of \((1-\eta)p^2\), for fixed \(\eta>0\) on the remaining large, high-energy supports, would give \(\lambda_{\max}(C_{KK})\le b+\sqrt{1-\eta}\,p/8\). It would break the threshold while permitting large quotient multiplicities. The packet contains no such weighted estimate.

There is an even narrower test for the unresolved odd-order subgroup cosets at \(p\equiv5\bmod8\). On a subgroup \(L\) of size \(k\), the clique block diagonalizes in its characters. For any nontrivial \(\psi\), odd order gives \(\sum_{a\in L}(\Re\psi(a))^2=k/2\). Inversion symmetry, Hasse, and Cauchy–Schwarz bound its eigenvalue by \(b+\sqrt p\,k/(4\sqrt2)\). The size bound above already puts these modes at normalized limsup at most \(1/(8\sqrt2)\). **Only the indicator mode remains for this subclass.** A fixed deficit below \(2\sqrt p\) in the mean of \(\tau(a)\) over \(L\setminus\{1\}\) for \(k\sim\sqrt p/2\) would exclude it. At the extra control \(p=37\), the order-three subgroup has normalized indicator score \(-28/333\) and nontrivial-character score \(14/333\), illustrating why the sign distinction matters.

The prime clique limsup, `cand:free-codegree-prime-saving`, and the ordinary target \(\vartheta(\overline H)/\sqrt{(p-1)/2}\to1\) remain open. A cofinal saturating clique witness would rule out a uniform free-completion saving by the R201 upper bound. A uniform gap for all clique mixtures would eliminate that witness class while leaving general PSD duals to be controlled.