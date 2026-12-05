# Fixed endpoint moments still permit exterior price increases in the occupation relaxation

Use the genuine cold and warm zero starts, original receiver \(S\), unit mark, and full R287–R295 comparison. Put \(l=a_0+1\), \(E=S^c\setminus\{0\}\), \(H^y=\sum_{l\le s<b}C_s^y\), and \(c^0=H^y|_E\). The warm occupations on the receiver and mark will be kept at their actual values. This calculation tests partial endpoint information in the reciprocal-contact relaxation. It awaits independent review. [Exterior support and actual price](round-296-priced-exterior-reciprocal-support.md#use-the-same-exterior-field-in-the-original-priced-comparison) · [Full signed first gate](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Fix actual moments as well as the reciprocal budget

Let \(q_i=\sqrt{1/(nT)}\sum_{l\le s<b}\sqrt{C_s^x(i)}\) on \(E\) and let \(B\) be the original allowance from the same-clock contact after its mark and priced receiver subtractions. The relaxation imposes
\[
 \sum_{i\in E} q_i^2/c_i\le B,\qquad \mathcal M c=\mathcal M c^0 .
\]
Take the rows of \(\mathcal M\) to be the constant and the restrictions to \(E\) of any real negative-sector tests whose original moments are prescribed. The genuine values for a negative-sector test \(u\) follow from \(\langle u,H^y\rangle=-\langle u,y_b-y_l\rangle\), subtracting its original receiver and mark contributions. In particular one can fix every original negative frequency of exact order at most \(\lfloor\sqrt T\rfloor\), and also the true negative-sector marked readout \(Q_-^0 e_0\). The zero sine components follow by reflection symmetry when the arrays and chosen tests are even.

For \(f=v\) extended by zero from \(S\), take the actual price probe \(p=(I-Q_-^0)I_Sf\) and exterior weight \(w=-p|_E\). Holding the prescribed receiver and mark work fixed, an exterior work change \(\langle w,c-c^0\rangle\) adds the same amount to the relaxed price-adjusted score. No price adjustments are assigned to the new array.

## A moment-preserving ascent direction with an explicit admissible step

Use the strictly positive true exterior mass \(c^0\) as a metric, with \(D=\operatorname{diag}(c^0)\). Discard any dependent moment rows. Write
\[
 u=w-\mathcal M^*(\mathcal M D\mathcal M^*)^{-1}\mathcal M D w,\qquad
 r=D u,\qquad d_-=\|[-u]_+\|_\infty,\qquad
 B_0=\sum_i q_i^2/c_i^0 .
\]
Then \(\mathcal M r=0\) and \(\langle w,r\rangle=\sum_i c_i^0 u_i^2\). For \(t\ge0\), define \(c(t)=c^0+t r\). If \(t d_-<1\), all exterior coordinates remain positive. The contact at this array is at most \(B_0/(1-t d_-)\), so it is feasible whenever \(t d_-\le1-B_0/B\). With the constant row present, \(d_-=0\) means \(u=0\) and the direction gives no change. When an exact contact check is preferred, the identity is
\[
 \sum_i\frac{q_i^2}{c_i(t)}
 =B_0-t\sum_i\frac{q_i^2 u_i}{c_i^0}
          +t^2\sum_i\frac{q_i^2 u_i^2}{c_i^0(1+t u_i)} .
\]
Thus the exterior work increases by the exact amount
\[
                       t\sum_i c_i^0 u_i^2 .                            \tag{1}
\]
An exterior objective in the span of the measured moment rows has \(u=0\) and is already fixed by them. Otherwise strict contact slack gives an explicit positive increase. This construction uses one weighted projection on the specified moment rows.

One may also require an upper bound on all **unmeasured** negative-sector moments together by retaining the independent endpoint norm bound \(\|Q_-^0 H^y\|\le D_*\), for example \(D_*=\|y_b-y_l\|\). Write \(s_0=Q_-^0 H^y\) and \(s_1=Q_-^0 I_E r\), where \(I_E\) is extension by zero. The additional exact condition on the new occupation is the quadratic
\[
 \|s_1\|^2 t^2+2\langle s_0,s_1\rangle t+\|s_0\|^2-D_*^2\le0.            \tag{2}
\]
All terms are obtained from the same unperturbed trace and the explicit direction. Thus a single choice of \(t\) can retain the original mass, selected true endpoint moments, global endpoint norm bound, reciprocal contact and receiver and mark prices.

## The exact measured negative norm can also stay an upper bound

For any exterior test \(g_0\), write \(r(g_0)\) for the same projected direction \(D(g_0-\mathcal M^*(\mathcal M D\mathcal M^*)^{-1}\mathcal M D g_0)\). Let \(e_0'=s_0|_E\) be the exterior part of the actual negative-sector occupation and \(z=r(e_0')\). Define
\[
 A_0=\langle e_0',z\rangle,\qquad
 B_1=\langle w,z\rangle=\langle e_0',r(w)\rangle .
\]
If \(A_0>0\), the direction \(r_\perp=r(w)-(B_1/A_0)z\) has zero first-order effect on the negative norm. Its work \(G_0=\langle w,r_\perp\rangle\) is nonnegative by the weighted projection formula. For \(G_0>0\), choose \(0<\gamma\) so that \(\gamma |B_1|<G_0\). Then \(r_\pm=\pm r_\perp-\gamma z\) give opposite work signs and both decrease the negative norm for sufficiently small positive steps:
\[
 \|s_0+t Q_-^0 I_E r_\pm\|^2-\|s_0\|^2
       =-2t\gamma A_0+t^2\|Q_-^0 I_E r_\pm\|^2 .
\]
Strict contact slack permits strictly positive steps in both directions, bounded explicitly by this quadratic and the coordinatewise multiplicative bound. One can also require equality of the actual negative norm. Take \(t_\pm=2\gamma A_0/\|Q_-^0 I_E r_\pm\|^2\). As \(\gamma\downarrow0\), both steps tend to zero because the limiting tangent has nonzero work against \(w=(Q_-^0 I_S v)|_E\) and hence has nonzero negative projection. Positivity and strict contact slack then permit both steps. If \(A_0=0\), the measured moments force every difference to be orthogonal to \(s_0\). The exact norm cap then fixes the entire negative projection, since its squared norm can only increase by the squared norm of its change. The priced exterior work is fixed as well. If \(A_0>0\) and \(G_0=0\), then for every perturbation \(\delta\) preserving the measured moments its work is \((B_1/A_0)\langle s_0,Q_-^0 I_E\delta\rangle\). A nonnegative ratio in this exceptional case makes the exact norm cap an upper certificate at the unperturbed array.

