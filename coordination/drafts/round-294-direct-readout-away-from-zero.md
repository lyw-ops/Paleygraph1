# Direct mark readout where the physical marked slope stays away from zero

Use the original R292 qualifying family and the actual retained state tests, spatial correction, pooled marked comparison and single complete price. Limits take qualifying primes first at each fixed sufficiently large \(M\). This is an independent refinement of the moving mark direction and awaits review. [Moving mark direction](round-293-common-mark-coefficient.md) · [Marked slope variation](round-293-mark-direction-variation.md) · [R293 acceptance](../../research/round-293-acceptance.json)

## Identify the one-step term exactly

Use the *unmodified* marked chord \(d_s=D_s(0,0)\). Set \(p_0=e_0-\mathbf1/n\), \(q_0=Ke_0\), \(a=1-1/n\), and \(c=\langle p_0,q_0\rangle=O(n^{-1/2})\). Use \(p=p_0-(c/a)q_0\), so \(p\perp q_0\), and write
\[
 \zeta_s=q_0-d_sp,\quad \ell_s=\|\zeta_s\|^2=a+d_s^2\|p\|^2,\quad
 \sigma=\langle q_0,\zeta_s\rangle=a,
 \quad \Delta_s=\ell_s-\sigma=d_s^2\|p\|^2.
\]
Use the actual projected bank adjoint of the common-coefficient note, \(\lambda_s=P_s b_s+P_sL_s^*\lambda_{s+1}\), where \(P_s\) is the orthogonal complement projection to this \(\zeta_s\). Set \(Q_s L_s^*\lambda_{s+1}=r_s\zeta_s\), \(Q_s=I-P_s\), and \(v_s=\langle q_0,\lambda_s\rangle\). The original mark intercept is \(\alpha_s\). Orthogonalizing \(p_0\) adds \((c/a)d_s(Kx_s)(0)\) to the state coefficient. Its time norm is \(O(T/\sqrt n)\) by \(\|x_s\|\le\sqrt{2s}\). The same projected loss bounds \(\sum_s r_s^2\), so the signed bank is \(\sum_s\alpha_s(2r_s+v_{s+1})+O_M(1+T^{1/8})\) with the new adjoint.

Put \(t_s=\langle q_0,P_s b_s\rangle\). The adjoint recurrence gives \(\langle q_0,L_s^*\lambda_{s+1}\rangle=v_s-t_s+\sigma r_s\). The identity \(KD_s p_0=d_s q_0-K\mathbf d_s/n\) uses \(\mathbf d_s=\operatorname{diag}D_s\). Apply it to \(2L_s\zeta_s=q_0-d_sp+KD_s q_0-d_sKD_s p\) and use \(\langle q_0,\lambda_{s+1}\rangle=d_{s+1}\langle p,\lambda_{s+1}\rangle\). This gives
\[
 \Delta_s(2r_s+v_{s+1})
  =(2-\sigma)v_{s+1}+2(v_s-v_{s+1})-2t_s
       +(d_{s+1}-d_s)\langle p,\lambda_{s+1}\rangle+E_s,             \tag{1}
\]
where the exact flatness correction is
\[
 E_s=(\ell_s-1-d_s^2)v_{s+1}
       +\frac{d_s}{n}\langle K\mathbf d_s,\lambda_{s+1}\rangle
       +\frac{cd_s}{a}\langle KD_s q_0,\lambda_{s+1}\rangle .
\]
In particular \(|E_s|=O_M(n^{-1/2})\). The original low exact-order support gives \(\sum_s|t_s|=O_M(\sqrt{k\sqrt T/n})\), since \(P_s q_0\) is a bounded linear combination of the two flat directions \(p_0,q_0\). The correction (1) is an algebraic identity before time summation, including the variation of the projector.

## Control the weighted time difference

For \(0<\eta_0\le1/4\), let \(\kappa_s\) be zero when \(|d_s|\le\eta_0\), one when \(|d_s|\ge2\eta_0\), and linear in \(|d_s|\) between. On its support \(\Delta_s\asymp d_s^2\). The function \(d\mapsto\kappa(d)/\Delta(d)\), defined as zero near zero, is bounded by \(O(\eta_0^{-2})\) and Lipschitz with constant \(O(\eta_0^{-3})\).

