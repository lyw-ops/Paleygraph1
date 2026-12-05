# Independent audit of Paley R301

**Verdict. R301 correctly identifies the signed estimate that would settle the marked-window question. The uniform prime bound remains open.** The history identity, convex tangent, prime Fourier expansion, and conditional \(O(\log(2+T))\) energy transfer all check. The missing result is a lower bound on the signed off-mark work, allowing the exact tangent loss, to an **absolute additive error** on every genuine prime window.

The finite screens reproduce. An independent outward-interval calculation also establishes a limitation of the tangent on an exact prime orbit. At \(p=10009\), the true sum on \([12,24)\) is exactly zero, while the tangent sum lies strictly between \(0.05733092\) and \(0.05733094\).

## Frozen scope and integrity

All **670 distinct files** matched the sibling manifest before and after replay. The observed path set equaled the manifest path set. All **651 inherited R300 entries**, the coordinator digest, and the four source digests in the exported mission matched. The frozen report identifies its author as Codex. This is a mathematical review of the sole `prime-cold-marked-window` assignment. It assigns neither launch chronology nor human acceptance.

| Frozen item | Verified SHA-256 |
|---|---|
| Sibling `audit-frozen.json` | `b5de1bfbd647c6013df179abf78f3879f33588846c9698a6039bd5322a2fc589` |
| `research/native-claude-prime-cold-marked-window-301.md` | `a11ed8fb32ef4d9b1b3ea9fae10e569127454c2d275232079e9f68f0782e9ba8` |
| `research/paley-301-marked-window.py` | `33e637a13251f70ba4cb890e0f6390a075d24c7ac3094bbcbbb9ee6ea0c7c7ab` |
| `coordination/round-300.json` | `5b553cccda0dbbeefdff90ef362c5b4e4dd26ee0a0e17481c5efd2b0e9b0674b` |
| `research/round-300-acceptance.json` | `f3caa42ba6b1506b09a9246bc15783cd5437fe316053646f3362294dce57215c` |

## Orbit, marked column, and inherited estimates

