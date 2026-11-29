# Proposed research mission: energy-scaled-soft-test

Coordinator record: coordination/round-244.json
Record SHA-256: 9050027235b94d09fd57202525ad8e8227ffc14ec733ffb5327a028f6f801571
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can R244 soft absorption lose only O(rE|Σ−E|+(Σ−E)^2/E), plus harmonic errors, and thereby reduce the first-tail sufficient test to its energy-scaled overlap?

## Why this call is worth making
The R244 proof used a uniform Lipschitz error for the signed coefficients and used the worst-case square-root change. The width derivatives are O(rE+√τ) and proportional scaling has a sharper square-root change on the relevant E>0 subsequences.

## Current proof obligation
Sharpen the overlap error at critical energies and bound the actual weighted product on the chosen positive-floor schedule, while retaining the separate proxy upper bound.

## Scope
Genuine soft masks at τ=T^−8 or another explicit polynomial floor bounded by T^−8, t in I, eligible primes, all E on a failing subsequence with endpoint E_*≳√T. Keep H^τ upper bound as a separate unproved input. Reconstruct soft rooted height lower bounds and transfer E to the zero-floor endpoint without estimating individual sign stability.

## How the result changes the next decision
- If supported: State the precise relative mixed-root norm and arithmetic proxy upper bound that together imply the original first tail.
- If refuted: Identify which square-root, height, comparability or coercive step prevents the softer critical scale.
- If inconclusive: Write the sharpest common coercive inequality and retain the unproved transfer step.

## Shared proof obligations

- `cand:stationary-mixed-root-relative-overlap` — On an eligible-prime subsequence with E_*=E(t_*,τ)≳√T at one explicit polynomial stationary floor τ=T^(−B), B≥8, test whether the actual Θ(t)=⟨C_+(t)C_-(t)f_+(t), f_-(t)⟩ satisfies ||Θ||_L²(I)=o(r_*² E_*²). One call tests sufficiency at this scale, and the other tests the estimate.

## Read these sources

- research/round-243-acceptance.json (SHA-256 5e63af1bcbe66394f7f3d1eea6a68e1e140683061a74978ba24b55d8d018b1a6)
- research/round-244-acceptance.json (SHA-256 89d9ee1b219e3337e438a5fea9e3b94428804f3160ddd19c864340562891ead4)
- research/gpt-soft-ridge-coercivity-244.md (SHA-256 f60c1eaab203e2d1f96d85802209cd5383e514cf111c0c45aefb369e21847011)
- research/gpt-soft-damping-all-amplitudes-242.md (SHA-256 5e1f671f829d9d2d792b015945170187aa5fdff729fa54ddeae4722d60b8a813)
- research/gpt-native-soft-residual-244.md (SHA-256 8b8d4c39794df8660648669a5262434b81326422bde5e5e0d7386188df1df497)
- research/gpt-positive-floor-root-drift-233.md (SHA-256 c0aac94298f8c4e963b0c12f414853eea21b6d911b9415216d837a40ad237b39)
- research/gpt-paired-ridge-signed-term-236.md (SHA-256 6f74333426ac03a0e81450a359d276ddf75caeb508cb536f007d3f6698ade6c4)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

