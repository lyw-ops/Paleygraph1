# Aligned lag covariance for the receiver bands

The endpoint displacement can be retained as a single synchronized lag before selecting the time band. In this formulation the undilated power is a signed double sum of squared differences of actual positive activation sums. Lag contraction removes all sufficiently close time pairs, and smooth time localization removes distant starts on bands of scale \(L\ll T\). On short bands the positive sums in each difference reduce to the two boundary strips of the same lag. The deductions await independent review.

## Forming the band after aligning the two endpoints

Use the [fixed credited receiver](delayed-window-passage-receiver-dyadic-endpoints.md#isolating-a-band-from-the-actual-displacement), with its positive-floor pair \(u<v\), \(H=v-u=o(T)\), \(R=T^{1/4}\), and \(\|f\|_1=\beta T\). Thus \(H\gg\sqrt T\) and \(\langle f,V_v-V_u\rangle\gg R^2\). The [fourth-moment receiver restriction](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites) permits imposing \(b_f=\|f\|_\infty=O(R^{-1})\), because the discarded norm is \(O(T^{1/8})\) and the displacement norm is \(O(R)\). On the actual lag starts \(a\le s\le r-H\) set
\[
 D_s=V_{s+H}-V_s,\qquad A_s=\sum_{s<t\le s+H} U_t .
\]
The exact sector telescope gives \(P_-D_s=P_-A_s\). Both starts and all their summands use the original positive floor. As in the endpoint-band test, the constant and positive sectors cost \(o(R^2)\) in the fixed-probe pairing at \(u\).

Embed the starts in the time circle of length \(N=16T\) and denote by \(s_*\) the nearest actual start, using the interval ordering. Let \(0\le\chi_s\le1\) equal one on the actual start interval, decline linearly to zero across \(H\) sites at either end, and vanish elsewhere. Put \(\widetilde D_s=\chi_s D_{s_*}\) and \(\widetilde A_s=\chi_s A_{s_*}\), with both zero outside this extended interval. Then \(P_-\widetilde D=P_-\widetilde A\) exactly. The clamp-and-taper extension has \(\sup_s\|\widetilde D_s\|=O(R)\) and
\[
 \|\widetilde D_s-\widetilde D_t\|\ll \sqrt{|s-t|_N} .       \tag{1}
\]
Within the extension this follows from lag contraction applied separately at each of the two aligned times, plus \(O(R\min(1,|s-t|_N/H))\) for the taper. Across the zero region use the same taper bound. The extension is supported away from the time-circle wrap.

Choose an even smooth function \(\theta\) equal to one on \([-1,1]\) and zero outside \((-2,2)\). Let \(\mathsf L_k\) have cyclic multiplier \(\theta(h/k)\) on the least absolute frequency representatives. For \(L=N/k\) its kernel satisfies, for every fixed \(m\) and \(q=0,1\),
\[
 |\nabla^q\mathsf L_k(t)|\ll_m L^{-1-q}(1+|t|_N/L)^{-m}.   \tag{2}
\]
For the bound with decay, sum by parts \(m\) times on the frequency side. The absolute sum of the \(m\)-th frequency differences of the multiplier, with the factor \((1-e^{-2\pi i h/N})^q\), is \(O_m(k^{1-m}L^{-q})\). For \(|t|_N\le L\) use the sum without differences. This applies to the dyadic band kernel \(\mathsf B_j=\mathsf L_{k_j}-\mathsf L_{k_{j-1}}\), with \(L=N/k_j\).

Use \(k_0=\lfloor\epsilon N/H\rfloor\), \(k_j=2^j k_0\), and the first \(J\) with \(k_J\ge A N/\sqrt T\) for fixed large \(A\). The difference between \(\widetilde D\) and the cyclic lag of the zero-extended \(V^{(0)}\) is supported on \(O(H)\) sites and has row norm \(O(R)\). By (2), the low-pass contribution at \(u\) of this discrepancy is \(O(R H k_0/N)\). The same bound for \(\mathsf L_{k_0}*\Delta_H V^{(0)}\) follows by moving the time difference onto the kernel. For the top cutoff, (1) and (2) bound the error at \(u\) by \(O((N/k_J)^{1/2})\). Thus, choosing \(A\) large and \(\epsilon\) small, some band satisfies
\[
 \langle f,P_-(\mathsf B_j*\widetilde D)_u\rangle\gg R^2/J,
 \qquad J=O(\log(2+H/\sqrt T)).                           \tag{3}
\]
There are \(O(\log(2+J))\) bands with \(L\ge c_0H/J\) for fixed small \(c_0>0\). If their sum carries a fixed positive fraction of the signed pairing, the denominator in (3) can be replaced by \(O(\log(2+J))\) on one of them. Otherwise select a band with \(L<c_0H/J\). On this band the taper can be replaced by the common-start clamped extension \(D_{s_*}\), with the corresponding extension \(A_{s_*}\), on the full circle. The signed change at \(u\) costs \(O(R^2 L/H)\) by (2) and \(|1-\chi_s|\le O(|s-u|_N/H)\). Take \(c_0\) small relative to the retained margin. In this narrow-band branch use the clamped extension below, which has a single possible jump at the distant wrap.

## The original phase as a temporal difference sum

Choose a real time window \(d_t=|M^{-1}\sum_{q=0}^{M-1}e^{2\pi i q(t-u)/N}|^{2k}\), where \(k\) is any sufficiently large fixed integer and \(M\asymp k_j\) with a sufficiently small constant depending on \(k\). Its shifted frequencies preserve the gap around zero, \(d_u=1\), and \(\|d\|_2^2\ll L\), \(\|\nabla d\|_2^2\ll L^{-1}\). Also \(|d_t|+L|\nabla d_t|\ll_k (1+|t-u|_N/L)^{-2k}\), with a constant adjustment for one lattice step, by the geometric sum and its derivative. Define the real time coefficients
\[
 a_t(s)=d_t\nabla\mathsf B_j(t-s)+(\nabla d_t)\mathsf B_j(t-1-s),
 \qquad W_{s,r}=\sum_t a_t(s)a_t(r).
\]
They satisfy \(\sum_s a_t(s)=0\). The same inverse derivative reconstruction as in the endpoint-band test has squared dual norm \(O(L)\). The total squared packet norm is \(O(R^2/L)\) by (2). Choose a common spatial frequency projection \(\Pi\) discarding \(\lfloor cT^{3/2}/(\beta^2J^2)\rfloor\) frequencies, with \(c\) small. The deletion estimate of the endpoint-band test retains the margin in (3). If the wide-band case strengthened (3), the same improvement in the denominator applies here. Set \(C_s=F^{1/2}\Pi P_-\widetilde D_s=F^{1/2}\Pi P_-\widetilde A_s\), with the appropriate extension and \(F=\operatorname{diag}(f)\). Temporal Parseval and the vanishing row sums give the exact identity
\[
 E=\sum_t\Big\|\sum_s a_t(s)C_s\Big\|^2
   =-\tfrac12\sum_{s,r} W_{s,r}\|C_s-C_r\|^2
   \gg \frac1{\beta L J^2}.                              \tag{4}
\]
For the lower bound use the retained signed margin and weighted Cauchy–Schwarz, as in (5) of the endpoint-band test. The same \(E\) is one quarter of the undilated Gram power after the fixed physical interpolation. The temporal covariance uses the signed difference of aligned endpoints throughout.

For each cyclic difference \(h\) the coefficient mass satisfies
\[
 \sum_s |W_{s,s+h}|\le\sum_t\|a_t\|_2^2\ll L^{-2},
 \qquad \sup_{s,r}|W_{s,r}|\ll L^{-3}.                   \tag{5}
\]
The first inequality is Cauchy–Schwarz on the translated coefficients at each \(t\). Its norm estimate uses \(\|\nabla\mathsf B_j\|_2^2\ll L^{-3}\), \(\|\mathsf B_j\|_2^2\ll L^{-1}\), and the window bounds. The second uses Cauchy–Schwarz in \(t\), the pointwise kernel bounds and the same window norms. By (1), \(\|C_s-C_{s+h}\|^2\ll b_f |h|_N\). For the clamped extension the same bound holds off wrap-crossing pairs. At most \(O(|h|_N)\) pairs cross the wrap and each costs \(O(b_f R^2 L^{-3})\), which is \(O(b_f L^{-2})\) since \(L\gg R^2\). Therefore all pairs with \(|s-r|_N\le m_0\) cost \(O(b_f m_0^2/L^2)\). They may be deleted for
\[
 m_0=o\!\left(\sqrt{L/(b_f\beta J^2)}\right).
 \tag{6}
\]
For example at \(L\asymp\sqrt T\), the allowance is \(o(T^{3/8}/(\sqrt\beta J))\) using the receiver cap. In a late comparison localized to \(|s-u|_N,|r-u|_N=o(T)\), both clamped starts are at least \(T\). The late speed bound and the taper bound give \(\|C_s-C_r\|^2\ll b_f |s-r|_N^2/\sqrt T\). In this case the same argument permits \(m_0=o((L\sqrt T/(b_f\beta J^2))^{1/3})\) as a second choice.

## Local starts and actual credit strips

From (2) and the decay of \(d\), for any prescribed fixed \(q>0\), increasing \(k\) if necessary, the coefficient mass on pairs with at least one start farther than \(D\ge L\) from \(u\) is \(O_q(L^{-1}(1+D/L)^{-q})\). To see this, sum \(|a_t(s)a_t(r)|\) and split the output times at distance \(D/2\) from \(u\). Nearby output times have a kernel tail in at least one input, and distant output times have the window tail. Since \(\|C_s-C_r\|^2\ll b_f R^2\), this part is subcritical for \(D=L T^\delta\) with any fixed \(\delta>0\) and sufficiently large fixed \(q\). In particular the late-start improvement of (6) applies when \(L\le T^{1-2\delta}\).

For the narrow bands using the clamped extension, order the actual starts \(s_*,r_*\) of a surviving pair and set \(\ell=r_*-s_*\ge0\) and \(d=\min(\ell,H)\). The actual positive source difference is exactly
\[
 A_{r_*}-A_{s_*}=\sum_{r_*+H-d<t\le r_*+H}U_t
                   -\sum_{s_*<t\le s_*+d}U_t .            \tag{7}
\]
The shared part of the two lags cancels, and both strips use the original charged times. In particular when \(L T^\delta=o(H)\), every surviving pair in (4) uses two strips of length \(o(H)\), at the two aligned endpoints. The signed estimate on these actual projected strip differences remains open, as do the broad-band estimate and the first credited tail.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-lag-covariance-check.py) constructs both aligned histories from the original positive-floor orbit and compares their negative spatial projections before and after a common frequency cut. It checks the strip identity for overlapping and disjoint lag intervals, the dyadic telescoping, the inverse derivative evaluation and the signed distance formula (4) against direct filtering. At \(p=997,12553,100049\) the maximum sector residual was below \(2.3\times10^{-14}\), the strip residual was below \(1.2\times10^{-15}\), and the covariance residual was below \(3\times10^{-20}\) across both extensions and both comparison intervals. These are finite floating-point identity checks. The bounds (5)–(6) use lag contraction and the stated critical hypotheses.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-lag-covariance-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-lag-covariance-check.py --primes 997 12553 100049 \
  --extension clamped --frequency-cut 12 --block 2 --credit-cap 1 --max-width 36
~~~
