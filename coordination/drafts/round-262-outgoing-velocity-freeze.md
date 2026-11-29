# A terminal sign freeze for the actual outgoing velocity

Unreviewed starting calculation for R262. Keep all the inputs, notation and debit of the [R261 checkpoint](../checkpoints/round-261.md). In particular, the test uses the actual normalized hinge \(v=g/H\), cold \(x_t\), original warm occupation \(C_v\), and \(\theta=\eta d/\sqrt n\). Set \(l=a+1\).

## The signed velocity residual

Let \(m=|I|=d-1\), and let \(\delta_t=x_{t+1}-x_t\). The exact hinge equation and the ordinary forward telescope give
\[
 H=-m\langle\delta_b,v\rangle
   -\big(D+C_v+\langle x_l+|x_a|,v\rangle\big)-E_v,\qquad
 E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle .
 \tag{1}
\]
The check can use the one-sided condition \((E_v)_-=o(T^{1/4})\). This sufficient condition also works for genuine receivers with visits, since (1) is primal. The signed first-rectangle interpretation inherits the R261 empty-visit or other proved payment hypotheses. The original debit in parentheses is bounded below by \(-O(1)\) because \(x_l+|x_a|\) may be replaced by \(x_a+|x_a|\) at scalar error \(O(1)\), not because \(x_l+|x_a|\) is pointwise nonnegative. Keep the exact expression when making finite statements.

## Freeze the slopes at the true terminal state

Let \(M_b\) have genuine smooth marked slope \(x_b(0)/\phi_b(0)\), and honest even binary slopes off the mark (either sign at a true zero). For \(t\le b\) put
\[
 r_t=\tfrac12\big(\phi_t-\phi_b-M_b(x_t-x_b)\big).
\]
Thus \(r_b=0\) and \(r_t\ge0\) by convexity. Off the mark \(r_t(i)\) is \(|x_t(i)|\) exactly when its nonzero sign disagrees with the assigned sign at \(b\). For \(1\le L\le b\) and \(s=b-L\), set \(Q=K+J\), where \(J=\mathbf1\mathbf1^\top/n\), and choose \(D_b\) equal to \(M_b\) off the root, with either binary slope at the root. Then \(U=QD_b\) is orthogonal and \(B=(I+U)/2\) is normal on the full space. The genuine centered cold increments satisfy
\[
 \delta_{t+1}
   =B\delta_t+K(r_{t+1}-r_t)+f_t,\qquad
 f_t=\tfrac12 K(M_b-D_b)\delta_t-\tfrac12 JD_b\delta_t,\quad s\le t<b .
 \tag{2}
\]
The two terms of \(f_t\) lie respectively in the marked column and the constant row. They are necessary even when bulk slopes agree at all times. No orbit is recomputed.

Abel on the \(r\)-terms gives the exact signed separation
\[
 \delta_b=B^L\delta_s-B^{L-1}K r_s
   +(B-I)\sum_{t=s+1}^{b-1}B^{b-1-t}K r_t
   +\sum_{t=s}^{b-1}B^{b-1-t}f_t.
 \tag{3}
\]
This includes the first defect at \(s\), the full intermediate defect with the displayed sign, and both rank-one forcing streams. If a terminal coordinate is negative over the late window, its bulk \(r_t\) vanishes there. That does not make \(\langle K r_t,v\rangle\) vanish.

## A spectral window only for the homogeneous contribution

On the complexification of the real counting space write \(e^{i\alpha}\) for the eigenvalues of \(U\), \(-\pi<\alpha\le\pi\). Let \(\mathsf P_\omega\) denote projection onto \(|\alpha|\le\omega\). Since \(|(1+e^{i\alpha})/2|=|\cos(\alpha/2)|\), for \(0<\omega\le1\),
\[
 \|B^L(I-\mathsf P_\omega)\|\le \exp(-L\omega^2/8).
\]
For \(L\asymp T\) and \(s\asymp T\), the known late speed \(\|\delta_s\|\ll T^{-1/4}\) permits discarding just this homogeneous high-angle term at \(o(T^{-3/4})\), by taking \(L\omega^2\ge 8\log T\). The slow spectral response at angle \(O(\sqrt{\log T/T})\), and all three signed forcing terms in (3), remain. Changing to the normal operator is an exact decomposition with these corrections, rather than a monotonicity estimate or a termwise approximation.

A generic error price for any intermediate vector is \(\|(B-I)B^h\|\ll(h+1)^{-1/2}\): on each modal angle put \(u=\sin^2(\alpha/2)\); the multiplier in norm is \(\sqrt{u}(1-u)^{h/2}\). The spectrum gives an exponential extra factor away from the slow angles at sufficiently large \(h\), but the last few steps cannot be ignored by that reasoning. A prime decision would couple the actual slow weight and the signed forcing with (1), improve the needed regime, or exclude a proposed truncation in a precisely specified scope. This draft gives the identities and the homogeneous cut only. It proves neither subcritical full forcing nor the outgoing prime inequality.
