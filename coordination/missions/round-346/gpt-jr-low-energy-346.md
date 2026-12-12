# Proposed research mission: gpt-jr-low-energy-346

Coordinator record: coordination/round-345.json
Record SHA-256: e73a1bf0a53a7dbf2c26e407533d2537bc9067a1750cf30e2462e08cbe3cd832
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Low-energy rectangles of JR. Notation of R345: p = 1 mod 4 prime, r = sqrt p, n = (p - 1)/2, G the character group of Q, m = floor(n/r), k(j) = r^(-1) sum over x in Q of chi(1 - x) j(x), R(A, B) = m^(-2) sum over a in A, b in B of k(a - b), E(A) = sum over t of |A cap (A + t)|^2. Prove or refute: there are fixed eta > 0 and delta > 0 such that for all large primes p = 1 mod 4 and all A, B in G with |A| = |B| = m and E(A), E(B) <= eta m^3, |R(A, B)| <= 1 - delta. If this cannot be proved, prove the strongest fixed loss on a named low-energy class (for example generic or random sets, Sidon-type sets, sets with all overlaps at most eta m), or a barrier: a model that satisfies the entry cap |k| <= 1, the near-isometry of the kernel, equidistribution of k as cited and the R341 and R342 inputs as they are stated on record, yet has low-energy rectangles with |R| tending to 1, so that those inputs alone cannot give the bound.

## Why this call is worth making
R345 proved the high-energy exclusion (Theorem R345: near-maximal rectangles have energies below 0.501 m^3) and the audit located the obstacle of the JR campaign at the other end: the generic rectangle has normalized energy o(1), where JR is a bilinear Jacobi-sum bound at |A||B| of order p, the scale at which orthogonality is trivial, with no technique on record. The auditor recommends this question instead of the worker's JR45, whose proof would not change the assessment. Numerically JR holds with a wide margin (largest |R| found 0.47, 0.40, 0.44 at p = 4001, 9973, 10009), so a fixed loss is plausible and the question is whether any prime-specific input reaches it. The user chose this round and authorized 346; GPT Astra 6.3 is the worker at the user's word.

## Current proof obligation
JR itself. The proved step covers only rectangles with additive energy a fixed fraction of m^3; the generic rectangle has normalized energy o(1), where JR is a bilinear Jacobi-sum bound at |A||B| of order p, the scale at which orthogonality is trivial. Needed: a fixed loss for rectangles with both energies at most eta m^3 for some fixed eta > 0, with an input that fails at squares; no technique for it is on record.

## Scope
All statements at primes p = 1 mod 4 with p large; A, B arbitrary subsets of G of size exactly m unless a class is named; constants fixed and explicit. Every step says where it fails at squares q = r^2, where |R| = 1 exactly on the norm-one circle with its quadratic character (audit C4): a step that also holds at squares cannot give the loss. A barrier must state exactly which recorded inputs the model satisfies, with their hypotheses, and must not be the square model itself unless it is shown that no recorded prime-specific input excludes it at primes. Not acceptable: JR45 or any other statement about rectangles with energy a fixed fraction of m^3; a restatement of JR, of S1 or of U(c) (filter 13); per-sum Jacobi statements (filter 10); an appeal to equidistribution with the difference distribution replaced by the uniform measure. R342 Corollary F is used in its accepted one-sided form with the nonsquare dilation (audit C1). Statements labelled proved, cited, numerical or heuristic. Single call without repository access; the cited material is inlined and hashed in the manifest. Output: research/gpt-jr-low-energy-346.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: A fixed loss is proved for all low-energy rectangles, or for a named class that covers the generic rectangle: after an independent audit, JR is weakened to the remaining intermediate range between the proved low-energy and high-energy ranges, and the user is asked for a budget on that range.
- If refuted: A barrier is proved, or the bound is refuted on a low-energy family at primes: the JR campaign stops; JR stays on record as a sharpened core-size form of the C24 structured half with the R345 partial step and the barrier's scope; the user decides between a new route selection and a pause.
- If inconclusive: Stop rule of the round: if it gives neither a fixed loss on a low-energy class nor a new input that fails at squares and is usable for a later step, the JR campaign stops as in the refutation branch. A partial estimate with its exact failing inequality is recorded as the open lemma only if the audit finds that one further round can decide it.

## Read these sources

- research/round-344-acceptance.json (SHA-256 4846064c5e56c070b5615da7821ac87f29aff52ade3029b0ad5bc110a0c5c97a)
- research/round-345-acceptance.json (SHA-256 d7b7edf3c67832a65df8aab5e31bc34f32b9bf310769fd305794a0b040206257)
- research/gpt-campaign-target-345.md (SHA-256 006b41303d78629e97db28275139b9928e7a1444f9060dc3a946654c14e7e0d5)
- research/claude-independent-audit-campaign-target-345.md (SHA-256 8aa5863aed01a50369a27cec7b472dcc376db43291ef455a91fe858a64d5a47a)
- research/claude-weighted-wronskian-342.md (SHA-256 38b699b2a34d37f934f021f7427c846a73793d81a4b3fcef45fe702b42c60572)
- research/claude-independent-audit-weighted-wronskian-342.md (SHA-256 3e31a11de52d007ca15e8a0d1053fc3af07e6a62de3bd1e2a57cc9c3a2781088)
- research/gpt-weighted-redei-342.md (SHA-256 e38bfbc80f84abbb73dff2645b09fb36f016cc65c3aab5080da270f4e587cc6e)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/paley-345-audit-rectangles.py (SHA-256 3ad19d426dceb8846c32a062cb430dc6d8e5732cbcac44d8ffc0bc331750ebcf)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

