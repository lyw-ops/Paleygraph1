# Cumulative forcing on the actual endpoint windows

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Keep the [R283 selection and full price](../../research/gpt-signed-priced-donor-pairs-283.md), the original frozen receiver \(\nu\), and the same order of limits with \(M\) fixed through the qualifying-prime limsup. Use the actual lag \(y_k=x^\circ_{b-k}-x^\circ_{a_0-k}\) and positive and negative factor differences \(B_k=C^\circ_{b-k}-C^\circ_{a_0-k}\), \(D_k=A^\circ_{b-k}-A^\circ_{a_0-k}\) for either floor. Write \(N_T=T^{1/4}\), \(a=\mathbf1_E m_0\) and \(U=A_b-A_{a_0}\) from the cold orbit. The [paired-lag dissipation](round-284-lag-dissipation-priced-forcing.md), (1)–(2), applies at any \(q'\le\lfloor a_0/G\rfloor\) with \(\mathscr D_{q'}\ll N_T\sqrt{q'}\).

## All positive \(U\) donors in the ranked lag window

For \(q=\lfloor a_0/G\rfloor\), let
\[
 e_{\rm late}=|x_b^w-x_b|+\sum_{t=b-q}^{b-1}(|x_{t+1}-x_t|+|x^w_{t+1}-x^w_t|).
\]
The [same-start comparison](../../research/gpt-signed-real-mark-warm-ledger-274.md) and [speed bound for each floor](../roadmaps/delayed-window-terminal-occupation.md#末端速度) give \(\|e_{\rm late}\|\ll 1+qT^{-1/4}\ll N_T/G\) eventually. On \(E_+=E\cap\{U>0\}\) outside the mark, \(x_b=-A_b\le-U\). Thus at sites with \(e_{\rm late}\le U/2\), both actual terminal states \(x^\circ_{b-k}\) are at most \(-U/2\) for every \(k\le q\). On the complement of this inequality \(\|U\|\) restricted to \(E_+\) is at most \(2\|e_{\rm late}\|\). The accumulated \(\sum_k|B_k|\) there is at most \(W\le M^3|U|\) pointwise. If \(E_+\) contains the mark, its \(|U|\) is at most \(M/(4\sqrt T)\) by the original height cut, and the same occupation bound pays it.

On a stable bulk site the cold late positive factor is zero. When \(B_k\ne0\), the cold early negative factor vanishes, so \(U|B_k|\le2|D_kB_k|\). For the warm floor put \(\tau=1/(nT)\). If \(A^w_{a_0-k}\le A^w_{b-k}/2\), then \(|D_k|\ge U/4\). Otherwise \(C^w_{a_0-k}\) and \(C^w_{b-k}\) are each at most \(4\tau/U\) by the warm factor product. Thus on these sites both floors satisfy \(U|B_k|\le4|D_kB_k|+4\tau\). Writing \(L_+=\mathbf1_{E_+}\sum_{k=1}^q |B_k|\), the stable part of \(\|L_+\|^2\) is at most \(M^3(2\mathscr D_q+4q/T)\), by the occupation bound and the two-point dissipation. Adding the unstable part gives
\[
 \|L_+\|\ll_{\eta,M}N_TG^{-1/4}.                                      \tag{1}
\]
This controls unnormalized cumulative forcing over every positive-\(U\) donor, including \(E\cap S\) since \(U>0\) on the actual receiver. There is no sign restriction on the actual early state and no early donor trimming for (1). In the long-window positive-sector remainder of the preceding draft, one can include these donors with the already paid per-lag strips. Any remaining physical source of that projected term is at \(U<0\) outside the per-lag strips. Sites with \(U=0\) in \(E\) have no forcing by \(W\le M^3|U|\).

## Shorter separated lags pay the whole masked sum

Set \(q_s=\lfloor a_0/G^8\rfloor\). This still tends to infinity. Each actual state \(x_t^\circ\) has \(\|x_{t+h}^\circ-x_t^\circ\|^2\ll h\). For \(t=a_0,b\), the coordinatewise maximum of \(|x^\circ_{t-k}-x^\circ_t|\), \(0\le k\le q_s\), has norm \(O(\sqrt{q_s}\log(2+q_s))=O(N_T/G^3)\). Indeed cover a dyadic-length interval ending at \(t\) of length between \(q_s\) and \(2q_s\). At each level the squared norms of the disjoint grid increments sum to \(O(q_s)\). Any path from \(t-k\) to \(t\) uses at most one grid increment at each level, which bounds the maximum by a sum of level maxima. This is the same lag-envelope argument as in the [common strips calculation](round-282-low-occupation-endpoint-strips.md).

Average the original preceding positive factors for each floor and endpoint. Their nonnegative sum is at most \(W\). Thus the endpoint positive factors restricted to \(E\) have norm \(O_{\eta,M}(N_T/q_s+N_T/G^3)\). The warm/cold negative-factor differences at the two fixed endpoints have norm \(O(1+T^{-1/2})\) by same-start comparison and the fixed-state floor bound. Combining these rows with the four state maxima gives one common nonnegative envelope \(e_s\) on \(E\) of norm \(O_{\eta,M}(N_T/G^3)\). At every \(k\le q_s\) it bounds both \(|D_k-U|\) and \(|B_k|\), for either floor. On \(R=E\cap\{U\ne0,\ e_s\le |U|/G\}\) excluding the mark, \(|D_k|\ge(1-G^{-1})|U|\). On \(E\setminus R\), the discarded \(U\)-norm is \(O_{\eta,M}(N_T/G^2)\), including the mark at its original height bound.

With \(L_s=\mathbf1_E\sum_{k=1}^{q_s}|B_k|\), the good part has squared norm at most \(M^3\mathscr D_{q_s}/[2(1-G^{-1})]\). This uses the same pointwise occupancy and dissipation argument as (3) of the preceding draft. The bad part has norm at most \(M^3\|\mathbf1_{E\setminus R}U\|\), since the bad set is common across the short window. As \(\mathscr D_{q_s}\ll N_T^2/G^4\),
\[
 \|L_s\|\ll_{\eta,M}N_T/G^2.                                          \tag{2}
\]
In particular this pays the cumulative sum after multiplication by \(a\), even with bounded real time- and site-dependent coefficients before the sum.

For scalar coefficients \(\alpha_k\) with uniformly bounded supremum and total variation, put \(B_\alpha=\sum_{k=1}^{q_s}\alpha_k B_k\). Abel summation with \(Q_-B_k=-Q_-(y_{k-1}-y_k)\) gives \(\|Q_-B_\alpha\|\ll\sqrt{q_s}=O(N_T/G^4)\), keeping endpoint terms and subtracting \(y_0\) in the differences. Also \(\|JB_\alpha\|\ll\sqrt{q_s\mathscr D_{q_s}}=O(N_T^2/G^6)\) by (1) of the preceding draft. The original mask satisfies \(\|aj_*\|\ll_{\eta,M}N_T^{-1}\). In \(K=I-2Q_--J\) and \(Q_+=I-Q_--J\), all terms after multiplying by \(a\) are now bounded. In particular
\[
 \|K(a K B_\alpha)\|+\|K(a Q_+ B_\alpha)\|
       \ll_{\eta,M}N_T/G^2.                                          \tag{3}
\]
This concerns bounded-variation sums of endpoint forcing over the shorter windows, including the genuine terms with a Paley operator **before** the sender mask. With the fixed \(\nu\), (3) is subcritical in a mixed score against a genuine \(O(N_T)\) source on the other leg. For this shortened window the remaining boundary or interior occupation field still needs its signed price.

The shortened actual early and late means use the same quarter-window definitions with \(q_s\) in place of \(q\). By R283 (8), both are \(o_{\eta,M}(N_T)\) from the same physical source \(aU\), just as the original longer means are. The fixed receiver bound \(1/H\) and R283 (11) transfer the complete score and the same indexed deletions to these shorter means with \(o_{\eta,M,\varepsilon}(N_T)\) error. The ranked longer-window comparison and the shorter one therefore have the same normalized excess. The physical price \(P_M^*\) stays in full, and the same receiver and deleted index intervals are used.

## Finite checks

An in-memory 1024-bit check rebuilt the frozen R279 orbits at \(p=53,97,181,389,2069\), \(M=4\), \(q=\min(a_0,3)\). It verified the actual cumulative \(W\) bound on all of \(E\), the stable bulk terminal sign for both floors, the pointwise factor-product comparison and its cumulative squared-norm bound. Some stable sites have nonzero cumulative forcing. These finite windows exercise the inequalities without establishing either asymptotic lag regime.
