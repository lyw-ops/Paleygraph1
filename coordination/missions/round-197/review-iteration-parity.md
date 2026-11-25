# Proposed research mission: review-iteration-parity

Coordinator record: coordination/round-196.json
Record SHA-256: 153c23f741c1f99c6d3bc9a002ea6e75481ade8b447a22f1cf820280d6959c2d
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Is the proof draft research/iteration-parity.md correct? Check line by line (1) its statement: for every fixed smoothing weight tau > 0 and every fixed number t of Picard updates, the marked coordinate v^(t)_0 tends to 0 through primes p = 1 mod 4, with the companion statements the draft makes (z^(t)_0, the vanishing of fixed-degree odd bulk means, the uniform fixed-expression trace estimates); (2) each step of the argument: the two types of local inertia at 1, their behaviour under the quadratic twist, duality and middle convolution, the use of Rojas-Leon's finite-point formula (Theorem 5.1) and Corollary 5.7 and of Katz's middle-convolution category with the hypotheses verified at source, the exclusion of a delta_1 summand for an odd number of negative factors, the uniformity in p of the trace estimates, and the passage from sheaf-theoretic statements to the Picard iterates of the smoothing map; (3) for which field orders q = 1 mod 4 the argument is valid as written (primes, squares, other prime powers) and where primality is or is not used; (4) whether the downstream uses need more than the draft proves: the parity statement (P) of research/signed-drift.md, equation (7) of research/averaged-mark-35.md, B_T/T -> 0 in research/critical-shell-44.md, and the quantitative window of research/vanishing-floor-38.md accepted in Round 38 conditionally on the draft.

## Why this call is worth making
Round 196 found that the statement behind every depth-T criterion of the archive is this draft, that it has never been audited, that 62 acceptance records carry it as an inherited dependency, and that even its statement had drifted in the coordination layer (the coordinator recorded it wrongly before dispatch). The search is on hold, so this is the one piece of work whose outcome changes the status of existing records.

## Current proof obligation
cand:theta-minus-upper-primes is open and has no admitted first step. Open and not queued: whether the l2 criterion follows from (L) along primes or in the parity class. Queued on the user's instruction of 2026-11-25: an independent audit of the proof draft research/iteration-parity.md behind cand:fixed-depth-marked-cancellation. The l2 criterion is kept as a diagnostic only.

## Scope
A review, not new mathematics and not a search call: it changes the status of existing records, not of the target. Do not edit the draft or any accepted note; write corrections into the review. Read Katz and Rojas-Leon at source for every cited statement and quote the hypotheses; a citation that cannot be retrieved is marked not verified, never trusted from memory. Separate four outcomes for each step: correct as written, correct with a stated repair, gap (state exactly what is missing), wrong (give the failing instance). Controls: the argument must be consistent with the Round 196 numerics (fixed-depth marks of order n^(-1/2) at primes with n from 10^3 to 10^6 and depth up to 512, at squares in both residue classes of r with a constant growing linearly in depth, and at 5^9, 17^5, 113^3); and it must not prove too much: at squares the mark does not vanish as the depth grows (0.635 at 97^2, depth 1024, tau = 0.05, research/iteration-parity.md itself), so any step that would give cancellation uniformly in depth is wrong. Verify small exact instances numerically where a step can be tested (for example the first few Picard updates at small primes, and at a square). List the acceptance records that carry the draft as an inherited dependency and say, for each kind of downstream use, whether it is covered by what the draft proves. No claim about the target.

## How the result changes the next decision
- If supported: If the draft is correct as written or with stated repairs, in a stated class of field orders: record cand:fixed-depth-marked-cancellation as an agent-reviewed proof in that class (still not human review), with the exact statement, and record which downstream uses it covers.
- If refuted: If a step is wrong or has a gap that the review cannot repair: record the exact gap and the list of records and criteria that lose their basis (the depth-T criteria, the Round 38 window, the parity step of the l2 criterion); those records then need reassessment under the existing review process, and no proof or stored hash is edited to clear it.
- If inconclusive: If the cited results cannot be verified at source or a step can be neither confirmed nor refuted: record which steps are verified, which rest on unverified citations, and what a specialist would need to check.

## Read these sources

- research/round-195-acceptance.json (SHA-256 3b72d66f82a1e4b5c274464c5f95956cb494a23b29f0635ae8bbb4cece69fd8d)
- research/round-196-acceptance.json (SHA-256 fb763f710ab2d00bc2c77893eb02c6f9efd69546de3db4415d9a7d45a13a67a4)
- research/iteration-parity.md (SHA-256 9b33ce2acc86cb09e27b7d7272dfe784d9faed99708d989c1c4c2908d83f2ccf)
- research/signed-drift.md (SHA-256 95220ffd9103736ab9ecb53a535e78fc9cf6fb70bf395bb2092555c673fac1b3)
- research/averaged-mark-35.md (SHA-256 ca083dab20e92db24e3ed27ae1b521e01cb52eac9bfee3facddf422a81f7f90b)
- research/critical-shell-44.md (SHA-256 67db34e693ff9221b1e26bcb34245073ba92e96db4bec2e61ac06de68946d4ea)
- research/vanishing-floor-38.md (SHA-256 a3d43dd4a461747d9e1e6d227028e2a172626dce16c6f8fa3b48167909c3a7ce)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/smoothing.md (SHA-256 cb2490c00d5bf8a01e41a0c86ff8facdf27d990dec2859a3019092b6a5140d95)
- research/native-claude-l2-criterion-necessity-196.md (SHA-256 9fee773406ac0c466e7e678feb39bbf1e647a83686daddacdeca5eae5bae8775)
- research/native-claude-audit-196.md (SHA-256 b932700de0bd0f322b3e3a46613769a4f5bb89eba420b1aa2f8783f99bff8399)
- smoothing.py (SHA-256 39c7a64f2473e3c25d6b06f1e14bb154da4913b451fd9413d64137a26e7e12bb)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

