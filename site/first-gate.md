---
title: The first gate
short_title: The first gate · parked
description: The credited negative tail and the two open estimates that lead toward it.
---

(current-obstacle)=
## Current obstacle

::::{div}
:class: paley-gate-opening

Two open estimates lead toward the gate. The direct one asks that two dual rows of a static optimizer stay small at every eligible prime. The signed one asks that a score on the actual orbit stay below the full receiver price on the critical-energy class. Both routes are parked since R319 and R321. The [static Fourier LP route](./routes.md#static-fourier-lp) and its [campaign on U(c)](./campaign.md) followed and paused on 12 December. Later work studies [optimal spectra](./certificates.md), [polynomial certificates](./degree.md) and [rows with one separated level](./separated.md).

:::{div}
:class: paley-actions

[Direct estimate](#r308-two-dual-norm) [Signed estimate](#r287-equation-7) [Proof roadmap](#proof-roadmap)
:::
::::

(the-direct-estimate)=
## The direct estimate

(r308-two-dual-norm)=
### Two-dual norm estimate {span .paley-status .status-current}`Open`

Let $P_\pm=(I-J\pm K)/2$ be the two sector projections of the Paley convolution $K$. Fix a width $h$ and put $t=1/(2h)$. Among rows with $x\ge0$ and $x_0=1$, let $x$ minimize the quadratic form of $J+tP_-+t^{-1}P_+$. Write $d_-=(J+tP_-+t^{-1}P_+)x$ for its dual row and $M=\langle x,d_-\rangle$. Exchanging $t$ and $t^{-1}$ gives the reciprocal problem, whose dual row is $d_+=x/M$. With $T=\lceil n^{1/3}\rceil$, the open estimate asks that each prime $p\equiv1\pmod4$ have a width $h\in[4T,4T^2]$ at which

:::{math}
:enumerated: false

\|d_-\|_{\rm bulk}^2+\|d_+\|_{\rm bulk}^2=o(\sqrt T)
\qquad(p\to\infty).
:::

Bulk norms are squared counting norms over the coordinates $i\ne0$.

R308 shows that the cold orbit satisfies $\max_{0\le s\le b}\|x_s\|_2^2\le C\,(1+\|d_-\|_{\rm bulk}^2+\|d_+\|_{\rm bulk}^2)$ for every $h\ge b=4T$ on every admissible field. The estimate would therefore give $E_b=\|x_b\|_2^2=o(\sqrt T)$ at all eligible primes, and with it the credited tail at every fixed threshold. It assumes no energy or hinge qualification, so this route does not pass through equation (7). The estimate is sufficient for the gate. It is not known to be necessary. {span .paley-sources}`[R308 comparison, equation (2)](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/gpt-review-direct-optimizer-energy-308.md#both-soft-optimizers-and-the-inclusive-prefix) · [Transfer to the credited tail](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/gpt-review-direct-optimizer-energy-308.md#transfer-to-the-original-first-credited-tail) · [Scoped acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-308-acceptance.json)`

(direct-estimate-controls)=
### What the controls show

On square orders $q=r^2$ the negative load satisfies $1+\|d_-\|_{\rm bulk}^2\gtrsim(h^2/r)^{1/5}$ for $4T\le h\le4T^2$. The bound is of order $n^{1/30}$ at $h=4T$ and reaches order $\sqrt T$ at $h=4T^2$, where the estimate fails on squares. R309 constructs abstract matrices with the kernel, square, sign ranks and entry cap of $K$ that meet a weaker pair of budgets at $h=4T$ and still keep a credited hinge of critical size. A proof must therefore use arithmetic of the prime-field symbol beyond those properties. {span .paley-sources}`[Square-order bound, equation (5)](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/gpt-review-direct-optimizer-energy-308.md#the-moving-cap-and-the-quantitative-degree-estimate) · [R309 independent audit](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/gpt-review-cofinal-reflection-budgets-309.md#verdict-and-componentwise-audit-scope) · [Latest results](./progress.md#recent-results)`

(where-the-current-route-stops)=
## The signed estimate

(r287-equation-7)=
### R287 equation (7) {span .paley-status .status-open}`Open`

Take the prime limsup first at each sufficiently large fixed $M$, then let $M\to\infty$. Under the original comparison and transfer hypotheses, the open estimate is

:::{math}
:enumerated: false

\limsup_{M\to\infty}\;
\limsup_{\substack{p\to\infty\\p\ \mathrm{qualifying}}}
\frac{[Z_{287}-P_M^*]_+}{N_T}=0.
:::

The score is $Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C} b_{d(y)}(y)\,dy$. The first two terms are the crossings on retained heights. The integral is the signed class term on the heights where the reduction applies. $P_M^*$ is the full receiver price.

**Qualifying primes.** Write $N_T=T^{1/4}$ and $G=\log(2+T)$. The cold terminal energy is $\|x_b\|_2^2\asymp\sqrt T$ with fixed comparison constants. The original off-mark terminal hinge has norm $H\ge\varepsilon N_T$ for fixed $\varepsilon>0$. These conditions apply to actual trajectories. The existence of a cofinal qualifying prime family is also open.

R295 controls additional recently sign-changing warm contributions, and R296 sharpens the receiver-mass bound to $O(M^{-2})$ within this branch. The signed work in crowded late regions, the persistent minority mass, and the corrections on exceptional primes still enter the comparison against the shared price. R300 shows, under the original two-sided comparison, that a fixed fraction of the hinge can be paid exactly when the qualifying fibers are finite at every large $M$. {span .paley-sources}`[R288–R300 milestones](./progress.md#public-milestones)`

(r287-reduction-proof)=
### R287 proof and review

R287 bounds one set of heights at a total absolute cost $O(N_T/G)$, replaces a second set with signed class means, and retains both crossings on the remaining heights. Equation (6) bounds the total error in absolute value by $O(N_T/G)$. The same error controls the change in positive excess above the full price. {span .paley-sources}`[Proof of equation (6)](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-signed-high-component-crossings-287.md#exactly-which-part-of-the-original-high-levels-remains) · [Independent R287 audit](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-independent-audit-287.md) · [Scoped acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/round-287-acceptance.json)`

(proof-roadmap)=
## Proof roadmap

Follow the route from Conjecture 26 to the first gate and the two open estimates below it. Select any step for its proof, review, or precise statement.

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

::::

(two-routes-to-the-tail)=
### Two routes to the tail

:::::{grid} 1
:class: paley-proof-roadmap roadmap-branches

::::{grid-item}
:class: roadmap-lane

**Direct route · all primes**

:::{card} R308 prefix comparison
:class: roadmap-node roadmap-proved
:header: Proved
:link: ./first-gate.md#r308-two-dual-norm

Two dual loads bound the cold orbit through time $4T$.
:::

:::{card} Two-dual norm estimate
:class: roadmap-node roadmap-current
:header: Open
:link: ./first-gate.md#r308-two-dual-norm

Both loads must be $o(\sqrt T)$ at one width for each prime.
:::
::::

::::{grid-item}
:class: roadmap-lane

**Signed route · critical-energy class**

:::{card} R287 signed reduction
:class: roadmap-node roadmap-proved
:header: Proved on qualifying primes
:link: ./first-gate.md#r287-reduction-proof

Two signed crossings and a signed class mean remain.
:::

:::{card} R287 equation (7)
:class: roadmap-node
:header: Open
:link: ./first-gate.md#r287-equation-7

The normalized excess must vanish on the qualifying class, with the prime limit taken before the $M$-limit.
:::
::::

::::{grid-item}
:class: roadmap-conclusion

The direct estimate would give the [credited tail](#what-the-first-gate-asks) at every prime. Equation (7) covers the critical-energy class and leaves the [growing-energy branch](#all-prime-tail).
::::
:::::

(how-the-two-upper-bounds-fit-together)=
### How the upper bounds combine

The minus-side argument needs the full credited tail and the Jacobi estimate together. The direct estimate would supply the tail at every prime, while equation (7) addresses the critical-energy comparison. The plus-side upper bound is the other input to the product identity.

:::::{grid} 1
:class: paley-proof-roadmap roadmap-branches

::::{grid-item}
:class: roadmap-lane

**Minus side**

:::{card} Complete the all-prime tail
:class: roadmap-node
:header: Open
:link: ./first-gate.md#all-prime-tail

Bound the terminal energy at every prime, or cover the growing-energy branch separately.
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
\begin{gathered}
\phi_w(y)=\sqrt{y^2+4w},\\
y_{t+1}=\tfrac12(y_t+K\phi_w(y_t)),\\
A_{+,t}=\tfrac12(\phi_w(y_t)+y_t).
\end{gathered}
$$
Here $K$ is the genuine centered, real symmetric Paley convolution of the Fourier formulation, with $K^2=I-J$ for the constant projection $J$. Let $Q_+=(I-J+K)/2$, and let $\bar A_+$ be the average over $a\le t<b$. Define $R_+=\sqrt n\,(J+Q_+)\bar A_+$. The unresolved bound is
$$
\sum_i(-R_+(i)-\eta)_+^2=o(\sqrt n)
$$
for every fixed $\eta>0$, through primes $p\equiv1\pmod4$. The credited endpoint form is equivalent by a transfer with an error smaller than the target norm scale. {span .paley-sources}`[R220 independent audit, sections A and E](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)`

(credited-endpoint-proof)=
### Credited endpoint equivalence

On the off-mark coordinates, the negative of the projected field, $-R_+$, equals the credited cold terminal deficit divided by the window length, up to a norm error below the first-tail scale. The positive-part map is 1-Lipschitz, so keeping the credit transfers the asymptotic estimate in both directions. {span .paley-sources}`[R218 proof, Proposition D2](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-delayed-window-tail-prime-input-218.md#original-window-and-endpoint-reduction-mathematical-proof) · [Independent rederivation in R219](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-219.md#a-independent-rederivation-of-r218-d2) · [R220 equivalence and scope](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)`

(what-crossing-the-gate-would-establish)=
## What crossing the gate would establish

(all-prime-tail)=
### Complete the all-prime tail

To finish the credited terminal estimate, show $H=o(N_T)$ for every fixed positive threshold along the original prime families. If the cold terminal energy is $E_b=\|x_b\|_2^2=o(\sqrt T)$, then $H\le\sqrt{E_b}$ gives this immediately. R287 equation (7) tests the critical class with $E_b\asymp\sqrt T$ and a sizable hinge. Its transfer retains the original activity and signed first-rectangle hypotheses. The growing-energy branch $\sqrt T\ll E_b\le(4+o(1))T$ still needs its own shifted signed comparison. Its upper limit is the R298 envelope $E_{4T}\le4T+4+8T/(\sqrt q+1)$. The [two-dual norm estimate](#r308-two-dual-norm) would give $E_b=o(\sqrt T)$ at every prime and make the division into branches unnecessary. {span .paley-sources}`[R298 envelope](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/round-298-acceptance.json) · [Energy branches and transfer conditions](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-270.md#what-resists) · [First-tail transfer hypotheses](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-signed-high-component-crossings-287.md#donor-transfer-and-first-tail-hypotheses)`

(ordered-jacobi-estimate)=
### Ordered Jacobi estimate

The proposed estimate on the same delayed window is
$$
\frac{1}{\sqrt n}\sum_{i\ne0}L_+(i)\,\overline A_-(i)
\ \ge\ g-\frac{h}{\sqrt n}-o(1).
$$
Here $L_+$ is the basic positive-side Jacobi spectrum with $h=L_+(0)$, $\overline A_-$ is the window average of $(\phi_w(y_t)-y_t)/2$, and $g$ is the window average of $\sum_i\phi_w(y_t)(i)/(2\sqrt n)$. The pairing would give $\liminf\rho_b\ge1$ for the cold marked average. The full credited tail gives $\limsup (\vartheta_-/\sqrt n)\rho_b\le1$. Together they yield the upper bound for $\vartheta_-$ at leading constant one. {span .paley-sources}`[Exact pairing and its implication](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/roadmaps/delayed-window-negative-spectrum.md#%E7%BB%9F%E4%B8%80%E9%9B%B6%E9%A2%91%E4%B8%8B%E7%95%8C) · [R219 ordered estimates](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/coordination/checkpoints/round-219.md#what-resists) · [R220 product bound](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)`

(theta-plus-upper-bound)=
### Plus-side upper bound

The minus upper bound and $\vartheta_+\vartheta_-=n$ give the plus **lower** bound. The remaining plus-side estimate is
$$
\limsup_{\substack{p\to\infty\\p\equiv1\pmod4\ \mathrm{prime}}}
\frac{\vartheta_+(p)}{\sqrt n}\le1.
$$
This is the upper bound for ordinary theta of the complement, with the original support and Fourier positivity constraints. {span .paley-sources}`[Ordinary Fourier LP](./problem-26.md#two-complementary-linear-programs) · [What the delayed tail and mark imply](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)`

(r287-example-181)=
## Worked example at $p=181$

Use the archived **main timing and original level cut** at $M=2$. The values below are in counting units, rounded from the interval archive.

| Height set | Width | Forward | Reverse | What the reduction does |
| --- | ---: | ---: | ---: | --- |
| Paid levels $\mathcal L$ | 0.94515453 | 0.00703249 | 0.00263806 | The signed difference of the crossings goes into the error $E_{287}$. |
| Class-reduced levels $\mathcal C$ | 0.07550199 | — | — | The reduced score keeps the signed class mean $-0.00127093$. The difference from the original contribution goes into $E_{287}$. |
| Retained levels $\mathcal R$ | — | 0.11570471 | 0.10721957 | Both crossings remain as $U_{\mathcal R}$ and $V_{\mathcal R}$. |

Width is the integrated height width. Forward and reverse are the two crossings. A dash marks a value this page does not quote.

First subtract the retained reverse crossing and add the signed class term
$$
\begin{aligned}
Z_{287} &\approx 0.11570471-0.10721957\\
        &\phantom{\approx{}}-0.00127093\\
        &=0.00721421.
\end{aligned}
$$
Then check the transfer by adding $E_{287}\approx0.00506630$. This recovers the original net $U_{\mathcal Y}-V_{\mathcal Y}\approx0.12370827-0.11142776=0.01228051$ to the displayed precision. In the reduced comparison, $Z_{287}$ is below the full price $P_M^*\approx0.28945531$, so the positive excess is zero **for this finite row**. The qualifying-prime limit in equation (7) remains open.

{span .paley-sources}`[Worked row in the proof report](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-signed-high-component-crossings-287.md#finite-evidence-and-replay) · [Independent interval replay](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-independent-audit-287.md#dispatch-and-independent-finite-evidence) · [Saved interval rows](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/paley-287-signed-high-component-crossings-interval.jsonl)`

To replay the saved rows, run this from the archived checkout with its [Python environment](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/README.md#reproduce-the-computations) installed.

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-287-signed-high-component-crossings-check.py \
  | cmp - research/paley-287-signed-high-component-crossings-interval.jsonl
~~~
