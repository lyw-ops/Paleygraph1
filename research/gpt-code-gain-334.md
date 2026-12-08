# R334 GPT code-gain route proposal

Provenance: the answer below is the verbatim text output of one OpenAI Responses API call to gpt-6.2-astra (store=false, max_output_tokens 64000, hosted web search on, 600 s client timeout), made on 2026-12-08 by the Paley coordinator, Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411, through the local git-excluded script .paley-local/openai_research.py. The model could not read the repository; its prompt was the brief coordination/missions/round-334/gpt-code-gain-334.brief.md followed by the inlined files listed with their SHA-256 in coordination/round-334-inflight.json. The script appends the "Sources" list from the response's citation annotations. Below the rule the text is unedited. This is a model proposal, not human acceptance or mathematical certification; see the independent audit research/claude-independent-audit-code-gain-334.md.

---

**R335 recommendation: assign none.** I found one decidable question outside the recorded caps: can a local code gain a fixed fraction if it extends to an ambient code containing an *almost* full matching? R330 does not answer this: its Fourier equality disappears as soon as one ambient word is missing. There is a different argument, based on counting the pairs of omitted symbols, that gives a negative answer even when the number of missing words grows. It is worth recording as a diagnostic. It does not close C18, and I would not spend the last proof round on it.

### Rank 1 — restriction of an ambient code containing a near-full matching

Put \(h(q)=\max\{j\ge 0:j(j+1)\le\sqrt q\}\). A matching here means only that both coordinate projections are injective; the ambient code containing it need not be a matching.

**Question.** Do there exist \(\varepsilon>0\) and \(p_0\) such that, for every genuine prime \(p\equiv1\pmod4\) with \(p\ge p_0\), there is an independent \(C\subseteq V(P_p^{\boxtimes2})\) containing a matching of size at least \(p-h(p)\) and satisfying \(|C\cap Q^2|\ge(1/2+\varepsilon)n\), where \(Q=(\mathbb F_p^\times)^2\) and \(n=(p-1)/2\)?

