## Assessment

The general residual prime count and the ordinary Lovász theta limit remain open. The study gives two conditional prime results with different conclusions. A bound on excess quotient multiplicities gives a three-threshold count deficit. A bounded short-power cover gives a signed spectral deficit when the uncovered set is small enough. The R208 requirement that a putative saturating sequence evade every fixed multiplicative-energy budget supplies neither hypothesis. The study establishes no cofinal prime family satisfying either one.

## Shared estimates and inputs

| Dependency | Uses in the study | What needs independent validation |
|---|---|---|
| The twisted complete-sum estimate (3) | On primes it gives the unweighted trace law on the edge mask \(E_p\). Over \(\mathbb F_r\) it controls multiplicative convolution, yielding the quotient-weighted law for dense subfield subsets and the entrywise-absolute spectral limit. | Check geometric monodromy, the Kummer twists, tameness, vanishing of \(H_c^2\), the dimension \(l+1\) of \(H_c^1\), and weight normalization. The R211 cases \(l=2,4\) alone do not justify approximation of strict tails or absolute values. The argument needs every fixed \(l\), with the field limit taken before increasing approximation accuracy. |
| Ordered quotient multiplicities \(m(a)\) | The same data give the three tails, bin sums, \(W\), \(B_L\), and multiplicative energy. Energy includes \(m(1)^2\). The trace statistics exclude the diagonal. | Check the strict thresholds and the split at \(L\). The prime mask law counts each eligible ratio once, while the clique counts it \(m(a)\) times. The term \(3B_L\) accounts for excess repetitions. The numerical deficit \(\delta=1/25\) uses both \(k\ge(3/5)\sqrt p\) and \(B_2\le D/40\). |
| The prime HP size bound, the centered edge identity, and the R208 signed deficit identity | These connect a count or moment bound to a signed eigenvalue and connect signed near-saturation to a vector with small nonsquare-row energy. | Check HP on \(K\cup\{0\}\), the trace sign, zero diagonal, centering constant, and normalization by field order. The size restriction used on extension-field examples is a numerical filter. |
| The prime Type II estimate behind (5) | The rectangular block bound underlies vertex removal, the improved coverage fraction, and the proposed squared-vector-mass test. These are three uses of one estimate. | Check the cited theorem for arbitrary complex row and column weights, the normalized Legendre sheaf, allowed positive and negative powers, and the dyadic interval range. Verify the diagonal correction, exponent saving after summation, and passage to the zero-padded centered block. The vector-mass conclusion needs the **operator-norm bound on the block difference** proved en route to (5). A comparison of the two top eigenvalues alone would not give it. |

The signed coverage improvement has a precise scope. For fixed coverage \(\rho>1-1/\sqrt2\), the prime size bound leaves fewer than \((1/2-\kappa)\sqrt p\) uncovered vertices for some fixed \(\kappa>0\). This improves on the R211 sufficient fraction \(1-1/\sqrt3\) **for the signed conclusion**. It supplies no corresponding improvement for \(H\) or \(W\). The proposed mass test retains a further open obligation. One would need to prove positive squared-mass capture on a bounded cover for every putative near-null sequence, or exhibit a cofinal prime sequence with verified \(o(p)\) nonsquare-row energy.

## What the controls distinguish

The comparisons can be read along a single chain,
\[
\lambda_{\max}(C_{KK})
\le b+\frac{\|\,|T|\,\|_{\rm op}}8
\le b+\frac{\sqrt W}{8}
\le b+\frac{\sqrt{q(D+H)}}8 .
\]
On the dense square-subfield controls, \(H/D\to3/2\) at every displayed density. Changing the density isolates different losses.

- At \(c=3/5\), the three-threshold deficit fails while the size-adjusted bound gives \((D+H)/q\to9/10\).
- At \(c=2/3\), even the size-adjusted count bound loses the gap, while \(W/q^2\to8/9\). This isolates rounding within bins.
- At \(c=1/\sqrt2\), \(W/q^2\to1\), so the Frobenius test has no fixed gap. The entrywise-absolute test still gives \(2\sqrt2/\pi<1\), and the normalized signed top tends to \(1/(8\sqrt2)\).
- The full subfield reaches signed saturation at \(1/8\) outside the numerical HP window. All four controls have unbounded energy relative to \(k^2\). None resolves the prime question.

