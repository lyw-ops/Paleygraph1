# Paley synthesis checkpoint after round 266

Scoped agent acceptance after independent zero-tool comparison and mathematical audit. [Acceptance](../../research/round-266-acceptance.json) · [Coordinator record](../round-266.json) · [Independent audit](../../research/gpt-independent-audit-266.md)

## Question examined

Can the genuine central annulus and the retained Gram and inverse directions be controlled jointly? If the large Gram directions have small exterior weights, what does it cost to drop their coupling inside the inverse?

## What we learned

- The fixed physical columns permit a singular-Gram normalization on the support of the Gram matrix and an exact inverse on the range of its real coefficient. The high Gram exterior weights and the large real-inverse spectrum each cost $O(T^{1/4}/G)$ at the respective cut in both energy branches. The recentered mean retains $m\mu(1-c_M)\langle j,v\rangle$. [Study](../../research/gpt-gram-resonant-weights-266.md#five-columns-and-the-signed-exterior-deletion)
- The prime identity $q^{\mathsf T}Qq=-1/n$ prices the quadratic marked coefficient in the full inverse. Holding both original projections fixed costs $O(T^{-1}G^3)$ at critical energy and $O(T^{-3/4}G^4)$ on the growing-energy branch. The two linear marked couplings remain. [Study](../../research/gpt-gram-resonant-weights-266.md#a-prime-payment-inside-the-two-retained-projections)
- The Schur correction through the discarded Gram directions has an intermediate inverse of dimension at most two. At $p=53,181$ and $\eta=119/1000$, the restricted scores with the original inverse cutoff are positive, approximately $0.51832900$ and $0.09449418$. Compressing the real matrix before using the same cutoff gives approximately $-1.17209162$ and $-1.13605519$. Both finite comparisons carry the exact prime trajectories, constant, complementary activity, original debit, and remainders. [Interval enclosures](../../research/paley-266-gram-resonant-weights-prime.jsonl)
- The R266 and inherited R265 prime outputs replayed byte for byte. The independent replay checks and shared closeout are bound in the dispatch record. [Dispatch and replays](../round-266-inflight.json) · [Shared closeout](../shared-obligations/round-266-after.json)

## What resists

**First charged tail** (`cand:delayed-window-negative-tail`). Keep fixed $\eta>0$ through primes $p\equiv1\bmod4$, $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$, $l=a+1$, $b=4T$, $s=3T$, $d=b-a$, $m=d-1$ and $I=\{l,\ldots,b-1\}$. The two actual orbits start at zero with unit mark, cold bulk floor zero and warm bulk floor $1/(nT)$. Keep the original normalized hinge and the actual terminal mask. The debit $Z$ retains all $d$ threshold units, all $m$ warm activations and the signed prefix. Keep $E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle$ with actual outgoing $\delta_b=x_{b+1}-x_b$.

At the audited branch radii the remaining comparison is
$$
 \Big[\mathcal A_c+m\mu(1-c_M)\langle j,v\rangle
 -m\mu\,\operatorname{Im}(x_L^{\mathsf T}F\mathcal K^\circ Fz_L)
 +Y_s-Z-E_v\Big]_+=o(T^{1/4}).
$$
Here $\mathcal A_c$ uses the genuine central binomial sum and the original smooth weights, $F$ is the original cutoff in the normalized real inverse, and $\mathcal K^\circ$ removes only the identified quadratic marked term. The binary baseline has its audited subcritical price. Any unpaid $Y_s=-m\langle Y,(I-L_\rho)Pv\rangle$ stays on the matching receiver. Both $E_b\asymp\sqrt T$ and $\sqrt T\ll E_b\le8T$ remain open, as does the ordinary prime Lovász theta limit. [R265 scope](round-265.md)

## Proposed next step

Hold. Start with genuine primes at critical energy and honest empty visits, with a norm payment or a scalar payment on the smooth complement. For $E=\operatorname{ran}(J D_g)$ and the actual active complement $D'$, set $A_E=B_{EE}+iI$, $A_D=B_{D'D'}+iI$ and $W_c=B_{ED'}$. Test the signed correction
$$
 A_E^{-1}W_c(A_D-W_c^{\mathsf T}A_E^{-1}W_c)^{-1}W_c^{\mathsf T}A_E^{-1}
$$
Call this matrix $\mathcal S$ and use $x_E=Jx_L$, $z_E=Jz_L$. The signed test is
$$
-m\mu\,\operatorname{Im}(x_E^{\mathsf T}\mathcal S z_E)
\le Z+E_v-\mathcal A_c-m\mu(1-c_M)\langle j,v\rangle-M'_0
 +m\mu\,\operatorname{Im}(x_E^{\mathsf T}A_E^{-1}z_E)-Y_s+o(T^{1/4}).
$$
A matching activity payment absorbs $Y_s$ at this scale. The full inverse and fixed-cut formulas agree to the priced error. This upper bound settles the qualifying first-tail subcase. A positive normalized limsup of the excess violates it there. [Ranked test](../../research/gpt-independent-audit-266.md#compression-and-the-remaining-signed-test)

| Set aside | Reason |
| --- | --- |
| Compressing the normalized real matrix before inversion | The Schur term survives in the exact restriction and two finite primes reverse the signed decision. |
| Dropping the explicit recentering constant | It can have decision-scale size. |
| Transferring a sharp-only activity payment | The smooth score uses its own receiver. |
| Ordered Jacobi | The first charged prime tail remains open. |

Two later drafts are pending independent review. The boundary Gram draft proposes sufficient conditions using the constant and marked columns in the binary fixed space. The smoothed constant mass draft proposes a complex boundary-overlap representation of the centered binary denominator and true marked correction, with eight floating-point prime diagnostics. The Schur term remains the first ranked test.

- [Two boundary Gram directions](../drafts/round-266-two-boundary-gram-directions.md) · `7d27664a48db38df658065676ea2b6840bd58e36d903ab9ac6ea0d8e69bdcc73`
- [Smoothed constant mass](../drafts/round-266-smoothed-constant-mass.md) · `f3679c866e4485d5549847d863ccf57659201f78a1a32d139401276645c33c86`

**Reading path**

- [R266 study](../../research/gpt-gram-resonant-weights-266.md) and [independent audit](../../research/gpt-independent-audit-266.md)
- [R265 signed smooth comparison](round-265.md) and [R264 real-pencil comparison](round-264.md)
