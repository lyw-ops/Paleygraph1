# The slow receiver space has bounded dimension and one occupation test

Use the genuine cold and warm zero starts, original receiver \(S\), and original R287–R295 price. Let \(a=a_0\), \(l=a+1\), \(N=T^{1/4}\), \(R_s=-x_s|_S\), and \(v=g/\|g\|\) on \(S\). Keep the matrices \(B=(I-K_{SS})/2\), \(C=I-B\), and \(A=K_{S,S^c}/2\) of the persistent receiver. The following formulas replace its slow history by one unweighted cumulative occupation. They use the qualifying prime limit at fixed sufficiently large \(M\) and await independent review. [Receiver recurrence and original priced displacement](round-296-persistent-receiver-spectral-reduction.md) · [Full signed first gate](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## There are only boundedly many slow directions

For \(0<\lambda\le1/4\) let \(P_L=\mathbf1_{[0,\lambda)}(C)\), \(v_L=P_Lv\), and \(v_H=v-v_L\). Write \(L_K=\sqrt n\max_{ij}|K_{ij}|\). The eigenvalues of \(K_{SS}\) on \(\operatorname{ran}P_L\) have absolute value at least \(1-2\lambda\). The entrywise kernel bound and the energy bound on the original receiver give
\[
 \operatorname{rank}P_L
   \le\frac{\|K_{SS}\|_{\rm F}^2}{(1-2\lambda)^2}
   \le\frac{L_K^2|S|^2}{n(1-2\lambda)^2}=O_\eta(1).                    \tag{1}
\]
Indeed \(|S|\theta^2\le\|x_b\|^2=O(N^2)\) and \(|S|\ll_\eta\sqrt n\). If \(f\) lies in this space, apply the entrywise kernel bound to \(f=K_{SS}(K_{SS}|_{\operatorname{ran}P_L})^{-1}f\). This gives
\[
 \|f\|_\infty\le \frac{L_K\sqrt{|S|}}{(1-2\lambda)\sqrt n}\,\|f\|,
 \qquad
 \|P_L z\|\le \frac{L_K\sqrt{|S|}}{(1-2\lambda)\sqrt n}\,\|z\|_1.        \tag{2}
\]
For any \(D\ge1\), let \(v^{\rm deep}\) keep the original rows with \(r_i=-x_b(i)>D\theta\). They number at most \(\|x_b\|^2/(D\theta)^2\). Equations (1)–(2) show that \(\|P_L v^{\rm deep}\|\ll_\eta 1/D\). Consequently the slow contribution \(\langle v_L,R_b-R_l\rangle\) can use only rows with \(r_i\le D\theta\) to construct its projected probe, at cost \(O_\eta(N/D)\). This cut applies to that signed contribution as a whole. It leaves the stationary test and the full price on all original rows. In particular the whole slow contribution is \(o(N)\) when \(\|v\|_1=o(n^{1/4})\).

## An exact sector telescope replaces the history by one field

Let
\[
 H^x=\sum_{l\le s<b}C_s^x,\qquad H^y=\sum_{l\le s<b}C_s^y,\qquad
 \mathfrak M_x=\sum_i H^x_i,\qquad \Omega=H^y|_S .
\]
The cold \(H^x\) vanishes on \(S\). For any test \(f\) on \(S\), extend it by zero to the full physical space. The sector identities are \(Q_-^0 C_s^x=-Q_-^0(x_{s+1}-x_s)\) and \(Q_+^0x_{s+1}=Q_+^0 C_s^x\). The positive-sector difference on the two actual clocks satisfies
\[
 \|(Q_+^0(x_b-x_l))|_S\|=O(N^{-1/2}).
\]
To see this, apply the latter phase identity at \(b,l=a+1\), then write \(Q_+^0=I-J_0-Q_-^0\) with \(J_0\) the constant projection. The unprojected \(C_{b-1}^x\) vanishes on \(S\), and \(C_a^x|_S\) has norm at most \(\|x_l-x_a\|\) since \(x_l|_S\le0\). The negative-sector contributions are bounded by the actual speeds at \(a,b-1\). The constant projection restricted to \(S\) costs \(O(N\sqrt{|S|/n})=O(N^{-2})\), using the endpoint first-norm bounds. It follows that
\[
 \boxed{\displaystyle
 \langle f,R_b-R_l\rangle
   =-\langle A^*f,H^x|_{S^c}\rangle
     -\frac{\mathfrak M_x}{2n}\sum_{i\in S}f_i
     +O(N^{-1/2}\|f\|).}                                                \tag{3}
\]
Here \(I_{S^c}^*Q_-^0 I_S=-A^*-\mathbf1_{S^c}\mathbf1_S^*/(2n)\). The exact error before bounding it is \(-\langle f,(Q_+^0(x_b-x_l))|_S\rangle\). Formula (3) uses the true unweighted cold occupation. All slow directions can share this field, including those without a gap.

Put \(\Phi_b=\phi^0(x_b)|_{S^c}\) and
\[
 \mathcal S_H=-\langle A^*C^{-1}v_H,\Phi_b\rangle-\langle v_H,R_l\rangle ,
\]
where the inverse is on \([\lambda,1]\). Its error for the high displacement is at most \(\|(x_{b+1}-x_b)|_S\|\|C^{-1}v_H\|=O(1/(\lambda N))\). Thus the original hinge admits the cold comparison
\[
 H=\mathcal S_H-\langle A^*v_L,H^x|_{S^c}\rangle
    -\frac{\mathfrak M_x}{2n}\sum v_L-\theta\|v\|_1-\langle v,\Omega\rangle
    +O\!\left(N^{-1/2}+\frac{1}{\lambda N}\right).                        \tag{4}
\]
The original prefix \(R_l-|x_a||_S\) is included in the indicated speed error. The full warm occupation \(\Omega\) appears once. If one uses the original gated warm debit \(\beta\), the restoration \(\langle v,\Omega-\beta\rangle\) is the same nonnegative subtraction as before. The clipped prefix, signed deep rectangle and row slack enter through the inherited full-score comparison. No new endpoint mask is imposed. For \(\lambda=N^{-1}\), (4) has bounded error and uses two exterior fields, one terminal and one accumulated.

## A warm form isolates the signed centered exterior occupation

The same-start gap gives \(\|Q_-^0(H^y-H^x)\|=O(1)\) from the same physical endpoint telescope on the two floors. Since \(I_S^*Q_-^0I_S=B-\mathbf1_S\mathbf1_S^*/(2n)\), combining this with the original warm price in (3) gives
\[
 \begin{aligned}
 H={}&\mathcal S_H-\theta\|v\|_1-\langle v_H,\Omega\rangle
    -\langle C v_L,\Omega\rangle-\langle A^*v_L,H^y|_{S^c}\rangle
    -\frac{\sum_i H_i^y}{2n}\sum v_L
    +O\!\left(1+\frac1{\lambda N}\right).
 \end{aligned}                                                         \tag{5}
\]
In particular the low receiver's own warm occupation has been combined with its contribution to the displacement. Its remaining receiver coefficient \(C v_L\) gives a bound \(O(\lambda N)\), since \(\|\Omega\|\le\|R_b\|=O(N)\) by the original hinge. This is a signed identity for the same price.

Let \(\bar c=n^{-1}\sum_i H^y_i\asymp T/\sqrt n\). From \(K\mathbf1=0\),
\(\sum_{i\in S^c}(A^*v_L)_i=\frac12\sum v_L-\sum C v_L\). Subtract the actual spatial mean from the exterior field in (5), and combine its mean term with the other constant. The resulting term is \(-\bar c\sum v_L+\bar c\sum C v_L\). The last summand is \(O_\eta(\lambda N)\). Finally \(\|A^*v_L\|\le\sqrt\lambda\), by the exterior Gram, and \(\|Q_-^0 H^y\|=O(N)\), by the true two endpoint norms. Replacing the centered exterior field by \((Q_+^0 H^y)|_{S^c}\) therefore costs \(O(N\sqrt\lambda)\). Taking \(\lambda=N^{-4/3}\) balances that cost with the terminal error and proves
\[
 \boxed{\displaystyle
 H=\mathcal S_H-\theta\|v\|_1-\langle v_H,\Omega\rangle
      -\bar c\sum v_L
      -\langle A^*v_L,(Q_+^0 H^y)|_{S^c}\rangle
      +O_\eta(1+N^{1/3}).}                                             \tag{6}
\]
The finite rank in (1) means the remaining history can be measured by at most \(O_\eta(1)\) signed exterior scalar pairings with the same field. This form preserves the mean term, which can have decision size. For example, when \(\|v_H\|=o(1)\), the true high displacement and the high receiver price are \(o(N)\), and \(\sum v_L=\|v\|_1+o(n^{1/4})\). On that subclass, qualification forces
\[
 -\langle A^*v_L,(Q_+^0 H^y)|_{S^c}\rangle
 \ \ge\ (\theta+\bar c)\|v\|_1+\varepsilon N-o(N).
\]
An independent upper bound on this signed exterior covariance below that threshold would exclude the subclass. For general probes the stationary pairing and the covariance still need a joint upper bound. The reduction gives no cofinality claim.

## Finite replay

The 1024-bit Arb replay resolves the two spectral sectors at illustrative cutoffs \(0.45\) and \(0.25\) on the genuine \(p=181\) and \(p=389\) trajectories. The slow ranks are one and two. On \(p=389\) the norm of the original receiver's slow component is about \(0.758227\), and the signed cold displacement on it is about \(0.303040\). The warm positive-sector exterior pairing in (6) before its minus sign is about \(-3.45691\). The replay reconstructs the original hinge of about \(0.290227\) with the exact phase, floor, terminal velocity and centered-occupation restorations. It also verifies the rank and pointwise bounds at the illustrative cuts. These values test finite identities on actual trajectories. [Replay script](round-296-slow-receiver-occupation-collapse-check.py)
