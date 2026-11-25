# Round 195 call `weighted-hp-feasibility`: is there a Hanson–Petridis inequality for positive-definite functions?

- **Author and status.** Claude Fable 5.2, research session for one call of Round 195 (agent work, 2026-11-24). Not audited, not human-reviewed, not an acceptance record. The proofs below have had no check other than mine and the finite tests listed with them.
- **Mission.** `coordination/missions/round-195/weighted-hp-feasibility.md` (coordinator record `coordination/round-194.json`).
- **Scope.** (U) only: $\theta_+\le(1+o(1))\sqrt n$. Classes: primes $p\equiv1\pmod 4$, and $q=p^k$ with $k$ odd fixed and $p\to\infty$. Nothing is claimed for "all non-square $q$". This is not an attempt on the target; the target (the ordinary theta limit at primes) is open and untouched.
- **Labels.** Each statement is marked **[proved]** (proof in this note), **[cited]** (statement of a source, with what I read), **[certified numerics]** (exact rational arithmetic on saved certified enclosures), **[exact computation]** (finite-field or integer search), or **[floating]**.

## Result summary

1. **The two proofs were read at source** (§2). The Stepanov argument of Hanson–Petridis, in Yip's hyper-derivative form, uses the clique in exactly three places: (S2) the identity $(b-a)^{d}=1$ in $\mathbb F_q$ for *every* pair $(a,b)\in A\times C$, applied term by term inside a sum with coefficients in $\mathbb F_q$; (S3) the same identity once more at the top derivative; (S4) a count of *distinct* roots with integer multiplicities against the degree. Non-squareness of $q$ enters nowhere in these steps; it enters only through (S1), the non-vanishing mod $p$ of one binomial coefficient.
2. **[proved] A weighted inequality holds on the clique-decomposable cone and is trivial there** (Proposition 2). If $X_f=\sum_j v_jv_j^{\mathsf T}$ with every $\operatorname{supp}v_j$ a clique of $H$ (signed real $v_j$ allowed; this contains every nonnegative combination of clique autocorrelations), then $\sum f\le\omega(H)$, hence $\le(\sqrt{2p-1}-1)/2$ at primes and $\le$ Yip's bound minus 1 at $p^{2s+1}$. The weights play no role: the bound is on the supports.
3. **[proved] The auxiliary polynomial detects exact adjacency only** (Proposition 3, primes). For an $n$-set $A\subset\mathbb F_p$ the polynomial vanishes to order $\ge n-1$ at $b$ if and only if $b$ is adjacent or equal to every element of $A$; if $b$ has $z\ge1$ non-square differences to $A$ its multiplicity is at most $z-1$, so a point with exactly one non-neighbour in $A$ is never a root. There is no partial credit to which a weight could attach.
4. **[certified numerics] The exact Hanson–Petridis inequality is false for $\theta_+$.** With $N-1$ replaced by $\theta_+$ it reads $\theta_+(\theta_++1)\le n$, which is equivalent to $\theta_--\theta_+\ge1$ (Proposition 5). It is violated at 111 of 133 certified primes (first at $p=29$; largest excess $\theta_+-\tfrac{\sqrt{4n+1}-1}2\ge1.37$ at $p=4493$). The Yip Theorem 1.6 form is violated at 75 primes. So no extension of the argument that keeps its conclusion can exist; any weighted version must lose an additive term.
5. **[proved] On the additive group the weighted statement is false by a factor $\sqrt2$** (Proposition 6): $F=\delta_0+\frac{2}{\sqrt q+1}1_Q$ is positive definite on $(\mathbb F_q,+)$, supported on $\{0\}\cup Q$, with $\sum F=\sqrt q$. The Stepanov argument uses only differences and is blind to whether the clique lies in $Q$; a proof of (U) must use the restriction to the neighbourhood of $0$ in a way that has no counterpart in the clique proof.
6. **[proved] At squares the Stepanov count is an equality, not a failure** (Proposition 4). Yip's Theorem 1.6 holds for every odd $q$; at $q=r^2$ the largest admissible $n\le r$ is $(r+1)/2$ and the conclusion is $\omega\le r$, attained by $\mathbb F_r$ with the auxiliary polynomial splitting completely. This changes what the square control means for a weighted candidate (§5).
7. **[floating, $n\le1238$] The LP optimiser is almost nonnegative but far from the clique cone.** Restricting to $f\ge0$ loses at most 1.3% of $\theta_+$ in the 19 orders tried, while $\omega(H)$ is 13 against $\theta_+=31.5$ at $p=1997$.
8. **Not obtained:** any inequality of this type for a class that contains functions with $\sum f>\omega(H)$; any dual-feasible spectrum built from the auxiliary polynomial (the polynomial is a function of the clique, and I found no clique-independent object in either paper, §4.3).

Verdict (details in the last section): **refuted for the method, in the mission's second sense** (the argument needs indicator structure, with the three statements above as the argument). The asymptotic inequality itself is (U); it is neither proved nor falsified here.

## 1. Setting

$q\equiv1\pmod4$ a prime power, $Q$ the group of nonzero squares, $n=|Q|=(q-1)/2$, $d=n$. $s(x)=\chi(1-x)$ on $Q$, $D_\pm=\{x\in Q: s(x)=\pm1\}$, so $Q=\{1\}\sqcup D_+\sqcup D_-$ and $|D_+|=(q-5)/4$. $H$ is the graph on $Q$ with $x\sim y$ iff $x-y\in Q$, i.e. iff $y/x\in D_+$. A function $f:Q\to\mathbb R$ is *$+$-feasible* if $f(x)=f(x^{-1})$, $f(1)=1$, $f=0$ on $D_-$, and $\widehat f(k)=\sum_x f(x)\eta_k(x)\ge0$ for all $k$; $\theta_+=\max\sum f$. *$-$-feasible* and $\theta_-$ are the same with $D_+$ and $D_-$ exchanged. Write $X_f(a,b)=f(b/a)$ for $a,b\in Q$; $f$ is $+$-feasible iff $X_f$ is positive semidefinite, has unit diagonal, and vanishes off the diagonal and the edges of $H$; $\sum_{a,b}X_f(a,b)=n\sum f$ and $\operatorname{tr}X_f=n$.

