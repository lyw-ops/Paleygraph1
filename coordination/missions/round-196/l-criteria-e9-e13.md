# Proposed research mission: l-criteria-e9-e13

Coordinator record: coordination/round-195.json
Record SHA-256: ed7bb37714212379a42e6b6a2028fc0d03086f00527985aaea415260d953e7ea
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Evaluate the two (L)-side inventory rows that Round 195 did not reach, E9 (the feasible positive row with mark, research/averaged-mark-35.md section 1) and E13 (the critical-slice score S_{-,T}, research/critical-shell-44.md), with the definitions of those notes, for the minus sign at squares q = r^2 with r = 1 mod 4 and r = 3 mod 4 separately, at non-square prime powers and at matched primes. Does either fail at squares, where (L) holds?

## Why this call is worth making
It is the unfinished part of the Round 195 mission and costs one LP per order and depth at n up to about 3000. A criterion that fails where its conclusion holds is removed from the candidates; one that holds becomes a second candidate next to the l2 criterion.

## Current proof obligation
cand:theta-minus-upper-primes is open. Not known whether cand:smoothed-spectrum-l2-primes is implied by the half it would prove; if not, it is stronger than its conclusion and falls under the roadmap's admission rule 2. The parity input is stated in the archive for primes and squares only and its acceptance status is not established here. Inventory rows E9 and E13 were not evaluated. Squares do not discriminate between criteria of this type.

## Scope
Computation on existing criteria only; no new criterion, no proof; floating finite evidence. Quote each definition with its note and section before computing; if a row is not computable as stated outside prime fields, say so and stop on that row. Orders with n up to about 3000: at least four squares in each residue class of r, the non-square prime powers 13^3, 5^5, 17^3 and smaller, and primes matched in n chosen by a stated rule. Read theta values, where a row needs them, from research/paley-194-nsuniv-table.csv (non-square orders), the exact square formulas, and for primes from data/theta-certified.csv (20 primes, p <= 1997 only) or research/paley-194-pscan-paley.csv (floating, every prime p = 1 mod 4 up to 5000); state for each benchmark the range it covers and do not use one outside its range; do not recompute them as benchmarks. Report each row separately as holds on the range, fails on the range or unclear, in each of the four classes, with the numbers; say whether the test can fail at all on the range (the E15 test of Round 195 was vacuous). Rows E9 and E13 reach (L) only through cand:fixed-depth-marked-cancellation (see the shared statement): for each row say exactly where that input enters, evaluate the row's own quantity, and do not draw a conclusion about field-generality of the implication to (L) at non-square prime powers; the status of that input is examined by the call l2-criterion-necessity in the same batch.

## How the result changes the next decision
- If supported: If a row fails at squares in either residue class: record it as not field-general and remove it from the candidates for (L).
- If refuted: If a row holds in all four classes on the range and the test is not vacuous: record it as a second candidate criterion with its exact statement, to be put to the same necessity question as the l2 criterion before any proof attempt.
- If inconclusive: If a row is not computable as stated or the test is vacuous on the range: record that and leave the row unclassified.

## Shared proof obligations

- `cand:fixed-depth-marked-cancellation` — Fixed-depth marked cancellation, the arithmetic input common to the archive's depth-T criteria: for each fixed floor tau > 0 and fixed depth T, the marked coordinate of the depth-T iterate tends to 0 along primes p = 1 mod 4 (field first, then depth and floor). It is the input behind 'fixed-depth parity gives H_T-bar = o(1) for every fixed T' in research/signed-drift.md (the step from the l2 criterion to (L) and (U)), behind 'inherited fixed-depth marked cancellation' in research/averaged-mark-35.md (row E9) and behind 'fixed-depth marked cancellation suffices for B_T/T -> 0' in research/critical-shell-44.md (row E13); the archive attributes it to the Round 38 marked window (research/vanishing-floor-38.md) and shows it failing at squares (marked coordinate 0.635 at 97^2 against 0.00081 at p = 9413, tau = 0.05, depth 1024, research/iteration-parity.md). This wording is the coordinator's paraphrase from those four notes, written before dispatch and not checked against the Round 38 proof; its exact statement, the acceptance record that contains its proof at primes, whether that proof uses primality, and its status at non-square prime powers are not established here.

## Read these sources

- research/round-194-acceptance.json (SHA-256 7a5cc1e05eb99e621c5ce039e2e787fa91429ae0ea5973bcb740cc607c87c24d)
- research/round-195-acceptance.json (SHA-256 3b72d66f82a1e4b5c274464c5f95956cb494a23b29f0635ae8bbb4cece69fd8d)
- research/native-claude-obstruction-inventory-lu-194.md (SHA-256 3728911c3863ec97a59fbdaca9b13dc6df3e1c72b73e945618e487622405c2c0)
- research/native-claude-audit-195.md (SHA-256 1a0534b38b302e43e0e1ac36c6e4335cff32c27c72eb1bbf124a077598b41ff1)
- research/native-claude-l-criteria-field-test-195.md (SHA-256 2297e98b071f8aa6b4b1bcd42fa54e08e7756409b53b25735fdb9f362cc66b85)
- research/averaged-mark-35.md (SHA-256 ca083dab20e92db24e3ed27ae1b521e01cb52eac9bfee3facddf422a81f7f90b)
- research/critical-shell-44.md (SHA-256 67db34e693ff9221b1e26bcb34245073ba92e96db4bec2e61ac06de68946d4ea)
- research/paley-194-nsuniv-table.csv (SHA-256 e2423a8ffa259dc890b0423ac9b1b1599961365b174ea67f6be30ab0f806d518)
- research/paley-194-nsuniv-field.py (SHA-256 8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7)
- research/paley-195-lcrit-compute.py (SHA-256 21ef548c5a645d47153d45470f58983d19dde33adc76f50ca4f4344e78504abb)
- theta.py (SHA-256 95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)
- research/paley-194-pscan-paley.csv (SHA-256 0851d549f34a5c8ce77fd548d0303e7bab30a15826807ca510184a59747f51e9)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

