# The joint comparison through the physical cold positive support

Work on the genuine R294 decision family, with the two original zero starts, both lag windows, the actual receiver and all of its warm gates. Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), and \(m=b-q\) with the original lag scale \(q\). Take the qualifying-prime limsup first at each sufficiently large fixed \(M\). This exploratory calculation awaits independent review. [Original gate and warm quotient reduction](../../research/gpt-warm-class-signed-mixing-294.md)

## Keep the common-time tests, change the backward propagation

Let \(f_j\), \(0\le j\le m\), be the sum of the gathered bank tests and the pulled-back bare comparator tests from the common-time comparison. The latter pullback still uses the original cold–warm chord and the original homogeneous suffix of the marked response. The propagated bulk defect in that comparison has norm \(O(1)\) up to \(m\), and gathering the late bank tests costs \(O_M(N/G)\). Thus for the same signed statistic,
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+\sum_{j\le m}\langle f_j,x_j\rangle+O_M(1+N/G),\qquad \sum_{j\le m}\|f_j\|=O_M(1).                         \tag{1}
\]
Here \(V=\sum_i v_i\beta_i\) includes every original row with its timed warm gate. The spatial Gram term \(e_J[\tau]\) is the original one. Through \(m\) we now represent the tested state \(x_j\) using its exact **cold** activation. [Common-time tested state and price](round-294-one-clamped-mark-readout.md) · [Audited return to R287 (7)](../../research/gpt-independent-audit-294.md)

Set \(j_0=\mathbf1/\sqrt n\), \(p_0=e_0-\mathbf1/n\), \(q_0=Ke_0\), \(a=1-1/n\), \(c=K_{00}\), and let \(P\) be the orthogonal projection perpendicular to \(j_0,p_0,q_0\). On the last two directions \(Kp_0=q_0\) and \(Kq_0=p_0\), so \(P\) commutes with \(K\). The Gram matrix has diagonal \(a\) and off-diagonal \(c=O(n^{-1/2})\), with a uniformly bounded inverse for sufficiently large primes. For the centered cold state put
\[
 z_s=Px_s,\qquad x_s-z_s=\gamma_s p_0+\xi_s q_0,\qquad
 \gamma_s=\frac{a\chi_s-cu_s}{a^2-c^2},\quad \xi_s=\frac{au_s-c\chi_s}{a^2-c^2},
\]
where \(\chi_s=x_s(0)\) and \(u_s=(Kx_s)(0)\). In particular \((\gamma_s,\xi_s)\) is unrelated to the receiver coefficients \(\beta_i\). Both observed scalars are \(O(T^{1/8})\) uniformly up to \(m\). For \(\chi_s\) use the flat column and the cold energy identity. For \(u_s\) use the exact recursion
\[
 u_{s+1}=\tfrac12u_s+g_s-\mu_s/\sqrt n,\qquad g_s=\tfrac12\sqrt{\chi_s^2+4},\qquad \mu_s=j_0^*\phi^0(x_s)/2.
\]
Here \(\sum_s\mu_s^2=O(T)\) by the energy telescope from zero. In fact \(\|u-2g\|_{\ell^2(s<m)}=O(1)\). The marked hyperbolic increment estimate gives \(\sum_{t\le s<2t}|g_{s+1}-g_s|^2\ll t^{-1/4}\) on dyadic slabs for \(t\ge1\), so the full squared increment sum is bounded. Subtract \(2g_{s+1}\) in the stable recursion and use the bounded \(\ell^1\) norm of its geometric kernel, with initial difference \(-2\). The Gram formula gives \(\|\xi-u\|_{\ell^2(s<m)}=O(T^{5/8}/\sqrt n)=o(1)\). Consequently projecting the tests in (1) costs \(O_M(T^{1/8})\), and \(\|\xi-2g\|_{\ell^2(s<m)}=O(1)\). [Cold mark trace](round-293-one-mark-trace.md) · [Dyadic amplitude estimate](round-294-clamped-mark-time-localization.md)

## Only the strictly positive cold bulk enters the transfer

