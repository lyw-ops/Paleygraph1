# Round 209 — Odd-order subgroup clique indicators have a fixed prime-field gap

GPT research worker. Ordinary proof with exact finite controls; independent review is not asserted here.

**Result.** For a prime $p\equiv5\bmod8$, let $L$ be an odd-order multiplicative subgroup of the nonzero squares that spans a local Paley clique, so that every distinct pair in $L$ has square difference. Put $m=2|L|$ and $N=(p-1)/m$. If $p>13801$, either $m\le10$ or
$$
                         15m^2\le14(p-1)+110m.                 \tag{A}
$$
Consequently $\limsup |L|/\sqrt p\le\tfrac12\sqrt{14/15}$ and the normalized indicator score has limsup at most $\sqrt{14/15}/8<1/8$. This excludes the remaining odd-order subgroup clique coset class, not general clique supports or the unrestricted dual. The proof counts roots of a low-degree polynomial determinant for multiplicities of nonsquare dilations. It does not assume a uniform elliptic-trace bound over subgroups. No claim of priority for a bound on subgroup cliques is made.

## 1. Signed trace, objective and the old size barrier

Use $Q=(\mathbb F_p^\times)^2$, $n=(p-1)/2$, $d=(p-5)/4$, $h_*=p/8+7/8+1/n$, and $b=3/4+1/n$. As in R201/R208, $C$ is the zero-diagonal centered codegree matrix on $Q$, and the score of the unit indicator $v=1_L/\sqrt{k}$, $k=|L|$, is
$$
 \lambda=v^*Cv=\frac18\sum_{a\in L\setminus\{1\}}\tau(a)-b(k-1),
 \qquad \tau(a)=\sum_{t\in\mathbb F_p}\chi(t(t-1)(t-a)).        \tag{1}
$$
This is the **negative** of the conventional Frobenius trace $p+1-\#E_a(\mathbb F_p)$ of the Legendre curve. Its sign matters. For $a\ne1$ here, Hasse gives $\tau(a)\le2\sqrt p$. Equation (1) follows from the exact edge entries $C_{1,a}=\tau(a)/8-b$, invariance under square multipliers, and the zero diagonal.

Write $F(t)=\sum_{a\in L}\chi(t-a)$, and $M_{t,a}=\chi(t-a)$ for nonsquare $t$. The additive correlation $\sum_t\chi(t-a)\chi(t-b)=p1_{a=b}-1$ gives $\sum_t F(t)^2=pk-k^2$ and $F(0)=k$. The sum of $\chi(t)F(t)^2/k$ over the field is $\sum_{a\ne1}\tau(a)-1$, since the identity gives the diagonal cubic sum $-1$; this follows by expanding and dividing each pair of subgroup indices by the first. Consequently
$$
 \sum_{a\in L\setminus\{1\}}\tau(a)=p+1-2k-2\|Mv\|_2^2,\quad
 h_*-\lambda=(1+1/n)k+\tfrac14\|Mv\|_2^2.                      \tag{2}
$$
These are exact, with no positivity assumption on the signed mean.

