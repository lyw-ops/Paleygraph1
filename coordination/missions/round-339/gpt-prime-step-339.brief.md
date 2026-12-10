# R339 worker brief: beat the Hoffman bound at primes

You are the proof worker of round 339 of a research project on the Lovasz theta function of Paley local graphs. This is a proof attempt on one stated problem, and the last round the project spends on it for now. You work in a single call with no access to the repository. The files you need are appended below this brief under lines of the form `===== FILE: path =====`. Write in English.

## The problem

Let `p = 1 mod 4` be prime, `chi` the quadratic character, `Q` the nonzero squares, `n = (p-1)/2`, and `H` the Paley local graph: vertex set `Q`, with `a ~ b` when `chi(a - b) = 1`. Put `theta_+ = theta(complement of H)` and `theta_- = theta(H)`; `H` is vertex-transitive, so `theta_+ theta_- = n`. The Hoffman bound gives `theta_+ <= sqrt p - 1`. Conventions and the Fourier form of the program are in the appended `research/fourier.md`.

**(G)** There is `c < 1` with `theta_+(p) <= c sqrt p` for all large primes `p = 1 mod 4`. Equivalently `liminf theta_-(p)/sqrt n > 1/sqrt 2`.

(G) is false on squares: for `q = r^2` one has `theta_+ = r - 1` and `theta_- = (r+1)/2` (appended `research/square-order-control.md`), so the Hoffman bound is attained. **Any proof of (G) must use that p is prime.** The conjectured truth at primes is `theta_+ ~ theta_- ~ sqrt n`. (G) would be the first unconditional improvement of the Hoffman bound for this graph at primes, and a theta certificate for a Paley clique bound below `sqrt p`.

## What the record has learned

- The appended route status table (`research/claude-route-status-audit-332.md`) lists every line tried, its barrier and its method class, and thirteen filters for new proposals. Read Sections 1 to 4 before choosing a line.
- **Field-general constructions cap at Hoffman.** Rounds 337 and 338 proved, conditionally on recorded joint laws of character-sum fields, that rows built from fixed continuous functions of the basic field `x` and of the first nested fields cannot beat the root `1/sqrt 2`, which is the Hoffman level. A certificate for (G) built from fixed-complexity trace functions is therefore expected to fail; the arithmetic of `p` has to enter the construction or the bound itself.
- **Sufficient statements on record for (G), each with its barrier:** C16, a strict saving `limsup c_free(p)/p < 1/8` in the free codegree PSD completion, giving `theta_+ <= 2 + sqrt(p/2 + 4c)` (appended R202 report and audit, and the R217 reassessment); C18, independent codes or matchings in `H boxtimes H` with `(1/2 + eps) n` words (appended R204 report); C24, the strip dispersion estimate, split into a structured half that follows from the spectral edge U(c) and a diffuse half that needs prime cancellation (appended R324 report). Under C24 the weakest consequence is RNC, the robust near-clique bound, with minimal instance M1 (appended R326 and R327 reports, which locate exactly where Hanson-Petridis and Stepanov schemes pay full multiplicity for each exceptional pair).
- **The coordinator's reading of the core difficulty (unchecked; verify or discard):** both halves of the sharp conjecture contain a Hanson-Petridis clique bound, so a theta certificate at primes must contain a weighted or exception-tolerant version of the polynomial method. Equidistribution of Deligne type bounds the number of bad frequencies only by `O(sqrt q)`, which is attained on squares, so it cannot separate primes from squares on its own.

## Your task

1. **Literature first (web search is available).** Is (G), or any theta, SDP, LP or Delsarte-type certificate below `sqrt p` for the Paley local graph or for the clique number of the Paley graph `P_p`, known? Check at least Magsino, Mixon and Parshall (arXiv:1907.05971), Hanson and Petridis, Yip's papers on Paley clique numbers, and anything citing them since. Give exact references and what they prove. If (G) is known, say so with the reference and the argument in outline: that settles the round.
2. **Choose one line,** with at most five lines of reasons: one of the recorded sufficient statements, or a new one that passes the filters of the route table (in particular the square control and the restatement filter 13). Do not survey or rank the others.
3. **Attack it to the end.** Wanted, in order of preference: (A) a proof of (G), with any fixed `c < 1`; (B) a proof of (G) conditional on one precisely stated prime-specific hypothesis that is not a restatement of an obligation already on record, with the reason it is not; (C) the exact inequality at which the line fails, with a proof that it is the obstruction for the method class you used, and a test case at primes `p <= 10^4` where it could be checked numerically.

## Rules

- Every step says where it fails on squares `q = r^2`. A step that would also hold on squares cannot be the step that gives (G).
- Label every statement: [P] proved here in full, [C] cited (the appended file and place, or a published theorem with exact reference), [N] numerical or heuristic. Mark every gap as a gap.
- Allowed prime-specific tools include Hanson-Petridis and Stepanov-type polynomial methods, Yip's refinements, Burgess, additive-energy and sum-product bounds (Chang, Balog-Szemeredi-Gowers, Rudnev and others), reduction of Jacobi sums modulo p, and any published theorem cited precisely.
- A reformulation of (G) or of a recorded obligation is not an answer. Do not trust this brief's summary over the appended files; if they disagree, follow the files and say so.

## Output format

1. Verdict in at most ten lines: literature result; line chosen; (A), (B) or (C) and what is proved.
2. Literature findings with references.
3. Statements and full proofs.
4. Cited inputs with status, and the exact place of every gap.
5. If (B) or (C): the hypothesis or the failing inequality, stated so that it can be checked or attacked directly.
