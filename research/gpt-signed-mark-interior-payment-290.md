# R290 · Interior payment for the signed terminal contrast

Independent investigator report for `signed-mark-interior-payment`, shared obligation `cand:delayed-window-negative-tail`. The reference comparison is (12) in [the R289 marked-work report](gpt-signed-receiver-defect-289.md), in the scope of [the independent audit](gpt-independent-audit-289.md).

## Fixed operands

Fix the two positive parameters \(\eta,\varepsilon\) and the endpoint energy constants \(0<c_*\le C_*\). Use genuine primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\), \(m=b-q\), and counting norms. Cold \(x\) and warm \(y\) are the actual zero-start trajectories for the symmetric Paley kernel, with common unit mark and bulk floors \(0,1/(nT)\). Require \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and the original off-mark hinge \(H\ge\varepsilon N\). Thus \(v=g/H\), where \(g=[-x_b-|x_{a_0}|-\sum_{a_0<s<b}c_s-\theta]_+\) off the mark, \(g(0)=0\), \(c_s=(\phi^w(y_s)+y_s)/2\) and \(\theta=\eta(b-a_0)/\sqrt n\). Every asymptotic assertion takes the qualifying-prime limsup first at sufficiently large fixed \(M\), then \(M\to\infty\).

Write \(S=\operatorname{supp}v\), \(I=[a_0+1,b)\cap\mathbb Z\). Use the inclusive R283 lag blocks \([1,\lfloor q/4\rfloor]\) and \([\lceil3q/4\rceil,q]\), both Schur cuts, mask \(a\), positive-row selector \(\nu\), early mean \(f\), \(t=\nu Kf\), and \(\xi_c=(Q_--P_\Lambda)aKt\) with the full original bank. Write \(e_k=b-k\). The terminal probe \(u_b=N_b l_D\) includes every original depth block and the signed rectangle. Use all rows of the original warm gate, including discarded receivers. Write \(V_s=\sum_i v_i\mathbf1_{\mathcal G}(s,i)[y_s(i)]_+\) and \(V=\sum_sV_s\). The strict time cutoff gives \(V_s=0\) outside \([a_0,m)\) since \(\lfloor\sqrt T/G\rfloor\ge q\). Keep the original cold-depth and forward-mean tests in \(\mathcal G\). [R283 definitions](gpt-signed-priced-donor-pairs-283.md) · [R287 signed test](gpt-signed-high-component-crossings-287.md)

For the R289 cross-floor chords, put \(L_s=(I+K\operatorname{diag}m_s)/2\), where \(m_s=(x_s+y_s)/(\phi^0(x_s)+\phi^w(y_s))\) coordinatewise. Let \(P_{e,l}=L_{e-1}\cdots L_l\) with empty product identity. At \(m\) the one probe is
\[
u=P_{b,m}^*u_b-\mathbb E_h P_{e_k,m}^*\xi_c,\qquad
\lambda_s=P_{m,s}^*u.
\]
Writing \(r_s=\phi^0(x_s)-\operatorname{diag}(m_s)x_s\), its exact interior contraction is
\[
W_{\rm int}=\langle x_m,u\rangle
 -\langle x_{a_0},\lambda_{a_0}\rangle
 -\tfrac12\sum_{a_0\le s<m}\sum_{i\ne0}r_s(i)(K\lambda_{s+1})_i .
\tag{1}
\]
The last term is bounded in absolute value by the audited bounded-probe estimate. The prefix contraction in (1) remains signed throughout.

## The part of the warm price carried by a bounded terminal probe

For \(a_0\le e\le b\), define the forward vector
\[
Z_e=\tfrac12\sum_{a_0\le s<\min(e,m)}
 P_{e,s+1} K e_0\,r_s(0).
\tag{2}
\]
In particular \(Z_b=P_{b,m}Z_m\). No floor-change source enters (2). Pairing (2) with the actual terminal contrast gives the exact equality
\[
 W_{\rm int}=\langle Z_m,u\rangle
 =\langle Z_b,u_b\rangle-\mathbb E_h\langle Z_{e_k},\xi_c\rangle .
\tag{3}
\]
The two propagated legs can cancel. Neither has been bounded separately in (3).