Independent validation of these limits should check Frobenius squaring, the character-operator bound uniformly over **arbitrary** dense \(K\), and the arcsine pushforward including its atom-free threshold boundaries. The finite interval subsets sample only one choice of \(K\) per size. The two root congruence classes also test a genuine endpoint distinction at \(4q\), which can occur at finite size even though its limiting mass is zero.

## Computation and possible duplicated work

The 229 and 457 examples have \(H>D\) and \(W<2pD\) on the same blocks. At 37 and 125, the count and signed score favor different blocks. The exhaustive claim covers rooted cliques in the stated size window at the nine listed small orders, with no energy filter. The 229, 457, and 853 blocks are selected examples. The 853 block lies below the window, and 125 is a nonsquare-extension control.

The finite tables share a checker and hash-pinned R211 field, point-count, and eigenvalue routines. Much of the apparent repetition is therefore identifiable reuse. A finite audit should verify the rooted enumeration over all eligible sizes, ordered-pair counts, field encoding, matrix scaling, and rational top-eigenvalue brackets. Direct extension counts cross-check Frobenius squaring at the small roots. The larger-root integer tables use that identity as an input, and both their signed and entrywise-absolute eigenvalues are floating-point diagnostics. Agreement with R211 on \(W\) has a shared computational dependency. The helper implementation, the nine reported input matches, and the claimed successful replay were unavailable for independent verification from the enclosure.

The complete-sum proof, Type II application, and finite arithmetic are the clearest places where separate investigations could repeat work. The prime and square applications of (3) still require distinct checks because their measures differ. No candidate-specific record, pre-dispatch comparison, launch record, or timing evidence appears here. Actual duplication of labor, who was assigned what, when an overlap was recognized, and whether a comparison would have changed dispatch are all **unknown**.

---

## Post-lock mathematical review

## Referee verdict

I endorse equations (2), (3), (4), and (5) with their stated field and support hypotheses. R212 proves a conditional prime tail bound, a cofinal square-field obstruction in both root residue classes, and a signed column-deletion estimate that improves the sufficient prime coverage fraction. **The uniform residual prime count, the residual signed gap, the unrestricted PSD saving, and the ordinary Lovász theta limit remain open.**

One qualification is needed in the final paragraph. Positive eigenvector-mass capture can suffice below the new cardinality threshold \(1-1/\sqrt2\). For a near-saturating top eigenvector, however, positive mass already requires a positive fraction of the vertices. The paper’s phrase “even without covering a fixed fraction of its vertices” should specify that no *prescribed sufficient fraction* of the vertices is required.

## Dispatch and inherited comparisons

There was exactly one R212 research lane, `clique-trace-tail-counts`, in thread `01a213fc-e65e-7390-bf06-7fb88ece7282`. The exported mission occurs in the actual worker brief. I verified 21 distinct recorded hashes, including all nine mission inputs, the comparison, the brief, the final paper and checker, and the frozen blind answer. The research CLI stream records completion with exit code zero. I checked the final and completion times against the timestamped rollouts. [Pre-dispatch snapshot](coordination/shared-obligations/round-212-before.json) · [Mission](coordination/missions/round-212/clique-trace-tail-counts.md) · [Inflight record](coordination/round-212-inflight.json)

| Event | UTC on 2026-11-25 |
|---|---|
| Comparison captured | 18:32:14.254775 |
| Research request | 18:34:30.816905 |
| Research session metadata recorded in rollout | 18:34:32.200 |
| Research final / task complete | 18:44:05.295 / 18:44:05.378 |
| Blind review requested | 18:44:24.818379 |
| Blind final / task complete | 18:45:53.121 / 18:45:53.216 |

The comparison preceded the research request by **136.562130 seconds**. It was marked `assessed`, with an empty candidate-ID list and no known shared candidate. The genuine matches were inherited mathematical inputs: R201’s centered codegree objective, R208’s size and fixed-energy signed exclusions, R211’s weighted moment and partial-cover theorem, and the earlier prime, square, and \(125\) controls. R211’s referee had already proposed the three strict counts and the within-bin and signed comparisons. R209–210’s structural exclusions remained separate. The unweighted energy bound and unrestricted PSD saving had no lane in this batch.

