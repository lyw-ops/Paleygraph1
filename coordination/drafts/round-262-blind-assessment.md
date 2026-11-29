**R262 develops the outgoing-velocity test proposed at the end of R261.** R261 already identified the genuine step \(\delta_b=x_{b+1}-x_b\), its signed replacement error, and the required projected-speed precision \(o(T^{-3/4})\). R262’s mathematical contribution is to resolve that step into homogeneous propagation and exact forcing, prove a cancellation for the true velocity at the fixed space, and show why homogeneous propagation alone can give the wrong signed verdict. The prime tail estimate remains open.

### 1. The original test and the sign of the error

Both orbits start at zero and use \(y_{t+1}=(y_t+K\phi(y_t))/2\). Both have root weight \(1\). The cold bulk weight is zero and the warm bulk weight is \(1/(nT)\). With \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(d=b-a\), and \(I=\{l,\ldots,b-1\}\), there are \(m=d-1\) charged rows. For the original normalized hinge \(v\), the forward debit is
\[
Z=\underbrace{\frac{\eta d}{\sqrt n}\|v\|_1}_{D}
  +\underbrace{\sum_{t\in I}\langle A_t,v\rangle}_{C_v}
  +\langle x_l+|x_a|,v\rangle .
\]
It contains all \(d\) threshold units, all \(m\) original warm occupations, and the **signed** prefix. In particular, replacing the prefix by its positive part would change the comparison.

Pairing the defining hinge on its support and telescoping \(x_b-x_l=\sum_I\delta_t\) gives, on **every** visit history,
\[
H=V-Z-E_v,\qquad
V=-m\langle\delta_b,v\rangle,\qquad
E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle .
\]
The identity also holds with \(v=0\) when \(H=0\). Although the telescope ends at \(x_b\), its replacement velocity uses \(x_{b+1}\). A negative \(E_v\) **increases** the hinge.

This distinguishes two subcases. If \((E_v)_-=o(T^{1/4})\), then \(V\le Z+o(T^{1/4})\) suffices for the original test. A decision-scale excess of \(V\) over \(Z\) can still be absorbed by a positive \(E_v\). If \(|E_v|=o(T^{1/4})\), the outgoing inequality is equivalent to the hinge test, and such an excess along a subsequence violates it. Neither error premise follows from the inherited norm-speed estimate.

### 2. What R261 already supplies

- **Exact lag loss.** At fixed lag \(j=s-t\), the drop in \(\|x_s-x_t\|^2\) is the sum of the squared velocity difference, the squared mean activation difference divided by \(2n\) when written as a site sum, the root deficit \(\gamma_t\gamma_s-x_t(0)x_s(0)-4\), and twice the opposite-sign bulk height products. The endpoint \(s=b\) already uses the outgoing step. R261 also has a signed tangent identity with block endpoint fluxes and resets when the lag changes. Its terminal reset pairs \(\delta_b\) with the time-dependent adjoints \(u_{t+1}\). Those pairings differ from the fixed-receiver pairing with \(v\), and the tangent source differs from the first-rectangle donor.
- **Visit payments.** For a terminal margin window \(L=o(\sqrt T)\), R261 bounds the omitted hinge norm by \(O(LT^{-1/4})\). Actual fixed-lag block drops, or rowwise terminal minima, price weighted positive visits \(W_L\). The coarse \(2j\) bound has a full-row envelope of order \(T^2/(L+1)\). The cumulative-column argument pays omitted mass and the retained affine defect at \(O(T^{1/8}\sqrt{W_L})\) after balancing, so \(W_L=o(T^{1/4})\) suffices for that reduction. It uses a specified deformed schedule, restricted receiver, and corresponding adjoint prefix. The honest marked-time, whole-column, trace, and controlled-deformation payments retain their own hypotheses.
- **Honest empty visits.** Assigning minus at bulk zeros makes a receiver visit a strictly positive height on a charged row. With no such visits, the honest static receiver has zero affine defect, and the inherited static corrections cost \(O(1+\log^2(2+T))\). This gives the first-rectangle interpretation with \(B^c(v)=\langle x_l,u_l(v)\rangle+\langle|x_a|,v\rangle\). The all-visit forward identity does not pay individual rectangle or adjoint terms on visiting primes. Even on empty visits, defects elsewhere can propagate to the receiver through \(K\).

The terminal-margin window in R261 and the propagation window \(L\asymp T\) in R262 serve different estimates. The former cannot be enlarged to the latter using the inherited omission bound.

### 3. What the terminal freeze changes

Freeze the tangent at \(b\), with root slope \(M_b(0)=x_b(0)/\gamma_b\), honest terminal bulk signs, and binary completion \(D_b(0)=+1\). Set \(Q=K+J\), \(U=QD_b\), \(B=(I+U)/2\), and
\[
r_t=\tfrac12\bigl(\phi_t-\phi_b-M_b(x_t-x_b)\bigr).
\]
This reuses R261’s tangent-defect algebra with the **terminal** tangent. The bulk defect measures the earlier height on a sign mismatch. Its root value is the inherited symmetric root deficit divided by \(2\gamma_b\), and \(r_b=0\).

