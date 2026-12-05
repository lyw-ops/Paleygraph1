# A central positive-frequency bound from square and cube products

Use the original genuine prime Paley kernel and the actual warm endpoint depth \(v\ge0\) on an order-\(e\) grid, with the original signed probes and complete pooled price. This draft proves an arithmetic frequency bound on quotients of order divisible by six and applies it to a two-sided depth profile. It awaits independent review. [Physical endpoint reduction](round-296-warm-bank-sparse-negative-endpoints.md) · [Previous two-sided cyclic control](round-296-warm-bank-one-sided-depth-leakage.md#two-sided-tightness-alone-permits-exact-spectral-cancellation)

## Nine frequencies in a short central band have positive product

Let \(6\mid q\mid (p-1)/2\), let \(\zeta\) be any genuine generator of the subgroup of order \(q\), and put \(c=q/6\), \(s(k)=\chi_p(1-\zeta^k)\) on \(\mathbb Z/q\). For \(d\in\{2,3\}\), the product identity is
\[
 \prod_{j=0}^{d-1}s(w+jq/d)=s(dw).
\]
It follows by factoring \(1-(\zeta^w)^d\) over the genuine \(d\)-th roots of unity. The square and cube relations at \(w=u+c,3u+c\), and the square relation at \(w=6u+2c\), together give
\[
 \prod_{(a,b)\in\mathcal F} s(au+bc)=1,\qquad
 \mathcal F=\{(1,4),(2,2),(1,3),(1,5),(3,4),(3,5),(9,3),(6,5),(12,4)\}.       \tag{1}
\]
Here all nine factors are counted with multiplicity. In the five identities the four repeated arguments are \(u+c,3u+c,3u+3c,6u+2c\). The claim holds whenever the nine final and the four repeated arguments are nonzero modulo \(q\), so every applicable relation has factors in \(\{-1,1\}\). The odd product in (1) forces at least one positive sign.

At \(t=u/q=3/8\), the nine distances of \(at+b/6\) to the integers are, in the order above,
\[
 \tfrac1{24}(1,2,3,5,5,1,3,2,4).
\]
All four repeated arguments are also separated from zero there. Write \(|k|_q\) for circular distance to zero in index units. For any fixed \(R>5/24\), take \(\Delta=\min(R-5/24,1/48)\), and suppose \(|u/q-3/8|\le\Delta/12\). Then every factor in (1) satisfies \(0<|au+bc|_q\le Rq\) and every repeated argument remains nonzero. The interval contains at least \(q\Delta/6-1\) integers. A given positive frequency is hit by a listed map at most \(\gcd(a,q)\le a\) times. Since \(\sum_{\mathcal F}a=38\),
\[
 \#\{k:0<|k|_q\le Rq,\ s(k)=1\}\ge \frac{[q\Delta/6-1]_+}{38}.            \tag{2}
\]
The result holds uniformly over genuine generators. The interval here is in the exponent coordinate; the additive interval in the double sum of Chang–Shparlinski is over a separate field variable. [Chang–Shparlinski, *Double Character Sums over Subgroups and Intervals*](https://arxiv.org/abs/1401.6611)

## Use the actual Fourier weights in the endpoint test

Let \(f\) be any real spatial profile on the order-\(q\) grid and \(F(k)=\sum_j f_j e^{2\pi i kj/q}\) its unnormalized transform. Let \(I\) be any set of \(u\) for which the arguments in (1) are nonzero, including the repeated arguments. The same count gives the weighted inequality
\[
 \frac1q\sum_{u\in I}\min_{(a,b)\in\mathcal F}|F(au+bc)|^2
 \le 38\,\|P_+^{(q)}f\|^2.                                             \tag{3}
\]
This test allows additional zeros of \(F\) away from the mandatory frequencies. With \(I\) the interval above, a sufficient condition for a positive lower bound in units of \(N^2\) is that \(|F|\ge\epsilon N\) throughout the same central band, or on all nine arguments for a fixed positive fraction of the sampled \(u\). It is unchanged by translating the physical profile, which changes only Fourier phase.

To transfer to the original order \(e\), use \(q\mid e\), \(d=e/q\), and take \(f\) to be the actual fine-profile class masses summed modulo \(q\), possibly after an original-depth cutoff of counting norm cost \(E\). The positive sample norm on the coarser grid is at most \(\sqrt d(\|P_+^{\rm grid}v\|+E)\) by the original Parseval normalization. Thus for bounded \(d\), (3) excludes the stated lower-band or simultaneous-amplitude condition on true endpoints with \(E=o(N)\), since their known positive-sector norm is \(O(N^{1/4}+\sqrt G)=o(N)\). Applied contrapositively, a critical true depth profile must lose amplitude at one of the nine frequencies for almost every sampled \(u\), in the sense of the normalized mean square of the minimum in (3). The endpoint sign, original probe, and entire price remain the ones in the first gate. [Endpoint defect and exact-order transfer](round-296-warm-bank-sparse-negative-endpoints.md) · [Coarser grid normalization](round-296-warm-bank-few-class-positive-leakage.md#apply-the-bound-to-a-genuine-coarser-grid)

For example, the preceding two-sided Fejér control with width \(L=\lfloor q/4\rfloor\), mass one, and transform \([1-|k|_q/L]_+\) has \(|F(k)|\ge1/24\) on \(|k|_q\le11q/48\) for all sufficiently large \(q\). By (2) it cannot have zero positive-sector energy on genuine grids with growing \(q\) divisible by six. If a true folded endpoint of bounded-index such a grid looks like a fixed positive multiple of \(N\) times this profile up to \(o(N)\) in counting norm, contraction of \(P_+^{(q)}\) gives the same contradiction. This pays no amplitude condition for the other possible physical profiles.

## Square products alone permit a wider all-negative band

For even \(q\) not divisible by three, prescribe the even sign array \(-1\) on \(0<|k|_q<q/3\) and \(+1\) on \(q/3<|k|_q\le q/2\), with zero at zero. It satisfies \(s(k)s(k+q/2)=s(2k)\) whenever \(2k\ne0\). This can be checked for \(0<k/q<1/2\) by splitting at \(1/6,1/4,1/3\) and using inversion for the other half. In this array the same Fejér shape has zero positive-sector norm. The array is a combinatorial control for the square relations, constructed independently of prime Paley symbols. The coverage estimate for six-divisible grids uses the cube relation as well.

## The wider negative band is realized by genuine primes at each fixed even order coprime to three

Fix even \(q\) with \(3\nmid q\). There is a positive-density set of rational primes \(p\equiv1\pmod{4q}\) for which some genuine generator of order \(q\) realizes the entire array above. To construct the Frobenius class, take \(\xi=e^{2\pi i/(4q)}\), \(K=\mathbb Q(\xi)\), and \(\zeta=\xi^4\). For \(1\le k<q\) define the real algebraic integer
\[
 r_k=(1-\zeta^k)\xi^{-q-2k}=-2\sin(\pi k/q).
\]
The two real embeddings used on \(K^+\) are induced by the identity and \(\tau_3:\xi\mapsto\xi^3\). They have values \(r_k=-2\sin(\pi k/q)\) and \(\tau_3(r_k)=2\sin(3\pi k/q)\). Both values are nonzero. Let \(E/\mathbb Q\) be the finite Galois extension formed by adjoining to \(K\) the square roots of the \(r_k\) and of their conjugates. With \(C\) the complex conjugation on \(E\) and \(\widetilde\tau_3\) any lift of \(\tau_3\), set \(h=(\widetilde\tau_3^{-1}C\widetilde\tau_3)C\). Each factor restricts to complex conjugation on the abelian field \(K\), so \(h\) fixes \(K\). On \(\sqrt{r_k}\) it acts by the product of the signs of the two real values. This gives precisely \(-1\) on \(0<|k|_q<q/3\) and \(+1\) elsewhere off the zero frequency.

Chebotarev gives a positive-density set of primes with Frobenius conjugacy class \([h]\). For each such prime choose a prime above it in \(E\) with Frobenius \(h\), discarding the finitely many primes at which the listed radicals cannot be reduced as nonzero values. The induced residue field of \(K\) is \(\mathbb F_p\) because \(h\) fixes \(K\). Reduction gives the same signs for \(\chi_p(r_k)\) by the action on \(\sqrt{r_k}\). Finally \(r_k\) and \(1-\zeta^k\) differ by the square \(\xi^{q+2k}\) in \(K\), since \(q\) is even, and the reduced \(\zeta\) retains order \(q\). Thus this is a genuine Paley symbol with zero positive-sector norm for the prescribed Fejér shape. The construction takes the prime limit at fixed \(q\). It supplies no comparison of \(q\) with \(p^{1/6}\) as \(q\) grows, and it concerns a prescribed depth shape. [Chebotarev density theorem as stated in Lagarias–Odlyzko, equation (1.1)](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko-dyslexic.pdf#page=3)

## Finite replay

The genuine symbols at \(p=12289\) on orders 96, 384 and 1536 verify (1) and give a positive lower bound for the prescribed Fejér energy. On the actual \(p=181\) warm endpoints at illustrative clocks 1 and 17, (3) is nonzero on grids 30 and 90. For example order 30 at clock 17 has positive energy about \(0.140790\) and a witnessed lower bound of \(0.002291\). These are finite geometry checks on the actual orbit; orders 30 and 90 are auxiliary grids in this replay.

The exact integer replay also checks genuine **zero Fejér bands** of width \(\lfloor q/4\rfloor\) at \((p,q)=(33163297,16),(2141202113,32),(14490205841,44)\). In each example \(q=\sqrt T\). These three fixed examples establish that zero bands at the relevant order scale can occur on actual symbols for orders outside the six-divisible branch. Their profiles are prescribed static inputs. The same checker verifies the full sign pattern from the fixed-order construction on five further primes. The general signed first gate and the shape of the qualifying warm endpoints still require proof. [Replay script](round-296-warm-bank-central-positive-frequencies-check.py)