The relevant height on a receiver is the **interior response** \(D_i=[-Z_b(i)]_+\). It can differ from its terminal cold height \(r_i=-x_b(i)\). In fact, if \(t^{\rm pre}=P_{b,a_0}x_{a_0}\), then
\[
 x_b=t^{\rm pre}+Z_b+E_b,\qquad
 \|E_b\|\ll 1+\sqrt q .
\tag{4}
\]
Here \(E_b\) consists exactly of the propagated bulk intercept on \([a_0,b)\) and the marked intercept on \([m,b)\). The uniform bound follows by duality from the audited absolute bulk bound for a unit probe at \(b\) and Cauchy–Schwarz on the \(q\) suffix samples of its marked adjoint. The same argument with terminal time \(m\) has no suffix. Thus (2) includes exactly the subtraction in (1). In particular, using \(-x_b\) as the interior response would omit \(t^{\rm pre}\). The energy bounds give \(\|Z_m\|\ll N\) by (1) in vector form, the lag bound \(\|x_m-x_b\|\le\sqrt{2q}\), and \(\|x_{a_0}\|\le\sqrt{2a_0}\).

Write \(\beta_i=\sum_s\mathbf1_{\mathcal G}(s,i)[y_s(i)]_+\), so \(V=\sum_Sv_i\beta_i\). Consider assigning to a receiver a terminal test \(-h_i\) with \(0\le h_i\le v_i\), requiring its positive work to stay within that row's own warm payment. Within this comparison class, the following choice attains the largest nonnegative work on every row.
\[
 h_i=\begin{cases}
 v_i\min(1,\beta_i/D_i),& i\in S,\ D_i>0,\\
 0,&\text{otherwise},
 \end{cases}\qquad
 P_{\rm match}=\sum_Sv_i\min(D_i,\beta_i),\qquad
 V_{\rm rem}=\sum_Sv_i[\beta_i-D_i]_+ .
\tag{5}
\]
Indeed the achievable interval of nonnegative work on that row, before applying its price cap, is \([0,v_iD_i]\). Thus \(-\langle Z_b,h\rangle=P_{\rm match}\) and \(P_{\rm match}+V_{\rm rem}=V\) exactly, including ties. The maximization and its obstruction apply only to a nonnegative, receiverwise bounded comparison at \(b\). The vector \(h\) is an auxiliary terminal test. The original receiver, selector and warm gate stay frozen. In particular (5) still credits a warm row removed by the displacement or Schur selector.

For the probe \(w=u+P_{b,m}^*h\), the exact remaining interior excess is
\[
 W_{\rm int}-V=\langle Z_m,w\rangle-V_{\rm rem},\qquad
 w=P_{b,m}^*(u_b+h)-\mathbb E_hP_{e_k,m}^*\xi_c .
\tag{6}
\]
The plus sign on \(h\) subtracts work already paid. Applying (1) to \(w\) retains
\(-\langle x_{a_0},\lambda_{a_0}^{m,u}\rangle
 -\langle x_{a_0},P_{b,a_0}^*h\rangle\). Merely making \(P_{\rm match}=V\) would still leave the sign of \(\langle Z_m,w\rangle\) open.

There is a way to locate a shortage in this particular comparison without recomputing the marked impulse. Since \(\|v\|=1\), (4) and the two scalar positive-part contractions give
\[
 \left|V_{\rm rem}-\sum_S v_i[\beta_i-[r_i+t^{\rm pre}_i]_+]_+\right|
 \le\|E_b\| .
\tag{7}
\]
Also \(r_i=g_i+\theta+|x_{a_0}(i)|+\sum_I c_s(i)\) and \(\beta_i\le\sum_I c_s(i)\). Consequently the sum in (7) is at most
\(\sum_S v_i[-t_i^{\rm pre}-|x_{a_0}(i)|-g_i-\theta]_+\).
A decision-size shortage therefore requires sufficiently negative transported prefix on warm-paid rows in aggregate. The same upper bound holds with the sum restricted to \(\beta_i>0\) since all other summands on the left of this bound vanish. For example, on every row with \(t_i^{\rm pre}\ge-|x_{a_0}(i)|-g_i-\theta\) the surrogate in (7) matches the entire charge. Equations (5)–(7) give no lower bound on how much warm payment exists on a qualifying family.

## What a relative dissipation comparison can detect

Let \(H_s(i)=1-m_s(i)^2\) and \(g_s^{\rm mark}=\sqrt{H_s(0)}P_{m,s+1}Ke_0\) for \(a_0\le s<m\). The signed observations of the price-adjusted contrast are \(\langle g_s^{\rm mark},w\rangle\). By R289 (4), for every terminal test \(z\),
\[
 \sum_s|\langle g_s^{\rm mark},z\rangle|^2
 \le 2(\|z\|^2-\|P_{m,a_0}^*z\|^2).
\tag{8}
\]
This quadratic form on \(w\) uses the cross terms between the genuine late probes and the terminal warm comparison. Replacing it by the sum of the three separate losses removes those cross terms. There is a more specific restriction than (8). At the marked site put \(\delta_{s0}=(y_s(0)-x_s(0))^2-(\phi^w(y_s)(0)-\phi^0(x_s)(0))^2\ge0\). The mark intercept is positive, and the marked row of R289 (3) gives
\[
 Z_m=\sum_s \sqrt{1+\delta_{s0}/16}\;g_s^{\rm mark}
     =\sum_s g_s^{\rm mark}+O_{\ell^2(\mathrm{sites})}(1).
\tag{9}
\]
Indeed \(\sum_s\delta_{s0}\le4b/T\), so the time vector of coefficient differences has bounded Euclidean norm, and the transpose of (8) maps it to a bounded spatial vector. Thus only the signed time sum of this **relative** marked trace matters at decision scale. Its positive coefficient in the exact formula gives a one-sided test independent of the precise scalar mark amplitudes.