**Confirmed duplicate research dispatches: zero.** The scheduled study, reuse of earlier controls, and subsequent independent replay are excluded from that count. The records establish when the comparison and calls occurred. They do not date the discovery of the rank-two argument or establish a counterfactual dispatch change. The frozen blind answer was preserved.

## Strict counts and the prime estimate

For \(a=y/x\), every ordered pair contributes to \(m(a)\). Thus \(m(1)=k\), \(\sum_{a\ne1}m(a)=D=k(k-1)\), and the energy includes \(k^2\) from the identity quotient. The tails and \(W\) exclude it. The physical matrix has \(T_{xx}=0\), although the singular character sum is \(t_q(1)=-1\). On smooth parameters the ordinary Frobenius trace is \(-t_q(a)\), and \(t_q(a^{-1})=\chi(a)t_q(a)\) makes \(T\) symmetric on \(K\subset Q\).

An observation in bin \(i\) exceeds exactly \(i\) of the three thresholds. Consequently
\[
H=\sum_i i d_i,\qquad
q(D+H)-W=\sum_i\big((i+1)q\,d_i-w_i\big).
\]
Each summand is nonnegative. A positive right endpoint has zero slack, including \(4q\). A hypothetical zero trace contributes slack \(q\). Hanson–Petridis Corollary 1.5 applied to \(K\cup\{0\}\) gives \(k(k+1)\le(p-1)/2\) **on primes**, hence \(D\le(p-1)/2-2k\). Therefore \(H\le(1-\delta)D\) implies \(W\le(2-\delta)pD\le(1-\delta/2)p^2\). The signed comparison uses \(C_{KK}=T/8+bI-bJ\), \(b=3/4+1/n\), so its upper bound is \(b+\sqrt W/8\). Each implication is sufficient in the indicated direction. [Hanson–Petridis, Corollary 1.5](https://arxiv.org/pdf/1905.09134)

For (3), Katz identifies the ordinary rank-two Legendre sheaf in odd characteristic, pure of weight one on the smooth locus, with geometric \(\mathrm{SL}_2\). The local monodromies at \(0,1\) are single unipotent blocks, and at infinity there is a quadratic twist of such a block. All three are tame. This applies over \(\overline{\mathbb Q}_2\): full rational 2-torsion constrains reduction modulo 2, whereas the geometric monodromy assertion concerns the characteristic-zero Zariski closure. Deligne’s nonconstant-\(j\) lemma also gives this distinction directly. [Katz, chapter 15, p. 73](https://web.math.princeton.edu/~nmk/mellin331.pdf#page=73) · [Deligne, Lemma 3.5.5](https://publications.ias.edu/sites/default/files/Number40.pdf#page=75)

Every fixed positive symmetric power is geometrically irreducible of rank \(l+1>1\). Tensoring by the two Kummer factors preserves irreducibility and tameness, including when the multiplier character is trivial, quadratic, or varies with the prime. On \(\mathbb P^1-\{0,1,\infty\}\), \(H_c^0=H_c^2=0\), and the tame Euler characteristic is \(-(l+1)\). The trace formula and the compact-support weight bound therefore give \((l+1)\sqrt s\) after normalization. The sum omits the singular parameters throughout. [Deligne, Corollary 3.3.4](https://publications.ias.edu/sites/default/files/Number40.pdf#page=70)

The edge mask on smooth prime parameters has size \((p-5)/4\). Expanding its two quadratic factors gives the required cancellation for every fixed nonconstant \(U_l\). Approximation in the Sato–Tate measure gives the three strict tails because their boundaries have zero mass. Summing the integrals yields
\[
\mu=\frac32-\frac{1+\sqrt3}{\pi}=0.630361218394\ldots .
\]
This law counts eligible **ratios**. To count clique **pairs**, split \(m=\min(m,L)+(m-L)_+\). The first term costs at most \(L\) times the edge-mask tail sum and the second at most \(3B_L\). This proves (2) uniformly in \(K\) for fixed \(L\). At \(k\ge3\sqrt p/5\) and \(B_2\le D/40\), the limiting upper ratio is at most \(0.950501693<24/25\). The claimed eventual \(\delta=1/25\) follows. At \(D/p\to1/2\), \(\liminf H/D\ge1\) instead forces \(\liminf B_2/D\ge(1-\mu)/3=0.123212927\ldots\).

The edge-mask limit is unconditional through eligible primes. The clique conclusion is uniform **if its multiplicity hypotheses hold**. R212 supplies no cofinal prime family in the large, high-energy class satisfying them, and R208’s divergent-energy necessity supplies no upper bound on \(B_2\).

## Dense square-subfield controls

For every fixed \(c_0>0\), the claimed convergence is uniform over **all** \(K\subset\mathbb F_r^\times\) with \(k\ge c_0r\), for primes \(r\) in either odd residue class. Indeed, zero the convolution kernel at the identity. Bound (3) controls every multiplicative Fourier multiplier, so pairing the kernel with \(1_K\) twice costs at most \((l+1)k\sqrt r=o(D)\) for fixed \(l>0\). The constant term contributes exactly \(D\). This also works for odd powers because the operator-norm argument uses the moduli of the multipliers. R211’s powers 2 and 4 suffice for its moment calculations. The threshold and absolute-value laws require approximants of arbitrarily high **fixed** degree. One fixes the approximation, takes \(r\to\infty\), and then improves the approximation.

Frobenius squaring gives \(t_{r^2}=2r-t_r^2=-2r\cos(2\theta)\). In the pushforward to \(X=4\cos^2(2\theta)\), translation by \(\pi/2\) cancels the \(\cos(2\theta)\) term in the Sato–Tate density. The resulting arcsine law has tails \((2/3,1/2,1/3)\), mean \(2\), and zero mass at every bin boundary. Hence \(H/D\to3/2\), \(W/(qD)\to2\), and normalized mean slack tends to \(1/2\). The same approximation in operator norm gives the mean \(4/\pi\) for \(2|\cos 2\theta|\) with \(o(r)\) error for its unscaled convolution, uniformly after compression. R211’s signed compression gives the last column below.

| \(k/r\to c\) | \((D+H)/q\) | \(W/q^2\) | \(\|\,|T|\,\|_{\rm op}/q\) | \(\lambda_{\max}(C_{KK})/q\) |
|---|---:|---:|---:|---:|
| \(3/5\) | \(9/10\) | \(18/25\) | \(12/(5\pi)\) | \(3/40\) |
| \(2/3\) | \(10/9\) | \(8/9\) | \(8/(3\pi)\) | \(1/12\) |
| \(1/\sqrt2\), maximal numerical HP size | \(5/4\) | \(1\) | \(2\sqrt2/\pi\) | \(1/(8\sqrt2)\) |
| \(1\), full subfield | \(5/2\) | \(2\) | \(4/\pi\) | \(1/8\) |

The first row passes the size-adjusted count test despite \(H>D\). In the second, exact within-bin sums recover a gap lost by binning. The third is a **cofinal obstruction to a field-general Frobenius gap**, at the numerical prime size cutoff and with diverging normalized energy. Its signed top retains a fixed gap. The full subfield gives an actual signed witness outside that cutoff. These are field-realizable comparisons in both square-root classes. An abstract change of all off-diagonal signs can likewise preserve every tail and \(W\) while changing the signed top, but it supplies no field realization or prime counterexample.

Full rational 2-torsion gives \(t_q(a)\equiv2\bmod4\) in the eligible fields. This excludes squared-trace ties at \(0,q,2q,3q\). At \(4q\), a subfield ratio ties exactly when \(t_r(a)=0\), since \(4r\) cannot be an integer square. This is impossible for \(r\equiv1\bmod4\). For \(r\equiv3\bmod4\), \(a=-1\) gives zero downstairs and contributes at least \(2k-(r-1)\) ordered pairs upstairs. Other ratios may also tie. These exact ties are compatible with zero limiting mass. At prime order and at \(125=5^3\), \(4q\) is not a square. The cubic extension tests the finite arithmetic and signed comparison only.

## Signed Type II deletion and the next test

I checked the specified FKMS v4 PDF, SHA-256 `c27acc820915d0fe8de7e8b814b7940f4160adcd72a256a3217943d54abed3be`. Definition 1.2 and Theorem 1.3(2) permit the rank-two ordinary middle extension, an arbitrary first set, two arbitrary complex \(\ell^2\) weights, and any fixed nonzero integer exponent on the interval variable, including negative exponents. The unramified Frobenius scalar \(p^{-1/2}\) is a 2-adic unit. It gives smooth weight zero and integral weights at most zero at the singular stalks, while preserving geometric \(\mathrm{SL}_2\). Fixed rank and the three tame singularities bound the complexity. At \(1\) the split nodal trace after normalization is \(p^{-1/2}\). Removing it on the physical diagonal is a restricted diagonal operator of norm at most \(p^{-1/2}\). No factor vanishes in the bilinear sum. [FKMS v4, pp. 4–5 and 12](https://arxiv.org/pdf/2511.09459v4#page=4)

Choosing one piece and preimage per covered vertex transports the weights without increasing their norms. The first set is \(d_i/K\), of size \(M=k\). The short dyadic pieces together cost \(O(p^{15/32})\) in normalized Frobenius norm per cover piece. On the remaining pieces the moment parameter \(12\) permits \(10p^{1/8}\le N\le p^{9/16}\). Since \(MN\gg p^{15/16}\) and \(15/16-43/48=1/24\), the square-root factor saves \(p^{-1/576}\). Taking \(\varepsilon=1/2304\) leaves \(p^{-1/768}\) before the dyadic logarithm. The stated saving \(1/2000\) survives summation and rescaling.

Symmetry bounds \(\|T-P_RTP_R\|\) by twice the rectangular norm. Restoring \(b(I-J)\) costs \(O(k)\). Weyl and interlacing now give (5), including the empty block under the stated convention. In particular, if the uncovered set has at most \((1/2-\kappa)\sqrt p\) vertices, its Hasse bound transfers to \(K\). At one-third coverage the normalized signed upper bound is \(\sqrt2/12<1/8\). R211’s Frobenius coverage threshold \(1-1/\sqrt3\) exceeds one third. **This is a genuine improvement of the signed sufficient criterion.** It proves neither a count nor a Frobenius deficit at one-third coverage, and supplies no cofinal prime example separating the criteria.

The exact discriminating measurement on an actual residual clique is
\[
\min_{\|v\|_2=1}\frac{\|M_{:,K}v\|_2^2}{p},
\qquad M_{s,x}=\chi(s-x),\quad s\text{ nonsquare}.
\]
All nonsquare rows must be retained. R208 already identified this measurement, proved full column rank for proper prime supports, and exhibited an exact null vector on the full square subfield. Its pointwise prime lower bound does not give a uniform lower bound after division by \(p\). Because \(|\sum v_x|^2\le k=o(p)\), a cofinal sequence with this normalized minimum tending to zero would give a signed clique witness. High tails, large \(W\), or small mass on short-power sets alone cannot establish one.

What R212 adds is a restriction on **where such a vector could have mass**. The operator-norm estimate in the proof of (5) gives
\[
v^\top C_{KK}v\le h_*(1-\|v_U\|_2^2)+O(p^{1-1/2000}).
\]
Thus near-nullness forces \(\sup_U\|v_U\|_2^2=o(1)\) for each fixed cover complexity. Here \(U\subseteq K\), the multipliers may vary, and the number of pieces, length coefficient, and exponent bound stay fixed along the sequence. The inverse question is whether some independent property of every putative witness forces **positive** mass on such a cover. R208’s rank calculation and R211’s vertex-coverage theorem do not prove that. Asking again whether low nonsquare-row energy is possible, without a mass-capture estimate or a verified cofinal witness, restates the signed problem.

For the qualification in my verdict, take a unit top eigenvector with \(\lambda/p\to1/8\). R208’s entrywise bound gives
\[
\|v\|_\infty^2
 \le \frac{(\sqrt p/4+b)^2 k}{\lambda^2}
 \le \frac{2+o(1)}{k}
\]
by HP. Hence \(\|v_U\|_2^2\le(2+o(1))|U|/k\). A mass-capture theorem could work below \(1-1/\sqrt2\) coverage. It cannot capture fixed positive mass on \(o(k)\) vertices of these top eigenvectors.

## Independent exact replay

I wrote one [independent checker](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r212-independent-yuet_lwm/sources/research/paley-212-audit-independent.py). It imports no project module. It uses FLINT field arithmetic, enumerates cliques on the whole small graph before restricting to those containing \(1\), and reconstructs \(8nC\) from nonsquare Gram matrices. It cross-checks the entries against common-neighbor counts and signed cubic sums. Exact leading-principal-minor tests enclose the small signed tops.

All nine published census counts and maximum \(H/D\) values matched. The enumeration includes every size satisfying \(400k^2\ge81q\) and \(2k(k+1)\le q-1\), with no energy filter. At both \(37\) and \(125\), no count-maximizing block attains the best signed tick. Below, a tick \(t\) encloses \(\lambda_{\max}(C_{KK})/q\) in \([t,t+1)/10^8\).

| Field and block | \(N_1,N_2,N_3\) | \(q(D+H)\) | Exact \(W\) | Signed top tick |
|---|---|---:|---:|---:|
| \(37\), count maximizer | \(4,4,0\) | 518 | 472 | 4204204 |
| \(37\), signed maximizer | \(2,2,0\) | 370 | 344 | 6576501 |
| \(125\), displayed count maximizer | \(12,12,0\) | 6750 | 3960 | 2012903 |
| \(125\), displayed signed maximizer | \(12,10,0\) | 6500 | 3704 | 3184184 |
| \(229\), selected | \(22,22,0\) | 19694 | 14952 | 3959341 |
| \(457\), selected | \(56,24,24\) | 88658 | 55080 | 3006951 |
| \(25\), shrunk subfield | \(6,0,0\) | 300 | 216 | 333333 |
| \(49\), shrunk subfield | \(8,8,8\) | 1764 | 1584 | 4534050 |

At \(229\) and \(457\), \(H>D\) while \(W<2pD\). I also tested the signed-witness measurement directly. The least eigenvalues of \(M_{:,K}^{\mathsf T}M_{:,K}/p\) lie respectively in \((34216325,34216326]/10^8\) and \((35747110,35747111]/10^8\). These are finite exclusions for every unit vector on those two supports. The selected \(853\) block also reproduced and lies below the enumeration’s lower size cutoff.

For the two large roots I recovered downstairs traces from the Hasse polynomial and checked three parameters per root directly upstairs using the norm character. I then certified the displayed spectral rounding with integer inequalities. For the signed matrix \(A=8nC\), the checker verifies that \(A^2\) is entrywise nonnegative, bounds its spectral radius using a positive vector, and supplies a signed Rayleigh lower bound for \(A\). The absolute matrix admits a positive-vector bound directly.

| \(r,k\) | Exact \(W\) | Ordered ties at \(4q\) | Certified \(\lambda_{\max}(C)/q\) | Certified \(\|\,|T|\,\|_{\rm op}/q\) |
|---|---:|---:|---:|---:|
| \(1009,712\) | 1037138427360 | 0 | 0.087571281 | 0.896056337 |
| \(1019,720\) | 1091447284672 | 19900 | 0.087651830 | 0.905392648 |

Each displayed spectral decimal is within \(0.5\times10^{-9}\) of the exact value. The worker reported these four numbers as floating diagnostics. The independent checker supplies the finite enclosures.

From the packet root, both replays completed with exit code zero:

```sh
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-212-audit-independent.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-212-tail-counts.py
```

| SHA-256 receipt | Digest |
|---|---|
| Independent checker | `5748dcc1baced5b2c558e52103ddd393f18875a765c3697c3684e517050cf12f` |
| Independent stdout | `5af191c2083010c65f2650b3430168d8830d5bc620271e8e0bac990d39c27fcf` |
| Worker stdout, matching the frozen receipt | `062281b564962f2f8ae34ea3426d10370371a43510da525e073c416f2ef6b471` |