# R300 · A fixed fraction of the original R287 hinge

Codex investigator report for `cand:delayed-window-negative-tail`. Assignment exported from round 299, record SHA-256 `7c30f59870afa4dea46b8457ed9b860b368343eb6dc8e5d0bfcb7f83a4c01803`. The listed workflow and research pins match this checkout. The R299 hold is preserved. This report is a worker assessment.

## Finite comparison on the four genuine sides

Let \(q\) be the field order, \(n=(q-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=N_T=T^{1/4}\), \(G=\log(2+T)\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\). Write \(J\) for the constant-mode projector in the receiver comparison. The multiplier on the cyclic grid of squares is \(s_\tau(\xi)=\tau\chi_q(1-g_*^{2\xi})\) with \(\tau=+1\) ordinary or \(-1\) reversed. The real convolution is the inverse Fourier transform of this even symbol acting on the transformed row. The prime routine tests square membership in \(\mathbb F_p\). The square routine uses \(\mathbb F_r[\sqrt d]\) with \(d\) a nonsquare, a primitive generator, and the Legendre symbol of the field norm of \(1-g_*^{2\xi}\). Reversal acts on the multiplier before evolving either orbit.

The cold and warm updates start at zero and send \(x\) to \((x+K_\tau\sqrt{x^2+4w})/2\), with unit marked weight and bulk weights \(0\) and \(1/(nT)\), respectively. For the positive warm factor \(c_t\) set \(\Omega=\sum_{a<t<b}c_t\) and \(\theta=\eta(b-a)/\sqrt n\). Off the mark use \(g=[-x_b-|x_a|-\Omega-\theta]_+\), with \(g(0)=0\), \(H=\|g\|_2\), \(S=\{g>0\}\). Write \(U=A_b^0-A_a^0\) for the cold negative-factor displacement. For \(f=\mathbf1_SU\) the centered R299 score is \(z=2\|Q_{+,\tau} f\|^2/\|f\|^2\), \(Q_{+,\tau}=(I-J+K_\tau)/2\). This score uses the full counting norm.

The common finite test fixes \(\eta=1/200\), \(1/2\le E/\sqrt T\le3\) for \(E=\|x_b\|^2\), \(H/N\ge .01\), and the R299 depth floor \(\|f\|/N\ge .01\). Each of the twelve nonempty receivers has zero strictly interior positive cold visits. The last numerical column is the R296 masked-sender discrepancy \(\|\mathbf1_S(Y-g-\pi)\|/H\) at \(M=16\), quoted from the pinned binary64 row archive. Its bad-row squared mass fraction \(b_{1/2}\) is zero in all twelve cells.

| Field and side | \(T\) | Sites | \(E/\sqrt T\) | \(H/N\) | \(\|f\|/N\) | Centered \(z\) | R296 discrepancy | Common test |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 10009 ordinary | 18 | 186 | 1.287536 | .065351 | .181777 | .701293 | 1.14747 | pass |
| \(103^2\) reverse | 18 | 57 | 2.998657 | 1.257367 | 1.288198 | .021172 | .01683 | pass |
| 10009 reverse | 18 | 185 | 1.287536 | .067690 | .184419 | .674479 | 1.12715 | pass |
| \(103^2\) ordinary | 18 | 124 | 2.998657 | .047050 | .136027 | .798418 | 1.38461 | pass |
| 100049 ordinary | 37 | 654 | .928831 | .025972 | .096755 | .837529 | 1.46224 | pass |
| \(317^2\) reverse | 37 | 190 | 2.725815 | 1.295066 | 1.315284 | .006944 | .00635 | pass |
| 100049 reverse | 37 | 602 | .928831 | .026912 | .094242 | .836968 | 1.32223 | pass |
| \(317^2\) ordinary | 37 | 384 | 2.725815 | .020382 | .073655 | .864839 | 1.47029 | pass |
| 1032193 ordinary | 81 | 150 | .627323 | .001705 | .014784 | .990237 | 2.19556 | hinge below floor |
| \(1009^2\) reverse | 80 | 504 | 2.473225 | 1.318108 | 1.335537 | .002042 | .00109 | pass |
| 1032193 reverse | 81 | 146 | .627323 | .001991 | .014741 | .996382 | 1.80082 | hinge below floor |
| \(1009^2\) ordinary | 80 | 158 | 2.473225 | .001987 | .015260 | .988863 | 2.07444 | hinge below floor |

Only the first two scales pass the common test in all four cells. With the separate archived window \([1/2,1]\) and hinge floor \(.001N\), the two larger primes on both sides meet those cuts. The smaller prime and all the squares exceed the energy ceiling. The quarter separates the reverse square from the other three full receivers at each scale. Quoted interval evidence at the smallest scale gives \(.7012932<z_{10009,+}<.7012933\), \(.0211724<z_{103^2,-}<.0211725\), and \(z>1/2\) for every nonzero vector supported on the 186 ordinary receiver sites. [R299 independent audit](gpt-independent-audit-299.md) · [R296 row archive](../coordination/drafts/round-296-square-order-control.jsonl)

**Original priced score in this table: undefined in all twelve cells.** The R287 lag count \(\ell=\lfloor a/G\rfloor\) is respectively 1, 1, and 2 on both sides of each scale. Thus \([1,\lfloor\ell/4\rfloor]\) has no members and its mean has no value. The adaptive matched heights and full priced statistic cannot be formed with the original blocks here. The reverse controls also lack the ordinary parity transfer below, and the original theorem has prime ordinary scope. No cell certifies asymptotic activity, drift, or the first signed rectangle. The table does not assign a value of zero to an undefined score.

## The first signed transfer that fails on reverse squares

For \(\xi\ne0,n/2\), write \(x=g_*^{2\xi}\). Multiplicativity gives
\[
s_\tau(\xi+n/2)s_\tau(\xi)=\chi_q((1+x)(1-x))=\tau s_\tau(2\xi).
\]
On a run with \(s_\tau(k)=s_\tau(2k)=+1\), the shifted multiplier is exactly \(\tau\). R286's unconditioned low moments can vanish on either actual positive run. The first failed implication in the ordinary R287 parity argument is that \(k+n/2\) is also positive and hence every negative-sector adjoint annihilates that frequency. On reverse squares it is negative. The parity frequency itself has \(s_-(n/2)=-\chi_{r^2}(2)=-1\). The shifted-mode distinction uses the side identity and applies also on a reverse prime whenever such a run exists.

**Reproduced.** The R296 integer test checks the identity for *every* nondegenerate frequency of the three squares. The first eligible units in its ordering have \((r,k,\lfloor\sqrt{\log_2(r^2)}\rfloor)=(103,59,3),(317,169,4),(1009,23,4)\). Each whole recorded run is positive on the reversed symbol, with \(s_-(k+n/2)=-1\). On those exact fields take the real row \(w_i=(-1)^i\cos(2\pi ki/n)\). Both Fourier modes of \(w\) have negative reversed sign, so \(K_- w=-w\). Expanding the cosine and the indicator of a parity class in characters gives
\[
 \sum_i w_i e^{2\pi\mathrm i ki/n}=0,\qquad
 \sum_{i\equiv c\ (2)} w_i e^{2\pi\mathrm i ki/n}=(-1)^c n/4 .
\]
Here \(k\) is a unit and \(n>4\), so the unwanted characters sum to zero. The companion also checks these moments and the real inverse-transform image in binary64. This is an exact counterexample to the *inference for negative-sector vectors*. The actual physical compensated adjoint \(w'\) could have a zero coefficient at this mode. Neither a nonzero coefficient for \(w'\) nor a violation of the signed crossing inequality follows. Ordinary squares retain the positive-side identity.

The R272 norm-activity diagnostic was reproduced in binary64, with frozen terminal slope, soft mark and minus on ties. In increasing scale order, \((b-a-1)\|\delta_b-((I+C_b^{\rm lin})/2)^T\delta_{3T}\|/N\) is \((.353465,.257019,.183255)\) on the reverse squares and \((.376088,.277656,.183885)\) on the ordinary primes. These are six finite measurements. The matching signed activity, pre-\(3T\) drift and signed first rectangle were unevaluated on the four-way cells. The common energy, hinge, visits, depths and centered scores above were reproduced in binary64. The small interval certificates and masked-sender columns were quoted. [R296 transfer audit and witness](../coordination/drafts/round-296-square-control-transfer-audit.md) · [R299 audit](gpt-independent-audit-299.md)

## Replay of the priced prime controls

**Reproduced byte for byte.** The 1024-bit Arb R287 checker rebuilt all eight adaptive allocations, including the primary pairs and both marginals, and matched the pinned interval archive (SHA-256 `acc8938b6b37e95779ced21da87b3b82841bb9857d13eca674c7903ce24fa956`). Below are rounded counting units. \(I_{\mathcal C}=\int_{\mathcal C} b_{d(y)}(y)\,dy\), \(Z_{287}=U_{\mathcal R}-V_{\mathcal R}+I_{\mathcal C}\). A displayed \(\simeq0\) denotes an enclosure around zero at the precision shown.

| \(p,M\) | Timing, spatial cut | \(U_{\mathcal R}\) | \(V_{\mathcal R}\) | \(I_{\mathcal C}\) | \(Z_{287}\) | \(P_M^*\) | \(Z_{287}-P_M^*\) |
|---|---|---:|---:|---:|---:|---:|---:|
| 53, 4 | main, level | .264696 | .031842 | 0 | .232854 | .309438 | −.076584 |
| 53, 4 | main, pair control | .113005 | .077899 | −.004918 | .030187 | .309438 | −.279251 |
| 97, 2 | main, level | .456685 | .302053 | 0 | .154633 | .011018 | +.143615 |
| 97, 2 | main, pair control | .659031 | .677166 | \(\simeq0\) | −.018135 | .011018 | −.029153 |
| 181, 2 | main, level | .115705 | .107220 | −.001271 | .007214 | .289455 | −.282241 |
| 181, 2 | main, pair control | .091885 | .105158 | +.000090 | −.013184 | .289455 | −.302639 |
| 181, 2 | auxiliary, level | \(\simeq0\) | 0 | \(\simeq0\) | \(\simeq0\) | .289455 | −.289455 |
| 181, 2 | auxiliary, pair control | 0 | \(\simeq0\) | \(\simeq0\) | \(\simeq0\) | .289455 | −.289455 |

These are the true paired scores of the archived **finite allocations** on genuine ordinary orbits. At 53 and 181 the hinge threshold parameter is \(119/1000\), at 97 it is \(1/200\). The main prefix and early/late lag sets are \((1,\{1\},\{1\})\) at 53 and \((2,\{1\},\{2\})\) at 97 and 181. The auxiliary timing uses \((9,\{1,2\},\{6,7,8\})\). The pair control also changes the spatial cut. These archived finite choices supply no eventual qualification. For example, 97 has positive priced excess on the main level cut and negative excess on the pair control. [R287 independent audit](gpt-independent-audit-287.md) · [Interval records](paley-287-signed-high-component-crossings-interval.jsonl)

## What the original comparison forces

Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\). At sufficiently large fixed \(M\), let \(\mathcal P_M\) denote the original decision family of ordinary primes \(p\equiv1\pmod4\), allowing any actual dependence of admissibility on \(M\). All family-level premises are imposed along the family in question. Use the cold and warm trajectories above, \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\), \(H\ge\varepsilon N\), and the original clipped R283 mask, lift, coefficient and displacement cuts. The first-tail interpretation retains the R272 activity or matched smooth signed activity, pre-\(3T\) drift and the true signed first-rectangle adjoint prefix with its matching payments. Both exterior Schur legs, both Gram cuts, the marked linear and quadratic terms and signed baseline are inherited. No R299 depth threshold is added to this family.

