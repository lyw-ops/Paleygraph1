# Paley R293 independent audit

**Verdict.** R293 proves a new localization of the signed bank transfer. A subgroup-invariant cutoff kills the class-periodic part of the physical chord at the last crossing, exactly at every time. For the remaining crossings, retaining the constant and linear time moments on each prescribed block changes the original weighted sum by \(O_M(1+N_T/G)\). **The surviving moment sum has no proved upper payment by the actual pooled marked credit. R287 (7) remains open.**

I reviewed one report for `cand:delayed-window-negative-tail`, [R293](research/gpt-signed-cross-order-chord-transfer-293.md), against the frozen [independent R292 audit](research/gpt-independent-audit-292.md), its [physical forcing identity](research/gpt-joint-pooled-window-credit-292.md), and [original R287 (7)](research/gpt-signed-high-component-crossings-287.md). The full review confirms the preliminary classification. The new estimate concerns the error in the **signed total**. R292 already supplied the coupling to the pooled mark by source time. R293 preserves that coupling under the change of cutoff.

## Physical class and receiver

Write \(N=N_T=T^{1/4}\), \(G=\log(2+T)\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\), and \(m=b-q\). The comparison uses counting norms, genuine primes \(p\equiv1\bmod4\), the genuine symmetric Paley kernel \(K\), and zero-start cold and warm midpoint orbits with common unit mark and respective bulk weights \(0,1/(nT)\). For fixed \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\), qualification requires
\[
c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T,\qquad H=\|g\|\ge\varepsilon N.
\]
Off the mark, \(g=[-x_b-|x_{a_0}|-\sum_{a_0<s<b}c_s-\theta]_+\), with \(c_s=(\phi^w(y_s)+y_s)/2\), \(\theta=\eta(b-a_0)/\sqrt n\), and \(g(0)=0\). Set \(v=g/H\), \(S=\operatorname{supp}v\), \(r_i=-x_b(i)\) on \(S\). Every normalized comparison takes the qualifying-prime limsup at each sufficiently large **fixed \(M\)** before \(M\to\infty\).

