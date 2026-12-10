# R341 worker brief, line A: exception-tolerant or weighted Stepanov methods toward RNC and M1

You are the worker of line A of round 341 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)` and `theta_- = theta(H)`; `H` is vertex-transitive, so `theta_+ theta_- = n`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. Conventions and the Fourier form of the program are in `research/fourier.md`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`).

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). **Any proof of (G) must use an input that fails at squares.**

## Why this round is different

Rounds 318 to 340 removed or weakened no proof obligation. The user decided to attack from several directions in parallel. Round 341 runs four independent lines, one per family of tools known to fail at squares: (A) exception-tolerant or weighted Hanson-Petridis/Stepanov polynomial methods, (B) direction theorems at primes, (C) cross-ratio energy and Bourgain-type expansion, (D) Burgess short sums and sum-product estimates. You work on one line. Inside your tool family the choice of target is yours, not the coordinator's. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.

## Line A: your tool family and the record

Tool family: the Stepanov polynomial method in the form of Hanson and Petridis (arXiv:1905.09134) and Yip, made **exception-tolerant or weighted**: paired schemes, products of characters, weighted vanishing, auxiliary polynomials outside the class barred below, or any other variant you can justify.

Paying statements on record (read them at the source):

- **RNC** (`research/claude-robust-near-clique-326.md`, Section 0). There are `eps_0, c_0 > 0` such that for all large `p`, every `A` with `E(A) <= eps_0 n^2` has `n <= (1 - c_0) sqrt(p)`; here `n = |A|` and `E(A)` counts ordered pairs with `chi(a-b) = -1`.
- **M1** (`research/claude-matching-near-clique-327.md`). There is `c_0 > 0` such that for all large primes `p = 1 mod 4`, every `A` in `F_p` with `|N(a)| <= 1` for all `a` in `A` has `n <= (1 - c_0) sqrt(p)`. The extreme case is a perfect matching between two cliques of size `n/2`. (The mission export paraphrases M1 as the perfect-matching case; this exact statement is the one to use.)
- RNC is the structured half of C24 (static Fourier LP, R322 to R324); it is a barrier input toward (G), not by itself (G). Say which of RNC, M1 or a sub-case your target implies.

What is already known and barred (do not repeat it):

- R326 Theorem 1' (RNC at `eps_0` of order `1/sqrt p`), Theorem S (reduction to additive energy below `n^3/K`), Proposition A (RNC below energy `(3 - delta) n^2`, every field). Open window: `(3 - delta) n^2 < E_+ < n^3/K`.
- **Barrier, R326 Proposition 2 and Lemmas 3 to 5; R327 Proposition R, Corollary R1, Lemma P**: for auxiliary polynomials `sum of G_a (t-a)^d + H` with vanishing chi-free part, each exceptional point costs its full multiplicity; R327 Theorem A gives only `n <= 4 + sqrt(2p - 6)`. This class covers Hanson-Petridis, Yip Propositions 3.1 and 3.2, and R326 Lemmas 4 and 5. It does **not** cover paired schemes, products of characters or non-polynomial methods. The R327 audit adds that the multiplicity cost is not fatal at the level of counts, conditional on a nonvanishing statement (NV, UNV). Read `research/claude-independent-audit-matching-near-clique-327.md` and `research/claude-independent-audit-robust-near-clique-326.md` for the exact scope.
- The subgroup case of M1 is settled (R328 reading X2 with the R333 source check: `research/` files for rounds 328 and 333).
- Line C of this round attacks RNC through a different sufficient statement (a fourth moment of Moebius overlaps, `research/gpt-campaign-target-340.md` and its audit). Do not work on that statement.

Your target must lie outside the barred class or say exactly how the new scheme escapes Proposition R. If you decide after an honest attempt that every scheme in the family you can construct is barred, prove the barrier for a **named, wider** class than R327's and say what remains outside it.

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
- You write only `research/claude-weighted-stepanov-341.md` and, if you compute, scripts named `research/paley-341-stepanov-*.py`. Save the report to its path early and keep it updated as you go; a result that exists only in your context is lost. End the report with a section `## Verdict`.
- Computations use the repository `.venv` (`.venv/bin/python`). Run anything longer than about two minutes in the background. Integer or exact arithmetic where you claim an exact check; say so when a number is floating point.
- You may search the web for published theorems (public pages only; send no repository content).
- Mission export with the question, scope and outcome branches: `coordination/missions/round-341/fable-weighted-stepanov-341.md`. Read it after this brief.
- Your final message to the coordinator is at most twelve lines: target, outcome (A), (B) or (C), what is proved, the open lemma, the report path. No long derivations in the final message.

## Output format

1. Verdict in at most ten lines: target chosen; first step; (A), (B) or (C) and what is proved.
2. Line plan (the items of task 1), including the stop rule and what known bounds give for it.
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.