Subtracting consecutive true updates gives
\[
\delta_{t+1}=B\delta_t+
 \underbrace{\tfrac12(M_b(0)-1)\delta_t(0)k}_{f_t^r}
 \underbrace{-\tfrac12 JD_b\delta_t}_{f_t^j}
 +K(r_{t+1}-r_t).
\]
The mean term is required because the full-space frozen propagator need not preserve centering. For \(s=b-L\), iteration gives \(\delta_b=B^L\delta_s+F_L\), where
\[
F_L=\sum_{t=s}^{b-1} B^{b-1-t}(f_t^r+f_t^j)
       -B^{L-1}Kr_s
       +(B-I)\sum_{t=s+1}^{b-1}B^{b-1-t}Kr_t .
\]
The initial activity term has a minus sign, the interior factor is \(B-I\), and the right endpoint vanishes because \(r_b=0\). At \(L=1\) the activity correction is exactly \(-Kr_s\). The root and mean channels overlap structurally with R261’s root and mean losses, but here they are **signed propagated forces**. The older nonnegative loss budget gives no sign for their combined pairing.

For \(s,L\asymp T\), the multiplier \(e^{i\alpha/2}\cos(\alpha/2)\) and the inherited late speed give
\[
m\|B^L(I-P_\omega)\delta_s\|=O(T^{-1/4}),
\qquad L\omega^2\ge8\log T .
\]
This removes the homogeneous high angles. Late forcing can have little or no propagation time. A separate cancellation applies to the **combined true outgoing velocity**. For \(w=P_\nu v\), the symmetric arc projector commutes with \(D_b\), so \(D_bw=-w\) and \(w_0=0\). The genuine outgoing update then gives
\[
|\langle\delta_b,w\rangle|
 \le \sqrt{E_b+4}\,\sin(\nu/2)\|w\|.
\]
The exact fixed-space pairing vanishes. After multiplication by \(m\), the estimate pays \(\nu=o(T^{-1})\) at critical energy, or \(\nu=o(T^{-5/4})\) uniformly through \(E_b\le8T\). Neither reaches the propagation cut \(\omega\asymp\sqrt{\log T/T}\).

### 4. Evidence, phase corrections, and remaining scope

**Finite primes.** R262 reports interval-certified reversals at \(\eta=1/200\), \(L=2T\), on two genuine empty-visit receivers. At \(p=97\), \(V_{\rm slow}-Z>0.15623\) while \(V-Z<-0.14660\). At \(p=149\), even restoring the exact drift gives \(V_{\rm slow}-Z-E_v<-0.07557\) while \(V-Z-E_v>0.54201\). The full homogeneous term has the same sign defect in the latter test. These examples establish finite failure of the substitution in both directions. They establish no growing prime family or asymptotic drift premise. R261’s primes \(137,5077,8669\) tested different quantities, including empty-visit debit and slack in visit prices.

**Growing comparison family.** R262 reuses R261’s ambient flat centered Walsh reflection, five invariant cells, two orbits, fixed bulk signs, critical energy, and positive hinge limit. The new calculation identifies the actual slow plane and the direction of the incoming velocity. At the fixed window \(L=T\), its angle is \(2\beta\asymp q^{-1/2}\). Damping satisfies \((\cos\beta)^T\to1\), while the accumulated rotation \(T\beta=A_*q^{1/6}+o(1)\) yields a factor \(\cos(T\beta)\) in the real pairing. Along a dyadic subsequence that factor is at most \(o(1)\). The true velocity retains its positive limiting coefficient even with \(|E_v|=o(T^{1/4})\). Bulk activity vanishes on the window and the combined root tangent-activity difference is negligible, so the **sum of the root and mean forces** supplies a decision-scale correction. This is an analytic obstruction in the comparison family. It gives neither a prime nor a square-Paley subsequence.

**Open prime estimate.** Writing \(V_F=-m\langle F_L,v\rangle\), the remaining all-visit test at the propagation cut is
\[
[\,V_{\rm slow}+V_F-Z-E_v\,]_+=o(T^{1/4}).
\]
On honest empty visits with \(L=T\), the additional condition \(\sum_{t=s}^{b-1}\|r_{t+1}-r_t\|=o(T^{-3/4})\) pays the entire activity stream. The proposed discriminator then compares the two signed root and mean responses **together** with \(Z+E_v-V_{\rm slow}\), up to \(o(T^{1/4})\). Under the further subcritical-negative-error premise, \(Z-V_{\rm slow}\) is a sufficient target. Without the activity condition, the signed activity correction remains in the test.

Finally, \(H^2\le E_b\) settles \(E_b=o(\sqrt T)\). Both \(E_b\asymp\sqrt T\) and \(E_b/\sqrt T\to\infty\) through \(E_b\le8T\) remain unresolved on primes. The ordinary prime theta conclusion is unchanged. The reports establish mathematical dependence and overlap, but cannot establish actual launch timing or who previously recognized a result.
