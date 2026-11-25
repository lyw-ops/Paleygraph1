# R199. A fixed number of multiplicative characters in a minus certificate

**Status.** GPT research worker draft for the exported R199 call. The argument uses Katz's published equidistribution theorem. Acceptance and independent audit belong to the coordinator.

Let \(q\equiv1\pmod4\) be a prime power, \(t=\sqrt q\), \(Q=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\), and \(G=\widehat Q\), indexed additively. Write \(s(x)=\chi(1-x)\), \(D_-=\{x\in Q:s(x)=-1\}\), and use the unnormalized transform \(\widehat u(k)=\sum_{x\in Q}u(x)\eta_k(x)\). For fixed \(m\ge1\), let \(M_m(q)\) be the maximum mass \(\sum f\) over minus-feasible rows

\[
 f=\delta_1+t^{-1}1_{D_-}w,\qquad
 w=\sum_{h\in S}a_h\eta_h,\qquad |S|\le m.
\]

Here \(w\) is real and inversion-even, so \(a_{-h}=a_h\in\mathbb R\). The coefficients may have either sign and can depend, together with \(S\), on the field. A nonzero constant costs one support element. A row may have several extensions \(w\) off \(D_-\). Each support gives an affine image in finite-dimensional row space. Its feasible rows are closed and bounded since their positive-semidefinite matrices have unit diagonal. Taking the finite union over supports gives existence of the maximum.

**Result.** For each fixed \(m\), \(M_m(q)=(\tfrac12+o_m(1))\sqrt q\) and \(n/M_m(q)=(1+o_m(1))\sqrt q\), as \(q\to\infty\) through the indicated prime powers. In particular the prime-order upper certificate divided by \(\sqrt n\) tends to \(\sqrt2\). The proof tests feasibility at a joint corner of the shifted Jacobi spectra picked after the coefficients have been chosen.

## Fourier constraints and the two lifts

Set \(\lambda_k=\widehat s(k)\), \(a_h=0\) off \(S\), \(A=\sum_h|a_h|\), and \(b=\sum_h a_h=w(1)\). Zero coefficients and repeated occurrences of a character are merged before counting \(S\). Since \(2\,1_{D_-}=1-\delta_1-s\), Fourier transformation gives the following **exact identity at every \(k\)**, including \(k=0\) and all spikes \(k=-h\).

\[
 2\widehat f(k)=2+\frac n t a_{-k}-\frac b t
              -\sum_{h\in S}a_h\frac{\lambda_{k+h}}{t}.                 \tag{1}
\]

The unit diagonal follows from \(1\notin D_-\), whatever the extension assigns to \(w(1)\). The minus LP requires \(\widehat f(k)\ge0\) at all \(k\). Write all multiplicative field characters as zero at the field element zero. Let \(\alpha\) extend \(\eta_j\) to \(\mathbb F_q^\times\). Restricting the sum to squares with \((1+\chi)/2\) gives
\(\lambda_j=(J(\alpha,\chi)+J(\alpha\chi,\chi))/2\), where \(J(A,B)=\sum_x A(x)B(1-x)\). At \(j=0\), these two sums are \(-1\) and \(-\chi(-1)=-1\); hence \(\lambda_0=-1\) and \(|D_-|=n/2\). For example the second sum follows on substituting \(u=x/(1-x)\) on \(x\ne1\), which omits \(u=-1\).