The positive and negative marginals are those of \(w'=R_{J'}D_f\) in the R287 notation. The adaptive Fejér centers, split bins, height sort and original tie break match all their masses, including partners at height zero. On \(\mathcal R\) both gross crossing integrals use those same pairs. On \(\mathcal C\) the signed quotient mean uses the divisor selected by the original cut. The exchange of the full retained net for \(Z_{287}\) costs \(O(N/G)\). Subtract once the whole \(P_M^*=\sum_{i\in S}(g_i/H)\pi_i\), including the strict timed warm debit, forward-mean and cold-depth gates, clipped prefix, signed deep rectangle, and receivers with nonpositive Schur field. If expressed in R296 masked-sender coordinates the leading expression on exceptional primes is
\[
 \langle v,Y\rangle-P_M^*
   +e_J[\tau]-\langle g_-,x_b-x_a\rangle
   +\langle v,K(a_{\rm mask}P_\Lambda U)\rangle .
\]
The residual bank uses the trimmed \(\tau\) and its Gram term is evaluated at the original full-input sites. The sector correction keeps its sign and the projected term keeps the full mask. No density deletion of exceptional qualifiers enters the argument. [Original R287 donor comparison](gpt-signed-high-component-crossings-287.md) · [Exceptional-prime transfer](gpt-independent-audit-296.md)

