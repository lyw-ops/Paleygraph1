# Round 200 audit of `hoffman-strictness` (`research/gpt-hoffman-strictness-200.md`)

Native Claude auditor (Claude Fable 5.2), fresh reviewer, independent agent audit for the coordinator. This is an agent assessment. It is not human acceptance and not mathematical certification. Audited bytes, as they stood in the working tree on 2026-11-25 (13:49 UTC):

| File | SHA-256 |
|---|---|
| `research/gpt-hoffman-strictness-200.md` | `eaa57eef995edd2b43117b78242411955dea9f7bec5d70d6be2d994b689dac4c` |
| `research/paley-200-hoffman-check.py` | `fec9dd9c16dc479c96a1c69a820c3f2e5e15b53e2fd9c392bc50c07bbbdcf45b` |
| `research/paley-194-nsuniv-field.py` (imported by the checker) | `8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7` |

## Blind overlap and prior-art assessment

Written and saved before opening anything under `coordination/shared-obligations/`, `coordination/drafts/`, any `coordination/*-inflight.json`, or anything in `coordination/missions/round-200/`. Read so far: `AGENTS.md`, `docs/WORKFLOW.md`, `README.md`, the worker note, the worker checker, `research/paley-194-nsuniv-field.py`, `research/gpt-neighbourhood-projectors-198.md`, `research/round-199-acceptance.json`, the first 60 lines and the verdict of `research/native-claude-audit-199.md`, the verdict of `research/native-claude-audit-198.md`, §4.2–4.3 of `research/native-claude-weighted-hp-feasibility-195.md`, the section "Three finite effects and the square control" of `research/parallel-witness-6.md`, the cyclotomic-reduction paragraph of `research/rank-partitions.md`, and the route table at the top of `research/ledger.md` (by grep). No computation was run before this section was saved. The derivations (1)–(5) of the note were worked through by hand first; the outcome of that pass is recorded as predictions at the end of this section, not as findings.

### What the claim is, in the archive's own terms

$\theta_+(q)=\vartheta(\overline H)$ is the circulant LP on $Q$: maximise $nw_0$ over Fourier probability vectors $w$ of real even rows vanishing on $D_-$. The constant minus row $\varphi=\delta_1+1_{D_-}/L$ is the dual point giving $H_q=nL/(m+L)$ (Round 198, eq. (2); Round 195 §4.2 "const. dual"; `parallel-witness-6.md` "optimized constant row"). Round 200 asks whether that dual point is ever optimal at a prime, and answers no for $p\ge13$ by linear-programming complementary slackness plus a bound on the multiplicity of $\lambda_{\min}(B)$.

### Archival overlap, by ingredient

