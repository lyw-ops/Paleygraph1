# An exact joint velocity and mean budget from the physical activation average

Use the genuine zero-start cold orbit \(x_{s+1}=G_0(x_s)=(x_s+K\phi^0(x_s))/2\), the original terminal clock \(m=b-q\), \(a=a_0\), and \(N=T^{1/4}\). Write \(\delta_s=x_{s+1}-x_s\), \(E_s=\|x_s\|^2\), and \(\mu_s=j_*^*\phi^0(x_s)/2\). The original warm path, price, terminal comparison and early homogeneous probe enter the application below. Estimates are on the qualifying class at fixed sufficiently large \(M\). This draft awaits independent review. [Original full comparison](round-296-full-marked-velocity-mean-blocks.md) · [Audited physical lag and energy losses](../../research/gpt-independent-audit-276.md)

## Compare with the mean of the actual one-step outputs

For any genuine interval \([l,r)\), let \(d=x_r-x_l\), \(h=r-l\), and set
\[
 w=\frac1h\sum_{s=l}^{r-1}K\phi^0(x_s)
   =\frac1h\sum_{s=l}^{r-1}x_{s+1}+\frac{d}{h}.
\]
This is a single fixed centered vector built from the actual activation average. Let \(v=G_0(w)-w\), \(\mu_w=j_*^*\phi^0(w)/2\), and
\(\Xi_s=\|x_s-w\|^2-\|\phi^0(x_s)-\phi^0(w)\|^2\ge0\).
Comparing each true step with \(G_0(w)\) and retaining the constant-mode loss gives
\[
 \|x_s-w\|^2-\|x_{s+1}-w-v\|^2
   =\|\delta_s-v\|^2+2|\mu_s-\mu_w|^2+\tfrac12\Xi_s .
\]
The definition of \(w\) makes \(\sum_{s=l}^{r-1}(x_{s+1}-w)=-d\). On summing, the linear term \(-2\langle v,d\rangle\) occurs on both sides and cancels. Thus the signed endpoint difference satisfies the exact positive budget
\[
 \boxed{\begin{aligned}
 J_{l,r}&:=\|x_l-w\|^2-\|x_r-w\|^2\\
  &=\sum_{s=l}^{r-1}\|\delta_s\|^2
      +2\sum_{s=l}^{r-1}|\mu_s-\mu_w|^2
      +2h\|G_0(w)-w\|^2+\tfrac12\sum_{s=l}^{r-1}\Xi_s .
 \end{aligned}}                                                     \tag{1}
\]
Here \(\Xi_s\) includes the true marked hyperbolic loss and the off-mark products on opposite signs between \(x_s\) and \(w\). The comparison uses the actual fixed floor at every step. It does not assume that \(w\) is a stationary point.

The same budget is a mean of two actual lag energies with a controlled endpoint term. For \(j=1,\ldots,h\) define
\[
 A_j=\|x_{l+j}-x_l\|^2-\|x_r-x_{r-j}\|^2 .
\]
Each \(A_j\ge0\) by propagation of the same lag under the cold map. Expanding the signed distance difference against the formula for \(w\) yields
\[
 \boxed{\quad J_{l,r}=\frac1h\sum_{j=1}^{h}A_j+\frac{3\|x_r-x_l\|^2}{h}.\quad} \tag{2}
\]
The factor three consists of the \(j=h\) versus \(j=0\) endpoint in the two time averages and the factor two from \(d/h\) in \(w\). In particular the criterion concerns the contraction of the physical lags, without requiring all their amplitudes to be small.

## A single subcritical budget pays both temporal errors

Take an interval \([a,r)\) with \(r=m\), or \(r=m+a\) to cover the extra shifted clocks of the mean-lag test. In either case \(h\asymp T\) and \(E_a+E_r=O(N^2)\) by the original terminal energy and the reviewed late speed. The cold energy identity and the same global squared speed bound give
\[
 \left|\frac1h\sum_{s=a}^{r-1}\mu_s^2-1\right|=O(N^2/h).
\]
Since the physical mean is positive, comparison with its root mean square and (1) show
\[
 \sqrt h\,|\mu_w-1|\ll 1+\sqrt{J_{a,r}},\qquad
 \left(\sum_{s=a}^{r-1}|\mu_s-1|^2\right)^{1/2}
       \ll 1+\sqrt{J_{a,r}} .                                       \tag{3}
\]
The numerical constant term comes from \(N^2/\sqrt h=O(1)\). For \(r=m+a\), the joint lag norm hence gives \(B_T=O(1+J_{a,r})\).

