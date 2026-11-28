# Proposed research mission: optimal-pair-spread-census

Coordinator record: coordination/round-219.json
Record SHA-256: ae4e0d6924848950f9426afd445c747ba4f9218aeceda1591a775be652dc1227
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Over every prime p≡1 mod 4 up to a stated bound, and over primes selected for multiplicative structure, how large are the least squared norm of a theta-optimal pair, the product κ_p·ρ_b and the two autoconvolution deficits, and is there a family on which any of them grows or the product stays above one?

## Why this call is worth making
Rounds 218 and 219 sampled primes on ladders with a few neighbours per size; both reports and both audits note that a sparse exceptional family would not be seen. The proved necessary condition makes the product κ_p·ρ_b a refutation test for the first estimate, and the trajectory CSV of round 219 cannot supply it because it stores no time-resolved root coordinate. The census is independent of the proof call and can run beside it.

## Current proof obligation
cand:delayed-window-negative-tail is open. The static sufficient condition is cand:optimal-pair-spread: an even theta-optimal pair with ∑_{a≠1}(F₊(a)²+F₋(a)²)=o(n^(1/6)) at all primes p≡1 mod 4; the gap to the entry bound is n^(1/3). The audit's derivation that the credited tail forces limsup κ_p·ρ_b ≤ 1 needs a second check. ρ_b→1 at primes is measured, not proved. Then the second user-specified estimate (nonzero-frequency Jacobi pairing ≥ g−h/√n−o(1)), and beyond both cand:theta-plus-upper-primes and cand:theta-minus-upper-primes with leading constant one in √n.

## Scope
Primes p≡1 mod 4, n=(p−1)/2, Q the nonzero squares, s(a)=χ(1−a) on Q. A feasible row for sign σ is a real even function F on Q with F(1)=1, support in {1}∪{s=σ} and nonnegative spectrum; ϑ_σ is the maximum of ∑_a F(a), with ϑ₊=ϑ(H̄), ϑ₋=ϑ(H) and ϑ₊ϑ₋=n. κ_p=ϑ₋/√n. With T=⌈n^(1/3)⌉, b=4T and the zero-floor orbit z_0=0, z_{t+1}=(z_t+Kφ_t)/2 (root weight one, bulk weights zero), ρ_b is the mean of A_{+,t}(0)=(φ_t(0)+z_t(0))/2 over t<b. Compute, for every prime p≡1 mod 4 up to a bound of at least 20,000 (higher if the linear programs allow): ϑ₊, ϑ₋ and κ_p from the Fourier LPs with the duality gap reported; the least squared norm over the optimal face (a quadratic program on the LP-optimal face, or a stated upper bound from the orbit limit with its fixed-point residual); ρ_b and κ_p·ρ_b; the two deficits √n−∑_{k≠0}u*(k)(v*∗v*)(k) and its mirror; the energy at 4T and the hinge Z_η/n^(7/6) at η=0.005 and 0.1. Then the same quantities, with orbit-based proxies where no LP is feasible, on a ladder to at least 10⁷ and on structured primes: primes where a multiplicative subgroup of large order lies inside {1}∪{s=σ} for one sign, primes with 5-smooth n, primes just above squares, and any family the data suggest. Report the maximum and the largest outliers of each quantity as functions of p, the primes attaining them, and whether any family shows growth of the least squared norm or a product κ_p·ρ_b bounded away above one. The programs research/paley-219-zero-floor-proof-checks.py and research/paley-219-audit-orbit.py may be read; cross-check against their saved rows. All output is finite floating-point evidence unless an LP certificate is exact; a census to a bound proves nothing beyond that bound. The proof is assigned to the other call of this round.

## How the result changes the next decision
- If supported: If the least squared norm stays bounded and κ_p·ρ_b stays within a shrinking band around one on the full census and on the structured families, (S) remains the proof target with the measured margin, and the report gives the proof call the observed extremal primes.
- If refuted: If some family shows the least squared norm growing like n^(1/6) or the product staying above 1+ε, the static route or the first estimate itself is in doubt on that family; the next call studies that family alone.
- If inconclusive: Report the bound reached for the exact census, the largest outliers, and the size at which bounded and growing behaviour would separate.

## Shared proof obligations

- `cand:optimal-pair-spread` — Primes p≡1 mod 4, n=(p−1)/2, Q the nonzero squares, s(a)=χ(1−a) on Q. A feasible row for sign σ is a real even function F on Q with F(1)=1, support in {1}∪{s=σ} and nonnegative spectrum; ϑ_σ is the maximum of ∑_a F(a), with ϑ₊=ϑ(H̄), ϑ₋=ϑ(H) and ϑ₊ϑ₋=n. κ_p=ϑ₋/√n. There is a choice of optimal rows F₊, F₋ for each such prime with ∑_{a≠1}(F₊(a)²+F₋(a)²)=o(n^(1/6)) as p→∞ through all eligible primes. Equivalently the zero-floor orbit z_0=0, z_{t+1}=(z_t+Kφ_t)/2 with root weight one has sup_t‖z_t‖₂²=o(n^(1/6)).

## Read these sources

- research/round-218-acceptance.json (SHA-256 0905ac9f2e6952939a6d2896e39b4bc49f3b17c3b687061ea4001ab4d5863561)
- research/round-219-acceptance.json (SHA-256 9c1975e6a2d595758649e838d6c6ae91ac4ae9b356f2560a0b39768fea65ca5b)
- research/gpt-isolated-audit-219.md (SHA-256 da46c4749b761d578da491dda4ffb30c1e2871903fd9cade61a55b82fecfce60)
- research/native-claude-zero-floor-negative-part-219.md (SHA-256 c61f12a1a6f439ac65e665c7d4e7a0c0f582d55c6cd83cf0e18123b2aafe0253)
- research/gpt-zero-floor-mass-trajectory-219.md (SHA-256 e859034343673286fb4223d8b571ad600e275a8e54d1cf232618a31ced6f5a18)
- research/native-claude-audit-218.md (SHA-256 8d4939bd57e6f395a3c2b474a3f35e3c3b936af048108c34146f96b761a7ca90)
- research/smoothing.md (SHA-256 cb2490c00d5bf8a01e41a0c86ff8facdf27d990dec2859a3019092b6a5140d95)
- research/iteration-parity.md (SHA-256 9b33ce2acc86cb09e27b7d7272dfe784d9faed99708d989c1c4c2908d83f2ccf)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- coordination/roadmaps/delayed-window-negative-spectrum.md (SHA-256 cb0e29bd59d347317599700382569e328f2710bcee0e6175f313584f76ba5f8e)
- coordination/roadmaps/delayed-window-signed-sector-obstruction.md (SHA-256 6fa69b86d6545d2514657436808c603e1f35a8ea604cba4fb0fd922a4d3cd366)
- research/paley-219-zero-floor-proof-checks.py (SHA-256 9cf35c693bbaab60237309ca01052d4bce26c29c28c7d4171d221d53cb7ad9b6)
- research/paley-219-audit-orbit.py (SHA-256 968b64fb2cbdfcb4cd05b89ca64cac493068c07942ee39c99f75c7b7557590b6)
- research/paley-219-zero-floor-proof-fixed.csv (SHA-256 85f6fece4c683fadee7911f4d70add5b2dac67d6f70eaa3fb2d38037efbd6be2)
- research/paley-219-mass-trajectory-endpoints.csv (SHA-256 f0a6ded89d9ae77409757502543a9257ff7245ed8ed07a6a0fadc08f7a943e4b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

