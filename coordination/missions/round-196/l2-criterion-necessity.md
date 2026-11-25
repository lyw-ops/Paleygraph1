# Proposed research mission: l2-criterion-necessity

Coordinator record: coordination/round-195.json
Record SHA-256: ed7bb37714212379a42e6b6a2028fc0d03086f00527985aaea415260d953e7ea
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For the criterion cand:smoothed-spectrum-l2-primes (for sigma = +/- and each fixed tau, ||A_sigma(tau)||_2 stays bounded along the family, with A_+/- = (Phi(v) +/- v)/2 at the stationary point v = K Phi(v) of research/signed-drift.md): (i) along a family of even sign arrays, does theta_sigma <= (1+o(1)) sqrt n imply that bound, that is, is the criterion implied by its own conclusion? Decide by a proof or by a counter-model (for instance degree-matched random circulants or an explicit family in which theta_sigma/sqrt n stays bounded by 1 + o(1) while the norm grows). (ii) State the exact fixed-depth parity statement that turns the criterion into (L) for sigma = - and into (U) for sigma = +, name the accepted record that contains its proof at primes, say whether that proof uses primality, and measure the parity quantity at 5^9, 17^5, 113^3 against primes of matched n. (iii) Extend ||A_+/-(tau)||_2 at primes to n about 10^7 and to tau = 0.002.

## Why this call is worth making
It is the only candidate left for either half after Round 195, it passed the square test on a range for both signs, and it is not known whether it is stronger than the half it would prove. The roadmap's admission rule requires that to be settled before any proof attempt on it.

## Current proof obligation
cand:theta-minus-upper-primes is open. Not known whether cand:smoothed-spectrum-l2-primes is implied by the half it would prove; if not, it is stronger than its conclusion and falls under the roadmap's admission rule 2. The parity input is stated in the archive for primes and squares only and its acceptance status is not established here. Inventory rows E9 and E13 were not evaluated. Squares do not discriminate between criteria of this type.

## Scope
Mathematics with small numerics; each half stated separately (sigma = - for cand:theta-minus-upper-primes, sigma = + for cand:theta-plus-upper-primes); class: primes p = 1 mod 4, with squares in both residue classes of r and non-square prime powers including 5^9 as controls. Not a proof attempt at either half. Square controls: sigma = + must fail and the size must be explained (the subfield function has sum of squares r - 1, predicting about sqrt((r-1)W); 26.6 predicted against 26.06 measured at 701^2, tau = 0.01); sigma = - must hold in both residue classes, and the call must deal with the audit's remark that at r = 1 mod 4 the indicator of N^2 is an optimal minus-feasible function with unbounded l2 norm, so that a criterion phrased for arbitrary near-optimal functions fails at squares where (L) holds and any proof must use the smoothing (q to infinity at fixed tau, then tau to 0). Non-square test: reproduce ||A_+/-||_2 of about 1.93 at 5^9 and 17^5 and measure the parity input there. Build sign arrays with research/paley-195-nsscan-field.py (the fast construction) and do not rebuild arrays that already exist for a different purpose without saying so. Any comparison of a non-square order with primes uses primes of matched n computed in this call, with the selection rule stated before computing. Keep proved statements, conditional statements and floating evidence apart. Part (ii) is the place where cand:fixed-depth-marked-cancellation is settled for this batch: quote its exact statement from the source notes, name the accepted record with its proof at primes, and report its status at squares and at non-square prime powers; the other call of the batch relies on this and does not re-derive it.

## How the result changes the next decision
- If supported: If the criterion is implied by its conclusion (for a sign): it is an equivalent reformulation of that half; record it as such and ask next whether it suggests a mechanism, with the parity input as the remaining separate obligation.
- If refuted: If a counter-model shows it is not implied: the criterion is stronger than its conclusion and is set aside under admission rule 2; both halves are then without a candidate and the decision is hold.
- If inconclusive: If neither is obtained, or the parity statement is unproved at primes or fails at a control: record that the route has two open inputs, with the exact statements, and do not issue a proof attempt on it.

## Shared proof obligations

- `cand:fixed-depth-marked-cancellation` — Fixed-depth marked cancellation, the arithmetic input common to the archive's depth-T criteria: for each fixed floor tau > 0 and fixed depth T, the marked coordinate of the depth-T iterate tends to 0 along primes p = 1 mod 4 (field first, then depth and floor). It is the input behind 'fixed-depth parity gives H_T-bar = o(1) for every fixed T' in research/signed-drift.md (the step from the l2 criterion to (L) and (U)), behind 'inherited fixed-depth marked cancellation' in research/averaged-mark-35.md (row E9) and behind 'fixed-depth marked cancellation suffices for B_T/T -> 0' in research/critical-shell-44.md (row E13); the archive attributes it to the Round 38 marked window (research/vanishing-floor-38.md) and shows it failing at squares (marked coordinate 0.635 at 97^2 against 0.00081 at p = 9413, tau = 0.05, depth 1024, research/iteration-parity.md). This wording is the coordinator's paraphrase from those four notes, written before dispatch and not checked against the Round 38 proof; its exact statement, the acceptance record that contains its proof at primes, whether that proof uses primality, and its status at non-square prime powers are not established here.

## Read these sources

- research/round-194-acceptance.json (SHA-256 7a5cc1e05eb99e621c5ce039e2e787fa91429ae0ea5973bcb740cc607c87c24d)
- research/round-195-acceptance.json (SHA-256 3b72d66f82a1e4b5c274464c5f95956cb494a23b29f0635ae8bbb4cece69fd8d)
- research/native-claude-audit-195.md (SHA-256 1a0534b38b302e43e0e1ac36c6e4335cff32c27c72eb1bbf124a077598b41ff1)
- research/native-claude-l-criteria-field-test-195.md (SHA-256 2297e98b071f8aa6b4b1bcd42fa54e08e7756409b53b25735fdb9f362cc66b85)
- research/signed-drift.md (SHA-256 95220ffd9103736ab9ecb53a535e78fc9cf6fb70bf395bb2092555c673fac1b3)
- research/iteration-parity.md (SHA-256 9b33ce2acc86cb09e27b7d7272dfe784d9faed99708d989c1c4c2908d83f2ccf)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- square_control.py (SHA-256 ce5f906833a054edc4943273c82fc20c7aed2217af7ec69cb327d5be72df3122)
- smoothing.py (SHA-256 39c7a64f2473e3c25d6b06f1e14bb154da4913b451fd9413d64137a26e7e12bb)
- theta.py (SHA-256 95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2)
- research/paley-195-nsscan-field.py (SHA-256 32c89bda0c6fd7f36a8a3b7990d4cc142611871ca1834027a83613d1de65769e)
- research/paley-195-lcrit-compute.py (SHA-256 21ef548c5a645d47153d45470f58983d19dde33adc76f50ca4f4344e78504abb)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

