# R342 line B2: a weighted Redei-remainder minor toward U(c)

Worker: GPT Astra (gpt-6.2-astra) through one OpenAI API call with web search and no repository access; prompt SHA-256 and inlined files in coordination/round-342-inflight.json; raw output coordination/drafts/round-342-gpt-weighted-redei-raw-output.md, reproduced below unchanged. Unaudited worker report.

## 1. Result

[P] **Outcome (A), for a support-restricted weighted edge.** For every sufficiently large prime \(p\equiv1\pmod4\), every \(A\subseteq D\) of size at most \(1.03\sqrt p\), and every complex \(f\) supported on \(A\),
\[
             |\langle f,Mf\rangle|\le \frac{199}{200}\|f\|_2^2.
\]
[P] The first step is to apply the R341 minor **after inversion about each anchor**. Its wrong-sign count then controls a signed triangle sum, not an unsigned indicator Rayleigh quotient. A weighted version controls the third trace of a diagonally weighted compression. Its second trace is small enough at this support scale to exclude an outlier of either sign.  
[P] No restriction on the signs, phases, number of levels, or ratios of the nonzero amplitudes remains at this scale. The restriction on support remains essential to the proof.

## 2. Line plan

- [P] **Class and constant:** all complex functions of support at most \(1.03\sqrt p\) on \(D\), with \(c_F=1/200\). More generally, the same operator bound holds for a mask \(0\le h\le1\) of total mass at most \(1.03\sqrt p\), with \(T\) replaced by \(h^{1/2}Th^{1/2}\), where \(T_{xy}=\chi(x-y)/\sqrt p\) on the whole field.
- [P] **First step:** bound the weighted signed triangle count by \(0.88(\sum h)^3+o(p^{3/2})\) in the critical mass range. **Next two steps:** convert this to the weighted edge by a second-trace budget (done); obtain a two-anchor estimate at a larger support scale (open, Section 6).
- [P] **Payment to U:** the theorem excludes all near-edge vectors concentrated sufficiently closely in \(\ell_2\) on \(1.03\sqrt p\) coordinates. To get U one still needs the edge bound for vectors *not* so concentrated. Given the theorem, that complementary bound is equivalent to U, not an independent easier reduction. Section 6 instead proposes a finite-scale next step.
- [C] **Record correction:** the indicator gap in `research/claude-independent-audit-weighted-stepanov-341.md`, Sections 2.3 and 6.1, is uniform for \(|A|\le K\sqrt p\) at fixed \(K\), not for unrestricted \(|A|\). I use the source's scope, not the broader wording of the brief.
- [P] **Square control:** anchored inversion works on squares, as does every spectral and sampling step below. The minor's nonvanishing does not. On the subfield minus \(0,1\), every distinct triangle has positive sign and the normalized indicator quotient tends to one.
- [P] **Filters:** the only arithmetic input is a growing Redei minor; the trace concerns a small weighted compression, not the full matrix, and its decisive cancellation estimate is false on squares (filters 1, 2, 4). This is not the frequency operator of filter 3, an HP subset or linear Stepanov argument, or a theta certificate (5, 6). It uses none of the codes, endpoint measurements, repairs, Jacobi-angle bounds, critical-branch incidence estimates, or completions of filters 7-12. The weighted triangle inequality is not a Fourier conditioning or inverse formulation of U (13).
- [P] **Stop rule:** require a uniform gap for **all complex amplitudes**, including balanced signs, at a support cutoff **above** \(\sqrt p\); specifically require \(199/200\) at \(1.03\sqrt p\). Neither an interior two-level example nor a gap near an indicator counts. Section 4.5 checks this against the known bounds.

## 3. Literature check

