# Round 194 — obstruction inventory by half (U)/(L) and field hypothesis

- **Call ID:** `obstruction-inventory-lu`, round 194. Mission: `coordination/missions/round-194/obstruction-inventory-lu.md` (exported from `coordination/round-193.json`, SHA-256 `4be44a2c…a7e51`).
- **Author:** Claude Fable 5.2, native research session started by the Round 194 coordinator session. Four subagents of the same session swept slices of the archive (§8); their slice files are helper material, not reviewed statements.
- **Status:** agent draft. Read-only audit. It is not an acceptance record, a human review or a mathematical certification, and it proves nothing new. The prime-order target stays open whatever is written below.
- **Hashed sources checked (SHA-256 match the mission):** `research/round-192-acceptance.json` (`25a7b70e…c1041`), `research/round-193-acceptance.json` (`1e3ac2cb…76d6a`), `research/native-claude-ordinary-obligation-map-stocktake-190.md` (`bced35fc…2c8a`), `research/ordinary-marked-frequency-localization-157.md` (`ed758de9…7fee`).
- **Helper files of this call:** `research/paley-194-inventory-extract.py` (dumps the two acceptance fields), `research/paley-194-inventory-failed-paths.txt`, `research/paley-194-inventory-proof-scope.txt`, and the four slice sweeps `research/paley-194-inventory-sweep-{ledger-a,ledger-b,scope-a,scope-b}.md`.

Notation as in `research/fourier.md`: $Q$ the nonzero squares, $n=|Q|$, $s(x)=\chi(1-x)$, $D_\pm=\{s=\pm1\}$, $\theta_+=\vartheta(\overline H)$, $\theta_-=\vartheta(H)$, $\theta_+\theta_-=n$, $\lambda=\widehat s$.

- **(U)** $\theta_+\le(1+o(1))\sqrt n$, equivalently $\theta_-\ge(1-o(1))\sqrt n$.
- **(L)** $\theta_+\ge(1-o(1))\sqrt n$, equivalently $\theta_-\le(1+o(1))\sqrt n$.

---

## 1. How to read the classification

### 1.1 Sign dictionary (which object certifies which half)

The archive never uses the labels (U)/(L). It writes "either sign $\sigma$", "plus/minus spectrum", "larger-theta side", "upper/lower half". The dictionary, read from the sources, is:

| Object in the archive | Certifies | Source |
|---|---|---|
| Feasible **plus** row (support $\{1\}\cup D_+$, $\widehat f\ge0$) with mark $p_0$ | $\theta_+\ge p_0$: **(L)** when $p_0\ge(1-o(1))\sqrt n$ | `research/fourier.md`:5; `research/averaged-mark-35.md` §1 eq. (1) |
| Feasible **minus** row with mark $q_0$ | $\theta_+\le n/q_0$: **(U)** when $q_0\ge(1-o(1))\sqrt n$ | same |
| Bounded norm of the plus stationary spectrum $A_+$ (smoothing route) | "upper half of Conjecture 26" = **(U)** | `research/signed-drift.md`:35 |
| Bounded norm of the minus stationary spectrum $A_-$ | "lower half" = **(L)** | `research/signed-drift.md`:35 |
| Stationary mark $m_q(\tau)\approx\log(\theta_+/\sqrt n)$ | $\limsup m\le0$ is (U), $\liminf m\ge0$ is (L); the archive bounds $|m|$ | `research/smoothing.md`:11–13; `research/astra-branch-41.md`:3 |
| "Supercritical row of sign $\sigma$" (normalized mark $\ge1+\delta$) | a counterexample to (U) if $\sigma=+$, to (L) if $\sigma=-$ | `research/critical-shell-44.md`; `research/astra-odd-49.md` |
| R148–R193 "hypothetical ordinary gap on sign $\sigma$", witness phase $\rho=-\sigma$ | $\rho=+1$ (frequencies with $\lambda\approx+\sqrt q$) is the **(U)**-side branch; $\rho=-1$ is the **(L)**-side branch | `research/ordinary-averaged-repair-dual-149.md`:3, 61–69; `research/ordinary-marked-frequency-localization-157.md`:3, 47 |

At square order $q=r^2$: $\theta_+=r-1$, $\theta_-=(r+1)/2$ (`research/square-order-control.md`:9). So (U) is false there and (L) is true there with a factor $\sqrt2$ to spare. Seen from the minus LP the same fact reads "the minus optimum is the constant row, at the trivial floor $\sqrt{n/2}$". Square-order statements about the minus side (for example an infeasible minus mark) are therefore still failures of **(U)**, not of (L).

### 1.2 Codes used in the "half" column

- **U** — the control or cap bears on (U) only: either the record is a field or model in which (U) fails, or it limits only minus rows / upper bounds for $\theta_+$ / the plus stationary spectrum.
- **L** — the same for (L).
- **U+L (sign-blind)** — a method cap whose statement or argument is the same for either sign $\sigma$. It blocks the corresponding method for both halves. It is not a counterexample to either half.
- **2-sided/U** — a method that would give both halves at once (it bounds $|m|$, or needs both rows together) and is blocked field-generally by a control in which only (U) fails. The control says nothing against (L); the method as written just cannot isolate (L).
- **neither** — delimits a criterion or an inference without blocking either half.
- **unclear** — not determined from the sources read; the reason is given.

### 1.3 Codes used in the "field hypothesis" column

This column records what the **argument uses**, not where it was run.

- **none** — valid for every finite field with $q\equiv1\pmod4$ (Weil, Katz, Jacobi-sum identities, compact-group laws), or a statement about an abstract (non-field) model.
- **square-order statement** — an exact or finite statement about $\mathbb F_{r^2}$. These are the field-general controls themselves.
- **prime (input)** — uses an input available only at prime order; the input is named.
- **prime data** — a finite computation at listed primes; it uses no asymptotic input at all.

No accepted record uses "non-squareness without primality" as a hypothesis. See §6.2.

### 1.4 Provenance marks

"(read)" means I read the cited note for that row. "(ledger)" means the row is classified from the ledger or acceptance text only. Rows from the subagent slices carry the slice name; §8 lists the rows I re-read at source.

---

## 2. Classification table, Rounds 1–49 (ledger route table and narrative)

Source for every row: `research/ledger.md` at the given line, plus the linked note. Line numbers are those of the ledger file as swept (434,325 bytes).

### 2.1 Caps on explicit witness families (constructive routes to either half)

| # | Obstruction or cap, with its own hypotheses | Source | Half | Field hypothesis used | Type |
|---|---|---|---|---|---|
| W1 | Two-parameter rows $\delta_1+p^{-1/2}1_{D_\sigma}(a+b\chi(1+x))$, coefficients depending arbitrarily on $p$: the maximum divided by $\sqrt n$ tends to $1/\sqrt2$, "for either sign". Extends to the added triangle-weighted column. | ledger:12; `research/fourier.md`:7–47 (read); `research/parallel-witness-6.md` (ledger) | U+L (sign-blind) | none in the argument: Katz Thm 9.5 Gauss-sum equidistribution and the Jacobi bound; stated through primes | exact asymptotic cap on a family |
| W2 | Degree-eight Chebyshev basis with opposite-point feature at $p=200009$: $0.71484\sqrt n$ and $0.71434\sqrt n$ on the two sides; "no asymptotic bound on that larger family". | ledger:12; `data/witnesses.csv` | U+L | prime data | finite computation |
| W3 | "For both signs and every fixed degree $M\ge2$" the full fixed-degree path plus opposite-point family has leading constant $1/\sqrt2$; the Potechin–Xu noncommutative moment estimates do not transfer. "The same fixed-word limits hold on prime-square orders. These tests do not distinguish the prime and square endpoint problems." | ledger:211; `research/parallel-graph-shapes-23.md`:51 (read in part) | U+L | none (uniform Jacobi and Mellin bounds) | exact cap on a family |
| W4 | Mixed-shape columns: fitted lower bounds above $0.7439\sqrt n$ on both sides at $p=4000037$; an asymptotic gain is unproved. | ledger:211; `research/mixed-shape-witness-23.md` (ledger) | U+L | prime data | finite computation |
| W5 | One projected scalar correction $Y^0+L\,g(X_q)$ of the Jacobi field ($q\equiv1\bmod4$, $P=P_{-\sigma}$): a positive macroscopic negative-part floor for every continuous $g$, uniformly on compact families, when $\mu<a\sqrt2$. Growing-degree functions without compactness are outside it. | ledger:119, 215; `research/scalar-seed-25.md`:5, 28 (read in part) | U+L | none (compact symplectic joint law; the note is written for $q$) | exact cap on a family |
| W6 | Positive mixtures of fixed-width reciprocal seeds with widths in a compact subinterval: affine projection cost $\Omega(\sqrt n)$ even with positive mean slack. Projection cost alone does not lower-bound the negative part. | ledger:120; `research/astra-seed-25.md` (ledger) | U+L (side not checked) | unclear from ledger; the fixed-width limits it uses are field-general (ledger:90) | method cap |
| W7 | First nonscalar nested affine family $L(x^2)+L(xy)$, field-dependent coefficients, "for either sign": the normalized feasible mark is capped at $\mu/\sqrt2$; the marked product of a pair has limsup $\le1/2$. | ledger:157, 267; `research/astra-signed-repair-35.md`:241, 309 (read in part) | U+L | none (the Round 32 joint law is common to primes and squares, ledger:144) | exact cap on a family |
| W8 | Averaged proposals at shallow depth: at $\tau=1/5,T=1$ one pinned reflection leaves a positive fraction of negative bulk entries "on both sides" at all large primes; at $T=2$, $0<\tau\le1/10$ the limiting scaled mean is below $0.998$, which excludes every **simultaneous** completion with the original means and marks. "These restrictions hold also on eligible square orders." | ledger:293; `research/astra-prime-repair-38.md`:18, 67, 86 (read in part) | U+L; the $T=2$ statement is about the pair, not one row | none | exact (Arb-checked integral) |
| W9 | Inside the proved growing-depth window a successful vanishing-floor schedule with $T_p\ge2$ needs $\liminf T_p\tau_p\ge0.01215\ldots$; includes decreasing nonnegative weights. | ledger:295; `research/vanishing-floor-38.md` (ledger) | U+L | none (first two arithmetic means; square scope as W8) | exact necessary condition |
| W10 | Two pinned reflections at $\tau=7/50,T=1$ fail on a positive fraction of both rows at all large primes. With threshold $1/2000$ "at least one side succeeds after $O(n)$ reflections… The two sides need not share this guarantee." At $T\gg\sqrt n$ completion costs $O(\sqrt n/T)$ in mean, outside the arithmetic mark window. | ledger:301; `research/astra-positive-39.md` (ledger) | U+L | unclear (ledger only); no prime-only input is named | exact cap on a construction |
| W11 | The sufficient RMS mean allowance of Round 39 "diverges in both signs" inside the short marked window; "these bounds apply to eligible squares as well". | ledger:309; `research/astra-completion-40.md` (ledger) | U+L | none | exact cap on a sufficient condition |
| W12 | Positivity horizons for averaged rows ($O_\tau(n^{3/2})$, $O_\tau(n^{5/4})$, $O_\tau(n)$) "hold on squares too" and exceed the simultaneous marked window; the preserved marks are not proved to approach one there. | ledger:162, 275, 285–287; `research/astra-averaged-positive-36.md`, `research/astra-completion-37.md` (ledger) | U+L | none | method cap (window mismatch) |
| W13 | At large squares with $\tau+1/T<1$ the prescribed averaged **minus** mark exceeds $\theta_-$, so no nonnegative minus completion exists; saved $q=389^2$ input has minus mark $267.60>195=\theta_-$. "This is an obstruction for the prescribed proposals, not for conic feasibility. Any successful completion theorem here needs prime input." Nothing analogous is recorded for the plus row. | ledger:156, 265; `research/averaged-mark-35.md`:17, 180–200 (read) | **U** (minus row only) | square-order statement | exact |
| W14 | A minus completion preserving the original mark on squares needs extra scaled mean of order $1/T$. | ledger:317; `research/astra-repair-41.md`:37 (read in part) | **U** | square-order statement | exact |
| W15 | Saved Fourier input at $p=7340033$, depth 128: one reflection leaves a negative minus coordinate; a second pinned reflection repairs it (Round 37). Not a statement about the exact orbit. | ledger:163, 277, 287; `research/endpoint-stress-36.md` | neither | prime data | finite computation |

