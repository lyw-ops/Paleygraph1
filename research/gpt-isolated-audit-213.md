The study gives two routes to a small signed block \(T_{K,U}\). **The translated Type II argument covers arbitrary column weights on a full affine interval. The clique-intersection argument gives the stronger bound for actual clique columns.** Their conclusions overlap on \(U\subset K\), but only the first route addresses the full ambient interval, and only the second shows that deleting boundedly many affine pieces removes \(o(\sqrt p)\) clique vertices.

### Shared estimates and dependencies

| Claim | Dependencies and scope |
|---|---|
| Translated Type II bound (4) | The new input is the center-uniform ratio-collision estimate (2). It controls the weighted second moment of \(\nu\) because multiplication by \(u_1/u_2\) matches row labels and preserves the \(\ell^2\) norm. The endpoint cutoff and the exceptional-ratio restriction must then leave exactly the complete moment bounded by FKMS. The half-modulus example identifies the failed integer-lift step in extending the printed argument. It is compatible with (2). |
| Ambient signed bound (1) | This specializes (4) using \(m=d/x\), \(y=dn\), the normalized Legendre trace, and the correction at coincident labels. At \(\ell=12\) and \(kN\asymp p\), the stated saving before the \(p^\epsilon\) loss is \(5/1152\). The pairwise clique-difference condition plays no role in this cancellation. |
| Clique occupancy and bound (6) | The difference condition gives \(u(u-1)\le u\|\widehat w\|_\infty\). The cited mixed character-sum bound yields \(u\ll p^{11/24+\epsilon}\). Hasse and \(k=O(\sqrt p)\) then give \(\|T_{K,U}\|\ll p^{47/48+\epsilon}\). This route bypasses both the collision estimate and the FKMS complete moment. It also supplies the cardinality estimate used in the residual-size and eigenvector-mass conclusions. |
| Ambient separation (5) | The irrational-center construction and the finite set of rational ratios give a separate comparison with bounded unions of anchored powers. Its uniformity requires fixing the auxiliary primes and exponent range before taking \(p\) to infinity. It makes no existence claim about a large clique in the separating interval. |

The common downstream obligation for signed deletion is a uniform \(\|T_{K,U}\|=o(p)\). Either analytic route supplies it on affine clique columns. Symmetry and the centered-matrix formula convert it into an \(o(p)\) change in the top eigenvalue. Combining affine pieces with the inherited anchored-power pieces uses the weaker common saving \(1/2000\). The near-null interpretation additionally depends on the R208 deficit identity. Occupancy gives a second way to exclude positive mass on affine pieces for an actual eigenvector with eigenvalue of order \(p\), using its coordinate bound. The proposed square-image test concerns the different kernel \(\chi(t-s)\chi(t+s)\). Its norm estimate remains a sufficient condition for sparse occupancy there.

### Controls and independent validation

The strongest finite comparison is at \(p=457\), where direct cubic counts and common-neighbor counts check the same off-diagonal entries by different formulas on the same inherited clique. The rational Gram tests enclose the **rectangular singular norm divided by \(p\)**. Exhausting all multipliers compares each displayed support with one anchored exponent-one interval of length 21. The broader comparison with bounded unions of powers depends on (5).

The \(p=257\) enumeration tests every center at one scale and one wrapping weighted example. The \(p=65537\) cases test the amplification parameters and exhibit the failed lift. The inherited extension-field ticks measure the **centered top eigenvalue divided by \(q\)**, a different observable. The square-field family tests a field-general extrapolation, while \(125=5^3\) provides a nonsquare extension control. None supplies a cofinal prime-field witness.

Independent validation has three priorities.

