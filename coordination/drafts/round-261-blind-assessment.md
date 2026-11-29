**R261 proves a conditional reduction on the prime map. The prime joint estimate remains open.** Its new saving is that one cumulative, height-weighted visit budget pays both the discarded receiver columns and the *entire* affine defect propagated from the retained columns. The signed first rectangle survives that payment. R261 also strengthens the earlier Walsh obstruction by evaluating the complete forward lag loss on the same genuine orbit that produces a decision-scale rectangle.

### The inherited test

For fixed \(\eta>0\), write \(\theta=\eta d/\sqrt n\). The original target is \(H=\|g\|=o(T^{1/4})\). For a restricted terminal \(w=1_Rv\), the charges that must be kept are
\[
 B^c(w)=\langle x_l,u_l(w)\rangle+\langle |x_a|,w\rangle,\qquad
 D(w)=\theta\|w\|_1,\qquad
 C_w=\sum_{t=l}^{b-1}\langle A_t,w\rangle .
\]
The prefix uses \(x_l\) and the adjoint of the chosen schedule. There are \(d\) threshold units and \(d-1\) warm occupations, computed on the original warm orbit. The prefix can itself have decision scale.

R260 already gives the general signed test
\[
 [-B^c(v)-D(v)-C_v-X_+(v)-X_-(v)-2J_c-2Q_c-F(v)]_+
 =o(T^{1/4}),
\]
with endpoint, mean and root corrections of order \(O(G+T/\sqrt n+T/n)\). A negative assignment throughout the tested support gives \(J_c=X_-=0\) and a static Abel price \(O(G^2)\). On an honest empty-visit receiver, it also gives \(F=0\). These marking identities, fixed-input adjoint loss, same-floor lag dissipation and late speed \(\|\delta_t\|=O(t^{-1/4})\) are inherited. R260 also has conditional savings from sparse visiting times, few ever-positive columns, or trace norm \(o(T^{1/4}/G)\). A small weighted visit budget does not establish any of those hypotheses.

### What R261 buys on primes

Take \(1\le L=o(\sqrt T)\), \(h_i=g_i+\theta\), and retain initially the sites \(S_L\) with \((x_s(i))_-\ge h_i/2\) throughout \([b-L,b]\). The inherited late speed bounds the omitted hinge norm by \(O(LT^{-1/4})=o(T^{1/4})\). The additional margin \(h_i/2\) makes every earlier positive height on a retained site chargeable to an opposite-sign lag loss. With minus assigned at exact bulk zeros, the resulting budget is
\[
 W_L=\sum_{t\in I,\ i\in S_L}h_i(x_t(i))_+ .
\]

For an earlier block \([m,M]\), the price is \(E_j(m)-E_j(M+1)\) for one fixed lag satisfying \(\max(1,b-L-m)\le j\le b-M\). The prices **add across blocks**. Allowing singleton blocks gives the optimal all-row price \(\sum_{t=l}^{b-L-1}\min_{s\in[b-L,b]}\mathcal D_{t,s}\). Known zero-visit rows can be skipped. Each complete drop includes increment, mean, root and bulk opposite-sign losses. Using only \(E_j(m)\le2j\) gives an optimal all-row covering bound of order \(T^2/(L+1)\), far above the required scale. This quantifies the weakness of that bound, without giving a lower bound on \(W_L\).

The decisive step is to sum heights **within each column first**. Put \(V_i=\sum_I(x_t(i))_+\), omit \(U=\{i\in S_L:V_i>rh_i\}\), and set \(R=S_L\setminus U\), \(w=1_Rv\). Then
\[
 \|1_Ug\|^2\le W_L/r,\qquad \sum_{i\in R}V_i^2\le rW_L .
\]
Force negative slopes on \(R\) and split all terminals in that one adjoint. Each omitted set has exact hinge charge \(\|1_{\rm omitted}g\|^2/H\) for \(H>0\), with the zero case trivial. On \(R\), the fixed-input loss gives \(\sum_i\max_t|(L_tw)_i|^2\le1+2\sqrt d\). Consequently
\[
 |F(w)|\le \sqrt{1+2\sqrt d}\sqrt{rW_L}.
\]
This closes the gap in R260’s incidence-square estimate, which bounded \(F+\Lambda\) and left \(\Lambda\) signed. Taking \(r=T^{-1/4}\) makes both visit-dependent prices \(O(T^{1/8}\sqrt{W_L})\). Thus **if \(W_L=o(T^{1/4})\)**, or if a selected lag price proves that rate, the original target is equivalent to
\[
 [-B^c(w)-D(w)-C_w-X_+(w)]_+=o(T^{1/4}).
\]
Here \(X_+(w)=2\sum_I q_{+,t}\langle1_{P_t}k,L_t(1_{N_t}w)\rangle\) uses every charged time and every allowed positive donor, including donors outside \(R\). The equivalence concerns the complete charge in the deformed adjoint. It gives no termwise transfer of the rectangle to the honest adjoint.

