# R335 independent audit: "bounded spread plus the fixed-depth root statement implies Conjecture 26"

**Role.** R335 independent auditor, a fresh Claude Opus 5.5 subagent, call `audit-335`. I did not write the candidate or the selector notes. This is an agent audit. It is not human acceptance and not mathematical certification. It dispatches nothing, commits nothing, edits no existing file and no coordination record. A previous auditor stopped on a network error before writing anything; this report starts from scratch.

**Audited bytes.**

- Candidate: `research/claude-conjecture-26-reduction-335.md`, SHA-256 `be905196a43dc136bd5643941b2501b450e3a835fa4120a1f6a07109de6a5134` (matches the brief).
- Checker: `research/paley-335-conjecture-26-check.py`, SHA-256 `2d7be58986b86f7954b7016e625553b7d1870f1a2b3ce96d0b63f10a0bf02d7b`.
- Saved output: `research/paley-335-conjecture-26-check.jsonl`, SHA-256 `a35b37a762e041989c2101228f2ae0eef79d6a8f2deb7f75b18b477a25ae1270`.

**Sources read.** AGENTS.md, docs/WORKFLOW.md, the mission `coordination/missions/round-335/conj26-reduction-335.md` and both briefs; `research/parallel-quadratic-limit-9.md` (full), `research/parallel-fixed-width-13.md` (full); `research/native-claude-review-iteration-parity-197.md` (sections 0 to 5, the step tables and repairs); `research/native-claude-audit-197.md` (by keyword: characteristic, depth, zero floor, pass 13); `research/gpt-isolated-audit-220.md` section B; `research/claude-route-status-audit-332.md` section 2 (classes B, C, U); the selector notes `research/conjecture-26-conditional-theorems.md` (section 3) and `research/claude-fable-route-selection-2026-12-08.md` (by keyword); the ledger row "Active supports and the regularized endpoint" of `research/ledger.md`. I did not reread Katz or Rojas-Leon.

**Labels.** [P] checked by me line by line (ordinary mathematics, given the named inputs). [R] taken from the record with that record's status. [N] binary64 finite check, no asymptotic content.

## Verdict table

| # | Item | Verdict | Kind |
|---|---|---|---|
| 1a | Energy identity (2.1) and drift identity (2.2), both cones | Correct | [P] |
| 1b | Proposition B1: `v(0) rho_N <= 1 + \|\|v - Jv\|\|^2/N` for every cone row of mass `sqrt n`, every `N`, every real symmetric `K` with `K1 = 0`, `K^2 = I - J`; plus-side analogue with `rhobar_N` | Correct. The absorption `sum g_t <= N - X^2/4`, then `-X^2/4 + bX <= b^2`, is valid (it needs `X^2 <= 2N`, which (2.1) gives) | [P] |
| 1c | Corollary B2, `(1 + D_+^2/N)^(-1) <= kappa rho_N <= 1 + D_-^2/N` for every `N`, field, orientation | Correct, given the product identity `theta_+ theta_- = n` [R] | [P] given [R] |
| 1d | Consequences: the R220 interval, the `2D^2/N` variant, the selector's square-root forms, the comparison of ranges ("both right sides exceed 3") | Correct | [P] |
| 1e | Corollaries B3 (free horizon, L-, U-, two-sided and larger-side forms) and B4 (bounded larger-side spread plus fixed-depth (FD) gives `limsup \|kappa - 1\| <= C/N` for each `N`) | Correct, with exact quantifiers | [P] given Theorem A |
| 1f | "Fixed-N (FD) suffices only if the spread is bounded" | Correct as a statement about this mechanism; slightly overstated as a logical claim (see 1.4) | wording |
| 1g | Square-field ceiling: on ordinary (resp. reversed) squares `rho_N >= u(0)/(1 + (r-2)/N)` (resp. `rho_N <= (1+(r-2)/N)/u(0)`), so `rho_{N_q} -> 1` fails for `N_q >= 3r` | Correct. The proved threshold is `N >= c r` for any `c > 1/(sqrt 2 - 1) = 2.414...`; "order `sqrt q`" in Section 0 should carry that constant | [P] |
| 2a | Lemma A1 (exact recurrence, root included) | Correct | [P] |
| 2b | Lemma A2 (stability) and the induction `\|a_t\| + Delta_t <= 2 (3/2)^t (m_t + 1/n)` | Correct; field-free | [P] |
| 2c | Lemma A3 (parity step at zero floor): polynomial chosen on the range of the approximant, uniform in `q`; additive error `e_{t+1} <= e_t + eta_t/2` | Correct given (I0) to (I3) | [P] given [R] |
| 2d | Inputs (I0) to (I3) "as reviewed in R197" | (I0) = R197 step 14, (I1) = step 18, (I2) = steps 19 to 20, (I3) = step 21. The passage to real parts (dual rule) is from pass 13 section 2 and was not itself reviewed in R197; the candidate says so. Minor; see 2.4 | [R] |
| 2e | Hidden characteristic restriction | None introduced by the transfer (A1 to A3 are field-free). The R197 audit's own caveat (proofs inside Rojas-Leon not searched for one) is inherited and correctly flagged | [R] |
| 2f | Theorem A as stated (fixed `t`, all prime powers `q = 1 mod 4`, both orientations, no rate, not uniform in `t`) | Correct at agent level, conditional on the R197 package plus the pass 13 realness step | [P] given [R] |
| 3 | Novelty finding: B4 is the pass 9 one-sided criterion plus the pass 13 fixed-width theorem, R332 row C5 | Confirmed. I checked the dictionary `\|\|P b_0^*\|\|^2 = D_sigma^2 M_0`, `M_0 = 1/u(0)^2` | [P] |
| 4 | Checker replay and my own spot checks | Replay `cmp` exit 0 (65 s). Independent code agrees with the saved rows to all printed digits; B1 and both identities hold in every case I ran | [N] |
| 5 | Status change in the R332 table | None. No row changes class or missing input. See section 5 | judgment |

