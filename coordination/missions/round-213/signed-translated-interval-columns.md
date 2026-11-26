# Proposed research mission: signed-translated-interval-columns

Coordinator record: coordination/round-212.json
Record SHA-256: 84aef86a1688c29de38ad9e4824a27049db699dc5c2f74b2440e398fc8771904
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can the signed rectangular deletion estimate of R212 extend uniformly from bounded multiplicative short-power images anchored at zero to arbitrary affine intervals of the same length? Specifically, for fixed C,c>0, K an actual prime local clique with k≥c√p, and U⊂K∩d{a+t: 1≤t≤C√p}, d∈F_p^×, a∈F_p arbitrary, is the zero-diagonal signed block T_{K,U}, T_xy=τ_p(y/x), uniformly o(p)?

## Why this call is worth making
R212 directly bounds signed columns and the mass of near-null vectors on each admitted cover. Passing from intervals starting at zero to arbitrary translates would enlarge the class without seeking a stricter unsigned moment. The published Type II statement retains the support n∼N, so audit the shift-and-average collision bound before applying it to translated supports. This is a method-feasibility check; the result is not required by the original theta target.

## Current proof obligation
On actual square-root-size, high-energy prime local cliques outside the covered classes, rule out real unit near-null vectors for the nonsquare-row transform ||M_{:,K}v||²=o(p), equivalently cofinal signed top at p/8 within that clique class.

## Scope
Use p prime with p≡1 mod 4, local cliques in the nonzero squares, k(k+1)≤(p−1)/2, and the signed Legendre cubic trace, with diagonal zero and exact centered block. First study affine intervals (exponent one) and a single shift; arbitrary shifts and multipliers vary with p. Check fixed FKMS arXiv:2511.09459v4, Theorem 1.3(2) and the proof of Proposition 7.1 against the actual parameter ranges and interval-dependent collision count; an interval-length substitution needs a proof. Bounded unions follow from the triangle inequality if constants are uniform. Demonstrate the geometric distinction from the R212 cover, check prime interval wrap and removal of zero, and verify a finite actual prime translated-interval block. Keep the R212 square and 125 controls for normalization and scope, with no use of the prime theorem in extensions. If a general shifted-support claim breaks, isolate an actual collision obstruction and distinguish loss of that argument from a counterexample to the signed estimate.

## How the result changes the next decision
- If supported: Every admitted affine interval has negligible mass for a signed near-null vector, and a bounded affine cover leaving fewer than (1/2−κ)√p vertices gives a gap for fixed κ>0. This is an enlarged sufficient signed class. It leaves arbitrary high-energy cliques and general PSD open.
- If refuted: A cofinal actual prime violation refutes this deletion claim; evaluate whether it is a true signed top witness. Failure of the collision reduction alone scopes the method and can distinguish whether another estimator is needed.
- If inconclusive: Record the exact translated collision or complete-sum estimate and scale at which the known argument fails. Do not repeat unsigned binning or infer localization from high multiplicative energy.

## Read these sources

- research/round-211-acceptance.json (SHA-256 4981d4a9236e0fbb9c172bf98a0ce40f67e169f8d7c6fc142c71f383bca45049)
- research/round-212-acceptance.json (SHA-256 ea2388188c696446c583a53211a1de8d7308bc07641817be1761b0cfd9ae1849)
- research/gpt-clique-trace-tail-counts-212.md (SHA-256 428039bef65b3430991e0a131365f937b098cb61deb9a7318a85ba5a129b588c)
- research/gpt-isolated-audit-212.md (SHA-256 25a21d1fbe297a1d04c792ca8e3cd1d3e34ef84a3153b1a5d017391246e05492)
- research/gpt-weighted-clique-trace-second-moment-211.md (SHA-256 507e74e01b1f87a189b21114e3828f3e315820edc75b5f4ade34dc1626b10989)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

