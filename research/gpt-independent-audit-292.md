# Paley R292 independent audit

**Verdict.** R292 proves a new partial bound and an exact common-forcing identity. In the retained signed bank, the direct marked and bulk work propagated entirely through Fourier orders \(\le R\) costs \(O_M(1+N_T/G)\). Consequently, any decision-scale retained window debit must come through a transition from the order-\(>R\) physical cold state. R292 identifies that transition and aligns its marked component with the actual pooled mark work by source time. **Its sign against the unused marked credit remains open. The original first comparison, R287 (7), does not follow.**

I audited the single report `research/gpt-joint-pooled-window-credit-292.md` for `cand:delayed-window-negative-tail`, against the frozen independent R291 audit, its marked and bank inputs, the inherited signed transfers, and original R287 (7). All **492 distinct manifest paths** matched SHA-256 before and after replay. The manifest digest was `e891eaae2ec8a4b438d2cca1a9b09cdfb6a79e1502b6d943c4edb4fa2a48d017`, and the reviewed report digest was `9891e33340168d633f4468160e941d6b72660fcc1dd8d7d63d8d84a579ce4340`. No files were edited. The findings below are an independent agent assessment. [R292 report](/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r292.zEjiRvfc/audit-isolate/research/gpt-joint-pooled-window-credit-292.md) · [R291 audit](/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r292.zEjiRvfc/audit-isolate/research/gpt-independent-audit-291.md) · [Original R287 comparison](/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r292.zEjiRvfc/audit-isolate/research/gpt-signed-high-component-crossings-287.md)

## Decision class and the single receiver price

Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\). Use counting norms, genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=N_T=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), and \(b=4T\). The cold and warm midpoint trajectories start at zero with the genuine symmetric Paley kernel \(K\), common unit mark, and respective bulk floors \(0,1/(nT)\). Qualification requires
\[
c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T,\qquad H=\|g\|\ge\varepsilon N,
\]
where \(g=[-x_b-|x_{a_0}|-\sum_{a_0<s<b}c_s-\theta]_+\) off the mark, \(g(0)=0\), \(c_s=(\phi^w(y_s)+y_s)/2\), and \(\theta=\eta(b-a_0)/\sqrt n\). Write \(v=g/H\), \(S=\operatorname{supp}v\), and \(r_i=-x_b(i)\) on \(S\). Every asymptotic test below takes the qualifying-prime limsup at each sufficiently large **fixed \(M\)** before \(M\to\infty\).

