# Paley synthesis checkpoint after round 252

Scoped agent assessment following an independent zero-tool comparison, mathematical audit and exact replay. [Acceptance](../../research/round-252-acceptance.json) · [Coordinator record](../round-252.json) · [Independent audit](../../research/gpt-independent-audit-252.md).

## Question examined

Can a finite uniform forcing at the original hard width recover the unbiased stationary energy through the actual sign changes, and does that give a weaker requirement for the first credited tail?

## What we learned

- **uniform-mean-forcing** (new analytic comparison) — For every fixed \(H>0\), the signed marked statistic \(R_h=1-2\sinh(\xi_h-\xi_0)/h\) is comparable to \(E/T\) uniformly over eligible primes and \(0<|h|\le H\). Scaling the unbiased factors by reciprocal constants gives the weighted deficit identity. The term that can decrease \(R_h\) has weight \(e^{|t|}\), giving a uniform positive lower bound. At fixed \(p\) the centered one-sided tangent also recovers the R250 response with the appropriate signs at zero sites.
- **hard-mixed-response** (unchanged analytic criterion) — \(R_1=o(T^{-1/2})\), the R250 unsigned susceptibility estimate and the actual signed spectral-window estimate are equivalent through \(E=o(\sqrt T)\). R252 removes the need to take a small bias or control switch overshoot for this scalar test. The original prime-uniform saving stays open.
- **credited-terminal-tail** (unchanged proof obligation) — R227 and R220 provide a sufficient implication from \(E=o(\sqrt T)\). R220 D2 retains the full credit and gives the direct equivalent terminal hinge.

The rational \(p=5\) replay checks a nonzero bulk sign switch and its direction and weight. The inherited coherent Walsh reflection has \(R_1\asymp T^{-1/2}\) at the same width. These give a finite check and a separate model obstruction at the critical scale. The independent comparison recorded one actual study and no simultaneous research to classify. [After comparison](../shared-obligations/round-252-after.json)

## What resists

- **First credited tail** — cand:delayed-window-negative-tail remains open for every fixed η>0 as p≡1 (mod 4) runs over primes. With n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a and positive floor 1/T, R220 D2 requires Σ_{i≠0}(x_i−C_i−ηd)_+²=o(n^(7/6)), where x_i=(-y_b^0(i))_+, y_t^0=√n z_t^0 is the true zero-floor trajectory, and C_i=|y_a^0(i)|+Σ_{a<t<b}√n A_{+,t}^{1/T}(i) is the original credit. This is equivalent to the o(√n) tail in the original scaled spectrum.
- **Unbiased stationary condition** — cand:signed-mixed-boundary-saturation remains open: for p≡1 mod 4 prime, n=(p−1)/2, T=ceil(n^(1/3)), r=(4T+1)^−1, and fixed 0<θ<1/2 and β>0, the true R250 pairing |<KDj,D Π(A²+γ²I)^−1 PDj>| must be o(r^(-1/2)), with Π=1_{γ+r^(3/2+β)<|A|≤r^(1/2−θ)}. It is equivalent to E=o(√T), a sufficient (not known necessary) condition for the o(n^(7/6)) credited squared tail on [floor(√T),4T) at floor 1/T and every fixed positive threshold. Ordered nonzero-frequency Jacobi pairing is not started. The scalar \(R_1=o(T^{-1/2})\) is an equivalent test of this same obligation.
- **Ordered Jacobi phase and ordinary target** — The first credited tail remains open. The ordered nonzero-frequency Jacobi pairing is pending. The ordinary limit \(\vartheta(\overline{H_p})/\sqrt n\to1\) stays open through primes \(p\equiv1\pmod4\).

## Proposed next step

Return to the user's first credited-tail estimate by keeping the full occupation in D2 and using the actual history-dependent terminal witness. The finite bias comparison is mathematically new at fixed bias and leaves the proof requirement at its previous strength. The R250 true spectral window remains available as a backup. This is a proposal for a later batch.

**First proposed mission** `credited-terminal-adjoint`

On the original delayed window, can the actual positive-floor occupation appearing in D2 be paired with the zero-floor adjoint expansion of R218 to bound the signed credited terminal defect at o(n^(1/4)) in counting norm? For every fixed η>0 use the actual unit witness v proportional to (x−C−ηd)_+ off the root, with v=0 when the hinge vanishes. The target is −⟨y_b^0,v⟩/d−⟨C/d+η1,v⟩=o(n^(1/4)). Seek a cancellation using the full Paley operator that compares the adjoint contribution with the genuine positive occupation on the same receiver before taking absolute values.
R252 reduces susceptibility to a scalar at equivalent strength and yields no prime-uniform gain. D2 keeps the actual credit and is equivalent to the first ordered estimate. R218 removed the coarse input and a limited number of large terms but its signed fine terms retain the full cost. A pairing between those signed terms and the actual occupation would address that cost directly.
Use p≡1 (mod 4) prime, n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a, floor 1/T for the original occupation, and zero floor only for the D2 endpoint fields. Keep the endpoint debit, each actual sign, and every fixed η>0. Check correspondence with R218 equations (A), (B) and (J). Identify a new prime-specific cancellation handle at the required scale or a precise obstruction that distinguishes the full-credit argument from the unsigned or field-general one. Apply any claimed mechanism to the R218 opposite-square and coherent Walsh controls within their stated scope. Do not open the ordered nonzero-frequency Jacobi pairing.

- If supported — Audit that all error terms are o(n^(1/4)) at the same normalization and that the comparison applies to the actual receiver without an additional energy premise. A proved uniform result would settle the first credited tail.
- If refuted — Record exactly which cancellation fails and what source or receiver dependence is responsible. Preserve the full credited hinge and the R250 actual spectral criterion as a backup.
- If inconclusive — Preserve the current proof obligations. A regrouping of the signed sum or a finite computation will not count as progress on the uniform bound.


| Set aside | Reason |
| --- | --- |
| Another stationary forcing comparison at the same width | R251 loses its bulk information, and R252 reaches an equivalent scalar criterion. The current work needs a prime-uniform estimate. |
| Unsigned control from switch products | A single switch with old amplitude \(a\) and new amplitude \(b\) has squared linearization error divided by switch product equal to \(4b/a\). The norm-only transfer needs more information. |
| Unbiased R250 spectral window | Retained as a backup. Both stationary formulations still require the same critical energy saving. |
| Ordered Jacobi pairing | The first tail remains the current task. |

**Reading path**

- `research/round-252-acceptance.json`
- `research/gpt-isolated-audit-220.md`
- `research/gpt-damped-trial-audit-227.md`
- `research/gpt-delayed-window-tail-prime-input-218.md`
- `research/round-218-acceptance.json`
- `coordination/roadmaps/delayed-window-signed-sector-obstruction.md`
- `research/gpt-uniform-mean-forcing-transfer-252.md`
- `research/gpt-independent-audit-252.md`
