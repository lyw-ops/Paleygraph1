# Independent audit of R341 line D (Burgess short sums against the free codegree completion C16)

Role: independent auditor of R341 line D (Claude Opus subagent with repository access, no part in the round). This is an agent assessment, not human acceptance or mathematical certification. Audited report: `research/claude-burgess-free-completion-341.md` (SHA-256 `8186e0c6...2c70`). Worker scripts: `research/paley-341-burgess-*.py`. Brief: `coordination/missions/round-341/audit-d-341.brief.md`. Sources opened: `research/fourier.md`, `research/native-claude-audit-202.md`, `research/claude-route-status-audit-332.md` (rows A10, C16, C17, filters 1 to 13), `coordination/roadmaps/psd-fourier-reassessment-after-r217.md`, `research/gpt-clique-supported-completion-dual-208.md`, `research/gpt-odd-subgroup-indicator-deficit-209.md`, `research/gpt-bounded-coset-rectangular-audit-210.md`, the R213, R214 and R331 notes, the R340 and R341 line A audits (stop-rule defects), and the line A report for M1 and RNC.

Labels: [P] checked by derivation here; [N] numerical (exact integers or binary64 as stated); [L] literature.

## 0. Verdicts per claim

| Claim | Verdict |
|---|---|
| 1. Target S1 and line plan | S1 is correctly stated, correctly equivalent to the coset-average form, and false at q = r^2 (confirmed numerically: M_1(F_r^*)/q = 0.980 at q = 9409, about 1 - 2/r). It passes filters 1 to 12. It is **not fully new**: the psi = 1 clique-subgroup case, the identity (5.1) and the profile form are already in R209 (1)-(2) (correction N1). **S1 does not pay toward (G) on its own**: the chain S1 + S2 + S3 -> Conc_K -> C16 is not a proved implication, because S3 is not formulated precisely and the deduction of Conc_K from it is not given (correction P1). **The numerical stop clause (ii) is defective**: as written (primes up to 10^5, no lower bound on p) it is already met by existing data at bounded index d (correction R1). Clause (i) passes the known-tools test. |
| 2. Lemma 1 | Proved. Elementary (Schur product); sharp at squares, confirmed numerically (LP optimum at q >= 841 is the subfield dual with sum f^2 = r - 1 = theta_+). |
| 3. Lemma 2 | Proved (the constant can even be improved to 1 - 3 eps eta/2). Correctly labelled as a localization equivalent to C16 (the R202 interior-mass equivalence with the small-density part removed); no progress on C16. |
| 4. Partial results | Lemma 3(a)-(c) proved; Proposition 4(i) and 4(ii) proved. 4(ii) gives "at most 64/(1-delta)^2 failing characters per subgroup", correct but weak (S1 needs zero). |
| 5. Barrier | Proposition 5 proved for the class exactly as stated (only (5.1), trivial bounds, and one uniform sup bound B off G union {0}). The class is narrow: it is barred whatever B is short of B^2 <= 2m, which even the true sup of the shifted sums is not expected to meet; so it bars sup-bound arguments, not Burgess-type methods as such (correction B1). Proposition 6(i) is trivial and correct. Proposition 6(ii) is proved only for P = 2x^2 - 1 (where it is Proposition 4(i)); the claim that **every** fixed-polynomial positional bound stops at |G| = sqrt(p)/2 is not proved (correction B2). The Remark (|N(J^2 - p)| >= p^(phi(e)/2)) is proved and numerically confirmed. |
| 6. Numerics | Replayed and independently recomputed. c_free/p figures confirmed at 12 primes (0.0608 to 0.0741). Square comparison confirmed and sharpened: the proved square floor is attained up to 1e-4 for q >= 841, but at q <= 529 squares are **not** separated from primes (c_free(121)/121 = 0.0665 < c_free(113)/113 = 0.0741). Window maximum for p <= 10^4 is **0.9136** (p = 2953, d = 9), not 0.893: the worker's figure came from every third prime (correction D1). |
| 7. Correction to the brief | Half confirmed: R213 and R214 applied Burgess-type inputs (FKMS Type II with Heath-Brown-Pierce; Pierce-Xu) to clique duals of the completion (C17). **R331 route 1 is not on C16 or C17**: it bounds compressions of chi(x - y) to additive progressions as a necessary condition on RNC candidates (C24 line) (correction H1). |

