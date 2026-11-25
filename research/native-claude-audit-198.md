# Round 198 audit of `neighbourhood-projectors` (`research/gpt-neighbourhood-projectors-198.md`)

Native Claude auditor (Claude Fable 5.2), independent agent audit for the Codex coordinator. This is an agent assessment, not human acceptance and not mathematical certification. Audited bytes: the worker note and `research/paley-198-projectors-check.py` as they stood in the working tree on 2026-11-25 (hashes in the replay section).

## Blind overlap judgment

Written and saved before opening anything under `coordination/drafts/`, `coordination/shared-obligations/` or any `coordination/*-inflight.json`. Read so far: `AGENTS.md`, `docs/WORKFLOW.md`, the exported mission, the worker note and its checker, §1, §3.5–3.6, §4.2–4.3 and §5 of `research/native-claude-weighted-hp-feasibility-195.md`, the opening of `research/additive-neighbor-compression.md`, §6 of roadmap v2 with corrections 5–6, and the Round 197 checkpoint table. No computation of mine has been run yet; the statements below are predictions to be compared with the rederivation.

**1. Sequential use of old evidence.** The first family of the mission was decidable from the Round 195 note without a new call, in three steps that I expect the rederivation to confirm.

- On $Q$ one has $J=I+A+B$ and $S_Q=A-B$, so $\operatorname{span}\{I,S_Q,J\}=\operatorname{span}\{I,B,J\}$. The compressed projectors $(E_0)_Q,(E_\pm)_Q$, raw or centered, are three elements of that three-dimensional space. The best positive semidefinite certificate in it is the Hoffman ratio bound for $B$, whose dual point is $\varphi=\delta_1+t1_{D_-}$. That is the "const. dual" column of Round 195 §4.2 and the second row of the §4.3 table, recorded there as returning $r-1$ at squares and about $\sqrt{2n}$ at non-squares ($1.386\sqrt n$ at $p=2477$). So "do the two projectors beat the local adjacency ratio bound" has the answer no by containment, and "does that bound reach $\sqrt n$" was already answered numerically in Round 195.
- The raw ceiling $\sqrt q$ is the dual face of Round 195 Proposition 6: a principal compression of an ambient certificate, paired with $X$, is the ambient certificate paired with $X$ padded by zeros, and the padded matrix is a feasible point of the ambient problem, whose value is $\sqrt q$.
- The centered ceiling $\sqrt q-1$ is, I expect, the ambient bound applied to $Q\cup\{0\}$: Round 195 §3.5 already records that the edge-supported optimum on $Q\cup\{0\}$ is $1+\theta_+$, and the ambient bound caps it at $\sqrt q$.

What Round 198 can add beyond Round 195 on this family is therefore limited to (i) the closed forms, (ii) optimality inside the span as a proved statement, (iii) a proof that the Round 195 numerical limit $\sqrt2$ is a theorem at primes, if the Kunisky citation holds, and (iv) the square endpoint as an exact statement. None of these changes the status of `cand:theta-plus-upper-primes`. The mission's own "Why" names the Round 195 example, so the old evidence was used as motivation; it was not used as a stopping rule. My blind judgment is that the first two thirds of the note re-derive a recorded refutation in sharper form, and that the only part with a result not predictable from the archive is the second-anchor inequality.

**2. Benchmark overlap.** The checker's orders are $9,13,17,25,29,41,49,125$. Of these $29,41,49,125$ are rows of the Round 195 §4.2 table, and the note's floating $H_q$ at $41,49,125$ should reproduce the Round 195 "const. dual$/\sqrt n$" entries $1.207,1.225,1.288$ (I will check). The spectral column is thus a recomputation of a saved column at three of four displayed orders; only $25$ is new, and it is a square where the value is forced. The codegree histograms are, as far as I can tell from the archive headings I searched, new. All orders are tiny ($n\le62$); they are sign and normalization controls and carry no asymptotic weight. The asymptotic claim rests entirely on the literature step, not on the benchmark. No prime sequence is recomputed, which matches the mission's scope.