### 2.2 The square-order control and what it blocks

| # | Obstruction or cap | Source | Half | Field hypothesis used | Type |
|---|---|---|---|---|---|
| S1 | $q=r^2$: $\theta_+=r-1$, $\theta_-=(r+1)/2$. The fixed-depth inertia argument applies there, so a uniform $\ell_2$ bound for the exact smoothing fixed point fails, and the iterate criterion fails with $\sqrt n\max_{k\ne0}|z^{(T)}_k|\gtrsim T$. | ledger:14; `research/square-order-control.md`:9–25 (read) | **U** (counterexample to (U); (L) holds there) | square-order statement — this is the field-general control | exact |
| S2 | One-sided drift: at square orders the **plus** LP test has $\liminf d_+^{\rm LP}(T)\ge\sqrt{2(1+\tau)}-(1+\tau)>0$ for every fixed $T$, $0<\tau<1$. Recorded data: $d_+=0.334$ against $d_-=0.0029$ at $389^2$, $T=512$. No lower bound is recorded for $d_-$ at squares. | ledger:40; `research/signed-drift.md`:72, 80–87 (read) | **U** | square-order statement (exact) plus finite data | exact + finite |
| S3 | Plus optimum at every odd prime square is unique (subfield spectrum), squared norm $h-1$; the minus optimum has least squared norm $2h/(h+1)$, bounded. "It rules out the possibility that the larger-theta side can choose a dispersed spectrum of bounded norm." | ledger:81; `research/square-endpoint-uniqueness.md`:3, 58 (read in part) | **U** | square-order statement ($+h$ pure Jacobi classification, torus grid, 16 exact rank checks) | exact |
| S4 | Square-order realizations in which a plus-side ("larger-theta side", "positive-side") quantity stays of order one while every fixed-depth or fixed-damping limit vanishes: stationary norm (ledger:26), marked response $2/3$ (33), mixed correlation (35), cap excess (38), bulk log mean (39), interaction $0.557$ at $389^2$ (50), half-angle limits $1/3$, $4/3$, $9/8$ (53, 54, 58, 60), exterior gap collapse (56, 57), positive mode at $193^2$ (59), Krylov tail (62), responses $2/3$, $1/3$ "exact square positive-side limits" (63), cap commutator (64), signed integral (72), variance deficit (75), reciprocal gap at $r\sqrt q=1/4$ (78), larger-side energy $\Omega(\log_2^*q)$ (94), repair cost (96, 97, 101), subfield gain $1-1/h$ (104, 111), tail error (108), pinned defect (109), penalty decay (112), increment energy (123), terminal-source mass linear in depth (135, 138). | ledger lines as listed; notes linked there (ledger; `research/square-order-control.md` and `research/signed-drift.md` read) | **U**, or 2-sided/U where the method needs both signs | square-order statements; several are finite runs at $43^2$, $97^2$, $193^2$, $389^2$ | exact or finite, as stated per row in the ledger |
| S5 | Uniform fixed-depth sup bound: "the square-order obstruction remains in this norm". | ledger:43 | 2-sided/U | square-order statement | method cap |
| S6 | Complex-continuation route (bounds $|m_q|$ by harmonic measure): square fields force failure of extension or polynomial growth (150), polynomially growing phase (158), an accessible marked branch point for $n>e^{100000}$ (161, 273), opposite distance bound (291), envelope violation (303), branch obstruction at the refined tube width (345), Schur/Loewner negative certificates at $7921$ (353), a fixed Chebyshev stencil violating the budget by $>0.04$ and $>0.06$ on all large squares (361, 367). | ledger lines as listed (ledger) | 2-sided/U | square-order statements (some existential, some finite at 121, 7921) | exact or finite |
| S7 | Finite continuation does not separate: prime 17 and square order 25 both continue to the full right half-plane. | ledger:154, 259 | neither | finite (17, 25) | finite computation |
| S8 | Bounds that "also hold at square orders" and so cannot by themselves exclude critical supports: three-point cap (65), four- and six-anchor overlaps (66, 67), complete twisted shift bounds and the "coherent square packet" (76), mixing at fixed $r\sqrt q$ (86), exact missing additive modes of rank $3(\sqrt q-1)$ (99), current identities (102), translated-mask external support (357), filtered support (359). | ledger lines as listed (ledger; `research/parallel-overlap-3.md`:15 read) | **U** (the critical support that exists at squares is the plus one) | none for the bounds; square-order statement for the control | method cap |
| S9 | Square norm-one subgroup realizes the order-two twist and violates the strong $3/2$ moment (114); it realizes the two-point-fibre saturation profile exactly (305). | ledger:114, 305; `research/parallel-crossratio-21.md`, `research/twisted-coset-occupancy-39.md` (ledger) | **unclear** — the twisted rectangle is a step of the two-sided signed-repair route; the square structure is of critical size $\approx\sqrt{n/2}$, not supercritical, and violates neither half by itself. I did not determine which half the twisted branch feeds. | square-order statement | exact |
| S10 | Sparse-mark route: prescribed square-grid placements keep a nonzero limit though the compression tends to zero (22); exact square rectangle with vanishing signed log value and diverging one-cost enclosure (24). "The rectangle uses prescribed locations." | ledger:22, 24; `research/parallel-sparse.md`, `research/parallel-cost-3.md`:3 (read in part) | 2-sided/U (sign of the control not checked) | square-order statement | exact |
| S11 | At one mark over square fields the minus localized dimension is $n/2-o(n)$ ($q=361$: 81; $p=401$: 0). | ledger:20; `research/rank-partitions.md`:112 (read in part) | U (same degeneracy seen from the minus LP; my reading) | square-order statement / finite | finite + exact |
| S12 | At the sampled square width $1/(4\sqrt q)$ "the mean term grows on the plus support and the marked term grows on the minus support". | ledger:91; `research/quadratic-compression.md` (ledger) | U (both LPs are at their extremes at squares; my reading) | finite (squares) | finite computation |
| S13 | Random-circulant transfer: the Gaussian comparison of Chen et al. does not transfer (Jacobi leaf fourth moment $3/2$, first graft $5/8$); "the square stationary norm forces a residual lower bound on bounded-radius trials". | ledger:117, 122, 215; `research/parallel-random-circulant-25.md` (ledger) | U+L for the moment mismatch; U for the square bound | none; square-order statement | method cap |

### 2.3 Constructions at prime order and abstract models

