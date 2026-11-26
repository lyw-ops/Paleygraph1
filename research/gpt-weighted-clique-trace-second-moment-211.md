# R211. Bilinear cancellation for partly localized clique supports and square-order obstructions

The fixed Frobenius deficit holds for prime local cliques with at least half their vertices in a bounded cover by short multiplicative power images. No multiplicative-energy cutoff, square-image clique assumption or stabilizer is required on this class. At square orders in both root congruence classes, there are actual local cliques meeting the numerical prime size bound for which the normalized squared Frobenius norm tends to one and the normalized top centered eigenvalue tends to \(1/(8\sqrt2)\). The unrestricted prime problem remains open.

## The block and the corrected Mellin identity

Let \(q\equiv1\pmod4\) be an odd prime power, \(Q=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\), and let \(K\subset Q\) be a local clique of size \(k\). Write \(m_K(a)=|K\cap aK|\) and \(\mathcal E_\times(K)=\sum_{a\in Q}m_K(a)^2\). The normalized quadratic character has \(\chi(0)=0\). For \(a\ne0,1\) put \(\tau_q(a)=\sum_t\chi(t(t-1)(t-a))\). Its sign is the negative of the ordinary elliptic Frobenius trace. Direct change of variable gives \(\tau_q(a^{-1})=\chi(a)\tau_q(a)\), and thus it is inversion-even on \(Q\). The square is inversion-even on the full multiplicative group. Define the real symmetric block \(T_K(x,y)=\tau_q(y/x)\) for distinct \(x,y\in K\), and set its diagonal to zero. Then
\[
 W(K):=\|T_K\|_F^2=\sum_{a\in Q\setminus\{1\}}m_K(a)\tau_q(a)^2.
\]
Here \(m_K(a)\) counts ordered pairs. This expression uses neither the signed spectrum nor the squared multiplicities in \(\mathcal E_\times\).