**3. The alternate construction.** I do not expect it to be independent of the obstruction it is meant to avoid, for a structural reason visible before any computation: the worker proves (3) "using only the ambient bound", by padding with two anchors. The centered test is the ambient bound plus one anchor (item 1), so (4) is the same certificate used with one more cone vertex, restricted to a smaller vertex set. Every such inequality is a consequence of the single ambient fact $\langle J,Y\rangle\le t\operatorname{tr}Y$, and the ambient problem has value exactly $t$. I therefore expect: (4) is a valid necessary condition; it is linearly new with respect to the three scalar tests (it is a moment against the non-constant weight $c$); and it cannot lower the scalar ceiling by more than lower-order terms, because the ceiling witness is a constant row and $c$ enters only through its mean. Whether "exactly unchanged" holds at every order, including the small fields, is the part that needs checking and that I have not predicted. The archive note `additive-neighbor-compression.md` works on the same sign set $C_+=D_+$ with a different (quadratic, spectral) inequality; I see no earlier appearance of the linear codegree moment, so this is a new statistic and not a repeat, but its outcome class (ambient-derived, hence blind to confinement at the constant level) is the one Round 195 §5 already warned about under "Translation invariance".

**4. Would this have changed the dispatch?** In my judgment the call could have been issued with the first family replaced by a one-paragraph citation of Round 195 §4.2–4.3 plus the containment remark, leaving only the alternative. Whether the pre-dispatch comparison recorded this I do not know at this point; it is compared below after the blind section.

## Comparison with the pre-dispatch assessment

Opened after the section above was saved: `coordination/drafts/round-198-dependency-assessment.json`, `coordination/shared-obligations/round-198-before.json`, `coordination/round-198-inflight.json`.

- The recorded comparison reads: "One new mathematical lane … R195 weighted HP supplies a known additive control, not a simultaneous estimate. The alternate anchor is a sequential pivot within this call." There was one lane, so no simultaneous overlap was possible, and I agree with that part.
- What the comparison does not record is the sequential overlap of item 1 of my blind judgment: Round 195 §4.2 (column "const. dual") and §4.3 (second table row) already contain the value and the verdict of the bound the mission asks the projectors to be "compared with", and the two projectors lie in the same three-dimensional span. The rederivation below confirms both predictions exactly (the $H_q/\sqrt n$ values agree with the Round 195 column to all printed digits at every common order). I classify this as a missed sequential overlap that would have narrowed the mission, not as a duplicate computation: the worker did not rerun the Round 195 scan.
- A second overlap, with the literature and not with the archive: the limit $\sqrt2$ of the local adjacency certificate at primes is Kunisky's Theorem 1.19 at degree 1 together with his Remark 5.2 (see below). The archive cites that paper for other statements (`research/native-claude-purity-and-prime-power-literature-194.md`, row "Kunisky"), not for this one.
- `candidate_ids_by_call` is empty in the before-snapshot while the mission's proof obligation names `cand:theta-plus-upper-primes`. I do not know whether the field is meant to list the obligation or only shared estimates used as inputs; I record the fact and do not judge it.
- Timing as recorded in the inflight manifest, not verified by me: worker lane started at epoch 1795609690, audit requested at 1795609981 (291 s later).

## What was checked and how

| Item | Method | Result |
|---|---|---|
| Field identities, raw traces (1) | by hand; exact integers on an independently built field (`research/paley-198-audit-check.py`), $q\le125$ for the full-field identities | correct |
| Centered traces, $h_\sigma$ | by hand; floating matrix pairings at 20 orders ($n\le400$), with positivity of each compressed and centered matrix and the sign of each endpoint read off without the closed form | correct |
| Hoffman optimization (2) | by hand; floating at 23 orders | correct |
| Kunisky Theorem 1.18 | primary source, arXiv:2303.16475v1 PDF (the only version listed), text layer of printed pp. 1, 3, 5–6, 8–9, 22–23 | cited correctly; stronger than used |
| Inequality (3), moment form (4) | by hand; (4) tested on the full plus-feasible polytope by a floating LP at 22 orders | correct |
| Common witness, small fields, $q=5$ | by hand; exact integer sweep over all 231 prime powers $q\equiv1\pmod4$, $5<q<3000$ | correct; equality only at $q=9$ |
| Worker's checker | replayed | reproduces the note's table |

