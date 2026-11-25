# Round 208. Clique-supported duals of the free codegree completion

GPT research worker, thread `01a21394-700d-7122-b3ad-7cd35cb8cf84`. Ordinary mathematical deductions and finite certificates.

**Result.** If the clique subclass approaches the threshold at eligible primes, its supporting cliques have size between $(1/2-o(1))\sqrt p$ and $(1/\sqrt2+o(1))\sqrt p$, and their **multiplicative energy divided by the square of their size tends to infinity**. In particular cliques with any fixed bound on that ratio have a uniform proportional gap for arbitrary signed weights. At $25,125,41,97,401$ the entire cone of clique mixtures scores strictly less than the full dual; at $49$ an alternating vector on four vertices attains the exact full optimum. The question for all prime cliques is open.

## 1. Which dual is being tested

Let $q\equiv1\pmod4$ be an odd prime power, $Q=(\mathbb F_q^\times)^2$, $n=(q-1)/2$, $A_{xy}=1_{\{x-y\in Q\}}$ on $Q$, $d=(q-5)/4$, $h=d-d^2/n$, $C=A^2-(d^2/n)J-hI$, $E=A\circ C$. The full primal minimizes $c$ over real symmetric $R$ with $cI-R\succeq0$, zero diagonal, and $R=C$ on edges. Its dual maximizes $\langle E,Z\rangle$ subject to $Z\succeq0$, $\operatorname{tr} Z=1$, and $Z=0$ at each nonedge off the diagonal. Primal strong feasibility follows by fixing any completion and taking $c>\lambda_{\max}(R)$. Every feasible dual gives a lower bound on the primal optimum $c_{\rm free}$.

For a unit vector $v$ supported on a clique $K$, $vv^*$ is feasible in the Hermitian version. Its real part is real feasible with the same objective since $E$ is real symmetric. Multiplying all labels by a member of $Q$ preserves adjacency and $C$; the average of $vv^*$ under this group action is a feasible circulant dual with objective $v^*C_{KK}v$ with $v$ restricted to $K$. Here $E_{KK}=C_{KK}$ including the zero diagonal. Conversely every trace-one sum of clique-supported positive semidefinite blocks decomposes spectrally into a convex combination of normalized rank-one clique terms. If circulant, it equals the same combination after averaging the terms. Consequently the optimum of this convex class is
$$
        c_{\rm cl}(q)=\max_{K\text{ maximal clique}}\lambda_{\max}(C_{KK})
                    \ \le\ c_{\rm free}(q).
$$
Extension of a clique by zero padding justifies “maximal”. Real eigenvectors attain each top eigenvalue; equivalently, writing $v=u+iw$ gives the sum of the two real quadratic forms. Shifts here always mean multiplication by an element of $Q$, or addition of an exponent in cyclic coordinates. R195 maximized a different functional on this cone.

## 2. An exact non-square restriction and the size test

Write $N=\mathbb F_q^\times\setminus Q$, $M_{t,x}=\chi(t-x)$ for $t\in N,x\in Q$, $s=\sum_xv_x$, and $h_*=q/8+7/8+1/n$. Every unit vector on a clique satisfies
$$
       h_*-v^*Cv=(1+1/n)|s|^2+\tfrac14\|Mv\|_2^2.                 \tag{1}
$$
Indeed on a distinct edge $x,y$, the R201 expansion and R207 cubic-sum identity give
$$
 C_{xy}=\tau(y/x)/8-b,\qquad b=3/4+1/n,\qquad
 \tau(y/x)=\sum_t\chi(t)\chi(t-x)\chi(t-y).
$$
Scaling $t$ by $x\in Q$ explains the last identity. For diagonal $x=y$ the last sum equals $-\chi(x)=-1$. Put $f(t)=\sum_x\chi(t-x)v_x$. By the elementary correlation of two quadratic characters, $\sum_{t\in\mathbb F_q}|f(t)|^2=q-|s|^2$. Since $f(0)=s$, the difference between its square and non-square energies is $q-2|s|^2-2\|Mv\|^2$. Inserting the corrected diagonal in $v^*Cv$ gives (1).

The Hasse bound gives $D_q=\sqrt q/4+b$ as an absolute upper bound for each off-diagonal edge entry. The triangle inequality gives
$$
     v^*Cv\le D_q(\|v\|_1^2-1)\le D_q(k-1),\qquad k=|K|.           \tag{2}
