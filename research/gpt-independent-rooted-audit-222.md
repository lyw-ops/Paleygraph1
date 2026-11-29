# Independent review of the R222 rooted-prefix lane

The isolated Codex reviewer `/root/r222_independent_review`, without author context, reviewed the [frozen Claude report](native-claude-rooted-prefix-222.md) at SHA-256 `ca98473648707bcefeb4319122bff5f9268b50132389a24e7d9b201a556b5e76`. This records the reviewer's findings as summarized by the coordinator. The frozen author report is unchanged.

## Confirmed scope

- The fractional maximum, its uniqueness, and the quadratic objective with coefficient \(m_d/2\) follow from complementary pairing. Comparing two means proves monotonicity of the contact mark and bulk energy independently of support switches.
- The parametric quadratic program is piecewise affine in its unique negative vector. Validity of each active-set candidate is a closed interval given by linear feasibility and multiplier conditions; uniqueness glues the finitely many pieces. The bulk variables in this argument are extended by zero at the root.
- At every \(0<\theta<1\), the lower sandwich is \((1-\theta)^2\sqrt n\,d^2/(T E_{\theta d})\) and the upper sandwich is \(\sqrt n\,d^2/(T E_d)\). As a result, through primes \(p\equiv1\bmod4\), bilateral fixed-offset divergence is equivalent to \(E_{p,\sigma}(D)=o(n^{1/6})\) at every fixed \(D>0\), and also at a common shrinking offset for the two signs. The actual uncapped means and mass normalization are unchanged.
- A rooted upper bound \(\mathcal R\le L\) on a fraction \(\varphi\) of \((0,d)\) gives \(E_{2d}\le2r_\sigma^2L/\varphi\). Conversely \(E_{\theta d}\le L\) gives \(\mathcal R(s)\le L/a_d^2\) on \((\theta d,d)\). These shifted-offset comparisons do not assert comparability at the same offset. The optional dual is restricted to positive denominators, with value zero when there are none; feasibility forces zero numerator for a zero denominator.

## Corrections to the frozen author report

1. The vanishing implications require ratios: \(E_D/\sqrt T\to\infty\) implies \(F(D)\to0\); and \(F(D)\to0\) implies \(E_{\theta D}/\sqrt T\to\infty\) for every \(0<\theta<1\). A positive-fraction lower bound \(E_d\ge c n^{1/6}\) along an eligible prime subsequence gives bounded \(F(d)\), which would already refute \(S^-\). It does not imply \(F(d)=o(1)\) without the divergent energy ratio.
2. In the physical form, the equivalent mean square averages over all \(n\) eigenvalues of the unit-diagonal matrix, including zeros. It equals \(E_d+x_d^2\); the nonzero-only average multiplies it by \(n/\operatorname{rank}M_d\).
3. Matching \(m=2/T\) identifies the R221 regularizer but does not imply this value occurs on the positive-mean path at every fixed prime. For the plus sign at \(p=13\), the endpoint of the positive-mean path at mean zero has \(m=2\sqrt6/5<2/T\); positivity of the mean only lowers \(m\). The statement needs no such attainment for the energy equivalence.

## Replay and open items

The reviewer did not audit the broader support-exit claims, the two-copy return formula, or the finite certificates. Separately the coordinator reran the four-prime, two-sign floating-point check and obtained byte-identical output. All 48 displayed sandwich comparisons and 40 rooted-versus-full-energy comparisons passed. The coordinator also replayed the archived unmarked-constant check at \(p=997\) for both signs. These numerical checks are scoped as reported and imply no uniform estimate.

The prime-uniform contact-energy bound and the first credited delayed tail are open.