No statement of the note is wrong. Four statements need a sharper wording (C1–C4 below), and the conclusion drawn from the alternative is weaker than the note's layout suggests (C3).

## Raw and centered ceilings

Notation of the note. For $q\equiv1\pmod4$, $\chi(-1)=1$, so $S$ is symmetric; $\sum_c\chi(a-c)\chi(c-b)=-1$ for $a\ne b$ gives $S^2=qI-J$, $S\mathbf1=0$, and $E_\sigma$ are the spectral projectors of $S$ at $\sigma t$. For $a,b\in Q$, $\chi(a-b)=\chi(1-b/a)$, hence $X_{ab}=f(b/a)$ with $f$ supported on $\{1\}\cup D_+$ satisfies
$$\langle I,X\rangle=n,\qquad\langle J,X\rangle=nT,\qquad\langle S_Q,X\rangle=n\!\!\sum_{x\in D_+}\!f(x)=n(T-1).$$
So $\langle(E_\sigma)_Q,X\rangle/n=\frac12(1-T/q+\sigma(T-1)/t)$. For $\sigma=+1$ this equals $\frac{t-1}{2t}(1+T/t)$ and for $\sigma=-1$ it equals $\frac{t+1}{2t}(1-T/t)$. The three tests are $T\ge0$, $T\ge-t$, $T\le t$. Formula (1) and the raw range $[0,t]$ are correct. The row $\delta_1+(T-1)1_{D_+}/d$ is even and supported, so the range is attained in the relaxation for $d>0$; at $q=5$, $D_+=\emptyset$ and $T=1$. Correct.

Centering. $\sum_{x\in Q}\chi(1-x)=2d-(n-1)=-1$, so $(E_\sigma)_Q\mathbf1=\frac12(1-n/q-\sigma/t)\mathbf1=\frac{(t-\sigma)^2}{4q}\mathbf1$. With $2h_\sigma/n=\frac{t-\sigma}{q(t+\sigma)}$ the coefficient of $T$ in twice the centered normalized trace is $\sigma/t-1/q-\frac{t-\sigma}{q(t+\sigma)}=\frac{\sigma t-1}{t(t+\sigma)}$, which gives the two displayed expressions. The tests are $T\ge-(t+1)$ and $T\le t-1$; with $P$, the range is $[0,t-1]$. Correct.

**C2 (sharpening, not an error).** The note says of the centered test that it "does use the neighbourhood". Exactly how: the centered minus matrix is the Schur complement onto $Q$ of the ambient projector compressed to $Q\cup\{0\}$. Indeed, pad the Gram vectors of $X$ with the vector $c\sum_av_a$ at the vertex $0$; the padded matrix is edge-supported because $0$ is adjacent to all of $Q$, and $\langle E_-,\cdot\rangle\ge0$ applied to it is $\langle(E_-)_Q-\gamma(c)J,X\rangle\ge0$ with $\gamma(c)=c(\frac1q+\frac1t)-\frac{c^2}2(1-\frac1q)$, maximal at $c=1/(t-1)$ with value $\frac{(t+1)^2}{2q(q-1)}=h_-/n$. Equivalently: ambient bound $t$ on $Q\cup\{0\}$, where the edge-supported optimum is $1+T$ (Round 195 §3.5). So the centered ceiling is the ambient bound with one cone vertex, and it does not need translation invariance of $X$. This is the same mechanism as the note's (3) with one anchor instead of two; in general $k$ mutually adjacent anchors give $\langle J,Z\rangle\le(t-k)\operatorname{tr}Z$ on their common neighbourhood. The "one alternative" is therefore the second step of the family that was just retired, not a different use of confinement. The note says (3) is proved "using only the ambient bound"; it does not draw this consequence.

## Hoffman optimization and its normalization

