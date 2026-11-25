# Paley synthesis checkpoint after round 201

Agent assessment after two independent GPT contexts and local replay of both locked checkers. Expert review and formal verification remain outstanding.

## Question examined

Can the centered edge-codegree completion with two global nonedge coefficients give a fixed improvement over the prime Hoffman scale? The original target is ordinary θ₊(p)/√n → 1, where p is a prime congruent to 1 modulo 4 and n=(p−1)/2.

## What we learned

- **completion-support · ordinary proof.** The normalized two-parameter optimum tends to 1/8 for every growing sequence of eligible odd prime powers. The fixed t=0 and t=1 limits are 3/16 and 1/8 with b free. The four simultaneous spectral corners come from R6/R23. A finite convex combination cancels both slopes exactly and controls unbounded coefficients. At q=r² the subfield witness extends the 1/8 limit to arbitrary completions for either residue class of r.
- **completion-support · finite certificates.** At p=401 the restricted and free costs divided by p belong to [0.125722760,0.125722761] and [0.072567905,0.072567906]. They also straddle 1/8 at 97. Two independent implementations certify six common orders. Only the worker implementation checked 1009 and 9413.
- **upper-half · unchanged.** R200 supplies strict θ₊(p)<Hₚ for each eligible p≥13. Its additive inequality (5) above 24649 allows a vanishing relative gap.
- **lower-half · unchanged.** R49 already recorded the relative-density-one consequence of Ford’s divisor result for the order-five configuration. The exceptional primes and general feasible rows remain outside that exclusion.

## What resists

| Obligation | Scope and dependencies |
|---|---|
| cand:theta-plus-upper-primes | θ₊(p)≤(1+o(1))√n through all eligible primes. Even an eventual (1−δ)√p upper with fixed δ>0 is open. This is the upper half of Problem 26. |
| cand:theta-minus-upper-primes | θ₋(p)≤(1+o(1))√n through all eligible primes. This gives the lower half via θ₊θ₋=n. |
| cand:free-codegree-prime-saving | Does limsup c_free(p)/p<1/8 hold? A positive answer gives a fixed upper-side improvement by Jig statement 6. Its necessity is unknown. The R202 proposal tests how many nonedge positions a successful certificate must alter. |

## Proposed next step

How many independently adjustable positional nonedge inverse pairs can be necessary for a fixed fractional saving in the prime codegree completion? Let c_s(q) be the infimum of lambda_max over E+t(C-E)+bB+D where D is real inversion-even circulant, supported on at most s freely chosen inverse pairs in the nonedge row, including any singleton. Optimize the support as well as all real entries and t,b, separately at every field. Prove or disprove c_s(p)/p→1/8 for every s(p)=o(sqrt(p)). A smaller genuinely growing uniform budget or a construction beating this scale is informative. This is a question about the structure of successful unrestricted certificates.

The baseline uses two global coefficients. The new freedom allows an individually chosen entry on each selected inverse pair, with arbitrary real magnitudes. The number of selected pairs can grow with the field order.

- **Supported** — A uniform o(sqrt(p)) barrier would force any fixed saving within this completion method to alter at least c_delta sqrt(p) inverse pairs along the relevant prime sequence, if the quantifiers justify that conclusion. Record any weaker proven growth threshold exactly and redirect constructions towards genuinely distributed modifications.
- **Refuted** — An explicit saving on a cofinal sequence with o(sqrt(p)) freely chosen positions falsifies the sparse barrier; distinguish a subsequence from a uniform prime saving. A saving on every sufficiently large prime gives the corresponding fixed theta gain by Jig statement 6.
- **Inconclusive** — Return the smallest unresolved uniform character or repair estimate, decisive finite support certificates, and the comparison with the existing R23 moments. Stop if this only restates the unrestricted LP or duplicates an archived theorem. Keep both theta estimates open.

| Route set aside | Reason |
|---|---|
| Two global codegree coefficients | R201 proves the cofinal 1/8 barrier on all eligible fields. |
| Free cost o(p) | Jig statement 18's status commentary reports the ordinary lower bound c>p/192 for p≥1024. |
| Fixed-budget masked character theta rows | R199 tests a Fourier budget in another program. It does not settle arbitrary positional corrections here. |
| Density-one exclusion for the order-five witness | R49 explicitly cites the existing Ford application. It leaves the all-prime question open. |

**Reading path**

Read the R201 acceptance and independent audit, then R201’s equations (1)–(3), R6’s joint law and R23’s full-character version. For the budget distinction compare R199. The R49 note contains the density-one prior art.

- `research/round-201-acceptance.json`
- `research/gpt-codegree-completion-test-201.md`
- `research/native-claude-audit-201.md`
- `research/parallel-graph-shapes-23.md`
- `research/parallel-witness-6.md`
- `research/gpt-sparse-character-dual-199.md`
- `research/native-claude-audit-199.md`
- `research/square-order-control.md`
- `research/astra-odd-49.md`
