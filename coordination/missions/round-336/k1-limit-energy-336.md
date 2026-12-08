# Proposed research mission: k1-limit-energy-336

Coordinator record: coordination/round-335.json
Record SHA-256: 0acd6e5cabea14c4ed922c0bfefe666ebba8d4685370d64cec80fe540502dd4d
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Test K1. For the cold orbit at zero floor put E_N(q) = ||z_N||^2 + sum_{t<N} ||delta_t||^2 = 2 sum_{t<N} (1 - g_t^2). Decide the sentence (K1): sup_N limsup_q E_N(q) < infinity, the limsup over all prime powers q = 1 mod 4 with N fixed. Wanted: a proof (for example a finite-norm fixed point of the limit recursion), a refutation (the limit energy is unbounded in N), or the strongest partial result with the exact missing step.

## Why this call is worth making
R335 left bounded spread (row C5) as the one open hypothesis of the selected chain, with no tool. K1 is necessary for bounded spread along any infinite family of fields and contains no arithmetic, so it is the cheapest statement that can end the route; an unaudited reading of saved R219 orbits (research/claude-fable-k1-deficit-reading-2026-12-08.md) suggests it holds, with cumulative deficit about 3.71 and endpoint energy about 5.65 near 10^7. If it holds, the limit fixed point is the object whose uniform approximation at primes is the open hypothesis.

## Current proof obligation
Bounded spread (C5) with no named tool; for unbounded spread the unreviewed growing-depth draft (U2); Conjecture 26; and the other R332 open items.

## Scope
Field-general by design: every step must hold on ordinary and reversed primes and squares, and the worker says so explicitly. Controls first, binary64, elimination only: at fixed depth the four combinations must agree as q grows; the worker locates where squares depart (time, frequencies, size in l2 and in the bulk sup norm). To prove or cite precisely: (1) the identity for E_N and that bounded spread along any infinite family of fields implies K1 with an explicit constant, so that a failure of K1 forces D_q to infinity along every family; (2) existence of the limits of E_N, ||z_N||^2 and g_N at fixed N from the R197-reviewed package, or the exact extra input needed for even statistics; (3) the decision of K1. No statement about primes alone is attacked; uniformity in q at growing depth is outside the scope. Inputs: the R335 report and audit, research/iteration-parity.md with its R197 review and audit, research/parallel-fixed-width-13.md, the saved R219 step file, and the unaudited selector notes named in the round manifest. Output: research/claude-k1-limit-energy-336.md, plus at most one checker script and its saved output.

## How the result changes the next decision
- If supported: Bounded spread survives its only arithmetic-free test. The limit fixed point, with its norm, becomes the reference object, and R337 chooses the first statement on bounded spread that must fail on squares through the subfield frequencies.
- If refuted: Bounded spread is false on every family of fields, primes included. Row C5 is closed as refuted in its bounded form and the chain needs the root statement at growing depth (row U2), so R337 turns to the review of that draft.
- If inconclusive: The located missing step is recorded. If the finite reading and the controls agree with K1, R337 may proceed on bounded spread with K1 as a stated hypothesis; otherwise the user decides.

## Read these sources

- research/round-334-acceptance.json (SHA-256 02d835c2f6e96dc30ce68cac06e7e19771c6a50c7edfba8d9d6504549794691e)
- research/round-335-acceptance.json (SHA-256 70142d3845eee97343cda52be80ae2871ed5697f5ae37c2bde3771bd0096b6c2)
- research/claude-conjecture-26-reduction-335.md (SHA-256 be905196a43dc136bd5643941b2501b450e3a835fa4120a1f6a07109de6a5134)
- research/claude-independent-audit-conjecture-26-reduction-335.md (SHA-256 9ccd99db6fae4ffa7cba21e267638644d4f1cbad80f9699ab2961bbccbc56808)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

