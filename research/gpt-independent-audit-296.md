# Independent audit of Paley R296

**R296 proves a stronger upper bound for the squared mass of the closed subthreshold receiver set, including on exceptional primes.** R295 gave \(O_\eta((\delta\varepsilon M)^{-1})\) from a weighted absolute row estimate. R296 gives \(O_\eta((\delta\varepsilon M)^{-2})\) from a counting-\(\ell^2\) estimate for the actual common sender. It also improves the complementary receiver error from \(O_{\eta,\varepsilon}(\sqrt{e_M})\) to \(O_{\eta,\varepsilon}(e_M)\), where \(e_M=M^{-1}+1/\log(2+M)\).

**The translated-pair inequality is an independent lower-bound criterion. Its right side has no proved uniform positive margin on a specified cofinal prime class.** It couples overlap of two copies of the original receiver with the translated energy of the same masked sender. The depth argument establishes an obstruction to obtaining that margin from middle–middle overlap. The signed work on R295’s crowded, low-loss cells, its comparison with the persistent minority mass and pooled credit, and original R287 (7) remain open.

## Reviewed family and limits

Use counting norms, genuine primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(q=\lfloor a_0/G\rfloor\). For a primitive generator \(g_*\), the symmetric circulant \(K\) has symbol \(\chi_p(1-g_*^{2k})\). It kills the constant mode, has modulus one at every other frequency, and satisfies \(L_K=\sqrt n\max_{ij}|K_{ij}|=O(1)\).

The cold and warm midpoint orbits start at zero with the same unit mark and respective bulk floors \(0\) and \(1/(nT)\). Write \(A,C\) for the cold negative and positive factors and \(c\) for the warm positive factor. With \(I=(a_0,b)\cap\mathbb Z\), \(\Omega=\sum_{s\in I}c_s\), and \(\theta=\eta(b-a_0)/\sqrt n\), use the original off-mark hinge
\[
g_i=[-x_b(i)-|x_{a_0}(i)|-\Omega_i-\theta]_+,\qquad g_0=0.
\]
Qualification requires \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\), \(H=\|g\|\ge\varepsilon N\), and nonpositive cold visits throughout \(I\) on \(S=\operatorname{supp}g\). Write \(v=g/H\), \(r_i=-x_b(i)\) on \(S\), and \(U=A_b-A_{a_0}\). In particular \(r_i>\theta\), \(\theta\sqrt{|S|}\le\|x_b\|\), and \(H>0\).

The energy and marking parameters, \(\eta,\varepsilon>0\), and \(0<\delta<1\) are fixed. Every prime limsup below is along qualifying primes at **sufficiently large fixed \(M\)**. Only afterwards is \(M\) sent to infinity. A finite or empty intersection at one \(M\) has no cofinal test there. The estimates establish neither existence of a qualifying sequence nor a last prime uniform in \(M\).

## The counting estimate for the physical sender

I checked the expansion against the R275–R280 endpoint and occupation equations and the R283 price. Split \(A_b=u_0+u_1+u_2\) at
\[
t_0=(TG^2)^{-1},\qquad
t_1=\max\!\left(t_0,\frac{2L_K\|A_b\|^2}{\eta(b-a_0)}\right),
\]
assigning ties to the lower piece. The prefix water clip is \(B=((A_{a_0}-u_1)_+-s)_+\) at the least \(s\ge0\) with \(L_K\|B\|_1\le\eta(b-a_0)/4\). Thus \(F=u_1-A_{a_0}+B=\gamma(u_1-A_{a_0})\), with \(0\le\gamma\le1\) and zero quotient at a zero denominator.

