# Proposed research mission: prime-quadratic-image-clique-intersection

Coordinator record: coordination/round-213.json
Record SHA-256: d7334c3b04ee9404b47ad4dedeae9f83f6ebcf05e2064d9c9b8726329b8403f4
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Fix C>0, N=⌊C√p⌋. For primes p≡1 mod 4, can an actual local clique K contain a fixed positive fraction of √p vertices from any d{t²:1≤t≤N}? Equivalently test uniform subcritical clique occupancy on the short quadratic image. A sufficient analytic test is λ_max(A_N)=o(√p) for the real symmetric matrix A_ts=χ(t−s)χ(t+s), t,s∈[1,N], with zero diagonal.

## Why this call is worth making
R213 eliminates affine short intervals as a source of positive mass, while R212 permits bounded nonlinear images. The first nonlinear exponent isolates the next actual obstruction without asking for a result on all local cliques or introducing a new necessary condition on ordinary theta.

## Current proof obligation
For the signed general prime clique problem rule out cofinal near-null nonsquare transforms on actual residual high-energy cliques. For the bounded-cover method test if a first nonlinear short image can meet an actual clique in ≫sqrt(p) vertices. The latter is a method-feasibility question.

## Scope
Use p prime, p≡1 mod 4, nonzero-square local clique, fixed C and arbitrary d; for large p, 2N<p, the quadratic map is injective on the range, and if the intersection is nonempty d must be square. Distinct captured vertices then have χ(t−s)χ(t+s)=1. Preserve weighted signs and the true two-variable range. R213 Fourier/linear-phase mixed Burgess only bounds the difference kernel, and FKMS requires a non-solvable sheaf. Seek either a valid fixed saving or a direct occupancy estimate independent of the operator bound. Compare an actual square-root subfield (t chosen from pairwise non-antipodal nonzero elements, in both odd-root classes) and finite actual primes; retain 125 only as a finite arithmetic comparator if used. A cofinal obstruction to the sufficient spectral estimate alone does not exhibit large occupied cliques. If unable to obtain a quantitative saving, identify the precise weighted sum and scale missing.

## How the result changes the next decision
- If supported: A bound o(√p) for actual occupancy rules out bounded quadratic-image pieces as a source of fixed positive vertex fraction or near-top eigenvector mass. It tightens the diagnosis of the coverage route without changing the general signed or ordinary theta problems.
- If refuted: A verified cofinal prime family of actual large occupied cliques shows that the nonlinear cover may capture a nontrivial part of the support, and R212 then applies to test actual signed deletion. A mere large eigenvalue without actual clique structure changes only the candidate proof route.
- If inconclusive: Record a sharp analytic bottleneck or exact finite comparison distinguishing the two-factor kernel from its linear proxy. Avoid repeating the affine analysis or treating a loss as a counterexample.

## Read these sources

- research/round-212-acceptance.json (SHA-256 ea2388188c696446c583a53211a1de8d7308bc07641817be1761b0cfd9ae1849)
- research/round-213-acceptance.json (SHA-256 8318bd3f7ef271bb844e67a85240d5a08ee71f951b4df63baf91e39140db8b20)
- research/gpt-signed-translated-interval-columns-213.md (SHA-256 2151528b8d371e15234f1a4b46ea53cc46b3ecb19fe0b4c28d5cc3a4f5f845cf)
- research/gpt-isolated-audit-213.md (SHA-256 aa79b2a0f108e2c2c10eb54826d7b275a0ca1a780776c787294e92e5072d70a5)
- research/gpt-clique-trace-tail-counts-212.md (SHA-256 428039bef65b3430991e0a131365f937b098cb61deb9a7318a85ba5a129b588c)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