| # | Obstruction or cap | Source | Half | Field hypothesis used | Type |
|---|---|---|---|---|---|
| P1 | An unrestricted compression gap for all sets of size $\le\epsilon n$ fails along primes $p\equiv1\pmod{8\prod_{j\le L}(4^j-1)}$, even on even nonnegative vectors (Fejér kernel on powers of 4). "Changing the sign mask to $-s$ gives the same obstruction for the absolute operator norm." | ledger:15; `research/square-order-control.md`:37–51 (read) | U+L (sign-blind norm; the kernel shown is a plus spectrum) | prime (Dirichlet + quadratic reciprocity pick the primes); see P3 for a version without it | exact |
| P2 | Negative-part route: small endpoint norm, the averaged reciprocal inequality and exact opposite support fail together on a prime Fejér perturbation, also at zero floor. The true finite-time pairing against bounded-degree Fejér tests does reduce to the mean. | ledger:73, 74, 181; `research/negative-pairing.md`:37–60, `research/parallel-negative-8.md`:79 (read in part) | U+L | prime (Dirichlet for $s(4^j)=+1$) plus Weil for the opposite sector | exact |
| P3 | "For either sign and all sufficiently large primes" there is a square $t$ with $s(t^j)=\sigma$ for $1\le j\le\lfloor(\log_2p)/4\rfloor$; the Fejér vectors give unbounded allowed energy with exact reciprocity and vanishing unscaled residual. | ledger:87, 189, 193; `research/quadratic-fourth.md`:75 (read) | U+L | none in the argument (quadratic Weil bound only); stated at primes | exact |
| P4 | Near-optimal positive rows built by a Fejér construction around the actual optimum agree on the mark, all signed direction tests and all wrong-sign occupations in the proved window but differ in collision energy; a collision upper bound cannot follow from those data. | ledger:351; `research/astra-endpoint-45.md` (read in part) | U+L (stated for the larger-theta endpoint) | unclear: "every sufficiently large eligible prime"; the finite witness is $p=101$ | exact + finite |
| P5 | Weights with vanishing maximum atom and one-step gain tending to one exist through primes (Jacobi cap counting), with negligible mass on any bounded number of critical cosets. | ledger:107; `research/parallel-cap-19.md` (ledger) | U+L | unclear (ledger only) | exact |
| P6 | The local top-$\sqrt n$ seminorm has unbounded propagation under coherent reflections "including the actual prime kernels" (Rademacher construction); RMS control loses $n^{1/4}$. The countervectors are arbitrary errors, not iteration errors. | ledger:137, 231; `research/top-tail-transfer-30.md` (ledger) | U+L | none | exact method cap |
| P7 | A mean-zero even exterior of norm $\le1/16$ can focus the marked inverse column on two frequencies "through all large primes and squares". | ledger:51; `research/exterior-column.md` (ledger) | U+L | none | exact |
| P8 | Static nonnegative sources at every large prime with exact forcing, mass and root, vanishing reciprocity defect, diverging norm: approximate reciprocity does not give coercivity. They satisfy the signed-tail criterion and "neither refute the conjecture nor obstruct the signed-tail route". | ledger:130, 221; `research/astra-broad-source-28.md` (ledger) | U+L for coercivity arguments | unclear (ledger only) | exact |
| P9 | Trace replacement in the Schur/HR route loses linearly on the actual source ($Q_0/n\to(1+2\tau)/(4(1+\tau))$); the full weighted projection has norm $\Omega_\tau(n^{1/4})$ on actual weights. | ledger:147, 149, 153, 257 (ledger) | U+L | unclear; uses exact Paley incidence counts | exact method cap |
| P10 | Angular three-coordinate relaxation: best bound approaches $1/r$ when $s^2/r\to\infty$ (95); direct transport charges both reference energies (93); a lowest-window estimate can miss divergence, by an abstract dispersed example (92). | ledger:92, 93, 95 (ledger) | U+L | none / abstract | method caps |
| P11 | Finite prime records that refute a specific monotonicity or sign shortcut: $p=61$ support re-entry (79), $p=97$ positive extension and shared-zero gap (80, 85), $p=401$ instantaneous mass (77), $p=153649$ infeasible positive comparison (106), $p=9413$ negative margins (98), $p=257$ low-layer current (105), prime 173 monodromy (289), primes 113, 173 and square 121 failing explicit real stencils (375). | ledger lines as listed (ledger) | neither (finite) | prime data | finite computation |
| M1 | Abstract cyclic model: cap cardinality bounds alone allow vanishing relative overlaps. | ledger:66; `research/parallel-overlap-3.md` (read in part) | U+L | none (abstract) | model |
| M2 | Abstract positive two-sector family: vanishing discarded energy with nonvanishing root contribution. | ledger:105, 201; `research/astra-low-layer-18.md` (ledger) | U+L | none (abstract) | model |
| M3 | Full additive Paley graph on $\mathbb F_N$: two fixed widths cancel the whole forbidden Gram matrix, so "a general signed-mixture barrier cannot follow from reflection and coherence alone". This limits an obstruction; it blocks neither half. | ledger:125, 217; `research/parallel-extrapolation-26.md`:1–25 (read) | neither | none in the construction ($K^2=I-J$ for the quadratic character); written for prime $N$ | exact model |
| M4 | Alternating linear example with good bulk contraction at half the times and no total decay; "not asserted to be a nonlinear orbit". | ledger:127 | U+L | none (abstract) | model |
| M5 | Functional example with uniform integrability and decaying test norm but nonvanishing pairing; "not a self-consistent Paley stationary orbit". | ledger:132 | U+L | none (abstract) | model |
| M6 | Exact non-Paley stationary model: source UI, zero marker, inverse mass concentrating at zero. "It obstructs UI-only inverse-tightness arguments, not the marked conjecture." | ledger:136, 231; `research/parallel-source-pair-29.md` (ledger) | neither as a control (marker zero); U+L as a cap on UI-only arguments | none (abstract) | exact model |
| M7 | **Coherent counterfamily, $\operatorname{rank}(K-K_{\rm Paley})\le12$**: full uniform entry bound, UI, both exact masses, Paley sector dimensions; a positive fraction ($\approx0.3123$ at $\tau=.05$) of inverse source mass escapes to zero. "The stationary marker here is still exactly zero", $A_0=B_0=1$. Not circulant, operator-norm distance from the seed $\ge\sqrt2-o(1)$; "supplies no counterexample for actual prime Paley stationary points". | ledger:142, 235; `research/parallel-coherent-source-31.md`:1–60 (read in part) | neither as a control (both marks balanced in the model); U+L as a cap on coherence+UI arguments | none for the Walsh version; the Paley-seeded version uses primes $1\bmod8$ | exact model |
| M8 | The counterfamily M7 keeps the $1/4$ cross-projector gap and $O(n^{-1/2})$ squared-kernel mixing; squared-entry mixing alone does not close inverse tightness. | ledger:145, 241; `research/schur-mixing-32.md` (ledger) | as M7 | none | exact |
| M9 | Exactly cyclic reciprocal UI family with linearly growing HR ratio: "rules out a cyclicity-only theorem but lacks Paley coherence; it cannot be combined with the noncirculant coherent counterfamily into a stronger counterexample". | ledger:147, 247; `research/astra-hardtail-33.md` (ledger) | as M7 | none (abstract) | exact model |
| M10 | Balanced circulant on $\mathbb Z_4\times\mathbb Z_{m^2}$: both theta values exactly $\sqrt n$, plus secant limit 2. The secant condition is not necessary under balanced rank, translation symmetry, point cap and reciprocity. The model has a projector entry tending to $-1/2$, unavailable in Paley. | ledger:211; `research/balanced-secant-23.md` (read) | neither (both halves hold in the model) | none (abstract) | exact model |
| M11 | Moment-space reciprocal model: every positive affine first-moment test with exact pointwise reciprocity allows a fixed open interval of cold marks $m$, of **either sign** ($2A\max(|e^m-1|,|e^{-m}-1|)<C$). "It does not obey the full Paley projector equations." | ledger:319; `research/astra-branch-41.md`:54–64 (read) | U+L | none (abstract, arcsine space) | exact model |
| M12 | Exact reciprocal model at $m=\log(57/50)$ meets all earlier affine constraints; the quadratic test family still permits fixed nonzero marks at small floors. | ledger:325; `research/quadratic-mark-42.md`:49 (slice scope-a row 30: the model is symmetric under $(X,Y)\to(-X,-Y)$, $m\to-m$) | U+L | none (abstract) | exact model |
| M13 | Degree-two algebraic models: a bounded branch count gives no uniform hot-to-cold distance (297); prescribed Pick and Loewner node budgets can miss true ramification (361). | ledger:297, 361 (ledger) | 2-sided (complex route) | none (abstract) | model |
| M14 | Abstract reflection-symmetric sign kernels for the order-five pattern attain the norm threshold with all individual points and twists, for either prescribed $\sigma$ and $d(1)$: "tightening the same principal compression alone cannot give an exclusion". "No supercritical prime family or all-primes exclusion is known here." | ledger:385; `research/astra-odd-49.md`:18–35 (read) | U+L ($\sigma=+1$ is a supercritical plus pattern, $\sigma=-1$ a supercritical minus pattern) | none (abstract: random signs and Hoeffding) | model |
| M15 | Jig #7: a linear-in-$p$ obstruction to completing the common-neighbor residual with top eigenvalue $o(p)$ (Legendre-sheaf argument, external). | ledger:118 | unclear (which SDP side the completion certifies is not stated in the ledger) | unclear (external) | exact (external report) |
| M16 | Constant-phase and CM examples: fieldwise purity and finite Legendre signs are insufficient for cross-field matching of later words. | ledger:139; `research/astra-arithmetic-coset-30.md` (ledger) | 2-sided | none | examples |

### 2.4 Where primality has actually been used (Rounds 1–49), and on which side

These are positive results, listed because the mission asks which obstructions depend on primality. In each case the recorded cap is what the prime input does **not** reach.

