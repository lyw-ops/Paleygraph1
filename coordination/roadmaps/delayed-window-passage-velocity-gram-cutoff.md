# A coefficient cutoff on the instantaneous velocity comparison

At an eligible high-credit time the negative-sector source has the size of the actual velocity. Interpolating this smaller row gives a lower height cap. The prime four-shift estimate then removes the large centered coefficients of the two-pass matrix at the single-time scale. The deductions await independent review.

## A capped representative of the negative velocity

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), and \(\delta=\kappa/\sqrt T\). Take the [bounded-height credited receiver](delayed-window-passage-static-endpoints.md#retaining-a-bounded-height-receiver) before the high-credit selection. Thus \(F\ge0\), \(\|F\|=O(R)\), \(\|F\|_\infty=O(T^{-1/4})\), and \(|\operatorname{supp}F|=O_\eta(\sqrt n)\).

At an eligible time \(t\) of the [current negative probe](delayed-window-passage-current-negative-probe.md#robust-choices-of-the-two-times), write
\[
W_t=\sigma M K F,\qquad
M=\operatorname{diag}(m_i),\quad 0\le m_i\le1,\quad
|\operatorname{supp}m|/n=\rho=O(T^{-1/2}),
\]
where the sign \(\sigma\in\{1,-1\}\) is fixed on the original output polarity. The smooth negative cutoff is included in \(m\). On the zero bulk floor put
\[
\nu=P_-U_t/U_t(0)=-P_-v_t/U_t(0),\qquad
A_t=(t+1)^{-1/4}/U_t(0).
\]
The velocity bound gives \(\|\nu\|=O(A_t)\), and eligibility gives \(s\langle W_t,\nu\rangle\gg\delta\) with the original required sign \(s\). This uses the raw projected pairing, which dominates the eligible pairing with its nonnegative deletion penalty.

Partition the receiver support into a bounded number of sets of size at most \(c\sqrt n\), with \(c>0\) sufficiently small and fixed. One piece \(f\) of \(F\) has \(s\sigma\langle Kf,M\nu\rangle\gg\delta\). The mask and time are those selected using the original \(F\). Include the support of \(f\), the mark, and all sites where \(|\nu_i|>H A_t n^{-1/4}\) in a set \(D\), where \(H\) is a sufficiently large fixed constant. Then \(|D|\le c\sqrt n+O(1+\sqrt n/H^2)\).

Apply the [positive-sector interpolation](delayed-window-passage-positive-sector-height-cap.md#exact-removal-of-the-high-input-sites) to \(\nu\) on \(D\): subtract \(P_+ I_D^{\mathsf T}(I_D P_+ I_D^{\mathsf T})^{-1}I_D\nu\) and call the resulting row \(S\). The inverse has bounded norm by flatness. Since \(J\nu=0\), this gives
\[
JS=0,\quad I_D S=0,\quad P_-S=\nu,\quad
\|S\|=O(A_t),\quad \|S\|_\infty=O(A_t n^{-1/4}).
                                                               \tag{1}
\]
For the last bound, the off-set interpolation is \(O(\sqrt{|D|}A_t/\sqrt n)\), and \(\nu\) on \(D^c\) already has the chosen height. The interpolation coefficients in this velocity version can have either sign. The sign-specific comparison is now
\[
s\sigma\left(\langle f,KM S\rangle
                      -\langle f,KMK S\rangle\right)\gg\delta.
                                                               \tag{2}
\]
On the original polarity masks, \(\sigma=-1\) for growth and \(\sigma=1\) for decline, so \(s\sigma=-1\) in both cases. The representative \(S\) is built from the actual negative-sector velocity. The original positive-activation formulation and its nearby-negative cut remain available as a separate representation.

## Four-shift counting for the soft mask

Let \(\bar m=n^{-1}\sum_i m_i\) and \(H_M=KMK-\bar m(I-J)\). The [static exceptional-entry estimate](delayed-window-passage-static-endpoints.md#a-four-shift-cutoff-on-each-static-matrix) holds for this weighted mask. To see this, let \(d(u)\) count off-diagonal ordered pairs with \(|H_M(x,y)|>u\), and sum over them with their actual signs. With \(\kappa_x(i)=\sqrt n K_{ix}\), use Cauchy–Schwarz in \(i\), with \(\|m\|_{L^2}\le\sqrt\rho\) in normalized counting measure, and use the [quadratic second moment](delayed-window-passage-large-coefficients.md#moments-for-quadratic-sums-and-their-prefixes) for the signed sum of \(\kappa_x\kappa_y\). The centering costs at most \(d(u)\bar m/n\). Consequently
\[
d(u)(u-\bar m/n)\ll\sqrt\rho\bigl(\sqrt{d(u)}+p^{-1/4}d(u)\bigr).
\]
For \(\lambda=C\sqrt\rho\,p^{-1/4}\), with \(C\) sufficiently large, this gives \(d(u)\ll\rho/u^2\) for \(u\ge\lambda\), and
\[
\sum_{\substack{x\ne y\\ |H_M(x,y)|>\lambda}} |H_M(x,y)|
\ll \rho/\lambda=O(T^{1/2}).
\]
The case \(\rho=0\) gives no contribution.

The mean term in (2) is zero exactly by \(JS=0\) and \(S|_{\operatorname{supp}f}=0\). This support condition also removes both diagonals in (2). The weighted large part of \(H_M\) costs at most
\[
O(T^{-1/4}A_t n^{-1/4}T^{1/2})
=O(T^{-1/2}A_t)=o(\delta).
                                                               \tag{3}
\]
Indeed \(A_t=O(T^{-1/8}\log(2+T))\) uniformly in the delayed window, and \(\kappa\to\infty\). This cost is subcritical at a single eligible time for either endpoint.

Using (3), the coefficient matrix retained in (2) is \(KM\) minus the retained centered \(H_M\) on the off-diagonal. Every coefficient is \(O(T^{-1})\), by \(\lambda=O(T^{-1})\) and flatness of \(KM\). Thus the remaining sign-specific pairing must satisfy
\[
\sum_{\text{sign-favorable retained pairs}} f_x|S_y|\gg\kappa\sqrt T .
                                                               \tag{4}
\]
Here favorable means that \(s\sigma f_x\) times the retained coefficient times \(S_y\) is positive. At least \(\gg\kappa T^{3/2}(t+1)^{1/4}U_t(0)\) such pairs are needed by the two height caps. A further relation \(\Lambda\) of adjacency norm \(o(\kappa T^{1/4}(t+1)^{1/4}U_t(0))\) is removable by bounding its absolute weighted sum by \(\|f\|\|S\|\|A_\Lambda\|\).

For a smaller actual support density the same argument gives a favorable pair weight \(\gg\delta/(\lambda+n^{-1/2})\). The corresponding relation budget is \(o(\delta/((\lambda+n^{-1/2}) R A_t))\).

The remaining estimate is a prime-uniform upper bound on this small-coefficient signed sum, with the correcting row from the actual velocity. The high-credit case and the full first tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-velocity-gram-cutoff-check.py) constructs the current soft mask, a receiver subrow, and the interpolated velocity on the original orbit. It verifies the velocity-sector identity, the zero sites and mean, and the sign comparison against its direct one-pass and two-pass forms. It then computes the centered matrix rows for every coordinate in the finite receiver subrow. Six primes through \(1000033\) and both orientations of two square orders passed, with the four identity residuals below \(1.4\times10^{-15}\).

The finite coefficient cutoffs are smaller than the large-constant asymptotic cutoff and were chosen to exercise both slices. At \(p=1000033\), time \(10\), the finite receiver had \(12\) sites. The full signed comparison was about \(1.5019\times10^{-5}\), with \(5.3824\times10^{-6}\) on the large-coefficient slice and \(9.6367\times10^{-6}\) in the retained comparison. These are floating-point checks of the identities.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-velocity-gram-cutoff-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-velocity-gram-cutoff-check.py \
  --height-factor .015 --coefficient-factor .015 --max-sites 96 --receiver-pairs 10 \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 \
  --primes 997 12553 100049 --square-roots 313
~~~