Let \(R_s\) be the diagonal indicator of \(i\ne0\) and \(x_s(i)>0\). Put \(D_s^0=-I+2R_s\) and \(L_s^0=(I+KD_s^0)/2\). The genuine cold floor vanishes off mark, so the exact activation is
\[
 \phi^0(x_s)=D_s^0 x_s+(2g_s+\chi_s)e_0.
\]
The mark drive is killed by \(PK e_0=0\). Also \(PKp_0=PKq_0=0\), so the scalar part \(-I\) of \(D_s^0\) contributes no transfer to the projected space. The forward step is exactly
\[
 z_{s+1}=PL_s^0 z_s+PKR_s(\gamma_s p_0+\xi_s q_0).                    \tag{2}
\]
Set \(\lambda_m=Pf_m\), \(\lambda_s=Pf_s+P(L_s^0)^*\lambda_{s+1}\), and \(r_s=\langle R_s q_0,K\lambda_{s+1}\rangle\). For a homogeneous projected backward step starting at \(\lambda\in\operatorname{ran}P\), midpoint contraction and orthogonal projection give
\[
 \|\lambda\|^2-\|P(L_s^0)^*\lambda\|^2
 \ge \|(I-P)(L_s^0)^*\lambda\|^2
 \ge \frac{|\langle R_s q_0,K\lambda\rangle|^2}{a}.
\]
In the last step, \(\langle q_0,(L_s^0)^*\lambda\rangle=\langle R_s q_0,K\lambda\rangle\) because both \(\lambda\) and \(K\lambda\) are perpendicular to \(q_0\). Telescope for every injection and apply the space-time triangle inequality. This gives \(\|r\|_{\ell^2(s<m)}=O_M(1)\). The other term in (2) satisfies \(|\langle R_s p_0,K\lambda_{s+1}\rangle|\le \|\lambda_{s+1}\|/\sqrt n\), since the mark is excluded from \(R_s\). Its absolute work summed over time is \(O_M(T^{9/8}/\sqrt n)=o_M(1)\). Telescoping (2) from the actual zero start, replacing \(\xi_s\) by \(2g_s\) with the loss bound, and using (1) yields
\[
 \boxed{\displaystyle
 S_\sharp[\tau]+D_{m sep}
   =e_J[\tau]-(\Theta+V)
     +\sum_{s<m}2g_s\sum_{\substack{i\ne0\\x_s(i)>0}}(q_0)_i(K\lambda_{s+1})_i
     +O_M(1+N/G+T^{1/8}).}                                         \tag{3}
\]

For every \(s\in[a_0+1,m)\) all original receiver sites satisfy \(x_s(i)\le0\), so their contribution in this joint representation vanishes **exactly**. At a bulk tie the chosen slope is \(-1\) and the cold activation is zero. Equation (3) uses the entire warm price \(\Theta+V\) and the original spatial term. In this interval the sum therefore asks for signed work on the cold positive bulk outside the receiver, coupled to it through the actual tests.

The time estimate for \(g\) applies with this new \(r\) as well. The first \(\lfloor\sqrt T/G^2\rfloor\) times contribute \(O_M(N/G)\) absolutely. Averaging \(2g\) over the same dyadic blocks gives error \(O_M(N/G)\) with \(O(T^{5/8}G)\) block readings. A cut at \(a_0+1\) keeps separate the surviving prefix where the hinge imposes no sign restriction. The first gate still requires a uniform signed upper bound on (3) against its original net price. [Time approximation](round-294-clamped-mark-time-localization.md)

## Finite replay

On the existing enlarged \(p=181\) physical control with \(m=18\), the original receiver has two sites. The cold positive mask excludes both at every tested time \(a_0<s<m\). The projected pairing is \(+0.03916960947735\). It equals the strictly positive-support work \(+0.03914064689650\) with its exact coefficient \(\xi_s\) plus the flat mean transfer \(+0.00002896258084\). The observation square sum is \(0.00006987201609\). Replacing \(\xi_s\) by the activation gives \(+0.04853384844386\), with a signed correction of \(-0.00939320154736\) needed to recover the exact work on this fixture. At 1024-bit Arb precision the checker verifies the physical projected step, backward loss, projection cost and signed equations, with equality residuals enclosed below \(10^{-50}\) in absolute value. The fixture checks the finite algebra and actual support. The uniform error bounds come from the analytic estimates. [Replay script](round-294-joint-positive-cold-support-check.py)
