---
title: Computations
description: Certified and floating-point computations of theta and related quantities, with the scripts that reproduce them.
---

Every table is in the repository with the script that produced it. The [replay guide](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/REPLAY.md) gives the commands and states which results are exact, which use outward intervals and which are floating point.

(side-certified)=
## Certified values

| Dataset | Range | Method | Source |
| --- | --- | --- | --- |
| Theta on both sides | 20 primes up to $1997$ | Rational enclosures from rounded Fourier rows | [theta-certified.csv](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/theta-certified.csv) |
| Theta brackets from smoothing | 12 primes up to $1{,}000{,}033$ | FFT candidates checked with interval arithmetic | [smoothing-certified.csv](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/smoothing-certified.csv) |
| Odd prime powers | $5^3$, $13^3$, $5^5$, $17^3$, $29^3$, $37^3$, $41^3$, $5^7$ | Rational enclosures and smoothing brackets, agent-audited | [R194 report](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ns-universality-certified-194.md) |
| Square orders | $7^2$, $13^2$, $3^6$ | Exact values $r-1$ and $(r+1)/2$ | [R194 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-194-acceptance.json) |

(side-floating)=
## Floating-point tables

| Dataset | Range | Source |
| --- | --- | --- |
| Theta from two independent LPs | primes up to $10009$ | [theta-large.csv](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/theta-large.csv) |
| Restricted Fourier witnesses | primes up to $200009$ | [witnesses.csv](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/witnesses.csv) |
| Static pair-spread census | 1,372 primes up to $25{,}000$ | [R220 census](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-optimal-pair-spread-census-220.md) |
| Unrestricted dispersion minima | 14 primes up to $32009$, squares as controls | [R323 output](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/paley-323-unrestricted-dispersion-check.jsonl) |
| Spectral edge of the two-vertex localization | primes $4001$ to $512009$, squares as controls | [R324 output](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/paley-324-dispersion-proof-route-check.jsonl) |

{span .paley-sources}`[Data directory](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data) · [Python catalogue](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/PYTHON.md) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/REPLAY.md)`
