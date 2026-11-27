# Paley synthesis after round 218

For a prime \(p\equiv1\pmod4\), let \(H\) be the Paley graph on the nonzero squares and \(n=(p-1)/2\). The ordinary \(\vartheta(\overline H)/\sqrt n\to1\) remains open. Everything below is an agent assessment. It is not human acceptance or mathematical certification.

Round 218 worked on the first of the two estimates the user ordered on 2026-11-27 for the delayed pinned window \(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\): for every fixed \(\eta>0\), \(\sum_i(E_i-U_i-\eta)_+^2=o(\sqrt n)\) (`cand:delayed-window-negative-tail`). The estimate is still open.

## What we learned

| Change | Evidence and scope |
|---|---|
| prime-theta | **Agent audit.** The four delayed-window drafts of the earlier coordinator were rederived line by line and found correct, with corrections that change no asymptotic statement: the padding of the pinned row is undefined at \(p=5\), one table is normalized inconsistently, a typo, and the Walsh tail limit is proved only as a liminf lower bound. |
| prime-theta | **Agent audit.** The GPT proof report is correct as stated and inconclusive. Its prime-field inputs (Burgess on boundedly many Haar details, equidistribution of the positive sector in affine blocks) hold at every large prime, failing or not. Its final form (J) is an exact rewriting of the tail: the signed sum carries the whole quantity, and the unsigned sum of the same terms is about \(1.3\,n^{1/4}\) at every tested order. |
| prime-theta | **Proved by the auditing agent, not checked by a second party.** Off the root \(E_i-U_i=(x_i-C_i)/d+\rho_i\) with \(x_i=(-y^0_{4T}(i))_+\), \(C_i\ge0\) and \(\|\rho\|_2=O(n^{1/6}\log n)\), where \(y^0\) is the zero-floor orbit. So the tail follows from \(\sum_{i\ne0}((-y^0_{4T}(i))_+-\eta d)_+^2=o(n^{7/6})\). The condition is sufficient only, because it drops the credit \(C\). |
| prime-theta | **Finite floating-point evidence.** On 78 primes from 1,009 to 56,234,209 in both classes mod 8, and 11 primes with 5-smooth \(n\), the tail decays and is zero in double precision above a threshold-dependent order. \(d\cdot\max_{i\ne0}(E_i-U_i)\) stays between 1.9 and 3.2 from \(10^5\) on, and \(\|z^0_{4T}\|_2^2\) between 5.60 and 5.67. On the reverse side of square orders and in the Walsh five-cell family the tail at \(\eta=0.005\) stays at 0.11 to 0.12 and \(\|(-y^0_{4T})_+\|_2^2\) is of order \(n^{7/6}\). The forward side of square orders behaves like the primes. |
| prime-theta | The compression-gap criterion of the signed-sector draft is a correct implication whose hypothesis cannot be examined below about \(n=10^{22}\). In the sample the gap equals the free-compression value \(1-2\sqrt{\rho(1-\rho)}\) to within 4%. |
| clique-supported, free-completion | Not addressed in this round. |

## What resists

| Obligation | Scope |
|---|---|
| `cand:zero-floor-negative-part` | For the zero-floor orbit \(z_0=0\), \(w_0=1\), \(w_i=0\) otherwise, \(z_{t+1}=(z_t+K\phi_t)/2\), \(y_t=\sqrt n z_t\): for every fixed \(\eta>0\), \(\sum_{i\ne0}((-y_{4T}(i))_+-\eta d)_+^2=o(n^{7/6})\) at all primes \(p\equiv1\pmod4\). The energy bound gives \(O(n^{4/3})\). The missing factor is \(\sqrt T\), and both failing comparison families sit exactly at \(n^{7/6}\). |
| The link to the tail | The audit's proposition (Section D2 of the audit) needs a second check before the reduction is relied on. |
| `cand:delayed-window-negative-tail` | Open for all eligible primes. Equivalent to (7) of the transport draft and to (J) of the GPT report; neither is bounded. |
| Second user-specified estimate | Nonzero-frequency Jacobi pairing \(\ge g-h/\sqrt n-o(1)\). Not examined, not dispatched. |
| `cand:theta-plus-upper-primes` and `cand:theta-minus-upper-primes` | The two ordinary upper bounds at leading constant one in \(\sqrt n\). |
| Clique-supported and free-completion obligations | As recorded after round 217. |

## Proposed next step

Stay on the first estimate with two calls that share `cand:zero-floor-negative-part`.

1. `zero-floor-negative-part-proof`. Recheck the audit's proposition, then prove or refute the target. A proof must use an input that fails for the Walsh five-cell reflection and on the reverse side of square orders, and name the step where each breaks. If proved and audited, the first estimate holds and the next call is the Jacobi pairing. A cofinal prime counterexample to the target would not refute the tail; the credit \(C\) would then be evaluated on that family.
2. `zero-floor-mass-trajectory`. Measure \(t\mapsto(g_t,\|z^0_t\|_2^2)\), the negative part and the largest negative entry up to at least \(16T\) on primes, square orders and the Walsh family. Round 218 measured only \(t=4T\). The output says which sufficient form of the target is plausible and on what time scale the comparison families depart from the primes.

| Route set aside | Evidence |
|---|---|
| Compression gap \(\log(2+T)(1+\lambda_{\min}(K_{S,S}))\to\infty\) | At the free-compression value in the sample; \(\log(2+T)\) times the gap stays below 0.06; the support is not sparse below about \(n=10^{15}\). |
| Affine-block statements (G)–(I) of the GPT report as a route to the tail | They hold at every large prime and constrain nothing beyond the positional support statement (H). |
| Bounding the detail products in (J) termwise | The unsigned sum is of the critical order \(n^{1/4}\). |

**Reading path.** [R218 acceptance](../../research/round-218-acceptance.json), [independent audit](../../research/native-claude-audit-218.md), [scaling report](../../research/native-claude-delayed-window-tail-scaling-218.md), [proof-lane report](../../research/gpt-delayed-window-tail-prime-input-218.md), [dispatch and replay](../round-218-inflight.json), [ready record](../round-218.json), the four drafts: [negative spectrum](../roadmaps/delayed-window-negative-spectrum.md), [terminal occupation](../roadmaps/delayed-window-terminal-occupation.md), [zero-floor transport](../roadmaps/delayed-window-zero-floor-transport.md), [signed-sector obstruction](../roadmaps/delayed-window-signed-sector-obstruction.md).
