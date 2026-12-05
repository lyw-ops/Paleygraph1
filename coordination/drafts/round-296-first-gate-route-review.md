# First-gate route review (while R296 is in flight)

Drafted by a Claude Fable 5.2 session at the user's request on 2026-12-04. This is an agent assessment, based on the archived acceptances, coordinator records, checkpoints and the R296 draft. I did not re-derive any proof and did not run any new computation. It is not an acceptance, it is not a coordinator record, and it does not change the status of R295 or the in-flight dispatch of R296.

## Conclusions

1. The first gate `cand:delayed-window-negative-tail` is still open, and on the existing route there is no sign that it is close to being closed.
2. Every route tried since R221 has stopped at the same gap: an estimate that holds uniformly over primes and has a constant-factor saving at the critical scale. The routes differ in formulation; the missing input is the same.
3. What the nine rounds after R287 (7) paid was entirely subscale terms. No round reduced the signed main term by a fixed proportion.
4. The recommendation is not to abandon the current route immediately, to give it an explicit stopping rule, and to run two cheap discriminating tests (Tests A and B below) before the next research dispatch.
5. The growing-energy branch has been marked unchanged ever since R270. It is a necessary part of the first gate, and it is also the most direct place to test "whether a usable mechanism exists". The recommendation is to rank it ahead of the critical class.

## What the record has already settled

**The shape of the first gate.** R218–R220 reduce the negative spectral tail to the cold-orbit terminal hinge: for each fixed η, one needs `H=o(N_T)`, `N_T=T^{1/4}`. Because `H≤√E_b`, the cold terminal energy `E_b=‖x_b‖²=o(√T)` gives the conclusion directly. Two branches remain: the critical one `E_b≍√T` and the growing one `√T≪E_b≤8T`. [R256 checkpoint](../checkpoints/round-256.md) · [R260 checkpoint](../checkpoints/round-260.md)

**Numerics.** For the floating-point orbits on five rungs from 10³ to 10⁷, with four primes on each rung, the rung means of the total energy at `4T` are 5.187, 5.570, 5.620, 5.653, 5.65467. On the 10⁷ rung `T=171`, `√T≈13.1`. From `4T` to `16T` the mean changes by only 0.000045. This is finite floating-point evidence and does not give a uniform bound. [R219 trajectory report](../../research/gpt-zero-floor-mass-trajectory-219.md)

**Known uniform bounds.** The constant pair gives `𝓔_p(8T)≤8T`, so the energy is `O(T)`. In the checkpoints I did not find any energy bound below `O(T)` that holds for all primes. [R220 audit](../../research/gpt-isolated-audit-220.md)

**Where each route ends.**

| Rounds | Route | Where it stops |
| --- | --- | --- |
| R221–R226 | Static signed deficit | Needs a strict saving at `n^{-1/6}`; the cone rows at square order saturate the sector and height tests |
| R227–R231 | Damped dual and trial constructions | Needs `C=o(T^{1/4})`; the translation-average and quartic-density trials fail at the required scale |
| R232–R249 | Stationary width, ridge residual, Schur gap | Each criterion is equivalent to or stronger than smallness of the endpoint energy; the bound uniform over primes is not proved |
| R250–R252 | True spectral window and the scalar `R_1` | Equivalent to `E=o(√T)`; the Walsh coherent reflection attains `R_1≍T^{-1/2}` at the same width |
| R253–R287 | Full-credit D2 adjoint, critical class | Reduced to R287 (7): two signed crossings and the signed quotient mean, against one full price |
| R288–R295 | Local payments of the individual terms inside (7) | The absolute value of the amount removed is `O(N_T/G)` or `O_M(N_T/G)`; the pooled sign, the crowded late cells, the persistent minority masses and the exceptional-prime corrections are still there |

Sources: the checkpoints of the individual rounds [R221](../checkpoints/round-221.md), [R231](../checkpoints/round-231.md), [R249](../checkpoints/round-249.md), [R252](../checkpoints/round-252.md), [R287](../checkpoints/round-287.md), [R295](../checkpoints/round-295.md).

**Model comparison.** The static minimum of the Walsh reflection model satisfies `𝓔(8T)≍T`. In the reflection model audited in R286, the normalized excess corresponding to (7) tends to `4·2^{-1/4}(√2−1−η)>0`. That model does not have the cyclic Legendre-positive ordering or the first-rectangle premises, so it does not refute the statement for primes, but it shows that a proof of (7) must obtain a gain of constant order from these two kinds of input. [R287 audit](../../research/gpt-independent-audit-287.md)

**The R296 draft.** The upper bound is strengthened to `limsup b_δ ≪ (δεM)^{-2}`. It is a necessary property of qualifying primes. Excluding qualification needs an independent positive lower bound; (5)(6) of the draft show that on the genuine orbit the translate-pair test requires overlap on the deep rows, and there is no source for this. The draft's own conclusion is that the general lower-bound problem is still open. [R296 draft](../../research/gpt-physical-sender-squared-receiver-mass-296.md)

**Statistics of the coordinator records.** The 78 coordinator records since R218 contain 263 changes in total: unchanged 90, reformulated 78, weakened 64, evidence only 28, new obstruction 22, removed 1. In all 78 existing versions the decision is to continue.

## My judgment

What follows is interpretation, not a conclusion in the record.

