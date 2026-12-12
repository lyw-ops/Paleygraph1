# R350 worker report on sampling integer polynomials on Paley masks

## 1. Verdict in brief

- [N] I propose an unmarked sampling problem for signed integer polynomials, with a density-one version of (G) as the goal.
- [P] A failure of fixed gain produces polynomials of vanishing coefficient density with mean absolute value at least $(1-o(1))\sqrt p$ and forbidden rms $o(\sqrt p)$. No condition on any particular coefficient occurs in the sampling problem.
- [P] On a density-one set of primes, power maps give cancellation against every character of the units on every large order. This proves the required sampling for a class defined by the variation of conjugate magnitudes.
- [P] On the same primes, any feasible plus row whose **spectrum** lies in a common number field of degree at most $\exp((\log p)^{0.04}/10)$ has objective $o(\sqrt p)$, with no height or support restriction.
- [N] **Gap.** The high-variation case of sampling remains open. I recommend one conditional test round after audit. No fixed gain or conjecture is proved.

## 2. Literature

[C] A. S. Bandeira, [On the clique number of the Paley Graph](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/), Conjecture 26, and [OP-00041](https://clopen.solutions/OP-00041/) use the complement of the graph induced on the neighbors of one vertex. The latter lists the problem as open. Replacing $\sqrt{p/2}$ by $\sqrt n$ does not change the limit.

[C] Magsino, Mixon and Parshall, [Linear programming bounds for cliques in Paley graphs](https://arxiv.org/pdf/1907.05971), Propositions 2 and 3, distinguish ordinary theta from its entrywise nonnegative strengthening. Their Figure 1 concerns the strengthening. Hanson and Petridis, [Refined estimates concerning sumsets contained in the roots of unity](https://arxiv.org/pdf/1905.09134), Corollary 1.5 (prime Paley clique bound, also discussed in Bandeira's post), bound the clique number, which is a lower bound on ordinary theta of the complement.

[C] Kunisky, [Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs](https://arxiv.org/pdf/2303.16475), Conjecture 1.9 and Theorem 1.18, distinguishes the proposed localized edge behavior from the proved one-anchor case. Even a two-anchor input needs a transfer to ordinary theta. See R324, `research/claude-independent-audit-dispersion-proof-route-324.md`, corrections 2-3 and the paragraph "two inputs are missing". Chen, Hu, Hu, Wang and Yang, [Sharp asymptotics for the Lovasz number of random circulant graphs](https://arxiv.org/abs/2610.22971), abstract, treat independent distance bits and odd orders. Our $n$ is even and the bits are prescribed.

[C] Xi, [Equidistributions of Jacobi sums](https://arxiv.org/pdf/1809.04286), Theorem 1.1, gives uniform angular discrepancy $O(q^{-1/4})$ for one fixed nontrivial character over finite fields. I use it only for rounding. Ford, [The distribution of integers with a divisor in a given interval](https://arxiv.org/pdf/math/0401223), Corollary 2 and Theorem 6, supplies the averaging over primes below. Neither statement contains the sampling estimate. The archive already uses Ford for fixed comparison windows in `research/coset-progression-gap.md`, "Removing the exception on density-one primes".

[N] In searches for the one-localization under both theta conventions, localized spectral and LP bounds, GRH, almost-all-prime and Jacobi-distribution hypotheses, and deterministic sparse trigonometric sampling, I found no proof, disproof or published conditional implication from such a standard hypothesis settling (G) or Conjecture 26, and no result settling the lemma below. This is a search finding. In particular I do not infer a theta bound from a conjecture about clique sizes.

## 3. Diagnosis

[C] I use the R340-R349 ledger entries and corresponding checkpoints, with the four "remaining" fields in `coordination/round-349.json` and the audit corrections governing the report summaries.
[C] R340's overlap estimate was a route to RNC. R341 subsequently proved RNC at primes by two other arguments. R342 B2 controls every amplitude through $1.03\sqrt p$ points. Neither fact bridges the mixed term in R343 Section 7.2.
[C] R343-344 show why the actual mask matters even on the genuine prime sign matrix. A quartic coset can pass the one-sided ratio tests and carry spread near-eigenvectors.
[C] R345-346 treat two lists of about $\sqrt p/2$ modes. The Fourier-diffuse rectangle result leaves peaked lists, and full JR would still address only the core size of S1.
[C] R347 Theorem 4 pays directly, but the mask-free norm bound reaches about $\sqrt p/4$ modes. Its (14) loses a factor $r$ for C24. R348's absolute determinant loses the common bulk factor. R349's rank argument reaches about $p^{4/5}/\pi$ modes **qualitatively**, with the density constant separately caveated by its audit.
[P] Thus the shared issue is uniformity against a choice made after seeing the mask. A small exceptional set of vectors or one exceptional embedding can determine the optimum. A count of generic modes or a nonzero minor leaves this possibility.
[C] The proposed common assumptions need narrowing. R340 and JR are combinatorial, R341-342 use polynomial methods, and C18 in R332 is a code construction. Only some routes build minus rows. R348 Sections 4.2-4.5 exploit square structure directly.
[C] R349 even averages over primes for the size of a rank class. The recent campaigns still try to control real amplitudes at an individual field, or special lists meant to model them.
[N] I replace that last requirement by a sieve on the orders of **sample points**, then test signed integer coefficients against all conjugates on the surviving orders. No spectral edge is assumed.

## 4. Framework

[P] Write $r=\sqrt p$, $n=(p-1)/2$, $Q=\langle h\rangle$ the nonzero squares, $s(x)=\chi(1-x)$, $D=D_-=\{s=-1\}$ in $Q$, $S=Q\setminus D$, and $\eta_j(h^a)=e^{2\pi ija/n}$.
[P] For $z\in\mathbb Z^n$ put $F_z=\sum_j z_j\eta_j$, $W=|F_z|/r$, $M=\mathbb E_Q W$, $L=(\mathbb E_Q 1_D W^2)^{1/2}$. All expectations are uniform on the indicated finite sets. The zero padding in $L$ matters.
[N] **One open lemma (sampling).** There exist fixed $\delta,c>0$ such that on a relative-density-one set of primes $p=1\bmod4$, eventually
$$
 \|z\|_1\le n,\quad \|z\|_\infty\le r,\quad |\operatorname{supp} z|\le\delta n,\quad M\ge0.95
 \quad\Longrightarrow\quad L\ge c. \tag{1}
$$
[P] On that set the ordinary plus LP [C] and Hoffman near-equality imply concentration of coefficient mass [P]. Xi [C] makes integer rounding sparse with small absolute rms cost [P]. Then (1) [open] excludes near-equality [P, Section 5.1]. This gives one fixed gain there. Conjecture 26 and the exceptional primes remain outside the conclusion.
[P] The prime input sought is sampling of conjugate magnitudes on orders $m\mid n$ well above $r$. These orders cover $n-o(r)$ sample points after the sieve. A fixed fraction of $n$ coefficients is allowed. The reduction uses no shrinking-hole rate.
[P] For filter 13, (1) contains no marked coefficient, Jacobi alignment, positivity, symmetry, exact zeros, prescribed frequency set, pair of lists or overlap count. It controls absolute values with arbitrary phases arising from signed coefficients. The requested lower bound is independent of $\|z\|_2$. It needs neither exact interpolation nor control of a signed Rayleigh quotient on $D_+$.
[N] The search in Section 6 tests polynomials with peaks far below $r$.
[P] Deleting negative coefficients can destroy exact zeros. Section 5.6 gives a mask where the analogous theta gain holds and (1) fails.
[N] The reason to try (1) is that the candidates have arbitrarily small exponential counting rate, and the actual masks have uniform cancellation under the Galois action. Section 5 proves these separately and identifies the cost of combining them. The random calculation is only a benchmark.
[P] The subfield and both quartic cosets violate (1). Neither passes the orbit argument below. The only scalar Jacobi operation is a necessary mass estimate. There is no fixed-complexity witness, uniform compression claim, trace proof, clique extraction, endpoint repair, completion or per-sum separation (R332 Section 3, filters 1-12).

## 5. First step

### 5.1. Discretization without a marked test

[C] By `research/fourier.md`, opening and "Joint distribution on the even modes", the plus row $f$ has $f(1)=1$, support in $S$, $y_j=\widehat f(j)\ge0$, $\sum y_j=n$, and $k(j)=\widehat s(j)/r\in[-1,1]$ with $k(0)=-1/r$. Use the even optimizer. The normalization gives $F_y=nf$.

[P] Every $y_j$ is at most the optimum $y_0$. Indeed a cyclic shift of the spectrum preserves positivity, sum and spatial zero set, and averaging with its reflection restores reality and evenness while retaining the new value at zero. Since $sf=f-\delta_1$ we have
$$
 \sum_j (y_j/n)(1-k(j))=1-(y_0-1)/r. \tag{2}
$$
The contribution at zero alone gives $1-(y_0-1)/r\ge(y_0/n)(1+1/r)$, or $y_0\le r-1$.

[P] Suppose $y_0\ge(1-\epsilon)r$. For fixed $0<u<1$, the mass fraction outside $E=\{k\ge1-u\}$ is at most $(\epsilon+1/r)/u$. By Xi [C, Section 2] and the two lifts per nonzero character, $|E|/n=\arccos(1-u)/\pi+o(1)$, since the two lifts have the same normalized real part. Set $z_j=\lfloor y_j\rfloor$. On $E$ the squared rounding error is at most one per site, and off $E$ it is at most $y_j$ (also a bound for $1_{z_j\ne0}$). Hence
$$
 \max\{|\operatorname{supp}z|,\|y-z\|_2^2\}/n
 \le \arccos(1-u)/\pi+o(1)+(\epsilon+1/r)/u=:B. \tag{3}
$$
[P] Orthogonality gives $\mathbb E_Q |F_{y-z}|^2=\|y-z\|_2^2$. Consequently $L\le\sqrt{B/2}$, and $M\ge|\mathbb E_Q F_z|/r=z_0/r\ge1-\epsilon-1/r$. Both coefficient budgets hold. For (1) take $b_0=\min(\delta,c^2,0.01)$, $u$ small enough for the arc fraction to be below $b_0/4$, then $\epsilon=u b_0/4$. Eventually $B<b_0$, a contradiction. This proves $\theta_+<(1-\epsilon)r$ on the asserted prime set. Along any near-equality sequence the limsup in (3) is bounded by every such arc fraction, hence is zero.

[P] The reduction does not require the rounded polynomial to have any exact zero. The loss allowed in (1) is of order $r$ in rms units even though the coefficients are integers. This is the scale a statement about exact algebraic zeros must reach.

### 5.2. Separating orders for almost all primes

[P] Put $b=(\log p)^{0.04}$, $R=\exp b$. There is a relative-density-one set $\mathcal P$ of eligible primes on which
$$
 \tau(n)\le\log^3 p,\qquad m\mid n\ \Longrightarrow\
 m<r/R\ \text{or}\ m>rR. \tag{4}
$$
Here $\tau$ counts divisors. The low orders in (4) account for at most $\tau(n)r/R=o(r)$ points of $Q$.

[P] Proof. The sum of $\tau(j)$ up to $X$ is at most $X(1+\log X)$ by counting multiples, so on $X/2<p\le X$ the divisor-count exceptions are $O(X/\log^2 X)$. If (4) fails for a divisor, the smaller of that divisor and its complement **in $p-1$** belongs to $[c_0\sqrt X/\exp((\log X)^{0.04}),\sqrt X]$ for an absolute $c_0>0$. Cover this range by $O(1+(\log X)^{0.04})$ intervals $(y,2y]$ with $y\le\sqrt X$ and $\log y\asymp\log X$.

[C] Ford, Corollary 2 and Theorem 6 linked in Section 2, with shift $-1$, give for each interval
$$
 H(X,y,2y;P_{-1})\ll H(X,y,2y)/\log X
 \ll \frac{X}{(\log X)^{1+\gamma}(\log\log X)^{3/2}},
 \quad \gamma=1-(1+\log\log2)/\log2>0.08.
$$
Here $H$ counts integers with a divisor in the interval, with $P_{-1}$ restricting to shifted primes. The long-interval branch applies since $y>(\log y)^{2/3}$, and $\min(y,X/y)=y$. An endpoint shift by one in the prime range costs at most one.

[P] Thus the exclusions are $o(X/\log X)$ per dyadic block. Sum the bounds down to $\sqrt X$ and count smaller integers trivially. The prime number theorem for the fixed class $1\bmod4$ [C, also used in R349 Section 3.3] gives the claimed relative density. The point count follows from $\varphi(m)\le m$. In particular, for every polynomial with $\|z\|_1\le n$, low orders contribute at most $\tau(n)/R$ to $M$, since $W\le n/r$.

### 5.3. Cancellation on the units of every high order

[P] For $m\mid n$, let $x_m=h^{n/m}$, $U_m=(\mathbb Z/m)^\times$, $s_m(a)=\chi(1-x_m^a)$. Fourier analysis on $U_m$ uses **multiplication of exponents**. Write $\widehat v(\psi)=\mathbb E_{a\in U_m}v(a)\overline{\psi(a)}$. For $p\in\mathcal P$ sufficiently large and every $m>rR$,
$$
 \max_{\psi\in\widehat U_m}|\widehat s_m(\psi)|\le R^{-1/5}. \tag{5}
$$
This includes the principal character. The bound works even with a factor $e^{2\pi ija/m}$ inside the transform, for any $j$.

[P] Proof. Use the set $\mathcal A$ of integers $1\le l\le H=\lfloor R^{1/2}\rfloor$ coprime to $m$. Inclusion-exclusion gives $A=|\mathcal A|\ge H\varphi(m)/m-\tau(m)$. Since $m/\varphi(m)\le 2^{\omega(m)}\le\tau(m)$, $A\ge H/(2\log^3 p)$ eventually. For $v(a)=s_m(a)e^{2\pi ija/m}$ substitute $a\mapsto la$ in $\widehat v(\psi)$, average, then use Cauchy-Schwarz to obtain
$$
 |\widehat v(\psi)|^2\le
 \mathbb E_{U_m}\left|A^{-1}\sum_{l\in\mathcal A}\overline{\psi(l)}v(la)\right|^2.
$$
The diagonal contributes at most $1/A$. For $l\ne k$ the off-diagonal numerator is a sum over elements $x$ of exact order $m$ of
$$
 \chi((1-x^l)(1-x^k))\,\eta_{j(l-k)}(x).
$$
Expand exact order as $\sum_{d\mid m}\mu(m/d)1_{x^d=1}$, where $\mu$ is the Mobius function. Extend the twist to the full multiplicative group and expand each subgroup indicator as the average of characters trivial on it. Each complete sum is bounded by $(2H+2)r$.

[P] Indeed with a generator $\rho$ of the full character group the summand on nonzero $x$ is $\rho(x^t((1-x^l)(1-x^k))^{(p-1)/2})$ for some $0\le t<p-1$. A primitive root of unity of order $\max(l,k)$ over the algebraic closure has multiplicity exactly $(p-1)/2$ in this polynomial since $l,k<p$ are distinct. It is not a constant times a $(p-1)$-st power. There are at most $1+l+k$ distinct roots. Apply [C] the multiplicative Weil bound (Lidl and Niederreiter, *Finite Fields*, 2nd ed., Theorem 5.41, or [Theorem 3.7 here](https://people.cs.uchicago.edu/~laci/papers/span1.pdf)), allowing one term for zero. Thus
$$
 |\widehat v(\psi)|^2\le 1/A+
 (2H+2)r\,\tau(m)/\varphi(m)\ll R^{-1/2}\log^6 p.
$$
[P] Taking square roots gives (5). More locally, taking $H=\lfloor\sqrt{m/r}\rfloor$ in the same argument gives $O(\log^3 p\,(r/m)^{1/4})$ on these high orders. In particular this is $p^{-1/8+o(1)}$ at $m=n$. The use of (4) is simultaneous over orders, including those just above the missing interval.

### 5.4. What this pays for real and algebraic spectra

[P] **Exact theorem.** Suppose the Fourier values $y_j$ of any feasible plus row all belong to a single number field $K$ of degree $\le R^{1/10}$ over $\mathbb Q$. For large $p\in\mathcal P$ the objective is at most $\tau(n)r/R=o(r)$.

[P] Proof. The Galois group of $K(\zeta_m)/K$ acts on the primitive roots through a subgroup $V\le U_m$ of index at most $[K:\mathbb Q]$. Indeed the extension is a splitting field and its degree is at least $\varphi(m)/[K:\mathbb Q]$ by the tower formula and [C] cyclotomic irreducibility ([K. Conrad, Cyclotomic extensions, Section 3](https://kconrad.math.uconn.edu/math5211s13/handouts/cyclotomic.pdf)). The mean of $s_m$ on any coset of $V$ is bounded in modulus by $[U_m:V]R^{-1/5}$ by expanding the coset indicator in the characters trivial on $V$. Thus each such coset on every high order meets $D$. At that point $F_y=0$, so applying the automorphisms gives zero throughout the coset. Only the low orders survive. Now $|F_y|\le n$ and $y_0=\mathbb E_Q F_y$. Apply (4).

[P] In particular an unrestricted optimal spectrum cannot be in such a field on these primes. The row $f=\delta_1+2\,1_{D_+}/(r+1)$ is feasible by $|\widehat s|\le r$ and $2\,1_{D_+}=1+s-\delta_1$, with objective $1+(n-2)/(r+1)\sim r/2$. A rational **spatial** row need not have a rational spectrum.

[P] **Quantitative theorem.** Put $W_m(a)=W(x_m^a)$, $w_m=\mathbb E_{U_m}W_m$, and $B_m=\sum_\psi|\widehat W_m(\psi)|$. For every real or complex coefficient vector with $\|z\|_1\le n$,
$$
 L\ \ge\ \mathbb E_Q 1_D W
 \ \ge\ \frac1{2n}\sum_{m>rR,\ m\mid n}
 \varphi(m)\,[w_m-R^{-1/5}B_m]_+. \tag{6}
$$
[P] The first inequality is Cauchy-Schwarz, and on high orders $2\,1_D=1-s_m$. Use Fourier inversion, (5) and nonnegativity order by order. In particular if orders with $B_m\le R^{1/10}w_m$ supply at least $0.1$ of the **absolute** normalized mean (sum of $\varphi(m)w_m/n$), then $L\ge0.04$ eventually. This covers, for instance, magnitudes constant on cosets of any subgroup of index at most $R^{1/10}$ on those orders, since each Fourier coefficient has modulus at most $w_m$. It also covers magnitude profiles with at most that many unit characters, without an invariance requirement.

[P] This estimate has no additive support cutoff. For example, for fixed $d\mid n$ large, take $z_0=\lfloor r\rfloor$ and $z_j=1$ on the other multiples of $d$, zero elsewhere. The magnitude is constant on each order by invariance under units. Its support has size $n/d$, its mean is at least $\lfloor r\rfloor/r$, and it satisfies both budgets eventually. For fixed $d$ these primes have positive relative density by the prime number theorem in progressions applied to $1\bmod 4d$. One may take $d>1/\delta$.

[P] **Unrestricted integer floor.** Even in the remaining class, under the budgets and $M\ge0.95$, one has
$$
 L\ge p^{-7/4} R^{\,1/3} \qquad(p\in\mathcal P\ \text{sufficiently large}). \tag{7}
$$
[P] At least one high order has nonzero values, by (4). All its values are conjugates of a nonzero algebraic integer, counted with multiplicity. Their product has modulus at least one. Write $a$ for the number in $D$, $d'$ for the number outside it. By (5), $a\ge\varphi(m)/3$ and $d'/a=1+O(R^{-1/5})$. Since $|F_z|\le n$, the geometric mean on the sampled points is at least $n^{-d'/a}\ge(1-o(1))/n$. The rms there dominates this. Hence
$$
 L\ge(1-o(1))\sqrt{a/n}/(rn),\qquad a\ge rR/(3\log^3 p),
$$
which gives (7). This lower bound tends to zero. Exact zero propagation and (7) do not survive the error in (3) at a useful scale.

### 5.5. Quantifying the exceptional choice and the remaining gap

[P] For $V=\min(W,10)$, $u$ uniform in $U_n$, and **each** fixed $z$, one has on $\mathcal P$
$$
 \left\|\mathbb E_{x\in Q} s(x^u)V(x)\right\|_{L^2(u)}
 \ll p^{-1/8}\log^6 p. \tag{8}
$$
[P] Reduction $U_n\to U_m$ is onto, by lifting separately at each prime power. On order $m$ the correlation is a multiplicative convolution up to inversion, so its rms over $u$ is at most $\max_\psi|\widehat s_m(\psi)|\,\|V_m\|_2$ by Parseval with probability measure. Bound $\|V_m\|_2$ by 10. Low orders cost at most $10\tau(n)r/(Rn)$. For high orders sum the local version of (5) with weights $\varphi(m)/n$. The result is at most a constant times
$$
 \frac{\log^3 p\,r^{1/4}}n\sum_{m\mid n}m^{3/4}
 \le \log^6 p\,(r/n)^{1/4}.
$$
[P] If $\mathbb E_Q V\ge1/2$, then $\mathbb E_Q 1_D(x^u)V(x)<0.1$ requires the correlation to exceed $0.3-10/n$ by the identity $2\,1_D=1-s-\delta_1$. By (8) the exceptional fraction is $O(p^{-1/4}\log^{12}p)$. This is a density-scale conclusion for each fixed polynomial, including any support and any signs.

[P] Here is a benchmark at **fixed** coefficient density $\delta=10^{-6}$. For a random mask which includes each inversion pair (singletons allowed) independently with probability $1/2$, except for $1$ which is omitted, with probability tending to one **simultaneously** for all the integer vectors in (1) with $\mathbb E_Q V\ge1/2$, the sample mean of $V$ padded by zeros is at least $0.1$.

[P] Proof. For exactly $k>0$ nonzero integer sites there are at most $\binom nk^2 2^k$ choices by choosing support, signs and the positive parts of total at most $n$ (partial sums). The logarithm of the total number is at most
$$
 n\delta\log(2e^2/\delta^2)+O(\log n)<0.00004 n
$$
eventually, using $\binom nk\le(en/k)^k$ and monotonicity of the exponent. For a fixed vector the unnormalized sample has mean at least $n/4-5$. Each centered block is a fair sign times $a_i/2$, where $a_i$ is the sum of $V$ on the block. Thus $\sum a_i^2\le200n$ by Cauchy-Schwarz on blocks of size at most two. The centered exponential moment at $t$ is at most $\exp(t^2\sum a_i^2/8)$ by the power series bound $\cosh v\le e^{v^2/2}$. Optimizing Markov's inequality gives a lower-tail bound $\exp(-2(0.14n)^2/(200n))$ for large $n$. The union bound proves the assertion.

[P] For the genuine mask, changing $u$ just permutes coefficients in the candidate class (substitution by the inverse unit). If one bad vector exists, for **every** $u$ some vector is bad. The estimate (8) bounds the maximum of individual exceptional probabilities, whereas the probability of the union must be less than one. A union bound using (8) loses even for a list of $p$ candidates. A nonempty event on $U_n$ already has probability at least $1/\varphi(n)$, so asking for exponentially small positive tails from that sample space would miss the issue.

[P] **The angular restriction is substantial even after clipping.** Fix any integer $d>2/\delta$, $d\ge 3$, and take primes in $\mathcal P$ with $d\mid n$. Put $t=\lfloor r\rfloor$, set $z_0=z_1=t$, and add $d-1$ at every nonzero multiple of $d$. The cost $2t+(d-1)(n/d-1)$ is eventually below $n$, the support is $n/d+1$, and $M\ge t/r$. Except on the subgroup of order $d$, $F_z=t-d+1+t\eta_1$, so $V=W$ there. Its mean on the complement, padded by zeros, is at least $(t-d+1)/r-O(d/r)$ by summing this formula before taking absolute values. Thus the clipped hypothesis holds.

[P] On every high order write $e_m(a)=e^{2\pi ia/m}$. There $W_m^2$ is a constant plus $t(t-d+1)(e_m+\overline e_m)/r^2$. The Fourier one-norm of $e_m+\overline e_m$ on $U_m$ is $\gg\varphi(m)/\sqrt m$. Indeed for a unit character extended by zero to nonunits the unnormalized cyclic transform has constant modulus at unit frequencies by substitution, so Parseval bounds each such value by $\sqrt m$. Hence each normalized unit-character coefficient of the sum is bounded by $2\sqrt m/\varphi(m)$. Its mean square is $2+2\Re\mathbb E_{U_m}e_m^2=2+o(1)$ by inclusion-exclusion (only subgroup orders dividing 2 contribute to the unnormalized sum, at most 3 in absolute value). Divide the sum of squared coefficients by their maximum. By the triangle inequality and the convolution formula this yields
$$
 B_m^2\ge\sum_\psi|\widehat{W_m^2}(\psi)|\gg\varphi(m)/\sqrt m.
$$
[P] Therefore $B_m>R^{1/10}w_m$ on every high order, using $w_m\le2$ and (4). This example only shows the loss in the angular estimate. Indeed on $D$ away from the subgroup the mean square padded by zeros is $1+o(1)$, by the two-term formula, $|D|=n/2$, and $|\sum_D\eta_1|\le (1+r)/2$ from $2\,1_D=1-s-\delta_1$.

[P] **Exact failing inequality.** Define $\mathcal H(z)$ to consist of high orders with $B_m>R^{1/10}w_m$. Write $\mathbb E_m$ for the average on $U_m$. In view of (4) and (6), a sufficient remaining bound, for all vectors of (1) with $\sum_{m\in\mathcal H(z)}\varphi(m)w_m/n\ge0.8$, is
$$
 \frac1{2n}\sum_{m\in\mathcal H(z)}\varphi(m)
 \left(\mathbb E_m W_m^2-\sum_{\psi\in\widehat U_m}
 \widehat s_m(\psi)\overline{\widehat{W_m^2}(\psi)}\right)
 \ \ge\ c_1^2 \quad\text{for some fixed }c_1>0. \tag{9}
$$
[P] This is precisely the contribution to $L^2$ on these orders. If they supply less than $0.8$, the other high orders supply at least $0.1$ eventually. Estimate (5) alone costs the entire Fourier one-norm of $W_m^2$ in (9). For example a function supported on a single unit has one-norm $\varphi(m)$ times its mean. There is no assertion that this extremal function comes from the test class. The clipped case also leaves the possibility that most of $M$ is above the clip.

[N] **Gap.** I have no bound on that signed sum at the required scale for the adaptively chosen profiles. Equation (9) locates the missing part of (1), without claiming that writing a Fourier expansion resolves it. Even proving the clipped case uniformly would leave the high-amplitude case.

### 5.6. Controls and scope

[P] At $q=r^2$ replace $p$ by $q$ in the parameters. Let $Z=\mathbb F_r^\times$ and $z=(r-1)1_{Z^\perp}$. Then $\|z\|_1=n$, the support has size $(r+1)/2$, and $F_z=n1_Z$ by orthogonality. Since $Z\subset S$, $M=(r-1)/r$ and $L=0$. The unrounded integer vector itself violates (1). It lies in the large-amplitude case lost by clipping. The divisor $r-1$ violates (4), and the order $r-1$ has no sample. In particular even the degree-one assertion of Section 5.4 would fail there. Equations (2)-(3) and the random calculation give no contradiction.

[P] On a quartic coset sample in $Q$ the order-two character $\eta_{n/2}$ has a constant value $\sigma=\pm1$. Take $F_z=\lfloor r\rfloor(1-\sigma\eta_{n/2})$. This has two integer coefficients, meets both budgets eventually, $M=\lfloor r\rfloor/r$, and $L=0$. This works for either coset, any square dilate, and deletion of sample points. Adding a bounded number of samples costs $O(n^{-1/2})$ in $L$. Every unit of the even order $n$ preserves parity of exponents, and the sample is constant on each primitive order. Thus the analogue of (5) fails already for the principal character at order $n$. In (8) the displayed polynomial gives a correlation of absolute value $1-o(1)$ for every unit, taking the substitute sign to be zero at the identity. For the even sample with the identity omitted, the permitted spatial support is the identity and the odd exponents. Any feasible plus row on this modified support has $\widehat f(0)+\widehat f(n/2)=2$, hence objective at most two. This proves a separation between (1) and the theta conclusion for masks in general.

[P] Likewise an interval of allowed exponents containing a fixed neighborhood of zero on the circle admits a nonzero triangular bump there. For detail, take a fixed $0<a<1/4$ with $[-a,a]$ allowed in circle coordinates and convolve the interval indicator of $[-a/2,a/2]$ with itself on the circle. Its Fourier coefficients are nonnegative and summable (constant $a^2$, others $\sin^2(\pi ja)/(\pi j)^2$). Divide by $a^2$ to give integral one. Its coefficients are still nonnegative, summable, and at most one by the integral. Truncate to $|j|\le\lfloor\sqrt r\rfloor$, multiply coefficients by $r$, and round down. The normalized uniform error is $O(1/\sqrt r)$ by the tail sum and the number of roundings. Thus $M\to1$, $L\to0$ and the budgets hold since the coefficient sum is $O(r)$. Order counting alone does not give (1).

## 6. Numerics

[N] Command from the repository root, Python environment `.venv`, NumPy 2.3.5. Elapsed 11.8815755 seconds by the monotonic timer after imports.

```sh
env OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-350-worker-search.py
```

[N] Seed 350, 16 real Gaussian starts per cell, 100 iterations of spatial shrinkage, an outward step for mean absolute value, and retention of the largest coefficients in modulus. Round every fifth iteration after rescaling to $M=1.06$ before rounding. All 320 tested iterates per cell passed the budgets and $M\ge0.95$. These are correlated candidates. Shown are the smallest observed $L$ at each additive support cap, rounded to six decimals.

| $p$ | $\lfloor0.02n\rfloor$ | $\lfloor0.08n\rfloor$ | $\lfloor0.20n\rfloor$ |
|---:|---:|---:|---:|
| 1009 | 0.654371 | 0.437534 | 0.268731 |
| 4001 | 0.620743 | 0.446714 | 0.268265 |
| 10009 | 0.626058 | 0.441955 | 0.279129 |
| 32009 | 0.631953 | 0.447791 | 0.282447 |

[N] For example the last cell's selected vector has $M=1.064728$, $\|z\|_1/n=0.770557$, $\|z\|_\infty/r=0.061483$. The search gives only upper bounds up to floating error on finite minima. It neither tests the asymptotic sieve cutoffs nor excludes small values hidden from this search.

## 7. Campaign plan and stop rule

1. [N] Budget one initial round and at most two further rounds conditional on success and authorization. First attack the clipped test in Section 5.5 for the genuine mask, exploiting the common coefficient vector across orders in the unit-character correlations.
2. [N] Continue only if that round proves $L\ge c>0$ for some fixed $\delta>0$ on density-one primes uniformly in the class of (1) with $\mathbb E_Q\min(W,10)\ge1/2$. A refutation or an inconclusive result stops the campaign.
3. [P] The test reaches fixed positive density even outside the class controlled by (6), as shown in Section 5.5. Neither the floor (7), the per-vector (8), nor angular sparsity covers arbitrary clipped profiles. The square packet does not refute this test. The quartic example does for substitute masks.
4. [N] Only on success spend up to two rounds on the other branch, where $\mathbb E_Q(W-10)_+>0.45$, using the common integral coefficients to compare the large conjugates over different orders. Stop at the budget or a counterexample. No gain is credited for an average over rotations alone.

## 8. Inputs and gaps

- [C] The graph convention and Fourier identities are those in `site/problem-26.md`, `research/fourier.md` and Magsino et al., Proposition 2. The square construction is also in `research/square-order-control.md`, first two sections. No prior agent result on a conditional route is required for the new implication.
- [C] For the diagnosis use `research/claude-scale-barrier-343.md` Sections 4.6 and 7, R347 report Sections 4.4-4.6 and Claude audit Sections 3-4, R348 report Section 6 and GPT audit Sections 8-9, R349 report Theorems 3-4 and Claude audit Sections 8-9, with the checkpoints cited in Section 3. The historical R349 checkpoint precedes the corrected coordinator proposal. These records are agent assessments.
- [C] External mathematical inputs are Xi Theorem 1.1, Ford Corollary 2 and Theorem 6, the prime number theorem in fixed progressions (for instance the fixed-modulus case of [Lemma 3.4](https://arxiv.org/pdf/1210.3880#page=7)), the multiplicative Weil bound and cyclotomic irreducibility as cited at their uses. The density estimate of R349 is unused.
- [P] Equations (3)-(8) and the controlled cases above are proved here using those inputs. They do not reduce a recorded obligation in any of the four old routes.
- [N] The gap to density-one (G) is (1), sufficient remaining estimate (9). Neither uniformity in the clipped test nor the large-amplitude estimate follows from the proof. Nothing gives (G) on the omitted primes or the sharp constant on either side.

## Verdict

[P] The orbit argument excludes low-degree spectra and proves quantitative sampling when enough absolute mass has controlled variation under power maps. The rounding argument identifies a fixed-scale integer sampling theorem that would suffice for a density-one gain.
[N] The uniform sampling theorem is open. I recommend the single clipped test after independent audit, with the stop rule above. This worker report is not an acceptance or certification.
