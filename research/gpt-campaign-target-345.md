# R345: campaign target, a fixed loss for rectangular averages of normalized Jacobi sums (JR); first step: near-maximal rectangles have additive energy below 0.501

Worker: GPT Astra 6.3 (gpt-6.3-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator (brain generation 9) through .paley-local/openai_research.py on 2026-12-12; prompt SHA-256 and inlined files in coordination/round-345-inflight.json. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-345-gpt-campaign-target-raw-output.md. The source list at its end is produced by the API from page fragments and contains a stray heading line; the report ends with the section `## Verdict`. Brief: coordination/missions/round-345/gpt-campaign-target-345.brief.md. A second answer to the same prompt by gpt-6.2-astra (a different target, refuted by its own author) is kept unaudited at coordination/drafts/round-345-gpt-campaign-target-astra62-raw-output.md.

---

# R345: Jacobi rectangles and the rigidity of popular differences

## 1. Verdict in ten lines

- [N] **Campaign target:** a fixed loss in rectangular averages of the real parts of normalized Jacobi sums, on two arbitrary sets of roughly \(\sqrt p/2\) characters.
- [P] **Outcome (A) for the first step.** A rectangle with average at least \(1-10^{-40}\) forces both index sets to have normalized additive energy less than \(0.501\).
- [P] More precisely, every translation overlapping either index set in more than \(50.01\%\) of its points belongs to a common subgroup of order less than \(10^{-4}\) times the set size.
- [P] The proof combines an overlap dichotomy, rounding to unions of cosets, an integral convolution identity modulo 2, and the prime-specific flat signed bound of R342.
- [P] The rectangle target would prove the core-size case of R324 S1, without the alignment hypothesis. It does not require U(c).
- [P] The square subfield annihilator violates both the target and the first-step conclusion.
- [N] The remaining intermediate-energy rectangle estimate, the rest of the structured range, the diffuse half of C24, and (G) are open.

## 2. Campaign plan

1. [P: notation] Put \(r=\sqrt p,\ G=\widehat Q,\ M=n/r,\ m=\lfloor M\rfloor\), and \(k(j)=r^{-1}\sum_{x\in Q}\chi(1-x)j(x)\). Use additive notation on \(G\).
2. [N: target JR] Uniformly for \(|A|=|B|=m\), prove \(\displaystyle \left|m^{-2}\sum_{a\in A,b\in B}k(a-b)\right|\le1-10^{-40}\) for all sufficiently large eligible primes.
3. [P: payment] JR implies S1\((1/2)\) of `research/claude-dispersion-proof-route-324.md`, §2.1, even without its alignment hypothesis. The reduction is in §4.7 below.
4. [C] R324 §2.2 Proposition A then gives strip dispersion at \(N_{\rm eff}\le r/2\); C24 of `research/claude-route-status-audit-332.md` gives the route through unrestricted dispersion to (G).
5. [P: remaining obligations] Larger effective supports, including the entire diffuse branch, remain. I make no inference from RNC alone to dispersion.
6. [P: prime input] R342 Corollary F for flat signed vectors on \(K r\) points, with fixed \(K\), uses a below-characteristic Wronskian. At squares the subfield annihilator gives a JR average tending to one.
7. [P: controls] JR is a rectangle on the character group, not a spectral bound on a subset of \(Q\). Changing the distinguished compression to \(X_4,aX_4\), or an interval changes none of its entries. The extra hypothesis is the genuine Fourier kernel, not the spectrum of that compression.
8. [P: filters] The sets and character families grow; there is no fixed-column certificate, arbitrary-set spectral gap, edge trace, per-sum repulsion, coding construction, scalar repair, or completion. The overlap theorem below concerns translations in \(G\), not an inverse form of U(c).
9. [P: novelty] JR permits two completely unrelated, non-even character sets, including the trivial character, and either sign of the average. Its off-diagonal requirement is not present in S1 or the recorded strip LP.
10. [P: first step] Exclude rectangles of normalized additive energy at least \(0.501\) on either side. Proved below.
11. [N: next step] Use simultaneous covering by several translates to reduce \(0.501\) to \(0.45\); the precise assertion is in §6.
12. [N: following step] Obtain a saving for the lower-energy range by controlling the multiplicities of differences landing in a thin Jacobi arc, rather than individual Jacobi sums.
13. [N: budget] At most three further rounds: one for the \(0.45\) test, one for the lower-energy test, one for combining the ranges. An intervening cofinal counterexample ends the campaign.
14. [N: stop rule] Stop after the next round unless the \(0.45\) test is proved, or JR itself is settled. Do not credit a better bound on coset packets alone.
15. [P: baseline check] Trivially \(E(A)/m^3\le1\). R341 and R342 bound ambient Paley forms, not this translation energy; the ordinary contraction and overlap argument below permit overlaps up to \(1/2\) outside an almost-period subgroup. This round gives \(0.501\), not \(0.45\). In particular merely improving the tiny subgroup cutoff cannot meet the rule.

## 3. Literature findings

### 3.1 The theta problem

[C] A. S. Bandeira et al., *Randomstrasse101: Open Problems of 2025*, arXiv:2603.29571, Conjecture 26, in the entry on the Paley clique number, gives the proposed asymptotic at the one-vertex localization. The passage describes it as a conjecture based on the empirical behavior of the LP. ([arxiv.org](https://arxiv.org/pdf/2603.29571))

[C] M. Magsino, D. G. Mixon and H. Parshall, *Linear programming bounds for cliques in Paley graphs*, arXiv:1907.05971, Proposition 2, gives the circulant LP for ordinary Lovasz theta. Its Proposition 3 adds nonnegativity of the spatial row for the stronger Schrijver variant; I do not assume that additional condition for the theta problem. ([arxiv.org](https://arxiv.org/pdf/1907.05971))

[C: search finding] I found no proof of (G) or Conjecture 26 in the sources checked. This is a search finding, not a claim of exhaustive coverage.

### 3.2 The character-sum problem

[C] D. Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Propositions 3.8 and 3.10 and Section 5, gives the Gauss quotient representation and uses Gauss-sum equidistribution for the degree-one localization. Theorem 3.9 is his version of Katz's monomial bound, with the necessary qualification that the exponent vector is nonzero. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[C] P. Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286, proves equidistribution with one fixed nontrivial character as the other varies, and results for two varying characters over sufficiently large subsets. ([arxiv.org](https://arxiv.org/abs/1809.04286?utm_source=openai))

[C] W. Zheng, *On the distribution of multivariate Jacobi sums*, arXiv:2005.14358v3, Theorem 1, gives discrepancy bounds for products of character sets, including the regime in which the product of the two largest cardinalities divided by the field size tends to infinity. ([arxiv.org](https://arxiv.org/pdf/2005.14358?utm_source=openai#page=2))

[P] There are two distinctions from those latter results:

- Our Jacobi sum has one argument fixed, and the varying argument has the **difference distribution of two arbitrary sets**.
- At the chosen size, \(m^2/p\to1/4\), not infinity.

In particular, replacing the convolution distribution of differences by the uniform measure is not a permissible appeal to equidistribution.

[C] The classical additive-combinatorial background includes the Balog-Szemeredi-Gowers theorem in the form stated in X. Shao, arXiv:1308.2247, Theorem 1.4: positive normalized energy gives a large subset with bounded doubling. This is a qualitative structural comparison only; it is not used below. ([arxiv.org](https://arxiv.org/pdf/1308.2247?utm_source=openai#page=2))

[P] The first-step argument instead obtains a common subgroup from the **near-maximal rectangle**, without a small-doubling theorem or passage to an unspecified large subset. The threshold \(1/2\) comes from an explicit constraint on every translated row of the rectangle.

[C: search finding] I did not locate a published rectangular fixed-loss bound at these parameters, or the popular-difference exclusion proved below. The proof uses the project-specific R342 arithmetic input, for which the supplied record reports agent acceptance rather than human certification.

## 4. Statements and full proofs for the first step

### 4.1 The normalized Jacobi convolution

[P: definitions] Work first over either a prime or a square order \(q\equiv1\bmod4\), writing \(r=\sqrt q\), \(n=(q-1)/2\), \(M=n/r\), and \(m=\lfloor M\rfloor\).

On \(Q\) put \(s(x)=\chi(1-x)\). On \(G=\widehat Q\) put

\[
 k(j)=\frac1r\sum_{x\in Q}s(x)j(x),
 \qquad
 L_{ij}=\frac{k(i-j)}{M}.
\]

The symbol \(0\) denotes the trivial character in \(G\). For \(A,B\subseteq G\), each of size \(m\), define

\[
 R(A,B)=\frac1{m^2}\sum_{a\in A,\ b\in B}k(a-b).
\]

For \(A\subseteq G\), define

\[
 d_A(t)=|A\cap(A+t)|,\qquad
 \alpha_A(t)=\frac{d_A(t)}m,\qquad
 E(A)=\sum_{t\in G}d_A(t)^2.
\]

Thus \(E(A)\) counts ordered additive quadruples. One has

\[
 \sum_t d_A(t)=m^2,\qquad
 \frac{E(A)}{m^3}
   =\frac1m\sum_t\alpha_A(t)^2\le1.
 \tag{1}
\]

[P] With the unitary character transform

\[
 (\mathcal F v)(x)=n^{-1/2}\sum_{j\in G}v_j j(x),
\]

one has

\[
 \mathcal F L\mathcal F^{-1}=\operatorname{diag}(s),
 \qquad
 L^2=I-J/n,\qquad
 \|L\|\le1.
 \tag{2}
\]

Also \(k\) is real, \(k(-j)=k(j)\), and \(|k(j)|\le1\).

**Proof.** Inversion preserves \(s\) on \(Q\), proving the first two properties of \(k\). Since \(rM=n\), the entries of \(L\) are precisely the Fourier coefficients of multiplication by \(s\), divided by \(n\) in the unnormalized convention. The exceptional value \(s(1)=0\) gives \(L^2=I-J/n\).

For the entry bound, define \(T_{xy}=\chi(x-y)/r\) on the field. The quadratic character identity gives \(T^2=I-J/q\). On \(Q\), \(T_Q\) is multiplicative convolution by \(s/r\); its character eigenvalues are \(k(j)\). Compression of a contraction is contractive. This proves the bound. Finally, (1) follows by counting ordered pairs and using \(d_A(t)\le m\). \(\square\)

[P: square scope] Everything in this subsection holds at squares. In particular the entry bound and contraction are not the prime-specific step.

### 4.2 The first-step theorem

**Theorem R345 [P, using the cited R342 flat signed theorem].** For all sufficiently large primes \(p\equiv1\bmod4\), suppose \(A,B\subseteq G\) satisfy

\[
 |A|=|B|=m,\qquad |R(A,B)|\ge1-10^{-40}.
 \tag{3}
\]

Then there is a subgroup \(H\le G\) such that

\[
 \boxed{
 \begin{aligned}
 |H|&<10^{-4}m,\\
 t\notin H&\Longrightarrow
    \max(\alpha_A(t),\alpha_B(t))\le0.5001,\\
 t\in H&\Longrightarrow
    \min(\alpha_A(t),\alpha_B(t))>1-10^{-26}.
 \end{aligned}}
 \tag{4}
\]

In particular

\[
 \boxed{\max(E(A),E(B))<0.501m^3.}
 \tag{5}
\]

[P] The theorem has a potentially useful stronger interpretation than (5): an individual translation cannot have overlap, for example, \(0.6m\) or \(0.9m\). Unless it is an almost-period of both sets, the overlap is at most \(0.5001m\).

[P] The statement concerns arbitrary rectangles. The sets need not be symmetric, need not meet, and need not be contained in a prescribed aligned-frequency strip.

### 4.3 A field-general overlap dichotomy

[P] Choose \(\sigma\in\{1,-1\}\) such that \(\sigma R(A,B)\ge1-\varepsilon\), with \(\varepsilon=10^{-40}\). Define

\[
 u_A=\frac{1_A}{\sqrt m},\qquad u_B=\frac{1_B}{\sqrt m},
 \qquad C=\sigma L.
\]

For all sufficiently large field orders,

\[
 \langle u_A,Cu_B\rangle
   =\frac mM\,\sigma R(A,B)
   \ge1-2\varepsilon,
\]

where we used \(1-m/M\le1/M\le\varepsilon\). The threshold here is deliberately asymptotic.

Consequently, by contraction and symmetry,

\[
 \|Cu_B-u_A\|_2\le2\sqrt\varepsilon,
 \qquad
 \|Cu_A-u_B\|_2\le2\sqrt\varepsilon.
 \tag{6}
\]

**Lemma 1 [P].** For each \(t\in G\),

\[
 \alpha_B(t)>0.5001 \quad\Longrightarrow\quad
 \alpha_A(t)>1-10^{-26},
 \tag{7}
\]

and the same implication holds with \(A,B\) interchanged.

**Proof.** Call \(a\in A\) good if

\[
 \frac1m\sum_{b\in B}(1-\sigma k(a-b))\le10^{-5}.
\]

Every summand is nonnegative. The average row deficit is at most \(\varepsilon\), so fewer than \(10^{-35}m\) rows are not good.

Call \(x\notin A\) exceptional if

\[
 \left|\frac1m\sum_{b\in B}\sigma k(x-b)\right|>10^{-5}.
\]

The first estimate of (6), restricted outside \(A\), gives

\[
 \sum_{x\notin A}
 \left|\frac1m\sum_{b\in B}\sigma k(x-b)\right|^2
 \le 4\varepsilon m\left(\frac M m\right)^2.
 \tag{8}
\]

Since \(M/m\le2\), there are at most \(16\cdot10^{-30}m\) exceptional exterior rows.

Fix \(t\), and let \(a\in A\) be good. Write \(x=a+t\). In the row of \(x\), the columns \(b\in B\cap(B+t)\) contribute entries

\[
 \sigma k(x-b)=\sigma k(a-(b-t))
\]

from the good row of \(a\), in distinct columns \(b-t\in B\). Therefore their sum is at least \(d_B(t)-10^{-5}m\). The other columns contribute at least \(-(m-d_B(t))\). Thus

\[
 \frac1m\sum_{b\in B}\sigma k(x-b)
 \ge 2\alpha_B(t)-1-10^{-5}.
 \tag{9}
\]

If \(\alpha_B(t)>0.5001\), the right side is greater than \(0.00019\). Hence every such \(x\) belongs to \(A\) or is exceptional.

Translation is injective. The number of \(a\in A\) for which \(a+t\notin A\) is consequently at most

\[
 (10^{-35}+16\cdot10^{-30})m<10^{-26}m.
\]

This proves (7). The second estimate of (6), together with the symmetry \(k(-j)=k(j)\), proves the interchanged assertion. \(\square\)

[P] Define \(\tau=10^{-26}\) and

\[
 H=\{t:\max(\alpha_A(t),\alpha_B(t))>0.5001\}.
\]

Lemma 1, applied twice, shows

\[
 t\in H\quad\Longrightarrow\quad
 \alpha_A(t)>1-\tau,\quad \alpha_B(t)>1-\tau.
 \tag{10}
\]

The identity belongs to \(H\), and \(H\) is closed under negation. For \(t,u\in H\), the triangle inequality for symmetric differences gives

\[
 |A\triangle(A+t+u)|
 \le |A\triangle(A+t)|+|A\triangle(A+u)|
 <4\tau m.
\]

Thus \(\alpha_A(t+u)>1-2\tau>0.5001\). It follows that \(H\) is a subgroup.

[P: square scope] The whole overlap theorem to this point holds over squares. In particular it does not exclude a large exact period subgroup. The proof of the upper bound on \(|H|\) is the decisive issue.

### 4.4 Rounding and an integral convolution identity

[P] Suppose, toward a contradiction, that

\[
 h=|H|\ge10^{-4}m.
 \tag{11}
\]

The following rounding argument is entirely quantitative.

**Lemma 2 [P].** There are unions \(A',B'\) of \(H\)-cosets satisfying

\[
 |A\triangle A'|\le2\tau m,\qquad
 |B\triangle B'|\le2\tau m.
 \tag{12}
\]

They contain the same number \(\ell\) of cosets, with \(1\le\ell\le10001\).

**Proof.** Let \(P_H\) denote the averaging projection over \(H\). On each coset it replaces an indicator by its density. From (10),

\[
 \|1_A-P_H1_A\|_2^2
 =m-\frac1h\sum_{t\in H}d_A(t)<\tau m.
\]

On a coset of density \(z\), round to one if \(z>1/2\), and zero otherwise. The error count on that coset is \(h\min(z,1-z)\), at most \(2hz(1-z)\). Summing gives (12); the proof for \(B\) is identical.

The difference of \(|A'|\) and \(|B'|\) is at most \(4\tau m<h\), and both are integer multiples of \(h\). They are equal. The bound on \(\ell\) follows from (11) and \(|A'|\le(1+2\tau)m\). \(\square\)

[P] Let \(U=G/H\), and let \(I,J\subset U\) index the occupied cosets of \(A',B'\). Let \(Y=H^\perp\subset Q\). The group of characters of \(Y\) is naturally \(U\). Define the finite character sums on \(Y\)

\[
 P_I(x)=\sum_{i\in I}i(x),\qquad
 P_J(x)=\sum_{j\in J}j(x).
\]

Here a coset character is evaluated using any representative, which is well defined on \(Y\). Denote normalized counting measure on \(Y\) by \(\mathbb E_Y\).

**Lemma 3 [P].** Under (3) and (11),

\[
                      1_I*1_I=1_J*1_J
                \quad\text{as integer functions on }U.
 \tag{13}
\]

The convolution in (13) is ordinary additive convolution, **not** convolution with reflection.

**Proof.** Using (6), (12) and \(\|C\|\le1\),

\[
 \begin{aligned}
 \|C1_{B'}-1_{A'}\|_2
 &\le\sqrt{2\tau m}+2\sqrt{\varepsilon m}
       +\sqrt{2\tau m}\\
 &<4\sqrt{\tau m}.
 \end{aligned}
 \tag{14}
\]

The transform of \(1_{A'}\) is zero off \(Y\); on \(Y\) it is \(hP_I/\sqrt n\). The same statement holds for \(B'\). By (2) and \(|Y|=n/h\), (14) implies

\[
 \mathbb E_Y|P_I-\sigma s P_J|^2
      <16\tau m/h\le16\cdot10^{-22}.
 \tag{15}
\]

For \(x\ne1\) we have \(s(x)^2=1\). Hence

\[
 |P_I(x)^2-P_J(x)^2|
 \le 2\ell |P_I(x)-\sigma s(x)P_J(x)|.
\]

At \(x=1\) the left side equals zero, since \(|I|=|J|\), so the same inequality there is harmless. Thus

\[
 \mathbb E_Y|P_I^2-P_J^2|^2
 \le4\ell^2\mathbb E_Y|P_I-\sigma s P_J|^2
 < 1.
 \tag{16}
\]

By character orthogonality, the left side of (16) is

\[
 \sum_{u\in U}
 \left((1_I*1_I)(u)-(1_J*1_J)(u)\right)^2.
\]

These are integer squares. Their sum being smaller than one forces them all to vanish, proving (13). \(\square\)

[P: significance] Squaring here is not the R324 squaring trick. It removes the spatial sign of a near-isometric map between **two different character sets**, and integrality then turns approximate isometry into an exact identity on a bounded quotient pattern. The ambient quotient \(U\) need not have bounded order; only the cardinalities of \(I,J\) are bounded.

[P: square scope] Rounding and the integral identity hold over squares. At a square the relevant quotient patterns can be singletons, for which (13) is consistent.

### 4.5 Modulo 2 forces a real character in the rectangle

**Lemma 4 [P].** Under the hypotheses of Lemma 3, there exist \(i\in I,\ j\in J\) with

\[
                              2(i-j)=0 \quad\text{in }U.
 \tag{17}
\]

**Proof.** Reduce (13) modulo 2. In squaring a sum in the group algebra over \(\mathbb F_2\), distinct summands occur twice and disappear. Consequently for every \(u\in U\),

\[
       \#\{i\in I:2i=u\}
       \equiv
       \#\{j\in J:2j=u\}\pmod 2.
 \tag{18}
\]

If \(|U|\) is odd, doubling is injective, and \(I=J\), which proves (17).

Suppose \(|U|\) is even. Its cyclicity gives a unique element \(v\) of order two. Every doubling fiber that is nonempty in \(U\) consists of two elements \(i,i+v\).

If any doubling fiber meets \(I\) in exactly one element, (18) implies it also meets \(J\) in exactly one element. This gives (17).

Otherwise \(I+v=I\). Take a lift \(t\in G\) of \(v\). Then \(t\notin H\), yet \(A'+t=A'\). By (12),

\[
 |A\triangle(A+t)|\le2|A\triangle A'|\le4\tau m,
\]

which gives \(\alpha_A(t)\ge1-2\tau>0.5001\). This contradicts the definition of \(H\). The remaining case is impossible. \(\square\)

[P] Fix the resulting two cosets, with representatives \(a,b\in G\), and let \(\xi=(a-b)|_Y\). By (17), \(\xi\) takes values in \(\{1,-1\}\) everywhere on \(Y\).

The total deficit of the rectangle on the rounded sets is bounded by

\[
 \sum_{u\in A',v\in B'}(1-\sigma k(u-v))
 \le (\varepsilon+10\tau)m^2.
 \tag{19}
\]

Indeed, the portion already present in \(A\times B\) has deficit at most \(\varepsilon m^2\). The area of newly added pairs is at most \(5\tau m^2\) by (12), and their individual deficits are at most two.

Restricting the nonnegative sum (19) to the selected pair of cosets yields

\[
 \frac1{h^2}\sum_{u\in a+H,\ v\in b+H}\sigma k(u-v)
      \ge1-(\varepsilon+10\tau)(m/h)^2
      >1-2\cdot10^{-17}.
 \tag{20}
\]

Every difference in \(a-b+H\) occurs exactly \(h\) times. Orthogonality on \(H\) gives

\[
 \frac1h\sum_{t\in H}k(a-b+t)
    =\frac1r\sum_{x\in Y}s(x)\xi(x).
 \tag{21}
\]

The right side is also the normalized Paley Rayleigh quotient of the real flat sign vector \(f=\xi1_Y\):

\[
 \frac{\langle f,Tf\rangle}{\|f\|_2^2}
       =\frac1r\sum_{x\in Y}s(x)\xi(x).
 \tag{22}
\]

For (22), write \(y=xz\) for \(x,y\in Y\); use \(Y\subset Q\) and \(\xi(x)\xi(y)=\xi(z)\). Every \(z\in Y\) occurs in exactly \(|Y|\) ordered pairs.

[P] Combining (20)-(22) gives

\[
 \left|\frac{\langle f,Tf\rangle}{\|f\|_2^2}\right|
                  >1-2\cdot10^{-17}.
 \tag{23}
\]

The important point is that \(f\) is **real and flat**. A general multiplicative character would not be covered by the flat signed input. The modulo-2 argument was needed to obtain exactly this conclusion.

[P: square scope] Lemma 4, (19)-(23), and the identification of the Paley vector remain valid at squares. The next step does not.

### 4.6 The prime contradiction and the energy bound

[C] I use Corollary F of R342 line A2 in the form recorded in `research/claude-independent-audit-density-scale-input-343.md`, §3, paragraph beginning “What Corollary 2 alone gives,” and also discussed in `research/gpt-independent-audit-scale-barrier-343.md`, §§4-5. For a flat sign vector on \(v=K r\) points the absolute quotient is bounded, for eligible primes in the stated range, by

\[
 \left(1-\frac{1}{4K^2}+\frac{7K}{r}\right)^{1/2}.
 \tag{24}
\]

Here \(K=v/r\), and the needed range is bounded independently of \(p\). The R342 checkpoint records acceptance of the flat signed result. I rely on the quantitative form quoted in the appended audits; the full line A2 report is not among the appended files.

[P] In our application,

\[
 v=|Y|=\frac nh,\qquad K=\frac{M}{h}.
\]

By (10), (1), and (11),

\[
 h(1-\tau)m\le m^2,\qquad
 1-\tau\le K\le10001
\]

for sufficiently large orders. If necessary, when \(K<1\), the R342 B2 bound \(199/200\) applies instead.

For \(1\le K\le10001\), the right side of (24) is at most

\[
 \left(1-\frac1{8(10001)^2}\right)^{1/2}
 \le 1-\frac1{16(10001)^2}
 <1-6\cdot10^{-10}
\]

once \(r\) is sufficiently large. This contradicts (23).

Thus \(h<10^{-4}m\), proving the first line of (4). The other two lines were proved in §4.3.

Finally,

\[
 \begin{aligned}
 \frac{E(A)}{m^3}
 &=\frac1m\sum_{t\in H}\alpha_A(t)^2
       +\frac1m\sum_{t\notin H}\alpha_A(t)^2\\
 &\le\frac hm+\frac{0.5001}{m}\sum_{t\notin H}\alpha_A(t)\\
 &<0.0001+0.5001=0.5002.
 \end{aligned}
\]

The same calculation holds for \(B\), proving (5) with room to spare. \(\square\)

[P: prime-specific content] The Wronskian flat-sign inequality in (24) is the only place in this proof where the prime hypothesis is used. In contrast to R343's density-scale situation, we obtained a real sign test on at most \(10001r\) points, with no mixed-level term and no sampling loss of order \(r\).

[P: importance of the intersection argument] Applying the R342 indicator bound directly to \(Y\) would not suffice if the selected character has order two. Applying B2 alone would not suffice when the number of occupied cosets \(\ell\) is larger than one. The reduction is designed to land in exactly the known flat signed range.

### 4.7 Payment: from JR to the R324 core-size statement

[P] I give the reduction explicitly because a restriction to uniform laws on \(m\) frequencies would otherwise leave a gap even at the core size.

Write \(\delta=10^{-40}\). For a probability \(\mu\) on \(G\), put

\[
 g(x)=\sum_j\mu_j j(x),\qquad
 D_-=\{x\in Q:s(x)=-1\}.
\]

The following argument does not require conjugation invariance, although the R324 law is conjugation invariant and supported away from the trivial character.

[P] By the same orthogonality as in R324 §1 (F3),

\[
 2\sum_{D_-}|g|^2
 = n\|\mu\|_2^2-r\sum_{i,j}\mu_i\mu_j k(i-j)-1.
 \tag{25}
\]

Indeed, \(2\,1_{D_-}=1-s-\delta_1\) and \(|g(1)|=1\).

**Proposition 5 [P, conditional only on JR].** For every sufficiently large eligible prime, JR implies that every probability \(\mu\) on \(G\) satisfying

\[
                         \|\mu\|_2^2\ge\frac{2}{r}
 \tag{26}
\]

obeys

\[
                    \sum_{D_-}|g|^2\ge 10^{-90}r.
 \tag{27}
\]

**Proof.** Set \(c=10^{-90}\) and suppose instead that the left side of (27) is less than \(cr\).

Put \(a=\|\mu\|_2^2\), and write \(S=\sum_{D_-}|g|^2\). From (25) and \(|k|\le1\),

\[
                    na\le r+1+2S.
 \tag{28}
\]

We also have the exact identity

\[
 \langle\mu,L\mu\rangle
    =a-\frac{1+2S}{n}.
\]

Therefore contraction yields

\[
 \|\mu-L\mu\|_2^2
 \le2(a-\langle\mu,L\mu\rangle)
 =\frac{2+4S}{n}.
 \tag{29}
\]

Every coordinate of \(L\mu\) is at most \(1/M\), since \(\mu\) is a probability and \(k\le1\).

Define the excess

\[
 b_j=(\mu_j-1/m)_+,\qquad \beta=\sum_j b_j.
\]

Because \(1/M\le1/m\), (29) gives

\[
 \sum_j b_j^2\le\frac{2+4S}{n}.
\]

At most \(m\) coordinates can exceed \(1/m\). Consequently

\[
                   \beta\le \sqrt{\frac{m(2+4S)}n}.
 \tag{30}
\]

For all sufficiently large \(p\), this is at most \(3\sqrt c\).

Clip \(\mu\) at height \(1/m\) and redistribute the removed mass to coordinates below the cap. There is sufficient capacity because \(n\ge m\). This produces a probability \(\nu\) such that

\[
 0\le\nu_j\le 1/m,\qquad
 \|\mu-\nu\|_1=2\beta\le6\sqrt c.
 \tag{31}
\]

The polytope of probabilities with this cap is the convex hull of the uniform measures on \(m\)-element subsets. To see this directly, scale by \(m\); an extreme point of \(\{z\in[0,1]^G:\sum z=m\}\) cannot have two fractional coordinates, since they can be perturbed in opposite directions, and cannot have just one because \(m\) is an integer.

Thus JR, applied to every pair of extreme points independently, gives

\[
            \sum_{i,j}\nu_i\nu_j k(i-j)\le1-\delta.
\]

Changing one probability measure at a time in this bilinear form and using \(|k|\le1\) gives

\[
 \sum_{i,j}\mu_i\mu_j k(i-j)
           \le1-\delta+12\sqrt c.
 \tag{32}
\]

On the other hand, (25) and (26) imply

\[
 \sum_{i,j}\mu_i\mu_j k(i-j)
 =\frac{na-1-2S}{r}
 \ge1-\frac1{r^2}-\frac1r-2c.
 \tag{33}
\]

Since \(12\sqrt c+2c<\delta/2\), (32) and (33) contradict one another for large \(p\). This proves (27). \(\square\)

[P] This gives S1\((1/2)\) in the notation of R324 because \(1/((1/2)r)=2/r\). In fact (27) did not require \(\kappa(\mu)\ge1-c\).

[C] For the conjugation-invariant laws of the actual strip, R324 §1 (F1) and §2.2 Proposition A now imply the desired median dispersion in this core range. For example, at sufficiently large \(p\) the conclusion is \(V\ge c/4\).

[P: square scope] The reduction (25)-(33) works without a prime hypothesis. Its premise JR fails at squares. No claim is made that the reduction covers \(N_{\rm eff}>r/2\).

### 4.8 A second proved range: bounded difference multiplicity energy

[P, using the cited equidistribution input] The opposite end of the energy scale can also be excluded. This does not require the high-energy argument.

**Proposition 6.** For all sufficiently large eligible primes, (3) implies

\[
                         \min(E(A),E(B))>10000m^2.
 \tag{34}
\]

**Proof.** Write

\[
 w(t)=\#\{(a,b)\in A\times B:a-b=t\}.
\]

For the sign \(\sigma\) chosen in §4.3, let

\[
 \Omega_\sigma=\{t\in G:\sigma k(t)>1-10^{-16}\}.
\]

By the nonnegativity of the deficits in (3),

\[
             \sum_{t\in\Omega_\sigma}w(t)
             \ge(1-10^{-24})m^2.
 \tag{35}
\]

[C] The normalized Jacobi angles with one quadratic character fixed tend to the uniform circle law; in our normalization this says that the \(k(t)\) tend in empirical distribution to \(\cos\theta\) for \(\theta\) uniform on the circle. This follows from the two-lift expression in `research/fourier.md`, “Joint distribution on the even modes,” or the two-shift specialization of Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups* (1988), Chapter 9, Theorems 9.5-9.6, with distinct multiplicative shifts and nonzero monomial exponent vector, as checked in `research/gpt-independent-audit-scale-barrier-343.md`, §3. Kunisky's Theorem 3.9 is a convenient prime-field restatement. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[P] For clarity, the limiting mass of either arc defining \(\Omega_\sigma\) is \(\arccos(1-10^{-16})/\pi<10^{-7}\). The trivial character is immaterial. Hence at all sufficiently large primes

\[
                          |\Omega_\sigma|\le10^{-6}n.
\]

Cauchy-Schwarz in (35) shows that

\[
 \sum_t w(t)^2
 \ge\frac{(1-10^{-24})^2m^4}{10^{-6}n}
 >10^5m^2
 \tag{36}
\]

eventually, since \(m^2/n\to1/2\).

Counting equal differences gives

\[
 \sum_t w(t)^2=\sum_t d_A(t)d_B(t).
\]

Cauchy-Schwarz here would only control the larger energy, but a stronger elementary observation applies: for every \(t\), \(d_A(t),d_B(t)\le m\), and one can use the near-isometry (6) to compare their normalized overlap **in an averaged square norm**. Alternatively, for this particular low-energy assertion one may use the following simpler Fourier argument.

Let \(F_A=\mathcal F1_A\) and \(F_B=\mathcal F1_B\). Then

\[
 E(A)=n\sum_{x\in Q}|F_A(x)|^4,\qquad
 \sum_t w(t)^2=n\sum_{x\in Q}|F_A(x)|^2|F_B(x)|^2.
\]

By (6),

\[
                \|F_A-\sigma s F_B\|_2\le2\sqrt{\varepsilon m}.
 \tag{37}
\]

For the exceptional coordinate \(x=1\), \(F_A(1)=F_B(1)=m/\sqrt n\). At all other coordinates, (37) controls the difference of the absolute values. Letting \(D(x)=\big||F_A(x)|-|F_B(x)|\big|\), we have

\[
 \|D\|_2\le2\sqrt{\varepsilon m},\qquad
 \|F_A\|_\infty,\|F_B\|_\infty\le m/\sqrt n.
\]

These last estimates alone give an error of order \(\sqrt\varepsilon m^3\) when comparing energies, which is **not** sufficient at the \(m^2\) scale. To establish (34), one instead uses a one-sided character-arc bound on mixed energy only if an additional comparison is available.

Thus the above argument establishes the following corrected assertion without any further assumption:

\[
 \boxed{
 \sum_t d_A(t)d_B(t)>10^5m^2,\qquad
 \max(E(A),E(B))>10^5m^2.
 }
 \tag{38}
\]

It does **not** establish (34). I withdraw (34) as a proved assertion. Proposition 6 is to be read with conclusion (38), which follows immediately from (36) and Cauchy-Schwarz. \(\square\)

[P: scope] In particular, the diagonal case \(A=B\) has both energy exclusions. For rectangles the unconditional remaining range is most naturally written in terms of **mixed energy**:

\[
 10^5m^2
 <
 E(A,B):=\sum_t d_A(t)d_B(t)
 <
 0.501m^3.
 \tag{39}
\]

The upper bound follows from Theorem R345 and Cauchy-Schwarz.

[P: square scope] The equidistribution argument is field-general and consistent with the square counterexample, whose mixed energy has order \(m^3\). It cannot supply the prime-specific improvement.

### 4.9 The exact square counterexample

[P] Let \(q=r^2\) with \(r\) an odd prime and take the subfield multiplicative group \(Z=\mathbb F_r^\times\subseteq Q\). Its annihilator \(H_0=Z^\perp\) in \(G\) has size \((r+1)/2\). Here

\[
 M=\frac{r^2-1}{2r},\qquad m=\frac{r-1}{2},
 \qquad |H_0|=m+1.
\]

[C] `research/square-order-control.md`, “The Fourier frequencies carrying the discrepancy,” gives

\[
 k(0)=-1/r,\qquad k(j)=1\quad (j\in H_0\setminus\{0\}).
\]

[P] Take \(A=B\) to be \(H_0\) with one point removed. Then

\[
 R(A,A)=\frac{m(m-1)-m/r}{m^2}
       =1-\frac{1+1/r}{m}\longrightarrow1.
 \tag{40}
\]

Moreover,

\[
 d_A(0)=m,\qquad
 d_A(t)=m-1\quad(t\in H_0\setminus\{0\}),
\]

and \(d_A(t)=0\) off \(H_0\). It follows that

\[
 E(A)=m^2+m(m-1)^2=m^3-m^2+m.
 \tag{41}
\]

Hence (4), (5), and JR all fail for sufficiently large squares. In this control the common almost-period group is exactly \(H_0\), and the rounded patterns are singletons.

The spatial vector in (22) becomes \(1_Z\), with quotient

\[
                         (r-2)/r.
\]

This locates the failure of (24) directly, rather than merely noting that the desired final theorem happens to fail on squares.

### 4.10 Quartic and interval controls

[P] Three operators must not be conflated:

1. \(T\) is the genuine additive Paley matrix.
2. \(T_X\) is an arbitrarily distinguished compression of \(T\).
3. \(L\) is the fixed convolution on \(\widehat Q\) obtained from multiplication by the genuine \(s(x)=\chi(1-x)\) on \(Q\).

JR concerns the entries of \(L\), not the largest eigenvalue of \(T_X\). In the R343 and R344 control experiments, replacement of \(D\) by \(X_4\), a square dilate of \(X_4\), that dilate with one deletion, or an interval of \((p-5)/4\) points leaves \(L\) exactly unchanged. In particular, at \(p=257,1297,65537\) every \(A,B\) produces the identical JR statistic before and after each replacement. This is an algebraic identity, not a numerical assertion about the size of the statistic.

[P] The **payment** is not invariant under that replacement. Equation (25) uses the exact forbidden mask

\[
                    2\,1_{D_-}=1-s-\delta_1.
\]

For the quartic mask or its dilate this fails: a nontrivial order-two character of \(Q\) has a Fourier coefficient of magnitude \(|X_4|\) on the quartic mask or its dilate, whereas a genuine \(D_+\) coefficient has magnitude at most \((r+1)/2\). For the interval the identity is not even a mask identity on \(Q\) in general; its additive Fourier behavior also differs from that of \(D_+\), as proved in `research/claude-scale-barrier-343.md`, §4.7.

[P] There is a particularly direct test if one elects to change the multiplier itself to the quartic sign, rather than changing a compression. Let \(\zeta\) be the character of \(Q/X_4\) of order two. The replacement \(s'=\zeta\), or \(s'=-\zeta\) for the other coset, gives

\[
                         k'(j)=\pm M\,1_{\{j=\zeta\}},
\]

where \(\zeta\) is now regarded as an index of \(G\). For \(A=B+\zeta\),

\[
                         |R'(A,B)|=M/m\ge1.
\]

Deleting one mask point perturbs each \(k'\) entry by at most \(2/r\), and still gives a counterexample to the fixed loss asymptotically.

[P] The target would therefore be false for the analogous quartic **multiplier**. Its proof requires the actual Jacobi kernel, just as its payment requires the actual Paley mask. The interval edge witness of R343 is an additive short-frequency packet, and supplies no rectangle for this multiplier. No claim about an artificial interval multiplier is needed for this route.

### 4.11 Why this does not restate S1 or U(c)

[P] Identity (25) gives a connection between a **diagonal**, positive, weighted average of \(k(i-j)\) and forbidden spatial mass. Consequently proposing just that diagonal average at the core size, with arbitrary probability weights as in S1, would be too close to the recorded reformulation.

The new target has the following additional mathematical content:

- The two sets are independent and have no positivity relationship to one another except their indicators.
- The target is two-sided.
- A near-extreme rectangle entails a common translation-overlap dichotomy (7).
- A large group of almost-periods entails the integer equality (13) on the quotient, then (17) by parity.
- The prime contradiction comes from a **selected real character on a small spatial subgroup**, not from a gap for all spatial vectors.

[P] In particular, a proof of the core S1 statement alone does not supply the displayed proof of (4), and the reduction from JR to S1 is one-way here. I make no stronger claim of logical independence between conjectures for the genuine Paley sequence.

[C] This also respects the correction in `coordination/checkpoints/round-341.md`: the proved RNC theorem does not by itself discharge even the structured half of C24. The present argument uses the subsequent flat signed theorem in a new conditional extraction; it does not assume such a discharge.

## 5. Cited inputs, status, and exact gaps

### 5.1 Inputs

| Input | Status and exact use |
|---|---|
| `research/fourier.md`, opening LP and “Fourier formulas” | [C] Fourier conventions and actual ratio masks; the needed orthogonality computations are repeated in §§4.1 and 4.7. |
| `research/claude-dispersion-proof-route-324.md`, §§0, 1 (F1), (F3), 2.1, 2.2 Proposition A, 3 | [C] Definition of the structured payment and identification of the remaining diffuse obligation. |
| `research/gpt-weighted-redei-342.md`, §4.4 (4) | [C] Prime operator bound for support at most \(1.03r\), applicable to the small-\(K\) alternative of §4.6. |
| R342 line A2 Corollary F, quantitative form quoted in `research/claude-independent-audit-density-scale-input-343.md`, §3; scope discussed in `research/gpt-independent-audit-scale-barrier-343.md`, §§4-5 | [C] Prime flat signed bound (24), used for \(1\le K\le10001\). Agent acceptance reported in `coordination/checkpoints/round-342.md`. This is the essential project citation to check against the original in an audit. |
| Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Ch. 9, Theorems 9.5-9.6; Kunisky, arXiv:2303.16475, Theorem 3.9, nonzero exponent vector | [C] Only the optional low-mixed-energy exclusion (38); two distinct shifts \(1,\chi\), with fixed monomials. The main first-step theorem does not depend on Katz. |
| `research/square-order-control.md`, “The Fourier frequencies carrying the discrepancy” | [C] Exact annihilator values used in (40). |
| `research/claude-route-status-audit-332.md`, row C24, §3 filters 1-13 | [C] Project-level interpretation and scope, not a mathematical implication beyond those stated. |

### 5.2 Precise arithmetic gap

[P] Write \(\sigma=\operatorname{sign}R(A,B)\), and let the missing-entry weight be

\[
                 e(t)=1-\sigma k(t)\in[0,2].
\]

The first-step proof uses

\[
 \sum_{a\in A,b\in B} e(a-b)\le\varepsilon m^2
\]

to infer, for each \(t\), that most of the translated rows from \(A+t\) have at least \(d_B(t)\) entries of very small deficit against \(B\).

The lower bound (9) is

\[
                  2\alpha_B(t)-1-10^{-5}.
 \tag{42}
\]

This is the exact place where the argument stops. It becomes nonpositive below \(1/2\), even if the deficit of the original rectangle is taken to zero.

To move below \(1/2\), one needs multiple translates to certify **different** good columns of one exterior row.

[P] The column arithmetic for two translates can be written explicitly. Suppose \(x=a+t=a'+u\), where \(a,a'\in A\) are good. Set

\[
 C_t=B\cap(B+t),\qquad C_u=B\cap(B+u).
\]

On each of these column sets the total deficit of row \(x\) is at most \(10^{-5}m\). Hence on their union it is at most \(2\cdot10^{-5}m\). If \(x\) is an exterior nonexceptional row, (8) requires

\[
 \frac{|C_t\cup C_u|}{m}
      \le\frac12+\frac32\cdot10^{-5}.
 \tag{43}
\]

Equivalently,

\[
 \frac{|B\cap(B+t)\cap(B+u)|}{m}
 \ge\alpha_B(t)+\alpha_B(u)-\frac12-1.5\cdot10^{-5}.
 \tag{44}
\]

No individual character-sum bound is used in (43)-(44).

This is an actual three-fold intersection restriction, not contained in a calculation with just the maximum of the two overlaps. Its missing use is to show that a set with many overlaps just below \(1/2\) cannot meet these restrictions on all the necessary exterior rows, except in a case leading to a large period subgroup or another prime-specific obstruction.

[P] The situation is not solved by (44) alone: if most translated row intersections lie inside \(A\), the exterior qualification removes them from the test. Counting how many remain outside is part of the next problem.

### 5.3 Precise theta gap

[P] Even completing JR leaves the range

\[
                 \|\mu\|_2^2<2/r.
\]

At a smaller collision norm, the lower bound in (33) need not be close to one. Thus there is no justification for applying a near-maximal rectangle theorem to that range.

[C] R324 §3 records, independently, the need for a diffuse lower bound on forbidden mass together with an anti-concentration estimate and control of the off-aligned remainder. Neither (4) nor (27) supplies these.

[P] Consequently the proposed campaign is a campaign on the core-size inverse problem, not a proposal to obtain (G) in three rounds.

### 5.4 Stop-rule check against existing bounds

[P] Use the dimensionless statistic

\[
 \mathcal E(A,B)=\frac{\max(E(A),E(B))}{m^3}
\]

on rectangles satisfying (3).

| Available information | Bound on \(\mathcal E\) in this application |
|---|---:|
| Elementary counting | \(1\) |
| Contraction and entry cap, without the prime contradiction | The overlap dichotomy (7); a subgroup of order comparable to \(m\) is still permitted, so no unconditional loss below \(1\) follows from that argument |
| R341 RNC and direction counts alone | No direct estimate on the translation energies of character sets; their input consists of field-point configurations |
| R342 B2 alone after rounding | Excludes the extracted flat test when \(|Y|\le1.03r\); leaves larger fixed multiples of \(r\) |
| R342 flat signed theorem after the new extraction in this round | \(\mathcal E<0.5002\), hence \(<0.501\) |
| Next-round requirement | \(\mathcal E\le0.45\) |

[P] The main reason for choosing \(0.45\), rather than an incremental improvement of \(0.501\), is that the single-translate proof has the limiting inequality

\[
 \frac{E(A)}{m^3}
 \le \frac{|H|}{m}
     +\left(\frac12+\eta\right)
       \frac1m\sum_{t\notin H}\alpha_A(t)
 \le\frac12+\eta+\frac{|H|}{m}.
 \tag{45}
\]

Sending the cutoff for \(|H|/m\) and the overlap slack \(\eta\) to zero still gives \(1/2\), not \(0.45\).

[P] There is also a simple check showing why this is not just an artifact of a loose use of (1). Consider the abstract overlap profiles of a random subset \(A\) of size \(m\) in a cyclic subgroup of order \(2m+o(m)\). The typical nonzero overlap is approximately \(m/2\), and normalized energy approaches \(1/2\). This can be realized, for instance, in the abstract cyclic group of order \(2m\) by choosing \(m\) elements uniformly: for fixed nonzero \(t\), the expected overlap is \(m(m-1)/(2m-1)\), and concentration follows by sampling without replacement, since replacing one chosen element changes the overlap by at most four. A union bound gives simultaneous deviations \(o(m)\) with probability tending to one. Equivalently, one can take a sequence of such subsets with maximum deviation \(O(\sqrt{m\log m})\), by the bounded-difference martingale for a random ordering.

[P] For completeness, the concentration argument takes the first \(m\) places of a random permutation of \(2m\) elements. In the exposure martingale for \(d_A(t)\), completions corresponding to two possible next exposed elements can be paired by interchanging those two elements. The resulting chosen sets differ by at most one exchange, so the conditional expectations differ by at most four. The usual bounded-difference estimate, obtained by applying the exponential moment bound to the successive centered increments, gives a tail at most \(2\exp(-u^2/(64m))\). Taking \(u=20\sqrt{m\log m}\) and union bounding over translations proves the assertion.

[P] This is a check on the overlap-profile method, **not** a construction of a Jacobi rectangle, and not a claim that the character groups of eligible primes always have a subgroup of that order. It demonstrates why the present proof and a mere reduction of its error tolerances do not meet the next-round criterion.

[N] I found no existing argument in the supplied record that establishes \(0.45\) on the near-maximal JR rectangles. Claims that all possible consequences of R341 and R342 have been exhausted would be stronger than this comparison and are not made here.

## 6. Open lemma for the next round

### 6.1 The proposed assignment

[N: open lemma JR45] For every sufficiently large prime \(p\equiv1\bmod4\), set

\[
 r=\sqrt p,\quad n=(p-1)/2,\quad m=\lfloor n/r\rfloor,\quad
 k(j)=r^{-1}\sum_{x\in Q}\chi(1-x)j(x).
\]

For \(A,B\subseteq\widehat Q\), \(|A|=|B|=m\), prove

\[
 \boxed{
 \left|\sum_{a\in A,b\in B} k(a-b)\right|
       \ge(1-10^{-40})m^2
 \quad\Longrightarrow\quad
 \max\left\{
 \sum_t|A\cap(A+t)|^2,\,
 \sum_t|B\cap(B+t)|^2
 \right\}\le0.45m^3.
 }
 \tag{JR45}
\]

[P: available inputs] One may assume the common subgroup \(H\) and estimates (4), the near-isometry (6), the two-translate inequality (44), and their versions with \(A,B\) interchanged.

[P: multiple-translate version] More generally, take an exterior nonexceptional row \(x\notin A\) and any \(t_1,\ldots,t_j\) with \(x-t_i\) good in \(A\). Then the proof of (43) gives

\[
 \boxed{
 \left|B\cap\bigcup_{i=1}^j(B+t_i)\right|
 \le \left(\frac12+\frac{j+1}{2}\,10^{-5}\right)m.
 }
 \tag{46}
\]

This holds for every fixed \(j\), and in fact for any \(j\) with a useful right side. The proof is to add the \(j\) individual deficit bounds on their union and use the absolute exterior row-mean bound. It remains valid over squares; it is intended to be combined with the prime-specific (4).

[N: suggested attack] Work first with \(j=2,3\). If both overlap profiles have many entries in the interval \([0.4,0.5001]\), (44) requires triple intersections of substantial size for all relevant exterior rows. Seek a dichotomy between a large common period subgroup and a failure of (46) on more exterior rows than (8) permits. The latter is not a request for U(c), and the former is already excluded by the first step here.

### 6.2 Finite diagnostic

[N: proposed, not run] At \(p=4001\), \(n=2000\) and \(m=31\). One can test the translate mechanism without an SDP:

1. Choose a primitive root \(g\), and compute the length-2000 real Fourier transform of the row \(\chi(1-g^{2j})\), divided by \(\sqrt{4001}\).
2. For any candidate \(B\) of size 31, choose \(A\) consisting of the best 31 rows for \(\sum_{b\in B}\sigma k(a-b)\), for each sign \(\sigma\).
3. Alternate the analogous optimization of \(B\) and \(A\). Record the actual rectangle deficit, not a thresholded claim of satisfying \(10^{-40}\).
4. Compute the overlap arrays, the mixed energy, and the exterior union quantities in (43) and (46).
5. As a separate combinatorial test use random 31-subsets of a subgroup of order 64 if working in an abstract cyclic control group with that divisor, or 31-subsets of the order-80 subgroup of \(\mathbb Z/2000\mathbb Z\) for the actual group. Compare the exterior coverage to the half-coverage threshold.

[P] At this finite size the floor error \(1-m/M\) already exceeds the asymptotic tolerance used in (6). The diagnostic is therefore a test of the mechanism with its actual numerical error terms, not a test of the literal asymptotic implication with \(10^{-40}\). The moment result (41) gives an exact square comparison independently of floating-point computation.

## Verdict

[P] **Outcome (A) for the first step, conditional on the accepted R342 Corollary F in its quoted quantitative form.** A near-maximal Jacobi rectangle forces a common subgroup of almost-periods. Its order is less than \(10^{-4}m\), and the normalized additive energies of both character sets are less than \(0.501\).

[P] The new extraction is the sequence

\[
 \text{near-maximal rectangle}
 \ \Longrightarrow\
 \text{common almost-period subgroup}
 \ \Longrightarrow\
 \text{rounded coset patterns}
 \ \Longrightarrow\
 1_I*1_I=1_J*1_J
 \ \Longrightarrow\
 \text{real flat Paley character}.
\]

The last character is excluded at primes by the R342 arithmetic bound. The subfield annihilator realizes the forbidden case at squares.

[P] The opposite, low-mixed-energy range is excluded by (38), with the stated equidistribution citation. No separate lower bound on the smaller individual energy was proved. The surviving mixed-energy range is (39).

[N] **Open:** JR, JR45, the unrestricted structured and diffuse portions of C24, (G), and Conjecture 26. The proposed continuation test is JR45, not a further improvement in the almost-period subgroup cutoff. Stop the campaign if that test is not proved in the next authorized round, unless the full rectangle target is settled.

Sources
- Randomstrasse101: Open Problems of 2025 (https://arxiv.org/pdf/2603.29571)
-  (https://arxiv.org/pdf/1907.05971)
-  (https://arxiv.org/pdf/2303.16475)
- Equidistributions of Jacobi sums (https://arxiv.org/abs/1809.04286?utm_source=openai)
- **Theorem 1.** There exists a constant \(C\) such that for all \(q\) and all integers \(m\geq 2\), \(s\geq 1\) and for all nonempty subsets \(\mathcal A_1\subseteq\mathcal X_q\), \(\mathcal A_2\subseteq\mathcal X_q\), \(\mathcal B\subseteq\mathcal X_q^{m-2}\), we have (https://arxiv.org/pdf/2005.14358?utm_source=openai#page=2)
- 2

# XUANCHENG SHAO

On the other hand, observe th (https://arxiv.org/pdf/1308.2247?utm_source=openai#page=2)