A clique $C$ of $H$ (so $C\subset Q$, $C-C\subset Q\cup\{0\}$; equivalently $C\cup\{0\}$ is a clique of the Paley graph $P_q$) gives the $+$-feasible function $f_C(x)=|C|^{-1}\#\{(a,b)\in C^2: b=ax\}$ with $\sum f_C=|C|$. Hence $\omega(P_q)-1=\omega(H)\le\theta_+$.

**Proposition 1 (weak duality) [proved].** If $f$ is $+$-feasible and $\varphi$ is $-$-feasible then $(\sum f)(\sum\varphi)\le n$.

*Proof.* The supports meet only at $1$, so $\sum_x f(x)\varphi(x)=1$. Both functions are real and even, so by Parseval $\sum_x f\varphi=\frac1n\sum_k\widehat f(k)\widehat\varphi(k)\ge\frac1n\widehat f(0)\widehat\varphi(0)$. ∎

So a dual certificate for $\theta_+\le B$ is a positive-definite function on $Q$ supported on $\{1\}\cup D_-$ with $\varphi(1)=1$ and $\sum\varphi\ge n/B$; its spectrum $\widehat\varphi/\sum\varphi$ is the "dual-feasible spectrum" of the mission. (U) is the existence of such $\varphi$ with $\sum\varphi\ge(1-o(1))\sqrt n$. Lovász's product identity $\theta_+\theta_-=n$ ([cited] from `research/fourier.md`) says this is always possible with $B=\theta_+$; it is used below only in Proposition 5.

## 2. The two sources

**What I read.** The ar5iv HTML renderings of arXiv:1905.09134 (Hanson–Petridis, *Refined estimates concerning sumsets contained in the roots of unity*) and arXiv:2004.01175 (Yip, *On the clique number of Paley graphs of prime power order*), complete, on 2026-11-24. ar5iv does not display the arXiv version it rendered; the statement and numbering of Yip's Theorem 1.7 agree with the v4 quotation in `research/native-claude-purity-and-prime-power-literature-194.md` (b). I did not read the journal versions. **Not verified:** the published form of either paper.

**Hanson–Petridis [cited].** Theorem 1.2: for $p$ prime and $A,B\subseteq\mathbb F_p$ with $A+B\subseteq Z_d\cup\{0\}$, $d$ a proper divisor of $p-1$, $|A||B|\le d+|B\cap(-A)|$. Corollary 1.5: if $A-A\subseteq Z_d\cup\{0\}$ then $|A|(|A|-1)\le d$; for $p\equiv1\pmod4$, $\omega(G_p)\le(\sqrt{2p-1}+1)/2$. The paper says of its own method: "The method developed to prove Theorem 1.2 only works in prime fields."

**Yip [cited].** Theorem 1.6: if $q=p^{2s+1}$, $p\equiv1\pmod4$, and $2\le n\le N=\omega(P_q)$ satisfies $\binom{n-1+\frac{q-1}2}{\frac{q-1}2}\not\equiv0\pmod p$, then $(N-1)n\le\frac{q-1}2$. Theorem 1.7: $\omega(P_q)\le\min\bigl(p^s\lceil\sqrt{p/2}\rceil,\ \sqrt{q/2}+\frac{p^s+1}4+\frac{\sqrt{2p}}{32}p^{s-1}\bigr)$.

**The proof of Theorem 1.6, step by step** (Yip §3; Hanson–Petridis §2 is the case $q=p$ with ordinary derivatives). $C=\{a_1,\dots,a_N\}$ a maximum clique, $A=\{a_1,\dots,a_n\}$, $D=n-1+d$.

- **(S0)** Let $c\in\mathbb F_q^n$ be the solution of $\sum_i c_i(-a_i)^l=[l=n-1]$, $0\le l\le n-1$ (Vandermonde; needs the $a_i$ distinct). Put $f(x)=\sum_{i\le n}c_i(x-a_i)^{D}-1$.
- **(S1)** The coefficient of $x^{D-k}$ is $\binom Dk\sum_ic_i(-a_i)^k$: zero for $k\le n-2$ and equal to $\binom D{n-1}$ for $k=n-1$. So $\deg f=d$ *provided $\binom{D}{n-1}\not\equiv0\pmod p$*. No property of the graph is used.
- **(S2)** For every $a_j\in C$ and $0\le k\le n-2$: $E^{(k)}f(a_j)=\binom Dk\sum_ic_i(a_j-a_i)^{D-k}-[k=0]$, and $(a_j-a_i)^{D-k}=(a_j-a_i)^{n-1-k}$ because $(a_j-a_i)^{d}=1$ whenever $a_i\ne a_j$ (Yip Lemma 3.1, Corollary 3.2). Expanding and using (S0) gives $E^{(k)}f(a_j)=0$.
- **(S3)** For $a_j\in C\setminus A$: $E^{(n-1)}f(a_j)=\binom D{n-1}\sum_ic_i(a_j-a_i)^{d}=\binom D{n-1}\sum_ic_i=0$.
- **(S4)** By Yip Lemma 2.5 each $a_j\in A$ is a root of multiplicity $\ge n-1$ and each $a_j\in C\setminus A$ of multiplicity $\ge n$; the roots are distinct, so $n(n-1)+(N-n)n\le\deg f=d$.

**Where the clique is used.** (i) In (S2) and (S3): *every* pair in $A\times C$ is adjacent or equal, as an identity between elements of $\mathbb F_q$, applied inside a sum whose coefficients $c_i\in\mathbb F_q$ depend on $A$ only. This is the only place where the graph enters. (ii) In (S4): the elements of $C$ are counted once each, as distinct roots; $N$ enters the inequality only as a number of roots. (iii) $A\subseteq C$ with $n\le N$: the same object supplies both sides (the theorem is the bipartite Theorem 1.2 on the diagonal). Nothing in (S2)–(S4) uses that $C\ni0$ or $C\subset Q$: the argument is invariant under translation of $C$.

**Where non-squareness is used.** Only in (S1). The hypothesis $q=p^{2s+1}$ of Theorem 1.6 is not used in its proof (my reading; Proposition 4 below depends on it and is checked by exact computation at eight squares).

## 3. Proved statements

### 3.1 The class on which the inequality holds

For a graph $G$ on a vertex set $V$ let $\mathcal K(G)=\{\sum_jv_jv_j^{\mathsf T}: v_j\in\mathbb R^V,\ \operatorname{supp}v_j\text{ a clique of }G\}$.

