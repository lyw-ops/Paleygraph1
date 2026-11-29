**R280 establishes a two-sided reduction of R279 (11) to an even low-spectrum pairing. The uniform sign remains open.** The fixed sending band costs \(O_\eta(M^{-1/2})\) after normalization. Restricting further to the bottom spectrum gives the total \(O_\eta(M^{-1/4})\) error in (C). The rank estimate counts the directions that survive, but the reports give no bound on how the two tested vectors align in those directions.

### Fixed band and actual time set

Write \(N_M=(1-c_M)T^{1/4}\). Every prime limsup below is over qualifying primes at **fixed** \(M\), with \(M\to\infty\) afterward. The exact R279 flux being reduced is
\[
 \sum_{i\in S}v_i\sum_{j\in\mathcal P}f_{ij}\bigl(m_0(j)-t_i\bigr),
 \qquad \mathcal P=\{W\le M^3|U|\}.
\]
Here \(W\) uses the actual cold and warm means and the specified interior weight \(\alpha\). The full original rows determine \(t_i,c_M,\rho_i\) and \(y\) throughout. The separate gate \(|F|>h_0\) stays in \(m_0\).

The fixed band is \(q_0<s_j\le q_1\), with \(q_0=M^{-3}/T\) and \(q_1=M/(4\sqrt T)\). Above \(q_1\), flatness and \(\sum_j s_j|D_j|\ll\sqrt T\) give \(O((M\sqrt T)^{-1})\) per receiver with both cuts in place. At or below \(q_0\), the exterior change is bounded by \(\min(A_b,q_0)+\min(A_a,q_0)\), even when both endpoints exceed the cutoff. Testing the two signed terms against \(v\) and \(tv\) gives a total band-removal price \(O_\eta(M^{-1})\) in \(T^{1/4}\) units after the prime limsup.

The time restriction also matters to the spectral argument. On \(\mathcal P^c\), the baseline estimates apply to \(U_+\) and \(U_-\) themselves, with respective norm costs \(O_\eta(T^{1/4}M^{-3/2})\) and \(O_\eta(T^{1/4}M^{-1})\). Together with the clipped low endpoints, these give \(\limsup_p T^{-1/4}\|U_L\|\ll_\eta M^{-1}\). This controls the part of the **endpoint vector** omitted from the Schur trial.

### Schur compression, cut adjoint and (C)

