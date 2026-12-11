# R343 line S: independent audit of the scale barrier

Auditor: GPT Astra (gpt-6.2-astra) through one OpenAI API call with web search and no repository access, in place of the planned Claude subagent at the instruction of the user; prompt SHA-256 and inlined files in coordination/round-343-inflight.json; brief coordination/missions/round-343/audit-s-343.brief.md; raw output coordination/drafts/round-343-gpt-audit-scale-barrier-raw-output.md, reproduced below unchanged. This is an agent audit. It is not a human acceptance and not a mathematical certification. The auditor could not run code.

# R343 line S: independent audit

**Verdict: accept the quartic eigenvector and a scoped obstruction. Do not accept an unconditional asymptotic barrier for the literal class C.** The difference is the quantifier in \(U(c)\): a countermodel at \(p=257\), or even at 204 specified primes, does not contradict a statement that starts at an unspecified \(p_0\). There is an unconditional asymptotic barrier for a slightly weaker class. The distinction matters because the missing conditions are numerical bounds on the constant vector, not on the vector exhibiting the obstruction.

## Verdict per claim

| Claim | Verdict |
|---|---|
| 1. Class C and corrections to the brief | **Accept as a chosen list, with scope corrections.** It is not the class of all recorded information about \(D\). The omitted multiplicative Fourier identity in `fourier.md` is particularly important: it separates \(D\) from \(X_4\) by an order of magnitude. Theorem D is prime-specific, not field-general. |
| 2. Quartic model at \(p=d^4+1\) | **Confirmed for even \(d\), with \(d\ge4\) for the constant 1.1.** In fact the unnormalized row sum is \(-1\), not just one of \(0,-1\). The eigenvalue is exact; it need not be the largest eigenvalue. All literal members of C hold with their proper source hypotheses. |
| 3. Other proved statements | **Mixed.** The one-anchor improvement, interval edge, independent-plant rejection and large-mask comparison are valid. Universal interval failure of Theorem A, norm \(5/4\) *from Proposition P*, and optimality of the density-scale Wronskian bound are not proved. Lemma S2 needs a parity distinction and a short sign repair. |
| 4. Katz and the numerical range | **The citation works at its original source.** Katz proves a slightly stronger monomial estimate than the one used. The all-prime quartic edge and the stated crude rate follow. The prime scan is a binary64 FFT diagnostic, not a certified lower bound, and its full range begins at 13, not 5. |
| 5. Consequence and open lemma | **Weaken the consequence.** There is no unconditional infinite full-list family in the report. L343 is a genuinely weaker rate target, but proposing it supplies no new density-scale estimate. Neither L343 nor \(U(c)\) is decided. The controls are useful falsification tests, not necessary and sufficient acceptance tests. |

## 1. The class and the information left out

I use \(r=\sqrt p\), \(S=rT\), and \(M_X=T_X\). In comparing R325 with the model one must replace the distinguished set by \(X\), including in \(u=1_X/\sqrt{|X|}\), \(\mu\), \(\lambda_0\), \(e\), and \(m\). One must **not** replace an assumption such as "\(X\) is the common neighborhood of 0 and 1" by its consequences and then claim to have tested the assumption.

