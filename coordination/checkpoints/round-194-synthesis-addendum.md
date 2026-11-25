# Addendum to the synthesis checkpoint after round 194

Written on 2026-11-24 by the Claude Fable 5.2 coordinator (generation-3 brain session), after Round 195 had been dispatched, on the user's instruction to follow Nicolas's comment (GitHub user nbrosse, 2026-11-19) on [conjecture-search-template issue #13](https://github.com/human-ai-mathematics/conjecture-search-template/issues/13) and the synthesis-checkpoint text of draft PR #14. It is an agent assessment, not human acceptance and not mathematical certification.

`coordination/checkpoints/round-194.md` is left byte-for-byte as it was when the Round 195 sessions were started (its hash is bound in `coordination/round-195-inflight.json`). This file adds what that checkpoint lacks when read against the proposed format; it changes no assessment. Read the two together. Open target, unchanged: for primes p ≡ 1 (mod 4), ϑ(H̄)/√n → 1 with n = (p−1)/2 (Randomstrasse101 Conjecture 26 / OP-00041).

## Question examined

Read against the proposed format, what does the Round 194 checkpoint fail to give a fresh coordinator?

Three things. *What resists* lists prose per route and does not name each open obligation once, with the routes resting on it. *What we learned* is keyed by route title and not by id. The routes set aside and their obstacles sit in the header paragraph and not as a list. The outcome branches and the reading path are present.

## What we learned

By the change ids of `coordination/round-194.json`. No obligation was removed in Round 194.

| id | effect | obligation removed or weakened | useful result that leaves the gap open |
|---|---|---|---|
| `field-class` | evidence_only | none | Certified θ± at eight non-square prime powers (|θ₊ − √n| ≤ 0.84; same order as primes, RMS 0.49 against 0.38); δ_p on 449 primes bounded-looking with no divisor effect; no pure Jacobi sum J(ψ, χ) in a non-square field (one agent check). None of this is an asymptotic statement. |
| `lower-half` | reformulated | none | No accepted record obstructs (L) field-generally (stated coverage). (L) has a clique-type corollary. Minus-sign sector constancy fails at squares with r ≡ 1 (mod 4). |
| `upper-half` | reformulated | none; one planned obligation withdrawn as ill-posed (per-sum "repulsion from purity") | (U) at the exact constant is the weighted form of the Hanson–Petridis clique bound; the NS-or-P branching was a false dichotomy; (4.10) of arXiv:2610.22971 gives no deterministic route. |
| `weighted-real` | unchanged | none | Not worked on. |

## What resists

Each open obligation once, with the routes that rest on it. IDs marked *new here* are introduced by this addendum for use in later records; the local checker only stores an ID in `shared_candidates` when two proposed calls need it, so until then they live in checkpoints and in the prose fields of the coordinator record. Hypotheses are part of each statement.

| obligation | statement | routes and calls resting on it | status |
|---|---|---|---|
| `cand:theta-plus-upper-primes` (*new here*) | (U) at primes: for primes p ≡ 1 (mod 4), θ₊ ≤ (1+o(1))√n. | `upper-half`; call `weighted-hp-feasibility` (its unrestricted form is this statement; its first deliverable is a restricted class). Both branches of the original roadmap v2 (NS dual certificates with milestone M1, and P weighted Hanson–Petridis) rested on it: one obstacle, not two. Half of the target. | open; implies the known clique bound ω(P_p) ≤ (1+o(1))√(p/2) |
| `cand:theta-minus-upper-primes` (*new here*) | (L) at primes: for primes p ≡ 1 (mod 4), θ₋ ≤ (1+o(1))√n, equivalently θ₊ ≥ (1−o(1))√n. | `lower-half`; call `l-criteria-field-test` (it tests which existing sufficient criteria could serve; it does not attack the statement). The other half of the target. | open; implies α(H) ≤ (1+o(1))√(p/2), known at primes |
| fixed-characteristic clique bound (external, no ID yet) | For fixed p and odd k → ∞: ω(P_q) ≤ (1+o(1))√(q/2), and the co-clique analogue α(H) ≤ (1+o(1))√(q/2). | Any version of (U) or of (L) claimed for *all* non-square q rests on it: (U) through ω ≤ 1 + θ₊, (L) through α(H) ≤ θ₋. So "all non-squares" is one external obstacle shared by both halves. Call `ns-regime-scan` measures whether the data at 5^k even point that way. | not in the literature (best published: Yip, arXiv:2004.01175, Theorem 1.7, constant > 1 for fixed p); not adopted as a working statement |
| `cand:prime-delta-scale` | Empirical: the distribution of δ_p = θ₊ − √n over primes p ≡ 1 (mod 4), 101 ≤ p ≤ 20000 (`research/paley-194-pscan-paley.csv`). A measurement, not a proof obligation. | `field-class`; call `ns-regime-scan` (benchmark). In Round 194 both `ns-universality-certified` and `prime-fluctuation-scan` rested on it; that overlap was missed before dispatch. | measured (floating; 105 primes with rational enclosures) |
| `cand:gp-sector-constancy` | As recorded in Rounds 190–193 (plus-sign form, c < 1/4). | `weighted-real` through (A-slope). Its minus-sign (co-clique) form is a different statement: it fails at squares with r ≡ 1 (mod 4) for c < 1/2 (inventory Remark 1), so it is not a field-general route to (L). | external, open; not worked on |
| `cand:gp-shifted-energy` | As recorded in Rounds 189–193 (sharp form; known at exponent 32/13 against 2). | `weighted-real` through (A-slope). | external, open; not worked on |
| (A-vertex), (SS*) / (Clean_a), Σg² ≫ √p (no IDs) | As stated in `coordination/checkpoints/round-193.md`. | `weighted-real` only (critical branch). Which half of the target each belongs to is classified in the tables of `research/native-claude-obstruction-inventory-lu-194.md`, not here. | internal, open; not queued |

Not yet precise enough for an ID: the class "p^k with k odd fixed and p → ∞" versions of (U) and (L) (no call rests on them yet), and any M1-type statement about a structured family of about √n frequencies (not formulated).

## Proposed next step

The missions are those of `coordination/round-194.json`, dispatched as Round 195; their outcome branches are in `coordination/missions/round-195/`. This addendum proposes no new call.

Routes set aside, each with the obstacle that stopped it:

| route set aside | obstacle |
|---|---|
| Restating the target as (U) for every non-square q | Rests on the fixed-characteristic clique bound above, which is stronger than Yip's Conjecture 1.8 asks and than any published bound. |
| NS-or-P branching of roadmap v2 | The hypothesis classes are nested; Stepanov-type tools already work for k odd fixed, p → ∞ (Yip). Both branches rest on `cand:theta-plus-upper-primes`. |
| Model universality; (4.10) of arXiv:2610.22971 as a deterministic route | Paley's δ_p is about 6 times more concentrated than independent-bit circulants (2.7 against degree-matched signs, post hoc); the deterministic analogue of (4.10) is equivalent to the target. |
| Per-sum "repulsion from purity" | Jacobi-sum angles equidistribute in every field; near-aligned sums are abundant in non-square fields. |
| Minus-sign sector constancy as a field-general route to (L) | Fails at squares with r ≡ 1 (mod 4), where (L) holds. |
| Subgroup and coset line as a priority | No covariate effect of critical divisors on δ_p at \|ρ\| < 0.2 over 438 primes. |
| Critical-branch plan of Rounds 150–193; cold line | Covers the critical branch only, loses powers where a sharp constant is needed, and rests on the two external `cand:gp-*` statements at a strength the target does not imply; cold has no signed mechanism (paused since Round 189). |

Measured answer to the question in the issue comment ("how often did two routes turn out to depend on the same estimate without anyone noticing?"), from `python3 scripts/shared_obligations.py` on 2026-11-24: 67 batches closed, 5 classifiable overlap groups, 2 recognized before dispatch and 3 missed (Rounds 183, 184, 194), of which 2 would have changed a mission. All three misses were found after the overlap review was handed to an independent auditor writing blind (from Round 182 on); before that the same agent wrote both sides and found none. The Round 194 miss is a shared measurement, classified by the coordinator more strictly than by the auditor.

**Reading path**

- `coordination/checkpoints/round-194.md`
- `research/round-194-acceptance.json`
- `research/native-claude-audit-194.md` (sections "Cross-report consistency" and "Strategic assessment")
- `coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md`
- `coordination/shared-obligations/round-194-after.json`
