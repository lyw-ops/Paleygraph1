# R346 worker brief: a fixed loss for low-energy Jacobi rectangles, or a barrier

You are the worker of round 346 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. The milestone is

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). Any proof must use an input that fails at squares.

## Where the record stands

Agent acceptance after independent agent audits; not human certification. Read the appended R345 report and its audit first.

- **Notation of R345.** `r = sqrt p`, `G` the character group of `Q` (cyclic of order `n`, written additively), `m = floor(n/r)`, `k(j) = r^(-1) sum_{x in Q} chi(1 - x) j(x)` (real, `|k| <= 1`), `R(A, B) = m^(-2) sum_{a in A, b in B} k(a - b)`, `E(A) = sum_t |A cap (A + t)|^2`.
- **Target JR** (open): for all large `p` and all `A, B` in `G` with `|A| = |B| = m`, `|R(A, B)| <= 1 - 10^(-40)`. JR implies S1 of `research/claude-dispersion-proof-route-324.md` at effective support at most `r/2` for every probability law (R345 report, Section 4.7).
- **Proved in R345** (Theorem R345, audited): if `|R(A, B)| >= 1 - 10^(-40)` then there is a subgroup `H` of order below `10^(-4) m` with all overlaps outside `H` at most `0.5001 m`, and `E(A), E(B) < 0.501 m^3`. The prime input is R342 Corollary F (`research/claude-weighted-wronskian-342.md`, Section 4.3), a one-sided bound on the Rayleigh quotient of flat signed vectors on at most `K sqrt p` points, made two-sided by a nonsquare dilation (audit correction C1).
- **The audit's judgment.** This step excludes only additively structured rectangles. The generic rectangle has `E(A)/m^3 = o(1)`. There JR is a bilinear bound for the Jacobi-sum kernel at `|A||B|` of order `p`, exactly the scale at which orthogonality gives only `|R| <= n/(m r) = 1 + O(1/m)`. No technique on record crosses this. The worker's proposed next step JR45 (energy at most `0.45 m^3`) would not change the assessment.
- **Squares.** At `q = r^2` the norm-one circle with its quadratic character gives `|R| = 1` exactly for disjoint `A, B` of size exactly `m` (audit C4).
- **Numerics.** Largest `|R|` found by alternating optimization: 0.47, 0.40, 0.44 at `p = 4001, 9973, 10009`; the optimizers have energies between 0.05 and 0.23 times `m^3`.

## Your task

**Main statement (LE).** Prove or refute: there are fixed `eta > 0` and `delta > 0` such that for all large primes `p = 1 mod 4` and all `A, B` in `G` with `|A| = |B| = m` and `E(A), E(B) <= eta m^3`,

`|R(A, B)| <= 1 - delta.`

Wanted, in order of preference:

- **(A)** a full proof of (LE), or of a fixed loss on a named low-energy class that contains the generic rectangle (for example all sets with every nonzero overlap at most `eta m`, or all sets with `E <= eta m^3` that are not within a stated distance of a coset structure);
- **(B)** a refutation of (LE) at primes, or a **barrier**: a model (a kernel and a group, or a family of fields) that satisfies every input you list, with its exact hypotheses, yet has low-energy rectangles with `|R|` tending to 1. The list must include the entry cap `|k| <= 1`, the near-isometry of the kernel (R345 report, (6)), equidistribution of `k` as cited (Katz; Kunisky, arXiv:2303.16475, Theorem 3.9), R342 Corollary F and R342 line B2 as stated in the appended files, and the R341 inputs if you can state them from the appended material. Say exactly which recorded input the model violates, if any. The square model itself is a barrier only if you show that no recorded prime-specific input excludes its low-energy rectangles at primes;
- **(C)** the strongest partial estimate you can prove, with the exact inequality at which it fails and a test at primes `p <= 10^4` that could check it numerically.

Start by deciding the square case precisely: at `q = r^2`, do **low-energy** rectangles with `|R|` near 1 exist (the norm-one circle is a coset structure; what are the energies of the extremal `A, B` there, and can they be made low-energy)? The answer tells you whether a low-energy loss could even be field-general, and what the prime-specific input must do.

## Rules

- Every step says where it fails on squares `q = r^2`, or states that it is field-general. A chain of field-general steps cannot give the loss unless squares have no low-energy near-maximal rectangles; if that is the case, prove it and say so plainly, since it changes the nature of the problem.
- Not acceptable: JR45 or any statement about rectangles with energy a fixed fraction of `m^3` only; a restatement of JR, S1 or U(c); a statement about a single Jacobi sum; replacing the distribution of differences `a - b` by the uniform measure and citing equidistribution.
- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference and hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature first (bilinear forms with Jacobi or Gauss sums, Kloosterman-type bilinear bounds below the Polya-Vinogradov range, large sieve inequalities for characters of `F_p^*` restricted to short sets) and give exact references with hypotheses. If a published theorem settles (LE), say so.
- Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.
- **Stop rule of the campaign:** if this round gives neither a fixed loss on a low-energy class nor a new input that fails at squares and is usable for a later step, the JR campaign stops. Say in your verdict which of these you deliver.

## Output format

1. Verdict in at most ten lines: (A), (B) or (C); what is proved; the stop-rule outcome.
2. The square case: low-energy rectangles at `q = r^2`.
3. Literature findings with references.
4. Statements and full proofs.
5. Cited inputs with status, and the exact place of every gap.
6. If (C): the open lemma, stated so that it can be checked or attacked directly, and whether one further round can decide it.

## Working rules (single call, no repository access)

- All the material you need is appended below this brief, each file under a line `===== FILE: path =====`. Cite files by those paths and sections.
- You may search the web for published theorems; give exact references.
- Write your answer in English, with no Chinese characters and no fullwidth punctuation. It will be saved as `research/gpt-jr-low-energy-346.md`; end it with a section `## Verdict`.
- Mission export with the question, scope and outcome branches: `coordination/missions/round-346/gpt-jr-low-energy-346.md` (appended).
