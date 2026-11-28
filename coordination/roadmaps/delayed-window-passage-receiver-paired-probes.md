# Paired probes and the receiver switching debit

The synchronized receiver test can use one moving probe for both endpoints. Its favorable local debit requires a directional switching loss on the original receiver. If that loss is small, a single exterior pairing of the aligned positive-source difference carries the signed margin. A second choice of probe always gives an exterior contrast and identifies where the endpoint probes differ. These deductions await independent review.

## A common probe for the aligned displacement

Use the [actual receiver-growth comparison](delayed-window-passage-receiver-growth.md#a-current-negative-probe-on-the-receiver), including the original positive floor \(\tau=1/T\), fixed receiver \(f\le B_\eta\), \(R=T^{1/4}\), \(\|f\|_1=\beta T\), and \(\langle f,V_v-V_u\rangle\gg R^2\). The comparison lag \(H=v-u=o(T)\) satisfies \(H\gg R^2\). On the actual starts define \(X_s=V_{s+H}-V_s\). Use the one-sided dyadic starts, ray direction \(\sigma\), and triangular weights \(w_j(t)\) of the [synchronized loss test](delayed-window-passage-receiver-synchronized-loss.md#triangular-weights-on-the-actual-comparison-lag). Their supports are contained in one interval \(I\) of length \(O(H)\), with \(t,t+H\) charged and \(\sup_t\sum_j w_j(t)=O(1)\). Write \(J_*=O(\log(2+H/\sqrt T))\) for the number of scales, and \(J_0\) for the spatial constant projection.

Fix small \(\theta>0\). Let \(\psi(y)=0\) for \(y\le\theta\), rise linearly to one at \(2\theta\), and stay one thereafter. Let \(\varphi\) be the odd primitive from zero of \(\psi(|x|)\). Then \(|\varphi(x)-x|\le2\theta\), and \(\varphi'\) is \(1/\theta\)-Lipschitz. Put
\[
 Z_s=\sum_{i:f_i>0} f_i^2\varphi(X_s(i)/f_i),\qquad
 p_t(i)=f_i\psi(|X_t(i)|/f_i),
\]
with zero probes off the support. The finest average of \(Z_s\) is within \(O(R\sqrt{L_0}+\theta R^2)\) of \(\langle f,X_u\rangle\) by lag contraction. The coarsest average is \(O(R^2 H/L_{J_*}+\theta R^2)\) by cancellation of the overlapping intervals in the signed linear average. With the same choices of the shortest and longest lengths as in the synchronized loss test, the sum of successive differences of these scalar averages is \(\gg R^2\).

Taylor expansion at the current aligned row gives \(Z_t-Z_{t-1}=\langle p_t,X_t-X_{t-1}\rangle+O_\theta(\|X_t-X_{t-1}\|^2)\). The sum of absolute weighted errors over the scales is \(O_\theta(\sqrt H)=o(R^2)\). Indeed the weights have bounded overlap and the usual speed bound \(\|v_t\|^2\ll(t+1)^{-1/2}\) applies on both translated intervals, each of length \(O(H)\). The exact sector identity is
\[
 X_t-X_{t-1}=P_-(U_{t+H}-U_t)
             +P_+(\nabla v_{t+H}-\nabla v_t)+J_0(X_t-X_{t-1}).
\]
The last two terms cost \(O(R H^{1/4})=o(R^2)\) over the scales. For a consecutive interval of length \(O(H)\) beginning at age \(s_0\ge H\), the one-lag budget and Cauchy–Schwarz give \(O(\sqrt H(s_0+1)^{-1/4})=O(H^{1/4})\) for the sum of the norms of \(\nabla v_t\) and the first differences of normalized mass. For an interval beginning before \(H\), the same estimate on absolute-time dyadic intervals sums to \(O(H^{1/4})\). This proves the common-probe lower bound
\[
 -\sigma\sum_{j,t}w_j(t)\langle p_t,P_-\Delta_H U_t\rangle\gg R^2 .
 \tag{1}
\]
This construction uses the positive-floor history in both the probe and its aligned source.

## Exterior transport and a directional switching alternative

Partition the receiver support into a bounded number of sets \(G\) of arbitrarily small fixed full-credit mass relative to \(T\), as in the [receiver-growth exterior split](delayed-window-passage-receiver-growth.md#fixing-the-exterior-before-transporting). Restrict each probe to one piece. In the transported term delete the same piece \(G\) from both inputs, at total cost \(O(\epsilon R^2)\) over all pieces and scales if the cap is \(\epsilon T\). Use the flat-kernel bound, bounded overlap of the weights and the full credit \(C_i=\sum_{a<t<b}U_t(i)\). Write \(A_{t,G}^-\) for \(U_t\) off \(G\) and the mark with \(V_{t+H}\le\lambda\), and \(A_{t,G}^+\) for \(U_{t+H}\) off \(G\) and the mark with \(V_t\le\lambda\).

For the positive-floor lag loss let \(\mathcal D=\|z_{\min I+H}-z_{\min I}\|^2-\|z_{\max I+1+H}-z_{\max I+1}\|^2\). The off-root loss is \(q_{t,H}(i)=2(U_t(i)V_{t+H}(i)+U_{t+H}(i)V_t(i)-2\tau/n)\). The sum of absolute transport errors from the synchronized height cut is at most
\[
 O\!\left(\frac{\beta}{\sqrt T}\left(
             \frac{\mathcal D}{\lambda}+\frac{H\tau R^2}{n\lambda^3}\right)\right).
 \tag{2}
\]
The first term uses the lag loss and the second charges the bulk floor only where one endpoint height exceeds \(\lambda\), at most \(O(R^2/\lambda^2)\) sites per time. The weights have bounded overlap. One may use \(\lambda=\max(T^{-3/4},C_1\beta\mathcal D/T)\) for sufficiently large fixed \(C_1\), so (2) costs an arbitrarily small fixed fraction of (1). The mass and marked differences are subcritical by exactly the lag-loss bounds of the synchronized loss test. Those bounds only use the unchanged unit marked floor, the constant projection identity, and \(\|z_t\|=O(R)\), so they apply to the positive floor as well.

On a bulk coordinate with \(p_t(i)>0\), the difference \(\Delta_H U_t(i)\) has sign opposite to \(X_t(i)\), since \(U_t(i)V_t(i)=\tau/n\). Thus the favorable local term in \(-\sigma\langle p_t,\Delta_H U_t\rangle\) is supported on \(\sigma X_t(i)>\theta f_i\). On this set
\[
 -\sigma p_t(i)\Delta_H U_t(i)
 \le \theta^{-1}|X_t(i)|\,|\Delta_H U_t(i)|
 \le\theta^{-1} Q_\sigma(t,i),
 \tag{3}
\]
where \(Q_+(t,i)=U_t(i)V_{t+H}(i)-\tau/n\) and \(Q_-(t,i)=U_{t+H}(i)V_t(i)-\tau/n\). For the second inequality use \(|X_t\Delta_H U_t|=q_{t,H}/2\). Of the two cross products, the one selected by the sign of \(X_t\) is at least \(\tau/n\), while the other is at most \(\tau/n\).

It follows from (1)–(3) that there are two possibilities. A single scale and piece have the pure common-probe exterior contrast
\[
 \sigma\sum_t w_j(t)
    \langle \mathbf1_Gp_t,K(A_{t,G}^+-A_{t,G}^-)\rangle\gg R^2/J_* .
 \tag{4}
\]
Or the favorable local sum over the scales is \(\gg R^2\). In that case the original receiver has directional switching \(\sum_{t,i:\,\sigma X_t(i)>\theta f_i,\,f_i>0}Q_\sigma(t,i)\gg R^2\). It also has \(\sum_i f_i C_I^\sigma(i)\gg R^2\), where \(C_I^+=\sum_{t\in I}U_t\) and \(C_I^-=\sum_{t\in I}U_{t+H}\). These are consequences of the same favorable local sum, using (3) or \(p_t\le f\) and the sign of \(\Delta_H U_t\), respectively. In particular \(\mathcal D=o(R^2)\) ensures (4) and makes the synchronized height in (2) equal to \(o(T^{-1/2})\).

For a late comparison one can choose the backward ray. On any collection of its scales with \(b-v+2\max L_j\le W\le T\), the favorable local sum costs \(O(W+W\tau |\operatorname{supp}f|/n)\). Indeed it is bounded by a constant times \(\sum_{b-W\le t<b}\langle f,U_t\rangle\). On coordinates where \(V_t\ge f/2\) use the bulk floor, and elsewhere use \(f\le2\max_{b-W\le t\le b}|V_t-V_b|\) since \(f\le V_b\). The counting norm of this maximum is \(O(W/R)\) by late speed and the original credit on the receiver has norm \(O(R)\). This is subcritical for \(W=o(\sqrt T)\), and is a small fixed fraction for a sufficiently small fixed multiple of \(\sqrt T\). If the signed lower bound (1) is carried by such a collection, the same error budgets give (4) there.

## A paired exterior contrast with two matched probes

The same scalar averaging argument can use \(\Psi(V_{s+H})-\Psi(V_s)\), where \(\Psi(V)=\sum_i f_i^2\int_0^{V(i)/f_i}\psi(x)\,dx\) on the support of \(f\). This still approximates \(\langle f,X_s\rangle\) uniformly to \(O(\theta R^2)\). Its current probes are \(p_t^+=f\psi(V_{t+H}/f)\) and \(p_t^-=f\psi(V_t/f)\). Each local term now uses its own endpoint, so it is at most \(H\tau|\operatorname{supp}f|/(\theta n)=o(R^2)\) over all scales. Mass and marked terms are subcritical separately on the two intervals by the energy telescope, which gives \(\sum_t g_t^2=O(H+R^2)\) there, and the marked recursion as in the receiver-growth test. The same synchronized and fixed exterior cuts give, on some scale and piece,
\[
 \sigma\sum_t w_j(t)\Big(\langle\mathbf1_Gp_t^+,K A_{t,G}^+\rangle
                        -\langle\mathbf1_Gp_t^-,K A_{t,G}^-\rangle\Big)
 \gg R^2/J_* .
 \tag{5}
\]
Subtract the common probe \(\min(p_t^+,p_t^-)\) from each endpoint probe. The common part of (5) is a pure pairing of the synchronized source difference on sites negative at both endpoints. The two remaining probes are supported where the smaller negative activation is below \(2\theta f\), and are bounded by \(\min(f,|X_t|/\theta)\). Thus a bound for the common part of (5) would leave only transport to receiver sites with a near-zero endpoint, in this precise relative sense. The prime-uniform upper bounds for (4), (5), and the directional switching alternative remain open, as does the first credited tail.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-paired-probes-check.py) evolves the original positive-floor orbit. It checks the sector identity and triangular sum in both time directions, the pointwise bound (3), the removed mass with its floor charge, and the decomposition of the matched probes. The three settings at \(p=997,12553,100049\) give a maximum sector residual below \(3.0\times10^{-16}\) and triangular and matched decomposition residuals below \(4\times10^{-18}\). The last setting gives a nonzero difference-probe contribution of about \(-2.72\times10^{-5}\) on the early pair \((7,20)\) at \(p=100049\). These are finite floating-point identity and deletion checks with chosen thresholds. The asymptotic argument uses a sufficiently small fixed \(\theta\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-paired-probes-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-paired-probes-check.py --primes 997 12553 100049 \
  --theta .06 --height-factor .003 --block 2 --credit-cap 1
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-paired-probes-check.py --primes 997 12553 100049 \
  --theta 1 --height-factor .003 --block 2 --credit-cap 1
~~~
