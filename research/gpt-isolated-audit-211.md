## Dependency assessment

The central shared estimate is an upper bound for the quotient-weighted second moment on large prime-field cliques. Writing \(F(a)=(\tau_p(a)^2-p)/p\) off the diagonal gives the exact identity
\[
S(K)=\sum_{x\ne y\in K}F(y/x),\qquad W(K)=p\bigl(k(k-1)+S(K)\bigr).
\]
A Frobenius deficit \(W(K)\le(1-\eta)p^2\) therefore requires \(S(K)\le p-k(k-1)-\eta p\). The signed block bound \(\lambda_{\max}(C_{KK})\le b+\sqrt{W(K)}/8\) is a downstream use of that estimate. A large \(W(K)\) alone gives no signed lower bound.

R211 supplies a route to the deficit when a fixed proportion of \(K\) lies in a bounded cover by short multiplicative power images. The remaining prime obligation concerns large, high-energy cliques with insufficient coverage. The study supplies neither a cover theorem for those cliques nor cancellation on their arbitrary pairs. Even a uniform clique-block deficit would leave the rest of the free-completion problem and the ordinary Lovász theta limit open.

### Shared work and comparisons

| Dependency | What the study establishes about reuse or comparison |
|---|---|
| Block and Mellin identities | The signed edge formula comes from R201/R207. The unmasked and plus-masked transforms give the same moment after pairing with \(m_K\), because clique quotients avoid nonedges. They are two expressions for one quantity. The direct Type II argument can proceed from \(S(K)\) without the Mellin limit laws. |
| Energy and support | R208 handles fixed \(\mathcal E_\times(K)/k^2\). In the Mellin formulation this ratio equals \(n\sum_j w_j^2\), which explains why an unweighted limiting law does not control the moving weights. Short-power coverage can apply above any fixed energy cutoff. Neither high energy nor the R210 coset comparison establishes that coverage. |
| Prime bilinear estimate | Both \(K\times U\) and \(U\times U\) use the **same** estimate for \(A\times U\), once with \(A=K\) and once with \(A=U\). Inversion symmetry and inclusion–exclusion then count every ordered pair with a covered endpoint. This is one reusable estimate, with Hasse controlling the uncovered pairs. |
| Square-order controls | The moment and signed bounds share the subfield clique, Frobenius squaring and the \(U_2\) convolution bound. The moment also needs \(U_4\). The full subfield is the R208 comparison. Truncation to \(k(k+1)\le(q-1)/2\) strengthens the control by matching the numerical prime size bound while retaining diverging normalized energy. In both root congruence classes the claimed limits are \(W/q^2\to1\) and \(\lambda_{\max}(C_{KK})/q\to1/(8\sqrt2)\). Thus the square example obstructs a field-general Frobenius deficit while preserving a signed deficit at the truncated size. |

The checker visibly revisits earlier work at specific inputs. At \(49\) it reconstructs the edge mask and checks the R208 completion row and alternating four-vertex witness. That witness and the six-vertex subfield block attain the same signed top with moments \(816\) and \(3576\). At \(853\) it evaluates the selected R210 clique only. The exhaustive comparisons at \(37\) and \(125\) also separate the squared and signed objectives. The cubic extension at \(125\) tests the block arithmetic outside both analytic regimes. For the larger square orders, the checker computes traces over the root field and **uses** Frobenius squaring, so those rows are not independent tests of the extension identity.

### Claims requiring independent validation

- **Prime saving.** Check the pinned Type II theorem’s precise hypotheses, especially the arbitrary first set, the interval required for the second variable, the permitted signed exponents and uniformity for the stated symmetric-square sheaf. The quoted exponents are internally consistent. The gap \(15/16-43/48=1/24\) gives a saving \(p^{-1/576}\) before \(p^\varepsilon\), leaving room for the dyadic sum. The application still depends on disjoint representative selection, the value \(F(1)=1/p\), and counting the diagonal once. With those steps justified, half coverage and \(k^2\le p/2\) give \(W/p^2\le7/8+o(1)\).
- **Mellin normalization.** Verify the shift and twist, mask signs, nodal stalk, Fourier normalization and raw trivial-character terms. The exact full-field centered sum \(-3\) cannot validate either masked sum. These details govern the claimed transform even though the partial-cover estimate has a direct proof route.
- **Cofinal square obstruction.** Verify the sign in \(\tau_{r^2}=2r-\tau_r^2\), the uniform \(U_2,U_4\) character bounds including the trivial character, and their passage to compressed operator norms. The signed eigenvalue limit needs that operator bound. Finite indicator scores alone cannot establish it.
- **Finite extrema.** An independent replay should check rooted-clique completeness, orbit multiplicities, the \(nq\) spectral normalization, and the definiteness or characteristic-polynomial certificates. Integer bisection supports an enclosure of the maximum. If two blocks share an enclosure, naming an exact maximizing block requires further separation or an exact comparison. The supplied text records the checker and reported results, without an independent replay receipt.

