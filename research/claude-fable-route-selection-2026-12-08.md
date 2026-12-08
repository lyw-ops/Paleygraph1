# Route selection after R332 by a Claude Fable session

**Author.** Claude Code session 7428201f-a4d0-4ec1-850e-c745db3323f7 (Claude Fable 5.2), 2026-12-08. This session is not the dispatcher.

**Status.** Agent review, unaudited. Not an acceptance record, not a coordinator record, not human acceptance and not mathematical certification. It dispatches nothing and exports no mission. `coordination/user-hold.json` is in force; any round that follows goes through the authorized dispatcher or a new authorization from the user.

**User instruction (English rendering; the original Chinese words are in this session).** "Proving the theorem has priority; route selection need not be left to GPT only, Fable may do it." Then, as a button choice: "Start the route selection."

**Base.** The skeleton [Conjecture 26: what a proof still needs](conjecture-26-conditional-theorems.md), the [R332 route status audit](claude-route-status-audit-332.md) with its [independent audit](claude-independent-audit-route-status-332.md), and the sources linked below. Notation is that of the skeleton: $n=(p-1)/2$, $\kappa_p=\vartheta_-/\sqrt n$, $K$ the Jacobi reflection, cold orbit $z_0=0$, $z_{t+1}=\tfrac12(z_t+K\Phi(z_t))$ at zero floor with root weight one, $\rho_N$ the mean of the root activation $A_{+,t}(0)$ over $0\le t<N$, and $D_p^2=\sum_{a\ne1}(F_+(a)^2+F_-(a)^2)$ minimized over even theta-optimal pairs.

## 1. Verdict

1. **Selected route: bounded spread.** The conjecture follows from one open hypothesis about exact optimizers, **(BS)** $\limsup_pD_p^2<\infty$, together with the fixed-depth root statement **(FD)**, which is a finishing job for an existing draft and needs no prime-specific input. Section 2 gives the chain. Its main link is already audited (R220).
2. **What this changes.** The horizon in the audited tracking interval is free. The record fixed it at $4T$, $T=\lceil n^{1/3}\rceil$, and so carried a second open hypothesis, the root statement at depth growing with $p$ ((Mark), U2, C9, the Jacobi pairing), and the whole first-tail program (C20 to C23). With the horizon fixed and (BS), none of these is on the critical path.
3. **Where the prime input must sit.** (FD) is field-general. (BS) fails on square orders, as it must. So the square control (filter 1 of R332) applies to (BS) and to nothing else on this chain.
4. **No tool is named for (BS).** R219 and R220 looked for a prime-field input for the weaker (S) and found none. This selection does not supply one. It reduces the number of open hypotheses on a complete chain from two or more to one, and it gives two cheap tests that can kill the route (section 4).
5. **Calibration.** (U) gives $\omega(P_p)\le1+\vartheta_+\le(1+o(1))\sqrt{p/2}$, the Hanson-Petridis constant. Any proof of the conjecture therefore contains a proof of that clique bound which does not use the polynomial method in its known form. I know of no such proof in the literature. My estimate that a focused campaign proves (BS) is low. I still judge it the best target on record, for the reasons in section 3.

## 2. The chain

**Step 1 (audited, R220 audit section B, corollaries 3.3 to 3.6).** For every prime, every exact optimal pair of norm $D$ and every $N\ge1$,

$$
(1+\epsilon_N)^{-1}\le\kappa_p\rho_N\le1+\epsilon_N,\qquad \epsilon_N=\frac{2D\sqrt{D^2+1}}N ,
$$

