# Round 202. Sparse positional changes in the centered codegree completion

Let $q$ be an odd prime power with $q\equiv1\bmod4$, let $Q=(\mathbb F_q^\times)^2$, and put $n=(q-1)/2$. Use the plus adjacency $A$, minus adjacency $B=J-I-A$, degree $d=n/2-1$, and centered residual $C=A^2-(d^2/n)J-hI$, where $h=d-d^2/n$. Write $E=A\circ C$ and $F=C-E$. Define $c_s(q)$ as the infimum of $\lambda_{\max}(E+tF+bB+D)$, where the row of the real inversion-even circulant $D$ is supported on a union of at most $s$ inversion orbits among the nonedges. Locations, entry magnitudes and $t,b\in\mathbb R$ are optimized separately at each field. An order-two position counts once.

**Theorem.** Along every growing sequence of eligible fields, if $s=o(\sqrt q)$, then
\[
                         c_s(q)/q\longrightarrow 1/8.                 \tag{1}
\]
For every $\delta>0$ there are $c_\delta>0$ and $q_\delta$ such that every completion costing at most $(1/8-\delta)q$ at $q\ge q_\delta$ differs from **every** two-parameter completion on at least $c_\delta\sqrt q$ nonedge inverse pairs in its row. This last assertion concerns circulant completions of the specified data. It describes a necessary condition for a fixed saving by this certificate.

## Sources and overlap

R201 supplies the matching primal, two global slopes and their four limiting corners. R6 and R23 derive the Jacobi and Legendre trace laws. R53 used a tilted Jacobi seed and near-square-root frame sizes for a tail packing subject to positive-semidefinite inequalities. R84 used a flat inverse transform for a fixed expression, and the R197 audit checked the full-character convolution calculus. Here we use simultaneous Jacobi–Legendre tilts, enforce **exact zeros** at all selected positions and cancel both global slopes. R199 budgets multiplicative Fourier characters in a masked theta row. Its variables count a different resource. Searching the archive for sparse corrections, nonedge positions and support on inverse pairs located R201's two global columns and free square control, but no positional-budget result for this completion. R49 already treats the separate Ford application to the lower-side pentagon. [R201](gpt-codegree-completion-test-201.md) · [R23](parallel-graph-shapes-23.md#classical-independence-of-the-first-two-matrices) · [R53](astra-tail-53.md#what-a-local-upper-tail-packing-can-and-cannot-see) · [R84](astra-complement-84.md#the-leading-correction-under-common-translation) · [R197 audit](native-claude-review-iteration-parity-197.md) · [R199](gpt-sparse-character-dual-199.md) · [R49](astra-odd-49.md)

## 1. The two slopes on the full character group

Use $\widehat f(k)=\sum_{a\in Q}f(a)k(a)$, and let $\mathbb E$ denote uniform average on **all** $k\in\widehat Q$, of size $n$. Put $\sigma(a)=\chi(1-a)$, $X=\widehat\sigma/\sqrt q$, $T=2X^2-1$, $Y=\widehat{\sigma\,\mathcal F^{-1}T}$, and $Z=Y+2X/\sqrt q$. Here $\chi$ is the field's quadratic character with $\chi(0)=0$. The full-character law of $(X,Z)$ converges to the product law of $\operatorname{Re}u$ and $(\operatorname{tr}g_1+\operatorname{tr}g_2)/2$ for independent Haar $u\in U(1)$ and $g_1,g_2\in SU(2)$. Its support is $[-1,1]\times[-2,2]$. Both coordinate bounds hold at every finite-field mode, including exceptional ones. For $Z$ use the exact Legendre formula below and the dimension-two bound on each Mellin trace. This is R23's full-character calculation, with the fixed-test estimates across varying fields in R6; its all-character version uses the unpushed sheaves. Katz's product group applies because $-1$ is square. The mixed fixed moments come from the two $SL_2$ factors in the derived group; the remaining pure Jacobi moments are the circle moments. [R6](parallel-witness-6.md#the-four-coordinates-have-independent-limiting-support) · [R23](parallel-graph-shapes-23.md#classical-independence-of-the-first-two-matrices) · [Katz, Theorem 15.2](https://web.math.princeton.edu/~nmk/mellin331.pdf) · [Xi, Theorem 1.1](https://arxiv.org/pdf/1809.04286)

