# Removing the matching inside by mixing the two marked representations

Candidate following R258, pending independent review. Use the original two zero starts, warm weights, charged window \(I=\{a+1,\ldots,b-1\}\), threshold on \(d=b-a\), cold energy \(E_b\le8T\), charged hinge \(H\) and normalized receiver \(v\). Keep the exact signed prefix \(B_0\), threshold \(D\), and full positive occupation \(C_v\) in the R258 comparison. All estimates below are at fixed \(\eta>0\). Use counting norms and \(G=\log(2+T)\).

## A true even exterior with pointwise cancellation of the inside

Use inversion-pair atoms \(B=\{i,-i\}\cap S\) of the actual receiver, including singleton fixed points. Write \(v^B=1_Bv\); \(u_s(f)\) is the exact linear warm backward row from \(u_b(f)=Pf\), and \(U_t f=u_{t+1}(f)\). The orbits and \(v\) are even. At any time \(t\) let
\[
 \gamma_{t,i}=\operatorname{arsinh}\big(z_t(i)/(2\sqrt{w_i})\big),
 \quad \lambda_{t,i}=\frac{1}{1+\exp(2(\gamma_{t,i}-\gamma_{t,0}))}.
\]
This number is constant on each atom. Denote its own-atom value by \(\lambda_{t,B}\), and put \(\lambda_{+,t}=\lambda_t,\ \lambda_{-,t}=1-\lambda_t\). The R255 marked weights \(q_{\sigma,t}=A_{-\sigma,t}(0)\) are positive and reciprocal. The two coefficients on \(B\) cancel pointwise:
\[
 \lambda_{t,B} q_{+,t}(1+m_{t,i})k_i
 -(1-\lambda_{t,B})q_{-,t}(1-m_{t,i})k_i=0,\qquad i\in B .
\]
Indeed \(q_{+,t} A_{+,t}(i)/\sqrt{w_i}=\exp(\gamma_{t,i}-\gamma_{t,0})\), and the corresponding minus factor is its reciprocal. The cancellation holds before applying the backward row. It removes the complete matching inside, including the interaction of the two sites in an inversion pair. Let \(F_B=\{i\ne0\}\setminus B\) and set
\[
 X_{\rm mix}
 =\sum_{t,B,\sigma} \lambda_{\sigma,t,B}\sigma q_{\sigma,t}
  \left\langle 1_{F_B}(1+\sigma m_t)k,\ K U_t v^B\right\rangle .
\]
This is the true mixed-sign exterior. Other receiver atoms are in \(F_B\). Every row for a mirror atom is even. The matching cancellation permits evaluation by first aggregating the two terminal vectors \(f_{\sigma,t}=\lambda_{\sigma,t}v\) at each time.

## Paying the time dependence of the terminal mixture

For a fixed terminal input \(f\) write \(r_t(f)=\langle k,u_t(f)\rangle\), \(s_t(f)=u_t(f)(0)\), \(R_{\sigma,t}=r_t-\sigma s_t\). R255's one-step identity is
\[
 \epsilon_t(0)r_{t+1}(f)=
 \sigma q_{\sigma,t}\langle (1+\sigma m_t)k,KU_tf\rangle
 +2q_{\sigma,t}(R_{\sigma,t+1}-R_{\sigma,t})(f)
 +\sigma q_{\sigma,t}\mu_t(f).
\]
Because \(f_{+,t}+f_{-,t}=v\), the common root source still uses the one genuine adjoint. Abel summation gives two kinds of internal variation after adding both signs. The coefficient variation is
\[
 \sum_{\sigma,t=a+2}^{b-1}(q_{\sigma,t-1}-q_{\sigma,t})R_{\sigma,t}(f_{\sigma,t}).
\]
The input variation is the explicitly signed sum
\[
 J_{\rm mix}=\sum_{t=a+2}^{b-1}
 (q_{+,t-1}R_{+,t}-q_{-,t-1}R_{-,t})
     \big(v(\lambda_{t-1}-\lambda_t)\big).
\]
The two endpoint terms cost \(O(G)\). The mean and removed mark cost \(O(T/\sqrt n+T/n)\) by contraction for the two aggregated terminal vectors. In particular neither the number of atoms nor the number of sign choices enters these bounds. The input-variation row is exactly \(-z_{t-1}(0)r_t-\phi_{t-1}(0)s_t\), and \(|J_{\rm mix}|\ll G V\) for \(V=\sum_t\|v(\lambda_t-\lambda_{t-1})\|\).

