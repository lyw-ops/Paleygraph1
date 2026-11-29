# Saturated receiver weights for synchronized physical lags

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. Use the preprojection transport \(Z=-K\psi\), \(\psi=\mathbf1_E m_0 U\), of the [R282 single-transport draft](round-282-single-Paley-priced-quadratic.md), with its original \(E,m_0,U\) and \(\mathcal P=\{W\le M^3|U|\}\). Work in counting norm, fixing sufficiently large \(M\) first through the qualifying primes. The two price inputs remain the [receiverwise compensation](round-282-rowwise-single-factor-compensation.md), equation (1), and the [common endpoint strips](round-282-low-occupation-endpoint-strips.md), equation (1). The current R283 working report also uses a bounded receiver multiplier. The calculation here saturates the entire square above the receiver reference and uses a single actual sign-controlled sender set for both lags.

On \(S\) put \(t_i=g_i+\pi_i\), with the original \(\pi_i=\beta_i+b_i-d_i^*\ge\theta/4\) and \(P_M^*=\sum_i v_i\pi_i\). Set
\[
 \omega_i^{\mathrm{sat}}=\begin{cases}
 \dfrac{v_i}{t_i}\min(1,t_i/Z_i)^2,& i\in S,\ Z_i>0,\\
 0,&\text{otherwise}.
 \end{cases}
\]
Writing \(c_i=\min(t_i,[Z_i]_+)\), the square \(Q=\sum_i\omega_i^{\mathrm{sat}}Z_i^2\) satisfies the exact deficit formula
\[
 0\le H+P_M^*-Q=\sum_{i\in S}v_i(t_i-c_i^2/t_i)
 \le2\sum_{i\in S}v_i|Z_i-t_i|.                                    \tag{1}
\]
Here \(\sum_i v_i g_i=H\). Also \(\omega_i^{\mathrm{sat}}\le v_i/t_i\le H^{-1}\) for \(H>0\) because \(g_i=Hv_i\). Independently, \(\sum_i\omega_i^{\mathrm{sat}}\le4\|v\|_1/\theta\ll_\eta T^{5/4}\). These bounds apply to the whole receiver support including deep sites. On a decision family \(H\ge\varepsilon T^{1/4}\), the cited rowwise compensation gives \(Q=H+P_M^*+O_\eta(T^{1/4}/M)+o_{\eta,M}(T^{1/4})\).

Let \(q=\lfloor a/G^8\rfloor\) and let \(R\subset\mathcal P\) be the common sign-controlled set in the endpoint strips note. For \(1\le k\le q\) set \(\psi_k=\mathbf1_{E\cap R}m_0(x_{a-k}-x_{b-k})\). The common error envelope on \(R\) and the discarded \(U\) norm give \(\sup_k\|\psi_k-\psi\|\ll_{\eta,M}T^{1/4}/G^2\). All resulting weighted Paley fields obey
\[
 \sup_k\|\sqrt{\omega^{\mathrm{sat}}}K(\psi_k-\psi)\|
 \ll_{\eta,M,\varepsilon}T^{1/8}/G^2,
 \qquad
 \sup_k\|\sqrt{\omega^{\mathrm{sat}}}K\psi_k\|
 \ll_{\eta,M,\varepsilon}T^{1/8}.
\]
The second bound also holds for \(\psi\). Cauchy--Schwarz therefore gives, uniformly in \(1\le k,l\le q\),
\[
 \left|\sum_i\omega_i^{\mathrm{sat}}(K\psi_k)_i(K\psi_l)_i-Q\right|
 \ll_{\eta,M,\varepsilon}T^{1/4}/G^2 .                            \tag{2}
\]
The same mask is used at every lag. Averaging either or both sources preserves the estimate. Equations (1)--(2) compare this signed mixed square against the full \(P_M^*\) to decision precision.

For either source at every lag, the contribution of one donor displacement to the mixed square has absolute value at most \(L_K^2 \|\psi_k\|\|\psi_l\|\sum\omega^{\mathrm{sat}}/n\ll_{\eta,M}T^{-5/4}\) by flatness and Cauchy--Schwarz. Thus deleting any \(o(T^{3/2})\) displacements costs \(o(T^{1/4})\). One may then replace the Gram matrix by \(K\operatorname{diag}(\omega^{\mathrm{sat}})K-\bar\omega^{\mathrm{sat}} P_{\mathbf1^\perp}\). Its mean term is \(O_{\eta,M}(T^{-5/4})\) on the full sum. If zero belongs to the deleted set, the surviving entries of \(P_{\mathbf1^\perp}\) are \(-1/n\), and the same bound holds by \(\|\psi_k\|_1\|\psi_l\|_1/n\le\|\psi_k\|\|\psi_l\|\). The resulting signed displacement sum minus \(P_M^*\) still equals \(H\) to the stated precision. Controlling this signed sum from above remains open.

## Finite checks

An in-memory 1024-bit replay of the frozen R279 constructor and the physical R280 gate verified (1), the exact masked-square identity and \(H\omega_i^{\mathrm{sat}}\le1\) on 12 genuine receiver allocations. The inputs were \((p,T,\eta)=(53,3,119/1000),(97,4,1/200),(181,5,119/1000)\) with \(M=2,4\). For \(p=97,M=2\) the square was approximately \(0.112585\), with deficit approximately \(0.0592564\). These checks concern the algebra and the exact finite prices. The asymptotic lag comparison uses the common-strip estimate.
