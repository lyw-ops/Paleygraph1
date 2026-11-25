# R205 — Fractional partial matchings in the local Paley strong square

Researcher assessment, following the R204 acceptance. Write $r=\sqrt q$, $n=(q-1)/2$, $h=n/2$, $Q=(\mathbb F_q^\times)^2$, for odd $q\equiv1\pmod4$. Let $s(t)=\chi(1-t)$, $D_\pm=\{t\in Q:s(t)=\pm1\}$, and $H=P_q[Q]$. The matching conflict graph $J$ has vertices $Q^2$. Its forbidden nonidentity ratios are both punctured axes and $D_+\times D_+$.

There is a field-uniform fractional witness of size
$$
 K=\frac{(r+1)^2}{4}-\frac{r(r+1)}{r^2+3r-2}.
$$
It is feasible even in the nonnegative marginal-constrained program for all sufficiently large eligible fields. Its additive gain over $n/2$ is $r/2+O(1)$. The entire two-parameter sign-class family has optimum $n/2+O(r)$, even with signed, field-dependent coefficients. On unrestricted rows the finite programs distinguish the relaxation from both a matching and the one-letter cap. At 125 the strengthened finite relaxation puts the matching maximum in $[32,52]$. The prime fixed-proportion milestone remains open.

## Signed coupling, products and the overlap restriction

Use the unnormalized Fourier sum on each copy of $Q$. Translation averaging the trace-one PSD theta matrix gives the real difference row $a$, normalized by $a(1,1)=1$. Fourier nonnegativity is necessary and sufficient for PSD. The objective is $\sum a$. Set $P_{ij}=\widehat a(i,j)/n$ for characters $i,j$, with $0$ the trivial character. Both margins of $P$ are identically one exactly when $a$ restricts to the delta function on each axis. Thus the ordinary program maximizes $nP_{00}$ over nonnegative doubly stochastic $P$ with the spatial $D_+\times D_+$ block of its inverse transform zero and the reality symmetry. The entries of $a$ may have either sign. Independent inversions in both coordinates preserve the graph since $s(t^{-1})=s(t)$, as does coordinate exchange. Averaging over these automorphisms permits separate evenness and symmetry of the row.