$$
There is also a slightly tighter version $v^*Cv\le(\sqrt q/4)(\|v\|_1^2-1)+b(1-|s|^2)$, since the constant offset contributes exactly $-b(|s|^2-1)$. Thus cost at least $(1/8-\delta)q$ requires $k\ge 1+4((1/8-\delta)q-b)/\sqrt q$ and the same lower bound on $\|v\|_1^2$. For $p$ prime Hanson–Petridis Corollary 1.5 applied to $K\cup\{0\}$ gives $k(k+1)\le(p-1)/2$. Their upper coefficient $1/\sqrt2$ exceeds the necessary $1/2$; combining it with a uniform bound $k\le(1/2-\epsilon)\sqrt p$ would require a new prime Paley clique bound. For each $U\subseteq K$ of size $u\ge1$, their Theorem 1.2 likewise gives $(u+1)(u+|N_H(U)|)\le n$ for its simultaneous open local common neighborhood. Inserting just the guaranteed $k-u$ clique neighbors gives $(u+1)k\le n$, strongest at $u=k$; it supplies no lower estimate on the *weighted* energy in (1). [Hanson and Petridis, Theorem 1.2 and Corollary 1.5](https://arxiv.org/abs/1905.09134)

For a prime there is an exact rank distinction. Restricted to any proper subset of columns $K\subsetneq Q$, $M_K$ has full real column rank. In fact a column relation over $\mathbb F_p$, with coefficients $a_x$, makes $P(T)=\sum_{x\in K}a_x(T-x)^n$ zero on all $n$ nonsquares by Euler's criterion. Hence $P=c(T^n+1)$, including $c=0$. For $1\le j\le n-1$ all $\binom{n}{j}$ are nonzero mod $p$, so $\sum_xa_x x^j=0$. The first $|K|$ equations form a Vandermonde times a nonzero diagonal. This gives a nonzero integer minor also in characteristic zero. For nonempty $K$, $M_K^*M_K$ is an integer positive definite matrix with determinant at least one, and all its eigenvalues are at most $p$ by the full-field energy calculation. Thus $\|M_Kv\|^2\ge p^{1-k}$. This distinguishes exact support from a uniform loss of order $p$. At $q=r^2$, $r$ any odd prime power, take $K=\mathbb F_r^\times$ and its unit indicator. Every nonsquare $t\in\mathbb F_{r^2}$ lies outside the subfield; the function $x\mapsto\chi_{r^2}(t-x)=\chi_r((t-x)(t^r-x))$ sums to $-1$ over the subfield since the quadratic has nonzero discriminant. Its term at $x=0$ is $-1$, so $Mv=0$. Since $|s|^2=r-1$, (1) gives $v^*Cv=h_*-(q+1)/(r+1)$. The quotient by $q$ tends to $1/8$ in both classes $r\equiv1,3\pmod4$. This agrees with the full-free primal $C-B$ of R201 giving $c_{\rm free}\le h_*$.

## 3. An arithmetic restriction without optimizing a vector

For a clique $K$ define $m_K(a)=|K\cap a^{-1}K|$ on $Q$ and the multiplicative energy
$$
       {\cal E}_\times(K)=\sum_{a\in Q}m_K(a)^2
         =|\{(x,y,z,t)\in K^4:y/x=t/z\}|.
$$
At each eligible prime, a witness on $K$ can be replaced by a top eigenvector of its block, whose objective is at least as large. If $\lambda=\lambda_{\max}(C_{KK})>0$, the eigenvalue equation and the edge bound give
$$
       \|v\|_\infty\le D_p\sqrt{k}/\lambda.                           \tag{3}
$$
Set $w_j=|\widehat v(j)|^2/n$, with $\widehat v(j)=\sum_{x\in Q}v_x\overline{j(x)}$. The inverse transform of $nw_j$ is $a\mapsto\sum_x\overline{v_x}v_{ax}$ up to inversion. Plancherel and the triangle inequality yield
$$
           n\sum_jw_j^2
           =\sum_{a\in Q}\left|\sum_x\overline{v_x}v_{ax}\right|^2
           \le\|v\|_\infty^4\,{\cal E}_\times(K).                    \tag{4}
$$
Let $X_j=\widehat{\chi(1-\cdot)}(j)/\sqrt p$ on $Q$. The clique dual's nonedge coefficients vanish, so the spectrum of the completion $C-B$, $B=J-I-A$, in R201 gives exactly
$$
 \frac{h_*-\lambda}{p}=\frac{p+1}{2p}w_0+
                     \frac14\sum_{j\ne0}w_j(1-X_j^2)
                 \ \ge\ \frac14\sum_jw_j(1-X_j^2),                  \tag{5}
$$
where $X_0=-1/\sqrt p$. For each fixed $0<e<1$, the set $F_e=\{j:1-X_j^2<e\}$ has asymptotic density $(2/\pi)\arcsin\sqrt e$ on all characters. This uses only the full-character arcsine marginal in R23/R202. It is applied at fixed $e$ before the field grows.

Suppose $\lambda/p\to1/8$. Equation (5) gives $w(F_e)\to1$ for each $e$. From $w(F_e)^2\le(|F_e|/n)\,n\sum_jw_j^2$ and the absence of arcsine atoms at the two ends, $n\sum_jw_j^2\to\infty$. But (3), (4) and $k(k+1)\le(p-1)/2$ show
$$
       n\sum_jw_j^2\le(16+o(1))\,\frac{k^4}{p^2}
                          \frac{{\cal E}_\times(K)}{k^2}
                     \le (4+o(1))\,\frac{{\cal E}_\times(K)}{k^2}. \tag{6}
$$
Thus near-saturation forces unbounded normalized multiplicative energy. The conclusion applies also to the original containing clique if a witness that is not an eigenvector was used: replace it inside that same block and use the common $h_*$ upper bound. Bounded multiplicity of every nonidentity quotient is one sufficient example of bounded normalized energy, since $\sum_a m_K(a)=k^2$ and $m_K(1)=k$.

There is an explicit fixed loss. For every $M\ge1$ restrict to cliques with $\mathcal E_\times(K)\le Mk^2$. On those with $\lambda\ge p/9$, (3)–(4) give $n\sum_jw_j^2\le8M$ eventually since $(9/4)^4/4<8$. Take $e=\sin^2(\pi/(128M))$. The density of $F_e$ tends to $1/(64M)$, so eventually it is at most $1/(32M)$ and $w(F_e)\le1/2$. By (5),
$$
      \limsup_{p\to\infty}\ \max_{K:\ {\cal E}_\times(K)\le M|K|^2}
              \lambda_{\max}(C_{KK})/p
              \le 1/8-\tfrac18\sin^2(\pi/(128M)).                   \tag{7}
$$
The discarded $\lambda<p/9$ already obey the bound. This applies to signed weights, and convex mixtures of any such atoms preserve the upper bound. The subfield clique has $\mathcal E_\times(K)=k^3$, displaying the opposite energy regime. No prime bound on $\mathcal E_\times(K)/k^2$ for cliques in the necessary size window follows from the arguments here. The two-ended mass reformulation alone adds no estimate after this point.

### A closure test for structured supports

Suppose the set of pointwise squares $K^{(2)}=\{x^2:x\in K\}$ is itself a clique. For distinct $x,y\in K$ with $x\ne-y$, the identity $x+y=(x^2-y^2)/(x-y)$ gives $\chi(x+y)=1$. If $p\equiv1\pmod8$, the values $2x$ are also squares, so $K\cup(-K)$ is a clique. Applying Hanson–Petridis after adjoining zero gives
$$
       (2k-i)(2k-i+1)\le n,\qquad i=|K\cap(-K)|.
$$
In particular a near-saturating such clique must have $i\ge(1-1/\sqrt2-o(1))\sqrt p$. For a coset in $Q$ of an odd-order subgroup which is a clique, $K^{(2)}$ is a square-multiple translate of $K$ and $i=0$. Therefore on primes $p\equiv1\bmod8$ **all signed vectors on these cosets** have normalized limsup at most $1/(8\sqrt2)$ by the tighter bound after (2). The elementary quotient identity also appears in V. Lev's observation on subgroup cliques; the application here is to the clique-supported completion objective. [Lev, subgroup cliques question and cyclotomic observation](https://mathoverflow.net/questions/180697/subgroup-cliques-in-the-paley-graph)

At $p\equiv5\bmod8$, any clique in $Q$ has $K\cap(-K)=\varnothing$ because $2x$ is a nonsquare. Under the same square-image hypothesis, the $2k$ vertices in $K\cup(-K)$ have all differences square except the $k$ antipodal pairs. The ambient sign matrix $(\chi(x-y))_{x,y\in\mathbb F_p}$, of operator norm $\sqrt p$ by its square $pI-J$, has Rayleigh quotient $2k-3$ on their unit indicator. This forces $k\le(\sqrt p+3)/2$, reaching only the necessary leading constant. Neither square-image closure nor an odd-order coset representation is entailed by high multiplicative energy.

## 4. Finite comparisons

The entries in the last two columns are integer endpoints of **closed outward intervals in units of $10^{-8}$**, for optima divided by field order. Counts cover every maximal clique, with orbits only under the cyclic group of square multipliers. A size followed by its parenthesized multiplicity denotes the number of orbits of that size.

| $q$ | All maximal cliques | Sizes (number of translation orbits) | $c_{\rm cl}/q$ | $c_{\rm free}/q$ |
|---:|---:|---|---:|---:|
|25|15|2 (1), 4 (1)|[8333333,8333334]|[10999999,11000001]|
|49|34|4 (2), 6 (1)|[6207482,6207483]|[6207482,6207483]|
|125|1364|4 (5), 5 (3), 6 (14)|[3184184,3184185]|[5841791,5841792]|
|41|25|4 (2)|[5000000,5000001]|[7279404,7279405]|
|97|1152|4 (11), 5 (14)|[7237972,7237973]|[8042790,8042791]|
|401|504500|4 (13), 6 (1866), 7 (576), 8 (74)|[4569282,4569283]|[7256790,7256791]|

For squares $25,49$ the specified subfield indicator scores exactly $-1/100,19/1176$ after dividing by $q$. At $49$ both optima instead equal $73/1176$ exactly. In the generator coordinates of the replay, on $K=\{0,6,12,18\}\subset\mathbb Z/24$ the block of $nC$ has first row $(0,-25,23,-25)$, and the alternating unit vector has eigenvalue $73$ there. A matching completion has row $nR$ agreeing with $nE$ everywhere on the diagonal and edges, assigning values $(-1,-9,-9,23,-1,-9)$ on the nonedge representatives $(2,3,5,9,10,11)$ and on their inverses. Its exact polynomial is
$$
       \det(xI+73I-nR)=x^{13}(x+216)(x+192)^2(x^2+288x+16128)^4.
$$
The real symmetric slack has no negative eigenvalue since this polynomial is positive for every $x>0$. Thus the signed vector provides a dual lower bound matching a full primal upper bound. The equality of objectives here establishes no common cone representation. The strict gaps at the five other orders do separate the feasible cone of clique mixtures from the full trace-one cone for this objective, including the nonsquare extension $125$.

**Replay from the checkout root**

    .venv/bin/python -B research/paley-208-clique-check.py

The checker uses the exact R194/R201 sign row and circular codegrees. The neighbor sets are built from the sign mask, so an edge with zero centered codegree would still be an edge. Pivoted Bron–Kerbosch starting at the exponent zero visits all maximal cliques through that vertex. Every orbit intersects this list. Rooting at each vertex of a representative produces all the rooted translates, and orbit–stabilizer gives orbit size $n$ times their distinct count divided by the clique size. The script checks cliquehood, maximality, disjoint rooted orbit coverage and the integrality of these sizes. For each orbit separately it brackets the largest eigenvalue of its integer block $nC_{KK}$ by testing positive definiteness of $tI-nC_{KK}$ at adjacent rational endpoints with fraction-free elimination. Sylvester's criterion makes this valid for multiple or exact endpoint eigenvalues. Floating eigenvalues only propose the starting tick. For the full optimum it re-runs R201's free-column certifier, with a rational primal row bounded by the all-mode Arb DFT from above and an exactly supported, PSD-repaired, trace-normalized rational dual bounded from below. The $49$ identity also has the integer proof above.

**Dependencies.** R201, *The two-parameter codegree completion reaches the threshold*, formulas (1)–(3), supplies the completion and its eigenvalues. R207, *A dense polynomial in nonedge codegrees still costs $q/8+o(q)$*, supplies the off-diagonal cubic-sum identity from R6. R202 and its audit give the Fourier dual normalization, and R23, *The first graph shapes on Paley localization*, supplies the full-character Jacobi marginal. R195 distinguishes the theta objective on clique-decomposable matrices. The R206 simultaneous common-neighbor bound uses Hanson–Petridis Theorem 1.2. The checker imports the archived R201 checker, which loads the R194 field implementation. No stored floating spectrum or table serves as certificate.

## Verdict

**Inconclusive for all eligible primes.** Equations (2) and (6) are simultaneous necessary size and unweighted multiplicative-energy restrictions for any cofinal sequence of clique-supported witnesses. Equation (7) gives uniform slack at each fixed normalized-energy budget. Square-image closure gives a separate exclusion for odd-order coset cliques at primes $1\bmod8$. The exact prime rank test supplies a pointwise separation from a zero non-square transform; the smallest-singular-value estimate obtained from it decays with $k$. Neither excludes large, high-energy, general prime cliques. Convexification cannot improve the single-block maximum. A cofinal sequence attaining $1/8$ here would squeeze the unrestricted optimum to $1/8$ along it; a future gap for the entire clique class would still leave the unrestricted dual open.

A discriminating next test is to bound the second moment of quotient multiplicities $\sum_{a\ne1}|K\cap aK|^2$ by a constant multiple of $k^2$ **only for prime local cliques with $k\ge(1/2-\epsilon)\sqrt p$**, for some fixed $\epsilon>0$. With (2) on smaller cliques and (7) on this class, success would exclude every clique mixture uniformly without proving a smaller Paley clique bound. A cofinal failure would produce actual square-root-size high-energy cliques for the non-square transform (1) to test; failure of the energy bound alone gives no spectral witness. The assignment does not supply this combinatorial estimate. The prime free-completion saving and the ordinary theta limit remain open.
