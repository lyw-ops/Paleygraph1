# R343 line N: a prime-specific input at density scale for U(c)

Worker: GPT Astra (gpt-6.2-astra) through one OpenAI API call with web search and no repository access; prompt SHA-256 and inlined files in coordination/round-343-inflight.json; raw output coordination/drafts/round-343-gpt-density-scale-input-raw-output.md, reproduced below unchanged. Unaudited worker report.

## 1. Result

[P] **Outcome (B), with a positive rank result.** I tested whether the prime-field rank of the Paley character matrix can force large exterior row sums for a signed vector spread over \(D\). The rank argument proves that on at least \((p-1)/4\) exterior rows the sum differs by at least one from its fitted value, **even after fitting a separate constant on each of the three exterior character cells**.  
[P] The scale needed for a spectral gap is \(\sqrt{|\operatorname{supp} f|}\), not one. I refute a quantitative upgrade that retains the rank argument's robustness to adjoining \(p/16\) columns. The counterexample is at primes, uses the actual \(D\), and its part on \(D\) is a nearly balanced flat signed vector on a positive fraction of \(D\).  
[P] This rules out the upgrade with extra columns. It does **not** refute the three-cell estimate with the original columns, or prove U(c).

## 2. Line plan

1. [C] **Input:** the polynomial factorization used to compute the characteristic rank of the Paley matrix, Brouwer and van Eijl, Section 4.1. At a prime its binomial coefficients are all units; at a square they are not. This is a rank statement on matrices of order comparable to the field size. ([emis.muni.cz](https://emis.muni.cz/journals/JACO/Volume1_4/q1ur742gt117v044.fulltext.pdf#page=8))
2. [P] **Statistic:** write \(S=\sqrt p\,T\), \(d=|D|\), and \(R=\mathbb F_p\setminus(D\cup\{0,1\})\). Partition \(R\) by \((\chi(x),\chi(x-1))\). There are three possible sign pairs. Write \(b(x)\) for an arbitrary constant on each of these three cells.
3. [N, target] For \(f\in\{0,\pm1\}^{D}\), \(m=|\operatorname{supp}f|\ge d/25\), and every such \(b\), at least \(p/32\) rows of \(R\) satisfy \(|Sf(x)-b(x)|\ge\sqrt m/8\).
4. [P] **Payment:** taking \(b=0\) gives a Rayleigh gap of \(1/4096\) on this class. The free cell constants and the count of rows make the target stronger than just asking for its Rayleigh consequence. It does not quantify over arbitrary amplitudes.
5. [P] **Chain to U:** after the target one still needs the Rayleigh bound on real unit vectors outside this class (or outside a small norm neighborhood of it). This follows from U and, given the target, implies U up to constants. It is a remainder equivalent to the recorded obligation, not a new reduction to flat signs.
6. [P] **First step:** prove the three-cell estimate at one lattice unit; test whether the passage to rms height can retain the exact proof's robustness to extra columns. The precise test is (4) below.
7. [N] **Next two steps if continuing:** obtain a height estimate with just the two fixed anchor columns, and then test stability under variation of the nonzero amplitudes. Neither step follows from rank.
8. [P] **Square check:** the one-unit theorem for arbitrary support size already fails on the punctured subfield. The version allowing extra columns fails at squares with a *density-scale* signed input too. The uncompleted target specifically for \(m\ge d/25\) is unproved at squares; the sparse subfield vector is not a counterexample to that target.
9. [P] **Stop rule:** stop the extra-column method if even the normalized exterior *second moment*, with no cell constants fitted, can go to zero in (4). A small eigenvalue gap at one finite prime or failure of a particular determinant lower bound does not meet this rule.

[C] **Check of the rule against existing bounds.** The contraction bound supplies no positive lower bound on exterior energy. R325 Theorem A measures the sum of a vector supported on \(D\); in the test below that sum has modulus at most one, and the completed vector has sum exactly zero. Theorem B transfers an edge question to a centered edge, C requires an unavailable edge input for a uniform saving, and D excludes exact equality but not vanishing leakage. R341's indicators and R342 Corollary F have fixed-\(K\) scope \(K\sqrt p\); R342 B2 allows arbitrary amplitudes only up to \(1.03\sqrt p\). Neither the part on \(D\) nor the completed vector in the test has that support scale. These comparisons use `research/claude-a2-spectral-edge-325.md`, Sections 2-5; `research/claude-independent-audit-weighted-redei-342.md`, Sections 2.4 and 3; and `research/claude-independent-audit-weighted-wronskian-342.md`, Sections 1.3 and 3. In particular, the earlier results do not produce a sequence with the leakage required by the negative stop rule.

## 3. Literature findings

[C] A. E. Brouwer and C. A. van Eijl, *On the p-Rank of the Adjacency Matrices of Strongly Regular Graphs*, J. Algebraic Combinatorics **1** (1992), 329-346, Section 4.1, **unnumbered Proposition**, pp. 336-337: for \(q=\ell^e\equiv1\bmod4\), \(\ell\) prime, the matrix \((\chi(y-x))_{x,y\in\mathbb F_q}\), with zero diagonal, has \(\ell\)-rank \(((\ell+1)/2)^e\). Their proof factors the evaluation matrix of \((Y-X)^{(q-1)/2}\) using Vandermonde matrices. The full-rank assertion used below for a *punctured rectangular* matrix with an added constant column is proved below, not attributed to the proposition. ([emis.muni.cz](https://emis.muni.cz/journals/JACO/Volume1_4/q1ur742gt117v044.fulltext.pdf#page=8))

[C] D. Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Conjecture 1.9: for fixed localization degree \(a\), through primes \(p\equiv1\bmod4\), both extrema over independent \(a\)-sets \(I\) of \(2^{a+1}\lambda_{\min}(A_{G_{p,I}})/\sqrt p\) tend to \(-2\sqrt{2^a-1}\). Theorem 1.18 proves this for \(a=1\), **not** \(a=2\). At \(a=2\) the change of orientation and the centered-to-uncentered implication are in `research/claude-a2-spectral-edge-325.md`, (0.2) and Corollary B2. I found no unconditional common-neighborhood edge gap in the sources checked; the localization literature also distinguishes bounds for SDP relaxations from this conjecture about the minimum adjacency eigenvalue. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[C] Tao, *An uncertainty principle for cyclic groups of prime order*, Math. Res. Lett. **12** (2005), Theorem 1.1: for nonzero complex \(f\) on \(\mathbb Z/p\), \(p\) prime, the two support sizes of \(f,\widehat f\) sum to at least \(p+1\). That is not the rank theorem used here. The rows tested below are physical-space character sums, and the three fitted cell constants are part of the test. ([arxiv.org](https://arxiv.org/abs/math/0308286?utm_source=openai))

## 4. Statements and proofs

### 4.1. A rank bound after deleting rows and fitting the exterior cell values

[P] **Lemma 1.** Let \(n=(p-1)/2\), \(p\equiv1\bmod4\) prime. For any \(Y\subset\mathbb F_p\) of size \(s\le n\) and \(X\subset\mathbb F_p\) of size at least \(n+1\), the integer matrix
\[
               [\,\mathbf 1\mid S_{X,Y}\,]
\]
has column rank \(s+1\) both modulo \(p\) and over \(\mathbb C\).

[P] **Proof.** Modulo \(p\) a dependence would give a polynomial
\[
                    P(t)=a+\sum_{y\in Y}u_y(t-y)^n
\]
vanishing on \(X\), by Euler's criterion, including at \(t=y\). Since \(\deg P\le n\), \(P\) is identically zero. Its coefficients of \(t^n,\ldots,t^{n-s+1}\) do not involve \(a\), since \(s\le n\). They give
\[
              (-1)^j {n\choose j}\sum_{y\in Y}u_y y^j=0,
                      \qquad 0\le j<s .
\]
The binomials are units because \(n<p\). The Vandermonde determinant on \(Y\) is a unit, so \(u=0\) and then \(a=0\). A maximal minor nonzero modulo \(p\) is a nonzero integer, proving the complex assertion without reducing any complex test vector modulo \(p\). \(\square\)

[P] **Corollary 2 (three fitted cells).** For every nonzero complex \(f\) on \(D\), extended by zero, and every choice of the three complex constants \(b\),
\[
               \#\{x\in R:Sf(x)\ne b(x)\}
                     \ \ge\ |R|-n=\frac{p-1}{4}.                 \tag{1}
\]
For \(f\in\{0,\pm1\}^{D}\setminus\{0\}\) the same bound holds with \(|Sf(x)-b(x)|\ge1\) in place of inequality of the two values.

[P] **Proof.** On the three sign pairs \((+,-),(-,+),(-,-)\), every function of the pair has the form
\[
                        a+u\chi(x)+v\chi(x-1).
\]
Indeed the differences of the first two cell values from the last are \(2u\) and \(2v\), respectively. Thus agreement on \(n+1\) exterior rows would give a dependence in Lemma 1 with \(Y=\operatorname{supp}f\cup\{0,1\}\). Its size is at most \(d+2\le n\) for \(p\ge5\), and the dependence is nontrivial on \(\operatorname{supp}f\). This proves (1), since \(|R|=p-d-2\).

For the second assertion every \(Sf(x)\), \(x\in R\), is an integer of parity \(m\): none of its \(m\) summands vanishes. On each cell the open disk of radius one about its fitted constant contains at most one such integer. Replace the constant by that integer if it exists, and by any integer of parity \(m\) otherwise. All rows originally within distance strictly less than one now agree exactly. There are at most \(n\) of them by the first assertion. \(\square\)

[P] **What scale this actually gives.** For \(f\) as in Corollary 2,
\[
 \inf_b\frac{1}{pm}\sum_{x\in R}|Sf(x)-b(x)|^2
                     \ \ge\ \frac{p-1}{4pm}.                    \tag{2}
\]
This is an unconditional quantitative statement for dense balanced signs on the actual \(D\), but it is only of order \(1/m\). In contrast, for the proposed target the right side is \(1/2048\). To see the Rayleigh payoff, use
\[
  2\bigl(m-\langle f,Tf\rangle\bigr)
     =\|Tf-f\|_2^2+\frac{|\sum f|^2}{p}
     \ \ge\ \frac1p\sum_{x\in R}|Sf(x)|^2.                     \tag{3}
\]
The target with \(b=0\) therefore gives the claimed \(1/4096\) gap. Identity (3) is field-general, not the prime input.

[P] **Square failure of (1).** In \(\mathbb F_{r^2}\), let \(H=\mathbb F_r\) and \(f=1_{H\setminus\{0,1\}}\). Then \(H\setminus\{0,1\}\subset D\), so \(R\) is disjoint from \(H\). By `research/claude-a2-spectral-edge-325.md`, (1.1), \(S1_H=-1\) off \(H\). Consequently
\[
                   Sf(x)=-1-\chi(x)-\chi(x-1) \qquad (x\in R).
\]
There is **exact agreement on every exterior cell**. The fits in Corollary 2 matter: merely counting nonzero integer row sums without allowing the fits can detect parity rather than primality. In the rank proof \(n=(r^2-1)/2\) is now above the characteristic, and the binomial-unit step is false. The full characteristic rank also drops from the putative \((r^2+1)/2\) to \(((r+1)/2)^2\). ([emis.muni.cz](https://emis.muni.cz/journals/JACO/Volume1_4/q1ur742gt117v044.fulltext.pdf#page=8))

### 4.2. A test of the passage from one unit to rms height

[P] Lemma 1 and the proof of (1) tolerate extra columns. Take \(B\subset R\) or, more generally, \(B\subset\mathbb F_p\setminus D\); allow signed entries \(g\) there, and inspect \(R\setminus B\). The proof works whenever \(d+|B|+2\le n\), even if \(B\) includes an anchor: combine the coincident coefficients, since some coefficient on \(D\) remains nonzero. For \(d/25\le m\le d\) and \(|B|\le p/16\), this still gives at least \(|R|-|B|-n\) rows at distance at least one for \(S(f+g)\), using parity for \(f+g\). That is a positive fraction of the field.

[N, first-step test] Can one retain this extra-column robustness at rms height? Test only the **weaker necessary estimate**, with \(b=0\):
\[
 \frac{1}{pm}\sum_{x\in R\setminus B}|S(f+g)(x)|^2\ \ge\ \epsilon,
 \quad
 \begin{cases}
 f\in\{0,\pm1\}^{D},\quad m\ge d/25,\quad |\sum f|\le1,\\
 B\subset D^c,\quad |B|\le p/16,\quad
 g\in\{0,\pm1\}^{B}.
 \end{cases}                                                     \tag{4}
\]
This tests a specific feature of the polynomial method: its only column condition, even after fitting the two anchors, has substantial unused room. The question is whether that room can also be allowed in a magnitude estimate.

[P] **Theorem 3.** For every \(\epsilon>0\), (4) fails at arbitrarily large primes \(p\equiv1\bmod4\). One may require \(\sum(f+g)=0\). In these examples Corollary 2's extra-column version is still valid: there are linearly many nonzero exterior sums. It is their *size* that defeats (4).

[P] **Proof.** Fix an integer \(L\ge2\). Choose arbitrarily large primes \(p\) congruent to one modulo \(8\prod_{\ell\le L,\ \ell\text{ odd prime}}\ell\). The infinitude used here is just the \(1\bmod k\) case of primes in arithmetic progressions. By quadratic reciprocity every odd prime \(\ell\le L\) is a square modulo \(p\); so are \(2\) and \(-1\). Thus all frequencies \(0<|k|\le L\) have \(T\)-multiplier \(+1\), by R325 (5.1). This congruence device is similar to the one in `research/square-order-control.md`, last section, but no claim about the multiplicative frequency operator \(K\) is being used. ([math.ucla.edu](https://www.math.ucla.edu/~rse/algebra_book.pdf?utm_source=openai#page=368))

Put \(w=2\lfloor p/32\rfloor\). By averaging translations choose a cyclic interval \(I\) of length \(w\) with
\[
                         m=|I\cap D|\ge wd/p.
\]
In particular \(m\ge d/25\) eventually. We need a signed interval vector balanced **both** before restriction and, up to one, after restriction to \(D\). Regard the \(w\) points of \(I\) in their cyclic order *within \(I\)*. Among half-intervals \(J\) of length \(w/2\) there is one with \(\big|2|J\cap D|-m\big|\le1\): advancing the start by one changes the count by at most one, and advancing by \(w/2\) replaces it by its complement count. Set
\[
                 h=2\,1_J-1_I,\quad f=h1_D,\quad
                 B=I\setminus D,\quad g=h1_B .
\]
Then \(f+g=h\), \(\sum h=0\), \(|\sum f|\le1\), \(|B|\le p/16\), and \(\|f\|_2^2=m\). In particular the normalized signed vector on the **actual** \(D\) has maximum entry at most \(5/\sqrt d\).

It remains to bound the tail with constants independent of \(p,L\). Use the unitary additive Fourier transform. For a cyclic interval \(A\) in \(\mathbb F_p\) and \(1\le |k|\le(p-1)/2\), the geometric sum gives
\[
              |\widehat{1_A}(k)|
                 \le\frac{1}{\sqrt p\,|\sin(\pi k/p)|}
                 \le\frac{\sqrt p}{2|k|}.
\]
The half-interval \(J\) is a union of at most two cyclic intervals in \(\mathbb F_p\), including when it wraps within \(I\). Hence \(|\widehat h(k)|\le 5\sqrt p/(2|k|)\). There is no zero mode, and \(T-I\) annihilates all modes with \(0<|k|\le L\). Since its multiplier elsewhere has magnitude at most two,
\[
                    \|(T-I)h\|_2^2
                    \le 4\sum_{|k|>L}|\widehat h(k)|^2
                    \le \frac{50p}{L}.
\]
On \(R\setminus B\) the vector \(h\) vanishes. The left side of (4) is consequently at most \(50p/(Lm)\). Here \(m/p\ge wd/p^2\to1/64\) in the sense of a lower limit. Taking \(L\) large and then \(p\) arbitrarily large in the prescribed progression proves the theorem. \(\square\)

[P] **Density-scale square check for the same experiment.** Take an even number \(k=2\lfloor r/32\rfloor\) of parallel cosets of \(H=\mathbb F_r\) in \(\mathbb F_{r^2}\), and let \(I\) be their union. By averaging its translates arrange \(|I\cap D|\ge |I|d/q\), where \(q=r^2\). Give half the cosets sign \(+1\) and half sign \(-1\), obtaining \(h\). Every coset indicator \(u\) satisfies \(Tu=u-1/r\), by translating (1.1); hence \(Th=h\) exactly. With \(f=h1_D\), \(B=I\setminus D\), \(g=h1_B\), there is zero exterior energy, \(|B|\le q/16\), and \(m\ge d/25\) eventually. This verifies failure of the extra-column rank conclusion itself at density scale, without a balancing assumption on the restriction \(f\). At primes Theorem 3 achieves the stronger balance condition on \(f\), but only approximate, not exact, vanishing.

## 5. Inputs, scope, and gaps

- [C] The characteristic-rank factorization is classical. The physical-space identities and multiplier normalization used here are R325 (0.1), (1.1), and (5.1). No Jacobi-sum angle estimate, moment expansion of \(M\), or implication from an indicator estimate to a signed estimate is used. ([emis.muni.cz](https://emis.muni.cz/journals/JACO/Volume1_4/q1ur742gt117v044.fulltext.pdf#page=8))
- [P] **What the barrier excludes:** an rms exterior lower bound uniform under adjoining at most \(p/16\) signed columns and omitting their locations from the exterior test, even when the original vector on \(D\) has positive-density support and almost zero sum. This is stronger evidence against that particular upgrade than observing that the proof of Lemma 1 bounds only the number of zeros: there are actual prime examples violating every positive constant in (4).
- [P] **What it does not exclude:** a proof that uses the exact columns \(D\), with only the two prescribed anchor columns for fitting the exterior cells. In Theorem 3 the low-frequency vector is \(f+g\), **not** \(f\); discarding \(g\) inside \(S(f+g)\) is unjustified. The counterexample also does not rule out robustness to \(o(p)\) extra columns for the fixed spread constant \(5\).
- [P] **Exact gap:** (2) has normalized lower bound \((p-1)/(4pm)\). Even at \(B=\varnothing\) I cannot replace it by \(1/2048\), or show that a positive fraction of the rows counted in (1) have height of order \(\sqrt m\). No uniform Rayleigh gain on the stated spread class is established here.
- [C] **Record scope correction:** R342 line A2 Theorem B as stated in `research/claude-weighted-wronskian-342.md`, Section 4.5(c), excludes constants \(c>0.001\) at its main certified point; that theorem alone does not exclude every \(c>0\). The present extra-column counterexample, by contrast, has an error tending to zero. Neither is a counterexample to U(c).

## 6. Open lemma for the next round

[N, open] **Exterior three-cell height test, no extra columns.** For every sufficiently large prime \(p\equiv1\bmod4\), every \(f\in\{0,\pm1\}^D\) with \(m\ge |D|/25\), and every triple of real numbers \(b_{+-},b_{-+},b_{--}\), prove or refute
\[
 \sum_{(\sigma,\tau)\ne(+,+)}
 \#\left\{x\notin\{0,1\}:
   (\chi(x),\chi(x-1))=(\sigma,\tau),\
   |Sf(x)-b_{\sigma\tau}|\ge\sqrt m/8\right\}
 \ \ge\ p/32 ,
\]
where the sum ranges over sign pairs. The two fitted anchor columns are fixed; **do not complete the signed vector off \(D\)**.

[P] **Finite diagnostic:** at \(p=4001\), \(d=999\). For a signed input of size \(m=999\), compute the three sorted lists of exterior integer row sums. In each list find the largest number of entries in an *open* interval of length \(2\sqrt{999}/8\); subtract the three maxima from \(|R|=3000\). The proposed lower bound on the result is \(126\). This optimizes over all three fits, not just over the zero fit. Corollary 2 guarantees at least \(1000\) rows at distance **one**, which is not an answer at distance \(\sqrt{999}/8\). No numerical run is claimed.

## Verdict

[P] **Stop the extra-column upgrade.** Prime characteristic gives a density-scale count of disagreements after three independent exterior fits. But on genuine primes that rank information survives a signed completion for which the normalized exterior energy tends to zero. A next attempt must distinguish the original columns \(D\) from the completed ones at the step that raises one lattice unit to rms height. The uncompleted height test, U(c), and (G) remain open.

Sources
- Journal of Algebraic Combinatorics 1 (1992), 329-346 (https://emis.muni.cz/journals/JACO/Volume1_4/q1ur742gt117v044.fulltext.pdf#page=8)
-  (https://arxiv.org/pdf/2303.16475)
- An uncertainty principle for cyclic groups of prime order (https://arxiv.org/abs/math/0308286?utm_source=openai)
- Your title here (https://www.math.ucla.edu/~rse/algebra_book.pdf?utm_source=openai#page=368)
