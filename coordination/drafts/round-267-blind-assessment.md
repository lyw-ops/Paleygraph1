**Verdict: hold `cand:delayed-window-negative-tail`.** Relative to the R266 mathematical baseline, R267 proves a uniform \(O(T^{1/4}/G)\) bound for specified parts of the genuine exterior-tested Schur score on both energy branches. At critical energy it also gives a stronger conditional bound for the whole physical mean. The retained Schur score still has to be compared with the signed slack, and the new scalar hypotheses remain unproved uniformly on qualifying primes. Neither result settles the first-tail comparison.

### The inherited comparison

R266 already gives the five-column resolvent identity, the two physical exterior tests \(x_E=JD_gx,\ z_E=JD_gz\), the bound \(\dim D'\le2\), and the exact difference between the full inverse restricted to \(E\) and the inverse of its compression. It also gives the recentering identity
\[
\mathcal M=m\mu(1-c_M)\alpha+M'_0-m\mu\,\operatorname{Im}(x^\mathsf T\mathcal K z).
\]
The explicit constant is nonnegative and can have decision-scale size at critical energy. It shares \(\alpha=j^\mathsf Tv\) with the threshold \(\eta d\alpha\). The binary baseline \(M'_0\) costs \(O(G^{-1})\) at critical energy and \(O(T^{-1/8}/G)\) on the growing-energy branch.

The central term against which the Schur correction is tested is exactly
\[
\mathcal A_c=-m\!\sum_{i\in J_T}2^{-T}\binom Ti
 \left\langle C^i K L_\tau K u,\;L_\tau(I-L_\rho)w\right\rangle ,
\qquad J_T=\{0\le i\le T:|i-T/2|\le\sqrt{T\log T}\}.
\]
Both smooth filters use the genuine pencil \(\Lambda\), with \(\tau=G/\sqrt T\) and the full inner filter at \(\rho\). The smaller-radius estimate at \(\rho_0\) pays the *complete outgoing score there*. The outer and inner remainder bounds at the comparison radii are each \(O(T^{1/4}/G)\), and the central-time truncation costs \(O(T^{-5/4})\).

The complete debit and drift are
\[
 Z=\frac{\eta d}{\sqrt n}\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+
       \langle x_l+|x_a|,v\rangle,\qquad
 E_v=\langle x_b-x_l-m\delta_b,v\rangle .
\]
This counts all \(d\) threshold units and \(m=d-1\) warm activations. The prefix retains its sign. The drift includes the interval before \(3T\) and uses the outgoing step \(\delta_b=x_{b+1}-x_b\). Negative \(E_v\) reduces the available slack. The matching activity is \(Y_s=-m\langle Y,(I-L_\rho)w\rangle\). A norm payment \(m\|Y\|=o(T^{1/4})\), or an absolute payment of that order on this scalar, absorbs it. If only one stream is paid, the other stays signed on this receiver. Honest empty visits constrain the charged support and allow switches at other donors.

### The new signed Schur estimate

R267 normalizes the imaginary part of the intermediate Schur complement. The identity \(J_DJ_D^*=I-H_D^{-1}\) gives a contraction and the exact factorization
\[
 \mathcal S=J_D^\mathsf T(K_D+iI)^{-1}J_D,\qquad
 -m\mu\,\operatorname{Im}(x_E^\mathsf T\mathcal S z_E)
 =m\mu\sum_\kappa
 \frac{\operatorname{Re}t_\kappa-\kappa\operatorname{Im}t_\kappa}{1+\kappa^2}.
\]
Here \(t_\kappa=(J_Dx_E)^\mathsf T\Pi_\kappa(J_Dz_E)\) uses **both** physical exterior weights and ordinary transpose. The factors can be complex. Orthogonality and contraction give \(\sum_\kappa|t_\kappa|\le\|h'\|\|v\|=O(1)\).

The real numerator is retained for \(|\kappa|\le\sqrt{b_*}\), and the phase numerator \(-\kappa\operatorname{Im}t_\kappa\) for \(b_*^{-1}<|\kappa|\le b_*\). Every omitted weight is at most \(1/b_*\) in magnitude. Their combined cost is \(O(m\mu/b_*)=O(T^{1/4}/G)\), using \(b_*=T^{3/4}G,\ \mu=O(1)\) at critical energy and \(b_*=T^{7/8}G,\ \mu=O(T^{1/8})\) at growing energy. The explicit marked summand in the exterior row costs \(O(m\mu/\sqrt n)\), hence \(O(T^{-1/2})\) at critical energy. Both internal linear marked couplings remain.

The resulting decision-scale obligation, with \(S_{\rm ret}\) denoting those retained terms, is
\[
 S_{\rm ret}\le Z+E_v-\mathcal A_c-m\mu(1-c_M)\alpha-M'_0
       +m\mu\,\operatorname{Im}(x_E^\mathsf TA_E^{-1}z_E)-Y_s
       +o(T^{1/4}).
\]
The signs follow by inserting \(A_E^{-1}+\mathcal S\) into the recentered mean. The \(\kappa\)'s belong to an intermediate space of dimension at most two. R266 separately pays \(O(T^{1/4}/G)\) for the exterior Gram restriction and for the tail of the **full** active \(B\) outside \(F=\mathbf1_{[-b_*,b_*]}(B)\). Those estimates justify using the full inverse before splitting its Schur term. The inherited deletion of the single quadratic coefficient \(-(1-M(0))^2/n\) costs \(O(T^{-1}G^3)\) and \(O(T^{-3/4}G^4)\) on the respective branches with the original cuts held fixed. None of these prices bounds the surviving near-zero real numerator by the displayed slack.

### The centered marked route

The centered representation computes **the same \(\mathcal M\)**. On \(j^\perp\), \(L=L_c+\ell qq^\mathsf T\), and \(m\mu\rho\,\operatorname{Im}(h^\mathsf TRw)=\mathcal M\). In full-space coordinates \(L_\rho j=j\) restores exactly \(m\mu(1-c_M)\alpha\). A bound on the centered row therefore controls the sum of the constant, binary baseline and signed inverse contribution. It yields no separate estimate of that size for \(S_{\rm ret}\).

The substantive improvement is the exact cancellation of the terms linear in \(n^{-1/2}\) before division by \(\rho\). The residual centering correction is exactly \(-1/n\), which cancels the \(+1/n\) in \(e^\mathsf TQe=k_0+1/n\). The marked system has lower-left entry \(\ell(r_a-k_0)\). At critical energy, prime-column flatness and the actual orbit bound the marked slope away from both endpoints. For \(s_c=|\alpha_\rho|\gtrsim T^{-1/6}\), the expansion and the self-adjoint resolvent identity give
\[
 |r_a-k_0+i\rho\bar r|\ll\rho/s_c^2,\qquad
 \|R_ca_m\|^2=\operatorname{Im}r_a/\rho
       \ll s_c^{-2}+[-\operatorname{Re}r]_+ .
\]
Together with \(|\det|\gg |A_m|^2+X^2\), \(X=\sqrt\rho\,|r|\), this gives
\[
 |\mathcal M|\ll G^{-1}\left(s_c^{-3/2}
 +s_c^{-1/2}\frac{X}{1+X^2}\sqrt{[-\operatorname{Re}r]_+}\right).
\]
The sign matters. There is no small-overlap hypothesis on \(\omega\) and no additional upper bound on \(\operatorname{Im}r\).

Writing \(\psi(X)=X/(1+X^2)\), the remaining signed moment \(R_{\rm mid}\) integrates \(\lambda/(\lambda^2+\rho^2)\) against the actual centered \(q\)-spectral measure over
\[
 s_cT^{-5/2}G^{-2}<|\lambda|<T^{-1/2}/(s_cG).
\]
The zero atom contributes zero to the real moment. The full inner neighborhood and outer band together cost \(O(T^{1/4}/\sqrt G)\) in the mean bound. The full \(r\), including any zero pole, remains in \(X\). Thus
\[
 s_c\gtrsim T^{-1/6},\qquad
 \psi(X)^2[-R_{\rm mid}]_+=o(s_c\sqrt T\,G^2)
\]
suffices for \(|\mathcal M|=o(T^{1/4})\). This is a payment in an inequality with the marked inverse intact. The reports establish neither necessity nor uniform satisfaction of these conditions on the critical primes. Even with this payment, the independent obligation is
\[
 [\mathcal A_c+Y_s-Z-E_v]_+=o(T^{1/4}).
\]

### Evidence and scope

At \(p=53,181\), the single intermediate modes have \(\kappa\approx0.03164,0.00859\). The retained real contribution is positive and the smaller phase contribution opposes it. The reported full Schur scores \(1.69042239,1.23054994\) exceed their respective finite slacks \(1.17373808,1.13686389\) by \(0.51668431,0.09368605\), with signed finite remainders included. These recover the R266 **exterior** excesses. The physical hinge norms are \(0.28643571,0.00200637\), and the physical means are \(-0.01404804,-0.00627793\). These two cases explain the finite compression reversals and check the centered identities. They establish no normalized prime limsup or uniform activity payment.

The inherited Walsh sequence shows a decision-scale failure of **one Taylor insertion** under the stated reflection-model trajectory estimates. It supplies no sequence result for R266 compression or R267’s retained Schur score on primes. A uniform signed comparison with matching activity would settle the critical honest-empty-visit first-tail subclass. A positive normalized limsup of the **full joint excess** on that subclass would violate it. The reports give neither. Small energy is already covered by \(H\le\sqrt{E_b}\); the growing-energy comparison and the ordinary prime Lovász theta limit remain open. These conclusions concern mathematical dependence within the supplied reports. They establish neither precedence nor actual launch timing.