Apply (1) and (3) directly on \([a,m)\) to the original homogeneous probe \(u_s=P_{s,a}u_a\), with \(m_s=j_*^*D_su_s\). Its squared increment and mean-loss budgets are \(O_M(1)\). Both the full original velocity work and the error in replacing \(\sum_s\mu_s m_s\) by \(\sum_s m_s\) are \(O_M(1+\sqrt{J_{a,m}})\). Thus if the signed endpoint budget is \(o(N^2)\), the original first-gate expression is
\[
 D_{\rm full}
 =\langle F_m,w_{\rm late}+u_m\rangle-L_m+\sum_{s=a}^{m-1}m_s+o_M(N), \tag{4}
\]
where \(w_{\rm late}\) denotes the original price-adjusted terminal probe. No temporal homogenization or mean-lag smallness premise is needed in addition to (2) on this branch. Conversely, decision-size kinetic work or time-norm deviations of the true mean force a positive decision-size budget. The known terminal energy only controls the endpoint term in (2). The uniform mean lag-energy drop bound remains open.

## The remaining constant observation is a spatial quantile with an exact centered boundary

Let \(P_s\) keep bulk sites outside the original receiver \(S\) for which both \(|x_b(i)|<G/T\) and \(|x_s(i)|<G/T\). For the coefficient-one defect define
\[
 R_0(i)=\sqrt n\sum_{s=a}^{m-1}\mathbf1_{P_s}(i)(D_s-K)u_s(i).
\]
Before the cut, the centered part of \(\sum_s(D_s-K)u_s\) is exactly \(2K(u_m-u_a)\), with bounded counting norm. The omitted normalized first norm is \(O_M(N/\sqrt G)\) by the same sector Cauchy–Schwarz argument as in the shallow-quantile comparison. For the instantaneous cap use \(|P_s^c|\) bounded by its fixed terminal and receiver counts plus \(2T\sqrt n\,\mu_s/G\), and sum using \(\sum_s\mu_s=O(T)\). It follows that
\[
 \frac1n\sum_i\left|
   \langle F_m,w_{\rm late}+u_m\rangle-L_m+R_0(i)-D_{\rm full}
             \right|
 \ll_M 1+\sqrt{J_{a,m}}+N/\sqrt G .                                  \tag{5}
\]
With a subcritical joint budget, the first gate reduces to a signed upper bound on the displayed local score on any fixed positive-density site set. The original terminal charge remains in that score. Proving its sign and proving the joint budget subcritical are distinct remaining estimates. [Original spatial cut and quantile comparison](round-296-full-marked-shallow-mean-quantile.md)

## Finite replay

The 1024-bit Arb replay checks (1) and (2) on four actual \(p=181\) intervals, including \([a,m)\) and the extended \([a,m+a)\). On \([a,m)\), the budget is about \(0.647906\). Its kinetic term, squared mean term with factor two, stationary residual term and activation loss are about \(0.295606\), \(0.140775\), \(0.139129\) and \(0.072396\). The true original probe has coefficient-one mean sum about \(0.0353285\), and restoring the true physical mean changes it by about \(-0.00670552\). The centered coefficient-one boundary is verified exactly within the interval tolerance.

On the genuine \(p=1{,}032{,}193\) cold trace, a binary64 streaming calculation gives \(J_{a,m}/a\approx0.0599341\), kinetic sum divided by \(a\) about \(0.0172789\), and squared unit mean error divided by \(a\) about \(0.000229578\). This calculation uses the physical kernel and actual \([a,m)\) clocks. It measures the cold budget without testing the full original warm and lag score. [Replay script](round-296-full-marked-physical-average-budget-check.py)
