# Independent audit of Paley R297

**Both manuscripts support their stated ordinary-side spectral bounds. R297 verifies restricted diagnostics and adds a rigorous finite counterexample to reversing the weighted affine inequality. It does not improve the general R296 receiver estimates, establish a positive translated-pair margin on a cofinal prime class, or pay any fixed fraction of original R287 (7).**

The distinction matters for the true receiver. A structured support or a positive weighted affine margin can force signed work of order \(N^2\) between a receiver restriction and its exterior. The sign forces a **lower** bound on the exterior work required by that restriction. Excluding the restriction would take an independent upper bound on that same work. Neither a general structural premise nor that upper bound is proved here. **Reverse-square R287 (7) remains unverified.**

## Frozen scope and provenance

I checked the isolated copy against the sibling `audit-frozen.json` and repeated the hash check after replay. All **594 distinct paths** matched, with no additional files. All **565 paths** in the previous R296 audit manifest remain present with identical bytes.

| Item | SHA-256 |
|---|---|
| R297 audit manifest | `8d45d36efd13460fc4895439ea84dc40238309ca7751d5deeab7cbcf0c1a9ae7` |
| `research/gpt-independent-affine-coset-review-297.md` | `36d432a3ee82375f2d51771acc936c3d3b3eafc29d6ecaa0bb43dd40b5077548` |
| `research/paley-297-independent-affine-coset-review-receiver.py` | `c386453f8ff6086b7acef27c8a8b1843f7a19d623a92c351d199ec3299547a6f` |

The R296 checkpoint and inflight record identify the affine and single-coset manuscripts as post-dispatch drafts reserved for separate review. The following is the exact set of R296 side-work sources copied into this packet, under `coordination/drafts/`.

| Use in this audit | Copied files |
|---|---|
| Primary affine claim | `round-296-affine-overlap-progression-gap.md`, `round-296-affine-overlap-progression-gap-check.py` |
| Supporting and separately reviewed coset claim | `round-296-ordinary-side-single-coset-gap.md`, `round-296-ordinary-side-single-coset-gap-check.py` |
| Parallel-coset phase argument | `round-296-critical-parallel-coset-phase-gap.md` |
| Exterior restriction, joint-lag clipping, and compensation | `round-296-mixed-coset-terminal-exterior-return.md`, `round-296-price-weighted-receiver-first-norm.md`, `round-296-common-sender-price-contrast.md` |
| Four-way trajectory control and its correction | `round-296-square-order-control.md`, `round-296-square-order-control-check.py`, `round-296-square-order-control.jsonl` |

All direct links in the R297 report have copied targets. The four supporting manuscripts in the middle two rows lack their own companion checkers here. Some of their historical links also lead outside the packet, including `round-296-square-control-transfer-audit.md`, `critical-sets.md`, `progression-gap.md`, `parallel-crossratio-21.md`, and the R151 mixed-coset source. I reconstructed the sign, half-torus, phase, clipping, and compensation arguments used below. The broader prime-only incidence theorem in the mixed-coset draft and the absent companion replays are outside this verdict.

**One provenance qualification applies to R297’s statement about ten assignment pins.** The copied mission and brief expose six explicit digests, covering the coordinator record, checkpoint, both acceptance records, R296 audit, and R296 physical-sender report. All six matched. The two manuscripts and their two checkers also match the sibling audit manifest. The copied assignment text does not expose four additional dispatch-time digests against which to verify those files. This establishes the reviewed bytes and leaves that historical part of the ten-pin claim unconfirmed.

## Affine overlap and progressions

Let \(q\equiv1\pmod4\) be an odd prime power, \(Q=(\mathbb F_q^\times)^2\), \(G=\widehat Q\), \(n=(q-1)/2\), and \(m_0=n/\sqrt q\). Norms are counting norms. For \(x,y\in Q\), \(\chi_q(x-y)=\chi_q(1-y/x)\). The ordinary multiplier is therefore \(s(z)=\chi_q(1-z)\), with \(s(1)=0\) and \(s(z^{-1})=s(z)\). The ordinary localization permits off-diagonal nonedges on the negative side. With \(J\) the constant projection and \(Q_\pm=(I-J\pm K)/2\), its negative-sector defect is
\[
\Delta(f)=\langle f,(I+K)f\rangle=2\|Q_+f\|^2+\|Jf\|^2.
\]
Reversing the operator changes \(K\) to \(-K\). Choosing the negative sector of the ordinary operator gives \(I+K\).