For comparison, the direct attempt to use a bounded-loss adjoint for the time-distributed warm gate has a quantitative obstruction on the actual trajectories. Put \(d_s=y_s-x_s\), \(b_s(i)=v_i\mathbf1_{\mathcal G}(s,i)(1+m_s(i))/2\), \(\mu_b=0\), \(\mu_s=L_s^*\mu_{s+1}+b_s\) down to time zero. The warm identity R289 (8), the true zero start and the chord source \(\rho_s=4(\text{warm weight}-\text{cold weight})/(\phi^0(x_s)+\phi^w(y_s))\) give
\[
 V=\sum_s\langle b_s,d_s\rangle+O(N^{-1})
  =\tfrac12\sum_{s<b,i\ne0}\rho_s(i)(K\mu_{s+1})_i+O(N^{-1}).
\tag{10}
\]
In (10) the gate stays in \(b_s\) at every time. The floor sources before \(a_0\) also enter. For any homogeneous adjoint \(\ell_s\) of a bounded terminal test, taken as zero after its end with its kernel work supported strictly before that end, (4) of R289 bounds its weighted bulk trace by a constant. This applies in particular to the entire **difference** of late probes, propagated to zero and extended with the original terminal injections. Write its kernel trace as \(k_s^{\rm late}\). Since \(\sum\rho_s(i)^2/H_s(i)\le4b/T\), (10) implies
\[
 V\le \sqrt{b/T}\,
 \bigg(\sum_{s<b,i\ne0} H_s(i)
       |(K\mu_{s+1})_i-k_s^{\rm late}(i)|^2\bigg)^{1/2}+O(1).
\tag{11}
\]
If \(V\ge\kappa N\), that very relative bulk loss is \(\gg_\kappa N^2\) for large primes. A subscale trace norm \(o(N)\) for this difference would force the usable warm payment itself to be \(o(N)\). The first failed step in a small-loss matching argument is to apply homogeneous terminal dissipation to the adjoint **with all the distributed gate injections**. Equation (11) retires that step even in a regime where \(W_{\rm int}\) and \(V\) might both be large and nearly equal. It provides no sign of their difference. Equations (5)–(6) avoid this obstruction by realizing actual warm credit with one bounded terminal probe and accounting for every unmatched row.

## One ranked estimate

Let \(\mathcal K\) be the closed convex cone generated by the vectors \(g_s^{\rm mark}\) in (8), and let \(\mathcal K^\circ=\{z:\langle g_s^{\rm mark},z\rangle\le0\text{ for all }a_0\le s<m\}\). Write \(d_+(w)=\operatorname{dist}(w,\mathcal K^\circ)\) in the counting norm. One sufficient estimate, on the actual contrast in (6), is
\[
 \limsup_{M\to\infty}\limsup_{p\ {\rm qualifying}}
 \frac{[\,\|Z_m\|d_+(w)-V_{\rm rem}\,]_+}{N}=0 .
\tag{12a}
\]
The test depends only on the projection of the difference \(P_{b,m}^*(u_b+h)-\mathbb E_hP_{e_k,m}^*\xi_c\) onto the span of the mark directions. Its dimension is at most \(m-a_0\) in a space of dimension \(n\asymp T^3\). Even within this span, a common component of the two projected probes cancels exactly before the one-sided distance is taken. For any \(z\in\mathcal K^\circ\), (9) in its exact form gives \(\langle Z_m,z\rangle\le0\). Therefore \(\langle Z_m,w\rangle\le\|Z_m\|d_+(w)\). Equivalently \(d_+(w)=\sup_{a\in\mathcal K,\;\|a\|\le1}\langle a,w\rangle\), by orthogonal projection onto a closed convex cone. This uses the norm of the true boundary-subtracted response in (2), without a time-length factor. A certificate can be supplied by exhibiting a single comparison vector with nonpositive marked trace at every interior time and the required distance to \(w\). No cone optimization is required for the implication.

