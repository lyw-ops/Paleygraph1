# R343 worker brief, line S: can square-root-scale inputs reach U(c)?

You are the worker of line S of round 343 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`); the milestone is

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). Any proof must use an input that fails at squares.

## The target of the campaign: U(c)

Definition (`research/claude-a2-spectral-edge-325.md`, Section 0): `T = [chi(x - y)/sqrt p]` on `F_p` (symmetric, zero diagonal, `T^2 = I - J/p`), `D = D_+ = {x : chi(x) = chi(1 - x) = 1}`, `|D| = (p - 5)/4`, and `M` the block of `T` on `D`.

**U(c):** there are `c > 0` and `p_0` with `lambda_max(M) <= 1 - c` for all primes `p = 1 mod 4`, `p >= p_0`; equivalently `<f, M f> <= (1 - c)||f||^2` for every `f : D -> C`.

Known: `||M|| <= 1`; R325 Theorems A and B (the all-ones direction creates no outlier; U(c) is equivalent to the centred statement); Theorem C (conditional on Kunisky's Conjecture 1.9 at a = 2); Theorem D (`lambda_max(M_p) < 1` at every prime, qualitative, no rate); Proposition E (trace proofs need degree at least `log|D|/log 4`, and no term-by-term bound valid over all fields proves U). At squares `lambda_max(M) -> 1` (R325 identity (1.1), the subfield). U(c) is one of the obligations between the proved near-clique bound RNC and (G) (`research/claude-dispersion-proof-route-324.md`; `research/claude-route-status-audit-332.md`, rows B3 to B5 and C24).

## Where the record stands after R342

Agent acceptance after independent agent audits; not human certification.

- **R341** proved the near-clique bounds RNC and M1 at primes by two methods: line A, a Wronskian Stepanov inequality (Theorem W; `research/claude-weighted-stepanov-341.md`), and line B, a minor of high coefficients of Redei remainders (inequality (1) and its sharpening (1'); `research/gpt-direction-theorems-341.md` and its two audits). Both prime-specific inputs are "degree below the characteristic" statements about point sets of about `sqrt p` points.
- **R342 line B2** (`research/gpt-weighted-redei-342.md`, audit `research/claude-independent-audit-weighted-redei-342.md`): for every prime `p = 1 mod 4`, every `A` in `F_p` with `|A| <= 1.03 sqrt p` and every complex `f` on `A`, `|<f, T f>| <= (199/200)||f||^2`. Steps: (1') gives both signs in proportion at least 0.06 among the differences of every set of at least `0.99 sqrt p` points; inversion about each anchor turns this into the signed triangle bound `|H(V)| <= 0.88 v(v-1)(v-2)`, `H(V) = sum chi((a-x)(x-y)(y-a))`, valid for every `V` with `|V| > 0.99 sqrt p` of any size, with a mask form `|H(h)| <= 0.88 s^3 + O(p)`; on supports of at most `1.03 sqrt p` points the second trace is at most 1.0609, so the third trace decides the edge. Open lemma (6): a fourth-trace bound at `2 sqrt p`.
- **R342 line A2** (`research/claude-weighted-wronskian-342.md`, audit `research/claude-independent-audit-weighted-wronskian-342.md`): Theorem W under every Seidel switching; Corollary F (flat signed vectors on at most `K sqrt p` points have Rayleigh quotient at most `(1 - 1/(4K^2) + 7K/sqrt p)^(1/2)`); Theorem B, a proved barrier: Wronskian degree-profile inequalities with points and shifts inside the support, plus `||T_S|| <= 1`, cannot prove the two-level bound at `|A| = |B| = sqrt p`.
- **Both audits record U(c) as unchanged.** The statement that remains after line B2 is U(c) up to constants. A gap on supports of `K sqrt p` points for every `K` would not give U(c): the constant decays with `K`, and at primes the computed near-top eigenvectors of `M` are spread over `D` (R325 Section 7). The step from `K sqrt p` to `|D|` is on record only as an inverse-theorem restatement of U(c) (filter 13). Nothing on record is prime-specific at density scale.

## This round

The user authorized rounds 343 to 345 for the attack on U(c). Two lines run in parallel. Line S (you, Claude with repository access) settles a question of scale. Line N (GPT, no repository access) looks for a prime-specific input at density scale. You do not see line N's output and do not need it.

## Your task

Decide whether prime-specific inputs at the square-root scale can reach U(c).

1. **State the class C exactly** (at most 30 lines). It should contain (i) every sign-statistic inequality on record for point sets of at most `K sqrt p` points, in every Moebius chart: R341 Theorem W and (1'), R342 line B2's sign balance and signed triangle bound for every set above `0.99 sqrt p` (note that these hold for sets of every larger size, so say precisely what "square-root scale" means for them), R342 Theorem W^s and Corollary F; and (ii) the field-general identities of `T` and `M`: `T` symmetric with zero diagonal and entries `+-1/sqrt p`, `T^2 = I - J/p`, the exact low traces of `M`, R325 Theorems A to D. You may enlarge the class if that makes the result stronger; say what you added.
2. **Prove one of the two.**
   - **(a) A barrier.** A family of symmetric sign patterns on `p` points with a set of about `p/4` points that satisfies every member of C and carries a unit vector spread over the set with Rayleigh quotient at least `1 - o(1)`. The coordinator's heuristic candidate is a planted pattern with `P(sign_xy = +1) = 1/2 + 2 s_x s_y/sqrt p` on the set, for a balanced sign vector `s`: its bias on `K sqrt p` points is of relative order `p^(-1/2)`, so no statistic of such sets sees it. This is a heuristic, not a result. What is not checked: whether such a pattern can be completed to satisfy (ii), in particular `T^2 = I - J/p` on all of `F_p` and the Moebius-chart statistics, and whether line B2's triangle bound at masses far above `sqrt p` excludes it. A model that fails a listed constraint is a partial result, not a barrier.
   - **(b) A bridging constraint.** The member of C, or the combination of members, that every such pattern violates, written as an inequality for vectors spread over `D`, with the first step of a proof of U(c) from it.
   If neither is reached: the strongest partial result and the exact inequality at which the construction or the proof fails, with a test at primes `p <= 10^4` where it could be checked.
3. **Say what line B2's mask bound gives at large mass.** `|H(h)| <= 0.88 s^3 + O(p)` holds for every mask `0 <= h <= 1` of mass `s` above `sqrt p`. What does it imply, if anything, for `h` of mass of order `p`, for example `h = |f|^2` rescaled for a near-extremal `f` on `D`? Compare with the exact third trace of `M`.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives U(c).
- Label every statement: [P] proved here in full, [C] cited (file and place, or a published theorem with exact reference and its exact hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- A reformulation of U(c) or of a recorded obligation is not an answer (filter 13 of `research/claude-route-status-audit-332.md`: the quantitative Chebotarev, approximate-inverse and inverse-theorem forms are recorded restatements). Filters 1 to 12 apply, in particular filter 3 (no gap for all sets of a given size for the frequency operator: use the actual set), filter 4 (no trace or moment proof with term-by-term bounds valid over all fields) and filter 10 (no per-sum statements about Jacobi sums).
- A stop rule is checked against known bounds before the attack: say what `||M|| <= 1`, R325 Theorems A to D, the R341 indicator results for `|A| <= K sqrt p`, R342 line B2 and Corollary F already give for the quantity in the rule, and make sure the rule cannot be met by those tools alone.
- Do not trust this brief's summary over the source files; if they disagree, follow the files and say so. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.

## Output format

1. Verdict in at most ten lines: the class C; outcome (a), (b) or partial; what is proved.
2. The class C, stated exactly, and the stop rule with what known bounds give for it.
3. Literature findings with exact references (for instance pseudo-Paley or other conference matrices with large principal blocks of large norm, if relevant).
4. Statements and full proofs.
5. Square control: where each step fails or holds at `q = r^2`.
6. Cited inputs with status, and the exact place of every gap.
7. The consequence for the campaign and the open lemma for the next round, stated so that it can be checked or attacked directly.

## Working rules (Claude worker with repository access)

- The repository root is the current working directory. Read `AGENTS.md` first. Every file you write is in English, with no Chinese characters and no fullwidth punctuation.
- You are a research worker, not the coordinator. Do not export missions, start sessions or agents, or edit anything under `coordination/`, any acceptance record or any existing research note.
- You write only `research/claude-scale-barrier-343.md` and, if you compute, scripts named `research/paley-343-scale-*.py`. Save the report to its path early and keep it updated as you go; a result that exists only in your context is lost. End the report with a section `## Verdict`.
- Computations use the repository `.venv` (`.venv/bin/python`). Run anything longer than about two minutes in the background and wait for it before you end. Integer or exact arithmetic where you claim an exact check; say so when a number is floating point.
- You may search the web for published theorems (public pages only; send no repository content).
- Mission export with the question, scope and outcome branches: `coordination/missions/round-343/fable-scale-barrier-343.md`. Read it after this brief. Read the four R342 files named above in full, and R325 Sections 0 to 7.
- Your final message to the coordinator is at most twelve lines: the class, outcome (a), (b) or partial, what is proved, the open lemma, the report path.
