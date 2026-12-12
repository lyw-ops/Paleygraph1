# R349 worker report: sampling the Jacobi hole

## 1. Verdict in brief

- [P] INJ holds for all sufficiently large eligible primes with \(P^+(n)\ge 7\sqrt p\), where \(P^+\) is the largest prime factor. More generally any fixed constant above \(41/6\) works.
- [P] This class has relative lower density at least \((25-\sqrt{17})/38=0.54939\ldots\) among primes \(1\bmod 4\). No exact density is claimed.
- [P] The proof uses the positions of the frequencies. For arbitrary holes the same argument works when \(e\le (P^+(n)-\sqrt p-1)/2\) and the large factor occurs once.
- [P] The rate is a cyclotomic norm bound, at least \(\exp(-1)d^{-e\varphi(n)/2}\) for \(n>2\), with a divisibility improvement below.
- [P] The finite exception \(p=13\) has rank 3 on four rows. It does not refute INJ as quantified.
- [N] The other 1,124 eligible primes through 20,000 have positive numerical minima. **Gap:** I do not resolve INJ for all sufficiently large primes.

## 2. Literature and implications for this rectangle

[C] I use the unnormalized transform in the opening of `research/fourier.md`. In log coordinates both index groups are \(\mathbb Z/n\), \(n=(p-1)/2\), \(r=\sqrt p\), \(d=n/2\), and the matrix has entries \(\exp(2\pi i jx/n)\) with \(j\in E,\ x\in D_-\) (here \(x\) denotes the log). The sign of the exponential does not affect rank. On field elements \(s(x)=\chi(1-x)\), \(D_-=\{x\in Q:s(x)=-1\}\), and \(k=\widehat s/r\). R347 (`research/gpt-route-selection-347.md`), Lemmas 1 and 6, and its Claude audit, Section 4.2, Proposition G, give the hole
\[
 E_t=\{0\}\cup\{j\ne0:k(j)^2\ge1-t^2\},\qquad t=p^{-1/5},
\]
and the equivalence of injectivity, full row rank and positivity of the least eigenvalue of \(A_E=F_{E,D_-}F_{E,D_-}^*/d\). For arbitrary \(E\) use conjugation in Fourier inversion if needed. By R347 (33)-(34), \(e=|E_t|=(1/\pi+o(1))p^{4/5}\).

[N] Search finding: I found no theorem settling this prescribed pair at general orders. The distinctions below matter even when \(e/d\to0\).

