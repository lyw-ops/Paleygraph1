---
---

# Paley synthesis checkpoint after round 197

Generated from `coordination/round-197.json` (ready) by the Claude Fable 5.2 coordinator, generation-3 brain session, and completed by hand in the synthesis-checkpoint format of conjecture-search-template issue #13 / draft PR #14 (agent assessment after an independent agent audit; reviewer, auditor and coordinator run on the same model; not human acceptance, not mathematical certification). Evidence labels: the fixed-depth statement is a proof draft, agent-reviewed and agent-audited, conditional on Rojas-León (arXiv:1106.1398v1, Theorem 5.1, Corollary 5.7) and Katz (preprint), whose statements and hypotheses were read at source and whose proofs were not checked; all numbers are floating. Open target, unchanged: for primes p ≡ 1 (mod 4), ϑ(H̄)/√n → 1 (Randomstrasse101 Conjecture 26 / OP-00041). Round 197 was not a search round. Decision: **hold**; no call is proposed.

## Question examined

What did this round change in the search for the ordinary Lovász theta limit of prime Paley localizations, and what should a fresh coordinator test next?

## What we learned

By change id of `coordination/round-197.json`.

| id | effect | obligation removed or weakened | useful result that leaves the gap open |
|---|---|---|---|
| `fixed-depth-input` | weakened | The caveat on `cand:fixed-depth-marked-cancellation` is weakened from "unaudited draft" to "agent-reviewed and agent-audited draft, conditional on two cited sources": no gap and no wrong step found; the one missing hypothesis (arithmetic semisimplicity) holds for the objects used; valid for all prime powers q ≡ 1 (mod 4). | It does not cover depth growing with q, any rate, or uniformity in τ. The growing-depth window used by Round 38 is a separate, unreviewed obligation. No specialist has read the argument. |
| `lower-half` | unchanged | none | The parity input of the ℓ² criterion is now agent-reviewed at fixed depth; the criterion itself is still not known to follow from (L), so nothing is admitted. |
| `upper-half` | unchanged | none | Not worked on. |
| `weighted-real` | unchanged | none | Rounds 140, 141, 142–150 and 153 of the set-aside plan are found to lean on the growing-depth window. |

## What resists

Each open obligation once, with the routes and records resting on it.

| obligation | statement | what rests on it | status after Round 197 |
|---|---|---|---|
| `cand:theta-plus-upper-primes` | (U) at primes: θ₊ ≤ (1+o(1))√n. | `upper-half`; every (U)-side criterion and certificate idea of Rounds 194–196. One obstacle. Half of the target. | open; no admitted first step |
| `cand:theta-minus-upper-primes` | (L) at primes: θ₋ ≤ (1+o(1))√n. | `lower-half`; the σ = − ℓ² criterion, E9 (a restatement), E13 minus (the contrapositive). One obstacle. The other half. | open; no admitted first step |
| `cand:smoothed-spectrum-l2-primes` | For σ = ± and τ in a sequence decreasing to 0: lim sup over primes of ‖A_σ(τ)‖₂ < ∞. | Both halves, as a sufficient criterion only. | diagnostic, not a route: not implied by its conclusion among even sign arrays (proved in Round 196); open in the parity class and at primes |
| `cand:fixed-depth-marked-cancellation` (statement as audited in Round 197) | For prime powers q ≡ 1 (mod 4), fixed τ > 0 and fixed integer t ≥ 0, as q → ∞: v^{(t)}₀ → 0 and z^{(t)}₀ → 0; the scaled iterates are ℓ²-close to their bulk models; means of odd Lipschitz functions of finitely many of the scaled fields tend to 0. No rate; not uniform in t or τ. This replaces the wording "odd bulk means" of Round 196. | The parity step of the ℓ² criterion; E9 (eq. (7) of `research/averaged-mark-35.md`); E13 (B_T/T → 0, field first); 63 acceptance records naming the draft, and sixteen more through an intermediate note. One input. | proof draft `research/iteration-parity.md`, agent-reviewed and agent-audited; conditional on Rojas-León Theorem 5.1 / Corollary 5.7 and Katz; no specialist or human review |
| `cand:growing-depth-marked-window` (new in Round 197) | Marked cancellation in a window of depths growing with q, uniformly in the floor 0 < τ ≤ 1, as stated in `research/parallel-depth-window-30.md` and §1 of `research/vanishing-floor-38.md`. Exact statement to be quoted from those notes when it is first reviewed; this row is the coordinator's description. | The Round 38 quantitative window; the "in the round-38 marked window" form of B_T/T = o(1); equation (8) of `research/averaged-mark-35.md` as a proved statement; records of Rounds 30, 38, 44 (window sentence), 140, 141, 142–150, 153. | unreviewed; not covered by the fixed-depth draft |
| odd-word rule for other object families (no ID) | That the objects of each note are of negative type in the draft's sense. | Records of Rounds 105, 118, 126, 128, 132, 139. | hypothesis of each note, unchecked |
| measurements and external or set-aside items | `cand:prime-delta-scale`, `-matched-n`, `cand:ns-delta-scale-sqrt-k`; fixed-characteristic clique bound; `cand:gp-sector-constancy`, `cand:gp-shifted-energy`, (A-vertex), (SS*) / (Clean_a), Σg² ≫ √p. | As in `coordination/checkpoints/round-196.md`. | unchanged; not worked on |