| # | Prime-only result and its recorded limit | Source | Side it serves | Prime input |
|---|---|---|---|---|
| A1 | No coset of a subgroup of size $\le\sqrt n$ carries more than half the mass of a **plus** spectrum. Leaves general subsets and collections of cosets open. The note states an analogous plateau test for the minus spectrum, not an analogous coset exclusion. | ledger:16; `research/translation.md`:28–37 (read) | (U) | Hanson–Petridis |
| A2 | No exact localized eigenvectors on a prime-order set of size $<\sqrt n$; "quantitative near-unit gaps still require separate estimates". | ledger:20 | both | cyclotomic reduction mod $p$, binomial minor |
| A3 | Overlap $O(p^{-1/20})$ between square-root-scale subgroup indicators in the two bases; in square fields the Möbius conjugation sends the subfield indicator to two subgroups. | ledger:27 | (U) (control is the subfield) | incidence estimate over $\mathbb F_p$ |
| A4 | Bounded-doubling near-unit compressions need bounded critical coset covers; excluded on a density-one set of primes. | ledger:32 | both | Ford's shifted-prime divisor bound |
| A5 | Sign sums on cosets have a gap tending to infinity below $\sqrt p$. | ledger:46 | both | Sanders + Jacobi transform mod $p$ |
| A6 | Three-coset mass gap; phase-margin rectangle test. | ledger:48, 61 | (U) | Hanson–Petridis |
| A7 | Reflected energy excludes bounded coset covers at slack $o((\log p)^{-2})$. | ledger:68 | both | prime shifted-subgroup energy bound |
| A8 | $m(m+1)\ge n$ for every exact feasible spectrum "of either sign" (ledger:333); squares admit the subfield spectrum of size near $n/\sqrt q$. Needs a floor below every fixed power of $p$. | ledger:70, 333 | both | characteristic-$p$ root cancellation, binomial minor |
| A9 | Forbidden-energy lower bounds for rational testers when $n$ has a large prime factor. | ledger:100 | both | cyclotomic resultants; condition on $n$ |
| A10 | Gap for nonalternating coset rectangles; alternating (order-two twisted) rectangles remain. | ledger:110 | both | rich-intersection bound for a shifted subgroup |
| A11 | Twisted subgroup sums: deficit $\Omega((\log\log\log p)^{1/(4+\epsilon)})$ for subgroups of size $\le C\sqrt p$; twists of orders 3, 4, 6. "A constant relative gap and general twists remain open." | ledger:313, 321 | both | modular Jacobi expansion, rational pole mod $p$ |
| A12 | Every supercritical prime row has mass outside every marked subgroup of size $<2n/h_p$. The translated-mask estimate "also holds on squares". | ledger:357; `research/astra-face-46.md`:39, 52 (read in part) | both (stated for a supercritical row; "the doubled clique exclusion uses primality") | Hanson–Petridis |
| A13 | Order-five supercritical pattern: excluded for even $b$ and for $3\mid b$; for the remaining odd $b$ only $\limsup b/\sqrt n\le0.4655$ and quartic residue tests "regardless of $\sigma$". No all-primes exclusion. | ledger:369, 373, 385; `research/astra-coset-48.md`:7, `research/astra-odd-49.md` (read) | both; note that the even-$b$ squaring step "forces $\sigma=+1$" | Hanson–Petridis, quartic reciprocity |


---

## 3. Classification table, Rounds 50–193 (ledger entries, `proof_scope`, `failed_paths_and_open_bounds`)

Rows are merged by thread. The row-level detail (one row per obstruction, with quotes, listing line numbers and confidence) is in the slice files; the "slice" column points to it. "scope-a" = `research/paley-194-inventory-sweep-scope-a.md` (94 rows, Rounds 32–111), "scope-b" = `research/paley-194-inventory-sweep-scope-b.md` (43 rows, Rounds 112–193), "ledger-a" = `research/paley-194-inventory-sweep-ledger-a.md` (102 rows, ledger Rounds 50–108), "ledger-b" = `research/paley-194-inventory-sweep-ledger-b.md` (56 rows, ledger Rounds 109–180). I read `research/paley-194-inventory-failed-paths.txt` (Rounds 87, 89–193) in full myself; it adds no obstruction beyond the rows below and is cited where it has the sharpest sentence. `research/ledger.md` has no entries after Round 180; Rounds 181–193 are covered by the acceptance fields only.

### 3.1 Rounds 50–111

