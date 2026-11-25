# Round 194, call ns-universality-certified: theta at non-square prime powers

Status: research-session report (agent work by a Claude Code research session, round 194; not reviewed, not accepted, not human-certified). Finite computation only.

Mission: `coordination/missions/round-194/ns-universality-certified.md`, exported from coordinator record `coordination/round-193.json` (SHA-256 `4be44a2c61047e1b0b3de8c57c3acd7478428cdcf6a422a6416d96870cba7e51`). On 2026-11-24 the four listed sources matched the mission hashes: `research/round-192-acceptance.json` (`25a7b70e…1041`), `research/round-193-acceptance.json` (`1e3ac2cb…6a6a`), `research/smoothing.md` (`cb2490c0…0d95`), `research/iteration-parity.md` (`9b33ce2a…f2ccf`). The numbers in the roadmap draft and in `coordination/roadmaps/ppower_theta_diagnostic.py` were not used. Everything below was recomputed with new field arithmetic.

## 1. Definitions used

Let $q=p^k$ with $p$ an odd prime and $q\equiv1\pmod4$. Let $\chi$ be the quadratic character of $\mathbb F_q$ ($\chi(0)=0$), $Q=\mathbb F_q^{\times2}$, $n=|Q|=(q-1)/2$ (even). $H$ is the Paley graph of $\mathbb F_q$ induced on $Q$: $x\sim y$ iff $\chi(y-x)=1$. Fix a generator $g$ of $\mathbb F_q^\times$. Then $Q=\{g^{2j}:0\le j<n\}$ is cyclic of order $n$, and

$$s(j)=\chi(1-g^{2j}),\qquad j\in\mathbb Z/n .$$

Since $-1\in Q$ and $Q$ acts on itself by multiplication, $x\sim xt$ iff $\chi(t-1)=\chi(1-t)=1$. So $H$ is the Cayley graph of $\mathbb Z/n$ with connection set $D_+=\{j:s(j)=+1\}$, and $\overline H$ has connection set $D_-=\{j:s(j)=-1\}$. Also $s(-j)=s(j)$ and $s(0)=0$. Following `research/fourier.md`, $\theta_+=\vartheta(\overline H)$ and $\theta_-=\vartheta(H)$. Averaging over $Q$ gives the LP (Magsino–Mixon–Parshall, Prop. 2)

$$\theta_\sigma=\max\Big\{\sum_j f(j)\;:\;f(0)=1,\ f(-j)=f(j),\ \operatorname{supp}f\subseteq\{0\}\cup D_\sigma,\ \widehat f(k)=\sum_j f(j)\cos(2\pi jk/n)\ge0\ \forall k\Big\}.$$

Here $\sigma=+1$ gives $\theta_+$ (theta of the graph whose edges are $D_-$). $H$ is vertex-transitive, so $\theta_+\theta_-=n$. This is the same LP that `theta.optimize(sign, edge_sign)` builds. Nothing in this reduction uses primality: it needs only that $Q$ is cyclic and $-1\in Q$. The sign array for a prime $p$ is `theta.paley_sign(p)`.

Remark (heuristic, not used): for odd $k$, $a\in\mathbb F_p^\times$ is a square in $\mathbb F_q$ iff it is a square in $\mathbb F_p$. The subfield therefore contributes only a copy of the prime-order graph of size $(p-1)/2$, not the $(\sqrt q-1)$-clique $\mathbb F_{\sqrt q}^\times$ that exists at square orders.

## 2. Field arithmetic and its checks

`research/paley-194-nsuniv-field.py` implements two independent constructions of $s$ and shares no code with `coordination/roadmaps/ppower_theta_diagnostic.py`.

