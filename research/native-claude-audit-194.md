# Round 194 — independent audit of the four Phase 0 reports

- **Author:** Claude Fable 5.2, audit session started by the Round 194 coordinator session on 2026-11-24. I wrote none of the four reports.
- **Status:** agent audit. It is **not** human acceptance and **not** a mathematical certification. Labels such as "proved (checked by me)" mean one agent read the argument line by line; nothing more.
- **Target (unchanged, open):** for primes $p\equiv1\pmod4$, $\vartheta(\overline H)/\sqrt n\to1$, $n=(p-1)/2$.
- **Reports audited:** `research/native-claude-ns-universality-certified-194.md` (C1), `research/native-claude-prime-fluctuation-scan-194.md` (C2), `research/native-claude-obstruction-inventory-lu-194.md` (C3), `research/native-claude-purity-and-prime-power-literature-194.md` (C4).
- **Files written by this audit:** this report, `research/paley-194-audit-*.py`, `research/paley-194-audit-*` outputs. Nothing else was modified; nothing committed.

Claim labels used below: **proved (checked)** = the proof was checked by me; **finite evidence**; **conditional criterion**; **sourced, not independently verified**; **wrong**.

## Blind overlap judgment

Written after reading only the four mission files, the roadmap draft and the four reports (plus `AGENTS.md`, `docs/WORKFLOW.md`), and before opening anything under `coordination/shared-obligations/`, `coordination/drafts/` or `coordination/round-194-inflight.json`. At this point I had run no computation; "agree" below means "agree as written in the reports", to be tested in the later sections.

**Summary.** The four calls share **no open estimate or lemma to be proved** (no `cand:`-type obligation is common to two calls; none of the calls works on (A-slope), (A-vertex), (SS*) or the cold line). But the roadmap's sentence "the four calls are independent" is too strong. They share tools, data, one external paper, and several facts; one call reads another call's unreviewed output; and three roadmap statements are corrected by more than one call. Eleven overlaps, in decreasing order of weight:

| # | Calls | Shared item | Kind | Do the results agree? |
|---|---|---|---|---|
| O1 | C1, C2 | The scale of the prime fluctuation $\delta_p=\theta_+-\sqrt n$. C1's verdict ("non-square orders stay within the prime-like fluctuation") is a comparison against exactly the quantity that C2 was dispatched to measure. C1 did not wait for C2; it used the saved tables and its own 28 primes. | common dependency (C1 depends on C2's subject) | Agree as written: C1 primes RMS 0.39, range $[-0.90,0.71]$; C2 sd 0.358, mean $-0.135$ (so RMS $\approx0.38$), range $[-0.98,0.93]$, $N=438$. C2's much larger sample is the better benchmark and should replace C1's. |
| O2 | C1, C2 | Duplicate computation of $\theta_\pm$ at primes: C1's comparison primes 113, 137, 2161, 2213, 3121, 3137, 4909, 4933 and its check prime 101 all lie in C2's full range $p\le5000$. Both use `theta.optimize`'s LP and `theta.certify` at scale $10^{10}$, the product identity $\theta_+\theta_-=n$, and both validate against `data/theta-certified.csv`. | duplicated computation; common tool dependency (`theta.py`) | To be checked numerically (9 primes). A defect in `theta.certify` would affect both; C1 alone has a second path (Arb DFT). |
| O3 | C1, C4 | $\theta_+$ at $q=5^3$: C1 certifies $[7.5699,7.5700]$; C4 cites Gaar–Pucher Table 3, $1+\vartheta(P^L_{125})=8.5700$. Also **C4 reads C1's unreviewed file** `paley-194-nsuniv-lp-small.csv` for $\theta_+(5^5)$ and derives $\omega(P_{3125})\le41$ from it. | same datum from two sources; one call depends on another's output | Agree to the 4 printed decimals. C4's $\omega\le41$ is conditional on C1. |
| O4 | C3, C4 (and C1 data) | Clique bounds at odd prime powers of fixed characteristic. C3 §6.3 Remark 2 says a field-general (L) would imply a clique-type bound $(1+o(1))\sqrt{q/2}$ there and asks call 4 whether that is known; C4 (b) reports the best published bound (Yip, Thm 1.7) is $(1+O(p^{-1/2}))\sqrt{q/2}$, with constant $>1$ for fixed $p$. C1's enclosures of $\theta_\pm$ at $5^3,5^5,5^7$ are instances. | one call's open question answered by another | Agree; combined they say: a field-general (L) would be new in fixed characteristic. Neither report states the combination. |
| O5 | C3, C4 | Square-order structure. C3 §6.3 Remark 1 (norm-one subgroup $N$, $s$ constant on $N^2\setminus\{1\}$ with sign $(-1)^{(r+1)/2}$) and C4's Akiyama case 2 (characters of order $2(p-1)/k$, $k$ odd, $J=(-1)^{(p+1)/2}p$) are the same fact seen from the two Fourier sides: characters of order dividing $2(r-1)$ are those trivial on $N^2$. Both also read `research/square-endpoint-uniqueness.md`. | same fact derived twice by different routes | Signs agree as written ($-$ for $r\equiv1\bmod4$). To be checked. |
| O6 | C1, C4 (and C3) | The smoothing fixed point $v=K\Phi_\tau(v)$ and the bracket $p_{\tau,0}/\sqrt{W_\tau}\le\theta/\sqrt n\le\sqrt{W_\tau}\,p_{\tau,0}$. C1 uses it (via `smoothing.py`) to certify $37^3,41^3,5^7$; C4 (d) quotes it as (4.7) of arXiv:2610.22971 and notes the paper assumes $n$ odd; C3 lists the same route (rows S1, S2, E1). | common method / external source | C1's stated width "$\approx\theta\tau$" matches (4.7). C4's caveat ($n$ odd in the paper; even-$n$ transfer unverified) applies to C1 only if C1's certificate relies on the paper's theory rather than on explicit feasible rows. To be checked. |
| O7 | C2, C4 (and C3) | The random circulant model of arXiv:2610.22971. C2 simulates its even-$n$ analogue; C4 (d) reads the paper (odd $n$, independence used in §5–10); C3 row S13 records that the archive already found the Gaussian comparison does not transfer to Paley (Jacobi fourth moment $3/2$). | common external source; partial rediscovery | No conflict. C2's finding "Paley is not a typical independent-bit circulant" is the finite-statistics face of the accepted R25 record in C3 S13; C2 does not cite it. |
| O8 | C1, C3, C4 | "Katz equidistribution of Jacobi-sum angles holds over every $\mathbb F_q$" (via `research/fourier.md`, `joint-law-32.md`). C3's whole "field hypothesis: none" column rests on it; C4 (a).7 uses it for "near-aligned sums are abundant in non-square fields"; C1 (gap 3) lists it as an **unaddressed question** for lifted characters. | common unverified dependency | Difference of confidence, not of content: C3 and C4 treat it as established by citation, C1 as open. None of the three re-read Katz. |
| O9 | C1, C4 | Norm-lifted characters / Hasse–Davenport. C1 (gap 3) warns that characters of $\mathbb F_{p^k}$ lifted from $\mathbb F_p$ have related Gauss sums; C4 Prop. A says no $J(\psi,\chi)$ is pure for $k$ odd and Prop. B/B′ uses the Hasse–Davenport product formula at $37^3$. | related facts | Compatible on paper: by the lifting relation $J_k(\psi_0\circ N,\chi)=J_1(\psi_0,\chi_0)^k$ for $k$ odd, so $\lambda/\sqrt q=\cos(k\varphi)$ on the $\le p-1$ lifted characters; never $\pm1$ exactly. To be checked numerically. |
| O10 | C1, C3, C4 | Novelty of non-square prime-power theta values. C3 §5.2: no accepted record computes them (only the R32 determinant check at 27, 125, 2197). C4 (c): only published value is Gaar–Pucher at 125. C1: computes eight. | corroboration | Agree. |
| O11 | C2, C3 | Subgroup / coset line. C2 tests divisor covariates; C3 §7 lists the existing coset scans and says none correlates $\theta_+-\sqrt n$ with the factorisation of $n$; C3 rows A1–A13, T25 are the tools C2's verdict proposes to de-prioritise. | corroboration | Agree; no duplication of an earlier scan. |

**Conflicting conclusions.** None between the reports at the level of stated facts. Two tensions in how the outcomes feed the roadmap:

1. *"Universality" is used in two senses.* C1 ("supported") supports field-universality: non-square prime powers look like primes. C2 ("refuted through (c)") rejects model-universality: Paley is 6 times more concentrated than the independent-bit model. Both missions route their outcome to "the universality framing of the roadmap". These are different statements and do not contradict each other, but the two verdict words cannot be read against the same sentence of the roadmap. Combining them (neither report does): C1's eight non-square values have $|\delta|$ between 0.13 and 0.84, i.e. the Paley scale, not the random scale (sd 2.2), so whatever rigidity C2 detects at primes is also present at non-square prime powers.
2. *C2's "refuted" does not trigger its mission's "refuted" consequence.* The mission's refuted branch reads "δ_p correlates with critical divisors or shows a trend: keep the subgroup line". C2's refutation is through component (c) only, and its components (a), (b) and the trend came out on the "supported" side. Read literally the verdict word would keep the subgroup line; read by content it de-prioritises it. The report says this in prose; the coordinator record must not copy the verdict word alone.

