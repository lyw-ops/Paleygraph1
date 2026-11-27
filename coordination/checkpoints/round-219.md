# Paley synthesis after round 219

For a prime \(p\equiv1\pmod4\), let \(H\) be the Paley graph on the nonzero squares and \(n=(p-1)/2\). The ordinary \(\vartheta(\overline H)/\sqrt n\to1\) remains open. Everything below is an agent assessment. It is not human acceptance or mathematical certification.

Round 219 stayed on the first of the two estimates the user ordered on 2026-11-27: for every fixed \(\eta>0\), \(\sum_i(E_i-U_i-\eta)_+^2=o(\sqrt n)\) at the delayed pinned window \(T=\lceil n^{1/3}\rceil\), \(b=4T\) (`cand:delayed-window-negative-tail`). Its sufficient zero-floor form `cand:zero-floor-negative-part` was the target. Both are still open.

Notation: \(\vartheta_+=\vartheta(\overline H)\), \(\vartheta_-=\vartheta(H)\), \(\vartheta_+\vartheta_-=n\), \(\kappa_p=\vartheta_-/\sqrt n\). \(\rho_b\) is the average over \(t<4T\) of the root activation \(A_{+,t}(0)\) of the zero-floor orbit. \(D_p\) is the least \(\ell^2\) norm of a fixed point of the zero-floor map.

## What we learned

| Change | Evidence and scope |
|---|---|
| prime-theta | **Proved; three agent checks, two models.** The round-218 reduction (proposition D2) holds as written: the tail follows from `cand:zero-floor-negative-part`. The round-218 auditor, the round-219 proof worker and the isolated GPT auditor each rederived it. |
| prime-theta | **Proved by the proof worker, checked by the GPT auditor.** Fixed points of the zero-floor map are exactly the theta-optimal pairs, scaled to mean \(1/\sqrt n\). For any fixed point of norm \(D\): the orbit stays within \(2D\), \(\sum_t\|z_{t+1}-z_t\|^2\le D^2\), \(\sum_t(g_t-1)^2\le D^2/2\), and the zero-floor hinge is at most \(4nD^2\). So the target and the tail hold on every sequence of primes with \(D_p^2=o(n^{1/6})\) (condition (S)). Known: \(4-o(1)\le D_p^2\le2\sqrt p\). |
| prime-theta | **Proved by the proof worker, checked by the GPT auditor.** A necessary condition: the zero-floor target implies \(\limsup\kappa_p\rho_b\le1\). On the Walsh five-cell family the same inequality proves \(\liminf\) of the hinge over \(n^{7/6}\) is at least \(8\sqrt2(\sqrt2-1-\eta)_+^2\). |
| prime-theta | **Derived by the GPT auditor, not checked by a second party.** The tail estimate itself, with its credit, implies \(\limsup\kappa_p\rho_b\le1\), because the positive-floor mark differs from \(\rho_b\) by \(o(1)\). So the first estimate together with \(\liminf\rho_b\ge1\) gives \(\vartheta_-\le(1+o(1))\sqrt n\), one half of the theta limit. The second ordered estimate would supply that lower mark. A cofinal family with \(\kappa_p\rho_b\ge1+\epsilon\) would refute the tail. |
| prime-theta | **Finite floating-point evidence.** On 20 primes from 1,009 to 10,000,189 the signed sums \(\sum_{t<4T}(1-g_t^2)\) lie between 3.34 and 3.74 and change by less than 0.001 between \(4T\) and \(16T\) at the top; the energy at \(4T\) is 5.653 to 5.657 near \(10^7\). At four primes near \(10^3\) the long-time energy equals the squared norm of the LP-optimal pair to nine digits (5.02 to 5.47). \(\kappa_p\rho_b\) is within 0.006 of one at eight primes up to \(10^4\). The reverse side of square orders and the Walsh family leave the prime band within 30 to 37 steps at the largest sizes. |
| prime-theta | **Heuristic.** A mean-field ansatz gives 5.6488 for the limiting energy, against the earlier guess \(4\sqrt2=5.6569\). The data do not separate them. |
| clique-supported, free-completion | Not addressed in this round. |

