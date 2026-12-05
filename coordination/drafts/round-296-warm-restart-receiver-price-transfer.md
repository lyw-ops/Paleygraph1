# Reduce the warm restart price error to its positive sector

Keep the genuine R295 cold and warm paths \(x,y\), \(I=[l,m)=[a_0+1,b-\lfloor a_0/G\rfloor)\), original receiver \(v\) normalized in counting norm, and the genuine warm floor \(F\) with a unit mark. Restart the same warm update at \(u_l=x_l\). Write \(c_s=C_F(y_s)\), \(w_s=C_F(u_s)\), \(e_s=y_s-u_s\), and \(\Delta e_s=e_{s+1}-e_s\). Use \(P,Q,J\) for the centered positive sector, centered negative sector, and constant sector. The restart loss gives
\[
 \sup_s\|e_s\|=O(N^{-1}),\qquad
 \sum_{s\in I}\big(\|\Delta e_s\|^2+2|\mu_s^y-\mu_s^u|^2+2\mathcal D_s\big)
       =\|e_l\|^2-\|e_m\|^2=O(N^{-2}),
\]
where \(\mathcal D_s=\sum_i F_i(c_{si}-w_{si})^2/(c_{si}w_{si})\). The bound starts with \(\|e_l\|^2\le 2l(n-1)/(nT)\) on the two original zero-start paths. No restriction to a divisor-gap subfamily is used. [Same-floor restart identity](round-296-warm-bank-chronological-price-support.md#restart-on-the-warm-floor-to-obtain-a-contact-budget-without-boxes) · [Original hinge and windows](../../research/gpt-independent-audit-295.md)

## Remove the negative sector and the constant part of the original receiver price

The exact linear phase identities on both warm paths give
\[
 P(c_s-w_s)=Pe_{s+1},\qquad Q(c_s-w_s)=-Q\Delta e_s,\qquad
 J(c_s-w_s)=(\mu_s^y-\mu_s^u)j_*.
\]
The negative-sector price \(\langle Qv,\sum_I(c_s-w_s)\rangle=\langle Qv,e_l-e_m\rangle\) has absolute size \(O(N^{-1})\). For the constant sector, the original \(r_i=-x_b(i)\) satisfies \(r_i>\theta\) on the support of \(v\), where \(\theta=\eta(b-a_0)/\sqrt n\), so
\[
 0\le\langle j_*,v\rangle=\frac{\|v\|_1}{\sqrt n}
 \le \frac{\langle r,v\rangle}{\theta\sqrt n}
 \le \frac{\|x_b\|}{\eta(b-a_0)}=O_\eta(N/T).
\]
The squared mean loss above bounds \(\sum_I|\mu_s^y-\mu_s^u|=O(\sqrt T/N)=O(N)\), so the signed constant-sector price error is \(O_\eta(N^{-2})\). In particular,
\[
 \boxed{\displaystyle \sum_{s\in I}\langle v,w_s-c_s\rangle
          =-\sum_{s\in I}\langle Pv,e_{s+1}\rangle+O_\eta(N^{-1}).}       \tag{1}
\]
This uses the same receiver at each clock. The original strict-gate price is recovered by the previously paid conversion to the full occupation on \(I\); apply that conversion once. [Original strict-gate conversion](round-296-warm-bank-joint-warm-price-support.md#bound-the-exterior-and-the-original-receiver-price-with-one-support-function)

## Keep the timed selected masks in the signed contrast

In the joined comparison write \(p_s=\sum_\nu\vartheta_{\nu,s}p_\nu\in\operatorname{ran}Q\) and
\[
 b_s=\sum_\nu\vartheta_{\nu,s}\mathbf1_{F_\nu}(g_*-p_\nu),\qquad
 h_s=g_*-p_s-b_s-v,
\]
with \(g_*,p_\nu\in\operatorname{ran}Q\) and the actual selected sites. The constant probe \(g_*\) has the same telescoping estimate as \(Qv\), at \(O_M(N^{-1})\). Since the summed taper weights are at most one and \(\sum_\nu m_\nu\|p_\nu\|^2=o_M(T)\),
\[
 \left|\sum_s\langle p_s,c_s-w_s\rangle\right|
      \le \left(\sum_s\|p_s\|^2\right)^{1/2}
                   \left(\sum_s\|\Delta e_s\|^2\right)^{1/2}=o_M(N).
\]
Each \(F_\nu\) lies in a bounded union of classes of order comparable to \(N^2\), hence \(|F_\nu|/n=O(N^{-2})\). The constant coordinate of \(\mathbf1_{F_\nu}(g_*-p_\nu)\) is at most \(O(N^{-1})(\|g_*\|+\|p_\nu\|)=o_M(1)\) in absolute value, uniformly over blocks by their original norm conditions. Therefore the entire mean contribution from \(b_s\) is also \(o_M(N)\). The exact phases now give the uniform signed transfer
\[
 \boxed{\displaystyle
 \sum_{s\in I}\langle h_s,c_s-w_s\rangle
  =-\sum_{s\in I}\langle P(v+b_s),e_{s+1}\rangle
    +\sum_{s\in I}\langle Qb_s,\Delta e_s\rangle+o_M(N).}                \tag{2}
\]
In particular the unmasked anchored changes contribute only to the remainder displayed here. The selected-site debit remains as in the original score. The positive selected-mask term and its lagged negative partner may still cancel and retain their original signs. The bound \(\sum_\nu m_\nu\|\mathbf1_{F_\nu}g_*\|^2=o_M(T)\) suffices to pay the second term in (2) by Cauchy–Schwarz and the original squared allowances on \(p_\nu\). This additional selected-probe bound is a separate question. [Original tapered coefficients and debit](round-296-warm-bank-joint-warm-price-support.md#fit-the-signed-selected-work-on-the-same-warm-occupation)

## A one-sided receiver certificate using only the restarted occupation

For any \(t>0\) and a physical receiver coordinate \(v_i\ge0\), set \(a=v_iw_{si}\). With \(z=c_{si}/w_{si}>0\),
\[
 a(1-z)-tF_i(z+z^{-1}-2)
   \le (\sqrt{tF_i+a}-\sqrt{tF_i})^2.
\]
Indeed \((a+tF_i)z+tF_i/z\) has minimum \(2\sqrt{(a+tF_i)tF_i}\). This includes \(a=0\) and the marked zero receiver coefficient. Consequently the direction of the price change needed for an upper bound has the alternative test
\[
 \boxed{\displaystyle
 \sum_{s\in I}\langle v,w_s-c_s\rangle
  \le \frac{t}{2}\big(\|e_l\|^2-\|e_m\|^2\big)
       +\sum_{s\in I,i}\big(\sqrt{tF_i+v_iw_{si}}-\sqrt{tF_i}\big)^2.}  \tag{3}
\]
One may use just the known cold–warm start bound for the first term. At \(t=N^3/G\) it costs \(O(N/G)\). Each summand in the second term is at most \(\min\{v_iw_{si},(v_iw_{si})^2/(4tF_i)\}\). Thus it remains to bound a positive sum of restarted receiver prices without the actual warm continuation on \(I\). The certificate is one-sided and can pay the receiver component of (2) while retaining both signs of the selected mask. A uniform signed bound for (2) and the comparison for the restarted full readout remain open. Prime limsups still precede the limit in \(M\).

## Finite replay

The 1024-bit Arb replay verifies the signs in (1) and (2) by checking the full decompositions before their asymptotic errors are bounded. It uses the original receiver at \(p=97,2069\), with auxiliary negative Fourier probes and illustrative tapered selected masks. The positive-sector price error is about \(-0.00102634\) and \(+0.00626102\) respectively, while the signed price error including all three sectors is about \(-0.00815380\) and \(-0.00191631\). The best of nine trial bounds in (3) is about \(0.07254\) and \(0.03983\) respectively. The one-sided certificate is valid in these two controls; its sharpness at decision scale on qualifying primes remains open. [Replay script](round-296-warm-restart-receiver-price-transfer-check.py)