**Proposition 2 [proved].** Let $q\equiv1\pmod4$ be a prime power and $f$ a $+$-feasible function with $X_f\in\mathcal K(H)$. Then $\sum f\le\omega(H)=\omega(P_q)-1$. Consequently
- for $q=p$ prime: $\sum f\le(\sqrt{2p-1}-1)/2<\sqrt{q/2}$ (by Hanson–Petridis Corollary 1.5);
- for $q=p^{2s+1}$, $p\equiv1\pmod4$: $\sum f\le\min\bigl(p^s\lceil\sqrt{p/2}\rceil,\ \sqrt{q/2}+\frac{p^s+1}4+\frac{\sqrt{2p}}{32}p^{s-1}\bigr)-1$ (by Yip Theorem 1.7), which is $(1+O(p^{-1/2}))\sqrt{q/2}$ for $s$ fixed and $p\to\infty$.

The class contains $f_C$ for every clique $C$, every convex combination of the $f_C$, and every $f$ with $X_f$ completely positive; the bound $\omega(H)$ is attained by $f_C$, $C$ a maximum clique.

*Proof.* $\sum_{a,b}X(a,b)=\sum_j(\sum_av_j(a))^2\le\sum_j|\operatorname{supp}v_j|\,\|v_j\|^2\le\omega(H)\operatorname{tr}X$ by Cauchy–Schwarz, and $\sum X_f=n\sum f$, $\operatorname{tr}X_f=n$. For membership: $X_{f_C}=|C|^{-1}\sum_{g\in Q}1_{gC}1_{gC}^{\mathsf T}$, since $\#\{g: a/g,b/g\in C\}=\#\{(c,c')\in C^2:c'/c=b/a\}$, and $gC$ is a clique. If $X_f=\sum_jv_jv_j^{\mathsf T}$ with $v_j\ge0$, then $v_j(a)v_j(b)>0$ forces $X_f(a,b)>0$, hence $a=b$ or $a\sim b$, so $\operatorname{supp}v_j$ is a clique. ∎

*Remarks.* (a) The weights are irrelevant: the Stepanov bound is applied to $\operatorname{supp}v_j$ and Cauchy–Schwarz does the rest. $\mathcal K(H)$ is exactly the cone in which the support condition holds *term by term* in a rank-one decomposition, which is what (S2) needs; a general $+$-feasible $X_f$ satisfies it only after summation. (b) Square control: the statement $\sum f\le\omega(H)$ holds at squares too, with $\omega(H)=r-1$. What fails at $q=r^2$ is the passage from $\omega(H)$ to $\sqrt{q/2}$: $f=f_{\mathbb F_r^\times}\in\mathcal K(H)$ has $\sum f=r-1>\sqrt{q/2}$ for $r\ge5$ (ratio $1.21,\,1.31,\,1.36$ at $7^2,13^2,3^6$ by the certified values, tending to $\sqrt2$). So "$\sum f\le(1+o(1))\sqrt{q/2}$ on $\mathcal K(H)$" is violated at squares by $1_{\mathbb F_r^\times}$, as the mission requires, and the hypothesis that excludes squares is the binomial condition (S1) (Proposition 4).

### 3.2 Rigidity of the auxiliary polynomial

**Proposition 3 [proved; exact computation agrees on 7,020 subsets, 456,444 evaluation points].** Let $p$ be an odd prime, $d=(p-1)/2$, $A=\{a_1,\dots,a_n\}\subset\mathbb F_p$ with $2\le n\le(p+1)/2$, $c$ and $f$ as in (S0). For $b\in\mathbb F_p$ let $z(b)$ be the number of $a\in A$ with $b-a$ a nonzero non-square. Then $\deg f=d$ and
1. if $z(b)=0$ and $b\notin A$, then $\operatorname{mult}_b(f)\ge n$;
2. if $z(b)=0$ and $b\in A$, then $\operatorname{mult}_b(f)=n-1$;
3. if $z(b)\ge1$, then $\operatorname{mult}_b(f)\le z(b)-1$. In particular $z(b)=1$ implies $f(b)\ne0$.

Hence $\{b:\operatorname{mult}_b(f)\ge n-1\}$ is exactly the common closed neighbourhood $N[A]=\{b: b-a\in Q\cup\{0\}\ \forall a\in A\}$.

*Proof.* $D=n-1+d\le p-1$, so $\binom Dk\not\equiv0$ for $0\le k\le D$ and $\deg f=d$ by (S1). By Lagrange interpolation $c_i=\prod_{j\ne i}(a_j-a_i)^{-1}\ne0$. Fix $b$, put $t_i=b-a_i$ (distinct) and $\varepsilon_i=t_i^{d}\in\{0,1,-1\}$. Expanding $(b-a_i)^m$ and using (S0), $\sum_ic_it_i^m=[m=n-1]$ for $0\le m\le n-1$. For $0\le k\le n-2$, by Yip Corollary 2.4,
$$E^{(k)}f(b)=\binom Dk\sum_ic_i\varepsilon_it_i^{\,n-1-k}-[k=0]=\binom Dk\sum_ic_i(\varepsilon_i-1)t_i^{\,n-1-k}=-2\binom Dk\sum_{i\in Z}c_it_i^{\,n-1-k},$$
where $Z=\{i:\varepsilon_i=-1\}$ (an index with $t_i=0$ contributes $0$ because the exponent is $\ge1$), and $E^{(n-1)}f(b)=\binom D{n-1}\sum_ic_i\varepsilon_i$. The multiplicity of $b$ is the least $k$ with $E^{(k)}f(b)\ne0$ (Taylor expansion in Hasse derivatives, as in the proof of Yip Lemma 2.5).

If $Z=\emptyset$: $E^{(k)}f(b)=0$ for $k\le n-2$, and $E^{(n-1)}f(b)=\binom D{n-1}\bigl(\sum_ic_i-\sum_{i:t_i=0}c_i\bigr)$ with $\sum_ic_i=0$ ($n\ge2$). This is $0$ if $b\notin A$ and $-\binom D{n-1}c_{i_0}\ne0$ if $b=a_{i_0}$. This gives 1 and 2.