Overall: **supported, with minor wording corrections.** The candidate's mathematics is correct, its scope statements are accurate, and its own novelty finding is right: the reduction was already on record, through the quadratic path, as row C5.

## 1. Part (b)

### 1.1 Identities [P]

Energy. `z_{t+1} = (z_t + K phi_t)/2`, `delta_t = (K phi_t - z_t)/2`; the parallelogram law gives `||z_{t+1}||^2 + ||delta_t||^2 = (||z_t||^2 + ||K phi_t||^2)/2`. With `K^2 = I - J`, `||phi_t||^2 = ||z_t||^2 + 4` (root weight one, zero floor) and `||J phi_t||^2 = ||phi_t||_1^2/n = 4 g_t^2`, this is `||z_t||^2 + 2 - 2 g_t^2`. Telescoping from `z_0 = 0` gives (2.1). `J z_t = 0` for all `t` since `JK = 0`.

Drift. `z + K phi = (I+K)A_+ - (I-K)A_-`, `(I +- K)/2 = P_+- + J/2`, and `J(A_+ - A_-) = Jz = 0` give `z_{t+1} = P_+ A_+ - P_- A_-`. For `P_+ v = 0` one has `Kv = -(I-J)v`, hence `P_- v = (I-J)v`, and `<A_-, Jv> = (sum A_-)(sum v)/n = g_t` when `sum v = sqrt n`. So `<z_{t+1}, v> = g_t - <A_-, v>`, `<delta_t, v> = g_t - <A_+, v>`, and (2.2) follows. The plus-cone version is symmetric (`P_+ u = (I-J)u` when `P_- u = 0`). Both identities use no sign on `v`, `u`; the candidate says so correctly.

### 1.2 Proposition B1 and Corollary B2 [P]

`A_+(0) = (sqrt(a^2+4) + a)/2 = exp(arsinh(a/2))`, and `A_{+,t} >= 0` everywhere because `phi >= |z|`. So `<A_{+,t}, v> >= exp(gamma_t) v(0)`. Cauchy-Schwarz and (2.1): `sum g_t <= sqrt(N (N - X^2/2)) <= N - X^2/4` (using `sqrt(1-s) <= 1 - s/2` on `[0,1]`; `X^2 <= 2N` holds because `sum g_t^2 >= 0`). `-<z_N, v> = -<z_N, v - Jv> <= bX`. Hence `N v(0) rho_N <= N - X^2/4 + bX <= N + b^2`. The step is short and correct; it removes any need for `||z_N|| <= 2D` or a fixed point.

