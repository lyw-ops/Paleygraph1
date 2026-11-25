---
---

# Paley synthesis checkpoint after round 196

Generated from `coordination/round-196.json` (ready) by the Claude Fable 5.2 coordinator, generation-3 brain session, and completed by hand in the synthesis-checkpoint format of conjecture-search-template issue #13 / draft PR #14 (agent assessment after an independent agent audit, prepared while the user was asleep under the instruction to push forward overnight; not human acceptance, not mathematical certification). Evidence labels: Propositions 1–3, Lemmas A–D and the N² lemma of the necessity note are proofs with one agent check by an auditor on the same model as the author, no human review; every number of Round 196 is floating (no certificate); the planted probe is two seeds at one floor; "the draft does not use primality" is a reading, not an audit. Open target, unchanged: for primes p ≡ 1 (mod 4), ϑ(H̄)/√n → 1 (Randomstrasse101 Conjecture 26 / OP-00041). Decision: **hold** for the search; revised on 2026-11-25 to carry one non-search call, an audit of the fixed-depth proof draft, on the user's instruction. "No admitted route" is itself the result of this reassessment.

## Question examined

What did this round change in the search for the ordinary Lovász theta limit of prime Paley localizations, and what should a fresh coordinator test next?

## What we learned

By change id of `coordination/round-196.json`. No obligation of the target was removed or weakened.

| id | effect | obligation removed or weakened | useful result that leaves the gap open |
|---|---|---|---|
| `lower-half` | new_obstruction | none; the candidate criterion is taken off the route list | Bounded ‖A₋(τ)‖₂ is **not** implied by (L) in the class of even sign arrays (proved: families with θ₊ = θ₋ = √n exactly and unbounded norm). Open in the class with fixed-depth parity and along primes. What it adds to (L) is exact: no ℓ²-concentration of the smoothed optimiser. E9 is (L) restated; E13 (minus sign) is its contrapositive and vacuous at squares. Norms flat along 21 primes from n = 10⁶ to 10⁷. |
| `upper-half` | new_obstruction | none | Same for the plus sign and (U). On Paley-type data the plus criterion tracks the target: holds at primes and at 5⁹, 17⁵, 113³, fails at all 14 squares with an explained size. |
| `field-class` | unchanged | none | Fixed-depth marks at 5⁹, 17⁵, 113³ are the Round 195 δ values seen through v₀ ≈ 2δ/√n; inside the prime range after division by √k. No new information. |
| `weighted-real` | unchanged | none | Not worked on. Surfaced: `research/iteration-parity.md` is an unaudited draft on which 62 acceptance records lean. |

## What resists

Each open obligation once, with the routes and calls resting on it.

| obligation | statement | routes resting on it | status after Round 196 |
|---|---|---|---|
| `cand:theta-plus-upper-primes` | (U) at primes: θ₊ ≤ (1+o(1))√n. | `upper-half`. The σ = + ℓ² criterion, the E13 plus score, the E9 minus row and the repair statement (W) of Round 195 all wait on it. One obstacle. Half of the target. | open; no admitted first step |
| `cand:theta-minus-upper-primes` | (L) at primes: θ₋ ≤ (1+o(1))√n. | `lower-half`. The σ = − ℓ² criterion; E9 plus row (a restatement); E13 minus score (the contrapositive); E1 / d₋ / E15 of Round 195. One obstacle. The other half. | open; no admitted first step |
| `cand:smoothed-spectrum-l2-primes` | For σ = ± and τ in a sequence decreasing to 0: lim sup over primes of ‖A_σ(τ)‖₂ < ∞ (`research/signed-drift.md`). With the parity statement it gives (L) for σ = − and (U) for σ = +. | Both halves, as a sufficient criterion only. | holds on the range (primes to n = 10⁷, τ ≥ 0.002; three non-squares near n = 10⁶); not implied by its conclusion among even sign arrays (proved); open in the parity class and at primes; **diagnostic, not a route** |
| `cand:fixed-depth-marked-cancellation` (statement corrected in this round) | For fixed τ > 0 and t, the marked coordinates v^{(t)}₀ and z^{(t)}₀ tend to 0 as q → ∞ through field orders q ≡ 1 (mod 4), together with the vanishing of fixed-degree odd bulk means. Field-general: it holds at squares too. | The step from the ℓ² criterion to (U)/(L); E9; E13; the conditional proof that ‖A₊‖₂ → ∞ at squares; 62 acceptance records as an inherited dependency. One obstacle. | proof draft `research/iteration-parity.md`, never audited; numerically consistent in every class |
| `cand:prime-delta-scale`, `cand:prime-delta-scale-matched-n`, `cand:ns-delta-scale-sqrt-k` | Measurements of δ = θ₊ − √n at primes (two ranges) and the post hoc √k scaling at q = p^k. | `field-class`; in Round 196 the E9 pass/fail pattern at primes and the stationary marks. | unchanged; the scaling untested |
| fixed-characteristic clique bound (external, no ID); `cand:gp-sector-constancy`, `cand:gp-shifted-energy`, (A-vertex), (SS*) / (Clean_a), Σg² ≫ √p | As in `coordination/checkpoints/round-195.md`. | "all non-squares" claims; `weighted-real`. | unchanged; not worked on |

