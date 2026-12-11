# R344 worker brief: signed multiplicative Fourier packets on D through the ratio-deficit bound

You are the worker of round 344 of a research project on the Lovasz theta function of Paley local graphs.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. The long-range target is Conjecture 26 of Randomstrasse101 (`theta_+ ~ sqrt(p/2)`); the milestone is

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`.

(G) is false on squares: for `q = r^2`, `theta_+ = r - 1` attains Hoffman (`research/square-order-control.md`). Any proof must use an input that fails at squares.

## The target of the campaign: U(c)

Definition (`research/claude-a2-spectral-edge-325.md`, Section 0): `T = [chi(x - y)/sqrt p]` on `F_p` (symmetric, zero diagonal, `T^2 = I - J/p`), `D = D_+ = {x : chi(x) = chi(1 - x) = 1}`, `|D| = (p - 5)/4`, and `M` the block of `T` on `D`.

**U(c):** there are `c > 0` and `p_0` with `lambda_max(M) <= 1 - c` for all primes `p = 1 mod 4`, `p >= p_0`; equivalently `<f, M f> <= (1 - c)||f||^2` for every `f : D -> C`.

Known: `||M|| <= 1`; R325 Theorems A and B (the all-ones direction creates no outlier; U(c) is equivalent to the centred statement); Theorem C (conditional on Kunisky's Conjecture 1.9 at a = 2); Theorem D (`lambda_max(M_p) < 1` at every prime, qualitative, no rate); Proposition E (trace proofs need degree at least `log|D|/log 4`, and no term-by-term bound valid over all fields proves U). At squares `lambda_max(M) -> 1` (R325 identity (1.1), the subfield). U(c) is one of the obligations between the proved near-clique bound RNC and (G) (`research/claude-dispersion-proof-route-324.md`; `research/claude-route-status-audit-332.md`, rows B3 to B5 and C24).

## Where the record stands after R343

Agent acceptance after independent agent audits; not human certification.

- **R341, R342:** two prime-specific methods (a Wronskian Stepanov inequality; a minor of Redei remainders, inequality (1')) prove the near-clique bounds, and R342 line B2 (`research/gpt-weighted-redei-342.md` with its audit) proves `|<f, T f>| <= (199/200)||f||^2` for every complex `f` on every support of at most `1.03 sqrt p` points. Its first step, B2 (1): for every `V` in `F_p` with at least `0.99 sqrt p` points, both signs occur in proportion at least 0.06 among the differences of `V`.
- **R343 line S** (`research/claude-scale-barrier-343.md`, audit `research/gpt-independent-audit-scale-barrier-343.md`): the quartic control. In the genuine pattern `T_p` with `D` replaced by the nonzero fourth powers `X_4`, at primes `p = d^4 + 1` a flat signed vector is an exact eigenvector with eigenvalue at least `1 - 1.1/sqrt p`, while every recorded statement about arbitrary point sets holds verbatim; for a relaxed list the quartic edge tends to 1 at every large prime (Katz). So those statements cannot prove U(c) as they stand. Intervals of `(p - 5)/4` points are a second control.
- **R343 line N** (`research/gpt-density-scale-input-343.md` with its audit): the characteristic-p rank of the Paley matrix gives a count of exterior disagreements at height one only; counts of disagreements do not bound weighted energy.
- **The one reopening question** (line S audit, Section 8). The ratio-deficit form of B2 (1): for `A` in `Q` with `|A| = v >= 0.99 sqrt p`, at least `0.06 v(v - 1)` ordered pairs of distinct points have `y/x` outside `D`. It is false with `X_4` in place of `D` (take `A` in `X_4`) and false at squares (take `A = F_r^*`). It is an indicator statement inherited from the square-root scale; nothing on record turns it into a bound for a signed quadratic form. The user chose to spend this round on that question.

## Three equivalent forms of U(c), for orientation only

They are restatements, not results. (i) No unit vector on `D` is nearly fixed by `T`. (ii) Since `T` is the Fourier multiplier `chi` (for `p = 1 mod 4` the Gauss sum is `sqrt p`), no function supported on `D` has its Fourier transform concentrated in `l2` on the quadratic residues. (iii) The three reflections `diag chi(x)`, `diag chi(x - 1)` and `T` have no approximately common fixed vector; multiplicative characters diagonalize `diag chi(x) T` with eigenvalues `J(chi, psi)/sqrt p`, so two of the three reflections have no gap (angles equidistribute in every field), and the gap must come from the third, that is, from the actual set `D`.

## Your task

1. **Write out, before any proof** (at most 40 lines):
   - (a) the packet family: real functions on `D` given by an explicit description in terms of multiplicative characters (for example `f = 1_D * sum over psi in Psi of c_psi psi` with `Psi` of growing size and prescribed coefficients), not covered by line B2 (supports of at most `1.03 sqrt p` points) or by a single-character test;
   - (b) the inequality: `<f, M f> <= (1 - c)||f||^2`, or an explicit weaker loss such as `1 - omega(p^(-1/2))`, for every `f` in the family, with the constant;
   - (c) the comparison with known bounds for that family: `||M|| <= 1`, R325 Theorems A to D, line B2 and Corollary F, the multiplicative Fourier identity of `research/fourier.md`, and what the three controls (squares, the quartic block `X_4`, intervals) give for the same family: the inequality must fail, or be unproved, in each control, and you say why;
   - (d) the mechanism by which an indicator statement about ratios of a set of about `sqrt p` points acts on a signed packet (a level-set, sampling, positivity or other argument), and the exact step where sign cancellation could defeat it.
2. **Attack the inequality for that family to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for a stated method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives U(c).
- Label every statement: [P] proved here in full, [C] cited (file and place, or a published theorem with exact reference and its exact hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- A reformulation of U(c) or of a recorded obligation is not an answer (filter 13 of `research/claude-route-status-audit-332.md`: the quantitative Chebotarev, approximate-inverse and inverse-theorem forms are recorded restatements). Filters 1 to 12 apply, in particular filter 3 (no gap for all sets of a given size for the frequency operator: use the actual set), filter 4 (no trace or moment proof with term-by-term bounds valid over all fields) and filter 10 (no per-sum statements about Jacobi sums).
- A stop rule is checked against known bounds before the attack: say what `||M|| <= 1`, R325 Theorems A to D, the R341 indicator results for `|A| <= K sqrt p`, R342 line B2 and Corollary F already give for the quantity in the rule, and make sure the rule cannot be met by those tools alone.
- Do not trust this brief's summary over the source files; if they disagree, follow the files and say so. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.
- Check the literature first and give exact references with theorem numbers and exact hypotheses. If U(c), or a spectral gap for the block of the Paley matrix on the common neighbourhood of two adjacent vertices, is already known, say so with the reference; that settles the round.

- A family for which the inequality follows from field-general facts alone (true also for the quartic block, or at squares) does not answer the question; say so if that is what you find.

## Output format

1. Verdict in at most ten lines: the family; the inequality; (A), (B) or (C) and what is proved.
2. Items (a) to (d) of task 1.
3. Literature findings with references.
4. Statements and full proofs.
5. Cited inputs with status, and the exact place of every gap.
6. The consequence for the U(c) campaign: continue with which statement, or stop.

## Working rules (single call, no repository access)

- All the material you need is appended below this brief, each file under a line `===== FILE: path =====`. Cite files by those paths and sections.
- You may search the web for published theorems; give exact references.
- Write your answer in English, with no Chinese characters and no fullwidth punctuation. It will be saved as `research/gpt-fourier-packets-344.md`; end it with a section `## Verdict`.
- Mission export with the question, scope and outcome branches: `coordination/missions/round-344/gpt-fourier-packets-344.md` (appended).
