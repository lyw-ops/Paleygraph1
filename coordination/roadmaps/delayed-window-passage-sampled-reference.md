# Sampling the late reference as well as the endpoint source

For a fixed probe, a critical high-credit comparison forces a signed contrast between just two actual zero-floor activation rows. One comes from the localized interval and the other from a late reference interval. Selection accounts for the nearby-negative deletions and cancels the marked coordinate exactly. A stratified alternative also controls the projected vector error. The deductions await independent review.

## A marked reference drawn entirely from late times

Work in the [zero-floor high-credit comparison](delayed-window-passage-zero-floor-sampling.md), with \(R=T^{1/4}\), the original positive-floor probe \(W\), and \(h\asymp T/\kappa\) for \(\kappa\to\infty\), \(\kappa=O(\sqrt T)\). Write \(U_t,V_t,z_t,v_t\) in this note for the zero-bulk-floor orbit, with marked floor one. The actual credited receiver and the high-credit mask still use the entire positive-floor window. Let \(I_*\) be the localized interval of \(O(h)\) times and \(C_*=\sum_{t\in I_*}w_tU_t\), with the original weights \(0\le w_t\le1\). The temporally localized argument gives \(s\langle W,P_-C_*\rangle\gg R^2\) for the original polarity \(s\).

Take \(J_*=[\lceil5T/2\rceil,\lfloor7T/2\rfloor]\) among the original charged times, for large \(T\). The critical energy bound and terminal speed give \(g_t=\|U_t\|_1/\sqrt n=O(1)\) for \(t\ge2T\), by the [single-step mass identity](delayed-window-receiver-fourth-moment.md#bounded-terminal-mass-at-critical-energy). The marked recursion gives \(\sup_{t\in J_*}|z_t(0)|=O(1)\), using geometric decay from time \(2T\) and the bound on \(g_t\). Consequently \(U_t(0)\asymp 1\) on \(J_*\). The unscaled genuine reference \(C_J=\sum_{t\in J_*} U_t\) has
\[
C_J(0)\asymp T,\qquad
\|C_J\|_1=O(T\sqrt n),\qquad
\|P_-C_J\|=O(R).
\]
The last assertion is the exact negative-sector telescope on \(J_*\). Thus the root subtraction may use \(C_J\) instead of the full zero-floor reference at \(O(R^2/\kappa)\) pairing cost, since \(C_*(0)=O(h)\). This change concerns the reference in the sign test.

## Two actual times suffice for the signed test

Let \(M_0=C_*(0)\). The endpoint weights in the [localized construction](delayed-window-passage-localized-debit.md#nonnegative-time-weights-near-the-occupied-endpoint) are at least \(1/2\) over a distance interval of length comparable to \(h\) just beyond \(h\). On that interval \(\sum V_t(0)=O(h)\) and \(U_t(0)V_t(0)=1\), so Cauchy–Schwarz gives \(M_0\asymp h\).

For a localized time \(t\), let \(D_t^*\) be the first mass removed from \(U_t\) by the nearby-negative cut. Define \(D_t^J\) on the late reference window in the same way, with height \(T^{-1/64}q\) and maximal lag \(L_J=\lfloor T^{1/6-1/96}\kappa^{1/3}\rfloor\). The lag-loss bound has no bulk floor term. It gives \(\sum w_tD_t^*=o(R^2)\) with the localized cutoffs and
\[
\frac{M_0}{C_J(0)}\sum_{t\in J_*}D_t^J
\ll \kappa^{-1}\frac{L_J^3T^{-1/2}}{T^{-1/64}q}
=O(T^{-1/64}R^2).
\]
Write \(B_W=\|W\|_1\max_{x,y}|K_{xy}|=O(1)\). This pays the absolute transport cost per unit of removed mass even for the two complementary cuts together.

Choose \(\xi\) maximizing the first ratio on times with \(w_t>0\) and \(\zeta\) minimizing the second on \(J_*\):
\[
A_t^*=\frac{s\langle W,P_-U_t\rangle-B_W D_t^*}{U_t(0)},\qquad
A_t^J=\frac{s\langle W,P_-U_t\rangle+B_W D_t^J}{U_t(0)} .
\]
Their averages with weights \(w_tU_t(0)\) and \(U_t(0)\), respectively, give
\[
\begin{aligned}
M_0(A_\xi^*-A_\zeta^J)
&\ge s\langle W,P_-C_*\rangle
      -B_W\sum_t w_tD_t^* \\
&\hspace{5mm}-\frac{M_0}{C_J(0)}
   \left(s\langle W,P_- C_J\rangle+B_W\sum_{t\in J_*}D_t^J\right)
\gg R^2 .
\end{aligned}                                                   \tag{*}
\]
The late term costs \(o(R^2)\) by the telescope and the preceding lag bound. In particular the required normalized one-sided gap \(A_\xi^*-A_\zeta^J\) is \(\gg \kappa/\sqrt T\).

Form the actual two-row contrast
\[
L=M_0\left(\frac{U_\xi}{U_\xi(0)}-\frac{U_\zeta}{U_\zeta(0)}\right),\qquad
\widetilde L=L-\bar L_{\rm bulk}\mathbf1_{i\ne0}.
\]
Its marked coefficient is zero exactly. The instantaneous mass and marked bounds give \(g_t=O(\ell)\) and \(U_t(0)\gg 1/\ell\) on all charged times, for \(\ell=\log(2+T)\). Thus \(|\bar L_{\rm bulk}|\ll h\ell^2/\sqrt n\), and the bulk centering costs \(o(R^2)\) in the projected pairing. For the complementary cut, use the individually bulk-centered, mark-zero rows \(d_t\) defined below. The fixed reflection coloring estimate (5) of the [fixed exterior split](delayed-window-passage-fixed-exterior-split.md#complementary-cuts-and-their-error) gives an error \(O(\ell/T)\) per row simultaneously for all \(t\), since \(\|d_t\|\le \|U_t\|=O(R)\). The sum of the absolute coefficients on \(d_\xi,d_\zeta\) is \(O(h\ell)\), so the total coloring error is \(O(h\ell^2/T)=o(R^2)\).

Prune only the transported rows, at the two selected times. The penalty already included in \((*)\) bounds this cost, so the pruned two-sided exterior comparison for \(\widetilde L\) still has signed value \(\gg R^2\). Its local debit is the complete debit of \(\widetilde L\). A prime-uniform \(o(\kappa/\sqrt T)\) upper bound on the normalized one-sided gap, or on the corresponding pruned two-sided comparison divided by \(M_0\), excludes the high-credit failure. The times are allowed to depend on the fixed probe and polarity. The selection uses scalar inequalities.

There is also an exact scalar-debit version using at most nine rows in total. For the localized sum, preserve the total coefficient, marked coefficient, projected pairing with \(W\), local uncentered pairing with \(W\), and total bulk mass. Minimize the removed first mass subject to these five linear equalities and nonnegative coefficients. The original weights are feasible. An optimizer with the fewest positive coefficients uses at most five: a linear dependence among its equality columns would allow variation in both directions, with zero change in the objective by optimality. Move until a positive coefficient vanishes. For the reference use \(U_t/U_t(0)\), and preserve its total coefficient, projected pairing, local pairing, and bulk mass. The same argument gives at most four rows. This version reproduces the unsampled centered local scalar debit and projected scalar exactly for the late reference construction, and has no larger deletion penalty. The coefficient totals are \(O(h)\) after root matching, since \(U_t(0)\asymp1\) on the reference interval.

## Stratified samples with a projected vector bound

Let \(L_B\) be the length of a block \(B\) of consecutive times. A weighted sample \(m_BU_{\xi_B}\) has \(m_B=\sum_{t\in B}w_t\) and \(\Pr(\xi_B=t)=w_t/m_B\); zero-mass blocks are omitted. By the variance formula in the [localized sampling step](delayed-window-passage-zero-floor-sampling.md#sampling-the-localized-term-without-losing-its-sign), the projected variance on this block is at most
\[
O\!\left(L_B^3\sum_{t,t+1\in B}\|\Delta v_t\|^2\right),
\]
since \(P_-U_t=-P_-v_t\). Independent blocks add their variances.

Fix \(0<\epsilon<1/48\). For the localized sample \(S_*\), intersect dyadic intervals \([b_0,2b_0)\), starting at scales \(b_0\ge a\), with \(I_*\). Within each intersection use blocks of length at most
\[
D_*(b_0)=\lfloor T^{1/6-\epsilon} b_0^{1/6}\rfloor.
\]
Firm nonexpansiveness on that dyadic interval gives \(\sum\|\Delta v_t\|^2=O(b_0^{-1/2})\). Each interval contributes at most \(O(T^{1/2-3\epsilon})\) to the variance. Summing the \(O(\log(2+T))\) intervals gives
\[
\mathbb E\|P_-(S_*-C_*)\|^2=o(R^2).
                                                               \tag{1}
\]
The number of localized rows is
\[
O\!\left(\log(2+T)+T^{-1/6+\epsilon}
                \sum_{t\in I_*}(t+1)^{-1/6}\right).
                                                               \tag{2}
\]
This is \(O(\log(2+T)+T^{-1/6+\epsilon}h^{5/6})\) early and \(O(1+hT^{-1/3+\epsilon})\) late.

Independently partition \(J_*\) into blocks of length at most
\[
D_J=\lfloor T^{1/3-\epsilon}\kappa^{2/3}\rfloor.
\]
In each block sample one time uniformly and assign its activation the block length. Write \(S_J\) for this reference sample. The late lag-one curvature is \(O(T^{-1/2})\) over the entire reference interval, so
\[
\kappa^{-2}\mathbb E\|P_-(S_J-C_J)\|^2
\ll \kappa^{-2}D_J^3T^{-1/2}=O(T^{1/2-3\epsilon}) .
                                                               \tag{3}
\]
There are \(O(1+T^{2/3+\epsilon}\kappa^{-2/3})\) reference rows. Every sample, without a probability estimate, satisfies \(S_J(0)\asymp T\) and \(\|S_J\|_1=O(T\sqrt n)\), by the pointwise late bounds and the exact total of its block weights.

For the localized sample, \(S_*(0)=O(h)\) and \(\|S_*\|_1=O(h\sqrt n)\) with probability tending to one. For each assertion use the corresponding scalar \(U_t(0)\) or \(g_t\). Its mean sum over \(I_*\) is \(O(h)\), and its squared sum is \(O(h)\) by the block mass identity and the marked recursion. The sampling variance is \(O(D_{\max}h)\), where \(D_{\max}=O(T^{1/3-\epsilon})=o(h)\). This follows from \(m_B\le D_{\max}\), by summing the independent block variances.

Set
\[
\beta_{\rm pair}=S_*(0)/S_J(0),\qquad
\widetilde S=S_*-\beta_{\rm pair}S_J-\bar S_{\rm bulk}\mathbf1_{i\ne0},
\]
where \(\bar S_{\rm bulk}\) is the mean of \(S_*-\beta_{\rm pair}S_J\) off the mark. Then \(\beta_{\rm pair}=O(1/\kappa)\), and \(\widetilde S\) has zero mark and zero mean. With probability tending to one (1)–(3) give \(\|P_-(S_*-C_*)\|=o(R)\) and \(\|\beta_{\rm pair}P_- S_J\|=o(R)\). Also \(|\bar S_{\rm bulk}|=O(h/\sqrt n)\), and \(P_-\mathbf1_{i\ne0}=-P_-e_0\). Consequently
\[
\boxed{\quad
s\langle W,P_-\widetilde S\rangle
=s\langle W,P_-C_*\rangle+o(R^2)\gg R^2 .
\quad}                                                         \tag{4}
\]
The entire signed source in (4) is built from the two samples.

## Fixed exterior cuts and a longer negative-occupation test on the reference

For a fixed reflection coloring, use the linear row
\[
d_t=U_t-U_t(0)e_0-
                  \frac{\sum_{i\ne0}U_t(i)}{n-1}\mathbf1_{i\ne0}.
\]
Then \(d_t\) is mean zero with zero mark, and \(\|d_t\|\le\|U_t\|=O(R)\). The individually centered \(d_t\)'s sum to \(\widetilde S\) with the signed sampled coefficients, since their raw marked components cancel in the combination. This allows the [complementary-cut estimate](delayed-window-passage-fixed-exterior-split.md#complementary-cuts-and-their-error) to be fixed before either sample. For these \(d_t\)'s, the sum of the quadratic variances over charged times is \(O(T^{-1})\), and the total absolute diagonal mean is \(O(1)\) by flatness and \(\sum_t\langle W,|d_t|\rangle=O(TR^2)\). One reflection coloring therefore gives a two-cut error \(O(\|b\|_2/\sqrt T+\|b\|_\infty)\) simultaneously for all time coefficients \(b\). In the present combination
\[
\|b\|_2=O(\sqrt{D_{\max}h}+\sqrt{D_JT}/\kappa),\qquad
\|b\|_\infty=O(D_{\max}+D_J/\kappa).
\]
The resulting error is \(o(R^2)\), also if the two samples share some times.

The [nearby-negative cut](delayed-window-passage-nearby-negative-cut.md#a-restrained-lag-loss-estimate-at-the-source-time) can be applied before evaluating the exterior summands. For the localized rows use the same zero-floor cut as in the earlier sampling reduction. For the late reference use height \(\lambda=T^{-1/64}q\) and maximal lag
\[
L_J=\lfloor T^{1/6-1/96}\kappa^{1/3}\rfloor.
\]
Every paired time for \(J_*\) is still in the late velocity range. The lag-loss bound on the unsampled reference has no bulk floor term and gives removed first mass \(O(L_J^3 T^{-1/2}/\lambda)\). After the factor \(O(1/\kappa)\) this is \(O(T^{-1/64}R^2)=o(R^2)\). The sampled removed mass has the same expectation, both in the localized term and in the unscaled reference. Markov and the high-probability bound for \(\beta_{\rm pair}\) give a joint choice retaining both cuts and (4). The local debit of the sampled source and the bulk mean subtraction remain exact in this test.

The remaining estimate is a prime-uniform upper \(o(R^2)\) for the signed exterior comparison on these actual rows. The first delayed tail and the later ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-two-row-contrast-check.py) tests the two-row selection, using the original high-credit probes and zero-floor source times. It verifies the weighted ratio inequality, exact marked and bulk cancellation, and the exterior bound with the original two-row debit retained after pruning. Six primes through \(1000033\) and both orientations of two square orders passed. The stratified vector bounds and the nine-row exact scalar variant are analytical statements.

At \(p=1000033\), the default decline test selected times \(12\) and \(206\). The weighted lower bound was about \(0.00131325\), the selected penalized pairing about \(0.00432109\), and the complementary-cut comparison about \(0.00424991\). With the smaller finite height cutoff and changed probe, the selected times were \(11\) and \(211\) and the nearby-negative cut removed positive mass from the localized row. The finite replays check the inequalities at the chosen cutoffs and do not establish the critical premise.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-two-row-contrast-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-two-row-contrast-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 --distance-factor 3 \
  --height-factor .003 --lag 4 --primes 997 12553 100049 1000033
~~~
