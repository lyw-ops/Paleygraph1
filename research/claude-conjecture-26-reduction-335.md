# R335: is "bounded spread plus the fixed-depth root statement implies Conjecture 26" a theorem?

**Role.** R335 worker, Claude Fable 5.2, fresh context, call `conj26-reduction-335`. This is an agent proof attempt. It is not an audit, not an acceptance record, not human acceptance and not mathematical certification. It dispatches nothing and edits no existing file. The two selector notes were read as claims to check: `research/claude-fable-route-selection-2026-12-08.md` (SHA-256 `1baf96155abc3453ca0c7e4a4683d21494b2fbbca0f7702c3b03a6e1f8c1b6bb`) and `research/conjecture-26-conditional-theorems.md` (SHA-256 `33b40f37ee46ffb421da985e5694ff14109af7ee2ad1b7b52bdaf9c51b0f024d`); both hashes matched at the time of reading.

**Labels.** [P] proved here, by ordinary mathematics, from the inputs named. [R] taken from the record with the status of that record; not rederived here. [N] binary64 finite check; no asymptotic content.

## 0. Answer in brief

1. **(b) is a theorem, and a sharper one than asked.** For every real symmetric `K` with `K1 = 0`, `K^2 = I - J`, every `N >= 1` and every nonnegative minus-cone row `v` of mass `sqrt n`, optimal or not,

       v(0) * rho_N  <=  1 + ||v - Jv||^2 / N,

   and symmetrically for plus-cone rows with the mean of `exp(-gamma_t)`. With optimal rows this gives, for every field and both orientations,

       (1 + D_+^2/N)^(-1)  <=  kappa * rho_N  <=  1 + D_-^2/N        for every N >= 1.

   This is one-sided on each side, linear in `1/N`, and uses neither `||z_N|| <= 2D` nor a fixed point. It implies the R220 interval with `eps_N = 2 D sqrt(D^2+1)/N`, the `2D^2/N` variant and both of the selector's one-sided square-root forms (Section 2). [P]

2. **(a) holds at fixed depth, given the sheaf-theoretic package as reviewed in R197.** For each fixed `t`, the root coordinate `z_t(0)` of the cold orbit tends to zero as `q -> infinity` through all prime powers `q = 1 mod 4`, in both orientations; hence `rho_N -> 1` and the mean of `exp(-gamma_t)` over `t < N` tends to one, for each fixed `N`. The transfer from the positive-floor draft has **no gap**: the three differences (zero floor, averaged update, root weight) are handled by an exact recurrence, an exact stability inequality and Weierstrass approximation of `|y|` on the bounded range of the approximant (Section 3). The transfer step is [P]; the inputs are [R] (R197 review and audit, agent level, sources read there but proofs inside Katz and Rojas-Leon not rederived, and not rederived here either). No rate and nothing uniform in the depth is obtained.

3. **The chain closes exactly when the spread is bounded on the larger-theta side.** If along a sequence of fields the least squared bulk norm of an optimal row on the side whose theta is at least `sqrt n` stays bounded, then (a) at fixed `N` suffices and `kappa -> 1` along that sequence. If the spread is unbounded, (a) as stated does **not** suffice: one needs `rho_{N_q} -> 1` (one-sided, see Corollary 2.4) along horizons with `D^2 = o(N_q)`, a statement uniform in the depth that the fixed-depth argument does not give. On squares no field-general uniform statement can hold beyond `N` of order `sqrt q` (Section 4).

4. **The reduction is already on record in another language.** Pass 9 (`research/parallel-quadratic-limit-9.md`, "one-sided criterion") states that under fixed-width convergence it suffices to bound uniformly the minimum-norm endpoint energy on the larger-theta side, from `M_r <= M_0 + r ||u_0||^2`; pass 13 (`research/parallel-fixed-width-13.md`) proves the fixed-width convergence at zero floor for every `q = 1 mod 4` and both signs, by the same parity argument, and its Section 3 contains the zero-floor fixed-depth proof for the Picard iteration, including the undamped case. The R332 table lists the remaining obligation as row C5. So the orbit-language corollary of the selector is the same reduction with the horizon `N` in the place of `1/r`. What this note adds is the orbit form with exact quantifiers, the sharper one-sided inequality, and the check that the cold orbit itself satisfies (FD) (Section 5).

5. **Nothing here proves Conjecture 26 or either half.** The open hypothesis is the bounded norm of a (near-)optimal row on one side. This note does not attack it.

## 1. Setting

`q = 1 mod 4` is a prime power, `Q` the nonzero squares of `F_q`, `n = (q-1)/2`, `chi` the quadratic character, `s(a) = chi(1-a)` on `Q`. Frequencies are the characters of the cyclic group `Q`; coordinate `0` (the root) is the trivial character. `K = F diag(s) F^(-1)` on real even vectors; `K_jk = lambda_{j-k}/n`, `lambda = Fs`, `lambda_0 = -1`, `|lambda_k| <= sqrt q`. `J` is the projection on constants. `K` is real symmetric, `K1 = 0`, `K^2 = I - J`. `P_sigma = (I - J + sigma K)/2`. Cones `C_sigma = {v >= 0 : P_{-sigma} v = 0}`. Norms are counting norms unless marked `||.||_{2,n} = n^(-1/2) ||.||_2`. `x = lambda / sqrt n = sqrt n * K e_0`; `sum_k x_k = 0` and `||x||_{2,n}^2 = (n-1)/n`.

