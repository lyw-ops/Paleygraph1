# Dissipation of actual paired lags and the remaining masked forcing

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Use the [R283 physical class and receiver](../../research/gpt-signed-priced-donor-pairs-283.md), with \(N_T=T^{1/4}\), \(q=\lfloor a_0/G\rfloor\), fixed sufficiently large \(M\) through the qualifying-prime limit, the original \(a=\mathbf1_E m_0\), and the original frozen \(\nu\). All norms count sites. The calculation concerns terms in a lag recurrence used on either leg of the mixed observation. The remaining forcing retains its sign and the entire comparison charge is \(P_M^*\).

## Two-point dissipation on the actual time window

Work with either floor separately, writing \(x_t^\circ\) for its actual state and \(A_t^\circ,C_t^\circ\) for its negative and positive factors. Put \(y_k=x^\circ_{b-k}-x^\circ_{a_0-k}\), \(D_k=A^\circ_{b-k}-A^\circ_{a_0-k}\), \(B_k=C^\circ_{b-k}-C^\circ_{a_0-k}\), and \(s_k=y_{k-1}-y_k\). Then \(y_k=B_k-D_k\) and \(y_{k-1}=Q_-y_k+KB_k\). Set \(J=j_*j_*^*\), so \(I-Q_+=Q_-+J\). On this pair of states,
\[
 \|y_k\|^2-\|y_{k-1}\|^2
   =\|s_k\|^2+2\sum_i |D_k(i)B_k(i)|+2\|JB_k\|^2 .                 \tag{1}
\]
Indeed the midpoint identity applied to \(y_k\) and \(K(B_k+D_k)\) gives \(\|y_{k-1}\|^2+\|s_k\|^2=(\|y_k\|^2+\|K(B_k+D_k)\|^2)/2\). Each factor \(C^\circ\) is nondecreasing in its state and \(A^\circ\) is nonincreasing, so \(D_k(i)B_k(i)\le0\) at every site, including the mark. Also \(J(B_k+D_k)=2JB_k\), since \(Jy_k=0\). This proves (1).

The actual states have counting norm \(O(N_T)\) at \(a_0,b\), by the early zero-start bound, the critical terminal bound and cold/warm comparison. For \(k\le q\), the zero-start lag estimate gives \(\|y_k-y_0\|\ll\sqrt q\). Thus the full sum of the right side of (1) obeys
\[
 \mathscr D_q=\|y_q\|^2-\|y_0\|^2\ll N_T\sqrt q\ll N_T^2G^{-1/2}.      \tag{2}
\]
The same estimate holds for either floor and for any subinterval of these lags, by nonnegativity. In particular the sequence of unmasked negative-sector inputs obeys \(\sum_k\|Q_-B_k\|^2\le\mathscr D_q\), by \(Q_-B_k=-Q_-s_k\).

## Subcritical cumulative forcing on the retained donor strips

