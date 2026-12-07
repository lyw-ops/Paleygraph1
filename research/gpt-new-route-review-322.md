# R322 route review: a static Fourier test for a fixed gain in theta-plus

**Rank 1. Test near-equality in the ordinary theta LP against mixtures of frequency cosets and a sparse exceptional set.** I recommend one proof round on the restricted question (Q) below, followed by independent audit. A positive result gives a fixed proportional improvement over Hoffman for a specified class of genuine feasible rows, with arbitrary signs in position. Extending it to every optimizer would give the first fixed improvement in the upper bound for ordinary prime theta-plus recorded by the project. I see a way to test the restricted claim using an existing prime estimate. I do not have an argument covering all optimizers.

I am the GPT route reviewer for the exported R322 mission. The implications below explain the choice of question. The proposed estimate is unproved in this review. The new computations use binary64. This report carries no independent acceptance.

## Benchmark and choice of route

Write \(Q=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\), \(r=\sqrt q\), \(s(x)=\chi(1-x)\), and \(D_\pm=\{x\in Q:s(x)=\pm1\}\). The theorem target is through all primes \(q=p\equiv1\pmod4\). The square orders are controls. Write \(\theta_+=\vartheta(\overline H)\), \(\theta_-=\vartheta(H)\). Both are at most \(r\) by restriction from the self-complementary Paley graph. Their product is \(n\), giving the leading lower coefficient \(1/2\) in units of \(r\). The sharper upper-side benchmark is \(\theta_+<nL/(n/2+L)\le r-1\) for eligible primes at least 13, where \(-L\) is the least eigenvalue of the adjacency matrix with connection set \(D_-\). R198 gives \(L/r\to1/2\), so this optimized ceiling still has leading coefficient 1, or \(\sqrt2\) in units of \(\sqrt n\). The scan's two numbers are the lower and upper coefficients. Hanson-Petridis bounds integral cliques. The milestone here is \(\limsup\theta_+/\sqrt p<1\). The conjecture additionally requires the sharp constant on both sides. [R198, ratio bound and asymptotic](gpt-neighbourhood-projectors-198.md) · [R200, finite strictness](gpt-hoffman-strictness-200.md) · [Magsino, Mixon and Parshall](https://arxiv.org/abs/1907.05971) · [Kunisky](https://arxiv.org/abs/2303.16475) · [Conjecture 26](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/)

