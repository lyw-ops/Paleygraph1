# Proposed research mission: gpt-density-scale-input-343

Coordinator record: coordination/round-342.json
Record SHA-256: 60109ee20ca9a64cf7150307c363b995302f3f681f86d0b5190b227c63bcf850
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line N. Find a prime-specific input at density scale for U(c) and attack its first step. U(c) says that no unit vector on D (about p/4 points) is nearly fixed by T; equivalently no function supported on D has its Fourier transform concentrated in l2 on the quadratic residues; equivalently the three reflections diag chi(x), diag chi(x - 1) and T have no approximately common fixed vector. Every prime-specific input that has paid so far concerns point sets of about sqrt p points. Choose one input that is false at squares and applies to objects of size comparable to p, for example: direction theorems for the graph of a function on F_p (Redei and Megyesi; Lovasz and Schrijver; Ball, Blokhuis, Brouwer, Storme and Szonyi) or the Carlitz and McConnel rigidity theorem, in a weighted or robust form; Redei polynomials of weighted point sets or multisets of size up to p; the Chebotarev and Tao uncertainty principle used through a property of the pair (D, residues) beyond their sizes; or a better candidate from the literature. State one target lemma whose specialization bounds <f, M f> for vectors f that are spread over D (for instance flat modulus on D, or |f| <= C ||f||/sqrt|D|), say exactly how it pays toward U(c) and why it is not one of the recorded restatements, give a first step that one round can prove or refute and a stop rule checked against known bounds, then attack the first step to a proof, a refutation, a proved barrier for a stated method class, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
Both R342 audits locate what is missing: the vectors that matter for U(c) are spread over D, and nothing on record is prime-specific at that scale. The route table of R332 names no technique for U(c). The Redei minor came from the direction-theorem literature in R341 and paid at once; the same literature has theorems for point sets of size p that the project has not used.

## Current proof obligation
The edge bound for unit vectors on D that are not concentrated within l2 distance 10^(-3) on 1.03 sqrt p coordinates, which is U(c) up to the constant. A gap on supports of K sqrt p points for every K would not give it: the constant decays with K and the computed near-top eigenvectors of M are delocalized (R325 Section 7); the step from K sqrt p to |D| = (p - 5)/4 is on record only as an inverse-theorem restatement (filter 13). No prime-specific input at density scale is on record.

## Scope
Primes p = 1 mod 4; chi the quadratic character, T = [chi(x - y)/sqrt p] on F_p, D = D_+ = {x : chi(x) = chi(1 - x) = 1}, M the block of T on D, U(c) as in research/claude-a2-spectral-edge-325.md Section 0. Proved inputs available (agent acceptance): R341 Theorem W and Corollary S, the Redei minor (1) and (1'), R342 line B2 (every amplitude on supports of at most 1.03 sqrt p points; the signed triangle bound |H(V)| <= 0.88 v(v - 1)(v - 2) for every V with |V| > 0.99 sqrt p, of any size, and its mask form), R342 line A2 (Lemma E, Theorem W^s, Corollary F, Theorem B). Every step says where it fails at squares q = r^2, where lambda_max(M) -> 1 (R325 identity (1.1), research/square-order-control.md). Excluded by the R332 filters: trace or moment proofs with term-by-term bounds valid over all finite fields (filter 4); a gap for all sets of a given size for the frequency operator (filter 3: a proposal must use the actual set); per-sum statements about Jacobi sums (filter 10); the quantitative Chebotarev, approximate-inverse and inverse-theorem forms of U(c) offered as answers (filter 13). A stop rule must be checked against known bounds: ||M|| <= 1, R325 Theorems A to D, the R341 indicator results for |A| <= K sqrt p, R342 line B2 and Corollary F. Statements labelled proved, cited, numerical or heuristic. Single call without repository access: the cited material is inlined. Literature claims carry exact references and theorem numbers. Output saved as research/gpt-density-scale-input-343.md with the raw output under coordination/drafts/.

## How the result changes the next decision
- If supported: A proved first step at density scale: after the audit, the class of vectors reached and the reduction left to U(c) go to the user with the next step for R344.
- If refuted: A refutation or a barrier for the chosen input is recorded with its scope; with line S it decides whether the U(c) campaign has a next step or stops.
- If inconclusive: The target lemma and the exact failing inequality are recorded as the open lemma, after the audit has checked the stop rule against known bounds and filter 13.

## Shared proof obligations

- `cand:a2-spectral-edge-uc` — U(c) (research/claude-dispersion-proof-route-324.md, spectral form; research/claude-a2-spectral-edge-325.md, Section 0): there are c > 0 and p_0 such that for every prime p = 1 mod 4 with p >= p_0, lambda_max(M) <= 1 - c, where D = D_+ = {x in F_p : chi(x) = chi(1 - x) = 1} and M = [chi(x - y)/sqrt(p)] for x, y in D; equivalently <f, M f> <= (1 - c)||f||^2 for every f : D -> C.

## Read these sources

- research/round-341-acceptance.json (SHA-256 a3012cdaa948996ae2b441541b484d3f27fdab0d4c172df12a59279db748e127)
- research/round-342-acceptance.json (SHA-256 95973941a7b1bea39bbf2feeec0ca76efac7b720bb3312ba3ac0d07f02b3092e)
- research/gpt-weighted-redei-342.md (SHA-256 e38bfbc80f84abbb73dff2645b09fb36f016cc65c3aab5080da270f4e587cc6e)
- research/claude-independent-audit-weighted-redei-342.md (SHA-256 989345c9a2b710f1e582887e89643ca6be951372e610b364cd489151dfc1108a)
- research/claude-weighted-wronskian-342.md (SHA-256 38b699b2a34d37f934f021f7427c846a73793d81a4b3fcef45fe702b42c60572)
- research/claude-independent-audit-weighted-wronskian-342.md (SHA-256 3e31a11de52d007ca15e8a0d1053fc3af07e6a62de3bd1e2a57cc9c3a2781088)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/gpt-direction-theorems-341.md (SHA-256 d4c23d885446be0dcce5790cdbd5cdebd390bc58351b7a2c8ec397b08c0a653f)
- research/claude-independent-audit-direction-theorems-341.md (SHA-256 70359a333135dded33da358185c7d35afa50994f46a299cbddf11c5fd6ceec8a)
- research/claude-second-audit-direction-theorems-341.md (SHA-256 4753fd101c3e6d16e6fa084968dad82517753886e4f04b48904655e0d8a5c453)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

