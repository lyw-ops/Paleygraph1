# R210 independent research: a uniform gap for bounded multiplicative cosets

The separate R209 referee extension is valid in its stated prime and square-image class. One can make the gap quantitative: for integer \(B\ge1\), put
\[
\alpha_B=1-\frac{1}{16B-1}.
\]
If \(p\equiv5\bmod8\) is prime, \(K\subset Q\) is a nonempty local clique, \(K^{(2)}=\{x^2:x\in K\}\) is a clique, and \(U=K\sqcup(-K)\) is the union of \(1\le h\le B\) distinct cosets of \(G\le Q\), then
\[
\boxed{\quad 2|K|\le \max\{80B,\sqrt{\alpha_B(p-1)}+5\}.\quad} \tag{1}
\]
The resulting uniform asymptotic absolute normalized R208 score bound, even for arbitrary complex unit vectors on each such support, is \(\sqrt{\alpha_B}/8<1/8\). This is a loss for the specified supports, not a general clique bound. I use the referee's rectangular method with a slightly smaller excess threshold and count the degrees in a maximal minor using its actual row and column indices.

## The antipodal difference and mixed representation counts

Write \(g=|G|\), \(u=|U|=hg\), \(N=(p-1)/g\), and \(M=h^2g=hu\). Let \(\chi\) be the quadratic character and \(Q\) the nonzero squares. We have \(\chi(-1)=1\), \(\chi(2)=-1\); in particular a clique in \(Q\) cannot contain both \(x\) and \(-x\). For distinct \(x,y\in K\), cliquehood of \(K^{(2)}\) and
\(\chi(x^2-y^2)=\chi(x-y)\chi(x+y)\) imply \(\chi(x+y)=1\). Therefore, if \(r(z)=|\{(x,y)\in U^2:x-y=z\}|\), then
\[
r(0)=u,\qquad r|_{\mathbb F_p^\times\setminus Q}=1_{2U},\qquad
\sum_{z\in Q}r(z)=u^2-2u .
\]
In particular there is exactly one ordered pair for each nonsquare difference \(2x\), namely \((x,-x)\). No invariance under multiplication by all of \(U\) is needed. The full-field quadratic sign matrix satisfies \(S^2=pI-J\) by the two-character correlation. Its Rayleigh quotient on \(1_U/\sqrt u\) is \(u-3\), so
\[
(u-3)^2\le p,\qquad M-N\le 6h-\frac8g<6h. \tag{2}
\]

For \(c\) nonsquare, set \(\rho_c(z)=|\{(x,y)\in U^2:x+cy=z\}|\). Then \(\rho_c(0)=0\). The mixed energy splits by the sign of nonzero \(z\):
\[
\sum_z \rho_c(z)^2=\sum_z r(z)r(z/c)
=u^2+\sum_{x\in U}\{r(2cx)+r(2x/c)\}. \tag{3}
\]
The square \(z\)'s that contribute satisfy \(z/c\in2U\); the nonsquare \(z\)'s that contribute lie in \(2U\). If \(u_1,\ldots,u_h\) represent the input cosets, write each ordered pair uniquely as \(x=u_i b,\ y=u_jab\) with \(a,b\in G\). For a fixed \(i,j,a\), the sums are \(b(u_i+cu_j a)\); they cover the output \(G\)-coset once. Thus \(\rho_c(z)\) for \(z\ne0\) is the multiplicity \(\nu_c(z^g)\) in the \(M\)-letter list
\[
\{(u_i+cu_j a)^g:1\le i,j\le h,\ a\in G\}.
\]
All letters are nonzero \(N\)-th roots of unity. If \(e_c=M-|\operatorname{supp}\nu_c|\), then
\[
e_c\le \sum_y\binom{\nu_c(y)}2
=\frac{1}{2g}\biggl(\sum_z\rho_c(z)^2-u^2\biggr). \tag{4}
\]
The \(g\) is the output orbit size; the \(2\) converts an ordered collision into an unordered pair. The excess need not equal the pair count at multiplicity at least three. Multiplying \(c\) by an element of \(G\) permutes the list. There are exactly \(N/2\) distinct nonsquare parameters \(T=c^g\), each with fiber size \(g\) since \(G\subset Q\). For fixed \(x\in U\), both \(2cx\) and \(2x/c\) traverse \(Q\) once as \(c\) traverses the nonsquares. Summing (4), first over nonsquares \(c\) and then dividing by the further factor \(g\) for parameter fibers, gives the exact total pair count
\[
\sum_T\sum_y\binom{\nu_c(y)}2=\frac{u(u^2-2u)}{g^2}=h(M-2h).
\]
For any cutoff \(d\ge0\) the number \(R\) of distinct parameters with \(e_c\le d\) therefore satisfies
\[
R\ge \frac N2-\frac{h(M-2h)}{d+1}. \tag{5}
\]

