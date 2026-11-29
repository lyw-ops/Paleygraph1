# Individual coefficient cuts with the actual endpoint heights

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. Use the full original class and primal ledger of [R280 (C)](../../research/gpt-signed-common-mask-payment-280.md) and the exact second Paley factor in the [R281 working calculation](../../research/gpt-signed-even-bottom-overlap-281.md). Keep \(t,c_M,\rho,d^*,V,B_{\rm th}\), the shallow return and the full finite transfer through \(H\). All prime limits are taken at fixed sufficiently large \(M\). All changes below concern the transported flux alone.

Let \(U^{\rm loc}=\mathbf1_{E\cup C}U\), \(B=B_E\), \(\Pi=\mathbf1_{[0,M^{-1/2}]}(B)\), and let \(u\) be the Schur lift of \((I_E-B)^{-1}\Pi D_E\). For the two fixed actual masks \(a=\mathbf1_E m_0\), \(b'=\mathbf1_E\), define \(G_a=K\operatorname{diag}(a)K-\bar a P\) and \(G_{b'}\) likewise. Write \(h_p=H/T^{1/4}\), \(v^{\rm sh}=\mathbf1_{r\le B_*T^{-1/4}}h_pv\) with the fixed terminal height constant \(B_*\) in R281. Then the exact paired bottom flux multiplied by \(h_p\) can be replaced by the signed sum
\[
 \sum_{i\ne j} U^{\rm loc}_i\left[
    (G_a)_{ij}\mathbf1_{|(G_a)_{ij}|\le q_*} v^{\rm sh}_j
   -(G_{b'})_{ij}\mathbf1_{|(G_{b'})_{ij}|\le q_*}t_jv^{\rm sh}_j
 \right],\qquad q_*=C_{\eta,M}/T,                                 \tag{1}
\]
at prime-limsup error \(O_\eta(M^{-3/4})\) in \(T^{1/4}\) units. After the original hinge-slack division this costs \(O_\eta(M^{-1/4})\). One may consequently use (1) in the \(h_p\)-weighted test of R281 (8), with its original signed debit multiplied by \(h_p\). The individual coefficient cut differs from a deletion of entire displacements. Its sign after keeping the coefficients of size \(O_{\eta,M}(1/T)\) is open.

## Replacing the lift before cutting the matrices

R280 gives \(\|(I-\Pi)U_E\|/T^{1/4}=O_\eta(M^{-3/4})\) in prime limsup and \(\|B^{1/2}U_E\|/T^{1/4}=O_\eta(M^{-1})\). It also gives \(D_E-U_E=o_{\eta,M}(T^{1/4})\). The inverse on the retained space changes \(\Pi U_E\) by at most \(2\|B\Pi U_E\|\le2M^{-1/4}\|B^{1/2}U_E\|\). Extending to \(C\), compare the full equation
\[
 A_{CC}U_C+A_{CE}U_E+A_{CL}U_L=(AU)_C
\]
with the defining Schur extension. The high inverse is bounded, \(\|U_L\|/T^{1/4}=O_\eta(M^{-1})\) in prime limsup, and \(\|AU\|=o(T^{1/4})\). Therefore \(\|U^{\rm loc}-u\|/T^{1/4}=O_\eta(M^{-3/4})\) in prime limsup. Pair against the **full** contractions \(K\operatorname{diag}(a)K\) and \(K\operatorname{diag}(b')K\) at this step. The height and inverse errors make no assertion on the operator norm after deleting entries. The cut-adjoint difference is paid by R280 (B).

R281 gives \(\|h_pv-v^{\rm sh}\|=O_\eta(T^{-1/8})\), \(\|v^{\rm sh}\|_\infty=O_\eta(T^{-1/2})\), with the same estimates after multiplication by \(t\). The full operators pay the omitted deep part at \(o(T^{1/4})\). In the other input, \(\|U^{\rm loc}\|_\infty=O(G)\) by unrolling the cold update up to each endpoint with the uniform mean bound in [R260](../../research/gpt-cold-binary-marking-260.md#the-prime-bound-on-exceptional-receiver-columns). The negative activation at the mark is bounded by the state's absolute value plus one. This uses the actual endpoint rows even on the high set \(C\).

## Paying exceptional entries by genuine column moments

For either soft mask let \(\kappa=|E|/n=O_{\eta,M}(T^{-1/2})\). Its spatial mean part and the exact diagonal of the centered matrix cost \(O_{\eta,M}(\kappa T^{1/4})\) by flatness and Cauchy–Schwarz. For any \(d\) ordered off-diagonal pairs and chosen signs, the normalized counting \(L^2\) norm of their signed sum of products of the normalized Paley columns is \(O(\sqrt d+p^{-1/4}d)\). The independent angular term survives only for repeated unordered pairs. The genuine four-shift remainder has absolute bound \(O(p^{-1/2})\) for every term of the squared norm. Cauchy–Schwarz against the mask bounds the absolute sum on the \(d\) largest entries by \(O(\sqrt\kappa[\sqrt d+p^{-1/4}d]+d\kappa/n)\). For a threshold \(q_*\ge C(\sqrt\kappa p^{-1/4}+\kappa/n)\), apply this to all entries above the threshold and absorb the linear term. Their count is \(O(\kappa/q_*^2)\) and their absolute sum is \(O(\kappa/q_*)\). The empty mask is exact zero. [Genuine four-shift law](../../research/gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns)

At \(q_*=C_{\eta,M}/T\) this tail costs \(O_{\eta,M}(G)\) after multiplying by the actual two amplitude caps. This proves (1). The estimate can be combined with R281's displacement deletion at \(o(T^{3/4})\) classes. Indeed its bound uses only a counting norm for the lifted input and the same charged receiver caps. The additional difference caused by cutting entries in those displacement classes is at most the absolute price just proved. Neither deletion removes any ledger term.

## Finite check

An in-memory extension of the R280 and R281 interval code used 10 finite allocations through \(p=181\) with archived bottom flux. It checked the exact signed identity from changing the lift to \(U^{\rm loc}\) plus its difference, then split the physical centered scores into diagonal, large and small off-diagonal pieces. A finite cutoff of one quarter of the largest measured off-diagonal magnitude exercised both signed pieces. At \(p=97,M=2\) for the first mask, the large off-diagonal, small off-diagonal and diagonal midpoints were \(0.02572162,-0.02074482,-0.01034308\). These finite checks do not estimate the uniform bound at the analytic cutoff or the sign of the retained flux.
