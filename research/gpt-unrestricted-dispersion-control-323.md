# R323 unrestricted strip dispersion

Role: GPT (Codex), assigned R323 finite-control worker. This is a worker report for the exported mission.

**The finite prime readings support a fixed positive lower limit at both widths under the pre-stated rule.** Across the last four primes the raw minima range from 0.4751 to 0.4892 at e=.01, and from 0.1595 to 0.1710 at e=.05. The ordinary square minimum is exactly zero by the subfield packet. The unrestricted asymptotic prime estimate remains open.

## Decision rule recorded before the new LP runs

Use ordinary prime raw minima only, separately at each strip width. In increasing prime order, take the median of the first three values as the reference, and the last four values as the tail. Let R be the tail median divided by the reference median. Fit the tail power slope b by least squares of log V* against log p. A positive slope is compatible with a positive lower limit.

- **Supports a fixed positive lower limit** if every tail value exceeds e, R >= 0.75, and b >= -0.12.
- **Decays toward zero** if all four tail values are at most 1e-8, or if R <= 0.60 and b <= -0.15. Values below 1e-8 enter logarithms at 1e-8.
- **Neither** in every other case. The joint label requires agreement at both widths, with any disagreement classified as neither.

These are finite screening thresholds. The first test requires retention of most of the early scale and rules out a substantial downward power slope in the tail. The second asks for both a large loss of scale and sustained decline, or a numerically zero tail.

Use the R322 primes and add primes in increasing size, alternating residue classes in the extension beyond 1009. Planned sequence: 101, 229, 401, 613, 1009, 2017, 3037, 4001, 6029, 8009, 12037, 16001. Stop extending on computational cost alone, reserving room for controls in a replay of about 30 minutes. Use the completed prefix at both widths. Control values and fits on the full range do not change the rule.

If the planned prefix is affordable, continue the same size grid with 24029, then 32009 (first primes of the designated residue above 24000 and 32000). Use cubic scaling in p from the preceding pair of LPs to budget a further pair. Keep at least five minutes of the replay budget as headroom when deciding to start an extension. This budget refinement was recorded with the size-8009 rows available, before either extension or the size-16001 runs.

The prefix through 16001, including the controls, took about 181 seconds. The two solves at 24029 took 374 seconds. Cubic scaling projected another 885 seconds at 32009 and a total of about 24 minutes, inside the reserved budget. This qualified both extensions under the timing rule. The actual 32009 pair took 739 seconds. At that rate a further step to about 48000 projects to over 40 minutes for that pair alone.

## Ordinary primes

| p | p mod 8 | Raw V*, e=.01 | Raw V*, e=.05 |
|---:|---:|---:|---:|
| 101 | 5 | 0.499591 | 0.179350 |
| 229 | 5 | 0.189126 | 0.065987 |
| 401 | 1 | 0.325129 | 0.138681 |
| 613 | 5 | 0.188204 | 0.076712 |
| 1009 | 1 | 0.361876 | 0.154652 |
| 2017 | 1 | 0.429391 | 0.166579 |
| 3037 | 5 | 0.406269 | 0.148942 |
| 4001 | 1 | 0.404882 | 0.153663 |
| 6029 | 5 | 0.433146 | 0.146830 |
| 8009 | 1 | 0.453637 | 0.157271 |
| 12037 | 5 | 0.486812 | 0.164328 |
| 16001 | 1 | 0.488846 | 0.170979 |
| 24029 | 5 | 0.475069 | 0.159469 |
| 32009 | 1 | 0.489192 | 0.168036 |

The largest absolute difference from R322's three saved ordinary minima at e=.01 is 3.4e-15. Both widths are feasible on every listed prime. The broader strip contains the narrower one, and its minimum is smaller at each size.

## Trend and route decision

The 14 primes span a factor of 316.9 in p. The full-range fits give equal weight to each sampled prime and use natural logarithms. The first model fits V* = a + b log p. The second fits log V* = log C + k log p, so a negative k would correspond to decay with a positive power exponent. The four-point tail slope in the decision rule uses the same log-log convention.

