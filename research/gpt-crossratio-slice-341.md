# R341 line C: cross-ratio energy below Bourgain's range; claimed proof of the slice lemma (unaudited)

Worker: GPT Astra (gpt-6.2-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator through .paley-local/openai_research.py on 2026-12-10. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-341-gpt-crossratio-slice-raw-output.md. Brief: coordination/missions/round-341/gpt-crossratio-slice-341.brief.md.

---

## 1. Verdict

[P] **(A).** The slice lemma holds with \(\eta'=21/1000\) and \(\epsilon=1/2000\), using published incidence theorems and the audited Lemma P. This works for the **original** R340 value of \(\eta\), since \(\eta\le 1/100\); no reduction of \(\eta\) or new choice of Bourgain’s \(\delta\) is needed.  
[P] Using the 2026 prime-field Szemerédi–Trotter estimate as a cited preprint input, the same proof gives **\(\eta'=1/30\)** with the same \(\epsilon\). Both estimates hold for the entire tail \(h_g\ge m^{1-\eta'}\).  
[P] The mechanism is to extract large one-parameter families from the rich maps. Three such families, with two independently chosen rich maps between them, have a product distribution with bounded multiplicity outside a small exceptional event.  
[P] **The line continues under the stop rule.** Neither (4), RNC, nor (G) follows yet.

## 2. Literature findings

[C] The extraction input is Petridis–Roche-Newton–Rudnev–Warren, *An Energy Bound in the Affine Group*, IMRN **2022**, 1154–1172, arXiv:1911.03401, Theorems 2.1 and 2.3 in the arXiv numbering. The important feature of Theorem 2.3 is its **polynomial, explicit** lower bound on the number of parallel or concurrent rich lines. Merely knowing that a rich family has some affine-group structure would not give the exponents below. Rudnev–Shkredov, *On growth rate in \(\mathrm{SL}_2(\mathbb F_p)\), the affine group and sum-product type implications*, Theorem 8, gives the energy-sensitive incidence estimate underlying this approach. ([arxiv.org](https://arxiv.org/pdf/1911.03401))

[C] There is a material update to the R340 literature baseline. Lewko, *A Szemerédi-Trotter Theorem in Arbitrary Fields*, arXiv:2609.27023v3, Theorem 1, gives the \(2/3,2/3\) incidence exponents with a characteristic correction. Miao–Xie independently give the prime-field estimate, arXiv:2609.35190. Zhi, *Möbius expansion and pointwise energy transfer over arbitrary fields*, arXiv:2611.26661, Lemma 2.1, has already applied Lewko’s theorem to pinned Möbius transformations: for a finite set of size \(m\) in characteristic \(p\), the rich count is \(O(m^6/k^4)\) for \(k\ge C(1+m^2/p)\). Thus one dyadic level here costs \(O(m^6)\), **not** \(O(m^{6+\eta'})\) with the new input. That update alone still does not pass the stop rule. ([arxiv.org](https://arxiv.org/pdf/2609.27023))

[C] For comparison, Bourgain’s *A modular Szemerédi–Trotter theorem for hyperbolas*, Proposition 1, is the coset-escape theorem used in R340. Shkredov’s *Modular hyperbolas and bilinear forms of Kloosterman sums* and Rudnev–Wheeler’s *On incidence bounds with Möbius hyperbolae in positive characteristic* develop composition estimates, in particular for translates of a fixed hyperbola. Warren–Wheeler, *Incidences of Möbius transformations in \(\mathbb F_p\)*, Theorem 3 and its proof, treat general transformations by pinning. Murphy–Petridis–Roche-Newton–Rudnev–Shkredov, *New results on sum-product type growth over fields*, study collinear triple and quadruple moments; these are affine moments after pinning, not the product-distribution estimate below. I do not use the withdrawn positive-characteristic distinct-cross-ratio result of Rudnev. ([numdam.org](https://www.numdam.org/articles/10.1016/j.crma.2012.09.011/?utm_source=openai))

[N: search finding] I did not find the stated slice saving in these sources. The step beyond the rich-count estimates is the use of **three extracted pencils with two separators**; the separators need only escape point-image conditions, not arbitrary subvarieties.

## 3. Statements and full proofs

### 3.1 The dyadic claim

[P] Set \(s=1/1000\). Let \(1\le K\le m^a\), put \(k=m/K\), and let \(S\) be any family of distinct maps with \(h_g\ge k\). I claim that, for all sufficiently large primes,
\[
                         |S|<m^{2-s}K^4                                      \tag{1}
\]
in either of the following regimes:
\[
\begin{array}{c|c|c}
 & a & \text{incidence inputs}\\ \hline
\mathrm{I} &21/1000 &\text{published inputs and audit Lemma P}\\
\mathrm{II}&1/30 &\text{also Lewko's Theorem 1}.
\end{array}
\]
[P] In fact the inequalities determining these choices will be \(46a+9s<1\) and \(29a+9s<1\), respectively. The proof is by contradiction. Write \(N=|S|\) and assume \(N\ge m^{2-s}K^4\).

### 3.2 Extracting pencils from a residual family

[P] Call a set of maps a *pencil* here if it is contained in a coset of a conjugate of either the translation group \(x\mapsto x+t\) or the split scaling group \(x\mapsto ux\). In projective matrix space either full coset is the invertible part of a projective line. The line contains a rational rank-one matrix: for translations use the parameter at infinity, and for scalings use \(u=0\). Independent source and target coordinate changes preserve this description. These facts hold at squares as well.

[P] Take any residual subset \(S_0\subseteq S\) of size at least \(N/2\). Summing incidences over pins \((x,y)\in A^2\), some pin has at least
\[
                     \frac{kN}{2m^2}\ \ge\ \tfrac12 m^{1-s}K^3
\]
of its maps. Move \(x,y\) independently to infinity. These maps become distinct affine maps, each rich to level \(k-1\) on a grid \(X\times Y\) with \(|X|,|Y|\le m\). Retain exactly \(L=\lfloor m^{1-s}K^3/3\rfloor\) of them. All this is field-general.

[C] **Published extraction input.** In the prime-field case of PRNRW Theorem 2.3, let \(U\subset\mathbb F_p\), \(n=|U|\), and let \(L\) nonhorizontal, nonvertical lines each meet \(U\times U\) in at least \(\alpha n\) points. For \(n^{-1/2}\ll\alpha\le1\) and \(p\gg\max(L,\alpha^{-2}n)\), there are either \(\gg\alpha^{16}n^{-2}L^3\) parallel lines or \(\gg\alpha^8n^{-1}L^2\) concurrent lines. ([arxiv.org](https://arxiv.org/pdf/1911.03401))

[P] Apply this to \(U=X\cup Y\), with \(n\asymp m\) (the coordinate changes removed at most one point per side) and \(\alpha=(k-1)/n\asymp K^{-1}\). The two quantities required to be small compared with \(p\asymp m^2\) are \(O(mK^3)\) and \(O(mK^2)\). Both are \(o(p)\). Parallel affine maps have the same slope; concurrent affine maps send a specified finite point to a specified finite point and already fix infinity. Thus in both cases they form part of a pencil. Substitution gives a pencil of size at least
\[
               D_{\mathrm I}=c\,m^{1-3s}K^{-7}.                            \tag{2}
\]
Indeed the concurrency alternative gives the larger lower bound \(\gg m^{1-2s}K^{-2}\). **Square check:** the pinning survives, but the characteristic is \(r\asymp m\), not the field order \(r^2\); the extraction hypotheses are not available at these sizes.

[P] Here is the stronger extraction for regime II, with details because the gain changes the final window. Use the same \(L\) lines and denote their family in \({\rm Aff}(\mathbb F_p)\) by \(F\). Write
\[
 w(u)=\#\{(f_1,f_2)\in F^2:f_1^{-1}f_2=u\},\quad
 E=\sum_u w(u)^2,\quad i_X(u)=|X\cap uX|.
\]
Cauchy–Schwarz on the target \(Y\), followed by extending the resulting pair count to all targets, gives
\[
                   L^2(k-1)^2/m\ \le\ \sum_u w(u)i_X(u).                 \tag{3}
\]
[C] Lewko’s Theorem 1 over \(\mathbb F_p\), for arbitrary finite plane points \(P\) and distinct affine lines \(\mathcal L\), gives
\[
 I(P,\mathcal L)\le 3(|P||\mathcal L|)^{2/3}
                  +|P|+|\mathcal L|+|P||\mathcal L|/p .
\]
No size restriction in this form. ([arxiv.org](https://arxiv.org/pdf/2609.27023))

[P] For \(C\le t\le m\), applying this with \(P=X^2\) to all \(t\)-rich affine maps gives \(\#\{i_X\ge t\}\ll m^4/t^3\): absorb the linear-in-lines terms since \(m^2/p\le1\), and use \(m^2/t\le m^4/t^3\). Put \(t_0=(k-1)^2/(2m)\), which tends to infinity. The terms \(i_X\le t_0\) pay at most half the left side of (3). Above \(t_0\), dyadic summation gives \(\sum i_X^2\ll m^4/t_0\). Hence (3) yields
\[
                             E\gg L^4 k^6/m^7.                           \tag{4}
\]

[C] PRNRW Theorem 2.1 says that for \(L\) points in affine-map coordinates \((u,v)\), denoting \(x\mapsto ux+v\), if the largest vertical occupancy is \(V\) and the largest line occupancy is \(M\), then both quotient energies are \(O(V^{1/2}L^{5/2}+ML^2)\), provided \(VL\le p^2\) in characteristic \(p>0\). ([arxiv.org](https://arxiv.org/pdf/1911.03401))

[P] Here \(VL\le L^2=o(p^2)\). Combining with (4) gives either
\[
 V\gg L^3 k^{12}/m^{14}
 \qquad\text{or}\qquad
 M\gg L^2 k^6/m^7 .
\]
A vertical line means a parallel pencil, and \(v=bu+c\) means a concurrent pencil through \((-b,c)\). Therefore the available block size in regime II is at least
\[
                         D_{\mathrm{II}}=c\,m^{1-3s}K^{-3}.               \tag{5}
\]
The second alternative actually gives \(\gg m^{1-2s}\). **Square check:** in the line estimate used in (4), the correction is governed by the characteristic; \(m^2/r\asymp m\) can no longer be absorbed at \(t_0\).

[P] Greedily remove one such pencil block at a time until the removed set \(T\) has size at least \(N/2\). Thus \(T\) is partitioned into blocks of size \(\ge D\), where \(D\) is (2) or (5). Let \(\mu\) be the equally weighted mixture of the uniform measures on \(T\) and \(T^{-1}\). It is symmetric, consists of \(k\)-rich maps, and is a mixture of uniform measures on pencil blocks of size \(\ge D\). The inverse blocks need not be disjoint from the original ones. This last operation is field-general.

### 3.3 Separators and the product of three pencils

[P] For **any** specified \(u,v\in\mathbb P^1(\mathbb F_p)\),
\[
                       \Pr_{\mu}[g(u)=v]\ll \rho,\qquad
                       \rho:=m^{-1+s}.                                 \tag{6}
\]
Indeed the maps subject to this condition again become \((k-1)\)-rich affine lines under coordinate changes, even when \((u,v)\notin A^2\). The Stevens–de Zeeuw bound gives at most \(O(m^5/k^4)=O(mK^4)\) such maps. To verify the size hypotheses, first test at most \(m^2\) lines, padding the grid sides to \(m\). With \(\ell\ge m\) tested lines, \(m^3\le\ell^3\) and \(m\ell\le m^3\ll p^2\); the bound is \(O(m^{5/4}\ell^{3/4}+\ell)\). Testing \(m^2\) lines would contradict \(\ell\ll mK^4=o(m^2)\), so no truncation loss is possible. The case \(\ell<m\) already suffices. Now divide by \(|T|\ge N/2\); inversion interchanges \(u,v\). **Square check:** the characteristic condition on the incidence theorem fails for the truncation. The theorem used is Stevens–de Zeeuw, *An improved point-line incidence bound over arbitrary fields*, Theorem 4, in exactly the equal-side specialization of R340 audit §2.2. ([arxiv.org](https://arxiv.org/pdf/1609.06284?utm_source=openai#page=1))

[P] **Product lemma.** For five independent draws from \(\mu\), the law of \(W=g_1g_2g_3g_4g_5\) splits into two subprobability measures:
\[
              \|\nu_{\rm bad}\|_1\ll \rho+D^{-1},
              \qquad \|\nu_{\rm good}\|_\infty\le 2D^{-3}.              \tag{7}
\]
This is a field-general lemma given the pencil decomposition and (6). In particular it does not silently use prime-field group growth.

[P] **Proof.** Condition on the block choices at positions \(1,3,5\), but not on their elements. Write the first block inside \(H_1d_1\) and the last inside \(d_3H_3\), where \(H_1,H_3\) are full conjugate translation or split scaling groups. Write \(z\) for the matrix variable on the middle pencil line, and take a rational rank-one matrix \(R\) on its projective closure. With separators \(g_2,g_4\) fixed, the possible words have the form
\[
              h_1 b(z) h_3,\qquad b(z)=d_1g_2 z g_4d_3 .
\]
For \(H_1\) choose covectors \(\ell_1,\ell_2\) on its two left eigenlines, repeating the unique eigenline in the translation case. For \(H_3\) choose eigenvectors \(v_1,v_2\) under the same convention. For nonsingular \(B\), the projectively well-defined function
\[
                   J(B)=\frac{\ell_1(Bv_1)\ell_2(Bv_2)}{\det B}
\]
is invariant under \(B\mapsto h_1Bh_3\): the product of the two eigenvalues on each side is its determinant, also in the repeated-root case.

[P] Except with probability \(O(\rho)\) over the separators, all four evaluations \(\ell_i(b(R)v_j)\) are nonzero. In fact \(d_1g_2\) must avoid taking the image point of \(R\) to either covector kernel, and \(g_4d_3\) must avoid taking either eigenpoint to the kernel of \(R\). These are at most four conditions of the form (6). For good separators \(J(b(z))\) has a pole at \(z=R\), because the numerator there is nonzero and the determinant vanishes. Thus it is nonconstant. The equation \(J(b(z))=J(W)\) for a specified nonsingular output has at most two middle parameters: after clearing the denominator it is a nonzero homogeneous quadratic on a projective line.

[P] Discard also those middle parameters for which any \(\ell_i(b(z)v_j)=0\). Each is a nonidentically-zero linear equation, by its value at \(R\), so these exclusions cost at most \(4/D\). On the remainder,
\[
                         H_1\cap b(z)H_3b(z)^{-1}=\{1\}.
\]
Indeed every nonidentity element of either one-parameter group has as its projective fixed points precisely the eigenpoint set of that group; for \(H_1\) these points are the covector kernels. The two sets are disjoint by the exclusions. Consequently for each retained \(z\) and output \(W\) there is at most one outer pair \((h_1,h_3)\): two choices would give an element of that intersection. There are at most two good triples in a fibre and at least \(D^3\) equally likely triples before exclusions. Averaging the conditional bounds proves (7). \(\square\)

### 3.4 Comparing the product law with its required overlap

[P] There is a **lower** bound
\[
                             \mathbb E h_W\gg m/K^5.                     \tag{8}
\]
To see this, form the symmetric substochastic matrix \(P(x,y)=\Pr_\mu[g(x)=y]\) on \(A\). Its total mass is at least \(k=m/K\). Repeatedly delete vertices of current row sum below \(1/(4K)\); each deletion removes at most twice that row sum from the total. The remaining matrix has mass at least \(m/(2K)\) and minimum row sum at least \(1/(4K)\). Extend each remaining first edge by four more steps within this matrix. The resulting total path weight is at least \(m/(2K)(4K)^{-4}\). These paths count only trajectories staying inside \(A\), whereas \(h_W\) requires only the two endpoints in \(A\). This proves (8); the argument does not assume that **each** product of rich maps is rich. It works at squares.

[P] For the upper bound, the bad part of (7) costs \(O(m(\rho+D^{-1}))\). This is \(o(m/K^5)\) in both regimes: \(K^5\rho=o(1)\), and even the weaker (2) gives \(K^5/D\ll m^{-1+3s}K^{12}=o(1)\).

[C] In regime I use R340 audit §2.3, Lemma P: for \(m\le\sqrt p\) and \(t\ge C\sqrt m\) the superlevel count is \(O(m^7/t^5)\). In regime II use Zhi’s Lemma 2.1, stated in §2 above: it is \(O(m^6/t^4)\) for \(t\ge C(1+m^2/p)\). The latter is a preprint input only for the stronger window. Neither bound at these thresholds transfers by replacing the characteristic with the square field order. ([arxiv.org](https://arxiv.org/pdf/2611.26661))

[P] Integrate the superlevel probabilities against \(\nu_{\rm good}\), using both its total mass \(\le1\) and its point mass bound in (7). Since \(\int_0^\infty\min(1,B/t^j)\,dt\ll_j B^{1/j}\) for \(j>1\), the two upper bounds on its overlap contribution are
\[
 \begin{array}{ll}
 \mathrm I: & O\!\left(\sqrt m+(m^7/D^3)^{1/5}\right),\\[2mm]
 \mathrm {II}: & O\!\left(1+(m^6/D^3)^{1/4}\right).
 \end{array}                                                           \tag{9}
\]
The cutoff terms are \(o(m/K^5)\). The powered terms, **divided by** \(m/K^5\), are respectively
\[
             O\!\left((m^{-1+9s}K^{46})^{1/5}\right),
             \qquad
             O\!\left((m^{-1+9s}K^{29})^{1/4}\right).                  \tag{10}
\]
For regime I, \(9s+46a=0.975<1\). For regime II, \(9s+29a=0.009+29/30<1\). Thus both contradict (8). This proves (1).

[P] Finally cover \([m^{1-a},m]\) by \(O(\log m)\) intervals \([k,2k)\) starting at \(m^{1-a}\). On each, (1) times \((2k)^4\) is at most \(16m^{6-s}\). Hence for all sufficiently large \(p\),
\[
                   \sum_{h_g\ge m^{1-a}}(h_g)_4
                         \le m^{6-1/2000}.                              \tag{11}
\]
Restricting (11) to the requested slice proves the verdict. Both choices of \(a\) are strictly between \(2\eta\) and \(2/7\).

## 4. Input status, square control, and gaps

[C] The first proof uses PRNRW Theorem 2.3, Stevens–de Zeeuw Theorem 4, and audit Lemma P; no 2026 incidence preprint is needed for the stop-rule decision. The stronger proof replaces the extraction calculation by PRNRW Theorem 2.1 plus Lewko Theorem 1 and uses Zhi Lemma 2.1 in (9). Bourgain Proposition 1 is needed only to identify the old cutoff \(\eta\), not in the new argument. ([arxiv.org](https://arxiv.org/pdf/1911.03401))

[P] The distinction at squares is in **finding the large pencils, bounding the point-image probabilities, and bounding the number of rich product outputs**. The rank-one pole argument and the path lower bound do not distinguish primes from squares. This agrees with audit Proposition Q and its Judgment: a union of pieces of Baer sublines can put excess energy inside the slice itself, not just above it.

[P: exact gap] With the stronger inputs, (10) stops giving a contradiction at \(K^{29}m^{9s}\asymp m\). Even allowing \(s\) to be arbitrarily small and positive, the present estimates do not cross exponent \(1/29\). This is a limitation of the estimates in this proof, **not** a barrier theorem for all pencil arguments. There is no estimate here for the constant \(0.49\) on the remaining range.

## 5. Line plan

- [P] Continue: (11) is a power saving on the prescribed fixed-width slice, without shrinking R340’s \(\eta\).
- [P] With the explicit regime-II cutoff, the ranges still needing the budget in (4) are \(7\le h<\sqrt m\) and \(\sqrt m\le h<m^{29/30}\). More precisely every fixed cutoff exponent \(a<1/29\) close to \(1/29\) is available by choosing \(0<s<(1-29a)/9\); there is no endpoint result.
- [N: next lemma] Prove, for the same \(p,m,A\), that \(\sum_{m^{24/25}\le h_g<m^{29/30}}(h_g)_4\le m^{6-\epsilon_1}\) for some absolute \(\epsilon_1>0\).
- [P] Known comparisons there are \(O(m^{6+1/25})\) by Lemma P and \(O(m^6\log m)\) by Zhi. At the new lower endpoint the decisive factor before taking the fourth root in (10) is \(m^{29/25-1+9s}\), not \(o(1)\).
- [N: specific attack] Reduce the number of independent rich steps from five to four by proving transversality at one pencil junction without an independent separator, and improve the extracted block size or the product rich-count bound. Saving one step alone changes \(29\) to \(25\), exactly the endpoint and still insufficient for a power saving.

Sources
-  (https://arxiv.org/pdf/1911.03401)
- A Szemerédi-Trotter Theorem in Arbitrary Fields (https://arxiv.org/pdf/2609.27023)
- A modular Szemerédi–Trotter theorem for hyperbolas (https://www.numdam.org/articles/10.1016/j.crma.2012.09.011/?utm_source=openai)
- # AN IMPROVED POINT-LINE INCIDENCE BOUND OVER ARBITRARY FIELDS (https://arxiv.org/pdf/1609.06284?utm_source=openai#page=1)
- Möbius expansion and pointwise energy transfer over arbitrary fields (https://arxiv.org/pdf/2611.26661)
