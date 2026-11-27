# Proposed research mission: zero-floor-negative-part-proof

Coordinator record: coordination/round-218.json
Record SHA-256: b182a4ab3d462e4d89a572dc245465856bd175ab7afeb3f78d0dec8d2536e819
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove or refute cand:zero-floor-negative-part for all primes p≡1 mod 4: for every fixed η>0, ∑_{i≠0}((−y_{4T}⁰(i))_+−ηd)_+² = o(n^(7/6)). Which property of the prime Paley multiplier keeps the negative part of the zero-floor state bounded in energy, and where do the reverse side of square orders and the Walsh five-cell family lose it?

## Why this call is worth making
The R218 audit reduced the first user-specified estimate to this statement about one explicit orbit, with no cutoff, no positive floor and no occupation term. The proved energy bound ‖z_{4T}⁰‖₂² ≤ 8T misses it by a factor √T. On 78 sampled primes ‖z_{4T}⁰‖₂² stays near 5.66 and ∑_{t<4T}(1−g_t²) between 3.3 and 3.7, while both failing comparison families have ‖(z_{4T}⁰)_−‖₂² of order √T. The prime-field inputs tried in R218 (Burgess on few Haar details, block equidistribution) do not reach this factor, so a different mechanism is needed.

## Current proof obligation
cand:delayed-window-negative-tail is open. Its sharpened sufficient form is cand:zero-floor-negative-part: for every fixed η>0, ∑_{i≠0}((−y_{4T}⁰(i))_+−ηd)_+²=o(n^(7/6)) at all primes p≡1 mod 4; the energy bound gives O(n^(4/3)) and the missing factor is √T. The audit proposition that links the two needs a second check. Then the second user-specified estimate (nonzero-frequency Jacobi pairing ≥ g−h/√n−o(1)), and beyond both cand:theta-plus-upper-primes and cand:theta-minus-upper-primes with leading constant one in √n.

## Scope
Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. Zero-floor orbit: z_0=0, weights w_0=1 and w_i=0 for i≠0, φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, y_t=√n·z_t, g_t=‖φ_t‖₁/(2√n). First recheck the audit's proposition D2 in research/native-claude-audit-218.md (off the root E_i−U_i=(x_i−C_i)/d+ρ_i with x=(−y_{4T}⁰)_+, C≥0, ‖ρ‖₂=O(n^(1/6)log n)); it was proved by the auditing agent and no second party has checked it. Report any error. Then work on the target. Each of these implies it: (a) ‖(z_{4T}⁰)_−‖₂² = o(√T) off the root; (b) max_{i≠0}(−y_{4T}⁰(i)) = o(T); (c) ‖z_{4T}⁰‖₂² = o(√T), which by the energy identity ‖z_{t+1}‖²+‖z_{t+1}−z_t‖²=‖z_t‖²+2−2g_t² is a statement about ∑_{t<4T}(1−g_t²). Any proof must use an input that fails for the Walsh five-cell reflection of coordination/roadmaps/delayed-window-signed-sector-obstruction.md (which has K²=I−J, K1=0 and the entry bound) and on the reverse side of square orders q=r² (research/square-order-control.md); name that input and the step where each comparison family breaks. A result on a density-one or congruence subclass of primes, at another terminal time, or with an unspecified constant must be labelled as such. Numerical checks are welcome as checks of identities; they do not replace a proof. The trajectory measurements are assigned to the other call of this round, and the second estimate (nonzero-frequency Jacobi pairing) is outside this call.

## How the result changes the next decision
- If supported: After independent audit of the proof and of D2, the first user-specified estimate cand:delayed-window-negative-tail holds. The next call is the nonzero-frequency Jacobi pairing lower bound g−h/√n−o(1).
- If refuted: A proved cofinal family of eligible primes violating the target does not refute the tail, because the target drops the credit C. The next step is to evaluate C on that family and decide whether the tail survives there.
- If inconclusive: State the least open estimate with its exact scale, say whether it separates primes from both comparison families, and say which of the forms (a), (b), (c) it serves.

## Shared proof obligations

- `cand:zero-floor-negative-part` — Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. Zero-floor orbit: z_0=0, weights w_0=1 and w_i=0 for i≠0, φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, y_t=√n·z_t, g_t=‖φ_t‖₁/(2√n). For every fixed η>0, ∑_{i≠0}((−y_{4T}(i))_+−ηd)_+² = o(n^(7/6)) as p→∞ through all eligible primes.

## Read these sources

- research/round-217-acceptance.json (SHA-256 75d5c444b4bfac93ca8eb6eb265ba78cf8d105ef2b7c4c8cb6d86a3eeed67ed9)
- research/round-218-acceptance.json (SHA-256 0905ac9f2e6952939a6d2896e39b4bc49f3b17c3b687061ea4001ab4d5863561)
- research/native-claude-audit-218.md (SHA-256 8d4939bd57e6f395a3c2b474a3f35e3c3b936af048108c34146f96b761a7ca90)
- research/native-claude-delayed-window-tail-scaling-218.md (SHA-256 c4bc5ad02a88c488f959b1c52b707f2be59493483e3c97530d25f75a3104c916)
- research/gpt-delayed-window-tail-prime-input-218.md (SHA-256 8fd3dc4f07133500faa46fe5d5d647ee0ebef6131ab8cd169f98a597b94d833f)
- coordination/roadmaps/delayed-window-negative-spectrum.md (SHA-256 cb0e29bd59d347317599700382569e328f2710bcee0e6175f313584f76ba5f8e)
- coordination/roadmaps/delayed-window-terminal-occupation.md (SHA-256 d171724cf5df060165bdd69b5abae79e6cb0f2a3e731381747c8f87f214aaaf7)
- coordination/roadmaps/delayed-window-zero-floor-transport.md (SHA-256 ffd47fccbb578c5c0525924869ccdaca2f14653c52e5fe01a3f007f96823a7ab)
- coordination/roadmaps/delayed-window-signed-sector-obstruction.md (SHA-256 6fa69b86d6545d2514657436808c603e1f35a8ea604cba4fb0fd922a4d3cd366)
- research/astra-iterate-8.md (SHA-256 1cb307d7a7050eac2f454239524f1df80143bc8702c5d138fe4b513950a1a89d)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

