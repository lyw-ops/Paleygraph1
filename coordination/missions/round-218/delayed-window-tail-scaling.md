# Proposed research mission: delayed-window-tail-scaling

Coordinator record: coordination/round-217.json
Record SHA-256: b2b6679bb718049c436cf43e6bf82ea713bbc41707e219c80e6feb896ecf1be1
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Across eligible primes from about 10³ to the largest feasible order, how do n^(−1/2)∑_i(E_i−U_i−η)_+² at fixed η, the support ratio |S|√p/n, 1+λ_min(K_{S,S}) and ‖W_−‖₂/(d·n^(1/4)) scale, and do they separate primes from square orders and from the Walsh five-cell comparison?

## Why this call is worth making
The saved window check covers two primes in each decade from 10³ to 10⁶ and the square orders 97² and 193². The coordinator notes quote repair means only at the two primes near 10⁶ (about 0.0051 before pinning and 0.0096 to 0.0099 after) and record neither the fixed-threshold tail nor its trend in p. A measured decay or plateau decides whether the tail estimate is plausible on primes before more proof effort is spent, and shows which of the draft quantities carries the decay.

## Current proof obligation
cand:theta-plus-upper-primes and cand:theta-minus-upper-primes, both with leading constant one in √n for n=(p−1)/2 and primes p≡1 mod 4.

## Scope
Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. From z_0=0: φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, A_{σ,t}=(φ_t+σz_t)/2, w_0=1 and w_i=τ/n otherwise. U=(√n/d)∑_{t=a+1}^{b}A_{+,t}, E=(√n/(2d))(KΔz+φ_b−φ_a), Δz=z_b−z_a. Compute at fixed thresholds η∈{0.005,0.02,0.05,0.1} on a geometric ladder of eligible primes in both residue classes mod 8, with several neighbouring primes per decade to show fluctuation, and at square orders on both sides as controls. Use FFT evaluation of K and avoid dense linear programs. The reductions in coordination/roadmaps/delayed-window-negative-spectrum.md, delayed-window-terminal-occupation.md, delayed-window-zero-floor-transport.md and delayed-window-signed-sector-obstruction.md (with their checkers in the same directory and coordination/roadmaps/delayed-pinned-fourier-check.py) are unreviewed coordinator drafts of 2026-11-27. No acceptance record binds them. Verify each step you use, and report any error you find in them. Report floating-point diagnostics as finite evidence with the residual of each identity used. A fitted exponent is a description of the sample and proves no limit. Do not extend to the second estimate.

## How the result changes the next decision
- If supported: A clear decay on primes with the compression gap growing supports the proof search and identifies the quantity an arithmetic estimate must control.
- If refuted: A plateau or growth of the normalized tail on primes at fixed η is finite evidence against the estimate at this window; the proof call is then redirected to an obstruction or to a changed window.
- If inconclusive: Report the range reached, the fluctuation between neighbouring primes and the order at which the two behaviours would separate.

## Shared proof obligations

- `cand:delayed-window-negative-tail` — Primes p≡1 mod 4, n=(p−1)/2, T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a. K is the Paley symbol multiplier on frequencies with K²=I−J. From z_0=0: φ_t(i)=√(z_t(i)²+4w_i), z_{t+1}=(z_t+Kφ_t)/2, A_{σ,t}=(φ_t+σz_t)/2, w_0=1 and w_i=τ/n otherwise. U=(√n/d)∑_{t=a+1}^{b}A_{+,t}, E=(√n/(2d))(KΔz+φ_b−φ_a), Δz=z_b−z_a. For every fixed η>0, ∑_i(E_i−U_i−η)_+²=o(√n) as p→∞ through all eligible primes.

## Read these sources

- research/round-216-acceptance.json (SHA-256 9e339301714b7bb39e6cf73d0c80c90e6d7235b9337d48027b9bbd747b64177c)
- research/round-217-acceptance.json (SHA-256 75d5c444b4bfac93ca8eb6eb265ba78cf8d105ef2b7c4c8cb6d86a3eeed67ed9)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

