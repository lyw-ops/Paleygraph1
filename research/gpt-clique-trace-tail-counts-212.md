# R212. Three trace thresholds on local Paley cliques

Research worker assessment for `clique-trace-tail-counts`. The input is the proposal in [the R211 coordinator record](../coordination/round-211.json) with SHA-256 `ef81ed6eb746ed9f8b1f7ef070217c8166be72c1571228c754c09a9d35530c8f`. All nine named inputs match their exported hashes.

The uniform residual prime count remains open. A bound on excess quotient multiplicities proves it on one prime class. A direct signed estimate lowers the sufficient short-power coverage fraction to \(1-1/\sqrt2\) with a fixed positive margin. Dense subfield cliques show exactly where the count and Frobenius tests can fail.

## What the counts imply

For an odd prime power \(q\), let \(Q=(\mathbb F_q^\times)^2\), \(q\equiv1\pmod4\), and let \(K\subset Q\) have every nonzero difference in \(Q\). Write \(k=|K|\), \(D=k(k-1)\), \(n=(q-1)/2\), and \(m(a)=\#\{(x,y)\in K^2:y=ax\}\). In particular \(m(1)=k\) and \(\sum_{a\ne1}m(a)=D\). Put \(t(a)=\sum_s\chi(s(s-1)(s-a))\) with \(\chi(0)=0\). The smooth cubic has ordinary Frobenius trace \(-t(a)\). On distinct pairs set \(X=t(y/x)^2/q\in[0,4]\) and let \(N_j\) be the number with \(X>j\) for \(j=1,2,3\). Define \(H=N_1+N_2+N_3\) and \(W=\sum_{x\ne y}t(y/x)^2\). Every sum below uses ordered pairs. The clique condition restricts the ratios to \(a,1-a\in Q\).

Index the bins \([0,1],(1,2],(2,3],(3,4]\) by \(i=0,1,2,3\). Write \(d_i\) for their pair counts and \(w_i\) for their sums of **integer** trace squares. Then
\[
H=\sum_i i d_i,\qquad
q(D+H)-W=\sum_{i=0}^3 \big[(i+1)q d_i-w_i\big]\ge0. \tag{1}
\]
An observation at an integer right endpoint has zero slack, and a zero trace has slack \(q\). The inequality at \(X=0\) does not require interpreting the ceiling of zero as one.

For primes \(p\equiv1\pmod4\) retain the exact HP restriction \(k(k+1)\le(p-1)/2\) on the local clique (apply the bound to \(K\cup\{0\}\)). Hence \(D\le(p-1)/2-2k\). If \(H\le(1-\delta)D\) uniformly, (1) gives \(W\le (2-\delta)pD\le(1-\delta/2)p^2\). With \(T_{xy}=t(y/x)\) off diagonal, \(T_{xx}=0\), and \(b=3/4+1/n\), the accepted edge identity gives \(C_{KK}=T/8+bI-bJ\). Consequently \(\lambda_{\max}(C_{KK})\le b+\sqrt W/8\). The first possible loss is rounding within bins, the second is using the largest permitted size, and the third is replacing the signed Rayleigh maximum by a Frobenius norm.

The prime question is uniform for all sufficiently large eligible primes and actual cliques in the residual window \(k\ge(1/2-\epsilon)\sqrt p\) (fixed small \(\epsilon>0\)), with \(\mathcal E_\times(K)>A k^2\) after R208 removes any fixed budget \(A\), where \(\mathcal E_\times=\sum_a m(a)^2\). A putative signed saturating sequence evades every fixed budget. The R209–210 structural exclusions and the R211 short-power hypothesis retain their original quantifiers. No existence of cliques in the asymptotic residual class is assumed. [R208 clique dual](gpt-clique-supported-completion-dual-208.md) · [R210 acceptance](round-210-acceptance.json) · [R211 acceptance](round-211-acceptance.json)

## A prime count estimate with an explicit quotient-multiplicity hypothesis

Let \(E_p=\{a\ne0,1:\chi(a)=\chi(1-a)=1\}\). For a fixed positive integer \(L\) define
\[
B_L(K)=\sum_{a\ne1}(m(a)-L)_+,\qquad
\mu=\frac32-\frac{1+\sqrt3}{\pi}=0.63036\ldots .
\]
Every prime local clique satisfies the uniform bound
\[
 H(K)\le L\,\frac{p-5}{4}(\mu+o(1))+3 B_L(K).                 \tag{2}
\]
In particular, whenever \(k\ge(3/5)\sqrt p\) and \(B_2(K)\le D/40\), the requested count bound holds with \(\delta=1/25\) eventually. Indeed the limiting upper bound for \(H/D\) is \(\mu/(2(3/5)^2)+3/40<0.952\). These are hypotheses on quotient repetitions, independent of the elliptic traces. They allow the excess to be carried by a small set of heavily repeated ratios. A bound on this first-power excess alone gives no fixed bound on the energy by the same calculation, since the excess in \(\sum m^2\) can cost a further factor of order \(k\). The existence of a cofinal prime family meeting these hypotheses at high energy is unknown. More generally (2) works for any fixed \(L\) whenever its right side divided by \(D\) has limsup strictly below one.

Here is the complete-sum input for (2) and for the square controls. For an odd prime \(s\), put \(2\cos\theta_a=-t_s(a)/\sqrt s\) on the smooth parameters, and write \(U_l(\cos\theta)=\sin((l+1)\theta)/\sin\theta\), extended by continuity. For every fixed \(l\ge1\), every multiplicative character \(\alpha\) of \(\mathbb F_s^\times\), and \(\nu=0,1\), one has
\[
 \left|\sum_{a\ne0,1}\alpha(a)\chi(1-a)^\nu U_l(\cos\theta_a)\right|
 \le (l+1)\sqrt s.                                               \tag{3}
\]
This is the same cohomology calculation as at \(l=2,4\) in R211. On the three-punctured line take the normalized ordinary \(l\)-th symmetric power of Legendre and the two indicated Kummer twists. The standard representation of geometric \(\mathrm{SL}_2\) has irreducible symmetric powers in characteristic-zero coefficients. Tensoring by a rank-one representation preserves irreducibility, and rank \(l+1>1\) excludes geometric coinvariants. Thus \(H_c^2=0\), and \(H_c^0=0\) on this smooth nonproper curve. Tameness at the three punctures gives Euler characteristic \(-(l+1)\), so \(H_c^1\) has dimension \(l+1\). The trace formula and the weight bound on \(H_c^1\) give (3), also for the trivial \(\alpha\). Equivalently one can work at weight \(l\) and divide by \(s^{l/2}\). The monodromy used here is that of the ordinary lisse family on its smooth locus. The argument uses every fixed symmetric power before approximation, with no assertion at degree growing with \(s\). [Katz, chapter 15, opening page](https://web.math.princeton.edu/~nmk/mellin331.pdf#page=73) · [R211 square-control argument](gpt-weighted-clique-trace-second-moment-211.md) · [Deligne, *Weil II*, Corollary 3.3.4](https://publications.ias.edu/sites/default/files/Number40.pdf)

Indeed \(|E_p|=(p-5)/4\) and its smooth mask is \((1+\chi(a))(1+\chi(1-a))/4\). Equation (3) bounds the sum of each \(U_l\), \(l>0\), over this mask by \(O_l(\sqrt p)\). The \(U_l\) span polynomials and have mean zero for \(l>0\) under \(2\sin^2\theta\,d\theta/\pi\) on \([0,\pi]\). Polynomial approximation gives convergence on the mask for continuous tests, and upper/lower continuous approximation gives the three tails, whose boundaries have zero limiting mass. For \(\beta_j=\arccos(\sqrt j/2)\), the limiting fraction above \(j\) is \((2\beta_j-\sin(2\beta_j))/\pi\). Summing gives \(\mu\). If \(h(a)=\sum_{j=1}^3 1_{t(a)^2>jp}\), split \(m=\min(m,L)+(m-L)_+\). On the first part use \(\min(m,L)\le L\) and the **edge-mask** sum of \(h\); on the excess use \(h\le3\). This proves (2). An edge-mask law alone would replace \(m(a)\) by the wrong weights. At the upper size scale \(D/p\to1/2\), a sequence with \(\liminf H/D\ge1\) must have \(\liminf B_2/D\ge(1-\mu)/3>0.123\). This is the fraction of ordered pairs left after keeping at most two representatives of each off-diagonal quotient. R208's lower energy requirement supplies no matching upper bound.

## All dense subsets of the square subfield

Take \(r\) through primes in either class \(1,3\bmod4\), \(q=r^2\), and any \(K\subset\mathbb F_r^\times\) with \(k\ge c_0r\), \(c_0>0\) fixed. All such \(K\) are local cliques upstairs. Uniformly over their choice,
\[
 (N_1,N_2,N_3)/D\longrightarrow(2/3,1/2,1/3),\qquad
 H/D\longrightarrow3/2,\qquad W/(qD)\longrightarrow2.         \tag{4}
\]
For the proof, put the kernel \(U_l(\cos\theta_a)\) equal to zero at \(a=1\) on the cyclic group \(\mathbb F_r^\times\). By (3), the norm of its multiplicative convolution on \(\ell^2\) is at most \((l+1)\sqrt r\) for every \(l>0\), since characters diagonalize convolution. Its pairing with \(1_K\) on both sides therefore costs at most \((l+1)k\sqrt r=o(D)\). The constant kernel on distinct ratios contributes exactly \(D\). This proves convergence of the **quotient-weighted** \(\theta_a\) law against each fixed polynomial in \(\cos\theta_a\), hence against each fixed continuous test, uniformly in \(K\). Odd symmetric powers need no inversion assumption for this norm estimate.

By Frobenius squaring \(t_q(a)=2r-t_r(a)^2=-2r\cos(2\theta_a)\). Thus \(X=4\cos^2(2\theta_a)\). For any continuous function of \(X\), the term containing \(\cos(2\theta)\) in \(2\sin^2\theta=1-\cos(2\theta)\) integrates to zero by translation through \(\pi/2\) modulo \(\pi\). The pushforward is the arcsine law on \([0,4]\), with density \(1/(\pi\sqrt{x(4-x)})\). It has mean two and no atoms. Continuous upper and lower bounds now give the three strict tails \(2\arccos(\sqrt j/2)/\pi\), proving (4). In particular the mean slack \((q(D+H)-W)/(qD)\) tends to \(1/2\). All four within-bin sums have limits \(w_i/(qD)\to\int_i^{i+1} x\,dx/(\pi\sqrt{x(4-x)})\).

For the signed block R211 gives \(\|C_{KK}-(r/8-b)(J-I)\|_{\rm op}\le 3r^{3/2}/8\). If \(k/r\to c>0\), its normalized top therefore tends to \(c/8\). One can also locate the intermediate, **strictly weaker** unsigned sufficient test \(\||T|\|_{\rm op}\le(1-\gamma)q\), where the bars inside the norm are entrywise. Indeed
\[
 \lambda_{\max}(C_{KK})\le b+\||T|\|_{\rm op}/8
 \le b+\sqrt W/8 .
\]
For continuous \(f(\cos\theta)\), subtract its limiting mean from the off-diagonal convolution. Approximate \(f\) uniformly to \(\epsilon\) by a fixed polynomial. Its nonconstant character terms cost \(O_{f,\epsilon}(\sqrt r)\) for the fixed approximant by (3). The uniform approximation and the change in mean cost at most \(2\epsilon r\) in operator norm by the absolute row-sum bound. First take \(r\to\infty\), then \(\epsilon\downarrow0\). Compression preserves the \(o(r)\) error. Apply this to \(f=2|\cos2\theta|\), of mean \(4/\pi\). It gives \(\||T|\|_{\rm op}/q\to4c/\pi\). This positive-matrix test uses no trace signs, whereas the actual signed obstruction requires a unit vector attaining a large positive centered Rayleigh quotient.

Write \(\rho_{\rm abs}=\lVert \lvert T\rvert\rVert_{\rm op}/q\).

| Subfield size \(k/r\to c\) | Coarse upper bound \((D+H)/q\) | Actual \(W/q^2\) | \(\rho_{\rm abs}\) | \(\lambda_{\max}(C_{KK})/q\) |
|---|---:|---:|---:|---:|
| \(3/5\) | \(9/10\) | \(18/25\) | \(12/(5\pi)\) | \(3/40\) |
| \(2/3\) | \(10/9\) | \(8/9\) | \(8/(3\pi)\) | \(1/12\) |
| Maximum numerical HP size, \(c=1/\sqrt2\) | \(5/4\) | \(1\) | \(2\sqrt2/\pi\) | \(1/(8\sqrt2)\) |
| Full subfield, \(c=1\), outside the HP window | \(5/2\) | \(2\) | \(4/\pi\) | \(1/8\) |

All four rows have \(H/D\to3/2\). The first shows why the size-adapted count test \(D+H\le(1-\eta)q\) is strictly weaker than the mission's three-threshold test as a sufficient criterion across these controls. The second isolates binning failure even after using the actual size. The third has a genuine Frobenius obstruction and a signed gap. The fourth has an actual signed witness and violates the prescribed numerical size bound. In the third row \(k=\lfloor(\sqrt{2q-1}-1)/2\rfloor\). For the first two one can use \(\lfloor cr\rfloor\) eventually. Each row has \(\mathcal E_\times/k^2\ge k^2/(r-1)\to\infty\) by Cauchy–Schwarz. These strict separations concern actual local cliques in extension fields. They make no assertion of strict logical separation on a cofinal sequence of primes.

**Threshold ties.** For every smooth parameter in these eligible fields the cubic has full rational 2-torsion, so \(q+1+t(a)\equiv0\bmod4\), hence \(t(a)\equiv2\bmod4\). Thus neither zero nor any of \(q,2q,3q\) occurs as a squared trace because \(q,3q\) are odd and \(2q\equiv2\bmod4\). At \(4q\) the last bin includes equality. On subfield ratios this requires \(t_r(a)=0\), since \(t_r(a)^2=4r\) is impossible for a prime \(r\). For \(r\equiv1\bmod4\), full 2-torsion downstairs rules it out. For \(r\equiv3\bmod4\), \(a=-1\) gives \(t_r(-1)=0\) by pairing \(s\) with \(-s\) in \(s^3-s\). It contributes \(m(-1)\ge 2k-(r-1)\) ordered pairs, positive at each shrunk density in the table eventually. The endpoint nevertheless has limiting mass zero, by the atom-free law just proved. At prime order and at \(125\), \(4q\) also fails to be a square.

## A direct signed estimate on primes with less coverage

There is a way to discard the covered **columns** at the scale of the signed eigenvalue. It uses arbitrary input and output weights in the Type II theorem. In particular it still applies when the R211 coverage fraction alone gives no Frobenius gap.

Fix \(c_0,C_0>0\) and positive integers \(B_0,D_0\), independent of \(p\). Let \(K\) be an actual prime local clique with \(k\ge c_0\sqrt p\). Let \(U\subset K\) be contained in a union of at most \(B_0\) sets \(d_i\{t^{e_i}:1\le t\le C_0\sqrt p,\ t\in\mathbb Z\}\), with \(d_i\in\mathbb F_p^\times\), \(1\le |e_i|\le D_0\). Set \(R=K\setminus U\). For the rectangular signed trace matrix with zero diagonal where row and column labels coincide,
\[
 \|T_{K,U}\|_{\rm op}=O(p^{1-1/2000}),\qquad
 0\le\lambda_{\max}(C_{KK})-\lambda_{\max}(C_{RR})
       =O(p^{1-1/2000}).                                      \tag{5}
\]
Here the empty block has top zero. Constants may depend on the four fixed parameters. There is no energy assumption on \(U\) or \(R\).

**Proof.** Use the normalized rank-two ordinary Legendre middle extension on the prime affine line, at coefficient prime 2. Normalize its smooth weight to zero by a constant Frobenius scalar \(p^{-1/2}\) (one can choose an algebraic square root). Its smooth trace is \(-t_p(a)/\sqrt p\). It is mixed of integral weights at most zero, has tame singularities at \(0,1,\infty\), and its geometric \(\mathrm{SL}_2\) acts irreducibly and is non-solvable. Its complexity is uniformly bounded. These are the hypotheses of FKMS Definition 1.2 and Theorem 1.3(2). The ordinary stalk at \(1\) is bounded after normalization, so setting the trace to zero on the physical diagonal costs \(O(1)\) in the normalized rectangular operator norm (a submatrix of a diagonal matrix). No artificial value at \(1\) is included in \(T\). I checked the arbitrary-complex-weight statement and interval range in the fixed v4 PDF, SHA-256 \(\texttt{c27acc820915d0fe8de7e8b814b7940f4160adcd72a256a3217943d54abed3be}\), and the rank, weight and geometric monodromy on p. 73 of Katz. [FKMS v4, Definition 1.2 and Theorem 1.3(2)](https://arxiv.org/pdf/2511.09459v4#page=4) · [Katz, ordinary Legendre family](https://web.math.princeton.edu/~nmk/mellin331.pdf#page=73)

Assign each \(y\in U\) to one piece and one preimage. Test the rectangular matrix against arbitrary unit \(\ell^2\) vectors on \(K,U\). On a piece, \(y/x=(d_i/x)t^{e_i}\). The first set is \(d_i/K\) of size \(M=k\); transport the row vector (with conjugation as needed) there. Transport the column vector to the chosen preimages, padding by zero. Each transported norm is at most one. On dyadic intervals \(N\le t<2N\) with \(N<p^{7/16}\), altogether at most \(2p^{7/16}\) integer representatives per piece occur, so bounded entries of the normalized matrix give Frobenius norm \(O(p^{15/32})\) on these columns. On each remaining interval \(p^{7/16}\le N\le C_0\sqrt p\), take moment parameter \(12\) and exponent allowance \(\varepsilon=1/2304\). For large \(p\) the required \(10p^{1/8}\le N\le p^{9/16}\) holds. The bound for the two unit vectors is
\[
 \ll p^\varepsilon(MN)^{1/2}
 \left(M^{-1}+\big[p^{43/48}/(MN)\big]^{1/12}\right)^{1/2}.
\]
Since \(MN\ge c_0p^{15/16}\), the last factor is \(O(p^{-1/576})\), and \((MN)^{1/2}=O(\sqrt p)\). Summing \(O_{C_0,B_0}(\log p)\) intervals gives \(O(p^{1/2-1/2000})\) for the normalized operator. Multiplication by \(\sqrt p\) proves the first part of (5).

Let \(P_R,P_U\) denote the coordinate projections on \(K\). The difference \(T-P_RTP_R=TP_U+P_UTP_R\) has norm at most \(2\|T_{K,U}\|_{\rm op}\) by symmetry. The contribution of \(b(I-J)\) to the block difference has norm \(O(k)\). Weyl's inequality on the zero-padded blocks gives the upper bound in (5), and interlacing gives the lower bound (every nonempty block has trace zero and nonnegative top). This argument controls arbitrary signed weights, including on uncovered vertices.

Consequently every previously established signed deficit on \(R\) transfers to \(K\). In particular Hasse gives \(\lambda_{\max}(C_{RR})\le b+2\sqrt p\,\max\{|R|-1,0\}/8\). If \(|R|\le(1/2-\kappa)\sqrt p\) for fixed \(\kappa>0\), the normalized signed top is at most \(1/8-\kappa/4+o(1)\). At the largest allowed prime size, \(|U|\ge\rho k\) suffices for every fixed \(\rho>1-1/\sqrt2\), with normalized limsup at most \(\sqrt2(1-\rho)/8\). At \(\rho=1/3\) this is \(\sqrt2/12<1/8\), while the R211 sufficient Frobenius threshold was \(1-1/\sqrt3>1/3\). The improvement is a weaker structural hypothesis **for the signed conclusion**. It gives neither a three-count bound nor a Frobenius bound for this larger class. High unweighted energy gives no such cover. The non-solvable prime-field theorem was applied only in this prime argument.

## Finite controls and replay

From the checkout root run

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-212-tail-counts.py
shasum -a 256 research/paley-212-tail-counts.py research/paley-211-audit-exact.py
~~~

The first command finished with all assertions passing. The [R212 checker](paley-212-tail-counts.py) reuses the hash-pinned [R211 field, point-count and exact eigenvalue routines](paley-211-audit-exact.py). The replay used Python 3.12.11, NumPy 2.3.5 and SciPy 1.16.3. The R212 checker SHA-256 is `17323ef9aa11c014383e5603e7daee79a737c7fe9ec74f7594f738d058faa145`. The small fields use exact arithmetic, including the centered entries computed from common-neighbor counts and checked against the signed trace formula. A top tick \(t\) encloses \(\lambda_{\max}(C_{KK})/q\) in \([t,t+1)/10^8\), using an integer characteristic polynomial and rational sign tests. The finite enumeration maximizes the count ratio over **all** sizes satisfying \(k\ge0.45\sqrt q\) and \(2k(k+1)\le q-1\). Every clique can be multiplied by the inverse of one vertex to contain 1. The search extends every rooted clique in increasing exponent order. Stopping at maximal cliques could miss a larger ratio. There is no energy filter in this finite enumeration.

| Order | Rooted cliques in this window | Sizes | Exact maximum \(H/D\) |
|---:|---:|---|---:|
| 13 | 2 | 2 | 0 |
| 17 | 3 | 2 | 0 |
| 29 | 6 | 3 | 0 |
| 37 | 10 | 3 | \(4/3\) |
| 41 | 20 | 3, 4 | \(2/3\) |
| 61 | 20 | 4 | 0 |
| 73 | 40 | 4 | \(1/2\) |
| 97 | 70 | 5 | \(4/5\) |
| 125 | 84 | 6 | \(4/5\) |

The following rows compare individual blocks. At \(125=5^3\) the numerical size filter gives a nonsquare-extension control. Elements there are encoded by base-five coefficients, low degree first, in the power basis for \(u^3+u+1\). The displayed witness is one representative when there are ties. The two larger prime examples at 229 and 457 are selected actual cliques inside the \(0.45\sqrt p\) window. At 853 the selected R210 control lies below it.

| \(q\) and clique | \(N_1,N_2,N_3\) | \(w_0,w_1,w_2,w_3\) | \(W\) | Energy | Signed top tick |
|---|---|---|---:|---:|---:|
| \(37:\{1,27,26\}\) | 4,4,0 | 72,0,400,0 | 472 | 19 | 4204204 |
| \(37:\{1,4,34\}\) | 2,2,0 | 144,0,200,0 | 344 | 15 | 6576501 |
| \(97:\{1,25,36,86,89\}\) | 8,8,0 | 48,0,1568,0 | 1616 | 53 | 3114261 |
| \(125:\{1,41,20,115,36,24\}\) | 12,12,0 | 72,0,3888,0 | 3960 | 78 | 2012903 |
| \(125:\{1,41,20,115,36,110\}\) | 12,10,0 | 72,392,3240,0 | 3704 | 94 | 3184184 |
| \(229:\{1,12,15,26,147,184,193\}\) | 22,22,0 | 1232,0,13720,0 | 14952 | 175 | 3959341 |
| \(457:\{1,2,8,9,58,65,116,152,262,408\}\) | 56,24,24 | 2504,16640,0,35936 | 55080 | 278 | 3006951 |
| \(853:\{1,56,220,221,378,419\}\) | 8,8,4 | 7576,0,7056,13456 | 28088 | 106 | 1347578 |

At 229 the three counts sum to \(44>42=D\), although \(14952<2pD=19236\). At 457 they sum to \(104>90=D\), although \(55080<2pD=82260\). In both cases the within-bin sums recover a mean below two even before the HP size gain is used. At 37 the larger count also has \(W/(pD)>2\), yet the smaller-count block has the greater signed top. At 125 the strongest count and the greatest signed score also occur on different blocks. These comparisons concern finite sizes and cannot distinguish a fixed asymptotic \(\delta\) for primes.

For the square rows take the first \(k\) nonzero residues downstairs at the maximal numerical HP size. Every displayed \(N_j,w_i,W\) and endpoint count is an integer computed with full multiplicities. At \(r\le19\) direct quadratic-extension character counts verify Frobenius squaring for all smooth subfield ratios. At larger \(r\) the checker uses the Frobenius identity and exact downstairs counts. Only the final spectral columns at large roots use double-precision symmetric diagonalization and have no certified finite tolerance.

| \(r,k\) | \(N_1,N_2,N_3\) | \(w_0,w_1,w_2,w_3\) | Pairs at \(4q\) | \(\lambda_{\max}(C_{KK})/q\) |
|---|---|---|---:|---|
| 5,3 | 6,0,0 | 0,216,0,0 | 0 | tick 333333 |
| 7,4 | 8,8,8 | 16,0,0,1568 | 8 | tick 4534050 |
| 1009,712 | 322312,245384,191072 | 69855382976,116233889792,137148764832,713900389760 | 0 | 0.087571281, floating |
| 1019,720 | 334312,300728,175504 | 68219994912,50571746496,308571357856,664084185408 | 19900 | 0.087651830, floating |

At the two large roots these give \(W=1037138427360\) and \(1091447284672\), respectively, agreeing with R211. The entrywise-absolute spectral diagnostics \(\rho_{\rm abs}\) are \(0.896056337\) and \(0.905392648\). The checker also prints the two smaller density selections in (4) and additional roots in each congruence class. The limit claims follow from the compression and approximation arguments.

## Verdict

**Open for the general residual prime clique.** Equation (2) proves a uniform three-threshold loss for a class defined by the excess of the actual quotient multiplicities. Equation (5) gives a signed gap when removing a bounded short-power cover leaves at most \((1/2-\kappa)\sqrt p\) vertices. This permits a strictly smaller sufficient coverage fraction than the R211 Frobenius argument. Neither condition is known to follow from high energy. The prime examples exhibit within-bin loss, and the two square-root classes separate that loss from a genuine Frobenius obstruction and from signed saturation. They leave unrestricted prime PSD rows and ordinary theta open.

A discriminating next test is whether a signed near-extremizer can avoid every bounded short-power cover in **squared vector mass**. Specifically take a real unit \(v\) on a residual prime clique, \(M_{s,x}=\chi(s-x)\) for nonsquares \(s\), and \(h_*=(p+7)/8+1/n\). R208 gives
\[
 h_*-v^\top C_{KK}v=(1+1/n)\big|\textstyle\sum_x v_x\big|^2+\|M_{:,K}v\|_2^2/4 .
\]
The first term is at most \((1+1/n)k=o(p)\). From the block norm comparison in (5) and \(C_{RR}\preceq h_*I\), one has \(v^\top C_{KK}v\le h_*(1-\|v_U\|_2^2)+O(p^{1-1/2000})\), uniformly over covers with fixed parameters. Thus \(\|M_{:,K}v\|_2^2=o(p)\) forces \(\sup_U\|v_U\|_2^2=o(1)\) for each such choice of parameters. A fixed positive mass capture for every putative near-null sequence would rule it out, even without covering a fixed fraction of its vertices. Conversely, a cofinal prime sequence with labeled cliques, unit vectors and verified \(o(p)\) nonsquare-row energy would witness signed saturation. A large \(H\) or \(W\) cannot supply that witness. [R208 signed deficit identity](gpt-clique-supported-completion-dual-208.md)