- **A.** $\mathbb F_p[x]/(f)$ with $f$ the lexicographically first monic degree-$k$ polynomial for which $x$ is primitive. This is certified by walking all of $x^0,\dots,x^{q-2}$: there are $q-1$ distinct nonzero powers before the walk returns to 1, which forces $f$ irreducible and $\operatorname{ord}(x)=q-1$. Take $g=x$ and $\chi(y)=(-1)^{\log_x y}$ from the discrete-log table.
- **B.** $\mathbb F_p[x]/(h)$ with $h$ the lexicographically last monic irreducible polynomial (Rabin's test). The generator is the first element passing $g^{(q-1)/r}\ne1$ for every prime $r\mid q-1$, and $\chi$ is given by Euler's criterion $y^{(q-1)/2}=\pm1$ (batched polynomial arithmetic, with an assertion that the result is $\pm1$). B builds no log table.

Any two valid constructions differ by an automorphism of $\mathbb Z/n$: if $g_B$ corresponds to $g_A^{u'}$ under a field isomorphism, then $s_B(j)=s_A(uj)$ with $u=u'\bmod n$ a unit. That relabelling preserves the LP, so it preserves $\theta_\pm$. The script searches for such a unit $u$. The script also checks the exact identities $s(-j)=s(j)$, $s(0)=0$, $\#D_+=(n-2)/2$, $\#D_-=n/2$ and $\sum s=-1$. As a floating diagnostic it checks the transform $\lambda=\widehat s$: $\lambda_0=-1$ and $\max_{k\ne0}|\lambda_k|\le\sqrt q$ (the two-lift Jacobi bound). For prime orders it additionally compares A with `theta.paley_sign`.

Results (`research/paley-194-nsuniv-field-checks.jsonl`): one JSON line per order (primes 13, 101, 1997; squares $7^2,13^2,3^6$; the eight mission orders). For every order:

- A and B agree up to a unit multiplier $u$ (e.g. $u=3645$ at $29^3$, $u=2409$ at $41^3$, $u=1491$ at $5^7$);
- for primes, A agrees with `theta.paley_sign` ($u=1$);
- all of $s(-j)=s(j)$, $s(0)=0$, $\#D_+=(n-2)/2$, $\#D_-=n/2$, $\sum s=-1$ hold;
- floating: $\lambda_0=-1$ to $10^{-13}$, and $\max_{k\ne0}|\lambda_k|/\sqrt q\le 1+2\cdot10^{-16}$.

The table values at $41^3$ were also recomputed from the B sign array, giving the identical smoothing iterate. That check is a floating diagnostic. It is redundant given the multiplier, but it was run because of the near-coincidence noted in Section 5.

## 3. Certification methods

Every certified number below is a **rational enclosure**. It is a lower bound $L_\sigma\le\theta_\sigma$ proved by an explicit feasible LP point with an exact rational objective. The upper bound is $\theta_\sigma\le n/L_{-\sigma}$ from the product identity. Validity does not depend on the floating solver that proposed the point.

1. **Dense LP (`--method lp`).** `theta.optimize` (HiGHS) gives a floating optimum. The candidate row is rounded to integers at scale $10^{10}$ or $10^{12}$, keeping $f(0)$ and the support exactly. Its Fourier coefficients are bounded below rigorously, a diagonal repair $m$ is added, and the result is $(\sum a+m)/(\text{scale}+m)$. This is done twice with independent enclosure arithmetic:
   - (i) `theta.certify` with `theta.cosine_intervals` (Machin $\pi$, Taylor cosine with explicit tails, all in `Fraction`), i.e. the `theta.py --certify` path;
   - (ii) `certify_dft` in `research/paley-194-nsuniv-theta.py`: an exact-integer input DFT in python-flint/Arb ball arithmetic (`acb.dft`, 128 bits), where the repair is the ceiling of minus the smallest lower endpoint.
   The reported lower bound is the larger of the two. Both are valid: they are lower bounds for two (identical) rounded rows.
2. **Complementary smoothing bracket (`--method smooth`).** For orders where the dense LP is impractical, `smoothing.smoothing` (the repository tool of `research/smoothing.md`) computes the fixed point $v=K\Phi(v)$ for weight $\tau$. The two complementary spectra are turned into candidate rows and certified with `smoothing.certify` (Arb DFT, scale $10^{12}$, 96 bits) and again with `certify_dft` (128 bits). The certificate width is about $\theta_\pm\cdot\tau$ (the two spectra have product $w$, $W=1+\tau$), so a small $\tau$ gives a narrow enclosure. Convergence of the iteration only affects the width, never validity. The smoothing code is generic in the sign array; I read it before reuse.

## 4. Square-order controls

Expected exactly: $\theta_+=\sqrt q-1$ and $\theta_-=n/(\sqrt q-1)=(\sqrt q+1)/2$ (`research/square-order-control.md`). Certified rational enclosures (dense LP; file `research/paley-194-nsuniv-lp-small.csv`):

| $q$ | $n$ | $\theta_+$ enclosure | $\theta_-$ enclosure | exact value |
|---|---|---|---|---|
| $7^2$ | 24 | $[6,\ 4000000000008/666666666667]$ | $[666666666667/166666666667,\ 4]$ | $6$, $4$ |
| $13^2$ | 84 | $[12000000000001/1000000000001,\ 84000000000084/7000000000001]$ | $[7000000000001/1000000000001,\ 84000000000084/12000000000001]$ | $12$, $7$ |
| $3^6$ | 364 | $[26000000000001/1000000000001,\ 10111111111192/388888888889]$ | $[388888888889/27777777778,\ 364000000000364/26000000000001]$ | $26$, $14$ |

Each enclosure contains the exact value and has width below $3\cdot10^{-10}$. At $7^2$ the certified lower bound is exactly 6. So the construction, the side convention ($\theta_+$ on support $D_+$) and the certificate pipeline reproduce the square-order controls. The two certificate paths (`theta.certify` at scale $10^{10}$, Arb DFT at $10^{12}$) agree to within $2\cdot10^{-7}$ on every LP order in this report (the DFT path is the tighter one). The prime $p=101$ reproduces `data/theta-certified.csv` ($6.2902559970$).

## 5. Main table

File `research/paley-194-nsuniv-table.csv`, built by `research/paley-194-nsuniv-table.py`. For each order it intersects all certificates in the saved CSVs.

**Labels.** Every $\theta_\pm$ interval is a **rational enclosure**: the exact fractions are in the CSVs, and the decimals here are rounded outward to 4 places. The interval arithmetic used to prove each lower bound is the `Fraction` cosine enclosures or an Arb ball DFT. The $\theta_+-\sqrt n$ and $\theta_+/\sqrt n$ columns are exact rational outward enclosures, using $\lfloor10^{20}\sqrt n\rfloor$. The columns `float_plus`/`float_minus` and `residual` in the raw CSVs are **floating diagnostics** only.

**Non-square prime powers (all eight mission orders certified):**

| $q$ | $n$ | method | $\theta_+$ | $\theta_-$ | $\theta_+-\sqrt n$ | $\theta_+/\sqrt n$ |
|---|---|---|---|---|---|---|
| $5^3=125$ | 62 | dense LP | [7.5699, 7.5700] | [8.1902, 8.1903] | [−0.3041, −0.3040] | [0.9613, 0.9614] |
| $13^3=2197$ | 1098 | dense LP | [33.2643, 33.2644] | [33.0083, 33.0084] | [0.1282, 0.1283] | [1.0038, 1.0039] |
| $5^5=3125$ | 1562 | dense LP | [40.0595, 40.0596] | [38.9919, 38.9920] | [0.5374, 0.5375] | [1.0135, 1.0136] |
| $17^3=4913$ | 2456 | dense LP | [49.8890, 49.8891] | [49.2292, 49.2293] | [0.3309, 0.3310] | [1.0066, 1.0067] |
| $29^3=24389$ | 12194 | dense LP (HiGHS IPM, 9.4 min) | [111.0258, 111.0259] | [109.8302, 109.8303] | [0.5994, 0.5995] | [1.0054, 1.0055] |
| $37^3=50653$ | 25326 | smoothing $\tau=10^{-5}$ | [158.3049, 158.3066] | [159.9807, 159.9824] | [−0.8366, −0.8349] | [0.9947, 0.9948] |
| $41^3=68921$ | 34460 | smoothing $\tau=10^{-5}$ | [185.3758, 185.3778] | [185.8907, 185.8926] | [−0.2582, −0.2563] | [0.9986, 0.9987] |
| $5^7=78125$ | 39062 | smoothing $\tau=10^{-5}$ | [197.0732, 197.0753] | [198.2085, 198.2106] | [−0.5679, −0.5658] | [0.9971, 0.9972] |

At $29^3$ the smoothing bracket $[111.02533, 111.02645]$ independently contains the LP enclosure $[111.0258919090, 111.0258919305]$.

**Comparison primes ($p\equiv1\bmod4$), computed here with the same pipeline (rational enclosures):**

| near | $p$ ($n$): $\theta_+-\sqrt n$ |
|---|---|
| $5^3$ | 113 (56): −0.153; 137 (68): −0.417 |
| $13^3$ | 2161 (1080): −0.490; 2213 (1106): +0.319 |
| $5^5$ | 3121 (1560): +0.070; 3137 (1568): −0.537 |
| $17^3$ | 4909 (2454): −0.564; 4933 (2466): −0.025 |
| $29^3$ | 24001: [+0.657, +0.668]; 24049: [+0.344, +0.356]; 24077: [−0.369, −0.358]; 24373: +0.193; 24413: −0.182 |
| $37^3$ | 50021: [−0.007, +0.009]; 50053: [+0.098, +0.114]; 50077: [+0.090, +0.106]; 50593: −0.460; 50741: +0.707 |
| $41^3$ | 68917: −0.253; 68993: +0.069; 70001: [+0.081, +0.099]; 70061: [−0.910, −0.892]; 70121: [−0.549, −0.531] |
| $5^7$ | 78121: +0.503; 78137: +0.067; 78301: [−0.175, −0.155]; 78317: [−0.301, −0.281]; 78341: [+0.346, +0.366] |

Single numbers are midpoints of enclosures of width at most 0.002. The ratios are all in $[0.9494, 1.0097]$ (full intervals in the CSV). For the saved tables: `data/theta-certified.csv` ($n\ge30$, rational) gives $\theta_+-\sqrt n\in[-0.781,+0.362]$, ending with $p=1997$: $-0.065$. `data/theta-large.csv` (floating, $n\le5004$) gives $[-0.567,+0.340]$, with $p=10009$: $-0.503$. Neither table reaches $n>5004$, which is why the comparison primes above $n=5004$ were computed here.

**Summary statistics (floating summaries of the enclosure midpoints, evidence only):**

| sample | count | mean | RMS | range |
|---|---|---|---|---|
| non-square orders | 8 | −0.05 | 0.49 | [−0.84, +0.60] |
| primes computed here | 28 | −0.06 | 0.39 | [−0.90, +0.71] |
| primes in the saved tables ($n\ge30$) | 21 | −0.25 | 0.42 | [−0.78, +0.36] |
| square orders, $(\sqrt2-1)\sqrt n$ at $n=12194/25326/34460/39062$ | — | — | — | 45.7 / 65.9 / 76.9 / 81.9 |

The square controls computed here have $\theta_+-\sqrt n=1.10, 2.83, 6.92$ at $n=24, 84, 364$, ratios $1.22, 1.31, 1.36$, tending to $\sqrt2$.

**Observations.**

- There is no visible drift with $k$ at $p=5$: $k=3,5,7$ give $-0.30,+0.54,-0.57$.
- There is no visible drift with $p$ at $k=3$: $p=5,13,17,29,37,41$ give $-0.30,+0.13,+0.33,+0.60,-0.84,-0.26$.
- The largest non-square deviation ($37^3$, $-0.84$) lies inside the prime range: $p=70061$ gives $-0.90$ and $p=101$ gives $-0.78$.
- A near-coincidence was checked: $41^3$ and $p=68917=q-4$ have $\theta_+$ within $5\cdot10^{-4}$ of each other (185.3767 vs 185.3762). The two sign sequences are different: they have different $n$, different spectral fourth moments (1.4965 vs 1.4995, floating) and different marked coordinates. Both 41^3 constructions give the same value. I found no structural reason and treat it as an accident.

## 6. Replay commands

Repository root, project interpreter, no network. Times are on this machine (14 cores; each run is single-threaded).

```bash
.venv/bin/python -B research/paley-194-nsuniv-field.py 13 101 1997 7^2 13^2 3^6 5^3 13^3 5^5 17^3 29^3 37^3 41^3 5^7 > research/paley-194-nsuniv-field-checks.jsonl
```
(about 3.5 min)

```bash
.venv/bin/python -B research/paley-194-nsuniv-theta.py --method lp 7^2 13^2 3^6 5^3 13^3 5^5 17^3 > research/paley-194-nsuniv-lp-small.csv
```
(about 30 s)

```bash
.venv/bin/python -B research/paley-194-nsuniv-theta.py --method lp 113 137 2161 2213 3121 3137 4909 4933 > research/paley-194-nsuniv-lp-primes.csv
```
(about 70 s)

```bash
.venv/bin/python -B research/paley-194-nsuniv-theta.py --method lp --lp-method highs-ipm --no-rational 29^3 > research/paley-194-nsuniv-lp-29_3-ipm.csv
```
(about 9.5 min)

The smoothing file is the concatenation (one header) of four runs, $29^3$ (15 s), $37^3$ (20 s), $41^3$ (2 min), $5^7$ (4.5 min):

```bash
for o in 29^3 37^3 41^3 5^7; do .venv/bin/python -B research/paley-194-nsuniv-theta.py $o --method smooth --tau 1e-3 1e-4 1e-5 --max-steps 200000; done | awk 'NR==1 || !/^order,/' > research/paley-194-nsuniv-smooth.csv
```

The comparison-prime file is likewise the concatenation of three runs:

```bash
{ .venv/bin/python -B research/paley-194-nsuniv-theta.py --method smooth --tau 1e-4 1e-5 --max-steps 200000 24373 24413 50593 50741 68917 68993 78121 78137; .venv/bin/python -B research/paley-194-nsuniv-theta.py --method smooth --tau 1e-4 --max-steps 200000 24001 24049 24077 50021 50053 50077 70001 70061 70121 78301 78317 78341; } | awk 'NR==1 || !/^order,/' > research/paley-194-nsuniv-smooth-primes.csv
```

The original runs were split across parallel processes, so row order may differ from this replay.

```bash
.venv/bin/python -B research/paley-194-nsuniv-table.py research/paley-194-nsuniv-lp-small.csv research/paley-194-nsuniv-lp-primes.csv research/paley-194-nsuniv-lp-29_3-ipm.csv research/paley-194-nsuniv-smooth.csv research/paley-194-nsuniv-smooth-primes.csv > research/paley-194-nsuniv-table.csv
```

Dependencies: `theta.py` (`optimize`, `certify`, `cosine_intervals`, `paley_sign`) and `smoothing.py` (`smoothing`, `certify`), both unmodified, plus numpy 2.3.5, scipy 1.16.3 and python-flint 0.9.0. The certified values do not depend on the floating solver output, but replays can produce different (equally valid) fractions if HiGHS or the FFT returns slightly different candidate rows.

## 7. Not done

- **Dense LP at $37^3$, $41^3$, $5^7$: not attempted.** These orders are certified only by smoothing brackets of width $\le0.002$, which is ample for this question. A sharper value would need the IPM LP (projected at more than 1 h each from the 9.4 min at $29^3$) or a smaller $\tau$.
- The `theta.certify` rational-cosine path was run only for the LP orders up to $17^3$ and for the comparison primes up to 4933. At $29^3$ and above, only the Arb DFT certificates were used.
- The certificates rely on python-flint/Arb's rigorous ball DFT and on the standard LP reduction and product identity. No formal verification of these was done here. The sign arrays were checked by two constructions, not proved correct by a formal argument.
- No orders beyond the mission's list were computed: no $k\ge9$, and no $q>8\cdot10^4$. Only 8 non-square samples exist below the bound. They distinguish $O(1)$ from order $\sqrt n$ decisively, but they cannot detect a small systematic offset of size about 0.1–0.3 from primes.
- No review of the roadmap or of `coordination/roadmaps/ppower_theta_diagnostic.py` was made beyond not using its numbers. No files outside the owned names were modified.

## Verdict

**Supported, in the mission's sense, as finite evidence only.**

All eight non-square prime powers $q=p^k$ ($k\in\{3,5,7\}$, $q\le8\cdot10^4$, $q\equiv1\bmod4$) are certified by rational enclosures:

- **Dense LP:** $5^3$, $13^3$, $5^5$, $17^3$, $29^3$, with enclosure width $\le2\cdot10^{-7}$.
- **Smoothing brackets:** $37^3$, $41^3$, $5^7$, with width $\le0.002$.

At every one of them, $|\theta_+-\sqrt n|\le0.84$ and $\theta_+/\sqrt n\in[0.9613,1.0136]$. This matches primes of comparable $n$: 28 new prime enclosures give a range of $[-0.90,+0.71]$ and RMS 0.39, and the saved tables give $[-0.78,+0.36]$. It is about two orders of magnitude below the square-order size $(\sqrt2-1)\sqrt n\approx46$–$82$ at these $n$. The square controls $7^2,13^2,3^6$ give $\theta_+=\sqrt q-1$ exactly, within certified intervals. There is no visible drift with $k$ (at $p=5$) or with $p$ (at $k=3$). So on this range the operative distinction appears to be square versus non-square, not prime versus prime power.

**Remaining gap.**

1. This is a finite table. It proves nothing about $\theta_+/\sqrt n\to1$ along non-square orders, or along primes, and the original prime-order target is untouched.
2. With 8 samples, a small systematic non-square offset (of the order of the prime fluctuation itself) is not excluded.
3. Whether the arithmetic tools of the main line actually hold in every non-square field (Katz equidistribution for lifted characters, the absence of subfield-lifted Hasse–Davenport structure) is a separate mathematical question that this computation does not address. In particular, characters of $\mathbb F_{p^k}$ lifted from $\mathbb F_p$ through the norm have Hasse–Davenport-related Gauss sums, and a proof for non-square fields must handle them.
