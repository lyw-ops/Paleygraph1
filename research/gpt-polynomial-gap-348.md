# R348: a polynomial-rate uncertainty bound for the Jacobi hole (PG-A) and for the Paley compression to D_+ (PG-T); both unresolved, with a determinant barrier for PG-A

Worker: GPT Astra 6.3 (gpt-6.3-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator (brain generation 11) through .paley-local/openai_research.py on 2026-12-12; prompt SHA-256 and inlined files in coordination/round-348-inflight.json. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-348-gpt-polynomial-gap-raw-output.md. The source list at its end is produced by the API from page fragments; the report ends with the section `## Verdict`. Brief: coordination/missions/round-348/gpt-polynomial-gap-348.brief.md.

---

# R348: Polynomial-rate uncertainty for the Jacobi hole and the Paley compression

## 1. Verdict in brief

- **PG-A: not proved or refuted. Outcome (B), a scoped determinant-method barrier.**
- [P] Even the *exact* normalized Gram determinant at the requested width is at most \(\exp(-(1/(2\pi^2)+o(1))p^{3/5})\). Thus a determinant lower bound followed by the usual trace/AM-GM extraction of the smallest eigenvalue cannot reach even the requested subexponential improvement.
- [P] The barrier holds for every hole of the prescribed cardinality on the genuine mask, not just the Jacobi hole. It does not bar determinant ratios or estimates of inverse matrices.
- [P] PG-A holds qualitatively, with an explicit but very weak rate, on primes with \((p-1)/2\) twice a prime, for all sufficiently large such primes.
- **PG-T: polynomial rate unresolved at primes and at squares.**
- [P] At primes I obtain an unconditional lower bound \(\exp(-(\tfrac12+o(1))\sqrt p\log p)\) for the gap.
- [P] At sufficiently large prime squares I prove strictness, an exponential lower bound, and the upper bound \((3/4+o(1))/\sqrt q\). The latter improves the elementary subfield test \(3/\sqrt q\).
- [P] More generally, strictness and explicit vanishing lower bounds hold over every sufficiently large odd prime power of order \(1\bmod4\). No polynomial rate or sharp square constant is established.

## 2. Known bounds and literature

### 2.1 Normalizations and the two different Fourier matrices

[P] Throughout, \(q\) denotes a prime power congruent to \(1\bmod4\), \(r=\sqrt q\), \(n=(q-1)/2\), \(d=n/2\). I use the notation of `research/fourier.md`. In particular, \(F\) is the unnormalized Fourier matrix of the cyclic group \(Q\) of order \(n\).

For an arbitrary set \(E\subseteq\widehat Q\), write
\[
 e=|E|,\qquad A_E=d^{-1}F_{E,D_-}F_{E,D_-}^*.
\]
For \(E=E_t\) this is the matrix in the question. The elementary bounds are
\[
 0\preceq A_E\preceq 2I,\qquad
 \operatorname{tr}A_E=e,\qquad
 0\le\lambda_{\min}(A_E)\le1.
 \tag{1}
\]
If \(e>d\), its least eigenvalue is zero.

[C] `research/claude-independent-audit-route-selection-347.md`, Section 4.2, Proposition G, gives, with \(P_E\) the orthogonal character projection,
\[
 \inf_{\substack{\|g\|_2=1\\P_Eg=g}}\|1_{D_-}g\|_2^2
 =\tfrac12\lambda_{\min}(A_E)
 =1-\|P_E1_S\|^2.
 \tag{2}
\]

[P] In contrast, let \(U\) denote the **unitary additive** Fourier matrix of \(\mathbb F_p\). At primes, with \(N\) the nonsquares, the relevant minor for PG-T is
\[
 \Phi=U_{N\cup\{0\},D_+}.
\]
This is a rectangular submatrix of the matrix of order \(p\), not of order \(n\).

[C] By `research/claude-a2-spectral-edge-325.md`, Section 5, Theorem D and Proposition D1,
\[
 0<\sigma_{\min}(\Phi)^2
 \le \Delta_p:=1-\lambda_{\max}(T_{D_+})
 \le 2\sigma_{\min}(\Phi)^2.
 \tag{3}
\]
The strict inequality is prime-specific. The elementary compression bound over all fields is \(\Delta_q\ge0\), and \(\Delta_q\le1\) for nonempty \(D_+\), since the compression has trace zero.

[P] The distinction matters. Chebotarev's nonvanishing theorem for prime Fourier minors applies to (3), not to (2). In particular, a proof of qualitative full rank of \(F_{E_t,D_-}\) at every prime is not supplied by Theorem D.

### 2.2 Coherence and the R347 determinant

[C] `research/gpt-route-selection-347.md`, Lemma 6, gives
\[
 (A_E)_{ij}=\frac{-1-rk(i-j)}{n}\quad(i\ne j).
\]
Consequently
\[
 \lambda_{\min}(A_E)\ge
 1-\frac{(e-1)(r+1)}n
 =1-\frac{2(e-1)}{r-1}.
 \tag{4}
\]
This holds over every field. It gives a positive bound for \(e<(r+1)/2\), with a constant bound when a fixed proportion below this threshold.

[C] Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286, Theorem 1.1, for one fixed nontrivial character and the other varying over the nonexceptional characters, gives the individual-interval discrepancy used in R347, Section 5.4. Thus at \(t=q^{-1/5}\),
\[
 e=1+\frac{2(n-1)}{\pi}\arcsin(t)+O(q^{3/4})
   =(\pi^{-1}+o(1))q^{4/5}.
 \tag{5}
\]
The result is field-general. ([arxiv.org](https://arxiv.org/abs/1809.04286?utm_source=openai))

[P] At this width the subtracted term in (4) is \((2/\pi+o(1))q^{3/10}\). Coherence therefore does not even prove injectivity at the requested scale.

[C] R347, Lemmas 1 and 2, gives, at primes,
\[
 b_0=0,\qquad b_j^2=1-k(j)^2\quad(j\ne0),\qquad
 \prod_{j\ne0}b_j\ge p^{-(n-1)/2}.
 \tag{6}
\]
The integer cross-block has rank \(n-1\) modulo \(p\), and its complex kernel is precisely the constant direction.

[P] There is a useful distinction concerning minors. The unnormalized cross-block \(C\) has all its cofactors nonzero and equal in absolute value: both nullspaces are generated by the all-ones vector, so \(\operatorname{adj}(C)\) is a nonzero constant multiple of \(J\). This improves the product in (6) by a factor \(n\).

It does **not** give nonvanishing of smaller prescribed minors of \(C\), and it gives no nonvanishing statement at all about \(F_{E,D_-}\). The latter is not a minor of \(C\). Fourier diagonalization changes the spatial coordinate restriction.

[P] More generally (6) gives
\[
 |\{j\ne0:b_j\le u\}|
 \le\frac{(n-1)\log p}{2\log(1/u)}.
 \tag{7}
\]
At \(u=p^{-1/5}\) this is \((5/2)(n-1)\), worse than the trivial bound. At \(u=p^{-\lceil r\rceil}\) it is about \(r/4\), the R347 first step.

### 2.3 The previously recorded exponential estimates

[C] `research/gpt-hoffman-strictness-200.md`, (5), for \(p>157^2\), gives
\[
 H_p-\theta_+(p)
 \ge
 \frac{n}{m+L}\left(1-\frac{158}{\sqrt p+1}\right)
 p^{-(D-1)/2},
 \qquad D=\varphi(n)/2,
 \tag{8}
\]
where \(m=n/2\) and \(L\) is the absolute minimum eigenvalue in that report's adjacency normalization. The \(b_j\) of R200 are not the cross-block \(b_j\) in the present question.

[C] R347, Corollary 8, gives
\[
 \theta_+(p)\le
 \left(1-\frac{p^{-2\lceil\sqrt p\rceil}}{12}\right)
 (\sqrt p-1)
 \tag{9}
\]
for sufficiently large primes.

[P] Neither (8) nor (9) is directly a lower bound for \(\lambda_{\min}(A_{p^{-1/5}})\) or for \(\Delta_p\). They are theta bounds. A separate argument transferring spectral information to \(\Delta_p\) is needed. I give one in Section 4.

### 2.4 Literature search

[C] Tao, *An uncertainty principle for cyclic groups of prime order*, Math. Res. Lett. **12** (2005), 121-127, Theorem 1.1, arXiv:math/0308286: for a nonzero function on \(\mathbb Z/p\mathbb Z\),
\[
 |\operatorname{supp}f|+|\operatorname{supp}\widehat f|\ge p+1.
\]
The paper includes the requisite prime-order nonvanishing-minor argument. This is an exact support theorem, not a conditioning estimate. ([arxiv.org](https://arxiv.org/abs/math/0308286?utm_source=openai))

[C] Meshulam, *An uncertainty inequality for finite abelian groups*, European J. Combin. **27** (2006), 63-67, arXiv:math/0312407, gives a divisor-dependent replacement for general finite abelian groups. It is again an exact support inequality. It does not give a density-scale least singular value for the prescribed composite-order minor here. ([arxiv.org](https://arxiv.org/abs/math/0312407?utm_source=openai))

[C] The literature on nonsingularity at composite orders distinguishes general minors, principal minors and classes of special minors. For example, *Chebotarev's theorem for cyclic groups of order \(pq\) and an uncertainty principle*, Bull. London Math. Soc., DOI 10.1112/blms.70192, treats particular composite-order nonvanishing problems. The special principal-minor conclusions do not make the rectangular restriction in PG-A a full-spark problem. ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.70192?utm_source=openai))

[C] Barnett, *How exponentially ill-conditioned are contiguous submatrices of the Fourier matrix?*, SIAM Rev. **64** (2022), arXiv:2004.09643, establishes exponential ill-conditioning of cyclically contiguous Fourier submatrices. Shah and Urschel, *On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices*, arXiv:2604.15135v3, Corollaries 1.2-1.3, give sharp exponential-rate results for square contiguous submatrices and bounds when one of the index sets is contiguous. In the latter paper, the upper exponential rate over the contiguous-column class is \(2G/\pi\), with \(G\) Catalan's constant. These results concern a different geometry from PG-A and PG-T. ([arxiv.org](https://arxiv.org/abs/2004.09643?utm_source=openai))

[C] Marcus, Spielman and Srivastava, *Interlacing Families III: Sharper Restricted Invertibility Estimates*, arXiv:1712.07766, Theorem 1.1, supplies, for a matrix \(B\) with \(m\) columns and \(k\) at most its stable rank, the existence of a \(k\)-column restriction with squared least singular value at least
\[
 \left(1-\sqrt{k/\operatorname{srank}(B)}\right)^2
 \frac{\|B\|_F^2}{m}.
\]
The quantifier is existence of a good restriction, not a bound for a prescribed restriction. The subsequent Schatten-4 refinement does not change this distinction. ([arxiv.org](https://arxiv.org/pdf/1712.07766))

[P] For example, selecting rows from the Fourier restriction to \(D_-\) is a restricted-invertibility problem with many good choices. This does not certify the particular choice given by the small singular values of the cross-block.

[C] The finite-characteristic Chebotarev literature, for example *Real and finite field versions of Chebotarev's theorem*, arXiv:2506.02947, treats nonvanishing after changing the coefficient field. Such a statement must be supplemented by an Archimedean estimate to give the requested rate. ([arxiv.org](https://arxiv.org/abs/2506.02947?utm_source=openai))

[C] Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Conjecture 1.9 and Section 7, is the relevant spectral-edge reference identified by R325. The degree-two localization edge is not supplied by its degree-one theorem. ([arxiv.org](https://arxiv.org/abs/2303.16475?utm_source=openai))

[N: search finding] I found no theorem proving PG-A, PG-T, or a sufficiently strong quantitative uncertainty theorem for either prescribed pair. In particular, I did not find a polynomial lower bound covering these minors as a special case. This is not a claim of exhaustive bibliographic coverage.

### 2.5 What elementary cyclotomic norms actually give

[P] Let \(M\) be an unnormalized \(h\times h\) Fourier minor of order \(v\), and suppose \(\det M\ne0\). Put \(D_v=\varphi(v)\). Every Galois conjugate of \(\det M\) has absolute value at most \(h^{h/2}\), by Hadamard. Since the norm is a nonzero integer,
\[
 |\det M|\ge h^{-h(D_v-1)/2}.
 \tag{10}
\]
Every singular value is at most \(\sqrt v\), so
\[
 \sigma_{\min}(v^{-1/2}M)
 \ge v^{-h/2}h^{-h(D_v-1)/2}.
 \tag{11}
\]

[P] For a prime \(v=p\), the elementary Vandermonde divisibility in the Chebotarev proof improves the numerator in (10) to \(p^{h(h-1)/2}\). Indeed, writing the rows as variables evaluated at distinct \(p\)-th roots, the alternant is divisible by their Vandermonde product over the integer polynomial ring. Each difference of two distinct \(p\)-th roots has norm \(p\). The remaining nonzero algebraic integer has norm at least one in absolute value. Hence
\[
 |\det M|\ge
 p^{h(h-1)/2}h^{-h(p-2)/2}.
 \tag{12}
\]
The normalization and extraction loss of (11) still applies.

[P] At \(h\asymp p\) these are very weak guarantees. They demonstrate why proving nonvanishing and then appealing to a cyclotomic norm is not a quantitative uncertainty theorem at the requested strength.

[P] The Gram matrix admits a better version. Since \(D_-\) is inversion-invariant, all entries of \(dA_E\) are real cyclotomic integers. For \(n>2\), let \(D=\varphi(n)/2\). If \(A_E\) is nonsingular, every conjugate Gram is \(A_{aE}\) for a unit \(a\bmod n\), and has determinant at most one by its diagonal. Thus
\[
 \det A_E\ge d^{-eD}.
\]
The other \(e-1\) eigenvalues have product at most \((e/(e-1))^{e-1}\le \exp(1)\). Consequently
\[
 \boxed{\lambda_{\min}(A_E)\ge \exp(-1)d^{-eD}}
 \qquad\text{if }A_E\text{ is nonsingular}.
 \tag{13}
\]
For \(e=1\) the conclusion is immediate.

[P] This is conditional on nonsingularity, and at the proposed cardinality the guaranteed exponent can be of order \(p^{9/5}\log p\). Section 3 proves a stronger obstruction: the difficulty with the direct determinant method persists even if the cyclotomic norm loss is eliminated entirely.

## 3. PG-A: a determinant barrier at the actual cardinality

### 3.1 A uniform second spectral moment

**Theorem 1 [P, using the classical Weil bound].** For every \(q\equiv1\bmod4\) and every \(E\subseteq\widehat Q\),
\[
 V_E:=\operatorname{tr}(A_E-I)^2
   =\frac{e^2}{n}+O\left(\frac{e}{r}+\frac{e^2}{q^{3/2}}\right).
 \tag{14}
\]
The implied constant is absolute. In particular, for \(e=(\pi^{-1}+o(1))q^{4/5}\),
\[
 V_E=(2/\pi^2+o(1))q^{3/5}.
 \tag{15}
\]

**Proof.** [P] Write
\[
 c(j)=\sum_{x\in D_-}j(x).
\]
Then \(c(0)=d\), and the entries of \(A_E\) are \(c(i-j)/d\). Orthogonality on \(Q\) gives the exact identity
\[
 \sum_{i,j\in E}|c(i-j)|^2
 =\sum_{u\in Q}|D_-\cap uD_-|\left|\sum_{j\in E}j(u)\right|^2.
 \tag{16}
\]
In detail, expand the squared character sum on the left in two spatial variables \(x,y\in D_-\), and group by \(u=x/y\).

I claim that, uniformly for \(u\ne1\) in \(Q\),
\[
 |D_-\cap uD_-|=\frac n4+O(r).
 \tag{17}
\]
For \(x\in Q\) the defining conditions, apart from at most two exceptional coordinates, are \(s(x)=s(x/u)=-1\). Hence the count is
\[
 \frac14\sum_{x\in Q}(1-s(x))(1-s(x/u))+O(1).
\]
The linear sums are each \(-1\). For the quadratic term,
\[
 \sum_{x\in Q}s(x)s(x/u)
 =\frac12\sum_{x\ne0}(1+\chi(x))
     \chi((1-x)(1-x/u)).
\]
The quadratic polynomial has distinct roots and square leading coefficient since \(u\in Q\); the complete quadratic sum is \(-1\). The cubic term is a quadratic-character sum of a squarefree cubic.

[C] The multiplicative-character Weil bound, in the form of Lidl and Niederreiter, *Finite Fields*, Theorem 5.41, bounds this cubic sum by \(2r\): the character has order two, and the polynomial has three distinct roots and is not a constant times a square. This is also the form cited in `research/claude-scale-barrier-343.md`, Section 3.

[P] This proves (17). More explicitly, one may take an error \(r/4+3\), which suffices below.

Set \(Z_E(u)=\sum_{j\in E}j(u)\). Then \(|Z_E(1)|^2=e^2\) and
\(\sum_Q|Z_E(u)|^2=ne\). Equation (16) now gives
\[
 \begin{aligned}
 \operatorname{tr}A_E^2
 &=d^{-2}\left(de^2+\frac n4(ne-e^2)
           +O(rne)\right)\\
 &=e+\frac{e^2}{n}+O(e/r).
 \end{aligned}
\]
Subtract \(e=\operatorname{tr}A_E\) to obtain (14), in fact with just the first error term. Substitution of (5) proves (15). \(\square\)

[P] The formula is **uniform in the placement of the hole**. In particular, knowing this moment to leading order at the actual Jacobi hole does not separate it from any adversarial hole of the same cardinality.

[P] A direct positive consequence is a bound on the number of possible bad directions:
\[
 \#\{i:\lambda_i(A_E)\le a\}
 \le \frac{V_E}{(1-a)^2},\qquad 0\le a<1.
 \tag{18}
\]
Thus at the requested width, all but \(O(p^{3/5})\) eigenvalues are bounded below by \(1/2\). More generally the empirical spectral distribution converges to a point mass at 1, in the explicit mean-square sense \(V_E/e=O(p^{-1/5})\).

[P] This is substantially weaker than a least-eigenvalue estimate. It allows a single zero eigenvalue, as it must at squares.

### 3.2 Barrier even with the exact determinant

**Theorem 2 [P].** For every field and every nonempty \(E\),
\[
 \boxed{\det A_E\le \exp(-V_E/4).}
 \tag{19}
\]
Consequently at \(t=q^{-1/5}\),
\[
 \boxed{\det A_t\le
 \exp\left(-\left(\frac1{2\pi^2}+o(1)\right)q^{3/5}\right).}
 \tag{20}
\]

**Proof.** [P] For \(0<x\le2\),
\[
 \log x\le x-1-\frac14(x-1)^2.
 \tag{21}
\]
Indeed the derivative of the difference between the right-hand side and the left-hand side is
\[
 1-\frac{x-1}{2}-\frac1x
 =-\frac{(x-1)(x-2)}{2x},
\]
so the difference is minimized at \(x=1\) on this interval, where it is zero.

If \(A_E\) is singular, (19) holds immediately. Otherwise all eigenvalues lie in \((0,2]\) by (1). Apply (21) to the eigenvalues and sum. The linear contribution vanishes by \(\operatorname{tr}A_E=e\). This proves (19), and (15) proves (20). \(\square\)

[P] One may improve the constant \(1/4\) in (19) to \(1-\log2\), but this does not affect the exponent or the barrier.

**Corollary 3 [P]: precise method class excluded.** Consider methods with the following two steps:

1. Obtain an arbitrary valid lower bound \(L_E\) for \(\det A_E\), by integrality, Galois norms, estimates of minors, Cauchy-Binet, or even exact evaluation.
2. Infer a least-eigenvalue lower bound by dividing \(L_E\) by an upper bound for the product of the other eigenvalues obtained solely from their number and the total trace, or from the ambient contraction \(A_E\preceq2I\).

No such method can establish
\[
 \lambda_{\min}(A_{p^{-1/5}})
 \ge \exp(-p^{1/2-\delta})
 \tag{22}
\]
for any fixed \(\delta>0\), let alone PG-A.

**Proof.** [P] Even the best possible \(L_E\) in step 1 is at most the right-hand side of (20). The trace/AM-GM bound in step 2 is
\[
 \prod_{i=2}^e\lambda_i\le
 \left(\frac e{e-1}\right)^{e-1},
\]
which is at least 1. The contraction bound is still larger. Thus the numerical lower bound returned by such a procedure is at most the right-hand side of (20). Since \(3/5>1/2-\delta\), this is strictly smaller than the desired lower bound for sufficiently large \(p\). \(\square\)

[P] The obstruction is not merely the large degree of the cyclotomic field. Even if the exact determinant could be computed at unit cost, the determinant itself is already too small. There are enough small ordinary deviations of eigenvalues from 1 to consume the entire determinant budget.

[P] **Scope.** Corollary 3 does not rule out:

- determinant ratios, complementary minors or individual cofactors with relative rather than absolute estimates;
- a sufficiently precise upper estimate of the product of the *other* eigenvalues;
- determinant estimates after a specifically justified preconditioner;
- arithmetic constraints directly controlling a single approximate kernel direction;
- estimates of negative moments.

It is a barrier for the stated direct extraction class, not for all uses of integrality or determinants.

### 3.3 A stronger limitation of the ordinary moment information

**Proposition 4 [P].** The data
\[
 A\succeq0,\quad A\preceq2I,\quad
 A_{ii}=1,\quad |A_{ij}|\le (r+1)/n,\quad
 \operatorname{tr}(A-I)^2=(2/\pi^2+o(1))q^{3/5}
 \tag{23}
\]
at \(e=(\pi^{-1}+o(1))q^{4/5}\) are consistent with a zero eigenvalue. They are also consistent with a least eigenvalue arbitrarily close to zero but positive.

**Proof.** [P] The square controls furnish the first assertion: take the genuine Gram at \(q=r^2\). The diagonal, contraction and off-diagonal estimates are (1) and (4), the moment is Theorem 1, and the subfield vector gives a zero eigenvalue by R347, Proposition 3.

For any \(0<\epsilon<1\) replace that Gram by
\[
 A'=(1-\epsilon)A+\epsilon I.
\]
It is still a positive contraction in the normalization (1), has unit diagonal, satisfies the same coherence upper bound, and its least eigenvalue is \(\epsilon\). Its centered second moment is \((1-\epsilon)^2V_E\). Taking \(\epsilon=o(1)\) proves the second assertion. \(\square\)

[P] The second model is an abstract Gram, not a claim that the modified matrix is realized by a prime Paley field. Thus the proposition excludes deductions from the numerical properties (23) alone.

[P] For higher moments the exact necessary bound from the usual even-trace method would be
\[
 \operatorname{tr}(I-A_E)^{2h}<(1-p^{-K})^{2h}
 \tag{24}
\]
to get the two-sided estimate by that route. The power-mean lower bound is
\[
 \operatorname{tr}(I-A_E)^{2h}\ge
 e\left(\frac{V_E}e\right)^h.
 \tag{25}
\]
At the target cardinality, its order for fixed \(h\) is \(p^{(4-h)/5}\). It excludes \(h=1,2,3\), but **does not exclude \(h\ge4\)**.

[P] At every square the left side of (24) is at least 1, for every \(h\), because of the exact kernel. Therefore a proof of (24) by an inequality also yielding a strict upper bound below 1 at squares is impossible. No claim is made against general high-moment methods with genuinely prime-specific cancellation. R325's counting barrier for a fixed gain on \(T_{D_+}\) is not by itself a proof of a corresponding general impossibility for polynomial PG-T.

### 3.4 A qualitative positive result for some composite orders

**Theorem 5 [P, using Chebotarev].** Suppose \(p=4\ell+1\) is prime and \(\ell\) is an odd prime. For every sufficiently large such \(p\), every hole \(E\subseteq\widehat Q\) of size \(e=o(p)\) has
\[
 \lambda_{\min}(A_E)>0.
 \tag{26}
\]
More explicitly the assertion holds whenever
\[
 e\le \#\{\{x,-x\}\subseteq D_-\}.
 \tag{27}
\]
With \(e\le(\frac18-o(1))p\) interpreted with sufficient room for the \(O(\sqrt p)\) error in the count below, one gets the explicit lower bound
\[
 \lambda_{\min}(A_E)\ge
 \exp(-1)d^{-e(\ell-1)/2}.
 \tag{28}
\]

**Proof.** [P] Here \(n=2\ell\), so the Chinese remainder decomposition gives
\[
 Q\simeq \mathbb Z/2\mathbb Z\times\mathbb Z/\ell\mathbb Z.
\]
The element \(-1\in Q\) corresponds to \((1,0)\). The number \(m\) of pairs contained in \(D_-\) is
\[
 m=\tfrac12 |D_-\cap(-D_-)|=\frac n8+O(r)
   =\frac{p-1}{16}+O(\sqrt p),
 \tag{29}
\]
by (17).

[P] **Correction to the density phrasing in the statement:** the threshold supplied by this proof is \(p/16+O(\sqrt p)\), not \(p/8+O(\sqrt p)\). Formula (27), which is the threshold actually used, is exact. In particular it suffices for every \(e=o(p)\).

Let \(g\) have character support in \(E\), and split it into its two parity components:
\[
 g(a,b)=g_0(b)+(-1)^a g_1(b).
\]
Both \(g_0,g_1\) have Fourier support of size at most \(e\) on \(\mathbb Z/\ell\mathbb Z\). If \(g\) vanishes on \(D_-\), then at each of the \(m\) complete pairs both \(g_0\) and \(g_1\) vanish.

[C] Tao's prime-order uncertainty inequality on the cyclic group of order \(\ell\) says a nonzero function with Fourier support of size at most \(e\) cannot vanish at \(e\) or more points. ([arxiv.org](https://arxiv.org/abs/math/0308286?utm_source=openai))

[P] Thus for \(e\le m\) both functions vanish identically. This proves injectivity. Finally \(\varphi(2\ell)/2=(\ell-1)/2\), so (13) gives (28). \(\square\)

[P] A somewhat better rate than (28) is available directly from (12) applied in the prime-order factor. If \(h_i\) is the number of frequencies of parity \(i\), choose \(h_i\) complete pairs and use a square Fourier minor of order \(\ell\) on that component. For the unitary normalization on that factor,
\[
 s_i\ge
 \ell^{-h_i/2}
 \ell^{h_i(h_i-1)/2}
 h_i^{-h_i(\ell-2)/2},
 \qquad h_i>0.
 \tag{30}
\]
The ratio of mass on complete pairs to total mass is at least the minimum of the \(s_i^2\) over the nonempty components. Hence \(\lambda_{\min}(A_E)\ge2\min_i s_i^2\). This still gives nothing near (22).

[P] The proof does not assert infinitely many primes \(4\ell+1\) with \(\ell\) prime. It is an implication for every prime satisfying the factorization hypothesis, not a theorem on an infinite family.

[P] The result is also a caution against treating the arbitrary-hole control at positive density as an impossibility even of injectivity at the vanishing density in this question. On these orders, every sufficiently small hole, regardless of placement, is injective on the genuine mask.

### 3.5 Numerical diagnostic for the determinant barrier

[N] I use the already computed binary64 data in `research/claude-independent-audit-route-selection-347.md`, Section 8. I have not executed new repository code. The following calculations use those reported \(e\) and \(\lambda_{\min}\); the last three columns are evaluations of the theoretical expressions, not measured determinants.

| \(p\) | \(e\) | Reported \(\lambda_{\min}(A_t)\) | Coherence parameter \(2(e-1)/(r-1)\) | \(e^2/n\) | \(\exp(-e^2/(4n))\) |
|---:|---:|---:|---:|---:|---:|
| 1009 | 89 | 0.291 | 5.72 | 15.72 | \(1.97\,10^{-2}\) |
| 2017 | 129 | 0.331 | 5.83 | 16.51 | \(1.61\,10^{-2}\) |
| 4001 | 225 | 0.360 | 7.20 | 25.31 | \(1.78\,10^{-3}\) |
| 8009 | 413 | 0.407 | 9.31 | 42.60 | \(2.37\,10^{-5}\) |

[N] The last column substitutes the main term of (14) for \(V_E\); it is **not** a rigorous upper bound at the displayed finite primes. The exact finite upper bound is \(\exp(-V_E/4)\).

[P] A directly reproducible diagnostic requiring only the computed array \(k\) and set \(E\) is
\[
 V_E=\frac1{n^2}
 \sum_{\substack{i,j\in E\\i\ne j}}(1+rk(i-j))^2.
 \tag{31}
\]
For a numerical comparison with (19), use the log determinant rather than forming the determinant. The code below specifies the additional check; its output is not represented as an executed result.

```python
import numpy as np

def determinant_diagnostic(p, k, E):
    n = (p - 1) // 2
    r = np.sqrt(p)
    E = np.asarray(E, dtype=int)
    J = (E[:, None] - E[None, :]) % n
    A = (-1.0 - r * np.asarray(k)[J]) / n
    np.fill_diagonal(A, 1.0)
    A = (A + A.conj().T) / 2
    w = np.linalg.eigvalsh(A)
    V = float(np.sum((w - 1.0)**2))
    return {
        "p": p,
        "e": len(E),
        "lambda_min": float(w[0]),
        "V": V,
        "main_term": len(E)**2 / n,
        "logdet_upper": -V / 4,
        "logdet": float(np.log(w).sum()) if w[0] > 0 else None,
    }
```

[N] The reported least eigenvalues are consistent with good conditioning. The barrier is consistent with that evidence, rather than evidence against PG-A: a matrix may have all eigenvalues bounded away from zero while the product is exponentially small.

## 4. PG-T: lower bounds and the field distinction

### 4.1 A sharper elementary rate at primes

**Theorem 6 [P].** For every sufficiently large prime \(p\equiv1\bmod4\), let
\[
 L>\frac{n-1}{r-1},\qquad
 m=\left\lfloor\frac{n-1}{2L}\right\rfloor,\qquad
 \rho=\frac{2m}{r-1}.
\]
Then
\[
 \boxed{\Delta_p\ge
 \frac{1-\rho}{4}p^{-2L}.}
 \tag{32}
\]
In particular,
\[
 \boxed{\Delta_p\ge
 \exp\bigl(-(1+o(1))\sqrt p\log p\bigr).}
 \tag{33}
\]

**Proof.** [P] Put \(u=p^{-L}\). By (7) the hole \(E_u\) has at most \(m+1\) frequencies, hence (4) gives \(\lambda_{\min}(A_u)\ge1-\rho\).

For any unit vector \(f\) supported on \(D_+\subset S\), (2) gives
\[
 \frac1n\sum_{j\notin E_u}|\widehat f(j)|^2
 \ge\frac{1-\rho}{2}.
\]
At these modes,
\[
 1-k(j)\ge\tfrac12(1-k(j)^2)>u^2/2.
\]
Since \(T_Q\) is diagonal in these characters,
\[
 1-\langle f,Tf\rangle
 \ge\frac{u^2(1-\rho)}4 .
\]
Minimizing gives (32). Take \(L=(n-1)/(r-1)+1\) to get (33). \(\square\)

[P] The following improvement uses the fact that the relevant multiplier set is one-sided and Galois conjugacy is independent of a choice of sign of \(\sqrt p\). It also works at nonsquare prime powers.

**Theorem 7 [P].** Suppose \(q\equiv1\bmod4\) is a nonsquare prime power. Then
\[
 \boxed{\Delta_q\ge
 \exp\bigl(-(\tfrac12+o(1))\sqrt q\log q\bigr).}
 \tag{34}
\]
The \(o(1)\) is uniform over nonsquare prime powers.

**Proof.** [P] Write \(a_j=rk(j)\), a real cyclotomic integer in \(\mathbb Q(\zeta_n)\). For \(j\ne0\),
\[
 q-a_j^2>0.
\]
Indeed, if equality held then the real algebraic integer \(a_j\) would satisfy \(a_j=\pm\sqrt q\). If \(q=P^m\) with \(P\) prime and \(m\) odd, this would put \(\sqrt P\) in \(\mathbb Q(\zeta_n)\). The prime \(P\) does not divide \(n\); it is unramified in the cyclotomic field but ramified in \(\mathbb Q(\sqrt P)\), which is impossible.

The polynomial
\[
 H(X)=\prod_{j\ne0}(X-a_j)
\]
has integer coefficients: the factors are algebraic integers permuted by every automorphism of the cyclotomic field.

Since \(q\) is nonsquare, \(H(r)H(-r)\) is a nonzero rational integer. Thus
\[
 \prod_{j\ne0}(1-k(j)^2)\ge q^{-(n-1)}.
 \tag{35}
\]
This is the squared form of (6), now for all nonsquares.

[P] An improvement over using (35) without Galois orbits is available, but it requires keeping careful track of conjugates. For every orbit \(\mathcal O\) under the units modulo \(n\), its real character values satisfy \(a_{-j}=a_j\). Except for the character of order two, one can pass to inversion pairs \(\{j,-j\}\). The product over one representative of each pair is an algebraic integer invariant under Galois, hence a rational integer for the factors \(q-a_j^2\).

However the number of small frequencies is also doubled on passing back to the full set. This pairing gives **no factor-two improvement in (35)**.

[P] In particular the one-sided condition \(k(j)\ge1-v\) does not follow from a small count at the negative endpoint. The argument just given yields
\[
 |\{j\ne0:1-k(j)\le v\}|
 \le \frac{(n-1)\log q}{\log(1/(2v))}.
 \tag{36}
\]
To apply coherence one again needs \(\log(1/v)>(1+o(1))r\log q\).

**Correction:** the asserted factor \(1/2\) in (34) does not follow. I withdraw (34) with that constant, and the factor \(1/2\) in the opening verdict. The proved uniform nonsquare bound is
\[
 \boxed{\Delta_q\ge
 \exp\bigl(-(1+o(1))\sqrt q\log q\bigr),}
 \tag{37}
\]
obtained by the proof of Theorem 6 with (35) in place of the prime determinant. The statement that is proved for nonsquare prime powers is (37), not (34). \(\square\)

[P] One can improve the leading constant in (37) by using the second moment (14) instead of coherence at a *smaller* hole. I spell out the limitation: the error \(O(e/r)\) in (14) is of constant order at \(e\asymp r\), not \(o(1)\). Thus simply replacing the off-diagonal entries by their average squared magnitude does not justify any specified improved leading constant without controlling that error. I make no such claim.

### 4.2 The zero modes over square fields

[P] I next prove a strictness statement that is not supplied by the additive prime-order uncertainty principle. The issue at squares is that \(T_Q\) itself has exact eigenvalues 1. One must exclude a vector in their span supported on \(D_+\).

I use the following external arithmetic input.

[C] Griffon, *Brauer-Siegel for Legendre curves*, arXiv:1706.07728, Section 3.2, (3.1), and Section 4.2, proof of Lemma B, (4.10)-(4.12), gives the Stickelberger half-interval valuation formula for \(J(\psi,\chi)\) with \(\chi\) quadratic, for a character \(\psi\) of order \(a>2\) prime to the characteristic. In particular, if \(q=P^m\), \(a\mid q-1\), and \(J(\psi,\chi)=\pm\sqrt q\), then for every unit \(v\bmod a\),
\[
 \sum_{i=0}^{m-1}
 \operatorname{sign}\sin(2\pi vP^i/a)=0.
 \tag{38}
\]
The conclusion follows since all conjugates have valuation \(m/2\), and the valuation counts the occurrences in a half-interval. ([arxiv.org](https://arxiv.org/pdf/1706.07728))

[C] For the special case \(m=2\), Pomerance and Ulmer, *On balanced subgroups of the multiplicative group*, in *Number Theory and Related Fields* (2013), arXiv:1204.6705, Theorem 3.2, classifies balanced subgroups of order two. Apart from the exceptional moduli 24 and 60, the nonidentity element must be \(-1\), or \(1+a/2\) when \(4\mid a\). ([arxiv.org](https://arxiv.org/pdf/1204.6705))

[P] The following lemma gives the form that will also handle square fields with large extension degree. Its elementary approximate classification is included in full so that no uniformity in the degree is being silently taken from the fixed-order classification.

**Lemma 8 [P, using (38)].** Put \(q=P^m=r^2\), with \(P\) odd prime and \(m\) even. For all sufficiently large \(q\), if a character \(\psi\) of \(\mathbb F_q^\times\) of order \(a>q^{2/5}\) satisfies \(J(\psi,\chi)=\pm r\), then
\[
 r\equiv -1\pmod a
 \quad\text{or}\quad
 4\mid a,\quad r\equiv 1+a/2\pmod a.
 \tag{39}
\]

**Proof.** [P] Write \(m=2h\). Let \(v\) be uniform on the units modulo \(a\), let \(S(y)=\operatorname{sign}\sin(2\pi y)\), and put
\[
 R_a(c)=\mathbb E_v\exp(2\pi i cv/a)
       =\frac{\mu(a/\gcd(a,c))}{\varphi(a/\gcd(a,c))}.
 \tag{40}
\]
The last equality follows by grouping the primitive roots of unity and applying Mobius inversion.

Multiplying (38) by \(\sin(2\pi v/a)\), averaging, and replacing \(v\) by \(P^{-i}v\) in each term gives
\[
 \sum_{i=0}^{m-1}
 \mathbb E_v S(v/a)\sin(2\pi P^iv/a)=0.
 \tag{41}
\]

Use the Fejer mean of degree \(B-1\) of the square wave:
\[
 S_B(y)=\frac4\pi
 \sum_{\substack{1\le b<B\\b\ {\rm odd}}}
 \left(1-\frac bB\right)\frac{\sin(2\pi by)}b.
\]
Take \(B=\lceil(\log q)^8\rceil\). I first justify that \(S_B\) can replace \(S\) in (41) with total error \(o(1)\).

The Fejer kernel is nonnegative, has integral 1, and its mass at circular distance at least \(\eta\) from zero is \(O(1/(B\eta))\), by the bound \(1/(B\sin^2\pi y)\) and integration. At distance greater than \(\eta=B^{-1/2}\) from both discontinuities, the approximation error is \(O(B^{-1/2})\). Elsewhere it is at most 2. The number of residues modulo \(a\) in the exceptional intervals is \(O(aB^{-1/2}+1)\). Dividing by \(\varphi(a)\) gives an average error \(O((\log q)B^{-1/2}+(\log q)/a)\), using the elementary bound \(a/\varphi(a)=O(\log a)\). For completeness, this last weak bound follows by ordering the distinct prime factors \(p_j\) of \(a\), using \(p_j\ge j+1\), and bounding \(\prod_j p_j/(p_j-1)\) by the telescoping product \(\prod_{j=1}^{\omega(a)}(j+1)/j\), with \(\omega(a)\le\log_2 a\). Since \(m=O(\log q)\), the total error is \(o(1)\).

It follows from the product-to-sum identity that (41) becomes
\[
 0=\frac2\pi\sum_{i=0}^{m-1}
 \sum_{\substack{b<B\\b\ {\rm odd}}}
 \frac{1-b/B}{b}
 \bigl(R_a(P^i-b)-R_a(P^i+b)\bigr)+o(1).
 \tag{42}
\]

We locate all the terms that might not be negligible. Set
\[
 c=\gcd(a,P^i\pm b).
\]
Since \(c\mid P^m-1\), if \(i\notin\{0,h\}\), let \(j\) be the smallest positive circular distance of \(2i\) from zero modulo \(m\). If \(2i\equiv j\bmod m\), then
\[
 c\mid P^j-b^2.
\]
If \(2i\equiv-j\bmod m\), then
\[
 c\mid b^2P^j-1.
\]
Here \(j\le m/2\); this alone would only give \(O(q^{1/2}B^2)\), which is insufficient. Instead use the following two cases.

If the circular distance of \(i\) from 0 is at most \(m/3\), the original congruence gives
\[
 c\mid P^j\pm b
 \quad\text{or}\quad
 c\mid 1\pm bP^j,\qquad j\le m/3.
\]
Unless the first integer is zero, this gives \(c\le 2Bq^{1/3}\). Its only possible zero is \(P^i=b\) for \(i\le m/3\), with the minus sign.

If that circular distance is greater than \(m/3\), then \(i=h+s\) with \(|s|<m/6\). Squaring the congruence gives
\[
 c\mid P^{2s}-b^2 \quad(s\ge0),
 \qquad
 c\mid 1-b^2P^{-2s}\quad(s<0).
\]
Again \(c\le 2B^2q^{1/3}\), except when \(s\ge0\) and \(b=P^s\).

Thus, outside the two exceptional families
\[
 i=s,\ b=P^s,\qquad
 i=h+s,\ b=P^s,\qquad s\ge0,\ P^s<B,
 \tag{43}
\]
we have \(a/c\ge q^{1/15}/(2B^2)\). By (40) and the same elementary totient bound, each such \(R_a\) is \(O(q^{-1/15}B^2\log q)\), uniformly. Summing with the coefficients in (42) gives \(o(1)\).

For large \(q\) all the indices in (43) are in their indicated ranges, since \(P^s<B\) implies \(s/m\le\log B/\log q=o(1)\). Because \(P^s\) is a unit modulo \(a\), the contribution of the two families to the double sum in (42) is exactly
\[
 \left(\sum_{P^s<B}\frac{1-P^s/B}{P^s}\right)
 \left(1-R_a(2)+R_a(r-1)-R_a(r+1)\right).
 \tag{44}
\]
The first factor is bounded below by \(1-1/B\). Also \(R_a(2)=o(1)\). Equations (42)-(44) consequently imply
\[
 R_a(r-1)-R_a(r+1)=-1+o(1).
 \tag{45}
\]

Finally the two integers
\[
 u_-=\frac a{\gcd(a,r-1)},\qquad
 u_+=\frac a{\gcd(a,r+1)}
\]
satisfy \(u_-u_+\ge a/2\), since \(\gcd(r-1,r+1)=2\). At least one tends to infinity uniformly, so at least one of the two Ramanujan averages in (45) is \(o(1)\). For \(u>2\), \(|\mu(u)/\varphi(u)|\le1/2\). The only way (45) holds for large \(q\) is therefore \(u_+=1\) or \(u_-=2\).

The first gives the first congruence in (39). The second gives \(a\) even and \(r\equiv1+a/2\bmod a\); since \(r\) is odd, this requires \(4\mid a\). This proves (39). \(\square\)

[P] The cutoff \(2/5\) is not intrinsic. The proof works with any fixed exponent strictly between \(1/3\) and \(1/2\). It classifies what can happen for a character whose order is large, not the full set of balanced moduli.

### 4.3 Spatial structure of the exact endpoint modes

**Lemma 9 [P].** Let \(q=r^2\) be sufficiently large, with \(r\) an odd prime power. Put
\[
 Z=\mathbb F_r^\times,\qquad
 Y=\{x\in\mathbb F_q^\times:x^{r+1}=1\}.
\]
Both are subgroups of \(Q\). Write
\[
 \mathcal A=Z^\perp,\qquad
 \mathcal B=\{j\in\widehat Q:j|_Y=\xi\},
\]
where \(\xi\) is the nontrivial quadratic character of \(Y\). Then
\[
 E_0\subseteq\mathcal A\cup\mathcal B\cup\mathcal R,
 \qquad |\mathcal R|\le q^{2/5+o(1)}=o(r).
 \tag{46}
\]

**Proof.** [P] For a nonconstant character in \(E_0\), a lift \(\psi\) has Jacobi sum \(\pm r\), by the two-lift identity of `research/fourier.md`, or R343 Lemma Q(e). If its order \(a>q^{2/5}\), Lemma 8 applies.

If \(a\mid r+1\), the lift is trivial on \(Z\), which is generated by the \((r+1)\)-st power of a generator of \(\mathbb F_q^\times\). Its restriction belongs to \(\mathcal A\).

If \(r-1\equiv a/2\bmod a\), write \(w\) for a generator of \(\mathbb F_q^\times\). Then \(w^{r-1}\) generates \(Y\), and
\(\psi(w^{r-1})=-1\) because \(\psi(w)\) is a primitive \(a\)-th root. Its restriction belongs to \(\mathcal B\).

The number of remaining possible lifts is at most
\[
 \sum_{\substack{a\mid q-1\\a\le q^{2/5}}}\varphi(a)
 \le q^{2/5}\tau(q-1)=q^{2/5+o(1)}.
\]
Here the elementary divisor estimate \(\tau(v)=v^{o(1)}\) follows by bounding each prime-power factor \(b+1\) by \(P^{\epsilon b}\) when its prime \(P\) is sufficiently large, and absorbing the finitely many small primes into \(O_\epsilon(v^\epsilon)\) with a possibly adjusted \(\epsilon\). Including the constant character in \(\mathcal A\) proves (46). \(\square\)

[P] The two sets in (46) have sizes
\[
 |\mathcal A|=(r+1)/2,\qquad
 |\mathcal B|=(r-1)/2.
\]
The subfield packet is the obstruction to PG-A at zero width. The following estimate shows that after removing its one spatial kernel direction the remaining exact packets are quantitatively sampled by the genuine mask.

**Theorem 10 [P, using the Weil bound].** Let \(V_0\) be the span of the characters in \(E_0\), and let
\[
 z=(r-1)^{-1/2}1_Z.
\]
For all sufficiently large square orders,
\[
 \boxed{\|1_{D_-}g\|_2^2\ge
 \frac18\bigl(\|g\|_2^2-|\langle g,z\rangle|^2\bigr)
 \quad(g\in V_0).}
 \tag{47}
\]
In particular the kernel on \(V_0\) of restriction to \(D_-\) consists precisely of the multiples of \(1_Z\).

**Proof.** [P] It suffices to prove this on the larger span in (46), with \(z\) removed. Let \(P_\mathcal A,P_\mathcal B\) be the corresponding orthogonal character projections, and \(W\) multiplication by \(s(x)\).

The \(\mathcal A\)-space consists of functions constant on \(Z\)-cosets. On \(Z\), the function \(s\) is 1 except at \(1\), and on each other coset its sum is \(-2\), by the norm-polynomial computation of `research/square-order-control.md`, Section "The Fourier frequencies carrying the discrepancy". That computation applies unchanged to prime-power \(r\).

Thus on the subspace \(\mathcal A'=\mathcal A\ominus\mathbb Cz\), written here as a spatial character span with the one direction removed,
\[
 P_{\mathcal A'}WP_{\mathcal A'}
 =-\frac2{r-1}P_{\mathcal A'}.
 \tag{48}
\]

On the \(\mathcal B\)-space, a function on a coset \(aY\) is a scalar multiple of \(\xi(y)\). Accordingly compression of \(W\) to that space is diagonal in the normalized coset basis, with diagonal entries
\[
 (r+1)^{-1}\sum_{y\in Y}\chi_q(1-ay).
 \tag{49}
\]
I give the needed uniform estimate for (49).

Let \(c=N(a)\in\mathbb F_r^\times\); as \(a\in Q\), \(c\) is a square. For \(x\) of norm \(c\), put \(v=\operatorname{Tr}(x)\). The multiplicity of \(v\) on this norm fiber is \(1-\chi_r(v^2-4c)\): two for irreducible quadratic, one for a repeated root, zero for a split quadratic with distinct roots. Also
\[
 N(1-x)=1+c-v.
\]
The sum in (49) is consequently
\[
 -\sum_{v\in\mathbb F_r}
 \chi_r((v^2-4c)(1+c-v)).
 \tag{50}
\]
If \(c\ne1\), the cubic is squarefree because substituting \(v=1+c\) into the quadratic gives \((1-c)^2\). Weil bounds (50) by \(2\sqrt r\). If \(c=1\), cancel the repeated factor outside its root, obtaining a linear character sum with at most one exceptional term, bounded by 1. Hence
\[
 \|P_\mathcal B WP_\mathcal B\|=O(r^{-1/2}).
 \tag{51}
\]

For the mixed block the entrywise Fourier bound alone would give a bound tending to 1. Instead use the spatial coset description. Two cosets, one of \(Z\) and one of \(Y\), either do not intersect or intersect in exactly two points \(\{x,-x\}\), because \(Z\cap Y=\{1,-1\}\). For the normalized coset basis vectors the mixed entry has the form, up to a complex phase,
\[
 \frac{s(x)+\xi(-1)s(-x)}{\sqrt{r^2-1}}.
 \tag{52}
\]
Each unordered pair \(\{x,-x\}\) in \(Q\) occurs in exactly one such entry.

Consequently the squared Hilbert-Schmidt norm of the full mixed block is
\[
 \begin{aligned}
 \|P_\mathcal A WP_\mathcal B\|_F^2
 &=\frac1{r^2-1}
 \sum_{\{x,-x\}\subset Q}
       (s(x)+\xi(-1)s(-x))^2\\
 &=\frac1{r^2-1}
 \left(\sum_{x\in Q}s(x)^2+
        \xi(-1)\sum_{x\in Q}s(x)s(-x)\right)\\
 &=\frac12+O(1/r).
 \end{aligned}
 \tag{53}
\]
The last line uses \(\sum s^2=n-1\) and the quadratic/cubic computation in Theorem 1 with \(u=-1\).

There is a minor overlap issue: the two character sets need not be disjoint. Remove their intersection from \(\mathcal B\), calling the remaining set \(\mathcal B'\). This is an orthogonal deletion, so (51) and (53) still give upper bounds on the new blocks. The direction \(z\) belongs to the \(\mathcal A\)-space. On
\(\mathcal A'\oplus\operatorname{span}\mathcal B'\), equations (48), (51) and (53) imply
\[
 \|PWP\|\le1/\sqrt2+o(1).
 \tag{54}
\]
Indeed the Hermitian off-diagonal block matrix has norm equal to the operator norm of its rectangular off-diagonal block; the diagonal blocks contribute \(o(1)\).

Remove all previously used characters from \(\mathcal R\). Its internal compression of \(W\) has norm \(O(|\mathcal R|/r)\), since all Fourier entries of \(W\) have modulus at most \(r/n\). Its mixed compression with the preceding character span has Hilbert-Schmidt norm
\[
 O\left(\frac{\sqrt{r|\mathcal R|}}r\right)=o(1).
\]
Passing from the whole \(\mathcal A\)-space to \(\mathcal A'\) cannot increase this bound.

Let \(P\) now denote projection onto the combined orthogonal complement of \(z\) in the span of the three character sets. We have proved
\[
 \|PWP\|\le1/\sqrt2+o(1).
 \tag{55}
\]
Finally, \(2\,1_{D_-}=1-s-\delta_1\). Evaluation at 1 on a span of \(O(r)\) normalized characters has squared norm \(O(r/n)=o(1)\), by Cauchy-Schwarz. It follows for \(g\) in this orthogonal complement that
\[
 2\|1_{D_-}g\|^2
 \ge (1-1/\sqrt2-o(1))\|g\|^2
 \ge\tfrac14\|g\|^2.
\]
Because \(1_{D_-}z=0\), subtracting the \(z\) component from an arbitrary \(g\) gives (47). \(\square\)

[P] The mixed Hilbert-Schmidt calculation (53) is essential here. Using only the two individual coset estimates would not control cancellation between the two packets.

### 4.4 A quantitative lower bound at squares

**Theorem 11 [P].** For every sufficiently large square order \(q=r^2\equiv1\bmod4\),
\[
 \boxed{\Delta_q\ge
 \frac{q^{-(n-1)}}{C r}}
 \tag{56}
\]
with an absolute constant \(C\). Moreover, one can improve the exponent in this crude bound to \(O(r\log q)\):
\[
 \boxed{\Delta_q\ge r^{-1}q^{-C_1r}}
 \tag{57}
\]
for a sufficiently large absolute constant \(C_1\).

**Proof.** [P] I first prove (56). Let \(B\) be the cross-block of R347. Its unnormalized version \(C=rB\) has integer entries. If \(k_0\) is its complex rank, Cauchy-Binet at rank \(k_0\) gives
\[
 \prod_{j:b_j>0} b_j\ge q^{-k_0/2}\ge q^{-(n-1)/2}.
 \tag{58}
\]
In particular every positive \(b_j\) is at least \(q^{-(n-1)/2}\).

Let \(f\) be a unit vector supported on \(D_+\). Set \(g=P_{E_0}f\), \(u=f-g\), and \(\alpha=\langle g,z\rangle\). Since \(f\) vanishes on \(D_-\), Theorem 10 implies
\[
 \|g-\alpha z\|\le\sqrt8\,\|u\|.
\]
Therefore
\[
 \|f-\alpha z\|\le(1+\sqrt8)\|u\|.
 \tag{59}
\]
At the coordinate 1, \(f(1)=0\) while \(z(1)=1/\sqrt{r-1}\). On writing \(a=1+\sqrt8\), (59) implies
\[
 |\alpha|\le a\sqrt{r-1}\|u\|,
 \qquad
 1\le |\alpha|+a\|u\|
 \le a(\sqrt{r-1}+1)\|u\|.
\]
Consequently \(\|u\|^2\ge1/(4a^2r)\).

On the complement of \(E_0\), \(1-k(j)\ge b_j^2/2\). Equation (58) thus gives
\[
 1-\langle f,Tf\rangle\ge
 \frac12q^{-(n-1)}\|u\|^2
 \ge\frac{q^{-(n-1)}}{8a^2r}.
\]
This proves (56).

To prove (57), enlarge the zero set by
\[
 \mathcal L=\{j:0<b_j\le q^{-L}\}.
\]
By (58),
\[
 |\mathcal L|\le\frac{n-1}{2L}.
 \tag{60}
\]
Choose \(L=10^6r\). Then \(|\mathcal L|\le r/(4\cdot10^6)\).

The proof of Theorem 10 extends to the enlarged space with a slightly worse absolute constant. Indeed the new block of \(W\) has operator norm at most \(|\mathcal L|r/n\), while the mixed block with the \(O(r)\) previously used characters has Hilbert-Schmidt norm at most
\[
 \frac r n\sqrt{(r+o(r))|\mathcal L|}.
\]
For sufficiently large \(r\) these two contributions total less than \(0.01\). The evaluation-at-1 contribution remains \(o(1)\). Since \(1-1/\sqrt2>0.29\), we retain, for example, the version of (47) with \(1/9\) in place of \(1/8\).

Repeat (59) with \(g=P_{E_{q^{-L}}}f\), and \(a=4\). Then \(\|u\|^2\ge1/(64r)\). On the complement of the enlarged set, \(1-k(j)>q^{-2L}/2\). Thus
\[
 \Delta_q\ge\frac{q^{-2L}}{128r}.
 \tag{61}
\]
This implies (57), for example with \(C_1=2{,}000{,}001\) at sufficiently large \(q\). \(\square\)

[P] In particular **the compression to \(D_+\) is strictly below 1 at every sufficiently large square order**, although \(A_t\) is singular for every \(t\). The argument applies also when \(r\) is a nonprime prime power; Lemma 8 was included for precisely this uniformity.

[P] The constants in (57) are intentionally crude. The important distinction is that the exact zero packet is not simply discarded using a false assertion that there are no zero singular values.

### 4.5 A better subfield upper bound for the square gap

**Theorem 12 [P, with the cited row-sum estimate].** At square orders \(q=r^2\),
\[
 \boxed{\Delta_q\le\frac{3/4+o(1)}{r}.}
 \tag{62}
\]

**Proof.** [P] Put \(D=D_+\), \(M=T_D\), \(H=\mathbb F_r\), and
\[
 L=H\setminus\{0,1\}\subset D,\quad R=D\setminus L,\quad
 l=r-2,\quad b=|R|=(r^2-5)/4-l.
\]
Let
\[
 v=l^{-1/2}1_L,\qquad w=b^{-1/2}1_R.
\]
These are orthonormal.

The \(L\)-block is the clique matrix, so
\[
 \langle v,Mv\rangle=1-\frac3r.
 \tag{63}
\]
For \(x\in R\), the complete subfield sum is \(-1\), by the norm-polynomial calculation of R325 (1.1). Since \(x\in D\), the terms at \(0,1\) are both \(+1\). Hence
\[
 \sum_{y\in L}\chi(x-y)=-3,\qquad
 \langle w,Mv\rangle=-\frac{3\sqrt b}{r\sqrt l}.
 \tag{64}
\]
Denote this last quantity by \(\beta\). Then
\[
 \beta^2=\frac{9b}{r^2l}=\frac{9}{4r}+O(r^{-2}).
 \tag{65}
\]

[C] R325, Theorem C, with its stated estimates (E1) and (E2), gives the row-sum conclusion
\[
 \langle |D|^{-1/2}1_D,M|D|^{-1/2}1_D\rangle=O(1/r).
\]
For this particular use only (E1) is needed, by Lemma C2 of that report.

[P] Since \(1_D=\sqrt l\,v+\sqrt b\,w\), equations (63)-(64) imply
\[
 \gamma:=\langle w,Mw\rangle=O(1/r).
 \tag{66}
\]
The compression to these two orthonormal vectors has larger eigenvalue
\[
 \lambda_*=\frac{a+\gamma+\sqrt{(a-\gamma)^2+4\beta^2}}2,
 \qquad a=1-3/r.
\]
As \(a-\gamma=1+O(1/r)\), expansion with a bounded remainder gives
\[
 \lambda_*
 =a+\frac{\beta^2}{a-\gamma}+O(\beta^4)
 =1-\frac{3}{4r}+O(r^{-2}).
\]
By the Rayleigh principle \(\lambda_{\max}(M)\ge\lambda_*\), proving (62). \(\square\)

[P] A weaker \(o(1)\) estimate in (66) suffices for the displayed leading constant. The theorem does not prove any lower bound of order \(1/r\).

[N] The coordinator's reported square values give \(r\Delta_q\) approximately \(0.56,0.50,0.54\) for \(r=31,43,59\). They are consistent with (62), and they suggest that using only the two-dimensional trial space misses a further correction. I have not proved that the limiting constant is \(1/2\).

[P] Theorem 12 has one immediate implication concerning the exponent convention: with right-hand side exactly \(q^{-K}\), a field-general PG-T inequality is impossible for every \(K<1/2\), and also for \(K=1/2\) with unit leading constant. A bound \(c q^{-1/2}\) with a sufficiently small \(c>0\) is not ruled out.

### 4.6 Why PG-T would not settle PG-A

[P] For a unit \(f\) supported on \(D_+\), define
\[
 \nu_f(j)=|\widehat f(j)|^2/n,\qquad
 \eta_f=\nu_f(E_t^c).
\]
Then
\[
 \Delta(f):=1-\langle f,Tf\rangle
 =\sum_j(1-k(j))\nu_f(j)
 \ge\frac{t^2}{2}\eta_f.
 \tag{67}
\]
This inequality is in the direction that gives a PG-T consequence from PG-A.

[P] By (2), PG-A with \(\lambda_{\min}(A_t)\ge p^{-K}\) would give
\[
 \boxed{\Delta_p\ge\tfrac14p^{-K-2/5}.}
 \tag{68}
\]
It would also give a polynomial bound on the minimum-\(\ell_2\) extension correction. For example the right inverse of \(F_{E,D_-}\) has operator norm at most \(1/\sqrt{d\lambda_{\min}(A_E)}\), so the coordinate interpolation construction gives
\[
 \mathcal L(E,a)\le1+\sqrt{e/\lambda_{\min}(A_E)}.
 \tag{69}
\]
This does not give a uniform constant of 10.

[P] The converse inference from a lower bound on \(\Delta(f)\) to a lower bound on \(\eta_f\) is invalid: the energy on \(E_t\) includes the constant character and the negative endpoint, whose costs in \(\Delta(f)\) are not small. Also PG-T concerns \(D_+\), not \(S\). Even on the positive endpoint only, an estimate smaller than the width-squared cost need not force energy outside that endpoint.

[P] The square case explicitly distinguishes the statements at the level of strictness: Theorem 11 gives \(\Delta_q>0\) for sufficiently large square fields, whereas \(\lambda_{\min}(A_t)=0\) there for every \(t\).

[C] The stronger bounded extension statement (35) implies \(\Delta_p\ge p^{-7/5}/50\) for large primes, by the audit Proposition P in `research/claude-independent-audit-route-selection-347.md`, Section 4.2.

[P] A polynomial PG-T estimate alone supplies neither the two-sided deleted-frequency \(\ell_2\) estimate in (2) nor the deleted \(\ell_1\) estimate required by (35). I do not claim a formal logical independence theorem for the prime-field assertions.

## 5. Controls

### 5.1 Square fields

[C] By `research/gpt-route-selection-347.md`, Proposition 3, and `research/square-order-control.md`, the nonzero vector \(1_Z\) is supported on \(S\), has multiplicative Fourier support in \(\mathcal A=Z^\perp\subseteq E_0\), and vanishes on \(D_-\). Consequently
\[
 \lambda_{\min}(A_t)=0\qquad(t\ge0).
 \tag{70}
\]
The proof using the quadratic norm polynomial is valid for general prime-power \(r\).

[P] Theorem 1, the determinant barrier Theorem 2 and the bad-direction bound (18) all hold at squares. None excludes (70). The cyclotomic estimate (13) is conditional on nonsingularity and therefore inapplicable. The product bound for nonsquare fields in (35) fails because some factors vanish.

[P] The exact-packet analysis in Theorems 10-11 uses the genuine mask. It shows why the additional coordinate \(1\) distinguishes the two statements: the exceptional direction is supported on \(S\), but does not vanish at \(1\). Removing that point costs at least an inverse-\(r\) amount of squared distance from the exact packet, by (59).

[P] Theorem 12 bounds the square PG-T gap from above by \(0.75/r+o(1/r)\), not from below. Thus the field-general polynomial question is left open, even for the exponent suggested by the numerical evidence.

### 5.2 Fourth powers, translates, and complements

[P] Let \(\zeta\) be the order-two character of \(Q\), and let \(X=aX_4\) be either coset. The Fourier coefficients of \(1_X\) are supported on \(\{0,\zeta\}\). For the sampling matrix with \(D_-\) replaced by \(X\), the Gram decomposes into diagonal entries 1 and blocks
\[
 \begin{pmatrix}1&\epsilon\\\epsilon&1\end{pmatrix},
 \qquad \epsilon=\pm1,
\]
whenever both \(j\) and \(j+\zeta\) belong to \(E\). Thus exactly
\[
 \lambda_{\min}(A_{E,X})=
 \begin{cases}
 0,& E\cap(E+\zeta)\ne\varnothing,\\
 1,& E\cap(E+\zeta)=\varnothing.
 \end{cases}
 \tag{71}
\]
The complement is the other coset, with the same answer. For replacement of the support \(S\), the sampling mask is the complement and this calculation is unchanged.

[C] At any fixed \(t>0\) and every sufficiently large prime, the first alternative occurs by R347, Section 5.1, using the four-translate Katz theorem as cited there.

[N] At the shrinking width \(p^{-1/5}\), the R347 audit, Section 8, reports 34 pairs at \(p=4001\) and 48 at \(p=8009\). Thus this control has zero least eigenvalue at those actual test cases.

[P] One should not substitute fixed-width equidistribution for shrinking-width pair existence. With the stated joint moment estimate
\[
 |\textstyle\sum_\psi z_1^a z_2^b|
 \le 2(|a|+|b|)\sqrt p+8
 \qquad ((a,b)\ne(0,0)),
 \tag{72}
\]
as in `research/claude-scale-barrier-343.md`, Theorem 3, a two-dimensional smooth window of side \(t\) has main count of order \(pt^2\), whereas the absolute Fourier summation error from (72) is \(O(\sqrt p/t)\). At \(t=p^{-1/5}\) these are \(p^{3/5}\) and \(p^{7/10}\). To see the error, take a fixed smooth compactly supported bump scaled by \(t\); its Fourier coefficients are \(O_A(t(1+t|a|)^{-A})\), so the product coefficients have weighted sum with weight \(|a|+|b|\) of order \(1/t\).

[P] Thus this particular joint equidistribution argument does not certify which alternative of (71) eventually holds at the specified width. I have not proved an asymptotic zero at the shrinking width for this control.

[P] Theorem 1 does not apply to the quartic mask: its shift correlations are zero or \(d\), not \(n/4+O(r)\). The direct determinant inequality (19) remains valid, but now the determinant is exactly 0 or 1. Theorem 5 also uses genuine-mask pair counts that need not hold on a coset.

[C] For the compression \(T_X\), R343 Theorem 1(a) gives the eigenvalues
\[
 \frac12(k(j)+k(j+\zeta)).
\]
At primes this is always strictly below 1, via Theorem D or the per-sum exclusion. Its maximum tends to 1 by the cited Katz argument. The nonsquare product argument alone gives
\[
 1-\lambda_{\max}(T_X)\ge\tfrac12 q^{-(n-1)}
\]
since each nonconstant endpoint has \(1-k(j)\ge b_j^2/2\), and the constant mode also satisfies that weaker lower bound. This is only an exponential rate. The coherence proof on the genuine mask is not an argument for \(X\).

[P] At squares one may have an exact top eigenvalue 1 on the quartic block. For example if \(r\equiv3\bmod4\), then \(Z\subseteq X_4\), and there are at least two distinct \(Z\)-cosets in \(X_4\) for large \(r\). The normalized difference of their indicators is supported in \(X_4\), has frequencies in \(\mathcal A\setminus\{0\}\), and is an exact \(+1\) eigenfunction of \(T_Q\). The same applies to the other coset. Thus even qualitative field-general strictness for \(D_+\) must use information absent from this replacement. Theorem 10 is such a use.

### 5.3 Multiplicative-log intervals

[P] Let the sampling mask be \(d\) cyclically consecutive log coordinates in \(Q\). For any \(e\le d\) distinct frequencies, the columns indexed by the first \(e\) consecutive sampling points give a Vandermonde determinant with distinct nodes. In particular
\[
 \lambda_{\min}(A_{E,\mathrm{interval}})>0
 \quad(e\le d).
 \tag{73}
\]
This holds even though \(n\) is composite.

[P] An elementary quantitative bound follows since any two distinct \(n\)-th roots of unity differ in modulus by at least \(2\sin(\pi/n)\ge4/n\). The selected determinant has modulus at least \((4/n)^{e(e-1)/2}\). The other squared singular values of the normalized restriction are at most 2, giving
\[
 \lambda_{\min}(A_{E,\mathrm{interval}})
 \ge 2^{-(e-1)}d^{-e}(4/n)^{e(e-1)}.
 \tag{74}
\]
This bound is very weak. The contiguous-column literature in Section 2.4 also supplies exponential rather than polynomial bounds in its general setting.

[P] Conversely, choose an arbitrary contiguous frequency run of length \(e\), and place the complementary spatial interval around zero. The function
\[
 g(x)=\exp(2\pi i j_0 x/n)
       \left(\frac{1+\exp(2\pi i x/n)}2\right)^{e-1}
\]
has its frequencies in that run, has value of modulus 1 at zero, and has modulus at most
\((1/\sqrt2+O(1/n))^{e-1}\) on the sampling interval. Consequently for \(e\asymp p^{4/5}\),
\[
 \lambda_{\min}(A_{E,\mathrm{interval}})
 \le \exp(-c e)
 \tag{75}
\]
for some absolute \(c>0\), for sufficiently large \(p\). The factor \(2n\) from estimating the numerator by the maximum squared modulus times the number of samples is absorbed into the exponential. Translation and modulation preserve this conclusion.

[P] Thus injectivity alone at precisely the required cardinality is compatible with least eigenvalues much smaller than (22) on the interval control. The same example with the additive prime Fourier matrix gives a direct elementary illustration of why no universal polynomial quantitative Chebotarev theorem can apply to *all* sets of the relevant densities.

[C] R347, Section 5.2, gives arbitrarily long fixed runs in the genuine \(E_t\) at fixed \(t>0\), using a fixed family of Jacobi translates and Katz. It does not give runs of length proportional to \(p^{4/5}\), nor does it give the corresponding conclusion for \(t=p^{-1/5}\).

[P] I therefore do not claim (75) for the genuine shrinking Jacobi hole. At that width (73)-(74) are unconditional lower bounds for the interval restriction. The second moment formula (14) does not transfer because the interval's spatial shift intersections are not uniform.

[P] For \(T\) compressed to a multiplicative-log interval, the nonsquare per-sum bound following (72) remains available. The calculations in R343 Section 4.7 concern an **additive** interval, and do not automatically apply to this multiplicative-log interval.

### 5.4 Arbitrary holes on the genuine mask

[P] Theorems 1 and 2 hold uniformly for every hole of the prescribed cardinality, without requiring \(0\in E\). The direct determinant barrier is therefore a genuine-mask, arbitrary-hole statement at the requested vanishing density.

[P] Theorem 5 supplies injectivity for every such hole under the indicated two-prime factorization condition. For general \(n\), neither that proof nor Chebotarev alone gives it.

[C] R347 Theorem 9 proves a price obstruction for arbitrary holes of density \(\delta>0\) fixed independently of \(p\) along a sequence of primes. It uses a Fejer kernel of degree chosen first and a prime chosen afterward on a progression.

[P] There are two quantifier restrictions on using it here.

1. A price obstruction with every fixed bound \(C\) need not give a zero Gram eigenvalue, or an eigenvalue smaller than every inverse power of \(p\).
2. The hole density here is \(e/n\asymp p^{-1/5}\). The fixed-\(\delta\) proof cannot simply be applied with \(\delta=p^{-1/5}\).

For example, in the Fejer construction of R347 the resulting price lower bound is
\[
 (L+1)\sin^2(\pi\delta/4).
\]
At the required density it would need \(L\gg p^{2/5}\) merely to force a fixed large price by this bound. But the progression modulus is at least \(4^L-1\), and any prime congruent to 1 modulo that modulus satisfies \(L=O(\log p)\). In fact the full modulus in that proof grows even faster. Thus that argument's numerical lower bound goes to zero, rather than infinity, with this substitution.

[P] Accordingly **the arbitrary-hole control at cardinality \(p^{4/5}/\pi\) is not refuted by R347 Theorem 9**. The theorem remains a valid control at fixed density. It must not be used to claim that an arbitrary-hole polynomial uncertainty estimate at the density of this question has already been disproved.

### 5.5 Summary of which arguments transfer

| Argument | Square fields | Quartic sampling mask | Log-interval sampling mask | Arbitrary holes, genuine mask |
|---|---|---|---|---|
| [P] Coherence (4) | Yes, below the threshold | No, coherence can be 1 | No, coherence can have constant order | Yes |
| [P] Conditional norm bound (13) | Only if nonsingular | Only in the nonsingular case | Yes, with the appropriate cyclotomic field if translates are used | Only if nonsingular |
| [P] Second moment (14) | Yes | No | No | Yes |
| [P] Direct determinant barrier (20) | Yes, actual determinant zero | Replaced by (71) | Not by the genuine-mask calculation | Yes |
| [P] CRT injectivity (27) | Factorization hypothesis not generally present | Pair-count hypothesis may fail | Vandermonde gives independent injectivity | Yes, when the hypothesis holds |
| [P] Nonsquare spectral product (35) | No | Yes at nonsquares | Yes at nonsquares | Mask independent |
| [P] Exact-packet sampling (47) | Yes for the genuine mask | No in general | Not established | Not a positive-width arbitrary-hole result |
| [P] Square PG-T lower bound (61) | Yes | Can fail even qualitatively | Not established | PG-T does not depend on an arbitrary hole |
| [P] Square PG-T upper bound (62) | Yes | Different eigenvectors possible | Not established | Not relevant |

## 6. Exact gaps and cited inputs

### 6.1 PG-A: the missing inequality

[P] I give an exact determinant-ratio formulation to locate precisely what was lost in Theorem 2's excluded extraction method. This is not a claim of progress by equivalence.

Let \(A=A_{E_t}\), and let
\[
 C(A)=\sum_{i=1}^e \det A^{(i)},
\]
where \(A^{(i)}\) is obtained by deleting row and column \(i\). For \(A\succ0\),
\[
 C(A)=\det A\,\operatorname{tr}(A^{-1}).
\]
Thus
\[
 \frac{\det A}{C(A)}
 \le\lambda_{\min}(A)
 \le e\frac{\det A}{C(A)}.
 \tag{76}
\]
This follows directly from
\(\lambda_{\min}^{-1}\le\operatorname{tr}A^{-1}
 \le e\lambda_{\min}^{-1}\).

[P] The one additional estimate that closes the Gram argument is
\[
 \boxed{\displaystyle
 \det A>0,\qquad
 \sum_{i=1}^e\det A^{(i)}
       \le p^K\det A}
 \tag{77}
\]
for some fixed \(K\), uniformly at the specified width. Conversely PG-A with exponent \(K\) would imply (77) with exponent \(K+1\). For the subexponential version replace \(p^K\) by the appropriate exponential factor.

[P] The actual missing information is a **relative** minor estimate. By Cauchy-Binet, with \(M=F_{E,D_-}\),
\[
 \det A=d^{-e}\sum_{\substack{J\subseteq D_-\\|J|=e}}
                  |\det M_{E,J}|^2,
\]
and
\[
 C(A)=d^{-(e-1)}
 \sum_{i\in E}\sum_{\substack{J\subseteq D_-\\|J|=e-1}}
                  |\det M_{E\setminus\{i\},J}|^2.
\]
Consequently (77) asks for a lower bound for the full-size squared-minor sum relative to the one-size-smaller sum. Absolute nonvanishing, or an absolute determinant estimate, does not do this.

[P] In particular Theorem 1 shows that the normalized determinant in the denominator of (77) is already at most \(\exp(-\Omega(p^{3/5}))\). The cancellation of the common bulk contribution between these two minor sums must be retained. No such relative estimate is proved here.

### 6.2 PG-T: the missing inequality

[P] At nonsquares the argument of Theorem 6 would give a polynomial bound if one could certify, for some fixed \(L,c>0\),
\[
 \left|\{j\ne0:b_j\le q^{-L}\}\right|
 \le (1-c)\frac{\sqrt q-1}{2}.
 \tag{78}
\]
Indeed that makes (4) quantitative and then (32) polynomial. This is a sufficient input to *this particular argument*, not a necessary consequence of PG-T.

[P] At squares exact zeros already prevent (78). The proof of Theorem 11 instead needs
\[
 \left|\{j:0<b_j\le q^{-L}\}\right|
 \le c_0\sqrt q
 \tag{79}
\]
for a sufficiently small fixed \(c_0>0\) and fixed \(L\). Its zero-packet analysis would then give
\(\Delta_q\gg q^{-2L-1/2}\).

[P] The elementary product estimate gives only \((n-1)/(2L)\) in both (78) and (79), of order \(q\), not order \(\sqrt q\). Xi's interval discrepancy gives an error of order \(q^{3/4}\), again too large.

[P] The point of distinguishing (78) and (79) is that small positive multipliers and exact zero multipliers have very different effects at square fields. A direct assertion that the zero singular set is negligible would be false.

[P] A stronger direct input bounding the least singular value of the additive minor in (3) would also suffice at primes, but I found no proof of such an estimate.

### 6.3 Method-by-method status

| Method | [P] What is established | Exact gap |
|---|---|---|
| Coherence | Constant lower bound below about \(r/2\) modes | The true width has order \(q^{4/5}\) modes. |
| Full cross-block determinant | Product and threshold count; (37) at nonsquares | The count is of order \(q\) at every fixed inverse-polynomial threshold. |
| Cyclotomic norm of the Gram determinant | Conditional (13) | Nonsingularity itself is not established for general primes; the norm rate is much too weak. |
| Exact Gram determinant followed by trace/AM-GM | **Barred by Theorem 2 and Corollary 3**, even with exact determinant evaluation | Requires a relative estimate such as (77), outside the excluded class. |
| Second moment and empirical spectral convergence | (14)-(18) at every prescribed hole | Allows \(O(p^{3/5})\) bad directions, including one zero direction. |
| Higher moments | Elementary low-degree obstruction (25) and exact square obstruction | No general impossibility for prime-specific signed high-moment estimates is proved. |
| Individual Jacobi equidistribution | Correct cardinality (5) | No least-eigenvalue control and no microscopic count of strength (78)-(79). |
| Fixed-family joint Jacobi equidistribution | Fixed-width quartic and interval controls | Absolute summation of the known moment bounds does not even force a quartic pair at width \(p^{-1/5}\). |
| Exact endpoint classification | Lemmas 8-9 and (47), valid on large square fields | Classifies exact zeros, not inverse-polynomial neighborhoods of zero. |
| Additive Chebotarev-Tao | Prime qualitative strictness; (3) | No effective polynomial conditioning estimate for the prescribed additive minor. |
| Restricted invertibility | Existence of well-conditioned restrictions | The prescribed Jacobi hole is not selected by the theorem. |

### 6.4 Cited inputs and proof dependencies

- [C] `research/fourier.md`, first paragraph, "Fourier formulas", and "Joint distribution on the even modes": normalizations, mask identities and two-lift Jacobi identities.
- [C] `research/gpt-route-selection-347.md`, Lemmas 1, 2 and 6, Proposition 3, Theorem 9, Corollary 8 and Sections 5.1-5.4: singular multipliers, prime product, coherence, square obstruction, arbitrary-hole and structured controls.
- [C] `research/claude-independent-audit-route-selection-347.md`, Sections 4.1-4.3 and 8: scope of the determinant, Propositions G and P, numerical data. The numerical evidence used in Section 3.5 is from this source.
- [C] `research/gpt-hoffman-strictness-200.md`, (2) and (5): Jacobi identity and the optimized Hoffman strictness comparison.
- [C] `research/claude-a2-spectral-edge-325.md`, (0.1), (1.1), Theorems C and D, Proposition D1 and Proposition E: the additive operator, subfield sum, row-sum estimate, prime qualitative theorem and the scope of the earlier moment argument. Theorem 12 here uses the row-sum estimate with the external input (E1) stated there.
- [C] `research/claude-scale-barrier-343.md`, Lemma Q and Theorems 1 and 3: multiplicative diagonalization, quartic compression and the joint moment estimate as cited on record.
- [C] `research/square-order-control.md`, first three sections: exact subfield coset sums and the fixed-density progression construction.
- [C] Tao, cited in Section 2.4, is used in Theorem 5 on the factor of prime order, not on the full cyclic group of order \(n\).
- [C] Xi, cited in Section 2.2, is used only for the cardinality asymptotic.
- [C] The Weil bound for a quadratic character of a squarefree cubic is used in Theorems 1 and 10.
- [C] Griffon, (3.1) and (4.10)-(4.12), is the external valuation input to Lemma 8. The proof of Lemma 8 after (38) is given here. Pomerance-Ulmer Theorem 3.2 is a check on the prime-square special case, not an assumption about growing extension degree.
- [P] Theorem 1, Theorem 2, Corollary 3, Proposition 4, Theorem 5 with the numerical threshold correction (29), Theorem 6, the corrected nonsquare bound (37), Lemmas 8-9 and Theorems 10-12 are worker arguments here, with the indicated cited dependencies. They have not undergone independent audit or human certification.

## Verdict

**PG-A: unresolved. Outcome (B) for a named method class.**

[P] For every hole of the requested size on the genuine Paley mask, including the actual Jacobi hole, the exact normalized Gram determinant satisfies
\[
 \det A_E\le
 \exp\left(-\left(\frac1{2\pi^2}+o(1)\right)p^{3/5}\right).
\]
Consequently even perfect determinant evaluation followed by trace/AM-GM or contraction-based extraction of the smallest eigenvalue cannot establish the requested subexponential rate. This obstruction is independent of the cyclotomic norm loss. No barrier to determinant ratios, negative moments or general prime-specific uncertainty estimates is claimed.

[P] The partial positive results are an explicit \(O(p^{3/5})\) bound on the number of possible bad Gram directions and qualitative injectivity, with an exponential rate, when \(n=2\ell\) with \(\ell\) prime. They do not prove the desired bound for general primes.

**PG-T: polynomial rate unresolved at primes and at squares.**

[P] The corrected proved nonsquare lower bound is
\[
 \Delta_q\ge
 \exp\bigl(-(1+o(1))\sqrt q\log q\bigr).
\]
The claimed improvement to leading constant \(1/2\) in the opening summary is withdrawn: inversion pairing saves no factor in the necessary threshold count.

[P] At all sufficiently large square orders the exact Jacobi endpoint space has only the subfield direction in the kernel of sampling on \(D_-\). Removing the additional coordinate \(1\) gives strictness and
\[
 r^{-1}q^{-C_1r}\le\Delta_q
 \le(3/4+o(1))/r,\qquad r=\sqrt q,
\]
with an absolute constant \(C_1\). This establishes neither the polynomial lower bound nor the apparent square constant \(1/2\).

[P] The exact missing input for the direct PG-A determinant analysis is the relative cofactor estimate (77). For the PG-T threshold analysis it is the microscopic positive-multiplier count (78) or (79), not just nonvanishing of the individual Jacobi sums. None of these inputs is proved. No claimed result here establishes (35) or a fixed gain for theta.

Sources
- Equidistributions of Jacobi sums (https://arxiv.org/abs/1809.04286?utm_source=openai)
- An uncertainty principle for cyclic groups of prime order (https://arxiv.org/abs/math/0308286?utm_source=openai)
- An uncertainty inequality for finite abelian groups (https://arxiv.org/abs/math/0312407?utm_source=openai)
- Chebotarev's theorem for cyclic groups of order pq and an uncertainty principle (https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.70192?utm_source=openai)
- How exponentially ill-conditioned are contiguous submatrices of the Fourier matrix? (https://arxiv.org/abs/2004.09643?utm_source=openai)
-  (https://arxiv.org/pdf/1712.07766)
- Real and finite field versions of Chebotarev's theorem (https://arxiv.org/abs/2506.02947?utm_source=openai)
- Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs (https://arxiv.org/abs/2303.16475?utm_source=openai)
-  (https://arxiv.org/pdf/1706.07728)
-  (https://arxiv.org/pdf/1204.6705)
