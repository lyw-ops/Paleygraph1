# Round 199 audit of `sparse-character-dual` (`research/gpt-sparse-character-dual-199.md`)

Native Claude auditor (Claude Fable 5.2), fresh reviewer, independent agent audit for the coordinator. This is an agent assessment. It is not human acceptance and not mathematical certification. Audited bytes, as they stood in the working tree on 2026-11-25 (13:18 UTC):

| File | SHA-256 |
|---|---|
| `research/gpt-sparse-character-dual-199.md` | `de22cd521eec6ba392a01e8588d7ecc6dbcff07c9b5799bb6d185e85f7b6ee53` |
| `research/paley-199-sparse-check.py` | `a68c5225d9c7610a89817a0e349517e55b1c31f82f34054a5e1c54d141e63920` |
| `research/paley-194-audit-theta.py` (imported by the checker) | `59d5a14bcd4a43fe11c3ad1d3325ced27b6f87d5b4a00f190f37925069fbfee6` |

## Blind overlap and prior-art assessment

Written and saved before opening anything under `coordination/shared-obligations/`, `coordination/drafts/`, any `coordination/*-inflight.json`, or the exported mission in `coordination/missions/round-199/` (I saw that the mission file exists; I did not read it). Read so far: `AGENTS.md`, `docs/WORKFLOW.md`, the worker note, the worker checker, `research/fourier.md`, `research/parallel-overlap-3.md`, `research/square-order-control.md`, the moment sections of `research/astra-surviving-80.md`, `research/entropy-heads-81.md` and `research/astra-minors-93.md`, the section "A fixed number of path columns gives no leading gain" of `research/parallel-graph-shapes-23.md`, the first 70 lines of `research/native-claude-audit-198.md`, §4.2–4.3 of `research/native-claude-weighted-hp-feasibility-195.md`, and the route table at the top of `research/ledger.md`. I ran no computation before writing this section. Identity (1) of the note was rederived by hand; everything else below is a prediction.

### What the family is, in the archive's own terms

The row is $f=\delta_1+t^{-1}1_{D_-}w$ with $\widehat w$ supported on at most $m$ characters. On the Fourier side this is: take an eigenvalue vector with at most $m$ nonzero entries, apply the minus sign mask, keep the identity. `parallel-graph-shapes-23.md` ("Relation to the Paley Fourier construction") already writes the mask as the operator $(I+J+\sigma K)/2$ on eigenvalues. So the Round 199 family is the image of the $m$-sparse spectral vectors under an operator the archive has used since Round 23, and the masked column of $\eta_h$ is a translate by $h$ of the Jacobi column $\lambda$ plus a spike at $-h$. The translated Jacobi columns are the objects of Rounds 80, 81 and 93.

### Archival overlap, by ingredient

| Ingredient of the note | Earliest archive occurrence I found | Relation |
|---|---|---|
| Constant row $\delta_1+2\,1_{D_-}/(t+1)$, mass $(t+1)/2$, exact at squares | `square-order-control.md` (row $f_-$), `fourier.md` (lower bound of the two-column claim), Round 195 §4.2–4.3, Round 198 audit (Hoffman) | Same row. Nothing new. |
| Two-lift formula $\lambda_j/t=\gamma\operatorname{Re}(g(\alpha)/g(\alpha\chi))$, $\lambda_0=-1$ | `fourier.md`, "Joint distribution on the even modes" | Same identity. The note states it with a general additive character; the archive fixes $G(\chi)=\sqrt p$. |
| Disjoint twist pairs for boundedly many arbitrary shifts | `parallel-overlap-3.md` eq. (2); Round 80 eq. (1); Round 81; Round 93 | Same observation, already used with shifts depending on the field and with a quantitative error. |
| Corner test: choose the mode after the coefficients, bound $\sum\lvert a\rvert$ by $2/(1-\epsilon-1/t)$, then read the zero mode | `fourier.md` ("Feasible parameters and objective"), `parallel-witness-6.md`, `parallel-graph-shapes-23.md` | Same four-step template, down to the displayed inequality. |
| Statement that a bounded number of columns gives leading constant $1/\sqrt2$ | two columns (`fourier.md`), three (`parallel-witness-6.md`), fixed-degree spectral polynomials (`parallel-graph-shapes-23.md`) | Different columns. In each earlier family the columns are fixed functions; only their coefficients move with the field. |
| Signed joint endpoint statement (3) for moving sites | not stated; `parallel-overlap-3.md` (2) is an upper bound for unsigned caps | Corollary of the same Katz input. New as a statement, not as a method. |
| Family "at most $m$ characters of $Q$, chosen per field" and the minimal-extension support $d_q(f)$ | not found | New statement. |

My blind judgment: the outcome ("refuted for fixed support, constant $1/2$") is the one the archive predicts, and every step of the proof has a verbatim precedent. The intersection of the Round 199 family with each earlier restricted family is the constant column alone, because $\chi(1+x)$, the triangle column and the path columns all have full character support on $Q$ with coefficients of size $O(t/n)$. So this is a new family treated by an old template, not a recomputation. What is new and usable is the formulation: a lower bound on a complexity measure ($d_p(f)\to\infty$) for every certificate reaching a fixed gain. Earlier obstructions were stated for named constructions.

### Sequential use of old evidence

Given Round 3 eq. (2) and Round 80 eq. (1), a coordinator reading the archive could have predicted the answer without a call: "the masked column of a character is a translated Jacobi column; boundedly many translates at arbitrary sites are asymptotically independent; apply the corner template of `fourier.md`." I expect the pre-dispatch record either to say this and justify the call as recording a clean statement, or to have missed it. I do not expect a simultaneous overlap with another lane, because I see no other Round 199 worker note in `research/`.

I also expect that the archive's quantitative input (Katz's explicit bound for a nontrivial Gauss monomial, used in Rounds 3, 80, 81) gives more than the note claims: with $d$ sites and test functions of degree about $\epsilon^{-1/2}$ per coordinate, the corner count should stay positive as long as $d\le c\log q/\log(1/\epsilon)$, which would turn "no growth rate is derived" into a logarithmic lower bound on $d_p(f)$. This is a prediction to be examined below, not a checked claim.

### Historical prior art outside the archive (from memory at this point; checked items are marked in the later sections)

- Joint equidistribution of normalized Gauss sums at a fixed number of twists: Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups* (1988), Chapter 9. This is the cited input.
- Equidistribution of Jacobi sums as the characters vary: Katz–Zheng (1996) and later quantitative work (the archive cites Xi for a Jacobi discrepancy estimate). The one-variable law for $J(\alpha,\chi)$ with $\chi$ quadratic is the $r=2$ case of Katz's theorem.
- The theta LP on $Q$: Magsino–Mixon–Parshall (2019). The constant minus row and its $\sqrt2$ limit at primes: Kunisky (2023), as recorded in the Round 198 audit.
- I know of no published statement about dual certificates with boundedly many multiplicative characters in the mask. I did not search the literature for one before writing this; absence here is my recollection only.

