# R251 independent mathematical audit

**Release verdict. Pass with clarifications, for the exact fixed-bias collapse, both abstract obstructions, and the stated finite checks.** The fully normalized response is identically zero on every eligible prime. The response with only the additive bias removed is exactly one quarter of the square of the unbiased marked value in the symmetric divided-difference normalization. R251 proves no new prime-uniform sufficient condition for the original first credited tail. The prime marked cancellation rate, R250 energy-equivalent estimate, first credited tail, ordinary theta limit and ordered nonzero-frequency Jacobi estimate remain open. This is an independent agent audit. Any project acceptance is a separate record.

## Frozen evidence and dependency judgment

I used [the frozen blind assessment](blind-assessment.md) as the pre-unblinding comparison. I audited [the exact identity report](research/gpt-fixed-bias-root-identity-251.md) and [the exact prime report](research/gpt-prime-biased-root-column-251.md) in `research/`, including the latter's explicit definition of \(R_h\). The three SHA-256 values are recorded below.

| File | SHA-256 |
|---|---|
| `blind-assessment.md` | `96de2fb3842e99452f82d51200954210f79f00831398728bf24c97f902ad04f6` |
| `research/gpt-fixed-bias-root-identity-251.md` | `f942aaaf6fda08596b350e5a9988b75f78b0cd01c349661bef2cba2e6ca332cc` |
| `research/gpt-prime-biased-root-column-251.md` | `9372a3bcce049e6d96c1248d62d314dc98b03f3150c786c54ee3b4c2ebec1036` |

**Dependency classification is recognized.** The before snapshot is marked assessed. It lists both calls under `cand:fixed-bias-antisymmetric-root`, records the common stationary width and tail, and makes agreement on the bias and normalization a prerequisite for interpreting any joint tail implication. The identity role brief explicitly asks the lane to rule out pure rescaling, and both briefs fix the very compensation used by the frozen reports. The before snapshot binds the R250 coordinator SHA-256 `a49287e8730d468b159257c723452e1ff2ed8783a95b9a8cf4d928b490a35215`, which matches the packaged coordinator and both exported mission headers. The comparison uses the recorded plans and the frozen mathematical results. [Before snapshot](coordination/shared-obligations/round-251-before.json) · [Identity mission](coordination/missions/round-251/fixed-bias-root-identity.md) · [Identity brief](coordination/missions/round-251/fixed-bias-root-identity.brief.md) · [Prime mission](coordination/missions/round-251/prime-biased-root-column.md) · [Prime brief](coordination/missions/round-251/prime-biased-root-column.brief.md)

The blind overlap is confirmed. The two calls share one mathematical reduction and one residual estimate. The identity lane adds crossed mean and switch bookkeeping and a coherent Walsh obstruction. The prime lane independently verifies the raw amplitude, supplies the inverse-moment explanation and constructs an obstruction that preserves the exact marked column. The exact projective collapse is the new result affecting subsequent work. Full normalization eliminates the proposed arithmetic target, and the additive-only residual measures a single existing unbiased root value. Its use for the tail depends on a further prime-specific implication to energy or a separately proved direct implication to the tail. The exact-column control shows that the former implication needs more structure than the centered reflection and its marked column. The Walsh control shows separately that a global entry bound cannot replace that structure. The two controls establish no obstruction under the conjunction of those two retained features.

**Launch decision. The same two calls should have launched together under the recorded briefs.** Either could produce meaningful work independently and both did. There was no missed result prerequisite between them. Had the collapse already been established, a second derivation of the normalized estimate would have been redundant, while the exact-column obstruction would have remained a separate task. The energy estimate \(E=o(\sqrt T)\), or the energy-equivalent R250 estimate, is the result that would activate the established first-tail transfer. A bound on the one-point residual alone would not do so.

## Stationary family and all sign cases

