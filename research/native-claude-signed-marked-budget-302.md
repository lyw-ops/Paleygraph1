# R302 · Full-horizon signed marked budget

Research worker assessment by Codex, lane B. The local manifest's 66 entries matched their SHA-256 digests. The export names the R300 acceptance and the R301 coordinator record, but neither file is in this isolate's manifest or directory. The supplied R301 acceptance identifies the R300 predecessor by its matching digest. I used the frozen mission, R301 acceptance, report, independent audit and named coordinator correction.

## Paired replay before the arithmetic test

For a field of order q use n=(q−1)/2, T=ceil(n^(1/3)), b=4T. On the physical cyclic grid let K be the real Fourier multiplier with symbol εχ(1−g^(2h)), ε=±1, for a primitive field element g. Starting from x₀=0, apply x_(t+1)=(x_t+Kφ_t)/2, where φ_t(0)=hypot(2,x_t(0)) and φ_t(i)=|x_t(i)| elsewhere. Let r_t=(Kx_t)(0) and 2μ_t=Σ_i φ_t(i)/√n. The table sums r_t−2μ_t at every t from 0 through b−1. At t=0 the summand is −2/√n and the update is x₁=Ke₀. The last update is included in E_b and V_b. Induction gives x_t^−=−x_t^+, with equal φ_t and equal r_t because K also changes sign.