## Polynomial window and full rectangular rank at zero

Let \(P_T(W)\) be the product of \(1-yW\) over the \(M\)-letter list with multiplicity, initially with \(c\) an indeterminate. The \(W^j\) coefficient has \(c\)-degree at most \(gj\) and is unchanged under \(c\mapsto ac\) for every \(a\in G\). Since \(G\) has an element of order \(g\), every nonzero coefficient has exponent divisible by \(g\). Hence \(P_T\) is a polynomial in \(T=c^g,W\), with \(W^j\) coefficient of \(T\)-degree at most \(j\). The inverse \(P_T^{-1}=\sum_{j\ge0} A_j(T)W^j\) has the same degree bound \(\deg_T A_j\le j\) by the coefficient recursion and \(P_T(0)=1\).

Use the cutoff and indices
\[
d=4h-1,\qquad S=(N-M)_++d+1,\qquad L=h+d .
\]
Consider the \(L\)-by-\((d+1)\) matrix with entries \(A_{S+i-j}(T)\), \(0\le i<L,\ 0\le j\le d\). The smallest index is at least \(1\). For a good parameter, let \(E\) be the product of the excess copies of factors \(1-yW\), and let \(D\) be the product of the missing factors from all \(N\) possible letters. Then \(E(0)=1\), \(\deg E=e_c\le d\), and
\[
\frac{E}{P_T}=\frac{D}{1-W^N},\qquad
\deg D=N-M+e_c<S.
\]
This remains true for \(M>N\); the actual support size is at most \(N\), so \(N-M+e_c\ge0\). The coefficients at \(S,\ldots,S+L-1\) vanish provided the last index is \(<N\). The latter is exactly \(\min(N,M)>9h-2\), since \(S+L-1=(N-M)_++9h-2\). The nonzero coefficient vector of \(E\) is therefore in the kernel at every good parameter.

