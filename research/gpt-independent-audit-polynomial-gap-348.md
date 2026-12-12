# R348 independent audit by GPT Astra 6.3: the polynomial-rate report (PG-A and PG-T)

Auditor: GPT Astra 6.3 (gpt-6.3-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator (brain generation 12) through .paley-local/openai_research.py on 2026-12-12 at the user's word ('The audit can be done by the GPT API's Astra.', English rendering, session b04f8911); prompt SHA-256 and inlined files in coordination/round-348-inflight.json. The auditor is the worker's own model, so its independence is weaker than that of a Claude audit, and it cannot run code: the numbers it discusses are the coordinator's replay, given in the brief. This is an agent audit. It is not an acceptance and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-348-gpt-audit-raw-output.md. The source list at its end, if any, is produced by the API from page fragments. Brief: coordination/missions/round-348/audit-348-gpt.brief.md.

---

# R348 independent audit: polynomial uncertainty for the Jacobi hole and the Paley compression

**Role and scope.** Independent agent audit of `research/gpt-polynomial-gap-348.md`, against the supplied sources and the mathematical obligations in `coordination/missions/round-348/gpt-polynomial-gap-348.brief.md` and `coordination/missions/round-348/gpt-polynomial-gap-348.md`. This is not human certification. I had no repository access and executed no code. I distinguish independent derivations, published inputs, and supplied finite evidence below.

**Overall verdict:** Accept the partial mathematical results with corrections. Neither PG-A nor PG-T is proved or refuted in its requested asymptotic form. The determinant obstruction is correct but much narrower in research significance than its prominence in the report suggests. The most substantial new result is the analysis of exact endpoint packets over square fields, which establishes strictness for the genuine \(D_+\) compression at all sufficiently large square orders, including nonprime square roots. It does not supply the missing prime-field input. I recommend stopping under the mission's decision rule, without using round 349.

There is an additional literature finding relevant to the evaluation of Theorem 5: the cited paper of Loukaki proves a substantially more useful nonprincipal-minor theorem than the report explains. It already gives a stronger qualitative injectivity range in that theorem's factorization class. It does not give the required conditioning.

Throughout, \(q\equiv1\pmod4\) is an odd prime power, \(r=\sqrt q\), \(n=(q-1)/2\), \(d=n/2\), and
\[
 \Delta_q=1-\lambda_{\max}(T_{D_+}).
\]
I use the unnormalized multiplicative Fourier transform and the signs in `research/fourier.md`. When a least eigenvalue is discussed, the relevant matrix has positive dimension; in particular \(D_+\) is empty at \(q=5\).

## 1. Known bounds first

### 1.1 The Gram matrix

For a nonempty \(E\subseteq\widehat Q\), write \(e=|E|\) and
\[
 A_E=d^{-1}F_{E,D_-}F_{E,D_-}^*.
\]
The trivial bounds are
\[
 0\preceq A_E\preceq 2I,\qquad
 \operatorname{tr}A_E=e,\qquad 0\le\lambda_{\min}(A_E)\le1.
\]
If \(e>d\), the least eigenvalue is zero. These follow from \(FF^*=nI\) and the cardinality \(d=n/2\).

The previous audit, `research/claude-independent-audit-route-selection-347.md`, Section 4.2, Proposition G, gives
\[
 \inf_{0\ne g\in\operatorname{ran}P_E}
 \frac{\|1_{D_-}g\|_2^2}{\|g\|_2^2}
 =\tfrac12\lambda_{\min}(A_E)
 =1-\|P_E1_S\|^2.
\]
This fixes the factor of two in all the arguments below. Using the conjugate character basis instead of the character basis does not change the Gram here, since \(D_-\) is inversion-invariant.

By `research/gpt-route-selection-347.md`, Section 4.6, Lemma 6,
\[
 (A_E)_{ij}=\frac{-1-rk(i-j)}n\quad(i\ne j),
 \qquad
 \lambda_{\min}(A_E)\ge 1-\frac{2(e-1)}{r-1}.
\]
The strict positivity range is exactly \(e<(r+1)/2\). In the same range, the recorded extension bound is
\[
 \mathcal L(E,a)\le 1+
 \frac{2e/(r-1)}{1-2(e-1)/(r-1)}.
\]
These statements hold over all the fields in question, not only primes.

At the requested width \(t=q^{-1/5}\), the previously recorded count, extended to all fields by the same Xi theorem, is
\[
 e=1+\frac{2(n-1)}{\pi}\arcsin t+O(q^{3/4})
   =(\pi^{-1}+o(1))q^{4/5}.
\]
Thus the coherence subtraction is \((2/\pi+o(1))q^{3/10}\), and the recorded lower bound collapses to the trivial zero. At squares the true least eigenvalue is zero, even at width zero.

**What the determinant gives.** The matrix in `research/gpt-route-selection-347.md`, Section 4.1, Lemmas 1 and 2, is the integer \(n\)-by-\(n\) cross-block \(C=rB\), not \(F_{E,D_-}\). At primes its rank modulo \(p\) and its complex rank are both \(n-1\). Its nonzero normalized singular values satisfy
\[
 \prod_{j\ne0}b_j\ge p^{-(n-1)/2}.
\]
The stronger factor \(n\) from the adjugate is already in the remark after R347 Lemma 2. All its cofactors are nonzero with the same absolute value. Neither rank nor this cofactor statement implies that an arbitrary smaller prescribed minor is nonzero. More importantly, the sampling matrix in PG-A is not such a minor.

For \(0<u<1\), the product gives
\[
 \#\{j\ne0:b_j\le u\}
 \le\frac{(n-1)\log p}{2\log(1/u)}.
\]
At \(u=p^{-1/5}\) the right side is \(5(n-1)/2\), worse than the trivial cardinality. At \(u=p^{-\lceil r\rceil}\) it is at most approximately \(r/4\). These are the limitations already identified in the R347 audit, Sections 4.1 and 5.

There is also a simple bound on the number of bad Gram eigenvalues already implicit in coherence, a distinction important to evaluating the novelty of R348:
\[
 \operatorname{tr}(A_E-I)^2
 \le e(e-1)\frac{(r+1)^2}{n^2}
 = \frac{4e(e-1)}{(r-1)^2}.
 \tag{A1}
\]
It gives \(O(p^{3/5})\) eigenvalues at most \(1/2\) at the requested width, without the new shift-correlation theorem. It does not give the new asymptotic coefficient.

### 1.2 The compression gap

The compression has trace zero and norm at most one. Thus \(0\le\Delta_q\le1\) whenever \(D_+\ne\varnothing\). More precisely, `research/claude-a2-spectral-edge-325.md`, Section 5, Theorem D, proves strictness at primes for every nonempty \(X\subseteq\mathbb F_p\) with \(|X|\le(p+1)/2\), at both ends of the spectrum. Proposition D1 gives for \(X=D_+\)
\[
 0<\sigma_{\min}(\Phi)^2\le\Delta_p\le
 2\sigma_{\min}(\Phi)^2,
 \qquad
 \Phi=U_{N\cup\{0\},D_+},
 \tag{A2}
\]
where \(U\) is the unitary additive Fourier matrix of order \(p\). For a unit vector the gap is \(2\tau_N+\tau_0\), whereas the squared norm through \(\Phi\) is \(\tau_N+\tau_0\). The theorem is qualitative. The prime-order Fourier theorem used there does not apply to the cyclic group \(Q\) of order \(n\).

At square orders, R325 Section 1 and Proposition E(b) give the trial-vector bound \(\Delta_q\le3/r\). They do not establish strictness for \(D_+\). The general strictness theorem for *all* small sets is false at squares; that is different from the statement for this particular set. For example, the difference of two distinct parallel additive subfield coset indicators is an exact \(+1\) eigenvector in the appropriate orientation, with support \(2r\), less than \((q+1)/2\) for large \(r\). Extending the subfield identity (1.1) to parallel translates proves this directly.

There was already an immediate exponential-rate consequence for \(\Delta_p\) of combining R347 Lemmas 1, 2 and 6 with the R347 audit Proposition G. In the notation of R347 Section 4.7, \(u=p^{-\alpha r}\), \(\alpha>1/2\) fixed, gives
\[
 \Delta_p\ \ge\
 \frac{1-1/(2\alpha)-o(1)}4p^{-2\alpha r}.
 \tag{A3}
\]
R348 Theorem 6 makes this consequence explicit and chooses the threshold optimally to leading order within that argument. It is new as a displayed bound for \(\Delta_p\) in the supplied record, not a new arithmetic mechanism.

### 1.3 The two theta comparisons are not compression estimates

`research/gpt-hoffman-strictness-200.md`, equation (5), with \(p>157^2\), gives
\[
 H_p-\theta_+(p)\ge
 \frac{n}{m+L}\left(1-\frac{158}{\sqrt p+1}\right)
 p^{-(D-1)/2},\qquad D=\varphi(n)/2,\quad m=n/2.
\]
Here \(L\) is the negative of the minimum eigenvalue of the \(D_-\) adjacency operator on \(Q\); the \(b_j\) in that paper are adjacency eigenvalues, not the singular multipliers of R347.

`research/gpt-route-selection-347.md`, Corollary 8, gives for sufficiently large eligible primes
\[
 \theta_+(p)\le
 (1-p^{-2\lceil\sqrt p\rceil}/12)(\sqrt p-1).
\]
These are respectively an additive gap below the optimized Hoffman value and a relative gap below the elementary Hoffman value. Neither formula is a lower bound for \(\Delta_p\), or for the Gram least eigenvalue.

**Correction to the framing of the previous record:** the phrase about exponentially small rates in the U(c) entry of `coordination/round-347.json` is potentially misleading. R200 (5) and R347 Corollary 8 do not themselves state rates for that entry's compression quantity. R348 Section 2.3 is right to distinguish them.

### 1.4 What is actually new relative to these bounds

| R348 claim | Status against the supplied record |
|---|---|
| (1)-(9), including the cofactor improvement to (6) | Restatement or elementary consequences of recorded results. |
| (10)-(12) | Standard elementary norm and alternant estimates; not a new quantitative uncertainty principle. |
| (13) | Useful explicit conditional Gram version of the norm calculation; new display, elementary method, no new nonsingularity. |
| Theorem 1, (14)-(17) | New uniform leading asymptotic for \(V_E\); the ingredient is the standard shift count, closely related to R343 Remark 4.9.2. |
| (18) at the level of the exponent \(3/5\) | Already follows from (A1); the asymptotic upper coefficient improves. |
| Theorem 2 and Corollary 3 | New scoped quantitative exclusion of one specific extraction procedure. |
| Proposition 4, (24)-(25) | Elementary consequences of the recorded square obstruction, the new moment and power means. |
| Theorem 5 | New application in this record; a stronger qualitative result follows from the cited Loukaki theorem. |
| Theorem 6 | New explicit compression rate using the R347 technique and audit Proposition G. |
| Theorem 7, corrected | Extension to all nonsquare orders; the non-reality argument is already described for primes in the R347 audit. |
| Lemmas 8-9 and Theorem 10 | Substantive new square-order structural analysis on this record. |
| Theorem 11 | New strictness and explicit exponential lower rates for the genuine square compression. |
| Theorem 12 | New improved square upper estimate, using the recorded row-sum input. |
| (67)-(69) | Proposition G and elementary right-inverse bounds; no new fixed-price theorem. |
| Controls (70)-(75) | Mixture of restatements and elementary refinements; no new prime conditioning result. |
| (76)-(79) | Equivalence or sufficient missing estimates, not solutions. |

"New" here means new against the supplied project record, not a claim of publication priority.

## 2. Cited inputs and independent literature check

### 2.1 Repository statements

I checked the following dependencies against the appended text, not the worker's descriptions alone.

- `research/fourier.md`, first paragraph, "Fourier formulas" and "Joint distribution on the even modes": the theta normalization, mask identity, conjugate lifts and the four distinct Gauss translates all agree with the report. At general prime powers one should not assume the particular prime-field sign \(G(\chi)=+\sqrt q\) for the standard additive character. The needed conjugacy and real-part conclusions instead follow from \(G(\chi)^2=q\), as in R343 Lemma Q(e). This is sufficient.
- `research/gpt-route-selection-347.md`, Sections 4.1, 4.2, 4.4, 4.6-4.9 and 5.1-5.4: the cross-block kernel, constants, coherence range, theta payment, fixed-width controls and moving-width count are used correctly. Proposition 3 there is written for an odd prime square root; its norm-polynomial argument extends to every odd prime-power square root. It is legitimate to make this extension, but it is an argument, not literally the quantifier of the old proposition.
- `research/claude-independent-audit-route-selection-347.md`, Sections 4.1-4.3, 5 and 8: Propositions G and P are correctly invoked, including the factor \(1/2\) in the sampling mass and the constant \(1/50\) in the polynomial consequence of R347 (35). The reported prime Gram values and quartic pair counts agree with Section 8 of that file.
- `research/gpt-hoffman-strictness-200.md`, (2), (4), (5): the real-part identity, adjacency normalization, strict cutoff and degree of the real cyclotomic field agree.
- `research/claude-a2-spectral-edge-325.md`, (0.1), (1.1), Sections 4-6: correct use of the additive operator and uncertainty principle. Theorem C is stated for all odd prime powers \(q\equiv1\pmod4\), \(q\ge101\), modulo (E1) and (E2). The sole row-sum conclusion needed in Theorem 12 follows from Lemma C2 and (E1); (E2) is unnecessary. Proposition E is a restriction on a particular trace approach to a fixed gap, not a theorem against every trace proof or against polynomial rates.
- `research/claude-scale-barrier-343.md`, Lemma Q, Theorem 1(a), Theorem 3, Section 4.7 and Remark 4.9.2: the distinction between the additive and multiplicative intervals, the quartic pair spectrum, the joint moment bound and the shift-count precedent are correct.
- `research/square-order-control.md`, first three sections: the subfield coset sums, annihilator size, endpoint values and progression construction agree. The actual extra square direction from the norm-one group is described in R347 Section 5.3 and its audit Section 4.3.
- `coordination/checkpoints/round-343.md`, `coordination/checkpoints/round-344.md`, `coordination/checkpoints/round-347.md`, and `research/claude-route-status-audit-332.md`, rows A4, A5, A10, B3, C24 and filters 1, 3, 4, 10, 13: these do not assert a general impossibility of density-scale estimates. They identify specific failures and the unproved obligations. R348 does not supersede those failures.

One important distinction is that the R325 claim that Theorem D fails at squares refers to the theorem's universal quantification over sets \(X\). It must not be read as a recorded proof that the specific compression to \(D_+\) has an exact eigenvalue 1. There is no conflict with the new square strictness theorem.

### 2.2 Published sources

The following checks concern the actual published or preprint claims, rather than the presence of a reference in the worker's source list.