Use \(s'=|U|\) off \(S\) and \(s'=r\) on \(S\) to form \(E=\mathcal P\cap\{q_0<s'\le q_1\}\), \(C=\mathcal P\cap\{s'>\max(q_0,q_1)\}\), and their complement \(L\). At fixed \(M\), the original physical heights agree with \(s'\) on \(E\) eventually. For sufficiently large fixed \(M\), \(\|K_{CC}\|\ll_\eta M^{-2}\le1/2\). Thus
\[
 B_E=I_E+K_{EE}-K_{EC}(I_C+K_{CC})^{-1}K_{CE}\ge0,\qquad
 \Pi_M=\mathbf1_{[0,M^{-1/2}]}(B_E).
\]
The Schur subtraction is essential. It minimizes the \(I+K\) energy over extensions on \(C\), and the true \(U_C\) is an admissible trial. The omitted norm on \(L\) and the small global endpoint energy then give
\(\limsup_p T^{-1/4}\|(I-\Pi_M)U_E\|\ll_\eta M^{-3/4}\). The same estimate holds for \(D_E\), since the hinge discrepancy is \(U-D=\Omega-\beta+(x_a)_+\) there and has norm \(o_{\eta,M}(T^{1/4})\).

The physical cut adjoint has the paired coefficient and the original product cut,
\[
 z_j=\sum_{\substack{i\in S\\r_i s_j\le\ell/T}}
 K_{ij}v_i\bigl(m_0(j)-t_i\bigr).
\]
Counting deleted receivers at each sender gives
\(\|z-[m_0Kv-K(tv)]\|\ll_\eta1/\ell\), hence \(\|z\|\le2+O_\eta(1/\ell)\). This justifies testing the projected field against the cut adjoint on **all** original receivers. Eventual redundancy of the product cut on the shallow rectangle alone would be insufficient.

Consequently the two-sided score is
\[
 R_M^{\rm spec}
 =-\langle D_E,\Pi_M z_E\rangle
   +\sum_{i\in S}v_i(d_i^*-\rho_i)+\langle u_0,y\rangle .
\]
The time correction remains the signed \(d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i\) on its original rectangle. The unused debit \(\rho_i=b_i+\beta_i-t_i(\theta+\beta_i)\) covers the original row, and the shallow return enters once. With these terms retained, (C) follows:
\[
 \limsup_p\frac{|\widehat{\mathcal R}_M-R_M^{\rm spec}|}{T^{1/4}}
 \ll_\eta M^{-3/4},\qquad
 \limsup_p\frac{|\widehat{\mathcal R}_M-R_M^{\rm spec}|}{N_M}
 \ll_\eta M^{-1/4}.
\]
The slack floor \(1-c_M\ge(2\sqrt M)^{-1}\) prices the error. The decision test keeps the actual \(1-c_M\). Positive part is 1-Lipschitz, so the two scores have the same **outer** limsup of normalized positive parts. Neither equality at each fixed \(M\) nor a diagonal limit \(M=M(p)\) follows.

### Rank, parity and the unpaid overlap

The Hilbert–Schmidt estimate gives
\[
 \operatorname{rank}\Pi_M\ll L_K^2|E|(|E|+|C|)/n.
\]
For nonempty \(E\), the rank fraction is \(O_{\eta,M}(T^{-1/2})\). Reflection preserves both orbits, the selectors, the receiver weights and the product cut. Thus \(B_E\) commutes with reflection and only its even bottom modes enter the pairing. A separate flatness argument shows that, for each fixed \(\varepsilon>0\), a persistent decision-size excess at sufficiently large fixed \(M\) requires
\[
 |E|+|C|>(1-\varepsilon)\sqrt n/L_K
\]
along the excess subsequence, with only \(O_\eta(\sqrt n/M^2)\) sites available in \(C\).

What remains is the signed excess of
\[
 -\sum_{\substack{e_\nu\ {\rm even}\\\lambda_\nu\le M^{-1/2}}}
       \langle D_E,e_\nu\rangle\langle e_\nu,z_E\rangle
 \quad\text{over}\quad
 \sum_{i\in S}v_i(\rho_i-d_i^*)-\langle u_0,y\rangle .
\]
The desired conclusion is that its positive part divided by \(N_M\) has zero iterated limsup. A fixed positive normalized excess on arbitrarily large qualifying primes for arbitrarily large fixed \(M\) would refute it. The small rank fraction supplies neither conclusion. The comparison is with the **signed debit balance**, so the size of the bare overlap alone does not decide the test.

### Projected one-sided test

For reconstructed R279 (12), the projected term instead uses
\[
 z_j^0=m_0(j)\sum_{\substack{i\in S\\r_i s_j\le\ell/T}}K_{ij}v_i .
\]
Only \(\sum_i v_iJ_i^{0,\mathcal P}\) is replaced by \(-\langle D_E,\Pi_Mz_E^0\rangle\), at absolute prime-limsup cost \(O_\eta(M^{-3/4})\) in \(T^{1/4}\) units. Restoring the full matched subtraction gives the exact cancellation
\(t_i\sigma_i+\rho_i=t_ig_i+t_ie_i+b_i+\beta_i\). The upper score therefore retains the full \(-V\), \(-c_MH\), the threshold charge \(-\sum_i v_i(b_i+b_i^{\rm lo})/2\), and the shallow return.

The inequality spends the time correction once through \(2[d_i^*]_+\le b_i-b_i^{\rm lo}\). Its row slack is \((b_i-b_i^{\rm lo})/2-d_i^*\ge0\) and can be positive. A vanishing normalized positive part for this projected upper test suffices. A positive upper test gives no converse.

### Finite compensation, original transfer and evidence

The finite identity keeps its signed correction terms:
\[
 (1-c_M)\mathcal J_M=\mathcal R_M+\langle D,y-k\rangle+E_{\rm cut}
 +\sum_{i\in S}v_it_ie_i+c_M(H-\mathcal J_M).
\]
Here \(\mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle\). The final compensation has a plus sign and can take either value in sign. R278 and R279 (11) give the inherited normalized \(O_\eta(M^{-1/2})\) comparison through \(H\) before (C) is applied. An empty hinge gives zero scores.

The original transfer still uses the common real shift \(G^2/T\) on both R273 legs, the ordinary zero atom and the signed marked coefficient. R272 retains the full bracket with both smoothed donors, the complementary activity and drift tests, the signed adjoint prefix and its payments, and the full \(\mathcal S_{270}\) on both exterior legs. Its activity or matched scalar premise remains conditional. The new spatial projector supplies no additional debit or separate sign for a transfer summand.

The report records 23 finite cases on eight inputs, including the 15 archived cases, with 11 spectral rank checks and 10 projected-score enclosures. The reduced scores take both signs. At \(p=53\) and \(181\) the projected score is negative while the original localized score is positive, illustrating why the finite error matters. All 23 cases have \(X=\varnothing\). The reported \(\eta_H<\eta_D\) on the six prime orbits precludes exercising a nonzero rectangle correction there by varying \(\eta\) or \(M\). That payment rests on the analytic argument. These are reported finite checks only. The supplied texts establish neither the limiting sign nor dispatch timing.
