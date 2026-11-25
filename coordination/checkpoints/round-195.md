---
---

# Paley synthesis checkpoint after round 195

Generated from `coordination/round-195.json` (ready) by the Claude Fable 5.2 coordinator, generation-3 brain session, and completed by hand in the synthesis-checkpoint format of conjecture-search-template issue #13 / draft PR #14 (agent assessment after an independent agent audit; not human acceptance, not mathematical certification). Evidence labels: θ± at 19 non-square prime powers are certified rational enclosures with saved, re-verified witnesses (finite evidence); the auditor's 44 matched primes are brackets without saved witnesses and without a second code path; all (L)-side criterion values are floating; Propositions 1–6 and Remark 7 of the weighted Hanson–Petridis note are proofs with one agent check by an auditor on the same model as the author, no human review; the √k scaling is a post hoc description. Open target, unchanged: for primes p ≡ 1 (mod 4), ϑ(H̄)/√n → 1 (Randomstrasse101 Conjecture 26 / OP-00041). Round 195 changed no proof obligation. Decision: continue, with two proposed calls; nothing dispatched; dispatch needs the user's turn.

## Question examined

What did this round change in the search for the ordinary Lovász theta limit of prime Paley localizations, and what should a fresh coordinator test next?

## What we learned

By change id of `coordination/round-195.json`. No obligation was removed or weakened in Round 195.

| id | effect | obligation removed or weakened | useful result that leaves the gap open |
|---|---|---|---|
| `field-class` | evidence_only | none | 19 non-square orders up to 2·10⁶ certified: \|δ\| ≤ 1.58, θ₊/√n within 0.3% of 1 at the 11 new orders. δ is more spread than at primes with n ≤ 9996 (RMS 0.70 against 0.38); against 44 primes of matched n (RMS 0.458) the excess is probable, not established (ratio 1.79, p = 0.09). Present at k = 3. Post hoc: δ/√k has RMS 0.35 against 0.38 for primes. |
| `lower-half` | evidence_only | none | One (L)-side sufficient criterion passed the square test on a range: ‖A₋(τ)‖₂ ≈ 1.9, flat, at primes and non-square prime powers up to n = 5·10⁵; ≈ 1.485 at squares in both residue classes of r. The drift d₋ and E15 are not separate obstacles (same inequality; vacuous cap). E9 and E13 not evaluated. |
| `upper-half` | new_obstruction | none; routes removed, not obligations | The exact-shape Hanson–Petridis/Yip conclusions are false for θ₊ on certified values (K1 at 111 of 133 primes; K2 at 73³, 101³); indicator-type certificates are bounded by ω(H), respectively n/α(H); the translation-invariant statement is false by √2; (W) is (U) restated. The plus-side form of the ℓ² criterion holds at primes and non-squares on the range and fails at squares. |
| `weighted-real` | unchanged | none | Not worked on. |

## What resists

Each open obligation once, with the routes and calls resting on it. Two formulations waiting on the same estimate are one obstacle.