Put \(R_{p,M}=(Z_{287}-P_M^*-H)/N\), \(h_p=H/N\), \(e_M=M^{-1}+1/\log(2+M)\). The audited two-sided comparison gives a constant \(C\), depending at most on the fixed class parameters, with
\[
 \limsup_{p\to\infty,\ p\in\mathcal P_M}|R_{p,M}|\le C e_M
 \qquad(M\ge M_0).
\]
In particular, on any cofinal such family, for every \(t>0\) all sufficiently large qualifying primes at that fixed \(M\) satisfy \(|R_{p,M}|\le C e_M+t\). The threshold prime can depend on \(M,t\). The exact normalized quantity in the question is
\[
 D_{p,M}(\kappa)=R_{p,M}+\kappa h_p,\qquad
 \varepsilon\le h_p\le\sqrt{C_*}.
\]
The upper bound follows from \(0\le g_i\le|x_b(i)|\). For every fixed \(\kappa>0\) and each cofinal fiber,
\[
 \liminf_{p\in\mathcal P_M,\ p\to\infty} D_{p,M}(\kappa)
       \ge \kappa\varepsilon-Ce_M,\qquad
 \left|\limsup_{p\in\mathcal P_M,\ p\to\infty}D_{p,M}(\kappa)
       -\kappa\limsup_{p\in\mathcal P_M,\ p\to\infty}h_p\right|
       \le Ce_M .
\]
Thus even a proposed upper allowance \(C' e_M\), uniform in \(M\), is impossible on a cofinal fiber whenever \((C+C')e_M<\kappa\varepsilon\). Equivalently the relative error in replacing the priced excess by *all* of \(H\) has prime limsup at most \(Ce_M/\varepsilon\). The authorized error cannot absorb a fixed fractional saving.

