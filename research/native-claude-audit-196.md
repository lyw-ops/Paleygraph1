# Round 196 — independent audit of `l2-criterion-necessity` and `l-criteria-e9-e13`

- **Status:** agent audit by a Claude Fable 5.2 session that wrote neither report. An agent audit is **not** human acceptance and **not** mathematical certification. Nothing here changes the status of the open target (for primes p ≡ 1 mod 4, θ₊/√n → 1; (U): θ₊ ≤ (1+o(1))√n; (L): θ₋ ≤ (1+o(1))√n; θ₊θ₋ = n, n = (p−1)/2).
- **Reports audited:** `research/native-claude-l2-criterion-necessity-196.md` (below "report A"), `research/native-claude-l-criteria-e9-e13-196.md` (below "report B").
- **Labels:** *proved* (proof checked by me), *finite evidence* (certified or floating; I say which and whether I recomputed it), *conditional criterion*, *sourced but not independently verified*, *wrong*.
- This file is saved incrementally; sections below the blind judgment were written after it and the blind section was not edited afterwards.

## Blind overlap judgment

Written after reading only: the two reports, the header/Question/Why/Obligation/Scope/Decision sections of the two mission files (lines 1–23 of each; the "Shared proof obligations" and later sections not read), `AGENTS.md`, `docs/WORKFLOW.md`. Nothing under `coordination/shared-obligations/`, `coordination/drafts/`, and not `coordination/round-196-inflight.json`, had been opened.

**B1. One unproved input carries both calls: the fixed-depth draft of `research/iteration-parity.md`.**
Report A needs it in two forms: (P) "H̄_T → 0 at fixed τ, T" (marked part plus bulk odd-moment part) to turn the ℓ² criterion into (U)/(L), and again, at square orders, for its *conditional* proof that ‖A₊‖₂ → ∞ at squares (so the divergence half of Proposition 3 rests on it too). Report B needs only the marked half: X_{±,T}(0) → 1 for E9 ((9) → (10) of `averaged-mark-35.md`) and B_T/T → 0 for E13. So the three (L)-side criteria examined in this batch (ℓ², E9, E13) are three formulations waiting on the same estimate; the bulk half of (P) is an extra obligation of the ℓ² route only, and report A says its deduction is written out nowhere. This is one obstacle, not three. The division of labour (A settles the statement, B does not re-derive it) was respected; B draws no conclusion from it.

**B2. The same iteration and the same limiting object, studied twice under different names.**
Both calls run the zero-start iteration of v ↦ KΦ(v) on the same K, weights and floor (A: averaged z_{t+1} = (z_t + KΦ(z_t))/2 to T = 512 and undamped Picard to t = 8; B: undamped Picard to T = 4096). E9's projected average z_{+,T} is a time average of the same rows A_{+,t} whose limit is A's stationary A₊(τ); its T → ∞ limit is A₊/mean(A₊) = f̂_{+,τ}, the transform of A's "smoothed optimiser". Consequences:
- B's §4.3 statement "the stationary plus row lies in ℝ𝟏+V₊, so its mark is ≤ θ₊ and the test passes automatically" is the upper half of A's Lemma B (f̂_{+,τ}(0) ≤ θ₊), derived independently. A's lower half (f̂_{+,τ}(0) ≥ θ₊/W) is not used by B but bears directly on B's "near-equivalence with (L)" observation: in the stationary limit the E9 plus mark is within a factor W of θ₊ unconditionally.
- B's mean budget √n·M_T → √(1+τ) is A's c·√n = √W. Duplicate, consistent.
- B's check value "stationary mark 1.3175·√n at 43², τ = 1/20" should equal A's f̂₊(0) = (r−1)/W + η with η ≈ τ: 42/1.04995 + 0.05 ≈ 40.05 = 1.3176·√924. Consistent on the face of the reports (to be recomputed).
E13's Y_T = √n·v_T is again the same path. So "second candidate next to the ℓ² criterion" would not be an independent object: E9 at large depth *is* a statement about the mark of A's f_{+,τ}.

