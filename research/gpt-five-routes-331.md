# R331 GPT five-route proposal

Provenance: the answer below is the verbatim text output of one OpenAI Responses API call to gpt-6.2-astra (store=false, max_output_tokens 64000, hosted web search on, 600 s client timeout), made on 2026-12-08 by the Paley coordinator, Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411, through the local git-excluded script .paley-local/openai_research.py. The model could not read the repository; its prompt was the brief coordination/missions/round-331/gpt-five-routes-331.brief.md followed by the inlined files, including the full research ledger, listed with their SHA-256 in coordination/round-331-inflight.json. The script appends the "Sources" list from the response's citation annotations. Below the rule the text is unedited. This is a model proposal, not human acceptance or mathematical certification; see the independent audit research/claude-independent-audit-five-routes-331.md.

---

**R331 recommendation: keep the proof pause.** Of the five routes below, the first has a positive prime-specific estimate that I would send to audit. It says that a near-clique at the critical size must be dispersed in **every additive progression of length \(p^{2/3}\)**, even if it has no small-doubling structure. The estimate does not exclude a dispersed near-clique. The fifth route would close M1 without a structural assumption, but the outside theorem I found controls the number of directions, not their multiplicities. I would not assign that missing theorem as a one-round problem.

I use \(H_q=P_q[Q]\), with \(Q\) the nonzero squares, \(n=(q-1)/2\), \(\theta_-=\vartheta(H_q)\), and \(\theta_+=\vartheta(\overline H_q)\). Reversal keeps \(Q\) fixed and interchanges the two graphs. For the static routes the obstructing theta control is the **ordinary square**: the ledger gives \(\theta_+=r-1,\ \theta_-=(r+1)/2\) at \(q=r^2\). It is not the reversed-square obstruction for R287. In particular, a lower certificate \(\theta_-\ge(1/2+c)\sqrt p\) would give the unrestricted milestone by \(\theta_+\theta_-=n\). I use these project results as supplied. The arguments and predictions below are my deductions, not audited results; I ran no finite computations.

### 1. Short-frequency character sums exclude concentration in long additive progressions