| obligation | statement | routes and calls resting on it | status after Round 195 |
|---|---|---|---|
| `cand:theta-plus-upper-primes` | (U) at primes: θ₊ ≤ (1+o(1))√n for primes p ≡ 1 (mod 4). | `upper-half`. The repair statement (W) of the weighted Hanson–Petridis note is this obligation restated; every dual-certificate idea of the roadmap rests on it; so does the σ = + case of the ℓ² criterion below. One obstacle. Half of the target. | open; known constants √(n/2) ≲ θ₊ ≲ √(2n) |
| `cand:theta-minus-upper-primes` | (L) at primes: θ₋ ≤ (1+o(1))√n, equivalently θ₊ ≥ (1−o(1))√n. | `lower-half`. The three criteria evaluated in Round 195 (E1 norm bound, drift d₋, E15) are one obstacle; the σ = − case of the ℓ² criterion rests on it; proposed call `l-criteria-e9-e13` tests two more candidate criteria for it. The other half of the target. | open |
| `cand:smoothed-spectrum-l2-primes` (new in Round 195, stated by the auditor, adopted here) | For σ = ± and every τ in a sequence decreasing to 0: lim sup over primes p ≡ 1 (mod 4) of ‖A_σ(τ)‖₂ < ∞, with A_± = (Φ(v) ± v)/2 at the stationary point v = KΦ(v) of `research/signed-drift.md`. With fixed-depth parity, σ = − gives (L) and σ = + gives (U). | Both halves, in this framework, wait on the same kind of estimate plus the same parity input: `lower-half` (σ = −) and `upper-half` (σ = +). Proposed call `l2-criterion-necessity`. | candidate only: holds numerically on a range; not known whether it is implied by the half it would prove (admission rule 2); parity input stated in the archive for primes and squares only |
| `cand:fixed-depth-marked-cancellation` (registered in `shared_candidates` before the Round 196 dispatch) | For each fixed floor τ > 0 and depth T, the marked coordinate of the depth-T iterate tends to 0 along primes p ≡ 1 (mod 4). Coordinator's paraphrase from `research/signed-drift.md`, `research/averaged-mark-35.md`, `research/critical-shell-44.md`, `research/iteration-parity.md`; not checked against the Round 38 proof. | One input behind three criteria: the parity step of the ℓ² criterion (both signs), row E9 and row E13. Proposed calls `l2-criterion-necessity` (settles its statement and status) and `l-criteria-e9-e13` (relies on it). One obstacle, not three. | attributed by the archive to the Round 38 marked window at primes; fails at squares; exact statement, acceptance record, use of primality and status at non-square prime powers not established here |
| `cand:prime-delta-scale` and `cand:prime-delta-scale-matched-n` | Empirical distribution of δ_p = θ₊ − √n over primes p ≡ 1 (mod 4): on 101 ≤ p ≤ 20000 (Round 194 file), and on 44 primes with 7·10⁴ ≤ n ≤ 10⁶ (audit of Round 195). Measurements, not proof obligations. Two IDs because the closeout tool counts an ID once; they are one quantity on two ranges. | `field-class`. In Round 195: `ns-regime-scan` (benchmark), `weighted-hp-feasibility` (its count for K1 is the fraction of this distribution above −1/2), and the matched-n range that `ns-regime-scan` needed and `l-criteria-field-test` could have produced (missed before dispatch). | measured; the large-n part without saved witnesses |
| `cand:ns-delta-scale-sqrt-k` (new, post hoc, a measurement) | For q = p^k, k odd: the distribution of δ/√k is that of δ_p at comparable n. | Any use of non-square prime powers as controls or as evidence. | fits the 19 values it was formed on; untested; no confirmatory call proposed (underpowered) |
| fixed-characteristic clique bound (external, no ID) | For fixed p and odd k → ∞: ω(P_q), α(H) ≤ (1+o(1))√(q/2). | Any version of (U) or (L) claimed for all non-square q. | not in the literature; not adopted; at 5⁹, 1 + θ₊ ≤ 990.79 against Yip's 1157.06 |
| `cand:gp-sector-constancy`, `cand:gp-shifted-energy`, (A-vertex), (SS*) / (Clean_a), Σg² ≫ √p | As in `coordination/checkpoints/round-193.md` and the Round 194 addendum. | `weighted-real` only. | unchanged; not worked on |

## Proposed next step

Round 195 changed no proof obligation. It removed routes (the exact-shape Hanson-Petridis/Yip extension, indicator-type certificates, translation-invariant statements, 'restrict to k = 3') and left one candidate that passed its admission test on a tested range for both halves: a bounded l2 norm of the smoothed extremal spectrum of one sign, cand:smoothed-spectrum-l2-primes. Whether that criterion is implied by its own conclusion is not known, and the roadmap forbids working on a reduction stronger than what the target implies; so the next step is that question together with the status of the parity input, not a proof attempt. A second, cheap call completes the part of the Round 195 mission that was not done (inventory rows E9 and E13). The (U) side through Hanson-Petridis/Yip and any direct proof attempt on either half are on hold. No confirmatory call on the sqrt k scaling is proposed (underpowered with the orders within reach); non-square orders compared with primes are to be normalised by sqrt k as a post hoc description, and no milestone is stated for all non-squares. The two proposed calls share no unproved estimate; both are admission tests on (L)-side criteria and both read, without recomputing, the certified theta values of Rounds 194-195. Lessons recorded from two consecutive missed overlaps: before dispatch, compare the range of every benchmark with the range of the new values, and hand a later call the outputs of an earlier one when its candidates can be tested on them. Dispatch needs the user's turn; nothing is committed.

**First proposed mission** `l2-criterion-necessity`

For the criterion cand:smoothed-spectrum-l2-primes (for sigma = +/- and each fixed tau, ||A_sigma(tau)||_2 stays bounded along the family, with A_+/- = (Phi(v) +/- v)/2 at the stationary point v = K Phi(v) of research/signed-drift.md): (i) along a family of even sign arrays, does theta_sigma <= (1+o(1)) sqrt n imply that bound, that is, is the criterion implied by its own conclusion? Decide by a proof or by a counter-model (for instance degree-matched random circulants or an explicit family in which theta_sigma/sqrt n stays bounded by 1 + o(1) while the norm grows). (ii) State the exact fixed-depth parity statement that turns the criterion into (L) for sigma = - and into (U) for sigma = +, name the accepted record that contains its proof at primes, say whether that proof uses primality, and measure the parity quantity at 5^9, 17^5, 113^3 against primes of matched n. (iii) Extend ||A_+/-(tau)||_2 at primes to n about 10^7 and to tau = 0.002.
It is the only candidate left for either half after Round 195, it passed the square test on a range for both signs, and it is not known whether it is stronger than the half it would prove. The roadmap's admission rule requires that to be settled before any proof attempt on it.
Mathematics with small numerics; each half stated separately (sigma = - for cand:theta-minus-upper-primes, sigma = + for cand:theta-plus-upper-primes); class: primes p = 1 mod 4, with squares in both residue classes of r and non-square prime powers including 5^9 as controls. Not a proof attempt at either half. Square controls: sigma = + must fail and the size must be explained (the subfield function has sum of squares r - 1, predicting about sqrt((r-1)W); 26.6 predicted against 26.06 measured at 701^2, tau = 0.01); sigma = - must hold in both residue classes, and the call must deal with the audit's remark that at r = 1 mod 4 the indicator of N^2 is an optimal minus-feasible function with unbounded l2 norm, so that a criterion phrased for arbitrary near-optimal functions fails at squares where (L) holds and any proof must use the smoothing (q to infinity at fixed tau, then tau to 0). Non-square test: reproduce ||A_+/-||_2 of about 1.93 at 5^9 and 17^5 and measure the parity input there. Build sign arrays with research/paley-195-nsscan-field.py (the fast construction) and do not rebuild arrays that already exist for a different purpose without saying so. Any comparison of a non-square order with primes uses primes of matched n computed in this call, with the selection rule stated before computing. Keep proved statements, conditional statements and floating evidence apart.

