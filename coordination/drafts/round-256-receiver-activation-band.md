# Two-sided activation cuts inside the actual D2 receiver

Coordinator calculation after R255. Use every fixed \(\eta>0\), primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(I=\{a+1,\ldots,b-1\}\), and the original warm and cold trajectories from zero. Use the actual normalized hinge receiver \(v\) from R255, with bulk support \(S\). In particular all credit, the threshold at each site, and the signed prefix remain in the comparison. The conclusions below await separate review.

## Paying for the large plus activation on every eligible prime

Write \(Y_i=(-z_b^0(i))_+\), \(F_i=\sum_{t\in I}A_{+,t}(i)\), \(s_{ti}=\sqrt n A_{+,t}(i)\), and \(E_b=\|z_b^0\|^2\). For \(i\in S\), the same-threshold D2 hinge gives \(F_i\le Y_i-\eta d/\sqrt n\). Thus for \(a_0=\eta d/\sqrt n\),
\[
 |S|\le E_b/a_0^2,\qquad
 \sum_{S} F_i\le E_b/(4a_0),
 \tag{1}
\]
using \((y-a_0)_+\le y^2/(4a_0)\). Both estimates omit the mark, and both hold when the receiver vanishes.

Keep R255's actual warm backward rows \(u_t\), \(h_t=Ku_{t+1}\), \(q_t=A_{-,t}(0)\), \(\epsilon_t(i)=2\sqrt{w_i}/\phi_t(i)\), and \(k=Ke_0\). In the plus representation write
\[
 Z_{ti}=2q_t k_i(A_{+,t}(i)/\phi_t(i))h_t(i),\qquad
 X_S=\sum_{t\in I,i\in S} Z_{ti}.
\]
Here \(w_i=1/(nT)\) off the mark. From the genuine orbit \(\sup_t\|h_t\|\le1\), \(\sum_{t\in I}q_t^2\ll T\), \(\sum_{t,i}(\epsilon_t h_t)^2\le2\), and \(|k_i|\le\sqrt p/n\). For any \(U>0\) the number of receiver cells with \(s_{ti}>U\) is at most \(\sqrt n \sum_S F_i/U\). Since \(A_+/\phi\le1\), Cauchy in space and then time gives
\[
 \sum_{t\in I}\left|\sum_{i\in S:s_{ti}>U}Z_{ti}\right|
 \ll_\eta \sqrt{E_b/U}.                                             \tag{2}
\]
The same bound holds for the sum of individual absolute values, or after a choice of a subset of the high cells. Indeed the upper bound before (1) is \(2(\sum_t q_t^2)^{1/2}(\sum_{t,i:s_{ti}>U} k_i^2)^{1/2}\). Setting \(U=(1+E_b)\log^2(2+T)/\sqrt T\) makes this cost \(O_\eta(T^{1/4}/\log(2+T))\). R254's weak-activation deletion at \(s_{ti}\le T^{-1/4}/\log(2+T)\) has the same cost, since \(A_+\le T^{1/4}\sqrt{w_i}/\log(2+T)\). If these cuts overlap, delete their union by first using the weak cut and then the remaining high cells. In either case the full original D2 comparison only needs the actual plus inside between these cuts, together with its genuine exterior, prefix, threshold and all occupation. Equation (2) uses the plus occupation in D2; it supplies no high-minus cutoff.

## Fixed normalized bands on the critical cold energy range

On any sequence with \(E_b\le C_0\sqrt T\), (1) implies \(|S|\ll_{\eta,C_0}T^{3/2}\) and \(\sum_S F_i\ll_{\eta,C_0}T\). The threshold support bound gives \(\|k_S\|\ll_{\eta,C_0}T^{-3/4}\). For \(Q\ge1\), all inside terms at times with \(q_t>Q\) have summed absolute cost \(O_{\eta,C_0}(T^{1/4}/Q)\), using \(\sum_{q_t>Q}q_t\le Q^{-1}\sum_t q_t^2\). At the remaining times, factor \(Z_{ti}=(k_i q_t A_{+,t}(i)/\sqrt{w_i})(\epsilon_t(i)h_t(i))\). Since \(\sum_{t,i}(\epsilon_t h_t)^2\le2\) and \(q_t\le Q\), the cost of cells with \(s_{ti}<u\) is
\[
 O_{\eta,C_0}(Q\sqrt{u}\, T^{1/4}).                                 \tag{3}
\]
For (3), the sum of squares of the first factor is bounded by \(O(TQ^2 (u/\sqrt n)\sum_S F_i)\). Equations (2) and (3) permit \(Q,U,u\) to be fixed constants for each error tolerance, chosen in the order \(Q\) large, \(U\) large and \(u>0\) small. They have no additional power or logarithm loss in \(T\).

The only remaining inside term on this energy range is a bounded band \(u\le s_{ti}\le U\) at times \(q_t\le Q\). Set
\[
 \mathcal K_{u,U,Q}=\sum_{t\in I:q_t\le Q}\sum_{i\in S:\,u\le s_{ti}\le U} k_i^2 .
\]
The corresponding signed sum has absolute value at most \(\sqrt2 QU\sqrt{T\mathcal K_{u,U,Q}}\). Thus a prime-forward estimate \(\mathcal K_{u,U,Q}=o(T^{-1/2})\) for every fixed band in this energy range would remove the full plus inside to \(o(T^{1/4})\) with every original credit retained. One sufficient stronger target is that the number of these genuine time-coordinate cells is \(o(n/\sqrt T)\). The estimate only invokes the original \(z^0,z^\tau,S\) and \(k\), with no adjoint in its hypotheses. The results on the unrestricted energy range are (1)–(2) and the independent weak deletion. This fixed-band criterion requires \(E_b\le C_0\sqrt T\), and neither part prices the exterior.

