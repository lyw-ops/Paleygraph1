# Independent audit of Paley R299

**The finite quarter-gap discrimination reproduces. The eventual ordinary-prime proposition remains open. R299 pays no fixed fraction of original R287 (7).**

R299 uses R297’s physical probe \(f=\mathbf1_D(A_b^0-A_a^0)\), with the same unequal receiver depths and underlying trajectory assumptions. Its question is stronger in two respects. It asks for a **centered** gap of \(1/4\), and it asks for that gap on **every** decision-scale receiver restriction, without a coset, progression, parity, or affine-return hypothesis.

The strongest new result is finite and applies to all subsets at once. On the exact 186-site ordinary receiver at \(p=10009\), I independently verified \(B_S-\tfrac12 I\succ0\), where \(B_S=(I-J+K)_{S,S}\). At \(103^2\) reversed, the exact qualified full receiver has score below \(0.021173\). R297’s uncentered defect below \(0.031\) already implied failure of the centered quarter on that vector. R299 adds its centered value, exact qualification checks, and a four-way comparison through the first live separation.

## Frozen scope and reconstruction

All **634 distinct paths** matched the sibling `audit-frozen.json` before and after replay. The isolate contained exactly those files. All **613 paths** in the R298 audit manifest retained their recorded bytes. The R299 companion’s 22 input checks also passed.

I ran both frozen R299 companions and independently reconstructed the physical calculation. I classified \(1-z\) by direct square membership around each multiplicative cycle. All **11,150,716 symbol entries** matched across the eight field orders. For side \(\tau\), the convolution multiplier is \(\tau\chi_q(1-z)\), with zero at \(z=1\). Thus
\[
Q_+=\frac{I-J+K}{2},\qquad
z(f)=\frac{2\|Q_+f\|^2}{\|f\|^2}
=1+\frac{\langle f,Kf\rangle}{\|f\|^2}
-\frac{|\sum_i f_i|^2}{n\|f\|^2}.
\]
The denominator is the full counting mass. I checked the positive-frequency sum against the spatial quadratic form using the sign of each cell.

The independent replay evolved the zero-start cold and warm midpoint maps with unit marked floor and respective off-mark floors \(0\) and \(1/(nT)\). It used \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), and \(b=4T\). I accumulated warm occupation only at \(a<s<b\), tested cold visits on that same open interval, and deleted the mark from the hinge. With \(\theta=\eta(b-a)/\sqrt n\),
\[
g=[-x_b-|x_a|-\Omega-\theta]_+,\qquad
U=A_b^0-A_a^0,\qquad
U_i=g_i+\theta+\Omega_i+[x_a(i)]_+\quad(i\in S).
\]
The two expressions for the receiver depth agreed. The independent implementation used cosine transforms on the even trajectories. For the largest square it used the coprime grid \(3168\times1583\), with the same multiplier in Chinese-remainder coordinates. That run reached \(b=688\) on both sides. I stopped a redundant one-dimensional run of that square after the factored replay finished.

## Terminal four-way controls

Here \(\eta=1/200\), \(D=S\), \(E=\|x_b\|^2\), \(F=\|f\|\), and \(j=\|Jf\|^2/F^2\). The common finite test uses \(1/2\le E/\sqrt T\le3\), \(H/N\ge0.01\), \(F/N\ge0.01\), and zero strictly interior positive cold visits on \(S\). Every nonempty row below had zero such visits. On the controls, qualification means the corresponding finite test for that field and side.

| Field, side | \(T\) | \(|S|\) | \(E/\sqrt T\) | \(H/N\) | \(F/N\) | \(j\) | \(z\) | \(z-1/4\) | Finite test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10009 ordinary | 18 | 186 | 1.287536 | .065351 | .181777 | .035237 | .701293 | +.451293 | Pass |
| \(103^2\) reversed | 18 | 57 | 2.998657 | 1.257367 | 1.288198 | .009804 | .021172 | −.228828 | Pass |
| 10009 reversed | 18 | 185 | 1.287536 | .067690 | .184419 | .035060 | .674479 | +.424479 | Pass |
| \(103^2\) ordinary | 18 | 124 | 2.998657 | .047050 | .136027 | .022312 | .798418 | +.548418 | Pass |
| 100049 ordinary | 37 | 654 | .928831 | .025972 | .096755 | .012660 | .837529 | +.587529 | Pass |
| \(317^2\) reversed | 37 | 190 | 2.725815 | 1.295066 | 1.315284 | .003188 | .006944 | −.243056 | Pass |
| 100049 reversed | 37 | 602 | .928831 | .026912 | .094242 | .011629 | .836968 | +.586968 | Pass |
| \(317^2\) ordinary | 37 | 384 | 2.725815 | .020382 | .073655 | .007402 | .864839 | +.614839 | Pass |
| 1032193 ordinary | 81 | 150 | .627323 | .001705 | .014784 | .000288 | .990237 | +.740237 | Hinge below floor |
| \(1009^2\) reversed | 80 | 504 | 2.473225 | 1.318108 | 1.335537 | .000990 | .002042 | −.247958 | Pass |
| 1032193 reversed | 81 | 146 | .627323 | .001991 | .014741 | .000280 | .996382 | +.746382 | Hinge below floor |
| \(1009^2\) ordinary | 80 | 158 | 2.473225 | .001987 | .015260 | .000306 | .988863 | +.738863 | Hinge below floor |

