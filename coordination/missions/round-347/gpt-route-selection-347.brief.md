# R347 worker brief: choose a new campaign target toward (G), other than U(c) and JR, and attack its first step

You are the worker of round 347 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`); the milestone is

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). Any proof must use an input that fails at squares.

## Where the record stands

Agent acceptance after independent agent audits; not human certification. Read the appended checkpoints of rounds 341 to 346 first.

- **R340** (appended report and audit): the first campaign target, a fourth moment of Moebius overlaps, was stopped; its intermediate range has no technique and fails at squares, and its stop rule was unsound. Lesson: a stop rule must be checked against known bounds before the attack.
- **R341** proved the near-clique bounds RNC and M1 and the direction inequality C25 at primes by two methods (a Wronskian Stepanov inequality; a minor of high coefficients of Redei remainders). Both prime-specific inputs are "degree below the characteristic" statements about point sets of about `sqrt p` points.
- **R342** proved, at every prime `p = 1 mod 4`: every complex amplitude on a support of at most `1.03 sqrt p` points has Paley Rayleigh quotient at most 199/200 in absolute value (line B2), and a one-sided bound for flat signed vectors on `K sqrt p` points (Corollary F).
- **R342 to R344** attacked U(c), the a = 2 spectral edge (`research/claude-a2-spectral-edge-325.md`, Section 0), and ended in scoped obstructions: the quartic control (the genuine Paley pattern on the nonzero fourth powers has an eigenvalue near 1 while every recorded square-root-scale statement holds), a rank count that stays at height one, and a barrier for the one-sided ratio-deficit method, where fixed-proportion pair counts lose a factor of about `N / sqrt p` by scale. U(c) is unchanged.
- **R345 and R346** attacked JR, a fixed loss for rectangular averages of normalized Jacobi sums over two sets of `m = floor(n / sqrt p)` characters; JR would give S1 of R324 at effective support at most `sqrt p / 2`. Proved: near-maximal rectangles have a common almost-period subgroup and energies below `0.501 m^3` (Theorem R345, from Corollary F); a rectangle with one Fourier-diffuse side has a fixed loss over every large finite field (Theorem 2 of R346, field-general); exact maximal rectangles at large prime squares are structured (Proposition 1 of R346). What remains of JR is the Fourier-peaked class, which contains every square-shaped rectangle and repeats the JR problem on subgroups at the same scale; the one prime-specific test available (line B2 through a product identity) loses by scale, as the R344 pair counts did. The auditor found no one-round question that would change the assessment.
- **The user stopped the JR campaign and asked for a new route selection** for this round: not U(c), not JR, and not a restatement of either.

## Why this round is different

The project runs a campaign: one barrier lemma, a budget of a few rounds, a stop rule. You choose the target, and in this same call you attack its first step. Three campaigns since R340 ended at the same wall: every proved prime-specific input acts on about `sqrt p` points, while each target needed a statement at density scale or at the bilinear scale `|A||B|` of order `p`, where orthogonality is trivial and the square model is extremal. Your choice must answer this directly (the scale test below).

Obligations named open on record besides U(c) and JR: the inverse theorem from near-extremal vectors to near-cliques, S1 of R324 at `K >= 1`, the diffuse half of C24, C16 (free codegree completion) and C18 (codes with `(1/2 + eps) n` words); see the appended route table (Sections 1 to 4, filters 1 to 13), `research/claude-dispersion-proof-route-324.md` for the chain through C24, and the checkpoints. You may choose another target, including one not on record (for example a different certificate for theta_+, a different relaxation, or a structural statement about near-optimal dual solutions), if you show its chain to (G) or to Conjecture 26. The proved tools of R341, R342 and R346 are available as inputs. A target that needs U(c) or JR, or that the quartic control or the square control refutes, is not acceptable.

## Your task

1. **Choose the target** (at most 30 lines in all for this part):
   - the target lemma, stated as an inequality with explicit exponents or constants;
   - the exact chain by which it pays toward (G) or Conjecture 26: which recorded sufficient statement it implies, citing the appended file and place, and which other obligations would still remain;
   - the input that fails at squares, and the precise reason the lemma is false or unproved at `q = r^2`;
   - **the scale test:** name the prime-specific input the target would use, the number of points or the density at which that input is proved or conjectured to act, and the scale at which the target needs it. If the only inputs available are the square-root-scale statements of R341 and R342 and the target lives at a larger scale, show explicitly how the gap is bridged, or choose another target;
   - why it avoids the obstructions met in R340, in R342 to R344 and in R345 and R346 (say what the quartic control, an interval, the norm-one circle at squares and unions of cosets of a small subgroup give for your target), and why it passes the route-table filters, in particular filter 13 (not a restatement of a recorded obligation);
   - the first step, a statement one round can prove or refute; the next two steps; a budget of at most four further rounds; a stop rule saying which outcome ends the campaign, **checked against known bounds**: state what the trivial bounds and the proved results of R341, R342 and R346 already give for the quantity in the rule, and make sure the rule cannot be met by those alone.
2. **Attack the first step to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for the method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.
3. **If no candidate passes.** If, after examining every obligation named open on record and your own candidates, none passes the filters and the scale test, say so plainly in the verdict and give the reason for each candidate in two or three lines, instead of choosing a weak target. Then state the one new prime-specific input (a precise conjectural inequality, with the scale at which it acts and its failure at squares) whose proof would reopen the most routes, and attack that as the first step. This outcome is acceptable only with the per-candidate reasons.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives (G).
- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference and hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Check the literature for your target first and give exact references. If the target or (G) is already known, say so with the reference; that settles the round.
- A reformulation of (G), of U(c), of JR or of a recorded obligation is not an answer. Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: target chosen (or no candidate passes); first step; (A), (B) or (C) and what is proved.
2. Campaign plan (the items of task 1, including the scale test).
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.

## Working rules (single call, no repository access)

- All the material you need is appended below this brief, each file under a line `===== FILE: path =====`. Cite files by those paths and sections.
- You may search the web for published theorems; give exact references.
- Write your answer in English, with no Chinese characters and no fullwidth punctuation. It will be saved as `research/gpt-route-selection-347.md`; end it with a section `## Verdict`.
- Mission export with the question, scope and outcome branches: `coordination/missions/round-347/gpt-route-selection-347.md` (appended).