The R201/R207 edge formula is \(C_{KK}=T_K/8+bI-bJ\), where \(b=3/4+1/n\). Consequently \(\lambda_{\max}(C_{KK})\le b+\|T_K\|_F/8\). For \(p\) prime, \(k(k+1)\le(p-1)/2\) by Hanson–Petridis applied to \(K\cup\{0\}\), so in particular \(k^2\le p/2\). On \(k<(1/2-\epsilon)\sqrt p\), the Hasse bound gives \(\lambda_{\max}(C_{KK})/p\le 1/8-\epsilon/4+O(p^{-1/2})\). This and the R208 fixed-budget estimate for \(\mathcal E_\times\le A k^2\) explain the residual set in the mission. The centered score is the clique-decomposable part of the R201 free-completion dual. A deficit throughout this class would leave the rest of the PSD cone and the ordinary Lovász theta limit open. [R208, Sections 1–3](gpt-clique-supported-completion-dual-208.md) · [Hanson–Petridis, Corollary 1.5](https://arxiv.org/abs/1905.09134)

Define the zero-diagonal row \(V(a)=(\tau_q(a)^2-q)/q^{3/2}\) for \(a\in Q\setminus\{1\}\). In the notation of R207 let \(P=(\operatorname{Sym}^2\mathrm{Leg})(3/2)[1]\), \(D=P\otimes\mathcal L_{\chi(1-a)}\), with the twist formed on the smooth locus before middle extension, and let \(m_{P}(\alpha)\) denote the raw compactly supported Mellin sum. The trace \(t_P=-V\) off \(1\) in \(Q\), and \(t_P(1)=-q^{-3/2}\), because the invariant nodal line of the ordinary Legendre sheaf has eigenvalue squared equal to one. The twist gives \(t_D(1)=0\). For a character \(j\) of \(Q\), take either lift \(\alpha\) of its conjugate to \(\mathbb F_q^\times\), and use the unnormalized hat \(\widehat f(j)=\sum_a f(a)\overline{j(a)}\). The exact transforms are
\[
\begin{aligned}
\widehat V(j)&=-\tfrac12(m_P+m_{P^\chi})(\alpha)+t_P(1),\\
\widehat{1_{\chi(1-a)=1}V}(j)&=-\tfrac14(m_P+m_{P^\chi}+m_D+m_{D^\chi})(\alpha)+\tfrac12t_P(1).
\end{aligned}
\]
Indeed, the respective masks off \(1\) are \((1+\chi(a))/2\) and \((1+\chi(a))(1+\chi(1-a))/4\); then subtract the middle-extension value at the diagonal. R207's nonedge transform carries the opposite sign on the two \(D\)-terms. Since \(m_K\) vanishes on nonedges, either formula applies to the moment. With \(w_j=|\widehat{1_K}(j)|^2/(nk)\), a probability on \(\widehat Q\), the exact identity is
\[
 W(K)=qk(k-1)+q^{3/2}k\sum_j w_j\widehat V(j).
\]
At the trivial \(j\) use the actual raw Mellin values at \(1,\chi\), and \(w_0=k/n\). These raw values are bounded uniformly. For instance the ordinary normalized symmetric-square sheaf on \(\mathbb G_m\) has weight at most zero, Euler characteristic \(-2\) (rank three on the three-punctured line, adding back the invariant line at \(1\)), and trivial \(H_c^0,H_c^2\) after any Kummer twist. The latter vanishing follows from middle extension and geometric irreducibility of rank three. Grothendieck–Lefschetz and the weight bound thus give \(|m_P(\alpha)|\le2\) for all lifts. In particular the trivial contribution to \(W\) is \(O(q^{3/2}k^2/n)=O(q^{3/2})\) for \(k=O(\sqrt q)\). For comparison, the full smooth unmasked centered sum is exactly \(\sum_{a\ne0,1}(\tau_q(a)^2-q)=-3\). To see this, set \(u(t)=\chi(t(t-1))\). Its sum is \(-1\) and its squared sum is \(q-2\). The two-character correlation gives \(\sum_a\tau_q(a)^2=q(q-2)-1\), with \(\tau_q(0)=\tau_q(1)=-1\). This full-field identity does not determine the square or edge masks.

The R207 Laurent correction concerns the exceptional-character reinsertion in unweighted compact-group tests. The formulas here already use raw sums at all lifts and contain no reciprocal of an exceptional Jacobi value. The joint limit laws distinguish the compact factors, but they do not estimate an average with this moving \(w\). In fact \(n\sum_jw_j^2=\mathcal E_\times(K)/k^2\) by Plancherel. On primes the bound \(|\widehat V(j)|\le2+q^{-3/2}\) alone would yield \(W/p^2\le c^2+2c+o(1)\) if \(k/\sqrt p\to c\); even when \(c=1/2\), this is \(5/4\). This bound and the elementary Hasse bound \(4pk(k-1)\) do not give a uniform deficit over the residual size window. [R207, equation (1) and the monodromy table](gpt-dense-codegree-square-207.md) · [R207 Laurent correction](../coordination/checkpoints/round-207-laurent-correction.md)

## A fixed loss when one vertex of most pairs has a short-power representation

Fix constants \(C_0>0\), an integer \(D_0\ge1\), and an integer \(B_0\ge1\), all independent of \(p\). Let \(U\subseteq K\) be covered by at most \(B_0\) sets of the form
\[
  \{d_i t^{e_i}\bmod p:1\le t\le C_0\sqrt p,\ t\in\mathbb Z\},
  \qquad d_i\in\mathbb F_p^\times,\quad 1\le |e_i|\le D_0.
\]
Here the \(d_i,e_i\), the vertices and their chosen representations can depend on \(p\). Negative powers are interpreted in \(\mathbb F_p^\times\). An arbitrary subset of each image may be used. For any fixed \(c_0>0\), uniformly over eligible primes and such cliques with \(k\ge c_0\sqrt p\), if \(|U|\ge c_0\sqrt p\), then
\[
 \boxed{\; W(K)\le p\{k(k-1)+3(k-|U|)(k-|U|-1)\}+O_{c_0,C_0,D_0,B_0}(p^{2-1/2000}).\;}\tag{1}
\]
In particular \(|U|\ge k/2\) gives \(W(K)/p^2\le7/8+o(1)\) throughout the actual prime size window, so \(\eta=1/16\) works for all sufficiently large primes in this class. More generally, for fixed \(\rho=1-1/\sqrt3+\gamma\) with \(0<\gamma\le1/\sqrt3\), \(|U|\ge\rho k\) gives \(W/p^2\le \tfrac12(1+3(1-\rho)^2)+o(1)\). One may use \(\eta=[1-3(1-\rho)^2]/4>0\) eventually. This is the sufficient threshold obtained from (1) at the largest allowed prime size. If desired the coverage conclusion also includes every smaller \(k\) by choosing \(c_0=1/10\) for \(k\ge\sqrt p/4\) and using the Hasse estimate \(W\le p^2/4\) for \(k<\sqrt p/4\).

### The Type II estimate and its parameters

Use Fouvry–Kowalski–Michel–Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459v4 (16 October 2026), Theorem 1.3(2), PDF SHA-256 `c27acc820915d0fe8de7e8b814b7940f4160adcd72a256a3217943d54abed3be`. For a non-solvable middle-extension sheaf on the prime affine line with trace \(F\), an arbitrary \(M\)-element \(\mathcal M\subset\mathbb F_p^\times\), \(n\sim N\) meaning \(N\le n<2N\), and fixed nonzero exponent \(e\), the theorem bounds \(\sum_{m,n}\alpha_m\beta_nF(m n^e)\) by
\[
 \ll_{\varepsilon,e,\ell,\mathrm{complexity}} p^\varepsilon\|\alpha\|_2\|\beta\|_2(MN)^{1/2}
 \left(M^{-1}+\left(\frac{p^{3/4+7/(4\ell)}}{MN}\right)^{1/\ell}\right)^{1/2}
\]
when \(\ell\ge2\) is an integer and \(10p^{3/(2\ell)}\le N\le p^{1/2+3/(4\ell)}\). This uses their more general monomial kernel with exponent on \(m\) set to one. To avoid notation overlap, the moment integer \(\ell\) in this display is independent of the coefficient prime of the sheaf. [Fixed v4 PDF, Theorem 1.3(2) and Definition 1.2](https://arxiv.org/pdf/2511.09459v4)

Take \(F\) to be the trace of the ordinary middle extension to \(\mathbb A^1\) of \((\operatorname{Sym}^2\mathrm{Leg})(1)\) from \(\mathbb A^1\setminus\{0,1\}\), with coefficient prime 2. On the smooth locus \(F=(\tau_p^2-p)/p\). The Legendre sheaf is tame, pure of weight one and has geometric monodromy \(\mathrm{SL}_2\). The symmetric square has geometric image \(\mathrm{SO}_3\), acts irreducibly, and is infinite and non-solvable. The Tate twist makes it weight zero on the smooth locus and the ordinary middle extension is mixed of integral weights at most zero. The three tame singularities and fixed rank bound its complexity independently of \(p\). This supplies the precise hypothesis of Definition 1.2. At \(1\), \(F(1)=1/p\); \(F(0)\) is immaterial because neither factor vanishes in the bilinear sum. Using the smooth formula at \(1\) would introduce a spurious term of order one per diagonal ratio. [R207 symmetric-square normalization and tame Legendre monodromy](gpt-dense-codegree-square-207.md) · [Fixed v4 PDF, Definition 1.2 and Section 11](https://arxiv.org/pdf/2511.09459v4)

Disjointly assign each vertex of \(U\) to one image and select one preimage for it. This ensures the \(\beta_n\) within each piece are 0 or 1, even if the power map has multiple preimages of the same vertex. Use any \(A\subset Q\) with \(c_0\sqrt p\le |A|\le\sqrt p\). For a selected piece indexed by \(i\), rewrite \(F(y/x)=F((d_i/x)n^{e_i})\) for \(x\in A,y\in U_i\). Thus the first set is exactly \(\mathcal M=d_i/A\), of size \(M=|A|\), with all \(\alpha_m=1\). No arithmetic assumption is used on \(A\). Partition the positive integer representatives into \([2^j,2^{j+1})\), take \(N=2^j\), and zero-pad \(\beta_n\) outside the chosen representatives (including the last interval above \(C_0\sqrt p\)). Discard intervals with \(N<p^{7/16}\). These contain fewer than \(2p^{7/16}\) representatives per piece and contribute \(O(p^{15/16})\) to \(\sum_{x\in A,y\in U}F(y/x)\) by the uniform bound \(|F|\le3\) on the nonzero arguments. Use \(\ell=12\), \(\varepsilon=1/2304\) for the remaining intervals. The theorem requires \(10 p^{1/8}\le N\le p^{9/16}\), and here \(p^{7/16}\le N\le C_0\sqrt p\), within range eventually. Also \(MN\ge c_0 p^{15/16}\), while the numerator exponent in the theorem is \(3/4+7/48=43/48\), leaving a difference \(1/24\). Thus the parenthesis to the one-half power is \(O_{c_0}(p^{-1/576})\). Since \(\|\alpha\|_2=\sqrt M\) and \(\|\beta\|_2\le\sqrt N\), the prefactor before this saving is \(O(p^{1+1/2304})\). There are \(O_{C_0}(\log p)\) intervals and at most \(B_0\) pieces. This proves \(\sum_{x\in A,y\in U} F(y/x)=O(p^{1-1/2000})\). The quadratic trace \(F\) is inversion-even on the smooth ratios here. The sum over all ordered pairs with an endpoint in \(U\) is the sum over \(K\times U\) twice minus the sum over \(U\times U\); apply the estimate to both, subtracting the \(O(k/p)\) diagonal. On distinct pairs in \((K\setminus U)^2\), use \(0\le\tau_p^2\le4p\). Restoring the mean \(p\) and multiplying the error by \(p\) proves (1).

The proof controls arbitrarily repeated quotients. Its support hypothesis is different from square-image closure or a bounded number of full subgroup cosets. It is also more specific than large unweighted energy. Neither R208 nor R210 supplies such a cover on the remaining cliques. Averaging over a single multiplier does not provide one: the expected intersection with the dilated ordinary interval is at most \(C_0 k\sqrt p/(p-1)=O(1)\) at the relevant size. The theorem with one arbitrary variable still requires a short integer interval for the other. Applying the interval theorem with a length comparable to \(p\), or replacing that interval by an arbitrary equally large set, gives no estimate used here. Even on arbitrary sets the trace-function estimate of Ping Xi, Theorem 1.1 for bountiful sheaves, has a term proportional to \((\sqrt p/M)^{1/(2r)}\) relative to the desired full mass at square-root size. One would additionally have to check whether the chosen formulation covers this particular Legendre trace. [Ping Xi, arXiv:2211.14702v3](https://arxiv.org/pdf/2211.14702v3)

## Square-order counterexamples even with the numerical prime size bound

Let \(r\) tend to infinity through odd primes in either class \(1,3\pmod4\), \(q=r^2\), and choose any \(K\subset\mathbb F_r^\times\). This is an actual local clique because all nonzero subfield elements are squares in \(\mathbb F_q\). Let \(U_j(a)\) be the ordinary normalized trace of \(\operatorname{Sym}^j\mathrm{Leg}\) over \(\mathbb F_r\) for \(a\ne0,1\), with \(U_j(1)=0\) by definition for this cyclic convolution. Put \(z=\tau_r(a)/\sqrt r\). Then \(U_2=z^2-1\), \(U_4=z^4-3z^2+1\), and Frobenius squared gives exactly
\[
 \tau_{r^2}(a)=2r-\tau_r(a)^2=r(1-U_2(a)),\qquad
 \tau_{r^2}(a)^2=r^2(2+U_4(a)-U_2(a))
\]
on every off-diagonal ratio. The sign convention in the first equality is required for the centered block. Over \(\mathbb F_r\), for any multiplicative character \(\alpha\) and \(j=2,4\),
\[
 \left|\sum_{a\in\mathbb F_r^\times\setminus\{1\}}\alpha(a)U_j(a)\right|\le(j+1)\sqrt r.
\]
Indeed the symmetric power stays geometrically irreducible of rank \(j+1>1\) after the Kummer twist, so compact \(H_c^2\) vanishes, and \(H_c^0=0\) on the smooth open curve. The sheaf is tame at all three punctures and has weight zero after normalization. The compact Euler characteristic is \(-(j+1)\), hence the dimension of \(H_c^1\) is \(j+1\). Grothendieck–Lefschetz and the weight bound give the estimate, including the trivial character. Thus on the full cyclic group \(\mathbb F_r^\times\) the symmetric convolutions have operator norms at most \(3\sqrt r,5\sqrt r\), and the same holds for their compressions. It follows for every such \(K\) that
\[
 |W(K)/q-2k(k-1)|\le 8\sqrt r\,k,
 \qquad \left\| C_{KK}-(r/8-b)(J-I)\right\|_{\rm op}\le (3/8)r^{3/2}.
\]
For the first inequality pair the convolution with \(1_K\), of squared norm \(k\); the second uses the exact signed edge formula. For the full subfield clique \(k=r-1\), \(W/q^2\to2\) and the centered indicator score tends to \(1/8\), consistent with R208 and the square free-completion control. A stronger test uses \(k_r=\max\{k:k(k+1)\le(r^2-1)/2\}\le r-1\). For example choose the first \(k_r\) nonzero residues in \(\mathbb F_r\). Then \(k_r/r\to1/\sqrt2\), and Cauchy–Schwarz on the subfield quotient group gives \(\mathcal E_\times(K)/k_r^2\ge k_r^2/(r-1)\to\infty\). The conclusions are
\[
 \frac{W(K)}{q^2}\longrightarrow1,\qquad
 \frac{\lambda_{\max}(C_{KK})}{q}\longrightarrow\frac{1}{8\sqrt2}.
\]
Thus the Frobenius test fails on cofinal actual controls even when the numerical size window and any fixed lower energy cutoff are imposed. The signed score nevertheless has a fixed deficit. This requires a prime-field step in a full proof of the proposed estimate. It does not refute the estimate through primes. The prime-only Type II theorem in the preceding section cannot be applied with the cardinality \(q=r^2\) as modulus. The odd nonsquare extension \(125=5^3\) separately tests the character, diagonal and signed-spectrum calculations, and has no square-root subfield control. [R208 square comparison](gpt-clique-supported-completion-dual-208.md) · [Ordinary theta at squares](square-order-control.md)

## Exact finite controls

From the checkout root run

```sh
.venv/bin/python -B research/paley-211-weighted-check.py
curl -fsSL https://arxiv.org/pdf/2511.09459v4 | shasum -a 256
```

The checker builds each field with `python-flint`, without importing earlier project modules, and counts quadratic characters, cubic traces, common neighbors and quotient multiplicities exactly. It checks the full smooth centered sum \(-3\), the inversion identity and all edge entries of \(8nC\) before evaluating cliques. It also prints the **raw integer** trivial sums on the square and plus masks. For example, at \(q=125\) these are \(-373,-558\), while at \(q=49\) they are \(53,81\). Neither is the full smooth sum or dropped by the Mellin calculation.

The first table ranges over every maximal clique up to square multiplication, except the explicitly selected clique at 853. Each orbit meets the cliques through exponent zero. Pivoted Bron–Kerbosch enumerates that rooted list, and normalized roots count each orbit through orbit–stabilizer. Both objectives are monotone under clique enlargement, by nonnegative squares for \(W\) and Rayleigh extension by zero for the signed top. The finite enclosures use integer bisection with fraction-free tests of positive definiteness and have no floating inputs. Bracketed integers are outward endpoints in units of \(10^{-8}\). Exact rational maxima use nonnegative coefficients of the characteristic polynomial of the block shifted by the proposed maximum, plus an attained eigenvalue.

| \(q\) | Maximal cliques (rooted translation orbits) | Size of chosen \(W\)-maximizer | \(W/q^2\) | Its signed top divided by \(q\) | Best signed top divided by \(q\) |
|---:|---:|---:|---:|---:|---:|
|37|60 (4)|3|\(472/1369\)|[4204204,4204205]|[6576501,6576502]|
|41|25 (2)|4|\(688/1681\)|\(1/20\)|\(1/20\)|
|97|1152 (25)|4|\(3376/9409\)|[7237972,7237973]|[7237972,7237973]|
|25|15 (2)|4|\(432/625\)|\(1/300\)|\(1/12\)|
|49|34 (3)|6|\(3576/2401\)|\(73/1176\)|\(73/1176\)|
|125|1364 (22)|6|\(792/3125\)|[2012903,2012904]|[3184184,3184185]|
|853|selected|6|\(28088/727609\)|[1347578,1347579]|uncomputed|

At 37 the odd subgroup \(K=\{1,10,26\}\) has energy 27, all six traces equal to \(-6\), moment 216, centered indicator score \(-28/333\), and centered top \(14/333\), with both scores normalized by \(q\). The Frobenius maximizer has exact multiset \((-6:2,10:4)\), while the signed maximizer has \((-6:4,10:2)\) and moment 344. At 41 the four-element subgroup has energy 64 and centered indicator score \(-43/820\). The direct R210 comparison at 853 uses \(\{1,56,220,221,378,419\}\) of energy 106 and centered indicator score \(366/60563\). At 125 the signed maximizing block has moment \(3704<3960\) and energy 94, while the Frobenius maximizing block has energy 78. At orders 25 and 49 the full subfield indicator scores are \(-1/100\) and \(19/1176\). The six-vertex square subfield block at 49 has eigenvalues of \(nC\) equal to \(73,19,25,25,-71,-71\). Separately, the R208 alternating four-vertex block at 49 has moment 816 and the same normalized signed top \(73/1176\). The script checks the exact R208 full completion primal row on the independently constructed edge mask and the nonnegative characteristic coefficients of its slack, so the four-vertex signed value again gives the exact common value at 49. The R208 interval optima for the full free completion at the other fields are separate from the signed column. [R208 finite comparisons and completion certificate](gpt-clique-supported-completion-dual-208.md#4-finite-comparisons) · [R210 actual six-vertex example](gpt-bounded-coset-rectangular-audit-210.md#independent-exact-controls)

For a larger pair in both square-root classes, exact arithmetic over the roots and the proved Frobenius-squared relation give the following truncated subfield values. The subsets consist of the first \(k_r\) positive residues and meet \(k_r(k_r+1)\le (r^2-1)/2\). The checked values above one illustrate the obstruction. Its cofinal statement follows from the proof above.

| \(r\) | \(r\bmod4\) | \(k_r\) | \(W/q^2\) | Energy | Centered indicator divided by \(q\) |
|---:|---:|---:|---:|---:|---:|
|5|1|3|\(216/625\)|21|\(-1/150\)|
|7|3|4|\(1584/2401\)|46|\(1/56\)|
|1009|1|712|\(1037138427360/1036488922561\)|255046668|\(448615417849/5124856861040\)|
|1019|3|720|\(1091447284672/1078193566321\)|264083630|\(28341644653/323457758388\)|

All exact score and moment computations are finite tests. The size and energy hypotheses used in the cofinal square comparison are proved independently of them. The cubic extension at 125 has neither the prime modulus for Type II nor the quadratic-extension Frobenius comparison. It tests the weighted block identities and the finite difference between signed and squared objectives on a nonsquare extension.

## Verdict

**Supported on the stated short-power-coverage class, inconclusive for general eligible primes.** Equation (1) is a uniform weighted Frobenius estimate with an explicit eventual loss for covers of proportion \(\rho>1-1/\sqrt3\), including cliques above any fixed normalized-energy cutoff. For half coverage one may take \(\eta=1/16\), giving \(\lambda_{\max}(C_{KK})\le b+p\sqrt{15/16}/8\) eventually. The analytic input estimates one arbitrary factor against the short power image, so it applies to pairs with just one covered vertex. It leaves the quotient-weighted second moment on the general, high-energy, insufficiently covered residue class open. The square-order construction in both congruence classes proves that a field-general uniform Frobenius estimate can fail even at the numerical prime size bound and with diverging normalized energy, while its signed top still has a fixed deficit. It supplies neither a prime failure nor a signed near-saturation sequence.

A remaining sufficient estimate is a prime-uniform centered correlation bound \(\sum_{x\ne y\in K}F(y/x)\le (1/2-\eta)p\), for some fixed \(\eta>0\) uniformly over \(k(k+1)\le(p-1)/2\), \(k\ge(1/2-\epsilon)\sqrt p\), and \(\mathcal E_\times(K)>A k^2\) with fixed \(0<\epsilon<1/2\) and finite \(A\). At a narrower size range one can instead use the permitted headroom \(p-k(k-1)-\eta p\). The new theorem replaces that centered sum by \(3(k-|U|)(k-|U|-1)+o(p)\) on its actual partial-cover class. The needed cancellation on arbitrary pairs in the remaining high-energy cliques is an extra arithmetic assertion, beyond the complete symmetric-square Mellin laws. The prime free-completion saving and ordinary Lovász theta limit remain open.
