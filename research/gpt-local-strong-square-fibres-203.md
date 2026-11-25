# Round 203 — coordinate repetitions in the local Paley strong square

Research draft by fresh GPT, November 25, 2026. The following argument is independent of the numerical packings. No claim of review or acceptance is made.

## Setting and result

Let $q\equiv1\pmod4$ be an odd prime power, $Q\subset\mathbb F_q$ the nonzero squares, $n=(q-1)/2$, and $H=P_q[Q]$. Two symbols are confusable when they are equal or their difference is a nonzero square. Fix an independent set $C\subset Q^2$ in $H\boxtimes H$ of size $m>0$. Write $a,b$ for its two counting marginals extended by zero to the field, $E_a=\sum a^2,E_b=\sum b^2,T=E_a+E_b$, and
\[
 \beta=m^{-1}+\sqrt q\,T/m^2 .
\]
**Unrestricted bound.** For all growing eligible odd prime powers,
\[
 \alpha(H\boxtimes H)\le n+(32+o(1))\sqrt q.
\]
In particular the proposed asymptotic two-letter necessary test holds even with arbitrary fibres. Its relative version directly follows from the classical fractional packing bound for graph products. The character-sum argument below supplies an exact cap and a fixed stability gap for an additional class and sharpens the unrestricted additive error.

The regime $m\asymp q, T=o(q^{3/2})$ includes a uniform cap $d=o(\sqrt q)$ in both coordinates. There are no assumptions of uniform fibres, a rectangular code, or opposite quadratic characters in both coordinates.

**Claim.** If $m\gg q$ in the sense $m\ge c q$ for some fixed $c>0$, and $\beta=o(1)$, then both marginal repetition counts are $O(\beta m)$. If some coordinate fibre has at least $k\ge2$ members, then for fixed $k$
\[
 m\le (1/2+2^{-k})n+O(k\sqrt q+\beta m).
\]
Here and below the constants are absolute. The coarser exact cap $m\le n$ holds eventually even for $d\le\sqrt q/64$, as shown below. In particular, uniformly for $d=o(\sqrt q)$, every nonmatching code has size at most $(3/4+o(1))n$, and every code has size at most $n$ for all sufficiently large $q$. A matching is an arbitrary partial bijection of the two copies of $Q$. There is no claim that a matching with $n$ words exists.

## Unrestricted transfer from fractional packing