Since squaring permutes $L$, the identity $(x-y)(x+y)=x^2-y^2$ gives $\chi(x+y)=1$ for distinct $x,y\in L$. This closure observation also appears in [Lev's subgroup-clique question](https://mathoverflow.net/questions/180697/subgroup-cliques-in-the-paley-graph). Set $U=L\cup(-L)$, a multiplicative subgroup of $Q$ of size $m=2k$. Here $\chi(2)=-1$. The **only** nonsquare differences in $U$ come from antipodes $x,-x$, giving the nonsquare set $2U$ with one ordered representation per value. The ambient sign matrix $\big(\chi(x-y)\big)_{x,y\in\mathbb F_p}$ has square $pI-J$, so the Rayleigh quotient $m-3$ of the unit indicator of $U$ is at most $\sqrt p$. In particular
$$
 (m-3)^2\le p \quad(m\ge3),\qquad m-N\le5 \quad(m\ge3),        \tag{3}
$$
where the latter follows from $p=mN+1$ and $m(m-N)\le6m-8$. This gives only the leading coefficient $k\le(1/2+o(1))\sqrt p$. Together with (1), it shows that a cofinal saturation sequence would require both $k/\sqrt p\to1/2$ and the **signed** mean of $\tau(a)/(2\sqrt p)$ over $a\ne1$ to tend to $+1$. Conversely these two conditions give saturation by (1). The new bound rules out the necessary size itself.

## 2. Exact mixed energy and the mean number of repeated quotient values

For $z\in\mathbb F_p$, let $r_U(z)=\#\{(x,y)\in U^2:x-y=z\}$. The antipodal property gives $r_U(0)=m$, $r_U(z)=1$ for $z\in2U$, and $r_U(z)=0$ for every other nonsquare. The function $r_U$ is constant on nonzero $U$-cosets, and $\sum_{z\in Q}r_U(z)=m^2-2m$. For any nonsquare $c$, the collision equation $x+cy=x'+cy'$ gives
$$
 {\cal E}(U,cU)=\sum_z r_U(z)r_U(z/c)
          =m^2+m\big(r_U(2c)+r_U(2/c)\big).                   \tag{4}
$$
Indeed $c$ interchanges the two nonzero square classes, so a nonzero summand has its nonsquare factor contributed only by $2U$. Splitting according to the class of $z$ gives the two terms in (4) separately. There is no zero sum $x+cy$, since $U\subset Q$ and $-1\in U$.

Cosets of $U$ are indexed by $z^m\in\mu_N$, the group of $N$-th roots of unity in $\mathbb F_p^\times$. Let $\nu_c(y)$ be the multiplicity of $y$ in $\{(1+ca)^m:a\in U\}$ as a multiset, and $e_c=\sum_{y:\nu_c(y)>0}(\nu_c(y)-1)$ the excess above distinct values. The number of pairs $(x,y)\in U^2$ with $x+cy=z\ne0$ equals $\nu_c(z^m)$: write $a=y/x$, and for each contributing $a$ the unique candidate $x=z/(1+ca)$ belongs to $U$ exactly when the quotient values agree. Thus
$$
 e_c\le\sum_y\binom{\nu_c(y)}2
       =\frac{{\cal E}(U,cU)-m^2}{2m}
       =\tfrac12\big(r_U(2c)+r_U(2/c)\big).                   \tag{5}
$$
All quantities are invariant under $c\mapsto uc$, $u\in U$. Multiplication by the nonsquare $2$, and inversion followed by that multiplication, are bijections from nonsquares to squares. Averaging (5) gives
$$
                 \operatorname{avg}_{c\in\mathrm{NS}} e_c
                               \le \frac{2(m-2)}{N}.         \tag{6}
$$
There are exactly $N/2$ distinct values $t=c^m$ with $c$ nonsquare, since $U\subset Q$ and the power map has kernel $U$. As $e_c$ is an integer, the count $G$ of these $t$ with $e_c\le3$ obeys
$$
                    G\ge \frac N2-\frac{m-2}{4}.             \tag{7}
$$
Indeed the sum of the excess counts over these $N/2$ cosets is at most $m-2$, and each bad coset contributes at least four. The proof below uses this mean bound, not an unproved square-root-scale cancellation assumption. A separate weaker consequence of (4) under hypothetical $m/\sqrt p\to1$, if one uses [Shkredov's one-shift bound, Corollary 1.2](https://arxiv.org/pdf/1102.1172), is nearly unique representation of nearly all elements by $U+cU$, uniformly for every nonsquare $c$; that theorem is not needed here.

## 3. Prime polynomial restriction from the low-collision cosets

Assume $\min(m,N)>10$, and set $s=\max(N-m,0)+4$. Work over $\mathbb F_p$ with polynomial variable $T$ and formal power series variable $W$. Define $P_T(W)$ by
$$
             P_{c^m}(W)=\prod_{a\in U}\big(1-(1+ca)^mW\big),
$$
where on the right $c$ is initially an indeterminate. The coefficient of $W^j$ has degree at most $mj$ in $c$ and is invariant under replacing $c$ by $uc$ for every $u\in U$. Comparing monomials with a generator of $U$ shows only powers divisible by $m$ occur; hence $[W^j]P_T(W)$ has degree at most $j$ in $T$. The constant coefficient in $W$ is one. Put $A_j(T)=[W^j]P_T(W)^{-1}$; the coefficient recurrence gives $\deg A_j\le j$ by induction.

If $t=c^m$ belongs to the $G$ cosets in (7), split $P_t(W)$ into its distinct factors and its duplicate factors, the latter product denoted $E_t(W)$. Then $\deg E_t=e_c\le3$, $E_t(0)=1$, and the factors missing from the complete product over $\mu_N$ form $D_t(W)$ with $\deg D_t=N-m+e_c$. In particular
$$
              E_t(W)P_t(W)^{-1}=\frac{D_t(W)}{1-W^N}.        \tag{8}
$$
For $s\le j<N$ the coefficient on the right is zero, since $s>\deg D_t$. We have $s+6<N$: if $N\ge m$ this is $N-m+10<N$ by $m>10$; if $N<m$, it is $10<N$. Define the Hankel matrix
$$
                  H(T)=\big(A_{s+i+j}(T)\big)_{0\le i,j\le3}.
$$
Using the zero coefficient at $s+i+3$ for each row $i$ gives the common kernel vector $\big([W^3]E_t,[W^2]E_t,[W^1]E_t,[W^0]E_t\big)$, padded with zeros and nonzero since the final entry is one. Thus $\det H(t)=0$ for the $G$ distinct parameters. The degree of each term of the determinant is at most $\sum_{i=0}^3(s+i+\pi(i))=4(s+3)$, for every permutation $\pi$ of $\{0,1,2,3\}$.

The determinant is **not the zero polynomial**. At $T=0$, $P_0(W)=(1-W)^m$ and $A_j(0)=\binom{m+j-1}{j}\bmod p$. Set $x_i=s+i$. All factorials in those binomials have arguments between zero and $m+s+5$, which is strictly less than $p$ since $s+6<N$ and $m+N-2<p=mN+1$. Every binomial used for division is therefore nonzero modulo $p$. The rising factorial $(x_i+1)_3$ is also nonzero: its positive factors are at most $s+6<N<p$. Scale row $i$ by $(x_i+1)_3/\binom{m+x_i-1}{x_i}$. Its $j$-th entry becomes the evaluation at $x_i$ of the polynomial
$$
                       B_j(X)=(X+m)_j(X+j+1)_{3-j},
$$
of degree at most three. Their evaluation at $X=-m-\ell$, $0\le\ell\le3$, is lower triangular (a zero factor in $(-\ell)_j$ for $j>\ell$). Its diagonal is $(-1)^\ell\ell!(1-m)_{3-\ell}$; the factorial is nonzero and the last factors, if present, lie from $1-m$ through $3-m$, strictly between $-p$ and zero. Thus the four polynomials are independent. Evaluating a basis of cubics at the distinct $x_i$ gives an invertible matrix (every pairwise difference among the $x_i$'s is a nonzero integer of absolute value at most three). This step uses the prime characteristic, not merely the field size.

The root count gives the finite inequality
$$
                \frac N2-\frac{m-2}{4}
                            \le 4(\max(N-m,0)+7).            \tag{9}
$$
When $m\le N$, multiplying by four and rearranging gives $15m\le14N+110$, hence (A). When $m>N$, (9) instead gives $2N-m\le110$; by (3), $N\le115$, $m\le120$, and $p=mN+1\le13801$. If $N\le10$ and $m>10$, (3) gives $m\le15$ and $p\le151$. The remaining $m\le10$ cannot approach square-root size. This proves the dichotomy on **all** sufficiently large eligible primes. The constants 14 and 15 arise from the choice of a $4\times4$ determinant, which detects up to three duplicates and bounds the bad fraction using a denominator of four; no limit exchange or density condition enters.

## 4. Consequences for the completion

From (A) and (3), $m/\sqrt p\le\sqrt{14/15}+o(1)$ uniformly over the family. Equation (1) gives
$$
 \limsup_{p\to\infty,\ p\equiv5\bmod8}\max_L\frac{\lambda}{p}
      \le\frac{\sqrt{14/15}}8,
$$
a loss of $(1-\sqrt{14/15})/8>0$ from $1/8$. By (2) the same proof forces $\|Mv\|_2^2/p\ge(1-\sqrt{14/15})/2-o(1)$ uniformly for these indicators.

For characters $\psi\ne1$ of odd $L$, the edge row is symmetric under inversion, $\sum_{a\in L}(\Re\psi(a))^2=k/2$, and $\sum_{a\ne1}\psi(a)=-1$. Hasse and Cauchy--Schwarz give $b+\sqrt p\,k/(4\sqrt2)$ as an upper bound on each mode, as in the R208 referee. Every signed or complex vector on an odd-order subgroup clique coset decomposes into these modes and the indicator, after rescaling by a square multiplier. At $p\equiv1\bmod8$, R208's Hanson–Petridis argument already excludes these cosets; when $\chi(2)=1$ the union $U$ is a genuine clique, so the antipodal nonsquare premise of the new proof does not apply. See [Hanson–Petridis, Theorem 1.2 and Corollary 1.5](https://arxiv.org/pdf/1905.09134) for their prime clique bound.

Had a cofinal sequence of viable indicators scored $1/8-o(1)$ after division by $p$, weak duality and R201's completion upper bound $h_*/p=1/8+O(p^{-1})$ would have forced $c_{\rm free}/p\to1/8$ along it. This mechanism is now excluded, not a possible different cofinal witness. High energy does not entail a subgroup coset, and the proof places no restriction on general PSD dual supports.

## 5. Exact controls and terminal replays

[Finite field checker](paley-209-subgroup-check.py). It uses prime arithmetic and explicit small quotients $\mathbb F_5[X]/(X^2+2)$, $\mathbb F_7[X]/(X^2+1)$, and $\mathbb F_5[X]/(X^3+X+1)$. It checks invertibility of every represented nonzero element in the small fields. Cubic sums, small-field codegrees, leakage and mixed energy are integer or rational computations, with no float arithmetic or random search.

| Field | Subgroup | Signed cubic data | Score divided by field order | $\|Mv\|^2$ |
|---:|---|---:|---:|---:|
| 25 | $\mathbb F_5^\times$, order 4 | $(6,6,6)$ | $-1/100$ | 0 |
| 49 | $\mathbb F_7^\times$, order 6 | $(-2,-2,14,14,14)$ as a multiset | $19/1176$ | 0 |
| 49 | order 3 | $(14,14)$ | $23/588$ | 8 |
| 125 | order 1 | empty | 0 | 62 |
| 125 | order 31 | not a local clique | — | — |
| 37 | $\{1,10,26\}$ | $(-6,-6)$ | $-28/333$ | 22 |
| 541 | order 5 | $(2,2,34,34)$ as a multiset | $808/73035$ | 230 |
| 2,269 | order 9 | mean $18$ | $6800/1286523$ | 1054 |
| 12,781 | order 15 | mean $-162/7$ | $-162952/40835295$ | 6538 |
| 107,101 | order 21 | mean $-166/5$ | $-524792/573525855$ | 53862 |
| 963,397 | order 21 | mean $-606/5$ | $-76589992/232033204053$ | 482890 |

At $37$ the two nontrivial-character modes have normalized score $14/333$. The previous round's **full** normalized dual interval $[0.08384303,0.08384304]$ is not the value of this subgroup witness. The $25,49$ main controls have even-order subfield groups, $q\equiv1\bmod8$ (in particular $2$ is a square), and are not prime fields. For general square $q=r^2$ with odd $r$, the full subfield group has $Mv=0$ and normalized score $(h_*-(q+1)/(r+1))/q\to1/8$ for both $r\equiv1,3\bmod4$ as in R208. The $49$ full-free and clique optima $73/1176$ from R208 are not the subfield indicator score. The order-three square control has odd size but does not meet the prime or $5\bmod8$ hypotheses. Order $125$ is $5\bmod8$ but has characteristic $5$, not $125$: in particular the factorial argument cannot substitute field size for characteristic. Its odd subgroup orders are $1,31$, of which only the former is a local clique. R208's finite full/clique interval separation at $125$ is not retested by an indicator calculation.

The exhaustive scan covers all 19,623 primes $p\equiv5\bmod8$ up to $10^6$ and all nontrivial odd multiplicative subgroup orders that can satisfy (3). The subgroup is generated using a checked primitive root, and cliquehood tested on all ratios (or rejected at the first certified nonsquare). Among 2,996 candidate orders with $k\ge(2/5)\sqrt p$ after that cut, only $(37,3)$ is a clique. The maximum observed $k^2/p$ is $9/37$; observed clique order reaches 21. The checker re-derives members of selected actual cliques by solving $a^k=1$ by exhaustive search before computing their signed scores. The finite scan is not used in (A).

[Polynomial checker](paley-209-subgroup-hankel.py) separately tests the interpolation and determinant argument. It includes actual prime subgroups and synthetic algebra controls satisfying $\min(m,N)>10$ at or near the old critical size, even when the subgroup itself is not a clique. The latter controls test only the algebraic lemma, not (6) or its clique consequence. The checker constructs the symbolic inverse coefficients via the binomial-theorem power sums and the logarithmic-derivative recurrence, independently of multiplying the original factors. At the four nonclique controls $(p,m)=(197,14),(397,18),(397,22),(677,26)$, the determinant degrees are respectively $28,44,28,28$, the constant values modulo $p$ are $121,380,113,464$, and the whole-field counts of roots are $4,2,2,2$. These controls include both signs of $N-m$, as well as equality. Synthetic lists independently exercise each duplication order $e=0,1,2,3$. At the actual cliques $(p,m)=(2269,18),(10253,22)$, the checker tests every nonsquare parameter and gets total excesses $16,20$, good-parameter counts $63,233$, and nonzero constants $1604,6136$ modulo the respective primes.

Replay from the repository root:

    python3 -B research/paley-209-subgroup-check.py --prime-bound 1000000
    python3 -B research/paley-209-subgroup-hankel.py

For the earlier full dual controls, see R208's [independent checker](paley-208-audit-check.py), rather than inferring their values from these indicators. The proof of (A) itself is elementary; R208's objective and Hasse enter only for conversion to the score, not for (A).

## Verdict

**Refuted for the assigned family on all eligible primes.** The coefficient bound $\sqrt{14/15}/2$ is strictly below the $1/2$ needed for indicator near-saturation. The entire class of odd-order subgroup clique cosets, including signed and complex vectors, therefore has a uniform asymptotic loss. This is not a bound on all high-multiplicative-energy cliques or on the full PSD dual cone.

A next discriminating test is the **bounded number of multiplicative cosets model**: suppose a remaining square-image-closed clique $K$ makes $U=K\cup(-K)$ a union of $h$ cosets $u_i G$ of a subgroup $G$ of size $g$ for a fixed $h>1$. The known antipodal property survives, and a pair of input cosets produces the quotient values $u_i^g(1+c(u_j/u_i)a)^g$, $a\in G$. Thus one still gets coefficients of degree at most $j$ in $c^g$ at order $W^j$. The average repeat-excess bound can use (4) before applying invariance under the full set $U$ (average $\sum_{u\in U}[r_U(2cu)+r_U(2u/c)]$ over nonsquares, then divide by $2g$); it is $O(h)$ at the critical size. The specific new issue is that the polynomial at parameter zero becomes $\prod_{i=1}^h(1-u_i^g W)^{hg}$, not a single binomial. Seek a uniformly nonzero suitable small Hankel determinant for its inverse, or find admissible coset configurations where the corresponding parameter polynomial vanishes identically. A proof of such an extension would still concern a structured subclass. For general high-energy cliques, R208's other discriminating test is a fixed loss below $p^2$ in $\sum_{a\ne1}m_K(a)\tau(a)^2$. Neither follows here; the unrestricted free-completion gain and the ordinary prime theta limit remain open.
