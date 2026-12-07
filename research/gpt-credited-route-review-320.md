# R320 route review: half-turn Fourier contrast of the credited receiver

**Rank 1, and the only question I would advance:** does the full credited receiver have enough Fourier power difference between \(u\) and \(-u\), spread over enough frequencies, to exclude the R315 high-common-mass branch? A positive answer closes that registered branch. A cofinal ordinary-prime refutation would disprove the original credited first-tail estimate at the witnessing threshold. The low-common-mass branch can survive a positive answer.

I am the GPT route reviewer for the exported R320 call. The inequality below is a proposed research question. The implication for the registered branch is algebraic. The control readings are binary64. This review establishes no new prime asymptotic or mathematical acceptance. [Exported mission](../coordination/missions/round-320/credited-route-review-320.md) | [R319 closeout](round-319-acceptance.json)

## The single question

For a genuine prime \(p\equiv1\bmod4\), let \(H_p=(\mathbb F_p^\times)^2\), \(G_p=\widehat H_p\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), and \(b=4T\). Use counting norms, the unitary Fourier transform from \(G_p\) to \(H_p\), and the ordinary Paley operator with multiplier \(s(u)=\chi_p(1-u)\), including \(s(1)=0\). Start the cold orbit \(x\) and the warm orbit \(y\) at zero. Each update is \(z\mapsto(z+K\Phi_w(z))/2\), with \(\Phi_w(z)_i=\sqrt{z_i^2+4w_i}\). Both marks have \(w_0=1\). The off-mark floors are \(0\) for \(x\) and \(1/(nT)\) for \(y\).

In the scaled units of R311 define, on every off-mark site,
\[
 L_i=(-\sqrt n\,x_b(i))_+,\qquad
 C_i=\sqrt n\,|x_a(i)|+\sqrt n\sum_{a<t<b}
                 \frac{\Phi_w(y_t)_i+y_t(i)}{2},\qquad
 f_i=\frac{[L_i-C_i-\eta(b-a)]_+}{\sqrt n}.
\]
Here \(w\) in the sum is the warm floor. Set \(f_0=0\) and \(E=\|f\|_2^2\). Thus \(nE\) is the original credited bulk numerator. The Fourier powers \(P(u)=|\widehat f(u)|^2\) come from this single full receiver, with every interior warm term in place before the positive part. Define
\[
 I_2(f)=\sum_{u\in H_p}
       \min\left\{\frac{|P(u)-P(-u)|}{2},\frac{2E}{n}\right\},
 \qquad D(f)=\left[\frac{17}{32}E-I_2(f)\right]_+ .
\]
All frequencies, including \(1,-1\), enter \(I_2\). For \(E=0\) both statistics are zero.

**Question.** For every fixed \(\eta>0\) and every \(\epsilon>0\), does there exist \(p_0(\eta,\epsilon)\) such that \(D(f)\le\epsilon\sqrt T\) for every genuine prime \(p\equiv1\bmod4\) with \(p\ge p_0(\eta,\epsilon)\), on the ordinary zero-start orbits with \(a,b,L_i,C_i,f\) and the two floors just specified?

The cutoff \(2E/n\) limits what one frequency can contribute to twice the average Fourier power. The proposed coefficient \(17/32\) puts a fixed \(1/32\) margin above the branch boundary \(1/2\). Both are choices for this screen. Neither is an accepted orbit constant. There is no assumption on the size, parity, or additive structure of the receiver support.

## What either answer decides

R315 defines \(M(f)=\sum_{u\ne\pm1}\min(P(u),P(-u),P(u^2))\). Pairing the two root powers gives
\[
 M(f)\ \le\ \sum_{u\in H_p}\min(P(u),P(-u))
 =E-\tfrac12\sum_{u\in H_p}|P(u)-P(-u)|
 \ \le\ E-I_2(f).
\]
The first comparison includes both preimages as in R315. The identity uses only Parseval and the permutation \(u\mapsto-u\). On the registered full-receiver branch \(M(f)\ge E/2\), it gives **\(D(f)\ge E/32\)**. An affirmative answer therefore implies \(E=o(\sqrt T)\) on that entire branch, without an upper hypothesis on cold endpoint energy. This is the branch payment specified in the R315 coordinator record. It makes no claim to pay a fixed fraction of R287 (7) on the complementary branch. [R315 branch and outcomes](../coordination/round-315.json) | [R315 definition of common mass](gpt-route-select-315.md)

A refutation requires a fixed \(\eta>0\), a fixed \(d>0\), and ordinary primes tending to infinity with \(D(f)\ge d\sqrt T\). Since \(D(f)\le17E/32\), this gives \(E\ge(32d/17)\sqrt T\) on those primes. Thus \(nE\) fails to be \(o(n^{7/6})\). R311's same-threshold D2 comparison has counting-norm error \(o(n^{1/4})\) after division by \(b-a\), so it preserves this failure for the delayed warm hinge. A refutation need not lie on the high-common-mass branch or satisfy the additional R287 qualification hypotheses. The ordinary theta question would remain open. [R311, part (a)](gpt-one-sided-cold-energy-reduction-311.md) | [R287, transfer and hypotheses](gpt-signed-high-component-crossings-287.md)

## Four controls

Use each field's own multiplier, both orbits, warm positive activations, price, and hinge. The reversed test uses \(-K\). Orbit reflection negates \(x\) and \(y\) but interchanges the warm positive and negative factors, so the checker accumulates the two orientations' credits separately. The decision statistic is \(D/\sqrt T\). The ratio \(I_2/E\) shows how the estimate behaves even when the hinge is small.

