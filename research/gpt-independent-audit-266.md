# R266 independent mathematical audit

## Verdict

**Verified within scope.** At the stated prime radii, deleting the two exterior high-Gram weights while retaining the full normalized inverse costs \(O(T^{1/4}/G)\) in each energy branch. The quadratic marked coefficient can also be removed inside the inverse with both original cuts fixed, at cost \(O(T^{-1}G^3)\) at critical energy and \(O(T^{-3/4}G^4)\) at higher energy. Independent outward calculations on the actual prime orbits at \(53\) and \(181\) verify that compressing the normalized real matrix before inversion reverses the signed finite excess, with or without the inverse cutoff. At most two discarded active directions can enter through the Schur complement. Its signed effect still needs a joint upper bound with the genuine central annulus at the full original debit. No first-tail subclass under the stated activity premise alone, higher-energy domination, or ordinary Lovász theta limit follows.

This is an independent agent assessment of the frozen package. The [zero-tool blind assessment](../coordination/drafts/round-266-blind-assessment.md) is preserved. The detailed phase adds source comparison, receipt verification, and numerical replays.

## The genuine ledger and its errors

Fix \(\eta>0\) through primes \(p\equiv1\bmod4\). Set \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(s=3T\), \(b=4T\), \(d=b-a\), \(m=d-1\), \(I=\{l,\ldots,b-1\}\) and \(G=\log(2+T)\). Use counting norms and \(j=\mathbf1/\sqrt n\), \(P=I_n-jj^\mathsf T\). For a primitive root \(g_*\), the Fourier symbol is \(\chi_p(1-g_*^{2k})\). The two inverted arguments differ by the square \(-g_*^{-2k}\). The symbol is real and even, vanishes only at zero frequency, and gives \(K^\mathsf T=K\), \(K^2=P\) and \(Kj=0\).

Both \(x_0=z_0=0\) and both updates are \((y+K\phi(y))/2\) with \(\phi_i(y)=\sqrt{y_i^2+4w_i}\) at the corresponding fixed floor. Both marked weights are one. Cold and warm bulk weights are \(0\) and \(1/(nT)\), respectively. The reduction uses the resulting centered, inversion-even orbits. Put \(c_t=(z_t+\phi^w(z_t))/2\), \(\theta=\eta d/\sqrt n\), and off the mark \(g_i=[-x_b(i)-|x_a(i)|-\sum_I c_t(i)-\theta]_+\), with \(g_0=0\). Use \(H=\|g\|\), \(v=g/H\) if \(H>0\) and \(v=0\) otherwise, and \(w=Pv\). Define the actual increments \(\delta_t=x_{t+1}-x_t\). Pairing the hinge and telescoping gives
\[
\begin{aligned}
Z&=\theta\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,\\
E_v&=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle
=\langle x_b-x_l-m\delta_b,v\rangle,\qquad
H=-m\langle\delta_b,w\rangle-Z-E_v .
\end{aligned}
\]
The threshold counts \(d\) units and the warm sum has \(m\) terms. The outgoing step uses \(x_{b+1}\). The prefix uses \(x_l=x_a+\delta_a\), and the prefix and speed error can each be negative. In particular negative \(E_v\) increases the excess. The full drift includes \(x_s-x_l-(m-T)\delta_b\) before the late block. The paired ledger is zero when \(H=0\).

Use actual terminal bulk signs in \(M\), taking minus on inversion-atom ties, and set \(M(0)=x_b(0)/\sqrt{4+x_b(0)^2}\). The hinge support is strictly terminal-negative and excludes the mark. On \(j^\perp\), write \(S=PMP\), \(C=KS\), \(A=(I+C)/2\), \(N=I-C\), \(f=\phi^0(x_b)\), \(h=PMj\), \(\mu=j^\mathsf Tf/2\), and \(u=\delta_s\). For \(2r_t=\phi^0(x_t)-f-M(x_t-x_b)\), subtract two successive updates. This yields
\[
\begin{aligned}
\delta_b&=A^Tu+Y,\qquad
Y=\sum_{t=s}^{b-1}A^{b-1-t}K(r_{t+1}-r_t),\\
\delta_b&=N^*Kf/2-\mu h,\qquad
\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2 .
\end{aligned}
\]
Here \(T\) is an exponent, \(r_b=0\), and the terminal forcing has exponent zero. The marked and bulk streams split each input to \(K\). The second line uses \(Mf=x_b\), \(Kf=x_b+2\delta_b\), and \(\|f\|^2=E_b+4\), where \(E_b=\|x_b\|^2\).