Use the extended-real tail convention \(L_M(F)=\inf_X\sup\{F(p):p\in\mathcal P_M,\ p\ge X\}\), \(\sup\varnothing=-\infty\), for the signed target. An empty or finite fiber has \(L_M=-\infty\), equivalently every eventual upper inequality there is vacuous. If an unbounded sequence \(M_j\to\infty\) has cofinal prime fibers, the requested outer limsup is at least \(\kappa\varepsilon>0\). The primes may differ between fibers. Conversely, if all sufficiently large \(M\) have only finite fibers, the signed outer limsup is \(-\infty\) and the inequality holds vacuously for every \(\kappa>0\). This yields an equivalence for the *existence* of the proposed gain under this convention. For an \(M\)-independent class it reduces to finiteness of that class. One exceptional fixed \(M\) does not determine the outer limit. Finite fibers need no common last prime, and taking one \(p_j\) per \(M_j\) cannot establish a cofinal inner limit. A nonnegative positive-part formulation may express vacuity as zero by taking tail suprema in \([0,\infty]\). Neither convention assigns a physical value to an undefined score.

## Can an independent upper estimate exclude the family?

Take just \(D=S\), \(f=\mathbf1_SU\), \(h=\mathbf1_{S^c}U\), \(F=\|f\|\), and \(W=-\langle Kf,h\rangle\). On \(S\) one has \(U_i=g_i+\theta+\Omega_i+[x_a(i)]_+\), hence \(F\ge H\). The full receiver therefore meets the depth floor with \(c_1=\varepsilon\) on every original decision orbit. Disjoint support gives the exact identity
\[
 W= 2\|Q_+ f\|^2+\|Jf\|^2-\langle f,(I+K)U\rangle .
\]
On the qualifying ordinary class the inherited endpoint phase gives \(\|(I+K)U\|=o(N)\) and \(F=O(N)\). If the R299 quarter-gap held even just on this full receiver, it would force \(W-\|Jf\|^2\ge F^2/4-o(N^2)\). Its general-parameter version remains open. R299 proves the gap eventually when \(C_*<6\sqrt2\,\eta^2\). Even there the exterior work has a **lower** bound in units of \(N^2\).

