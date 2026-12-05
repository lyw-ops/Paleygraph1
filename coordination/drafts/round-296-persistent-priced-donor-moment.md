# A signed donor count forced by the priced receiver in both lag windows

A fixed positive mass of receivers exceeding the lowered original price forces a large set of actual donors with the matching response sign. On each donor in that set, the masked displacement has the same sign for at least \(15/16\) of the lags in each original window, on each physical floor. The forcing persists after an adaptive deletion of order \(\sqrt n\) donor sites. It also gives a fourth-moment condition on the price-weighted receiver after deleting all repetitions and short affine relations. This draft awaits independent review. [Physical sender and first gate](../../research/gpt-physical-sender-squared-receiver-mass-296.md) · [Terminal-source fourth-moment argument](../roadmaps/delayed-window-receiver-fourth-moment.md)

## The test on actual receivers and donors

Use the genuine physical class, counting norms, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\), \(G=\log(2+T)\), and \(H=\|g\|\ge\varepsilon N\). Let \(v=g/H\), \(S=\operatorname{supp}g\), and \(\theta=\eta(b-a_0)/\sqrt n\). Use \(U=A_b-A_{a_0}\), the original R283 multiplier \(a\), \(\psi=a_{\rm keep}U\) and \(Y=-K\psi\). The two original lag windows are \(J_1=[1,\lfloor q/4\rfloor]\) and \(J_2=[\lceil3q/4\rceil,q]\) inclusive. For floor \(r=0,1\) let
\[
 D^r_k=a(x^r_{a_0-k}-x^r_{b-k}).
\]
These use the untrimmed original multiplier in each window, while the common reference \(\psi\) uses the R295 endpoint cut.

Fix \(0<\delta<1\) and \(0<\beta_0\le1\). Let \(B\subseteq S\) consist of rows on which \(Y_i>h_i:=\pi_i+(1-\delta)g_i\), with \(\beta=\sum_{i\in B}v_i^2\ge\beta_0\). Use the positive probe \(f_i=\mathbf1_B(i)H v_i^2/h_i\), so \(\langle f,Y\rangle\ge H\beta\) and
\[
 \|f\|\le(1-\delta)^{-1},\qquad
 \|f\|_1\le4H\beta/\theta\ll_\eta n^{1/4}.
\]
These follow from \(h_i\ge(1-\delta)g_i\) and \(\pi_i\ge\theta/4\), with the full original \(\pi_i\) defining \(f\).

There are positive constants \(c,\gamma\), depending on \(\eta,\varepsilon,\delta,\beta_0\) and the fixed energy bounds, such that for sufficiently large primes at each fixed \(M\) the following holds. For at least one \(\sigma\in\{1,-1\}\), there is a set \(D_\sigma\) of at least \(c n/\|f\|_1^2\) sites with all the following properties:

- \(\sigma\psi_j>0\) and \(-\sigma\sqrt n(Kf)_j\ge\gamma N\) on \(D_\sigma\).
- For each site in \(D_\sigma\) and for each of the four pairs of window and floor, at least \(15/16\) of its lags have \(\sigma D^r_k(j)\ge|\psi_j|/4\) and \(a_j x^r_{s_\sigma-k}(j)\le-|\psi_j|/4\), where \(s_+=b\) and \(s_-=a_0\).
- \(\sum_{j\in D_\sigma}-(Kf)_j\psi_j\ge cN\), and \(\|\mathbf1_{D_\sigma}\psi\|\ge cN\).

The same statements hold after first deleting any donor set of size at most \(c n/\|f\|_1^2\), with the constants decreased if needed. The sign may be selected after that deletion. In particular the deletion size and the surviving count are at least a constant times \(\sqrt n\). Their scales improve when this actual price-weighted probe has smaller first norm.

## Why the same donors work in both windows