| e | Reference median | Tail median | Tail minimum | Retention R | Tail slope | Full-range log fit (a, b) | Full-range power fit (C, k) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | 0.3251 | 0.4878 | 0.4751 | 1.500 | -0.0061 | (0.1321, +0.0342) | (0.1677, +0.1055) |
| 0.05 | 0.1387 | 0.1662 | 0.1595 | 1.198 | -0.0058 | (0.0786, +0.0086) | (0.0755, +0.0795) |

At each width all four tail readings exceed e, retention exceeds 0.75, and the tail slope exceeds -0.12. Both columns receive the positive label. The low readings at 229 and 613 show substantial variation among the smaller primes. The tail and full-range slopes are descriptive fits on this sample. They do not estimate an asymptotic constant.

This supports keeping the unrestricted estimate as a candidate for an inverse-theorem review. The missing step is a bound for all strip laws at all sufficiently large eligible primes, either directly or by reducing possible small-dispersion laws to a class already excluded by R322. Finite optima and the reported individual minimizers cannot supply that step or imply a fixed improvement for theta-plus.

## What was minimized

Let \(Q=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\) and \(r=\sqrt q\). The ordinary set is \(D_-=\{x\in Q:\chi(1-x)=-1\}\). The reversed set \(D_+\) uses sign \(+1\). Both omit \(x=1\). For the real transform \(g\) of a conjugation-invariant probability on nontrivial characters, minimize
\[
  V=r^{-1}\min_m\sum_{x\in D}|g(x)-m|
  \quad\text{subject to}\quad B=r^{-1}\sum_{x\in D}g(x)\le c=-1/2+e.
\]

Index \(Q\) by exponents modulo \(n\) in a cyclic generator. A column \(k=1,\ldots,n/2\) holds the full probability of the pair \(k,-k\), including the self-conjugate singleton at \(n/2\). A row \(i\) represents an inversion orbit in \(D\) of size 1 or 2. Write \(A_{ik}=\cos(2\pi i k/n)\), \(w_i=|\operatorname{orbit}(i)|/r\) and \(b=A^T w\). The folded probabilities range over a full simplex. The value of \(g\) is constant on each spatial inverse pair, so summing its absolute deviations with weights \(w\) gives the **raw** statistic for either orientation.

The checker solves the following dual LP by the HiGHS interior-point method with crossover. Weighted median duality gives one signed weight y_i per row with |y_i|<=w_i and sum y_i=0. Choosing the sign convention with probe -y gives

$$
  \max_{y,\lambda,t}\ (t-c\lambda),\qquad
  A_k^T y-b_k\lambda+t\le0\quad (1\le k\le n/2),\qquad \lambda\ge0.
$$

Here A_k denotes a column of A. Constraints start with the lowest bias columns. After each solve the checker tests **every** column and adds violated constraints until none is missing beyond tolerance. The negative character-constraint marginals recover a primal law. The checker unfolds that law and recomputes B and its raw median dispersion by FFT on every element of D. Separately it recenters and rescales the dual probe and recomputes the intercept over every column. The JSONL includes both numbers. All LP values, residuals and optimizer summaries use binary64 arithmetic. They carry no interval certification. Over all 46 solves, the largest absolute difference between raw primal evaluation and dual repricing was 6.2e-12, and the largest positive strip residual was 4.1e-15. The finite-field sign table comes from the existing R194 field constructor.

## Squares and reversal

