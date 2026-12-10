# R341 worker brief, line B: direction theorems at primes toward C18 and C25

You are the worker of line B of round 341 of a research project on the Lovasz theta function of Paley local graphs. You work in a single call with no access to the repository. The files you need are appended below this brief under lines of the form `===== FILE: path =====`. Web search is available. Write in English.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)` and `theta_- = theta(H)`; `H` is vertex-transitive, so `theta_+ theta_- = n`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. Conventions and the Fourier form of the program are in `research/fourier.md`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`).

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). **Any proof of (G) must use an input that fails at squares.**

## Why this round is different

Rounds 318 to 340 removed or weakened no proof obligation. The user decided to attack from several directions in parallel. Round 341 runs four independent lines, one per family of tools known to fail at squares: (A) exception-tolerant or weighted Hanson-Petridis/Stepanov polynomial methods, (B) direction theorems at primes, (C) cross-ratio energy and Bourgain-type expansion, (D) Burgess short sums and sum-product estimates. You work on one line. Inside your tool family the choice of target is yours, not the coordinator's. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.

## Line B: your tool family and the record

Tool family: direction theorems in `AG(2, p)` at primes. Redei and Megyesi; Lovasz and Schrijver (a set of `p` points determining exactly `(p+3)/2` directions is affinely equivalent to the graph of `x^((p+1)/2)`); Blokhuis, Ball, Brouwer, Storme and Szonyi; Szonyi's extension to sets of size `p - k` and its Stohr-Voloch range; Gacs; direction and slope bounds for Cartesian products `A x B` in `F_p` (Di Benedetto, Solymosi and White, and later work). At `q = r^2` these fail: Baer subplanes and subfield graphs determine few directions.

Paying statements on record (appended files; read rows C18, C25, A7 and filters 1 to 13 of the route table):

- **C18.** An independent set `C` in the strong square `H boxtimes H` with `(1/2 + eps) n` words for a fixed `eps > 0` and all large primes gives (G), since `alpha(H boxtimes H) <= theta_-^2` and `theta_+ theta_- = n`. Known: every independent `C` has at most `(1 + o(1)) n` words (R203); `n/2 + 1` words by augmenting a line (R204); matchings on curves of degree `o(p^(1/4))` are capped at `n/2 + 1` (R204); codes near a line are capped (R339, field-general); restrictions of maximum ambient codes give `(p-1)/4` words (R330, row A7). No construction with fixed `eps`, and no barrier for general codes. A code is a set of points of `Q x Q` in which every two points differ by a vector that is not "square or zero in both coordinates": this is a statement about the directions and difference patterns determined by a point set, which is why this tool family is assigned to it.
- **C25.** A capped direction-multiplicity inequality for near-cliques (R331 route 5 and its audit): strictly stronger than M1 (matching bad graphs, the minimal instance of the robust near-clique bound RNC); the published direction theorem gives order `p` against the needed `p^(3/2)`.

You choose between C18 and C25 and choose the exact target. A proved barrier counts only if it is prime-specific or covers general codes; another field-general cap for one construction class (as in R339) does not pay.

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

## Output format

1. Verdict in at most ten lines: target chosen; first step; (A), (B) or (C) and what is proved.
2. Line plan (the items of task 1), including the stop rule and what known bounds give for it.
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.