**Translations.** For \(m=|B|>0\), put \(e=\mathbf1_B/\sqrt m\), \(e'=e_{B+t}\), \(\lambda=m/m_0\), and \(r=|(B+t)\setminus B|/m\). The entry estimate \(|K_{ij}|\le1/m_0\), proved below, gives
\(\|K(e'-e)\|_\infty\le2\lambda r/\sqrt m\). On the \(mr\) newly occupied sites, \(e'-e=1/\sqrt m\). Each translated residual has norm at most \(\sqrt{2\delta_\sigma}\), where \(\delta_\sigma=\langle e,(I-\sigma K)e\rangle\), because \(0\le I-\sigma K\le2I\). Subtract the residuals and restrict to those sites to obtain
\[
\delta_\sigma(B)\ge \frac r8(1-2\lambda r)_+^2.
\]
This works for either sign, including \(r=0\) and a vanishing positive part. It quantifies the existing translation-overlap restriction.

**All step orders.** Let \(A\) be a nonempty distinct-point progression of length \(m\le9m_0/8\) and step order \(L\ge m\).

| Case | Verified lower bound |
|---|---|
| \(m<8\) | Flatness gives \(\delta_\sigma(A)\ge1-m/m_0\), uniformly sufficient for large \(q\). This includes a singleton and a zero step of order one. |
| \(m\ge8,\ L\ge5m/4\) | Shift by \(\lfloor m/4\rfloor\) steps. There is no wraparound and \(1/8\le r\le1/4\). The translation bound gives \(49/16384>1/512\) for either sign. |
| \(m\ge8,\ m\le L<5m/4\) | The containing coset has \(L/m_0\le45/32\). Its ordinary coset bound below gives \(1+\kappa_C\ge19/96\). Eventually \(L/n\le1/16\), so the cone bound applied to **\(e_A\)** gives \(2\|Q_+e_A\|^2\ge(13/96)/(2+45/32)=13/327>1/512\). This includes a progression filling its entire period. |

Thus the uniform ordinary bound \(\Delta(e_A)\ge1/512\) passes. For the near-progression claim, suppose the upper size tolerance, symmetric-difference tolerance and unit nonnegative defect all tend to zero. Flatness forces \(\|f\|_1^2\ge(1-o(1))m_0\). Since \(|B|\le(1+o(1))m_0\), Cauchy–Schwarz gives \(\langle f,e_B\rangle\to1\). The symmetric-difference bound then gives \(\|e_B-e_A\|\to0\), contradicting the flat progression bound. This proves an existential fixed cone gap in a fixed window. The value \(1/512\) belongs to the flat progression. The translation variant needs fixed separation of its overlap fraction from both \(1/2\) and \(1\).

**Affine doubling and parity.** Write \(D_tf(j)=f(2j-t)\) and let \(P_\pm\) select the two *physical* parities \(j(-1)=\pm1\). Fourier inversion gives
\[
\widehat{D_tf}(y)=\sum_{x^2=y}\overline{t(x)}\,\widehat f(x),
\qquad \|D_t\|=\sqrt2.
\]
The coefficient is a sum over roots. Outside the square image it is zero. The fiber over \(1\) contains the zero-sign input \(1\) and belongs to the constant output. On a nonempty negative-output fiber the two roots \(x,-x\) have opposite signs, by
\[
s(x)s(-x)=\chi_q((1-x)(1+x))=s(x^2).
\]
For either \(\epsilon=\pm1\), the absolute root sum is bounded by \(2|F(x_+)|+|F(x_-)-\epsilon F(x_+)|\), where \(F=\widehat f\). Each positive root occurs once. Each unordered pair occurs twice in the full squared difference norm, and multiplication by \(j(-1)\) exchanges \(F(x)\) and \(F(-x)\). Hence
\[
\|Q_-D_tf\|\le2\|Q_+f\|+\sqrt2\min_\pm\|P_\pm f\|.
\]
Pairing the complementary output with \(h\) costs at most \(\sqrt2\|f\|\|(I-Q_-)h\|\). This proves the two-vector inequality for arbitrary complex \(f,h\), with the constant component included. In particular, if both relative defects vanish and the input’s relative minority-parity norm vanishes, the normalized pairing vanishes uniformly in \(t\).

For \(h=f\ne0\), set \(a_t=|\langle f,D_tf\rangle|/\|f\|^2\) and \(b_*=\min_\pm\|P_\pm f\|^2/\|f\|^2\). The two spectral error terms together cost at most \(2\sqrt{2\Delta(f)}/\|f\|\). Rearranging gives
\[
\frac{\Delta(f)}{\|f\|^2}\ge\frac18(a_t-\sqrt{2b_*})_+^2.
\]
This is size-free. Its quantitative premise is a positive margin for the directed return and **squared minority depth of the same vector**. Those statistics can differ substantially from the indicator statistics. Equation (5a) is the one-vector rearrangement of (4), with no independent payment added by the rearrangement.

**First failed step on reversal.** For \(s_\tau=\tau s\), the root law becomes \(s_\tau(x)s_\tau(-x)=\tau s_\tau(x^2)\). A negative output for \(\tau=-1\) has equal-sign roots when it has roots. The mixed-root estimate therefore fails at its first spectral step. There is an exact counterexample. In \(q=r^2\), the subfield \(H=\mathbb F_r^\times\) has \(d=r-1\) and \(s=+1\) except at \(1\). Its physical annihilator has size \((r+1)/2\), size ratio \(r/(r-1)\), entirely even parity, and \(a_0(e_B)=1\) at shift zero. Its ordinary and reversed defects are respectively \(2-1/d\) and \(1/d\). The proposed reverse lower bound is \(1/8\), strictly false for \(r>9\), with equality at \(r=9\). This probe includes the mark. The off-mark trajectory test below establishes a separate finite violation.

## Single cosets, uneven depths, and unions

For \(C=t+L\), put \(m=|L|\), \(H=L^\perp\), \(d=|H|=n/m\), and \(\lambda=m/m_0=\sqrt q/d\). The transform of \(e_C\) has modulus \(d^{-1/2}\) on \(H\) and vanishes elsewhere. Thus \(\kappa_C=\langle e_C,Ke_C\rangle=d^{-1}\sum_Hs\).

**Entry and parity counts.** Lift a character of \(Q\) to a full-field character \(\rho\). The unnormalized twisted sum on \(Q\) is half the sum of \(J(\rho,\chi_q)\) and \(J(\rho\chi_q,\chi_q)\). Nondegenerate Jacobi sums have modulus \(\sqrt q\) by the Gauss-sum identity. With characters extended by zero at zero, the exceptional sums are \(J(1,\chi_q)=-1\) and \(J(\chi_q,\chi_q)=-\chi_q(-1)=-1\). This gives \(|K_{ij}|\le\sqrt q/n\) and \(K_{ii}=-1/n\). Averaging character extensions from any subgroup to \(Q\) gives the same unnormalized \(\sqrt q\) bound on that subgroup, without an index factor.

Let \(P=\#\{x\in H:s(x)=1\}\). There is exactly one zero, so \(1+\kappa_C=(1+2P)/d\).

- For even \(d\), remove \(1,-1\). At most \(P\) of the remaining \(d/2-1\) root pairs contain a positive input. Every other pair has a distinct positive square output. Hence \(d/2-1\le2P\), giving \(1+\kappa_C\ge1/2\), including \(d=2\).
- For odd \(d\), squaring permutes \(H\), and \(H\sqcup(-H)\) has order \(2d\). Put \(P_2=\#\{x\ne1:s(x)=s(x^2)=1,\ x\in H\}\). Outside \(1\), the two positive sets differ at \(2(P-P_2)\) positions. The signed twist distinguishing \(H\) from \(-H\) therefore gives
  \[
  \sum_H(s(-x)-s(x))=2d-2+s(-1)-6P+4P_2\le\sqrt q.
  \]
  Consequently \(1+\kappa_C\ge(2-\lambda)/3+(1+s(-1)+4P_2)/(3d)\). The exceptional term is \(s(-1)=\chi_q(2)\). This also covers \(d=1\).

**Nonnegative depths and the sharp endpoint.** On \(C\), \(Q_+e_C\) is constant. For \(f\ge0\) supported in \(C\) and \(u=\langle f,e_C\rangle\), the projected constant and mean-zero parts are orthogonal. Thus \(2\|Q_+f\|^2\ge(1+\kappa_C-m/n)u^2\). Independently, \(\|f\|_1=\sqrt m\,u\) and flatness give \(2\|Q_+f\|^2\ge\|f\|^2-(\lambda+m/n)u^2\). Taking the intersection of the two linear bounds yields
\[
2\|Q_+f\|^2\ge
\frac{1+\kappa_C-m/n}{1+\kappa_C+\lambda}\,\|f\|^2.
\]
The numerator is exactly \(2P/d\). Since \(m/n\le\Lambda/\sqrt q\), the ratio has a uniform positive lower bound at large \(q\) for fixed \(\lambda\le\Lambda<2\), or for any fixed finite \(\Lambda\) when \(d\) is even.

For \(q=r^2,\ r\equiv1\pmod4\), take \(H\) to be the squares of the norm-one torus. Then \(d=(r+1)/2\) is odd. For \(x\ne1\) in \(H\), \((1-x)^{r-1}=-x^{-1}\) and \(x^d=1\), so \(s(x)=-1\). Here \(m=r-1\), \(\lambda=2r/(r+1)\uparrow2\), \(Q_+e_C=0\), and \(\Delta(e_C)=1/d\). Even the strict condition \(\lambda<2\) without a fixed margin fails to give uniformity. Arbitrarily large cosets are also outside the cone conclusion. On the whole physical group the constant probe has zero \(Q_+\) leakage.

**Two orders and the parallel exception.** Write \(k=m_0K\) entrywise. The mean of \(1+k\) on \(C^2\) is \(1+\kappa_C/\lambda\), at least \(1-1/(2\lambda)\) for even \(d\) and \((2\lambda-1)/(3\lambda)\) for odd \(d\). Both have a fixed margin for \(\lambda\ge1/2+\epsilon\). Deleting a fraction \(\rho\) of a coset loses at most \(4\rho m^2\) from its ordered-pair sum.

If \(|C_1\cup C_2|\sim m_0\) and its mean deficit tends to zero, nonnegativity of \(1+k\) forces \(m_1/m_0,m_2/m_0\to1/2\). It also forces the cross pairing to tend to \(-1/2\). But Fourier-support intersection gives
\[
|\langle e_{C_1},Ke_{C_2}\rangle|
\le\frac{|L_1\cap L_2|}{\sqrt{m_1m_2}}.
\]
For different orders the right side tends to zero. Otherwise both integer indices over the intersection stay bounded on a subsequence and their ratio tends to one, forcing equality of the orders. This proves a uniform gap in some fixed near-critical window. For a bounded number of cosets the same reasoning gives bounded indices over a common intersection for the positive limiting-size pieces. Discarded pieces occupy \(o(m_0)\) sites. That structural conclusion alone gives no all-field gap for three or more cosets.

For two distinct parallel cosets at critical total size, the Fourier weight of the normalized union is \(|1+\xi|^2/(2d)\), where \(\xi\) is the difference character on \(H\). Positive signs have fixed density. Vanishing defect forces equal limiting coefficients for a nonnegative two-coset combination and concentrates the positive signs at phase \(-1\). Growing character order cannot put fixed density in arbitrarily short arcs. At fixed order, the root law on phase \(1\) forces \(\xi(-1)=-1\), and on a primitive phase it excludes every even order at least six. At order two the required profile gives \(d^{-1}\sum_Hs\xi\to-1\), violating the twisted bound \(\sqrt q/d\to1/2\). The surviving necessary pattern has order four, \(d\equiv4\pmod8\), and positive signs on phase \(-1\) with negative signs elsewhere up to \(o(d)\) exceptions. Its realization or exclusion by genuine critical fields remains open here.

On a near-critical union with a proved rectangular gap \(d_B\), \(\Delta(e_B)=1-\lambda_B+\lambda_Bd_B\), where \(\lambda_B=|B|/m_0\), and the constant mass is \(o(1)\). A unit nonnegative depth either lies close to \(e_B\) or loses a fixed amount in \(\|f\|_1/\sqrt{|B|}\). Projection continuity handles the first case and flatness the second after shrinking the size window. This verifies the uneven-depth extension precisely on the unions for which a flat gap was obtained.

## What reaches the original receiver

On the genuine ordinary primes take \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and the two original zero-start midpoint orbits with unit mark and bulk floors \(0,1/(nT)\). Qualification fixes the energy constants and \(\eta,\varepsilon>0\), requires \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\), \(H=\|g\|\ge\varepsilon N\), and nonpositive interior cold visits on \(S=\{g>0\}\). With \(\theta=\eta(b-a)/\sqrt n\) and \(\Omega\) the strictly interior warm positive occupation,
\[
g=[-x_b-|x_a|-\Omega-\theta]_+,\qquad g_0=0.
\]
On \(S\), the actual displacement satisfies \(U=A_b^0-A_a^0=g+\theta+\Omega+[x_a]_+\). Hence for \(D=B\cap S\), \(f=\mathbf1_DU\ge\mathbf1_Dg\). A decision-scale hinge restriction supplies \(\|f\|\ge c_1N\); the full displacement has \(\|U\|=O(N)\).

The endpoint relation \(Q_+A_t^0=Q_+(x_{t+1}-x_t)\) gives speed costs \(O(T^{-1/8})\) at \(a\) and \(O(N^{-1})\) at \(b\). The respective constant components cost \(O(1+T^{1/16})\) and \(O(1)\). Thus \(\|(I+K)U\|=o(N)\). Splitting the actual displacement gives the signed identity
\[
-\langle Kf,\mathbf1_{D^c}U\rangle
=\Delta(f)-\langle f,(I+K)U\rangle .
\]
The identity is algebraic. A proved cone gap or a fixed weighted affine margin turns it into the quantitative lower bound \(c\|f\|^2-o(N^2)\). The exterior includes other receivers and may include sites of \(B\setminus S\).

The aperture and price signs also check. Qualification gives \(\theta\sqrt{|S|}\le\|x_b\|\), so \(|D|=O_\eta(T^{3/2})\) and \(\|Kf\|_\infty\ll_\eta T^{-3/4}\|f\|\), even for the size-free affine test. Sites with \(|U|>L/\sqrt T\) have first norm \(O(T/L)\). At the low end, a jointly selected backward lag of length at most \(\ell\asymp c_2^{4/5}\sqrt T\) gives approximation error \(O(\sqrt\ell)\) and a reference first norm \(O(\sqrt n\,c_2^{-1/5})\). Clipping at height \(O(c_2/T)\) costs \(O(c_2^{2/5}N)\) in counting norm. Small fixed \(c_2\) and large fixed \(L\) therefore preserve a fixed exterior margin.

For the displacement, the copied compensation identity gives \(\widetilde\psi=\psi-C_\pi+u_H\) with normalized counting error \(O_\eta(M^{-1})\) in the fixed-\(M\) prime limsup. The field becomes \(Y+KC_\pi-Ku_H\), so the price becomes **\(\pi+KC_\pi-Ku_H\)**. Restriction and contraction cost \(O_\eta(N^2/M)+o_M(N^2)\) in the pairing. The terminal factor \(A_b^0\) has its own exterior identity. Substituting this compensated displacement for that terminal exterior would require another estimate.

## Replay evidence

I ran all five R297 replay invocations from the isolate with `/Users/lyuyuwei/Paley/.venv/bin/python -B` and single-threaded numerical libraries. All exited successfully.

| Evidence | Fresh result |
|---|---|
| Affine script, default | 8,600 pullback coefficients, 378 overlap inequalities, 112 progression gaps, and strict reverse-comb violations at \(r=13,41,103\). The 1024-bit Arb model checks use additive tolerance \(10^{-50}\) where specified. |
| Coset script, default | 30 prime-field and 43 square-field subgroups, 7,648 integer doubling identities, the odd twisted counts, and exact subfield and half-torus signs at \(r=13,41,101\). Two mixed-coset cross bounds and four artificial uneven-depth bounds passed with Arb. |
| Independent small-field enumeration | Using a direct spatial cosine kernel at \(q=5,9,13,17,25\), all 4,431 nonempty sets passed 103,248 translation-sign instances and 51,624 affine-shift instances at 320 bits with additive tolerance \(10^{-75}\). This includes singletons, entire grids and invariant shifts. A separate direct-projector check passed 630 complex two-vector tests with tolerance \(10^{-70}\). |
| Affine script, `--receiver` | All eight reported depth rows reproduced. At \(p=1032193\) ordinary, \(\max_t a_t=0.026059498\), \(b_*=0.496670488\), and \(\Delta/\|f\|^2=0.990524564\). The lower bound from (5a) is zero. At \(317^2\) reversed the weighted return \(1.000418364\) is compatible with \(\|D_t\|=\sqrt2\). |
| True reverse-square interval script | At \(103^2\), \(n=5304,\ T=18,\ a=4,\ b=72\), the 2048-bit two-orbit replay resolved all off-mark hinge signs. It found 57 receivers and \(H/N=1.25736713042\) to the digits shown. At \(t=306\), \(b_*=0.000718378691114\), \(a_t=0.991842814128\), reversed defect \(0.0309764310092\), and proposed reverse RHS \(0.113749768696\). The enclosures are strictly disjoint. |
| Coset script, `--forward-square 1009 3167` | The ordinary hinge had 158 rows and \(H/N=0.00198702039527\) at \(1009^2\). At \(3167^2\), \(T=172\), \(E_b/\sqrt T=2.32243883294\), and the hinge was empty. |

The interval violation genuinely depends on which vector is tested. At \(103^2\) reversed, the flat receiver indicator has defect \(0.131174310\) against RHS \(0.033813329\); its actual weighted depth violates the proposed reverse inequality. The same distinction occurs at \(317^2\). At \(1009^2\) reversed both probes violate it.

**Four-way trajectory comparison.** Each entry below is freshly computed binary64 \(H/N\), followed by the number of off-mark receivers. The parameter is \(\eta=1/200\). The largest ordinary prime is an additional hinge replay from the frozen routines. Its row was absent from the four-way JSONL archive.

| Prime \(p\) / square base \(r\) | Ordinary prime | Reversed prime | Ordinary \(r^2\) | Reversed \(r^2\) |
|---|---:|---:|---:|---:|
| \(10009/103\) | 0.065351 (186) | 0.067690 (185) | 0.047050 (124) | 1.257367 (57) |
| \(100049/317\) | 0.025972 (654) | 0.026912 (602) | 0.020382 (384) | 1.295066 (190) |
| \(1032193/1009\) | 0.001705 (150) | 0.001991 (146) | 0.001987 (158) | 1.318108 (504) |
| \(10000121/3167\) | 0 (0) | 0 (0) | 0 (0) | 1.338116 (1,583) |

I recomputed the priced row statistic for the first twelve entries and independently reconstructed it for the largest reverse square. At \(M=16,\delta=1/2\), all four reverse squares had zero closed bad mass and no positive interior cold visit on their receiving rows. At \(3167^2\) reversed, all 1,583 off-mark comb sites were receivers, the minimum \(Y-\pi-g/2\) on them was \(0.0603868\), and \(\|\mathbf1_S(Y-g-\pi)\|/N=0.000516545186394\). The centered hinge power shares were \(0.9993589832\) on subfield frequencies and \(0.0003157566\) on bank frequencies. These are hinge statistics. The signed bank work in R287 uses a different probe. Normalized depth statistics are undefined on the three empty hinges.

## Comparison with R296 and original R287 (7)

R296’s general gain comes from the **counting norm of the actual common-sender row error**. For \(v=g/H\), \(\psi=a_{\rm keep}U\), \(Y=-K\psi\), and the original full signed price \(\pi\), the closed set is \(B_\delta=\{i\in S:Y_i\le\pi_i+(1-\delta)g_i\}\). The counting estimate gives
\[
\delta^2H^2\sum_{B_\delta}v_i^2\le\|\mathbf1_S(Y-g-\pi)\|^2,\qquad
\limsup_p\sum_{B_\delta}v_i^2\ll_\eta(\delta\varepsilon M)^{-2}.
\]
The complementary receiver substitution remains \(O_{\eta,\varepsilon}(M^{-1}+1/\log(2+M))\). Both apply on exceptional primes. R297 changes neither rate.

The independent R296 lower criterion couples \(J_d=\sum_i\min(v_i^2,v_{i+d}^2)\) to translated Fourier energy \(D_{d,\mathcal F}\) of the **same masked sender**. Its lower bound is \(\tfrac12[J_d-D_{d,\mathcal F}/(4(1-\delta)^2H^2)]_+\) under the original packet-size condition. Fully retained middle–middle receivers already force energy on the input side of that inequality. A uniform positive margin needs sufficient overlap incident to deeper rows and sufficiently small remaining translated energy. The R297 affine test uses \(f=\mathbf1_DU\) and a doubling pullback. It supplies no such margin for \((v,\psi)\).

The R296 rational checker reproduced 3,456 donor identities and 24 forced rectangle cancellations. Its interval replay at \(p=53,97,181\) gave closed masses \(1,0,1\) before keep and passed all \(25,47,89\) respective shift identities. At \(p=1032193\), the original orbit replay gave 150 fully retained middle receivers, zero closed bad rows at \(M=4,16,64\), and largest nonzero-shift overlap \(0.08595584572\) at \(d=96514\). The normalized translated cost remained above \(20{,}498\) after any 37 mode removals. The early lag block is empty there, so this prime tests the physical statistic without providing a full-window signed replay.

Finally, the original R287 crossing checker reproduced **all eight frozen JSONL records byte for byte**. Its outstanding estimate is
\[
\limsup_{M\to\infty}\limsup_{p\to\infty\ {\rm qualifying}}
\frac{\big[U_{\mathcal R}-V_{\mathcal R}
+\int_{\mathcal C}b_{d(y)}(y)\,dy-P_M^*\big]_+}{N}=0.
\]
The inner limit is at sufficiently large fixed \(M\). The two crossing orientations use the original height-sorted matches, including zero-height partners. The quotient debit is signed, and the single restored price \(P_M^*=\sum_Sv_i\pi_i\) includes the timed warm debit, clipped prefix and signed deep rectangle. On exceptional primes the transferred leading expression retains \(+e_J[\tau]-\langle g_-,x_b-x_a\rangle+\langle v,K(aP_\Lambda U)\rangle\), with the full original mask in the projected correction. R295’s crowded, low-loss recent work and the persistent minority comparison against pooled credit both remain unpaid.

On the reverse square, the R287 inference from positive signs at an original and a doubled frequency to a positive half-period shift changes sign. The priced height score and the inherited activity, pre-\(3T\) drift, and first-rectangle premises were not verified there. The finite decision-scale hinges and the rigorous reverse-affine counterexample establish their respective control results. They settle neither reverse-square (7) nor asymptotic hinge nondecay.

**Decision.** Carry forward the affine and single-coset results with the stated sign, size, parity, and receiver hypotheses. R297’s additional evidence is the strict outward-interval violation on one true reversed trajectory. The general first gate, cofinal qualification, and original (7) remain open. The frozen coordinator record lists the finite-field cold-energy question \(E_b=O(\sqrt T)\) next, before general receivers. This audit establishes no R297 acceptance or dispatch chronology.
