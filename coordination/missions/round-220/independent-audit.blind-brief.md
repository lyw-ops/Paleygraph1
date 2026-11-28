You are the independent mathematical auditor for Paley R220. This is the blind overlap stage. Use only these embedded frozen materials and zero tool calls: do not run commands, read files or search. No dispatch plan, timing or overlap assessment is supplied, on purpose. Write a concise blind report (at most about 600 words) covering: (1) statements the two research reports genuinely share at the same hypotheses and scale, naming any cand: ID the reports give; (2) distinct mechanisms and open terms of each report; (3) the specific statements, signs, normalizations and quantifiers to check first after unlock, including every place where one report's statement can be tested against the other's output. Separate possible earlier reuse (older rounds, the round-219 reports and audit) from contemporaneous overlap between the two reports. Mark unsupplied chronology and unassessed comparisons as unknown. Give no mathematical verdict in this stage. The next message will unlock the remaining sources. Return text only.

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

## Frozen file: research/native-claude-optimal-pair-spread-220.md

# Round 220 proof lane: optimal-pair spread

Author: native Claude research worker (an agent, Claude Fable 5.2, fresh context), 2026-11-27. Call `optimal-pair-spread-proof`, obligation `cand:optimal-pair-spread`.

**Status.** An agent report. It is not human acceptance and not mathematical certification. "Proof" below means an argument I wrote out and checked line by line; nobody else has reviewed it. Every claim is labelled as a proof, a floating-point diagnostic or a heuristic. There is no exact or interval computation in this report. The target (S) is **not** proved and not refuted here; the delayed-window tail and the theta limit remain open. I did not read `research/gpt-optimal-pair-spread-census-220.md` or any `research/paley-220-pair-spread-census-*` file.

**Result in brief.**