Use \(U=A_b-A_{a_0}\) from the cold orbit and put \(\kappa=G^{-1/4}\). Use the per-lag donor error row of [R283](../../research/gpt-signed-priced-donor-pairs-283.md#mixed-products-of-actual-lags-with-one-frozen-receiver), adding \(2/\sqrt{nT}\) at each bulk site. More explicitly \(e_k\) sums, for \(t=a_0,b\), the cold \(C_t\), the cold state change \(|x_{t-k}-x_t|\), and the warm/cold difference \(|x^w_{t-k}-x_{t-k}|\), and then adds that floor term. Let \(R_k=\{j\in E\setminus\{0\}: U_j\ne0,\ e_k(j)\le\kappa|U_j|\}\). The addition has counting norm \(O(T^{-1/2})\) and leaves the discarded \(U\)-norm \(o_{\eta,M}(N_T)\) uniformly in \(k\), as in R283. It bounds the total change of the two endpoint factors at fixed states when changing the bulk weights from \(0\) to \(1/(nT)\). For either factor the difference of the square roots divided by two is at most \(1/\sqrt{nT}\) per endpoint. On \(R_k\), for either floor, the factor Lipschitz estimates give \(|D_k-U|\le e_k\) and \(|B_k|\le e_k\). In particular \(UB_k\le0\) for both floors by monotonicity and \(|D_k|\ge(1-\kappa)|U|\).

Let \(b_k=\mathbf1_{R_k}B_k\) and \(L_{\rm cum}=\sum_{k=1}^q|b_k|\) pointwise. The actual preceding-time blocks show \(L_{\rm cum}\le W\) because \(|B_k|\le C^\circ_{a_0-k}+C^\circ_{b-k}\). Since \(R_k\subset E\subset\mathcal P\), one also has \(L_{\rm cum}\le M^3|U|\). These facts and (1) give
\[
 \|L_{\rm cum}\|^2\le M^3\sum_{k=1}^q\sum_{R_k}|U B_k|
 \le\frac{M^3\mathscr D_q}{2(1-\kappa)},
 \qquad \sum_{k=1}^q\|b_k\|^2\le\frac{\kappa\mathscr D_q}{2(1-\kappa)}. \tag{3}
\]
Thus the unnormalized absolute cumulative row has norm \(O_{\eta,M}(N_T G^{-1/4})\) at the actual \(q=\lfloor a_0/G\rfloor\). This pays \(K(a\sum_k m_k b_k)\) for arbitrary real pointwise \(|m_k|\le1\). The same conclusion holds for a sum over any part of either actual lag block. The fixed receiver has \(\|\nu\|_\infty\le1/H\), so the weighted norm of the cumulative transported field is \(O_{\eta,M,\varepsilon}(T^{1/8}G^{-1/4})\). Against a weighted image of any \(O(N_T)\) source this is \(o_{\eta,M,\varepsilon}(N_T)\) in the mixed score.

## The positive-sector remainder of a bounded-variation sum

For real scalar coefficients \(\alpha_k\) with \(\sup_k|\alpha_k|+\sum_{k<q}|\alpha_{k+1}-\alpha_k|\le C\) uniformly in the prime, put \(F_\alpha=\sum_k\alpha_k(B_k-b_k)\). Zero extension allows a bounded-variation weight on one of the two lag blocks. The exact negative-sector identity is
\[
 Q_- F_\alpha=-Q_-\sum_k\alpha_k s_k-Q_-\sum_k\alpha_k b_k .          \tag{4}
\]
Abel summation of the first term, after subtracting \(y_0\), costs \(O_C(\sqrt q)\) including its endpoints. The second costs \(O_C(\|L_{\rm cum}\|)\). For the mean, (1)–(2) and Cauchy–Schwarz give \(|j_*^*F_\alpha|\ll_C\sqrt{q\mathscr D_q}+\|L_{\rm cum}\|\). The mask is supported on \(E\), whose size is \(O_{\eta,M}(T^{5/2})\) by its lower height cut and the energy of \(x_b,U\). Hence \(\|a j_*\|\ll_{\eta,M}T^{-1/4}\), and the mean costs \(o_{\eta,M,C}(N_T)\) after the mask. It follows that
\[
 K\left(a\sum_k\alpha_k B_k\right)=K(aQ_+F_\alpha)+o_{\eta,M,C}(N_T)   \tag{5}
\]
in counting norm. The same error is subcritical when paired against the weighted image of an actual source of norm \(O(N_T)\) on the other leg. The remaining term uses the actual complement for each lag and retains the original mask after projection. It can also be written exactly using \(Q_+F_\alpha=\sum_k\alpha_k Q_+y_{k-1}-\sum_k\alpha_k Q_+b_k\). A signed upper bound on the surviving contribution still needs information about its pairing with the real charged receiver.

## Finite checks

An in-memory 1024-bit replay of the frozen R279 orbit constructor verified (1), the zero mean relation, the exact negative-sector recurrence and the telescoping loss on both floors at \(p=13,53,97,181,389,2069\). It used \(q=\min(a_0,3)\), \(M=4\), and finite strip tolerance \(0.45\). The \(p=2069,\eta=1/200\) control gave total losses about \(4.16106\) cold and \(4.06549\) warm. Two retained donor–lag sites there had nonzero warm differences of the required sign and combined squared magnitude about \(9.34198\times10^{-6}\). Every other tested strip was empty. The finite window and tolerance exercise the decomposition and local floor estimate. The asymptotic rates use the original \(q=\lfloor a_0/G\rfloor\) and \(\kappa=G^{-1/4}\).
