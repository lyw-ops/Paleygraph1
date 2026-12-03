---
title: The first gate
description: The credited negative tail and the signed comparison that remains open on the qualifying prime class.
---

## Proof roadmap

Read downward in the order of the search. Solid connections trace the route to the current estimate. Dashed connections show the obligations that would remain after R287 equation (7).

```{mermaid}
:label: paley-proof-roadmap
:class: paley-proof-roadmap
:enumerated: false

%%{init: {'flowchart': {'rankSpacing': 25, 'padding': 10, 'wrappingWidth': 275}}}%%
flowchart TD
    accTitle: Proof roadmap for Paley Conjecture 26
    accDescr: The conjecture is equivalent to upper bounds for both complementary theta values. The route toward the minus upper bound uses the credited delayed-window tail. R218 to R220 proved its terminal-hinge equivalence, and R287 proved a signed reduction on the qualifying critical-energy class. Equation 7 is open. After equation 7, complete the full-prime tail, prove the lower bound on the marked average via the ordered Jacobi estimate, and obtain the plus upper bound.

    target["OPEN · Conjecture 26<br/>θ₊ / √n → 1"]
    lp["PROVED · Fourier LP and product identity<br/>Upper bounds for both θ values"]
    tail["OPEN · Credited negative tail<br/>First estimate for the θ₋ bound"]
    hinge["PROVED · R218–R220 endpoint transfer<br/>Equivalent credited terminal hinge"]
    reduction["PROVED · R287 signed reduction<br/>Two crossings and a class mean"]
    gate["OPEN · R287 equation (7)<br/>Joint excess above the full price must vanish at the hinge scale"]
    cover["OPEN · Complete the all-prime tail<br/>Growing energy and full transfer"]
    later["OPEN · Two remaining estimates<br/>Ordered Jacobi lower mark for θ₋<br/>Leading upper bound for θ₊"]

    target -->|Exact equivalence| lp
    lp -->|Route to the minus bound| tail
    tail <-->|Proved equivalence| hinge
    hinge -->|Qualifying primes only| reduction
    reduction -->|Error below the hinge scale| gate
    gate -.-> cover
    cover -.-> later

    classDef proved fill:#e8f3eb,stroke:#518264,color:#1c422d;
    classDef open fill:#fff4e4,stroke:#a06f36,color:#51330f;
    classDef current fill:#fbe8e1,stroke:#ae4836,color:#63241a,stroke-width:2px;
    class lp,hinge,reduction proved;
    class target,tail,cover,later open;
    class gate current;
```

R287 addresses the critical-energy class. Small terminal energy already bounds the hinge directly. The growing-energy branch has a separate comparison, and the critical-energy transfer retains its activity and signed first-rectangle hypotheses. Once the full credited tail is available, it gives $\limsup (\vartheta_-/\sqrt n)\rho_b\le1$, where $\rho_b$ is the cold marked average. The ordered Jacobi step seeks $\liminf\rho_b\ge1$. Together these give the minus upper bound, while the conjecture still calls for the plus upper bound. [Energy branches and transfer conditions](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-270.md#what-resists) · [R287 reduction](#where-the-current-route-stops) · [Implications for theta](#what-crossing-the-gate-would-establish)

## What the first gate asks

Run the Paley iteration from zero twice, with the same marked coordinate. The cold orbit has zero weight at all other coordinates. The warm orbit has a small positive weight there. Near the end, the cold orbit can develop negative entries. Some of that negative mass is offset by the starting value of the delayed window and by accumulated warm activation. The first gate asks whether the **negative part left after those credits**, measured in squared counting norm, is asymptotically negligible.

More precisely, put $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$ and $b=4T$. The warm orbit $y$ uses weights $w_0=1$ and $w_i=1/(nT)$ for $i\ne0$. With coordinatewise squares and roots, set
$$
\phi_w(y)=\sqrt{y^2+4w},\qquad
y_{t+1}=\tfrac12(y_t+K\phi_w(y_t)),\qquad
A_{+,t}=\tfrac12(\phi_w(y_t)+y_t).
$$
Here $K$ is the genuine centered, real symmetric Paley convolution of the Fourier formulation, with $K^2=I-J$ for the constant projection $J$. Let $Q_+=(I-J+K)/2$, and let $\bar A_+$ be the average over $a\le t<b$. Define $R_+=\sqrt n\,(J+Q_+)\bar A_+$. The unresolved bound is
$$
\sum_i(-R_+(i)-\eta)_+^2=o(\sqrt n)
\quad\text{for every fixed }\eta>0,
$$
through primes $p\equiv1\pmod4$. The credited endpoint form is equivalent by a transfer with an error smaller than the target norm scale. [R220 independent audit, sections A and E](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

(where-the-current-route-stops)=
## Where the current route stops

On the critical class considered in R287, write $N_T=T^{1/4}$ and $G=\log(2+T)$. The cold terminal energy has $\|x_b\|_2^2\asymp\sqrt T$ with fixed comparison constants. The original off-mark terminal hinge has norm $H\ge\varepsilon N_T$ for fixed $\varepsilon>0$. These are conditions on actual trajectories. They define the prime families tested by the comparison.

At each height the argument divides the original contributions into three parts. One part is bounded at total absolute cost $O(N_T/G)$. A second part can be replaced by its signed residue-class mean, with its error included in the same bound. The rest retains both original crossings. The joint expression then compares their net contribution and the signed class term with one full receiver price $P_M^*$.

:::{admonition} R287 equation (7) · Open
Under the original comparison hypotheses and the inherited transfer conditions, the remaining test on the qualifying class is
$$
\limsup_{M\to\infty}\;
\limsup_{\substack{p\to\infty\\p\ \mathrm{qualifying}}}
\frac{\left[
 U_{\mathcal R}-V_{\mathcal R}
 +\displaystyle\int_{\mathcal C} b_{d(y)}(y)\,dy-P_M^*
\right]_+}{N_T}=0.
$$
In this formula $U_{\mathcal R}-V_{\mathcal R}$ is the net of the two signed crossings on the remaining heights, and $b_{d(y)}(y)$ is the signed class mean on the heights where the class reduction applies. Take the prime limsup first at each sufficiently large fixed $M$, then send $M$ to infinity. Both crossings, the signed class term, and the entire price enter the same estimate. The existence of a cofinal qualifying prime family is also open.
:::

The gain in R287 is the two-sided error estimate for reducing the expression. It leaves the sign of its remainder undetermined. Subsequent scoped work trims more of the warm contribution. Crowded late cells, persistent minority mass, and the remaining corrections on exceptional primes still enter the comparison against the shared price. [R287 checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-287.md) · [R287 independent audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-independent-audit-287.md) · [Later rounds](./progress.md)

(what-crossing-the-gate-would-establish)=
## What crossing the gate would establish

The credited tail gives a constraint on the product of the normalized minus theta and the cold marked average. A lower bound on that average would then give the leading upper bound for $\vartheta_-$ and, by duality, the lower bound for $\vartheta_+$. The ordered nonzero-frequency Jacobi estimate proposed for the mark and the upper bound for $\vartheta_+$ remain separate obligations in this proof plan. [R219 checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-219.md) · [R220 implication and scope](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)
