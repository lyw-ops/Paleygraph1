# R341 line B: direction theorems at primes; claimed proof of C25 and M1 by a Redei-remainder minor (unaudited)

Worker: GPT Astra (gpt-6.2-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator through .paley-local/openai_research.py on 2026-12-10. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-341-gpt-direction-theorems-raw-output.md. Brief: coordination/missions/round-341/gpt-direction-theorems-341.brief.md.

---

## 1. Verdict

[P] **C25, outcome (A).** For \(m=\lfloor0.99\sqrt p\rfloor\), every \(m\)-set \(A\subset\mathbb F_p\) satisfies the R331 capped direction inequality for all sufficiently large primes \(p\equiv1\pmod4\). In fact the lower bound is \((4.801-o(1))mp\), against the required \(2m^3\).  
[P] The first step is a full-rank statement at the horizontal direction for a matrix of high coefficients of Rédei remainders. At other directions, each unit of rank deficiency gives a zero of the **same determinant**, counted with multiplicity.  
[P] This proves M1. Taking a wider matrix also shows that **each sign occurs on at least \(p/40\) ordered differences** of every such \(A\), for large \(p\). No energy or matching hypothesis is needed.  
[C] This pays the near-clique obligation, **not (G)**. The supplied R331 audit does not give an implication from the near-clique bound to the unrestricted theta bound.

## 2. Line plan

- [P] **Target lemma.** Put \(j(u)=m^2-|A-uA|\). For an integer \(k\ge0\) with \(2k<m^2-m\), prove
  \[
  \sum_{u\in\mathbb F_p}(k+1-j(u))_+
  \ \le\ (k+1)(p-m^2+m+2k-1),\qquad m^2<p.
  \tag{1}
  \]
  This counts missing projection multiplicity below a chosen threshold; it does not refer to quadratic characters.
- [P] **First step:** exhibit a nonzero \((k+1)\)-row minor at \(u=0\), using only coefficient rows above degree \(m^2-m-k\). **Next two steps:** bound its degree and its orders of vanishing; then restrict (1) to nonsquares and take \(k+1=5m\). All three steps are proved below.
- [P] **Payment:** (1) \(\Rightarrow\) C25 as stated in `research/gpt-five-routes-331.md`, route 5 \(\Rightarrow\) M1 as stated in `research/claude-independent-audit-five-routes-331.md`, §5(a). Separately, \(k=\lfloor p/10\rfloor\) pays a positive-density wrong-sign bound.
- [P] **Prime step:** a rational function with numerator and denominator of degrees \(<p\) and zero derivative is constant over \(\mathbb F_p\). Replacing the degree threshold \(p\) by the field size \(r^2\) is false in characteristic \(r\). The proposed minor actually loses rank at the square control.
- [P] **Filters:** the proof is for all \(A\); it uses neither theta certificates, compressions, trace bounds, code extensions nor a Stepanov polynomial linear in character values (filters 2–12). The subfield refutes (1) in the target range (filter 1). Inequality (1) controls *every* collection of slopes and a range of caps through one polynomial minor, not just the registered nonsquare statistic (filter 13).
- [P] **Stop rule:** end this approach to C25 unless the high-row minor gives a degree budget strictly below \((k+1)(n-m^2/5)\) at \(k+1=5m\); that is the threshold for the argument below to deliver \(>2m^3\). [C] DSW Theorem 1 at this grid size gives order \(p\) by counting determined nonsquare directions, not the required order \(p^{3/2}\) (`research/claude-independent-audit-five-routes-331.md`, §5(a)). [P] The minor passes the threshold by order \(mp\). ([real.mtak.hu](https://real.mtak.hu/157273/1/2001.06994.pdf?utm_source=openai#page=2))

## 3. Literature findings

[C] Di Benedetto, Solymosi and White, *On the directions determined by a Cartesian product in an affine Galois plane*, arXiv:2001.06994, Theorem 1, assumes \(A,B\subset\mathbb F_p\), \(|A|,|B|\ge2\), \(|A||B|<p\). Its conclusion is a lower bound of \(|A||B|-\min(|A|,|B|)+2\) on the number of directions. This is the relevant unweighted theorem. Ghidelli, *On rich and poor directions determined by a subset of a finite plane*, arXiv:1903.03881, also uses Rédei multiplicities; its rich-direction condition records the existence of a rich line, rather than the total excess \(m^2-|A-uA|\) at a slope. ([real.mtak.hu](https://real.mtak.hu/157273/1/2001.06994.pdf?utm_source=openai#page=2))

[C] Hanson and Petridis, *Refined estimates concerning sumsets contained in the roots of unity*, Theorem 1.2, prove \(|A||B|\le d+|B\cap(-A)|\) when \(d\) properly divides \(p-1\) and \(A+B\) is contained in the \(d\)-th roots of unity together with zero. The exact containment hypothesis is absent here. Magsino–Mixon–Parshall give the local theta LP, and Bandeira et al., *Randomstrasse101: Open Problems of 2025*, record the theta conjecture. I did not find (1), the C25 estimate, or a proof of (G) in the sources checked. This is not a priority claim for the determinant method. ([arxiv.org](https://arxiv.org/pdf/1905.09134))

## 4. Statements and proofs

### 4.1 The prime-specific minor

[P] Let \(2\le m=|A|\), \(M=m^2<p\), and \(g=M-m\). Form the monic Rédei polynomial
\[
R(X,Y)=\prod_{a,b\in A}(X-a+Yb).
\]
For \(0\le i\le k\) let \(E_i(X,Y)\) be the remainder of \((X^p-X)X^i\) upon division by \(R\) in the variable \(X\). Define a matrix \(T(Y)\) by
\[
T_{\ell i}(Y)=[X^\ell]E_i(X,Y),\qquad
g-k+1\le\ell\le M-1,\quad 0\le i\le k.
\]
**Claim:** if \(2k<g\), then \(T(0)\) has column rank \(k+1\).

[P] **Proof.** Suppose there is a nonzero kernel vector, represented by \(D(X)=\sum_{i=0}^k d_iX^i\). Set \(E=\sum_i d_i E_i(X,0)\). The rows we kept imply \(\deg E\le g-k\), allowing \(E=0\). Since \(R(X,0)=\prod_{a\in A}(X-a)^m\), at each \(a\in A\) we have
\[
 E\equiv (X^p-X)D\equiv(a-X)D\pmod{(X-a)^m}.
 \tag{2}
\]
Here \(X^p-a=(X-a)^p\), and \(p>m\).

[P] Eliminate the constant \(a\) from (2) by differentiating. More precisely,
\[
 W=E'D-ED'+D^2
\]
is divisible by \((X-a)^{m-1}\): substitute \(E=(a-X)D\) up to an error of order \(m\), and its derivative up to an error of order \(m-1\). Thus \(\prod_{a\in A}(X-a)^{m-1}\mid W\), a divisor of degree \(g\). But
\[
 \deg(E'D-ED')\le g-1,\qquad \deg D^2\le 2k<g .
\]
Consequently \(W=0\).

[P] Equivalently, \(((E+XD)/D)'=0\). Both numerator and denominator have degree \(<p\). To see why this forces constancy, reduce the fraction to \(U/V\). If \(U\ne0\), the relation \(U'V=UV'\) and coprimality give \(U\mid U'\) and \(V\mid V'\), hence both derivatives vanish. Polynomials of degree \(<p\) with zero derivative are constant. The zero numerator case is constant as well. Therefore \(E=(c-X)D\) for some \(c\in\mathbb F_p\).

[P] Now (2) forces \((X-a)^m\mid D\) for every \(a\ne c\) in \(A\). Hence \(\deg D\ge m(m-1)=g>k\), a contradiction. This proves the rank claim. \(\square\)

[P] **Square check on the minor itself.** Let \(q=r^2\), \(A\subset\mathbb F_r\), \(m=\lfloor0.99r\rfloor\), and replace \(p\) by \(q\) in the remainders. Since
\[
 X^q-X=(X^r-X)^r+(X^r-X),
\]
and \(R(X,0)\mid (X^r-X)^r\), the remainder for \(D=1\) is just \(X^r-X\) for large \(r\). It has no retained coefficient when \(k+1=5m\), or when \(k=\lfloor q/10\rfloor\). The column \(i=0\) at \(Y=0\) is zero. In the derivative argument the corresponding rational function is \(X^r\), precisely the nonconstant function that the prime degree threshold excludes.

### 4.2 The multiplicity budget

[P] By the rank claim, select \(k+1\) rows of \(T\) whose square minor \(P(Y)\) has \(P(0)\ne0\). Its degree obeys
\[
 \deg P\le (k+1)(p-g+2k-1).
 \tag{3}
\]
Indeed monic remainder division preserves the total-degree bound \(p+i\) of the dividend: replacing \(X^M\) by the lower terms of \(X^M-R\) does not raise total degree. Therefore
\[
 \deg_Y T_{\ell i}\le p+i-\ell\le p-g+2k-1 .
\]
This part of the argument is field-general once a nonzero minor is supplied.

[P] Fix \(u\in\mathbb F_p\) and write \(r_z=\#\{(a,b)\in A^2:a-ub=z\}\). The polynomial
\[
 D_u(X)=\prod_{z:r_z>0}(X-z)^{r_z-1}
\]
has degree \(j(u)=M-|A-uA|\). Since \(X^p-X\) has a simple root at every \(z\in\mathbb F_p\),
\[
 R(X,u)\mid (X^p-X)D_u(X).
\]
When \(j(u)\le k\), **all** degree-\(\le k\) multiples of \(D_u\) are in the kernel of \(T(u)\), even before deleting any coefficient rows. Specialization commutes with taking these remainders because the divisor is monic. The kernel of the selected square matrix thus has dimension at least \(k+1-j(u)\).

[P] A polynomial matrix with nullity at least \(h\) at \(Y=u\) has determinant divisible by \((Y-u)^h\): choose a constant invertible change of column basis putting \(h\) specialized kernel vectors first. Every entry of those \(h\) columns is divisible by \(Y-u\). It follows that
\[
 \prod_{u\in\mathbb F_p}(Y-u)^{(k+1-j(u))_+}\ \mid\ P(Y).
\]
Together with (3) this proves (1). The nullity and divisibility arguments also work over squares; **it is the nonzero minor**, not the counting of its zeros, that distinguishes the fields. \(\square\)

### 4.3 C25 and M1

[P] For any slope set \(S\subseteq\mathbb F_p\), (1) yields
\[
 \sum_{u\in S}\min\{j(u),k+1\}
 \ge (k+1)\bigl(|S|-(p-g+2k-1)\bigr).
 \tag{4}
\]
For \(u\ne0\), the R331 statistic counts ordered pairs of distinct grid points in the same projection fiber, so
\[
 C_A(u)=\sum_z r_z(r_z-1)\ \ge\ 2\sum_{z:r_z>0}(r_z-1)=2j(u).
 \tag{5}
\]
Both (4) as a deduction from (1), and (5) by itself, need no further prime-specific input.

[P] Take \(S\) to be all \(n=(p-1)/2\) nonsquares, \(m=\lfloor0.99\sqrt p\rfloor\), and \(k=5m-1\). The condition \(2k<g\) holds eventually. Since the cap in C25 is **exactly** \(2(k+1)\), (4)–(5) give
\[
\begin{aligned}
 \sum_{\chi(u)=-1}\min\{C_A(u),10m\}
 &\ge 10m\bigl(n-(p-m^2+11m-3)\bigr)\\
 &=(4.801-o(1))mp
 >2m^3 .
\end{aligned}
\tag{6}
\]
In particular this is not an uncapped count followed by an assumption about tails.

[P] Let \(B\) be the number of ordered nonzero differences of one sign in \(A\), counted with their representations, and \(L=m(m-1)\). Pairing a difference of either sign with a difference of the other gives exactly
\[
 \sum_{\chi(u)=-1} C_A(u)=2B(L-B).
\]
A bad graph of maximum degree one has \(B\le m\) for the bad sign, which contradicts (6). Any larger such set trims to size \(m\). This proves the M1 exclusion in the R331 audit. At square order every nonzero subfield difference is square, so \(C_A(u)=0\) on all nonsquare slopes for the subfield example. The sign-counting identity still holds there.

### 4.4 A positive density of wrong signs

[P] The rank proof permits \(k\) of order \(p\), not just \(\sqrt p\). Keep \(m=\lfloor0.99\sqrt p\rfloor\) and take \(k=\lfloor p/10\rfloor\). Again \(2k<g\) for large \(p\). Equations (4) and (5) give
\[
 \begin{aligned}
 2B(L-B)
 &\ge 2(k+1)\bigl(n-(p-g+2k-1)\bigr)\\
 &=(0.05602-o(1))p^2.
 \end{aligned}
\]
Since \(L<p\), this implies \(\min(B,L-B)\ge p/40\) eventually. Thus the result is not limited to matching exceptions or to sets of low additive energy. For any larger set, uniformly sampling an \(m\)-subset preserves the expected proportion of ordered pairs of each sign, so the corresponding positive **proportion** bound extends to larger sets. The subfield example again gives zero for the minority sign.

[P] **Finite audit target, not a simulation.** At \(p=4001\), \(m=62\), \(g=3782\), \(k=309\). The per-column degree budget in (3) is \(836\), while there are \(2000\) nonsquares. Thus for *every* 62-set the capped sum must be at least
\[
 620(2000-836)=721680>2\cdot62^3 .
\]
An integer-only check can count \(r_z\) for each nonsquare and compare both sides of (4) before checking (6); this isolates the determinant prediction from the elementary conversion (5).

## 5. Cited inputs and exact remaining gap

[P] No external direction, incidence, or character-sum estimate is used in (1)–(6). The literature supplies the unweighted comparison, not a hidden nonvanishing assumption. The sole nonvanishing needed was proved at \(Y=0\) in §4.1.

[C] The project-level interpretation uses `research/claude-route-status-audit-332.md`, rows B4, B5, C24 and C25, and `research/claude-independent-audit-five-routes-331.md`, §5. In particular, C25 was recorded as stronger than M1, **not** as sufficient on its own for (G). The static theta route also has a diffuse branch. The square-order theta values in `research/square-order-control.md` remain consistent with the proof.

[P] **Gap to (G):** (6) constrains difference histograms of indicators. I have not shown that a feasible near-Hoffman theta optimizer produces an \(m\)-set with fewer than \(p/40\) wrong-sign pairs, nor bounded the diffuse part of that optimizer. No theta inequality stronger than the recorded one is claimed.

## 6. Open lemma for the next round

[N] **Two-set test.** Is there an absolute \(\delta>0\) such that, for all large eligible primes, all \(A,B\subset\mathbb F_p\) of size \(m=\lfloor0.99\sqrt p\rfloor\) satisfy
\[
 \min_{\sigma\in\{\pm1\}}
 \#\{(a,b)\in A\times B:\chi(a-b)=\sigma\}\ \ge\ \delta p\ ?
\]
Here \(A,B\) may be disjoint. This asks for a bound on a bilinear indicator test, a step beyond the single-set result, not a claimed sufficient condition for theta.

[P] The distinction is concrete: applying (1) to the grid \(A\times B\) counts ratios of an **internal \(A-A\) difference** to an **internal \(B-B\) difference**. It does not control signs in \(A-B\). For a direction approach to the displayed test, the relevant collisions are *between* the projections of \(A^2\) and \(B^2\), rather than repetitions within one projection. The subfield with \(A=B\) refutes the test at squares. [C] Hanson–Petridis Theorem 1.2 controls the zero-exception case, not this positive-density conclusion. ([arxiv.org](https://arxiv.org/pdf/1905.09134))

Sources
- On the directions determined by a Cartesian product in (https://real.mtak.hu/157273/1/2001.06994.pdf?utm_source=openai#page=2)
-  (https://arxiv.org/pdf/1905.09134)