**C(i)** consists of the ambient R341 Wronskian results W, M, R, RNC and S; the Redei minor (1), sharpened to (1'); R342 B2 (1)-(4); and R342 A2 Lemma E, \(W^s\), F and J, in all admissible charts and at all sizes **within their individual hypotheses**. This interpretation covers the audited mask version of B2 (4), not only indicator masks. Three corrections:

* With \(t=\lfloor0.99r\rfloor\), B2 (1) is for \(v\ge t\), (2) for \(v\ge t+1\), with the stated proportions for sufficiently large primes. B2 (3) is *stated* for \(0.995r\le s\le1.03r\). Its proof extends it to every \(s\ge0.995r\). The all-prime improvement in the B2 audit is for the **set** operator bound; it is not an all-prime verification of every intermediate asymptotic constant.
* For the Redei minor, \(m^2<p\) and \(2k<m(m-1)\) have not gone away. For the Wronskians, unsigned W uses \(\rho+\kappa=n-1\); switched \(W^s\) uses \(n-2\). R343 Section 2.1 incorrectly assigns the latter to both. Averaging a \(t\)-subset preserves the signed density of distinct ordered pairs, and inversion about an anchor gives the triangle version. This is a precise sense in which the B2 bounds at large sizes carry information from the square-root scale. It is not a proof that every large-size Wronskian inequality is redundant.
* In checking small explicit primes, “satisfies every theorem” means **with its hypotheses**. An asymptotic theorem with an unspecified threshold does not certify its numerical conclusion at 257. The model inherits the actual theorem, not the conclusion with the threshold erased.

**C(ii)** is the nine-member list checked below. For R325 B the stated range is \(q\ge13\); for the numerical part of C it is \(q\ge101\). R325 C1 is unconditional linear algebra; C's numerical bounds use (E1), (E2); only the final conjectural edge consequence needs Kunisky's conjecture. The worker is right about this correction. The low traces on the supplied record are \(\operatorname{tr}M=0\) and \(\operatorname{tr}M^2=|D|(|D|-1)/p\). There **is** an exact identity \(\operatorname{tr}M^3=H(1_D)/p^{3/2}\) in B2, but no evaluated third trace as a function of \(p\) in the appended project sources. Finite integer evaluations are not such a formula.

The worker added additive Fourier uniformity and one anchor. These are legitimate strengthenings. But the following omitted information changes what can be inferred from the model:

1. **The second anchor and exact size.** \(D=Q\cap(1-Q)\), has size \((p-5)/4\), excludes 1, and is invariant under \(x\mapsto1-x\) and \(x\mapsto1/x\). The unmodified \(X_4\) even contains 1. With the pattern and both specified anchors fixed, the common neighborhood is determined, so replacing it by a different set is no longer a countermodel. Deleting a point from \(X_4\) restores the size, not the defining relation. For a flat eigenvector and zero diagonal the deletion changes its quotient by the factor \((|X_4|-2)/(|X_4|-1)\); it does not preserve the proof of every other condition.
2. **Multiplicative Fourier uniformity is on record, not just conjectural.** On \(Q\) put \(w(x)=\chi(1-x)\). The exact formula in `fourier.md` is
   \[
   2\,1_D=1+w-\delta_1 .
   \]
   For every nontrivial character \(\eta\) of \(Q\) this gives
   \[
   2\widehat{1_D}(\eta)=\widehat w(\eta)-1,\qquad
   |\widehat w(\eta)|\le r.
   \]
   The last inequality also follows by diagonalizing \(T_Q\). But for the nontrivial character of \(Q/X_4\), \(\widehat{1_{X_4}}(\eta)=|X_4|\). Thus merely adding the recorded multiplicative Fourier bound, without specifying either the second anchor or the exact set, rejects the model for large \(p\). This bound holds at squares too. It is different from the worker's numerical test of the Rayleigh quotient of a restricted character. Also, the final projector formula in R343 Section 7.3 is missing a term: the projector is multiplication by \((1+w-\delta_1)/2\), not by \((1+w)/2\).
3. **Row sums.** R325 C2 and the two-sided absolute estimates (E1), (E2) give
   \[
   \sum_{x\in D}a_x^2=q^2/4+O(q^{3/2}),\quad
   \sum_{x\in D}a_x=O(q),\quad
   \|M u\|^2=1/16+O(q^{-1/2}).
   \]
   Since \(e=O(q^{-1/2})\), the centered variance \(m^2\) has the same asymptotic. This is field-general, including squares, on the same cited inputs as R325. In contrast \(m^2=0\) on every \(X_4\). It is the variance, not an equality \(\|Mu\|^2=1/16\), that gives the cleanest distinction.
4. **Fourth moment and character test.** The \(9/64\) quartic limit follows from Katz, as below. The corresponding \(7/64\) limit for \(D\), in particular along squares, is **not proved by the cited tables or by R325**. Neither R343 script implements a square field. The character-test assertion has more support than the fourth-moment assertion, but the worker labels its proof missing, correctly. One can justify it **on the Legendre-sheaf input of R325 Section 4.3**: for \(u\in Q\setminus\{1\}\), expanding the three factors for \(x,1-x,1-ux\) on the whole field gives
   \[
   N(u)=q/8+a_{1/u}/8+O(1)=q/8+a_u/8+O(1).
   \]
   The single-factor sums vanish, the quadratic sums and the endpoint corrections are bounded, and the last equality follows by scaling, since \(u\) is square. The asserted pointwise approximation is **not** valid at \(u=1\), but \(w(1)=0\). To sum the cubic term, extend the test character to the full multiplicative group and insert \((1+\chi(u))/2\). Each resulting sum twists the rank-two Legendre trace by a tame rank-one character on the same three-punctured line, with factors at \(u\) and \(1-u\). Geometric irreducibility survives twisting; the same compact-support Euler characteristic and weight argument as for (E1) bounds each sum by \(2q\), uniformly in the character. Dividing by \(r|D|\) gives \(\mathrm{RQ}(1_D\eta)=\Lambda(\eta)/2+O(1/r)\), on squares as well. This is an extension of the *argument* for (E1), not a consequence of the single numerical inequality called (E1). Even this stronger reading controls individual character tests, not their arbitrary superpositions.

Thus C is a meaningful list for a black-box test. It is not the natural closure of what is already known about the pair.

## 2. Quartic model: independent derivation and checklist

### Exact eigenvalue

Write \(g\) for a primitive root, \(X_4=\langle g^4\rangle\). For \(x,y\in X_4\), \(S_{xy}=w(y/x)\). Consequently every group character \(\xi\) is an eigenvector and its **unnormalized** eigenvalue is \(\sum_{u\in X_4}w(u)\xi(u)\). Inversion preserves \(w\) on this subgroup, so the eigenvalue is real. For \(p=d^4+1\) with \(d\) even we have \(p\equiv1\bmod16\), and \(\xi(g^{4j})=(-1)^j\) is precisely the sign vector in the claim.

Here are the two sum evaluations needed; the sign of the first matters. Let \(A_j\) be the sum of \(w\) on the class of logarithm \(j\bmod8\), let \(\alpha(g)=\exp(2\pi i/8)\), and write \(J=\sum_{u\ne0}w(u)\alpha(u)\). Inversion gives \(A_{-j}=(-1)^jA_j\). Pairing conjugate exponents therefore gives
\[
 J=c+\sqrt{-2}\,b,\qquad c=A_0-A_4,\quad b=A_1+A_3 .
\]
The order-eight character, \(\chi\), and their product are nontrivial. The Gauss quotient identity and Gauss magnitudes give \(J\overline J=p\). Hence \(c^2+2b^2=p\), and \(c\) is the desired unnormalized eigenvalue. These Gauss identities, with the requisite nontriviality hypotheses, are also stated in Kunisky, Propositions 3.8 and 3.10. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

To resolve the sign, pair \(u,u^{-1}\) in \(X_4\). Each nonfixed pair contributes \(2\bmod4\) to \(c\). At 1 the contribution vanishes; at \(-1\) it is \(+1\) because \(\chi(2)=1\) and \(-1\) is an eighth power here. Thus \(c\equiv1+(|X_4|-2)\equiv3\bmod4\). The ring \(\mathbb Z[\sqrt{-2}]\) is norm-Euclidean: rounding the two rational coordinates leaves norm at most \(1/4+2/4<1\). Its units are \(\pm1\). Unique factorization and
\[
 p=(d^2-1)^2+2d^2
\]
now force \(|c|=d^2-1\), and the congruence forces the plus sign. This proves the eigen-equation on **every coordinate**, without a matrix computation.

For the row sum \(\rho=\sum_{X_4}w\), the sum on all of \(Q\) is \((-1-1)/2=-1\), by expanding its indicator and evaluating the quadratic character sum of \(u(1-u)\). The same inversion calculation, this time with a quartic character, gives a Gaussian integer of norm \(p\) and real part \(2\rho+1\). This real part is odd. The representation \(p=1+(d^2)^2\) and unique factorization in \(\mathbb Z[i]\) force \(2\rho+1=\pm1\). In fact \(|X_4|-1\) is odd and \(\rho\) is the sum of that many signs; hence **\(\rho=-1\)**.

Finally, for the exhibited eigenvalue,
\[
 \lambda=\frac{d^2-1}{r},\qquad r(1-\lambda)=1+\frac{1}{r+d^2}.
\]
This is less than \(1.1\) for \(d\ge4\); at \(d=2\) it exceeds \(1.1\). At \(p=257\), \(257=15^2+2\cdot4^2=1^2+16^2\), so the exact eigenvalue is \(15/\sqrt{257}\), the row sum of \(S_{X_4}\) is \(-1\), and there are 32 plus and 32 minus coordinates. This checks the claimed eigenpair, **not** the assertion that it is the top eigenpair at 257. In general the formula gives an upper bound on the *edge gap*, not an asymptotic equivalent for it.

### Every member of C

| Member | Why it holds, and what it uses |
|---|---|
| R341 W and corollaries M, R, RNC, S | Ambient set/shift statements. The field and sign pattern have not changed, even for sets involving points outside \(X_4\). |
| R341 (1), (1') | Ambient finite-field direction statements, with their grid-size and cap hypotheses. No use of \(D\). |
| B2 (1), (2), (3), (4) | Respectively ambient signed-pair, anchored-triangle, sampled-mask and weighted-operator bounds. Changing the distinguished set changes none of the charts, masks or conclusions. |
| A2 Lemma E, \(W^s\), F, J | Respectively a below-characteristic polynomial fact, its switched set/shift application, a flat-vector estimate and a level-set estimate. No distinguished \(D\) in their hypotheses. |
| (ii).1: \(T\) | Literally the original matrix, with its diagonal, symmetry, off-diagonal magnitudes, and \(T^2=I-J/p\). |
| (ii).2: contraction | Every coordinate compression of this \(T\) is a contraction. |
| (ii).3: second trace | Summing squared entries gives \(|X|(|X|-1)/p\) for every \(X\). This is not equality of the two actual trace values for sets of different sizes. |
| (ii).4: A | Not automatic for every \(X\). It holds for \(X_4\subset Q\) by the one-anchor calculation below. |
| (ii).5: B | \(\mu\le\lambda_0\le\lambda_1\) follows by testing on \(u^\perp\) and subtracting a positive semidefinite matrix. Since \(u\) is an eigenvector, \(\lambda_1=\max(\mu,\rho/r)\). In the only nontrivial case \(1-\lambda_1\ge1/2\), whereas \((1-\mu)/(1+4a)\le2/(1+4a)<1/2\), with the literal \(a=(8/3)p/(p-5)\). |
| (ii).6: C | The quadratic edge inequality is general linear algebra. Here \(m=0\), \(e=\rho/r\), \(\|M_Xu\|^2=\rho^2/p\). At the special primes the bounds follow from \(\rho=-1\). At a general prime the first two numerical bounds are not guaranteed, **not** necessarily both false. The bound on \(m^2\) always holds. |
| (ii).7: D | The prime Chebotarev-Tao support inequality applies to every \(X\) of size at most \((p+1)/2\); equality at either edge would restrict the Fourier support to at most \((p-1)/2\) frequencies. This is ambient but **not field-general**. |
| (ii).8: additive Fourier uniformity | Set-specific. Expand the indicator on \(\mathbb F_p^\times\) in its four quartic characters. At nonzero additive frequency the trivial term has magnitude 1, and the three Gauss terms have magnitude \(r\). The bound \((1+3r)/4\) suffices. ([arxiv.org](https://arxiv.org/pdf/2303.16475)) |
| (ii).9: anchor 0 | Set-specific and exact: \(X_4\subset Q\) and \(\chi(-1)=1\), so \((Tf)(0)=(\sum f)/r\). |

The normalized exhibited vector has \(\|f\|_\infty^2=1/|X_4|\), stronger than the stop rule. No untested statistical resemblance of the model to Paley is needed: it **is** Paley.

## 3. Exactly which barrier follows, and the Katz source check

For a general quartic block, extend a character of \(X_4\) to \(\psi\) on \(\mathbb F_p^\times\); write \(\theta\) for a quartic character and \(\gamma=G/\sqrt p\). Outside the four exceptions \(1,\chi,\theta,\bar\theta\), the eigenvalue is
\[
 \tfrac12(\Re z_1+\Re z_2),\qquad
 z_1=\gamma(\psi)/\gamma(\chi\psi),\qquad
 z_2=\gamma(\theta\psi)/\gamma(\bar\theta\psi).
\]
Indeed, restriction from \(Q\) to \(X_4\) averages two eigenvalues of \(T_Q\); each is the real part of a normalized Jacobi sum. Do not assert the normalized Gauss-angle formula with its nontrivial-character hypotheses at the exceptional characters. The exceptional quartic-block mode is the constant one, whose row sum was computed separately. The paired-angle calculation is already substantially present in the appended `fourier.md`. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

**Original reference checked:** N. M. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Annals of Mathematics Studies 116 (1988), Chapter 9, Theorems 9.5 and 9.6, pp. 160-161. Theorem 9.5 gives Haar equidistribution for distinct multiplicative shifts, a nontrivial additive character, and \(q\to\infty\). Theorem 9.6 bounds a **nontrivial** torus monomial; the numerator of its first normalized error term is the maximum of the total positive and total negative degrees. Inverses of the shifts are excluded. D. Kunisky, arXiv:2303.16475, Theorem 3.9, p. 13, correctly identifies Katz 9.6 and uses the weaker sum of absolute degrees. Kunisky's displayed assertion omits “not all zero”; it is false for the zero exponent vector. R343 applies it only to nonzero vectors. The exceptional set here is inverse-closed. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf))

For a Fourier monomial \(z_1^a z_2^b\), the pulled-back exponents are \((a,-a,b,-b)\), nonzero if \((a,b)\ne(0,0)\). Thus the two ratios tend jointly to Haar measure. Every fixed neighborhood of \((1,1)\) has positive limiting mass; hence the quartic upper edge tends to one along **all** eligible primes. Normalized complex characters are flat; a nonreal character has real and imaginary parts each of squared norm \(|X_4|/2\) before normalization, giving the required real spread bound. The same law gives the quartic fourth moment: for independent uniform angles the expectation of \(((\cos\alpha+\cos\beta)/2)^4\) is \(9/64\). This is a deduction from Katz, not a degree-two Paley localization theorem of Kunisky. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf))

The rate in R343 also checks. For its normalized product of Fejer kernels the constant coefficient is \(m^{-2}\); after multiplication by the cosine average it is \((1-1/m)m^{-2}\). Both polynomials have nonnegative coefficients of sum one. Each nonconstant monomial needed has unnormalized sum bounded by \(4mr+8\). For \(N=p-5\), the weighted-average loss is at most
\[
 1/m+2m^2(4mr+8)/N.
\]
The denominator is positive for the stated asymptotic choice; \(m=\lceil p^{1/8}\rceil\) gives \((9+o(1))p^{-1/8}\). Thus 10 works eventually. This rate is **not** \(O(p^{-1/2})\). ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf))

