# The remaining marked band when the ordinary base-scale test is small

Post-dispatch calculation pending independent review. Use the genuine parameters, actual critical orbits, hinge \(v\), and complete nonnegative debit \(D_v\) of [R273](../../research/gpt-augmented-negative-receiver-273.md). The ordinary compression is \(C_c=A_n A_n^*\) on the genuine negative bulk \(N\), \(A_n=P_N|_{\operatorname{ran}Q_c}\). On \(\operatorname{ran}Q_c\) let \(F_c=A_n^*A_n\), \(\xi=Q_c e_0\), and \(q=A_n\xi\). Write \(c_-=n_-(0)\), where \(n_-\) is the true terminal negative activation. At \(\lambda=1/T\) use
\[
 R_\lambda=(C_c+\lambda I)^{-1},\quad
 a_\lambda=\langle q,R_\lambda v\rangle,\quad
 b_\lambda=\lambda\langle v,R_\lambda v\rangle,\quad
 d_J=\langle \xi,\mathbf1_J(F_c)(F_c+\lambda I)^{-1}\xi\rangle .
\]
The unqualified R273 test remains the signed overlap at \(G^2/T\) against the entire actual debit. The results below concern only the auxiliary branch \(b_{1/T}\to0\).

For \(M,L>0\) and sufficiently large \(T\), let
\[
 J=\big(M/T,\ L/\sqrt T\big),\qquad
 a_J=\langle q,R_\lambda\mathbf1_J(C_c)v\rangle .
\]
On the genuine critical class one has the uniform bound
\[
 \frac{|H+D_v+c_-a_J|}{T^{1/4}}
       \ll \sqrt{(1+M)b_\lambda} + L^{-1/2}.               \tag{1}
\]
Both sides of the marked interval have a price. The cutoff \(M\) may grow sufficiently slowly on the auxiliary branch. The cutoff \(L\) may be taken large after the prime limit.

Indeed the true terminal identity \(c_-\xi=Q_c\delta_b-A_n^*n_N\), with \(n_N=P_N n_-\), gives
\[
 \sqrt{d_{[0,1]}}
 \le c_-^{-1}\left(\lambda^{-1/2}\|\delta_b\|+\|n_N\|\right)
 \ll T^{1/4}.
\]
The multiplier of \(\xi\) in the singular-value pairing with \(v\) is \(\sqrt{s}/(s+\lambda)\). On \(0\le s\le M/T\), the absolute tested mark is at most \(\sqrt{d_{[0,M/T]}}\|\mathbf1_{[0,M/T]}(C_c)v\|\). The rootless projected norm here is at most \(\sqrt{(1+M)b_\lambda}\). On \(s\ge L/\sqrt T\), the multiplier is at most \(s^{-1/2}\), so the absolute tested mark is \(O(T^{1/4}/\sqrt L)\). Exact zero contributes nothing to this marked calculation. Add the actual signed R273 base-shift error \(|H+D_v+c_-a_\lambda|\ll T^{1/4}\sqrt{b_\lambda}\). This proves (1).

In particular suppose \(H\ge c_0 T^{1/4}\) along genuine qualifying primes and \(b_\lambda\to0\) on this sequence. Choose \(L\) sufficiently large depending on \(c_0\) and the critical constants, and take \(M=M_T\to\infty\) with \(M_T b_\lambda\to0\) and \(M_T=o(\sqrt T)\). Then the actual middle mark satisfies
\[
 -c_-a_J\ \ge D_v+(c_0/2)T^{1/4}.
\]
In particular \(d_J\gg\sqrt T\), \(\|\mathbf1_J(C_c)v\|\gg1\), and
\(\|\mathbf1_J(F_c)\xi\|^2\gg M_T/\sqrt T\). This follows by \(|a_J|\le\sqrt{d_J}\|\mathbf1_J(C_c)v\|\), the full \(d=O(\sqrt T)\) bound, and \(s+\lambda\ge M_T/T\) on \(J\). The upper cutoff also gives \(b_{1/T}\ge(1+L\sqrt T)^{-1}\|\mathbf1_J(C_c)v\|^2\gg T^{-1/2}\) on this failing sequence. Thus \(b_{1/T}=o(T^{-1/2})\) is sufficient for a subcritical \(H\). More generally a failure in the \(b_{1/T}\to0\) branch requires root and receiver mass in the intermediate spectral band together with the adverse sign. Uniform estimates on that mass and sign remain open.

