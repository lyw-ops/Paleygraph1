# Return on a whole terminal piece with few relative offsets

Proposed continuation of R257. Keep the original prime D2 receiver, both zero starts and floors, the marked weight \(q_t\), and all signed prefix, threshold and occupation. R257 pays the nonconstant square-kernel correction on a singleton terminal piece. The earlier [diagonal calculation](../roadmaps/delayed-window-passage-receiver-static-diagonals.md#the-complete-multiplier-on-each-physical-offset) gives the same nonconstant convolution bound for every fixed relative offset. The use below concerns genuine block warm adjoints and their actual multi-column returned components.

Partition \(S\) into disjoint pieces \(B\) of size at most \(L\), so that every difference of two indices in any piece lies in a common set \(\mathcal D\). One option is the intersection of \(S\) with a partition of the cyclic frequency indices into intervals of length at most \(L\), so \(|\mathcal D|\le2L-1\). Choose \(L=o(T^{3/4})\) with \(L\ge1\). On each piece propagate \(Pv^B=P(1_Bv)\) through the actual warm adjoint and write \(h^B=Ku_{t+1}^B\). Introduce the exact decomposition
\[
 h^B=K I_B\alpha_B+r_B,\qquad
 G_B=I_B^* P I_B,\qquad
 \alpha_B=G_B^{-1}I_B^*u_{t+1}^B,\qquad
 r_B\perp \operatorname{ran}(K I_B).
\]
Here \(I_B\) is the inclusion from the piece coordinates into the full space. Gram eigenvalues are \(1\) and \(1-|B|/n\), so \(\sum_B\|\alpha_B\|^2\le 2\) for large \(T\). Also \(\|r_B\|^2\le\|1_{B^c}u_{t+1}^B\|^2\), by the exact projection and \(G_B\preceq I\). This can retain more of the actual returning row than the singleton column, depending on the actual transport.

Write \(\ell_B=(I+M_B)k_B\), \(m=\operatorname{diag}M_t\), \(\bar m=n^{-1}\sum m_i\), \(F_B=\{i\ne0\}\setminus B\), and \(H_t=K(M_t-\bar m I)K\). The leading R257 correction on the coherent row is
\[
 \langle \ell_B,K_{BF_B}M_{F_B}K_{F_BB}\alpha_B\rangle .
\]
Completing the intermediate coordinate sum over the whole space yields \(\bar m\langle \ell_B,G_B\alpha_B\rangle+\langle\ell_B,(H_t)_{BB}\alpha_B\rangle\). The omitted mark costs \(O_\eta(T\|k_S\|^2)\) in absolute sum across times and pieces, by \(|M_t(0)|\le1\), \(\|\ell_B\|\le2\|k_B\|\), and \(\sup\|\alpha_B\|\le2\|v^B\|\). The omitted \(B\) term costs \(O_\eta(\rho^2\sqrt{E_b})\), where \(\rho=L\sqrt{p}/n\) is the entry bound on \(\|K_{BB}\|\). These errors and the exact-local to leading replacement are subcritical.

The whole-diagonal estimate gives \(\|(H_t)_{\cdot,\cdot+d}\|_2\ll1\) for every \(d\), since \(\|m-\bar m\|_2\le\sqrt n\). Apply Cauchy in each diagonal and then over the family \(\mathcal D\):
\[
 \sum_B\left|\langle\ell_B,(H_t)_{BB}\alpha_B\rangle\right|
 \ll|\mathcal D|^{1/2}
       \left(\sum_B\|\ell_B\|^2\|\alpha_B\|^2\right)^{1/2}
 \ll\sqrt{|\mathcal D| L/n}.
\]
For the outside absolute sum, insert one sign per piece in the diagonal test. Since \(\sum_t q_t=O(T)\), the total norm-price for the weighted nonconstant return is \(O(T\sqrt{|\mathcal D| L/n})\). For the interval partition this is \(O(L/\sqrt T)=o(T^{1/4})\), uniformly also on the high energy branch. Nothing is assumed about stationarity of the pieces or the adjoint.

The first exterior coefficient \((I+M_{F_B})k_{F_B}\) paired with \(KI_B\alpha_B\) likewise completes to \(\langle[K((m-\bar m)k)]_B,\alpha_B\rangle\), up to \(O_\eta(1+\rho\sqrt{E_b}+T/\sqrt n)\) after summation. The constant row uses \(Kk=Pe_0\) and the bulk support. Its total price is at most \(O(T\sqrt{|S|}/n)\) by disjointness and the Gram bound. The mark and omitted \(B\) rows cost at most \(O_\eta(1+\rho\sqrt{E_b})\) by the same local norm estimate. Thus the signed multi-column analogue of R257 retains these two completed coherent terms and the exact transverse pairing with \(r_B\). It pays the whole nonconstant correction return inside pieces of an interval partition of length \(o(T^{3/4})\). A proof of the first tail still requires a bound on the distinct-column slope score, the mean return and the actual transverse response together with full debit. This calculation by itself supplies no localization of \(r_B\) on genuine prime trajectories.
