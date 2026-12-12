## 1. Result

[P] **Target: a priced exchange of words in \(H\boxtimes H\) that retains at least \(p^{3/5}\) words of a nonsquare-slope line. Outcome (B): the target is false.** Even allowing arbitrary off-line proposals, repeated coordinates, and deletion of conflicting proposals, the maximum net gain in this class is exactly \(\alpha(H)\) for all sufficiently large primes. It is attained by adding one entire independent fiber without removing any line word.

[P] The obstruction is quantitative: an independent code with \(\Omega(p)\) off-line words can retain only \(O(\sqrt p)\) words of the line. The proof uses the variance of the number of conflicts seen by a line word, after extracting proposals with disjoint pairs of shifts. It neither uses nor implies \(U(c)\).

## 2. Campaign plan

- [P: definitions] Fix a nonsquare \(a\), and let \(L=\{(x,a(x-1))\in Q^2\}\). For any list \(Y\subseteq Q^2\setminus L\), let \(N_L(Y)\) be its conflict neighborhood in \(L\), and let \(d_Y(y)\) count its conflicts inside \(Y\). A conflict is adjacency in the strong product.
- [N: proposed target, refuted below] For all large eligible primes, with \(|L\setminus N_L(Y)|\ge p^{3/5}\), achieve the **net score** \(\sum_{y\in Y}(1+d_Y(y))^{-1}-|N_L(Y)|\ge n/100\).
- [P,C: payment] Random-order thinning turns this score into an independent code of size at least \(0.51n\). This pays C18 in `research/claude-route-status-audit-332.md`, Section 2, hence \(\theta_+\le\sqrt{p/1.02}\); no other obligation remains for (G). It would not prove Conjecture 26.
- [P: square-failing input sought] The required prime-specific input was an **excess of extractable off-line words over the number of line words they cost**. At \(q=r^2\) the net score, even without a retention condition, is at most \((r+1)/2\) by the subfield clique partition. The attack below shows why the proposed way of obtaining that excess fails at primes too.
- [P,C: controls and filters] No \(D_+\)-compression occurs. Replacing the distinguished \(D_+\) by \(X_4\), its square dilate, or an interval changes the score by exactly zero: \(H\), \(L\), and all conflicts stay fixed. Filter 7 matters: the **retained** words are on a line, but there is no curve, degree, or matching restriction on the **added** words. Filter 13 matters: C18 does not prescribe any growing line intersection or charge the entire neighborhood of a proposed list. The other filters in R332 Section 3 concern methods not used here, apart from the square test above.
- [N: first and contingent steps] First test whether \(p^{3/5}\) line words can survive an independent exterior set of size \(n/100\). Only on success: find exterior lists with reciprocal-degree mass at least \(n/100\), then prove that their mass exceeds the neighborhood charge by \(n/100\). Budget: at most two further rounds, neither needed.
- [P: stop rule] Stop on a uniform \(O(\sqrt p)\) upper bound for the number of survivors against every independent exterior set of size at least \(n/100\). The trivial upper bound is \(|L|=n/2\). R341 and R342 bound single-coordinate sign patterns and, in particular, the size of each independent fiber by \(O(\sqrt p)\); they give no such survivor bound just by applying those estimates to the fibers. Even the single-proposal conflict count below leaves \(\Theta(p)\) survivors. The stop test requires **simultaneous** conflicts, not a better fiber bound. It is met in Section 4.

## 3. Literature findings

[C] The public target is Bandeira et al., *Randomstrasse101: Open Problems of 2025*, Conjecture 26, on the complement of the Paley 1-localization. Magsino, Mixon and Parshall, *Linear programming bounds for cliques in Paley graphs*, Proposition 2, give the circulant theta LP. Neither gives the exchange inequality or (G). The relevant project comparison is R332, rows A7 and C18: restricting a maximum ambient code, augmenting a line by one word, and bounding matchings subject to low-degree algebraic concentration are different from permitting arbitrary exterior words while retaining a specified part of a line. ([randomstrasse101.math.ethz.ch](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/?utm_source=openai))

