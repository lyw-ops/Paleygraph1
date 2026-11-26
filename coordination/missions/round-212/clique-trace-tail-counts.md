# Proposed research mission: clique-trace-tail-counts

Coordinator record: coordination/round-211.json
Record SHA-256: ef81ed6eb746ed9f8b1f7ef070217c8166be72c1571228c754c09a9d35530c8f
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For residual large, high-energy local prime cliques not already controlled by the R211 short-power cover (or R209–210), can the sum of the three ordered-pair counts N_j(K)=#{(x,y) in K²:x≠y, tau_p(y/x)²>j p}, j=1,2,3, be kept uniformly below (1−delta) k(k−1) for some fixed delta>0?

## Why this call is worth making
The count bound is a concrete sufficient test for the weighted Frobenius gap, with observable stepwise losses. R211 distinguishes square-field obstruction, artificial Frobenius failure, and signed saturation. R211 Type II handles one structured input, not general clique-weighted tails. Do not treat this stronger discretization as necessary.

## Current proof obligation
General large high-energy prime clique supports with insufficient short-power coverage remain; no theorem presently allows deduction of enough coverage from high energy.

## Scope
Use p prime with p≡1 mod 4, K a local clique, k≥(1/2−epsilon)√p and fixed normalized unweighted energy cutoff excluded by R208; preserve the exact HP upper size constraint k(k+1)≤(p−1)/2. Use ordered counts with full quotient multiplicity, strict thresholds, and tau as the signed Legendre cubic sum; no diagonal terms. Verify W/p≤k(k−1)+ΣN_j and its conversion into a uniform moment gap. Seek an estimate using actual clique constraints or precise admitted subfamilies, not unrestricted Sato–Tate or substitution of low-order Fourier moments. Include finite actual prime cliques, both square-root classes in the shrunk numerical size window and 125, and distinguish behavior at exact thresholds. If counts are large, compute exact within-bin sums and signed block top for actual meaningful comparisons. Numerical data cannot decide the cofinal prime claim.

## How the result changes the next decision
- If supported: The sufficient loss excludes the residual clique-supported witnesses when combined with R208–211, but does not control arbitrary feasible PSD rows or establish ordinary theta.
- If refuted: An actual cofinal counterexample to the coarse count does not refute the weighted estimate. Distinguish within-bin slack, a real weighted obstruction, and the even stronger signed witness question before switching routes.
- If inconclusive: Identify a precise missing joint estimate at the actual scale or a genuinely enlarged verified class. Do not repeat the same moment after failure of a strict tail estimate; if binning itself is weak, switch to a signed spectral test.

## Read these sources

- research/round-210-acceptance.json (SHA-256 6a8da5db83887ac37db3e4fc9ee7a5d02b6fcc8be86e07989372aff22d0d6163)
- research/round-211-acceptance.json (SHA-256 4981d4a9236e0fbb9c172bf98a0ce40f67e169f8d7c6fc142c71f383bca45049)
- research/gpt-weighted-clique-trace-second-moment-211.md (SHA-256 507e74e01b1f87a189b21114e3828f3e315820edc75b5f4ade34dc1626b10989)
- research/gpt-isolated-audit-211.md (SHA-256 3aa1b241c8029c888029b2a8822d8dc995d28806de774178c09ece98d9b8ccd2)
- research/paley-211-audit-exact.py (SHA-256 26eaca8077685dafcaa1f604c7e852ac06b795634a0daa47962a00b1ab9da600)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/gpt-isolated-audit-208.md (SHA-256 11baa933cb1798fc0af64883b7363c05ef4d956c40f5d9ef121573421ab979bc)
- research/gpt-codegree-completion-test-201.md (SHA-256 e1b04ebe4ed4ee309b2c7b4e48bc74d0e13fdb5632458c334e373ebfe8a3117d)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