### Predictions to compare with the rederivation

1. (1), (2), (4), the zero-mode estimate and the constant row are correct as displayed.
2. The exceptional set of Katz's theorem for the $2d$ twists is exactly the set of lifts of $k\in-\{h_i\}$, which is also exactly where (1) has a spike and where (2) fails for the $i$th translate. No further exclusion is needed for order-two sites or for pairs $h,-h$.
3. The uniformity in moving sites reduces to whether Katz's statement is uniform in the tuple of twists. I expect the explicit estimate that accompanies the theorem to settle this; this is the one place where the cited statement must be read, not remembered.
4. "Minimum over all extensions" in the note means real inversion-even extensions. I expect complex or non-even extensions to be covered at the cost of a factor two in the support, by symmetrizing; the note does not say this.
5. The finite table is a sign and normalization control only ($n\le62$) and carries no asymptotic weight.
6. Proof plan: unchanged. Neither prime obligation moves.

(End of the blind section. Everything below was written after it was saved.)

## Katz §9.4–9.6 at the primary source

Source read: the author's scanned PDF at `https://web.math.princeton.edu/~nmk/Katz-GKM.pdf`, PDF pages 83–84 (two printed pages per PDF page), printed pp. 158–161, read as page images in a browser at 170% (the scan has no reliable text layer; nothing was downloaded or saved). I transcribe the statements; the proof (pp. 161 ff., via Kloosterman sheaves) was not audited.

- **§9.4 (p. 159).** Data $(\mathbf F_q;\psi;\chi_1,\dots,\chi_r)$: $\mathbf F_q$ a finite field, $\psi$ a non-trivial additive character, $\chi_1,\dots,\chi_r$ "$r$ distinct multiplicative characters … (one of which may be trivial)". For variable $\chi\in(\text{char. group of }\mathbf F_q^\times)-\{\bar\chi_1,\dots,\bar\chi_r\}$ the point is $\theta=(g(\psi;\chi_i\chi)/\sqrt q)_{i}\in(S^1)^r$, and $\mu_{(\mathbf F_q,\psi;\chi_1,\dots,\chi_r)}$ is $\frac1{q-1-r}$ times the sum of the Dirac measures at these points.
- **Theorem 9.5 (p. 160).** "Fix $r\ge1$. In any sequence of data $(\mathbf F_q,\psi;\chi_1,\dots,\chi_r)$ as above … in which $q$ tends to $\infty$, the measures $\mu_{(\mathbf F_q,\psi;\chi_1,\dots,\chi_r)}$ tend (weak $*$) to normalized Haar measure on $(S^1)^r$."
- **Theorem 9.6 (p. 161).** For a non-trivial character $\chi(z)=\prod_{i\in A}z_i^{n_i}\prod_{i\in B}\bar z_i^{m_i}$ of the torus ($n_i,m_i>0$, $A\cap B=\emptyset$),
  $$\Bigl|\int\chi\,d\mu_{(\mathbf F_q,\psi;\chi_1,\dots,\chi_r)}\Bigr|\le\frac{\sup\bigl(\sum_{i\in A}n_i,\sum_{i\in B}m_i\bigr)}{\sqrt q}+\frac{2r}{q-1},$$
  "for any data … with $\psi$ a non-trivial additive character and $\chi_1,\dots,\chi_r$, $r\ge1$, distinct multiplicative characters of $\mathbf F_q$".

Comparison with the note's "Cited input": the tuple length is fixed, the field, the additive character and the tuple vary freely along the sequence, the trivial character is allowed among the twists, and the excluded variable characters are exactly the inverses of the twists. All four points are as the note says. The note attributes the statement to "§§9.4–9.5"; that is accurate. The uniformity in the tuple is explicit in 9.6, whose right side does not depend on the $\chi_i$ at all. Theorem 9.5 follows from 9.6 by the Weyl criterion, so the note could cite 9.6 and obtain a rate (see "A growth rate from Theorem 9.6" below). `research/paley-199-audit-check.py` tests my transcription of 9.6 numerically (all monomials of small degree, random distinct tuples including the trivial character, four fields); see "Katz 9.6 as transcribed" below.

## Comparison with the pre-dispatch record

Opened after the blind section was saved: `coordination/missions/round-199/sparse-character-dual.md`, `coordination/drafts/round-199-dependency-assessment.json`, `coordination/shared-obligations/round-199-before.json`, `coordination/round-199-inflight.json`.

- **Single lane.** One call, no concurrent pair, no shared ID. My blind expectation (no simultaneous overlap) agrees with the record.
- **Sequential dependencies were recorded.** The assessment names "the earlier opposite-point/triangle formulas, graph-shape barriers, spectral Jacobi shift calculations and square controls" as sequential dependencies and says "a joint endpoint law (possibly Katz Thm 9.5) is needed for adaptive frequencies; marginal eigenvalue bounds alone do not settle that". The mission's "Why" lists `fourier.md`, `parallel-witness-6.md` and `parallel-graph-shapes-23.md` as prior art and asks the worker to check whether they already treat moving supports. This is the overlap of my blind table, and unlike Round 198 it was written down before dispatch. I have no missed overlap to report.
- **Where my blind judgment is stronger than the record.** The record treats the outcome as open ("Does any fixed $m$ improve the R198 leading constant?"). I judged it predictable: the dependency assessment itself contains the proof in one sentence, and Rounds 3, 80, 81 and 93 had already applied Katz's estimate to boundedly many field-dependent shifts. "Spectral Jacobi shift calculations" presumably refers to those rounds; the mission's reading list does not include them, and the worker found them unaided. A narrower call ("write down the corner argument for moving characters and state the support barrier") would have produced the same note. I classify this as a recording call with a foreseeable answer, correctly scoped, and not as a duplicate.
- **What the record did not anticipate.** The archive's own input is Theorem 9.6, which is quantitative. The mission says "Do not extend a fixed-$m$ proof to growing $m$ without a new uniform estimate." No new estimate is needed: 9.6 already is one (section "A growth rate from Theorem 9.6").
- `candidate_ids_by_call` is empty, while the mission's proof obligation is the upper prime target. Same observation as in the Round 198 audit; I record it and do not judge it.
- Timing as recorded in the inflight manifest, not verified by me: worker lane started at epoch 1795612265, audit requested at 1795612506 (240 s later). The worker files have modification time 13:14 UTC on 2026-11-25.

