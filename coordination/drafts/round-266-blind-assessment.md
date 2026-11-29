**R266 proves two uniform estimates for the inner mean and gives two finite prime witnesses against compression before inversion. The first charged tail remains open.** The central annulus, the signed debit, the exact finite-rank inverse, and the normalized inverse-tail cutoff are inherited from R265. The new estimates price the exterior Gram deletion and the removal of one quadratic marked coefficient inside the full inverse. Neither estimate bounds the retained inner mean jointly with the annulus.

### The signed quantity to be bounded

The target is \(H=o(T^{1/4})\) at fixed \(\eta\). The exact starting point is
\[
H=-m\langle\delta_b,w\rangle-Z-E_v,\qquad
Z=\eta d\alpha+\sum_{t\in I}\langle c_t,v\rangle
       +\langle x_l+|x_a|,v\rangle,\qquad
\alpha=j^\mathsf Tv,
\]
where \(E_v=\langle x_b-x_l-m\delta_b,v\rangle\) and \(\delta_b=x_{b+1}-x_b\). The threshold uses \(d\), the warm sum has \(m=d-1\) terms, and both the prefix and the speed error are signed. In particular, a negative \(E_v\) increases the excess.

R265 supplies the actual central annulus \(\mathcal A_c\). It retains the binomially weighted \(C^i\) for \(i\in J_T\), with input \(KL_\tau K u\) and output \(L_\tau(I-L_\rho)w\). Both filters use the genuine terminal pencil. The corresponding inner mean is \(m\mu\langle h,L_\rho w\rangle\), and the complementary activity is \(Y_s=-m\langle Y,(I-L_\rho)w\rangle\), including marked and bulk streams. The multiplied errors are \(O(T^{1/4}/G)\) for the outer filters, \(O(T^{-5/4})\) for the central time restriction, and \(O(m\sqrt{E_b+4}\sqrt\rho)\) for the inner outgoing replacement. At the smaller \(\rho_0\), the complete tiny outgoing term costs \(O(T^{1/4}/G)\).