| Field and orientation | Predicted asymptotic reading | \(I_2/E\) at \(\eta=1/200\), in increasing field order | \(D/\sqrt T\) in the same runs |
|---|---|---|---|
| Ordinary prime | Tends to zero for the decision statistic at each fixed threshold | .5645, .5710, .5705, .5343, .5838 | 0, 0, 0, 0, 0 |
| Reversed square | Positive limsup for the decision statistic at a small fixed threshold, in particular \(1/200\) | .00227, .000625, below .000001 | .83631, .88996, .92300 |
| Reversed prime | Tends to zero for the decision statistic | .5822, .5746, .5772, .5664, .5919 | 0, 0, 0, 0, 0 |
| Ordinary square | Tends to zero for the decision statistic | .5169, .5564, .6032 | .0000319, 0, 0 |

The primes are \(10009,10037,100049,100069,1032193\), covering both classes modulo eight. The squares are \(103^2,317^2,1009^2\). The 48 saved rows include \(\eta=1/800,1/200,1/50\). Across all three thresholds the reversed-square deficits range from .77625 to .93949 (outward rounded); the ordinary-prime maximum is below \(2.54\cdot10^{-7}\). The two ordinary primes \(100049,100069\) at \(1/50\) have essentially zero contrast and positive deficit. Their hinge energies divided by \(\sqrt T\) are below \(4.78\cdot10^{-7}\). These rows matter: a uniform lower bound for the *ratio* \(I_2/E\) would ask a different question. At \(1/200\), the 12 overlapping energy and common-mass readings agree with the R315 archive to absolute error below \(3.3\cdot10^{-14}\). [Checker](paley-320-route-review-check.py) | [All rows](paley-320-route-review-check.jsonl) | [R315 archive](paley-315-route-select-check.jsonl)

The proposed discrimination uses the field and orientation through the **priced orbit**. On the sampled reversed squares the receiver is concentrated on the off-mark subfield comb, whose indices are even. A vector supported there has identical Fourier powers at \(u,-u\). The small measured contrast is consistent with this mechanism. On ordinary squares the same comb has the opposite cold sign in aggregate. The aggregate sign alone gives no asymptotic contrast estimate. The prime controls also have small hinges: none demonstrates a decision-scale ordinary-prime family. [R296 square controls](../coordination/drafts/round-296-square-order-control.md) | [R311 audited square conclusions](round-311-acceptance.json)

## Why this question earns a rank

The new input is a **lower bound on the Fourier transform of the odd-displacement autocorrelation of the fully credited hinge**. In generator coordinates put \(c(d)=\sum_i f_i f_{i+d}\). The unnormalized transform of \(c(d)\mathbf1_{d\ {\rm odd}}\) at frequency \(u\) equals \(n(P(u)-P(-u))/2\). Thus \(I_2\) is the mean absolute transform of these actual odd-displacement pair counts, clipped at \(2E\). This gives a physical quantity to estimate. A few large modes can make an unclipped sum large while contributing negligibly to the proposed test. Controlling this transform on a positive fraction of frequencies at critical receiver mass is the missing input. Neither the parity of the index used to measure a displacement nor the test itself prescribes where receivers lie.

The R315/R316 return caps use a signed pairing with the *complementary cold factor*, or its restriction to dominant positive frequencies. Both caps pass the three reversed squares. The new observable uses neither complementary factor nor positive-frequency selection, and all three reversed squares have order-one deficits. It also asks strictly more of a general Fourier profile than exclusion of the high branch. For example, the off-mark row equal to one at every site except the mark has \(M(f)/E\to0\), while only \(u=\pm1\) can contribute to its half-turn contrast and \(I_2/E\le4/n\). Scaling the row to \(E=\sqrt T\) preserves both ratios. This algebraic example distinguishes the tests; it asserts no realization by a Paley orbit. [R315 checkpoint](../coordination/checkpoints/round-315.md) | [R316 checkpoint](../coordination/checkpoints/round-316.md)

R287 supplies the distinction between closing a qualifying branch and paying the joint signed score \(U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy-P_M^*\), with the qualifying-prime limit first at fixed \(M\). R311 supplies the exact numerator and the D2 transfer. R315 supplies the registered split, and R316's audit eliminates the return caps. The R310 full-price marked-alignment comparison is already equivalent to small mass on its persistent weak branch; its translated mean gives no estimate at the marked alignment. R317's degree bound and R318's block estimate concern the signed cold work, and R319's remaining production and mismatch use the uncredited terminal mask. These estimates supply no lower bound on the odd-displacement transform above. There is no new input here for R313's strict-to-soft gap, R314 (10), or a direct estimate of \(N_b\). This is why I rank only the credited test. [R287 acceptance](round-287-acceptance.json) | [R310 review](gpt-review-prime-jacobi-exterior-interface-310.md) | [R313 acceptance](round-313-acceptance.json) | [R317 checkpoint](../coordination/checkpoints/round-317.md) | [R318 checkpoint](../coordination/checkpoints/round-318.md) | [R319 audit, item 6](gpt-independent-audit-late-positive-increments-319.md)

The saved 48 rows replayed byte for byte. As a separate numerical check, I evolved both orientations explicitly for \(p=10009\) and \(q=103^2\) with the R296 endpoint routine and a full complex FFT. Forming the physical autocorrelation, zeroing its even displacements and transforming back gave the same clipped contrast at all three thresholds. Across these 12 rows the largest absolute discrepancy in the contrast or hinge energy was below \(8.0\cdot10^{-15}\).

Replay the binary64 screen from the repository root:

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-320-route-review-check.py \
  | cmp - research/paley-320-route-review-check.jsonl
~~~
