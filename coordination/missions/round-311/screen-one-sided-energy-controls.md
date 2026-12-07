# Proposed research mission: screen-one-sided-energy-controls

Coordinator record: coordination/round-310.json
Record SHA-256: 3e0552e2188d82cc8bfd90a83b1d9703009834d14cda4a49e6bf55d1ce2fa44f
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
At binary64, does N_b stay bounded on every ordinary control while it grows on the reversed ones, and are coherent negative subgroups the cheapest way to make it grow? (1) Tabulate E_b, N_b, P_b for genuine primes up to n about 5*10^6, for ordinary and reversed squares 103^2, 317^2, 1009^2, and for primes with a planted subgroup of either sign across d/sqrt(n) from 0.7 to 2. (2) For a planted negative subgroup with a random fraction of defects, locate where N_b starts to grow and compare with the saturation model 1-lambda of order 1/T. (3) Starting from genuine prime symbols at n between 5*10^3 and 5*10^4, search greedily over symmetric sign flips of the symbol for the largest N_b at budgets of k flipped frequency pairs, and compare the gain with a planted negative subgroup that changes the same number of frequencies; report the Fourier and divisor structure of the flipped sets.

## Why this call is worth making
The one-sided reading rests on four binary64 rows computed by the dispatcher. Before a proof effort depends on it, it needs an independent table and an adversarial search for obstructions that are not subgroups.

## Current proof obligation
For genuine primes p=1 mod 4, n=(p-1)/2, T=ceil(n^(1/3)), b=4T and the ordinary +K cold orbit from zero with the unit soft mark, decide whether N_b=sum over i!=0 of ((x_b(i))_-)^2=o(sqrt(T)) implies the credited first tail at every fixed threshold with the original R218-R220 definitions, and then prove N_b=o(sqrt(T)). The original credited tail, the R308 two-dual norm estimate, R287 (7), ordered Jacobi and ordinary theta stay open at their original quantifiers.

## Scope
Objects: q=1 mod 4 an odd prime power, n=(q-1)/2, K the real symmetric Paley convolution on the cyclic group of order n with K1=0 and K^2=I-J, ordinary multiplier +s with s(z)=chi_q(1-z) and s(1)=0, reversed multiplier -s. Cold orbit x_0=0, x_{t+1}=(x_t+K phi_t)/2, phi_t(0)=sqrt(4+x_t(0)^2), phi_t(i)=|x_t(i)| for i!=0, T=ceil(n^(1/3)), b=4T. N_b and P_b are the squared counting norms over i!=0 of the negative and positive parts of x_b; E_b=||x_b||^2. The target family is the genuine primes p=1 mod 4. Square orders and reversed multipliers are controls, not targets. Binary64 output is a diagnostic and proves nothing. Keep the original quantifiers of the credited first tail (every fixed eta>0, a=floor(sqrt(T)), warm floor 1/(nT)). Unreviewed context that may be read but must not be cited as accepted: coordination/drafts/round-309-localization-experiment.md (sha256 23d8592b62c4f10eb4d18d44a3c8b3a87c7950e5b95a9c0367ec95818cae9cac); coordination/drafts/round-309-localization-experiment.py (sha256 122ca862caa56bffc46da4201fa9bd5f0f72b6353bd33af1a54b71922406e3c8); coordination/drafts/round-309-localization-experiment.jsonl (sha256 e33e3253cfb7ca03ad37791942aa1fce3dd5c96afb3f9bf9fde6f195ec9f6db7); research/gpt-independent-affine-coset-review-297.md (sha256 36d432a3ee82375f2d51771acc936c3d3b3eafc29d6ecaa0bb43dd40b5077548); coordination/drafts/round-296-square-order-control.md (sha256 8401e4b04d63a90527679da8ad3f7670b75ff337f6b4ef3abfdc231cff10c669). All output is finite binary64 evidence. A flipped symbol is an artificial reflection operator, not the Paley operator of any field. Report seeds, sizes, and replay commands; save scripts and rows under the file prefix given in the brief. Do not infer an asymptotic statement from the table.

## How the result changes the next decision
- If supported: If N_b is bounded on every ordinary control and the search finds nothing cheaper than negative subgroups, the screen supports the one-sided criterion and the comb as the obstruction to exclude; the proof call result is read against this table.
- If refuted: If N_b grows on an ordinary control, or a flipped set that is not subgroup-like beats the planted subgroup at equal cost, record the explicit example as a new obstruction; the reduction in the proof call must then exclude it before round 312 builds on it.
- If inconclusive: If the sizes reached do not separate the cases, record the largest size and the observed trend, and do not use the screen as support.

## Shared proof obligations

- `cand:one-sided-cold-energy` — For genuine primes p=1 mod 4, n=(p-1)/2, T=ceil(n^(1/3)), b=4T, the ordinary +K cold orbit from zero with the unit soft mark satisfies N_b=sum over i!=0 of ((x_b(i))_-)^2=o(sqrt(T)) as p tends to infinity.

## Read these sources

- research/round-309-acceptance.json (SHA-256 0539f73314a5bc742420b8b6eaa66f1fc32e92ee801875217f77bdfc29456a66)
- research/round-310-acceptance.json (SHA-256 7ed786b7466c7eb5387fd2fb3f3ac3acfc5e02b612c0f25b6dc6905f8e358230)
- research/gpt-review-direct-optimizer-energy-308.md (SHA-256 333fcba253fcd6bc4837c0df623aa3ab21f7edbedff0fdf1617cf7ff381a009f)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