## 1. Is S1 the right target, and does it pay?

**Definitions checked [P].** W, f, D_-, H_k and c_free = max_W E_w H match `research/fourier.md` (positive side: f vanishes where chi(1-t) = -1) and the R202 audit, "Consequence for subsequent work". The completion formula theta_+ <= 2 + sqrt(p/2 + 4c) is in the R217 reassessment roadmap; c <= (1/8 - delta')p gives theta_+ <= 2 + sqrt(1 - 4 delta') sqrt p, which is (G). Identity A and c_free <= (p/8)(2 Lambda - 1) + 1 are correct (the w(0) terms: H_0 is about -3p/8 and beats the +p w(0)/8 coming from the k = 0 slot, so the bound holds).

**Chain.** The worker's chain is S1 -> S2 -> S3 -> Conc_K -> C16 -> (G). Only the last two arrows are proved (Lemma 2 and the completion formula). S1 by itself gives, through Lemma 3(c), a saving on the class W_G of duals whose f is supported on one subgroup G in the window. That class is not where the prime optimizers live: the solver optima are spread (max density n w(k) between 4.4 and 9.1 at my 12 primes, matching the worker's at most 9.4). So S1 alone pays nothing toward C16.

**Correction P1 (substantive).** The step S3 ("concentrated near-real mass forces correlation with such cosets") is not stated as an inequality, and the deduction "S1 + S2 + S3 imply Conc_K" is not given. The deduction is not routine. Lemma 3(c) works because f supported on G forces w to be a mixture of coset-uniform measures, so only coset averages enter. A measure that merely correlates with a coset can still put its mass on the near-real part of the coset, and the coset average then says nothing about it. For the chain to work, S3 would have to give approximate support of f on a window subgroup, in a quantitative sense controlling Ob(f). That is an inverse theorem for the whole concentrated part of C16. It is the same kind of statement that filter 13 records as a restatement when it is made for U(c) ("approximate-inverse and inverse-theorem forms"). The worker says S3 is "the crux of C16" and "not a Burgess statement", and that is accurate; it should also say that the line-D plan has no proved route from S1 to C16. The honest status is: S1 is a well-posed, open sub-statement of a reduction whose main step is open and unformulated.

**Novelty (filter 13) and correction N1.** S1 is not a restatement of C16, U(c), RNC or M1, and it is a family statement of the kind row A10 says was never formulated. It is not entirely new on record, though. R209 (`research/gpt-odd-subgroup-indicator-deficit-209.md`, section 1, (1) and (2)) already has:
- the identity sum_c chi(c) F(c)^2 / k = sum_{a != 1} tau(a) - 1 for a subgroup L, which is (5.1) with psi = 1;
- the profile form sum_{a in L \ 1} tau(a) = p + 1 - 2k - 2 ||Mv||^2, where ||Mv||^2 is the nonsquare share. This is the worker's "profile form" of S1, with the exact constant.
- the observation that saturation of the indicator score is equivalent to the signed mean of tau over L tending to +1. That is S1's psi = 1 quantity on clique subgroups.

R209 and R210 also prove fixed gaps for odd-order clique subgroups at p = 5 mod 8 (limsup |L|/sqrt p <= (1/2) sqrt(14/15), which is below the Hasse threshold, so Proposition 4(i) then gives S1-type savings for them), and for bounded unions of cosets. The worker cites R209 only for the indicator rows and presents (5.1) and the profile form as [P] new. The new parts of S1 are the twisted characters psi, non-clique subgroups, p = 1 mod 8, and the coset-average reading.

