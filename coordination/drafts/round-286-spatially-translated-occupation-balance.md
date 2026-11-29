# Shifted positive–negative occupation on the genuine cyclic orbit

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Use the original cold zero start, full receiver and charge, and time taper \(\gamma_h\) in [R285 (10)](../../research/gpt-signed-cold-bulk-occupation-285.md). The calculation below concerns a constraint on the actual paired occupations before the relative site-time cut. It uses the cyclic translation symmetry of the genuine operator and separates it from the [known coherent reflection control](round-285-coherent-positive-visit-control.md). All norms count sites. Fix sufficiently large \(M\) through the qualifying-prime limit.

## Exact spatial and temporal lag identity

Put \(\delta_t=x_{t+1}-x_t\), \(\mu_t=j_*^*C_t=j_*^* A_t\), and let \(\tau_d\) be the unitary cyclic translation by \(d\) on physical coordinates. Thus \(K\tau_d=\tau_dK\). Take \(0\le s\le q=\lfloor a_0/G\rfloor\), \(I_s=\{t\in I:t+s\in I\}\), and define
\[
 \begin{split}
 E_t(d,s)&=\|x_t-\tau_d x_{t+s}\|^2,\\
 H_t(d,s)&=\langle C_t,\tau_d A_{t+s}\rangle+
                     \langle A_t,\tau_d C_{t+s}\rangle .
 \end{split}
\]
The two trajectories, with the second mark translated by \(d\), satisfy
\[
 E_{t+1}-E_t+\|\delta_t-\tau_d\delta_{t+s}\|^2
       +2(\mu_t-\mu_{t+s})^2+2H_t(d,s)=4.                         \tag{1}
\]
To prove this, set \(u=x_t-\tau_dx_{t+s}\) and \(v=K(\phi^0(x_t)-\tau_d\phi^0(x_{t+s}))\). The next difference is \((u+v)/2\) by commutation, and its increment is \((v-u)/2\). The norm of the activation difference before applying \(K\) is the norm of \((C_t-\tau_d C_{t+s})+(A_t-\tau_d A_{t+s})\). Subtracting \(\|u\|^2\) gives four times the inner product of these two factor differences. Each unshifted positive–negative product sums to one, the cold unit mark. Subtracting the two cross terms leaves \(4(2-H_t)\). Applying \(K\) subtracts the mean square \(4(\mu_t-\mu_{t+s})^2\). The midpoint identity gives (1).

For every \(d\) and every \(0\le s\le q\),
\[
 \sum_{t\in I_s}\gamma_h(t)H_t(d,s)
      =2\sum_{t\in I_s}\gamma_h(t)+O(\sqrt T) .                      \tag{2}
\]
The taper has bounded variation, supported in its change only at times within \(q+1\) of \(b\). In the Abel sum of \(\gamma_h(t)(E_{t+1}-E_t)\), the first boundary is at \(a_0+1\) with time shift at most \(q\). Both states there have norm \(O(T^{1/4})\) by the actual zero-start bound. The last boundary and the taper changes lie within \(q+1\) of \(b\), where the critical terminal norm and same-map lag bound give \(O(T^{1/4})\) for both states. Thus the entire Abel sum is \(O(\sqrt T)\). For the velocity term use \(\|\delta_t\|\ll t^{-1/4}\) and sum \(O(t^{-1/2})\). For the mean term, the unshifted comparison of the same cold update at times \(t,t+s\) has nonnegative midpoint loss \(2(\mu_t-\mu_{t+s})^2\); the other coordinatewise loss is nonnegative by Lipschitz continuity. Its sum is at most \(\|x_s\|^2\ll s\), by telescoping from zero. Translation preserves this mean contribution exactly. These are sublinear errors in (2), with no interior norm assumption beyond the zero-start and speed bounds.

At \(s=0\), the actual cold states are even under inversion of the cyclic group. This follows from the even convolution kernel and the single mark at zero. Both cross terms in (1) then coincide, yielding the uniform one-orientation consequence
\[
 \mathcal C(d)=\sum_{t\in I}\gamma_h(t)\langle C_t,\tau_d A_t\rangle
      =\sum_{t\in I}\gamma_h(t)+O(\sqrt T) .                         \tag{3}
\]
In particular every cyclic translate has positive–negative contact of order \(T\), with the actual taper. This includes \(d=0\), where the whole contact is at the mark.