The complementary receiver uses the original integer lag blocks \(B_f=[1,\lfloor q/4\rfloor]\), \(B_h=[\lceil3q/4\rceil,q]\) and
\[
f=\mathbb E_{j\in B_f}a(x_{a_0-j}-x_{b-j}),\qquad
t=\nu Kf,\qquad \xi_c=(Q_--P_\Lambda)aKt .
\]
Here \(P_\Lambda\) is the **full original bank**. The selector is \(v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. The mask \(a=\mathbf1_E m_0\) retains \(W\le M^3|U|\), \(M^{-3}/T<s'\le M/(4\sqrt T)\), the even lift, and both coefficient and displacement Schur cuts.

**Only the bank pairing uses** \(\tau=t\mathbf1_{\theta<r\le G\sqrt{k}\theta}\). It freezes the mask, the sites \(J'\) selected with the full input, and \(U=A_b-A_{a_0}\). Its \(k\) orders are the prescribed survivors of the R288 good-divisor deletion and the R289 multiplicity test. Both R291 class tests, variance and load, must exceed \(1/(kG^2)\). The signed spatial term is
\[
e_J[\tau]=-\left\langle
I_{J'}(I_{J'}^*Q_-I_{J'})^{-1}I_{J'}^*Q_-(aK\tau),\,P_\sharp U
\right\rangle .
\]
The coefficient is recomputed on \(aK\tau\). This term has the inherited absolute bound \(O(NT^{-1/2+o(1)})\) and keeps its sign in the finite comparison. An empty bank gives zero window and zero Gram correction. [R291 bank formula](research/gpt-weighted-shallow-receiver-load-291.md)

## Which transfer is paid

The three physical quantities have distinct roles. \(x_b\) is the terminal cold state. \(A_s=(\phi^0(x_s)-x_s)/2\) is the actual cold activation sampled in **both** backward windows \([u-d,u)\), \(u=a_0,b\), \(d=\lceil\sqrt T/G^2\rceil\). \(F_b\) is the response to the common-mark cold intercept before \(m\). In R293 notation,
\[
D_s=\operatorname{diag}\frac{x_s+y_s}{\phi^0(x_s)+\phi^w(y_s)},\quad
L_s=\tfrac12(I+KD_s),\quad
\rho_s=\phi^0(x_s)-D_sx_s,\quad \alpha_s=\rho_s(0)/2 ,
\]
\[
x_{s+1}=L_sx_s+K\rho_s/2,\qquad
F_{s+1}=L_sF_s+\mathbf1_{s<m}\alpha_sKe_0,\qquad F_0=0.
\]
The floor-change source at the common mark is zero. The cold affine intercept there drives \(F\). The difference \(x_b-F_b\) contains the bulk drive and suffix mark.

On exact Paley sign sectors,
\[
P_e^-A_s=-P_e^-x_{s+1},\qquad P_e^+A_s=P_e^+(x_{s+1}-x_s).
\]
Consequently the bank injections \(b_j\) read the negative-sector **successor** states and the positive-sector difference \(x_u-x_{u-d}\), with weights \(+1/d\) at the prefix window and \(-1/d\) at the terminal window. Both boundary differences survive. The signed bank readout \(B_{\mathcal H}=\sum_j\langle b_j,x_j\rangle\) has total injection norm \(B_0=\sum_j\|b_j\|=O_M(1)\) over the whole growing bank.

For either the R292 projection \(V=P\) or the R293 projection \(V=P_u\), propagate its own adjoint
\[
\lambda_b^V=b_b,\qquad \lambda_s^V=b_s+VL_s^*\lambda_{s+1}^V,\qquad
k_s^V=K\lambda_{s+1}^V .
\]
Since \(L_s^*=(I+D_sK)/2\), the last-crossing field and its actual contraction are
\[
h_s^V=\tfrac12(I-V)D_sk_s^V,\qquad
H_s^V=\tfrac12\langle(I-V)x_s,D_sK\lambda_{s+1}^V\rangle .
\]
This order of multiplication matters. The high state contains all its earlier excursions, and the low probe contains all intervening confined mixing with both Paley signs.

| Contribution | Audited conclusion |
|---|---|
| Direct mark confined to \(V\) | \(\sum_{s<b}|\alpha_s k_s^V(0)|=O_M(N/G)\), over **all** \(b\) times. |
| Direct bulk confined to \(V\) | \(\frac12\sum_{s<b,i\ne0}|\rho_s(i)k_s^V(i)|=O_M(1)\). This uses R289’s weighted intercept bound and projected midpoint loss. |
| Change of cutoff | If \(C(V)\) is the signed sum of those direct works, then \(B_{\mathcal H}=\sum_sH_s^V+C(V)\) exactly. Thus \(\sum_s(H_s^P-H_s^{P_u})=C(P_u)-C(P)=O_M(1+N/G)\). |
| Class-periodic part of the chord | Its last-crossing field vanishes identically for \(P_u\). It can still affect the earlier state and the propagated probe. Its work with the old adjoint can be nonzero. |
| Time-moment remainder | For either cutoff, \(\left|\sum_s H_s^V-\sum_s\langle x_s,(\mathsf A h^V)_s\rangle\right|=O_M(N/G)\), where \(\mathsf A\) fits affine functions on the prescribed blocks. |
| Surviving moments and pooled work | No subscale bound for their separate totals or absolute spectral mass, and no upper sign comparison between them, is proved. The estimate permits cancellation across times, blocks, orders and edges. |

**Why the spatial deletion works.** With \(R=\lfloor\sqrt n/(d(n)G^2)\rfloor\) and \(E_*=\max(2,\lfloor\sqrt T\rfloor)\), grow \(u\mid n\) by successive divisor lcms up to the cap \(\lfloor R/E_*\rfloor\). A raw order \(d_1\) has quotient order \(d_1'=d_1/\gcd(d_1,u)\) modulo the subgroup \(\Lambda_u\). The new projection retains \(d_1'\le R_u=\lfloor R/u\rfloor\). It contains every bank readout, lies inside \(P\), and has rank
\[
u\sum_{\substack{f\mid n/u\\f\le R_u}}\varphi(f)\le d(n)R\le\sqrt n/G^2 .
\]
The cap eventually exceeds \(T^{1/2}\). The elementary bound \(\operatorname{lcm}(1,\ldots,j)\le 2^{4j}\) therefore absorbs every available slope order through \(j=\lfloor(\log_2T)/8\rfloor\). The residue-class mean \(c_s^u\) of the physical diagonal has Fourier support in \(\Lambda_u\), so \((I-P_u)\operatorname{diag}(c_s^u)P_u=0\) at each time. The preceding adjoint propagation uses the **entire** \(D_s\).

For a surviving edge let \(f,e,v'\) be the quotient orders of the low probe frequency, high state frequency, and their difference. They satisfy
\[
e>R_u\ge f,\qquad \operatorname{lcm}(f,v')=\operatorname{lcm}(f,e)>R_u,\qquad f>R_u/v'.
\]
This is a necessary support restriction. A permitted edge has no prescribed sign or minimum size. Some formerly low modes move to the new high space, which is why the signed change-of-cutoff identity and fresh propagation are essential.

**Why the time deletion is an estimate.** For \(\delta_s=x_{s+1}-x_s\), the physical midpoint inequality telescopes to \(\sum_s\|\delta_{s+j}-\delta_s\|^2\le2j\). Starting at \(t\) also bounds that sum by \(j^2\|\delta_t\|^2\). Averaging increments and using decreasing speeds gives \(\|\delta_t\|\ll(1+t)^{-1/4}\). On disjoint blocks of maximum length \(h\), the squared affine-fit error is consequently \(O(\min(h^3,h^4\|\delta_t\|^2))\). The early and late lengths \(T^{1/6}/G^{2/3}\) and \(T^{1/4}/\sqrt G\), rounded as in R293 and split at the stated endpoints, give \(\|(I-\mathsf A)x\|\ll N/G\). Projected loss gives \(\|h^V\|_{\ell^2_s\ell^2_i}\le B_0\). Their product pays the signed remainder.

Thus R293 (7), \(\mathcal C_{293}\), pairs the blockwise constant and centered-linear moments of the **physical high state** with those of the **within-class chord times the propagated low probe**. Expanding those moments into order pairs is algebraic. The analytic gain is
\[
\left|\sum_sH_s^P-\mathcal C_{293}\right|\ll_M1+N/G.
\]
The time estimate also holds on any union of exact high orders projected on both sides. It supplies no corresponding deletion after rectifying low-order inputs individually or smoothing the chord and probe separately.

## The same marked credit and the return to R287

The maximal row test \(j^*\) uses \(F_b\). Its shortage obeys
\[
-\langle F_b,j^*\rangle=\Theta+V-L,\qquad
0\le L\le\frac{\|[F_b-x_b]_+\|^2}{4H}=O_\varepsilon(N/G),
\]
where \(V=\sum_S v_i\beta_i\) here denotes the timed warm payment. The full adjoint \(\mu\) takes \(u_a=-N_{a_0}l_B\) at \(a_0\), \(u_b+j^*=N_bl_D+j^*\) at \(b\), and \(+\xi_c,-\xi_c\), each divided by \(|B_h|\), at \(a_0-j,b-j\) for every \(j\in B_h\). The final right-leg source time is \(b-j-1\). Its exact pooled work is
\[
D_{\rm sep}=\sum_{s<b}w_s-L,\qquad
w_s=\mathbf1_{s<m}\alpha_s(K\mu_{s+1})(0).
\]
In the warm-adjusted form the prefix receives \(j^*\) and the interior \(j^*-h\), so the original warm match is spent once.

I checked the source-time identity with the new cutoff. The full bank adjoint minus \(\lambda^u\) propagates \(+h_s^u\) under the full \(L_s^*\). Hence
\[
\sum_{s<b}\langle F_s,h_s^u\rangle
=\sum_{s<m}\alpha_s[K(\lambda^{\rm all}_{s+1}-\lambda^u_{s+1})](0).
\]
Restoring \(x_s\) costs \(O_M(1+\sqrt q)\) **in the sum**, by the two adjoint bulk bounds and marked square-sum loss on the suffix. This genuinely aligns the bank and comparator at the same physical impulse \(\alpha_s\). It supplies an identity with a controlled error. It gives no opposite-sign rule at a source or transition time. A pre-\(m\) impulse can feed a post-\(m\) crossing when \(w_s=0\).

I also checked the signed return to the original heights.

- The bank reduction is \(S_\sharp[\tau]=e_J[\tau]+B_{\mathcal H}+O_M(N/G+\sqrt{k}\,T^{-1/4})\). The earlier bank lag and positive-sector corrections enter with their original plus signs. The shallow replacement costs \(O_M(N/G)\).
- In the complementary score the receiver and trimming correction is \(-D_\Delta\), with \(D_\Delta=e_{\rm low}+e_{\rm trim}=\langle t,K(a(Q_--P_\Lambda)U)\rangle-J_{\rm tail}\). The lag, endpoint and bulk corrections enter with plus signs, as does the original suffix work when all times are restored. There is no optional time deletion in R293. The inherited endpoint, lag and suffix costs are \(O(1+N/\sqrt G)+O_M(N/G)\).
- The R288 whole-score transfer retains \(+e_L+e_0+e_\Lambda-e_r-E_{\rm few}-E_{287}\), \(e_r=D_+-D_-\). The complementary correction contains \(-e_0-e_L\). The original height-sorted matches, including zero-height partners, give \(Z_{287}=+U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy\). Both crossing orientations survive. Restoring levels adds \(+E_{\rm few}+E_{287}\) to the score and gives **\(+2E_{\rm few}+2E_{287}\)** in the donor residual \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\). [Signed transfer identities](research/gpt-signed-receiver-defect-289.md)
- The original numerator is \([Z_{287}-P_M^*]_+\), with **one full** \(P_M^*=\sum_Sv_i\pi_i=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\). It includes all three strict warm-payment gates, the clipped prefix, every deep block and the signed rectangle subtraction. Deep and trimmed rows keep their price. The donor slack \(\mathcal V=\sum_Sv_i\bigl(([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\bigr)\) keeps zero and negative rows, including \(v_i\pi_i\) at a zero row.

## Bounded replay evidence

All **508 distinct manifest paths** matched SHA-256 before and after replay. The six mission source pins, coordinator pin and checkpoint pin also matched. I used only the copied inputs and sibling manifest, made no edits, and used the specified Python with `-B`.

| Reviewed object | SHA-256 |
|---|---|
| Sibling `audit-frozen.json` | `55bd47f9b0929d0ba3830a1c08088c5ff141104d1c628e53f99cf63d3a3437f6` |
| R293 report | `441f349e14d67c62a4037325db9bfcf1c12ccac681023db736adcf364562f98e` |
| R293 checker | `0a5ef3e14ee0fc405d10bcae85abe7c870c0ca3ee51af3d55ffcac9aa8f04454` |
| Independent R292 audit | `01e652f47820e359d5ea50f30938c083526c644b8e20236365ba9f1ea27ed505` |
| Original R287 report | `1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4` |

The [R293 checker](research/paley-293-signed-cross-order-chord-transfer-check.py) passed with `--interval`, including the R292 replay and its forward reconstruction. It checked **407,818** quotient-order triples for group sizes 2–100 and rational affine identities at lengths 1–16. At \(p=2^{64}-2^{32}+1\), the Lucas check passed and the static geometry gave \(T=2^{21}\), \(E_*=1448\), \(R=13997\), \(u=6\), \(R_u=2332\), first excluded divisor \(4\), and ranks \(102400,55296\). This verifies cutoff geometry only. Separately, all **8 R287 crossing records** and **7 R291 bank records** reproduced byte for byte.

The 1024-bit Arb orbit replay used \(p=181,n=90,T=5,M=2,\eta=119/1000\), illustrative lag blocks \(\{1\},\{2\}\), two-sample endpoint windows, and \(m=18\). The prescribed order list \(\{2\}\) gave zero shallow load, window and Gram correction. The nonzero rows below use the enlarged list \(\{2,3,5,6,9,10\}\), with only class \((2,1)\) retained and the original full complementary receiver. Values are rounded from enclosures.

| Finite projection | Rank | Signed high-state sum | Parity-slope work | Sum at \(s\ge m\) |
|---|---:|---:|---:|---:|
| Raw orders through 10 | 20 | \(+0.00339260963232\) | \(-0.00031390253536\) | \(+0.00214298775721\) |
| Raw orders through 20 | 34 | \(+0.00380402575754\) | \(-0.00025879973612\) | \(+0.00194866127563\) |
| Order-two quotient through 10 | 26 | \(+0.00236162359556\) | \(0\) exactly | \(+0.00062419915438\) |

The old parity work was recovered from \((D,F)=(18,9)\) and \((30,15)\), respectively. This is a finite obstruction to deleting that component while keeping the old adjoint. All three projections recover the same window \(+0.00059597183672\) after confined work is restored. The separate enlarged-bank Gram term is \(-0.00053642703063\). The marked replay gave \(L=0\) and \(-0.271580<D_{\rm sep}<-0.271577\). In the raw-10 control the common-source bank trace and \(w_1\) were both positive.

**Independent reconstruction.** Using residue-class averages and divisor subtraction, I reconstructed every raw exact-order projection in the quotient row and contracted the constant and centered-linear moments order pair by order pair. This gave \(\mathcal C=+0.00236223012285494\) and signed remainder \(-0.000000606527290226\) on the illustrative blocks. I separately recovered the \(F\)-contraction from the pre-\(m\) common sources as \(+0.00147495411692685\). Adding the bulk and suffix correction \(+0.000886669478637865\) recovered the physical high-state sum. The source, physical-state and window identity residuals enclosed zero with absolute upper bound below \(10^{-50}\).

These nonzero tests use a genuine small-prime orbit with altered bank, timing and finite projection widths. They diagnose failures of componentwise deletion and automatic sign cancellation. R293 uses no synthetic multiplier or freely chosen high state. The earlier freely aligned endpoint or receiver examples obstruct their stated model relaxations only. R291’s small two-block minimax statistic and vanishing unsigned rotation load remain **sufficient conditions** for their respective payments. Neither is necessary for cancellation in the joint signed score.

## One open estimate

The unpaid scalar is the actual high-state moment contraction against the **same** remaining pooled credit, including the spatial correction:
\[
\boxed{\displaystyle
\limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
\frac{\big[\mathcal C_{293}-(L-e_J[\tau]-\sum_{s<b}w_s)\big]_+}{N_T}=0 .}
\]
All audited transfer errors divided by \(N_T\) vanish at fixed \(M\). The positive part is 1-Lipschitz, so this estimate is **equivalent to R287 (7)**. R293 localizes where a decision-scale excess must occur. It does not prove the boxed upper bound.

The inherited comparison with \(H\) would force positive excess on a cofinal qualifying family at sufficiently large fixed \(M\), should such a family exist. Its existence, growing energy, ordered Jacobi and the ordinary prime theta limit remain open. The downstream activity or matched signed-activity premise, pre-\(3T\) drift, signed first-rectangle prefix and matched payments, both exterior Schur legs and Gram cuts retain their original hypotheses. This is an independent agent assessment of the frozen report.