## What was checked and how

| Item | Method | Result |
|---|---|---|
| Identity (1), all $k$ including $k=0$ and spikes | by hand; floating, direct (non-FFT) transform, random full-support and sparse symmetric coefficients, 28 fields | correct |
| $\lambda_0=-1$, $\lvert D_-\rvert=n/2$, inversion symmetry of $s$ | by hand; exact integers, 28 fields | correct |
| Two-lift formula (2), both Gauss signs | by hand; floating at every full character for two additive characters with $\gamma=+1$ and $\gamma=-1$, 28 fields | correct |
| Katz §9.4, Theorems 9.5, 9.6 | primary source, page images | cited correctly; 9.6 is stronger than what is used |
| Distinctness of the $2d$ twists, exceptional modes, order-two sites, pairs $h,-h$ | by hand | correct |
| Uniformity in moving sites, no coefficient bound | by hand, from 9.5 as stated (and directly from 9.6) | correct |
| (4), zero-mode estimate, constant row, weak duality | by hand; LP | correct |
| Existence of the maximum | by hand | correct |
| "Minimum over all extensions" | by hand | correct for real inversion-even extensions; extends to arbitrary complex extensions with a factor 2 (C2) |
| Square controls, $r\equiv1$ and $r\equiv3\pmod4$, $r$ prime or prime power | by hand; exact integer checks at 10 squares; LPs at 6 squares | correct |
| Implication under (U) | by hand | correct as stated |
| Finite table | independent recomputation, own field arithmetic, every support with $\lvert S\rvert\le m$, $m\le4$ | all 50 printed values reproduced to 7 decimals |
| Worker's checker | read; replayed | reproduces the note's table; what it does not test is listed below |
| Statement (3) at finite order | exhaustive and sampled corner statistics, $q\le10^6$ | consistent; slow (see "Finite evidence") |
| Prior shifted-moment estimates (Rounds 3, 80, 81, 93) | compared with 9.6 as transcribed; shifted mixed moments recomputed at 9 orders | consistent |

No statement of the note is wrong. I list two sharpenings (C1, C2) and three clarifications (C3–C5) at the end.

## Mathematics

### Identity (1) and the normalizations

On $Q$, $s(1)=0$, so $2\,1_{D_-}=1-\delta_1-s$ pointwise (check the three cases $x=1$, $x\in D_+$, $x\in D_-$). With $w=\sum_ha_h\eta_h$: $\widehat w(k)=n\,a_{-k}$, $\widehat{\delta_1w}(k)=w(1)=b$, $\widehat{sw}(k)=\sum_ha_h\lambda_{k+h}$. Hence $2\widehat f(k)=2+t^{-1}(n\,a_{-k}-b-\sum_ha_h\lambda_{k+h})$, which is (1), at every $k$ and for every coefficient vector, with no exception at $k=0$ or at the spikes. $w$ real and inversion-even is equivalent to $a_{-h}=a_h\in\mathbb R$. $D_-$ is inversion-stable because $s(x^{-1})=\chi(x-1)\chi(x)=s(x)$ on $Q$ when $\chi(-1)=1$; so $f$ is real and even, which the LP requires. $f(1)=1$ because $1\notin D_-$.

Normalization of the family: $t^{-1}$ in front of the mask, unnormalized transform, mass $=\widehat f(0)$. With these, the constant $a_0$ enters the mass as $\frac n{2t}a_0\approx\frac t4a_0$ and the generic constraint as $-a_0\lambda_k/t$, so $a_0\le2+o(1)$ corresponds to mass $\frac t2(1+o(1))$. The same scaling is used in `fourier.md` with $p^{-1/2}$. Consistent.

### The two-lift formula (2)

For a lift $\alpha$ of $\eta_j$, $\lambda_j=\sum_{x\ne0}\frac{1+\chi(x)}2\alpha(x)\chi(1-x)=\frac12(J(\alpha,\chi)+J(\alpha\chi,\chi))$. For $j\ne0$ neither $\alpha$ nor $\alpha\chi$ is trivial, so $J(\alpha,\chi)=g(\alpha)g(\chi)/g(\alpha\chi)$ and $J(\alpha\chi,\chi)=g(\alpha\chi)g(\chi)/g(\alpha)$ (the second uses $\alpha\chi\cdot\chi=\alpha$). With $u=g(\alpha)/g(\alpha\chi)$, $|u|=1$, the two normalized Jacobi sums are $\gamma u$ and $\gamma\bar u$, and $\lambda_j/t=\gamma\operatorname{Re}u$. $\gamma=g(\chi)/t=\pm1$ since $g(\chi)^2=\chi(-1)q$. Replacing $\psi$ by $\psi(c\,\cdot)$ multiplies $g(\alpha)$ by $\bar\alpha(c)$, hence $u$ by $\chi(c)$ and $\gamma$ by $\chi(c)$; the product is unchanged, as it must be. The audit checker verifies (2) at every nontrivial pair of lifts for the trace character and for its twist by a non-square, and asserts that the two have opposite $\gamma$. The worker's checker tests one additive character per field.

### Joint endpoints: twists, exceptional modes, collisions

Sites $h_1,\dots,h_d$ distinct in $G$, lifts $\beta_i$ of $\eta_{h_i}$, Katz tuple $(\beta_1,\beta_1\chi,\dots,\beta_d,\beta_d\chi)$, $r=2d$.

- *Distinctness.* $\beta_i\ne\beta_i\chi$; for $i\ne j$ the restrictions to $Q$ differ. So the $2d$ characters are distinct for every choice of sites, including $h=0$ (lifts $1,\chi$; Katz allows the trivial character), $h=n/2$ (lifts $\rho,\rho^3$ with $\rho$ of order four, which exists because $4\mid q-1$; they are mutually inverse and still distinct), a pair $h,-h$, and $h$, $h+n/2$ together.
- *Exceptional modes.* Katz excludes the variable characters $\alpha\in\{\bar\beta_i,\bar\beta_i\chi\}$. These are the two lifts of $k=-h_i$, so the excluded set is stable under $\alpha\mapsto\alpha\chi$ and is exactly the preimage of $-\{h_i\}$. On its complement every $\alpha\beta_i,\alpha\beta_i\chi$ is nontrivial, so (2) applies to all $d$ translates $\lambda_{k+h_i}$ at once. The same $d$ modes are where (1) has its spike term $\frac nta_{-k}$. The three exceptional sets (Katz, formula (2), spike of (1)) coincide; nothing else has to be removed.
- *Two-to-one.* $\alpha\mapsto\alpha\chi$ replaces each ratio $z_i=g(\alpha\beta_i)/g(\alpha\beta_i\chi)$ by $\bar z_i$ and fixes $\operatorname{Re}z_i$. So Katz's measure, pushed forward by $\alpha\mapsto(\gamma\operatorname{Re}z_i)_i$, is the uniform measure on $\{(\lambda_{k+h_i}/t)_i:k\notin-\{h_i\}\}$.
- *Limit law.* $(x_1,y_1,\dots,x_d,y_d)\mapsto(x_i\bar y_i)_i$ is a surjective homomorphism $(S^1)^{2d}\to(S^1)^d$; it carries Haar to Haar. Real parts give a product of arcsine laws; the sign $\gamma$ preserves it.
- *Hidden relations.* I looked for an algebraic relation among shifted values that could survive at finite order: the Hasse–Davenport product formula relates $\prod_j g(\alpha\rho^j)$ over a full cyclic group of twists to $g(\alpha^N)$, which is not a shifted value, so it gives no relation inside a tuple of shifts. This agrees with Katz's theorem and with the moment recomputation below.
- $k\ne0$ in (3) is harmless and not needed (C3).