Estimate (12a) is the first missing estimate here. It would prove R289 (12) by (6). It is stronger than the scalar upper test: a different nonnegative combination of the same directions can pair positively with \(w\) even when their actual weighted sum pairs negatively. The one-sided distance can also vanish for a large-norm relative contrast. The loss inequality (8) measures both temporal signs and provides no bound of the required size on this distance against \(V_{\rm rem}\). A failure of (12a) detects an adverse direction in the cone, which need not be the actual drive. No time samples or warm payments are deleted.

## Transfer back to the shared obligation

In the audited R289 joint score, the substitution is finite and signed:
\[
 S_\sharp+W_{\rm pre}+W_{\rm int}-V-\Theta
 = S_\sharp+W_{\rm pre}-\Theta
   -\underbrace{(V_{\rm rem}-\langle Z_m,w\rangle)}_{V-W_{\rm int}} .
\tag{13}
\]
Even if (12a) holds, the *signed* unused credit in (13) must still pay the external combination. The split into matched and remaining warm payment in (5) is internal to the one full \(P_M^*\). The original R287 quantity is \(Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy\). The two crossing signs and quotient sign are unchanged. The R288–289 comparison to its excess has normalized error tending to zero at each sufficiently large fixed \(M\). For the original ordered donors the residual is \(X_\Xi-P_M^*-\mathcal V-2(B'-P_M^*)\) for transferred score \(B'\). Both signed errors \(E_{\rm few},E_{287}\) enter with coefficient \(+2\) in passing to \(Z_{287}\), including the full original slack on discarded rows. Equation (13) adds no transfer error of its own. [R288 audit](gpt-independent-audit-288.md) · [R289 audit](gpt-independent-audit-289.md)

## Evidence and replay

**Exact.** Equations (1)–(13) are analytic identities, bounds or explicitly conditional implications as indicated. The checker verifies the two coordinator/checkpoint pins, the six bound sources and the reused R289 helper. It checks the cap and leftover in (5) in 60 rational substitutions, including a wrong-sign interior response, a zero charge, exact saturation and a partially matched charge.

**Interval.** No new outward interval result is claimed for the contrast, credit or cone. The physical constructors used by the floating checks start from the earlier archived setup.

**Floating.** The checker uses the last reconstructed R289 audit fixture, \(p=181,M=2,T=5\), with the audit's illustrative late lag 2. On \([2,18)\) it finds \(V=0\), \(W_{\rm int}=0.01523687\), original signed prefix \(-0.002573028\), and cone upper bound \(0.083895138\). It compares the forward marked response with the backward contrast, verifies the prefix and bulk decomposition, and fits the 16-column cone in 90-dimensional counting space. The largest reported residual is \(7.41\times10^{-16}\). This fixture distinguishes the geometric bound from the scalar work even at zero warm payment. Here \(u_b=0\) and \(\xi_c\ne0\), so the two nonzero terminal legs occurring in the general formula are covered by the analytic argument.

A separate physical check at \(p=2069,T=11,\eta=1/200\) uses the original R278 receiver and warm gate, with \(q=1\) for the marked interior. Two rows have positive warm charge. It finds \(V=P_{\rm match}=4.379640048\times10^{-5}\), \(V_{\rm rem}=0\) in float64. This checks the sign and magnitude of a nonzero price carried by the terminal comparator. The prescribed early block is empty at this size, so this second calculation measures only (5) and (7). Neither timing gives a qualifying cofinal family or an asymptotic sign. [Physical receiver and gate](gpt-signed-endpoint-shallow-hinge-278.md)

**Model.** To see the first sign lost in (12a), take mark directions \(e_1,e_2\), their sum \(Z=(1,1)\), adjusted probe \(w=(1,-2)\), and zero remaining budget. Then \(\langle Z,w\rangle=-1\), whereas the positive cone projection has norm 1. The cone allows the first direction to be excited separately. This is an exact two-dimensional geometric example only.

From the repository root:

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-290-signed-mark-interior-payment-check.py
pandoc -f markdown+tex_math_single_backslash -t json research/gpt-signed-mark-interior-payment-290.md > /dev/null
shasum -a 256 research/gpt-signed-mark-interior-payment-290.md research/paley-290-signed-mark-interior-payment-check.py
~~~

## Verdict

R289 (12) remains open. Equations (5) and (6) identify exactly how much of the actual gated warm price can be assigned, row by row, to a bounded test of the genuine interior mark response. The propagated signed prefix determines the possible shortage through (7). The direct small-loss approximation of the distributed gate adjoint cannot capture decision-scale warm credit, by (11). The remaining discriminating estimate is (12a) for the actual price-adjusted two-probe contrast. No cofinal bound on its one-sided projection or refutation on qualifying primes has been established. The joint comparison retains the signed credit in (13).