## Proposed next step

**Hold.** No mission is proposed. The search has no admitted first step on either half (unchanged from Round 196), and Round 197 was not meant to supply one.

**Non-search items the user may choose to spend a call on** (not proposed by the coordinator), with what each outcome would teach:

1. *Review of the growing-depth window* (`cand:growing-depth-marked-window`). Correct → the Round 38 window and about twenty records of the set-aside plan lose a caveat. Gap or error → those records need reassessment under the existing review process. Either way the target and the hold are unaffected.
2. *A specialist reading of the fixed-depth argument*, first of all the tame finite-point formula as used in the draft (the audit asks whether an order-two twist could be hidden there). No agent on this model can supply it; it needs a person who works with ℓ-adic sheaves.

**What would end the hold on the search** (unchanged): a statement about primes that is proved to follow from the target, has content beyond restating a half, fails at squares for the plus sign or holds there for the minus sign in both residue classes of r, and is tested at 5^k; or, on the (U) side, a stated argument that uses the confinement to the neighbourhood of one vertex.

**Routes set aside, each with the obstacle that stopped it**

| route | obstacle |
|---|---|
| Amending `research/iteration-parity.md` to add the missing hypothesis, the citation pointer and the field class | It would change the draft's bytes and 63 stored hashes; a matter for the existing review process, not something to do to clear a check. The corrections live in the review and the audit. |
| Treating the fixed-depth statement as an accepted theorem | It is conditional on two sources read at statement level, and has had agent readings only, by the same kind of model, not fully independent of an earlier note (`research/parallel-fixed-width-13.md`). |
| Using the fixed-depth statement for growing depth or with a rate | The argument gives neither; at squares the mark does not vanish as depth grows (0.635 at 97², depth 1024, τ = 0.05), and the constant grows about linearly in depth there. |
| A proof attempt on the ℓ² criterion now that its parity input is reviewed | The criterion itself is still not known to follow from its conclusion (Round 196). |
| Set aside in earlier checkpoints, unchanged | See `coordination/checkpoints/round-196.md` and `coordination/checkpoints/round-195.md`. |

Shared-obligation closeout of this round: single-call batch, no group. Running totals: 3 groups recognized, 4 missed.

**Reading path**

- `research/round-197-acceptance.json`
- `research/native-claude-audit-197.md`
- `research/native-claude-review-iteration-parity-197.md`
- `research/iteration-parity.md`
- `coordination/checkpoints/round-196.md`
- `coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md`

## Dispatch amendment on 2026-11-25

Codex took over coordination on the user’s instruction. R198 tests the neighbourhood-compressed additive projectors on the upper side. If their traces recover an existing bound, retire that family and test a single independent use of confinement. The earlier hold and the research assessment above describe the close of R197. See the current round-197 coordinator record for the exported mission.
