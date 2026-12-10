# R341 worker brief, line D: Burgess short sums and sum-product estimates toward a strict saving in C16

You are the worker of line D of round 341 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)` and `theta_- = theta(H)`; `H` is vertex-transitive, so `theta_+ theta_- = n`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. Conventions and the Fourier form of the program are in `research/fourier.md`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`).

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). **Any proof of (G) must use an input that fails at squares.**

## Why this round is different

Rounds 318 to 340 removed or weakened no proof obligation. The user decided to attack from several directions in parallel. Round 341 runs four independent lines, one per family of tools known to fail at squares: (A) exception-tolerant or weighted Hanson-Petridis/Stepanov polynomial methods, (B) direction theorems at primes, (C) cross-ratio energy and Bourgain-type expansion, (D) Burgess short sums and sum-product estimates. You work on one line. Inside your tool family the choice of target is yours, not the coordinator's. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.

## Line D: your tool family and the record

Tool family: Burgess-type bounds for short character sums (and their multilinear, Karatsuba, Chang and Hanson forms for sums over sumsets or products of intervals), and sum-product or additive/multiplicative energy estimates in `F_p` that need the absence of subfields. Both fail at `q = r^2`.

Paying statement on record: **C16**, the free codegree PSD completion. A fixed gain `limsup c_free(p)/p < 1/8` at primes gives (G). Read, at the source:

- `research/gpt-free-nonedge-support-202.md` and `research/native-claude-audit-202.md` (definition of the free completion, `c_free`, and the proof of `limsup c_free/p <= 1/8`, which only reproduces the benchmark);
- `coordination/roadmaps/psd-fourier-reassessment-after-r217.md` (why the line was put on hold after R207 to R217, and what was tried: clique-supported duals, coset and interval indicator deficits, clique-trace second moments; the notes are `research/gpt-*-207.md` to `research/gpt-*-217.md` with their audits);
- row C16 and filters 1 to 13 of `research/claude-route-status-audit-332.md`. Recorded cap: `c > p/192` for this formula, so the route can give (G) but not Conjecture 26. Recorded missing input: a strict limsup saving at primes; "a new separation certificate derived from the simultaneous non-edge zero constraints".

No round has applied Burgess or sum-product inputs to C16. You choose the target: a strict-saving lemma for C16, a sub-step of it, or, if you find after reading the record that this family cannot reach C16, another recorded sufficient statement for (G) that it does reach (say which, and why C16 is out of reach, with proof). Burgess saves only on intervals or structured sets of length above `p^(1/4 + eps)`; say explicitly which short or structured sums occur in your target and why they are in a range where the bound is nontrivial.

## Your task

1. **Choose the target** (at most 25 lines for this part):
   - the target lemma, stated as an inequality with explicit exponents or constants;
   - the exact chain by which it pays toward (G): which recorded sufficient statement it implies, citing file and place;
   - the input that fails at squares, and the precise reason the lemma is false or unproved at `q = r^2`;
   - why it is not a restatement of a recorded obligation (filter 13 of the route table in `research/claude-route-status-audit-332.md`) and passes filters 1 to 12;
   - the first step, a statement one round can prove or refute; the next two steps; a stop rule saying which outcome ends the line. **Check the stop rule against the best known bounds**: say what known tools already give for the quantity in the rule, and make sure the rule cannot be met by those tools alone. (The R340 stop rule failed exactly this test.)
2. **Attack the first step to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for a stated method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives (G).
- Label every statement: [P] proved here in full, [C] cited (file and place, or a published theorem with exact reference and its exact hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature for your target first and give exact references. If the target or (G) is already known, say so with the reference; that settles the round.
- A reformulation of (G) or of a recorded obligation is not an answer. Do not trust this brief's summary over the source files; if they disagree, follow the files and say so.

## Working rules (Claude worker with repository access)

- The repository root is the current working directory. Read `AGENTS.md` first. Every file you write is in English, with no Chinese characters and no fullwidth punctuation.
- You are a research worker, not the coordinator. Do not export missions, start sessions or agents, or edit anything under `coordination/`, any acceptance record, or any existing research note.
- You write only `research/claude-burgess-free-completion-341.md` and, if you compute, scripts named `research/paley-341-burgess-*.py`. Save the report to its path early and keep it updated as you go; a result that exists only in your context is lost. End the report with a section `## Verdict`.
- Computations use the repository `.venv` (`.venv/bin/python`). Run anything longer than about two minutes in the background. Integer or exact arithmetic where you claim an exact check; say so when a number is floating point.
- You may search the web for published theorems (public pages only; send no repository content).
- Mission export with the question, scope and outcome branches: `coordination/missions/round-341/fable-burgess-free-completion-341.md`. Read it after this brief.
- Your final message to the coordinator is at most twelve lines: target, outcome (A), (B) or (C), what is proved, the open lemma, the report path. No long derivations in the final message.

## Output format

1. Verdict in at most ten lines: target chosen; first step; (A), (B) or (C) and what is proved.
2. Line plan (the items of task 1), including the stop rule and what known bounds give for it.
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.