**Dispatch and timing remain unknown.** The repeated identities, reused witnesses and shared estimates identify mathematical overlap and places where work could be consolidated. They do not establish duplicate assignments, launch order, when anyone recognized an overlap, or whether a pre-dispatch comparison would have changed a call. The enclosed workflow describes how those facts would be recorded. No such dispatch record or comparison outcome is supplied here.

---

## Post-lock mathematical review

**Referee verdict.** R211 proves a fixed Frobenius deficit for prime local cliques with sufficient short-power coverage. The estimate permits arbitrary quotient multiplicities and applies above every fixed unweighted-energy cutoff. It also proves a cofinal obstruction at square orders in both root congruence classes, even after imposing the prime numerical size bound. **The requested uniform deficit for all large, high-energy prime cliques remains open.** I found no mathematical error in the restricted theorem or the square obstruction. At \(125\), the reported signed maximizer is valid and shares its exact top eigenvalue with blocks of different moments and energies.

## Dispatch and inherited comparisons

The packet records exactly one research lane, `weighted-clique-trace-second-moment`, in thread `01a213e3-9190-7620-9774-03a1b7c67dc8`. I verified 19 distinct source and record hashes, including the mission, pre-dispatch comparison, R210 acceptance, research final and worker checker. The frozen blind report also matches its recorded SHA-256. [Pre-dispatch comparison](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r211-independent-vrqgyjb0/sources/coordination/shared-obligations/round-211-before.json) · [Mission](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r211-independent-vrqgyjb0/sources/coordination/missions/round-211/weighted-clique-trace-second-moment.md) · [Inflight record](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r211-independent-vrqgyjb0/sources/coordination/round-211-inflight.json)

| Recorded event | UTC, 2026-11-25 |
|---|---|
| Pre-dispatch comparison captured | 18:06:32.706859 |
| Timestamp sampled immediately before the spawn request | 18:06:37.192978 |
| Research session metadata | 18:06:50.787 |
| Worker’s actual final | 18:19:42.915 |
| Blind review requested | 18:20:01.024322 |
| Blind reviewer’s actual final | 18:21:03.200 |

The comparison preceded the pre-spawn sample by 4.486119 seconds. It explicitly recognized the weighted estimate proposed in the R208 audit and carried forward by R210, the R208 size and fixed-energy exclusions, corrected R207 Mellin calculations, the R201 objective and square extremizers, and the square and \(125\) controls. The mission also identified the R209 subgroup and R210 bounded-orbit results. The selected call had an empty candidate-ID list. The unweighted quotient-energy question and the unrestricted PSD question were separately identified and had no research dispatch in this batch.

The real overlap consists of reused identities, witnesses and finite comparisons, followed by independent checking. There was no concurrent research lane to consolidate and no evidenced dispatch change. The record dates the comparison and the session. It does not date the discovery of the Type II argument or the truncated-subfield construction.

## Trace, Mellin normalization and score transfer