Fix any nontrivial additive character and write \(g(\alpha)\) for the Gauss sum. For \(j\ne0\), both lifts \(\alpha,\alpha\chi\) are nontrivial. The Gauss–Jacobi product relation then gives
\[
 \frac{\lambda_j}{t}=\gamma\,\operatorname{Re}
 \left(\frac{g(\alpha)/t}{g(\alpha\chi)/t}\right),
 \qquad \gamma=g(\chi)/t\in\{1,-1\}.                                  \tag{2}
\]
Indeed the two normalized Jacobi sums are \(\gamma\) times reciprocal unit ratios. The sign is real because \(\chi(-1)=1\) and \(g(\chi)^2=q\); the formula works with either choice of additive character. In particular \(|\lambda_j|\le t\) for every \(j\). The product relation follows by grouping terms of \(g(\alpha)g(\chi)\) by the sum of their arguments: the zero sum contributes zero and a nonzero sum contributes its \(\alpha\chi\) character times \(J(\alpha,\chi)\). These are the same two-lift identities used in the archive. [Earlier Fourier calculation](fourier.md#joint-distribution-on-the-even-modes)

## Joint endpoints for moving shifts

**Cited input.** Katz's Theorem 9.5 fixes the length \(r\) of a tuple of pairwise distinct full multiplicative characters, allows the finite field, additive character and the tuple itself to vary along any sequence \(q\to\infty\), and allows the trivial character among the fixed twists. The variable full character excludes exactly the inverses of the twists. The normalized Gauss sums at the resulting \(r\) twists converge jointly to Haar measure on the \(r\)-torus. This is the statement of §§9.4–9.5 in the author's PDF; its proof is not audited here. [Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Chapter 9](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf)

Take \(d\) distinct sites \(h_1,\dots,h_d\in G\) and choose one full lift \(\beta_i\) of each \(\eta_{h_i}\). The \(2d\) characters \(\beta_i,\beta_i\chi\) are all distinct. The two lifts differ inside each pair, and equality across different pairs would give equality of their restrictions. In particular an order-two \(h_i\) has two different lifts even when the lifts are inverses. A pair \(h_i,-h_i\) with \(h_i\ne-h_i\) consists of distinct sites and uses four distinct lifts. For a variable full character \(\alpha\) restricting to \(\eta_k\), precisely the two lifts over \(k=-h_i\) are exceptional for the \(i\)th pair. On the rest, (2) expresses the \(d\) translates as the real parts of disjoint pairwise ratios of Katz's \(2d\) coordinates, multiplied by \(\gamma\). The ratios send product Haar to product Haar, and the sign preserves its law (or pass to a subsequence with fixed sign). Each real part is unchanged when the variable lift is replaced by its quadratic twist, so counting all good full characters counts each good \(k\) exactly twice. Thus the joint limiting law of \((\lambda_{k+h_i}/t)_i\) is the product of \(d\) arcsine laws. Omitting \(k=0\) as well costs at most one more quotient mode.

In particular, for every fixed \(m,\epsilon>0\) with \(m\) integral and \(0<\epsilon<1\), all sufficiently large eligible fields have the following property. For every set of \(1\le d\le m\) distinct sites and every choice of signs \(e_i\), some \(k\ne0\), \(k\notin-\{h_1,\ldots,h_d\}\), satisfies
\[
 e_i\lambda_{k+h_i}/t>1-\epsilon\quad(1\le i\le d).                  \tag{3}
\]
If it failed along an unbounded sequence, order the sites and take a subsequence of fixed \(d\) and sign vector. The open box in (3) has strictly positive product arcsine measure, contradicting the limits just obtained. This uniformity concerns bounded tuple length. Single-coordinate arcsine laws alone would allow correlations excluding some corners.

## Restricted optimum and support needed for an improvement

Choose \(e_h=\operatorname{sgn} a_h\) in (3). Since \(a_{-k}=0\) there, the corresponding single necessary constraint in (1) gives
\[
 (1-\epsilon)A \le 2-b/t \le 2+A/t,\qquad
 A\le \frac{2}{1-\epsilon-1/t}                                      \tag{4}
\]
for large \(q\). This includes \(A=0\) separately. It bounds the coefficients before optimizing, even when they were unrestricted in size. Taking each fixed \(\epsilon>0\) in turn gives \(A\le2+o_m(1)\) uniformly over all feasible representations with \(|S|\le m\).

At zero, (1) gives
\[
 \left|\sum f-1-\frac{n}{2t}a_0\right|
 \le \tfrac12(1+t^{-1})A .
\]
As \(a_0\le A\), this proves \(M_m(q)\le(\tfrac12+o_m(1))t\). When the constant is absent the same identity gives \(\sum f=O_m(1)\). An asymptotically optimal sequence inside the family must have \(a_0\to2\) and \(\sum_{h\ne0}|a_h|\to0\).

For the matching lower bound use \(w=2t/(t+1)\). Then \(f=\delta_1+2\,1_{D_-}/(t+1)\) has mass \(1+n/(t+1)=(t+1)/2\). At **every** \(k\ne0\) its transform equals \((t-\lambda_k)/(t+1)\ge0\), and the zero mode is its positive mass. This includes the order-two mode. Thus all constraints hold. For any plus-feasible row \(u\), Parseval, disjoint off-diagonal support and nonnegative Fourier transforms give \((\sum u)(\sum f)\le n\). The strongest upper bound for \(\theta_+\) from these rows is therefore \(n/M_m\), which proves the claimed limit. Finite gains relative to the optimized constant are consistent with this conclusion.

For any minus-feasible \(f\), define \(d_q(f)\) as the minimum Fourier support of a real inversion-even extension of \(t f|_{D_-}\) to \(Q\). An extension always exists by setting it to zero off \(D_-\). Fix \(0<\delta<1\). Along **any** sequence of primes tending to infinity, every sequence of feasible rows with positive mass and \(n/\sum f\le(1-\delta)\sqrt p\) satisfies \(d_p(f)\to\infty\). Otherwise some infinite subsequence has \(d_p(f)\le m\) for one fixed \(m\), contradicting the lower bound \(n/M_m=(1+o_m(1))\sqrt p\). This rules out every bounded-support extension of each such row, including changes on \(Q\setminus D_-\). The same conclusion holds along a subsequence on which the fixed gain holds. No growth rate is derived.

If (U) holds, the vertex-transitive product identity \(\theta_+\theta_-=n\) and attainment of the unrestricted LP give optimal minus rows with \(n/\sum f=\theta_+\le(1+o(1))\sqrt n\). Since \(\sqrt n/\sqrt p\to1/\sqrt2\), any fixed \(0<\delta<1-1/\sqrt2\) applies eventually. Every such optimal row, and every family certifying (U) at that scale, must therefore have \(d_p(f)\to\infty\). At present neither (U) nor even \(\limsup_p\theta_+/\sqrt p<1\) has a proof here. [Ordinary theta LP and product identity](fourier.md)

## Archive comparison and controls

The constant minus row and its optimization already occur in R195 and the audited R198 Hoffman calculation. The leading prime constant of the adjacency pencil is credited there to Kunisky. The opposite-point weight \(\chi(1+x)\), quadratic path and higher fixed-degree functions of the adjacency spectrum in earlier work have separately established obstructions. Their degree or number of positional columns does not impose the moving character-support bound in this question. [R195](native-claude-weighted-hp-feasibility-195.md) · [R198 audit](native-claude-audit-198.md#hoffman-optimization-and-its-normalization) · [Opposite-point](fourier.md#opposite-point-correction) · [Triangle](parallel-witness-6.md) · [Fixed graph shapes](parallel-graph-shapes-23.md#a-fixed-number-of-path-columns-gives-no-leading-gain)

The archive already uses disjoint twist pairs for arbitrarily placed, boundedly many shifts and quantitative moment comparisons with independent Haar cosines, including repeated centers. R3 counts intersections of unsigned endpoint sets; R80–81 use moments and exponential tests for weighted translates, and R93 uses their collision formulas. The signed joint endpoint input in (3) follows from that machinery as well. The additional application found here is (1)–(4) for the masked LP and the resulting minimal-extension support obstruction. I found no earlier statement of this optimization for arbitrary moving multiplicative supports in the archive examined. The R197 fixed-depth parity draft and the R198 projector or second-anchor relaxations are not dependencies. [R3](parallel-overlap-3.md#uniform-intersections-of-endpoint-sets) · [R80](astra-surviving-80.md#weighted-translated-jacobi-moments) · [R81](entropy-heads-81.md#an-exponential-comparison-for-weighted-translates) · [R93](astra-minors-93.md)

**Square controls, exact.** For \(q=r^2\) with \(r\) any odd prime power (both residue classes modulo four), \(B=\mathbb F_r^\times\) lies in \(Q\), \(B\setminus\{1\}\subseteq D_+\), and \(1_B\) is plus-feasible: its transform is \(|B|\) on the annihilator and zero elsewhere. Weak duality then bounds every minus mass by \(n/(r-1)=(r+1)/2\). The constant above attains it, so \(M_m(r^2)=\theta_-(r^2)=(r+1)/2\) exactly for each \(m\ge1\), and \(\theta_+(r^2)=r-1\). At primes and odd extensions only the fixed-\(m\) restricted asymptotic is shown here. In particular a single \(5^3\) computation makes no claim about unrestricted theta as the field varies. [Square subfield control](square-order-control.md)

**Finite checks, floating.** From the repository root run the following bounded replay.

~~~sh
.venv/bin/python -B research/paley-199-sparse-check.py
~~~

The script uses the R194 polynomial-field and sign routines, directly evaluates the normalized Gauss sums over every full multiplicative character, and compares both lifts at all good sites against the Fourier transform of the field sign. It compares (1) with a physical masked column for every inversion orbit. HiGHS then solves all the maximal inversion-stable support LPs with at most three characters: either the two singleton sites, or one singleton and one two-site orbit. All other eligible supports are contained in one of these. Every computed candidate is transformed again to check all frequencies, including the mass. The last LP allows all orbits. Within floating tolerances, the following are minus masses (except the final column). The exact square equalities follow from the subfield argument above.

| \(q\) | Explicit constant | Optimized constant | \(M_3(q)\) | Unrestricted \(\theta_-\) | \(n/M_3(q)\) |
|---|---:|---:|---:|---:|---:|
| 5 | 1.6180340 | 2.0000000 | 2.0000000 | 2.0000000 | 1.0000000 |
| 13 | 2.3027756 | 2.5000000 | 3.0000000 | 3.0000000 | 2.0000000 |
| 17 | 2.5615528 | 3.0000000 | 3.4142136 | 3.4142136 | 2.3431458 |
| 29 | 3.1925824 | 3.2958969 | 3.6427264 | 4.2198325 | 3.8432752 |
| 41 | 3.7015621 | 3.7058345 | 4.0254352 | 4.4721360 | 4.9684069 |
| 101 | 5.5249378 | 5.5556749 | 6.1763370 | 7.9488021 | 8.0954132 |
| \(3^2\) | 2.0000000 | 2.0000000 | 2.0000000 | 2.0000000 | 2.0000000 |
| \(5^2\) | 3.0000000 | 3.0000000 | 3.0000000 | 3.0000000 | 4.0000000 |
| \(7^2\) | 4.0000000 | 4.0000000 | 4.0000000 | 4.0000000 | 6.0000000 |
| \(5^3\) | 6.0901699 | 6.1118301 | 6.2837650 | 8.1902520 | 9.8666962 |

At \(p=13\) and \(17\), the restricted optimum numerically reaches the full minus mass; at \(p=29,41,101\) it lies between the optimized constant mass and the full mass. At \(5^3\) the inequalities are also visibly strict. The small-order gains are compatible with the uniform fixed-\(m\) limit.

## Verdict

**Refuted for fixed character support.** The largest feasible minus mass has leading coefficient \(1/2\) on the \(\sqrt p\) scale for every fixed support budget, including field-dependent character choices and signed coefficients of unrestricted initial size. Stop this restricted search for a fixed fractional improvement. Any sequence of prime certificates attaining such a gain must have diverging minimum extension support. The obstruction uses the same limiting law on primes and squares and gives no construction with growing support. Both prime theta obligations remain open.