## Contact off the high-occupation and receiving sites

For any orbit-dependent \(D\) of size \(O(\sqrt n)\), including \(D=J'\cup S\) of R285, define \(\mathcal C_D(d)\) by restricting both factors in (3) to \(D^c\). Then
\[
 \mathcal C_D(d)=\sum_{t\in I}\gamma_h(t)+O(T^{7/8})
       \qquad\text{for all but }O(nT^{-1/8})\text{ shifts}.          \tag{4}
\]
The losses \(\mathcal C(d)-\mathcal C_D(d)\) are nonnegative. Averaged over all \(d\), the loss from restricting \(C_t\) is bounded by
\[
 \sum_t\gamma_h(t)\,
      \frac{\|\mathbf1_D C_t\|_1\,\|A_t\|_1}{n}
 \le \sqrt{|D|/n}
       \left(\sum_t\|C_t\|^2\right)^{1/2}
       \left(\sum_t\mu_t^2\right)^{1/2}
 \ll T^{3/4}.
\]
Here \(\|C_t\|\ll\sqrt{t+1}\) from the cold zero-start bound, \(\|A_t\|_1=\sqrt n\,\mu_t\), and the cold one-step energy identity gives \(\sum_{t<b}\mu_t^2\le b\). The analogous estimate applies to restricting \(A_t\). Since \(n\asymp T^3\), (4) follows by Markov's inequality and (3). In particular the averaged estimate covers the actual spatial compensation set and hinge. It is a contact estimate on the raw tapered visits. The relative depth gate and the signed weighting by \(w'\) still have to be related to this contact to obtain an upper payment against the same \(P_M^*\).

## How the coherent reflection fails (3)

Use the actual zero-start five-cell reflection of [R218](../roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window). Translate by the flip of the two sheets while keeping both \(\mathbb F_2^k\) coordinates fixed. It preserves the two exterior sign cells and exchanges the two axes \(A,A'\). The positive factor vanishes on the nonroot planted axis for all times in \(I\). It also vanishes on \(A'\) throughout \(I\) eventually. Indeed the exact \(A'\) row of [R254](../../research/gpt-positive-floor-adjoint-credit-254.md#an-exterior-obstruction-with-a-genuine-forward-and-backward-orbit-in-the-walsh-control) gives
\[
 x_{t+1}(A')\le [x_t(A')]_+-c/m\quad(t\ge1)
\]
for some fixed \(c>0\) and all large \(m\). Its mean term is \(-(1-2^{-t}+o(1))/\sqrt n\), the correction from the planted axis average is \(o(1/m)\), and \(x_1(A')=O(m^{-2})\) from the root column. The lower bound \(x_t(A')\ge-O(1/m)\) follows from the same row. On the exterior, after the sheet flip the cold factors still have the same local sign and their opposite product vanishes. Thus the only possible nonzero cross term in (3) for this flip is \(C_t(0)A_t(A')=O(1/m)\) per time. The ratio of the reflection model's tapered contact to \(\sum_t\gamma_h(t)\) tends to zero, whereas on genuine cyclic orbits (3) requires it to tend to one. This distinguishes a symmetry the model lacks. It does not yet bound the signed contribution of persistent positive visits at the original alignment.

## Finite evidence

An in-memory 1024-bit replay on \(p=53,97,181\) verified (1), the tapered identity, the evenness cancellation at \(s=0\), and the complete spatial sum on 6,542 actual \((t,d,s)\) triples. These used illustrative finite lags \(0\le s\le \min(2,a_0)\); every residual enclosed zero and had absolute upper bound below \(10^{-50}\). The three five-cell floating-point model diagnostics at \(m=65{,}536,262{,}144,1{,}048{,}576\) gave sheet-flip contact ratios \(1.0592\cdot10^{-5},2.6663\cdot10^{-6},6.6945\cdot10^{-7}\), respectively, with the actual long-window taper. The uniform estimates derive from the analytic identities.