**Xi. Correct.** Ping Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286, Theorem 1.1, states the interval discrepancy \(O(q^{-1/4})\), with denominator \(q-3\), for a fixed nontrivial multiplicative character and the other character outside the two exceptional values. The setting is a finite field, not only a prime field. Theorem 1.3 provides the relevant linear-in-degree moment estimate. For the quadratic fixed character the nonexceptional lifts number \(q-3=2(n-1)\); passing from lifts to \(Q\) divides the count by two. Both (5) and its field-general use are correct. ([arxiv.org](https://arxiv.org/pdf/1809.04286))

**Tao. Correct.** Terence Tao, *An uncertainty principle for cyclic groups of prime order*, Math. Res. Lett. 12 (2005), 121-127, arXiv:math/0308286, Theorem 1.1, Lemma 1.3 and Corollary 1.4. The support inequality and the invertibility of arbitrary square Fourier minors of prime order are exactly the qualitative statements required. There is no polynomial conditioning conclusion in those statements. ([arxiv.org](https://arxiv.org/pdf/math/0308286))

**Meshulam. Correct.** Roy Meshulam, *An uncertainty inequality for finite abelian groups*, European J. Combin. 27 (2006), 63-67, arXiv:math/0312407. For consecutive divisors \(d_1<d_2\) bracketing the support size \(k\), the lower bound on the other support is \(n(d_1+d_2-k)/(d_1d_2)\). This is an exact support bound, not quantitative sampling on a specified mask. ([arxiv.org](https://arxiv.org/pdf/math/0312407))

**Loukaki. Exists, but the report materially understates its applicability.** Maria Loukaki, *Chebotarev's theorem for cyclic groups of order \(pq\) and an uncertainty principle*, Bull. London Math. Soc. (2025), DOI 10.1112/blms.70192, Theorem A. If \(n=2\ell\), \(\ell\) an odd prime, and row and column sets have the same number of indices in each of the two parity classes, their square Fourier submatrix is nonsingular. This is explicitly a result about **nonprincipal** as well as principal minors. ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.70192))

The report's literal statement that principal-minor results do not make the rectangular matrix full spark is true, but does not convey this stronger applicable theorem. If \(h_0,h_1\) are the two parity counts for \(E\), it suffices that \(D_-\) contain at least \(h_i\) points in parity class \(i\). The two available counts are
\[
 d_i=\frac d2+O(r),
\]
by the order-two Fourier coefficient of \(1_{D_-}\). Hence every \(E\) of size at most \(p/8-O(\sqrt p)\), with adequate absolute slack, is injective. This is stronger than the worker's corrected \(p/16\) leading threshold. It is still not an Archimedean rate.

**Barnett. Correct with the usual size qualifications.** Alex H. Barnett, *How exponentially ill-conditioned are contiguous submatrices of the Fourier matrix?*, SIAM Rev. 64 (2022), arXiv:2004.09643, DOI 10.1137/20M1336837. The source gives a condition-number lower bound with exponential part
\[
 \exp\left(\tfrac\pi2(\min(a,b)-ab/N)\right)
\]
for cyclically contiguous \(a\)-by-\(b\) submatrices of the order-\(N\) Fourier matrix, up to algebraic factors. This is exponential ill-conditioning for fixed nontrivial shape parameters, not a quantitative statement about arbitrary specified subsets. I checked the author's stated result and the publication record, not the full proof. ([arxiv.org](https://arxiv.org/abs/2004.09643))

**Shah and Urschel. Correct.** Rikhav Shah and John Urschel, *On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices*, arXiv:2604.15135v3, Corollaries 1.2-1.3. The preprint exists; the supplied version number is right. Corollary 1.3 gives the uniform upper bound on \(\log\kappa\) with leading term \(2GN/\pi\) for arbitrary rows and cyclically contiguous columns. There is an improved logarithmic term when both sets are contiguous. The sharp square calculation and the direction of the inequality are as stated. ([arxiv.org](https://arxiv.org/abs/2604.15135))

**Marcus, Spielman and Srivastava. Correct with an attribution qualification.** *Interlacing Families III: Sharper Restricted Invertibility Estimates*, arXiv:1712.07766, Theorem 1.1, gives exactly
\[
 \sigma_{\min}(B_S)^2\ge
 (1-\sqrt{k/\operatorname{srank}(B)})^2\|B\|_F^2/m
\]
for an existing \(k\)-subset of columns when \(k\le\operatorname{srank}(B)\). In that paper Theorem 1.1 is explicitly credited to Spielman and Srivastava; the paper develops additional proofs and stronger results. The distinction between existence and the prescribed restriction is correct. The theorem by itself does not quantify "many" good choices; there are multiple choices in this Fourier application, for example by translating a single good frequency set. ([arxiv.org](https://arxiv.org/pdf/1712.07766))

**Emmrich and Kunis. Correct at the scope cited.** Tarek Emmrich and Stefan Kunis, *Real and finite field versions of Chebotarev's theorem*, arXiv:2506.02947v2. The source concerns real and finite-field versions of nonvanishing, with hypotheses on the characteristic in the finite-field results. The version notice records a correction to a nonprimitive case. R348 uses none of the stronger detailed variants, and correctly says that such nonvanishing is not an Archimedean conditioning bound. I checked the abstract and version qualifications, not all proofs. ([arxiv.org](https://arxiv.org/abs/2506.02947))

**Kunisky. Correct.** Dmitriy Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Conjecture 1.9, Theorem 1.18, Section 7. The conjecture is about the minimum adjacency eigenvalue in each localization degree. At degree two it predicts the normalized adjacency edge \(-2\sqrt3\) in the \(8/\sqrt p\) normalization. Theorem 1.18 settles degree one, not degree two. Section 7 explicitly addresses the additional difficulty at the edge. Theorem 3.9, citing Katz, gives the joint Gauss monomial estimate needed in (72), with nonzero exponent vector understood and the trivial twists excluded. The four translates in this application are closed under inversion, and the exponent vector is \((a,-a,b,-b)\). ([arxiv.org](https://arxiv.org/pdf/2303.16475))

**Griffon. Correct, with a clarification of the precise valuation statement.** Richard Griffon, *Brauer-Siegel for Legendre curves*, arXiv:1706.07728, Section 3.2, equation (3.1), Lemma B, equation (4.7), and its proof in Section 4.2, equations (4.10)-(4.12). The letter \(n\) in that source denotes a residue index, not the group size of this audit. For clarity, write \(d'\) for its modulus, \(w\) for its residue index, \(P\) for the characteristic and \(|\mathbf w|\) for the orbit size under the base field cardinality. The Jacobi sum is taken with the multiplicative character defined by the corresponding Teichmuller exponent and the quadratic character of the orbit field. The index set excludes \(0\), and \(d'/2\) when the latter exists. The normalized valuation in Lemma B is
\[
 \frac{\operatorname{ord}_{\mathfrak p}J(w)}
 {\operatorname{ord}_P(q^{|\mathbf w|})}
 =
 \frac1{|\langle P\rangle_{d'}|}
 \sum_{\pi\in\langle P\rangle_{d'}}
 1_{(0,1/2]}\left(\left\{\frac{w\pi}{d'}\right\}\right),
 \tag{A4}
\]
with the chosen prime over \(P\). Equations (4.10)-(4.12) obtain this by passing to a splitting field, counting the fractional parts and removing repeated Frobenius periods. The formula is for all these nonexceptional indices, not just the indices with nonzero special-value factor. The latter restriction occurs in the separate Lemma A argument. ([arxiv.org](https://arxiv.org/pdf/1706.07728))

For R348 one sets \(d'=a\), takes the base field to have cardinality \(P^m\), and has orbit size one since \(a\mid P^m-1\). The order-\(a\) characters are reached by unit indices, and all their conjugates are reached by varying the unit. The half-interval has no endpoint ambiguity for \(a>2\) and unit indices. Thus (38) really follows. The worker has not used a valuation formula outside its stated character class.

**Pomerance and Ulmer. Correct.** Carl Pomerance and Douglas Ulmer, *On balanced subgroups of the multiplicative group*, in *Number Theory and Related Fields*, Springer Proceedings in Mathematics & Statistics 43 (2013), 253-270, arXiv:1204.6705, Theorem 3.2. In addition to the two ordinary possibilities, the exceptions are \(a=24\) with \(h=17,19\), and \(a=60\) with \(h=41,49\) modulo the respective modulus. The theorem is exactly for subgroups of order two. Theorem 3.1 permits an unspecified bound depending on a fixed group order, not the uniform growing-degree assertion of R348 Lemma 8. ([arxiv.org](https://arxiv.org/pdf/1204.6705))

**Lidl and Niederreiter. Correct.** Rudolf Lidl and Harald Niederreiter, *Finite Fields*, second edition (1997), Theorem 5.41, pp. 225-226. The theorem is stated with a nontrivial character of order \(m\), a monic polynomial of positive degree that is not an \(m\)-th power, \(d'\) distinct roots in its splitting field, and a nonzero scalar multiplier; the bound is \((d'-1)\sqrt q\). Dividing by the leading coefficient and including it in the scalar gives exactly the applications to squarefree cubics here. I checked the theorem text in a digitized copy. ([djvu.online](https://djvu.online/file/2xcgvSoQJrUVr))

**Indirect inputs.** I checked the stated Katz estimate through Kunisky's theorem, not the complete original Katz monograph. I treat the R325 row-sum estimate at its recorded status, proved modulo the cited (E1), rather than claiming an independent review of the full sheaf-theoretic background. Those qualifications do not affect the elementary packet argument in Theorems 10-11.

**Reference verdict:** I found no nonexistent central reference and no false assertion that a cited quantitative uncertainty theorem proves the target. The meaningful omission is the nonprincipal content of Loukaki Theorem A.

### 2.3 Independent search

I searched separately for quantitative Chebotarev bounds on prime Fourier minors, stability versions of the prime cyclic uncertainty principle, least singular values for prescribed Fourier submatrices, and the degree-two Paley localization edge.

The results I found concerned exact support or nonsingularity, finite-field analogues, restricted invertibility with selected subsets, or Vandermonde/contiguous and separated-node problems. The recent nonuniform Fourier estimates I found also work with additional geometry, not an arbitrary prescribed pair of the type here. The prime-order statement for all pairs at the densities of (A2) would in fact be false with a polynomial rate, by interval concentration. This does not settle the particular Paley pair. ([arxiv.org](https://arxiv.org/pdf/math/0308286))

I found no theorem proving PG-A, PG-T, or the all-prime estimate on the specific pair of (A2). This is a limited search finding, not a proof that no such theorem exists.

## 3. PG-A: independent proof checks

### 3.1 Section 2.5, equations (10)-(13)

**Verdict: correct.**

Let \(M\) be an unnormalized \(h\)-by-\(h\) minor of the order-\(v\) Fourier matrix with nonzero determinant. Its determinant is an algebraic integer in \(\mathbb Q(\zeta_v)\). Each of the \(\varphi(v)\) conjugates is a determinant with entries of modulus one, hence has absolute value at most \(h^{h/2}\). Taking the product of the conjugates gives (10):
\[
 |\det M|\ge h^{-h(\varphi(v)-1)/2}.
\]
Since each singular value of \(v^{-1/2}M\) is at most one,
\[
 \sigma_{\min}(v^{-1/2}M)
 \ge |\det(v^{-1/2}M)|
 \ge v^{-h/2}h^{-h(\varphi(v)-1)/2}.
\]
This is precisely (11).

For \(v=p\) prime, the integer alternant in the row variables is divisible in the polynomial ring over \(\mathbb Z\) by the product of row-variable differences. Each difference of distinct \(p\)-th roots is a root of unity times \(1-\zeta_p^a\) with \(a\ne0\), of absolute norm \(p\). Thus the determinant norm is divisible by \(p^{h(h-1)/2}\) and is nonzero, so the same Hadamard argument gives
\[
 |\det M|\ge p^{h(h-1)/2}h^{-h(p-2)/2}.
\]
The exponent \(p-2\) counts the other embeddings. There is no missing normalization in (12).

For the Gram, the entries of \(dA_E\) are
\[
 c(i-j)=\sum_{x\in D_-}(i-j)(x).
\]
They are cyclotomic integers, and inversion-invariance makes each real. For \(n>2\) they therefore lie in the real cyclotomic field of degree \(D=\varphi(n)/2\). An automorphism with unit exponent \(a\) replaces \(c(i-j)\) by \(c(ai-aj)\). This is the Gram with row set \(aE\), up to a harmless reindexing. Thus every conjugate of \(\det(dA_E)\) is \(d^e\det A_{aE}\); each is between zero and \(d^e\), by positivity and the unit diagonal of the normalized Gram. If the determinant is nonzero, none of its conjugates is zero.

It follows that
\[
 1\le N(\det(dA_E))\le d^{eD}\det A_E,
\]
which proves the exponent \(eD\), not \(e(D-1)\). The latter would miss the normalization of the distinguished embedding. For the other eigenvalues the bound
\[
 \prod_{i=2}^e\lambda_i
 \le(e/(e-1))^{e-1}\le\exp(1)
\]
uses only their sum being at most \(e\). This proves (13), including its factor \(\exp(-1)\). The case \(e=1\) is immediate.

The estimate is conditional. Its exponent at \(e\asymp p^{4/5}\) is \(O(p^{9/5}\log p)\), potentially of that order. It does not imply PG-A, even conditional on nonsingularity.

A useful extra observation for the table of controls: for any sampling mask of size \(d\), even without inversion-invariance, \(\det(dA_E)\) is a real cyclotomic integer because the Gram is Hermitian, and conjugation still takes determinants to Gram determinants. Thus the real-subfield determinant argument can be used more generally than the report needs. The individual entries need not be real for that extension.

### 3.2 Theorem 1: exact second moment

**Verdict: correct. The leading coefficient is new on record; the bad-direction exponent alone is not.**

Set \(Z_E(u)=\sum_{j\in E}j(u)\). Expanding the square on the left of (16) gives
\[
 \begin{aligned}
 \sum_{i,j\in E}|c(i-j)|^2
 &=\sum_{x,y\in D_-}\sum_{i,j\in E}
       i(x/y)\overline{j(x/y)}\\
 &=\sum_{u\in Q}N(u)|Z_E(u)|^2,
 \end{aligned}
\]
where \(N(u)=|D_-\cap uD_-|\). This establishes (16); no diagonal term has been lost.

For \(u\ne1\), an exact helpful version of the shift computation is
\[
 N(u)=\frac n4+\frac{1}{4}\sum_{x\in Q}s(x)s(x/u)
                  +\frac{s(u)}2.
 \tag{A5}
\]
Indeed, inserting \(2\,1_{D_-}=1-s-\delta_1\), the two linear sums contribute \(+2\), the two delta subtractions contribute \(-2\), the two mixed delta-sign terms give \(2s(u)\), and the double-delta term vanishes. This also checks the worker's looser exceptional-point treatment.

For \(u\in Q\setminus\{1\}\), the quadratic-character correlation is
\[
 \begin{aligned}
 C(u)&=\sum_{x\in Q}s(x)s(x/u)\\
 &=\tfrac12\sum_{x\ne0}\chi((1-x)(1-x/u))\\
 &\qquad+\tfrac12\sum_x\chi(x(1-x)(1-x/u)).
 \end{aligned}
\]
The complete quadratic sum is \(-1\): its leading coefficient \(1/u\) is a square and the roots are distinct. Removing \(x=0\) gives \(-2\). The cubic has three distinct roots \(0,1,u\), so its sum is bounded by \(2r\). Consequently
\[
 C(u)=-1+O(r),\qquad |C(u)+1|\le r,
\]
and (A5) gives the explicit bound
\[
 |N(u)-n/4|\le r/4+3/4.
 \tag{A6}
\]
The worker's \(r/4+3\) is safe.

Now \(N(1)=d,\ |Z_E(1)|^2=e^2,\ \sum_Q |Z_E|^2=ne\). Therefore
\[
 \begin{aligned}
 \operatorname{tr}A_E^2
 &=d^{-2}\bigl(de^2+(n/4)(ne-e^2)+O(rne)\bigr)\\
 &= e+e^2/n+O(e/r).
 \end{aligned}
\]
Subtracting \(e\) gives (14), in fact without needing the second error term. An explicit version is
\[
 \left|V_E-\frac{e^2}{n}\right|
 \le\frac{r+3}{n^2}(ne-e^2).
 \tag{A7}
\]
This holds for every \(E\), including \(e=0\), without a Jacobi selection rule. Applying (5) gives
\[
 \frac{e^2}{n}=(2/\pi^2+o(1))q^{3/5},
 \qquad e/r=O(q^{3/10}),
\]
so (15) and the constant \(2/\pi^2\) are correct.

**Random-mask comparison, point (b).** If the sampling mask \(D\) is a uniform random \(d\)-subset of a group of size \(n\), then for any fixed \(i\ne j\),
\[
 \mathbb E\left|\sum_{x\in D}(i-j)(x)\right|^2
 =d-\frac{d(d-1)}{n-1}
 =\frac{d(n-d)}{n-1}.
\]
Hence at \(d=n/2\),
\[
 \mathbb E V_E=\frac{e(e-1)}{n-1}
 =\frac{e^2}{n}-\frac{e(n-e)}{n(n-1)}.
 \tag{A8}
\]
The leading value is the same. The genuine mask enters the new theorem through its uniform nonidentity shift correlations (17), obtained by Weil. A random-mask expectation is not a uniform statement about all placements for one fixed mask; the latter is what (14) supplies.

By summing squared deviations, (18) follows for \(0\le a<1\). At \(a=1/2\) its upper bound is \(4V_E\), hence
\[
 \#\{\lambda_i\le1/2\}
 \le(8/\pi^2+o(1))p^{3/5}.
\]
This is better than the trivial \(O(e)=O(p^{4/5})\) and proves that a vanishing fraction of the spectrum can be bad. But (A1) already gives the **same exponent**, with leading upper coefficient \(16/\pi^2\). The new leading moment and its resulting factor-two improvement are the correct novelty claim.

At the fixed widths of EH, let \(\alpha=2\arcsin(t)/\pi\). Then
\[
 e/n\to\alpha,\qquad V_E/e\to\alpha.
\]
The empirical distribution no longer follows to be a point mass at 1. Equation (18) gives an upper fraction \(\alpha/(1-a)^2+o(1)\) of bad directions, not their absence. For \(t=10^{-3}\) and \(a=1/2\), this is about \(0.00255\) of the hole. That remains a growing number of possible bad directions.

### 3.3 Theorem 2: the determinant upper bound

**Verdict: correct.**

The derivative in (21) is
\[
 \frac{d}{dx}\left(x-1-\frac{(x-1)^2}4-\log x\right)
  =-\frac{(x-1)(x-2)}{2x}.
\]
It is negative on \((0,1)\), positive on \((1,2)\), so the minimum occurs at 1 and has value zero. The contraction \(A_E\preceq2I\) follows by retaining all the columns in \(F_{E,D_-}\), not by any unproved statement on Fourier minors. The singular case is automatic. Otherwise summation over eigenvalues cancels the linear term, giving (19).

The stronger coefficient \(1-\log2\) mentioned in the report is valid as well. For example, writing \(y=x-1\),
\[
 \frac{x-1-\log x}{(x-1)^2}
 =\int_0^1\frac{t}{1+ty}\,dt
\]
is decreasing in \(y\in(-1,1]\), with minimum \(1-\log2\). Thus
\[
 \log\det A_E\le -(1-\log2)V_E.
 \tag{A9}
\]
The displayed coefficient \(1/(2\pi^2)\) in (20) is exactly \((1/4)(2/\pi^2)\). It is not claimed optimal. With (A9) one can replace it by \(2(1-\log2)/\pi^2\).

### 3.4 Corollary 3: what is and is not barred

**Verdict: correct as a narrowly specified method barrier. Its scope should be preserved literally.**

The excluded class is a lower bound
\[
 \lambda_{\min}(A_E)\ \ge\ L_E/U_E
\]
where \(L_E\le\det A_E\) is any valid nonnegative lower bound for the **normalized, unpreconditioned full Gram determinant**, and \(U_E\) is an upper bound for the other eigenvalue product obtained only from dimension and trace or ambient contraction. At the requested cardinality any such upper bound valid from those data alone must be at least one (the identity matrix is compatible with the data). The direct AM-GM choice has value \((e/(e-1))^{e-1}\), and the contraction choice is \(2^{e-1}\).

Even if \(L_E\) is the true determinant, the resulting bound is at most \(\exp(-\Omega(p^{3/5}))\). In particular it cannot establish \(\exp(-p^{1/2-\delta})\) for any fixed \(\delta>0\). This is a genuine quantitative obstruction to the specified computation, even assuming a perfect determinant oracle.

It is not a barrier to any of the following:

1. A relative cofactor, inverse-trace, or complementary-minor estimate.
2. Estimating the product of the other eigenvalues to sufficient relative precision, retaining their own bulk determinant loss.
3. Preconditioning that changes the determinant loss with a rigorously controlled effect on the least eigenvalue.
4. A bound on the resolvent or individual approximate kernel directions.
5. Direct arithmetic or analytic control of the entries of the inverse acting on specified right-hand sides.
6. The full cross-block singular-value product of R347 followed by a **count** of exceptional modes and interpolation.

**Point (a), the significance of the barrier.** An abstract spectrum with half its eigenvalues \(1+\epsilon\) and half \(1-\epsilon\), where \(\epsilon^2\asymp e/n\), has \(\lambda_{\min}\to1\) but determinant \(\exp(-\Theta(e^2/n))\). It can also be realized by unit-diagonal \(2\)-by-\(2\) diagonal blocks. The determinant loss by itself is thus an ordinary bulk effect, not evidence of a near-kernel.

R348 (13), if used as the final extraction argument, is in the barred class. R347 Lemma 2 is not: it concerns a different determinant-like product and uses it to bound a tail count, not to estimate the least eigenvalue of \(A_t\) by its determinant. R347 Section 4.9, (26)-(27), asks about \(RA^{-1}z_a\), not a lower bound on the absolute Gram determinant. R347 (35) is a full extension feasibility assertion and is not in the excluded class. Theorem 6 of R348 is also outside it.

The corollary is more than a qualitative warning because it identifies the actual exponent loss for the actual size of hole, uniformly in the hole. But I find **no live route in `coordination/round-347.json` whose remaining obligation was being attacked by this exact absolute determinant extraction**. In particular the result does not close off the R347 construction, U(c), EH, or general methods for PG-A. It merits a scoped note, not a declaration that determinant methods in general are exhausted.

### 3.5 Proposition 4 and equations (24)-(25)

**Verdict: correct, with a minor logical wording correction to (24).**

The square example satisfies all the numerical constraints in (23). The convex perturbation
\[
 A'=(1-\epsilon)A+\epsilon I
\]
retains the diagonal and the off-diagonal bound, lies between \(0\) and \(2I\), and has least eigenvalue exactly \(\epsilon\) if \(A\) has least eigenvalue zero. Its centered second moment is \((1-\epsilon)^2V_E\). Taking any sufficiently small \(\epsilon=o(1)\) retains the leading asymptotic. The perturbed matrix is an abstract model, not a genuine prime Gram; the report correctly distinguishes these statements.

For the direct even-trace estimate,
\[
 \|I-A_E\|\le
 \bigl(\operatorname{tr}(I-A_E)^{2h}\bigr)^{1/(2h)}.
\]
A bound of the form (24) is sufficient for strict two-sided control via this inequality. If the desired conclusion is non-strict, the corresponding non-strict inequality suffices. It is **not** a necessary condition for a good two-sided spectral bound itself. Numerous well-conditioned matrices have larger unnormalized trace powers than the desired right side. Read "necessary" in the report as referring only to the unmodified trace-extraction step.

Power means on the nonnegative numbers \((1-\lambda_i)^2\) give
\[
 \operatorname{tr}(I-A_E)^{2h}
 \ge e(V_E/e)^h
 =\left(\frac{2^h}{\pi^{h+1}}+o(1)\right)
   q^{(4-h)/5}
 \tag{A10}
\]
for fixed \(h\) at the specified size. This rules out \(h=1,2,3\) for the indicated extraction. At \(h=4\) the lower constant \(16/\pi^5\) is less than one; the calculation does not rule out \(h\ge4\).

Every square control has an exact zero, so the trace is at least one at every degree for that Gram. It follows that a field-general estimate which actually makes the trace less than one there is impossible. This is not an argument against every prime-specific high-moment method. It also does not turn R325 Proposition E into a barrier to ordinary polynomial PG-T.

### 3.6 Theorem 5: CRT injectivity and the rate

**Verdict: correct with a density correction in the worker's proof; the stronger density originally written is independently recoverable. The statement comparing the rates needs qualification.**

For \(p=4\ell+1\) with \(\ell\) an odd prime, \(n=2\ell\) and \(d=\ell\). In the cyclic group \(Q\) the element \(-1\) is the element of order two, hence maps to \((1,0)\) under CRT. Thus
\[
 m=\#\{\{x,-x\}\subseteq D_-\}
 =\tfrac12 N(-1)=\frac n8+O(r)
 =\frac{p-1}{16}+O(\sqrt p).
\]
Equation (29) is right. It counts unordered pairs, not points. It gives a threshold with leading coefficient \(1/16\) for the argument \(e\le m\), not \(1/8\).

For \(g\) with frequency support of size \(e\), write
\[
 g(a,b)=g_0(b)+(-1)^ag_1(b).
\]
If \(h_i\) denotes its number of available frequencies in parity class \(i\), then \(h_0+h_1=e\), or at most \(e\) if some coefficients vanish. Both components vanish at the \(m\) complete spatial pairs if \(g|_{D_-}=0\). Tao's theorem on \(\mathbb Z/\ell\mathbb Z\) gives at most \(h_i-1\) zeros for a nonzero component, so \(e\le m\) suffices. This proves (26) and (27) as used.

Two precision corrections matter:

- The mere formula \(m=p/16+O(\sqrt p)\) does not imply \(m\ge p/16\) without slack. Thus the literal assertion "every \(e\le p/16\)" does not follow from (29) alone.
- One can **strengthen the elementary argument**. At least one \(h_i\le e/2\). When \(e\le2m\), this component vanishes by Tao. The other then vanishes at every projected spatial point represented in \(D_-\), of which there are \(d-m\). Consequently
\[
 e\le\min(2m,d-m)
 \quad\Longrightarrow\quad \lambda_{\min}(A_E)>0.
 \tag{A11}
\]
Since \(2m=p/8+O(r)\) and \(d-m=3p/16+O(r)\), this proves injectivity through \(p/8-O(r)\), with adequate slack, for every sufficiently large prime in the factorization class. In particular it proves the literal \(e\le p/16\) assertion for those primes.

Independently, Loukaki Theorem A, as checked in Section 2, gives another proof of the \(p/8-O(r)\) range by matching parity counts of \(E\) with a subset of \(D_-\). Thus the worker's original \(1/8\) leading range is true with the indicated slack; **the worker's written proof as given only establishes its corrected \(1/16\) leading range.** The added argument and literature application should not be attributed to the original proof.

For the rate in (28), \(D=\varphi(2\ell)/2=(\ell-1)/2\) and \(d=\ell\), so
\[
 \lambda_{\min}(A_E)\ge
 \exp(-1)\ell^{-e(\ell-1)/2}.
\]
This is immediate from (13) once injectivity is known, also in the improved range (A11).

For (30) the use of (12) in the factor of order \(\ell\), normalized by \(\ell^{-1/2}\), gives
\[
 s_i\ge\ell^{-h_i/2}\ell^{h_i(h_i-1)/2}
                   h_i^{-h_i(\ell-2)/2}.
\]
On a pair of spatial points, the squared masses add to \(2(|g_0|^2+|g_1|^2)\), and the same identity holds when summing over the full group. Thus, provided each \(h_i\le m\) as in the original application, the mass fraction on complete pairs is at least \(\min_i s_i^2\) over nonempty components. The factor two in the resulting Gram bound is right.

**Rate correction:** the assertion that (30) is a "somewhat better rate than (28)" is not uniformly correct for the **Gram** lower bound. In the unbalanced case \(h_0=e,h_1=0\) at \(e\asymp p^{4/5}\),
\[
 \log(2s_0^2)=-(4/5+o(1))e\ell\log p
\]
for the displayed lower estimate, as compared with
\[
 - (1/2+o(1))e\ell\log p
\]
in (28). The former is weaker. For approximately balanced parities it can be better, with leading coefficient \(2/5\) instead of \(1/2\). The correct general statement is that both are valid, so one can take the better applicable estimate; (30) is not a uniform improvement. In particular (30) needs enough complete pairs for each component and is not automatically available in the full enlarged range (A11).

**Scale test, point (f).** This is a real qualitative sampling result above square-root scale for a restricted factorization of the group order and for the genuine mask. It is false as an unrestricted all-fields assertion, since sufficiently large squares have a kernel with \(e\asymp r\). But no large square has \(n=2\ell\) with \(\ell\) odd prime: \(q=r^2\equiv1\pmod8\), whereas \(4\ell+1\equiv5\pmod8\). The hypothesis excludes squares arithmetically before the proof begins. The method is really an order-factorization argument; it is not a general prime-versus-square distinction using the Paley mask. There is no assertion here that infinitely many primes \(4\ell+1\) with prime \(\ell\) exist.

Chebotarev on the prime factor proves exact nonvanishing. Its proof certainly permits the weak norm rates just given, and does not on its own furnish the requisite conditioning. For arbitrary Fourier sets on a prime factor the contiguous examples preclude a uniform polynomial statement at these sizes and densities. A stronger result for the particular projected Paley mask would require an additional quantitative input. The CRT proof has partial analogues when there is a small factor and a large prime cofactor and enough complete fibers, but gives no all-\(n\) theorem of the required size. For a composite remaining factor, the prime support-zero theorem cannot simply be repeated.

At fixed width \(10^{-3}\) the true hole is much smaller than the leading \(p/16\) threshold. Theorem 5 thus gives feasibility of the exact interpolation equations on these orders, for every mark, not the bounded Fourier price. The available price bound from (69) is enormous. This is not EH even on that arithmetic class.

### 3.7 Section 3.5: diagnostic identity

**Verdict: correct.**

Since \(A_E\) is Hermitian with diagonal one,
\[
 V_E=\sum_{i\ne j}|(A_E)_{ij}|^2
 =\frac1{n^2}\sum_{i\ne j}(1+rk(i-j))^2.
\]
This is (31). The diagnostic constructs the correct matrix if \(k\) is supplied with the stated normalization. Numerical symmetrization is harmless for binary64 diagnostics; detecting a tiny positive rather than a zero eigenvalue in a singular example is not a certificate. The table's main-term substitutions are not claimed as exact determinant bounds. I check them against the replay in Section 7.

## 4. PG-T: independent proof checks

### 4.1 Theorem 6

**Verdict: correct, including the leading constant 1 in (33).**

Take
\[
 L>(n-1)/(r-1),\quad
 m=\lfloor(n-1)/(2L)\rfloor,\quad
 \rho=2m/(r-1).
\]
Then \(\rho<1\), and (7) shows that \(E_{p^{-L}}\) has size at most \(m+1\), including the constant. The Gram is bounded below by \(1-\rho\). For a unit \(f\) supported on \(D_+\subseteq S\), Proposition G gives
\[
 \frac1n\sum_{j\notin E_{p^{-L}}}|\widehat f(j)|^2
 \ge(1-\rho)/2.
\]
Outside the hole \(j\ne0\) and \(1-k(j)\ge b_j^2/2>p^{-2L}/2\). The multiplicative diagonalization gives exactly (32):
\[
 \Delta_p\ge (1-\rho)p^{-2L}/4.
\]
For the displayed choice \(L=L_0+1\), \(L_0=(n-1)/(r-1)\),
\[
 2L=r+3-\frac2{r-1},\qquad
 1-\rho\ge1-\frac{L_0}{L_0+1}=\frac1{L_0+1}.
\]
Thus the prefactor contributes only \(O(\log p)\) to the logarithmic loss and
\[
 \log\Delta_p\ge-(1+o(1))r\log p.
\]
No rounding uncertainty affects the leading constant.

This uses precisely the R347 determinant count and coherence at just below \(r/2\) nonconstant modes, rather than the safer \(r/4\) in R347 Theorem 7. The improvement concerns the choice of threshold for a different conclusion. It does not act at the requested \(p^{4/5}\) number of modes.

### 4.2 Theorem 7: nonsquare prime powers and the withdrawn claim

**Verdict: (35), (36) in its useful range and (37) are correct. There is a gap in the attempted proof of (34), correctly identified and withdrawn by the worker.**

Let \(q=P^m\) with \(m\) odd. For \(j\ne0\),
\[
 a_j=rk(j)=\sum_{x\in Q}s(x)j(x)
\]
is a real algebraic integer in \(\mathbb Q(\zeta_n)\). Equality \(a_j^2=q\) would place \(\sqrt P\) in that field. Since \(P\nmid n\), the cyclotomic field is unramified at \(P\). The real quadratic field \(\mathbb Q(\sqrt P)\) is ramified at \(P\), impossible for a subfield. Thus \(q-a_j^2>0\).

The multiset of \(a_j\) for \(j\ne0\) is permuted by Galois, so \(H(X)=\prod_{j\ne0}(X-a_j)\) has integer coefficients. The values \(H(r)\) and \(H(-r)\) are conjugate algebraic integers in \(\mathbb Q(\sqrt P)\), with nonzero integer product. In fact
\[
 H(r)H(-r)=(-1)^{n-1}\prod_{j\ne0}(q-a_j^2).
\]
The sign is immaterial but the absolute value is the positive product. Dividing by \(q^{n-1}\) gives (35). This same product follows from the general rank version of the cross-block Cauchy-Binet argument once non-reality is established.

For \(0<v<1/2\), any \(j\) with \(1-k(j)\le v\) satisfies \(1-k(j)^2\le2v\). Since the other factors are at most one,
\[
 q^{-(n-1)}
 \le(2v)^{\#\{j\ne0:1-k(j)\le v\}},
\]
giving (36). The range \(0<v<1/2\) should be specified; the displayed logarithmic upper bound is not a valid positive count bound beyond it.

For the two-sided \(b\)-threshold the same product gives \(\#\{j\ne0:b_j\le q^{-L}\}\le(n-1)/(2L)\). Running Theorem 6 proves uniformly
\[
 \boxed{\Delta_q\ge
 \exp(-(1+o(1))\sqrt q\log q)}
\]
over nonsquare prime powers in the question.

The pairing \(j\leftrightarrow-j\) removes duplicate factors from a norm, but the number of small frequencies must likewise be counted in pairs. There is no net factor-two improvement. Nor may one assume that small values of \(1-k\) account for only half the product loss of \(1-k^2\). No such statement follows from Galois symmetry here.

**Correction to Section 1 and (34):** replace \(1/2+o(1)\) by \(1+o(1)\) in the exponent. The original inequality with \(1/2\) is *unproved*, not shown mathematically false. Its claim to have been proved is false. The final `## Verdict` is the correct one. Nothing in Lemmas 8-9, Theorems 10-12, Sections 4.6, 5 or 6 uses the withdrawn constant.

There is a second qualification to the prose after (37). The statement that one can improve the leading constant via the second moment is not established by the displayed error bound. For \(e=cr\), (A7) gives approximately \(V_E\le 2c^2+2c+o(1)\), which does not push the elementary condition \(V_E<1\) beyond the coherence threshold \(c=1/2\). Indeed the sufficient constant from this estimate is smaller. A uniform improvement from just these data is not demonstrated. The worker subsequently disclaims a specified improvement; I would omit the initial affirmative sentence as well.

### 4.3 Lemma 8: classification at large character order

**Verdict: correct. This is a genuine new argument, not an application of a fixed-order subgroup classification outside its range.**

Let \(q=P^{2h}\), \(r=P^h\), and \(a>q^{2/5}\) divide \(q-1\). The character of order \(a\) and its product with the quadratic character are nontrivial. By (A4), \(J(\psi,\chi)=\pm r\) forces, for every unit \(v\bmod a\),
\[
 \sum_{i=0}^{2h-1}S(vP^i/a)=0,\qquad
 S(y)=\operatorname{sign}\sin(2\pi y).
 \tag{A12}
\]
All conjugates have valuation \(h\), and the size of a Frobenius orbit divides \(2h\). This proves (38) with the correct repeated-orbit multiplicity. The possible half-interval convention at a discontinuity is irrelevant since \(a>2\).

For a uniform unit \(v\bmod a\), the primitive-root average is
\[
 R_a(c)=\frac{\mu(a/\gcd(a,c))}{\varphi(a/\gcd(a,c))}.
\]
This follows by projecting the unit group onto the units of the appropriate quotient and summing primitive roots.

Multiplication of (A12) by \(\sin(2\pi v/a)\) and the substitution \(v\mapsto P^{-i}v\) initially give sines of \(P^{-i}v/a\). The summation in \(i\) replaces \(P^{-i}\) by \(P^i\) because \(P^{2h}=1\bmod a\). This justifies (41).

For the Fejer approximation, its kernel is nonnegative with unit integral and at distance at least \(\eta\) from the origin has integrated tail \(O(1/(B\eta))\). This follows from the bound \((B\sin^2(\pi y))^{-1}\) and integration. With \(\eta=B^{-1/2}\), away from the two discontinuities the square-wave approximation has error \(O(B^{-1/2})\). On the exceptional arcs the error is at most two. The number of all residues there is \(O(a/\sqrt B+1)\). The fraction among the units is bounded by
\[
 O\left(\frac{\log q}{\sqrt B}+\frac{\log q}{a}\right),
\]
using \(a/\varphi(a)\le1+\omega(a)\le1+\log_2 a\), as established by the worker's telescoping argument. With \(B=\lceil(\log q)^8\rceil\), multiplication by \(m=2h\le\log_3 q\) still gives \(o(1)\), uniformly. The sine series and product-to-sum formula produce the factor \(2/\pi\) and the difference of Ramanujan averages in (42).

For the gcd estimate it is useful to separate the cases explicitly, writing \(c=\gcd(a,P^i\pm b)\), \(1\le b<B\) odd.

- If \(0\le i\le m/3\), then \(c\) divides \(P^i\pm b\), of size at most \(2Bq^{1/3}\) unless it is zero. Zero requires \(b=P^i\) and the minus sign.
- If \(2m/3\le i<m\), multiply the congruence by \(P^{m-i}\). The result divides \(1\pm bP^{m-i}\), of size at most \(2Bq^{1/3}\). The difference cannot vanish since \(m-i>0\).
- In the intervening region write \(i=h+s\) with \(|s|<m/6\). Squaring uses \(P^{2h}=1\bmod a\). If \(s\ge0\), \(c\mid P^{2s}-b^2\); if \(s<0\), \(c\mid1-b^2P^{-2s}\). These have magnitude at most \(2B^2q^{1/3}\), except when \(s\ge0\) and \(b=P^s\).

This includes \(i=0,h\) by the same formulas. The only exceptional index pairs are exactly (43). Counting both signs of the second family's original congruence is appropriate, even when one of them has small gcd. For all other terms
\[
 a/c\ge q^{1/15}/(2B^2),\qquad
 |R_a(P^i\pm b)|=O(q^{-1/15}B^2\log q).
\]
The \(m\) summations and harmonic sum over \(b<B\) do not threaten the negative power of \(q\). For large \(q\), \(P^s<B\) implies \(s/m\le\log B/\log q=o(1)\), so the two exceptional families have the required ranges and are disjoint.

At \(i=s,b=P^s\), the Ramanujan difference is \(1-R_a(2)\); at \(i=h+s,b=P^s\) it is \(R_a(r-1)-R_a(r+1)\). Multiplication by \(P^s\) preserves a unit average. This verifies (44). Its first factor is at least \(1-1/B\); \(R_a(2)=o(1)\). This proves (45).

Finally put \(u_\pm=a/\gcd(a,r\pm1)\), with the obvious matching of signs. The product of the two gcds is at most \(2a\) by the lcm/gcd identity, so \(u_-u_+\ge a/2\). At least one of the two denominators is uniformly large, and its Ramanujan average is \(o(1)\). The other must tend to \(1\) or \(-1\) with the appropriate sign. Only arguments of order 1 and 2 give the required values, since \(|\mu(u)/\varphi(u)|\le1/2\) for \(u>2\). Thus either \(u_+=1\), or \(u_-=2\). The former is \(r\equiv-1\bmod a\). The latter makes \(r-1\) a multiple of \(a/2\) but not \(a\), so \(r\equiv1+a/2\bmod a\); odd \(r\) forces \(4\mid a\). This proves (39).

The cutoff generalizes to every fixed exponent strictly greater than \(1/3\); the restriction below \(1/2\) is needed for the desired small remainder in the next lemma. All estimates above are effective, though the asymptotic threshold from this proof is not numerically optimized.

### 4.4 Lemma 9: spatial packets

**Verdict: correct.**

Write \(Z=\mathbb F_r^\times\), \(Y=\ker N_{\mathbb F_q/\mathbb F_r}\). Both are subgroups of \(Q\): their orders \(r-1,r+1\) divide \(n\). The sets
\[
 \mathcal A=Z^\perp,\qquad
 \mathcal B=\{j:j|_Y=\xi\}
\]
have sizes \((r+1)/2,(r-1)/2\). The latter is a character coset since characters of the subgroup extend to the cyclic group.

For \(j\ne0\) in \(E_0\), its lift \(\psi\) has \(\operatorname{Re}J(\psi,\chi)=\pm r\), while \(|J|=r\), hence \(J=\pm r\). If the order \(a\) is large, Lemma 8 applies. When \(a\mid r+1\), \(\psi\) is trivial on \(Z\), generated by the \((r+1)\)-st power of a generator of \(\mathbb F_q^\times\). When \(r-1\equiv a/2\bmod a\), its value on a generator of \(Y\), the \((r-1)\)-st power, is \(-1\). This says the restriction to \(Y\) is exactly \(\xi\).

All other possible lifts number at most
\[
 \sum_{\substack{a\mid q-1\\a\le q^{2/5}}}\varphi(a)
 \le q^{2/5}\tau(q-1)=q^{2/5+o(1)}=o(r).
\]
This count may overcount but is a valid upper bound. The elementary divisor argument is effective for any fixed exponent slack. Together with the constant included in \(\mathcal A\) this proves (46).

It is also important that the support of \(z=1_Z/\sqrt{r-1}\) in frequency is **all** of \(\mathcal A\), and that \(\mathcal A\subseteq E_0\), not just the containment in (46). This is furnished by `research/square-order-control.md`, "The Fourier frequencies carrying the discrepancy", or by the independent coset calculation in the next proof. Thus the assertion about the exact kernel in Theorem 10 is justified.

### 4.5 Theorem 10: sampling all exact endpoint modes except the subfield line

**Verdict: correct, including the constant \(1/8\).**

It suffices to work on the span in (46) enlarged by any redundant packet characters, and then restrict back to \(V_0\). I use a calligraphic character set also for its spatial span when there is no ambiguity. Let \(W\) multiply by \(s\).

**First diagonal block.** The normalized coset indicators of \(Z\) are an orthonormal basis for the \(\mathcal A\)-space. On the subgroup itself the sum of \(s\) is \(r-2\); on every other \(Z\)-coset in \(Q\) it is \(-2\), by the nondegenerate quadratic norm polynomial with the zero parameter removed. Compression of \(W\) is diagonal in this basis. Removing the subgroup coset gives exactly
\[
 P_{\mathcal A'}WP_{\mathcal A'}=-\frac2{r-1}P_{\mathcal A'},
 \qquad \mathcal A'=\mathcal A\ominus\mathbb Cz.
\]
This proves (48) and also confirms the previously used subfield endpoint identity.

**Second diagonal block.** In the \(\mathcal B\)-space use normalized coset functions with the \(\xi\) weight. Their squared modulus is constant on each coset, so the compression eigenvalues are the averages in (49). A norm fiber has cardinality \(r+1\). For \(c=N(a)\ne0\), the number of elements of trace \(v\) and norm \(c\) in the extension is \(1-\chi_r(v^2-4c)\). This counts two conjugate roots of an irreducible quadratic, one repeated root, or no elements for a split quadratic with distinct roots. Using \(N(1-x)=1+c-v\), the unweighted linear sum vanishes and the remaining sum is exactly (50).

For \(c\ne1\), the cubic is squarefree since the extra root \(1+c\) makes the quadratic factor \((1-c)^2\). The bound is \(2\sqrt r\). For \(c=1\), the repeated factor can be deleted except at its root; the resulting linear character sum has magnitude at most one. Hence
\[
 \|P_{\mathcal B}WP_{\mathcal B}\|\le
 \frac{2\sqrt r}{r+1},
\]
which gives (51).

**Mixed block.** Here the worker's reasoning should not be replaced by the two separate diagonal estimates. Cosets of \(Z\) and \(Y\) intersect either in no points or in a pair \(\{x,-x\}\), because their intersection subgroup has order two. Each such pair appears exactly once in the matrix of coset intersections. In the chosen bases the modulus of the mixed entry is
\[
 \frac{|s(x)+\xi(-1)s(-x)|}{\sqrt{r^2-1}}.
\]
Thus its full squared Hilbert-Schmidt norm equals
\[
 \frac{n-1+\xi(-1)C(-1)}{r^2-1}
 =\frac12+O(r^{-1}),
\]
where \(C(-1)\) is the correlation computed in Section 3.2. There is no missing factor two: the cross terms in the unordered pair sum become the ordered correlation sum. This proves (53).

**Overlap.** The two character sets can intersect. In fact, \(ZY=Q\) because \(|Z||Y|/2=n\). Their restrictions are compatible exactly when \(\xi(-1)=1\), namely \(r\equiv3\pmod4\); if compatible, there is exactly one character in the intersection. For \(r\equiv1\pmod4\) the intersection is empty. Removing the intersection from \(\mathcal B\) gives the orthogonal subspace used in the report. Projecting or restricting an operator block does not increase its operator or Hilbert-Schmidt norm. Removing \(z\) from the full \(\mathcal A\)-space preserves orthogonality with the remaining \(\mathcal B'\)-space.

The norm of a Hermitian off-diagonal block matrix \(\left(\begin{smallmatrix}0&C\\C^*&0\end{smallmatrix}\right)\) is \(\|C\|\), not \(2\|C\|\). The two small diagonal norms and the Hilbert-Schmidt bound therefore give
\[
 \|PWP\|\le1/\sqrt2+o(1).
\]
The margin here would not survive an erroneous factor two.

**Remainder.** Delete characters already in the two packets from \(\mathcal R\). Each entry of \(W\) in the normalized character basis has modulus at most \(r/n\), including the trivial difference. The remaining diagonal block consequently has operator norm at most \(|\mathcal R|r/n=o(1)\). Its mixed block has Hilbert-Schmidt norm at most
\[
 (r/n)\sqrt{r|\mathcal R|}=o(1).
\]
Again orthogonal compression to remove \(z\) cannot increase it. This proves (55).

**Sampling and constant.** On a span of at most \(r+o(r)\) normalized characters the squared evaluation norm at \(1\) is at most \((r+o(r))/n=o(1)\). Thus on the complement of \(z\),
\[
 \begin{aligned}
 2\|1_{D_-}g\|^2
 &=\|g\|^2-\langle g,Wg\rangle-|g(1)|^2\\
 &\ge(1-1/\sqrt2-o(1))\|g\|^2.
 \end{aligned}
\]
Since \(1-1/\sqrt2>1/4\), for all sufficiently large \(r\) the lower mass fraction is at least \(1/8\). For a general \(g\) subtract its component along \(z\), which vanishes on \(D_-\). This gives (47) exactly. Because \(z\in V_0\), the kernel of restriction on \(V_0\) is precisely its line.

There is no hidden assumption in this proof that the two packets form the complete exact endpoint set. The extra small-order characters, when present, are included in the estimate. This is important numerically at \(r=43\).

### 4.6 Theorem 11: strictness and the lower rates at squares

**Verdict: correct, including \(C_1=2{,}000{,}001\).**

For an integer matrix \(C=rB\) of complex rank \(k_0\), the product of the squares of its nonzero singular values equals the sum of the squares of all \(k_0\)-minors. At least one such minor is a nonzero integer. This holds at squares without requiring the rank to be \(n-1\). Since \(b_0=0\),
\[
 \prod_{b_j>0}b_j\ge q^{-k_0/2}\ge q^{-(n-1)/2}.
\]
Every positive \(b_j\) is at least this lower bound because the factors are at most one. This is (58).

For \(f\) unit supported on \(D_+\), let \(g=P_{E_0}f\), \(u=f-g\), and \(\alpha=\langle g,z\rangle\). Theorem 10 gives
\[
 \|g-\alpha z\|\le\sqrt8\,\|1_{D_-}g\|
 =\sqrt8\,\|1_{D_-}u\|\le\sqrt8\,\|u\|.
\]
The equality of the two restriction norms uses \(1_{D_-}f=0\). With \(a=1+\sqrt8\), triangle inequality gives (59). As \(f(1)=0\),
\[
 \frac{|\alpha|}{\sqrt{r-1}}
 =|(f-\alpha z)(1)|\le a\|u\|.
\]
It follows that \(1\le a(\sqrt{r-1}+1)\|u\|\), whence
\[
 \|u\|^2\ge1/(4a^2r).
\]
On the complement of \(E_0\), the cost \(1-k(j)\) is at least \(q^{-(n-1)}/2\). Therefore
\[
 \Delta_q\ge\frac{q^{-(n-1)}}{8(1+\sqrt8)^2r}.
\]
This verifies (56) with an explicit possible \(C\).

For \(L=10^6r\), put \(\mathcal L=\{j:0<b_j\le q^{-L}\}\). The product bound implies
\[
 |\mathcal L|\le(n-1)/(2L)\le r/(4\cdot10^6).
\]
When enlarging the span in Theorem 10 by these characters, duplicates must be discarded; this can only improve the bounds. The new diagonal and mixed operator norm errors are at most
\[
 \frac rn|\mathcal L|,\qquad
 \frac rn\sqrt{(r+o(r))|\mathcal L|},
\]
respectively. Their limits superior are bounded by \(5\cdot10^{-7}\) and \(10^{-3}\), respectively. In particular the sum is less than \(0.01\) for sufficiently large \(r\). The evaluation error still tends to zero and \(1-1/\sqrt2-0.01>2/9\). The mass inequality with \(1/9\) is valid.

Now \(a=1+3=4\) in the distance argument, so \(\|u\|^2\ge1/(64r)\). Off the enlarged hole the cost exceeds \(q^{-2L}/2\), giving
\[
 \Delta_q\ge q^{-2\cdot10^6r}/(128r).
\]
The additional factor 128 is absorbed by replacing \(2{,}000{,}000r\) by \(2{,}000{,}001r\) for sufficiently large \(q\). This is (57).

**Point (e).** Strictness for the genuine compression at every sufficiently large square order is correct and new on this record. The proof is effective in principle. The Fejer estimates, gcd estimates, totient bound, an explicit elementary divisor bound with fixed exponent slack, Weil bounds and numerical norm margins all admit finite thresholds. The report has not computed a practical numerical cutoff. It would be incorrect to say it has established its displayed constants from a given small order onward, or that (57) is a better numerical estimate than (56) at accessible orders. The improvement is asymptotic in the exponent.

### 4.7 Theorem 12: the corrected square trial space

**Verdict: correct at the status of the cited R325 (E1) input, with the leading constant \(3/4\).**

For \(r\) sufficiently large that \(R\) is nonempty, set
\[
 D=D_+,\quad L=\mathbb F_r\setminus\{0,1\},\quad R=D\setminus L,
 \quad l=r-2,\quad b=(r-1)(r-3)/4.
\]
The formula for \(b\) follows from \(D\) having size \((r^2-5)/4\). Write \(v=1_L/\sqrt l,\ w=1_R/\sqrt b\).

The first block has all off-diagonal entries \(1/r\), so
\[
 a=\langle v,Mv\rangle=(l-1)/r=1-3/r.
\]
For \(x\in R\), the complete sum over \(\mathbb F_r\) is \(-1\). Both \(x\) and \(x-1\) have quadratic character \(+1\), so subtracting the \(y=0,1\) contributions leaves \(-3\). This proves
\[
 \beta=\langle w,Mv\rangle=-3\sqrt b/(r\sqrt l),\qquad
 \beta^2=9b/(r^2l)=9/(4r)+O(r^{-2}).
\]
The sign of the mixed term is important for the row-sum calculation, though not for the larger two-dimensional eigenvalue.

Let \(D_0=|D|\), \(e_D=\langle1_D,M1_D\rangle/D_0\), and \(\gamma=\langle w,Mw\rangle\). R325 Section 4, Lemma C2, gives
\[
 e_D=(W_{\rm Leg}+6)/(16rD_0)-3/(2r),
\]
where \(W_{\rm Leg}\) is that report's twisted Legendre-family moment, not the multiplication operator of Theorem 10. Its input (E1) is \(|W_{\rm Leg}|\le2q+2\). Hence \(e_D=O(1/r)\). Expanding \(1_D=\sqrt l\,v+\sqrt b\,w\) gives the useful exact relation
\[
 \gamma=\frac{D_0 e_D-la+6b/r}{b}=O(1/r).
 \tag{A12a}
\]
No (E2) input is needed.

The larger Ritz eigenvalue is
\[
 \lambda_*=\frac{a+\gamma+\sqrt{(a-\gamma)^2+4\beta^2}}2.
\]
Since \(a-\gamma=1+O(1/r)>0\) for large \(r\), a Taylor expansion with error \(O(\beta^4)\) gives
\[
 \lambda_*=1-\frac3r+\frac9{4r}+O(r^{-2})
 =1-\frac{3}{4r}+O(r^{-2}).
\]
The Rayleigh principle gives the correct direction,
\[
 \Delta_q\le3/(4r)+O(r^{-2}).
\]
This is an upper bound on the gap, not a lower bound.

The field-general statement with right-hand side exactly \(q^{-K}\) is consequently false for \(K<1/2\), and also for \(K=1/2\) with coefficient one. The mission's suggestion that the latter might hold because of data near \(0.5/\sqrt q\) gets the direction of that comparison wrong. An inequality \(c q^{-1/2}\) with a suitably small positive coefficient is not excluded.

### 4.8 Section 4.6 and the relation to theta

**Verdict: (67)-(69) are correct. The logical distinctions are essential.**

For \(f\) unit on \(D_+\),
\[
 1-\langle f,Tf\rangle
 =\sum_j(1-k(j))|\widehat f(j)|^2/n
 \ge(t^2/2)\nu_f(E_t^c).
\]
By Proposition G, \(\nu_f(E_t^c)\ge\lambda_{\min}(A_t)/2\). Thus
\[
 \Delta_q\ge t^2\lambda_{\min}(A_t)/4.
 \tag{A13}
\]
PG-A implies the displayed (68) at primes. A usual convention permitting a constant coefficient gives exponent \(K+2/5\); with literal unit coefficient one can increase the exponent by any fixed positive slack for large \(p\).

If \(A_E\succ0\) and \(\lambda_{\min}(A_E)=\lambda\), the minimum-norm right inverse of \(F_{E,D_-}\) has norm \(1/\sqrt{d\lambda}\). Its right-hand side has norm \(\sqrt e\), so the extension correction has spatial norm at most \(\sqrt{e/(d\lambda)}\). Applying a Fourier row restricted to \(D_-\), of norm \(\sqrt d\), proves
\[
 \mathcal L(E,a)\le1+\sqrt{e/\lambda},
\]
including the contribution of the original delta. This is (69). A polynomial lower bound gives a polynomial price, not a constant one. Even assuming a fixed positive eigenvalue lower bound, this estimate grows like \(\sqrt e\).

The converse to (A13) is not a valid inference. Energy inside \(E_t\) can include the negative endpoint and the constant frequency, both expensive for \(1-k\). Furthermore the compression controls vectors on \(D_+\), whereas Proposition G involves all of \(S\). Even on the positive endpoint a gap smaller than the endpoint-width cost need not imply a positive external mass through that comparison.

**Point (c), exact implications available on the supplied record.** For clarity, let \(\epsilon_\theta\) denote relative gain below \(r-1\). The following are the established conditional arrows:

| Input | Consequence |
|---|---|
| Extension at mark \(1\) of price \(C\) and width \(t\) | \(\epsilon_\theta\ge t^2/(4C)\), by R347 Theorem 4. |
| Extension at all marks of \(S\) of price \(C\) | For unit \(f\) on \(D_+\), \(\nu_f(E_t^c)\ge 1/(C^2|D_+|)\), hence \(\Delta_p\ge t^2/(2C^2|D_+|)\). |
| R347 (35), \(C=10,\ t=p^{-1/5}\) | \(\epsilon_\theta\ge p^{-2/5}/40\) and \(\Delta_p\ge p^{-7/5}/50\), the latter using \(|D_+|=(p-5)/4\). |
| PG-A at \(t=p^{-1/5}\) | (A13), plus a polynomial extension-price upper bound and hence a vanishing theta gain through R347 Theorem 4. |
| A uniform Gram lower bound \(c\) at fixed width | U\((ct^2/4)\), by Proposition G. |
| U(c) alone | The structured half of C24 as recorded in `research/claude-route-status-audit-332.md`, row C24, not the diffuse half or the full theta milestone. |

For the second row, the dual extension inequality and Cauchy-Schwarz give \(\|f\|_\infty\le C\sqrt{\nu_f(E_t^c)}\), and \(\|f\|_\infty\ge1/\sqrt{|D_+|}\). The coefficient \(1/50\) in the third row is therefore sound.

One can also state explicitly the vanishing theta consequence of PG-A obtained by this construction:
\[
 \epsilon_\theta\ge
 \frac{p^{-2/5}}{4(1+\sqrt{e\,p^K})}.
\]
Nothing in these chains gives a general converse from a theta gain to a compression gap, or a full theta gain from an arbitrary compression gap. In particular, (8) and (9) of R348 do not imply (33); (33) does not on its own give a new fixed theta gain; even the uniform U(c) route has the additional obligations in C24. No formal logical independence of the prime assertions is required for these statements.

## 5. Square case: further checks and what the constants mean

### 5.1 Why PG-A fails exactly

**Verdict on (70): correct for every odd prime-power square root.**

For \(Z=\mathbb F_r^\times\), every element and every nonzero difference of two subfield elements is square in \(\mathbb F_{r^2}\). In particular \(Z\subseteq S\). The norm-polynomial calculation in `research/gpt-route-selection-347.md`, Proposition 3, gives \(B1_Z=0\), or equivalently the transform of \(1_Z\) is supported on \(Z^\perp\subseteq E_0\). Thus a unit rescaling of \(1_Z\) gives zero sampling on \(D_-\) for every \(t\ge0\).

Theorems 1 and 2, (18), (23)-(25) and the elementary coherence inequality all hold at squares. The coherence **positive range** simply does not include the full exact packet of \((r+1)/2\) characters. The determinant upper bound is automatic on a singular Gram. The conditional (13) has a false premise. The rank-\(n-1\) nonsquare product is no longer true; the positive-singular-value product (58) remains true. Theorem 5's factorization is absent. There is no contradiction.

The point \(1\) in the mask is mathematically decisive. The small-space kernel is the line of \(1_Z\); this line does not vanish at the point 1. Theorem 11 uses both the sampling estimate perpendicular to this line and the extra vanishing condition at 1. Neither fact alone implies its conclusion.

### 5.2 Independent small-order checks of Theorem 10

The larger binary64 spectra in the brief are not computations I independently executed. I can check the dimensions and the eigenvalue normalization independently, and also work out small separate square examples by hand.

For \(r\equiv3\pmod4\) the two packets overlap in one character, so their union has size \(r-1\). For \(r\equiv1\pmod4\) it has size \(r\). For a prime square root the Pomerance-Ulmer classification applies because \(\operatorname{ord}_a(r)\) divides two, and an order-one subgroup cannot be balanced. Thus extra endpoint characters outside the ordinary packets can occur only at the exceptional moduli 24 and 60 in that classification, as a necessary condition. For the orders in the supplied data:

- \(r=31\): the ordinary union has size \(30\). Neither exceptional residue class is present.
- \(r=43\): the ordinary union has size \(42\). Now \(43\equiv19\pmod{24}\). There are eight order-24 lifts, paired by the quadratic twist, accounting for at most four additional characters. The measured size \(46\) realizes that allowance.
- \(r=59\): the ordinary union has size \(58\), and the exceptional residue classes are absent.

These are independent checks of the relevant dimension constraints. The two zero packets are indeed contained in \(E_0\) by the subfield and circle identities, not just upper bounds. A balanced subgroup is used here as a necessary valuation test; by itself that test does not assert that a Jacobi sum with those valuations is the real number \(\pm r\).

Two exact hand checks, illustrating the sampling assertion on small squares, are as follows.

**At \(q=9\).** The two packets give just the subfield packet of size two, and the order test excludes any other endpoints. The group \(Q\) has four elements and \(Z\) has two. The other \(Z\)-coset is entirely in \(D_-\). The endpoint Gram in the normalized coset basis is \(\operatorname{diag}(0,2)\). Its kernel is the subfield indicator and its next eigenvalue is 2. The compression \(D_+\) has dimension one, with gap 1.

**At \(q=25\).** Here \(r=5\), \(n=12\), \(|\mathcal A|=3\), \(|\mathcal B|=2\), no overlap. The order-two classification excludes any extra packet. Use the two non-subfield \(Z\)-cosets and the two twisted \(Y\)-cosets as an orthonormal basis perpendicular to \(z\). The \(\mathcal A'\) Gram block is \(3I/2\). For the two norm fibers \(c=1,4\), the sign sums are \(1,-2\) (from (50), or direct summation in \(\mathbb F_5\)). The corresponding Gram diagonal entries are \(2/3,4/3\), including the evaluation correction at 1 on the first fiber.

To check the mixed block, within each of the two non-subfield \(Z\)-cosets the intersection with \(Y\) consists of a pair of opposite signs, whereas the two points in the other norm fiber are both in \(D_-\). This follows from \(s(y)=-\xi(y)\) on \(Y\setminus\{1\}\), \(\xi(-1)=-1\), and the coset sum \(-2\). The mixed Gram block therefore has only one nonzero column, with squared norm \(2(2/\sqrt{24})^2=1/3\). The two coupled eigenvalues are those of a \(2\)-by-\(2\) Hermitian matrix with diagonal \(3/2,2/3\) and squared off-diagonal modulus \(1/3\). The smallest positive Gram eigenvalue is
\[
 \frac{13-\sqrt{73}}{12}\simeq0.3713.
\]
The other direction of the first block has eigenvalue \(3/2\), and the other norm fiber has eigenvalue \(4/3\). Including \(z\), the kernel is exactly one-dimensional. In the sampling normalization the lower constant \(1/8\) requires a Gram eigenvalue at least \(1/4\), not \(1/8\); both hand checks pass this stronger numerical reading.

At \(q=25\) one can also check the square upper-bound construction directly. The two points outside the subfield portion of \(D_+\) are the primitive sixth roots of unity on \(Y\); their difference has nonsquare norm 3 in \(\mathbb F_5\). The two-dimensional compression therefore has \(a=2/5,\ \gamma=-1/5,\ \beta^2=6/25\). Its larger eigenvalue is \(1/10+\sqrt{33}/10\); the remaining subspaces do not exceed it, by the constant off-diagonal block and the clique/negative-edge structure. Thus \(\Delta_{25}=(9-\sqrt{33})/10\). Like \(q=9\), this is a small example, not a test of the large-\(r\) leading constant.

These hand checks are not claims to have independently computed the larger endpoint spectra.

### 5.3 The coordinator's square gaps and endpoint Gram data

The gap and kernel claims in the supplied replay give the following comparison:

| \(r\) | Exact modes, measured | Least positive endpoint Gram eigenvalue | Least positive sampling mass | \(\Delta_{r^2}\) | \(r\Delta_{r^2}\) | \(0.75/r\) |
|---:|---:|---:|---:|---:|---:|---:|
| 31 | 30 | 0.569 | 0.2845 | 0.018143 | 0.5624 | 0.02419 |
| 43 | 46 | 0.621 | 0.3105 | 0.011651 | 0.5010 | 0.01744 |
| 59 | 58 | 0.661 | 0.3305 | 0.009061 | 0.5346 | 0.01271 |

The third and fourth columns have the required factor two. Exactly one zero and the next Gram eigenvalue above \(1/4\) are consistent with (47), with numerical room. The square gaps at 31 and 59 agree to the shown precision with \(1-0.981857\) and \(1-0.990939\) from `research/claude-a2-spectral-edge-325.md`, Section 7. The two larger endpoint counts match the R347 audit Section 8.

I also checked the actual Ritz expression, which is more informative at finite \(r\) than just comparing with \(0.75/r\). Substituting the rounded \(re_D\) from R325 Section 7 in (A12a), the two-vector estimate gives approximately
\[
 1-\lambda_*\simeq0.0248\quad(r=31),
 \qquad
 1-\lambda_*\simeq0.0129\quad(r=59).
\]
These are above the measured gaps as required. At \(r=43\) the \(e_D\) value was not furnished in the appendices; the leading term is compatible and the indicated two-vector computation could be completed from one row-sum measurement. No inference at these moderate sizes should be made solely from the unspecified \(O(r^{-2})\) remainder.

The lower bound (56) is many orders of magnitude smaller. Ignoring the additional denominator \(Cr\), its negative base-ten logarithm is approximately
\[
 (n-1)\log_{10}q\simeq
 1429,\quad 3015,\quad 6159
\]
at these three fields, whereas the measured gaps are of order \(10^{-2}\). Formula (57) with the given \(C_1\) is still numerically worse at such sizes, by a vast margin: \(C_1r\log_{10}q\) is of order \(10^8\). It is an asymptotic improvement only. All lower bounds are consistent with the supplied values and far from establishing the observed scale.

### 5.4 Is \(1/2\) provable as the square constant from these ingredients?

**No such proof is present or follows from the supplied estimates.** This is distinct from the withdrawn \(1/2\) in the nonsquare exponential rate.

The two-vector trial space accounts for a positive correction of \(9/(4r)\) to a diagonal deficit of \(3/r\). To get \(1/(2r)\) instead of \(3/(4r)\), there must be an additional correction \(1/(4r)\) at leading order. One can see precisely where information is missing by writing
\[
 M=\begin{pmatrix}a&\beta w^*\\ \beta w&M_\perp\end{pmatrix}
\]
in the orthogonal decomposition \(\mathbb Cv\oplus v^\perp\). Here \(Mv=av+\beta w\) exactly, so this is the entire first column. At an eigenvalue \(\lambda>\lambda_{\max}(M_\perp)\), the Schur relation is
\[
 \lambda=a+\beta^2\langle w,(\lambda I-M_\perp)^{-1}w\rangle.
 \tag{A14}
\]
If the gap were \((1/2+o(1))/r\) with the subfield trial direction controlling the top eigenvalue, the scalar resolvent in (A14) would have to be \(10/9+o(1)\), since \((3-1/2)/(9/4)=10/9\). The worker's two-vector calculation effectively uses the leading value 1 for the scalar test after compression to \(w\).

The row mean controls \(\langle w,M_\perp w\rangle=o(1)\), not this resolvent. The R325 second row moment, even if included, is not an estimate of the resolvent at a potentially moving spectral edge. Nor does the restriction estimate on exact endpoint characters control all positive multipliers near zero. The lower bound of Theorem 11 is much too weak. No matching lower asymptotic or certified separation of every competing direction is established.

Additional finite computations of (A14), the rest of the spectrum and larger square orders could test the origin of the observed constant and whether it plausibly stabilizes. They would not prove that limiting constant.

## 6. Controls and transfer of the arguments

### 6.1 Fourth powers, translates and complements

**Verdict on (71): correct.**

The only nonzero Fourier modes of \(1_{aX_4}\) on \(Q\) are \(0,\zeta\), where \(\zeta\) is the character of order two. Each has magnitude \(d\), with the latter carrying the coset sign. Thus the Gram decomposes into singleton ones and blocks
\[
 \begin{pmatrix}1&\epsilon\\\epsilon&1\end{pmatrix},
 \qquad\epsilon\in\{-1,1\}.
\]
The latter have eigenvalues \(0,2\). For nonempty \(E\) the least eigenvalue is exactly 0 or 1 according as \(E\) does or does not contain a translated order-two pair. Switching to the complement changes only the sign, not the answer. Replacing the support \(S\) by the quartic coset interchanges the two sampling masks and has the same conclusion.

At every fixed positive width the existence of pairs eventually follows from the four-translate theorem used in R347 Section 5.1. At \(t=p^{-1/5}\), the reported pair counts in `research/claude-independent-audit-route-selection-347.md`, Section 8, are 34, 48, 68, 80, 196 for \(p=4001,8009,16001,32009,64013\). Whether those counts are recorded per member or per unordered pair is immaterial for the zero alternative: all are positive. The finite data support (71) with zero least eigenvalue for the tested shrinking widths. They are not an asymptotic proof.

**Verdict on (72) and its use: correct, with a method qualification.** The two-dimensional angular window has four possible endpoint combinations up to arcs and a bounded number of exclusions. A smooth function localized on a scale \(t\) on the circle has Fourier coefficient bound \(C_A t(1+t|a|)^{-A}\). The absolute double Fourier sum with weight \(|a|+|b|\) is \(O(t^{-1})\). Thus the known moment estimate yields a main count \(\asymp pt^2\) and absolute error \(O(\sqrt p/t+1)\). At \(t=p^{-1/5}\) these are \(p^{3/5}\) and \(p^{7/10}\); the known absolute summation cannot even certify positivity. It would suffice at \(t=p^{-\alpha}\) for fixed \(\alpha<1/6\). Failure of this particular use of the moment estimate is not a theorem that no rearrangement of joint equidistribution can do better.

The quartic mask is not covered by (17): its nontrivial shifts can have intersection 0 or \(d\). There is no transfer of (14) or (20) through that calculation. Equation (19) remains valid for all such Grams; it is vacuous at determinant zero and an equality for the identity Gram.

The quartic compression itself has eigenvalues
\[
 \frac{k(j)+k(j+\zeta)}2
\]
by `research/claude-scale-barrier-343.md`, Theorem 1(a). At primes they are strictly below 1; their maximum tends to 1 by the recorded Katz argument. The nonsquare product implies \(1-k(j)\ge q^{-(n-1)}/2\) for all nonconstant \(j\), and the constant also satisfies the weaker inequality. Consequently every quartic eigenvalue has at least the stated exponential gap at nonsquares. This is much weaker than U(c).

For \(q=r^2,\ r\equiv3\pmod4\), \(Z\) lies in \(X_4\) because \(4\mid r+1\). Each of the two quartic cosets is a union of \(Z\)-cosets with \((r+1)/4\) such constituents. For large \(r\) choose any two of them. The difference of their indicators is supported on the selected quartic coset, belongs to the \(\mathcal A\)-space, and has zero constant coefficient. All its other modes have \(k=1\). Its Rayleigh quotient is exactly 1. This independently proves the worker's qualitative square failure for that replacement. It is a stronger example than a merely near-extremal indicator.

One may also infer from this construction that the genuine-mask sampling result (47) need not hold for a quartic replacement: if the support contains two separate \(Z\)-cosets then there are multiple independent exact endpoint directions vanishing on its complement. The genuine block estimates in Theorem 10 are doing real work.

### 6.2 Multiplicative-log intervals

**Verdict on (73)-(75): correct, with a minor wording correction.**

Take a sampling mask consisting of \(d\) consecutive indices of the cyclic log group. For \(e\le d\) choose \(e\) consecutive sampling columns. After multiplying each row by a nonzero phase, their square matrix is a Vandermonde matrix at distinct \(n\)-th roots. It is nonsingular for every \(n\), including composite orders and square order fields. This proves (73).

For the quantitative estimate the correct phrase is that any two distinct \(n\)-th roots **have distance** at least \(2\sin(\pi/n)\ge4/n\); they do not differ *in their moduli*, which are both 1. The Vandermonde determinant has \(e(e-1)/2\) factors, so its modulus is at least \((4/n)^{e(e-1)/2}\). The Gram of the normalized square selection has determinant at least \(d^{-e}(4/n)^{e(e-1)}\) and all its eigenvalues at most 2. Since it is dominated by the complete Gram in positive semidefinite order, (74) follows:
\[
 \lambda_{\min}(A_{E,\mathrm{interval}})
 \ge 2^{-(e-1)}d^{-e}(4/n)^{e(e-1)}.
\]

For the reverse example on a contiguous frequency run of length \(e\), choose the complementary spatial interval centered at zero. The function in the report has Fourier support in that run by the binomial expansion, value 1 at zero, and modulus
\[
 |\cos(\pi x/n)|^{e-1}\le
 (1/\sqrt2+O(1/n))^{e-1}
\]
on the sampling mask. Its full squared norm is at least one. The sampling squared norm is at most \(d(1/2+O(1/n))^{e-1}\), so the Gram bound follows with a harmless polynomial factor:
\[
 \lambda_{\min}\le 2d(1/2+O(1/n))^{e-1}
 =\exp(-\Omega(e))
\]
for \(e\asymp p^{4/5}\). This proves (75). Translation and modulation only alter phases or the centers. The same reasoning with intervals of appropriate fixed proportions proves the failure of a universal polynomial lower bound for all prime-order minors at the densities relevant to (A2).

This example does not assert that the genuine shrinking Jacobi hole contains a run of that length. R347 Section 5.2 proves arbitrarily long **fixed** runs eventually for each fixed width. These quantifiers cannot be exchanged. The interval control at the shrinking width still has (73)-(74), not a proved exponential upper bound for its particular Jacobi hole.

For a nonsquare \(q\), the per-sum estimate following (35) is valid for any compression to a subset of \(Q\), including the log interval, since the full \(T_Q\) is diagonal in the multiplicative characters. R343 Section 4.7 concerns an additive interval in the field and is not a transfer theorem for this mask. The report correctly makes the distinction.

### 6.3 Arbitrary holes on the genuine sampling mask

**Verdict: correct.** R347 Theorem 9 does not refute the arbitrary-hole polynomial Gram bound at the shrinking density in this brief.

That theorem fixes \(\delta>0\) and \(C<\infty\) first, and constructs arbitrarily large primes and holes of size at most \(\delta n\) whose extension price exceeds \(C\). It does not establish rank deficiency, or specify decay faster than every inverse power of the field size, even at that fixed density. The price lower bound and (69) could be used to infer weak upper bounds for a nonsingular Gram least eigenvalue when the lower bound on price is large enough, but the quantified statement does not supply the growth needed here.

Moreover, at the proposed density \(\delta\asymp p^{-1/5}\), the Fejer construction's numerical lower bound
\[
 (L+1)\sin^2(\pi\delta/4)
\]
is \(O(Lp^{-2/5})\). To make even this lower bound exceed a fixed large price requires \(L\gg p^{2/5}\). Its modulus \(8\prod_{j=1}^L(4^j-1)\) is at least \(4^L-1\), forcing \(L=O(\log p)\) for primes in that progression. In fact it gives a still smaller order of growth for \(L\). Thus the proposed substitution cannot work.

This does not show that every arbitrary hole of size \(p^{4/5}/\pi\) is well conditioned over all primes. It shows that the existing fixed-density counterexample does not decide that. It also corrects the overbroad reading, possible from `coordination/checkpoints/round-347.md`, that the placement of the actual Jacobi hole is already proved necessary for every weakening at the moving density. Placement is necessary for bounded extension at positive fixed density; for an arbitrary-hole polynomial Gram estimate at the moving density it has not been proved necessary.

### 6.4 Consolidated transfer table

The following is my reading of R348 Section 5.5. I separate statements that are conditional from statements with actual positive content.

| Proved argument | Large square fields | Quartic coset sampling | Log-interval sampling | Arbitrary holes on genuine mask |
|---|---|---|---|---|
| Trivial Gram and sampling identities | Yes | Yes | Yes | Yes |
| Coherence (4) | Yes below threshold; not on \(E_0\) | No, off-diagonal modulus can be 1 | No uniform \(O(1/r)\) coherence | Yes |
| Norm bounds (10)-(13) | Conditional on nonsingularity; not on actual \(E_t\) | Conditional, actual answer 0 or 1 | Yes for \(e\le d\); determinant is real cyclotomic even for translates | Conditional |
| Second moment (14)-(15) | Yes | No | No | Yes |
| Bad-direction bound (18) | Yes | General inequality yes, genuine asymptotic no | Same qualification | Yes |
| Determinant inequality (19) | Yes | Yes | Yes | Yes |
| Determinant exponent and barrier (20)-(22) | Yes, actual determinant zero | Replaced by (71) | Not from (14); bad arbitrary holes exist | Yes at the prescribed size |
| Abstract moment obstruction (23)-(25) | Exact witness | Exact kernels when paired, though different coherence | Small-positive examples possible with different coherence | Numerical constraints alone do not decide rank |
| CRT result (26)-(30) | Large square orders excluded by factorization | Pair hypothesis may fail; at \(n=2\ell\), \(-1\) interchanges the quartic cosets | Independent Vandermonde injectivity | Yes on the stated orders |
| Nonsquare product (35) | No, unless restricted to positive factors as in (58) | Mask-free | Mask-free | Mask-free |
| Gap proof (32),(37) | Not with the nonsquare hypothesis | Not via genuine-mask coherence | Not via that coherence | PG-T has no arbitrary-hole variable; proof uses a small actual hole |
| Exact-zero classification (38)-(46) | Yes | Character classification unchanged | Character classification unchanged | Not an arbitrary positive-width theorem |
| Endpoint sampling (47) | Yes for genuine mask | Can fail | Not established by this argument | Not a theorem for arbitrary enlargements of density scale |
| Square gap lower bounds (56)-(61) | Yes | Can fail qualitatively | Not established | Not relevant to arbitrary holes |
| Square gap upper bound (62) | Yes | Other eigenvectors, possibly exact 1 | Not established | Not relevant |
| Extension estimate (69) | Only if nonsingular | Only in nonsingular alternative | Yes but very weak | Conditional |

The one qualitative arithmetic sampling result at density scale is Theorem 5, subject to its restrictive factorization and without adequate conditioning. The nonsquare dispersion bound (37) is field-class-specific but its useful threshold count is still at square-root scale. The rest either persists at squares, is a description of the square obstruction, or is general linear algebra.

## 7. Numerical replay: consistency, limitations and further checks

All statements in this section about the larger measured matrices are finite evidence supplied in the brief or taken from the appended R325 and R347 reports. I have checked their arithmetic compatibility and cross-comparisons, not executed the scripts.

### 7.1 Actual prime holes

The following table consolidates the main replay checks; the last two columns are recomputed from the reported \(V\) and the observed count.

| \(p\) | \(e\) | \(\lambda_{\min}\) | \(\lambda_{\max}\) | \(V\) | \(e^2/n\) | \(4V\) | Count \(\lambda\le1/2\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 89 | 0.2908 | 1.761 | 15.718 | 15.716 | 62.872 | 12 |
| 4001 | 225 | 0.3604 | 1.614 | 25.223 | 25.313 | 100.892 | 16 |
| 8009 | 413 | 0.4070 | 1.604 | 42.779 | 42.600 | 171.116 | 22 |
| 10009 | 503 | 0.4077 | 1.604 | 50.729 | 50.561 | 202.916 | 25 |

The supplied integer bounds \(63,101,171,203\) are rounded values of the bound (18), not exact integer floors. If (18) is converted to an integer inequality, the appropriate floors at the displayed precision are \(62,100,171,202\). The supplied bounds are still safe upper bounds for the observed counts. The leading-term values use \(n=504,2000,4004,5004\), respectively. The deviations from the main term are about \(0.002,-0.090,0.179,0.168\), all well within (A7).

The Gram extrema lie in \([0,2]\) and are consistent with mean 1, both sides of the second-moment bounds, and good finite conditioning. For example a necessary compatibility check for a mean-one spectrum with endpoints \(l,u\) is \(V/e\le(1-l)(u-1)\), obtained by summing \((\lambda_i-l)(u-\lambda_i)\ge0\). All four rows pass. In particular a determinant of exponentially small size is quite compatible with these extrema.

| \(p\) | Measured \(\log\det A_t\) | \(-V/4\) | \(-(1-\log2)V\) |
|---:|---:|---:|---:|
| 1009 | -9.439 | -3.930 | -4.823 |
| 4001 | -14.294 | -6.306 | -7.740 |
| 8009 | -23.800 | -10.695 | -13.127 |
| 10009 | -28.194 | -12.682 | -15.566 |

The latter two columns agree with the formulas, to rounding. In every row the measured log determinant is below both upper bounds. The magnitude of the measured ratio \((\log\det A_t)/V\) is approximately \(0.60,0.57,0.56,0.56\), consistent with substantial ordinary bulk determinant loss. None of this measures a near-zero singular direction.

The Gram entry agreement to \(10^{-16}\) is consistent with the exact mask identity and binary64 roundoff. It is not itself an algebraic nonvanishing check.

The first three overlapping values of \(e,\lambda_{\min}\) agree with `research/claude-independent-audit-route-selection-347.md`, Section 8, after rounding. The worker's extra \(p=2017\) row has \(n=1008\) and \(129^2/n=16.5089\ldots\), consistent with 16.51 and \(\exp(-16.5089/4)\simeq0.0161\). Its coherence parameter \(256/(\sqrt{2017}-1)\simeq5.83\) is also correct. The other coherence parameters and main-term exponentials in R348 Section 3.5 agree with the displayed formulas. The \(p=10009\) replay is additional to the R347 audit table, though the R347 checkpoint mentions a closing calculation at that prime.

### 7.2 Random holes

| \(p\) | Actual minimum | One random minimum | Random \(V\) | Random \(\log\det\) | Random \(-V/4\) |
|---:|---:|---:|---:|---:|---:|
| 1009 | 0.2908 | 0.2386 | 15.671 | -9.519 | -3.918 |
| 4001 | 0.3604 | 0.3922 | 24.987 | -14.105 | -6.247 |
| 8009 | 0.4070 | 0.3913 | 42.363 | -23.607 | -10.591 |
| 10009 | 0.4077 | 0.4067 | 50.449 | -28.096 | -12.612 |

The random-hole moments are within (A7) and both determinant upper bounds hold, including the stronger (A9). The minima are close to the actual-hole minima at these sizes. This matches the lack of a large empirical distinction between actual and random-hole extension prices in the R347 audit, Section 8. One sample per size is not an estimate of worst-case behavior and does not show uniform conditioning, especially in light of the arbitrary-hole quantifier discussion.

### 7.3 Prime compression gaps

The supplied values give

| \(p\) | \(\Delta_p\) | \(\lambda_{\max}(T_{D_+})\) | Approximate \(t^2\lambda_{\min}(A_t)/4\) |
|---:|---:|---:|---:|
| 1009 | 0.18052 | 0.81948 | 0.00457 |
| 4001 | 0.12466 | 0.87534 | 0.00327 |
| 8009 | 0.13225 | 0.86775 | 0.00279 |
| 10009 | 0.14616 | 0.85384 | 0.00256 |

These satisfy the exact direction (A13) with considerable slack. The first two top eigenvalues agree with the R325 Section 7 values \(0.819481\) and \(0.875339\), respectively. The remaining two are consistent with the scale of the R325 and generation-11 measurements, including the reported gaps at \(p=1861,3469\). The free-position comparison \(1-\sqrt3/2\simeq0.13397\) is a useful heuristic scale, not a rigorous prediction for each small prime.

All displayed gaps are enormously larger than (32)-(33). They test neither the leading exponential constant 1 nor the withdrawn \(1/2\). Small-field data showing gaps bounded away from zero cannot decide which exponential lower bound is provable.

### 7.4 Positive multiplier minima and counts

| \(p\) | Minimum nonconstant \(b\) | Counts at \(0.1,0.01,0.001\) | Angular main terms at the same widths |
|---:|---:|---|---|
| 1009 | \(4.87\cdot10^{-4}\) | \(40,4,2\) | \(32.1,3.2,0.3\) |
| 4001 | \(4.96\cdot10^{-4}\) | \(126,12,4\) | \(127.5,12.7,1.3\) |
| 8009 | \(2.28\cdot10^{-3}\) | \(248,10,0\) | \(255.3,25.5,2.5\) |
| 10009 | \(1.23\cdot10^{-4}\) | \(294,40,6\) | \(319.0,31.9,3.2\) |

The displayed main terms are the rounded values of \((2(n-1)/\pi)\arcsin u\), to the indicated precision. The counts agree with the minimum's position relative to each threshold. They are even in these examples, as expected from \(b_{-j}=b_j\) in the absence of the single self-inverse nonconstant frequency in the small arc. The \(p=4001,8009\) minima agree with the R347 audit Section 5. At \(p=4001\), four nonconstant modes at \(10^{-3}\) mean five total, and at \(0.1\) the 126 nonconstant modes give the 127 total of the R347 table. At \(p=8009\), the \(0.1\) count similarly gives 249 total.

The small-width differences in this table are not contradictions of Xi. The discrepancy in count is \(O(p^{3/4})\), much larger than these microscopic counts. At the R347 first-step and R348 Theorem 6 exponential widths these measured minima imply the hole is just the constant direction. This confirms the practical emptiness of the relevant threshold argument at these sizes, not a proof it is always empty.

### 7.5 Square holes and endpoint spectra

| \(q\) | \(e\) | Least eigenvalue at \(t=q^{-1/5}\) | Second eigenvalue | \(V\) | \(e^2/n\) |
|---:|---:|---:|---:|---:|---:|
| \(31^2\) | 92 | 0 to precision | 0.184 | 17.970 | 17.633 |
| \(43^2\) | 166 | 0 to precision | 0.199 | 30.221 | 29.823 |
| \(59^2\) | 224 | 0 to precision | 0.299 | 29.653 | 28.837 |

These values check the failure of PG-A and the survival of the second-moment law. Their main terms use \(n=480,924,1740\), respectively. The second eigenvalues at the **positive-width** hole need not obey the \(1/4\) normalized Gram lower bound of Theorem 10. Indeed the first two are less than \(1/4\), which is not a contradiction: Theorem 10 concerns \(E_0\), and the enlargement in (61) has a width exponentially smaller than \(q^{-1/5}\). Interlacing permits the smaller second eigenvalues in the larger spaces.

The exact-endpoint spectra and compression gaps were separately checked in Section 5.3. In particular the single zero at \(E_0\), even with the four extra characters at \(r=43\), supports the actual content of Theorem 10, not just a dimension count.

**Numerical verdict:** No supplied measurement contradicts a surviving mathematical claim. The numerical rounding of the (18) bounds should not be confused with exact floors. The finite data cannot check the asymptotic exponents, the unknown large-order threshold of Theorem 10, or a worst-case arbitrary-hole statement.

For a remaining finite question, an exact computation of the endpoint restriction Gram over a real cyclotomic field (or a modular nonzero minor combined with a rigorous spectral enclosure) would certify its rank and the \(1/4\) normalized lower eigenvalue at the individual test orders without binary64 ambiguity. A certified computation of the Schur complement in (A14) would distinguish the two-vector correction from the contribution of the remaining directions in the finite square examples. There is no finite computation at the listed orders that decides the asymptotic polynomial bounds or the limiting square constant.

## 8. Effect on the record

I apply the effect definitions in `docs/ROUND_REVIEW.md`, "After a round is accepted" and "Rounds without progress", to the four obligations in the supplied extract of `coordination/round-347.json`. The fact that R348 proves new mathematical statements does not in itself reduce any of the named remaining obligations.

| ID | Effect | Reason and remaining obligation |
|---|---|---|
| `r342-uc-small-support` | `unchanged` | Theorem 6 and corrected Theorem 7 give an explicit vanishing lower rate for the full genuine prime compression. They do not supply a fixed positive gap or the missing signed quadratic-form estimate for spread vectors on \(D_+\). The square packet result establishes strictness in a control where U(c) is false, and the square upper bound sharpens that control. Neither narrows the class of prime vectors on which U(c) remains to be proved. |
| `r345-s1-core-size` | `unchanged` | No estimate is proved for the aligned inverse problem at the core size \(K\ge1\), the larger structured supports, the diffuse half of C24, or the off-aligned remainder. The square packet analysis concerns a different restriction and field class. No step of the withdrawn R347 strip payment is restored. |
| `r345-jacobi-rectangles` | `unchanged` | There is no fixed loss for the Fourier-peaked rectangle class with the recorded energy hypotheses. Exact zero classification at squares does not classify near-maximal rectangles at the open energy range. The campaign's stopped status is unaffected. |
| `r347-exact-hole-extension` | `unchanged` | Neither (35) of R347 nor the fixed-width bounded-price extension is established for any new class with the required all-prime quantifiers. Theorem 5 supplies qualitative feasibility under a special factorization, not the price even there. The determinant barrier is for an absolute extraction method not required by the recorded inverse-source construction or by extension feasibility itself. |

In particular I would not record `new_obstruction` for EH on the strength of Corollary 3. It excludes an elementary absolute-determinant approach introduced and examined here. The live plan in R347 Section 4.9 required an estimate of the actual inverse action or a better extension; neither was predicated on the excluded extraction. The old cross-block count is a different use of a product. There is likewise no `reformulated` assessment needed for the cofactor equivalence: no new sufficient criterion for any of the four recorded goals is obtained by replacing a least eigenvalue by a negative moment of the same matrix.

There are worthwhile additions to the mathematical notes: the moment asymptotic, the scoped extraction barrier, the restricted CRT result, the explicit compression rate, the square strictness result and the improved square upper bound. They can be recorded with their proper scopes without changing a route effect.

Under the supplied prior checkpoint the run of rounds without `removed` or `weakened` was one after R347. If these assessments are used, the mathematical result of R348 makes it two consecutive rounds without progress in that technical sense. That bookkeeping is not my reason for the stop recommendation.

## 9. Route judgment and the proposed missing inputs

### 9.1 Relative cofactors, (76)-(77)

**Verdict: correct equivalence, no independent quantitative input.**

For \(A\succ0\), the sum \(C(A)\) of the principal cofactors is \(\det A\,\operatorname{tr}A^{-1}\). Thus
\[
 \frac{\det A}{C(A)}\le\lambda_{\min}(A)
 \le e\,\frac{\det A}{C(A)}.
\]
The factor \(e\) is correct. The Cauchy-Binet expansions in Section 6.1 have the correct powers \(d^{-e}\) and \(d^{-(e-1)}\), respectively. The positivity condition matters, since ratios of zero determinants need not detect the nature of a singularity.

PG-A implies (77) with loss of at most 1 in the exponent, since \(e\le p\). Conversely (77) is a sufficient bound for PG-A with the indicated exponent. For an exact fixed subexponential exponent one must keep the factor \(e\) in both directions or allow a small exponent slack. The equivalence is useful in locating the bulk loss of the absolute determinant calculation, but it is not a new attack on the prescribed matrix. The relative estimate asks for essentially the same inverse control.

I do not see a one-round proof or refutation of (77) from integrality, the arithmetic nonvanishing, or the two moment estimates on record. One would need a relative minor estimate that retains the common bulk contribution with polynomial accuracy, or an independent control of the inverse on the near-kernel directions. Merely showing individual full-size minors to be nonzero, even in the stronger ranges discussed under Theorem 5, gives no such comparison.

Its actual payment if proved would be PG-A, hence polynomial PG-T by (A13) and a polynomial extension price by (69). It would not by itself give R347 (35), EH, U(c) or (G).

### 9.2 Microscopic counts, (78)-(79)

**Verdict: correct as sufficient conditions for their specified methods. Neither estimate is proved.**

For nonsquares, if
\[
 \#\{j\ne0:b_j\le q^{-L}\}
 \le(1-c)(r-1)/2
\]
with fixed \(L,c>0\), then the Gram at that small width has least eigenvalue at least \(c\). The proof of Theorem 6 gives \(\Delta_q\ge c q^{-2L}/4\). This suffices for polynomial PG-T. At squares the exact zeros include at least \((r-1)/2\) nonconstant frequencies, so the nonsquare assertion is inapplicable. For squares a bound
\[
 \#\{j:0<b_j\le q^{-L}\}\le c_0r
\]
with \(c_0\) sufficiently small fixed allows the enlargement in Theorem 11 and gives \(\Delta_q\gg q^{-2L-1/2}\). The zero-packet theorem is an essential additional ingredient of this implication.

These are not necessary conditions for PG-T. A larger small-mode set may nevertheless be sampled sufficiently strongly by the genuine mask. They also do not give PG-A at the larger width \(p^{-1/5}\): even a perfectly conditioned microscopic submatrix is not a lower bound on the least eigenvalue of an enlarged Gram.

**Point (g), what the existing moment estimates give.** Under the angular distribution heuristic, the nonconstant count at \(u=q^{-L}\) is about \(q^{1-L}/\pi\), below one for \(L>1\) at large \(q\). This is a heuristic extrapolation, not what the proved equidistribution theorem says uniformly at the microscopic scale.

For the fixed quadratic character, write \(z_\psi=J(\psi,\chi)/\sqrt q\) away from exceptions. Xi's moment estimate or the corresponding two-translate Katz argument gives the general shape
\[
 \left|\sum_\psi z_\psi^h\right|\ll h\sqrt q
 \qquad(h\ge1).
 \tag{A15}
\]
The conjugate negative powers are treated the same way. In the usual interval discrepancy argument truncated at \(H\), this yields an error in count of size
\[
 O\left(\frac qH+
     \sum_{h\le H}\frac{h\sqrt q}{h}\right)
 =O(q/H+H\sqrt q).
\]
The optimized choice \(H\asymp q^{1/4}\) gives \(O(q^{3/4})\). Using a smoothed microscopic majorant with resolution \(H^{-1}\) encounters the same loss. For example a normalized Fejer majorant around an endpoint has harmonic coefficients of order \(1/H\) through degree comparable to \(H\), and the corresponding absolute moment contribution is \(O(H\sqrt q)\) as well. The bound does not become an \(O(r)\) count by making the interval narrower than the available resolution. The actual source for the single-character estimate is Xi, Theorems 1.1 and 1.3, with the Gauss monomial analogue in Kunisky Theorem 3.9. ([arxiv.org](https://arxiv.org/pdf/1809.04286))

To get below \(r/2\) from a count approach one would need much better control on the combination of harmonics up to a resolution of order \(1/r\) or finer, with a sufficiently small constant, or an arithmetic anti-concentration argument not supplied by these harmonics. Even an \(O(r)\) discrepancy with an unspecified large constant would not prove the precise (78) cutoff. A uniform polynomial bound on all individual non-real Jacobi imaginary parts would suffice at a sufficiently small threshold, but the algebraic non-reality and norm calculations are far weaker. R200's multiplicity bound concerns **equal** eigenvalues, not the number inside a microscopic interval, so it cannot be substituted.

For the elementary product method, the available threshold for at most \(Cr\) positive multipliers is
\[
 \log(1/u)\ge \frac{(n-1)\log q}{2Cr}
       =\left(\frac1{4C}+o(1)\right)r\log q.
\]
For a count below \((1-c)(r-1)/2\) this means \(L\) of order \(r/[2(1-c)]\) in the \(q^{-L}\) notation. These are the strongest explicit square-root-count thresholds I can certify from the supplied general estimates, up to constants and lower-order changes; I am not claiming optimality among all possible results in the literature. The norm bounds for individual multipliers typically reach still smaller widths. Xi's discrepancy has a larger count error regardless of how small a width is substituted.

I see no proof or refutation of (78) or (79) that is plausible in one round using the known recorded moment and norm methods. A proof of either would give a polynomial rate for the particular PG-T method, not an advance to a fixed compression gap. The R347 stop rule explicitly distinguishes a microscopic count at only \(O(\sqrt p)\) modes from the required larger-scale interpolation.

### 9.3 Theorem 5, the square packets and the second moment as candidate inputs

| Candidate | What is established or decidable with existing techniques | What it pays | What it does not pay |
|---|---|---|---|
| Theorem 5 | Qualitative CRT injectivity already proved; its elementary density range can be strengthened in this audit, and Loukaki gives a stronger source theorem. | Existence of solutions to the affine interpolation equations on a restrictive order class; very weak Gram and price rates. | No polynomial conditioning, no bounded price, no all-prime assertion. |
| Square packet analysis, Lemmas 8-9 and Theorems 10-11 | Exact endpoint classification up to \(o(r)\) remainders and uniform sampling off the one kernel line. A genuine new result. | Resolves strictness for the specific square compression at sufficiently large orders; reduces its small-threshold proof to control of small *positive* multipliers. | Does not control approximate endpoints at primes or identify a prime-specific exclusion on \(p^{4/5}\) modes. |
| Moment (14) | Uniform leading second moment proved by a two-variable shift count and cubic Weil. | Bulk spectral concentration, determinant loss, and a better coefficient in a bad-direction count whose exponent followed from coherence. | Cannot exclude one bad direction, even at squares, and does not imply high signed-moment cancellation. |
| Relative cofactor (77) | Equivalent up to a dimension factor to PG-A. | Would establish PG-A and its conditional consequences. | No known method in the report estimates it. |
| Counts (78)-(79) | Sufficient for polynomial PG-T via very small holes, with the packet estimate at squares. | Would give a vanishing compression rate. | Neither the extension lemma at the proposed width nor any fixed-gain criterion. |

The interesting conceptual finding at squares is that the individual point \(1\) separates exact sampling on \(D_-\) from compression on \(D_+\). The exact endpoint frequencies form a small number of algebraic packets plus a small remainder. This is an explanation of the square obstruction, not a model for the actual larger prime hole: at nonsquares the exact packet other than the constant is already absent, and at the moving prime width the large-order reality classification says nothing about an approximate equality \(J/\sqrt p\approx\pm1\).

Similarly, any inference from the second moment on the genuine mask to a spectrum with no exceptional direction would fail its square control. The new moment estimate is not a substitute for the missing prime-specific step. The existing R343 and R344 obstructions to moving from information at \(O(\sqrt p)\) points or packets to a general signed quadratic form are not removed.

### 9.4 Stop rule

`coordination/missions/round-348/gpt-polynomial-gap-348.md` permits continuation after a proof of PG-A of the stated strength, and directs a hold after the barrier or partial-result branches. The R347 checkpoint likewise authorizes use of the remaining round only with a proof or a usable new input. The distinction between a noteworthy mathematical result and a usable input to the particular recorded obligations is important here.

My assessment is:

- The absolute determinant barrier is proved and correctly scoped, but not an obstruction to every live mechanism.
- The qualitative CRT result has inadequate rate and quantifiers, and its density range is not new to the applicable literature.
- The corrected nonsquare compression rate is a useful explicit statement of what the previous ingredients already imply.
- The square-field results are substantial independent mathematics, but do not provide the missing estimate at primes.
- No estimate in the report supplies a one-round route to (77), (78), (79), the R347 interpolation price, or a fixed prime spectral gap.

With the inputs on the appended record, **I see no route on record that can presently make progress toward (G)**. This is a judgment about the methods and remaining obligations, not a mathematical impossibility theorem. The needed new input would be quantitative control of a prescribed, arithmetic sampling problem beyond square-root scale that detects an individual approximate kernel direction, or comparably strong prime-specific cancellation for the genuine signed sources. For PG-A it must be compatible with the exact square counterexample. For a fixed-gain result it must also separate the genuine mask from the quartic and interval controls in the relevant regime. None of the new elementary determinant, moment, or exact-zero results gives that control.

I recommend **hold, with no proposed round 349 call**.

## Judgment

- **PG-A:** unresolved. Accept (10)-(25) and the scoped absolute-determinant barrier; it does not bar relative minors, inverse-source estimates, or the R347 cross-block count.
- **Theorem 5:** accept the worker's corrected \(p/16+O(\sqrt p)\) pair threshold; \(p/8-O(\sqrt p)\) injectivity follows independently by (A11) or Loukaki Theorem A, whose applicability was understated. Rate (30) is not uniformly better than (28).
- **PG-T:** unresolved at polynomial strength. Accept (32), (33), (35)-(37); withdraw (34) and the opening \(1/2\) exponential constant. The proved leading constant is 1. No second-moment improvement of it is demonstrated.
- **Squares:** accept Lemmas 8-9 and Theorems 10-11, including effective eventual strictness, the \(1/8\) sampling constant and \(C_1=2{,}000{,}001\). Accept Theorem 12 with recorded (E1): \(\Delta_q\le(3/4+o(1))/\sqrt q\), not a matching lower bound or a proof of the apparent \(1/2\).
- **Other qualifications:** (18)'s exponent already follows from coherence; (24) is a condition for direct trace extraction only; (36) requires \(0<v<1/2\). The finite data contradict no surviving claim.
- **Effects:** `r342-uc-small-support`: `unchanged`; `r345-s1-core-size`: `unchanged`; `r345-jacobi-rectangles`: `unchanged`; `r347-exact-hole-extension`: `unchanged`.
- **Round 349:** no usable new input to the recorded prime obligations. Stop and report to the user.

The corrected final verdict of `research/gpt-polynomial-gap-348.md` stands in substance, subject to the qualifications above. I accept the partial results as agent-reviewed mathematics, not as a solution to either polynomial-rate question. The report establishes a real distinction between exact singularity of the square Gram and strictness of the square compression, and a precise limitation of one way of using a determinant. Neither changes the missing density-scale prime estimate. The appropriate research decision under the stated prove-or-stop rule is to stop.

Sources
-  (https://arxiv.org/pdf/1809.04286)
- arXiv:math/0308286v6  [math.CA]  22 Jul 2004 (https://arxiv.org/pdf/math/0308286)
- arXiv:math/0312407v1  [math.CO]  22 Dec 2003 (https://arxiv.org/pdf/math/0312407)
- Chebotarev&apos;s theorem for cyclic groups of order <math altimg='urn:x-wiley:00246093:media:blms70192:blms70192-math-0001' display='inline' location='graphic/blms70192-math-0001.png'><semantics><mrow><mi>p</mi><mi>q</mi></mrow><annotation encoding='application/x-tex'>$pq$</annotation></semantics></math> and an uncertainty principle - Loukaki - 2025 - Bulletin of the London Mathematical Society - Wiley Online Library (https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.70192)
- [2004.09643] How exponentially ill-conditioned are contiguous submatrices of the Fourier matrix? (https://arxiv.org/abs/2004.09643)
- [2604.15135] On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices (https://arxiv.org/abs/2604.15135)
-  (https://arxiv.org/pdf/1712.07766)
- [2506.02947] Real and finite field versions of Chebotarev's theorem (https://arxiv.org/abs/2506.02947)
-  (https://arxiv.org/pdf/2303.16475)
-  (https://arxiv.org/pdf/1706.07728)
-  (https://arxiv.org/pdf/1204.6705)
- Finite fields - Lidl R., Niederreiter H., Cohn P.M. - 1997 (https://djvu.online/file/2xcgvSoQJrUVr)