For the target, \(q=p\) runs over all primes \(p\equiv1\pmod4\). The square fields are controls. Set \(n=(q-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), and \(j=\mathbf1/\sqrt n\). With the full counting norm and the unitary DFT \(F\), the two physical operators are
\[
K_\tau=F^*\operatorname{diag}\bigl(\tau\chi_q(1-g^{2h})\bigr)F,\qquad \tau\in\{+1,-1\}.
\]
The symbol is real and even, vanishes at zero, and has square one elsewhere. Thus \(K_\tau^*=K_\tau\), \(K_\tau j=0\), and \(K_\tau^2=I-jj^*\).

Fix one side and write \(K=K_\tau\), \(k=Ke_0\). Start at \(x_0=0\) with
\[
\phi_t(0)=\sqrt{4+x_t(0)^2},\qquad
\phi_t(i)=|x_t(i)|\quad(i\ne0),\qquad
x_{t+1}=\tfrac12(x_t+K\phi_t).
\]
The marked readout is \(r_t=\langle k,x_t\rangle=(Kx_t)(0)\), and \(2\mu_t=\|\phi_t\|_1/\sqrt n\). Reversing the multiplier negates both \(x_t\) and \(k\), so it preserves \(r_t,\mu_t\), and \(E_t=\|x_t\|^2\) at every time. This symmetry concerns the cold statistics. Signed receiver scores in R300 have their own side dependence.

Applying \(K\) to the update and taking the marked coordinate gives the first identity below. The midpoint norm identity and \(\|\phi_t\|^2=E_t+4\) give the second:
\[
r_{t+1}=\tfrac12r_t+\tfrac12\phi_t(0)-\mu_t/\sqrt n,\qquad
E_{t+1}-E_t=2-2\mu_t^2-\|x_{t+1}-x_t\|^2.
\]
These are inherited. R298 already gives, on either side of every admissible odd prime power,
\[
E_{4T}\le 4T+4+\frac{8T}{\sqrt q+1}.
\]
Its kinetic estimate makes \(E_{4T}=O(\sqrt T)\) equivalent to \(\sum_{t<4T}\mu_t^2\ge4T-O(\sqrt T)\). Its first-iterate obstruction also persists: \(x_1=k\), \(r_1=1-1/n\), and the frozen single-column law gives \(2\mu_1\to2\sqrt2/\pi<1\). This rules out the pointwise shortcut. One positive time is compatible with a bounded window sum.

## The exact R301 obligation

For **every integer** \(1\le m\le2T\), let \(I_m=[m,2m)\cap\mathbb Z\) and \(d=2m-1\). The requested bound is
\[
A_m=\sum_{t\in I_m}[r_t-2\mu_t]_+\le C
\]
with one absolute \(C\), without an energy, visit, hinge, or active-set premise. The positive part is taken separately at each time.

Freeze \(z_i=\operatorname{sgn}(x_d(i))\) off the mark, choosing zero at a zero. At the mark set \(z_0=x_d(0)/\phi_d(0)\) and \(c=4/\phi_d(0)\). The supporting line to \(\sqrt{4+y^2}\) at \(x_d(0)\) has precisely this slope and intercept. Summing the coordinate supports gives
\[
\|\phi_t\|_1\ge\langle z,x_t\rangle+c
\]
with equality at \(d\), including when \(x_d(0)=0\). Consequently the tangent sum \(B_m\) majorizes \(A_m\). Under side reversal \(z\) changes sign and \(c\) stays fixed, so both sums are side invariant.

Use the **true** active set \(D=\{t\in I_m:r_t>2\mu_t\}\). Define
\[
\beta_s=\sum_{\substack{t\in D\\t>s}}2^{s-t},\qquad
H=\sum_{s=0}^{d-1}\beta_s\phi_s,\qquad a=Kz/\sqrt n.
\]
Unrolling from zero gives \(\sum_{t\in D}x_t=KH\), including the activations with \(s<m\). Since \(K(k-z/\sqrt n)=e_0-\mathbf1/n-a\), the signed identity is
\[
A_m=P-C_D-U_D-L_D^{\rm bulk}-L_D^0,
\]
where
\[
\begin{aligned}
P&=(1-a_0)H(0),&
C_D&=\sum_{i\ne0}a_iH(i),&
U_D&=\|H\|_1/n+c|D|/\sqrt n,\\
L_D^{\rm bulk}
 &=\frac1{\sqrt n}\sum_{t\in D}\sum_{i\ne0}
       (|x_t(i)|-z_i x_t(i)),&
L_D^0
 &=\frac1{\sqrt n}\sum_{t\in D}
       (\phi_t(0)-z_0x_t(0)-c).
\end{aligned}
\]
Both losses are nonnegative. The energy identity gives \(\sum_{t<b}\mu_t^2\le b\), hence \(\sum_{t<b}\mu_t\le b\). Using \(0\le\beta_s\le1\) gives \(U_D\le(2b+2m)/\sqrt n\). The inherited entry estimate \(\|k\|_\infty\le L/\sqrt n\), \(L=\sqrt{q/n}\), gives \(\sum_{t<b}|x_t(0)|\le2Lb\) and \(L_D^0\le(4L+2)b/\sqrt n\). Both errors are \(O(T^{-1/2})\) at this horizon.

It follows that the report’s equation (2) has the correct direction and strength:
\[
\boxed{\quad C_D+L_D^{\rm bulk}\ \ge\ (1-a_0)H(0)-O(1).\quad}
\]
With the stated prime and window quantifiers, this is equivalent to the requested uniform bound. Dropping \(L_D^{\rm bulk}\) gives a stronger sufficient estimate. Bounding \(B_m\) by the same method requires its own active set \(D'\supseteq D\), with the history weights recomputed on \(D'\). Endpoint equality alone does not justify exchanging these masks.

## What the prime calculation supplies

For \(H^\circ=H-H(0)e_0\), put \(W(g^{2h})=\overline{(Fz)(h)}(FH^\circ)(h)\) and extend \(W\) by zero off the nonzero squares. With negative phase in \(\widehat W\), Parseval and additive inversion give
\[
C_D=\frac1{\sqrt n}\sum_u\chi_p(1-u)W(u)
=\frac1{\sqrt{pn}}\sum_{v\ne0}\chi_p(v)e_p(v)\widehat W(v).
\]
The phase is \(e_p(+v)\), the zero mode vanishes, and \(p\equiv1\pmod4\) gives the positive real quadratic Gauss factor. This evaluates the complete character sum. The signed pairing still depends jointly on the endpoint slopes, the true active times, and their activation history.

The flat-history test identifies a precise obstruction. Since \(\sum_i a_i=0\), flattening the off-mark history at fixed mass gives exactly
\[
C_D^{\rm flat}=-a_0\frac{\sum_{i\ne0}H(i)}{n-1}=O(b/\sqrt n).
\]
Meanwhile \(H(0)\ge2|D|-2\) and \(|a_0|\le\|k\|_1/\sqrt n\to2\sqrt2/\pi<1\) on primes, using R298’s column law. Along any prime sequence with unbounded \(|D|\), flat work therefore cannot pay \(P\) to bounded error in the stronger sufficient estimate. Existence of such a sequence remains open, and the exact target retains \(L_D^{\rm bulk}\).

## Finite replay and exact finite evidence

The frozen companion completed its `--history` run on all three assigned pairs. Separately, I reconstructed the first two pairs by exact multiplicative-cycle enumeration and square membership, matching all **110,576 symbol entries**. I then evolved both signs separately on the full grid, scanned every integer \(m\), and checked the marked readout, recurrence, energy identity, tangent endpoint, and dyadic coverage. Independent prefix-history contractions reproduced the selected signed rows. No unrelated archived controls were rerun.

The table gives **binary64 diagnostics** from the six-field replay. Parentheses give the maximizing \(m\).

| Field | \(T\) | \(\max A_m\) | \(\max B_m\) | \(A_{2T},B_{2T}\) | True positive times below \(4T\) |
|---|---:|---:|---:|---:|---|
| \(10009\) | 18 | .34374866 (4) | .38866315 (4) | 0, 0 | 1–11 |
| \(103^2\) | 18 | 1.97932766 (36) | 2.22208029 (36) | 1.97932766, 2.22208029 | 1–71 |
| \(100049\) | 37 | .41164163 (4) | .45509308 (5) | 0, 0 | 1–16 |
| \(317^2\) | 37 | 3.64796707 (74) | 3.85192442 (74) | 3.64796707, 3.85192442 | 1–147 |
| \(1032193\) | 81 | .43244854 (4) | **.48076436 (5)** | 0, 0 | 1–23 |
| \(1009^2\) | 80 | 5.89884382 (160) | 6.04392161 (160) | 5.89884382, 6.04392161 | 1–319 |

At \(p=1032193\), \(B_4=.47474961\). The earlier “below .475” description holds on its stated subset. The interior window \(m=5\) changes the all-window comparator maximum. The largest prime and square have different terminal windows.

The independently reconstructed spatial and additive contractions agreed at \(p=10009,m=6\) and \(p=100049,m=8\). Their full signed works were \(1.75421112\) and \(2.80481735\). Keeping only \(1\le |v|\le8\) gave \(+.00687854\) and \(-.00129251\), while summing absolute values over all modes gave \(8.68876594\) and \(30.61960097\). These computations show the failure of that truncation on those windows. The triangle inequality supplies an upper bound on magnitude, whereas equation (2) requires a lower bound with the correct sign.

**Outward enclosures for the first pair.** I propagated 160-bit Arb/Acb Fourier steps from exact zero, using nonexpansiveness of the midpoint map to accumulate local rounding error in counting norm. I enclosed the marked readout, activation sum, and endpoint tangent for all 36 windows in each field. The enclosures resolve the unique maximizers and the strict true-time masks.

| Exact orbit | Unique maxima and outward bounds | Further resolved fact |
|---|---|---|
| \(p=10009\) | Both at \(m=4\). \(0.34374866<A_4<0.34374867\), \(0.38866314<B_4<0.38866316\). | Exactly \(t=1,\ldots,11\) are true-positive. \(A_{12}=0\) and \(0.05733092<B_{12}<0.05733094\). |
| \(q=103^2\) | Both at \(m=36\). \(1.97932765<A_{36}<1.97932767\), \(2.22208028<B_{36}<2.22208030\). | Every \(t=1,\ldots,71\) is true-positive. |

Thus the tangent’s extra positive mass on the first prime is a fact about the exact mathematical orbit. The larger-scale decimals remain floating-point diagnostics. Neither the enclosed pair nor the six-field trend proves an eventual prime estimate or unbounded growth on squares.

## Conditional consequence and the R300 boundary

Write \(u_t=[2-r_t]_+\) and \(g_t=[r_t-2\mu_t]_+\). Since \(\phi_t(0)\ge2\), the marked recurrence gives
\[
u_{t+1}\le u_t/2+\mu_t/\sqrt n,\qquad
\sum_{t<b}u_t\le4+2b/\sqrt n,\qquad
[1-\mu_t^2]_+\le u_t+g_t .
\]
Here \(u_0=2\), \(\mu_0=1/\sqrt n\), and \(g_0=0\). The windows \(I_{2^j}\) with \(2^j<2T\), together with \(I_{2T}=[2T,4T)\), cover every time from \(1\) through \(b-1\). They abut when \(2T\) is a power of two. Otherwise the overlap is harmless because \(g_t\ge0\). This covers the final update into \(x_b\).

Consequently a uniform \(A_m\le C\) would give
\[
E_b\le8+\frac{4b}{\sqrt n}
       +2C\bigl(1+\lceil\log_2(2T)\rceil\bigr).
\]
This one-way implication would exclude **both** a growing \(E_b/\sqrt T\) family and the critical lower bound \(E_b\ge c_*\sqrt T\) on cofinal genuine primes. Since the genuine hinge satisfies \(0\le g_i^{\rm hinge}\le|x_b(i)|\), it would also give \(\|g^{\rm hinge}\|/T^{1/4}\to0\). R298’s weaker target \(E_b=O(\sqrt T)\) alone would still permit a decision-scale hinge.

R300 concerns a different, qualifying signed comparison. Its score retains both directed crossings, the signed quotient, and the full price once:
\[
Z_{287}-P_M^*
=U_{\mathcal R}-V_{\mathcal R}
  +\int_{\mathcal C}b_{d(y)}(y)\,dy-P_M^*.
\]
On a cofinal qualifying ordinary-prime fiber, with prime limit first at fixed \(M\), R300 compares this quantity to **plus** the hinge \(H_{\rm hinge}\), to normalized error \(O(e_M)\). Subtracting \((1-\kappa)H_{\rm hinge}\) therefore leaves normalized liminf at least \(\kappa\varepsilon-Ce_M\). The original visit and energy qualifications and exceptional-prime corrections remain in force. A proved R301 bound would exclude such cofinal fibers through the energy and hinge premises. It would supply no direct signed payment between the R287 terms.

**Current status.** The new contribution is an exact reduction on the true active mask, a verified finite obstruction to identifying it with the tangent mask, and an explicit prime Fourier expression for the remaining signed work. Equation (2) is unpaid. The unconditional energy exponent remains one, and the growing-energy branch, decision-scale hinge branch, original R287 (7), and ordinary theta target remain open.
