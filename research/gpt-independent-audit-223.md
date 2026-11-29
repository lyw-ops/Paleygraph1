# Independent mathematical review of R223

The isolated Codex reviewer `/root/r222_independent_review` checked both frozen R223 reports independently of the author conversations. Both core deductions pass with their stated assumptions. No numerical replay is claimed.

## Energy and the deterministic contact band

The [energy report](gpt-fast-vanishing-energy-223.md) (SHA-256 `c3c0a9416cd822f255ad2e39fdf66b7b189ea0f62a2c04dd8310ea8a326cc987`) retains \(1-o(1)\) of the contact energy on an even bulk band of size \(o(n^{2/3})\) if \(E_d/T\to\infty\). The actual sector equation gives a signed Rayleigh quotient at least \(1-o(1)\). The unnormalized fourth trace has the same lower bound. Symmetric pair deletion of degree \(o(\sqrt n)\) costs \(o(1)\) in operator norm, and the count of short relations applies to composite \(n\) because a nonzero coefficient \(c\) has at most \(\gcd(|c|,n)\le L\) solutions once the other coordinates are fixed. The \(O(L^4m^3/n^2)\) deletion loss tends to zero at the chosen scale. The independent even-orbit random-mask control also passes; it is not a deterministic contact bound.

The optional upper-height cutoff checks in the regime \(E_d=o(\sqrt n)\). The coordinator verified [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84), where distinct shifted Gauss angles have fixed-degree nontrivial moment \(O(p^{-1/2})\). Distinct quotient centers give disjoint lifted pairs. Expansion uses at most eight distinct twists, and the counting normalization is \(\mathbb E_h|\sqrt n (Kz)_h|^4=n\|Kz\|_4^4\). The endpoint and contact hypotheses remain essential for the selected band.

## Actual low donors

The [donor report](gpt-actual-low-donors-223.md) (SHA-256 `5f07feebdf712abce08924ae9d4824c08109eb30ee1cf7a322b851e9b3483dc4`) passes. The full additive Paley matrix squared is \(pI-\mathbf1\mathbf1^\mathsf T\), and compression to the actual sets costs no norm. Under condition (5) of R222, the leading pinned term is \(x_d/2\) on each type of ratio. The actual positive bulk term is \(+x_d/2\) on opposite ratios and \(-x_d/2\) on same-sign ratios, with the two stated RMS errors. The exceptional set can depend on the earlier row and offset. The early-defect constraint (7) and the nonzero early multiplier consequence also pass at their stated quantifiers.

## Open

Both conclusions are necessary restrictions under explicit hypotheses. The deterministic four-cycle upper bound, actual donor deviation estimate, all-prime energy cap, stronger static criterion, and first credited tail were not proved. No nonzero-frequency Jacobi assignment was made.