Let \(p\equiv1\bmod4\) be prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=(4T+1)^{-1}\), \(t_*=\log(4T+1)/2\) and \(\delta=\tanh t_*=(1-r)/(1+r)=2T/(2T+1)\). Use counting norms, \(e=e_0\), \(j=\mathbf1/\sqrt n\), \(P=I-jj^\top\) and \(k=Ke\). The genuine \(K\) is real symmetric, \(Kj=0\), \(K^2=P\), and commutes with cyclic inversion. The last property, the even multiplier \(\chi(1-q^{-1})=\chi(1-q)\) on nonzero squares \(q\), is needed for the evenness conclusion. Centered involution alone would not give it. Write \(M_h=1-h^2/4>0\), take fixed biases in \([-H,H]\) for \(0<H<2\), and use \(\Phi_h(W)_i=|W_i|\) off the mark and \(\Phi_h(W)_0=\sqrt{W(0)^2+4M_h}\).

The two scalar activations are globally 1-Lipschitz. At the mark use the reverse triangle inequality for \((W(0),2\sqrt{M_h})\). Thus \(W\mapsto\delta K\Phi_h(W)+he\) is a contraction on all of \(\mathbb R^n\), since \(\|Kz\|=\|Pz\|\). The unique fixed point is inversion-even by equivariance. The argument allows \(W_h(0)=0\) and every bulk zero. It gives uniqueness of the full row and of the factors \((U_h\pm W_h)/2\). Assigning either label to a zero of a bulk sign mask adds no solution. The factors are nonnegative, with product \(M_he\) pointwise. At \(\delta=0\) the mark of \(U_h\) is exactly \(2\).

For \(s_h=U_h(0)>0\), the unit-mark vector \(V_h=U_h/s_h\) solves \(V_h(0)=1\) and \(V_h(i)=\delta|(KV_h)_i|\) off the mark. The map with marked output fixed at \(1\) is a contraction on the full counting space, and it is the same map at every bias. Therefore \(V_h=V_0\). This argument works for every strictly positive marked product at the same single mark, damping and zero bulk floor. The specific scalar formula below uses the stated compensation. With \(w=W_0\), \(u=U_0\), \(x=w(0)\), \(s=u(0)=\sqrt{4+x^2}\) and \(c_h=s_h/s\),
\[
 U_h=c_hu,\qquad W_h=he+c_hw,\qquad
 4c_h^2-2hxc_h-4=0.
\]
The quadratic follows by equating \(c_h^2(4+x^2)\) to \((h+c_hx)^2+4-h^2\). Its positive root is \(c_h=\sqrt{1+(hx/4)^2}+hx/4\), so \(c_{-h}=1/c_h\) and \(c_h-c_{-h}=hx/2\). Substitution satisfies the positive square-root branch, giving a second direct proof. Off the mark \(W_h=c_hw\) and \(c_h>0\), so all bulk signs and zeros persist. At the mark \(W_h(0)=h+c_hx\) is strictly increasing in \(h\), since its derivative is \(1+(x^2/4)(1+(hx/4)/\sqrt{1+(hx/4)^2})\). Its only zero is \(h=-2x/\sqrt{4+2x^2}\), in \((-2,2)\). No part of either proof fixes the marked sign in advance.

## Crossed identities, antisymmetric outputs and uniform scale

Write \(X_h^\pm=(U_h\pm W_h)/2\), \(\mu_h=\langle j,U_h\rangle\), \(\nu_h=\langle j,W_h\rangle=h/\sqrt n\), and \(\xi_h=\log(X_h^+(0)/\sqrt{M_h})\). For a second bias \(\ell\), let \(B_{h\ell}=\langle X_h^+,X_\ell^-\rangle_{\rm bulk}\), \(C=(B_{h\ell}+B_{\ell h})/2\), and \(S=(B_{h\ell}-B_{\ell h})/2\). Each product is nonnegative. Their sum is \(\sum_{i\ne0:\, W_h(i)W_\ell(i)<0}|W_h(i)W_\ell(i)|\). Equal signs and zeros give zero. Thus \(C\ge |S|\) with the stated factor of one half for \(C\).