and the same argument gives $2D^2/N$. The proof sums the two cone drift identities against the optimal rows and uses the energy bound and $\lVert z_N\rVert\le2D$. It holds for any real symmetric reflection with the constant kernel, so on every field and both orientations. The audit rebuilt every prefix $\rho_N$, $1\le N\le4T$, on all 1381 numerical LP primaries; the largest observed ratio of the error to $\epsilon_N$ was 0.200. [R220 audit B](gpt-isolated-audit-220.md#b-proof-report) · [R220 audit D](gpt-isolated-audit-220.md#d-cross-tests-and-proof-program-replays)

**Step 2, (FD) (open as stated; a draft exists for the positive floor).** For each fixed $N$, $\rho_N\to1$ as $p\to\infty$. The [iteration-parity draft](iteration-parity.md) proves the corresponding statement for every fixed smoothing weight $\tau>0$ and every fixed number of Picard updates, by the scalar $-I$ in the convolution group of negative-type objects; R197 holds an agent review of its convolution argument, accepted with corrections. The cold orbit differs in three ways: zero floor (so $\Phi=\lvert\cdot\rvert$ on the bulk), the averaged update, and the root weight. I expect the same parity argument to apply after an even polynomial approximation of $\lvert\cdot\rvert$ in normalized $\ell_2$, using that the update is nonexpansive and that $\lvert(Kv)(0)\rvert\le\sqrt{p/n}$ times the root mean square of $v$. This is not written or checked.

**Corollary (unaudited, this session).** If $D_p^2=o(N_p)$ and $\rho_{N_p}\to1$ for some sequence of horizons $N_p$, then $\kappa_p\to1$, which is Conjecture 26. In particular (BS) and (FD) give the conjecture: for fixed $N$, $\limsup_p\lvert\kappa_p-1\rvert\le2C/N+o(1)$ with $C=\limsup D_p^2$, and $N$ is arbitrary.

I did not find this corollary with a free horizon in the files I read. The R219 audit, section E.4, states it at $b=4T$ with $\rho_b\to1$ as a further hypothesis. If it is on record elsewhere, this note adds only the selection.

**One-sided form (unaudited, this session; to be checked before use).** Summing the minus-cone drift against a minus-optimal row $v$ normalized to mean $1/\sqrt n$, and using only $A_+\ge0$, $v\ge0$, $Jz_N=0$, $\lVert v-Jv\rVert^2=D_-^2:=\sum_{a\ne1}F_-(a)^2$ and the zero-floor energy bound $\lVert z_N\rVert^2\le2N$, I get $\kappa_p\rho_N\le1+D_-\sqrt{2/N}$. The plus-cone drift with $A_{+,t}(0)A_{-,t}(0)=1$ and Jensen gives $1/(\kappa_p\rho_N)\le1+D_+\sqrt{2/N}$. So (L) needs only a bounded minus-optimal row and (U) only a bounded plus-optimal row, each with (FD).

**Approximate pairs.** R220 corollary 3.3 bounds $\lVert z_N-z'\rVert^2\le x^2+4Ne$ for a cone pair $z'$ of norm $x$ and product gap $e=1-\sqrt\pi$. So exact optimizers are not needed in principle: cone pairs of bounded bulk norm whose root product tends to one should suffice, with the root tracked to the pair's root. I have not written this out.

**What is seen.** $D_p^2\le6.03$ on all 1372 eligible primes to 25000 (R220 census; maximum at 1213). The signed sums $\sum_{t<4T}(1-g_t^2)$ lie between 3.34 and 3.74 on 20 primes from 1009 to about $10^7$ and move by less than 0.001 between $4T$ and $16T$ (R219 checkpoint). All binary64 or numerical LP; none is evidence about the limit. Known: $4-o(1)\le D_p^2\le2\sqrt p$.

## 3. Why this target and not the others

**Controls.** On ordinary squares $q=r^2$ the plus-optimal row found by the subfield has squared norm of order $\sqrt q$, and the R219 audit records the mirror on reversed squares: squared bulk norm about $\sqrt{2n}$, normalized root tending to $\sqrt2$, and $\rho_b\to1$ as a measured premise at $b=4T$. That is consistent with step 1: $\epsilon_N$ is vacuous there until $N$ exceeds order $\sqrt n$. So on the control where the conjecture fails, the root statement still holds at the depths measured and the spread fails. This is the evidence that the arithmetic sits in the spread. The minimum of the norm over the optimal face on squares is not settled (skeleton, section 5).

**Margin and type.** (BS) concerns exact optimizers: exact support, exact positivity, exact complementarity. Exact methods are admissible there, unlike for U(c), RNC or M1, where exceptions are part of the statement and the Stepanov schemes are barred (B4, B5). The hypothesis can also be weakened continuously: $D_p^2=o(N_p)$ for any horizon at which the root statement can be proved. An explicit-rate version of (FD) would turn every gain in depth into a weaker spread hypothesis.

**A dynamical form with no optimizer in it.** The cold orbit converges to an optimal pair, the map is an averaged nonexpansive map, and the zero-floor identity is $\lVert z_N\rVert^2=2\sum_{t<N}(1-g_t^2)-\sum_{t<N}\lVert\delta_t\rVert^2$. So $D_p^2\le\sup_N2\sum_{t<N}(1-g_t^2)$, and conversely (BS) gives $\sum_{t<N}(1-g_t^2)\le\tfrac52D_p^2$ for all $N$, from $\lVert z_N\rVert\le2D$ and $\sum_t\lVert\delta_t\rVert^2\le D^2$ (unaudited; the second bound is the standard one for averaged maps). Up to the constant, (BS) says that the cumulative mass deficit of the cold orbit stays bounded. On squares it does not: the orbit leaves the bulk state on a time scale of order $\sqrt n$. In this form the conjecture at primes is the statement that nothing happens after bounded time.

## 4. Tests that can kill the route

- **K1, summability in the limit model.** For fixed $t$ the deficit $1-g_t^2$ has a field-general limit $m_t$ (the same fixed-depth machinery as (FD), applied to an even statistic). By the bound above, (BS) forces $\sup_N\sum_{t<N}m_t<\infty$. If the limit recursion has a non-summable deficit, (BS) is false as stated and $D_p^2$ must grow; the route would then need the weaker form with a growing horizon. This test contains no arithmetic.
- **K2, the census.** A prime with $D_p^2$ far above the recorded range, or a family along which the least pair norm grows, refutes (BS). The R219 note stands: ladders cannot see a sparse exceptional family of primes.

## 5. Candidates examined and not selected

So that they are not proposed again without new input.

| Candidate | Outcome | Reason |
|---|---|---|
| Mirror of Theorem 3.1 for (U) (skeleton, remark 8.3) | Superseded | The two-sided interval of step 1 already gives the sharp-constant statement for both halves. No mirrored tail is needed. |
| (Mark) at depth $4T$ as a field-general theorem (U2, C9) | Off the critical path | Needed only if the spread is known no better than $o(n^{1/3})$. No technique reaches depth growing like a power of $n$. |
| Fixed libraries of polynomial rows, limit in $p$ first | Not selected | [Pass 23](mixed-shape-witness-23.md) gives a conditional cap at $1/\sqrt2$ on the minus side through the sparse subfield modes; its certified values (0.764, 0.750, 0.743 at $1.5\cdot10^5$, $10^6$, $4\cdot10^6$) decrease with $p$. If the limiting joint law is invariant under $s\mapsto-s$, the same cap holds on the plus side (my remark, unaudited). The R332 independent audit keeps the mixed library as unclassified. Any certificate must have complexity growing with $p$. |
| Exact zero-floor repair for about $\log n$ layers | Rejected by my own check | The linearized step is the compression of a reflection to a set of density one half. In the free model its spectrum reaches the edge 1, so the energy decays like a power of the depth, not geometrically. Heuristic, not a proof. |
| Hanson-Petridis as a black box | Rejected | Through induced subgraphs it returns only the clique bound. A clique minus a perfect matching of size $m$ gives $\vartheta_+\ge m/2$ only, so M1 is not forced by (U); the skeleton already notes that no consequence of U(c) is known to be necessary for (G). |
| Transfer of mod $p$ information on Jacobi sums (R317 mechanism) | Not selected | On record it reaches only sites of algebraic degree at most $T^{1/5}$; R321 rejected Stickelberger and Frobenius rigidity as inputs on the high branch. I found no way to apply it to real weights. |
| Power-saving spread at a horizon near $\sqrt n$ | Not selected | It would need the root statement at depth near $\sqrt n$ and would have to exclude approximate multiplicative subgroups of size below $\sqrt p$ inside $D_+$, which is below the range of completion methods. |
| The two lines of R328 to R331 (first tail; fixed gain through U(c)) | Unchanged | I agree with the four reviews that neither has a tool. Under this selection the first tail is not needed, and (G) is not on the chain. |

## 6. Questions in order, one per round

For the authorized dispatcher or a new authorization. None is started by this note.

1. **Q1, the reduction as a checked theorem.** Prove (FD) for the cold orbit at zero floor on every field of order $1$ mod $4$ and both orientations, and state the corollary of section 2 with exact quantifiers, including the one-sided form. Decidable: a proof, or a located gap in the transfer from the positive-floor draft. Prediction at the four controls: step 1 and (FD) hold on all four; the bounded-norm premise holds only where the sharp constant holds. No prime-specific step is expected or wanted here. Payoff: one open hypothesis on a complete, audited chain. A refutation of (FD) at zero floor would return the route to the positive-floor fixed point and its norm.
2. **Q2, test K1.** Decide whether the limit deficits $m_t$ are summable. Decidable in the limit model; a first reading can come from saved orbits.
3. **Q3, the first attack on (BS).** To be chosen after Q1 and Q2. The statement to attack is bounded cumulative mass deficit of the cold orbit, or bounded norm of a near-optimal cone pair. It must fail on squares through the subfield modes and nowhere else, and it should say at which step it uses that the field is prime.

## 7. Not checked

- The audited interval of step 1 was read in the R220 audit, not re-derived line by line; the one-sided form and the deficit bound are my own derivations and are unaudited.
- (FD) at zero floor is an expectation, not a proof.
- Whether the corollary with a free horizon appears in passes 9 to 15 (C5, energy bounds on the actual optimizer at fixed width) or elsewhere in the ledger. I read the R219 and R220 records, the R332 table and the files linked here.
- R333 and R334, which the dispatcher ran while this review was written, were not used. R333 is a source audit of R20; R334 concerns the code-gain route. Neither is on this chain.
