# Zero-floor endpoint sources sampled on time blocks

The high-credit comparison survives a joint zero-floor replacement of its local debit and exterior source. The original receiver and output probe continue to use the positive-floor orbit. In the replacement, the localized positive activations can be sampled at one actual time per growing block. The sampled strip retains the nearby-negative cut at subcritical cost. The deductions await independent review.

## A joint zero-floor replacement

Use \(R=T^{1/4}\), the actual charged window \(\mathcal I=\{a+1,\ldots,r\}\), and a critical high-credit probe \(W\) as in the [localized debit test](delayed-window-passage-localized-debit.md). Its endpoint weights \(0\le w_t\le1\) rise and fall once and are supported on an interval \(I_*\) of length \(O(h)\), where \(h\asymp T/\kappa\) and \(\kappa\to\infty\). Use superscripts \(\tau\) and \(0\) for the original positive floor and zero bulk floor, both with the marked floor one and the same zero start. The [cross-floor bound](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) gives
\[
\sup_{t\le b}\big(\|z_t^\tau-z_t^0\|+\|V_t^\tau-V_t^0\|\big)=O(1).
\]
For the activation bound use its scalar Lipschitz estimate and the bulk floor difference \(O(\sqrt\tau)\) in counting norm.

For each floor, \(P_-U_t^\rho=P_-(V_t^\rho-V_{t-1}^\rho)\). Summation by parts against the endpoint weights \(w_t\), extended by zero on both sides, shows
\[
\left\|P_-\sum_t w_t(U_t^\tau-U_t^0)\right\|
\ll \left(\sum_t|w_{t+1}-w_t|\right)\sup_t\|V_t^\tau-V_t^0\|=O(1).
                                                               \tag{1}
\]
The same holds for the complete window weights \(1_{\mathcal I}\). For \(\rho\in\{\tau,0\}\) define \(C^\rho=\sum_{\mathcal I}U_t^\rho\), \(C_*^\rho=\sum w_tU_t^\rho\), and normalize as in the localized test:
\[
\beta^\rho=\frac{C_*^\rho(0)}{C^\rho(0)},\qquad
\widetilde C^\rho=C_*^\rho-\beta^\rho C^\rho
                 -\bar L_{\rm bulk}^\rho\mathbf1_{i\ne0}.
\]
The block mass and marked recursion estimates hold on both orbits, since the cross-floor comparison preserves the critical energy upper bound. They give \(\beta^\rho=O(1/\kappa)\) and \(|\bar L_{\rm bulk}^\rho|=O(h/\sqrt n)\). Also \(\|P_-C^\rho\|=O(R)\) by the window telescope. Therefore
\[
\|P_-(\widetilde C^\tau-\widetilde C^0)\|
\ll 1+R/\kappa+h/\sqrt n=o(R).                                  \tag{2}
\]
In particular the required signed pairing with \(W\) remains \(\gg R^2\) on \(\widetilde C^0\). The two-sided exterior comparison uses the local debit from \(\widetilde C^0\) in this version. Equation (2) bounds the joint change in the signed comparison. The full positive-floor credit still defines the original receiver; it also still determines the high-credit mask. Off the mark, the zero-floor source uses the ordinary positive part \((z_t^0)_+\).

## Sampling the localized term without losing its sign

Normalize each zero-floor charged row independently:
\[
u_t=U_t^0-\frac{U_t^0(0)}{C^0(0)} C^0
    -\mu_t\mathbf1_{i\ne0},
\]
where \(\mu_t\) is its remaining bulk mean. Then \(u_t(0)=0\), \(Ju_t=0\), and \(\widetilde C^0=\sum w_tu_t\). Put \(\gamma=T^{-1/4}\) at the early endpoint and \(\gamma=T^{-1/2}\) at the late endpoint, suppressing absolute constants. The velocity estimates and firm nonexpansiveness give
\[
\sum_{t,t+1\in I_*}\|\Delta v_t^0\|^2\ll\gamma,\qquad
\sum_{t\in\mathcal I}\|v_t^0\|^2\ll R^2 .
\]
The first estimate is the contraction loss for lag one from the start of \(I_*\); the second follows by summing the pointwise squared speed bound. Also \(P_-U_t^0=-P_-v_t^0\). The differences of the marked coefficient are \(O(\|v_t^0\|/T)\) by scalar Lipschitzness and \(C^0(0)\gg T\). The mean differences satisfy \(|\Delta\mu_t|\ll \|v_t^0\|/\sqrt n\), since \(\|C^0\|_1=O(T\sqrt n)\). Using \(\|P_-C^0\|=O(R)\) yields
\[
\sum_{t,t+1\in I_*}\|\Delta P_-u_t\|^2
\ll \gamma+R^4/T^2+R^2/n
\ll\gamma.                                                      \tag{3}
\]