These are feasibility and lower-work certificates for a relaxation. In particular if the right side of (1) is of decision size under (2), the stated information still permits a decision-size change in the signed comparison. The modified occupation is an algebraic array with the tested endpoint constraints. It is not asserted to be the occupation of an actual warm orbit. A uniform estimate for the real signed comparison still requires control of the remaining endpoint directions or other relations from the true time evolution.

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=389\) and \(p=2069\) trajectories. Their original negative frequency banks through \(\lfloor\sqrt T\rfloor\) both consist of the parity mode. The modified arrays keep the actual mass, parity moment, negative-sector marked readout, the reciprocal-contact allowance and the original receiver and mark occupations. With the endpoint norm upper bound \(D_*=\|y_b-y_l\|\), the \(p=2069\) arrays change the score by \(+0.204741\) and \(-0.229632\) around the actual price-adjusted hinge \(0.210845\). Thus the relaxed scores on this fixture attain opposite signs. With \(\|Q_-^0(y_b-y_l)\|\) fixed to its exact measured value instead, the changes are \(+0.0229936\) and \(-0.0264986\), so both work variations remain possible while both scores are positive. The same exact-norm construction at \(p=389\) gives changes \(+0.0213000\) and \(-0.0270052\). These are interval-verified algebraic arrays using data from the genuine trajectories. [Replay script](round-296-priced-exterior-endpoint-moment-obstruction-check.py)