Expanding the average and half-difference of the two full crossed products gives
\[
\begin{aligned}
 4[\sqrt{M_hM_\ell}\cosh(\xi_h-\xi_\ell)+C]
 &=\mu_h\mu_\ell-h\ell/n
   +\langle PU_h,PU_\ell\rangle-\langle PW_h,PW_\ell\rangle,\\
 4[\sqrt{M_hM_\ell}\sinh(\xi_h-\xi_\ell)+S]
 &=(h\mu_\ell-\ell\mu_h)/\sqrt n
   +\langle PW_h,PU_\ell\rangle-\langle PU_h,PW_\ell\rangle .
\end{aligned}
\]
With \(q=Pe\), \(PW_h=\delta KU_h+hq\), and \(\langle q,PU_h\rangle=s_h-\mu_h/\sqrt n\). Self-adjointness cancels the \(K\) terms in the second line and the centered terms restore exactly \(h s_\ell-\ell s_h\) with the mean included. In the first line \(\|q\|^2=1-1/n\) combines with \(-h\ell/n\), while \(\delta(KU_h)_0=c_hx\). The result is \(\mu_h\mu_\ell+(1-\delta^2)\langle PU_h,PU_\ell\rangle-\ell c_hx-h c_\ell x-h\ell\). Its diagonal is \(\mu_h^2+(1-\delta^2)\|PU_h\|^2=4+2hc_hx\) because \(4M_h=4-h^2\). The crossed formulas include the bulk switches before imposing the collapse. The actual rows then give \(B_{h\ell}=B_{\ell h}=C=S=0\). Marked sign changes are already included in the hyperbolic functions.

The frozen prime report defines \(R_h=W_h(0)-h=\delta\langle k,U_h\rangle=c_hx\). With its convention \(B_h=(R_h-R_{-h})/(2h)\), for \(h\ne0\) the exact vector and scalar are
\[
 \frac{U_h-U_{-h}}{2h}=\frac{x}{4}u,\qquad
 B_h=\frac{x^2}{4}.
\]
The raw divided difference of \(W_h(0)\) and \(W_{-h}(0)\) is \(1+x^2/4\). Using denominator \(h\) instead gives \(x^2/2\) after removing the additive bias. Against the zero-bias row, \((R_h-R_0)/h=x^2c_h/[2(1+c_h)]\) by the quadratic. The identity report calls the symmetric divided difference \(R_h\), so its \(R_h\) equals the prime report's \(B_h\). The undefined \(R_h\) flagged from the blind excerpt is defined in the exact frozen source.

Removing \(c_h\) from \(U_h\) and from \(W_h-he\) recovers the full unbiased pair. The positive scale is measurable from \(s_h/s\) or \(\mu_h/\mu_0\). Unit-mark scaling gives \(U_h/s_h=u/s\) and \(R_h/s_h=x/s\) for all \(h\), so differences vanish identically even before pairing with \(k\). A division by \(\sqrt{M_h}\) alone multiplies the two symmetric-pair responses by the same positive factor and preserves the one-point residual up to that factor.

Since \(\xi_h=\operatorname{asinh}(W_h(0)/(2\sqrt{M_h}))\), the crossed antisymmetric identity at \(\ell=0\) gives
\[
 \xi_h-\xi_0=\operatorname{asinh}\left(\frac{hs}{4\sqrt{M_h}}\right).
\]
The same formula follows from the difference-of-hyperbolic-sines identity and \(sW_h(0)-xU_h(0)=hs\). Its bare-bias value at \(\delta=0\) is \(\alpha_h=\operatorname{atanh}(h/2)=\operatorname{asinh}(h/(2\sqrt{M_h}))\). The residual \(D_h=\xi_h-\xi_0-\alpha_h\) is odd in \(h\), and the symmetric bare-bias-subtracted log difference is \(2D_h\). Also \((\xi_h+\xi_{-h})/2=\xi_0\). The whole log drift can be removed by subtracting \(\operatorname{asinh}(hs/(4\sqrt{M_h}))\) or by taking the unbiased log after recovering the unbiased pair.

