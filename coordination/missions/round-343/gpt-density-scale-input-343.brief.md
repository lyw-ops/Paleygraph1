# R343 worker brief, line N: a prime-specific input at density scale for U(c)

You are the worker of line N of round 343 of a research project on the Lovasz theta function of Paley local graphs.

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

The user authorized rounds 343 to 345 for the attack on U(c). Two lines run in parallel. Line S (Claude) asks whether square-root-scale inputs can reach U(c) at all. Line N (you) looks for a prime-specific input at density scale and attacks its first step. Inside this brief the choice of input and target is yours.

## Three equivalent forms of U(c), for orientation only

They are restatements, not results. (i) No unit vector on `D` is nearly fixed by `T`. (ii) Since `T` is the Fourier multiplier `chi` (for `p = 1 mod 4` the Gauss sum is `sqrt p`), no function supported on `D` has its Fourier transform concentrated in `l2` on the quadratic residues. (iii) The three reflections `diag chi(x)`, `diag chi(x - 1)` and `T` have no approximately common fixed vector; multiplicative characters diagonalize `diag chi(x) T` with eigenvalues `J(chi, psi)/sqrt p`, so two of the three reflections have no gap (angles equidistribute in every field), and the gap must come from the third, that is, from the actual set `D`.

## Your task

1. **Choose the input and the target** (at most 25 lines):
   - one prime-specific input that is false at squares and applies to objects of size comparable to `p`, not `sqrt p`. Candidates, none of them checked by the coordinator: direction theorems for the graph of a function on `F_p` (Redei and Megyesi; Lovasz and Schrijver; Ball, Blokhuis, Brouwer, Storme and Szonyi) or the Carlitz and McConnel rigidity theorem for maps preserving the quadratic character of differences, in a weighted or robust form; Redei polynomials of weighted point sets or multisets of size up to `p`; the Chebotarev and Tao uncertainty principle used through a property of the pair (`D`, residues) beyond their sizes (intervals show that no robust form holds for all pairs of sets); or a better candidate from the literature;
   - the target lemma: an inequality whose specialization bounds `<f, M f>` for vectors `f` that are spread over `D` (for instance flat modulus on `D`, or `|f| <= C ||f||/sqrt|D|`), with explicit constants, uniformly in large primes;
   - the exact chain to U(c): what remains after the target, and whether that remainder is a recorded restatement;
   - why the target is false or unproved at `q = r^2`, and which step of the intended proof fails there;
   - the first step, a statement one round can prove or refute; the next two steps; a stop rule checked against known bounds.
2. **Attack the first step to the end.** Wanted, in order of preference: (A) a full proof; (B) a refutation, a counterexample or a proved barrier for a stated method class; (C) the strongest partial estimate you can prove, with the exact inequality at which it fails and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives U(c).
- Label every statement: [P] proved here in full, [C] cited (file and place, or a published theorem with exact reference and its exact hypotheses), [N] numerical or heuristic. Mark every gap as a gap.
- A reformulation of U(c) or of a recorded obligation is not an answer (filter 13 of `research/claude-route-status-audit-332.md`: the quantitative Chebotarev, approximate-inverse and inverse-theorem forms are recorded restatements). Filters 1 to 12 apply, in particular filter 3 (no gap for all sets of a given size for the frequency operator: use the actual set), filter 4 (no trace or moment proof with term-by-term bounds valid over all fields) and filter 10 (no per-sum statements about Jacobi sums).
- A stop rule is checked against known bounds before the attack: say what `||M|| <= 1`, R325 Theorems A to D, the R341 indicator results for `|A| <= K sqrt p`, R342 line B2 and Corollary F already give for the quantity in the rule, and make sure the rule cannot be met by those tools alone.
- Do not trust this brief's summary over the source files; if they disagree, follow the files and say so. A route verdict or a survey alone is not an acceptable answer: this is a proof attempt.
- Check the literature first and give exact references with theorem numbers and exact hypotheses. If U(c), or a spectral gap for the block of the Paley matrix on the common neighbourhood of two adjacent vertices, is already known, say so with the reference; that settles the round.

## Output format

1. Verdict in at most ten lines: input and target chosen; first step; (A), (B) or (C) and what is proved.
2. Line plan (the items of task 1), including the stop rule and what known bounds give for it.
3. Literature findings with references.
4. Statements and full proofs for the first step.
5. Cited inputs with status, and the exact place of every gap.
6. The open lemma for the next round, stated so that it can be checked or attacked directly.

## Working rules (single call, no repository access)

- All the material you need is appended below this brief, each file under a line `===== FILE: path =====`. Cite files by those paths and sections.
- You may search the web for published theorems; give exact references.
- Write your answer in English, with no Chinese characters and no fullwidth punctuation. It will be saved as `research/gpt-density-scale-input-343.md`; end it with a section `## Verdict`.
- Mission export with the question, scope and outcome branches: `coordination/missions/round-343/gpt-density-scale-input-343.md` (appended).
