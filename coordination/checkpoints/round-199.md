# Paley synthesis checkpoint after round 199

Codex coordinator assessment after one GPT research call and a fresh Claude Fable audit. Evidence includes an ordinary argument using Katz, exact subfield controls and floating LP diagnostics. Scope and replay details are in the acceptance record.

## Question examined

Can a bounded number of multiplicative characters improve the best leading upper bound for the ordinary theta of the prime Paley 1-localization? The open target is θ₊(p)/√n → 1 for primes p ≡ 1 modulo 4 and n = (p−1)/2.

## What we learned

- **upper-half · agent-reviewed argument using Katz 9.5** — For each fixed m at least one, the largest minus mass is (1/2+o_m(1))sqrt(q) for real even extensions with at most m multiplicative characters, along eligible prime powers q tending to infinity. Any fixed fractional gain over sqrt(p) requires the minimum extension support to diverge. Both square controls attain the constant exactly.
- **lower-half · unchanged** — The fixed-support result caps a restricted maximum for minus rows. A bound on the unrestricted maximum is still required.

The proof uses existing joint distribution results at a sign pattern selected by the coefficients. This lets one nonexceptional Fourier constraint bound all the coefficients, including when the support varies with the field. The auditor traced the ingredients to R3/23/80/81/93. The minimum support over extensions is the added conclusion. The auditor also supplied a complex symmetrization (C2) and proposed an effective logarithmic lower bound (C1). C1 awaits separate mathematical review. The LP values and the sampled corner defects are numerical diagnostics.

## What resists

- **cand:theta-plus-upper-primes** (R198 constant and R199 restricted duals, proposed R200 equality test) — For p = 1 mod 4 prime and n=(p-1)/2, establish theta_+(p) <= (1+o(1))sqrt(n). Even a fixed fractional gain over sqrt(p) remains open. An eventual strict inequality theta_+(p)<H_p for the optimized Hoffman value would be a weaker consequence. It could hold with a vanishing gap.
- **cand:theta-minus-upper-primes** (lower half via the vertex-transitive product identity, no call this batch) — Prove theta_-(p) <= (1+o(1))sqrt(n) along primes p = 1 mod 4. The equivalent lower bound on theta_+ must cover all sufficiently large such primes. The square controls for this half must satisfy it.

## Proposed next step

Test exact equality for the unrestricted localized theta and the best constant Hoffman upper bound. This issue permits opposite outcomes on primes and squares and follows from (U) on sufficiently large primes. R198 already supplies H_p/sqrt(p) tending to one. The audit-only rate for restricted supports is peripheral to this decision.

**First proposed mission** `hoffman-strictness`

For all sufficiently large primes p = 1 mod 4, is theta_+(p) strictly less than the optimized constant certificate H_p=nL/(n/2+L), L=-lambda_min(B), B the adjacency of D_- on Q? Derive and use the exact complementary slackness criterion for equality. Seek an unconditional all-prime proof, an infinite equality family, or a substantive unconditional result on a specified class of primes.
R198 fixes the denominator and leading Hoffman asymptotic, R199 eliminates all fixed sparse masked duals as a source of a leading improvement. Here even a vanishing strict improvement counts, and squares attain H_q exactly. The initial literature screen covered Magsino–Mixon–Parshall (arXiv:1907.05971), Kunisky (arXiv:2303.16475), the Jig Problem 7 public submissions, and the repository. It found spectral bounds and finite diagnostics. Verify exact prior results before claiming new mathematics. Yves Benoist (https://www.imo.universite-paris-saclay.fr/~yves.benoist/prepubli/24fourierv3.pdf, Prop. 3.1), treats a particular conjugate Jacobi-sum ratio; check its hypotheses before using it to control multiplicities.
Use ordinary Lovász theta with all Fourier constraints. Distinguish the optimized finite-order H_p from sqrt(p)-1 and sqrt(p). Allow arbitrary multiplicity of extremal modes, both inversion classes and composite order of Q. Judge exact equality with algebraic arithmetic or outward bounds. Small primes, squares of odd prime powers from both residue classes and an odd extension such as 125 are controls. Check R195 §4.2 and R198 before any numerical sweep. Do not presume generic simple spectrum, pass a prime-group uncertainty theorem to composite Q, or turn a qualitative gap into an asymptotic constant. If the exact criterion is already known, a restatement does not count as progress. Stop if the only new task is a stronger unmotivated estimate.

- If supported — Record proven coverage and any explicit gap, including its scale. Distinguish eventual strictness, a subfamily, and a uniform fractional improvement. A finite test alone gives no asymptotic verdict.
- If refuted — An infinite equality family would refute eventual strictness and, using H_p/sqrt(p) tending to one on that family, refute (U) and the original limit. Verify the sequence, all constraints and the explicit equality independently. Sporadic finite equalities are compatible with eventual strictness.
- If inconclusive — Identify the exact surviving feasibility question and any proven prime subfamilies. If it merely restates theta or needs generic simplicity without evidence, retire this test and switch to the lower side or a distinct prime-sensitive mechanism.


| Route set aside | Evidence and remaining obstacle |
|---|---|
| More fixed character supports | R199 handles arbitrary signed coefficients and field-dependent frequencies for every fixed budget. |
| Sharpen only the sparse support lower bound | The auditor's C1 estimates the complexity required of an improving row. Construction or existence of such a row on primes is still open. |
| Re-optimize the local constant or scalar projector | R195 and R198 already give the benchmark, its asymptotic coefficient and its square-order equality. |
| Treat an isolated strict value as a fixed fractional gain | An eventual strict inequality can hold even if θ₊/Hₚ tends to one. Exact small-prime exceptions must be recorded separately. |

**Reading path**

- `research/round-199-acceptance.json`
- `research/gpt-neighbourhood-projectors-198.md`
- `research/native-claude-audit-198.md`
- `research/square-order-control.md`
- `research/gpt-sparse-character-dual-199.md` and `research/native-claude-audit-199.md` (worker theorem, audit verdict and C1–C5).
