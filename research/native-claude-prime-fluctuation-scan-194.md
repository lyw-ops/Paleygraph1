# Round 194 — prime fluctuation scan of the ordinary theta (call `prime-fluctuation-scan`)

Status: research draft by a native Claude session (agent work, not reviewed, not accepted). Finite floating computation with a certified subsample. Nothing here is a statement about the limit.

Mission: [coordination/missions/round-194/prime-fluctuation-scan.md](../coordination/missions/round-194/prime-fluctuation-scan.md), exported from `coordination/round-193.json` (SHA-256 `4be44a2c…cba7e51`, checked). The four listed sources were read and their SHA-256 hashes match the mission:
`research/round-192-acceptance.json` (`25a7b70e…`), `research/round-193-acceptance.json` (`1e3ac2cb…`), `research/critical-sets.md` (`1b7adbf2…`), `research/ordinary-prime-coset-spread-151.md` (`2029d03c…`).
Pipeline sources: `theta.py` SHA-256 `95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2`, `data/theta-certified.csv` `314da891…`, `data/theta-large.csv` `1f4fd7e9…`.

Notation as in [research/fourier.md](fourier.md): $Q$ the nonzero squares mod $p$, $n=|Q|=(p-1)/2$, $s(x)=\chi(1-x)$, $\theta_+=\theta(\overline H)$ (`theta_complement` in `theta.py`), $\theta_-=\theta(H)$, $\theta_+\theta_-=n$.

## 1. Pre-registered definitions (fixed 2026-11-24 before any scan output was produced)

This section was written and saved before the scan script was run. At that time the only theta values I had seen were the 27 saved values in `data/theta-certified.csv` and `data/theta-large.csv` (and two timing re-runs at p = 5009, 10009 reproducing them). Nothing below was changed after seeing scan results; later additions are marked as such.

### 1.1 Responses