B2: the upper side is B1 at a minimizing optimal `v` (`v(0) = kappa`). The lower side is B1 on the plus side at a minimizing optimal `u` with `u(0) = 1/kappa` (product identity [R]) and `1/rho_N <= rhobar_N` (arithmetic-harmonic mean). Optimal rows exist and the minimum of the bulk norm over the compact optimal face is attained. `||v - Jv||^2 = ||v||^2 - 1`, consistent with the R220 normalization `||v_*||^2 = D_-^2 + 1` (R220 audit section B).

### 1.3 Consequences [P]

- `D_+-^2 <= D^2 <= 2D^2 <= 2D sqrt(D^2+1)`, so (2.3) implies the R220 interval and its `2D^2/N` variant. The R220 derivation as the candidate restates it (Fejer monotonicity of the averaged nonexpansive map toward a fixed point of norm `D`) is also correct.
- Square-root forms: from (2.2) with `sum g_t <= N` and `||z_N||^2 <= 2N`. `D^2/N <= D sqrt(2/N)` iff `N >= D^2/2`; in the complementary range `D sqrt(2/N) > 2`, so both right sides exceed 3. Correct.
- Approximate rows: B1 needs no optimality, so `v_q(0) >= (1 - o(1)) kappa_q` suffices. Correct.
- B3: all four forms check. In the larger-side form, the case split `sigma(q) = -` (then `kappa >= 1`, use L) and `sigma(q) = +` (then `kappa <= 1`, use U) is valid along an arbitrary mixed sequence.
- B4: on the side `-`, `1 <= kappa <= (1 + C/N)/rho_N`; on the side `+`, `1 - kappa <= 1 - 1/(rho_N(1+C/N))`, whose limit `(C/N)/(1+C/N)` is at most `C/N`. So `limsup |kappa - 1| <= C/N` for each fixed `N`, then `N -> infinity`. Correct, and the selector's `2C/N` is confirmed as a weaker constant.
- The converse (persistent gap forces divergent larger-side spread) is correct: `D_-^2 >= N(kappa rho_N - 1) -> N c`. Pass 9 states the same converse.

### 1.4 "Fixed-N (FD) suffices only if the spread is bounded"

What is proved: with only the qualitative fixed-depth statement, the inequality (2.3) concludes exactly when the larger-side spread is bounded; with unbounded spread it gives nothing at any fixed `N`. That is correct as a statement about the mechanism. As a logical claim it is slightly too strong: (FD) at every fixed `t` gives, by a diagonal argument, some `omega(q) -> infinity` with `sup_{t < omega(q)} |a_t| -> 0`, hence `rho_{omega(q)} -> 1`, so B3 already applies along any sequence with `D_sigma^2 = o(omega(q))`. The candidate records this diagonal function in Section 3.4; the point is only that `omega` is not explicit, so no unbounded spread hypothesis can be checked against it. Suggested wording: "with no rate, (FD) closes the chain under bounded spread; any unbounded spread needs an explicit growing horizon."

### 1.5 Square ceiling [P]

At `q = r^2`, the subfield row in frequency coordinates is constant `sqrt n/m` on the `m = (r+1)/2` characters trivial on `F_r^*`. So `u(0) = 2 sqrt n/(r+1) = (r-1)/sqrt n`, `||u - Ju||^2 = n/m - 1 = r - 2`. It lies in `C_+` for `K`: in the group domain it is a multiple of the indicator of `F_r^*`, and for `a` in `F_r^*`, `a != 1`, `1 - a` is a nonzero element of `F_r`, hence a square in `F_{r^2}`, so `s(a) = +1`. B1 then gives the stated bounds. With `u(0) -> sqrt 2` the ordinary bound exceeds one for `N >= c r` whenever `sqrt 2/(1 + 1/c) > 1`, that is `c > 2.414`; at `c = 3` the limit is `0.75 sqrt 2 = 1.0607`, so "exceeds 1.06 for large `r`" is correct (from about `r = 80`). For `N` of order `r` with a smaller constant the ceiling proves nothing; there only the measured deviations of Section 6 speak, and they are [N].

## 2. Part (a)

