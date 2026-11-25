# Round 207. A dense polynomial in nonedge codegrees still costs \(q/8+o(q)\)

GPT research worker, ordinary mathematical argument and interval-certified finite comparisons.

For every sequence of odd prime powers \(q\equiv1\bmod4\) tending to infinity, let \(c_3(q)\) be the infimum of the largest eigenvalue of \(E+tF+bB+sS\), with arbitrary real coefficients chosen anew in each field. Here \(S=B\circ C\circ C/\sqrt q\) uses entrywise multiplication. Then
\[
                         c_3(q)/q\longrightarrow 1/8 .
\]
The third slope is genuinely new at many finite orders. The lower bound uses actual dual probabilities annihilating all three slopes. The new arithmetic ingredient is the distinction between the two unrestricted symmetric-square Mellin traces and the two traces carrying the nonedge sign. The latter two form a dual pair.

## Exact positional reduction

Let \(Q=(\mathbb F_q^\times)^2,\ n=(q-1)/2,\ d=(q-5)/4,\ h=d-d^2/n\).
The edge, nonedge and sign rows on \(Q\) are \(A=1_{\{\sigma=1\}}, B=1_{\{\sigma=-1\}},\sigma(x)=\chi(1-x)\). Matrices are the corresponding multiplicative circulants. The hat denotes the unnormalized character sum. Set \(C=A^2-(d^2/n)J-hI\) with **matrix** square, \(E=A\circ C,\ F=B\circ C\). For \(x\ne0,1\) in the full field put \(\tau(x)=\sum_u\chi(u(u-1)(u-x))\). R6's exact \(\sigma*\sigma=(\tau-2)/2\) on \(Q\setminus\{1\}\) and R201's expansion give \(C(x)=\tau(x)/8+c\) on \(B\), where \(c=1/4-1/n\). Hence, defining the zero-diagonal row \(U(x)=B(x)(\tau(x)^2-q)/q^{3/2}\) on nonedges and zero elsewhere, we have the exact identity
\[
 S=\frac{q}{64}U+\frac{2c}{\sqrt q}F+
              \frac{q/64-c^2}{\sqrt q}B .
\]
Thus the slopes may be taken to be \(\widehat F/q,\widehat B/\sqrt q,\widehat U\) for the normalized objective. On a nonempty nonedge set, the span of \(B,F,S\) has dimension \(\min(3,m)\) where \(m\) is the number of distinct nonedge codegrees, by the Vandermonde determinant. When \(m=2\), for example, the pointwise square equals \((c_1+c_2)C-c_1c_2\) on the two levels \(c_1,c_2\). Entrywise squaring in position is neither matrix squaring nor squaring a Mellin transform.

## Full masked Mellin trace, including the boundary

Write \(r=\sqrt q\), let \(\alpha\) be either lift of \(k\in\widehat Q\) to the full multiplicative group, and set \(m_M(\alpha)=\sum_{x\ne0}\alpha(x)t_M(x)\) for the perverse trace \(t_M\). Write \(M^\chi=M\otimes\mathcal L_{\chi(x)}\) for the *ordinary* Kummer twist. All objects below are middle extensions from \(\mathbb G_m\setminus\{1\}\), and the positive real square root gives the half-Tate normalization. Put
\[
 L=\mathcal L_{\chi(1-x)}(1/2)[1],\quad N=\mathrm{TwLeg}(1)[1],
 \quad P=(\operatorname{Sym}^2\mathrm{Leg})(3/2)[1],
 \quad D=(\mathcal L_{\chi(1-x)}\otimes\operatorname{Sym}^2\mathrm{Leg})(3/2)[1].
\]
The symmetric square here is the ordinary symmetric square of the rank-two local system on the smooth locus. The trace of the elliptic curve is \(-\tau(x)\) and its determinant is \(q\). Consequently \(t_P(x)=-(\tau(x)^2-q)/q^{3/2}\), and \(t_D(x)=\chi(1-x)t_P(x)\) off 1. The minus sign is the perverse shift. At 1 the single unipotent block of size three in \(P\) has an invariant line with ordinary unnormalized eigenvalue \(1\): the invariant line in the nodal Legendre family has eigenvalue \(\pm1\), and its square spans the invariant line in the symmetric square. Thus \(t_P(1)=-q^{-3/2}\). The quadratic twist at 1 kills the entire invariant stalk in \(D\). Extending the smooth determinant-subtracted trace \(\tau(1)^2-q\) to this point would give a wrong punctual term.