- $\delta_p=\theta_+-\sqrt n$ (mission's quantity, signed).
- $\ell_p=\ln(\theta_+/\sqrt n)$. Since $\theta_+\theta_-=n$, $\ell_p=-\ln(\theta_-/\sqrt n)$; $|\ell_p|$ is the sign-free scale and does not prefer $\theta_+$ over $\theta_-$.

### 1.2 Samples

- **Full range:** every prime $p\equiv1\pmod 4$ with $5\le p\le5000$.
- **Large sample:** the primes $p\equiv1\pmod4$ in $(5000,20000]$ are listed in increasing order; `numpy.random.default_rng(194).permutation` of that list is taken and the first 120 are processed in that permuted order (so a stopped run is still a uniform random subsample). If the run stops early, the number reached is reported.
- **Primary analysis set:** all scanned primes with $p\ge101$ (both ranges). Small $p$ are reported in the table but excluded from correlations (at $n\le 50$ the LP is dominated by a handful of frequencies). Secondary: $101\le p\le5000$ only.

### 1.3 Arithmetic covariates

Critical subgroup order, as in [critical-sets.md](critical-sets.md) and the [R151 coset note](ordinary-prime-coset-spread-151.md): $m_0=n/\sqrt p\approx\sqrt{n/2}$. A subgroup of $Q$ (equivalently of $\widehat Q$) of order $d$ exists iff $d\mid n$.

Primary covariates (the multiple-testing family):

- **(a1)** divisor-window indicator $W(p)=1$ iff some $d\mid n$ satisfies $m_0/1.5\le d\le1.5\,m_0$ (a fixed factor of $\sqrt n$: the window is $\approx[0.47,1.06]\sqrt n$).
- **(a2)** log-distance of the nearest divisor to the critical order, $\Lambda(p)=\min_{d\mid n}|\ln(d/m_0)|$ (small = a subgroup of almost exactly critical order exists).
- **(b1)** $\omega(p+1)$, the number of distinct prime factors of $p+1$.
- **(b2)** $\ln P^+(p+1)/\ln(p+1)$, $P^+$ the largest prime factor.

Secondary covariates (reported, not in the family): number of divisors of $n$ in $[m_0/2,2m_0]$; $\tau(p+1)$; $\omega(n)$, $\tau(n)$; $\ln P^+(n)/\ln n$; $p\bmod 8$ (this fixes $s$ at the element of order two of $Q$: $s(-1)=\chi(2)=+1$ iff $p\equiv1\pmod8$).

### 1.4 Tests

- **Correlation with covariates.** Partial Spearman correlation controlling for size: ranks of the response and of the covariate are each regressed linearly on the rank of $n$, and the Pearson correlation of the residuals is reported, with a two-sided permutation p-value (20000 permutations of the response residuals, seed 194) and a Fisher-z 95% CI. Raw Spearman is reported alongside. Responses: $\delta_p$ and $|\ell_p|$. Family = 4 covariates × 2 responses = 8 tests, Bonferroni level $0.05/8=0.00625$.
  - A covariate is called **related** if some test in its pair is Bonferroni-significant and $|\rho|\ge0.15$.
  - A covariate is called **unrelated (at this resolution)** if neither test is significant and both 95% CIs lie inside $(-0.25,0.25)$.
  - Otherwise it is **unresolved**.
- **Trend.** Spearman correlation of $p$ with $\delta_p$ and with $|\ell_p|$ and with $|\delta_p|$ on the primary set, plus quantiles of $\delta_p$ in the bins $[101,1000)$, $[1000,2500)$, $[2500,5000]$, $(5000,10000]$, $(10000,20000]$. A **growth trend** in $\delta_p$ is declared if Spearman$(p,|\delta_p|)>0$ with permutation p-value $<0.01$ **and** the median $|\delta_p|$ of the last populated bin exceeds 1.5 times that of $[1000,2500)$. The same rule is applied to the random model, and "growth relative to the random model" means Paley shows a growth trend while the random model does not.

### 1.5 Random circulant model (n even)

For a given even $n$: signs $\varepsilon_0=0$; for $1\le j\le n/2-1$ independent fair bits $\varepsilon_j=\varepsilon_{n-j}\in\{\pm1\}$; **the self-inverse element $j=n/2$ gets its own independent fair bit** $\varepsilon_{n/2}$. (In the Paley sign, $j=n/2$ corresponds to $-1\in Q$ and $s(-1)=\chi(2)$ is deterministic; the random model does not match it. Because the bit is fair, about half of the draws have each value, and a secondary comparison stratifies by it against $p\bmod8$.) The graph is the circulant on $\mathbb Z/n$ with connection set $\{j:\varepsilon_j=+1\}$; $\theta_+^{\rm rand}$ is computed by the same LP as the Paley $\theta_+$ (`optimize(eps, +1)`), and $\delta^{\rm rand}=\theta_+^{\rm rand}-\sqrt n$. This is the even-$n$ analogue of the independent-bit model of arXiv:2610.22971, which uses odd $n$; no other matching (degree, $\chi(2)$) is imposed.

Draws (seeds `numpy.random.default_rng([194, p, i])`):

- **paired:** one draw ($i=0$) at the $n$ of every scanned prime (both ranges);
- **deep:** 40 draws ($i=0..39$) at each of $p=1009,\ 2017,\ 4001$ ($n=504,1008,2000$) and 20 draws at $p=10009$ ($n=5004$); $i=0$ coincides with the paired draw.

Comparison statistics: (i) scale ratio $R=\operatorname{median}|\delta_p|/\operatorname{median}|\delta^{\rm rand}|$ over the paired primary set, with a 2000-resample bootstrap 95% CI (resampling primes); the same for the standard deviations; (ii) Wilcoxon signed-rank test of $\delta_p-\delta^{\rm rand}_p$ (paired location); (iii) two-sample KS on $\ell$ in each bin; (iv) at the four deep $n$, the empirical percentile of the Paley value among the random draws, and the ratio of the population spread of Paley $\ell_p$ near each deep $n$ to the within-$n$ random spread. **Same scale** means the bootstrap CI of $R$ lies inside $[0.5,2]$; **much smaller** means the CI lies below $0.5$; **larger** means above $2$; otherwise unresolved.

### 1.6 Verdict rule (mission's sense)

- **Supported:** no growth trend relative to the random model, every primary covariate "unrelated", and (c) "same scale".
- **Refuted:** some primary covariate "related", or a Paley growth trend absent in the random model, or (c) "much smaller"/"larger".
- **Inconclusive:** anything else; then the sample reached and the unresolved effect size are reported.

### 1.7 Numerics

LPs are solved with SciPy's HiGHS interior-point method (`method="highs-ipm"`, crossover on by default, default tolerances: primal/dual feasibility $10^{-7}$, IPX optimality $10^{-8}$), with the same LP as `theta.optimize` (variables = mass on inverse pairs of the support, constraints = Fourier nonnegativity at $k=1..n/2$). The choice of IPM over `theta.optimize`'s default `"highs"` is only for speed (≈2× at $n=5004$); the pipeline is checked against all 27 saved values before scanning. Every value is floating unless it appears in the certified table. $\theta_-$ is computed for all $p\le5000$ and for the first 20 processed large primes (product check $\theta_+\theta_--n$); elsewhere only $\theta_+$ is solved and the theorem $\theta_+\theta_-=n$ is used.

Certified subsample (rational enclosures via `theta.certify` with scale $10^{10}$, exactly as in `theta.py --certify`): every scanned $p\le1000$, every 10th prime of the list in $(1000,5000]$, and the paired random draws for every $p\le1000$.

## 2. Pipeline check and certification

**Floating pipeline.** `research/paley-194-pscan-scan.py validate` re-solves both LPs ($\theta_+$, $\theta_-$) with `highs-ipm` at all 27 saved primes (5 … 10009) and compares with `data/theta-certified.csv` and `data/theta-large.csv`. Maximum absolute difference $4.0\times10^{-11}$ (at $p=4001$). Output: [`paley-194-pscan-validate.csv`](paley-194-pscan-validate.csv) (no header; columns `p, n, theta_plus, saved_plus, theta_minus, saved_minus, max_abs_diff`; last line is a summary comment).

**Product check.** $\theta_-$ was also solved for all 329 primes $p\le5000$ and the first 20 large primes processed: $\max|\theta_+\theta_--n|=8.4\times10^{-10}$ over these 349 primes.

**Certified subsample** ([`paley-194-pscan-certified.csv`](paley-194-pscan-certified.csv), exact rationals as strings plus float renderings). As pre-registered: all 80 primes $p\le1000$, every 10th prime of $(1000,5000]$ (25 primes, 1009 … 4877), and the paired random draws for the 80 primes $p\le1000$; 185 enclosures in all. Each is $\theta_+\in[\ell_+,\,n/\ell_-]$ with $\ell_\pm$ rational lower bounds produced by `theta.certify` from the default-`highs` LP candidate (scale $10^{10}$, exactly the `theta.py --certify` procedure). Results:

- every floating `highs-ipm` value from the scan lies inside its enclosure (tolerance $10^{-8}$; no exception);
- maximum enclosure width $1.45\times10^{-6}$;
- the sign of $\delta$ is certified in 183 of 185 cases; the two exceptions are $p=41$ for Paley (where $\theta_+=\theta_-=\sqrt{20}$, $\delta_{41}=0$ in floating point and the enclosure contains $\sqrt{20}$) and the random draw at $n=20$.

Everything not in the certified file is a floating value with HiGHS default tolerances.

## 3. Results (floating unless stated)

### 3.1 Coverage and table location

- **Range reached: complete.** All 329 primes $p\equiv1\pmod4$ with $p\le5000$, and all 120 pre-registered sampled primes in $(5000,20000]$ (smallest 5189, largest 19993; 39 in $(5000,10000]$, 81 in $(10000,20000]$). No LP failed.
- Full Paley table, one row per prime: [`paley-194-pscan-paley.csv`](paley-194-pscan-paley.csv) (`p, n, p_mod8, sqrt_n, theta_plus, theta_minus, delta, ell, product_error, support_plus, seconds, method, range`).
- Covariates for each prime: [`paley-194-pscan-covariates.csv`](paley-194-pscan-covariates.csv).
- Random circulant draws (586 = 449 paired + 39×3 + 20 deep): [`paley-194-pscan-random.csv`](paley-194-pscan-random.csv).
- Post-hoc degree-matched draws (396): [`paley-194-pscan-random-matched.csv`](paley-194-pscan-random-matched.csv).
- All statistics: [`paley-194-pscan-stats.jsonl`](paley-194-pscan-stats.jsonl); certified enclosures: [`paley-194-pscan-certified.csv`](paley-194-pscan-certified.csv).

### 3.2 Empirical distribution of $\delta_p$

Primary set ($p\ge101$, $N=438$): mean $-0.135$ (standard error $0.017$), standard deviation $0.358$, quantiles 5% / 25% / 50% / 75% / 95% = $-0.742$ / $-0.374$ / $-0.154$ / $0.122$ / $0.463$; minimum $-0.984$ ($p=2861$), maximum $0.925$ ($p=19661$). Only 34.7% of the $\delta_p$ are positive, so typically $\theta_+<\sqrt n<\theta_-$ (sign certified for all 104 certified primes other than $p=41$; descriptive, not a pre-registered test).

| $p$ bin | N | mean $\delta$ | sd $\delta$ | 5% | median | 95% | median $\lvert\delta\rvert$ | range of $\theta_+/\sqrt n$ | random: median $\lvert\delta^{\rm rand}\rvert$ |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| [101, 1000) | 69 | −0.237 | 0.307 | −0.776 | −0.244 | 0.289 | 0.278 | [0.890, 1.023] | 1.37 |
| [1000, 2500) | 100 | −0.149 | 0.344 | −0.741 | −0.175 | 0.362 | 0.267 | [0.969, 1.016] | 1.51 |
| [2500, 5000] | 149 | −0.106 | 0.376 | −0.680 | −0.116 | 0.569 | 0.264 | [0.974, 1.019] | 1.80 |
| (5000, 10000] | 39 | −0.127 | 0.358 | −0.705 | −0.150 | 0.325 | 0.280 | [0.986, 1.011] | 1.50 |
| (10000, 20000] | 81 | −0.089 | 0.375 | −0.733 | −0.097 | 0.520 | 0.257 | [0.989, 1.009] | 1.47 |

**Trend (pre-registered rule, §1.4).** Spearman$(p,|\delta_p|)=-0.028$ (permutation $p=0.55$, $N=438$); the bin medians of $|\delta_p|$ are flat (0.278, 0.267, 0.264, 0.280, 0.257). **No growth trend.** The same rule gives no growth trend for the random model either (bin medians 1.37 … 1.80 … 1.47, Spearman $0.058$, $p=0.23$). Consequently $|\ell_p|$ falls with $p$ (Spearman $-0.52$, $p<10^{-4}$), as it must if $\delta_p$ stays bounded. There is a weak upward drift of the signed $\delta_p$ (Spearman $0.11$, two-sided $p=0.017$): the bin means move from $-0.24$ towards $-0.09$. Whether the mean tends to $0$ or to a negative constant cannot be resolved from this range.

### 3.3 Arithmetic covariates (primary family, $N=438$, partial Spearman controlling for rank of $n$)

| covariate | response | partial $\rho$ | permutation $p$ | 95% CI | raw Spearman ($p$) | classification |
|---|---|---:|---:|---|---|---|
| (a1) divisor in $[m_0/1.5,1.5m_0]$ | $\delta$ | −0.006 | 0.91 | [−0.099, 0.088] | −0.011 (0.82) | unrelated |
| | $\lvert\ell\rvert$ | 0.080 | 0.097 | [−0.015, 0.172] | 0.093 (0.052) | |
| (a2) $\min_{d\mid n}\lvert\ln(d/m_0)\rvert$ | $\delta$ | 0.048 | 0.31 | [−0.046, 0.141] | 0.054 (0.26) | unrelated |
| | $\lvert\ell\rvert$ | −0.106 | 0.027 | [−0.198, −0.012] | −0.121 (0.011) | |
| (b1) $\omega(p+1)$ | $\delta$ | −0.035 | 0.47 | [−0.128, 0.059] | −0.015 (0.75) | unrelated |
| | $\lvert\ell\rvert$ | −0.038 | 0.44 | [−0.131, 0.057] | −0.119 (0.013) | |
| (b2) $\ln P^+(p+1)/\ln(p+1)$ | $\delta$ | 0.069 | 0.15 | [−0.025, 0.162] | 0.073 (0.13) | unrelated |
| | $\lvert\ell\rvert$ | −0.017 | 0.72 | [−0.111, 0.077] | −0.036 (0.45) | |

No test reaches the Bonferroni level $0.00625$; every CI lies inside $(-0.25,0.25)$, so all four primary covariates are **unrelated at this resolution** under the pre-registered rule. The CIs exclude effects $|\rho|\gtrsim0.2$; the smallest effect detectable at the Bonferroni level is about $|\rho|\approx0.13$. The one nominal signal is (a2) with $|\ell|$ ($p=0.027$ uncorrected): primes for which $n$ has a divisor closer to the critical order $m_0$ have slightly larger $|\ell_p|$, but it is not significant after correction and its CI excludes $|\rho|>0.2$. The raw (unadjusted) correlations of $|\ell|$ with $\omega(p+1)$ and with $\omega(n)$ disappear after controlling for $n$; they reflect the decrease of $|\ell|$ with $p$. Group comparison for (a1): mean $\delta$ is $-0.138$ (sd 0.362, $N=266$) with a near-critical divisor and $-0.131$ (sd 0.355, $N=172$) without.

Secondary covariates (count of divisors in $[m_0/2,2m_0]$, $\tau(p+1)$, $\omega(n)$, $\tau(n)$, $\ln P^+(n)/\ln n$, $p\bmod8$): all partial $|\rho|\le0.073$, all permutation $p\ge0.13$. In particular $p\bmod8$ (the value $s(-1)=\chi(2)$) has no visible effect: mean $\delta=-0.147$ ($p\equiv1$, $N=215$) against $-0.123$ ($p\equiv5$, $N=223$). The secondary sample $101\le p\le5000$ ($N=318$) gives the same picture (a2 nominal $p\approx0.03$ for both responses, CIs inside $(-0.23,0.23)$).

### 3.4 Random circulant comparison (pre-registered model, §1.5)

- **Scale.** Paired over the primary set ($N=438$): median $|\delta^{\rm rand}|=1.60$ against median $|\delta_p|=0.27$. Ratio $R=\operatorname{median}|\delta_p|/\operatorname{median}|\delta^{\rm rand}|=0.167$, bootstrap 95% CI $[0.140,0.187]$; standard-deviation ratio $0.163$ $[0.150,0.179]$ (sd of $\delta^{\rm rand}$ = 2.19, of $\delta_p$ = 0.358). Under the pre-registered rule this is **much smaller** (CI entirely below 0.5).
- **Location.** $\delta^{\rm rand}$ is centred (mean 0.15, median 0.02; $\ell^{\rm rand}$ is symmetric in law because flipping every bit swaps $\theta_+$ and $\theta_-$). Wilcoxon signed-rank on $\delta_p-\delta^{\rm rand}_p$: median difference $-0.088$, $p=0.022$.
- **Shape.** Two-sample KS on $\ell$ rejects equality in every bin (statistic 0.38–0.48, $p\le0.006$), driven by the spread.
- **Deep draws at fixed $n$.** The Paley value sits in the bulk of the random law (percentiles 0.58, 0.43, 0.48, 0.35), but the random within-$n$ spread is far larger than the spread of the Paley values across nearby primes ($|n'-n|\le0.15n$):

| $p$ ($n$) | random draws | sd $\delta^{\rm rand}$ | sd $\ell^{\rm rand}$ | Paley $\ell_p$ (percentile) | sd of Paley $\ell$ nearby (N) | ratio |
|---|---:|---:|---:|---:|---:|---:|
| 1009 (504) | 40 | 2.49 | 0.113 | −0.0091 (0.58) | 0.0109 (21) | 0.10 |
| 2017 (1008) | 40 | 2.14 | 0.068 | −0.0240 (0.43) | 0.0130 (39) | 0.19 |
| 4001 (2000) | 40 | 2.04 | 0.047 | −0.0022 (0.48) | 0.0087 (72) | 0.19 |
| 10009 (5004) | 20 | 1.87 | 0.027 | −0.0071* (0.35) | 0.0034 (22) | 0.13 |

\* $p=10009$ is not in the random large sample; its value is the saved floating value from `data/theta-large.csv`.

The random sd of $\delta$ is itself roughly constant in $n$ (2.5 → 1.9), so both families look $O(1)$ in $\delta$; the difference is in the constant.

- **Element $n/2$.** Random draws with $\varepsilon_{n/2}=+1$ ($N=228$) and $-1$ ($N=210$) have $\delta^{\rm rand}$ means 0.17 and 0.12, sds 2.27 and 2.12: the self-inverse bit has no visible effect, matching the absence of a $p\bmod8$ effect for Paley.

### 3.5 Post-hoc supplement: degree-matched random model (not pre-registered)

Added after seeing §3.4 and labelled accordingly. In the independent-bit model the number of $+1$ pairs (the degree) fluctuates by about $\sqrt{n/8}$, whereas for Paley it is fixed by $p$. Over the paired draws, $\delta^{\rm rand}$ has Pearson correlation $0.91$ with the standardized degree $z=(\#\{+1\text{ pairs}\}-n/4)/\sqrt{n/8}$ (slope 2.11); the residual sd is 0.90 against the raw 2.19. To separate this effect, `paley-194-pscan-scan.py matched` draws signs with exactly the Paley number of $+1$ pairs among $1\le j<n/2$, uniformly placed, and the Paley value $\chi(2)$ at $j=n/2$ (seed `[194, p, 1000+i]`), for every $101\le p\le5000$ (318 primes) and 40 draws at $p=2017$, $4001$.

- Paired ratio median $|\delta_p|/$median $|\delta^{\rm matched}|=0.367$, bootstrap CI $[0.311,0.425]$; sd ratio $0.361$ $[0.327,0.398]$ (sd of $\delta^{\rm matched}$ = 0.98). Wilcoxon median difference $-0.077$, $p=0.18$. No growth trend in the matched model.
- Deep: sd of $\ell^{\rm matched}$ is 0.031 ($n=1008$) and 0.018 ($n=2000$); the Paley population spread is 0.42 and 0.47 of these; Paley percentiles 0.20 and 0.50.

So degree regularity accounts for most, but not all, of the gap: even against random signs with identical degree and identical $s(-1)$, the Paley fluctuation is about 2.7 times smaller. This is a finite observation with one alternative model. It does not identify which arithmetic property is responsible. A natural candidate, untested here, is the uniform Weil bound $|\lambda_h|\le\sqrt p$ on the spectrum of $s$, compared with $\max_h|\lambda_h|\asymp\sqrt{n\log n}$ for random signs.

## 4. Replay

From the repository root, with the existing virtual environment (single-threaded BLAS recommended):

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
.venv/bin/python -B research/paley-194-pscan-scan.py validate > research/paley-194-pscan-validate.csv   # ~3 min
.venv/bin/python -B research/paley-194-pscan-scan.py scan --workers 3      # ~2.5 h wall; resumable, appends rows
.venv/bin/python -B research/paley-194-pscan-scan.py matched --workers 1   # post hoc, ~15 min
.venv/bin/python -B research/paley-194-pscan-certify.py 1                  # ~10 min
.venv/bin/python -B research/paley-194-pscan-analyze.py                    # ~5 min (permutations)
```

`scan`, `matched` and `certify` skip rows already present, so a replay into a fresh location needs the CSVs moved aside first. Floating values may differ in the last digits across SciPy/HiGHS builds (used here: SciPy 1.16.3, NumPy 2.3.5); the certified enclosures are exact. Row order in the scan CSVs follows completion order; analysis sorts by $p$.

File hashes (SHA-256) at the time of writing:

| file | SHA-256 |
|---|---|
| `paley-194-pscan-scan.py` | `36b6e0c05c7b13c11ec17f5f414df79bbb4a0e82d5912013aa059bdd643a014a` |
| `paley-194-pscan-certify.py` | `ef6a31d89166597d5b458e54cd38bae991c1894229e7f19abe711e84a2f406fb` |
| `paley-194-pscan-analyze.py` | `a43d213693c18da46b3b96b8de9f5d1932a47e7670eb84f4b950304d41a18d59` |
| `paley-194-pscan-paley.csv` | `0851d549f34a5c8ce77fd548d0303e7bab30a15826807ca510184a59747f51e9` |
| `paley-194-pscan-random.csv` | `8491393d65c798a92cc6c243d6d577edbaa484c4c06853bc3a5af94e31f79be2` |
| `paley-194-pscan-random-matched.csv` | `3137f3aa56dbb58708e24b0fb846887524a23f1bb1be603a250bbadab17469af` |
| `paley-194-pscan-certified.csv` | `d6e17cef5654d14b7e035c8419ab950627de17584774691cf3ad9d1bc0ed5d35` |
| `paley-194-pscan-covariates.csv` | `88d5e7897e3375fbb4b79df88ae3a68e04dd3e849d2c07e2918b2f7360f421f9` |
| `paley-194-pscan-stats.jsonl` | `c0c49f59f4175099d005e3fbbcb69efeb698fe883e30bab7f0a7ab996c288fea` |
| `paley-194-pscan-validate.csv` | `288bbf3875d7d89267cabe1cdabcfc35fb4920dde64557249d6886e8d8c279bd` |

The `matched` mode was added to `paley-194-pscan-scan.py` while the pre-registered scan was running; the running scan used the code loaded at start; the edit added new functions and changed only the command-line dispatch, not the pre-registered code paths.

## 5. What was not done

- The range $(5000,20000]$ is a 120-prime random sample (of 796 eligible), not a full scan; $\theta_-$ was solved for only 20 of them.
- Certification covers 105 Paley primes (all $p\le1000$ and 25 in $(1000,5000]$) and 80 random draws ($n\le500$); no certified value above $p=4877$. All other values, including every statistic, are floating.
- Random-model sample sizes are one draw per prime plus 140 deep draws; the within-$n$ random law is estimated from 20–40 draws at four $n$ only.
- The divisor covariates use subgroup orders only. Coset configurations and actual LP-optimal support structure were not examined, and no covariate was formed from the LP solution itself.
- Only two random models were compared (independent bits, pre-registered; degree-matched, post hoc). No model with a Weil-type spectral bound, no model with the exact Paley sign multiset in other arrangements, and no comparison with non-square prime powers (that is the separate call `ns-universality-certified`).
- No asymptotic statement is proved or claimed: boundedness of $\delta_p$, the absence of a trend, the absence of arithmetic correlations and the scale gap are all finite-sample observations.

## Verdict

**Refuted in the mission's sense, through component (c) only.** The pre-registered rule (§1.6) gives "refuted" because the Paley fluctuation scale is *much smaller* than in the independent-bit random circulant model: median $|\delta_p|/$median $|\delta^{\rm rand}|=0.167$, CI $[0.140,0.187]$, $N=438$ paired primes. The two other components came out as the mission's "supported" outcome:

- $\delta_p$ is bounded-looking with no growth trend across $101\le p\le20000$ (median $|\delta_p|\approx0.26$–$0.28$ in every bin; sd $\approx0.36$; $\theta_+/\sqrt n\in[0.989,1.009]$ for $p>10^4$).
- $\delta_p$ and $|\ell_p|$ are unrelated, at resolution $|\rho|<0.2$ ($N=438$, controlling for $n$), to (a) the existence or closeness of a divisor of $n$ at the critical subgroup order $m_0=n/\sqrt p$ and (b) the factorisation of $p+1$. No exceptional primes associated with critical divisors were found. The largest values of $|\delta_p|$ ($p=2861$, $2141$, $281$, $373$; $19661$, $4493$) were not singled out by any covariate.

So, as finite evidence, subgroup availability does not visibly influence the actual optimum, which argues against prioritising the coset line (R27–R49, R151 (A4)). However, the "universality" framing of the roadmap is *not* supported in its simplest form. Paley is not a typical independent-bit circulant at the level of $O(1)$ fluctuations: its $\delta_p$ is about 6 times more concentrated, and still about 2.7 times more concentrated than degree-matched random signs (post hoc). Both families look $O(1)$ in $\delta$, so this does not bear on $\theta_+/\sqrt n\to1$ directly. Per the roadmap's own reading of this outcome, it points to additional rigid arithmetic structure in the Paley signs beyond degree regularity. A further unexplained feature is a systematic negative mean, $\delta_p\approx-0.135\pm0.017$ ($\theta_+<\theta_-$ for about 65% of primes), which drifts weakly towards zero.

**Remaining gap.** Everything here is finite floating evidence on $p\le20000$ (certified only for 105 primes $\le4877$). It does not show that $\delta_p=O(1)$ or that $\theta_+/\sqrt n\to1$. The original prime-order target and the obligations (A-vertex), (A-slope), (SS*)/(Clean_a) are untouched. Unresolved by this call:

- which arithmetic property produces the smaller fluctuation scale (the suggested next test is a random model with a spectral sup-norm constraint $|\lambda_h|\le\sqrt p$, or sign patterns from non-square prime powers, cf. `ns-universality-certified`);
- whether the negative mean of $\delta_p$ persists;
- covariate effects below $|\rho|\approx0.13$–$0.2$, including the uncorrected (a2)/$|\ell|$ signal ($\rho=-0.106$, $p=0.027$).