Write the cold and warm marked heights as \(2\sinh A_s,2\sinh B_s\), and set \(C_s=(A_s+B_s)/2\), \(U_s=(A_s-B_s)/2\). The exact common-floor mark formulas are \(d_s=\tanh C_s\), \(\alpha_s=\cosh U_s/\cosh C_s\). The same-orbit time loss bounds \(\|A_{s+1}-A_s\|_{\ell^2_s}+\|B_{s+1}-B_s\|_{\ell^2_s}=O(1)\), by the marked hyperbolic secant identity. Thus \(\|d_{s+1}-d_s\|_{\ell^2}=O(1)\), \(\|\log\alpha_{s+1}-\log\alpha_s\|_{\ell^2}=O(1)\), and every relative increment of \(\alpha\) is bounded by a constant times its logarithmic increment. [True marked variation](round-293-mark-direction-variation.md)

Put \(A_s^{\rm wt}=\alpha_s\kappa_s/\Delta_s\), set to zero off the support. Summation by parts gives the interior weight \(A_s^{\rm wt}-A_{s-1}^{\rm wt}\) against \(v_s\). After division by \(\alpha_{s-1}\), its \(\ell^2\) norm is \(O(\eta_0^{-3})\) by the preceding Lipschitz bounds. The original marked loss for the projected adjoint gives \(\sum_s\alpha_s^2|v_{s+1}|^2=O_M(1)\). Thus the weighted time difference in (1) has signed total \(O_M(\eta_0^{-3})\), including its two bounded endpoint terms.

For the rotation term, use \(|d_{s+1}|\ge\eta_0/2\) first. Orthogonality expresses \(\langle p,\lambda_{s+1}\rangle=v_{s+1}/d_{s+1}\), and the marked square sum and \(\ell^2\) slope increments bound the absolute sum after weighting by \(O_M(\eta_0^{-3})\). If instead \(|d_{s+1}|<\eta_0/2\) with \(\kappa_s>0\), the jump has magnitude at least \(\eta_0/2\). The sum of its absolute magnitudes on these times is at most \((2/\eta_0)\sum_s|d_{s+1}-d_s|^2=O(\eta_0^{-1})\). The weight \(O_M(\eta_0^{-2})\) therefore gives \(O_M(\eta_0^{-3})\) here too. The explicit flatness and test errors, multiplied by \(\eta_0^{-2}\), are smaller for the choice below.

## A joint comparison with a direct same-time readout on this part

Choose \(\eta_0=T^{-1/12}G\) for all sufficiently large \(T\). Equations (1) and the bounds give the two-sided transfer
\[
 \sum_s \alpha_s\kappa_s(2r_s+v_{s+1})
 =\sum_s\alpha_s\kappa_s\frac{2-\sigma}{\Delta_s}v_{s+1}
       +O_M(N_T/G^3).                                                \tag{2}
\]
On this portion, the bank and the original comparator now read the *same* mark column at the same time. Its combined readout is \(\langle q_0,\kappa_s(2-\sigma)\lambda_{s+1}/\Delta_s+\mathbf1_{s<m}\mu^{\rm cmp}_{s+1}\rangle\). The bank coefficient of \(v_{s+1}\) is positive on its support. The other portion \((1-\kappa_s)(2r_s+v_{s+1})\) is retained with sign. All other errors and payments are the original ones. The direct readout and the remaining near-zero term still need a joint sign estimate against the real shortage. No pointwise sign for the direct readout is asserted.

## Finite replay

The 1024-bit Arb check uses the enlarged \(p=181\) nonzero R292 control and an illustrative \(\eta_0=1/500\). It reconstructs the actual moving adjoint and checks (1) at each of its 20 times. Fourteen times have nonzero \(\kappa_s\), with positive \(\Delta_s\) on all of them after orthogonalization. The away work is \(+0.001237828354236\), while the finite direct readout is \(+0.7836755782781\). The exact summation-by-parts term is \(-1.642068619224\), and the rotation, test and flatness terms complete the signed equality. The comparison deliberately retains these finite terms. It demonstrates the need to account for them before interpreting a sign, and supplies no cofinal estimate. The two equality residuals are enclosed below \(10^{-50}\) in absolute value. [Replay script](round-294-direct-readout-away-from-zero-check.py)