**Orientation.** The ordinary orientation uses `K`, the reversed one `-K`. Reversal exchanges `P_+` and `P_-`, hence the two cones.

**Cold orbit.** `z_0 = 0`, `phi_t(0) = sqrt(z_t(0)^2 + 4)`, `phi_t(k) = |z_t(k)|` for `k != 0`, `z_{t+1} = (z_t + K phi_t)/2`, `delta_t = z_{t+1} - z_t`, `A_{sigma,t} = (phi_t + sigma z_t)/2 >= 0`, `g_t = ||phi_t||_1 / (2 sqrt n)`, `a_t = z_t(0)`, `gamma_t = arsinh(a_t/2)`, so `A_{sigma,t}(0) = exp(sigma gamma_t)`. Put

    rho_N = (1/N) sum_{t<N} exp(gamma_t),        rhobar_N = (1/N) sum_{t<N} exp(-gamma_t).

By the arithmetic-harmonic mean inequality `rho_N * rhobar_N >= 1`.

**Remark 1.1 (reversal is a sign) [P].** Since `phi` is even in `z`, the orbit of `-K` is `-z_t`. So reversal sends `a_t` to `-a_t` and exchanges `rho_N` and `rhobar_N`. A statement "`a_t -> 0`" covers both orientations at once.

**Theta values.** `kappa = max{ v(0) : v in C_-, sum v = sqrt n } = theta_- / sqrt n`, `kappa_+ = max{ u(0) : u in C_+, sum u = sqrt n } = theta_+ / sqrt n`, and `kappa * kappa_+ = 1` by the product identity `theta_+ theta_- = n` [R]. For a side `sigma` let `O_sigma` be the set of optimal elements of `C_sigma` of mass `sqrt n` and

    D_sigma^2 = min{ ||w - Jw||^2 : w in O_sigma } = min over optimal rows of sum_{a != 1} F_sigma(a)^2,

as in the R220 proof note, Section 3.1 [R]. `D^2 = D_+^2 + D_-^2` is the least squared norm of a zero-floor fixed point [R]. Conjecture 26 is `kappa_p -> 1` through primes in the ordinary orientation.

## 2. Part (b): the prefix inequality and the corollary

Everything in 2.1 to 2.3 holds for every real symmetric `K` with `K1 = 0` and `K^2 = I - J`. No field enters.

### 2.1 Two identities [P; both are on record, rederived here]

**Energy.** `z_{t+1}` and `delta_t` are `(K phi_t +- z_t)/2`, so `||z_{t+1}||^2 + ||delta_t||^2 = (||z_t||^2 + ||K phi_t||^2)/2`, and `||K phi_t||^2 = ||phi_t||^2 - ||J phi_t||^2 = ||z_t||^2 + 4 - 4 g_t^2`. Hence

    ||z_{t+1}||^2 + ||delta_t||^2 = ||z_t||^2 + 2 - 2 g_t^2,
    sum_{t<N} g_t^2 = N - ( ||z_N||^2 + sum_{t<N} ||delta_t||^2 ) / 2  <=  N - ||z_N||^2 / 2.        (2.1)

**Drift.** `z_{t+1} = P_+ A_{+,t} - P_- A_{-,t}` and `sum_i A_{sigma,t}(i) = sqrt n * g_t` (R219 proof note (3.1); the proof is two lines: `z + K phi = (I+K)A_+ - (I-K)A_-`, `(I +- K)/2 = P_+- + J/2`, `J(A_+ - A_-) = J z_t = 0`). For `v` with `P_+ v = 0` and `sum v = sqrt n`: `<z_{t+1}, v> = -<A_{-,t}, P_- v> = -<A_{-,t}, v> + g_t`, and `<z_t, v> = <A_{+,t}, v> - <A_{-,t}, v>`. So `<delta_t, v> = g_t - <A_{+,t}, v>`, and with `z_0 = 0`,

    sum_{t<N} <A_{+,t}, v> = sum_{t<N} g_t - <z_N, v>.                                               (2.2)

For `u` with `P_- u = 0`, `sum u = sqrt n`: `sum_{t<N} <A_{-,t}, u> = sum_{t<N} g_t + <z_N, u>`. No sign condition on `v`, `u` is used in (2.2).

### 2.2 Proposition B1 (one-sided prefix inequality) [P]

*Let `v in C_-` with `sum v = sqrt n`. Then for every `N >= 1`*

    v(0) * rho_N  <=  1 + ||v - Jv||^2 / N.

*Let `u in C_+` with `sum u = sqrt n`. Then for every `N >= 1`: `u(0) * rhobar_N <= 1 + ||u - Ju||^2 / N`.*