The R315 sign identity, R316 localization, R317 degree bound and R318 level bound did not pay the R319 late-increment sum. R320 and R321 isolated the missing odd-displacement estimate for a history-dependent receiver. All the measures below are defined on the static character group. The prime input proposed here concerns an affine shift of a multiplicative subgroup. It has no receiver, time, energy threshold or warm credit. [R315-R321 ledger](ledger.md#current-delayed-window-checkpoint) · [R321 acceptance](round-321-acceptance.json) · [Scan and both scout reports](../coordination/drafts/round-320-literature-scan.md)

## The observable and the first question

Let \(G=\widehat Q\), with trivial character \(0\). For the ordinary graph use \(D=D_-\), of size \(d=n/2\). For a probability \(\mu\) on \(G\setminus\{0\}\), invariant under conjugation, put
\[
 g(x)=\sum_j\mu_j\operatorname{Re} j(x),\qquad
 B=\frac1r\sum_{x\in D}g(x),\qquad
 V=\frac1r\min_{m\in\mathbb R}\sum_{x\in D}|g(x)-m|.
\]
Thus \(V\) measures variation about a median. The adverse case has \(B\) near \(-1/2\) and \(V\) small.

For \(0<e\le1/100\), form the following class \(\mathcal C_q(e)\). Choose any number of subgroups \(H\le Q\) with \(h=|H|\le(1+e)r\). In each coset of \(A=H^\perp\) take the uniform probability after deleting character 0 if present, omitting empty sets. Average it with its conjugate. Allow an arbitrary nonnegative mixture of these probabilities **and** a nonnegative conjugation-invariant remainder supported on at most \(\lfloor q^{1/3}\rfloor\) individual nonzero characters. The total mass is one. The remainder has no prescribed mass. Periods, cosets, weights and exceptional characters may all depend on the field.

**(Q).** Does there exist \(e\in(0,1/100]\) and \(p_0\) such that for every prime \(p\equiv1\pmod4\) with \(p\ge p_0\), every \(\mu\in\mathcal C_p(e)\) satisfying \(B\le-1/2+e\) has \(V\ge e\)?

For fixed field and rational trial \(e\), this is decidable by finite support enumeration and linear programming with real algebraic coefficients. The eventual quantifier needs an argument. Allowing every measure in (Q) would be a sufficient condition for the unrestricted milestone. The exponent and the numerical ceiling on \(e\) are reviewer choices.

**What a positive answer buys.** Write an actual plus-feasible LP row as \(f(x)=\sum_j w_jj(x)\), with \(w\) a symmetric probability and \(f=0\) on \(D_-\). Its objective is \(T=nw_0\). On deleting 0 and normalizing the remainder of \(w\), the resulting \(g\) is identically \(-w_0/(1-w_0)\) on \(D_-\). Hence \(V=0\) and \(B=-dw_0/[r(1-w_0)]\). If this off-root law belongs to the class in (Q), a positive answer forces \(T<(1-2e)r\) at every sufficiently large eligible prime. This rules out all such near-Hoffman competitors at once. There is no assumption here that \(f\) is entrywise nonnegative. Whether a near-Hoffman optimizer outside the class exists remains open. [Ordinary LP conventions](fourier.md)

There is also a constructive meaning for the unrestricted estimate. For \(|z(x)|\le1\) on \(D\) with \(\sum_D z=0\), the largest value of \(r^{-1}\sum_D zg\) is exactly \(V\), by weighted-median duality. Inversion-even \(z\) suffice. Finite minimax interchanges the choice of \(z\) and the frequency law. The opposite-side row \(\delta_1+r^{-1}1_D(2+e+z)\) then has worst nontrivial Fourier coefficient controlled by \(\inf_\mu[1+(2+e)B+V]\). Outside the strip the constant term already suffices. Inside it use \(B\ge-(1+1/r)/2\), from the Jacobi bound. An unrestricted positive answer therefore supplies a bounded-coefficient feasible row for all large primes. Testing only \(\mathcal C_p(e)\) does not enforce every Fourier inequality.

## Why the restricted question is worth a proof round

The arithmetic leverage is R20's **within-set** estimate. For \(k(j)=r^{-1}\sum_Qs(x)j(x)\), an annihilator \(A=H^\perp\) with \(h/r\to1\) has \(|A|/(n/r)\to1\). Its average of \(k\) equals its average of \(k(j-i)\) over \(A^2\). R20, section 3 with one coset, separates this average from \(+1\) uniformly on primes in a fixed size neighborhood. Its proof uses a rich-intersection bound for \(1-H\) over prime fields. The shifted **frequency** cosets need not satisfy that bound. Their role below is different. [R20, sections 2-4](parallel-rectangle-20.md)

The proposed audit has three estimates to connect. They explain why the exception exponent is below \(1/2\).

1. In a putative failure with \(e\downarrow0\), one has \(B\to-1/2\), \(V\to0\). Since \(|g|\le1\), its squared variation about its mean on \(D\) is at most \(2rV\). Expanding \(\sum_D g^2\) gives diagonal \(d\sum\mu_j^2\) and off-diagonal error at most \((r+1)/2\) by the character bound on \(D_-\). The squared mean contributes \(O(1)\). Thus the exceptional sublaw has mass \(O(p^{-1/12})\) by Cauchy-Schwarz, even when it contains the worst individual characters.
2. Put \(U=\bigcup H\) over the periods in the mixture. Cyclicity gives \(|U|\le (1+e)r\tau(n)=p^{1/2+o(1)}\). Off \(U\), every shifted coset contributes zero and a centered coset with 0 deleted contributes the constant \(-1/(|A|-1)\), per unit mass. The exceptional sublaw contributes \(o(r)\) to the sum over \(D\setminus U\), since each individual sum there is at most \((r+1)/2+|U|\) in magnitude. Small \(V\) permits replacing the mean there by the full mean at total error \(o(r)\), after multiplying the full mean by \(|D\setminus U|\). Consequently the centered weights \(t_H\) must supply \(d\sum_H t_H/(|A|-1)=(1/2+o(1))r\).
3. Since \(d/(|A|-1)=dh/(n-h)=(1+o(1))h/2\) uniformly in the permitted range, that debit requires almost all mass on centered packets with \(h/r\) tending to one, in probability under the packet weights. Yet the strip requires \(\sum\mu_j k(j)\to1\), by \(2\widehat{1_{D_-}}(j)=-1-rk(j)\) for \(j\ne0\). Restoring 0 in a centered packet costs \(O(1/|A|)\) in this bounded average. These are precisely the packets to which the R20 gap applies. An audit should verify the fixed-neighborhood constants, the deleted character, and the passage from the mixture to the R20 bound.

This argument would extend an earlier single-set gap to a robust branch of the actual theta LP. It permits all shifted cosets of all the stated periods, even if estimating the individual twisted sums gives no saving. R199's obstruction was for a fixed number of character columns in a primal witness. R217's triangle restriction lost too much for the sharp constant, but its five certified plus-side intervals still cleared \(1/\sqrt2\) in units of \(\sqrt n\), the threshold for a fixed improvement on the other side. The present test uses bounded positional coefficients and a smaller target. The full PSD completion still needs an unrestricted cost strictly below \(p/8\). Neither the two-parameter completion nor the additional dense codegree column supplied it. This is why I rank only the static LP route. [R199](gpt-sparse-character-dual-199.md) · [R215 review](../coordination/roadmaps/roadmap-v2-r215-review-2026-11-26.md) · [R217 reassessment](../coordination/roadmaps/psd-fourier-reassessment-after-r217.md) · [R207 obstruction](../coordination/checkpoints/round-207.md) · [Earlier roadmap and corrections](../coordination/roadmaps/README.md#earlier-plans)

## Four controls

Reversal replaces \(s\) by \(-s\), so the forbidden set in the plus-side test becomes the physical \(D_+\). For comparison with R217 the checker takes ambient triangle orbits under inversion and \(x\mapsto1-x\), intersects each with the selected set, and averages \(g\) in each cell before measuring \(V\), retaining its cardinality as weight. On \(D_-\) these cells are exactly inverse pairs or singletons, so this is (Q) itself. On \(D_+\) it is a stronger dispersion test by convexity. Averaging preserves \(B\).

| Control | Prediction and reason |
|---|---|
| Ordinary prime | Pass (Q). The prime input is the centered-packet gap, after the shifted packets and exceptional frequencies have been accounted for. The unrestricted statement is open. |
| Reversed prime | Eventual pass predicted for the one-sided test. The opposite orientation seeks a fixed improvement for \(\theta_-\). The stronger orbit-averaged unrestricted screen already has a zero at 101. |
| Ordinary square \(q=r^2\), odd prime \(r\) | Exact failure. Take \(H=\mathbb F_r^\times\), \(a=|H^\perp|=(r+1)/2\), and the uniform law on \(H^\perp\setminus\{0\}\). Every \(x\in D_-\) is outside \(H\), so \(V=0\), \(B=-(r+1)/(2r)\). This single allowed packet fails for every trial \(e>0\). Here \(\theta_+=r-1\). |
| Reversed square | Pass predicted. The subfield packet's large positive values now lie on the tested support. The reversed plus optimum is \((r+1)/2\), leaving room for the one-sided ceiling. Both residue classes of the square root are sampled. |

[Exact square-order witnesses and product identity](square-order-control.md)

**Finite evidence.** At trial \(e=.01\), the table brackets the minimum of \(V\) over the strip in the proposed class. The lower number allows every probability. The upper number allows every packet and one conjugate pair chosen at the most adverse character. These are binary64 optimization results, not outward intervals. In particular, each prime strip tested is nonempty even though packets alone missed the strip at those orders.

| Field | Ordinary, lower / upper | Reversed, lower / upper |
|---|---:|---:|
| 101 | 0.4996 / 1.3504 | 0.0000 / 0.1397 |
| 401 | 0.3251 / 2.9872 | 0.0537 / 0.8608 |
| 1009 | 0.3619 / 4.5408 | 0.0713 / 2.4872 |
| \(11^2\) | 0 / 0 | 0.1162 / 0.4743 |
| \(19^2\) | 0 / 0 | 0.1579 / 1.7003 |
| \(29^2\) | 0 / 0 | 0.1137 / 2.2807 |
| \(31^2\) | 0 / 0 | 0.1080 / 2.1776 |
| \(5^3\), extra control | 0.1309 / 1.4070 | 0.0950 / 1.2818 |

One explicit proposed correction already did poorly. Start with uniform weights on characters with normalized sum at most \(-.45\), take the sign of the centered spatial profile on the cells, then center and halve the sign to obtain \(z\). Its worst normalized response against the ordinary prime strip was \(-.055,-.197,-.284\) at the three primes. A positive LP dispersion reading gives no justification for choosing this particular vector.

Replay from the repository root with `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-322-new-route-review-check.py`. [Checker](paley-322-new-route-review-check.py) · [Saved binary64 output](paley-322-new-route-review-check.jsonl)

## Decision after the first question

**Positive.** Record the fixed-constant upper bound for every genuine plus-feasible row whose off-root spectrum has the stated decomposition. One proof round with a separate audit looks realistic because R20 supplies the only prime-specific estimate in the proposed argument. The unrestricted milestone still requires control of spectra outside this class, including diffuse measures with no such periods. There is no inverse theorem here placing a near-extremal optimizer in the class, and no defensible round estimate for the unrestricted result.

**Negative.** The negation supplies cofinal prime laws with \(B\to-1/2\) and \(V\to0\), by choosing the trial parameters tending to zero. Against them every mean-zero correction of uniformly bounded positional amplitude has vanishing normalized response. This would retire the proposed bounded-coefficient construction for any fixed gain, even if the obstruction laws do not extend to feasible plus-side rows. It would also identify a specific conflict with the three-step argument that deserves independent resolution. A single finite failure at a chosen \(e\) decides neither eventual statement.
