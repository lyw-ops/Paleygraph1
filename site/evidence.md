---
title: Computations and data
short_title: Data and replay
description: Reproduce the six-vertex example, download finite certificates and explore numerical tests of the Paley theta conjecture.
---

:::{div}
:class: paley-classic-intro

With $n=(p-1)/2$, how close are the [two theta values](./problem-26.md#the-conjecture) to $\sqrt n$? At $p=13$ they are $2$ and $3$. At $p=1{,}000{,}033$ we can [bound $\vartheta_+/\sqrt n$](#certified-data) between $1.00076969$ and $1.00088152$.
:::

[Certificates](#certified-data) bound values at the listed inputs. [Floating-point tests](#numerical-tests) help identify patterns to check. A proof of [Conjecture 26](./problem-26.md#the-conjecture) must cover all sufficiently large primes $p\equiv1\pmod4$.

(replay-example)=
## Reproduce the six-vertex example

With Git and Python 3.12 installed, start in a fresh directory.

```sh
git clone https://github.com/lyw-ops/Paleygraph1.git
cd Paleygraph1
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B python/theta.py --certify 5 13 41
```

Find the row for $13$. The columns `theta_complement` and `theta_local` should give approximately $2$ and $3$, respectively. Compare the rational bounds with the [six-cycle calculation](./problem-26.md#start-with-six-vertices). Their product $2\cdot3=6$ equals the number of vertices in the neighborhood.

{span .paley-sources}`[More replay examples](https://github.com/lyw-ops/Paleygraph1/blob/711031b9d1e7ccdafe4fd3a2329ed05149aca5d1/README.md#reproduce-the-computations) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/REPLAY.md) · [Data archive](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data)`

(certified-data)=
## Certified bounds

**A large prime.** At $p=1{,}000{,}033$ a rational trial vector and an outward interval calculation give
$$
1.00076969\le\frac{\vartheta_+}{\sqrt n}\le1.00088152.
$$
The [certificate](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/root-coupled-tail-29.md) bounds ordinary theta directly, independently of the floating-point method used to find the trial. [Saved intervals](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/root-coupled-tail-29-certified.jsonl)

**Theta values.** Compare the [rational enclosures for both signs](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/theta-certified.csv) at 20 primes through $1{,}997$ with [interval bounds from smoothing](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/smoothing-certified.csv) at 12 primes through $1{,}000{,}033$. The [prime-power calculations](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ns-universality-certified-194.md) cover $5^3$ through $5^7$, $7^2$, $13^2$ and $3^6$, with exact values at square orders.

**Optimal spectra.** The [eight-prime sample](./spectra.md#eight-prime-table) gives interval bounds for both signs from $97$ to $509$. At $97$, [four vertices of the optimal face](./spectra.md#optimal-face) attain the same objective with different entropies. [Bases, active sets and interval endpoints (JSON)](./assets/optimal-spectra.json)

**Polynomial degree.** The [degree experiment](./degree.md#degree-sample) bounds the least degree needed to recover a given share of the gain in a restricted family. [Thresholds at 18 primes (JSON)](./assets/degree-brackets.json)

**Witness repair.** Compare the [terminal margins at five primes and five square orders](./repair.md#repair-panel). The supplement also records the hypotheses and corrections behind the estimates. [R350–R370 record (JSON)](./assets/repair-record.json)

(finite-425-427)=
## Two tests of minus witnesses

The [minus program](./problem-26.md#two-complementary-linear-programs) maximizes the sum of a row $g$ with $g(1)=1$ and nonnegative Fourier transform. Away from $1$ it allows signed values only on $D_-$. Two experiments changed this support rule in opposite directions.

**[R425](./progress.md#r425) · Exploratory computation.** At 37 primes the test allowed leakage onto $D_+$ and sought to minimize $\sum_{x\in D_+}g(x)^2$ at a prescribed sum. Only the field masks were exact. The floating-point probes leave rank, optimality and uniqueness uncertified.

**[R427](./progress.md#r427) · Interval certificate.** Keep the original zeros and require one common nonnegative value on the elements of $D_-$ that are not fourth powers. The other allowed entries remain free. At $p=53$ the restricted maximum is at most $4.794348$, while a feasible unrestricted witness has sum $5.3295$. At $p=29,37,53,73$, outward bounds put the restricted maximum below $0.71\sqrt p$ and explicit unrestricted witnesses above it. These four comparisons leave open whether the restricted family achieves a smaller uniform gain.

(numerical-tests)=
## Floating-point tests

- **Prime and square comparisons.** R385 compared numerical LP solutions at 137 selected primes from 17,189 to 99,109 with subfield solutions at 28 square orders. The comparison did not establish a general structural distinction between prime and square optimizers.
- [Pair distances](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/paley-220-pair-spread-census-rows.csv) cover all 1,372 eligible primes through $25{,}000$. The distances alone cannot certify uniqueness of an optimum. [Census method and replay](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-optimal-pair-spread-census-220.md)
- [The two linear programs](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/theta-large.csv) give numerical theta values at primes up to $10{,}009$. The [Fourier witness data](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/witnesses.csv) reach $200{,}009$.
- [Two-vertex spectral measurements](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/paley-324-dispersion-proof-route-check.jsonl) reach $512{,}009$. The [spectral edge question](./campaign.md#campaign-target) asks for a uniform gap.

For the scope of the AI checks and the status of human review, see [how to read the record](./about.md#how-to-read).
