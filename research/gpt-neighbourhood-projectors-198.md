# Round 198. What the additive projectors see on a Paley neighbourhood

GPT mathematics worker, agent proof draft for `neighbourhood-projectors`. The prime target is the upper half (U), namely $\theta_+\le(1+o(1))\sqrt n$ for primes $q\equiv1\pmod4$. The calculations below also hold for every odd prime power $q\equiv1\pmod4$.

## Raw compression and its exact ceiling

Put $t=\sqrt q$, $Q=(\mathbb F_q^\times)^2$, $n=(q-1)/2$, $D_+=\{x\in Q:\chi(1-x)=1\}$, $d=|D_+|=(q-5)/4$. Let $X_{ab}=f(b/a)$ on $Q$, where $f$ is real, inversion-even, $f(1)=1$, and vanishes outside $\{1\}\cup D_+$. Write $T=\sum_Q f$. The plus-feasible rows also satisfy $X\succeq0$. Their maximum $T$ is $\theta_+$ under the convention of R195 §1. In particular $f$ need not be entrywise nonnegative.

On the whole field set $S_{ab}=\chi(a-b)$ with $\chi(0)=0$. We have $S\mathbf1=0$ and $S^2=qI-J$ (off diagonal the quadratic character correlation is $-1$). Thus the two nonconstant additive Paley idempotents and the trivial one are
$$E_\sigma=\tfrac12(I-J/q+\sigma S/t),\quad \sigma\in\{+1,-1\},\qquad E_0=J/q.$$
For a matrix $M$ on the field write $M_Q$ for its principal submatrix. With $\langle M,X\rangle=\mathrm{tr}(MX)$ on symmetric matrices, the three scalar tests are exactly
$$\frac{\langle(E_0)_Q,X\rangle}{n}=T/q,\qquad
\frac{\langle(E_\sigma)_Q,X\rangle}{n}
=\tfrac12\big(1-T/q+\sigma(T-1)/t\big). \tag{1}$$
Indeed the normalized traces against $I,J,S_Q$ are $1,T,T-1$ by diagonal and support. Positivity gives $T\ge0$, $T\ge-t$ and $T\le t$. At the upper endpoint only $E_-$ binds. For $q>5$, every real $T$ can be represented by the symmetric supported row $f=\delta_1+(T-1)1_{D_+}/d$, so the exact raw trace relaxation allows all of $[0,t]$. Nonnegative combinations of the three tests impose nothing further. For $q=5$, $D_+$ is empty and $T=1$ follows from support alone. Sharpness here is for the scalar tests with diagonal and support. The displayed representative need not be PSD at an endpoint. If full PSD is imposed the optimization is the original theta problem. A restricted PSD projector need not be a minus-feasible theta witness. Formula (1) uses no special property of the restricted vertex set except the support identity, as expected from R195 §5 and its unconfined additive example of mass $t$.

## Removing the constant direction

Let $P=J_n/n$. Each restricted matrix commutes with $P$ by multiplicative invariance. On $Q$, $S_Q\mathbf1=-\mathbf1$, since $2d-(n-1)=-1$. Thus $(E_\sigma)_Q\mathbf1=h_\sigma\mathbf1$ with $h_\sigma=(t-\sigma)^2/(4q)$. Subtracting $h_\sigma P$ leaves a PSD matrix. Pairing it against $X$ subtracts $h_\sigma T/n$ from (1). Twice the resulting normalized traces are
$$
\frac{t-1}{t}\left(1+\frac{T}{t+1}\right)\quad(\sigma=+1),\qquad
\frac{t+1}{t}\left(1-\frac{T}{t-1}\right)\quad(\sigma=-1).
$$
The centered trivial projector is zero. Together with $P$ the scalar range is exactly $[0,t-1]$ when $d>0$, by the same row witness. Only the centered minus test binds at the upper endpoint. This does use the neighbourhood, but the order-one improvement leaves $(t-1)/\sqrt n\to\sqrt2$.

## Optimal local adjacency bound