- If supported — If the criterion is implied by its conclusion (for a sign): it is an equivalent reformulation of that half; record it as such and ask next whether it suggests a mechanism, with the parity input as the remaining separate obligation.
- If refuted — If a counter-model shows it is not implied: the criterion is stronger than its conclusion and is set aside under admission rule 2; both halves are then without a candidate and the decision is hold.
- If inconclusive — If neither is obtained, or the parity statement is unproved at primes or fails at a control: record that the route has two open inputs, with the exact statements, and do not issue a proof attempt on it.

- **Queued** `l-criteria-e9-e13` — Evaluate the two (L)-side inventory rows that Round 195 did not reach, E9 (the feasible positive row with mark, research/averaged-mark-35.md section 1) and E13 (the critical-slice score S_{-,T}, research/critical-shell-44.md), with the definitions of those notes, for the minus sign at squares q = r^2 with r = 1 mod 4 and r = 3 mod 4 separately, at non-square prime powers and at matched primes. Does either fail at squares, where (L) holds? It is the unfinished part of the Round 195 mission and costs one LP per order and depth at n up to about 3000. A criterion that fails where its conclusion holds is removed from the candidates; one that holds becomes a second candidate next to the l2 criterion.

**Routes set aside, each with the obstacle that stopped it**

| route | obstacle |
|---|---|
| Extending the Hanson–Petridis/Yip argument to positive-definite functions with its conclusion kept (K1, K2, K2c; K3 at primes) | The conclusions are false for θ₊ on certified values. |
| Certificates of indicator type (clique or co-clique autocorrelations and their cones) | They cannot exceed ω(H), respectively give at best n/α(H); both are at most 16 where θ± ≈ 33. |
| Any weighted statement using only "pairs with square difference" | The translation-invariant statement is false by √2; a proof of (U) must use the confinement to the neighbourhood of one vertex. |
| (W) as a reduction | It is `cand:theta-plus-upper-primes` restated. |
| "Restrict to k = 3" or "fixed characteristic is a separate phenomenon" (the refuted branch of the `ns-regime-scan` mission) | The excess spread is present at k = 3; one scale factor √k fits all k (post hoc). |
| A confirmatory test of the √k scaling; another prime benchmark call | Underpowered with the orders within reach (power about 0.27); the audit's 44 primes answer the benchmark question well enough for its purpose. |
| E15 at the fixed cap M = 10; squares as a discriminating test for criteria of E1 type | Vacuous on the range; the minus side is tamer at squares than at primes, so the test cannot fail (it stays necessary, it selects nothing). |
| Stepanov-type polynomials as a tool family | Not excluded by what is proved; set aside until an argument is stated that uses the confinement to Q ∪ {0}. |
| A direct proof attempt on either half | Neither half has a first step whose hypothesis is known to be no stronger than the target. |
| Stated in earlier checkpoints and unchanged | Target restated for all non-squares; NS-or-P branching; model universality and (4.10); per-sum repulsion from purity; minus-sign sector constancy; subgroup line as a priority; critical-branch plan of Rounds 150–193; cold line. See `coordination/checkpoints/round-194-synthesis-addendum.md`. |

Shared-obligation closeout of this round: one group missed before dispatch, `cand:prime-delta-scale-matched-n` (the prime benchmark did not reach the size of the new orders; it would have changed the `ns-regime-scan` mission). Running totals: 68 batches, 2 groups recognized, 4 missed. Before the next dispatch: compare the range of every benchmark with the range of the new values, and give a later call the outputs of an earlier one when its candidates can be tested on them.

**Reading path**

- `research/round-195-acceptance.json`
- `research/native-claude-audit-195.md`
- `research/native-claude-l-criteria-field-test-195.md`
- `research/signed-drift.md`
- `research/iteration-parity.md`
- `research/square-order-control.md`
- `square_control.py`
- `smoothing.py`
- `theta.py`
- `research/paley-195-nsscan-field.py`
- `research/paley-195-lcrit-compute.py`
- `coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md`
- `coordination/checkpoints/round-194-synthesis-addendum.md`
- `coordination/shared-obligations/round-195-after.json`