**Filters 1 to 12.** Confirmed as stated by the worker: S1 fails at squares (filter 1); it is a growing family (filter 2); it concerns actual cosets (filter 3); it is not a clique-shape statement (filters 5, 6); filter 12 caps the route at an intermediate bound, which the worker acknowledges. One further remark. For a non-clique G, S1 asks for more than W_G needs, because it drops the zero constraints on G intersected with D_-. That is harmless for a sufficient condition, but it is why S1 is false for bounded index, where the coset average of a few characters can be near 1. The worker does exclude bounded d (S2).

**Failure at squares [P, N].** At q = r^2 and G = F_r^*, the annihilator coordinates all equal +1 (R202 audit, square control), so the coset average is 1. Numerically, `paley-341-audit-burgess-cfree.py` computes M_1(F_r^*)/q exactly: 0.843 (q = 121), 0.935 (841), 0.966 (3481), 0.980 (9409), consistent with M_1 = q - 2r + O(1). A useful extra observation from (5.1): at squares the whole sum comes from the shifts c in G, since (1/m) sum_{c in G} chi(c) S_G(c)^2 = S_G(1)^2 = (r - 2)^2.

**Stop rule.**
- Clause (i) (S1 neither proved nor reduced to a published estimate within one more round) passes the test the R340 and R341-A rules failed. Known tools give M_psi(G) <= 2 sqrt(p)(m - 1) (Hasse; at least p - 2 sqrt p on the window), <= p + 1 (|X| <= 1), and Gong's Theorem 2 (max |S_G(c)| < sqrt p) is a sup bound inside the Proposition 5 class. None reaches (1 - delta)p on the window, and there is no perturbation parameter that would let the continuation condition be met trivially. The phrase "reduced to a published estimate with checked hypotheses" should say "a published theorem", so that a reduction to a published conjecture does not count as continuation.
- **Correction R1 (substantive): clause (ii) is defective.** It reads "max over the window of M_psi(G)/p >= 0.95 at primes in at least three different dyadic ranges, primes up to 10^5", with no lower bound on p. For small p the window d in [sqrt(p)/8, sqrt(p)] contains bounded indices, where M/p near 1 is the generic behaviour (a coset of d near-real Jacobi frequencies among about n/d cosets). My full scan of all 4783 primes p = 1 mod 4 up to 10^5 finds window maxima >= 0.95 at:
  - p = 37, 41, 53, 61 (d = 1, range [2^5, 2^6));
  - p = 113 (d = 2, [2^6, 2^7));
  - p = 181 and 229 (d = 2, [2^7, 2^8));
  - p = 601 (d = 4, [2^9, 2^10)).

  That is four dyadic ranges, or three with d >= 2, so the clause is already met by data that say nothing about S1. For p >= 1024 the window maximum never reaches 0.95, and it falls steadily by dyadic range: 0.893, 0.914, 0.835, 0.779, 0.772, 0.638, 0.505 (range [2^16, 2^17), p up to 10^5). This decay is what a random model predicts as d_min = sqrt(p)/8 grows. The square signature is 1 - 2/sqrt q, which is above 0.94 for q >= 1024. A sound clause is "p >= 2^10 (or d >= 10) and M/p >= 0.95", or better "M/p >= 1 - C/sqrt p for a fixed C along a cofinal sequence"; the threshold must be compared with the bounded-index background.

## 2. Proofs, line by line