On the smooth locus, point counting gives \(\#E_a(\mathbb F_q)=q+1+\tau_q(a)\), so ordinary elliptic Frobenius has trace \(-\tau_q(a)\). Substitution gives \(\tau_q(a^{-1})=\chi(a)\tau_q(a)\). Thus the signed block on \(Q\) is symmetric. Its diagonal is set to zero. At eligible orders the actual singular character sum is \(\tau_q(1)=-1\).

For \(m(a)=|K\cap aK|\), each ordered pair with \(y/x=a\) contributes once. Consequently
\[
W=\sum_{a\ne1}m(a)\tau_q(a)^2,\qquad
\mathcal E_\times=\sum_a m(a)^2,\qquad m(1)=k.
\]
The centered edge formula can also be checked directly. For distinct \(x,y\in Q\), the square-restricted sign correlation is \((\tau_q(y/x)-2)/2\). Expanding the adjacency square and subtracting \(d^2/n\) gives \(C_{xy}=\tau_q(y/x)/8-b\) on an edge, with \(b=3/4+1/n\). Hence
\[
C_{KK}=T_K/8+bI-bJ,\qquad
\lambda_{\max}(C_{KK})\le b+\sqrt W/8.
\]
A deficit \(W\le(1-\eta)p^2\) gives the claimed \(b+p\sqrt{1-\eta}/8\) for every unit vector on that clique and hence for mixtures of those clique-supported scores. A large \(W\) by itself gives no signed witnessing vector.

I checked both displayed Mellin transforms against the corrected R207 conventions. The two lifts of \(\bar j\) are \(\alpha,\alpha\chi\). Their sum implements the square mask. The plus-edge mask adds the two \(D\)-terms inside the negative quarter-sum, while R207’s nonedge mask reverses those two signs. At \(1\), the invariant nodal line has squared eigenvalue one, so the perverse trace is \(t_P(1)=-q^{-3/2}\). Twisting by \(\chi(1-a)\) before middle extension kills that stalk for \(D\). Removing the diagonal therefore adds \(t_P(1)\) in the square transform and \(t_P(1)/2\) in the plus transform. Only the square and plus transforms give the same **clique-weighted** sum. [R207 calculation](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r211-independent-vrqgyjb0/sources/research/gpt-dense-codegree-square-207.md) · [Laurent correction](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r211-independent-vrqgyjb0/sources/coordination/checkpoints/round-207-laurent-correction.md)

The full-frequency constants check out. The ordinary sheaf underlying \(P\) after the \(3/2\) twist has smooth weight **\(-1\)**. On \(\mathbb G_m\) its compact Euler characteristic is \(-3+1=-2\). After every Kummer twist, \(H_c^0=H_c^2=0\), so \(H_c^1\) has dimension two and weight at most zero. This gives \(|m_P(\alpha)|\le2\), including both exceptional lifts. For \(D\) the missing invariant line gives dimension three and bound three. At the trivial \(Q\)-frequency the lifts are \(1,\chi\) and \(w_0=k/n\). Its contribution to \(W\) is bounded in absolute value by \((2+q^{-3/2})q^{3/2}k^2/n\). The full smooth centered sum is \(-3\), whereas the raw square and plus sums at \(125\) are \(-373,-558\). The R207 Laurent correction reinserts raw compact traces at the bad lifts. Substituting reciprocal Jacobi values there would introduce a spurious order-one term in the normalized negative-second-power test.

With \(w_j=|\widehat{1_K}(j)|^2/(nk)\), character orthogonality gives
\[
W=qk(k-1)+q^{3/2}k\sum_j w_j\widehat V(j),
\qquad n\sum_jw_j^2=\mathcal E_\times/k^2.
\]
The bound \(|\widehat V(j)|\le2+q^{-3/2}\) gives only \(c^2+2c+o(1)\) for \(W/p^2\) when \(k/\sqrt p\to c\). This is already \(5/4\) at \(c=1/2\). The unweighted compact-group laws supply no missing estimate for the moving weights.

## Prime partial-cover theorem

I checked Definition 1.2, Theorem 1.3(2) and the complexity comparison in the frozen FKMS v4 PDF, SHA-256 `c27acc820915d0fe8de7e8b814b7940f4160adcd72a256a3217943d54abed3be`. The theorem itself permits an arbitrary first set and the kernel \(F(mn^e)\) for fixed nonzero integer \(e\). Katz gives geometric \(\mathrm{SL}_2\) for Legendre in odd characteristic and irreducible geometric \(\mathrm{SO}_3\) for its ordinary symmetric square. The latter is infinite and non-solvable. The Tate twist \((1)\) gives smooth weight zero and middle-extension weights at most zero. Rank three, three tame boundary points and zero Swan conductors give uniformly bounded complexity. The coefficient prime \(2\) is invertible throughout. [FKMS v4, pp. 4–5 and 12–13](https://arxiv.org/pdf/2511.09459v4) · [Katz, Chapter 15](https://web.math.princeton.edu/~nmk/mellin331.pdf)

Fix \(C_0,D_0,B_0,c_0\) independently of \(p\). Assign each covered vertex to one image and one positive integer preimage. This makes the dyadic coefficients \(0\) or \(1\), including for overlapping images and noninjective or negative powers. For \(c_0\sqrt p\le |A|\le\sqrt p\), the first set \(d_i/A\) has exactly \(M=|A|\) elements. Zero-padding preserves the interval \(N\le n<2N\).

- The discarded dyadic blocks \(N<p^{7/16}\) contribute \(O(p^{15/16})\) per piece using \(|F|\le3\).
- With moment parameter \(12\), the permitted range is \(10p^{1/8}\le N\le p^{9/16}\). Every retained block satisfies it eventually, including the last padded block.
- We have \(MN\ge c_0p^{15/16}\), against numerator \(p^{43/48}\). The difference \(1/24\), the twelfth root and the outside square root give \(p^{-1/576}\). With \(\varepsilon=1/2304\) the saving before summing intervals is \(p^{-1/768}\). The bounded number of pieces and \(O(\log p)\) blocks leave the stated \(O(p^{1-1/2000})\).

Apply this bound with \(A=K,U\). Inversion symmetry gives twice the \(K\times U\) sum minus the \(U\times U\) sum. The surviving diagonal is exactly \(|U|/p\), since the ordinary middle-extension trace has \(F(1)=1/p\). On uncovered distinct pairs, \(F\le3\) by Hasse. Writing \(u=|U|\) proves
\[
W\le p\{k(k-1)+3(k-u)(k-u-1)\}
       +O_{c_0,C_0,D_0,B_0}(p^{2-1/2000})
\]
when \(k,u\ge c_0\sqrt p\). The residual expression is an **upper bound** on the centered correlation.

Hanson–Petridis applied to \(K\cup\{0\}\) gives \(k(k+1)\le(p-1)/2\). For \(u\ge\rho k\), the resulting worst-case upper limit for \(W/p^2\) is \([1+3(1-\rho)^2]/2\). It is strictly below one for \(\rho>1-1/\sqrt3\). At equality this calculation gives no strict gap. Half coverage gives \(7/8+o(1)\), so \(\eta=1/16\) works eventually. The small-\(k\) extension is valid by Hasse. These are implications for every actual clique meeting the hypotheses. Existence of large high-energy prime cliques with this coverage, or coverage of all such cliques, is unproved. Xi’s arbitrary-set comparison retains the relative term \((\sqrt p/M)^{1/(2r)}\) even in its elliptic symmetric-power formulation, so it supplies no saving at this scale. [Hanson–Petridis, Corollary 1.5](https://arxiv.org/abs/1905.09134) · [Xi v3, Theorem 1.1](https://arxiv.org/pdf/2211.14702v3)

## Square obstruction and exact controls

For \(q=r^2\), every subset of \(\mathbb F_r^\times\) is a local clique, since its vertices and their nonzero differences are squares upstairs. On smooth ratios, Frobenius squaring gives \(\tau_{r^2}=2r-\tau_r^2\). With \(z=\tau_r/\sqrt r\), the even symmetric-power traces are \(U_2=z^2-1\) and \(U_4=z^4-3z^2+1\). Thus \(\tau_{r^2}=r(1-U_2)\) and \(\tau_{r^2}^2=r^2(2+U_4-U_2)\).

For \(j=2,4\), every Kummer twist of \(\operatorname{Sym}^j\mathrm{Leg}\) on the three-punctured line is geometrically irreducible of rank \(j+1>1\). Hence \(H_c^0=H_c^2=0\). Tameness gives compact Euler characteristic \(-(j+1)\), and weight zero gives the complete-sum bound \((j+1)\sqrt r\), including the trivial character. Here \(U_j(1)=0\) implements omission of the puncture. Compression of the convolution and pairing with \(1_K\) give exactly
\[
|W/q-2k(k-1)|\le8\sqrt r\,k,\qquad
\|C_{KK}-(r/8-b)(J-I)\|_{\rm op}\le3r^{3/2}/8.
\]

For the maximal integer \(k_r\) satisfying \(k_r(k_r+1)\le(r^2-1)/2\), one has \(k_r/r\to1/\sqrt2\) and \(\mathcal E_\times/k_r^2\ge k_r^2/(r-1)\to\infty\). In **each** root class \(r\equiv1,3\bmod4\), it follows that \(W/q^2\to1\) and \(\lambda_{\max}(C_{KK})/q\to1/(8\sqrt2)\). The latter follows from the operator error \(O(r^{-1/2})\) after normalization. The full subfield instead has \(W/q^2\to2\) and indicator score tending to \(1/8\). The truncated construction defeats a field-general Frobenius deficit under the numerical prime constraints while retaining a signed gap.

The independent checker uses polynomial-basis fields, elliptic point counts, exhaustive increasing-label clique enumeration, integer characteristic polynomials, and rational spectral enclosures. It checks the lifted mask identities coefficientwise and the weighted Fourier identities exactly by character order. For the larger squares it sums the quadratic-extension character directly using \(\chi_{r^2}(s+v\sqrt\nu)=\chi_r(s^2-\nu v^2)\). This independently verifies Frobenius squaring at **every** smooth base-field parameter for all eight tested roots, through \(1009\) and \(1019\). [Independent audit program](/private/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r211-independent-vrqgyjb0/sources/research/paley-211-audit-exact.py)

| \(q\) | Labeled maximal cliques / multiplier orbits | Maximum \(W\) | Best signed top divided by \(q\) |
|---:|---:|---:|---:|
| 25 | 15 / 2 | 432 | \(1/12\) |
| 37 | 60 / 4 | 472 | \([6576501,6576502]\,10^{-8}\) |
| 41 | 25 / 2 | 688 | \(1/20\) |
| 49 | 34 / 3 | 3576 | \(73/1176\) |
| 97 | 1152 / 25 | 3376 | \([7237972,7237973]\,10^{-8}\) |
| 125 | 1364 / 22 | 3960 | \((32+124\sqrt3)/7750\) |
| 853 | selected clique only | 28088 on that clique | \([1347578,1347579]\,10^{-8}\) on that clique |

At \(49\), the four-vertex block with \(W=816\) and the full subfield block with \(W=3576\) both reach the signed optimum. I verified the alternating vector and the full completion’s exact shifted characteristic polynomial. At \(125\), the top blocks share the factor \(x^2-64x-45104\) for \(nC\), and their remaining roots lie below the winning interval. The attained \((W,\mathcal E_\times)\) pairs are \((3704,94),(3704,114),(3192,114)\). The study’s chosen Frobenius maximizer has energy \(78\). This cubic extension checks the signed and squared objectives independently of both the prime Type II theorem and the square-subfield argument. The other full-completion optima cited from R208 were outside this replay.

Both commands exited zero from the packet root. All audit subprocesses have ended.

```sh
python3 -B research/paley-211-audit-exact.py
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-211-weighted-check.py
```

| SHA-256 receipt | Digest |
|---|---|
| Independent program | `26eaca8077685dafcaa1f604c7e852ac06b795634a0daa47962a00b1ab9da600` |
| Independent stdout | `1feede58a2aca14900dc265436c5bc660e74b49741dd5472ae58b7148d1eb00c` |
| Frozen worker stdout, reproduced | `11ca7e30bb275888712ec153640836f7ed0e4204be1e9f5a342360a92ed3ff13` |

## Remaining obligation and next mission

The open quantifier is the existence of fixed \(0<\epsilon<1/2\), \(\eta>0\) and finite \(A\) such that **every** sufficiently large prime \(p\equiv1\bmod4\) and every local clique with
\[
(1/2-\epsilon)\sqrt p\le k,\qquad k(k+1)\le(p-1)/2,\qquad
\mathcal E_\times(K)>Ak^2
\]
satisfy \(W\le(1-\eta)p^2\). For cliques outside the proved coverage class, the exact remaining bound is
\[
\sum_{x\ne y\in K}F(y/x)\le(1-\eta)p-k(k-1).
\]
R208’s fixed-budget result controls signed scores on its class. It does not establish this Frobenius bound there. Success on the residual target, combined with the earlier signed exclusions, would give a gap for all clique mixtures. The unrestricted PSD saving \(\limsup c_{\rm free}(p)/p<1/8\) and the ordinary limit \(\vartheta(\overline H_p)/\sqrt{(p-1)/2}\to1\) both remain open.

**Proposed next mission.** On the residual prime class, count the ordered pairs \(N_j(K)\) with \(\tau_p(y/x)^2>jp\), for \(j=1,2,3\), keeping quotient multiplicities. Seek a fixed \(\delta>0\) with \(\sum_{j=1}^3N_j(K)\le(1-\delta)k(k-1)\), using the clique difference constraint. Hasse gives \(W/p\le k(k-1)+\sum_jN_j\), so success would imply \(W/p^2\le1-\delta/2\). This is a stronger, testable sufficient estimate. If it fails on actual prime cliques, their exact within-bin moments and signed spectra would distinguish a loss from binning from a genuine obstruction to the original target.