*Proof.* Since `A_{+,t} >= 0` and `v >= 0`, `<A_{+,t}, v> >= exp(gamma_t) v(0)`. Since `J z_N = 0`, `<z_N, v> = <z_N, v - Jv>`. By Cauchy-Schwarz and (2.1), `sum_{t<N} g_t <= sqrt(N sum g_t^2) <= sqrt(N^2 - N X^2/2) <= N - X^2/4` with `X = ||z_N||`. Insert in (2.2) with `b = ||v - Jv||`:

    N v(0) rho_N  <=  N - X^2/4 + b X  <=  N + b^2.

The plus side is the same with (2.2) for `u`. QED

The quadratic energy loss `X^2/4` absorbs the endpoint pairing. This is why no bound on `||z_N||` is needed: neither `||z_N|| <= 2D` (which needs a fixed point) nor `||z_N||^2 <= 2N`.

### 2.3 Corollary B2 (the interval; exact quantifiers) [P, given the product identity]

*For every prime power `q = 1 mod 4`, each orientation and every `N >= 1`,*

    (1 + D_+^2/N)^(-1)  <=  kappa * rho_N  <=  1 + D_-^2/N.                                           (2.3)

*More generally, for any `v in C_-`, `u in C_+` of mass `sqrt n`: `v(0) rho_N <= 1 + ||v - Jv||^2/N` and `rho_N >= u(0) / (1 + ||u - Ju||^2/N)`.*

*Proof.* Apply B1 to a minimizing optimal `v` (`v(0) = kappa`) and to a minimizing optimal `u` (`u(0) = kappa_+ = 1/kappa`); then `1/(kappa rho_N) <= rhobar_N / kappa <= 1 + D_+^2/N`. The general form is the same with `u(0)/rho_N <= u(0) rhobar_N`. QED

**Comparison with the forms asked about.**

- *R220 Corollary 3.5.* (2.3) implies `(1+eps_N)^(-1) <= kappa rho_N <= 1 + eps_N` with `eps_N = 2 D sqrt(D^2+1)/N`, since `D_+-^2 <= D^2 <= 2 D sqrt(D^2+1)`. I also rechecked the R220 derivation as written: (2.2), `sum g_t <= N`, `||z_N|| <= 2D` (Fejer monotonicity to a fixed point of norm `D`) and `||v*||^2 = D_-^2 + 1 <= D^2 + 1`. It is correct for every `N >= 1`, every field and both orientations. The `2D^2/N` variant (using `J z_N = 0`) is also correct. [P]
- *The selector's one-sided forms.* `kappa rho_N <= 1 + D_- sqrt(2/N)` and `1/(kappa rho_N) <= 1 + D_+ sqrt(2/N)` are correct: use `sum g_t <= N` and `||z_N||^2 <= 2N` in (2.2). They are weaker than (2.3) when `N > D_-^2/2` (resp. `D_+^2/2`) and stronger when `N` is smaller, a range in which both right sides exceed 3. [P]
- *Approximate rows.* B1 needs no optimality. If `v_q in C_-` has `v_q(0) >= (1 - o(1)) kappa_q`, the conclusion for `kappa_q` follows with `||v_q - Jv_q||^2` in place of `D_-^2`. No rate on the duality gap is needed, unlike R220 Corollary 3.3, because only one row and only the root are used. [P]

### 2.4 Corollary B3 (free horizon; exact quantifiers) [P]

Let `S` be an infinite set of pairs (field order `q = 1 mod 4`, orientation), and let `N_q >= 1` be integers (they may depend on the pair; they may be constant or grow).

- **(L-form)** *If there are `v_q in C_-` of mass `sqrt n` with `v_q(0) >= (1-o(1)) kappa_q`, `||v_q - Jv_q||^2 = o(N_q)`, and if `liminf rho_{N_q} >= 1` along `S`, then `limsup kappa_q <= 1` along `S`.*
- **(U-form)** *If there are `u_q in C_+` of mass `sqrt n` with `u_q(0) >= (1-o(1))/kappa_q`, `||u_q - Ju_q||^2 = o(N_q)`, and if `limsup rho_{N_q} <= 1` along `S`, then `liminf kappa_q >= 1` along `S`.* (What B1 uses directly is `liminf rhobar_{N_q} >= 1`; this follows from `limsup rho_{N_q} <= 1` because `rho rhobar >= 1`.)
- **(Two-sided)** *If `D_q^2 = o(N_q)` and `rho_{N_q} -> 1` along `S`, then `kappa_q -> 1` along `S`.* This is the corollary as the selector stated it.
- **(Larger side only)** *For each pair let `sigma(q)` be a side with `theta_{sigma(q)} >= sqrt n`. If `D_{sigma(q)}^2 = o(N_q)` and `rho_{N_q} -> 1` along `S`, then `kappa_q -> 1` along `S`.*

*Proof.* (L): `kappa_q (1-o(1)) rho_{N_q} <= 1 + o(1)`. (U): `kappa_q^(-1) (1-o(1)) rhobar_{N_q} <= 1 + o(1)` and `rhobar >= 1/rho`. For the last item: if `sigma(q) = -`, then `kappa >= 1` and (L) gives `kappa <= 1 + o(1)`; if `sigma(q) = +`, then `kappa <= 1` and (U) gives `kappa >= 1 - o(1)`. QED

