# Conjecture 26: what a proof still needs

Synthesis note by Claude Code session 7428201f-a4d0-4ec1-850e-c745db3323f7 (Claude Fable 5.2), 2026-12-08, written at the user's request in that session. The user's instruction, in English rendering: the priority is to prove the theorem, and this note is a tool for that, not a substitute goal. The original words are in that session.

**Status.** Agent synthesis. It is not an audit, an acceptance record, a coordinator record or a mathematical certification, and it renews no earlier review. Every statement below is quoted from the record named beside it, with that record's own status. Where this note derives something itself, the paragraph is marked **Synthesis remark (unaudited)**. Nothing here proves Conjecture 26 or either of its halves. The route-by-route status is in the [R332 route status audit](claude-route-status-audit-332.md); this note gives the logical skeleton that the routes hang on.

The aim is one page that states, without the vocabulary of individual rounds, which hypotheses would imply the conjecture, what is proved about each, and how far each is from what is known.

## 1. Setting

Let $p\equiv1\pmod4$ be prime, $\chi$ the quadratic character with $\chi(0)=0$, $Q$ the nonzero squares, $n=(p-1)/2$, $r=\sqrt p$. Put $s(x)=\chi(1-x)$ on $Q$ and $D_\pm=\{x\in Q: s(x)=\pm1\}$. $H_p$ is the Paley graph induced on $Q$, and $\vartheta_+=\vartheta(\overline{H_p})$, $\vartheta_-=\vartheta(H_p)$.

**Fourier LP (published).** With the unnormalized Fourier transform on the cyclic group $Q$,

$$
\vartheta_\sigma=\max\{\widehat f(0): f(1)=1,\ \operatorname{supp} f\subseteq\{1\}\cup D_\sigma,\ \widehat f(k)\ge0\ \text{for all }k\},
$$

