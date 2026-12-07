# Literature scan after R320: candidate new inputs

Coordinator note by Claude Code session 2591793e-72e9-4584-a3cb-453bc9111411, 2026-12-07. This is an agent literature scan, not an audit, an acceptance or a mathematical certification. The user asked for it in this session, in Chinese; English rendering: "First go find new inputs in the literature, then authorize a few rounds." The two scout reports were written by Claude subagents of this session and are kept unedited beside this note:

- [Scout A: status of Conjecture 26, theta and LP bounds](round-320-literature-scout-a.md)
- [Scout B: Sidelnikov windows, Jacobi-sum distribution, Paley-type circulants](round-320-literature-scout-b.md)

Each scout marks which statements were read at source and which come from an abstract or a summary only. Nothing below upgrades those marks.

## Why the scan was run

The [R320 independent check](../../research/gpt-independent-check-credited-route-review-320.md) recommended pausing proof assignments until there is an estimate, derived from the priced prime orbit, that controls the odd-displacement correlations of the credited receiver and the contrast that survives clipping at critical energy. The scan looked for such an input outside the topics already searched by the project (clique bounds, single character sums over small subgroups, Stepanov methods, purity of Jacobi sums, sum-product energy, idempotent theorems; 87 arXiv identifiers already cited).

## Findings

1. **The conjecture is still open.** No proof, disproof or published improvement of the leading constant was found. The Randomstrasse101 post (updated 2025-12-18) and its arXiv record 2603.29571 (still v1) carry no progress notes.

2. **No quantitative input found uses primality.** Every quantitative result found for Sidelnikov or Lempel-Cohn-Eastman windows, Mauduit-Sarkozy correlation measures, and value distribution or moments of the Jacobi kernel rests on Weil, Deligne or Katz and holds over every F_q, including q = p^2. Since the target estimate fails on the reversed square controls, none of these can be the missing input on its own. Scout B also records a general reduction: any windowed functional of the sign sequence with m positions expands into mixed sums bounded by Weil, nontrivial up to m of about log_2 p, again over every F_q.

3. **The closest analytic match to the project's kernel.** P. Xi, arXiv:2105.15051 v4. Scout B identifies Xi's K(chi) with the project's dual kernel 2 chi(2) p^{-1/2} sum_{u in H} psi(u) chi(1-u) (the identification is the scout's, via Xi's Lemma 2.4). Xi proves an arcsine law for the normalized kernel (Theorem 1.4) and twisted moments with main terms only at n = +-1 and error O(kappa 4^kappa p^{1/2} log p) (Theorems 1.5 and 1.6). These moments cannot see the pure characters of F_{p^2}, which form a fraction of about 1/(p-1).

4. **Prime-specific inputs exist, but they are qualitative or p-adic.**
   - Alaca-Millar, arXiv:1809.04010, Theorem 4.3: over F_p the multiplier group of the shift-Lempel-Cohn-Eastman sequence is trivial, while over p^d the Frobenius decimation fixes it. The proof uses the Stickelberger digit set S_0 of characters; for d = 1, S_0 and -S_0 are disjoint. Scout B notes that this p-adic split between psi and its conjugate is the arithmetic counterpart of the u versus -u asymmetry that R320's contrast measures.
   - Rojas-Leon, arXiv:2207.12439: relations among Gauss sums holding for almost all characters come only from conjugation, Frobenius invariance and Hasse-Davenport. Frobenius invariance, the formal source of the square-field symmetry, is vacuous over F_p. No explicit rate.
   - Gross-Koblitz and Hudson-Williams congruences for Jacobi sums over F_p (abstract level).

5. **Closest method in the theta literature.** Bandeira, Blasiok, Dmitriev, Faure, Kireeva, Kunisky, "The Lovasz number of random circulant graphs", arXiv:2502.16227 v1. For dense random circulants they prove sqrt(n) <= E theta <= C sqrt(n) log log n, by reducing theta to an LP over the DFT and using the restricted isometry property of subsampled DFT matrices. They conjecture (1+o(1)) sqrt(n), state that their method cannot reach the constant, suggest dual feasible vectors instead, and link the question explicitly to the Paley 1-localization.

6. **Lower bounds and an unrefereed board.** Wang-Shen-Kobzar (manuscript, not on arXiv) give theta(complement of H_p) >= sqrt(p)/2 - 1/2, below the conjectured sqrt(p/2). The collaborative Lean board jig.so/p/7 lists kernel-checked bounds with leading constants 1/2 and 1 in units of sqrt(p), and an unverified note claiming that a "common-neighbour completion" route to an upper certificate fails. Its statement 12 claims theta(complement of H_317) about 12.624. The repository's certified replay gives a different value (below), so that board entry is not used.

## Coordinator check of one number

`python/theta.py --certify 173 317` (run in this session) gives theta(complement of H_p) = 9.316485769 at p = 173 and 12.861198663 at p = 317, with rational lower and upper bounds printed by the tool. At p = 317 this exceeds sqrt(n) = 12.5698 by a factor 1.0232. A finite overshoot is consistent with the asymptotic conjecture. It disagrees with the board's 12.624.

## What this means for the next round

The scan found no ready-made estimate that pays a fixed fraction of R287 (7) or closes the R315 high branch. It does supply three kinds of material that the project has not used:

- (I1) a generic layer: Xi's arcsine law and twisted moments for exactly the dual kernel, valid over every F_q;
- (I2) a prime-specific layer: the Stickelberger digit-set asymmetry between psi and its conjugate over F_p, absent over p^2 (Alaca-Millar), and the absence of Frobenius relations (Rojas-Leon);
- (I3) a method: DFT-side LP with restricted isometry, and the authors' suggestion of dual feasible vectors, from the random circulant model.

One natural question is whether a structure-versus-randomness split could combine (I1) on a generic part with (I2) excluding the subfield-comb mechanism that R320 observed on the reversed squares. Whether any of (I1)-(I3) yields a single decidable question that passes the four controls is a route decision. Under the project's rules it belongs to a GPT route reviewer, followed by an independent audit, not to this note.
