# Proposed research mission: odd-subgroup-indicator-deficit

Coordinator record: coordination/round-208.json
Record SHA-256: b1089b536ad5fa8a3704f63bb0aeb82639fd92a1785b5778219699f8ca9a0469
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On primes p=5 mod 8, can an odd-order multiplicative subgroup L⊂Q that is a local clique have its normalized indicator score tend to 1/8 along a cofinal sequence, or is its limsup uniformly below 1/8?

## Why this call is worth making
R208 reduced every remaining odd-order coset witness to the trivial character at p=5 mod 8, and its size must be asymptotic to √p/2. This subgroup models the exact square obstruction. Excluding the indicator eliminates this entire prime witness family without assuming an energy bound on every large clique.

## Current proof obligation
General large high-energy prime cliques remain. Within odd-order clique cosets only indicators at p=5 mod 8 remain as possible near-extremizers. Test their signed elliptic mean; bounded energy for all large cliques would be a separate sufficient condition.

## Scope
Use the R208 centered objective, h*, and its spatial leakage identity. Work with odd k=|L|, L−L contained in squares or 0, p=5 mod 8. Verify from the R208 referee the reduction to k~√p/2 and the mean cubic Legendre trace on L minus the identity; retain the sign of that mean. Seek a fixed loss via the actual arithmetic of L, L∪(−L) with only antipodal non-square differences, or the fact that squaring permutes L. Test exact moment or cyclotomic constraints and their joint compatibility, without simply assuming an unresolved square-root-scale character sum estimate. Distinguish all eligible primes from a density-one divisor exclusion or a fixed subgroup order. Derive what a genuine cofinal prime obstruction would imply for the full completion. Use both square-root controls and 125 as comparisons (state when a control does not meet the prime or odd-order hypotheses), reproduce p=37 and check actual larger prime subgroups where informative. Keep finite and asymptotic scopes separate. If a method merely reproduces the size coefficient 1/2 or restates leakage or the elliptic mean, stop and identify precisely what is missing.

## How the result changes the next decision
- If supported: Exhibit actual eligible primes, odd-order clique subgroups and the indicator score approaching 1/8. The full free dual then also reaches 1/8 along that sequence by the R201 upper bound.
- If refuted: A fixed indicator gap rules out all odd-order subgroup clique cosets with arbitrary signed or complex weights on all eligible primes by R208. General high-energy clique supports and more general PSD matrices remain open.
- If inconclusive: Record a new structural or arithmetic restriction on near-saturation and clearly identify any remaining incomplete character-sum or prime-distribution estimate. If there is no added restriction, change line; do not repeatedly assign the same mean.

## Read these sources

- research/round-207-acceptance.json (SHA-256 cbe38511929ed938b0982d9d66b2d1e7fd5dd7dc322b42f51dfefb7e6d07a8ab)
- research/round-208-acceptance.json (SHA-256 9304d49cc72fb51068d1462ad8def04e5ecfd7c526af458a707e69eb91c20ce3)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/gpt-isolated-audit-208.md (SHA-256 11baa933cb1798fc0af64883b7363c05ef4d956c40f5d9ef121573421ab979bc)
- research/gpt-codegree-completion-test-201.md (SHA-256 e1b04ebe4ed4ee309b2c7b4e48bc74d0e13fdb5632458c334e373ebfe8a3117d)
- research/native-claude-weighted-hp-feasibility-195.md (SHA-256 f838a5e41bd07fd77d3d4a0f12462afebcce08037f6abcba9017adfe50ed1bd7)
- research/gpt-free-nonedge-support-202.md (SHA-256 8914c03b56d5029742fd060124af3269088a6682015e7396adf5aa26ec6d923b)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

