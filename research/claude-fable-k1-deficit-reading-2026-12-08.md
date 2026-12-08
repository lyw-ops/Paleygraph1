# Addendum to the route selection of 2026-12-08: first reading of test K1

**Author.** Claude Code session 7428201f-a4d0-4ec1-850e-c745db3323f7 (Claude Fable 5.2), 2026-12-08, about 22:30 +08:00. Not the dispatcher.

**Status.** Agent note, unaudited. Finite binary64 evidence from saved R219 orbits plus one short derivation. Nothing here is evidence about a limit, and nothing is dispatched. The [route selection note](claude-fable-route-selection-2026-12-08.md) and the [skeleton](conjecture-26-conditional-theorems.md) are bound by hash in the R335 inflight record, so they are left unchanged and this is a separate file.

**User instruction (English rendering; original Chinese words in this session).** After the first question was handed to the dispatcher: "continue".

## 1. Where the selected chain stands

The dispatcher ran the first question as R335. The [worker report](claude-conjecture-26-reduction-335.md) says the reduction is a theorem in a sharper one-sided form, that the fixed-depth root statement holds for the cold orbit given the package reviewed in R197, and that the chain closes exactly when the spread is bounded on the larger-theta side. Its independent audit was still running when this was written; the report is a proof attempt until then.

**Correction to my selection note.** The worker found that the reduction to one open hypothesis is already on record in the quadratic-path language: pass 9 states the criterion and pass 13 proves the fixed-width convergence, and the R332 table carries the remaining obligation as row C5. My note said I had not found it and listed this as unchecked. So the selection picks the C5 line; what the orbit form adds is the one-sided inequality, approximate rows, and that the first-tail program is not needed. The open hypothesis is unchanged: a bounded norm of a near-optimal row on the larger-theta side.

## 2. Test K1 on saved orbits

K1 asks whether the per-step mass deficits $1-g_t^2$ of the cold orbit are summable in the limit of large field order at fixed $t$. A non-summable limit would make bounded spread false. Source: [R219 step file](paley-219-mass-trajectory-steps.csv), 20 primes from 1009 to 10000189 run to $16T$, with 5 prime squares in both orientations and 10 Walsh rows. Replay: [script](claude-fable-k1-deficit-reading-2026-12-08.py).

**Primes: the reading is consistent with a summable limit.**

- At fixed $t$ the deficit settles as $p$ grows. At the four primes near $10^7$: $0.2458$ to $0.2460$ at $t=4$, $0.0739$ to $0.0740$ at $t=8$, $0.0105$ to $0.0107$ at $t=16$, $0.00105$ to $0.00116$ at $t=32$.
- The cumulative deficit to $16T$ is $3.7109$ to $3.7128$ at the four primes near $10^7$ and $3.704$ to $3.716$ at the four near $10^6$, while $16T$ grows from 1280 to 2736.
- Dyadic block sums at $p=10000121$: $0.287$, $0.0616$, $0.0157$, $0.0051$, $0.0015$ on $[8,16)$ to $[128,256)$, a factor of about $0.25$ to $0.3$ per octave, so a tail of roughly $t^{-1.7}$. All terms are positive up to $t=128$; beyond 256 the terms change sign and the blocks are below $6\cdot10^{-4}$ in absolute sum.

So K1 does not kill the route on this evidence. It is not a proof of summability: that needs the limit recursion, and the record has no rate.

**Prime squares: linear growth at the predicted rate.** On squares the deficit agrees with the primes up to $t$ of about 16, has a minimum near $t=32$ and then grows linearly in $t$. The ratio (deficit at $t$) times $r/t$ is $0.1655$ and $0.1678$ at $t=128$ for $r=997$ and $3163$, and $0.1595$, $0.1667$ at $t=512$. Both orientations give the same deficits, as they must (reversal is a sign on the orbit).

*Derivation of the rate (this session, unaudited).* For a plus-cone row $u$ of mass $\sqrt n$, the summed drift identity gives $\langle z_N,u-Ju\rangle=\sum_{t<N}(\langle A_{-,t},u\rangle-g_t)\ge N(u(0)\bar\rho_N-\bar g_N)$, hence $\lVert z_N\rVert^2\ge N^2(u(0)\bar\rho_N-\bar g_N)_+^2/\lVert u-Ju\rVert^2$. For the subfield row, $u(0)\to\sqrt2$ and $\lVert u-Ju\rVert^2=r-2$. While the root is still near balance this is $\lVert z_N\rVert^2\gtrsim(\sqrt2-1)^2N^2/r$, and with $\sum_{t<N}(1-g_t^2)\ge\lVert z_N\rVert^2/2$ a saturated orbit has per-step deficit about $(\sqrt2-1)^2t/r=0.1716\,t/r$. The measured $0.166$ to $0.168$ says the orbit on squares moves almost exactly along the subfield direction from the start.

## 3. What this says about the open hypothesis

1. The deficit at fixed $t$ is the same on primes and squares to leading order, as the field-general fixed-depth statement requires. The difference is a term of size $t/\sqrt q$: the size of a square-root error term, multiplied by the depth.
2. On squares that term has coefficient about $(\sqrt2-1)^2$. At $p$ near $10^7$ and $t=2048$ the prime deficit is below $3\cdot10^{-7}$ in absolute value, against $0.10$ on the square of the same size. So the prime coefficient is at most about $10^{-7}$ of the square one in this sample.
3. By the same inequality, any cone row with root $1+\epsilon$ and squared bulk norm $B$ forces a per-step deficit of about $\epsilon^2t/B$ until $t$ is of order $B/\epsilon$. Bounded spread at primes is therefore the statement that no such forcing exists at any scale: no row with root above one whose norm is small enough to be felt. This is the open hypothesis in a third form. It does not name a tool.

## 4. Not checked

- The step file was read as saved; I did not rerun the orbits. The R219 audit replayed them at the time.
- The limit recursion itself. Summability in the limit model is open.
- Ordinary versus reversed labelling of the square rows in the step file beyond the observation that the two sides carry identical deficits.
- The R335 audit result, which was not available.