over real inversion-even $f$. [Magsino, Mixon and Parshall, Proposition 2](https://arxiv.org/abs/1907.05971) · [conventions](fourier.md)

**Product identity (published).** $\vartheta_+\vartheta_-=n$.

**Conjecture 26.** $\vartheta_+/\sqrt n\to1$. By the product identity this is the conjunction of

- **(L)** $\limsup\vartheta_-/\sqrt n\le1$, and
- **(U)** $\limsup\vartheta_+/\sqrt n\le1$.

Since each $\vartheta_\sigma$ is a maximum and the product is fixed, (U) is the same as a construction: a row feasible for $\vartheta_-$ with objective at least $(1-o(1))\sqrt n$. Likewise (L) is a row feasible for $\vartheta_+$ with objective $(1-o(1))\sqrt n$. The conjecture asks for two explicit positive-definite functions. No impossibility argument is needed.

**Benchmarks.** The constant row gives $\vartheta_\pm\ge(1/\sqrt2-o(1))\sqrt n$, and the Hoffman-type bound gives $\vartheta_+<nL/(n/2+L)\le r-1$, which is $(\sqrt2+o(1))\sqrt n$ (audited, [R198](gpt-neighbourhood-projectors-198.md), [R200](round-200-acceptance.json)). The conjecture is the geometric mean of the two.

**Square control (audited, exact).** Over $\mathbb F_{r_0^2}$, $\vartheta_+=r_0-1$ and $\vartheta_-=(r_0+1)/2$. So (U) fails on squares and (L) holds there. A proof of (U), or of any fixed gain over the Hoffman coefficient, must use an input that fails on square orders. A proof of (L) is under no such constraint from this control. [Square-order control](square-order-control.md) · [R332 audit, section 1](claude-route-status-audit-332.md#1-summary)

**Frequency side.** On real even vectors indexed by the characters of $Q$, let $K=F\operatorname{diag}(s)F^{-1}$, so $K_{jk}=\widehat s(j-k)/n$, $K$ is real symmetric, $K\mathbf 1=0$ and $K^2=I-J$ with $J$ the projection onto constants. $|K_{jk}|\le\sqrt p/n$. Coordinate $0$ is the trivial character. $P_\pm=(I-J\pm K)/2$ are the two sector projections. [Smoothing note](smoothing.md)

## 2. Both halves at once: the smoothing fixed point

For $\tau>0$ put $w_0=1$, $w_k=\tau/n$ for $k\ne0$, $W=\sum_kw_k$, and $\Phi(v)_k=\sqrt{v_k^2+4w_k}$.

**Proposition 2.1 (on record; adaptation of Chen, Hu, Hu, Wang and Yang, Propositions 4.2 and 4.3).** There is a unique mean-zero $v^*=K\Phi(v^*)$, and

$$
\Bigl|\log\frac{\vartheta_+}{\sqrt n}-\operatorname{arsinh}\frac{v^*_0}{2}\Bigr|\le\tfrac12\log W .
$$

For any even mean-zero $v$ with residual $\mathrm{res}=v-K\Phi(v)$,

$$
\Bigl|\log\frac{\vartheta_+}{\sqrt n}-\operatorname{arsinh}\frac{v_0}{2}\Bigr|\le\tfrac12\log W+\sqrt{(\lVert v\rVert_2+\sqrt W\,p^{1/4})\,\lVert\mathrm{res}\rVert_2}.
$$

Source: [smoothing.md](smoothing.md#fixed-point-and-a-sufficient-residual-estimate), which adapts [arXiv:2610.22971, Section 4](https://arxiv.org/html/2610.22971v1#S4). The interval-certified values in `data/smoothing-certified.csv` use this certificate. This note did not locate a separate independent audit of the adaptation and did not read the cited paper.

**Synthesis remark (unaudited).** Since $W=1+\tau(1-1/n)$, the first display gives at once

$$
\text{Conjecture 26}\iff\lim_{\tau\downarrow0}\ \limsup_p\ |v^*_0(p,\tau)|=0 .
$$

So the whole conjecture is one scalar: the marked coordinate of the fixed point, with the field limit taken before $\tau\downarrow0$. A sufficient construction is, for each fixed $\tau$, vectors with $v_0\to0$, $\lVert v\rVert_2=O(1)$ and $\lVert\mathrm{res}\rVert_2=o(p^{-1/4})$.

What the record has is fixed-depth: for each fixed $\tau$ and each fixed number of Picard steps the marked coordinate tends to zero. This is a proof draft ([iteration note](iteration-parity.md)); the R332 audit records an agent review of its convolution argument in R197, accepted with corrections, and lists later records as conditional on the draft. The open part is depth growing with $p$. On squares $q^{1/4}\lVert\mathrm{res}\rVert_2$ stays bounded below for bounded-energy trials ([R25 note](parallel-random-circulant-25.md)).

## 3. The half (L)

**Orbits.** $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$, $b=4T$. The warm orbit uses $\tau=1/T$: $z_0=0$, $z_{t+1}=\tfrac12(z_t+K\Phi(z_t))$, $A_{+,t}=\tfrac12(\Phi(z_t)+z_t)$. Let $\bar A_+$ be the average over $a\le t<b$ and $R_+=\sqrt n\,(J+P_+)\bar A_+$. The cold orbit is the same recursion with $w_k=0$ for $k\ne0$; $\rho_b$ is the average over $0\le t<b$ of its $A_{+,t}(0)$. Write $\kappa_p=\vartheta_-/\sqrt n$.

- **(Tail)** For every fixed $\eta>0$: $\sum_i(-R_+(i)-\eta)_+^2=o(\sqrt n)$.
- **(Mark)** $\liminf_p\rho_b\ge1$.

**Theorem 3.1 (audited: derived in the R219 isolated audit, section E; rechecked in the R220 isolated audit, section A).** (Tail) implies $\limsup\kappa_p\rho_b\le1$. Hence (Tail) and (Mark) together imply (L). The $\eta\downarrow0$ limit is taken after the prime limsup. [R219 audit E](gpt-isolated-audit-219.md#e-what-the-first-estimate-costs-in-theta) · [R220 audit A and E](gpt-isolated-audit-220.md#a-the-r219-audits-section-e)

**Sufficient conditions for (Tail), each audited as an implication and each open:**

| Label | Statement | Record |
|---|---|---|
| (S) | Some even theta-optimal pair has $D_p^2=\sum_{a\ne1}(F_+(a)^2+F_-(a)^2)=o(n^{1/6})$ | [R219](../coordination/checkpoints/round-219.md) |
| (S$^-$) | $\mathcal E_p(8T)=o(n^{1/6})$, where $\mathcal E_p(\lambda)=\min_{u,v}[\lVert u-v\rVert_2^2+\lambda(1-\sqrt{u_0v_0})]$ over nonnegative spectra in the two opposite Fourier cones, each of mass $\sqrt n$. Proved: $\lVert z^0_{4T}\rVert^2\le4\mathcal E_p(8T)$ | [R220](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate) |
| (2D) | For each prime some width $h\in[4T,4T^2]$ has $\lVert d_-\rVert_{\rm bulk}^2+\lVert d_+\rVert_{\rm bulk}^2=o(\sqrt T)$ for the two dual rows of the damped optimizer | [R308](round-308-acceptance.json), stated in English on the [site](../site/first-gate.md) |
| (7) | The signed comparison R287 (7) on the critical-energy class, plus a separate treatment of the growing-energy branch | [R287](gpt-signed-high-component-crossings-287.md) |

None of these is known to be necessary for (Tail). (Tail) itself has theta content: it forces $\limsup\kappa_p\rho_b\le1$.

**A proposed sufficient condition for (Mark) (coordination roadmap, not independently audited).** With $L_+\ge0$ the spectrum of the constant plus-side row, of mean one and $L_+(0)=h\sim\sqrt{n/2}$, and $g$ the window mean of $\sum_i\Phi(z_t)(i)/(2\sqrt n)$:

$$
\frac1{\sqrt n}\sum_{i\ne0}L_+(i)\,\bar A_-(i)\ \ge\ g-\frac h{\sqrt n}-o(1).
$$

The unconditional version of the same identity gives only $\rho_b\ge1/\sqrt2-O(n^{-1/6})$. [Roadmap](../coordination/roadmaps/delayed-window-negative-spectrum.md) (in Chinese; written before the English rule)

**Tracking (audited, R219 audit E.4 and R220 audit E).** If $D_p^2=o(T)$, or under (S$^-$), then $\kappa_p\rho_b\to1$.

**Synthesis remark (unaudited).** Under the tracking hypothesis the conjecture is again one scalar: Conjecture 26 holds if and only if $\rho_b\to1$. The two halves are the two inequalities, $\liminf\rho_b\ge1$ for (L) and $\limsup\rho_b\le1$ for (U). Tracking needs only $D_p^2=o(n^{1/3})$, a weaker power than the $o(n^{1/6})$ of (S).

**Free horizon (the interval is audited, R220 audit section B; the corollary is unaudited).** The tracking interval holds at every prefix: $(1+\epsilon_N)^{-1}\le\kappa_p\rho_N\le1+\epsilon_N$ with $\epsilon_N=2D_p\sqrt{D_p^2+1}/N$, for every $N\ge1$. So the horizon need not be $4T$. If $D_p^2$ stays bounded, the root statement is needed only at fixed depth, where a proof draft exists. The [route selection of 2026-12-08](claude-fable-route-selection-2026-12-08.md) takes this as the chain to work on.

**Controls.** (Tail) is false on reversed square orders and passes numerically on reversed primes and on ordinary squares ([convergence rules](../coordination/drafts/round-296-convergence-rules.md)). Abstract matrices with the kernel, square, sign ranks and entry cap of $K$ keep a critical hinge (R309), so those four properties alone cannot give (Tail).

## 4. The half (U)

**No reduction of (U) at the sharp constant is on record other than the two-sided statements of sections 2 and 3.** The site lists it as "still needs an argument". All work since R322 on the plus side aims at the weaker milestone

- **(G)** $\limsup_p\vartheta_+/\sqrt p<1$,

a fixed gain over the Hoffman coefficient $1$. The conjecture asks for $1/\sqrt2$. (G) together with (L) would not give the conjecture.

**Dispersion.** For a conjugation-invariant probability $\mu$ on the nontrivial characters of $Q$ let $g(x)=\sum_j\mu_j\operatorname{Re}j(x)$, $d=|D_-|=n/2$,

$$
B(\mu)=\frac1r\sum_{x\in D_-}g(x),\qquad V(\mu)=\frac1r\min_{m\in\mathbb R}\sum_{x\in D_-}|g(x)-m| .
$$

- **(Disp$_e$)** For all large primes, every $\mu$ with $B(\mu)\le-1/2+e$ has $V(\mu)\ge e$.

**Theorem 4.1 (audited, R322 audit section 2).** (Disp$_e$) implies $\vartheta_+<(1-2e)\sqrt p$ for all large primes, hence (G). *Proof.* A plus-feasible row is $f=\sum_jw_jj$ with $w$ a symmetric probability, $f=0$ on $D_-$ and objective $nw_0$. Its off-root law $\mu_j=w_j/(1-w_0)$ has $g\equiv-w_0/(1-w_0)$ on $D_-$, so $V=0$ and $B=-dw_0/(r(1-w_0))$. By (Disp$_e$), $B>-1/2+e$, which rearranges to $nw_0<(1-2e)r$. [R322 audit](gpt-independent-audit-new-route-review-322.md)

**Synthesis remark (unaudited).** The argument reverses: a strip law with $V=0$ has $g\equiv m<0$ on $D_-$ and yields the feasible row with $w_0=-m/(1-m)$. So "no strip law has $V=0$" is exactly a fixed gain, a restatement. The content of (Disp$_e$) is the quantitative margin $V\ge e$, which is stronger than (G) and is what makes a bounded-coefficient dual row.

**Structured half.**

- **U(c)** For all large primes the top eigenvalue of $M_p=(\chi(x-y)/\sqrt p)_{x\ne y\in D_+}$, where $D_+$ is the set of section 1, the common neighbourhood of $0$ and $1$ in the Paley graph, is at most $1-c$.

**Theorem 4.2 (audited with corrections, R324 audit 1.7, statement B').** If U(c) holds, then for each $K\ge1$ there are $e(K,c)>0$, of order $c^3/K$, and $p_1$ such that every strip law at a prime $p\ge p_1$ with effective support $1/\sum_j\mu_j^2\le K\sqrt p$ has $V\ge e(K,c)$. [R324 audit](claude-independent-audit-dispersion-proof-route-324.md#1-the-reductions)

**Equivalent forms of U(c) (audited, R325).** (i) the same bound on the complement of the all-ones vector; (ii) $\limsup\lambda_{\max}(M_p-J/\sqrt p)<1$, a non-sharp form of the minimum-eigenvalue half of Kunisky's Conjecture 1.9 at $a=2$, which implies U(c) for every $c<0.01148$; (iii) a uniform lower bound on the least singular value $\sigma$ of the minor of the unitary Fourier matrix of order $p$ with rows the nonsquares and $0$ and columns $D_+$: $\sigma^2\le1-\lambda_{\max}(M_p)\le2\sigma^2$. At each prime $\lambda_{\max}(M_p)<1$ by Chebotarev and Tao, with no rate. [R325 report](claude-a2-spectral-edge-325.md) · [R325 audit](claude-independent-audit-a2-spectral-edge-325.md)

**Consequences of U(c), none known to be necessary for (G).** U(c) implies the robust near-clique bound RNC (sets with at most $\epsilon_0|A|^2$ bad ordered pairs have $|A|\le(1-c_0)\sqrt p$; R324 audit 1.9), and RNC contains M1 (bad graph of maximum degree one). RNC is proved for additive energy at least $|A|^3/K$ (Theorem S, from Chang and Balog-Szemeredi-Gowers) and, over every field, for energy at most $(3-\delta)|A|^2$ (Proposition A). The window between is open. M1 is open: the best bound on record is the second-moment bound $n\le\sqrt p+3$, and the tolerant Stepanov scheme of R327 gives only $n<\sqrt{2p-2}+4$. The subgroup case holds conditionally on the note R20, which has no acceptance record. [R326 audit](claude-independent-audit-robust-near-clique-326.md) · [R327 report](claude-matching-near-clique-327.md) · [R328 review](claude-route-select-328.md)

**Diffuse half.** For laws with effective support far above $\sqrt p$ there is no reduction. A necessary condition for (Disp$_e$) is an order-one variance bound $\sum_{D_-}(g-\bar g)^2\ge4e^2$ on every strip law (R324 audit, section 4). The numerical minimizers at primes are of this diffuse kind: effective support 0.1 n to 0.2 n. Proposition P (R328, audited) is a field-general inequality around the least-norm strip law and is vacuous on those minimizers.

## 5. The open hypotheses side by side

"Needed", "known" and "seen" are for the quantity in the second column. "Seen" entries are binary64 unless stated; none is evidence about the limit.

| Hypothesis | Quantity | Needed | Known (proved) | Seen | Square control | Pays |
|---|---|---|---|---|---|---|
| Fixed point (2.1) | $v^*_0$ as $p\to\infty$, then $\tau\downarrow0$ | $\to0$ | $\to0$ at fixed depth and fixed $\tau$ (proof draft) | normalized $\vartheta_+$ in $[1.00077,1.00088]$ at $p=1000033$ (interval certified) | fails on ordinary squares | the conjecture |
| (S) spread | $D_p^2$ | $o(n^{1/6})$ for (Tail); $o(n^{1/3})$ for tracking | $4-o(1)\le D_p^2\le2\sqrt p$ | at most 6.03 on all 1372 primes to 25000 | of order $\sqrt q$ on the subfield optimal row; the minimum over the optimal face is not settled | (Tail); tracking |
| Cold energy | $\lVert z^0_{4T}\rVert^2$ | $o(\sqrt T)$ | $\le(4+o(1))T$ (R298) | 5.653 to 5.657 near $10^7$ | hinge of critical size on reversed squares (finite readings) | (Tail) |
| (Mark) | $\rho_b$ | $\liminf\ge1$ | $\ge1/\sqrt2-O(n^{-1/6})$ | $\kappa_p\rho_b$ within 0.006 of one up to $10^4$ | not recorded here | (L), with (Tail) |
| (Disp$_e$) | $\min V$ on the strip | $\ge e$ | proved on coset-packet mixtures (R322) | about 0.48 at $e=.01$, 0.165 at $e=.05$, to 32009 | exactly 0 on ordinary squares | (G) only |
| U(c) | $\lambda_{\max}(M_p)$ | $\le1-c$ | $<1$, no rate | 0.863 to 0.875 for $4001\le p\le512009$ | $\to1$ on ordinary squares | structured half of (Disp) |

Sources for the "seen" column: [smoothing certificates](../docs/RESEARCH.md), [R220 census](gpt-optimal-pair-spread-census-220.md), [R219 checkpoint](../coordination/checkpoints/round-219.md), [R323 report](gpt-unrestricted-dispersion-control-323.md), [R324 control table](claude-independent-audit-dispersion-proof-route-324.md).

## 6. Proved results that a proof can use

All audited by an independent agent unless marked; none has human review.

- **Prime-specific and quantitative (false on squares).** Short quadratic images: $\lVert(\chi(t-s)\chi(t+s))_{s,t\le C\sqrt p}\rVert=O(p^{1/2-1/224+o(1)})$ (R214). Progression compression: $\lVert1_I(\chi(x-y)/\sqrt p)1_I\rVert\ll p^{-1/168}\log p$ for every additive progression $I$ of length at most $p^{2/3}$ (R331 audit, Proposition 1). Within-set gap for one near-critical coset packet (R20 section 3; no acceptance record of its own). Mod-$p$ reduction of Jacobi sums bounding cold bulk flux at low degree (R317).
- **Prime-specific, qualitative.** $\lambda_{\max}(T_X)<1$ for $|X|\le(p+1)/2$ (R325 Theorem D). The ambient theta optimizer is unique (R331 audit, route 2). Strict Hoffman inequality $\vartheta_+<H_p$ for $p\ge13$ (R200).
- **Field-general.** Theorems A to C of R325 (the all-ones direction never creates an outlier; $\limsup\lambda_{\max}\le\Phi(\limsup\mu)$). Proposition A of R326. Proposition P of R328. Theorem 3.1 and the tracking statement. The distance identity and $\lVert z^0_{4T}\rVert^2\le4\mathcal E_p(8T)$ (R220). The prefix comparison of R308. Fixed-depth vanishing of the marked coordinate (proof draft, see section 2).
- **Structured classes.** Theorem S of R326. Structured cliques (R209, R210). Coset-packet exclusion (R322).

## 7. Proved barriers

The thirteen filters of the [R332 audit, section 3](claude-route-status-audit-332.md#3-proved-barriers-as-filters-for-future-proposals) are the reference. The ones that bear on the hypotheses above:

- Fixed-complexity rows and duals stop at the Hoffman benchmark; a certificate must have complexity growing with $p$ (R199 and earlier passes).
- Trace and moment proofs of U(c) with term bounds valid over all finite fields cannot work, and need degree at least $\log|D_+|/\log4$ (R325 Proposition E).
- Hanson-Petridis on subsets of a near-clique, and any Stepanov scheme linear in the character values with vanishing character-free part, pay the full multiplicity for each exceptional point (R326, R327).
- Exact-shape clique conclusions do not lift to theta (R195).
- The four structural properties of $K$ alone do not give (Tail) (R309).

## 8. Reading of the skeleton for the proof effort

**Synthesis remarks (unaudited). These are this session's assessment and should be checked before use.**

1. **The two lines reviewed in R328 to R331 do not add up to the conjecture.** One aims at (L) at the sharp constant through (Tail) and (Mark). The other aims at (G), a non-sharp form of (U). If both succeeded in full, (U) at the sharp constant would still be open. The only statements on record that reach (U) at the sharp constant are two-sided: the fixed point of section 2 and the tracking statement of section 3.

2. **(L) is not subject to the square control.** It holds on squares. The R332 audit records this as a correction. The first-gate program for (L) was filtered by the reversed-square control, which is the mirror problem, not (L) itself. An argument for (L) may use the orientation and be valid over every field.

3. **(U) is the mirror of (L).** Exchanging $D_+$ and $D_-$ turns (L) into (U). The mirror of Theorem 3.1 would read: a tail estimate for $R_-$ together with $\limsup\rho_b\le1$ gives (U), and the mirror pairing, $n^{-1/2}\sum_{i\ne0}L_-(i)\bar A_+(i)\ge g-L_-(0)/\sqrt n-o(1)$, would give $\limsup\rho_b\le1$ by the same identity. I have not found this written or audited in the record; it should be derived and checked before it is relied on. The mirrored tail must fail on ordinary squares, so the prime input sits there.

4. **Spread has the largest margin and pays on both sides.** $D_p^2$ is needed at $o(n^{1/3})$ for tracking, is known at $2\sqrt p$, and is seen below 6.1. A power saving $D_p^2\le n^{1/2-\delta}$ with any $\delta>1/6$ would reduce the whole conjecture to $\rho_b\to1$. It is a statement about exact optimizers (exact support, exact positivity), where exact methods are admissible, unlike RNC. R219 and R220 record that no prime-field input was found that reaches it. Approximate pairs with small duality gap also suffice (R220 audit, section E).

5. **Every quantitative prime-specific tool on record is of Burgess type or acts on exact structure.** The table of section 5 shows what each open hypothesis would need from such a tool. None of the hypotheses is currently matched to a tool.