**Corollary B4 (bounded spread plus (FD)) [P given Theorem A].** *Let `S` be an infinite set of pairs along which `D_{sigma(q)}^2 <= C` for a constant `C`. Then, using only the fixed-depth statement of Theorem A, `kappa_q -> 1` along `S`. Explicitly, for every fixed `N`,*

    limsup_S |kappa_q - 1|  <=  C/N.

*Proof.* By Theorem A, `rho_N -> 1` for each fixed `N`. From (2.3), on the side `-`: `1 <= kappa <= (1 + C/N)/rho_N`; on the side `+`: `1 >= kappa >= 1/(rho_N (1 + C/N))`. Let `q -> infinity`, then `N -> infinity`. QED

In particular: **(BS) `limsup_p D_p^2 < infinity` through primes, or only its larger-side half, together with (FD) implies Conjecture 26.** The selector's bound `2C/N + o(1)` is confirmed; the constant can be taken `C/N` with `C` the one-sided bound.

**What B4 does not give.** A necessary condition: by (2.3) and Theorem A, along any sequence with `kappa - 1 >= c > 0` one has `D_-^2 >= N c - o(1)` for each fixed `N`, and along any sequence with `1/kappa - 1 >= c > 0` one has `D_+^2 >= N c - o(1)`. So if the conjecture fails along a subsequence, the spread on the larger side tends to infinity there (the same converse is in pass 9). Whether the conjecture implies bounded spread is not known.

## 3. Part (a): (FD) for the cold orbit at zero floor

**Theorem A [P for the transfer; inputs R].** *For every fixed `t >= 0`, `a_t = z_t(0) -> 0` as `q -> infinity` through all prime powers `q = 1 mod 4`, for the cold orbit of `K` and of `-K`. Consequently, for every fixed `N >= 1`, `rho_N -> 1` and `rhobar_N -> 1`. In addition `||sqrt n z_t - W_t||_{2,n} -> 0` for the model orbit `W_t` of 3.2, and `n^(-1) sum_k h(sqrt n z_t(k)) -> 0` for every odd Lipschitz `h`.*

No rate is claimed. The convergence is not claimed uniform in `t`.

### 3.1 Inputs [R]

The package is the one of `research/iteration-parity.md` as reviewed in R197 (`research/native-claude-review-iteration-parity-197.md`, steps 1 to 21, Repairs 1 to 3; `research/native-claude-audit-197.md`, critical steps (a) to (e)), in the form stated in `research/parallel-fixed-width-13.md`, Section 2. I use it only through the following four statements. A *real negative expression* is the real part of a finite linear combination of fields `A(M)`, `M` negative objects, with the number of terms, the coefficients, the convolution dimensions and the generic ranks bounded independently of `q`.

- **(I0)** `x = -sqrt(q/n) A(L)` exactly, at every frequency, for the rank-one negative object `L`; `sqrt(q/n) <= sqrt(5/2)`. So `x` is a real negative expression.
- **(I1)** Every real negative expression is bounded pointwise by a constant independent of `q` (the sum of `|coefficient| * dimension`).
- **(I2)** A fixed odd real polynomial in finitely many real negative expressions has normalized mean `O(q^(-1/2))`, the constant depending on the polynomial and the complexity bounds only.
- **(I3)** For a fixed even real polynomial `P` and a real negative expression `B`, there is a real negative expression `B'` with `||K P(B) - B'||_{2,n} = O(q^(-1/2))`, constants as in (I2). Coefficients may vary with `q` inside fixed bounds.

Status of the inputs: the R197 review marks the geometric core "sourced" (cited statements read at source, hypotheses compared; proofs inside the sources not rederived) and the remaining steps "proved"; the R197 audit confirms with corrections that change no conclusion; both are agent records. Both state that the argument holds for all prime powers `q = 1 mod 4` with constants free of the field and the characteristic; the audit adds that it did not look for a hidden characteristic restriction inside the proofs of the two Rojas-Leon statements. I did not reread Katz or Rojas-Leon. Realness (the passage to real parts, through `conj A(M) = A(M^dual)` up to `O(1)` frequencies) is in pass 13, Section 2; the R197 review's step 23 uses real approximants without comment.

The sign of `K` is immaterial for (I3): `-B'` is again a real negative expression.

### 3.2 Exact recurrence and the model [P]

Put `Y_t = sqrt n z_t` (all `n` coordinates, the root included, so `Y_t(0) = sqrt n a_t`) and

    b_t = sqrt(a_t^2 + 4) - |a_t|,     0 < b_t <= 2,     |b_t - 2| <= |a_t|.

**Lemma A1.** *For the cold orbit of `sigma K`, `sigma = +-1`, and every `t`:*

    Y_{t+1} = ( Y_t + sigma b_t x + sigma K|Y_t| ) / 2,
    a_{t+1} = ( a_t - sigma b_t/n + sigma n^(-1) <x, |Y_t|> ) / 2.