The logical outcomes are distinct:

* **Unconditional, literal C:** an exact theorem at every prime of the specified polynomial form, with explicit instances and no proved cofinality. These refute a pointwise implication with threshold including an instance, for example the literal bound \(1-\lambda_{\max}>1.1/r\) there.
* **Conditional, literal C:** infinitely many primes \(d^4+1\) would give a cofinal family refuting both a uniform positive gap and the eventual \(1.1/r\) lower bound for the class. Sparsity is no problem; **unproved infinitude** is. Infinitude with just \(|\rho|\le4\) would suffice for the constant-gap obstruction by Katz, but not by that argument for the \(1.1/r\) obstruction. Bounded odd coordinate in \(p=a^2+b^2\) leads to finitely many single-variable quadratic prime-value problems; the two-variable Friedlander-Iwaniec theorem is not a solution to these or to infinitude of \(d^4+1\). ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12336?utm_source=openai))
* **Unconditional, relaxed C:** omit the two numerical requirements on \(e,\|M_Xu\|^2\), retaining C1 and the bound on \(m^2\). Then the model is cofinal, indeed works through every sufficiently large prime, and excludes a uniform gap even for spread vectors. It does not establish failure of L343 for that sequence at the claimed square-root rate. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf))

There is no unconditional “no bridging constraint exists inside literal C” in these deductions. Nor does a theorem about an abstract \(X\) prohibit using the actual defining equation of \(D\) together with a square-root-scale theorem.