Let $t=\omega(P_q)=\alpha(P_q)$, with equality by multiplication by a nonsquare. Then $\omega(H)=t-1$. Translating a maximum ambient clique so that it contains 0 places its other $t-1$ points in $Q$, and adjoining 0 to any local clique gives the reverse bound. Fix such a local clique $K$. For each $g\in Q$, the words over the first-coordinate clique $gK$ have distinct and pairwise nonconfusable second coordinates. Indeed, any two of their first coordinates are equal or adjacent. There are at most $\alpha(H)$ words above $gK$. Summing over $g$, each word occurs exactly $t-1$ times, so for arbitrary fibres
\[
 m\le\frac{n\alpha(H)}{t-1}\le \frac{nt}{t-1}=n+\frac n{t-1}.                 \tag{A}
\]
Equivalently this is $\alpha(G\boxtimes G)\le\alpha^*(G)\alpha(G)$, with $\alpha^*(H)=n/\omega(H)$ by transitivity. The graph-theoretic inequality is classical. The transfer uses the one-vertex gap between the ambient clique size and the local clique size. The elementary diagonal Ramsey bound $R(t+1,t+1)\le\binom{2t}{t}\le4^t$ and the equality of ambient clique and independence numbers imply $q<4^t$. Thus (A) alone gives $m\le n+O(n/\log q)$ uniformly, including at high fibres. Moreover, any exact excess $m>n$ forces $\alpha(H)=t$. [Hales, theorem 4.2, 1973](https://doi.org/10.1016/0095-8956%2873%2990014-2) · [Acín–Duan–Roberson–Sainz–Winter, theorem 6, with proof](https://arxiv.org/abs/1505.01265)

## Two-coordinate mixing and disjoint fibre pairs

Write $K_{xy}=\chi(x-y)$, with $\chi(0)=0$. The identity $KK^*=qI-J$ follows from the complete quadratic correlation (distinct linear shifts have product sum $-1$). Thus $|a^TKa|\le\sqrt q E_a$, and likewise for $b$. Closed adjacency on the full field is $(J+K+I)/2$. For **ordered** word pairs with both differences nonzero nonsquares let $D$ be their number. The two coordinate-confusability sets meet in exactly the $m$ diagonal pairs, by strong-square independence. Inclusion–exclusion gives
\[
 2D=2m-a^TKa-b^TKb-T\le 2m+(\sqrt q-1)T.                     \tag{1}
\]
Double nonsquares contribute to $D$. Equality of coordinates contributes to confusability.

Partition each first-coordinate fibre into disjoint pairs, leaving at most one word unpaired. There are $P=\sum_x\lfloor a_x/2\rfloor$ pairs, represented by their unordered second-coordinate pairs $e=\{u,v\}$, with multiplicities $w_e$. Each has $u\ne v$. At symbol $u$ the total incident multiplicity is at most $b_u$. Consequently $2\sum_e w_e^2\le E_b$.

If a word has second coordinate $t\notin\{u,v\}$ with $\chi(t-u)=-\chi(t-v)$, it must be nonconfusable in its first coordinate with the paired row (otherwise it conflicts with the positive-sign member). It forms a double nonsquare with the negative-sign member. Sending a distinguishing word and pair to this ordered word pair is injective, because each base word belongs to at most one selected pair. Define $F(t)=\sum_e w_e\chi((t-u)(t-v))$. The count of distinguishing words is exactly
\[
 (m P-\sum_t b_tF(t)-\sum_e w_e(b_u+b_v))/2.
\]
The last sum is at most $E_b$. Excluding roots avoids fractional weights at zero. Hence $mP\le2D+\sum_t b_tF(t)+E_b$.

Over the full field,
\[
 \sum_t F(t)^2\le q E_b/2+3\sqrt q P^2 .
\]
Indeed, identical pairs have correlation at most $q$. Two different pairs with one common endpoint reduce to a product of two distinct linear shifts with the common root removed, giving absolute value at most 2. Disjoint pairs give a squarefree quartic, with absolute complete sum at most $3\sqrt q$ by the Weil bound. Cauchy–Schwarz now gives
\[
 \left|\sum_t b_tF(t)\right|\le \sqrt{q/2}\,E_b+\sqrt{3\sqrt q\, E_b}\,P .
\]
Using (1), $E_b\le T$, and $E_b-T\le0$, this yields
\[
 (1-\sqrt{3\beta})P/m\le 2\beta.
\]
If $\beta\le1/27$, $P\le3\beta m$. The repetition surplus $R_a=m-|\operatorname{supp}a|=\sum_x(a_x-1)_+\le2P$ is at most $6\beta m$. Exchanging the coordinates gives the same bound on $R_b$. Both arguments allow coincident projected pairs in different fibres. For $d=2$ the bipartite graph of the words is a disjoint union of paths and even cycles, hence a union of two partial matchings. The argument pairs within a fibre of either size without using an orientation of these components.

## Common nonneighbours and stability

Choose $k$ distinct words $(x,y_i)$ from one row. Except for those $k$ words, every word over the closed first-coordinate neighbourhood of $x$ has its second coordinate in
\[
 U=\{t\in Q:\ \chi(t-y_i)=-1\text{ for all }i\}.
\]
The closed local neighbourhood has size exactly $n/2$. The ordinary local degree is $(q-5)/4$, obtained by counting the simultaneous nonzero squares $t,x-t$ for $x\in Q$ by the same quadratic correlation. There are $h_a=n-m+R_a$ empty rows. The closed neighbourhood thus carries at least $n/2-h_a$ words. The columns in $U$ carry at most $|U|+R_b$ words. Hence
\[
 m\le n/2+|U|+R_a+R_b+k .                                      \tag{2}
\]
For the column case exchange $a,b$. In particular, if $m/n\to1$ and $\beta=o(1)$, then $h_a,h_b=o(n)$. For any individual word, at least $n/2-h_a$ words are first-coordinate confusable with it and at least $n/2-h_b$ are second-coordinate confusable with it. The two lists intersect only in the word itself. Thus its incident double-nonsquare count is uniformly at most $m+1-n+h_a+h_b=o(n)$. Estimate (2) uses all $k$ words in one fibre directly.

For all $k\ge1$, summing the nonnegative expression
\[
 2^{-(k+1)}(1+\chi(t))\prod_{i=1}^k (1-\chi(t-y_i))
\]
over the field majorizes $|U|$, including the points $0,y_1,\ldots,y_k$. The roots are distinct since all $y_i\in Q$ are nonzero. Each nonconstant expanded term with $s\ge1$ distinct roots has complete sum of absolute value at most $(s-1)\sqrt q$ by Weil. Therefore $|U|\le q/2^{k+1} + k\sqrt q$, enough for (2). This use of square-valued symbols and $n$ available rows supplies the local restriction. Summation over the full field in the earlier fourth-moment step only supplies cancellation.

With $\beta\le1/27$, (2) bounds $m$ by $n/2+n2^{-k}+12\beta m+k\sqrt q+k+1$. For a cap $d$, $T\le2dm$. If $m\ge n/2$, then $\beta=O(d/\sqrt q+1/q)$ and $\beta m\le1+2d\sqrt q$. For $d=o(\sqrt q)$, choosing $k=2$ for any repeated coordinate gives $m\le3n/4+O(d\sqrt q+\sqrt q)$. If $m<n/2$, the asserted bound already holds. An injective first projection or second projection alone gives $m\le n$. The stronger gap above applies even when just one projection repeats.

## A fixed fraction of the square-root scale

For all sufficiently large eligible $q$, the actual maximum degree $d\le\sqrt q/64$ precludes $m>n$. Suppose to the contrary that a sequence of larger-than-$n$ codes obeys this degree cap. If the actual maximum degree is at most 7 infinitely often, the preceding bounded-degree result excludes that subsequence. Thus we may choose $k=8$ words in one row or column. Retain the asymmetric energy estimate before replacing $E_b$ by $T$. With $\xi=\sqrt q\,d/m$ it implies
\[
 (1-\sqrt{3\xi})P/m
 \le 2/m+(2+1/\sqrt2)\xi.
\]
Indeed $\sqrt q\,E_b/m^2\le\xi$ and $\sqrt q\,T/m^2\le2\xi$. The same estimate holds after exchanging coordinates. Since $\limsup \xi\le1/32$ and $R_a+R_b$ is at most twice the sum of the two pair counts,
\[
 \limsup(R_a+R_b)/m
 \le \frac{4(2+1/\sqrt2)}{32(1-\sqrt{3/32})}.
\]
For a rational check, $1/\sqrt2<71/100$ and $\sqrt{3/32}<31/100$, so the last bound is less than $271/552$. Dividing (2) by $m>n$, using $k=8$, gives
\[
 1\le 1/2+1/256+271/552 <1,
\]
a contradiction. The constant $1/64$ is an explicit sufficient threshold.

Combining this with (A) gives the unrestricted additive bound at the beginning. If $m>n$, then some fibre has size $d>\sqrt q/64$ for sufficiently large $q$. Its symbols form an independent set of $P_q$, hence $t\ge d$. For $\sqrt q>64$ this gives $m-n\le n/(\sqrt q/64-1)=(32+o(1))\sqrt q$. For $m\le n$ there is nothing to bound. Only the possibility of an exact additive excess remains.

## Structure of any remaining exact excess

For a sequence in the remaining branch with $m>n$, take any subcode of size $m'=n+1$ and recompute its energies. Such a subcode still has a repeated coordinate. Either its $\beta>1/27$, or (2) with $k=2$ gives $12\beta m'\ge n/4-O(\sqrt q)$. Thus $\liminf\beta\ge1/48$ for the trimmed subcodes and $T=\Omega(q^{3/2})$. Each fibre is an ambient independent set of size $s\le\sqrt q$. In detail, $v=1_S$ for the symbols in a fibre satisfies $v^TKv=-s(s-1)$. Since $K\mathbf 1=0$, $s(s-1)\le\sqrt q(s-s^2/q)$, which rearranges to $s\le\sqrt q$. On one of the two sides the word-weighted average fibre size is therefore bounded below by a positive multiple of $\sqrt q$ and every size is at most $\sqrt q$. A positive fraction of the $m'$ words on that side must lie in fibres of size $\Omega(\sqrt q)$, requiring $\Omega(\sqrt q)$ distinct such fibres. These implications also hold for the original code on that side by inclusion, with $\Omega(q)$ words guaranteed. This leaves a concrete concentration problem beyond the range proved here.

In fact such a code has a row-and-column cover of size $O(\sqrt q)$. Swap sides if necessary so that the trimmed subcode gives a set $X$ of $h\ge c\sqrt q$ heavy first coordinates and sets $Y_x$ of at least $c\sqrt q$ second coordinates in their fibres, for an absolute $c>0$. For each $x\in X$, the common strict nonneighbours $U_x$ of $Y_x$ in the field satisfy $|U_x|\le q/|Y_x|$. At each of those points $(K1_{Y_x})(v)=-|Y_x|$ while $\|K1_{Y_x}\|_2^2\le q|Y_x|$. Let $X_0$ be the field labels having fewer than $h/4$ ordinary adjacent vertices in $X$. At $z\in X_0$, the identity $2|N(z)\cap X|=h-1_X(z)+(K1_X)(z)$ yields $|(K1_X)(z)|\ge h/2-1$. For $h\ge4$, the same second moment gives $|X_0|\le16q/h$. Let $Y_0$ consist of those labels lying in at least $h/4$ sets $U_x$. Their total incidence implies $|Y_0|\le4q/(c\sqrt q)$. If a word $(z,v)$ of the original code has $z\notin X_0$, every ordinary neighbour $x\in X$ of $z$ forces $v\in U_x$. Thus
\[
 C\subset((X_0\cap Q)\times Q)\ \cup\ (Q\times(Y_0\cap Q)),\qquad
 |X_0|+|Y_0|=O(\sqrt q).
\]
In particular every partial matching contained in a code with exact excess has $O(\sqrt q)$ words. The asymptotic cap is already settled by (A), so this structural restriction concerns only an improvement of the additive error or the eventual exact cap.

## Relation to prior results and the lower-side target

- Lovász proves $\alpha(G)\le\vartheta(G)$ and strong-product multiplicativity. Here $\alpha(H\boxtimes H)\le\vartheta(H)^2=\theta_-^2$. A sequence of primes with a fixed fractional excess of words over $n$ would disprove $\theta_-/\sqrt n\to1$, hence by $\theta_+\theta_-=n$ also the original ordinary limit. Satisfying our necessary test has no converse in this argument. The ambient Paley graph is self-complementary and vertex-transitive, giving only $\alpha(P_q\boxtimes P_q)\le q$. The diagonal in $H\boxtimes\overline H$ concerns a different product. In fact $H$ and its complement have degrees $n/2-1$ and $n/2$. The general theta and graph-product bounds reviewed by Sason do not supply the two marginal repetition estimates used here. [Lovász, 1979](https://people.orie.cornell.edu/miketodd/orie6327/lovshannon.pdf) · [Sason, 2023](https://arxiv.org/pdf/2301.02820)
- A rectangle $A\times B$ of nonempty one-letter independent sets has at most $\alpha(P_p)^2$ words. At primes, a nonsquare scaling sends each such set to an ambient clique. Hanson–Petridis, Corollary 1.5, therefore bounds this rectangular count by $((1+\sqrt{2p-1})/2)^2=n+O(\sqrt p)$. Its polynomial argument requires a single additive sign class for all nonzero differences of the one-letter set. Independent two-letter codes only prescribe a disjunction across coordinates. The R195 weighted analysis concerns a one-coordinate positive-definite optimization. The [R49 subgroup estimate](coset-progression-gap.md) uses Ford’s density-one exclusion of a divisor near $\sqrt p$ and imposes no such restriction on arbitrary two-coordinate incidence graphs. [Hanson–Petridis](https://arxiv.org/pdf/1905.09134) · [R195 weighted proof screen](native-claude-weighted-hp-feasibility-195.md)
- Di Benedetto–Solymosi–White count the slopes of a Cartesian grid of cardinality less than $p$. Yip’s Theorem 1.7 treats Cartesian products in extension fields, and his clique application forms the grid from a one-coordinate clique. A degree-two code can be an arbitrary union of two partial matchings subject to the sign disjunction. Parallel horizontal or vertical differences can occur. With both differences nonzero, opposite signs give a nonsquare slope, and two nonsquares give a square slope. In the supplied $p=13$ example the words $(4,4),(9,9)$ have differences $(5,5)$, both nonsquares, giving slope $1$. The words $(1,12),(9,9)$ have differences $(8,10)$ of opposite signs, giving a nonsquare slope. In particular, the missing-direction hypothesis of the one-letter clique application does not follow for this code. [Di Benedetto–Solymosi–White](https://arxiv.org/pdf/2001.06994) · [Yip, Theorems 1.2 and 1.7](https://doi.org/10.1007/s10623-025-01721-w)
- The field input used in our proof is the classical Weil bound for a quadratic character of a product of distinct linear factors, $\left|\sum_t\chi(\prod_{i=1}^s(t-z_i))\right|\le(s-1)\sqrt q$. Repeated roots in the second moment above were handled separately. [Weil character sum estimate, Theorem 4.3](https://people.cs.uchicago.edu/~laci/HANDOUTS/weil.pdf)

## Finite checks

Run from the checkout root with standard-library Python.

```sh
python3 -B research/paley-203-fibres-check.py
```

The command generates or reads an explicit list of field-element pairs for every lower bound, enumerates all pairs of distinct words, checks the independent-code disjunction including zero differences, verifies both degree caps, and rechecks (1), the pair count, the squared fourth-moment bound, and (2) on the witnesses. A separate one-coordinate clique enumeration prints the integer bound in (A). The reported count of double nonsquares below is **unordered**.

| $q$ | $n$ | maximum size with both degrees at most 2 | actual maximum row, column degrees in witness | double nonsquares |
|---:|---:|---:|---:|---:|
| 5 | 2 | 4 | 2, 2 | 2 |
| 13 | 6 | 8 | 2, 2 | 4 |
| 17 | 8 | 10 | 2, 2 | 7 |
| 25 | 12 | 9 | 2, 2 | 12 |
| 49 | 24 | 16 | 2, 2 | 29 |
| 125 | 62 | between 33 and 67 | 2, 2 | 31 |

At 5, 13 and 17 the upper bound is an exhaustive finite branch-and-bound computation. Separate multiplication of the two coordinates by squares acts transitively on $Q^2$, so the search fixes $(1,1)$. In the word compatibility graph an admissible extension must be a clique in the current candidate set. The search greedily colours that set by independent colour classes, processes vertices in reverse colour order, and prunes if the number of available colours cannot improve the incumbent. It drops the entire row or column when its second word is selected. The witness for 13 is exactly the eight supplied words.

At $q=r^2$, the existing exact certificate gives $\vartheta(H)=(r+1)/2$ for each congruence class of the odd prime $r$ modulo 4. Thus the unrestricted upper bound is 9 at 25 and 16 at 49. At both orders degree-two witnesses attain it. As a separate comparison, the program verifies Cartesian witnesses of the same sizes, with fibre degree respectively 3 and 4. Coordinates for the two fields are base-$r$ coefficient encodings modulo $X^2+2$ at 25 and $X^2+1$ at 49. [Square-order certificate](square-order-control.md)

At 125 the field polynomial is $X^3+X+1$ over $\mathbb F_5$. A repaired affine matching gives the checked 33 words. This is a finite feasible construction generated by a deterministic heuristic. The upper bound uses the existing R194 rational enclosure $8.1902\le\theta_-\le8.1903$ and $67\le(8.1902)^2\le(8.1903)^2<68$. At 125 a separate exhaustive one-letter search gives $\alpha(H)=7$ and $\omega(H)=6$. The integer bound from (A) is 72. The program verifies the independent seven-symbol set $\{1,13,22,46,81,84,93\}$ and its Cartesian square of 49 words, so unrestricted independence lies between 49 and 67. Optimality of the two-letter witnesses at 125 remains unverified. The program uses integer field arithmetic and rational endpoint comparisons throughout. [R194 table, row for $5^3$](paley-194-nsuniv-table.csv)

## Verdict

The unrestricted two-letter necessary test is proved. The classical fractional packing inequality transfers to $m\le nt/(t-1)$ for $t=\omega(P_q)$, and combining it with the fibre argument gives $m\le n+(32+o(1))\sqrt q$. For all sufficiently large eligible odd prime powers the sharper exact bound $m\le n$ holds whenever $d\le\sqrt q/64$. If $d=o(\sqrt q)$, a repeated coordinate costs at least $(1/4-o(1))n$ relative to $n$. The same stability bound holds for codes of order $q$ with $T=o(q^{3/2})$. Eventual exact unrestricted independence at most $n$, the sharp bound on $\theta_-$, and the ordinary theta limit remain open.
