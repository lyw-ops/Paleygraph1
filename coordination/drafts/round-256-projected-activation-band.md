# Project the inside activation mask before measuring it

This follow-up uses the original R256 prime quantities and the investigator's current coherent-reflection construction for a separate comparison. Use the same thresholds, cold endpoints, warm floors, terminal receiver and signed debit as R255. The prime estimate below is a sufficient test. The comparison calculation on the modified reflection awaits review and is conditional on the construction as stated in the investigator's draft.

For each \(t\in I\), take any \(A_t\subseteq S\) and write \(a_t=1_{A_t} k\). The sets may vary at every step and depend on the actual orbit or adjoint. With \(q_t=A_{-,t}(0)\), the R255 pointwise vector identity in the plus representation gives
\[
 \sum_{i\in A_t}Z_{ti}=2q_t\langle P_+a_t,u_{t+1}\rangle
      -2q_t\langle a_t,\Delta u_t\rangle
      +q_t\mu_t\sum_{i\in A_t}k_i .
\]
The summed absolute increments cost at most
\[
 2\sup_t\|a_t\|\left(\sum_tq_t^2\right)^{1/2}
   \left(\sum_t\|\Delta u_t\|^2\right)^{1/2}=O_\eta(1).
\]
Here \(|S|\ll_\eta n/T\) and the Paley column bound give \(\|a_t\|\ll_\eta T^{-1/2}\). The summed absolute means cost \(O_\eta(T|S|/n)=O_\eta(1)\) since \(|\mu_t|\le 1/\sqrt n\) and \(\sum_t q_t=O(T)\). Consequently
\[
 \sum_t\left|\sum_{i\in A_t}Z_{ti}\right|
 \ll \sqrt{T\sum_t\|P_+a_t\|^2}+O_\eta(1).
\]
The absolute value here is taken on the spatial sum at each time.

On the branch \(E_b\le C_0\sqrt T\), select the fixed activation band and mark cutoff from R256 with \(A_t=\{i\in S:u\le\sqrt n A_{+,t}(i)\le U\}\) when \(q_t\le Q\), and empty otherwise. The fixed-cutoff tails cost the same as in the activation-band calculation. It therefore suffices to establish the forward estimate
\[
 \sum_{t\in I}\|P_+(1_{A_t}k)\|^2=o(T^{-1/2})
\]
for every such fixed band. This estimate keeps all original debit, uses the actual prime positive sector, and is weaker than the unprojected mass test \(\sum_{t,i\in A_t}k_i^2=o(T^{-1/2})\) by orthogonal projection. It leaves the exterior and the unrestricted energy range as separate obligations. In prime physical coordinates it is the summed energy of \(\mathcal U(1_{A_t}k)\) on square positions \(x\) with \(\chi_p(1-x)=+1\).

For the investigator's five-cell control with planted rotation, let \(\beta=1_{B_1}/\sqrt m\). From its explicit definitions, \(\|\beta-N\|=O(m^{-1/2})\), \(\|N-L\|=O(m^{-1/2})\), and \(KL=-\cos(1/T)L-\sin(1/T)V\). Therefore
\[
 \|(I+K)\beta\|=O(m^{-1/2}+T^{-1}),\qquad
 \|P_+\beta\|=O(m^{-1/2}+T^{-1}).
\]
For the latter use \(2P_+=I+K-J\) and \(\|J\beta\|=\sqrt{m/n}\). Every nonempty band mask within the actual receiver \(S=B_1\) is the entire cell by cell-constant dynamics. In fact take \(A_t=S\) at every time. The projected sum is at most \(O(T/m^2+1/(mT))=o(T^{-1/2})\), because \(a_t=k_i\sqrt m\,\beta\) and \(k_i=O(m^{-1})\) on this cell. Using \(\|a_t\|=O(m^{-1/2})\) and \(|S|=m\) directly in the error bounds proves
\[
 \sum_t\left|\sum_{i\in S}Z_{ti}\right|
 \ll T/m+m^{-1/2}+\sqrt{T/m}=O(T^{-1/4})
\]
since \(m\asymp T^{3/2}\). It is also the sum of individual absolute values because each time row is constant on \(B_1\). Thus the full plus inside vanishes on this genuine model, even though the unweighted and weighted forward cell counts, the unweighted occupation \(F_S/T\), and the terminal-weighted occupation \(W_p\) of the separate supplement all have positive lower limits. For \(W_p\), use \(F_i\sim L_F T/m\) throughout \(B_1\), \(\sum v_i^2=1\), and \(d/\sqrt n\sim 2\sqrt2\,T/m\).

The model comparison explains why a prime estimate should measure the surviving positive spectral component of the true activated root-column mask. It gives no estimate of this component for actual prime trajectories.
