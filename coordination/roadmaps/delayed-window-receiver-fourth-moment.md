# A fourth-moment restriction on the negative tail receiver

At critical total energy the actual terminal negative activation has bounded normalized mass. Katz's four-shift moment estimate then limits the spatial concentration of the original credited tail and of the stationary negative peaks. A critical tail surviving that limit requires a large **signed sum over four distinct shifts**. This is a test within the first tail estimate, on its actual receiver. The deductions await independent review.

## Bounded terminal mass at critical energy

Use the original positive floor \(\tau=1/T\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(q=d/\sqrt n\). Use counting norms and let \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(P_+=(I-J+K)/2\). Write \(z_t\) for the orbit, \(v_t=z_{t+1}-z_t\), \(A_{\pm,t}=(\Phi^\tau(z_t)\pm z_t)/2\), and \(g_t=\langle j,A_{-,t}\rangle=\langle j,A_{+,t}\rangle\). The damped zero-floor state is \(w=(1+2c)^{-1}K\Phi^0(w)\) with \(c=1/b\), and \(M=1+\|w\|^2\). The [mixed-floor estimate](delayed-window-stationary-phase-credit.md#exact-loss-and-terminal-speeds) gives \(\max_{t\le b}\|z_t\|\ll\sqrt M\) and \(\|v_t\|\ll\sqrt{M/T}\) for \(b/2\le t\le b\), including the outgoing step by monotonicity of its norm.

The parallelogram identity at a single time gives, with \(\tau_*=(1-1/n)\tau\),
\[
 g_t^2=1+\tau_* -\langle z_t,v_t\rangle-\|v_t\|^2 .                 \tag{1}
\]
Indeed \(\|z_{t+1}\|^2+\|v_t\|^2=\tfrac12(\|z_t\|^2+\|K\Phi^\tau(z_t)\|^2)\) and \(K^2=I-J\). Consequently \(g_t^2\ll 1+M/\sqrt T\) throughout the last half of the window. In particular, the critical hypothesis \(M=O(\sqrt T)\) gives \(g_b=O(1)\) directly, with no time average or root asymptotic.

In this critical regime each of the two nonnegative sources
\[
 A=A_{-,b}\qquad\text{or}\qquad A=N_w=(\Phi^0(w)-w)/2
\]
has \(\|A\|_1=O(\sqrt n)\), \(\|A\|=O(T^{1/4})\), and \(\|P_+A\|=O(T^{-1/4})\). For the dynamic source use \(P_+A_{-,b}=P_+v_b\). For the stationary source use \(P_+N_w=cP_+w\) and \(\langle N_w,j\rangle^2=1-(c+c^2)\|w\|^2\).

## Four-shift upper bound

For any real row \(u\), write \(X_h=\sqrt n(Ku)_h\), and use \(\mathbb E_h\) for the average over \(\widehat Q\). Then
\[
 \left|\mathbb E_h X_h^4-\frac{p^2}{4n^2}
     \left(3\|u\|^4-\tfrac32\sum_i u_i^4\right)\right|
 \ll p^{-1/2}\|u\|_1^4.                                            \tag{2}
\]
The same comparison on the sub-sum of ordered quartets with at least one repeated center has error \(O(p^{-1/2}\|u\|^2\|u\|_1^2)\). To see this, compare the shifted kernel entries \(\sqrt n K_{hi}\) with \(\sqrt{p/n}\cos\Theta_i\), with one independent uniform angle per distinct center. The two lifts of a character give half the sum of the corresponding two Jacobi sums. For nontrivial lifts these are \(G(\alpha)G(\chi)/G(\alpha\chi)\) and \(G(\alpha\chi)G(\chi)/G(\alpha)\), so the half-sum is \(G(\chi)\) times the real part of a unit Gauss quotient. The factor \(G(\chi)/\sqrt p\) is a real sign. Distinct centers have disjoint pairs of lifted twists. Averaging a monomial over the full character group gives the same average as over the quotient by the quadratic twist, since the kernel entry is invariant under that twist of the variable character. In the expansion of the real parts, the zero exponent vector gives the independent-angle moment, and each remaining fixed-degree character monomial has error \(O(p^{-1/2})\) by [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). Trivial-lift exceptions cost \(O(p^{-1})\) per quartet in the normalized kernel. These statements use at most eight distinct full-field twists. The independent fourth moment gives the displayed expression. Summing the remaining absolute weights gives \(\|u\|_1^4\), or at most \(6\|u\|^2\|u\|_1^2\) when there is a repeated center. See also the [moment calculation for mixed difference profiles](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts).

In counting units (2) implies
\[
 \|Ku\|_4\ll n^{-1/4}(\|u\|+p^{-1/8}\|u\|_1).                     \tag{3}
\]

## Critical energy cannot concentrate on fewer than order \(T\) sites

Let \(0\le F\le A\) for either source above. Because \(A=-KA+JA+2P_+A\),
\[
 \|F\|^2\le\langle F,A\rangle
 \le\|(KF)_-\|_4\|A\|_{4/3}+O(\|F\|).
\]
The positive sign of \(A\) permits retaining only the negative part of \(KF\). By interpolation, \(\|A\|_{4/3}\le\|A\|_1^{1/2}\|A\|^{1/2}\ll n^{1/4}T^{1/8}\). Combining with (3) and \(p\asymp T^3\) gives
\[
 \boxed{\qquad \|F\|^2\ll T^{1/8}\|F\|+T^{-1/4}\|F\|_1 .\qquad}     \tag{4}
\]
This uses the actual source for either tail. For any set \(I\) of \(s\) coordinates, take \(F=\mathbf1_I B_\eta\) for the dynamic source, with the full original credit in \(B_\eta\). For the stationary source one can take \(F=\mathbf1_I[w_-^{\rm bulk}-\delta q]_+\) for any \(\delta>0\), or \(F=\mathbf1_I\min(B_\eta,\beta w_-^{\rm bulk})\) with \(\beta=(d-1)/(b+1)\). The inequality \(\|F\|_1\le\sqrt s\|F\|\) proves the local bound
\[
 \|F\|^2\ll T^{1/4}+s/\sqrt T.                                     \tag{5}
\]
In particular \(o(T)\) coordinates cannot carry critical squared mass. Also, if \(F\) is restricted to values at least \(H T^{-1/4}\), then \(\|F\|_1\le T^{1/4}\|F\|^2/H\). Taking a sufficiently large fixed \(H\), (4) gives squared mass \(O(T^{1/4})\) on those values, uniformly over eligible primes under the critical energy bound. For a fixed \(\eta>0\), the whole actual receiver has \(O_\eta(\sqrt n)\) sites. Removing values of \(B_\eta\) below \(\epsilon q\) costs at most \(O_\eta(\epsilon^2\sqrt T)\). Thus a critical credited tail survives in the band between \(\epsilon q\) and \(H T^{-1/4}\), for suitably chosen fixed constants, and still has at least order \(T\) affected sites. The same statement holds for a critical fixed-threshold stationary hinge or stationary overlap with the credited receiver.

## The required contribution from four distinct centers

Suppose \(0\le F\le A\), \(\|F\|^2\ge k\sqrt T\) along a subsequence for some fixed \(k>0\), and \(|\operatorname{supp} F|=O(\sqrt n)\). All the fixed-threshold choices above satisfy the support upper bound. The pairing proof of (4) already gives, for \(u=F/\|F\|\),
\[
 \mathbb E_h \big(\sqrt n(Ku)_h\big)_-^4\gg_k\sqrt T .               \tag{6}
\]
In fact \(\|F\|^2-O(\|F\|)\) is at most \(\|(KF)_-\|_4\|A\|_{4/3}\), and the counting to averaging conversion cancels the factor \(n^{1/4}\) in the bound on \(\|A\|_{4/3}\). On the other hand the **entire repeated-center contribution** to the unsigned fourth moment is \(O(1)\) by the restricted comparison in (2) and \(p^{-1/2}\|u\|_1^2=O(1)\). Define the actual shift moments by \(m(i_1,i_2,i_3,i_4)=\mathbb E_h\prod_{\nu=1}^4\sqrt n K_{h,i_\nu}\). Then a failure of the original tail in the critical energy regime forces
\[
 \boxed{\qquad
 \sum_{i_1,i_2,i_3,i_4\ {\rm distinct}}
       u_{i_1}u_{i_2}u_{i_3}u_{i_4}\,m(i_1,i_2,i_3,i_4)
 \gg_k \sqrt T .\qquad}                                           \tag{7}
\]
In particular it suffices in this energy regime to prove a uniform upper \(o(\sqrt T)\) in (7) for \(u\) from the actual credited receivers of critical size, including the band restriction in (5). The termwise distinct-center bound \(O(p^{-1/2})\) only yields \(O(p^{-1/2}\|u\|_1^4)\), which at support size of order \(\sqrt n\) can be of order \(\sqrt n\).

The lower in (6) persists after deleting any set \(J_0\) of \(o(\sqrt n)\) output coordinates, including the marked site or the largest such number of negative values of \(Ku\). Indeed the loss in the original pairing is at most
\[
 \frac{\sqrt p}{n}\|F\|_1\sum_{h\in J_0} A_h
 \ll T^{-1/4}\sqrt{|J_0|}=o(\sqrt T),
\]
since \(\|F\|_1=O(T)\) and \(\|A\|=O(T^{1/4})\). The same argument allows \(|J_0|\le\epsilon\sqrt n\) for a sufficiently small fixed \(\epsilon\) depending on \(k\) and the critical energy bound.

There is also a one-sided count test that uses no fourth-moment upper bound. For a sufficiently small fixed \(\gamma>0\), let \(\Omega=\{h:\sqrt n(Ku)_h\le -\gamma T^{1/4}\}\). The contribution of the other negative outputs to the pairing is at most \(\gamma T^{1/4}\|F\|\|A\|_1/\sqrt n=O(\gamma\sqrt T)\). Hence \(\Omega\) supplies order \(\sqrt T\) pairing by itself. The entry bound and \(\|F\|_1=O(T)\) imply \(\sum_{h\in\Omega}A_h\gg T\), so Cauchy–Schwarz gives \(|\Omega|\gg\sqrt n\). Proving \(|\Omega|=o(\sqrt n)\) for every fixed \(\gamma>0\) and the actual normalized receivers would suffice at critical energy. A small number of arbitrarily large negative outputs cannot obstruct that count test.

The repeated-center contribution on the retained outputs is still \(O(1)\) without a restricted version of Katz's theorem. Write \(p_r(h)=\sum_i(u_i\sqrt n K_{hi})^r\) and \(X=p_1\). The repeated-center polynomial is \(6X^2p_2-3p_2^2-8Xp_3+6p_4\), by the fourth elementary symmetric identity. The entry bound and \(\|u\|=1\) bound \(p_2,p_3,p_4\) pointwise, and \(\mathbb E_h X^2=\|Ku\|^2\le1\). Thus the mean of the absolute repeated-center polynomial is \(O(1)\), even before selecting the retained outputs. This proves (7) also for moments averaged with \(\mathbf1_{J_0^c}(h)\) against the original full counting measure. Those distinct moments retain the same termwise bound, since the missing terms cost \(O(|J_0|/n)=O(p^{-1/2})\) per quartet. The short-relation deletion below therefore applies to them too.

## Short relations can also be removed

Write the character group additively. For an integer \(L\ge1\), discard the distinct quartets satisfying any relation \(\sum_\nu a_\nu i_\nu=0\) with \(\sum_\nu a_\nu=0\), \(0<\max_\nu|a_\nu|\le L\), and integer coefficients. Each such relation has at least two nonzero coefficients \(a_i,a_j\). The pushforward under multiplication by \(a_i\) has counting norm at most \(\sqrt{\gcd(n,|a_i|)}\|u\|\), by Cauchy–Schwarz over its fibers. Fixing the other two indices, the sum in \(i,j\) of the corresponding two weights subject to the relation is at most the product of the two pushforward norms, hence at most \(L\|u\|^2\). The other indices cost \(\|u\|_1^2\). There are \(O(L^3)\) coefficient vectors. Using the distinct termwise bound, the entire deletion costs
\[
 O\big(p^{-1/2} L^4\|u\|^2\|u\|_1^2\big)=O(L^4)
\]
for the normalized critical receiver. Thus (7) survives even after deleting **all** such relations for \(L=o(T^{1/8})\). For example, additive parallelograms and every three-term arithmetic progression among the four centers can be removed together with the repetitions.

## The individual distinct moments cannot have a better uniform order

Write \(k_{hi}=\sqrt n K_{hi}\) so \(\sum_i k_{hi}k_{ji}=n\delta_{hj}-1\). The exact squared sum over all four-shift entries is
\[
 \sum_{i_1,\ldots,i_4}m(i_1,i_2,i_3,i_4)^2
 =\frac1{n^2}\sum_{h,j}(n\delta_{hj}-1)^4
 =\frac{(n-1)^4+(n-1)}{n}.                                         \tag{8}
\]
Among repeated tuples only \(O(n^2)\) have a nonzero independent-angle moment. All other repeated tuples have \(m=O(p^{-1/2})\), so together the repeated tuples contribute \(O(n^2)\) to (8). The distinct tuples with one of the short relations number \(O(L^4 n^3)\), since one index can be solved up to at most \(L\) choices. Their squared contribution is \(O(L^4 n^2)\). Therefore the root mean square on the remaining distinct tuples is \((1+o(1))/\sqrt n\) for \(L^4=o(n)\).

Both signs occur on a positive fraction of these remaining tuples at magnitude \(\gg n^{-1/2}\). Indeed \(\sum_{\bf i}m({\bf i})=0\) by \(K\mathbf1=0\). The absolute sum removed by the two deletions is \(O(n^2+(1+L^4)n^{5/2})\). Thus the uniform counting mean of \(\sqrt n\,m\) after the deletions is \(o(1)\), its second moment tends to one, and it is uniformly bounded by Katz's termwise bound. Its mean absolute value is bounded below, so the positive and negative means are both bounded below. The same uniform upper bound implies the two claimed positive fractions. If \(J_0\) of size \(O(\sqrt n)\) is omitted on the output side, the corresponding squared sum is exactly \(n^{-2}(r(n-1)^4+r(r-1))\) with \(r=n-|J_0|\). The total mean stays zero. The error per entry from removing \(J_0\) is \(O(p^{-1/2})\), so the repeated and short-relation deletions preserve the same two-sign conclusion.

In particular a uniform termwise improvement to \(o(p^{-1/2})\) fails on actual prime kernels, even away from all the removed relations. The issue in (7) is cancellation with the weights of the actual receiver. The signed weighted estimate, uniform control outside the critical energy regime, and the second ordered Jacobi step remain open.

## Finite replay

The [checker](../../research/paley-delayed-receiver-fourth-moment-check.py) evaluates (1) on the original orbit and separates the distinct and repeated contributions to the measured fourth moment, using circular convolutions for the power sums. The checker compares the distinct formula to a direct elementary-symmetric product and verifies (8) from the full tensor at small orders. The reported retained moments delete the largest \(\min(T,n-1)\) negative outputs. The replay uses floating-point arithmetic.

The 15 cases at \(\eta=0.005\) have maximum terminal mass identity residual below \(2.4\cdot10^{-15}\) and maximum distinct-plus-repeated split error below \(7.3\cdot10^{-12}\). At \(p=1000033\) the actual credited receiver has 140 sites and squared mass \(2.15\cdot10^{-5}\). Its normalized distinct sum is about \(-0.0055\), and about \(-0.0306\) after deleting 80 outputs. The raw stationary hinge there instead has a negative fourth moment about \(30411\), falling to about \(0.83\) after the same deletion count. On the reverse square \(997^2\) the actual credited receiver has 504 sites and squared mass about \(15.28\). Its distinct sum falls from about \(979.0\) to about \(822.5\) after the deletion. These finite comparisons distinguish large moments concentrated on a few outputs from large moments that survive their removal.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-receiver-fourth-moment-check.py \
  --primes 5 13 41 997 12553 100049 1000033 --square-roots 31 127 313 997
```
