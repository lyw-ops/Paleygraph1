# R320 independent check of the credited receiver review

**Overall verdict: confirmed with correction.** A proof of the clipped contrast estimate would close the R315 high branch. A cofinal ordinary-prime counterexample would refute the credited first tail at its witnessing threshold. The correction concerns the ranking. On the branch it would close, the proposed estimate is equivalent to the existing small-energy obligation. The review gives a new observable and no independent prime estimate for it. **I recommend pausing proof assignments.**

I am the independent GPT checker for R320. I verified the frozen review SHA-256 as `f11b6454193ee793fdf42c53049e9eb808678f91d459a3c44ca8e6330abd4b90`. The prime conclusions below concern the full off-mark receiver at \(b=4T\), with \(a=\lfloor\sqrt T\rfloor\), both ordinary zero-start orbits, unit mark, warm bulk floor \(1/(nT)\), and each fixed \(\eta>0\). [Frozen review](gpt-credited-route-review-320.md) and [assignment brief](../coordination/missions/round-320/credited-route-review-320.brief.md)

## 1. Algebra and branch payment - confirmed

Parseval gives \(\sum_u P(u)=E\). Dropping \(P(u^2)\) from each R315 minimum and adding the nonnegative terms at \(u=\pm1\) gives the first inequality below. The half-turn permutes all \(n\) modes, so summing \(2\min(x,y)=x+y-|x-y|\) gives the equality. Clipping can only decrease the absolute-difference sum.

\[
 M(f)\le\sum_u\min(P(u),P(-u))
 = E-\tfrac12\sum_u|P(u)-P(-u)|\le E-I_2(f).
\]

Both roots already occur in the R315 sum. On \(M(f)\ge E/2\) one has \(I_2(f)\le E/2\), hence \(E/32\le D(f)\le17E/32\), including \(E=0\). Thus \(D=o(\sqrt T)\) closes the whole high branch, even without an upper bound on the cold endpoint energy. The low branch and the signed payment in R287 (7) remain open. [R315 definition](gpt-route-select-315.md), [registered branch](../coordination/round-315.json), and [R287 (7)](gpt-signed-high-component-crossings-287.md)

## 2. Cofinal refutation and the delayed warm hinge - confirmed

A refutation supplies a single fixed \(\eta>0\), a fixed \(d>0\), and ordinary primes \(p\equiv1\bmod4\) tending to infinity with \(D\ge d\sqrt T\). Then \(E\ge(32d/17)\sqrt T\). The scaled credited bulk numerator is exactly \(nE\), so its ratio to \(n^{7/6}\) has positive liminf on this sequence.

Put \(\ell=b-a\) and write \(W_i\) for the delayed warm field denoted \(E_i-U_i\) in R311. The audited D2 identity on the bulk is \(W=(L-C)/\ell+\rho\), with \(\|\rho\|_2=O(n^{1/6}\log(2+T))=o(n^{1/4})\). It retains the initial absolute cold endpoint and every strict interior warm credit. Applying the same threshold on both sides and using the 1-Lipschitz hinge gives

\[
 \left|\|[W-\eta]_+\|_{2,\mathrm{bulk}}-\frac{\sqrt{nE}}{\ell}\right|
 \le\|\rho\|_2 .
\]

Since \(n\sqrt T/(\ell^2\sqrt n)\to1/16\), the squared warm hinge divided by \(\sqrt n\) has liminf at least \(2d/17\) along the witness. The marked hinge vanishes eventually by D2, and the bulk alone gives the lower bound. This uses the **two-sided norm comparison for the fully credited field**. The one-way sufficient test \(N_b=o(\sqrt T)\) alone would give no such refutation. No R287 qualification, upper energy hypothesis, or change of threshold is needed. The implication stops at the credited first tail. [R311 part (a)](gpt-one-sided-cold-energy-reduction-311.md), [D2 identity](native-claude-audit-218.md), and [independent R311 review](native-claude-review-one-sided-cold-energy-reduction-311.md)

## 3. Odd-displacement autocorrelation - confirmed

Use a generator of \(H_p\) and let \(k\) index \(u\). Multiplication by \(-1\) sends \(k\) to \(k+n/2\). For the real receiver, \(c(d)=\sum_i f_i f_{i+d}\) has unnormalized Fourier transform \(nP(k)\), by expanding the squared modulus. Multiplication by \(\mathbf1_{d\ {\rm odd}}=(1-(-1)^d)/2\) therefore gives

\[
 A(k):=\sum_{d\ {\rm odd}}c(d)e^{-2\pi ikd/n}
 =\tfrac n2\{P(k)-P(k+n/2)\},\qquad
 I_2=\tfrac1n\sum_k\min(|A(k)|,2E).
\]

This includes the two exceptional modes, which exchange with each other. The identity holds for every real row of even length. Its specialization to a prime orbit enters through \(f\).

## 4. Checker, saved rows and decision scale - confirmed

I ran the following from the repository root. The checker and byte comparison exited zero for all 48 rows. The saved JSONL SHA-256 is `7f60aca67496c1249337b4d050cfa95c447ba0249a03e8c8715a01fd28b11c16`.

~~~sh
set -o pipefail
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-320-route-review-check.py \
  | cmp - research/paley-320-route-review-check.jsonl
~~~