*Proof.* `sqrt n (K phi_t)(k) = sqrt n K_{k0} phi_t(0) + sum_{j != 0} K_{kj} |Y_t(j)| = x_k sqrt(a_t^2+4) + (K|Y_t|)(k) - K_{k0} |Y_t(0)|`, and `K_{k0} |Y_t(0)| = (lambda_k/n) sqrt n |a_t| = x_k |a_t|`. This holds for every `k`, the root included. The second line is the coordinate `k = 0` divided by `sqrt n`: `x_0 = -1/sqrt n` and `(K|Y_t|)(0) = n^(-1/2) <x, |Y_t|>`. QED

This is the recurrence of pass 13, Section 3, equation (1), with the averaged update in the place of the damped Picard update, and it agrees with the draft's `b_t = sqrt(4 + a_t^2) - sqrt(a_t^2 + 4 tau/n)` at `tau = 0`. The root weight enters only through the bounded scalar `b_t`.

**Model orbit.** `W_0 = 0`, `W_{t+1} = ( W_t + 2 sigma x + sigma K|W_t| ) / 2`. Put `mu_t = n^(-1) <x, |W_t|>` and `Delta_t = ||Y_t - W_t||_{2,n}`.

**Lemma A2 (stability; exact, every field) .** *`Delta_0 = 0`, and for every `t`*

    Delta_{t+1} <= Delta_t + |a_t|/2,
    |a_{t+1}|   <= |a_t|/2 + 1/n + |mu_t|/2 + Delta_t/2.

*Proof.* `Y_{t+1} - W_{t+1} = (Y_t - W_t)/2 + sigma (b_t - 2) x/2 + sigma K(|Y_t| - |W_t|)/2`. Use `||K|| <= 1`, the 1-Lipschitz bound for `|.|`, `||x||_{2,n} < 1` and `|b_t - 2| <= |a_t|`. For the root, `|n^(-1)<x,|Y_t|> - mu_t| <= ||x||_{2,n} Delta_t` and `b_t <= 2`. QED

So with `m_t = max_{s<t} |mu_s|`, induction gives `|a_t| + Delta_t <= c_t (m_t + 1/n)` with `c_t` depending on `t` only (one may take `c_t = 2 * (3/2)^t`). **Theorem A is therefore equivalent to: `mu_t -> 0` for each fixed `t`.** This step uses nothing about the field.

### 3.3 Lemma A3 (the parity step at zero floor) [P from (I0) to (I3)]

*For every fixed `t` and every `eta > 0` there are real negative expressions `B_t = B_{t,q}`, of complexity bounded independently of `q`, with `limsup_q ||W_t - B_t||_{2,n} <= eta`. Consequently `mu_t -> 0`.*

*Proof.* Induction on `t`, with `B_0 = 0`. Let `B_t` be given with `limsup ||W_t - B_t||_{2,n} <= e_t`, and let `R` be its pointwise bound from (I1); `R` does not depend on `q`. Fix `eta_t > 0`. By the Weierstrass theorem applied to `sqrt` on `[0, R^2]` there is a real even polynomial `P` with

    sup_{|y| <= R} | |y| - P(y) | <= eta_t.

`P` depends on `R` and `eta_t` only, hence not on `q`. Pointwise, `| |W_t(k)| - P(B_t(k)) | <= |W_t(k) - B_t(k)| + eta_t`, because `|B_t(k)| <= R`; no bound on the true `W_t` is used. So `|| |W_t| - P(B_t) ||_{2,n} <= ||W_t - B_t||_{2,n} + eta_t`. By (I3) there is a real negative expression `B'` with `||K P(B_t) - B'||_{2,n} = O(q^(-1/2))`. Put `B_{t+1} = ( B_t + 2 sigma x + sigma B' )/2`, a real negative expression by (I0). Then

    ||W_{t+1} - B_{t+1}||_{2,n} <= ||W_t - B_t||_{2,n}/2 + ( ||W_t - B_t||_{2,n} + eta_t )/2 + O(q^(-1/2)),

so `e_{t+1} <= e_t + eta_t/2`. Choosing `eta_s = eta/t` for `s < t` gives `e_t <= eta/2`.