Set \(q_0=M^{-3}/T,\ q_1=M/(4\sqrt T)\), \(m_0=\gamma\mathbf1_{|F|>q_0}\). The R283 mask is \(a=\mathbf1_E m_0\), with \(E=\{W\le M^3|U|,\ q_0<s'\le q_1\}\), \(s'=r\) on \(S\) and \(s'=|U|\) elsewhere. Here \(W\) uses both floors’ positive factors on the original two endpoint intervals and the scaled interior mean. The R295 keep mask retains off-mark sites of \(E\) where the maximum positive factor, over **both floors and both clocks** \(a_0-j,b-j\) for \(\lfloor T^{3/20}\rfloor<j\le q\), is at most \(T^{-3/40}|U_i|\). The audited cost is \(\|(a-a_{\rm keep})U\|\ll_M T^{7/40}=o_M(N)\). Use \(\psi=a_{\rm keep}U\) and \(Y=-K\psi\).

For \(R\le r_i<2R\) on the original dyadic blocks, write
\[
h_R=\max(q_0,M^2T^{-3/2}/R^2),\qquad
\Gamma_R=m_0\mathbf1_{\{|F|\le h_R,\ W\le G^3|F|\}}.
\]
The full signed price on this row is
\[
\pi_i=\beta_i+\theta-(KB)_i+
 \big(K[(1-\Gamma_R)u_2]\big)_i
 -\mathbf1_{r_i\le M\theta}\big(K[m_0\mathbf1_Xu_2]\big)_i .
\]
Here \(\beta_i\) sums \([y_s(i)]_+\) over \(s\in I\) satisfying all three strict gates
\[
s<b-\lfloor\sqrt T/G\rfloor,\quad |x_s(i)|<G^2r_i/\sqrt T,\quad
J_0^{-1}\sum_{j=0}^{J_0-1}|x_{s+j}(i)|<r_i/G,\qquad
J_0=\max(1,\lfloor\sqrt T/G^3\rfloor).
\]
The rectangle \(X\) requires \(W\le M^3|U|\), \(|F|>q_0\), \(W>G^3|F|\), \(\gamma>1/G\), \(U>0\), \(0<u_2\le Mt_1\), and \(A_{a_0}\le M^3u_2/G^2\). Its support is disjoint from that of \(\Gamma_R\). The remaining deep coefficient in the price is between zero and one. Flatness therefore bounds its signed image by \(\theta/2\) in absolute value, and bounds \(|KB|\) by \(\theta/4\). This verifies \(\pi_i\ge\beta_i+\theta/4\) with the rectangle subtraction present.

On \(S\), the exact endpoint identity is \(U_i=g_i+\theta+\Omega_i+[x_{a_0}(i)]_+\). Putting \(F_{\rm lo}=F\mathbf1_{|F|\le q_0}\), direct multiplication gives
\[
m_0U=U+B-(1-m_0)(u_0+u_2)-F_{\rm lo}.
\]
Subtracting the price from the actual field gives
\[
\begin{aligned}
Y_i-g_i-\pi_i
 &=\Omega_i-\beta_i+[x_{a_0}(i)]_+-D_i+e_i,\\
D_i
 &=\big(K[(m_0-\Gamma_R-\mathbf1_{r_i\le M\theta}m_0\mathbf1_X)u_2]\big)_i,\\
e&=-(I+K)U+
 K\big((1-m_0)u_0+F_{\rm lo}+m_0\mathbf1_{E^c}U+(a-a_{\rm keep})U\big).
\end{aligned}
\]
In particular the two \(-KB\) terms cancel. The rectangle subtracts a sender coefficient *inside* \(D_i\). Taking absolute values of the original deep edges before this subtraction would lose the cancellation.

The ordinary errors have the required counting-norm bounds. R277 (7) gives \(\|\mathbf1_S(\Omega-\beta)\|\ll_\eta1+N/G\), and the first cold visit at \(a_0+1\) gives \(\|\mathbf1_S[x_{a_0}]_+\|\le1\). The endpoint identity for \((I+K)U\) includes both the positive-sector velocity difference and the constant mode, with total cost \(O(1+T^{1/16})\). Also \(\|u_0\|\ll N/G\). At \(q_0\), terminal clipping costs \(O(N/M^{3/2})\). For the prefix, taking \(j\asymp a_0/M^2\) preceding steps in R275’s clip estimate gives
\[
\sqrt{2j}+(q_0\sqrt n)^{1/2}(a_0/j)^{1/4}\ll N/M.
\]
This handles small \(F\) even when the individual endpoint heights are large. On the low or time-rejected part of \(E^c\), R280 (D) gives \(\limsup_p\|U_L\|/N\ll_\eta M^{-1}\). On the remaining high part \(C\), \(\|U_C\|_1\le q_1^{-1}\sum s'_j|U_j|\ll N^2/q_1\). Flatness gives \(O_\eta(\theta/M)\) per row, hence \(O_\eta(N/M)\) on \(S\).

**The decisive estimate is for \(D_i\).** Its multiplier lies in \([0,1]\), so \(|D_i|\le L_K\|u_2\|_1/\sqrt n\le\theta/2\). This pays \(r_i/(2M)\) on \(r_i>M\theta\). On the closed strip \(r_i\le M\theta\), I obtain the following three bounds.

| Deep donors | Bound on their contribution |
|---|---|
| \(W\le G^3|F|\) | Only \(|F|>h_R\) survives. Flatness and \(\sum_{|F|>h_R}u_2\le\|u_2\|\|F\|/h_R\) give \(O(N^2/(\sqrt n\,h_R))\ll_\eta r_i^2/(M^2\theta)\ll_\eta r_i/M\). This uses the actual row-dependent \(R\), including the floor in \(h_R\). |
| \(W>G^3|F|\), \(W>M^3|U|\) | This is one common sender on the strip. On a deep donor, \(U=u_2-A_{a_0}\) and \(m_0u_2\le |F|+|U|\). R276 (3) bounds the rejected \(F\)-norm by \(O(N/G)\), and R280 bounds the rejected \(U\)-norm. Apply counting contraction to the common sender before restricting to \(S\). |
| \(W>G^3|F|\), \(W\le M^3|U|\) | The pieces \(m_0\le1/G\) and \(u_2>Mt_1\) cost at most \(\theta/(2G)\) and \(\theta/(2M)\) per row. On the rest, \(G^2A_{a_0}<M^3|U|\). At fixed \(M\), eventually \(M^3/G^2<1\), which forces \(U=u_2-A_{a_0}>0\) and \(A_{a_0}<M^3u_2/G^2\). Every test of \(X\) holds, and the residual coefficient is exactly zero. |

Using \(\|r\mathbf1_S\|\ll N\) and \(\theta\sqrt{|S|}\ll N\) proves
\[
\limsup_p\frac{\|\mathbf1_S(Y-g-\pi)\|_2}{N}\ll_\eta M^{-1}.
\]
On \(B_\delta=\{i\in S:Y_i\le\pi_i+(1-\delta)g_i\}\), each row contributes at least \(\delta^2g_i^2\) to the squared error, including equality. Consequently
\[
\boxed{\displaystyle
\limsup_p b_\delta=\limsup_p\sum_{B_\delta}v_i^2
 \ll_\eta(\delta\varepsilon M)^{-2}.}
\]
The counting estimate is the new input. Squaring R295’s weighted first moment would not establish it.

For the complementary sign, put \(s_i=g_i+\pi_i\) and use the original selector \(\nu_i=\mathbf1_{i\in S,z_i>0}v_i/\max(s_i,z_i)\), extended by zero. The branches \(z_i\le0\), \(0<z_i<s_i\), and \(z_i\ge s_i\) all give \(|v_i-\nu_i z_i|\le |z_i-s_i|/H\) on \(S\), and \(H\nu_i\le1\). R283’s counting estimate for \(z-Z\), \(Z=-K(aU)\), retains the original even Schur lift, closed spectral window, coefficient and displacement cuts. Combining it with the keep cost and the counting estimate above gives \(\|v-\nu z\|=O_{\eta,\varepsilon}(e_M)\) in prime limsup. The actual early mean \(f\) has \(Kf+Z=o_M(N)\). Therefore \(t=\nu Kf\) satisfies \(\limsup_p\|t+v\|\ll_{\eta,\varepsilon}e_M\). The late leg still uses its own mean.

## Independent lower bound and its obstruction

For a nonzero cyclic shift \(d\), let \(J_d=\sum_i\min(v_i^2,v_{i+d}^2)\). For an adaptive symmetric set \(\mathcal F\) of nonzero frequencies, use the unitary DFT and put
\[
D_{d,\mathcal F}
 =\sum_{k\notin\mathcal F\cup\{0\}}
   4\cos^2(\pi kd/n)|\widehat\psi(k)|^2.
\]
I obtain R296 (2) with its stated constant:
\[
 b_\delta\ \ge\ \frac12
 \left[J_d-\frac{D_{d,\mathcal F}}{4(1-\delta)^2H^2}\right]_+,
 \qquad 2\|\psi\|\sqrt{|\mathcal F|/n}\le\theta/2.
\]

Indeed \(Y+T_dY=-K(\psi+T_d\psi)\). The discarded output packet has sup norm at most \(\theta/2\), the zero mode vanishes, and the remaining squared norm is exactly \(D_{d,\mathcal F}\). At two strictly superthreshold receivers, the two prices supply at least \(\theta/2\). The remaining field exceeds \((1-\delta)H(v_i+v_{i+d})\) there. The pair weight is at most \((v_i+v_{i+d})^2/4\). All other positive-weight pairs can charge a closed bad endpoint, once in each of its two positions, at total cost at most \(2b_\delta\). This includes the half-turn \(2d=0\). The proof uses the price floor and the true Fourier multiplier independently of the row approximation.

The obstruction uses the **input** of that same Fourier calculation. Let \(S_1=S\cap\{r\le t_1\}\). For sufficiently large fixed \(M\), eventually \(q_1\ge t_1\) and \(r>\theta>\max(t_0,q_0)\). On \(S_1\), \(u_1=r\), \(U\ge g+\theta>0\), \(B=0\), and \(m_0=1\). Failure of full retention there is paid either by \(U_L\) or by \((a-a_{\rm keep})U\). Thus
\[
\limsup_p m_{\rm lost}
=\limsup_p\sum_{i\in S_1:a_{\rm keep}(i)\ne1}v_i^2
\ll_{\eta,\varepsilon}M^{-2}.
\]
For \(|\mathcal F|\le\lfloor T^{3/2}/G^2\rfloor\), removing \(\mathcal F\) **and the zero mode** from the translated input costs \(O_\eta(\theta/G)\) per coordinate. On two fully retained middle receivers the input sum is at least \(g_i+g_{i+d}+2\theta\). Hence \(D_{d,\mathcal F}/(4H^2)\ge J_d^{11}-2m_{\rm lost}\), where \(J_d^{11}\) counts middle–middle overlap. For the more general admissibility condition in (2), the input projection costs at most \(\theta/2+2\|\psi\|/\sqrt n<2\theta\) eventually, which also suffices.

It follows that a bracket of at least \(2c>0\) requires
\[
J_d-J_d^{11}\ge (2\delta-\delta^2)J_d
       +2c(1-\delta)^2-2m_{\rm lost}.
\]
This is a necessary amount of overlap incident to \(r>t_1\). Small translated energy outside an admissible packet is a further requirement. Neither follows on a named prime class from the frozen sources. A class with the uniform margin has only finitely many qualifying primes at each sufficiently large fixed \(M\), by the upper bound. R295’s weaker upper bound already sufficed for that conditional exclusion. The divisor gap does not supply the margin.

## Signed transfer to original R287 (7)

The inclusive lag blocks remain \([1,\lfloor q/4\rfloor]\) and \([\lceil3q/4\rceil,q]\), both using \(a(x_{a_0-j}-x_{b-j})\). The negative-sector successor windows have signs \(+\) at \(a_0\) and \(-\) at \(b\). Each positive-sector window retains both boundaries. Each late lag injects \(+\xi_c,-\xi_c\) at \(a_0-j,b-j\), with \(\xi_c=(Q_--P_\Lambda)aKt\) on the full input and last right-leg source time \(b-j-1\). Gathering at \(m=b-q\) restores \(\sum_{j>m}\langle b_j,x_j-x_m\rangle\). The marked tests pull back through the homogeneous adjoint suffix, giving the original pooled work \(D_{\rm sep}=\sum_{s<b}w_s-L\).

With \(u=x_b-x_{a_0}\), \(Q=Q_-\), \(Q_c=Q-P_\Lambda\), I get the following **old minus new** difference on replacing the complementary endpoint term:
\[
-\langle t+v,KaQ_cu\rangle
+\langle v,KaQ_c(u+U)\rangle
+\langle v,Ka(I-Q)U\rangle
-\langle v,K((a-a_{\rm keep})U)\rangle .
\]
The four costs come respectively from the improved sign estimate, \(Q_c(u+U)=Q_c(C_b-C_{a_0})\) and endpoint speed, the positive sector **and constant mode**, and the genuine sender deletion. On exceptional primes the leading expression is therefore
\[
\langle v,Y\rangle-P_M^*
  +e_J[\tau]-\langle g_-,u\rangle+\langle v,K(aP_\Lambda U)\rangle .
\]
Only the residual bank uses \(\tau=t\mathbf1_{\theta<r\le G\sqrt{k}\theta}\), including the Gram coefficient on \(aK\tau\) at sites chosen on the full input. An empty residual bank kills its work and Gram term. Controlling the projected correction requires a separate estimate. On the **entire** divisor gap \((\sqrt T/(d(n)G^4),\sqrt T]\), rank and Fourier flatness give \(\|aP_\Lambda\|\ll_M G^{-2}\). The projection carries the full original mask \(a\). Ford’s quoted result concerns ambient prime density and supplies no bound on the proportion of qualifiers among the exceptions.

The bank lag and positive-sector restorations enter positively. The complementary receiver correction is \(-D_\Delta\), with \(D_\Delta=\langle t,K(aQ_cU)\rangle-J_{\rm tail}\). Its lag, endpoint, bulk and restored suffix terms enter positively. The whole-score correction is \(+e_L+e_0+e_\Lambda-e_r-E_{\rm few}-E_{287}\), where \(e_r=D_+-D_-\). The complement restores \(-e_0-e_L\). Original sorted matches include zero-height partners and both gross crossing orientations. Thus
\[
Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy .
\]
Restoring heights adds \(+E_{\rm few}+E_{287}\) to the score and \(+2E_{\rm few}+2E_{287}\) in \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\).

There is **one full price** \(P_M^*=\sum_Sv_i\pi_i=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\). Deep and trimmed rows retain it. Every original row retains its slack \(v_i\bigl(([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\bigr)\), including zero and negative Schur rows. The activity or matched signed-activity premise, pre-\(3T\) drift, first-rectangle signed prefix and matching payments, and both exterior Schur legs and Gram cuts retain their inherited scope.

Consequently the unpaid test is still
\[
\limsup_{M\to\infty}\limsup_{p\to\infty\ {\rm qualifying}}
 \frac{[W^*+e_J[\tau]+\sum_{s<b}w_s-L]_+}{N}=0,
\]
with R295’s original probes and paid deletions in \(W^*\). The inherited two-sided transfers and the 1-Lipschitz positive part relate this to \([Z_{287}-P_M^*]_+/N\) in R287 (7). R296 supplies no payment for the residual signed recent work in R295 (10). Even payment of that term would leave the persistent minimum against the pooled credit.

## Frozen replay evidence

All **565 distinct paths** matched sibling `audit-frozen.json` before and after replay. The seven mission source pins, coordinator pin and checkpoint pin also matched. The manifest SHA-256 was `91ce727ed75cba545146122af56983ecc35e4e56c13f76f2186462ea49a25adf`. The reviewed R296 report SHA-256 was `9d4f8982d5c2f9df2dc3c6704a341eaa657a083b47db4ed8d2af9cc8884d9012`.

I ran all three offered R296 commands from the copied isolate using `/Users/lyuyuwei/Paley/.venv/bin/python -B`, with single-threaded numerical libraries. All exited successfully.

| Evidence | Replay result | Scope |
|---|---|---|
| Exact rational | 3,456 donor identities, including 24 forced signed-rectangle cancellations. The four-site shift gave \(b_{1/2}=1/2\) at equality in the pair-count bound and \(b_{1/2}=1\) on the closed-threshold tie fixture. | Scalar algebra and sharpness of the directed-pair factor in the model. |
| 1024-bit Arb | At \(p=53,97,181\), there were two receivers each. Before keep, the bad masses were \(1,0,1\). The certified lower masses for every even submask were \(1,0,1\). All \(25,47,89\) nonzero-shift identities passed, as did the signed row identities within \(10^{-50}\). | Genuine finite endpoints and prices. The prescribed long-lag lists are empty. The zero lower certificate at \(97\) only gives the trivial lower bound across submasks. |
| Independent 1024-bit Arb cross-check | Reusing the frozen small-orbit states, I rebuilt the kernel by a direct cosine sum from the integer residue symbol, formed the sender and signed prices, and recovered \(2,0,2\) bad rows. Comparing spatial input and output energies with the spectral sum gave zero-containing residuals below \(10^{-50}\) on **5,619** shift–packet combinations. Of these, **250** met the price condition and passed the pair inequality. | Empty packets and every single conjugacy orbit of nonzero frequencies, including the self-conjugate frequency. |
| Independent rational stress test | 49,092 deep-multiplier bounds passed. The test included 120 forced-cancellation cases with \(M^3<G^2\), and 63 cases outside that regime where the other gates alone failed to force \(X\). | Checks the donor algebra and the need for the eventual fixed-\(M\) step. |

The binary64 replay used the genuine prime \(1{,}032{,}193\), generator \(11\), \(n=516{,}096\), \(T=81\), and the two actual envelope clocks \(a_0-2,b-2\). It returned \(\|x_b\|^2/\sqrt T=0.6273232049\), \(H/N=0.001704825416\), and 150 receivers with maximum interior cold value \(-0.001223426811\).

| \(M\) | Kept / removed sender sites | Closed bad rows | Minimum threshold margin | \(\|\mathbf1_S(Y-g-\pi)\|/N\) | All-shift normalized cost lower bound after any 37 mode removals |
|---:|---:|---:|---:|---:|---:|
| 4 | 212,519 / 9,372 | 0 | 0.00057932805 | 0.00374154041 | 20,498.9661 |
| 16 | 243,827 / 21,830 | 0 | 0.00056897231 | 0.00374304573 | 20,539.2730 |
| 64 | 243,837 / 22,565 | 0 | 0.00056747687 | 0.00374437289 | 20,539.4398 |

The largest nonzero-shift overlap was \(0.08595584572\) at \(d=96{,}514\). The maximum row reconstruction residual was \(2.385\times10^{-18}\). All receivers were fully retained in \(S_1\). The deep donor set, rectangle and positive gated debit were empty. Here \(q=2\), so the early lag block is empty. This run measures the physical row statistic at one prime; it supplies no full-window or asymptotic counterexample.

I also replayed the R295 interval checker, the R295 sender-restoration checker, and the original R287 crossing checker. The R295 runs recovered the 68 physical chord inequalities and the illustrative \(p=181\) complementary excess \(-0.2566831230746389\), with two-window row error \(0.2765808271312001\) below \(0.4141220336107956\). The R287 output matched all eight frozen JSONL records byte for byte.

**Decision.** Carry forward (A), (C), and the translated-pair criterion with its middle-depth obstruction. A class-specific exclusion still requires an independent positive margin for the actual masked sender on that class. For the remaining primes, R295 (10) and the persistent pooled comparison are the outstanding signed estimates. Cofinal qualification, R287 (7), growing energy, ordered Jacobi and the ordinary prime theta limit remain open.
