# Zero-floor transport for the prescribed delayed-window tail

2026-11-27. Research draft for the first delayed-window estimate. Set
\(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\),
\(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(d=b-a\), as in the
[original window](delayed-window-negative-spectrum.md). The all-prime
\(o(\sqrt n)\) estimate remains open. R218 remains on hold.

Use \(y_t^\rho=\sqrt n z_t^\rho\) and \(\psi_t^\rho=\sqrt n\phi_t^\rho\)
for the orbit at floor \(\rho\in\{\tau,0\}\). Both orbits start at zero
and have the same root weight one. Put \(A_{+,t}^{*,\tau}=(\psi_t^\tau+y_t^\tau)/2\).
All norms and inner products below are counting ones.

## 1. Charging the actual positive occupation to the zero-floor orbit

For an integer lag \(\ell\ge0\), let
\(D_{t,\ell}=z_t^\tau-z_{t+\ell}^0\) and
\(V_{t,\ell}=\phi_t^\tau-\phi_{t+\ell}^0\). Define the scalar
\[
Q_{t,\ell}=\sum_i\left(
\phi_t^\tau(i)\phi_{t+\ell}^0(i)
-z_t^\tau(i)z_{t+\ell}^0(i)-4\sqrt{w_i^\tau w_i^0}
\right)\ge0.
\]
Each summand is nonnegative by Cauchy–Schwarz in two dimensions,
including at the root. For \(J\) the constant projection, the
parallelogram identity and \(K^2=I-J\) give
\[
\|D_{t+1,\ell}\|_2^2+\|D_{t+1,\ell}-D_{t,\ell}\|_2^2
+Q_{t,\ell}+\tfrac12\|JV_{t,\ell}\|_2^2
=\|D_{t,\ell}\|_2^2+2\tau(1-1/n).
\tag{1}
\]
In fact \(D_{t+1,\ell}=(D_{t,\ell}+KV_{t,\ell})/2\) and
\(\|V_{t,\ell}\|_2^2-\|D_{t,\ell}\|_2^2
=4\tau(1-1/n)-2Q_{t,\ell}\). The same-time case is the
[previous cross-floor identity](delayed-window-terminal-occupation.md#以零底轨迹定位同一批频率).
The lagged comparison starts at \(-z_\ell^0\), so
\[
\sum_{0\le t<N} Q_{t,\ell}\le 2\ell+2N\tau,
\qquad
\|y_t^\tau-y_t^0\|_2^2\le 2nt\tau.
\tag{2}
\]

Off the root, the zero-floor activation is \(|y_{t+\ell}^0|\)
in scaled units. At a coordinate where \(y_{t+\ell}^0(i)<0\),
the corresponding summand of \(Q_{t,\ell}\) is exactly
\(2(-y_{t+\ell}^0(i))_+ A_{+,t}^{*,\tau}(i)/n\).
Set \(x_i=(-y_b^0(i))_+\). For \(i\ne0\), write
\[
C_i=|y_a^0(i)|+\sum_{a<t<b}A_{+,t}^{*,\tau}(i).
\]
For any integer \(L\ge0\), let
\[
M_{t,L}(i)=\frac1{L+1}\sum_{\substack{0\le\ell\le L\\ t+\ell\le b}}
(-y_{t+\ell}^0(i))_+ .
\]
The terms beyond \(b\) are zero in this average. Given
\(\lambda>0\), define
\[
G_i=\mathbf1_{x_i>0}\sum_{a<t<b}
 A_{+,t}^{*,\tau}(i)\mathbf1_{M_{t,L}(i)\ge\lambda x_i}.
\]
Thus \(0\le G_i\le C_i\). Multiply the defining condition by
the actual positive activation, sum in \(t,i\), and use (2)
over the lags. This gives the joint weighted bound
\[
\sum_{i\ne0}x_iG_i\le\frac{n}{2\lambda}(L+2b\tau).
\tag{3}
\]
For every \(\eta>0\), both hinges below are at most \(x_i/d\)
and the pointwise increase in the hinge is at most \(G_i/d\).
Consequently
\[
0\le\sum_{i\ne0}
\left(\left(\frac{x_i-C_i+G_i}{d}-\eta\right)_+^2
-\left(\frac{x_i-C_i}{d}-\eta\right)_+^2\right)
\le\frac{n(L+2b\tau)}{\lambda d^2}.
\tag{4}
\]
For instance \(L=\lfloor T^{1/8}\rfloor\) and
\(\lambda=T^{-1/8}\) give \(O(n^{5/12})=o(\sqrt n)\). The
same-time choice \(L=0\), \(\lambda=T^{-1/4}\) gives the same
error order and removes the occupation whenever the zero-floor
history is negative by at least \(T^{-1/4}\) times its terminal
negative height. Neither choice erases the remaining positive
occupation of the original orbit.

## 2. Replace the terminal state by a single sparse transported activation

Define \(F=E-U\) from the original window. The
[terminal identity](delayed-window-terminal-occupation.md#固定阈值下的等价条件)
and (2) give, off the root,
\[
F_i=\frac{x_i-C_i}{d}+e_i+u_i,\qquad
\|e\|_2^2=O(n^{1/3}),\quad \|u\|_\infty=O(T^{-1/2}).
\tag{5}
\]
Indeed, replacing the two true endpoints costs at most
\(O(n(a+b)\tau/d^2)\) in squared norm. The original terminal
remainder has squared norm \(O(n^{1/4})\). At the two bulk endpoints,
\(A_{-,b}^{*,\tau}-(-y_b^\tau)_+\) is bounded by \(\sqrt\tau\)
and \(\psi_a^\tau-|y_a^\tau|\) by \(2\sqrt\tau\). The
actual occupation coefficients need no replacement. The original
mark estimate ensures \(F_0<0\) for sufficiently large eligible primes.

The logarithmic temporal activation bound of
[R8](../../research/astra-iterate-8.md#3-a-logarithmic-bound-for-instantaneous-mass),
at the zero floor, gives \(\sum_i|y_b^0(i)|=O(n\log(2+T))\).
Take \(B=\sqrt T/\log^2(2+T)\), and define a terminal source
\[
W_i=\mathbf1_{i\ne0}(|y_b^0(i)|-B)_+.
\]
The orbit gives \(K\psi_b^0-y_b^0=2\sqrt n(z_{b+1}^0-z_b^0)\).
The [uniform speed bound](delayed-window-terminal-occupation.md#末端速度)
shows that this residual divided by \(d\) has squared norm
\(O(n/(d^2\sqrt T))=O(n^{1/6})\). The omitted bulk part of
\(\psi_b^0\) is \(\min(|y_b^0|,B)\). Its squared norm is at
most \(B\sum_i |y_b^0(i)|\). Its transport divided by \(d\) thus
costs \(O(nB\log(2+T)/d^2)=O(\sqrt n/\log(2+T))\) in squared
norm. The omitted marked entry has size \(O(\sqrt{nT})\)
by the energy estimate. The Jacobi entry bound \(|K_{ij}|\le
\sqrt p/n\) makes its transported contribution divided by \(d\)
uniformly \(O(T^{-1/2})\). Thus, off the root,
\[
\frac{y_b^0}{d}=\frac{KW}{d}+e'+u',\qquad
\|e'\|_2^2=o(\sqrt n),\quad \|u'\|_\infty=o(1).
\tag{6}
\]
In particular \(|\operatorname{supp}W|=O(n\log^3(2+T)/\sqrt T)=o(n)\).

## 3. Exact asymptotic obligation

Set \(C_i^{\rm keep}=C_i-G_i\). For all fixed positive thresholds,
the original tail condition is equivalent to
\[
\boxed{\quad
\sum_{i\ne0}\left(-\frac{(KW)_i+C_i^{\rm keep}}d-\eta\right)_+^2
=o(\sqrt n)\qquad(\eta>0).
\quad}
\tag{7}
\]
To verify the quantifiers, perturbing a vector by an \(o(1)\)
uniform error and an \(o(n^{1/4})\) counting-norm error preserves
the family of claims for all positive fixed thresholds. In each
direction use the other vector at threshold \(\eta/2\), add the
absolute counting-norm error and take second norms. Equation (5)
reduces the original claim to the left hinge in (4) before
deletion. Equation (4) allows the deletion at the same threshold.
Because \(C_i^{\rm keep}\ge0\) and \(\eta>0\),
\((x_i-C_i^{\rm keep}-\eta d)_+
=(-y_b^0(i)-C_i^{\rm keep}-\eta d)_+\).
Equation (6) gives (7).

In particular a failure at a fixed threshold yields a nonnegative
test \(v_i=(-(KW)_i/d-C_i^{\rm keep}/d-\eta)_+\), zero at the
root, with \(\|v\|_2^2\gg\sqrt n\) on a subsequence. It obeys the
exact signed relation
\[
-\langle v,KW\rangle
=d\|v\|_2^2+\eta d\|v\|_1+\langle v,C^{\rm keep}\rangle .
\tag{8}
\]
The convolution in (8) is against the bulk, above-cutoff activation
of one specified zero-floor state. The receiver and the retained
occupation belong to the same prescribed window. An arithmetic
upper bound at the signed scale in (8) remains necessary. The
contraction bound alone only gives \(O(n/T)\) for the squared tail.
The entry bound gives \(\|(KW)/d\|_\infty=O(\sqrt T\log(2+T))\),
so a failure needs \(\gg\sqrt T/\log^2(2+T)\) receivers.
Each contributing receiver has \(|(KW)_i|>\eta d\). The energy
bound and contraction give \(O_\eta(n/T)\) such receivers.

## Reproducible finite checks

Run `OPENBLAS_NUM_THREADS=1 .venv/bin/python -B coordination/roadmaps/delayed-window-zero-floor-transport-check.py`
from the repository root. The [checker](delayed-window-zero-floor-transport-check.py)
checks (1), the bound (3), the square-hinge comparison (4), the exact
pre-approximation terminal identity used in (5), and (8). It uses
dense trigonometric evaluation at prime orders 13 and 101 and FFTs
at 9413, 37253 and square orders \(47^2\) and \(97^2\). For each
order it tests look-ahead lengths 0 and 3. The largest residual of
(1) was \(1.50\cdot 10^{-15}\) in the unscaled norm convention.
These are floating-point consistency checks at finite sizes.
