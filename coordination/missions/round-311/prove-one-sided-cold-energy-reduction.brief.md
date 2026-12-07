# Brief: prove-one-sided-cold-energy-reduction (round 311)

You are a research session of the Paley project with fresh context. The repository is /Users/lyuyuwei/Paley. You do mathematics; you do not coordinate, dispatch or accept anything.

## Before you start

Read `AGENTS.md` and `docs/WORKFLOW.md`. Then read the mission below and its listed sources. Do not open `coordination/shared-obligations/`, `coordination/round-311-inflight.json` or the other mission in `coordination/missions/round-311/`.

## Files you own

- Write your report to `research/gpt-one-sided-cold-energy-reduction-311.md`. Save it early and keep it current while you work; an unsaved result is lost.
- Optional checks go in files named `research/paley-311-one-sided-reduction-*.py`, with any output next to them under the same prefix. Run Python as `.venv/bin/python -B`. Set `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`. Keep any single run under ten minutes.
- Touch no other file. Do not run git commands that change anything. Every file you write is in English, with no Chinese characters.

## How to report

- State each claim with its hypotheses and quantifiers. Separate three kinds of support and label each: mathematical proof, exact or outward-interval computation, binary64 diagnostic.
- For parts (a), (b) and (c) of the question give a separate verdict: supported, refuted or inconclusive, with the first unproved step named when inconclusive.
- For every input you propose in (c), report the two control tests required by the scope: does it hold for the ordinary multiplier at square orders, and does it fail for the reversed multiplier at square orders. An input that passes both ways cannot prove the bound; say so.
- Useful exact facts you may use and should re-derive rather than trust: for any operator K of the stated kind, the cold orbit of -K is the negative of the cold orbit of K off the mark convention, so N_b for -K equals P_b for K; check this, including at the marked coordinate. If the symbol equals eps on every nonzero frequency of a subgroup of order d, then K commutes with averaging over residue classes modulo d and acts as eps(I-jj*) on functions of period d.
- A finite check, a conditional criterion or a failed sufficient bound leaves the first gate open. Do not claim the gate, and do not present an agent assessment as acceptance.
- End the report with a section `## Verdict` that lists the three verdicts, the exact statement proved, and the remaining gap.

## Mission

# Proposed research mission: prove-one-sided-cold-energy-reduction

Coordinator record: coordination/round-310.json
Record SHA-256: 3e0552e2188d82cc8bfd90a83b1d9703009834d14cda4a49e6bf55d1ce2fa44f
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
(a) Does N_b=o(sqrt(T)) through the genuine primes imply the credited first tail at every fixed threshold, with the original R218-R220 hinge and credits? (b) Let a reflection operator of the above kind have symbol equal to one sign eps on every nonzero frequency of a subgroup of order d, with m=n/d<=(1-kappa)sqrt(n). Prove or refute, without any numerical hypothesis on the marked component: the mean of x_b over the comb of m points has sign eps and size at least c*b/m, so that the excess energy of order b^2/m lies in P_b when eps=+1 and in N_b when eps=-1. (c) Derive the exact one-step balance for N_t on the ordinary orbit and name the first estimate that would give N_b=o(sqrt(T)) on the primes.

## Why this call is worth making
The energy criterion has been the direct route since R301 and removed no obligation in R302-R310. It is false at square orders, where the first tail holds numerically on the ordinary side. If the tail only needs the negative part, the route has been asking for more than the gate needs, and for something no field-general input can give.

## Current proof obligation
For genuine primes p=1 mod 4, n=(p-1)/2, T=ceil(n^(1/3)), b=4T and the ordinary +K cold orbit from zero with the unit soft mark, decide whether N_b=sum over i!=0 of ((x_b(i))_-)^2=o(sqrt(T)) implies the credited first tail at every fixed threshold with the original R218-R220 definitions, and then prove N_b=o(sqrt(T)). The original credited tail, the R308 two-dual norm estimate, R287 (7), ordered Jacobi and ordinary theta stay open at their original quantifiers.

