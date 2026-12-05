# Review of square-field prefix energy, round 305

## Independent initial outline

Written before opening the attachments. I would first telescope the finite path from the true zero start. An endpoint bound controls the cost of that path, while the single marked coordinate must account for the missing mass in a positive dual test. To turn this into a column estimate one needs the counting first norm, a second test to control cancellation, and a comparison of the resulting first moment with its columnwise maximum. The endpoint enters the path estimate. The maximum must include the endpoint and controls how close a column must come to extremality.

For the arithmetic step I would use a nonnegative polynomial concentrated near the extremal phase, integrate it against Haar measure, then bound the difference for the finite spectrum by summing its Fourier coefficients against the available moment errors. The degree must be chosen jointly with the angular tolerance. A pointwise fixed-degree limit cannot justify an increasing degree. Both character lifts, any exceptional character, and the normalization by the number of columns matter. For the proposed product law I would optimize the degree only after seeing the exact concentration scale, separating small degrees and large endpoint energy. For the displayed fixed-width product, replacing the endpoint by the inclusive maximum gives a fifth power on the left and hence the exponent one tenth.

Finally I would compare the horizons and weights before transporting any estimate to Abel energy, retaining the original boundary contribution in any signed summation by parts. Finite examples can test signs, indexing and concentration. An upper bound on the genuine deficit still needs an upper estimate for the physical orbit.

## Scope and finite endpoint

Both proposed bounds follow with absolute constants on all sufficiently large \(q=r^2\), for every odd prime power \(r\). The finite witnesses give an estimate in the single endpoint \(E_h\). A separate counting-norm estimate on the mass they force into a small set gives the inclusive maximum \(M_h\).

