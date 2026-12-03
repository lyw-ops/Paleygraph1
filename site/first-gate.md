---
title: The first gate
description: The credited negative tail and the signed comparison that remains open on the qualifying prime class.
---

(current-obstacle)=
## Current obstacle

:::{admonition} R287 equation (7) is open
R287 controlled some height levels and replaced others by signed class means. The remaining test compares two signed crossings and the class term with one full receiver price.

**Scope.** Prime trajectories with critical terminal energy and a sizable hinge, under the inherited transfer hypotheses. Take the prime limsup at each fixed sufficiently large $M$, then let $M\to\infty$. The normalized positive excess must tend to zero in that order.

[Exact estimate](#r287-equation-7) · [Proof and audit of the reduction](#r287-reduction-proof) · [Worked example at $p=181$](#r287-example-181)
:::

## Proof roadmap

Follow the route to the current estimate below. Select any node for its proof, review, or precise statement.

::::{grid} 1
:class: paley-proof-roadmap roadmap-chain

:::{card} Conjecture 26
:class: roadmap-node
:header: Open
:link: ./problem-26.md#the-conjecture

$\vartheta_+/\sqrt n\to1$ through the eligible primes.
:::

:::{card} Fourier LP and product identity
:class: roadmap-node roadmap-proved
:header: Proved
:link: ./problem-26.md#two-complementary-linear-programs

Conjecture 26 is equivalent to upper bounds for both theta values.
:::

:::{card} Credited negative tail
:class: roadmap-node
:header: Open
:link: ./first-gate.md#what-the-first-gate-asks

First estimate toward the $\vartheta_-$ upper bound.
:::

:::{card} R218–R220 endpoint transfer
:class: roadmap-node roadmap-proved
:header: Proved
:link: ./first-gate.md#credited-endpoint-proof

Equivalent cold terminal hinge with warm credit.
:::

:::{card} R287 signed reduction
:class: roadmap-node roadmap-proved
:header: Proved on qualifying primes
:link: ./first-gate.md#r287-reduction-proof

Two signed crossings and a signed class mean remain.
:::

:::{card} R287 equation (7)
:class: roadmap-node roadmap-current
:header: Open
:link: ./first-gate.md#r287-equation-7

The normalized excess must vanish on the qualifying class, with the prime limit taken before the $M$-limit.
:::

::::

### How the two upper bounds fit together

Equation (7) addresses the critical-energy comparison. The minus-side argument needs the full credited tail and the Jacobi estimate together. The plus-side upper bound is the other input to the product identity.

:::::{grid} 1
:class: paley-proof-roadmap roadmap-branches

::::{grid-item}
:class: roadmap-lane

**Minus side**

:::{card} Complete the all-prime tail
:class: roadmap-node
:header: Open
:link: ./first-gate.md#all-prime-tail

Cover the growing-energy branch and the full transfer.
:::

:::{card} Ordered Jacobi estimate
:class: roadmap-node
:header: Open
:link: ./first-gate.md#ordered-jacobi-estimate

Bound the cold marked average from below.
:::

**Both estimates give** $\limsup \vartheta_-/\sqrt n\le 1$.
::::

::::{grid-item}
:class: roadmap-lane

**Plus side**

:::{card} Leading upper bound for the plus side
:class: roadmap-node
:header: Open
:link: ./first-gate.md#theta-plus-upper-bound

Show $\limsup \vartheta_+/\sqrt n\le 1$.
:::

The minus upper bound supplies the plus **lower** bound through the product identity.
::::

::::{grid-item}
:class: roadmap-conclusion

**Both upper bounds imply [Conjecture 26](./problem-26.md#the-conjecture)** since $\vartheta_+\vartheta_-=n$.
::::
:::::

(what-the-first-gate-asks)=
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

(credited-endpoint-proof)=
### Credited endpoint equivalence

On the off-mark coordinates, the negative of the projected field, $-R_+$, equals the credited cold terminal deficit divided by the window length, up to a norm error below the first-tail scale. The positive-part map is 1-Lipschitz, so keeping the credit transfers the asymptotic estimate in both directions. [R218 proof, Proposition D2](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-delayed-window-tail-prime-input-218.md#original-window-and-endpoint-reduction-mathematical-proof) · [Independent rederivation in R219](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-219.md#a-independent-rederivation-of-r218-d2) · [R220 equivalence and scope](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

(where-the-current-route-stops)=
## Where the current route stops

On the critical class considered in R287, write $N_T=T^{1/4}$ and $G=\log(2+T)$. The cold terminal energy has $\|x_b\|_2^2\asymp\sqrt T$ with fixed comparison constants. The original off-mark terminal hinge has norm $H\ge\varepsilon N_T$ for fixed $\varepsilon>0$. These are conditions on actual trajectories. They define the prime families tested by the comparison.

At each height the argument divides the original contributions into three parts. One part is bounded at total absolute cost $O(N_T/G)$. A second part can be replaced by its signed residue-class mean, with its error included in the same bound. The rest retains both original crossings. The joint expression then compares their net contribution and the signed class term with one full receiver price $P_M^*$.

(r287-equation-7)=
### R287 equation (7) · Open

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

The gain in R287 is the two-sided error estimate for reducing the expression. It leaves the sign of its remainder undetermined. Subsequent scoped work trims more of the warm contribution. Crowded late cells, persistent minority mass, and the remaining corrections on exceptional primes still enter the comparison against the shared price. [R287 checkpoint](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-287.md) · [R287 independent audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-independent-audit-287.md) · [Later rounds](./progress.md)

(r287-reduction-proof)=
### R287 proof and review

Equation (6) compares the original signed score with the two retained crossings plus the class mean. The error is bounded in absolute value by $O(N_T/G)$, so the same error controls the change in positive excess above the full price. The open bound on that excess is equation (7). [Proof of equation (6)](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-signed-high-component-crossings-287.md#exactly-which-part-of-the-original-high-levels-remains) · [Independent R287 audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-independent-audit-287.md) · [Scoped acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-287-acceptance.json)

(r287-example-181)=
### Worked example at $p=181$

Use the archived **main timing and original level cut** at $M=2$. The values below are in counting units, rounded from the interval archive.

| Height set | What the reduction does |
| --- | --- |
| Paid levels $\mathcal L$ | The integrated height width is $0.94515453$. The forward and reverse crossings are $0.00703249$ and $0.00263806$. Their signed difference goes into the error $E_{287}$. |
| Class-reduced levels $\mathcal C$ | The width is $0.07550199$. The reduced score keeps the signed class mean $-0.00127093$. The difference from the original contribution goes into $E_{287}$. |
| Retained levels $\mathcal R$ | Both crossings remain. Their values are $U_{\mathcal R}\approx0.11570471$ and $V_{\mathcal R}\approx0.10721957$. |

First subtract the retained reverse crossing and add the signed class term
$$
\begin{aligned}
Z_{287} &\approx 0.11570471-0.10721957\\
        &\phantom{\approx{}}-0.00127093\\
        &=0.00721421.
\end{aligned}
$$
Then check the transfer by adding $E_{287}\approx0.00506630$. This recovers the original net $U_{\mathcal Y}-V_{\mathcal Y}\approx0.12370827-0.11142776=0.01228051$ to the displayed precision. In the reduced comparison, $Z_{287}$ is below the full price $P_M^*\approx0.28945531$, so the positive excess is zero **for this finite row**. The qualifying-prime limit in equation (7) remains open.

[Worked row in the proof report](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-signed-high-component-crossings-287.md#finite-evidence-and-replay) · [Independent interval replay](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-independent-audit-287.md#dispatch-and-independent-finite-evidence) · [Saved interval rows](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/paley-287-signed-high-component-crossings-interval.jsonl)

To replay the saved rows, run this from the archived checkout with its [Python environment](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/README.md#reproduce-the-computations) installed.

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-287-signed-high-component-crossings-check.py \
  | cmp - research/paley-287-signed-high-component-crossings-interval.jsonl
~~~

(what-crossing-the-gate-would-establish)=
## What crossing the gate would establish

(all-prime-tail)=
### Complete the all-prime tail

To finish the credited terminal estimate, show $H=o(N_T)$ for every fixed positive threshold along the original prime families. If the cold terminal energy is $E_b=\|x_b\|_2^2=o(\sqrt T)$, then $H\le\sqrt{E_b}$ gives this immediately. R287 equation (7) tests the critical class with $E_b\asymp\sqrt T$ and a sizable hinge. Its transfer retains the original activity and signed first-rectangle hypotheses. The growing-energy branch $\sqrt T\ll E_b\le 8T$ still needs its own shifted signed comparison. [Energy branches and transfer conditions](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-270.md#what-resists) · [First-tail transfer hypotheses](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-signed-high-component-crossings-287.md#donor-transfer-and-first-tail-hypotheses)

(ordered-jacobi-estimate)=
### Ordered Jacobi estimate

The proposed estimate on the same delayed window is
$$
\frac{1}{\sqrt n}\sum_{i\ne0}L_+(i)\,\overline A_-(i)
\ \ge\ g-\frac{h}{\sqrt n}-o(1).
$$
Here $L_+$ is the basic positive-side Jacobi spectrum with $h=L_+(0)$, $\overline A_-$ is the window average of $(\phi_w(y_t)-y_t)/2$, and $g$ is the window average of $\sum_i\phi_w(y_t)(i)/(2\sqrt n)$. The pairing would give $\liminf\rho_b\ge1$ for the cold marked average. The full credited tail gives $\limsup (\vartheta_-/\sqrt n)\rho_b\le1$. Together they yield the upper bound for $\vartheta_-$ at leading constant one. [Exact pairing and its implication](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/roadmaps/delayed-window-negative-spectrum.md#统一零频下界) · [R219 ordered estimates](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-219.md#what-resists) · [R220 product bound](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

(theta-plus-upper-bound)=
### Leading upper bound for the plus side

The minus upper bound and $\vartheta_+\vartheta_-=n$ give the plus **lower** bound. The remaining plus-side estimate is
$$
\limsup_{\substack{p\to\infty\\p\equiv1\pmod4\ \mathrm{prime}}}
\frac{\vartheta_+(p)}{\sqrt n}\le1.
$$
This is the upper bound for ordinary theta of the complement, with the original support and Fourier positivity constraints. [Ordinary Fourier LP](./problem-26.md#two-complementary-linear-programs) · [What the delayed tail and mark imply](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)
