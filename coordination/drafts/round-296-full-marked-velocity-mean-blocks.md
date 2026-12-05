# Cancel the interior marked term and retain signed velocity and mean blocks

Use the original full marked comparison and its mixed boundary loss on the true cross-floor chord. All estimates concern qualifying primes at fixed sufficiently large \(M\) before the outer limit. The same bare lag tests, original clipped-prefix and signed deep price probes, and original \(j^m\) are used. This draft pays the remaining explicit marked term in the mixed loss and awaits independent review. [Mixed boundary formula](round-296-full-marked-mixed-boundary-loss.md) · [Exact cross-floor deficits](../../research/gpt-independent-audit-289.md)

## Cancel the same marked impulse before bounding the mixed loss

Take \(a=a_0\), the early probe \(u\), the price-adjusted late probe \(w\) at \(m=b-q\), and the shortage \(L_m\) from the mixed boundary formula. Let \(u_s=P_{s,a}u\), \(\delta_s=x_{s+1}-x_s\), \(\phi_s^0=\phi^0(x_s)\), and \(\mu_s=j_*^*\phi_s^0/2\). Write \(Z_s\) for the actual marked response starting at \(a\), with \(Z_a=0\) and \(Z_{s+1}=L_sZ_s+\alpha_s q_0\). The exact bilinear midpoint identity gives
\[
 \sum_{s=a}^{m-1}\langle\mathcal D_s Z_s,\mathcal D_su_s\rangle
 =-\langle Z_m,u_m\rangle+\sum_{s=a}^{m-1}\alpha_s\langle q_0,L_su_s\rangle .
\]
When this is subtracted in the mixed boundary formula, \(Z_m\) and the homogeneous prefix \(p_m\) have the same terminal test \(w+u_m\). Their sum is \(F_m\). The forward bulk-error estimate leaves only
\[
 \langle F_m,w+u_m\rangle-L_m+
 \sum_{s=a}^{m-1}\big[
       \langle\mathcal D_s x_s,\mathcal D_su_s\rangle
                    -\alpha_s\langle q_0,L_su_s\rangle\big]
 +O_M(1+N/\sqrt G)                                                     \tag{1}
\]
for the original \(D_{\rm full}\).

Expand the three components of \(\mathcal D_s x_s\) against those of \(u_s\) before bounding the mark. Put \(\chi_s=x_s(0)\), \(d_s=D_s(0,0)\), \(H_s=I-D_s^2\), and \(r_s^{\rm bulk}=r_s\mathbf1_{i\ne0}\). The original affine identity gives
\[
 (I-L_s)x_s=\alpha_s q_0+\tfrac12 K r_s^{\rm bulk}-\delta_s,\qquad
 JD_s x_s=J\phi_s^0-J r_s^{\rm bulk}-2\alpha_s J e_0.
\]
The two marked observations in (1) have difference
\[
 \alpha_s\langle q_0,(I-2L_s)u_s\rangle
             =-\alpha_s d_su_s(0)+\frac{\alpha_s}{\sqrt n}j_*^*D_su_s.
\]
The last summand cancels the mark in \(JD_s x_s\). The diagonal marked observation adds \(H_s(0)\chi_s u_s(0)/2\), leaving the single coefficient
\[
 \gamma_s=\frac{\chi_s-d_s\phi_s^0(0)}2 .
\]
At their common unit floor, write the two actual marked heights as \(2\sinh A_s,2\sinh B_s\). Then \(d_s=\tanh((A_s+B_s)/2)\), and
\[
 \frac{\gamma_s^2}{H_s(0)}
 =\sinh^2((A_s-B_s)/2)=\delta^{\rm cw}_{s0}/16 .
\]
The last equality uses the difference of the squares of the marked heights and their activations in the cross-floor deficit. The full deficit is summable at \(O(1)\), so the homogeneous \(H_s(0)\) loss of \(u_s\) pays \(\sum_s|\gamma_s u_s(0)|=O_M(1)\). The two bulk residual terms and the bulk part of the cold diagonal cost \(O_M(1)\) by the forward mixed-loss estimate. It follows that (1) becomes
\[
 D_{\rm full}=\langle F_m,w+u_m\rangle-L_m
   -\sum_{s=a}^{m-1}\langle\delta_s,u_s-u_{s+1}\rangle
   +\sum_{s=a}^{m-1}\mu_s j_*^*D_su_s
   +O_M(1+N/\sqrt G).                                                  \tag{2}
\]
The Mark coefficients' cancellation uses their actual common floor. Both remaining temporal terms keep their signs. The terminal mismatch in (2) uses the full original price; neither the shortage nor the signed prefix or deep probes are reallocated.