**B3. Marked coordinates measured by both calls — overlapping orders are squares only.**
Common orders: 41², 97², 229², 389², 701² and 43², 103², 227², 383², 691² (A's R4 ∩ B's main grid + extension). Common floors: τ = 1/20 and 1/100. Common quantity strictly speaking: the undamped Picard mark v₀^{(t)} at t = 4 (A stores t ≤ 8; B's shortest depth is 4), and the stationary mark. Otherwise the two calls report different iterations (averaged vs undamped) and are comparable only through the rule "T undamped steps ≈ 2T averaged steps": B's v₀^{(16)} = 0.011 and v₀^{(64)} = 0.033 at 701² give √n·v₀ = 5.5 and 16.4, against A's √n·z_{32,0} = 4.99 and √n·z_{128,0} = 16.33. No conflict on the face of it; to be recomputed.
There is **no common prime** (A: 2017, 2029, 2053, … and 9413; B: primes ≤ 4933 from its rules, none of A's) and **no common non-square order** (A: 5⁹, 17⁵, 113³; B: 5³, 13³, 5⁵, 17³, 29³, 37³, 41³, 5⁷). So the two calls cannot cross-check each other at primes or at non-square prime powers, and the two reports' statements "marks are O(n^{−1/2}) at primes and non-squares" (A, n ≥ 10³) and "|v₀^{(T)}| ≤ 0.082 for n ≥ 400" (B, n ≤ 2466 for primes) are about disjoint data.

**B4. Two different field constructions for non-square orders, never compared inside the batch.**
A builds 5⁹, 17⁵, 113³ with `research/paley-195-nsscan-field.py` (construction A′, with the Round 195 modulus and SHA-256 re-used; no fresh modulus search). B builds its non-square orders with `research/paley-194-nsuniv-field.py` (construction A). The A mission scope asked for the fast construction; B did not use it (its report says the 5⁷ build dominates its run time). Since the calls share no non-square order, agreement of the two constructions is inherited from Round 195 and its audit, not established here. Tool duplication, and an inherited data dependency.

**B5. The exact θ values at square orders are a common input of both verdicts.**
θ₊ = r − 1, θ₋ = (r+1)/2 at q = r² (`research/square-order-control.md`) is used by A as an archive input of Proposition 3 (θ₊ = r−1, θ₋ = r+1 in `twocopies`/`lex`), in the N² discussion and in every "at the bottom/top of its interval" statement; by B as the square benchmark of E9 and as the *whole* content of "E13 is vacuous at squares" (A₋ ≤ 1 < a). Both reports treat it as exact; B checks it by floating LP for n ≤ 2244 only, A at no order by LP (only through the bracket). A single archive statement, to be checked once.

**B6. Benchmark-range points (does a conclusion compare new values with a benchmark that does not cover their range?).**
- *A, §3.5, 5⁹ and 17⁵ against primes.* Rule R3 says a non-square order is compared only with its own three matched primes. The reading "5⁹ is clearly outside … 3.06 against at most 1.57" and "113³ lies within the range of the 21 primes" compares with the pooled 21 primes of R5 (n from 10³ to 10⁶, after scaling by √n); the 1.57 is a matched prime of 17⁵, not of 5⁹ (the three primes of 5⁹ give at most 0.66). This goes outside the stated rule, in the direction of making 5⁹ look less exceptional; the report's own caveat ("with three matched primes nothing can be said about a difference in scale") is the correct statement.
- *A, §3.5, "√n·v₀ is twice the known excess δ … certified δ ≈ +1.57 at 5⁹ and −0.96 at 17⁵".* The δ values are Round 195 values, not computed in this call; the relation v₀ ≈ 2δ/√n is asserted, not derived (it needs A₊(0) ≈ θ₊/√n, i.e. the smoothed value in the *middle* of the Lemma B interval on the log scale, which is an empirical fact about primes/non-squares). An explanatory comparison with one end outside the call. To be checked against the Round 195 source, including the word "certified".
- *A, §2.6, planted boundary.* θ₊/√n for random/planted arrays is known only through the bracket [f̂₊(0), W·f̂₊(0)] at τ = 0.002 (width 0.2%), which is legitimate (Lemma B) but is not an LP value. The single boundary point (h = 400, c = 1.05) has θ₊/√n ≈ 1.05, not → 1, and one size; the sentence "a sequence c_j ↓ 1 slowly enough would therefore be a family with θ₊/√n → 1, unbounded ‖A₊‖₂ and … fixed-depth parity" extrapolates in two directions (c → 1 and n → ∞) from one point.
- *B, E9 at primes.* The "fail by ≤ 0.2%" rows at τ = 1/1000, T = 256 are decided against the *floating* pscan benchmark; B says so and cross-checks with the certified file (p ≤ 1997). In range, but the margin has to be compared with the benchmark's accuracy.
- *B, E9 extension.* Non-square orders up to 5⁷ and squares up to 701² have no matched primes (no prime benchmark above 5000). Hence "√n·M_T depends on (τ, T) and not on n or class" and the thresholds T₀(τ) are established for primes only at n ≤ 2466, and the class comparison NS-vs-P at larger n is not available. Note that √n·M_T itself needs no θ benchmark, so the restriction on primes above 5000 was not forced for that quantity.
- *B, a range figure that does not match its own order list.* §4.3 and §6 give "n ≤ 976 562 (NS / E9 extension)"; 976 562 is n of 5⁹, which is not in B's order list (largest listed NS order 5⁷, n = 39 062; largest square 701², n = 245 700). Either an unlisted order was computed or the figure is wrong. To be checked against the raw files.
- *B, extension NS orders 29³, 37³, 41³, 5⁷* are said to be benchmarked from `research/paley-194-nsuniv-table.csv`; to be checked that these four orders are rows of that file.

**B7. Dependence of both calls on the Round 195 report and its audit.**
A takes from the Round 195 audit the ℓ² reformulation, the N² remark, the 26.59 prediction and the 1.93 values (and re-derives or recomputes each); B takes from Round 195 the adaptation to F_q ("every object uses only the sign array", "different generators give the same objects up to a unit multiplier, checked in Round 195 and its audit") without rechecking. Shared inherited check, not an estimate.

**B8. Conclusions that touch the same decision.**
- Square control for the minus sign: A finds the ℓ² minus criterion holds at squares in both residue classes; B finds E9 (plus row) passes with a 1/√2 margin and E13 is vacuous. Both say squares do not discriminate (L)-side criteria. Agree. The N² structure at r ≡ 1 (mod 4) appears in A (proved membership, bounded smoothed mass) and is looked for and not seen in B's two quantities. Agree.
- Marked cancellation at squares: A says the archive asserts it *holds* at squares at fixed depth (constant growing like 0.12·T), and that the 0.635 at 97² is a stationary mark; B quotes `averaged-mark-35.md` "through eligible primes and square orders" and measures v₀^{(T)} decreasing in r at fixed T and growing to 0.62–0.70 at large T at a fixed square. The two reports agree with each other; A's disagreement is with the coordinator's paraphrase (in the part of the mission file I have not read yet).
- Necessity: A — ℓ² criterion not implied by its conclusion in the class of even sign arrays. B — E9 reading 1 is (L) itself; reading 2 "looks implied by (L) given the shared input" (unproved, rests on an unrecorded limit √n·M_T → m_T(τ) > 1 along primes); E13 unclassified. No conflict, but the batch's joint answer to "is there an (L) candidate no stronger than the target?" depends on B1 and on that unrecorded limit.

**B9. Not an overlap but a gap common to both.** Neither call measures anything at a prime with n above 10⁶ for the marked quantities, neither certifies anything, and neither audits the draft of B1. Both "Not done" sections say so.

*(End of the blind section. Everything below was written after reading the full mission files, `coordination/drafts/round-196-dependency-assessment.json`, `coordination/shared-obligations/round-196-before.json` and `coordination/round-196-inflight.json`, and after the checks. The blind section above was not edited.)*

## Comparison with the pre-dispatch assessment

The pre-dispatch assessment (`coordination/drafts/round-196-dependency-assessment.json`, copied into `coordination/shared-obligations/round-196-before.json`; SHA-256 of the latter and of both mission files match `coordination/round-196-inflight.json`) registered one shared ID, `cand:fixed-depth-marked-cancellation`, for both calls.

| item | pre-dispatch assessment | my blind judgment | after the checks |
|---|---|---|---|
| The one unproved input behind the ℓ² criterion, E9 and E13 | **Recognised**, registered, and used to shape both missions (A settles it, B does not re-derive it). | B1, same. | **Right**, and it was the most important overlap. The division of labour was respected. |
| Its statement | "tends to 0 along primes"; "attributed by the archive to the Round 38 marked window"; "shows it failing at squares (0.635 at 97² against 0.00081 at p = 9413)". Flagged by the coordinator as an unchecked paraphrase. | B8: the two reports agree with each other and disagree with the paraphrase. | **Wrong in three places** (report A §3.2 is right, verified at source, see A15 below): the archive states it for field orders q ≡ 1 (mod 4) including squares, asserts that it *holds* at squares (`research/square-order-control.md` l. 13, `research/iteration-parity.md` l. 86, `research/averaged-mark-35.md` l. 118–119), and its source is the proof draft `research/iteration-parity.md`, not Round 38. The 0.635 is a stationary mark (I recomputed 0.63503 and 0.00081076). |
| Bulk half of (P) | Not mentioned: "signed-drift derives fixed-depth parity … from 'the marked cancellation'". | B1: an extra obligation of the ℓ² route only. | **Missed.** `research/signed-drift.md` says "using the marked cancellation *and the bulk odd Lipschitz logarithm*". Same draft, second consequence; its deduction is written out nowhere. |
| E9 §1 and E13 at squares are decidable on paper | Not seen; the mission asks "does either fail at squares?" as a computation. | Not seen as such; B2 notes E9 at large depth is A's object. | **Missed, and it would have changed a mission.** E9 read literally ("a feasible plus row with mark ≥ (1−o(1))√n") is (L) by the definition of θ₊, and the E13 minus slice is empty at every square because θ₋/√n = √((r+1)/(2(r−1))) ≤ 1 < √W. Both follow in one line from the notes and the exact square values; report B found them in its §1, before computing. The call could have been reduced to E9's prescribed proposals, or dropped. |
| E9's prime results are governed by δ_p | "`cand:prime-delta-scale` … not used as a benchmark by either call." | B6 (benchmark accuracy), not this. | **Wrong for call B.** B's prime benchmark `research/paley-194-pscan-paley.csv` is the δ_p file of that ID, and the E9 pass/fail at primes is exactly the sign of θ₊ − X₊(0)/M_T, i.e. of δ_p/√n against 1/(√n·M_T) − 1. The ID was used as a benchmark; its range (p ≤ 5000) was respected. Bookkeeping only. |
| Prime benchmarks available to call B above n = 2498 | "orders with n between 2498 and 3000 at primes are outside every benchmark file" (true as stated). | B6: √n·M_T needs no benchmark. | The assessment's sentence is correct for n ≤ 3000. But `research/paley-194-nsuniv-table.csv`, described to B as the file for "non-square orders", also holds certified enclosures for 20 primes with 12 000 ≤ n ≤ 39 170, among them the nearest primes to 29³, 37³, 41³, 5⁷. Report B's extension dropped primes "because no benchmark file covers matched primes above 5000"; that is inaccurate (finding B-3 below). **Missed; it would have changed the extension** (I ran E9 at eight of these primes: same picture as at n ≤ 2466). |
| Converged-depth marks are δ in disguise | Not seen. "`cand:prime-delta-scale` and its matched-n extension are not used." | B6: the δ at 5⁹, 17⁵ comes from Round 195. | **Missed, minor.** At T ≥ 128 the mark at primes and non-squares is the stationary mark ≈ 2δ/√n, so "the parity input at 5⁹ against matched primes" re-measured `cand:ns-delta-scale-sqrt-k`. Report A says so; it did not apply the checkpoint's √k normalisation (finding A-3). |
| No common prime, no common non-square order | Not discussed ("C2's computed quantities do not depend on C1's answer"). | B3. | **Missed, minor.** The two calls could cross-check only at ten squares. I bridged them: my independently built arrays reproduce A at 5⁹, 17⁵, 113³ and B at 13³, 5⁵, 29³, 5⁷. |
| Two field constructions | **Recognised** ("a defect there would affect both"). | B4. | Right. Neither construction shows a defect at the seven non-square orders I rebuilt from scratch. |
| Benchmark ranges for call A | **Recognised** (own values at both ends; matched primes with a rule). | B6. | Right, and followed for the norms. One deviation in the reading of the marks (finding A-3). |
| Exact θ± at squares as a common input | Not mentioned. | B5. | Not an unproved estimate: the proof in `research/square-order-control.md` is complete (I checked it; LP confirms at r ≤ 43). No effect on dispatch. |

**Over-called by the assessment:** nothing that changed a mission; the wrong clause "failing at squares" put a spurious "fails at a control" branch into call A's decision table.
**Over-called by my blind judgment:** B5 (it is a proved input); the "conflict" I expected in B3 between the two reports' marked coordinates does not exist (they agree to 10⁻¹⁷ at the common squares).
**Would a correct assessment have changed a mission?** Yes, twice: call B would have been cut to the E9 proposals (or cancelled) with primes up to n ≈ 39 000 included; call A's part (ii) would have asked for the audit status of a field-general draft instead of "the accepted record with its proof at primes" and "its status at squares".

## Report A — `research/native-claude-l2-criterion-necessity-196.md`

Own code: `research/paley-196-audit-core.py` (sign arrays rebuilt from scratch for primes, r² and p^k; Picard and a Newton–GMRES solver, not the report's Anderson mixing), `-models.py`, `-paley.py`. All my numbers are float64 diagnostics.

### Claims and labels

| # | claim (section) | label | what I did |
|---|---|---|---|
| A1 | Lemma A: unique pair (A₊, A₋) ∈ 𝒫₊ × 𝒫₋ with A₊A₋ = w; A_σ maximises Σ w log P on 𝒫_σ; v = A₊ − A₋ is the unique solution of v = KΦ(v) (§1.2) | **proved** | Checked every step: decomposition of real even vectors into constants ⊕ V₊ ⊕ V₋, b = c from ⟨A, B⟩ = W = ncb, the concavity inequality, both directions of the equivalence with v = KΦ(v). Numerically K A₊ = A₊ − c𝟏 and A₊A₋ = w to 10⁻¹¹ on all my stationary rows. |
| A2 | Lemma B: f̂_{σ,τ}(0) = √(n/W)·A_σ(0) ∈ [θ_σ/W, n/θ_{−σ}] (§1.3) | **proved** | Checked. Needs only θ₊θ₋ ≤ n for the lower end. |
| A3 | Lemma C: ‖A_σ‖₂² = W·Σ f_{σ,τ}² (§1.4) | **proved** | Parseval; verified to 4·10⁻¹⁴. |
| A4 | Sign flip (§1.5) | **proved** | Checked. |
| A5 | Lemma D: identity (1.2), bound (1.3), consequence (1.4) (§1.6) | **proved** | Checked the first-order condition (two-sided, f̂ > 0), the Poisson step, Cauchy–Schwarz, and the algebra of (1.4). (1.2) holds to 10⁻¹⁰ at r = 13, 29, 41, 43, 97, 103, four τ, for H = B and H = N². Note: (1.3) is nearly an equality for H = B and its denominator is ≈ W²η/θ, so a stationary residual of 10⁻¹⁰ produces apparent violations of 2·10⁻⁶ at τ = 0.002; at residual 10⁻¹⁴ the inequality holds (+4·10⁻⁸). |
| A6 | Proposition 1 (`cliques:h`): θ₊ = h, θ₋ = n/h; closed forms; for n = h², ‖A₊(τ)‖₂ ~ n^{1/4} for every τ > 0, ‖A₋‖₂ ≤ √(2W) (§2.2) | **proved** | Checked line by line (transforms, the three products, the k = 0 product from Parseval). LP: θ₊ = θ₋ = h at h = 4, 6, 10, 30. Closed forms against my solver at h = 4 … 300 and τ ∈ {3, 0.7, 0.2, 0.05, 0.01, 0.002}: relative error ≤ 8·10⁻¹¹; f₊ = a·1_H + (1−a)δ₀ pointwise to 4·10⁻¹¹. Report's table values reproduced. |
| A7 | Proposition 2 (`balanced:h`): #{s = +1} = n/2 + h − 1, θ₊ = θ₋ = 2h = √n, ‖A₊(τ)‖₂² ≥ h/W for every τ > 0 (§2.3) | **proved** | Checked (2.1), both witnesses, the use of Lemmas B and C. LP: θ₊ = θ₋ = 2h at h = 2, 3, 5, 10, 14, 20. Bound holds on 48 rows (h = 2 … 300, six τ); ratio ‖A₊‖₂²·W/h between 1.002 and 1.19 for h ≥ 5 and τ ≤ 0.2 (the report's range), up to 8.2 at h = 2, τ = 3; flipped array checked for σ = −. |
| A8 | Proposition 3: in `twocopies:r` and `lex:r`, θ₊ = r − 1, θ₋ = r + 1; exact reductions of Σf₊² to the square order (§2.4) | **proved** | Checked. The θ values do not even need the archive's upper bound at squares: the clique B and the row g, with the Jacobi bound \|λ_k\| ≤ r, give both. LP: `twocopies` at r = 7, 11, 13, 41 and `lex` at r = 7, 11, 13 (own LP on Z/n₁ × Z/2). Reductions to 10⁻¹⁰ at r = 7 … 97 with my own 2-D FFT kernel. **Wording:** in (a) the square floor is τ₁ = τ/(1 + τ/(2n₁)), which depends on r; the "if and only if … unbounded along the squares" is therefore along the moving floor τ₁(r) → τ, not at a fixed floor. Harmless, should be said. |
| A9 | ‖A₊(τ)‖₂ → ∞ along squares (§2.4, §5.1) | **finite evidence (floating)**; **conditional criterion** on the fixed-depth draft for τ ≤ 0.29; reduction to η = o(√r) **proved** | Slopes 0.2450–0.2515 recomputed from the report's 56 rows; norms recomputed at r = 13 … 103 (four τ) and 701² (τ = 0.01, 0.05: 26.0642, 24.5358). 𝓔(0.29) = 0.3437 < ½ log 2 = 0.3466 < 𝓔(0.30): the threshold is right. η ∈ [0.192, 0.208] etc. reproduced from the rows; at r = 13, 29 (not in the report's set) η = 0.164, 0.188 at τ = 0.2. |
| A10 | Verdict (i): for each sign, θ_σ ≤ (1+o(1))√n does not imply the criterion along families of even sign arrays | **proved** | By A6, A7 and the sign flip. See "What is and is not shown". |
| A11 | None of the four exact families has fixed-depth parity (§2.5) | **finite evidence (floating)** | z_{8,0} at τ = 0.05: −3.65 (`cliques:1000`), −2.38 (`balanced:1000`), −0.70 (`twocopies:701`), −0.49 (`lex:229`), stable in the size; d₊(512) = 1.490 at `cliques:1000`. All reproduced. |
| A12 | Random arrays: norms flat, ≈ 2.0; planted subgroup: bounded for c ≤ 1, ~√h for c > 1; boundary point c = 1.05 (§2.6) | **finite evidence (floating, exploratory)** | Aggregates recomputed from the report's rows. Own probe with own random arrays (`research/paley-196-audit-planted.jsonl`: c ∈ {0.9, 1.0, 1.05, 1.1, 1.3}, h ∈ {50 … 800}, two seeds, τ = 0.05): same picture (table below). The sentence "a sequence c_j ↓ 1 … would therefore be a family with θ₊/√n → 1, unbounded ‖A₊‖₂ and … fixed-depth parity" does **not** follow from the single point it is attached to (finding A-2). |
| A13 | (P) and the quoted statements of `research/signed-drift.md`, `research/iteration-parity.md`, `research/vanishing-floor-38.md` (§3.1) | **sourced, quotations verified** | All quotations are exact. H(z) = arsinh(z₀/2) + (τ/n)Σ arsinh(√n z_i/(2√τ)) is right. |
| A14 | The bulk half of (P) "follows from two statements of the note" (§3.1 (c)) | **sourced but not independently verified** | The two sentences are in the note. The deduction is plausible (ℓ² approximation, Lipschitz, odd polynomial of negative fields) and is written out neither in the archive nor in the report; the report says so. |
| A15 | Four corrections to the coordinator's paraphrase (§3.2) | **correct (verified at source)** | (1) The archive says the statement **holds** at squares: `research/square-order-control.md` "Thus the same argument gives v₀^{(t)} → 0 for every fixed depth, including the averaged updates"; `research/iteration-parity.md` "The same tame inertia argument applies over quadratic extensions"; the 0.635 / 0.00081 pair sits in a paragraph about a *converged* iterate (residual 2·10⁻⁷). The report is right and the paraphrase is wrong. (2), (3), (4) also right; the three field-general quotations (`parallel-fixed-width-13.md`, `uniform-fixed-depth.md`, `parallel-depth-window-30.md`) are exact. |
| A16 | "No accepted record contains the proof; it is a draft carried as an inherited dependency"; Round 38 accepts the quantitative window, not the geometric core (§3.3) | **correct**, one count to fix | 170 `*acceptance*.json` files, earliest numbered round 37: confirmed. `research/iteration-parity.md` occurs in **62** of them, never under a proof-file key: 61 under `inherited_proof_dependency_sha256` (rounds 96 on, SHA 9b33ce2a…, the current file hash) and one more, `research/averaged-complex-35-acceptance.json`, under `inherited_dependencies` ("Inherited fixed-depth marked cancellation, not a new all-depth arithmetic claim"). So "appears only under `inherited_proof_dependency_sha256` (61 records)" is short by one record; the conclusion stands. `research/round-38-acceptance.json`: `proof_and_code_sha256` contains `research/vanishing-floor-38.md`; `proof_scope` says "extends the inherited log-star marked window"; its `independent_review` does not list the local-inertia / middle-convolution core. "Conditional on that draft" is the report's inference, and a correct one; the record does not use the word. `research/ledger.md` l. 13: "proof draft … Independently audit the convolution argument": confirmed. |
| A17 | The draft does not use primality (§3.4) | **sourced but not independently verified** | My reading of the note agrees with the report's table as a reading: nothing in the argument uses that the field is prime; the note itself is written over F_p and asserts the extension only to quadratic extensions. For non-square prime powers this is the report's (and my) reading, not an archive statement about that note. Neither of us audited the draft or its use of Katz and Rojas-León. |
| A18 | Norm ladder, primes to n = 10⁷, τ to 0.002 (§4) | **finite evidence (floating)** | Recomputed with my own arrays and Picard: 2017, 20021, 200009, 2000029 at all four τ, and 20000033 at τ = 0.2 and 0.05. All 36 values agree with the report to the four decimals printed. Log-slopes recomputed from the report's 84 rows: +0.0003 to +0.0004 (n ≥ 10⁵), +0.001 to +0.003 (all). Every comparison across n or τ uses rows of this call (84 rows, one solver). |
| A19 | Parity quantities and marked coordinates at primes, non-squares, squares (§3.5) | **finite evidence (floating)** | Recomputed at τ = 0.05: 1953157, 2017, 5⁹, 17⁵, 113³, 229², 227², 701², 691² (z_{T,0}, H̄_T at T = 2 … 512, Picard marks t ≤ 8). Agreement with the report's rows to 2·10⁻¹⁶, with sign arrays built independently (so the Round 195 arrays with the recorded moduli are correct Paley arrays). Norms at 5⁹ and 17⁵, τ = 0.05: 1.9360 / 1.9280 and 1.9261 / 1.9312. |
| A20 | "√n·v₀ is twice the known excess δ (certified δ ≈ +1.57 at 5⁹, −0.96 at 17⁵)" | **sourced, verified** | `research/paley-195-nsscan-run-5_9-tau1e-5.csv`: θ₊ ∈ [989.7787, 989.7886], δ ∈ [1.567, 1.577]; `…-17_5-tau1e-5.csv`: δ ∈ [−0.969, −0.960]. The relation is exact as τ → 0 at fixed n and holds to 2–3% at τ = 0.05 (3.063 against 3.14). |
| A21 | Reading "5⁹ is clearly outside (3.06 against at most 1.57)" | **outside the report's own rule R3; overstated** | Finding A-3. |
| A22 | Square control σ = +: fails, ‖A₊‖₂ ≈ ((1−τ)/(1+τ))√(W(r−1)) (§5.1) | **finite evidence (floating)**; the formula is a heuristic fit | 701², τ = 0.01: mine 26.0642 (Newton), ansatz 26.0637, Round 195 formula 26.59. Ansatz error 3.4% at r = 41, τ = 0.2 and ≤ 3·10⁻⁴ at τ ≤ 0.01, r ≥ 97: as stated. |
| A23 | Square control σ = −: bounded in both residue classes (§5.2) | **finite evidence (floating)** | 1.4643, 1.4607, 1.4789, 1.4791 at r = 41, 43, 97, 103 and 1.4845 at 701² (τ = 0.05): reproduced. ε = θ₋ − f̂₋(0) = 0.026 at τ = 0.05: reproduced. |
| A24 | N² ∖ 1 ⊂ D₋ for r ≡ 1, ⊂ D₊ for r ≡ 3 (mod 4) (§5.3) | **proved** | Checked the norm computation. Verified on all 36 odd primes r < 160. Smoothed mass on N²: 2.35–2.36 (r = 41), 2.40 (r = 97); (1.3) gives 1.50: reproduced. |
| A25 | "A criterion phrased for arbitrary near-optimal −-feasible functions fails at squares with r ≡ 1 (mod 4)" | **proved** | By A24. |
| A26 | Pipeline checks (§6) | **finite evidence**, sample only | 9413: v₀ = 0.00081076, 247 Picard steps; 97²: stationary mark 0.6350. The other rows of §6 not recomputed. |

### What is and is not shown about necessity

(a) **Class of all even sign arrays: not implied. Proved, for both signs.** In Propositions 1 and 2 (and their sign flips) θ₊ = θ₋ = √n exactly and ‖A_σ(τ)‖₂ → ∞ for every τ > 0. The families are legitimate members of the class in which the mission posed question (i): cyclic group, even array, s(0) = 0, the same K, weights, floor and stationary point. They are not Paley-like in every respect: `cliques` has a flat sign spectrum but only h − 1 plus signs; `balanced` is balanced but has \|λ_{n/2}\| ≈ n. So separately, "flat spectrum" and "balanced" do not rescue the implication; for both together the only exact family is `lex` (non-cyclic), whose norm growth is floating/conditional (A9).

(b) **Class of even sign arrays that also have fixed-depth parity: open. No proof either way.** All four exact families fail fixed-depth parity (A11), so they do not separate criterion from conclusion inside the class in which the route "criterion + parity ⟹ conclusion" lives. The floating evidence points to "not implied" there too, and more broadly than the report's single boundary point suggests. My probe (τ = 0.05, two seeds, own arrays):

| c | h = 50 | 100 | 200 | 400 | 800 | reading |
|---|---|---|---|---|---|---|
| 1.3: ‖A₊‖₂ | 6.3–6.4 | 9.0–9.1 | 12.7–12.8 | 18.1 | 25.6 | ~√h |
| 1.3: z_{512,0} | 0.47 | 0.44–0.46 | 0.24 | 0.12–0.13 | 0.063–0.069 | √n·z = 37–42 for h ≥ 200 |
| 1.1: ‖A₊‖₂ | 2.4–5.1 | 6.9–7.0 | 10.0–10.1 | 14.5 | 20.8–20.9 | ~√h |
| 1.1: z_{512,0} | 0.11–0.15 | 0.068–0.071 | 0.047–0.051 | 0.024–0.025 | 0.010–0.013 | √n·z = 5–9.5 |
| 1.05: ‖A₊‖₂ | 2.1–3.3 | 2.1–3.5 | 5.8–7.2 | 8.9–9.4 | 13.1–14.0 | grows from h ≈ 200 |
| 1.05: z_{512,0} | 0.046–0.079 | 0.035–0.115 | 0.011–0.026 | 0.010–0.014 | 0.003–0.009 | decreasing |
| 1.0, 0.9: ‖A₊‖₂ | 2.0 | 2.0 | 2.0 | 2.0 | 2.0 | bounded |

(θ₊/√n ∈ [c, c + 0.001] for h ≥ 200 and c > 1: lower end from the planted clique, upper end from Lemma B.) So for each fixed c ∈ {1.05, 1.1, 1.3} the data show θ₊/√n → c, ‖A₊‖₂ ~ √h, and marked coordinates of order n^{−1/2} at T ≤ 512, the same shape as squares (c = √2, constant 61). *If* those three statements hold in the limit for every fixed c > 1, a diagonal sequence c_j ↓ 1 is an even-sign family with fixed-depth parity, θ₊/√n → 1 and unbounded ‖A₊‖₂. That is floating evidence about a random model at T ≤ 512, n ≤ 6·10⁵, not a counter-model.

(c) **Along primes: open.** Nothing in the report, and nothing I know, decides whether (U) or (L) at primes implies the corresponding norm bound at primes. The criterion holds on the tested range; no implication is known in either direction beyond "criterion + (P) ⟹ conclusion".

**Is "refuted" the right reading for the admission rule?** For the mission's question (i) as written ("along a family of even sign arrays … implied by its own conclusion?") yes: refuted, by proof. For rule 2 of `coordination/roadmaps/roadmap-v2-2026-11-24.md` §6 ("its hypothesis is not stronger than what the target itself can derive; otherwise mark it as too strong and do not dispatch a proof of it") the accurate record is: *the hypothesis is not known to be derivable from the target, and it is not derivable by any argument that uses only the structure of an even sign array (proved), nor, on floating evidence, by one that also uses fixed-depth parity.* That keeps it off the critical path, which is the practical content of the rule. It is not shown that the criterion is false at primes or that it exceeds the target in the way the roadmap's own example does (a hypothesis beyond what is known to be true). The report's Verdict scope items 2 and 3 say this accurately. Item 1's phrase "stronger than its conclusion in the only sense available while (U) and (L) are open" is too strong: two other senses are available and are open, (b) and (c).

### Findings on report A (errors and overstatements)

- **A-1 (§Verdict, scope item 1; §2.7 first bullet).** "In the only sense available" overstates; see above. The decision ("no proof attempt on the criterion") is unaffected.
- **A-2 (§2.6, last paragraph).** "A sequence c_j ↓ 1 slowly enough would therefore be a family with θ₊/√n → 1, unbounded ‖A₊‖₂ and, on this evidence, fixed-depth parity" rests on one point (h = 400, c = 1.05, one seed, θ₊/√n ≈ 1.05) and one size, so neither "c → 1" nor "→ 0 at fixed depth" is tested there. The Verdict's "one exploratory point … suggests" is the right strength. The claim is better supported by the fixed-c rows (the report's own at c = 1.1, 1.3 and my table).
- **A-3 (§3.5, reading, second bullet; Verdict (ii) last bullet).** Rule R3 (§0) says a non-square order is compared only with its own three matched primes. "5⁹ is clearly outside … 3.06 against at most 1.57" and "113³ lies within the range of the 21 primes" pool the 21 primes of R5 with n from 10³ to 10⁶; the 1.57 is a matched prime of 17⁵, and the three primes of 5⁹ give at most 0.66 at T ≥ 32. Also the Round 195 checkpoint asks for non-square orders to be normalised by √k when compared with primes: 3.06/√9 = 1.02, −1.91/√5 = −0.85, −0.18/√3 = −0.10, all inside the prime range. The report's own caveat ("with three matched primes per order nothing can be said about a difference in scale") is the correct statement; the "clearly outside" should go. No conclusion of the Verdict depends on it. The norm comparisons of §4 (third bullet) do use each non-square order's own three primes, and every comparison across n or τ in §4 uses rows computed in the call at both ends.
- **A-4 (§3.3, first bullet).** 62 records mention the draft, not 61; the extra one lists it under `inherited_dependencies`. Conclusion unchanged.
- **A-5 (§2.4, statement of Proposition 3).** The equivalence in (a) is along the moving floor τ₁(r).
- **A-6 (§1.6, numerical check).** The check of (1.3) is ill-conditioned at small τ (see A5); worth one sentence.

No error found in any proposition, lemma or table value that I recomputed.

## Report B — `research/native-claude-l-criteria-e9-e13-196.md`

Own code: `research/paley-196-audit-e9e13.py` (own arrays, own E9 accumulation, own slice LP in group-side variables).

### Claims and labels

| # | claim (section) | label | what I did |
|---|---|---|---|
| B1 | Definitions of E9 and E13 are those of the notes (§1) | **sourced, quotations verified** | Compared with `research/averaged-mark-35.md` §1–§5 and `research/critical-shell-44.md`. Eqs. (1), (3), (4), (9), (10) and the slice LP are quoted correctly. The (L)-side object of E9 is the plus row: confirmed in `research/native-claude-obstruction-inventory-lu-194.md` l. 282, 316. For E13 the (L) sign is σ = − (A₋ = θ₋/√n): confirmed (my mark LP gives (r+1)/(2√n) at squares). |
| B2 | E9 reading 1 is equivalent to (L) (§1.1) | **proved** (one line) | θ₊ is the maximum of p₀ over such rows. |
| B3 | "A nonnegative even mean-one row in 1+V₊ with mark m exists iff 1 ≤ m ≤ θ₊" (§1.1) | **proved for the upper end; lower end not justified** | The set of marks is an interval containing [1, θ₊]; nothing in eq. (1) forces m ≥ 1. Harmless: z_{+,T}(0) ≥ 1 in every row (minimum over the raw files 1.0000). |
| B4 | Archived values reproduced (§3) | **finite evidence (floating against Arb)** | E13: my LP gives 2.08838104516504, 2.11328412263, 2.11475067946, 2.11464909177 (101, τ = 1/4), 2.07722476827 … 2.14170932661 (101, τ = 1/20), 2.40311064851, 2.61167570429 (401, τ = 1/100); F_T and R of `research/critical-shell-44-checks.jsonl` read at source for 101. E9: n·M_T² at q = 13 to 16 digits; 389², t = 48: minus mark 267.60440179976484, plus mark 278.609. |
| B5 | E9 counts of §4.1 and the Verdict table | **finite evidence (floating)**; three small counting errors | Recounted from the raw rows and the three benchmark files with my own loader. Sq1, Sq3, NS, P and both extensions: identical to the report. Pc: finding B-4. My own recomputation of 225 rows (41², 43², 13³, 5⁵, 853, 2213, 29³, 5⁷) agrees with the report's rows to 10⁻¹³. |
| B6 | E9 margins (§4.2): squares ≤ 0.9992, decreasing to ≈ 0.70 at fixed T; minus control up to 1.48 | **finite evidence (floating)** | Maxima 0.9992 / 0.9990 and 1.4845 recounted; 0.734 → 0.702, 0.794 → 0.704, 0.827 → 0.722 confirmed in the rows. |
| B7 | "√n·M_T depends on (τ, T) and not on n or class" (§4.2, §4.3) | **finite evidence (floating)**, range understated for NS and overstated in one figure | On the report's data: primes n ≤ 2466, NS n ≤ 39 062. I extended to eight primes with 12 186 ≤ n ≤ 39 068: √n·M₄ = 0.9854–0.9866, √n·M₆₄ = 1.0220–1.0222, √n·M₂₅₆ = 1.0240–1.0241 (τ = 1/20), the same as at 29³ and 5⁷. |
| B8 | E9 can fail; it fails at primes and NS at short depth, passes for T ≥ T₀(τ) (§4.3, Verdict) | **finite evidence (floating)** | Confirmed, and it persists at my eight larger primes against certified enclosures: fail at (1/20, 4), (1/100, ≤ 16), (1/1000, ≤ 256); pass elsewhere, with z₊(0)/θ₊ → 0.9760, 0.9951, 0.9996 at T = 4096. |
| B9 | "At T → ∞ the test passes automatically" (§4.3) | **proved** | It is the upper half of report A's Lemma B. My data add: the limit ratio is W^{−1/2} at primes and non-squares (value in the middle of the Lemma B interval) and ≈ 1/W at squares (bottom). |
| B10 | Observation: given the shared input and a limit m_T(τ) > 1 of √n·M_T, the E9 plus hypothesis is implied by (L) (§4.3) | **conditional**, and the right reading | See "E9 is (L) restated" below. |
| B11 | E13: minus slice empty at every square, every τ > 0, every T (§1.2, §5.1) | **proved** (from the exact θ₋ at squares, itself proved in `research/square-order-control.md`) | A₋ = √((r+1)/(2(r−1))) ≤ 1 < √W. My LP: A₋ = 0.7246, 0.7238 at 41², 43², slice infeasible. |
| B12 | E13 at primes and NS: slice status, 462 optimal LPs, S₋,T ∈ [2.40, 3.01] for n ≥ 200, S/T ≈ 0.010–0.012 at T = 256, bound (3) never below the benchmark (§5.2) | **finite evidence (floating)** | All recounted from the 2832 raw rows. Own LP at 977, 2833 (τ = 1/100, 1/1000; T = 7, 64, 256) and 5³: agreement with the report's rows to 9·10⁻¹⁴ (24 rows). 13³: both slices empty at τ = 1/20 and 1/100. |
| B13 | U-side controls detect the square failure (§4.2, §5.1) | **finite evidence (floating)** | Plus slice nonempty at 41², 43², S₊/T = 0.46 at T = 64, τ = 1/20; minus E9 row fails at squares. One exception to "every extension square for every T ≤ 4096": finding B-5. |
| B14 | Where the shared input enters (§1.1, §1.2, §4.4) | **sourced, correct** | (9) → (10) through X_{±,T}(0) → 1 (eq. (7)) or (8); B_T/T → 0 for E13. No conclusion is drawn about the implication to (L) at non-square prime powers: confirmed. \|v₀\| ≤ 0.082 and eq. (8) average ≤ 0.003 for non-square orders with n ≥ 400: recounted (0.0816, 0.00297). |
| B15 | Benchmarks used only inside their range (§2) | **correct for the benchmarks used**; one inaccurate statement about what exists | All eight NS orders are rows of `research/paley-194-nsuniv-table.csv` (5³, 13³, 5⁵, 17³, 29³ by LP; 37³, 41³, 5⁷ by certified smoothing enclosures). Primes: pscan rows `le5000` and the certified file only. Finding B-3. |

### E9 (reading 2) is (L) restated; E13 for the minus sign is its contrapositive

Since any mean-, sector- and mark-preserving completion is allowed, the E9 plus hypothesis at (τ, T) is the inequality θ₊ ≥ X_{+,T}(0)/M_T and nothing else. With X_{+,T}(0) → 1 (the fixed-depth package) and nM_T² ≤ B_{n,T} (eq. (3), proved), it gives lim inf θ₊/√n ≥ (1+τ+1/T)^{−1/2}; conversely (L) gives it at every (τ, T) with lim inf √n·M_T > 1. So along admissible depths it is (L) up to the factor 1/(√n·M_T), given the package. It satisfies admission rule 2 only in the way a restatement does and offers no first step; a first step would need a *named* completing operation (round 34's clipped reflection, say), and then the hypothesis is stronger and untested (the report says only existence was tested). The numbers show the same thing from the other side: the pass/fail pattern at primes is the sign of δ_p/√n against 1/(√n·M_T) − 1.

E13 for σ = −: if (L) holds the slices are eventually empty at each fixed τ and the hypothesis "S₋,T = o(T) along primes with a nonempty slice" is vacuously true (the note says so). At squares it is vacuous for the same reason. It is the contrapositive form of (L), not a reduction.

The report's verdict cell for E9 reading 2 ("refuted in the qualified sense") is formally what the mission's decision rule prescribes, and flag (ii) under it says the above; the coordinator should record E9 as a restatement, not as "a second candidate criterion".

### Findings on report B (errors and overstatements)

- **B-1 (§4.3 third bullet; §6 last bullet).** "n ≤ 976 562 (NS)" and "n ≤ 976 562 (E9 extension, squares and NS only)" are wrong. The raw files contain non-square orders up to 5⁷ (n = 39 062) and squares up to 701² (n = 245 700). 976 562 is n of 5⁹, which this call did not compute.
- **B-2 (Verdict, E9 reading 2 cell).** See the paragraph above: "holds in all four classes, test not vacuous" should not be recorded as a second candidate.
- **B-3 (§2 table, "E9 extension"; "Not done", third bullet).** "No benchmark file covers matched primes above 5000 within its stated range" is inaccurate: `research/paley-194-nsuniv-table.csv` has certified enclosures for 20 primes with 12 000 ≤ n ≤ 39 170, including the neighbours of all four extension NS orders. (The mission pointed B to that file for non-square orders only; the omission is understandable, the sentence is still wrong.) Filled by my run at 24373, 24413, 50593, 50741, 68917, 68993, 78121, 78137.
- **B-4 (§4.1 row "Pc (20, certified)"; §5.2; "Not done").** The Pc rows cover 19 primes; 29 was run in class P only. Against the certified brackets with 29 included the counts are 1 / 14 / 18 / 18 (T = 4), 0 / 2 / 14 / 17 (16), 0 / 0 / 4 / 17 (48 and 64), 0 / 0 / 0 / 12 (256), 0 / 0 / 0 / 3 (1024), each one more than printed in the columns where 29 fails. "(11/20 also against the certified brackets)" is 11 of 19, or 12 of 20. "Slice nonempty … among certified primes at 16 of 20 (empty at 41, 97 and 613)" is 17 of 20.
- **B-5 (§4.2, second bullet).** "At every extension square for every T ≤ 4096" has one exception: 71², τ = 1/4, T = 4096, z₋(0) = 35.9996 < 36 = θ₋.
- **B-6 (§1.1).** The lower end of "iff 1 ≤ m ≤ θ₊" (B3).

None of these changes the report's per-class readings. No recomputed value disagrees with the report.

## Cross-report consistency

| common fact | report A | report B | agreement |
|---|---|---|---|
| Statement of fixed-depth marked cancellation | Field-general proof draft; holds at squares at fixed depth; §3.1–§3.3 | Quotes `averaged-mark-35.md`: "through eligible primes and square orders"; treats it as an input, draws no conclusion | Consistent. Neither repeats the coordinator's "fails at squares". |
| Where it enters E9 and E13 | "The marked coordinates alone are what is used" (§3.2 item 2) | (9) → (10) through eq. (7) or (8); aB_T in bound (3) | Consistent, and both correct at source. |
| Marked coordinates at the same orders | Picard marks v^{(t)}_0, t ≤ 8, at 14 squares | v₀^{(T)} for T ≥ 4 at 30 squares | Ten common squares. At 229², 227², 701², 691², τ = 1/20, A's v^{(4)}_0 and B's `v0_t` (T = 4) and `v0_next` both equal my values to 2·10⁻¹⁷. No common prime or non-square order exists; I recomputed A's values at 5⁹, 17⁵, 113³ and B's at 13³, 5⁵, 29³, 5⁷ with one independent construction, and both agree with it. |
| Behaviour at squares at fixed depth | √n·z_{T,0} ≈ 0.12·T (averaged iteration), constant in r for r ≫ T | v₀^{(16)} = 0.011, v₀^{(64)} = 0.033–0.035 at 701², 691² (undamped) | Consistent: √n·v₀ = 5.2–5.5 and 16.3–17.0, against A's 4.99–5.59 at T = 32 and 16.3–17.0 at T = 128 (one undamped step ≈ two averaged steps). |
| Stationary marks at squares | 0.61–0.63 at r = 41 … 103, τ = 0.05 | "0.62–0.70" at T = 4096 over four floors | Consistent. |
| Stationary plus value | f̂_{+,τ}(0) = (r−1)/W + η, η ≈ τ | "stationary mark 1.3175·√n at 43², τ = 1/20" | Consistent: mine 1.31755. |
| Residue classes of r | N² is a co-clique for r ≡ 1 and a clique for r ≡ 3 (proved); smoothed mass on it bounded; norms agree to 3·10⁻⁴ | No difference in either row | Consistent. |
| Range of non-square orders | 5⁹, 17⁵, 113³ | Up to 5⁷; the text twice says 976 562 | **Inconsistent text in B** (finding B-1). |
| Lemma B | Proved | Upper half re-derived in §4.3 | Consistent; the lower half sharpens B's §4.3 observation. |

## Strategic assessment

*This section is my opinion as an auditing agent. It is not a finding.*

**(a) Open obligations, with the routes resting on each.**

| obligation | status after Round 196 | routes and calls resting on it |
|---|---|---|
| `cand:theta-plus-upper-primes` (U) | open, unchanged | σ = + ℓ² criterion; E13 plus score; the E9 minus row; (W) of Round 195. One obstacle. |
| `cand:theta-minus-upper-primes` (L) | open, unchanged | σ = − ℓ² criterion; E9 plus row (a restatement); E13 minus score (the contrapositive); E1 / d₋ / E15 of Round 195. One obstacle. |
| `cand:smoothed-spectrum-l2-primes` | holds on the range (primes to n = 10⁷, τ ≥ 0.002; three non-squares near n = 10⁶); **not implied by its conclusion in the class of even sign arrays (proved, both signs)**; open in the class with fixed-depth parity (floating evidence against); open at primes | Both halves, plus (P). What it adds to its conclusion is exact (Lemma C): no ℓ²-concentration of the weighted analytic centre f_{σ,τ}. |
| `cand:fixed-depth-marked-cancellation` | **statement to be corrected**: for fixed τ > 0 and t, v^{(t)}_0 → 0 and z^{(t)}_0 → 0 as q → ∞ through field orders q ≡ 1 (mod 4) (the note proves it over F_p and asserts quadratic extensions; non-square prime powers by reading), *together with* the vanishing of fixed-degree odd bulk means, which is what (P) needs beyond the marks. Status: proof draft `research/iteration-parity.md`, never in a record's own proof files, never audited; consistent with all numerics (order n^{−1/2} in every class, constant ∝ T at squares). | The step from the ℓ² criterion to (U)/(L); E9 (eq. (7)); E13 (B_T/T → 0); the conditional proof that ‖A₊‖₂ → ∞ at squares; 62 acceptance records as an inherited dependency. One obstacle. I do not propose a separate ID for the bulk half: it is a second consequence of the same odd-moment statement of the same draft. |
| `cand:prime-delta-scale`, `-matched-n` | measurements | E9's pass/fail pattern at primes (this round); stationary marks v₀ ≈ 2δ/√n (this round). |
| `cand:ns-delta-scale-sqrt-k` | post hoc description, untested | The marks at 5⁹, 17⁵, 113³ are these δ; after division by √k they lie inside the prime range. No new information. |

No new ID is proposed.

**(b) Routes to set aside.**

| route | obstacle |
|---|---|
| A proof attempt on the ℓ² criterion, either sign | Not known to be no stronger than the target; shown not derivable from the conclusion by any argument valid for all even sign arrays; its second input (P) is an unaudited draft. Keep it as a diagnostic: on all Paley-type data it tracks the target exactly (both signs at primes and non-squares; fails for + at squares, holds for − there). |
| E9 as a criterion | It is θ₊ ≥ X₊(0)/M_T: (L) restated, given the package. A named completing operation would be a different, stronger, untested hypothesis. |
| E13 for σ = − as a criterion | Contrapositive of (L); vacuous at squares and under (L) itself. |
| Squares as a discriminating test for (L)-side criteria | Third confirmation (Round 195; A §5.2; B): the minus side is tame at squares. Necessary, selects nothing. |
| Testing E9 / E13 on report A's counter-model families | E9's test is a θ-inequality and E13's slice exists only when θ₋ ≥ √(nW); nothing would be learned. |

*Does either half have a candidate first step whose hypothesis is known to be no stronger than the target implies?* **No.** The only rows that meet rule 2 after this round (E9 reading 2 at admissible depths, E13) meet it because they are the half itself, restated or contraposed; they contain no mechanism. The one row with content (the ℓ² criterion) does not meet it. I suggest the coordinator note that rule 2 as written does not distinguish a restatement from a reduction, and record such rows as "restatement".

**(c) Recommendation: hold.**

Reasons. (1) Neither half has an admissible first step (above). (2) Both remaining kinds of call would only keep the search moving: more evaluations of archive criteria (three rounds of them have produced one criterion with content and that one is now off the critical path), or more numerics on the ℓ² norm (flat over four decades; a fifth changes nothing). (3) A proof of (b), a parity-class counter-model, would not change the decision: the criterion stays off the critical path either way.

What would end the hold, in my view: a statement about primes that is *proved* to follow from the target (not merely unrefuted), has content beyond it being restated, fails at squares for the plus sign or holds there for the minus sign in both residue classes, and is tested at 5^k. None is on the table.

One item that is not a search call and that I therefore do not count as a recommendation to continue: the ledger's standing action "independently audit the convolution argument" of `research/iteration-parity.md`. Sixty-two records and every depth-T criterion of the archive lean on that draft, and this round showed that even its statement had drifted in the coordination layer. An audit would change the status of existing records, not of the target. Whether to spend a call on it during a hold is the user's decision.

Record corrections I recommend regardless: the statement and status of `cand:fixed-depth-marked-cancellation` (above); the status line of `cand:smoothed-spectrum-l2-primes` ((a)/(b)/(c) of the necessity section); E9 and E13 as restatements; the six findings on A and the six on B.

## Replay commands for the audit scripts

From the repository root, `.venv/bin/python -B` (numpy 2.3.5, scipy 1.16.3); nothing installed, no repository file modified. Single process each; the long ones were run in the background.

```sh
# core self-test: my arrays against theta.paley_sign and square_control.square_field_sign; two solvers (1 s)
.venv/bin/python -B research/paley-196-audit-core.py
# Propositions 1-3, Lemmas B-D, N^2 lemma (25 s)
.venv/bin/python -B research/paley-196-audit-models.py prop1 prop2 prop3 lemmas nsq > research/paley-196-audit-models.jsonl
# planted-subgroup probe, own random arrays (about 12 min); fixed-depth marks of the four exact families (1 min)
.venv/bin/python -B research/paley-196-audit-models.py planted > research/paley-196-audit-planted.jsonl
.venv/bin/python -B research/paley-196-audit-models.py marks > research/paley-196-audit-model-marks.jsonl
# norm ladder samples (15 s; 3 min; 5 min)
.venv/bin/python -B research/paley-196-audit-paley.py norms 2017 20021 200009 --tau 0.2 0.05 0.01 0.002 > research/paley-196-audit-norms-primes.jsonl
.venv/bin/python -B research/paley-196-audit-paley.py norms 2000029 --tau 0.2 0.05 0.01 0.002 > research/paley-196-audit-norms-1e6.jsonl
.venv/bin/python -B research/paley-196-audit-paley.py norms 20000033 --tau 0.2 0.05 > research/paley-196-audit-norms-1e7.jsonl
.venv/bin/python -B research/paley-196-audit-paley.py norms 701^2 --tau 0.01 0.05 --solver newton > research/paley-196-audit-norms-701sq.jsonl
# parity and marked coordinates (8 s; 4 min including the 5^9 field build)
.venv/bin/python -B research/paley-196-audit-paley.py parity 229^2 227^2 701^2 691^2 --tau 0.05 > research/paley-196-audit-parity-squares.jsonl
.venv/bin/python -B research/paley-196-audit-paley.py parity 1953157 5^9 17^5 113^3 2017 --tau 0.05 > research/paley-196-audit-parity-ns.jsonl
.venv/bin/python -B research/paley-196-audit-paley.py norms 5^9 17^5 --tau 0.05 >> research/paley-196-audit-parity-ns.jsonl
# report B: E9 (3 min) and E13 (25 s)
.venv/bin/python -B research/paley-196-audit-e9e13.py single389 > research/paley-196-audit-e9.jsonl
.venv/bin/python -B research/paley-196-audit-e9e13.py e9 41^2 43^2 13^3 5^5 853 2213 29^3 5^7 24373 24413 50593 50741 68917 68993 78121 78137 >> research/paley-196-audit-e9.jsonl
.venv/bin/python -B research/paley-196-audit-e9e13.py e13 101 --tau 0.25 0.05 --depths 7 16 32 64 > research/paley-196-audit-e13.jsonl
.venv/bin/python -B research/paley-196-audit-e9e13.py e13 401 --tau 0.01 --depths 7 64 >> research/paley-196-audit-e13.jsonl
.venv/bin/python -B research/paley-196-audit-e9e13.py e13 977 2833 --tau 0.01 0.001 --depths 7 64 256 >> research/paley-196-audit-e13.jsonl
.venv/bin/python -B research/paley-196-audit-e9e13.py e13 5^3 13^3 41^2 43^2 --tau 0.05 0.01 --depths 16 64 >> research/paley-196-audit-e13.jsonl
```

The comparisons with the two reports' raw rows, the recounts of report B's tables, the d₊(512) check at `cliques:1000` and the search of the acceptance records were done with short inline scripts that read the saved files; they are described in the tables above and write nothing. The repository tests (`python3 -B -m unittest discover -s tests -p 'test_*.py'`, 17 tests) pass after the audit; the only tracked files shown as modified are the five that were already modified before it started.

## Not checked

- **The fixed-depth draft `research/iteration-parity.md` was not audited**, nor its citations (Katz; Rojas-León), nor `research/vanishing-floor-38.md` beyond §1, nor `research/parallel-depth-window-30.md` beyond the quoted lines. A17 and A14 are readings.
- **No certification.** Everything of mine is float64 with stationary residual ≤ 10⁻¹⁰; LPs are HiGHS in float64 without dual certificates.
- Report A, not recomputed: the rungs 2·10⁶ and 5·10⁶ of the ladder, two of the three primes at 10⁶ and at 10⁷, τ = 0.01 and 0.002 at 10⁷; parity quantities at τ = 0.01 and at 17 of the 21 primes; squares with r ≥ 229 for the norms except 701²; the random arrays with the report's seeds; the `lex` and `twocopies` rows beyond r = 97 for the norms; §6 beyond p = 9413 and 97²; the heuristic Gaussian formula of §2.6; `research/paley-196-l2nec-tables.md` row by row (aggregates recomputed from the jsonl files instead); `-reduction-check.jsonl` and `-seesaw-check.jsonl` (I redid those checks rather than reading them).
- Report A, exact θ by LP only for small sizes: `cliques` h ≤ 30, `balanced` h ≤ 20, `twocopies` r ≤ 41, `lex` r ≤ 13. Beyond that the values rest on the proofs.
- Report B, not recomputed: E13 at 53 of 61 orders and at the plus sign beyond 41², 43²; E9 at 45 of 61 main-grid orders and at the extension squares other than through the report's own rows; `research/paley-196-e9e13-tables.md` row by row; the Arb checker of `research/critical-shell-44.md`.
- The accuracy of the floating benchmark `research/paley-194-pscan-paley.csv` and the certificates behind `research/paley-194-nsuniv-table.csv` and `data/theta-certified.csv` were taken as given.
- The planted-family statements are two seeds per size at one floor and depth ≤ 512; nothing about them is proved.
- I did not check the scripts of either call line by line for anything other than the definitions they implement.

## Verdict

An agent audit; not human acceptance, not mathematical certification. The target is open and unchanged.

- **Report A (`l2-criterion-necessity`): accept with listed corrections** (A-1 to A-6; all are wording, one count and one rule deviation in a reading). Propositions 1–3, Lemmas A–D and the N² lemma are correct as proved; every number I recomputed agrees. Verdict (i) is right for the class in which the question was posed; for the admission rule the record should read "not known to be no stronger than the target; not implied in the class of even sign arrays (proved); open with fixed-depth parity and at primes". Verdict (ii) is right: the parity input is an unaccepted, unaudited, field-general draft, and the coordinator's paraphrase was wrong about squares. Verdict (iii) is supported.
- **Report B (`l-criteria-e9-e13`): accept with listed corrections** (B-1 to B-6: a wrong range figure, an inaccurate statement about available prime benchmarks, three off-by-one counts, one exception to an "every", one unjustified lower end). Its per-class readings stand: neither row fails at squares; E13 is vacuous there; E9's plus test is a weak filter at squares and at primes is the inequality θ₊ ≥ X₊(0)/M_T. E9 should be recorded as (L) restated, not as a second candidate.
- **Overall recommendation: hold.** Neither half has a candidate first step whose hypothesis is known to be no stronger than the target implies. No next search call is recommended.
