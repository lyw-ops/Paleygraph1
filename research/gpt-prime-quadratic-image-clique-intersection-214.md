# R214. Clique occupancy of a short quadratic image

Research worker draft for the call exported from round 213. The checkout's coordinator record and seven assigned research inputs matched their supplied SHA-256 digests.

Fix a real constant $C>0$. Let $p$ tend to infinity through primes $1\bmod 4$, let $N=\lfloor C\sqrt p\rfloor$, and write $\chi$ for the quadratic character with $\chi(0)=0$. A local clique consists of nonzero squares, with square difference for each pair of distinct vertices. Eventually $2N<p$, and squaring on $[1,N]$ is injective. A nonempty intersection with $d[1,N]^2$ forces $d$ to be a nonzero square. Its captured roots form a set $S$ satisfying
$$
\chi(t-s)\chi(t+s)=1\quad(t,s\in S,\ t\ne s).
$$
Conversely $S^2$ is itself a local clique under this condition. Thus the maximum intersection over cliques and dilates equals the largest all-positive off-diagonal principal set of this signed matrix.

At $p=457$, $N=21$, the R213 independent search found maximum five, with witness $1,2,5,13,14$. Optimizing the square dilate against the specified ten-vertex clique instead gives four. These two finite optimizations serve as replay controls. [R213 independent audit](gpt-isolated-audit-213.md#clique-occupancy-separation-and-spectral-scope)

## A fourth trace on the original box

**Prime occupancy bound.** With $I=[1,N]\cap\mathbb Z$ and $A_{ts}=\chi(t^2-s^2)$, one has
$$
\max_{K,d}|K\cap d\{t^2:t\in I\}|
 \le 1+\lambda_{\max}(A)
 \le 1+\|A\|_{\rm op}
 \ll_C p^{1/2-1/224}(\log p)^{5/4}.
\tag{1}
$$
Indeed, on a nonempty captured set $S$ the principal matrix is $J-I_{|S|}$, and the normalized indicator has Rayleigh quotient $|S|-1$. For the upper bound set $x_5=x_1$ and define the degree-eight homogeneous integral form
$$
F(x)=\prod_{i=1}^4(x_i^2-x_{i+1}^2).
$$
The character is extended multiplicatively through zero. The exact identity
$$
0\le \|A\|_{\rm op}^4\le \operatorname{tr}(A^4)
 =\sum_{x\in I^4}\chi(F(x))
\tag{2}
$$
uses real symmetry, since $\chi(-1)=1$. An adjacent repetition contributes zero. Opposite vertices of the cycle may coincide and their contributions are retained. This is the sum on the full four-dimensional box with independent coordinates. In particular, for arbitrary complex supported weights $a,b$,
$$
\left|\sum_{t,s\in I}\overline{a_t}b_s\,\chi(t-s)\chi(t+s)\right|
 \le \|a\|_2\|b\|_2\,\operatorname{tr}(A^4)^{1/4}.
$$
The spectral inequality removes the weights before any character-sum theorem is applied. Estimating a single unweighted sum of entries would only test the constant vectors.

**Primary input and hypotheses.** Use Pierce and Xu, *Burgess bounds for short character sums evaluated at forms*, arXiv:1907.03108v1 (6 July 2019), Condition 1.1, Theorem 1.1, (1.4), and Corollary 1.2, (1.5), p. 2. Their character hypothesis is “a non-principal multiplicative Dirichlet character of order $\Delta$ modulo a prime $q$.” In mathematical notation, fix $n\ge2$, take integer $r\ge1$ with $\Theta=\lfloor(r-1)/(n-1)\rfloor$ (we use $\Theta>0$), $H_i\in\mathbb R_{\ge1}$, $H_{\min}H_{\max}<q^{1+1/(2\Theta)}$, and any box origin $B\in\mathbb R^n$. The degree-$D$ homogeneous integral form must reduce to $g^\Delta h$ over $\mathbb F_q$, with $h$ $\Delta$-th-power-free and no $M\in{\rm GL}_n(\mathbb F_q)$ making $h(xM)$ independent of the first variable. Under these hypotheses, putting $V=\prod_i H_i$, their bound is
$$
\left|\sum_{\substack{x\in\mathbb Z^n\\ B_i<x_i\le B_i+H_i}}\chi(F(x))\right|
 \ll_{D,\Delta,n,r} V^{1-1/(2r)}H_{\min}^{-1/(2r)}
 q^{(n\Theta+1)/(4r\Theta)}(\log q)^{n+1}.
\tag{3}
$$
The constant is uniform in the form and the box origin. The published version is *Algebra & Number Theory* 14 (2020), 1911–1951, DOI 10.2140/ant.2020.14.1911. [Pinned primary theorem and definition](https://arxiv.org/pdf/1907.03108v1#page=2) · [Journal version](https://doi.org/10.2140/ant.2020.14.1911)

**Admissibility for the four-cycle.** Over every odd prime field the eight linear factors $x_i-x_{i+1}$ and $x_i+x_{i+1}$ are pairwise nonproportional. Distinct edges have distinct coordinate supports, and on a single edge the two signs differ in odd characteristic. Thus the square-free part is the entire form. If a linear change made it independent of one variable, the degree in that variable would be zero in every transformed factor, since degrees add over an integral domain. A nonzero direction would then be annihilated by all eight original forms. Already the pair of signs on edge $(1,2)$ forces its first two coordinates to vanish, and the pair on $(3,4)$ forces its last two to vanish. This verifies both parts of Condition 1.1, including in primes where some integer values on the box reduce to zero.

Take $q=p$, $\Delta=2$, $D=8$, $n=4$, $r=7$, $\Theta=2$, $B=0$, and $H_i=N$. The side-length condition is $N^2<p^{5/4}$, true eventually for every fixed $C$. Equation (3) gives
$$
\operatorname{tr}(A^4)\ll N^{4-5/14}p^{9/56}(\log p)^5
 \ll_C p^{2-1/56}(\log p)^5 .
\tag{4}
$$
Taking the fourth root proves (1), including a fixed power saving after absorbing the logarithm into any $p^\epsilon$. The product of the two character factors is essential to this proof. Replacing every edge by the difference alone leaves the four-cycle form invariant under simultaneous translation of the four variables, so that form fails this four-variable admissibility test. R213 handles the difference kernel by a separate argument. No trace-function monodromy hypothesis enters (3).

## Consequences for signed deletion

Let $U$ be the part of an actual prime local clique $K$ covered by at most $B$ such images, with $B,C$ fixed, and put $k=|K|$. From (1),
$$
|U|\ll_{B,C} p^{1/2-1/224}(\log p)^{5/4}.
$$
Consequently, when $k\asymp\sqrt p$, the fraction deleted tends to zero. In particular a residual-size test $|K\setminus U|\le(1/2-\kappa)\sqrt p$ with a fixed $\kappa>0$ would already imply $k\le(1/2-\kappa/2)\sqrt p$ eventually.

For the *distinct* signed cubic-trace block $T_{K,U}$ of R212, its entry bound $2\sqrt p$ and the prime clique size bound $k(k+1)\le(p-1)/2$ give
$$
\|T_{K,U}\|_{\rm op}\le\|T_{K,U}\|_F
 \le 2\sqrt{pk|U|}\ll_{B,C}p^{1-1/448}(\log p)^{5/8}.
$$
For a unit top eigenvector $v$ of the centered block $C_{KK}$ with $\lambda_{\max}(C_{KK})\ge c p$ for fixed $c>0$, the R208 row estimate gives $\|v\|_\infty^2=O_c(p^{-1/2})$. Thus $\|v_U\|_2^2\ll_{B,C,c}p^{-1/224}(\log p)^{5/4}$. These conclusions concern actual clique columns. The weighted inequality following (2) itself allows arbitrary support in the root interval. [R208, equations (2)–(3)](gpt-clique-supported-completion-dual-208.md) · [R212 signed deletion](gpt-clique-trace-tail-counts-212.md#a-direct-signed-estimate-on-primes-with-less-coverage)

## Square-order obstruction

Take $q=r^2$ for an odd prime $r$, in either congruence class $1,3\bmod4$. For $a\in\mathbb F_r^\times$, $a^{(r^2-1)/2}=(a^{r-1})^{(r+1)/2}=1$. Hence $K=\mathbb F_r^\times$ is an actual local clique in $\mathbb F_q$. For a given $C>0$ choose roots $1,\ldots,m$, where
$$
m=\min(\lfloor Cr\rfloor,(r-1)/2).
$$
They are nonzero and pairwise non-antipodal. Their squares are distinct vertices of $K$, and for distinct roots both their sum and their difference are in $\mathbb F_r^\times$. At $d=1$ this captures at least $m=(\min(C,1/2)+o(1))\sqrt q$ vertices. The kernel on these representatives is exactly $J_m-I_m$, with top $m-1$ and fourth trace $(m-1)^4+(m-1)$ for $m\ge1$. This prime-square family obstructs both occupancy and the spectral saving if extended to general field orders. The construction uses the subfield and applies also when $-1$ is a nonsquare downstairs. [Square-order control](square-order-control.md)

## Exact finite checks

Here $C=1$. The program builds the two-factor sign matrix and checks each entry against the quadratic character of the physical difference. It finds a largest clique by branching on the remaining vertices. A greedy proper coloring of each candidate set bounds the size of any further clique, so pruning preserves an exact maximum. Each reported root witness is also checked on its physical vertices. The fourth trace is computed as $\sum_{i,j}((A^2)_{ij})^2$ and checked against the direct character sum over all $N^4$ tuples at 229 and 457. All computations use integers or rational numbers. [Replay program](paley-214-quadratic-occupancy.py)

| Prime $p$ | $N$ | Maximum occupancy | $\operatorname{tr}(A^4)$ | One maximizing set of roots |
|---:|---:|---:|---:|---|
| 229 | 15 | 5 | 5,534 | 7, 8, 10, 12, 15 |
| 457 | 21 | 5 | 15,604 | 5, 13, 14, 15, 19 |
| 1009 | 31 | 7 | 54,766 | 7, 11, 13, 14, 22, 26, 28 |
| 4093 | 63 | 8 | 461,710 | 8, 29, 31, 34, 39, 48, 58, 62 |
| 65537 | 256 | 11 | 34,367,424 | 28, 31, 34, 39, 50, 86, 163, 208, 245, 251, 255 |

At 457 the R213 witness $1,2,5,13,14$ also passes. For its fixed $K=\{1,2,8,9,58,65,116,152,262,408\}$, the new search checks all 228 nonzero square multipliers. The maximum is four, attained for example by $d=158$ with physical vertices $\{2,8,58,262\}$. Replaying the original R213 prime routine separately returned its original witness of size five and its fixed-clique maximum four. In the square controls the new checker constructs $\mathbb F_r[u]/(u^2-c)$ for a verified nonsquare $c$, enumerates its nonzero squares and verifies all subfield clique and captured-root edges. At $r=5,7,41,43$ the occupied counts are respectively $2,3,20,21$ and the fourth traces on those representatives are $2,18,130340,160020$.

Run from the checkout root. Both commands completed with exit code zero.

~~~sh
python3 -B research/paley-214-quadratic-occupancy.py
.venv/bin/python -B -c "import runpy; runpy.run_path('research/paley-213-audit-independent.py')['prime_control']()"
~~~

The first command used Python 3.14.5 and the standard library. Its source SHA-256 is 058c51cf253461789fe551e4a1d69e516e041955a9eadd1e1814d8fa06ff5f3e and its stdout SHA-256 is 3411d0318527d51acedaa23048815c23bb1ee837d9cb55b75fc62abe4fc662d0. The second uses the checkout environment with python-flint. The finite maxima concern only the listed primes and lengths.

## Verdict

**No actual prime local clique captures a fixed positive fraction of $\sqrt p$ vertices in a short quadratic image.** The fourth-trace argument gives (1) uniformly in the clique and multiplier for every fixed $C>0$. A bounded union of such images therefore cannot provide the leading vertex or near-top eigenvector mass needed by the deletion strategy. The original signed residual-clique problem, the unrestricted PSD completion saving, and the ordinary prime Lovász theta limit remain open.

A next discriminating decision on the signed route is whether a large repeated quotient forces a nonsquare-row energy gap. Fix $\eta>0$ and restrict to actual residual prime cliques of size $k\asymp\sqrt p$ with $|K\cap aK|\ge\eta k$ for some nonidentity square $a$. For $M_{z,x}=\chi(z-x)$, with all nonsquare rows $z$ and columns $x\in K$, test whether $\lambda_{\min}(M^*M)\ge c_\eta p$ uniformly at large primes (with the size-window constants fixed). A positive answer removes this class of cliques from the near-null search. A cofinal sequence in this class with minimum eigenvalue $o(p)$ supplies actual signed near-saturation by the R208 identity. Divergent normalized quotient energy alone does not give the stated linear-size overlap by the elementary moment bound, so the class with diffuse multiplicities would still require analysis. [R208 nonsquare-row identity and energy restriction](gpt-clique-supported-completion-dual-208.md)