If $z=|Z|\ge1$ and $\operatorname{mult}_b(f)\ge\mu$ for some $1\le\mu\le n-1$: then $\sum_{i\in Z}w_it_i^{e}=0$ for $0\le e\le\mu-1$, with $w_i=c_it_i^{\,n-\mu}\ne0$. If $\mu\ge z$, the first $z$ equations form an invertible Vandermonde system in the distinct $t_i$, $i\in Z$, forcing $w=0$: contradiction. So $\operatorname{mult}_b(f)\le z-1$ when $z\le n-1$. If $z=n$ and $\mu=n-1$: the $n-1$ equations in the $n$ unknowns $w_i=c_it_i$ have a one-dimensional solution space spanned by $\bigl(\prod_{j\ne i}(t_i-t_j)^{-1}\bigr)_i=(c_i)_i$ (because $t_i-t_j=a_j-a_i$), so $c_it_i=\kappa c_i$ and all $t_i$ are equal, impossible for $n\ge2$. So $\operatorname{mult}_b(f)\le n-2$ when $z=n$. ∎

*Exact check.* `research/paley-195-whp-stepanov.py`, part A: all $n$-subsets containing $0$ for $(p,n)\in\{13,17,29\}\times\{3,4\}$, and 400 random or greedily near-clique subsets with $n\in\{2,3,5,9,14\}$ for each $p\in\{37,41,61,101,197,401\}$; zero violations; no root with $z=1$; largest multiplicity observed with $z\ge1$ is 2.

*Meaning.* (S2) cannot be relaxed to "most pairs adjacent" with the same polynomial: one non-neighbour in $A$ destroys the root. The combinatorial output of the method is therefore the family of exact statements "$n\,|N[A]\setminus A|+(n-1)|N[A]\cap A|\le d$ for every $n$-set $A$", i.e. Theorem 1.2 itself, and nothing softer.

### 3.3 The square control: the Stepanov count is sharp there