Equivalently, an exact full-space identity before separating the bulk gives the same cancellation. Put \(\gamma_s^{\rm all}=(x_s-D_s\phi_s^0)/2\). Then
\[
 \langle\mathcal D_s x_s,\mathcal D_su_s\rangle
     -\tfrac12\langle Kr_s,L_su_s\rangle
 =-\langle\delta_s,(I-L_s)u_s\rangle+
   \mu_s j_*^*D_su_s+\langle\gamma_s^{\rm all},u_s\rangle .
\]
Indeed \((I-2L_s)=-KD_s\), so the residual terms combine as \(H_s x_s-D_s r_s=x_s-D_s\phi_s^0\), while the two mean terms give \(J(D_s x_s+r_s)=J\phi_s^0\). On the bulk \(\gamma_s^{\rm all}=(\operatorname{sgn}x_s)r_s/2\). The weighted squared bound for \(r_s^{\rm bulk}\), together with the marked calculation above, gives \(\sum_s\|H_s^{-1/2}\gamma_s^{\rm all}\|^2=O(1)\). Replacing the full residual drive in this identity by its marked part costs \(O_M(1)\), by the already proved interference bound for \(L_su_s\) against the weighted bulk residual. This is another route to (2).

## Use the two true time traces only at block resolution

The genuine cold midpoint compares two times with any lag \(j\ge1\). Write \(v_s=x_{s+j}-x_s\). Its exact one-step loss and the constant mode give
\[
 \|v_s\|^2-\|v_{s+1}\|^2
 \ge \|\delta_{s+j}-\delta_s\|^2+2|\mu_{s+j}-\mu_s|^2.                  \tag{3}
\]
In fact the activation difference has norm at most \(\|v_s\|\), and its constant projection has norm \(2|\mu_{s+j}-\mu_s|\). The exact midpoint also contains the squared change of \(v_s\). At a starting time \(D\), decreasing velocities give \(\|v_D\|^2\le j^2\|\delta_D\|^2\ll j^2D^{-1/2}\) for \(D\ge a\). Hence (3) bounds the sum of squared differences of the two traces with that lag on the part of the physical interval beginning at \(D\). [Cold iteration loss and speed](../../research/gpt-independent-audit-276.md)

Partition \([a,m)\) into dyadic slabs \([D,2D)\) starting at \(D=a\) and truncate the last at \(m\). Within a slab take consecutive blocks of length at most
\[
 h_D=\max\left(1,\left\lfloor\frac{ND^{1/4}}{G^{3/2}}\right\rfloor\right)
\]
with all but the last block of that slab having length \(h_D\). For a block \(I=[l_I,r_I)\) define \(\bar\delta_I=(x_{r_I}-x_{l_I})/|I|\) and \(\bar\mu_I=|I|^{-1}\sum_{s\in I}\mu_s\). The two within-block variances are the divided sums of pairwise squared differences. Sum first over lags at fixed block size, and use (3) and the initial loss bound. This gives squared error \(O(h_D^2D^{-1/2})\) on a slab for the two traces together. The one shorter block obeys the same estimate with its own length. Summing over \(O(G)\) slabs gives squared error \(O(N^2/G^2)\). The homogeneous loss of \(u_s\) controls both \(\sum_s\|u_{s+1}-u_s\|^2\) and \(\sum_s|j_*^*D_su_s|^2\) by \(O_M(1)\). Apply Cauchy–Schwarz to the changes in (2). The resulting signed first-gate observable is
\[
 \boxed{\displaystyle
 \langle F_m,w+u_m\rangle-L_m+
  \sum_I\frac{\langle x_{r_I}-x_{l_I},\,u_{r_I}-u_{l_I}\rangle}{|I|}
   +\sum_I\bar\mu_I\sum_{s\in I}j_*^*D_su_s .}                         \tag{4}
\]
It differs from \(D_{\rm full}\) by \(O_M(1+N/\sqrt G)\). The change solely from using the blocks is \(O_M(N/G)\). One may use \(x_b\) in place of \(F_m\) in (4) at additional cost \(O_M(1+N/G)\) by the actual late speed and the bounded bulk error. A uniform upper estimate for the combined signed block covariations, the mean readout and the price-adjusted terminal mismatch remains open.

## Finite replay

The genuine \(p=181\) full marked fixture uses its illustrative lag two. The 1024-bit Arb replay checks the cancellation at each actual interior time, the residual coefficient identity, the exact signed restoration to the original score, and 54 cold lag-loss inequalities. The terminal mismatch after the price is about \(-0.29073165\), the signed velocity term \(+0.00301675\), the signed mean term \(+0.02867214\), and the remaining marked term \(+0.000130681\). Finite block widths two, three and five check the two block identities, including each shorter final block. At width three the signed averaging error is about \(-0.00203836\). The exact equality residuals enclose zero within \(10^{-50}\). [Replay script](round-296-full-marked-velocity-mean-blocks-check.py)
