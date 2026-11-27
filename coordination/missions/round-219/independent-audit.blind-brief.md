You are the independent mathematical auditor for Paley R219. This is the blind overlap stage. Use only these embedded frozen materials and zero tool calls: do not run commands, read files or search. No dispatch plan, timing or overlap assessment is supplied, on purpose. Write a concise blind report (at most about 600 words) covering: (1) estimates the two research reports genuinely share at the same hypotheses, window and scale, naming any cand: ID the reports give; (2) distinct mechanisms and open terms of each report; (3) the specific statements, signs, normalizations and quantifiers to check first after unlock, including every place where one report's statement can be tested against the other's output. Separate possible earlier reuse (older rounds, the round-218 audit and drafts) from contemporaneous overlap between the two reports. Mark unsupplied chronology and unassessed comparisons as unknown. Give no mathematical verdict in this stage. The next message will unlock the remaining sources. Return text only.

## Frozen file: AGENTS.md

# Working on Paley

Read [docs/WORKFLOW.md](docs/WORKFLOW.md) before continuing mathematical research. Existing research notes, saved inputs, certificates and local drafts keep their paths and bytes unless the assigned research task specifically changes them. Preserve unrelated working-tree and staged changes.

## Round changes and next missions

After accepting a round, prepare its separate coordinator record using `python3 scripts/round_review.py init`. Fill the before/after assessment, precise remaining obligations and proposed next calls in `coordination/round-N.json`. Identify the author accurately; an agent assessment is not human acceptance or mathematical certification. Recording an unchanged proof plan is valid.

Before exporting a new research assignment, run `python3 scripts/round_review.py check --current`, then `python3 scripts/round_review.py mission --call CALL_ID`. Use the exported proposal and the existing role/file-ownership instructions for the call. The export does not start a session and is not evidence that a past call occurred. This is a workflow check, not a request for additional user permission.

