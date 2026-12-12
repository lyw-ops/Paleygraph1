# R345 worker brief: choose a new campaign target toward (G), other than U(c), and attack its first step

You are the worker of round 345 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`); the milestone is

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). Any proof must use an input that fails at squares.

## Where the record stands

Agent acceptance after independent agent audits; not human certification. Read the appended checkpoints of rounds 341 to 344 first.

- **R340** (appended report and audit): the first campaign target, a fourth moment of Moebius overlaps, was stopped; its stop rule was unsound. The audit's lesson: a stop rule must be checked against known bounds before the attack.
- **R341** proved the near-clique bounds RNC and M1 and the direction inequality C25 at primes by two methods (a Wronskian Stepanov inequality; a minor of high coefficients of Redei remainders, inequality (1) and its sharpening (1')). Both prime-specific inputs are "degree below the characteristic" statements about point sets of about `sqrt p` points.
- **R342 to R344** attacked U(c), the a = 2 spectral edge (`research/claude-a2-spectral-edge-325.md`, Section 0). Proved: every complex amplitude on supports of at most `1.03 sqrt p` points has Rayleigh quotient at most 199/200 (R342 line B2). Then three rounds of scoped obstructions: the quartic control (the genuine Paley pattern on the nonzero fourth powers has an eigenvalue near 1 while every recorded square-root-scale statement holds; R343 line S), a rank count that stays at height one (R343 line N), and a barrier for the one-sided ratio-deficit method (R344). U(c) is unchanged and has no further question on record. Two rounds in a row removed or weakened nothing.
- **The user chose a new target** for this round: not U(c) and not a restatement of it.

## Why this round is different

The project runs a campaign: one barrier lemma, a budget of a few rounds, a stop rule. You choose the target, and in this same call you attack its first step. A route verdict or a survey alone is not an acceptable answer. Obligations named open on record besides U(c): the inverse theorem from near-extremal vectors to near-cliques, the diffuse half of C24, C16 (free codegree completion) and C18 (codes with `(1/2 + eps) n` words); see the appended route table (Sections 1 to 4, filters 1 to 13), `research/claude-dispersion-proof-route-324.md` for the chain through C24, and the checkpoints. You may choose another target if you show its chain to (G) or to Conjecture 26 on record. The proved tools of R341 and R342 are available as inputs; a target that needs U(c), or that the quartic control or the square control refutes, is not acceptable.

## Your task

1. **Choose the target** (at most 25 lines in all for this part):
   - the target lemma, stated as an inequality with explicit exponents or constants;
   - the exact chain by which it pays toward (G) or Conjecture 26: which recorded sufficient statement it implies, citing the appended file and place, and which other obligations would still remain;
   - the input that fails at squares, and the precise reason the lemma is false or unproved at `q = r^2`;
   - why it avoids the U(c) obstructions of R343 and R344 (say what the quartic control and an interval give for your target), and why it passes the route-table filters, in particular filter 13 (not a restatement of a recorded obligation);
   - the first step, a statement one round can prove or refute; the next two steps; a budget of at most four further rounds; a stop rule saying which outcome ends the campaign, **checked against known bounds**: state what the trivial bounds and the proved results of R341 and R342 already give for the quantity in the rule, and make sure the rule cannot be met by those alone.
2. **Attack the first step to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for the method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives (G).
- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference and hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature for your target first and give exact references. If the target or (G) is already known, say so with the reference; that settles the round.
- A reformulation of (G), of U(c) or of a recorded obligation is not an answer. Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: target chosen; first step; (A), (B) or (C) and what is proved.
2. Campaign plan (the items of task 1).
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.

## Working rules (single call, no repository access)

- All the material you need is appended below this brief, each file under a line `===== FILE: path =====`. Cite files by those paths and sections.
- You may search the web for published theorems; give exact references.
- Write your answer in English, with no Chinese characters and no fullwidth punctuation. It will be saved as `research/gpt-campaign-target-345.md`; end it with a section `## Verdict`.
- Mission export with the question, scope and outcome branches: `coordination/missions/round-345/gpt-campaign-target-345.md` (appended).
