# R342 worker brief, line A2: a weighted Wronskian Stepanov scheme toward U(c)

You are the worker of line A2 of round 342 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`); the milestone is

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). Any proof must use an input that fails at squares.

## Where the record stands after R341

R341 (agent acceptance after independent audits; not human certification) proved at primes, by two independent methods:

- **Line A** (`research/claude-weighted-stepanov-341.md`, audit `research/claude-independent-audit-weighted-stepanov-341.md`): Theorem W, a Wronskian (determinant of `rho + 1` Hanson-Petridis polynomials) Stepanov inequality; prime input: exact degrees, `d + kappa` below the characteristic. Corollaries M (M1), R and RNC (for every `eps_0 < (2 - sqrt 3)/4`), and a character-sum form, Corollary S. Its proposed next step, Lemma 2L (two-level test functions), has an unsound stop rule (audit correction C3: a saving at small weights follows from known tools by perturbation).
- **Line B** (`research/gpt-direction-theorems-341.md`, audits `research/claude-independent-audit-direction-theorems-341.md` and `research/claude-second-audit-direction-theorems-341.md`): inequality (1) from the full rank of a `(k+1)`-column matrix of high coefficients of Redei remainders; prime input: zero derivative and degree below `p` force constancy. C25, M1 and RNC; the second audit's sharpening (1') gives a robust Hanson-Petridis bound at constant `1/sqrt 2`.

What remains between this and (G) is the a = 2 spectral edge **U(c)** and the diffuse half of C24 (`research/claude-dispersion-proof-route-324.md`; `research/claude-route-status-audit-332.md`, rows B3 to B5 and C24). Definition (`research/claude-a2-spectral-edge-325.md`, Section 0): `D = D_+ = {x : chi(x) = chi(1 - x) = 1}`, `M = [chi(x - y)/sqrt p]` for `x, y in D`;

**U(c):** there are `c > 0` and `p_0` with `lambda_max(M) <= 1 - c` for all primes `p = 1 mod 4`, `p >= p_0`; equivalently `<f, M f> <= (1 - c)||f||^2` for every `f : D -> C`.

Known: `||M|| <= 1`; R325 Theorems A and B (the all-ones direction creates no outlier; U(c) is equivalent to the centred statement); Theorem C (conditional on Kunisky's Conjecture 1.9 at a = 2); Theorem D (`lambda_max(M_p) < 1` at every prime, qualitative, no rate); Proposition E (trace proofs need degree at least `log|D|/log 4` and no term-by-term bound valid over all fields proves U). R324 Proposition D: U(c) implies a robust clique bound, so RNC is the indicator shadow of U(c); the R341 audits record that the indicator case of U(c) is now proved and U(c) itself is open. Both R341 auditors name the weighted extension (functions in place of indicators) as what separates RNC from U(c). At squares `lambda_max(M) -> 1` (R325 identity (1.1)).

## This round

The user chose U(c) in weighted form as the target of round 342. Two lines run in parallel, one per R341 method: A2 extends the Wronskian scheme (Claude), B2 extends the Redei minor (GPT). You work on one line. Inside your method family the choice of target is yours. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.

## Your task

1. **Choose the target** (at most 25 lines):
   - the target lemma: a class `F` of test functions on `D` strictly larger than indicators of subsets (for example nonnegative `f`, `f` with at most `K` distinct values, `f` with a bounded ratio of nonzero values, or a weighted point-set inequality whose specialization bounds `<f, M f>`), and the inequality `<f, M f> <= (1 - c_F)||f||^2` for `f in F` with explicit `c_F > 0`, uniformly in large primes;
   - the exact chain to U(c): which reduction from a general real or complex `f` (sign changes, phases, many levels) still remains, and whether that reduction is itself a restatement of U(c);
   - the input that fails at squares, and why the target is false or unproved at `q = r^2`;
   - why it is not a restatement of a recorded obligation (filter 13 of the route table) and passes filters 1 to 12 (in particular filter 4: no trace or moment proof with term-by-term bounds valid over all fields);
   - the first step, a statement one round can prove or refute; the next two steps; a **stop rule checked against known bounds**: state what the indicator case, `||M|| <= 1`, R325 Theorems A to D, and perturbation from the indicator case at small weights already give for the quantity in the rule, and make sure the rule cannot be met by those tools alone. The R340 rule and the R341 Lemma 2L rule both failed this test.
2. **Attack the first step to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for a stated method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives (G).
- Label every statement: [P] proved here in full, [C] cited (file and place, or a published theorem with exact reference and its exact hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature for your target first and give exact references. If the target or U(c) is already known, say so with the reference; that settles the round.
- A reformulation of U(c) or of a recorded obligation is not an answer. Do not trust this brief's summary over the source files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: target chosen; first step; (A), (B) or (C) and what is proved.
2. Line plan (the items of task 1), including the stop rule and what known bounds give for it.
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.

## Line A2: your method family

Wronskian, Stepanov and Hanson-Petridis polynomial methods as in R341 line A: auxiliary polynomials built from the test function, determinants of several of them, and orders of vanishing counted at the points of `D` or of a shifted set, with the prime-specific input that degrees stay below the characteristic. Weights may enter through multiplicities, through coefficients of the auxiliary polynomials, through level sets, or through a dyadic decomposition, as you choose. Read R341 line A in full, its audit (especially Section 1.6, the corrections C1 to C4, and the comparison with line B), and R326 Proposition 2 and Lemmas 3 to 5 and R327 Proposition R for the barred method class.

## Working rules (Claude worker with repository access)

- The repository root is the current working directory. Read `AGENTS.md` first. Every file you write is in English, with no Chinese characters and no fullwidth punctuation.
- You are a research worker, not the coordinator. Do not export missions, start sessions or agents, or edit anything under `coordination/`, any acceptance record or any existing research note.
- You write only `research/claude-weighted-wronskian-342.md` and, if you compute, scripts named `research/paley-342-wronskian-*.py`. Save the report to its path early and keep it updated as you go; a result that exists only in your context is lost. End the report with a section `## Verdict`.
- Computations use the repository `.venv` (`.venv/bin/python`). Run anything longer than about two minutes in the background and wait for it before you end. Integer or exact arithmetic where you claim an exact check; say so when a number is floating point.
- You may search the web for published theorems (public pages only; send no repository content).
- Mission export with the question, scope and outcome branches: `coordination/missions/round-342/opus-weighted-wronskian-342.md`. Read it after this brief.
- Your final message to the coordinator is at most twelve lines: target, outcome (A), (B) or (C), what is proved, the open lemma, the report path.
