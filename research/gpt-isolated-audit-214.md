The central shared estimate is the fourth-trace bound for the full root interval. The weighted kernel bound, the clique occupancy bound, and the signed-deletion consequences all depend on it. Agreement among those conclusions gives no independent confirmation of the character-sum estimate. The clearest documented overlap with earlier work is the deliberate reuse of two finite controls at \(p=457\).

### Mathematical dependencies

For fixed \(C>0\), \(N=\lfloor C\sqrt p\rfloor\), and sufficiently large primes \(p\equiv1\bmod4\), squaring is injective on \(I=[1,N]\). A nonempty capture forces the multiplier to be a nonzero square, so its roots give a principal submatrix \(J-I\) of \(A_{ts}=\chi(t^2-s^2)\). Conversely, the squares of any such root set form a local clique. This identifies the exact occupancy optimization. The indicator Rayleigh quotient then bounds it by \(1+\lambda_{\max}(A)\).

The decisive claim to validate independently is the application of Pierce–Xu to \(\operatorname{tr}(A^4)\). The internal argument is consistent with the theorem as transcribed:

- Since \(\chi(-1)=1\), \(A\) is real symmetric and \(\|A\|_{\rm op}^4\leq\operatorname{tr}(A^4)\). The trace expansion uses all of \(I^4\). Adjacent repetitions vanish and opposite repetitions are retained. This gives an operator bound for arbitrary complex weights on \(I\) before invoking any character-sum theorem.
- In odd characteristic the eight edge factors \(x_i\pm x_{i+1}\) are pairwise nonproportional. A direction annihilated by both signs on edges \((1,2)\) and \((3,4)\) must be zero. This supports the claimed square-freeness and absence of a removable variable. The difference-only cycle has a common translation direction, so the R213 difference-kernel argument addresses a distinct estimate.
- With \(n=4,r=7,\Theta=2\), the side condition \(N^2<p^{5/4}\) holds eventually. The displayed bound gives \(N^{4-5/14}p^{9/56}(\log p)^5\), hence \(p^{2-1/56}(\log p)^5\) up to a \(C\)-dependent constant. The fourth root gives the stated saving \(1/224\). Independent source review should verify the exact admissibility definition, box hypotheses, and uniformity in the pinned theorem. The checker verifies the exponent arithmetic.

For a fixed number of images, the bound on \(|U|\) follows by summing occupancies. The residual-size implication uses only \(|U|=o(\sqrt p)\). The cubic-trace block bound additionally uses the R212 entry estimate \(2\sqrt p\) and \(k=O(\sqrt p)\) in \(2\sqrt{pk|U|}\). The eigenvector-mass bound uses \(\|v_U\|_2^2\leq |U|\|v\|_\infty^2\) and the R208 row estimate under \(\lambda_{\max}(C_{KK})\geq cp\). The imported block definitions, clique-size bound, and row estimate merit separate validation because the occupancy checker tests none of them.

### Controls and possible duplication

At \(p=457,N=21\), **five** is the maximum when the clique can vary. **Four** is the maximum when the specified ten-vertex clique is held fixed and all 228 nonzero square multipliers are tried. The old five-root witness and the new maximizing witness are compatible. Rechecking the witness and both optima is explicit overlap with R213. The earlier routine’s separate replay is reported in the draft; its implementation and output are absent from the enclosure.

A witness certifies a lower bound. Exact maximality also depends on the coloring search: each color class is independent, and at each reverse-order branch the remaining prefix uses at most the indicated number of colors. That pruning logic and the reported outputs warrant independent replay. The direct full-box trace comparison occurs only at 229 and 457 and shares the character table with the matrix computation.

The square-order family is a control on **field scope**. Every nonzero subfield element is a square in \(\mathbb F_{r^2}\), giving \(m=\min(\lfloor Cr\rfloor,(r-1)/2)\) compatible roots at \(d=1\). This obstructs a field-general saving in both congruence classes of odd \(r\). The checker verifies the extension-field memberships and edges for four examples and prints the trace from the \(J_m-I_m\) formula. The construction supplies no prime-order counterexample.

### Remaining question and dispatch limits

The repeated-quotient energy gap is a proposed test. It requires an actual overlap \(|K\cap aK|\geq\eta k\) for a nonidentity square \(a\), with a fixed size window \(k\asymp\sqrt p\). A uniform lower bound for \(\lambda_{\min}(M^*M)/p\) would exclude that class from the near-null search. The interpretation of a cofinal sequence with ratio tending to zero depends on the cited R208 identity. Diffuse quotient multiplicities remain untreated, as do the unrestricted completion problem and the ordinary prime Lovász theta limit.