1. **Section E of the round-219 audit holds as written.** I rederived each step. A variant of its step 2 that does not use the R8 mass bound gives `|m − ρ_b| ≤ 11/√T` (Section 2).
2. **(S) is left open.** I found no prime-specific input that reaches the scale `n^(1/6)`. The one prime-field theorem available, Hanson–Petridis, acts only on rows that are nearly their own Schur square, at the scale `√n` (Proposition 4.2).
3. **A new exact identity** (Theorem 3.2, proof; field-general): the squared distance from the orbit to *any* pair of spectra in the two cone subspaces changes per step by `4(1−√π)` minus nonnegative terms, where `π = u′(0)v′(0)` is the product of the two attained theta ratios over `n`. Consequences:
   - the approximate-pair substitute of the mission needs relative duality gap `o(T^(−1/2)) = o(n^(−1/6))`, not `o(n^(−1/2))`. In absolute terms the two values may each miss the optimum by `o(n^(1/3))` instead of `o(1)`;
   - the exact-pair budget of round 219 and its positive-floor variant are the cases `π = 1` and `π = 1/W` of one statement;
   - under a fixed point of norm `D`, `|κ_p ρ_N − 1| ≤ 2D√(D²+1)/N` for every `N` (sharper than the audit's E.4).
4. **The least open estimate** is the weaker static statement (S⁻): a cone pair with `‖u′−v′‖² + 8T(1−√π) = o(n^(1/6))`. The trivial bound for this quantity is `O(n^(1/3))`, so the gap is `n^(1/6)`. On the Walsh family it is at least `(0.485 − o(1))·n^(1/6)` (proof), so the scale is exact. A linear-programming sufficient form (U) with a dual reading is in Section 3.4.
5. **Where the comparison families escape** (Section 4; floating point and a heuristic). At square orders the clique-side cone is, numerically, a prime-like diffuse part of value about `√n` plus the single subfield ray of value `√(2n)`: with the spectrum capped at height `c` the value is `c + (1 − c/(r−1))·ϑ^⊥` with `ϑ^⊥/√n = 0.9665, 0.9788, 0.9901` at `r = 31, 47, 71`. At 16 square orders the linear programme shows every optimal clique-side row equal to 1 on `𝔽_r^×`. In a Haar model with one planted sparse cone direction of root value `α`, the fixed-point norm jumps from about 6 to `α√n` exactly when `α` passes the diffuse value, while the energy at `4T` hardly moves. So (S) fails precisely when a sparse cone element wins the linear programme, however narrowly; (S⁻) and the tail do not see a narrow win.

## 1. Setting and notation

As in `research/native-claude-zero-floor-negative-part-219.md`, Section 1. `p ≡ 1 mod 4` prime, `Q` the nonzero squares, `n = (p−1)/2`, `s(a) = χ(1−a)` on `Q`, `K = F diag(s) F⁻¹`, `K_{ij} = λ_{i−j}/n`, `λ = Fs`, `|λ_k| ≤ √p`, `λ_0 = −1`. `J` is the projection on constants, `K = Kᵀ`, `K𝟙 = 0`, `K² = I − J`, `P_σ = (I − J + σK)/2`. Cones `𝒞_σ = {x ≥ 0 : P_{−σ}x = 0}`; a feasible row `F` for the sign `σ` has spectrum `F̂ ∈ 𝒞_σ`, and `ϑ_σ = max F̂(0)` with `F(1) = 1`. `κ_p = ϑ_-/√n`.

Orbit at weights `w_0 = 1`, `w_i = τ/n` (`τ = 0`: zero floor), `W = Σw_i`: `z_0 = 0`, `φ_t = √(z_t² + 4w)`, `z_{t+1} = (z_t + Kφ_t)/2`, `δ_t = z_{t+1} − z_t`, `A_{σ,t} = (φ_t + σz_t)/2`, `g_t = ‖φ_t‖₁/(2√n)`, `γ_t = arsinh(z_t(0)/2)`, so `A_{σ,t}(0) = e^{σγ_t}`. Three facts used throughout, valid at every floor (Section 3 of the 219 report, rechecked):

    (1.1)  z_{t+1} = P_+A_{+,t} − P_-A_{-,t},        Σ_i A_{σ,t}(i) = √n·g_t,
    (1.2)  ‖z_{t+1}‖² + ‖δ_t‖² = ‖z_t‖² + 2W − 2g_t².

Window: `T = ⌈n^(1/3)⌉`, `τ = 1/T`, `a = ⌊√T⌋`, `b = 4T`, `d = b − a`. `ρ_N` is the mean of the zero-floor root activation `A_{+,t}(0)` over `t < N`. `D_p` is the least norm of a zero-floor fixed point. Norms are counting norms. "Bulk" means the coordinates `i ≠ 0`.

    (S)   some theta-optimal pair has Σ_{a≠1}(F_+(a)² + F_-(a)²) = o(n^(1/6)),   i.e.  D_p² = o(n^(1/6)).

## 2. Section E of the round-219 audit: recheck

**What Section E claims.** For the positive-floor window row `R_+ = √n(J+P_+)Ā_+` (average over `a ≤ t < b`), `g = mean(R_+)`, `m = R_+(0)/√n`, and an optimal `v ∈ 𝒞_-` with `Σv = √n`:

- E.1: `⟨R_+, v⟩ = g√n` exactly, and for fixed `η > 0`, with `H_η = ‖(−R_+ − η)_+‖₂`, `mκ ≤ g + η + ‖v_bulk‖·H_η/√n`. The tail says `H_η = o(n^(1/4))` for each fixed `η`, and `‖v_bulk‖² ≤ 1 + √p`, so `limsup(mκ − g) ≤ 0`; and `g ≤ 1 + o(1)`.
- E.2: `m = ρ_b + o(1)` at this floor and window.
- E.3: hence the credited tail itself implies `limsup κ_pρ_b ≤ 1`.

**Finding: it holds as written.** No error. Details of my check, done from the definitions:

1. *Pairing (proof).* `J + P_+` is symmetric and `(J+P_+)v = Jv = 𝟙/√n` for every `v` with `P_+v = 0`, `Σv = √n`. So `⟨R_+,v⟩ = Σ_iĀ_+(i) = (1/d)Σ_t√n·g_t = √n·g`, by (1.1). Positivity of `v` is not used here, and `g` is indeed `mean(R_+)`.
2. *Inequality (proof).* `⟨R_+,v⟩ = mκ√n + Σ_{i≠0}R_+(i)v(i)`, and `−R_+(i) ≤ η + (−R_+(i) − η)_+`, `v ≥ 0`, `Σ_{i≠0}v(i) ≤ √n`, Cauchy–Schwarz. The cap `v(k) ≤ (1+√p)/√n` follows from `v = Jv − Kv` and the entry bound, hence `‖v_bulk‖² ≤ 1 + √p`. With the tail, `‖v_bulk‖H_η/√n = O(n^(1/4))·o(n^(1/4))/√n = o(1)` for each fixed `η`; letting `η ↓ 0` after the limit in `p` is legitimate. `g² ≤ W(1 + a/d)` follows from (1.2) and Jensen. `E − U = −R_+` is the identity of the negative-spectrum draft, which I rechecked.
3. *`m` against `ρ_b` (proof).* `m = Ā_+^τ(0) + (P_-Δz)(0)/d` with `‖Δz‖ ≤ ‖z_d‖ ≤ √(2Wd)`. The cross-floor identity of the audit's Section A holds (I expanded it: `‖V‖² − ‖D‖² = 4τ(1−1/n) − 2Q_t`, `Q_t ≥ 0` termwise), its root term is `4(cosh(γ_t^τ − γ_t⁰) − 1)`, so `Σ_{t<b}(γ_t^τ − γ_t⁰)² ≤ 4`. The remaining two steps of the audit (root activations `O(log(2+T))` through R8, then the mean value theorem; then the change of window) are correct.
4. *Conclusion.* E.3 follows, with `κ_p ≤ (1+√p)/√n` bounded. So does the statement that either tail hypothesis together with `liminf ρ_b ≥ 1` gives `ϑ_- ≤ (1+o(1))√n`.

**A variant of step 3 without R8 (proof).** From `z_{t+1}(0) = (z_t(0) + c_t)/2`, `c_t = (Kφ_t)(0)`, `|c_t| ≤ 2√(p/n)·g_t`, Jensen gives `Σ_{t<N}z_t(0)² ≤ Σ_{s<N}c_s² ≤ 4(p/n)WN`, since `Σ_{s<N}g_s² ≤ WN` by (1.2). With `A_{+,t}(0) ≤ 1 + |z_t(0)|`, `Σ_{t<N}A_{+,t}(0)² ≤ N(2 + 8Wp/n)` at either floor. Cauchy–Schwarz in time then gives (2.1) at every prime and (2.2) for `T ≥ 4`:

    (2.1)  |m − Ā_+^τ(0)| ≤ √(2W/d),
           |Ā_+^τ(0) − Ā_+⁰(0)| ≤ (2/d)·√( b(4 + 8(W+1)p/n) ),
           |Ā_+⁰(0) − ρ_b| ≤ √(2 + 8p/n)·(a/b)·(1 + √(b/d)),
    (2.2)  |m − ρ_b| ≤ 11/√T.

So the comparison in E.2 has rate `O(T^(−1/2))` and needs only the energy identity and the entry bound.

**Quantitative form (proof).** For every `v ∈ 𝒞_-` with `Σv = √n` and every `η ≥ 0`,

    Σ_i (E_i − U_i − η)_+²  ≥  n·( m·v(0) − g − η )_+² / ‖v_bulk‖²  ≥  ( n/(1+√p) )·( κ_p m − g − η )_+²   (optimal v).

With `n/(1+√p) ≈ √(n/2)` this reproduces the Walsh constant `(√2−1−η)²/√2` of the signed-sector draft. It is the positive-floor, credited counterpart of Theorem 4.1 of the 219 report.

**E.4** (under `D_p² = o(T)`, `κ_pρ_b → 1`) also holds as written. Corollary 3.5 below gives the rate `O(D_p²/T)`.

**Floating-point check** (`sectionE` subcommand; own code). `v` is the basic minus row `δ_1 + 2·𝟙_{s=−1}/(√p+1)` and, for `p ≤ 10100`, the LP-optimal minus row.

| p | T | vector | `v(0)` | `‖v_bulk‖²` | g | m | `ρ_b` | pairing residual | `|m−ρ_b|` | bound (2.1) summed | `H_η`, η=0.005 | slack η=0.005 | slack η=0.02 | slack η=0.1 |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 8 | basic minus | 0.7297 | 1.4065 | 1.0383 | 0.9819 | 0.9898 | 0 | 0.00796 | 3.139 | 0.1130 | 0.3327 | 0.3454 | 0.4218 |
| 1009 | 8 | LP optimal minus | 1.0091 | 2.5406 | 1.0383 | 0.9819 | 0.9898 | 8.9e-16 | 0.00796 | 3.139 | 0.1130 | 0.0604 | 0.0723 | 0.1474 |
| 1013 | 8 | basic minus | 0.7297 | 1.4066 | 1.0356 | 0.9814 | 0.9870 | -2.2e-16 | 0.00561 | 3.139 | 0.3163 | 0.3412 | 0.3528 | 0.4222 |
| 1013 | 8 | LP optimal minus | 1.0192 | 2.8588 | 1.0356 | 0.9814 | 0.9870 | -4.4e-16 | 0.00561 | 3.139 | 0.3163 | 0.0642 | 0.0744 | 0.1393 |
| 10009 | 18 | basic minus | 0.7142 | 1.4701 | 1.0217 | 0.9921 | 0.9932 | 0 | 0.00109 | 2.170 | 0.1103 | 0.3200 | 0.3333 | 0.4131 |
| 10009 | 18 | LP optimal minus | 1.0072 | 2.7378 | 1.0217 | 0.9921 | 0.9932 | -2.2e-16 | 0.00109 | 2.170 | 0.1103 | 0.0301 | 0.0428 | 0.1225 |
| 10037 | 18 | basic minus | 0.7142 | 1.4702 | 1.0209 | 0.9985 | 0.9996 | -2.2e-16 | 0.00114 | 2.170 | 0.2051 | 0.3163 | 0.3294 | 0.4078 |
| 10037 | 18 | LP optimal minus | 1.0003 | 2.8607 | 1.0209 | 0.9985 | 0.9996 | 0 | 0.00114 | 2.170 | 0.2051 | 0.0321 | 0.0443 | 0.1222 |
| 100049 | 37 | basic minus | 0.7093 | 1.4905 | 1.0116 | 1.0024 | 1.0024 | 2.2e-16 | 2.9e-05 | 1.502 | 0.0853 | 0.3061 | 0.3206 | 0.4006 |
| 100069 | 37 | basic minus | 0.7093 | 1.4905 | 1.0117 | 0.9967 | 0.9968 | 4.4e-16 | 1.9e-04 | 1.502 | 0.0829 | 0.3102 | 0.3247 | 0.4047 |
| 1000033 | 80 | basic minus | 0.7078 | 1.4970 | 1.0057 | 1.0008 | 1.0008 | 8.9e-16 | 4.2e-06 | 0.984 | 0.0143 | 0.3023 | 0.3173 | 0.3973 |

"Slack" is `g + η + ‖v_bulk‖H_η/√n − m·v(0)`; it is positive in all 33 cases. The three parts of (2.1), measured against their bounds:

| p | `|m − Ā^τ(0)|` | bound | `|Ā^τ(0) − Ā⁰(0)|` | bound | `|Ā⁰(0) − ρ_b|` | bound | `Σ(Δγ)²` (proved ≤ 4) | `ΣA²` over its cap, floor τ | same, floor 0 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 0.00757 | 0.274 | 2.6e-04 | 2.326 | 6.4e-04 | 0.539 | 1.2e-04 | 0.049 | 0.054 |
| 1013 | 0.00803 | 0.274 | 0.00325 | 2.326 | 8.3e-04 | 0.539 | 6.6e-04 | 0.049 | 0.054 |
| 10009 | 8.8e-04 | 0.176 | 1.1e-04 | 1.516 | 3.2e-04 | 0.478 | 1.2e-05 | 0.052 | 0.055 |
| 10037 | 8.9e-04 | 0.176 | 1.8e-04 | 1.516 | 6.5e-05 | 0.478 | 1.3e-05 | 0.053 | 0.056 |
| 100049 | 9.0e-05 | 0.120 | 4.1e-05 | 1.034 | 1.0e-04 | 0.348 | 9.2e-07 | 0.055 | 0.056 |
| 100069 | 1.1e-04 | 0.120 | 1.5e-05 | 1.034 | 9.1e-05 | 0.348 | 1.4e-06 | 0.054 | 0.055 |
| 1000033 | 1.2e-05 | 0.081 | 5.2e-07 | 0.690 | 1.5e-05 | 0.213 | 9.5e-08 | 0.055 | 0.056 |

## 3. Pairs: an exact distance identity and what it changes

Sections 3.2 and 3.3 hold for every real symmetric `K` with `K𝟙 = 0`, `K² = I − J`; nothing in them is specific to primes. Section 3.1 uses the product identity `ϑ_+ϑ_- = n`, and Section 3.4 the Fourier form of the cones and the entry bound.

### 3.1 The optimal set is a product (proof)

By Lemma 3.3 of the 219 report the fixed-point set is `{u − v : u ∈ O_+, v ∈ O_-}`, where `O_σ` is the set of optimal elements of `𝒞_σ` of mean `1/√n`; every optimal `u` pairs with every optimal `v`. Since `⟨u,v⟩ = 1`,

    ‖u − v‖² = (‖u‖² − 1) + (‖v‖² − 1),     D_p² = D_+² + D_-²,    D_σ² := min over optimal rows of Σ_{a≠1} F_σ(a)².

So (S) is the conjunction of two independent one-sided statements `D_σ² = o(n^(1/6))`. In spectral form `Σ_{k≠0}F̂_σ(k)² = n(1 + D_σ²) − ϑ_σ²`.

### 3.2 Theorem (distance to an arbitrary pair; proof)

**Theorem 3.2.** Let the orbit run at any weights with `w_0 = 1`. Let `u′, v′ ∈ ℝⁿ` satisfy `P_-u′ = 0`, `P_+v′ = 0`, `Σu′ = Σv′ = √n`, and put `z′ = u′ − v′`. No sign condition is assumed. Then for every `t`

    ‖z_{t+1} − z′‖² = ‖z_t − z′‖² − ‖δ_t‖² − 2(g_t − 1)² + 2(W − 1) − 2[ ⟨A_{+,t}, v′⟩ + ⟨A_{-,t}, u′⟩ − 2 ].

If moreover `u′ ∈ 𝒞_+`, `v′ ∈ 𝒞_-`, put `π := u′(0)v′(0)`. Then `π = 1 − Σ_{i≠0}u′(i)v′(i) ∈ [0,1]`, and

    ⟨A_{+,t},v′⟩ + ⟨A_{-,t},u′⟩ − 2 = Occ_t + Rt_t − 2(1 − √π),
    Occ_t := Σ_{i≠0}[A_{+,t}(i)v′(i) + A_{-,t}(i)u′(i)] ≥ 0,
    Rt_t := ( e^{γ_t/2}√v′(0) − e^{−γ_t/2}√u′(0) )² ≥ 0,

so that for every `N`

    ‖z_N − z′‖² + Σ_{t<N}[ ‖δ_t‖² + 2(g_t−1)² + 2·Occ_t + 2·Rt_t ]  =  ‖z′‖² + N·[ 2(W−1) + 4(1−√π) ].

*Proof.* By (1.1), `⟨z_{t+1},u′⟩ = ⟨A_{+,t},P_+u′⟩ = ⟨A_{+,t},u′ − Ju′⟩ = ⟨A_{+,t},u′⟩ − g_t`, because `P_+u′ = u′ − Ju′ − P_-u′` and `ΣA_{+,t} = √n g_t`. In the same way `⟨z_{t+1},v′⟩ = g_t − ⟨A_{-,t},v′⟩`. Hence `⟨z_{t+1},z′⟩ = ⟨A_{+,t},u′⟩ + ⟨A_{-,t},v′⟩ − 2g_t`, while `⟨z_t,z′⟩ = ⟨A_{+,t} − A_{-,t}, u′ − v′⟩`. Insert both and (1.2) into `‖z_{t+1} − z′‖² − ‖z_t − z′‖² = ‖z_{t+1}‖² − ‖z_t‖² − 2⟨z_{t+1} − z_t, z′⟩`; the result is `2W − 2g_t² − ‖δ_t‖² + 4g_t − 2⟨A_{+,t},v′⟩ − 2⟨A_{-,t},u′⟩`, which is the first display. For cone elements, `⟨u′,v′⟩ = n·mean(u′)·mean(v′) = 1` gives the formula for `π`; at the root `A_{+,t}(0)A_{-,t}(0) = w_0 = 1`, so `e^{γ_t}v′(0) + e^{−γ_t}u′(0) = 2√π + Rt_t`. Sum over `t` with `z_0 = 0`. ∎

`π = ϑ_{u′}ϑ_{v′}/n`, where `ϑ_{u′} = √n·u′(0)` and `ϑ_{v′}` are the values the two rows attain. `1 − π` is the relative duality gap of the pair, and `(1−π)/2 ≤ 1 − √π ≤ 1 − π`.

### 3.3 Corollaries (proofs)

**Corollary 3.3 (approximate pairs at the right scale).** At zero floor, for every cone pair and every `N`,

    ‖z_N − z′‖² ≤ ‖z′‖² + 4N(1−√π),      ‖z_N‖² ≤ 4·[ ‖z′‖² + 2N(1−√π) ].

Define the convex programme `𝓔_p(λ) := min{ ‖u′−v′‖² + λ(1 − √(u′(0)v′(0))) : u′ ∈ 𝒞_+, v′ ∈ 𝒞_-, means 1/√n }`. Then `sup_{t≤N}‖z_t‖² ≤ 4𝓔_p(2N)`, and in particular

    ‖z_{4T}‖² ≤ 4·𝓔_p(8T),        S_p(η) ≤ n‖z_{4T}‖² ≤ 4n·𝓔_p(8T)   for every η ≥ 0.

So forms (c) and (a) of D2, (Z) and the tail hold along every sequence of primes with

    (S⁻)   𝓔_p(8T) = o(n^(1/6)):   a cone pair with ‖u′−v′‖² = o(n^(1/6)) and 1 − ϑ_{u′}ϑ_{v′}/n = o(n^(−1/6)).

*Proof.* Drop the nonnegative terms in Theorem 3.2; `(x + √(x²+y))² ≤ 4x² + 2y`. `𝓔_p` is nondecreasing in `λ`, so the bound at `2t ≤ 2N` is at most the bound at `2N`. The objective is convex because `√(u′(0)v′(0))` is concave on the product cone. ∎

This replaces the round-219 variant, which used nonexpansiveness and lost `t·√gap` in the norm, hence asked for gap `o(n^(−1/2))`. The identity loses `√(t·gap)`. `𝓔_p(λ)` is concave and nondecreasing in `λ`, `𝓔_p(λ) ↑ D_p²` as `λ → ∞`, so (S) is the endpoint `λ = ∞` and the tail needs only `λ ≍ n^(1/3)`.

**Corollary 3.4 (one statement for three earlier ones).**

- `π = 1` (an optimal pair): Theorem 5.1 of the 219 report, term by term (`Q(z_t,z*) = 2·Occ_t + 2·Rt_t`).
- The positive-floor fixed point at floor `τ′`, scaled to mean `1/√n` (`u′ = u_{τ′}/√W′`, `v′ = v_{τ′}/√W′`), is a cone pair with `π = 1/W′`. So `‖z_N⁰ − z′‖² ≤ ‖z′‖² + 4N(1 − W′^(−1/2)) ≤ ‖z′‖² + 2Nτ′`, the cross-floor variant. Any floor `τ′ = o(T^(−1/2))` with `‖z*_{τ′}‖² = o(√T)` gives (S⁻); `τ′ = 1/T` is well inside.
- The basic pair (`F_± = δ_1 + 2·𝟙_{s=±1}/(√p+1)`, `‖z′‖² → 2`, `π → 1/2`) gives, through `‖z_N‖ ≤ ‖z′‖ + √(‖z′‖² + 4N(1−√π))`, the unconditional `‖z_N‖² ≤ (4 − 2√2 + o(1))·N` as `N → ∞`, against `2N` from (1.2) alone. In particular `‖z_{4T}‖² ≤ (4.69 + o(1))T`.

**Corollary 3.5 (root product with a rate).** If `z* = u* − v*` is a zero-floor fixed point of norm `D`, then for every `N ≥ 1`

    1/(1 + ε_N) ≤ κ_p·ρ_N ≤ 1 + ε_N,      ε_N = 2D√(D²+1)/N.

*Proof.* Summing the drift of Lemma 3.2 of the 219 report for `v*`: `Σ_{t<N}⟨A_{+,t},v*⟩ = Σ_{t<N}g_t − ⟨z_N,v*⟩`. The left side is at least `κ_pNρ_N`; `Σg_t ≤ N` by (1.2); `‖z_N‖ ≤ 2D`; `‖v*‖² ≤ D² + 2 − ‖u*‖² ≤ D² + 1`. The same with `u*` bounds `κ_p⁻¹` times the mean of `e^{−γ_t}`, and the two means multiply to at least one. ∎

So under (S) with bounded `D_p`, `κ_pρ_b = 1 + O(n^(−1/3))`; in general `1 + O(D_p²/T)`.

**Corollary 3.6 (the scale is exact on the Walsh family).** On the Walsh five-cell family `‖z_b‖² ≥ S(0)/n ≥ (1.941 − o(1))·n^(1/6)` (the corrected statement of the audit, Section B). Hence every cone pair there has

    ‖u′−v′‖² + 8T(1−√π) ≥ ‖z_b‖²/4 ≥ (0.485 − o(1))·n^(1/6).

So (S⁻) fails on the Walsh family at exactly the scale it asks for at primes, and so do the positive-floor and approximate-pair substitutes. On the reverse side of square orders the same lower bound holds under the measured premise `ρ_b → 1`.

**Remark 3.7 (signed pairs; proof).** If `u′, v′` lie in the two subspaces with positive roots but are not nonnegative, then at zero floor

    ‖z_N − z′‖² ≤ ‖z′‖² + 4N(1−√π) + 2Σ_{t<N}[ Y_t^+·N₁(v′) + Y_t^-·N₁(u′) ],

with `N₁(x) = Σ_{i≠0}(x(i))_-` and `Y_t^σ = max_{i≠0}(σz_t(i))_+`. (In Theorem 3.2 bound `⟨A_{+,t},v′⟩ ≥ e^{γ_t}v′(0) − Y_t^+N₁(v′)`.) Here `π` may exceed one. So negative mass of a pair is paid for in `ℓ¹`, against the sup norm of the orbit. This is the dynamic face of the duality in Section 3.4, and it is the form in which a pair may ignore a sparse cone element (Section 4.5).

**Floating-point check of Theorem 3.2** (`pairs` subcommand). The one-step identity was evaluated along orbits of length `16T` at floors 0 and `1/T`, for 60 (instance, floor, pair) rows: four primes with six pairs each (basic rows; constants; LP-optimal; half LP half basic; LP plus row with basic minus row; positive-floor fixed point at `τ′ = n^(−1/4)`) and two reverse square orders with three pairs each. The largest residual is `5.7·10⁻¹⁴`; the bound of Corollary 3.3 (with the `2N(W−1)` term at floor `1/T`) holds at every step, least slack 2.82. Rows for `p = 10009` and `q = 97²` at zero floor, `N = 16T`:

| instance | pair | π | `1−√π` | `‖z′‖²` | max residual | `‖z_N−z′‖²` | `‖z′‖² + 4N(1−√π)` | `‖z_N‖²` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| prime 10009 | basic rows | 0.5099 | 0.2859 | 1.960 | 1.8e-15 | 1.899 | 331.35 | 5.461 |
| prime 10009 | constants | 2.0e-04 | 0.9859 | 0 | 1.8e-15 | 5.461 | 1135.71 | 5.461 |
| prime 10009 | LP optimal | 1.0000 | −6.0e-15 | 5.459 | 3.3e-15 | 0.007 | 5.46 | 5.461 |
| prime 10009 | half LP half basic | 0.7345 | 0.1430 | 3.235 | 2.7e-15 | 0.478 | 167.92 | 5.461 |
| prime 10009 | LP plus, basic minus | 0.7091 | 0.1579 | 3.687 | 2.8e-15 | 0.952 | 185.59 | 5.461 |
| prime 10009 | positive floor `n^(−1/4)` | 0.8938 | 0.0546 | 4.433 | 1.9e-15 | 0.215 | 67.35 | 5.461 |
| square 97 reverse | subfield exact | 1.0000 | 0 | 95.980 | 2.8e-14 | 0.723 | 95.98 | 88.921 |
| square 97 reverse | basic rows | 0.5102 | 0.2857 | 1.959 | 5.7e-14 | 85.119 | 312.82 | 88.921 |
| square 97 reverse | half subfield half basic | 0.7551 | 0.1310 | 25.944 | 1.1e-14 | 19.896 | 168.51 | 88.921 |

At primes the distance to every spread pair stays far below the bound: the dropped occupation terms absorb most of `4N(1−√π)`. The bound is a worst case, not an estimate of the orbit.

### 3.4 A linear-programming form with a dual reading (proof)

For `c ≥ 1` let `ϑ_σ(c)` be the value of the theta LP for `σ` with the extra constraints `F̂(k) ≤ c` for all `k ≠ 0` (a capped spectrum). The entry bound makes the cap `c = 1 + √p` vacuous: `ϑ_σ(1+√p) = ϑ_σ`.

**Proposition 3.8.** (i) The capped optimisers form a cone pair with `‖u′−v′‖² ≤ 2c + 3` (for `n ≥ 100`) and `π = ϑ_+(c)ϑ_-(c)/n`. Hence `‖z_N‖² ≤ 4(2c+3) + 8N(1 − √(ϑ_+(c)ϑ_-(c)/n))`, and (S⁻) holds along primes with

    (U)   ϑ_+(c_p)·ϑ_-(c_p) ≥ n·(1 − o(n^(−1/6)))   for some caps c_p = o(n^(1/6)).

(ii) Duality:

    ϑ_σ(c)/√n = min{ √n·mean(v) + (c/√n)·N₁(v) :  P_σ v = 0,  v(0) = 1 },      N₁(v) = Σ_{i≠0}(v(i))_-.

*Proof.* (i) `‖u′_bulk‖² ≤ (c/√n)·Σu′ ≤ c`, roots at most `(1+√p)/√n`, then Corollary 3.3. (ii) The capped LP is `max u(0)` over `u ≥ 0`, `P_{−σ}u = 0`, `Σu = √n`, `u(i) ≤ c/√n` off the root. Its LP dual has a free multiplier `q` for the subspace, a free `μ` for the mass and `ν ≥ 0` for the caps: minimise `μ√n + (c/√n)Σν` subject to `μ𝟙 + P_{−σ}q + ν ≥ e_0`. Writing `v = μ𝟙 + P_{−σ}q` (the general vector with `P_σv = 0`, mean `μ`) the best `ν` is `(v_bulk)_-`, and by homogeneity `v(0) = 1`. Both programmes are feasible and bounded. ∎

At `c = ∞` the dual forces `v ≥ 0` and (ii) is the product identity `ϑ_+ϑ_- = n`. (A throwaway solve of the dual programme at `p = 1009`, `c = 3, 4, 8` agreed with the primal values to `5·10⁻¹¹`.) For finite `c` it says: the capped value on one side is the best ratio on the *other* side when negative spectrum is allowed at the `ℓ¹` price `c/√n`. So (U) reads: a signed row on the opposite support that beats the optimal mean by a relative `n^(−1/6)` must carry negative spectral mass of at least about `n^(1/6)`, out of a total of about `√n`. With `c = 1 + √p` it is the statement that every signed row `v` gives the rigorous bound `ϑ_σ/√n ≤ [√n·mean(v) + ((1+√p)/√n)N₁(v)]/v(0)`, the `ℓ¹` form of the repair used by the delayed-window programme.

(U) is sufficient for (S⁻), not necessary: (S⁻) bounds an `ℓ²` norm, (U) a sup norm.

**Floating-point values** (`capped` program; HiGHS). `π = ϑ_+(c)ϑ_-(c)/n`.

| instance | n | cap c | `ϑ₊(c)/√n` | `ϑ₋(c)/√n` | `ϑ₊(c)/ϑ₊` | `ϑ₋(c)/ϑ₋` | π | `1−√π` | `n^(−1/6)` | `‖u′−v′‖²` | largest `F̂₊`, `F̂₋` off the root |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| prime 1009 | 504 | none | 0.9909 | 1.0091 | 1 | 1 | 1.0000 | 0 | 0.354 | 5.053 | 4.905, 5.131 |
| prime 1009 | 504 | 3 | 0.9582 | 0.9788 | 0.9670 | 0.9699 | 0.9379 | 0.0315 | 0.354 | 4.069 | 3, 3 |
| prime 1009 | 504 | 4 | 0.9866 | 1.0033 | 0.9956 | 0.9942 | 0.9899 | 0.0051 | 0.354 | 4.795 | 4, 4 |
| prime 1009 | 504 | 6 | 0.9909 | 1.0091 | 1 | 1 | 1.0000 | 0 | 0.354 | 5.053 | 4.905, 5.131 |
| prime 1013 | 506 | none | 0.9812 | 1.0192 | 1 | 1 | 1.0000 | 0 | 0.354 | 5.470 | 4.852, 7.206 |
| prime 1013 | 506 | 3 | 0.9595 | 0.9593 | 0.9779 | 0.9412 | 0.9205 | 0.0406 | 0.354 | 4.076 | 3, 3 |
| prime 1013 | 506 | 4 | 0.9771 | 0.9922 | 0.9958 | 0.9735 | 0.9695 | 0.0154 | 0.354 | 4.791 | 4, 4 |
| prime 1013 | 506 | 6 | 0.9812 | 1.0146 | 1 | 0.9955 | 0.9955 | 0.0022 | 0.354 | 5.303 | 4.852, 6 |
| prime 1013 | 506 | 8 | 0.9812 | 1.0192 | 1 | 1 | 1.0000 | 0 | 0.354 | 5.470 | 4.852, 7.206 |
| prime 4861 | 2430 | none | 1.0071 | 0.9929 | 1 | 1 | 1.0000 | 0 | 0.273 | 5.584 | 5.871, 7.561 |
| prime 4861 | 2430 | 3 | 0.9654 | 0.9511 | 0.9586 | 0.9578 | 0.9182 | 0.0418 | 0.273 | 4.205 | 3, 3 |
| prime 4861 | 2430 | 4 | 0.9982 | 0.9783 | 0.9911 | 0.9853 | 0.9765 | 0.0118 | 0.273 | 4.928 | 4, 4 |
| prime 4861 | 2430 | 6 | 1.0071 | 0.9918 | 1 | 0.9989 | 0.9989 | 5.6e-04 | 0.273 | 5.523 | 5.871, 6 |
| prime 4861 | 2430 | 8 | 1.0071 | 0.9929 | 1 | 1 | 1.0000 | 0 | 0.273 | 5.584 | 5.871, 7.561 |
| square 31 forward | 480 | none | 1.3693 | 0.7303 | 1 | 1 | 1.0000 | 0 | 0.357 | 31.303 | 30, 5.651 |
| square 31 forward | 480 | 4 | 1.0182 | 0.7303 | 0.7436 | 1 | 0.7436 | 0.1377 | 0.357 | 4.526 | 4, 4 |
| square 31 forward | 480 | 8 | 1.0739 | 0.7303 | 0.7843 | 1 | 0.7843 | 0.1144 | 0.357 | 6.248 | 8, 8 |
| square 31 forward | 480 | 16 | 1.1813 | 0.7303 | 0.8627 | 1 | 0.8627 | 0.0712 | 0.357 | 10.826 | 16, 5.779 |
| square 31 forward | 480 | 24 | 1.2887 | 0.7303 | 0.9412 | 1 | 0.9412 | 0.0299 | 0.357 | 20.847 | 24, 5.788 |
| square 47 forward | 1104 | none | 1.3844 | 0.7223 | 1 | 1 | 1.0000 | 0 | 0.311 | 47.502 | 46, 7.634 |
| square 47 forward | 1104 | 4 | 1.0055 | 0.7223 | 0.7263 | 1 | 0.7263 | 0.1478 | 0.311 | 4.555 | 4, 4 |
| square 47 forward | 1104 | 8 | 1.0493 | 0.7223 | 0.7579 | 1 | 0.7579 | 0.1294 | 0.311 | 5.972 | 8, 8 |
| square 47 forward | 1104 | 16 | 1.1199 | 0.7223 | 0.8089 | 1 | 0.8089 | 0.1006 | 0.311 | 8.523 | 16, 5.804 |
| square 47 forward | 1104 | 24 | 1.1904 | 0.7223 | 0.8599 | 1 | 0.8599 | 0.0727 | 0.311 | 14.737 | 24, 6.732 |
| square 71 forward | 2520 | none | 1.3944 | 0.7171 | 1 | 1 | 1.0000 | 0 | 0.271 | 71.489 | 70, 7.955 |
| square 71 forward | 2520 | 4 | 0.9943 | 0.7171 | 0.7130 | 1 | 0.7130 | 0.1556 | 0.271 | 4.626 | 4, 4 |
| square 71 forward | 2520 | 8 | 1.0363 | 0.7171 | 0.7432 | 1 | 0.7432 | 0.1379 | 0.271 | 6.292 | 8, 8 |
| square 71 forward | 2520 | 16 | 1.0825 | 0.7171 | 0.7763 | 1 | 0.7763 | 0.1189 | 0.271 | 7.890 | 16, 12.331 |
| square 71 forward | 2520 | 24 | 1.1287 | 0.7171 | 0.8095 | 1 | 0.8095 | 0.1003 | 0.271 | 11.555 | 24, 8.393 |

Readings (finite, double precision). At the three primes a cap at 8 is inactive, a cap at 6 costs at most 0.45% of the product, a cap at 4 at most 3.1%; the optimal spectra have maximum 4.9 to 7.6 in units where the mean is one. At the three square orders the minus (coclique) side is unaffected by every cap in the list, and the plus (clique) side satisfies

    ϑ_+(c) = c + (1 − c/(r−1))·ϑ^⊥,      ϑ^⊥/√n = 0.966523 (r = 31),  0.978766 (r = 47),  0.990103 (r = 71),

with the same `ϑ^⊥` to six digits at every cap `c ∈ {8, 12, 16, 24}` (and from `c = 5` on at `r = 31`). This is the value of the mixture `t·𝟙_{𝔽_r^×} + (1−t)F^⊥` with `t = c/(r−1)`, where `F^⊥` would be a feasible row of value `ϑ^⊥` whose spectrum vanishes on the subfield annihilator; I did not extract `F^⊥`. The capped product is then `π(c) = ρ + (1−ρ)·c/(r−1)` with `ρ = ϑ^⊥/(r−1) = 0.706, 0.707, 0.710`: a constant relative gap at every cap `c = o(r)`. So numerically the clique-side cone of a square order is a spread part of value close to `√n`, as at primes, plus the one subfield ray of value `√(2n)`.

## 4. What would force spread, and where the comparison families escape

### 4.1 Peaks of a cone element are near-eigenvectors (proof; field-general)

**Proposition 4.1.** Let `u ∈ 𝒞_σ` with `Σu = √n` (not necessarily optimal), `L ≥ 1`, and let `w = (u − L/√n)_+` on the bulk, `w(0) = 0`. Then

    ‖w‖² − ⟨w, σKw⟩  =  2‖P_{−σ}w‖² + ‖Jw‖²  ≤  (√L + u(0))·‖w‖,        ‖u_bulk‖² ≤ 3L + ‖w‖².

Consequently: if `⟨w,σKw⟩ ≤ (1−γ)‖w‖²` then `‖u_bulk‖² ≤ 3L + (√L + u(0))²/γ²`; and if `‖u_bulk‖² = M > 3L` then `⟨w,σKw⟩ ≥ (1 − (√L + u(0))/√(M − 3L))·‖w‖²`.

*Proof* (`σ = +`). `Ku = u − 𝟙/√n`. Write `u = u(0)e_0 + m + w` with `m = min(u, L/√n)` on the bulk. Pair `Ku` with `w`: `⟨w,u⟩ = ‖w‖² + (L/√n)‖w‖₁`, so `‖w‖² − ⟨w,Kw⟩ + (L−1)‖w‖₁/√n = ⟨w,Km⟩ + u(0)⟨w,Ke_0⟩ ≤ ‖w‖(‖m‖ + u(0))`, and `‖m‖² ≤ (L/√n)‖m‖₁ ≤ L`. The norm bound is `‖m + w‖² = ‖m‖² + 2(L/√n)‖w‖₁ + ‖w‖²`. ∎

In positions: with `Ŵ = w`, the Rayleigh quotient is `Σ_a σs(a)|W(a)|²/Σ_a|W(a)|²`. So if (S_σ) fails at the level `M ≍ n^(1/6)`, then for `L = εM` the peak vector of every optimal spectrum has `‖w‖² ≥ (1−3ε)M`, lives on at most `n/L` frequencies, and has `Σ_a 𝟙_{s(a)=−σ}|W(a)|² ≤ O(√ε)·Σ_a|W(a)|²`: a function with a sparse nonnegative spectrum living almost entirely on `{s = σ}`. Conversely a peak vector of squared norm `≳ n^(1/6)` is itself a failure. This is the zero-floor form, with exact scales, of the sector estimate in `research/square-order-control.md`.

*What this does not give.* The statement holds for every cone element, optimal or not, and feasible rows of large norm exist at primes: a clique `B` that is a geometric progression of length `ℓ` gives the Fejér row of squared norm about `2ℓ/3` (`research/square-order-control.md`), and `ℓ = ½log₂p − O(log log p)` occurs at every large prime by the usual count with the Weil bound (sketch, not written out); a multiplicative subgroup `Γ` of order `m` that is a Paley clique gives `F = 𝟙_Γ`, with `w ∝ 𝟙_{Γ^⊥}` of Rayleigh quotient `1 − 1/m`. A compression gap *uniform* over all sets of at most `n/L` frequencies and strong enough for (S) (`L/γ² = o(n^(1/6))`) would therefore exclude subgroup cliques of every order between `n^(1/6)` and `√n` (for such an order `m ≥ L` and `1/m < γ`). To my knowledge the only bound on such subgroups is the Hanson–Petridis one, `m(m−1) ≤ n` (this literature statement is from memory and was not checked beyond the abstract quoted below). So a proof of (S) cannot go through a uniform gap. It has to use that the element is *optimal*, and Proposition 4.1 does not see optimality.

### 4.2 The prime-field input that exists, and its scale (proof, given Hanson–Petridis)

Hanson and Petridis, *Refined estimates concerning sumsets contained in the roots of unity* ([arXiv:1905.09134](https://arxiv.org/abs/1905.09134)): the clique number `ω_p` of the Paley graph on `𝔽_p` is at most `√(p/2) + 1` (abstract, read today; the sharper `|B|(|B|−1) ≤ (p−1)/2` is their Corollary 1.5 as quoted by the round-219 audit, which I did not reopen).

**Proposition 4.2.** Let `p` be prime, `G` a feasible row for `σ` with `G ≥ 0` pointwise, and `c ∈ (1/√2, 1)`. Then `B_c = {a : G(a) ≥ c}` is a clique of the Cayley graph on `Q` with connection set `{s = σ}`, `|B_c| ≤ ω_p`, and

    Σ_{a≠1} G(a)²  ≤  Σ_{a≠1}G(a) − (1−c)·( Σ_{a≠1}G(a) − (ω_p − 1) )_+ .

*Proof.* `G` is positive definite with `G(1) = 1`, so for `a, b ∈ Q` the `3×3` matrix on `{1, a, b}` is positive semidefinite: `G(a⁻¹b) ≥ G(a)G(b) − √((1−G(a)²)(1−G(b)²)) ≥ 2c² − 1 > 0` on `B_c`. So `a⁻¹b` lies in the support, `s(b/a) = σ`, and `χ(a − b) = σ` for distinct `a, b ∈ B_c`: a Paley clique for `σ = +`, a coclique for `σ = −`, and the Paley graph is self-complementary. Off `B_c`, `G(1−G) ≥ (1−c)G`; on `B_c∖{1}`, `G ≤ 1`. ∎

So at a prime, Schur's bound `1 + Σ_{a≠1}G² ≤ ϑ_σ` improves by `0.29·(ϑ_σ − ω_p)` for a nonnegative optimal row, and a row that is its own Schur square (`G = 𝟙_Γ`) can be optimal only if `ϑ_σ ≤ ω_p ≤ √n + 1.1`. For a general optimal row `F` apply this to `G = F²`.

*Scale.* The correction is positive only when `ϑ_σ` exceeds `√n` by more than a constant. In the conjectured regime `ϑ_σ ∼ √n` it says nothing. Hanson–Petridis bounds the Schur-idempotent end at `√n`; (S) asks for `n^(1/6)`; the whole factor `n^(1/3)` between them is untouched.

*Where the comparison families escape it.* At `q = r²` the Hanson–Petridis bound is false: `𝔽_r` is a clique of size `r = √q`. The optimal clique-side row is the idempotent `𝟙_{𝔽_r^×}` with `Σ_{a≠1}G² = Σ_{a≠1}G = r − 2`. The Walsh reflection is not a Fourier multiplier of a sign pattern on a group; its cone is not closed under Schur products and its planted vector is a sparse eigenvector by construction, so neither the Schur square nor a clique bound applies to it.

### 4.3 Square orders: every optimal clique-side row carries the subfield (floating point)

`squares` subcommand, `q = r²`, forward side. `B = 𝔽_r^×`, `A` its annihilator, `|A| = (r+1)/2`.

- The basic dual row `δ_1 + 2·𝟙_{s=−1}/(r+1)` has spectrum zero exactly at the `k ≠ 0` with `λ_k = r`. If these were only `A∖{0}`, complementary slackness would force `F_+ = 𝟙_B`. They are not: the number of such `k` is `(r−1)/2` at `r = 5, 13, 29, 37, 53, 61` but 5, 9, 12, 21, 21, 29, 24, 45, 45, 57 at `r = 7, 11, 17, 19, 23, 31, 41, 43, 47, 59`. So that one certificate does not prove uniqueness. (The basic row is the average of the rank-one certificates of all line sections `ℓ ∩ Q`; these give nothing more.)
- Two linear programmes per order: `ϑ_+ = r − 1`, and the minimum of `Σ_{b∈B, b≠1}F(b)` over the optimal face equals `r − 2` to `1.1·10⁻⁸` at all sixteen orders `r ≤ 61`. So in double precision every optimal clique-side row equals 1 on `B`, hence `D_+² ≥ r − 2`, and with the coclique side (where the basic row attains the Cauchy–Schwarz minimum) `D_q² = r − 2 + (r−1)/(r+1)`: (S) fails for every optimal pair there, not only for the subfield row.
- More certificates (proof of the mechanism; floating-point evaluation). A coclique `C` of size `(r+1)/2 = ϑ_-` gives the optimal minus row `𝟙_C ⋆ 𝟙_{C⁻¹}/|C|`, so every optimal plus row has `F̂(k)·|Σ_{c∈C}k(c)|² = 0` for `k ≠ 0`. Such a coclique meets each coset of `B` once. The `cocliques` program enumerates all of them through the identity: 16 at `r = 7`, 48 at `r = 11`, 15 at `r = 13`, against 4, 6, 7 line sections. At `r = 7` and `11`, for each frequency with `λ_k = r` outside `A` some maximum coclique has `|Σ_{c∈C}k(c)| = 1.73` and `1.90`. So at `r = 7, 11` (and at `r = 5, 13, 29, 37, 53, 61` by the basic row alone) the optimal clique-side row is `𝟙_B` and nothing else, granted the floating-point evaluation of sums that are far from zero. I did not find the general construction.

### 4.4 Peaks of the computed fixed points (floating point)

`peaks` subcommand. `z_end` is the last iterate of a long zero-floor orbit (an approximate fixed point; residual in the table), `y = √n·z_end`. For each side (`u`: positive part, `v`: negative part) and each level `L` the peak vector `w = (· − L/√n)_+` of Proposition 4.1: number of coordinates, `‖w‖²`, and the Rayleigh quotient `⟨w,σKw⟩/‖w‖²`.

| instance | n | steps | residual | `‖z_end‖²` | max `y`, max `−y` (bulk) | `√(2 log n)` | entry cap | side | count, `‖w‖²`, quotient at L=4 | at L=6 | at L=8 |
|---|---:|---:|---:|---:|---|---:|---:|---|---|---|---|
| prime 1009 | 504 | 300000 | 4.4e-16 | 5.0530 | 4.90, 5.13 | 3.53 | 32.8 | u | 12, 0.0069, 0.241 | 0, 0, – | 0, 0, – |
| prime 1009 | 504 | 300000 | 4.4e-16 | 5.0530 | 4.90, 5.13 | 3.53 | 32.8 | v | 8, 0.0102, 0.073 | 0, 0, – | 0, 0, – |
| prime 10009 | 5004 | 300000 | 6.6e-08 | 5.4592 | 6.27, 6.01 | 4.13 | 101.0 | u | 172, 0.0184, 0.225 | 2, 3.0e-05, 0.020 | 0, 0, – |
| prime 10009 | 5004 | 300000 | 6.6e-08 | 5.4592 | 6.27, 6.01 | 4.13 | 101.0 | v | 184, 0.0186, 0.212 | 2, 8.5e-08, 0.019 | 0, 0, – |
| prime 100049 | 50024 | 37500 | 1.6e-06 | 5.6498 | 7.61, 7.43 | 4.65 | 317.3 | u | 1987, 0.0312, 0.237 | 80, 5.8e-04, 0.019 | 0, 0, – |
| prime 100049 | 50024 | 37500 | 1.6e-06 | 5.6498 | 7.61, 7.43 | 4.65 | 317.3 | v | 1972, 0.0293, 0.219 | 76, 3.9e-04, 0.016 | 0, 0, – |
| prime 1000033 | 500016 | 3750 | 5.2e-05 | 5.6446 | 7.81, 8.05 | 5.12 | 1001.0 | u | 19310, 0.0278, 0.224 | 556, 3.1e-04, 0.019 | 0, 0, – |
| prime 1000033 | 500016 | 3750 | 5.2e-05 | 5.6446 | 7.81, 8.05 | 5.12 | 1001.0 | v | 18982, 0.0280, 0.216 | 604, 3.8e-04, 0.014 | 2, 1.0e-08, -0.001 |
| square 31 reverse | 480 | 300000 | 7.7e-16 | 30.2732 | 3.62, 30.00 | 3.51 | 32.0 | u | 0, 0, – | 0, 0, – | 0, 0, – |
| square 31 reverse | 480 | 300000 | 7.7e-16 | 30.2732 | 3.62, 30.00 | 3.51 | 32.0 | v | 15, 21.1250, 0.902 | 15, 18.0000, 0.902 | 15, 15.1250, 0.902 |
| square 97 reverse | 4704 | 300000 | 6.7e-16 | 96.5376 | 7.36, 96.00 | 4.11 | 98.0 | u | 55, 0.0137, 0.156 | 4, 9.9e-04, 0.025 | 0, 0, – |
| square 97 reverse | 4704 | 300000 | 6.7e-16 | 96.5376 | 7.36, 96.00 | 4.11 | 98.0 | v | 48, 86.3673, 0.969 | 48, 82.6531, 0.969 | 48, 79.0204, 0.969 |
| square 313 reverse | 48984 | 37500 | 3.8e-15 | 312.5654 | 5.94, 312.00 | 4.65 | 314.0 | u | 620, 0.0048, 0.102 | 0, 0, – | 0, 0, – |
| square 313 reverse | 48984 | 37500 | 3.8e-15 | 312.5654 | 5.94, 312.00 | 4.65 | 314.0 | v | 156, 302.1146, 0.990 | 156, 298.2038, 0.990 | 156, 294.3185, 0.990 |

Readings. At the four primes the scaled limit has sup norm 5.1, 6.3, 7.6, 8.1, about `1.5·√(2 log n)`, against the entry cap `1 + √p`; the part above level 4 has squared norm at most 0.032, the part above 6 at most `6·10⁻⁴`, and nothing exceeds 8.1. The tails look sub-Gaussian. The peak vectors have Rayleigh quotient at most 0.24: they are not near-eigenvectors. At the reverse square orders the negative side is the subfield block, `y = −(r−1)` on `(r−1)/2` frequencies, with quotient 0.902, 0.969, 0.990, that is `1 − 1/(r−1) − r/n`, while the positive side looks like a prime. The inequality of Proposition 4.1 holds in every row (left side at most `0.23·√L·‖w‖`).

So the sample suggests a much stronger statement than (S), a sup bound `max_{k≠0}F̂_σ(k) = O(√(log n))` for the optimal rows. It implies (S) through `D_σ² ≤ max_{k≠0}F̂_σ(k)`. I have no proof of any sup bound below the entry cap.

### 4.5 A planted model: (S) fails exactly when a sparse cone element wins (floating point and heuristic)

*Model.* `K = Π_+ − Π_-` with `Π_-` the projection on `span{V} ⊕ H_-`, where `V` is the centred indicator of a block `A` of `N` coordinates containing the root and `H_± ` are Haar-random complementary subspaces of the orthogonal complement of `{𝟙, V}`. Then `K = Kᵀ`, `K𝟙 = 0`, `K² = I − J` and `v_A = (√n/N)𝟙_A ∈ 𝒞_-` with root value `α = √n/N`. For `α = √2` this is the situation of the reverse square orders and of the Walsh block, in a Haar background.

*Exact (proof).* Every `u ∈ 𝒞_+` of mean `1/√n` has `Σ_{i∈A}u(i) = 1/α`. So `κ ≥ α`, and an optimal `u*` has mass `1/α − 1/κ` on `A∖{0}`.

*Measured* (`planted` subcommand; 30000 steps; two seeds).

| n | block | α | seed | residual | `κ` (root of limit) | `‖z_end‖²` | `‖z_{4T}‖²` | `ρ_b` | block mean of y | block part of `‖z_end‖²` | max `−y` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4096 | 0 | 0 | 220 | 5.8e-06 | 0.9764 | 6.13 | 6.13 | 1.023 | – | – | 8.74 |
| 4096 | 0 | 0 | 221 | 4.2e-06 | 0.9858 | 6.13 | 6.14 | 1.013 | – | – | 8.62 |
| 4096 | 128 | 0.500 | 220 | 2.9e-06 | 0.9827 | 6.11 | 6.12 | 1.017 | -1.10 | 0.21 | 9.03 |
| 4096 | 128 | 0.500 | 221 | 5.5e-06 | 0.9959 | 6.14 | 6.16 | 1.003 | -1.22 | 0.24 | 8.47 |
| 4096 | 91 | 0.703 | 220 | 1.9e-06 | 0.9856 | 6.10 | 6.10 | 1.014 | -1.87 | 0.19 | 9.43 |
| 4096 | 91 | 0.703 | 221 | 1.1e-05 | 1.0030 | 6.16 | 6.18 | 0.997 | -2.24 | 0.24 | 8.68 |
| 4096 | 75 | 0.853 | 220 | 5.8e-06 | 0.9872 | 6.14 | 6.15 | 1.012 | -2.77 | 0.23 | 9.82 |
| 4096 | 75 | 0.853 | 221 | 2.9e-06 | 1.0115 | 6.20 | 6.21 | 0.989 | -3.69 | 0.37 | 10.10 |
| 4096 | 67 | 0.955 | 220 | 2.8e-06 | 0.9892 | 6.20 | 6.21 | 1.010 | -4.35 | 0.38 | 9.24 |
| 4096 | 67 | 0.955 | 221 | 2.4e-06 | 1.0189 | 6.29 | 6.28 | 0.982 | -5.12 | 0.53 | 10.33 |
| 4096 | 64 | 1.000 | 220 | 2.8e-14 | 1.0000 | 66.10 | 6.28 | 1.007 | -64.00 | 63.00 | 64.00 |
| 4096 | 64 | 1.000 | 221 | 3.8e-06 | 1.0228 | 6.36 | 6.32 | 0.979 | -6.21 | 0.69 | 10.77 |
| 4096 | 61 | 1.049 | 220 | 2.9e-14 | 1.0492 | 69.02 | 6.46 | 1.004 | -67.15 | 66.05 | 67.15 |
| 4096 | 61 | 1.049 | 221 | 2.8e-14 | 1.0492 | 69.08 | 6.47 | 0.977 | -67.15 | 66.05 | 67.15 |
| 4096 | 56 | 1.143 | 220 | 2.9e-14 | 1.1429 | 74.60 | 7.35 | 0.999 | -73.14 | 71.84 | 73.14 |
| 4096 | 56 | 1.143 | 221 | 2.9e-14 | 1.1429 | 74.67 | 7.13 | 0.973 | -73.14 | 71.84 | 73.14 |
| 4096 | 51 | 1.255 | 220 | 3.2e-14 | 1.2549 | 81.44 | 9.22 | 0.987 | -80.31 | 78.74 | 80.31 |
| 4096 | 51 | 1.255 | 221 | 3.2e-14 | 1.2549 | 81.52 | 8.79 | 0.964 | -80.31 | 78.74 | 80.31 |
| 4096 | 46 | 1.391 | 220 | 3.2e-14 | 1.3913 | 89.85 | 12.24 | 0.969 | -89.04 | 87.11 | 89.04 |
| 4096 | 46 | 1.391 | 221 | 3.3e-14 | 1.3913 | 89.90 | 11.43 | 0.949 | -89.04 | 87.11 | 89.04 |

The twenty rows at `n = 1024` are in the CSV and show the same pattern: `‖z_end‖²` between 5.8 and 6.1 below the transition and 35.8 to 45.3 above it, the transition between `α = 1.000` and `1.067` for one seed and between `1.067` and `1.143` for the other.

The largest reflection defect is `5·10⁻¹³`; the exact mass identity above holds to better than `10⁻⁵` (the size of the orbit's residual) in every row.

Readings.

- Without a block the limit has `‖z‖² ≈ 5.9 to 6.1` and `κ` within 3% of one: the Haar background has diffuse value one, like the primes in the sample.
- While `α` is below the diffuse value of the instance, the limit keeps `‖z‖² ≈ 6`; the block is only shifted (block mean of `y` from −1 to −6). As soon as `α` exceeds it, `κ = α` exactly, `y = −α√n` on the whole block, and `‖z_end‖²` is `α√n` plus 0.8 to 2.1: 66 to 90 at `n = 4096`, against 6.1 to 6.4 just below. The transition is first order. It occurs between `α = 0.955` and `1.000` for one seed and between `1.000` and `1.049` for the other.
- The energy at `4T` hardly notices: 6.3 to 6.5 at `α = 1.0 to 1.05` and 11 to 12 at `α = 1.39` (`n = 4096`), growing like `(α − κ_diffuse)²T²/(α√n)` as Theorem 4.1 of the 219 report predicts.

*Heuristic (not a proof).* Below the transition the block coordinates behave like `y = ξ − β`, `ξ` distributed as a generic coordinate (`E ξ_+ = 1`), with `β` fixed by the exact mass identity, `E(ξ − β)_+ = 1 − α/κ`. For Gaussian `ξ` of variance 6.1 and `α/κ = 0.71` this gives `β ≈ 2.0`; measured 1.87 and 2.24. The block then contributes `(β² + 6)/(α√n) → 0` to `‖z*‖²`. So a sparse cone element below the diffuse value is harmless, whatever its sparsity.

*What this says about (S).*

1. (S) is a statement about who wins the linear programme. A sparse element (norm² `≈ α√n`) that exceeds the diffuse value by a relative `ε > 0`, however small, makes the optimal pair peaky. The Fejér bound then loses everything, although the orbit at `4T` has energy `O(1 + ε²n^(1/6))`.
2. (S⁻) survives such a win when `ε = o(n^(−1/6))`, and by the growth law above the tail itself survives for every `ε = o(1)`. So `(S) ⟹ (S⁻) ⟹ (c) at 4T ⟹ tail`, and in this model each implication is strict. Remark 3.7 is the tool for the last gap: a pair that ignores the block has negative mass `≈ ε` on it and pays `Y_t^-·ε`, which is small as long as the orbit has not moved far on the block.
3. For primes: Hanson–Petridis gives `α ≤ 1 + O(n^(−1/2))` for clique subgroups, so they are sub-critical or critical if the diffuse value is one. It does not exclude a clique subgroup of order between the diffuse value and `√n` at a prime where that value is below `√n`; the LP values at 1009 and 1013 are `0.991√n` and `0.981√n`. Such a subgroup would have to be the exact optimiser to matter, and none is expected to exist. But no theorem I know excludes it, so (S) for *all* primes asks for more than (S⁻) does.

## 5. The two autoconvolution deficits and the weaker criteria

**Which deficit is uncontrolled.** Both, at the same scale, and they are independent (Section 3.1). `‖v‖² = κ_p·Def_-`, `‖u‖² = κ_p⁻¹·Def_+` with `Def_∓ = √n − Σ_{k≠0}u*(k)(v∗v)(k)` and its mirror. In positions the identity is Parseval for the disjoint supports of `F_+` and `F_-²`: `(ϑ_+ − 1)·Σ_aF_-(a)² = Σ_{k≠0}(1 − F̂_+(k))·\widehat{F_-²}(k)`. Proved: each deficit is at most `√n` (the Schur square, `‖F_σ‖² ≤ ϑ_σ`) and at least a constant (Cauchy–Schwarz on the support). Needed: `o(n^(1/6))` (for (S)). Measured in rounds 218 and 219: 3.5 to 3.9. Proposition 4.2 moves the upper end only when `ϑ_σ > ω_p`.

**Are the weaker criteria easier?** Theorem 3.2 puts all three in one family: the pair is exact (`λ = ∞`), or on the central path (`π = 1/W′`), or arbitrary with `π ≥ 1 − o(n^(−1/6))`. The required norm is the same, `o(n^(1/6))`.

- They are strictly weaker statements than (S) in the planted model (Section 4.5), and (S⁻) is the weakest of the three.
- They are not easier to *prove* by a construction: a cone pair with `π ≥ 1 − o(n^(−1/6))` certifies `ϑ_+ϑ_- ≥ n(1 − o(n^(−1/6)))` from spread rows, and the best explicit pair known (the basic rows) has `π → 1/2`. I found no operation on rows that lowers the norm at a relative cost below `n^(−1/6)` in the value. The capped programmes of Section 3.4 measure exactly this trade-off: free at the three primes from `c = 8` on, and unfavourable at square orders at every cap.
- The positive-floor form has one advantage: uniqueness. Its fixed point exists and is unique for every prime, so the statement "`‖z*_τ‖² = o(n^(1/6))` at some `τ_p = o(n^(−1/6))`" has no minimisation over a face. Measured values:

`profile` program: positive-floor orbit run 60000 steps at `τ = n^(−e)`; all residuals are below `4·10⁻¹⁵`, so the last iterate is the fixed point to rounding. The pair is `u′ = A_+/√W`, `v′ = A_-/√W`, with `π = 1/W`.

| instance | n | T | e | τ | `‖z*_τ‖²` | `1−√π` | `‖u′−v′‖² + 16T(1−√π)` | `‖z_{4T}⁰‖²` | max `|y|` (bulk) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prime 1009 | 504 | 8 | 0 | 1.0000 | 3.821 | 0.2925 | 39.36 | 5.019 | 3.83 |
| prime 1009 | 504 | 8 | 0.083 | 0.5954 | 4.017 | 0.2080 | 29.14 | 5.019 | 4.12 |
| prime 1009 | 504 | 8 | 0.167 | 0.3545 | 4.222 | 0.1405 | 21.11 | 5.019 | 4.42 |
| prime 1009 | 504 | 8 | 0.250 | 0.2111 | 4.421 | 0.0911 | 15.32 | 5.019 | 4.67 |
| prime 1009 | 504 | 8 | 0.333 | 0.1257 | 4.592 | 0.0574 | 11.42 | 5.019 | 4.80 |
| prime 1009 | 504 | 8 | 0.500 | 0.0445 | 4.831 | 0.0215 | 7.38 | 5.019 | 4.91 |
| prime 10009 | 5004 | 18 | 0 | 1.0000 | 4.221 | 0.2929 | 86.45 | 5.463 | 4.72 |
| prime 10009 | 5004 | 18 | 0.083 | 0.4917 | 4.476 | 0.1812 | 55.19 | 5.463 | 5.28 |
| prime 10009 | 5004 | 18 | 0.167 | 0.2418 | 4.736 | 0.1026 | 33.36 | 5.463 | 5.61 |
| prime 10009 | 5004 | 18 | 0.250 | 0.1189 | 4.960 | 0.0546 | 20.16 | 5.463 | 5.73 |
| prime 10009 | 5004 | 18 | 0.333 | 0.0585 | 5.136 | 0.0280 | 12.92 | 5.463 | 5.77 |
| prime 10009 | 5004 | 18 | 0.500 | 0.0141 | 5.346 | 0.0070 | 7.29 | 5.463 | 6.13 |
| prime 100049 | 50024 | 37 | 0 | 1.0000 | 4.354 | 0.2929 | 175.57 | 5.650 | 4.96 |
| prime 100049 | 50024 | 37 | 0.083 | 0.4059 | 4.681 | 0.1566 | 96.04 | 5.650 | 5.79 |
| prime 100049 | 50024 | 37 | 0.167 | 0.1647 | 5.016 | 0.0734 | 47.77 | 5.650 | 6.72 |
| prime 100049 | 50024 | 37 | 0.250 | 0.0669 | 5.278 | 0.0318 | 23.80 | 5.650 | 7.26 |
| prime 100049 | 50024 | 37 | 0.333 | 0.0271 | 5.449 | 0.0133 | 13.18 | 5.650 | 7.54 |
| prime 100049 | 50024 | 37 | 0.500 | 0.0045 | 5.599 | 0.0022 | 6.89 | 5.650 | 7.67 |
| square 31 reverse | 480 | 8 | 0 | 1.0000 | 4.545 | 0.2925 | 39.72 | 8.651 | 8.23 |
| square 31 reverse | 480 | 8 | 0.083 | 0.5978 | 7.128 | 0.2086 | 31.16 | 8.651 | 13.07 |
| square 31 reverse | 480 | 8 | 0.167 | 0.3574 | 11.844 | 0.1414 | 26.84 | 8.651 | 18.26 |
| square 31 reverse | 480 | 8 | 0.250 | 0.2136 | 16.982 | 0.0921 | 25.79 | 8.651 | 22.34 |
| square 31 reverse | 480 | 8 | 0.333 | 0.1277 | 21.283 | 0.0582 | 26.33 | 8.651 | 25.17 |
| square 31 reverse | 480 | 8 | 0.500 | 0.0456 | 26.523 | 0.0220 | 28.19 | 8.651 | 28.18 |
| square 97 reverse | 4704 | 17 | 0 | 1.0000 | 5.554 | 0.2929 | 82.43 | 12.478 | 15.68 |
| square 97 reverse | 4704 | 17 | 0.083 | 0.4943 | 21.169 | 0.1819 | 63.65 | 12.478 | 43.83 |
| square 97 reverse | 4704 | 17 | 0.167 | 0.2443 | 46.827 | 0.1035 | 65.79 | 12.478 | 66.81 |
| square 97 reverse | 4704 | 17 | 0.250 | 0.1207 | 67.745 | 0.0554 | 75.52 | 12.478 | 80.58 |
| square 97 reverse | 4704 | 17 | 0.333 | 0.0597 | 80.931 | 0.0286 | 84.14 | 12.478 | 88.11 |
| square 97 reverse | 4704 | 17 | 0.500 | 0.0146 | 92.154 | 0.0072 | 92.79 | 12.478 | 94.02 |
| square 313 reverse | 48984 | 37 | 0 | 1.0000 | 5.997 | 0.2929 | 176.39 | 16.627 | 27.55 |
| square 313 reverse | 48984 | 37 | 0.083 | 0.4066 | 82.683 | 0.1568 | 151.62 | 16.627 | 159.80 |
| square 313 reverse | 48984 | 37 | 0.167 | 0.1653 | 188.790 | 0.0736 | 205.60 | 16.627 | 242.61 |
| square 313 reverse | 48984 | 37 | 0.250 | 0.0672 | 255.415 | 0.0320 | 258.27 | 16.627 | 282.27 |
| square 313 reverse | 48984 | 37 | 0.333 | 0.0273 | 287.821 | 0.0134 | 288.09 | 16.627 | 299.63 |
| square 313 reverse | 48984 | 37 | 0.500 | 0.0045 | 307.957 | 0.0023 | 307.90 | 16.627 | 309.93 |

Readings. At the three primes `‖z*_τ‖²` rises slowly as the floor falls, from 3.8 to 4.4 at `τ = 1` up to 4.8 to 5.6 at `τ = n^(−1/2)`, towards the zero-floor values 5.05 to 5.65, and the sup norm of `y` stays below 7.7. The last-but-two column is an upper bound for `𝓔_p(16T) ≥ 𝓔_p(8T)`; at primes its least value over the six floors is 6.9 to 7.4. At the reverse square orders `‖z*_τ‖²` is 4.5 to 6.0 at `τ = 1`, but 11.8, 46.8, 188.8 at `τ = n^(−1/6)` and 26.5, 92.2, 308.0 at `τ = n^(−1/2)` (`r = 31, 97, 313`): the subfield block is on the central path at every floor below about `n^(−1/12)`, and the least value of the bound column is 25.8, 63.7, 151.6. So the positive-floor criterion separates the families in the same way as (S), and is neither easier nor harder to meet in this sample; what it gains is uniqueness.

**Is the obstacle present on the comparison families?** Yes, for every variant. Walsh: Corollary 3.6 (proof). Reverse squares: the same under the measured premise `ρ_b → 1`; in addition the capped product stays at a constant relative gap for all caps `c = o(r)` (Section 3.4, floating point), every optimal clique-side row carries the subfield (Section 4.3, floating point), and the positive-floor fixed point is already large at `τ = n^(−1/6)` (table above).

## 6. The least open estimate

    (S⁻)   𝓔_p(8T) := min over cone pairs of [ ‖u′−v′‖² + 8T·(1 − √(u′(0)v′(0))) ]  =  o(n^(1/6)).

- *Implies* (proof): `‖z_{4T}⁰‖² = o(√T)`, forms (a) and (c), (Z), and through D2 the tail `cand:delayed-window-negative-tail`.
- *Implied by* (proofs): (S); a positive-floor fixed point with `‖z*_τ‖² = o(n^(1/6))` at some `τ = o(n^(−1/6))`; (U).
- *Known bounds* (proofs): `𝓔_p(8T) ≤ min(D_p², 2 + (2.35 + o(1))T) = O(n^(1/3))` (optimal pair; basic pair); `𝓔_p(8T) ≥ ‖z_{4T}⁰‖²/4`. So the gap is `n^(1/6)`, the `√T` of the dynamic form, and no longer the `n^(1/3)` of (S).
- *Exact scale*: on the Walsh family `𝓔(8T) ≥ (0.485 − o(1))n^(1/6)` (proof).
- *Measured at primes*: `𝓔_p(8T) ≤ D_p² ≈ 5.0 to 5.7`.
- *Not known*: whether (S⁻) is necessary for the tail. In the planted model it is not (heuristic).

The prime-specific input (S⁻) needs is: **no sparse cone element exceeds the spread part of the cone by more than a relative `n^(−1/6)`**, in the form (U) or any other. Hanson–Petridis is the rank-one, idempotent case of such a statement at the precision `n^(−1/2)`, but relative to `√n`, not to the unknown spread value. A proof of (S⁻) would need either that spread value (which is the theta problem with a rate) or a direct comparison of capped and uncapped programmes that does not pass through the value.

## 7. Scope, limits and source errors

- **Errors found in the sources.** None that affects an equation. Section E of the audit holds as written. The approximate-pair variant of the 219 report (and its restatement in the mission) is correct but not sharp: gap `o(n^(−1/2))` can be replaced by `o(n^(−1/6))` (Corollary 3.3). "At square orders the same quantity is about `√(2n)`" can be made precise: `D_q² = r − 2 + (r−1)/(r+1)` in double precision at `r ≤ 61` (Section 4.3), just below `√(2n)`.
- **Proved here (agent-checked only):** the recheck of Section E and (2.1), (2.2); the quantitative form of E.1; Section 3.1; Theorem 3.2; Corollaries 3.3 to 3.6; Remark 3.7; Proposition 3.8; Proposition 4.1; Proposition 4.2 (given the Hanson–Petridis bound); the mass identity of Section 4.5.
- **Floating-point diagnostics:** every table. HiGHS linear programmes are not certificates; "the minimum over the optimal face equals `r − 2`" is a solver statement at tolerance `10⁻⁸`.
- **Heuristic:** the block-shift law and the three numbered conclusions of Section 4.5; the reading of the capped values as "diffuse part plus one ray".
- **Not done.** No proof of (S), (S⁻) or (U) for any infinite set of primes. No prime at which any of them fails. No proof that every optimal clique-side row at a square order carries the subfield. The literature statements about subgroup cliques in Section 4.1 are from memory. No computation above `p = 1000033`. The census of structured primes belongs to the other lane and was not read.

## Commands, exit statuses and hashes

From the repository root; each command exited 0.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-checks.py sectionE --primes 1009 1013 10009 10037 100049 100069 1000033 --out research/paley-220-pair-spread-proof-sectionE.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-checks.py pairs --primes 1009 1013 4861 10009 --squares 31 97 --out research/paley-220-pair-spread-proof-pairs.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-checks.py planted --sizes 1024 4096 --alphas 0 0.5 0.7 0.85 0.95 1.0 1.05 1.15 1.25 1.4 --seeds 220 221 --steps 30000 --out research/paley-220-pair-spread-proof-planted.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-checks.py squares --squares 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 --lp-max-n 2000 --out research/paley-220-pair-spread-proof-squares.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-checks.py peaks --primes 1009 10009 100049 1000033 --squares 31 97 313 --levels 4 6 8 --steps 300000 --out research/paley-220-pair-spread-proof-peaks.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-capped.py --primes 1009 1013 4861 --squares 31 47 71 --caps 3 4 5 6 8 12 16 24 --out research/paley-220-pair-spread-proof-capped.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-profile.py --primes 1009 10009 100049 --squares 31 97 313 --steps 60000 --out research/paley-220-pair-spread-proof-profile.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-cocliques.py --squares 7 11 13 --out research/paley-220-pair-spread-proof-cocliques.csv
```

Run times on this machine, one process each (at most three at a time), below 1 GB each: `sectionE` about 5 min, `pairs` a few minutes, `planted` about 9 min of CPU, `squares` under 1 min, `peaks` about 6 min, `capped` about 3 min, `profile` about 16 min of CPU, `cocliques` seconds. The `seconds` columns vary between runs; the other columns are deterministic on one machine (the `planted` rows depend on the NumPy generator and LAPACK through the seeds). `checks.py` imports nothing from the repository; the other three programs load it.

Not part of the evidence: an earlier `capped` run that included `p = 10009` and `q = 97²` was stopped by me because one LP took minutes, and its partial files were deleted; the run listed above replaced it. A few inline scripts were used to look at the frequencies with `λ_k = r`, to test the dual formula of Proposition 3.8 and to format tables; what the report uses from them was then moved into the `squares` subcommand and the `cocliques` program, except the dual check quoted in Section 3.4. Twice a short inline script (seconds) ran while three jobs were running. I saw the names of the census lane's files in a directory listing and did not open any of them.

| file | SHA-256 |
|---|---|
| `research/paley-220-pair-spread-proof-capped.py` | `65203bad6356c5639c24ab8aa4107998479ae8aa196b9a13b94bb487ed663f48` |
| `research/paley-220-pair-spread-proof-checks.py` | `75d19283942b16855c71a00add37451abc9ed7b9d977f0e26598d644fedccc7f` |
| `research/paley-220-pair-spread-proof-cocliques.py` | `0b40653ae1f9c3eaaf7922b30cb5f5fb1ff26ffa6daa61c94388667471079760` |
| `research/paley-220-pair-spread-proof-profile.py` | `106555bcbd81b7155d0e5646c6a489c3e5cac32132d4d8d4ddf86100d05a8094` |
| `research/paley-220-pair-spread-proof-capped.csv` | `707ecf5379e69c225dd4047828661909bf4dcd7ae1721ceb805604f395a0648a` |
| `research/paley-220-pair-spread-proof-cocliques.csv` | `e78ef0c601362a196f1595a506be0de1b2c1a931a9fb85b797ec6623facc6e41` |
| `research/paley-220-pair-spread-proof-pairs.csv` | `fb189796096266f05bc24246453d86ab72c9c54929c0fbb0b69634bb7af56386` |
| `research/paley-220-pair-spread-proof-peaks.csv` | `389f788b16b81c2083e1126f066327fb6b314673ecacc805b2f210f7f0e6383a` |
| `research/paley-220-pair-spread-proof-planted.csv` | `859ad7a5e773b72d660c6f1968fe012aa5f8d6b91616947e63c2e7b9dcf077aa` |
| `research/paley-220-pair-spread-proof-profile.csv` | `464dbcc4e0566f96053d785124c2c7070ef86f620f747fa8a23735a8e4a39d11` |
| `research/paley-220-pair-spread-proof-sectionE.csv` | `5aaa1bd95d1ccb43fe885d5b4d776fa3194a7d73f833d81616c082ba9742fd8c` |
| `research/paley-220-pair-spread-proof-squares.csv` | `cddd699b673a7a26d09eb0b6794c175ab6ea194808c24410562aed88190bb7b4` |

## Verdict

**Inconclusive.** An agent assessment; not acceptance, not certification.

**Exact statements established** (proofs checked only by me). Items 1 to 3 hold for every real symmetric `K` with `K𝟙 = 0`, `K² = I − J`; items 4 and 5 are for primes `p ≡ 1 mod 4` with the round's window.

1. *Distance identity* (Theorem 3.2). For `u′ ∈ ran(J+P_+)`, `v′ ∈ ran(J+P_-)` of mean `1/√n`: `‖z_{t+1} − z′‖² = ‖z_t − z′‖² − ‖δ_t‖² − 2(g_t−1)² + 2(W−1) − 2[⟨A_{+,t},v′⟩ + ⟨A_{-,t},u′⟩ − 2]`. For cone pairs, `‖z_N − z′‖² ≤ ‖z′‖² + N[2(W−1) + 4(1−√π)]` with `π = u′(0)v′(0) = ϑ_{u′}ϑ_{v′}/n`.
2. *Sufficient condition at the right scale* (Corollaries 3.3, 3.4, Proposition 3.8). `‖z_{4T}⁰‖² ≤ 4𝓔_p(8T)` and `S_p(η) ≤ 4n𝓔_p(8T)`, where `𝓔_p(λ)` is the minimum over cone pairs of `‖u′−v′‖² + λ(1−√π)`. So forms (a), (c), (Z) and the tail hold along every sequence of primes with (S⁻): `𝓔_p(8T) = o(n^(1/6))`. (S⁻) follows from (S), from a positive-floor fixed point with `‖z*_τ‖² = o(n^(1/6))` at some `τ = o(n^(−1/6))`, and from (U): `ϑ_+(c)ϑ_-(c) ≥ n(1 − o(n^(−1/6)))` at some cap `c = o(n^(1/6))` on the spectra.
3. *Rates and sharpness* (Corollaries 3.5, 3.6). With a fixed point of norm `D`: `|κ_pρ_N − 1| ≤ 2D√(D²+1)/N`. On the Walsh family every cone pair has `‖u′−v′‖² + 8T(1−√π) ≥ (0.485 − o(1))n^(1/6)`.
4. *Section E* (Section 2). `⟨R_+,v⟩ = g√n`; `Σ_i(E_i−U_i−η)_+² ≥ (n/(1+√p))(κ_pm − g − η)_+²`; `|m − ρ_b| ≤ 11/√T`.
5. *What the prime field gives* (Proposition 4.2, given Hanson–Petridis). For a nonnegative feasible row `G` and `c ∈ (1/√2, 1)`: `Σ_{a≠1}G² ≤ Σ_{a≠1}G − (1−c)(Σ_{a≠1}G − ω_p + 1)_+`.

None of these proves (S) or (S⁻) for an infinite set of primes, and none gives a prime at which either fails. `cand:optimal-pair-spread` stays open at all primes; so do `cand:delayed-window-negative-tail` and the theta limit.

**Section E of the audit.** Holds as written: the credited tail implies `limsup κ_pρ_b ≤ 1`. I found no error. Step 2 can be done without the R8 mass bound, with the rate `|m − ρ_b| ≤ 11/√T`.

**Least open estimate.** (S⁻): a cone pair with `‖u′−v′‖² + 8T·(1 − √(ϑ_{u′}ϑ_{v′}/n)) = o(n^(1/6))`. Proved range for the left side: between `‖z_{4T}⁰‖²/4` and `min(D_p², 2 + (2.35+o(1))T)`. So the gap is `n^(1/6)` (for (S) it was `n^(1/3)`), and the scale is exact: at least `(0.485 − o(1))n^(1/6)` on the Walsh family. Both autoconvolution deficits remain uncontrolled, each between a constant and `√n`, independently of each other. The approximate-pair and positive-floor criteria are the same statement at different points of one family and are weaker than (S), but I see no construction that makes them easier; the obstacle is present on both comparison families for each of them (proof for Walsh; for reverse squares under the measured premise `ρ_b → 1`, plus floating-point evidence).

**Which input, and where the families escape.** No prime-specific input enters any statement above that reaches `n^(1/6)`. The only one I could bring to bear, Hanson–Petridis, excludes at primes the mechanism of the square orders (an optimal row that is its own Schur square, value above `√n`), and says nothing below `√n`. Square orders escape because that bound is false in `𝔽_{r²}`: the subfield ray wins the linear programme by the factor `√2` over a spread part of value close to `√n`, and in double precision every optimal clique-side row equals 1 on `𝔽_r^×` (`r ≤ 61`). The Walsh block is a sparse eigenvector planted with root value `√2` over a diffuse level one. In a Haar model the squared norm of the optimal pair jumps from about 6 to `α√n` exactly when a planted sparse cone element of root value `α` passes the diffuse value. So what (S) needs at primes is that no sparse cone element wins the programme at all, and what (S⁻) needs is that none wins by more than a relative `n^(−1/6)`.

**One deciding test.** The uncapping comparison (U): prove, or refute on a cofinal family, that capping both optimal spectra at a height `c_p = o(n^(1/6))` costs at most a relative `o(n^(−1/6))` in the product `ϑ_+ϑ_-`. In dual form: every signed row `v` in the opposite subspace with `v(0) = 1` has `√n·mean(v) + (c_p/√n)·Σ_{i≠0}(v(i))_- ≥ (1 − o(n^(−1/6)))·√n/ϑ_{−σ}`. A proof gives (S⁻) and, with D2, the first estimate. As a computation: the capped product at `c = 8` and the largest entry of an optimal spectrum, for every eligible prime in the census range and at the structured primes. In my sample (1009, 1013, 4861) the cap 8 is free and the largest entry is at most 7.6; at 10⁴ to 10⁶ the orbit limits have largest entry 6.3 to 8.1. A family on which the capped product stays below `1 − ε·n^(−1/6)` for all caps `o(n^(1/6))` would show a sparse cone element winning; the next quantities there are `𝓔_p(8T)` itself (a convex programme) and then `κ_pρ_b`, since a value of `κ_pρ_b` above `1 + ε` refutes the tail by Section E.

## Frozen file: research/gpt-optimal-pair-spread-census-220.md

# Round 220 · optimal-pair spread census

This research-worker report studies `cand:optimal-pair-spread` (S). The quantity is the least squared norm \(D_p^2=\min\sum_{a\ne1}(F_+(a)^2+F_-(a)^2)\) over even theta-optimal pairs at prime orders \(p\equiv1\pmod4\). The proposed estimate is \(D_p^2=o(n^{1/6})\) for \(n=(p-1)/2\). Round 219 gives its implication for the delayed negative tail, and a necessary root-product test for the zero-floor hinge. The ordinary target is \(\vartheta(\bar H)/\sqrt n\to1\). All optimizer values, gaps, orbit statistics and maxima here use floating point. Coverage of every eligible prime in a finite interval establishes no maximum beyond the interval.

## Complete census through 25,000

All **1,372 eligible primes** were solved on both sides, ending at 24,989. Of these, 675 are 1 mod 8 and 697 are 5 mod 8. The minimum came from a numerically unique face at 1,370 primes and from the general face minimization at 29 and 97. The [per-prime table](paley-220-pair-spread-census-rows.csv) gives both theta values, gaps, minima, both convolution deficits, root means and hinges. The [rankings and bins](paley-220-pair-spread-census-summary.txt) retain additional digits and the lower outliers.

| Quantity | Maximum through 25,000, with prime | Next four highest, value (prime) | Minimum, with prime |
|---|---:|---|---:|
| \(D_p^2\) | **6.02841823 (1,213)** | 5.78161721 (97), 5.76477520 (2,081), 5.75302141 (13,649), 5.75099964 (2,293) | 1.00000000 (5) |
| \(\kappa_p\) | **1.41421356 (5)** | 1.22474487 (13), 1.20710678 (17), 1.12839631 (37), 1.12779768 (29) | 0.97734320 (317) |
| \(\rho_b\) | **1.02018351 (317)** | 1.01934816 (457), 1.01815861 (4,493), 1.01753246 (733), 1.01742860 (353) | 0.75714095 (5) |
| \(\kappa_p\rho_b\) | **1.11136891 (13)** | 1.07870514 (53), 1.07075900 (5), 1.06698685 (29), 1.05218239 (17) | 0.98869842 (613) |

The largest minus deficit is **4.72712853 at 97** and the largest plus deficit **4.16573147 at 1,213**. The largest \(4T\) energy is **5.77147841 at 5,237**. The normalized hinges attain their maxima **1.73288356 at 137** for \(\eta=.005\) and **0.78898447 at 53** for \(\eta=.1\). In particular the prime maximizing energy at the finite window differs from the one maximizing the optimal-pair norm.

| Prime interval | Count | Largest \(D_p^2\) (prime) | Largest \(\kappa\) (prime) | Largest \(\rho_b\) (prime) | Observed product interval | Prime at upper end | RMS product error |
|---|---:|---:|---:|---:|---:|---:|---:|
| [5, 64) | 8 | 4.154674 (53) | 1.414214 (5) | 0.992957 (41) | 0.992957–1.111369 | 13 | 0.06447 |
| [64, 256) | 16 | 5.781617 (97) | 1.124130 (101) | 1.015561 (173) | 0.998707–1.045957 | 137 | 0.02126 |
| [256, 1,024) | 59 | 5.684005 (733) | 1.085294 (281) | 1.020184 (317) | 0.988698–1.019576 | 281 | 0.007081 |
| [1,024, 4,096) | 193 | 6.028418 (1,213) | 1.032337 (1,453) | 1.017048 (3,517) | 0.993956–1.007719 | 1,297 | 0.002150 |
| [4,096, 8,192) | 233 | 5.748447 (5,237) | 1.017282 (4,969) | 1.018159 (4,493) | 0.997637–1.002430 | 4,937 | 0.000809 |
| [8,192, 16,384) | 432 | 5.753021 (13,649) | 1.017176 (8,689) | 1.011074 (10,601) | 0.998413–1.001558 | 9,677 | 0.000445 |
| [16,384, 25,000] | 431 | 5.729412 (22,769) | 1.010907 (16,981) | 1.009932 (18,713) | 0.999186–1.000861 | 17,477 | 0.000271 |

For the last five bins, a descriptive unweighted log–log fit against each bin's geometric mean prime gives slope **−0.923** for the RMS of \(\kappa\rho_b-1\) and **−0.885** for its largest absolute value. The empirical radius falls from 0.0195764 to 0.00086083. The median \(D_p^2\) **increases** from 5.060 to 5.577 across these bins while the maximum of \(D_p^2/n^{1/6}\) falls from 2.309 to 1.261. This distinguishes small upward drift towards the observed band from sustained growth at the critical scale. The slopes describe these bins only.

On the full census the largest relative complementary gap in magnitude is \(3.475\times10^{-14}\), at 24,317 (absolute product discrepancy \(4.225\times10^{-10}\)). The largest fixed-point residual is \(3.049\times10^{-13}\) at 24,809. The two direct Schur deficits agree with the squared-norm formulas within \(2.465\times10^{-13}\), and the smallest retained multiplier in a strict basis is \(5.61\times10^{-9}\). Exact coverage here refers to prime enumeration. No LP certificate is claimed.

## Measurement

On \(Q=\langle g^2\rangle\), \(s_j=\chi(1-g^{2j})\). In each sign's LP the inverse-pair variable \(x_j\) is the total position mass on \(\{j,-j\}\), with one copy at the self-inverse index. The LP maximizes \(1+\sum x_j\) subject to \(1+\sum_j\cos(2\pi kj/n)x_j\ge0\) for \(1\le k\le n/2\), with free variables only where \(s_j=\sigma\). The root inequality is automatic at an optimum because the delta row attains one. The positive LP gives \(\vartheta_+=\vartheta(\bar H)\), the negative LP gives \(\vartheta_-=\vartheta(H)\), and \(\kappa=\vartheta_-/\sqrt n\).

The solver uses the order of the zero-floor coordinates to guess a basis. A parametric simplex path, with perturbations of both the right hand side and the cost, repairs it. It then assembles and solves **both** sign-specific Fourier systems on the complementary active sets with fresh LU factorizations. For each sign it computes the multipliers by a transpose solve and checks their signs, the least spectral slack, the equations on the active rows and the difference between the primal and dual objectives. If the square active matrix is invertible and all its multipliers are strictly positive, every optimizer must satisfy those same active equations. This gives a singleton face in exact arithmetic and determines the minimum without a QP. The CSV reports the numerical test as `LP-unique`, together with the smallest computed multiplier, the basis error and both product gaps \(\vartheta_+\vartheta_- - n\) and \(\vartheta_+\vartheta_-/n-1\). Neither factorization nor strict positivity has been certified in interval arithmetic.

On a singular, non-strict or inaccurate basis the program instead runs both LPs with HiGHS. It whitens the pair masses so that the squared norm is Euclidean, imposes the optimal objective and the equalities identified by positive dual multipliers, and projects zero onto this affine space. If the projection violates a remaining spectral inequality, it minimizes the residual squared norm in the nullspace with those inequalities enforced. The `LP-face-QP` label covers both forms of this face minimization. At \(p=29\) a HiGHS vertex gives 3.584802909 for the squared pair norm while the minimum is 3.129767567. A second LP minimizing the QP gradient on that same face checks the variational inequality.

The spectra \(u=\widehat F_+/\sqrt n\) and \(v=\widehat F_-/\sqrt n\) each have total mass \(\sqrt n\). Parseval gives the squared bulk position norm as \(\|u\|^2+\|v\|^2-2\). The minus deficit is computed directly as \(\sqrt n-\sum_{k\ne0}u(k)(v*v)(k)\) using an unnormalized cyclic convolution. The plus deficit interchanges \(u,v\). Proposition 5.3 independently predicts \(\|v\|^2/\kappa\) and \(\kappa\|u\|^2\). The fixed-point residual is the counting norm of \((K\Phi(z)-z)/2\).

For each prime we start at zero, use the root weight one and zero bulk weights, and apply the even Fourier multiplier \(K=\mathcal F\operatorname{diag}(s)\mathcal F^{-1}\). The DCT-I represents reflection pairs, with weight one at both endpoints and two inside. At awkward large transform lengths we use the padded Toeplitz and Hankel implementation from the round-219 trajectory method. Every JSONL row stores the signed root \(z_t(0)\) for **every** integer \(0\le t<b\), where \(T=\lceil n^{1/3}\rceil\), \(b=4T\). Their activations \((\sqrt{4+z_t(0)^2}+z_t(0))/2\) give the full computed mean \(\rho_b\). We evaluate the energy at \(b\) and the off-root hinges \(n^{-7/6}\sum_{k\ne0}(-\sqrt n z_b(k)-\eta(b-\lfloor\sqrt T\rfloor))_+^2\).

For larger orders we carry that orbit to \(8T\). Its norm, reciprocal pair of root activations, and direct convolutions of the two activations rescaled to common mass give **proxies** for the minimum, theta values and deficits. These finite iterates can approach a fixed point from either side in energy. A residual alone supplies no error bound for the minimum. As a separate check, projecting each activation by \(J+P_\sigma\), lifting by a constant to clear its negative minimum, and normalizing gives a feasible objective for each sign in exact arithmetic. The rounded one-sided objectives and complementary duality give the displayed \(\kappa\) brackets. The proxy values themselves impose reciprocal theta by construction, so their LP gap columns are blank.

On selected primes above 100,000, the extended LP solver uses the orbit at \(32T\) to choose a small set of uncertain frequency indices around the predicted boundary. It performs parametric pivots on that restricted tableau and refactors **full-size** primal and dual systems afterward. Acceptance requires full spectral feasibility, positive multipliers, stationarity across all free variables and agreement of the complementary objectives. Restricting the pivot search reduces memory use and cannot on its own pass the final numerical checks. A full dense basis at the next selected order, 278,689, would require about 9.71 GB for just one double-precision matrix before workspace, indices and orbit arrays. This is where the large-order output switches to proxies.

## What the structured selections test

The group is cyclic. For each divisor \(m\mid n\), the program checks \(s_{jn/m}\) for \(1\le j\le\lfloor m/2\rfloor\); inversion symmetry supplies the other half. Every measured prime carries the **largest** monochromatic subgroup order of each sign, with order one for the trivial subgroup. The targeted scan tests subgroup orders through 64 in three disjoint prime intervals, taking the largest witnessed order for each sign and the first prime on ties. These are the witnesses.

| Prime interval | Positive support, order at prime | Negative support, order at prime |
|---|---:|---:|
| (25,000, 200,000] | 34 at 130,969 | 21 at 51,913 |
| (200,000, 2,000,000] | 48 at 278,689 | 33 at 1,526,449 |
| (2,000,000, 10,000,000] | 60 at 2,510,041 | 33 at 6,126,649 |

Two further filters are complete inside the census: \(n\) has no prime factors outside \(\{2,3,5\}\), and \(1\le p-\lfloor\sqrt p\rfloor^2\le5\). Above the census we take the first matching prime at or above each of \(10^5,10^6,10^7\) separately for each filter. The distinct empirical choice \(p=12q+1\) with \(q\) prime comes from the large norms at 1,213 and 2,293. Applying the same thresholds gives 100,237, 1,000,669 and 10,000,357. This last grouping is exploratory and was chosen after looking at the small data.

| Family inside the complete census | Count | Largest \(D_p^2\) (prime) | Product range | Product range restricted to \(p\ge4096\) |
|---|---:|---:|---:|---:|
| Plus subgroup order ≥9 | 108 | 5.712801 (6,073) | 0.997199–1.005663 | 0.997637–1.001185 |
| Minus subgroup order ≥9 | 30 | 5.695716 (24,733) | 0.998425–1.004906 | 0.999220–1.001145 |
| 5-smooth \(n\) | 55 | 5.781617 (97) | 0.992957–1.111369 | 0.998834–1.000441 |
| Square gap ≤5 | 65 | 5.692527 (13,001) | 0.992957–1.111369 | 0.998562–1.001698 |
| \(p=12q+1\), \(q\) prime | 94 | 6.028418 (1,213) | 0.996252–1.038213 | 0.998429–1.001557 |

The two subgroup families overlap at two primes. Across the complete census the largest positive subgroup has order 30 (first at 19,441), the largest negative subgroup order 15 (first at 4,861). Beyond the census the order-34 and order-21 witnesses have LP minima 5.612093 and 5.559722. On the four higher targeted witnesses the norm proxies range from 5.626472 to 5.655754 and the products from 0.9999869 to 1.0000046. The empirical \(12q+1\) family's three additional norms are 5.664280 (LP), 5.648034 and 5.653959 (proxies). None of the families exhibits continued growth on the \(n^{1/6}\) scale or a persistent positive product gap across the measured sizes.

## Larger orders and the accuracy of root proxies

The 27 distinct additional primes give **nine further two-LP minima** and **18 orbit-only rows**. The [combined table](paley-220-pair-spread-census-rows.csv) uses LPs wherever computed. For the nine overlaps it also retains the \(8T\) proxy energy, product and residual, and the separate feasible-row bracket. The nine additional LP solves gave the following results.

| \(p\) | \(D_p^2\) | \(\kappa_p\) | \(\rho_b\) | \(\kappa_p\rho_b\) | Minus / plus deficit |
|---:|---:|---:|---:|---:|---:|
| 51,913 | 5.559722 | 1.005161 | 0.995052 | 1.00018767 | 3.783294 / 3.776292 |
| 100,049 | 5.649883 | 0.997539 | 1.002386 | 0.99991916 | 3.823583 / 3.826270 |
| 100,057 | 5.613071 | 0.999711 | 1.000145 | 0.99985534 | 3.793281 / 3.819782 |
| 100,069 | 5.603757 | 1.003191 | 0.996842 | 1.00002323 | 3.797576 / 3.806171 |
| 100,109 | 5.616577 | 1.001057 | 0.998962 | 1.00001835 | 3.811777 / 3.804788 |
| 100,237 | 5.664280 | 1.001464 | 0.998667 | 1.00012969 | 3.842834 / 3.821406 |
| 100,493 | 5.643075 | 0.998077 | 1.001832 | 0.99990477 | 3.816969 / 3.826074 |
| 103,681 | 5.649632 | 0.999051 | 1.000924 | 0.99997395 | 3.822667 / 3.826958 |
| 130,969 | 5.612093 | 1.001884 | 0.998088 | 0.99996840 | 3.796631 / 3.815484 |

The largest relative LP gap in this table is \(6.973\times10^{-14}\). The maximum absolute LP-versus-\(8T\) discrepancy in squared norm is 0.0057780 and in product 0.000027516, both at 51,913. All nine LP values of \(\kappa\) fall inside their computed cone brackets. This provides a direct calibration only at these orders.

| Sample above the LP range | Count | \(8T\) squared norm range | Proxy product range | Largest \(|\kappa_{\rm proxy}\rho_b-1|\) (prime) |
|---|---:|---:|---:|---:|
| 278,689–1,526,449 | 9 | 5.626472–5.665440 | 0.99998222–1.00001213 | 0.00001778 (1,000,669) |
| 2,510,041 and 6,126,649 | 2 | 5.647171–5.655754 | 1.00000010–1.00000094 | 0.00000094 (6,126,649) |
| 10,000,121–10,125,001 | 7 | 5.652753–5.658254 | 0.99999841–1.00000285 | 0.00000285 (10,000,357) |

At the seven top orders, the \(4T\) energies span 5.652753–5.658351, the signed-root means span 0.99965578 (10,000,189) to 1.00031070 (10,004,573), and the \(8T\) fixed-point residuals are 0.00024236–0.00024606. The minus deficit proxies range from 3.826919 to 3.829669 and the plus proxies from 3.825411 to 3.828585. The normalized \(.005\) hinge is 0.005983–0.006198, and the \(.1\) hinge is zero in all seven computed orbits. The largest \(\kappa\) proxy is 1.00034525 at 10,000,189, the largest norm proxy 5.65825409 at 10,004,573, and the largest product proxy 1.000002851 at 10,000,357. The last two small samples show the sensitivity of empirical maxima to which primes enter a rung.

The four historical neighbours just above \(10^5,10^6,10^7\) give maximum absolute product deviations of \(1.45\times10^{-4}\) (LP), \(1.29\times10^{-5}\) and \(1.97\times10^{-6}\) (proxies). Across **all seven** highest-order rows the envelope of the separate cone-based product brackets is **[0.9987172, 1.0013161]**. Thus the proxy band is at a few parts per million while the feasible-objective test at the same orders resolves about a part per thousand. Even that wider band is floating-point evidence. A shrinking product can reflect tracking of \(1/\kappa\) by \(\rho_b\); the separate values and the two theta bounds matter for the ordinary target.

## Numerical cross-checks

All 12 prime rows in the round-219 fixed table share the same \(4T\) energy definition. The largest absolute difference is \(4.944\times10^{-10}\) at 4,861. All eight rows with a saved LP pair also agree in squared norm within \(4.860\times10^{-10}\) (largest at 5,021) and in \(\kappa\) within \(4.919\times10^{-10}\) (largest at 1,009). Those older LP rows were printed to ten significant digits. The fixed table's finite iteration counts differ from the present LP calculation. For example at 4,861 its 300,000-step energy is 5.584276818, while both LP calculations give 5.584424783.

All 20 prime rows in the round-219 endpoint table were recomputed, including all four orders just above ten million. Across the compared columns the **largest absolute difference** is \(3.609\times10^{-9}\), in the unnormalized \(Z_{.005}\) at 10,000,169. The largest difference for this hinge **after** division by \(n^{7/6}\) is \(8.89\times10^{-16}\); for \(Z_{.1}/n^{7/6}\) it is \(3.06\times10^{-16}\). The maximal discrepancy in the scaled root \(\sqrt n z_b(0)\) is \(5.51\times10^{-12}\). The new root histories supply the time means missing from the old endpoints.

A separate nine-prime check ran the repository's HiGHS LPs, recomputed a QP candidate, minimized its gradient on the optimal face with HiGHS, and evolved the full spectrum with a real FFT. The largest absolute theta difference was \(5.03\times10^{-11}\), the largest absolute gradient test discrepancy \(4.05\times10^{-9}\), and the largest difference between squared minima \(6.30\times10^{-12}\), all at 2,293. The full-orbit energies agreed within \(1.78\times10^{-15}\) and the root means within \(2.23\times10^{-16}\).

## Replay and integrity

From the repository root on arm64 with Python 3.12.11, NumPy 2.3.5 and SciPy 1.16.3, the following commands reproduce the datasets. Each JSONL is a per-prime checkpoint, flushed on completion of each row and sorted by prime at the end of a successful invocation. Existing rows are reused. For a full recomputation start in a fresh copy containing the programs, the dependencies and the two round-219 inputs, without the generated round-220 outputs. The final summary checks the complete prime list and rebuilds every mean directly from the saved signed roots.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
.venv/bin/python -B research/paley-220-pair-spread-census-lp.py --bound 25000 --workers 3
.venv/bin/python -B research/paley-220-pair-spread-census-orbit.py --workers 2
.venv/bin/python -B research/paley-220-pair-spread-census-structure.py --workers 1
.venv/bin/python -B research/paley-220-pair-spread-census-structure.py --outlier-family --workers 1
.venv/bin/python -B research/paley-220-pair-spread-census-lp.py --workers 1 --selected 51913
.venv/bin/python -B research/paley-220-pair-spread-census-extended.py --primes 100049 100057 100069 100109 100237 100493 103681 130969
.venv/bin/python -B research/paley-220-pair-spread-census-audit.py
.venv/bin/python -B research/paley-220-pair-spread-census-summary.py
shasum -a 256 research/paley-220-pair-spread-census-*
```

The combined CSV has one row per prime. Its `kind` distinguishes numerical LP minima from terminal-orbit proxies. `gap_abs` is signed in unnormalized product units and `gap_rel` divides it by \(n\). `hinge005` and `hinge1` use \(\eta=.005\) and \(.1\). In a proxy row `steps` is the terminal time for the proxy, while `energy_b`, the root mean and both hinges always refer to the original window. The JSONL files contain the full root arrays. The cross-check CSV records both values in every compared column.

Program and output SHA-256 digests follow, with paths relative to the repository root.

```text
896d7bbbfc50f9bb1cea30af262ad6254545c1ff8f395d7fa9195e51329d601b  research/paley-220-pair-spread-census-audit.csv
b6a73ef6e2ba258a63b6479bb35e91063a88e5d7a4871567c4061cdc54f4c309  research/paley-220-pair-spread-census-audit.py
c68ec3f4c0ba64ba3d7ca3076e7c2e1f65e17bf1b219b243df0b7d4a442b003d  research/paley-220-pair-spread-census-crosscheck.csv
eff6b033a661bcbd7a8fc4794c2d965bfca7175b7c4b05ee7f3a229584171e61  research/paley-220-pair-spread-census-extended.jsonl
41ebe49c234b56309ee488dd9c51d1b28185c00ce5ed57a5a987e0fd4e41954d  research/paley-220-pair-spread-census-extended.py
c37ea13fc3e5bc8dbd68593e6dd32abf7e2b0e1c9813b3b92562207fb1037341  research/paley-220-pair-spread-census-ladder.jsonl
d55b916dd6f4c0e756284ae5c21312630439b9afcb9bba625ab3eda8fa0d724c  research/paley-220-pair-spread-census-lp.py
eb5664024b069c258c9fd10b2587e5eb6415b0ac57b9e66ff1f2aad660204747  research/paley-220-pair-spread-census-orbit.py
4faf63c6ca459e50d0ac822094713e237005f4091fe4a0d16f19fc0e2e3f3d28  research/paley-220-pair-spread-census-outlier.jsonl
9c75f3f85dd1ea2103bd9a5121ff1d7183354d1563c4bef35cb47cb49b153fda  research/paley-220-pair-spread-census-rows.csv
32b3da7cb0982d78bdfc2eee6513658a65c8899d1cfada7a995e4865823d181b  research/paley-220-pair-spread-census-selected.jsonl
35847071f725123f262fefa24140bfd615dfc5fe73ac824bf96873f8a7451849  research/paley-220-pair-spread-census-small.jsonl
d638a3d61f9039b0929526fc8835e2e2334764291e9cac2ec3f5fa3a471ce9f2  research/paley-220-pair-spread-census-structure.jsonl
48cc8d2b50611f21325e00eb799f744d992c48dd33964a3e1277600916e83411  research/paley-220-pair-spread-census-structure.py
edcfb7c6d3c482441117ab782b0c0c8ba57eed12c37ef7c094aba36a2c49e5e6  research/paley-220-pair-spread-census-summary.py
fe7a26597c73cf27c3b659036279ab9181fedc3ef973f8f386e876b4c5dc836c  research/paley-220-pair-spread-census-summary.txt
```

The existing computational input digests are as follows.

```text
95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2  theta.py
85f6fece4c683fadee7911f4d70add5b2dac67d6f70eaa3fb2d38037efbd6be2  research/paley-219-zero-floor-proof-fixed.csv
f0a6ded89d9ae77409757502543a9257ff7245ed8ed07a6a0fadc08f7a943e4b  research/paley-219-mass-trajectory-endpoints.csv
```

## Verdict

**Supported in the mission’s finite-evidence sense.** Every eligible prime through **25,000** has both Fourier LP values and an optimal-face minimum computed numerically. Within this census, the largest squared minimum is **6.02841823 at 1,213**, the largest \(\kappa_p\) is **1.41421356 at 5**, the largest \(\rho_b\) is **1.02018351 at 317**, and the largest product is **1.11136891 at 13**. Over the last 431 census primes the product lies within **0.000861** of one. Nine selected additional LP pairs through 130,969 and 18 orbit-only rows through 10,125,001 supply no family showing critical-scale norm growth or a positive product excess persisting across the measured sizes. The seven top proxy products lie within **0.00000286** of one, with the wider numerical cone brackets given above. The data support retaining (S) as a proof target. The all-prime estimate, the product limsup and the ordinary theta limit remain open.