On $Q$: $J=I+A+B$, $S_Q=A-B$, so $\operatorname{span}\{I,S_Q,J\}=\operatorname{span}\{I,B,J\}$ and the projector tests are members of the pencil (blind item 1, confirmed). Degrees: $|D_+|=d$, $|D_-|=m=n/2$. On $\mathbf1^\perp$, $B=-I-A$ and $S_Q=2A+I$; $\|S_Q\|\le\|S\|=t$ by interlacing, so $a\le(t-1)/2$ and $L=1+a\le(1+t)/2$. $L>0$ because $\operatorname{tr}A|_{\mathbf1^\perp}=-d$ gives $a\ge-d/(n-1)>-1$; the same computation gives $L\ge n/(2(n-1))$ and hence $H_q\ge1$.

A certificate $a_0I+bB-cJ\succeq0$ paired with $X$ gives $a_0-cT\ge0$; only $c>0$ bounds $T$ from above, and scaling sets $c=1$. On $\mathbf1$: $a_0\ge n-bm$. On $\mathbf1^\perp$ with $b\ge0$: $a_0\ge bL$. With $b<0$ the first condition alone gives $a_0>n$. The minimum of $\max(n-bm,bL)$ is at $b=n/(m+L)$ with value $nL/(m+L)$. This is the Hoffman ratio bound $\alpha\le n(-\lambda_{\min})/(k-\lambda_{\min})$ for the $m$-regular graph $B$ on $n$ vertices, and the dual row $\delta_1+1_{D_-}/L$ has $X=I+B/L\succeq0$ and mass $1+m/L=n/H_q$: the constant dual of Round 195 with the optimal weight. At $L=(1+t)/2$, using $n=(t-1)(t+1)/2$: $H=\frac{n(1+t)}{n+1+t}=t-1$. All of (2) and the optimality statement are correct. At $q=5$: $n=2$, $B$ is the transposition, $L=1$, $H_5=1=\theta_+$.

Floating values (audit checker): $H_q/\sqrt n$ at $29,41,97,113,125,137,401,613,1009,2477$ and at $49,169,289,729$ agree with the Round 195 "const. dual$/\sqrt n$" column in every printed digit. At the three largest primes computed ($613,1009,2477$) $H_p$ is within $10^{-4}$ of $t-1$ ($H=48.769384$ against $t-1=48.769469$ at $p=2477$; the gap is $0.011$ at $p=401$): at these sizes the pencil returns the centered ceiling itself, not merely its order of magnitude.

Squares. $\mathbb F_r^\times\subset Q$ and $1-x\in\mathbb F_r^\times$ for $x\in\mathbb F_r^\times\setminus\{1\}$, so $1_{\mathbb F_r^\times}$ is plus-feasible with $T=r-1$, and $T\le H\le t-1=r-1$. Hence $\theta_+(r^2)=H_{r^2}=r-1$ and $L=(r+1)/2$ exactly, with no spectral computation. Correct (checked at $9,25,49,81,121,169,289,625,729$).

## Kunisky Theorem 1.18 at the primary source

Source read: D. Kunisky, arXiv:2303.16475v1 (29 March 2023; the abstract page lists no later version), PDF, SHA-256 of the fetched bytes `a341893f036505be8eed0bb52f6e7f3b50455de32caa31af26a5af2792790994` (not saved in the repository). Page numbers are the printed ones. The text layer drops fraction bars and some subscripts; the statements below are the ones I could read unambiguously.

- p. 1: "Let $p\equiv1\pmod 4$ be prime." Definition 1.3 (p. 3): $G_{p,X}$ is the subgraph "induced on the vertices not adjacent to any vertex of $X$ (not including vertices in $X$ itself)"; "a localization of $G$ of degree $|X|$". So $G_{p,\{0\}}$ is the Paley graph on the non-residues (p. 8: "the graph $G_{p,\{0\}}$ induced on the subset of vertices $\mathbb F_p^\times\setminus S_p$"). For $a,b\in Q$ and a non-square $g$, $\chi(ga-gb)=-\chi(a-b)$, so $x\mapsto gx$ carries $B$ onto $A_{G_{p,\{0\}}}$. The note's identification is correct.
- Conjecture 1.8: the e.s.d. of $\frac{2^{a+1}}{\sqrt p}A_{G_{p,I}}$ converges weakly to $\mathsf{KM}(2^a)$. Conjecture 1.9, eq. (8): $\frac{2^{a+1}}{\sqrt p}\lambda_{\min}(A_{G_{p,I}})\to-2\sqrt{2^a-1}$. At $a=1$ the matrix is $4B/t$, the law is $\mathsf{KM}(2)$, which p. 22 identifies as the arcsine law on $[-2,2]$ (eq. (84)), and the edge is $-2$.
- Theorem 1.18, in full: "Conjectures 1.14, 1.8, and 1.9 all hold at degree $a=1$."