- **Identity A [P]. Proved.** Parseval with g = s*s, (s*s)(1) = n - 1, 2(s*s)(t) = tau(t) - 2 for t != 1, and sum_{t != 1} f(t) = n w(0) - 1 give p E_w X^2 = n + Ob(f)/2 - n w(0) exactly. Checked to 1e-10 at the theta_+ and c_free LP optima at p = 101, 401, 1009 and 2017 (identities script, part D).
- **Lemma 1. Proved.** f^2 is feasible: its transform is a convolution of nonnegatives, f^2(1) = 1, and it vanishes on D_-. So sum f^2 <= theta_+, and Parseval and Cauchy-Schwarz give the rest. The equality case at squares is confirmed: for q >= 841 the LP optimum has sum f^2 = n w(0) = r - 1 and density r - 1, which is the subfield dual. Numerically at primes, sum f^2 is about 2.9 to 3.6, against theta_+ = 13.9 to 31.0. The lemma is elementary; I did not search for priority.
- **Lemma 2. Proved.** E X^2 <= 1 - eps(1 - w(S_eps)) uses (1 - eps)^2 <= 1 - eps, and w(S_eps \ Big_K) <= K |S_eps|/n. Under Conc_K with K mu' <= eta/2, one actually gets 1 - 3 eps eta/2 + o(1), stronger than the stated 1 - eps eta/2. The arcsine count (2/pi) arccos(1 - eps) is correct (X_k = cos of a uniform angle). The converse (C16 implies Conc_K for all K and small eps) holds, because c_free = (p/8)(2 Lambda - 1) + O(sqrt p). With K = 0 it is exactly the R202 interior-mass equivalence. Lemma 2 is a localization, as the worker says.
- **Lemma 3. Proved.** (a) sum_{k in C_psi} k(t) = d psi(t) 1_G(t). (b) For k != 0, sum_{t != 1} tau(t) k(t) = p(2X_k^2 - 1) + 1, and the k = 0 value is 2. Checked at p = 101, 401, 1009 and 2017 for every subgroup with m <= 1100 and every psi; maximum error 3e-9 (part C). (c) A positive-definite f restricted to G is a nonnegative combination of characters of G with total weight f(1) = 1, so Ob(f) <= max_psi M_psi(G). The error term needs n w(0) = sum_{t in G} f(t) <= m = O(sqrt p), which holds on the window.
- **Proposition 4. Proved.** (i) Hasse with m - 1 terms. (ii) Parseval on G gives sum_psi |.|^2 = m sum tau^2 <= 4 p m^2, then Chebyshev. Both stop at m about sqrt(p)/2, as stated in (iii).
- **(5.1) and the structural fact. Proved** and checked in exact integers at every subgroup of Q at p = 101, 401, 1009 and 2017 (part B): sum_c S_G(c)^2 = pm - m^2; sum_c chi(c) S_G(c)^2 = m sum_{t in G \ 1} tau(t) - m; S_G(1/h) = chi(h) S_G(h); and the profile form. The twisted version holds to 1e-9. The second identity is Gong's Theorem 4 [L]; the psi = 1 case is R209 (2) (N1).
- **Proposition 5 (barrier). Proved for the class as stated.** The adversarial profile (B^2 on square cosets off G; arbitrary s_1 = S_G(1)^2 <= m^2 on G) meets every constraint of the class. Its value is p - 2m + 1, because the G-terms cancel exactly against the total, and this is (1 - o(1))p once B^2 >= 2m(1 + O(m/p)).

  **Correction B1 (scope).** The class allows only a uniform sup bound off G union {0}. The mean of S_G(c)^2 over c is about m, and the profile is constant on the 2d cosets of G, so B^2 <= 2m(1 + o(1)) is not expected to hold for any actual subgroup (a random model gives a sup of order m log d). So the proposition says that sup-bound arguments cannot prove S1 at all. That is correct and worth recording. It does not bar Burgess-type or sum-product methods used for anything other than one sup bound: amplification, moments of S_G over c, bilinear Vinogradov-Karatsuba forms (Gong's route), or energy bounds applied to the profile. "Bars Burgess-type and Weil-type sup bounds" is accurate; "this method class cannot prove S1", read as a barrier for line D's tool family, is not. Also, the stated converse "unless B^2 <= 2m" is only the necessary direction. With the trivial bound s_1 <= m^2, even B^2 < 2m does not give S1 (the c in G term can contribute up to m^2, which is at least p/4 on the window), so a sufficient criterion also needs |S_G(1)| <= (1 - c) sqrt p.
- **Proposition 6.** (i) Proved and trivial. (ii) The error estimate (1/d) sum_{C_psi} P = E P + O(m C_P/sqrt p) is proved, given R202 (3).

  **Correction B2.** The conclusion that the fixed-polynomial positional method "reaches no further than the Hasse range" is proved only for P = 2x^2 - 1, where it is Proposition 4(i), with C_P = 2 sharp by Sato-Tate for the Legendre family. For a general majorant P >= 2x^2 - 1 the method succeeds at m = c sqrt p if E P + c C_P < 1. The only general lower bound on C_P I can derive is the L2 one, C_P^2 >= about 2 Var(P) (Parseval over Q). That bound does not exclude c > 1/2: for P = 2x^2 - 1 it gives C_P >= 1, and so E P + C_P/2 = 1/2. Whether some fixed P extends the range past sqrt(p)/2 is open; the claim should be stated as [N]/heuristic or proved by a sup lower bound for every admissible P.
- **Remark (Jacobi norm). Proved.** p splits in Q(zeta_e), v_P(J) is in {0, 1} with v_P(J) + v_P(J-bar) = 1, and v_P(J^2 - p) = v_P(J), so |N(J^2 - p)| >= p^(phi(e)/2). Numerically, the log slack of sum over each Galois orbit of log|J^2/p - 1| + (phi(e)/2) log p is at least 5.26 at all e | p - 1, e > 2, for p = 101, 401, 1009 and 2017 (part E). It is correctly placed outside line D, and as the worker says it is short of S1 by a factor sqrt p in the geometric mean.

## 3. Numerics

Scripts (auditor, independent of the worker code; repository `.venv`, numpy 2.3.5, scipy 1.16.3):

| Script | SHA-256 | Content |
|---|---|---|
| `research/paley-341-audit-burgess-subgroups.py` | `702750185fe5585867a11f954b08c90781dc8e0d1b808220441832e6c9e47efc` | all 4783 primes p = 1 mod 4 in [13, 10^5]; exact tau table (FFT correlation, rounded, residual < 1e-6, Hasse and tau(1) = -1 asserted); M(m)/p on the window and at d = 2..16 (binary64 DFT over G) |
| `research/paley-341-audit-burgess-summary.py` | `f15b2b9c3f2f812d475ccb141ca9aefcdfc37a8f97d9dc4eef2afe57ea65da74` | summary by dyadic range |
| `research/paley-341-audit-burgess-cfree.py` | `4bfb75d8935c3fa599333b8c02e9a1a7fbafb8e05ec24ffea672679a8835dd78` | c_free LP at primes and at q = r^2 (own GF(r^2) model, direct cosine sums, HiGHS, primal and dual residuals); exact M_1(F_r^*) at squares |
| `research/paley-341-audit-burgess-identities.py` | `f668755528de08b488b3f2a0bac415caf1ceea3e1d70d0fc40de4ac2a0c7e331` | exact identity checks A and B, binary64 checks C, D and E |

Outputs (scratch files; hashes include a trailing shell timing line in the last two): subgroup scan `6c1ff7e9...d0c28f`; c_free `ae3c6034...a28f`; identities `bb475ee4...7619`.

**Replay of worker scripts.** `paley-341-burgess-cfree-scan.py` at p = 113, 1009, 2017, 6029 and 9001 reproduces my values to all printed digits, and 401 reproduces the R202 certified 0.072568. `paley-341-burgess-subgroup-sums.py` at 1481, 2281 and 2953 agrees with my scan (2281: 0.795; 2953: 0.914 in the (n/64, n/8] bin). What the worker scripts test: the binary64 dual LP at one vertex optimum (the optimum is not certified as unique, so "the optimizers are spread" is a property of the solver vertex, not of the whole optimal face), and the S1 sums for subgroups of Q. They do not test S2 (unions of cosets), S3, or any feasibility-constrained W_G.

**c_free/p [N, binary64; primal residual <= 1e-10, dual residual <= 4e-5].** 113: 0.07412; 401: 0.07257; 1009: 0.06083; 2017: 0.06435; 3001: 0.06492; 4001: 0.06215; 5009: 0.06280; 6029: 0.06128; 7001: 0.06415; 8009: 0.06147; 9001: 0.06483; 9949: 0.06488. All lie in the worker's [0.053, 0.075] and are about 1/16. Max density n w(k): 4.4 to 9.1; mass on X^2 >= 0.81: 0.53 to 0.64.

**Squares [N].** c_free(q)/q against the proved floor 1/8 - (q+1)/((r+1)q):

| q | c_free/q | floor |
|---|---|---|
| 121 | 0.0665 | 0.0410 |
| 169 | 0.0930 | 0.0531 |
| 289 | 0.0787 | 0.0693 |
| 529 | 0.0852 | 0.0833 |
| 841 | 0.09267 | 0.09163 |
| 1681 | 0.10170 | 0.10118 |
| 3481 | 0.10858 | 0.10833 |
| 6241 | 0.11264 | 0.11250 |
| 9409 | 0.11489 | 0.11480 |

From q = 841 the LP optimum is the subfield dual. The square comparison ("at least 0.115 near 10^4") is correct. At q <= 529, however, squares and primes overlap (121 against 113), so the separation is asymptotic, not visible at every size.

**Subgroup sums [N].**
- Over all 529 primes in [1000, 10^4] (410 with a divisor in the window), the window maximum is **0.9136** (p = 2953, m = 164, d = 9). The worker's 0.893 (p = 1481, d = 5) used every third prime (D1).
- Over [sqrt(p)/2, 2 sqrt p) the maximum is 0.7953 at p = 2281, as the worker found.
- Fixed index, 1000 <= p <= 6000: d = 2..16 give 1.000, 0.998, 0.974, 0.985, 0.951, 0.896, 0.834, 0.914, 0.835, 0.614, 0.795, 0.572, 0.580, 0.619, 0.551. The worker's d = 2..5 values are confirmed; the worker's "0.87 at d = 6" is 0.951 on the full prime set.
- Up to 10^5 the window maximum by dyadic range is given in Section 1 (R1). The data support S1 and show no trend toward 1; as the worker says, they cannot separate a fixed saving from a slow decay.

## 4. Literature [L]

Public pages only; no repository content was sent.
- **Bourgain's problem.** Gong, "An elementary approach to character sums over multiplicative subgroups" (arXiv:1401.4618, Integers 2016), states as an open problem of Bourgain a nontrivial bound for sum_{x in H} chi(x + a) with |H| about sqrt p. His Theorem 2 gives max_a |.| < sqrt p for every H, which is nontrivial only for |H| > p^(1/2 + eps). His Theorem 4 is the identity sum_a |sum_{x in D} chi(x + a)|^2 = p|D| - |D|^2, the second half of (5.1). So nontrivial bounds for individual shifted-subgroup sums at |H| about sqrt p are open. This confirms that the sup-bound inputs of Proposition 5 are not even available in the window.
- **Shkredov-Vyugin** (Mat. Sb. 2012, arXiv:1102.1172): intersection bounds for shifts of subgroups by Stepanov's method, and |R +- R| >> |R|^(5/3) for |R| << p^(1/2). This is consistent with the worker's citation.
- **Bourgain-Glibichuk-Konyagin and Heath-Brown-Konyagin** bound additive character sums over subgroups; they are not multiplicative-character or trace sums. I found no application to sums of Legendre-family traces over a subgroup. de la Breteche, Sha, Shparlinski and Voloch (arXiv:1509.03009) prove Sato-Tate on average for thin families with parameters in product sets and geometric progressions; I read only the abstract, and it does not state a per-prime result at subgroup size sqrt p.
- I found no statement of S1, of its coset-average form, or of the barrier. This means not found; it does not show that none exists.

**The worker's correction to the brief (claim 7).** R213 (`gpt-signed-translated-interval-columns-213.md`: FKMS Type II plus Heath-Brown-Pierce Theorem 1.4) and R214 (`gpt-prime-quadratic-image-clique-intersection-214.md`: Pierce-Xu Theorem 1.1) are confirmed as Burgess-type inputs on clique-supported duals of the completion (row C17, the clique subclass of C16).

**Correction H1.** R331 route 1 (`gpt-five-routes-331.md`, section 1, and its audit) is not on C16. It bounds ||1_I chi(x - y)/sqrt(p) 1_I|| on additive progressions as a necessary condition on RNC candidates (C24 line), and the R332 table lists it as a near-clique diagnostic. (R218 also used Burgess on additive progressions, in the delayed-window line.) The correct statement is: Burgess-type inputs were applied to C17 in R213 and R214, and never to non-clique duals of C16.

## 5. Effect on the record (docs/ROUND_REVIEW.md sense)

Line D removes no recorded obligation and weakens none. C16 is unchanged: the missing input is still a strict limsup saving at primes, now localized by Lemma 2 to the concentrated part, which is an equivalent form. A10 is unchanged: it records a withdrawn per-sum obligation, and S1 is a new open family formulation, neither proved nor refuted. C17 is unchanged.

What line D adds:
- Lemma 1 and the localization Lemma 2;
- Lemma 3 (S1 gives a saving on W_G);
- S1 for m <= (1/2 - kappa) sqrt p, together with R209 for odd clique subgroups;
- a barrier for sup-bound arguments, scoped as in B1;
- the Galois-orbit norm bound;
- c_free/p data at 117 primes (about 1/16, against the 1/8 benchmark and the 1/192 cap of filter 12).

Proposed record entry: "C16: open; new open sub-statement S1 (window subgroups and characters), not known to pay without an unformulated inverse step S3; numerical clause of its stop rule to be replaced (R1)."

**Lines A and B at primes (context only).** Theorem W and its corollaries (M1 with c_0 < 1 - 1/sqrt 2; RNC for eps_0 < (2 - sqrt 3)/4) bound the size of additive near-cliques. In particular a clique subgroup has m <= sqrt(p/2) + O(p^(1/4)), which is above the Hasse threshold sqrt(p)/2, so the size bounds alone do not bring any window subgroup into the range of Proposition 4(i). There is one partial contact. Corollary S of line A, applied to A = G (S(G) = m S_G(1)) and to a nonsquare dilate of G, should give |S_G(1)| <= (1 - c) sqrt p for |G| <= 4 sqrt p, under the hypotheses of Corollary S as corrected (C1, C2). That bounds the on-G term S_G(1)^2 of (5.1), which is the term that carries the whole sum at squares. It does not control the off-G profile, and Proposition 5 shows that the off-G part alone can still reach p - o(p). I have not checked the Corollary S hypotheses for every G, so this is a suggestion, not a result. None of the line A or B results bears on the inverse step S3, which concerns spectral measures on characters, not point sets.

## 6. Judgment

The mathematics in the report is correct: Identity A, Lemmas 1 to 3, Proposition 4, the identity (5.1), the Proposition 5 construction and the norm Remark all check line by line and numerically. Two statements are scoped too broadly: Proposition 5 bars sup-bound arguments, not the Burgess and sum-product family (B1), and Proposition 6(ii) does not prove that every fixed-polynomial bound stops at sqrt(p)/2 (B2). Part of what is presented as new is in R209 (N1), and the claim about R331 is wrong (H1).

The substantive problem is the line plan. S1 is a well-posed, plausible, open statement, consistent with all the data up to 10^5, and the first family statement of the A10 kind with twisted characters. But it does not pay toward C16 or (G) unless S3 is formulated and proved (P1). S3 is an inverse theorem for the concentrated half of C16, outside the tool family, and the report gives neither its statement nor the deduction from it. In addition, the numerical stop clause is already met by bounded-index data at small primes (R1), so it cannot serve as written.

Outcome (C) with a narrow (B) is the right classification. I would record S1, Lemmas 1 to 3, Proposition 4 and the scoped barrier as the state of line D. I would not assign another round to S1 alone unless S3 is first stated as a precise inequality from which Conc_K follows together with S1 and S2. If S1 is pursued anyway, its stop rule needs clause (ii) replaced as in R1, and clause (i) should require a published theorem.
