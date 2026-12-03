# R292 · Which part of the cold forcing reaches the two bank windows?

Independent investigator report for **joint-pooled-window-credit**, under **cand:delayed-window-negative-tail**.

**Result.** The negative modes of the cold activation \(A_s\) read the physical state at time \(s+1\). Its positive modes read the increment from \(s\) to \(s+1\). These identities put the retained signed bank and the maximal-comparator marked work on the same physical recurrence. All contributions to the retained window from forcing propagated entirely within Fourier orders \(\le R=\lfloor\sqrt n/(d(n)G^2)\rfloor\) cost \(O_M(1+N_T/G)\). What remains in (8) pairs the **order-\(>R\) cold state** at time \(s\) with the actual slope times a backward window probe at \(s+1\). Its sign against the unused marked credit is open. An interval control gives a positive retained debit with negative total forcing work inside the chosen orders. That control uses an enlarged finite bank.

## Physical hypotheses and single receiver price

Use the R291 audit's counting norm, genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ N=N_T=T^{1/4},\ G=\log(2+T)\). Fix \(\eta,\varepsilon>0,\ 0<c_*\le C_*<\infty\). Write \(a_0=\lfloor\sqrt T\rfloor,\ b=4T,\ q=\lfloor a_0/G\rfloor,\ m=b-q,\ I=(a_0,b)\cap\mathbb Z\). In both zero-start midpoint trajectories the kernel is the genuine symmetric \(K\), the mark has weight one and the bulk weights are \(0,1/(nT)\), respectively. Put \(A_s=(\phi^0(x_s)-x_s)/2,\ c_s=(\phi^w(y_s)+y_s)/2,\ U=A_b-A_{a_0}\), with \(\phi_i(z)=\sqrt{z_i^2+4w_i}\) at the indicated floor. Require
\[
 c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T,\qquad
 H=\|g\|\ge\varepsilon N,\quad
 g=[-x_b-|x_{a_0}|-\textstyle\sum_I c_s-\theta]_+
 \quad\text{off the mark},
 \qquad \theta=\eta(b-a_0)/\sqrt n .
\]
Set \(g(0)=0,\ v=g/H,\ S=\operatorname{supp}v,\ r_i=-x_b(i)\) on \(S\). Take the qualifying-prime limsup at each sufficiently large fixed \(M\) before \(M\to\infty\). Existence of a cofinal qualifying family is open.

