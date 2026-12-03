# Paley R294 independent audit

**Verdict.** R294 proves a new subscale deletion from the signed bank on the genuine warm trajectory. The first \(\lfloor N^2/(kG^2)\rfloor\) transitions cost \(O_M(N/G+\sqrt{k})\) **in signed total**. On the remaining common horizon, the receiver positives and specified large or recently sign-changing entries cost \(O_{M,\eta}(N/G+\sqrt{k}\,T^{-1/4})\) **in absolute classwise work**. The latter bound applies even when both signs survive in a class. The full marked credit carries through exactly. **Payment of the surviving minority masses by that credit, and hence R287 (7), remains open.**

I reviewed the single R294 report for `cand:delayed-window-negative-tail` against the frozen R293 and R292 reductions and original R287 (7). I also checked the common-time and centered-quotient draft arguments used below. Those drafts already contain the endpoint move and centered representation. R294’s additional estimates are the growing-prefix bound and the deletions inside genuinely mixed classes. The source-time coupling to the pooled mark was established in R292. [R294 report](research/gpt-warm-class-signed-mixing-294.md) · [Independent R293 audit](research/gpt-independent-audit-293.md) · [Independent R292 audit](research/gpt-independent-audit-292.md) · [Original R287 comparison](research/gpt-signed-high-component-crossings-287.md)

## Physical scope and probes

Use counting norms, genuine primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\), and \(m=b-q\). Both midpoint orbits start at zero and use the genuine symmetric Paley \(K\). The cold \(x\) and warm \(y\) have the same unit mark and respective bulk weights \(0\) and \(1/(nT)\). With \(I=(a_0,b)\cap\mathbb Z\), put
\[
 A_s=(\phi^0(x_s)-x_s)/2,\quad c_s=(\phi^w(y_s)+y_s)/2,\quad
 \theta=\eta(b-a_0)/\sqrt n .
\]
The hinge is \(g=[-x_b-|x_{a_0}|-\sum_I c_s-\theta]_+\) off the mark, with \(g(0)=0\). Qualification requires \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and \(H=\|g\|\ge\varepsilon N\), for fixed positive \(\eta,\varepsilon,c_*,C_*\). Write \(v=g/H\), \(S=\operatorname{supp}v\), and \(r_i=-x_b(i)\) on \(S\).