## 4. Other proofs and constants

**One anchor.** The constant vector on \(Q\) has \(T_Q\)-eigenvalue \(-1/r\), as computed above; all other eigenvalues are at most one. Extend \(f\) by zero to \(Q\) and split off its mean. For \(s=\sum f\),
\[
 \langle f,Tf\rangle\le\|f\|^2-(1+1/r)|s|^2/|Q|.
\]
The coefficient in units of \(|s|^2/q\) is \(2q(1+1/r)/(q-1)>2\), sharp on \(Q\) itself. For \(-T\) replace \(+\) by \(-\) in \(1+1/r\). This is valid on squares. “Uses only the anchor 0” means no second anchor: the proof also uses the genuine Paley row-sum identity on the whole neighborhood of 0. One specified exterior row of an arbitrary contraction does not by itself give this constant.

**Intervals.** Let \(m=2L-1\). Expanding the prescribed-sign indicator and bounding the distinct squarefree products by Weil gives at least \(p/2^m-(m-1)r-m/2\) possible centers; the endpoint correction removes centers with a zero factor in the character tests. The condition \(2^m m<r\) suffices in the stated range and allows \(L=\frac14\log_2 p-O(\log\log p)\). All frequencies in the chosen run have \(T\)-eigenvalue \(+1\). The modulated Fejer vector \(g\) therefore satisfies \(Tg=g\), with \(\|g\|^2=p(2L^2+1)/(3L)\). Beyond radius \(R\), summing \(p^4/(16L^2 x^4)\) in both tails gives an omitted mass fraction \(\tau\le p^3/(16L^3R^3)\le46/L^3\) for \(R\ge p/9\). For \(h=1_Xg\),
\[
 1-\mathrm{RQ}(h)\le 2\tau/(1-\tau)\le3\tau
\]
for \(L\ge6\). The bound 138 follows. Also \(|h|\le L\) gives the stated \(2.25L/p\) squared-supremum bound relative to \(\|h\|^2\). This is **not** a fixed-flatness witness for the full-list stop rule. The Weil bound used here is stated, for precisely the required prime quadratic case, in Kunisky, Theorem 3.7. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

