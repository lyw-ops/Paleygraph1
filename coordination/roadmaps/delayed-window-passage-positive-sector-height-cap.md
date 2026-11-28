# A height cap by positive-sector interpolation

The marked one-row comparison allows the high input coordinates to be removed together with the mark. A positive-sector interpolant preserves the full negative-sector projection. The resulting transported row has height \(O(q/U_t(0))\) everywhere and is exactly zero on the selected high set. The deductions await independent review.

## Exact removal of the high input sites

Use an eligible time \(t\) and the actual current negative probe \(W_t\) of the [one-row test](delayed-window-passage-marked-plus-column.md). Keep the zero-bulk-floor \(U_t\), \(q=(b-a)/\sqrt n\asymp T^{-1/2}\), \(R=T^{1/4}\), and \(\delta=\kappa/\sqrt T\). The hypotheses include \(\|U_t\|=O(R)\), \(\|W_t\|=O(R)\), \(\|W_t\|_\infty=O(q)\), \(\|W_t\|_1=O(\sqrt n)\), and \(W_t U_t=0\). Also \(W_t(0)=0\) and \(U_t(0)\gg 1/\ell\) for \(\ell=\log(2+T)\).

Let \(H\) be a sufficiently large fixed constant and take
\[
D=\{0\}\cup\{i\ne0:U_t(i)>Hq\},\qquad
y=U_t/U_t(0),\qquad y_{\rm c}=(I-J)y.
\]
The size is \(s_D=O(1+\sqrt n/H^2)\), by \(\|U_t\|^2=O(R^2)\). Write \(I_D\) for restriction to \(D\). Flatness and the bound on \(s_D\) give
\[
\|I_D(K-J)I_D^{\mathsf T}\|
\ll s_D/\sqrt n<1/2
\]
for large enough \(H\) and \(T\). Hence \(I_D P_+ I_D^{\mathsf T}\) is invertible with bounded inverse. Define
\[
\alpha=(I_D P_+ I_D^{\mathsf T})^{-1} I_D y_{\rm c},
\qquad
G=P_+ I_D^{\mathsf T}\alpha,\qquad
S=y_{\rm c}-G.
\]
Then \(JS=0\), \(I_D S=0\), and \(P_- S=P_-y\) exactly. Removing the global mean before interpolation yields both exact zeros and the unchanged projection in the same row.

We have \(\|\alpha\|\ll R/U_t(0)\) and \(\|\alpha\|_1\ll \sqrt{s_D}\,R/U_t(0)\). Off \(D\), the indicator term in \(P_+\) vanishes, so
\[
\|G\mathbf1_{D^c}\|_\infty
\ll \frac{\sqrt{s_D}\,R}{\sqrt n\,U_t(0)}
\ll \frac{q}{H U_t(0)}
\]
for fixed \(H\) and large \(T\). The global mean of \(y\) is \(O(\ell/(\sqrt n\,U_t(0)))\). Since \(U_t\le Hq\) on \(D^c\), the resulting row satisfies
\[
\boxed{\qquad
I_DS=0,\qquad
\|S\|_\infty\ll Hq/U_t(0),\qquad
\|S\|\ll R/U_t(0).
\qquad}                                                         \tag{1}
\]
The interpolation coefficients on \(D\) are positive. Indeed \(\alpha=2I_D y_{\rm c}-I_D(K-J)I_D^{\mathsf T}\alpha\), with the second term bounded in supremum norm by \(O(q/(H U_t(0)))\) by the same flatness calculation. The bulk entries of \(I_Dy_{\rm c}\) exceed \(Hq/U_t(0)-O(\ell/(\sqrt n U_t(0)))\), and its marked entry is \(1-o(1)\). Thus the correction uses the original mean and a positive linear combination of the positive-sector columns at the high input sites. In particular \(W_t\) vanishes on \(D\), and its matching local half debit is
\[
\tfrac12\langle W_t,S\rangle=-\tfrac12\langle W_t,Jy+G\rangle .
\]

## Transport after interpolation and pruning

One may select one complementary reflection coloring simultaneously for all eligible \(t\). Apply the [quadratic coloring estimate](delayed-window-passage-fixed-exterior-split.md#complementary-cuts-and-their-error) to the actual pairs \((W_t,S)\), with \(\|S\|=O(R\ell)\). The resulting error is \(O(\ell^2/T)=o(\delta)\). The unpruned projected pairing is exactly the original \(P_-y\) pairing. Therefore the already-budgeted nearby-negative cut can now be applied only to \(y\) on \(D^c\) in the exterior transport. The correction \(Jy+G\) and the local debit remain complete. The error is at most the original deletion penalty, since the deleted first mass has only decreased. The input on \(D\) remains zero, and the bound in (1) continues to hold for the pruned transported row, with a changed absolute constant.

In particular the contribution of a set of \(m\) ordered pairs in the pruned exterior terms is at most
\[
O\big(m\,n^{-1/2}q^2/U_t(0)\big).
\]
It is removable at the normalized scale whenever \(m=o(\kappa T^2 U_t(0))\). This gives \(o(\kappa T^2/\ell)\) arbitrary pairs uniformly, and \(o(\kappa T^2)\) at late times. Independently the flat matrix bound and \(\|S\|\ll R/U_t(0)\), also valid after the cut, allow any relation of adjacency norm \(o(T\delta U_t(0))=o(\kappa\sqrt T\,U_t(0))\). In particular this applies to a union of that many relative offsets. The complete corrected debit stays in both comparisons.

Thus a critical high-credit failure persists with a bounded-height, mark-free exterior input supported away from every high positive site, and after the indicated relation deletions. A uniform upper bound on the remaining signed comparison is still needed.

## Finite replay

The [checker](../../research/paley-delayed-passage-positive-sector-height-cap-check.py) builds the interpolant on the original orbit rows and checks the zero coordinates, mean, negative-sector projection, off-set height bound, and complementary-cut identity. Six primes through \(1000033\) and both orientations of two square orders passed. The largest projection residual was below \(9\times10^{-16}\).

The finite runs limit the selected set size and raise the effective cutoff when needed to test an invertible compression. In the lower-height run at \(p=1000033\), time \(319\), the selected set contained \(127\) sites including the mark. The largest original bulk coefficient after mark normalization was about \(0.011049\), and the largest coefficient of the corrected row about \(0.006391\). These are floating-point identity checks with finite cutoffs.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-positive-sector-height-cap-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-positive-sector-height-cap-check.py \
  --height-factor .001 --max-sites 128 \
  --primes 997 12553 100049 1000033 --square-roots 313
~~~