| Field | n | T | b | S_b/√T, ordinary | S_b/√T, reverse | E_b | V_b | Σ(1−μ_t)² | Σ(φ_t(0)−2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10009 | 5004 | 18 | 72 | −.20543851 | −.20543851 | 5.462551 | 1.751518 | 1.425871 | .003546 |
| 103² | 5304 | 18 | 72 | +.72072171 | +.72072171 | 12.722223 | 1.847577 | 1.498869 | .085208 |
| 100049 | 50024 | 37 | 148 | −.01828823 | −.01828823 | 5.649857 | 1.763277 | 1.463736 | .000899 |
| 317² | 50244 | 37 | 148 | +.91338372 | +.91338372 | 16.580486 | 1.836595 | 1.537694 | .067872 |

These are binary64 diagnostics. The companion constructs each symbol using the frozen field routines, advances each side on the full grid, and reads r_t by contracting x_t with Ke₀. On this screen the largest absolute residual in the summed identity was below 1.3×10⁻¹⁴. To print both sides at every time, including their individual r_t and μ_t, append `--timeline` to the command.

```sh
.venv/bin/python -B research/paley-302-signed-marked-budget-check.py
```

## Cancellation across pairs of times

Put $X=b^{-1}\sum_{t<b}x_t$, $F=b^{-1}\sum_{t<b}\phi_t$, $m=b^{-1}\sum_{t<b}\mu_t$ and $D=F(0)+2m$. Summing the original update gives $KF=X+2x_b/b$. Squaring, using $K^2=I-jj^*$ with $j=\mathbf1/\sqrt n$, gives
\[
 4m^2=\|F\|^2-\|X\|^2-4\langle X,x_b\rangle/b-4E_b/b^2 .
\]
Off mark put $P_i=b^{-1}\sum_{t<b}(x_t(i))_+$ and $N_i=b^{-1}\sum_{t<b}(-x_t(i))_+$. Then $F_i^2-X_i^2=4P_iN_i$, exactly. Thus $B=b\sum_{i\ne0}P_iN_i$ counts pairs of opposite signs at the same site, weighted by their amplitudes and divided by $b$. Every ordered time pair contributing to $P_iN_i$ uses a positive observation first in the product and a negative observation second, with no restriction on their chronological order. No sign selection is made on $r_t-2\mu_t$.

Set $M=bX(0)^2/4$, $C=\langle X,x_b\rangle$ and $J=2r_b+2bm/\sqrt n$. Factoring $F(0)^2-4m^2$, then summing the marked recurrence, yields
\[
 \boxed{\quad S_b=\frac4D\left(C+M+E_b/b-B\right)-J.\quad}                 \tag{1}
\]
The strict marked activation is averaged before squaring. In particular $M$ involves the square of the signed mean marked coordinate, and $D$ uses the mean of the actual soft mark. Replacing one by a function of the other would change the formula.

| Field | $C$ | $B$ | $M$ | $E_b/b$ | $D$ | $J$ |
|---|---:|---:|---:|---:|---:|---:|
| 10009 | 5.138250 | .269006 | .003387 | .075869 | 3.930148 | 5.908053 |
| 103² | 8.632666 | .271804 | .063546 | .176698 | 3.879187 | 5.811215 |
| 100049 | 5.470219 | .383188 | .000841 | .038175 | 3.965072 | 5.282445 |
| 317² | 10.812110 | .352716 | .047619 | .112030 | 3.927849 | 5.258210 |

The opposite-sign overlap $B$ is close within each pair. The largest difference is in the projection $C$ onto the actual terminal iterate. The finite negative $S_b$ on the first two primes uses the endpoint $J$, which disappears after normalization in the limit.

## A uniform bound for the endpoint errors

Here and below all constants are absolute. Write $A(x)=(x+K\phi(x))/2$, $\delta(x)=A(x)-x$, and $\mu(x)=\langle j,\phi(x)\rangle/2$. The midpoint identity, $K^2=I-jj^*$ and the coordinatewise Lipschitz property of $\phi$ give
\[
 \|u-v\|^2-\|Au-Av\|^2
 \ge \|\delta(u)-\delta(v)\|^2+2(\mu(u)-\mu(v))^2 .
\]
In fact the omitted term is $(\|u-v\|^2-\|\phi(u)-\phi(v)\|^2)/2$. Comparing the cold orbit with its $h$-step translate in time and telescoping gives $\sum_{s=0}^{d-h-1}(\mu_{s+h}-\mu_s)^2\le E_h/2\le h$ for $h\le d\le b$. The last inequality follows from the exact energy identity. Thus two consecutive blocks of length $h$ have mean $\mu$ values differing by at most one, by Cauchy–Schwarz. For any $t<b$, repeatedly double the block ending at $t$, starting at length one. Its mean changes by at most $1/2$ per doubling. The largest such block in $[0,t]$ has length greater than $(t+1)/2$, and its mean is at most $\sqrt2$ since $\sum_{s=0}^t\mu_s^2\le t+1$. This proves
\[
 0\le\mu_t\le\sqrt2+\tfrac12\lfloor\log_2(t+1)\rfloor.                 \tag{2}
\]

With $k=Ke_0$, the frozen R298 entry bound is $\|k\|_\infty\le L/\sqrt n$, $L=\sqrt{q/n}$. The original update gives $|x_{t+1}(0)|\le |x_t(0)|/2+L\mu_t$. Hence $\max_{t\le b}|x_t(0)|=O(\log(2+T))$, and $\sum_{t<b}|x_t(0)|\le2Lb$ since $\sum\mu_t\le b$. In particular $2\le D\le4+2L$ and $F(0)\le2+2L$. The recurrence $2r_{t+1}=r_t+\phi_t(0)-2\mu_t/\sqrt n$ gives $|r_b|=O(\log(2+T))$. Thus $J=O(\log(2+T))$, including the uniform-mode correction $2bm/\sqrt n$. These bounds apply to the square controls as well.

## Which histories still need prime cancellation?

Let $H=\sum_{t<b}2^{t-b}\phi_t$, so $x_b=KH$. This includes the initial soft mark with weight $2^{-b}$ and the final input with weight $1/2$. Using $KF=X+2x_b/b$ again,
\[
 C+E_b/b=\langle F,H\rangle-\langle j,F\rangle\langle j,H\rangle-E_b/b.
\]
Here $\langle j,F\rangle=2m\le2$, $\langle j,H\rangle=O(\log(2+T))$ by (2), $H(0)=O(\log(2+T))$, and $E_b/b\le2$. Thus replacing $C+E_b/b$ by the off-mark product $\sum_{i\ne0}F_i H_i$ costs $O(\log(2+T))$ in absolute value.

Set $G=\log(2+T)$ (natural logarithm) and
\[
 I_G=\{i\ne0:\sqrt n F_i>G,\ \sqrt n H_i>G\},\qquad
 W_G=\sum_{i\in I_G}F_i H_i .
\]
The nonnegative work outside $I_G$ is at most $G(\langle j,F\rangle+\langle j,H\rangle)=O(G^2)$, by splitting according to the smaller coordinate. Thus the whole discarded work is $o(\sqrt T)$. Also $|I_G|\le 2n/G$. The sign-pair credit $B$ continues to use *all* off-mark sites.

Let $F^\circ=F-F(0)e_0$, $a=\langle k,F^\circ\rangle$. At the mark, $X(0)=a+k_0 F(0)-2x_b(0)/b$. Since $|k_0|=1/n$, $|X(0)|\le2L$ and $|a|\le2L$, it follows that $M=ba^2/4+O(G)$. On a genuine prime, with the nonunitary negative-phase DFT, the ordinary side has the explicit pairing
\[
 a=\frac1n\sum_{h\bmod n}\chi_p(1-g^{2h})\widehat{F^\circ}(h).
\]
This follows by applying the multiplier at physical index zero. The reverse side negates $a$. In both cases the weight contains the actual mean absolute history at every off-mark site.

Combining these bounds with (1) gives a reduction with a uniform two-sided error:
\[
 \boxed{\displaystyle
 S_b=\frac4D\left(W_G+\frac b4a^2-B\right)+O\!\left(\log^2(2+T)\right).}       \tag{3}
\]
Consequently the first unpaid estimate is $W_G+ba^2/4\le B+o(\sqrt T)$ along the genuine primes. The factor $4/D$ is bounded above and below away from zero. Equation (3) allows payments *between* different sites as well as between times. For instance, on a site with $F_i>0$, its credit can be written $F_i bP_iN_i/(P_i+N_i)$. If the latter factor $bP_iN_i/(P_i+N_i)$ reaches $H_i$, sign changes there fully pay that site's product. Sites which keep one sign have zero such credit. Proving that the unsigned high-site product and the squared marked imbalance together are $o(\sqrt T)$ would suffice independently of this credit.

There is an analytic obstruction to a natural estimate for the marked imbalance. Dropping the signs of $k_i$ gives
\[
 \sum_{i\ne0}|k_i|F_i
 \ge b^{-1}\sum_{t<b}r_t-|k_0|b^{-1}\sum_{t<b}|x_t(0)|
 \ge F(0)-J/b-O(1/n).
\]
In particular the left side is at least $2-O(G/b+1/n)$. Its square times $b/4$ is at least $(1-o(1))b$ on *every* growing prime sequence. Thus triangle bounds on the two signed column masses cannot separately make $ba^2/4=o(\sqrt T)$. The actual $a$ can be small through balance of those masses. The explicit character formula alone supplies no estimate on this balance with the orbit-dependent weight.

## Screening the remaining pairing

The cut $G$ is the same function of $T$ in all rows. The column labeled shell is the part of $W_G$ on nonzero physical indices divisible by $r-1$ for $q=r^2$. This is the annihilator of the base-field multiplicative subgroup of order $r-1$ inside the squares. In cyclic indices that subgroup has step $n/(r-1)$, giving precisely this annihilator. The subfield is used only to explain the observed square contribution. All sites, including this shell, enter the orbit and the budget.

| Field | $\# I_G$ | $W_G$ | shell | signed $a$, ordinary | $(W_G+M-B)/\sqrt T$ | $S_b/\sqrt T$ |
|---|---:|---:|---:|---:|---:|---:|
| 10009 | 894 | 2.653702 | — | −.0137195 | .562877 | −.205439 |
| 103² | 563 | 6.136667 | 4.762336 | +.0630790 | 1.397339 | +.720722 |
| 100049 | 4925 | 1.953268 | — | +.0048733 | .258258 | −.018288 |
| 317² | 2974 | 7.404080 | 6.335535 | +.0369384 | 1.167066 | +.913384 |
| 1032193 | 19040 | .946213 | — | −.0018491 | .058701 | +.032530 |
| 1009² | 11940 | 9.402910 | 8.838665 | +.0288995 | 1.013275 | +.976104 |

The table uses the exact-form $M$ in (1), numerically evaluated. In the largest pair the comparable overlap credits are $.418179$ and $.405114$. The square subfield shell supplies $8.838665$ of the $9.402910$ high-site product. Across the three primes that product decreases from $2.653702$ to $.946213$ while the signed marked imbalance also shrinks. There is no uniform bound on either statistic established by this sample. Excluding a proper subfield in a prime field gives no bound for other high sites. The third pair is the larger pair already present in the frozen R301 program, selected after the requested screen. Replay all six orders with

```sh
.venv/bin/python -B research/paley-302-signed-marked-budget-check.py --extra-pair
```

## An enclosed positive prime budget

At $p=209953$, $n=104976$, $T=48$, $b=192$, the exact orbit satisfies
\[
 .01063743 < S_b < .01063746,\qquad
 .00153538 < S_b/\sqrt T < .00153539 .
\]
I selected this order from a binary64 scan of primes with smooth $n$ and positive total, then recomputed from zero with 128-bit Arb/Acb. The enclosure is independent of the binary64 iterates. The symbol is generated by integer field arithmetic with prime and generator checks. At each time the companion applies the full DFT and inverse DFT to the activation of a point center, rounds the real midpoint image to new point centers, and accumulates a counting-norm radius. The map is nonexpansive. A local coordinate radius bounded by $e$ therefore adds at most $\sqrt n\,e$ to the global radius. The functions $\phi(x)(0)$ and $\sum_i\phi(x)(i)/\sqrt n$ are both 1-Lipschitz in this norm. Inflating both readouts by the propagated radius encloses the marked recurrence and signed sum. After update 192 the radius was below $6.56\times10^{-29}$. The two signs agree by exact symmetry. This refutes the stronger assertion $S_{4T}\le0$ at every admissible prime. A positive value at a single prime is compatible with the proposed limsup.

```sh
.venv/bin/python -B research/paley-302-signed-marked-budget-enclose.py
```

## Transfer to the terminal iterate

The two step identities are $2r_{t+1}-r_t=\phi_t(0)-2\mu_t/\sqrt n$ and $E_{t+1}-E_t=2-2\mu_t^2-\|x_{t+1}-x_t\|^2$. Summing from zero through $b-1$ gives exactly
\[
 S_b+J=(E_b+V_b)/2+\sum_{t<b}(1-\mu_t)^2+\sum_{t<b}(\phi_t(0)-2).
\]
In particular $S_b\ge-J$ gives the unconditional lower limit $\liminf S_b/\sqrt T\ge0$. The requested upper limit would then force $S_b/\sqrt T\to0$ and each nonnegative term on the right to be $o(\sqrt T)$. This excludes both unbounded $E_b/\sqrt T$ and any cofinal positive critical lower bound. The original hinge is dominated coordinatewise by $|x_b|$, hence its counting norm would be $o(T^{1/4})$. This transfer uses only the forward implication from the signed budget.

## Verdict

**The prime limsup remains open.** The finite everywhere-nonpositive strengthening fails on the enclosed prime $209953$. Equation (3) pays the low-amplitude sites, the geometric endpoint corrections and the missing constant mode to $O(\log^2(2+T))$. The unpaid prime inequality is
\[
 \sum_{i\in I_G} F_iH_i+\tfrac b4\langle Ke_0,F^\circ\rangle^2
 \ \le\ b\sum_{i\ne0}P_iN_i+o(\sqrt T).
\]
It compares persistent high amplitudes and signed mean imbalance at the mark against opposite signs attained at the same sites over time. The square controls locate most of their high product on the subfield shell. The prime samples show smaller normalized work, but there is no prime-uniform estimate for this joint comparison. The growing-energy and decision-scale hinge branches remain open, as do the R301 positive-window bound, the original R287 payment and the ordinary theta limit. This is a research worker assessment.