**Roadmap statements corrected by more than one call** (not conflicts between calls):

- §3.2 "(L) has no clique consequence": corrected by C3 Remark 2, and made concrete by C4 (b).
- §7 "odd-degree extensions have no pure Gauss sums" and §5 NS-1/mission 4's "quantitative repulsion-from-purity": corrected by C4 (false for Gauss sums; true for Jacobi sums; no individual repulsion possible), consistent with C1's caution on lifted characters.
- §6 admission rule 3 ("a reduction must fail at the square control"): C3 §7 says it is the wrong test for (L)-side reductions, and Remark 1 gives an (L)-side reduction that fails at squares although (L) holds there.
- §4 "the four calls are independent and share no estimate": true for estimates to be proved; false for data and tools (O1–O3, O6).

**What I would have wanted bound before dispatch:** O1 (C1's benchmark is C2's output) and O3 (C4 reading C1's file). Neither changes a verdict, but both are dependencies between calls that ran in parallel.

*(End of blind section. Not edited after the restricted files were read; corrections are in the next section.)*

## Comparison with the pre-dispatch assessment

Read after the blind section was saved: `coordination/drafts/round-194-dependency-assessment.json` and `coordination/shared-obligations/round-194-before.json` (`known_shared: []`, `comparison_status: assessed`, no `cand:` ID bound to any call).

- **Where it agrees with the blind judgment.** "No two calls need the same unproved estimate" (my summary line). It names the shared `theta.py` dependency of C1 and C2 (O2), the possibility that C3 finds an earlier non-square computation (O10), and that C1 and C4 both bear on "q not a square".
- **What it got wrong.** It calls the C1/C2 orders "disjoint (prime powers versus primes)". They were not: C1 computed 28 comparison primes, and 8 of them (113, 137, 2161, 2213, 3121, 3137, 4909, 4933) plus the check prime 101 lie in C2's full range. This was foreseeable from the C1 mission text ("next to the nearest primes"). The duplicates agree (see Cross-report consistency), so no harm was done.
- **What it missed.**
  - O1: C1's verdict depends on the prime fluctuation scale, which is C2's output. This is a real ordering dependency between two calls launched together.
  - O3: C4 read C1's unreviewed CSV and built a statement on it ($\omega(P_{3125})\le41$).
  - O4: C3 hands an open question (Remark 2) to C4; C4's part (b) answers it, but neither report draws the conclusion.
  - O5–O9: the smoothing bracket (C1 method = C4's (4.7)), the random-circulant paper (C2 model, C4 (d), C3 row S13), the Katz field-generality input (C1, C3, C4), norm-lifted characters (C1, C4), the norm-one subgroup (C3, C4).
- **What it over-called.** Nothing. It claimed no shared obligation and there is none.
- **Would a correct assessment have changed the dispatch?** Only in sequencing: C1's comparison should have been specified against C2's table rather than against 27 saved primes, and C4 should have been told whether it may cite C1's files. Neither changes a verdict. I classify all eleven overlaps as "not shared obligations; shared data, tools or sources", with timing "parallel, same launch timestamp" (from `coordination/round-194-inflight.json`: one `started_utc_epoch` for the four sessions, 18:13:18 local).

*Correction to the blind section (it is not edited above).* O5 says characters of order dividing $2(r-1)$ "are those trivial on $N^2$" and that Remark 1 and Akiyama's case 2 are "the same fact". The first statement is right; the second is too loose. Not all of the $r-2$ nontrivial characters of $Q$ trivial on $N^2$ have $\lambda=-r$: for prime $r\equiv1\pmod4$ the number of frequencies with $\lambda=-r$ is $(r-1)/2$ (2, 6, 8, 14 at $r=5,13,17,29$; for the prime powers $r=9,25$ it is 5 and 16), and other values of $\lambda$ occur on the same annihilator (`research/paley-194-audit-arith.jsonl`). The saturated ones are Akiyama's case 2 (order $2(p-1)/k$, $k$ odd). The signs agree in every case computed.

## Report C1: ns-universality-certified

Method: read `paley-194-nsuniv-field.py`, `paley-194-nsuniv-theta.py`, `paley-194-nsuniv-table.py`, `theta.py` (`optimize`, `cosine_intervals`, `certify`) and `smoothing.py` (`smoothing`, `certify_spectrum`) in full; recomputed with an independent code path (`research/paley-194-audit-theta.py`, `-bracket.py`, `-cross.py`). My path shares no code with C1's field script or with `theta.py`: modulus by trial division, $\chi$ by enumerating the squares, the **dual** LP (weights on frequencies, equality constraints on the support) solved by HiGHS dual simplex, and rigorous lower bounds by term-by-term Arb sums instead of `acb.dft`.

**Field construction.** Construction A's test (the powers $x^0,\dots,x^{q-2}$ are $q-1$ distinct nonzero residues and $x^{q-1}=1$) does force $f$ irreducible and $x$ primitive: a ring $\mathbb F_p[x]/(f)$ with $q-1$ units is a field. $s(j)=\chi(1-g^{2j})$ with $\chi=(-1)^{\log}$ is right. The eight orders are exactly the prime powers $p^k$, $k\ge3$ odd, $q\equiv1\pmod4$, $q\le8\cdot10^4$ (this needs $p\equiv1\pmod4$; next would be $53^3=148877$). The reduction to a circulant LP uses only that $Q$ is cyclic and $-1\in Q$: $x\sim xt\iff\chi(x)\chi(t-1)=\chi(1-t)=1$. Checked.

**Are the enclosures rigorous?** Each lower bound is the objective of an explicit integer row $(a+m\,e_0)/(\text{scale}+m)$ whose Fourier coefficients are bounded below by exact `Fraction` cosine enclosures (`theta.certify`; I checked the Machin and Taylor error terms) or by Arb balls (`certify_dft`, `smoothing.certify_spectrum`). The repair $m$ and the fallback to the delta row are handled correctly, including $k=0$. Upper bounds are $n/L_{\mp}$ from $\vartheta(G)\vartheta(\overline G)=n$ for vertex-transitive $G$ (Lovász 1979; not re-proved here, numerically confirmed: my dual LPs give $|\theta_+\theta_--n|\le4\cdot10^{-8}$ at every order I ran). So both $\theta_+$ and $\theta_-$ are enclosed, and validity does not depend on the floating solver or on convergence of the smoothing iteration. Residual trust: python-flint/Arb, and that the code run is the code saved.

One real limitation: **the witness rows are not saved.** The CSVs hold only the resulting fractions, so no certificate can be re-verified without re-running the solver, and a replay gives different fractions (C1 §6 says so). For $29^3$ this means the stated width $2\cdot10^{-8}$ rests on one unrepeated 9.4-minute run.

**Smoothing brackets.** The bracket is two explicit feasible rows (plus and minus) proposed by the fixed point $v=K\Phi_\tau(v)$ and certified by interval DFT; it is valid for any iterate. The width it really gives at the saved runs is $\theta_+\tau(1+o(1))$: $1.58\cdot10^{-3}$, $1.85\cdot10^{-3}$, $1.97\cdot10^{-3}$ at $37^3,41^3,5^7$ for $\tau=10^{-5}$ (exact fractions from the CSV). C1's "width $\le0.002$" is correct. The theory behind the width (C4's (4.7)) is stated in arXiv:2610.22971 for odd $n$; the certificates do not need it.

| # | Claim | Label | Audit evidence |
|---|---|---|---|
| 1 | Sign arrays for the 8 orders and 3 square controls are the Paley signs $s(j)=\chi(1-g^{2j})$ | **finite evidence** (two constructions in C1 agreeing up to a unit; my third construction gives the same $\theta_\pm$) | `paley-194-audit-theta-small.jsonl`, `-mid.jsonl` |
| 2 | Squares: $\theta_+=\sqrt q-1$, $\theta_-=(\sqrt q+1)/2$ exactly | **proved (checked)** for every odd prime power $r$: $1_{\mathbb F_r^\times}$ is a plus row of value $r-1$; $\delta_1+2\cdot1_{D_-}/(r+1)$ is a minus row with $\widehat f(k)=1-(1+\lambda_k)/(r+1)\ge0$ by $|\lambda_k|\le r$ and value $(r+1)/2$; the product is $n$. This does not use Akiyama's classification, so it covers $3^6$ | C1 enclosures contain 6, 12, 26 and 4, 7, 14 (exact fractions); my dual LP: 6.0, 12.0, 26.0 |
| 3 | $5^3$: $\theta_+\in[7.5699,7.5700]$, $\theta_-\in[8.1902,8.1903]$ | **finite evidence, certified**; reproduced: my rigorous enclosure $\theta_+\in[7.56997465086,\,7.56997467599]$ intersects C1's $[7.569974665225,\,7.569974665248]$; dual LP 7.5699746652 / 8.1902519813 | product $-n=3.5\cdot10^{-12}$ |
| 4 | $13^3$: $\theta_+\in[33.2643,33.2644]$, $\theta_-\in[33.0083,33.0084]$ | **finite evidence, certified**; reproduced: mine $[33.2643235,33.2643241]$; dual LP 33.2643237833 / 33.0083367138 | |
| 5 | $5^5$, $17^3$ (dense LP) | **finite evidence, certified by C1**; my floating dual LP: 40.0595650617 and 49.8890107702, inside C1's enclosures | |
| 6 | $29^3$: $\theta_+\in[111.0258919090,111.0258919305]$ (IPM LP, Arb certificate) | **finite evidence**. Not rerun. Code path read and sound; witness not saved. Independent confirmation to $\pm6\cdot10^{-5}$: my own sign array, smoothing at $\tau=10^{-6}$, term-by-term Arb certificate give $\theta_+\in[111.025836,111.025948]$, $\theta_-\in[109.830182,109.830292]$, which contain C1's values | `paley-194-audit-bracket-29_3.jsonl` |
| 7 | $37^3$, $41^3$, $5^7$ (smoothing brackets, $\tau=10^{-5}$) | **finite evidence, certified by C1**; reproduced to $10^{-8}$ with my sign arrays and a floating feasibility check with margin (not rigorous on my side): $[158.30492378,158.30650676]$, $[185.37585753,185.37771112]$, $[197.07326017,197.07523116]$ | `paley-194-audit-bracket-smooth.jsonl` |
| 8 | $|\theta_+-\sqrt n|\le0.84$ and $\theta_+/\sqrt n\in[0.9613,1.0136]$ at all 8 orders; square size $(\sqrt2-1)\sqrt n\approx46$–$82$ | **finite evidence** | follows from 3–7 |
| 9 | "This matches primes of comparable $n$" | **finite evidence, slightly overstated**. Order of magnitude: yes, decisively. In detail the 8 non-square values have RMS 0.49 and median $|\delta|$ 0.43, against RMS 0.38 and median 0.26 for C2's 369 primes $p\ge1000$; 3 of 8 fall outside the primes' 5–95% band; Mann–Whitney on $|\delta|$ gives $p=0.08$. Not significant, and C1's own gap 2 allows for it, but "matches" should read "same order; a scale larger by a factor up to about 1.5 is not excluded" | `paley-194-audit-pscan.json` |
| 10 | No drift with $k$ at $p=5$ or with $p$ at $k=3$ | **finite evidence**, weak (3 and 6 points) | |
| 11 | Comparison primes: nearest primes $\equiv1\pmod4$ on both sides of each order | **checked**: all 16 are the true nearest neighbours. The other 12 primes (24001, 24049, 24077, …) follow no stated rule; they are not the first three eligible primes after a round number (24029, 50033 and 70009 are skipped). I bracketed the three skipped primes: $\delta\in[0.37,0.38]$, $[-0.18,-0.16]$, $[0.67,0.69]$, unremarkable. No selection effect, but the rule should be stated | `paley-194-audit-bracket-skipped-primes.jsonl` |
| 12 | 8 duplicate primes agree with C2's scan | **checked**: all 8 C2 floats lie inside C1's enclosures | |
| 13 | Remark (§1): for odd $k$, $a\in\mathbb F_p^\times$ is a square in $\mathbb F_q$ iff in $\mathbb F_p$ | **proved (checked)**: $(q-1)/(p-1)$ is odd | |
| 14 | Gap 3: norm-lifted characters have Hasse–Davenport-related sums and need handling | **true, and harmless for exact purity**: see Cross-report consistency | |

**Is the comparison with primes fair?** Yes for the mission's question (bounded versus order $\sqrt n$): the gap is two orders of magnitude and survives any choice of comparison primes. The finer statement should use C2's 438-prime distribution, not the 27 saved primes or the 28 ad hoc ones.

**Corrections requested.** (i) Say that witness rows are not saved and that the $29^3$ certificate was produced once. (ii) State the rule for the 12 extra comparison primes. (iii) Replace "matches" by the quantified statement in row 9. (iv) §3: the two certificate paths round at different scales ($10^{10}$, $10^{12}$), so the rows are not "identical"; both bounds are valid regardless.

## Report C2: prime-fluctuation-scan

Method: read `paley-194-pscan-scan.py`, `-analyze.py`, `-certify.py`; recomputed the verdict statistics from the CSVs with my own code (`research/paley-194-audit-pscan.py`); recomputed $\theta_\pm$ for 36 primes with my own LP path; reproduced 9 random draws.

**Were definitions and the decision rule fixed before the data?** The report says §1 "was written and saved before the scan script was run". File times neither confirm nor refute this.
- Corroborated: the sample and the random model are coded in `scan.py` (created 18:20:18); the first scan row is at 18:22:45. The 120 large primes are exactly the first 120 of `default_rng(194).permutation` of the 796 eligible primes (I regenerated the list). The $p\le5000$ range is complete (329 primes).
- Not verifiable: the decision thresholds ($[0.5,2]$ for the scale ratio, $|\rho|\ge0.15$, CI inside $\pm0.25$, Bonferroni $0.00625$, the trend rule). They appear only in `analyze.py` (last written 18:35:38) and in the report (written 19:53). From the `seconds` columns the $p\le5000$ part of the scan finished at about 18:28, and a first `stats.jsonl` existed at 18:34:17. So the analysis script's final version postdates the complete $p\le5000$ results and one analysis of them.
- Why this does not matter for the verdict: the deciding statistic is 0.167 with interval $[0.14,0.19]$ against a threshold of 0.5, and the largest covariate $|\rho|$ is 0.106 against 0.15. No plausible choice of thresholds changes the outcome.
- §3.5 says the matched model was "added after seeing §3.4". The matched draws were finished at 18:39, an hour before the $p>5000$ draws (19:46). The script's docstring says it accurately: "added after seeing the $p\le5000$ results". The label "post hoc" is correct and present in the report, the script and the stats file.

| # | Claim | Label | Audit evidence |
|---|---|---|---|
| 1 | Pipeline reproduces the 27 saved values to $4.0\cdot10^{-11}$ | **finite evidence**, confirmed: 22 saved primes in the scan, max difference $4.03\cdot10^{-11}$; the 5 others are in the `validate` file | `paley-194-audit-pscan.json` |
| 2 | Scan values of $\theta_\pm$ | **finite evidence (floating)**, confirmed on a sample: my dual LP at 36 primes (22 drawn with `default_rng(1940)` from $[101,5000]$; the extremes 281, 373, 2141, 2861, 4493; 41; five from the large sample: 5189, 5749, 8741, 9049, 10193; and 101, 113, 137) differs from the CSV by at most $1.7\cdot10^{-9}$ in $\theta_+$ and $3.6\cdot10^{-10}$ in $\theta_-$; from the saved tables by $4\cdot10^{-14}$. $p=19661$ (the maximum, $\delta=0.9247$): my bracket gives $\delta\in[0.9197,0.9297]$ | `paley-194-audit-cross.json` |
| 3 | Certified subsample: 185 enclosures, max width $1.45\cdot10^{-6}$, sign of $\delta$ certified in 183 | **finite evidence, certified**; confirmed from the exact fractions (all floats inside; 183 by exact comparison of squares with $n$) | |
| 4 | Primary set $N=438$: mean $-0.135$ (SE 0.017), sd 0.358, quantiles, min $-0.984$ at 2861, max $0.925$ at 19661, 34.7% positive | **finite evidence**, reproduced exactly | |
| 5 | No growth trend: Spearman$(p,|\delta|)=-0.028$, bin medians of $|\delta|$ 0.278, 0.267, 0.264, 0.280, 0.257 | **finite evidence**, reproduced | |
| 6 | Covariates: partial $\rho=-0.006,0.080,0.048,-0.106,-0.035,-0.038,0.069,-0.017$; none Bonferroni-significant | **finite evidence**, reproduced to three decimals with my own covariate code; my $t$-test $p$-values (0.91, 0.097, 0.32, 0.027, 0.47, 0.43, 0.15, 0.72) match the report's permutation values | |
| 7 | Scale ratio median$|\delta_p|$/median$|\delta^{\rm rand}|=0.167$, CI $[0.140,0.187]$; sd ratio 0.163 | **finite evidence**, reproduced: 0.1669, my bootstrap $[0.139,0.186]$; sd ratio 0.163 $[0.149,0.178]$ | |
| 8 | Random model implemented as stated | **checked**: 6 independent-bit draws and 3 matched draws regenerated from the seeds and solved with my LP agree to $1.6\cdot10^{-10}$; plus-pair fraction over 565,928 pairs is 0.5006; 229 of 438 half-bits are $+1$ | |
| 9 | Post hoc: degree explains most of the random spread (Pearson 0.91); degree-matched ratio 0.367 $[0.311,0.425]$ | **finite evidence, post hoc**, reproduced (0.914; 0.3666, $[0.308,0.427]$); covers $101\le p\le4993$ only (318 primes) | |
| 10 | "Systematic negative mean $\delta_p\approx-0.135\pm0.017$ … unexplained" | **finite evidence; the numbers are right, "unexplained" is partly avoidable.** $\#D_+=n/2-1$ is half an element below the independent-bit mean $(n-1)/2$. The report's own degree regression (slope 2.99 per element$/\sqrt n$ in my units) predicts a shift of $-1.5/\sqrt n$: $-0.046$ on the primary set, about a third of the observed mean. The degree-matched model, which has the Paley degree, has mean $-0.064\pm0.055$, consistent with that. The remainder, $-0.089\pm0.017$, is roughly constant across the five bins ($-0.13,-0.10,-0.07,-0.10,-0.07$) and is the part that is unexplained. C1's 20 primes in $[24001,78341]$ have mean $+0.002\pm0.091$, so persistence beyond $p=2\cdot10^4$ is open | `paley-194-audit-pscan.json`, `-cross.json` |
| 11 | Verdict "refuted in the mission's sense, through component (c) only" | **follows from the pre-registered rule** (§1.6: (c) "much smaller" ⟹ refuted) | |

**Is the random model the right comparison?** It is the model the mission prescribed (independent fair distance bits, with a stated treatment of $n/2$). As a null model for "is Paley generic" it is poor: 83% of its variance in $\delta$ is the fluctuation of the degree, which Paley does not have for a trivial reason. The headline factor 6 is therefore mostly a statement about degree. The informative number is the post hoc factor $1/0.367\approx2.7$ against degree-matched signs, and it is labelled post hoc everywhere it appears. Under the same threshold it would still be "much smaller" (CI below 0.5), but it was not pre-registered and covers $p\le5000$ only.

**Does the prose overstate or understate?**
- Stated correctly: components (a), (b) and the trend came out on the mission's "supported" side; nothing bears on the limit.
- The mission's consequence for "refuted" ("keep the subgroup line, record the exceptional primes") was written for a divisor correlation or a trend. Neither occurred. The report's recommendation (do not prioritise the coset line) is the right reading; the bare word "refuted" is not. The coordinator record should carry "refuted through (c) only; (a), (b), trend supported".
- Mild overstatement: "points to additional rigid arithmetic structure … beyond degree regularity". The data show a smaller $O(1)$ spread than one degree-matched model on $p\le5000$. They do not show that the cause is arithmetic rather than, say, a flat spectrum; the report says the cause is unidentified two sentences later.
- Understatement: row 10 (the degree part of the negative mean).
- Trivia: §4 quotes "~2.5 h wall" for the scan; the file times give about 1.4 h.

## Report C3: obstruction-inventory-lu

Method: 25 rows of the classification tables checked against the cited ledger lines, notes and acceptance fields (16 drawn with `numpy.random.default_rng(19400)` from the 118 row labels, plus 9 rows on which the headline rests or which §6.4 uses); Remarks 1 and 2 checked mathematically and numerically; `research/paley-194-inventory-normone-check.py` run.

**Row sample.** Random: A7, E3, E6, M2, M7, M8, M11, M12, P8, S5, S6, T10, T25, T27, T33, W14. Added: S1, S2, W13, M14, E1, E5, E15, E16, T32.

| Rows | Checked against | Result |
|---|---|---|
| S1, S2, E1 | `ledger.md`:14, 40; `square-order-control.md`:9–13; `signed-drift.md`:35, 72, 80–87 | Quotes exact ("upper half … lower half … investigated independently"; $\liminf d_+^{\rm LP}\ge\sqrt{2(1+\tau)}-(1+\tau)$; 0.33385 and 0.00292 at $389^2$, $T=512$). Classification U correct |
| W13, W14 | `ledger.md`:156, 317; `averaged-mark-35.md`:17, 180–200; `astra-repair-41.md`:37 | Quotes exact ($267.6044>195$; "not for conic feasibility … needs prime input"). U (minus row) correct |
| S5, S6 | `ledger.md`:43, 150, 158, 161 | Quotes exact |
| M2, M7, M8, P8 | `ledger.md`:105, 130, 142, 145; `parallel-coherent-source-31.md`:35 | Exact (rank $\le12$, 0.3123 at floor .05, distance $\ge\sqrt2-o(1)$, "stationary marker here is still exactly zero") |
| M11, M12, M14 | `astra-branch-41.md`:54–64; `quadratic-mark-42.md`:49; `astra-odd-49.md`:18–35; `ledger.md`:319, 325, 385 | Exact; the $m\to-m$ symmetry and "either prescribed sign" are in the notes |
| A7, E3, E5, E6 | `ledger.md`:54, 55, 68; `parallel-witness-6.md`:95–101; `parallel-stationary.md`:24 | Exact. For A7 the "both" side is not decidable from the ledger line |
| E15, E16 | `projected-cap-completion-108.md`:1–12; `zero-floor-ordinary-mixed-cap.md`:3–17 | Exact |
| T27 | `ordinary-marked-frequency-localization-157.md`:45–54 | Exact ("Use $\rho=+1$", $m_{\rm eff}\sim n/\sqrt P$, $s^3+O(s^2)$) |
| T25, T32, T33 | `round-149`, `-163`, `-190`, `-191`, `-192-acceptance.json` | Exact ("no progression version of Stepanov / Hanson-Petridis exists; primality is necessary for any c < 1 (F_(r^2) constant run of length sqrt q - 2)"; "of target depth"; "loses at least p^(1/2)") |
| T10 | `round-63`, `-69`, `-86-acceptance.json`; failed paths:11 | Four of its attributions confirmed; the Round 64 and Round 87 phrases I did not locate verbatim (the slice file quotes them with line numbers) |

**Error rate in the sample: 0 of 25 rows with a wrong quotation, source or half.** Two caveats on what this measures. It tests what the rows say against what the sources say. It does not test the "field hypothesis" column where that column is "none" or "none apparent": those entries mean "no prime-only input is named", as §8 of the report says, and checking them needs the proofs. And it does not test completeness; a crude omission probe (10 random keyword-bearing ledger lines) found no missed obstruction but is too weak to count.

**Remark 1 (§6.3).** Claim: $q=r^2$, $N=\{x^{r+1}=1\}$; $N\subset Q$; $s=(-1)^{(r+1)/2}$ on $N^2\setminus\{1\}$ and the opposite on $N\setminus N^2$; for $r\equiv1\pmod4$, $N^2$ is a co-clique of size $(r+1)/2=\theta_-$ and a generator gives a constant minus run of length $(\sqrt q-1)/2$.
- Derivation checked: $\chi_q(y)=\chi_r(y^{r+1})$; for $x\in N$, $(1-x)^{r+1}=(1-x)(1-x^{-1})=-(1-x)^2/x\in\mathbb F_r$; then $\chi_r(\cdot)=(\cdot)^{(r-1)/2}$ with $(1-x)^{r-1}=-x^{-1}$ gives $(-1)^{(r+1)/2}x^{-(r+1)/2}$, and $x^{(r+1)/2}=\pm1$ according as $x\in N^2$ or not. Co-clique: for $x\ne y$ in $N^2$, $\chi(y-x)=\chi(x)\,s(y/x)=-1$. **Proved (checked).**
- Numerics (my field code, all $z\in Q$): for $r=5,9,13,17,25,29,53,73$ the longest minus run is exactly $(r-1)/2$ and the longest plus run $r-2$; for $r=7,11,19,23,27,47,67$ ($r\equiv3\pmod4$) the longest minus run is only 3, 3, 5, 5, 7, 6, 10. C3's script reproduces its stated values.
- **Corrections.** (a) The consequence "the co-clique-sign version of `cand:gp-sector-constancy` is false at square orders for every $c<1/2$" holds along squares with $r\equiv1\pmod4$ only; the qualifier is in the first sentence and in the Verdict but missing from the consequence. (b) "it would need a prime-only input" is an inference the control does not support: it shows the statement fails at (half of) the squares, so it needs an input that fails there, not necessarily primality. Finite evidence that the weaker reading is the right one: at $5^3,13^3,5^5,17^3$ the longest constant runs of either sign are $0.13$–$0.27\sqrt q$, the same as at the neighbouring primes (`research/paley-194-audit-runs.jsonl`). The same remark applies to the accepted R191 phrase "primality is necessary for any $c<1$", which the $\mathbb F_{r^2}$ run only shows in the form "non-squareness is necessary".
- Label for the corrected Remark 1: **proved (checked)** for the sign formula and the run; **conditional** for the statement about the (NC) reduction (I did not check that the $\rho=-1$ sector route needs exactly this statement).

**Remark 2 (§6.3).** Claim: (L) implies that every Paley clique with a common non-neighbour has size $\le(1+o(1))\sqrt{q/2}$.
- $\vartheta(H)\ge\alpha(H)$. If $I\subset Q$ is independent in $H$ and $c$ is a nonsquare then $cI$ lies in the nonsquares (non-neighbours of 0) and $c(x-y)$ is a square, so $cI$ is a Paley clique. Conversely every clique in the non-neighbourhood of 0 arises so. Hence $\alpha(H)=\omega(P_q[\text{nonsquares}])\le\theta_-$, and (L) gives the bound. **Proved (checked).** The roadmap's "(L) has no clique consequence" is wrong.
- "At primes this follows from Hanson–Petridis": yes ($|T|(|T|-1)\le n$ for any clique, as used in `parallel-stationary.md`:24). "At squares true with room": yes, the bound is $(r+1)/2\approx\sqrt q/2$.
- "In fixed characteristic the published bounds carry a constant factor": C3 states this from recollection. C4 (b) supplies the source, which I verified: Yip's Theorem 1.7 gives $1.17\sqrt{q/2}$ for $p=5$ as $s\to\infty$. So a field-general (L) would contain a clique-type bound that is not in the literature I could check. **Sourced (verified for Yip 2004.01175); the absence of a better bound elsewhere is not independently verified.** I know no elementary argument that gives $\sqrt{q/2}$ for cliques with a common non-neighbour.

**What the sweep did not cover** (from §8, which I take at its word, plus file times).
- Covered: all 1597 ledger lines (388 by the author, the rest by two subagents); `failed_paths_and_open_bounds` of 106 records (Rounds 87, 89–193); `proof_scope` of 161 records (two subagents); four hashed sources; a handful of notes.
- Not covered: the bodies of most of the roughly 2000 files under `research/`; the other acceptance fields; Rounds 1–27 (no acceptance record) and Rounds 28–86, 88 (no failed-paths field) beyond the ledger; checker scripts, `.jsonl` records, `data/*.csv` beyond a search for field orders; `coordination/`.
- The whole call, including four subagent sweeps, took 19 minutes of wall time (launch 18:13:18, report 18:32:42). That is a classification from summaries, not a reading of proofs. The four slice files are same-model helper output.
- So the headline has the form "no accepted record **as summarised in the ledger and two acceptance fields** obstructs (L) field-generally". C3's Verdict says this. It must not be shortened to "(L) has no field-general obstruction".

| # | Claim | Label |
|---|---|---|
| 1 | No accepted record in the swept material obstructs (L) field-generally | **finite evidence (archive audit)**; sample error rate 0/25; completeness not established |
| 2 | Every recorded square control is a $\theta_+$-large configuration, so it instantiates (L) | **proved (checked)** for the mechanism ($\theta_-=(r+1)/2$ at every square); **sourced** for "every recorded control" |
| 3 | No accepted record computes $\theta_\pm$ at a non-square prime power | **sourced** (`theta.py` accepts primes only: checked; data search not repeated) |
| 4 | Sign-blind caps bind (L)-side methods as they bind (U)-side methods (§6 item 2, §6.4) | **sourced**; depends on the unverified "field: none" column |
| 5 | Remark 1 | **proved (checked)** with corrections (a), (b) above |
| 6 | Remark 2 | **proved (checked)**; novelty in fixed characteristic **sourced via C4** |
| 7 | "No record either way" on whether (L) is easier | fair statement of the audit's limits |

**Corrections requested.** Remark 1 (a) and (b). In §7 (row "Call 4"), add that `research/parallel-witness-6.md` already has the ramification argument for $|\lambda_k|<\sqrt p$. Upgrade Remark 2's "bounds I recall" to the sourced statement from C4 (b).

## Report C4: purity-and-prime-power-literature

Method: Proposition A and its neighbours read line by line; `research/paley-194-purity-checks.py` run (`.venv/bin/python -B research/paley-194-purity-checks.py`, 9.1 s, all assertions pass, output identical to the report's table (a).6 and (a).7); the central numerical claims recomputed with my own field construction and floating character sums (`research/paley-194-audit-arith.py`); sources retrieved where possible on 2026-11-24.

**Proposition A, line by line.** $J\in\mathbb Z[\zeta_N]$, $N=q-1$, $J\bar J=q=p^k$, $k$ odd.
1. If $J^M\in\mathbb R$ ($M\ge1$) then $J^M=\overline{J^M}=\bar J^M$, so $J^{2M}=J^M\bar J^M=q^M$. Correct.
2. $p\nmid N$, so $p$ is unramified in $\mathbb Q(\zeta_N)$ and $v_{\mathfrak P}(p)=1$ for $\mathfrak P\mid p$. Correct.
3. $2M\,v_{\mathfrak P}(J)=kM$ gives $v_{\mathfrak P}(J)=k/2\notin\mathbb Z$, impossible since $J$ is an algebraic integer. Correct.
4. "Some non-zero power real" is equivalent to "$J/\sqrt q$ a root of unity": if $J^M\in\mathbb R$ then $(J/\sqrt q)^{2M}=1$ by step 1; the converse is trivial. Correct.
5. Hypothesis $|J|^2=q$ needs $\psi$, $\chi$, $\psi\chi$ all nontrivial, i.e. $\psi\notin\{1,\chi\}$. Correct.
6. Link to the LP: $\lambda_k=\tfrac12(J(\psi,\chi)+J(\psi\chi,\chi))$ and $J(\psi\chi,\chi)=\chi(-1)\overline{J(\psi,\chi)}$ by $x\mapsto x^{-1}$. I re-derived both. With $\chi(-1)=1$, $\lambda_k=\operatorname{Re}J$ and $\lambda_k=\pm\sqrt q\iff J=\pm\sqrt q$. Correct.

I found no gap. The same ramification argument is already in the archive for primes (`research/parallel-witness-6.md`, "Three finite effects", item 2: "Each $\lambda_k$ lies in $\mathbb Q(\zeta_n)$, unramified at $p$, whereas $\mathbb Q(\sqrt p)$ is ramified there. Thus $|\lambda_k|<\sqrt p$"). C4's Proposition A″ is that argument for odd $k$, and Proposition A is its extension from $\pm\sqrt q$ to all roots of unity. C4 does not cite the archive passage; C3 does not list it.

| # | Claim (C4 section) | Label | Basis |
|---|---|---|---|
| 1 | Prop. A: $q=p^k$, $k$ odd, $J\in\mathbb Z[\zeta_{q-1}]$, $J\bar J=q$ ⟹ no nonzero power of $J$ is real; in particular $J(\psi,\chi)/\sqrt q$ is not a root of unity for $\psi\notin\{1,\chi\}$ | **proved (checked)** | lines 1–5 above |
| 2 | Cor. A′: for non-square $q\equiv1\pmod4$, $|\lambda_k|<\sqrt q$ for all $k\ne0$ (no margin) | **proved (checked)** | line 6; floats: $1-\max|\lambda|/\sqrt q=4.6\cdot10^{-3},1.8\cdot10^{-4},6.5\cdot10^{-7},3.0\cdot10^{-6}$ at $5^3,13^3,5^5,17^3$ (mine, equal to C4's and to C1's field-check file) |
| 3 | Prop. A″ (special case $\pm\sqrt q$ by $\sqrt p\notin\mathbb Q(\zeta_N)$) | **proved (checked)** | ramification at $p$ |
| 4 | Prop. B: $E$ odd, $\psi$ of order $E$, $2\in\langle p\rangle\bmod E$ ⟹ $g(\psi\chi)=\bar\psi(4)g(\chi)$, pure | **proved (checked)**, given the Hasse–Davenport product formula for $m=2$ in the form $g(\psi)g(\psi\chi)=\bar\psi(4)g(\psi^2)g(\chi)$ (standard; **sourced, not independently verified** by me today) | $g(\psi^p)=g(\psi)$ checked |
| 5 | Cor. B′: then $J(\psi,\chi)=\psi(4)g(\psi)$, not pure for $k$ odd | **proved (checked)** from 1 and 4 | |
| 6 | $q=37^3$: $G^{14}=q^7$ for the order-14 Gauss sum; $J(\psi_7,\chi)=37(3-2\sqrt{-7})$ | **finite evidence**, confirmed twice: C4's exact script (coordinates $[37,148,-148,0,-148,0]$ in $\mathbb Z[\zeta_{14}]$, which I reduced by hand to $111-74\sqrt{-7}$), and my floating sum: $J=111+195.785597\,i=37(3+2\sqrt{-7})$ (the conjugate character), $|J|^2-q=-3\cdot10^{-11}$, $G^{14}/q^7=1.00000000$ | `paley-194-audit-arith.jsonl` |
| 7 | $q=23^3$: $G^{14}=-q^7$, $J=23(-4-\sqrt{-7})$ | **finite evidence**, confirmed (mine: $23(-4+\sqrt{-7})$, conjugate; $G^{14}/q^7=-1$) | same |
| 8 | Part N: no pure $J(\psi,\chi)$ at $5^3,13^3,5^5$ (all Frobenius orbits), $37^3$ (orders $\le400$) | **finite evidence** (script rerun; exact test "$q\mid J^2$ in $\mathbb Z[\zeta_m]$" is correct by Kronecker, checked by me). Redundant given claim 1 | |
| 9 | Part S: at $7^2,13^2,17^2,19^2,41^2$ the pure set equals Akiyama's four cases; signs: case 1 $+$, case 2 $(-1)^{(p+1)/2}$, case 3 $+$, case 4 $-$ at $p=41$ | **finite evidence** (script rerun). Case-2 sign independently confirmed by my computation: $\lambda=-r$ occurs iff $r\equiv1\pmod4$ | `paley-194-audit-arith.jsonl` (R1 rows) |
| 10 | Part E pattern (order 60 at $7^4$, etc.) | **finite evidence**, labelled exploratory by C4; no claim | |
| 11 | Akiyama 1996: setting $q=p^2$, quadratic second character, four cases, "$J=\pm p$ in all four cases", sign table, and the Remark on odd $f$ | **verified at source by me** in the author's private copy (text extracted from the PDF at `math.tsukuba.ac.jp/~akiyama/papers/Jacobi_priv.pdf`). The private copy's Remark reads "similarly as in the above proof … there are no χ that J(χ,ψ)/√q is a root of unity. Our Theorem concerned the first non trivial case". C4 quotes slightly different wording from the published p. 98; **published wording not verified** | |
| 12 | Aoki 1997 Cor. 3.2, Thm 2.2, Lemma 2.3; Aoki 2004, 2012 | **sourced, not independently verified** (repository scans; I did not retrieve them) | |
| 13 | Evans 1981: (6), (8), Thm 1, Thm 2, Cor. 4, Cor. 8, table $e=14$, $p\equiv9,11\pmod{14}$ | **sourced, not independently verified** (the author's PDF is a scan; no text layer I could read). The mathematical content I need from it, existence of a pure order-14 Gauss sum over $\mathbb F_{37^3}$, is covered by claims 4 and 6 | |
| 14 | Shiratani–Yamada 1997 and the sign discrepancy with Akiyama for order 24 | **sourced, not independently verified**. C4's exact computation ($+p$ at order 24) sides with Akiyama | |
| 15 | Yip arXiv:2004.01175, Lemma 1.2, Thm 1.5, **Thm 1.7** $\omega(P_q)\le\min\bigl(p^s\lceil\sqrt{p/2}\rceil,\ \sqrt{q/2}+\frac{p^s+1}4+\frac{\sqrt{2p}}{32}p^{s-1}\bigr)$ for $q=p^{2s+1}$, $p\equiv1\pmod4$; Conj. 1.8; "only work on the prime field"; "implies $\omega\le\sqrt{q/2}+o(\sqrt q)$" | **verified at source** (ar5iv HTML rendering, read through a summarising fetch tool; all six items match C4) | |
| 16 | C4's arithmetic on Thm 1.7: ratio to $\sqrt{q/2}$ = 1.20, 1.18, 1.17, 1.11, 1.03, 1.06 at $5^3,5^5,5^7,13^3,17^3,37^3$ | **proved (checked)** as arithmetic: 1.202, 1.177, 1.172, 1.110, 1.029, 1.061 | `paley-194-audit-cross.json` |
| 17 | Yip arXiv:2304.13213, Thm 1.2 and Thm 1.5 ($q=p^3$, $d\mid p^2+p+1$, $d>p$ ⟹ $\omega(GP(q,d))=p$) | **verified at source** (ar5iv). One discrepancy: C4 prints Thm 1.2 with "<"; the rendering I read has "≤". Version difference or transcription; immaterial | |
| 18 | Yip arXiv:2010.01784 abstract ($0.769\sqrt q+1$; $\sqrt q-h(p)$ for almost all non-squares) | **verified at source** (arXiv abstract page) | |
| 19 | "No published bound below $\sqrt{q/2}$"; "no published theorem on theta/LP of local graphs at non-prime order" | **sourced, not independently verified**; a negative search result, correctly labelled as such by C4 | |
| 20 | Gaar–Pucher arXiv:2412.12958v2: $b_M(P_q)=1+\vartheta(P_q^L)$; row $q=125$: $\vartheta(P_q)=11.1803$, $b_M=b_{M^*}=8.5700$; "$b_H$ valid only for … $q$ a prime"; squares excluded | **verified at source** (arXiv HTML; row read: 125, $\alpha=7$, 11.1803, –, 8.5700, 8.5700) | |
| 21 | Subfield cliques exist exactly at square order for Paley graphs ($(p^a-1)\mid(q-1)/2\iff k/a$ even) | **proved (checked)** | parity of $\sum_{i<k/a}p^{ai}$ |
| 22 | $\omega(P_{3125})\le\lfloor1+\theta_+\rfloor=41$ against 46 from Yip | **conditional** on C1's enclosure at $5^5$, which C4 did not verify. My recomputation gives $\theta_+(5^5)=40.05956506$ (floating dual LP, own field), so the statement stands as **finite evidence**; Yip's bound is $\lfloor46.52\rfloor=46$ | `paley-194-audit-theta-mid.jsonl` |
| 23 | (d): (4.10) of arXiv:2610.22971v1 is $\lim_{\tau\downarrow0}\limsup_{n\ \mathrm{odd}}\mathbb E|f_{\mathrm{int},\tau,0}|=0$, an expectation condition, "sufficient for Theorem 1.1", and "The proposition does not assert (4.10)" | **verified at source** (arXiv HTML v1: (4.7), (4.8), (4.10), Definition 4.1, Prop. 4.3 with (4.14)–(4.15), $n$ odd in Definition 2.1 / Setup 2.3 all match) | |
| 24 | Deterministic analogue: $\theta(G_{D_n})/\sqrt n\to1\iff\lim_{\tau\downarrow0}\limsup_n|f_{\mathrm{int},\tau,0}(D_n)|=0$ | **proved (checked)**, *given* (4.8) for the sequence in question. Both directions follow from $|\log X-\operatorname{arsinh}(f_0/2)|\le\frac12\log W_\tau\le\tau/2$. For the Paley local graph $n$ is even and the paper's (4.8) is stated for odd $n$: **conditional** on the even-$n$ transfer, which C4 flags and nobody has checked | |
| 25 | List of steps of 2610.22971 that use independence (§5–10) | **sourced, not independently verified**; C4 itself says §5–10 were read by headings and keyword scan only | |
| 26 | Square-order control for a Prop. 4.3 certificate: $f^*_0\to\sqrt2-1/\sqrt2$ | **proved (checked)** as a consequence of (4.8): $2\sinh(\log\sqrt2)=1/\sqrt2$; conditional as in 24 | |
| 27 | (a).7: near-aligned sums are abundant in non-square fields (9% of frequencies above $0.99\sqrt q$) | **finite evidence** (counts 96, 130, 234 at $13^3,5^5,17^3$ reproduced by me; arcsine value $2\arccos(0.99)/\pi=0.0901$ checked). The general statement rests on Katz's equidistribution: **sourced, not independently verified** by C4 or by me | |

**Errors and overstatements found in C4.** None that affect a conclusion.
- §(a).3, "Relation to the sources": Proposition A is presented as new to the project; the $\pm\sqrt q$ case at primes is already in `research/parallel-witness-6.md`. Add the citation.
- (b) table: inequality sign of Yip 2304.13213 Thm 1.2 ("<" vs "≤" in the copy I read).
- Result summary item 4 and (a).7 are correctly cautious. The consequence drawn there (no individual "repulsion from purity"; a usable statement must concern a structured family of about $\sqrt n$ frequencies) is an agent assessment and is labelled so.

**Answer on (4.10) checked against the paper:** C4's answer is right. (4.10) is not a deterministic condition; the deterministic content is (4.3)–(4.8) and Proposition 4.3.

## Cross-report consistency

| Fact touched by two or more reports | Reports | Agree? | Audit check |
|---|---|---|---|
| $\theta_\pm$ at the 8 primes common to C1 and C2 (113, 137, 2161, 2213, 3121, 3137, 4909, 4933) | C1, C2 | Yes | every C2 float lies inside C1's rational enclosure; my LP agrees with both to $2\cdot10^{-9}$ |
| $p=101$: 6.2902559970 | C1, C2, `data/theta-certified.csv` | Yes | mine: 6.290255997005 |
| $\theta_+(5^3)$ against Gaar–Pucher's $b_M(P_{125})=8.5700$ | C1, C4 | Yes | $1+\theta_+\in[8.569974665225,8.569974665248]$, which rounds to 8.5700; table row verified at source |
| $\theta_+(5^5)$ used by C4 for $\omega(P_{3125})\le41$ | C1 → C4 | Yes | mine: 40.0595650617; $\lfloor1+\theta_+\rfloor=41$; Yip's Thm 1.7 gives $\lfloor46.52\rfloor=46$ |
| $\max_k|\lambda_k|/\sqrt q$ at $13^3,5^5,17^3$ | C1 (field-check file), C4 (Part F) | Yes | 0.99981754, 0.99999935, 0.99999705 in both and in my computation |
| Norm-lifted characters (C1 gap 3) against exact non-purity (C4 Prop. A) | C1, C4 | Compatible | For $k$ odd the Hasse–Davenport lifting relation gives $J_k(\psi_0\circ N,\chi)=J_1(\psi_0,\chi_0)^k$. Verified numerically for every non-quadratic $\psi_0$ at $5^3,13^3,5^5,17^3$ (error $\le1.2\cdot10^{-13}$). So on the at most $p-3$ lifted characters $\lambda/\sqrt q=\cos(k\varphi)$ with $\varphi$ the prime-field angle; largest value found 0.984. They are never pure (Prop. A at $k=1$), and there are fewer than $p\ll\sqrt n$ of them, so they cannot by themselves form a critical family of $\sqrt n$ frequencies when $k\ge3$. C1's caution stands as a caution about equidistribution proofs; it is not an obstruction |
| Square-order saturated frequencies: C3 Remark 1 ($s=(-1)^{(r+1)/2}$ on $N^2$) against C4's Akiyama case 2 (sign $(-1)^{(p+1)/2}$) | C3, C4 | Yes | $\lambda=-r$ occurs exactly when $r\equiv1\pmod4$, on $(r-1)/2$ frequencies at $r=5,13,17,29$; none at $r=7,11,19,23$ |
| Pure Gauss sum of order 14 at $37^3$, an order in C1's certified list | C4, C1 | No conflict | $37^3$ has the most negative $\delta$ of the eight ($-0.84$). With one such order nothing can be inferred; worth a look in a larger scan ($23^3$ is $\equiv3\pmod4$ and not eligible; the next candidates need $p\equiv9,11\pmod{14}$, $p\equiv1\pmod4$: $p=53,109,137,\dots$) |
| Smoothing bracket: C1's width "$\approx\theta\tau$" against (4.7) quoted by C4 | C1, C4 | Yes | measured widths equal $\theta_+\tau$ to three digits; (4.7) verified at source. C4's "odd $n$" caveat does not touch C1's certificates |
| Random circulant model | C2, C4 (d), C3 row S13 | Compatible | C2's sd of $\delta^{\rm rand}$ is about 2 at all four deep $n$, consistent with $\mathbb E\theta/\sqrt n\to1$ (Theorem 1.1, verified at source for odd $n$). C2's "Paley is not typical" is the finite-statistics counterpart of the archive record in C3 S13 |
| "No earlier non-square prime-power theta computation" | C3 §5.2, C4 (c), C1 | Yes | `theta.py` rejects non-primes (read) |
| Clique consequence of (L) in fixed characteristic | C3 Remark 2, C4 (b), C1 data | Yes, once combined | $\theta_-$ upper bounds from C1 against $\sqrt{q/2}$ and Yip: $5^5$: 38.99 / 39.53 / 46.52; $5^7$: 198.21 / 197.64 / 231.61. So at these orders cliques with a common non-neighbour have at most 38 and 198 vertices, where the published bound for all cliques is 46 and 231 |
| Sector constancy (GP-Sub) by field type | C3 (T32, Remark 1), roadmap §1.3 | New observation | longest constant runs: $r-2$ / $(r-1)/2$ at squares, $0.13$–$0.27\sqrt q$ at non-square prime powers and at primes alike. The square/non-square dichotomy of C1 shows here too |
| "Universality" | C1 verdict, C2 verdict | Two senses | see the blind section; with C2's benchmark, C1's eight values sit at the Paley scale (RMS 0.49), not the random scale (sd 2.2) nor the degree-matched scale (sd 0.98) |

No two reports contradict each other on a fact I could test.

## Strategic assessment

*This section is my opinion as an auditing agent. It is not an accepted assessment.*

**What survives.**
1. Certified finite evidence that the eight non-square prime powers up to $8\cdot10^4$ have $|\theta_+-\sqrt n|<1$, against 46–82 at squares of that size. Independently reproduced.
2. Finite evidence (438 primes) that $\delta_p$ is bounded-looking with sd 0.36, unrelated to divisors of $n$ near the critical order and to the factorisation of $p+1$ at resolution $|\rho|<0.2$, and about 2.7 times more concentrated than degree-matched random signs on $p\le5000$.
3. One checked proposition: no Jacobi sum $J(\psi,\chi)$ is pure when $q$ is not a square; so no frequency is exactly saturated in a non-square field. It is exact and carries no margin.
4. An archive audit with no error in a 25-row sample: no summarised record obstructs (L) field-generally; (L) does have a clique-type corollary; the square control is one-sided, except that one (L)-side reduction (minus-sign sector constancy) fails at squares with $r\equiv1\pmod4$.

**Which branch is better supported.** As a statement about *where the phenomenon lives*, the NS reading is better supported: nothing in Round 194 distinguishes primes from non-square prime powers ($\theta_\pm$, the absence of saturated frequencies, the longest constant runs), and everything distinguishes both from squares. But the roadmap's rule "call 1 supported ⟹ take NS and drop prime-only tools; refuted ⟹ take P" is a false dichotomy, for three reasons.
- *The hypothesis classes are nested, not opposed.* primes ⊂ {$p^k$, $k$ odd fixed, $p\to\infty$} ⊂ {all non-squares}. Yip's Theorem 1.7 extends the Hanson–Petridis/Stepanov method to the middle class with the right constant ($(1+O(p^{-1/2}))\sqrt{q/2}$). So Stepanov-type tools are "large characteristic" tools, not "prime-only" tools, and the P branch does not need call 1 to fail.
- *The widest class makes the working target stronger than the conjecture.* (U) over all non-squares implies $\omega(P_q)\le(1+o(1))\sqrt{q/2}$ in fixed characteristic. That is more than Yip's Conjecture 1.8 asks for fixed $p$ ($\sqrt{q/2}+cp^{s-1}$ is a constant factor above $\sqrt{q/2}$ when $p$ is fixed), and more than any published bound (ratio 1.17 for $p=5$). The data at $5^3,5^5,5^7$ are consistent with it, but three points are thin. By the roadmap's own admission rule 2, "restate the working target for non-square fields" should not be adopted as written. The class {$k$ odd fixed, $p\to\infty$} has no such excess: its clique corollary is Yip's theorem.
- *(U) at the exact constant is the weighted Hanson–Petridis bound.* $\omega\le1+\theta_+$ and Hanson–Petridis gives $\omega\le(1+o(1))\sqrt{p/2}=(1+o(1))\sqrt n$. So the P branch's question (is there a Hanson–Petridis inequality for positive-definite functions) is not an alternative to the target; it is the (U) half of the target stated in the one framework known to reach the constant. Round 194 gives no evidence against it. The fixed-characteristic data say only that the LP value stays near $\sqrt n$ where the current Stepanov bounds lose 17%, i.e. that Stepanov as it stands is not the whole mechanism in small characteristic.

My reading: keep "non-square" as the working description of the phenomenon and as a filter on controls; do not make it the theorem to be proved; treat P (weighted Hanson–Petridis, with Yip's hyper-derivative version as the prime-power form) and NS (dual certificates valid in every non-square field) as two tool families for the same (U), each to be admitted by the roadmap's own three rules.

**What in the roadmap must be corrected.**
1. §3.2: "(L) … has no clique corollary" is false (C3 Remark 2). (L) implies $\alpha(H)\le(1+o(1))\sqrt{q/2}$, known at primes (Hanson–Petridis), true with room at squares, not in the literature in fixed characteristic.
2. §7 and call 4: "odd-degree extensions have no pure Gauss sums" is false; the true statement is for Jacobi sums $J(\psi,\chi)$ (C4 Prop. A). Mission 4's planned consequence, "M1 as a quantitative repulsion-from-purity statement", cannot be about individual sums: near-aligned sums are as abundant in non-square fields as in square ones. It has to be a statement about a structured family of about $\sqrt n$ frequencies.
3. §6 rule 3 ("must fail at the square control") is the test for (U)-side reductions only. An (L)-side reduction must *hold* at squares, in both classes $r\equiv1,3\pmod4$ (Remark 1). Add a fixed-characteristic control ($5^k$) for anything claimed for all non-squares.
4. §5: replace the either/or branching by the nested classes above, and state for each milestone which class it is claimed for. M1's clique corollary ($\omega\le(1-\delta)\sqrt q$) is known for all non-squares (Yip's Theorem 1.7 gives $\le0.83\sqrt q$), so M1 passes rule 2 in every class.
5. §1 item 5: "the prime-only tools are not where the mechanism is" overreaches. Stevens–de Zeeuw-type incidence bounds are prime-only; Stepanov is not (Yip).
6. §4: "the four calls are independent" holds for obligations, not for data (O1–O3).
7. §3.3: the floating table is now superseded by C1's certified values; the phrase "universality" should be dropped or confined to field-universality (C2).
8. Wherever the archive or the roadmap says "primality is necessary" on the strength of an $\mathbb F_{r^2}$ example, the supported statement is "non-squareness is necessary".

**Recommended next calls (at most three).**

1. `ns-regime-scan` (computation).
   - (i) *Question.* For every non-square $q=p^k\equiv1\pmod4$ with $8\cdot10^4<q\le2\cdot10^6$ (this adds $p^3$ for $p=53,61,73,89,97,101,109,113$, and $13^5$, $17^5$, $5^9$), give certified brackets of $\theta_\pm$ (smoothing, $\tau=10^{-4}$, width about 0.1). With the tests fixed in advance: is the distribution of $\delta$ over the resulting 19 non-square orders distinguishable from C2's prime distribution (two-sample test on $|\delta|$), and is there a trend in $k$ at $p=5$ ($k=3,5,7,9$) and at $p=13,17$ ($k=3,5$)?
   - (ii) *Half and field hypothesis.* Both halves numerically; it separates the classes "k fixed, $p\to\infty$" and "$p$ fixed, $k\to\infty$".
   - (iii) *Not stronger than the target.* It is a measurement. Its purpose is to decide whether the fixed-characteristic class, whose (U) exceeds published clique bounds, may stay in the working hypothesis.
   - (iv) *Controls.* Squares $7^4$, $3^8$, $5^6$ in the same pipeline must return $r-1$ and $(r+1)/2$; the non-square prime powers are the object. Use C2's CSV as the prime benchmark and save the witness rows this time.

2. `l-criteria-field-test` (computation on existing criteria).
   - (i) *Question.* For the (L)-side sufficient criteria already in the archive, namely bounded $\lVert A_-(\tau)\rVert_2$ at fixed $\tau$ (`signed-drift.md`), the drift $d_-(T)$, and $c_-(t,M,q)\to0$ (`projected-cap-completion-108.md`), compute the quantity at squares with $r\equiv1\pmod4$ and with $r\equiv3\pmod4$ separately, at non-square prime powers, and at primes of matched size, for three values of $\tau$ (or $t,M$). Does any criterion fail to hold at squares, where (L) is true?
   - (ii) *Half and field hypothesis.* (L); no field hypothesis, which is the thing under test.
   - (iii) *Not stronger than the target.* A criterion that fails at squares is stronger than its own conclusion there and cannot be the field-general route; one that holds in all four classes becomes the candidate for the roadmap's "(L) alone" line. The call decides rule 2 for each criterion; it proves nothing.
   - (iv) *Controls.* Built in. Remark 1 predicts a possible difference between the two residue classes of $r$; the archive has $d_-$ only at $43^2$ and $389^2$.

3. `weighted-hp-feasibility` (mathematics; only after the roadmap corrections above are recorded). If the coordinator prefers, **hold** here instead.
   - (i) *Question.* Is there an inequality of Hanson–Petridis type for positive-definite functions: for $f$ on $Q$ with $f(1)=1$, $\widehat f\ge0$, support in $\{1\}\cup D_+$, a bound $\sum f\le(1+o(1))\sqrt{q/2}$ obtained from the Hanson–Petridis auxiliary polynomial (Yip's hyper-derivative form at $q=p^k$), equivalently an explicit dual-feasible spectrum built from it? First deliverable: either such an inequality for a restricted class (for example $f$ a nonnegative combination of clique indicators), or a numerical falsification of each natural candidate against the certified LP optima.
   - (ii) *Half and field hypothesis.* (U) at the exact constant; primes, and $p^k$ with $k$ odd fixed and $p\to\infty$.
   - (iii) *Not stronger than the target.* Its conclusion is (U) itself in that class; on indicators of cliques it is the known theorem of Hanson–Petridis and Yip.
   - (iv) *Controls.* At $q=r^2$ every candidate must be violated by $f=1_{\mathbb F_r^\times}$ (value $r-1$). At non-square prime powers test against $\theta_+(13^3)=33.264$, $\theta_+(17^3)=49.889$, and expect and record the loss at $5^3,5^5,5^7$ (7.570, 40.060, 197.07 against Yip's 9.50, 46.52, 231.6).

I would not dispatch a proof attempt at M1 or a "field-general (L)" construction before calls 1 and 2 report.

## Replay commands for the audit scripts

Repository root, existing interpreter, no network.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
.venv/bin/python -B research/paley-194-audit-theta.py 7^2 13^2 3^6 5^3 13^3 101 113 137 > research/paley-194-audit-theta-small.jsonl          # 2 s
.venv/bin/python -B research/paley-194-audit-theta.py --no-rigorous 5^5 17^3 > research/paley-194-audit-theta-mid.jsonl                      # 15 s
.venv/bin/python -B research/paley-194-audit-theta.py --no-rigorous 41 281 349 373 593 701 853 1597 1777 2017 2141 2389 2437 2477 2677 2693 2861 3221 3229 3533 3593 3761 3821 4093 4289 4493 4909 4957 5189 5749 8741 9049 10193 > research/paley-194-audit-theta-primes.jsonl   # about 15 min, dual simplex
.venv/bin/python -B research/paley-194-audit-bracket.py 29^3 1e-6 arb > research/paley-194-audit-bracket-29_3.jsonl                          # 51 s
for o in 37^3 41^3 5^7; do .venv/bin/python -B research/paley-194-audit-bracket.py $o 1e-5 float; done > research/paley-194-audit-bracket-smooth.jsonl   # 5 min
.venv/bin/python -B research/paley-194-audit-bracket.py 19661 1e-4 float > research/paley-194-audit-bracket-19661.jsonl                      # 5 s
for p in 24029 50033 70009; do .venv/bin/python -B research/paley-194-audit-bracket.py $p 1e-4 float; done > research/paley-194-audit-bracket-skipped-primes.jsonl
.venv/bin/python -B research/paley-194-audit-arith.py > research/paley-194-audit-arith.jsonl                                                 # 1 s
.venv/bin/python -B research/paley-194-audit-runs.py > research/paley-194-audit-runs.jsonl                                                   # 5 s
.venv/bin/python -B research/paley-194-audit-pscan.py > research/paley-194-audit-pscan.json                                                  # 5 s
.venv/bin/python -B research/paley-194-audit-cross.py > research/paley-194-audit-cross.json                                                  # 10 s, run last
```

The four reports' own scripts that I ran: `.venv/bin/python -B research/paley-194-purity-checks.py` (9 s) and `.venv/bin/python -B research/paley-194-inventory-normone-check.py`.

## Not checked

- **C1.** The dense LP at $29^3$ was not rerun, as instructed; its witness row does not exist on disk, so its $2\cdot10^{-8}$ width is unverified (value confirmed to $\pm6\cdot10^{-5}$). Construction B and the multiplier search were not rerun. `theta.certify`'s `Fraction` path was read, not re-executed by me. My checks of $37^3,41^3,5^7$ use floating FFT with a margin, not interval arithmetic. python-flint/Arb is trusted. The Lovász product identity is used as a known theorem.
- **C2.** 413 of the 449 Paley LP values and 973 of the 982 random LP values were not recomputed. Permutation $p$-values, KS tests, Wilcoxon tests and deep-draw percentiles were not recomputed (I used $t$-tests for the partial correlations and my own bootstrap). Whether §1 was written before the scan cannot be established from file times.
- **C3.** 93 of 118 rows; every "field hypothesis" entry; completeness of the sweep; the four slice files; the underlying proofs of any row; whether the $\rho=-1$ (NC) reduction really needs minus-sign sector constancy in the range Remark 1 refutes.
- **C4.** Not retrieved by me: Evans 1981 (scan without text), Aoki 1997/2004/2012, Shiratani–Yamada, Berndt–Evans–Williams, the published p. 98 of Akiyama, Katz, Hanson–Petridis, Bachoc–Matolcsi–Ruzsa, Kobzar–Mody, Kunisky, Magsino–Mixon–Parshall, Naslund. The arXiv sources I did use were read through a fetch tool that summarises pages; I asked for and compared specific formulas, but I did not read the TeX. §5–10 of arXiv:2610.22971 were not read. Parts S, N, E of the exact script were rerun, not reimplemented. The Hasse–Davenport product formula was used, not re-derived. The negative search results ("no published bound", "no published theorem") cannot be verified.
- **General.** The roadmap was read, not audited. No acceptance record, coordinator record or mission was changed, and no project unit tests were run (no tool was changed).

## Verdict

Agent audit; not human acceptance, not mathematical certification.

| Report | Verdict | Corrections |
|---|---|---|
| C1 `ns-universality-certified` | **Accept with listed corrections** | witness rows not saved (say so; $29^3$ produced once); state the rule for the 12 extra comparison primes; "matches primes" → same order, RMS 0.49 against 0.38, factor up to about 1.5 not excluded; "identical rounded rows" wording |
| C2 `prime-fluctuation-scan` | **Accept with listed corrections** | pre-registration of the thresholds is not verifiable and the analysis script postdates the $p\le5000$ results (verdict insensitive); record the verdict as "refuted through (c) only; (a), (b), trend supported" and do not apply the mission's refuted-branch consequence; the negative mean is one third degree asymmetry, remainder $-0.089\pm0.017$; factor 6 is mostly degree, the informative factor is the post hoc 2.7 on $p\le5000$; §3.5 timing wording; replay time |
| C3 `obstruction-inventory-lu` | **Accept with listed corrections** | Remark 1 consequence holds for $r\equiv1\pmod4$ only and shows "fails at squares", not "needs primality"; keep the coverage qualifier attached to the headline; cite `parallel-witness-6.md` for the ramification argument; Remark 2 is now sourced through C4 (b) |
| C4 `purity-and-prime-power-literature` | **Accept with listed corrections** | cite the archive's prime-case argument next to Prop. A; inequality sign in Yip 2304.13213 Thm 1.2; the deterministic form of (4.10) is conditional on an even-$n$ version of (4.8) (already flagged by C4) |

No report is rejected. I found no wrong mathematical statement and no wrong number in any of the four.

**Overall recommendation.** Record Round 194 as: certified finite evidence at eight non-square prime powers (C1), finite statistics on 449 primes (C2), an archive audit with stated coverage (C3), and one agent-checked exact proposition plus sourced literature (C4). The prime-order target is unchanged and open; none of this is a proof of any asymptotic statement. Do not restate the target for non-square fields. Correct the roadmap as listed before exporting missions from it. Next: calls 1 and 2 above (measurements); call 3 or hold at the coordinator's choice. Proposition A and Remarks 1 and 2 have now had one agent check each and still have no human review.