### 2.1 Lemma A1 [P]

`sqrt n K_{k0} = x_k` and `K_{k0} |Y(0)| = x_k |a|`, so `sqrt n K phi = b x + K|Y|` at every coordinate, root included. The root line uses `x_0 = -1/sqrt n` and `(K|Y|)(0) = n^(-1/2) <x, |Y|>` (with `lambda_{-j} = lambda_j`, which holds because `s(a^{-1}) = s(a)` when `chi(-1) = 1`). Matches pass 13 (1) with the averaged update in place of `d K Phi`, and R197 step 22 at `tau = 0`.

### 2.2 Lemma A2 and the reduction to `mu_t -> 0` [P]

`|b - 2| <= |a|` since `0 <= sqrt(a^2+4) - 2 <= |a|`. The two inequalities follow from `||K|| <= 1`, 1-Lipschitz `|.|`, `||x||_{2,n} < 1` and `b <= 2`. With `S_t = |a_t| + Delta_t`: `S_{t+1} <= (3/2) S_t + 1/n + m_t/2`, `S_0 = 0`, so `S_t <= 2((3/2)^t - 1)(1/n + m_t/2)`; the candidate's `c_t = 2 (3/2)^t` is valid. The converse direction (`a_t -> 0` for all `t` implies `mu_t -> 0`) also holds from the root line, so "equivalent" is accurate.

### 2.3 Lemma A3 [P given (I0) to (I3)]

The induction is pass 13 section 3 with the averaged update: `B_{t+1} = (B_t + 2 sigma x + sigma B')/2`. The polynomial `P` is chosen on `[-R, R]`, where `R` is the pointwise bound of the approximant, a sum of `|coefficient| * dimension` bounded uniformly in `q` (coefficients may vary with `q` inside fixed bounds; take `R` as the uniform bound). So `P` and its degree do not depend on `q`: **the approximation is uniform in `q`**. The pointwise inequality `| |W| - P(B) | <= |W - B| + eta` needs no bound on the true `W`. The error recursion `e_{t+1} <= e_t + eta_t/2` follows from `||K|| <= 1` and is additive; `limsup` of a sum is at most the sum of `limsup`s. The pairing estimate uses (I2) on `x P(B_t)`, an odd polynomial in real negative expressions. The order of limits (depth and accuracies fixed, `q -> infinity`, then accuracies to zero) is stated correctly, and the description of how the constants grow in `t` (degree of order `R/eta` for `|y|`, by the Jackson-Bernstein rate; ranks and dimensions multiplying) agrees with the R197 audit's account of the depth dependence.

### 2.4 Are the inputs exactly what R197 reviewed?