There is a separate quantitative implication from the full receiver occupation \(F_S=\sum_S F_i\). For \(q_t\le Q\), choose the separation \(s_{ti}=1/Q\). The argument of (2), with the actual \(F_S\), and the argument of (3) then both cost \(O(\sqrt{QTF_S/\sqrt n})\). Consequently, on the critical energy range,
\[
 \frac{\sum_{t\in I,i\in S}|Z_{ti}|}{T^{1/4}}
 \ll_{\eta,C_0} Q^{-1}+\sqrt{Q F_S/T}\qquad(Q\ge1).
\]
Optimizing gives \(O_{\eta,C_0}((F_S/T)^{1/3})\), with \(F_S=O_{\eta,C_0}(T)\) in the range \(F_S/T\ge1\). If \(F_S=0\), the inside vanishes. Thus \(F_S=o(T)\) also suffices. On the unrestricted range, use \(\max q_t\ll G=\log(2+T)\) and the split \(s_{ti}=1/G\) to obtain \(\sum|Z_{ti}|\ll T^{-1/4}\sqrt{G F_S}\). The occupation condition \(F_S=o(T/G)\) therefore suffices at every energy. Small actual receiver occupation remains to be proved.

## Two split adjoints as a separate check

For a partition into \(m\) contiguous blocks, decompose the terminal \(v\) independently on each block into two disjoint restrictions \(v_{\sigma J}\), propagate each from \(Pv_{\sigma J}\), and use its corresponding sign. The source for that block is linear in \(v\), so it equals the sum of these two sources. The prefix and all credit can be taken from the original unsplit telescope. The two scalar rows, marked Abel, and mean and omitted mark account for an aggregate \(O(m\log^2(2+T)+1)\) error, by the R255 single-interval estimate times each terminal norm and the bound \(\sum_\sigma\|v_{\sigma J}\|\le\sqrt2\). The actual observation budget on the split rows is at most \(2m\), because each block uses disjoint terminal restrictions. On either sign, take any subset \(W_{\sigma J}\subset S\) with \(A_{\sigma,t}(i)\le\lambda\sqrt{w_i}\) there for every \(t\in J\). The total absolute signed inside contribution on these masks is \(O_\eta(\lambda\sqrt m)\) by the same factorization as (3), using both marked time-square bounds, \(\|k_S\|^2\ll_\eta T^{-1}\), and the split observation budget. Neither debit is spent. For example \(m=\lceil\log(2+T)\rceil\) and \(\lambda=T^{1/8}\) give subcritical errors.

Assign each coordinate to a sign minimizing its block maximum activation. The remaining signed inside terms consist of the coupling from the opposite terminal piece into singly eligible coordinates, together with both rows on the ineligible cells. In a scan of all \(1122\) eligible primes through \(20000\) at \(\eta=.005\), with nearly equal contiguous blocks and \(\lambda=T^{1/8}\), there were 28 block-coordinate pairs where plus was ineligible. Minus was also ineligible on every one of those pairs. Thus this split offered no extra whole-block weak eligible cells at those samples. A separate six-prime replay checked the two-piece telescope and weak deletion at \(p=53,373,997,9413,65537,100049\). All receiver coordinates there were plus eligible in every block. This suggests evaluating the narrower fixed-band forward test before pursuing an estimate of split cross terms.

## Diagnostic and next mathematical question

At \(\eta=.005\), a double-precision rewrite of the actual warm and cold trajectories gave the following raw counts over \(I\times S\); these counts included all mark weights and used \(U=10\).

| \(p\) | \(E_b/\sqrt T\) | \(F_S/T\) | \(u=.05\) | \(u=.1\) | \(u=.2\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 53 | 2.444056 | .3350201 | 40 | 32 | 2 |
| 373 | 1.867165 | .2006551 | 98 | 0 | 0 |
| 997 | 1.872570 | .2369931 | 70 | 2 | 0 |
| 3253 | 1.644320 | .2095725 | 26 | 0 | 0 |
| 5077 | 1.503386 | .2645732 | 44 | 8 | 4 |
| 9413 | 1.348492 | .1810382 | 44 | 6 | 0 |
| 65537 | .993324 | .09932001 | 10 | 0 | 0 |
| 100049 | .928831 | .07263752 | 2 | 0 | 0 |
| 1000033 | .631085 | .003850263 | 0 | 0 | 0 |

The number of medium cells can be measured on the forward run before an adjoint is evaluated. The proposed next question is to compare the genuine positive intermediate-band cells with the final cold hinge and full positive credit using a quantitative time-lag or Paley-specific constraint. Proving the weighted count on the critical branch would remove a specific inside estimate. An obstruction should retain the defining receiver and say which dynamical or prime hypothesis it respects. The Walsh control already has negligible inside with a critical exterior. Removing the inside therefore leaves the signed joint exterior and unspent terms as genuine prime obligations.
