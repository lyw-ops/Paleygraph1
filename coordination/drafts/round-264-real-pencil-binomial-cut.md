# A real spatial cut for the central binomial response

Unreviewed starting calculation for R264. Keep the genuine prime inputs, exact debit \(Z\), signed drift \(E_v\), and all activity terms of [R263](../checkpoints/round-263.md). In formulas below work on \(P\mathbb R^n\) with \(P=I-J\), smooth terminal root slope and binary bulk slopes \(M_b\), \(S=PM_bP\), \(C=KS\), \(A=(I+C)/2\), \(u=\delta_{3T}\) and \(w=Pv\). Here \(K\) is a symmetric orthogonal involution on the centered space. The exact outgoing comparison after a proved activity payment is \(-m\langle A^Tu,w\rangle\le Z+E_v+o(T^{1/4})\).

## Two-sided localization for the actual centered power

Put \(D=I-C\), \(L=K-S\), and let \(\Lambda=KD^2=LKL=K-2S+SKS\). This is a real self-adjoint pencil, and \(D^2=K\Lambda\), \((D^*)^2=\Lambda K\). For \(r\ge0\), binomial summation of \((I-C)A^r\) gives
\[
 \|DA^r\|\le2\max_j 2^{-r}\binom rj\ll(r+1)^{-1/2}.
\]
Indeed the first differences of the unimodal binomial coefficients, including both endpoint coefficients, have that total variation. Splitting \(A^T\) into two comparable powers yields \(\|D^2A^T\|\ll T^{-1}\). These are contraction bounds for the actual \(C\).

For \(\tau>0\), let \(E_\tau=\mathbf1_{[-\tau,\tau]}(\Lambda)\). The high part of the input lies in the range of \(D^2\):
\[
 (I-KE_\tau K)u=D^2\big(\Lambda^{-1}(I-E_\tau)Ku\big).
\]
The high part of the output lies in the range of its adjoint:
\[
 (I-E_\tau)w=(D^*)^2\big(K\Lambda^{-1}(I-E_\tau)w\big).
\]
The inverses here are only on the high spectral space, with norm at most \(\tau^{-1}\). Apply the derivative bound on each side and contract the retained orthogonal projections. This gives the exact error estimate
\[
 \left|\langle A^Tu,w\rangle-
   \langle A^T KE_\tau K u,E_\tau w\rangle\right|
 \ll \frac{\|u\|\|w\|}{T\tau}.
 \tag{1}
\]
With the actual late speed \(\|u\|\ll T^{-1/4}\), take \(\tau=T^{-1/2}\log(2+T)\). After multiplying by \(m\asymp T\) the error is \(O(T^{1/4}/\log(2+T))\). This localizes to a low subspace of a real self-adjoint operator built from the true terminal slope, on both sides, while the power in between is still the actual centered midpoint. It works even if \(C\) is nonnormal. It does not replace \(A^T\) by a projection, commute \(A\) with \(E_\tau\), or use the binary rotation spectrum as a spectrum of \(A\).

## Relation to the terminal binary sign blocks

For comparison only, extend \(K\) to \(Q=K+J\) and let \(D_b\) be the full terminal binary diagonal with plus at the marked root. On the full space set \(\Lambda_0=Q-2D_b+D_bQD_b\). It is block diagonal for the two assigned phase sets:
\[
 (\Lambda_0)_{++}=2(Q_{++}-I_{++})\preceq0,\qquad
 (\Lambda_0)_{--}=2(Q_{--}+I_{--})\succeq0 .
\]
Extend the actual \(\Lambda=K-2S+SKS\) by zero on the constants. Since \(S-D_b\) has rank at most three (two from centering, one from the mark) and \(K-Q\) has rank one, \(\Lambda-\Lambda_0\) has bounded rank. For example, expanding the last product gives a rank bound of eleven for the total difference. Counting bounds from interlacing concern the dimensions only. They do not transfer the low projector on \(u\) or \(w\), its signed pairing, or the debit. This exact comparison can be used to seek a sharper localized prime estimate or a concrete obstruction to weighting the binary low modes as if they were the genuine ones.

On the R263 paid-endpoint-activity subclass, (1) gives the equivalent signed residual with \( -m\langle A^T K E_\tau K\delta_{3T},E_\tau Pv\rangle\) in place of the complete central binomial response. Without the activity premise, retain the exact \(-m\langle Y_0+Y_{\rm bulk},v\rangle\) too. The threshold, original warm occupation, prefix and \(E_v\) are unchanged. No uniform bound for the localized prime pairing follows from (1). The earlier positive-resolvent calculation gives a different sufficient localization, in a harmonic density, and remains pending audit.