For \(N=(p-5)/4\), the Fourier mass at \(\pm1\) gives
\[
 e(X)\ge\frac{4}{pN}\left(\frac{\sin(\pi N/p)}{\sin(\pi/p)}\right)^2-1+N/p.
\]
Using \(N/p=1/4-5/(4p)\), \(\sin(\pi N/p)\ge1/\sqrt2-3.93/p\), and \(p/N\ge4\) gives the reported \(8/\pi^2-3/4-10.3/p\) bound for large \(p\), in particular the stated \(0.05\) threshold. Thus the **\(e\) bound of C fails** for \(p>6400\), as does additive Fourier uniformity eventually. R343 does **not** prove Theorem A fails for intervals at every large prime. Its own table reports that A holds at 4001 and 9973 and fails at several other primes. The analytic lower bound on \(e\) is not enough to violate A, whose constant-vector upper bound is about \(5/8\). Nor is failure of C's numerical \(e\) bound failure of its universally valid two-dimensional inequality.

**Planted independent signs.** The decisive random variable is \(Y=\|Bs\|^2/n\), not \(\|B\|\). Directly summing row variances and squared means gives
\[
 \mathbb E Y=\frac{16(n-1)^2}{p^2}+\frac{n-1}{p}(1-16/p)=5/4-O(1/p).
\]
Replacing one edge affects only two row sums. The report's \(500n\) bound on the expected squared change of \(pnY\) gives \(\operatorname{Var}(pnY)\le125n^3\), whereas \(\mathbb E(pnY)-pn=(1+o(1))n^2\). Thus the claimed upper bound \(300/n\) on the probability of contraction holds eventually. This suffices to reject the candidate with high probability; it is not deterministic impossibility of every realization. The resulting norm lower bound is \(\sqrt{5/4}-o_{\mathbb P}(1)\), **not** \(5/4-o_{\mathbb P}(1)\). The rigidity identity for a contractive zero-diagonal block is correct: \(\|(B-I)s\|^2\le2\epsilon n\).

