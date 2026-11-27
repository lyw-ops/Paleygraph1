# Proposed research mission: zero-floor-mass-trajectory

Coordinator record: coordination/round-218.json
Record SHA-256: b182a4ab3d462e4d89a572dc245465856bd175ab7afeb3f78d0dec8d2536e819
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
How do the zero-floor masses g_t, the energy ‖z_t⁰‖₂², its negative part and the largest negative entry evolve in t, up to and beyond 4T, on primes p≡1 mod 4 compared with the reverse side of square orders and the Walsh five-cell family? At what rate does 1−g_t² decay on primes, is ∑_{t<4T}(1−g_t²) bounded in n, and does the distribution of the bulk entries of y_t⁰ settle to a law that does not depend on n?

## Why this call is worth making
R218 measured only the terminal state at t=4T. The audit found ‖z_{4T}⁰‖₂² within 1% of 4√2 on primes and of order √T on both failing families, and named the trajectory t ↦ (g_t, ‖z_t⁰‖₂²) as the information missing for deciding which sufficient form of cand:zero-floor-negative-part to attack. The measurement does not depend on the proof call and can run beside it.

## Current proof obligation
cand:delayed-window-negative-tail is open. Its sharpened sufficient form is cand:zero-floor-negative-part: for every fixed η>0, ∑_{i≠0}((−y_{4T}⁰(i))_+−ηd)_+²=o(n^(7/6)) at all primes p≡1 mod 4; the energy bound gives O(n^(4/3)) and the missing factor is √T. The audit proposition that links the two needs a second check. Then the second user-specified estimate (nonzero-frequency Jacobi pairing ≥ g−h/√n−o(1)), and beyond both cand:theta-plus-upper-primes and cand:theta-minus-upper-primes with leading constant one in √n.

## Scope
Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. Zero-floor orbit: z_0=0, weights w_0=1 and w_i=0 for i≠0, φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, y_t=√n·z_t, g_t=‖φ_t‖₁/(2√n). Record for every t up to at least 16T: g_t, ‖z_t⁰‖₂², ‖(z_t⁰)_−‖₂² off the root, ‖z_{t+1}⁰−z_t⁰‖₂², max and min of the bulk entries of y_t⁰, the partial sums ∑_{s<t}(1−g_s²), and at t=4T the left side of the target for η=0.005, 0.02, 0.05, 0.1. Orders: a ladder of primes in both classes 1 and 5 mod 8 from 10³ to at least 10⁷, with neighbouring primes at each size; square orders q=r² on both sides; the Walsh five-cell family of coordination/roadmaps/delayed-window-signed-sector-obstruction.md. The R218 programs research/paley-218-tail-scaling-run.py and research/paley-218-audit-recompute.py may be read, and an independent implementation should be cross-checked against saved R218 rows at t=4T. Report the fitted decay of 1−g_t² in t and its dependence on n, the time at which each comparison family departs from the primes, and quantiles and low moments of the bulk entries of y_t⁰ at several t and n, with a statement of whether they stabilize. Test the value 4√2 for ‖z_t⁰‖₂² and say whether it is a limit in t, in n, or neither. All output is finite floating-point evidence: a fitted rate describes the sample and proves no bound over all primes. The proof of the target is assigned to the other call of this round.

## How the result changes the next decision
- If supported: Bounded partial sums with a stable rate on primes, and a visible departure time for both comparison families, support form (c) of the target and give the proof call a concrete quantity and time scale to bound.
- If refuted: If ∑_{t<4T}(1−g_t²) grows like √T or faster on some family of primes, form (c) is false there in the sample; the report then says whether forms (a) or (b) still hold on those primes.
- If inconclusive: Report the range reached, the fluctuation between neighbouring primes, and the order at which bounded and growing behaviour would separate.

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
- research/paley-218-tail-scaling-run.py (SHA-256 8ce4a720ea9103f057e097d37d6352bedb936833d7b3bad8cca63001872e180c)
- research/paley-218-audit-recompute.py (SHA-256 1b00759dbddca46bfd5573b2d4180d8406c1db9a4d3cc3b7f288becd188c0980)
- research/paley-218-tail-scaling-primes.csv (SHA-256 6e7c0e89bcdb81ac3f1d769b350a52374a098acbe33d0129bda03287126e37c0)
- research/paley-218-tail-scaling-squares.csv (SHA-256 1a6e23fc392513fcbb6cc3d9ce7cce88a2d0049310bfea5967e1c5162dd12d2c)
- research/paley-218-tail-scaling-walsh.csv (SHA-256 ce03d6665a70c1752b78897b82916a25dea339ee72b595a1817b2c466e1bcff1)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

