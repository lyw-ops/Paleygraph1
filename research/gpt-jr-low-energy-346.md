# R346: low-energy Jacobi rectangles; a field-general fixed loss on a named diffuse class, and a prime-specific product test

Worker: GPT Astra 6.3 (gpt-6.3-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator (brain generation 9) through .paley-local/openai_research.py on 2026-12-12; prompt SHA-256 and inlined files in coordination/round-346-inflight.json. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-346-gpt-jr-low-energy-raw-output.md. The source list at its end is produced by the API from page fragments; the report ends with the section `## Verdict`. Brief: coordination/missions/round-346/gpt-jr-low-energy-346.brief.md.

---

# R346: Low-energy Jacobi rectangles, a one-sided Fourier-moment exclusion and a prime-specific product test

## 1. Verdict in ten lines

- [P] **Outcome (A), for a named low-energy class, not for all of (LE).**
- [P] A rectangle with \(|R|\ge 1-10^{-40}\) must have a large **third absolute Fourier moment on each side separately**. In particular, the smaller individual energy exceeds \(10^5m^2\) for sufficiently large field orders.
- [P] A stronger, trimmed version excludes sets consisting of a diffuse Fourier component and a sufficiently small exceptional component, even when their energies are of order \(m^3\) times an arbitrarily small fixed constant.
- [P] This class contains a uniformly random \(m\)-set with probability tending to one. There are also examples in the class with both mixed and individual energies of order \(m^{5/2}\), with no positive-density subset of energy \(O(m^2)\).
- [P] A separate prime-specific product test, using R342 B2, excludes concentration of the conditional distributions of pairs of spatial Fourier samples on \(1.03\sqrt p\) points.
- [P] At ordinary prime squares the circle rectangles have energy \(m^3\); in fact every exact maximal rectangle is highly structured for sufficiently large prime squares.
- [N] The existence of **asymptotically** maximal rectangles of energy \(o(m^3)\) at squares remains unresolved here.
- [P] The named-class branch of the mission is met, subject to audit. The full (LE), JR and (G) remain open.

## 2. The square case

### 2.1. The two known extremal constructions

[P] Throughout this section let \(q=r^2\), initially with \(r\) an odd prime power. Use the notation of `research/gpt-campaign-target-345.md`, Section 4.1. In particular,
\[
 n=\frac{r^2-1}{2},\qquad M=\frac nr,\qquad m=\frac{r-1}{2}.
\]

[C] The construction in `research/square-order-control.md`, "The Fourier frequencies carrying the discrepancy", uses
\[
 Z=\mathbb F_r^\times,\qquad H_0=Z^\perp,\qquad |H_0|=m+1.
\]
On \(H_0\setminus\{0\}\) the kernel is identically 1, and \(k(0)=-1/r\).

[P] Consequently, removing one point of \(H_0\) gives an \(m\)-set \(A\) with
\[
 R(A,A)=1-\frac{1+1/r}{m},\qquad
 E(A)=m^3-m^2+m.
\]
Indeed, its overlap is \(m\) at zero, \(m-1\) at the other \(m\) elements of \(H_0\), and zero elsewhere.

[C] The second construction is addition C4 of `research/claude-independent-audit-campaign-target-345.md`, Section 2.7. Write
\[
 Y=\{x\in\mathbb F_q^\times:x^{r+1}=1\},\qquad H=Y^\perp.
\]
Then \(Y\subset Q\), \(|H|=m\), and the nontrivial quadratic character \(\xi\) of \(Y\) satisfies
\[
 s(x)=-\chi_r(-1)\xi(x)\qquad(x\in Y\setminus\{1\}).
\]

[P] Choose a lift \(v\in G\) of \(\xi\). For \(A=v+H\), \(B=H\), orthogonality gives
\[
 R(A,B)=\frac{1}{r}\sum_{x\in Y}s(x)\xi(x)
       =-\chi_r(-1).
\]
Moreover, \(A\cap B=\varnothing\), and
\[
 \boxed{E(A)=E(B)=E(A,B)=m^3.}
\]
Here \(E(A,B)=\sum_t d_A(t)d_B(t)\).

[P] These energies cannot be made small by changing \(o(m)\) points in either set. More quantitatively, if an \(m\)-set \(C\) has at least \((1-\epsilon)m\) points in a coset of a subgroup of order \(h\), then
\[
 E(C)\ge \frac{(1-\epsilon)^4m^4}{h}.
 \tag{1}
\]
To prove this, restrict the quadruples to those points. Their differences lie in the subgroup, so Cauchy-Schwarz applied to the \(h\) difference counts proves (1).

[P] This also precludes obtaining low energy merely by taking large subsets of the two displayed coset constructions and filling a negligible number of missing positions.

### 2.2. Exact maximality at ordinary prime squares

[P, using the classification cited below] There is a stronger conclusion for **exact** maximality.

**Proposition 1.** Let \(r\) run through odd primes and \(q=r^2\). For all sufficiently large \(r\), if \(|A|=|B|=m\) and \(|R(A,B)|=1\), then
\[
 E(A),E(B)\ge (1-o(1))m^3.
 \tag{2}
\]

[P] In particular a different exact construction, including one using a mixture of distinct pure Jacobi-sum families, cannot give a low-energy counterexample at ordinary prime squares.

#### Proof

[P] Extend a character \(j\) of \(Q\) to a multiplicative character \(\psi\) of \(\mathbb F_q^\times\). As in `research/fourier.md`, "Joint distribution on the even modes", for \(j\ne0\),
\[
 k(j)=\frac{J(\psi,\chi)+J(\psi\chi,\chi)}{2r}.
\]
Each of the two summands has absolute value \(r\). Thus \(|k(j)|=1\) implies
\[
 J(\psi,\chi)=r\quad\hbox{or}\quad J(\psi,\chi)=-r.
 \tag{3}
\]

[P] Put \(N=r^2-1\), \(h=(r-1)/2\). We first establish a necessary condition for (3). Represent \(\psi\) by its exponent \(a\) modulo \(N\), with \(0<a<N\), \(a\ne N/2\), using an identification of the roots of unity of order \(N\) with \(\mathbb F_q^\times\) after reduction at a prime above \(r\).

[P] For every \(u\in(\mathbb Z/N\mathbb Z)^\times\), the Galois conjugate \(J(\psi^u,\chi)\) is the same rational integer \(\pm r\). Reduction at the chosen prime gives
\[
 \sum_{x\in\mathbb F_q}x^b(1-x)^{N/2}=0,
 \qquad b\equiv ua\pmod N,\quad 0<b<N.
 \tag{4}
\]
The reduction used here can be seen directly by sending a primitive complex \(N\)-th root of unity to a primitive \(N\)-th root in \(\mathbb F_q\). This defines a ring homomorphism because \(r\nmid N\) and the roots of the \(N\)-th cyclotomic polynomial have exact order \(N\) in characteristic \(r\).

[P] Expand the sum in (4). There is at most one exponent \(b+i\) divisible by \(N\), namely \(i=N-b\). Therefore (4) would be nonzero if \(N-b\) had each of its two base-\(r\) digits at most \(h\). Indeed,
\[
 (1+X)^{N/2}=(1+X)^h(1+X^r)^h\pmod r,
\]
and all the binomial coefficients of degree at most \(h\) in the two factors are nonzero modulo \(r\).

[P] If \(b=b_0+rb_1\), this says that its digits cannot both be at least \(h\). Applying the same argument to \(-u\) says that they cannot both be at most \(h\). Hence one digit is strictly below \(h\), and the other strictly above \(h\).

[P] Multiplication by \(r\) modulo \(N\) interchanges those digits. It follows that \(b\) and the least positive residue of \(rb\) lie in opposite halves of \((0,N)\).

[P] Let \(d\) be the order of \(\psi\). Dividing the preceding assertion by \(N/d\), and using the surjectivity of the reduction of units modulo \(N\) to units modulo \(d\), shows that
\[
 \langle r\bmod d\rangle\subset(\mathbb Z/d\mathbb Z)^\times
\]
is a balanced subgroup of order two: in every coset precisely one of its two elements has least positive representative below \(d/2\). The order is two because \(r^2\equiv1\bmod d\), and an order-one group cannot have the stated opposite-half property.

[C] C. Pomerance and D. Ulmer, *On balanced subgroups of the multiplicative group*, Theorem 3.2, classify balanced subgroups of order two. For a generator \(b\), the possibilities are \(b=-1\bmod d\), or \(4\mid d\) and \(b=1+d/2\bmod d\), or one of the exceptional cases with \(d=24,60\). The precise exceptional generators are not needed here. ([arxiv.org](https://arxiv.org/pdf/1204.6705))

[P] The first possibility puts \(\psi\) in the characters of order dividing \(r+1\), and hence \(j\in H_0\). In the second possibility \(\psi^{r-1}=\chi\), so on restriction to \(Q\) we have \(j^{r-1}=1\). More precisely, on the full character group the solutions of \(\psi^{r-1}=\chi\) form a coset of the group of \(r-1\) characters of order dividing \(r-1\). Restriction to \(Q\) maps that group onto \(H\), since its kernel consists of \(1,\chi\). The coset therefore restricts to a coset \(v+H\).

[P] All exceptional characters have order dividing \(120\), so their restrictions belong to a set \(F\) of at most \(120\) elements. We have proved the inclusion
\[
 \{j:|k(j)|=1\}\subseteq H_0\cup(v+H)\cup F.
 \tag{5}
\]
The two subgroups have orders \(m+1,m\), so \(H_0\cap H=\{0\}\).

[P] Exact maximality and the entry cap give
\[
 A-B\subseteq H_0\cup(v+H)\cup F.
 \tag{6}
\]
We give the elementary consequence of (6), keeping the exceptional set.

[P] For \(b,b'\in B\), the set \(A\) is contained in the intersection of the two translates by \(b,b'\) of the right side of (6). If \(b-b'\notin H_0\cup H\), both same-type coset intersections are empty, the two cross-type intersections have at most one element each, and the exceptional sets account for at most \(240\) elements. Thus \(m\le242\), impossible eventually. We conclude
\[
 B-B\subseteq H_0\cup H.
\]
The same argument gives \(A-A\subseteq H_0\cup H\).

[P] A set whose differences lie in the union of two subgroups with trivial intersection is contained in a single coset of one of the subgroups. To see this, translate a point to zero. If there were nonzero points in both subgroups, their difference would belong to neither.

[P] Thus both sets are contained in cosets of groups of order at most \(m+1\). Applying (1) with \(\epsilon=0\) proves
\[
 E(A),E(B)\ge \frac{m^4}{m+1},
\]
as required. \(\square\)

[P: scope] This argument is for ordinary prime squares. It uses the two base-characteristic digits of \(r^2-1\) and is not asserted in this form for arbitrary extension degrees.

### 2.3. The gap between exact and near maximality

[P] The preceding proof does not extend to \(|R|\to1\). Its indispensable step was the rational integer identity (3), which allowed all Galois conjugates to be reduced to zero modulo a prime above \(r\).

[P] An individual complex embedding satisfying \(J(\psi,\chi)/r=1+o(1)\) does not supply that identity or the same approximation in every embedding. No quantitative version of (5) for almost-pure sums has been proved here.

[N] **Square-case answer, with the gap explicit:** the two known near-extremizers are not low-energy; every exact extremizer at ordinary prime squares is not low-energy; I do not know whether there are low-energy asymptotically maximal rectangles at squares.

[P] Section 4 below does exclude such rectangles at squares for the named Fourier-moment class, including a class substantially larger than the bounded-energy range of R345. For this restricted result there is therefore no contradiction in using a field-general proof. I do not infer that a field-general proof of the full (LE) is possible.

## 3. Literature findings

### 3.1. Fixed-character Jacobi sums and their multiplicative Fourier transforms

[C] P. Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286, Theorem 1.1, treats a finite field of order \(q\), a nontrivial fixed multiplicative character \(\eta\), and the other character running over the nontrivial characters excluding \(\eta^{-1}\). The angular discrepancy is \(O(q^{-1/4})\). This is sufficient for the unweighted equidistribution used below. ([arxiv.org](https://arxiv.org/pdf/1809.04286))

[C] The additional input important to this round is Xi, Lemma 2.2, citing N. Katz, *Exponential Sums and Differential Equations* (1990), Theorem 8.4.2. In the notation of Xi, Section 2, the normalized hypergeometric sum with disjoint character tuples of lengths \(a,b\) has absolute value at most \(\max(a,b)\) on the lisse locus; for equal lengths one may take the locus \(\mathbb G_m\setminus\{1\}\). Repetitions within one tuple are allowed. Only the case of \(l\) copies of the trivial character opposite \(l\) copies of the quadratic character, at arguments other than 1, is needed below. ([arxiv.org](https://arxiv.org/pdf/1809.04286))

[P] This is stronger for the present purpose than merely knowing the limiting distribution of the Jacobi angles. It bounds the individual **spatial Fourier coefficients of every Chebyshev harmonic of the kernel**, with a constant growing linearly in the harmonic number.

[C] The Gauss quotient representation and the limiting arcsine distribution in the prime case are also the inputs recorded in `research/fourier.md`, "Joint distribution on the even modes", and `research/claude-independent-audit-campaign-target-345.md`, Section 1, referring to D. Kunisky, arXiv:2303.16475, Theorem 3.9, with nonzero exponent vector.

[P] I use Xi's fixed-character theorem and the cited hypergeometric bound, rather than assuming a quantitative extension of the Kunisky statement to a growing family of monomials.

### 3.2. Two varying Jacobi arguments

[C] Xi, Theorems 1.4 and 1.5, treats products \(X\times Y\) of sets of multiplicative characters and moments of \(J(\alpha,\beta)\), excluding \(\alpha\beta=1\). The equidistribution bound in Theorem 1.5 assumes \(|X|>\sqrt q\), \(|Y|>2\), and gives a saving, for example, for \(|X|>q^{1/2+\epsilon}\), \(|Y|>q^\epsilon\) with fixed \(\epsilon>0\). ([arxiv.org](https://arxiv.org/pdf/1809.04286))

[C] W. Zheng, *On the distribution of multivariate Jacobi sums*, arXiv:2005.14358v3, Theorems 1 and 4, treats nonempty products of subsets of the nontrivial character group in at least two varying coordinates, with the other coordinates in an arbitrary nonempty set of tuples. Its bounds include equidistribution when the product of the two varying cardinalities divided by \(q\) tends to infinity. ([arxiv.org](https://arxiv.org/pdf/2005.14358?utm_source=openai#page=1))

[P] Neither result directly estimates
\[
 \sum_{\alpha\in A,\beta\in B}J(\alpha\bar\beta,\chi)
\]
with the second argument fixed and \(|A||B|\sim q/4\).

### 3.3. Bilinear forms below the Polya-Vinogradov range

[C] E. Kowalski, P. Michel and W. Sawin, *Bilinear forms with Kloosterman sums and applications*, Annals of Mathematics 186 (2017), 413-500, Theorem 1.1, assume prime modulus \(q\), \(q\nmid c\), \(1\le M\le Nq^{1/4}\), \(q^{1/4}<MN<q^{5/4}\), one sequence supported on positive integers at most \(M\), and the other on an interval in \([1,q-1]\) of length \(\lfloor N\rfloor\). For the normalized hyper-Kloosterman kernel \({\rm Kl}_k(cmn;q)\) they give the saving factor
\[
 q^\epsilon\big(M^{-1/2}+(MN)^{-3/16}q^{11/64}\big)
\]
relative to the norm-product trivial bound, with fixed \(k\ge2\). ([annals.math.princeton.edu](https://annals.math.princeton.edu/2017/186-2/p02?utm_source=openai))

[P] This is a genuine saving at \(M=N=\sqrt q\), but the variables here are characters and the kernel is a quotient of Gauss sums in a character difference. The polynomial shifts of two intervals of field elements are not available.

[C] The more recent E. Fouvry, E. Kowalski, P. Michel and W. Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459, extends the class of trace functions admitting such estimates under geometric monodromy hypotheses. Another relevant direction is *Bilinear forms with trace functions over arbitrary sets, and applications to Sato-Tate*, arXiv:2211.14702. These are estimates for trace functions in field variables, not a theorem identifying the present function of a multiplicative character with a bounded-conductor trace function of a field variable. ([arxiv.org](https://arxiv.org/abs/2511.09459?utm_source=openai))

### 3.4. Short character sums and large-sieve-type estimates

[C] T. Cochrane and S. Shi, *The congruence \(x_1x_2\equiv x_3x_4\bmod m\) and mean values of character sums*, Theorem 1, for arbitrary integers \(a\), \(B>0\), gives a fourth moment over nonprincipal characters modulo \(m\) of a sum over \(a<x\le a+B\), bounded after averaging by
\[
 \ll 8^{\nu(m)}\tau(m)(\log m)^3(\log\log m)^7 B^2.
\]
Their equation (7) records the prime-modulus bound \(O(B^2\log^2 p)\) of A. Ayyad, T. Cochrane and Z. Zheng for the corresponding shifted intervals. ([math.ksu.edu](https://www.math.ksu.edu/~cochrane/research/xyequvmodm.pdf#page=2))

[P] A fourth moment for a collection of field intervals does not supply the desired arbitrary-character-set estimate. Even the elementary fourth moment for a character set in this question is exactly its additive energy, not an independent saving.

[N: search finding] I found no published theorem settling (LE) at the specified parameters. The useful published input I found for a partial result is the hypergeometric bound of Section 3.1, applied on the spatial side of the rectangle rather than to its difference distribution.

## 4. Statements and full proofs

### 4.1. Normalizations and the new named class

[P: definitions] Unless indicated otherwise, the results through Section 4.6 hold over every finite field of odd order \(q\equiv1\bmod4\). Put
\[
 r=\sqrt q,\quad n=(q-1)/2,\quad M=n/r,\quad m=\lfloor M\rfloor.
\]
For \(A\subseteq G=\widehat Q\), \(|A|=m\), write
\[
 P_A(x)=\frac{1}{\sqrt m}\sum_{a\in A}a(x),\qquad x\in Q.
\]
All \(L^u\) norms on \(Q\) in Sections 4.1-4.6 use **probability counting measure**. In particular,
\[
 \|P_A\|_2=1,\qquad \|P_A\|_4^4=\frac{E(A)}{m^2}.
 \tag{7}
\]
Both identities follow by expanding and using character orthogonality.

[P: definitions] Define the following three classes:
\[
\begin{split}
 \mathcal C_3
   &=\{A:\mathbb E_Q|P_A|^3\le5\},\\
 \mathcal C_{\rm tr}
   &=\{A:P_A=U+V,\quad \|U\|_4\le 4,\quad
                                      \|V\|_2\le10^{-6}\},\\
 \mathcal C_{\rm LE}
   &=\{A:E(A)\le10^{-3}m^3,\quad
                         A\in\mathcal C_3\cup\mathcal C_{\rm tr}\}.
\end{split}
\tag{8}
\]
The decomposition in the second definition is a decomposition of the spatial Fourier function, not necessarily a partition of its frequency set.

[P, using Section 3.1] **Theorem 2 (one-sided low-energy loss).** For every sufficiently large such \(q\),
\[
 \boxed{
 A\in\mathcal C_3\cup\mathcal C_{\rm tr},\quad
 B\subseteq G,\quad |A|=|B|=m
 \quad\Longrightarrow\quad
 |R(A,B)|<1-10^{-40}.
 }
 \tag{9}
\]
The same holds with the roles interchanged.

[P] In particular (9) proves the requested fixed loss for all rectangles with both sets in \(\mathcal C_{\rm LE}\), and even when only one belongs to that class.

[P] The individual-energy consequence is
\[
 \boxed{
 |R(A,B)|\ge1-10^{-40}
 \quad\Longrightarrow\quad
 \min(E(A),E(B))>10^5m^2.
 }
 \tag{10}
\]
This last assertion, proved separately below with room in the constants, addresses the issue that led to the withdrawal of R345 (34).

[P] The important distinction from (10) is that the class in (8) does not require either individual energy, the mixed energy, or the energy of any positive-density subset to be \(O(m^2)\).

### 4.2. Chebyshev harmonics of the Jacobi kernel

[P: definitions] Write \(T_l\) for the Chebyshev polynomial, so \(T_l(\cos\theta)=\cos(l\theta)\). Set, for integers \(l\ge1\),
\[
 K_l(j)=T_l(k(j)),\qquad
 H_l(x)=\frac{1}{M}\sum_{j\in G}K_l(j)\overline{j(x)}.
 \tag{11}
\]

[P] In this normalization \(H_1=s\). For every \(A,B\) of size \(m\),
\[
 \mathbb E_Q H_lP_A\overline{P_B}
 =\frac{m}{M}\frac1{m^2}\sum_{a,b}T_l(k(a-b)).
 \tag{12}
\]

[P] To see this, substitute (11) and use \(\mathbb E_Q j(x)\overline{i(x)}=1_{j=i}\). For \(H_1\) use Fourier inversion of \(k\).

**Lemma 3 (harmonic bounds).** [P, using Katz as cited in Section 3.1] For every fixed \(l\ge1\),
\[
 \sup_{x\in Q\setminus\{1\}}|H_l(x)|
       \le l+O(1/r).
 \tag{13}
\]
For every fixed finite list of \(l\)'s,
\[
 \mathbb E_Q H_l\overline{H_j}
       =1_{l=j}+o(1),\qquad H_l(1)=o(r).
 \tag{14}
\]

[P] The constants in the \(o(1)\)'s need only be uniform on a fixed finite list. There will be no interchange of the field limit and an infinite series.

#### Proof

[P] Use a nontrivial additive character to define the Gauss sums \(\tau(\alpha)\). Let \(G_\chi=\tau(\chi)\), so \(|G_\chi|=r\) and \(G_\chi/r=\pm1\), by \(\chi(-1)=1\). The latter facts follow by the usual orthogonality evaluation of a quadratic Gauss sum, or by \(\overline{\tau(\chi)}=\chi(-1)\tau(\chi)\) and the magnitude identity.

[P] For a multiplicative character \(\psi\) other than \(1,\chi\) set
\[
 z_\psi=\frac{J(\psi,\chi)}r
       =\frac{G_\chi}{r}\frac{\tau(\psi)}{\tau(\psi\chi)}.
\]
The Gauss/Jacobi identity is obtained by grouping the product of the two Gauss sums according to the sum of the field variables; the zero-sum term vanishes when the product character is nontrivial. Also \(z_{\psi\chi}=\overline{z_\psi}\). Consequently
\[
 K_l(\psi|_Q)=\frac{z_\psi^l+z_{\psi\chi}^l}{2}.
 \tag{15}
\]

[P] For all \(\psi\), including \(1,\chi\), define the auxiliary expression
\[
 Z_l(\psi)=
 \left(\frac{G_\chi}{r}\right)^l
       q^{-l}\tau(\psi)^l\overline{\tau(\psi\chi)}^{\,l}.
\]
For the nonexceptional characters this agrees with \(z_\psi^l\), and for the two exceptional characters its magnitude is at most one.

[P] Since \(x\in Q\), the two lifts of a character have the same value at \(x\). We can therefore rewrite (11), with an error \(O(1/M)\), as
\[
 H_l(x)=\frac{1}{2M}
       \sum_{\psi\in\widehat{\mathbb F_q^\times}}
          Z_l(\psi)\overline{\psi(x)}+O(1/M).
 \tag{16}
\]

[P] Open the Gauss sums in (16). The character orthogonality imposes
\(\prod_i u_i=x\prod_i v_i\). The complete sum in (16) before division by \(2M\) is, up to a unit scalar,
\[
 (q-1)q^{-l}
 \sum_{\substack{u_i,v_i\in\mathbb F_q^\times\\
                  \prod_i u_i=x\prod_i v_i}}
    \chi\left(\prod_i v_i\right)
    e\left(\sum_i u_i-\sum_i v_i\right),
 \tag{17}
\]
where \(e\) denotes the chosen additive character.

[C] By the normalized hypergeometric estimate of Section 3.1, the sum inside (17) has magnitude at most
\[
 lq^{l-1/2}\qquad(x\ne1).
\]
The two tuples are \(l\) copies of 1 and \(l\) copies of \(\chi\), which are disjoint since \(\chi\) is nontrivial. The normalized factor in Xi's definition is \(q^{-(2l-1)/2}\).

[P] Since \((q-1)/(2M)=r\), this proves (13).

[P] For (14), Parseval gives
\[
 \mathbb E_Q H_l\overline{H_j}
    =\frac{n}{M^2}\mathbb E_{t\in G}T_l(k(t))T_j(k(t)).
\]
The factor \(n/M^2=q/n\) tends to 2. By the arcsine limit, the second factor tends to
\[
 (2\pi)^{-1}\int_0^{2\pi}\cos(l\theta)\cos(j\theta)\,d\theta
 =\frac12 1_{l=j}.
\]
The same equidistribution gives
\(H_l(1)=(n/M)\mathbb E_t T_l(k(t))=o(r)\).
This proves (14). \(\square\)

[P: square scope] The proof of Lemma 3 uses finite-field hypergeometric estimates and holds also at square orders. Notice the significance of excluding \(x=1\) in (13); it will be handled explicitly in the rectangle argument.

### 4.3. Near-isometry lets us test just one side

[P] Suppose
\[
 |R(A,B)|\ge1-\epsilon,\qquad \epsilon=10^{-40}.
\]
Choose its sign \(\sigma\). By the cap and (12) with \(l=1\),
\[
 \mathbb E_Q \sigma s P_A\overline{P_B}
   =\frac{m}{M}|R(A,B)|\ge1-2\epsilon
\]
for sufficiently large \(q\). Since \(\|sP_A\|_2\le1\), we obtain
\[
 \|P_B-\sigma sP_A\|_2\le2\sqrt\epsilon.
 \tag{18}
\]
The same holds with \(A,B\) interchanged.

[P] This is the spatial version of R345 (6). We will use it against a bounded spatial multiplier, not against an unbounded fourth power.

[P] For \(l\ge1\), the elementary inequality
\[
 1-T_l(t)\le l^2(1-t),\qquad -1\le t\le1,
 \tag{19}
\]
follows from \(|\sin(lu)|\le l|\sin u|\), by writing \(t=\cos(2u)\).

[P] Let \(b_1,\ldots,b_L\) be fixed nonnegative real numbers. Define
\[
 S=\sum_l b_l,\qquad
 D=\sum_l l b_l,\qquad
 W=\sum_l l^2 b_l,\qquad
 J(x)=1_{\{x\ne1\}}\sum_{l=1}^L b_l\sigma^l H_l(x).
 \tag{20}
\]
Then
\[
 \|J\|_\infty\le D+o(1),\qquad
 \|J\|_2^2=\sum_l b_l^2+o(1).
 \tag{21}
\]
The deletion at \(1\) does not affect the second assertion because of (14) and \(n\asymp r^2\).

[P] Equations (12) and (19), and \(T_l(\sigma t)=\sigma^lT_l(t)\), give
\[
 \Re\mathbb E_Q J P_A\overline{P_B}
 \ge S-\epsilon W-o(1).
 \tag{22}
\]
Here the deletion error at \(x=1\) is
\[
 \frac mn\left|\sum_l b_l\sigma^l H_l(1)\right|=o(1),
\]
by (14), since \(m/n=O(1/r)\).

[P] Substituting (18) in (22), with Cauchy-Schwarz for the error, proves the central inequality of the round:
\[
 \boxed{
 S-\epsilon W-2\sqrt\epsilon D-o(1)
 \le\mathbb E_Q |J|\,|P_A|^2.
 }
 \tag{23}
\]
There is an identical inequality for \(P_B\).

[P] In particular it is not necessary to compare \(E(A)\) and \(E(B)\) with an error of order \(\sqrt\epsilon m^3\). The near-isometry is used **before** applying the spatial moment estimate.

[P: square scope] Everything through (23) is field-general. Exact circle rectangles satisfy (23); their functions \(P_A\) have high concentration on the circle and violate the moment hypotheses below.

### 4.4. A trimmed Fourier-moment exclusion

[P] Take \(b_l=1/L\) for \(1\le l\le L\), so \(S=1\), \(W\le L^2\), \(D\le L\). Suppose
\[
 P_A=U+V,\qquad \|U\|_4\le C,\qquad \|V\|_2\le t.
\]
Then (21) and Cauchy-Schwarz give
\[
 \begin{split}
 \mathbb E |J||P_A|^2
 &\le \mathbb E |J||U|^2
       +\|J\|_\infty\|P_A-U\|_2(\|P_A\|_2+\|U\|_2)\\
 &\le \frac{C^2}{\sqrt L}+Lt(2+t)+o(1).
 \end{split}
\]
In the first line we used the pointwise inequality
\(\big||P_A|^2-|U|^2\big|\le|P_A-U|(|P_A|+|U|)\).

[P] Combining with (23) establishes the following general necessary condition:
\[
 \boxed{
 1-\epsilon L^2-2\sqrt\epsilon L
 \le \frac{C^2}{\sqrt L}+Lt(2+t)+o(1).
 }
 \tag{24}
\]

[P] For \(\mathcal C_{\rm tr}\), use \(C=4\), \(t=10^{-6}\), \(L=4096\). The right side is at most
\[
 \frac{16}{64}+4096\cdot10^{-6}(2+10^{-6})+o(1)
 <0.259+o(1),
\]
while the left side tends to a number greater than \(0.99\). This proves (9) on \(\mathcal C_{\rm tr}\).

[P] For the individual-energy statement (10), suppose \(E(A)\le10^5m^2\). Take \(U=P_A\), \(t=0\), \(C^2=\sqrt{10^5}\), \(L=10^8\). Then (24) gives
\[
 1-10^{-24}-2\cdot10^{-12}
 \le\sqrt{10^5}/10^4+o(1)<0.032+o(1),
\]
which is impossible. Apply the argument also to \(B\).

[P] Thus (10) is proved for each side separately. Unlike R345 (38), the assertion does not become ineffective if the other side has energy much larger than \(m^2\).

[P: stronger qualitative consequence] Let \(q\to\infty\) along any sequence of near-maximal rectangles, with \(1-|R|\to0\). For every fixed \(C<\infty\) there is \(t_C>0\) such that eventually
\[
 \inf_{\|U\|_4\le C}\|P_A-U\|_2\ge t_C,
 \qquad
 \inf_{\|U\|_4\le C}\|P_B-U\|_2\ge t_C.
 \tag{25}
\]
For instance, take an integer \(L\ge16C^4+1\) and \(t_C=1/(10L)\) in (24).

[P] Equivalently, the squared Fourier magnitudes on **both** sides must fail uniform integrability along a near-maximal sequence. Indeed, if the family \(|P_A|^2\) were uniformly integrable, truncation at a sufficiently large fixed height would give arbitrarily small \(L^2\) error and a fixed \(L^4\) norm. To justify that last implication quantitatively one must be careful: the permissible error \(t_C\) in (25) depends on \(C\). Plain uniform integrability alone only guarantees an error tending to zero, not the rate \(t_C\). Thus the justified conclusion is (25), **not** the asserted equivalence with failure of uniform integrability. I do not use that equivalence.

[P: square scope] This is again field-general, and is compatible with \(|P_A|^2=m1_Y\) on the exact square obstruction.

### 4.5. The third-moment exclusion

[P] To obtain the third rather than fourth spatial moment, choose harmonic weights
\[
 b_l=\frac1l,\qquad 1\le l\le L,\qquad L=10^{17}.
\]
All these parameters are fixed before the field limit. The very large cutoff is used to obtain an explicit constant at the \(10^{-40}\) deficit requested by JR, rather than any practical finite-field threshold.

[P] Now
\[
 S=\sum_{l=1}^L\frac1l>\log L,\qquad
 D=L,\qquad W=L(L+1)/2.
\]
Consequently the left side of (23) is greater than \(39\) for all sufficiently large \(q\): indeed
\(\log(10^{17})>39.14\), \(2\sqrt\epsilon L=0.002\), and \(\epsilon W<10^{-6}\).

[P] We need a bound on the third moment of \(J\). The estimates (13)-(14) give more than the \(L^2\)-\(L^\infty\) interpolation for a single block: we can split the harmonic series at any block boundary.

**Lemma 4.** [P] For these weights and for all sufficiently large \(q\),
\[
 \mathbb E_Q|J|^3\le1700.
 \tag{26}
\]

#### Proof

[P] For each integer \(0\le j\le L\), let \(J_{\le j}\) and \(J_{>j}\) denote the corresponding parts of (20). Because the list of cutoffs is finite, (13)-(14) yield simultaneously, for \(1\le j<L\),
\[
 \|J_{\le j}\|_\infty\le1.01j,\qquad
 \|J_{>j}\|_2^2\le1.01/j.
 \tag{27}
\]
The bound for the tail follows from
\(\sum_{l>j}l^{-2}\le1/j\). We may also assume
\(\|J\|_\infty\le1.01L\).

[P] For \(6\le u\le1.01L\), put \(j=\lfloor u/3\rfloor\). Then \(j\ge2u/9\): for \(6\le u<9\) this follows from \(j=2\), and beyond that from \(j\ge u/3-1\).

[P] The event \(|J|>u\) implies
\[
 |J_{>j}|>(1-1.01/3)u.
\]
Chebyshev and (27) consequently give
\[
 \Pr_Q(|J|>u)
 \le\frac{1.01}{(2u/9)(1-1.01/3)^2u^2}
 <\frac{11}{u^3}.
 \tag{28}
\]

[P] Integrating \(3u^2\Pr(|J|>u)\) gives
\[
 \mathbb E|J|^3\le216+
                   33\log(1.01L/6)<1700.
\]
This proves the lemma. \(\square\)

[P] Apply Holder's inequality to (23):
\[
 39
 <(\mathbb E|J|^3)^{1/3}
          (\mathbb E|P_A|^3)^{2/3}.
\]
By Lemma 4,
\[
 \mathbb E|P_A|^3>\left(\frac{39^3}{1700}\right)^{1/2}>5.
 \tag{29}
\]
The same argument works for \(B\).

[P] This proves (9) on \(\mathcal C_3\) and completes the proof of Theorem 2. \(\square\)

[P: general form] The argument also gives the following qualitative statement, with no specified deficit threshold:
\[
 \boxed{
 |R(A,B)|\longrightarrow1
 \quad\Longrightarrow\quad
 \min\{\mathbb E|P_A|^3,\mathbb E|P_B|^3\}
       \longrightarrow\infty.
 }
 \tag{30}
\]

[P] To verify the quantifiers, fix \(L\), first send \(q\to\infty\) and the rectangle deficit to zero. Equation (23) has left side tending to \(\sum_{l\le L}1/l\); Lemma 4's proof gives an upper bound \(216+33\log(1.01L/6)\) for the third moment of the test multiplier. This forces a lower bound tending to infinity with \(L\) for the two third moments. Only after this conclusion for each fixed \(L\) need we choose a larger fixed \(L\).

[P] In particular this is a spatial third-moment exclusion, not a claim of pointwise repulsion for individual Jacobi sums.

[P: square scope] The third-moment bound is field-general. The exact square example has
\(\mathbb E|P_A|^3=\sqrt m\), as required by (30).

### 4.6. Size and nonvacuity of the named class

#### 4.6.1. Generic sets

[P] For a uniform \(m\)-element subset \(A\) of the cyclic group of order \(n\sim2m^2\),
\[
 E(A)/m^2\longrightarrow 5/2
 \quad\hbox{in probability}.
 \tag{31}
\]

[P] Here is a proof including the repeated-coordinate terms. Count ordered solutions of \(a+b=c+d\). The solutions with \((c,d)=(a,b)\) or \((b,a)\) contribute exactly \(2m^2-m\).

[P] Among the remaining solutions the ones with fewer than four distinct coordinates number \(O(n^2)\) with three distinct coordinates and \(O(n)\) with two distinct coordinates in the ambient group. This follows by choosing the repeated value and one additional value; in the exceptional two-value case \(2x=2y\) each \(x\) has at most two choices of \(y\). Their expected contribution is
\[
 O(n^2(m/n)^3+n(m/n)^2)=O(m).
\]

[P] For quadruples with all four distinct, there are \(n^3+O(n^2)\) ambient solutions, and each occurs with probability \((m)_4/(n)_4\), where \((x)_k\) denotes the falling factorial. Their expected number is
\[
 (1+o(1))m^4/n=(1/2+o(1))m^2.
\]

[P] To bound their variance, use the indicators of the ambient quadruples. Indicators for disjoint quadruples have nonpositive covariance by sampling without replacement. Pairs of quadruples sharing \(i=1,2,3\) distinct coordinates are \(O(n^{6-i})\) in number: after imposing the shared positions the two sum equations are independent, since each has an unshared coordinate with coefficient \(\pm1\). Their joint inclusion probabilities are \(O((m/n)^{8-i})\). For \(i=4\) there are \(O(n^3)\) pairs, with joint probabilities \(O((m/n)^4)\). Thus the variance is \(O(m^3)\). Chebyshev's inequality and the expectation bound for the repeated-coordinate contributions prove (31).

[P] By (7) and Cauchy-Schwarz,
\[
 \mathbb E|P_A|^3\le
 \big(\mathbb E|P_A|^2\mathbb E|P_A|^4\big)^{1/2}
 =\sqrt{E(A)/m^2}.
\]
This is below 5 with probability tending to one. In addition \(E(A)/m^3\to0\) in probability.

[P] Therefore the class \(\mathcal C_{\rm LE}\) in (8) contains a generic \(m\)-set with probability tending to one, and Theorem 2 applies to a generic rectangle.

[P: scope correction against the brief] Already R345 (38) excludes a generic rectangle in this precise probabilistic sense, since its mixed energy is \(O(m^2)\) with probability tending to one. I have not counted the probabilistic observation itself as the advance. The new scope is the one-sided and trimmed exclusion, and the next construction shows a range not covered by that earlier estimate.

#### 4.6.2. A family with energy much larger than \(m^2\) and no bounded-energy positive-density subset

[P] We prove that for every sufficiently large cyclic group in the regime \(n\sim2m^2\) there is an \(m\)-set in \(\mathcal C_{\rm LE}\) of energy at least \(c m^{5/2}\) for an absolute \(c>0\). More specifically, we can require both sides of the rectangle to have all their differences in an interval of length \(O(m^{3/2})\).

[P] Identify \(G\) with \(\mathbb Z/n\mathbb Z\), and choose the interval
\[
 I=\{0,1,\ldots,N-1\},\qquad N=\lceil m^{3/2}\rceil.
\]
For large \(m\), \(2N<n\). Take a uniform \(m\)-subset \(A\) of \(I\).

[P] Let
\[
 V(x)=\mathbb E_A P_A(x)
       =\frac{\sqrt m}{N}\sum_{a\in I}a(x),
 \qquad U=P_A-V.
\]
By orthogonality,
\[
 \|V\|_2^2=\frac mN\longrightarrow0.
 \tag{32}
\]

[P] We claim there is an outcome with \(\|U\|_4\le4\). The following elementary bound suffices. For a sample of \(m\) distinct members of a population of complex numbers of modulus at most 1, denote the sum minus its expectation by \(Z\). Then
\[
 \mathbb E|Z|^4\le 128m^2.
 \tag{33}
\]

[P] To prove (33), expose the sampled elements successively in a uniformly random permutation. For the real part of the sum, two possibilities for the next exposed element can be coupled by exchanging the two elements in the remaining permutation. The resulting sums differ by at most 2, so the martingale difference, conditionally on the past, has mean zero and range length at most 2.

[P] For a real mean-zero variable of range length at most 2, convexity of the exponential between the two endpoints gives a moment-generating function at most \(\exp(t^2/2)\). One verification is to differentiate the logarithm of the moment-generating function twice: the second derivative is the variance under the exponentially tilted probability law, at most 1 for any variable of range length 2. The value and first derivative at zero vanish for the logarithm. Integration gives the asserted bound. Iterating conditional expectations and minimizing the exponential Markov bound gives
\[
 \Pr(|\Re Z|\ge u)\le 2e^{-u^2/(2m)}
\]
and the same estimate for \(\Im Z\). Thus
\[
 \Pr(|Z|\ge u)\le4e^{-u^2/(4m)}.
\]
Integration of \(4u^3\) times this last bound gives \(128m^2\), proving (33).

[P] Apply (33) pointwise to the population \((a(x))_{a\in I}\) and average over \(Q\). We get
\[
 \mathbb E_A\|U\|_4^4\le128.
\]
In particular an outcome with \(\|U\|_4\le4\) exists. By (32), that outcome belongs to \(\mathcal C_{\rm tr}\) eventually.

[P] Its energy is also \(o(m^3)\). Indeed \(\|V\|_\infty\le\sqrt m\), and hence
\[
 \|V\|_4^4\le m\|V\|_2^2=m^2/N.
\]
Using \(|u+v|^4\le8(|u|^4+|v|^4)\) and (7) gives
\[
 E(A)\le8m^2(256+m^2/N)=O(m^{5/2}).
 \tag{34}
\]

[P] Conversely, every subset \(C\subseteq A\) of size at least \(\gamma m\) satisfies
\[
 E(C)\ge\frac{|C|^4}{|I-I|}
       \ge\frac{\gamma^4m^4}{2N-1}.
 \tag{35}
\]
In particular \(E(A)\asymp m^{5/2}\), and no positive-density subset has energy \(O(m^2)\). Two sets \(A,B\) constructed this way also have mixed energy at least \(m^4/(2N-1)\).

[P] Thus these examples are excluded by Theorem 2, but not by the R345 mixed-energy estimate, even after passing to arbitrary fixed positive-density subrectangles and trying to apply the rare-arc counting argument to those subrectangles.

[P] The construction works more generally with \(N/m\to\infty\) and \(N=o(m^2)\). In this case the same argument gives
\[
 E(A)\asymp m^4/N,\qquad E(A)/m^3\to0,
\]
and the trimmed criterion holds eventually. Thus the normalized energy can tend to zero arbitrarily slowly within this family.

[P] One can even take \(N=Dm\) for a sufficiently large **fixed** \(D\). In that case (32) gives \(\|V\|_2\le D^{-1/2}\), so \(D\ge10^{12}\) suffices for the trimmed hypothesis. The same computation gives
\[
 \frac{m^3}{2D}\le E(A)\le \frac{8m^3}{D}+O(m^2).
\]
This last example illustrates the reach of the trimmed inequality, but is not the basis for claiming a low-energy-class result.

[P: square scope] The entire construction is group-theoretic. Theorem 2 excludes these low-energy examples at both primes and squares.

### 4.7. A separate prime-specific input: conditional products of spatial samples

[P] Here is another necessary condition, based on R342 B2, that is not used in Theorem 2. It is intended for the remaining cases in which the Fourier mass has large peaks.

[P: definitions] Use the probability laws on \(Q\)
\[
 \pi_A(x)=\frac{|P_A(x)|^2}{n},\qquad
 \pi_B(x)=\frac{|P_B(x)|^2}{n}.
\]
Let \(X,Y\) be independent with these laws. Define the ratio \(Z=Y/X\). For each \(z\in Q\), define
\[
 c(z)=\sum_{x\in Q}\pi_A(x)\pi_B(zx).
\]
Thus \(c\) is the probability law of \(Z\). If \(c(z)>0\), let
\[
 \nu_z(x)=\frac{\pi_A(x)\pi_B(zx)}{c(z)}.
 \tag{36}
\]
This is the conditional law of \(X\) given \(Z=z\).

[P] For \(v=\lfloor1.03r\rfloor\) define the concentration statistic
\[
 \mathcal D_v(A,B)=
 \sum_{z:c(z)>0}c(z)
       \left(1-\max_{\substack{S\subset Q\\|S|\le v}}\nu_z(S)\right).
 \tag{37}
\]
Only the Fourier magnitudes and the group operation occur in this statistic. It is unchanged if the Paley sign is replaced by an unrelated sign. In particular it is not a reformulation of the JR average.

**Theorem 5 (conditional product test).** [P, conditional on the agent-accepted R342 B2] For every sufficiently large prime \(p\equiv1\bmod4\), and all \(A,B\) of size \(m\),
\[
 \boxed{
 |R(A,B)|
 \le 0.995+2\sqrt{\mathcal D_v(A,B)}
                      +\mathcal D_v(A,B).
 }
 \tag{38}
\]
In particular,
\[
 \mathcal D_v(A,B)\le10^{-6}
       \quad\Longrightarrow\quad |R(A,B)|<0.998.
 \tag{39}
\]

#### Proof

[P] For each \(z\in Q\) define a field vector, extended by zero off \(Q\), by
\[
 F_z(x)=P_A(x)\overline{P_B(zx)}.
\]
In this subsection field-vector norms and inner products are unnormalized. Let \(T_{xy}=\chi(x-y)/r\).

[P] The character eigenvalue relation on \(Q\) is
\[
 T_Q j=k(j)j.
\]
Indeed \(y=xu\) gives
\(\chi(x-y)=\chi(1-u)\) for \(x\in Q\). Thus \(T_Q\) is multiplicative convolution with the genuine ratio kernel.

[P] Expand
\[
 F_z(x)=\frac1m\sum_{a\in A,b\in B}
                         \overline{b(z)}(a-b)(x).
\]
Average its quadratic form over \(z\in Q\). Character orthogonality in \(z\) first forces the two \(b\)'s equal, and orthogonality in \(x\) then forces the two \(a\)'s equal. We obtain
\[
 \mathbb E_z\langle F_z,TF_z\rangle=nR(A,B),
 \qquad
 \mathbb E_z\|F_z\|_2^2=n.
 \tag{40}
\]
There is no difference multiplicity loss in (40).

[P] From the definition of \(\pi_A,\pi_B\),
\[
 \|F_z\|_2^2=n^2c(z),\qquad
 \frac{|F_z(x)|^2}{\|F_z\|_2^2}=\nu_z(x)
 \quad(c(z)>0).
\]
Therefore (40) can equivalently be written
\[
 R(A,B)=\sum_{z:c(z)>0}c(z)
                  \frac{\langle F_z,TF_z\rangle}{\|F_z\|_2^2}.
 \tag{41}
\]

[C] `research/gpt-weighted-redei-342.md`, Section 4.4, equation (4), states that for sufficiently large eligible primes and \(0\le h\le1\) on the whole field with \(\sum h\le1.03r\),
\[
 \|\operatorname{diag}(\sqrt h)T\operatorname{diag}(\sqrt h)\|
 \le0.995.
\]
In particular it applies to the indicator of any \(S\subseteq Q\) of size at most \(v\), not just to a set in \(D_+\). Agent acceptance for the support form, and the large-prime qualification for the mask form, are recorded in `coordination/checkpoints/round-342.md`.

[P] For each \(z\), choose the \(v\) largest coordinates in magnitude of \(F_z\), or its entire support if smaller. Let
\[
 t_z^2=1-\max_{|S|\le v}\nu_z(S).
\]
Write the corresponding unit vector \(F_z/\|F_z\|_2=g_z+h_z\) as the part on that set and its complement. By B2, the contraction of \(T\), and Cauchy-Schwarz,
\[
 \begin{split}
 \left|\frac{\langle F_z,TF_z\rangle}{\|F_z\|_2^2}\right|
 &\le0.995(1-t_z^2)+2t_z\sqrt{1-t_z^2}+t_z^2\\
 &\le0.995+2t_z+t_z^2.
 \end{split}
\]
Average in (41) and use
\(\sum c(z)t_z\le(\sum c(z)t_z^2)^{1/2}\).
This proves (38). Equation (39) follows by arithmetic. \(\square\)

[P: exact square failure] The construction in Section 2.1 with \(A=v_0+H,B=H\) has \(\pi_A=\pi_B\) uniform on \(Y\) of size \(r+1\). Thus every nonempty conditional law \(\nu_z\) is uniform on \(Y\), and
\[
 \mathcal D_{\lfloor1.03r\rfloor}(A,B)=0
\]
for \(r\ge34\). But \(|R|=1\). The field-general identities (40)-(41) remain true; precisely the B2 invocation fails.

[P] This conditional-product extraction does not require the flatness of a character on a subgroup, an almost-period subgroup, integrality, or the mod-2 argument of R345. It accommodates arbitrary complex amplitudes because B2 does.

### 4.8. A low-energy combinatorial specialization of the prime-specific test

[P] The following specialization permits checking the test on subsets and subgroups in the **character group** before evaluating any Jacobi sums.

**Corollary 6.** [P, using B2] Suppose \(H_1,H_2\le G\) satisfy
\[
 \frac{n}{|H_1+H_2|}\le1.03r.
 \tag{42}
\]
If \(A\) is a union of \(H_1\)-cosets and \(B\) is a union of \(H_2\)-cosets, both of size \(m\), then at sufficiently large eligible primes
\[
 |R(A,B)|\le0.995.
 \tag{43}
\]
More generally, let \(A_0\subseteq A\) and \(B_0\subseteq B\) be such nonempty unions, not necessarily of the same size. Then
\[
 |R(A,B)|\le1-0.005\,\frac{|A_0||B_0|}{m^2}.
 \tag{44}
\]

#### Proof

[P] For nonempty character sets of arbitrary sizes use \(P_{A_0}=|A_0|^{-1/2}\sum_{a\in A_0}a\), and similarly for \(B_0\). The argument of (40)-(41) is unchanged, with the normalized rectangle average now divided by \(|A_0||B_0|\).

[P] By coset orthogonality the two spatial supports are contained in \(H_1^\perp\) and \(H_2^\perp\), respectively. Each product \(F_z\) is supported in
\[
 H_1^\perp\cap z^{-1}H_2^\perp.
\]
If nonempty, this is a coset of \((H_1+H_2)^\perp\) and has size \(n/|H_1+H_2|\). Thus B2 applies to every nonzero product, proving (43) for the corresponding normalized rectangle.

[P] To obtain (44), use the entry cap on the complement of \(A_0\times B_0\) and (43) on that subrectangle. \(\square\)

[P: scope] The hypotheses in (44) do not require overlaps close to \(m\), or that \(H_1,H_2\) have orders comparable to \(m\). They apply even to partially occupied blocks. When \(|H_1+H_2|\) is much larger than \(m\), an elementary coset average already gives a saving \(M/|H_1+H_2|\); it is the window near \(M\) in which the B2 argument improves on that elementary bound.

[P] One may also see (43) directly by averaging each coset pair and applying B2 to a character on \((H_1+H_2)^\perp\). The point of Theorem 5 is that its hypothesis is not confined to such exact coset supports.

[P: square scope] Taking \(H_1=H_2=H\) in Section 2.1 gives \(|H_1+H_2|=m\) and violates (43), as it must.

## 5. Cited inputs, status, and gaps

### 5.1. Dependency table

| Input | Status and use |
|---|---|
| Character orthogonality and \(T_Qj=k(j)j\) | [P] Derived above, as in `research/gpt-campaign-target-345.md`, Section 4.1. Field-general. |
| Entry cap and normalized convolution | [C/P] `research/gpt-campaign-target-345.md`, Section 4.1, equations (1)-(2); also follows from \(T^2=I-J/q\) and compression. Field-general. |
| Near-isometry | [P] Equation (18), the spatial version of R345 (6). Field-general. |
| Jacobi-angle equidistribution | [C] Xi, Theorem 1.1, Section 3.1 above; equivalently the fixed-shift use recorded in `research/fourier.md`. Field-general. |
| Hypergeometric Fourier bound | [C] Xi, Lemma 2.2, citing Katz, *Exponential Sums and Differential Equations*, Theorem 8.4.2, as specified in Section 3.1. Used in (13) only away from \(x=1\). Field-general. |
| Balanced subgroup classification | [C] Pomerance-Ulmer, Theorem 3.2, used only for the exact square statement, Proposition 1. |
| R342 B2 | [C] `research/gpt-weighted-redei-342.md`, Section 4.4 (4); agent acceptance in `coordination/checkpoints/round-342.md`. Used in Theorem 5 and Corollary 6. False at squares. |
| R342 Corollary F | [C] `research/claude-weighted-wronskian-342.md`, Section 4.3, with correction C1 from `research/claude-independent-audit-campaign-target-345.md`, Section 1. Not needed for Theorems 2 or 5. |
| R341 | [C] The minor input behind B2 is described in `research/gpt-weighted-redei-342.md`, Section 4.1 and Section 5. It is not invoked independently. |

[P] For completeness, the cap can be checked without a Jacobi-sum formula: for distinct field points \(x,y\), the substitution \(u=(z-x)/(z-y)\) gives
\(\sum_z\chi((x-z)(y-z))=-1\), whereas the diagonal sum is \(q-1\). Consequently \(T^2=I-J/q\), and the multiplicative character eigenvalues of the compression \(T_Q\) have absolute value at most one.

[C] As stated in its appended source, Corollary F assumes \(K\ge1/\sqrt2\), \(p\ge17\), and a nonzero \(f:\mathbb F_p\to\{-1,0,1\}\) of support size at most \(\min(K\sqrt p,(p+1)/2)\), with conclusion
\[
 \frac{\langle f,Tf\rangle}{\|f\|_2^2}
 \le \left(1-\frac1{4K^2}+\frac{7K}{\sqrt p}\right)^{1/2}.
\]
It is one-sided as stated. The nonsquare dilation in the R345 audit is needed for the absolute-value form.

[P] The new field-general proof does not assume this flat signed statement and does not assume B2. The new prime-specific proof uses B2 only, not a hypothetical extension to support \(K\sqrt p\) for every fixed \(K\).

### 5.2. What is new relative to R345 Section 4.8

[P] R345 (38) uses the implication
\[
 |R|\text{ near }1
 \quad\Longrightarrow\quad
 \sum_t d_A(t)d_B(t)\gg m^2
\]
with a large fixed implied constant. This is valid; it is not a bound on the smaller individual energy.

[P] The direct comparison in the withdrawn portion of that proof has the scale problem
\[
 \left|\,\|P_A\|_4^4-\|P_B\|_4^4\,\right|
       \lesssim \sqrt\epsilon\,m
\]
from just the \(L^2\) closeness of the functions and their trivial \(L^\infty\) bounds. This does not give an \(O(1)\) bound on the difference of their normalized fourth moments.

[P] The replacement here is to pay an \(L^\infty\) bound for a **test multiplier of fixed harmonic cutoff**, rather than for the character sum \(P_A\) or \(P_B\). Its bound is independent of \(m\). That is what makes it possible to use (18) before applying the one-sided moment estimate.

[P] The logarithmically weighted test additionally produces the spatial \(L^3\) condition; the trimmed form handles examples with much larger fourth moments. Neither conclusion follows by replacing the difference law by the uniform distribution.

### 5.3. Exact remaining low-energy gap

[P] The full low-energy hypothesis is
\[
 \mathbb E|P_A|^4,\ \mathbb E|P_B|^4\le\eta m.
 \tag{45}
\]
This does not bound either of the third moments by a fixed constant: the elementary bound from (45) is \(\sqrt{\eta m}\). Nor does it force the trimmed condition (24).

[P] More explicitly, (24) demands that for some fixed \(L\)
\[
 \frac{\|U\|_4^2}{\sqrt L}
       +L\|P_A-U\|_2(2+\|P_A-U\|_2)
 <1-\epsilon L^2-2\sqrt\epsilon L
 \tag{46}
\]
with a fixed positive margin. The energy condition supplies at best the first term \(\sqrt{\eta m/L}\) when \(U=P_A\). For each fixed \(L\) this eventually exceeds 1. Choosing \(L\) depending on \(m\) to repair it makes the \(\epsilon L^2\) term ineffective at fixed deficit.

[P] This is a genuine missing implication, not a problem with the order of the limit in the equidistribution theorem. The multiplier estimates would still have this limitation even if their finite-field errors vanished identically.

[P] To illustrate the separation, suppose \(G\) has a subgroup \(H\) of size \(h\mid m\), and let \(A\) be the union of \(m/h\) cosets whose quotient set \(I\) has \(E(I)\le C(m/h)^2\). Then
\[
 E(A)=h^3E(I)\le C h m^2,
 \qquad \operatorname{supp}P_A\subseteq H^\perp.
\]
If \(h\to\infty\) and \(h=o(m)\), the normalized energy tends to zero. Nevertheless,
\[
 \mathbb E|P_A|^3\ge\sqrt h,
\]
by Holder on a support of density \(1/h\). Moreover, for every fixed \(C_0\) and every \(\|U\|_4\le C_0\),
\[
 \|P_A-U\|_2
 \ge1-\|1_{H^\perp}U\|_2
 \ge1-C_0h^{-1/4}.
 \tag{47}
\]
Thus the trimmed test fails decisively on this type of low-energy input.

[P] These assertions are conditional only on the indicated subgroup and quotient-set sizes for the groups in question; they do not posit the existence of a cofinal prime sequence with any prescribed divisor pattern. They demonstrate the scale limitation of the analytic inequality.

[P] The prime-specific product test also does not automatically eliminate this situation. With \(A,B\) using the same \(H\), the products are supported on a subgroup of size \(n/h\), which can be much larger than \(1.03r\). Whether their mass further concentrates enough for (38) is an additional question.

### 5.4. A necessary concentration constraint for every surviving rectangle

[P] Theorem 5 actually implies a quantitative necessary condition without any Fourier-moment hypotheses. From (38), if \(|R|\ge1-\epsilon\), then
\[
 \sqrt{\mathcal D_v(A,B)}
 \ge \sqrt{1.005-\epsilon}-1,
\]
so in particular
\[
 \boxed{\mathcal D_v(A,B)>6\cdot10^{-6}}
 \tag{48}
\]
for \(\epsilon=10^{-40}\).

[P] Combining the results of this round with the recorded R345 theorem, every surviving prime rectangle at the JR deficit must meet all of the following requirements:
\[
 \begin{gathered}
 10^5m^2<\min(E(A),E(B))
             \le\max(E(A),E(B))<0.501m^3,\\
 \min(\mathbb E|P_A|^3,\mathbb E|P_B|^3)>5,\\
 \inf_{\|U\|_4\le4}\|P_A-U\|_2>10^{-6},
 \qquad
 \inf_{\|U\|_4\le4}\|P_B-U\|_2>10^{-6},\\
 \mathcal D_{\lfloor1.03r\rfloor}(A,B)>6\cdot10^{-6}.
 \end{gathered}
 \tag{49}
\]
The common almost-period subgroup restrictions of R345 (4) apply as well.

[C] Only the upper energy and almost-period assertions in this list use the earlier Theorem R345, with the one-sided Corollary F corrected as in its audit. The last condition uses B2. The other conditions are the field-general conclusions of this round.

[P] The square circle obstruction satisfies the lower moment and lower energy conditions, but violates both the recorded upper energy bound and the new conditional-product requirement (48).

### 5.5. What this does not prove

[N] The full statement (LE) remains open. There is no argument here that a low-energy set must have a bounded third Fourier moment, a suitable trimmed decomposition, or a product distribution meeting (39). Equations (45)-(47) show why that would require additional work.

[N] The general near-maximal square question remains open. The exact classification is not a stability theorem. In particular it would be incorrect to use Proposition 1 to justify a wholly field-general proof of (LE).

[P] No refutation or barrier of type (B) is claimed. The square examples are not such a barrier: their energies are high, and both R342 arithmetic inputs fail on the relevant square configurations.

[P] There is no proved implication from this named-class result to S1 for every probability law. The convex-hull argument of `research/gpt-campaign-target-345.md`, Section 4.7, requires a bound for **every pair** of \(m\)-sets. A bound for the class in (8) alone is insufficient. Thus C24, U(c), (G) and Conjecture 26 receive no payment.

## 6. Remaining test and finite diagnostic

### 6.1. A residual question suggested by the two extractions

[N: open question, not a claim of equivalence] For a fixed large \(C\) and a fixed small \(t>0\), one may ask for an arithmetic description of rectangles for which both
\[
 \inf_{\|U\|_4\le C}\|P_A-U\|_2>t,\qquad
 \inf_{\|U\|_4\le C}\|P_B-U\|_2>t
\]
and
\[
 \mathcal D_{\lfloor1.03r\rfloor}(A,B)>6\cdot10^{-6}.
\]
In the low-energy range the first pair of conditions requires a significant Fourier tail, while the latter condition ensures that products of the two spatial laws do not almost always fit on the B2 scale.

[P] The two conditions are not incompatible for purely measure-theoretic reasons. For example, a probability law uniform on a subgroup of size \(v\gg r\), \(v=o(n)\), has a spatial square-root density whose third moment diverges, and its conditional ratio laws are each uniform on that subgroup. Its conditional escape statistic is \(1-O(r/v)\). Further use of the character-set or Paley structure is necessary.

[N] I do not have a reason to assert that one additional round can settle this residual question. In particular an arbitrary concentration-versus-diffusion dichotomy for probability laws would not suffice.

### 6.2. Finite diagnostic at \(p\le10^4\)

[N: proposed, not executed] The following check uses an adapted version of the alternating searches described in `research/claude-independent-audit-campaign-target-345.md`, Section 6. The supplied prompt includes descriptions and results of the scripts but does not include their source bodies, so I do not claim to have executed them.

1. Use \(p=4001,9973\), with \(m=31,49\), respectively. Order \(Q\) by the powers of a generator. Obtain \(k\) by a discrete Fourier transform of \(s\) divided by \(r\).
2. For random and alternating-optimized \(A,B\), compute \(P_A,P_B\) by discrete Fourier transforms divided by \(\sqrt m\). Record the third moments, fourth moments and maximum spectral heights.
3. For the trimmed test, the exact distance to the \(L^4\) ball can be computed by a one-dimensional search. For a given multiplier \(\lambda\ge0\), let the magnitude \(u_x\) be the nonnegative root of
   \[
   u_x+\lambda u_x^3=|P_A(x)|.
   \]
   Give \(U(x)\) the phase of \(P_A(x)\), and choose \(\lambda\) such that \(\mathbb E u_x^4=C^4\) if the untrimmed function exceeds that norm. This is the unique projection by the convex first-order optimality condition; the factor of two in the Lagrange multiplier is absorbed into \(\lambda\).
4. For each cyclic shift \(z\), form the array
   \[
   w_z(x)=\pi_A(x)\pi_B(zx).
   \]
   Subtract the sum of its largest \(v=\lfloor1.03r\rfloor\) entries from its total. Summing these differences over \(z\) gives \(\mathcal D_v(A,B)\) directly, with no division by small \(c(z)\).
5. Compute the product Rayleigh quotients and verify the exact identity (40). For a smaller cutoff \(L=4,8,16\), compute \(H_l\) directly and check (12), (22) with the actual floor and deletion errors, and (23) with the actual near-isometry norm in place of \(2\sqrt\epsilon\).
6. As controls, use the norm-one circle rectangles at \(q=31^2,43^2,59^2,67^2\). The statistic \(\mathcal D_v\) must be zero there, while the exact product quotients have absolute value one.

[P] The asymptotic numerical constants in the proof of Theorem 2 deliberately involve enormous fixed harmonic lists. Small-prime experiments cannot certify those asymptotic thresholds. The purpose of the reduced-cutoff calculation is to check identities and see which concentration statistic is informative at finite sizes.

[N] A modest follow-up experiment could also measure the conditional statistic for low-energy unions of cosets with growing quotient patterns and for subsets of character intervals of length substantially larger than \(m\). It would diagnose the remaining gap, not decide (LE).

## Verdict

[P] **Outcome (A), named-class branch.** Theorem 2 proves a fixed loss at the JR deficit whenever either character set has third absolute spatial Fourier moment at most 5, or admits the explicit trimmed Fourier decomposition in (8). The class contains the generic rectangle and includes low-energy rectangles with mixed energy \(\asymp m^{5/2}\), for which every positive-density subrectangle still has mixed energy \(\gg m^{5/2}\). The proof also establishes a separate individual-energy lower bound, repairing the missing one-sided inference of R345 Section 4.8.

[P] **Additional prime-specific result.** Equations (40)-(41) express a Jacobi rectangle as an average of genuine Paley Rayleigh quotients of products of translated spatial character sums. R342 B2 then proves the conditional-product loss (38). This step fails exactly at the square circle, even though the product identity itself remains valid there.

[P] **Square control.** Both known extremal constructions have energy asymptotic to \(m^3\). Proposition 1 rules out all low-energy exact maximal rectangles at sufficiently large ordinary prime squares. The extension to near maximality at squares is an explicit unresolved gap.

[N] **Stop-rule outcome:** the positive named-class condition of the mission is met, and there is also a new extraction using an input that fails at squares. I recommend independent audit of the hypergeometric normalization in Lemma 3, the one-sided inequality (23), the logarithmic cutoff in Lemma 4, and the conditional-product normalization (40). I do not recommend treating the surviving low-energy range as a routine intermediate-energy problem. Full (LE), JR, S1, (G), and the near-maximal square question remain open.

Sources
-  (https://arxiv.org/pdf/1204.6705)
-  (https://arxiv.org/pdf/1809.04286)
- # On the distribution of multivariate Jacobi sums (https://arxiv.org/pdf/2005.14358?utm_source=openai#page=1)
- Bilinear forms with Kloosterman sums and applications (https://annals.math.princeton.edu/2017/186-2/p02?utm_source=openai)
- Bilinear forms with trace functions (https://arxiv.org/abs/2511.09459?utm_source=openai)
- THE CONGRUENCE x1x2 ≡x3x4 (mod m) AND MEAN VALUES (https://www.math.ksu.edu/~cochrane/research/xyequvmodm.pdf#page=2)