| # | Obstruction or cap, with its own hypotheses | Source (and slice row) | Half | Field hypothesis used | Type |
|---|---|---|---|---|---|
| T1 | Real mark band: positive polynomial updates give only a fixed tolerance ($|m|<.017$ and similar) on real floors from 25 down to $35/8$, and power decay only for $t\ge33/2$; nothing at the cold floor $1/2$. Majorant radius cannot go below $(2+2\sqrt2)^2$ without a changed mixed-product bound. | `round-50`…`round-60-acceptance.json`, ledger:365 (scope-a 44, 49) | 2-sided | none ("through primes and prime squares by their shared older compact law") | method cap |
| T2 | Majorant-escape thread (Rounds 53–72, 83): each successively finer packet majorant for the complex Picard continuation escapes; "a barrier for those majorants only". Round 67 states its identities for "every odd prime power congruent to one mod four". | scope-a 53 | 2-sided | none | method cap |
| T3 | The common physical marked section is proved for large primes **and** prime squares only on warm domains; at squares ramification is forced in $\Re t>1/16$, $|t|\le22$ (Rounds 36, 37, 44, 53). A field-blind continuation therefore stops before the cold end. | scope-a 12, 54 (the "must stop" inference is the slice's, from the two rows together) | 2-sided/U | none for the theorem; square-order statement for the control | scope limit |
| T4 | Relaxations of the late full-face problem (frame packings of dimension $o(\sqrt p)$, point caps with $o(\sqrt n)$ cold moments, cycle covers) are too weak; $p=97$ gap. | `round-53`…`round-57-acceptance.json` (scope-a 55) | U+L (larger or smaller endpoint, sign not fixed) | unclear: stated at primes; inputs look like Jacobi-sample statistics | method cap + finite |
| T5 | Transport no-gos: a sector-preserving bistochastic plan has antipodal RMS $\ge\sqrt8-o(1)$; source-independent displacement laws force zero outflow on a true face; a doubly stochastic map preserving one sector and the root cannot change the averaged row. | `round-58`, `59`, `62-acceptance.json` (scope-a 56) | U+L | none apparent (algebra of $K$ and the sectors) | exact method cap |
| T6 | At matched growing depth and fixed $\tau<1$ the actual projected average stays a positive normalized $L^2$ distance from the whole affine seven-source pinned family, "both signs", field-dependent coefficients allowed. | `round-61-acceptance.json` (scope-a 59) | U+L | none apparent (compact joint law) | method cap |
| T7 | Local-patch no-go: "any method using $o(\log p)$ individually feasible local patches has zero change", also for root-pinned signed corrections. | `round-62-acceptance.json` (scope-a 60) | U+L | none apparent (Weil-type run count; stated with $p$) | exact method cap |
| T8 | Necessary mean budget for a **simultaneous** mark-preserving completion in the marked window: $2Ts+T(1-1/n)\tau\ge0.022976-o(1)$ and related. | `round-63`…`66-acceptance.json` (scope-a 63) | U+L (statement about the pair) | none apparent | method cap |
| T9 | Low-rank Jacobi polynomial witnesses: for anchored once-projected Jacobi polynomial trials of rank budget $N_I=1+\sum m^2=o(\sqrt p)$ the maximal feasible marked ratio is $1/\sqrt2+o(1)$, "even with unrestricted coefficients depending on the field", for either sign. | `round-67`, `round-68-acceptance.json`; `research/astra-charged-68.md`:3–8 (scope-a 66) | U+L | probably none (Gram and Jacobi-sum estimates; no prime-only input named; not checked in the proof) | exact cap on a family of growing rank |
| T10 | Further square-order controls, all on the plus ("larger") side or on minus completions: minus completion at $97^2$ needs added mean $>.337$ (Rounds 63, 64); square transport is linear (52, 66); the explicit plus probability rejects every time-weight allowance below $\sqrt{2(r-1)/(r+1)}-1$ (69); the square subfield endpoint "fails the prime analogue exactly" (86, 87); "the square-order control demonstrably fails that upper" (89, failed paths). | scope-a 51, 62, 69, 80, 83; `research/paley-194-inventory-failed-paths.txt`:11 | **U** | square-order statements | exact or finite |
| T11 | "Supercritical necessary-condition" thread (Rounds 70–102): a fixed supercritical gap "on a sign" forces collision, height, deletion, entropy and leverage payments; every block ends with a prime-uniform upper bound still open. No contradiction is reached for either sign. | scope-a 70, 71 | U+L (posed for either sign) | mixed: several steps prime (Hanson–Petridis clique exclusion); the marked window is all-field | scope limit |
| T12 | Order-five pattern (continues A13): Round 93 restricted theta cap $0.4627+o(1)$; Round 94: for odd $b\ge1500$, $\sqrt p/b\le18/25$ "either sign has a forbidden triangle or pentagon". "The interval above $1/\sqrt5$ remains open and an actual family there could refute the limit" (Round 48). | `round-47`, `48`, `93`, `94-acceptance.json` (scope-a 45, 48) | U+L ($\sigma=-$ would refute (L)) | prime (Hanson–Petridis clique/rectangle, twisted additive compression); the lifting construction is field-general | conditional counter-family + finite scan |
| T13 | Cold complex square about $2031/128$ (Rounds 73–102): continuation certified only for finite size windows (up to $n\le10^{358}$); for unbounded sizes only fixed tolerances; fixed-height predictor residuals are $\ge c\sqrt n$; the unforced section exists only in a shrinking polar region. | scope-a 73–76, 79, 82, 84, 86 | 2-sided | none (primes and eligible prime squares in the stated ranges); two rows unclear | scope limit / method cap |
| T14 | Mask-only estimates are insufficient: "at every sufficiently large prime, alternating Fourier blocks yield even cross compression approaching one on a growing space". | `round-87-acceptance.json` (scope-a 81) | U+L | unclear (construction stated at primes; uses only Fourier block structure) | exact construction |
| T15 | The $p^{-1/2}$ error of the weighted Jacobi test is sharp even for genuine positive feasible laws with normalized mark below $1/\sqrt2$. | `round-83-acceptance.json` (scope-a 77) | U+L | unclear | method cap |
| T16 | Cap-deficit rate alone is not enough (prescribed even centered row with $\alpha=O(n^{-1/2})$ and fixed positive transported maximum, Round 104); positivity repair has a necessary mean cost on an obstruction subsequence (107). | scope-a 89, 91 | U+L (per tested sign) | none apparent | exact construction / method cap |
| T17 | Structure forced by a persistent mark at critical cap rate (Rounds 104–111): a core with signed third Jacobi moment $\ge cp^{-1/2}$, while Katz Thm 9.6 gives only $O(p^{-1/2})$: the forced scale equals the generic square-root-cancellation scale. | scope-a 93; ledger-b B04–B06 | U+L (per tested sign) | none (Katz, valid over $\mathbb F_q$) | method cap |
| T18 | Square static control (Rounds 110, 111): at $q=r^2$ the subfield-annihilator coset "with positive sign" reproduces every scalar scale and has distinct-triple average $1/r+O(r^{-2})$. "The static square control precludes a field-uniform small-o estimate based solely on positivity and critical width." Not an actual repair row. | ledger:1033, 1040; `research/api-astra-review-110.md`, `-111.md` (ledger-b B01, B03; scope-a 94); failed paths:133 | **U** | square-order statement | exact |

### 3.2 Rounds 112–193

| # | Obstruction or cap | Source (and slice row) | Half | Field hypothesis used | Type |
|---|---|---|---|---|---|
| T19 | Cap-rate frame (Rounds 112–128): every conclusion is a forced consequence of the hypothetical "critical cap-rate marked obstruction"; no prime-uniform upper bound contradicts any. "Either sufficient test at both signs… yields the original limit" (Round 117). Which extreme the frame assumes is not stated; it is sign-generic. | scope-b B01; ledger-b B04–B06 | U+L | none apparent (fixed-degree Jacobi moments, collision counts); notes not opened | conditional necessary conditions |
| T20 | The unrestricted sparse support-and-norm implication is false for the actual $K$ with generic sign $\epsilon$ (Round 127). At zero floor every cap $2\le M\le9/4$ has $\liminf\alpha_0>0.012$ (129). | scope-b B02, B03; ledger-b B07, B09 | U+L | none; for Round 129 fixed-character Jacobi equidistribution (stated for primes; primality need not checked) | exact |
| T21 | Abstract reflections with $K^2=I-J$: five-coordinate (cap monotonicity fails), seven-coordinate (endpoint ordering fails) (Rounds 131, 132); bounded profile and rank-two operator (134). "Generic cap monotonicity fails without Paley arithmetic." | scope-b B04, B05, B08; ledger-b B11, B14, B16, B17 | U+L (invariant under $K\to-K$) | none (abstract) | exact models |
| T22 | Cold line, Rounds 115–189: fixed-height only; positive-majorant caps ($>0.6404$, $>0.570$, $0.6174$ against budgets $0.472$, $0.5196$); $\|KD_{602}\|_{\infty\to\infty}\asymp\sqrt n$; per-simple prices retired (spectral radius $\ge0.78$–$0.94$); Theorem N (sup-dominating prices lose $\sqrt n$); a Haar-random eigenbasis has sup/RMS $\sqrt{2\ln n}$; Criterion D conditionally refuted. Frozen rate stays $1.066$. | scope-b B06–B12; ledger-b B08, B12, B13, B15, B18, B20, B26–B28, B31, B48–B50, B53 | 2-sided (inferred by both slices from the absence of a sign parameter; low confidence) | none (abstract price classes, compact and random models, exact computations) | method caps |
| T23 | Square-order control for the gap frame (Rounds 141, 145): for true square-order **minus** rows ($\sigma=-$, opposite mark $q_*=\theta_+=r-1$) both weighted criteria have positive lower bounds, $\sqrt{2/(1+\tau)}-1$ and $2(\sqrt2-\sqrt{1+\tau})$. "The square lower bounds disallow treating this as a field-general consequence of the deterministic moment bounds." | `research/averaged-hinge-opposite-141.md`:20–24, `research/ordinary-terminal-clipped-shift-145.md`:29 (scope-b B13; ledger-b B25); failed paths:279 | **U** | square-order statement | exact |
| T24 | Gap-forced necessary conditions (Rounds 142–161), one test per sign: "These are field-general identities and necessary tests" (148); "This reduction is field-uniform" (150). They give no upper bound on either side. On the (U) side squares satisfy the gap (T23). **Nothing in the archive shows the $\sigma=+$ (L-side) versions fail at any field, and nothing shows they hold.** | scope-b B15–B17; ledger-b B24, B30, B33 | U+L as stated; the field-general failure is recorded on U only | none (the records say so) | scope limit |
| T25 | The Round 20 prime gap rule leaves diffuse and critical low-energy defects open (149); coset-spread tools exclude coset-type concentration only (151–159); weighted $O(p)$ band reaches only slope amplitudes $\sigma\ge1-4/445$ etc. (163, 164). | scope-b B18, B19, B24 | U+L (generic $\rho$) | prime (Round 20 gap rule; Mit'kin two-subgroup inequality; BSG with prime shift expansion) | scope limits of prime-only tools |
| T26 | The critical branch would be excluded by an $O(p)$ bound on the $\nu$-weighted fourth moment; "an $O(p)$ upper on the matched frequency or fixed arc would exclude only the critical branch" (157 failed paths). Complete-sum sizes alone do not give it. Diffuse branches are untreated throughout Rounds 150–193. | scope-b B20; failed paths:363; `research/ordinary-marked-frequency-localization-157.md` (read) | U+L (generic $\rho$) | none for the cap (Weil/Deligne/Katz sizes) | method cap / scope limit |
| T27 | **Square-field control of the critical branch** (Round 157): $P=s^2$, "use $\rho=+1$", $\nu$ uniform on the subfield annihilator: pin, phase $k=1$, size $m_{\rm eff}\sim n/\sqrt P$ all hold and the matching additive class is $s^3+O(s^2)$. "The quantitative pin, phase and size conditions alone cannot yield a field-general $O(P)$ upper on the matching class." | `research/ordinary-marked-frequency-localization-157.md`:45–54 (hashed source, read) | **U** ($\rho=+1$) | square-order statement; the identity uses Jacobi and Gauss bounds valid over $\mathbb F_q$ | exact |
| T28 | Abstract relaxed controls: projection family $n=2m^2$ with exact projection algebra, reciprocity, true optima, a fixed gap $q/\sqrt n=\sqrt2$ **in an abstract sector whose label is arbitrary**, and a long marked return tail (161); relaxed circulant Gram controls (164, 165); scaled affine cone (169); cyclic cap-autocorrelation countermodel (170). | scope-b B22, B25; ledger-b B37, B40, B41, B43, B44; `research/ordinary-projection-gap-control-161.md` | U+L | none (abstract; the Round 161 model has no circulant Jacobi entries) | exact models |
| T29 | Incidence-exponent ladder (Rounds 171–188): one-match covariance $15/8\to43/24$, full diagonal $5/2\to9/4$, first mass and $X$ at $p^{4/3+o(1)}$, against targets $3/2$, $3/2$, $p$ logarithm-free. Method caps: point–line scheme floor (187), point–plane floor $7/4$, Rudnev–Shkredov route $13/8$, Round 182 Prop. 4 BSG-plus-Young cap, Round 179 route floors at $p^2$ on (NC). | scope-b B26, B28, B30, B33, B34, B36; ledger-b B45–B47, B51, B52; `research/native-claude-ordinary-obligation-map-stocktake-190.md` (hashed source, read) | U+L (no sign-specific input) | prime (Stevens–de Zeeuw Thm 4, Petridis–Roche-Newton–Rudnev–Warren, Rudnev–Shkredov, Warren–Wheeler, Reiher–Schoen BSG, Zhelezov); Theorem A itself uses none | method caps of prime-only routes |
| T30 | **$\mathbb F_{r^2}$ control as a field-general cap** (Rounds 184, 187, 189, 190, 192): the control "satisfies every field-general near-critical input and has $X$, $\max W$, $\sup C\ge(1-o(1))q^{3/2}$, so a power saving for $X$ needs a quantitative prime-only input" (184 Prop. 5); $T_0=X\asymp q^{3/2}$ (189); it satisfies (V) with low-level mass exactly 2 (192 Prop. F). The control has $\rho=+1$. | scope-b B31; `research/native-claude-ordinary-prime-near-critical-slope-row-mass-184.md` | **U** | square-order statement | exact |
| T31 | Hypothesis-class caps (Rounds 181, 183, 189–191): coset family $g_H$ (Prop. C), subgroup and interval laws, diluted intervals $D_\theta$: any admissible-only or sector-free (NC) argument for $T_0$, $X$ or $M_w$ below $p^{5/4}$ (weakened to $p^{16/13}$) must prove a shifted geometric-progression energy bound; $O(p)$ needs $E^\times(I-1)=O(|I|^2)$ logarithm-free. "Not a lower bound for the actual $T_0$." | scope-b B27, B29, B35, B37–B39, B43; failed paths:553–554 | U+L (sign-blind hypothesis classes) | models: none (laws on a cyclic group). The estimate that would be needed is prime (MPRRS Thm 37; "it fails in the $\mathbb F_{r^2}$ control") | method caps |
| T32 | (GP-Sub): no $\zeta\in Q$ has $\chi(1-\zeta^k)$ constant for $1\le k\le c\sqrt p$; known only for $c>1/\sqrt2$ (Hanson–Petridis). "No progression version of Stepanov / Hanson–Petridis exists; primality is necessary for any $c<1$ ($\mathbb F_{r^2}$ constant run of length $\sqrt q-2$)." On (NC) an interval-family law "is carried by a Paley clique or co-clique" (Round 190). The recorded square witness is the clique-sign run. | `round-190`, `round-191-acceptance.json` (scope-b B37, B40) | U+L as an open obligation; the recorded primality witness is **U**-side only (see §6.3 for the co-clique sign) | prime (Hanson–Petridis / Stepanov) | conditional criterion + literature status |
| T33 | (A-vertex): (V) "cannot be reached from the sector-free (NC) consequences"; given (SS*) it is "of target depth (proving it would by itself close the critical branch)"; "every accepted device on the layers $C^2/p<|F|^2<a$ loses at least $p^{1/2}$". (SS*) is field-free and has no published source (Round 193). | `research/round-192-acceptance.json`, `research/round-193-acceptance.json` (hashed sources, read; scope-b B41, B42) | U+L (generic $\rho$) | (A4) is prime (Mit'kin); (SS*) field-free (sets in $\mathbb Z/N$) | method cap, partly conditional |

---

## 4. Earlier work that already separated the two halves

No accepted record names (U) and (L) as two targets, and none remarks that (L) holds at square orders. But the per-sign split is old and recurs. The roadmap should cite these instead of redoing them.

| # | Where | What it already has |
|---|---|---|
| E1 | `research/signed-drift.md`:15–35, 72, 80–87 (ledger:40) | Two signed comparison inequalities, one per $\sigma$. Text: "This estimates the upper limit with the plus spectrum and the lower limit with the minus spectrum… $\limsup\|A_+\|_2<\infty$… gives the upper half of Conjecture 26. The corresponding condition on $A_-$ gives the lower half. The norms on the two sides can be investigated independently." The square obstruction is proved for $d_+^{\rm LP}$ only; data at $43^2$, $389^2$ show $d_-$ small and decaying. This is the roadmap's split, with the roadmap's asymmetry, in all but name. |
| E2 | `theta.py`, `data/theta-certified.csv`, `data/theta-large.csv` (ledger:11) | Both $\theta_+$ and $\theta_-$ computed by two independent support LPs at 27 primes. |
| E3 | `research/fourier.md`, `research/parallel-witness-6.md`:95–101 (ledger:12, 177) | Small-family optima on both sides tend to $1/\sqrt2$; the square values $\theta_+=r-1$, $\theta_-=(r+1)/2$; "the actual plus value tends to $\sqrt2$". |
| E4 | `research/parallel-audit.md`:70; `research/square-order-control.md`:11 | The explicit minus row $\delta_1+2\cdot1_{\{s=-1\}}/(r+1)$ that certifies $\theta_-=(r+1)/2$ at squares. |
| E5 | `research/parallel-stationary.md`:22–26, 66–68 (ledger:48) | Hanson–Petridis applied to either sign: "If $\sigma=-1$, multiply $T$ by a fixed nonsquare." The failure at $q=\ell^2$ is shown for the plus support only. |
| E6 | `research/parallel-coupling-2.md`, `research/stationary-ordered.md` (ledger:54, 55, 169) | One-sided stationary bounds; same-sign deletions; "a gap in just one Fourier sector controls the corresponding side of the damping error". |
| E7 | `research/endpoint-tangent.md`, `research/one-sided-quadratic-22.md` (ledger:84, 209) | One-sided penalty and quadratic paths per sign with exact reciprocity $A_\sigma(r)B_{-\sigma}(r)=1$; "the square minus curve is exact for every inverse penalty". |
| E8 | `research/square-endpoint-uniqueness.md`:3, 58 (ledger:81) | At squares the plus optimum has squared norm $h-1$ and the minus optimum $2h/(h+1)$: the minus side is tame there. |
| E9 | `research/averaged-mark-35.md` §1 eq. (1) and §6 (ledger:156) | "Two feasible marks bracket ordinary theta": $p_0/\sqrt n\le\theta_+/\sqrt n\le\sqrt n/q_0$. The square obstruction is stated for the minus completion only. |
| E10 | `research/endpoint-stress-36.md`, `research/astra-completion-37.md` (ledger:163, 287) | At $p=7340033$ the minus row fails after one reflection while the plus row is positive. |
| E11 | `research/astra-positive-39.md` (ledger:301) | "At least one side succeeds… The two sides need not share this guarantee." |
| E12 | `research/astra-branch-41.md`:33–52, `research/quadratic-mark-42.md` (ledger:319, 325) | Per-sign cold loss; at squares the minus mark loss divided by the floor has limsup $<0.112$, then $<0.105$. |
| E13 | `research/critical-shell-44.md` (ledger:341) | An $o(T)$ critical-slice score bound gives a theta upper bound "for that sign"; the square lower bound is for "the actual plus critical score". |
| E14 | `research/astra-face-46.md`, `astra-secant-47.md`, `astra-coset-48.md`, `astra-odd-49.md` (ledger:357–385) | Supercritical rows and the order-five pattern for either $\sigma$. |
| E15 | `research/projected-cap-completion-108.md`:1–12 (read); `round-108`, `round-109-acceptance.json`; ledger:1015–1017 | Eq. (2): $\theta_\epsilon/\sqrt n\le(\nu+c_\epsilon)/(d_\epsilon-\ell_\epsilon)$ for each $\epsilon=\pm1$, with $\theta_+=\vartheta(\overline H)$, $\theta_-=\vartheta(H)$ named. "Gives the fixed-floor upper $\sqrt{1+t}$ for the tested theta sign. Both signs along floors tending to zero imply the original limit." Taken alone, $\epsilon=-$ is a sufficient criterion for (L). |
| E16 | `research/zero-floor-ordinary-mixed-cap.md`:3–17 (ledger:1162, Round 129) | $Y_0/b_0=(\theta_+-\theta_-)/(\theta_++\theta_-)$; the limit holds iff $Y_0/\sqrt n\to0$. The sign of this scalar is the U/L split. |
| E17 | Rounds 141–193 (T23, T24, T27, T30, T32) | Gap hypothesis per sign, $\theta_{-\sigma}\ge(1+\eta)\sqrt n$; every square control uses $\sigma=-$, $\rho=+1$; Round 190 names "clique or co-clique". |

---

## 5. Non-prime orders and non-field models in the archive

### 5.1 Square orders

Every square-order control found, in all four slices and in my own reading, is on the $\theta_+$-large side: rows S1–S13, W13, W14, T3, T10, T18, T23, T27, T30, T32. Orders with saved computations: 25, 49, 121, 361, 529, 7921, $43^2$, $97^2$, $193^2$, $389^2$ (and the six squares of `data/prime-square-control.csv`). None is a counterexample to (L); at each of them $\theta_-=(r+1)/2$.

### 5.2 Non-square prime powers

- **No accepted record computes $\theta_\pm$ at a non-square prime power.** `theta.py` accepts primes only (`prime_field_generator`); `data/theta-*.csv` are prime-only; a search of `data/*.csv` for 125, 343, 1331, 2197, 3125 and 4913 finds them only as subgroup orders or seeds (`data/coset-defects.csv`, `data/critical-sets.csv`), never as a field order.
- The only computation at odd-degree extensions is arithmetic, not theta: `research/astra-prime-phase-32-check.py` and `.jsonl` (Round 32) check the determinant identity $\det(Hc1)\,J(\alpha,\chi)=-q^5$ over $\mathbb F_{p^e}$, $e=1,2,3$, including orders 27, 125 and 2197 (ledger:143, 239: "over every odd finite field").
- Statements phrased for all eligible prime powers, without separate treatment of odd exponents: `research/astra-surviving-80.md`:18, `research/astra-face-46.md`:39, Round 67 (`round-67-acceptance.json`, "every odd prime power congruent to one mod four"), `research/square-endpoint-uniqueness.md`:3 ("the square obstruction to a uniform prime-power argument").
- Consequently the roadmap's diagnostic table (§3.3 of the roadmap, floating, four orders) does not repeat any accepted computation, and call 1 of Round 194 is new.

### 5.3 Abstract models, and whether any has $\theta_-$ large

| Model | Source | $\theta$ in the model | Bearing on (L) |
|---|---|---|---|
| Coherent counterfamily, rank $\le12$ from Paley | M7, M8 | marker exactly zero: balanced | none as a control; caps coherence+UI arguments for both signs |
| Non-Paley stationary model; cyclic UI family | M6, M9 | marker zero / not a theta model | as above |
| Balanced circulant $\mathbb Z_4\times\mathbb Z_{m^2}$ | M10 | both exactly $\sqrt n$ | none; shows a secant criterion is not necessary |
| Moment-space reciprocal models (Rounds 41, 42) | M11, M12 | nonzero mark of either sign allowed | blocks first-moment and positive-quadratic-test arguments for (L) as much as for (U); not a field, fails the projector equations |
| Reflection-symmetric ten-fiber sign kernels (Round 49) | M14 | supercritical norm for either $\sigma$ | for $\sigma=-$ this is an abstract "$\theta_-$ large" compression; no field embedding asserted; blocks only "more interior twists" |
| Projection family $n=2m^2$ (Round 161) | T28 | one abstract sector at $\sqrt2\sqrt n$; label arbitrary | blocks arguments using only sector projections, complementarity and optimization, for either half; has no character-sum structure |
| Fejér constructions | P1–P4 | feasible spectra of unbounded norm, either sign (P3) | blocks norm bounds from positivity, mass and support alone, on the minus side too; P3 uses only Weil |
| Abstract cyclic / dispersed / two-sector / relaxed Gram / reflection models | M1, M2, M4, M5, T21, T28 | not theta models | sign-blind caps |
| Interval, subgroup, diluted-interval laws (Rounds 183–192) | T31 | not optimizers | sign-blind caps inside the (NC) frame |

No model in the archive satisfies the full Fourier-sector constraints of a field and has $\theta_-\ge(1+\delta)\sqrt n$.


---

## 6. Direct answer to the headline question

**Question.** Is there any accepted record that obstructs a proof of (L) by arguments valid over every finite field?

**Answer.** No. In the material swept (§8) there is no accepted statement, model or control that obstructs (L) field-generally. Three things are true at once and should not be merged:

1. **No field or field-like model violates (L).** Every square-order control in the archive is a $\theta_+$-large configuration built on the subfield $\mathbb F_r^\times\subset Q$ and its annihilator (§5.1). At those orders $\theta_-=(r+1)/2$, so (L) holds. No non-square prime power has an accepted theta computation (§5.2). No abstract model that satisfies the full sector constraints has $\theta_-$ supercritical (§5.3). All four slices report the same.
2. **Many accepted method caps are sign-blind and field-general, so they bind (L)-side methods exactly as they bind (U)-side methods.** These are rows W1–W12, P1–P10, M1–M16, T4–T9, T14–T17, T19–T22, T24, T26, T28, T31, T33. They cap named families or argument classes. None of them says (L) is hard in principle. Row W13/§5.3 make the point concretely: a plus witness of normalized value $\sqrt2$ exists at squares, and the capped low-complexity families miss it there too.
3. **Where the archive needed primality on the (L) side, it used the same prime-only inputs as on the (U) side** (Hanson–Petridis through multiplication by a nonsquare, rows A12, A13, E5, T12, T32). It never tested whether a weaker, field-general input would do for the minus sign, because (L) was never isolated.

So the roadmap's sentence "the square-order control does **not** block field-general arguments for (L)" is consistent with every accepted record. What the archive does not support is the further reading "(L) is known to be easier". There is simply no record either way.

### 6.1 Evidence that the square control is one-sided in each framework

| Framework | Its (U)-side object fails at squares | Its (L)-side object at squares |
|---|---|---|
| Smoothing / signed drift (E1, S2) | $d_+^{\rm LP}(T)\ge\sqrt{2(1+\tau)}-(1+\tau)$ | no lower bound recorded; data $d_-=0.0029$ at $389^2$, $T=512$ |
| Endpoint norms (S3, E8) | plus optimum squared norm $h-1$ | minus optimum squared norm $2h/(h+1)$, bounded |
| Averaged completion (W13, E9) | prescribed minus mark exceeds $\theta_-$ | nothing recorded against the plus row |
| Critical slice (E13) | plus critical score has a positive linear-depth lower bound | nothing recorded for the minus score |
| Capped completion (E15) | $c_+\to0$ must fail at squares (it would give $\theta_+\le\sqrt{1+t}\sqrt n$) | $c_-\to0$ is consistent with squares; its inputs were not checked there (slice ledger-a, C11) |
| Gap frame, Rounds 141–193 (T23, T27, T30) | $\sigma=-$, $\rho=+1$: subfield annihilator law | $\sigma=+$, $\rho=-1$: no control recorded |
| Complex continuation of $m_q$ (S6) | $m_q\not\to0$ at squares | the route bounds $|m_q|$; no one-sided version exists in the archive |

### 6.2 Attempts to break the claim, and what each found

- **Rank-at-most-12 coherent counterfamily (M7, M8).** Its stationary marker is exactly zero and $A_0=B_0=1$; both marks are balanced. It is not a model with $\theta_-$ large. It obstructs "coherence + UI ⟹ inverse-source tightness", for either sign. It is not circulant and is at operator distance $\ge\sqrt2-o(1)$ from Paley. **Does not obstruct (L).**
- **Fejér constructions (P1–P4).** They produce feasible spectra of unbounded norm. P3 does so "for either sign" using only the quadratic Weil bound, so it is field-general and covers the minus sector. This blocks proving the E1 criterion ($\|A_-\|_2$ bounded) from positivity, mass, support and reciprocity alone. The stationary $A_-$ is not one of these spectra. **A field-general method cap on one (L) route, not an obstruction to (L).**
- **Abstract cyclic and relaxed models (M1, M2, M4, M5, T21, T28).** Sign-blind caps on inferences. The Round 161 projection family is the only one with a supercritical sector; its sector label is arbitrary and it has no character-sum structure. **Blocks algebra-only arguments for either half.**
- **Moment-space reciprocal models (M11, M12).** Symmetric under $m\to-m$. **Blocks first-moment and positive-quadratic-test arguments for (L) as for (U).** They fail the projector equations.
- **Order-five supercritical pattern (A13, T12, M14).** For $\sigma=-$ it would be a prime family with $\theta_-\ge b\sqrt5>(1+\delta)\sqrt n$, a counterexample to (L). It is neither constructed nor fully excluded; the partial exclusions use Hanson–Petridis. The abstract ten-fiber model attains the norm for either $\sigma$. **Closest thing in the archive to an open threat to (L); it is an unresolved possibility at primes, not an accepted obstruction, and it is equally a threat to (U).** At square orders the minus version is excluded by the exact value of $\theta_-$, which is not a transferable argument.
- **Sign-blind family caps (W1–W12, T5–T9).** Fixed-degree, fixed-depth and low-rank explicit rows are capped at the trivial constant $1/\sqrt2$ or keep a macroscopic negative part, for either sign, by compact-group equidistribution that holds over all $\mathbb F_q$. **Any constructive field-general attempt at (L) must leave these classes**: growing depth beyond the log-star marked window, or non-polynomial structure. This is the same barrier the old plan met; it is not specific to (U).
- **Generic square-root cancellation is exactly critical (T17).** The scale forced by a hypothetical counterexample of either sign equals the Weil/Katz error scale. The saturating example is on the plus side at squares. **Sign-blind; a Weil-only closure fails on (U) by the square control and has no recorded failure on (L).**

### 6.3 Two remarks of this audit that are not in the archive (unreviewed)

These are my own observations. They are short, but they are not accepted statements and should be audited before use.

**Remark 1 — a square-order control for an (L)-side method input.** Let $q=r^2$, $N=\{x:x^{r+1}=1\}$ the norm-one subgroup. Then $N\subset Q$ and for $x\in N\setminus\{1\}$,
$$s(x)=\chi_q(1-x)=\chi_r\big((1-x)(1-x^r)\big)=\chi_r\big(-(1-x)^2/x\big)=(-1)^{(r+1)/2}\,x^{-(r+1)/2}.$$
So $s$ is constant, equal to $(-1)^{(r+1)/2}$, on $N^2\setminus\{1\}$ and the opposite constant on $N\setminus N^2$. For $r\equiv1\pmod4$ this gives a co-clique $N^2$ of size $(r+1)/2=\theta_-$, and a generator $\zeta$ of $N^2$ has $\chi(1-\zeta^k)=-1$ for $1\le k\le(r-1)/2$: a constant **minus** run of length $(\sqrt q-1)/2$. Exact integer check for $r\in\{5,7,11,13,17,19,23,29\}$: `python3 research/paley-194-inventory-normone-check.py` (longest $-1$ run $2,6,8,14$ at $r=5,13,17,29$; longest $+1$ run $r-2$ in every case, matching the archive's "$\sqrt q-2$"). The archive records the norm-one subgroup only as "realizing the order-two twist" (S9) and records only the clique-sign run for (GP-Sub) (T32).
Consequence, if correct: the co-clique-sign version of `cand:gp-sector-constancy` is false at square orders for every $c<1/2$, while $\theta_-$ is still at its floor there. So the Round 190 sector route, run for $\rho=-1$, is **not** field-general either; it would need a prime-only input in the range $c<1/2$ (the roadmap quotes the needed range as $c<1/4$). This does not obstruct (L). It shows that "(L) is open to field-general methods" does not transfer to that specific reduction, and that the (NC) reduction with $\rho=-1$ has a hypothesis stronger than its target at squares.

**Remark 2 — (L) does have a clique-number corollary.** The roadmap (§3.2) says (L) "has no clique-number consequence". Since $\vartheta(H)\ge\alpha(H)$, and multiplication by a nonsquare maps independent sets of $H$ to Paley cliques inside the nonsquares, (L) implies: every Paley clique all of whose vertices are non-adjacent to a common vertex has size at most $(1+o(1))\sqrt{q/2}$. At primes this follows from Hanson–Petridis (the archive already uses that step, E5). At squares it is true with room ($\theta_-=(r+1)/2$). For odd prime powers of fixed characteristic I do not know whether such a bound is in the literature; the bounds I recall for the full clique number there carry a constant factor above $\sqrt{q/2}$, and I have not checked a source. If that is right, a field-general proof of (L) would contain a new clique-type bound at those orders. This is a question for call 4 (`purity-and-prime-power-literature`); it is not evidence of an obstruction.

### 6.4 What "field-general (L)" would have to be compatible with

Collected from the table, for whoever writes the (L) mission:

- It must hold at squares with $\theta_+/\sqrt n\to\sqrt2$, so it cannot pass through any two-sided quantity ($|m_q|$, simultaneous completion of both rows, a common marked domain). Rows S5, S6, T1–T3, T13, T22, W8 ($T=2$), T8.
- It cannot be a fixed-degree, fixed-depth or $o(\sqrt p)$-rank explicit plus row. Rows W1–W7, T6, T9.
- It cannot use only positivity, mass, support, reciprocity, first moments, or the sector algebra. Rows P1–P3, M11, M12, T21, T28.
- Its candidate criteria already exist: bounded $\|A_-\|_2$ at fixed $\tau\downarrow0$ (E1), $c_-(t,M,q)\to0$ (E15), an $o(T)$ minus critical-slice score (E13), a positive plus completion with mark $\ge(1-o(1))\sqrt n$ (E9). None has a recorded field obstruction and none has been tested at a square or at a non-square prime power for the minus sign specifically.

---

## 7. Overlap between the roadmap and earlier rounds

| Roadmap item | Earlier work that already covers part of it |
|---|---|
| §3.2 split into (U) and (L) | E1 (`signed-drift.md`, "upper half / lower half", with the one-sided square obstruction), E9, E13, E15, E16. The split is not new; isolating (L) as a target is. |
| §3.3 and call 1, non-square prime powers | No accepted theta computation (§5.2). Only the Round 32 determinant check at 27, 125, 2197. |
| Call 2, fluctuation against subgroup availability | Existing scans: `data/coset-defects.csv` (12,516 cosets, 7,472 prime–subgroup pairs, ledger:46), order-five scan through $p=200000$ (ledger:373), vacancy scan through $10^6$ (ledger:213), restricted $\Theta_\sigma(B)\le\sqrt n$ in 778 sign-and-divisor cases $p\le3000$ (ledger:857, 871), and the 27-prime theta data. None correlates $\theta_+-\sqrt n$ with the factorization of $n$. |
| Call 4, pure Jacobi sums | `research/square-endpoint-uniqueness.md` ("$+h$ pure Jacobi classification", ledger:81) for squares only. Literature checks already done: (SS*) (Round 193), (GP-Sub) and Hanson–Petridis/Stepanov (Round 191, "no progression version of Stepanov / Hanson–Petridis exists"). |
| NS branch M1, $\limsup\theta_+/\sqrt q<1$ | This is the exclusion of the $\rho=+1$ critical branch: Rounds 150–193 (T26–T33), and before that the supercritical threads (Rounds 44–49, 70–102; rows A12, A13, T11). Dual-certificate attempts: W13–W15, E13, E15. |
| NS branch item 3, "anti-square control search" for (L) | Not done anywhere. Starting material: the Round 161 projection family (T28), the symmetric moment models (M11, M12), the ten-fiber kernels (M14), the order-five pattern with $\sigma=-$ (T12), and Remark 1 above. |
| NS branch item 3, constructive field-general (L) | Constrained by §6.4. The plus-row constructions of Rounds 35–41 (W8–W12) were run for both rows together; a plus-only run at a square order has not been recorded. |
| P branch, Hanson–Petridis/Stepanov for positive-definite functions | The archive uses Hanson–Petridis only as a cited bound (A1, A6, A12, A13, E5, and `research/astra-rooted-43.md` for Fourier-square factorizations). No Stepanov-type argument is carried out. Round 191's literature note is the nearest prior work. |
| Admission rule 3 (a reduction must fail at squares) | For (U)-side reductions the square control is the test. For (L)-side reductions it is the wrong test: they must **hold** at squares. Remark 1 gives one case where an (L)-side reduction fails at squares although (L) holds. |

---

## 8. Coverage: what was swept and what was not

**Swept in full.**

- `research/ledger.md`, all 1597 lines: lines 1–388 (route table and narrative through Round 49) by me; lines 389–1020 and 1021–1597 by two subagents (slices ledger-a, ledger-b). The ledger has no entries after Round 180.
- `failed_paths_and_open_bounds` of all 106 acceptance records that have the field (Rounds 87, 89–193), by me.
- `proof_scope` of all 161 records that have the field (Rounds 32, 34–193), by two subagents (slices scope-a, scope-b); I read the Round 192 and 193 blocks myself.
- `research/square-order-control.md`, `research/fourier.md`, `research/smoothing.md`, `research/signed-drift.md`, the four hashed sources, and the roadmap.

**Read in part (the sections that decide a classification).** By me: `averaged-mark-35.md`, `astra-branch-41.md`, `astra-odd-49.md`, `balanced-secant-23.md`, `parallel-coherent-source-31.md` (sections 1–2 and scope), `parallel-extrapolation-26.md`, `one-sided-quadratic-22.md`, `quadratic-fourth.md`, `negative-pairing.md`, `parallel-negative-8.md`, `translation.md`, `square-endpoint-uniqueness.md`, `ordinary-averaged-repair-dual-149.md`, `projected-cap-completion-108.md`, `parallel-stationary.md`, `parallel-witness-6.md`, `quadratic-mark-42.md`, and single passages of about fifteen more. The subagents opened roughly 120 further notes, mostly by summary paragraph or keyword.

**Not swept.**

- Acceptance fields other than the two named: `main_ranked_closeout`, `floating_diagnostics`, `core_records`, `independent_review`.
- Records without the fields: no `failed_paths_and_open_bounds` for Rounds 28–86 and 88 (62 records); no `proof_scope` for Rounds 28–31 and 33 and for `parallel-schur-response-34-acceptance.json`. Rounds 1–27 have no acceptance record at all. For all of these the ledger is the only swept source.
- The bodies of most of the roughly 2000 files under `research/`. In particular, proofs were not checked: every "none" or "none apparent" in a field column means "no prime-only input is named", except where a row says the note itself states validity over squares or all $\mathbb F_q$.
- Checker scripts, `.jsonl` records and `data/*.csv`, beyond a search for non-prime field orders.
- `coordination/`, `docs/` (other than `WORKFLOW.md`), the root `HANDOFF.md` and `BRAIN_PROMPT.md`.

**Classifications left open.** The half of the twisted-rectangle branch (S9); the half of the cold line (T22, inferred "2-sided"); the extreme assumed by the cap-rate frame of Rounds 112–128 (T19); the field hypothesis of W6, W10, P4, P5, P8, P9, T4, T14, T15 and of the rows the slices mark "unclear"; whether the Round 129 equidistribution input needs primality (T20); the sign of the Jig #7 completion (M15). The identification "critical branch with $\rho=\pm1$ = extreme $\theta_\pm/\sqrt n\to\sqrt2$" is a reading by me and by slice scope-b, not a sentence of any record; the gap hypothesis itself ($\theta_{-\sigma}\ge(1+\eta)\sqrt n$) is stated at `ordinary-averaged-repair-dual-149.md`:3.

**Process note.** The four subagents are instances of the same model as the author and were given the mission's framing. Their agreement is not independent confirmation. I re-read at source every row on which the headline answer rests: S1–S3, W13, M7, M10, M11, M14, P3, T27, E1, E9, E15.

---

## Verdict

**Refuted**, in the mission's sense: no accepted field-general obstruction to (L) exists in the swept archive. "Supported" would have required an accepted statement, model or control that blocks a proof of (L) by arguments valid over every finite field; none was found in the ledger, in any `failed_paths_and_open_bounds` field, or in any `proof_scope` field.

**Argument.** Every accepted square-order control is the subfield configuration with $\theta_+$ large and $\theta_-=(r+1)/2$, so it is a counterexample to (U) and an instance of (L). No accepted theta computation exists at a non-square prime power. No abstract model with the full sector structure has $\theta_-$ supercritical. In each framework that states its criterion per sign, the square obstruction is recorded for the (U)-side object only (§6.1).

**Hypotheses and scope of this verdict.** It concerns accepted records as written, classified by an agent from the ledger and two acceptance fields, with about 140 notes opened in part. It is not a proof that (L) is field-general, and not evidence that (L) is easier than (U): the archive never isolated (L), all its sign-blind caps apply to (L)-side methods (§6.2), and its (L)-side exclusions used the same prime-only input as the (U) side.

**Closest candidates found** (none is an accepted obstruction to (L)):

1. The order-five supercritical pattern with $\sigma=-$: an unexcluded possibility at primes that would refute (L); partial exclusions are prime-only (A13, T12).
2. Sign-symmetric abstract models: the moment-space reciprocal models (M11, M12), the ten-fiber kernels (M14), the Round 161 projection family (T28). Each blocks one restricted class of arguments for either half.
3. Field-general caps on explicit plus rows (W1–W12, T9) and the Weil-only Fejér construction for either sign (P3).
4. Remark 1 of §6.3 (unreviewed, mine): at $q=r^2$, $r\equiv1\pmod4$, a constant minus run of length $(\sqrt q-1)/2$, so the co-clique form of `cand:gp-sector-constancy` is not field-general for $c<1/2$.

**Remaining gap.**

- Remarks 1 and 2 of §6.3 need an independent check. If Remark 2's recollection of the prime-power clique literature is right, a field-general (L) would imply a new clique-type bound in fixed characteristic; call 4 can settle whether that is so.
- The (L)-side criteria that already exist (E1, E9, E13, E15) have never been evaluated at a square order or at a non-square prime power for the minus sign. That is the cheapest next test and would be the first real evidence for or against a field-general (L).
- Note bodies were not read exhaustively (§8). A field-general obstruction stated only inside a note, and absent from the ledger and from both acceptance fields, would have been missed.
- The original prime-order target is unchanged and open.
