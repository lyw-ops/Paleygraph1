# Synchronized endpoint strips on the true time-retained set

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. Use the physical class and every original debit of [R281 (10)](../../research/gpt-signed-even-bottom-overlap-281.md). Fix sufficiently large \(M\) before taking the qualifying prime limit. Use the true occupation set \(\mathcal P=\{W\le M^3|U|\}\), where \(U=A_b-A_a\) is the cold negative-factor change. Denote both actual states by \(x_t,z_t\), with positive factors \(C_t,c_t\) and marked plus bulk floors as in [R279](../../research/gpt-signed-retention-rate-gap-279.md). Nothing below recomputes \(W\), the sending sets \(E,C,L\), the actual mask \(m_0\), the receiver or the signed time correction.

Let \(q=\lfloor a/G^8\rfloor\) and \(\kappa=G^{-1}\), where \(G=\log(2+T)\). Eventually \(q\to\infty\). There is one actual subset \(R\subset\mathcal P\) of nonzero changes with
\[
 \|\mathbf1_{\mathcal P\setminus R}U\|=O_{\eta,M}(T^{1/4}G^{-2}).     \tag{1}
\]
For every \(j\in R\) and every \(0\le k\le q\), put \(X_k=x_{b-k}-x_{a-k}\), \(Y_k=z_{b-k}-z_{a-k}\). Then \(|X_k(j)+U_j|,|Y_k(j)+U_j|\le\kappa |U_j|\). If \(U_j>0\), both actual states at \(b-k\) are at most \(-|U_j|/2\). If \(U_j<0\), both states at \(a-k\) are at most \(-|U_j|/2\). The cold and warm secant slopes across the paired times differ from \(-1\) by at most \(2\kappa/(1-\kappa)\). In addition, writing \(\Delta C_k=C_{b-k}-C_{a-k}\) and \(\Delta c_k=c_{b-k}-c_{a-k}\),
\[
 U_j\Delta C_k(j)\le0,\qquad
 [U_j\Delta c_k(j)]_+\le 2/(nT),\qquad j\in R.                      \tag{2}
\]
These are signed tests on the endpoints of a synchronized lag. In particular the possible positive warm error summed over all retained sites and these times is \(O(q/T)\), even with nonnegative multipliers bounded by one. This sign is in a physical product with \(U\); a Paley-transported probe need not have that sign.

## A common bound for all the paired times

