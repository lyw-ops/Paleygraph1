# R249 canonical traces in the actual frozen boundary problem

The actual complementary factors give an exact boundary resolvent equation at half the proposed squared regularization. They determine the positive variational minimum at a shifted canonical trace. At the unshifted trace, optimizing only the bulk trial can change the value by at most \(O(r^2)\). This rules out a bulk-trial improvement as a way to obtain a leading saving on a critical-energy subsequence while retaining that trace. The exact zero-mode boundary map also gives a sufficient all-prime criterion on the frozen mask. Its needed quantitative bound remains open. [R249 mission](../coordination/missions/round-249/prime-frozen-boundary-bound.md)

## Actual factors and an exact boundary equation

Use the true zero-floor Paley stationary row at \(t_*\) as in R248. In counting units, set \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=(4T+1)^{-1}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), \(\delta=\rho/\alpha\), and \(\gamma=1-\delta\). Write \(w=\delta Ku\), \(E=\|w\|^2\), \(j=\mathbf1/\sqrt n\), \(P=I-jj^{\mathsf T}\), \(P_s=(P+sK)/2\), and \(g=\langle j,u\rangle/2\). The stationary identities give \(g^2=1-rE/\rho^2\), \(E=O(r^{-1})\), and \(g\asymp1\). Let \(D_i=\operatorname{sgn}w_i\) in the bulk, with a consistent choice in \(\{\pm1\}\) at a zero, and \(D_0=w_0/u_0\). Set \(\varepsilon=1-D_0^2=4/u_0^2\), \(q=Pe_0\), \(v=PDj\), and \(V=[\sqrt\varepsilon q,v]\). Centered operators act on \(\operatorname{ran}P\). The Paley entry bound gives \(u_0=O(1)\). [R248 actual parameters](gpt-hard-root-schur-reduction-248.md#hard-endpoint-identities)

Extend the space by one coordinate and write
\[
 \widetilde D=\begin{pmatrix}D&\sqrt\varepsilon e_0\\
                        \sqrt\varepsilon e_0^{\mathsf T}&-D_0\end{pmatrix},
 \qquad \widetilde K_s=\operatorname{diag}(K+sjj^{\mathsf T},s).
\]
Both are self-adjoint involutions. Let \(Q:\mathbb R^2\to\mathbb R^{n+1}\) include the extra coordinate followed by \((j,0)\). Write \(\Pi_s\) for the sign-\(s\) projector of \(\widetilde K_s\), so its range is the direct sum of the embedded \(\operatorname{ran}P_s\) and \(\operatorname{ran}Q\). Put \(C_s=(I-s\widetilde D)/2\). For \(\eta>0\) the positive operator and its boundary inverse are
\[
 H_s(\eta)=\eta^2I+4\Pi_s C_s\Pi_s\quad\hbox{on }\operatorname{ran}\Pi_s,
 \qquad U_s(\eta)=Q^{\mathsf T}H_s(\eta)^{-1}Q.
\]
Indeed \((\widetilde K_s-\widetilde D)^2\) commutes with \(\widetilde K_s\), and its restriction to \(\operatorname{ran}\Pi_s\) is \(4\Pi_s C_s\Pi_s\).

For the true factors \(A_s=(u+s w)/2\), define \(x_s=P_s A_s\), with zero extra coordinate when embedded. Their means are \(g\), and \(P_{-s}A_s=r x_{-s}\). At the root \((A_s(0),s)\) belongs to the sign-\(s\) eigenspace of the extended root block. This follows from \(A_s(0)=u_0(1+sD_0)/2\) and \(\sqrt\varepsilon=2/u_0\). Hence with \(b_s=(s,g)^{\mathsf T}\) and \(y_s=Qb_s+x_s\),
\[
 (A_s,s)=y_s+r x_{-s},\qquad C_s(A_s,s)=0,\qquad C_s(A_{-s},-s)=(A_{-s},-s).
\]
Set \(d_s=r b_s-b_{-s}=(s\alpha,-g\rho)^{\mathsf T}\) and \(c_s=b_s-r b_{-s}=(s\alpha,g\rho)^{\mathsf T}\). Apply \(\Pi_s\) to the two complementary equations. The first gives \(\Pi_s C_s y_s=-r\Pi_s C_s x_{-s}\), and the second gives
\[
 \Pi_s C_s x_{-s}=Qb_{-s}+r x_s-\Pi_s C_s Qb_{-s}-r\Pi_s C_s x_s.
\]
Substitute \(x_s=y_s-Qb_s\) to obtain the exact identity
\[
 (\kappa\Pi_s C_s\Pi_s+r^2 I)y_s=r\Pi_s(I-C_s)Qd_s.                  \tag{1}
\]
In particular, at \(\eta_0^2=4r^2/\kappa=\gamma^2/\delta\), write \(H_s=H_s(\eta_0)\) and \(U_s=U_s(\eta_0)\). Since \(\Pi_s(I-C_s)Q=\kappa^{-1}Q-H_sQ/4\), (1) gives
\[
 H_s(\kappa y_s+rQd_s)=\frac{4r}{\kappa}Qd_s,
 \qquad
 U_s d_s=\frac{\kappa}{4r}c_s.                                       \tag{2}
\]
The second equality uses \(Q^{\mathsf T}(\kappa y_s+rQd_s)=c_s\). Also \(d_s^{\mathsf T}c_s=\alpha^2-g^2\rho^2=r(E+4)\). Consequently
\[
 d_s^{\mathsf T} U_s d_s=\frac{\kappa}{4}(E+4).                       \tag{3}
\]
This identifies a scalar boundary measurement in each sign using only the actual canonical trace and the frozen physical mask. It does not bound the right side at the required prime scale.

## The bulk variational problem at the canonical trace

For a real boundary vector \(c\), define the positive Dirichlet value
\[
 \mathfrak q_s(c)=\min_{\substack{x\in\operatorname{ran}\Pi_s\\Q^{\mathsf T}x=c}}
                       x^{\mathsf T}H_s x=c^{\mathsf T}U_s^{-1} c .       \tag{4}
\]
The formula follows by completing the positive square, or by requiring \(H_s x\) to lie in \(\operatorname{ran}Q\). In (2) the row \(X_s=\kappa y_s+rQ d_s\) has trace \(c_s\) and satisfies exactly this condition. Thus \(X_s\) is the minimizer at \(c_s\), and
\[
 U_s^{-1}c_s=\frac{4r}{\kappa}d_s,\qquad
 \mathfrak q_s(c_s)=\frac{4r^2}{\kappa}(E+4).                          \tag{5}
\]
This gives an exact lower bound on every competitor near that trace. For any real \(h\),
\[
 \mathfrak q_s(c_s+h)=\mathfrak q_s(c_s)+\frac{8r}{\kappa}d_s^{\mathsf T}h
                                    +h^{\mathsf T}U_s^{-1}h.             \tag{6}
\]
Since one may use the test \(Qh\) in (4), \(0\preceq U_s^{-1}\preceq(4+\eta_0^2)I_2\). Taking \(h=b_s-c_s=r b_{-s}\) in (6) proves
\[
 \mathfrak q_s(b_s)=\frac{4r^2}{\kappa}(E+4)+O(r^2).                   \tag{7}
\]
The projected canonical factor itself attains this up to an additive \(O(r^2)\). Indeed \(y_s=\kappa^{-1}(X_s-rQd_s)\), and (2) gives \(\langle X_s,H_sQd_s\rangle=(4r/\kappa)\|d_s\|^2=O(r)\). Expanding its square gives \(y_s^{\mathsf T}H_s y_s=\kappa^{-2}\mathfrak q_s(c_s)+O(r^2)\). Here replacing \(\kappa^{-2}\) by 1 costs \(O(r^4(1+E))=O(r^3)\). All constants are prime-uniform.

The natural mission regularization \(\eta^2=2\gamma^2/\delta\) doubles \(\eta_0^2\). It can only increase (4), and its values are at most twice those at \(\eta_0\), by pointwise comparison of the positive forms. Therefore on a genuine subsequence with \(E\gtrsim\sqrt T\), changing the bulk trial with trace fixed at \(b_s\) cannot produce a value \(o(r^2\sqrt T)\) at either regularization. Equation (6) also gives \(\mathfrak q_s(c_s+h)\ge(1-o(1))\mathfrak q_s(c_s)\) when \(E\to\infty\) and \(\|h\|=o(rE)\). This tests the specific mechanism of improving the projected-factor trial at a canonical trace. It makes no claim that such a prime subsequence exists. Changing boundary direction by an amount comparable to \(rE\), or obtaining new arithmetic control on the genuine operator, involves a different estimate.

## Exact zero modes on the frozen mask

Let \(F=PDP\), \(L=K-F\), and write \(\widetilde D\) in the decomposition into the centered space and the auxiliary boundary as
\[
       \widetilde D=\begin{pmatrix}F&V\\ V^{\mathsf T}&B\end{pmatrix}.
\]
Here \(B=Q^{\mathsf T}\widetilde DQ\) is a real symmetric two-by-two matrix. If \(Lh=0\), then \(Fh=Kh\) and norm saturation for the contraction \(F\) gives \(V^{\mathsf T}h=0\), using \(I-F^2=VV^{\mathsf T}\). It also gives \(F^2h=h\), so \(LKh=0\). Hence if \(Z=L^+V\), with the real symmetric Moore–Penrose inverse, then \(LZ=V\) and both \(Z\) and \(KZ\) map into \((\ker L)^\perp\).

Define \(B_{\mathrm{eff}}=B+V^{\mathsf T}Z\). This is symmetric. The relation \(LZ=V\) implies \(\widetilde D(Zc,c)=(KZc,B_{\mathrm{eff}}c)\). Apply \(\widetilde D\) again. Its centered component yields \(LKZ=VB_{\mathrm{eff}}\), so \(KZ=ZB_{\mathrm{eff}}\) by the orthogonality just proved. Now the boundary component gives \(B_{\mathrm{eff}}^2=I_2\). The matrix \(Z^{\mathsf T}Z\) commutes with \(B_{\mathrm{eff}}\) by \((KZ)^{\mathsf T}KZ=Z^{\mathsf T}Z\).

Write \(P_s^{\mathrm{eff}}=(I_2+s B_{\mathrm{eff}})/2\) and let \(B_s^0=Q^{\mathsf T}\mathbf1_{\{0\}}(\widetilde K_s-\widetilde D)Q\). The kernel consists of \((Zc+h,c)\) with \(c\in\operatorname{ran}P_s^{\mathrm{eff}}\) and \(h\in\ker L\). These graph vectors and the discarded centered kernel are orthogonal. Orthogonal projection onto the graph, whose boundary-adjusted squared norm is \(c^{\mathsf T}(I_2+Z^{\mathsf T}Z)c\), gives
\[
 B_s^0=P_s^{\mathrm{eff}}(I_2+Z^{\mathsf T}Z)^{-1}P_s^{\mathrm{eff}},
 \qquad
 B_+^0+B_-^0=(I_2+V^{\mathsf T}(L^2)^+V)^{-1}.                         \tag{8}
\]
The sum is positive definite at every fixed prime for every permitted actual assignment at zeros. This provides an exact-kernel sufficient test. If \(\lambda_{\min}(B_+^0+B_-^0)/\sqrt r\to\infty\) along all eligible primes, then by \(V\perp\ker L\) and monotonicity in the positive spectral parameter, the proposed regularized \(V\)-Gram is \(o(r^{-1/2})\). Indeed it is bounded above by \(\delta^{-1}V^{\mathsf T}(L^2)^+V\). This fixed-prime positive matrix identity gives no uniform size for its smallest eigenvalue. Rank estimates on exact localized modes distinguish dimensions, whereas (8) requires their quantitative boundary projection. The density-one bounded-doubling gap has a separate support-structure hypothesis and does not give this projection on the actual masks. [Exact-rank scope](rank-partitions.md#exact-localization-through-prime-orders) · [Structured gap scope](coset-progression-gap.md)

For completeness, \(A=K-\delta F\) satisfies \(A^2+\gamma^2 I=2\gamma^2 I+\delta L^2+\delta\gamma VV^{\mathsf T}\). If \(J=V^{\mathsf T}(2\gamma^2 I+\delta L^2)^{-1}V\), inversion of the positive update gives the original regularized Gram \(J(I_2+\delta\gamma J)^{-1}\). The full actual R248 inverse is comparable to \(1+E\) at this regularization. Since \(\delta\gamma=O(T^{-1})\), the update preserves the \(o(T^{1/2})\) condition in both directions. Thus the sufficient kernel condition gives the original endpoint energy condition and the original R227–R220 first-tail transfer. No uniform arithmetic estimate for the frozen Gram or for the exact boundary masses is proved here. No numerical evidence is used. The first credited tail and subsequent ordered nonzero-frequency pairing remain open. [Actual endpoint transfer](gpt-hard-root-schur-reduction-248.md#positive-base-and-exact-correction)