Mostly yes. (I0) is R197 step 14 (exact, including the trivial frequency), (I1) is step 18 (trace bounded by the convolution dimension at every character, including bad ones), (I2) is steps 19 to 20 (with the explicit constant of the R197 review's item 4), (I3) is step 21. The one ingredient not in the R197 step tables is the passage to **real** expressions, which the candidate takes from pass 13 section 2 and flags. Its weight is small:

- For (I1) and (I3) realness is free: `|Re| <= |.|`, and since `K P(B)` is real, replacing a negative approximant by its real part does not increase the `l2` error.
- For (I2) on real parts one needs `conj A(M) = A(M^dual)` off `O(1)` frequencies. Pass 13 derives it from purity at good characters; R197 step 3 gives that the dual of a negative object is negative. This is standard but was reviewed only at the pass 13 level (the R197 audit confirmed lines 9 and 14 of pass 13 for its repairs, not this step).

So Theorem A is conditional on the R197-reviewed package plus one short pass 13 lemma. The candidate's Section 3.1 states this accurately.

### 2.5 Characteristic

The transfer (A1 to A3) uses only `K` real symmetric with `K^2 = I - J`, `||x||_{2,n} < 1`, and the inputs. It adds no characteristic or primality condition. The inputs carry the R197 audit's stated caveat (no search for a characteristic restriction inside the proofs of the two Rojas-Leon statements), which the candidate lists among the things it did not check. The claim "limit over all prime powers jointly" holds because the constants depend only on ranks, dimensions and bad-character counts (R197 review item 4, R197 audit (c)).

## 3. Novelty

**Restatement (already on record).**

- Pass 9, "one-sided criterion": `M_r <= M_0 + r ||u_0||^2` with `u_0 = P b_0^*` the minimum-norm rooted endpoint witness on the sign with `M_0 <= 1` (larger theta). Under fixed-width convergence, a uniform bound on `||u_0||^2` gives the theta limit, with the same converse. Pass 13 proves fixed-width convergence `M_{q,sigma}(r) -> 1` at zero floor for every `q = 1 mod 4` and both signs, using the same parity package.
- Dictionary [P]: `b_0^* = u/u(0)` for a minimizing optimal row `u` of mass `sqrt n` in `C_sigma`; `P_sigma b = (I-J) b` on that cone, so `||P b_0^*||^2 = ||u - Ju||^2/u(0)^2 = D_sigma^2 M_0`, with `M_0 = n/theta_sigma^2 = 1/u(0)^2` bounded above and below. Minimum Euclidean norm and minimum bulk norm select the same witness since the mean is fixed on the optimal face. So pass 9 plus pass 13 is exactly "bounded larger-side spread implies the conjecture", with `r` in the place of `1/N` and the same linear rate. The ledger row "Active supports and the regularized endpoint" lists "Bound the minimum-norm energy on the larger-theta side" as the open item (confirmed). R332 row C5 carries the line, in its weaker moving-width form ("o(log* p) at r_p = p^{-1/3}").
- Pass 13 section 4 already identifies the fixed-width value with the root of the damped fixed point (`m_q(r) = arsinh(z(d)_0/2)`), so part of the orbit language is there as well.

**New as written.**

- The orbit-language corollaries B3 and B4 with exact quantifiers (I found no earlier statement at a free or fixed horizon; R219 E.4 is at `b = 4T`, R220 gives the interval without the conclusion). They are immediate from an audited inequality.
- The one-sided linear inequality B1 for arbitrary (optimal or not) cone rows. A grep of `research/` and `coordination/` for its forms found it only in the candidate. It is the orbit analogue of pass 9's primal trial bound and has the same shape. Its use of the quadratic energy loss to absorb the endpoint pairing is new in the orbit setting and modest in depth.
- Theorem A for the averaged cold orbit at zero floor. It combines pass 13 section 3 (zero floor, `d K Phi` with any `d` in `[0,1]`; pass 13 itself says the induction applies to any even Lipschitz activation with bounded marked forcing) and R197 step 27 (averaged map, positive floor, `tau > 0` unused). Routine, but not written before for this orbit.

**One omission in the comparison.** For the unbounded-spread case the candidate cites pass 14's log-star window. The closer record item is R332 row U2, `cand:growing-depth-marked-window` (`research/parallel-depth-window-30.md`, `research/vanishing-floor-38.md` section 1), which is unreviewed and is stated for Picard iterates at positive floor, uniformly in the floor. A transfer of that window to the averaged cold orbit would, through B3, give the conjecture under `D_sigma^2 = o(log* q)`-type growth, the same scale as C5's missing input. Nothing in R335 attempts that transfer.

## 4. Finite checks [N]

**Replay.** `.venv/bin/python -B research/paley-335-conjecture-26-check.py | cmp - research/paley-335-conjecture-26-check.jsonl` exits 0 here (65 s). The script and output hashes match Section 8 of the candidate.

**Independent spot checks.** Written in my scratchpad, not saved in the repository. They build `K` as a dense circulant from directly summed `lambda_k` (no FFT), construct `F_{r^2}` independently, and use cone rows of my own choosing: the basic rows `(J + P_-sigma) e_0 + c 1` with the least `c` making them nonnegative, a random minus-cone row `(J + P_-) w + c 1`, and the subfield row. Fields: primes 1009, 1013; squares `31^2` and `43^2` (both residue classes of `r` mod 4); both orientations; `N` up to 1984.

- `||K^2 - (I - J)||_max <= 6e-14`, `K` symmetric to `2e-14`, `K1 = 0` to `1.3e-13`.
- Energy identity (2.1) per step: residual at most `2.5e-13`. Drift identity (2.2) and its plus analogue, summed to `N = 1984`: residual at most `3.1e-10` (direct summation).
- Lemma A1 (both lines): residual at most `3.6e-15` for `t < 40`. Lemma A2: no violation in either inequality for `t < 40`.
- B1 holds for every row and every `N <= 1984` in every case. The smallest slack `1 + b^2/N - v(0) m_N` is `0.0045` (subfield row at `31^2`, `N = 1984`), then `0.0061` (`43^2`). At `31^2` the basic minus row has root `0.730297 = 16/sqrt 480`, the exact `kappa` of the ordinary orientation, with bulk norm `0.9375`.
- Agreement with saved checker rows: at `p = 1009`, `max_{t<32} |a_t| = 0.0376341500889` and `rho_32 - 1 = -0.0101622078856` (ordinary), against the saved `0.03763415009` and `-0.01016220789`; at `31^2`, `max |a_t| = 0.178290`, `rho_32 - 1 = 0.0480595` and `rho_1984 = 1.35815678248`, against the saved `1.78e-1`, `0.04805950549` (from `rho_minus_1`) and `1.358156782`.
- The candidate's sharpness example at `q = 127^2`, `N = 2032` (FFT version of my code): `u(0) rhobar_N = 1.044587` against `1 + 125/2032 = 1.061516`; `P_- u = 0` to `3e-15`, `u(0) = 1.403122`, `||u - Ju||^2 = 125`. Matches the candidate.
- Remark 1.1 (reversal negates the orbit) is visible in every pair of runs.

None of these numbers bears on a limit.

## 5. What the round pays

**Mathematically.** One unconditional inequality, sharper than the audited R220 interval and valid for any cone row (B1, B2). One conditional theorem, B4, which restates the C5 criterion in orbit language. One routine extension of the fixed-depth parity statement to the averaged cold orbit at zero floor (Theorem A, agent level, on the R197 package plus a pass 13 lemma). No new hypothesis is removed and no remaining estimate gets smaller.

**R332 rows.** No row changes class or missing input.

- C5: the open item is unchanged. B4 gives an orbit-language form of its fixed-width version ("bounded minimum-norm energy on the larger-theta side"). The C5 entry's own wording (one-width bound at `r_p = p^{-1/3}`, `o(log* p)`) is a weaker hypothesis than bounded spread and is not affected.
- C19: unchanged. R335 confirms that bounded larger-side spread alone makes the first tail unnecessary, but that implication was already available through pass 9 plus pass 13. The first-tail route's own need, (S) at `o(n^{1/6})` with the first tail, is a different trade-off.
- B1: the open fixed-depth statement now has a written zero-floor averaged-orbit form. It is still agent level, and still says nothing at depth growing with `q`.
- U2: untouched. It is the natural input for the unbounded-spread case.

**For the route selection.** The selector's "selected route (BS)" is the existing C5 open item; it has no tool, and the square control already shows (Section 1.5) that its larger-side form fails on squares, so any proof of it must use non-squareness. Recording R335 as a consolidation with an unchanged proof plan is the accurate assessment, as the candidate's own verdict says.

## 6. Corrections requested (wording only; none changes a conclusion)

1. Section 0 item 3 and Section 4: replace "(a) as stated does not suffice" with "with no rate, (a) closes the chain only under bounded spread; unbounded spread needs an explicit growing horizon", in line with the diagonal remark of Section 3.4.
2. Section 0 item 3 and Section 4: the proved square ceiling holds for `N >= c sqrt q` with `c > 1/(sqrt 2 - 1)`; "order `sqrt q`" should carry this constant. Below it only finite measurements apply.
3. Section 5: name R332 row U2 (`cand:growing-depth-marked-window`) as the record's growing-depth statement relevant to the unbounded case, next to pass 14.
4. Section 3.1: the realness step is a pass 13 lemma, not R197-reviewed; the note says so, and the status line of Theorem A could repeat it.

## 7. Not checked

- The proofs inside Katz and Rojas-Leon, and any characteristic restriction in them (inherited caveat).
- Pass 14, `research/parallel-depth-window-30.md`, `research/vanishing-floor-38.md`.
- Whether the minimizing optimal larger-side row at squares has bulk norm exactly `r - 2`. B1 and the ceiling use only that the subfield row is a cone row.
- No interval arithmetic; all numbers are binary64.