The full mask off 1 is \((1+\chi(x))(1-\chi(1-x))/4\). Removing the identity gives the exact all-character formula
\[
 W_k:=\widehat U(k)=\frac{m_D+m_{D^\chi}-m_P-m_{P^\chi}}4(\alpha)
                       +\frac{t_P(1)}2.                                      \tag{1}
\]
Both lifts give the same sum. By inversion \(\tau(x^{-1})=\chi(x)\tau(x)\), whereas \(\chi(1-x^{-1})=\chi(x)\chi(1-x)\) since \(\chi(-1)=1\). The symmetric-square trace is inversion-even and real, and the sign-twisted trace obeys \(t_D(x^{-1})=\chi(x)t_D(x)\) including its zero at 1. Thus \(m_{D^\chi}(\alpha)=\overline{m_D(\alpha)}\) on **all** characters. In sheaf terms, the convolution dual is inversion pullback of Verdier dual, and \(D^\vee\simeq D^\chi\) arithmetically. On the smooth locus the ordinary normalized local system has the self-duality \(F^\vee(1)\simeq F\) from the elliptic pairing, while inversion supplies the \(\chi(x)\)-twist. Middle extension gives the claimed isomorphism. There is only one new rank-three convolution factor up to duality.

For comparison put \(X=\widehat\sigma/r,\ T=2X^2-1,\ Y=\widehat{\sigma\,\mathcal F^{-1}T}\). With \(Z=(m_N+m_{N^\chi})/2\), R6 gives \(Y=Z-2X/r\) on all modes. Off the trivial mode \(X=\Re z,\ z=J(\alpha,\chi)/r=-m_L(\alpha)\) and \(|z|=1\). This is the two-lift Jacobi identity with \(J(\alpha\chi,\chi)=\overline{J(\alpha,\chi)}\). At the trivial \(k\) both Jacobi lifts are \(-1/r\) after normalization. With \(H=C-B\), R201 gives exactly
\[
 \widehat F/q=(T-Y+3/q)/16+(1/2-1/n)\widehat B/q,\qquad
 \widehat B_k=(-1-rX_k)/2,\quad
 \widehat H_k=qT_k/8+7/8+1/n\quad (k\ne0).                               \tag{2}
\]
The first equality holds at zero too, where \(\widehat B_0=n/2,\ \widehat H_0=-h-n/2\). Formula (1) uses compactly supported Mellin sums even there. For our generators the bad full characters can only be \(1,\chi\), by the two boundary inertia eigencharacters and Katz's Lemma 3.3. For the order-two \(k\in\widehat Q\), \(\alpha\) has order four and \(\alpha\chi=\bar\alpha\). In this case \(m_N=m_{N^\chi}\) and \(m_P=m_{P^\chi}\) at that lift, since those two underlying trace functions are inversion-even. This coincidence at one frequency has no distributional weight. Discarding it, the trivial frequency, and any other fixed bounded orders removes \(O(1)\) full characters. The upper bound and finite certificates check all frequencies. There is no parity restriction, no power pushforward, and no removed positional contribution at \(-1\).

## Convolution groups and the conditional first moment

