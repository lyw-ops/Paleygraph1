# The anchored negative endpoint test detects the receiver scaling

Keep the genuine R295 zero-start cold and warm paths \(x,y\), original \(v\ge0\) and receiver \(S\), the original interval \(I=[l,m)\) with \(l=a_0+1\), and the warm restart \(u_l=x_l\). Let \(w_s=C_F(u_s)\), \(c_s=C_F(y_s)\), \(E\) be the off-mark complement of \(S\), and \(Q\) the centered negative sector of \(K\). Write \(Q_*\) for the orthogonal projector onto the part of \(\operatorname{ran}Q\) vanishing at the mark. For an array, restriction to a set is extended by zero unless specified otherwise. Retain the original signed score and prime limsup at fixed sufficiently large \(M\). [Original price and masks](../../research/gpt-independent-audit-295.md#reviewed-family-and-original-comparison) · [Construction being tested](round-296-warm-restart-receiver-contact-obstruction.md#restore-every-actual-off-mark-first-mass-at-subscale-contact-cost)

## Uniform redistribution has a bounded anchored negative moment

Use any receiver deletion \(d_s\) with \(0\le d_s\le\mathbf1_S w_s\), and keep the restarted mark. Redistribute by a scalar exterior factor \(1+\tau_s\) at each clock, where \(\tau_s=(\sum_{i\ne0}(c_{si}-w_{si})+\sum_i d_{si})/\sum_E w_{si}\) restores the original warm off-mark first mass. This includes the earlier row scaling. The same bounds give \(\|\tau\|_{\ell^2(I)}=O_\eta(N^{-1})\), and hence \(\|\tau\|_\infty=O_\eta(N^{-1})\). In particular this estimate does not require that the deletion be constant across the clocks.

The negative step identity is \(Q_*w_s=-Q_*(u_{s+1}-u_s)\). The true warm speed \(\|y_{s+1}-y_s\|\ll (1+s)^{-1/4}\) gives \(\sum_I\|y_{s+1}-y_s\|^2=O(N^2)\). The difference of the restarted and true velocities has squared sum \(O(N^{-2})\) by the exact restart loss. Thus \(\sum_I\|u_{s+1}-u_s\|^2=O(N^2)\), and
\[
 \left\|Q_*\sum_s\tau_sw_s\right\|\le\|\tau\|_2
          \left(\sum_s\|u_{s+1}-u_s\|^2\right)^{1/2}=O_\eta(1).
\]
The marked restriction is killed by \(Q_*\). For the receiver part, \(\|\sum_I\mathbf1_S c_s\|\le\|x_b\|=O(N)\) by the original hinge and all its nonnegative prices. Since the array is nonnegative and \(\sup_I\|w_s-c_s\|=O(N^{-1})\),
\[
 \left\|\sum_s\tau_s\mathbf1_S w_s\right\|
 \le \|\tau\|_\infty\left\|\sum_s\mathbf1_S c_s\right\|
      +\|\tau\|_2\Big(\sum_s\|w_s-c_s\|^2\Big)^{1/2}=O_\eta(1).
\]
Consequently \(\|Q_*\sum_s\tau_s\mathbf1_E w_s\|=O_\eta(1)\). The same estimates hold with an arbitrary prefix of \(I\) used in the sums and the original \(\tau\) unchanged. [Audited warm speed](../../research/gpt-independent-audit-294.md) · [Exact restart loss](round-296-warm-bank-chronological-price-support.md#restart-on-the-warm-floor-to-obtain-a-contact-budget-without-boxes)

## A price drop with a Gram gap fails the actual endpoint test

Write \(d=\sum_I d_s\) and \(z_s=w_s-d_s+\tau_s\mathbf1_Ew_s\). The actual negative moment on \(I\) is \(Q_*(y_l-y_m)\); the corresponding restarted moment differs by \(O(N^{-1})\) since both endpoint differences are \(O(N^{-1})\). Thus the exact moment discrepancy of the array is
\[
 Q_*\sum_I z_s-Q_*(y_l-y_m)=-Q_*d+O_\eta(1)                            \tag{1}
\]
in counting norm. In particular \(\|Q_*d\|\le O_\eta(1)\) is necessary for this construction to pass the actual moment. The same necessary condition holds for all cumulative removals if all prefix moments are imposed.

Let \(A_S=I_S^*Q_* I_S\), where \(I_S\) embeds receiver vectors. If \(A_S\ge\alpha I\) for some fixed \(\alpha>0\), then \(\|Q_*d\|\ge\sqrt\alpha\|d\|\ge\sqrt\alpha\langle v,d\rangle\). A price drop \(\langle v,d\rangle\ge cN\) therefore fails (1) by order \(N\). A sufficient gap criterion uses only the physical receiver cardinality. With \(j_*=\mathbf1/\sqrt n\), \(q_0=Qe_0\), and \(J=j_*j_*^*\),
\[
 A_S=\frac{I_S^*I_S-K_{SS}-J_{SS}}2-\frac{(q_0)_S(q_0)_S^*}{(q_0)_0}.
\]
The off-mark entries of \(q_0\) are \(O(n^{-1/2})\), and \((q_0)_0\ge1/4\) for large primes by the genuine flatness bound. Hence \(\lambda_{\min}(A_S)\ge(1-L_K|S|/\sqrt n)/2-O(|S|/n)\). For example \(L_K|S|\le(1-\gamma)\sqrt n\) with fixed \(\gamma>0\) suffices.

For general original receivers there is still an explicit bounded-dimensional condition. The Frobenius norm of \(I-2A_S\) on the receiver is \(O_\eta(1)\), by \(|S|\ll_\eta\sqrt n\) and flatness, including the rank-one terms. For \(0<\delta\le1/4\), the spectral projection \(\Pi_{<\delta}=\mathbf1_{[0,\delta)}(A_S)\) has rank at most \(\|I-2A_S\|_{\rm F}^2/(1-2\delta)^2\). If (1) passes, then \(\|(I-\Pi_{<\delta})d\|=O_\eta(\delta^{-1/2})\). Taking \(\delta=N^{-1}\) at large primes shows that all but \(O_\eta(N^{1/2})\) of any large receiver drop against \(v\) has to pair with its projection onto this bounded-dimensional space. The rank estimate alone does not exclude that projection on genuine qualifying primes.

## The actual price difference requires exterior rearrangement

For the genuine difference, define \(\tau_s^{\rm act}=\sum_{i\in E}(c_{si}-w_{si})/\sum_{i\in E}w_{si}\). Its numerator is the difference of off-mark first masses minus the receiver-summed difference. The earlier mean estimate and \(\|\mathbf1_S(c_s-w_s)\|_1=O_\eta(\sqrt T)\) imply \(\|\tau^{\rm act}\|_2=O_\eta(N^{-1})\). Set
\[
 R_E=\sum_{s\in I}\mathbf1_E\big(c_s-(1+\tau_s^{\rm act})w_s\big),\qquad
 d^{\rm act}=\sum_{s\in I}\mathbf1_S(w_s-c_s).
\]
Each exterior summand of \(R_E\) has zero first mass. The anchored moment, including the mark annihilation, gives \(Q_*d^{\rm act}=Q_*R_E+O_\eta(1)\) using the bounded redistribution above. On the Gram-gap subclass the centered negative probe \(\psi=Q_*I_S A_S^{-1}v|_S\) has receiver restriction exactly \(v\) and norm at most \(\alpha^{-1/2}\). Thus the actual signed restart price change satisfies
\[
 \boxed{\displaystyle\langle v,d^{\rm act}\rangle=\langle\psi,R_E\rangle
                    +O_\eta(\alpha^{-1/2}).}                         \tag{2}
\]
Equation (2) leaves a signed pairing with a zero-first-mass exterior rearrangement, which can be studied independently of the scalar mass redistribution. A subscale one-sided estimate of this pairing would pay the restart receiver error on that subclass. The original selected corrections, the exceptional-prime Gram term and the complete restarted score still enter the first gate. No claim that the gap subclass contains cofinally many qualifying primes is used.

The flat entries of \(Q_*\) between \(E\) and \(S\) give \(\|\psi|_E\|_\infty\ll \alpha^{-1}\sqrt{|S|/n}=O_\eta(\alpha^{-1}N^{-3})\), using \(\|A_S^{-1}v\|_1\le\sqrt{|S|}/\alpha\). In particular \(\|R_E\|_1=o_M(T)\) on a fixed-gap subclass would suffice, since \(T=N^4\). Conversely a fixed positive \(N\)-scale restart price drop there requires at least order \(T\) in the first norm of the cumulative exterior rearrangement. This criterion is on the cumulative signed field after removing the physical mass change at every clock.

## Finite replay

The 1024-bit Arb replay uses the same genuine receivers and row-scaling arrays as the previous control at \(p=97,2069\). The negative moment of the proportional exterior compensation has norm about \(0.003005\) and \(0.001778\) respectively. The corresponding defects from the actual anchored negative endpoint moment have norms about \(0.22327\) and \(0.19443\). The replay also solves the receiver Gram system and checks the signed identity behind (2) with the full finite restoration, including the actual restart-endpoint difference. The probes test these two finite receivers. The uniform gap and exterior price estimates remain separate from the finite computations. [Replay script](round-296-warm-restart-anchored-negative-endpoint-check.py)
