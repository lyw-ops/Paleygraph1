# Paley synthesis checkpoint after round 198

Codex coordinator assessment after a fresh GPT investigation and an independent Fable 5.2 audit. Both replay scripts passed. Finite edge counts and endpoint tests use exact arithmetic. LP values and decimal spectra are floating point. The prime spectral limit uses Kunisky’s preprint statements. Human review remains open.

## Question examined

What did this round change in the search for the ordinary Lovász theta limit of prime Paley localizations, and what should a fresh coordinator test next?

## What we learned

- **cand:theta-plus-upper-primes, confinement to the neighbourhood of a vertex** (new_obstruction) — The raw traces give sqrt(q), centering gives sqrt(q)-1 and the best local adjacency pencil has H_p/sqrt(n) tending to sqrt(2). The new edge-codegree inequality does not lower either scalar endpoint. Withdraw these specific constructions.
- **cand:theta-minus-upper-primes** (unchanged) — R198 tested only the upper side.

## What resists

- **cand:theta-plus-upper-primes, confinement to the neighbourhood of a vertex** — For p=1 mod 4 prime, obtain theta_+ <= (1+o(1))sqrt(n). Even limsup theta_+/sqrt(p)<1 remains open. General two-anchor tests retaining full PSD have no verdict here.
- **cand:theta-minus-upper-primes** — theta_- <= (1+o(1))sqrt(n) on primes; no admitted first step.

## Scope of the obstruction

The endpoint witness need only satisfy the scalar tests. It may have negative Fourier coefficients. Retaining full positive semidefiniteness and using two anchors differently remains open. R195 had already computed the constant dual in its comparison table. A future mission should use that table directly.

## Proposed next step

Retire both specified upper-side scalar constructions. The audit supplied no new reduction satisfying the R197 admission tests. The nearest weaker milestone is limsup theta_+/sqrt(p)<1 along primes; no nonconstant dual mechanism with justified hypotheses was found. Resume dispatch if a new construction distinguishes prime and square controls and yields a smaller unconditional bound or an intermediate condition implied by the target. Do not relaunch scalar tests or presume a restricted dual is optimal.


**Reading path**

- `research/round-198-acceptance.json`
- `research/gpt-neighbourhood-projectors-198.md`
- `research/native-claude-audit-198.md`
- `research/native-claude-weighted-hp-feasibility-195.md` §4.2
