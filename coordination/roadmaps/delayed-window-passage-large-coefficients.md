# A global cutoff for the large Jacobi column products

The fixed-degree prime moment comparison bounds the total number of large off-diagonal entries across the entire nested family. Applying it to quadratic sums of Jacobi columns, and ordering the pairs by their witnessing masks, gives a global bound where the rowwise estimate only bounds one neighborhood at a time. In the critical passage test it deletes all entries above a fixed multiple of \(T^{-3/4}\) at \(O(T^{3/8})\) cost. The deductions await independent review.

## Moments for quadratic sums and their prefixes

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\), and put \(\kappa_x(i)=\sqrt nK_{ix}\). Use the normalized \(L^q\) norm in the variable \(i\in G=\mathbb Z/n\mathbb Z\). The [fixed-degree moment comparison for the actual Jacobi columns](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts) replaces any product of at most \(4s\) such columns by its independent-angle moment at error \(O_s(p^{-1/2})\). This is the comparison from the two lifts and [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). It includes repeated shifts.

For a real coefficient array \(a_{xy}\) with \(a_{xx}=0\) and fixed integer \(s\ge1\), let \(Z(i)=\sum_{x,y}a_{xy}\kappa_x(i)\kappa_y(i)\). Then
\[
\|Z\|_{L^{2s}}\ll_s
  \left(\sum_{x,y}a_{xy}^2\right)^{1/2}
  +p^{-1/(4s)}\sum_{x,y}|a_{xy}| .                              \tag{1}
\]
Indeed the \(2s\)-th moment of \(Z\) has at most \(4s\) shifts in each term, with total absolute coefficient sum \((\sum|a_{xy}|)^{2s}\). In the independent model let \(X_x=\sqrt{p/n}\cos\Theta_x\). Randomly partition the coordinate indices into \(A,B\), independently with probability \(1/2\) at each coordinate. The independent-model quadratic sum is four times the partition average of \(\sum_{x\in A,y\in B}a_{xy}X_xX_y\), because \(x\ne y\). For a fixed partition, apply the linear independent moment bound after conditioning on \(X_y\), \(y\in B\), then use Minkowski on the sum of squares of the linear forms \(\sum_{y\in B}a_{xy}X_y\). A second linear moment bound gives \(O_s((\sum a_{xy}^2)^{1/2})\) in \(L^{2s}\). Taking the \(2s\)-th root of the comparison error proves (1). The argument treats \((x,y)\) and \((y,x)\) as separate ordered pairs when both occur.

Now order any list of \(d\) distinct off-diagonal ordered pairs \((x_j,y_j)\) with signs \(\epsilon_j\in\{1,-1\}\). For \(s>1\), (1) gives the log-free maximal estimate
\[
\left\|\max_{k\le d}\left|
 \sum_{j\le k}\epsilon_j\kappa_{x_j}\kappa_{y_j}\right|\right\|_{L^{2s}}
\ll_s \sqrt d+p^{-1/(4s)}d.                                    \tag{2}
\]
For this step, pad the ordered list to a power of two with zero increments and split every prefix into at most one dyadic block of each length. At depth \(u\), the block sizes \(d_B\) sum to \(d\) and have maximum \(O(d\,2^{-u})\). The norm of the maximum block sum at that depth is at most
\[
O_s\!\left(\Big(\sum_B d_B^s\Big)^{1/(2s)}
          +p^{-1/(4s)}\Big(\sum_B d_B^{2s}\Big)^{1/(2s)}\right).
\]
Both terms sum geometrically over the depths for \(s>1\). The same proof works for suffixes by reversing the list. For \(s=1\) the first term instead costs \(O(\sqrt d\log(2+d))\) after summation, while the error term still sums geometrically.

## Counting all exceptional entries at once