The fixed-terminal observation operators \(f\mapsto(\epsilon_{t-1}(0)R_{\sigma,t}(f))_t\) have uniformly bounded norm, by the actual backward midpoint loss and the marked backward row as in R255. The moving-input estimates can use either \(O(1+V)\) by decomposing each moving terminal into its initial vector and increments, or the sharper columnwise estimate
\[
 \left\|(\epsilon_{t-1}(0)R_{\sigma,t}(f_{\sigma,t}))_t\right\|_2
 \ll 1+G\|v\,\operatorname{TV}(\lambda)\|_2,\qquad
 \operatorname{TV}(\lambda)_i=\sum_t|\lambda_{t,i}-\lambda_{t-1,i}|.
\]
For the latter, any bounded operator from terminal coordinates to the ordered time rows remains bounded by \(O(\log(2+T))\) times its original norm after keeping, in every column, a suffix with a potentially different start. Decompose each suffix into disjoint dyadic intervals with at most one interval per scale. At a fixed scale distinct intervals have disjoint row ranges and their associated column sets are disjoint. The operator norm at that scale is at most the original norm by orthogonality. For general bounded variation, normalize the positive jumps in each column by that column's positive variation and represent their cumulative sums as an average over suffixes, allowing an empty suffix. Apply the suffix estimate to the input with amplitudes multiplied by these variations, and repeat for the negative jumps. The initial value is one fixed input. This uses variation weighted by the actual terminal amplitudes.

R255's bound \(\sum_t|q_{\sigma,t}-q_{\sigma,t-1}|^2/\epsilon_{t-1}(0)^2\ll G^4\) now yields
\[
 |H+B_0+D+C_v+X_{\rm mix}+2J_{\rm mix}|
 \ll_\eta 1+G^2\min\big(1+V,\ 1+G\|v\,\operatorname{TV}(\lambda)\|_2\big).
\]
At a subcritical right-hand side this is a same-threshold reduction. If \(G^2(1+V)=o(T^{1/4})\), one can remove \(J_{\rm mix}\) as well. The debit is unchanged in both readings. No such uniform upper bound on \(V\) or signed bound on \(J_{\rm mix}\) is assumed as a conclusion.

## A hard schedule over a prescribed common time grid

Alternatively choose exactly one sign per atom and time, so that its current coefficient \(q_{\sigma,t} A_{\sigma,t}(i)/\sqrt{w_i}\) is at most one when choosing the smaller of the two. If the instantaneous minimizing schedule is usable in the Abel comparison, then its entire matching inside has absolute cost \(O_\eta(1)\). Indeed \(\sum_{t,B}\|\epsilon_t KU_tv^B\|^2\le2\) and the squared coefficient of this observed row on the matching sites sums to at most \(|I|\|k_S\|^2=O_\eta(E_b/T)\).

For arbitrary sign schedules with at most \(r\) switches per atom and a common grid of \(m\) allowed internal boundaries, the coefficient-change cost is \(O(G^2(1+rG))\) by the columnwise variation estimate. At the boundaries the total squared norm of the successive jumps \(v(\lambda_t-\lambda_{t-1})\) is at most \(r\); thus the input-change cost is \(O(G\sqrt{rm})\). For fixed \(r\) this permits \(m=\lfloor \sqrt T/G^4\rfloor\) with subcritical error, regardless of the number of atoms. The cost if the chosen schedules disagree with instantaneous minimizers is estimated by the actual forward activation square coefficients and the common piece loss. This includes one arbitrary constant sign per atom at polylogarithmic total Abel cost. It does not assert that the true minimizing schedule has few switches or agrees with that grid.

## What the comparison would decide

The soft formula gives a test without any matching inside. The first genuine exterior is still present for both signs, and the weight varies over true forward phases; the ordinary comparison of the two uncut marked sums has no such receiver dependence. A prime proof must either pay the actual input variation or retain its sign, and then control the actual mixed exterior together with the original prefix, threshold and entire occupation. A large variation does not by itself refute the signed paid comparison. A finite diagnostic should compare the fixed sign, best short schedule, and pointwise soft cancellation on the genuine prime orbit, retaining the Abel error with its sign and checking whether the exterior bound gains a genuine comparison. The small-energy branch is still direct. Critical and larger energies and the ordered Jacobi step remain open.