### Uniformity in moving shifts, with no coefficient bound

Theorem 9.5 is stated for "any sequence of data in which $q$ tends to $\infty$", with only $r$ fixed. The note's argument: if (3) failed for infinitely many $q$, pick failing tuples, pass to a subsequence with $d$ and the sign vector fixed; along it the uniform measures on good modes converge weakly to the product arcsine law; the box $\{e_ix_i>1-\epsilon\}$ is open in $[-1,1]^d$ with positive limit measure, so by the portmanteau inequality it has positive mass for large $q$, a contradiction. One more mode ($k=0$) has mass at most $1/(n-d)$. This is correct, and it is uniform over all tuples of at most $m$ sites because the contradiction is drawn from an arbitrary sequence of tuples. The signs $e_i$ and the sites are chosen before $k$; the coefficients $a_h$ enter only through $S$ and $\operatorname{sgn}a_h$, so no bound on $A$ is assumed when (3) is applied. (4) then reads $(1-\epsilon)A<\sum_ha_h\lambda_{k+h}/t\le2-b/t\le2+A/t$, a bound on $A$ derived from feasibility alone. Correct.

The argument by contradiction gives no threshold. Theorem 9.6 does (C1).

### Zero mode, the constant row, existence of the maximum

- At $k=0$, (1) gives $2\sum f=2+\frac nta_0-\frac bt-\sum_ha_h\lambda_h/t$ with $|\lambda_0|=1$, $|\lambda_h|\le t$; the displayed bound $|\sum f-1-\frac n{2t}a_0|\le\frac12(1+t^{-1})A$ follows (it is slightly generous). With $a_0\le A$ this is $\sum f\le1+\frac{(t+1)^2}{4t}A$, so $M_m\le1+\frac{(t+1)^2}{2(t(1-\epsilon)-1)}=(\frac12+o_m(1))t$. Correct.
- $w\equiv2t/(t+1)$: $2\widehat f(k)=2(t-\lambda_k)/(t+1)\ge0$ for $k\ne0$, mass $1+n/(t+1)=(t+1)/2$. Correct, at every eligible $q$.
- Weak duality: for plus-feasible $u$, $\sum_k\widehat u(k)\widehat f(k)=n\sum_xu(x)f(x^{-1})=n$ (supports meet only at $1$), and the $k=0$ term is $(\sum u)(\sum f)$. Correct.
- Existence: positive-definite $f$ with $f(1)=1$ has $|f|\le1$; for each support the rows form a closed bounded subset of a finite-dimensional affine space; finitely many supports. Correct. The coefficient vector representing a row need not be unique at small orders (at $q=5$, $\eta_0+\eta_1$ vanishes on $D_-$). For large $q$ it is: two representations with at most $m$ characters differ by a $w_0$ with at most $2m$ characters vanishing on $D_-$, and then $a+c\,a(w_0)$ represents the same feasible row for every real $c$, which contradicts (4) at budget $2m$ unless $w_0=0$. The note does not need this; I record it as a consistency check on (4).

### "Minimum over all extensions"

$d_q(f)$ is defined in the note as the least Fourier support of a *real inversion-even* extension of $tf|_{D_-}$, and $M_m$ is exactly the maximum over rows with $d_q(f)\le m$, so the divergence statement covers every such extension, including those that differ off $D_-$. Correct.