| q | Ordinary raw, .01 | Ordinary raw, .05 | Reversed raw, .01 | Reversed raw, .05 | R322 reversed cell-average, .01 |
|---:|---:|---:|---:|---:|---:|
| 101 | 0.499591 | 0.179350 | 0.077933 | 0.000000 | 0.000000 |
| 401 | 0.325129 | 0.138681 | 0.208653 | 0.090529 | 0.053715 |
| 1009 | 0.361876 | 0.154652 | 0.292218 | 0.108444 | 0.071257 |
| 121 = 11^2 | 0 | 0 | 0.275916 | 0.149784 | 0.116182 |
| 361 = 19^2 | 0 | 0 | 0.346398 | 0.156729 | 0.157869 |
| 841 = 29^2 | 0 | 0 | 0.260034 | 0.114098 | 0.113729 |

On a square the exact ordinary value follows from the subfield. For the subgroup \(H=\mathbb F_r^\times\), the packet is uniform on \(H^\perp\setminus\{0\}\). Every nonzero subfield element is a square in the quadratic extension, so D_- misses H. Character orthogonality gives the constant -2/(r-1) on D_-. Since |D_-|=(r^2-1)/4, its bias is -(r+1)/(2r), inside both strips. The witness attains zero and the objective is nonnegative. The checker also evaluates this particular packet independently of the optimizer.

R322's reversed cells additionally identify points under ambient triangle symmetries. Averaging before the absolute value can lower the objective. For example at p=101 and e=.01 the saved R322 cell minimum is zero while the raw minimum here is 0.077933. At the wider strip on that prime the raw LP itself reads zero to the displayed precision. [R322 audit, section 4](gpt-independent-audit-new-route-review-322.md)

## Structure of the returned minimizing laws

The checker measures concentration after unfolding conjugate pairs. It counts characters with mass above 1e-9, gives the effective support as the reciprocal of the sum of squared individual masses, and sums the ten largest masses. For each divisor h of n in [0.8r,1.2r], there is a unique spatial subgroup of order h. Its annihilator consists precisely of multiples of h in frequency coordinates. The reported union counts a character once even when several annihilators contain it. The uniform comparison law gives equal weight to each of the n-1 nontrivial characters. The 20% window is a descriptive choice for R323 and carries no R20 constant.

| p | e | h in window | Mass in union | Uniform mass in union | Support | Effective support | Ten heaviest |
|---:|---:|:---|---:|---:|---:|---:|---:|
| 12037 | 0.01 | 102, 118 | 2.88% | 1.79% | 876 | 667.2 | 3.18% |
| 12037 | 0.05 | 102, 118 | 2.32% | 1.79% | 1707 | 1181.7 | 1.83% |
| 16001 | 0.01 | 125 | 1.34% | 0.79% | 1168 | 876.8 | 2.25% |
| 16001 | 0.05 | 125 | 0.88% | 0.79% | 2288 | 1616.4 | 1.28% |
| 24029 | 0.01 | none | 0.00% | 0.00% | 1776 | 1306.3 | 1.65% |
| 24029 | 0.05 | none | 0.00% | 0.00% | 3396 | 2411.1 | 0.92% |
| 32009 | 0.01 | none | 0.00% | 0.00% | 2322 | 1707.9 | 1.25% |
| 32009 | 0.05 | none | 0.00% | 0.00% | 4494 | 3189.4 | 0.71% |

At 12037 and 16001 there are actual near-root subgroups, yet their centered annihilators carry only a few percent of either optimizer. At 24029 and 32009 the window contains no divisor of n, so zero union mass there is automatic. Effective support and top-ten mass remain informative at those sizes. These are properties of one returned minimizing law per LP. The measurements do not bound mass on shifted cosets, test the full packet-mixture model, or characterize all minimizers.

## Replay

From the repository root, the following command prints the saved JSONL in order. The field constructor, R322 comparison rows and Python environment are local dependencies.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-323-unrestricted-dispersion-check.py
```

The full replay took 1288.69 seconds (21 minutes 29 seconds). Its 48 lines matched the saved bytes by SHA-256, `8039ebf55731f6e4dd7a5ebc0ae15c810ce39caaa66c8272343f977cf1f4ca4b`.

[Checker](paley-323-unrestricted-dispersion-check.py) and [saved output](paley-323-unrestricted-dispersion-check.jsonl).