The source is Nicholas Katz, [*Convolution and Equidistribution*, author's 185-page PDF](https://web.math.princeton.edu/~nmk/mellin331.pdf), SHA-256 af8a4d93b7795a046480949464621224424060e16d26a3fcca3bcecf12d0aa14. The page references below use the printed page numbers. We work in odd characteristic with \(-1\) square and an auxiliary coefficient prime \(\ell=2\). All starting objects are pure of perverse weight zero, geometrically irreducible middle extensions, arithmetically semisimple, and tame. The positive ordinary-rank objects have their only interior singularity at 1 and are distinct from shifted Kummer sheaves. The following table gives generic local-system rank, Mellin dimension (the drop at 1), and the single Jordan block at each point; \(U_j=\operatorname{Unip}(j)\) and a minus denotes quadratic inertia.

| Object | rank | dimension | 0 | 1 | \(\infty\) |
|---|---:|---:|---|---|---|
| \(L\) | 1 | 1 | \(U_1\) | \(-U_1\) | \(-U_1\) |
| \(N\) | 2 | 2 | \(U_2\) | \(-U_2\) | \(U_2\) |
| \(P\) | 3 | 2 | \(U_3\) | \(U_3\) | \(U_3\) |
| \(D\) | 3 | 3 | \(U_3\) | \(-U_3\) | \(-U_3\) |

An \(x\)-quadratic twist switches the eigencharacters at 0 and infinity and preserves the block at 1. These blocks follow from the local monodromy of the Legendre family, \(U_2,U_2,-U_2\), and its geometric \(\mathrm{SL}_2\) on the smooth locus (Katz, pp. 73–75). Its ordinary symmetric square is irreducible, also after twisting. The dimensions follow from the tame Euler characteristic; the ordinary fiber weight before the perverse shift is \(-1\), obtained from weight 1 with twist \(1\) for \(N\), and weight 2 with twist \(3/2\) for \(P,D\).

* Katz's Theorems 15.1–15.4 (pp. 73–75) give convolution groups \(\mathrm{SL}_2=\mathrm{Sp}_2\) geometrically and arithmetically for \(N,P\) and the indicated \(x\)-twists, with symplectic self-duality. For the four together apply Theorem 13.1 (pp. 65–66), which requires equal even dimension, symplectic self-duality, individual full symplectic groups, and no pair isomorphic geometrically, directly or after translation by \(-1\). An \(N\)-object and a \(P\)-object have different generic ranks. Within a pair the zero inertia eigencharacter distinguishes the twists. Translation by \(-1\) moves the unique interior singularity. The resulting joint group on \(N,N^\chi,P,P^\chi\) is precisely \(\mathrm{SL}_2^4\), both geometrically and arithmetically.
* Theorem 17.1 (pp. 81–82) applies separately to \(D\): take the ordinary pure weight-zero local system \((\operatorname{Sym}^2\mathrm{Leg})(1)\otimes\mathcal L_{\chi(1-x)}\) before the final half twist and shift. It is geometrically irreducible, non-Kummer, and no nontrivial translate fixes its only interior singularity. At 0 the unipotent part is one block \(U_3\); at infinity the unipotent part vanishes. The group is \(\mathrm{GL}_3\) geometrically and arithmetically. Its \(x\)-twist is the convolution dual, not a second independent \(\mathrm{GL}_3\). The same theorem in dimension one (or the nonpunctual rank-one criterion in Corollary 16.3, pp. 79–80) gives \(\mathbb G_m\) for the Jacobi line \(L\).
* For precision about polynomial weights, Theorem 16.1 (pp. 77–78) gives the fiber weights at \(1,\chi\). For \(N\) the two lists are \((-2,2),(0,0)\); for \(P\) they are \((-3,3),(0,0)\); for \(D\) they are \((-3,0,0),(0,0,3)\); for \(L\) they are \((-1),(1)\). Twisting by \(\chi(x)\) exchanges the lists. These are fiber-functor weights, not compact summations at the bad characters. In particular the determinant weights of \(D\) are those of \(L^{\star3}\). No determinant phase or independence of the determinant from \(z\) is needed.

In the joint group on \(L,N,N^\chi,P,P^\chi,D\), the connected geometric derived group contains
\[
              \{1\}\ \times\ \mathrm{SL}_2^4\ \times\ \mathrm{SL}_3.
\]
Indeed the connected group projects onto the connected individual images \(\mathrm{SL}_2^4\) and \(\mathrm{GL}_3\); its derived group maps onto their derived groups and trivially to the two abelian coordinates (the Jacobi line and the determinant). A subdirect Lie algebra of \(\mathfrak{sl}_2^4\) and \(\mathfrak{sl}_3\) is the direct product, since they have no common nonzero simple quotient. The connected closed subgroup therefore contains the full displayed product. The projection onto \(L\) and the four rank-two factors alone is the whole \(\mathbb G_m\times\mathrm{SL}_2^4\).

Consequently, writing \(V=(z,m_N,m_{N^\chi},m_P,m_{P^\chi})\) at good lifts, its field-size limiting law is the product of a Haar circle (the harmless minus in \(z=-m_L\) preserves Haar) and four independent Haar \(\mathrm{SU}_2\) traces. Furthermore, for each fixed continuous test \(f\) on these compact coordinates,
\[
               \mathbb E_\alpha[f(V)\,m_D(\alpha)]\longrightarrow0.       \tag{3}
\]
There is no assumption on the distribution of \(\det D\) conditional on \(V\). In maximal compact groups the kernel fixing \(V\)'s underlying group coordinates contains \(\mathrm{SU}_3\). On every geometric component and on every arithmetic coset, holding the other coordinates fixed and integrating along this subgroup gives \(\int \operatorname{tr}(g h)\,dh=0\) for every fixed \(g\in\mathrm U_3\): the standard three-dimensional representation has zero Haar projector. This applies to the conjugate trace as well. On the four rank-two coordinates, integration against the four full \(\mathrm{SU}_2\)'s gives the product Haar law in every such coset, and the Jacobi marginal is Haar by its full geometric torus. This reasoning controls exactly the moments in use, regardless of components in the joint central characters.

**Uniformity through varying finite fields.** We give the moment argument behind this use of compact groups. On \(V\) take Laurent powers of \(z\) and characters \(\operatorname{tr}\operatorname{Sym}^{j}\) of the individual compact rank-two factors. These span a dense algebra of tests in \(V\); the latter characters are polynomials in the corresponding trace. The resulting geometric representation has no unit constituent if a rank-two degree is nonzero, or if only a nonzero Jacobi exponent remains. With one factor \(m_D\) (or its dual), every such product has no unit by the \(\mathrm{SL}_3\) kernel. For good characters tensor evaluation is middle convolution by Katz's Corollary 4.2 (pp. 27–29); at the bad characters the raw Mellin sums are bounded by the corresponding convolution dimensions by Lemma 2.1 (p. 22) and the compact-support weight bound. Their omission or reinsertion costs \(O_f(1/q)\) for each fixed polynomial word. Averages of middle-convolution traces over all full characters equal their perverse stalk trace at 1 by character orthogonality. Without a geometric unit there is no punctual constituent at 1. The remaining middle-extension contribution there is bounded by its generic rank divided by \(\sqrt q\) by purity (the bound used in the proof of Theorem 7.2 and Remark 7.5, pp. 41–46). Any punctual constituents away from 1 would have zero stalk there; more specifically all generating interior singularities are at 1 and fresh factors are tame at the two ends, so Lemma 19.4 (pp. 105–106) keeps this support within \(\{1\}\).

These constants are field-uniform at fixed word degree. Convolution dimensions multiply, and for geometrically semisimple inputs Theorem 27.2 (p. 174) gives \(r(M\star M')\le d(M)r(M')+r(M)d(M')\) for generic rank \(r\) and convolution dimension \(d\). The table bounds all generator ranks and dimensions independently of the characteristic. Direct summands for the symmetric powers inherit these bounds. Thus the error for each fixed nontrivial test above is \(O_f(q^{-1/2})\). Approximation on the compact range gives (3) and the weak product law (with any bounded exceptional set removed). This proves the required field-size assertions directly, without inferring a prime-field statement solely from a fixed-characteristic extension theorem.

## Splitting the four old corners and exact slope repair

Fix signs \(\epsilon,\eta\in\{\pm1\}\). To get positive \(W\), take a nonnegative continuous bump \(f(V)\) supported where \(\Re z\) is within \(\delta\) of \(\epsilon\), both \(N\)-traces are within \(\delta\) of \(2\eta\), and both \(P\)-traces are within \(\delta\) of \(-2\). Choose it positive on a relatively open smaller product neighborhood. Its limiting mean is positive by the product law. Equations (1) and (3) give
\[
 \frac{\mathbb E[f(V)W]}{\mathbb E[f(V)]}
     \ \ge\ 1-\delta/2-o_\delta(1).
\]
For negative \(W\), move the two \(P\)-traces to within \(\delta\) of \(+2\); the weighted mean is then at most \(-1+\delta/2+o_\delta(1)\). It follows, for each fixed sufficiently small \(\delta\) and every sufficiently large eligible field, that two actual nontrivial modes realize the same old neighborhood, one having \(W\ge 1/2\) and one having \(W\le-1/2\). It is enough to take one lift giving each witness; \(X,Y,W\) themselves descend to \(Q\). The bumps can equivalently be taken symmetric in the two lifts' paired traces. The field threshold can depend on the fixed width. Taking successively smaller widths, and the maximum of the eight thresholds at each width, gives witnesses at all four old corners with old-coordinate errors tending to zero. No shrinking-window equidistribution rate is assumed.

At each corner interpolate the two actual modes with nonnegative weights summing to one to achieve **exactly** \(\mathbb E W=0\). By (2) this interpolated law still satisfies
\[
 \left(\mathbb E\widehat F/q,\mathbb E\widehat B/r,\mathbb E\widehat H/q\right)
       =\big((1-2\eta)/16,-\epsilon/2,1/8\big)+o(1).
\]
The four projected slope vectors limit to the rectangle \([-1/16,3/16]\times[-1/2,1/2]\) at its four vertices. Its interior contains 0, so the convex hull of the four actual points contains 0 for all sufficiently large \(q\) (e.g. all unit-direction support functions vary by at most the largest point perturbation). Mix the four laws to cancel both other actual slopes exactly. The result also cancels \(\widehat S\) by the positional identity and has \(\mathbb E\widehat H/q=1/8+o(1)\). For every \(t,b,s\), the maximum eigenvalue dominates this frequency mean, which equals \(\mathbb E\widehat H\) for all three-parameter completions. The proof permits arbitrarily large coefficients and requires no convergence of optimizers. The finite dual at degenerate small orders is computed in the actual column span.

Conversely \(H=C-B\) is a permitted primal at every order. Equation (2), the trivial eigenvalue, and \(|X|\le1\) give \(c_3(q)\le q/8+7/8+1/n\). This proves the asserted full limit. At square \(q=r^2\) the stronger R201 unrestricted control also gives
\[
 q/8+7/8+1/n-(q+1)/(r+1)\le c_{\rm free}(q)\le c_3(q).
\]
Its dual is the Fourier-uniform probability on the annihilator of the subfield units. It puts mass \(2/(r+1)\) at zero and the remaining mass on \(X=1\). It works in both square-root congruence classes; no subfield control was used in the prime proof.

## Finite certificates

Every interval below is in units of \(10^{-8}\) for the optimum **after division by \(q\)**, with endpoints rounded outward. The two R201 columns are \(F,B\); R207 adds \(S\).

| \(q\) | Nonedge levels | R201 interval | R207 interval | Comparison |
|---:|---:|---:|---:|---|
| \(5^2\) | 2 | [10999999,11000001] | [10999999,11000001] | equal by the two levels |
| \(7^2\) | 3 | [7973918,7973919] | [7973918,7973919] | exactly equal, common primal and dual |
| \(5^3\) | 5 | [6666394,6666395] | [6541039,6541040] | strictly smaller |
| 41 | 3 | [9813427,9813428] | [9642565,9642566] | strictly smaller |
| 97 | 5 | [12500977,12500978] | [12100367,12100368] | crosses \(1/8\) |
| 401 | 10 | [12572276,12572277] | [12553650,12553651] | strictly smaller, above \(1/8\) |
| 1009 | 16 | [12578591,12578592] | [12572678,12572679] | strictly smaller, above \(1/8\) |
| 9413 | 49 | [12507615,12507616] | [12506889,12506890] | strictly smaller, above \(1/8\) |

At 49 equality follows independently of matching endpoints. With the R194 generator indexing, the optimizer in the first two columns equates the values at modes \(6,8,9\); its values at 6 and 12 are identically equal for the base and the first two columns separately, as checked by exact integer cosine sums. Outward interval linear algebra proves the defining three-by-three system nonsingular and all other inequalities strict up to inversion. The four-mode dual solves the sum-one and three zero-slope equalities on \(6,8,9,12\); interval solution of the nonsingular four-by-four system gives four strictly positive weights. Both LPs therefore have the same optimum despite three independent columns.

**Replay from the repository root.**

~~~sh
.venv/bin/python -B research/paley-207-codegree-check.py
~~~

The checker imports R201's exact integer codegree rows, finite baseline routine and even dual rounding, and R194's finite-field construction A. For \(q\le401\) in the table it recomputes all cubic sums on the full field directly using field subtraction and quadratic characters, verifies the two inversion relations and checks the four-term masked trace identity positionally, including the special value at 1. Thus the identity is checked simultaneously for all Fourier characters there. The main LP works on the full group modulo inversion, including zero and the order-two mode. The rational third column is rescaled by an integer using \(\lfloor\sqrt q\rfloor\); its span is identical because its amplitude is free. NumPy FFT and HiGHS only propose coefficients and dual weights. An outward 192-bit Arb DFT of the integralized even primal gives an upper bound. The dual is rounded in position and projected onto the exact common orthogonal complement of the three integer columns by rational Gram–Schmidt. An outward lower spectral bound determines a nonnegative diagonal correction to make it PSD, and division by the new diagonal restores unit trace after normalization by \(n\). All three annihilations are checked by integer dot products, and the dual objective is rational. The brackets do not rely on a numerical optimality flag. The special 49 calculation reuses Arb DFT values for cosine sums and exact period-four/period-two identities for the tie. No separate field or cosine library written for this round is claimed.

The R207 mission's ten frozen input-file hashes matched. Additional mathematical dependencies are [R6](parallel-witness-6.md) (SHA-256 0e2fddc736e4f3e63ec5f526a104114faf82fc6fd8d789f7d5d0daaf69b58a80), [R23](parallel-graph-shapes-23.md) (53e5a612bb2b00e14de44bb9d0a332de14ffed6ffa2e560c39b114add7cf0236), the direct comparison [R201](gpt-codegree-completion-test-201.md), and the Katz source specified above. The earlier [smoothing calculation](smoothing.md) used one unconditioned signed symmetric-square moment; it neither supplied the full Mellin support nor separated these slopes. R202 bounded sparse changes and proposed this dense experiment. The finite computation uses [R194 field code](paley-194-nsuniv-field.py) (8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7) and [R201 certificate code](paley-201-codegree-check.py) (09fce71a254ba79e36dc42a46504003713ba2114c1e4a38fae89f0f687fc1531).

## Verdict

**Refuted for this three-parameter construction.** The optimized cost has full normalized limit \(1/8\) through all eligible odd prime powers, hence through all eligible primes. The finite threshold crossing at \(97\) gives no fixed proportional asymptotic gain. For the unrestricted completion the new dual annihilates only a three-dimensional family of perturbations; the remaining prime obligation is \(\limsup_{p\equiv1(4)}c_{\rm free}(p)/p<1/8\). A saving there would improve the R201 upper bound \(\theta_+(p)\le 2+\sqrt{p/2+4c_{\rm free}(p)}\) by a fixed proportion of \(\sqrt p\). The ordinary prime theta limit remains open. Retire this dense column as an asymptotic improvement to the two-column family.