At \(h=0\) the diagonal gives \(\mu_0\le2\), and \(|x|\le \delta(\sqrt p/n)\|u\|_1\le2\delta\sqrt{p/n}=O(1)\). Hence \(s,c_h,c_h^{-1}\) are uniformly bounded on the compact bias range. The arguments of \(\operatorname{asinh}\) above stay bounded, its derivative is uniformly positive there, and \(s-2=x^2/(s+2)\). Thus \(|D_h|\asymp_H |h|x^2\), with the sign of \(h\) when \(x\ne0\). Equivalence for the undivided log is asserted at fixed nonzero bias, or uniformly after division by \(h\) for \(0<|h|\le H\). For the additive-only divided response, \(B_h=o(\sqrt r)\) is equivalent to \(|x|=o(r^{1/4})\), hence to \(|\langle k,u\rangle|=o(T^{-1/4})\), because \(\sqrt r\asymp T^{-1/2}\) and \(\delta\) is bounded away from zero. The omitted marked summand \(k_0s=O(n^{-1/2})\) is negligible at this scale. The remaining weights are the actual \(|w_i|\) off the mark. Entry and mass bounds give \(O(1)\) for the sum. Unweighted column moments do not give the required cancellation against these weights. The calculation keeps \(t_*\) fixed and supplies no comparison across the two different widths referred to in the R232 citation.

## Coherent Walsh obstruction