**Payoff if positive.** Writing \(m=|C\cap Q^2|\), the restricted code gives \(\theta_-^2\ge m\). Vertex transitivity gives \(\theta_+\theta_-=n\), so the exact payment is
\[
 \frac{\theta_+}{\sqrt p}\le
 \sqrt{\frac{1-1/p}{1+2\varepsilon}}.
\]
Thus the limiting coefficient below **one** is in units of \(\sqrt p\); in units of \(\sqrt n\) it is \(\sqrt{2/(1+2\varepsilon)}\). This is a statement about unrestricted ordinary theta, not a matching relaxation. ([people.orie.cornell.edu](https://people.orie.cornell.edu/miketodd/orie6327/lovshannon.pdf))

**Deduction for audit: the answer is no.** In fact the maximum readout in this family is exactly \(n/2\) for all sufficiently large eligible primes. The useful step is the following exact count; it does not assume that all secants of the matching already have nonsquare slope.

1. **Count defects on the omitted symbols.** Work in either orientation of the ambient graph \(G\). Take a matching \(M\subset C\) of size \(q-d\), and let \(U,V\) be its omitted rows and columns, each of size \(d\). On the word set of \(M\), the row-edge and column-edge graphs are edge-disjoint by independence. Call an unordered pair a defect if it is a nonedge in **both** coordinates. Its two difference signs agree; every other pair has opposite signs. If \(B\) is the number of defects and \(e_G(U)\) counts induced edges, then
   \[
   \begin{aligned}
   B&=\binom{q-d}{2}-e_G(\mathbb F_q\setminus U)-e_G(\mathbb F_q\setminus V)\\
    &=\binom d2-e_G(U)-e_G(V)\ \le\ \binom d2 .
   \end{aligned}
   \]
   The second equality uses only ambient degree \((q-1)/2\) and \(q(q-1)/4\) edges. In particular, deleting one endpoint per defect leaves a set \(S\) with **only nonsquare slopes** and at most \(d(d+1)/2\) points missing from size \(q\). This is where near-fullness buys something not available from the R204 cross estimate at local density. ([par.nsf.gov](https://par.nsf.gov/servlets/purl/10178460#page=1))

2. **Complete the cleaned set, not the original code.** For \(d\le h(q)\), the deficiency of \(S\) is at most \(\sqrt q/2\). Its directions lie in a prescribed set of size \((q-1)/2<(q+1)/2\). Szőnyi’s extension theorem, in the form stated as Theorem 2.6 in *Erdős–Ko–Rado theorem in Peisert-type graphs*, extends \(S\) to \(q\) points with directions in that same set. If the deficiency is zero no extension is needed. With neither zero nor vertical slope allowed, the completion is a permutation graph \(\Gamma_f\), and \(f\) reverses the quadratic difference sign on every distinct pair. **At a prime**, the full-graph direction theorem forces \(\Gamma_f\) to be a line. There is also a genuinely prime-specific increase in range: Theorem 2.6 permits cleaned deficiency \(<(p+45)/20\) at primes. Thus the same prime argument works even for \(d=\lfloor\sqrt p/4\rfloor\) for all sufficiently large \(p\), not just for \(d\asymp p^{1/4}\). Primality enters in the rigidity and the larger extension range; it works **against** the proposed gain. ([cambridge.org](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/erdoskorado-theorem-in-peiserttype-graphs/EAB5BAF32BCDF10D92E989D0D2CB41DE))

3. **Put back every word, including words with repeated coordinates.** An outsider to \(\Gamma_f\) has the form \((x,f(z))\) with \(z\ne x\). Every \(t\) adjacent to \(x\) in \(G\) and strictly nonadjacent to \(z\) in \(G\) gives a conflict with \((t,f(t))\). There are \((q-1)/4\) such \(t\): subtract the common neighbors and, if \(x,z\) are adjacent, subtract \(z\) itself. This uses the two ordinary Paley common-neighbor counts, unchanged as parameters under reversal. Fewer than \((q-1)/4\) points of \(\Gamma_f\) are missing from \(S\) in either range above. Hence no outsider belongs to \(C\): \(C\subseteq\Gamma_f\). At a prime, R330’s line count now applies. A nonsquare-slope line with nonzero intercept has exactly \(n/2\) local words and attains the bound. No curve hypothesis was imposed to get the line. ([par.nsf.gov](https://par.nsf.gov/servlets/purl/10178460#page=1))

**Four controls.** The observable in the middle column is the maximum local readout **subject to the ambient near-full matching condition**, with \(h(q)\) as defined in the question.

| Control | Predicted family maximum, for large orders | What the unrestricted comparison says |
|---|---:|---|
| Ordinary prime | \(n/2\) | R204 already constructs \(n/2+1\) locally. Its extra word therefore cannot coexist with such an ambient matching. |
| Reversed prime | \(n/2\) | The omitted-edge identity uses the reversed graph just as written; the surviving slopes are still nonsquares. This is not an upper bound on unrestricted reversed local codes. |
| Ordinary square, \(q=r^2\) | \(n/2\) | The recorded value is indeed \(\theta_-=(r+1)/2\), so **every** ordinary local code has \(m/n\le (r+1)/(2(r-1))\to1/2\). The subfield does not give a fixed ordinary gain. |
| Reversed square | \(n/2\) | Without the ambient matching condition, \((\mathbb F_r^\times)^2\) is a code of size \((r-1)^2\), attaining the reversed theta-square cap; its size divided by \(n\) tends to **two**. It is not a near-full ambient matching. |

The square entries for the **restricted** observable do not require classifying extension-field permutations. The completion in step 2 reverses signs, so \(f(Q)=f(0)+N\), where \(N\) is the set of nonzero nonsquares. Thus \(|\Gamma_f\cap Q^2|=|Q\cap(f(0)+N)|\), which is zero for \(f(0)=0\) and \(n/2\) otherwise by the two-shift count. A nonsquare-slope affine line attains \(n/2\). This distinguishes two points easily conflated in applying the convergence rules: **ordinary square** obstructs the unrestricted static upper-side gain, whereas in **reversed square** it is the extra certificate condition that kills the large subfield witness. The square theta values are from the appended R203–R205 and R330 audits; the extension theorem is an external input. ([cambridge.org](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/erdoskorado-theorem-in-peiserttype-graphs/EAB5BAF32BCDF10D92E989D0D2CB41DE))

**Controls-first finite check.** I ran no solver. One worker can first recover exact unrestricted ordinary maxima \(4\) at \(p=5\) and \(9\) at \(p=13\). For the second value, the appended R203 audit gives \(\alpha(H)=3,\omega(H)=2\): the Cartesian square gives \(9\), and clique averaging gives \(6\cdot3/2=9\). This is **not** the degree-two optimum \(8\) or the matching optimum \(6\). At \(q=25,49\), use unrestricted ordinary maxima \(9,16\) and reversed maxima \(16,36\) as orientation checks. Then test the new condition separately: use binary word variables for \(C\), matching variables bounded by those word variables, row and column capacities on the **matching variables only**, and objective \(|C\cap Q^2|\). At \(13,17,25,49\) the predicted restricted maxima in both orientations are \(3,4,6,12\). At \(49\), \(h=2\), so the checker can also exercise the deletion of a defect rather than testing only the one-hole identity. Require a word list for a lower bound and an exact exclusion for an upper bound. What makes a one-round verdict credible is the deficiency identity and the strict thresholds in steps 2–3, not an extrapolation from those optima. ([cambridge.org](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/erdoskorado-theorem-in-peiserttype-graphs/EAB5BAF32BCDF10D92E989D0D2CB41DE))

### Dispatch filters

| Filter | Assessment |
|---|---|
| New question relative to R204 and R330 | **Yes, but narrow.** The ambient size need not be maximal, the deficiency grows, arbitrary extra words are allowed, and no algebraic support is prescribed. R330’s equality argument does not supply step 1. |
| R203–R206 caps | **Not an instance of them.** The proof does not infer a lower construction from the R203 upper bound, assume a low-degree or power graph, or use a fractional row, clique cut, or one-letter profile as an integral code. |
| R332 method barriers and R333 | **Avoided.** The argument uses actual pairs of omitted symbols and a direction-extension theorem, not a fixed-character witness, a uniform compression gap, a termwise trace estimate, a Stepanov near-clique argument with exceptions, an ambient theta optimizer, or a subgroup hypothesis. Unlike R331 route 5, no unproved direction-*multiplicity* estimate is needed: the omitted-edge identity pays for deleting every defect before the direction theorem is invoked. |
| Ordinary-prime success and discrimination from squares | **Fails as a gain.** The family readout is at baseline in all four controls. There is a real prime-specific rigidity step, but no positive prime-specific construction. |
| Generality and payment | **Fails for progress.** Success would pay the stated coefficient for unrestricted theta. Refutation excludes only codes admitting this ambient extension. No result here forces a large local code to admit one; no registered matching or fractional branch is closed. |
| Definite, useful outcome in one round | **High confidence as a diagnostic; not a proof assignment.** A worker can audit the count, extension threshold, and outsider exclusion. Even if all pass, the family loses to the existing augmented line. |

**Why no second assignment.** Removing near-full extendability leaves a local matching with about \(p/4\) words at the desired threshold. Its ambient omitted sets then have about \(3p/4\) symbols each; the bound \(B\le\binom d2\) cannot even guarantee a positive-sized cleaned set there. R204’s estimate also does not give a deletion budget that reaches the extension theorem. Allowing repeated coordinates entirely freely removes the two induced edge counts used in step 1. Finally, the R205–R206 relaxations do not offer a substitute construction: an upper certificate cannot pay the lower-code milestone, and a feasible ordinary theta row, although useful for theta, is not a word list. I found no prime-specific input bridging any of these gaps. That is a reason to **keep C18 open and paused**, not a theorem that no other decidable entry exists. ([cambridge.org](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/erdoskorado-theorem-in-peiserttype-graphs/EAB5BAF32BCDF10D92E989D0D2CB41DE))

**Source boundary.** I read the extension and direction statements at source as cited, the full-size theorem statement of Blokhuis–Ball–Brouwer–Storme–Szőnyi, and the Paley parameters in Magsino–Mixon–Parshall. I used Lovász’s theta theorems, not a new verification of their proofs. The project results and past computation values above come from the appended records, not a repository replay. The omitted-symbol identity and its application to readmitting all words are deductions proposed here for independent audit. ([cambridge.org](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/erdoskorado-theorem-in-peiserttype-graphs/EAB5BAF32BCDF10D92E989D0D2CB41DE))

Sources
-  (https://people.orie.cornell.edu/miketodd/orie6327/lovshannon.pdf)
- Linear programming bounds for cliques in Paley graphs (https://par.nsf.gov/servlets/purl/10178460#page=1)
- Erdős–Ko–Rado theorem in Peisert-type graphs | Canadian Mathematical Bulletin | Cambridge Core (https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/erdoskorado-theorem-in-peiserttype-graphs/EAB5BAF32BCDF10D92E989D0D2CB41DE)