The enclosure identifies mathematical reuse and reported replays. It supplies no pre-dispatch comparison, shared `cand:` ID, launch record, or timing evidence. Whether separate workers duplicated a derivation, when anyone recognized an overlap, and whether advance comparison would have changed a call are all **unknown**.

---

## Post-lock mathematical review

**Referee verdict. R214 proves uniform subcritical occupancy for actual prime local cliques.** For every fixed \(C>0\), as \(p\to\infty\) through primes \(p\equiv1\pmod4\), with \(N=\lfloor C\sqrt p\rfloor\) and \(I=[1,N]\cap\mathbb Z\),
\[
\max_{K,d}|K\cap d\{t^2:t\in I\}|
\le 1+\lambda_{\max}(A)
\le 1+\|A\|_{\mathrm{op}}
\ll_C p^{1/2-1/224}(\log p)^{5/4}
=o(\sqrt p),
\qquad A_{ts}=\chi(t^2-s^2).
\]
The maximum ranges over **all** actual local cliques and all scalars. The proof also establishes the stronger operator estimate for arbitrary complex weights on the root interval. There is no missing weighted estimate for this claim. Its consequence for the signed strategy is an obstruction to capturing leading mass by bounded short-image covers. The general signed near-null problem remains open.

### Dispatch and inherited comparisons

The unlocked record identifies one research call, `prime-quadratic-image-clique-intersection`, on thread `01a21422-460a-78e3-b900-cc1cc8c84986`. The recorded event stream starts with that thread and ends in `turn.completed`. On 2026-11-25 UTC, the comparison was captured at **19:15:08.485**, the request issued at **19:15:20.149**, the recorded actual start was **19:15:21.542**, and the research final arrived at **19:20:19.706**. Thus the comparison preceded the request by **11.663 seconds**. The blind audit was requested afterward, at **19:20:27.671**, and its final arrived at **19:21:21.019**. I verified the frozen blind report’s 5,069 bytes and digest, the mission’s seven input hashes, the bound coordination records, and both final research-file hashes. [Dispatch manifest](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r214-independent-0hnw27jd/sources/coordination/round-214-inflight.json)

The pre-dispatch comparison explicitly identifies the R212 signed-deletion and delocalization implications, R213’s affine occupancy argument, and the two \(p=457\) optima as inherited. It records `assessed`, with empty candidate-ID and known-shared lists. The frozen assessment correctly identified the mathematical reuse. The unlocked evidence resolves the timing and shows deliberate comparator replay, with no recorded concurrent research lane or duplicated assignment that would have changed dispatch. [Pre-dispatch comparison](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r214-independent-0hnw27jd/sources/coordination/shared-obligations/round-214-before.json)

### Proof and primary-source check

Eventually \(1\le N\) and \(2N<p\). The roots are nonzero and no two are antipodal. Thus \(t^2=s^2\) on \(I\) forces \(t=s\). Every captured vertex is a nonzero square, so a nonempty capture forces \(d\) to be a nonzero square. For distinct captured roots the physical edge sign is therefore \(\chi(t-s)\chi(t+s)=1\). With \(\chi(0)=0\), the restricted matrix is exactly \(J-I_{|S|}\). Conversely, every such root set gives a local clique \(S^2\) at \(d=1\). This proves the exact combinatorial equivalence. The unit indicator then has Rayleigh quotient \(|S|-1\).

Since \(\chi(-1)=1\), \(A\) is real symmetric. With \(x_5=x_1\), matrix multiplication gives
\[
\|A\|_{\mathrm{op}}^4\le\operatorname{tr}(A^4)
=\sum_{x\in I^4}\chi\!\left(\prod_{i=1}^4(x_i^2-x_{i+1}^2)\right).
\]
Adjacent repetitions contribute zero. Opposite repetitions remain, including tuples with both opposite pairs equal. The four coordinates independently range over the original box. Hence \(|a^*Ab|\le\|a\|_2\|b\|_2\operatorname{tr}(A^4)^{1/4}\) for arbitrary complex \(a,b\), including vectors extended by zero from any principal restriction. An unweighted sum of entries tests only one pair of vectors. The fourth trace controls all of them.