**C2.** The restriction to real even extensions costs nothing essential. If $w'$ is any complex function on $Q$ with $w'|_{D_-}=tf|_{D_-}$ and Fourier support $S'$, then $\frac14(w'+\overline{w'}+w'\circ\iota+\overline{w'}\circ\iota)$, $\iota(x)=x^{-1}$, is real, even, agrees with $tf$ on the inversion-stable set $D_-$, and has support in $S'\cup-S'$. So $d_q(f)\le2\,d_q^{\mathbb C}(f)$ and the unrestricted complex support diverges as well.

### Scope across eligible fields and the square controls

Katz's theorem has no restriction on the field, and (1), (2) need only $q\equiv1\pmod4$. So the restricted asymptotic $M_m(q)=(\frac12+o_m(1))\sqrt q$ holds along all prime powers $q\equiv1\pmod4$: primes, odd extensions, and squares of both kinds. The note says this and claims nothing about unrestricted theta off the squares.

Squares, $q=r^2$, $r$ an odd prime power: $q\equiv1\pmod4$ for both $r\equiv1$ and $r\equiv3\pmod4$. $B=\mathbb F_r^\times=\langle g^{r+1}\rangle\subset Q$ because $r+1$ is even; for $x\in B\setminus\{1\}$, $1-x\in B\subset Q$, so $B\setminus\{1\}\subset D_+$; $1_B$ is the indicator of a subgroup, with transform $|B|$ on its annihilator and $0$ elsewhere. Weak duality: every minus mass is at most $n/(r-1)=(r+1)/2$, which the constant row attains. Hence $M_m(r^2)=\theta_-(r^2)=(r+1)/2$ for every $m\ge1$ and $\theta_+(r^2)=r-1$, exactly. Verified in exact integers for $r=3,5,7,9,11,13,17,19,25,27$ (five in each residue class, three proper prime powers) and by LP for $r\le13$.

The controls behave as the roadmap's admission rule requires for a statement on the (U) side: the barrier is a necessary condition for a fixed gain, at squares no row has a fixed gain (the exact value is $r-1>\sqrt{q/2}$), and the barrier is vacuous there instead of false. It gives no information that separates primes from squares.

### The implication under (U)

(U) here is $\theta_+(p)\le(1+o(1))\sqrt n$ along primes $p\equiv1\pmod4$ (mission, "Current proof obligation"). $H$ is a Cayley graph on the abelian group $Q$, so $\theta_+\theta_-=n$ and the minus LP attains $\theta_-$. Under (U) an optimal minus row has $n/\sum f=\theta_+\le(1+o(1))\sqrt{p/2}$, which is at most $(1-\delta)\sqrt p$ eventually for any fixed $\delta<1-1/\sqrt2$. The fixed-$m$ bound then gives $d_p(f)\to\infty$ for every sequence of optimal minus rows and for every sequence of minus rows certifying (U). Correct, with these quantifiers: *every* row reaching the gain, *every* real even extension of it (by C2, every extension), along the sequence or subsequence on which the gain holds.

Two remarks on its strength, neither a correction. First, the hypothesis actually used is weaker than (U): any $\limsup\theta_+/\sqrt p<1$ along a subsequence forces divergence along that subsequence. Second, the implication is one-way and cannot be reversed into a test of (U): a function on $D_-$ has, without special structure, minimal extension support of order $n$, so "$d_p\to\infty$" is the expected behaviour of any row and excludes only very special certificates. In particular the earlier restricted families (opposite-point, triangle, spectral polynomials) have full character support; the barrier says nothing about them or their generalizations, and they keep their own separate obstructions.

### A growth rate from Theorem 9.6 (auditor's addition, C1)

This is my derivation; it has not been reviewed by anyone else. It uses 9.6 as transcribed above.

**Claim.** Let $q\equiv1\pmod4$, $d\ge1$ distinct sites $h_i$, signs $e_i$, $0<\epsilon<1$, $N\ge1$ an integer, $c_0(N)=\binom{2N}N4^{-N}\ge(2\sqrt N)^{-1}$. If
$$c_0(N)^d>(1-\epsilon/2)^N+\frac{d\sqrt{N/2}}{\sqrt q}+\frac{4d}{q-1},\tag{A}$$
then some $k\notin-\{h_i\}$ has $e_i\lambda_{k+h_i}/t>1-\epsilon$ for all $i$.

*Proof.* Put $P(k)=\prod_i\bigl(\frac{1+e_i\lambda_{k+h_i}/t}2\bigr)^N$ on good $k$. If no good $k$ is in the box, some factor is at most $(1-\epsilon/2)^N$ and the others lie in $[0,1]$, so the mean of $P$ over good $k$ is at most $(1-\epsilon/2)^N$. On the other hand $\bigl(\frac{1+s\cos\varphi}2\bigr)^N=\sum_{|j|\le N}c_js^je^{ij\varphi}$ with $c_j=\binom{2N}{N+j}4^{-N}$, $\sum_jc_j=1$. With $e^{i\varphi_i}=z_i=x_i\bar y_i$ the monomial $\prod_iz_i^{j_i}$ is a character of Katz's $2d$-torus with $\sum_An=\sum_Bm=\sum_i|j_i|$. By 9.6 and the two-to-one correspondence, the mean of $P$ over good $k$ is at least $c_0^d-\sum_{j\ne0}\prod_ic_{j_i}\bigl(\sum_i|j_i|/\sqrt q+4d/(q-1)\bigr)\ge c_0^d-d\,\mathbb E|j|/\sqrt q-4d/(q-1)$, and $\mathbb E|j|\le\sqrt{N/2}$ (a centred binomial with $2N$ trials). $\square$

*Consequence.* If (A) holds with $d=m$ (then it holds for all $d\le m$), every feasible representation with $|S|\le m$ has $A\le2/(1-\epsilon-1/t)$ and $M_m(q)\le1+\frac{(t+1)^2}{2(t(1-\epsilon)-1)}$. Taking $N\asymp(d/\epsilon)\log(d/\epsilon)$, (A) holds as soon as $\log q\ge C\,d\log(d/\epsilon)$. Therefore, for fixed $0<\delta<1$, every minus-feasible row with $n/\sum f\le(1-\delta)\sqrt q$ has
$$d_q(f)\ \ge\ c_\delta\,\frac{\log q}{\log\log q}$$
for all large eligible $q$, with an effective constant. This replaces "no growth rate is derived" in the note and makes the fixed-$m$ statement effective. It is far from the trivial upper bound $d_q\le n$, and I do not suggest it is sharp.

The threshold in (A) is astronomically beyond the computed range (`paley-199-audit-corners.py --threshold`, values in "Finite evidence"). The finite tables are therefore independent observations, not instances of the theorem.

## Prior shifted moment estimates

**In the archive.** I compared the four earlier uses with Theorem 9.6 as transcribed.

| Place | Statement used | Against 9.6 |
|---|---|---|
| `parallel-overlap-3.md` (2) | a nonconstant product of $j$ translated tests of degree $M$ has mean $O_j(M/\sqrt q+1/q)$; the $2j$ twists $\bar\beta_i,\chi\bar\beta_i$ are distinct | consistent: $r=2j$, $\sup(\sum_An,\sum_Bm)\le jM$ |
| `astra-surviving-80.md` (1) | a monomial in at most $2l$ translates has Gauss exponent at most $4l$ in total and mean $O(l/\sqrt p)$; exceptional lifts cost $O(l/p)$ | consistent: $\sup\le2l$, $r\le4l$, bound $2l/\sqrt p+8l/(p-1)$ |
| `entropy-heads-81.md` (1) | $\lvert\mathbb EW^a-\mathbb E\widetilde W^a\rvert\le Ca/\sqrt p$ | consistent, same count |
| `astra-minors-93.md` | products of at most four translates, repeated centres identified, error $O(p^{-1/2})$ | consistent |

All four apply the estimate to sites that depend on the field, as the Round 199 note says. They cite 9.6 (Round 93 cites §§9.5–9.6); the Round 199 note is the first to rest on 9.5 alone, which is why it has no rate. None of the four states a signed corner lower bound or optimizes a masked row over moving characters. The note's sentence "the signed joint endpoint input in (3) follows from that machinery as well" is right, and the proof of the claim in C1 is that machinery written out.

Numerical cross-check (`paley-199-audit-corners.py --moments`): for 400 random tuples per order ($d\le4$ sites, exponents $1$ to $4$, a quarter of the tuples forced to contain $h,-h$ or $h,h+n/2$), the deviation of $\mathbb E_k\prod_iX_{k+h_i}^{a_i}$ from the product of arcsine moments, divided by $(\sum a_i)/\sqrt q+4d/(q-1)+2d/n$, was at most $0.28$ at each of $q=101,125,361,961,1009,2197,10009,100049,1000033$, with no trend in $q$. Squares and non-squares behave alike, as they should: at $q=r^2$ the modes with $\lambda=r$ are a fraction $O(q^{-1/2})$ of all modes.

**In the literature (checked after the blind section).** P. Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286 (read on ar5iv: abstract, Theorems 1.1–1.5, Lemma 2.1). Theorem 1.1 there gives, for a fixed non-trivial $\eta$, equidistribution of $\arg J(\chi,\eta)$ over $\chi$ with discrepancy $O(q^{-1/4})$; with $\eta$ quadratic this is the one-site arcsine law with a rate. Theorem 1.2 there is a joint law for $(J(\chi,\eta_i))_i$ with *distinct second characters* and a common first character. The joint law needed in Round 199 is for *distinct twists of the first character with the same quadratic second character*; it is not Xi's Theorem 1.2, and it follows from Katz 9.5–9.6 through the Gauss ratio as the note says. I found no published statement of it in the form used here, and none about dual certificates with boundedly many characters; a single keyword search on the Paley LP literature returned Magsino–Mixon–Parshall, Kunisky and the hierarchy papers, none of which treats this family. This was a short search, not a survey.

## Finite evidence

All values in this section are floating point unless marked exact. Orders are small or moderate; none is in the regime where the proof (in its effective form C1) applies.

### The restricted LP

`research/paley-199-audit-check.py`: own construction of $\mathbb F_{p^k}$ (a different irreducible polynomial search and a generator found from the factorization of $q-1$), signs from the discrete logarithm, direct transforms, Gauss sums from the trace character. For each of 28 fields it checks (1) and (2) and solves the LP on every inclusion-maximal support $S=-S$ with $|S|\le m$ for $m=1,\dots,4$, the full minus LP and the full plus LP, and asserts $\theta_+\theta_-=n$.

- All 50 values of the note's table (10 fields, 5 columns) are reproduced to the 7 printed decimals.
- The note's $M_3$ is correct as a maximum over all supports of size at most 3: the maximal supports are $\{0,n/2\}$ and $\{\text{single}\}\cup\{h,-h\}$, as the checker says.
- Additional values. $M_1=$ optimized constant at every order tested (the lone character $\eta_{n/2}$ never wins). $M_2,M_4$ at the note's primes: $M_2=3.0000000,\,3.4142136,\,3.3049844,\,3.7510249,\,5.7557093$ and $M_4=3.0000000,\,3.4142136,\,3.6939220,\,4.3645250,\,6.2141664$ at $p=13,17,29,41,101$. At $p=13,17$ two characters already reach $\theta_-$. At every prime $29\le p\le197$ tested (18 primes) and at $5^3$, $M_4<\theta_-$ strictly, with $\theta_--M_4$ between $0.11$ ($p=41$) and $2.3$.
- Squares $9,25,49,81,121,169$: constant $=M_1=\dots=M_4=\theta_-=(r+1)/2$ and $\theta_+=r-1$ to $10^{-7}$. Exact integer verification of $B\subset Q$, $B\setminus\{1\}\subset D_+$ and $n/|B|=(r+1)/2$ at $r=3,5,7,9,11,13,17,19,25,27$.

Larger orders (`paley-199-audit-corners.py --lp`, columns from identity (1), all maximal supports of size at most 3), with $b=(t+1)/2$:

| $q$ | $n$ | $b$ | const $-\,b$ | $M_2-b$ | $M_3-b$ | $M_3/b$ |
|---|---:|---:|---:|---:|---:|---:|
| 101 | 50 | 5.52494 | 3.1e-2 | 2.3e-1 | 6.5e-1 | 1.11790 |
| 197 | 98 | 7.51783 | 8.7e-3 | 3.9e-2 | 2.6e-1 | 1.03521 |
| 401 | 200 | 10.51249 | 6.2e-3 | 1.2e-2 | 8.2e-2 | 1.00778 |
| 1009 | 504 | 16.38238 | 1.8e-6 | 1.2e-4 | 1.7e-2 | 1.00105 |
| 2017 | 1008 | 22.95551 | 1.7e-3 | 2.1e-2 | 7.4e-2 | 1.00322 |
| $13^3$ | 1098 | 23.93608 | 9.6e-3 | 1.8e-2 | 2.9e-2 | 1.00122 |
| $5^5$ | 1562 | 28.45085 | 1.5e-4 | 1.3e-2 | 1.3e-2 | 1.00045 |
| 4001 | 2000 | 32.12673 | 1.5e-5 | 5.2e-4 | 3.7e-3 | 1.00012 |
| 10009 | 5004 | 50.52249 | 3.7e-7 | 6.4e-6 | 9.6e-4 | 1.00002 |
| $19^2$, $31^2$ | 180, 480 | 10, 16 | 0 | 0 | $<10^{-14}$ | 1.00000 |

The gain of three characters over the explicit constant row is below one unit of mass at every order and below $0.1$ from $q=401$ on. It is not monotone ($p=2017$). This is consistent with $M_3=(\frac12+o(1))t$ and is a much faster approach than the proof explains.

### Joint corners with moving shifts

The worker's checker does not test statement (3). `paley-199-audit-corners.py` measures $\epsilon_d(q)$, the largest value over $d$ distinct sites and sign vectors of $1-\max_{k\text{ good}}\min_ie_i\lambda_{k+h_i}/t$, with the best good mode discarded once so that the extra exclusion $k\ne0$ is covered for every translate of the tuple. "all" means every tuple up to translation; "smp" means random tuples plus structured ones ($h,2h$; $h,-h$; $h,n/2$; $h,h+n/2$) plus, for $n\le6000$, a greedy adversary (the worst pair extended by every third site). $\epsilon_3^{\rm sym}$ is exhaustive over supports $S=-S$, $|S|\le3$, with symmetric signs, and the last column is the resulting bound $1+\frac{(t+1)^2}{2t(1-\epsilon_3^{\rm sym}-1/t)}$ on $M_3$ divided by $b$; given the computed spectrum that bound is a consequence of (1) alone.

| $q$ | $n$ | $\epsilon_1$ | $\epsilon_2$ | $\epsilon_3$ | $\epsilon_4$ (smp) | $\epsilon_5$ (smp) | $\epsilon_3^{\rm sym}$ | bound on $M_3/b$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 101 | 50 | 0.0105 | 0.5441 all | 1.2053 all | 1.40 | 1.66 | 1.0995 | none |
| $5^3$ | 62 | 0.1464 | 0.6433 all | 0.9846 all | 1.09 | 1.62 | 0.9846 | none |
| 401 | 200 | 0.0012 | 0.2538 all | 0.6678 all | 0.99 | 1.21 | 0.6327 | 3.40 |
| $19^2$ | 180 | 0.0004 | 0.2383 all | 0.7944 all | 0.96 | 1.13 | 0.6588 | 3.75 |
| 1009 | 504 | 0.0001 | 0.1233 all | 0.4120 smp | 0.59 | 0.93 | 0.4315 | 1.98 |
| $31^2$ | 480 | 0.0005 | 0.1269 all | 0.4924 smp | 0.65 | 0.96 | 0.4924 | 2.23 |
| 2017 | 1008 | 0.0001 | 0.0729 all | 0.2806 smp | 0.47 | 0.69 | 0.2806 | 1.51 |
| $13^3$ | 1098 | 0.0004 | 0.0781 all | 0.3682 smp | 0.47 | 0.64 | 0.3682 | 1.71 |
| $43^2$ | 924 | 0.0001 | 0.0703 all | 0.2897 smp | 0.50 | 0.73 | 0.3444 | 1.66 |
| 4001 | 2000 | 0.0000 | 0.0317 all | 0.1759 smp | 0.34 | 0.54 | 0.2779 | 1.47 |
| $67^2$ | 2244 | 0.0000 | 0.0336 all | 0.1864 smp | 0.33 | 0.57 | 0.2292 | 1.37 |
| 10009 | 5004 | 0.0000 | 0.0206 all | 0.0894 smp | 0.24 | 0.39 | 0.1295 | 1.19 |
| 20021 | 10010 | 0.0000 | 0.0083 smp | 0.0643 smp | 0.16 | 0.30 | 0.0921 | 1.13 |
| 100049 | 50024 | 0.0000 | 0.0019 smp | 0.0208 smp | 0.07 | 0.17 | not run | not run |
| 1000033 | 500016 | 0.0000 | 0.0002 smp | 0.0045 smp | 0.02 | 0.06 | not run | not run |

Readings.

1. For each $d\le5$ the worst corner defect found decreases with $q$ over four orders of magnitude, at primes, squares of both kinds, and the two odd extensions. I found no tuple, structured or greedy, that resists. Sampled columns are lower bounds for the true worst case; where a sampled $\epsilon_3$ is below $\epsilon_3^{\rm sym}$ (e.g. $q=4001$) the sampling missed the worst symmetric triple, which shows how weak sampling is as a search for bad tuples.
2. A value above $1$ means that for some tuple and sign vector no good mode lies in the required orthant at all. This happens for $d=3$ at $q=101$, for $d=4$ at $q\le125$ and for $d=5$ at $q\le401$. Statement (3) is asymptotic; it is false at these orders for small $\epsilon$, and the note does not claim otherwise.
3. The decay is slow, roughly like $(\log n/n)^{2/d}$, as expected for the extreme of $n$ points in a corner of measure $\asymp\epsilon^{d/2}$. The corner argument run on the true spectrum certifies only $M_3\le1.19\,b$ at $q=10009$, where the LP gives $1.00002\,b$. So the finite LP values are not small *because* of the mechanism in the proof; the proof bounds a worst case over coefficient signs that the optimizer does not come near.
4. Squares are indistinguishable from primes in every corner column. The obstruction cannot see the difference between a field where $\theta_+\approx\sqrt{2n}$ exactly and one where it is conjectured to be $\approx\sqrt n$.

### The effective threshold (C1)

`paley-199-audit-corners.py --threshold`: the least $q$ for which (A) holds for some $N$ is $1.8\cdot10^4$ ($d=1$), $1.1\cdot10^8$ ($d=2$), $5.4\cdot10^{11}$ ($d=3$), $1.7\cdot10^{19}$ ($d=5$), $5.6\cdot10^{38}$ ($d=10$), $1.9\cdot10^{80}$ ($d=20$), all at $\epsilon=0.1$; and $1.8\cdot10^{16}$ for $d=3$, $\epsilon=0.01$. The ratio $\log q/(d\log(d/\epsilon))$ at the threshold falls from $4.3$ to $1.7$ over this range, in line with the $\log q/\log\log q$ rate. The inequality in the proof of (A) (mean of the product test at least $c_0^d-d\sqrt{N/2}/\sqrt q-4d/(q-1)$) held in all 15 tested configurations at $q=961,1009,10009$ over 200 random tuples each.

### Katz 9.6 as transcribed

`paley-199-audit-check.py`, first block: for $q=13,29,25,27$, both an additive character and its twist by a non-square, $r=2,3,4$ distinct twists (half the tuples containing the trivial character), all monomials with exponents in $[-3,3]$: about $2\cdot10^5$ integrals per field, largest ratio of $|\int\chi\,d\mu|$ to the right side of 9.6 equal to $0.81$. This supports the transcription (in particular $\sup$, not sum, in the numerator and the exclusion set); it is not a test of the theorem at large $q$.

## Review of the worker's checker

`research/paley-199-sparse-check.py` (replayed: 0.6 s, output identical to the note's table).

- Correct as far as it goes. The Gauss-sum indexing (`ifft` of $\psi$ on the powers of the generator, character $j\mapsto j\bmod n$ on $Q$), the additive character on extensions (constant coefficient in the polynomial basis, a non-zero $\mathbb F_p$-linear functional), the per-orbit columns and their comparison with (1), and the enumeration of maximal supports are right. Each LP solution is re-transformed and checked for support, symmetry, nonnegativity and mass.
- It imports the field and sign routines of `paley-194-audit-theta.py`, so it is not independent of earlier rounds' field code. My construction is independent and agrees.
- It tests one additive character per field; the sign $\gamma$ happens to take one value per field. Both signs are covered in my run.
- It tests nothing asymptotic: not (3), not the uniformity, not $m>3$, and no order above 125. The note labels the block "bounded replay" and "floating", which is accurate. The assertion for squares is made only on the full LP; equality of $M_3$ at squares follows from the chain of inequalities asserted on the line before.
- Tolerances ($10^{-8}$ to $10^{-10}$) are adequate at these sizes.

## Corrections and sharpenings

No correction to a mathematical statement of the note is required. Precisely:

- **C1 (sharpening; auditor's derivation, unreviewed).** "No growth rate is derived" can be replaced: by Theorem 9.6 and the claim above, every minus-feasible row with $n/\sum f\le(1-\delta)\sqrt q$ has $d_q(f)\ge c_\delta\log q/\log\log q$ for large eligible $q$, effectively. In the other direction, taking $\epsilon=1/\log q$ in (A) gives $M_m(q)=(\frac12+o(1))\sqrt q$ uniformly for $m\le c\log q/\log\log q$ with a small absolute $c$. The mission's caution against extending to growing $m$ "without a new uniform estimate" is met by an estimate already in the cited source and already used in Rounds 3, 80, 81.
- **C2 (sharpening).** $d_q(f)$ may be taken over all complex extensions at the cost of a factor $2$ (symmetrization).
- **C3 (clarification).** The exclusion $k\ne0$ in (3) is not needed for (4): (1) is exact at $k=0$, and if $0\notin S$ the mode $k=0$ is a good mode for Katz and for (2). Harmless.
- **C4 (clarification).** The result is ineffective as written, since (3) is obtained by contradiction from 9.5; the note should either say so or cite 9.6. The finite table is far outside the effective range ($q\ge5\cdot10^{11}$ for $m=3$, $\epsilon=0.1$), so the table and the theorem are independent pieces of evidence.
- **C5 (clarification of strength).** "Any sequence of prime certificates attaining such a gain must have diverging minimum extension support" is correct. It should be read with the remark that minimal extension support is of order $n$ for a function without special structure; the barrier retires the stated family and its sub-families, and nothing else. The mission's hope that it would "eliminate many new restricted-certificate searches at once" is met only for searches phrased in characters of $Q$.

## What is established, by kind

**Archival overlap.** Constant row, two-lift formula, disjoint twist pairs at moving shifts, and the corner template are all in the archive (table in the blind section). New in Round 199: the family "at most $m$ characters of $Q$ chosen per field", identity (1) for it, the signed corner statement (3), and the support barrier. The overlap is sequential, was recorded before dispatch, and involves no recomputation of saved data.

**Mathematics (agent-checked, not certified).** For each fixed $m$, $M_m(q)=(\frac12+o_m(1))\sqrt q$ along all prime powers $q\equiv1\pmod4$; consequently $d_q(f)\to\infty$ for any rows with $n/\sum f\le(1-\delta)\sqrt q$; exact values at squares. These rest on Katz's Theorem 9.5, whose statement I read and whose proof I did not audit. C1 and C2 are additions of mine.

**Finite evidence (floating).** The note's table, reproduced independently; $M_m$ for $m\le4$ at 28 orders; $M_3$ up to $q=10009$; corner statistics up to $q=10^6$; shifted moments at 9 orders. All consistent with the statements; none is in the effective range of the proof; none bears on unrestricted theta.

**Open targets (unchanged by this round).**

1. (U): $\theta_+(p)\le(1+o(1))\sqrt n$ at primes. Open.
2. $\limsup_p\theta_+(p)/\sqrt p<1$. Open.
3. The size of $d_p$ for optimal minus rows between $c\log p/\log\log p$ and $n$. Nothing is known here; the LP values show only that $d_p>4$ for $29\le p\le197$.
4. Not a target of the roadmap, noted for the coordinator's own overlap check: the mirror family, boundedly many *positional* translates $w=\sum_jc_j\chi(u_j-x)$ with moving $u_j$, contains the opposite-point column ($u=-1$) and is not covered by this round; its Fourier side is a character sum of a quadratic polynomial twisted by a moving multiplicative character, which is not a Gauss ratio. I did not search the archive for it beyond the files listed in the blind section and I do not propose a call.

## Replay

~~~sh
.venv/bin/python -B research/paley-199-sparse-check.py               # worker, 0.6 s
.venv/bin/python -B research/paley-199-audit-check.py                # 10 s
.venv/bin/python -B research/paley-199-audit-corners.py              # 3 min 10 s
.venv/bin/python -B research/paley-199-audit-corners.py --lp         # 45 s
.venv/bin/python -B research/paley-199-audit-corners.py --moments    # about 10 s
.venv/bin/python -B research/paley-199-audit-corners.py --threshold  # under 5 s
~~~

The scripts print and write nothing; the numbers above were copied from their output on this machine (numpy 2.3.5, scipy 1.16.3, HiGHS through `scipy.optimize.linprog`). Seeds are fixed in the scripts. SHA-256: `paley-199-audit-check.py` `8cbb60fb40fafaf8280ca877f7b0f954c393a4c4e69d635a58183f529e5164f4`; `paley-199-audit-corners.py` `4f71ea6269a477516a81d3e7f5b6bc64f028c40c832f8497800cd62d182fb6ab`.

## Not checked

- The proof of Katz's Theorems 9.5–9.6. I read the statements from a scan; the transcription was tested numerically at four small fields only.
- The attribution of the prime constant of the adjacency pencil to Kunisky (taken from the Round 198 audit), and the content of `parallel-witness-6.md` beyond its headings and the summary in `fourier.md`.
- Exhaustiveness of the archive search. `research/` holds about 2,360 files; I read the files named in the blind section and ran keyword searches over the notes for a dozen phrases. An earlier statement of the moving-character family under different wording could exist.
- The literature beyond one paper and two keyword searches.
- No LP value is certified in exact or interval arithmetic. The exact statements are those marked exact (integer checks at squares and the sign identities).
- Corner statistics for $d\ge3$ beyond $n=260$, and $d=2$ beyond $n=6000$, are sampled; they are lower bounds on the worst case.
- C1 has no second reader.

## Verdict

**The note is correct, and its verdict stands: refuted for fixed character support.** Identity (1), the two-lift normalization, the treatment of spikes, order-two sites and $h,-h$ pairs, the uniformity over moving sites with unrestricted coefficients, the zero-mode estimate, the constant row, the square controls in both residue classes, the scope over all eligible fields, the minimum over extensions, and the implication under (U) all check. Katz's §9.4 and Theorem 9.5 say what the note says they say, including the trivial twist and the exact exceptional set. The table is reproduced by independent code. I found no error.

Comparison of the blind assessment with what happened. Predictions 1, 2, 3, 5 and 6 held as written. Prediction 4 held (factor two for arbitrary extensions). My predicted rate $d\le c\log q/\log(1/\epsilon)$ was too optimistic by a $\log d$: the derivation gives $d\log(d/\epsilon)\le c\log q$, that is $\log q/\log\log q$. On overlap, the blind table matches the pre-dispatch record: one lane, sequential dependencies named in advance, no missed overlap. The difference is one of emphasis: I judge the outcome to have been foreseeable from Rounds 3, 23 and 80, so the round's value is the recorded statement and not a discovery, and the proof plan is unchanged.

For the coordinator's record, in the terms of `docs/WORKFLOW.md`: no hypothesis removed, no remaining estimate made smaller; one restricted family retired, with an obstruction that holds equally at primes and at squares and therefore carries no prime-specific information; both prime obligations remain open. If the support barrier is recorded, I recommend recording it with the quantifiers of the section "The implication under (U)", with C2, and, after a second reading of C1, with the effective $\log q/\log\log q$ rate in place of bare divergence. This is an agent audit; acceptance is the coordinator's decision.