Divide the contiguous interval \(I_*\) into blocks \(B\) of length at most \(D\). In each nonzero block, put \(m_B=\sum_{t\in B}w_t\) and choose one time \(\xi_B\in B\) with probability \(w_t/m_B\), independently across blocks. Define
\[
\widetilde C_{\rm sample}=\sum_B m_B u_{\xi_B}.
\]
The projected sampling error has mean zero. Its variance in counting norm is at most
\[
\begin{aligned}
\mathbb E\|P_-(\widetilde C_{\rm sample}-\widetilde C^0)\|^2
 &=\tfrac12\sum_B\sum_{s,t\in B}
          w_sw_t\|P_-(u_s-u_t)\|^2\\
 &\le \tfrac12 D^3\sum_{t,t+1\in I_*}\|\Delta P_-u_t\|^2
 \ll D^3\gamma .
\end{aligned}                                                   \tag{4}
\]
For each pair in a block apply Cauchy–Schwarz to its consecutive differences, and use \(m_B\le D\). Hence \(D^3\gamma=o(R^2)\) gives \(o(R^2)\) error in the signed pairing with \(W\) with probability tending to one. For instance \(D=\lfloor T^{1/5}\rfloor\) at the early endpoint and \(D=\lfloor T^{1/4}\rfloor\) at the late endpoint work. The localized part then uses \(O(h/D+1)\) genuine activation rows; the full-window reference is still used in the normalizations.

The marked cancellation coefficient of this sample is \(\beta_{\rm sample}=\sum_B m_B U^0_{\xi_B}(0)/C^0(0)\). It has expectation \(O(h/T)\) and variance \(O(Dh/T^2)\). Indeed \(m_B\le D\), \(\sum_{I_*} U_t^0(0)^2=O(h)\) by the squared marked recursion and the block mass identity, and \(C^0(0)\gg T\). Since \(D=o(h)\), \(\beta_{\rm sample}=O(1/\kappa)\) with probability tending to one.

## The exterior comparison and nearby negative occupation

The [complementary reflection split](delayed-window-passage-fixed-exterior-split.md#complementary-cuts-and-their-error) can be fixed before sampling. For the normalized zero-floor \(u_t\), \(\sum_{\mathcal I}\|u_t\|^2=O(TR^2)\), by the same marked-root bound. Thus for one reflection coloring the off-diagonal quadratic deviations have total squared size \(O(T^{-1})\). The total absolute diagonal mean is \(O(1)\): use \(\sum_t|\langle W,|u_t|\rangle|\ll \|W\|TR+T=O(TR^2)\) and the flat factor \(n^{-1/2}\). For sampled weights \(m_B\) supported on the chosen times, \(\sum_B m_B^2\le D\sum_B m_B=O(Dh)\) and \(\sup_B m_B\le D\). The two-cut error is consequently
\[
O(\sqrt{Dh/T}+D)=o(R^2)
\]
for the displayed choices of \(D\). The same coloring works for the nonsampled weights, and it can also be chosen to satisfy the reflection bound on the original positive-floor rows by taking the sum of the two squared-error budgets before selecting it.

Finally the [nearby negative cut](delayed-window-passage-nearby-negative-cut.md#a-restrained-lag-loss-estimate-at-the-source-time) holds on the zero-floor orbit with the bulk floor term exactly zero. Apply it to the raw localized positive rows and the full-window reference. The expected removed first mass in the sampled localized part equals the removed weighted mass in the unsampled part, which is \(o(R^2)\) at the stated lag and height cutoffs. By Markov it is \(o(R^2)\) with probability tending to one, with a suitable deterministic tolerance. The full-window cut costs \(o(R^2)\) after the sampled factor \(O(1/\kappa)\). Thus the same sample can retain the critical sign and both cuts, using flatness to apply the cuts only to the transported part and keeping the complete sampled debit.

The remaining high-credit estimate is on this genuine sampled positive-part source and its corresponding local debit. The zero-floor and time sampling reductions preserve a putative critical failure in this branch. The low-credit net displacement and the later ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-zero-floor-sampling-check.py) evolves both floors from the same zero start and uses the original probes. It checks the cross-floor state bound, the weighted projected telescope, the marked and bulk normalization of the sampled row, and the variance inequality in the fixed scalar pairing. Six primes through \(1000033\) and both orientations of two square orders passed, with projected telescope residuals below \(9\times10^{-15}\). The replay evaluates the comparisons before the optional nearby-negative cut.

At \(p=1000033\), the decline projected pairing was about \(0.00107643\) on the original floor and \(0.00114303\) on the zero bulk floor. The seven sampled rows gave a projected pairing of about \(0.00099282\). At \(p=997\), one finite sample had a positive projected decline value and a negative complementary-cut reading. The finite runs record the observed errors at fixed block widths and coloring seeds. They do not test the asymptotic premise that the pairing is critical.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-zero-floor-sampling-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-zero-floor-sampling-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 --distance-factor 3 \
  --block-width 8 --seed 3 --primes 997 12553 100049
~~~