The quarter separates the reversed square from the other three full receivers at all three reported scales. **Only the first two scales have four jointly qualifying cells under the common test.** Under the narrower energy window \([1/2,1]\) and hinge floor \(0.001N\), both sides of the two larger primes pass. Both sides of 10009 and all six square rows exceed that energy ceiling.

I also replayed the fourth scale quoted from R297. At \(10000121\), both sides have \(E/\sqrt T=0.432425\) and an empty hinge. At ordinary \(3167^2\), \(E/\sqrt T=2.322439\) and the hinge is empty. All three have \(F=0\), so \(j\), \(z\), and the quarter margin are **undefined**. At reversed \(3167^2\), I obtained 1,583 sites, \(H/N=1.338116\), \(F/N=1.354923\), and \(z=0.000640986\). This last score is an additional binary64 audit reading. Three empty probes preclude a fourth four-way score comparison.

## Exact enclosures and earliest separation

The supplied 192-bit checker starts from integer signs, exact zero states, and rational floors. Its error propagation is valid. Each scalar activation is 1-Lipschitz, \(K\) is a counting-norm contraction, and the midpoint map is nonexpansive. A step evaluated at a dyadic center therefore adds at most \(\sqrt n\) times its largest coordinate radius to the preceding norm error. The warm positive factor is also 1-Lipschitz, which justifies adding the corresponding state error to each occupation term.

I independently propagated **2048-bit balls directly through the two recurrences** and evaluated the centered score by its spatial form. This resolved the strict off-mark hinge signs, visit test, and endpoint qualification on all four small cells. In particular,
\[
0.7012932<z_{10009,+}<0.7012933,\qquad
0.0211724<z_{103^2,-}<0.0211725.
\]
The other two small endpoint scores were enclosed at \(0.67447930558205\) and \(0.79841838003670\) to the digits shown up to rounding. The inherited R297 interval checker also reproduced the reversed \(103^2\) uncentered defect \(0.0309764310092\) and the weighted affine return \(0.991842814128\) at shift 306.

For the prefix claim I checked every integer elapsed time. At \(t=a+k\), the live probe uses the hinge recomputed with occupation \(a<s<t\), threshold \(\eta k/\sqrt n\), and displacement \(A_t^0-A_a^0\). The retrospective probe applies that displacement to the fixed terminal set \(S_b\). Both vanish at \(k=0\). The comparison uses equal **elapsed** time and imposes no new prefix qualification test.

| Prime / square base | First live \(k\) | Live scores in order \(p+,r^2-,p-,r^2+\) | Previous live \(r^2-\) | First terminal-set \(k\) | Terminal-set \(r^2-\) there |
|---|---:|---|---:|---:|---:|
| 10009 / 103 | 11 | .363406, **.238542**, .364868, .363176 | .252747 | 1 | .194141 |
| 100049 / 317 | 16 | .377967, **.244075**, .381030, .386436 | .253880 | 2 | .236576 |
| 1032193 / 1009 | 25 | .402487, **.246684**, .400752, .395178 | .253392 | 1 | .137845 |

At the smallest scale, the direct interval replay placed all forty live scores for \(k=1,\ldots,10\) strictly above \(1/4\). At \(k=11\) only the reversed square was below. This establishes the first live split on the exact small orbits. The larger sweeps and the retrospective timings are binary64 results. The \(317^2\) retrospective score at \(k=1\) was \(0.251140\), so its second step matters. At the largest pair, \(k=25\) means square clock 33 and prime clock 34. In each live sweep the reversed square stayed below the separator after crossing, and the other cells stayed above through their endpoints.