Record a shared estimate once under its `cand:` ID in the coordinator plan’s `shared_candidates`. Use that ID in mission exports and in a synthesis checkpoint when reassessing the plan. For an automatic research batch, use the [shared-obligation dispatch hook](coordination/shared-obligations/README.md#hook-for-automatic-dispatch) with the selected call IDs before the first request. Bind its output in the existing inflight manifest and use the closeout hook after the dependency review. Record unknown timing or an unassessed comparison as unknown when classifying an overlap without a recorded ID.

A changed source or newer acceptance requires a current assessment. Do not edit a proof, acceptance record or stored hash merely to clear a coordination check. Follow the existing review process for mathematical changes. A new coordinator record must preserve the exact hypotheses and distinguish finite evidence, conditional criteria and proof of the original target.

The root HANDOFF.md and BRAIN_PROMPT.md are historical round-36 snapshots. Recover current state from the latest acceptance and coordinator record. Retain coordinator versions used for missions in Git or as explicitly named corrections; the tool checks source bytes and structure, not append-only history or scientific judgment.

## Maintenance checks

For changes to these tools, run `python3 -B -m unittest discover -s tests -p 'test_*.py'`. Keep maintenance changes separate from research drafts. Updating navigation or coordination does not renew a mathematical review.

## Frozen file: docs/WORKFLOW.md

# Continuing the research

The target is the ordinary Lovász theta limit stated in the [repository overview](../README.md). A conditional criterion, a finite computation or a refutation of one construction leaves that target open unless a proof or refutation of the full statement is supplied.

## Recover the current state

From the repository root, run:

```sh
python3 scripts/research_index.py
python3 scripts/round_review.py status
```

Read the latest acceptance record it names, its `proof_scope`, `failed_paths_and_open_bounds` and `main_ranked_closeout`, then the relevant route notes and latest ledger entries. The [generated index](../research/README.md) links the available acceptance records. The root handoff and coordinator prompt describe round 36 and are useful historical context.

Check `git status --short` to see which material is still local. A later filename or an agent's completion message alone gives a draft no acceptance status. The acceptance records describe the project's review and computation process; this navigation layer does not independently certify it.

Read the latest [coordinator assessment](ROUND_REVIEW.md) alongside the acceptance record. If it is missing, draft or stale, prepare it before exporting another research mission. `status` checks source references and required assessment fields; it does not judge the mathematics.

## Work on a route

- Give parallel investigations separate file prefixes and specific mathematical questions. Preserve unrelated work in progress.
- State what would change the proof plan: a removed hypothesis, a smaller remaining estimate, an obstruction to a construction, or a test distinguishing two possibilities. Record an unchanged plan honestly.
- Retain hypotheses, normalizations and quantifiers when carrying a result forward. Fixed-depth results need a new argument at growing depth. Square-order controls test field-general shortcuts and are not counterexamples to the prime-order target.
- Separate ordinary mathematical arguments, exact or outward interval computations, and floating-point diagnostics. State whether a certificate concerns saved rounded input or an exact mathematical orbit.

Keep existing proof notes, scripts and saved evidence at their current paths. Their imports, replay instructions and acceptance records may refer to those locations. Historical hashes describe the examined bytes; a documentation reorganization does not renew an earlier review.

## Close a round and prepare the next session

Record the result, scope, review, saved inputs, replay commands and remaining estimates in the route notes and acceptance record. The coordinator consolidates overlapping proposals and records ranked next tests in the ledger and acceptance record. For each proposed mission, say what its possible outcomes would decide.

Then record the change from the previous acceptance in `coordination/round-N.json`:

```sh
python3 scripts/round_review.py init
# Fill the new coordinator record and set record_status to ready.
python3 scripts/round_review.py check --current
python3 scripts/round_review.py show
```

The coordinator writes the before/after assessment and remaining obligation. The tool supplies source references and a draft only; it never infers that a new theorem was proved or a proof obligation disappeared. An unchanged plan is a valid assessment.

Before a new agent call, export the selected proposed mission:

```sh
python3 scripts/round_review.py mission --call CALL_ID > /tmp/paley-next-mission.md
```

Use the exported text as the research assignment, adding the existing role and file-ownership instructions. Export checks that the record covers the latest acceptance, its cited sources still match, and the proposal explains why this call matters and what supported, refuted or inconclusive outcomes would decide. It does not launch an agent. Actual launch identifiers remain in the existing dispatch records. See the [field guide](ROUND_REVIEW.md) for the record format and limitations.

For each new research batch, save the [shared-obligation comparison](../coordination/shared-obligations/README.md) before launching it. Automated launchers can capture the selected calls and bind the snapshot in their inflight manifest. At closeout, classify confirmed overlaps and note which ones would have changed the dispatch. An unavailable pre-dispatch comparison goes down as unknown.

After creating or updating an acceptance record, refresh the navigation page:

```sh
python3 scripts/research_index.py --verify-latest
python3 scripts/research_index.py --write
python3 scripts/research_index.py --check
```

The verification option checks the latest record's explicit file-hash maps and previous-record hash. It does not establish review independence, replay output, mathematical correctness or a complete dependency closure. Use the record's own scope and the [replay guide](REPLAY.md) for those checks.

A handoff should name the exact acceptance record and relevant files, list the remaining proof obligations and explain the next proposed test. Keep historical handoffs as snapshots; link the new checkpoint rather than rewriting the old history. Navigation updates and research acceptance are separate changes and can be reviewed separately.

## Maintain the published Python catalogue

The [Python catalogue](PYTHON.md) is generated from a chosen published Git revision. It covers both shared tools and round-specific scripts, while retaining their original paths. Local drafts are excluded until they are part of the chosen revision.

```sh
git fetch origin
python3 scripts/paley.py index --ref origin/main --write
python3 scripts/paley.py index --check
python3 -B -m unittest discover -s tests -p 'test_python_tools.py'
```

The check compares the generated catalogue and guide with the recorded source revision. Refreshing it changes navigation metadata only. A tool launched through the common runner executes the current checkout version, so its source snapshot and relevant evidence still need to be checked for a mathematical replay.

## Frozen file: research/native-claude-zero-floor-negative-part-219.md

# Round 219 proof lane: zero-floor negative part

Author: native Claude research worker (an agent, Claude Fable 5.2, fresh context), 2026-11-27. Call `zero-floor-negative-part-proof`, obligation `cand:zero-floor-negative-part`.

**Status.** An agent report. It is not human acceptance and not mathematical certification. "Proof" below means an argument I wrote out and checked line by line; nobody else has reviewed it. Every claim is labelled as a proof, a floating-point diagnostic or a heuristic; there is no exact or interval computation in this report. The target `cand:zero-floor-negative-part` is **not** proved and not refuted here. The theta limit remains open. I did not read `research/gpt-zero-floor-mass-trajectory-219.md` or any `research/paley-219-mass-trajectory-*` file.

**Result in brief.**

1. Proposition D2 of the round-218 audit holds as written. I rederived every step; the constant can be taken as `c = 4` for all primes `p ≥ 13`.
2. The target (Z) is left open. Two new exact statements bracket it (both proved, Sections 4 and 5):
   - **Necessary.** (Z) implies `limsup κ_p·ρ_b ≤ 1`, where `κ_p = ϑ_-/√n` is the normalized Fourier-LP value on the minus support and `ρ_b` is the time average over `[0, 4T)` of the zero-floor root activation `A_{+,t}(0)`. The inequality behind it is sharp on both comparison families: it reproduces their critical constant `8√2(√2−1)² = 1.941` in `n^(7/6)`.
   - **Sufficient.** (Z) holds along every sequence of primes on which the theta-optimal pair has `ℓ²` size `D_p² = o(n^(1/6))`, where `D_p` is the distance from 0 to the fixed-point set of the zero-floor map. In fact `‖z_t‖₂ ≤ 2D_p` for all `t`, and one identity bounds all the round's budgets by `D_p²`.
3. The least open estimate is therefore static: `D_p² = o(n^(1/6))`. The elementary bound is `D_p² ≤ 2√p`. In double precision the orbit limit has squared norm between 5.05 and 5.72 at the twelve primes computed (541 to 1000033), and at the eight of them below 10100 it equals the linear-programming optimum. At square orders the same quantity is about `√(2n)`.

## 1. Setting and notation

`p ≡ 1 mod 4` is prime, `Q` the nonzero squares, `n = |Q| = (p−1)/2`. Frequencies are the characters of `Q`, identified with `ℤ_n`; the root `0` is the trivial character. `s(a) = χ(1−a)` on `Q`, so `s(1) = 0` and `s = ±1` elsewhere, with `#{s=+1} = n/2 − 1` and `#{s=−1} = n/2`. `K = F diag(s) F⁻¹`, `K_{ij} = λ_{i−j}/n` with `λ = Fs`, `λ_0 = −1`, `|λ_k| ≤ √p`. `J` is the projection on constants. `K = Kᵀ`, `K𝟙 = 0`, `K² = I − J`. `P_σ = (I − J + σK)/2` for `σ = ±1`; `P_+ + P_- + J = I`. In positions `P_σ` is multiplication by `𝟙_{s=σ}` and `J` is multiplication by `𝟙_{a=1}`.

Window: `T = ⌈n^(1/3)⌉`, `τ = 1/T`, `a = ⌊√T⌋`, `b = 4T`, `d = b − a`.

Zero-floor orbit: `z_0 = 0`, `φ_t(0) = √(z_t(0)² + 4)`, `φ_t(i) = |z_t(i)|` for `i ≠ 0`, `z_{t+1} = (z_t + Kφ_t)/2`. `y_t = √n z_t`, `g_t = ‖φ_t‖₁/(2√n)`, `δ_t = z_{t+1} − z_t`, `A_{σ,t} = (φ_t + σz_t)/2 ≥ 0`. So `A_{σ,t}(i) = (σz_t(i))_+` off the root, `A_{+,t}(0)A_{-,t}(0) = 1`, and `A_{σ,t}(0) = e^{σγ_t}` with `γ_t = arsinh(z_t(0)/2)`. All `z_t` have mean zero. Norms are counting norms.

The target is

    (Z)   for every fixed η > 0:   S_p(η) := Σ_{i≠0} ( (−y_b(i))_+ − ηd )_+²  =  o(n^(7/6)).

## 2. Recheck of proposition D2

**Statement (audit, Section D2).** With the positive-floor orbit (`w_0 = 1`, `w_i = τ/n`), `E`, `U` as in the negative-spectrum draft, `x_i = (−y_b⁰(i))_+` and `C_i = |y_a⁰(i)| + Σ_{a<t<b} A*^τ_{+,t}(i)`: off the root `E_i − U_i = (x_i − C_i)/d + ρ_i`, `C_i ≥ 0`, `‖ρ‖₂ ≤ c·n^(1/6)·log(2+T)`; `E_0 − U_0 < 0` for large `p`; hence the tail follows from (Z); and each of (a), (b), (c) implies (Z).

**Finding: it holds as written.** I rederived each ingredient from the definitions, without using the audit's derivations.

1. `R_+ = U − E`. From `z + Kφ = (I+K)A_+ − (I−K)A_-` and `Jz_t = 0`: `z_{t+1} = P_+A_{+,t} − P_-A_{-,t}` (this is (3.1) below, valid at any floor). So `P_-(z_{t+1} − z_t) = −P_-A_{+,t}`, `(J+P_+)Ā_+ = Ā_+ + P_-Δz/d`, and shifting the average by one step gives `R_+ = U − (√n/2d)(KΔz + φ_b − φ_a)`. ✓
2. Terminal formula. `Ky_t = r_t + ψ_t − 2g_t𝟙` with `r_t := Ky_t − (I−J)ψ_t`. Substituting, `E − U = [A*_{-,b} − ψ_a − Σ_{a<t<b}A*_{+,t}]/d − (g_b−g_a)/d·𝟙 + (r_b−r_a)/(2d)`. ✓ (exact)
3. `r_t = −2√n·Kδ_t` because `Kψ_t = 2y_{t+1} − y_t` and `K² = I − J`. The map `z ↦ (z + KΦ(z))/2` is firmly nonexpansive, so `‖δ_t‖` is nonincreasing and `‖δ_t‖ ≤ ‖δ_0‖ = ‖Kφ_0‖/2 ≤ √W`. Hence `‖r_t‖₂ ≤ 2√(nW)`. ✓
4. Activation errors off the root: `0 ≤ A*^τ_{-,b} − (−y_b^τ)_+ ≤ √τ` and `0 ≤ ψ_a^τ − |y_a^τ| ≤ 2√τ` (elementary, from `ψ = √(y² + 4τ)`). ✓
5. Cross-floor bound. With `D_t = z_t^τ − z_t⁰`, `V_t = φ_t^τ − φ_t⁰`: `D_{t+1} = (D_t + KV_t)/2`, so `‖D_{t+1}‖² + ‖D_{t+1} − D_t‖² = (‖D_t‖² + ‖V_t‖² − ‖JV_t‖²)/2`, and `‖V_t‖² − ‖D_t‖² = 4τ(1−1/n) − 2Q_t` with `Q_t ≥ 0`. Hence `‖D_t‖² ≤ 2tτ(1−1/n)`: `‖y_b^τ − y_b⁰‖₂ ≤ √(8n)`, `‖y_a^τ − y_a⁰‖₂ ≤ √(2na/T)`. ✓
6. Mass bound (R8 (12)). I rechecked the two-time identity (5), the lag budget (8) and the dyadic telescope (11) of `research/astra-iterate-8.md`; `g_t ≤ √W(√2 + ⌈log₂t⌉/2)` holds for `t ≥ 1` at every weight vector. ✓
7. Assembling: off the root

       ρ = [A*^τ_{-,b} − x]/d − [ψ_a^τ − |y_a⁰|]/d − (g_b − g_a)/d·𝟙 + (r_b − r_a)/(2d),

   so `‖ρ‖₂ ≤ [3√(nτ) + √(8n) + √(2na/T) + √n|g_b−g_a| + 2√(nW)]/d`, as the audit states. With `d ≥ 3T ≥ 3n^(1/3)`, `W ≤ 2`, `T ≥ 2` this is at most `(n^(1/6)/3)(14.2 + 1.02·ln T) ≤ 3.8·n^(1/6)·log(2+T)` for every prime `p ≥ 13`. ✓
8. `C_i ≥ 0` is immediate. Root: `m = R_+(0)/√n ≥ c_p/(g + C_pε_p) − ε_p` (I rechecked `⟨L_+,R_-⟩ = ng`, `L_+ ≥ 0`, `L_+(0) = 1 + (n−2)/(√p+1)`, `‖L_+‖₂² ≈ 2n`, `ε_p ≤ √(2W/d)`), so `E_0 − U_0 = −R_+(0) < 0` for large `p`. ✓
9. Consequence: `(u + v − η)_+ ≤ (u − η)_+ + |v|` and `C ≥ 0` give `(Σ_i(E_i−U_i−η)_+²)^(1/2) ≤ (Σ_{i≠0}(x_i/d−η)_+²)^(1/2) + ‖ρ‖₂`, and `‖ρ‖₂ = o(n^(1/4))`. (a), (b), (c) each imply (Z): (a) and (c) because `S_p(η) ≤ ‖(−y_b)_+‖² ≤ n‖z_b‖²`; (b) because the hinge then vanishes for large `p`. ✓

No error found. Two remarks that change nothing: the remainder is far below its bound in the sample (`‖ρ‖₂` between 0.24 and 0.48, see below), and form (c) is a consequence of, not equivalent to, a bound on `Σ_{t<4T}(1−g_t²)` (the task wording says "i.e."; the audit's formula with `−Σ‖δ_t‖²` is the exact one).

**Floating-point check** (`d2` subcommand, own implementation, eleven primes). Columns: residual of `R_+ = U − E`; residual of the decomposition in step 7; `‖ρ‖₂`; the bound of step 7 with the proved mass bound; the largest ratios measured-over-proved for the mass bound, the cross-floor bound and `‖r_t‖`; the mark `m`; the smallest slack of the displayed tail inequality over `η ∈ {0.005, 0.02, 0.1}`.

| p | T | res `R_+=U−E` | res ρ | `‖ρ‖₂` | proved bound | R8 ratio | cross ratio | r ratio | m | min slack |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 2 | 2.2e-16 | 1.4e-16 | 0.243 | 4.13 | 0.633 | 0.083 | 0.252 | 0.881 | 0.575 |
| 101 | 4 | 8.9e-16 | 6.1e-16 | 0.328 | 5.74 | 0.508 | 0.028 | 0.217 | 0.904 | 0.674 |
| 1009 | 8 | 3.6e-15 | 8.5e-16 | 0.428 | 8.13 | 0.421 | 0.029 | 0.280 | 0.982 | 0.602 |
| 1013 | 8 | 3.6e-15 | 9.9e-16 | 0.441 | 8.15 | 0.420 | 0.033 | 0.286 | 0.981 | 0.780 |
| 10009 | 18 | 1.4e-14 | 1.5e-15 | 0.402 | 11.76 | 0.379 | 0.026 | 0.177 | 0.992 | 0.402 |
| 10037 | 18 | 1.4e-14 | 1.8e-15 | 0.402 | 11.78 | 0.379 | 0.024 | 0.176 | 0.998 | 0.415 |
| 100049 | 37 | 2.8e-14 | 2.1e-15 | 0.447 | 17.96 | 0.367 | 0.019 | 0.141 | 1.002 | 0.447 |
| 100069 | 37 | 2.8e-14 | 1.9e-15 | 0.442 | 17.97 | 0.367 | 0.019 | 0.141 | 0.997 | 0.442 |
| 1000033 | 80 | 3.4e-13 | 2.2e-15 | 0.474 | 26.23 | 0.362 | 0.014 | 0.120 | 1.001 | 0.474 |
| 1000037 | 80 | 1.1e-13 | 2.4e-15 | 0.472 | 26.23 | 0.362 | 0.014 | 0.120 | 1.001 | 0.472 |
| 3162317 | 117 | 8.9e-14 | 2.6e-15 | 0.476 | 31.48 | 0.362 | 0.012 | 0.103 | 0.999 | 0.476 |

`C_i > 1.5` off the root and `E_0 − U_0 < 0` in every row. `‖ρ‖₂/n^(1/4)` runs from 0.090 (`p = 1009`) to 0.0134 (`p = 3162317`), the range the audit reports.

## 3. Three structural facts

(3.1), Lemma 3.2 and the forward half of Lemma 3.3 hold for every real symmetric `K` with `K𝟙 = 0` and `K² = I − J`, at zero floor. Nothing in them is specific to primes. The existence of fixed points uses strong duality for the Paley Fourier LPs.

**(3.1) Projection form.** `z_{t+1} = P_+A_{+,t} − P_-A_{-,t}`.

*Proof.* `z + Kφ = (A_+ − A_-) + K(A_+ + A_-) = (I+K)A_+ − (I−K)A_-`, `(I ± K)/2 = P_± + J/2`, and `J(A_+ − A_-) = Jz_t = 0`. ∎

**Cones.** For `σ = ±1` let `𝒞_σ = {v ≥ 0 : P_{−σ}v = 0}`. In positions these are the nonnegative spectra of functions supported on `{1} ∪ {s = σ}`. Write `ϑ_σ = max{v(0)/mean(v) : v ∈ 𝒞_σ}`, the value of the Fourier LP on that support (in the repository's convention `ϑ_+ = ϑ(H̄)`, see `research/smoothing.md`), and

    κ_p := ϑ_-/√n = max{ v(0) : v ∈ 𝒞_-, Σ_i v(i) = √n }.

Two elementary facts. For `u ∈ 𝒞_+`, `v ∈ 𝒞_-`: `⟨u,v⟩ = n·mean(u)·mean(v)` (Parseval; the position supports meet only at `a = 1`), hence `ϑ_+ϑ_- ≤ n`. For `v ∈ 𝒞_-` with `Σv = √n`: `v = Jv − Kv`, so by the entry bound `v(k) ≤ (1+√p)/√n` and `Σ_{i≠0}v(i)² ≤ 1 + √p`.

**Lemma 3.2 (drift on cone directions; proof).** For every vector `v` with `P_+v = 0` (no sign condition) and every `t`,

    ⟨z_{t+1} − z_t, v⟩ = √n·mean(v)·g_t − ⟨A_{+,t}, v⟩.

For every `u` with `P_-u = 0`: `⟨z_{t+1} − z_t, u⟩ = ⟨A_{-,t}, u⟩ − √n·mean(u)·g_t`.

*Proof.* By (3.1), `⟨z_{t+1},v⟩ = −⟨A_{-,t},P_-v⟩ = −⟨A_{-,t},v − Jv⟩ = −⟨A_{-,t},v⟩ + mean(v)·ΣA_{-,t}`, and `Σ_iA_{-,t}(i) = ‖φ_t‖₁/2 = √n g_t`. Subtract `⟨z_t,v⟩ = ⟨A_{+,t},v⟩ − ⟨A_{-,t},v⟩`. The second statement is symmetric. ∎

So a direction `v ∈ 𝒞_-` is pushed down only by positive occupation of its own support, the root included, and is pushed up at the rate `g_t` otherwise.

**Lemma 3.3 (fixed points; proof given strong duality).** `z*` is a fixed point of the zero-floor map `F(z) = (z + KΦ(z))/2` if and only if `Jz* = 0`, `u* = A_+(z*) ∈ 𝒞_+` and `v* = A_-(z*) ∈ 𝒞_-`. Then `u*v* = e_0`, both means are `1/√n`, `g* = 1`, the pair is theta-optimal, and `z*(0) = 1/κ_p − κ_p`, `γ* = −log κ_p`. Conversely every optimal pair, scaled to mean `1/√n`, gives a fixed point. With `F_±` the position functions normalized by `F_±(1) = 1`,

    ‖z*‖₂² = ‖u*‖² + ‖v*‖² − 2 = Σ_{a≠1} ( F_+(a)² + F_-(a)² ).

*Proof.* `F(z) = z` forces `Jz = 0` and, by (3.1) and `z = A_+ − A_-`, `(J+P_-)A_+ = (J+P_+)A_-`; applying `P_-` and `P_+` gives `P_-A_+ = 0 = P_+A_-`; conversely these three conditions give `F(z) = (A_+ − JA_+) − (A_- − JA_-) = z − Jz = z`. Then `⟨u*,v*⟩ = 1 = n·mean²` gives the mean, and `u*(0)v*(0) = 1` gives `ϑ_+ϑ_- ≥ n`, so the pair is optimal. Conversely, for an optimal pair with `ϑ_+ϑ_- = n` (the Lovász product identity for the two complementary Cayley graphs on `Q`; the repository's "complementary product identity"), `⟨u,v⟩ = 1 = u(0)v(0)` forces `u(i)v(i) = 0` off the root, so `Φ(u−v) = u+v` and `F(u−v) = (u − v + (u − Ju) − (v − Jv))/2 = u − v`. ∎

Let `Fix` be the fixed-point set (closed, convex, nonempty) and

    D_p := min{ ‖z*‖₂ : z* ∈ Fix }.

Cauchy–Schwarz on the two supports gives `D_p² ≥ 2[(ϑ_+−1)² + (ϑ_-−1)²]/n ≥ 4 − O(n^(−1/2))`. The entry bound gives `D_p² ≤ 2√p`.

## 4. A necessary condition, sharp on both comparison families

**Theorem 4.1 (proof).** Let `K` be as in Section 3, `N ≥ 1`, `h ≥ 0`, and `v ∈ 𝒞_-` with `Σ_iv(i) = √n`, `v ≠ v(0)e_0`. Then

    ( Σ_{i≠0} ( (−y_N(i))_+ − h )_+² )^(1/2)
        ≥  (√n / ‖v‖_{2,i≠0}) · [ Σ_{t<N} ( v(0)·A_{+,t}(0) − g_t ) − h − v(0)·(−z_N(0))_+ ].

*Proof.* Sum Lemma 3.2 over `t < N` and drop the bulk occupation `Σ_{i≠0}A_{+,t}(i)v(i) ≥ 0`: `−⟨z_N,v⟩ ≥ Σ_{t<N}(v(0)A_{+,t}(0) − g_t)`. On the other side `−⟨z_N,v⟩ ≤ v(0)(−z_N(0))_+ + Σ_{i≠0}v(i)(z_N(i))_-`, and `(z_N)_- ≤ ((z_N)_- − h/√n)_+ + h/√n` with `Σ_{i≠0}v(i) ≤ √n`. Cauchy–Schwarz and multiplication by `√n` finish. ∎

**Corollary 4.2 (proof; primes, the round's window).** Put `ρ_b := (1/b)Σ_{t<b}A_{+,t}(0)`. Since `Σ_{t<b}g_t² ≤ b`, `|z_b(0)| ≤ √(2b)`, `d ≤ b` and `‖v‖²_{2,i≠0} ≤ 1+√p`, taking the optimal `v` gives for every `η ≥ 0`

    S_p(η)  ≥  ( n b² / (1+√p) ) · ( κ_p ρ_b − 1 − η − κ_p√(2/b) )_+² ,     n b²/(1+√p) = 8√2·n^(7/6)·(1+o(1)).

Hence **(Z) implies `limsup_p κ_p ρ_b ≤ 1`**. Equivalently `ϑ_+ ≥ (ρ_b − o(1))√n`.

What is known unconditionally is `κ_p ≤ √2 + o(1)` and `ρ_b ≥ 1/√2 − o(1)` (the same argument as the audit's mark bound), so the corollary is consistent with everything proved and gives no contradiction. It says what a proof of (Z) must contain: a bound on the product of the theta value on the minus support and the averaged root activation. In the sample `ρ_b` lies between 0.98 and 1.008.

**Sharpness on the comparison families.**

- *Reverse side of square orders* `q = r²` (multiplier `−K`). `A` = characters trivial on `𝔽_r^×`, `|A| = (r+1)/2`; `v = (√n/|A|)𝟙_A ∈ 𝒞_-`, `v(0) = 2√n/(r+1) → √2`, `‖v‖²_{2,i≠0} = n(|A|−1)/|A|² ≈ √(2n)`.
- *Walsh five-cell reflection.* `v = (√n/m)𝟙_{A_0} ∈ 𝒞_-` (because `KV = −V`, `K𝟙 = 0`), `v(r_0) = √2`, `‖v‖²_{2,i≠r_0} = 2(m−1) ≈ √(2n)`.

In both, Theorem 4.1 gives `S(η) ≥ 8√2·n^(7/6)·(√2·ρ_b − ḡ − η − o(1))_+²`. For the Walsh family the signed-sector draft proves `z_t(r_0) = O(√(T/m))` for `t ≤ b`, so `ρ_b → 1`, and with `ḡ ≤ 1` this is a **proof** that `liminf S(η)/n^(7/6) ≥ 8√2(√2−1−η)²` there (`1.941` at `η = 0`); it agrees with the draft's tail bound `(√2−1−η)²/√2` after division by `d²√n`. For the square orders `ρ_b → 1` is a measurement here, not a proof. Floating-point comparison (`cone` subcommand), lower bound of Theorem 4.1 against the actual `S(η)`, both divided by `n^(7/6)`:

| instance | n | `v(0)` | `ρ_b` | `ḡ` | lower, η=0 | actual, η=0 | lower, η=0.005 | actual, η=0.005 | lower, η=0.1 | actual, η=0.1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| square 31², reverse | 480 | 1.3693 | 0.9548 | 0.8971 | 2.107 | 2.373 | 2.058 | 2.281 | 1.240 | 1.293 |
| square 97², reverse | 4704 | 1.3997 | 0.9733 | 0.9363 | 2.156 | 2.451 | 2.109 | 2.317 | 1.305 | 1.324 |
| square 313², reverse | 48984 | 1.4097 | 0.9807 | 0.9636 | 2.042 | 2.322 | 1.995 | 2.135 | 1.212 | 1.218 |
| square 997², reverse | 497004 | 1.4128 | 0.9862 | 0.9787 | 1.988 | 2.214 | 1.942 | 1.987 | 1.163 | 1.164 |
| Walsh m=8 | 128 | 1.4142 | 0.9180 | 0.8705 | 3.088 | 3.112 | 3.020 | 3.039 | 1.863 | 1.999 |
| Walsh m=16 | 512 | 1.4142 | 0.9482 | 0.9034 | 2.222 | 2.363 | 2.174 | 2.275 | 1.357 | 1.405 |
| Walsh m=32 | 2048 | 1.4142 | 0.9613 | 0.9309 | 2.207 | 2.388 | 2.158 | 2.271 | 1.336 | 1.360 |
| prime 1009, LP-optimal `v` | 504 | 1.0091 | 0.9898 | 0.9275 | 0.715 | 0.869 | 0.624 | 0.772 | 0 | 0.019 |
| prime 10009, LP-optimal `v` | 5004 | 1.0072 | 0.9932 | 0.9650 | 0.562 | 0.661 | 0.420 | 0.513 | 0 | 0 |
| prime 10037, LP-optimal `v` | 5018 | 1.0003 | 0.9996 | 0.9641 | 0.561 | 0.693 | 0.423 | 0.544 | 0 | 0.00004 |

The bound captures 88% to 99.9% of the actual quantity on the failing families (at `m = 4` the two agree to all digits printed at `η = 0`). At primes both sides at small `η` are the bulk value `‖(−y_b)_+‖² ≈ 2.8n`, which is `o(n^(7/6))`; the positive bracket there comes from the initial mass deficit `Σ_{t<b}(1−g_t) ≈ 2.3`, not from `κ_p > 1`. The identity of Lemma 3.2 was checked on 37 (instance, vector) pairs, including subgroup vectors `(m/√n)𝟙_{mℤ_n}` at primes where a multiplicative subgroup of order `m` lies in `{s=−1} ∪ {1}` (`m = 9` at 541 and 757, `m = 15` at 4861, `m = 21` at 51913); the largest residual is `4.3·10⁻¹³`.

## 5. A sufficient static condition, and what it controls

**Two-point identity (proof; R8 (5) for arbitrary points).** For `x, y ∈ ℝⁿ` let `m(x) = ‖Φ(x)‖₁/(2√n)` and `Q(x,y) = Σ_i(Φ_i(x)Φ_i(y) − x_iy_i − 4w_i) ≥ 0`. Then

    ‖Fx − Fy‖² + ‖(x − Fx) − (y − Fy)‖² + Q(x,y) + 2(m(x) − m(y))² = ‖x − y‖².

*Proof.* The two vectors are `(v ± Ka)/2` with `v = x − y`, `a = Φ(x) − Φ(y)`; their squared norms add to `(‖v‖² + ‖a‖² − ⟨j,a⟩²)/2`, `‖v‖² − ‖a‖² = 2Q(x,y)`, `⟨j,a⟩ = 2(m(x) − m(y))`. ∎

**Theorem 5.1 (proof).** Let `z* ∈ Fix`, `u* = (z*)_+`, `v* = (z*)_-` off the root. Then for every `N`

    Σ_{t<N} [ ‖δ_t‖² + Q(z_t, z*) + 2(g_t − 1)² ]  =  ‖z*‖² − ‖z_N − z*‖²  ≤  ‖z*‖²,

with `Q(z_t,z*) = 4(cosh(γ_t − γ*) − 1) + 2Σ_{i≠0}[ v*(i)(z_t(i))_+ + u*(i)(z_t(i))_- ]`. Consequently, with `D = ‖z*‖`:

1. `‖z_t − z*‖` is nonincreasing and `‖z_t‖₂ ≤ 2D` for all `t`;
2. `Σ_t‖δ_t‖² ≤ D²` and `‖δ_t‖² ≤ D²/(t+1)`;
3. `Σ_t(g_t − 1)² ≤ D²/2`, and `Σ_{t<N}(1 − g_t²) = (‖z_N‖² + Σ_{t<N}‖δ_t‖²)/2 ≤ 5D²/2`;
4. `Σ_t(γ_t + log κ_p)² ≤ D²/2`: the root coordinate converges to the theta value in `ℓ²(t)`;
5. `Σ_tΣ_{i≠0}[v*(i)(z_t(i))_+ + u*(i)(z_t(i))_-] ≤ D²/2`;
6. for every `N` and `h ≥ 0`: `(Σ_{i≠0}((−y_N(i))_+ − h)_+²)^(1/2) ≤ √n(‖z_N − z*‖ + ‖(v* − h/√n)_+‖) ≤ 2√n·D`.

*Proof.* Apply the identity to `x = z_t`, `y = z*` (`Fz* = z*`, `m(z*) = 1`) and sum. At the root `Φ = 2cosh γ`, `z = 2 sinh γ`; off the root `|x||y| − xy` is twice the product when the signs differ. Items 1 to 5 follow, with `‖δ_t‖` nonincreasing and `cosh x − 1 ≥ x²/2`. Item 6: `(z_N)_- ≤ |z_N − z*| + v*` off the root, and `(α + β − c)_+ ≤ α + (β − c)_+`. ∎

**Corollary 5.2 (proof).** `S_p(η) ≤ 4n·D_p²` for every `η ≥ 0` and every prime. So (Z), and its forms (a) and (c), hold along every sequence of primes with

    (S)    D_p² = o(n^(1/6)),   D_p² = min over theta-optimal pairs of Σ_{a≠1}(F_+(a)² + F_-(a)²).

Moreover `sup_t ‖z_t‖ ≥ D_p` always (a bounded orbit of an averaged map converges to a fixed point), so (S) is **equivalent** to the all-time form of (c): `sup_t ‖z_t‖₂² = o(n^(1/6))`. (Z) at the single time `4T` is weaker.

**Two variants (proofs).**

- *Approximate fixed point.* For any `z′`, nonexpansiveness gives `‖z_t‖ ≤ 2‖z′‖ + t·‖F(z′) − z′‖`. If `z′ = u − v` with `u ∈ 𝒞_+`, `v ∈ 𝒞_-` of equal means and `u(0)v(0) = 1`, then `F(z′) − z′ = −K·min(u,v)𝟙_{i≠0}` and `‖F(z′) − z′‖² ≤ Σ_{i≠0}u_iv_i = n/(ϑ_uϑ_v) − 1`, the relative duality gap. So (c) follows from any pair with `‖u−v‖² = o(√T)` and gap `o(n^(−1/2))`.
- *Positive floor.* If the map at floor `τ′` has a fixed point `z*_{τ′}`, then `‖z_t⁰‖ ≤ 2‖z*_{τ′}‖ + √(2tτ′)` by the cross-floor bound of Section 2. So (c) follows from `‖z*_{τ′}‖² = o(√T)` at any `τ′ = o(T^(−1/2))`, in particular at the round's own `τ = 1/T`. This is the fixed-point norm of `research/iteration-parity.md` ("The remaining analytic limit"), asked there to be bounded at fixed `τ`; here growth up to `o(n^(1/6))` at one small floor suffices.

**Proposition 5.3 (Schur square; proof).** If `F` is feasible for one of the two Fourier LPs (`F(1) = 1`, nonnegative spectrum, support in `{1} ∪ {s=σ}`), so is the pointwise square `F²`, because its spectrum is `n⁻¹·F̂∗F̂ ≥ 0`. Hence `1 + Σ_{a≠1}F(a)² ≤ ϑ_σ`, with equality exactly when `F²` is optimal, and `D_p² ≤ ϑ_+ + ϑ_- − 2`. Pairing the cone element `(v∗v)/√n` with an optimal `u*` gives, for every even `v ∈ 𝒞_-` with `Σv = √n`,

    ‖v‖₂² = κ_p·( √n − Σ_{k≠0} u*(k)·(v∗v)(k) ),

and symmetrically `‖u‖₂² = κ_p⁻¹(√n − Σ_{k≠0}v*(k)(u∗u)(k))`. So (S) says: the additive autoconvolution of each optimal spectrum charges the other optimal spectrum with total weight `√n − o(n^(1/6))`. At square orders `F_+ = 𝟙_{𝔽_r^×}` equals its own square, the autoconvolution of its spectrum stays on the subgroup `A`, the sum over `k ≠ 0` vanishes and `‖u*‖² = r − 1`. A floating-point check of both identities at six primes and two square orders has residual below `3·10⁻¹⁴`; `Σ_aF_±(a)²` is 3.5 to 3.9 at the primes, and `Σ_aF_+(a)² = ϑ_+` exactly at the squares (`research/paley-219-zero-floor-proof-schur.csv`).

**Remark on the second estimate (outside this call; a consequence of item 4).** If `D_p² = o(T)`, the time-averaged root log-coordinate over any window of length `≍ T` equals `−log κ_p + o(1)`. At a fixed point the root equation reads exactly

    1/κ_p − κ_p = (1/n) Σ_{j≠0} (λ_j/√n)·|y*(j)| − (κ_p + 1/κ_p)/n,

so `κ_p → 1` is the statement that `|y*|` is asymptotically uncorrelated with the Jacobi field `λ/√n`. Under (S) the first estimate holds and the whole theta content sits in this Jacobi pairing.

## 6. Which input separates primes from the comparison families

The conditional argument of Section 5 uses one input: **(S), an `ℓ²`-spread theta-optimal pair**. It is a statement about the exact Fourier-LP optimizers of the prime Paley localization, not about `K² = I − J`, `K𝟙 = 0`, symmetry or the entry bound.

- *Where the comparison families break.* Each has a sparse cone element through the root with value above one: `𝟙_A` (subfield annihilator) and `𝟙_{A_0}` (planted block), both with `v(0) = √2` and `≈ √(n/2)` nonzero entries. By Theorem 4.1 this forces `‖z_b‖² ≥ S(0)/n ≥ (1.94 − o(1))·n^(1/6)` (proved for Walsh, measured for squares), and then item 1 of Theorem 5.1 gives `‖z*‖² ≥ ‖z_b‖²/4` for every fixed point `z*`. So (S) is false there, and the step that fails is the Fejér bound `‖z_b − z*‖ ≤ ‖z*‖`, which is empty at the scale `n^(1/6)`. Numerically the orbit limit has `‖z_∞‖² ≈ √(2n)` at square orders (table in Section 8).
- *What is known at primes.* For rank-one 0/1 cone elements `v = |𝟙̂_B|²/|B|` (`B ⊂ Q` with all ratios in `{s=σ}`, a Paley clique) the Hanson–Petridis bound `|B| ≤ (1+√(2p−1))/2` gives `v(0)√n/Σv ≤ 1 + O(n^(−1/2))`. I know of no theorem for general cone elements; `κ_p ≤ 1 + o(1)` for all of them is one half of the theta target itself. (S) is a different statement: it does not bound `κ_p`, and `κ_p → 1` does not obviously imply it.
- *Scale.* The entry bound gives `D_p² ≤ 2√p`. (S) needs `o(n^(1/6))`. The static gap is `n^(1/3)`; the dynamic gap at time `4T` is the `√T` of the mission.

I found no way to prove (S), or (Z) directly, from Burgess, Weil or Stepanov-type inputs. Every unconditional identity I derived for `‖(z_b)_-‖²` (for example `‖A_{-,b}‖² − 1 = Σ_{t<b}[⟨A_{+,t},A_{-,b}⟩ − g_tg_b] − ⟨Σ_{t<b}φ_t, P_+δ_b⟩`) reduces to the energy budget and so stays at the critical order, as it must, since the comparison families satisfy the same identities.

## 7. Heuristic: the value 5.649 (not a proof)

The audit notes `‖y_b⁰‖²/n` within 1% of `4√2 = 5.657` and asks whether that is a coincidence. A mean-field ansatz gives a different constant.

At a fixed point `z* = KΦ(z*)`, so in scaled units, off the root,

    y* = (κ + 1/κ)·y_1 + G,   y_1 := λ/√n,   G := K(|y*|𝟙_{i≠0}),

and exactly `⟨y_1, G⟩/n = O(n^(−1/2))`, `mean|y*| = 2 − O(n^(−1/2))`, `‖G‖²/n = ‖y*𝟙_{i≠0}‖²/n − 4 + O(n^(−1/2))`. The field `y_1 = √(p/n)·cos θ_k` has the arcsine law on `[−√2, √2]` (Katz). **Ansatz:** `G` is asymptotically Gaussian and independent of `y_1` over the frequencies, as if `K` acted on the diagonal vector `|y*|` like a Haar reflection. Then the law of `|y*|` is even in `y_1`, the pairing in the Remark of Section 5 vanishes, `κ = 1`, and `σ² = Var G` is fixed by `E|2√2·cos θ + σG| = 2`:

    σ² = 1.648795…,   ‖z*‖² → 4 + σ² = 5.648795…

(one-dimensional quadrature and root finding; double precision). Measured (Section 8): `‖z_end‖²` is 5.6499, 5.6038 and 5.6446 at `p = 100049, 100069, 1000033`; the round-218 range at `4T` is 5.60 to 5.67 from `10⁵` on. At `p = 1000033` the residual field `G` has variance 1.656, skewness −0.004, `corr(G, y_1) = −0.002`, `corr(G², y_1²) = 0.0005` (sampling error `n^(−1/2) = 0.0014`). Its excess kurtosis is −0.032 there and −0.041 at the two primes near `10⁵`, against a sampling error of 0.007 and 0.02. So the Gaussian closure is close but probably not exact, and the data do not separate 5.6488 from `4√2` decisively. The ansatz explains the level; it does not determine the limit.

To make this rigorous one would need asymptotic Gaussianity of `K|y*|` and its independence from `λ` at the exact optimizer, a freeness statement between `K` and the diagonal algebra generated by `y*`. That is not available: the fixed-depth trace results in the repository are field-general and hold at square orders, where the ansatz is false (`G` has excess kurtosis 22 at `q = 31²` and 304 at `q = 313²`).

## 8. Floating-point diagnostics for (S)

`fixed` subcommand. The zero-floor orbit is run for `steps` iterations; `z_end` is the last iterate. For `p ≤ 10100` the two Fourier LPs are solved independently (HiGHS) and compared. Columns: residual `‖F(z_end) − z_end‖`; `‖z_end‖²`; largest `‖z_t‖²` along the orbit; `‖z_b‖²`; `‖z_b − z_end‖²`; `Σ_{t<b}(1−g_t²)`; `κ` from the root of `z_end`; `κ` from the LP; distance from the LP pair to `z_end`.

| instance | n | b | steps | residual | `‖z_end‖²` | max `‖z_t‖²` | `‖z_b‖²` | `‖z_b−z_end‖²` | `Σ_{t<b}(1−g_t²)` | κ (root) | κ (LP) | LP distance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prime 541 | 270 | 28 | 300000 | 4.6e-16 | 5.1400 | 5.2511 | 5.1621 | 0.2364 | 3.419 | 1.000580 | 1.000580 | 2.2e-12 |
| prime 757 | 378 | 32 | 300000 | 5.4e-16 | 5.2129 | 5.3116 | 5.2184 | 0.1031 | 3.467 | 1.016408 | 1.016408 | 1.5e-11 |
| prime 1009 | 504 | 32 | 300000 | 4.4e-16 | 5.0530 | 5.1142 | 5.0189 | 0.0956 | 3.336 | 1.009144 | 1.009144 | 1.6e-12 |
| prime 1013 | 506 | 32 | 300000 | 5.1e-16 | 5.4697 | 5.6061 | 5.5540 | 0.1825 | 3.644 | 1.019174 | 1.019174 | 3.7e-11 |
| prime 4861 | 2430 | 56 | 300000 | 8.7e-07 | 5.5843 | 5.6342 | 5.5928 | 0.0780 | 3.676 | 0.992919 | 0.992920 | 6.8e-04 |
| prime 5021 | 2510 | 56 | 300000 | 1.1e-06 | 5.3884 | 5.4171 | 5.3783 | 0.0899 | 3.561 | 1.002823 | 1.002823 | 6.6e-04 |
| prime 10009 | 5004 | 72 | 300000 | 6.6e-08 | 5.4592 | 5.4839 | 5.4626 | 0.0592 | 3.607 | 1.007157 | 1.007157 | 2.2e-05 |
| prime 10037 | 5018 | 72 | 300000 | 2.3e-07 | 5.7184 | 5.7330 | 5.7216 | 0.0673 | 3.739 | 1.000294 | 1.000294 | 1.2e-04 |
| prime 51913 | 25956 | 120 | 40000 | 3.2e-06 | 5.5597 | 5.5682 | 5.5562 | 0.0228 | 3.656 | 1.005161 | – | – |
| prime 100049 | 50024 | 148 | 40000 | 1.5e-06 | 5.6499 | 5.6505 | 5.6499 | 0.0167 | 3.707 | 0.997539 | – | – |
| prime 100069 | 50034 | 148 | 40000 | 1.5e-06 | 5.6038 | 5.6113 | 5.6015 | 0.0161 | 3.683 | 1.003191 | – | – |
| prime 1000033 | 500016 | 320 | 4000 | 4.7e-05 | 5.6446 | 5.6454 | 5.6446 | 0.0047 | 3.705 | 0.999175 | – | – |
| square 31², forward | 480 | 32 | 300000 | 7.7e-16 | 30.2732 | 30.2732 | 8.6513 | 9.5566 | 5.225 | 0.730297 | – | – |
| square 31², reverse | 480 | 32 | 300000 | 7.7e-16 | 30.2732 | 30.2732 | 8.6513 | 9.5566 | 5.225 | 1.369306 | – | – |
| square 97², forward | 4704 | 68 | 300000 | 6.7e-16 | 96.5376 | 96.5376 | 12.4777 | 47.2356 | 7.168 | 0.714435 | – | – |
| square 97², reverse | 4704 | 68 | 300000 | 6.7e-16 | 96.5376 | 96.5376 | 12.4777 | 47.2356 | 7.168 | 1.399708 | – | – |
| square 313², forward | 48984 | 148 | 40000 | 3.3e-15 | 312.5654 | 312.5654 | 16.6266 | 201.2157 | 9.232 | 0.709370 | – | – |
| square 313², reverse | 48984 | 148 | 40000 | 3.3e-15 | 312.5654 | 312.5654 | 16.6266 | 201.2157 | 9.232 | 1.409703 | – | – |

Second table, same runs. The first five columns are the four terms of the identity of Theorem 5.1 summed over the run, divided by `D² = ‖z_end‖²`, and their sum (the root column uses the lower estimate `2(γ_t−γ*)²`, which is why the sum is slightly below one at square orders). `G = y_end − (κ+1/κ)y_1` off the root.

| instance | `Σ‖δ_t‖²/D²` | `2Σ(g_t−1)²/D²` | occupation`/D²` | root`/D²` | sum | mean abs y | Var G | skew G | exc. kurt. G | corr(G,y₁) | corr(G²,y₁²) | neg. part² at b | pos. part² at b | `max(−y_b)/d` | `√(2n)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prime 541 | 0.3387 | 0.4868 | 0.1740 | 6.1e-04 | 1.0000 | 1.8853 | 1.6180 | -0.057 | -0.491 | -0.0902 | -0.0578 | 2.6755 | 2.4865 | 0.2333 | 23.24 |
| prime 757 | 0.3341 | 0.4982 | 0.1667 | 9.4e-04 | 1.0000 | 1.9021 | 1.6163 | 0.256 | -0.277 | -0.0770 | 0.0127 | 2.5346 | 2.6827 | 0.1710 | 27.50 |
| prime 1009 | 0.3338 | 0.5157 | 0.1501 | 3.8e-04 | 1.0000 | 1.9147 | 1.4037 | -0.168 | -0.246 | -0.0720 | 0.0157 | 2.4516 | 2.5670 | 0.1664 | 31.75 |
| prime 1013 | 0.3263 | 0.4841 | 0.1871 | 2.5e-03 | 1.0000 | 1.9149 | 1.8184 | -0.331 | 0.201 | -0.0632 | 0.1272 | 2.8981 | 2.6525 | 0.2439 | 31.81 |
| prime 4861 | 0.3181 | 0.5038 | 0.1779 | 1.6e-04 | 1.0000 | 1.9602 | 1.7452 | -0.053 | -0.029 | -0.0301 | 0.0482 | 2.8079 | 2.7846 | 0.1376 | 69.71 |
| prime 5021 | 0.3264 | 0.5207 | 0.1527 | 2.0e-04 | 1.0000 | 1.9609 | 1.5471 | 0.075 | -0.215 | -0.0315 | 0.0054 | 2.6272 | 2.7511 | 0.1027 | 70.85 |
| prime 10009 | 0.3227 | 0.5224 | 0.1548 | 6.2e-05 | 1.0000 | 1.9721 | 1.5715 | 0.018 | -0.163 | -0.0222 | -0.0038 | 2.7358 | 2.7266 | 0.0880 | 100.04 |
| prime 10037 | 0.3094 | 0.4984 | 0.1922 | 1.9e-05 | 1.0000 | 1.9722 | 1.8309 | -0.024 | 0.044 | -0.0206 | 0.0703 | 2.8663 | 2.8553 | 0.1060 | 100.18 |
| prime 51913 | 0.3164 | 0.5242 | 0.1594 | 4.5e-05 | 1.0000 | 1.9877 | 1.6091 | -0.008 | 0.015 | -0.0097 | -0.0098 | 2.7936 | 2.7625 | 0.0605 | 227.84 |
| prime 100049 | 0.3126 | 0.5181 | 0.1692 | 2.1e-05 | 1.0000 | 1.9911 | 1.6856 | -0.016 | -0.041 | -0.0069 | 0.0090 | 2.8136 | 2.8362 | 0.0520 | 316.30 |
| prime 100069 | 0.3153 | 0.5224 | 0.1622 | 1.5e-05 | 1.0000 | 1.9911 | 1.6394 | 0.006 | -0.041 | -0.0070 | 0.0042 | 2.8029 | 2.7985 | 0.0544 | 316.34 |
| prime 1000033 | 0.3129 | 0.5228 | 0.1643 | 1.6e-06 | 1.0000 | 1.9972 | 1.6559 | -0.004 | -0.032 | -0.0022 | 0.0005 | 2.8207 | 2.8239 | 0.0255 | 1000.02 |
| square 31², forward | 0.0654 | 0.1236 | 0.5569 | 2.5e-01 | 0.9988 | 1.9081 | 25.8782 | 4.660 | 22.100 | -0.0169 | 0.2639 | 1.9778 | 6.6399 | 0.1283 | 30.98 |
| square 31², reverse | 0.0654 | 0.1236 | 0.5569 | 2.5e-01 | 0.9988 | 1.9081 | 25.8782 | -4.660 | 22.100 | -0.0169 | 0.2639 | 6.6399 | 1.9778 | 0.4975 | 30.98 |
| square 97², forward | 0.0217 | 0.0777 | 0.5998 | 3.0e-01 | 0.9982 | 1.9696 | 91.7395 | 9.340 | 87.797 | -0.0030 | 0.1446 | 2.4319 | 10.0328 | 0.1273 | 96.99 |
| square 97², reverse | 0.0217 | 0.0777 | 0.5998 | 3.0e-01 | 0.9982 | 1.9696 | 91.7395 | -9.340 | 87.797 | -0.0030 | 0.1446 | 10.0328 | 2.4319 | 0.4923 | 96.99 |
| square 313², forward | 0.0067 | 0.0606 | 0.6191 | 3.1e-01 | 0.9981 | 1.9905 | 307.6289 | 17.414 | 303.828 | -0.0005 | 0.0801 | 2.5763 | 14.0439 | 0.0494 | 313.00 |
| square 313², reverse | 0.0067 | 0.0606 | 0.6191 | 3.1e-01 | 0.9981 | 1.9905 | 307.6289 | -17.414 | 303.828 | -0.0005 | 0.0801 | 14.0439 | 2.5763 | 0.4570 | 313.00 |

Readings, all finite and in double precision:

- At the eight primes with an LP the orbit limit is the LP optimum: `κ` agrees to six or more digits; where the orbit has converged to machine precision the two points agree to `4·10⁻¹¹`, elsewhere to within about `10³` times the orbit's residual; `ϑ_+ϑ_-/n − 1` is below `2·10⁻¹³`. So `D_p² ≤ 5.72` there, up to rounding. At the four larger primes `z_end` is an approximate fixed point (residual `10⁻⁶` to `5·10⁻⁵`) of squared norm 5.56 to 5.65. The orbit at `4T` is within `‖z_b − z_end‖² ≤ 0.24` of `z_end` (0.005 at `p = 1000033`), and `‖z_t‖²` never exceeds 5.74.
- The budgets of Theorem 5.1 close at primes: `Σ‖δ_t‖²` is 0.31 to 0.34 of `D²`, `2Σ(g_t−1)²` is 0.48 to 0.52, the bulk occupation part of `ΣQ` is 0.15 to 0.19, the root part is below 0.003; the four add to `D²` to four digits. `Σ_{t<b}(1−g_t²)` is 3.3 to 3.7, inside the bound `5D²/2`.
- Primes carrying a multiplicative subgroup clique (541, 757, 4861, 51913) show nothing unusual.
- At square orders `‖z_end‖²` is 30.27, 96.54, 312.57 against `√(2n)` = 30.98, 96.99, 313.00, the orbit at `4T` is still far from it, and the growth is on the side of the subfield block (negative part on the reverse side, with `max(−y_b)/d` between 0.46 and 0.50).

## 9. Scope, limits and source errors

- **Errors found in the sources.** None that affects an equation. D2 holds as written. The identification "form (c), i.e. a bound on `Σ(1−g_t²)`" in the task wording is one-directional. The value `4√2` suggested in the audit for `‖y_b⁰‖²/n` is probably not the limit; the ansatz of Section 7 gives 5.6488.
- **Proved here (agent-checked only):** the D2 recheck; (3.1); Lemma 3.2; Lemma 3.3 (given `ϑ_+ϑ_- = n`); Theorem 4.1 and Corollary 4.2; the two-point identity; Theorem 5.1, Corollary 5.2 and the two variants; Proposition 5.3; the Walsh lower bound `liminf S(η)/n^(7/6) ≥ 8√2(√2−1−η)²` (using the draft's root estimate).
- **Floating-point diagnostics:** every table. No interval arithmetic was used.
- **Heuristic:** Section 7.
- **Not done.** No proof of (S) or of (Z) for any infinite set of primes. No prime counterexample. `ρ_b → 1` at square orders was measured, not proved. The Hanson–Petridis statement is quoted from memory of the literature and was not rechecked against the paper. The Lovász product identity is used as a known theorem. Orbit limits beyond `p = 1000033` were not computed; at `p ≥ 51913` the long orbit has residual `10⁻⁶` to `5·10⁻⁵`, so `z_end` is an approximate fixed point there and the statements about it are approximate.

## Commands, exit statuses and hashes

From the repository root; each command exited 0.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py d2 --primes 13 101 1009 1013 10009 10037 100049 100069 1000033 1000037 3162317 --out research/paley-219-zero-floor-proof-d2.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py cone --primes 541 757 1009 1013 4861 10009 10037 51913 100049 1000033 --squares 31 97 313 997 --walsh 4 8 16 32 --lp-max 10100 --out research/paley-219-zero-floor-proof-cone.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py fixed --primes 541 757 1009 1013 4861 5021 10009 10037 51913 100049 100069 1000033 --squares 31 97 313 --steps 300000 --lp-max 10100 --out research/paley-219-zero-floor-proof-fixed.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-schur.py --primes 541 757 1009 1013 4861 5021 --squares 31 47 --out research/paley-219-zero-floor-proof-schur.csv
```

Run times on this machine: 4 min (`d2`, dominated by `p = 3162317`), under 5 min (`cone`), about 25 min (`fixed`), under 1 min (`schur`); one process each, below 1 GB. In `fixed` the step count is capped at 40000 for `n > 20000` and at 4000 for `n > 200000` (the program's defaults).

| file | SHA-256 |
|---|---|
| `research/paley-219-zero-floor-proof-checks.py` | `9cf35c693bbaab60237309ca01052d4bce26c29c28c7d4171d221d53cb7ad9b6` |
| `research/paley-219-zero-floor-proof-schur.py` | `a34cc7c330ac02953db5a0861d7888212ef34eb8342301c4f13276cdc48a9486` |
| `research/paley-219-zero-floor-proof-d2.csv` | `f79f194848a74e71f10c4bbbbde88220d9c55fd4a134a9fcc03c88fa161a71d9` |
| `research/paley-219-zero-floor-proof-cone.csv` | `20065a04787ac6366f26e84cfa44e711c3034b539cf1b1d77331233e2f1b8d5e` |
| `research/paley-219-zero-floor-proof-fixed.csv` | `85f6fece4c683fadee7911f4d70add5b2dac67d6f70eaa3fb2d38037efbd6be2` |
| `research/paley-219-zero-floor-proof-schur.csv` | `473fc751551c91deeb83a30667c4dd5735ac8fb6057ccb2fe7ce9f23ac4d2df9` |

The `seconds` column of each CSV varies between runs; the other columns are deterministic on one machine. The first program imports nothing from the repository (own Paley sign, square-order sign, Walsh reflection and LP); the second loads the first. Before these runs I used two throwaway scripts outside the repository to look at long orbits and to search for primes with a subgroup clique; their output is not used above except for the choice of the primes 541, 757, 4861 and 51913.

## Verdict

**Inconclusive.** An agent assessment; not acceptance, not certification.

**Exact statements established** (proofs checked only by me). Scope: every real symmetric `K` with `K𝟙 = 0`, `K² = I − J`, zero floor; the corollaries are for all primes `p ≡ 1 mod 4` with the round's window.

1. *Necessary condition.* `S_p(η) ≥ (n b²/(1+√p))·(κ_pρ_b − 1 − η − κ_p√(2/b))_+²` for every `η ≥ 0`, with `κ_p = ϑ_-/√n` and `ρ_b` the mean of `A_{+,t}(0)` over `t < 4T` (Theorem 4.1, Corollary 4.2). So (Z) implies `limsup κ_pρ_b ≤ 1`. On the Walsh family the same theorem proves `liminf S(η)/n^(7/6) ≥ 8√2(√2−1−η)²`.
2. *Sufficient condition.* `S_p(η) ≤ 4n·D_p²` for every `η ≥ 0`, where `D_p² = min Σ_{a≠1}(F_+(a)² + F_-(a)²)` over theta-optimal pairs; also `‖z_t‖₂ ≤ 2D_p` for all `t`, `Σ_t(g_t−1)² ≤ D_p²/2`, `Σ_{t<N}(1−g_t²) ≤ 5D_p²/2`, `Σ_t(γ_t + log κ_p)² ≤ D_p²/2` (Theorem 5.1, Corollary 5.2). So (Z), in its forms (a) and (c), holds along every sequence of primes with `D_p² = o(n^(1/6))`.
3. `D_p² ≤ ϑ_+ + ϑ_- − 2`, and `‖v‖² = κ_p(√n − Σ_{k≠0}u*(k)(v∗v)(k))` for cone elements (Proposition 5.3).

None of these proves (Z) for an infinite set of primes, and none gives a prime violating it. The target `cand:zero-floor-negative-part` stays open at all primes; so do the tail estimate and the theta limit.

**D2.** Holds as written, with `c = 4` for `p ≥ 13`. No error found in it or in the steps of the drafts and of R8 that it uses.

**Least open estimate.** (S): `D_p² = o(n^(1/6))`, equivalently `sup_t ‖z_t⁰‖₂² = o(n^(1/6))`, equivalently that the autoconvolution of each optimal spectrum charges the other with weight `√n − o(n^(1/6))`. Known: `4 − o(1) ≤ D_p² ≤ 2√p`. So the static gap is a factor `n^(1/3)`; at the single time `4T` the gap is the `√T` of the mission. It serves forms (a) and (c), not (b). It separates primes from both comparison families in the sample: about 5.6 at primes up to `10⁶` (floating point), about `√(2n)` at square orders, and at least `(0.48 − o(1))n^(1/6)` for the Walsh family (proved). The prime-specific input this route needs is an `ℓ²`-spread exact optimizer of the Paley Fourier LP; `K² = I − J`, `K𝟙 = 0`, symmetry and the entry bound do not give it, and the comparison families lose it through a sparse cone element with root value `√2`, at the Fejér step `‖z_b − z*‖ ≤ ‖z*‖`. I have no proof of (S) and no prime-field theorem that reaches it.

**One deciding test.** Prove or refute (S). As a computation: obtain `D_p²` (the least squared norm of an LP-optimal pair; in the sample the limit of the zero-floor orbit is the LP optimum and bounds it from above) and `κ_pρ_b` on primes up to `10⁷` or `10⁸`, including primes chosen for large multiplicative structure inside `{s = ±1}`. If `D_p²` stays near 5.65, the route through (S) has a margin of `n^(1/6)` and the proof target is (S) itself. If `D_p²` grows like `n^(1/6)` or faster on a cofinal family, this route closes there, and Corollary 4.2 says the next quantity to evaluate on that family is `κ_pρ_b`: a value above `1 + ε` refutes (Z) on it.

## Frozen file: research/gpt-zero-floor-mass-trajectory-219.md

# Round 219 · Zero-floor mass trajectory

**The 4T signed mass sum stays below 3.74 on all 20 sampled primes.** The four neighbours near 10⁷ give 3.71084–3.71274, while the largest reverse square and Walsh control give 16.17 and 16.33.

This research note measures the zero-floor orbit through 16T. The quantity under study is the fixed-threshold sum off the root at 4T in `cand:zero-floor-negative-part`. All numerical measurements and extrapolations are finite floating-point evidence.

For a prime p ≡ 1 mod 4, n = (p−1)/2, T = ⌈n^(1/3)⌉, a = ⌊√T⌋, b = 4T and d = b−a. The weights are one at the root and zero elsewhere. With z₀ = 0, φₜ(i) = √(zₜ(i)² + 4wᵢ), zₜ₊₁ = (zₜ + Kφₜ)/2, yₜ = √n zₜ and gₜ = ‖φₜ‖₁/(2√n). The root contributes to total energy and mass. Bulk statistics exclude only the root.

## Measurement and reproduction design

The prime ladder takes the first two primes at or above each of 10³, 10⁴, 10⁵, 10⁶ and 10⁷ in **each** of the classes 1 and 5 mod 8. Thus each rung contains four neighbours, selected by size and residue before computing their trajectories. The square controls have r = 31, 97, 313, 997, 3163. The Walsh control has m = 4, 8, …, 2048 and n = 2m². The CSV column `order` means p, r or m respectively. On squares the forward and reverse trajectories are negatives of each other at every time, since activation is even and the multiplier changes sign. The code uses this identity to compute both signed sets of bulk statistics from one orbit. Mass, speed and total energy therefore coincide on the two sides.

The cyclic multiplier is the character χ(1−hʲ) in square-generator order. The field indexing, integer window and Walsh five-cell matrix are reused from the round-218 **audit** program. The trajectory and cyclic kernel application here were implemented separately. The orbit is even since the root and the multiplier are even. With n = 2h let c be the first column of K and store indices 0 through h. In the update, an interior input j contributes c(i−j)+c(i+j), with indices modulo n. The endpoint terms get half weight in this two-term formula. Reflecting j about h/2 turns the second matrix into a Toeplitz matrix with column c(h−|i−j|). Both products then use one forward and one inverse real transform of smooth length at least n+1, with precomputed spectra. The program checks the compressed application on a seeded even vector against a direct length-n multiplier at every field order. Walsh computations use per-coordinate cell values weighted by the physical multiplicities (1,m−1,m,m²−m,m²−m).

The steps CSV retains **every integer time from 0 through 16T inclusive at every order**, including the step out of 16T. Each row stores g, the signed deficit D = 1−g², total energy, negative energy off the root in z units, squared step length, bulk extrema in y units, \(S_t=\sum_{s<t}D_s\) and the analogous cumulative squared step length. Both cumulative columns exclude the row's own step. The energy identity used for validation is \(E_t=2S_t-\sum_{s<t}\|z_{s+1}-z_s\|_2^2\). The bulk CSV stores all seven quantiles (1%, 10%, 25%, 50%, 75%, 90%, 99%) and four uncentered moments at t = 0, 1, 2, 4, 8, 16, 32, T, 2T, 4T, 8T, 16T, counting a duplicated time once. These use all n−1 physical bulk entries, linear interpolation between order statistics and no coordinate sampling.

The endpoints CSV stores the **unnormalized** requested left side \(Z_\eta=\sum_{i\ne0}(-y_{4T}(i)-\eta d)_+^2\) at all four thresholds. Its four `y0_` fields use exactly the round-218 conventions for comparison. In particular `y0_l2` is the bulk norm divided by √n. The saved round-218 `g` and `tail_` columns describe the positive-floor projected row and do not measure this orbit's g or Zη.

## Testing a time limit at fixed order

The four smallest primes provide a direct check of the suggestion that 4√2 ≈ 5.65685425 is a common long-time energy. An additional full-coordinate orbit uses the repository's original prime generator, direct length-n FFTs and unscaled z. It records dyadic late times through 131,072. The table gives total energy and the squared step at its last row.

| p | E at 4T | E at 16T | E at 65,536 | E at 131,072 | squared step at 131,072 |
|---:|---:|---:|---:|---:|---:|
| 1009 | 5.01895 | 5.10624 | 5.05297532 | 5.05297529 | 3.1 × 10⁻²⁶ |
| 1013 | 5.55404 | 5.46485 | 5.46965302 | 5.46965691 | 2.6 × 10⁻¹⁹ |
| 1021 | 5.04764 | 5.00987 | 5.02414010 | 5.02414010 | 1.9 × 10⁻³¹ |
| 1033 | 5.12654 | 5.15934 | 5.21882334 | 5.21882307 | 2.8 × 10⁻²⁴ |

The data favour order-dependent time plateaus. For example, the last energy at p = 1021 differs from 4√2 by 0.633, with a step at double-precision roundoff. Also, 16T alone would give a poor estimate of the late energy at p = 1009. Any interpretation of 4√2 needs to specify a growing-order regime.

## Prime trajectories and neighbouring orders

Intervals below are minima and maxima over all four primes on a rung. The negative energy is in z units.

| prime scale | T | S at 4T | S at 16T | total energy at 4T | negative energy at 4T | −min bulk y at 4T |
|---:|---:|---:|---:|---:|---:|---:|
| 10³ | 8–9 | 3.3358–3.6436 | 3.3468–3.6230 | 5.0189–5.5540 | 2.4516–2.8981 | 4.72–7.32 |
| 10⁴ | 18 | 3.6065–3.7394 | 3.6108–3.7474 | 5.4626–5.7216 | 2.7348–2.8663 | 5.98–7.21 |
| 10⁵ | 37 | 3.6827–3.7066 | 3.6847–3.7074 | 5.6015–5.6499 | 2.7935–2.8136 | 7.15–7.72 |
| 10⁶ | 80 | 3.7041–3.7157 | 3.7041–3.7162 | 5.6419–5.6654 | 2.8207–2.8319 | 7.89–8.54 |
| 10⁷ | 171 | 3.7108–3.7127 | 3.7109–3.7128 | 5.6528–5.6567 | 2.8275–2.8286 | 8.26–8.86 |

Across every prime and every time through 16T the signed partial sum stays below 3.750. Even the sum of positive deficits alone through 4T is below 3.745 on the entire ladder. At 10⁷ the mean signed sum is 3.71164 at 4T and 3.71174 at 16T. The corresponding four-prime spread at 4T decreases over the five rungs as 0.30784, 0.13288, 0.02387, 0.01159, 0.00190. At the top the two neighbours within class 1 mod 8 differ by 0.000692, and those within class 5 by 0.001293. The total-energy spread there is 0.003947. The data support bounded partial sums across the sampled orders without needing large cancellation against the step budget: at the top, half the cumulative squared step at 4T is 0.88417–0.88446.

The time scale for accumulating this mass is short. The following are means over the four primes near 10⁷ at the **same absolute iteration**.

| t | gₜ | total energy | negative energy | squared step | Sₜ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.450603 | 1.00000 | 0.50005 | 0.29716 | 1.0000 |
| 4 | 0.868370 | 3.91127 | 1.95606 | 0.04132 | 2.6947 |
| 8 | 0.962327 | 5.08683 | 2.54399 | 0.01691 | 3.3409 |
| 16 | 0.994685 | 5.57496 | 2.78788 | 0.00585 | 3.6279 |
| 32 | 0.999443 | 5.64680 | 2.82361 | 0.00155 | 3.6895 |
| 64 | 0.999904 | 5.65314 | 2.82733 | 0.000319 | 3.7046 |
| 128 | 0.999984 | 5.65429 | 2.82777 | 0.0000538 | 3.7096 |
| 256 | 0.999997 | 5.65463 | 2.82802 | 0.00000798 | 3.7112 |

**Where 4√2 fits.** Along t = 4T the rung-mean energies are 5.187, 5.570, 5.620, 5.653 and 5.65467. At the top all four energies lie a little below 4√2. Moving from 4T to 16T changes their mean by only 0.000045, while its distance from 4√2 is about 0.0022. Thus the candidate interpretation supported by these data is a **large-n plateau after the initial transient**. They resolve neither its exact value nor the existence of a limit. At fixed early time that value also depends on t, as the table shows (at t = 1 the energy is exactly 1−1/n in the model). The long-time runs at fixed small n above give direct evidence against 4√2 as a common time limit.

## The signed decay and its fluctuations

Define the dyadic average by pooling Dₜ over all four neighbouring primes and every integer u ≤ t < 2u. The logarithmic fits below are unweighted least squares over dyadic bins. At the top rung the signed average over bins starting at u = 16, 32, 64, 128 fits \(u^{-2.75}\). On the identical bins the exponents are −2.67, −2.76 and −2.79 at prime scales 10⁴, 10⁵ and 10⁶. Changing the top-rung bins to u = 32, 64, 128 gives −2.63, and using 64, 128, 256 gives −2.88. These rates describe this finite sample and prove no bound over all primes or all times. In particular, the top-rung log slope on individual times 2 through 8 is only −1.44.

| bin start u | mean signed deficit, 10⁷ | root mean square deficit, 10⁷ | share of observations with gₜ > 1 |
|---:|---:|---:|---:|
| 8 | 0.03587 | 0.04099 | 0% |
| 16 | 0.003850 | 0.004722 | 0% |
| 32 | 0.0004716 | 0.0005369 | 0% |
| 64 | 0.00007834 | 0.00009155 | 0% |
| 128 | 0.00001232 | 0.00001489 | 6.1% |
| 256 | 0.000001451 | 0.000003145 | 27.0% |
| 512 | 0.0000003456 | 0.0000007011 | 29.3% |
| 1024 | 0.00000003445 | 0.0000002978 | 47.7% |

The spread between neighbouring primes eventually exceeds the signed trend. To isolate that spread, subtract the four-prime mean separately at each integer t, then take the root mean square across primes and times in each bin. A fit of log RMS against log mean n and log u on the balanced grid of four rungs (10⁴ through 10⁷) and u = 32, 64, 128 gives exponents **−0.54 in n and −1.32 in u**. Restricting to u = 64, 128 gives −0.54 and −1.21. This is a description of between-prime variation, with four observations per time and correlated iterates. The signed trend is already obscured on smaller orders: in the bin starting at 128 the negative fraction is 52%, 41%, 29% and 6% on those four successive rungs. A positive power-law envelope for every individual Dₜ would require separate evidence.

## When the controls depart

For each control use the prime rung nearest in log n and compare to the **pointwise median at the same integer t**. To make departure reproducible, use three clocks. The first is the first t ≥ 2 beginning four consecutive deficits above twice the positive part of the prime median. The second is the first t at which the most negative bulk y is more than one unit below the median prime minimum. The third is the first t at which total energy exceeds the prime median by 0.5. These thresholds describe a comparison and carry no theoretical significance. At square orders the energy and deficit clocks apply to both sides. The extreme-entry clock in the table is for the reverse side.

| control | T | sustained excess deficit | extra negative depth > 1 | excess energy > 0.5 | energy crossing / \(n^{1/4}\) | S at 4T | energy at 4T → 16T |
|---|---:|---:|---:|---:|---:|---:|---:|
| square r=31 | 8 | 11 | 6 | 14 | 2.99 | 5.22 | 8.65 → 30.13 |
| square r=97 | 17 | 13 | 4 | 19 | 2.29 | 7.17 | 12.48 → 88.92 |
| square r=313 | 37 | 18 | 6 | 34 | 2.29 | 9.23 | 16.63 → 167.97 |
| square r=997 | 80 | 23 | 6 | 57 | 2.15 | 12.10 | 22.39 → 257.16 |
| square r=3163 | 172 | 30 | 7 | 100 | 2.11 | 16.17 | 30.53 → 385.58 |
| Walsh m=16 | 8 | 12 | 12 | 21 | 4.41 | 4.91 | 8.37 → 31.80 |
| Walsh m=128 | 32 | 20 | 15 | 60 | 4.46 | 7.81 | 14.22 → 153.21 |
| Walsh m=512 | 81 | 26 | 17 | 117 | 4.35 | 11.16 | 20.93 → 257.19 |
| Walsh m=2048 | 204 | 37 | 19 | 230 | 4.27 | 16.33 | 31.29 → 421.19 |

Walsh already has a distinct mass on its **first** step: g₁ = 0.50027 at m = 2048, compared with 0.45060 on the top prime rung. It initially accumulates *less* energy (3.97 at t = 8, versus 5.09). Its later crossing above the prime energy measures a different phenomenon. The square follows prime mass closely at first; at r = 3163 the absolute mass difference first exceeds 0.02 at t = 758, long after its excess deficit, growing negative spike and energy crossing are detectable. At both controls an order-one positive energy gap appears on a scale comparable to \(n^{1/4}\) in this sample. A block of order √n entries of size proportional to t in y units would contribute order t²/√n to z energy; this accounting explains why the clocks can differ.

## Bulk distribution on primes

Each row counts every bulk coordinate with its multiplicity. The moments Mₖ are raw moments. The complete quantile grid for each order and time is in the bulk CSV.

| p | t | Q₁% | Q₂₅% | median | Q₇₅% | Q₉₉% | M₁ | M₂ | M₃ | M₄ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 4T | −4.236 | −1.777 | 0.0098 | 1.707 | 4.660 | 0.00086 | 5.029 | 0.863 | 52.87 |
| 100049 | 4T | −4.915 | −1.833 | −0.0081 | 1.837 | 4.921 | −2.2e−5 | 5.650 | 0.162 | 73.74 |
| 1000033 | 4T | −4.889 | −1.863 | 0.0012 | 1.864 | 4.899 | −2.3e−6 | 5.645 | 0.025 | 72.12 |
| 10000121 | 1 | −1.414 | −1.000 | 0.0003 | 1.000 | 1.413 | 8.9e−11 | 1.000 | −0.0003 | 1.50 |
| 10000121 | 4 | −3.559 | −1.766 | 0.0015 | 1.766 | 3.558 | 8.6e−8 | 3.911 | −0.0033 | 27.35 |
| 10000121 | 16 | −4.848 | −1.862 | 0.0007 | 1.863 | 4.843 | 1.2e−7 | 5.574 | −0.019 | 69.61 |
| 10000121 | 4T | −4.901 | −1.864 | −0.0004 | 1.865 | 4.902 | 1.6e−7 | 5.655 | −0.011 | 72.29 |
| 10000121 | 16T | −4.903 | −1.864 | −0.0001 | 1.865 | 4.901 | 1.6e−7 | 5.655 | −0.011 | 72.30 |

The late quantiles and low moments support a common, approximately symmetric large-order empirical distribution. At 4T the top four 1% quantiles range from −4.909 to −4.895, the 99% quantiles from 4.893 to 4.905, and the 10% and 90% quantiles lie near ±3.13. At fixed p on that rung, advancing to 16T changes every one of the seven quantiles by less than 0.0013. The fourth moments span 72.18–72.40, corresponding to a standardized fourth moment near 2.26. These measurements establish stability at the reported resolution; they leave the identity, uniqueness and convergence of a limiting law open. The extremes still vary visibly between neighbours.

The controls show why central quantiles alone miss the obstruction. From r = 313 to 3163, the reverse-square 1% quantile at 4T moves from −4.12 to −4.40, while its bulk second moment grows from 16.62 to 30.53 and its fourth from 48,069 to 2.07 million. On Walsh from m = 128 to 2048 the corresponding second moment rises from 14.21 to 31.29 and the fourth from 32,766 to 3.15 million. A small exceptional population can dominate high moments while lying beyond the reported central quantiles.

## The fixed-threshold sum

The following ranges are Zη / n^(7/6) at 4T. Normalizing permits comparison across sizes. For example, at p = 10,000,121 the four raw sums are 404525.94, 0, 0 and 0. Thus the smallest threshold still detects negative mass even on the largest rung.

| family | η = 0.005 | η = 0.02 | η = 0.05 | η = 0.1 |
|---|---:|---:|---:|---:|
| primes near 10³ | 0.772–0.929 | 0.524–0.679 | 0.205–0.344 | 0.0192–0.0964 |
| primes near 10⁴ | 0.512–0.544 | 0.210–0.240 | 0.0144–0.0296 | 0–3.79e−5 |
| primes near 10⁵ | 0.266–0.270 | 0.0268–0.0286 | 1.89e−8–3.05e−6 | 0 |
| primes near 10⁶ | 0.0848–0.0859 | 1.54e−5–3.00e−5 | 0 | 0 |
| primes near 10⁷ | 0.00616–0.00620 | 0 | 0 | 0 |
| square r=3163, forward | 0.00522 | 0 | 0 | 0 |
| square r=3163, reverse | 1.910 | 1.773 | 1.517 | 1.136 |
| Walsh m=2048 | 1.900 | 1.765 | 1.511 | 1.130 |

## Cross-checks and replay

All 40 trajectories cover 0 through 16T, giving 38,968 step rows, 457 bulk-distribution rows and 40 endpoint rows. Comparing all four shared zero-floor fields (`y0_l2`, `y0_mean_abs`, `y0_neg_max_over_d`, `y0_pos_max_over_d`) against the three specified round-218 CSVs gives the following largest absolute differences in the saved units.

| family | scalar comparisons | largest absolute difference | where |
|---|---:|---:|---|
| primes | 80 | 1.55 × 10⁻¹⁵ | p = 10,000,189, mean absolute bulk entry |
| squares | 40 | **2.90 × 10⁻¹³** | r = 3163, bulk norm divided by √n |
| Walsh | 40 | 7.99 × 10⁻¹⁵ | m = 128, bulk norm divided by √n |

A second comparison with overlapping round-218 audit rows tests the specific observables in this mission. Over 23 row matches (including distinct dense-model checks of the same order), the maximum absolute discrepancies in energy, negative energy and signed sum are 5.72 × 10⁻¹³, 5.79 × 10⁻¹³ and 9.91 × 10⁻¹⁴. All 92 threshold checks agree within 5.08 × 10⁻¹⁵ in the audit's units Zη/(d²√n). The direct multiplier check at every field order gives a worst coordinate discrepancy of 6.33 × 10⁻¹⁵. The largest cumulative energy-identity residual through 16T across all families is 1.76 × 10⁻¹⁰ (r = 3163). These comparisons test implementations on rounded data.

Run the following in order from `/Users/lyuyuwei/Paley`. The first command writes the three main CSVs, the second writes the long-time CSV, and the third checks the files and prints the fitted summaries. The runs used Python 3.12.11, NumPy 2.3.5 and SciPy 1.16.3 on macOS arm64. Jobs in the main program use at most three worker threads within one Python process. Final rows are sorted independently of scheduling.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-219-mass-trajectory-run.py
.venv/bin/python -B research/paley-219-mass-trajectory-long.py
.venv/bin/python -B research/paley-219-mass-trajectory-analyse.py
shasum -a 256 research/paley-219-mass-trajectory-*
```

SHA-256 values for every round-219 program and numerical output in this lane, with the common filename prefix `research/paley-219-mass-trajectory-` omitted:

| suffix | SHA-256 |
|---|---|
| analyse.py | `ed160274958989d417e53aa397d2a02be2da573e38d7feaa70e3f89fc30e5d28` |
| bulk.csv | `a90fd0968984d46db4fe2d853db60e25cc1ab0f7a108d72db1ae4f8a0666e878` |
| endpoints.csv | `f0a6ded89d9ae77409757502543a9257ff7245ed8ed07a6a0fadc08f7a943e4b` |
| long.csv | `5e3f6ef2c4fa36d67d037db95358dcd85e41efbf5f53a22948f171841ceed419` |
| long.py | `6bf8726ddddb94169936384a199b671569fab1d98857f56d5a2f8ff46aeb0649` |
| run.py | `b0fef42e07ad4cd4044af5752bc3dc04ba0df05315fa1d56140835133e8d908c` |
| steps.csv | `f1f981aba7fc3b416d618e5ae0824fc775bd1829e626f599390855eac91d6cfc` |

The reused programs are `research/paley-218-audit-recompute.py` (SHA-256 `1b00759dbddca46bfd5573b2d4180d8406c1db9a4d3cc3b7f288becd188c0980`) and `theta.py` (`95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2`). The comparison inputs are the saved round-218 scaling CSVs and audit JSONL files named in the analysis program.

## Verdict

**Supported in the mission's finite-evidence sense.** On 20 primes from 1,009 to 10,000,189 spanning both classes mod 8, the partial sums through 4T stayed between 3.33577 and 3.73939, with a spread of 0.00190 among the four largest neighbours. Every order reached 16T. The fitted signed decay and the small positive-part sums support pursuing an upper bound on accumulated mass deficit. At r = 3163 and Walsh m = 2048 the deficits already separate at t = 30 and 37, respectively, under the sustained doubling test. Total energy exceeds the matched prime median by 0.5 at t = 100 and 230.

| D2 sufficient form | prime evidence at 4T | what the controls distinguish |
|---|---|---|
| (a) negative z energy off the root is o(√T) | Dividing by √T gives 0.867–1.025 at 10³ and 0.2162–0.2163 at 10⁷. | The top forward square gives 0.208; the reverse square and Walsh give 2.120 and 2.056. |
| (b) largest negative depth of bulk y is o(T) | Depth/T falls from 0.590–0.915 to 0.0483–0.0518. | Top forward square 0.0527; reverse square 1.677; Walsh 1.653. |
| (c) total z energy is o(√T) | Energy/√T falls from 1.709–1.964 to 0.4323–0.4326. At 10⁷ the mean signed sum is 3.6895 by t = 32 and 3.7116 at 4T. | Both square sides give 2.328 at their top order, Walsh 2.191. The growing positive spike on the forward square costs total energy while sparing its negative tail. |

The prime data support all three sufficient forms. Form (c) has a concrete observable in the signed mass sum; forms (a) and (b) retain the sign information needed to distinguish the two square sides. The evidence leaves the all-prime estimate for `cand:zero-floor-negative-part` open. Its proposed implication to `cand:delayed-window-negative-tail` uses the round-218 D2 comparison, which drops a nonnegative credit. The separate nonzero-frequency Jacobi pairing and the original ordinary Lovász theta limit remain open.
