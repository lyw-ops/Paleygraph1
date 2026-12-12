# R347: route selection; a bounded Fourier extension target with an exact spectral hole (EH), and a first step at an exponentially small hole width

Worker: GPT Astra 6.3 (gpt-6.3-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator (brain generation 10) through .paley-local/openai_research.py on 2026-12-12 and received by generation 11 after a rotation; prompt SHA-256 and inlined files in coordination/round-347-inflight.json. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output as saved in coordination/drafts/round-347-gpt-route-selection-raw-output.md: unchanged except that in the last line of the API-produced source list 16 ideographic spaces were replaced by ASCII spaces for the repository language rule (see the manifest). The source list at its end is produced by the API from page fragments; the report ends with the section `## Verdict`. Brief: coordination/missions/round-347/gpt-route-selection-347.brief.md.

---

# R347: A two-sided Fourier extension problem for the Paley cross-block

## 1. Verdict in brief

**Target chosen:** bounded Fourier extension with an exact spectral hole, using the cross-block from squares to nonsquares. This is a sufficient condition for the full fixed-gain milestone, not just its structured half.

**First step: (A), with a substantial qualification.** [P] I prove an extension theorem with a uniform extension constant and a hole of width \(p^{-\lceil\sqrt p\rceil}\) in the cross-block singular-value variable. The proof uses a prime-specific determinant on \((p-1)/2\) points, followed by an interpolation argument. It gives an explicit, very small quantitative strict improvement on Hoffman.

[P] I also prove a barrier to extending the interpolation argument using the cardinality of the hole alone, even with the genuine prime support mask.

**The fixed-width extension theorem is open.** The first step reaches the correct ambient dimension, but not the required width. I recommend a single further prove-or-stop round, not an unconditional multi-round commitment.

## 2. Campaign plan

- [P] Put \(r=\sqrt p\), \(S=\{1\}\cup D_+\), \(N=\mathbb F_p^\times\setminus Q\), and \(B=T_{N,Q}\), where \(T_{xy}=\chi(x-y)/r\). Let \(b_j\) be the singular multiplier of \(B\) at the multiplicative character \(j\) of \(Q\).
- [N: target EH] For every sufficiently large eligible prime, every \(a\in S\) admits a complex \(h_a\) on \(Q\) with \(h_a|_S=\delta_a\), \(\widehat h_a=0\) on \(E=\{j:b_j\le10^{-3}\}\), and \(\|\widehat h_a\|_\infty\le10\).
- [P] EH implies a fixed improvement in the complementary Fourier row of `research/fourier.md`, first paragraph, hence (G), with \(c=1-10^{-8}\) admissible. No other obligation remains for (G); both sharp-constant obligations remain for Conjecture 26.
- [P] EH also implies the unrestricted strip dispersion criterion of `research/claude-dispersion-proof-route-324.md`, Sections 0 and 3, by a direct bounded-probe argument.
- [P] The prime input is the nonsquare-by-square Legendre determinant with its constant direction removed. It has rank \(n-1\) modulo \(p\), and its nonzero complex singular values have product at least \(p^{-(n-1)/2}\). At squares the subfield gives a nonconstant exact kernel.
- [P] **Scale test:** the determinant acts on \(n\asymp p\) points, not \(O(r)\). The target needs bounded interpolation after deleting a positive proportion of those modes. The proved determinant reaches this dimension but gives only a logarithmic singular-value budget. The missing input is a *distribution-sensitive*, density-scale extension bound, not an application of R341/R342 to a larger set.
- [P] The quartic block and its translates fail the analogous extension test, as does a long multiplicative interval. At squares, the annihilator packet forbids extension; the circle gives an additional pure-mode coset. Subgroup unions require simultaneous quotient interpolation, not a rectangle estimate.
- [P] Filters 1-13: growing complexity, a specified mask and specified holes, no trace expansion, HP exception scheme, clique lift, coding shortcut, endpoint comparison, scalar repair, per-sum repulsion, incidence scheme or completion formula. EH requires exact annihilation, two-sided boundedness and extension at every spatial coordinate; the ordinary theta LP requires none of these together.
- [P] First step: prove EH with the width \(p^{-\lceil r\rceil}\) and constant 10; prove the limitation of cardinality-only continuation. Both are done below.
- [N] Next two steps: (i) reach width \(p^{-1/5}\) with constant 10 by exploiting the placement of the actual small singular values; (ii) at a fixed small width, prove a bounded extension or find a genuine obstruction.
- [N] Budget: two further rounds, one per step. **Stop after the first unless the \(p^{-1/5}\) theorem is proved**, or a stronger theorem is obtained. A cofinal counterexample stops immediately.
- [P] Check: the trivial extension has norm 1 but no deleted modes; the coherence construction reaches fewer than \(n/r\) deleted modes. The next hole contains \(\asymp p^{4/5}\) modes by Xi, so neither suffices. The determinant budget also does not suffice. R341/R342 give no such interpolation estimate; R346 supplies the counting asymptotic, not the extension.

## 3. Literature findings

[C] The public statement of Conjecture 26 is A. S. Bandeira, *On the clique number of the Paley Graph (problems 25-29)*, Randomstrasse 101, December 15, 2025, updated December 18, 2025, Conjecture 26. It specifies exactly the ordinary theta number and the \(1\)-localization in the question. The accompanying discussion distinguishes this from the \(2\)-localization conjecture and from the Paley restricted isometry conjecture. ([randomstrasse101.math.ethz.ch](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/))

[C] Magsino, Mixon and Parshall, *Linear programming bounds for cliques in Paley graphs*, Wavelets and Sparsity XVIII **11138** (2019), 111381H, arXiv:1907.05971, Proposition 2, provide the circulant LP reduction. I use the ordinary-theta convention of `research/fourier.md`, not the nonnegativity-strengthened primal. ([arxiv.org](https://arxiv.org/abs/1907.05971?utm_source=openai))

[C] D. Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Proposition 3.8, Theorem 3.9 and Proposition 3.10, supplies the Gauss-sum evaluation, Katz's joint moment bound in the form needed for fixed distinct character translates, and the nonexceptional Gauss/Jacobi identity. In the use of Theorem 3.9 the exponent vector is nonzero. These are distribution inputs, not an interpolation theorem. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[C] P. Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286, Theorem 1.1, gives discrepancy \(O(q^{-1/4})\) for the arguments of normalized Jacobi sums when one character is fixed and nontrivial, over arbitrary finite fields. Its uniformity in the interval is useful for the proposed stop rule. ([arxiv.org](https://arxiv.org/pdf/1809.04286))

[C] Determinants of the unnormalized cross-block belong to a classical family of Legendre-symbol determinants. For example, Hai-Liang Wu, *Determinants concerning Legendre symbols*, C. R. Math. **359** (2021), 651-658, DOI 10.5802/crmath.205, discusses the matrices
\[
 \left[\left(\frac{i^2+d j^2}{p}\right)\right]_{1\le i,j\le (p-1)/2}
\]
and the singularity in the nonresidue case. I give the rank and product calculation needed here without assuming a determinant formula from this literature. ([comptes-rendus.academie-sciences.fr](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.205.pdf?utm_source=openai#page=2))

[C] The usual Fourier extension problem for a finite set of frequencies is different from EH: EH prescribes data on *spatial* coordinates, forces a spectral hole, and bounds the individual remaining Fourier coefficients. I did not find EH, a uniform bound for this cross-block extension problem, or a proof of (G) in the literature searched. This is a search finding, not a claim of exhaustive bibliographic coverage.

## 4. Statements and proofs

### 4.1 The cross-block and its arithmetic

[P] In this section \(q\equiv1\pmod4\) is an odd prime power, \(r=\sqrt q\), and \(n=(q-1)/2\). Fix a nonsquare \(u\) and identify \(N=uQ\) with \(Q\) by \(x\mapsto ux\). Define
\[
 C_{xy}=\chi(ux-y),\qquad B=C/r,\qquad x,y\in Q.
\]
We use the unnormalized multiplicative Fourier transform of `research/fourier.md`. Write \(G=\widehat Q\), with \(0\) the trivial character. Put
\[
 k(j)=\frac1r\sum_{x\in Q}\chi(1-x)j(x).
\]

The matrix \(B\) is a multiplicative convolution matrix, since
\[
 \chi(ux-y)=\chi(u-y/x),\qquad x,y\in Q.
\]
Consequently its singular values, indexed by \(G\), are the absolute values of its Fourier multipliers. Denote them by \(b_j\).

**Lemma 1 (cross-block singular values).** [P] Over every such field,
\[
 b_0=0,\qquad b_j^2=1-k(j)^2\quad(j\ne0).
 \tag{1}
\]

**Proof.** The full additive Paley operator satisfies \(T^2=I-J/q\). Compress this identity to the \(Q\times Q\) block. The intermediate coordinate \(0\) contributes \(J_Q/q\), since every entry between \(0\) and \(Q\) is \(1/r\). The two other intermediate blocks give
\[
 T_Q^2+B^*B=I_Q-\frac{2J_Q}{q}.
 \tag{2}
\]
Here \(T_Q\) is a multiplicative convolution matrix with eigenvalues \(k(j)\).

On every nontrivial character the \(J_Q\) term vanishes, giving the second identity in (1). On the trivial character \(k(0)=-1/r\) and \(1-2n/q=1/q\), giving \(b_0=0\). \(\square\)

[P] In particular \(0\le b_j\le1\). The exceptional value \(b_0=0\) is important: the proposed hole always removes the constant Fourier mode, even though \(k(0)\) is close to zero rather than an endpoint of the Jacobi spectrum.

[P] Up to this point everything is field-general. In particular (1) does not distinguish primes from squares.

**Lemma 2 (a density-scale prime determinant).** [P] If \(q=p\) is prime, then
\[
 \operatorname{rank}_{\mathbb F_p} C=n-1,\qquad
 \ker_{\mathbb C} C=\mathbb C\mathbf1.
 \tag{3}
\]
Moreover,
\[
 \prod_{j\ne0} b_j\ \ge\ p^{-(n-1)/2}.
 \tag{4}
\]

**Proof.** Reduce \(C\) modulo \(p\), using Euler's criterion:
\[
 C_{xy}=(ux-y)^n
       =\sum_{\ell=0}^n
       \binom n\ell u^{n-\ell}(-1)^\ell x^{n-\ell} y^\ell
       \quad\text{in }\mathbb F_p.
 \tag{5}
\]
For \(x,y\in Q\), \(x^n=y^n=1\). The terms \(\ell=0,n\) cancel because \(u^n=-1\) and \(n\) is even.

The remaining \(n-1\) coefficients
\[
 c_\ell=\binom n\ell u^{n-\ell}(-1)^\ell,\qquad
 1\le\ell\le n-1,
\]
are nonzero in \(\mathbb F_p\), since \(n<p\).

Both families of column vectors
\[
 (x^{n-\ell})_{x\in Q},\quad (y^\ell)_{y\in Q}
 \qquad (1\le\ell\le n-1)
\]
are linearly independent. This follows by adjoining the constant column and using the Vandermonde determinant on the \(n\) distinct elements of \(Q\).

Thus (5) is a product of an \(n\times(n-1)\) matrix of full column rank, a nonsingular diagonal matrix, and an \((n-1)\times n\) matrix of full row rank. Its rank is exactly \(n-1\).

A nonzero \((n-1)\)-minor modulo \(p\) is also a nonzero integer minor. Hence \(C\) has complex rank at least \(n-1\). By Lemma 1 its constant direction is in its kernel, so this is equality.

Finally, let \(s_1,\ldots,s_{n-1}\) be the nonzero unnormalized singular values of \(C\). The sum of the squares of its \((n-1)\)-minors is
\[
 \prod_{i=1}^{n-1}s_i^2.
\]
This is the Cauchy-Binet identity applied to the \((n-1)\)-st elementary symmetric function of the eigenvalues of \(C^*C\). At least one of the integer minors has absolute value at least 1. Since the \(s_i\) are the \(rb_j\), \(j\ne0\), (4) follows. \(\square\)

[P] One can slightly improve the product bound: every cofactor has the same absolute value, because both nullspaces are generated by \(\mathbf1\). Thus the right-hand side of (4) may be multiplied by \(n\). This logarithmic improvement does not affect any threshold below.

### 4.2 What happens at squares

**Proposition 3 (exact obstruction to the determinant and to extension).** [P] Suppose \(q=r^2\), where \(r\) is an odd prime, and put \(Z=\mathbb F_r^\times\). Then
\[
 Z\subset S,\qquad B1_Z=0.
 \tag{6}
\]
Consequently no \(h\) on \(Q\) with
\[
 h|_S=\delta_1,\qquad
 \widehat h(j)=0\text{ whenever }b_j=0
 \tag{7}
\]
exists, regardless of the size allowed for the remaining coefficients.

**Proof.** Every nonzero subfield element is a square in \(\mathbb F_q\), as is every nonzero difference of two subfield elements. This proves the inclusion.

For \(x\in N\), the quadratic polynomial in \(t\)
\[
 N_{\mathbb F_q/\mathbb F_r}(x-t)
   =t^2-(x+x^r)t+x^{r+1}
\]
is monic with nonzero discriminant, because \(x\notin\mathbb F_r\). Its quadratic-character sum over \(\mathbb F_r\) is \(-1\). For completeness, for a monic quadratic with distinct roots over the algebraic closure, completing the square reduces this to the sum of \(\chi_r(t^2-c)\) for \(c\ne0\). Counting the solutions of \(v^2=t^2-c\) by factoring \((t-v)(t+v)=c\) gives \(r-1\) solutions, hence character sum \(-1\).

The term at \(t=0\) is \(\chi_q(x)=-1\). Removing it therefore leaves zero:
\[
 \sum_{t\in Z}\chi_q(x-t)=0.
\]
This is (6).

By the Fourier diagonalization of \(B\), the Fourier support of \(1_Z\) is contained in its zero singular modes. If (7) held, Parseval would give
\[
 0=\langle h,1_Z\rangle=1.
\]
This is impossible. \(\square\)

[C] Equivalently, `research/square-order-control.md`, Section "The Fourier frequencies carrying the discrepancy", identifies the annihilator \(Z^\perp\), of size \((r+1)/2\), and gives \(k(j)=1\) for its nontrivial members.

[P] Notice that the obstruction is an exact linear dependence in a matrix of dimension proportional to \(q\). It is not a near-clique inequality applied to a sampled set. Although the example witnessing the dependence uses \(r-1\) points, the determinant in Lemma 2 acts on the complete cross-block.

[P] The arithmetic reason for the failure of the proof of Lemma 2 is equally explicit. At \(q=r^2\) the exponent in (5) becomes
\[
 n=\frac{r-1}{2}+\frac{r-1}{2}r.
\]
In characteristic \(r\),
\[
 (1+X)^n=(1+X)^{(r-1)/2}(1+X^r)^{(r-1)/2}.
\]
Many intermediate coefficients vanish. The rank proof cannot retain all \(n-1\) monomial directions.

### 4.3 The campaign target and its two interpretations

[P] For \(0\le t\le1\), write
\[
 E_t=\{j\in G:b_j\le t\}.
\]
For \(a\in S\) define the extension price
\[
 \mathcal L_t(a)=
 \inf\left\{
 \|\widehat h\|_\infty:
 h|_S=\delta_a,\quad \widehat h|_{E_t}=0
 \right\},
 \tag{8}
\]
with value \(+\infty\) when the affine constraints are inconsistent. Put
\[
 \mathcal L_t=\max_{a\in S}\mathcal L_t(a).
\]

[N: target, not proved] **EH, exact-hole extension.**
\[
 \boxed{\displaystyle
      \mathcal L_{10^{-3}}(p)\le10
      \quad\text{for every sufficiently large }p\equiv1\pmod4.}
 \tag{EH}
\]

[P] This has a signed Fourier inequality as its exact dual. Let \(f\) range over *all complex functions supported on \(S\)*. Then EH is equivalent to
\[
 \boxed{\displaystyle
 \max_{a\in S}|f(a)|
 \le \frac{10}{n}\sum_{j\notin E_{10^{-3}}}|\widehat f(j)|.}
 \tag{9}
\]

**Proof.** Given \(h_a\) as in (8), Parseval gives
\[
 |f(a)|=|\langle f,h_a\rangle|
 \le \frac{\|\widehat h_a\|_\infty}{n}
              \sum_{j\notin E_t}|\widehat f(j)|.
\]
Conversely, assume the inequality with constant \(C\). On the range of the linear map
\[
 f\mapsto(\widehat f(j))_{j\notin E_t},
 \quad \operatorname{supp}f\subseteq S,
\]
evaluation at \(a\) is a well-defined linear functional of norm at most \(C/n\) in the ordinary counting \(\ell_1\) norm. Extend it to the whole coordinate space by finite-dimensional Hahn-Banach. The resulting representing coefficients, multiplied by \(n\) and extended by zero to \(E_t\), are the Fourier coefficients of an \(h_a\) satisfying (8), by Parseval. \(\square\)

[P] A further equivalent consequence in terms of the cross-block, which is useful for comparing scales, is
\[
 \|f\|_\infty
 \le \frac{10}{tn}\sum_{j\in G}
                   |\widehat{Bf}(j)|,\qquad
 \operatorname{supp}f\subseteq S
 \tag{10}
\]
whenever the extension bound with constant 10 holds at \(t>0\). Here the transform on \(N\) uses the identification by \(u\). Indeed, the absolute multipliers of \(B\) are \(b_j\), which exceed \(t\) outside \(E_t\). I claim (10) as a consequence, not an equivalence.

[P] The extra content of EH relative to the existing obligations is visible in (9).

- There is no positivity of \(\widehat f\), conjugation invariance, probability normalization or alignment hypothesis.
- The inequality applies to every spatial coordinate, not just \(1\).
- The norm on the left is \(\ell_\infty\), and the norm on the right is a deleted Fourier \(\ell_1\) norm. It is not an \(\ell_2\)-to-\(\ell_2\) restricted singular-value statement.
- Both Jacobi endpoints are deleted, and the entire constant mode is removed.
- The target does not average \(k(i-j)\) over any rectangles. Its relevant variable is the *placement of individual modes in the small cross-block spectrum*, in relation to a spatial mask.

[P] Thus EH is a stronger sufficient interpolation assertion with a new failure test. In particular, a counterexample to EH need not be a feasible theta row or a counterexample to (G). I do not claim a converse from (G).

### 4.4 Exact payment to theta

**Theorem 4 (complementary-row improvement).** [P] Suppose, for some \(0<t<1\) and \(C\ge1\), that \(\mathcal L_t(1)\le C\). Then
\[
 \boxed{\displaystyle
 \theta_+(q)\le (1-\epsilon)(r-1),
 \qquad
 \epsilon=\frac{t^2}{4C}.}
 \tag{11}
\]
The same implication holds over square orders, but its hypothesis is impossible there.

**Proof.** Let \(h\) attain a price at most \(C\) in (8) for \(a=1\). We can assume \(h\) real and inversion-even by averaging under complex conjugation and inversion. The set \(S\) is inversion-invariant, as is \(E_t\), by (1). The averaging preserves all the conditions and does not increase \(\|\widehat h\|_\infty\).

Consider the Hoffman complementary row
\[
 w=\delta_1+\frac{2}{r+1}1_{D_-}.
\]
Its Fourier coefficients are
\[
 \widehat w(0)=\frac{r+1}{2},\qquad
 \widehat w(j)=\frac{r(1-k(j))}{r+1}
            \quad(j\ne0).
 \tag{12}
\]
These follow from \(2\,1_{D_-}=1-s-\delta_1\), with \(s(x)=\chi(1-x)\).

Because \(0\in E_t\), \(\widehat h(0)=0\). Define
\[
 w'=\frac{w-\epsilon h}{1-\epsilon}.
 \tag{13}
\]
Its value at \(1\) is 1, and it vanishes on \(D_+\).

For \(j\in E_t\) the Fourier numerator in (13) equals \(\widehat w(j)\ge0\). For \(j\notin E_t\), (1) implies
\[
 1-k(j)\ge\frac{1-k(j)^2}{2}>\frac{t^2}{2}.
\]
Since \(r/(r+1)\ge1/2\), we have
\[
 \widehat w(j)>\frac{t^2}{4}\ge\epsilon|\widehat h(j)|.
\]
Thus every Fourier coefficient of \(w'\) is nonnegative.

[C] By the Fourier LP of `research/fourier.md`, first paragraph, \(w'\) is a feasible row for \(\theta_-\), and \(\theta_+\theta_-=n\).

[P] Its objective is
\[
 \widehat w'(0)=\frac{r+1}{2(1-\epsilon)}.
\]
Consequently
\[
 \theta_+\le\frac{n}{\widehat w'(0)}
      =(1-\epsilon)(r-1).
\]
This proves (11). \(\square\)

[P] At \(t=10^{-3}\), \(C=10\), the saving in (11) is \(2.5\cdot10^{-8}\), so EH indeed gives (G), for example with \(c=1-10^{-8}\).

[P] This is a direct payment. There is no additional theorem about extraction of near-cliques, transfer of an \(\ell_2\) estimate, or flatness of an off-aligned remainder.

### 4.5 Independent payment to the unrestricted strip criterion

[P] This check identifies the location of the target within the existing route table. Use the notation of `research/claude-dispersion-proof-route-324.md`, Section 0. In particular, a probability \(\mu\) on \(G\setminus\{0\}\) determines \(g\), and
\[
 \kappa=\sum_j\mu_j k(j),\qquad
 B_{\rm strip}=\frac1r\sum_{D_-}g,
 \qquad
 V=\frac1r\min_m\sum_{D_-}|g-m|.
\]
I distinguish the strip quantity from the cross-block \(B\).

**Proposition 5.** [P] Under the hypothesis of Theorem 4, every such law satisfies
\[
 1\le \frac{2C}{t^2}(1-\kappa)+CrV+|m|,
 \tag{14}
\]
for a median \(m\) of \(g\) on \(D_-\).

**Proof.** The alignment estimate gives
\[
 \mu(G\setminus E_t)\le\frac{2(1-\kappa)}{t^2}.
\]
Hence
\[
 \left|\sum_Q h(x)g(x)\right|
 \le C\mu(G\setminus E_t).
\]
On the other hand \(\sum_Qh=0\), \(h(1)=1\), and \(h=0\) on \(D_+\), so
\[
 \sum_Qhg=1-m+\sum_{D_-}h(g-m).
\]
Fourier inversion gives the elementary bound \(\|h\|_\infty\le C\). These facts prove (14). \(\square\)

[P] **Important scale correction:** (14) by itself gives only a lower bound of order \(1/r\) on \(V\), not the required fixed bound. It is not the claimed full strip payment in the campaign plan.

[P] In fact the full payment to the strip criterion needs the additional spatial bound
\[
 \|h1_{D_-}\|_\infty\le C'/r,
 \tag{15}
\]
which EH as stated does not impose. With (15) the last term \(CrV\) in (14) becomes \(C'V\). The median satisfies
\[
 |m|\le \left|\frac{r B_{\rm strip}}{d}\right|
                 +\frac{rV}{d}
 \le \frac{r+1}{2d}+\frac{rV}{d},
\]
using `research/claude-dispersion-proof-route-324.md`, Section 0. Thus (15) would give a constant dispersion bound in a sufficiently thin fixed strip.

[P] **Correction to Section 2:** withdraw the sentence claiming EH alone gives unrestricted strip dispersion by a bounded-probe argument. The exact chain to (G) is Theorem 4 through the complementary Fourier LP. It does not need the stronger strip criterion, and does not suffer the loss in (14). The distinction matters because this campaign is intended to bypass C24, not silently assume its missing diffuse half.

### 4.6 First step: exact holes with uniformly bounded extension price

[P] I first prove a field-general interpolation lemma and then combine it with the prime-specific determinant.

For an arbitrary \(E\subseteq G\), let \(\mathcal L(E,a)\) denote (8) with \(E_t\) replaced by \(E\).

**Lemma 6 (bounded extension below the coherence threshold).** [P] Let \(q\equiv1\pmod4\) be an odd prime power. If \(e=|E|\) and
\[
 \rho=\frac{(e-1)(r+1)}{n}<1,\qquad e\ge1,
 \tag{16}
\]
then for every \(a\in S\)
\[
 \mathcal L(E,a)\le
 1+\frac{e(r+1)}{n(1-\rho)}.
 \tag{17}
\]

**Proof.** Let \(F\) be the unnormalized Fourier matrix. Denote by \(F_{E,D_-}\) its indicated submatrix. We seek
\[
 h=\delta_a+v,\qquad \operatorname{supp}v\subseteq D_-,
 \qquad F_{E,D_-}v=-F_{E,\{a\}}.
 \tag{18}
\]
Let \(d=|D_-|=n/2\) and form the Gram matrix
\[
 A=\frac1d F_{E,D_-}F_{E,D_-}^*.
\]
Its diagonal equals 1. For \(i\ne j\), the mask identity in `research/fourier.md`, "Fourier formulas", gives
\[
 A_{ij}=\frac{-1-rk(i-j)}{n},
 \qquad |A_{ij}|\le\frac{r+1}{n}.
 \tag{19}
\]
Thus the induced counting \(\ell_\infty\) operator norm satisfies
\[
 \|A-I\|_{\infty\to\infty}\le\rho.
\]
Under (16) the Neumann series converges and
\[
 \|A^{-1}\|_{\infty\to\infty}\le(1-\rho)^{-1}.
\]

Write \(z=F_{E,\{a\}}\), so \(\|z\|_\infty=1\), and take
\[
 v=-\frac1d F_{E,D_-}^*A^{-1}z.
\]
This solves (18). For a frequency \(j\notin E\), each entry of the row
\[
 \frac1d F_{j,D_-}F_{E,D_-}^*
\]
has absolute value at most \((r+1)/n\) by (19), since there is no diagonal entry. Therefore
\[
 |\widehat h(j)|\le1+
    \frac{e(r+1)}{n}\|A^{-1}z\|_\infty
 \le1+\frac{e(r+1)}{n(1-\rho)}.
\]
On \(E\) the transform is zero. This proves (17). \(\square\)

[P] At the square control this lemma remains true. It cannot be applied to the complete zero singular set: Proposition 3 puts at least \((r+1)/2\) frequencies there, at which the strict inequality (16) fails.

**Theorem 7 (first-step result).** [P] Take \(p\equiv1\pmod4\) prime and \(r=\sqrt p\). For every sufficiently large such prime,
\[
 \boxed{\displaystyle
   \mathcal L_{\,p^{-\lceil r\rceil}}\le3.}
 \tag{20}
\]
In particular the first-step constant 10 holds with room.

**Proof.** Put \(L=\lceil r\rceil\) and \(E=E_{p^{-L}}\). Since \(b_j\le1\), (4) implies
\[
 \begin{aligned}
 p^{-(n-1)/2}
 &\le \prod_{j\ne0}b_j\\
 &\le \prod_{j\in E\setminus\{0\}}b_j
 \le p^{-L(|E|-1)}.
 \end{aligned}
\]
Consequently
\[
 e-1\le\frac{n-1}{2L}\le\frac{n-1}{2r}.
 \tag{21}
\]
In particular
\[
 \rho\le\frac{(n-1)(r+1)}{2rn}
       =\frac12+O(r^{-1}),
\qquad
 \frac{e(r+1)}n\le\frac12+O(r^{-1}).
\]
Apply (17):
\[
 \mathcal L_{p^{-L}}\le
        1+\frac{\frac12+O(r^{-1})}{\frac12-O(r^{-1})}
        =2+O(r^{-1})\le3.
\]
The bound is simultaneous over every \(a\in S\). \(\square\)

[P] The theorem is false at every sufficiently large square order with the analogous positive threshold, by Proposition 3. Its use of arithmetic is precisely (21), which requires the nonzero product at primes and cannot be inferred from the cross-block identities at squares.

**Corollary 8 (quantitative strict Hoffman improvement).** [P] For all sufficiently large eligible primes,
\[
 \boxed{\displaystyle
 \theta_+(p)\le
 \left(1-\frac{p^{-2\lceil\sqrt p\rceil}}{12}\right)
                  (\sqrt p-1).}
 \tag{22}
\]

**Proof.** Apply Theorem 4 with \(C=3\) and \(t=p^{-\lceil r\rceil}\). \(\square\)

[P] This is a rate for strictness. It is not a fixed gain. The relative saving tends to zero much faster than any inverse power of \(p\).

[C] The prior strictness result is identified in `research/claude-route-status-audit-332.md`, row A5, as R200. The appended material does not include the explicit R200 rate, so I do not claim (22) improves that rate. The new result here is the simultaneous bounded extension with an exact hole, not a claim of first quantitative strictness.

### 4.7 An alternative calculation of the elementary width limit

[P] More generally, with \(t=p^{-L}\), the two ingredients just proved give
\[
 \mathcal L_t\le
 1+
 \frac{\left(1+\frac{n-1}{2L}\right)(r+1)/n}
      {1-\frac{(n-1)(r+1)}{2Ln}}
 \tag{23}
\]
provided the denominator is positive.

[P] For \(L=\alpha r\), \(\alpha>1/2\) fixed, the right-hand side tends to
\[
 1+\frac{1}{2\alpha-1}.
 \tag{24}
\]
It is below 10 for every \(\alpha>5/9\).

[P] Thus adjusting constants in the determinant/coherence combination improves the exponent in (20), but does not move the hole to inverse-polynomial size.

[P] The loss is not just the absence of a better nonvanishing proof. From the product bound alone one can have \(c n\) scalar singular values of size \(p^{-1/(2c)}\) and the remainder equal to 1, consistent with (4). This is an abstract singular-value list, not a Paley counterexample. It shows why a determinant lower bound with the present normalization cannot give the required fine count by itself.

### 4.8 Barrier: cardinality-only extension fails on the real prime mask

**Theorem 9 (no positive-density arbitrary-hole extension).** [P, using the prime sequence of `research/square-order-control.md`] For every fixed \(0<\delta<1\) and \(C<\infty\), there are arbitrarily large eligible primes \(p\) and sets \(E\subseteq G\), with \(0\in E\) and \(|E|\le\delta n\), such that
\[
 \mathcal L(E,1)>C.
 \tag{25}
\]
The spatial mask here is the genuine \(S=\{1\}\cup D_+\).

**Proof.** Fix an integer \(L\), initially independent of \(p\).

[C] As in `research/square-order-control.md`, Section "A sector estimate that fails even at prime order", choose arbitrarily large primes
\[
 p\equiv1\pmod{8\prod_{j=1}^L(4^j-1)}.
\]
Then \(4^{\pm j}\in S\) for \(1\le j\le L\), and the order of 4 can be made arbitrarily large. This is the Dirichlet and quadratic-reciprocity construction of that section.

[P] Define \(f\) on \(Q\) by
\[
 f(4^j)=1-\frac{|j|}{L+1}\quad(-L\le j\le L),
 \qquad f=0\text{ elsewhere}.
\]
Choose \(p\) large enough that these powers are distinct. The function is supported on \(S\) and \(f(1)=1\). Its transform is the nonnegative Fejer kernel
\[
 \widehat f(k)=\frac{1}{L+1}
                  \left|\sum_{j=0}^L k(4)^j\right|^2.
\]
Let
\[
 E=\{k:|\arg k(4)|\le\pi\delta/2\}.
\]
The character values \(k(4)\) are uniform over the roots of unity of order \(\operatorname{ord}_p(4)\). For sufficiently large \(p\) on this progression, \(0\in E\) and \(|E|\le\delta n\). On its complement
\[
 |\widehat f(k)|\le
 \frac1{(L+1)\sin^2(\pi\delta/4)}.
\]
The dual characterization proved in Section 4.3 yields
\[
 \mathcal L(E,1)\ge
 \frac{n|f(1)|}{\sum_{k\notin E}|\widehat f(k)|}
 \ge (L+1)\sin^2(\pi\delta/4).
\]
Choose \(L\) so that this is greater than \(C\), then choose \(p\) arbitrarily large as above. \(\square\)

[P] This is an obstruction for the present extension problem itself, not just for the \(\ell_2\) compression in R332 filter 3. Its conclusion is that **a proof at fixed width must use the actual placement of \(E_t\)**. Replacing \(E_t\) by arbitrary sets of comparable cardinality is invalid.

[P] The obstruction does not refute EH. In particular, the Fourier arc in this construction is selected by \(k(4)\), not by the cross-block multiplier \(b_k\).

### 4.9 A formula for attacking the placement of the holes

[P] The following formulation separates a feasible construction from the extension problem. For a genuine \(E_t\), use the matrix \(A\) of Lemma 6. Define
\[
 z_a=(j(a))_{j\in E_t},\qquad
 R_{j,i}=\frac{-1-rk(j-i)}{n}
       \quad(j\notin E_t,\ i\in E_t).
\]
When \(A\) is invertible, the particular extension used in Lemma 6 has
\[
 \widehat h_a(j)=
 \begin{cases}
    0,&j\in E_t,\\
    j(a)-(RA^{-1}z_a)_j,&j\notin E_t.
 \end{cases}
 \tag{26}
\]
Here \(j(a)\) denotes evaluation of the character.

[P] Thus the following sufficient estimate, strictly about this construction, implies EH:
\[
 \max_{a\in S}\max_{j\notin E_t}
           |(RA^{-1}z_a)_j|\le9,\qquad t=10^{-3}.
 \tag{27}
\]
It is not necessary for EH because (26) is only the minimum spatial \(\ell_2\)-norm correction, whereas EH minimizes a Fourier sup norm.

[P] At square orders \(A\) is singular for every \(t\ge0\). Indeed the nonzero spectrum of \(1_Z\) is supported in \(E_t\), while \(1_Z\) vanishes on \(D_-\), so its Fourier coefficients give a nonzero dependence among the rows of \(F_{E_t,D_-}\).

[P] To see the precise obstruction to using the currently proved bounds in (26), set
\[
 M_t=|E_t|.
\]
The absolute-value calculation gives
\[
 \|A-I\|_{\infty\to\infty}
 \le (M_t-1)\frac{r+1}{n}.
 \tag{28}
\]
For \(M_t\asymp p^{4/5}\), the right-hand side is of order \(p^{3/10}\), not \(o(1)\).

[P] Moreover, even an assumed constant \(\ell_2\) bound on \(A^{-1}\) would give, by the elementary row norm estimate,
\[
 |(RA^{-1}z_a)_j|
 \le \frac{(r+1)M_t}{n}\|A^{-1}\|_{2\to2}.
 \tag{29}
\]
Thus a spectral gap alone does not complete this particular construction. One must preserve cancellation against the actual source vectors \(z_a\), or use the freedom to choose another solution of (18).

[N] The second possibility is preferable for the next round: the minimum-\(\ell_2\) solution might have a growing extreme Fourier coefficient even when an \(\ell_\infty\)-bounded extension exists.

## 5. Controls, cited inputs and exact gaps

### 5.1 Quartic control

[P, using the cited Katz bound] Let \(X_4\) be the fourth powers, an index-two subgroup of \(Q\), and let \(\zeta\) be the nontrivial order-two character of \(Q\). Replace the spatial support by \(X_4\), or by any translate \(aX_4\), but keep the genuine cross-block multipliers.

For any fixed \(t>0\), there are, for every sufficiently large eligible prime, characters \(j\) for which
\[
 b_j<t,\qquad b_{j+\zeta}<t.
 \tag{30}
\]
To verify this, lift \(j\) to \(\psi\) on \(\mathbb F_p^\times\), and lift \(\zeta\) to a quartic character \(\rho\). The four characters
\[
 1,\chi,\rho,\rho\chi
\]
are distinct. Katz's joint equidistribution as in Kunisky Theorem 3.9, applied to their Gauss sums twisted by \(\psi\), gives equidistribution on the four-torus. The ratios of the first two and the last two coordinates are jointly Haar on the two-torus. The Gauss/Jacobi identity identifies their real parts with \(k(j)\) and \(k(j+\zeta)\). Fixed neighborhoods of either real endpoint have positive Haar measure. This proves (30), by (1). This is the same four-translate argument used in `research/fourier.md`, "Joint distribution on the even modes". ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[P] The nonzero function
\[
 f(x)=\overline{j(x)}1_{aX_4}(x)
\]
has Fourier support in \(\{j,j+\zeta\}\). Equation (9) is therefore impossible on this spatial mask.

[P] There is also a robust variant for the R344 deletion control. If one removes a single point \(x_0\) from \(aX_4\), choose two disjoint pairs of characters satisfying (30). The corresponding two modulated indicators are linearly independent on the coset, since their character restrictions to \(X_4\) are distinct. A nontrivial linear combination vanishes at \(x_0\). Its Fourier support is still inside \(E_t\), and its surviving spatial support is contained in the punctured coset. Hence the all-mark extension fails there as well.

[P] This establishes a genuine failure, not merely a failure of the proof. It shows why the connection between the actual \(S\) and the actual \(E_t\) is indispensable.

### 5.2 Interval control

[P, using the cited Katz bound] Consider a multiplicative-log interval in \(Q\) of \((p-5)/4\) consecutive points. Its density in \(Q\) tends to \(1/2\).

For every fixed integer \(L\) and fixed \(t>0\), there is, for every sufficiently large eligible prime, a run of \(2L+1\) consecutive Fourier frequencies contained in \(E_t\). Indeed, lift the fixed offsets \(-L,\ldots,L\) to multiplicative characters of \(\mathbb F_p^\times\). Together with their quadratic twists these are \(2(2L+1)\) distinct characters for \(n>2L+1\). Apply Katz's joint moment theorem to their Gauss sums as above. The event that every corresponding normalized Jacobi real part is sufficiently near 1 has positive limiting Haar measure. The fixed number of exceptional lifts is negligible. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[P] Write \(x\in\mathbb Z/n\mathbb Z\) for the log coordinate, and let the interval be centered at \(x=0\) by translation. Take
\[
 F(x)=e^{2\pi i j_0x/n}\cos^{2L}(\pi x/n)
\]
with an appropriate center frequency \(j_0\), so that its Fourier support lies in the run above. Translation changes only Fourier phases. The function satisfies \(F(0)=1\) and
\[
 |F(x)|\le (0.6)^L
\]
outside the interval for all sufficiently large \(p\), since the boundary in circular distance is \(n/4+O(1)\).

[P] For a fixed \(L\), merely truncating this function and using a pointwise Fourier bound would cost a factor growing with \(n\). Instead choose a fixed smooth periodic cutoff \(\omega(x/n)\) which equals 1 on circular distances at most \(n/8\) and is supported strictly inside the interval. Put \(f=\omega F\).

To justify the required Fourier tail bound, let
\[
 v_L(y)=(1-\omega(y))\cos^{2L}(\pi y),
 \qquad y\in\mathbb R/\mathbb Z.
\]
On the support of \(1-\omega\), \(|\cos(\pi y)|\le c_0<1\). Differentiating twice shows, with constants independent of \(L\),
\[
 \|v_L\|_\infty+\|v_L''\|_\infty
       \le C_0(1+L)^2c_0^{2L-2}.
\]
Integration by parts twice in its continuous Fourier series gives
\[
 \sum_{\ell\in\mathbb Z}|\widehat v_L^{\,\mathrm{cont}}(\ell)|
       \le C_1(1+L)^2c_0^{2L-2}.
\]
Absolute convergence allows sampling on the \(n\)-grid. The normalized discrete Fourier coefficients are sums of the continuous coefficients in residue classes modulo \(n\), so their \(\ell_1\) norm is at most the displayed bound.

[P] The function \(f\) is supported on the interval and has a coordinate of absolute value 1. Since the uncut \(F\) has no Fourier mass off \(E_t\), modulation and the preceding estimate give
\[
 \frac1n\sum_{j\notin E_t}|\widehat f(j)|
 \le C_1(1+L)^2c_0^{2L-2}.
\]
First choose \(L\) to make this arbitrarily small, then take \(p\) sufficiently large. This contradicts any fixed extension constant.

[P] This is the interval in the cyclic coordinates appropriate to the extension problem. An additive interval of field representatives is not itself a subset of \(Q\) of size \((p-5)/4\) in general; the extension problem as defined is on \(Q\), not on the whole additive group. I do not claim the same proof for a differently defined interval control.

### 5.3 The circle and subgroup-union controls

[C] By `research/claude-independent-audit-campaign-target-345.md`, Section 2.7, at \(q=r^2\) the norm-one subgroup \(Y\) has order \(r+1\), and its quadratic character \(\xi\) satisfies
\[
 s(y)=-\chi_r(-1)\xi(y)\quad(y\in Y\setminus\{1\}).
\]
The character coset \(v+Y^\perp\) with restriction \(\xi\) has \(k(j)=-\chi_r(-1)\) throughout. Thus it is contained in \(E_0\).

[P] In particular, under the forced Fourier hole, any putative extension must satisfy
\[
 \sum_{y\in Y}h(xy)\overline{\xi(y)}=0
 \qquad (x\in Q).
 \tag{31}
\]
This follows by identifying the orthogonal projection onto the character coset with the twisted \(Y\)-average. I do not claim that (31) alone contradicts the prescribed spatial values: the circle has both allowed and forbidden points. The contradiction at squares is furnished by \(Z^\perp\) in Proposition 3. The circle adds constraints rather than evading the target.

[P] More generally, if \(H\le G\), \(Y=H^\perp\), and \(v+H\subseteq E_t\), then
\[
 \sum_{y\in Y}h(xy)\overline{v(y)}=0
 \qquad(x\in Q).
 \tag{32}
\]
For a union of \(H\)-cosets these equations must hold simultaneously, one for each deleted coset. Equivalently, restricted to each \(Y\)-coset, the unknown extension must have the specified Fourier coefficients zero in the quotient character system.

[P] In particular, if one \(Y\)-coset is contained in \(S\) and the prescribed data put a coordinate delta there, even one deleted character coset makes interpolation inconsistent.

[P] For \(h=|H|=o(r)\) the quotient spatial size is \(n/h\gg r\). The square-root-scale estimates do not generally solve (32). This is an explicit remaining control, not a reason to discard it as a negligible case.

[P] Unlike JR, however, the campaign does not need a conclusion for two arbitrary unions of cosets of total size \(m\). Here the cosets must actually occur inside the small-singular-value set of the density-scale cross-block. Their presence and their relative placement with \(S\) are part of the missing input.

### 5.4 The width that the stop rule actually requires

[P, using Xi] For \(t=p^{-1/5}\), the nontrivial multipliers satisfy \(b_j=|\sin\theta_j|\), where \(\theta_j\) is a normalized Jacobi argument for a lift of \(j\), by `research/fourier.md`, "Joint distribution on the even modes", and (1).

The two lifts give the same value of \(|\sin\theta_j|\). Applying Xi Theorem 1.1 to the arcs where \(|\sin\theta|\le t\) gives
\[
 |E_t|
 =1+\frac{2(n-1)}{\pi}\arcsin t+O(p^{3/4}).
 \tag{33}
\]
There are only a bounded number of intervals in this calculation; the two exceptional characters account for the explicit constant-mode adjustment. ([arxiv.org](https://arxiv.org/pdf/1809.04286))

[P] In particular,
\[
 |E_{p^{-1/5}}|
       =\left(\frac1\pi+o(1)\right)p^{4/5}.
 \tag{34}
\]
For fixed \(t=10^{-3}\), the hole has asymptotic density \(2\arcsin(10^{-3})/\pi\) in \(G\).

[P] This establishes the scale of the proposed next step without an assumption about microscopic Jacobi statistics. The threshold \(1/5\), rather than \(1/4\) or \(1/2\), was chosen so that the main term is strictly larger in exponent than the known discrepancy error.

The stop rule can now be checked precisely.

| Input | [P] or [C] What it gives for \(\mathcal L_{p^{-1/5}}\) |
|---|---|
| No deleted modes | [P] Price 1, by \(\delta_a\). Does not address even the zero-frequency condition. |
| Fourier coherence | [P] Formula (17) applies for \(e-1<n/(r+1)\), asymptotic to \(r/2\). At the required hole size its Neumann parameter upper bound grows as \(p^{3/10}\). |
| Full prime determinant | [P] At this width (4) gives only \(e-1\le (5/2)(n-1)\), weaker than the trivial count. |
| R341 RNC, M1, C25 | [C] `coordination/checkpoints/round-341.md`, report and route implications: restrictions on field point sets and differences, not equations (18) at this frequency density. |
| R342 B2 and Corollary F | [C] `research/gpt-weighted-redei-342.md`, Section 4.4, and `research/claude-weighted-wronskian-342.md`, Section 4.3: support at most \(1.03r\) for every amplitude, or \(Kr\) for flat signed vectors. The extension problem allows arbitrary \(f\) on \(n/2\) spatial coordinates and \(p^{4/5}\) deleted characters. Neither gives (9). |
| R346 harmonic multiplier bounds | [C] `research/claude-independent-audit-jr-low-energy-346.md`, Sections 2.2-2.3: control fixed-harmonic test multipliers and diffuse rectangles; Xi gives (34), not (18) or (26). |
| R346 product test | [C] Same audit, correction K3: requires concentrated conditional spatial laws, which are not imposed here. |

[P] In particular, the rule does not reward a proof of the expected number of small singular values. That number is already known to the required order. Nor does it reward a bound on \(\mathcal L_t\) with \(t=p^{-\alpha r}\), which follows from this report's elementary argument.

[P] The square obstruction rules out a field-general solution to the next step, unlike a continuation criterion that merely strengthens an ordinary distribution bound: \(Z^\perp\subseteq E_{p^{-1/5}}\) at squares, so the extension price is infinite there.

### 5.5 What the target avoids, and what it does not

[P] **R340.** There is no decomposition into ranges of projective overlaps. No use is made of an exponent-saving high tail as evidence for a missing main range. The distribution (34) explicitly locates the next problem outside the range proved in Theorem 7.

[P] **R342-R344.** No sampling of signed amplitudes or fixed-proportion pair inequalities is involved in Lemma 2 or Theorem 4. The arithmetic input is a rank calculation plus a product over a complete density-scale matrix. The quartic and interval counterexamples show that rank and ambient contraction alone cannot establish EH.

[P] **R345-R346.** The extension assertion is neither a uniform estimate on arbitrary character rectangles nor an energy-stability theorem about them. The stop rule physically deletes \(\asymp p^{4/5}\) character coordinates rather than testing pairs of sets of \(O(r)\) characters.

[P] **Filter 13.** The new restrictions are mathematically substantive: exact zeros on an entire spectral arc, a two-sided Fourier supremum constraint, and extension at every coordinate. Ordinary dual feasibility is a system of one-sided Fourier inequalities, not this interpolation problem. In contrast to a restatement as a different normalization of a restricted singular value, (9) is an \(\ell_\infty\)-versus-\(\ell_1\) inequality, and the quartic and interval tests fail it by explicit signed functions.

[P] **What is not avoided.** The broad difficulty of passing from arithmetic nonvanishing to Archimedean control remains. Lemma 2 is a density-scale input, but its direct quantitative consequence (21) reaches only a hole of fewer than order \(r\) characters, at an exponentially small width.

[N] I regard this as a real risk that the route will stall. It is not justified to claim that a full-rank determinant solves a density-scale bounded-extension problem. The merit of this formulation is that the deficiency is now an identifiable extension-price estimate, with a concrete matrix, an explicit sufficient construction, and a stop rule whose scale can be checked before another round.

## 6. Cited inputs and status

| Input | Status and use |
|---|---|
| `research/fourier.md`, first paragraph and "Fourier formulas" | [C] Ordinary theta Fourier LP, product identity and sign-mask formulas. Used in Theorem 4 and Lemma 6. |
| `research/claude-a2-spectral-edge-325.md`, Section 0, (0.1) | [C] Full additive Paley identity. Used for (2), field-general. |
| `research/square-order-control.md`, first two sections | [C] Exact square Hoffman values and the annihilator control. Proposition 3 independently proves the relevant cross-block obstruction. |
| `research/square-order-control.md`, "A sector estimate that fails even at prime order" | [C] Dirichlet/reciprocity prime sequence for Theorem 9. The extension-price barrier itself is proved here. |
| `research/claude-independent-audit-campaign-target-345.md`, Section 2.7 | [C] Circle character identity and endpoint coset for (31). |
| `research/claude-independent-audit-jr-low-energy-346.md`, Sections 1-3 | [C] Scope of R346 harmonic tools and product-test limitation, used to assess the stop rule. |
| Kunisky, arXiv:2303.16475, Theorem 3.9, nonzero exponent vector, and Proposition 3.10 for nonexceptional characters | [C] Fixed finite-family equidistribution used in the quartic and interval controls. Not an input to Theorem 7. |
| Xi, arXiv:1809.04286, Theorem 1.1 | [C] Uniform discrepancy used in (33)-(34). Not an input to Theorem 7. |
| Lemma 2, Theorem 7 and Corollary 8 | [P] Proved here, unaudited. No imported quantitative restricted-isometry or interpolation theorem. |
| EH and (27) at positive fixed width | [N] Proposed open inequalities. No proof. |

[P] **Exact gaps.**

1. The proof of Theorem 7 uses only the number of sufficiently small singular values. Theorem 9 demonstrates why a proof covering arbitrary holes of positive density cannot work.
2. At the first proposed larger width the multiplier count is known, but the placement-sensitive correction in (26) is uncontrolled. Neither (28) nor (29) is of constant order there.
3. Even if the least-squares construction (26) fails, EH is not refuted; the nullspace of the interpolation constraints can be used to change the remaining Fourier coefficients.
4. EH alone does not currently give the full strip criterion by the direct probe calculation. Equation (14) identifies the loss, and (15) identifies a sufficient additional bound. The direct theta implication is unaffected.
5. No comparison between the rate in (22) and the unappended R200 quantitative rate is claimed.
6. Nothing proved here yields a fixed loss, let alone the constant of Conjecture 26.

## 7. Open lemma for the next round

[N: proposed, not proved] **Polynomial-width exact-hole extension.**

Let \(p\equiv1\pmod4\) be prime, \(r=\sqrt p\), \(S=\{1\}\cup D_+\), and
\[
 E=\{0\}\cup
 \left\{j\ne0:
 \left|\frac1r\sum_{x\in Q}\chi(1-x)j(x)\right|
                         \ge\sqrt{1-p^{-2/5}}\right\}.
\]
Prove, for every sufficiently large such prime,
\[
 \boxed{\displaystyle
   n\max_{x\in S}|f(x)|
       \le10\sum_{j\notin E}|\widehat f(j)|
      \qquad\text{for every complex }f
                      \text{ supported on }S.}
 \tag{35}
\]

[P] Equivalently, for every \(a\in S\), solve
\[
 F_{E,D_-}v=-F_{E,\{a\}},
 \qquad
 \left\|F_{E^c,\{a\}}+F_{E^c,D_-}v\right\|_\infty\le10.
 \tag{36}
\]
Here \(F\) is the ordinary unnormalized multiplicative Fourier matrix. One may first test the particular solution (26), but this should not be confused with the full feasibility problem (36).

[P] The hypothesis on the frequency set is explicit; its cardinality is \((1/\pi+o(1))p^{4/5}\) by (34). The conclusion is false at squares, where \(f=1_{\mathbb F_r^\times}\) makes the right-hand side zero.

[P] If proved, (35) gives
\[
 \theta_+(p)\le
       (1-p^{-2/5}/40)(\sqrt p-1).
 \tag{37}
\]
This would still be a vanishing relative gain, but it would verify a bounded extension estimate involving polynomially more than \(\sqrt p\) deleted modes. The constant-width question would then be the remaining campaign step.

### Finite diagnostic at \(p=4001\)

[P] Here \(n=2000\), \(d=1000\), and \(|S|=1000\). The proposed width is \(4001^{-1/5}\), approximately \(0.1904\). The exact defining threshold is the algebraic expression in (35).

[N: test prescription, not a reported computation] Use the following procedure.

1. Choose a primitive root \(g\) modulo 4001 and order \(Q\) by \(g^{2i}\), \(0\le i<2000\).
2. Compute \(k\) by the discrete Fourier transform of the exact sign vector \((\chi(1-g^{2i}))_i\), divided by \(\sqrt{4001}\).
3. Form \(E\) from the displayed inequality in (35), including the zero mode separately. Report \(|E|\) and the distance of the closest \(b_j\) to the cutoff.
4. For \(a=1\), form \(A\) and \(R\) from Section 4.9. If \(A\) is invertible, evaluate the actual price of (26). Report the smallest eigenvalue of \(A\) separately; it is not the extension price.
5. If the price exceeds 10, solve (36) as a complex second-order cone feasibility problem. Also solve its restriction to real inversion-even data at the marked coordinate. For that coordinate this restriction is lossless by the averaging in Theorem 4.
6. For an obstruction, produce a spatially supported \(f\) with
   \[
        \frac{2000|f(a)|}{\sum_{j\notin E}|\widehat f(j)|}>10.
   \]
   A single numerical failure is evidence against the proposed constant, not a refutation of the asymptotic statement.
7. Repeat the feasibility calculation with the quartic mask, a punctured square dilate, and the logarithmic interval. At a square such as \(q=43^2\), the subfield vector gives an exact infeasibility certificate independently of numerical precision.

[N] **Stop rule:** one additional round on (35). Stop if it neither proves the bound nor proves a stronger extension theorem that implies it. In particular, a larger microscopic width with only \(O(\sqrt p)\) deleted modes, a new endpoint count, a generic interpolation estimate on random holes, or a bound for only the diffuse part of a rectangle does not justify continuation. If (35) is proved, authorize at most one further round on fixed-width EH, subject to the user's decision.

## Verdict

[P] **Outcome (A) for the stated first step.** The full nonsquare-by-square Legendre block has rank \(n-1\) modulo the prime and a nonzero singular-value product. This gives a bounded simultaneous Fourier extension with a hole of width \(p^{-\lceil\sqrt p\rceil}\), and hence the explicit strict Hoffman improvement (22).

[P] The target EH would imply (G) directly by Theorem 4, without U(c), JR, or either half of C24. I withdraw the separate claimed implication to full strip dispersion; it needs the extra bound (15).

[P] Theorem 9 excludes cardinality-only extension at positive density. The quartic block, its punctured translates, the logarithmic interval and the square subfield all fail the appropriate fixed-width extension test.

[N] **Campaign status: open, with a hard stop.** The determinant acts at density scale, but the proved extension still deletes only \(O(\sqrt p)\) modes at an exponentially small width. The next lemma (35) must handle \(\asymp p^{4/5}\) actual modes. That is the proposed test of whether this new arithmetic input can move beyond the scale at which the last campaigns stopped. No fixed gain has been proved.

Sources
- On the clique number of the Paley Graph (problems 25-29) | Randomstrasse 101 (https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/)
- Linear programming bounds for cliques in Paley graphs (https://arxiv.org/abs/1907.05971?utm_source=openai)
-  (https://arxiv.org/pdf/2303.16475)
-  (https://arxiv.org/pdf/1809.04286)
- 2                 H.-L. WU (https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.205.pdf?utm_source=openai#page=2)