I checked the specific R246 Walsh construction and its stationary asymptotic in the packaged sources. Use \(n=2m^2,\ m=2^\ell\ge4\), sheets of \(\mathbb F_2^\ell\times\mathbb F_2^\ell\), the two \(m\)-point cells \(A_0,A_1\) with second component zero, and the balanced exterior sign \((-1)^{u\cdot v}\). The normalized Walsh transform preserves the cell-constant space \(D_{\rm cell}\) from the roadmap. Its first two factors exchange the constant and the root atom up to scale, fix \(\mathbf1_{v=0}\), and fix \((-1)^{u\cdot v}\). The last factor mixes the sheets. On \(D_{\rm cell}\), kill the normalized constant, negate \(V\), exchange each localized \(U_j\) with its exterior mode \(W_j\), and take the identity on the remaining subspace. Take Walsh on \(D_{\rm cell}^{\perp}\). This is self-adjoint with square \(P\). The Walsh part is an entrywise difference of a Walsh matrix and its cell averages, each \(O(n^{-1/2})\). The \(VV^\top\) term is \(O(m^{-1})\), the swap terms are \(O(n^{-1/2})\), and the remaining projection acts on rows constant over each whole \(A_j\) by orthogonality to \(U_j\). Its coarser cells have size at least \(m\), so Cauchy–Schwarz bounds its entries by \(1/m\). This gives the global \(O(n^{-1/2})\) coherence used by the report. [Walsh roadmap](coordination/roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window) · [R246 stationary calculation](research/gpt-two-width-scalar-prime-bound-246.md#exact-stationary-comparison-for-the-coherent-walsh-control)

The five cells \(0,A_0\setminus\{0\},A_1,E_+,E_-\) are invariant because their span is the constant plus \(V,U_0,W_0,V_1\), with \(KV=-V\), \(KU_0=W_0\), \(KW_0=U_0\), \(KV_1=V_1\). The activation preserves cell-constant rows and the Picard limit is the full unique stationary row. Write \(w=a_WV+b_WU_0+c_WW_0+d_WV_1\). The energy budget first gives \(E=O(T)=O(m^{2/3})\). For \(N=n-2m\), the exterior values are \(L_W\pm c_W/\sqrt N\), where \(L_W=a_Wv_o+d_Ws_o=O(m^{-7/6})\) since the two constant exterior basis values are \(O(m^{-3/2})\). Equal cell sizes and \(\big||L_W+y|-|L_W-y|\big|\le2|L_W|\) give \(|b_W|\le\delta\sqrt N|L_W|=O(m^{-1/6})\). The root and the \(A_0\) bulk value \(z\) are initially \(O(m^{-1/6})\), so \(u(0)=2+o(1)\) and \(c_W=\delta\sqrt{1-1/m}(u(0)-|z|)=2+o(1)\). The exterior signs are therefore opposite and the mean exterior activation is \(\bar u=c_W/\sqrt N\).

On \(A_1\) its constant value \(z_1\) obeys \(z_1=a_Wv_o+\delta N(|z_1|-\bar u)/(n-m)\). The forcing \(a_Wv_o-\delta N\bar u/(n-m)\) is negative for large \(m\). A nonnegative solution is excluded by \(1-\delta N/(n-m)>0\). The negative branch gives \(z_1=O(m^{-1})\). On the \(A_0\) bulk, the \(V\) equation is
\[
 z=-\delta v_a^2\big[(m-1)|z|+u(0)-m(m|z_1|+\sqrt N c_W)/(n-m)\big]
      +b_W U_0|_{A_0\setminus\{0\}} .
\]
Here \(v_a^2=(1-m/n)/m\). The non-\(|z|\) part of the bracket tends to \(2-\sqrt2\), and the last term is \(O(m^{-7/6})\). Hence \(z<0\) for large \(m\). Its coefficient on solving the negative branch is \(1-\delta(m-1)v_a^2=(1-\delta)+O(m^{-1})\sim1-\delta\). The other cells have combined energy \(O(1)\), so
\[
 E\sim\frac{(2-\sqrt2)^2}{m(1-\delta)^2}\asymp \sqrt T .
\]
The improved coefficient bound \(O(m^{1/6})\) gives \(L_W=O(m^{-4/3})\) and \(b_W=O(m^{-1/3})\). Only \(V\) and \(U_0\) contribute at the mark, with values \(O(m^{-1/2})\) and \(O(1)\). Thus \(x=O(m^{-1/3})\), and \(B_h,D_h=O(m^{-2/3})=O(r)=o(\sqrt r)\) at fixed bias. This obstruction concerns a globally coherent centered reflection at Walsh sizes. It makes no assertion for the genuine Paley operator, or for Walsh models with the exact Paley column.

## Control with the exact marked Paley column

For each sufficiently large eligible prime retain the genuine \(k=Ke\). The column law used here follows at the reported normalization. If \(\chi\) is quadratic, the inverse multiplier column at a character of the squares \(Q\) has
\[
 2n k_i=J(\lambda,\chi)+J(\lambda\chi,\chi)
\]
using either lift \(\lambda\) of that character (or its conjugate under the opposite Fourier convention). This follows by expanding \(\mathbf1_Q=(1+\chi)/2\) on nonzero elements. Outside the trivial restriction, both lifts are nontrivial. The Gauss-sum formula and the positive quadratic Gauss sum for the standard additive character at \(p\equiv1\bmod4\) give \(n k_i/\sqrt p=\operatorname{Re}(G(\lambda)/G(\lambda\chi))\). The quotient has unit modulus, and switching lifts conjugates it. Katz's two-distinct-twist theorem applies to the trivial and quadratic twists, with the two excluded characters from the trivial restriction. The normalized pair has limiting product Haar measure and the quotient has limiting Haar measure. Taking its real part descends from both lifts, with the one exceptional \(Q\)-character costing \(O(n^{-1})\) in bounded averages. Since \(\sqrt n\,k_i=\sqrt{p/n}\,(nk_i/\sqrt p)\), the limit is \(\sqrt2\cos\Theta\). Equivalently, fixed-degree moment convergence and the uniform entry bound imply weak convergence on a common compact interval. This use of R226 needs only fixed-degree, single-column information. R231's degree-five application by itself does not imply the band counts. [R226 moments](research/gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns) · [R231 trial](research/gpt-root-column-moment-trial-231.md#exact-mass-and-root-match) · [Katz, Theorems 9.5–9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84)

Let \(L\) be \(\sqrt T\) or \(T\), \(g_L=\sqrt{1-(\delta^{-2}-1)L/4}\), \(\ell_L=g_L-1/\sqrt n\) and \(S_L=\ell_L\sqrt n>0\) for large \(p\). Since \(\delta^{-2}-1=1/T+1/(4T^2)\), \(\ell_L\) tends respectively to \(1\) or \(\sqrt3/2\). Off the mark let \(v_+\) and \(v_-\) be nonnegative with disjoint supports and mass \(S_L\) each. To obtain \(w'=v_+-v_-\), \(u'=2e+v_++v_-\), prescribe the probability averages of \(\sqrt n\,k_i\) as
\[
 b_\pm=-k_0/\ell_L\ \pm\ \frac{\delta}{2\ell_L}
                 \left(2-\frac{2+2S_L}{n}\right).
\]
Indeed \(\langle j,w'\rangle=0\), \(\langle j,u'\rangle=2g_L\), \(\langle k,u'\rangle=2k_0+\ell_L(b_++b_-)=0\), and \(\langle k,w'\rangle=\ell_L(b_+-b_-)=\delta(Pu')_0\). In particular the negative target approaches \(-1\) or \(-2/\sqrt3\), accounting for its sign and for the identical \(k_0\) shift in both targets.

The positive bands \([0.80,0.85]\) and \([1.25,1.30]\) bracket the positive target strictly for large \(p\), and the reflected bands in reversed order bracket the negative target. These fixed intervals have boundary measure zero and positive mass in the weak limit. Removing the mark leaves \(\gg n\) points per band. The uniform probability on each band has its mean in that band, so each target is a mixture of its two band means with coefficients strictly between zero and one. For the concentrated choice take one inversion orbit from each band, and use uniform probability on that orbit. All bands are invariant under inversion since \(k\) is even. The orbits have at most two points and their means lie in the same bands. This construction gives both diffuse and concentrated choices that are even, nonnegative, and disjoint across signs. Their energies are respectively \(O(S_L^2/n)=O(1)\) and \(\gg S_L^2\asymp n\) by bounded support and Cauchy–Schwarz. Interpolating the paired choices with one parameter preserves all the linear conditions and nonnegativity. By continuity it attains exactly \(L\). Strict positivity is required for the mixing coefficients, while bulk weights may be zero outside their chosen supports.

For the completion, take \(q=Pe,\ X=Pu',\ Y=w'/\delta\) in \(j^\perp\). Then \(\|q\|=\|k\|\) and
\[
 \|X\|^2=L+4-4g_L^2=L/\delta^2=\|Y\|^2,\qquad
 \langle q,X\rangle=\langle k,Y\rangle,\qquad
 \langle q,Y\rangle=\langle k,X\rangle=0 .
\]
The two within-pair inner products are preserved under their respective swaps by symmetry. Hence the simultaneous permutation \(q\leftrightarrow k,\ X\leftrightarrow Y\) preserves the entire Gram matrix. A relation is a coefficient vector of zero Gram quadratic form, so its permuted form is again a relation. This makes the induced isometry well-defined even with dependencies. It is an involution and therefore self-adjoint. Take the identity on the complement of the span in \(j^\perp\) and zero on \(j\). The four exchanged vectors are inversion-even, so the resulting \(K'\) also commutes with inversion. It has \((K')^2=P,\ K'e=k,\ \delta K'u'=w'\). Since \(w'(0)=0\) and the bulk supports are disjoint, \(u'\) is the hard activation exactly, and contraction identifies the full unique stationary row. The same bias formulas give \(c_h=1\) and zero additive-subtracted response for this \(K'\).

The genuine Paley matrix supplies the column and the band law. The operator realizing the prescribed row is a different centered reflection. In fact this particular identity-on-the-complement extension has trace \(n-O(1)\) since it changes the identity on a subspace of dimension at most five. Some diagonal entry is therefore of order one, so this extension does not have the Walsh control's global coherence. It is not a Paley Fourier multiplier argument. The construction applies at sufficiently large primes and gives no exceptional-prime threshold or claim for the genuine \(K\).

## Energy, the spectral distinction and the original first tail

For the actual unbiased row let \(D_0=x/s\) and \(D_i=\operatorname{sgn}(w_i)\) on the bulk, with either fixed choice \(+1\) or \(-1\) at a bulk zero. The stationary identities use \(Dw=u-4e/s\) and \(Kw=\delta Pu\). On \(j^\perp\), \(A=K-\delta PDP\) is self-adjoint and \(\|Af\|\ge(1-\delta)\|f\|\) by isometry of \(K\) and \(\|D\|\le1\). This is a gap **about zero**. Since \(Aw=(4\delta/s)q\),
\[
 x=\frac{4\delta}{s}\int\lambda^{-1}\,d\mu_q,\qquad
 E=\left(\frac{4\delta}{s}\right)^2\int\lambda^{-2}\,d\mu_q .
\]
The first integral has signed spectral contributions. Cauchy–Schwarz yields \(x^2\le(1-1/n)E\), in the root-from-energy direction and with insufficient scale for the open root rate. The inverse-square integral is a different quantity. These formulas agree with the hard endpoint identities used by R248. [R248](research/gpt-hard-root-schur-reduction-248.md#hard-endpoint-identities)

The full centered response recovers \(E\) exactly, and the normalized mass gives the same criterion since
\[
 \frac{\|W_h-he\|^2}{c_h^2}=E,\qquad
 1-\frac{\mu_h^2}{4c_h^2}=\frac{(\delta^{-2}-1)E}{4}
                         =\frac{rE}{(1-r)^2}.
\]
Thus an \(o(T^{-1/2})\) normalized mass-squared deficit is equivalent to \(E=o(\sqrt T)\). The distinct R250 signed flat-mean pairing is equivalent at its stated \(o(r^{-1/2})\) scale on the true two-sided window. Its mask uses actual bulk signs with magnitude one at zeros and the marked secant. This audit checks the compatibility of this earlier criterion with R251 and does not renew the R250 audit. [R250 criterion](research/gpt-prime-mixed-boundary-saturation-250.md#a-signed-arithmetic-test-on-a-two-sided-window) · [Frozen R250 acceptance](research/round-250-acceptance.json)

For \(a=\lfloor\sqrt T\rfloor,\ b=4T,\ d=b-a\), the zero-floor orbit starts from zero and evolves by \(G_0(z)=(z+K\Phi_0(z))/2\). It is nonexpansive, and \(G_0(w)=(1+1/b)w\) at the specified damping. Thus \(\|z_t^0-w\|\le(1+t/b)\|w\|\) and \(\max_{t\le b}\|z_t^0\|\le3\sqrt E\). In R220 D2's original orbit take the floor parameter \(\tau=1/T\), i.e. off-mark product \(\tau/n=1/(nT)\) in counting coordinates, zero start, and every fixed positive threshold \(\eta\). Off the mark write \(x_i^{\rm tail}=(-\sqrt n\,z_b^0(i))_+\) and \(C_i\ge0\) for the original credit. For the original mean rows \(E_i^{\rm tail},U_i^{\rm tail}\), D2 gives
\[
 E_i^{\rm tail}-U_i^{\rm tail}=(x_i^{\rm tail}-C_i)/d+e_i,\qquad
 \|e\|=O(n^{1/6}\log(2+T))=o(n^{1/4}),
\]
and the marked component is eventually harmless. The hinge is 1-Lipschitz at the same threshold. Under \(E=o(\sqrt T)\), \(n\|z_b^0\|^2=o(n^{7/6})\) bounds the unscaled credited sum \(\sum_{i\ne0}(x_i^{\rm tail}-C_i-\eta d)_+^2\) by the same little-oh. The actual normalized sum \(\sum_i(E_i^{\rm tail}-U_i^{\rm tail}-\eta)_+^2\) is \(o(\sqrt n)\), using \(d^2\sqrt n\sim16n^{7/6}\) and the D2 error. The reports' “unscaled” \(n^{7/6}\) rate belongs to the numerator version. The energy criterion is sufficient, and the D2 equivalence is between the credited versions under the stated floor and window. Neither supplies a converse from the tail to energy or a theta limit. [R227 transfer](research/gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R220 D2](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

## Finite evidence

**Exact \(p=5\).** The only nonconstant multiplier is \(\chi_5(1-4)=-1\), and \(K=-P,\ T=2,\ \delta=4/5\). In the unit-mark row \((1,v)\), \(v=\delta|1-v|/2\). The contraction solution \(v=2/7\) satisfies the positive branch, with centered unit response \((-2/7,2/7)\). At \(h=0\) this gives \(s=14/\sqrt{45}\), \(x=-4/\sqrt{45}\). At \(h=\pm1\), \(s_{\pm1}=14(\sqrt{46}\mp1)/45\) and \(W_{\pm1}=(\pm1-2s_{\pm1}/7,\,2s_{\pm1}/7)\). The marked entries have opposite strict signs, both bulk entries are positive and their row sums are \(\pm1\). The divided difference after removing the bias is \(4/45\), and the unit-mark residual is zero. This is an exact finite calculation. I also reran the report's Decimal Picard block, which returned `p=5 passed` and is a rounded diagnostic. [Identity replay](identity.replay.txt)

**Arb replay.** I ran the frozen checker at \(p=5,13,97,997,4093\) in a local environment with Arb and NumPy, using the checkout's `theta.paley_sign` dependency. I also reran the same frozen checker with an independently generated integer multiplier from a direct primitive-root order test and Euler's criterion. The latter reproduced the packaged output byte for byte. Frozen checker SHA-256 is `dede1285e77aad8fa2e4c1fa4c3c87f191b9882d6e78536b9dc9ac321b58d542`. [Checker](research/paley-251-prime-biased-root-column-check.py) · [Saved output](prime.replay.txt)

The float iteration only proposes \(W\) separately for \(h=-1,0,1\). Each proposal is then represented by exact integers divided by \(10^{15}\), enclosed in Arb. In the unnormalized forward DFT, the residual \(\delta K\Phi_h(W)+he-W\) is represented by \(\delta\,\sigma_i\,\widehat{\Phi_h(W)}_i+h-\widehat W_i\). The same additive \(h\) at every frequency is the transform of \(he\). Parseval divides the sum of squared modulus upper bounds by \(n\). For the true row \(W_h\), contraction gives \((1-\delta)\|W-W_h\|\le\|W-F_h(W)\|\). Thus the outward quotient bounds every coordinate error, including the marked one, around the rational proposal. The resulting ball encloses the exact finite stationary mark.

I checked strict \(W_{-1}(0)<0<W_1(0)\) on the full Arb balls at all five orders. The largest residual-to-root upper bound over the fifteen solves was below \(5.6\cdot10^{-13}\). Each interval for the computed difference \(B_1-x^2/4\) contains zero, with maximum absolute upper bound below \(6\cdot10^{-13}\) in the rerun. Interval inclusion checks finite consistency and measures its precision. The exact identity follows from the algebra above. Neither numerical replay supplies a bound on the prime-uniform rate or on the original orbit tail.

## Release clarifications

Credit the collapse with the zero-bulk-floor and single strictly positive mark hypotheses. The explicit scalar and bare logarithm use the stated compensation at \(|h|<2\). For evenness cite commutation with inversion. Keep the two observables' \(R_h\) conventions explicit. For the exact-column control cite the fixed-degree Katz input and sufficiently-large-prime quantifier. Give the D2 rate in its chosen units and carry the original positive-floor parameter, fixed threshold and window. These are scope and notation clarifications. No formula in the exact frozen reports needs a mathematical correction. The blind result and frozen inputs retain their bytes, and no additional research session was launched.
