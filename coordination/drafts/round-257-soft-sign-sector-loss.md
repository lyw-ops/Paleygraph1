# Sector loss for the actual warm adjoint

This is another signed inside estimate using the original R256 terminal receiver and the full debit. Use \(h_t=Ku_{t+1}\), \(M_t=\operatorname{diag}(m_{ti})=\operatorname{diag}(z_t/\phi_t)\), \(q_t=A_{-,t}(0)\) and \(\Delta_t=u_{t+1}-u_t\). All sums use the original charged times \(I=\{a+1,\dots,b-1\}\). Write \(h_{\pm,t}=P_\pm h_t\) using the genuine Paley sectors. The identity \(h_t=K M_t h_t+2K\Delta_t\) gives
\[
 \begin{split}
 \sum_i \big[(1-m_{ti})h_{+,t}(i)^2+(1+m_{ti})h_{-,t}(i)^2\big]
 &=\langle h_t,(I-KM_t)h_t\rangle\\
 &=\|u_{t+1}\|^2-\|u_t\|^2+\|\Delta_t\|^2 .             \tag{1}
 \end{split}
\]
The cross terms cancel because \(M_t\) is symmetric and \(K\) has eigenvalues \(+1,-1\) on the two sectors. Both weights are nonnegative, so their full sum over space and time is at most \(2\|v\|^2\).

The plus inside on any chosen mask in \(I\times S\) is \(q_t k_i(1+m_{ti})(h_{+,t}(i)+h_{-,t}(i))\). The \(h_-\) part has absolute total \(O_\eta(\sqrt{E_b/T})\), by Cauchy with (1), \(\sum q_t^2=O(T)\), and \(\|k_S\|=O_\eta(\sqrt{E_b}/T)\). This estimate applies even when the absolute value is taken on each time-coordinate summand and uses no projected norm of a cut root column.

There is a complementary deletion for the \(h_+\) part. Partition \(I\) into blocks \(J\) of lengths at most \(L\). Choose a threshold \(\delta>0\), and mark the coordinates
\[
 G_J=\{i\in S: |J|^{-1}\sum_{t\in J}(1-m_{ti})\ge\delta\}.
\]
They can be deleted from the inside throughout that block, including at times with \(m_{ti}>0\). In fact the block average \(\bar h_{+,J}\) of \(h_{+,t}\) satisfies
\[
 \delta\sum_J |J|\|1_{G_J}\bar h_{+,J}\|^2
 \le 2\sum_{ti}(1-m_{ti})h_{+,t}(i)^2
       +4\sum_J\sum_{t\in J}\|h_{+,t}-\bar h_{+,J}\|^2
 \ll 1+L^2 .
\]
Use the block variance identity and \(\sum_t\|\Delta_t\|^2\le1\) for the last term. Transferring back to individual times gives \(\sum_J\sum_{t\in J}\|1_{G_J}h_{+,t}\|^2\ll (1+L^2)/\delta\) when \(0<\delta\le2\). Consequently the actual plus inside on these masks, in individual absolute values, costs
\[
 O_\eta\!\left(\sqrt{E_b/T}\,\frac{1+L}{\sqrt\delta}\right).
\]
For \(E_b=O(\sqrt T)\) and fixed \(\delta\), one may take \(L=o(\sqrt T)\). At all energies the sufficient time range is \((1+L)/\sqrt\delta=o(T^{3/4}/\sqrt{1+E_b})\). The signed prefix, threshold, and entire occupation can still be paired with \(v\). Thus after this deletion an unresolved middle band on the positive sector is confined to blocks in which the same receiver coordinate has small mean positive-phase defect \(1-m_{ti}\). This differs from requiring a small projection of each band mask. It does not by itself suppress the persistent positive half in the shifted six-cell control. A bound on the actual remaining signed pairing and exterior is still needed on primes.

## An inverse weighted by the actual opposite activation

For the entire inside put \(a_t=(1+m_t)1_S k\), with coordinatewise products. A subset can multiply \(a_t\) by its indicator. Let \(\Lambda_t=\operatorname{diag}(1-m_t+T^{-1})\) on the full space, \(V_+=\operatorname{ran}P_+\), and \(R_t=P_+\Lambda_t P_+|_{V_+}\). By (1) and \(\|h_+\|\le1\), \(\sum_t\langle h_{+,t},R_t h_{+,t}\rangle\le 2+|I|/T\). Consequently
\[
 \sum_t q_t|\langle a_t,h_{+,t}\rangle|
 \le (2+|I|/T)^{1/2}
 \left(\sum_t q_t^2\langle P_+a_t,R_t^{-1}P_+a_t\rangle\right)^{1/2}.    \tag{2}
\]
The condition that the inverse-price sum in (2) be \(o(\sqrt T)\) suffices for a subcritical true inside at all energies. It is weaker than the corresponding unweighted projected-norm requirement, since \(R_t^{-1}\preceq T I\). It can also retain all activations in a single weighted row, so it does not divide the signed expression into independent band estimates. The outside and debit are the original ones.

The inverse price has the exact extension formula
\[
 \langle P_+a,R_t^{-1}P_+a\rangle
  = \min_{P_+f=P_+a} \sum_i \frac{f_i^2}{1-m_{ti}+T^{-1}}.              \tag{3}
\]
The minimizer is \(f=\Lambda_t R_t^{-1}P_+a\), where \(R_t^{-1}P_+a\in V_+\). Differences with any other feasible \(f\) are orthogonal in the \(\Lambda_t^{-1}\) norm to this minimizer. In this test an extension can place weight at different signed coordinates, including outside \(S\), when it preserves the exact positive projection. This leaves the original scalar pairing unchanged.

For example, the shifted six-cell control gives a small inverse price on any compact interior interval of the early mixed plateau, where the preceding projected completion fails. On that interval \(a_t\) is constant with values \(a_+,a_-=O(1/m)\) on the two halves, and \(m_{B_-}=-1+O(1/T)\). In (3) first use \((a_--a_+)1_{B_-}\), then add the positive projection of the residual \(a_+1_{B_1}\) to obtain an exactly feasible extension. The first part has weighted squared cost \(O(m^{-1})\) because the weight is bounded below on \(B_-\). The residual has ordinary norm \(O(m^{-1}+m^{-1/2}/T)\), since \(1_{B_1}/\sqrt m\) is within \(O(m^{-1/2}+T^{-1})\) of the negative sector. Its weighted squared cost is \(O(T/m^2+1/(mT))\). The squared parenthesis in (2) on the mixed plateau is therefore \(O(T/m+T^2/m^2+m^{-1})=o(\sqrt T)\). The actual inside on compact negative-phase intervals and the short transition regions is paid by the same weak and short-time bounds as in the control. This illustrates the weighted mechanism using only actual forward slopes, the true root column, and the positive sector. No corresponding prime extension estimate has been proved.