The complementary receiver is
\[
t=\nu Kf,\qquad \xi_c=(Q_--P_\Lambda)aKt,\qquad
f=\mathbb E_{j\in B_f}a(x_{a_0-j}-x_{b-j}).
\]
Here \(P_\Lambda\) is the **full original bank**. The mask \(a=\mathbf1_E m_0\) keeps the cuts \(W\le M^3|U|\) and \(M^{-3}/T<s'\le M/(4\sqrt T)\), the even lift, and both coefficient and displacement Schur cuts. The selector is \(\nu_i=v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. For \(q=\lfloor a_0/G\rfloor\), the inclusive integer blocks are \(B_f=[1,\lfloor q/4\rfloor]\) and \(B_h=[\lceil3q/4\rceil,q]\).

**Only the bank uses shallow receiver deletion.** Its \(k=|\mathscr D_\sharp|\) exact orders survive the R288 good-divisor deletion and the R289 test \(M_e^->\sqrt T/(d(n)G^4)\). In that pairing,
\[
\tau=t\,\mathbf1_{\theta<r\le G\sqrt k\,\theta},\qquad
S_\sharp[t]=S_\sharp[\tau]+O_M(N/G).
\]
The substitution freezes \(U=A_b-A_{a_0}\), \(a\), and the sites \(J'\) selected with the full field. The Gram coefficient is recomputed on \(D=aK\tau\). Neither \(\tau\) nor \(P_\sharp=\sum_{e\in\mathscr D_\sharp}P_e^-\) replaces its full counterpart in \(\xi_c\).

The crossing comparison charges exactly
\[
P_M^*=\sum_{i\in S}v_i\pi_i
=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle ,
\qquad \Theta=\theta\|v\|_1,\quad V=\sum_Sv_i\beta_i .
\]
The warm payment \(\beta_i\) uses \([y_s(i)]_+\) with all three original strict gates on suffix time, cold depth, and forward mean. The clipped \(l_B=(B/A_{a_0})Kv\) uses zero quotient at zero. The deep probe \(l_D\) retains all depth blocks and its signed rectangle subtraction \(-m_0\mathbf1_XK(v\mathbf1_{r\le M\theta})\) under the deep cutoff. The two linear terms enter score minus price through \(u_a=-N_{a_0}l_B\), \(u_b=N_bl_D\), and their endpoint correction, with \(N_s=\operatorname{diag}\mathbf1_{x_s<0}\). The bank draws no second price. Deep, trimmed, zero, and negative rows keep their original price and slack.

## Exact pooled mark work

Three objects have different roles. \(x_s\) is the physical cold state. \(A_s=(\phi^0(x_s)-x_s)/2\) is its actual cold activation. \(F_s\) is the response to a specified part of the physical forcing. With the actual cross-floor diagonal \(D_s=\operatorname{diag}((x_s+y_s)/(\phi^0(x_s)+\phi^w(y_s)))\), set \(L_s=(I+KD_s)/2\), \(\rho_s=\phi^0(x_s)-D_sx_s\), \(\alpha_s=\rho_s(0)/2\), and \(m=b-q\). Then
\[
x_{s+1}=L_sx_s+K\rho_s/2,\qquad
F_{s+1}=L_sF_s+\mathbf1_{s<m}\alpha_sKe_0,\qquad F_0=0.
\]
The common mark has zero floor-change source. Its cold affine intercept drives \(F\). Splitting at \(a_0\) gives \(F_b=P+Z\), with \(P=P_{b,a_0}F_{a_0}\) and \(Z=P_{b,m}Z_m\) for the forward products. The actual transported prefix is \(P_{b,a_0}x_{a_0}\). The difference \(x_b-F_b\) contains the bulk drive and suffix mark, with norm \(O(1+\sqrt q)\).

For \(c_i^*=\theta+\beta_i\), the maximal row test \(j_i^*\) on \(S\) equals \(v_i\min(1,c_i^*/[-F_b(i)])\) when \(F_b(i)<0\), \(v_i\) at a zero tie, and zero when \(F_b(i)>0\). It vanishes off \(S\). R291’s payment and one-sided shortage check as
\[
-\langle F_b,j^*\rangle=\Theta+V-L,\qquad
0\le L=\sum_S v_i[c_i^*-[-F_b(i)]_+]_+
\le\frac{\|[F_b-x_b]_+\|^2}{4H}
=O_\varepsilon(N/G).
\]
The sign follows from the physical hinge margin \(r_i\ge Hv_i+c_i^*\).

Insert \(u_a\) at \(a_0\), \(u_b+j^*\) at \(b\), and \(+\xi_c,-\xi_c\), each with its averaging weight, at \(a_0-j,b-j\) for \(j\in B_h\). The last right-leg source time is \(b-j-1\). For these injections \(m_s\), let \(\mu_s=m_s+L_s^*\mu_{s+1}\) with \(\mu_b=m_b\). The exact signed identity is
\[
\begin{aligned}
D_{\rm sep}
&=W_{\rm pre}+\langle Z_m,w\rangle-V_{\rm rem}-\Theta\\
&=W_{\rm pre}+W_{\rm int}+\langle F_b,j^*\rangle-L
=\sum_{s<b}w_s-L,\qquad
w_s=\mathbf1_{s<m}\alpha_s(K\mu_{s+1})(0).
\end{aligned}
\]
In the warm-adjusted form the prefix receives \(j^*\), and the interior receives \(j^*-h\), where \(-\langle Z,h\rangle=P_{\rm match}\). The signed \(a_0\) boundaries are \(-\langle x_{a_0},P_{m,a_0}^*u\rangle\) and \(-\langle P_{b,a_0}x_{a_0},h\rangle\). The prefix’s \(+F_{a_0}\) term cancels the first up to bounded bulk error. This keeps the clipped prefix, left lag, and warm match with their original signs. The actual credit available to the bank is \(L-\sum_s w_s=-D_{\rm sep}\), which has no established sign.

## Signed endpoints and the new analytic bound

Let \(d=\lceil\sqrt T/G^2\rceil\) for sufficiently large \(T\), and \(\bar A_u=d^{-1}\sum_{s=u-d}^{u-1}A_s\) for **both** \(u=a_0,b\). R291 retains the class pairs \(\mathcal H\) for which the mask variance and \(\|\mathbf1_c K\tau\|^2\) both exceed \(1/(kG^2)\). With the centered class weights \(\omega_{e,c}\) and \(L^u_{e,c}=(K\Pi_e\bar A_u)(c)\), its signed result is
\[
\begin{aligned}
B_{\mathcal H}&=\sum_{\mathcal H}\omega_{e,c}(L^{a_0}_{e,c}-L^b_{e,c}),\\
S_\sharp[\tau]&=e_J[\tau]+B_{\mathcal H}
     +O_M(N/G+\sqrt{k}\,T^{-1/4}),\\
e_J[\tau]&=-\left\langle I_{J'}(I_{J'}^*Q_-I_{J'})^{-1}I_{J'}^*Q_-D,\ P_\sharp U\right\rangle .
\end{aligned}
\]
An empty bank contributes zero. Before the window approximation, the signed lag term is \(+\langle P_\sharp D,U-(\bar A_b-\bar A_{a_0})\rangle\), and the positive-sector term is \(+\langle P^+_{\mathscr D_\sharp}D,Q_+(\bar A_b-\bar A_{a_0})\rangle\). Their combined cost is \(O(N/G)\). The spatial correction remains separate.

R292’s endpoint transfer is exact. Projecting \(x_{s+1}=(I+K)x_s/2+KA_s\) gives
\[
P_e^-A_s=-P_e^-x_{s+1},\qquad
P_e^+A_s=P_e^+(x_{s+1}-x_s).
\]
For the retained lifts \(h_e=(e/n)\sum_{c:(e,c)\in\mathcal H}\omega_{e,c}\mathbf1_c\) and \(g_\pm=\sum_eP_e^\pm h_e\), the factor \(e/n\) supplies the counting-norm normalization. Thus the state test \(b_j\) for the bank satisfies
\[
B_{\mathcal H}=\sum_j\langle b_j,x_j\rangle
=\sum_{u=a_0,b}\epsilon_u
\left(\frac1d\sum_{j=u-d+1}^{u}\langle g_-,x_j\rangle
+\frac1d\langle g_+,x_u-x_{u-d}\rangle\right),
\quad(\epsilon_{a_0},\epsilon_b)=(+1,-1).
\]
The negative sector reads successor states. The positive sector leaves a boundary difference at each endpoint. This derivation requires no chord evolution for \(A_s\).

The estimate depends on controlling the **whole** retained probe as \(k\) grows. Centering the class lifts costs at most \(\|\tau\|_1(\sum_e e/n)^{1/2}\). For the deleted classes, R291 bounds the sum of variance times load over **all** orders by \(O_M(G^{-2})\). Exact-order orthogonality then gives
\[
\left\|g_\pm-\sum_eP_e^\pm D\right\|
\ll\sqrt k\,T^{-1/2}+O_M(G^{-1}),\qquad \sum_j\|b_j\|=O_M(1).
\]

Let \(\mathcal P\) project onto all Fourier orders through \(R=\lfloor\sqrt n/(d(n)G^2)\rfloor\), including the constant. Eventually it contains every \(b_j\), and \(\operatorname{rank}\mathcal P\le\sqrt n/G^2\). Define \(\lambda_b=b_b\), \(\lambda_s=b_s+\mathcal P L_s^*\lambda_{s+1}\), and \(k_s=K\lambda_{s+1}\). Telescoping against the **physical** \(x_s\) gives
\[
B_{\mathcal H}=\sum_{s<b}\left(
\underbrace{\tfrac12\langle(I-\mathcal P)x_s,D_s k_s\rangle}_{H_s}
+\alpha_s k_s(0)+\tfrac12\sum_{i\ne0}\rho_s(i)k_s(i)\right).
\]
The confined marked work costs \(O_M(N/G)\) in absolute sum over all \(b\) times, since \(\|\lambda_s\|=O_M(1)\) and \(\|\mathcal PKe_0\|\le\sqrt{\operatorname{rank}\mathcal P/n}\). The confined bulk work costs \(O_M(1)\) in absolute site-time sum. Indeed, the projected midpoint loss bounds the space-time norm of \(\sqrt{I-D_s^2}\,k_s\) by \(\sqrt2\sum_j\|b_j\|\), and R289 bounds \(\sum_{s,i\ne0}\rho_s(i)^2/(1-D_s(i,i)^2)\) by \(O(1)\). **This is the new bound.** It controls forcing propagated within the projected dynamics, including mixing among its orders. Earlier excursions outside that space remain in \(x_s\) when it contributes to \(H_s\).

## The one open estimate and the return to R287

Define
\[
\mathcal J=e_J[\tau]-L+\sum_{s<b}(w_s+H_s).
\]
The preceding identities give the **two-sided** comparison
\[
|S_\sharp[\tau]+D_{\rm sep}-\mathcal J|
\ll_M 1+N/G+\sqrt{k}\,T^{-1/4}.
\]
There is also a genuine coupling by source time. Let \(\lambda^{\rm all}\) be the uncompressed bank adjoint with the same injections. Then, to \(O_M(1+\sqrt q)\), \(\mathcal J\) equals
\[
e_J[\tau]-L+\sum_{s<m}\alpha_s
   [K(\mu_{s+1}+\lambda^{\rm all}_{s+1}-\lambda_{s+1})](0).
\]
The two legs use the **same physical impulse** \(\alpha_s\) at the same source time. The error follows by telescoping the bulk and suffix drive against the difference of adjoints. A pointwise bound on \(\|F_s-x_s\|\) would not justify summing over \(b\) times. This common-source formula is an algebraic re-expression with a controlled error. It gives no sign inequality between the two traces.

The one remaining estimate is
\[
\boxed{\displaystyle
\limsup_{M\to\infty}\limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
\frac{[\mathcal J]_+}{N}=0 .}
\]
The failed step is precise. Spatial variation in \(D_s\) allows \(D_sK\lambda_{s+1}\) to pair with \((I-\mathcal P)x_s\). Positivity of \(\alpha_s\) supplies no ordering of that contraction against the remaining marked credit. A transition can also occur at \(s\ge m\), when \(w_s=0\). The R291 separate-block minimax bound and vanishing unsigned rotation load remain stronger **sufficient conditions** for their respective payments. Neither is required by this joint test.

I checked the signed return to the original comparison:

- In \(J_{\rm tail}+S_{\rm bad}-P_M^*\), the receiver and trimming adjustment is **\(-D_\Delta\)**, where \(D_\Delta=e_{\rm low}+e_{\rm trim}=\langle t,K(a(Q_--P_\Lambda)U)\rangle-J_{\rm tail}\). The lag, endpoint and bulk corrections enter with their original plus signs, as does the signed suffix work on restoring all times. R292 makes no optional time deletion. The inherited endpoint, lag and suffix costs are \(O(1+N/\sqrt G)+O_M(N/G)\), and the bank depth replacement costs \(O_M(N/G)\).
- In the R288 whole-score identity the signed combination is \(+e_L+e_0+e_\Lambda-e_r-E_{\rm few}-E_{287}\), with \(e_r=D_+-D_-\). The complementary correction contains \(-e_0-e_L\), so those auxiliary gate errors cancel. The original matched pairs, including zero-height partners, retain **both** orientations in \(Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy\).
- Restoring the original levels adds \(+E_{\rm few}+E_{287}\) to the score. Passing to \(Z_{287}\) in \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\) therefore contributes **\(+2E_{\rm few}+2E_{287}\)**. The full slack is \(\mathcal V=\sum_Sv_i\bigl(([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\bigr)\). A zero row retains \(v_i\pi_i\) in both price and slack. A negative row retains its additional \(2v_i[-z_i]_+\) in slack.

All transfer errors divided by \(N\) vanish at fixed \(M\). The positive part is 1-Lipschitz, so the boxed test is **equivalent** to R287 (7) with numerator \([Z_{287}-P_M^*]_+\).

## Bounded replay evidence

I ran the frozen checkers with `/Users/lyuyuwei/Paley/.venv/bin/python -B`. The R292 checker verified the seven mission source pins, the R291 coordinator and checkpoint digests, and the R290/R291 proof-and-code hash maps. Its 1024-bit Arb equality checks require residuals containing zero with absolute upper bound below \(10^{-50}\). [R292 verification script](/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r292.zEjiRvfc/audit-isolate/research/paley-292-joint-pooled-window-credit-verify.py)

| Replay | Result and scope |
|---|---|
| R292, prescribed finite bank | At \(p=181,n=90,T=5,M=2,\eta=119/1000\), the illustrative blocks are \(\{1\},\{2\}\), \(a_0=2,m=18,b=20\), with two-sample backward windows. The asymptotic early block is empty here. For order list \(\{2\}\), the shallow receiver, retained window and Gram correction are zero. \(L=0\) and \(-0.271580<D_{\rm sep}<-0.271577\), while \(w_0=+0.0103541671,\ w_1=+0.0138031393,\ w_2=-0.0033627026\), rounded. |
| R292, enlarged finite bank | On the same orbit, orders \(\{2,3,5,6,9,10\}\), their widened shallow cutoff, and finite projection through order 10 retain only \((e,c)=(2,1)\). The window is \(+0.000595971837\), the separate Gram correction is \(-0.000536427031\), and the high-order entry is \(+0.003392609632\). The confined mark and bulk sums are \(-0.002549905812\) and \(-0.000246731984\). Their sum with the high-order entry recovers the window. |
| Independent forward check | I propagated the confined mark, confined bulk, and high-state entry forward and evaluated each endpoint separately. Before terminal subtraction the prefix and terminal activation values were \(-0.0042545021071570\) and \(-0.0048504739438776\). Their difference enclosed \(+0.00059597183672065\). The pre-\(m\) marked part of the high-order entry was \(+0.0022168363219787\), and the remaining bulk and suffix part was \(+0.0011757733103411\). These reproduce the backward calculation. |
| R291 baseline | All **7** bank archive records reproduced byte for byte. All three prescribed finite banks had zero shallow load. The marked checker passed 144 rational substitutions and the equality case. I also checked all 144 with the sharper one-sided error. At \(p=181\), Arb gave \(0.024156<\Delta<0.024159\) despite negative pooled work. At \(p=2069\), two warm rows gave \(\Theta+V=0.0349062827225\pm1.16\times10^{-14}\) and \(L=0\), an allocation-only check. |
| Earlier transfers | All **8** R287 crossing records, **48** R289 window records, and **65** R290 covariance records reproduced byte for byte. R289 passed 200 bulk and 25 common-mark scalar substitutions, and R290 passed 60 rational row matches. The separate R290 float64 order-two window replay gave identity residual \(4.34\times10^{-19}\). |

The enlarged-bank obstruction has a specific scope. At transition \(s=m\), the high-order entry was \(+0.001325390751\) with \(w_m=0\). Even after alignment by **source** time, the bank trace at \(s=1\) was \(+0.00006288091239\) while \(w_1>0\). Thus neither equal-transition nor equal-source opposite signs are automatic in this altered bank on a true prime orbit. The prescribed control had no nonzero retained class. The finite witness does not refute the prescribed asymptotic sum.

**Conclusion.** The frozen evidence confirms the blind classification. Confined propagation is paid analytically. The signed transfer from the physical high-order state, together with the spatial correction, still has to fit the actual unused marked credit. R287’s inherited lower comparison would force positive excess on a cofinal qualifying family at sufficiently large fixed \(M\), should one exist. Existence of that family, the first upper comparison, growing energy, ordered Jacobi, and the ordinary prime theta limit remain open. The downstream activity or matched smooth signed activity, pre-\(3T\) drift, signed first-rectangle prefix with matching payments, and both exterior Schur legs and Gram cuts retain their original roles.