Corrections recorded by the audit, source files unchanged: the Walsh lower bound needs the positive part (or \(\eta\le\sqrt2-1\)) and is a liminf; "sharp on both comparison families" holds as a proof only for Walsh, and for reverse squares only numerically under a measured root premise; (S) asks for one spread optimal pair, not every one; three last-digit rounding points in the trajectory report.

## What resists

| Obligation | Scope |
|---|---|
| `cand:optimal-pair-spread` (S) | Existence, at all primes \(p\equiv1\pmod4\), of an even theta-optimal pair with \(\sum_{a\ne1}(F_+(a)^2+F_-(a)^2)=o(n^{1/6})\). Equivalent to \(\sup_t\|z^0_t\|_2^2=o(n^{1/6})\). The entry bound gives \(2\sqrt p\); the gap is \(n^{1/3}\). It implies the tail but asks more than the tail needs. |
| `cand:zero-floor-negative-part` | The single-time form at \(4T\); the dynamic gap is \(\sqrt T\). Sufficient for the tail, not necessary. |
| `cand:delayed-window-negative-tail` | The first ordered estimate. Open. It forces \(\limsup\kappa_p\rho_b\le1\). |
| \(\rho_b\to1\) at primes | Measured, not proved. The unconditional lower mark is \(1/\sqrt2\). |
| Second ordered estimate | Nonzero-frequency Jacobi pairing \(\ge g-h/\sqrt n-o(1)\). Not examined. |
| `cand:theta-plus-upper-primes` and `cand:theta-minus-upper-primes` | The two ordinary upper bounds at leading constant one. |
| Clique-supported and free-completion obligations | As recorded after round 217. |

## Proposed next step

Stay on the first estimate with two calls that share `cand:optimal-pair-spread`.

1. `optimal-pair-spread-proof`. Prove (S), or bound every optimal pair from below at the scale \(n^{1/6}\) on a cofinal family of primes. Weaker labelled substitutes are allowed: an approximate cone pair with small norm and duality gap \(o(n^{-1/2})\), or a positive-floor fixed point at \(\tau=1/T\) with squared norm \(o(\sqrt T)\). The call also rechecks the audit's derivation that the credited tail forces \(\limsup\kappa_p\rho_b\le1\). A proof, once audited, gives the first estimate and frees the Jacobi pairing call.
2. `optimal-pair-spread-census`. For every eligible prime up to at least 20,000, and for a ladder and structured primes up to at least \(10^7\): the least squared norm of an optimal pair, \(\kappa_p\rho_b\), and the two autoconvolution deficits. The ladders of rounds 218 and 219 cannot see a sparse exceptional family. A family with \(\kappa_p\rho_b\ge1+\epsilon\) would put the first estimate itself in doubt.

| Route set aside | Evidence |
|---|---|
| Deriving the dynamic bound at \(4T\) from the energy identities alone | Every unconditional identity found reduces to the energy budget, and both failing comparison families satisfy the same identities at the critical order. |
| Reading \(4\sqrt2\) as a common long-time limit | Long runs at fixed small primes settle at order-dependent values equal to their LP optima. |
| Treating the first estimate as free of theta content | It implies \(\limsup\kappa_p\rho_b\le1\) (audit Section E). |

**Reading path.** [R219 acceptance](../../research/round-219-acceptance.json), [isolated audit](../../research/gpt-isolated-audit-219.md), [proof report](../../research/native-claude-zero-floor-negative-part-219.md), [trajectory report](../../research/gpt-zero-floor-mass-trajectory-219.md), [dispatch and replay](../round-219-inflight.json), [ready record](../round-219.json), [round-218 checkpoint](round-218.md).
