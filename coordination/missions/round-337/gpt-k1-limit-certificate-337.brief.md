# R337 worker brief: construct the K1 limit certificate, statement (M)

You are the proof worker of round 337 of a research project on the Lovasz theta function of Paley local graphs. This is a proof attempt on one stated problem. It is not a route review: do not propose other routes, do not rank options and do not restate the problem in another language. You work in a single call with no access to the repository. The files you need are appended below this brief under lines of the form `===== FILE: path =====`. Write in English.

## The problem

Notation is that of the appended R336 report `research/claude-k1-limit-energy-336.md` (Sections 0 to 2): `q = 1 mod 4` a prime power, `n = (q-1)/2`, `K` the real symmetric operator on even vectors over `Z_n` with `K 1 = 0` and `K^2 = I - J`, the vector `x`, the normalized norm `||.||_{2,n}`, the cold orbit at zero floor and its energy `E_N(q)`.

**Statement (M)** (Proposition F5 of the report). Along all prime powers `q = 1 mod 4` there are real even vectors `h_q` with

1. `sup_q ||h_q||_{2,n} < infinity`,
2. `||K h_q + h_q||_{2,n} -> 0`,
3. `liminf h_q(0)/sqrt n >= 0`,
4. `||(1 - x + h_q)_- 1_{k != 0}||_{2,n} -> 0`.

By Theorem F4 and Proposition F5 of the report, audited in the appended audit, (M) is equivalent to K1: `sup_N limsup_q E_N(q) < infinity`. The report found neither a construction nor an obstruction.

**Your task: prove (M) or refute it.** A complete answer is one of:

- (A) an explicit sequence `h_q` with a complete proof of 1 to 4 for all prime powers `q = 1 mod 4`, and the resulting bound on `sup_N limsup_q E_N`;
- (B) a proof that (M) fails, hence that K1 fails.

## The first decidable case, to settle before anything else

The audit (its Section 5) points out that the level-one joint law is on record: `research/parallel-graph-shapes-23.md`, paragraph "Joint support and the LP", gives the joint limit law of `x` and the fields `Y_m = K T_m(x)` as `q -> infinity`. So the following is decidable with recorded inputs and was not attempted in R336:

**(M1)** Is there a sequence satisfying (M) in the level-one class, that is `h_q = a(x) + sum_m c_m K T_m(x)` (or `a(x) + K b(x)`) with `a`, `b` fixed continuous functions on the support of `x`, or limits of such in normalized l2 that keep condition 1?

Decide (M1): give the construction with proof, or prove that no level-one sequence satisfies 1 to 4 and state the exact inequality that fails. If level one is excluded, state the same question one level up (fields `K F(x, Y_1, Y_2, ...)`), say which joint law it needs, check whether the appended round-32 nested law (`research/joint-law-32.md`) or the pass 13 package (`research/parallel-fixed-width-13.md`) supplies it, and go as far as proof allows.

An unchecked remark by the coordinator, to be verified or discarded, not assumed: since `K^2 = I - J`, a level-one row with condition 2 should have the form `h = (I - K) a(x) + c + o(1)`, and if `K a(x)` is asymptotically independent of `x`, condition 4 becomes a pointwise comparison between `1 - x + a(x) + c` and the essential supremum of the limit law of `K a(x)`. If this is right, (M1) reduces to a one-variable extremal problem on the recorded law. Conditions 3 and 4 treat the root `k = 0` separately; do not lose the root term `h_q(0)`, which is of size `sqrt n` times a mean.

## Finite readings (data, not proof)

At primes up to `10^7` the energy `E_N` is flat at 7.41 to 7.42 from `N` about 128, and `||z_64||^2` tends to about 5.65697, compatible with `4 sqrt 2 = 5.656854`. Squares agree with primes at fixed depth. If your construction explains `4 sqrt 2`, say so; do not spend effort on it otherwise.

## Rules

- Field-general by design. Every step must hold on ordinary and reversed primes and on squares `q = r^2`. Say explicitly where each cited input is stated for all prime powers and where a characteristic restriction could hide. Nothing about primes alone is asked.
- Label every statement: [P] proved here in full, [C] cited (give the appended file and place, or a published theorem with exact reference), [N] numerical or heuristic. A step you cannot prove is marked as a gap; do not smooth it over.
- Use only: the appended files, and published theorems cited precisely (web search is available for checking references such as Katz's convolution and monodromy theorems). The appended round-23 law is an early-pass record whose proof was not rechecked by the R336 audit; if your argument depends on it, state exactly which part (which moments, which independence, which supports) you use.
- A reformulation of (M) is not an answer. If you can decide neither (M) nor (M1), return the strongest statement you fully proved and the single inequality you could not prove, stated so that it can be the question of the next round.
- Do not trust this brief's summary over the appended files. If they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: (M) proved, refuted or open; (M1) decided yes, decided no or open; what is proved.
2. Statements and full proofs.
3. The list of cited inputs with their status, and the exact place of every gap.
4. One page at most: the single next inequality if the problem stays open.
