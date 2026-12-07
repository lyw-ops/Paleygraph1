# R311 numerical screen follow-up

Codex coordination session 01a2461f-3c56-7200-a827-4c7846e92df4, December 5, 2026. Finite binary64 diagnostics from the original R311 screen. The Claude report and its saved snapshot retain their original bytes.

## Large genuine and planted controls

The original screen had genuine prime baselines near five million sites and both planting signs at several subgroup sizes. Three further paired controls fill the gaps near the target ratios 0.85, 1.2 and 1.41. The primes were selected so the FFT lengths have small prime factors. Each row uses the original zero start, unit soft mark and horizon b=4T. The changed symbols are artificial reflections.

| p | d | d/sqrt(n) | Genuine N_b | Positive planting N_b | Negative planting N_b |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 9828001 | 1890 | 0.8526 | 2.82622 | 2.82522 | 2.82826 |
| 10125001 | 2700 | 1.2000 | 2.82799 | 2.79883 | 9.68174 |
| 9828001 | 3120 | 1.4075 | 2.82622 | 2.72542 | 26.99580 |

[Saved specifications and energies](paley-311-screen-takeover-planted.jsonl)

## Defects and greedy controls

Thirty additional defect rows reached the end of the original grid at n=498500 and 503384. With 128 flipped pairs within the planted subgroup, N_b was 2.834 and 2.841 in the seed-313 rows, against genuine 2.827 and 2.830 and coherent 19.274 and 65.565. Across the saved grids the loss of excess energy occurs as (1-|lambda|)T grows to a few units. The position and shape of the loss depend on the order and the subgroup. These rows extend the existing binary64 check of the saturation model.

At n=50400, the completed screened greedy run goes from N_b=2.79926 at zero to 2.97643 at 64 and 3.05347 at 128 flipped pairs. Three rows at matched budgets illustrate the separation.

| Subgroup order d | Changed pairs | Screened greedy N_b | Negative planting N_b |
| ---: | ---: | ---: | ---: |
| 280 | 81 | 2.99789 | 6.85339 |
| 315 | 78 | 2.99800 | 12.74214 |
| 450 | 121 | 3.04530 | 42.20144 |

For k=32,64,80,128 the greedy flipped-set additive energy was 0.989 to 1.007 times the random-mask mean. The largest nontrivial Fourier coefficient at each k was below the recorded random-mask maximum. Some small divisor classes showed local overrepresentation, including four pairs in a class with expected overlap 0.35 at k=64. These tests do not establish an optimizer or exclude non-subgroup obstructions.

[Defect rows](paley-311-screen-takeover-threshold.jsonl) · [Greedy path](paley-311-screen-takeover-greedy.jsonl) · [Flipped-set structure](paley-311-screen-takeover-structure.jsonl)

## Replay and scope

Use the original `paley-311-one-sided-controls-screen.py replay` subcommand on these row files with the single-thread environment documented in the Claude report. The takeover replay checked every 16th step of the completed greedy path plus its zero start (nine rows, maximum error 4.36e-14), the two recovered defect rows at k=128 with seed 311, and the large negative planting at p=10125001 and d=2700. All three latter terminal-energy checks matched exactly in binary64. Some optional larger defect and shape sweeps were still running or had not started. The supplement records the completed screens and leaves the asymptotic problem open.
