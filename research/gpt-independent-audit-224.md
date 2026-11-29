# Independent R224 mathematical review

The isolated Codex reviewer checked the [frozen two-step report](gpt-masked-two-step-224.md) at SHA-256 09153050d9e5f21374a43dc4b557fdc592075177adbb71403fb5d3cb8a29abdb. The scoped deductions pass. No numerical replay was needed.

- Normalize each of the Paley columns by \(n/\sqrt p\). A matching gives independent centered products in the Haar comparison, and the moment expansion has absolute coefficient sum one. The [fixed-degree Katz estimate](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) yields \(O_s(p^{-1/2})\) before restriction to the mask. Jensen with \(s=2\) bounds the maximum matching by \(p^{1/4}\) at the stated threshold. Its endpoints give the vertex cover.
- For \(H=K_A^2\), \(0\preceq H\preceq I\) and \(H_{ii}\le pm/n^2\), so the cover bounds the ordered large-transfer squared mass by \(O(m/n^{3/4})\). The degree-\(D\) removal shifts the entry threshold by at most \(2Dp/n^2\); both the cover and the mass bound persist there.
- The true contact retains its Rayleigh quotient, so the squared operator carries pairing at least \((1-o(1))E_d\). The diagonal, large transfers and small positive transfers each cost \(o(E_d)\), leaving (3) on the ordered positive intermediate pairs. The even site removal is also valid: it loses at most \(O(n^{1/4})=o(E_d)\) squared contact mass.
- The planted arbitrary even mask gives one order \(m/n\) transfer, not an actual-contact counterexample and not a nonvanishing fourth trace. Its fourth trace contribution is \(O(m^2/n^2)\).

For reuse: an unweighted Frobenius upper bound must be below \(1\) by a fixed gap, uniformly on the hypothetical subsequence. Pointwise strict inequality approaching \(1\) is insufficient. The intermediate positive-transfer estimate, \(E_d=O_d(T)\), the stronger \(S^-\), and the actual credited tail remain open.