| Ingredient of the note | Earliest archive occurrence I found | Relation |
|---|---|---|
| $H_q=nL/(m+L)$ as the optimum over $\operatorname{span}\{I,B,J\}$; equality at squares by the subfield row | Round 198 note and audit; `square-order-control.md` | Same statement. Nothing new. |
| The comparison $\theta_+<H_p$ as a question | Round 199 acceptance, `main_ranked_closeout` item 2 | Round 200 is that item. Sequential, intended. |
| $\theta_+<H_p$ at one prime, certified | `parallel-witness-6.md`, effect 3: at $p=9413$ a minus row (triangle column, then triangle plus opposite column) beats the **optimized** constant row, with an interval replay of the strict inequality | Same inequality at one prime, by an explicit better dual point. By $\theta_+\theta_-=n$ a minus row of mass $>1+m/L$ is exactly $\theta_+<H_p$. |
| $\theta_+<H_p$ numerically | Round 195 §4.2 (19 orders: $\theta_+/\sqrt n\approx1$ against const. dual$/\sqrt n\approx1.14$ to $1.39$); `data/theta-certified.csv` (rational enclosures of $\theta_+$ for primes through 1997) | Same comparison, floating or enclosed, finite list. The gap observed there is of relative size 0.1 to 0.28, not small. |
| Strictness $L<(1+\sqrt p)/2$, i.e. $H_p<\sqrt p-1$ at primes | `parallel-witness-6.md`, effect 2 (ramification of $\mathbb Q(\sqrt p)$ against $\mathbb Q(\zeta_n)$) | Different strictness (the certificate against its own ceiling), also arithmetic and also with no rate. |
| Reduction of a character matrix on $Q$ at $\zeta_n\mapsto$ a generator of $Q$ in $\mathbb F_p$, giving binomial coefficients and a rank bound | `rank-partitions.md`, "Exterior signs and localized dimensions" (binomial minors, eight primes through 521 checked) | Same device (one place above $p$, Euler's criterion, binomial coefficients $\binom n\cdot$). Round 200 uses it for eigenvalue fibres instead of kernel dimensions, and adds all places at once. |
| Two-lift formula $\sum_Qj\,s=\operatorname{Re}J(\omega^a,\chi)$ | `fourier.md`; Round 199 eq. (2) | Same identity. |
| Uniform bound on the multiplicity of an eigenvalue of $B$ at primes | not found | New in the archive as far as I can see. |
| Lower bound for $H_p-\theta_+$ by an algebraic norm | not found | New in the archive; no bearing on a fractional gap. |

Blind judgment. The qualitative outcome was predictable with near certainty from Round 195 §4.2 and from the $p=9413$ certificate: numerically the gap is a fixed fraction of $\sqrt p$ at every computed prime. What the archive did not have is a proof for all primes. The new mathematical content is therefore one lemma (bounded multiplicity of every nonconstant eigenvalue of $B$, via the vanishing pattern of $J(\omega^a,\chi)$ at all places above $p$) and its use in a diagonal-dominance argument. The square-order equality and $q=125$ are controls already in the archive in other words.

What the result cannot do, visible before reading any proof. Strict inequality at each prime is compatible with $(H_p-\theta_+)/\sqrt p\to0$. The method proves strictness by showing that the *exact* minimum eigenspace is too small to carry a feasible row; an optimal primal row can still put almost all of its Fourier mass on modes with $b_j+L=o(1)$, of which there are about $n\,\epsilon^{3/2}$ within $\epsilon\sqrt p$ of the edge by the Kesten–McKay edge law of Round 198. So I expect the proof plan to be unchanged, `cand:theta-plus-upper-primes` to be unchanged, and milestone M1 ($\limsup\theta_+/\sqrt p<1$) to be untouched.

### Sequential use of old evidence

A coordinator reading the archive could have known the inequality at every computed prime, and could have known that a qualitative proof would not move either prime obligation (Round 198 audit, item 4 of "What remains missing", says M1 needs something that separates primes from squares at leading order). I expect the pre-dispatch record either to say that this is a low-value, cheap closure of the Round 199 closeout item, with the possible outcomes "strict (expected), no rate" and "equality at some prime (would be a surprise and would matter)", or to overstate what strictness would decide. I do not expect simultaneous overlap with another lane: I see no other Round 200 worker note in `research/`.

One thing a pre-dispatch comparison could have missed: the $p=9413$ interval certificate in `parallel-witness-6.md` is already a proof of the Round 200 inequality at one prime by a different mechanism (an explicit better dual point), and that mechanism, a first-order perturbation of the constant row, is the natural competing proof of strictness. If a perturbation argument works at every prime it would also give a *computable* lower bound for the gap, which the norm bound (5) does not.

### Prior art outside the archive (from memory at this point; items checked at source are marked in the later sections)

- Lovász 1979, Theorem 9: for a regular graph $\vartheta\le-n\lambda_n/(\lambda_1-\lambda_n)$, with equality if the graph is edge-transitive. The local graph $B$ is a Cayley graph on $Q$ and is vertex-transitive; at primes its automorphism group contains $Q$ and inversion and nothing forces edge-transitivity. The converse direction (when is the ratio bound not tight for $\vartheta$) has no general theorem that I know of beyond complementary slackness: equality holds iff an optimal primal matrix has its non-constant part in the $\lambda_{\min}$-eigenspace. This is folklore and the note says so.
- Magsino–Mixon–Parshall (arXiv:1907.05971): the circulant LP on the local graph, numerics against Hanson–Petridis. I recall no theorem comparing the LP value with the ratio bound of the local graph. To be checked.
- Kunisky (arXiv:2303.16475): degree-one localization, the spectral (Hoffman-type) bound at $a=1$ being of the trivial order $\sqrt p$. Read at source in the Round 198 audit. I recall no statement that $\vartheta$ of the localization is strictly below that bound. To be checked.
- Sason (arXiv:2301.02820): equality conditions in spectral bounds for $\vartheta$ of regular graphs (edge-transitive, strongly regular). Sufficient conditions only, as I recall. To be checked.
- Stickelberger's theorem and the resulting description of the prime factorization of Jacobi sums: the place attached to $t$ divides $J(\omega^a,\chi)$ according to whether $\langle ta/N\rangle<\frac12$. Classical. The elementary proof by reducing $\sum x^k(1-x)^n$ is also classical (it is how the congruence $J\equiv-\binom{\cdot}{\cdot}$ is usually proved).
- Coincidences of Jacobi sums and of CM types of Fermat quotients: Koblitz–Rohrlich (1978), Aoki (1991, and the MPIM preprint the note cites), Coleman. For $N$ outside a short list two Fermat-quotient CM types $H_{a,b,c}$ coincide only for the obvious permutations and Galois twists. If the hypotheses cover the family $(a,n,-a-n)$ of the note, these theorems give multiplicity exactly the trivial one for all but finitely many $N$, far stronger than 78. The note claims none of this and gives a self-contained bound. To be checked at source whether the cited classification applies; the proof does not depend on it.
- I know of no published statement that $\vartheta$ of the complement of the Paley neighbourhood is strictly below the ratio bound at every prime. Absence is my recollection only at this point.

### Predictions to compare with the rederivation and the replay

1. (1), (2), the reduction of $J_a$ at every place, (3), the list $\mathcal D$, the count $|E|\le52$, the multiplicity bound 78 and criterion (4) are correct as displayed. (Hand pass: I found no error.)
2. $J_{a+n}=\overline{J_a}=J_{-a}$ is a built-in coincidence between lifts; the sign test must be, and is, consistent with it because every unit $t$ modulo $N$ is odd.
3. The true multiplicity of $\lambda_{\min}(B)$ at primes is 2 (a pair $\pm j$) or 1 in all but a few small cases, so (4) with the true multiplicity should already cover every prime above about 25 to 50. The worker's residual list of nine primes is then mostly an artifact of accidental binomial collisions at the single place used by the sieve, not of real degeneracy. To be tested by an independent exact multiplicity count.
4. The modular rank certificates are sound in the direction used (full rank modulo $\ell$ implies independence in characteristic zero), and the deficient blocks at $25$ and $49$ are real, explained by the subfield row.
5. Formula (5) is correct as an inequality, with $d=\varphi(n)/2$ an upper bound for the degree that is not sharp; it is positive exactly for $p>157^2$; it is astronomically small and says nothing about $(H_p-\theta_+)/\sqrt p$.
6. Numerically $(H_p-\theta_+)/\sqrt p$ stays near $0.27$ at primes up to the sizes the archive can solve, with no visible decay. That is evidence, not proof.
7. Proof plan: unchanged. Neither prime obligation moves.

(End of the blind section. Everything below was written after it was saved.)

## Comparison with the pre-dispatch record

Opened after the blind section: `coordination/shared-obligations/round-200-before.json` (SHA-256 `59448b28…5274`, equal to the value bound in `coordination/round-200-inflight.json`), `coordination/drafts/round-200-dependency-assessment.json`, `coordination/missions/round-200/hoffman-strictness.md` (SHA-256 `ece16daf…c47c`, equal to the manifest), `coordination/round-200-inflight.json`. Nothing under `coordination/` was modified.

| Point | Pre-dispatch record | My blind assessment | Agreement |
|---|---|---|---|
| Lanes | one lane, no concurrent pair, no other active route | one worker note, no simultaneous overlap expected | agree |
| Sequential inputs | R198 for $H_q$ and the square equality; R195 and R199 small-prime numerics "overlap the proposed controls"; to be used as inputs | same, plus `data/theta-certified.csv` | agree |
| What the call decides | "exact unrestricted equality, which cannot be settled by coincident floating LP values"; "could hold with a vanishing gap"; supported outcome must "distinguish eventual strictness, a subfamily, and a uniform fractional improvement" | strictness expected, no rate, proof plan unchanged | agree. The record does not overstate what strictness would decide. |
| $p=9413$ interval certificate in `parallel-witness-6.md` (effect 3) | not mentioned in the snapshot or the mission, although the ledger's route table records it | named as an existing proof of the inequality at one prime | **partial miss**, sequential and harmless: it does not change the question, which is about all primes |
| Closest literature for the multiplicity step | mission names Magsino–Mixon–Parshall, Kunisky, Jig #7, and Y. Benoist's Proposition 3.1 with a warning to check its hypotheses | named the Fermat-quotient CM-type literature (Koblitz–Rohrlich, Aoki) as the place where coincidences of $J(\omega^a,\chi)$ are classified | **gap in the screen**: the source that bears most directly on the worker's lemma was not in the mission. The worker found and cited Aoki on its own. See "Prior literature". |
| `cand:` ID | `candidate_ids_by_call` is empty; `remaining` restates (U) | the obligation is `cand:theta-plus-upper-primes` (the ID used in the Round 198 note) | the text is the same obligation; no ID was bound. With one lane there is no pair to classify, so nothing is "missed" in the sense of the shared-obligation README. |
| Dispatch effect | n/a | the call would still make sense as dispatched | `same`. One scope line ("check Aoki's classification before proving a multiplicity bound") would have been a cheap addition. |

The worker stayed inside the mission scope: ordinary theta with all Fourier constraints, optimized finite $H_p$, no generic-simplicity assumption, no prime-group uncertainty principle, both square classes and $125$ as controls, no asymptotic constant claimed.

## What was checked and how

| Item of the note | Method | Result |
|---|---|---|
| Graph and convention ($\theta_+=\vartheta(\overline H)$, zero pattern on $D_-$) | by hand; compared with Magsino–Mixon–Parshall Prop. 2 and eq. (2) | correct |
| Slack identity (1), equality criterion in both directions | by hand, also at the matrix level without averaging; float residual on 153 LP optimisers | correct ($\le1.4\cdot10^{-13}$) |
| (2), $J_{a+n}=\overline{J_a}=J_{-a}$, trivial and order-two exceptions | by hand; exact/float check at 19 primes | correct |
| Reduction of $J_a$ at every place above $p$, vanishing iff $k<n$ | by hand; exact check of all $(a,t)$ at 19 primes $\le197$ (98,696 pairs) | correct |
| (3), $\mathcal D$, $\lvert E\rvert\le52$, lift counts, sign conventions, bound 78 | by hand; brute force over every even $N\le2400$ | correct; 52 is attained ($N=420$); the bound 78 is far from sharp (largest class found: 8 lifts, multiplicity 4) |
| Gram bound (4) | by hand; second derivation by Fourier mass (A1) with the same threshold | correct |
| Finite complement, $5\le p\le157^2$ | worker's checker replayed; independent exact sieve at a place $\ell>10^{12}$; rank certificates at two such places; exact characteristic-zero multiplicities for $p\le3000$; certified LP enclosures for $p\le2000$ | all agree; residual list reduces to $\{13,17\}$ (or $\{13,17,37,73\}$ if all eigenvalues are bounded) |
| Square equality, both classes of $r$; $q=125$ and three further odd extensions | own field construction; exact support check; fibres and ranks at a large place; certified LP | correct |
| Formula (5) | by hand, term by term; norms at 20 primes in 512-bit ball arithmetic; weight bound on LP optimisers | correct as an inequality; see its own section and verdict |
| Literature claims of the note | primary sources fetched and read by two delegated agents; see the section for what was verbatim | accurate; one understatement (Aoki) |

## Mathematics of the strictness theorem

### The graph, the LP and complementary slackness, both directions

$H$ is the Paley graph induced on $Q$, $A$ its adjacency (connection set $D_+$), $B$ the complementary adjacency (connection set $D_-$, degree $m=n/2$; I rederived $\sum_Q\chi(1-x)=-1$, so $\lvert D_-\rvert=n/2$, $\lvert D_+\rvert=n/2-1$, and $D_-$ is inversion-closed because $\chi(-1)=1$). A feasible matrix has unit diagonal after normalization and vanishes on the edges of $B=\overline H$. That is Lovász's $\vartheta(\overline H)\ge\alpha(\overline H)=\omega(H)$, and it is $\vartheta_L(\overline{L_p})$ of Magsino–Mixon–Parshall (their Prop. 2 and eq. (2)). The Hoffman value $nL/(m+L)$ is the ratio bound of the $m$-regular graph $B$. Graph and bound match.

Matrix form, no averaging needed. $Z=B+LI-\frac{m+L}{n}J$ is positive semidefinite with kernel $\operatorname{span}(\mathbf1)\oplus E_{-L}(B)$. For feasible $X$ with $\operatorname{tr}X=n$ and $\langle J,X\rangle=nT$: $\langle Z,X\rangle=(m+L)(H_q-T)$. So $T\le H_q$, and $T=H_q$ iff $ZX=0$ iff the range of $X$ lies in $\operatorname{span}(\mathbf1)\oplus E_{-L}$. Averaging over $Q$ preserves feasibility, the objective and this range condition, and a real symmetric circulant is $f$ real and even with $w_j=w_{-j}\ge0$, $\sum w_j=f(1)=1$, $T=nw_0$. Then $\langle Z,X\rangle=n\sum_{j\ne0}(b_j+L)w_j$, which is (1).

- ($\Leftarrow$) Weights supported on $\{0\}\cup M$ with $f|_{D_-}=0$ give a feasible matrix with $\langle Z,X\rangle=0$, so $T=H_q$.
- ($\Rightarrow$) The feasible set is compact, the maximum is attained, and at $T=H_q$ every term of (1) vanishes; $b_j+L>0$ off $\{0\}\cup M$ forces the support. $\sum_jb_jw_j=0$ then forces $w_0=L/(m+L)>0$.

So equality implies a linear dependency with nonzero coefficient on the constant column among the columns $(j(x))_{x\in D_-}$, $j\in\{0\}\cup M$. The proof uses only this necessary condition, in the correct direction. The note's warning that a kernel vector alone is not sufficient for equality is right and is not needed for the theorem. Both directions were also seen numerically: at the squares the subfield row has Fourier support $\{0\}\cup\{\text{annihilator of }\mathbb F_r^\times\}\subseteq\{0\}\cup M$ and $T=H$; at 153 primes the float primal optimiser has mass $\ge1-0.8333$ outside $\{0\}\cup M$ and satisfies (1) to $1.4\cdot10^{-13}$.

I found no citable verbatim statement of this iff (see "Prior literature"); it is two lines and the note proves it.

### Identity (2), conjugacy, trivial and order-two exceptions

With $\omega(g)=\zeta_N$, $\chi=\omega^n$: $\sum_{x\in Q}j(x)s(x)=\frac12(J_a+J_{a+n})$ by inserting $(1+\chi)/2$. The substitution $x\mapsto1/x$ gives $J(\omega^a\chi,\chi)=\chi(-1)J(\omega^{-a},\chi)$, so $J_{a+n}=J_{-a}=\overline{J_a}$ and the sum is $\operatorname{Re}J_a$. Then $b_j=\frac12(n\delta_{j,0}-1-\operatorname{Re}J_a)$.

- Trivial character: with the convention that the trivial character vanishes at $0$, $J_0=J_n=-1$, consistent with $\sum_Qs=-1$ and $b_0=n/2$. The note excludes $a\in\{0,n\}$ from the definition of $J_a$ and treats $b_0$ separately. Correct.
- Order two on $Q$: $j=n/2$ has lifts $n/2$ and $3n/2$, of order four in $\mathbb F_p^\times$ (which exist since $4\mid N$); both are different from $0,n$, so $\lvert J\rvert=\sqrt p$ holds and the lemma applies. A self-inverse minimum mode has two lifts like every other mode. Nothing special is needed and the note needs nothing special.
- $\lvert J_a\rvert=\sqrt p$ needs $\omega^a$, $\chi$, $\omega^a\chi$ nontrivial: exactly $a\ne0,n$.
- Built-in coincidence: $J_{a+n}=J_{-a}$ exactly. The half-interval test must give equal patterns for $a+n$ and $-a$; it does, because every unit $t$ modulo the even number $N$ is odd, so $t(a+n)\equiv ta+n$.
- "Two points on $\lvert z\rvert=\sqrt p$ with equal real part agree up to conjugation": correct, and it is where the reduction from "equal eigenvalue" to "$J_a=J_{\pm b}$" happens. The set $E\cup(a+E)\cup(-a+E)$ is closed under the replacement $b\mapsto-b$ only in the sense used: $E=-E$, and $-(a+E)=-a+E$. Correct.

Exact check: `paley-200-audit-check.py jacobi` builds $J_a$ as an element of $\mathbb Z[C_N]$, maps it by $\zeta\mapsto g^t$ for every unit $t$, and compares with $\sum_xx^k(1-x)^n$ computed directly in $\mathbb F_p$, with the vanishing rule $k<n$, and with the closed form of the surviving term, for all $a\ne0,n$ and all units $t$ at 19 primes $13\le p\le197$. It also checks $J_{a+n}=\overline{J_a}=J_{-a}$ and (2) to $10^{-9}$, and the note's single-place formula $\sum_{x\in Q}x^a(1-x)^n\equiv n(-1)^{n-a}\binom na$ for every $1\le a<n$. No failure.

### Every place above $p$

$p\equiv1\pmod N$, so $\Phi_N$ splits modulo $p$ with roots $g^t$, $t\in(\mathbb Z/N)^\times$, and $\zeta_N\mapsto g^t$ is a ring homomorphism $\mathbb Z[\zeta_N]\to\mathbb F_p$; these are all $\varphi(N)$ places above $p$. Under it $\omega^a(x)\mapsto x^{k}$, $k=[ta]_N\in[1,N-1]$, also at $x=0$ since $k\ge1$; $\chi(1-x)\mapsto(1-x)^{tn}=(1-x)^n$ for $x\ne1$ because $t$ is odd, and both sides vanish at $x=1$. $k\ne n$ because $tn\equiv n$. In $\sum_i\binom ni(-1)^i\sum_xx^{k+i}$ the exponents lie in $[k,k+n]\subset[1,2N)$, so only the exponent $N$ can survive, it is present iff $k>n$, and its coefficient $-(-1)^{N-k}\binom n{N-k}$ is a unit modulo $p$ because $n<p$. So the image vanishes iff $k<n$ iff $\sin(2\pi ta/N)>0$. This is the Stickelberger half-interval statement for $J(\omega^a,\chi)$ proved directly. Since $J_a=J_b$ in $\mathbb Z[\zeta_N]$ gives equal images at every place, the sign condition holds for every unit $t$. Correct, with no restriction on the factorization of $N$.

### Ramanujan averages, the list $\mathcal D$, counts

$R(h)=c_N(h)/\varphi(N)=\mu(d)/\varphi(d)$ with $d=N/\gcd(h,N)$ (Hölder). With $u=\sin A\sin C\in(0,1]$ at every unit, $\mathbb E[u]\ge\mathbb E[u^2]$, and
$\mathbb E[u]=\frac12(R(a-b)-R(a+b))$, $\mathbb E[u^2]=\frac14\big(1-R(2a)-R(2b)+\frac12R(2(a-b))+\frac12R(2(a+b))\big)$.
Rearranged this is (3) exactly as displayed. Coefficients $2+2+1+1+\frac12+\frac12=7$. If every $\lvert R\rvert<\frac17$ the right side is $<1$, so some argument has squarefree order with $\varphi\le7$. The squarefree $d$ with $\varphi(d)\le7$ are $1,2,3,6,5,10,7,14$ ($15,21,30,42$ have $\varphi=8,12,8,12$): $\mathcal D$ is right, $\sum\varphi=26$. An element whose own order is in $\mathcal D$ has $\operatorname{ord}(2h)\mid\operatorname{ord}(h)$ in the divisor-closed set $\mathcal D$, so all six arguments are covered by "$a-b\in E$, $a+b\in E$, $a\in E$ or $b\in E$". Doubling is two-to-one on $\mathbb Z/N$, so $\lvert E\rvert\le52$.

Count: for one eigenvalue take all lifts $\Lambda$ (closed under $a\mapsto-a$ and $a\mapsto a+n$; a character has exactly two lifts). If $\Lambda\subseteq E$ then $\lvert\Lambda\rvert\le52$; otherwise with $a\in\Lambda\setminus E$ every $b\in\Lambda$ has $J_{\pm b}=J_a$, and since $a\notin E$ and (if $b\notin E$) one of $a\mp b\in E$, $b\in E\cup(a+E)\cup(-a+E)$, at most 156 lifts, 78 characters. Correct. Constants: 7, 26, 52, 156, 78 all verified.

Brute force (`pattern`, every even $N\le2400$, all $a\ne0,n$, all units): the containment in $E\cup(a+E)\cup(-a+E)$ never fails; $\lvert E\rvert=52$ is attained at $N=420$; inequality (3) holds with exact Ramanujan values for every coinciding pair tested; $R(h)=\mu(d)/\varphi(d)$ agrees with the float average.

The same computation shows how far 78 is from the truth. The largest class of lifts with equal-or-complementary half-interval pattern has 8 elements (multiplicity 4). Classes of 6 lifts occur exactly for $N\equiv12\pmod{24}$, $5\nmid N$; classes of 8 lifts exactly for $20\mid N$ or $24\mid N$; for the other 919 even $N\le2400$ the class is the trivial $\{\pm a,\pm a+n\}$. The lifts in the large classes have order 12 (with order 4), 20, 24 or 60. So the half-interval test alone gives multiplicity $\le4$ for every prime $p\le2401$, and it can never give 2: the exceptional classes recur for infinitely many $N$.

### The Gram bound (4)

Gram entries of the columns $j\in S=\{0\}\cup M$ on $D_-$ are $b_{k-j}$; the diagonal is $m$; for $j\ne k$ in $S$ the character $k-j$ is nonconstant and $\lvert b_{k-j}\rvert=\frac12\lvert1+\operatorname{Re}J\rvert\le\frac12(1+\sqrt p)$. Strict diagonal dominance: $\lvert M\rvert\frac{1+\sqrt p}2<\frac{p-1}4$ iff $2\lvert M\rvert+1<\sqrt p$. With $\lvert M\rvert\le78$ this is $p>157^2=24649$. Correct. The bound $\lvert b\rvert\le(1+\sqrt q)/2$ holds at every prime power, so (4) is a field-general criterion; only the multiplicity bound is prime-specific. That is the right place for the prime/square distinction to enter: at $q=r^2$ the true $\lvert M\rvert\ge(r-1)/2$, exactly the threshold.

Second derivation (auditor's remark A1, used again for (5)). For every feasible $w$ and every character $k$, summing $f\bar k$ over $D_-$ gives $w_k\le L/(m+L)$. Sort the nonconstant modes by $e=b_j+L$ and let $e_K$ be the $(K+1)$-th smallest value, with multiplicity. Then for every $K\ge0$ and every prime power $q\equiv1\pmod4$
$$H_q-\theta_+(q)\ \ge\ \frac n{m+L}\Big(1-\frac{(K+1)L}{m+L}\Big)e_K. \tag{A1}$$
(The $K$ modes of least excess and the constant mode carry at most $(K+1)L/(m+L)$ of the probability; the rest sits on modes of excess $\ge e_K$.) With $K=\lvert M\rvert$, $e_K>0$ and the bracket is positive when $(\lvert M\rvert+1)\cdot2/(\sqrt q+1)<1$, i.e. $2\lvert M\rvert+1<\sqrt q$: the same threshold as (4), by an argument that does not use the Gram matrix. The two derivations agree.

### Verdict on the analytic part

For $p>157^2$ the proof is complete and elementary. I found no gap.

## The finite complement, traced

### Logic of the worker's certificate

1. Sieve at the place $\omega(x)\mapsto x$ above $p$: equal eigenvalues have equal residues $(-1)^a\binom na\bmod p$, $1\le a<n$ (one lift per nonconstant character, so no aliasing; the formula was checked directly, see above). The largest residue class $\beta(p)$ bounds every multiplicity from above. If $(2\beta+1)^2<p$, (4) applies. Sound. Distinct eigenvalues can share a residue; that only weakens the bound.
2. Residual primes: a prime $\ell\equiv1\pmod n$ and an element $z$ of exact order $n$ modulo $\ell$ give a ring homomorphism $\mathbb Z[\zeta_n]\to\mathbb F_\ell$ (the checker verifies $z^n=1$ and $z^{n/d}\ne1$ for every prime $d\mid n$, so $z$ is a root of $\Phi_n$; composite $n$ is handled correctly, and character $a$ is evaluated as $z^{a\cdot\log}$, so characters of smaller order are not aliased). The partition of $1\le a<n$ by $b_a\bmod\ell$ is coarser than the partition by eigenvalue, so $M$ lies in one block $F$. Full column rank of $\{0\}\cup F$ on the rows $D_-$ modulo $\ell$ means a maximal minor is a unit modulo $\ell$, hence nonzero in $\mathbb Z[\zeta_n]$, hence the columns are independent over $\mathbb C$, and so are the columns of the subset $\{0\}\cup M$. The checker tests every block, so it does not need to know which block contains the minimum. Sound. A deficient rank modulo $\ell$ proves nothing, as the note says.
3. The elimination in `finite_rank` is a correct echelon reduction. For $p=17,29,149$ the checker's $\ell$ equals $p$; that is a legitimate place of $\mathbb Z[\zeta_n]$ since $p\equiv1\pmod n$.

Replay: `.venv/bin/python -B research/paley-200-hoffman-check.py`, 1.7 s, exit 0, output identical to the note (1347 of 1356 pass; residual $5,13,17,29,37,61,73,149,157$; blocks full rank except the expected ones at $5$, $25$, $49$; $125$: one singleton and ten blocks of six).

### Independent path 1: exact fibres at a large place, all 1356 primes

`paley-200-audit-check.py sieve` shares no code with the worker's checker or the R194 module: primitive root searched downward, $D_-$ by Euler's criterion, and the reduction of **all** $b_j$ at one place $\ell\equiv1\pmod n$ with $\ell>10^{12}$ (deterministic Miller–Rabin; characteristic different from $p$; no binomial formula). At that size accidental collisions are improbable (about $n^2/\ell\le1.5\cdot10^{-4}$ per prime), and any collision would only enlarge a block.

- Largest exact fibre $\mu(p)$ over all nonconstant eigenvalues: 1 at $p=5$; 2 at 759 primes; 3 at 145; 4 at 451. Never more than 4.
- $(2\mu+1)^2<p$ fails only at $p\in\{5,13,17,37,73\}$.
- The fibre containing $\lambda_{\min}$ has exactly 2 elements at every one of the 1355 primes $13\le p\le24649$ (the minimum is located by a float FFT; its fibre is exact). With that fibre, (4) fails only at $\{5,13,17\}$.
- The float clusters (tolerance $10^{-9}$) coincide with the exact fibres at every prime.

So in this range $\theta_+<H_p$ follows from (4), or from (A1), for every prime $p\ge29$ using the fibre of the minimum, and for every prime except $13,17,37,73$ using only the float-free bound $\mu$.

### Independent path 2: rank certificates at two large places

`rank`: for every prime $p\equiv1\pmod4$, $p\le400$ (so all of $13,17,37,73$ and all nine of the worker's residual primes), the fibre partition is computed at two places ($\ell>10^{12}$ and $\ell>3\cdot10^{12}$), found identical, and every block with the constant column has full column rank at both. At $p=5$ the single block has rank 1 of 2, the equality case.

### Independent path 3: exact multiplicities in characteristic zero

`paley-200-audit-lp.py exactmult` decides equality of eigenvalues rigorously for $13\le p\le3000$ (210 primes): $b_j-b_k$ is an algebraic integer of $\mathbb Q(\zeta_n)^+$ whose conjugates are differences of nonconstant eigenvalues, so it is $0$ or at least $p^{-(d-1)/2}$ in absolute value; ball arithmetic at $\frac{d+1}2\log_2p+192$ bits separates the two cases for every consecutive pair. Result: the characteristic-zero partition equals the fibre partition at the large place at all 210 primes; the largest multiplicity is 2 at 119 primes, 3 at 24, 4 at 67; **the multiplicity of $\lambda_{\min}(B)$ is exactly 2 at all 210 primes.** (This is the norm argument of (5) used as an equality test.)

### Independent path 4: certified LP enclosures, no multiplicity argument

`paley-200-audit-lp.py primes` does not use the multiplicity lemma, the Gram matrix or any rank. It solves the plus and minus LPs in floating point, reads the returned doubles as exact rationals, encloses every Fourier coefficient in 160-bit balls (Arb), shrinks the row by a certified $\delta\le2.2\cdot10^{-8}$ to make it exactly feasible, and uses weak duality ($\theta_+\le n/\text{(minus mass)}$) and a ball enclosure of $L$ over all modes. For all 146 primes $13\le p\le2000$, $p\equiv1\pmod4$, and for $p\in\{3001,4001,5009,6469,7853,9281,10009\}$, 153 primes in all, it certifies $\theta_+<H_p$. At $p=5$ it certifies $\lvert H-\theta_+\rvert<10^{-6}$ (equality is exact by hand). The enclosures agree with the 27 saved values in `data/theta-certified.csv` and `data/theta-large.csv` to relative $3.4\cdot10^{-9}$.

### The residual primes, side by side

$\beta$ is the worker's binomial bound at the place above $p$. "Exact partition" is the characteristic-zero partition of the $n-1$ nonconstant modes (path 3). Block lists are written by size: $2^7,3$ means seven blocks of two and one of three. The two ends of each enclosure of $\theta_+$ agree to the nine decimals shown.

| $p$ | $\beta$ | worker's $\ell$, blocks | exact partition | $\lvert M\rvert$ | $\theta_+$ | $H_p$ | reason it was residual |
|---|---|---|---|---|---|---|---|
| 13 | 2 | 7: $1,2^2$ | $1,2^2$ | 2 | 2.000000000 | 2.400000000 | genuine: $(2\cdot2+1)^2\ge13$ |
| 17 | 2 | 17: $1,2^3$ | $1,2^3$ | 2 | 2.343145751 | 2.666666667 | genuine: $25\ge17$ |
| 29 | 4 | 29: $1,2^4,4$ | $1,2^6$ | 2 | 3.317667207 | 4.247705629 | accidental collisions at the place above $p$ |
| 37 | 3 | 19: $2^7,3$ | $2^7,3$ | 2 | 3.759885298 | 4.750288808 | genuine triple, not at the minimum |
| 61 | 4 | 31: $2^{11},3,4$ | $2^{13},3$ | 2 | 4.900859819 | 6.805821556 | accidental at $p$ ($\beta=4$ against 3) |
| 73 | 4 | 37: $1,2^7,4^5$ | $1,2^{15},4$ | 2 | 5.377192643 | 7.330588635 | genuine quadruple, not at the minimum |
| 149 | 6 | 149: $1,2^{25},4^4,6$ | $1,2^{36}$ | 2 | 8.188355905 | 11.176739824 | accidental |
| 157 | 6 | 79: $2^{25},3,4^6$ | $2^{37},3$ | 2 | 8.694876941 | 11.529924872 | accidental ($\beta=6$ against 3) |

Hand check at $p=13$: $H$ is the hexagon, $B=\overline{C_6}$ has eigenvalues $3,-2,0,1,0,-2$, $L=2$, $H_{13}=12/5$, and $\theta_+=\vartheta(\overline{C_6})=6/\vartheta(C_6)=2$. At $p=17$: $L=2$, $H_{17}=8/3$, $\theta_+=4(2-\sqrt2)$.

For $13\le p\le3000$ the binomial bound exceeds the exact largest multiplicity at 198 of 210 primes (by 1 to 7); it is the only cause of four of the nine residual entries ($29,61,149,157$). This costs nothing in rigour.

### Exact exceptions versus accidental modular collisions

Three kinds of coincidence have to be kept apart.

1. **Forced by symmetry.** $b_j=b_{-j}$ always; at $q=p^k$ also $b_j=b_{pj}$ (Frobenius preserves $D_-$), which gives the blocks of six at $125$, $13^3$, $17^3$ and of ten at $5^5$.
2. **Genuine arithmetic coincidences at primes** (new to me; my blind prediction 3 did not anticipate them). They are proved in characteristic zero for $p\le3000$ (path 3) and seen as exact fibres at $\ell>10^{12}$ up to $157^2$, in 596 of 1356 primes:
   - $p\equiv1\pmod{24}$: the four characters of $Q$ of order 12 (lifts of order 24) share one eigenvalue. Realised at all 46 such primes $\le3000$, and every one of the 321 such primes $\le157^2$ has a fibre of size 4. The common value is a rational integer in the cases I looked at ($3,-1,6,-3,8,5$ at $p=73,97,193,241,313,337$).
   - $p\equiv1\pmod{20}$: the four characters of order 10 share one eigenvalue at 21 of 48 primes $\le3000$ (for example $101,181$, not $41,61$).
   - $p\equiv13\pmod{24}$: the two characters of order 6 and the character of order 2 share one eigenvalue at 27 of 53 primes $\le3000$ (for example $37,61,157$, not $13,109$). A triple also occurs at $p\equiv1\pmod{24}$ ($193,313$).
   - $p\equiv1\pmod{60}$: characters of order 30 pair up further ($181,541$: three fibres of size 4).
   These are exactly the orders ($12,20,24,60$ for the lift) at which the half-interval patterns coincide in the brute force, and they are in the exceptional set of Aoki's classification (below). They are low-order characters whose Jacobi sums lie in small fields. **None of them involves $\lambda_{\min}$** in the range computed: the minimum has multiplicity exactly 2.
3. **Accidental modular collisions**: distinct eigenvalues with equal residue at one place. In the worker's table the blocks of size 4 at $p=29,61,149,157$, four of the five blocks of size 4 at $p=73$ and the block of size 6 at $p=149$ are of this kind (compare the exact partitions above), as are the binomial collisions. They disappear at $\ell>10^{12}$.

The worker's certificates are insensitive to the distinction, because every block is tested and a block that is too large only makes the rank test harder to pass. The note's sentence "A residue class can contain several distinct eigenvalues, so its cardinality is an upper bound" is the correct reading. The note does not mention the genuine coincidences of kind 2. It does not need them, and its uniform bound allows for them.

One numerical trap, recorded because my first run fell into it. Near $\lambda_{\min}$ distinct eigenvalues are extremely close: the angles of $J_a$ are equidistributed, so $b_j+L\approx\frac{\sqrt p}4(\theta_j^2-\theta_{\min}^2)$ with $\theta\sim1/n$. The gap between $\lambda_{\min}$ and the next eigenvalue is of order $p^{-3/2}$ (times $p^{3/2}$: median 62, minimum 0.017 over $1000\le p\le157^2$), as small as $5.9\cdot10^{-9}$ at $p=20477$, and two distinct pairs lie $4\cdot10^{-7}$ apart at $p=4013$. A float tolerance of $10^{-6}$ merges distinct eigenvalues. Any float statement about $\lvert M\rvert$ at these sizes needs a tolerance justified against the exact partition; the worker avoided floats entirely, which was the right call.

### Prime powers

`powers` uses its own construction of $\mathbb F_q$ (irreducible modulus searched downward, generator by order test and full enumeration, $\chi$ by parity of the discrete logarithm).

- Squares $q=r^2$, $r\in\{3,5,7,9,11,13,17,19,23,25,27,29,31\}$ (seven with $r\equiv3$, six with $r\equiv1\pmod4$): the subfield indices are disjoint from $D_-$ (exact), so $1_{\mathbb F_r^\times}$ is a plus row of mass $r-1$; the reduction of $b_j$ at $\ell>10^{12}$ equals $-(r+1)/2$ on every nonzero annihilator frequency (exact modulo $\ell$); float $L=(r+1)/2$ and $H=r-1$ to nine digits; the block containing the annihilator is rank-deficient. With $H_{r^2}\le r-1$ from Round 198 this is $\theta_+=H=r-1$ in both classes. Certified LP enclosures at $q=9,25,49,81,121,169,289,361$ give $\lvert H-\theta_+\rvert<10^{-6}$.
- For $r\equiv1\pmod4$ the minimum eigenspace is exactly the annihilator in every case tested. For $r\equiv3\pmod4$, $r\ge7$, it is strictly larger: $\lvert M\rvert=5,9,21,21,25,29$ against $3,5,9,11,13,15$ annihilator modes at $r=7,11,19,23,27,31$. The equality witness uses only the annihilator. The note's wording ("a deficient block containing the nontrivial annihilator") is accurate; a reader should not infer $M=$ annihilator.
- Odd extensions $125$, $13^3$, $5^5$, $17^3$: exact fibres are Frobenius orbits ($1,6^{10}$; $1,2^2,6^{182}$; $1,10^{156}$; $1,2^3,6^{408}$), the fibre of the minimum with the constant column has full rank, and $\theta_+(125)\in[7.569974665,7.569974665]<H_{125}=10.144261092$ is certified by the LP path. At $125$ criterion (4) fails ($13^2>125$) and the rank test is needed, as in the note. No claim about odd extensions is made by the theorem; the multiplicity lemma is stated and proved for prime fields only.

## Prior literature at primary sources

The sources were fetched and read by two delegated agents in this session; I did not open the PDFs myself. "Verbatim" means the agent had the source text; "summary" means it had only a tool-generated summary and I treat the item as unverified.

- **Magsino–Mixon–Parshall, arXiv:1907.05971** (HTML v1, verbatim). Prop. 2 is the circulant LP for $\vartheta_L$ without entrywise nonnegativity, Prop. 3 adds it ($\vartheta_{LS}$), eq. (2) is $\omega(G_p)\le\vartheta_L(\overline{L_p})+1$. No Hoffman, ratio or spectral bound of the local graph appears anywhere in the paper; the only theorem cited about $\vartheta$ is the vertex-transitive product identity. Conjecture 6 concerns $\vartheta_{LS}$ against Hanson–Petridis. The note's description is accurate. No strictness statement.
- **Kunisky, arXiv:2303.16475** (verbatim for Conjectures 1.8–1.9, Remark 1.10, eq. (6); Theorems 1.18–1.19, Remark 5.2, Prop. 6.1 only by summary in this audit; they were read at source in the Round 198 audit). §5.1 expresses the eigenvalues of the degree-one localization by Jacobi-type sums and notes that each appears twice. Nothing on exact multiplicities, nothing on tightness of the spectral bound for $\vartheta$; eq. (6) records $1+\vartheta\approx\sqrt{p/2}$ as empirical. No strictness statement.
- **Sason, arXiv:2301.02820** (Prop. 1 verbatim). $\vartheta(G)\le-n\lambda_n/(d-\lambda_n)$ for regular $G$, with equality if $G$ is edge-transitive or strongly regular. Sufficient conditions only; no characterization of equality. Accurate in the note.
- **Lovász 1979, Theorem 9**: not read at the primary source. Its statement is confirmed through Sason's citation and Haemers, arXiv:2102.05529.
- **Equality criterion as an iff**: not found verbatim in any source reached (Godsil–Meagher not accessible). Zhou, arXiv:2405.03115, Cor. 6.24, is the rank-one (independent set) case. The note is right to prove it and call it standard.
- **Jig #7** (`jig.so/p/7`; statements 15–20 verbatim, 1–14 by summary). Twenty statements, among them a second-moment ceiling and an unproved remark that the ratio bound cannot reach $1/\sqrt2$. None asserts $\vartheta$ strictly below the ratio bound at primes; none discusses the squares. The note's description is accurate.
- **Koblitz, Canad. Math. Bull. 34 (1991)** (verbatim). Eq. (7) is Stickelberger for $J(\chi^j,\chi^j)$ with $\chi$ of odd prime order $d$ over $\mathbb F_{p^f}$, with the half-interval reading of the exponents; a lemma there proves distinctness of such Jacobi sums for distinct Frobenius cosets from (7). A fair pointer to the half-interval form and a methodological precedent; not a statement about $J(\omega^a,\text{quadratic})$ over $\mathbb F_p$ with $N=p-1$.
- **Y. Benoist, arXiv:2406.11529v2** (HTML, through the fetch rendering). Prop. 3.1: $J(\bar\chi_1,\chi_2)/J(\chi_1,\chi_2)$ is a root of unity iff $\chi_1$ is quadratic or the orders are one of six small pairs. §4.3 proves the forward direction by reducing modulo a prime above $p$ with $\sum x^{-j}(1-x)^{-k}=-\binom{j+k}k$: the same device as the note's reduction. It does not classify $J(\alpha,\chi)=J(\beta,\chi)$. The note says exactly this.
- **Aoki, MPIM preprint 89-82** (scan, read at source: introduction, Theorem 1.8, §8, tables of §9; the published version, Amer. J. Math. 113 (1991), was not accessed). It classifies, for every modulus $m$ outside the explicit finite set $\mathcal E=\{2,3,4,6,8,9,10,12,14,15,18,20,21,22,24,26,28,30,36,39,40,42,48,54,60,66,72,78,84,90,120,156,180\}$, all coincidences of Fermat CM types $H_{a,b,c}$ (Theorems 0.1 and 0.3), for general $m$ including even $m$. The type $(a,m/2-a,m/2)$, whose half-system is the units in $[0,m/2]$, is the note's half-interval set and appears explicitly (group (3) of Theorem 0.1; Table I-1). **Inference, not a statement of the preprint and not verified by me:** matching against the nine forms of Theorem 0.3, the agent concludes that for a character $\omega^a$ whose relevant modulus is outside $\mathcal E$ (in particular of order above 180) the only $b$ with $J_b\in\{J_a,\overline{J_a}\}$ are $\pm a,\pm a+n$. If that holds, the true uniform multiplicity bound is the one coming from the finite set $\mathcal E$, and my computations ($\le4$ everywhere tried, exceptional lifts of order $12,20,24,60$, all in $\mathcal E$) are consistent with it.
- **Koblitz–Rohrlich, Canad. J. Math. 30 (1978)** (verbatim): Theorem 1 needs $N$ prime to 6 and never applies to $N=p-1$; Theorem 4 ($N=2^n$) contains pairs with an entry $N/2$. **Akiyama, Acta Arith. 75 (1996)** (author's copy): pure Jacobi sums with quadratic second character over $\mathbb F_{p^2}$, with sporadic cases at orders 24 and 60. Coleman, Yamamoto, Shiratani–Yamada: not read.
- Also reached, with nothing on strictness or multiplicities: Wang–Shen–Kobzar, Gaar–Pucher (arXiv:2412.12958), the Randomstrasse101 problem list (arXiv:2603.29571).

Assessment. (i) I found no prior statement that $\vartheta$ of the complement of the Paley neighbourhood is strictly below its ratio bound at every prime. Within the sources reached, the theorem is new as a statement; absence is not proven. (ii) The multiplicity lemma is not new in substance: the half-interval reduction is classical, and Aoki's classification very likely contains a sharper result. The note claims no priority for the arithmetic and gives a self-contained proof, which is the honest framing, but its sentence that the Fermat-Jacobian literature "studies related coincidences" understates how directly Aoki's type $(a,m/2-a,m/2)$ covers the case. (iii) The equality criterion is folklore.

## Limitations of the theorem: no fractional gap

Pointwise strictness is all that is proved. The note says so ("leaves a fixed fractional saving over $\sqrt p$ unresolved") and I confirm that nothing stronger follows from its method.

- What the method can give, at best. Every bound of the note's type uses only $w_k\le L/(m+L)\le2/(\sqrt p+1)$ and the location of the eigenvalues. Its optimal form is (A1). Evaluated on the float spectrum at every prime $29\le p\le157^2$ and optimized over $K$, it gives $G(p)$ with $G\sqrt p\in[0.033,5.6]$; for $p>20000$, $G\in[1.9\cdot10^{-3},1.4\cdot10^{-2}]$, with the optimal $K\approx\sqrt p/3$ (52 at $p=24593$). With $K=\lvert M\rvert=2$ (the note's choice, with the true gap in place of the norm bound) it gives between $1.1\cdot10^{-8}$ and $1.3\cdot10^{-3}$ for $p>20000$. The heuristic reason is the arcsine edge: the $K$-th excess is about $\frac{\sqrt p}4(\pi K/n)^2$, so the best (A1) is about $2\pi^2/(27\sqrt p)\approx0.73/\sqrt p$. **The additive gap provable this way tends to zero**, like $p^{-1/2}$ at best. A positive fraction of all modes lies within $\epsilon\sqrt p$ of the edge for every fixed $\epsilon$, so a per-mode weight bound of order $p^{-1/2}$ cannot keep the optimal $w$ away from the edge.
- What is observed. Certified at 153 primes: $(H_p-\theta_+)/\sqrt p\in[0.2215,0.2889]$ for $200\le p\le10009$, mean $0.27$ for $1000\le p<2000$ and $0.28$ at the seven larger orders, with no decay; the smallest value over $p\ge13$ is $0.0785$ at $p=17$. On the float primal optimiser $\sum_j(b_j+L)w_j\approx0.15\sqrt p\,(1-w_0)$: the optimal Fourier mass sits at mean excess $0.15\sqrt p$, on about $n/2$ modes, with $10^{-12}$ to $0.5$ of it on $M$.
- The distance between the provable $\lesssim10^{-2}$ and the observed $\approx0.28\sqrt p$ is the whole of the open problem. A uniform bound $H_p-\theta_+\ge c\sqrt p$ is milestone M1 and needs its own proof, with an input that controls where an optimal $w$ puts its mass. Nothing in Round 200 supplies one, and 153 computed primes prove nothing about a limit.
- $H_p$ is itself extremely close to $\sqrt p-1$ at the larger primes (float: $\max\operatorname{Re}J_a/\sqrt p$ rounds to $1.000000000$ at $p=19457$; heuristically the difference is of order $p^{-3/2}$), so the comparisons with the optimized finite constant and with $\sqrt p-1$ differ only far behind the decimal point. Strictness against $\sqrt p-1$ was already in `parallel-witness-6.md` (effect 2); the content of Round 200 is the last, arithmetically thin, step to the optimized value.

## Separate audit of the endpoint gap formula (5)

This section stands on its own. Its verdict is distinct from the verdict on strictness: (5) is not needed for the theorem, and the theorem is not needed for (5) beyond the bound $\lvert M\rvert\le78$.

**Statement.** For primes $p>157^2$, $p\equiv1\pmod4$: $H_p-\theta_+(p)\ge\frac n{m+L}\big(1-\frac{158}{\sqrt p+1}\big)p^{-(d-1)/2}$, $d=\varphi(n)/2$.

1. *Normalization of (1).* $f=\sum_jw_jj$ with $w_j=\hat f(j)/n$; $f(1)=1$ gives $\sum w_j=1$; $T=\sum_Qf=nw_0$. $\sum_{D_-}f=0$ gives $\sum_jb_jw_j=0$, hence $(m+L)w_0+\sum_{j\ne0}(b_j+L)w_j=L$, i.e. $\frac{m+L}n(H-T)=\sum_{j\ne0}(b_j+L)w_j$, and the terms with $j\in M$ vanish. This is (1) with the right constant; equivalently $\langle Z,X\rangle=(m+L)(H-T)$. Float residual at 153 optimisers: $\le1.4\cdot10^{-13}$.
2. *Per-mode weight.* For each character $k$: $0=\sum_{x\in D_-}f(x)\overline{k(x)}=\sum_jb_{j-k}w_j$; the term $j=k$ is $mw_k$ and every other $b_{j-k}\ge-L$, so $0\ge mw_k-L(1-w_k)$ and $w_k\le L/(m+L)$. Valid for every feasible $w$, every $k$ including $k=0$ and self-inverse $k$, at every prime power. $L/(m+L)$ increases with $L$ and at $L=(1+\sqrt p)/2$ equals $2(1+\sqrt p)/((\sqrt p+1)^2)=2/(\sqrt p+1)$. Correct. On the LP optimisers $\max_kw_k\le0.879\,L/(m+L)$.
3. *Total mass.* $\lvert S\rvert=1+\lvert M\rvert\le79$, so $\sum_{j\in S}w_j\le158/(\sqrt p+1)$ and at least $1-158/(\sqrt p+1)$ lies outside $S$. The constant is $2\cdot79$. Correct.
4. *Strict positivity range.* $1-158/(\sqrt p+1)>0$ iff $\sqrt p>157$. It vanishes at $p=157^2$ (not prime) and is negative below ($-1.1\cdot10^{-3}$ at $p=24593$). The first primes $\equiv1\pmod4$ above the cutoff are $24677,24697,24709$, where the factor is $5.6\cdot10^{-4}$, $9.7\cdot10^{-4}$, $1.2\cdot10^{-3}$. The stated range $p>157^2$ is exact for this argument.
5. *Field of definition and degree.* $b_j=\sum_{x\in D_-}j(x)\in\mathbb Z[\zeta_n]$, real because $D_-$ is inversion-closed, so $b_j\in\mathbb Z[\zeta_n+\zeta_n^{-1}]$, the ring of integers of $K=\mathbb Q(\zeta_n)^+$, of degree $d=\varphi(n)/2$ for $n\ge3$ (here $n>12000$). $L=-b_{j^*}$ is in the same ring. $b_j+L$ may lie in a proper subfield (it lies in $\mathbb Q(\zeta_e)^+$ for $e=\operatorname{lcm}(\operatorname{ord}j,\operatorname{ord}j^*)$, and eigenvalues of low-order characters can even be rational); this does not matter, because $N_{K/\mathbb Q}$ of a nonzero integer of $K$ is a nonzero rational integer whatever the element's own degree. So $d$ is a valid, not always sharp, exponent parameter.
6. *Conjugates.* $\operatorname{Gal}(\mathbb Q(\zeta_n)/\mathbb Q)$ acts by $\sigma_u(b_j)=b_{uj}$, $u\in(\mathbb Z/n)^\times$; the $d$ embeddings of $K$ are $u$ modulo $\pm1$. $\sigma_u(b_j+L)=b_{uj}-b_{uj^*}$ with $uj,uj^*\ne0$. By (2) every nonconstant eigenvalue lies in $[-\frac{1+\sqrt p}2,\frac{\sqrt p-1}2]$, an interval of length exactly $\sqrt p$. So every conjugate has absolute value $\le\sqrt p$. Correct.
7. *Norm argument and exponent.* For $j\notin S$, $\alpha=b_j+L>0$ is a nonzero integer of $K$, so $1\le\lvert N_{K/\mathbb Q}\alpha\rvert=\alpha\prod_{u\ne1}\lvert\sigma_u\alpha\rvert\le\alpha\,p^{(d-1)/2}$, i.e. $\alpha\ge p^{-(d-1)/2}$. The exponent $(d-1)/2$ is right: $d-1$ other conjugates, each $\le p^{1/2}$.
8. *Assembly.* At an optimal $w$: $\frac{m+L}n(H-\theta_+)=\sum_{j\notin S}(b_j+L)w_j\ge p^{-(d-1)/2}(1-\frac{158}{\sqrt p+1})$. Multiplying by $n/(m+L)$ (which is $\ge2(\sqrt p-1)/(\sqrt p+1)$) gives (5) as displayed.

**Numerical tests of the ingredients** (`paley-200-audit-lp.py norm`, 512-bit balls, 20 primes $13\le p\le197$, all below the range of (5) because the range itself is out of reach): for every $j\notin S$ the product $\prod_u(b_{uj}-b_{uj^*})$ over $u\in(\mathbb Z/n)^\times/\pm1$ is enclosed in a ball containing exactly one integer, nonzero; it is zero exactly for $j\in M$; the number of factors equals $\varphi(n)/2$; every factor has absolute value $\le\sqrt p$; the spread of the nonconstant spectrum is $\le\sqrt p$ (10.4244 against 10.4403 at $p=109$); $\min_{j\notin S}(b_j+L)\ge p^{-(d-1)/2}$ in every case. Norms equal to $\pm1$ occur at 12 of the 20 primes, so the inequality $\lvert N\rvert\ge1$ cannot be improved in general, but the conjugate bound is far from attained.

**Size.** At $p=24677$: $d=2970$ and the right side of (5) is about $10^{-6523}$; at $24697$ and $24709$, $10^{-3875}$ and $10^{-4305}$. For comparison, the true smallest excess $b_j+L$ over $j\notin S$ is of order $p^{-3/2}$ (float; $9.9\cdot10^{-5}$ at $p=24677$), the bound (A1) at $K=2$ with the true spectrum is $10^{-8}$ to $10^{-3}$ in this range, (A1) optimized over $K$ is about $5\cdot10^{-3}$, and the observed gap is about $0.28\sqrt p\approx45$.

**Remarks, none of them an error in (5).**
- (5) is (A1) with $K=\lvert M\rvert$, the bound $\lvert M\rvert\le78$, and $e_K$ replaced by the norm bound. (A1) is valid at every prime power, needs no multiplicity bound, and is computable. With the exact $\lvert M\rvert=2$ of the sieve it holds for every prime $29\le p\le157^2$ with 6 in place of 158.
- The note's summary sentence "the gap estimate can decay exponentially in $p\log p$" describes the bound, not the gap. Read as a statement about the bound it is right: $p^{-(d-1)/2}=\exp(-\frac{d-1}2\log p)$ with $d$ up to about $p/4$.
- No form of (5), including (A1) with the true spectrum, bounds the additive gap below by a constant; see the previous section.

### Verdict on (5)

**(5) is correct as stated.** Normalization, the per-mode bound $2/(\sqrt p+1)$, the constant 158, the field $\mathbb Q(\zeta_n)^+$ and degree $\varphi(n)/2$, the conjugate bound $\sqrt p$, the norm argument, the exponent $(d-1)/2$ and the positivity range $p>157^2$ were each rederived and agree with the note. **It carries no usable quantitative information**: its right side is below $10^{-3800}$ at the first primes where it applies, and the best bound of the same type tends to zero. It should be recorded as a valid curiosity that makes the strictness explicit, not as a gap estimate, and it should not be cited in support of any statement about $(H_p-\theta_+)/\sqrt p$.

## Corrections and sharpenings

None reverses a claim of the note.

- **C1.** The multiplicity bound 78 is correct and far from sharp. Exact multiplicities are at most 4 for $p\le3000$, exact fibres at most 4 for $p\le157^2$, half-interval classes at most 8 lifts for every even $N\le2400$. Genuine multiplicities 3 and 4 occur at 596 of the 1356 primes in range, always on characters whose lifts have order $12,20,24,60$; the minimum has multiplicity exactly 2 throughout.
- **C2.** The residual list of nine primes is mostly an artifact of the single place above $p$. With an exact partition only $13,17$ (minimum fibre) or $13,17,37,73$ (all fibres) need a certificate beyond (4).
- **C3.** Prior art for the multiplicity step: Aoki's classification of Fermat CM types covers the type $(a,m/2-a,m/2)$ explicitly and for general $m$ outside a finite exceptional set. The note's scope paragraph should say so. Whether it yields "multiplicity 2 for characters of order above 180" is an unverified inference recorded above.
- **C4.** (A1): a field-general, computable form of the gap bound, with the same threshold as (4). It shows that (4) and (5) are one argument, and that the argument's ceiling is an additive gap of order $p^{-1/2}$.
- **C5.** At squares with $r\equiv3\pmod4$, $r\ge7$, the minimum eigenspace is strictly larger than the annihilator of the subfield.
- **C6.** Float clustering near $\lambda_{\min}$ needs a tolerance below $10^{-8}$ at $p\sim2\cdot10^4$; the gap to the next eigenvalue is of order $p^{-3/2}$.

## What is established, by kind

- **Ordinary proof, checked by hand:** (1) and the equality criterion in both directions; (2); the reduction at every place; (3); the bound 78; (4); hence $\theta_+(p)<H_p$ for every prime $p\equiv1\pmod4$ with $p>157^2$. Also (5) and (A1). Also $\theta_+(r^2)=H_{r^2}=r-1$ (with Round 198) and equality at $p=5$.
- **Exact modular computation:** the worker's sieve and rank certificates (replayed); my fibres at $\ell>10^{12}$ for all 1356 primes; my rank certificates at two places for $p\le400$; the reduction identities at 19 primes; the pattern brute force for even $N\le2400$; exact support of the subfield row at 13 squares.
- **Ball arithmetic (Arb), rigorous given the library:** exact multiplicities for $13\le p\le3000$; integrality of norms at 20 primes; enclosures of $\theta_+$ and $H$ and the certified strict inequality at 153 primes and at $125$; $\lvert H-\theta_+\rvert<10^{-6}$ at $p=5$ and eight squares.
- **Floating point, diagnostic only:** location of the minimum inside its exact fibre for $3000<p\le157^2$; the values of $G(p)$; gaps and spacings; the statistics of the primal optimiser; five primes above the cutoff.
- **Together:** $\theta_+(p)<H_p$ for every prime $p\equiv1\pmod4$, $p\ge13$, with equality at $p=5$. For $13\le p\le157^2$ this rests on exact computation by two disjoint code paths (the worker's and mine), and for $p\le2000$ on a third path that uses no multiplicity argument.
- **Not established by anything here:** any lower bound for $(H_p-\theta_+)/\sqrt p$; (U); M1; the target.

## Replay

From the repository root, with the project environment (Python 3.12.11, NumPy 2.3.5, SciPy 1.16.3, python-flint 0.9.0):

```sh
.venv/bin/python -B research/paley-200-hoffman-check.py        # worker's checker, 1.7 s
.venv/bin/python -B research/paley-200-audit-check.py          # jacobi pattern sieve rank powers beyond, 50 s wall, 10 processes
.venv/bin/python -B research/paley-200-audit-lp.py             # primes powers norm exactmult, 2 min wall, 10 processes
```

Sections can be run singly (`... paley-200-audit-check.py sieve`, `... paley-200-audit-lp.py norm`, `... paley-200-audit-lp.py primes 2000`). Both scripts assert their reported facts and exit 0. Neither writes a file.

| File | SHA-256 |
|---|---|
| `research/paley-200-audit-check.py` | `e07537389be216bb0b32a0a275e34dd5c55c890d452de2324d83a73e19aa83a2` |
| `research/paley-200-audit-lp.py` | `95c14ef122c8b58cb448df19ab5f988c6732050cc4732be349691b6c169134be` |

Dependencies. The worker's proof above the cutoff depends on nothing outside the note. Its finite part depends on its checker and on `research/paley-194-nsuniv-field.py` (sign rows). My scripts depend on NumPy (FFT, integer gathers), SciPy/HiGHS (LP candidates only), python-flint/Arb (enclosures) and on no project module; `paley-200-audit-lp.py` imports `paley-200-audit-check.py` by path. The saved CSVs in `data/` are used for one float comparison. The equality at squares uses $H_{r^2}\le r-1$ from Round 198.

Bounds used in the scripts: Miller–Rabin with the first 13 prime bases (deterministic below $3.3\cdot10^{24}$); modular sums below $6200\cdot2\cdot10^{12}<2^{63}$; Arb precision 160 bits for the LP enclosures, 512 for norms, $\frac{d+1}2\log_2p+192$ for exact multiplicities; feasibility slack $\delta\le2.2\cdot10^{-8}$; enclosure width of $\theta_+$ at most $1.2\cdot10^{-6}$ (at $p=9281$); float clustering tolerance $10^{-9}$.

## Not checked

- The published version of Aoki's paper, Lovász 1979, Godsil–Meagher, Coleman, Yamamoto. Kunisky's Theorems 1.18–1.19 were not re-read verbatim in this round. All literature was read through delegated fetches, part of it as scans.
- The inference from Aoki's Theorem 0.3 to a sharp multiplicity bound.
- A proof of the genuine coincidences (for example that the four order-12 characters always share an eigenvalue when $p\equiv1\pmod{24}$). They are exact facts for $p\le3000$ and exact-fibre observations up to $157^2$.
- Exact multiplicities in characteristic zero for $3000<p\le157^2$; there the fibres at one large place are rigorous upper bounds only, which is all the theorem needs.
- The half-interval brute force beyond $N=2400$; the bound 78 for all $N$ rests on the proof.
- Correctness of Arb, HiGHS and NumPy. No formal verification. This audit is agent work on agent work.
- Whether any of this bears on the lower side or on a prime-sensitive mechanism for (U).

## Verdict

**Main claim (strictness): supported. The note is correct as mathematics.** For every prime $p\equiv1\pmod4$ with $p\ge13$, $\theta_+(p)<H_p=nL/(n/2+L)$, the optimized finite Hoffman value of the complementary adjacency, and $p=5$ is the only equality among primes. I tried to falsify it at four points (the equality criterion in the reverse direction, the half-interval pattern under the built-in coincidence $J_{a+n}=J_{-a}$ and at order-two modes, the count leading to 78, and the finite complement by three independent paths) and found no error. Above $157^2$ the proof is elementary and complete. Up to $157^2$ it rests on exact computation which I reproduced with different code, a different place and no binomial formula, and for $p\le2000$ with certified LP enclosures that use no multiplicity argument. The square equality in both classes of $r$ and the strict inequality at $125$ were reproduced with an independent field construction. This is an agent audit of an agent proof, not human acceptance and not certification.

**Separate verdict on formula (5): correct as stated, and quantitatively empty.** Every constant, the field and degree, the conjugate bound, the norm step, the exponent and the range $p>157^2$ check. Its right side is below $10^{-3800}$ where it first applies; the sharpest bound of the same type, (A1), tends to zero like $p^{-1/2}$.

**Limitations that the coordinator record should carry.** (1) The result is pointwise strictness only. No uniform fractional bound follows, none is claimed, and the method cannot produce one; the observed $(H_p-\theta_+)/\sqrt p$, between $0.22$ and $0.29$ at the 133 primes computed with $200\le p\le10009$, is finite evidence. (2) The multiplicity bound 78 is not sharp and is probably contained in Aoki's classification; the result should be described as a new strictness statement obtained with classical arithmetic, with no priority claim for the lemma. (3) Genuine eigenvalue multiplicities 3 and 4 exist at primes; "generic simple spectrum" would have been false, and the note did not assume it. (4) `cand:theta-plus-upper-primes`, M1 and the target are unchanged. The proof plan is unchanged: Round 200 closes the Round 199 closeout item 2 and moves neither prime obligation.
