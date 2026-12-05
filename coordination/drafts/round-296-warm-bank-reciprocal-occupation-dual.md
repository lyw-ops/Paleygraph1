# The reciprocal warm factor forces a signed off-receiver debit

Use the genuine cold and warm trajectories, the original receiver \(S\), the original retained exact-order probes and the whole first-gate price. Take qualifying primes first at fixed sufficiently large \(M\). This draft retains both orientations of the actual cold–warm contact. It gives a lower bound on the negative part of the off-receiver bank contraction and a separable upper certificate for the signed total. It awaits independent review. [Original block contact and price](round-296-warm-bank-block-contact-budget.md) · [Actual cross-floor lag identity](round-296-full-marked-near-time-warm-debit.md)

## Keep both contact orientations on the physical complement

Let \(I=[a_0+1,m)\), \(R=S^c\setminus\{0\}\), and \(f=1/(nT)\). Write \(c_{si}=C_s^y(i)>0\) on \(I\times R\). The physical warm factors satisfy
\[
 A_s^y(i)c_{si}=f .
\]
The retained negative exact-order probe lifted into physical space is \(g=\sum_e I_e g_e\). The genuine endpoint and occupation telescope already gives
\[
 W^*=\sum_{s\in I,\ i\in R}g_i c_{si}+O_M(1+N/G).
\]
That relation paid the short prefix and projected receiver and mark contributions. The original warm debit stays in the priced first-gate expression. [Same-clock transfer and receiver payment](round-296-warm-bank-block-contact-budget.md#use-the-true-warm-occupation-with-the-original-price-still-in-the-score)

For any integer \(j\) and actual consecutive time interval \(I_j\subseteq I\) with \(0\le s+j<b\), let \(K_j\) be an upper allowance for the summed physical cross-floor contact. It can be obtained from the same-lag squared distance telescope including its known floor injection. Subtract the marked contact excess, and on \(S\) subtract \(\sum_{s\in I_j,i\in S}A_{s+j}^x(i)\beta_{si}\) using the already gated warm summands \(\beta_{si}\le C_s^y(i)\). Any certified nonnegative part of the reciprocal orientation on \(S\) can also be deducted. Call the remaining allowance \(B_j\). The literal cold factors on \(R\) satisfy
\[
 \boxed{\qquad
 \sum_{s\in I_j,\ i\in R}
 \left(A_{s+j}^x(i)c_{si}+\frac{f C_{s+j}^x(i)}{c_{si}}\right)\le B_j .
 \qquad}                                                            \tag{1}
\]
The second term is the actual reciprocal warm factor in the other contact orientation. Its coefficient is the physical cold positive height at the same shifted clock. These inequalities hold for overlapping intervals and use only the original warm debit in the receiver subtraction. For example on a dyadic slab starting at scale \(D\), the full pre-subtraction allowance is \(O(1+j^2D^{-1/2}+D/T)\), by the true warm–cold state gap, cold speed and floor injection. Exact distance and loss data can make \(B_j\) smaller. [Actual contact formula and nonnegative charge](round-296-full-marked-near-time-warm-debit.md#sum-the-genuine-cross-floor-loss-at-every-small-lag)

## Read a mandatory debit against the negative probe

Take any nonnegative coefficients \(\lambda_j\) on selected lag intervals, counting several intervals of the same lag as separate indices. Set
\[
 \alpha_{si}=\sum_{j:s\in I_j}\lambda_j A_{s+j}^x(i),\qquad
 \gamma_{si}=\sum_{j:s\in I_j}\lambda_j C_{s+j}^x(i),\qquad
 B_\lambda=\sum_j\lambda_j B_j .
\]
By (1), \(\sum_{s,i}(\alpha_{si}c_{si}+f\gamma_{si}/c_{si})\le B_\lambda\). On any subset \(E\subseteq I\times R\), Cauchy–Schwarz gives, when \(B_\lambda>0\),
\[
 \boxed{\quad
 \sum_{(s,i)\in E}[-g_i]_+ c_{si}\ \ge\
 \frac{f}{B_\lambda}\left(\sum_{(s,i)\in E}
                  \sqrt{[-g_i]_+\gamma_{si}}\right)^2 .
 \quad}                                                             \tag{2}
\]
The reciprocal factor therefore forces positive warm mass precisely where the signed bank probe is negative and the shifted cold trajectory has positive height. If \(U_+\) is a valid upper bound for \(\sum_{s,i}[g_i]_+c_{si}\), subtract the right side of (2) from \(U_+\). This is a signed bank upper certificate. If \(B_\lambda=0\), the observed positive \(c_{si}\) forces \(\gamma=0\) on the tested interval and the corresponding lower certificate is zero. The full receiver price and the other bank and marked terms enter as originally prescribed.

The orderwise physical probes can be combined in \(g\) before taking \([-g_i]_+\). This charges the negative part of the combined probe at a site once. A finer bound applies (2) separately to disjoint windows with their own budgets. A local \(E\) may be chosen to retain only genuine cold positive visits at sites of negative probe sign.

If \([-g_i]_+\ge\eta_0>0\) on \(E\), the same debit has a certificate which uses only the first two moments \(M_E=\sum_E\gamma_{si}\), \(Q_E=\sum_E\gamma_{si}^2\). Hölder gives \((\sum_E\sqrt{\gamma_{si}})^2\ge M_E^3/Q_E\) when \(Q_E>0\), so (2) pays at least \(f\eta_0 M_E^3/(B_\lambda Q_E)\). This permits a check on a specified negative probe height band using its actual shifted cold positive occupation.

## A separable upper test with the same occupation and both factors

Suppose \(\ell_{si}\le c_{si}\le u_{si}\) are any certified positive box bounds on \(R\), and \(M_s=\sum_{i\in R}c_{si}\) is the true off-receiver first mass, if used. A positive lower bound follows from a height cap \(|y_s(i)|\le Y_{si}\), namely \(\ell_{si}=f/(Y_{si}+\sqrt f)\); the upper bound \(Y_{si}+\sqrt f\) suffices. For any scalar \(\kappa_s\) at each retained time, (1) yields
\[
 \boxed{\begin{aligned}
 \sum_{s,i}g_i c_{si}\le\;&B_\lambda+\sum_s\kappa_s M_s\\
 &+\sum_{s,i}\sup_{\ell_{si}\le z\le u_{si}}
 \left((g_i-\kappa_s-\alpha_{si})z-\frac{f\gamma_{si}}{z}\right).
 \end{aligned}}                                                       \tag{3}
\]
If the masses are omitted choose \(\kappa_s=0\). Each scalar maximum is concave in \(z>0\). For a nonnegative coefficient of \(z\), use \(u_{si}\); otherwise use \(\sqrt{f\gamma_{si}/(\kappa_s+\alpha_{si}-g_i)}\) clipped to the interval. At \(\gamma_{si}=0\) this means the lower endpoint. In particular deleting the reciprocal terms from (3) gives a weaker upper certificate at the same trial multipliers and budget. Conversely the pure block-contact budget follows from (1) by taking the relevant block weights and dropping its nonnegative reciprocal term.

For a closed bound requiring only the upper box values, put \(d_{si}=g_i-\kappa_s-\alpha_{si}\). Bounding the concave scalar maximum over all positive values for \(d_{si}\le0\), and using the upper endpoint for \(d_{si}>0\), gives the upper certificate
\[
 B_\lambda+\sum_s\kappa_sM_s
 +\sum_{d_{si}>0}\left(d_{si}u_{si}-\frac{f\gamma_{si}}{u_{si}}\right)
 -2\sqrt f\sum_{d_{si}\le0}\sqrt{\gamma_{si}(-d_{si})}.
\]
The final debit uses the same multipliers and physical occupations as the positive term. In particular the two contact orientations enter the same inequality without assigning the entire contact allowance to each sign separately.

For positive compact boxes, minimizing (3) over \(\lambda_j\ge0\) and the \(\kappa_s\) is the exact upper bound under these occupation constraints. To see this, form the closed convex set of achievable interval contact allowances and masses together with lower work values. The contact coordinates may be increased, because the pointwise contact function \(\alpha z+f\gamma/z\) is convex. Separate a value strictly above the feasible maximum at the specified budgets and masses. The coefficient of the work coordinate is positive by feasibility at those budgets and masses. After normalization the contact coefficients have the required nonnegative sign in the penalty and the mass coefficients are unrestricted. Maximizing over the physical boxes gives (3). This argument also treats constraints attained on the boundary.

## The surplus above the minimum reciprocal cost controls a signed error

When \(M_s\) is known, set \(Q_s=\sum_i\sqrt{\gamma_{si}}\). On times with \(Q_s>0\), the cold-derived probability \(p_{si}=\sqrt{\gamma_{si}}/Q_s\) minimizes the reciprocal penalty at that mass. For the actual probability \(r_{si}=c_{si}/M_s\) and minimum \(d_s=fQ_s^2/M_s\),
\[
 \sum_i\frac{f\gamma_{si}}{c_{si}}
   =d_s+d_s\sum_i\frac{(p_{si}-r_{si})^2}{r_{si}} .
\]
If \(L_\alpha\) is a lower bound for the linear contact in (1) with the same trial weights, the total weighted squared error is at most \(\mathcal R=B_\lambda-L_\alpha-\sum_{s:Q_s>0}d_s\). In particular for any real constants \(\bar g_s\),
\[
 \left|\sum_{s:Q_s>0}\left(\sum_i g_i c_{si}
                   -M_s\sum_i g_i p_{si}\right)\right|
 \le \left[\mathcal R\sum_{s:Q_s>0}\frac{M_s}{d_s}
                    \sum_i u_{si}(g_i-\bar g_s)^2\right]^{1/2}.            \tag{4}
\]
The proof is one joint Cauchy–Schwarz inequality and the equality of the two first masses. The reference in this test is computed from the observed cold positive trace. Times with zero reciprocal coefficients retain their own original signed contributions. Subcritical error in (4) reduces the remaining work on the tested times to a directly signed cold square-root average with the same physical probe and the same complete price.

The cold term \(A_t^x C_s^y\) can be small on the shallow blocks that survive the previous contact pruning. Formula (2) uses the other orientation there, including clocks with \(C_t^x>0\) and \(A_t^x=0\). The combined certificate against the complete priced first gate still needs a uniform estimate on the qualifying primes. [Original signed comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Finite replay

The 1024-bit Arb replay checks both lag orientations for \(j=-1,0,1\) on the genuine \(p=181\) and \(p=2069\) trajectories. At \(p=2069\), the original priced contact is nonzero at lag zero and lag one. On the enlarged parity probe and auxiliary order-nine probe at \(p=181\), the actual negative contribution has magnitude about \(0.250124\), of which (2) certifies at least \(0.058835\). At the same multiplier \(1/128\), the reciprocal bound improves the one-way bound from about \(-0.0460513\) to about \(-0.0787324\). With the standard finite receiver subtraction, both best tested trial values equal the box-only bound \(-0.0805183\). With the additional, fully observed receiver contact deducted, the reciprocal trials give \(-0.0806113\). The replay also checks the square-root occupation identity and its signed error bound. All these values concern the finite off-receiver occupation term. [Replay script](round-296-warm-bank-reciprocal-occupation-dual-check.py)
