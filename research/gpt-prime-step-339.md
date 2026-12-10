# R339: the prime step, milestone (G). No proof; a line-augmentation obstruction for independent codes

Worker: GPT Astra (gpt-6.2-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator through .paley-local/openai_research.py on 2026-12-10. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-339-gpt-raw-output.md. Brief: coordination/missions/round-339/gpt-prime-step-339.brief.md.

---

## 1. Verdict

[C] **I found finite LP and SDP bounds below \(\sqrt p\) for \(\omega(P_p)\), but no published proof of (G)** or of a uniform fixed-factor saving by the ordinary local theta LP. The Hanson–Petridis bound is for cliques, not theta. ([arxiv.org](https://arxiv.org/pdf/1907.05971))  
[P] **Line chosen: C18, independent codes in \(H\boxtimes H\).** R204’s line construction forbids repeated coordinates because it seeks a matching. C18 itself has no such restriction, so a line can be augmented by an entire independent fiber, not just one word.  
[P] **Outcome (C).** For every sufficiently large prime, the exact optimum among codes retaining at least \(8192\sqrt p\) words of the normalized R204 line is \(n/2+\alpha(H)\), even with arbitrary deletions, arbitrary new words, and both coordinates allowed to repeat. This is \(n/2+O(\sqrt p)\), not the required \((1/2+\epsilon)n\). The unrestricted code problem and (G) remain open.

## 2. Literature findings

- [C] **Ordinary theta versus Schrijver theta.** Mark Magsino, Dustin G. Mixon and Hans Parshall, *Linear programming bounds for cliques in Paley graphs*, arXiv:1907.05971, equations (2)–(3), Proposition 2, Figure 1 and Table 1. They obtain \(\omega(P_p)\le 1+\vartheta(\overline H)\), give the circulant LP, and separately compute the strengthened program with entrywise nonnegativity. For most tested primes \(p<3000\), the floors of both bounds agree with the floor of Hanson–Petridis; for 17 primes the **strengthened** bound has floor one lower than Hanson–Petridis. Their infinite-improvement conjecture concerns that strengthened program. An upper certificate for it is not an upper certificate for ordinary theta. ([arxiv.org](https://arxiv.org/pdf/1907.05971))
- [P] **Even the literal question about an ordinary-theta certificate below \(\sqrt p\) has a finite positive answer.** At \(p=13\), \(4\) generates \(Q\) of order six and the allowed neighbor ratios are \(4,4^{-1}\), by reduction modulo 13. Thus \(H=C_6\). An alternating triple is independent, so \(\theta_-\ge3\) and the product identity gives \(\theta_+\le2\). An edge attains 2 on the clique side. Hence \(1+\theta_+=3<\sqrt{13}\). This is a finite certificate, not (G). The product identity used here is the field-general one in `research/fourier.md`.
- [C] **Clique theorems.** Brandon Hanson and Giorgis Petridis, *Refined estimates concerning sumsets contained in the roots of unity*, Proc. London Math. Soc. **121** (2020), 287–292, arXiv:1905.09134, prove \(\omega(P_p)(\omega(P_p)-1)\le (p-1)/2\), hence \(\omega(P_p)\le(1+\sqrt{2p-1})/2\). Daniel Di Benedetto, József Solymosi and Ethan P. White, *On the directions determined by a Cartesian product in an affine Galois plane*, arXiv:2001.06994, recover the bound from a direction theorem. Neither theorem bounds the ordinary local theta optimum. ([arxiv.org](https://arxiv.org/abs/1905.09134))
- [C] **Yip’s extensions.** Chi Hoi Yip, *On the clique number of Paley graphs of prime power order*, arXiv:2004.01175, extends the polynomial method to \(q=p^{2s+1}\); one of his bounds is \(p^s\lceil\sqrt{p/2}\rceil\). His *On the directions determined by Cartesian products and the clique number of generalized Paley graphs*, arXiv:2010.01784, gives direction bounds over prime powers. His *Exact values and improved bounds on the clique number of cyclotomic graphs*, arXiv:2304.13213, gives \(\omega(\operatorname{Cay}(\mathbb F_q^+,S))\le\sqrt{|S/S|}+\sqrt{q/p}\) for odd powers \(q\) under its hypotheses \(S=-S\), \(S/S\ne\mathbb F_q^\times\). His *Restricted sumsets in multiplicative subgroups*, Canad. J. Math. **78** (2026), 594–618, treats restricted sumsets; for example, nonzero squares cannot equal \(A\mathbin{\hat+}A\) when \(q>13\). These are conclusions about actual sets. None asserts the same inequalities for a PSD matrix. ([arxiv.org](https://arxiv.org/abs/2004.01175?utm_source=openai))
- [C] **SDP hierarchies.** Gvozdenović, Laurent and Vallentin, *Block-diagonal semidefinite programming hierarchies for 0/1 programming*, arXiv:0712.3079, report finite Paley computations; Kobzar and Mody, arXiv:2304.08615, extend the \(L^2\) computations to primes between 821 and 997. Kunisky and Yu, *A degree 4 sum-of-squares lower bound for the clique number of the Paley graph*, arXiv:2211.02713, prove an \(\Omega(p^{1/3})\) **lower** bound on the relaxation. Wang, Shen and Kobzar, *Lower Bound on the Block-Diagonal SDP Relaxation of the Clique Number for Seidel Spectrum Bounded Graphs*, Theorem 3.4 and Corollary 3.10, give square-root-order lower bounds at fixed block-diagonal level, including localization results; they explicitly distinguish an exponent obstruction from a constant-factor obstruction. Gaar and Pucher, *The exact subgraph hierarchy and its vertex-transitive variant for the stable set problem for Paley graphs*, Discrete Applied Mathematics **379** (2026), 523–541, show that the ordinary exact-subgraph hierarchy stays at theta up to a threshold level and study the vertex-transitive variant. These results do not establish (G). ([arxiv.org](https://arxiv.org/abs/0712.3079?utm_source=openai))
- [C] **Later spectral work and the status of the conjecture.** Dmitriy Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, obtains clique consequences **conditional** on localized spectral-edge convergence; in particular, the \(a\ge3\) prediction would improve on Hanson–Petridis. The sharp ordinary one-local theta asymptotic is posed as Conjecture 26 by Randomstrasse101, recorded in arXiv:2603.29571. Chen, Hu, Hu, Wang and Yang, arXiv:2610.22971, prove sharp expectation asymptotics for **random** circulants of odd order, not deterministic Paley local graphs. I found no uniform fixed-factor local-theta theorem in this search. That last statement is a search finding, not a theorem of nonexistence. ([arxiv.org](https://arxiv.org/abs/2303.16475?utm_source=openai))

## 3. The line-augmentation obstruction

[P] I prove the obstruction over every odd field of order \(q\equiv1\bmod4\), writing \(r=\sqrt q\) and \(n=(q-1)/2\). This is intentional: it is an **upper bound on a construction**, not an upper bound on \(\theta_+\). The only use of primality below is a further, additive sharpening of the obstruction.

[P] Fix a nonsquare \(a\), and put
\[
L=\{(x,ax+1):x,ax+1\in Q\}.
\]
For every sufficiently large \(q\),
\[
\boxed{\quad
\max_{\substack{C\text{ independent in }H\boxtimes H\\
                 |C\cap L|\ge8192r}} |C|
     =\frac n2+\alpha(H).
\quad}                                                        \tag{1}
\]
The constant \(8192\) is not optimized. The substantive point is the \(\sqrt q\) threshold in a statement about **nonmatching** codes.

### Attainment

[P] The second coordinates of \(L\) are exactly the \(y\in Q\) with \(\chi(y-1)=-1\). There are \(n/2\) of these by the local degree count in `research/fourier.md`. Distinct line words have opposite coordinate-difference signs, so \(L\) is independent. If \(I\) is any independent set of \(H\), then
\[
                         L\ \cup\ (I\times\{1\})                  \tag{2}
\]
is independent: between the two parts the second-coordinate difference is always nonsquare, **even if the first coordinates coincide**. This gives the right side of (1) and meets the intersection threshold eventually. Nothing fails on squares.

### A bound for outsiders that permits repeated coordinates

[P] Let \(S=\{x:(x,ax+1)\in C\cap L\}\), \(k=|S|\), and \(b=|C\setminus L|\). For \(k\ge128r\) I claim
\[
                         b\le (32r+64)\frac qk .                 \tag{3}
\]
This is where a matching-only argument would be insufficient.

[P] For a word \((u,v)\notin L\) put \(t=(v-1)/a\), so \(u\ne t\). For \(x\in S\setminus\{u,t\}\), simultaneous signs
\(\chi(x-u)=1,\ \chi(x-t)=-1\) are forbidden: they give a square difference in both coordinates. Write
\[
 A_z=\sum_{x\in S}\chi(x-z),\qquad
 B_{z,w}=\sum_{x\in S}\chi((x-z)(x-w)).
\]
Expanding \((1+\chi(x-u))(1-\chi(x-t))\) and allowing a total error of 8 at the two omitted points gives
\[
                      k\le |A_u|+|A_t|+|B_{u,t}|+8.              \tag{4}
\]
Thus for \(k>32\) at least one sum has magnitude at least \(k/4\).

[P] There are at most \(16q/k\) exceptional labels \(z\) with \(|A_z|\ge k/4\). Indeed the quadratic-character translation Gram matrix is \(qI-J\): the off-diagonal sum is \(-1\), by the substitution \(y=(x-z)/(x-w)\), and the diagonal sum is \(q-1\). Thus \(\sum_z A_z^2=qk-k^2\).

[P] There are at most \(32q/k\) exceptional **unordered pairs** with \(|B_{z,w}|\ge k/4\). To see this, associate to each such pair the vector \(h_{z,w}(x)=\chi((x-z)(x-w))\). Its squared norm is at most \(q\). Two different unordered pairs have inner product of magnitude at most \(3r\): for disjoint pairs this is the four-root Weil bound; for pairs sharing a root, deleting that root leaves a two-root sum with an error at most one. For \(h\) exceptional pairs, sum the vectors with signs chosen to make all their inner products with \(1_S\) positive. Cauchy–Schwarz gives
\[
             (hk/4)^2\le k\big(hq+3r h(h-1)\big).
\]
For \(k\ge128r\) this yields \(h\le32q/k\). The cited character-sum input is Lidl–Niederreiter, *Finite Fields*, Theorem 5.41. This argument also works on squares. ([people.cs.uchicago.edu](https://people.cs.uchicago.edu/~laci/papers/span1.pdf?utm_source=openai#page=14))

[P] In any one row or any one column of the code, the other coordinates form an independent set in \(H\), of size at most \(r\). Here is a field-general proof of that last bound. If \(I\) has all nonzero differences nonsquare and \(d\) is nonsquare, then \(I\times I\to\mathbb F_q\), \((i,j)\mapsto i+dj\), is injective: a nontrivial collision would equate a nonsquare difference to a square. Thus \(|I|^2\le q\). Each exceptional single label can therefore account for at most \(2r\) words, once as \(u\) and once as \(t\). Each exceptional unordered pair accounts for at most two words, since \((u,t)\) determines \(v\). Inserting the two counts into (4) proves (3). In particular, coordinate repetition costs a factor \(r\) for the single-label exceptions, **not** for the pair exceptions.

### From the outsider count to the exact optimum

[P] Every outsider \((u,v)\) with \(v\ne1\) conflicts with at least
\[
                         D(q):=\frac{q-6-11\sqrt q}{16}-4        \tag{5}
\]
words of the **full** line. For strict conflicts, prescribe positive signs to the four linear factors
\[
                         x,\quad ax+1,\quad x-u,\quad ax+1-v.
\]
Their roots are distinct: \(u\in Q\) whereas \(-1/a\notin Q\); \(v\notin\{0,1\}\); and \(u\ne(v-1)/a\). Expand the product of the four sign indicators. The single sums vanish, the six two-factor sums have magnitude one, the four three-factor sums have magnitude at most \(2r\) each, and the four-factor sum has magnitude at most \(3r\). Removing the four roots costs at most four after division by 16. This proves (5), including on square fields. The underlying four-root test is also in R204, “Rigidity at a Möbius component”; the point here is to reach its near-full-line regime **without injective projections**. ([people.cs.uchicago.edu](https://people.cs.uchicago.edu/~laci/papers/span1.pdf?utm_source=openai#page=14))

[P] It suffices now to consider \(|C|\ge n/2\). The number of missing line words satisfies
\[
                  |L\setminus C|=n/2-k\le b.
\]
If \(k\ge8192r\), (3) gives \(b\le q/256+r/128\), strictly less than \(D(q)\) for all sufficiently large \(q\). By (5), no outsider with \(v\ne1\) is possible. All outsiders are therefore in the single column \(1\), where there are at most \(\alpha(H)\) words. Together with (2) this proves (1).

[P] **Prime-specific sharpening and square control.** At primes, multiplying an independent set by a nonsquare makes it an ambient Paley clique. Hanson–Petridis therefore bounds the additive term in (1) by \((1+\sqrt{2p-1})/2\). This invocation of the prime-field clique theorem is not valid in general at squares. It is not needed for (1), and even its stronger additive estimate cannot turn the construction into a proportional gain. At \(q=r^2\) the independent-code ceiling from the exact theta value is \((r+1)^2/4=n/2+(r+1)/2\), consistent with (1); see `research/square-order-control.md`, “A square-order comparison.” ([arxiv.org](https://arxiv.org/abs/1905.09134))

## 4. Cited inputs and exact gap

[C] The implication used to select C18 is R204, “An explicit extra word”: theta multiplicativity, the independent-set bound and the transitive product identity give, for a code of size \(m\),
\[
                         \theta_+\le n/\sqrt m .
\]
Thus \(m\ge(1/2+\epsilon)n\) would prove (G). This implication is field-general; its premise fails asymptotically on squares by the exact square-order value. The external arithmetic input to (1) is only the complete multiplicative character bound cited at (4)–(5). Hanson–Petridis is used only **after** (1). ([people.cs.uchicago.edu](https://people.cs.uchicago.edu/~laci/papers/span1.pdf?utm_source=openai#page=14))

[P] **Gap.** There is no step showing that a code with small intersection with every such line exists, or that it cannot exist. In particular, (3) is an upper bound when \(k\) is large, not an inverse theorem forcing \(k\) to be large. Nor does a theta lower certificate have to come from an independent code. The result does not justify the coordinator’s proposed necessity of a weighted polynomial method.

## 5. Failing inequality and finite test

[P] For the line-augmentation method the failing inequality is exactly
\[
             \max_{|C\cap L|\ge8192\sqrt p} (|C|-n/2)
                    =\alpha(H)\ \stackrel{\rm needed}{\ge}\ \epsilon n .
\]
It fails since \(\alpha(H)\le\sqrt p\); equality on the **left** is why this is an obstruction for the whole specified method class rather than the failure of a particular augmentation. Consequently any C18 construction achieving fixed gain must eventually retain **fewer than \(8192\sqrt p\) words of each normalized line**, not merely omit a positive fraction of one.

[P] **Test at \(p=4001\) that does not require the asymptotic threshold.** Take \(a=3\), a nonsquare since \(4001\equiv5\bmod12\). The line has 1,000 words and (5) gives \(D(4001)>200\). Thus **any code retaining 800 of the 1,000 line words has all its outsiders in column 1**: deleting 200 words cannot remove all strict conflicts of even one other outsider. An integer-only numerical test is to form \(S_0=\{x\in Q:3x+1\in Q\}\) and minimize
\[
 \#\{x\in S_0:x-u\in Q,\ 3x+1-v\in Q\}
 \quad\text{over }u,v\in Q,\quad v\notin\{1,3u+1\}.
\]
The minimum must exceed 200. This tests the obstruction on genuine prime-field words with no theta solver, floating-point tolerance, or assumption that the code is a matching.

Sources
-  (https://arxiv.org/pdf/1907.05971)
- [1905.09134] Refined Estimates Concerning Sumsets Contained in the Roots of Unity (https://arxiv.org/abs/1905.09134)
- On the clique number of Paley graphs of prime power order (https://arxiv.org/abs/2004.01175?utm_source=openai)
- Block-diagonal semidefinite programming hierarchies for 0/1 programming (https://arxiv.org/abs/0712.3079?utm_source=openai)
- Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs (https://arxiv.org/abs/2303.16475?utm_source=openai)
- Theorem 3.7 (A. Weil) Let \(f(x)\) be a polynomial over \(GF(q)\) which is not of the form \(c \cdot (g(x))^k\) for any polynomial \(g\) over \(GF(q)\) and scalar \(c \in GF(q)\). Let \(t\) denote the number of distinct roots of \(f\) in the algebraic closure of \(GF(q)\). Let \(\chi\) be a multiplicative character of order \(k\) over \(GF(q)\). Then (https://people.cs.uchicago.edu/~laci/papers/span1.pdf?utm_source=openai#page=14)
