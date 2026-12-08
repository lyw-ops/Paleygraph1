# R324 independent audit of the dispersion proof-route review

**Verdict: corrected.** The elementary facts (F1) to (F4) and Propositions A and D are correct. (F4) needs one extra line, supplied below. Proposition B proves a narrower statement than claimed: U implies the target on laws with N_eff <= K sqrt(p), but not S1(K) as S1 is literally stated, and its constant is of order c^3/K, not c^2/K. The control table reproduces exactly at the three primes and three squares I recomputed. Read at the source, Kunisky's paper does not make U "an instance" of his conjecture. U is a non-sharp form of the hard half of his Conjecture 1.9 at degree a = 2, plus control of one rank-one direction that his conjecture does not cover. Even the bulk law at a = 2, step 1 of the review's route (a), is an open conjecture in his paper and not a routine Weil-Deligne computation. I found no published robust near-clique bound below sqrt(p). The diffuse half is weaker than the review says. U supplies no L2 input at all in the regime where the near-extremal laws actually sit, so two inputs are missing there, not one. **Recommendation for R325: pause the dispersion route for the user's decision.** Both halves sit at open problems, and no single statement is ready for a proof attempt or a decisive check.

Role: I am a Claude (Opus 5.5) subagent acting as the independent R324 auditor. I did not write the candidate. The coordinator used a fresh Claude subagent in place of the usual GPT auditor because the Codex weekly quota reached its 90 percent gate. This is an agent audit. It is not human acceptance or a mathematical certification. Nothing here proves the dispersion target, limsup theta_+/sqrt(p) < 1, or Conjecture 26.

Audited bytes (SHA-256):

