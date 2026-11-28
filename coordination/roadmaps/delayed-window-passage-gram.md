# Common translations of the nested Jacobi column products

The exterior block transfer can be expressed using partial products of two Jacobi columns. The original charge makes the diagonal and reflected diagonal negligible. At each nonzero relative shift, the prime four-shift estimate gives a maximal mean-square bound for all nested masks together. A separate translation estimate uses the true endpoint telescope to locate the remaining signed contribution on exceptional alignments. The deductions await independent review.

## The double transport with the actual positive credit

Use the critical energy regime and the positive-floor version of the [passage block test](delayed-window-passage-blocks.md#signed-exterior-transport-on-the-grid). Write \(G=\mathbb Z/n\mathbb Z\) for the cyclic indexing of the characters of the squares, \(R=T^{1/4}\), and \(Q=K+J\). Let \(F\le B_\eta\) be the original receiver used to form \(Y=KF\), and let \(\sigma\in\{1,-1\}\) be the sign chosen in that test. On its nested masks \(E_I\), \(Y\) has sign \(-\sigma\) and \(W_I=|Y|\mathbf1_{E_I}\). Set \(D_E=\operatorname{diag}(\mathbf1_E)\), \(A_I=\mathbf1_{E_I^c}\sum_{t\in I}U_t^\tau\), \(C=\sum_{a<t<b}U_t^\tau\), and \(S=|\bigcup_I E_I|\).

The signed expression in the passage test is exactly

\[
\mathcal S=\sum_I\langle F,KD_{E_I}QA_I\rangle
=\sum_I\sum_{x,y\in G}F_x A_I(y) G_{E_I}(x,y),
\qquad
G_E(x,y)=\sum_{i\in E}K_{ix}Q_{iy}.                              \tag{1}
\]

This equality includes the constant term. The case under test has \(\mathcal S\gg R^2\). The bounds from the actual receiver give

\[
S/n=O(T^{-1/2}),\quad \|F\|_1=\alpha T=O(T),\quad
\sum_I A_I\le C,\quad \|C\|_1=O(T\sqrt n),\quad
\langle F,C\rangle=O(R^2).
\]

For the last bound use \(C\le(-z_b)_+\) on the support of \(F\). The fourth bound follows from the energy telescope and Cauchy–Schwarz in time. The support bound follows from the \(c/T\) lower height and the \(O(R)\) norm of the envelope on the active outputs.

The flat entries give \(|G_E|\ll |E|/n\). Thus the total contribution of \(y=x\) in (1) is \(O((S/n)R^2)=O(1)\). The same holds for \(y=-x\), since the actual charge is even. Evenness here follows from the even convolution and the marked initial data, and does not require any symmetry of the output masks.

The translation mean of each coefficient is explicit. Since \(K,Q\) are circulant and \(KQ=I-J\),

\[
\frac1n\sum_{d\in G}G_E(x+d,y+d)
=\frac{|E|}{n}\bigl(\mathbf1_{x=y}-1/n\bigr).                     \tag{2}
\]

The total contribution of this mean to (1) in absolute value is
\(O((S/n)\langle F,C\rangle+(S/n^2)\|F\|_1\|C\|_1)=O(1)\).
Consequently the critical inequality persists on the centered entries
\(G_E^\circ=G_E-(|E|/n)(I-J)\) with \(y\notin\{x,-x\}\). Both \(K\) passes and the time masks are retained.

There is a direct cutoff for other offsets. A set \(D\) of offsets \(h=y-x\) costs at most

\[
\ll \frac{S}{n}\sum_{h\in D}\sum_x F_x C(x+h).                    \tag{3}
\]

The average overlap over all \(h\) is \(O(\alpha R^2)\). For any \(L_T\to\infty\), all but \(O(n/L_T)\) offsets have overlap \(O(L_T\alpha R^2)\). Any collection of \(o(\sqrt T/(L_T\alpha))\) among those good offsets can be omitted at subcritical cost. Equation (3) can instead use the measured overlaps of a prescribed collection. This cut uses the positive-floor charge in the original score.

## Maximal arithmetic bound for fixed relative shift

Let \(E_I\) be any nested family, with no assumptions on how it was selected. At a nonzero \(h\in G\) one has

\[
\boxed{\quad
\left(\frac1n\sum_{x\in G}\max_I|G^\circ_{E_I}(x,x+h)|^2\right)^{1/2}
\ll \frac{\sqrt S\log(2+S)+S p^{-1/4}}{n}.
\quad}                                                         \tag{4}
\]

For the proof take a set \(B\) of \(s\) output indices and write \(\kappa(u)=\sqrt n K_{u,0}\). Apart from the \(J\) column in the second factor, the centered coefficient is
\(n^{-1}\sum_{i\in B}(\kappa(i-x)\kappa(i-x-h)+1/n)\).
In its second moment over \(x\), the pair of contributions from \(i,j\) has four distinct shifts unless \(j=i\) or \(j=i\pm h\). There are at most \(3s\) colliding ordered pairs, with uniformly bounded moments. For the distinct pairs the independent-angle moment is zero. The [prime fixed-degree Jacobi moment comparison](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) bounds the centered covariance by \(O(p^{-1/2})\). The \(J\) column adds \(n^{-3/2}\sum_{i\in B}\kappa(i-x)\), with squared mean at most \(s/n^3\) from \(K^2=I-J\). Therefore

\[
\frac1n\sum_x |G_B^\circ(x,x+h)|^2
\ll n^{-2}(s+s^2p^{-1/2}).                                     \tag{5}
\]

Order the \(S\) indices so every mask is a prefix, reversing the time order for decreasing masks. Pad to a power of two with zero increments and decompose prefixes into dyadic blocks. At depth \(j\) the sum of block sizes is \(S\) and the sum of their squares is \(O(S^2 2^{-j})\). The \(L^2\) norm of the maximum block contribution is at most the square root of the sum of its squared norms. Sum the estimates from (5) over the depths. The collision term costs \(\sqrt S\log(2+S)/n\) and the four-distinct term sums geometrically at total cost \(O(Sp^{-1/4}/n)\). This proves (4), with the principal arithmetic term free of a logarithm. In particular, with \(S=O(T^{5/2})\), a fixed nonzero \(h\) has at most \(O(n/T)\) values of \(x\) at which this maximum exceeds \(T^{-3/4}\).

There is a second, rowwise bound that follows from orthogonality:

\[
\sum_{y\in G}\max_I |G^\circ_{E_I}(x,y)|^2
 \ll (S/n)\log^2(2+S) \qquad(x\in G).                            \tag{6}
\]

For any block \(B\) the uncentered row has squared norm
\(\|QD_BKe_x\|^2=\|D_BKe_x\|^2\ll |B|/n\), since \(Q^2=I\). Removing its mean also costs at most \(O(|B|/n)\) in squared norm. Apply the same dyadic argument, now summing over \(y\). There is an analogous bound for fixed \(y\), using the contraction of \(K\) on columns. Thus for each receiver index \(x\) there are \(O(T\log^2(2+T))\) source indices \(y\) for which a centered coefficient can exceed \(T^{-3/4}\). One explicit test for deleting all these large entries from (1) is
\[
\sum_x F_x \sum_{\substack{y:\ \max_I|G^\circ_{E_I}(x,y)|>T^{-3/4}}} C_y=o(T).
\]
It suffices by the pointwise entry bound and \(S/n=O(T^{-1/2})\). Controlling the signs of the other entries still requires information about the actual source and receiver.

## Translation averaging after deleting the spatial identity

There is a stronger averaging estimate for the *transport* after using the exterior property at the observed alignment. Let \(C_I=\sum_{t\in I}U_t^\tau\) be the original block source with no spatial deletion, and let \(\mathsf T_d f(i)=f(i-d)\). Define

\[
\mathcal A(d)=\sum_I
  \langle D_{E_I}\mathsf T_d Y,\ (Q-I)\mathsf T_d C_I\rangle .
                                                               \tag{7}
\]

At \(d=0\) the interior-source bound of the passage test shows
\(\mathcal A(0)=\mathcal S+O(R^2/(\delta T))\), where \(\delta=1/\log(2+T)\) is the near-zero fraction there. In detail, the difference pairs \(D_{E_I}Y\) with \(Q D_{E_I}C_I-D_{E_I}C_I\), whose norm costs at most twice the deleted source norm. The subtraction by \(I\) in (7) is kept at every translated alignment.

For each \(i\in\bigcup E_I\), its active blocks form a single actual prefix or suffix. The corresponding sum of \((Q-I)C_I\) is \(-2\) times a \(P_-\)-projected endpoint displacement, by the sector telescope. Denote this row by \(Z_i\); it satisfies \(\|Z_i\|\ll R\). Thus \(\mathcal A(d)=\sum_{i\in\bigcup E_I}Y(i-d) Z_i(i-d)\), and Cauchy–Schwarz over translations gives

\[
\frac1n\sum_d|\mathcal A(d)|\ll \frac{S}{n}R^2=O(1).             \tag{8}
\]

In particular \(|\mathcal A(d)|\gg R^2\) is possible on only \(O(S)\) translated alignments. On any set of \(\omega(S)\) translations the unweighted mean absolute transfer is \(o(R^2)\). This uses the true orbit and avoids the factor of order \(T\) in the cumulative positive mass. The actual alignment \(d=0\) may be exceptional. Neither (4) nor (8) provides the needed bound on that fixed alignment. The prime-uniform estimate of the remaining signed off-diagonal pairing and the full first tail are open.

## Finite replay

The [checker](../../research/paley-delayed-passage-gram-check.py) constructs the nested masks on the original positive-floor trajectory. It tests the translation means at three nonzero offsets, the exact row norm before centering, and the direct entry formula against circular correlations. It also computes the two deleted diagonals and all translates of (7), verifying the endpoint bound on the mean absolute transfer. Six primes through \(1000033\) and both orientations of two square orders passed the finite identities. The maximum residual across the mean, row norm and direct entry checks was below \(8.4\cdot10^{-17}\).

At \(p=1000033\) the growth mask union had 32,632 sites and the maximal coefficient RMS at offset one was about \(0.000400\). The actual alignment of (7) gave about \(0.005322\), versus mean absolute value \(0.0005859\) over translations. The uncentered exterior growth transfer (1) was about \(-0.003405\) at the chosen finite cutoff. The deletion and endpoint terms can still affect its sign at this size. The separate three-step grid replay checks the same identities for a narrower output band. Square cases are controls for the finite identities. These computations are floating point.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-gram-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-gram-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --contact-fraction .05 --grid-stride 3 \
  --primes 997 12553 100049 --square-roots 31 313
~~~