Let \(E_I\) be any nested family of masks with union \(E\) of size \(S\), and put \(\rho=S/n\). Use the centered double transport matrix from the [bulk-displacement reduction](delayed-window-passage-displacement.md#removing-sparse-spatial-relations-at-the-displacement-scale),
\[
H_I^\circ=K D_{E_I}K-\frac{|E_I|}{n}(I-J).
\]
Write \(\Lambda_\lambda=\{(x,y):x\ne y,\ \max_I|H_I^\circ(x,y)|>\lambda\}\). If \(S=0\) it is empty. Otherwise for each of its \(d\) ordered pairs choose a witnessing mask \(I_j\) and the sign \(\epsilon_j\) of the entry there. Order the family increasingly by inclusion, then order the pairs by witnessing mask. The signed sum of the uncentered entries is
\[
\frac1n\sum_{i\in E}\sum_{j:i\in E_{I_j}}
               \epsilon_j\kappa_{x_j}(i)\kappa_{y_j}(i).
\]
For fixed \(i\), the inner summation is a suffix of the list, since the masks are nested. Off the diagonal the two centered and uncentered entries differ by at most \(\rho/n\). Hölder in \(i\) and (2) therefore give, for \(\lambda\ge 2\rho/n\),
\[
d\lambda/2\ll_s \rho^{1-1/(2s)}(\sqrt d+p^{-1/(4s)}d),\qquad s>1.
                                                               \tag{3}
\]
The upper bound uses the single \(L^{2s}\) maximum over the pair list. It does not sum separate bounds over the receiver or source rows.

In particular the fourth moment of the quadratic sum, using eight shifts, gives
\[
\boxed{\quad
|\Lambda_\lambda|\ll \rho^{3/2}/\lambda^2
\quad\text{for}\quad \lambda\ge C\rho^{3/4}p^{-1/8}.
\quad}                                                         \tag{4}
\]
Here \(C\) is a sufficiently large absolute constant. Under this hypothesis the term linear in \(d\) in (3) can be absorbed. The bound holds uniformly over the choice and lengths of the nested masks. Centering and the omitted diagonal allow the independent quadratic estimate in (1).

## Deletion on the original first-tail test

In the critical regime \(R=T^{1/4}\), \(\rho=O(T^{-1/2})\) and \(p\asymp T^3\). Put \(\lambda=C\rho^{3/4}p^{-1/8}\), so that \(\lambda=O(T^{-3/4})\). Then (4) gives \(|\Lambda_\lambda|=O(p^{1/4})\) and
\(\|\mathbf1_{\Lambda_\lambda}\|_{2\to2}\le\|\mathbf1_{\Lambda_\lambda}\|_{\mathrm F}=O(p^{1/8})\).
The [static relation bound for actual displacements](delayed-window-passage-displacement.md#removing-sparse-spatial-relations-at-the-displacement-scale) therefore bounds their entire signed contribution by
\[
O\bigl(\rho R^2(1+p^{1/8})\bigr)=O(T^{3/8})=o(R^2).
\]
The centered diagonal costs \(O(1)\) by the same relation bound. The remaining signed test uses off-diagonal coefficients whose absolute values are at most \(C\rho^{3/4}p^{-1/8}\) on every block. This deletion makes no assumption about overlap among the exceptional source sets or the actual heights at their source sites.

In particular it decides the earlier overlap test at \(\lambda=T^{-3/4}\ell^2\), with \(\ell=\log(2+T)\). At that height (4) bounds the total count by \(O(T^{3/4}/\ell^4)\). For \(\Gamma_x=\{y:(x,y)\in\Lambda_\lambda\}\), the nonnegative weighted overlap of distinct rows satisfies
\[
\sum_{x\ne x'}F_x F_{x'}|\Gamma_x\cap\Gamma_{x'}|
\le\|\mathbf1_{\Lambda_\lambda}^{\mathsf T}F\|^2
\le|\Lambda_\lambda|\|F\|^2
=O(T^{5/4}/\ell^4).
\]
The bulk-displacement reduction required order \(T^{3/2}\) overlap for a critical contribution in this part.

For a smaller mask union there is a second choice. Using the second-moment prefix bound in (3) gives
\[
|\Lambda_\lambda|\ll \rho \log^2(2+n)/\lambda^2
\quad\text{for}\quad \lambda\ge C\rho^{1/2}p^{-1/4}.
\]
Here the logarithm may be bounded in terms of \(n\) since the list has at most \(n^2\) pairs. Hence the cutoff
\(\lambda=C\max\{\rho^{1/2}p^{-1/4},\rho^{3/2}\log^2(2+n)\}\)
has deletion cost \(O(R^2/\log(2+n)+1)\) by the same relation estimate. One may use the lower of the two cutoffs; neither needs a prescribed relation between the actual union size and its critical upper bound.

The smaller coefficients may still carry the critical signed transfer, even when all large entries are removed. A prime-uniform estimate for their actual displacement weights and the full first tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-large-coefficients-check.py) builds the nested masks from the actual positive-floor orbit. It counts centered off-diagonal entries on the full matrix for small fields and on a panel for larger fields. For selected witnessed pairs it checks the joint signed sum against the prefix formula on the entire character group and checks the Hölder and dyadic inequalities used above. The two replays cover seven different primes through \(1000033\) and both orientations of two square orders. The largest witness identity residual was below \(6\times10^{-14}\).

The finite probe cutoffs are fractions of the observed mask density to give nonempty lists for the identity test. For instance the 128-index growth panel at \(p=1000033\) contained 2,964 ordered pairs above a cutoff of \(0.0005221\), with maximum coefficient about \(0.002829\). The cutoff and maximum are below the scale \(\rho^{3/4}p^{-1/8}\simeq0.02296\) in the proof for this mask. The finite counts exercise the witness identity at those lower thresholds. The computations are floating point.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-large-coefficients-check.py \
  --primes 29 61 997 1997 12553 100049 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-large-coefficients-check.py \
  --panel 128 --coefficient-factor .008 --primes 1000033 --square-roots 313
~~~
