# R350 worker brief: design a new framework toward (G) and Conjecture 26, and attack its first step

You are the worker of round 350 of a research project on the Lovasz theta function of Paley local graphs. You run as a Codex session in the repository `/Users/lyuyuwei/Paley` with code execution. The user paused the recent campaigns and asked you to design a new framework. This is not a pick among the recorded routes and not a survey.

## The problem

For a prime `p = 1 mod 4`, `chi` the quadratic character, `Q` the nonzero squares, `n = (p - 1)/2`, `H_p` the Paley graph restricted to `Q`, `theta_+(p) = theta(complement of H_p)`, `theta_-(p) = theta(H_p)`, `theta_+ theta_- = n` (vertex-transitive). Hoffman gives `theta_+ <= sqrt p - 1`.

- **Conjecture 26** (`site/problem-26.md`, Randomstrasse101 problem list): `theta_+(p)/sqrt n -> 1` along primes `p = 1 mod 4`.
- **(G)**, the project's first milestone: `theta_+(p) <= c sqrt p` for some fixed `c < 1` and all large primes `p = 1 mod 4`, a fixed gain over Hoffman.

Both are false at squares `q = r^2`, where `theta_+ = r - 1` attains Hoffman (subfield structure). Any proof must use an input that fails at squares.

## Read first

- `research/README.md` (navigation, latest acceptance) and `research/ledger.md`, the entries from R340 to R349.
- The checkpoints `coordination/checkpoints/round-340.md` to `round-349.md` and the coordinator record `coordination/round-349.json` (the four assessed routes and their remaining obligations).
- `research/claude-route-status-audit-332.md` (the route table and filters 1 to 13), `research/fourier.md` (the Fourier formulation and the theta_- LP), `research/square-order-control.md`, `research/claude-scale-barrier-343.md`.
- The R347, R348 and R349 reports and audits: `research/gpt-route-selection-347.md`, `research/claude-independent-audit-route-selection-347.md`, `research/gpt-polynomial-gap-348.md`, `research/gpt-independent-audit-polynomial-gap-348.md`, `research/codex-jacobi-injectivity-349.md`, `research/claude-independent-audit-jacobi-injectivity-349.md`.
- Earlier reports as you need them; `site/` for the public summary (do not edit it).

## Where the record stands (agent acceptances, not human certification)

Five campaigns since R340 met one wall: the fourth moment of Moebius overlaps (R340), the spectral edge U(c) (R342 to R344), Jacobi rectangles JR (R345, R346), the exact-hole extension EH (R347) with its polynomial-rate gap PG-A (R348) and qualitative injectivity INJ (R349). Every proved prime-specific input acts at about `sqrt p` points or modes (R341 RNC, M1, C25; R342 line B2 and Corollary F; R347 Lemma 2), or is qualitative (R325 Theorem D by Chebotarev and Tao; R349 Theorem 3 by a reduction at a large prime factor of `n`), while every target needs a quantitative statement at density scale. Field-general tools hold at squares too and cannot give (G) alone. The R346 to R349 auditors found no route on record on which one further round with the inputs on record can remove or weaken an obligation toward (G). Results available to a new framework include R347 Theorem 4 (an exact-hole extension of price `C` at width `t` gives `theta_+ <= (1 - t^2/(4C))(sqrt p - 1)`), R348 Theorems 1, 2, 6, 10 to 12, and R349 Lemma 1 and Theorem 3.

## Your task

1. **Literature first.** Check whether (G), Conjecture 26, or a statement implying (G) is known, refuted or conditionally proved (for example under GRH, under a conjecture on Gauss or Jacobi sum distribution, or for almost all primes). Give exact references. If it settles the round, say so.
2. **Diagnosis (at most 25 lines).** From the record, say why the campaigns met the same wall, and list the assumptions shared by the recorded routes on which the wall depends. Examples to test, not conclusions: all routes certify (G) through the theta_- Fourier LP with an explicit feasible row or through a spectral bound on a subset of `Q`; all prime-specific inputs are statements about individual character or Jacobi sums, or norm and integrality arguments; all routes work at a single prime with no averaging over `p`; all routes treat the square obstruction as a nuisance to be avoided rather than as structure to exploit.
3. **Framework (at most 35 lines).** Propose one framework that drops or replaces at least one of those assumptions. Possible directions, none prescribed: a different certificate for (G) (an SDP dual of a different form, a flag-algebra or sum-of-squares certificate, a lift to a larger graph or a different field, a covering or quotient argument); a different kind of prime-specific input (algebraic number theory of Gauss and Jacobi sums beyond norms, Galois or Stickelberger structure, sieve or averaging over primes for almost-all results, additive combinatorics of `Q` beyond square-root scale such as sum-product or Bourgain-Glibichuk-Konyagin type bounds); a stability or rigidity statement that turns the square case into the only near-extremal structure. State: the object; the chain of implications to (G) or Conjecture 26 with each link labelled proved, cited or open; the one key open lemma; the prime-specific input it needs and the scale at which that input must act; why the input is not known to be out of reach; why the framework is not a restatement of S1, C24, U(c), JR, EH, PG-A, INJ, the R340 fourth moment, or (G) itself (filter 13); the square control and, where relevant, the quartic-block control. A weaker target is acceptable if stated precisely (for example (G) for a set of primes of density one, or under a named standard conjecture), provided the chain to it is complete.
4. **Attack the first step** of the framework to a proof, a refutation, or the strongest partial result with the exact failing inequality. Use computation where it helps; put scripts in `research/paley-350-worker-*.py`, use the repository's `.venv`, and record exact commands and running times. Numerical results are evidence only.
5. **Campaign plan (at most 10 lines):** the next two steps, a budget of at most four further rounds, and a stop rule that you check against known bounds (it must not be met or failed by trivial bounds or by recorded results alone).
6. If after the diagnosis no framework passes the square control and the scale test, say so plainly with the reasons for each direction you considered, instead of proposing a weak one.

## Rules

- Label every statement: [P] proved here in full, [C] cited (repository file and place, or a published theorem with exact reference and hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- Do not trust this brief's summary over the repository files; if they disagree, follow the files and say so.
- Write in English only: no Chinese characters and no fullwidth punctuation in any file you write.
- Write only `research/codex-new-framework-350.md` and `research/paley-350-worker-*.py` (plus scratch output outside the repository). Do not edit, stage or commit anything else, and do not run git commands that change the repository. Other work in the working tree is not yours; in particular do not touch `site/`.

## Output format of research/codex-new-framework-350.md

1. Verdict in at most ten lines: the framework, its key lemma, what is proved of the first step, and whether you recommend a campaign.
2. Literature.
3. Diagnosis.
4. Framework, with the chain of implications and the controls.
5. First step: statements and full proofs, or the refutation, or the exact failing inequality.
6. Numerics (commands, ranges, results), if any.
7. Campaign plan and stop rule.
8. Cited inputs with status, and the exact place of every gap.
9. A final section `## Verdict`.

Mission export with the question, scope and outcome branches: `coordination/missions/round-350/codex-new-framework-350.md`.