**Route.** Write \(T_p(x,y)=\chi_p(x-y)/\sqrt p\) on the **additive** field. I expect its compression to any additive progression of length \(p^{2/3}\) to have norm \(o(1)\), not merely norm below one. This gives a necessary condition on *every* candidate for RNC, including sets in the intermediate-energy window. Nearest are R324–R326 and the early progression-gap and progression-box entries. The early progressions are in the **multiplicative character index** and concern a Jacobi compression. Here the multiplier on the dual side is the ordinary Legendre symbol; a prime-modulus Burgess estimate applies directly. R326 treats small additive doubling of the set itself. A sparse subset of a progression of length \(p^{2/3}\) at cardinality \(\asymp p^{1/2}\) need not have bounded doubling. The short-sum input I checked is Heath-Brown–Pierce, (1.2). ([arxiv.org](https://arxiv.org/pdf/1404.1677#page=1))

**First question.** Do there exist \(\delta>0,C<\infty,p_0\) such that for every prime \(p\equiv1\pmod4\), \(p\ge p_0\), every \(a\in\mathbb F_p,\ d\in\mathbb F_p^\times\), and every \(1\le L\le p^{2/3}\), the progression \(I=\{a+jd:0\le j<L\}\) satisfies \(\|1_I T_p1_I\|_{2\to2}\le Cp^{-\delta}\)?

**Why I predict yes.** Affine changes reduce the question, up to sign, to \(I=[0,L)\). For a unit vector supported there let \(F(k)=|\widehat f(k)|^2\), with unitary additive transform. Then \(\sum F=1\), and
\[
 \sum_k |F(k+1)-F(k)|
 \le 2\|\widehat f(\cdot+1)-\widehat f\|_2
 \le 4\pi L/p.
\]
The quadratic form is \(\sum_k\chi_p(k)F(k)\). Partition the frequency circle into intervals of lengths between \(h\) and \(2h\), \(h=\lfloor p^{3/10}\rfloor\). Replacing \(F\) by its block averages costs \(O(hL/p)\). The remaining absolute value is at most the largest absolute **block mean** of \(\chi_p\), since the block masses sum to one. Burgess with, for example, its integer parameter \(8\) gives a power saving at \(h=p^{3/10}\); \(hL/p\) also saves a power. This avoids an unjustified pointwise smoothness assumption on \(\widehat f\). ([arxiv.org](https://arxiv.org/pdf/1404.1677#page=1))

**Payment and controls.** Let \(A\subset\mathbb F_p\) be arbitrary, let \(B\) count its ordered distinct pairs of the wrong sign, and put \(t=|A\cap I|\). Testing the estimate on \(1_{A\cap I}\) gives
\[
 t(t-1)-2B\ \le\ Cp^{1/2-\delta}t.
\]
Thus a near-clique with \(|A|\asymp\sqrt p\) and \(B=o(p)\) has \(o(\sqrt p)\) points in **every** such progression. For M1 one can take \(B\le |A|\). The conclusion does not require that \(A\) lie in a progression. It pays a restricted part of the RNC analysis, not RNC, \(U(c)\), or a fraction of (7). Refutation would invalidate this additive localization argument.

| Ordinary prime | Reversed prime | Ordinary square | Reversed square |
|---|---|---|---|
| Norm tends to zero. | Same norm. | Fails: take an additive line \(\mathbb F_r\), generated in \(r\le q^{2/3}\) steps. Its compression has eigenvalue \((r-1)/r\). | Same obstruction in norm; for a **positive** Rayleigh obstruction in the reversed sign, dilate the line by a nonsquare. |

**One-round check.** First construct the actual additive matrices at \(p=101,401,1009\) and \(q=11^2,19^2\). Check the line eigenvalue exactly, the affine reduction, and on primes the quadratic-form normalization and the block-average error, before interpreting a norm plot. Small primes need not show appreciable power decay. What decides the question is checking the variation inequality, the block partition and the exponents in (1.2), not fitting norms. **This is the first item I would audit.**

### 2. Restrict the whole optimal face of the ambient theta SDP, not a maximum code

**Route.** Optimize the **local** readout of an **ambient optimal PSD matrix**:
\[
 L(X)=\frac{\langle J,X_{Q,Q}\rangle}{\operatorname{tr} X_{Q,Q}},
 \qquad X\succeq0,\quad \operatorname{tr}X=1,\quad X_{xy}=0\ (x\sim y),
 \quad \langle J,X\rangle=\sqrt p .
\]
Only positive denominators are admitted. This is not R330's independent set in a strong square: it allows arbitrary rank and signed matrix entries, and has no two-letter words. The nearest other records are R198/R200's Hoffman benchmark and R325's prime Fourier minors. The new use of the minor theorem is to determine the **entire unaveraged ambient face**, before taking the principal block. Averaging in the full ambient automorphism group first would beg the question. The prime uncertainty theorem needed here is the exact support theorem, not the open quantitative minor bound. ([arxiv.org](https://arxiv.org/abs/math/0308286?utm_source=openai))

**First question.** Do there exist \(c>0,p_0\) such that for every prime \(p\equiv1\pmod4,\ p\ge p_0\), the ordinary ambient theta primal has an optimizer \(X\) with \(\operatorname{tr}X_{Q,Q}>0\) and \(L(X)\ge(1/2+c)\sqrt p\)?

**Why I predict no.** Put \(K=I+2A/(1+\sqrt p)\), where \(A\) is ambient adjacency. The R330 eigenvalue calculation gives the dual slack \(\sqrt p K-J\succeq0\). Equality forces every column of \(X\) to have Fourier support in a fixed set of size \((p+1)/2\): zero and one nontrivial additive class. The column at \(y\) also has physical support in \(\{y\}\cup\{x:x\not\sim y,\ x\ne y\}\), of the same size. The space satisfying these two containments has dimension **at most one**: two independent columns on the same prescribed supports would yield a nonzero linear combination vanishing at one more physical site, contradicting the prime support sum \(p+1\). The explicit ambient optimizer
\[
 X_0=p^{-1}\bigl(I+2A_{\rm nonedge}/(1+\sqrt p)\bigr)
\]
supplies a nonzero column on each support. Symmetry across nonedges, connectedness of the ambient nonedge graph, and trace one force all column multipliers to be one. This is a deduction for audit, not a claim of priority for uniqueness. ([arxiv.org](https://arxiv.org/abs/math/0308286?utm_source=openai))

| Ordinary prime | Reversed prime | Ordinary square | Reversed square |
|---|---|---|---|
| \(L=(\sqrt p+1)/2\). | \(L=(\sqrt p+1)/2-2/(\sqrt p+1)\): there is one fewer permitted neighbor in the local block. | Maximum \((r+1)/2\): the canonical row attains the local theta ceiling. | Maximum \(r-1\): the normalized outer product of the ambient independent-set indicator \(1_{\mathbb F_r}\) is ambient optimal, and its block attains the reversed local ceiling. |

**Payment and one-round check.** A positive answer would give the milestone for unrestricted local theta by principal restriction. The expected refutation says that *even choosing the ambient optimizer after seeing \(Q\)* gives no prime improvement on Hoffman. It does not address sacrificing some ambient objective, or starting locally. First form the exact column constraint matrices at \(5,13,17\) and check their nullities without enforcing circulant symmetry. At \(9,25\) compare the canonical matrix and the subfield rank-one witness, with trace renormalized **after** restriction. One worker can then decide the eventual statement by the one-column argument. This is a more general ambient witness than an integral construction, but its refutation closes no registered branch.

### 3. Map the local graph into a smaller Paley graph by reduction of integer representatives

**Route.** A homomorphism \(H_p\to P_s\) gives \(\theta_+\le\vartheta(\overline{P_s})=\sqrt s\). Instead of looking for a large code, try to compress the alphabet: send the least integer representative of \(x\in Q\) to \(ux+v\bmod s\) for a second prime \(s\) comparable to \(p/2\). The nearest records are R203–R206 and R330, but their maps arrange **nonconflicting pairs inside a product over one field**. This map must preserve every ordinary edge and its destination is a smaller field. Neither the same-field secant theorem nor the R204 low-degree curve bound compares the two Legendre symbols. The new input is short-sum cancellation for a primitive character of conductor **\(ps\)**. ([dspacemainprd01.lib.uwaterloo.ca](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/bdce965a-03ff-412b-a7df-8311f630ff71/content#page=137))

**First question.** Is there \(p_0\) such that for every prime \(p\equiv1\pmod4,\ p\ge p_0\), there exist a prime \(s\equiv1\pmod4\) in \([p/3,2p/3]\), a nonzero \(u\in\mathbb F_s\), and \(v\in\mathbb F_s\) for which \(x\mapsto u[x]_p+v\bmod s\), with \(0\le[x]_p<p\), is a homomorphism \(H_p\to P_s\)?

**Why I predict no.** Every \(1\le d\le p/16\) occurs as a **nonwrapping** difference of two vertices of \(Q\): the complete intersection count is \(p/4+O(1)\), and at most \(d\) pairs wrap. Thus all \(d\) in this range of the chosen source sign would have to have the same destination sign. Expand each of the four joint sign counts on the interval using \(1,\chi_p,\chi_s,\chi_p\chi_s\). Each count is \(p/64+o(p)\), uniformly for the indicated \(s\). For the last sum use the cubefree Burgess bound at length comparable to \(p\) and modulus comparable to \(p^2\); its \(r=2\) exponent already suffices. The proof uses prime integer representatives and two distinct primitive factors, not a field-general comparison of graph densities. ([campus.lakeforest.edu](https://campus.lakeforest.edu/trevino/Explicit_Burgess_for_composite_moduli.pdf#page=1))

| Ordinary prime | Reversed prime | Ordinary square | Reversed square |
|---|---|---|---|
| Both destination signs occur among source edges; fails. | Same, using the opposite source sign. | Fails even for arbitrary maps into these targets once \(r-1>\sqrt{2q/3}\), by the clique. | Predict failure for the digit-map control below, **not** from a theta obstruction. |

For a reproducible square control use \(x=a+b\omega\mapsto a+rb\), \(0\le a,b<r\), with \(\omega\) a nonsquare outside \(\mathbb F_r\). In the reversed graph, steps \(h\omega,\ 1\le h\le r/16\), are edges whenever both endpoints are in \(Q\). The complete intersection has \(q/4+O(1)\) points, and at most \(hr\) cross the upper digit boundary. The image differences therefore include \(rh\) for every such \(h\). Burgess at modulus \(s\asymp r^2\) gives both signs among these differences. This specifies what replaces the prime map on a noncyclic additive field. ([arxiv.org](https://arxiv.org/pdf/1404.1677#page=1))

**Payment and one-round check.** Success would give the concrete coefficient \(\sqrt{2/3}\); failure rules out only affine postprocessing of this integer encoding. First enumerate image differences at \(101,401\) and \(11^2,19^2\) for both orientations and all eligible target primes. Save a colliding edge or a wrong-sign edge for each failed map; \(v\) is immaterial and only the sign of \(u\) matters. The analytic sign-count argument, not this enumeration, decides the eventual quantifier. I would record the negative rather than fund a search over arbitrary graph homomorphisms.

### 4. A noncommuting certificate: stabilizer projective packings

**Route.** Assign projectors \(E_x\) in a common \(D\)-dimensional space to the vertices of \(H_p\), with \(E_xE_y=0\) on edges. Their packing value \(w=\sum_x\operatorname{rank}(E_x)/D\) satisfies \(w\le\theta_-\): the matrix \((\operatorname{tr}E_xE_y)_{xy}\) is a feasible theta Gram matrix after trace normalization, and \(\operatorname{tr}(\sum E_x)^2\ge (\sum\operatorname{tr}E_x)^2/D\), where the left side denotes the trace of the squared sum. Unlike R203–R206, there are no product words; unlike R195's clique-decomposable cone, the projectors are not assumed to commute. A tractable first family is all odd-prime stabilizer-code projectors, with different stabilizer groups allowed at different vertices. Roberson gives the packing definition, and Gross gives a phase-space formula that tests whether this family is actually larger than the classical one for this purpose. ([dspacemainprd01.lib.uwaterloo.ca](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/bdce965a-03ff-412b-a7df-8311f630ff71/content#page=137))

**First question.** Do there exist \(c>0,p_0\) such that for every prime \(p\equiv1\pmod4,\ p\ge p_0\), there are an odd prime \(\ell\), \(k\ge1\), and zero or stabilizer-code projectors \(E_x\) on \((\mathbb C^\ell)^{\otimes k}\), orthogonal on every edge of \(H_p\), with \(w\ge(1/2+c)\sqrt p\) and \(w>\alpha(H_p)\)?

The strict advantage clause matters: without it the first question could reduce to the existence of a large ordinary independent set. **I predict exact collapse of the advantage.** In Gross's normalization the Wigner function of a rank-one stabilizer projector is \(D^{-1}\) times an affine-flat indicator. Refine a stabilizer code into joint eigenlines of one maximal commuting group. Their parallel flats are disjoint, so the same indicator formula holds on their union. Hilbert–Schmidt orthogonality on an edge implies disjoint supports. Consequently, at a uniform phase-space point the vertices whose supports contain it form an independent set, and its expected size is exactly \(w\). Conversely, identity/zero projectors realize any ordinary independent set. This argument uses the indicator formula, **not** a claim that every mixed Wigner-positive state is a mixture of stabilizers. ([arxiv.org](https://arxiv.org/pdf/quant-ph/0602001#page=1))

| Ordinary prime | Reversed prime | Ordinary square | Reversed square |
|---|---|---|---|
| Advantage zero. | Advantage zero. | Advantage zero; raw \(w\le(r+1)/2\). | Advantage zero although raw \(w=r-1\) is attainable. |

**Payment and one-round check.** Success would give the milestone and a genuinely nonclassical mechanism. The negative retires the odd-stabilizer implementation, **not** general projective packing, signed Wigner representations, or the possibility that a classical independent set pays. First use \(p=13,17,\ q=9,25\) in both signs, with one and two qutrits: verify the trace/intersection formula exactly, round each packing to its phase-space independent sets, and compare with the exact graph independence number. The dimension-independent argument is what makes one round sufficient. **Prime-specific filter fails:** \(\ell\) being prime is not \(p\) being prime. A useful successor would need Paley-prime arithmetic in constructing edge-orthogonal projectors outside the classical rounding argument. I found no such input.

### 5. Count repeated nonsquare directions of a Cartesian grid to attack M1

**Route.** For \(A\subset\mathbb F_p\) and nonzero \(u\), let
\[
 C_A(u)=\#\{(a,b,c,d)\in A^4:a\ne b,\ c\ne d,\ a-b=u(c-d)\}.
\]
This counts ordered non-axis secants of slope \(u\) in \(A\times A\). Di Benedetto–Solymosi–White prove that a grid of size less than \(p\) determines at least \(|A|^2-|A|+2\) directions. In particular, a nearly full grid cannot miss most nonsquare directions. The new test is whether those directions must occur **many times after capping each multiplicity**. Nearest are R326–R327, which work with exceptional jets at the points of \(A\); R21–R25, which count slopes of restricted subgroup cells; and R330, which uses a direction count for a full permutation graph. This proposal uses no matching involution, no subgroup, and no permutation polynomial. The cap also prevents a proof or a counterexample based only on the total number of bad pairs. ([real.mtak.hu](https://real.mtak.hu/157273/1/2001.06994.pdf#page=1))

**First question.** Is there \(p_0\) such that for every prime \(p\equiv1\pmod4,\ p\ge p_0\), and every \(A\subset\mathbb F_p\) of size \(m=\lfloor0.99\sqrt p\rfloor\), one has \(\sum_{\chi_p(u)=-1}\min\{C_A(u),10m\}>2m^3\)?

**Exact payment.** If \(B\) of the \(m(m-1)\) ordered differences have the minority sign, then
\[
 \sum_{\chi_p(u)=-1} C_A(u)=2B\bigl(m(m-1)-B\bigr).
\]
A bad graph of maximum degree one has \(B\le m\). The proposed inequality would exclude it, and any larger example can be trimmed to size \(m\) without increasing maximum degree. Thus success closes M1 **including partial matchings**, not just the subgroup or perfect-matching case. It would not prove RNC or give the reverse implication RNC \(\Rightarrow U(c)\). A refutation needs a cofinal family of grids with small **capped** sum; it need not produce a near-clique, since many collisions of the opposite signs could be concentrated in a few directions.

| Ordinary prime | Reversed prime | Ordinary square | Reversed square |
|---|---|---|---|
| Heuristic pass; I have no uniform lower bound at this scale. | Identical statistic: reversing both coordinate signs does not change their ratio. | Exact failure for any \(m\)-subset of \(\mathbb F_r\): no nonsquare slopes. | Exact failure also for a nonsquare dilate of that set; all ratios remain in \(\mathbb F_r^\times\). |

**Control and stop rule.** First compute \(C_A\) from an integer difference histogram for random sets, intervals, subgroup samples, and sets found by minimizing the capped objective at \(p=101,401,1009\); check the uncapped identity exactly and run both subfield-line controls. The named prime-specific step would be a **multiplicity estimate for repeated roots** of the prime-grid Rédei polynomial \(\prod_{a,b\in A}(X-a+ub)\). A fiber root of multiplicity \(j\) contributes \(j(j-1)\) to \(C_A(u)\). The published direction bound distinguishes zero from nonzero contribution and hence gives only order \(p\) by this use, against order \(p^{3/2}\) needed. I did **not** find the needed amplification. One worker can decisively check the reduction and reject the published theorem as a sufficient input, but cannot reasonably be expected to decide the quantified question in one round. This is the candidate with the best *positive payoff*, not the best assignment. ([real.mtak.hu](https://real.mtak.hu/157273/1/2001.06994.pdf#page=1))

### Convergence filters and ranking

Here “payment” means an actual registered payment or closure, not merely that the proposed implication goes in the right direction. “New” is relative to the supplied ledger, not a literature priority claim.

| Route | One quantified sentence | Four controls and prime-specific step | No hidden structure | Payment / refutation | Not a restatement | Definite in one round |
|---|---|---|---|---|---|---|
| **1. Additive progression compression** | Yes | Yes: prime Burgess block means; square line fails | Explicitly restricted compression; necessary condition on arbitrary \(A\) | **Partial only**: excludes concentration, not dispersed RNC | Yes: different group and scale from the progression gaps | **Yes**, likely positive |
| **2. Ambient optimal PSD face** | Yes | Yes, but prime rigidity works **against** the gain | Restriction on the certificate only | Yes if positive; predicted negative closes no live branch | Yes as a face calculation; closely related ambient strategy to R330 | **Yes**, likely negative |
| **3. Smaller-field homomorphism** | Yes | Yes, but the prime product character **refutes** the map | Encoding restricted explicitly | Yes if positive; refutes this encoding only | Yes: a two-modulus edge-preserving map | **Yes**, likely negative |
| **4. Stabilizer packing** | Yes | **Fails**: all-four collapse; no graph-prime step | Projector family restricted explicitly | Yes if positive; refutes nonclassical advantage in this family | Yes: phase-space rounding rather than a product code | **Yes**, negative |
| **5. Capped grid directions** | Yes | Correct square obstruction; prime direction theorem available, **multiplicity step missing** | Yes: arbitrary \(A\) at fixed target size | **Closes M1** if positive; failure need not refute M1 | Yes: capped multiplicities, stronger than the matching test | **No** |

My ranking for a **definite, useful** outcome, discounting negatives that only eliminate a family introduced here, is **1, 2, 3, 4, 5**. My subjective probabilities are respectively **90%, 80%, 70%, 60%, and below 10%**. These are not probabilities of proving the conjecture. For example, I am much more confident than 60% in the stabilizer *refutation*; the discount is for its limited relevance once classical rounding is recognized.

**Assignment decision:** send **1** first if the independent audit is to check one mathematical claim. Its most useful output is the explicit inequality for \(|A\cap I|\), not another plot of a compressed edge. **Assign none as R332 under the stated progress rule.** No proposal pays a fixed fraction of R287 (7); the one that could close unrestricted M1 lacks a one-round method.

**Source boundary.** The outside inputs I read were the [prime Burgess bound, (1.2)](https://arxiv.org/pdf/1404.1677), the [cubefree Burgess statement](https://campus.lakeforest.edu/trevino/Explicit_Burgess_for_composite_moduli.pdf), [Tao's prime support theorem](https://arxiv.org/abs/math/0308286) at statement level, [Roberson's projective-packing definition](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/50b8d435-d9a2-446c-978e-1a0ab7dfbc66/content), [Gross's Lemma 9](https://arxiv.org/pdf/quant-ph/0602001), and the [prime Cartesian-direction theorem and its clique corollary](https://real.mtak.hu/157273/1/2001.06994.pdf). I used the standard Paley spectrum, quadratic intersection count and theta product/monotonicity rules; I did not independently re-audit their proofs or the ledger's square theta calculation. None of the numerical checks proposed above is reported as having been run. ([arxiv.org](https://arxiv.org/pdf/1404.1677#page=1))

Sources
- # Burgess bounds for short mixed character sums (https://arxiv.org/pdf/1404.1677#page=1)
- An uncertainty principle for cyclic groups of prime order (https://arxiv.org/abs/math/0308286?utm_source=openai)
- Variations on a Theme: Graph Homomorphisms (https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/bdce965a-03ff-412b-a7df-8311f630ff71/content#page=137)
- EXPLICIT BURGESS INEQUALITIES FOR CUBEFREE MODULI (https://campus.lakeforest.edu/trevino/Explicit_Burgess_for_composite_moduli.pdf#page=1)
- # Hudson’s Theorem for finite-dimensional quantum systems (https://arxiv.org/pdf/quant-ph/0602001#page=1)
- On the directions determined by a Cartesian product in (https://real.mtak.hu/157273/1/2001.06994.pdf#page=1)