Choose \(L=\lfloor\omega a_0\rfloor\) with a fixed small \(\omega>0\). The jointly shifted cold states \(u_s=x_{s+b-a_0}-x_s\), for \(a_0-L\le s\le a_0\), obey the original same-floor midpoint drop
\[
 2(\mu_{s+b-a_0}-\mu_s)^2\le\|u_s\|^2-\|u_{s+1}\|^2,
 \qquad \mu_s=\langle\mathbf1/\sqrt n,A_s\rangle .
\]
The sum is \(O(N\sqrt L)\) from same-map drift and the energy bound. Some actual start \(s\in[a_0-L,a_0)\) therefore satisfies \(\mu_s+\mu_{s+b-a_0}=O_\omega(1)\), since the late mean is \(O(1)\). Define \(D_*=a_{\rm keep}(A_{s+b-a_0}-A_s)\). Negative factors are 1-Lipschitz and nonnegative, so
\[
 \|\psi-D_*\|\ll\sqrt L,\qquad \|D_*\|\ll N,\qquad
 \|D_*\|_1\ll_\omega\sqrt n,\qquad
 \|D_*\|_{4/3}\ll_\omega n^{1/4}N^{1/2}.
\]
The shift and \(D_*\) only estimate the original priced test. Both actual windows still use \(D_k^r\). [Jointly shifted activation bound](round-296-price-weighted-receiver-first-norm.md)

Write \(k_f=Kf\), \(e_0(j)=|\psi_j-D_*(j)|\). With \(C_s\) the cold positive factor, use
\[
 E^r_k(j)=a_j\sum_{s\in\{a_0,b\}}
     \big(C_s(j)+|x^r_{s-k}(j)-x_s(j)|\big),\qquad
 e_1(j)^2=\sum_{r=0}^1\sum_{\ell=1}^2
    \frac1{|J_\ell|}\sum_{k\in J_\ell}|E_k^r(j)|^2 .
\]
Then \(\|e_1\|=o_M(N)\). The corresponding R283 bound for the cold expression is \(O_\eta(M^3 N/q+\sqrt q)\), and the same-start warm difference increases it by \(O(1)\). Taking the indicated averages of squared errors uses uniform counting norms and needs no bound on a pointwise time maximum. [R283 lag and floor comparison](../../research/gpt-independent-audit-283.md) · [R295 kept sender](../../research/gpt-independent-audit-295.md)

The total work \(\langle-k_f,D_*\rangle\) differs from \(\langle f,Y\rangle\) by \(O(\sqrt L\|f\|)\). Discard nonfavorable rows with \(-k_fD_*\le0\), and any row where \(e_0>|D_*|/8\) or \(e_1>|D_*|/8\). The absolute work on the latter two sets is at most \(8\|f\|(\|e_0\|+\|e_1\|)\) by Cauchy–Schwarz and contraction. Taking \(\omega\) small in terms of the fixed margin \(H\beta_0/N\ge\varepsilon\beta_0\) and then taking \(p\) large pays these errors with less than a fixed share of that margin. The rows with \(|k_f|<\gamma N/\sqrt n\) cost at most \(\gamma N\|D_*\|_1/\sqrt n\), which is another small share for a fixed sufficiently small \(\gamma>0\).

On the retained rows, \(\psi_j\) has the sign of \(D_*(j)\) and magnitude between \(7|D_*(j)|/8\) and \(9|D_*(j)|/8\). Also \(a_{\rm keep}(j)=a_j\) because \(D_*(j)\ne0\), so \(\psi_j=a_jU_j\). In each window and floor the fraction of lags with \(E_k^r(j)>|D_*(j)|/2\) is at most \(1/16\). On all other lags, \(|D^r_k(j)-\psi_j|\le E_k^r(j)\). Also \(A_{s_\sigma}(j)\ge|U_j|\) for the sign \(\sigma=\operatorname{sign}\psi_j\), so \(a_jx^r_{s_\sigma-k}(j)\le-|\psi_j|+E_k^r(j)\). The two asserted margin bounds now follow from \(7/8-1/2=3/8\) and \(|\psi_j|\le9|D_*(j)|/8\). The flatness bound
\[
 \sum_{j\in A}|k_f(j)D_*(j)|
   \ll N\frac{\|f\|_1\sqrt{|A|}}{\sqrt n}
\]
applies to any set \(A\). It pays the stated initial adaptive deletion and, after splitting the remaining work by sign, gives the count lower bound for the surviving sign. On that sign group, replacing \(D_*\) by \(\psi\) retains at least \(7/8\) of the work. Contraction of \(K\) then gives the \(\psi\)-norm lower bound by Cauchy–Schwarz. In particular the average, over each original window on either floor, of the squared negative depths at the selected endpoint on these donors is at least \(cN^2\). For the negative donor sign this forces an order \(N^2\) cold prefix energy, since every prefix window state is within \(\sqrt{2q}=o(N)\) of \(x_{a_0}\) in counting norm.