1. **Audit the passage from (2) to (4) against the cited FKMS version.** The integer-line count is inspectable in the text. The substantive dependency is whether the endpoint-dependent Fourier coefficients can be removed with a common phase, the exceptional ratios stay excluded in the completed sum, and the cited propositions bound precisely that sum. The specialization also needs the Legendre sheaf hypotheses, normalization and singular-value correction at \(z=1\) checked.
2. **Verify the mixed character-sum theorem in the form used for (6).** Uniformity in the real additive phase, the \(r=3\) length range, and the exponent \(1/8+\epsilon\) are what turn the clique sign identity into \(o(\sqrt p)\) occupancy. This is the decisive input for the claim that affine pieces cannot change the residual size by a fixed proportion.
3. **Check the inherited identities and evidence at their stated scope.** The centered-block formula and R208 deficit identity carry the spectral and near-null conclusions. The R213 checker is reproduced, but the inherited checker, source PDF and seven hashed inputs are only described. The reported runs and hashes are provenance claims here. The finite checks do not validate either uniform analytic theorem or the square-family asymptotics.

### Dispatch assessment

A second derivation of (2), the same weighted moment, or the inherited field controls would overlap mathematically with the work identified above. Reusing a common lemma, checking it independently, and unknowingly duplicating its derivation are different histories consistent with that overlap. The text contains no recorded `cand:` match, launch record, timestamps or pre-dispatch comparison from which to choose among them. **Actual assignments, timing, prior comparison and whether dispatch would have changed are unknown.** The unrestricted signed obstruction, the PSD optimum and the ordinary Lovász theta target remain open.

---

## Post-lock mathematical review

## Referee verdict

**I endorse R213 equations (1)–(6) under their stated hypotheses.** The rank-two signed column estimate extends uniformly to \(d(a+[1,\lfloor C\sqrt p\rfloor])\), with both \(a\in\mathbb F_p\) and \(d\in\mathbb F_p^\times\) varying with \(p\). The translated collision count supplies the step missing from a direct invocation of FKMS. I found no substantive gap in the proof.

The gain over R212 is a genuinely larger **ambient support class**. On an actual prime local clique, a separate argument proves that every such affine interval contains \(O_{C,\epsilon}(p^{11/24+\epsilon})\) vertices. Consequently, adding boundedly many affine pieces to an R212 cover gives **no new cofinal clique exclusion with a fixed residual-size margin**. I found one finite-range wording correction, detailed below.

## Dispatch and inherited evidence

There was one R213 research launch, `signed-translated-interval-columns`, in thread `01a21411-e1de-7ee3-ae9c-13a739fe622d`. I verified that the exported mission occurs in the actual worker brief, that the CLI stream records the named thread and a completed turn, that its final matches the saved final, and that the process exited zero. The timestamped rollout confirms the research and blind-review finals.

| Event | UTC on 2026-11-25 |
|---|---|
| Pre-dispatch comparison captured | 18:57:13.586838 |
| Research request | 18:57:25.930276 |
| Research session metadata | 18:57:27.379 |
| Research final / task complete | 19:04:23.971 / 19:04:24.054 |
| Blind review requested | 19:04:37.274183 |
| Blind final / task complete | 19:05:46.639 / 19:05:46.739 |

The comparison preceded the request by **12.343438 seconds**. It was marked `assessed`, selected one lane, and recorded empty candidate and known-shared lists. The blind review was requested **13.220183 seconds after research completion**. Its event stream contains no tool call. Its frozen 5,841 bytes still hash to `60b0da952faff973b1e5945a89a8ae1ca8d77f34309249a6cf26e80d409626e0`.

**Confirmed concurrent shared obligations: zero.** I checked 20 distinct recorded hashes, including the seven mission inputs, the coordinator and synthesis checkpoint, the pre-dispatch material, the research outputs and the frozen blind material. R208 supplied the nonsquare-row identity, R211 the earlier weighted-cover comparison, and R212 the rank-two deletion argument, mass transfer and finite controls. The collision count and the clique-occupancy proof are two arguments within the one dispatched study. The subsequent referee replay is sequential. The records establish this chronology without dating the first discovery of either argument.

## The translated FKMS argument