Both inclusive lag blocks survive:
\[
 B_f=[1,\lfloor q/4\rfloor],\qquad B_h=[\lceil3q/4\rceil,q],\qquad
 t=\nu K\mathbb E_{j\in B_f}a(x_{a_0-j}-x_{b-j}),\qquad
 \xi_c=(Q_--P_\Lambda)aKt .
\]
Here \(\nu_i=v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. The R283 mask \(a=\mathbf1_E m_0\) retains \(W\le M^3|U|\), \(M^{-3}/T<s'\le M/(4\sqrt T)\), the even lift, and both coefficient and displacement Schur cuts. The complementary probe \(\xi_c\) uses **full \(t\) and the full original bank \(P_\Lambda\)**.

Only the bank pairing uses \(\tau=t\mathbf1_{\theta<r\le G\sqrt{k}\theta}\). Its \(k\) exact orders survive the R288 good-divisor deletion and the R289 strict multiplicity test. Both R291 class tests, mask variance and squared \(K\tau\) load, must exceed \(1/(kG^2)\). The sites \(J'\) selected with full input, the mask, and \(U=A_b-A_{a_0}\) stay fixed. The signed Gram correction uses the coefficient evaluated on the shallow input:
\[
 e_J[\tau]=-\left\langle
 I_{J'}(I_{J'}^*Q_-I_{J'})^{-1}I_{J'}^*Q_-(aK\tau),P_\sharp U
 \right\rangle .
\]
For \(k=0\) the bank window and Gram correction vanish. The marked comparison still applies.

## What moves to \(m\), and what pays for the suffix

For \(d=\lceil\sqrt T/G^2\rceil\), both original cold activation windows are \([u-d,u)\), \(u=a_0,b\). Let \(h_e\) be the class lift with value \((e/n)\sum_{i\in C}(a_i-\bar a_C)(K\tau)_i\) on each retained class \(C\), zero on the others, and \(g_\pm=\sum_eP_e^\pm h_e\). The identities \(P_e^-A_s=-P_e^-x_{s+1}\) and \(P_e^+A_s=P_e^+(x_{s+1}-x_s)\) give the actual readout
\[
 B_{\mathcal H}=\sum_j\langle b_j,x_j\rangle
 =\sum_{u=a_0,b}\epsilon_u\left[
 \frac1d\sum_{j=u-d+1}^{u}\langle g_-,x_j\rangle+
 \frac1d\langle g_+,x_u-x_{u-d}\rangle\right],
 \qquad(\epsilon_{a_0},\epsilon_b)=(+1,-1).
\]
Thus both signed boundary differences enter before gathering. For the **bank**, keep \(b_j\) at \(j<m\) and put \(\widetilde b_m=\sum_{j=m}^b b_j\). The exact late error is \(\sum_{j>m}\langle b_j,x_j-x_m\rangle\), including a boundary difference whose gathered coefficient can cancel. The audited cold speed on \([m,b)\) is \(O(1/N)\), and R292 gives \(\sum_j\|b_j\|=O_M(1)\). The late error therefore costs \(O_M(q/N)\). Replacing gathered cold states by warm states costs another \(O_M(1)\), since \(\|x_j-y_j\|^2\le2j/T\). Consequently
\[
 B_{\mathcal H}=\sum_{j\le m}\langle\widetilde b_j,y_j\rangle+O_M(1+N/G).
\]
This pays the change in the **combined physical readout**. Late high-to-low work in the R293 representation can still be nonzero.

For the **marked comparison**, the state is the original response \(F_0=0\),
\[
 D_s=\operatorname{diag}\frac{x_s+y_s}{\phi^0(x_s)+\phi^w(y_s)},\quad
 L_s=(I+KD_s)/2,\quad
 F_{s+1}=L_sF_s+\mathbf1_{s<m}\alpha_sKe_0,\qquad
 \alpha_s=(\phi^0(x_s)-D_sx_s)(0)/2 .
\]
Let \(u_j^0\) contain \(-N_{a_0}l_B\) at \(a_0\), \(+N_bl_D\) at \(b\), and \(+\xi_c,-\xi_c\) at \(a_0-j,b-j\) with weights \(1/|B_h|\), where \(N_s=\operatorname{diag}\mathbf1_{x_s<0}\). The last right-leg source time is \(b-j-1\). Since \(F\) propagates homogeneously after \(m\), its late probes require **adjoint pullback** by \(P_{j,m}^*=(L_{j-1}\cdots L_m)^*\).

The row comparison at \(m\) uses the original \(S,v,C_i=\theta+\beta_i\) and the hinge at **\(x_b\)**. On a negative \(F_m(i)\) take \(j_i^m=v_i\min(1,C_i/[-F_m(i)])\), at zero take \(v_i\), and elsewhere take zero, with zero off \(S\). R289’s weighted bulk-intercept bound against an arbitrary unit terminal probe gives \(\|x_m-F_m\|=O(1)\). The suffix speed gives \(\|F_m-x_b\|=O(1+q/N)\). Since \(r_i\ge Hv_i+C_i\),
\[
 0\le L_m=\Theta+V+\langle F_m,j^m\rangle
 =\sum_Sv_i[C_i-[-F_m(i)]_+]_+
 \le\frac{\|[F_m-x_b]_+\|^2}{4H}
 \ll_\varepsilon N/G^2+N^{-1}.
\]
This improves the shortage upper bound available at the moved comparator. The **exact** identity uses \(u'_j=u_j^0\) for \(j<m\) and \(u'_m=j^m+\sum_{j=m}^b P_{j,m}^*u_j^0\):
\[
 \sum_{j\le m}\langle u'_j,F_j\rangle-L_m
 =\sum_{j\le b}\langle u_j^0,F_j\rangle-(\Theta+V)
 =D_{\rm sep}=\sum_{s<b}w_s-L .
\]
On the right, \(L\) is the original \(F_b\) shortage and \(w_s=\mathbf1_{s<m}\alpha_s(K\mu_{s+1})(0)\) uses the original pooled adjoint. The prefix/interior split retains its one warm match. The identity preserves the total credit without requiring the individual marked time contributions to agree under the two comparator choices.

## Centered warm evolution and the new estimates

For each retained order use its **whole** periodic grid. Let \(z=\mathcal A_e y_s\) be the class average, and let \(P_C,D_C\) be the raw positive and negative masses of \(y_s\) on \(C\). Write \(U_C=\min(P_C,D_C)\), \(J_C=2(e/n)U_C\). With \(f_0=1/(nT)\) and \(\phi(u)=\sqrt{u^2+4f_0}\), set
\[
 t_0=|z|+\mathcal A_e(\phi(y_s)-|y_s|)-2\sqrt{f_0},\qquad
 d_0=\frac{zt_0}{\max(z^2,t_0^2)},\qquad r_0=t_0-d_0z,
\]
with zero slope at a double zero. Subtracting the constant uses \(K\mathbf1=0\). The scalar identity, including ties, is
\[
 r_0^2=(1-d_0^2)[t_0^2-z^2]_+\le4f_0(1-d_0^2).
\]
Indeed \(t_0=|z|-\beta\) with \(0\le\beta\le2\sqrt{f_0}\). For \(D^e_s=\operatorname{diag}d_0\), \(L^e_s=(I+KD^e_s)/2\), and \(a_s^w=\sqrt{y_s(0)^2+4}-\phi(y_s(0))\), the true step is
\[
 z_{e,s+1}=L^e_sz_{e,s}+\tfrac12 K(J_{e,s}+r_{0,e,s}+a_s^w\mathcal A_e e_0).
\]
This follows from \(\mathcal A_e|y_s|-|z|=J_{e,s}\) and commutation of \(K\) with the class average.

Inject \(b'_{e,j}=\Pi_e\widetilde b_j\) and propagate
\[
 \lambda_{e,m}=b'_{e,m},\qquad
 \lambda_{e,s}=b'_{e,s}+\tfrac12(I+D^e_sK)\lambda_{e,s+1},\qquad
 Q_{e,s}=K\lambda_{e,s+1}.
\]
Only injection is restricted by the heavy-class tests. The propagated probe can use every class of the grid. All deletions below use this one adjoint computed from the full warm states.

For \(B_e=2\|P_e^-h_e\|+4\|P_e^+h_e\|/d\), exact-order orthogonality gives \(\sum_eB_e^2=O_M(1)\). Contraction gives \(\|Q_{e,s}\|\le B_e\). Midpoint loss for each homogeneous injection, followed by the space-time triangle inequality within an order, gives
\[
 \sum_{e,s<m}\|\sqrt{I-(D_s^e)^2}\,Q_{e,s}\|^2\le2\sum_eB_e^2 .
\]
Thus the total absolute floor residual costs \(O_M(\sqrt{f_0nmk})=O_M(\sqrt k)\). The direct quotient mark costs \(O(m\sum_e\sqrt{e/n}\,B_e)=O_M(\sqrt k\,T^{-1/4})\). The signed mixing work is exactly
\[
 W=\sum_{s<m,e,C}Q_{e,s}(C)U_{e,s,C}.
\]
The class size \(n/e\) cancels \(e/n\), and the midpoint factor cancels the \(2\) in \(J_C\). This calculation verifies the centered draft representation. The following bounds give the further reduction.

**Growing prefix.** Put \(\ell=\lfloor N^2/(kG^2)\rfloor\) for \(k>0\). Eventually \(\ell<a_0-d\), before the first injection. Adding back the floor and direct mark, the telescope through \(s<\ell\) ends at \(\sum_e\langle\mathcal A_e y_\ell,\lambda_{e,\ell}\rangle\). For \(j=\mathbf1/\sqrt n\) and \(W_w=1+(n-1)/(nT)\), the warm midpoint identity is
\[
 \|y_{s+1}\|^2+\|\delta_s^w\|^2+\tfrac12|j^*\phi^w(y_s)|^2
 =\|y_s\|^2+2W_w .
\]
It bounds that boundary by \(O_M(\sqrt{k\ell})=O_M(N/G)\). Restoring the absolute floor and mark costs proves the claimed signed prefix bound. On the shorter prefix \(s<\lfloor(N/(G\sqrt k))^{2/3}\rfloor\), Jensen’s inequality \(\|J_{e,s}\|\le\|y_s\|\) gives \(O_M(N/G)\) even for the absolute work of arbitrary subsets.

The prefix contains genuinely mixed classes. At \(s=1\), \(y_1=(1-\sqrt{f_0})Ke_0\). For \(u=Ke_0\), the complete two-shift bound gives \(\sum_Cu_i^2=(1-1/n)/e+O(n^{-1/2})\) on each class, and Fourier inversion gives \(|\sum_Cu_i|\le1\). Since \(e\le\sqrt T\) eventually and \(\|u\|_\infty=O(n^{-1/2})\), each sign has mass \(\gg\sqrt n/e\) and occupies \(\gg n/e\) sites. This establishes mixing of the *state* even where a particular signed probe may vanish. [Frozen two-shift estimate, §4](research/native-claude-bad-order-signed-covariance-290.md)

**Deletions after the prefix.** Take \(h=\lceil G\rceil\), \(A=\lfloor N/(G\sqrt k)\rfloor\), \(\gamma=(kG^2h^2T)^{-1}\), and \(R_e=\lfloor\gamma n/e\rfloor\). At each \(\ell\le s<m\), remove positives on \(C\cap S\) if \(s>a_0\). On each sign remove up to \(R_e\) largest remaining recent magnitudes, then up to \(A\) largest remaining magnitudes. A nonzero current value is recent if it was zero or on the opposite side at some \(t\in[(s-h)_+,s)\). Let \(U'_C\) be the minimum of the two surviving masses. I obtain the three costs independently:

| Removed mass | Estimate in counting units |
|---|---|
| Positives on the actual hinge | \(\sum_{i\in S,a_0<s<m}[y_s(i)]_+\le\sum_Sr_i\le\|x_b\|^2/\theta=O_\eta(T)\). Multiplying by \(\sum_e\sqrt{e/n}\,B_e=O_M(\sqrt k\,T^{-5/4})\) costs \(O_{M,\eta}(\sqrt k\,T^{-1/4})\). This uses the original occupation inequality and spends none of \(V\). |
| Selected recent sites | Firm nonexpansiveness gives \(\sum_t\|\delta_{t+j}^w-\delta_t^w\|^2\le\|y_j\|^2\le2W_wj\). Averaging \(j\) consecutive increments and using decreasing speeds gives \(\|\delta_s^w\|^2\ll j/s+1/j\). With \(j\asymp\sqrt{s}\), summing heights since the last opposite-side visit gives \(\sum_{s<m}\|y_s\mathbf1_{\rm recent}\|\ll hT^{3/4}\). At most \(2R_e\) selected sites per class give restricted probe norm \(\le\sqrt{2\gamma}B_e\). The summed cost is \(O_M(\sqrt{\gamma k}\,hT^{3/4})=O_M(N/G)\). |
| Further largest entries | Flatness of \(K\) and positivity of \(\phi^w\) give \(Y_{s+1}\le Y_s/2+(L_K/2)j^*\phi^w(y_s)\) for \(Y_s=\|y_s\|_\infty\). The warm energy identity gives \(\sum_{s<m}Y_s=O(T)\). Since \(\sum_C|Q_{e,s}(C)|\le(e/\sqrt n)B_e\), removing at most \(2A\) entries per class costs \(O_M(AT\sum_e(e/\sqrt n)B_e)=O_M(N/G)\). |

A decrease in the smaller mass is bounded by the sum removed from both signs. These three bounds therefore prove R294 (5) with \(\sum |Q_{e,s}(C)|(U_C-U'_C)\) on the left. Both count caps grow uniformly since \(k\le T^{o(1)}\). The estimate covers the entire class-time if one sign is exhausted. The hinge deletion here acts on \(a_0<s<m\); the original physical observations after \(m\) have already been accounted for by the two endpoint arguments.

## Return to the original signed comparison

Let \(W'=\sum_{\ell\le s<m,e,C}Q_{e,s}(C)U'_{e,s,C}\). R293’s subgroup cutoff and affine block-moment estimate give \(|B_{\mathcal H}-\mathcal C_{293}|\ll_M1+N/G\). Combining this inherited bound with the warm estimates proves the two-sided comparison
\[
 \left|(e_J[\tau]+D_{\rm sep}+\mathcal C_{293})
       -(e_J[\tau]+D_{\rm sep}+W')\right|
 \ll_{M,\eta,\varepsilon}1+N/G+\sqrt k=o_M(N).
\]
The displayed error estimates the change in the bank term. The identical \(D_{\rm sep}\) on both sides specifies which credit is available. There is no new sign inequality between the warm class adjoint and the marked adjoint.

I checked the return signs against the original height comparison:

- The bank lag and positive-sector corrections enter with plus signs. The bank depth, window, and class replacements cost \(O_M(N/G+\sqrt k\,T^{-1/4})\). In the complementary score the receiver correction is \(-D_\Delta\), where \(D_\Delta=\langle t,K(a(Q_--P_\Lambda)U)\rangle-J_{\rm tail}\). Lag, endpoint, bulk, and restored suffix work enter with plus signs. Their inherited endpoint, lag, and suffix bounds are \(O(1+N/\sqrt G)+O_M(N/G)\).
- The whole-score transfer keeps \(+e_L+e_0+e_\Lambda-e_r-E_{\rm few}-E_{287}\), with \(e_r=D_+-D_-\). The complementary correction contains \(-e_0-e_L\). The original height-sorted matches, including zero-height partners, give \(Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy\). Restoring the levels adds \(+E_{\rm few}+E_{287}\) to the score and contributes **\(+2E_{\rm few}+2E_{287}\)** in \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\). [Signed donor identities](research/gpt-signed-receiver-defect-289.md)
- The price is charged **once**:
  \[
  P_M^*=\sum_Sv_i\pi_i=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle .
  \]
  It retains the clipped prefix, all deep blocks, and the signed rectangle subtraction. In \(V=\sum_Sv_i\beta_i\), the warm positives use the three original strict gates on \(s\in I\): \(s<b-\lfloor\sqrt T/G\rfloor\), \(|x_s(i)|<G^2r_i/\sqrt T\), and \(J^{-1}\sum_{j=0}^{J-1}|x_{s+j}(i)|<r_i/G\), with \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). The slack is \(\mathcal V=\sum_Sv_i\bigl(([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\bigr)\) on all original rows. Deep and trimmed rows keep their charge. A zero row retains \(v_i\pi_i\) in slack, and a negative row retains the additional \(2v_i[-z_i]_+\).

The first unpaid test is therefore
\[
 \boxed{\displaystyle
 \limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
 \frac{[\,W'-(L-e_J[\tau]-\sum_{s<b}w_s)\,]_+}{N}=0 .}
\]
The qualifying-prime limit is taken at each sufficiently large **fixed \(M\)**. The two-sided errors divided by \(N\) vanish in that inner limit, so the 1-Lipschitz positive part gives equivalence to R287 (7), with numerator \([Z_{287}-P_M^*]_+\). Positive mass outside \(S\), negative minority mass, and recent sites beyond the class cap can all survive. The hinge estimate gives no payment for their signed total against the pooled credit.

The alternative scalar-offset condition \(\sum_{e,s<m}\inf_a(n/e)\sum_C[(\mathcal A_e\phi(y_s)(C)-a)^2-z(C)^2]_+=o_M(N^2)\) is a stronger sufficient test for the **bank alone**, with its own recomputed slopes and adjoint. The report does not establish that bound. The proposed aggregation of crowded recent sites into \(\sum_r\langle\delta_r^w,V_r\rangle\) is an exact telescoping re-expression. A subscale estimate for that scalar would remove the recent-site cap and would still leave the persistent-sign contribution.

## Bounded replay and independent reconstruction

All **528 distinct paths** in sibling `audit-frozen.json` matched SHA-256 before and after replay. The eight mission source pins, coordinator and checkpoint pins, and four optional draft pins also matched. The manifest digest was `e925fd6047f809b5d05d0dfae36988e272e622cfa6af2d5ff35bffc65b5446f3`, the R294 report digest was `f0e5fe4ec169a16f3f83906133f0bf3204417b82dfda486bdd1f0f4cb94a527b`, and the R294 checker digest was `b8f5b60fad37369a5766e13a5cc78b683435a090345e28b91a19fcce507ce58a`.

I ran the following from the isolate with `/Users/lyuyuwei/Paley/.venv/bin/python -B` and `OPENBLAS_NUM_THREADS=1`:

- `research/paley-294-warm-class-signed-mixing-check.py` and both pinned exploratory checkers passed. The centered checker covered 289 exact rational slope cases. Its full-horizon order-two optimal-offset cost vanished on the finite control.
- `research/paley-293-signed-cross-order-chord-transfer-check.py --interval` passed, including 407,818 quotient-order triples and affine moment identities at lengths 1–16. The enlarged-bank quotient control had positive late crossing work \(+0.000624199154376\) even after its parity-slope work vanished.
- The R287 crossing checker reproduced all eight frozen JSONL records byte for byte. The R291 shallow-bank checker reproduced all seven.

The 1024-bit Arb orbit uses \(p=181,n=90,T=5,M=2,\eta=119/1000\). It has illustrative lags \(\{1\},\{2\}\), two-sample windows, \(a_0=2,m=18,b=20\). The prescribed order list \(\{2\}\) gives zero retained window and Gram term. The nonzero control enlarges the list to \(\{2,3,5,6,9,10\}\) and its shallow cutoff. Only \((e,C)=(2,1)\) injects, but **both parity classes** participate in propagation. The full complementary receiver stays in place. The control uses a one-step lookback, one recent and one further largest site per sign, and a prefix cut at 2 that includes an earlier injection.

**Independent check.** From the frozen R292 orbit and physical window tests, I propagated each source forward on the two-class grid. The parity eigenvalue is \(-1\); a mean-zero state with values \((x,-x)\) propagates by the scalar \((1-(d_{0,s}+d_{1,s})/2)/2\), where the two \(d\)'s are the actual class slopes. I evaluated each impulse against every later gathered test and recomputed the spatial deletions from the signed site values. This reconstructs the backward checker’s net by a different calculation. The quotient-step, warm-window, and restored cold-window equality residuals enclosed zero with absolute bound below \(10^{-50}\).

| Enlarged finite control | Rounded interval result |
|---|---:|
| Original cold window | \(+0.000595971836721\) |
| Gathered cold window | \(+0.000504103561546\) |
| Signed cold suffix drift | \(+0.0000918682751743\) |
| Gathered warm window | \(+0.0013520084812893\) |
| Gathered cold minus gathered warm | \(-0.0008479049197430\) |
| Full warm mixing | \(-0.0002632112599802\) |
| Floor residual / direct quotient mark | \(-0.0007058709819347\) / \(+0.0023210907232042\) |
| Spatially trimmed mixing, all times | \(+0.0004313153330716\) |
| Sum of absolute classwise removals | \(0.0049105677127381\) |
| Full prefix mixing \(s<2\) / trimmed mixing \(2\le s<18\) | \(-0.0004205889122874\) / \(+0.0008532274280954\) |
| Original pooled work / separate Gram correction | \(-0.271578929431285\) / \(-0.0005364270306334\) |
| Restored cold window plus Gram and pooled work | \(-0.271519384625198\) |

Both comparator shortages are exactly zero on this control. On the two hinge sites I checked that the minimum of \(-F_j(i)-C_i\) exceeds \(0.3354\) at \(j=m\) and \(0.0945\) at \(j=b\). All 34 positive-time class-times have strictly positive removed and surviving minority mass. Eight class-times have a recent candidate after the hinge restriction.

**Precise finite obstruction.** At \(s=17\), both hinge sites have strictly negative warm values, so their simultaneous positive visit mass is zero even before gating. Yet the net over **both** classes is \(+0.0000751352398368\) before deletion and \(+0.000422035497857\) after deletion. This rules out paying every positive time-slice net by simultaneous positive hinge visits on this enlarged finite control. It also shows why the absolute error estimate matters: decreasing every nonnegative class source can increase its signed total. The full pooled comparison on this example still has negative excess.

The audit supports the analytic deletion on the prescribed family and the obstruction at the stated finite scope. The joint bound, existence of a cofinal qualifying family, growing energy, ordered Jacobi, and the ordinary prime theta limit remain open. The downstream activity or matched signed-activity premise, pre-\(3T\) drift, signed first-rectangle prefix and matched payments, exterior Schur legs, and Gram cuts retain their inherited hypotheses. This is an independent agent assessment of the frozen report.