The subfield explanation checks on the **same weighted vector**. Every element of \(\mathbb F_r^\times\) is a square in \(\mathbb F_{r^2}\). The ordinary sign is positive on its nonidentity modes, so the reverse positive projector annihilates those modes and the constant. On the physical annihilator comb, the reverse block is \(((r+1)I-r\mathbf1\mathbf1^*)/n\). Thus \(x_1=K_-e_0\) already has value \(-r/n\) at every off-mark comb site. At the three live crossings, removing only the nonconstant subfield component changed the scores to **.480552, .433935, .418777**. This follows from \(z/(1-w)\), where \(w\) is that component’s share of the full squared norm. At the endpoints, \(w+j=.979298,.993138,.997962\) and \(z\le2(1-w-j)\). The arithmetic explains why the measured concentration forces failure. A uniform dynamical estimate on prime receiver concentration remains open.

## Arbitrary subsets and the first unpaid estimate

For \(B_S=(I-J+K)_{S,S}\), zero-padding \(U|_D\) to \(S\) gives exactly its centered Rayleigh quotient. Hence \(B_S\succeq I/4\) suffices for every nonzero restriction, including every restriction above the depth floor. Conversely, a low eigenvalue alone gives no allowed depth-mask witness.

On the exact 10009 ordinary set, the supplied 160-bit calculation bounded the maximum absolute row sum of
\[
B_S-\tfrac12I-L_0L_0^*
\]
by \(1.359\times10^{-15}\). Symmetry gives the same upper bound on its spectral norm. I also formed the shifted matrix directly from the inverse transform of the integer signs and performed interval \(LDL^*\) elimination. All 186 pivots were strictly positive. The smallest pivot lower bound exceeded \(0.38946\). This proves \(z(f)>1/2\) for **every nonzero vector supported on those 186 sites**, independently of the choice of Cholesky witness or receiver heights.

The twelve binary64 minimum eigenvalues also reproduced. In table order within each scale they were
\[
(.609205,.019592,.597455,.678756),\quad
(.769224,.006325,.763877,.791114),\quad
(.968218,.001984,.967096,.966130).
\]
Actual masking changes the score in both directions. On the three reversed squares, the deepest halves scored \(.451142,.405165,.501994\), all above the separator and all above the depth floor. The deepest 51 of 57 at \(103^2\) scored \(.020190\), and the deepest 158 of 190 at \(317^2\) scored \(.006649\), both below their full-set scores.

The eventual proposition quantifies over **every fixed** \(\eta,\varepsilon,c_*,C_*,c_1>0\), every sufficiently large qualifying ordinary \(p\equiv1\bmod4\), and every \(D\subseteq S\) with \(\|\mathbf1_DU\|\ge c_1N\). R299 proves the following restricted fallback. For every nonzero such mask, the Jacobi entry estimate and Cauchy–Schwarz give
\[
z(f)\ge1-\frac{\sqrt p+1}{n}\frac{\|f\|_1^2}{\|f\|^2}
\ge1-\frac{\sqrt p+1}{n}|D|.
\]
At the first two ordinary primes, the full effective counts are \(176.33\) and \(633.30\), against sufficient cutoffs \(37.14\) and \(118.24\). At 1032193, the replayed count \(150\) is below the cutoff \(380.61\). The count at this third prime is a floating-point receiver determination.

On \(S\), \(-x_b(i)>\theta\), so \(|S|\theta^2\le C_*\sqrt T\). The resulting upper bound on the loss tends to
\[
\lim_{p\to\infty}
\frac{(\sqrt p+1)C_*\sqrt T}{\eta^2(4T-a)^2}
=\frac{\sqrt2\,C_*}{16\eta^2}.
\]
Thus **\(C_*<6\sqrt2\,\eta^2\) suffices eventually**, uniformly over all nonzero masks on qualifying receivers with those fixed parameters. For general parameters the loss stays at the critical scale. The first unpaid estimate is
\[
\langle f,Kf\rangle\ \ge\ -\tfrac34\|f\|^2+\|Jf\|^2
\]
uniformly on the actual decision-scale masks. A uniform compression bound would suffice and would cover a larger class of vectors.