For \(s=a,b\), form the following nonnegative rows and sum them into one row \(e\) across both choices of \(s\):
\[
 \max_{0\le k\le q}|x_{s-k}-x_s|,\quad
 \max_{0\le k\le q}|z_{s-k}-z_s|,\quad
 \max_{0\le k\le q}(C_{s-k}+c_{s-k}),\quad
 \max_{0\le k\le q}|z_{s-k}-x_{s-k}| .
\]
All maxima are coordinatewise. For the early variations, cover an interval ending at \(a\) of dyadic length between \(q\) and \(2q\). The zero-start lag bound gives squared norm \(O(2^\nu)\) on each edge of length \(2^\nu\). The sum of these squares over the disjoint edges at a level is \(O(q)\). Telescoping a binary path from the endpoint and taking a triangle inequality over levels gives a maximum-row norm \(O(\sqrt q\log(2+q))\). This is valid for both floors. The terminal variations have maximum-row norm \(O(qT^{-1/4})\) by summing the late speed bounds. The cross-floor row is bounded by the two variation rows and the same-start discrepancy at each endpoint, of norm \(O(1)\). This uses the [lag-envelope argument](../roadmaps/delayed-window-persistent-endpoint-split.md#fixed-rows-for-two-time-blocks), the [warm same-start bound](../../research/gpt-signed-real-mark-warm-ledger-274.md), and the [midpoint speed argument](../../research/gpt-signed-depth-band-comparison-276.md).

By Lipschitz continuity of the positive factors, each positive maximum is at most the mean of the factors on the preceding \(q\) times plus twice the two variation rows. Those two means are each at most \(W/q\) pointwise. Hence
\[
 \|\mathbf1_{\mathcal P}e\|
 \ll_{\eta,M} T^{1/4}/q+\sqrt q\log(2+q)+qT^{-1/4}+1
 \ll_{\eta,M}T^{1/4}G^{-3} .
\]
Take \(R=\{j\in\mathcal P:U_j\ne0,\ e(j)\le\kappa |U_j|\}\). This proves (1). Marked coordinates are absent eventually. The cold state is \(O(G)\) in sup norm through time \(b\) by the [genuine column bound and forward mean](../../research/gpt-cold-binary-marking-260.md#the-prime-bound-on-exceptional-receiver-columns). The cold marked factors have product one, so the marked \(W\) is at least a constant times \(a/G\), whereas \(M^3|U_0|=O(M^3G)\).

The exact endpoint identity is \(U+x_b-x_a=C_b-C_a\). The definition of \(e\) gives the two uniform bounds for \(X_k+U,Y_k+U\). For \(U>0\), \(A_b\ge U\) and \(x_b=C_b-A_b\le C_b-|U|\). The state variation and cross-floor rows show that both late states are at most \(-(1-\kappa)|U|\). For \(U<0\) use \(A_a\ge |U|\) at the early times. On the bulk the cold positive factor is exactly zero at the corresponding negative endpoint. For the warm factor there use \(c_t(\phi^w(z_t)-z_t)/2=1/(nT)\), and the second factor is at least \(|U|/2\). This gives (2). The two secant remainders are exactly \(2\Delta C_k,2\Delta c_k\), and both denominators have magnitude at least \((1-\kappa)|U|\).

The sum of absolute secant remainders over \(1\le k\le q\) is at most \(2W\) pointwise for each floor. The \(k=0\) term costs at most \(2\kappa |U|\) on \(R\). Combining that sum with the pointwise maximum \(2\kappa|U|\) yields
\[
 \sum_{k=0}^q\left(\|\mathbf1_R\Delta C_k\|^2+\|\mathbf1_R\Delta c_k\|^2\right)
 \ll_{\eta,M}T^{1/2}/G.                                             \tag{3}
\]
The exact lag recurrence on centered states is \(X_{k-1}=Q_-X_k+K\Delta C_k\) for \(1\le k\le q\), with the corresponding warm recurrence. The counting norm of the average of the interior forcing rows on \(R\) is at most \(O_{\eta,M}(T^{1/4}/q)\) by the pointwise absolute sum. The signed contribution from the complement of \(R\) remains in each recurrence.

## Consequence for the physical lift

On the actual set \(E\cup C\), one may test the physical endpoint source \(U^{\rm loc}=\mathbf1_{E\cup C}U\) using
\[
 -\mathbf1_{(E\cup C)\cap R}\frac1q\sum_{k=1}^q X_k
\]
in its place, at counting-norm cost \(O_{\eta,M}(T^{1/4}G^{-2})\). This follows from (1) and the bound by \(e\) for the difference on \(R\). Against the complete Gram contraction \(K\operatorname{diag}(\mathbf1_E m_0)K\) the price is subcritical. If using the lift replacement of the [individual coefficient-cut draft](round-281-physical-lift-coefficient-cut.md), it can be made in the complete contraction before any entry or displacement cuts. This result supplies actual synchronized, almost negative secants for the sender profile. A signed upper bound for its transported interaction with the original receiver and exact debit remains open.

## Finite checks

An in-memory extension of the frozen R279 constructor checked the exact endpoint identity, preceding-time inclusion in \(W\), and discard inequality on the eight archived finite inputs at each of \(M=2,4\) and \(q=\min(a,2)\). A separate outward check at \(p=2069,M=4,q=1\) with tolerance \(0.45\) retained two early-negative and eight late-negative senders. It verified their strict cold and warm sign, both secant bounds and the signed floor price for each paired time. Those finite window parameters exercise the identities. The analytic rates use \(q=\lfloor a/G^8\rfloor\) and \(\kappa=1/G\) in the prime limit.
