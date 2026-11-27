# Proposed research mission: delayed-window-tail-prime-input

Coordinator record: coordination/round-217.json
Record SHA-256: b2b6679bb718049c436cf43e6bf82ea713bbc41707e219c80e6feb896ecf1be1
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Which estimate specific to the prime Paley multiplier proves cand:delayed-window-negative-tail, or which actual prime mechanism obstructs it? The draft sufficient condition is the compression gap log(2+T)·(1+λ_min(K_{S,S}))→∞ on S=supp W_−, the above-cutoff negative part of the zero-floor terminal state.

## Why this call is worth making
The drafts reduce the tail to one signed convolution against a sparse terminal source and exhibit a Walsh-based coherent reflection with K²=I−J, K𝟏=0 and the same entry bound whose actual damped orbit violates the tail. A proof therefore needs an input that the comparison family lacks. Energy and contraction alone give O(n/T).

## Current proof obligation
cand:theta-plus-upper-primes and cand:theta-minus-upper-primes, both with leading constant one in √n for n=(p−1)/2 and primes p≡1 mod 4.

## Scope
Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. From z_0=0: φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, A_{σ,t}=(φ_t+σz_t)/2, w_0=1 and w_i=τ/n otherwise. U=(√n/d)∑_{t=a+1}^{b}A_{+,t}, E=(√n/(2d))(KΔz+φ_b−φ_a), Δz=z_b−z_a. Target: for every fixed η>0, ∑_i(E_i−U_i−η)_+²=o(√n) through all eligible primes, with the original window, floor, zero start and marked weight. The reductions in coordination/roadmaps/delayed-window-negative-spectrum.md, delayed-window-terminal-occupation.md, delayed-window-zero-floor-transport.md and delayed-window-signed-sector-obstruction.md (with their checkers in the same directory and coordination/roadmaps/delayed-pinned-fourier-check.py) are unreviewed coordinator drafts of 2026-11-27. No acceptance record binds them. Verify each step you use, and report any error you find in them. Keep the actual positive occupation where a step needs it. A result on a density-one or congruence subclass of primes, at a different window, or at fixed depth must be labelled as such. Square orders q=r² are field-class controls: on the opposite side the repair mean stays above √2−1 there, so state which step of any proof fails at square order. The second estimate (nonzero-frequency Jacobi pairing) is outside this call.

## How the result changes the next decision
- If supported: The first user-specified estimate holds after independent audit. The next call is the nonzero-frequency Jacobi pairing lower bound g−h/√n−o(1).
- If refuted: A proved cofinal prime family with tail ≫√n ends the delayed-window repair at this window and floor. The synthesis then compares another window or returns the direct Fourier route to hold.
- If inconclusive: State the least open arithmetic estimate with its exact scale, say whether it separates primes from the Walsh comparison and from square orders, and name one test that would decide it.

## Shared proof obligations

- `cand:delayed-window-negative-tail` — Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. From z_0=0: φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, A_{σ,t}=(φ_t+σz_t)/2, w_0=1 and w_i=τ/n otherwise. U=(√n/d)∑_{t=a+1}^{b}A_{+,t}, E=(√n/(2d))(KΔz+φ_b−φ_a), Δz=z_b−z_a. For every fixed η>0, ∑_i(E_i−U_i−η)_+²=o(√n) as p→∞ through all eligible primes.

## Read these sources

- research/round-216-acceptance.json (SHA-256 9e339301714b7bb39e6cf73d0c80c90e6d7235b9337d48027b9bbd747b64177c)
- research/round-217-acceptance.json (SHA-256 75d5c444b4bfac93ca8eb6eb265ba78cf8d105ef2b7c4c8cb6d86a3eeed67ed9)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