Write $A$ for the adjacency matrix on $Q$ with connection set $D_+$, $B=J-I-A$ for the complementary adjacency with degree $m=n/2$, and $L=-\lambda_{\min}(B)>0$. Let $a=\lambda_{\max}(A|_{\mathbf1^\perp})$. On $\mathbf1^\perp$, $B=-I-A$ and $S_Q=2A+I$. In particular $L=1+a\le(1+t)/2$, since $\|S_Q\|\le t$. For a plus-feasible matrix $\langle B,X\rangle=0$. The positive matrix $B+LI-(m+L)P$ gives
$$T\le H_q:=\frac{nL}{m+L}\le t-1. \tag{2}$$
Here $H_q$ denotes a number. Equality in the last inequality holds when $L=(1+t)/2$. The kernel of the positive matrix contains the constant space and the minimum eigenspace of $B$.

This is the Hoffman ratio bound for $B$. It is optimal among PSD trace certificates in $\mathrm{span}\{I,B,J\}$, allowing arbitrary coefficients subject to PSD. Indeed, an optimizing upper certificate can be normalized to $a_0I+bB-J\succeq0$, giving $T\le a_0$. Constant-vector positivity forces $a_0\ge n-bm$, and for $b\ge0$ the minimum eigenvalue on the perpendicular space forces $a_0\ge bL$. Their intersection is achieved at $b=n/(m+L)$, $a_0=H_q$. Taking $b<0$ gives $a_0>n$. Equivalently the row $\delta_1+1_{D_-}/L$ is actually minus-feasible, has mass $1+m/L$ and gives (2) by weak duality. This recovers the constant dual of R195 §4.2. For $d>0$ the cone of all PSD matrices in the displayed span has exact scalar upper endpoint $H_q$ with the imposed diagonal and support. For any $T=H_q$ the constant-edge representative passes also the tests giving lower bounds: $T=1$ comes from the PSD identity, and every affine test giving a lower bound thus allows $T=H_q\ge1$.