**The current route argues by contradiction at the critical scale, yet obtains only logarithmic savings.** An argument by contradiction needs the contradiction to appear at leading order. The payments of R288–R295 all carry the factor `1/G`, `G=log(2+T)`. Payments of this kind can be continued indefinitely without touching the main term.

**The hypothetical class has no structure to rely on.** Numerically the energy is a plateau while `√T` is growing, and the qualifying class looks empty in the sampled range. So the only thing available on that class is its definition, and the R296 upper bound is exactly this situation: it restates the qualification condition. For the same reason finite worked examples cannot point this route in a direction; at present the only complete worked example is `p=181`.

**Closing (7) is still not the same as the first gate.** One also needs the growing-energy branch, the inherited activity and first-rectangle premises, and the Gram, sector and projection corrections on the exceptional primes.

**The arithmetic input is on the weak side.** The prime-specific inputs used recently are the Legendre-positive runs of length `⌊√log₂p⌋`, the divisor classes of `n`, and the divisor-gap density. R218 already records that Burgess and affine-block equidistribution hold at every large prime and cannot distinguish success from failure. As background: an upper bound for `ϑ_+` would, through this relaxation, recover the leading term of the Hanson–Petridis clique bound, and the known proof of that bound uses the Stepanov polynomial method. This indicates the arithmetic strength the whole program needs, but it is about the third gate, not the first gate. [Problem page](../../site/problem-26.md)

**Verification debt is accumulating.** R295 has 549 frozen inputs, all of them reviewed by agents. The longer the chain, the heavier the independent review that will eventually be needed.

## Recommended discriminating tests

Each item states what its result would decide. A and B are work at the coordination level and do not need a new research dispatch.

**A. Discriminating-input ledger.** For each accepted estimate of R257–R295, mark which class it belongs to: it also holds in the Walsh reflection model; it also holds on the reverse side at square order; it holds only under the cyclic structure of primes. Then, for the signed comparison that is currently open, list the inputs of the third class that it is still allowed to use.
- If the inputs of the third class have so far contributed only a relative saving of `O(1/G)` or `o(1)`: this route has no identified mechanism that can produce a constant-factor gain. Pause further dispatches on (7).
- If some step has already given a fixed proportion at leading order: write it as an explicit inequality and make it the core of the next mission brief for (7).

Test A was completed on 2026-12-04 and the result is negative; see the [discriminating-input ledger](round-296-discriminating-input-ledger.md).

**B. Any power saving in the energy.** Question: can one prove `E_b≤T^{1−c}` for all primes, with `c>0` fixed, or give a bound of the same shape for the hinge of the growing-energy branch.
- If it holds: this shows that a prime-specific mechanism exists, and it directly shrinks the growing branch. Then test whether it can be iterated down to `√T`.
- If an obstruction is found at genuine primes: the delayed-window formulation of the first gate itself needs to be reassessed.
- If undecided: record the first missing estimate. It is very likely the same one that (7) is missing, in which case the two lines can be merged.

**C. A stopping rule for the current route.** R296 closes out normally. After that, "progress" means only: on the whole qualifying class, paying a fixed positive proportion of the signed main term by an estimate that is independent of the qualification condition. Subscale payments and reformulations do not count. If the R296 closeout plus the following two rounds have no such result, mark (7) as shelved and turn to B.

**D. Observing the separation at early times.** R219 records that the reverse side at square order and the Walsh family leave the prime band within 30 to 37 steps, while the prime energy has already reached its plateau within about 64 steps. Use the existing scripts to find the observable and the time at which the primes and the controls first separate. A result at fixed depth needs a new argument before it can be pushed to growing depth, so this is used only to locate where the arithmetic input acts.

## Route ranking

1. **B, a power saving for the growing-energy branch.** Necessary, and it is a test of mechanism.
2. **A, the discriminating-input ledger.** Cheap; it decides whether (7) is worth continuing.
3. **The current R287 (7) route.** Complete the R296 closeout; the residual warm class contrast of R295 (10) serves as a fallback; subject to C.
4. **The static criterion `𝓔_p(8T)=o(n^{1/6})`.** Shelved. The superposition of logarithmically many signed projected translates (R226), translation averaging (R230), quartic densities (R231) and the bulk correction at fixed trace (R249) have each been excluded within their own scope. The energy 5.6488 of the mean-field ansatz is close to the numerics and is heuristic. Reopen only when a genuinely nonlinear construction appears.
5. **Ordered Jacobi and the upper bound for `ϑ_+`.** The user's instruction of 2026-11-27 is to do the first estimate first. Logically these two items do not depend on the proof of the first gate. Whether to look at them in parallel is for the user to decide; my view is that one feasibility assessment of `ϑ_+` would help in judging the arithmetic threshold of the whole program.

## Scope of this note

- Files relied on: `README.md`, `docs/WORKFLOW.md`, `site/first-gate.md`, `site/progress.md`, the R287 and R295 acceptances, `coordination/round-295.json`, the checkpoints of R219–R257 and of R260, R265, R270, R275, R280, R283, R286, R287, R295, and the conclusions part of the R296 draft.
- The statistics come from counting `changes[].effect` and `decision` in `coordination/round-*.json`.
- I did not check the proofs of R257–R295 line by line, and I did not replay any archive. "I did not find it in the checkpoints" does not mean that it does not exist.
- If adopted, the route decision should be written into `coordination/round-296.json` at the R296 closeout and go through the existing process of `scripts/round_review.py`.
