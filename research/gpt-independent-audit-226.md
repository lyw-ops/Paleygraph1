# Independent mathematical review of R226

The isolated reviewer checked the [frozen projected-translate report](gpt-actual-opposite-leakage-226.md), SHA-256 77f74aaea50a9a0d576be60cc8fe196d1684e29b9e0f6d5a77cb7b2216d4c073.

- The complete character moment has absolute \(O(b/\sqrt p)\) error for the needed logarithmic degrees: the expansion has absolute coefficient sum one and distinct quotient centers give disjoint lifted Gauss pairs. The degree-dependent bound comes from [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). The independent tilt mean and the diagonal/contact correction terms in (5) pass.
- At most \((\log p)/12\) shifts force \(w_0\le5/(4\sqrt2)+o(1)\) for nonnegative trials. Below logarithmic size the sharper bound in the source also holds. The resulting fixed positive leakage on the sign \(r_\sigma\ge1\) defeats the later-offset budget. The padding lower bound is for sparse signed trials of mark at least \(15/16\); it does not exclude general nonlinear repairs.
- For unrestricted signed coefficients and mark at least \(15/16\), the total-variation lower bound is \(\Omega((m_d+n^{-1/2})^{-1})\), hence \(\Omega(\sqrt n)\) in the fast-vanishing defect branch. It does not imply an output-energy lower bound. The independently checked [coordinator complement](codex-dense-projected-representation-226.md) shows how every already feasible row has a nonnegative representation with \((1+o(1))\sqrt n\) variation in that branch. It is not a construction of a feasible low-leakage row.

No mathematical correction was required, no numerical replay was performed, and the actual energy cap and credited tail remain open.