Keep \(a=\mathbf1_E m_0\) with the R283 mask, its \(W\le M^3|U|\) and \(M^{-3}/T<s'\le M/(4\sqrt T)\) cuts, the even lift and both coefficient and displacement Schur cuts. Use \(\nu_i=v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. With \(l_j=a_0-j,\ e_j=b-j\) use the inclusive integer blocks \(B_f=[1,\lfloor q/4\rfloor],\ B_h=[\lceil3q/4\rceil,q]\). Throughout,
\[
 f=\mathbb E_{B_f}a(x_{l_j}-x_{e_j}),\quad t=\nu Kf,\quad
 \xi_c=(Q_--P_\Lambda)aKt .
\]
Here \(P_\Lambda\) is the full original bank. For the bank alone use the residual orders \(\mathcal D=\mathscr D_\sharp\) surviving the R288 good-divisor deletion and R289 \(M_e^->\sqrt T/(d(n)G^4)\) test. Here \(d(n)\) counts divisors, \(k=|\mathcal D|\le T^{o(1)}\), and \(e\le\max(2,\lfloor\sqrt T\rfloor)\). Freeze \(U,a,J'\) from the original data and use \(\tau=t\mathbf1_{\theta<r\le G\sqrt{k}\theta}\), \(D=aK\tau\). The Gram correction is
\[
 e_J[\tau]=-\langle I_{J'}(I_{J'}^*Q_-I_{J'})^{-1}I_{J'}^*Q_-D,\ P_\sharp U\rangle,
 \qquad P_\sharp=\sum_{e\in\mathcal D}P_e^- .
\]
An empty bank has zero correction and zero window test.

Write \(\beta_i\) for the sum of \([y_s(i)]_+\) with \(s\in I,\ s<b-\lfloor\sqrt T/G\rfloor,\ |x_s(i)|<G^2r_i/\sqrt T\), and \(J^{-1}\sum_{j=0}^{J-1}|x_{s+j}(i)|<r_i/G,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). Put \(\Theta=\theta\|v\|_1,\ V=\sum_S v_i\beta_i\). The original bounded endpoint tests are \(u_a=-N_{a_0}l_B,\ u_b=N_bl_D,\ N_s=\operatorname{diag}\mathbf1_{x_s<0}\), where
\[
 l_B=(B/A_{a_0})Kv,\qquad
 l_D=\mathbf1_{A_b>t_1}
 \left[\sum_{R'}(1-\Gamma_{R'})Kv_{R'}
      -m_0\mathbf1_XK(v\mathbf1_{r\le M\theta})\right].
\]
Use the original clipped \(B\), zero quotient at zero, depth blocks and signed rectangle. The complete price is \(P_M^*=\sum_Sv_i\pi_i=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\). The two linear price terms enter the marked tests and inherited endpoint corrections. [Independent audit](gpt-independent-audit-291.md) · [R289 probe and price identities](gpt-signed-receiver-defect-289.md)

## Analytic transport of the retained signed windows

Use the backward windows \([u-d,u)\) with \(u=a_0,b\), \(d=\lceil\sqrt T/G^2\rceil\) for sufficiently large \(T\), and write \(\bar A_u=d^{-1}\sum_{s=u-d}^{u-1}A_s\). Use \(\epsilon_{a_0}=+1,\epsilon_b=-1\). For every retained heavy pair \((e,c)\) of R291 bank (7), both \(V_{e,c}\) and \(\|\mathbf1_c K\tau\|^2\) exceed \(1/(kG^2)\). Put
\[
 \omega_{e,c}=\sum_{i\equiv c\bmod e}(a_i-\bar a_{e,c})(K\tau)_i,\quad
 h_e=\frac e n\sum_{c:(e,c)\in\mathcal H}\omega_{e,c}\mathbf1_c,
 \qquad g_\pm=\sum_{e\in\mathcal D}P_e^\pm h_e .
\]
The factor \(e/n\) converts a class sum to its counting-norm representative. With \(L^u_{e,c}=(K\Pi_e\bar A_u)(c)\), \(\Pi_e=P_e^-+P_e^+\), the retained contribution is exactly
\[
 B_{\mathcal H}:=\sum_{\mathcal H}\omega_{e,c}(L^{a_0}_{e,c}-L^b_{e,c})
 =\sum_{u\in\{a_0,b\}}\epsilon_u\langle g_+-g_-,\bar A_u\rangle.             \tag{1}
\]
Equation (7) of the R291 bank report gives \(S_\sharp[\tau]=e_J[\tau]+B_{\mathcal H}+O_M(N/G+\sqrt k\,T^{-1/4})\). [R291 bank](gpt-weighted-shallow-receiver-load-291.md)

The norm of the entire retained probe matters for propagating (1). Let \(\mathcal A_e\) average on classes. Before centering and deletion each lift is \(\mathcal A_eD\), with \(P_e^\pm\mathcal A_eD=P_e^\pm D\). Centering subtracts \((\mathcal A_ea)\mathcal A_e K\tau\), of norm at most \(\sqrt{e/n}\|\tau\|_1\) since \(K\) commutes with \(\mathcal A_e\) and contracts. The squared norm of the deleted centered lift for order \(e\) is \((e/n)\sum_{\rm deleted}|\omega_{e,c}|^2\), bounded by \(\sum_{\rm deleted}V_{e,c}\|\mathbf1_cK\tau\|^2\). R291 bounds this last quantity **summed over orders** by \(O_M(G^{-2})\) using its two deletion thresholds. Orthogonality after projection gives
\[
 \left\|g_\pm-\sum_eP_e^\pm D\right\|
 \le \|\tau\|_1(\textstyle\sum_e e/n)^{1/2}+O_M(G^{-1})
 \ll \sqrt{k}\,T^{-1/2}+O_M(G^{-1}).                                      \tag{2}
\]
Here \(\|\tau\|_1=O(n^{1/4})\). Thus \(\|g_-\|+\|g_+\|=O_M(1)\), even for a growing number of selected classes.

On negative modes the cold update \(2x_{s+1}=x_s+K\phi^0(x_s)\) gives \(P_e^-x_{s+1}=-P_e^-A_s\). On positive modes \(P_e^+(x_{s+1}-x_s)=P_e^+A_s\). For any array of vectors \(z_j\), define the signed state tests \(b_j\) by
\[
 \sum_{j=0}^b\langle b_j,z_j\rangle
 :=\sum_{u\in\{a_0,b\}}\epsilon_u\left[
   \frac1d\sum_{j=u-d+1}^{u}\langle g_-,z_j\rangle+
   \frac1d\langle g_+,z_u-z_{u-d}\rangle\right].                         \tag{3}
\]
Then \(B_{\mathcal H}=\sum_j\langle b_j,x_j\rangle\) exactly, and \(\sum_j\|b_j\|\le 2\|g_-\|+4\|g_+\|/d=:B_0\). The negative sector uses the **successors** of the activation times. The positive sector leaves a signed boundary at each window, even if one window starts at zero. This derives the common state forcing without assuming a chord evolution for \(A_s\).

## Analytic separation of paths staying in low orders

Use the physical diagonal \(D_s=\operatorname{diag}((x_s+y_s)/(\phi^0(x_s)+\phi^w(y_s)))\), affine intercept \(\rho_s=\phi^0(x_s)-D_s x_s\), \(L_s=(I+KD_s)/2,\ \alpha_s=\rho_s(0)/2\). Thus \(x_{s+1}=L_sx_s+K\rho_s/2\). The common-mark response uses
\[
 F_0=0,\qquad F_{s+1}=L_sF_s+\mathbf1_{s<m}\alpha_sKe_0 .
\]
At \(b\) it gives \(F_b=P+Z\), from the marked drives on \([0,a_0)\) and \([a_0,m)\). In particular \(P=P_{b,a_0}F_{a_0}\) for the forward product, and \(x_b-F_b\) includes the true bulk and suffix drive. Use \(j^*\) zero off \(S\). On \(S\) its values for \(F_b(i)<0,=0,>0\) are respectively \(v_i\min(1,(\theta+\beta_i)/[-F_b(i)]),\,v_i,\,0\). Then \(-\langle F_b,j^*\rangle=\Theta+V-L\) with \(0\le L\ll_\varepsilon N/G\).

Form \(m_j\) by adding the marked tests at each time \(j\). Insert \(u_a\) at \(a_0\), \(u_b+j^*\) at \(b\), and \((+\xi_c,-\xi_c)/|B_h|\) at each \((l_i,e_i)\), \(i\in B_h\). The last source on the right lag leg is at \(e_i-1\). Set \(\mu_b=m_b,\ \mu_s=m_s+L_s^*\mu_{s+1}\) backwards. Summing the driven recurrence gives
\[
 D_{\rm sep}+L
 =W_{\rm pre}+W_{\rm int}+\langle F_b,j^*\rangle
 =\sum_j\langle m_j,F_j\rangle
 =\sum_{s<b} w_s,\qquad
 w_s=\mathbf1_{s<m}\alpha_s(K\mu_{s+1})(0).                              \tag{4}
\]
This is the maximal-comparator form of \(D_{\rm sep}=W_{\rm pre}+\langle Z_m,w\rangle-V_{\rm rem}-\Theta\). The R290 warm match contributes \(j^*-h\) on the adjusted interior and \(j^*\) on the prefix. Equation (4) uses their sum with the unadjusted \(W_{\rm int}\). Before this change the signed \(a_0\) terms in the adjusted interior expansion are \(-\langle x_{a_0},P_{m,a_0}^*u\rangle-\langle P_{b,a_0}x_{a_0},h\rangle\). The \(+F_{a_0}\) prefix pairs with the first of them as in R291. The original warm match enters once. [R291 marked work](gpt-signed-mark-prefix-threshold-291.md)

Let \(\mathcal P\) be the Fourier projection onto all orders at most
\[
 R=\left\lfloor\frac{\sqrt n}{d(n)G^2}\right\rfloor .
\]
This auxiliary space for the dynamics is independent of every price, receiver and bank selection. Eventually \(R\ge\sqrt T\) by \(d(n)=T^{o(1)}\), so it contains all the tests in (3). Its rank \(r_{\mathcal P}\le d(n)R\le\sqrt n/G^2\) counts the frequencies themselves. The constant mode is included. Set \(\lambda_b=b_b\) and, backwards for \(s<b\), set
\[
 \lambda_s=b_s+\mathcal P L_s^*\lambda_{s+1},\qquad
 k_s=K\lambda_{s+1},\qquad
 h_s=(I-\mathcal P)L_s^*\lambda_{s+1}
     =\tfrac12(I-\mathcal P)D_s k_s .                                     \tag{5}
\]
The time-indexed fields \(h_s\) are distinct from the warm comparator \(h\). Propagation inside \(\mathcal P\) is contractive, so \(\|\lambda_s\|\le B_0\). Pair (5) with \(x_s\) and sum from the common zero start. The exact ledger for the retained sum is
\[
 B_{\mathcal H}=\sum_{s<b}
 \left\{\underbrace{\langle x_s,h_s\rangle}_{\displaystyle
    \frac12\langle (I-\mathcal P)x_s,D_sK\lambda_{s+1}\rangle}
 +\alpha_s k_s(0)+\tfrac12\sum_{i\ne0}\rho_s(i)k_s(i)\right\}.             \tag{6}
\]
Both backward windows occur in the same \(\lambda\), with their original signed weights. The first term injects the actual high-order state at the last transition from outside to inside the projected evolution. Repeated earlier transitions are present in \(x_s\).

Two bounds pay the last two terms of (6), including their sums of absolute works. First \(|k_s(0)|\le\|\mathcal PKe_0\|\|\lambda_{s+1}\|\le\sqrt{r_{\mathcal P}/n}\,B_0\) by the unitary Fourier transform of the mark. R289's marked intercept formula gives \(\sup_s|\alpha_s|=O(1)\). Hence the total direct marked work over **all \(b\) times** is \(O(B_0 b\sqrt{r_{\mathcal P}/n})=O_M(N/G)\).

Second, for a single terminal test propagated back without new injections, the R289 midpoint loss and Pythagoras give
\[
 \|\lambda_{s+1}\|^2-\|\mathcal P L_s^*\lambda_{s+1}\|^2
 \ \ge\ \tfrac12\|\sqrt{I-D_s^2}\,k_s\|^2+\|h_s\|^2.
\]
Sum for each terminal test and superpose by the triangle inequality in the space-time counting norm. It follows that \((\sum_s\|\sqrt{I-D_s^2}k_s\|^2)^{1/2}\le\sqrt2 B_0\) and \((\sum_s\|h_s\|^2)^{1/2}\le B_0\). With R289's bound \(\sum_{s,i\ne0}\rho_s(i)^2/(1-D_s(i,i)^2)=O(1)\), Cauchy–Schwarz pays the bulk absolute work by \(O(B_0)\). This prices every path of the forcing that stays inside \(\mathcal P\), even when the chord repeatedly mixes its different orders. [R289 intercept and adjoint loss, (3)–(4)](gpt-signed-receiver-defect-289.md)

There is also an exact **common impulse** interpretation. Let \(\lambda_s^{\rm all}=b_s+L_s^*\lambda_{s+1}^{\rm all}\) with the same terminal test. The difference \(\lambda^{\rm all}-\lambda\) is driven backwards by \(+h_s\). Interchanging the finite time sums gives
\[
 \sum_{s<b}\langle F_s,h_s\rangle
   =\sum_{s<m}\alpha_s\big(K(\lambda^{\rm all}_{s+1}-\lambda_{s+1})\big)(0).
                                                                            \tag{7}
\]
Replacing \(F_s\) by \(x_s\) in the **summed** left side adds exactly the bulk work against that difference and its marked work on \([m,b)\). Full and compressed adjoints each obey the preceding bulk estimate. The R289 marked square-sum bound applies to each by the same loss with \(\rho_s(0)^2/(1-D_s(0,0)^2)=O(1)\). The change is \(O_M(1+\sqrt q)\). A uniform bound on \(\|F_s-x_s\|\) at each \(s\) alone would not justify summing that error over \(b\) times.

## The joint estimate and its first unpaid term

For the true inputs put
\[
 \mathcal J=e_J[\tau]-L+\sum_{s=0}^{b-1}
 \left\{w_s+\tfrac12
 \big\langle (I-\mathcal P)x_s,\,D_sK\lambda_{s+1}\big\rangle\right\}.       \tag{8}
\]
There is a two-sided comparison
\[
 |S_\sharp[\tau]+D_{\rm sep}-\mathcal J|
    \ll_M 1+N/G+\sqrt{k}\,T^{-1/4}.                                        \tag{9}
\]
Indeed (4) is exact, (6) has the bounds just proved, and (1) has the R291 class-deletion error. In (8), \(s\) indexes the transition that brings the high-order state into the bank. That state contains earlier impulses. To align by **source time**, (7) gives the same statistic up to \(O_M(1+\sqrt q)\) as
\[
 e_J[\tau]-L+\sum_{s<m}\alpha_s
 \left[K\left(\mu_{s+1}+\lambda^{\rm all}_{s+1}-\lambda_{s+1}\right)\right](0).
 \tag{10}
\]
Thus the overlap in (10) uses one signed sum at the mark on each original source time, with the *same* intercept on both legs. In particular a late entry into the bank can be credited to a pre-\(m\) source. No independent impulses or class distributions have been fitted.

**First failed comparison.** For a spatially constant scalar slope, the high-order term of (8) vanishes by orthogonality. The physical diagonal \(D_s\) depends on the site. Orthogonality applies before multiplication and leaves exactly \(\langle (I-\mathcal P)x_s,D_s K\lambda_{s+1}\rangle/2\) afterwards. Positivity of the physical mark intercept gives no ordering of this contraction relative to \(-w_s\). On \([m,b)\) the comparator source is zero while the high-order state can still enter the window. The finite test below isolates this failure. On any subsequence where \(|B_{\mathcal H}|\ge\delta N\), the signed high-order sum in (6) differs from \(B_{\mathcal H}\) by \(o_M(N)\). Thus low-order propagation alone cannot carry such a debit.

**One ranked estimate.** Prove \(\limsup_{M\to\infty}\limsup_{p\ {\rm qualifying}}[\mathcal J]_+/N=0\). This asks whether the signed sum of high-to-low contractions fits the actual remaining marked credit \(L-\sum_s w_s=-D_{\rm sep}\), including \(e_J[\tau]\) on the debit side. It permits cancellation at a given time and across times. Only orders \(>R\) in the physical state at the indicated transition can produce an unpaid window contribution. Its joint upper bound remains open.

By (9) and the Lipschitz positive part this estimate is equivalent to the R291 audit's boxed test. The return from the original charged score also uses its bank-depth cost \(O_M(N/G)\), endpoint, lag and suffix bounds \(O(1+N/\sqrt G)+O_M(N/G)\), and the signed \(-D_\Delta\) where \(D_\Delta=\langle t,K(a(Q_--P_\Lambda)U)\rangle-J_{\rm tail}\). All normalized errors vanish at fixed \(M\). The original R287 (7) uses \(Z_{287}=+U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C} b_{d(y)}(y)\,dy\) and one complete \(P_M^*\). Restoring the levels in the score adds \(E_{\rm few}+E_{287}\) with their signs. In the donor residual \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\) the comparison therefore contributes \(+2E_{\rm few}+2E_{287}\). Keep \(\mathcal V=\sum_Sv_i(( [z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+)\), including the original price and slack on all zero, negative, deep and trimmed rows. The inherited norm activity or matched smooth signed activity, pre-\(3T\) drift, signed first-rectangle prefix with matching payments, and both exterior Schur legs and Gram cuts remain downstream premises. R287's lower comparison with \(H\) still predicts positive excess on a cofinal decision family at sufficiently large fixed \(M\), should such a family exist. [R287 transfer and premises](gpt-signed-high-component-crossings-287.md) · [R290 audit](gpt-independent-audit-290.md)

## Finite interval evidence

The new 1024-bit Arb replay uses \(p=181,n=90,T=5,\eta=119/1000,M=2\), both physical zero starts, the archived masks and receiver and the illustrative lags \(B_f=\{1\}, B_h=\{2\}\). Here \(a_0=2,m=18,b=20\). It uses the archived backward window length two at both endpoints. The asymptotic early block is empty at this prime. All displayed decimals below are rounded from outward enclosures. Each equality check requires a residual enclosing zero with absolute upper bound below \(10^{-50}\).

**Prescribed finite bank.** With order list \(\{2\}\) the shallow bank is empty on this timing, including its Gram correction. The maximal-comparator shortage is zero, and \(-0.271580<D_{\rm sep}<-0.271577\). The first two individual pooled works \(w_0,w_1\) exceed \(0.01035,0.01380\) respectively, and \(w_2<-0.00336\). Thus the full signed sum can pass despite positive equal-time works on the actual marked drive. There is no nonzero prescribed heavy class in this control.

**Nonempty class control on the same orbit.** To test the bank transport on a nonzero field we used all orders \(2\le e\le10\) dividing 90, namely \(2,3,5,6,9,10\), with the corresponding finite shallow width and heavy cutoff. Here \(\mathcal P\) contains all orders through 10 including the constant. This finite choice tests the identities and the sign mechanism. It is distinct from the growing \(R\) and the prescribed residual bank. The mask, full receiver, frozen sites, original complementary and price probes, all time histories and both backward windows are the same as above. The retained set consists of the single pair \((e,c)=(2,1)\). The window and spatial values refer to this enlarged bank. The exposed marked trace still refers to the original comparator.

| Counting-norm quantity | Rounded value |
|---|---:|
| Retained paired window \(B_{\mathcal H}\) from the two activation means | \(+0.000595971837\) |
| High-order state entering the low-order transport, summed over time | \(+0.003392609632\) |
| Direct marked work within the low orders, all times | \(-0.002549905812\) |
| Bulk work within the low orders, all times | \(-0.000246731984\) |
| Spatial \(e_J[\tau]\), separate from the window | \(-0.000536427031\) |
| Part of the high-order sum carried by the common pre-\(m\) impulses in (7) | \(+0.002216836322\) |
| Its remaining bulk and suffix work | \(+0.001175773310\) |

The last two entries sum to the high-order contribution. The first three work contributions in (6) sum to the retained window, which has the opposite sign from the sum of its confined direct and bulk works. At transition \(s=m\) the high-order entry exceeds \(0.0013253\) although \(w_m=0\). At the common source time \(s=1\), the window contribution of \(\alpha_s[K(\lambda^{\rm all}_{s+1}-\lambda_{s+1})](0)\) exceeds \(0.00006288\) **and** \(w_1>0.01380\). On these fields the mark does not impose opposite signs on the two legs of (10). This sign witness applies to the enlarged finite bank. The prescribed asymptotic joint sum remains open.

The checker evaluates (1) from the true class value of each \(K\Pi_e(\bar A_{a_0}-\bar A_b)\), (3) from the shifted states, and (6) from the backward compressed adjoint. It checks the positive- and negative-sector activation identities on the full respective sectors at every step, including positive modes outside the retained finite class. It evaluates (7) both ways and checks the exact correction for replacing \(F_s\) by \(x_s\). The published R291 seven bank records also replayed byte for byte, and the marked replay reproduced its \(p=181\) and \(2069\) controls. [Verification script](paley-292-joint-pooled-window-credit-verify.py)

**Floating evidence.** An exploratory float64 calculation located the finite class and marked-time signs. All numerical claims above were rechecked with Arb.

**Model evidence.** No synthetic symbol, independently prescribed endpoint or free time drive is used. The enlarged finite bank is an alteration of the tested order list on one true trajectory.

## Replay

Run these commands from the repository root using the project virtual environment.

~~~sh
set -eu
set -o pipefail
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -B research/paley-292-joint-pooled-window-credit-verify.py
.venv/bin/python -B research/paley-291-weighted-shallow-receiver-load-verify.py |
  cmp - research/paley-291-weighted-shallow-receiver-load-interval.jsonl
.venv/bin/python -B research/paley-291-signed-mark-prefix-threshold-check.py
pandoc -f markdown+tex_math_single_backslash -t json research/gpt-joint-pooled-window-credit-292.md > /dev/null
~~~

The new checker verifies the seven mission source pins, the R291 coordinator record and checkpoint, and the R290/R291 proof-and-code hash maps. The replay checks finite identities and signs. The estimates in (2) and (9) are analytic.

## Verdict

The retained paired windows admit the same physical forcing as the pooled mark after the exact one-step and boundary transfers in (3). Propagation confined to orders at most \(R\) costs \(O_M(1+N_T/G)\). Retire the proposed payment by a common mark confined to those orders. The first unpriced term is the signed transfer from orders \(>R\) in (8), or its aligned common-source trace in (10). A finite altered bank exhibits the missing sign. The joint estimate, R287 (7), qualifying-family existence, growing energy, ordered Jacobi and the ordinary prime theta limit remain open.
