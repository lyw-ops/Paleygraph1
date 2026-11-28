# Proposed research mission: optimal-pair-spread-proof

Coordinator record: coordination/round-219.json
Record SHA-256: ae4e0d6924848950f9426afd445c747ba4f9218aeceda1591a775be652dc1227
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove, or obstruct on a cofinal family of primes p≡1 mod 4, the existence of an even theta-optimal pair with ∑_{a≠1}(F₊(a)²+F₋(a)²)=o(n^(1/6)) (cand:optimal-pair-spread). Which property of the prime Paley Fourier LP forces an optimizer to spread in l2, and where do the square-order subfield row and the Walsh planted block escape it?

## Why this call is worth making
Round 219 proved that this one static statement implies the first user-specified estimate, and that it is equivalent to boundedness of the zero-floor orbit at the scale n^(1/6) for all time. The Schur-square identities of the proof report restate it as two autoconvolution deficits. The dynamic route at the single time 4T was found to reduce to the energy budget, which the failing comparison families also satisfy, so the static statement is the form in which a prime-specific input can enter. Sampled primes show D_p² near 5.0 to 5.7 against the needed o(n^(1/6)).

## Current proof obligation
cand:delayed-window-negative-tail is open. The static sufficient condition is cand:optimal-pair-spread: an even theta-optimal pair with ∑_{a≠1}(F₊(a)²+F₋(a)²)=o(n^(1/6)) at all primes p≡1 mod 4; the gap to the entry bound is n^(1/3). The audit's derivation that the credited tail forces limsup κ_p·ρ_b ≤ 1 needs a second check. ρ_b→1 at primes is measured, not proved. Then the second user-specified estimate (nonzero-frequency Jacobi pairing ≥ g−h/√n−o(1)), and beyond both cand:theta-plus-upper-primes and cand:theta-minus-upper-primes with leading constant one in √n.

## Scope
Primes p≡1 mod 4, n=(p−1)/2, Q the nonzero squares, s(a)=χ(1−a) on Q. A feasible row for sign σ is a real even function F on Q with F(1)=1, support in {1}∪{s=σ} and nonnegative spectrum; ϑ_σ is the maximum of ∑_a F(a), with ϑ₊=ϑ(H̄), ϑ₋=ϑ(H) and ϑ₊ϑ₋=n. κ_p=ϑ₋/√n. Target: for each prime a choice of optimal rows with ∑_{a≠1}(F₊(a)²+F₋(a)²)=o(n^(1/6)); an obstruction must bound every optimal pair from below at the scale n^(1/6) on a cofinal family. Start from Sections 3 and 5 of research/native-claude-zero-floor-negative-part-219.md as corrected in research/gpt-isolated-audit-219.md: the fixed-point correspondence, the budget identity, the Schur-square bound D_p² ≤ ϑ₊+ϑ₋−2 and the identity ‖v‖²=κ_p(√n−∑_{k≠0}u*(k)(v∗v)(k)). Weaker statements that still give the tail may be proved instead and must be labelled: the approximate-pair criterion (a cone pair with ‖u−v‖²=o(√T) and relative duality gap o(n^(−1/2))), or a fixed point of the positive-floor map at τ=1/T with squared norm o(√T). Also recheck Section E of the audit, which derives from the credited tail itself that limsup κ_p·ρ_b ≤ 1 using m=ρ_b+o(1); only the auditor has checked it. Any proof must use an input that fails for the reverse side of square orders q=r² (where the subfield row has squared norm r−1) and for the Walsh five-cell reflection; name it. A result on a density-one or congruence subclass, or one that assumes a bound on κ_p, must be labelled as such. The census of small and structured primes is assigned to the other call of this round, and the second estimate (nonzero-frequency Jacobi pairing) is outside this call.

## How the result changes the next decision
- If supported: After independent audit, (S), cand:zero-floor-negative-part and the first user-specified estimate cand:delayed-window-negative-tail hold. The next call is the nonzero-frequency Jacobi pairing lower bound g−h/√n−o(1).
- If refuted: A lower bound at the scale n^(1/6) for every optimal pair on a cofinal family closes the static route there and leaves the tail open on that family. The next step evaluates κ_p·ρ_b on it: a value above 1+ε refutes the tail there by Section E of the audit.
- If inconclusive: State which of the two autoconvolution deficits remains uncontrolled, at what scale, and whether the weaker approximate-pair or positive-floor criteria are easier; say whether the obstacle is present on the comparison families.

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

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