[C] The arithmetic used here is the prescribed-sign pattern estimate for distinct linear shifts. A precedent is Blass, Exoo and Harary, “Paley graphs satisfy all first-order adjacency axioms,” *J. Graph Theory* **5** (1981), 435-439. For the precise black box, Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, Theorem 3.7, states Weil's bound \((d-1)\sqrt p\) for a quadratic character sum of a degree-\(d\) polynomial not a constant times a square. Only \(d\le4\) is needed. I found neither the retained-line extremum below nor a proof of (G) in the sources checked. This is not a priority claim. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/pdf/10.1002/jgt.3190050414?utm_source=openai))

## 4. First step and exact extremum

### 4.1 The line, its free fiber, and the payment

[P] Put \(D_-=\{x\in Q:\chi(x-1)=-1\}\). The parameters of \(L\) are exactly \(D_-\); in particular \(|L|=n/2\) by `research/fourier.md`, “Feasible parameters and objective.” Two distinct line words have coordinate differences with opposite characters because their slope is \(a\). Thus \(L\) is independent. Moreover **the whole row with first coordinate \(1\) has no conflicts with \(L\)**: for every line parameter \(x\), the first difference \(x-1\) is a nonsquare. Consequently
\[
                       \alpha(H\boxtimes H)\ \ge\ n/2+\alpha(H).                \tag{1}
\]
The extra words need not form a matching. These facts hold at squares as well.

