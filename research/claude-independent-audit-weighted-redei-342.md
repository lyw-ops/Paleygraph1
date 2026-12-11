# R342 line B2: independent audit of the anchored Redei minor and the support-restricted weighted edge

Auditor: Claude subagent, independent auditor of round 342, line B2, 2026-12-11. This is an agent audit. It is not a human acceptance and not a mathematical certification. Brief: coordination/missions/round-342/audit-b2-342.brief.md. I took no part in the round. I read the worker brief, the R341 line B report and both of its audits, the R341 line A report (Sections 4.7 and 8) and its audit (Sections 2.3 and 6), R325 Sections 0 to 6, R324 Section 2, the route-status audit of R332 (filters and rows A4, B3, C24), the R341 acceptance and coordinator record, and docs/ROUND_REVIEW.md. Every step below was rederived from these sources; I did not take the worker's or the coordinator's summaries on trust.

Under audit: research/gpt-weighted-redei-342.md, SHA-256 e38bfbc80f84abbb73dff2645b09fb36f016cc65c3aab5080da270f4e587cc6e (GPT Astra, one call, no repository access). From "## 1. Result" to the end it is identical to the raw output coordination/drafts/round-342-gpt-weighted-redei-raw-output.md (SHA-256 6291d597119e4f38929d0d0bd62f5a765a45d845354249b5f408173926a0f28e); checked with diff.

Labels: [P] verified by my own derivation; [N] finite computation; [C] cited.

Notation: p = 1 mod 4 prime, r = sqrt p, chi the quadratic character, T = [chi(x-y)/r] on F_p, D = D_+ = {x : chi(x) = chi(1-x) = 1}, M = T_D, T_A the compression of T to A, S(V) = sum_{x,y in V} chi(x-y), H(V) = sum_{a,x,y in V} chi((a-x)(x-y)(y-a)), (v)_3 = v(v-1)(v-2), t = floor(0.99 r).

