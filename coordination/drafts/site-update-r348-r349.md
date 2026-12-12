# Site update request: results of rounds 348 and 349

Prepared by brain generation 13 (Claude Code session 77d3ae2d, desktop local_dc921d1e) at the user's word: 'Pause and put it on the website.' (English rendering, 2026-12-12T18:45+08:00, same session). For the conversation that maintains `site/`. The brain does not edit `site/`.

Status of everything below: agent acceptances after independent agent audits, not human certification. State this on the page, as for the earlier side results. Sources: `research/round-348-acceptance.json`, `research/round-349-acceptance.json`, the checkpoints `coordination/checkpoints/round-348.md` and `round-349.md`, and the reports and audits they name.

## Suggested placement

The side-results page (`site/side-results.md`) and the progress page (`site/progress.md`), in the existing style. The campaign page may note that the campaigns on the recorded routes are paused after three rounds without progress (347 to 349) and that a new framework is being designed (round 350).

## Results to publish, with their scopes

Notation as on the site: `q = 1 mod 4` a prime power, `n = (q - 1)/2`, `Q` the nonzero squares, `s(x) = chi(1 - x)`, `D_+`, `D_-` the points of `Q` with `s = 1`, `s = -1`, `T` the Paley matrix divided by `sqrt q`, `Delta_q = 1 - lambda_max(T_{D_+})`, the Jacobi hole `E_t` = the constant character with the characters `j` of `Q` whose normalized Jacobi sum `k(j)` has `k(j)^2 >= 1 - t^2`.

1. **Square orders: the compression to D_+ is strict (R348, Theorems 10 to 12).** At every sufficiently large square order `q = r^2`, `lambda_max(T_{D_+}) < 1`, with `r^(-1) q^(-C_1 r) <= Delta_q <= (3/4 + o(1))/r`. The lower bound comes from a Stickelberger valuation analysis of the characters with `J(psi, chi) = +-r`: the kernel of sampling on `D_-` on their span is exactly the line of the subfield indicator. The upper bound uses the input (E1) of R325. Audit: by the worker's own model (GPT Astra 6.3) only; an independent line-by-line check of Lemma 8 to Theorem 11 has not been done. Say so on the page.
2. **Explicit rate at primes (R348, Theorem 6 and (37)).** At primes and nonsquare prime powers, `Delta_q >= exp(-(1 + o(1)) sqrt q log q)`. Not a polynomial rate.
3. **A second-moment identity and a determinant barrier (R348, Theorems 1 and 2).** For every set `E` of `e` characters and every field, `tr(A_E - I)^2 = e^2/n + O(e/sqrt q)` and `det A_E <= exp(-tr(A_E - I)^2/4)`, where `A_E = (2/n) F_{E,D_-} F_{E,D_-}^*`. At `t = q^(-1/5)` this bars lower bounds for the least eigenvalue by absolute determinant extraction.
4. **A rectangular rank criterion (R349, Lemma 1).** Let `n = mL` with `L` prime and `L` not dividing `m`, and `E`, `D` subsets of the cyclic group of order `n`. If every residue class mod `m` contains at most as many elements of `E` as every residue class mod `m` contains elements of `D`, the Fourier submatrix `F_{E,D}` has full row rank. Proof by divided differences within classes and reduction at a prime over `L`. The auditor did not find it in the literature (it uses the method of Frenkel and Loukaki); present it as not found, not as new.
5. **Injectivity of the Jacobi hole on a large class of primes (R349, Theorems 3 and 4).** For every fixed `C > 41/6` and every sufficiently large prime `p = 1 mod 4` such that `(p - 1)/2` has a prime factor at least `C sqrt p`: at `t = p^(-1/5)` no nonzero function on `Q` with Fourier support in `E_t` (about `p^(4/5)/pi` characters) vanishes on `D_-`. These primes have relative lower density at least `(25 - sqrt 17)/38 = 0.549` among primes `p = 1 mod 4`. The density constant would exceed the best value the auditor found in the literature (Yang, arXiv:2609.24347, a 2026 preprint, above 0.5436); it is an agent proof no specialist has reviewed. Say so. The result is qualitative. Finite evidence: exact F_p-rank certificates of the injectivity at every prime `p = 1 mod 4` with `17 <= p <= 20000`.

## What not to claim

None of these results proves or brings closer, in the recorded sense, the milestone (G) or Conjecture 26; the rounds removed or weakened no recorded obligation. The problem status stays open.