- [C] [Tao, Theorem 1.1 and Lemma 1.3](https://arxiv.org/pdf/math/0308286) give support sum at least \(L+1\) for nonzero functions and nonsingularity of every square minor at prime order \(L\). [Meshulam, Theorem 1.2](https://arxiv.org/pdf/math/0312407) gives \(n(u+v-k)/(uv)\) for the other support when the first support has size \(k\) between consecutive divisors \(u,v\) of \(n\), with value \(n/k\) at a divisor. [P] At \(k=e\) this is at most \(n/2\) since \(u\ge2\). The piecewise linear bound decreases, so it cannot force more than \(d\) points using \(k\le e\). An arbitrary rectangle of this shape can fail already by sampling one parity and including two rows differing by \(n/2\).
- [C] [Garcia, Karaali and Katz, Theorems 1.5 and 5.5](https://arxiv.org/pdf/1807.07648) concern additive Fourier analysis on a prime field with \(f(hx)=\gamma(h)f(x)\) for \(h\in H\le\mathbb F_p^\times\). For nonzero \(f\) the support sum is at least \(p+|H|-1\) for nontrivial \(\gamma\), and \(p+1,p+|H|,p+2|H|-1\) for trivial \(\gamma\) according as zero, one or both of \(f(0),\widehat f(0)\) vanish. [P] Inversion symmetry in \(Q\) permits even and odd parts in the log variable, but that variable has composite order. Extension by zero to the field gives no additive spectral support bound of size \(e\).
- [C] [Loukaki, Bull. LMS (2025), Theorem A](https://doi.org/10.1112/blms.70192) gives nonvanishing at \(n=2L\), \(L\) odd prime, when the two sets of a square minor match in both parity counts. [P] One may select columns if each row count fits the corresponding sample count. These capacities are \(d/2+O(r)\) by R347 (19). This recovers the audit's \(p/8-O(r)\) sufficient size with enough slack. [C] R348 (`research/gpt-polynomial-gap-348.md`), Theorem 5, corrected in its proof, counts complete pairs instead and reaches \(p/16+O(r)\). Its GPT audit, Sections 2.2 and 3.6, also gives a two-stage proof of the larger range.
- [C] [Caragea, Lee, Malikiosis and Pfander, Theorem 1.4 and Definition 3.2](https://arxiv.org/pdf/2505.24326) give nonvanishing for matching residue counts modulo \(m\) if \(n=mL\) is square-free, \(L\) prime and **all principal minors** of the order-\(m\) matrix survive in characteristic \(L\). [P] With those hypotheses it suffices that each row count modulo \(m\) fit the corresponding sample count. Neither square-freeness nor the lower-order minor hypothesis follows from \(e<d\). Merely having principal minors over \(\mathbb C\) would require compatible index sets, not supplied here. Section 3 uses extra columns to dispense with both hypotheses on \(m\) apart from \(L\nmid m\).
- [C] The Delvaux and Van Barel generalized Vandermonde factorization, as stated in [Osgood, Siripuram and Wu, Lemma 1](https://arxiv.org/pdf/1204.0992), gives a Vandermonde times an integral symmetric polynomial with value at all ones
\[
 W(\kappa)=\prod_{i<j}\frac{\kappa_j-\kappa_i}{j-i}
\]
for increasing integer exponents. The same source, Theorem 4, characterizes universal sampling sets at prime-power order \(l^a\) by counts differing by at most one modulo each \(l^b\), \(0\le b\le a\). [P] A universal \(e\)-subset of \(D_-\), or universal \(E\), suffices. Here the prime-power case is a power of two. The first option already needs every class modulo \(2^{\lfloor\log_2 e\rfloor}\) hit, on fibres of size \(O(p^{1/5})\), beyond the count estimate below. This is a sufficient test for the rectangle, not a necessary one.
- [C] [Murty and Whang, LAA 437 (2012), 214-220, Proposition 2, Corollary 3 and Theorem 4](https://mrammurty-ai.github.io/Murty-Whang-Uncertainty.pdf) give a universal square minor test if either side has integer representatives with \(W\) outside the additive semigroup generated by the primes dividing \(n\) (nonnegative coefficients). Their support theorem tests actual supports. [P] For \(n\) having an odd prime divisor, neither \(E_t\) nor any \(e\)-subset of \(D_-\) can pass this square test for large \(p\), even after affine changes with unit slope. See Section 3.5. This does not exclude every possible use of their support theorem.

## 3. Statements and proofs

### 3.1. A rectangular lifting lemma

**[P] Lemma 1.** Let \(n=mL\), \(L\) prime, \(L\nmid m\). Take arbitrary row and sample sets \(E,D\) in the cyclic group of order \(n\). Define
\[
 h_a=\#\{j\in E:j\equiv a\bmod m\},\qquad
 d_u=\#\{x\in D:x\equiv u\bmod m\}.
\]
Then
\[
 \boxed{\max_a h_a\ \le\ \min_u d_u\quad\Longrightarrow\quad
 \operatorname{rank}_{\mathbb C}F_{E,D}=|E|.} \tag{1}
\]
No minor condition on the order-\(m\) transform is required.

[P] Proof. In CRT coordinates \((a,b),(u,v)\) the entries are
\(\xi^{au}\omega^{bv}\) for suitable primitive \(m\)-th and \(L\)-th roots. Indeed the two CRT idempotents have product zero and square to themselves modulo \(n\). Work in the cyclotomic integers \(R=\mathbb Z[\xi,\omega]\) and reduce at a maximal ideal over \(L\). Such an ideal exists since \(1/L\) is not integral. In the residue field \(\omega=1\) and \(\xi\) has order \(m\), since the \(m\) roots of \(X^m-1\) remain distinct by separability.

[P] Fix \(a\) and order its \(b\)'s as \(b_1,\ldots,b_{h_a}\). For \(i=0,\ldots,h_a-1\), replace row \(i+1\) by the divided difference of the first \(i+1\) original rows at the nodes \(z_j=\omega^{b_j}\). This is invertible in characteristic zero since the coefficient on the last row is \(\prod_{j\le i}(z_{i+1}-z_j)^{-1}\). With \(0\le v<L\) the new entry is
\[
 \xi^{au}[T^v]\frac{T^i}{\prod_{j=1}^{i+1}(1-z_jT)}.
\]
Indeed the divided difference of \(1/(1-zT)\) has this generating function by subtracting the two order-\((i-1)\) expressions and dividing by the outer node difference, starting at \(i=0\). In particular all entries are integral despite the row operation. Reduction gives
\[
 \bar\xi^{au}\binom vi.
\]

[P] Suppose a reduced row relation has coefficients \(c_{ai}\). For fixed \(u\) the polynomial
\[
 \sum_i\left(\sum_{a:h_a>i} c_{ai}\bar\xi^{au}\right)\binom Vi
\]
vanishes at \(d_u\) distinct field elements. Its degree is below \(H=\max h_a\le L\), with \(i!\) invertible for every occurring \(i\). When \(H=0\) the claim is vacuous. Otherwise (1) gives at least \(H\) roots. The binomial polynomials have distinct degrees, so every parenthesis vanishes for every \(u\). The full order-\(m\) transform is invertible in the residue field by Vandermonde, hence all \(c_{ai}=0\). A maximal minor of the transformed matrix is therefore nonzero before reduction. Inverting the row operation proves the claim.

[P] In particular, ordinary reduction without the divided differences would retain just one row per nonempty class. This explains how the extra columns help with multiplicities.

### 3.2. Counts in both directions

**[P] Lemma 2.** For every divisor \(m\mid n\), put \(L=n/m\), now possibly composite. Uniformly in the classes,
\[
 d_u\ge (L-r-1)/2,\qquad
 h_a(E_t)\le (13/50+o(1))L+(57/50+o(1))r. \tag{2}
\]

[P] Proof for the samples. In the log variable \(1_{D_-}=(1-s-\delta_0)/2\). The sum of \(s\) on a class is an average of \(m\) phased Fourier coefficients, each at most \(r\) in modulus by [C] `research/claude-scale-barrier-343.md`, Lemma Q(a),(b). The point correction is at most one. This proves the first inequality.

[C] For the frequency count use \(K_l(j)=T_l(k(j))\), \(T_l(\cos\theta)=\cos(l\theta)\). The precise input from `research/gpt-jr-low-energy-346.md`, Section 4.2, Lemma 3, (11)-(17), with \(M=n/r\), is
\[
 \left|\sum_j K_l(j)\overline{j(x)}\right|\le l n/r+O(1)
 \quad(x\in Q,\ x\ne1)                                      \tag{3}
\]
for fixed \(l\ge1\). Its proof opens the two lifts of \(j\), with two exceptional lifts, and uses [Xi, Lemma 2.2](https://arxiv.org/pdf/1809.04286), citing Katz, *Exponential Sums and Differential Equations*, Theorem 8.4.2, for disjoint tuples \(1^l,\chi^l\) on the lisse locus \(x\ne0,1\). At the identity the sum is \(o(n)\) by Xi, Theorem 1.1, for the fixed nontrivial quadratic character and the other character outside \(1,\chi\), using R343 Lemma Q(e) and the two lifts. The exceptional mode costs \(O(1)\). The R346 Claude audit, Section 2.2, checks the normalization. There is no growing degree here.

[P] Average these coefficients over the annihilator of the class, of order \(m\). Since \(n/r<r/2\), for \(l=2,4,6\),
\[
 \left|\sum_{j\equiv a\bmod m}K_l(j)\right|
 \le o(L)+lr/2+O(1).
\]
To bound both endpoints at once take \(w=(2,3,3,2)/10\) and
\[
 B(\theta)=\left|\sum_{b=0}^3 w_b e^{2b\mathrm i\theta}\right|^2
 =\frac{13}{50}+\frac{21}{50}\cos(2\theta)
       +\frac{12}{50}\cos(4\theta)+\frac4{50}\cos(6\theta),
\]
where \(\mathrm i^2=-1\) and the summation index is \(b\). This is nonnegative everywhere. For \(\theta=\arccos k(j)\) on a nonzero hole mode, \(|\sin\theta|\le t\), so \(1-\cos(2b\theta)=2\sin^2(b\theta)\le 2b^2t^2\). Thus \(B\ge1-O(t^2)\) there. Add one for the constant mode. Summing \(B\) over the class proves (2), since \((21+2\cdot12+3\cdot4)/50=57/50\). All small errors are uniform because only the identity coefficient contributes \(o(n)/m\).

**[P] Theorem 3.** Fix \(C>41/6\). For every sufficiently large prime \(p\equiv1\bmod4\) with \(L=P^+(n)\ge C\sqrt p\), INJ holds.

[P] Proof. Here \(L^2>n\), so \(L\nmid m=n/L\). By (2),
\[
 \min d_u-\max h_a\ge (12/50-o(1))L-(82/50+o(1))r>0.
\]
Apply Lemma 1. The exact finite sufficient class from that lemma is the union over \(L\parallel n\) prime of the tests (1) with \(m=n/L\). Its complement is a failure of the tests only. For **any** \(E\), \(h_a\le e\) gives the size-only claim in Section 1. In particular for holes of the stated asymptotic size, \(L\ge(2/\pi+\epsilon)p^{4/5}\) suffices for fixed \(\epsilon>0\). The passage from this scale to \(C\sqrt p\) uses the actual \(E_t\).

### 3.3. How many eligible primes?

**[P] Theorem 4.** For every fixed \(C>41/6\), the lower density in Section 1 holds for the class of Theorem 3.

[C] The analytic inputs are [Bombieri-Vinogradov in the form of Lemma 3.4 here](https://arxiv.org/pdf/1210.3880#page=7), which for each \(A>0\) bounds the sum over \(q\le x^{1/2}/(\log x)^B\) of the maximum error in \(\pi(y;q,a)-\operatorname{li}(y)/\varphi(q)\), \(y\le x,\ (a,q)=1\), by \(O_A(x/\log^A x)\) for some \(B=B(A)\), and [Montgomery-Vaughan Brun-Titchmarsh as stated in Lenstra-Pomerance, Lemma 10.1](https://math.dartmouth.edu/~carlp/aks0328.pdf#page=30), \(\pi(x;q,a)\le 2x/(\varphi(q)\log(x/q))\) for \(x>q,\ (a,q)=1\).

[P] Proof. Average uniformly over primes \(p\equiv1\bmod4,\ p\le x\), writing \(\mathbb E\) for this finite average. The denominator is \(N\sim x/(2\log x)\) by the fixed modulus case. Put \(A=8,\ y=x^{1/2}/(4\log^B x)\). For odd \(b\le y\), the event \(b\mid p-1\) is a single class \(1\bmod 4b\). Its probability can be replaced by \(1/\varphi(b)\) in sums with bounded weights and bounded multiplicity of \(b\) used below, with total error \(o(1)\). Indeed the summed errors divided by \(N\) are \(O(\log^{-7}x)\), and \(\operatorname{li}(x)/(2N)=1+O(\log^{-7}x)\) multiplies the main sums, which are \(O(1+\log^2 x)\) or smaller.

[P] For primes \(l\) write \(w_l=\log l/\log x\). Partial summation from \(\pi(z)\sim z/\log z\) (also the fixed modulus case) gives for fixed \(a>0\)
\[
 \sum_{2<l\le x^a}\frac{w_l}{l-1}=a+o(1),\qquad
 \sum_{2<l\le x^a}\frac{w_l^2}{l-1}=a^2/2+o(1).
\]
Indeed replacing \(l-1\) by \(l\) costs \(o(1)\), and the main integrals are \(\int_2^{x^a}(\log v)^{j-1}dv/v\) divided by \(\log^j x\) for \(j=1,2\). The first estimate also holds with \(a=1/2\) and cutoff \(y\) or \(C\sqrt x\) by squeezing.

[P] Thus the expected contribution of distinct odd primes \(\le y\) dividing \(p-1\) is \(1/2+o(1)\) in these weights. Between \(y\) and \(C\sqrt x\), Brun-Titchmarsh at \(4l\) bounds the probability by \(O(1/(l-1))\), so the additional contribution is \(o(1)\). Repetitions cost \(o(1)\) as well. For \(l^j\le \sqrt x,\ j\ge2\), Brun-Titchmarsh at \(l^j\) gives total \(O(\sum_{l,j\ge2}w_l/\varphi(l^j))=O(1/\log x)\), including powers of two. For larger powers use \(x/l^j\) possible integers, giving at most
\[
 O\left(\log x\sum_{l^j>\sqrt x,\ j\ge2}l^{-j}\right)=o(1).
\]
For \(l>x^{1/4}\) sum the geometric tails starting at \(j=2\), and for smaller \(l\) each tail is at most \(2/\sqrt x\). The first factor 2 itself costs \(O(1/\log x)\).

[P] The mean of \(\log(p-1)/\log x\) tends to one, since primes below \(x^{1-\epsilon}\) have negligible proportion for each fixed \(\epsilon>0\). Hence the single possible divisor prime \(L>C\sqrt x\) contributes
\[
 \mathbb E[1_{\mathcal A}w_L]=1/2+o(1),
 \qquad \mathcal A=\{P^+(n)>C\sqrt x\}
\]
with the integrand zero off \(\mathcal A\). This alone gives a half. For the refinement fix \(0<a<1/4\), and put \(Y=\sum_{2<l\le x^a,\ l\mid p-1} w_l\). The first and second moment replacements are valid since \(x^{2a}\le y\) eventually and an off-diagonal product of primes occurs twice. Thus
\[
 \mathbb E Y=a+o(1),\qquad \operatorname{Var}Y=a^2/2+o(1).
\]
Indeed the off-diagonal main terms factor by multiplicativity, the diagonal contributes the second displayed prime sum, and \(\sum_l w_l^2/(l-1)^2=o(1)\).

[P] On \(\mathcal A\), \(w_L+Y\le1\). For \(\alpha=\Pr(\mathcal A)\), Cauchy-Schwarz applied to the centered variables gives
\[
 \alpha\ge 1/2+\mathbb E[1_{\mathcal A}Y]+o(1)
 \ge 1/2+a\alpha-a\sqrt{\alpha(1-\alpha)/2}+o(1).
\]
Pass to a subsequence attaining the liminf and then let \(a\uparrow1/4\). Its limit \(z\) satisfies \(2-3z\le\sqrt{z(1-z)/2}\). If \(z<2/3\), squaring gives \(19z^2-25z+8\le0\), hence \(z\ge(25-\sqrt{17})/38\), also true for \(z\ge2/3\). Finally \(\mathcal A\) implies \(L>C\sqrt p\). This proves the stated lower density without assuming a conjectural distribution for shifted primes.

### 3.4. The coordinator's complete fibres and a norm rate

[P] Let \(n=mL\) with \(L\) prime, and \(H\) the subgroup of \(Q\) of order \(m\). Write \(B_m\) for the number of cosets \(xH\subset D_-\). The exact sufficient size test for the complete-fibre argument is \(e\le B_m\), or more generally \(\max h_a\le B_m\). Indeed, restricting a character to \(H\) remembers its residue \(a\bmod m\). Orthogonality on a complete coset separates these restrictions. After factoring out one character extending each restriction, its component is a polynomial in characters of \(Q/H\) with at most \(h_a\) terms and at least \(B_m\) zeros. Tao's prime-order theorem kills each component. This version needs no coprimality.

[P] In fact
\[
 B_m=\frac{n}{m2^m}+O(r+1). \tag{4}
\]
Sum \(\prod_{h\in H}(1-\chi(1-hx))/2^m\) over \(x\in Q\) and divide by \(m\). The exceptional \(x\in H\) cost at most one after division. A nonempty subset of \(j\) factors in the expansion gives a character sum over \(Q\) of a squarefree degree-\(j\) polynomial \(f\) with distinct nonzero roots. Write this as half the complete sums for \(f\) and \(Xf\) minus the zero correction \(1/2\). [C] Lidl and Niederreiter, *Finite Fields*, 2nd ed., Theorem 5.41, as specified in the R348 GPT audit, Section 2.2, bounds these by \((j-1)r\) and \(jr\) for the nontrivial quadratic character. [P] Averaging the resulting \(jr+1\) bounds gives (4) with an absolute constant.

[P] For the size-only version the main term in (4) divided by \(e\) is \((\pi/2+o(1))p^{1/5}/(m2^m)\), with additive error \(o(1)\). Thus \(m2^m\le(\pi/2-\epsilon)p^{1/5}\) suffices, and \(m2^m\ge(\pi/2+\epsilon)p^{1/5}\) fails that size test, for fixed \(\epsilon>0\). At the boundary use the exact count. In particular \(m\le(1/5-\epsilon)\log_2 p\) suffices. This explains the logarithmic qualification in the brief.

[P] The class with \(m=O(\log p)\) for any fixed implied constant has relative density zero. In the averaging above count prime divisors of \(p-1\) between \((\log x)^2\) and \(x^{1/5}\). The mean \(\mu\) tends to infinity by partial summation of the prime number theorem (the sum of \(1/(l-1)\) here is asymptotic to \(\log\log x\)). The same product calculation as for \(Y\) with unit weights gives variance at most \(\mu+o(1)\), using the \(O(\log^{-7}x)\) error before centering. For \(p>\sqrt x\) and \(p-1=2mL\) with \(m=O(\log p)\), no such divisor occurs for large \(x\). Chebyshev's inequality proves the assertion. Thus Theorem 3 extends the factorization class even in relative density.

**[P] Rate.** For \(n>2\) and a nonsingular \(A_E\), set \(D_0=\varphi(n)/2\). [C] R348 Section 2.5, (13), gives \(\exp(-1)d^{-eD_0}\). [P] With \(L\parallel n\) let \(J=\sum_a\binom{h_a}{2}\). A refinement is
\[
 \lambda_{\min}(A_E)\ \ge\
 \exp(-1)d^{-eD_0} L^{2JD_0/(L-1)}.                         \tag{5}
\]
Indeed the divided differences in Lemma 1 divide each maximal minor by the products of within-class node differences. Each difference is divisible by \(1-\omega\) in \(R\), so every maximal minor belongs to \((1-\omega)^JR\). Cauchy-Binet places \(\det(dA_E)\) in \((1-\omega)^{2J}R\), since conjugation preserves this ideal. Its nonzero absolute norm in \(\mathbb Q(\zeta_n)\) is at least \(L^{2J\varphi(n)/(L-1)}\) by \(\prod_{b=1}^{L-1}(1-\omega^b)=L\). Its conjugates are determinants for unit multiples of \(E\), each at most \(d^e\) by the Gram diagonal. The original and conjugate complex embeddings have equal real determinant, so isolating both gives \(\det A_E\ge d^{-eD_0} L^{2JD_0/(L-1)}\). The other \(e-1\) eigenvalues have product at most \(\exp(1)\) by trace and AM-GM, including the empty product. This proves (5).

[C] R348 Theorems 1-2 and Corollary 3 bound the full determinant above by \(\exp(-(1/(2\pi^2)+o(1))p^{3/5})\) at this size. [P] The lower bound (5) uses the absolute determinant and makes no polynomial-rate claim. In particular nonvanishing was proved before taking any norm.

### 3.5. The universal test and the small exception

[P] A unit-step progression (any invertible common difference) of length \(b\) in log coordinates has Fourier transform of \(\ell^1\) norm \(O(n\log(2n))\), by summing the geometric bounds \(\min(b,n/(2\min(j,n-j)))\) for \(1\le j<n\) after permuting frequencies, and adding \(b\). On it the number of samples is \(b/2+O(r\log(2n))\) by the mask formula. The sum of \(B\) of Section 3.2 on a frequency progression is \((13/50+o(1))b+O(r\log(2n))\), by Fourier inversion and (3). Consequently neither \(D_-\) nor \(E_t\) contains a progression of length \(e-2\) of this kind for large \(p\), since \(r\log n=o(e)\) and at most one hole point is exceptional.

[P] For any increasing representatives of either tested set of size \(e\), even after the indicated affine changes, there must be an extra gap \(\kappa_{i+1}-\kappa_i\ge2\) with \(2\le i\le e-2\), else the inner \(e-2\) points would be consecutive. The product \(W\) increases in each gap. Taking gaps one except for a single two at \(i\) gives \(W=\binom ei\) by telescoping the factors crossing \(i\). Hence \(W\ge\binom e2>n\) eventually. If \(n\) has an odd prime factor \(l\), every integer at least \(l\) is a nonnegative combination of \(2,l\). Thus the Murty-Whang Corollary 3 test on the original \(e\)-row rectangle cannot apply. This obstruction concerns that sufficient test only.

**[P] Exact check at 13.** In generator \(4\) the squares in order are \(1,4,3,12,9,10\). The sign sequence is \((0,1,-1,-1,-1,1)\) with unnormalized transform \((-1,3,-1,-3,-1,3)\) by substitution at sixth roots of unity. Since \(4^5<13^3<12^5\), we have \(4/13<13^{-2/5}<12/13\). Hence \(E_t=\{0,1,3,5\}\) and the sample logs are \(2,3,4\). Over \(\mathbb Q(\zeta_6)\) the odd rows on these three columns, after dividing column \(x\) by \(\zeta_6^x\), are the Vandermonde powers \(0,1,2\) of the distinct \(\zeta_6^{2x}\). Rank is exactly three. Explicitly the vector with log values \((2,2,0,0,0,2)\) vanishes on those columns and after subtracting one is anti-periodic under shift by three. This is a dimension exception, not an asymptotic disproof.

## 4. Numerics

[N] Command from the repository root, with an unused scratch output path (exclusive creation):

```sh
env OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-349-worker-scan.py /private/tmp/paley349-worker-scan-a.csv
```

[N] Elapsed time 8.85186 seconds by the script's monotonic timer after imports, Python 3.12.11, NumPy 2.3.5, SciPy 1.16.3. The sieve covers all 1,125 primes \(5\le p\le20000,\ p\equiv1\bmod4\). The script takes powers of the square of a primitive root, transforms \(s\) by FFT, compares \(1-k^2\) directly with \(p^{-2/5}\) except at the forced zero mode, and builds the real Gram from the independent FFT of the sample indicator. It checks the off-diagonal formula and asks the symmetric eigensolver for index zero. Maximum entry discrepancy \(4.45\cdot10^{-16}\) or less, maximum eigenpair residual \(2.23\cdot10^{-15}\) or less, minimum nonconstant threshold distance \(8.28\cdot10^{-8}\) or more. These checks are floating-point diagnostics.

[N] Replay commands, with identical CSV bytes (cmp exit 0) and 8.86971 seconds on the same timer:

~~~sh
env OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-349-worker-scan.py /private/tmp/paley349-worker-scan-b.csv > /private/tmp/paley349-worker-scan-b.log
cmp /private/tmp/paley349-worker-scan-a.csv /private/tmp/paley349-worker-scan-b.csv
~~~

[N] Here \(L=P^+(n)\). Smooth means \(L^3\le p\), middle means \(p^{1/3}<L\le\sqrt p\), large means \(L>\sqrt p\), a broader numerical bin than Theorem 3. Each entry is count / median, except the last column, which gives the overall minimum and its prime. All values are numerical except the exact zero in Section 3.5.

| \(p\) | Smooth | Middle | Large | All | Minimum at \(p\) |
|---|---:|---:|---:|---:|---:|
| 5-1000 | 21 / .200418 | 25 / .242676 | 34 / .247556 | 80 / .240851 | 0 at 13 |
| 1001-5000 | 46 / .335786 | 80 / .334627 | 123 / .329305 | 249 / .330399 | .207831 at 1181 |
| 5001-10000 | 51 / .377766 | 90 / .379515 | 139 / .382701 | 280 / .380319 | .310730 at 5569 |
| 10001-15000 | 41 / .405265 | 80 / .409718 | 136 / .407979 | 257 / .407955 | .356641 at 10889 |
| 15001-20000 | 43 / .426555 | 86 / .428126 | 130 / .427814 | 259 / .427641 | .388381 at 19697 |
| All | 202 / .389790 | 361 / .396102 | 562 / .394283 | 1125 / .393636 | 0 at 13 |

[N] The computed value at 13 was \(-3.11\cdot10^{-16}\). The smallest of the other values was \(0.039691003\) at 113. The smooth and large minima were \(0.063080812\) at 37 and \(0.079861853\) at 317. Medians increase in every group, with no persistent separation apparent in the larger bins. The exact integer count test (1) on the **floating-point selected** rows, using only the largest prime factor and checking coprimality, passed in 2, 281 and 560 cases respectively, 843 in total. The two large-bin misses were 29 and 53.

[N] The R348 replay points \((p,e,\lambda_{\min})\) reproduce as \((1009,89,.290823),(4001,225,.360425),(8009,413,.406971),(10009,503,.407652)\). The quartic pair test hit in 1,114 cases, including every prime above 1,000 in the scan. The script counts unordered pairs, hence 17 at 4001 and 24 at 8009 versus the 34 and 48 ordered hits in the R347 Claude audit, Section 8.

## 5. Controls

[C] At \(q=r^2\) with \(r\) an odd prime, `research/square-order-control.md`, "The Fourier frequencies carrying the discrepancy", and R347 Proposition 3 give \(Z=\mathbb F_r^\times\subset S\), \(Z^\perp\subset E_0\), hence the kernel vector \(1_Z\) for every width. [P] If \(X=aX_4\subset Q\), in log coordinates an arbitrary translate of the even class, with \(a\in Q\), a pair \(j,j+n/2\) gives proportional restrictions, while all unpaired restrictions are mutually orthogonal by subgroup orthogonality. Thus the normalized minimum is exactly 0 with a pair and 1 without one. This includes either square dilate and the complement. [C] R347 Section 5.1 proves pairs for each **fixed** positive width, and R343 Theorems 1 and 3 concern the fourth-power compression. Neither asserts pair existence for all large primes at this moving width. Here translation is in the group \(Q\), as in R348 Section 5.2.

[P] Scope of each step, with the cited facts above understood:

| Step | Prime square | Quartic sample coset | Arbitrary hole on \(D_-\) |
|---|---|---|---|
| Support, CRT and universal minor theorems | Algebra valid. No sufficient criterion can certify the subfield dependence. | Algebra valid. A pair precludes every full-row-rank test. | Apply with their actual support or residue hypotheses. Cardinality alone does not supply them. |
| Complete fibres and (4) | Count valid over finite fields. No prime factor above \(r\) for large \(r\) since \(n=(r-1)(r+1)/2\). The logarithmic cofactor range is absent. | For odd \(L\), \(m\) is even, so every order-\(m\) coset meets both parities and none is complete. The Weil count for the genuine mask is lost. | Uses only \(e\), or the indicated refinement by \(h_a\). |
| Divided differences (1) | Valid. If \(L\parallel n\) divides \(r-1\), the order-\(L\) subgroup misses the mask. Otherwise \(L\mid(r+1)/2\) and the frequency subgroup of order \(L\) lies in \(Z^\perp\), so \(H=L\) while the mean sample count is \(L/2\). | For odd \(L\), half the \(d_u\) vanish. For \(L=2\parallel n\) each is one and a pair makes \(H=2\). | Exact same count test. |
| Sample bound, harmonic bound, and Theorem 3 | Both estimates (2) are field-general. The large factor needed to compare them is impossible. | Harmonics unchanged. The order-two Fourier coefficient of the mask has size \(d\), destroying the sample estimate in the large-factor range. | Sample bound unchanged. The harmonic sum still concerns \(k\), but the majorization of the hole fails for arbitrary rows. For \(L\le e\) one can include an entire class of \(L\) rows. |
| Density and norm | Density counts primes only. The norm requires a nonzero determinant. | The prime count still holds but says nothing about samples. A pair kills the norm premise. | Density is about orders only. Formula (5) holds whenever its rank and factor hypotheses do. |
| Progression obstruction and diagnostics | Same progression estimates with \(q\) replacing \(p\). Numerical scan is prime-only. | The sample Fourier bound changes, though unit steps alternate parity. Pair count replaces the eigensolver. | No harmonic progression obstruction for arbitrary \(E\), which could itself be an interval. FFT Gram formula still valid. |
| Characteristic reduction in Section 7 | The parametrization survives with \(q\) in place of \(p\), but the dependence survives reduction and binomial coefficients can vanish by Frobenius. | The parametrization gives the wrong sample set. Direct reduction preserves proportional rows. | Same sufficient test with the new exponents. No claim it always passes. |

[P] The \(13\) calculation uses neither an asymptotic estimate nor the position of the columns for the failure \(e>d\). That dimension obstruction applies on any mask of size three with four rows. [C] R347 Theorem 9 is a fixed-positive-density extension obstruction, not a counterexample to injectivity at this cardinality, as detailed in R348 Section 5.4.

## 6. Input status and gaps

- [C] The local normalizations and the square and quartic controls are those of R343 Lemma Q, R347 Sections 4.1-4.2 and 5.1-5.4, `research/claude-independent-audit-route-selection-347.md` Sections 4 and 8, and `research/gpt-independent-audit-polynomial-gap-348.md` Sections 2.2, 3.6 and 6. The fixed-harmonic input is R346 Lemma 3 and its cited Katz bound. The outside statements used for counting primes and options for minors are specified in Sections 2 and 3. No empirical equidistribution assumption enters Theorem 3 or 4.
- [P] The lifting and counting arguments here are worker proofs, pending independent review. **Gap in lifting:** with smaller prime divisors the lower and upper estimates (2) overlap. A fibre with fewer than \(H\) samples need not determine a polynomial of degree \(H-1\). For \(L^2\mid n\) the indicated CRT splitting itself fails. For a composite block in place of \(L\), the nodes need not coalesce at a single prime, and for prime powers the factorial argument stops at the residue characteristic. Inductively replacing the cofactor by a characteristic-zero Fourier matrix after reduction is invalid. For example, even the full order-four matrix has a zero two-by-two minor on the even indices. No recursive rank assertion has been established.
- [P] **Gap in the additive and norm attempts:** a nonconstant character extended by zero from \(Q\) has nonzero additive Fourier coefficients on at least one full \(Q\)-orbit of nonzero frequencies, by multiplicative covariance and Fourier inversion. Thus the multiplicative bandwidth condition alone does not bound additive bandwidth by \(e\). Small positive \(b_j\) do not force exact additive spectral zeros. R347 Lemma 2 gives rank for the full cross-block, not this restriction. Norms in (5) need nonvanishing to start. [C] R348 (76)-(77) use relative cofactors and do not supply that missing fact. No moment estimate here excludes a single null direction by itself, consistent with `research/claude-route-status-audit-332.md`, Section 3, filters 1, 4 and 10.
- [N] The density is a lower bound, and the finite scan does not decide the uncovered primes asymptotically. Failure of (1) is not evidence of an actual dependence.

## 7. One sufficient input for the remainder

[P] Here is a separate reduction that does not require a large prime divisor. It states the missing input using ordinary binomial coefficients modulo the field characteristic. Set \(M=n+1=(p+1)/2\), which is odd. For \(0\le j<n,\ b\in\mathbb Z/M\) put
\[
 C_b(j)=\sum_{\substack{-j\le h\le j\\h\equiv b\bmod M}}\binom{2j}{j+h}\pmod p.
\]
Each sum has at most two terms. For a unit \(a\bmod n\) and a shift \(c\bmod n\), let \(J\) be the least nonnegative representatives of \(aE_t+c\).

**[P] Sufficient implication, with unproved premise.** It would suffice, for each remaining sufficiently large prime, to find \(a,c\) for which the following system has only the zero solution over \(\mathbb F_p\):
\[
 \sum_{j\in J} u_j(C_b(j)-C_0(j))=0,\qquad 1\le b\le (M-1)/2. \tag{6}
\]

[P] Proof. Send the primitive complex \(n\)-th root in the Fourier matrix to the chosen generator of \(Q\) in \(\mathbb F_p\). This is a ring homomorphism on cyclotomic integers since \(p\nmid n\) and the generator is a root of \(\Phi_n\) by the separable factorization of \(X^n-1\). Before reduction, the multiplier \(a\) acts by Galois conjugation and \(c\) by nonzero column scalings. The rows after reduction are \(x^j\) for field elements \(x\in D_-\). Full rank after reduction suffices by lifting a nonzero minor.

[P] In \(\mathbb F_{p^2}\) let \(U\) be the group of \(M\)-th roots of unity. For \(z\in U\setminus\{1\}\) take its unique square root \(v\in U\). Then \(v^p=v^{-1}\) and
\[
 x=\frac{(1+z)^2}{4z}=\left(\frac{v+v^{-1}}2\right)^2,\qquad
 1-x=-\left(\frac{v-v^{-1}}2\right)^2.
\]
The first square is nonzero since \(U\) has odd order. The second squared quantity comes from a nonzero element negated by Frobenius, whose square has quadratic character \(-1\) by raising to \((p-1)/2\). Also \(-1\) is a square. Thus \(x\in D_-\). The only identifications are \(z,z^{-1}\) by the quadratic equation for \(z\), giving \((M-1)/2=d\) distinct samples and hence all of them.

[P] Expand \(4^jx^j=z^{-j}(1+z)^{2j}\) modulo \(z^M-1\). The coefficients are precisely \(C_b(j)\). A polynomial of degree below \(M\) vanishing on \(U\setminus\{1\}\) is a scalar multiple of \(1+z+\cdots+z^{M-1}\). Its coefficients must all coincide, and \(C_{-b}=C_b\) reduces the tests to (6). The row scalings \(4^j\) are units. This proves the sufficient implication.

[P] **Exact gap.** I cannot establish the premise of (6). For \(J\subset[0,d-1]\) the coefficient at \(b=d\) is zero, so common coefficients must be zero and descending from the largest \(j\) gives independence by \(C_j(j)=1\). This triangular argument requires a short progression containing the frequencies. In fact the complement of such a progression would contain a unit-step interval of length at least \(n/2\) missing the hole. The next paragraph excludes this shortcut for all large primes. For general \(j\ge d+1\) the terms at \(h=b\) and \(h=b-M\) can enter the same coefficient. Individual binomial units (\(2j<p\)) do not prove independence of these folded columns. This finite-characteristic condition is stronger than the desired complex nonvanishing in the sense of a one-way test. A failed reduction alone would not refute INJ.

[P] To verify the last exclusion, put \(R=\lceil p^{11/50}\rceil\) and
\[
 W_R(\theta)=\left|R^{-1}\sum_{b=0}^{R-1}e^{2b\mathrm i\theta}\right|^{12}.
\]
This has nonnegative cosine coefficients summing to one, by expanding six factors and their conjugates. Its degree is at most \(12R\). At distance at most \(1/(4R)\) from \(\pi\mathbb Z\) each summand has real part at least \(\cos(1/2)\). By [C] Xi Theorem 1.1 in the two-lift form R347 (33), the number of such angles \(\theta_j=\arccos k(j)\) is \(\gg p/R\), since \(p^{3/4}=o(p/R)\). [P] Thus \(\sum_j W_R(\theta_j)\gg p/R\).

[C] Here we need the uniform part of R346 (16)-(17), checked in `research/claude-independent-audit-jr-low-energy-346.md`, Section 2.2. At a nonidentity point, for every \(l\ge1\), the unnormalized coefficient is bounded by \(\frac12(p-1)p^{-l}l p^{l-1/2}+O(1)\) by Xi Lemma 2.2. The two exceptional lifts each have bounded magnitude independently of \(l\). [P] Thus the nonidentity coefficients of \(W_R(\theta_j)\) are \(O(Rr)\) by the coefficient sum. On every unit-step progression of length at least \(n/2\), Fourier inversion as in Section 3.5 gives a sum \(\gg p/R\), since \(Rr\log n=o(p/R)\). If it avoided \(E_t\), the geometric series bound \(W_R(\theta_j)\le(R|\sin\theta_j|)^{-12}\) would instead give \(O(p(Rt)^{-12})=O(p^{38/50})=o(p/R)\). This contradiction rules out the short-progression argument, without settling (6). This calculation is field-general, independent of the sample mask, and uses the actual hole.

## Verdict

[P] INJ is proved here on \(P^+((p-1)/2)\ge C\sqrt p\) for any fixed \(C>41/6\) and all sufficiently large eligible primes, with relative lower density at least \((25-\sqrt{17})/38\) and the weak rate (5). The finite rank defect at 13 is exact. **The all-large-prime assertion remains open in this report.**