**Prime asymptotic of the certificate.** Multiplication by a nonsquare identifies $B$ with the Paley graph on nonsquares (the degree-one localization at 0 in Kunisky's convention). The proved degree-one weak convergence gives that the empirical spectrum of $4B/t$ tends to the Kesten–McKay law $\mathsf{KM}(2)$, whose support reaches $-2$. Consequently $\liminf L/t\ge 1/2$, and the elementary bound $L\le(1+t)/2$ gives $L/t\to1/2$. Substitution in (2) gives $H_p/\sqrt{n}\to\sqrt2$. This is an inference from the published mathematical result, using the normalization of Conjecture 1.8 as established in Theorem 1.18, not an extrapolation from the controls. [Kunisky, degree-one theorem and its normalization](https://arxiv.org/html/2303.16475#S1.SS6)

## One alternative. Restricting the Gram matrix to an edge's common neighbourhood

Fix $u\in Q$. The set $C_u=Q\cap(u+Q)=uD_+$ has $d$ elements, all adjacent to both endpoints of the edge $\{0,u\}$. For $d>0$, every plus-feasible $X$ satisfies
$$\langle J_d,X_{C_u}\rangle\le (t-2)\operatorname{tr}X_{C_u}=(t-2)d. \tag{3}$$
To see this, the full-field minus-projector calculation in (1) works with arbitrary diagonal and no symmetry assumption beyond a real symmetric matrix: for every edge-supported PSD matrix $Y$ on the field, $\langle J,Y\rangle\le t\operatorname{tr}Y$. For any Gram matrix $Z=X_{C_u}$ with vectors $v_i$, let $D=\operatorname{tr}Z$ and $w=\sum v_i$. If $w=0$ then (3) holds directly. Otherwise give both anchors the vector $Dw/\|w\|^2$. Pad the Gram matrix by zeros elsewhere. Its support is allowed because the anchors are mutually adjacent and adjacent to all of $C_u$, and the ratio of its entry sum to its trace is $\|w\|^2/D+2$. This proves (3) using only the ambient bound.

For a multiplicatively invariant row all anchors give the same functional. Define $c(x)=|D_+\cap xD_+|$ for $x\in D_+$. The number of pairs $(a,ax)\in C_u^2$ equals $c(x)$, since $c(x^{-1})=c(x)$. Thus the exact inequality obtained is
$$d+\sum_{x\in D_+}c(x)f(x)\le d(t-2). \tag{4}$$
It is necessary for theta feasibility. It is linearly independent of the previous scalar tests exactly when the edge codegree $c$ varies on $D_+$. For instance, at $p=41$, $c(2)=2$, $c(5)=4$, and their inverse classes are distinct. Adjusting equal amounts of total mass on these two inverse classes with opposite signs changes the moment at fixed $T$. Scaling that direction can violate (4) in the signed one-moment relaxation. This independence is with respect to the scalar trace tests, since full PSD already implies (4). The archive's [quadratic estimate for concentrated Fourier probabilities](additive-neighbor-compression.md) uses the same sign set for a different inequality.

**Exact obstruction for this single alternative.** At every field order $q>5$ the constant-edge row with any $1\le T\le t-1$ passes (4), including the Hoffman endpoint. Set $C=D_+$, and let $\bar c=d^{-1}\sum_{x\in C}c(x)=d^{-1}\mathbf1_C^\top A\mathbf1_C$, the average degree inside the induced link. The left side of (4) for that row is $d+(T-1)\bar c$. It suffices to show $(t-2)\bar c\le d(t-3)$. Decomposing $\mathbf1_C$ into its constant and perpendicular parts gives
$$\bar c\le d^2/n+a(1-d/n),\qquad
d-\bar c\ge(1-d/n)(d-a). \tag{5}$$
For $t\ge6$, $d/n<1/2$ and $a\le(t-1)/2\le d/2$, so $\bar c\le3d/4$. Now $3(t-2)/4\le t-3$. The other prime powers $5<q<36$ with $q\equiv1\pmod4$ are $9,13,17,25,29$; direct finite counts give $\bar c=0,0,0,6/5,2$, respectively, and the desired inequalities follow (checker below). At $q=5$ the link is empty. This proves that adding (4) to the centered projector family, or to the full local adjacency pencil, gives exactly its previous upper endpoint. Nonnegative combinations cannot improve it. The witness at such an endpoint only has to satisfy the specified relaxations.

## Finite controls and square obstruction

All histograms below are exact edge counts, displayed as codegree $\times$ multiplicity. The two scalar endpoints are exactly $t$ and $t-1$ in each row. The spectral decimals in the last column are floating-point cross-checks. At either square the subfield clique proves the integer endpoint of (2) exactly: $f=1_{\mathbb F_r^\times}$ is PSD (its matrix is a union of all-ones coset blocks), has the required support and $T=r-1$, and (2) is at most $r-1$. Thus $\theta_+(r^2)=H_{r^2}=r-1$ for every odd prime power $r$, including both classes modulo four. For the actual subfield row the left side of (4) is $11$ at $q=25$ and $37$ at $q=49$, versus right sides $15$ and $55$.

| $q$ | $n$ | $d$ | Edge codegrees | $H_q$, floating |
|---|---:|---:|---|---:|
| $41$ | 20 | 9 | $2\times3,\ 4\times6$ | 5.396895079 |
| $5^2$ | 12 | 5 | $0\times2,\ 2\times3$ | 4.000000000 |
| $7^2$ | 24 | 11 | $4\times8,\ 6\times3$ | 6.000000000 |
| $5^3$ | 62 | 30 | $12\times6,\ 14\times18,\ 16\times6$ | 10.144261092 |

Reproduce with `.venv/bin/python -B research/paley-198-projectors-check.py`. The checker constructs both exact field sign rows from the archived R194 module, verifies their equivalence up to relabelling, counts codegrees by integer enumeration, and checks the endpoint inequality by squaring nonnegative integers. It also checks direct floating matrix traces at four masses. No growing-depth, weighted polynomial, or prime sequence computations enter the test.

## Verdict

**Refuted for both specified scalar relaxations.** Raw projector traces give $\sqrt q$, centering gives $\sqrt q-1$, and the best full local adjacency pencil gives the familiar Hoffman value (2). On primes its normalized ceiling tends to $\sqrt2$. The second-anchor inequality (4) uses a new edge statistic but leaves each of the latter two ceilings exactly unchanged. At squares the subfield realizes $\sqrt q-1$. The work gives an obstruction for these certificates and leaves `cand:theta-plus-upper-primes` and the ordinary theta limit open. It makes no assertion about all weighted local spectral projections or all possible uses of a second anchor.