**C1 (the citation is right and understated).** The note derives $\liminf L/t\ge\frac12$ from the weak convergence and closes with $L\le(1+t)/2$. That argument is sound, and it is word for word the paper's own proof of Conjecture 1.9 at degree 1 (p. 22, around eq. (81)). So $L/t\to\frac12$ along primes is a statement of Theorem 1.18 itself, and "an inference from the published mathematical result" can be replaced by a direct citation. I did not audit Kunisky's proof of the weak convergence. The "$\le$" direction in the paper is printed in the text layer as a bound by $\|A_{G_p}\|$, which I could not read reliably; the direction is in any case the interlacing bound verified above, so nothing rests on that line.

Further, Theorem 1.19 at $a=1$ with the comparison paragraph after it ("For $a=1$ the bound of Theorem 1.19 scales as $\sqrt p$, the 'trivial' bound (see Remark 5.2 for an explanation)") and Proposition 6.1 (a Hoffman-type bound applied to the localization) is the published form of "$1+H_p=(1+o(1))\sqrt p$": the note's paragraph "Prime asymptotic of the certificate" restates a published observation, for $\theta_+$ in place of the clique number. Scope: the paper treats primes only. The limit $H_q/\sqrt n\to\sqrt2$ is therefore established along primes (cited) and along squares (exact), and for no other prime powers; the note's heading says "Prime", which is accurate, and the $5^3$ row is a control only.

## The second-anchor inequality

*Ambient inequality.* For $Y\succeq0$ on $\mathbb F_q$ supported on the diagonal and Paley edges, $\langle S,Y\rangle=\langle J,Y\rangle-\operatorname{tr}Y$ and $\langle E_-,Y\rangle\ge0$ give $(1+\frac1t)\operatorname{tr}Y\ge(\frac1q+\frac1t)\langle J,Y\rangle$, i.e. $\langle J,Y\rangle\le t\operatorname{tr}Y$. No symmetry of $Y$ is used.

*(3).* $C_u=uD_+$, $|C_u|=d$ (exact check at three anchors per order). With $Z=X_{C_u}$, $D=\operatorname{tr}Z$, $w=\sum v_i$, $R=\|w\|^2/D$ and both anchors carrying $cw$: entry sum $\|w\|^2(1+2c)^2$, trace $D(1+2c^2R)$; the ratio $R(1+2c)^2/(1+2c^2R)$ is maximal at $c=1/R$ with value $R+2$. The support is admissible because $0\sim u$ and both are adjacent to all of $C_u$. Hence $R\le t-2$. Correct, and valid for every plus-feasible $X$, invariant or not.

*(4).* $\sum_{a,b\in C_u}f(b/a)=\sum_xf(x)\,|D_+\cap x^{-1}D_+|$ and $|D_+\cap x^{-1}D_+|=|xD_+\cap D_+|=c(x)$. Correct. $c(x)$ is the number of common neighbours of $1$ and $x$ in $H$. Independence from the scalar tests holds exactly when $c$ is not constant on $D_+$; $c$ is constant at $q=9,13,17,29$ and not at $25,37,41,49,\dots$ At $p=41$: $c(2)=2$, $c(5)=4$, distinct inverse classes (confirmed).

*Floating test on the true feasible set.* For each order the audit checker maximizes the left side of (4) over the polytope $\{f$ even, supported, $f(1)=1$, $\widehat f\ge0\}$. The maximum never exceeds $d(t-2)$, as it must.