I checked **Condition 1.1, Theorem 1.1 (1.4), and Corollary 1.2 (1.5)** against the pinned Pierce–Xu v1 PDF. Its SHA-256 matches `8c6f2129d7d11e550a77c927454208c5d5603d886a25872ec01083848c5b3476`. The condition concerns the power-free part over \(\mathbb F_p\) and changes of variables in \(\mathrm{GL}_4(\mathbb F_p)\). Here the eight linear factors are pairwise nonproportional in odd characteristic. A coordinate removed by a linear change would give a nonzero direction annihilated by every factor, since degrees in that coordinate add under multiplication. The two signs on edge \((1,2)\) force the first two components of this direction to vanish. Edge \((3,4)\) forces the other two to vanish. This proves admissibility of the degree-eight form. [Pierce–Xu v1, p. 2](https://arxiv.org/pdf/1907.03108v1#page=2)

The Legendre character is nonprincipal of order two. With \(n=4,r=7\), one has \(\Theta=\lfloor6/3\rfloor=2\). The side condition \(N^2<p^{5/4}\) holds eventually for each fixed \(C\). The equal-side corollary gives
\[
\operatorname{tr}(A^4)
\ll N^{4-5/14}p^{9/56}(\log p)^5
\ll_C p^{2-1/56}(\log p)^5.
\]
The relative power savings at the trace and operator scales are respectively \(1/56\) and \(1/224\), before logarithms. The theorem is uniform in the box origin. R213’s shifted ratio-multiplicity estimate and its Type II argument are separate inputs to its cubic-trace rectangle. Neither is needed here. Entrywise absolute values would give \(|A|=J-I_N\), of norm \(N-1\), erasing precisely the cancellation used in R214.

### Independent finite and square-order controls

I recomputed all five global optima by pivoted Bron–Kerbosch enumeration on the graph of **physical differences**, independently of the worker’s coloring search. I verified every reported witness and computed each fourth trace by exact integer matrix multiplication.

| \(p\) | \(N\) | Maximum | Maximizing root sets | \(\operatorname{tr}(A^4)\) | One independently recovered root set |
|---:|---:|---:|---:|---:|---|
| 229 | 15 | 5 | 2 | 5,534 | 2, 4, 7, 8, 14 |
| 457 | 21 | 5 | 14 | 15,604 | 1, 2, 5, 13, 14 |
| 1009 | 31 | 7 | 3 | 54,766 | 1, 2, 3, 4, 6, 12, 15 |
| 4093 | 63 | 8 | 3 | 461,710 | 8, 29, 31, 34, 39, 48, 58, 62 |
| 65537 | 256 | 11 | 124 | 34,367,424 | 1, 3, 17, 51, 71, 84, 93, 99, 116, 138, 213 |

At \(457\), direct summation on all \(21^4\) tuples gives \(0\) from adjacent repetitions, \(16{,}380\) from opposite repetitions without adjacent equality, and \(-776\) from four distinct roots. At \(229\) the corresponding totals are \(0,5{,}670,-136\). These signed sums independently reproduce both traces.

The \(457\) example separates four observables. Exact characteristic-polynomial tests give \(6.941\le\lambda_{\max}(A)<6.942\) and \(7.909\le\|A\|_{\mathrm{op}}<7.910\). The global image clique maximum is **five**. For the specified ten-vertex clique, the maximum over all 228 square multipliers is **four**, attained exactly at \(d=158,175,288\). At \(158\) the intersection is \(\{2,8,58,262\}\).

For \(q=r^2\), every nonzero subfield element has \(\chi_q(a)=1\), since \(a^{(q-1)/2}=(a^{r-1})^{(r+1)/2}=1\). Thus \(\mathbb F_r^\times\) is an actual local clique. At \(d=1\), the first \(m=\min(\lfloor Cr\rfloor,(r-1)/2)\) roots are nonzero and pairwise non-antipodal. Their kernel is \(J_m-I_m\), with top \(m-1\) and fourth trace \((m-1)^4+m-1\). This proves cofinal occupancy of at least \((\min(C,1/2)+o(1))\sqrt q\) in **both** odd-prime root classes. The sign of \(-1\) downstairs changes between the classes, while the ambient edge signs agree. Independent extension-field arithmetic at \(C=1\) gave \((m,\operatorname{tr}A^4)=(2,2),(3,18),(20,130340),(21,160020)\) for \(r=5,7,41,43\). I also checked the truncated case \(C=1/3\). The square obstruction follows from the subfield argument alone.

The independent checker, the worker checker, and the inherited R213 prime routine all exited zero. The worker stdout digest matched the manifest. The only new file is the audit program. With Python 3.12.11 and python-flint 0.9.0, its source SHA-256 is `3a81381883fec4304390a05ced35230f57377571ad4ad17060a005687f37bc4f` and its stdout SHA-256 is `4519f5f7fcddce88b4711735dd9ce6ce4195e3e1367f6a0124b5a69894987487`. [Independent audit program](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r214-independent-0hnw27jd/sources/research/paley-214-audit-independent.py)

### Audit-added consequence for fixed powers

**The submitted manuscript proves the quadratic case. The same argument disposes of every fixed exponent \(e\ge2\).** Use
\[
F_e(x)=\prod_{i=1}^4(x_i^e-x_{i+1}^e).
\]
For \(p\nmid e\), each edge splits over \(\overline{\mathbb F}_p\) into \(e\) distinct factors \(x_i-\zeta x_{i+1}\), \(\zeta^e=1\). Distinct edges have distinct supports. Two slopes on each of the disjoint edges \((1,2)\) and \((3,4)\) already force the common annihilator to vanish. This proves square-freeness and full-variable admissibility over the required field, even when the slopes are not all in \(\mathbb F_p\). The degree becomes \(4e\), so the same exponents follow with a constant depending on \(e\).

Higher powers can have collisions. Choose one root per distinct captured physical vertex. The corresponding principal block of \(\chi(t^e-s^e)\) is \(\chi(d)(J-I)\), which the operator norm controls for either scalar sign. The full trace retains every root label, including collisions. Uniformity in the box origin also permits shifted root intervals. For negative exponents omit zero roots. On the remaining labels, the kernel for \(-e\) is conjugate to that for \(e\) by the diagonal signs \(\chi(t^e)\), since \(\chi(-1)=1\).

For \(e=1\), the cycle of ordinary differences has a translation-invariant direction. Instead, the truncated difference kernel is bounded on \(\ell^2\) by its Fourier multiplier supremum. Heath-Brown–Pierce v1, Theorem 1.4 with \(r=3\), bounds each half of that multiplier by \(O_\epsilon(H^{2/3}p^{1/8+\epsilon})\) for \(H<p^{5/8}\), uniformly in the real linear phase. At \(H\asymp\sqrt p\) this gives \(O_{C,\epsilon}(p^{11/24+\epsilon})\). Diagonal conjugation also covers \(e=-1\). Thus **bounded unions of the entire R212 bounded, fixed, nonzero signed-power family** have \(o(\sqrt p)\) actual occupancy. Uniformity for growing exponents or growing numbers of pieces would require additional estimates. [Heath-Brown–Pierce v1, Theorem 1.4, p. 5](https://arxiv.org/pdf/1404.1677v1#page=5)

### Signed consequence and next decision

For the submitted quadratic class, summing over a fixed number of pieces gives \(|U|\ll_{B,C}p^{1/2-1/224}(\log p)^{5/4}\). Hanson–Petridis Corollary 1.5 applied to \(K\cup\{0\}\) gives \(k(k+1)\le(p-1)/2\). The distinct-pair cubic trace has magnitude at most \(2\sqrt p\) by Hasse on the smooth Legendre curve, with coincident labels set to zero. Thus the separate rectangular block satisfies
\[
\|T_{K,U}\|_{\mathrm{op}}\le 2\sqrt{pk|U|}
\ll_{B,C}p^{1-1/448}(\log p)^{5/8}.
\]
For a unit top eigenvector of the centered clique block with eigenvalue at least \(cp\), the row bound gives \(\|v\|_\infty^2=O_c(p^{-1/2})\), hence \(\|v_U\|_2^2=o(1)\). Such a cover cannot improve the residual size by a fixed multiple of \(\sqrt p\) or capture a fixed fraction of this eigenvector’s mass. [Hanson–Petridis, Corollary 1.5](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r214-independent-0hnw27jd/sources/references/hanson-petridis.pdf)

The next discriminating test is the **nonsquare-row Gram lower bound on actual residual cliques with a heavy repeated quotient**. For fixed \(\eta>0\) and fixed size-window constants, restrict to \(k\asymp\sqrt p\) and \(|K\cap aK|\ge\eta k\) for some square \(a\ne1\). With \(M_{z,x}=\chi(z-x)\) on all nonsquare rows and \(x\in K\), the missing estimate on this class is \(\lambda_{\min}(M^*M)\ge c_\eta p\). It must control the full vector, including cancellation between columns in the overlap and those outside it.

Indeed, writing \(n=(p-1)/2\) and \(h_*=p/8+7/8+1/n\), the signed deficit for a unit \(v\) is
\[
h_*-v^*C_{KK}v=(1+1/n)\Big|\sum_xv_x\Big|^2+\tfrac14\|Mv\|_2^2.
\]
The first term is \(O(k)=o(p)\). I checked the normalization using the full-field character correlation \(pI-J\), and the audit program verified the whole matrix identity from physical codegrees at \(457\). A uniform Gram gap therefore excludes the heavy-overlap class. A cofinal sequence of actual prime cliques in it with minimum eigenvalue \(o(p)\) would give signed near-saturation. Divergent normalized quotient energy forces unbounded nonidentity multiplicity but need not force multiplicity proportional to \(k\), so diffuse high-energy cliques remain a separate obligation. [R208 signed identity and energy restriction](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r214-independent-0hnw27jd/sources/research/gpt-clique-supported-completion-dual-208.md)

R214 establishes no cofinal prime clique obstruction. The unrestricted prime PSD saving and ETH Problem 26, the ordinary limit \(\vartheta(\overline H_p)/\sqrt{(p-1)/2}\to1\), remain open.