At \(T=0\), write \(B_0(W)=\prod_i(1-u_i^gW)\); then \(P_0(W)=B_0(W)^u\) and \(\deg B_0=h\). Suppose a polynomial \(E\ne0\), of degree at most \(d\), gives a kernel vector at zero. With \(F=E B_0^{-u}\), take the truncation \(D=[F]_{<S}\). It is nonzero since \(B_0(0)=1\) and \(\operatorname{ord}_0 E\le d<S\), and the kernel equations give \(F-D=O(W^{S+L})\). From \(B_0F'=(B_0E'-uB_0'E)B_0^{-u}\), the polynomial
\[
B_0 E D'-(B_0 E'-uB_0'E)D
\]
vanishes to order at least \(S+L-1\). Its degree is at most \(S+h+d-2=S+L-2\). It is identically zero, yielding \((D B_0^u/E)'=0\). This does not in itself force a constant in characteristic \(p\). If \(M+S-1<p\), the reduced numerator and denominator both have degree \(<p\) (the numerator before reduction has degree at most \(M+S-1\)). In lowest terms \(P/Q\), \(P'Q-PQ'=0\) gives \(P\mid P'\) and \(Q\mid Q'\), hence both derivatives vanish and both polynomials are constant. But if \(M>d\) the original numerator has degree \(\deg D + M>d\ge\deg E\), impossible for a constant ratio. This proves full column rank at zero. It applies in prime characteristic under the stated degree test, not if \(p\) is replaced by the cardinality of a proper extension.

Consequently some maximal minor, with row indices \(i_a\), has determinant nonzero at \(T=0\). For any permutation of its columns each product has \(T\)-degree at most
\[
(d+1)S+\sum_a i_a-\sum_{j=0}^{d}j
\ \le\ (d+1)(S+h-1)=4h\big((N-M)_++5h-1\big). \tag{6}
\]
The inequality selects the largest possible \(d+1\) indices \(h-1,\ldots,h+d-1\). The determinant vanishes at every one of the \(R\) good distinct values \(T\), so its degree bounds \(R\). This does not require any one prescribed minor to work.

The same proof also checks the R209 referee's original \(d=4h\). In that case the last index is \((N-M)_++9h\), and the refined degree bound is \((4h+1)((N-M)_++5h)\), at most the referee's original bound. Along a hypothetical critical sequence with fixed \(h\), both \(N,M\) tend to infinity and \(M/N\to1\); the window fits, \(M+S-1<p\), the degree is \(o(N)\) on either side of \(N=M\), and (5) gives more than a fixed positive proportion of \(N\) good values. This directly verifies the referee's contradiction; the choice \(d=4h-1\) is for the sharper explicit finite inequality below.

## Both signs and an explicit bound

Use the rank and window argument when \(g\ge2\) and \(\min(N,M)\ge10h\). The window fits and \(M>d\). Also \(M+S-1=\max(M,N)+4h-1<2N+1\le p\), by \(M-N<6h\) in (2). Thus (5)–(6) give
\[
2N-M+2h\ \le\ 16h\big((N-M)_++5h-1\big). \tag{7}
\]
If \(M\le N\), rearrange to
\[
(16h-1)M\le (16h-2)N+16h(5h-1)-2h .
\]
Multiplying by \(g/(16h-1)\) gives \(u^2\le\alpha_h(p-1)+(5-13/(16h-1))u\le\alpha_B(p-1)+5u\). The positive root of this quadratic is at most \(\sqrt{\alpha_B(p-1)}+5\). If \(M>N\), (7) and \(M-N<6h\) give \(N<16h(5h-1)+4h\) and \(u=M/h<80h-6\). Outside the tested window: \(g=1\) gives \(u=h\le B\); \(M<10h\) gives \(u<10\); and \(N<10h\) gives \(u<16\) by (2). These cover both signs and all small parameters, giving (1). The leading bound for \(h=1\) is \(\alpha_1=14/15\); this recovers the leading R209 constant, not necessarily its sharper finite-case constants.

For the normalized R208 score use \(n=(p-1)/2\), \(b=3/4+1/n\), zero diagonal and the edge-entry Hasse bound \(\sqrt p/4+b\). For a complex unit vector \(v\) supported on \(K\), \(\sum_{x\ne y}|v_xv_y|=\|v\|_1^2-1\le |K|-1\). Hence
\[
\frac{|v^*Cv|}{p}\le \frac{|K|-1}{p}\left(\frac{\sqrt p}{4}+b\right).
\]
In particular, for fixed \(B\) the normalized score has uniform limsup at most \(\sqrt{\alpha_B}/8\); the same upper bound applies to the convex hull of trace-one rank-one clique-supported witnesses in this class. An explicit eventual score loss from \(1/8\) is \(\epsilon(B)=(1-\sqrt{\alpha_B})/16\). An explicit eventual size loss from \(|K|/\sqrt p=1/2\) is \((1-\sqrt{\alpha_B})/4\). The constants are uniform over \(1\le h\le B\), so no choice of subsequence or fixed \(h\) within a sequence is needed.

For example, both eventual losses hold once \(p\ge\max\{5,(80B)^2/\alpha_B,(32/(1-\sqrt{\alpha_B}))^2\}\). At that threshold (1) gives \(|K|-1\le\sqrt{\alpha_B}\sqrt p/2+3/2\). Using \(b\le5/4\), the extra normalized score above \(\sqrt{\alpha_B}/8\) is at most \(1/\sqrt p+15/(8p)\le2/\sqrt p\); (1) gives the size loss directly.

## Independent exact controls

Replay from the repository root:

    python3 -B research/paley-210-coset-controls.py

The checker uses primitive-root exponent orbits for the direct field computation, binomial-series convolutions for the zero-parameter rank, and exact formal multiplication in \(\mathbb F_p[c,W]\) for separate interpolation/root-count controls. It does not import the R209 checker. No numerical eigensolve or floating-point calculation is involved.

- **Actual two-coset doubled clique:** at \(p=853\), \(g=6\), \(h=2\), the checker finds two possible second cosets in normalized unions containing \(G\); the quoted representatives \((1,56)\) give \(K=\{1,56,220,221,378,419\}\). It verifies both cliques, the antipodal difference property, and that \(G\) is the entire multiplicative stabilizer (so the union is not a single coset of a larger subgroup). For every one of the 71 nonsquare parameters it compares the direct representations of \(x+cy\), counted by field value and by output orbit, to the formal quotient list and difference convolution. The excesses are \(0,1,2\) with frequencies \(43,16,12\); the sum of the excesses and of the unordered collision counts are both 40. All 71 parameters pass the explicit polynomial-window kernel test with \(d=7\).
- **Inherited singular first minor:** at \(p=397\), \(g=6\), \(h=3\), with the R209 cutoff \(d=12\), all 496 normalized choices containing \(1\) have full column rank, and just one first square minor is singular: the letters \((1,34,362)\). On those letters the minor using zero-based rows \(0,\ldots,11,14\) is \(322\bmod397\). With \(d=11\) the first minor is nonsingular for all 496 choices at this prime.
- **New singular first minor at the sharpened cutoff:** at \(p=941\), \(g=10\), \(h=3\), \(N=94\), \(M=90\), \(d=11\), three of the 1035 normalized choices have singular first minors, while every rectangular matrix has full column rank. The letter tuple \((1,428,557)\) gives determinant \(645\bmod941\) using rows \(0,\ldots,10,12\). The two specified singular-minor tuples are algebra controls, not admissible doubled cliques.

The separate degree/root controls have \(h=2,d=7\) and do not have the antipodal difference property. They test the polynomial coefficient bound, actual good dilations when present, and a synthetic list at the maximum admitted excess even when there are no actual good dilations. In each example the synthetic list concentrates all \(d\) extra copies on one letter, so unordered collision count strictly exceeds duplicate excess. The determinant degree was computed over the full parameter field (including parameters outside the power image) by finite differences; the index bound for the chosen rows is \(<p\), so evaluation determines the determinant polynomial.

| \(p,g\) | \(N-M\) | Window | Determinant degree / index bound | All roots in \(\mathbb F_p\) | Actual good nonsquare parameters |
|:---|---:|:---|---:|---:|---:|
| \(157,6\) | \(2\) | \(10,\ldots,18\) | \(80/80\) | 19 | 7 |
| \(197,7\) | \(0\) | \(8,\ldots,16\) | \(64/64\) | 0 | 0 |
| \(757,14\) | \(-2\) | \(8,\ldots,16\) | \(64/64\) | 0 | 0 |

## Verdict

**Supported for all fixed orbit budgets under the exact R210 hypotheses.** The positive loss is a proof, not an inference from the controls. Only the prime-field Rayleigh identity, the antipodal differences, and the polynomial rank/count argument enter the size bound. An entrywise Hasse bound converts it to the score statement without requiring a sign restriction on the witness. The original R209 accepted theorem was the odd-order single-subgroup-coset class, with a different binomial specialization and no rectangular argument in its accepted scope. The exact square-order controls at \(25,49\) lack the antipodal nonsquare premise; the order-125 control has characteristic five, so it cannot validate the degree-versus-characteristic argument at the cardinality. None establishes the multi-coset prime theorem.

The square-image clique condition and the exact union of at most \(B\) full subgroup cosets are separate structural hypotheses. Divergence of the normalized unweighted multiplicative energy \(\sum_a m_K(a)^2/|K|^2\), where \(m_K(a)=|K\cap aK|\), does not supply either premise in this argument. The gap \(\epsilon(B)\) also tends to zero with the permitted orbit count. This theorem does not exclude general large high-energy prime cliques, general PSD duals, or decide the ordinary prime Lovász theta limit.

**Discriminating next test:** work on the weighted trace second moment \(\sum_{a\ne1}m_K(a)\tau(a)^2\) for general large high-energy prime cliques. A bound \((1-\eta)p^2\) for fixed \(\eta>0\) bounds the zero-diagonal trace block in Frobenius norm by \(p\sqrt{1-\eta}\), giving \(\lambda_{\max}(C_{KK})\le b+p\sqrt{1-\eta}/8\) (the centered constant term is \(bI-bJ\)). This removes both structural hypotheses precisely where the earlier size and unweighted-energy tests do not already give a loss. Conversely, cliques violating the weighted criterion should be tested for a large signed eigenvalue; a violation by itself is not a score witness. No bound for the general PSD completion dual follows even from a successful test.