There is a separate reason to expect the *norm itself* near \(5/4\): after conjugating away \(s\), the centered independent off-diagonals have limiting Wigner scale \(1/2\), the positive spike tends to 1, and the diagonal adjustment tends to zero. The outlier formula gives \(1+(1/2)^2/1\). A theorem of this kind, not Efron-Stein, is the appropriate additional input; see Knowles and Yin, *The Isotropic Semicircle Law and Deformation of Wigner Matrices*, Theorem 2.7. I would record the noncontraction proof separately from the spiked-matrix prediction and the five finite readings. ([unige.ch](https://www.unige.ch/~knowles/ILSC.pdf?utm_source=openai#page=1))

**Wronskian.** For even \(n\), the stated balanced choice in \(W^s\) yields \(4r_x(1+r_x)=g_x^2-1\) on positive signed rows and zero otherwise. For odd \(n\), the balanced choice gives \(4r_x^2=g_x^2\) there. The resulting squared quotient bounds before simplification are
\[
 \begin{cases}
 (1-2/n)(1+3/p)+1/p,&n\ \text{even},\\
 (1-1/n)(1+1/p),&n\ \text{odd}.
 \end{cases}
\]
Cauchy-Schwarz on the positive rows initially bounds only a **nonnegative** quotient. For a negative quotient use the opposite orientation of \(W^s\), or dilate the signed set by a nonsquare, before squaring. In particular the headline \(1-2/n+4/p\) is the even-\(n\) estimate; \(D\) has odd size at \(p\equiv1\bmod8\). At \(n\sim p/4\) both are only order-\(1/p\) savings for flat signs. Corollary F as printed is vacuous at that density: its positive error dominates for \(K^3\ge r/28\). S2 is a useful **derived bound**, not a proof that no combination or optimization of the Wronskian inequalities can improve it.

**Masks.** Independent Bernoulli sampling gives the B2 error \(0.12t^3s/(s-t)^2\), uniformly \(O(r^2)\) for \(s\ge0.995r\), decreasing in \(s>t\). On every field,
\[
 |H(h)|=r^3|\operatorname{tr}L_h^3|
 \le r^3\|L_h\|\operatorname{tr}L_h^2
 \le r s^2 .
\]
The exact crossover is \(s/r=1/0.88=25/22\), not exactly 1.136. Above \(1.14r\) the comparison is correct. At \(1.05r\), \(0.88(1.05)^3>1\), so the cubic upper bound by itself permits a unit eigenvalue with a dispersed compensating spectrum. This is a limitation of a **scalar trace test**, not construction of a Paley mask with that eigenvalue. At density scale even the better \(rs^2\) bound gives no edge gap. The mask \(h=|f|^2/\|f\|_\infty^2\) produces a sign-vector test with quotient \(\mathrm{RQ}(f)s/|\operatorname{supp}f|\); the loss is real, and the identity only concerns that test vector.

## 5. L343 and the proposed acceptance test

Put \(b_p=r(1-\lambda_{\max}(M_p))\). Here is what the stated inputs actually give:

| Input | Consequence for \(b_p\) |
|---|---|
| \(\|M\|\le1\); Theorem D | \(b_p\ge0\), respectively \(b_p>0\) at each prime. Neither conclusion gives divergence. |
| Theorem A and the one-anchor improvement | A lower bound proportional to \(|\sum f|^2/r\) for the scaled deficit of a unit top vector; useless for a balanced vector. |
| Theorem B | Divergence of the scaled centered gap is equivalent to divergence for the full edge, within a bounded multiplicative factor. No centered rate is supplied. |
| Theorem C | Without an upper bound on \(\mu\) away from the problematic range it supplies no positive asymptotic lower bound on \(b_p\). Its conjectural last sentence would imply much more. |
| R341 indicators, B2, Corollary F, S2 | Fixed-\(K\) indicator or flat gaps, and a B2 gap for every amplitude concentrated on at most \(1.03r\) points (also for a small neighborhood of that class). These give scaled gaps tending to infinity on their respective fixed-gap classes, not for the maximum on \(D\). S2's density-scale flat saving gives only an order-\(1/r\) lower bound **after scaling**. |
| R325 square control | \(1_{\mathbb F_r\setminus\{0,1\}}\) gives \(b_q\le3\). This is an upper bound, not the assertion \(b_q=3\). |

“No rate” should mean **no rate relevant to L343**. For instance strictness and integrality alone give an effective but useless bound: for \(k=|D|\), \(\det(pI-S_D^2)\) is a positive integer and each of its eigenvalue factors is at most \(p\). Thus \(1-\lambda_{\max}(M_p)\ge1/(2p^k)\). This illustrates why qualitative nonvanishing and useful conditioning are different obligations.

L343 is not literally filter 13's restatement of \(U(c)\): a gap \(p^{-1/4}\) would pass L343 without giving \(U(c)\). By R325 D1 it **is** a weakened quantitative Chebotarev problem, \(r\,\sigma_{\min}(\Phi_p)^2\to\infty\) for the same Fourier minor. Naming that rate adds no way of proving it. Nor is it decidable by checking primes up to any fixed cutoff. Nothing supplied identifies a one-round proof or refutation. Its failure **along an infinite full-list quartic family** is conditional, unlike its failure on squares.

The finite control proposal should be used asymmetrically. A failure can identify a hypothesis violated by a control. Passing a finite set of controls cannot disqualify an eventual inequality or establish an implication between hypotheses. A proof can combine one field-general \(D\)-specific fact and a separate prime-specific ambient fact; no single premise need fail every control. In Section 7.2 a cross-term bound with \(\kappa<1\) is **sufficient**, not necessary for every bridge. Also, after deleting the \(Kr\) largest entries of a unit vector the tail has an *absolute* squared-sup bound of order \(1/(Kr)\), not automatically that bound times its own squared norm.

Finally B2's open (6) is stated for \(A\subset D\). It is inherited by the model only if proved in ambient form. Lemma H, with the floor and sign conventions corrected as in the A2 audit, is ambient. Either could be meaningful progress on a restricted-support problem; neither **alone** bridges to \(D\). This is a reason not to assign either as an unrestricted-edge milestone, not a proof that they can never enter a proof of \(U(c)\).

## 6. Square controls and filters 1-13

The one-anchor improvement, convolution diagonalization, additive and multiplicative Fourier bounds, mask trace comparison and contraction rigidity survive on squares. The Wronskian nonvanishing and Redei rank arguments do not: the degrees exceed the characteristic. The subfield gives the wrong signs for B2 and a quotient tending to one for F; it need not violate the particular weakened inequality S2. Katz's joint equidistribution is field-general. An interval in the prime cyclic additive group is not a square-field construction; subfield concentration already supplies a different square obstruction. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf))

“Theorem 1 holds verbatim” at squares is false. Neither uniqueness of the prime norm representation nor prime Fourier-minor strictness carries over verbatim. In fact for \(r\equiv3\bmod4\), \(H^\times=\mathbb F_r^\times\subset X_4\). For sufficiently large such \(r\) choose \(a\in X_4\setminus H\). Then \(1_H-1_{aH}\) is supported on \(X_4\), and R325 (1.1) and square dilation give
\[
 T(1_H-1_{aH})=1_H-1_{aH}.
\]
Thus the square quartic compression can have edge **exactly one**. Subtracting the lines cancels both the value at zero and the constant tails; the single vector \(1_H-1/r\) by itself is not supported on a small set. Nor should one call it a vector with small *exact* Fourier support after truncating it to \(D\). Similarly the interval construction has short Fourier support for \(g\), not necessarily for \(1_Xg\).

| R332 filter | Finding |
|---|---|
| 1. Square control | Necessary for a positive result on \(U(c)\); the subfield refutes L343 there. A countermodel argument need not itself fail on squares. |
| 2. Fixed-complexity certificates | No theta certificate is constructed. A single quartic character can witness failure of a proposed gap without overcoming this filter. |
| 3. Unrestricted set gap | The intervals prove a related obstruction for the actual additive Paley operator at density scale. They do not refute a bound on \(D\); the original filter concerned a different frequency operator. |
| 4. Full-matrix moments | Neither a fourth moment nor the density-scale mask third moment controls one outlier. R325's growing-degree obstruction remains. |
| 5. Stepanov with exceptions | S2 uses the switched Wronskian result, not a repair of the barred linear ansatz. No density-scale optimality conclusion follows. |
| 6. Clique shape to theta | No lift of an indicator or clique estimate to theta has been justified. |
| 7. Ambient and coding shortcuts | None used to prove an edge gain. |
| 8. Endpoint measurements | Not used. The constant-vector and character measurements here are not a substitute for a general vector bound. |
| 9. Single-device repairs | None proposed. |
| 10. Per-sum Jacobi repulsion | The quartic model uses joint equidistribution to **find** nearly aligned angles, not to assert repulsion. |
| 11. Critical-branch incidence floors | Not used or changed. |
| 12. Completion formula | Not used or changed. |
| 13. Restatements | The exact quartic eigenpair and interval example are not restatements. The projector description is a reformulation after correcting \(\delta_1\). L343 is weaker than \(U(c)\), but as an assignment without a new estimate it repeats the conditioning problem at a weaker rate. |

## 7. Numerical audit: what I could and could not check

I inspected both appended scripts. I did not execute them, verify repository hashes or runtimes, or see a saved stdout file. The following separates the independent checks from the reported runs.

* `full` computes \(S_Xf\), all row sums and the contractions \(\sum S_{ij}^2,\sum(S^2)_{ij}S_{ij},\sum(S^2)_{ij}^2\) with integer arrays. These are the stated traces. `big` does verify every row of the quartic eigen-equation in integer chunks, but uses float32 matrix-vector products inside Lanczos. It does not certify extreme eigenvalues. The exact derivation above replays the eigenpair and row sum at 257, and gives \(35,-1\) at 1297 and \(255,-1\) at 65537 without replaying the matrix runs.
* `jacobi` computes \(c,\rho\) by integer character enumeration; its nonnegative \(b\) in \(c^2+2b^2=p\) is obtained by searching representations, not by independently computing the signed imaginary part of the octic sum. `fermat` screens \(d^4+1\) and substitutes \(d^2-1\) in two integer identities; it does not test large eigenvectors. I did not replay the counts 295 or 204. The latter includes \(d=2\), outside the 1.1 assertion.
* `circ 13 1000000` uses trial-division primality, an exact inverse-symmetric kernel and an exact row-sum check; the FFT spectrum, minima, medians and fourth moments are binary64. This tests the correct spectrum, with **5 omitted**. I did not replay the count of 26,195 in the top band or its minimum 0.99941. The defensible wording is “reported over all eligible primes in that band,” not “independently verified.” A band median near \(17/p\) for the gap is not a uniform rate.
* `landau` searches odd coordinate \(1,3,5,7,9\), checks the actual signed row sum, and starts at \(p\ge13\). It does not prove infinitude. `chartest` rounds inverse FFT autocorrelations to integers and tests their value at zero and total sum. Those are useful checks, not a rigorous componentwise error bound or an exact integer autocorrelation algorithm. Neither mode tests a square field.
* `interval` computes the claimed matrices, longest run, truncated quotient and least eigenvalue in the A test. `planted` draws independent entries in the upper triangle before reflection and prints the squared norm on the planted unit vector separately from its eigenvalues. `qsharp` tests both rank-one inequalities. I did not replay the nine interval results, five seed results or small numerical eigenvalue residuals. The printed interval table itself rules out reading “fails A” as a description of every tested interval.
* `s2check` fixes one sign to quotient by global negation. The loop count at 13 agrees exactly with \(\frac12\sum_{n=4}^{12}\binom{13}{n}2^n=791752\). The three random loops total 44,000. They check the positive-row integer inequalities, not a search over general amplitudes. I did not replay the reported 2,743 equalities or zero-violation counts.

## 8. Effect on the record and route judgment

| Record term | Recommended entry |
|---|---|
| `removed` | The independent planted block as a **high-probability contractive model**. No edge or theta obligation removed. |
| `weakened` | Weaken the worker's campaign-wide impossibility claim to the relaxed-list asymptotic barrier and the literal-list pointwise/conditional barrier. No weakening of the remaining \(U(c)\) obligation. |
| `new_obstruction` | A genuine Paley block, of the right density and with a spread real vector, has the exact quartic eigenpair. Record also the every-large-prime interval obstruction for arbitrary sets at that density. |
| `reformulated` | L343 is a weaker rate test for the existing Fourier minor; the multiplicative projector description is valid with its endpoint correction. |
| `evidence_only` | Reported finite FFT and Lanczos extrema, \(17/p\) typical gap, finite fourth moments of \(D\), and the five planted norms. |
| `unchanged` | B3 \(U(c)\), both outstanding parts of the dispersion route, (G), and the status of the genuine \(a=2\) edge. Line N's stated height-one result does not change these. |

**Is there a known prime-specific fact about \(D\) that fails for both controls? Yes, if “fact” is read literally.** Here is a quantitative example derived directly from the appended B2 (1). For every \(A\subset Q\) of size \(v\ge t\), at all sufficiently large eligible primes,
\[
 \#\{(x,y)\in A^2:x\ne y,\ y/x\notin D\}
 \ \ge\ 0.06\,v(v-1).
\]
Indeed \(y/x\in Q\), and for distinct \(x,y\) membership in \(D\) is exactly \(\chi(x-y)=1\), since \(\chi(x)=1\). This is a statement about the *actual* set \(D\) as a set of ratios. With \(D\) replaced by \(X_4\), take \(A\subset X_4\): all ratios are in \(X_4\). At squares take \(A=\mathbb F_r^\times\): every off-diagonal ratio is in the actual \(D\). The statistic separates both controls without conjoining two unrelated assertions. Its limitation is equally precise: it is a density bound for ratios of an **indicator with itself**, inherited from square-root-scale tests. It does not bound a signed quadratic form at the edge. There is no supplied prime-specific, \(D\)-specific estimate that makes that last passage for diffuse vectors.

**Next-round decision: pause the unrestricted-edge campaign.** My single reopening question would be: **Can the ratio-deficit bound above be turned into a quantitative loss for a specified growing family of signed multiplicative Fourier packets on \(D\), including at least one family not already covered by B2 or the single-character test?** Before allocating a proof round I would require the packet family, the inequality and the comparison with the existing bounds in writing. This question uses a statistic known to distinguish both controls and asks for an intermediate result, not the whole Fourier-minor bound under a different name. Line N's height-one disagreement count and the failed extra-column upgrade make the restriction to a specified family important: counts of disagreements do not bound their weighted energy for arbitrary amplitudes. Without such a proposal, I would not assign L343, another generic small-support bound, or a repetition of the rank upgrade.

## Judgment

The strongest result of line S is the exact character eigenvector in the genuine quartic Paley block. Its sign, normalization, row sum and spread all check, and Katz supplies the separate unconditional all-prime limit. The strongest correction is logical: **the all-prime theorem and the full-list theorem are not the same theorem**. The former lacks two numerical premises; the latter lacks a proved unbounded sequence of primes. Moreover, the actual \(D\) has recorded multiplicative Fourier information that the quartic block violates decisively. I would accept line S as a `new_obstruction` with those scopes, retain the quartic block as a control, and leave \(U(c)\) unchanged.

Sources
-  (https://arxiv.org/pdf/2303.16475)
-  (https://web.math.princeton.edu/~nmk/Katz-GKM.pdf)
- On prime values of binary quadratic forms with a thin variable (https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12336?utm_source=openai)
- The Isotropic Semicircle Law and Deformation of Wigner Matrices (https://www.unige.ch/~knowles/ILSC.pdf?utm_source=openai#page=1)
