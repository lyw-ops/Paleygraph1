# The genuine centered freeze and the joint root–mean response

Unreviewed starting calculation for R263. Keep the exact setup and all charges of the [R262 checkpoint](../checkpoints/round-262.md). Use \(m=d-1\), \(l=a+1\), genuine \(x_t\), \(v=g/H\) (zero at \(H=0\)), \(\delta_t=x_{t+1}-x_t\), \(Z=D+C_v+\langle x_l+|x_a|,v\rangle\) and \(E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle\). In particular \(H=-m\langle\delta_b,v\rangle-Z-E_v\) on every visit history. The first-rectangle interpretation retains its own R260–R262 conditions.

Let \(P=I-J\), \(\gamma_b=\phi_b(0)\), \(\varepsilon_b=2/\gamma_b\), and let \(M=M_b\) be the true smooth terminal marked slope and honest terminal binary bulk slopes. Fix the disjoint symbols
\[
 A=\tfrac12(I+KM),\qquad B=\tfrac12(I+(K+J)D_b),\qquad
 F=A-B=\tfrac12\big(K(M-D_b)-JD_b\big),
\]
where \(D_b\) uses positive binary slope at the mark and equals \(M\) off it. The operator \(A\) preserves the centered space and contracts there. The full-space \(B\) is normal and contractive. Let \(r_t=(\phi_t-\phi_b-M(x_t-x_b))/2\) as in R262. Then \(r_b=0\) and the genuine recurrence is \(\delta_{t+1}=A\delta_t+K(r_{t+1}-r_t)\). For \(s=b-L\), the joint root and mean vector in R262 obeys
\[
 \sum_{t=s}^{b-1} B^{b-1-t}F\delta_t
  =(A^L-B^L)\delta_s+
    \sum_{t=s}^{b-1}(A^{b-1-t}-B^{b-1-t})K(r_{t+1}-r_t).
 \tag{1}
\]
This follows by applying the two exact recurrences for \(\delta_b\) and subtracting. Every \(K(r_{t+1}-r_t)\) is centered, so the last vector costs at most \(2\sum_{t=s}^{b-1}\|r_{t+1}-r_t\|\). On the R262 phase-controlled subsequence this cost is \(o(T^{1/4})\) after multiplication by \(m\). With the R262 high-angle bound and its true signed \(E_v\), the proposed joint test thus becomes
\[
 -m\langle A^L\delta_s,v\rangle\le Z+E_v+o(T^{1/4}).
 \tag{2}
\]
There is no inferred smallness of \((A^L-B^L)\delta_s\). In the audited Walsh regime (1) must accommodate a decision-scale difference. The problem in (2) is the actual centered response, including the two rank corrections implicitly.

## Exact combined endpoint and mean with the original debit

For any \(s=b-L\), write \(\xi_s=\delta_s-Kr_s\), \(S_L(A)=\sum_{j=0}^{L-1}A^j\), and \(W_s=\sum_{t=s}^{b-1}A^{b-1-t}Kr_t\). Setting \(\xi_t=\delta_t-Kr_t\) gives \(\xi_{t+1}=A\xi_t+(A-I)Kr_t\). Applying it at \(b\) and summing it over time give
\[
 \delta_b=A^L\xi_s+(A-I)W_s,\qquad
 x_b-x_s=S_L(A)\xi_s+W_s .
 \tag{3}
\]
The second identity uses \(\sum_{j=0}^{h-1}(A-I)A^j=A^h-I\) and restores the sum of \(Kr_t\). The combined root affine identity at the terminal slope has intercept \(\varepsilon_b k\), so \(\xi_s=(A-I)x_s+\varepsilon_b k\). In the full original charged window \(s=l,\ L=m\) this gives the exact primal ledgers
\[
 \begin{aligned}
 H+B_{\mathrm{fr}}+D+C_v&=0,\\
 B_{\mathrm{fr}}
 &=\langle A^m x_l+|x_a|,v\rangle
   +\varepsilon_b\langle S_m(A)k,v\rangle+\langle W_l,v\rangle .
 \end{aligned}
 \tag{4}
\]
The exact drift on a late block is obtained by subtracting \(L\) times the first equation of (3) from the second. The original drift still includes the part outside a late block. Formula (4) keeps all visits and every true warm debit. A signed contribution \(\langle W_l,v\rangle\) is retained. Using a constant marked intercept is part of the exact expansion, not a replacement trajectory.

## A forward–backward price for the marked activity

This concerns only the \(e_0\) component of \(r_t\). On the centered space the adjoint is \(A^*=(I+PMK)/2\). The genuine smooth marked slope has \(1-M(0)^2=\varepsilon_b^2\), and all other slopes have magnitude one. For \(u_h=(A^*)^h Pv\), the midpoint loss therefore gives
\[
 \sum_{h=0}^{L-1}\varepsilon_b^2|\langle k,u_h\rangle|^2\le 2\|Pv\|^2.
\]
It also controls the centered mean loss and squared increments. In the exact centered outgoing activity stream, the marked part can consequently be charged for this fixed terminal at most
\[
 \sqrt2\,\varepsilon_b^{-1}
 \left(\sum_{t=s}^{b-1}|r_{t+1}(0)-r_t(0)|^2\right)^{1/2}.
 \tag{5}
\]
The arbitrary bulk phase component does not share this marked observation bound.

For example, let \(R_s=\max_{s\le t\le b}|x_t(0)-x_b(0)|\). The derivative of the scalar marked activation is Lipschitz, so \(|r_{t+1}(0)-r_t(0)|\ll R_s|\delta_t(0)|\). The consecutive-lag forward loss spends \(\ll\|\delta_s\|^2\) in total marked secant deficit. The exact scalar formula
\[
 \gamma_{t+1}\gamma_t-x_{t+1}(0)x_t(0)-4
 =\frac{4|\delta_t(0)|^2}{\gamma_{t+1}\gamma_t+x_{t+1}(0)x_t(0)+4}
\]
gives \(\sum_{t=s}^{b-1}|\delta_t(0)|^2\ll G^2\|\delta_s\|^2\), with \(G=\log(2+T)\). In particular \(R_s=o(T^{-1/2}/G^2)\) suffices for subcritical multiplied marked activity when \(s\asymp T\). This is a sufficient actual-forward condition, not a proved prime rate.

The centered tangent is a contraction with a rank-two explicit defect. On the centered space \(2K(I-zA)=(2-z)K-z PMP\). The older [static rooted resolvent](../../coordination/roadmaps/delayed-window-frozen-root.md#a-scalar-spatial-condition) treats a different window mean and a chosen frozen reference. That self-adjoint real pencil by itself does not bound the outgoing power or the signed pairings here. A useful next step would control the actual centered response in (2) with the full debit, control a new part of its activity at decision scale, or give a precise obstruction separating a proposed centered shortcut from the real prime test. Equations (1)–(5) alone establish no prime-uniform saving.