| $q$ | $\theta_+$ [float] | max of LHS (4) over feasible $f$ | $d(t-2)$ | ratio |
|---|---:|---:|---:|---:|
| 41 | 4.4721 | 21.65 | 39.63 | 0.546 |
| 97 | 6.9483 | 88.09 | 180.52 | 0.488 |
| $5^3$ | 7.5700 | 124.56 | 275.41 | 0.452 |
| 401 | 13.9267 | 730.09 | 1784.47 | 0.409 |
| 1009 | 22.2465 | 2913.44 | 7470.95 | 0.390 |
| 2477 | 35.4402 | 11279.86 | 29521.53 | 0.382 |
| $7^2$ | 6 | 37 | 55 | 0.673 |
| $17^2$ | 16 | 617 | 1065 | 0.579 |
| $3^6$ | 26 | 2497 | 4525 | 0.552 |

The $\theta_+$ column agrees with Round 195 §4.2. At the squares the maximum is attained by the subfield row (11 and 37 at $25$ and $49$, as in the note).

*Common witness.* For the constant-edge row the left side of (4) is $d+(T-1)\bar c$ with $\bar c=d^{-1}\mathbf1_C^{\mathsf T}A\mathbf1_C$, and the worst case $T=t-1$ is $(t-2)\bar c\le d(t-3)$. The decomposition $\mathbf1_C=(d/n)\mathbf1+g$, $\|g\|^2=d(1-d/n)$, $A\mathbf1=d\mathbf1$ gives (5). For $t\ge6$: $d/n<\frac12$; $(t-1)/2\le d/2$ holds for $t\ge2+\sqrt5$; so $\bar c\le d(1+d/n)/2<3d/4$, and $3(t-2)/4\le t-3$ holds for $t\ge6$. The prime powers $q\equiv1\pmod4$ with $5<q<36$ are exactly $9,13,17,25,29$, with $\bar c=0,0,0,\frac65,2$ (recomputed). Exact integer form $q(d^2-\Sigma)^2\ge(3d^2-2\Sigma)^2$ with $\Sigma=d\bar c$, both bases positive: verified for all 231 prime powers $q\equiv1\pmod4$ in $5<q<3000$, including $3^4,5^4,7^4,3^6,13^3$. Equality occurs at $q=9$ only, where (4) reads $1\le1$ and the witness $\delta_1+\delta_{-1}=1_{\mathbb F_3^\times}$ is the subfield clique. At $q=5$ there is no link and no inequality. The statement "every constant-edge row with $1\le T\le t-1$ passes (4) for every $q>5$" is correct, and so is the consequence for the two relaxations, since every pencil test depends on the row only through $T$.

**C3 (what the witness does and does not show).** Three facts, none in the note, change how the outcome should be read.

1. *The witness is far outside the theta-feasible set.* Its least Fourier coefficient is $1+\frac{T-1}d\lambda_{\min}(A)$. Floating values at $T=t-1$: $-0.61$ ($13$), $-0.69$ ($41$), $-0.84$ ($5^3$), $-0.91$ ($401$), $-0.96$ ($2477$), $-0.74$ ($7^2$), $-0.90$ ($3^6$); among the 22 orders computed it is positive semidefinite only at $q=9$. At primes, since $\lambda_{\min}(A)=-1-\lambda_{\max}(B|_{\mathbf1^\perp})$ and the spectrum of $4B/t$ fills $[-2,2]$ at primes, the value tends to $-1$. The relaxation in which (4) "leaves the ceiling exactly unchanged" keeps the diagonal, the support and four linear functionals of $f$, and drops positivity.
2. *On that witness (4) could not have mattered at leading order.* Weil's bound gives $c(x)=q/8+O(\sqrt q)=d/2+O(t)$ uniformly, so on the constant row (4) is $T\le1+d(t-3)/\bar c=(2+o(1))t$: $10.2$ at $41$, $18.5$ at $5^3$, $95.0$ at $2477$, against $t=6.4,11.2,49.8$. It is weaker than the raw ceiling by a factor two, before any centering. The estimate (5) proves the needed inequality, but the reason is this factor.
3. *On the true feasible set (4) is never close to active.* The ratio column above decreases with $q$ in both classes; with $c\approx d/2$ the expected limits are $\frac12$ at squares and, if $\theta_+\sim\sqrt n$, $1/(2\sqrt2)$ at primes (a heuristic reading of nine floating values, not a claim). Full feasibility implies (4), so it cannot lower $\theta_+$; the only question was whether it helps a relaxation, and the answer is determined by fact 2.

