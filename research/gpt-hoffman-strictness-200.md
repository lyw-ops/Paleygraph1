# R200. Strictness of the optimized Hoffman bound on prime Paley neighborhoods

**Theorem.** For every prime $p\equiv1\pmod4$ with $p\ge13$, the ordinary clique-bounding theta of the Paley neighborhood satisfies
$$\theta_+(p)<H_p=\frac{nL}{n/2+L},\qquad n=(p-1)/2,\quad L=-\lambda_{\min}(B).$$
The prime $5$ gives equality. The proof for $p>157^2$ is entirely analytic. The proof below that cutoff includes a finite modular computation. The argument distinguishes primes from every square order, where $\theta_+(r^2)=H_{r^2}=r-1$. The gap estimate below can decay exponentially in $p\log p$. The leading coefficient in ETH Problem 26 remains open.

## Prior results and scope

Magsino, Mixon and Parshall give the local circulant theta LP, including the stronger variant with entrywise nonnegativity. We use the ordinary LP, which allows signed rows. Kunisky's Theorems 1.18–1.19 supply the limiting local spectral edge used in R198 to obtain $H_p/\sqrt p\to1$. R195 §4.2 compares the values numerically. The public Jig #7 submissions include a second-moment upper certificate and the leading ceiling of the ratio bound. Sason gives sufficient conditions for equality in spectral bounds on theta of regular graphs. Complementary slackness itself is standard. The distinction established here is the strict comparison with the *optimized finite* $H_p$ for these neighborhoods. I found no assertion of this comparison in the sources inspected. [Magsino–Mixon–Parshall](https://arxiv.org/abs/1907.05971), [Kunisky](https://arxiv.org/html/2303.16475), [Jig #7](https://jig.so/p/7), [Sason](https://arxiv.org/abs/2301.02820).