One can also take any fixed positive multiple \(\lambda=\kappa/T\) in the signed R273 identity. If \(\kappa\ge1\), \(b_{\kappa/T}\le\kappa b_{1/T}\), and the signed error is still subcritical on this branch. The direct mark in \(a_{\kappa/T}=(T/\kappa)(\langle q,v\rangle-\langle q,C_c R_{\kappa/T}v\rangle)\) costs a limited portion of the original threshold: true Paley flatness gives
\[
 \frac{c_-}{\lambda}|\langle q,v\rangle|
 \le \frac{O(1)}{\eta\kappa}\,\theta\|v\|_1 .
\]
For fixed \(\eta\) choose \(\kappa\) large enough to spend at most half of the threshold. The remainder retains the actual sign of \(\langle q,C_c R_{\kappa/T}v\rangle\) and the whole original occupation and \(|x_a|\) charges. This is an upper price allocated once, independent of the band accounting in (1).

An outward-rounded finite spot check used the archived R271 genuine trajectories and R272 spectral projector routine with \(M=L=1\). It checked the marked decomposition and the low and high inequalities for \((p,\eta)=(53,119/1000),(97,1/200),(181,119/1000)\). The respective midpoint values of \(b_{1/T}\) were \(0.554,0.570,0.473\). These finite trajectories check the calculation at fixed parameters and leave the asymptotic auxiliary regime untested.

## Low frequencies of the occupation difference

This calculation uses the full empty-visit critical class, independently of \(b_{1/T}\). Let \(h_k=z_k-x_k\), \(t_k=f_k^w-f_k^0\), \(c_k^0=(x_k+f_k^0)/2\), \(F=\sum_{k\in I}(c_k^w-c_k^0)\), and \(M_h=\tfrac12\sum_{k\in I}\langle j,t_k\rangle\). The original hinge and empty cold visits give \(\langle F,v\rangle=\sum_I\langle c_k^w,v\rangle\). Globally the actual updates give
\[
 F=Q_c\sum_{k\in I}t_k+M_h j-(h_b-h_l).
\]
The same-floor marked Lipschitz bound, the bulk inequality \(\|t_k\|^2\le \|h_k\|^2+4/T\), and the midpoint identity imply
\[
 \|h_{k+1}\|^2+\|h_{k+1}-h_k\|^2+\tfrac12|\langle j,t_k\rangle|^2
 \le \|h_k\|^2+2/T .
\]
Thus \(\|\sum_I t_k\|\ll T\), \(|M_h|\ll\sqrt T\) and \(\|h_b-h_l\|\ll1\). On the augmented domain \(\widetilde N=N\cup\{0\}\), use \(C_\gamma=P_{\widetilde N}(Q_c+\gamma jj^*)P_{\widetilde N}\), \(\gamma=T^{-1}\). For \(r_d=T^{-3/2}G^{-2}\) let \(v_d=\mathbf1_{[0,r_d]}(C_\gamma)v\). Then
\[
 |\langle F,v_d\rangle|
 \ll T\sqrt{r_d}+\sqrt T\sqrt{r_d/\gamma}+1
 \ll T^{1/4}/G+1 .
\]
Consequently the entire original warm occupation can be replaced to this accuracy by \(\langle F,\mathbf1_{(r_d,1]}(C_\gamma)v\rangle\). The signed \(F\) retains the actual cold occupation away from the physical hinge, and the original threshold and prefix debit remain in full. The estimate leaves the sign and size of the upper-band pairing open.

The same three outward-rounded finite inputs checked this decomposition and the three-term upper price before taking asymptotic bounds. The midpoint values of \(\langle F,v_d\rangle\) were \(0.00226,-0.12219,0.00073\) at \(p=53,97,181\), respectively.