Write \(H=(\mathbb F_q^\times)^2\), \(n=|H|=(r^2-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\). Physical sites are characters of \(H\), with the trivial character indexed by \(0\). Work on the ordinary side with the real symmetric Fourier multiplier \(K\) of symbol \(\chi(1-u)\) on \(H\), where \(\chi(0)=0\). For \(j=\mathbf1/\sqrt n\), \(Kj=0\) and \(K^2=P=I-jj^*\). Use the counting inner product throughout. The true orbit has
\[
 x_0=0,\qquad \phi_t(i)=\sqrt{x_t(i)^2+4\mathbf1_{i=0}},\qquad
 2x_{t+1}=x_t+K\phi_t .
\]
Consequently \(x_t\perp j\). Changing \(K\) to \(-K\) negates every \(x_t\), leaves \(\phi_t\) and \(Kx_t\) invariant under simultaneous reflection, interchanges \(U^+,U^-\) below, and negates the marked angle. This proves the side transfer at every time.

For integer \(2\le h\le b\), average uniformly over \(0\le t<h\). Put \(F=\operatorname{Av}\phi_t\), \(X=\operatorname{Av}x_t\), \(U^\pm=(F\pm X)/2\), \(\mu_t=\langle j,\phi_t\rangle/2\), \(m=\operatorname{Av}\mu_t\), \(E_t=\|x_t\|_2^2\), \(M_h=\max_{0\le t\le h}E_t\). Summing the update gives \(KF=X+2x_h/h\). The midpoint identity, using \(\|\phi_t\|^2=E_t+4\), gives
\[
 E_h+\sum_{t<h}\|x_{t+1}-x_t\|^2=2h(1-\operatorname{Av}\mu_t^2).
\]
Thus \(0<m\le1\) by positivity and Cauchy, even when individual \(\mu_t\) exceed one. Every coordinate of \(U^\pm\) is nonnegative. [R298 energy identity](gpt-independent-audit-298.md)

### The two rows

The subfield group \(\mathbb F_r^\times\) lies in \(H\), since \(r-1\mid n\). Every nonidentity \(u\) in it has \(\chi(1-u)=1\). Its annihilator \(C\) has \(n/(r-1)=(r+1)/2\) physical sites. Define
\[
 \beta=(r-1)/\sqrt n,\quad A=\beta\mathbf1_C,\quad
 P_-=(P-K)/2,\quad B=j+\beta P_-e_0,\quad k=Ke_0 .
\]
The Fourier support of \(A\) is the subfield subgroup. Both rows have constant coefficient \(\langle j,A\rangle=\langle j,B\rangle=1\). Thus \(KA=A-j\), \(KB=-(B-j)\). The Jacobi calculation below gives \(k_0=-1/n\), whence \((P_-)_{00}=1/2\). In particular \(A_0=\beta\) and \(B_0=1/\sqrt n+\beta/2=(r+1)/(2\sqrt n)=1/\beta\). For \(i\ne0\), writing \(\lambda_i=n k_i/r\) gives the exact expression
\[
 B_i=\frac1{\sqrt n}-\frac{\beta}{2}(1/n+k_i)
     =\frac r{r+1}\frac{1-\lambda_i}{\sqrt n}\ \ge0 .
\]
Here \(|\lambda_i|\le1\). This also allows vanishing bulk entries. The centered rows are in orthogonal sign sectors, with squared norms \(\beta^2|C|-1=r-2\) and \(\beta^2(P_-)_{00}=\beta^2/2\). Hence \(\|A-B\|^2=r-2+\beta^2/2\).

Substitution of \(X=KF-2x_h/h\) gives the two signed contacts
\[
 \langle A,U^-\rangle=m+\langle A,x_h\rangle/h,\qquad
 \langle B,U^+\rangle=m-\langle B,x_h\rangle/h .
\]
At the mark \(z_t=\operatorname{arsinh}(x_t(0)/2)\) gives \(U^\pm_0=\operatorname{Av}e^{\pm z_t}\), so \(U^+_0U^-_0\ge1\). Discarding the nonnegative off-root terms in the sum of the contacts proves
\[
 0\le G_h:=\operatorname{Av}[\cosh(z_t-\log\beta)-1]+1-m
 \le\frac{\langle A-B,x_h\rangle}{2h}
 \le\frac{\sqrt{r-2+\beta^2/2}\sqrt{E_h}}{2h}.
\]
In particular \(E_b\ge4b^2G_b^2/(r-2+\beta^2/2)\). Since \(b^2/r\asymp\sqrt T\), a fixed separation of the mean angle from \(\log\beta\) in either direction, or a fixed positive lower bound for its variance, gives \(E_b\gg\sqrt T\) with a constant depending on the separation. Indeed \(2G_h\ge\operatorname{Var}(z_t)+(\operatorname{Av}z_t-\log\beta)^2\). Along any square subsequence with \(E_b=o(\sqrt T)\), the rectangular mean square distance from \(\log\sqrt2\) tends to zero, as \(\beta\to\sqrt2\). The reflected center is \(-\log\sqrt2\). [Finite endpoint candidate](../coordination/drafts/round-304-square-finite-mark-angle.md)

### The original signed budget

Let \(u=\beta U^-_0\), \(v=U^+_0/\beta\), \(\delta_A=|\langle A,x_h\rangle|/h\), \(\delta_B=|\langle B,x_h\rangle|/h\). Then \(u\le m+\delta_A,\ v\le m+\delta_B\) and \(u+v\ge2\). It follows that \(1-\delta_B\le u\le1+\delta_A\), \(1-\delta_A\le v\le1+\delta_B\), and \(1-(\delta_A+\delta_B)/2\le m\le1\). The endpoint is centered, so
\[
 \delta_A\le\sqrt{(r-2)E_h}/h,\qquad \delta_B\le\beta\sqrt{E_h/2}/h .
\]
The marked average \(F(0)=\beta v+\beta^{-1}u\) is within \(O(\delta_A+\delta_B)\) of \(\beta+\beta^{-1}\).

Write \(r_t=(Kx_t)(0)\), \(S_b=\sum_{0\le t<b}(r_t-2\mu_t)\), now taking \(h=b\). Applying \(K\) to the update gives \(2r_{t+1}-r_t=\phi_t(0)-2\mu_t/\sqrt n\). The first summand in \(S_b\) is \(-2/\sqrt n\) and \(r_0=0\). Summing yields precisely
\[
 S_b+2r_b+2bm/\sqrt n=b(F(0)-2m),\qquad
 \left|\frac{S_b}{b}-(\beta+\beta^{-1}-2)\right|
 \ll\frac{\sqrt{rE_b}}b+\frac1{\sqrt n},
\]
using \(|r_b|\le\sqrt{E_b}\). Thus \(E_b=o(\sqrt T)\) forces \(F(0)\to3/\sqrt2,\ m\to1,\ S_b/b\to a=3/\sqrt2-2>0\) on either side. Quantitatively, \(S_b/b\le a/2\) forces \(E_b\ge c\sqrt T\) on sufficiently large squares. This is a sufficient condition on the actual signed budget. The R302 prime question uses \(S_b/\sqrt T\). [R302 signed budget](gpt-independent-audit-302.md#b-full-horizon-signed-budget)

## Forced first-norm mass

Retain the off-root part of the second contact. Since \(uv\ge1\) and \(m+\delta_A>0\),
\[
 W:=\sum_{i\ne0} B_i U_i^+
 \le m+\delta_B-(m+\delta_A)^{-1}
 \le 1+\delta_B-(1+\delta_A)^{-1}
 \le\delta_A+\delta_B .
\]
Centering of \(X\) gives \(\|U^+\|_1=m\sqrt n\) exactly. The mark carries at most \(\beta(1+\delta_B)\) of this first norm.

For an explicit order of constants put \(s_h=\sqrt{r(1+E_h)}/h\) and \(\varepsilon=32s_h\). Both \(\delta\)'s are at most \(s_h\). If \(\varepsilon>1/4\), then \(1+E_h>h^2/(128^2r)\), which gives the proposed product immediately. This branch uses \(1+E_h\) also when \(h\) is small. More generally, for \(h^2/r\le K_0\) with fixed \(K_0>0\), the product is always at least one and the bound is immediate with constant \(1/K_0\).

Suppose \(\varepsilon\le1/4\), and put \(D=\{i\ne0:\lambda_i\ge1-\varepsilon\}\). Then \(m\ge1-s_h\) and
\[
 \frac1{\sqrt n}\sum_{i\ne0,\ i\notin D}U_i^+
 \le \frac{r+1}{r}\frac{W}{\varepsilon}
 \le \frac{4s_h}{\varepsilon}=\tfrac18 .
\]
Subtracting this and the \(O(1)\) marked mass from \(m\sqrt n\) gives \(\sum_{i\in D}U_i^+\ge\sqrt n/2\) for all sufficiently large squares, uniformly in \(h\). In particular \(D\) is nonempty in this branch. At \(b=4T\), \(s_b\asymp\sqrt{1+E_b}\,T^{-1/4}\). One can first fix the absolute threshold multiplier, then choose the small constant in \(E_b<c\sqrt T\) to place \(\varepsilon\) in the small branch for large \(T\).

## Jacobi column and the moving cap

For site \(i\), take a multiplicative character \(\eta\) of \(\mathbb F_q^\times\) restricting to \(i\) on \(H\). Use zero extension at zero, also for the trivial character. The square indicator on nonzero elements gives
\[
 n k_i=\tfrac12\big[J(\eta,\chi)+J(\eta\chi,\chi)\big].
\]
Using conjugated Fourier characters permutes sites by inversion and leaves this real even column unchanged. At \(i=0\) the lifts are \(1,\chi\); their Jacobi sums are \(-1,-\chi(-1)=-1\). This recovers \(k_0=-1/n\) separately. At every other site \(\eta,\eta\chi\) are both nontrivial. With a common nontrivial additive character define \(w=G(\eta)/G(\eta\chi)\), \(\gamma=G(\chi)/r=\pm1\) since \(G(\chi)^2=q\). The two Jacobi sums divided by \(r\) are \(\gamma w\) and \(\gamma w^{-1}\), by the Gauss product formula and \(|G(\eta)|=|G(\eta\chi)|=r\). Thus \(\lambda_i=\gamma\operatorname{Re} w\), proving the entry bound used for \(B\). Exchanging lifts conjugates \(w\). The two good lifts per site give exactly \(q-3=2(n-1)\) good full characters.

The frozen R199 transcription of Katz §9.4 and Theorem 9.6 has normalized measure on the good full characters. Its error for a nontrivial torus monomial is the larger of the total positive and total negative degrees divided by \(\sqrt q\), plus \(2\ell/(q-1)\) for \(\ell\) distinct twists. Use \(\ell=2\) and twists \(1,\chi\). One trivial twist is allowed, and the only exclusions are their inverses \(1,\chi\). For \(m'>0\), \(w^{m'}\) corresponds to the nontrivial monomial \(z_1^{m'}\bar z_2^{m'}\) on this two-torus; negative orders are conjugates. Hence
\[
 \left| \frac1{q-3}\sum_{\eta\ne1,\chi}w(\eta)^{m'}\right|
 \le |m'|/r+4/(q-1) \qquad(m'\ne0).
\]
This is a bound for each integer exponent with its coefficient explicit. It permits degrees depending on the field, also in fixed characteristic with growing extension degree. Theorem 9.6 as transcribed supplies the entire estimate here. No separate use of Proposition 9.7 or qualitative limiting equidistribution is required. [Frozen R199 transcription, printed pp. 159–161](native-claude-audit-199.md)

For \(d=\lceil1/\varepsilon\rceil\), test with \(p_d(\lambda)=((1+\lambda)/2)^d\). In terms of \(w=e^{i\theta}\), expansion of \(\big[(1+\gamma w)(1+\gamma w^{-1})/4\big]^d\) has coefficients \(\gamma^m4^{-d}\binom{2d}{d+m}\), \(-d\le m\le d\). Their absolute sum is one and their constant term, the Haar mean, is \(H_d=4^{-d}\binom{2d}{d}\asymp d^{-1/2}\). Pairing the two lifts proves
\[
 \left| \frac1{n-1}\sum_{i\ne0} p_d(\lambda_i)-H_d\right|
 \le d/r+4/(q-1).
\]
On \(D\), \(p_d\ge(1-\varepsilon/2)^d\gg1\), since \(d\varepsilon\le1+\varepsilon\) and \(\varepsilon\le1/4\). Positivity elsewhere then gives
\[
 |D|/n\ll \sqrt\varepsilon+(r\varepsilon)^{-1}+q^{-1}.
\]
The denominator \(n-1\) is the exact one for the polynomial mean. Dividing the cap count by \(n\) only decreases its density. Throughout \(2\le h\le4T\), \(\varepsilon\ge 32\sqrt r/(4T)\asymp q^{-1/12}\), since \(T\asymp q^{1/3}\). Thus \(d=O(T^{1/4})\), and the ratio of the first error term \((r\varepsilon)^{-1}\) to \(\sqrt\varepsilon\) is \(1/(r\varepsilon^{3/2})=O(q^{-3/8})\). The \(q^{-1}\) term is smaller still. This proves \(|D|/n\ll\sqrt\varepsilon\) at the moving threshold. [Prefix-energy candidate](../coordination/drafts/round-305-square-prefix-energy-candidate.md)

## Product exponents and the R303 width

Write \(u_t^\pm=(\phi_t\pm x_t)/2\). The parallelogram identity gives \(\|u_t^+\|^2+\|u_t^-\|^2=E_t+2\). Jensen therefore gives \(\|U^+\|^2\le M_h+2\). In the small branch, Cauchy on \(D\) yields
\[
 n/4\le |D|\,\|U^+\|^2,\qquad
 1+M_h\gg\varepsilon^{-1/2}.
\]
Raising to the fourth power and inserting \(\varepsilon=32\sqrt{r(1+E_h)}/h\) gives the same product as the large branch. In particular, with an absolute \(c>0\),
\[
 (1+M_h)^4(1+E_h)\ge c\,h^2/r
 \qquad(2\le h\le4T,\ h\text{ integral}).
\]
The proof uses \(E_h\) solely for the endpoint contacts and \(M_h\) to pay for the mass accumulated over the prefix. Since \(E_h\le M_h\), also \(1+M_h\gg(h^2/r)^{1/5}\). At \(b=4T\), \(r=\sqrt{2n+1}\asymp T^{3/2}\), so \(b^2/r\asymp\sqrt T\); this gives the advertised product and \(M_b\gg T^{1/10}\), absorbing the additive one for large \(T\). If \(E_b\ge c_1\sqrt T\) for fixed \(c_1>0\), the product already dominates \(c_1\sqrt T\) using \(1+M_b\ge1\).

At the exact R303 width \(L=\tfrac12\log(2+T)\), \(h=\lceil T^{3/4}L\rceil\), we have \(2\le h\le4T\) eventually since \(L=o(T^{1/4})\), and \(h^2/r\asymp L^2\). Thus \(M_h\gg L^{2/5}\). To transfer it, take the **infinite** Abel average \(X_{\rm A}=(1-\rho)\sum_{t\ge0}\rho^t x_t\) with \(\rho=1-1/h\). R303 uses its bulk signs \(D_i\), either sign at a tie, and either independently chosen marked sign \(D_0\). Its cone \(\mathcal C=\{z\perp j:D_i z_i\ge0\ (i\ne0)\}\) has a free mark. The actual affine response is the fixed point
\[
 v=\Pi_{\mathcal C}\!\left[K(Dv+e_0)/(2/\rho-1)\right].
\]
Its support, augmented by the mark, is selected by the complementary inequalities with within-support mean removal. R303 proves uniformly that the Abel mean energy lies between \(M_h/9\) and \(5M_h\), that the projected soft-mark fixed point has comparable squared norm, and that its normalization relative to \(v\) is bounded above and below. Consequently \(\|v\|^2\asymp M_h\gg L^{2/5}\) for this actual support on either side. The rectangular means entered only in proving the prefix inequality.

The older square argument yields a critical lower scale \(L^2\) for fixed \(L\ge1\), or growing \(L=o(\sqrt{d(q)})\) at its diagonal time \(d(q)\to\infty\), using the R197 fixed-time, positive-floor input. Its unquantified diagonal time does not place the specified logarithmic \(L\) in that range. The \(L^{2/5}\) statement at this logarithmic width uses the uniform product and the structural comparison alone. It is compatible with \(M_h=o(L^2)\). [R303 structural comparison and slow-window scope](gpt-review-abel-sign-cone-303.md) · [R303 acceptance](round-303-acceptance.json)

## Finite evidence and reproducibility

I ran the supplied finite replay from the isolate with bytecode disabled. All four binary64 rows passed the two contact checks and the signed endpoint check. The lower column below is \(4b^2G_b^2/[(r-2+\beta^2/2)\sqrt T]\).

| \(r\) | \(T,b\) | Mean \(z_t\) | Variance | \(G_b\) | Lower | \(E_b/\sqrt T\) | \(S_b/b\) |
|---:|:---|---:|---:|---:|---:|---:|---:|
| 31 | 8, 32 | .046607950 | .000666791 | .139257838 | .938077498 | 3.058698011 | .006590950 |
| 103 | 18, 72 | .029699579 | .000301174 | .108703401 | .566313240 | 2.998656785 | .042468934 |
| 317 | 37, 148 | .017935289 | .000136887 | .089816068 | .367715721 | 2.725815110 | .037539840 |
| 1009 | 80, 320 | .014274378 | .000060094 | .076543454 | .266177526 | 2.473225459 | .027282936 |

The same replay's 160-bit Arb/Acb pass at \(31^2\) enclosed \(G_b\) in \((.13925783,.13925785)\), the scaled lower bound in \((.93807749,.93807751)\), and \(E_b/\sqrt T\) in \((3.05869800,3.05869803)\). It encloses exactly \(b\) updates. Each DFT step on the preceding midpoint encloses the updated midpoint trajectory, then nonexpansiveness carries the prior counting-norm radius with coefficient one. A coordinate uses that radius, and the normalized activation mean uses half of it. This justifies the radius propagation.

I also computed the column and rectangular mass independently with exact finite-field operations in FLINT and 192-bit Arb/Acb enclosures. The checker verifies a primitive generator from the prime divisors of \(q-1\), evaluates \(\chi\) by field exponentiation and encloses the full inverse DFT. Strict interval comparisons decide membership for every nonroot site at \(\varepsilon=1/2,1/4,1/8\). It checks the paired Chebyshev moments through degree eight, the polynomial mean against the quantitative bound, the cap majorization, the off-cap first-mass inequality and the counting-norm Cauchy bound. The signed budget is accumulated over the true update times. Its enclosure overlaps the independent evaluation with both endpoint corrections.

Here are the \(\varepsilon=1/4\) measurements. Counts are exact. Each printed decimal for a mass or fraction has outward tolerance \(10^{-8}\). The fraction uses all of \(\|U^+\|_1\), including the mark, as its denominator.

| Field | \(b\) | \(\lvert D\rvert/n\) | \(\sum_D U^+/\sqrt n\) | Fraction of first norm on \(D\) |
|---:|---:|---:|---:|---:|
| \(9^2=3^4\) | 16 | 14/40 | .61184011 | .73458654 |
| \(25^2=5^4\) | 28 | 64/312 | .52282842 | .59780609 |
| \(27^2=3^6\) | 32 | 75/364 | .52824864 | .58769249 |
| \(31^2\) | 32 | 105/480 | .57328436 | .63901823 |
| \(103^2\) | 72 | 1201/5304 | .61274560 | .65255011 |

In the two overlapping fields the independent signed-budget enclosures give \(S_b/b\in(.00659094986,.00659094989)\) and \((.04246893394,.04246893397)\), respectively. These fixed-cap measurements test the column normalization, exclusion of the mark and first-norm bookkeeping. Uniformity at the moving threshold comes from the moment proof.

Both commands exited successfully. The checkers print to standard output. The only added files in the isolate are this report and the independent script. The cited Katz estimate was checked against the frozen transcription. The supplied R303 structural theorem and R304 replacement estimate enter at their recorded scopes.

~~~sh
/Users/lyuyuwei/Paley/.venv/bin/python -B coordination/drafts/round-304-square-finite-mark-angle-replay.py
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-305-square-prefix-energy-check.py
~~~

The SHA-256 digests of the coordinator record, R303 and R304 acceptances, and the R304 review matched all four mission digests. The finite endpoint draft, prefix candidate, supplied replay, and independent checker have respective SHA-256 digests below. [Supplied finite replay](../coordination/drafts/round-304-square-finite-mark-angle-replay.py) · [Independent checker](paley-305-square-prefix-energy-check.py)

~~~text
e691d96604269ad27d1a4838650aa75758031820f19e4a29b5cfde6c8f4ee8b2  round-304-square-finite-mark-angle.md
a406e25c23a50c97bc0d2f09861e197f36830a1ff50a709383af55ae0efb8133  round-305-square-prefix-energy-candidate.md
4c4d34bc0a4ac5b5f7f06f75e0abcef789a6230d51304956358fa6b9989a20da  round-304-square-finite-mark-angle-replay.py
b3873d7d7367961b1fec3037df8f55c74258e8b4c35075051580a963c52a79b3  paley-305-square-prefix-energy-check.py
~~~

## Verdict

**Supported on both genuine square sides.** Uniformly in integer \(2\le h\le4T\), \((1+M_h)^4(1+E_h)\gtrsim h^2/r\). At \(b=4T\) this gives the product lower bound \(\gtrsim\sqrt T\) and the unconditional maximum-energy lower bound \(M_b\gtrsim T^{1/10}\). At the exact R303 logarithmic width it gives \(M_h,\ \|v\|^2\gtrsim L^{2/5}\) for the true Abel sign cone. A critical \(L^2\) lower bound at that width remains open.

**The terminal conclusion is conditional.** A fixed positive rectangular angle separation, a fixed positive variance, or the stated signed-budget threshold would yield \(E_b\gtrsim\sqrt T\). Establishing one of these conditions on all large squares is still an arithmetic obligation. The field-uniform upper target \(F_\nu=O(\sqrt T)\) also remains open. R304 bounds the weight replacement error and R298 pays the kinetic term, leaving \(E_b=O(\sqrt T)\) to prove. The subfield witness supplies no genuine-prime analogue. The R303 prime selected-response estimate, both R302 prime estimates with the recorded \(A\Rightarrow B\) dependency, original R287 (7), and the ordinary prime Lovász theta limit remain open. [R304 replacement review](gpt-review-quartic-displacement-weight-304.md) · [R304 acceptance](round-304-acceptance.json)