The prime-ideal half-interval test for Jacobi sums is classical. It appears, for example, in work on Jacobi sums of hyperelliptic curves. The literature on simple factors of Fermat Jacobians studies related coincidences of CM types. Benoist, Proposition 3.1, compares $J(\bar\alpha,\beta)$ with $J(\alpha,\beta)$ for nonprincipal characters. It does not classify pairs with arbitrary first characters and a shared quadratic second character. We use the elementary reduction underlying the half-interval test and give a direct uniform bound for the collisions we need. No priority claim is made for the arithmetic ingredients. [Jacobi sums, irreducible zeta-polynomials and cryptography](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/800A4343A2955C7D446B69063EB07BFC/S0008439500005786a.pdf/jacobi-sums-irreducible-zeta-polynomials-and-cryptography.pdf), [Aoki](https://archive.mpim-bonn.mpg.de/id/eprint/1240/1/preprint_1989_82.pdf), [Benoist, Proposition 3.1 and §4.3](https://arxiv.org/html/2406.11529v2).

## The precise equality criterion

For an odd prime power $q\equiv1\pmod4$, write $Q=(\mathbb F_q^\times)^2$, $|Q|=n$, $s(x)=\chi(1-x)$ and $D_-=\{x\in Q:s(x)=-1\}$. Write $m=|D_-|=n/2$, and let $B$ denote its circulant adjacency matrix. Its eigenvalue at character $j$ of $Q$ is $b_j=\sum_{x\in D_-}j(x)$, a real number since $D_-$ is inverse-closed. The trivial character has index $0$ and $b_0=m$. Put $M=\{j\ne0:b_j=-L\}$.

Averaging the ordinary theta Gram matrix over translations of $Q$ and normalizing its diagonal to one gives a real even row
$$f(x)=\sum_j w_j j(x),\qquad w_j=w_{-j}\ge0,\qquad \sum_j w_j=1,\qquad f|_{D_-}=0.$$
Conversely these conditions give a normalized feasible matrix. Its objective is $T=nw_0$. The set of weights is compact. Summing the support conditions over $D_-$ gives $\sum_j b_j w_j=0$ and hence the slack identity
$$\frac{m+L}{n}(H_q-T)=\sum_{j\notin\{0\}\cup M}(b_j+L)w_j. \tag{1}$$
Thus **equality holds if and only if** there are such nonnegative, inversion-symmetric weights supported on $\{0\}\cup M$ with $f(x)=0$ for every $x\in D_-$. The equalities force $w_0=L/(m+L)$. This treats all minimum modes, including self-inverse modes, and imposes every localization equation. In particular a nonzero kernel vector of a restriction matrix is only a necessary test until normalization and positivity are verified.

## Uniform multiplicity bound on prime fields

Fix $q=p$ prime, $N=p-1=2n$, a primitive element $g$, and the character $\omega(g)=\zeta_N$. Characters are extended by zero at zero. For $a\ne0,n\pmod N$ put $J_a=J(\omega^a,\chi)$. Its magnitude is $\sqrt p$, since the two characters and their product are nontrivial. The character $j=\omega^a|_Q$ has lifts $a,a+n$. Expanding the indicator of $Q$ and substituting $x\mapsto 1/x$, using $\chi(-1)=1$, gives
$$\sum_{x\in Q}j(x)s(x)=\tfrac12(J_a+J_{a+n})=\operatorname{Re}J_a,\qquad b_j=-\tfrac12(1+\operatorname{Re}J_a). \tag{2}$$
Two points on the circle $|z|=\sqrt p$ with the same real part agree up to conjugation. If two lifts $a,b$ give the same eigenvalue, we may replace $b$ by $-b$ and obtain $J_a=J_b$.

For every unit $t$ modulo $N$, the map $\zeta_N\mapsto g^t$ induces a ring homomorphism $\mathbb Z[\zeta_N]\to\mathbb F_p$, since $g^t$ has order $N$ and $p\nmid N$. For $k=[ta]_N$ with $1\le k<N$ we have $k\ne n$. The reduction of $J_a$ is
$$\sum_{x\in\mathbb F_p}x^k(1-x)^n.$$
The powers in the binomial expansion range from $k$ to $k+n<2N$. The sum over $x$ of a positive power vanishes unless $N$ divides the exponent. For $k>n$ the term of exponent $N$ has nonzero coefficient modulo $p$ since $n<p$. Thus the reduction vanishes exactly for $k<n$. Consequently $J_a=J_b$ implies that $\sin(2\pi ta/N)$ and $\sin(2\pi tb/N)$ have the same sign for **every** unit $t$.

Write $R(h)$ for the average of $e^{2\pi ith/N}$ over these units. For $d=\operatorname{ord}_{\mathbb Z/N}(h)$, the units project uniformly onto the units modulo $d$. The sum of their primitive $d$th roots is $\mu(d)$ by Möbius inversion. Hence $R(h)=\mu(d)/\varphi(d)$, real also at $h=0$. Put $A=2\pi ta/N$ and $C=2\pi tb/N$. The pointwise product $u=\sin A\sin C$ lies in $[0,1]$, so $u\ge u^2$. The elementary cosine product identities give
$$1\le 2R(a-b)-2R(a+b)+R(2a)+R(2b)-\tfrac12 R(2(a-b))-\tfrac12 R(2(a+b)). \tag{3}$$
The absolute coefficients on the right sum to $7$. Some argument in (3) has $|R|\ge1/7$, hence its order is squarefree with totient at most $7$. The possibilities are
$$\mathcal D=\{1,2,3,5,6,7,10,14\},\qquad \sum_{d\in\mathcal D}\varphi(d)=26.$$
Indeed the only candidate prime factors are $2,3,5,7$, and for a squarefree product the totient is the product of their predecessors. Let $E=\{h:\operatorname{ord}(2h)\in\mathcal D\}$. There are at most 26 elements of the cyclic group with order in $\mathcal D$, and multiplication by two has at most two preimages per element, so $|E|\le52$. An element of order in $\mathcal D$ is also in $E$, since $\mathcal D$ is divisor-closed.

For one eigenvalue, take the set of **all** of its lifts. If they all lie in $E$, there are at most 52. Otherwise fix a lift $a\notin E$. By (3) each lift $b$ belongs to $E\cup(a+E)\cup(-a+E)$. The conclusion is invariant under the possible replacement $b\mapsto-b$. The union contains at most 156 elements. Each nontrivial character of $Q$ has exactly two lifts with the same real part in (2). **Every eigenvalue on the nonconstant character space therefore has multiplicity at most 78.** No restriction on the factorization of $n$ was imposed.

## Why bounded multiplicity excludes the Hoffman optimizer

The restriction matrix on $D_-$ has columns $(j(x))_{x\in D_-}$ indexed by $j\in S=\{0\}\cup M$. Its Gram matrix has diagonal $m$ and off-diagonal entries $b_{j-k}$ of absolute value at most $(1+\sqrt p)/2$ by (2). It has full column rank whenever
$$ |M|(1+\sqrt p)<n,\quad\text{equivalently}\quad (2|M|+1)^2<p. \tag{4}$$
Indeed its Hermitian Gram matrix is strictly diagonally dominant with positive diagonal. Full rank contradicts the equality criterion. Since $|M|\le78$, all $p>157^2$ satisfy the strict inequality analytically.

There is also an explicit additive estimate at these orders. For each character $k$, summing $f(x)\overline{k(x)}=0$ over $D_-$ yields $0=\sum_j b_{j-k}w_j\ge mw_k-L(1-w_k)$. Hence $w_k\le L/(m+L)\le2/(\sqrt p+1)$, the last inequality using $L\le(1+\sqrt p)/2$. At least $1-158/(\sqrt p+1)>0$ of the Fourier probability is outside $S$. For $d=[\mathbb Q(\zeta_n)^+:\mathbb Q]=\varphi(n)/2$, each nonzero $b_j+L$ with $j\notin S$ is a positive algebraic integer in this real cyclotomic field. Its conjugates are differences of nonconstant eigenvalues, all of absolute value at most $\sqrt p$ by (2). Its nonzero integer norm therefore yields $b_j+L\ge p^{-(d-1)/2}$. Substituting in (1) gives
$$H_p-\theta_+(p)\ \ge\ \frac{n}{m+L}\left(1-\frac{158}{\sqrt p+1}\right)p^{-(d-1)/2},\qquad p>157^2. \tag{5}$$
The norm estimate is crude. This scale leaves a fixed fractional saving over $\sqrt p$ unresolved.

## Exact finite complement and field controls

At a single prime-field place $\omega(x)\mapsto x$, the sign eigenvalue at $j=\omega^a|_Q$, $1\le a<n$, reduces to
$$\sum_{x\in Q}x^a(1-x)^n = n(-1)^{n-a}\binom na\pmod p.$$
Only the term of exponent $n$ survives. Since $n$ is even, we group $a$ by $(-1)^a\binom na\bmod p$. Equality of complex sign eigenvalues implies equality of these residues. A residue class can contain several distinct eigenvalues, so its cardinality is an **upper bound** for each contained multiplicity. The largest cardinality suffices in (4). Exact modular recurrence gives (4) for 1347 of the 1356 eligible primes through $157^2=24649$.

For the other nine primes, and for the extension-field controls, choose a prime $\ell\equiv1\pmod n$ and a primitive $n$th root $z\bmod\ell$. Enumerate the sign row using the R194 finite field module. Partition $1\le a<n$ by $\sum_{x\in D_-}z^{a\log_{g^2}x}\bmod\ell$, the reduction of $b_a$. For **each** block $F$, test all columns $\{0\}\cup F$ on all minus rows. Full column rank modulo $\ell$ certifies a minor nonzero modulo $\ell$, so its cyclotomic integer determinant is nonzero in characteristic zero. Thus the true minimum fiber, a subset of one block, has independent columns together with $0$. Deficient modular rank alone implies no characteristic-zero equality.

| Orders | Exact outcome |
|---|---|
| $p=13,17,29,37,61,73,149,157$ | Every tested block has full column rank. Together with the sieve and (4) this covers every eligible prime $p>5$. |
| $p=5$ | $Q$ has size 2, $D_+$ is empty and the only normalized supported row is $\delta_1$. Here $B=K_2$ and $\theta_+=H_5=1$. |
| $q=25,49$ | Each field has a deficient block containing the nontrivial annihilator of the subfield subgroup. The exact positive witness is the subfield indicator described below. |
| $q=125$ | With $\ell=311$ and $z=11$, the nonconstant residues split into one singleton and ten blocks of six. Every block with the added constant column has full rank. Hence $\theta_+(125)<H_{125}$. |

For every odd prime power $r$, the indicator of $\mathbb F_r^\times$ in $Q\subset\mathbb F_{r^2}^\times$ is a feasible plus row. Nonzero elements of the subfield are squares in the extension, so its nonidentity support has $\chi(1-x)=1$. Its circulant matrix is a union of all-ones subgroup coset blocks. Its mass is $r-1$, the upper bound $H_{r^2}\le r-1$ of R198. This gives actual equality in both residue classes of $r\bmod4$.

Replay from the repository root with `.venv/bin/python -B research/paley-200-hoffman-check.py`. The script checks the exact finite complement, both square controls and $125$, with assertions for the reported coverage. Its field-arithmetic dependency is `research/paley-194-nsuniv-field.py`. The computation uses no floating-point eigenvalues, theta solver, or tolerance. The purely analytic result above the cutoff is independent of the checker.

## Verdict

**Supported for every prime $p\equiv1\pmod4$ except $5$, the unique equality.** This is strictness against the optimized constant certificate for ordinary theta. Equation (5) supplies an explicit, rapidly decaying lower bound on the additive gap at large primes. Together with R198, these conclusions leave open whether $\limsup\theta_+(p)/\sqrt p<1$, and leave both halves of ETH Problem 26 open. This file is a GPT worker proof for independent review.