I checked the supplied FKMS v4 PDF against SHA-256 `c27acc820915d0fe8de7e8b814b7940f4160adcd72a256a3217943d54abed3be`, including the rendered notation on pp. 33–36. Theorem 1.3(2) uses \(n\sim N\), defined as \(N\le n<2N\). Proposition 7.1(2) gives the reduction to complete sums under \(V\le N/10\) and \(M,N,N^2/V\le p\). An arbitrary center requires checking the proof of that reduction. :codex-file-citation{path="/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r213-independent-altnscrq/sources/references/fkms-2511.09459v4.pdf" purpose="source"}

**Congruence and integer lifts.** On p. 36 the bar is on \(u_i\) alone. The printed condition is \(\bar u_2 n_2\equiv\bar u_1 n_1\), equivalently \(u_2n_1\equiv u_1n_2\). The next integer equation on that page has precisely these crossed indices. An extraction that loses the bars gives a different congruence. A separate range shorthand does need care: p. 34 already uses an enlarged interval for the shifted integer, while the subsequent size conditions write \(n\sim N\). R213 correctly keeps the actual enlarged set.

Write \(J=A'+[1,L]\) and \(n_i=A'+t_i\). Then
\[
u_2t_1-u_1t_2\equiv A'(u_1-u_2)\pmod p.
\]
The left side has absolute value at most \(2HL\), irrespective of \(A'\). For fixed \(u_1,u_2\) there are at most \(1+4HL/p\) lifts. Writing \(g=(u_1,u_2)\), each feasible line has step \((u_1/g,u_2/g)\), so contributes at most \(1+(L-1)g/\max(u_1,u_2)\) lattice points. Summing, using \(H\le L\) and \(\sum_{u_i\sim H}(u_1,u_2)\ll H^2\log(2H)\), proves (2). This also counts the zero ratio.

The old uncentered lift really fails. For \(A=(p-1)/2\) and odd \(u_i\in[H,2H)\), the lifts \(n_i=(p+u_i)/2\) lie in \(A+[1,L]\) when \(L\ge2H\). Their ratios are both \(1/2\), yet the determinant divided by \(p\) is \((u_2-u_1)/2\). Choosing separated odd denominators with \(H\to\infty\) and \(HL=o(p)\) makes the quotient unbounded. This identifies a failed intermediate estimate for translated representatives. The corrected energy estimate accommodates the bucket.

**Weights, endpoints and completion.** Cauchy–Schwarz first removes the arbitrary complex column coefficients at cost \(\|\beta\|_2^2\) in the squared form. Each exceptional row ratio is a multiplicative matching and costs at most \(N\|F\|_\infty^2\|\alpha\|_2^2\). Only the resulting unweighted interval sum is shifted. With \(H=\lfloor N/(10V)\rfloor\), average over the actual integer pairs \(H\le u<2H,\ V\le v<2V\). Their count is comparable to \(HV\). The substitutions
\[
n'=n+uv,\qquad r=n/u,\qquad s_i=um_i
\]
give \(m_i n'=s_i(r+v)\) and preserve \(s_1/s_2=m_1/m_2\). The enlarged lift interval has length \(L\asymp N\), and \(HL\ll N^2/V\le p\). All denominators are invertible. Wrap causes no ambiguity because the endpoint condition is imposed on integer lifts before evaluating the periodic kernel.

For fixed \(u,n\), the allowed \(v\)'s form an integer subinterval. On the cyclic group of length \(\lceil4V\rceil+1\), its normalized Fourier coefficients are \(O((1+|j|)^{-1})\). Summing those bounds permits a maximum over **one common frequency** after summing the representations. Choosing a different maximizing phase for every triple would invalidate the completion. The physical zero column has coefficient zero. The moment calculation retains \(r=0\), as permitted by the complete sum on p. 33.

The first representation moment is \(O(HNM\|\alpha\|_2^2)\). For each collision of two denominator–numerator pairs, the two ordered row matches contribute at most
\[
\left(\sum_m|\alpha_m\alpha_{(u_1/u_2)m}|\right)^2\le\|\alpha\|_2^4.
\]
Thus (2) gives a second moment \(O(HN\log(2H)\|\alpha\|_2^4)\). This is the needed translated replacement for Lemma 7.3 and introduces no \(\ell^\infty\) assumption. Hölder removes these two moments while retaining the exceptional-ratio exclusion in the complete \(2\ell\)-moment. Expansion gives FKMS's \(\Sigma_{\mathrm{II}}^{(D)}(\mathbf v)\), including its conjugations, summed over all \(r\in\mathbb F_p\) and nonzero \(s_1,s_2\) with \(s_1/s_2\notin D\). The Fourier phase depends only on \(\mathbf v\) and has modulus one.

Proposition 9.2(2) supplies the required stratification for this very sum. Proposition 7.4(2), equation (7.10), then gives \(Z\ll p^{9/2+2/\ell}\) at \(V=p^{3/(2\ell)}\). Substitution into the denominator \(M^2N^2V^{2\ell-1}\) of Proposition 7.1(2) gives the exponent \(3/4+7/(4\ell)\) in R213 (4). Neither complete-sum proposition carries an interval center.

**Specialization to the signed block.** The ordinary Legendre middle extension has rank two, geometric \(\mathrm{SL}_2\) in its standard representation, and three tame singularities. The unramified \(p^{-1/2}\) normalization with coefficient prime 2 gives smooth weight zero, integral stalk weights at most zero and bounded complexity, as required by FKMS Definition 1.2. The smooth trace is \(-\tau/\sqrt p\). At \(1\), the raw cubic sum is \(-1\), so prescribing a zero diagonal changes the unnormalized rectangular norm by at most one. The Legendre-family facts are stated in the opening of Katz, chapter 15. :codex-file-citation{path="/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r213-independent-altnscrq/sources/references/mellin331.pdf" purpose="source"}

Taking \(m=d/x\) and \(n=a+t\) transports the two test vectors isometrically, with zero padding, and gives \(mn=y/x\). This works for every nonzero \(d\). The shift in the argument is \(ma\), so this relabeling by itself would not justify a fixed translate of the sheaf. At \(\ell=12\), \(V=p^{1/8}\), \(H\asymp_Cp^{3/8}\), \(HL\asymp_Cp^{7/8}\), and \(10p^{1/8}\le N\le p^{9/16}\) eventually. Since \(MN\asymp_{C,c}p\), the ratio \(p^{43/48}/(MN)\) saves \(p^{-5/48}\). The twelfth root and outer square root give \(p^{-5/1152}\). Taking \(\epsilon=1/1152\) and restoring \(\sqrt p\) proves (1), uniformly even for one physical column.

## Clique occupancy, separation and spectral scope

I verified the Heath-Brown–Pierce v1 PDF, SHA-256 `096200de37855a60aa428d1f81ceb5ad2066fac46bdc17e4634b4f46bde1dc28`. Theorem 1.4 on p. 5 is unconditional for any real linear polynomial and nonprincipal character of prime modulus. At \(r=3\) its bound is \(H^{2/3}p^{1/8+\epsilon}\) for \(H<p^{5/8}\), uniformly in the starting point and with no restriction to rational frequencies. :codex-file-citation{path="/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r213-independent-altnscrq/sources/references/heath-brown-pierce-1404.1677v1.pdf" purpose="source"}

For the preimage \(S\subset[1,N]\) of actual clique columns, every ordered distinct pair satisfies \(\chi(t-s)=\chi(d)\). This includes nonsquare slopes, for which the sum is \(-|S|(|S|-1)\). The diagonal contributes zero. The difference polynomial has exactly the two tails \(h=1,\ldots,N-1\) and \(h=-1,\ldots,-(N-1)\). On replacing \(h\) by \(-h\), the second tail has the opposite frequency and factor \(\chi(-1)=1\). Both tails meet Theorem 1.4 at length \(N-1<p^{5/8}\) eventually. An integral slope represents the constant phase. Empty and singleton sets satisfy the bound directly. Fourier inversion and Parseval therefore give
\[
|S|(|S|-1)\le |S|\|\widehat w\|_\infty,\qquad
|S|\ll_{C,\epsilon}p^{11/24+\epsilon}.
\]
Hasse and \(k(k+1)\le(p-1)/2\) give \(\|T_{K,U}\|\le2\sqrt{pk|U|}\ll p^{47/48+\epsilon}\), with \(\epsilon\) relabeled. This independently proves the stronger actual-clique estimate for arbitrary test vectors.

The geometric statement (5) also holds with its full uniformity. For \(I_p=\lfloor\theta p\rfloor+[1,\lfloor\sqrt p\rfloor]\), a fixed positive rational \(b/h\ne1\) occurring as a ratio of two members would force \((h-b)\lfloor\theta p\rfloor\) within \(O_{b,h}(\sqrt p)\) of \(p\mathbb Z\). Irrationality excludes this eventually. After fixing the finite sieve prime set, all ratios \((s_1/s_2)^e\) for \(s_1\ne s_2\) and \(1\le|e|\le D_0\) are excluded simultaneously. The multiplier \(d\) cancels. Dividing each represented integer by its chosen sieve prime is injective on the divisible part, including for negative exponents once \(p\) is large. The unsieved part has the claimed periodic density bound. Taking \(p\to\infty\) before increasing the sieve parameter gives \(o(\sqrt p)\), uniformly in \(d,e\), and hence for bounded unions. The proof concerns ambient sets. The two finite prime examples test only single anchored exponent-one intervals of length 21.

For signed deletion, symmetry gives \(\|T-P_RTP_R\|\le2\|T_{K,U}\|\). The change in \(b(I-J)\) costs \(O(k)\). Interlacing and zero padding therefore transfer a residual signed gap, including the empty-block convention. The R208 identity then forces vanishing squared mass on every fixed bounded cover for a near-null sequence. For a near-top eigenvector one can also use \(\|v\|_\infty^2=O(p^{-1/2})\) together with (6).

Thus a bounded affine cover changes the residual size by \(o(\sqrt p)\). If appending it to an R212 cover achieves \(|R|\le(1/2-\kappa)\sqrt p\), the R212 cover alone eventually achieves the same criterion with margin \(\kappa/2\). The earlier improvement from R211's \(1-1/\sqrt3\) weighted coverage fraction to R212's \(1-1/\sqrt2\) signed fraction remains attributable to R212.

## Independent finite replay

I wrote and ran a new exact program with Python 3.12.11 and `python-flint`. It imports no project code. It counts collisions by fixing both denominators and counting lifts of the second numerator. At 457 it counts points on all cubic fibers by solving for the fiber parameter, cross-checks the entries against the nonsquare-row Gram matrix, and brackets the top of the column Gram matrix by integer characteristic-polynomial tests. For a real-rooted monic polynomial \(P\), all coefficients of \(P(x+X)\) are strictly positive exactly when \(x\) exceeds its largest root. This gives the strict upper endpoint and permits equality at the lower one. **All assertions passed.** Program SHA-256 `2a0c668adc16ca8364ec4ec327097c0799d822d483509529ecfbaceb07cfb7f1`. [Independent replay program](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r213-independent-altnscrq/sources/research/paley-213-audit-independent.py)

| \(p=457\), \(N=21\) | Verified physical columns | \(\|T_{K,U}\|_F^2\) | \(\lfloor10^8\|T_{K,U}\|/457\rfloor\) |
|---|---|---:|---:|
| \(a=43,d=50\) | \(1,8,58,65,408\) | 32340 | 24056796 |
| \(a=450,d=196\) | \(1,2,65,262\) | 25232 | 22679505 |

The second lift crosses 457 and its zero residue supplies no physical column. I checked all 456 anchored multipliers for each displayed set. An additional nonsquare-slope check at \(a=82,d=5\) gives physical vertices \(8,58\), preimages \(11,21\), and the negative difference-character sign.

- At \(p=257,H=5,L=41\), the 257 center energies range from **307 to 369**. The wrapping weighted case has \(E=359\) and second moment \(397468\le695024\).
- At \(p=65537\), the denominators are \(6,\ldots,11\), the integer \(v\)'s are \(5,\ldots,8\), and the reported energies **3524, 2402, 3522** are correct. The wording correction is that 344 is the length of the **chosen padded range** \([A+1-88,A+256]\). Since the smallest product shift is 30, the smallest common integer hull ends at \(A+226\), has length 314, and gives energies **3214, 2196, 3208**. Either hull suffices. The concrete old-lift quotient for denominators 7 and 11 is exactly 2.
- Independently constructing the small extension fields gave \((W,\text{centered top tick})=(216,333333)\) at 25 and \((1584,4534050)\) at 49. At \(125\), using \(z^3+z+1\) with low-degree-first base-five labels, the two specified blocks give \((3960,2012903)\) and \((3704,3184184)\). These ticks measure \(\lambda_{\max}(C_{KK})/q\), a different observable from the prime rectangular ticks.
- I also replayed the pinned R212 independent checker to completion. Its integer certificates reproduce the centered tops rounded to **0.087571281** and **0.087651830** at roots 1009 and 1019. The cofinal square obstruction comes from the inherited compression estimate \(T_{KK}=r(J-I)+O_{\rm op}(r^{3/2})\) and the second-moment law. At the numerical cutoff \(k/r\to1/\sqrt2\), these give an order-\(q\) signed rectangle, \(W/q^2\to1\), and centered top divided by \(q\) tending to \(1/(8\sqrt2)\). The full subfield reaches \(1/8\) outside that cutoff. The order-125 examples are cubic-extension normalization controls. None of these fields supplies a prime counterexample.

## Next test and remaining obligation

For the proposed quadratic image, a more discriminating first target is the **largest all-positive principal set**
\[
L_C(p)=\max\left\{|S|:\ S\subset[1,\lfloor C\sqrt p\rfloor],\
       \chi(t-s)\chi(t+s)=1\ \text{for all distinct }s,t\in S\right\}.
\]
Eventually \(2N<p\), so squaring is injective on these representatives. A nonempty physical intersection forces \(d\) square, and \(dS^2\) is itself a local clique exactly under the displayed condition. Thus \(L_C(p)\) measures actual possible occupancy. An \(o(\sqrt p)\) bound for the full kernel norm would suffice, but a large norm could come from a negative eigenvalue or a signed vector that does not exhibit any dense compatible set. To prove \(L_C(p)=o(\sqrt p)\), it suffices to force **one incompatible pair** in every fixed-positive-density set of representatives. The difference-only Fourier argument does not establish that for the product kernel.

As a finite distinction, exhaustive search at \(p=457,N=21\) gives \(L_C(457)=5\), attained by roots \(1,2,5,13,14\). The largest intersection of a square dilate of this quadratic image with the **specified ten-vertex clique** is four. Sparse occupancy uniformly through primes would rule out this particular mass-capture strategy. Dense occupancy along a sequence would justify testing the full nonsquare-row Gram minimum and eigenvector mass on those actual cliques.

The remaining signed obstruction is a cofinal large, high-energy prime clique with a real unit vector satisfying \(\|M_{:,K}v\|_2^2=o(p)\), equivalently signed top divided by \(p\) tending to \(1/8\) along that sequence. R213 neither constructs nor excludes such a sequence in general. The unrestricted PSD completion saving and ETH Problem 26, the ordinary prime Lovász theta limit \(\vartheta(\overline H)/\sqrt n\to1\), remain open.