Polyanskiy's homomorphic product $H\ltimes\overline H$ has a complete first-coordinate equality clique. On the second-coordinate equality axis it forbids only edges in the first coordinate. Away from the axes it forbids precisely the two positive signs. Thus $J$ is the union with the coordinate-transposed product. The isomorphism product $H\diamond\overline H$ also forbids double negatives away from the axes. Its equal-order saturation theorem concerns that larger graph. Polyanskiy's homomorphism implication for saturation concerns the smaller graph. Neither gives the desired identity. The finite strict inequality below rules out the proposed clipped value $\min(n,\vartheta(H)^2)$ even for the ordinary relaxation. This checks the specified product theorems, without a priority claim about all graph-product literature. [Polyanskiy, §3, (33)–(34)](https://people.lids.mit.edu/yp/homepage/data/abmaps.pdf) · [Mančinska, Roberson and Varvitsiotis, Theorem 9.1](https://doi.org/10.1007/s10107-023-01989-7)

For a size-$k$ matching $M$, take $a(t,u)=|M\cap(t,u)M|/k$. Its transform is a squared modulus divided by $k$. If $S$ is the first projection, its first marginal is $|S\cap tS|/k$, since each common row contains exactly one word of each matching. The analogous assertion holds in the columns. Therefore both marginals lie in $[\max(0,2-n/k),1]$. Denote the maximum with these conditions at the row's *actual* sum $k$ and with $a\ge0$ by $K_{\rm ov}$. All three relaxations attain their optima by finite-dimensional compactness for $1\le k\le n$. We have
$$
 \alpha(J)\le K_{\rm ov}\le \vartheta'(J)\le\vartheta(J)
 \le\min(n,\vartheta(H)^2).
$$
Here $\vartheta'$ is the entrywise nonnegative theta number. The last inequality uses $H\boxtimes H\subset J$ and ordinary multiplicativity. In fact the upper marginal bound already follows for signed rows: its one-dimensional transform is $\widehat a(i,0)\ge0$, and its identity value is one. The same argument gives the weaker ordinary lower marginal $2k/n-1$ by separating the marked Fourier mass. The stronger overlap lower bound is nonlinear in $k$. Summing it when $n/2<k\le n$ gives $(k-n)(k-(n-1))\ge0$, so the interval $n-1<k<n$ is infeasible even before inspecting the graph.

## The complete sign-class family

Put $a=A$ on mixed signs, $a=B$ on double negatives, and zero on the forbidden ratios. The value at the identity is one. Allowing separate mixed coefficients leaves the optimum unchanged by coordinate exchange. Write $x_i=\widehat s(i)$ at nonzero characters, where $x_i\in[-r,r]$ is real. At such a character the two indicator transforms are $(x_i-1)/2$ and $(-x_i-1)/2$. At zero they are $h-1,h$ since $\sum_Qs=-1$. Use the linear parameters
$$
 \alpha=(B-2A)/4,\quad \beta=B/4,\quad \gamma=2\beta-\alpha,
 \qquad A=2(\beta-\alpha),\quad B=4\beta .
$$
The complete transform and objective are
$$
\begin{split}
 F(x,y)&=1+\gamma+\beta(x+y)+\alpha xy,\qquad i,j\ne0,\\
 G(x)&=1+(n-1)\alpha-(2n-1)\beta-[(n-1)\beta+\alpha]x,\qquad i=0,\ j\ne0,\\
 k&=1-n(n-2)\alpha+2n(n-1)\beta,\qquad i=j=0.
\end{split}
$$
A finite exact recipe is to maximize $k$ subject to $k\ge0$, $G\ge0$ at the minimum and maximum of the nontrivial spectrum, and $F\ge0$ at the three unordered corners from these two endpoints. All corner pairs actually occur in the Cartesian frequency grid. Bilinear interpolation proves sufficiency, including coincident endpoints by deleting repeated tests. At $q=5$ there are no positive ratios and the redundant mixed coefficient can be discarded. Thus signed, vanishing and nonsymmetric initial mixed parameters do not create extra cases.

### An explicit witness with additive square-root gain

Use $D=r^2+3r-2$ and choose
$$
 \beta=\frac{r+1}{(r-1)^2 D},\qquad
 \alpha=-\frac1{r^2-1}+\frac{2\beta}{r+1}.
$$
Then $F(-r,-r)=G(r)=0$. For $r\ge\sqrt5$, $\alpha<0$, $\beta>0$ and
$$
 (n-1)\beta+\alpha=\frac{(r-1)(r+3)}{2(r+1)D}>0 .
$$
The opposite-sign corner satisfies $F(-r,r)=1+\gamma-\alpha r^2>0$. The other same-sign corner exceeds $F(-r,-r)$ by $4r\beta$. Hence the row is PSD for every eligible field, irrespective of its actual spectrum. Substitution gives precisely $K$ in the opening formula. The mixed and negative coefficients are positive and the two nontrivial marginal values are $hA$ and $(h-1)A+hB$, both $1/2+O(1/r)$. As $2-n/K=O(1/r)$, the strengthened constraints hold for all sufficiently large $q$. This last assertion does require a size hypothesis, e.g. at $q=5$ this particular row fails the overlap lower bound.

For completeness the same witness optimizes the family when PSD is required throughout the full hypothetical interval $[-r,r]$. Indeed take the nonnegative multiples
$$
 y=\frac{(r-2)(r+1)^3}{4D},\qquad z=\frac{(r+2)(r-1)^2}{D}.
$$
Direct expansion gives $k+yF(-r,-r)+zG(r)=1+y+z=K$. This proves the robust optimum and equality whenever the actual nontrivial spectrum contains both endpoints. At every square order covered by the subfield control $q=r^2$, the known one-letter upper cap is $(r+1)^2/4$. The constructed ordinary objective is within $r(r+1)/D<1$ of this value.

### Necessity at the genuine varying spectra

For a nontrivial quotient character $i$, take either full multiplicative lift $\eta$. The two lifts are $\eta,\eta\chi$. The Jacobi sums $J(\eta,\chi)$ and $J(\eta\chi,\chi)$ are conjugate: the Gauss quotient gives their product $G(\chi)^2=q$, and both have modulus $r$. Splitting the square indicator shows $x_i=\mathrm{Re}\,J(\eta,\chi)$. Xi's uniform angular discrepancy $O(q^{-1/4})$ for the fixed quadratic character gives one angle within $Cq^{-1/4}$ of 0 and another within that distance of $\pi$, by taking intervals longer than the absolute error times $2\pi$. Both are good lifts, and the real part loses $O(rq^{-1/2})=O(1)$. Thus the actual nontrivial extrema $m,M$ satisfy $m=-r+O(1)$, $M=r+O(1)$ in every growing sequence of eligible fields. Qualitative two-lift equidistribution alone would give $o(r)$ endpoint errors. [Xi, Theorem 1.1](https://arxiv.org/pdf/1809.04286) · [R199, the two-lift identity](gpt-sparse-character-dual-199.md)

Let $L=\min(-m,M)$, $T=\max(-m,M)$. For large fields the two spatial coefficients both occur and have magnitude at most one by PSD and the unit diagonal, so initially $\alpha,\beta,\gamma=O(1)$. On $[-L,L]^2$ we have $F\ge0$. Evaluating at opposite-sign corners and averaging the two same-sign values gives $|\alpha|L^2\le1+\gamma$, hence $\alpha=O(r^{-2})$. Similarly
$$
 L|(n-1)\beta+\alpha|\le1+(n-1)\alpha-(2n-1)\beta
$$
implies $((n-1)L-(2n-1))|\beta|\le 1+(n-1+L)|\alpha|=O(1)$. Thus $\beta=O(r^{-3})$ and $\gamma=O(r^{-2})$. These estimates include all field-dependent coefficient choices.

More precisely the actual finite family optimum $K_2(q)$ satisfies
$$
                  K_2(q)=\frac{n^2}{T^2}+\frac r2+O(1).
$$
For the upper bound, evaluate $F(x,x)$ at an actual mode with $|x|=T$. This gives $\alpha\ge-1/T^2-O(r^{-4})$. The constraint $G(M)\ge0$ yields
$$
 \beta\le\frac{1+(n-1-M)\alpha}{2n-1+(n-1)M}.
$$
After substitution, the objective has coefficient $-n(n-2)+O(r^3)<0$ on $\alpha$. At its lower estimate the upper expression for $\beta$ is $r^{-3}+O(r^{-4})$, using $T,M=r+O(1)$. The claimed upper bound follows.

For the lower bound take $\alpha=-T^{-2}+C r^{-4}$, $\beta=r^{-3}-C' r^{-4}$ with fixed sufficiently large positive constants in that order. On the square $[-T,T]^2$, $1+\alpha T^2+\gamma-2T|\beta|\ge0$ for large $r$: the first two terms sum to $C T^2 r^{-4}$ and the remaining terms are bounded below by $-O(r^{-2})$ with leading bound independent of $C,C'$. For the mixed mode the minimum is $G(T)$ for large $r$, since $(n-1)\beta+\alpha>0$. In $G(T)$ the terms $1+(n-1-T)\alpha$ equal $1/2+O(1/r)$; the cost from $r^{-3}(2n-1+(n-1)T)$ equals $1/2+O(1/r)$. The $C'r^{-4}$ correction contributes $C'/(2r)+O(C'/r^2)$, so it covers the preceding error with uniform constants. These parameters give the asserted objective and again satisfy the overlap bounds for large fields. In particular $K_2(q)=n/2+\Theta(\sqrt q)$. This excludes any fixed proportional gain from the complete sign-class family even on an unbounded prime subsequence. An estimate for all rows cannot follow from these three eigenvalue polynomials.

## Why control of an average conflict does not suffice

There is a second obstruction which concerns the *constraints*, independent of the restriction on spatial coefficients. Keep the two complete punctured-axis zero conditions and ordinary positive definiteness, but replace all double-positive zeros by their single sum $\sum_{t,u\in D_+} a(t,u)=0$. The resulting signed program has optimum between $n-O(\sqrt q)$ and $n$ on **all** growing eligible odd fields. It cannot distinguish squares from primes at the required scale.

Indeed for the doubly stochastic coupling $P$ above this aggregate is zero exactly when $\sum_{ij}P_{ij}v_i v_j=0$, where $v_0=d=n/2-1$ and $v_i=(x_i-1)/2$ otherwise. Write the $N=n-1$ folded Jacobi arguments on $[0,\pi]$ as $\varphi_1\le\cdots\le\varphi_N$. Each of the two lifts has the same folded argument. Xi's absolute angular discrepancy gives $\varphi_j=\pi j/N+O(q^{-1/4})$ uniformly, also at ties, by taking left and right limits of the empirical distribution. Thus for the reverse indices $j,j^*=N+1-j$, $\varphi_j+\varphi_{j^*}=\pi+O(q^{-1/4})$. As cosine is Lipschitz and $v_j=(r\cos\varphi_j-1)/2$, $v_j+v_{j^*}=O(q^{1/4})$. Choose the permutation fixing the trivial character and reversing these ordered nontrivial frequencies. Its moment is
$$
 M_0=d^2-\sum_{i\ne0}v_i^2+\tfrac12\sum_{j=1}^N(v_j+v_{j^*})^2=O(n\sqrt q).
$$
Parseval gives $\sum_{i\ne0}v_i^2=nd-d^2$, so the first two terms combined are $2d^2-nd=O(n)$. If $M_0\le0$, mix this permutation with the identity (moment $nd>0$) to obtain zero moment at marked entry one. Otherwise interchange the image of the marked row with that of one nontrivial row of the reversing permutation. This decreases the moment by $(d-v_j)(d-v_{j^*})=(1/4+o(1))n^2$ and changes the marked entry to zero. Mixing a proportion $O(\sqrt q/n)$ of this second permutation with the first cancels $M_0$ exactly. Average the coupling over the two independent frequency inversions to guarantee a real inverse transform. This preserves its margins, marked entry and scalar moment. The resulting spatial array can have nonzero entries of either sign in the double-positive block. With entrywise nonnegativity imposed, zero block sum would force every entry there to vanish and this obstruction would not apply.

The aggregate relaxation in fact has a finite closed formula. Let $M_1$ be the sum of products for the reverse ordering of the *entire* adjacency spectrum, including $d$. The rearrangement inequality minimizes the moment at $M_1$ over all permutations, and at $M_0$ if the trivial index must be fixed. For $d>0$ the spectrum is nonconstant with sum zero, so $M_1<0$. The trivial eigenvalue is a maximum, so it can be moved in a minimizing full reversal. Decomposing any doubly stochastic coupling into permutations shows that its moment is at least $P_{00}M_0+(1-P_{00})M_1$. If $M_0>0$, equality at zero moment is obtained by mixing the two minimizing permutations with marked mass $-M_1/(M_0-M_1)$. If $M_0\le0$, the identity mixture above attains full marked mass. (When $d=0$ the moment is identically zero.) The checker encloses both reverse sums after sorting rational lower and upper spectral endpoints. The aggregate optimum is exactly $n$ at every listed order through 49, including both square controls, and lies in $[61.98824,61.98825]$ at 125.

## Certified finite comparisons

Intervals have rational endpoints rounded outwards. The two middle relaxations respectively require entrywise nonnegativity alone and the overlap lower marginals as well. Exact matching values and the augmented-line construction are from the audited R204 result. The square-order one-letter identities give the exact rightmost caps at 25 and 49.

| $q$ | $n/2+1$ | matching | sign-class family | overlap $K_{\rm ov}$ | $\vartheta'(J)$ | ordinary $\vartheta(J)$ | $\min(n,\vartheta(H)^2)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 13 | 4 | 6 | $136/25$ | 6 | 6 | 6 | 6 |
| 17 | 5 | 7 | [6.41137, 6.41138] | 8 | 8 | 8 | 8 |
| 25 | 7 | 9 | $156/19$ | 9 | 9 | 9 | 9 |
| 29 | 8 | 12 | [10.86293, 10.86294] | 14 | 14 | 14 | 14 |
| 37 | 10 | 13 | [11.93744, 11.93745] | [15.31233, 15.31234] | [16.23043, 16.23044] | [16.69972, 16.69973] | 18 |
| 41 | 11 | 13 | [13.73320, 13.73321] | [17.58948, 17.58949] | [18.51982, 18.51983] | [19.47665, 19.47666] | [19.99999, 20] |
| 49 | 13 | 16 | 16 | 16 | 16 | 16 | 16 |
| 125 | 32 | [32, 52] | [37.11393, 37.11394] | [52.77215, 52.77216] | [53.40898, 53.40899] | [58.32508, 58.32509] | 62 |

At 17 an explicit full-size nonnegative array is given over $\mathbb Q(\sqrt2)$, and at 29 an explicit such array has denominator 40000. Their true matching maxima are 7 and 12. Thus even perfect fractional overlap marginals permit a strict integer gap. At 37, 41 and 125 both strengthening steps give strict separations. At 125 the ordinary dual alone bounds the matching by 58, the nonnegative dual alone by 53, and overlap by 52. The R204 integer lower endpoint 32 persists. R203 bounds the larger class of all two-letter codes over growing eligible fields by $n+(32+o(1))\sqrt q$; the projection inequalities used here require injectivity. [R203 acceptance](round-203-acceptance.json) The unrestricted *two-letter* code upper bound 67 from the rational 125 one-letter table remains a separate statement. [R204 matching acceptance](round-204-acceptance.json) · [R204 independent full-matching exclusion](native-claude-audit-204.md) · [R194 one-letter table](paley-194-nsuniv-table.csv) · [Square control](square-order-control.md)

**Replay.** From the checkout root run:

    .venv/bin/python -B research/paley-205-conflict-check.py

The optional positional argument selects orders, e.g. append 125 for that row only. The checker uses the integer finite-field multiplicative orbit from the R204 audit checker and the rational Machin/Taylor cosine bounds and one-letter solvers from the repository's theta.py. The latter one-letter bracket uses $\vartheta(H)\vartheta(\overline H)=n$. No saved numerical row or LP solver tolerance is trusted as a certificate.

In detail, separate field Frobenius powers and multiplicative inversions act in each coordinate, followed by coordinate exchange. The checker constructs their actual position and frequency orbits by acting on the cyclic exponents. Each variable $z_j$ is the common entry per position in its orbit. Each Fourier coefficient is $1+\sum F_{ij}z_j$ with $F_{ij}$ the sum of the corresponding cosines, enclosed using integer arithmetic at scale $10^{12}$. The objective is $1+\sum c_j z_j$, where $c_j$ counts positions. The grouped orbit LP uses every orbit of every allowed pair, and one representative per frequency orbit. Cardinality, support and all signs are inherited from the full field enumeration. At 125 independent Frobenius and inversion make a dense $3844$-variable program unnecessary.

For a primal candidate the rounded row is divided by a denominator large enough that the outward lower bounds on all Fourier coefficients are nonnegative. In the overlap case the checker verifies the two integral polynomial inequalities $u\le e$ and $u(e+g)\ge 2e(e+g)-ne^2$ for each integer marginal numerator $u$, with row denominator $e$ and total off-origin numerator $g$. For $u\ge0$ these impose the full required marginal interval at the repaired objective $1+g/e$. The unit diagonal and required zeros survive repair. The isolated endpoint $k=n$ is handled directly for the listed full-size arrays. At 17 the checker tests all Fourier modes in exact quadratic arithmetic. At 29 it checks the rational margins exactly, then bounds every nonaxial eigenvalue outwards. Axial eigenvalues are exactly zero, except at the doubly trivial character. In the two square cases the exact matching and ordinary one-letter cap also enclose both full relaxations at the same integer.

For duals, write a relaxation as maximizing $1+c\cdot z$ with $Az\le b$. For any rational nonnegative vector $y$, every feasible $z$ satisfies $1+c\cdot z\le 1+y\cdot b+(c-A^\top y)\cdot z$. Use $|z_j|\le1$ (or $0\le z_j\le1$ in the nonnegative case) to bound every residual term by integer interval arithmetic. A penalized slack used for proposing dual coefficients is zero for every true candidate. The overlap upper proof first tests the fixed lower bound at a trial $t$, valid for all actual $k\ge t$. It then tightens the hull of the remaining possible optimal values using a secant of $2-n/k$ on a verified enclosing interval: this lies below the true concave function, so the resulting linear inequality is necessary throughout that interval. Tangents give inner approximations for candidate discovery. Regardless of how a candidate was found, every reported overlap lower endpoint undergoes the exact polynomial test at its own objective. This avoids assuming that interpolation with a delta row preserves overlap feasibility.

## Implications and next decision

By transitivity $\vartheta(\overline H)=n/\vartheta(H)$. Any signed row of objective $k$ gives $\vartheta(\overline H)\le n/\sqrt k$. A uniform prime lower bound $(1/2+\varepsilon)n$ would therefore give the ratio bound $\sqrt{(1-1/p)/(1+2\varepsilon)}$ relative to $\sqrt p$. The explicit $K$ falls strictly below $(r+1)^2/4$, giving only $n/\sqrt K=r-1+O(1/r)$; the known one-letter ceiling is already $r-1$. Even when an actual finite spectrum improves the explicit witness, the proved $O(\sqrt q)$ additive ceiling precludes uniform proportional gain from this sign-class family.

For an unrestricted signed witness the outstanding task is a prime-specific doubly stochastic coupling with $P_{00}\ge1/2+\varepsilon$ and exact cancellation of **every** double-positive inverse Fourier coefficient. The aggregate construction shows why one scalar cancellation supplies insufficient information even asymptotically. A concrete way to pursue different information is to retain several dependent positive-ratio tests with an independently proved simultaneous coupling, or use a separating dual involving multiple such tests. The exact finite separations show that importing a one-letter optimum via the clipped strong-square upper bound does not solve this coupling. There is no new large-prime matching lower bound here, no unbounded-prime obstruction for the unrestricted signed program, and no resolution of the ordinary theta limit or free-completion limsup.