A sufficient independent upper estimate for exclusion would be \(W-\|Jf\|^2\le(1/4-\delta)F^2+o(N^2)\) with a fixed \(\delta>0\), together with the full-receiver gap on that same class. The margin \(\delta F^2\ge\delta\varepsilon^2 N^2\) would contradict qualification. This would close the decision branch directly, requiring no conversion of an exterior energy into an R287 price. Test the elementary upper bound \(W\le B=\|\mathbf1_{S^c}Kf\|\,\|h\|\) before using it in this argument. The entries below are new binary64 evaluations on the same twelve trajectories. Each cell gives \(((W-\|Jf\|^2)/F^2,\ (B-\|Jf\|^2)/F^2)\).

| \(p,r\) | Ordinary prime | Reverse square | Reverse prime | Ordinary square |
|---|---:|---:|---:|---:|
| 10009, 103 | .5734, 1.3655 | .0152, .0401 | .5507, 1.3541 | .7014, 1.8948 |
| 100049, 317 | .7766, 2.3468 | .0060, .0191 | .7716, 2.3891 | .8067, 2.9415 |
| 1032193, 1009 | .9538, 11.9735 | .0019, .0084 | .9599, 11.9639 | .9485, 11.8819 |

On the first two ordinary cells even the actual centered work exceeds \(F^2/4\). The unsigned product leaves a larger gap to the required upper bound. The intermediate ordinary cell misses the common hinge threshold as recorded above. These readings rule out the proposed *finite* upper-margin discriminator on those ordinary controls. They do not disprove an eventual upper estimate on a fully qualifying family. The calculation stops at the missing uniform upper margin and, for general parameters, the unproved uniform receiver gap. There is also no signed transfer from \(W\) to the crossing and quotient net at scale \(N\).

For the R296 probe \(Y=-K(a_{\rm keep}U)\), the measured deficit concerns \(Y-g-\pi\) only on receiver rows. In particular \(b_{1/2}=0\) means every positive-hinge row has \(Y_i-\pi_i>g_i/2\). Its sign favors an excess. Neither a small row discrepancy nor a small bad-row mass upper-bounds the complete corrected priced score by \((1-\kappa)H\). R298's all-field energy envelope \(E_{4T}\le4T+4+8T/(\sqrt q+1)\) allows critical-energy decision trajectories and supplies no such signed estimate. [R296 independent audit](gpt-independent-audit-296.md) · [R298 independent audit](gpt-independent-audit-298.md) · [R299 exterior identity](gpt-independent-audit-299.md)

Replay from the repository root:

~~~sh
.venv/bin/python -B research/paley-300-signed-payment.py
~~~

## Verdict

**Every fixed \(\kappa>0\) fails on cofinal qualifying prime fibers at arbitrarily large fixed \(M\).** Their outer limsup is at least \(\kappa\varepsilon\). An independent proof of the proposed upper estimate would therefore exclude such fibers. Their existence or exclusion remains open. The finite parity witness stops the ordinary R287 parity transfer on reverse squares, and the exterior and masked-sender tests supply no fixed signed payment. No decision branch is closed.
