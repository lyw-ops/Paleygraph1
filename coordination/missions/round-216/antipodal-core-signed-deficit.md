# Proposed research mission: antipodal-core-signed-deficit

Coordinator record: coordination/round-215.json
Record SHA-256: 7da4face433ec080caec335d0a89e501f57679a936261e5594bfbfa9c1905bc7
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can the paired trace row test give a uniform signed Gram gap on actual antipodal prime local cliques D=X∪(−X), or can an exact obstruction distinguish it from the true sector minima? This tests cand:antipodal-core-signed-gap.

## Why this call is worth making
R215 reduces bounded-order near-null mass to real orbit sectors under a union-size margin. The involution gives two explicit blocks H^±=A±F, and A/p is uniformly well conditioned throughout the residual size window. This is an unbounded family of pairs at p≡1 mod 8 outside R209 and R210.

## Current proof obligation
General signed near-nullity on actual prime cliques remains open. The tractable next obligation cand:antipodal-core-signed-gap is a uniform positive minimum in the two sectors of an actual antipodal core. The larger-union second-eigenvalue gap, long chains and diffuse multiplicities remain separate.

## Scope
Let p≡1 mod 8 be prime and D=X⊔(−X)⊂Q an actual local clique, h=|X|, k=2h, k(k+1)≤(p−1)/2. H^±=G_{X,X}±G_{X,−X} in paired order, with all nonsquare rows and real vectors. Focus on h≥(1/4−ξ)√p for fixed small ξ>0, as the smaller window already has an entrywise gap. Test whether max_{i,σ=±1} Σ_{j≠i}|τ(x_j/x_i)+σ τ(−x_j/x_i)|≤(1−γ)p uniformly for a fixed γ>0. If sharp or circular, use a concrete mechanism for ||A^(−1/2) F A^(−1/2)||≤1−ρ or a precise obstruction before extending the search. D squared is automatically a clique; no closure assumption on the original partly invariant K. Check actual prime and both square-root residue class controls with window and full subfield distinguished. Keep exact finite checks, asymptotic statements, and arbitrary sector signs distinct.

## How the result changes the next decision
- If supported: A uniform row saving, or a direct uniform gap in both sectors, excludes all exact antipodal prime cores and closes the partly invariant a=−1 class under the R215 union margin. A proved new restriction on just one sector is a distinct partial advance.
- If refuted: Cofinal failure of the row test retires that sufficient test only. A cofinal eligible prime core with a sector minimum o(p) disproves the original repeated-quotient gap at η=1 and yields a clique-supported witness via R208.
- If inconclusive: Report a new exact structural estimate or the specific missing cancellation on actual paired ratios. Do not recycle independent Hasse bounds, isolate row-test failure versus signed near-nullity, and leave other orders and larger unions open.

## Read these sources

- research/round-214-acceptance.json (SHA-256 4eb92e3f34d1f623dea0a3abd28b115bdc097f02efd992241b2087b9365fc3d8)
- research/round-215-acceptance.json (SHA-256 0904a003bcc865c2e8d200f819d609dfeeafdbcba1acf8ecacca8faed100c7ed)
- research/gpt-large-quotient-overlap-signed-deficit-215.md (SHA-256 a2644323ee15059b003b97abe3bbfb0ad79f9f1d548455e91cffd5e20d706a45)
- research/gpt-isolated-audit-215.md (SHA-256 fd819d7db0338c28c37b3afa96d23c94f1802be5f0aadaf754b1b48b7d31ab5c)
- research/paley-215-audit-inertia.py (SHA-256 09139e72986992a067e988b6d825d5fa9cb72fd28658451ce46f7a0782dcaeeb)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/gpt-odd-subgroup-indicator-deficit-209.md (SHA-256 49ce0d76f3452c04dea09f1a4184c6ca846413b7e0232968d795defc45db54c0)
- research/round-210-acceptance.json (SHA-256 6a8da5db83887ac37db3e4fc9ee7a5d02b6fcc8be86e07989372aff22d0d6163)
- research/gpt-weighted-clique-trace-second-moment-211.md (SHA-256 507e74e01b1f87a189b21114e3828f3e315820edc75b5f4ade34dc1626b10989)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