- research/claude-dispersion-proof-route-324.md: 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e
- research/paley-324-dispersion-proof-route-check.py: 8297db51b6c234b50daf157e57478cb629fdc3d67a0a412522a293a539bec646 (matches the candidate's quoted hash)
- research/paley-324-dispersion-proof-route-check.jsonl: b205cb2724c8b9d6611b527c4f4287d4eeb022c92b52a295342c61e0c4d8898a (matches)
- Mission export coordination/missions/round-324/dispersion-proof-route-324.md: 73739ca7cb3d3715e844e22456a6aa4dae8810e107135a39eea121d75ca6e128. Worker brief: 8675a8c1fb13f3131827b06b14286288548527d2b0cd17029e8bde84ba60668f. Audit brief: 70ed8100ff0d1544efe88c07e03e239e473e2850c00412af8fd21266514d2214

As the brief instructed, I did not run the full checker; the coordinator replays it. My recomputations used my own scripts in the session scratchpad, which is not saved in the repository. They build their own prime and F_{r^2} tables and import no repository module. All numbers below are binary64 diagnostics.

Status labels used below:

- **Proved here** means an elementary argument checked line by line in this audit. It is still an agent check.
- **Conditional** means the result depends on U, S1 or another open statement.
- **Finite** means a binary64 reading at the stated sizes.

## 1. The reductions

### 1.1 Notation and identities: confirmed

I checked the following.

- **Mask identity.** 1_{D_-} = (1 - s - delta_1)/2 on Q.
- **Mask sums.** For every j != 0, sum_{D_-} j = -(1 + r k(j))/2.
- **Strip.** The strip B <= -1/2+e is equivalent to kappa >= 1 - 2e - 1/r.
- **Parseval.** sum_Q g^2 = n ||mu||^2.
- **Quadratic form.** For g supported on Q, <g, T g> = n sum_j mu_j^2 k(j). The proof writes chi(x-y) = s(y/x) for x in Q and sums over the ratio.
- **k(j) lies in [-1,1].** Lift j to the two characters psi and psi chi of F_p^x. Then sum_Q s j is the average of two Jacobi sums, each of modulus sqrt(p). Also k(0) = -1/r.

A numerical spot check on a random conjugation-invariant law at p = 1009 matched the quadratic-form identity and (F3) to about 1e-14.

### 1.2 (F1) second moment: confirmed (proved here)

- The median m lies in [-1,1], so |g - m| <= 2, which gives (g-m)^2 <= 2|g-m|.
- The least-squares centre is gbar = rB/d.
- |rB| <= (1+r)/2 and d = (r^2-1)/4. Hence (rB)^2/d <= (r+1)/(r-1) <= 2 for r >= 3.

All steps hold. The checker's `lemma1_check` rows and my own LP rows (section 4) satisfy it.

### 1.3 (F2) atom bound: confirmed (proved here)

The bound rV >= |sum_{D_-} (g-m) conj(j0)| holds. The j0 term contributes mu_{j0} d. Each other character contributes sum_{D_-}(j - j0) = -(1 + r k(j-j0))/2, of modulus at most (1+r)/2, weighted by its mass. The m term is at most (1+r)/2. Hence mu_{j0} d - (1+r) <= rV, so mu_{j0} <= 2(rV + r + 1)/n. With V <= 1 this gives max mu <= 4(2r+1)/(r^2-1), about 8/r. My LP minimizers at p = 1009 have r max mu = 0.770 and 0.603, matching the checker's `r_times_mu_max`.

### 1.4 (F3) L2 identity: confirmed (proved here)

Multiply g^2 by the mask identity and use g(1) = 1. Then sum_Q s g^2 = r sum_{j,j'} mu_j mu_{j'} k(j+j'), and conjugation invariance turns j+j' into j-j'. Numerically exact at p = 1009 (section 1.1).

### 1.5 (F4) squaring trick: confirmed, with one gap closed

The argument is correct.

- F = g^2 has nonnegative Fourier law nu = mu * mu, with nu_0 = ||mu||^2.
- g' = (F - nu_0)/(1 - nu_0) is the transform of a conjugation-invariant probability on G \ {0}.
- On D_-, g' - m' = F/(1-nu_0) >= 0.
- If S = sum_{D_-} F <= er/3, then S < nu_0 d. Hence rB' = (S - nu_0 d)/(1-nu_0) <= S - nu_0 d, so B' <= -1/2 + e/2.

**Gap.** The bound V' <= 2S/r uses nu_0 <= 1/2. The candidate justifies this only by excluding the single self-conjugate atom. A law with mass a > 1/2 on the order-two character, without being that atom, can have nu_0 > 1/2. **Fix (proved here).** Every law on G \ {0} has rB' >= -(1+r)/2. Hence S >= nu_0 d - (1-nu_0)(1+r)/2 for every mu. If nu_0 > 1/2, this gives S > d/2 - (r+1)/4, which is of order p and far above er/3. So the conclusion holds for all mu with ||mu||^2 >= (1-e/3) r/n, as stated.

I confirmed the subfield packet numbers: ||mu||^2 = 2/(r-1), which lies inside the core regime because 2/(r-1) > 2r/(r^2-1), and sum_{D_-} g^2 = (r+1)/(r-1).

### 1.6 Proposition A: confirmed (proved here)

Assume e <= c_K/2 - 1/r. Then kappa >= 1 - 2e - 1/r >= 1 - c_K. S1 then gives sum_{D_-} g^2 >= c_K r, and (F1) gives V >= c_K/2 - 1/r >= e. Note that ||mu||^2 >= 1/(Kr) is exactly N_eff <= K r.

### 1.7 Proposition B: corrected

I verified every inequality of the sketch.

- **Remainder mass.** eta <= (2e + 1/r)/delta, with delta = c/2.
- **Aligned quadratic form.** <g_A, T g_A> >= (1-delta)||g_A||^2. This holds because A = {k >= 1-delta} is conjugation invariant.
- **Decomposition at x = 1.** Write g_A = phi + beta delta_1 + psi. Then (T delta_1)(1) = chi(0)/r = 0.
- **Cross term.** 2 beta |(T(phi+psi))(1)| <= 2 sqrt(n)/r ||g_A|| < sqrt(2) ||g_A||.
- **Assembled inequality.** Expand, apply U to phi, bound the remaining terms with ||T|| <= 1 and use ||g_A||^2 >= ||phi||^2 + ||psi||^2. The result is exactly (c - delta)||phi||^2 <= 2||phi|| ||psi|| + delta ||psi||^2 + sqrt(2)||g_A||.
- **Threshold.** If ||psi|| <= (c/8)G with G = ||g_A||, the inequality forces (c/4 - c^3/64)G^2 - sqrt(2)G - c/2 <= 0. Hence ||psi|| > (c/8)G once G exceeds the positive root X_0(c)^{1/2}.
- **Final constant.** ||g_{D_-}|| >= (c/8)(1-c/32)||g|| - (c/32)||g|| >= (23/256) c ||g|| for c <= 1, and (23/256)^2 = 1/123.9. The constant 1/124 is right.
- **Conclusion.** The final (F1) step and the contradiction with V < e are correct.

**Correction 1 (scope).** The proof argues from V < e. It needs V < e to get max mu <= C_0/r from (F2), and it needs that bound to make ||g_R|| small. The hypotheses of S1(K) (kappa >= 1 - c_K and ||mu||^2 >= 1/(Kr)) do not bound the atoms. From sum_{D_-} g^2 < c_K r alone one gets only max mu << (c_K/r)^{1/2}, which is too weak for the remainder estimate. What is proved is the following.

> **B' (proved here, conditional on U).** If U(c) holds, then for each K >= 1 there are e(K,c) > 0 of order c^3/(K C_0) and p_1 such that every strip law at a prime p >= p_1 with N_eff <= K r has V >= e(K,c).

Equivalently, U implies S1(K) restricted to laws with max mu <= C_0/r. That restricted form is all Proposition A needs, because (F2) supplies the atom bound for any strip law with V < e <= 1. The chain "U implies the target for N_eff <= K r" therefore stands. The literal statement "U implies S1(K)" is not proved.

**Correction 2 (constant).** The alignment threshold must satisfy 2(2e + 1/r)/c <= c^2/(1024 K C_0), so c_K is of order c^3/K. Only the L2 conclusion constant is of order c^2/K. The candidate's section 2.5 already uses e(K) of order c^3/K. Section 2.2's "c_K of order c^2/K" is inconsistent with that.

**Correction 3 (threshold size, important for section 4).** The aligned-part conclusion ||psi|| > (c/8)||g_A|| holds only when ||g_A||^2 >= X_0(c). At the observed edge c = 1 - 0.8753 = 0.125 (p = 4001), the root is ||g_A|| > 45.5, so X_0 is about 2070. Section 2.5 says the review gives "the L2 lower bound ... for the aligned part of every strip law". That is false as stated: it holds only when ||g_A||^2 >= X_0(c). Within the structured regime it needs r/(2K) >= X_0, so p >= about 1.7e7 K^2 at that c, if the readings stay near the edge. The proof is still asymptotically valid.

### 1.8 Proposition C: corrected in scope

By (F4) the target implies the L2 statement for ||mu||^2 >= (1-e/3) r/n, which is N_eff <= n/((1-e/3) r), about r/(2(1-e/3)). In S1's parametrization this is K about 1/(2(1-e/3)), just above 1/2. S1 is stated for K >= 1, and S1(1) covers strictly more laws. So the target implies "S1 at K just above 1/2, without the alignment hypothesis". It does not imply S1(1). The candidate's section 2.5 correctly speaks of "K > 1/2". Proposition C's phrase "S1 near the core size" should be read in that sense. The square packet, with N_eff = (r-1)/2, lies inside this core range.

### 1.9 Proposition D: confirmed (proved here, conditional on U)

- **Choice of pair.** By Markov's inequality, at least |A|/2 vertices have at most 2 eps |A| non-neighbours in A. If eps < 1/4 and |A| is large, one such vertex has another such vertex as a neighbour.
- **Affine map.** x -> (x-u)/(v-u) is a Paley automorphism, since v - u is a square.
- **Image in D_+.** The common neighbourhood of 0 and 1 is {x : chi(x) = chi(1-x) = 1} = D_+, using chi(-1) = 1. At most 4 eps |A| + 2 image points fall outside it.
- **Rayleigh quotient.** For the indicator of A'' = A' cap D_+, sum_{x != y in A''} chi(x-y) = |A''|(|A''|-1) - 2 N_bad. This gives the stated quotient. U then yields |A| <= (1-c)(1 + O(eps)) sqrt(p) + O(1).
- **Comparison.** The full-spectrum bound gives (1 + O(eps)) sqrt(p).

Kunisky's Theorem 1.19 at a = 2 is the exact-clique analogue of this implication, with constant sqrt(3)/2 (section 3.1). The new content of D is robustness.

### 1.10 Addition: U and the theta of the 2-localization (proved here)

For any graph G with signed matrix S_G (+1 on edges, -1 on non-edges, 0 on the diagonal), theta(complement of G) <= 1 + lambda_max(S_G). *Proof.* An optimal theta matrix X for the complement is PSD, has trace 1, and vanishes on non-edges of G off the diagonal. Hence <S_G, X> = <J, X> - 1, while <S_G, X> <= lambda_max(S_G). With G = G_{p,2} on D_+, S_G = sqrt(p) T_{D_+}. So U(c) gives theta(complement of G_{p,2}) <= 1 + (1-c) sqrt(p). This is used in section 3.2.

U does not short-circuit the project milestone. Theta has no localization inequality like the clique number's omega(G) = 1 + max_v omega(G[N(v)]). For the pentagon, theta(complement of C_5) = sqrt(5), but 1 + max_v theta(complement of C_5[N(v)]) = 2. So a bound on the 2-localization says nothing directly about theta_+ of the 1-localization H_p.

## 2. Control table: confirmed

I wrote my own tables. For primes I used Euler's criterion. For q = r^2 I used F_r[t]/(t^2 - nu) with chi equal to the Legendre symbol of the norm, and dense symmetric eigenvalues.

| Field | Size of D_+ | Top three of T_{D_+} | Candidate | -lambda_min of T_{D_-} (three) | Candidate |
|---|---:|---|---:|---|---:|
| p = 1009 | 251 | 0.819481, 0.819481, 0.801486 | 0.8195 | 0.857389, 0.849126, 0.830553 | 0.8574 |
| p = 4001 | 999 | 0.875339, 0.859702, 0.859237 | 0.8753 | 0.860374, 0.857395, 0.856125 | 0.8604 |
| p = 9001 | 2249 | 0.873184, 0.863482, 0.863482 | 0.8732 | 0.867129, 0.863659, 0.861139 | 0.8671 |
| q = 19^2 | 89 | 0.975956, 0.874401, 0.863654 | 0.9760 | 0.854346, 0.839998, 0.821947 | 0.8543 |
| q = 31^2 | 239 | 0.981857, 0.874784, 0.846544 | 0.9819 | 0.888682, 0.867155, 0.853506 | 0.8887 |
| q = 59^2 | 869 | 0.990939, 0.886499, 0.873837 | 0.9909 | 0.864594, 0.862659, 0.862283 | 0.8646 |

- Every value matches the candidate's table to the printed digits.
- r(1 - lambda_max) is 0.457, 0.562 and 0.535 on the three squares, inside the claimed range of 0.46 to 0.61.
- On every square the second eigenvalue lies in the bulk, so the outlier is isolated.
- **Subfield witness.** F_r minus {0,1} lies in D_+ on all three squares. Its Rayleigh quotient is exactly (r-3)/r (0.842105, 0.903226, 0.949153), so U fails on ordinary squares exactly. The subfield indicator is a witness, not the outlier eigenvector: its quotient 1 - 3/r is below the outlier 1 - (about 0.5)/r. This does not affect the conclusion.
- **Rank-one direction (new check, relevant to section 3.1).** The Rayleigh quotient of the constant vector on D_+ is -0.056, -0.022 and -0.018 at p = 1009, 4001 and 9001. The top eigenvector's overlap with the normalized constant vector is below 0.034. So at these sizes there is no outlier in the all-ones direction.

I did not recompute the Lanczos rows above 9001 or the squares with r >= 61. The coordinator's replay covers them. The candidate's interpretive limits are correct: these are finite readings, and they show neither that the limit is sqrt(3)/2 nor that U holds.

## 3. At source

### 3.1 Kunisky, arXiv:2303.16475 (v1, 29 March 2023): the candidate's identification is corrected

I read the full HTML text of the paper, not only the abstract. Its setup and statements, paraphrased:

- **Definition 1.3 (localization).** For a vertex set X, G_{p,X} is the subgraph induced on the vertices adjacent to no vertex of X, with X removed. Localization is by **independent sets** I, with |I| = a.
- **Matrices.** A is the 0/1 adjacency matrix and S = 2A - J + I is the signed matrix, so S_{xy} = chi(x-y). The conjectures normalize A by 2^{a+1}/sqrt(p).
- **Conjecture 1.8 (weak convergence, degree a).** The spectral distribution of (2^{a+1}/sqrt(p)) A_{G_{p,I}} converges to the Kesten-McKay law KM(2^a).
- **Conjecture 1.9 (minimum eigenvalue, degree a).** Both the min and the max over I in I_a of (2^{a+1}/sqrt(p)) lambda_min(A_{G_{p,I}}) converge to -2 sqrt(2^a - 1), the left edge of KM(2^a).
- **Theorem 1.17.** Necklace character-sum estimates (Conjecture 1.14) imply Conjecture 1.8.
- **Theorem 1.18.** Conjectures 1.8, 1.9 and 1.14 all hold at a = 1.
- **Theorem 1.19.** Conjecture 1.9 at degree a implies omega(G_p) <= (sqrt(2^a - 1)/2^{a-1}) sqrt(p) + o(sqrt(p)). The constant is sqrt(3)/2 at a = 2 and beats Hanson-Petridis only from a = 3.
- **Remark 1.10.** For a in {1, 2} all localizations are isomorphic.
- **Section 7.** Proving Conjecture 1.9 for a >= 2 is described as significantly harder than Conjecture 1.8. The trace method needs "soft" square-root cancellation beyond the necklace bounds, and a rank-one term proportional to the all-ones projection is dropped because it is positive semidefinite.
- **Appendix A, Conjecture A.1.** theta(G_{p,{0,g}}) <= (1/sqrt(2) - eps) sqrt(p).

**Translation to U (proved here).** Fix a nonsquare nu. The map x -> nu x sends D_+ onto V(G_{p,I}) with I = {0, nu}, an independent pair, and multiplies chi(x-y) by -1. Hence T_{D_+} is unitarily equivalent to -S_{G_{p,I}}/sqrt(p). I confirmed this numerically: -lambda_min(S)/sqrt(p) equals lambda_max(T_{D_+}) to all printed digits at p = 1009, 4001 and 9001. Since S = 2A - J + I with J PSD of rank one, two facts follow.

1. **U(c) implies a non-sharp form of the hard half of Conjecture 1.9 at a = 2.** lambda_min(A) >= (lambda_min(S) - 1)/2 gives (8/sqrt(p)) lambda_min(A) >= -4(1-c) - 4/sqrt(p). The conjectured value is -2 sqrt(3) = -4 (sqrt(3)/2). So U with c -> 1 - sqrt(3)/2 implies the "min over I" half. U with any fixed c > 0 implies a non-trivial edge bound of the same type.
2. **Conjecture 1.9 at a = 2 does not imply U.** By interlacing it gives lambda_2(T_{D_+}) <= sqrt(3)/2 + o(1). The top eigenvalue of -S = J - I - 2A can still be an outlier created by J, which has norm |V|/sqrt(p), about sqrt(p)/4. In this direction J is cancelled only up to the degree fluctuations of G_{p,I}, which Weil bounds only at O(sqrt(p)). The rank-one term that Kunisky's Section 7 can drop for lambda_min(A) has the wrong sign for U. My readings (section 2) show no such outlier at p <= 9001. That is finite evidence only.

For comparison, (8/sqrt(p)) lambda_min(A) reads -3.404, -3.561 and -3.535 at p = 1009, 4001 and 9001, against -3.464. This is consistent with -4 lambda_max(T_{D_+}) minus the -I shift of 4/sqrt(p).

**Verdict.** U is, up to normalization and complementation, the hard (lambda_min) half of Kunisky's Conjecture 1.9 at a = 2, in a non-sharp form, together with an extra rank-one estimate. It is not literally an instance of it. Two further corrections to the candidate:

- **Bulk law.** Route (a), step 1 (the bulk law for T_{D_+}) is itself open. Kunisky proves Conjecture 1.8 only at a = 1. At a = 2 it is conditional on the necklace estimates of Conjecture 1.14, for which he gives only numerical evidence. Step 1 is not "Weil and Deligne remove the non-main terms" in any known way.
- **What is proved at a = 1.** At a = 1 he proved the edge as well as the bulk (Theorem 1.18). The candidate says only the bulk law. At a = 1 the edge is the arcsine law of k(j) on [-1,1], via Katz and Xi.

The candidate flagged both its normalization and the identification as unchecked. That caution was appropriate.

### 3.2 Randomstrasse101, Conjecture 27: a weak form follows from U, the converse fails

The post defines G_{p,1} as the subgraph induced on the neighbours of 0, and G_{p,2} as the subgraph induced on the vertices adjacent to both 0 and 1. G_{p,2} is exactly D_+ with the Paley adjacency, and it is unique up to isomorphism. Conjecture 27, paraphrased: for large primes p = 1 mod 4, theta of the complement of G_{p,2} is at most (2/3) sqrt(p). Through omega(G_p) <= omega(G_{p,2}) + 2 it would give a clique bound below Hanson-Petridis. Conjecture 26 (theta of the complement of G_{p,1} ~ sqrt(p/2)) is the project's own target. Kunisky's Conjecture A.1 is the same type of statement with constant 1/sqrt(2) - eps.

Relation to U, by section 1.10:

- U(c) gives theta(complement of G_{p,2}) <= 1 + (1-c) sqrt(p). That is a weak Conjecture 27, with constant 1-c in place of 2/3.
- Even the sharp U (edge sqrt(3)/2, about 0.866) does not reach 2/3 or 1/sqrt(2).
- Conjecture 27 does not imply U. Theta can lie far below the spectral bound, and it controls neither near-cliques (Proposition D) nor the quadratic forms Proposition B needs.

So U and Conjecture 27 are logically incomparable. U is stronger in kind (spectral, robust) and weaker in constant. The post contains no conjecture on near-cliques or robust clique bounds. Its other conjectures are 25 (polylog clique number), 26, 28 (degree-4 SOS beats sqrt(p)) and 29 (Paley RIP).

### 3.3 Robust near-clique bounds below sqrt(p): none found

I searched for bounds on sets A in F_p in which all but eps|A|^2 pairs have square difference, and for sets A, B with most sums in the squares. Everything I found concerns exact containment.

- Hanson-Petridis, arXiv:1905.09134. Stepanov's method for A + B inside the roots of unity union {0}, giving clique number at most (sqrt(2p-1)+1)/2.
- Yip, arXiv:2004.01175, and the cyclotomic-graph refinement arXiv:2304.13213.
- Schoen-Shkredov-type bounds |A||B| <= (p-1)/2 + |B cap (-A)| for A + B inside the residues. See also arXiv:1305.4093 on sumsets in quadratic residues.
- Cochrane, Cochrane and Spencer, arXiv:2611.28533 (November 2026), on sumsets of subgroups via a reversed Stepanov method. Abstract only. It contains no robust clique statement.

The only robust bound I know is the spectral one, (1 + O(eps)) sqrt(p). Stepanov-type auxiliary polynomials require exact vanishing on the whole set, so they do not obviously tolerate a positive fraction of bad pairs. My conclusion is "not found in the literature I could reach". That is weaker than "known to be open". The review's statement of Proposition D's barrier is fair at that level. Kunisky's Theorem 1.19 shows that even the exact-clique consequence of the sharp a = 2 edge (constant 0.866) is weaker than Hanson-Petridis. The robustness, not the constant, is what would be new.

## 4. Diffuse half: confirmed in its direction, corrected in strength

**Readings.** I re-solved the raw strip LP at p = 1009 with my own unfolded primal (HiGHS dual simplex, explicit conjugation equalities, one deviation variable per point of D_-).

| e | V | N_eff/n | N_eff/r | D_- fraction | sum_{D_-} g^2 | Mean part | Mean-centred L2 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .01 | 0.3619 | 0.140 | 2.22 | 0.326 | 2.329 | 0.961 | 1.368 |
| .05 | 0.1547 | 0.216 | 3.42 | 0.266 | 1.230 | 0.811 | 0.420 |

Each entry agrees with the candidate's table and the saved JSONL. The flatness column uses the median-centred L2 (`median_L2`), as statement F does. The candidate's column headed "Centered L2" is mean-centred. With the mean-centred denominator I get 0.619 and 0.478, against the saved 0.618 and 0.476. The difference is only in labelling.

**Field-generality of F: confirmed.** On the square packet h = 0 on D_-, so the homogeneous inequality F reads 0 >= 0 and cannot separate the controls. I agree with the candidate's reading of rule 2. A field-general half is acceptable inside a dichotomy whose other half carries the prime input, but by itself it cannot be ranked as a proof target. I also agree that F has no proof plan. The truncated version is a restatement, and the Hoelder and additive-energy route fails on progression-supported laws. The Katz-independence remark is a heuristic. It applies only to fixed algebraic probes of bounded complexity, not to law-dependent sign probes.

**Correction: two inputs are missing in the diffuse range, not one.** The near-extremal laws have N_eff about 0.1 n to 0.2 n, so sum_Q g^2 = n/N_eff is about 5 to 7. By section 1.7, correction 3, U's aligned-part conclusion needs ||g_A||^2 >= X_0(c), about 2000 at the observed edge. So U supplies no L2 input in this regime. In this regime the mean part, the point x = 1 and the needed margin are all of order 1. The diffuse half therefore needs the following.

- **(L2) An O(1)-scale variance bound.** There is c_0 > 0 such that every strip law at every large prime satisfies sum_{D_-} (g - gbar)^2 >= c_0. This is **necessary** for the target (proved here). V <= r^{-1} sum_{D_-} |g - gbar| <= (sqrt(d)/r)(sum (g - gbar)^2)^{1/2} and sqrt(d)/r < 1/2, so the target with constant e forces the mean-centred L2 to be at least 4e^2. It fails exactly on the ordinary square, where the packet makes g constant on D_-. It is a convex quadratic program in mu, and its Lagrangian dual is an L2-normalized probe whose transform is bounded below on the near-aligned characters. That is weaker than the L-infinity probe of the R323 audit, section 6, item 1. A proof needs bilinear cancellation of the Jacobi kernel k(j - j') over the Katz-defined aligned set, beyond Weil by a factor of about r. That is the square-root barrier, as the R323 audit already noted. A finite computation of this minimum would not be decisive: the R323 data already force it to be at least 4 V*^2, about 0.1 at e = .05 through p = 32009.
- **(F) Flatness**, as named by the candidate, together with control of the off-aligned remainder (the candidate's section 3, item 3).

The candidate's "missing input" (anti-concentration of g - m at heights above C/r) names (F) correctly. It understates the gap, because the review presents the L2 part as supplied by the structured-half statement.

**Regime coverage: confirmed.** S1 and B' pay only for N_eff <= K r with K fixed. The near-extremal laws observed in R323 and here have N_eff/r rising from 2.2 to about 18. The ranked statement therefore covers the regime of the square obstruction, but not the regime where the prime minimizers sit.

## 5. Route judgment for R325

Under the convergence rules (coordination/drafts/round-296-convergence-rules.md, written in Chinese; I read it for its rules), "progress" requires an audited statement that holds on the prime ordinary side, fails on the bad control, assumes no coset or subgroup structure, and pays a fixed fraction or closes a registered branch. Rule 1 asks for one decidable question, and rule 4 for one open proof draft.

- **Structured half.** The candidate's best statement U passes the four controls as required (section 2). But it is the hard half of an open published conjecture (Kunisky 1.9 at a = 2, non-sharp, plus a rank-one estimate). It implies a robust near-clique bound below sqrt(p) that I could not find anywhere in the literature, and its own bulk step is open (Kunisky 1.8 at a = 2). S1 at the core size is necessary for the target (F4) but has no proof plan; the inverse step at intermediate value levels is missing. No R325 proof attempt here is realistic with known tools.
- **Diffuse half.** No statement is ready. The necessary L2 condition (section 4) separates the controls correctly, but it sits at the bilinear Jacobi square-root barrier, and its finite check is already implied by R323. Flatness is field-general and has no plan.
- **Decisive checks.** I see no finite computation whose outcome would change the plan. U's readings are already clean to p = 512009. An outlier would refute only route (a), not the target. The L2 minimum is already bounded below by R323 data, and the dispersion minima themselves were settled as finite evidence in R323.

**Recommendation (one): pause the dispersion route for the user's decision.** Record the outcome as "no intermediate statement ready" in the mission's sense, with the R324 ranking kept as a diagnostic, not as progress. Record U together with Kunisky's Conjecture 1.9 (a = 2) and Proposition D as the precise form of the structured-half barrier. Record (L2) and (F) as the two named diffuse-half inputs. The route should reopen only on one of the following inputs:

- a robust near-clique bound below sqrt(p) for prime fields;
- a proof of the a = 2 minimum-eigenvalue edge including the all-ones direction;
- a concrete proof plan for the O(1)-scale variance bound (L2), for example an explicit L2 dual probe controlled by Weil and Katz bounds;
- an inverse theorem at intermediate levels for positive-definite laws at the core size.

The candidate labelled its result "inconclusive, partial ranking". Its content matches the mission's branch of "no statement ready, pause for the user". The coordinator should record it that way.

## Summary of verdicts

| Item | Verdict |
|---|---|
| (F1), (F2), (F3) | Confirmed. Proved here. (F3) and the quadratic-form identity were also checked numerically. |
| (F4) | Confirmed, with one gap closed. The case nu_0 > 1/2 follows from B' >= -(1+r)/(2r). |
| Proposition A | Confirmed. |
| Proposition B | Corrected. Proved: U implies V >= e(K,c) of order c^3/K for strip laws with N_eff <= K r, equivalently S1(K) with the atom bound max mu <= C_0/r. The literal "U implies S1(K)" is not proved. c_K is of order c^3/K. The aligned-part L2 bound holds only above ||g_A||^2 of about 2000 at c = 0.125. |
| Proposition C | Corrected in scope. The target implies the L2 statement at K just above 1/2, not S1(1). |
| Proposition D | Confirmed (conditional on U). |
| Control table | Confirmed at 1009, 4001, 9001 and at 19^2, 31^2, 59^2, including the square outlier and the subfield witness (r-3)/r. New: no all-ones outlier at these sizes. |
| Kunisky identification | Corrected. U is the non-sharp lambda_min half of Conjecture 1.9 at a = 2 after x -> nu x, plus a rank-one estimate. Conjecture 1.9 implies only lambda_2 <= sqrt(3)/2. The bulk law at a = 2 (Conjecture 1.8) is open, and a = 1 is proved including the edge. |
| Conjecture 27 | U(c) gives theta(complement of G_{p,2}) <= 1 + (1-c) sqrt(p), a weak Conjecture 27. The two are incomparable otherwise. |
| Robust near-clique bounds | None found below sqrt(p). Only the spectral (1+O(eps)) sqrt(p) bound is known to me. |
| Diffuse half | Direction confirmed and strength corrected. Two inputs are missing, an O(1)-scale variance bound (necessary for the target, fails on squares) and flatness. U supplies neither in the observed regime. |
| R325 | Pause the route for the user. No single statement is ready for a proof attempt or a decisive check. |

Sources consulted on the web, 2026-12-08: [Kunisky, arXiv:2303.16475](https://arxiv.org/abs/2303.16475) (full HTML v1), [Randomstrasse101 Paley post](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/), [Hanson-Petridis, arXiv:1905.09134](https://arxiv.org/abs/1905.09134), [Yip, arXiv:2004.01175](https://arxiv.org/pdf/2004.01175), [arXiv:2304.13213](https://arxiv.org/pdf/2304.13213), [arXiv:1305.4093](https://arxiv.org/pdf/1305.4093), [Cochrane, Cochrane and Spencer, arXiv:2611.28533](https://arxiv.org/abs/2611.28533) (abstract), [Magsino, Mixon and Parshall, arXiv:1907.05971](https://arxiv.org/pdf/1907.05971) (search listing only).
