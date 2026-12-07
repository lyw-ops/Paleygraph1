# Paley synthesis checkpoint after round 315

Scoped agent synthesis after independent audit. First round of the R315 to R320 window authorized by the user for Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411. The GPT worker chose the route. [Acceptance](../../research/round-315-acceptance.json) · [Candidate](../../research/gpt-route-select-315.md) · [Independent audit](../../research/gpt-independent-audit-route-select-315.md) · [Replay receipt](../drafts/round-315-replay-receipt.json)

## Question examined

On genuine ordinary prime orbits, does the credited receiver at the original horizon satisfy a full-price inequality that separates the ordinary prime side from the reversed square side?

## Report in three lines

- **Proved (audited, diagnostic):** for every ordinary prime, every a<t<=b=4T and every receiver subset, ||Pi delta_t||^2 - D_t(R) = ||Pi h||^2 + (||Pi f||^2 - M(f)/4) >= 0, so at t=b the signed return after full price satisfies E_ret >= M(f)/4 + ||Pi h||^2 - O(T^(-1/2)).
- **Retired:** extending the three-frequency charging step to both orientations. The discriminating input is orientation: reversal negates s(u)s(-u)=s(u^2), and on square fields u in F_r^x minus {1,-1} gives three negative reversed signs. Binary64 first crossings on 103^2, 317^2, 1009^2 at steps 18, 27, 39; no crossing on the other nine runs.
- **Next single question (R316, signed-return-316):** for each fixed eta>0, on ordinary primes with R the full off-mark set, t=b and M(f)>=||f||^2/2, is E_ret <= ||f||^2/16 + o(sqrt(T))? With the R315 lower bound this would force ||f||^2 = o(sqrt(T)) on the high common-mass branch.

## What resists

- **cand:one-sided-cold-energy.** No upper bound for the signed return on prime fields; receivers with small common Fourier mass have no control from this route. The R314 signed combination of bulk boundary, leading mark and exact mean, N_b=o(sqrt(T)), the original credited first tail, R287 (7), genuine-square critical controls, ordered Jacobi and ordinary prime theta remain open.

## Dispatch status

R315 is closed. R316 is the next round of the authorized window. [Coordinator record](../round-315.json) · [Shared-obligation closeout](../shared-obligations/round-315-after.json)