Exact correction to the note's last section and verdict: replace "leaves each of the latter two ceilings exactly unchanged" by "leaves the upper endpoint of each of the two scalar relaxations unchanged; on constant rows (4) has strength $T\le(2+o(1))\sqrt q$, the endpoint witness has a negative Fourier coefficient at every $q>9$, and the test does not bear on whether two-anchor information constrains positive semidefinite $X$." The note's own caveats ("The witness at such an endpoint only has to satisfy the specified relaxations"; "makes no assertion about all … uses of a second anchor") are compatible with this, and should be the headline rather than the footnote.

**C4 (the $p=41$ illustration).** At $p=41$, $\sum_{D_+}c=30$, so $|f|\le1$ alone gives a left side of at most $39<d(t-2)=39.63$: (4) is implied there by the $2\times2$ minors. The violating rows of the note exist (a shift of more than $7.98$ between the two classes at $T=t-1$) but have entries of modulus larger than one. The claim made, independence from the scalar tests, is correct; the example does not show (4) cutting anything a bounded row could reach. For large $q$, $\sum c\approx d^2/2\gg dt$ and (4) is not implied by the box.

## Replay of the worker's checker

`.venv/bin/python -B research/paley-198-projectors-check.py` (0.1 s) prints the eight rows $9,13,17,25,29,41,49,125$; histograms, means $0,0,0,\frac65,2,\frac{10}3,\frac{50}{11},14$, subfield sums $1,11,37$ and the floating $H_q$ agree with the note's table and with my independent build. Limits of that checker, none affecting a conclusion: it pairs the projectors only with constant-edge rows and compares with the same closed forms; it does not test positivity of any matrix, the optimality in (2), inequality (4) on a positive semidefinite row, or $q=5$. The audit checker covers these. Its assertion `left > 0 and right >= 0` is what makes the squared comparison equivalent to the unsquared one; correct.

Audit checker: `.venv/bin/python -B research/paley-198-audit-check.py` (3 s). Field built from a primitive polynomial found by search, independent of `research/paley-194-nsuniv-field.py`. Exact: field identities for $q\le125$, trace identities on random integer rows, codegrees, the endpoint inequality and the sweep. Floating: spectra, matrix pairings, LP values.

Hashes (SHA-256) of the audited bytes: note `91b64b7a45a5fae508f646de26d395d6ece0663eea0074f068e3e2315dddc0b8`, checker `51fc1a686d3c959c5e28c7a5719df00250549435fc2cea4852643011f60d5f45`, field module `8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7`. Audit checker as run: `5b0193090794b66850715fcec5bc8a4de39ac736fa92ae1cb9fd149f3df23bc4`.

## Not checked

- Kunisky's proofs (statements only), and the printed form of eq. (81) and of the line after it.
- $H_q/\sqrt n\to\sqrt2$ along non-square prime powers other than primes: no source, no claim.
- The LP values are HiGHS floating output without certificates. They are used as a sign check of (4) and for the ratio column, not for a conclusion.
- The archived module `research/paley-194-nsuniv-field.py` beyond the agreement of its output with mine at eight orders.
- Whether any earlier archive note outside the files named in the blind section contains the linear codegree moment.

## Verdict

**The note is correct as mathematics and its refutation stands, with the reading narrowed as in C3.** Verified independently: formula (1) and the raw range $[0,\sqrt q]$; the centered range $[0,\sqrt q-1]$; the Hoffman value $H_q=nL/(m+L)\le\sqrt q-1$ and its optimality in $\operatorname{span}\{I,B,J\}$; $\theta_+(r^2)=H_{r^2}=r-1$; the citation of Kunisky's Theorem 1.18 and the limit $H_p/\sqrt n\to\sqrt2$ along primes; inequalities (3), (4), (5); the common witness for every prime power $q\equiv1\pmod4$, $q>5$, with equality only at $q=9$, and the $q=5$ exception. This is agent-audited agent work. `cand:theta-plus-upper-primes` is open and unchanged; nothing here is a step towards it.

