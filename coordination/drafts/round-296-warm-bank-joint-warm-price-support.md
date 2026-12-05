# Put the adjusted exterior occupation and the original debit on the warm orbit

Use the genuine R295 zero-start cold and warm paths \(x,y\), the original receiver \(S\), and the anchored original negative probe \(g_*=Q_*g\). Take qualifying primes first at sufficiently large fixed \(M\). Let \(I=[a_0+1,m)\), with \(m=b-\lfloor a_0/G\rfloor\), \(G=\log(2+T)\) and \(N=T^{1/4}\). The existing occupation readout is \(W^*=\sum_{s\in I}\langle g_*,C_s^y\rangle+o_M(N)\). Indeed the original receiver and marked terms cost \(O(T)\|g\|_\infty=o_M(N)\) before anchoring, and anchoring costs \(O(N)|g(0)|\) by the negative-sector telescope at the same endpoints. The original price and all marked and Gram terms retain their definitions. [Warm occupation readout](round-296-warm-bank-block-contact-budget.md#use-the-true-warm-occupation-with-the-original-price-still-in-the-score) · [Original signed comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## The actual reciprocal contact pays the probe change on the warm orbit

Use actual late blocks \(B_\nu\subset I\) with lengths \(m_\nu\asymp N\), bounded overlap, and triangular weights \(0\le\vartheta_{\nu,s}\le1\) with sum at most one, zero at both block endpoints and discrete differences bounded by \(C/N\). For \(F_\nu\subset S^c\setminus\{0\}\) inside a fixed number of classes modulo \(q\asymp N^2\), put
\[
 d_\nu(i)=m_\nu^{-1}\sum_{t\in B_\nu}C_t^x(i),\qquad
 c_\nu(i)=m_\nu^{-1}\sum_{s\in B_\nu}\vartheta_{\nu,s}C_s^y(i)
 \quad(i\in F_\nu).
\]
Here \(d_\nu\) is the cold mean on the full block, and \(c_\nu\) uses the actual warm factors on the tapered block. The same-clock and shifted cold--warm contacts on the true late interval give
\[
 \mathcal C=\sum_{\nu}\sum_{s\in B_\nu,\,i\in F_\nu}d_\nu(i)A_s^y(i)
             =O(1).                                                    \tag{1}
\]
Indeed at each fixed time lag \(j=t-s\), sum the nonnegative off-mark products on the late interval. The exact cross-floor loss gives an upper bound \(O(1+j^2/N^2)\), using the actual same-start gap, the initial late cold speed and the warm floor injection. Each pair within the blocks counts at most the overlap multiplicity. Averaging inside the block applies weights \(O(1/N)\) over \(|j|=O(N)\), giving (1). This is the reciprocal orientation of the contact on the selected off-mark sites. [Genuine lag contact and signs](round-296-full-marked-near-time-warm-debit.md#sum-the-genuine-cross-floor-loss-at-every-small-lag) · [Block reciprocal accounting](round-296-warm-bank-averaged-reciprocal-debit.md)

Take real coefficients \(\eta_\nu\) on \(F_\nu\), with the pointwise cap and norm controls
\[
 |\eta_\nu(i)|\le D_T d_\nu(i),\qquad D_T=o_M(N^2),\qquad
 \sup_\nu\|\eta_\nu\|=o_M(N),\qquad
 T^{-1}\sum_\nu m_\nu\|\eta_\nu\|^2=o_M(1).                             \tag{2}
\]
Set \(p_\nu=Q_*I_{F_\nu}\eta_\nu\). The warm orbit obeys the same linear phase identities as the cold one, namely \(Q_-^0 C_s^y=-Q_-^0(y_{s+1}-y_s)\) and \(Q_-^0y_{s+1}=-Q_-^0 A_s^y\). The exact anchored probe correction therefore has the bulk term \(\langle\eta_\nu,A_s^y|_{F_\nu}-A_{s-1}^y|_{F_\nu}\rangle\) and the marked, positive-phase and mean terms as in the cold calculation. Summation by parts and (1) bound the bulk term over all blocks by
\[
 \frac{C}{N}\sum_{\nu,s,i\in F_\nu}|\eta_\nu(i)| A_s^y(i)
                   \le \frac{CD_T}{N}\mathcal C=o_M(N).              \tag{3}
\]
The ordinary warm lag-one loss bounds the summed squares of the velocity and mean changes by \(O(N^{-2})\) from the actual late warm speed. Hence the last norm control in (2) pays those two phase terms at \(o_M(N)\). At the common unit mark the warm scalar has the same logarithmic deficit formula as the cold one. The warm energy budget gives \(\sum_s(\mu_s^y)^2=O(T)\), and the true marked recurrence and flat row give \(\sum_s|y_s(0)|^2=O(T)\). Cauchy--Schwarz applied to the marked logarithmic changes yields total marked negative-factor variation \(O(N)\). Its anchor coefficient is \(O(N^{-1}\|\eta_\nu\|)\) on each block. Its weighted cost is therefore \(O(\sup_\nu\|\eta_\nu\|)=o_M(N)\). These are the same estimates as the cold anchored correction, with (3) supplying the warm bulk bound on the negative factor. [Anchored phase correction and marked formula](round-296-warm-bank-anchored-block-gram-removal.md#the-exact-phase-correction-replaces-first-velocities-by-their-differences) · [Genuine warm lag and speed](../../research/gpt-signed-recent-warm-increments-295.md#a-squared-height-estimate-uniform-in-the-number-of-recent-sites)

Consequently the true warm pairing can use
\[
 \widehat g_s=g_*-\sum_\nu\vartheta_{\nu,s}p_\nu,\qquad
 W^*=\sum_{s\in I}\langle\widehat g_s,C_s^y\rangle+o_M(N).             \tag{4}
\]
The probe is anchored at zero for every time. The reciprocal contact in (1) pays the cost of the probe change. It does not require the selected sites to have small actual warm negative height.

## Fit the signed selected work on the same warm occupation

Let \(h_\nu=I_{F_\nu}^*g_*\), \(G_\nu=I_{F_\nu}^*Q_*I_{F_\nu}\), \(r_\nu=G_\nu c_\nu\), and \(a_\nu=[-\langle h_\nu,c_\nu\rangle]_+\), where \(c_\nu\) is the actual warm block readout above. The box from (2) can be used together with a Euclidean allowance \(L_\nu\) meeting \(\sup_\nu L_\nu=o_M(N)\) and \(T^{-1}\sum_\nu m_\nu L_\nu^2=o_M(1)\). The exact largest compensated amount before imposing no overshoot is
\[
 M_\nu=\max_{\|\eta\|\le L_\nu,\ |\eta_i|\le D_Td_\nu(i)}
                    -\langle\eta,r_\nu\rangle
       =\sum_i|r_\nu(i)|\min\{D_Td_\nu(i),\gamma_\nu|r_\nu(i)|\}.       \tag{5}
\]
Choose the signs of \(\eta\) opposite those of \(r_\nu\). If the caps on its nonzero entries fit the norm bound, use those caps. Otherwise choose the nonnegative scalar \(\gamma_\nu\) that gives squared norm \(L_\nu^2\). This follows by completing the square for a common norm multiplier. If \(M_\nu>0\), scale the maximizing coefficient by \(\min(1,a_\nu/M_\nu)\); otherwise use zero. The remaining selected-site signed contribution is exactly
\[
 \sum_\nu m_\nu[\langle h_\nu,c_\nu\rangle]_+
                     -\sum_\nu m_\nu[a_\nu-M_\nu]_+.                   \tag{6}
\]
Take \(F_\nu\) inside the original negative probe region \(g_i\le0\). Anchoring changes one off-mark entry by \(O(|g(0)|/\sqrt n)\), so the first sum in (6) is \(O(T|g(0)|)=o_M(N)\) by bounded overlap and the actual warm first mass. The second sum remains an exact debit at the original warm sites.

## Bound the exterior and the original receiver price with one support function

Write
\[
 k_s=(1-\sum_\nu\vartheta_{\nu,s})g_*
           +\sum_\nu\vartheta_{\nu,s}\,\mathbf1_{F_\nu^c}(g_*-p_\nu).
\]
This is the exterior-plus-unselected coefficient in (4), extended to all sites with \(k_s(0)=0\). Keep its entries on \(S\); the new projected probe can have nonzero values there. Let \(v\) be the original R295 receiver vector extended by zero and \(\beta\) the genuine strictly gated warm charge. Every gate clock is in \(I\), since the strict time cut is \(s<b-\lfloor\sqrt T/G\rfloor\le m\). The accepted physical estimate on \(S\) gives
\[
 0\le\sum_{s\in I}C_s^y|_S-\beta\le\Omega|_S-\beta,\qquad
 \|\Omega|_S-\beta\|=O_\eta(1+N/G),
\]
where \(\Omega\) uses the full original warm occupation interval. Thus \(V=\langle v,\beta\rangle\) may be included in the linear readout \(\sum_{s,i}(k_s(i)-v_i)C_s^y(i)\) with an explicit \(O_\eta(1+N/G)\) error. No second receiver debit is imposed. [Actual strict warm gates and counting-norm estimate](../../research/gpt-independent-audit-277.md)

The following is a joint upper certificate for this last linear readout. For every off-mark site, keep the true warm \(z_{si}=C_s^y(i)>0\), choose valid positive boxes \([\ell_{si},u_{si}]\), and use its common first mass \(P_s=\sum_{i\ne0}z_{si}\) when available. Let fixed nonnegative combinations of exact lag budgets give
\[
 \sum_{s,i\ne0}(\alpha_{si}z_{si}+f\gamma_{si}/z_{si})\le B,\qquad
 \alpha_{si},\gamma_{si}\ge0,\quad f=1/(nT).
\]
Here use all off-mark sites including \(S\), because the receiver warm price is already in the linear objective. The coefficients are the actual shifted cold negative and positive factors and the caps are from the corresponding exact lag losses. In particular the lag combinations used in (1) are admissible. The same measured contact inequality can be used in this upper certificate after proving the small transfer cost in (3); the latter contributes only its stated additive error. For any real scalars \(\kappa_s\), the certificate is
\[
 \mathcal U=B+\sum_s\kappa_sP_s+
 \sum_{s,i\ne0}\sup_{\ell_{si}\le z\le u_{si}}
       \left((k_s(i)-v_i-\kappa_s-\alpha_{si})z-f\gamma_{si}/z\right).    \tag{7}
\]
This is the separable concave support calculation with the joined price coefficient \(k_s(i)-v_i\). For a nonnegative linear coefficient use the upper endpoint. For a negative coefficient use the clipped square-root maximizer, with the lower endpoint when the reciprocal coefficient vanishes. Positive receiver tests can enter only through \(k_s\); the original \(v_i\) is debited in the same scalar objective on that row. With positive compact boxes and any finite list of the measured convex contact constraints, the infimum over their nonnegative multipliers and the mass multipliers is the exact upper bound for this linear readout under those constraints, by separation of the attainable mass and contact-allowance set. [Original separable reciprocal support](round-296-warm-bank-reciprocal-occupation-dual.md#a-separable-upper-test-with-the-same-occupation-and-both-factors)

For the full first-gate comparison, write \(D_{\rm sep}=B_{\rm mark}-(\Theta+V)\), with \(B_{\rm mark}=\sum_{j\le b}\langle u_j^0,F_j\rangle\) the original bare marked work, including both priced endpoint probes. Equations (4)–(7) give the upper certificate
\[
 W^*+e_J[\tau]+D_{\rm sep}
 \ \le\
 B_{\rm mark}+e_J[\tau]-\Theta+\mathcal U
              -\sum_\nu m_\nu[a_\nu-M_\nu]_+ +o_M(N).
\]
This keeps the sign of the selected debit and charges the original warm price once. An upper bound \(o_M(N)\) on the positive part of this joined certificate still needs an admissible choice of coefficients and bounds on the genuine family. [Bare marked identity and original charges](../../research/gpt-independent-audit-294.md#what-moves-to-m-and-what-pays-for-the-suffix)

## Finite replay

The 1024-bit Arb replay uses the genuine cold and warm orbits at \(p=97\) and \(p=2069\), with auxiliary negative Fourier probes and two overlapping late blocks per prime. It checks the cold--warm lag allowance, the warm phase identity including the marked term, the capped signed fit, and the jointly priced support inequality. At \(p=2069\) the genuine gated receiver debit is about \(4.37964\cdot10^{-5}\), and the auxiliary warm probe correction is about \(1.13824\cdot10^{-6}\). The genuine finite difference between the full receiver occupation and the gated debit is about \(0.183318\); it is restored with its positive sign in the exact finite price check. The illustrative boxes and contact multipliers give an upper bound about \(16.0074\) for the joined linear occupation, against its measured value about \(-0.140294\). The fixture verifies the accounting. Those trial bounds do not decide the first gate. [Replay script](round-296-warm-bank-joint-warm-price-support-check.py)
