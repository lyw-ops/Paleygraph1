# Block averages of the positive activation projection

Candidate calculation following the R256 projected-activation supplement. Keep the original D2 trajectories, threshold \(\eta>0\), support \(S\), full debit and signed prefix. In the notation of that supplement put \(A_t=\{i\in S:u\le\sqrt n A_{+,t}(i)\le U\}\) for \(q_t\le Q\), and \(A_t=\varnothing\) for other times. In the fixed-band result assume \(E_b\le C_0\sqrt T\) and regard \(Q,u,U\) as fixed. The resulting conditions concern the inside only.

Partition \(I\) into contiguous blocks of lengths at most \(L\). For each block let
\[
 b_{Ji}=|J|^{-1}\sum_{t\in J}q_t1_{A_t}(i),\qquad
 a_J=k b_J,\qquad
 \bar u_J=|J|^{-1}\sum_{t\in J}u_{t+1}.
\]
All products of spatial arrays are coordinatewise. The summed error in replacing \(u_{t+1}\) by \(\bar u_J\) in the projected part is
\[
 O_\eta\!\left(L\sqrt{E_b/T}\right).
\]
Indeed the block variance identity and Cauchy along consecutive times give \(\sum_J\sum_{t\in J}\|u_{t+1}-\bar u_J\|^2\le L^2\sum_t\|\Delta u_t\|^2\). Use \(\sum_tq_t^2=O(T)\) and \(\|k_S\|=O_\eta(\sqrt{E_b}/T)\) from the true threshold support and the prime column bound. This error is \(o(T^{1/4})\) on the critical branch for \(L=o(\sqrt T)\), or at arbitrary allowed energy for \(L=o(T^{3/4}/\sqrt{1+E_b})\). Exact energy bounds and the increment and mean terms apply to the original backward row throughout.

The remaining signed projected part is \(2\sum_J |J|\langle P_+a_J,\bar u_J\rangle\), of size at most \(2\sqrt{|I|}(\sum_J |J|\|P_+a_J\|^2)^{1/2}\). Thus the small energy of the projected block averages suffices at this scale. By Jensen its cost is at most \(Q^2\) times the sum of the individual projected energies in the fixed band. For a comparison on the unrestricted energy range, use the moving upper and lower activation cutoffs in R256 in place of the fixed-band masks and allow all actual \(q_t\) in \(a_J\); the same temporal error bound applies.

## A further restriction to persistent cells on the critical branch

Put \(\pi_{Ji}=|J|^{-1}\#\{t\in J:i\in A_t\}\). For \(0<\lambda<1\), the cells with \(\pi_{Ji}\le\lambda\) satisfy \(b_{Ji}^2\le Q^2\lambda\pi_{Ji}\). Their squared norm in the summed block energy is at most \(Q^2\lambda\sum_{t,i\in A_t} k_i^2=O_{\eta,C_0}(Q^2\lambda/\sqrt T)\), using \(\|k_S\|^2=O_{\eta,C_0}(T^{-3/2})\). Orthogonal projection can only decrease this norm. Hence the low-duty part of the band costs \(O_{\eta,C_0}(Q\sqrt\lambda\,T^{1/4})\) in the signed pairing. It is enough to show
\[
 \sum_J |J|\left\|P_+\big(k b_J1_{\{\pi_J>\lambda\}}\big)\right\|^2=o(T^{-1/2})
\]
for every fixed \(Q,u,U,\lambda\), with for example \(L=\lfloor \sqrt T/\log(2+T)\rfloor\). Take the prime limsup first, then send \(\lambda\) to zero and remove the band tails. The only constraints remaining in this criterion are the true signs, positive spectral component and duty over contiguous blocks. Neither the arithmetic estimate for the persistent cells nor the charged exterior is proved here.
