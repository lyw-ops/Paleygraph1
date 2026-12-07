# R321 independent audit of the literature route review

**Route verdict: confirmed. Rank no question and keep proof assignments paused.** Xi's sum gives an exact formula for a rescaled column of the ordinary Paley operator. The missing estimate concerns two entries of the receiver after the cold endpoint has been charged for its entire interior warm history. None of the three inputs supplies that estimate or a signed payment in R287 (7).

I audited the [frozen candidate](gpt-literature-route-review-321.md) independently. Its SHA-256 matches the inflight record, `acad53a1690c4419200883e5cfc443a2dc7d672529d2a2171da26cac271f5e0c`. I used the [mission](../coordination/missions/round-321/literature-route-review-321.md), the [R320 acceptance](round-320-acceptance.json), its [review](gpt-credited-route-review-320.md) and [independent check](gpt-independent-check-credited-route-review-320.md) as the baseline. The [scan](../coordination/drafts/round-320-literature-scan.md), [scout A](../coordination/drafts/round-320-literature-scout-a.md) and [scout B](../coordination/drafts/round-320-literature-scout-b.md) are subsequent agent notes. The source passages I read directly are identified below.

## 1. Xi and the odd-displacement contrast - corrected on normalization

Let \(p\equiv1\pmod4\) be prime, \(H=(\mathbb F_p^\times)^2\), \(G=\widehat H\), \(n=(p-1)/2\), and \(\phi\) the quadratic character. In the project's counting convention the convolution column is \(k(\psi)=(K\delta_0)(\psi)=n^{-1}\sum_{u\in H}\psi(u)\phi(1-u)\). Each nontrivial even character \(\xi\) factors uniquely as \(\xi(v)=\psi(v^2)\). In Xi's Lemma 2.4 the term at zero vanishes, each square has two preimages, and \(\phi(v^2-1)=\phi(1-v^2)\). Hence
\[
 K_{\rm Xi}(\xi)=\frac{2\xi(2)}{\sqrt p}\sum_{u\in H}\psi(u)\phi(1-u)
 =\frac{2n}{\sqrt p}\,\xi(2)\,k(\psi).
\]
The candidate's displayed character sum and its phase are correct. The factor \(2n/\sqrt p\) is essential when using the actual update matrix. The arcsine variable here is \(\overline{\xi(2)}K_{\rm Xi}(\xi)\), since \(\varepsilon_p=1\). The trivial site is outside Xi's lemma and has \(k(0)=-1/n\) in the project. [Project kernel convention](gpt-review-prime-jacobi-exterior-interface-310.md#two-columns-and-their-mellin-fibers) and [Xi, (1.1), Lemma 2.4 and Theorem 1.4](https://arxiv.org/pdf/2105.15051)

**Moment verdict: confirmed.** Theorems 1.5 and 1.6 estimate character twists of powers at one site. The mixed moment has a possible main term at \(2^k\equiv\pm 2^l m\pmod p\) for twist \(m\). Such twists carry Fourier information about the column. Using them against an orbit-dependent weight would require control of that weight's expansion and of the accumulated errors. For the real credited row \(f\), expanding the unitary Fourier square gives
\[
 A(j)=\sum_{d\ {\rm odd}}\sum_i f_i f_{i+d}e^{-2\pi ijd/n}
     =\tfrac n2\big(P(j)-P(j+n/2)\big),\qquad
 I_2=\tfrac1n\sum_j\min(|A(j)|,2E),
\]
where \(E=\sum_i f_i^2\) and \(P=|\widehat f|^2\). This includes \(j=0,n/2\). Xi gives no estimate for these products with the actual warm credit or for the loss under the cap. His theorems are stated over primes. The argument for pausing needs no extension of those theorems to square fields. [Xi, Theorems 1.5-1.6](https://arxiv.org/pdf/2105.15051) and [R320 independent check, item 3](gpt-independent-check-credited-route-review-320.md)

## 2. Digit split, Frobenius and congruences - confirmed

Alaca and Millar's one-digit set consists of units \(j\bmod(p-1)\) for which the least positive residue of \(j^{-1}\) is below \((p-1)/2\). Negating \(j\) conjugates the ambient character and interchanges the two halves. Disjointness is itself allowed by Theorem 4.2. Excluding the decimation \(-1\) uses a cross-correlation bound and small cases. The authors even treat the decimation \(1+(p-1)/2\), which shifts an odd exponent by \((p-1)/2\) modulo \(p-1\). The two exponents then restrict to the **same** character on \(H\). Theorem 4.3 concerns shifts of decimated full SLCE sequences. On the receiver frequency group \(H\), conjugation of a Fourier phase corresponds to \(u\mapsto u^{-1}\), giving \(P(u^{-1})=P(u)\) for every real row. The R320 comparison translates the generator index by \(n/2\), sending \(1\) to \(-1\) while inversion fixes \(1\). No bound for the difference of these powers follows from the digit split. [Alaca and Millar, Theorems 4.2-4.3 and the intervening discussion](https://arxiv.org/pdf/1809.04010)

Over \(\mathbb F_p\), \(\chi^p=\chi\) follows from \(\chi^{p-1}=1\). Rojas-Leon's Theorem 3 classifies exact Gauss-product identities up to a character twist and a fixed nonzero power on density-one sets along extensions. The paper also gives moment bounds in Proposition 2 and equidistribution for varying fields under bounded exponents and independence in Theorem 4. These results leave open near equality on a thin set carrying a large share of the priced energy. The Frobenius identity being tautological over the prime field supplies no size estimate for that share. [Rojas-Leon, introduction, Proposition 2 and Theorems 3-4](https://arxiv.org/pdf/2207.12439)

I also read Wu and Wang's Theorems 1.1-1.2 and their statement of Gross-Koblitz, and Hudson and Williams, sections 3-4, in a full-text transcription. The former gives a valuation, a congruence for a scaled determinant of reciprocal Jacobi sums, and determinant evaluations. The latter uses ideal factorization and congruences for binomial coefficients. Even conjugate Jacobi sums with different valuations at a chosen prime ideal have equal complex modulus. An Archimedean estimate for a clipped product of priced hinges requires a further argument in the chosen embedding. Neither paper gives one. [Wu and Wang](https://arxiv.org/pdf/2409.13307) and [Hudson and Williams, especially (3.12)](https://www.academia.edu/127294571/Binomial_coefficients_and_Jacobi_sums)

## 3. Random circulant restricted isometry - confirmed

Bandeira et al.'s deterministic circulant LP requires its feasible vector to have Fourier coefficients zero on the selected edge rows. Lemma 8 obtains restricted isometry with high probability for uniformly sampled and rescaled Fourier rows. The proof couples the random undirected edge mask to a random row subset. Lemma 9 is deterministic *given* restricted isometry and gives \(\|v\|_2\le C\|v\|_1/\sqrt{k}\) for \(v\) in the nullspace. The Paley mask is prescribed by the field, and the nonlinear credit and final positive part impose no demonstrated edge-row zeros on \(f\). These are two independent missing hypotheses. The conclusion concerns transfer of this proof. Whether a deterministic row estimate can be proved separately remains open here. The dual vector suggested in section IV would bound the LP objective upon verification of feasibility and value. Paying the credited tail would additionally require an inequality between that certificate and the time-\(4T\) receiver. [Bandeira et al., (3), proof of Lemma 5, Lemmas 8-9 and section IV](https://arxiv.org/pdf/2502.16227)

## 4. Typical and exceptional sites, point mass and controls - confirmed

A set of relative size \(O(1/r)\) in a square field of order \(r^2\) contributes \(O(1/r)\) to a uniformly averaged bounded test of a kernel value. Its share of \(\sum_i f_i^2\) can still be one for a general row. A typical/exceptional decomposition of \(c(d)\) must also account for pairs with just one exceptional endpoint. Neither counting exceptional characters nor excluding one exact comb controls those weighted pairs. Even an estimate of the unclipped transform would have to account for \(n^{-1}\sum_j(|A(j)|-2E)_+\).

For an exact algebraic check take \(f=T^{1/4}\delta_{n/2}\). This site is off the mark and the row is invariant under reflection. It has \(E=\sqrt T\), \(P(j)=E/n\) for every \(j\), \(M=(1-2/n)E\), and \(c(d)=0\) for every odd \(d\). Thus \(I_2=0\) and \(D=17E/32\). Perfectly uniform spectral power is compatible with maximal deficit. This example tests a proposed inference about general rows only. Its realization by a priced prime orbit is unproved.

**Finite check.** I recomputed \(D/\sqrt T=[17E/32-I_2]_+/\sqrt T\) and \(M/E\) from the R320 JSONL, whose SHA-256 matches the acceptance. This is arithmetic on archived binary64 rows. I did not evolve new orbits. The prime order is \(10009,10037,100049,100069,1032193\), and the square order is \(103^2,317^2,1009^2\). The table uses \(\eta=1/200\) and each orientation's own bank. [Archived rows](paley-320-route-review-check.jsonl) and [bank construction](paley-320-route-review-check.py)

| Field and orientation | Existing R320 prediction for \(D/\sqrt T\) | Recomputed readings |
|---|---|---|
| Ordinary prime | Decay at every fixed price | 0, 0, 0, 0, 0 |
| Reversed square | Positive limsup at a small fixed price | 0.83631, 0.88996, 0.92300 |
| Reversed prime | Decay at every fixed price | 0, 0, 0, 0, 0 |
| Ordinary square | Decay at every fixed price | 0.00003185, 0, 0 |

At this price every ordinary prime has \(M/E<0.207\). At \(p=100069\) and \(\eta=1/50\) the ordinary row has \(M/E=0.586423\), measured \(I_2=0\), and \(E/\sqrt T=3.39948\cdot10^{-8}\). The [archived physical control](../coordination/drafts/round-296-square-order-control.jsonl) records comb energy shares of 0.999959, 0.999988 and 1.000000 (rounded) for the three reversed squares at \(1/200\). Their off-mark comb indices are multiples of \(r-1\), hence even. This verifies the candidate's concentration statement at the sampled sizes. The four limits in the table remain predictions for the old diagnostic.

## 5. Route judgment - confirmed

I find no new decidable question supported by these inputs that meets the [R296 convergence rules](../coordination/drafts/round-296-convergence-rules.md). On the original ordinary prime orbit, fix any \(\eta>0\), use the unit mark and zero start for both orbits, cold bulk floor zero and warm bulk floor \(1/(nT)\), and retain \(|x_a|\) and all warm positive credits at \(a<t<b\), with \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\). For the full off-mark row, Parseval and half-turn pairing give
\[
 M\le\sum_u\min(P(u),P(-u))
 =E-\tfrac12\sum_u|P(u)-P(-u)|\le E-I_2.
\]
Hence on \(M\ge E/2\) one has \(E/32\le D\le17E/32\). **Conditionally**, proving \(D=o(\sqrt T)\) would close that branch, and on the branch this is equivalent to \(E=o(\sqrt T)\). Conversely, a cofinal ordinary-prime sequence with \(D\ge d\sqrt T\) at fixed \(d,\eta>0\) would refute the credited first tail at that price by R311's same-threshold D2 comparison. None of the inputs bounds the signed crossings and quotient debit after the price in R287 (7), with the qualifying-prime limit taken at fixed cutoff. The four archived controls test an observable already known at R320. Restricting the receiver to a subgroup would lose the original hypotheses. [R311, part (a)](gpt-one-sided-cold-energy-reduction-311.md), [R315 branch](gpt-route-select-315.md) and [R287 (7)](gpt-signed-high-component-crossings-287.md)

**Keep proof assignments paused.** The missing input is a quantitative estimate from the ordinary prime dynamics for the odd-displacement correlations of the fully credited, unrestricted receiver at each fixed \(\eta,c>0\) with \(E\ge c\sqrt T\), strong enough after clipping to exclude \(M\ge E/2\).