R297’s progression and single-coset bounds retain their support and size hypotheses. Its size-free affine estimate applies to the same weighted vector, but its lower bound on \(\Delta(f)/\|f\|^2\) is \((a_t-\sqrt{2b_*})_+^2/8\). Since \(\|D_t\|=\sqrt2\), this expression is at most \(1/4\) before subtracting the strictly positive \(j(f)\). Its recomputed value was zero on all three ordinary full receivers. R299 therefore identifies a genuine uniform phase obligation beyond those restricted estimates. The exact failure at \(103^2\) rules out requiring the quarter on that finite reversed control. It does not refute an eventual ordinary-prime statement.

## Signed exterior work and original R287 (7)

Write \(U=f+h\), \(h=\mathbf1_{D^c}U\). Disjointness and self-adjointness give
\[
-\langle Kf,h\rangle
=\Delta(f)-\langle f,(I+K)U\rangle .
\]
The exterior includes \(S\setminus D\) as well as sites outside \(S\). On qualifying ordinary primes the inherited endpoint phase and mean bounds give \(\|(I+K)U\|=o(N)\), with \(\|f\|\le\|U\|=O(N)\). A quarter-gap would therefore force the **lower bound**
\[
-\langle Kf,h\rangle
\ge \tfrac14\|f\|^2+\|Jf\|^2-o(N^2).
\]
This is required exterior work at counting scale \(N^2\). Excluding the receiver by this route needs an independent upper bound below that margin. Crediting it against the first gate requires a signed transfer to the original priced observable.

Original R287 (7) still asks for
\[
\limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
\frac{\left[U_{\mathcal R}-V_{\mathcal R}
+\int_{\mathcal C}b_{d(y)}(y)\,dy-P_M^*\right]_+}{N}=0 .
\]
The prime limit comes first at sufficiently large fixed \(M\). Both crossing orientations use the original height-sorted matches, including zero-height partners. The quotient contribution retains its sign. The **full** \(P_M^*=\sum_{i\in S}v_i\pi_i\) is charged once over all receivers, including the timed warm debit, clipped prefix, and signed deep rectangle. On exceptional primes the transfer retains
\[
+e_J[\tau]-\langle g_-,x_b-x_a\rangle
+\langle v,K(a_{\rm mask}P_\Lambda U)\rangle
\]
with the original full mask. I reproduced all eight original R287 checker records byte for byte. R299 supplies no independent upper payment for any fixed portion of this signed excess. On reversed squares the original doubled-frequency parity inference changes sign, and the priced score and its activity, drift, and first-rectangle premises remain unverified.

R298’s all-field result remains \(E_{4T}\le4T+4+8T/(\sqrt q+1)\) on either side. Its exponent is one. Closing the growing-energy branch still requires the averaged bound \(\sum_{t<4T}\mu_t^2\ge4T-O(\sqrt T)\), equivalent under the audited kinetic estimate to \(E_{4T}=O(\sqrt T)\). R299 assumes critical terminal energy when testing qualification. **Cofinal prime qualification, growing energy, reverse-square R287 (7), ordinary R287 (7), and the ordinary prime theta limit remain open.**

## Audit artifacts

| Frozen item | SHA-256 |
|---|---|
| Sibling `audit-frozen.json` | `cd616723b428e9901a8dd8e1319f5d70f5350eb59a9436a482b6fe6b39df9d73` |
| `research/native-claude-general-receiver-positive-sector-gap-299.md` | `ef385f050fa17eb8a751accc0253521d8f99f47bba7594e217c51b18f58943a6` |
| `research/paley-299-general-receiver-gap.py` | `ebff669b3c6a54d46ff6e71ccd2490483bf237475eeef699c5f51dba104b345b` |
| `research/paley-299-receiver-interval.py` | `10334f488320f9a863cc0e2723f3f832064fc76427cbda1b823748fe6722e43d` |
| `coordination/drafts/round-296-square-order-control.jsonl` | `c7a60cdf78d2071002fe9ae9d01687194e02eaf9e300382e3e06690903976dde` |
| `research/paley-287-signed-high-component-crossings-interval.jsonl` | `acc8938b6b37e95779ced21da87b3b82841bb9857d13eca674c7903ce24fa956` |

The replay used `/Users/lyuyuwei/Paley/.venv/bin/python -B` with single-thread numerical libraries. Both R299 companions, the R297 affine interval checker, both modes of the R298 energy checker, and the R287 crossing checker exited successfully. The independent field enumeration, endpoint and prefix reconstructions, direct ball propagation, and interval matrix elimination ran in memory. The final manifest check found zero changed, missing, or additional isolate files.
