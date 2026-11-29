# Paley synthesis checkpoint after round 250

Scoped agent assessment after the independent R250 report review. [Acceptance](../../research/round-250-acceptance.json) · [Coordinator record](../round-250.json). No human acceptance or formal certification.

## Question examined

What did this round change in the search for the ordinary Lovász theta limit of prime Paley localizations, and what should a fresh coordinator test next?

## What we learned

- **`hard-mixed-response`** (analytical reformulation, independently reviewed) — R250 proves 1-C12 ≍ r²E(1+E) at η₀²=γ²/δ on the actual hard endpoint over the full stationary range. The actual mean inverse response has counting squared norm ≍E. Both endpoint cutoff errors are o(r^(-1/2)), leaving only the signed weighted pairing on the retained two-sided true spectrum. Independent report review; no numerical evidence.
- **`fixed-bias-root`** (exploratory; no accepted change) — R250 motivates a new comparison with a deliberately perturbed marked equation at the same width and compensating positive root product. No biased-row theorem or implication is accepted yet.

## What resists

- `cand:fixed-bias-antisymmetric-root` — At fixed real marked bias and compensating positive root product at t*=log(4T+1)/2, isolate the same bias-normalized antisymmetric root-column residual of the two actual stationary rows (switches allowed) and determine if it is prime-uniform o(T^(-1/2)) at the root-increment normalization, or at the proved equivalent rescaled size. Its implication for the original tail must be shown, not presumed. Shared by `fixed-bias-root-identity`, `prime-biased-root-column`.
- **Actual zero-floor endpoint: half-regularized signed mixed and mean response** — cand:signed-mixed-boundary-saturation remains open: for p≡1 mod 4 prime, n=(p−1)/2, T=ceil(n^(1/3)), r=(4T+1)^−1, and fixed 0<θ<1/2 and β>0, the true R250 pairing |<KDj,D Π(A²+γ²I)^−1 PDj>| must be o(r^(-1/2)), with Π=1_{γ+r^(3/2+β)<|A|≤r^(1/2−θ)}. It is equivalent to E=o(√T), a sufficient (not known necessary) condition for the o(n^(7/6)) credited squared tail on [floor(√T),4T) at floor 1/T and every fixed positive threshold. Ordered nonzero-frequency Jacobi pairing is not started.

Neither the fixed-threshold first credited tail nor the ordinary Lovász theta limit for the prime localization is proved.

## Proposed next step

Test the ranked R250 fixed-bias comparison with two complementary roles, exact algebra and prime arithmetic, not two attempts at the identical calculation. Preserve the unbiased R250 flat mean/spectral equivalent as a separate available criterion. Do not promote a new sufficient condition onto an exclusive critical path unless its obstruction and actual coverage are checked.

**First proposed mission** `fixed-bias-root-identity`

For a fixed real marked bias of the same damped hard system and a compensating positive marked product, derive a bias-normalized signed root increment valid across sign switches. Prove the exact transfer to the unbiased first-tail criterion, or delimit why it fails.
R250 isolates an energy-equivalent one-point spectral estimate rather than proving it. An exact two-row identity can tell whether varying a marked boundary datum gives a genuinely different detectable quantity.
Keep p≡1 mod 4 prime, n=(p−1)/2, counting norms, the real symmetric centered Paley K, T=ceil(n^(1/3)), t*=log(4T+1)/2, δ=tanh(t*), and zero bulk floor in the stationary comparison. The original orbit is unchanged: a=floor(√T), b=4T, floor 1/T, every fixed positive threshold. Bias is fixed independently of p in a compact admissible interval, and must recover the true unbiased endpoint at bias zero. Use actual stationary rows, including their changed signs; separate finite checks and abstract controls from the prime-uniform claim. Do not start the ordered nonzero-frequency Jacobi phase. State the bias and compensation explicitly and prove existence/normalization. Account for signed and nonnegative switch overlaps. Calibrate any residual against the critical r^(1/2) root-drift scale or an explicitly equivalent renormalization.

- If supported — Expose a new signed residual or sufficient criterion, with all hypotheses and a proved implication rather than a formal re-expression.
- If refuted — Record the exact obstruction (including scaling or cancellation that would make the comparison tautological), preserving the R250 flat mean route.
- If inconclusive — Record exact identities and the smallest missing step; do not infer that fixed bias implies energy control.

- **Queued** `prime-biased-root-column` — Seek an eligible-prime antisymmetric estimate for the actual difference of the two biased stationary root-column responses, after necessary normalization and with sign switches intact. A true signed column estimate can be pursued on two well-defined stationary rows before the algebraic transfer is audited. The two reports must be compared at the same bias and scale.

| Not dispatched as an R251 research task | Reason |
| --- | --- |
| Bulk-only correction with the projected canonical trace fixed | R249 evaluates the exact canonical minimum and excludes a leading saving on the critical energy scale. |
| Replace the actual spectral projection by arbitrary post-selection | R250 constructs a critical-size flat overlap on true sign sets that fails the actual low-spectrum gate. |
| Ordered nonzero-frequency Jacobi pairing | It stays in its later phase; the first credited tail is open. |

**Reading path**

- `research/round-250-acceptance.json`
- `research/gpt-moving-width-mass-growth-232.md`
- `research/gpt-hard-root-schur-reduction-248.md`
- `research/gpt-mixed-boundary-deficit-250.md`
- `research/gpt-independent-audit-250.md`