## Scope
Objects: q=1 mod 4 an odd prime power, n=(q-1)/2, K the real symmetric Paley convolution on the cyclic group of order n with K1=0 and K^2=I-J, ordinary multiplier +s with s(z)=chi_q(1-z) and s(1)=0, reversed multiplier -s. Cold orbit x_0=0, x_{t+1}=(x_t+K phi_t)/2, phi_t(0)=sqrt(4+x_t(0)^2), phi_t(i)=|x_t(i)| for i!=0, T=ceil(n^(1/3)), b=4T. N_b and P_b are the squared counting norms over i!=0 of the negative and positive parts of x_b; E_b=||x_b||^2. The target family is the genuine primes p=1 mod 4. Square orders and reversed multipliers are controls, not targets. Binary64 output is a diagnostic and proves nothing. Keep the original quantifiers of the credited first tail (every fixed eta>0, a=floor(sqrt(T)), warm floor 1/(nT)). Unreviewed context that may be read but must not be cited as accepted: coordination/drafts/round-309-localization-experiment.md (sha256 23d8592b62c4f10eb4d18d44a3c8b3a87c7950e5b95a9c0367ec95818cae9cac); coordination/drafts/round-309-localization-experiment.py (sha256 122ca862caa56bffc46da4201fa9bd5f0f72b6353bd33af1a54b71922406e3c8); coordination/drafts/round-309-localization-experiment.jsonl (sha256 e33e3253cfb7ca03ad37791942aa1fce3dd5c96afb3f9bf9fde6f195ec9f6db7); research/gpt-independent-affine-coset-review-297.md (sha256 36d432a3ee82375f2d51771acc936c3d3b3eafc29d6ecaa0bb43dd40b5077548); coordination/drafts/round-296-square-order-control.md (sha256 8401e4b04d63a90527679da8ad3f7670b75ff337f6b4ef3abfdc231cff10c669). For (b) the operator is any real symmetric circulant with K1=0, K^2=I-J and the stated coherent subgroup; state separately what follows for the genuine ordinary and reversed square-order operators. For (c), every proposed input must be tested against two controls and the test reported: it must hold for the ordinary multiplier at square orders, and it must fail for the reversed multiplier at square orders. An input that also holds for the reversed square cannot prove the bound. Do not assume E_b=o(sqrt(T)). Do not claim the first gate.

## How the result changes the next decision
- If supported: If (a) and (b) hold, the one-sided criterion replaces E_b=o(sqrt(T)) as the direct sufficient criterion, the two-dual norm estimate is set aside as stronger than needed and false at squares, and round 312 attacks the first estimate named in (c).
- If refuted: If (a) fails, or the excess is not one-sided, the one-sided reading is withdrawn with the exact term that defeats it, the energy criterion stays as stated, and round 312 returns to the review of which arithmetic input the energy criterion needs.
- If inconclusive: Record the first unproved step with its exact hypotheses. Round 312 is then chosen from the numerical screen: retry only if the screen supports the one-sided reading on every ordinary control.

## Shared proof obligations

- `cand:one-sided-cold-energy` — For genuine primes p=1 mod 4, n=(p-1)/2, T=ceil(n^(1/3)), b=4T, the ordinary +K cold orbit from zero with the unit soft mark satisfies N_b=sum over i!=0 of ((x_b(i))_-)^2=o(sqrt(T)) as p tends to infinity.

## Read these sources

- research/round-309-acceptance.json (SHA-256 0539f73314a5bc742420b8b6eaa66f1fc32e92ee801875217f77bdfc29456a66)
- research/round-310-acceptance.json (SHA-256 7ed786b7466c7eb5387fd2fb3f3ac3acfc5e02b612c0f25b6dc6905f8e358230)
- research/gpt-isolated-audit-220.md (SHA-256 467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58)
- research/gpt-review-direct-optimizer-energy-308.md (SHA-256 333fcba253fcd6bc4837c0df623aa3ab21f7edbedff0fdf1617cf7ff381a009f)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

