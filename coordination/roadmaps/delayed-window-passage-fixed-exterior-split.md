# A fixed exterior split for the centered endpoint sources

Complementary spatial cuts cancel the linear fluctuations of the centered debit comparison. One fixed pair of cuts works for every localized time weight on the same probe. The cuts can also exclude designated coset offsets while preserving the critical sign. The deductions await independent review.

## Normalizing the individual times

Use the [localized debit test](delayed-window-passage-localized-debit.md#removing-the-marked-and-constant-sources-before-the-spatial-split) at critical energy, with the actual charged times \(a<t\le r\), \(R=T^{1/4}\), \(\kappa\to\infty\), \(h\asymp T/\kappa\), and \(h\gg\sqrt T\). Keep one actual even probe \(W\), with \(\|W\|=O(R)\) and \(\|W\|_1=O(\sqrt n)\). For each charged time put
\[
\beta_t=\frac{U_t(0)}{C(0)},\qquad
u_t=U_t-\beta_t C
   -\frac{\sum_{i\ne0}(U_t(i)-\beta_t C_i)}{n-1}\mathbf1_{i\ne0}.
\]
Here \(C=\sum_{a<t\le r} U_t\) is the actual original credit. Each \(u_t\) has zero marked coefficient and zero total sum. The normalizations are linear in \(U_t\), so the source \(\widetilde C\) in that test is exactly \(\sum_t w_t u_t\).

The estimates \(C(0)\gg T\), \(\|C\|\ll TR\), and \(\|U_t\|\ll R\) give \(\|u_t\|\ll R(1+U_t(0))\). Bulk centering is an orthogonal projection on a row with zero mark. On any interval \(I\) of length \(O(h)\), the block mass bound and marked recursion from the localized test give
\[
\sum_{t\in I}\|u_t\|\ll hR .
                                                               \tag{1}
\]
For an interval shorter than \(h\), use an enclosing interval of length comparable to \(h\) in the charged window. Also
\[
\sum_{a<t\le r}\|u_t\|^2\ll TR^2,\qquad
\sum_{a<t\le r}\langle W,|u_t|\rangle=O(T).
                                                               \tag{2}
\]
For the first bound, the one-step mass identity gives \(\sum_t g_t^2=O(T)\). Squaring and summing the geometric marked recursion gives \(\sum_t |z_t(0)|^2\ll |z_a(0)|^2+\sum_t g_t^2=O(T)\), so the same holds for \(\sum_t U_t(0)^2\). For the second bound, \(\sum_t \beta_t=1\), hence the absolute sum of the uncentered rows in each bulk coordinate is at most \(2C_i\). The subtracted bulk constants have total absolute value at most \(2\|C\|_1/(n-1)\). Use \(\langle W,C\rangle=O(T)\), \(\|C\|_1=O(T\sqrt n)\), and \(\|W\|_1=O(\sqrt n)\).

## Complementary cuts and their error

Partition \(\mathbb Z/n\mathbb Z\) into classes that are unions of reflection orbits, of size at most \(d\), and give the classes independent signs \(\varepsilon\in\{1,-1\}\). Write \(A=\{\varepsilon=1\}\), \(W_A=\mathbf1_A W\), and similarly for \(A^c\). For any mean-zero source \(u\) define the two exterior terms together with the debit by
\[
L_A(u)=\tfrac12\langle W,u\rangle
  -\langle W_A,K(\mathbf1_{A^c}u)\rangle
  -\langle W_{A^c},K(\mathbf1_Au)\rangle.
\]
Expanding the two cuts, the terms linear in \(\varepsilon\) cancel exactly:
\[
L_A(u)=\langle W,P_-u\rangle
       +\tfrac12\langle \varepsilon W,K(\varepsilon u)\rangle .
                                                               \tag{3}
\]
The two exterior summands in \(L_A\) both have disjoint input and output support.

Put \(Z_t=\langle\varepsilon W,K(\varepsilon u_t)\rangle\). Its mean is the part of \(\langle W,Ku_t\rangle\) with both coordinates in the same class. In particular,
\[
|\mathbb E Z_t|\ll \frac{d}{\sqrt n}\|W\|\|u_t\|.
                                                               \tag{4}
\]
To control its fluctuations, write the coefficient of \(\varepsilon_B\varepsilon_D\) for classes \(B,D\) as \(\sum_{x\in B,y\in D}W_x K_{xy}u_t(y)\). By flatness its absolute value is \(O(n^{-1/2}\|\mathbf1_B W\|_1\|\mathbf1_D u_t\|_1)\). The squared sum of these coefficients is at most \(O(d^2\|W\|^2\|u_t\|^2/n)\).

For \(q\ge2\), the \(L^q\) norm of the centered quadratic sum is therefore \(O(qd\|W\|\|u_t\|/\sqrt n)\). To see this, randomly divide the class labels into two groups. The off-diagonal ordered sum equals four times the partition average of the sum with its first and second labels in the two respective groups. In each fixed partition, apply the independent-sign linear moment bound twice, with Minkowski between the applications. The linear bound \(O(\sqrt q)\) times the coefficient norm follows from \(\prod_i\cosh(\lambda b_i)\le\exp(\lambda^2\sum_i b_i^2/2)\). Taking \(q\) of order \(\log(2+T)\) and a union bound over the charged times gives, with probability \(1-O(T^{-2})\), a single \(A\) with
\[
|Z_t|\ll \frac{d\log(2+T)}{\sqrt n}\|W\|\|u_t\|
\quad\text{at every charged time}.
                                                               \tag{5}
\]
The same choice works for any subsequent choice of time interval of length \(O(h)\) and weights \(0\le b_t\le1\) there. By (1),
\[
\boxed{\quad
L_A\Big(\sum_t b_tu_t\Big)=
\Big\langle W,P_-\sum_t b_tu_t\Big\rangle
 + O\!\left(\frac{d\log(2+T)}{\kappa}\right).
\quad}                                                         \tag{6}
\]
This uses \(R^2/\sqrt n=O(T^{-1})\). Choosing \(d=o(\kappa\sqrt T/\log(2+T))\) makes the error subcritical. In particular the actual endpoint weight from the localized test has \(s L_A(\widetilde C)\gg R^2\), for its original polarity \(s\). The two individual comparisons in (4) of the localized test sum to \(s L_A(\widetilde C)\), so at least one has that sign and order.

## Reflection pairs and coset exclusions

With just reflection pairs as classes, the means satisfy the stronger total bound \(\sum_t|\mathbb E Z_t|=O(T^{-1/2})\) by the second bound of (2). The variance bound and the first bound of (2) give \(\sum_t\mathbb E|Z_t-\mathbb E Z_t|^2=O(T^{-1})\). Thus one choice of the two cuts gives, simultaneously for every \(0\le b_t\le1\) supported on at most \(O(h)\) times, an error \(O(\kappa^{-1/2}+T^{-1/2})\) in (6), by Cauchy–Schwarz. No interval premise is needed for this version.

For a subgroup \(H\le\mathbb Z/n\mathbb Z\), use classes \((x+H)\cup(-x+H)\) of size at most \(2|H|\). If \(|H|=o(\kappa\sqrt T/\log(2+T))\), the exterior sums still retain the critical sign, and no pair in them has \(y-x\in H\) or \(y+x\in H\). This exclusion concerns the actual time-normalized source and fixed probe, with both complementary cuts accounted for.

The coefficient estimate also allows \(d\) in (4)–(6) to be replaced by \(\sqrt{d\,d_W}\), where \(d_W=\max_B|\operatorname{supp}(W)\cap B|\). In the proof use \(\sum_B\|\mathbf1_B W\|_1^2\le d_W\|W\|^2\); the input-side bound with \(d\) is unchanged. Thus the admissible coset size can be larger when the actual output occupies few sites per class. The same union bound can cover any fixed polynomial number of probes chosen from the orbit before the coloring.

The remaining prime-uniform estimate concerns the signed exterior transport relative to the local debit on these cuts. The fixed choice and coset exclusions narrow its allowed structure. The high-credit case, low-credit net displacement, and later ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-fixed-exterior-split-check.py) uses the same coloring at every charged time. It verifies marked and bulk normalization and (3) from independent transports across each side, checks the coset exclusion, and measures the error for the actual endpoint weights and all unweighted windows of the same width. Seven distinct primes through \(1000033\) and both orientations of two square orders were used. The largest identity residual was below \(4\times10^{-18}\).

At \(p=1000033\) the centered decline pairing was about \(0.00107643\), and the complementary-cut sum for the sampled reflection coloring was \(0.00102077\). The second replay used classes up to size \(60\). In particular, at \(p=997\) with subgroup size \(6\), the finite decline comparison changed from \(0.00268810\) to \(0.00115919\). These comparisons check the identities on particular cuts and finite widths.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-fixed-exterior-split-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-fixed-exterior-split-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 --distance-factor 3 \
  --subgroup-size 30 --seed 4 --primes 997 1201 12553 100049
~~~
