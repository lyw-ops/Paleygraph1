# R340: campaign target, a fixed-constant fourth moment of Moebius overlaps (implies RNC); first step: the high-overlap range removed

Worker: GPT Astra (gpt-6.2-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator through .paley-local/openai_research.py on 2026-12-10. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-340-gpt-raw-output.md. Brief: coordination/missions/round-340/gpt-campaign-target-340.brief.md.

---

## 1. Verdict

[P] **Target:** bound the fourth factorial moment of \(|A\cap gA|\) over \(g\in{\rm PGL}_2(p)\), for arbitrary \(A\) of size \(m=\lfloor0.99\sqrt p\rfloor\). A bound of \(3.5m^6\) implies RNC, with explicit constants.  
[P] **Outcome (A) for the first step:** for some absolute \(\eta>0\), the entire contribution from \(|A\cap gA|\ge m^{1-\eta}\) is \(O(m^{11/2})\). At square order this same range can contribute \(\Omega(m^7)\).  
[P] The proof uses prime-field group expansion **after verifying escape from every proper-subgroup coset**, including point stabilizers. The cutoff \(\eta\) is not numerically evaluated.  
[P] The fixed-constant moment bound is still open. The result removes the high-overlap range, not the intermediate range. RNC is a barrier on the route to (G), not by itself a sufficient theorem for (G).

## 2. Campaign plan

- [N: target] For every \(A\subset\mathbb F_p\) of the size above, set \(h_g=|A\cap gA|\), counting on the projective line. Prove \(\sum_g(h_g)_4\le 3.5m^6\), where \((h)_j=h(h-1)\cdots(h-j+1)\).
- [P: payment] The sum counts equal cross-ratios. In a near-clique, nearly all ordered quadruples have cross-ratio in \(D_+\), of size \((p-5)/4\). Cauchy–Schwarz then forces **more** than \(3.5m^6\). Sampling down to \(m\) gives RNC with \(\epsilon_0=10^{-3}, c_0=0.01\).
- [C: scope] This implies RNC and hence M1 of R326 §0 and R327 §0. The implication in R324 Proposition D goes **from** the spectral edge **to** RNC, not conversely. No RNC-to-(G) implication is assumed.
- [P: filters] The target involves all projective transformations, not affine directions alone, contains no character or near-clique hypothesis, and counts coincidences with multiplicity. It is neither C25 nor a reformulation of a theta or strip obligation. It uses no polynomial vanishing at exceptional pairs.
- [P: square test] A \(0.99r\)-sized subset of \(\mathbb F_r\subset\mathbb F_{r^2}\) has \(\asymp r^3\) projective transformations of overlap \(\gg r\). The prime subgroup classification used below excludes precisely this subfield-group case.
- [P: first step] Remove the range \(h_g\ge m^{1-\eta}\) with a power saving. The opposite end \(h_g\le6\) costs at most \(3m^6\) by sharp triple transitivity.
- [N: next two steps] Budget two further rounds: first bound \(\sqrt m\le h_g<m^{1-\eta}\) by \(m^6/5\); only on success, bound \(7\le h_g<\sqrt m\) by \(m^6/4\). These budgets leave room for the proved tail. Neither intermediate bound has to fail on squares: the removed tail already does.
- [N: stop] Stop if the next round cannot prove its bound or a strictly smaller exponent than the trivial triple-count estimate on a fixed power-width subinterval. Stop after the second round unless the combined bound closes. A cofinal counterexample to the \(3.5\) target ends the campaign immediately.

## 3. Literature findings

[C] J. Bourgain, *A modular Szemerédi–Trotter theorem for hyperbolas*, C. R. Math. **350** (2012), 793–796, Proposition 1, is the expansion input. Its hypothesis is **not** merely that the matrices generate: every proper-subgroup coset must have intersection \(<|S|^{1-\varepsilon}\). S. Stevens and F. de Zeeuw, *An improved point-line incidence bound over arbitrary fields*, Bull. Lond. Math. Soc. **49** (2017), Theorem 4, supplies the Cartesian-product incidence bound for checking point-stabilizer cosets. The subgroup list is Dickson's theorem, e.g. Guralnick–Zieve, *Polynomials with \({\rm PSL}(2)\) monodromy*, Appendix, Theorem A.1. ([numdam.org](https://www.numdam.org/item/10.1016/j.crma.2012.09.011.pdf#page=3))

[C] Two close precedents do not give the stated target. M. Rudnev, *On distinct cross-ratios in positive characteristic*, arXiv:1508.05142, states an \(\Omega(|A|^2)\) **support-size** result for \(|A|<\sqrt p\); this is not an upper bound with constant \(3.5\) on collision energy. A. Warren and J. Wheeler, *Incidences of Möbius transformations in \(\mathbb F_p\)*, arXiv:2107.12286, Theorem 3, give a rich-transformation bound, but its displayed Cartesian rich-count corollary requires \(|A|^3|B|^2\le p^2\); for our equal sides the left side is of order \(p^{5/2}\). ([arxiv.org](https://arxiv.org/abs/1508.05142))

[C: search finding] I found the ordinary local LP in Magsino–Mixon–Parshall, *Linear programming bounds for cliques in Paley graphs*, Proposition 2, and the conjectured asymptotic in the Randomstrasse entry, Conjecture 26. I found no proof of (G) or of the fixed-constant cross-ratio moment estimate above. The results located on support size and rich incidences are insufficient for that estimate. ([arxiv.org](https://arxiv.org/abs/1907.05971?utm_source=openai))

## 4. Statements and proofs

### 4.1 Why this fourth moment pays

[P] Write \(G={\rm PGL}_2(p)\). For an ordered quadruple of distinct elements of \(A\), use the cross-ratio
\[
 z=\frac{(a-c)(b-d)}{(a-d)(b-c)}.
\]
Let \(R(z)\) count the quadruples with value \(z\). Then
\[
 \sum_{g\in G}(h_g)_4=\sum_z R(z)^2,\qquad
 \sum_{g\in G}(h_g)_3=(m)_3^2.                                      \tag{1}
\]
Indeed a triple of distinct projective points has a unique fractional linear map to \((\infty,0,1)\): map the first two to \(\infty,0\) and choose the unique scale sending the third to 1. Thus two ordered triples specify exactly one transformation. It matches the fourth points exactly when their cross-ratios agree, since the cross-ratio as a function of the fourth point is an invertible fractional linear map. Counting ordered pairs gives both identities. This step holds at squares.

[P] Suppose the fraction of bad pairs among distinct ordered pairs of \(A\) is at most \(0.002\). By a union bound at least \(0.988(m)_4\) quadruples have all six differences square. For these quadruples both \(z\) and \(1-z\) are squares: for the latter use the remaining difference product in the numerator, with \(-1\) square. Hence
\[
 \sum_g(h_g)_4\ \ge\ \frac{(0.988)^2(m)_4^2}{|D_+|}
   =\bigl(4(0.988)^2(0.99)^2+o(1)\bigr)m^6>3.5m^6.               \tag{2}
\]
The degree count \(|D_+|=(p-5)/4\) is the one in `research/fourier.md`, “Feasible parameters and objective.” This lower bound, too, holds at squares; it is the proposed **upper** bound that must fail there.

[P] If a set of size \(M\ge m\) has at most \(10^{-3}M^2\) ordered bad pairs, its fraction among distinct pairs is at most \(0.002\) for \(M\ge2\). A uniform \(m\)-subset has that same expected fraction, so some \(m\)-subset satisfies (2). The campaign target would therefore force \(M<m\), proving the claimed RNC. No inference about PSD matrices is involved in this implication.

### 4.2 The high-overlap theorem

[P] **Theorem.** There is an absolute \(0<\eta\le 1/100\) such that, uniformly for all sufficiently large primes and all \(A\subset\mathbb F_p\) of size \(m=\lfloor0.99\sqrt p\rfloor\),
\[
 \#\{g\in{\rm PGL}_2(p):h_g\ge m^{1-\eta}\}
      = O(m^{3/2}).                                                   \tag{3}
\]
In particular their fourth factorial moment is \(O(m^{11/2})\). The theorem does not require a sign pattern on \(A\).

[P] **Proof.** Let \(\delta>0\) be the saving of Bourgain's Proposition 1 with \(\varepsilon=1/10\) and logarithmic parameter \(r=2\). Take \(\eta=\min(1/100,\delta/2)\), and write \(k=m^{1-\eta}\). Suppose one determinant square class has at least \(N=\lceil m^{3/2}\rceil\) transformations with \(h_g\ge k\). Retain exactly \(N\). On the left multiply all of them by the same dilation \(d\), chosen to put them in \({\rm PSL}_2(p)\); use the identity for the square class. The resulting transformations send at least \(k\) points of \(A\) into \(B=dA\) apiece. Lift one matrix per transformation to \(S\subset{\rm SL}_2(p)\). Thus \(|S|=N\). We check the coset hypothesis before invoking expansion. ([numdam.org](https://www.numdam.org/item/10.1016/j.crma.2012.09.011.pdf#page=3))

[P] **Cosets fixing a point image.** In any one such coset, all transformations send a specified projective point \(u\) to a specified \(v\). Change source and target coordinates independently to send \(u,v\) to infinity. The transformed graphs are distinct affine lines, each with at least \(k-1\) incidences on a Cartesian product of two finite sets of size at most \(m\); at most the common point at infinity was lost. Pad each side to \(m\). If there are \(L\) lines, the case \(L<m\) is harmless. Otherwise \(m^3\le L^3\) and \(mL\le mN\ll p^2\), so Stevens–de Zeeuw Theorem 4 gives
\[
 (k-1)L\ll m^{5/4}L^{3/4}+L,\qquad
 L\ll m^5/k^4=m^{1+4\eta}.
\]
In particular \(L<N^{9/10}\) for large \(p\). Padding does not require the two coordinate changes to agree. ([arxiv.org](https://arxiv.org/pdf/1609.06284?utm_source=openai#page=3))

[P] **Torus normalizers and exceptional groups.** A split torus normalizer permutes two rational points, so its coset is covered by two of the point-image conditions just bounded. In a nonsplit torus every nonidentity projective element fixes no rational point: its two eigenlines are the conjugate nonrational pair. For a coset of this torus, at most one map takes any given \(x\in A\) to any given \(y\in B\), since the quotient of two such maps would fix \(x\). Consequently the number of \(k\)-rich elements in a normalizer coset is at most \(2m^2/k\), again \(<N^{9/10}\) eventually. A coset of an exceptional group has at most 60 projective elements. These exhaust the possible proper projective subgroup types at large primes by Dickson. ([annals.math.princeton.edu](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p11-p.pdf?utm_source=openai#page=41))

[P] **The central lift.** No proper subgroup of \({\rm SL}_2(p)\) projects onto all of \({\rm PSL}_2(p)\) for odd \(p\ge5\). Such a subgroup would either contain the kernel and be the full group, or project isomorphically. The latter is impossible: the projective class of \(\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) has order two, while both lifts square to \(-I\). Thus the projective counts, with just one lift per map in \(S\), verify the strict bound \(|S\cap gH|<N^{9/10}\) for every proper subgroup \(H\).

[P] Apply Bourgain with the *single* finite set \(U=A\cup B\). It has size between \(m\) and \(2m\), so \(|U|<p^{9/10}\) and \(\log |U|<2\log N\) eventually. Every retained map contributes at least \(k\) incidences on \(U\times U\), whereas the proposition bounds the total by \(|U|^{1-\delta}N\). This contradicts \(k=m^{1-\eta}\) for large \(m\). Each determinant class therefore has fewer than \(N\) rich transformations. Multiplying by the pointwise bound \((h_g)_4\le m^4\) proves the moment assertion. ([numdam.org](https://www.numdam.org/item/10.1016/j.crma.2012.09.011.pdf#page=3))

[P] **Square failure, quantitatively.** Take any \(A\subset\mathbb F_r\) of size \(m=\lfloor0.99r\rfloor\) in \(\mathbb F_{r^2}\). Each of the \(r(r^2-1)\) elements of \({\rm PGL}_2(r)\) permutes the subline of \(r+1\) points, so
\[
                   h_g\ge 2m-(r+1).
\]
For growing \(r\) this exceeds \(m^{1-\eta}\). Thus the count in (3) can have order at least \(m^3\), and the tail moment order at least \(m^7\). The subfield transformations even have square determinant in the larger field. They occupy precisely the type of proper subgroup missing from the prime escape check; it would be wrong to apply the prime expansion proof to them.

### 4.3 The part of the moment that is free

[P] For \(h\le6\), \((h)_4\le3(h)_3\). By (1) the entire contribution of these transformations is at most \(3(m)_3^2\), without a field restriction. Combining this with (3) leaves the following precise sufficient estimate:
\[
          \sum_{7\le h_g<m^{1-\eta}} (h_g)_4
                    \ \le\ 0.49m^6.                                 \tag{4}
\]
There is no hidden uniformity requirement in subtracting the high range: \(\eta\) is fixed before \(p\) grows. The field-general low-range bound does not decide (4).

## 5. Cited inputs and exact gaps

- [C] Bourgain Proposition 1, Stevens–de Zeeuw Theorem 4, and Dickson's classification are black boxes; the parameter checks, subgroup-coset counts and application to the factorial moment are proved above. ([numdam.org](https://www.numdam.org/item/10.1016/j.crma.2012.09.011.pdf#page=3))
- [P: arithmetic gap] Triple transitivity alone gives at best \(m^{1-\eta}(m)_3^2\) for the left side of (4). Also, Bourgain gives a saving relative to \(m|S|\), **not** relative to \(k|S|\) for arbitrary intermediate richness \(k\). Reapplying the last line of the proof at \(k=\sqrt m\) is unjustified.
- [C: theta gap] `research/claude-dispersion-proof-route-324.md`, §§2.2 and 2.5, gives RNC as a consequence of the proposed spectral estimate and distinguishes structured from diffuse laws. Thus even completion of this campaign would pay the **RNC barrier**, not C16, all of C24, or (G). This distinction matters to the choice of a stop rule.

## 6. Open lemma for the next round

[N: proposed lemma] **Intermediate projective overlaps.** With \(p,m,A,\eta\) exactly as in (3), prove, or give a cofinal counterexample to,
\[
 \boxed{\displaystyle
       \sum_{\sqrt m\le |A\cap gA|<m^{1-\eta}}
                   (|A\cap gA|)_4\ \le\ \tfrac15 m^6
       \qquad(g\in{\rm PGL}_2(p)).}
\]
[P] A direct integer test at \(p=1009\) uses \(m=31\). One need not enumerate \({\rm PGL}_2(1009)\): enumerate ordered pairs of distinct-entry triples in \(A\), construct their unique matching transformation, and histogram its key up to scalar. A key occurring \(t\) times has \(t=(h_g)_3\), which recovers \(h_g\) exactly. For a finite diagnostic independent of the unspecified numerical Bourgain exponent, report **all** bins \(h=6,\dots,31\), with contribution \(\#\{g:h_g=h\}(h)_4/31^6\). This is a test prescription, not a claimed numerical result or evidence for the \(1/5\) constant.

Sources
- A modular Szemerédi–Trotter theorem for hyperbolas (https://www.numdam.org/item/10.1016/j.crma.2012.09.011.pdf#page=3)
- On distinct cross-ratios in positive characteristic (https://arxiv.org/abs/1508.05142)
- Linear programming bounds for cliques in Paley graphs (https://arxiv.org/abs/1907.05971?utm_source=openai)
- AN IMPROVED POINT-LINE INCIDENCE BOUND (https://arxiv.org/pdf/1609.06284?utm_source=openai#page=3)
- Polynomials with PSL(2) monodromy (https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p11-p.pdf?utm_source=openai#page=41)
