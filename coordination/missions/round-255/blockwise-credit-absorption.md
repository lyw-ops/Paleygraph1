# Proposed research mission: blockwise-credit-absorption

Coordinator record: coordination/round-254.json
Record SHA-256: 6c3511482e54b8ebc1a739e45887770b8d3b428474b3f15e1a9b1eaced89e848
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Independently check the low-ratio credit absorption and the observation-weighted Abel boundaries of coordination/drafts/round-255-blockwise-credit-absorption.md. Can the actual Legendre-sector exterior together with the retained high-ratio inside and the unspent D2 credit be bounded from below by −o(T^(1/4)) after the signed start debit, using the actual positive-floor forward and backward rows? Test the joint signed lower envelope, rather than either isolated exterior.

## Why this call is worth making
R254 rules out reasoning from an isolated sign exterior in a genuine comparison orbit. The new cutoff removes a part of the actual inside by a bound on charged occupation plus signed adjoint, with a common total dissipation budget, rather than bounding the inside in absolute value. The residue-class boundary selection permits shorter blocks of length ceil(T^(1/3)) with a subcritical aggregate error for arbitrary signs, allowing a genuine sector comparison before taking any positive part.

## Current proof obligation
cand:delayed-window-negative-tail remains open for every fixed η>0 as p≡1 (mod 4) runs over primes. With n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a and positive floor 1/T, R220 D2 requires Σ_{i≠0}(x_i−C_i−ηd)_+²=o(n^(7/6)), where x_i=(-y_b^0(i))_+, y_t^0=√n z_t^0 is the true zero-floor trajectory, and C_i=|y_a^0(i)|+Σ_{a<t<b}√n A_{+,t}^{1/T}(i) is the original credit. This is equivalent to the o(√n) tail in the original scaled spectrum.

## Scope
Use every eligible prime p≡1 mod 4, n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a, I={a+1,…,b−1}, root weight one and bulk weight 1/(nT) in unscaled counting units, and zero-floor endpoints for D2. Keep the actual normalized hinge receiver for every fixed η>0. Verify the split of the threshold by |I| versus d and keep the full C_v with only the explicitly spent allocation. Use the actual two Legendre sectors from R254, the 1_S k correction, the high-ratio terms, and the signed prefix. Try an arithmetic estimate on the retained signed block source that exploits the true sector and its correlation with the charge; do not replace the source by unconstrained values or take positive parts of the exterior. Explicitly delimit the coherent Walsh control. Do not advance the ordered later Jacobi phase.

## How the result changes the next decision
- If supported: Record the signed estimate and its uniformity. Only a subcritical bound covering the full residual at every fixed threshold settles the first tail. An interior-only improvement identifies a strictly smaller uncancelled contribution.
- If refuted: Identify whether the charge allocation, block switching, or a proposed prime cancellation fails. A cofinal relaxation or genuine control model limits only the assumptions it preserves. A failed sufficient lower envelope does not refute the original hinge.
- If inconclusive: Freeze the verified quantitative cut, any prime contribution removed and the exact remaining signed pairs. Report if the single-sign and blockwise scopes coincide, and retain the stationary backup.

## Read these sources

- research/round-253-acceptance.json (SHA-256 7868520ad6a5c0ce5cf48f1a4032cef2cd1faf5504534772bed56b7d7ae0f472)
- research/round-254-acceptance.json (SHA-256 73da93452c5090f37178931f378613f7729c41749c95fe05541ef649b629bb5c)
- research/gpt-positive-floor-adjoint-credit-254.md (SHA-256 652e41afb0692ffcaa2ff8d236f55395e985e68b7593fac1e70707d5a3e49e3c)
- research/gpt-independent-audit-254.md (SHA-256 a40f1eabe72c9efb471b667cd88c4f447ca935074c91a00c908d022eec322c83)
- research/gpt-isolated-audit-220.md (SHA-256 467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58)
- research/gpt-delayed-window-tail-prime-input-218.md (SHA-256 8fd3dc4f07133500faa46fe5d5d647ee0ebef6131ab8cd169f98a597b94d833f)
- research/gpt-credited-terminal-adjoint-253.md (SHA-256 4556f43397ef0fac4a03132d5eb9123d17935264b826316798fdb10838a8cc5e)
- coordination/roadmaps/delayed-window-signed-sector-obstruction.md (SHA-256 6fa69b86d6545d2514657436808c603e1f35a8ea604cba4fb0fd922a4d3cd366)
- research/paley-254-positive-floor-adjoint-credit-check.py (SHA-256 33e88fe7106d22bc356f17eb39426a55eabce4275600d160a43924fff25c3da9)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