The checker reflects the zero-start states under reversal and accumulates the two warm positive factors separately over \(a<t<b\). Its real FFT folds the conjugate powers and counts \(k=0,n/2\) separately in \(I_2\). As an independent computation for \(10009\) and \(103^2\), I evolved both orientations explicitly with the R296 endpoint routine and a full complex FFT. I summed physical pairs of opposite parity by displacement before transforming them. Across the 12 resulting rows, the maximum absolute discrepancies from the saved energy and contrast were below \(8.0\cdot10^{-15}\) and \(2.5\cdot10^{-16}\), respectively. Energy and common mass on all 12 rows shared with R315 agreed within \(3.2\cdot10^{-14}\). [Checker](paley-320-route-review-check.py), [R320 rows](paley-320-route-review-check.jsonl), and [R315 rows](paley-315-route-select-check.jsonl)

| Binary64 readings across the three thresholds | Ordinary primes | Reversed squares |
|---|---:|---:|
| Range of \(E/\sqrt T\) | \(0\) to \(0.018706\) | \(1.4611\) to \(1.7701\) |
| Range of \(D/\sqrt T\) | \(0\) to \(2.536\cdot10^{-7}\) | \(0.77625\) to \(0.93949\) |

The ranges are rounded outward. At \(\eta=1/200\) all five ordinary primes have \(D=0\) and \(M/E<0.21\). There is a **nonempty high-branch** ordinary row at \(p=100069,\ \eta=1/50\). It has \(M/E=0.58642\), \(I_2=0\) in binary64, and \(E/\sqrt T\) about \(3.40\cdot10^{-8}\). Small energy alone explains its small deficit. The \(p=100049\) row at the same price also has zero measured contrast. These rows exercise the formula and illustrate why a uniform contrast-ratio lower bound would be a different test. They do not show contrast rescuing a decision-scale prime hinge.

The reversed squares do exercise that scale. Their separation is partly predictable from the prior observable. Item 1 gives \(D\ge[M-15E/32]_+\), and all nine have \(M/E>0.97\). Once the common mass and energy are this large, a large deficit is forced. This is a valid finite control with limited independent bearing on the prime mechanism. [R320 rows](paley-320-route-review-check.jsonl)

## 5. Novelty and the five filters - confirmed with correction

On the high branch, item 1 proves the equivalence \(D=o(\sqrt T)\ \Longleftrightarrow\ E=o(\sqrt T)\). The R316 audit also established the equivalence of the two return caps to that conclusion on the ordinary full-receiver high branch. The **global** R320 question makes an extra demand on the low branch. For the algebraic row \(f=\mathbf1_{i\ne0}\), \(E=n-1\), \(P(0)=(n-1)^2/n\) in generator coordinates, and all other powers are \(1/n\). Thus \(M=(n-2)/n\), \(M/E\to0\), and \(I_2/E\le4/n\). Rescaling to \(E=\sqrt T\) leaves both ratios unchanged and gives \(D/\sqrt T\to17/32\). This separates the statements for general rows. It establishes no such separation on actual prime orbits. [R315 audit](gpt-independent-audit-route-select-315.md) and [R316 audit, item 7](gpt-independent-audit-signed-return-316.md)

| Brief filter | Assessment |
|---|---|
| 1. One quantified statement | Pass. The full receiver, threshold, orientation, and order of quantifiers are specified. |
| 2. Four controls | Pass as a screen. The predicted decision statistic tends to zero on ordinary primes, reversed primes and ordinary squares. It has predicted positive limsup on reversed squares at a small fixed price. All four can be measured. |
| 3. General receiver geometry | Pass. Parity labels a displacement. The estimate imposes no support pattern. |
| 4. Payment and refutation | Pass conditionally, by items 1 and 2. The payment is closure of the registered high branch. |
| 5. Exclude retired routes unless there is new input | The observable clears the literal exclusion. It uses neither return cap, the strict-to-soft gap, nor R314 (10). Ranking it as a new way to prove the old branch estimate still requires a separate input. |

The review names a precise conjecture about \(A\). Its description of a lower bound for the clipped mean as the new *input* overstates what is available. Item 3 identifies that mean exactly with the unknown \(I_2\). A positive fraction of frequencies with nonzero contrast alone supplies no lower bound of the required size. The R317 degree estimate concerns cold bulk work, the R318 block estimate concerns marked work, and R319 retains a terminal sign-mask mismatch. None controls the size and spread of odd-displacement correlations after the nonlinear warm price. The formal filters make this a candidate diagnostic. They do not supply the missing estimate. [R317 audit](gpt-independent-audit-bulk-commutator-317.md), [R318 audit](gpt-independent-audit-mark-minus-mean-318.md), and [R319 closeout](round-319-acceptance.json)

## 6. Recommendation to advance this proof assignment - rejected

**Pause after R320.** Retain \(I_2\) as a diagnostic. I would reconsider a proof assignment if someone can derive from the ordinary prime update a quantitative estimate on the physical pair counts of the *priced* receiver when \(E\ge c\sqrt T\), for each fixed \(c>0\), together with control of what clipping discards.

For example, one sufficient input would be an odd shift \(h\) where the dynamics forces a lower bound for \(c(h)\), together with an independently derived upper bound for \(B=n^{-1}\sum_k(|A(k)|-2E)_+\). Fourier inversion gives \(I_2\ge c(h)-B\). If those bounds left \((1/2+\delta)E\) for some fixed \(\delta>0\) on critical high-branch receivers, item 1 would exclude them. A margin of \(1/32\) above \(E/2\), in units of \(E\), on all \(E\ge c\sqrt T\) for each fixed \(c>0\) would suffice for the stated global test. The record supplies neither bound. This illustrates what would change the recommendation without assuming a shift pattern on the receiver. Further small-hinge prime readings alone would leave the same proof obligation. [R319 audit, item 6](gpt-independent-audit-late-positive-increments-319.md)
