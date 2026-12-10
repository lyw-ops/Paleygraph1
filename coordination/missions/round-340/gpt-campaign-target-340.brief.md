# R340 worker brief: choose a campaign target toward (G) and attack its first step

You are the worker of round 340 of a research project on the Lovasz theta function of Paley local graphs. You work in a single call with no access to the repository. The files you need are appended below this brief under lines of the form `===== FILE: path =====`. Web search is available. Write in English.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)` and `theta_- = theta(H)`; `H` is vertex-transitive, so `theta_+ theta_- = n`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. Conventions and the Fourier form of the program are in the appended `research/fourier.md`. The long-range target is Conjecture 26 (`theta_+ ~ sqrt(p/2)`).

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (appended `research/square-order-control.md`). **Any proof of (G) must use an input that fails at squares.**

## Why this round is different

Rounds 318 to 339 removed or weakened no proof obligation. Each asked one question for one round, and the last audit (appended R339 audit, Judgment) found no paying one-round question. The project now runs a **campaign**: one barrier lemma, a budget of a few rounds, a stop rule. You choose the target, and in this same call you attack its first step. A route verdict or a survey alone is not an acceptable answer.

The R339 audit lists inputs known to fail at squares that the record has not exhausted: Redei and direction theorems at primes, the Stohr-Voloch range in Szonyi's extension, Burgess-type short character sums, sum-product and energy bounds in `F_p` (no subfields), and an exception-tolerant or weighted Hanson-Petridis/Stepanov method. The appended route table records what has been tried: read Sections 1 to 4 and filters 1 to 13 before choosing. Row C25 (direction multiplicity, order `p` known against `p^(3/2)` needed) is one recorded gap; you are not bound to it.

## Your task

1. **Choose the target** (at most 25 lines in all for this part):
   - the target lemma, stated as an inequality with explicit exponents or constants;
   - the exact chain by which it pays toward (G): which recorded sufficient statement (C16, C18, C24/RNC/M1, or a new one) it implies, citing the appended file and place;
   - the input that fails at squares, and the precise reason the lemma is false or unproved at `q = r^2`;
   - why it passes the route-table filters, in particular filter 13 (not a restatement of a recorded obligation);
   - the first step, a statement one round can prove or refute; the next two steps; a budget of at most four further rounds; a stop rule saying which outcome ends the campaign.
2. **Attack the first step to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for the method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives (G).
- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature for your target first and give exact references. If the target or (G) is already known, say so with the reference; that settles the round.
- A reformulation of (G) or of a recorded obligation is not an answer. Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: target chosen; first step; (A), (B) or (C) and what is proved.
2. Campaign plan (the items of task 1).
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.
