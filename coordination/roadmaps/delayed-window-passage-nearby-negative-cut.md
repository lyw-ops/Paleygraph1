# Deleting exterior activation with nearby negative occupation

The centered exterior test permits a time-dependent cut on its genuine positive activations. At the natural endpoint height, the localized early and late sources can be restricted to coordinates whose negative activation is small at every nearby charged time. The two ends allow different lag lengths. The local debit, bulk mean, and original credited receiver are preserved. The deductions await independent review.

## A restrained lag-loss estimate at the source time

Use the [fixed exterior split](delayed-window-passage-fixed-exterior-split.md#normalizing-the-individual-times) and the [localized debit test](delayed-window-passage-localized-debit.md#removing-the-marked-and-constant-sources-before-the-spatial-split), with \(R=T^{1/4}\), \(q=(b-a)/\sqrt n\asymp T^{-1/2}\), and critical energy \(\mathcal M=O(R^2)\). The actual charged times are \(\mathcal I=\{a+1,\ldots,r\}\). Let \(I\subseteq\mathcal I\) be an interval of \(H_I\) source times. For a lag length \(L\) and a threshold \(\lambda>0\), define the bulk cut at each \(t\in I\) by
\[
E_t=\{i\ne 0:\ \max_{|j|\le L,\ t+j\in\mathcal I}V_{t+j}(i)>\lambda\}.
\]
Let \(s_0\) be a lower bound on the earlier time of every such pair, and let \(\gamma=\sup_{s_0\le t\le r}\|v_t\|^2\), where \(v_t=z_{t+1}-z_t\).

For fixed signed \(j\), the source times for which both \(t\) and \(t+j\) are present form an interval. The nonnegative [same-floor switching loss](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows) at coordinate \(i\) is
\[
Q_{t,t+j,i}=2(U_t(i)V_{t+j}(i)+V_t(i)U_{t+j}(i))-4w_i .
\]
The norm difference of the two states telescopes on this interval. At its first pair the squared difference is at most \(j^2\gamma\) by the velocity bound and Cauchy–Schwarz over the \(|j|\) steps. Thus
\[
\sum_{t,t+j\ {\rm present}}\sum_i Q_{t,t+j,i}\le j^2\gamma .
\]
In applying \(2U_t V_{t+j}\le Q_{t,t+j}+4w\), keep the floor term only where \(V_{t+j}>\lambda\) off the mark. This set has \(O(R^2/\lambda^2)\) sites, by \(\|V_s\|=O(R)\). With \(w_i=\tau/n\) there and \(\tau=1/T\), a union bound over the lags gives
\[
\boxed{\quad
\sum_{t\in I}\|\mathbf1_{E_t}U_t\|_1
\ll \frac{1}{\lambda}
\left(L^3\gamma+
      \frac{H_I(L+1)\tau R^2}{n\lambda^2}\right).
\quad}                                                         \tag{1}
\]
The \(L^3\) term is zero at \(L=0\). Using \(R^2/\lambda^2\) for the charged floor coordinates matters when summing a growing family of lags.

There is also an average form. Define \(E_t\) by the average of the same available \(V_{t+j}\) exceeding \(\lambda\), with \(L\le |\mathcal I|/2\). Its size is \(O(R^2/\lambda^2)\) by Minkowski. Each \(t\) has at least \(L+1\) available times. Divide the lag-loss sum by this lower bound and use the floor only on \(E_t\). This gives
\[
\sum_{t\in I}\|\mathbf1_{E_t}U_t\|_1
\ll \frac{1}{\lambda}
\left(L^2\gamma+
      \frac{H_I\tau R^2}{n\lambda^2}\right).
                                                               \tag{2}
\]
These estimates use the actual positive-floor orbit at both times.

## Applying the cut to the centered localized transport

Write the actual source before the fixed spatial cuts as
\[
\widetilde C=C_*-\beta C-\bar L_{\rm bulk}\mathbf1_{i\ne0},\qquad
C_*=\sum_{t\in I_*} w_tU_t,\quad 0\le w_t\le1 ,
\]
with \(|I_*|=O(T/\kappa)\), \(\beta=O(1/\kappa)\), and \(\kappa\to\infty\). Each source is off the mark after the subtraction; the cuts in (1) only affect bulk coordinates. Apply (1) separately to \(C_*\) and \(C\), using \(L_*,L_C\) respectively. Apply the replacement only inside the transported term \(K\) of the exterior comparisons. Keep the complete centered local debit and the full uniform bulk correction. For either exterior direction, and for their sum, the error costs at most
\[
O\!\left(\frac{\|W\|_1}{\sqrt n}
 \left(\sum_{t\in I_*}w_t\|\mathbf1_{E_t^*}U_t\|_1
                +\beta\sum_{t\in\mathcal I}\|\mathbf1_{E_t^C}U_t\|_1
 \right)\right)
                                                               \tag{3}
\]
by flatness of \(K\). Here \(\|W\|_1/\sqrt n=O(1)\). No new choice of spatial split is needed for this bound.

For the late growth interval and \(L_*=o(T)\), all paired times are after \(2T\) for sufficiently large primes, so \(\gamma_*=O(T^{-1/2})\). For the early decline interval or the full window, use \(\gamma=O(T^{-1/4})\) since all times are after \(a\). Both speed bounds are from the [delayed-window velocity estimate](delayed-window-passage-blocks.md#maximal-velocity-on-the-delayed-window).

For example take the following maximal-lag cuts:
\[
L_*=\begin{cases}
\lfloor T^{1/8}\rfloor &\text{late growth},\\
\lfloor T^{1/16}\rfloor &\text{early decline},
\end{cases}
\qquad L_C=\lfloor T^{1/12}\rfloor,\qquad
\lambda=\theta q,\quad
\theta=\max\{T^{-1/64},\kappa^{-1/2}\}.
\]
Then
\[
L_*^3\gamma_*=O(T^{-1/16}),\qquad
\beta L_C^3\gamma_C=O(\kappa^{-1}).
\]
Each floor numerator in (1), even using the unweighted full length \(O(T)\), is \(O(T^{-3/2}(L+1)\theta^{-2})=o(\theta)\) at these lags. The velocity numerators above are also \(o(\theta)\). Since \(1/q\asymp R^2\), (3) is \(o(R^2)\). Thus a critical exterior comparison survives with genuine positive activations supported only on time-coordinate pairs where every negative activation in the indicated nearby window is at most \(o(q)\).

With the average cut (2), the same \(\theta\) allows \(L_*=\lfloor T^{2/9}\rfloor\) at the late endpoint and \(L_*=\lfloor T^{1/9}\rfloor\) at the early endpoint, and \(L_C=\lfloor T^{1/8}\rfloor\) for the full-window subtraction. In this case the condition on each retained pair is a bound on the nearby mean.

The lag can also grow with the source time. On each dyadic time interval starting at \(b_0\ge a\), intersected with the relevant source interval, take
\[
\begin{array}{c|cc}
 & \text{localized term} & \text{full-window subtraction}\\ \hline
\text{maximum cut} & \lfloor b_0^{1/6}T^{-1/96}\rfloor
                    & \lfloor b_0^{1/6}T^{-1/96}\kappa^{1/3}\rfloor\\
\text{average cut} & \lfloor b_0^{1/4}T^{-1/96}\rfloor
                    & \lfloor b_0^{1/4}T^{-1/96}\kappa^{1/2}\rfloor .
\end{array}
\]
All lags are \(o(b_0)\), so use \(\gamma=O(b_0^{-1/2})\). In (1) the velocity numerator is \(O(T^{-1/32})\) per dyadic interval, including the factor \(\beta\) for the full-window subtraction. In (2) it is \(O(T^{-1/48})\). The sum over \(O(\log(2+T))\) intervals is \(o(T^{-1/64})\). The sum of the floor numerators is also \(o(T^{-1/64})\) at \(\lambda=T^{-1/64}q\), since the total interval lengths are \(O(T)\) and every lag is \(O(T^{1/2})\). This gives the adaptive cuts at that threshold for every \(\kappa\to\infty\) in the stated range. The gain comes from charging each lag to the speed at the start of its own interval.

The remaining prime-uniform estimate is the signed comparison between this pruned exterior transport and the complete centered debit. The high-credit branch, low-credit net displacement, and later ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-nearby-negative-cut-check.py) streams the original positive-floor states and verifies the lag-loss telescopes and both deletion budgets. It applies the maximum and average cuts to the localized source and its full-window subtraction, verifies the flat-kernel error bound on the same complementary cuts, and uses the original debit in both scores. The floating-point comparisons cover six primes through \(1000033\) and both orientations of two square orders. They use fixed lag choices and finite height factors.

In the narrower run at \(p=100049\), the decline maximum cut removed about \(54.58\) units of local first mass and \(272.83\) from the unscaled full-window source. The observed exterior error after subtracting the scaled full-window row was about \(4.73\times10^{-5}\), and the average-cut error was about \(1.18\times10^{-5}\). At \(p=1000033\) and threshold \(0.003q\), the decline maximum cut changed the comparison from \(0.00102077\) to \(0.00102620\), while leaving the debit fixed.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-nearby-negative-cut-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-nearby-negative-cut-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 --distance-factor 3 \
  --height-factor .003 --localized-lag 5 --reference-lag 4 --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-nearby-negative-cut-check.py --height-factor .003 --primes 1000033
~~~