Corrections, none reversing a claim: (C1) $L/t\to\frac12$ and the $\sqrt p$ scale of the degree-one spectral bound are published statements (Kunisky, Theorem 1.18 for Conjecture 1.9 at $a=1$; Theorem 1.19 at $a=1$ with Remark 5.2), primes only. (C2) The centered test is the Schur complement of the ambient projector on $Q\cup\{0\}$, so the "alternative" (3) is the same mechanism with two anchors; the mission's request for a different use of confinement was not met by it. (C3) "Exactly unchanged" is a statement about a relaxation without positivity, in which (4) has strength $(2+o(1))\sqrt q$ and the witness has least Fourier coefficient near $-1$. (C4) At $p=41$ inequality (4) follows from $|f|\le1$.

On process: the first family was decidable from Round 195 §4.2–4.3 by the containment $\operatorname{span}\{I,S_Q,J\}=\operatorname{span}\{I,B,J\}$; the pre-dispatch comparison did not record that.

**A different direction.** I do not have one that both avoids the obstruction and passes the admission rule (roadmap v2 §6 with corrections 5–6, as applied in the Round 196 and 197 acceptances), and I propose none. The candidates I considered fail as follows.

- *More anchors, or anchors with other adjacency patterns.* Same mechanism (C2). Each added anchor lowers the constant by one on a set of half the size, and the resulting test has non-constant entries on the edges, so it is a valid inequality and not a theta dual.
- *A restricted dual family*, for instance $\varphi$ on $D_-$ a function of a two-point statistic such as $|D_-\cap xD_-|$, or polynomials in $B$ of degree two. Falsifiable and cheap at the Round 195 orders, and it would fail at squares in the required way, but "the optimum lies in the family" is stronger than (U): rule 2 marks it too strong, as it did the $\ell^2$ criterion. It could be run as a measurement; it is not a route.
- *Everything of the form $M^{\mathsf T}E_-M$.* Not a restriction: $E_-$ has rank $n$, so every positive semidefinite matrix on $Q$ is of this form. The obstruction found in Round 198 is specific to coordinate compressions with cone vertices and says nothing beyond them.

What remains missing, stated so that a future proposal can be tested against it:

1. By $\theta_+\theta_-=n$, (U) at primes is equivalent to the existence of a positive-definite $\varphi$ on $Q$, supported on $\{1\}\cup D_-$, $\varphi(1)=1$, with $\sum\varphi\ge(1-o(1))\sqrt n$; equivalently, an edge-supported positive semidefinite matrix of that mass ratio on the Paley graph induced on the non-residues. Every explicit $\varphi$ in the archive and in Round 198 is constant on $D_-$ and has mass $n/H_p=(1+o(1))\sqrt{n/2}$. The missing object is a non-constant $\varphi$ gaining the factor $\sqrt2$.
2. At squares the constant $\varphi$ is optimal ($\theta_+=r-1$ exactly). So the gain must come from a quantity that separates primes from squares. Neither input of the tested family does at leading order: $L/t\to\frac12$ and $\bar c/d\to\frac12$ in both classes. A proposal whose inputs are the spectrum of $B$ and bounded-order point counts with Weil-type main terms will return $\sqrt q-1$ again.
3. There is no small algebra to search in. At primes the stabilizer of $0$ in the automorphism group of the Paley graph is $Q$ itself, the invariant matrices are the full group algebra of $Q$, and the only subspace of it used so far whose members are constant on edges is $\operatorname{span}\{I,B,J\}$.
4. A statement implied by (U), strictly weaker, and not known: $\limsup_p\theta_+(p)/\sqrt p<1$ (milestone M1). Round 198 shows that M1 is false for every certificate in $\operatorname{span}\{I,B,J\}$ plus anchored ambient tests, at primes as at squares. No first step towards M1 is admitted.

The hold of Rounds 196–197 is, in my assessment, unchanged.