The genuine self-adjoint pencil is \(\Lambda=(K-S)K(K-S)=KN^2\) on \(j^\perp\), with zero extension on \(j\). Let \(L_t=t^2(\Lambda^2+t^2I_n)^{-1}\), \(\tau=G/\sqrt T\), \(w'=(I_n-L_\rho)w\), and \(J_T=\{i:0\le i\le T,\ |i-T/2|\le\sqrt{T\log T}\}\). The exact smooth response uses the full binomial sum in
\[
\mathcal A_c=-m\sum_{i\in J_T}2^{-T}\binom{T}{i}
 \langle C^i KL_\tau K u,L_\tau w'\rangle,\qquad
Y_s=-m\langle Y,w'\rangle,\qquad
\mathcal M=m\mu\langle h,L_\rho w\rangle.
\]
The full sum gives \(\mathcal A\). The exact remainders are \(e_{\rm out}=-m\langle A^Tu,w'\rangle-\mathcal A\), \(e_{\rm time}=\mathcal A-\mathcal A_c\), and \(e_{\rm in}=-m\langle Kf,NL_\rho w\rangle/2\). Thus
\[
H=\mathcal A_c+\mathcal M+Y_s-Z-E_v+e_{\rm out}+e_{\rm time}+e_{\rm in}.
\]
For \(g_t(\lambda)=\lambda/(\lambda^2+t^2)\), the centered complement identities are \(I-KL_tK=N^2g_t(\Lambda)K\) and \(I-L_t=(N^*)^2Kg_t(\Lambda)\). Split the input complement first and commute only the polynomial \(N^2\) through \(A^T\). The variation of the zero-extended binomial weights is twice their maximum, including both endpoints. Factoring the power at its midpoint gives \(\|N^2A^T\|=O(T^{-1})\). With \(\|g_\tau\|=1/(2\tau)\) and the inherited late speed \(\|\delta_b\|\le\|u\|\ll T^{-1/4}\), this gives \(e_{\rm out}=O(T^{1/4}/G)\). The centered binomial moment bound gives omitted mass at most \(2T^{-2}\), hence \(e_{\rm time}=O(T^{-5/4})\). Neither smooth endpoint is a binary projector.

For centered complex \(y\) and integer \(k\ge1\), expanding \(I-C^k\) twice gives
\[
\|Ny\|\le 2\|y\|/k+(k-1)\|N^2y\|/2.
\]
For \(y=L_r v'\) with centered \(v'\), use \(\|N^2 L_r\|\le r/2\) and \(k=\lceil r^{-1/2}\rceil\) for \(0<r\le1\). This yields \(\|NL_r\|\ll\sqrt r\) on the centered space. With \(\epsilon^2=1-M(0)^2\) and \(q=Pe_0\), the exact contraction loss is
\[
\|y\|^2-\|Cy\|^2
=\epsilon^2|q^\mathsf Ty|^2+|h^\mathsf Ty|^2
=2\operatorname{Re}\langle Ny,y\rangle-\|Ny\|^2 .
\]
The first two terms measure the marked norm loss in \(M\) and the loss of the constant mode in \(PM\). They imply \(\|L_rh\|\ll r^{1/4}\). The remainder at radius \(r\) costs \(O(m\sqrt{E_b+4}\sqrt r)\) and the signed mean is bounded in magnitude by \(O(m\mu r^{1/4})\).

| Branch | \(\rho\) | \(\rho_0\) | Gram \(\gamma\) | Real inverse \(b_*\) |
|---|---|---|---|---|
| \(E_b\asymp\sqrt T\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) | \(T^{3/2}G^2\) | \(T^{3/4}G\) |
| \(\sqrt T\ll E_b\le8T\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) | \(T^{3/2}G^4\) | \(T^{7/8}G\) |

The terminal energy identity gives \(\mu=O(1)\) and \(O(T^{1/8})\) on the respective branches. Substitution gives \(e_{\rm in}=O(T^{1/4}/G)\) at \(\rho\) and the same cost for the **complete** outgoing term at \(\rho_0\). Only the smooth \(\rho\) filter appears in the main comparison. At \(E_b=o(\sqrt T)\), \(H\le\sqrt{E_b}\) already settles the bound.

The identities hold for all visits. Honest empty visits mean no strictly positive cold height on the charged support at times \(I\). Under the inherited adjoint comparison they give the first rectangle, actual signed prefix, zero honest affine defect, and \(O(1+G^2)\) static Abel cost. Other donors can still switch. Visiting histories carry the second rectangle, temporal charges and signed affine correction in the inherited interpretation. A norm payment \(m\|Y\|=o(T^{1/4})\) or an absolute payment on the actual smooth complementary scalar removes that activity at its stated scope. If only one stream is paid, keep the other on \(w'\) with its sign. A sharp-complement payment uses \(KE_\tau K\), \(E_\tau-E_\rho\), and the signed mean at \(E_\rho-E_{\rho_0}\), with \(E_t=\mathbf1_{[-t,t]}(\Lambda)\). A whole-receiver price stays on that receiver. In particular the inherited direct marked-column estimate \(O_\eta(T^{-1/2}\sqrt{E_b})\) is for the original unsmoothed receiver. Reusing it on \(w'\), or moving the genuine inner test to the homogeneous power, requires the corresponding tested activity price.

## Five physical columns and their normalized inverse

Let \(D\) be the binary terminal diagonal with \(D(0)=1\) and the actual bulk signs. Write \(Q=K+jj^\mathsf T\), \(L_0=Q-D\), \(L=K-S\), \(c=j^\mathsf TDj\), \(y=PDj\), and \(s_0=1-M(0)\). Since \(M=D-s_0 e_0e_0^\mathsf T\), expanding \(PDP\) gives
\[
L-L_0=(c-1)jj^\mathsf T+jy^\mathsf T+yj^\mathsf T+s_0qq^\mathsf T
     =V_3 W V_3^\mathsf T,\qquad
W=\begin{pmatrix}c-1&1&0\\1&0&0\\0&0&s_0\end{pmatrix},
\]
where \(V_3=[j,y,q]\). The equality \(Lj=0\) gives \(\Lambda=LQL\), while \(\Lambda_0=L_0QL_0=Q-2D+DQD\). Put \(V=[j,y,q,L_0Qy,L_0Qq]\). In its five coefficient coordinates let \(B_0=[e_1,e_2,e_3]\) and \(B_1=[(1-c)e_1-e_2,e_4,e_5]\). These satisfy \(VB_0=V_3\), \(VB_1=L_0QV_3\) because \(Qj=j\). Direct expansion gives
\[
\Delta=\Lambda-\Lambda_0=V\Gamma_0 V^\mathsf T,\qquad
\Gamma_0=B_0WB_1^\mathsf T+B_1WB_0^\mathsf T+B_0W(V_3^\mathsf TQV_3)WB_0^\mathsf T .
\]
Thus the range has dimension at most five even when the columns are dependent.

Set \(R_0=(\Lambda_0-i\rho I_n)^{-1}\), \(R=(\Lambda-i\rho I_n)^{-1}\) and \(\mathscr H=\operatorname{Im}(V^\mathsf TR_0V)=\rho V^\mathsf TR_0^*R_0V\). The last equality follows by the self-adjoint spectral theorem, and gives \(\ker\mathscr H=\ker V\). On \(S_H=(\ker V)^\perp\) use
\[
U=\sqrt\rho R_0V\mathscr H^{-1/2},\quad
\Theta=\mathscr H^{-1/2}\operatorname{Re}(V^\mathsf TR_0V)\mathscr H^{-1/2},\quad
\Gamma=\mathscr H^{1/2}\Gamma_0\mathscr H^{1/2}.
\]
Then \(U^*U=I_{S_H}\) and \(U^\mathsf T\overline U=I_{S_H}\). Write \(J_\Gamma\) for the orthogonal projection in \(S_H\) onto \(S_\Gamma=\operatorname{ran}\Gamma\). The normalized middle factor from the resolvent identity is \(\Gamma[I+(\Theta+iI)\Gamma]^{-1}\). In \(S_\Gamma\oplus\ker\Gamma\) the bracket is block lower triangular, with active block \((B+iI)\Gamma_{\rm ran}\) for \(B=\Gamma_{\rm ran}^{-1}+(J_\Gamma\Theta J_\Gamma)|_{S_\Gamma}\), and identity on the inactive diagonal. Thus \(B\) is real symmetric and
\[
\rho(R-R_0)=-U\mathcal K U^\mathsf T,\qquad
\mathcal K=J_\Gamma(B+iI)^{-1}J_\Gamma,\qquad
\|\mathcal K\|\le1 .
\]
The inverse acts on the correction support and is zero-extended, including the rank-zero case. The calculation uses ordinary transpose across the two exteriors. The adjoint appears in the positive Gram and the isometry.

## The recentered score and the two exterior prices

The binary pencil has vanishing mixed blocks. With \(P_N\) the negative coordinate block and \(\mathcal Q=(I_n+Q)/2\), its restriction there is \(4P_N\mathcal Q P_N\); its positive block is nonpositive. The uncentered \(v\) belongs to the negative block. For each column of \(V\), its negative restriction is \(P_N\mathcal Q\) applied to a uniformly bounded vector. For \(j,y,q\) use \(P_Nj=P_N\mathcal Q j\), \(P_Ny=-(1+c)P_Nj\), and \(P_Nq=-P_Nj/\sqrt n\). For either last column use \(P_NL_0Qz=2P_N\mathcal Q z\). The squared norm of \(\mathcal Q P_N R_0|_N\) is bounded by \(\sup_{\lambda\ge0}\lambda/[4(\lambda^2+\rho^2)]=1/(8\rho)\).

Set \(c_M=j^\mathsf TMj\), \(\alpha=j^\mathsf Tv\), and \(h'=h-(1-c_M)j=-2P_Nj-s_0e_0/\sqrt n\). The full-space filter satisfies \(L_\rho j=j\); the actual mean row \(h\) is centered. Since \(L_\rho=\rho\,\operatorname{Im}R\), the exact recentered formula is
\[
\mathcal M=m\mu(1-c_M)\alpha+M'_0-m\mu\,\operatorname{Im}(x^\mathsf T\mathcal K z),\qquad
M'_0=m\mu\rho\,\operatorname{Im}(h'^\mathsf TR_0v),\quad
x=U^\mathsf T h',\quad z=U^\mathsf T v .
\]
The explicit constant is nonnegative, shares \(\alpha\) with the threshold \(\eta d\alpha\), and must stay in the excess. From \(|\operatorname{supp}v|\theta^2\le E_b\) and \(\|v\|\le1\) we only obtain \(\alpha\le \sqrt{E_b}/(\eta d)\), which permits decision-scale size at critical energy. The binary baseline \(M'_0\) differs from R265's \(M_0\). Its marked part pairs to zero by block invariance; the remaining left row is a multiple of \(P_N\mathcal Q j\). This gives \(M'_0=O(m\mu\sqrt\rho)\), in particular \(O(G^{-1})\) and \(O(T^{-1/8}/G)\) using the two inherited energy bounds.

The same block norm gives \(\|V^\mathsf TR_0v\|\ll\rho^{-1/2}\|v\|\), and splitting the marked part of \(h'\) gives \(\|V^\mathsf TR_0h'\|\ll\rho^{-1/2}+n^{-1/2}\rho^{-1}\). For \(D_g=\mathbf1_{(0,\gamma]}(\mathscr H)|_{S_H}\), set \(x_L=D_gx,\ z_L=D_gz,\ x_H=x-x_L,\ z_H=z-z_L\). Each high part receives the factor \(\sqrt\rho/\sqrt\gamma\). Consequently
\[
\|x_H\|\ll\gamma^{-1/2}\big(1+(n\rho)^{-1/2}\big),\qquad
\|z_H\|\ll\gamma^{-1/2}\|v\|.
\]
The **full-minus-restricted** signed cost is exactly \(-m\mu\,\operatorname{Im}(x_H^\mathsf T\mathcal K z+x_L^\mathsf T\mathcal K z_H)\). Both radii have \(n\rho\to\infty\). The isometry bounds the full test norms by \(\|h'\|\) and \(\|v\|\), and contraction gives the price \(O(m\mu/\sqrt\gamma)\). It is \(O(T^{1/4}/G)\) with the table and the mean bounds below. This bound concerns the specified physical columns. On the already restricted exteriors one can additionally replace \(\mathcal K\) by \(F\mathcal K F\) for \(F=\mathbf1_{[-b_*,b_*]}(B)\) zero-extended on \(S_H\). The spectral theorem gives a separate price at most \(m\mu\|h'\|\|v\|/\sqrt{1+b_*^2}=O(T^{1/4}/G)\), using the inherited energy bounds. \(F\) is formed from the full active \(B\).

## The R259 input and the marked-coefficient deletion

The bound [R259 audit](gpt-independent-audit-259.md) states the same-floor lag argument for the warm orbit. Its hypotheses permit the following application to the actual cold zero start. For any fixed time-independent nonnegative weights of total \(W_0\), the coordinate activation is 1-Lipschitz, satisfies \(\|\phi(x_t)\|^2=\|x_t\|^2+4W_0\), and is nonnegative. For \(\mu_t=j^\mathsf T\phi(x_t)/2\), midpoint expansion using \(K^2=P\) gives
\[
\|x_{t+1}\|^2+\|\delta_t\|^2=\|x_t\|^2+2W_0-2\mu_t^2 .
\]
Thus \(\sum_{t<L}\mu_t^2\le LW_0\) and \(\|x_k\|^2\le2kW_0\) at zero start. Apply the same expansion to \(x_{t+k}-x_t\) at the **same floor**. The squared loss includes \(2|\mu_{t+k}-\mu_t|^2\), because the activation difference loses its constant mode, and the other losses are nonnegative by the coordinate Lipschitz bound. Summing yields \(\sum_{t\ge0}|\mu_{t+k}-\mu_t|^2\le kW_0\). Adjacent length-\(k\) averages therefore differ by at most \(\sqrt{W_0}\). Double the forward averaging length from one at time \(t\) until it is at least \(t+1\). At that scale the prefix square bound gives an average of magnitude at most \(\sqrt{2W_0}\), so \(\max_{t\le b}\mu_t=O(G)\) for \(W_0=1\). This uses the original one-orbit, zero-start law, including its forward continuation in the doubling argument, and works across the full cold energy range. It uses no visit, activity, or warm-to-cold transfer premise.

The prime column bound \(\|Ke_0\|_\infty\le\sqrt p/n\) in R259 comes from two Jacobi sums for each Fourier coefficient. It gives \(|(K\phi^0(x_t))(0)|\le2\sqrt n\|Ke_0\|_\infty\mu_t\). Iteration at the marked coordinate gives \(|x_b(0)|=O(G)\), hence \(\epsilon^{-1}=\sqrt{4+x_b(0)^2}/2=O(G)\) for the unit mark. The diagonal is \(q^\mathsf TQq=K_{00}=-1/n\). Indeed twice the character sum over the nonzero squares is \(\sum_{t\ne0}\chi_p(1-t)+\sum_t\chi_p(t(1-t))\). The first sum is \(-1\). The second is \(-1\) by completing the square, since counting the solutions of \((u-v)(u+v)=1/4\) gives \(p-1\) and \(\chi_p(-1)=1\).

The quadratic coefficient is exactly \(d_\star e_3e_3^\mathsf T\) in \(\Gamma_0\), with \(d_\star=s_0^2q^\mathsf TQq=-s_0^2/n\). Keep \(V,\mathscr H,U,\Theta\) fixed and use the changed coefficient \(\Gamma_0^\circ=\Gamma_0-d_\star e_3e_3^\mathsf T\) on its own normalized active range. On the physical space \(\Lambda^\circ=\Lambda-d_\star qq^\mathsf T\). With \(R^\circ=(\Lambda^\circ-i\rho I_n)^{-1}\), the isometries on both sides give
\[
\|\mathcal K^\circ-\mathcal K\|=\rho\|R^\circ-R\|,\qquad
R^\circ-R=\frac{d_\star Rq q^\mathsf T R}{1-d_\star q^\mathsf T Rq}.
\]
The denominator is bounded away from zero for large \(T\) since \(|d_\star q^\mathsf T Rq|\le4/(n\rho)=o(1)\). For \(y=RP y_0\), \(\|y\|\le\rho^{-1}\|y_0\|\) and \(\|N^2y\|\le\|y_0\|\). The interpolation bound gives \(\|NRP\|\ll\rho^{-1/2}\). Apply the loss identity to \(y\), use \(q\perp j\) and \(R^\mathsf T=R\), and obtain \(\|Rq\|=\|q^\mathsf TR\|\ll\epsilon^{-1}\rho^{-3/4}\). Hence
\[
\|\mathcal K^\circ-\mathcal K\|\ll\frac{s_0^2}{n\epsilon^2\sqrt{\rho}},\qquad
m\mu\big|\operatorname{Im}(x_L^\mathsf TF(\mathcal K^\circ-\mathcal K)Fz_L)\big|
 \ll\frac{m\mu s_0^2}{n\epsilon^2\sqrt{\rho}} .
\]
With \(n\asymp T^3\), the rates are \(O(T^{-1}G^3)\) and \(O(T^{-3/4}G^4)\), using \(\mu=O(1)\) and \(\mu=O(G)\), respectively. This compares the inverses between the two original projections without a gap hypothesis. One can instead compare full inverses first and price a tail formed on the new active range separately. A direct comparison of the two hard projectors would require its own estimate.

## Compression and the remaining signed test

Let \(D_1=L_0Q=I_n-DQ\). The sign blocks give \(D_1D_1^\mathsf T=2I_n-DQ-QD=|\Lambda_0|\), so \(\rho\|R_0D_1\|^2\le1/2\). On the three-dimensional coefficient subspace \(\operatorname{ran}B_1\),
\[
(B_1t)^\mathsf T\mathscr H(B_1t)
 =\rho\|R_0D_1V_3t\|^2\le\|V_3t\|^2/2\le\|B_1t\|^2 .
\]
Here \(\|V_3\|^2\le2\) by \(j\perp y,q\) and \(\|y\|,\|q\|\le1\), and the displayed columns give \(\|B_1t\|\ge\|t\|\). Min–max puts the third-largest Gram eigenvalue at most one, including when the Gram matrix is singular.

On the active correction support the projected test vectors are \(x_E=J_\Gamma x_L\) and \(z_E=J_\Gamma z_L\) in \(E=\operatorname{ran}(J_\Gamma D_g)\). Even for noncommuting Gram and correction projections, \(D'=S_\Gamma\ominus E=S_\Gamma\cap(\operatorname{ran}D_g)^\perp\) inside \(S_H\), by adjointness of the two projections. Thus \(\dim D'\le2\) at the prescribed cuts. The actual inverse compressed to \(E\), and the inverse of the real compression, are
\[
[(B+iI)^{-1}]_{EE}=(A_E-W_c A_D^{-1}W_c^\mathsf T)^{-1},
\qquad A_E^{-1},
\]
where \(A_E=B_{EE}+iI_E\), \(A_D=B_{D'D'}+iI_{D'}\) and \(W_c=B_{ED'}\). At \(E=0\) the score vanishes and at \(D'=0\) the two inverses agree on \(E\). Their difference when the blocks are present is
\[
\mathcal S=A_E^{-1}W_c(A_D-W_c^\mathsf T A_E^{-1}W_c)^{-1}
 W_c^\mathsf T A_E^{-1}.
\]
The intermediate inverse contracts since \(\operatorname{Im}A_E^{-1}\preceq0\). The resulting magnitude bound on the tested difference is \(m\mu\|W_c^\mathsf T A_E^{-1}x_E\|\,\|W_c^\mathsf T A_E^{-1}z_E\|\). The dimension supplies no subcritical bound on this product. With a spectral cutoff, the genuine score uses \(F\) built from the full active \(B\); the shortcut uses the corresponding cutoff of \(B_{EE}\). Compressing \(\Gamma,\Theta\) on the Gram range before forming the inverse is a separate operation, correctly expressed by the product \(\Gamma_g[I+(\Theta_g+iI)\Gamma_g]^{-1}\) there.

The audited remaining comparison, with \(M'_0\) included for clarity, is
\[
\left[
 \mathcal A_c+m\mu(1-c_M)\alpha+M'_0
 -m\mu\,\operatorname{Im}(x_L^\mathsf TF\mathcal K^\circ Fz_L)
 +Y_s-Z-E_v
\right]_+=o(T^{1/4}).
\]
Its equivalence to the first-tail estimate on the respective branch follows from the explicit errors and the 1-Lipschitz positive part. The genuine \(\Lambda\) stays at both annulus endpoints and in the activity receiver. The two linear marked couplings and the centering interactions remain in the tested inverse.

**Rank 1, held without dispatch.** On the critical honest-empty-visit prime subclass at fixed \(\eta\) with a matching activity payment, use the full inverse between the true exterior weights. Test \(-m\mu\,\operatorname{Im}(x_E^\mathsf T\mathcal S z_E)\) against the actual slack \(Z+E_v-\mathcal A_c-m\mu(1-c_M)\alpha-M'_0+m\mu\,\operatorname{Im}(x_E^\mathsf T A_E^{-1}z_E)\), subtracting any unpaid matching \(Y_s\) from that slack. A uniform upper bound up to \(o(T^{1/4})\) settles the qualifying first-tail subclass. A positive normalized limsup of the full joint excess there would violate it. The previous \(O(T^{1/4}/G)\) tail bound allows the full inverse for this test. No argument here supplies an asymptotic sign for the Schur term in isolation.

## Inheritance, draft comparison, and receipts

- The [R265 acceptance](round-265-acceptance.json), [independent audit](gpt-independent-audit-265.md), and [checkpoint](../coordination/checkpoints/round-265.md) supply the true smooth annulus, activity and remainders, actual signed debit, binary baseline, exact Woodbury correction, rank-five range inclusion and normalized inverse-tail price. R264 supplies the sharp analogue and the inherited model eigenline.
- The [unreviewed R265 five-column precursor](../coordination/drafts/round-265-five-terminal-boundary-columns.md) already contains the same fixed physical columns and perturbation, the unnormalized resolvent valid for singular coefficients, the recentering constant and exterior block estimates, and the prime rank-one deletion at the original physical mean. Its directly tested physical-mean bound uses one \(h\) row and one \(q\) row, hence a single \(\epsilon^{-1}\). Substituting the same mean and mark bounds gives \(O(T^{-1}G^2)\) and \(O(T^{-3/4}G^3)\) for that unprojected scalar. R266 uses two \(q\) rows to bound the **operator**, hence \(\epsilon^{-2}\), and can place the bound between the Gram and real-inverse projections. The precursor's constrained-centered comparison, moment and atom-mass sufficient conditions, and residual scalar ratio concern other comparisons. Those conditional estimates supply no payment for the retained score in this audit.
- The [unreviewed R266 coordinator draft](../coordination/drafts/round-266-gram-resonant-weights.md) already gives the singular-Gram normalized identity, the exact exterior restriction at its two energy scales with the recentered constant, and the warning about mixing. R266 independently verifies and carries that argument into the ledger. Relative to both drafts together, its additions are the quantitative fixed-cut deletion in operator norm, the bound of two on the possible discarded active dimension, the precise support-aware Schur comparison, and the two prime interval witnesses for the specified compression conventions. These are mathematical dependencies in the bound package, with no claim of priority beyond it.

The [before snapshot](../coordination/shared-obligations/round-266-before.json) records the sole planned call \(\texttt{gram-resonant-weights}\), its mathematical continuation of \(\texttt{cand:delayed-window-negative-tail}\), and its reliance on both unreviewed drafts. The per-call shared-ID list and \(\texttt{known_shared}\) are empty and the dependency assessment lists no other active route. This records a single-lane continuation with known intra-package inheritance. Timing or overlap of unassessed alternatives remains unknown. The archived hold is an earlier proposal state, and the bound continuation record and exported mission specify the assignment. The export alone is no launch receipt.

The [inflight manifest](../coordination/round-266-inflight.json), hash-bound CLI events, and matching first rollout turn events give the following UTC chronology on 2026-11-29. Requests and observed CLI starts use manifest timestamps. Task starts and completions are from the matching rollout events.

| Receipt | UTC |
|---|---:|
| Accepted R265 checkpoint timestamp | 12:08:57.254128 |
| Before snapshot captured | 12:14:04.289605 |
| Study request | 12:14:42.884370 |
| Study CLI thread start observed | 12:14:43.046595 |
| Study task started | 12:14:44.413 |
| Study task completed | 12:22:34.658 |
| Blind audit request | 12:22:51.121297 |
| Blind audit CLI thread start observed | 12:22:51.233719 |
| Blind task started | 12:22:52.701 |
| Blind task completed | 12:23:59.140 |

The study thread is \(\texttt{01a2273a-9f14-7da1-aff0-460ea385de53}\); the blind audit thread is \(\texttt{01a22742-123d-77a1-bcc3-469fc07e48fc}\). The manifest records study exit code zero, the CLI records completion and the delivery names all three matching output digests. The frozen first blind turn has zero tool calls in both records and its answer matches the frozen prefix up to outer whitespace. The detailed follow-up is a later turn. The chronology proves recorded ordering for this batch; the mathematical reports alone cannot establish actual launch timing or precedence.

## Finite and model discrimination

On the two R266 inputs use \(g_*=2\), exact \(\eta=119/1000\) and the critical cuts. The independent 640-bit check reconstructs both zero-start orbits, isolates every support and terminal-sign decision with balls, computes the true central sum and both activity streams, then evaluates the compression on an explicit four-dimensional orthogonal basis. Both \(T=3,5\) have all binomial indices in the central window. It cross-checks the real-filter mean against the recentered normalized inverse, the exterior resolvent against the explicit Schur block and the modified score against direct rank-one modification of the true pencil. The common sum outside the replacement mean is computed independently as \(\mathcal A_c+Y_s-Z-E_v+e_{\rm out}+e_{\rm time}+e_{\rm in}\). All scores below are signed excesses before the positive part.

| \(p\) | Strictly negative receiver through \(I\) | True \(H\) | Exterior, full | Exterior, cut | Compress \(B\), full | Compress \(B\), cut | Coefficient first, full |
|---:|---|---:|---:|---:|---:|---:|---:|
| 53 | \(\{3,23\}\) | \(+0.28643571\) | \(+0.51668431\) | \(+0.51832900\) | \(-1.17373808\) | \(-1.17209162\) | \(+2.71939199\) |
| 181 | \(\{26,64\}\) | \(+0.00200637\) | \(+0.09368605\) | \(+0.09449418\) | \(-1.13686389\) | \(-1.13605519\) | \(+2.37886501\) |

The independent ledger recheck gives the following multiplied terms, rounded for display. The central-time remainder is exactly zero in both rows.

| \(p\) | \(\mathcal A_c\) | \(Y_{s,0}\) | \(Y_{s,\rm bulk}\) | Threshold | Warm sum | Signed prefix | \(Z\) | \(E_v\) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 53 | \(-0.00235723\) | \(-0.00174995\) | \(+0.01732485\) | \(+0.36305128\) | \(+0.30607460\) | \(-0.20091552\) | \(+0.46821036\) | \(-0.91838493\) |
| 181 | \(+0.05308630\) | \(-0.00027899\) | \(+0.01817223\) | \(+0.31931051\) | \(+0.13711298\) | \(-0.08603703\) | \(+0.37038646\) | \(-0.35141070\) |

The outer and inner remainders are \(-0.17932421\) and \(+0.01641572\) at \(53\), and \(-0.04652286\) and \(+0.00280337\) at \(181\). In particular the complementary marked and bulk activities have opposite signs in both rows. Neither stream is dropped.

Each row has full Gram and correction supports, drops exactly one Gram direction, and keeps two full-\(B\) eigenvalues. The same constant, baseline, annulus, activity, errors, whole \(Z\) and signed \(E_v\) appear in each comparison. At \(53\) the constant \(+2.46187927\), baseline \(-0.00521127\), exterior full-inverse score \(-2.24046743\) and compressed score \(-3.93088982\) show where the \(-1.69042239\) change occurs. At \(181\) the corresponding change is \(-1.23054994\). With both original cuts held fixed, the quadratic deletion changes the signed score by \(-9.85928\cdot10^{-6}\) and \(-4.97989\cdot10^{-6}\). The outward signs exclude the specified compression as a decision-preserving algebraic substitution on these prime inputs. The examples and small observed quadratic differences do not establish asymptotic compression failure, activity payment, a higher-energy example, or a prime-uniform deletion rate. The deletion rate comes from the operator proof.

R265 instead replaces the entire correction inverse by **one Taylor insertion**. The independent derivative of the real filter gives substituted excesses \(+0.61387742\) and \(-0.51346399\) on the same \(53,181\) inputs. The first changes the sign of the mean alone and the second reverses the full excess. Inherited R264 outward tests at \(97,389\), exact \(\eta=1/200\), give opposite signs for the sharp true inner mean and show that the whole and complementary activity can have opposite signs. These are different finite tests.

For the **inherited corrected five-cell Walsh sequence**, the whole-sequence argument depends on the accepted model trajectory at \(q=2^k,\ n=2q^2,\ 0<\eta<\gamma_{\rm W}=\sqrt2-1\), including transported floors, the eventual \(A'\) receiver, critical energy, empty visits, norm-paid activity, negligible signed speed error, and the normalized limits \(Z/T^{1/4}\to c_\eta\) and \(-m\langle\delta_b,w\rangle/T^{1/4}\to c_{\gamma_{\rm W}}\), where \(c_y=4\,2^{-1/4}y\). In the centered four cells, the \(N\)-block complementary to the receiver has an invertible limit. The \(I+K\) and \(I+S\) forms at the normalized centered receiver are \(O(q^{-1})\), their applied norms \(O(q^{-1/2})\). Thus the scalar Schur bound gives \(|\det N|=O(q^{-1})\) and the unique small genuine eigenvalue is \(O(q^{-2})\) by \(|\det\Lambda|=|\det N|^2\) there. A subsequence of size \(o(T^{-3})\) would contradict the nonzero normalized outgoing limit by the complete tiny-outgoing estimate. The small line therefore has size \(\asymp T^{-3}\) and its smooth weight tends to one at the critical radius. The outer annulus is subcritical in the model.

On the binary five cells the two-block geometry of \(Q=I-2RR^\mathsf T\) gives opposite small eigenvalues \(\mp a_q\) with \(a_q\asymp q^{-1}\). The determinant of the two negative columns restricted to the positive sign block is \(-(1-1/\sqrt2)/(2\sqrt q)+O(q^{-3/2})\), and the larger singular value tends to \(\sqrt3/2\). The smooth divided difference is
\[
k_\rho[\lambda,\nu]=-\frac{\rho^2(\lambda+\nu)}
 {(\lambda^2+\rho^2)(\nu^2+\rho^2)} .
\]
It vanishes exactly between opposite small lines. The negative eigenvalue's diagonal has zero input since \(v\) is in the negative coordinate block, which has nonnegative pencil. On the positive small line \(t\) in that block, \(\|(Q+I)t\|^2=a_q\), \(|j^\mathsf Tt|\le\sqrt{a_q}/2\), and \(\|(K-S)t\|=O(\sqrt{a_q})\), giving \(t^\mathsf T\Delta t=O(a_q)\). The remaining derivative blocks cost \(O((\rho/a_q)^2)\) or \(O(\rho^2)\) by the separated large lines. Thus \(|M_1|/T^{1/4}=O(q^{-1/6}G^{-4})\). With the true mean tending after normalization to \(c_{\gamma_{\rm W}}\), the normalized excess limits are \(c_{\gamma_{\rm W}}-c_\eta>0\) and \(-c_\eta<0\). The replay includes the inherited binary64 diagnostics at \(q=256,4096,65536\). The analytic result is conditional on the accepted trajectory estimates and concerns a reflection model and one insertion. It supplies no R266 compression result on a model sequence, no prime or square-Paley sequence, no higher-energy obstruction, no every-order statement and no obstruction at the coarser outer radius.

## Replays

Run from the isolate root. The two frozen numerical commands use Python 3.12.11, python-flint 0.9.0, NumPy 2.3.5 and SciPy 1.16.3. They reproduced the frozen stdout byte for byte at 384 and 512 bits, respectively. The R264 frozen scripts and frozen output files are absent from this isolate. The bound audit's stand-alone sharp finite definitions can still be run on the two named inputs. The following command runs the four fenced Python blocks without creating replay files.

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
/Users/lyuyuwei/Paley/.venv/bin/python -B - <<'PY'
from pathlib import Path
import re
p = Path("audit-266.md")
blocks = re.findall(r"^~~~python\n(.*?)^~~~$", p.read_text(encoding="utf-8"), re.M | re.S)
assert len(blocks) == 4
for n, block in enumerate(blocks, 1):
    exec(compile(block, f"{p}:block-{n}", "exec"), {"__name__": "__main__"})
PY
shasum -a 256 audit-266.md
~~~

The frozen numerical commands also run directly.

~~~sh
set -eu
set -o pipefail
PY=/Users/lyuyuwei/Paley/.venv/bin/python
"$PY" -B research/paley-265-smooth-mean-rank-correction-check.py | cmp - research/paley-265-smooth-mean-rank-correction-prime.jsonl
"$PY" -B research/paley-266-gram-resonant-weights-check.py | cmp - research/paley-266-gram-resonant-weights-prime.jsonl
shasum -a 256 research/gpt-gram-resonant-weights-266.md research/paley-266-gram-resonant-weights-check.py research/paley-266-gram-resonant-weights-prime.jsonl
~~~

### Package, launch receipts and frozen replays

The block verifies all 13 mission input references including the coordinator, all local manifest bindings and the two external CLI log hashes. It inspects only the specified rollout files for receipt metadata and first task boundaries. The elapsed task receipts do not depend on filesystem modification times.

~~~python
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import subprocess
import sys

import flint
import numpy
import scipy

python = "/Users/lyuyuwei/Paley/.venv/bin/python"
assert sys.executable == python and sys.version_info[:3] == (3, 12, 11)
assert (flint.__version__, numpy.__version__, scipy.__version__) == ("0.9.0", "2.3.5", "1.16.3")

def bind(ref):
    path = Path(ref["path"])
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == ref["sha256"], path
    return raw

def local_refs(obj):
    if isinstance(obj, dict):
        if {"path", "sha256"} <= obj.keys():
            if not Path(obj["path"]).is_absolute():
                yield obj
        else:
            for child in obj.values():
                yield from local_refs(child)
    elif isinstance(obj, list):
        for child in obj:
            yield from local_refs(child)

manifest = json.loads(bind(dict(path="coordination/round-266-inflight.json",
    sha256="e1444da169c1a4704ede078eec45cc3300dd46a04c5da9d7dd7a7083d05e28f5")))
for ref in local_refs(manifest):
    bind(ref)
study, = manifest["lanes"]
review = manifest["independent_review"]
blind = review["blind_stage"]
mission = bind(study["mission"]).decode("utf-8")
brief = bind(study["brief"]).decode("utf-8")
refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission + "\n" + brief, re.M)
ref = re.search(r"^Coordinator record: (.+)\nRecord SHA-256: ([0-9a-f]{64})$", mission, re.M)
assert ref.groups() == (manifest["coordinator"]["path"], manifest["coordinator"]["sha256"])
refs.append(ref.groups())
assert len(refs) == len(dict(refs)) == 13
for path, digest in refs:
    bind(dict(path=path, sha256=digest))
accepted = json.loads(bind(manifest["accepted_checkpoint"]))
bind(dict(path=accepted["previous"], sha256=accepted["previous_sha256"]))
before = json.loads(bind(manifest["shared_obligations_before"]))
dep = json.loads(bind(manifest["pre_dispatch_dependency_assessment"]))
assert json.loads(bind(manifest["preserved_hold"]))["decision"] == "hold"
assert json.loads(bind(manifest["coordinator"]))["decision"] == "continue"
assert before["coordinator_sha256"] == manifest["coordinator"]["sha256"]
assert before["call_ids"] == [study["call_id"]]
assert before["comparison_status"] == "assessed" and before["comparison"] == dep["comparison"]
assert before["known_shared"] == dep["known_shared"] == []
assert before["candidate_ids_by_call"][study["call_id"]] == [] and dep["active_routes"] == {}

def read_turn(stage, thread, event_ref, require_zero):
    assert stage["events_local"] == event_ref["path"]
    cli = [json.loads(line) for line in bind(event_ref).splitlines()]
    assert [e["thread_id"] for e in cli if e["type"] == "thread.started"] == [thread]
    assert sum(e["type"] == "turn.completed" for e in cli) == 1
    answers = [e["item"]["text"] for e in cli if e["type"] == "item.completed"
               and e["item"]["type"] == "agent_message"]
    if require_zero:
        assert all(e.get("item", {}).get("type") in (None, "reasoning", "agent_message", "error")
                   for e in cli)
    start = None
    with Path(stage["rollout_local"]).open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            kind, payload = row["type"], row.get("payload", {})
            action = payload.get("type", "")
            if kind == "session_meta":
                assert payload["id"] == thread
            if (kind, action) == ("event_msg", "task_started"):
                assert start is None
                start, turn = row["timestamp"], payload["turn_id"]
            if start and require_zero and kind == "response_item":
                assert "call" not in action
            if start and (kind, action) == ("event_msg", "task_complete"):
                assert payload["turn_id"] == turn
                return start, row["timestamp"], answers[-1]
    raise AssertionError("first task completion missing")

study_start, study_done, delivery = read_turn(study, study["execution"], study["final_events"], False)
blind_start, blind_done, answer = read_turn(blind, review["codex_thread_id"], blind["events"], True)
assert study["execution"] == study["codex_thread_id"] and study["exit_code"] == 0
assert (study_start, study_done) == (study["actual_started_utc"], study["actual_completed_utc"])
assert (blind_start, blind_done) == (blind["started_utc"], blind["completed_utc"])
assert study["pid"] == 39996 and blind["pid"] == 41006
assert all(ref["sha256"] in delivery for ref in [study["report"], *study["output_artifacts"]])
prefix = blind["frozen_prefix"]
frozen = bind(dict(path="blind-assessment.md", sha256=prefix["sha256"]))
assert answer.strip() == frozen.decode("utf-8").strip()

def epoch(stage, key):
    return datetime.fromtimestamp(stage[key], timezone.utc)

chronology = [
    datetime.fromisoformat(accepted["accepted_at_utc"]),
    datetime.fromisoformat(before["captured_at_utc"]),
    epoch(study, "requested_utc_epoch"),
    epoch(study, "thread_started_observed_utc_epoch"),
    datetime.fromisoformat(study_start),
    datetime.fromisoformat(study_done),
    epoch(blind, "requested_utc_epoch"),
    epoch(blind, "thread_started_observed_utc_epoch"),
    datetime.fromisoformat(blind_start),
    datetime.fromisoformat(blind_done),
]
assert all(a < b for a, b in zip(chronology[:-1], chronology[1:], strict=True))
print("Inputs, CLI digests and first-turn receipts verified")
for moment in chronology:
    print(moment.isoformat(timespec="microseconds"))

env = dict(os.environ, OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
for stem in ("paley-265-smooth-mean-rank-correction", "paley-266-gram-resonant-weights"):
    folder = Path("research")
    raw = subprocess.check_output([python, "-B", str(folder / (stem + "-check.py"))], env=env)
    assert raw == (folder / (stem + "-prime.jsonl")).read_bytes()
    print(stem, "byte-for-byte match")
~~~

### Independent outward computation for the two compression witnesses

The calculation uses 640-bit Arb/Acb, integer square membership and the complex inverse DFT. Real squared-pencil solves evaluate the smooth ledger and its one-insertion derivative. For each real symmetric small matrix, the Rump eigenvalue balls must be disjoint and all spectral cutoff inequalities strict. Its spectral projectors then follow by polynomial interpolation. A Householder change of basis builds the actual four-dimensional compressed matrix, and an independent block solve computes the Schur correction. Identity residuals must contain zero and have absolute upper bound below \(10^{-42}\). Every exported rechecked score and eigenvalue has radius below \(10^{-42}\) and overlaps the corresponding frozen enclosure. The signed reversals use strict interval inequalities. This checks just the prescribed two prime inputs and both original cuts, with every activity term included.

~~~python
from math import comb, isqrt
from pathlib import Path
import json

from flint import acb, acb_mat, arb, arb_mat, ctx

ctx.prec = 640
tol = arb("1e-42")

def column(values):
    return arb_mat([[v] for v in values])

def diag(values):
    return arb_mat([[v if i == k else 0 for k in range(len(values))]
                    for i, v in enumerate(values)])

def columns(*vectors):
    return arb_mat([[v[i, 0] for v in vectors] for i in range(vectors[0].nrows())])

def dot(left, right):
    return (left.transpose()*right)[0, 0]

def exact_zero(residual):
    values = residual.entries() if isinstance(residual, (arb_mat, acb_mat)) else [residual]
    assert all(v.contains(0) and abs(v) < tol for v in values), residual

def sign(value):
    if value > 0:
        return 1
    assert value < 0 or value.is_zero(), value
    return -1

def spectral(mat):
    values = sorted((z.real for z in acb_mat(mat).eig(algorithm="rump")), key=float)
    n = len(values)
    assert all(a < b for a, b in zip(values[:-1], values[1:], strict=True))
    identity = diag([1]*n)
    projectors = []
    for i, value in enumerate(values):
        poly = identity
        for k, other in enumerate(values):
            if k != i:
                poly = poly*(mat-other*identity)/(value-other)
        projectors.append(poly)
    exact_zero(sum(projectors, arb_mat(n, n))-identity)
    return values, projectors

def restricted_projector(values, projectors, radius):
    assert all(abs(value) < radius or abs(value) > radius for value in values)
    n = len(values)
    return sum((p for v, p in zip(values, projectors, strict=True) if abs(v) < radius),
               arb_mat(n, n))

def saved(stem):
    path = Path("research", stem+"-prime.jsonl")
    return {row["p"]: row for row in map(json.loads, path.read_text(encoding="utf-8").splitlines())}

def overlap(computed, frozen):
    assert computed.rad() < tol and computed.overlaps(arb(frozen)), (computed, frozen)

def audited_prime(p, prior, current):
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p)+1))
    n = (p-1)//2
    assert len({pow(2, k, p) for k in range(p-1)}) == p-1
    squares = {k*k % p for k in range(1, p)}
    symbol = [0]+[1 if (1-pow(2, 2*k, p)) % p in squares else -1 for k in range(1, n)]
    assert symbol[1:] == symbol[:0:-1] and sum(symbol) == -1
    kernel = acb.dft([acb(v) for v in symbol], inverse=True)
    for value in kernel:
        exact_zero(value.imag)
    K = arb_mat([[kernel[(i-k) % n].real for k in range(n)] for i in range(n)])
    identity = diag([1]*n)
    e = column([1]+[0]*(n-1))
    j = column([1/arb(n).sqrt()]*n)
    P, Q = identity-j*j.transpose(), K+j*j.transpose()
    exact_zero(K-K.transpose())
    exact_zero(K*K-P)
    exact_zero(K*j)

    T = next(t for t in range(1, n+1) if t**3 >= n)
    a, s, b = isqrt(T), 3*T, 4*T
    l, m, d = a+1, b-a-1, b-a
    theta = arb(119)*d/(1000*arb(n).sqrt())
    zero = column([0]*n)

    def orbit(width):
        state, activations = [zero], []
        for _ in range(b+1):
            phi = column((u*u+floor).sqrt() if floor else abs(u)
                         for u, floor in zip(state[-1].entries(), width, strict=True))
            activations.append(phi)
            state.append((state[-1]+K*phi)/2)
        for u in state:
            exact_zero(dot(j, u))
            exact_zero(u-column([u[(-i) % n, 0] for i in range(n)]))
        return state, activations

    x, phi = orbit([4]+[0]*(n-1))
    z, warm_phi = orbit([4]+[arb(4)/(n*T)]*(n-1))
    occ = sum(((z[t]+warm_phi[t])/2 for t in range(l, b)), zero)
    raw = -x[b]-column(map(abs, x[a].entries()))-occ-column([theta]*n)
    g = column([0]+[r if sign(r) > 0 else 0 for r in raw.entries()[1:]])
    H = dot(g, g).sqrt()
    assert H > 0
    v = g/H
    support = [i for i, value in enumerate(g.entries()) if value > 0]
    assert support == current["support"] == prior["support"]
    assert all(x[t][i, 0] < 0 for t in range(l, b+1) for i in support)
    assert current["T"] == T == prior["T"] and current["generator"] == prior["generator"] == 2
    w = P*v
    velocity = [x[t+1]-x[t] for t in range(b+1)]
    D_pay, C_pay = theta*sum(v.entries()), dot(occ, v)
    prefix = dot(x[l]+column(map(abs, x[a].entries())), v)
    Z = D_pay+C_pay+prefix
    E_v = dot(x[b]-x[l]-m*velocity[b], v)
    exact_zero(E_v-sum(dot(velocity[t]-velocity[b], v) for t in range(l, b)))
    exact_zero(H+m*dot(velocity[b], w)+Z+E_v)

    f = phi[b]
    bulk = [sign(value) for value in x[b].entries()[1:]]
    slope = x[b][0, 0]/f[0, 0]
    assert bulk == bulk[::-1] and abs(slope) < 1
    D, M = diag([1]+bulk), diag([slope]+bulk)
    S = P*M*P
    C = K*S
    N, A = P-C, (P+C)/2
    true = K-2*S+S*K*S
    binary = Q-2*D+D*Q*D
    L0 = Q-D
    delta = true-binary
    h, mu = P*M*j, dot(j, f)/2
    exact_zero(true-K*N*N)
    exact_zero(true-(K-S)*Q*(K-S))
    exact_zero(binary-L0*Q*L0)
    exact_zero(velocity[b]-N.transpose()*K*f/2+mu*h)
    exact_zero(mu**2-1+dot(x[b], velocity[b])+dot(velocity[b], velocity[b]))
    q = P*e
    exact_zero(P-C.transpose()*C-h*h.transpose()-(1-slope**2)*q*q.transpose())

    residual = [(phi[t]-f-M*(x[t]-x[b]))/2 for t in range(s, b+1)]
    marked, bulk_activity = zero, zero
    for left, right in zip(residual[:-1], residual[1:], strict=True):
        change = right-left
        mark = change[0, 0]*e
        marked = A*marked+K*mark
        bulk_activity = A*bulk_activity+K*(change-mark)
    exact_zero(velocity[b]-A**T*velocity[s]-marked-bulk_activity)

    G = arb(T+2).log()
    tau, rho = G/arb(T).sqrt(), 1/(T*G)**2
    gamma, b_star = arb(T)**(arb(3)/2)*G**2, arb(T)**(arb(3)/4)*G
    def smooth(matrix, radius, rhs):
        return (matrix*matrix+radius**2*identity).solve(radius**2*rhs)

    low = smooth(true, rho, w)
    comp = w-low
    left, right = K*smooth(true, tau, K*velocity[s]), smooth(true, tau, comp)
    cutoff = (T*arb(T).log()).sqrt()
    central = zero
    step = left
    for i in range(T+1):
        assert abs(arb(i)-arb(T)/2) < cutoff
        central += (arb(comb(T, i))/2**T)*step
        step = C*step
    exact_zero(central-A**T*left)
    ann = -m*dot(central, right)
    Y0, Ybulk = -m*dot(marked, comp), -m*dot(bulk_activity, comp)
    activity = Y0+Ybulk
    e_out = -m*dot(A**T*velocity[s], comp)-ann
    e_in = -m*dot(K*f, N*low)/2
    other = ann+activity-Z-E_v+e_out+e_in
    exact = m*mu*dot(h, low)
    exact_zero(-m*dot(velocity[b], low)-exact-e_in)
    exact_zero(H-other-exact)

    c, c_M = dot(j, D*j), dot(j, M*j)
    y = P*D*j
    hp = h-(1-c_M)*j
    ell = 1-slope
    V3 = columns(j, y, q)
    V = columns(j, y, q, L0*Q*y, L0*Q*q)
    W = arb_mat([[c-1, 1, 0], [1, 0, 0], [0, 0, ell]])
    B0 = arb_mat([[1,0,0], [0,1,0], [0,0,1], [0,0,0], [0,0,0]])
    B1 = arb_mat([[1-c,0,0], [-1,0,0], [0,0,0], [0,1,0], [0,0,1]])
    exact_zero(V*B0-V3)
    exact_zero(V*B1-L0*Q*V3)
    cross = B0*W*B1.transpose()
    coefficient = cross+cross.transpose()+B0*W*(V3.transpose()*Q*V3)*W*B0.transpose()
    exact_zero(delta-V*coefficient*V.transpose())
    recover = (V.transpose()*V).solve(V.transpose())
    exact_zero(coefficient-recover*delta*recover.transpose())
    assert not coefficient.det().contains(0)

    cx, I5 = acb_mat(identity), diag([1]*5)
    shift0 = acb_mat(binary)-acb(0, rho)*cx
    shift = acb_mat(true)-acb(0, rho)*cx
    r0v = shift0.solve(acb_mat(V))
    small = acb_mat(V.transpose())*r0v
    gram, gram_pr = spectral(small.imag)
    assert all(g > 0 and (g < gamma or g > gamma) for g in gram)
    assert sum(g > gamma for g in gram) == 1
    kg = sum((pr for g, pr in zip(gram, gram_pr, strict=True) if g < gamma), arb_mat(5, 5))
    sqrt_g = sum((pr*g.sqrt() for g, pr in zip(gram, gram_pr, strict=True)), arb_mat(5, 5))
    isqrt_g = sqrt_g.inv()
    U = rho.sqrt()*r0v*acb_mat(isqrt_g)
    exact_zero(U.conjugate().transpose()*U-acb_mat(I5))
    B = isqrt_g*(coefficient.inv()+small.real)*isqrt_g
    eig, eig_pr = spectral(B)
    F = restricted_projector(eig, eig_pr, b_star)
    assert sum(abs(value) < b_star for value in eig) == 2
    ImI = acb(0, 1)*acb_mat(I5)
    full = (acb_mat(B)+ImI).inv()
    R0 = shift0.inv()
    R = shift.inv()
    exact_zero(rho*(R-R0)+U*full*U.transpose())

    # The highest Gram eigenspace is one-dimensional. Construct an orthogonal
    # basis of its complement with a Householder reflection.
    high = gram_pr[-1]
    pivot = max(range(5), key=lambda k: float(high[k, k]))
    assert high[pivot, pivot] > 0
    axis = column([int(k == pivot) for k in range(5)])
    unit_high = (high*axis)/high[pivot, pivot].sqrt()
    reflection = axis+unit_high
    householder = I5-2*reflection*reflection.transpose()/dot(reflection, reflection)
    keep = [k for k in range(5) if k != pivot]
    basis = arb_mat([[householder[i, k] for k in keep] for i in range(5)])
    exact_zero(basis*basis.transpose()-kg)
    exact_zero(basis.transpose()*basis-diag([1]*4))
    shortcut = basis.transpose()*B*basis
    A_E = acb_mat(shortcut)+acb(0, 1)*acb_mat(diag([1]*4))
    A_D = acb(dot(unit_high, B*unit_high), 1)
    coupling = acb_mat(basis.transpose()*B*unit_high)
    schur = (A_E-(coupling*coupling.transpose())/A_D).inv()
    cbasis, ckg, cf = acb_mat(basis), acb_mat(kg), acb_mat(F)
    exact_zero(cbasis.transpose()*full*cbasis-schur)
    inv_E = A_E.inv()
    expanded_E = inv_E+inv_E*coupling*coupling.transpose()*inv_E/(
        A_D-(coupling.transpose()*inv_E*coupling)[0, 0])
    exact_zero(schur-expanded_E)
    eig_short, proj_short = spectral(shortcut)
    cut_short = restricted_projector(eig_short, proj_short, b_star)

    Gam_g = acb_mat(basis.transpose()*sqrt_g*coefficient*sqrt_g*basis)
    Theta_g = acb_mat(basis.transpose()*isqrt_g*small.real*isqrt_g*basis)
    eye4 = acb_mat(diag([1]*4))
    first_coefficient = Gam_g*(eye4+(Theta_g+acb(0,1)*eye4)*Gam_g).inv()

    d_star = ell**2*dot(q,Q*q)
    exact_zero(d_star+ell**2/n)
    new_coeff = coefficient-diag([0,0,d_star,0,0])
    new_B = isqrt_g*(new_coeff.inv()+small.real)*isqrt_g
    new = (acb_mat(new_B)+ImI).inv()
    cq = acb_mat(q)
    new_R = (shift-d_star*cq*cq.transpose()).inv()
    exact_zero(rho*(new_R-R)+U*(new-full)*U.transpose())
    exact_zero(new_R-R-d_star*R*cq*cq.transpose()*R/(1-d_star*dot(cq,R*cq)))

    x_ext, z_ext = U.transpose()*acb_mat(hp), U.transpose()*acb_mat(v)
    def score(matrix):
        return -m*mu*dot(x_ext, matrix*z_ext).imag

    const = m*mu*(1-c_M)*dot(j, v)
    base_hp = m*mu*rho*dot(acb_mat(hp), R0*acb_mat(v)).imag
    full_score = score(full)
    exact_zero(const+base_hp+full_score-exact)
    scores = {
        "exterior": score(ckg*full*ckg),
        "exterior_with_inverse_cut": score(ckg*cf*full*cf*ckg),
        "compressed": score(cbasis*inv_E*cbasis.transpose()),
        "compressed_with_inverse_cut": score(cbasis*inv_E*acb_mat(cut_short)*cbasis.transpose()),
        "coefficient_first": score(cbasis*first_coefficient*cbasis.transpose()),
    }
    excesses = {key+"_excess": other+const+base_hp+value for key, value in scores.items()}
    for key, value in scores.items():
        exact_zero(excesses[key+"_excess"]-(H+value-full_score))
    for key in ("exterior", "exterior_with_inverse_cut"):
        assert excesses[key+"_excess"] > 0
    for key in ("compressed", "compressed_with_inverse_cut"):
        assert excesses[key+"_excess"] < 0
    quad = score(ckg*cf*(new-full)*cf*ckg)
    data = dict(scores, **excesses, H=H, constant=const, baseline_hp=base_hp,
                gram_cut=gamma, inverse_cut=b_star, exact_mean=exact, full=full_score,
                compression_change=scores["compressed"]-scores["exterior"],
                fixed_cuts_quadratic_change=quad)
    assert set(data) == set(current["intervals"])
    for name, value in data.items():
        overlap(value, current["intervals"][name])
    for actual, stored in zip(gram, current["gram"], strict=True):
        overlap(actual, stored)
    for actual, stored in zip(eig, current["B"], strict=True):
        overlap(actual, stored)

    # Differentiate the real squared-pencil filter at the binary matrix.
    den = binary*binary+rho**2*identity
    base = m*mu*dot(h, smooth(binary, rho, v))
    derivative = -rho**2*den.solve((binary*delta+delta*binary)*den.solve(v))
    insertion = m*mu*dot(h, derivative)
    linear = base+insertion
    r0_delta = -m*mu*rho*dot(acb_mat(h),R0*acb_mat(delta)*R0*acb_mat(v)).imag
    exact_zero(r0_delta-insertion)
    substituted = other+linear
    assert (linear > 0 and exact < 0 and substituted > 0) if p == 53 else substituted < 0 < H
    ledger = dict(H=H, D=D_pay, C_v=C_pay, prefix=prefix, Z=Z, E_v=E_v,
                  energy=dot(x[b], x[b]), smooth_annulus=ann, outer_error=e_out, inner_error=e_in,
                  smooth_complementary_activity=activity, exact_mean=exact, woodbury_mean=const+base_hp+full_score,
                  baseline=base, insertion=insertion, first_order_mean=linear, substituted_excess=substituted)
    assert set(ledger) == set(prior["intervals"])
    for name, value in ledger.items():
        overlap(value, prior["intervals"][name])
    for name in sorted(excesses):
        print(p, name, excesses[name].str(13))
    print(p, "H", H.str(13), "marked activity", Y0.str(9), "bulk activity", Ybulk.str(9),
          "Z", Z.str(9), "E_v", E_v.str(9), "quadratic change", quad.str(13))

previous = saved("paley-265-smooth-mean-rank-correction")
current = saved("paley-266-gram-resonant-weights")
assert set(previous) == set(current) == {53, 181}
for prime in (53, 181):
    audited_prime(prime, previous[prime], current[prime])
~~~

### Singular-support diagnostic and inherited finite/model rechecks

The singular diagnostic uses a three-dimensional physical space and five coefficient columns with a rank-three Gram and rank-two correction. Its active Gram and correction projections do not commute. It checks the product formula, zero extension, Schur expression and nonzero difference from compression before inversion in binary64, with \(2\cdot10^{-12}\) absolute tolerance and zero relative tolerance. It is an algebraic diagnostic. The independent R265 bound block replays its 512-bit Arb prime checks at \(10^{-40}\) and its Walsh diagnostics at \(q=256,4096,65536\) with \(3\cdot10^{-9}\) absolute and zero relative tolerance for score identities and the block's separate spectral bands. The bound R264 definitions recheck the two strict sharp signs with 384-bit Arb and projector error below \(10^{-8}\). The displayed sharp values are checked to \(2\cdot10^{-6}\) absolute because the frozen sharp tables are unavailable here and the audit prose rounds to six places.

~~~python
from pathlib import Path
import re

import numpy as np

def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=0)

def singular_diagnostic():
    l0 = np.diag([0., 2., 4.])
    identity = np.eye(3)
    V = identity[:, [0, 1, 2, 0, 2]]
    R0 = np.linalg.inv(l0-1j*identity)
    H = (V.T@R0@V).imag
    # A support basis for the rank-three Gram in five coefficient dimensions.
    S_H = np.array([[1,0,0],[0,2**.5,0],[0,0,1],[1,0,0],[0,0,1]])/2**.5
    close(S_H.T@S_H, identity)
    h = np.diag(S_H.T@H@S_H)
    close(h, [2., 1/5, 2/17])
    assert np.linalg.matrix_rank(H, 1e-12) == 3
    root = np.diag(np.sqrt(h))
    inverse_root = np.diag(1/np.sqrt(h))
    U = R0@V@S_H@inverse_root
    theta = inverse_root@S_H.T@(V.T@R0@V).real@S_H@inverse_root
    close(theta, l0)
    a, b = np.array([1.,0.,1.]), np.array([0.,1.,1.])
    Gamma = np.outer(a,a)+2*np.outer(b,b)
    gamma0 = S_H@inverse_root@Gamma@inverse_root@S_H.T
    R = np.linalg.inv(l0+V@gamma0@V.T-1j*identity)
    Dg = np.diag((h<=.15).astype(float))
    X = np.linalg.qr(np.column_stack((a,b)))[0]
    J = X@X.T
    assert np.linalg.matrix_rank(Gamma, 1e-12) == 2
    assert np.linalg.norm(Dg@J-J@Dg) > .1
    B = np.linalg.inv(X.T@Gamma@X)+X.T@theta@X
    active = np.linalg.inv(B+1j*np.eye(2))
    exact = X@active@X.T
    close(exact, Gamma@np.linalg.inv(identity+(theta+1j*identity)@Gamma))
    close(R-R0, -U@exact@U.T)
    close(U.conj().T@U, identity)

    e = X.T@identity[:,2]
    e /= np.linalg.norm(e)
    d = np.array([-e[1], e[0]])
    assert np.linalg.norm(Dg@X@d) < 2e-12
    ae = e@B@e+1j
    ad = d@B@d+1j
    coupling = e@B@d
    genuine = e@active@e
    close(genuine, 1/(ae-coupling**2/ad))
    assert abs(genuine-1/ae) > 1e-3
    print("Singular noncommuting-support diagnostic passed", genuine, 1/ae)

singular_diagnostic()

def blocks(path):
    return re.findall(r"^~~~python\n(.*?)^~~~$", Path(path).read_text(encoding="utf-8"), re.M | re.S)

path265 = "research/gpt-independent-audit-265.md"
prime_and_model = blocks(path265)[1]
assert "def model(q):" in prime_and_model and "def prime_check(row):" in prime_and_model
exec(compile(prime_and_model, path265+":prime-and-model", "exec"), {"__name__": "__main__"})

path264 = "research/gpt-independent-audit-264.md"
sharp_defs = blocks(path264)[1].split('\nrows = Path(', 1)[0]
assert "def prime(p):" in sharp_defs
sharp = {"__name__": "__main__"}
exec(compile(sharp_defs, path264+":sharp-finite-definitions", "exec"), sharp)
for p, mean, outgoing, activity in ((97, ".074302", ".068316", ".025913315"),
                                     (389, "-.025086", "-.025064", ".019319108")):
    T, support, result, comp, error = sharp["prime"](p)
    arb = sharp["arb"]
    assert T == {97:4,389:6}[p] and support
    assert error < arb("1e-8")
    for actual, displayed in [(result["mean_inner"], mean), (result["true_inner"], outgoing),
                              (comp, activity)]:
        assert abs(actual-arb(displayed)) < arb("2e-6")
    print("Inherited R264 outward", p, result["mean_inner"].str(9), comp.str(9))
~~~

### UTF-8 and math delimiters

The final check decodes strictly, checks fenced block boundaries, balances the displayed and inline math delimiters and validates math environments and braces outside code fences.

~~~python
from pathlib import Path
import re

path = Path("audit-266.md")
raw = path.read_bytes()
text = raw.decode("utf-8", "strict")
assert raw == text.encode("utf-8") and text.endswith("\n")
assert not text.startswith("\ufeff") and "\ufffd" not in text and "\r" not in text
assert all(ord(c)>=32 or c in "\n\t" for c in text)
prose = []
inside_fence = False
for line in text.splitlines(keepends=True):
    if re.fullmatch(r"~~~(?:python|sh)?\n", line):
        assert (line=="~~~\n") == inside_fence
        inside_fence = not inside_fence
    elif not inside_fence:
        prose.append(line)
assert not inside_fence
prose = "".join(prose)
assert "## Verdict\n" in prose
assert "$" not in prose
token = re.compile(r"\\(?:[\[\]()]|(?:begin|end)\{[A-Za-z*]+\})|(?<!\\)[{}]")
ends = {r"\(":r"\)",r"\[":r"\]"}
stack = []
seen = {"inline":0, "display":0}
for match in token.finditer(prose):
    part = match.group()
    if part in ends:
        assert not stack
        stack.append(ends[part])
        seen["inline" if part == r"\(" else "display"] += 1
    elif part.startswith(r"\begin"):
        assert stack
        stack.append(part.replace(r"\begin",r"\end",1))
    elif part == "{":
        if stack:
            stack.append("}")
    elif part == "}" and not stack:
        continue
    else:
        assert stack and stack.pop() == part, (part, match.start(), stack)
assert not stack and all(seen.values())
print("Strict UTF-8 and balanced math delimiters", seen)
~~~
