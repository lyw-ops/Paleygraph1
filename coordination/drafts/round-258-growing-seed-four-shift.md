# Growing seed groups with arbitrary internal offsets

Supplement to the [seed coarsening calculation](round-258-seed-coarsening.md) and the R258 investigator's bounded-atom prime calculation. This draft uses the same genuine orbit and signed comparison. It replaces the common offset hypothesis on the seed blocks with an energy-dependent cardinality bound. It awaits independent review.

Let \(\mathcal G\) be any partition of the actual receiver support \(S\), let \(m=\max_G|G|\), and let \(P_2=\sum_G\binom{|G|}{2}\le ms/2\), where \(s=|S|\). For every unordered within-seed pair of distinct indices \(\{i,j\}\), use the row \(b_{ij}(h)=k_{h-i}k_{h-j}\). Its squared norm is \(O(1/n)\) by flatness. For distinct unordered pairs the inner product satisfies \(O(n^{-3/2})\), including pairs sharing one index. Indeed, in the shared-index case the Haar moment has powers \(2,1,1\) and vanishes because a single center has power one and mean zero. In the disjoint case powers are \(1,1,1,1\). In both cases the fixed-degree shifted Gauss comparison from [the receiver fourth-moment calculation](../roadmaps/delayed-window-receiver-fourth-moment.md#four-shift-upper-bound), using [Katz, 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84), applies term by term. The normalized fourth moment has error \(O(p^{-1/2})\), and the switch to unnormalized counting rows divides by \(n\).

For \(A=K(M_t-\bar m I)K\), the row Gram bound and \(\|m_t-\bar m\|^2\le n\) show
\[
 \sum_G\|A_{GG}\|_{\rm Frob}^2\ll 1+P_2/\sqrt n,
\]
including the squared-column diagonal bound. Writing \(d_G=\ell_G^*A_{GG}(U_t)_{GG}v_G\), Cauchy over seeds yields
\[
 \sum_G|d_G|\ll \sqrt{m/n}\sqrt{1+P_2/\sqrt n}.
\]
The distinct-label and two-label parts of the centered Bernoulli polynomial in the [coarsening proof](round-258-seed-coarsening.md#prices-on-the-same-coloring) need no offset hypothesis. Consequently, with the remainder and leading price chosen on the same coloring, the total coherent centered price is
\[
 O_\eta\!\left( T\sqrt{L/n}+T\sqrt{m/n}+m\sqrt{E_b}\,n^{-1/4}+(L/n)T\|k_S\| \right).
\]
Here the last term pays Gram inversion, and \(s\ll_\eta nE_b/T^2\) bounds the pair contribution. The leading price still has the extra deterministic term \(O_\eta(T(m/\sqrt n)\|k_S\|)\). Select \(L=\lfloor\sqrt n/\log^2(2+T)\rfloor\). For example, seed sizes \(m=o(T^{1/2})\) are admissible uniformly up to \(E_b\le8T\), and \(m=o(T^{3/4})\) are admissible on \(E_b=O(\sqrt T)\). Except for the growing seed contribution, the price and cap have the same scale as R258. In particular the internal offsets may be chosen after observing the actual orbit, provided the seed partition is fixed before coloring.

This estimate does not give a useful seed construction with small actual leakage. The genuine signed common exterior response and the original debit still need a quantitative estimate.