## A fourth-moment requirement after dropping strong responses

Let \(Z\) be any deletion set of at most \(c\sqrt n\) outputs. The work of the surviving group even with \(D_*\) is at least \(cN\). Hölder with the bound on \(\|D_*\|_{4/3}\) implies, for the same \(\sigma\),
\[
 \frac1n\sum_{j\in D_\sigma\setminus Z}(\sqrt n |k_f(j)|)^4\gg \sqrt T .
\]
Thus the fourth moment on all outputs outside \(Z\) is at least the same amount. The surviving donor group can be adaptive in \(f,Y\) and the windows. The arithmetic moment below averages all outputs outside \(Z\), so its entrywise control only pays for \(Z\).

Put \(k_{ji}=\sqrt n K_{ji}\) and \(m_Z(i_1,i_2,i_3,i_4)=n^{-1}\sum_{j\notin Z}\prod_{\nu=1}^4 k_{j,i_\nu}\). In the expansion of this fourth moment the entire repeated-center part is \(O(1)\) in absolute value. Pointwise it is the polynomial \(6X^2p_2-3p_2^2-8Xp_3+6p_4\), where \(X=\sqrt n Kf\) and \(p_r(j)=\sum_i(f_i k_{ji})^r\). The entry bound and \(\|f\|=O(1)\) bound \(p_2,p_3,p_4\), and \(n^{-1}\sum_j X_j^2\le\|f\|^2\). The complete distinct-center estimate gives \(m_Z=O(p^{-1/2})\) per distinct tuple even with the deletion, since the lost terms cost \(O(|Z|/n)\).

For integer \(L_{\rm aff}\), discard every distinct tuple satisfying any nonzero relation \(\sum_\nu a_\nu i_\nu=0\) in the cyclic group with \(\sum_\nu a_\nu=0\) and \(\max_\nu |a_\nu|\le L_{\rm aff}\). The cost is \(O(p^{-1/2}L_{\rm aff}^4\|f\|^2\|f\|_1^2)=O(L_{\rm aff}^4)\). For each of \(O(L_{\rm aff}^3)\) coefficient choices, fix two indices and bound the other two weights via the counting norms after pushing them forward under the two nonzero coefficients. Those norms cost at most \(\sqrt{L_{\rm aff}}\|f\|\) each. Thus for \(L_{\rm aff}=o(T^{1/8})\) the signed weighted sum over the remaining distinct tuples is \(\gg\sqrt T\). Its probe uses the complete price and an arbitrary successful receiver subset. The sign-persistent donor work and count are additional necessary conditions arising before the tuple expansion. [Reviewed complete moment](../../research/gpt-independent-audit-275.md) · [Short relation argument](../roadmaps/delayed-window-receiver-fourth-moment.md#short-relations-can-also-be-removed)

For example, an independent \(o(\sqrt n)\) count for the donors meeting the sign, response, and lag conditions, uniformly for these positive probes of mass \(\beta\ge\beta_0\), would give \(b_\delta\ge1-\beta_0\) in the genuine large-prime family. Alternatively an \(o(\sqrt T)\) upper bound for the distinct weighted sum would suffice. These are potential routes to an independent lower bound, still to be proved. The complete signed first gate on the complement of any exclusion retains its original price, Gram term, residual warm sector and full-mask projection.

## Finite replay

The \(p=389\) Arb replay uses the earlier finite mask and exact prices, with illustrative early and late lags \(1\) and \(2\) on both floors. At \(\delta=1/4\), sixteen of eighteen rows exceed threshold, carrying squared receiver mass about \(0.9997683\). The actual \(\psi\) yields 28 positive-sign donors with \(\sqrt n|Kf|>0.03\), whose signed displacements and masked late negative depths on all four samples exceed \(|\psi_j|/4\). These donors carry about \(0.2670695\) of signed work, with at least \(0.1845790\) after dropping any four. On the adaptive complement of the four strongest responses the whole fourth moment is about \(4.1539242\), of which \(0.2757199\) comes from distinct centers. This finite fixture illustrates the tests. The synchronized shift, adaptive deletion scale and the large-prime moment requirement use the analytic bounds above. [Arb replay](round-296-persistent-priced-donor-moment-check.py)