[C] Di Benedetto, Solymosi and White, *On the directions determined by a Cartesian product in an affine Galois plane*, arXiv:2001.06994, Theorem 1, treat \(A,B\subset\mathbb F_p\) with both sizes at least two and \(|A||B|<p\). Their lower bound \(|A||B|-\min(|A|,|B|)+2\) counts directions, not the multiplicity deficit used below. The relevant input here is the project extension at \(k>0\), specifically (1') of `research/claude-second-audit-direction-theorems-341.md`, Section 2. ([arxiv.org](https://arxiv.org/abs/2001.06994))

[C] The closely related spectral literature distinguishes two questions relevant to this result. Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Conjecture 1.9, conjectures a rescaled minimum edge for independent-set localizations, including \(a=2\); it is not an unconditional edge estimate. Satake, *On the restricted isometry property of the Paley matrix*, arXiv:2011.02907, obtains a sparsity-exponent improvement **conditionally** on the Paley graph conjecture. The result below improves a constant at exponent \(1/2\), not that exponent. ([arxiv.org](https://arxiv.org/abs/2303.16475?utm_source=openai))

[C] I also checked the finite-geometry literature on multiset projections, in particular *Multisets with few special directions and small weight codewords in Desarguesian planes*, arXiv:2411.19201. Its statistic is the number of special directions. The weights below are inclusion probabilities in an anchored triangle count, not projection multiplicities modulo the characteristic. I found neither the weighted estimate below nor a proof of U in the sources checked. This is not a priority claim. ([arxiv.org](https://arxiv.org/abs/2411.19201?utm_source=openai))

## 4. Statements and proofs

### 4.1. What is needed from the minor

[P, using (1') as cited] Write \(r=\sqrt p\), \(t=\lfloor0.99r\rfloor\). For all sufficiently large eligible primes and every \(V\subseteq\mathbb F_p\) with \(v=|V|\ge t\),
\[
 \left|\sum_{x,y\in V}\chi(x-y)\right|\le 0.88\,v(v-1).                 \tag{1}
\]

[P] **Proof.** First take \(v=t\), \(L=t(t-1)\), and let \(B\) count the ordered nonsquare differences. For \(j(u)=t^2-|V-uV|\), (1') gives, for \(2k<L\),
\[
 \sum_{\chi(u)=-1}\min(j(u),k+1)
 \ \ge\ (k+1)\left(\frac{p-1}{2}-(p-L+k-1)\right).
\]
A projection fiber of size \(s>0\) contributes \(s(s-1)\ge2(s-1)\) ordered collisions. Summing collisions on nonsquare slopes counts exactly \(2B(L-B)\): it pairs two nonzero differences of opposite signs. Hence with \(k=\lfloor0.24p\rfloor\),
\[
 \frac{B(L-B)}{p^2}\ge 0.24(0.9801-0.5-0.24)-o(1)
 =0.057624-o(1).
\]
Here \(2k<L\) eventually. If \(\min(B,L-B)\le0.06L\), the left hand side is at most \(0.06(0.94)(0.9801)^2+o(1)<0.055\). Thus both signs have proportion at least \(0.06\). For \(v>t\), average the result over a uniform \(t\)-subset; every ordered distinct pair has inclusion probability \(t(t-1)/(v(v-1))\). This proves (1). The constant uses the sharpened degree budget, not merely the \(p/40\) estimate. \(\square\)

[C] The prime step in (1') is exactly `research/gpt-direction-theorems-341.md`, Section 4.1, checked in Sections 1-3 of both direction audits: a reduced rational function of zero derivative with numerator and denominator of degrees below \(p\) is constant. In the square subfield example the corresponding function can be \(X^r\); the retained coefficient column vanishes. The explicit thresholds \(p>577\) and \(p>101\) of the second audit, Section 4, apply to C25 and the \(p/40\) conclusion respectively, **not** to the \(0.06\) proportion asserted here. The strict asymptotic margin above suffices.

### 4.2. Anchoring turns the indicator estimate into a triangle estimate

[P] For a finite field of odd order \(1\bmod 4\), define
\[
 \tau(a,x,y)=\chi((a-x)(x-y)(y-a)),\qquad
 H(V)=\sum_{a,x,y\in V}\tau(a,x,y).
\]
Repeated vertices contribute zero. At primes in the range of (1), if \(v\ge t+1\), then
\[
                         |H(V)|\le0.88\,v(v-1)(v-2).                   \tag{2}
\]

[P] **Proof.** Fix \(a\in V\) and form the set
\[
                  V_a=\{(x-a)^{-1}:x\in V,\ x\ne a\}.
\]
For \(x,y\ne a\), the difference of their images is \((y-x)/((x-a)(y-a))\). Since a nonzero quadratic character equals its reciprocal and \(\chi(-1)=1\),
\[
             \chi((x-a)^{-1}-(y-a)^{-1})=\tau(a,x,y).
\]
The map is injective. Consequently the **signed** sum over the slice anchored at \(a\) is exactly the unsigned-indicator character form of \(V_a\). Apply (1) to its \(v-1\) points, then sum over the anchors. No comparison of the cross term of two level sets is involved. \(\square\)

[P] This specifies which minors are used: in each anchor chart, use the R341 high-coefficient minor on the Cartesian square of a \(t\)-subset of \(V_a\). It is important that (1') is ambient, not restricted to subsets of \(D\): \(V_a\) need not lie in \(D\). Over a square field the identity still holds, but inversion about a subfield anchor takes the punctured subfield back into the subfield. Every such anchor exhibits precisely the wrong control for (2).

### 4.3. Weighted first step

[P] Let \(h:\mathbb F_p\to[0,1]\), \(s=\sum_x h(x)\), and
\[
               H(h)=\sum_{a,x,y}h(a)h(x)h(y)\tau(a,x,y).
\]
Uniformly for \(0.995r\le s\le1.03r\),
\[
                         |H(h)|\le0.88s^3+O(r^2).                       \tag{3}
\]
In particular no denominator, granularity, or bound on the number of levels of the weights occurs in the error.

[P] **Proof.** Independently include \(x\) in a random set \(V\) with probability \(h(x)\). Then \(\mathbb E H(V)=H(h)\) exactly, because all terms with coincident indices are zero. Write \(Z=|V|\). It has mean \(s\) and variance at most \(s\). On \(Z\ge t+1\) use (2); on \(Z\le t\) use the trivial count of ordered triples. Thus, writing \((Z)_3=Z(Z-1)(Z-2)\),
\[
 \begin{split}
 |H(h)|&\le0.88\,\mathbb E(Z)_3+0.12\,t^3\,\Pr(Z\le t),\\
 \mathbb E(Z)_3&=\sum_{a,x,y\ {\rm distinct}}h(a)h(x)h(y)\le s^3,\\
 \Pr(Z\le t)&\le s/(s-t)^2=O(1/r).
 \end{split}
\]
This proves (3). Sampling alone is field-general. At squares the subfield mask has \(s=r\), \(H(h)=r(r-1)(r-2)\), refuting (3) by order \(r^3\), rather than by an error comparable with the sampling loss. \(\square\)

### 4.4. Conversion to an edge for every amplitude

[P] **Weighted compression theorem.** Put \(L_h=\operatorname{diag}(\sqrt h)\,T\,\operatorname{diag}(\sqrt h)\). Uniformly for \(0\le h\le1\) with \(\sum h\le1.03r\), for sufficiently large eligible primes,
\[
                              \|L_h\|\le0.995.                            \tag{4}
\]

[P] **Proof.** Two exact identities are
\[
 b:=\operatorname{tr}L_h^2=\frac{s^2-\sum h^2}{p},
 \qquad
 d:=\operatorname{tr}L_h^3=\frac{H(h)}{r^3}.
\]
They follow by multiplying entries, with no trace approximation. If \(s\le0.995r\), the first identity gives (4). Otherwise \(b\le1.03^2\), and (3) gives \(|d|\le0.88(1.03)^3+O(1/r)\).

[P] Let \(\lambda\) be an eigenvalue of largest modulus and \(u=|\lambda|\). The other eigenvalues \(\lambda_i\) have squared sum \(b-u^2\); hence their cubed absolute sum is at most \((b-u^2)^{3/2}\). In particular
\[
                  |d|\ \ge\ u^3-(b-u^2)^{3/2}.                         \tag{5}
\]
If \(u\ge0.995\), the right hand side is at least
\[
        (0.995)^3-\big((1.03)^2-(0.995)^2\big)^{3/2}>0.966,
\]
whereas \(0.88(1.03)^3<0.962\). The fixed margin absorbs the uniform error. This proves (4). \(\square\)

[P] **Specialization.** Take \(h=1_A\), \(A\subseteq D\). The nonzero block is precisely the principal matrix \(M_A\), so (4) bounds every complex quadratic form on \(A\). In particular the support cutoff does not require the positive and negative parts to have comparable sizes.

[P] **Why the low trace degree is legitimate.** The second trace here is at most \(1.0609\). Thus one eigenvalue near one would leave little squared mass available for cancellation in the third trace. For \(h=1_D\) the second trace is of order \(p\), and the argument gives no such conclusion. Also, (3) is prime-specific signed cancellation, not a term-by-term absolute estimate valid on every field. At \(q=r^2\), \(h=1_{\mathbb F_r\setminus\{0,1\}}\) gives norm at least \((r-3)/r\) on \(D\). Equations (5) and the trace identities themselves remain true there.

### 4.5. Check of the stop rule

[C] R325 Theorem A gives \(1-\frac32|\sum f|^2/p\) for a unit vector. This makes no saving for balanced signs and only \(O(p^{-1/2})\) saving even at the largest possible sum on this support scale. Theorem B transfers the problem to the centred edge. Theorem C needs information on that edge to give a uniform saving; its conjectural hypothesis is not available. Theorem D gives strictness at each prime without a rate. The norm bound gives one. The indicator estimate and the small-weight perturbation of the line A audit, Section 6.3, do give open neighborhoods of some tests; they do not give the stated uniform result.

[P] **A black-box check, not a Paley counterexample.** Take \(m\) the largest even integer at most \(r\), let \(z\in\{\pm1\}^m\) be balanced, and consider the zero-diagonal block \(B=(zz^{\mathsf T}-I)/r\). Extend it by zero coordinates to dimension \(|D|\). Its norm is \((m-1)/r<1\), tending to one, on the centred vector \(z\). Every nonempty indicator has upper quotient at most \(m/(2r)\): if it picks \(a\) plus and \(b\) minus entries, then \((a-b)^2\le (m/2)(a+b)\). It also satisfies the trivial small-support entry bound. Thus even indicator tests on *all* subsets show a strong saving in this model. The normalized constant has image of norm \(O(1/r)\); the top eigenvector has sum zero. In fact the quadratic-form conclusion of Theorem A holds here: on \(z^\perp\), \(B\le0\) and \(I-3J/(2p)\ge0\), while on \(z\) the latter operator is the identity. The block is consistent with strictness, centring, and perturbative savings, yet fails the stop rule. What it lacks is (2): its unnormalized sign on **every** distinct triangle in the block is \(+1\). The new input beyond the cited black-box bounds is the identity connecting these triangle signs to a prime Redei minor in another chart.

## 5. Inputs and remaining gaps

[C] The sole arithmetic inequality used without reproving its polynomial argument is (1') under \(t^2<p,\ 2k<t(t-1)\). Its proof and audit locations are `research/gpt-direction-theorems-341.md`, Sections 4.1-4.2; `research/claude-independent-audit-direction-theorems-341.md`, Sections 1-3, correction D1; and `research/claude-second-audit-direction-theorems-341.md`, Sections 1-4. These are project proofs with agent audits, not human certification. Corollary S of line A is a comparison, not an extra premise.

[P] **Quantitative remaining class.** For a unit \(f\) on \(D\), let \(A\) be its \(\lfloor1.03r\rfloor\) largest coordinates in modulus and \(\eta=\|f1_{D\setminus A}\|_2\). By (4) and \(\|M\|\le1\),
\[
 \langle f,Mf\rangle
 \le 0.995(1-\eta^2)+2\eta\sqrt{1-\eta^2}+\eta^2.
\]
For \(\eta\le10^{-3}\) this is less than \(0.998\). Thus the remaining top-edge problem can exclude even this neighborhood of the sparse class, but no bound is proved for its complement. This last perturbation is field-general conditional on (4); it is **not** the stop-rule achievement.

[C] The structured-law reduction and the separate diffuse obligation are in `research/claude-dispersion-proof-route-324.md`, Sections 2-3, with the scope correction in `research/claude-independent-audit-weighted-stepanov-341.md`, Section 6.1. Nothing here shows that the vectors needed by that reduction have small support or small \(\eta\). Neither half of C24 nor (G) is discharged.

## 6. Open lemma for the next round

[N, proposed, not proved] **Two-anchor test at twice the square-root scale.** For \(A\subseteq D\), \(r\le |A|\le2r\), put
\[
 P_{ab}(A)=\sum_{x\in A}\chi((x-a)(x-b)).
\]
Is it true, uniformly for large eligible primes, that
\[
                     \sum_{a\ne b\in A} P_{ab}(A)^2\le0.99p^2?           \tag{6}
\]
Here the sum is over ordered distinct anchors. The question concerns the actual aggregate, not a pointwise bound for each anchor pair.

[P] **Payoff and square check.** The entries of \(T_A^2\) are \(P_{ab}(A)/p\), with \(P_{aa}=|A|-1\). Thus (6) gives \(\operatorname{tr}T_A^4\le0.99+O(p^{-1/2})\), a gap for arbitrary complex amplitudes up to \(2r\). On squares start with the subfield minus \(0,1\) and add two points of \(D\) to reach \(r\). Its norm is at least \((r-3)/r\) by restriction, so its fourth trace is at least \((1-3/r)^4\); the diagonal contribution is \(O(1/r)\). Hence (6) fails eventually. A finite diagnostic is \(p=4001\), \(64\le |A|\le126\): compute the integer matrix of the \(P_{ab}\), discard its diagonal, and compare its squared sum to \(0.99(4001)^2\). No numerical run is claimed.

[P] **Where the present minor stops.** In the chart \(u=(x-a)^{-1}\), for \(x\ne a\) the summand of \(P_{ab}\) becomes \(\chi(1+(a-b)u)\). It is a **single row sum** on the transformed set. The anchored minor used in (2) controls the *signed total* of such row sums, not their sum of squares. Squaring its conclusion cannot prove (6). This identifies the statistic a two-anchor extension must control without proposing a full-matrix trace proof.

## Verdict

[P] **Outcome (A), subject to independent audit.** Anchoring the R341 Redei minor by inversion gives the weighted signed triangle estimate (3). The resulting second- and third-trace comparison proves a \(1/200\) spectral gap for **every complex amplitude on every support of size at most \(1.03\sqrt p\)**, and more generally the mask bound (4). The result fails on the square subfield for the stated arithmetic reason. Larger, nonconcentrated supports remain open; the next proposed test is (6), not U in another normalization.

Sources
- On the directions determined by a Cartesian product in an affine Galois plane (https://arxiv.org/abs/2001.06994)
- Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs (https://arxiv.org/abs/2303.16475?utm_source=openai)
- Multisets with few special directions and small weight codewords in Desarguesian planes (https://arxiv.org/abs/2411.19201?utm_source=openai)
