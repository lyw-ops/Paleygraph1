**Verdict. R301 isolates a new marked-column estimate but does not prove it.** The target is one absolute constant \(C\) such that
\[
A_m=\sum_{t=m}^{2m-1}[r_t-2\mu_t]_+\le C
\]
for every prime \(p\equiv1\pmod4\) and every integer \(1\le m\le2T\) on the genuine zero-start orbit. R298’s linear energy bound does not supply this estimate. Its pointwise obstruction is compatible with the estimate because a bounded window sum can contain positive terms.

**Where the new estimate enters.** The multiplier gives \(K^*K=I-jj^*\), since it vanishes at frequency zero and has modulus one elsewhere. Consequently,
\[
2r_{t+1}=r_t+\phi_t(0)-\frac{2\mu_t}{\sqrt n}.
\]
This is the inherited marked recurrence. To see exactly what remains after using it, let \(P_m=\{t\in I_m:r_t>2\mu_t\}\) and define the off-mark tangent loss
\[
L_{t,d}=\sum_{i\ne0}\bigl(|x_t(i)|-z_i x_t(i)\bigr)\ge0,
\qquad d=2m-1.
\]
Unrolling the recurrence from zero and expanding \(2\mu_t\) gives the following equivalent form of the required lower bound:
\[
\frac1{\sqrt n}\sum_{t\in P_m}
 \left(\sum_{i\ne0}z_i x_t(i)+L_{t,d}\right)
\ \ge\
\sum_{t\in P_m}\sum_{u<t}2^{-(t-u)}\phi_u(0)-O(1).
\]
Here \(u\) starts at zero. The error is uniform: contraction and the midpoint inequality give \(\|x_t\|_2^2\le2t\), so the omitted current marked activation and the accumulated constant-mode correction together cost \(O(m\sqrt{m+1}/\sqrt n)=O(1)\) at this horizon. The signed term contains the orbit history through \(x_t=\sum_{u<t}2^{-(t-u)}K\phi_u\). **Matching that history to the marked work, with the exact loss allowed and only bounded additive error, is the unpaid step.** Evaluating a character factor in the Fourier expansion does not establish this inequality. The packet omits the displayed formula numbered (2), so the formula above is an independent derivation from the supplied map.

**Hypotheses that matter for review.** The bound must cover every stated prime and window, with no energy, visit, or hinge condition. Side reversal preserves the target, so one side suffices. The mask \(P_m\) is selected by the *true* excess at each time, and \(z\) is frozen at the actual endpoint \(d\). Both depend on the orbit. Any cancellation argument must handle that dependence. The stronger tangent screen \(B_m\) uses its own positive parts and the marked intercept \(4/\phi_d(0)\), including when \(x_d(0)=0\). The report records a prime window with \(A_m=0<B_m\), so the two screens cannot be interchanged in an equivalence.

The reported binary64 prime tangent maximum of \(0.48076436\) and the larger square-control values describe the sampled orbits only. They establish neither an eventual prime estimate nor an asymptotic square obstruction. R298’s first unpaid **energy** estimate also remains distinct: it asks for \(4T-O(\sqrt T)\) in the sum of squared activation means, equivalently \(E_{4T}=O(\sqrt T)\). The packet supplies no implication closing that estimate, the growing-energy branch, or original R287 (7).