### Why the signed estimate survives

R261’s signed secant identity pairs the tangent error \(c_{t,s}\) with \(L_tw\). At fixed lag it telescopes to endpoint fluxes. Choosing \(s=b\) at every row instead leaves the additional sum \(\sum_I\langle\delta_b,u_{t+1}(w)\rangle\). An absolute estimate from the complete drops also incurs an inverse-height weight and a separate contribution at exact zeros. The first rectangle tests a different donor, \(2q_{+,t}1_{P_t}k\), against the row on \(1_{N_t}w\). A donor can keep the same sign at both lag endpoints and contribute to this rectangle with zero bulk secant loss.

The earlier five-cell Walsh reflection already exhibited a large charged residual. **The new obstruction is that it persists after accounting for every component of the selected lag drops.** For \(0<\eta<\gamma=\sqrt2-1\), its genuine orbit has \(S_L=S\), \(W_L=0\), and zero bulk sign loss throughout the delayed window. Selecting any eligible terminal-slice endpoint per earlier row gives total complete loss tending to \(0.31399735\ldots\), with equal leading contributions from root and mean. Charging visiting rows alone costs zero. Yet, with the actual adjoint and full debit,
\[
 \frac{X_+}{T^{1/4}}\longrightarrow-4\,2^{-1/4}\gamma,\qquad
 \frac{[-B^c-D-C_v-X_+]_+}{T^{1/4}}
 \longrightarrow4\,2^{-1/4}(\gamma-\eta)>0.
\]
Here \(E_b/\sqrt T\to8\sqrt2\,\gamma^2\). This is an analytic obstruction at **critical energy** to an inference uniform over flat centered reflections. The binary64 replay illustrates the limits. The operator lacks the prime Legendre multiplier, so the construction supplies neither a prime counterexample nor an obstruction specific to the growing-energy branch.

### Evidence and remaining scope

The reported prime enclosures at \(\eta=1/200,\ L=2\) give \(W_L=0\) at \(137\), approximately \(8.74\cdot10^{-6}\) at \(5077\), and \(1.36\cdot10^{-4}\) at \(8669\). The last two illustrate how much a whole-orbit drop can overprice actual receiver visits. At \(137\), R260 already excluded exact finite debit domination on an empty-visit receiver. R261 additionally distinguishes the signed tangent-error sum, about \(-0.0493\), from the actual first rectangle, about \(-1.1718\). These finite results establish no asymptotic rate.

Finally, \(H^2\le E_b\le8T\) settles \(E_b=o(\sqrt T)\) directly. The conditional reduction covers both \(E_b\asymp\sqrt T\) and \(E_b/\sqrt T\to\infty\). On each unresolved branch, a uniform visit payment and the remaining signed estimate are still missing. The outgoing-velocity proposal narrows the question only on honest empty-visit subsequences satisfying \(\left|\sum_I\langle\delta_t-\delta_b,v\rangle\right|=o(T^{1/4})\). There it asks whether
\[
 -(d-1)\langle\delta_b,v\rangle
 \le D(v)+C_v+\langle x_l+|x_a|,v\rangle+o(T^{1/4}),
\]
a projected-speed estimate to precision \(o(T^{-3/4})\). It is a proposed discriminator. The prime tail and ordinary prime theta limit remain open. The two reports support this mathematical dependency assessment only and establish neither launch history nor prior recognition.