**Proposition 4 [proved, given my reading that Yip's proof of Theorem 1.6 does not use the parity of the exponent; exact computation at $q=p^2$, $p\le23$].** Let $q=p^k\equiv1\pmod4$ be any odd prime power and $C$ a clique of $P_q$ with $|C|=N$.
1. For $1\le m\le q$: $\binom{m-1+d}{d}\not\equiv0\pmod p$ iff every base-$p$ digit of $m-1$ is $\le(p-1)/2$. (Call such $m$ *admissible*; every $m$ used below is at most $\sqrt q$.)
2. $(N-1)m\le d$ for every admissible $m$ with $2\le m\le N$.
3. If $q=r^2$: the largest admissible $m\le r$ is $(r+1)/2$, and 2 gives $N\le r$. For $C=\mathbb F_r$ and $A$ any $(r+1)/2$-subset, $(N-1)m=d$ and $f=\lambda\prod_{a\in A}(x-a)^{m-1}\prod_{b\in\mathbb F_r\setminus A}(x-b)^{m}$.

*Proof.* 1: $d=\frac{p-1}2(1+p+\dots+p^{k-1})$ has all $k$ digits equal to $\frac{p-1}2$, and $m-1<q$ has at most $k$ digits. By Lucas's theorem (as quoted in Yip §1) the binomial is nonzero iff each digit of $m-1+d$ in positions $<k$ is $\ge\frac{p-1}2$. If all digits of $m-1$ are $\le\frac{p-1}2$ there are no carries and the digits of the sum are $m_j+\frac{p-1}2$. Otherwise take the lowest position $j$ with $m_j>\frac{p-1}2$: no carry enters it and the digit of the sum is $m_j+\frac{p-1}2-p<\frac{p-1}2$. 2: steps (S0)–(S4) for the clique $C$ and $n=m$ use only that $C$ is a clique, $2\le m\le N$, and (S1). 3: $r-1$ has $k/2$ digits all equal to $p-1$; the largest number $\le r-1$ with digits $\le\frac{p-1}2$ is $\frac{r-1}2$. Then $(N-1)\frac{r+1}2\le\frac{r^2-1}2$. For $\mathbb F_r$ the root count in (S4) equals $\deg f$, so $f$ has no other factor. ∎

*Exact check.* Part B of the same script, $p\in\{3,5,7,11,13,17,19,23\}$: admissible $m\le p$ are exactly $1,\dots,(p+1)/2$; $\deg f=d$; $f$ equals the stated product.

So the method does not break at squares; it returns the true clique number. The square and non-square cases differ only in which $m$ near $N$ are admissible: at a prime every $m\le(p+1)/2$ is; at $p^{2s+1}$ the leading digit of $\sqrt{q/2}$ is about $\sqrt{p/2}\le\frac{p-1}2$ and only the lower digits must be truncated (Yip's loss $\approx p^s/4$); at $r^2$ the leading digit of $r/\sqrt2$ is about $p/\sqrt2>\frac{p-1}2$, and the best admissible value is $\approx r/2$.

### 3.4 The exact inequality is false for positive-definite functions

Replace $N-1=\omega(H)$ by $\theta_+$ in the two clique theorems:
- **K1** (Hanson–Petridis Corollary 1.5): $\theta_+(\theta_++1)\le n$, i.e. $\theta_+\le(\sqrt{4n+1}-1)/2$.
- **K2** (Yip Theorem 1.6): $\theta_+\,m\le n$ for the largest admissible $m\le\lfloor\theta_+\rfloor+1$; **K2c**: the same with $m\le\lceil\theta_+\rceil+1$.
- **K3** (Yip Theorem 1.7): $1+\theta_+\le\min\bigl(p^s\lceil\sqrt{p/2}\rceil,\ \sqrt{q/2}+\frac{p^s+1}4+\frac{\sqrt{2p}}{32}p^{s-1}\bigr)$.

**Proposition 5.** (a) **[proved, given $\theta_+\theta_-=n$]** K1 is equivalent to $\theta_--\theta_+\ge1$. (b) **[certified numerics]** K1, K2, K2c and K3 (with $s=0$) are each false at primes; the counts are in §4.1.

*Proof of (a).* $\theta_+(\theta_++1)\le n=\theta_+\theta_-$ iff $\theta_++1\le\theta_-$. ∎

Consequence: (S0)–(S4) cannot be extended to all $+$-feasible $f$ by any modification that preserves the conclusion $(\sum f)(\sum f+1)\le n$, because that conclusion is false. (Aside, outside the (U) scope: the same substitution in the coclique bound $\alpha(H)(\alpha(H)-1)\le n$ of Remark 7 reads $\theta_--\theta_+\le1$, so exact extensions on both sides together would force $\theta_--\theta_+=1$.)

### 3.5 The additive analogue is false

**Proposition 6 [proved].** For every prime power $q\equiv1\pmod4$ the function $F=\delta_0+\frac2{\sqrt q+1}1_Q$ on $(\mathbb F_q,+)$ is positive definite, has $F(0)=1$, is supported on $\{0\}\cup Q$, and $\sum F=\sqrt q$. Equivalently $X=I+\frac2{\sqrt q+1}A_{P_q}$ is positive semidefinite, supported on the diagonal and the edges of $P_q$, with $\mathbf 1^{\mathsf T}X\mathbf 1/\operatorname{tr}X=\sqrt q=\sqrt2\cdot\sqrt{q/2}$.

*Proof.* $P_q$ is strongly regular with parameters $(q,\frac{q-1}2,\frac{q-5}4,\frac{q-1}4)$ (standard), so its eigenvalues on $\mathbf 1^\perp$ are the roots of $x^2+x-\frac{q-1}4$, namely $\frac{-1\pm\sqrt q}2$. The least eigenvalue of $X$ is $1-\frac2{\sqrt q+1}\cdot\frac{1+\sqrt q}2=0$, and $\mathbf 1^{\mathsf T}X\mathbf 1/q=1+\frac2{\sqrt q+1}\cdot\frac{q-1}2=\sqrt q$. ∎

Compare: for indicators, every clique $C\subset\mathbb F_p$ has $|C|\le\sqrt{p/2}+1$, wherever it sits. For positive semidefinite $X$ supported on edges, the value is $\sqrt q$ on the vertex set $\mathbb F_q$ and $1+\theta_+$ on the vertex set $Q\cup\{0\}$ (theta is additive over the disjoint union $\{0\}\sqcup\overline H$; standard, Lovász 1979, quoted from memory). So (U) is the statement that confining $X$ to the closed neighbourhood of one vertex lowers the optimum from $\sqrt q$ to $(1+o(1))\sqrt{q/2}$. For cliques this confinement is free (translate $C$ to contain $0$) and the Stepanov argument never uses it. Any linear or algebraic consequence of "supported on pairs with $a-b\in Q\cup\{0\}$" alone, for instance $\sum_{a,b}X_{ab}\,[(a-b)^{d+k}-(a-b)^k]\,P(a,b)=0$ when the weights can be read in $\mathbb F_q$, is satisfied by this $X$ and so cannot imply the bound.

The restriction of $X$ to $Q$ is $f_0=\delta_1+\frac2{\sqrt q+1}1_{D_+}$, which is $+$-feasible with $\sum f_0=1+\frac{q-5}{2(\sqrt q+1)}=\sqrt{n/2}\,(1+o(1))$; this is the known $1/\sqrt2$ family of `research/fourier.md`. The three constants are $\sqrt{n/2}$ (restricted additive certificate), $\sqrt n$ (conjectured $\theta_+$) and $\sqrt{2n}$ (unrestricted).

### 3.6 Direction

**Remark 7 [proved where stated].** The Stepanov argument bounds from above a particular family of *primal* points: $\omega(H)\le B$ and $\omega(H)\le\theta_+$ are two upper bounds on the same quantity and neither implies anything about the other. (U) needs a *dual* point: a $-$-feasible $\varphi$ with $\sum\varphi\ge(1-o(1))\sqrt n$ (Proposition 1). The only dual points with indicator structure are coclique autocorrelations and, more generally, $\varphi$ with $X_\varphi\in\mathcal K(\overline H)$; by Proposition 2 applied to $\overline H$ they give at best $\theta_+\le n/\alpha(H)$. At primes Hanson–Petridis applies to cocliques as well ($I\subset Q$ independent in $H$ and $g$ a non-square give the Paley clique $gI$, so $|I|(|I|-1)\le n$), whence $n/\alpha(H)\ge\sqrt{n+\frac14}-\frac12$: an indicator dual can reach (U) only if a coclique of size $(1-o(1))\sqrt n$ exists, i.e. only if the Hanson–Petridis bound is asymptotically attained. At squares this is what happens ($\alpha(H)=(r+1)/2$ in the four squares computed, $n/\alpha(H)=r-1=\theta_+$). At the 15 non-square orders computed ($n\le1238$) $\alpha(H)\le15$ (§4.2).

## 4. Numerical tests

### 4.1 Exact-shape candidates against saved certified values [certified numerics]

`research/paley-195-whp-candidates.py` reads only saved enclosures (`data/theta-certified.csv`, `research/paley-194-pscan-certified.csv`, `research/paley-194-nsuniv-table.csv`; 133 distinct primes, 8 non-square prime powers, 3 squares) and solves no LP. A candidate is counted *falsified* only if the certified lower end of $\theta_+$ violates it in rational arithmetic, *holds* only if the certified upper end satisfies it. The prime-power rows rest on the Round 194 enclosures, which are agent-audited and not human-reviewed.

| class | orders | K1 falsified / holds / undecided | K2 | K2c | K3 |
|---|---|---|---|---|---|
| primes | 133 | 111 / 21 / 1 | 75 / 57 / 1 | 121 / 11 / 1 | 116 / 16 / 1 |
| $p^k$, $k$ odd $\ge3$ | 8 | 6 / 2 / 0 | 0 / 8 / 0 | 1 / 7 / 0 | 0 / 8 / 0 |
| squares | 3 | 3 / 0 / 0 | equality (see below) | equality | not applicable |

- Primes. First failures of K1: $p=29,41,53,89,97$. At $p=41$, $\theta_+=\sqrt{20}$ to the certified precision against the clique bound $4$. Largest certified excess $\theta_+-\frac{\sqrt{4n+1}-1}2\ge1.373$ at $p=4493$; mean excess over the 133 primes $0.33$, minimum $-0.44$. Among the 20 certified primes above $24000$, K1 fails at 18. The undecided prime is $p=13$, where $\theta_+=2$ and $2\cdot3=6=n$ is an equality case. K2 fails first at $p=41$ ($4.472\cdot5>20$).
- Non-square prime powers. K2 and K3 hold at all eight, with these margins:

| $q$ | $\theta_+$ (certified) | $\sqrt{q/2}$ | Yip bound | Yip / $(1+\theta_+)$ | Yip / $\sqrt{q/2}$ | K2: $m$, slack $1-\theta_+m/n$ |
|---|---|---|---|---|---|---|
| $5^3$ | 7.5700 | 7.906 | 9.505 | 1.109 | 1.202 | 8, 2.3% |
| $13^3$ | 33.2643 | 33.144 | 36.803 | 1.074 | 1.110 | 33, 0.025% |
| $5^5$ | 40.0596 | 39.528 | 46.523 | 1.133 | 1.177 | 38, 2.5% |
| $17^3$ | 49.8890 | 49.563 | 51 (first term) | 1.002 | 1.029 | 43, 12.7% |
| $29^3$ | 111.0259 | 110.429 | 116 (first term) | 1.035 | 1.050 | 102, 7.1% |
| $37^3$ | 158.305–158.307 | 159.143 | 168.912 | 1.060 | 1.061 | 159, 0.61% |
| $41^3$ | 185.376–185.378 | 185.635 | 196.418 | 1.054 | 1.058 | 185, 0.48% |
| $5^7$ | 197.073–197.075 | 197.642 | 231.613 | 1.169 | 1.172 | 188, 5.2% |

  The recorded loss of Yip's bound against the LP value at $5^3,5^5,5^7$ is $9.50$ vs $1+7.570$, $46.52$ vs $1+40.060$, $231.6$ vs $1+197.07$: ratios $1.109$, $1.133$, $1.169$. K2c fails at $37^3$ by $1.1\cdot10^{-4}$ relative ($m=160$). K2 at $13^3$ has slack $2.5\cdot10^{-4}$. At $17^3$ K3 holds by $0.11$ only, through the integer-rounded first term. These two candidates are *not falsified* at $k\ge3$; they are weaker than (U) there by a margin of order $p^s$, so no finite data of the present kind could falsify them, and nothing here supports them beyond consistency with (U).
- Squares. K1 is violated at $7^2,13^2,3^6$ (excess $1.58,3.32,7.41$). K2 with $m=(r+1)/2$ reads $\theta_+\le r-1$, an equality to the certified precision ($|1-\theta_+m/n|<10^{-11}$); the script reports it as undecided because the two ends of the enclosure straddle the equality. K3 is stated only for odd exponents.

### 4.2 Small LP controls [floating; clique numbers exact]

`research/paley-195-whp-lp.py`, 19 orders with $n\le1238$; no saved large LP is recomputed. $\theta'_+$ is the LP with the extra constraint $f\ge0$; "neg. mass" is $\sum f_-/\sum|f|$ on $D_+$ for the LP optimiser returned by the solver (not unique in general); $f_0$ is the restricted additive certificate of §3.5; "const. dual" is the best bound from $\varphi=\delta_1+t1_{D_-}$; $\omega(H)$, $\alpha(H)$ by exact branch and bound (cross-checked against a plain enumeration for 12 orders by `research/paley-195-whp-cliquecheck.py`).

| $q$ | $n$ | $\sqrt n$ | $\theta_+$ | $\theta'_+/\theta_+$ | neg. mass | $\sum f_0/\sqrt n$ | const. dual$/\sqrt n$ | HP bound on $\omega(H)$ | $\omega(H)$ | $\alpha(H)$ | $n/\alpha(H)$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $29$ | 14 | 3.742 | 3.318 | 1.0000 | 0.0000 | 0.770 | 1.135 | 3.27 | 3 | 4 | 3.5 |
| $41$ | 20 | 4.472 | 4.472 | 1.0000 | 0.0000 | 0.767 | 1.207 | 4.00 | 4 | 4 | 5.0 |
| $97$ | 48 | 6.928 | 6.948 | 0.9996 | 0.0010 | 0.756 | 1.275 | 6.45 | 5 | 6 | 8.0 |
| $113$ | 56 | 7.483 | 7.330 | 1.0000 | 0.0027 | 0.754 | 1.285 | 7.00 | 6 | 6 | 9.3 |
| $5^3$ | 62 | 7.874 | 7.570 | 1.0000 | 0.0000 | 0.753 | 1.288 | 7.39 | 6 | 7 | 8.9 |
| $137$ | 68 | 8.246 | 7.829 | 0.9996 | 0.0034 | 0.751 | 1.297 | 7.76 | 6 | 7 | 9.7 |
| $401$ | 200 | 14.142 | 13.927 | 0.9998 | 0.0025 | 0.737 | 1.344 | 13.65 | 8 | 9 | 22.2 |
| $613$ | 306 | 17.493 | 17.854 | 0.9878 | 0.0250 | 0.732 | 1.358 | 17.00 | 11 | 12 | 25.5 |
| $1009$ | 504 | 22.450 | 22.247 | 0.9931 | 0.0146 | 0.727 | 1.370 | 21.96 | 10 | 11 | 45.8 |
| $1601$ | 800 | 28.284 | 27.987 | 0.9977 | 0.0047 | 0.723 | 1.379 | 27.79 | 12 | 13 | 61.5 |
| $1997$ | 998 | 31.591 | 31.526 | 0.9950 | 0.0126 | 0.722 | 1.383 | 31.10 | 13 | 14 | 71.3 |
| $2161$ | 1080 | 32.863 | 32.373 | 0.9947 | 0.0137 | 0.721 | 1.384 | 32.37 | 16 | 14 | 77.1 |
| $13^3$ | 1098 | 33.136 | 33.264 | 0.9922 | 0.0213 | 0.721 | 1.384 | 32.64 | 13 | 14 | 78.4 |
| $2213$ | 1106 | 33.257 | 33.576 | 0.9944 | 0.0143 | 0.721 | 1.384 | 32.76 | 14 | 15 | 73.7 |
| $2477$ | 1238 | 35.185 | 35.440 | 0.9941 | 0.0115 | 0.720 | 1.386 | 34.69 | 14 | 15 | 82.5 |
| $7^2$ | 24 | 4.899 | 6.000 | 1.0000 | 0.0000 | 0.765 | 1.225 | 4.42 | 6 | 4 | 6.0 |
| $13^2$ | 84 | 9.165 | 12.000 | 1.0000 | 0.0000 | 0.748 | 1.309 | 8.68 | 12 | 7 | 12.0 |
| $17^2$ | 144 | 12.000 | 16.000 | 1.0000 | 0.0000 | 0.741 | 1.333 | 11.51 | 16 | 9 | 16.0 |
| $3^6$ | 364 | 19.079 | 26.000 | 1.0000 | 0.0000 | 0.730 | 1.363 | 18.59 | 26 | 14 | 26.0 |

Readings. (i) From $p=401$ on, $\omega(H)$ and $\alpha(H)$ are well below $\theta_\pm$ at primes and at $13^3$ (they are within 1.6 of $\theta_\pm$ for $q\le137$), and equal to them at squares. The value $\omega(H)=16$ at $p=2161$ is larger than at neighbouring orders; a second, set-based search returned the same value and the explicit clique $\{1,2,67,132,520,538,540,605,1018,1145,1558,1623,1625,1643,2031,2096\}$ of $H$, verified directly (not saved as a script). (ii) $\theta'_+/\theta_+\ge0.987$ everywhere: the optimum is nearly attained by nonnegative $f$, so "nonnegative $f$" is not a class on which the problem becomes combinatorial; the whole gap is between entrywise-nonnegative positive semidefinite $X_f$ and the cone $\mathcal K(H)$. (iii) $\sum f_0/\sqrt n$ decreases towards $1/\sqrt2$ and the constant dual gives $\theta_+\le\approx\sqrt{2n}$ at non-squares; at the four squares the constant dual is exact ($r-1$).

### 4.3 Dual candidates

The mission asks for "an explicit dual-feasible spectrum built from" the auxiliary polynomial. In both papers the polynomial $f=\sum_ic_i(x-a_i)^D-1$ is a function of the hypothetical clique (through the nodes $a_i$ and through $c$, which is a nonlinear function of the nodes); there is no clique-independent polynomial, and the argument is a contradiction derived for each clique separately, not a certificate valid for all primal points. I found no way to attach a positive-definite function on $\{1\}\cup D_-$ to it. The dual objects that do exist and can be compared with the certified optima are:

| dual object | bound on $\theta_+$ | at squares | at primes / $p^3$ |
|---|---|---|---|
| coclique autocorrelation (indicator structure; Remark 7) | $n/\alpha(H)$ | $r-1$, exact | $71.3$ at $p=1997$ against $\theta_+=31.5$; $78.4$ at $13^3$ against $33.3$ |
| $\delta_1+t1_{D_-}$ (character-sum structure) | $\to\sqrt{2n}$ | $r-1$, exact | $1.38\sqrt n$ at $p\approx2000$ |

Both pass the square control (they return $r-1$, which exceeds $\sqrt{q/2}$), and both are falsified as routes to the constant $\sqrt{q/2}$ at non-squares by the certified optima: the first by a factor that grows, the second by $\sqrt2$.

## 5. What fails to extend, and what would repair it

**Step (S2)/(S3).** The identity $(b-a)^d=1$ lives in $\mathbb F_q$ and is applied to each pair. A $+$-feasible $f$ has three hypotheses: the support condition (visible in $\mathbb F_q$, pair by pair), $f(1)=1$, and $\widehat f\ge0$. The last one is archimedean and has no reduction mod $p$: every function on $Q$ is a polynomial of degree $<n$, so reducing a rational-valued $f$ mod $p$ gives no constraint. Without positivity the problem is unbounded ($\delta_1+c1_{D_+}$, $c\to\infty$). For indicators of cliques positivity is automatic and the support condition holds term by term; that is the cone $\mathcal K(H)$ of Proposition 2. Outside it the weighted analogue of (S2) would have to be a statement in which real weights multiply field elements, and Proposition 3 shows that with the Hanson–Petridis coefficients there is no approximate version: a point with one non-neighbour is not a root.

**Step (S4).** The cardinality $N$ enters as a number of distinct roots. A weight $w(b)\in[0,1]$ on the roots gives $\sum_bw(b)\le N$ and nothing else; a real weight has no multiplicity. A weighted (S4) would be a real-linear-algebra statement replacing "a polynomial of degree $d$ has at most $d$ roots with multiplicity". Rank arguments over a field are of Haemers type, and Haemers-type bounds are not upper bounds for theta in general (Haemers 1979; **not verified**, from memory). I could not formulate a real statement that (a) reduces to (S4) on indicators, (b) holds at squares, and (c) is not a restatement of (U).

**Translation invariance.** By Proposition 6 the repaired statement must use the confinement to $Q\cup\{0\}$; no step of the clique proof does.

**The statement that would repair it.** The uniform form of "the Stepanov count survives for positive-definite functions up to lower order" is

> **(W)** for prime powers $q\equiv1\pmod4$ in the class considered, $\theta_+(q)\,m^*(q)\le n+o(n)$, where $m^*(q)$ is the largest $m\le\lfloor\theta_+(q)\rfloor+1$ all of whose base-$p$ digits of $m-1$ are $\le\frac{p-1}2$.

- At primes $m^*=\lfloor\theta_+\rfloor+1$ and (W) is equivalent to (U). It is a restatement, not a reduction.
- At $q=p^{2s+1}$, $s\ge1$ fixed, $p\to\infty$: (W) follows from (U) and implies $\theta_+\le\sqrt{q/2}+O(p^s)$, the weighted form of Yip's Theorem 1.7 (K3). It is weaker than (U).
- **Test at the square control.** At $q=r^2$, $m^*=(r+1)/2$ and (W) reads $\theta_+\le(r-1)(1+o(1))$. This is true and sharp, with $f=1_{\mathbb F_r^\times}$ as the equality case: certified $\theta_+=6,12,26$ at $7^2,13^2,3^6$ to $3\cdot10^{-10}$, and $\theta_+m^*=n$ to $10^{-11}$ relative. So (W) passes the control in the correct way: it does *not* assert $(1+o(1))\sqrt{q/2}$ at squares, and its non-square hypothesis is used through $m^*$. A repair that asserted $\theta_+\le(1+o(1))\sqrt{q/2}$ without the digit condition would be violated by $1_{\mathbb F_r^\times}$ (ratios $1.21,1.31,1.36$).
- Fixed-characteristic control ($5^k$): (W) gives $\theta_+\le n/m^*=7.75,\ 41.1,\ 207.8$ at $5^3,5^5,5^7$ against certified $7.570,\ 40.060,\ 197.07$. Consistent; three points.
- Exact form: (W) without the $o(n)$ is K2, false at 75 of 133 certified primes.

(W) has no proof idea attached. What is missing is not a statement but an argument: a real-analytic substitute for (S4) that uses the confinement to $Q\cup\{0\}$.

## 6. Replay

```sh
.venv/bin/python -B research/paley-195-whp-candidates.py    # < 1 s; writes research/paley-195-whp-candidates.csv
.venv/bin/python -B research/paley-195-whp-stepanov.py      # about 15 s; writes research/paley-195-whp-stepanov.jsonl
.venv/bin/python -B research/paley-195-whp-lp.py            # about 7.5 min, clique searches dominate; writes research/paley-195-whp-lp.csv
.venv/bin/python -B research/paley-195-whp-cliquecheck.py   # about 2 s; asserts agreement of the two clique searches
```

`theta.py` and `research/paley-194-nsuniv-field.py` are imported read-only by the third script. No file outside `research/native-claude-weighted-hp-feasibility-195.md` and `research/paley-195-whp-*` was written. Nothing was committed.

## Not done

- No inequality was proved for any class containing a function with $\sum f>\omega(H)$. (U) is open in every class.
- No proof that *no* polynomial-method argument can give (U). Propositions 3, 5, 6 concern the Hanson–Petridis/Yip polynomial, its exact conclusion, and difference-only arguments. Other polynomial frameworks were not examined; in particular the Rédei-polynomial/direction argument of Di Benedetto–Solymosi–White, which Yip says recovers the Hanson–Petridis bound, was not read.
- Proposition 3 is proved for primes and $d=(p-1)/2$ only. The prime-power case, where vanishing binomial coefficients remove some of the conditions (Yip Theorem 4.1), was not analysed.
- Proposition 4 rests on my reading that Yip's proof of Theorem 1.6 does not use the parity of the exponent; it is checked by exact computation only at $q=p^2$, $p\le23$.
- K2 and K3 at $k\ge3$ were tested on the eight Round 194 orders only. The new $p^3$ values of the sibling call `ns-regime-scan` were not used.
- Sources: ar5iv renderings only (arXiv version not displayed); journal versions not read; Haemers (1979) and the strongly-regular parameters of Paley graphs quoted from memory; $\theta_+\theta_-=n$ and $\theta_+(r^2)=r-1$ taken from the archive and the certified table, not re-proved.
- §4.2 is floating point (LP by HiGHS through `theta.optimize` and `scipy`), 19 orders, $n\le1238$; the optimiser's negative mass depends on the vertex the solver returns.
- The second localisation (common neighbourhood of an edge) and any hierarchy above theta were not looked at.
- No overlap check against the archive beyond the files named in the task.

## Verdict

**Refuted, for the method** (mission's second alternative: the argument needs indicator structure), with this scope:

- **Proved, exact statement** (Proposition 2). For every prime power $q\equiv1\pmod4$ and every $+$-feasible $f$ with $X_f\in\mathcal K(H)$ (a sum of rank-one terms each supported on a clique of $H$; signed weights allowed): $\sum f\le\omega(H)$. Hence $\sum f\le(\sqrt{2p-1}-1)/2$ for $q=p$ prime, and $\sum f\le(1+O(p^{-1/2}))\sqrt{q/2}$ for $q=p^{2s+1}$, $s$ fixed, $p\equiv1\pmod4$, by the theorems of Hanson–Petridis and Yip. This is the mission's "restricted class"; it is a corollary of the clique theorems and contains no function with $\sum f>\omega(H)$. Distance from the LP optimisers: at 111 of 133 certified primes $\theta_+$ exceeds the Hanson–Petridis bound, so the optimiser is outside the class; in the 15 non-square orders of §4.2, $\omega(H)\le16$ against $\theta_+$ up to $35$. The class does not approach the optimisers.
- **Refuted** (certified numerics on saved values): the exact Hanson–Petridis form K1 ($\theta_+(\theta_++1)\le n$, equivalently $\theta_--\theta_+\ge1$) at 111 of 133 certified primes; the Yip Theorem 1.6 form K2 at 75; K2c at 121; K3 with $s=0$ at 116. Square control: K1 is violated by $1_{\mathbb F_r^\times}$ at $7^2,13^2,3^6$; K2 becomes the equality $\theta_+=r-1$ there (Proposition 4).
- **The method needs indicator structure**, as an argument and not an impression: (a) Proposition 3, the polynomial's high-order zero set is exactly the common closed neighbourhood, with multiplicity $\le z-1$ at a point with $z\ge1$ non-neighbours; (b) Proposition 2 with its remark, the term-by-term support condition that (S2) needs holds precisely on $\mathcal K(H)$, where the weights are irrelevant; (c) Proposition 5, the conclusion of the argument is false off that cone; (d) Proposition 6, the argument is translation-invariant and the translation-invariant weighted statement is false by $\sqrt2$; (e) Remark 7, the argument produces upper bounds on primal points, while (U) needs a dual point, and indicator-type dual points reach (U) only if the Hanson–Petridis bound is asymptotically attained by a coclique.
- **Neither proved nor falsified**: the asymptotic inequality $\sum f\le(1+o(1))\sqrt{q/2}$ for all $+$-feasible $f$, which is (U); its slack-carrying forms K2 and K3 at $q=p^{2s+1}$, $s\ge1$ (hold at all eight certified orders; weaker than (U) by $O(p^s)$); and (W) of §5. I found no step of the Hanson–Petridis/Yip argument that bears on them.
- **What fails to extend, and the repair with its square test**: §5. (S2)–(S3) need the support condition pair by pair inside an $\mathbb F_q$-linear combination; (S4) counts distinct roots; nothing uses the confinement to $Q\cup\{0\}$. The repaired statement is (W); at $q=r^2$ it reads $\theta_+\le r-1$ and is an equality, at primes it is (U) restated.

For the decision: on the evidence here the (U) side has no stated first step through the Hanson–Petridis/Yip polynomial. This is a statement about that argument and its exact-shape extensions, on the classes "primes" and "$p^k$, $k$ odd fixed, $p\to\infty$"; it is not a proof that no Stepanov-type argument exists, and it is an agent's finding without review. A coordinator who reads the mission's "refuted" as requiring every candidate including K2/K3 at $k\ge3$ to be falsified should file this as inconclusive with the same content.