## 0. Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Main theorem: for large p, every A in D with \|A\| <= 1.03 r and every complex f on A, \|<f, M f>\| <= (199/200)\|\|f\|\|^2; mask bound (4) | **Confirmed, with an addition.** The proof is complete and correct. The set (complex-amplitude) version holds for **every** prime p = 1 mod 4, not only for large p, and for every A in F_p, not only in D (Section 2.4). The mask version is proved for large p only, with a large implicit threshold (Section 1.4). |
| 2 | Anchoring (Section 4.2): the minor after inversion gives the signed triangle estimate (2) | **Confirmed.** The identity is exact (also checked in integers) and classical in substance: it is the descendant construction of the Paley two-graph. The hypotheses of (1') are met in every anchor chart. |
| 3 | Weighted first step (3): \|H(h)\| <= 0.88 s^3 + O(r^2) for 0.995 r <= s <= 1.03 r | **Confirmed.** The sampling step is exact in expectation; the error term is O(r^2) uniformly, with a large constant (about 4800 r^2 from Chebyshev). |
| 4 | Conversion (Section 4.4) by the second and third traces, both signs, every complex amplitude | **Confirmed.** Constants checked: 0.966206 against 0.961600. |
| 5 | Stop rule and that known tools cannot meet it; record correction; square control; filters | **Confirmed with corrections of scope.** The stop rule is sound and met. The record correction is right, but it corrects the R341 acceptance and coordinator record (and the line B second audit, Section 7), not the line A audit, whose Sections 2.3 and 6.1 already state the restriction. Square control confirmed exactly at q = 25 to 361. Filters 1 to 13 passed; filter 4 is not triggered (Section 4). |
| 6 | Open lemma (6), its payoff and square check | **Confirmed as stated (open, not proved).** Payoff and square check correct; the O(p^(-1/2)) term has constant about 8 at \|A\| = 2r. Diagnostic at p = 4001: largest value found 0.205 of the bound (finite evidence only). |

No error was found in the mathematics. Substantive corrections and additions:

- **E1 (explicit range, addition).** Evaluating (1') exactly at finite p, the proof of Sections 4.1, 4.2 and 4.4 gives ||T_A|| <= 0.995 for every A in F_p with |A| <= floor(1.03 sqrt p) at **every** prime p = 1 mod 4: by exact evaluation for p <= 60000, and by a closed-form estimate for sqrt p > 207 (Section 2.4). No sampling is needed for sets. So the main theorem holds with p_0 = 5.
- **E2 (mask version).** The mask bound (4) for non-indicator h needs the sampling step of Section 4.3, whose Chebyshev error is about 4800/r against a margin of 0.0046 in the normalized third trace: the proof as written gives (4) only for r above about 10^6. This is consistent with "sufficiently large" in the report; it is not an error.
- **E3 (record correction, scope).** The worker's correction is right in substance. Its target is the wording "indicator case of U(c) proved" in research/round-341-acceptance.json, coordination/round-341.json and the round-342 briefs (and "Proposition D ... now unconditional" in the line B second audit, Section 7). The line A audit itself already restricts the indicator gap to |A| <= K sqrt p (correction C2 and Section 6.1, last sentence).
- **E4 (consequence, addition).** The theorem proves R341 line A Lemma 2L (two-level test functions) at K = 1.03 for all theta, with c = 1/200, for all disjoint A, B in F_p (Section 3.3). It does not reach Lemma 2L at larger K.
- **E5 (effect).** As an obligation, U(c) (row B3) is **unchanged**: the theorem proves a special case (support at most 1.03 sqrt p). The complementary statement is equivalent to U(c) up to constants, as the worker says. Details in Section 7.

## 1. The minor after inversion (brief check 1)

### 1.1 What (1') gives, and under which hypotheses [P]

(1') (second audit of R341 line B, Section 2; correction D1 of the first audit): for A in F_p with m = |A| >= 2, m^2 < p, g = m(m-1), and every integer k >= 0 with 2k < g,

    sum_{u in F_p} (k + 1 - j(u))_+ <= (k+1)(p - g + k - 1),   j(u) = m^2 - |A - uA|.

I rederived the improvement from (1) to (1'): every Leibniz term of the selected (k+1)-minor has Y-degree at most sum_i (p + i) - sum(selected rows), and the selected rows are k + 1 distinct integers at least g - k + 1, so the degree is at most (k+1)(p - g + k - 1). The rest of the proof (rank claim at Y = 0, nullity at u, divisibility) is unchanged; I checked it against both audits and agree with them. (1') holds for every A in F_p (it is ambient); nothing requires A in D.

Conversion (as in R341 line B, Section 4.3): for u a nonsquare, C_A(u) = sum_z r_z(r_z - 1) >= 2 j(u), and sum_{chi(u)=-1} C_A(u) = 2B(L - B), B the number of ordered pairs of one sign, L = g. Hence, writing min(j, k+1) = (k+1) - (k+1-j)_+ and summing over the n = (p-1)/2 nonsquares,

    B(L - B) >= sum_{chi(u)=-1} min(j(u), k+1) >= (k+1)(n - (p - g + k - 1)) =: Phi(k).

### 1.2 The constants of Section 4.1 [P]

With m = t = floor(0.99 r), g/p -> 0.9801, and k = floor(0.24 p): Phi/p^2 -> 0.24 (0.5 - 1 + 0.9801 - 0.24) = 0.24 * 0.2401 = 0.057624. (This k is essentially optimal: the vertex value is (0.4801/2)^2 = 0.0576240025.) 2k < g holds once 0.48 p < g. If min(B, L-B) <= 0.06 L, then B(L-B) <= 0.06 * 0.94 * L^2 <= 0.0564 * 0.9801^2 p^2 = 0.054178 p^2 < 0.057624 p^2 - o(p^2): contradiction. So each sign has proportion at least 0.06 and |S(V)| <= 0.88 t(t-1) for |V| = t. The averaging over t-subsets is exact: an ordered pair of distinct points of V lies in a uniform t-subset with probability t(t-1)/(v(v-1)). So (1) holds for every V in F_p with |V| >= t, for large p. **Confirmed.**

The worker's remark that the constant needs (1') and not (1) is right: with the budget 2k of (1), the best value is max_c c(0.4801 - 2c) = 0.028812, giving a minority proportion 0.03095 and rho = 0.9381, and then rho * 1.03^3 = 1.0251 exceeds 0.9662, so Section 4.4 would fail. (1') was derived independently by both R341 line B auditors (D1, and (1') of the second audit), so it has two agent readings.

The thresholds of the second audit (p > 577 for C25, p > 101 for p/40) indeed do not apply to the 0.06 proportion, as the report says. At finite p the proportion delivered by (1') at t = floor(0.99 r) is slightly below 0.06 for small p (rho = 0.8815 at p = 4001, 0.8749 at p = 10009), tending to 1 - 2 beta(0.99) = 0.8718. This does not matter for the main theorem: see Section 2.4, where the exact finite-p value is carried through.

### 1.3 The anchored identity, Section 4.2 [P]

For x, y != a put u_x = (x - a)^(-1). Then u_x - u_y = (y - x)/((x - a)(y - a)), so chi(u_x - u_y) = chi(y - x) chi(x - a) chi(y - a) (chi of an inverse is chi), and with chi(-1) = 1 this equals chi((a - x)(x - y)(y - a)) = tau(a, x, y). The map x -> u_x is injective on V \ {a}. Terms with a repeated index vanish because chi(0) = 0. Hence

    H(V) = sum_{a in V} S(V_a),   V_a = {(x - a)^(-1) : x in V, x != a},   |V_a| = v - 1.

Applying (1) to each V_a needs only |V_a| >= t, that is v >= t + 1, and nothing about where V_a lies; (1') is ambient, so every anchor qualifies. This gives |H(V)| <= 0.88 v(v-1)(v-2). **Confirmed.** [N] The identity tau = chi(u_x - u_y) was checked on all triples for four anchors at every prime p = 1 mod 4 up to 400, and H(V) = sum_a S(V_a) on six random sets per prime (script `exact.py identities 400`, 7241054 checks, no failure).

Remark. In substance this identity is classical: tau is the coherence function of the Paley two-graph on the projective line over F_q (q = 1 mod 4), which is invariant under PSL(2, q); sending the anchor a to infinity by x -> 1/(x - a) turns the triangles through a into the edges of the descendant, which is again a Paley graph. What is new is its use: the minor (1') applied in every Moebius chart gives a signed triangle bound, which is a statement about the switching class of A, not about A itself (Section 3.2).

### 1.4 The weighted first step, Section 4.3 [P]

Independent inclusion with probabilities h(x) gives E H(V) = H(h) exactly, because only distinct triples contribute and they are included with probability h(a)h(x)h(y). With Z = |V|, mean s, variance sum h(1-h) <= s:

    |H(h)| <= E|H(V)| <= 0.88 E (Z)_3 + 0.12 E[(Z)_3 ; Z <= t] <= 0.88 s^3 + 0.12 t^3 Pr(Z <= t),

and E(Z)_3 = sum over distinct triples of h h h <= s^3. Chebyshev gives Pr(Z <= t) <= s/(s - t)^2 <= 1.03 r/(0.005 r)^2. So the error is at most 0.12 * 0.99^3 * 1.03 * 40000 r^2 = 4797 r^2, uniform in h. **Confirmed**, with the remark E2: the constant is large, so the normalized error 4797/r beats the margin 0.0046 of Section 4.4 only for r above about 1.04 * 10^6. A Chernoff bound or a slightly smaller t would lower this, but the report claims nothing explicit, so this is not a correction of the claim.

## 2. The trace conversion (brief check 2)

### 2.1 Identities [P]

L_h = diag(sqrt h) T diag(sqrt h) is real symmetric (chi(-1) = 1). tr L_h^2 = sum_{x != y} h(x) h(y)/p = (s^2 - sum h^2)/p, and tr L_h^3 = sum h(a)h(x)h(y) chi(a-x)chi(x-y)chi(y-a)/r^3 = H(h)/r^3. Both exact. [N] For sets, tr S_A^2 = v(v-1), tr S_A^3 = H(A) and (S_A^2)_{ab} = P_ab(A) were checked exactly in integers (script `exact.py identities`).

### 2.2 The extreme eigenvalue [P]

Let u = max |lambda_i|. The other eigenvalues satisfy sum lambda_i^2 = b - u^2, and sum |lambda_i|^3 <= (sum lambda_i^2)^(3/2) (the l3 norm is at most the l2 norm). So |d| >= u^3 - (b - u^2)^(3/2), whatever the sign of the extreme eigenvalue. The right side increases in u and decreases in b. If s <= 0.995 r then ||L_h|| <= sqrt(b) <= 0.995. Otherwise b <= 1.03^2 = 1.0609 and, if u >= 0.995, |d| >= 0.995^3 - (1.0609 - 0.990025)^(3/2) = 0.966206, while (3) gives |d| <= 0.88 * 1.092727 + O(1/r) = 0.961600 + O(1/r). Contradiction for large p. **Confirmed.** Since L_h is real symmetric, ||L_h|| bounds |<f, L_h f>| for every complex f, so both the top and the bottom of the spectrum are covered and no positivity or sign condition on f enters. The specialization h = 1_A gives the principal block M_A for A in D. The mask generalization is proved as stated (for large p, E2).

The scale 1.03 is close to the limit of this argument with the constant 0.88: at K = 1.035 the comparison is 0.9619 against 0.9757 and fails. With the asymptotically optimal proportion from (1') at t = floor(sqrt(p - 1)) (rho -> sqrt 3/2 = 0.866, Section 2.4) the scale can be pushed to about 1.035 at the same gap 1/200, and to about 1.04 with a smaller gap. The method does not reach 2 sqrt p.

### 2.3 Remaining class, Section 5 [P]

For a unit f on D with eta = ||f 1_{D \ A}||, <f, M f> <= 0.995 (1 - eta^2) + 2 eta sqrt(1 - eta^2) + eta^2, using ||M|| <= 1 on the cross and off-support terms; at eta = 10^(-3) this is about 0.9970 < 0.998. Correct.

### 2.4 Explicit range: the theorem for every prime (addition E1) [P] and [N]

For sets no sampling is needed: if |A| = v and v(v-1)/p <= 0.995^2, the Frobenius bound gives the claim; otherwise v > 0.995 r >= t, so v >= t + 1 and (2) applies directly to A.

*Closed form for r > 207.* With k = floor(0.24 p) and t = floor(0.99 r): g = t(t-1) >= (0.99 r - 1)(0.99 r - 2) = 0.9801 p - 2.97 r + 2, so n - (p - g + k - 1) >= 0.2401 p - 2.97 r + 2.5 and Phi >= 0.24 p (0.2401 p - 2.97 r) = 0.057624 p^2 - 0.7128 p r. Since L = g <= 0.9801 p, the bad case min(B, L-B) < 0.06 L would give B(L-B) < 0.054178 p^2. So the proportion 0.06 holds as soon as 0.7128 r < 0.003446 p, that is r > 206.8. Then |d| <= 0.88 (v)_3/r^3 <= 0.88 * 1.03^3 = 0.961600 and b = v(v-1)/p < 1.0609, so u >= 0.995 is impossible. (2k < g holds for r >= 6.) So for every p > 42800 and every A in F_p with |A| <= 1.03 sqrt p, ||T_A|| <= 0.995.

*Exact evaluation for p <= 60000* [N]. Script `exact.py thresholds 60000 60000`: for every prime p = 1 mod 4 up to 60000 and every v <= floor(1.03 sqrt p), it computes the largest Phi(k) over 2k < g in integers, the least admissible minority count m0 with m0(L - m0) >= Phi, rho = 1 - 2 m0/L, and the resulting bound on ||T_A|| (bisection in 60-digit decimals), both with the report's t = floor(0.99 r) and with the best admissible t. The proof gives ||T_A|| <= 0.995 at every one of these primes, with both choices of t. The worst values are Frobenius values at v just below 0.995 r: 0.9915 at p = 1009 (v = 32), 0.9881 at p = 4001 (v = 63), 0.9945 at p = 10009 (v = 100), 0.9942 at p = 59981 (v = 244).

Hence the main theorem holds for **every** prime p = 1 mod 4 and every A in F_p (in particular every A in D) with |A| <= floor(1.03 sqrt p): ||T_A|| <= 199/200. This rests on (1') and on the computation above; the computation evaluates the proof's own inequalities exactly, it does not sample sets.

## 3. Scope and payment (brief check 3)

### 3.1 Is it new against the record? [P]

- R324 Proposition D and R341 (Corollaries S, R, RNC, line B (1') and the p/40 statement) concern indicators of sets (equivalently, sign proportions of A - A). None bounds <f, M f> for a non-indicator f. Corollary S gives the indicator quotient sqrt(1 - 1/(4K^2)) + o(1) for |A| <= K sqrt p, which for indicators at K = 1.03 (0.874) is stronger than 0.995; the new theorem is weaker for indicators and covers all amplitudes.
- R325 Theorem A gives 1 - (3/2)|sum f|^2/p, which is at best 1 - O(p^(-1/2)) on supports of size O(sqrt p) and 1 for balanced f. Theorem B transfers to the centred edge. Theorem C is conditional. Theorem D has no rate. ||M|| <= 1, Gershgorin and Frobenius give (|A| - 1)/r and sqrt(|A|(|A|-1)/p), both above 1 at |A| = 1.03 r.
- So the theorem is new against the record: it is the first uniform bound below 1 for **all** complex test functions on a class of supports above sqrt p.

### 3.2 Why the indicator results do not give it, and the stop rule [P]

If ||T_A|| >= 0.995 at |A| = 1.03 r, then tr T_A^2 <= 1.0609 forces T_A to be within Frobenius distance about 0.27 of lambda w w^T, so chi(x - y) agrees with sign(w_x w_y) for most pairs: A is close to a **switched clique** (two near-cliques A+, A- with mostly nonsquare cross differences), not to a clique. RNC applied separately to A+ and A- (at small bad density) allows each to have size up to about 0.71 r (the Hanson-Petridis constant), so the indicator results cannot exclude a union of size 1.03 r; a two-set statement is needed, and the R341 line B two-set test is open. Signed triangles are switching invariant, which is exactly why the anchored count sees switched cliques. The worker's black-box block B = (z z^T - I)/r in Section 4.5 is this configuration in pure form; I checked its claims: norm (m-1)/r on z, other eigenvalues -1/r, every indicator quotient at most ((a-b)^2/(a+b) - 1)/r <= m/(2r) since |a - b| <= min(m/2, a + b), every triangle sign +1, and Theorem A holds on it. It is an argument that the black-box bounds on record cannot meet the rule, not a theorem that no known tool can; I found none that can (Section 6). The stop rule (uniform 199/200 for all complex amplitudes at support 1.03 sqrt p) is above what ||M|| <= 1, R325 Theorems A to D, the indicator case and the small-weight perturbation of the line A audit (C3) give, and it is met. **Confirmed.**

### 3.3 Consequence for R341 Lemma 2L (addition E4) [P]

For disjoint A, B in F_p with |A| + |B| <= 1.03 sqrt p and theta in [0, 1], f = 1_A + theta 1_B is supported on A u B, so S(A) + 2 theta S(A, B) + theta^2 S(B) = r <f, T f> <= 0.995 r (|A| + theta^2 |B|). This is Lemma 2L of research/claude-weighted-stepanov-341.md, Section 8, at K = 1.03 with c_K = 1/200, uniformly in theta, at every prime (Section 2.4). The example of its "why it is not a corollary" paragraph (a = phi, b = -phi, c = sqrt(1 - phi^2), top eigenvalue 1) is a switched clique, which (2) excludes at this scale. Lemma 2L at K > 1.04 is not reached.

### 3.4 Payment to U(c); is the complement equivalent to U(c)? [P]

Yes. U(c) implies the bound for every unit vector, in particular for those with eta > 10^(-3). Conversely the theorem plus the complementary bound with constant c gives U(min(c, 0.002)). So the complementary statement is U(c) up to the constant; the theorem removes only the vectors that are concentrated in l2 on 1.03 sqrt p coordinates to within 10^(-3). The worker says this correctly and does not claim more. At primes the computed near-top eigenvectors of M are delocalized (R325 Section 7), so the excluded class is not where U(c) is expected to be hard. R324 Proposition B applies U to the restriction of g = sum mu_j j to D_+, a vector of full support, so the theorem does not give S1(K) either; the worker's Section 5 says the same.

### 3.5 The record correction (E3) [P]

The worker says the R341 indicator gap is uniform only for |A| <= K sqrt p at fixed K. Correct: Corollary S has the factor sqrt(1 - p/(4n^2)) -> 1 as n/sqrt p grows; the averaged (1') bound 0.88 (|A| - 1)/r exceeds 1 for |A| > 1.14 r; the second-moment bound gives 1 - |A|/p, which is a gap only for |A| of order p. For K sqrt p << |A| << p no uniform indicator gap is on record. The line A audit already says so (correction C2; Section 6.1: "The indicator bound tends to 1 as K grows, so it does not even give U(c) for indicators of unrestricted size"). The unrestricted wording is in research/round-341-acceptance.json ("line A's indicator case is proved"), coordination/round-341.json ("settles the indicator case of U(c)"; "The indicator case (f the indicator of a subset of D) follows from R341"), the round-342 worker briefs, and the line B second audit, Section 7 ("R324 Proposition D (the conclusion of U(c) for 0/1 vectors) is now unconditional"). These should read "the indicator case for |A| <= K sqrt p, every fixed K". Proposition D itself needs only sets of size about sqrt p, so the removal of the Proposition D barrier stands.

## 4. Squares and filters (brief check 4)

### 4.1 Square control [P] and [N]

At q = r_0^2, H = F_{r_0}: every nonzero element of H is a square in F_q, so H \ {0, 1} lies in D, every difference inside H is a nonzero square, S(H) = r_0(r_0 - 1), every triangle in H has sign +1 and H(V) = (v)_3 for V in H: (1), (2) and (3) fail with ratio 1, not by a lower-order error. Inversion about a in H maps H \ {a} into H, so in every anchor chart of a subfield anchor the set is again inside the subfield, where (1') fails (the second audit computed rank loss of the minor and violations of (1) at q = 25 to 169). T_{H \ {0,1}} = (J - I)/r_0 has norm (r_0 - 3)/r_0 -> 1, so the main theorem itself is false at large squares (r_0 > 600). The report's square statements are all correct. Exact readings in Section 5.

### 4.2 Filters 1 to 13 of research/claude-route-status-audit-332.md [P]

1. Square control: passed; the decisive estimate (2)/(3) is false at squares by order r^3 and the theorem fails at large squares.
2. Fixed-complexity certificates: not used; the input is a minor of size growing with p.
3. Unrestricted small-set spectral gap (row A4): that barrier concerns the frequency operator K on sets of size eps n, refuted along special primes by Fejer kernels. The present theorem is an unrestricted gap for T on sets of size 1.03 sqrt p, a different operator at a different scale, and it is proved; the filter does not apply. (The worker names filter 3 correctly.)
4. **Trace and moment methods for the a = 2 edge.** The filter rejects proofs of U(c) by tr M^{2k} with term-by-term bounds valid over all fields. Here (i) the traces are of the compression to at most 1.03 sqrt p points, where tr L_h^2 <= 1.0609, so degree 3 suffices; the degree lower bound of Proposition E (a) is k >= log(size)/log 4 for the full D and does not apply (for |A| about r the power-mean bound is v((v-1)/p)^k, which is small at k = 1); (ii) the decisive third-trace estimate is not term-by-term: it is a cancellation statement for the whole signed sum H, derived from the prime minor, and it is false at squares by a factor of order 1 (Section 4.1). The individual summands chi((a-x)(x-y)(y-a)) are never bounded. So the argument is outside the barred class, and its decisive estimate is false on squares. **Confirmed.**
5. Stepanov schemes with exceptions: not used (Redei minor, not an auxiliary polynomial linear in character values).
6. Exact-shape clique arguments for theta: not used; the result is about M, not theta.
7 to 12. Not used (no codes, endpoint measurements, single-device repairs, Jacobi-sum angles, critical-branch incidences, completion formula).
13. **Restatement filter.** The theorem is a proved inequality, not a reformulation; it is not the quantitative Chebotarev, approximate-inverse or inverse-theorem form of U(c). The open lemma (6) is a new sufficient-type statement at a larger finite scale, not a restatement of U(c): even proved, it would only give the edge for supports up to 2 sqrt p. **Confirmed.**

## 5. Numerical tests (brief check 5) [N]

Everything in this section is finite evidence. The proof does not depend on it, except Section 2.4, where the computation evaluates the proof's own integer inequalities.

| Script | SHA-256 |
|---|---|
| research/paley-342-audit-redei-exact.py | be62a34bd4f30e3c0b8aea890c9f54c8a8fcdc0f02cfb8a255792a375585f016 |
| research/paley-342-audit-redei-search.py | 55e522931079b97b40068820b859e00a49efcbe75db573ced8e5faa734e6376e |
| research/paley-342-audit-redei-twoanchor.py | b6e5f456d7bc1e3a1eab63c89589385b9b12df78d4ef8b8959af8489d5f8d920 |

Run with .venv/bin/python; all searches are seeded; outputs were written to the session scratchpad and are summarized here. Integer quantities (S, H, P_ab, Q) are exact (Python integers or numpy int64 with exact operations); eigenvalues are binary64. The quadratic character of F_{r^2} is computed as the Legendre symbol of the norm, in F_r[s]/(s^2 - nu).

**(a) Identities** (`exact.py identities 400`): see Sections 1.3 and 2.1. No failure in 7241054 checks.

**(b) Explicit range** (`exact.py thresholds 60000 60000`): see Section 2.4. The proof's bound is at most 0.995 at every prime p = 1 mod 4 up to 60000.

**(c) Searches for the claimed bounds** (`search.py search Q 342 300 4` for Q <= 3001, `search Q 342 150 2` for Q = 4001 and 10009). Families: random subsets of D and of F_Q; the largest clique through 0 and 1 found by branch and bound (exact for p <= 601; best found within 300000 nodes above, sizes 11, 13, 15, 17 at p = 1009, 2017, 3001, 4001; not run at 10009) and the same clique minus 0 and 1 (inside D); greedy cliques in D; multiplicative subgroups, cosets and "subgroup plus 0" of order between v/2 and 2v; geometric progressions; intervals; squares and inverses of an interval; all of these also intersected with D; eigenvector-guided hill climbing on the top and on the bottom eigenvalue of T_A over v-subsets of D and of F_Q, also started from a greedy clique; hill climbing on |H| at sizes t + 1 and v_max and on |S| at size t. Here v_max = floor(1.03 sqrt Q), t = floor(0.99 sqrt Q). Columns: lambda(M) the extreme eigenvalues of the full M; then the largest ||T_A|| found over A in F_Q with |A| <= v_max (claimed <= 0.995 asymptotically; proved at every prime by Section 2.4); the largest top and the smallest bottom eigenvalue of M_A found over A in D; the largest rho1 = |S(V)|/(v(v-1)) at v >= t (claimed <= 0.88); the largest rho2 = |H(V)|/(v)_3 at v >= t + 1 (claimed <= 0.88).

| Q | v_max | lambda_max(M), lambda_min(M) | max norm(T_A), A in F | max top, min bot, A in D | max rho1 | max rho2 |
|---|---|---|---|---|---|---|
| 101 | 10 | 0.605, -0.783 | 0.744 (climb) | 0.579, -0.714 | 0.778 (climb) | 0.467 |
| 197 | 14 | 0.731, -0.830 | 0.732 (climb) | 0.628, -0.686 | 0.667 (climb) | 0.451 |
| 401 | 20 | 0.801, -0.880 | 0.709 (climb) | 0.604, -0.635 | 0.661 (climb) | 0.372 |
| 601 | 25 | 0.827, -0.865 | 0.690 (climb) | 0.599, -0.629 | 0.573 (interval) | 0.325 |
| 1009 | 32 | 0.820, -0.861 | 0.650 (climb) | 0.543, -0.568 | 0.621 (interval) | 0.267 |
| 2017 | 46 | 0.837, -0.869 | 0.605 (climb) | 0.500, -0.518 | 0.428 (subgroup 72 plus 0) | 0.223 |
| 3001 | 56 | 0.878, -0.878 | 0.605 (climb) | 0.492, -0.480 | 0.438 (interval) | 0.222 |
| 4001 | 65 | 0.875, -0.862 | 0.515 (climb) | 0.456, -0.450 | 0.282 (climb) | 0.110 |
| 10009 | 103 | 0.854, -0.867 | 0.432 (climb) | 0.390, -0.393 | 0.330 (interval) | 0.066 |
| **squares** | | | | | | |
| 25 | 5 | 0.674, -0.474 | 0.800 (subfield) | 0.674, -0.474 | 1 (subfield) | 1 (subfield) |
| 49 | 7 | 0.893, -0.429 | 0.857 (subfield) | 0.737, -0.429 | 1 (subfield) | 1 (subfield) |
| 121 | 11 | 0.951, -0.818 | 0.909 (subfield) | 0.760, -0.651 | 1 (subfield) | 1 (subfield) |
| 169 | 13 | 0.938, -0.887 | 0.923 (subfield) | 0.785, -0.738 | 1 (subfield) | 1 (subfield) |
| 289 | 17 | 0.971, -0.835 | 0.941 (subfield) | 0.829, -0.634 | 1 (subfield) | 1 (subfield) |
| 361 | 19 | 0.976, -0.795 | 0.947 (subfield) | 0.846, -0.616 | 1 (subfield) | 1 (subfield) |

Readings.

- **No violation at primes.** Closest approach to the 0.995 of the main theorem: 0.744 at p = 101 (A in F_p, |A| = 10); for A in D, 0.714 (bottom) at p = 101. Closest approach to 0.88 in (1): 0.778 at p = 101 (v = t = 9); in (2): 0.467 at p = 101. All extremes decrease with p (at p = 10009: 0.432, 0.393, 0.330, 0.066). For A in D the spectral test is weak by interlacing (every M_A lies inside [lambda_min(M), lambda_max(M)], about +-0.87); the whole-field test on T_A has no such ceiling and is the informative one; it stays far below 0.995. The theorem is proved at all primes (Section 2.4), so these runs test the proof, not fill a gap.
- **Squares.** The subfield F_{r_0} gives rho1 = rho2 = 1 exactly and ||T_H|| = (r_0 - 1)/r_0, and H \ {0,1} lies in D with ||M_A|| = (r_0 - 3)/r_0 (0.4 to 0.842 for r_0 = 5 to 19). So the decisive estimates (1) and (2) fail at every square tested by the full constant, while at primes of comparable size (p = 101 to 401) the largest values found are 0.66 to 0.78 (rho1) and 0.37 to 0.47 (rho2). The main theorem itself cannot fail at these small squares (its asymptotic failure needs (r_0 - 3)/r_0 > 0.995, that is r_0 > 600); the failure of its decisive input is exact.

**(d) The diagnostic for (6)** (`twoanchor.py diag 4001 342 all 0 4` and `diag 4001 343 64,80,96,112,126 150 3`; controls `diag Q 344 r,2r 100 3` at Q = 121, 169, 289, 361 and `diag p 345 r,2r 100 3` at p = 113, 173, 293, 353). Q(A) = sum_{a != b} P_ab(A)^2 exactly, against 0.99 p^2 = 15847921 at p = 4001.

- p = 4001, every size 64 <= v <= 126: random subsets of D (four each), subgroups, cosets, geometric progressions intersected with D, the first v points of D, greedy near-cliques of both signs padded to size v. Largest ratio Q/(0.99 p^2): 0.165 (v = 126, a geometric progression of ratio g^2 intersected with D); random sets give about v^3/p^2 (0.125 at v = 126).
- p = 4001, hill climbing at v = 64, 80, 96, 112, 126: largest ratios 0.047, 0.081, 0.115, 0.160, **0.205** (v = 126). So (6) holds at p = 4001 on everything tested, with a factor about 5 to spare. Since random sets alone give about 8/sqrt p, the test at this size is not very sensitive; it is finite evidence only.
- Squares against primes of the same size: at v = r, squares 0.297, 0.352, 0.438, 0.488 (q = 121 to 361, increasing toward the limit (1 - 3/r)^4 - O(1/r)) against primes 0.149, 0.231, 0.167, 0.156 (p = 113 to 353); at v = 2r, squares 1.000, 1.114, 0.944, 0.943 against primes 0.606, 0.756, 0.609, 0.579. At q = 121 and 169 the inequality (6) already fails at v = 2r. The separation is in the predicted direction; at these sizes it is finite evidence only.

## 6. Literature (brief check 6) [C]

Public pages only; no repository content was sent. Searches on the restricted isometry property of the Paley matrix and on the Paley two-graph.

- Arian and Yilmaz, *RIP constants for deterministic compressed sensing matrices: beyond Gershgorin*, arXiv:1911.07428 (read through the ar5iv rendering). For the Paley tight frame they prove an unconditional multiplicative improvement delta_K <= (2/pi) K/sqrt p, **for p = 3 mod 4 only**, where the sign matrix is skew-symmetric and the skew-adjacency spectral radius bound applies; for the symmetric case (p = 1 mod 4) the Dembo-type bounds give only an additive improvement of order 1/sqrt p, which does not go below 1 for K > sqrt p + 1. Their beyond-square-root result is conditional on a conjecture. For p = 1 mod 4 a clique gives exactly (K-1)/sqrt p, so no field-general multiplicative improvement exists there; the theorem under audit is a prime-specific statement of this type at K = 1.03 sqrt p.
- Satake, arXiv:2011.02907 and arXiv:2405.08608; Satake and Gu, arXiv:2010.11179; Bandeira, Fickus, Mixon and Wong, arXiv:1202.1234: the Paley RIP beyond the square-root bottleneck is conditional (Paley graph conjecture); no unconditional bound ||T_A|| <= 1 - c for all |A| <= c' sqrt p with c' > 1 at p = 1 mod 4 was found.
- The anchoring identity is the classical descendant construction of the Paley two-graph (two-graph of PSL(2, q) on the projective line, q = 1 mod 4; Seidel and Taylor's theory of regular two-graphs). I did not re-read a specific source for the exact formula and cite it from standard theory.
- I found neither the main theorem nor the combination "Redei-type minor in every Moebius chart, then third trace" in the sources checked. This is a limited search, not a priority claim. The worker's citations (Di Benedetto, Solymosi and White, arXiv:2001.06994 Theorem 1; Kunisky arXiv:2303.16475 Conjecture 1.9; Satake arXiv:2011.02907; arXiv:2411.19201) are used only for context and are described correctly as far as I checked them at abstract level.

## 7. Effect on the record (terms of docs/ROUND_REVIEW.md)

Subject to acceptance by the coordinator and the user:

- **B3, U(c): unchanged as an obligation; a special case proved.** Before: U(c) open; known special case the indicator of |A| <= K sqrt p (R341). After: in addition, for every prime p = 1 mod 4, every A in F_p with |A| <= 1.03 sqrt p and every complex f on A, |<f, T f>| <= (199/200)||f||^2 (all amplitudes, both edges); for large p the same for masks 0 <= h <= 1 of mass at most 1.03 sqrt p. Remaining: the edge bound for unit vectors on D that are not concentrated within l2 distance 10^(-3) on 1.03 sqrt p coordinates, which is U(c) up to the constant. I do not recommend `weakened`: the remaining statement is equivalent to U(c). If the coordinator records the R341 line A Lemma 2L as a sub-obligation, it is **removed at K <= 1.03** and open above.
- **R341 record wording (E3):** the "indicator case proved" phrases should carry "for |A| <= K sqrt p".
- **Structured half of C24 and S1(K): unchanged** (Proposition B uses U on full-support vectors). **Diffuse half: unchanged. (G): not proved.**
- **Open lemma (6):** a new finite-scale question, recorded as open; diagnostic at p = 4001 passed with a wide margin (finite evidence only).

## 8. Judgment

I started from the assumption that a short proof of a statement beyond R341 contains an error, and looked for it in four places: the hypotheses of (1') in the anchor charts, the constants, the passage from a signed triangle count to the spectrum for amplitudes of both signs, and the square control. I found no error. The argument has three short steps, each of which I rederived: (i) the R341 line B minor in its sharpened form (1') forces both signs in proportion at least 0.06 among the differences of any set of size at least 0.99 sqrt p; (ii) the classical Moebius (two-graph) identity turns that sign statement, applied in the chart of each anchor, into a bound on the signed triangle sum, which is switching invariant and therefore sees "two near-cliques with nonsquare cross differences" as well as near-cliques; (iii) on supports of size at most 1.03 sqrt p the second trace is at most 1.0609, so an eigenvalue of modulus 0.995 would force the normalized third trace above 0.966, while (2) keeps it below 0.962. Step (iii) uses no sign information on f, so the bound covers every complex amplitude and both edges. The prime-specific input is exactly the one of R341 line B, and the decisive estimate fails at squares by a factor of order one, as filter 1 requires; the argument is not in the class of filter 4.

My judgment: **claims 1 to 4 and 6 are correct as stated; claim 5 is correct with the scope corrections E3 and the remarks above.** The main theorem is better than stated: for sets it holds at every prime p = 1 mod 4 and for every A in F_p (E1). It is the first uniform bound below 1 on the record for all complex test functions on a class of supports above sqrt p, and it proves the line A Lemma 2L at K = 1.03. Its reach is narrow and the worker says so: the support scale is 1.03 sqrt p (the method stops near 1.035 to 1.04), the excluded vectors are those concentrated within l2 distance 10^(-3) on that many coordinates, and the remaining statement is U(c) up to constants. So U(c) is unchanged as an obligation; the round's mathematical content is a correct, new, prime-specific partial result and a clean mechanism (anchored minor plus low trace) that a two-anchor estimate such as (6) could extend. The finite tests (Section 5) found nothing near any claimed bound at primes and reproduce the square failure exactly. As with R341, the consequence is proved by an agent and audited by an agent; it needs a human reading before any outside use. The explicit range E1 is this audit's addition and has one reading.