## Proposed next step

**Revision of 2026-11-25:** on the user's reply "dispatch the audit" the record now carries one call, `review-iteration-parity` (an independent audit of the proof draft `research/iteration-parity.md`; mission in `coordination/missions/round-197/`). It is not a search call. Outcomes: draft correct in a stated class of field orders → `cand:fixed-depth-marked-cancellation` becomes an agent-reviewed proof there and 62 records lose a caveat; a gap or an error → the depth-T criteria, the Round 38 window and the parity step of the ℓ² criterion lose their basis and those records need reassessment; citations not verifiable at source → the steps are listed by status. The search itself stays on hold, as written below when this checkpoint was first prepared.

**Hold (search).** No search mission is proposed. Reasons, in the order they would be checked by a fresh coordinator:

1. Neither half has a first step whose hypothesis is known to be no stronger than the target implies. The one criterion with content (the ℓ² criterion) fails that test in the only class where the question has been decided; the rows that pass it (E9, E13 for the minus sign) pass because they are the half itself, restated or contraposed.
2. The two kinds of call still available would only keep the search moving: more evaluations of archive criteria (three rounds produced one criterion with content, now off the route list), or more numerics on the norm (flat over four decades).
3. Deciding the open cases of the necessity question (parity class, primes) would not change the decision: the criterion stays off the route list either way until someone proves it follows from the target.

**What each outcome of ending the hold would require.** A statement about primes that (i) is proved to follow from the target, (ii) has content beyond restating a half, (iii) fails at squares for the plus sign or holds there for the minus sign in both residue classes of r, and (iv) is tested at 5^k. Or, on the (U) side, a stated argument that uses the confinement to the neighbourhood of one vertex (Round 195, Proposition 6).

**Left to the user when first prepared; since dispatched on the user's instruction (see the revision above):** an independent audit of `research/iteration-parity.md`. If it passes, the parity statement becomes an accepted input at every field order q ≡ 1 (mod 4) and 62 records lose a caveat; if it fails, every depth-T criterion of the archive and the Round 38 window lose their basis. Either way the target's status does not change.

**Routes set aside, each with the obstacle that stopped it**

| route | obstacle |
|---|---|
| A proof attempt on the ℓ² criterion, either sign | Not derivable from its conclusion by any argument valid for all even sign arrays (proved); open with parity and at primes; second input an unaudited draft. |
| E9 as a criterion | It is the inequality θ₊ ≥ X₊(0)/M_T: (L) restated. |
| E13 for the minus sign as a criterion | Contrapositive of (L); vacuous at squares and under (L) itself. |
| Squares as a discriminating test for (L)-side criteria | The minus side is tame at squares (third confirmation); the test is necessary and selects nothing. |
| Testing E9 / E13 on the counter-model families | E9's test is a θ-inequality and E13's slice exists only when θ₋ ≥ √(nW); nothing would be learned. |
| More numerics on ‖A_±(τ)‖₂; more evaluations of archive criteria | Would only keep the search moving. |
| Set aside in earlier checkpoints, unchanged | Exact-shape Hanson–Petridis/Yip extension; indicator-type certificates; translation-invariant statements; "restrict to k = 3"; a √k confirmatory test; target restated for all non-squares; NS-or-P branching; model universality and (4.10); per-sum repulsion from purity; minus-sign sector constancy; subgroup line; critical-branch plan of Rounds 150–193; cold line. See `coordination/checkpoints/round-195.md`. |

Shared-obligation closeout of this round: one group, `cand:fixed-depth-marked-cancellation`, recognized before dispatch (the first of the three roadmap-v2 batches without a miss); its recorded statement was wrong and is corrected above. Also noted: rows E9 (literal reading) and E13 at squares were decidable on paper, which would have shrunk the second call. Running totals: 3 groups recognized, 4 missed.

**Reading path**

- `research/round-196-acceptance.json`
- `research/native-claude-audit-196.md`
- `research/native-claude-l2-criterion-necessity-196.md`
- `research/iteration-parity.md`
- `coordination/checkpoints/round-195.md`
- `coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md`