After R266’s two deletions, the still-required estimate is
\[
\left[
 \mathcal A_c+m\mu(1-c_M)\alpha
 -m\mu\,\operatorname{Im}\!\left(x_L^\mathsf T F\mathcal K^\circ Fz_L\right)
 +Y_s-Z-E_v
\right]_+=o(T^{1/4}).
\]
Here \(F\) is the **original** inverse cutoff. The binary baseline \(M'_0\) can be restored with its sign or omitted at cost \(O(m\mu\sqrt\rho)\). Only the displayed inverse coefficient changes. The annulus and \(Y_s\) still use the genuine pencil.

### What the five-column representation adds

R265 already gives \(\operatorname{rank}(\Lambda-\Lambda_0)\le5\) by range inclusion, an exact Woodbury correction on that range, and a normalized inverse-tail estimate. R266 makes the perturbation explicit in the fixed physical columns
\[
V=[j,y,q,L_0Qy,L_0Qq].
\]
Indeed \(L-L_0=V_3WV_3^\mathsf T\) for \(V_3=[j,y,q]\). Expanding \(LQL-L_0QL_0\) gives the two linear cross terms and the quadratic term, together yielding \(V\Gamma_0V^\mathsf T\). Fixing the columns matters because the Gram cutoff acts on their coefficient space.

The normalization also covers dependent columns. For \(\mathscr H=\rho V^\mathsf TR_0^*R_0V\), one takes \(\mathscr H^{-1/2}\) only on \(S_H=(\ker V)^\perp\). The normalized coefficient \(\Gamma\) can still be singular there. Its inverse is taken only on \(S_\Gamma=\operatorname{ran}\Gamma\), with projection \(J\) onto that range. The resulting real symmetric \(B\) gives
\[
\mathcal K=J(B+iI)^{-1}J,\qquad
\rho(R-R_0)=-U\mathcal K U^\mathsf T,\qquad U^*U=I_{S_H}.
\]
The inverse is zero-extended and the rank-zero correction vanishes. The exterior pairing uses transpose, while the isometry uses adjoint.

Recentering is essential to the exterior estimate. With \(h'=h-(1-c_M)j\), \(x=U^\mathsf T h'\), and \(z=U^\mathsf T v\), the exact inner mean is
\[
m\mu(1-c_M)\alpha+M'_0-m\mu\,\operatorname{Im}(x^\mathsf T\mathcal Kz).
\]
The small binary term \(M'_0=m\mu\rho\,\operatorname{Im}(h'^\mathsf TR_0v)\) uses \(h'\) and thus differs from R265’s \(M_0\). The explicit constant shares \(\alpha\) with the threshold \(\eta d\alpha\). The available bound \(\alpha\le\sqrt{E_b}/(\eta d)\) permits a decision-scale contribution at critical energy.

| Energy | \(\rho\) | \(\rho_0\) | Gram cutoff \(\gamma\) | Inverse cutoff \(b_*\) | Multiplied quadratic deletion cost |
|---|---|---|---|---|---|
| \(E_b\asymp\sqrt T\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) | \(T^{3/2}G^2\) | \(T^{3/4}G\) | \(O(T^{-1}G^3)\) |
| \(\sqrt T\ll E_b\le8T\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) | \(T^{3/2}G^4\) | \(T^{7/8}G\) | \(O(T^{-3/4}G^4)\) |

For the **exterior deletion**, R266 bounds the high-Gram parts of the tests by \(\|x_H\|\ll\gamma^{-1/2}(1+(n\rho)^{-1/2})\) and \(\|z_H\|\ll\gamma^{-1/2}\|v\|\). Since \(n\rho\to\infty\) and \(\|\mathcal K\|\le1\), restricting both tests costs \(O(m\mu/\sqrt\gamma)=O(T^{1/4}/G)\). The higher-energy price uses the strengthened cold-orbit estimate \(\max_{s\le b}\mu_s=O(G)\). Separately, cutting the full \(B\) costs at most \(m\mu\|h'\|\|v\|/\sqrt{1+b_*^2}=O(T^{1/4}/G)\). This latter price is the inherited inverse-tail argument and needs only \(\mu=O(T^{1/8})\) on the higher branch.

For the **quadratic deletion**, the prime identity \(q^\mathsf TQq=-1/n\) supplies \(d_\star=-s_0^2/n\). The report attributes the diagonal identity and the proposed physical-mean deletion to earlier work. R266’s advance is the operator estimate
\[
\|\mathcal K^\circ-\mathcal K\|
=\rho\|R^\circ-R\|
\ll \frac{s_0^2}{n\epsilon^2\sqrt\rho}.
\]
It uses the rank-one resolvent identity, the genuine loss bound \(\|Rq\|\ll\epsilon^{-1}\rho^{-3/4}\), and the cold-orbit prime estimate \(\epsilon^{-1}=O(G)\). Multiplication by \(m\mu\) gives the last column of the table, even with **both original projections fixed**. The changed inverse uses its own active range. The two linear marked couplings remain, and the argument supplies no perturbation estimate for a recomputed hard projector.

### Why compression changes the decision

R266 bounds the third-largest Gram eigenvalue by one. For the prescribed asymptotic cuts, at most two directions can therefore enter the discarded active space \(D'=S_\Gamma\ominus E\), where \(E=\operatorname{ran}(JD_g)\). Before the inverse-tail cut, the exact exterior block is
\[
\big[(B+iI)^{-1}\big]_{EE}
=\big(B_{EE}+iI-W_c(B_{D'D'}+iI)^{-1}W_c^\mathsf T\big)^{-1}.
\]
Compressing \(B\) first omits the Schur term. Its rank bound gives no small price for its signed pairing with the actual tests. With a hard cutoff, the two calculations also use the spectral projectors of different real matrices.

The reported exact-input interval witnesses use generator \(2\), \(\eta=119/1000\), the critical-radius prescription, and strictly negative visits on the hinge support. Each drops one Gram direction and retains two eigenvalues of the full \(B\). The entries below are **signed excesses before taking the positive part**, with the same annulus, activity, recentering constant, binary baseline, finite remainders, \(Z\), and \(E_v\).

| \(p\) | Actual \(H\) | Exterior, full inverse | Exterior, cut inverse | Compress \(B\), full inverse | Compress \(B\), cut inverse |
|---:|---:|---:|---:|---:|---:|
| 53 | \(+0.28643571\) | \(+0.51668431\) | \(+0.51832900\) | \(-1.17373808\) | \(-1.17209162\) |
| 181 | \(+0.00200637\) | \(+0.09368605\) | \(+0.09449418\) | \(-1.13686389\) | \(-1.13605519\) |

The reversal already occurs with full inverses. At \(53\), the common constant is \(+2.46187927\), the common \(M'_0\) is \(-0.00521127\), and compression changes the inverse score by \(-1.69042239\). Compressing the coefficient *before forming* \(B\) is a third operation, giving positive full-inverse excesses \(+2.71939199\) and \(+2.37886501\). Deleting only \(d_\star\) between the original cuts changes the scores by \(-9.85928\times10^{-6}\) and \(-4.97989\times10^{-6}\). The uniform deletion rates follow from the operator estimate.

### Scope of the conclusions

R265’s finite discriminator concerned **one Taylor insertion**. At \(181\) it reversed the full excess, while at \(53\) it reversed the mean alone. Its whole-sequence Walsh result, conditional on the inherited model trajectory, gives normalized excess limits \(c_\gamma-c_\eta>0\) and \(-c_\eta<0\) for the true and one-insertion ledgers. That obstruction concerns a critical-energy reflection model. It establishes no prime or square-Paley sequence, higher-energy obstruction, claim for every finite resolvent order, or outer-radius result. R266’s two prime witnesses address **compression** and establish a finite failure of that algebraic replacement.

For primes, \(E_b=o(\sqrt T)\) is already settled by \(H\le\sqrt{E_b}\). At critical energy, honest empty visits retain the signed prefix, zero honest affine defect, and \(O(1+G^2)\) static Abel cost. Other donors can switch. A norm payment or matching smooth-complement payment removes \(Y_s\); a partial payment leaves the other stream signed. A sharp-complement payment applies to the sharp ledger with inner mean tested on \(E_\rho-E_{\rho_0}\). A whole-receiver payment stays with that receiver. Even with matching activity paid, the joint prime bound against \(Z+E_v\) remains open on the critical subclass. The higher branch has its own radii and activity obligation. The two finite primes supply neither an asymptotic activity payment nor an asymptotic counterexample, and the ordinary Lovász theta limit remains open.

These are mathematical dependencies and reported finite checks from the two supplied texts. They establish neither precedence nor actual launch timing.
