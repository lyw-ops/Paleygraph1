# Round 201. The two-parameter codegree completion reaches the threshold

GPT research worker, agent proof using the archive's joint Fourier support theorem.

For every growing sequence of odd prime powers $q\equiv1\pmod4$, the minimum upper spectral cost divided by $q$ tends to $1/8$ in the proposed two-parameter family. With $t=0$ and $b$ free its limit is $3/16$, and with $t=1$ and $b$ free its limit is $1/8$. In particular this construction gives no fixed proportional saving on the prime upper side. The two-parameter family is $R=E+t(C-E)+bB$, with $t,b$ real and allowed to depend on $q$. The essential arithmetic input already appears in [Round 6](parallel-witness-6.md#the-four-coordinates-have-independent-limiting-support) and in the full-character calculation of [Round 23](parallel-graph-shapes-23.md#classical-independence-of-the-first-two-matrices).

## Source and discrimination checks

[Jig #7 statement 6](https://jig.so/p/7?s=6) is a kernel-checked implication on primes $p\equiv1\pmod4$, $p>5$. For ordinary clique-bounding theta it gives $\theta_+(p)\le 2+\sqrt{p/2+4c}$ for any real symmetric completion of the edge codegrees centered by $d^2/n$, with diagonal zero and $cI-R\succeq0$. [Statement 18](https://jig.so/p/7?s=18) is a kernel-checked sufficient implication with two hypotheses. Its status commentary separately reports an ordinary proof that every such completion costs more than $p/192$ for $p\ge1024$. This linear obstruction leaves the threshold $p/8$ open for unrestricted completions. Round 198 tests a single codegree pairing on a supported theta row. R6 and R23 use the masked quadratic path in other feasible-row families. Their joint-support theorem supplies the simultaneous frequencies needed here, so the stopping rule calls for transferring that theorem and retiring this construction.

An initial all-mode floating comparison at $25,49,125,41,97,401,1009,9413$ respected both signs and included mode zero. At $41$ the optimized cost divided by $q$ was about $0.09813$, at $401$ about $0.12572$, at $9413$ about $0.12508$. These finite observations motivated checking the transfer algebra and have no role in the limit proof.

## Ordinary proof

Write $Q=(\mathbb F_q^\times)^2$, $n=(q-1)/2$, $d=n/2-1$ and $h=d-d^2/n=n/4-1/n$. Use the unnormalized multiplicative Fourier transform on the row indexed by $Q$. The sign row $s(x)=\chi(1-x)$ has sum $-1$ and vanishes at $1$. Write $S$ for its circulant, $A$ for the plus adjacency ($s=1$) and $B=J-I-A$ for the minus adjacency. All their rows are real and inversion-even. Thus $2A=J-I+S$, $2B=J-I-S$, and $SJ=-J$. Put $X=\widehat s/\sqrt q$, $T=2X^2-1$, $g=\mathcal F^{-1}T$, and $Y=\mathcal F(sg)$. On nontrivial characters $|X|\le1$ by the two-lift Jacobi bound, while $X_0=-1/\sqrt q$. The convolution identity $g=2(s*s)/q-\delta_1$ gives $g(1)=-3/q$. Write $D_+,D_-$ for the two positional mask indicators, also the rows of $A,B$.

The specified residual $C=A^2-(d^2/n)J-hI$ has zero diagonal. Expanding the square above, for $x\ne1$ its row equals
$$ C(x)=qg(x)/8-s(x)/2-1/n. $$
In particular, with $a=-1/2-1/n$, $v=1/2-1/n$, $E=A\circ C$ and $F=C-E$, the exact eigenvalues on **every** mode are
$$
 \widehat E=\tfrac q{16}(T+Y+3/q)+a\widehat A,\qquad
 \widehat F=\tfrac q{16}(T-Y+3/q)+v\widehat B. \tag{1}
$$
Indeed $2D_\pm=1-\delta_1\pm s$ and the removed coefficient of $g$ is $-3/q$. At zero $\widehat A_0=d$, $\widehat B_0=n/2$, $\widehat C_0=-h$. At $k\ne0$, $\widehat A_k=(\sqrt qX_k-1)/2$, $\widehat B_k=(-1-\sqrt qX_k)/2$.

**Primal upper bound.** Use $t=1,b=-1$, i.e. $H=C-B$. Its eigenvalue at the trivial character is $-h-n/2$. For every $k\ne0$,
$$ H_k=\widehat A_k^2-h-\widehat B_k
       =qT_k/8+7/8+1/n. \tag{2} $$
Since $T_k\le1$, this controls every character, for either the two-parameter class or the class with $t=1$ fixed.

**Dual lower bound.** A probability $w_k$ on characters with $\sum w_k\widehat F_k=\sum w_k\widehat B_k=0$ lower-bounds every member's top eigenvalue by $\sum w_k H_k$. This is an exact LP dual feasible point (equivalently a PSD circulant density matrix of trace one after symmetrizing inversion). It allows $t,b$ of any magnitude depending on $q$. For each $(\epsilon,\eta)\in\{-1,1\}^2$, choose a nontrivial mode with $(X_k,Y_k)\to(\epsilon,2\eta)$. Such four choices exist for **every** sufficiently large eligible field, by projecting R6's even-mode joint law, whose limiting factors have full supports $[-1,1]$ and $[-2,2]$. This is also the rectangular support in R23. The errors tend to zero uniformly over the four choices. On each selected mode $H_k/q\to1/8$. By (1) the two slope coordinates $(\widehat F_k/q,\widehat B_k/\sqrt q)$ tend to
$$ ((1-2\eta)/16,-\epsilon/2). $$
The origin is strictly inside the rectangle with corners $(-1/16,\pm1/2)$ and $(3/16,\pm1/2)$. It remains inside the convex hull of the four actual slope vectors for all sufficiently large $q$. For example, their support functions differ from the rectangle's by at most the maximum perturbation in Euclidean norm, uniformly over unit directions. Hence there exist nonnegative weights summing to one with both **actual** slope averages exactly zero. They give the lower bound $1/8-o(1)$, also for $t=1$ fixed. This primal-dual squeeze yields the claimed limit, without exchanging a limit with an infimum over unbounded coefficients.

**Fixed $t=0$.** The primal choice $b=a$ has spectrum $q(T+Y+3/q)/16+a(\widehat A+\widehat B)$. The second term equals $-a$ at nontrivial modes and $a(n-1)<0$ at zero. The same R6 identity expressing $Y$ as the mean of two normalized twisted Legendre Mellin traces minus $2\widehat s/q$, with each trace of modulus at most two even at the exceptional characters, gives $|Y_k|\le2+2/\sqrt q$ for every $k$. Thus the upper limit is at most $3/16$. For the lower bound use the two corners $Y\to2$, $X\to\pm1$. They have opposite $\widehat B$, so two nonnegative weights can cancel that slope exactly. By (1) the weighted $\widehat E/q$ tends to $3/16$. This proves the third limit.

The archived input is the field-size joint support law, with uniform fixed-test estimates in varying characteristic, plus its separate all-character trace bound. Neither marginal equidistribution alone nor a uniform upper bound on $|Y|$ supplies the lower certificate. The four bound-determining frequencies may vary with the field. These weights generally cancel only two nonedge columns. An unrestricted completion can vary every inverse pair independently.

Theorem 15.2 in Katz gives the product of the two $SL(2)$ factors for distinct Kummer twists of the twisted Legendre object over an odd field in which $-1$ is square. R6/R23 explain the independent Jacobi coordinate and the fixed-test uniformity needed to pass to varying prime fields. The present use takes their joint-support result as a prior ordinary proof. The limit for the specified minimization is a deduction from those results, with no new equidistribution estimate. [Katz, *Convolution and Equidistribution*, Chapter 15](https://web.math.princeton.edu/~nmk/mellin331.pdf)

## The unrestricted square control

For every square $q=r^2$ with $r$ an odd prime power, even the minimum over **all** completions, $c_{\rm free}$, obeys
$$
 q/8+7/8+1/n-(q+1)/(r+1)\ \le c_{\rm free}\ \le q/8+7/8+1/n.
 \tag{3}
$$
Indeed the normalized subfield row $X_{uv}=1_{\mathbb F_r^\times}(v/u)/n$ on $Q$ is PSD, has trace one and vanishes on every nonedge. Its Fourier probability is uniform on the annihilator of $\mathbb F_r^\times$, of size $m=(r+1)/2$. In particular the sum of $\widehat B$ over that annihilator is zero. The trivial frequency contributes $n/2$, and each of the $m-1$ others contributes at least $-(r+1)/2$. Since $(m-1)(r+1)/2=n/2$, all of those frequencies attain the lower endpoint, i.e. $X_k=1$ in the earlier notation for the scalar Jacobi coordinate. By (2), the common value there is $h_*=q/8+7/8+1/n$, and $h_*-H_0=(q+1)/2$. Any permitted completion $R$ agrees with $H$ on the diagonal and the edges. Hence $\lambda_{\max}(R)\ge\operatorname{tr}(RX)=\operatorname{tr}(HX)=h_*-(q+1)/(r+1)$. The matrix $H$ gives the upper bound. This proves $c_{\rm free}(r^2)/r^2\to1/8$ in both root classes, without invoking the prime-only Jig statement at squares. The argument uses the subfield clique from [the square control](square-order-control.md).

## Verified finite comparisons

For the unrestricted primal, averaging any symmetric completion over multiplication by $Q$ preserves the prescribed entries and cannot increase its top eigenvalue. It suffices to optimize over one independent real coefficient per inverse pair of nonedges, including a possible order-two singleton. For the dual one may take any PSD circulant $Z$ with diagonal $1$ after normalizing its trace by $n$ and requiring $\langle Z/n,D\rangle=0$ for every allowed perturbation $D$. Then $\lambda_{\max}(R)\ge\operatorname{tr}(RZ)/n$; the extra annihilations in the free column hold when $Z$ vanishes on every nonedge.

Each entry is a **certified interval** for the optimum divided by $q$, given by the displayed number plus or minus $0.000001$. The code checks narrower underlying primal-dual gaps below $10^{-8}$. Every transform includes the trivial and all nontrivial characters. A dash denotes a comparison omitted at that order.

| Field order | $t=0$, free $b$ | $t=1$, free $b$ | Two parameters | All completions |
|---:|---:|---:|---:|---:|
| $5^2$ | .131333 | .163333 | .110000 | .110000 |
| $7^2$ | .095888 | .129702 | .079739 | .062075 |
| $5^3$ | .072820 | .126704 | .066664 | .058418 |
| $41$ | .098975 | .125370 | .098134 | .072794 |
| $97$ | .125904 | .130745 | .125010 | .080428 |
| $401$ | .139140 | .126727 | .125723 | .072568 |
| $1009$ | .147102 | .125853 | .125786 | — |
| $9413$ | .167145 | .125090 | .125076 | — |

At $97$ and $401$ the unrestricted upper certificate lies below $1/8$, and the restricted lower certificate lies above it. At $41$ even the two-parameter family lies below $1/8$. At $125$ allowing individual nonedge entries again strictly improves the finite value. The finite comparisons are about the completion cost. The additive 2 in Jig #6 must also be retained for a finite theta comparison.

**Replay.** Run from the repository root:

```sh
.venv/bin/python -B research/paley-201-codegree-check.py
```

The checker uses exact field sign rows from R194 and integer cyclic convolution. It uses floating HiGHS to propose coefficients, rounds them to rationals, then bounds the primal objective from above by an outward Arb DFT over the whole group. For the opposite bound it rounds a candidate dual in positional coordinates, enforces the free-column annihilations by exact rational projection (or by setting every nonedge to zero), adds enough diagonal for an outward-certified nonnegative spectrum, and normalizes the diagonal back to one. It then computes the trace pairing exactly. The rounded proposals need no optimality assumption. The initial FFT-only comparisons were diagnostics. The archive's asymptotic input and the square argument are ordinary proofs, independent of the finite checker.

Runtime for the replay was under two seconds locally, with Python 3.12.11, NumPy 2.3.5, SciPy 1.16.3, python-flint 0.9.0 and 128-bit Arb arithmetic.

| Dependency | SHA-256 |
|---|---|
| `research/parallel-witness-6.md` | `0e2fddc736e4f3e63ec5f526a104114faf82fc6fd8d789f7d5d0daaf69b58a80` |
| `research/parallel-graph-shapes-23.md` | `53e5a612bb2b00e14de44bb9d0a332de14ffed6ffa2e560c39b114add7cf0236` |
| `research/paley-194-nsuniv-field.py` | `8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7` |
| `research/paley-201-codegree-check.py` | `09fce71a254ba79e36dc42a46504003713ba2114c1e4a38fae89f0f687fc1531` |

## Verdict

**Refuted for the proposed family.** The full prime limit of its optimized cost divided by $p$ equals $1/8$, so it cannot give a fixed fractional improvement through Jig #6. The matched upper and lower certificates hold over all growing eligible prime powers, including both classes of square roots. The archival simultaneous-frequency theorem settles the test. Retire the family. For unrestricted completions the same barrier follows at square orders by (3); the prime limsup for unrestricted completions remains unknown. The finite separation at $97$ and $401$ shows why the two-column dual obstruction does not in itself close that question. R200's pointwise Hoffman strictness, both asymptotic prime obligations, and the ordinary theta target retain their previous status.
