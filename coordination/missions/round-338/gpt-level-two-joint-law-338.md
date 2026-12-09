# Proposed research mission: gpt-level-two-joint-law-338

Coordinator record: coordination/round-337.json
Record SHA-256: 8fb31d0a7f47dc71fe78744429d60bf1590e3cd82358e90035feedbefd1a3129
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Determine the level-two joint law. With Y_m = K T_m(x) the level-one fields of round 23, put W_{a,b} = K(T_a(x) Y_b) for fixed a >= 1, b >= 2. As q runs over all prime powers q = 1 mod 4 and for every fixed M, determine the joint limit law over the frequencies of (x, Y_2, ..., Y_M, W_{a,b} : a, b <= M): the monodromy groups, the marginal law of each W_{a,b}, and which independences or couplings hold with the level-one fields and among the W. Round 32 did this for one family, (x, K(x^2), K(x K(x^2))). First decidable case: the combined law of (x, Y_2, ..., Y_M, K(x K(x^2))), which joins the round-23 symplectic factors to the round-32 rank-three factors. Then decide the audit's question: does the class closure{D(f(x) + gamma x K(x^2))} obey the root ceiling 1/sqrt 2 under conditions 1, 2 and 4 of (M)?

## Why this call is worth making
R337 excluded level one and its audit showed that every further case of K1, in the form eps_L(B) -> 0, needs joint laws of nested fields that are not on record beyond one family. The level-two law is the first of these and is also the input for the existence of the fixed-depth limit at depth 4. The user chose this attack.

## Current proof obligation
(M) itself. In the quantitative form named by the audit: eps_L(B) -> 0 as L -> infinity for some fixed B, where eps_L(B) is the least defect of level-L rows with root at least 1 and norm at most B. The next case needs level-two joint laws that are not on record. Independently, the round-23 and round-32 laws have never been rechecked.

## Scope
A proof attempt on one stated problem, not a route review. Field-general: all prime powers q = 1 mod 4, both orientations, squares included; any characteristic restriction in a cited theorem is stated. Allowed inputs: the R337 report and audit, the round-23, round-31 and round-32 notes, the pass 13 package, the R336 report for notation, and published theorems cited precisely (Katz, Convolution and Equidistribution; Goursat-Kolchin-Ribet; Deligne). The worker has no repository access; files are inlined and their hashes are in the round manifest. Every step is labelled proved, cited or conjectural. Minimum acceptable result if the full law is out of reach: the exact sheaf-theoretic description of W_{a,b} (which convolution word, rank, weights, local monodromy), the list of low mixed moments that follow rigorously from K^2 = I - J and the level-one law, and the single group-theoretic statement that is missing. Products of two or more level-one fields inside K are outside the scope unless the single-product case is finished. Output: research/gpt-level-two-joint-law-338.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: With the law proved and audited, R339 decides the level-two cap (the separator of R337 extended to level two) or, if the fields beat the cap, records the first positive step toward (M). The depth-4 limit of the orbit becomes a stated corollary to check.
- If refuted: If the law is shown to depend on the family of fields (primes against squares, or on the characteristic), the fixed-depth limits of R336 do not exist as stated beyond depth 3, the K1 formulation must be restricted to subfamilies, and the user decides.
- If inconclusive: The missing group-theoretic statement is recorded. The coordinator reports to the user before using another round: three diagnostics without payment is the stop rule.

## Read these sources

- research/round-336-acceptance.json (SHA-256 897071b373450a78b4b6888dd80486a266581e86271bb4c855dc2e7397f5ee7a)
- research/round-337-acceptance.json (SHA-256 5b35b5e7ef3633de3109bd60cd70bc7b447ba303b3d22b377dc174d131e8f2b5)
- research/gpt-k1-limit-certificate-337.md (SHA-256 982b64d173f7c2594c0d7a3629bc494a260b04226dcc9de65c54adf2e5f309c4)
- research/claude-independent-audit-k1-limit-certificate-337.md (SHA-256 90613c8bfe40f6c4121ceab8902ec8a7587bf6e3da75e85a6d28bb615c1f1475)
- research/joint-law-32.md (SHA-256 b9aae9238545ad13d174732cf2bfed8c0bf2d5446c1843119dd1ec5796681dfd)
- research/parallel-graph-shapes-23.md (SHA-256 53e5a612bb2b00e14de44bb9d0a332de14ffed6ffa2e560c39b114add7cf0236)
- research/parallel-fixed-width-13.md (SHA-256 25ee751e775efb98f699d0273f2148ab1dde1caea45426da4d03d4e070ac7341)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