[P] For a finite proposal set \(Y\), order its words uniformly at random and select each word that precedes all its neighbors in \(Y\). Adjacent words cannot both be selected, and word \(y\) is selected with probability \(1/(1+d_Y(y))\). Some independent \(E\subseteq Y\) therefore has size at least the proposed reciprocal-degree mass. Adjoin \(L\setminus N_L(Y)\); this gives an independent code whose size is at least \(|L|\) plus the net score. For a score of \(n/100\), multiplicativity of theta on strong products and the vertex-transitive identity in `research/fourier.md`, opening paragraph, give
\[
             0.51n\le \theta(H)^2,\qquad
             \theta_+=n/\theta(H)\le \sqrt{(p-1)/1.02}.
\]
This is the C18 payment, not a claimed bound from (1). The graph-theoretic implication holds at squares. ([www2.math.ethz.ch](https://www2.math.ethz.ch/t3/fileadmin/math/ndb/00238/07403/Lovasz_eth_orth1.pdf?utm_source=openai#page=10))

[P] **Independent square check on the price.** At \(q=r^2\), \(Q\) partitions into \((r+1)/2\) cosets of \(\mathbb F_r^\times\). Each is a clique: multiplication by a square preserves square differences. Their pairwise Cartesian products partition \(Q^2\) into \(((r+1)/2)^2\) strong-product cliques. The rounding argument thus bounds the net score by
\[
                        ((r+1)/2)^2-(q-1)/4=(r+1)/2 .
\]
This verifies square failure without assuming the conclusion about theta. It also shows why an additive improvement such as (1) is not the sought prime-specific step.

### 4.2 A survivor bound with no degree or matching assumption

[P] **Lemma.** Let \(E\subseteq Q^2\setminus L\) be independent, \(m=|E|>0\), and \(R=L\setminus N_L(E)\). Uniformly in \(a,E\),
\[
                 |R|\ \ll\ \frac{p\,\alpha(H)}{m}+\sqrt p .                    \tag{2}
\]
In particular \(m\ge n/100\) implies \(|R|\ll\sqrt p\).

[P] **Proof.** Encode the word \((u,y)\) by the ordered pair of field elements
\[
                              (u,v),\qquad v=1+y/a.
\]
There are no loops: \(u=v\) would put the word in \(L\). Regard the pairs as edges on a single ground set \(\mathbb F_p\), keeping orientations for the sign tests. A root appears in the first slot at most \(\alpha(H)\) times: at any fixed first coordinate the second coordinates of an independent code must be independent in \(H\). The same bound holds in the second slot. Greedily taking an edge and discarding all edges incident to either endpoint therefore extracts \(k\) words with **all \(2k\) roots distinct**, where
\[
                                    k\ge m/(4\alpha(H)).                       \tag{3}
\]
Extracting merely a matching between the two coordinate slots would not suffice: a first root could coincide with another word's second root.

[P] For the extracted pairs let
\[
      Z_i(t)=1_{\{\chi(t-u_i)=+1,\ \chi(t-v_i)=-1\}},\qquad W(t)=\sum_iZ_i(t).
\]
When \(Z_i(t)=1\), the coordinate differences from \((t,a(t-1))\) to word \(i\) are \(t-u_i\) and \(a(t-v_i)\), both nonzero squares. Hence every parameter in \(R\) satisfies \(W(t)=0\). Ignoring conflicts involving an equal coordinate is valid in this direction.

[P, using the cited Weil bound] For \(h\le4\) distinct roots \(b_j\) and any signs \(\epsilon_j\), the number of \(t\) realizing all the signs is
\[
                             2^{-h}p+O(\sqrt p).
\]
Indeed, expand \(2^{-h}\prod_j(1+\epsilon_j\chi(t-b_j))\). Away from the \(h\) roots this is the required indicator. Every nonconstant term has a squarefree polynomial of degree at most four, and the correction at the roots is \(O(1)\). The constant is absolute. For uniform \(t\) in the **whole field**, this gives
\[
 \mathbb E Z_i=\tfrac14+O(p^{-1/2}),\qquad
 \mathbb E Z_iZ_j=\tfrac1{16}+O(p^{-1/2})\quad (i\ne j).
\]
It follows that \(\mathbb EW\ge k/5\) for large \(p\), and \(\operatorname{Var}W\ll k+k^2/\sqrt p\). In particular,
\[
                  \#\{t:W(t)=0\}
                    \le p\,\frac{\operatorname{Var}W}{(\mathbb EW)^2}
                    \ll p/k+\sqrt p .
\]
Combining with (3) proves (2). No assumption of independence for an entire growing family of signs has been made. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[P] To check the last assertion of the lemma, an independent \(s\)-set in \(H\) has unnormalized Paley sign sum \(-s(s-1)\). The ambient contraction from `research/claude-a2-spectral-edge-325.md`, (0.1), gives \(s-1\le\sqrt p\), which is sufficient. The proof of (2) is field-general with field size in place of \(p\), using the same finite-field Weil bound. This is a **negative** result: its survival at squares is appropriate. The missing prime-specific gain is not being deduced from field-general estimates.

### 4.3 Exact price of retaining \(p^{3/5}\) words

[P] **Theorem.** For every sufficiently large eligible prime,
\[
 \boxed{\displaystyle
 \max_{\substack{Y\subseteq Q^2\setminus L\\ |L\setminus N_L(Y)|\ge p^{3/5}}}
 \left(\sum_{y\in Y}\frac1{1+d_Y(y)}-|N_L(Y)|\right)=\alpha(H).}             \tag{4}
\]
In fact the exponent \(3/5\) can be replaced by any fixed exponent strictly between \(1/2\) and \(1\).

[P] **Proof.** Let \(C\) be any independent code with at least \(p^{3/5}\) line words, and put \(E=C\setminus L\). If \(E\ne\varnothing\), its survivors include \(C\cap L\). From (2), absorbing the \(O(\sqrt p)\) term and using \(\alpha(H)\le1+\sqrt p\), we obtain
\[
                              |E| \ll p^{9/10}=o(p).                          \tag{5}
\]
The same proof gives \(o(p)\) at any of the stated exponents.

[P] If \(E\) contains a word not on the free row, that **single word** costs \(p/16+O(\sqrt p)\) line words. More precisely, this many strict conflicts already occur with both coordinate differences nonzero. To see this, its roots \(u,v\) and the line anchors \(0,1\) are four distinct elements. Indeed \(u\in Q\), \(u\ne1\) by hypothesis; \(v\ne1\) since \(y\ne0\); and \(v=0\) would give \(y=-a\notin Q\). Finally \(u\ne v\) since the word is exterior. The four required signs at \(t\) are
\[
                 \chi(t)=+1,\quad\chi(t-1)=-1,\quad
                 \chi(t-u)=+1,\quad\chi(t-v)=-1 .
\]
Apply the four-root estimate. By (5), even **all** the off-line words cannot repay this loss for large \(p\). In this case \(|C|<|L|\). If instead \(E\) is contained on the free row, \(|E|\le\alpha(H)\). Thus every such \(C\) has size at most \(|L|+\alpha(H)\). ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[P] Rounding \(Y\) as in Section 4.1 preserves all its line survivors, so the code upper bound proves the upper bound in (4). Taking \(Y=\{1\}\times I\) with \(I\) maximum independent in \(H\) gives equality: every internal degree and the entire neighborhood charge are zero. This also proves that one cannot replace the right side of (4) by a constant just by insisting that almost the whole line be kept. The same extremum proof works at large square orders; it is the proposed **linear** lower bound for the score that fails.

## 5. Inputs, baselines, and limits

- [C] `coordination/checkpoints/round-341.md` and `coordination/checkpoints/round-342.md` give audited project inputs, not human certification. R341 excludes nearly monochromatic one-dimensional sets near \(\sqrt p\), and R342 bounds arbitrary amplitudes on at most \(1.03\sqrt p\) points. For (3) these can bound the degree of a root by \(O(\sqrt p)\); even the ambient contraction does that. Applying a fiber bound separately to all roots does not bound the common zero set of the \(Z_i\). The additional estimate in the stop rule is the off-diagonal covariance on **four distinct shifts**. No R341 or R342 result is needed as a premise of the refutation.
- [C,P] R332 Section 2, row C18, records a general code upper bound \((1+o(1))n\), a construction of \(n/2+1\) words, and a cap subject to low-degree concentration for matchings. The general upper bound permits the proposed score, and the low-degree cap cannot be applied to an unrestricted exterior list or even to its rounded code. Equation (4) is instead an exact extremum under a **line-retention** hypothesis. Equation (1) is a code bound, not a matching bound; there is no contradiction with a matching cap.
- [P] **Exact limit of the method.** At \(|R|=O(\sqrt p)\), the covariance error term in (2) can account for all the survivors. One cannot absorb it to deduce (5). More importantly, C18 permits \(|R|=0\). Even perfect control of all exchanges that keep a growing part of this line would not be an upper bound for general C18 codes.
- [P] **Effect on (G).** The positive implication in Section 4.1 is valid but its hypothesis is false in the selected class. Neither the quartic edge nor the interval edge is being estimated. No gap in \(U(c)\), C24, or (G) is claimed.

## 6. Open lemma at the boundary

[N: open, not a continuation request] A directly checkable boundary question is whether, for all sufficiently large eligible primes, every independent \(E\subseteq Q^2\setminus L\) satisfies
\[
          |E|\ge p/16\quad\Longrightarrow\quad
          |L\setminus N_L(E)|<\lceil\sqrt p\rceil .
\]
[P] Equation (2) gives \(O(\sqrt p)\), not the displayed constant. For a finite test at \(p=1009\), use \(a\) any nonsquare, \(|L|=252\), and search for an independent exterior set of at least 64 words compatible with at least 32 line words. This is a feasibility problem with two cardinality constraints, not a test of an eigenvalue. Neither outcome at one prime decides the asymptotic statement. This boundary question concerns the scope of the obstruction; a positive answer would not pay C18. No further round on it is needed for the stop decision.

## Verdict

[P] **Stop the retained-line exchange campaign.** The best net gain with \(p^{3/5}\) line survivors is exactly the gain from the free row, \(\alpha(H)=O(\sqrt p)\), not \(n/100\). A construction seeking a fixed gain by exchanging line words must be prepared to abandon all but \(O(\sqrt p)\) of that line, even when the new words have no algebraic or matching restriction. General C18 and (G) remain open.

Sources
- On the clique number of the Paley Graph (problems 25-29) | Randomstrasse 101 (https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/?utm_source=openai)
- Paley graphs satisfy all first-order adjacency axioms (https://onlinelibrary.wiley.com/doi/pdf/10.1002/jgt.3190050414?utm_source=openai)
- eth-orth1.dvi (https://www2.math.ethz.ch/t3/fileadmin/math/ndb/00238/07403/Lovasz_eth_orth1.pdf?utm_source=openai#page=10)
-  (https://arxiv.org/pdf/2303.16475)