Let $H=C-B=E+F-B$. By R201 equations (1)–(2), for all modes,
\[
 V_1=\widehat F/q=(T-Y+3/q)/16+(1/2-1/n)\widehat B/q,\quad
 V_2=\widehat B/\sqrt q,\quad L=\widehat H/q.
\]
At $k\ne0$ these obey
\[
 (V_1,V_2,L)
   =\big((2X^2-1-Z)/16,-X/2,(2X^2-1)/8\big)+O(q^{-1/2}) .       \tag{2}
\]
Indeed $\widehat B=(-1-\sqrt qX)/2$ there and $\widehat H=qT/8+7/8+1/n$. At the trivial character $\widehat B=n/2$ and $\widehat H=-h-n/2$. Thus $V_1,L$ are bounded on all modes, while $|V_2(0)|=O(\sqrt q)$ and $\mathbb E|V_2|=O(1)$. A density bounded for a fixed test gives mode zero only $O(q^{-1/2})$ contribution to each normalized slope or objective. Taking $H$ as a permitted primal gives $c_s(q)\le q/8+7/8+1/n$ for every budget. [R201 exact identities](gpt-codegree-completion-test-201.md#ordinary-proof)

## 2. Uniformly small positional coefficients at every nonidentity point

For every fixed real polynomial $P$ in two variables,
\[
 \sup_{a\in Q,\ a\ne1}
 \left|\mathbb E_k\big[P(X_k,Z_k)\,\overline{k(a)}\big]\right|
                  \le C_P/\sqrt q .                                 \tag{3}
\]
The supremum here includes field-dependent $a$ and $a=-1$. We give the deduction since the unweighted joint law by itself only handles the coefficient at $a=1$.

Lift $k$ to a character $\alpha$ of $\mathbb F_q^\times$. For $P$ linear in $X$, use the half-sum of $J(\alpha,\chi)/\sqrt q$ and $J(\alpha\chi,\chi)/\sqrt q$. This is exact by the indicator of $Q$, and the two summands are Mellin traces of the weight-zero shifted Kummer object for $\chi(1-x)$ and its quadratic $x$-twist, up to the common sign/normalization. For $Z$ use the exact half-sum of the Mellin traces of $N=\operatorname{TwLeg}(1)[1]$ and $N\otimes\mathcal L_{\chi(x)}$ at $\alpha$. R6 equation (4) accounts for the $2X/\sqrt q$ correction on all modes. Consequently a monomial in $(X,Z)$ is a fixed linear combination of products of Mellin traces on the full group. The four starting objects are pure of perverse weight zero, arithmetically semisimple, tame, and lisse off $1$ inside $\mathbb G_m$. They have bounded generic ranks and convolution dimensions independent of the field.

Outside the bad characters for the direct sum, these products are Mellin traces of their middle convolutions, by the good-character tensor fiber functor. The number of bad characters is at most twice the generic rank of the generating direct sum. For each fixed word, the raw product and its convolution trace at the bad characters are individually bounded by the product of the convolution dimensions by Lemma 2.1 and the compact-support weight bound. Inserting the unit-modulus factor $\overline{\alpha(a)}$ changes none of the errors. Thus the exceptional contribution to the uniform full-group average is $O_P(1/q)$. [Katz, Chapters 1–2, Corollary 4.2 and proof of Theorem 7.3](https://web.math.princeton.edu/~nmk/mellin331.pdf)

Orthogonality on the full group converts that weighted average of each convolution trace into its positional perverse trace at $a$. Since $a\in Q$, $\alpha(a)=k(a)$ for both lifts. A fixed convolution word is lisse outside $1$ by iterating Katz's Lemma 19.5 with a fresh tame factor first. In particular a punctual constituent can occur only at $1$. Generic rank is uniformly bounded at fixed word length by Katz's Theorem 27.2,
\[
 r(M\star N)\le d(M)r(N)+r(M)d(N),
\]
with multiplicative convolution dimensions $d$. On the lisse locus the underlying sheaf has weight $-1$, giving absolute trace at most its rank divided by $\sqrt q$. The constant monomial is the punctual unit. These observations prove (3). Full-character averaging matters: an even-mode density by itself has positional coefficient at $-1$ equal to its total mass. In the full-group calculation there is neither a squaring pushforward nor any multiplicative translate of a generating singularity. [Katz, Lemma 19.5 and Theorem 27.2](https://web.math.princeton.edu/~nmk/mellin331.pdf) · [R197 audit, fixed-expression estimates](native-claude-review-iteration-parity-197.md) · [R84, related nonidentity bound](astra-complement-84.md#the-leading-correction-under-common-translation)

## 3. Erase the chosen positions and cancel the global slopes

Fix a sign pair $(\epsilon,\eta)$ and an integer $m\ge1$. Use the nonnegative spectral density with uniform mean one
\[
 h(k)=\frac{P(X_k,Z_k)}{\mathbb E P(X,Z)},\qquad
 P(x,z)=\left(\frac{1+\epsilon x}{2}\,\frac{2+\eta z}{4}\right)^m.
\]
For fixed $m$, the denominator tends to a positive Haar moment. Thus $\|h\|_\infty=O_m(1)$ eventually and (3) holds for $h$ with a constant depending only on $m$ (take the maximum over the four sign pairs). For the limiting law tilted by $P$, letting $m\to\infty$ concentrates at $(\epsilon,2\eta)$. On the complement of any neighborhood the base of the power has maximum $c<1$; a smaller neighborhood of positive mass has base greater than $(1+c)/2$. The mass ratio therefore vanishes. It follows from (2), including the separate zero-mode error, that by first choosing $m$ and then taking $q$ large, $\mathbb E[h(V_1,V_2,L)]$ is as close as desired to
\[
           v_{\epsilon,\eta}=\big((1-2\eta)/16,-\epsilon/2,1/8\big).
                                                                    \tag{4}
\]

Now let $U$ be any chosen union of nonedge inverse pairs, with $|U|\le2s$ and $1\notin U$. Define
\[
 h_a=\mathbb E_k h(k)\overline{k(a)},\quad
 D_U(k)=\sum_{a\in U}h_a k(a),\quad
 e_U=\sum_{a\in U}|h_a|,\qquad h^U(k)=\frac{h(k)-D_U(k)+e_U}{1+e_U}.
                                                                    \tag{5}
\]
Inversion-evenness and reality of $X,Z$ give those symmetries for $h,D_U,h^U$; a singleton occurs only once in the sum. Orthogonality shows that $D_U$ has zero mean and removes exactly the indicated coefficients of $h$. Since $|D_U|\le e_U$, the new density is nonnegative, of mean one, and still has exact positional zeros on all of $U$. The constant correction has no nonidentity coefficients. The estimates
\[
 e_U\le 2C_m s/\sqrt q,\qquad
 \|h^U-h\|_\infty\le (2+\|h\|_\infty)e_U
\]
hold for all choices of $U$. Since $\mathbb E(|V_1|+|V_2|+|L|)=O(1)$, the changes in both mean slopes and in the objective are $O_m(s/\sqrt q)$. This also controls the large trivial value of $V_2$. We do not need a pointwise bound on that slope.

For any desired objective error $\rho>0$, first choose $m$ sufficiently large and $q$ sufficiently large for (4). For every $s=o(\sqrt q)$ the four repaired points then have first two coordinates close enough to the four corners of $[-1/16,3/16]\times[-1/2,1/2]$ that their convex hull contains zero in its interior; for instance, Euclidean corner errors $<1/32$ suffice by support functions. Arrange also that all four third coordinates exceed $1/8-\rho$. For each actual $U$ take a convex combination of the four actual $h^U$ which puts the two actual mean slopes **exactly** at zero. All constructed positional zeros persist. The resulting probability $w(k)$ is this combined density divided by $n$. It annihilates $\widehat F,\widehat B$ and the Fourier transform of any real inversion-even positional perturbation supported in $U$. Therefore, for unbounded field-dependent parameters and perturbation amplitudes,
\[
 \frac{\lambda_{\max}(E+tF+bB+D)}q
 \ \ge\ \sum_k w(k)\frac{\widehat H(k)}q
 \ \ge\ 1/8-\rho .
\]
This is a family of witnesses indexed by $U$, uniform in the lower bound. One witness annihilating the entire union of all possible placements would address a different optimization. Taking the infimum over supports and letting $\rho\downarrow0$ proves (1). Equivalently, fixing $\rho=\delta/2$ above and taking $s/\sqrt q$ sufficiently small in (5), independently of $q$, gives the asserted $c_\delta,q_\delta$. No uniformity in the polynomial degree is required.

## Controls and finite checks

For $q=r^2$ with any odd prime-power root, R201's stronger sandwich applies even with all completion entries free. If $h_*=q/8+7/8+1/n$, it gives
\[
 h_*-(q+1)/(r+1)\le c_{\rm free}(q)\le c_s(q)\le h_*.
\]
The subfield trace witness vanishes on every nonedge and works for both $r\equiv1$ and $r\equiv3\bmod4$. Its lower bound does not need the sparse repair. The odd extension $125=5^3$ in the following table has a nonedge singleton at $-1$. [R201 square bound](gpt-codegree-completion-test-201.md#the-unrestricted-square-control) · [Independent square derivation](native-claude-audit-201.md#unrestricted-square-proof-by-a-separate-count)

The entries below are closed interval enclosures of $10^8c_s(q)/q$. **All placements** were enumerated for each reported budget, including rank-deficient column families. A dash indicates an uncomputed budget. Numerically overlapping intervals do not imply equal costs.

| $q$ | $s=0$ | $s=1$ | $s=2$ |
|---:|---:|---:|---:|
| $5^2$ | [10999999,11000001] | [10999999,11000001] | [10999999,11000001] |
| $7^2$ | [7973918,7973919] | [6699752,6699753] | [6207482,6207483] |
| $5^3$ | [6666394,6666395] | [6614179,6614180] | [6614179,6614180] |
| $41$ | [9813427,9813428] | [8169948,8169949] | [7307946,7307947] |
| $97$ | [12500977,12500978] | [10132430,10132431] | [9596464,9596465] |
| $401$ | [12572276,12572277] | [12145464,12145465] | — |
| $1009$ | [12578591,12578592] | [12388963,12388964] | — |

At $97,401,1009$ a single freely chosen pair suffices to cross below $q/8$, whereas the two-parameter optimum lies above $q/8$. These are finite escapes, compatible with (1) even for growing budgets. At $401$ the one-pair optimum is still far above the R201 unrestricted upper bound $0.072567906q$. There is no inference about an all-prime saving from these comparisons.

**Replay** from the checkout root with the bundled NumPy, SciPy and python-flint environment:

~~~sh
.venv/bin/python -B research/paley-202-support-check.py
~~~

The checker enumerates combinations of nonedge inverse orbits of exactly the stated budget; zero coefficients realize every smaller support. At each placement it uses the R201 integer rows and HiGHS to propose coefficients and dual weights. It rounds the primal to rationals and bounds all character values by an outward 128-bit Arb DFT. For the dual it zeroes the selected positional coefficients, projects off the mask and the centered residual on the unselected nonedges, and verifies exact positional and global annihilation. A certified diagonal repair makes the entire spectrum nonnegative before renormalizing the trace. Both bounds apply to this placement; taking the minimum of each bound over all placements gives an interval for the optimized-support cost. There were 50 possible one-pair placements at $401$, and 126 at $1009$. The DFT always includes the trivial and order-two frequencies.

| Replay dependency | SHA-256 |
|---|---|
| research/paley-202-support-check.py | 5e5a71d664514a2fd2ebc63656035c10557eb00637a159e35c42bc1d85a62f13 |
| research/paley-201-codegree-check.py | 09fce71a254ba79e36dc42a46504003713ba2114c1e4a38fae89f0f687fc1531 |
| research/paley-194-nsuniv-field.py | 8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7 |

## Verdict

**Supported at the full proposed scale.** For arbitrary placements of $s=o(\sqrt q)$ positional inverse pairs, the normalized optimum of the centered completion tends to $1/8$, including all eligible primes. The four repaired densities enforce exact annihilation for arbitrary coefficients. An unrestricted circulant prime completion must change at least $c_\delta\sqrt p$ inverse pairs relative to the two global columns if it saves $\delta p$. The argument leaves open constructions at or above that scale and the unrestricted prime limsup. The permanent free-completion barrier at square orders holds for both root classes. R200's pointwise Hoffman strictness and additive inequality remain in force. A fixed proportional theta gain, both sharp prime one-sided estimates, and ETH Problem 26 remain open. This is an agent's ordinary mathematical argument pending independent review.