For the pairing: with the same `B_t` and an even `P` of accuracy `eta'` on `[-R, R]`,

    |mu_t| <= ||x||_{2,n} ( ||W_t - B_t||_{2,n} + eta' ) + | n^(-1) sum_k x_k P(B_t(k)) |.

`x P(B_t)` is a fixed odd polynomial in the real negative expressions `x` and `B_t`, so its mean is `O(q^(-1/2))` by (I2). Hence `limsup_q |mu_t| <= e_t + eta'`, for every choice of the accuracies. QED

*Proof of Theorem A.* Lemma A3 and Lemma A2 give `a_t -> 0` and `Delta_t -> 0` for each fixed `t`, for `sigma = +1` and `-1` (or use Remark 1.1). Then `exp(+-gamma_t) -> 1` for each fixed `t`, and the two means over `t < N` tend to one. For an odd Lipschitz `h`, approximate by an odd polynomial on `[-R, R]` and use (I2) with `B_t`, as in Repair 4 of the R197 review. QED

### 3.4 The three points the brief asked to check

1. **Does the even polynomial approximation of `|.|` work?** Yes. The positive floor is used nowhere in the fixed-depth induction: the argument needs an even, 1-Lipschitz activation that is uniformly approximable by even polynomials on compact intervals. `|y|` is such a function. The R197 review (end of Section 4) and the R197 audit (after its repair table) both remark that `tau > 0` is not used at fixed depth, and pass 13, Section 3, carries out the induction at zero floor for the damped Picard map with any damping in `[0,1]`. Pass 13, Section 5, shows that the stronger rank-weighted Banach-algebra route of `research/uniform-fixed-depth.md` does fail at zero floor (the formal norm of `|2 cos|` diverges); that does not touch the normalized `l2` route used here.
2. **Uniformity in the field order.** The polynomial is chosen on the range `[-R, R]` of the *approximant*, and `R` is a sum of `|coefficient| * dimension` over a fixed expression, independent of `q` (I1). So the polynomial, its degree and its coefficients are independent of `q`. The only `q`-dependence is in the `O(q^(-1/2))` terms of (I2) and (I3), whose constants depend on the expression. The limit is over all prime powers `q = 1 mod 4` jointly, not along a fixed characteristic.
3. **Propagation through `N` steps.** In normalized `l2` the error is additive, with no amplification: `e_{t+1} <= e_t + eta_t/2`, because the averaged map is nonexpansive, `K` is a contraction and `|.|` is 1-Lipschitz. The transfer from the model to the true orbit is also additive (Lemma A2). What is not controlled is the complexity: the range `R_{t+1}` is bounded by `R_t/2 + sqrt(5/2) +` the weighted coefficient sum of `P` on products of the previous objects, the degree of `P` needed for accuracy `eta_t` on `[-R, R]` is of order `R/eta_t` for `|y|` (it is `O(log(1/eta_t))`-type only at positive floor, where the activation is analytic), and ranks and dimensions multiply under convolution. So the constant `C(t, eta)` in front of `q^(-1/2)` grows without any useful bound in `t`, and the statement is a double limit: depth and accuracies fixed, then `q -> infinity`, then accuracies to zero. This is the same place where the R197 audit locates the depth dependence. Zero floor makes the constants worse than positive floor but changes nothing at fixed depth.

**Located limits of the transfer.** There is no gap for fixed `N`. There is no statement for `N = N_q -> infinity`: the argument gives no explicit `omega(q) -> infinity` with `sup_{t <= omega(q)} |a_t| -> 0` (such a function exists by a diagonal argument, with no rate).

## 4. Which joint statement closes the chain

- **Bounded case.** If the larger-side spread is bounded along the sequence, Theorem A as stated suffices (Corollary B4). The order of limits is: `N` fixed, `q -> infinity`, then `N -> infinity`. No uniformity in the depth is needed.
- **Unbounded case.** If `D_{sigma(q)}^2 -> infinity`, Corollary B3 needs horizons `N_q` with `D_{sigma(q)}^2 = o(N_q)` and the root statement at those horizons: `liminf rho_{N_q} >= 1` when the larger side is `-`, `limsup rho_{N_q} <= 1` when it is `+`. Theorem A does not supply this. A uniform version "`sup_{t < N_q} |a_t| -> 0`" would, and so would any explicit-rate form of (FD). On record in the quadratic-path language, pass 14 states uniform balance down to widths `r` with `r log_2^* q -> infinity` (ledger row "Fixed positive widths and a slow moving cutoff"), which corresponds to a spread of size `o(log_2^* q)`; I did not recheck pass 14 and did not transfer it to the orbit.
- **A field-general ceiling [P; uses only that the subfield row is a plus-cone row].** On ordinary prime squares `q = r^2` the subfield row `u` has `u(0) = (r-1)/sqrt n -> sqrt 2` and `||u - Ju||^2 = r - 2`. By B1, `rhobar_N <= (1 + (r-2)/N)/u(0)`, so `rho_N >= u(0)/(1 + (r-2)/N)`. For `N >= 3r` this exceeds `1.06` for large `r`. So `rho_{N_q} -> 1` is false on ordinary squares for `N_q >= 3 sqrt q`; by Remark 1.1 the reversed orbit has `rho_N <= (1 + (r-2)/N)/u(0)`, below `0.95` in the same range, so it is false on reversed squares as well. Any proof of the root statement at horizons of order `sqrt q` or more must use an input that fails on squares; below that scale the square control does not forbid a field-general proof. The measured deviation at squares is already of order `0.03` to `0.05` at `N = r` [N].

## 5. Is the free-horizon corollary already on record?

Files read for this: `research/gpt-isolated-audit-219.md` (Section E), `research/gpt-isolated-audit-220.md` (Sections A, B, E, F), the two proof notes `research/native-claude-zero-floor-negative-part-219.md` and `research/native-claude-optimal-pair-spread-220.md`, `research/iteration-parity.md`, the R197 review and audit, `research/parallel-quadratic-limit-9.md`, `research/parallel-fixed-width-13.md`, the pass 9 to 14 paragraphs and table rows of `research/ledger.md`, and row C5 of `research/claude-route-status-audit-332.md`. The ledger was searched by keyword, not read in full.

- **In the orbit language: not found.** R219 audit E.4 states `kappa rho_b = 1 + o(1)` at `b = 4T` under `D_p^2 = o(T)`, and "under (S), the further hypothesis `rho_b -> 1` would give the full theta limit". R220 Corollary 3.5 states the interval for every `N >= 1` and its audit confirms it, but neither draws the conclusion at a free or fixed horizon. So the selector's corollary, as a statement about `rho_N` at arbitrary `N`, is new as a written statement, and it is an immediate consequence of an audited inequality.
- **In the quadratic-path language: on record since passes 9 and 13.** With `Q_r = J + r P + r^(-1) N` and `M_r = min{ b^T Q_r b : b >= 0, b_0 = 1 }`, the endpoint is `M_0 = n/theta_sigma^2`, and the trial `b_0^*` (the minimum-norm optimal row) gives `M_r <= M_0 + r ||P b_0^*||^2`. Pass 9 states: "Under fixed-`r` convergence, it would suffice to bound uniformly the minimum-norm endpoint energy `||u_0||^2` of the sign with `M_0 <= 1` (the larger theta)", with the converse that a persistent gap forces that energy to diverge. Pass 13 proves `M_{q,sigma}(r) -> 1` for every fixed `r > 0`, every `q = 1 mod 4` and both signs, at zero floor. Since `||P b_0^*||^2 = D_sigma^2 / u(0)^2` with `u(0)` bounded above and below, this is exactly "bounded larger-side spread implies the conjecture", with `r` in the place of `1/N` and the same linear rate as (2.3). The ledger row "Active supports and the regularized endpoint" lists the remaining item as "Bound the minimum-norm energy on the larger-theta side", and the R332 table carries the line as C5. The status of passes 9 and 13 is that of the early ledger (checked within the pass; pass 13 "checks the fixed positive width proof against the local convolution and Mellin theorems"); they predate the acceptance records, and R197 is the agent review of the common geometric core.
- **At positive floor: on record in the draft.** `research/iteration-parity.md`, "The remaining analytic limit", states that `limsup_p ||v*_{p,tau}||_2 < infinity` for each fixed `tau` in a sequence tending to zero would prove the conjecture, by the same three-limit scheme. The R219 proof note links its positive-floor variant to that criterion.
- **(FD) at zero floor: on record for the Picard map, not for the averaged cold orbit.** Pass 13, Section 3, proves `a_t -> 0` at fixed depth for `v_{t+1} = d K Phi(v_t)` with the same activation and any `d in [0,1]`. The R197 review, step 27, covers the averaged map at positive floor and remarks that `tau > 0` is not used. Theorem A above is the combination; I found it written nowhere for the cold orbit.

**Consequence for the route selection.** The selector's verdict item 2 ("the horizon is free ... none of these is on the critical path") is correct as mathematics, but the reduction to one open hypothesis is not new: it is the C5 line of the record, reached there through the quadratic path. What is new is that the R220 orbit interval gives the same reduction with the first-tail program off the path, in a one-sided form and for approximate rows.

## 6. Finite checks [N]

Script `research/paley-335-conjecture-26-check.py`, saved output `research/paley-335-conjecture-26-check.jsonl` (94 records). Binary64 with FFTs; primes `1009` to `4000037` and prime squares `31^2` to `1999^2`, both orientations. Controls were run before the proof was written up; they found no gap. None of these numbers is evidence about a limit.

**Fixed depth (records `fixed_depth`, depth 32).** `max_{t<32} |a_t|` and the same times `sqrt q`:

| field | q | max abs a_t | times sqrt q | rho_32 - 1 (ordinary) |
|---|---:|---:|---:|---:|
| prime | 1009 | 3.76e-2 | 1.20 | -1.02e-2 |
| prime | 4001 | 2.12e-2 | 1.34 | -3.83e-3 |
| prime | 16001 | 1.81e-2 | 2.29 | -4.66e-3 |
| prime | 64013 | 9.09e-3 | 2.30 | 3.39e-3 |
| prime | 256057 | 1.52e-3 | 0.77 | -1.57e-4 |
| prime | 1000033 | 2.42e-3 | 2.42 | 7.66e-4 |
| prime | 4000037 | 2.55e-4 | 0.51 | -3.93e-5 |
| square | 31^2 | 1.78e-1 | 5.53 | 4.81e-2 |
| square | 61^2 | 5.90e-2 | 3.60 | 1.01e-2 |
| square | 127^2 | 5.57e-2 | 7.07 | 1.50e-2 |
| square | 251^2 | 3.03e-2 | 7.62 | 7.44e-3 |
| square | 499^2 | 9.35e-3 | 4.67 | 1.41e-3 |
| square | 1009^2 | 6.65e-3 | 6.71 | 1.85e-3 |
| square | 1999^2 | 3.35e-3 | 6.69 | 9.60e-4 |

The reversed orientation gives the same `|a_t|` with `rho` and `rhobar` exchanged, as Remark 1.1 says. The stability inequality `Delta_t <= (1/2) sum_{s<t} |a_s|` of Lemma A2 holds at every step of every run (largest excess `6.3e-16`, rounding). The model pairings `mu_t` are of the same size as `a_t`. On squares the sign of `rho_32 - 1` is positive in the ordinary orientation in all seven rows, in the direction of the eventual limit `rho -> sqrt 2`.

**Drift identity and Proposition B1 (records `drift`).** For the basic row in each cone (primes `1009`, `16001`; squares `31^2`, `61^2`, `127^2`; `N` up to 512) and for the subfield row at the three squares (`N = 8, 64, 512, 16r`), in both orientations: the identity (2.2) holds with residual at most `5.0e-12`; the linear inequality of B1 and the square-root form hold in all 60 records. For the subfield row the linear bound is not far from sharp: at `q = 127^2`, `N = 2032`, `u(0) rhobar_N = 1.0446` against `1 + 125/2032 = 1.0615`.

**Squares with exact kappa (records `square_track`, `N` up to `64 r`).** With `theta_+ = r - 1`, `theta_- = (r+1)/2` [R]: `kappa rho_N` moves from `kappa` (about `0.72` ordinary, `1.39` reversed) at small `N` to within `0.012` of one at `N = 64 r`, as (2.3) requires. The quantity `max_N N (rhobar_N/kappa - 1)`, a lower bound for `D_+^2` by (2.3), is `20.0`, `42.0`, `90.6` at `r = 31, 61, 127`, against the subfield value `r - 2 = 29, 59, 125`. So at squares the interval is active at the scale `N` of order `r`, the root statement fails there, and the bounded-norm premise fails; this is the predicted control pattern.

At primes `kappa_p` is not available without an LP solve, so (2.3) was not tested at primes here; the R220 audit tested its weaker interval on 1381 primes.

## 7. Scope, status by statement, and what was not checked

| Statement | Status here |
|---|---|
| Proposition B1, Corollaries B2, B3 | Proved [P] for every real symmetric reflection with constant kernel; B2 uses the product identity [R]. |
| The R220 interval, its `2D^2/N` variant, the selector's two square-root forms | Rechecked and correct [P]; all are implied by (2.3) in the range where they are informative. |
| Lemmas A1, A2 | Proved [P], exact at every field. |
| Lemma A3, Theorem A | Proved [P] from (I0) to (I3); those inputs are [R], agent-reviewed in R197, not rederived here. |
| Corollary B4: bounded larger-side spread implies `kappa -> 1` | Conditional theorem: [P] given Theorem A. The hypothesis is open at primes and false on the larger side at squares. |
| Root statement at growing horizons | Not proved. Not provable field-generally at `N >= 3 sqrt q`. |
| Conjecture 26, either half, (BS) | Not proved, not attacked. |

Not checked:

- The proofs inside Katz and Rojas-Leon, and the absence of a characteristic restriction in them (inherited from R197 with its own caveat).
- Passes 9, 13 and 14 were read for their statements; pass 13 Sections 1 to 3 were read in full and agree with the inputs used here; pass 14 was not read beyond the ledger.
- Whether a minimizing optimal row on the larger side at squares has norm exactly `r - 2` (the ledger records uniqueness of the positive optimum over prime squares; I used only that the subfield row is a cone row, which is elementary).
- The ledger was searched by keyword only. A statement of the free-horizon corollary in orbit language in a file I did not open cannot be excluded.
- No interval arithmetic; all numbers are binary64.

## 8. Replay

    .venv/bin/python -B research/paley-335-conjecture-26-check.py | cmp - research/paley-335-conjecture-26-check.jsonl

SHA-256 of the script `2d7be58986b86f7954b7016e625553b7d1870f1a2b3ce96d0b63f10a0bf02d7b`, of the saved output `a35b37a762e041989c2101228f2ae0eef79d6a8f2deb7f75b18b477a25ae1270`. Exit status 0 on the authoring machine (numpy 2.3.5, Python 3.12.11; about one minute). The output is binary64 rounded to ten significant digits; a different FFT build could change last digits.

## Verdict

Q1 is answered **yes at the level of an agent proof**: "bounded spread plus the fixed-depth root statement implies Conjecture 26" is a theorem given the R197-reviewed parity package, with the sharper hypothesis "bounded least norm of an optimal (or near-optimal) row on the larger-theta side" and the explicit bound `limsup |kappa - 1| <= C/N` at every fixed `N`. (FD) transfers to the cold orbit at zero floor without a gap. The reduction is not new to the record: it is the pass 9 criterion with the pass 13 theorem, row C5 of R332. The proof plan is unchanged in content: one open hypothesis, the larger-side spread, with no tool named for it; the first-tail program and the root statement at depth `4T` are not needed if that hypothesis holds.
