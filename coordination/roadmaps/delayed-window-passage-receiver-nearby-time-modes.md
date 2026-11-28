# Nearby time frequencies in the receiver power

The receiver-growth test can require off-diagonal spatial power from pairs of original time frequencies that differ by at most a constant times \(1/H\) in physical frequency. Here \(H\) is the length of the actual comparison. The spatial deletion budget of the preceding test is retained on each resulting time-frequency row. This uses the actual negative activations and keeps their temporal phases. The deductions await independent review.

## A positive weight on the actual comparison interval

Use the [zero-extended negative-state representation](delayed-window-passage-receiver-spatial-band.md#an-exact-band-source-from-the-zero-extended-negative-states) on the original positive floor at critical energy. On the time circle of length \(N=16T\) put
\[
Z=\mathsf C*V^{(0)},\qquad \nu=P_-\nabla Z,\qquad
\mathsf C=\mathsf J_k-\mathsf L_m*\mathsf J_k .
\]
Here \(R=T^{1/4}\), \(k\asymp\sqrt T\), \(\ell=N/k\asymp\sqrt T\), and \(m=\lfloor\epsilon N/H\rfloor\). The inward-trimmed actual interval \(I\) has length comparable to \(H\), with \(H\gg\sqrt T\) and \(H=o(T)\). The Fourier support of \(Z\) lies in \(m<|h|\le 2(k-1)\). On the fixed receiver piece \(G\) write \(W_t=\mathbf1_G w_t\) and \(f_G=\mathbf1_G f\). The retained signed test is
\[
\sum_{t\in I}\langle W_t,\nu_t\rangle\gg R^2,\qquad
0\le W_t\le f_G,\quad \|f_G\|\ll R,\quad
\|f_G\|_1=\beta T,\quad T^{-1/4}\ll\beta=O(1).
                                                               \tag{1}
\]

Choose \(t_0\) at the center of \(I\). For \(M=\lfloor\delta N/H\rfloor\), where \(\delta>0\) is small and fixed, set
\[
d_t=\left(\frac1M\sum_{j=0}^{M-1}e^{2\pi i j(t-t_0)/N}\right)^2 .
\]
Thus \(|d_t|\) is a nonnegative normalized Fejér profile with peak one. Its values are bounded below by a fixed positive constant on \(I\) when \(\delta\) is small. Its expansion is
\[
d_t=\sum_{j=0}^{2(M-1)}c_j e^{2\pi i j(t-t_0)/N},\qquad
c_j=\frac{\min(j+1,2M-1-j)}{M^2},\qquad \sum_j c_j=1 .
                                                               \tag{2}
\]
In particular \(\sum_t |d_t|^2=O(N/M)=O_\delta(H)\) by Parseval and \(\max_j c_j=1/M\). Also \(\|\nabla d\|_\infty=O(M/N)\) by (2), and \(\|\nabla d\|_2=O(M/N)\|d\|_2\).

Define \(A_t=\mathbf1_I(t)W_t/\overline{d_t}\), set to zero off \(I\). Use the complex inner product conjugate-linear in its first argument. Then \(\langle A_t,d_t\nu_t\rangle=\langle W_t,\nu_t\rangle\) on \(I\). The product rule
\[
P_-\nabla(d_tZ_t)=d_t\nu_t+(\nabla d_t)P_-Z_{t-1}
                                                               \tag{3}
\]
changes the summed test by \(O(R^2 HM/N)=O(\delta R^2)\), using \(\sup_t\|Z_t\|\ll R\). Hence the signed lower bound survives with \(P_-\nabla(dZ)\) as source.

This localized derivative also has a power bound. The first differences of the time kernels have \(\|\nabla\mathsf C\|_1\ll 1/\ell\), by the Jackson derivative estimate and \(\|\mathsf L_m\|_1\le3\). Consequently \(\sup_t\|\nu_t\|\ll R/\ell=O(T^{-1/4})\) on the whole time circle, directly from the critical state norm and convolution. Using (3), the two squared terms are bounded by \(O_\delta(H/\sqrt T)\) and \(O_\delta(R^2/H)\), respectively. Since \(H\gg\sqrt T\), this gives
\[
\sum_t\|P_-\nabla(dZ)_t\|^2\ll_\delta H/\sqrt T .
                                                               \tag{4}
\]

## A narrow group of original time frequencies in each row

Use the unitary temporal Fourier transform and denote it by a tilde in this section. Write \(X_h=\widetilde{P_-\nabla(dZ)}(h)\) and \(Y_h=\widetilde A(h)\). The exact formula is
\[
X_h=(1-e^{-2\pi i h/N})
   \sum_{j=0}^{2(M-1)} c_j e^{-2\pi i jt_0/N} P_-\widetilde Z(h-j).
                                                               \tag{5}
\]
All contributing original time frequencies in one row form an interval of length at most \(2M-1\). Taking \(\delta\) small relative to \(\epsilon\) keeps the widened support at frequencies of order between \(1/H\) and \(1/\sqrt T\). In particular \(2M<m\) eventually. Equations (1)–(4) imply
\[
\operatorname{Re}\sum_h\langle Y_h,X_h\rangle\gg R^2,\qquad
\sum_h\|X_h\|^2\ll_\delta H/\sqrt T .
                                                               \tag{6}
\]
All spatial coordinates of \(Y_h\) are still supported on \(G\).

For the unitary spatial Fourier transform, Minkowski followed by temporal Parseval gives
\[
\begin{aligned}
\left(\sum_h\|\widehat Y_h\|_\infty^2\right)^{1/2}
&\le n^{-1/2}\sum_i\left(\sum_h |Y_h(i)|^2\right)^{1/2}\\
&=n^{-1/2}\sum_i\left(\sum_{t\in I}|W_t(i)/d_t|^2\right)^{1/2}\\
&\ll \sqrt H\,\|f_G\|_1/\sqrt n
\ll \beta\sqrt{H/T}.
\end{aligned}                                                     \tag{7}
\]
Thus spatial-frequency deletions here can be chosen independently for different \(h\). Removing at most \(s\) spatial frequencies in each row of (6) costs, by Cauchy–Schwarz and (7),
\[
O_\delta\bigl(\sqrt s\,\beta H/T^{3/4}\bigr).
                                                               \tag{8}
\]
Let \(D_\beta=T^{5/2}/(\beta^2 H^2)\) as in the previous test. Choose \(s=\lfloor cD_\beta\rfloor\) with \(c>0\) sufficiently small, and delete the \(s\) spatial frequencies of largest magnitude from each \(\widehat X_h\). Write \(x_h\) for the remaining spatial Fourier row and \(X_h^\circ\) for its inverse. Then the retained signed lower bound stays \(\gg R^2\), and \(\|x_h\|_\infty\le\|X_h\|/\sqrt s\). These cuts preserve the original time-frequency interval in every row of (5).

## Off-diagonal spatial correlations within each nearby time-frequency group

By temporal Parseval on \(Y\), \(\sum_{h,i:f_G(i)>0}|Y_h(i)|^2/f_G(i)\ll H\|f_G\|_1\). Weighted Cauchy–Schwarz in the retained signed test therefore gives
\[
\sum_h\sum_i f_G(i)|X_h^\circ(i)|^2
=\sum_h\sum_{x,y\in\Gamma_-}
   \mu_{f_G}(y/x)\,x_h(x)\overline{x_h(y)}
\gg \frac1{\beta H},
\qquad
\mu_{f_G}(d)=n^{-1}\sum_i f_G(i)i(d).
                                                               \tag{9}
\]
The diagonal costs \(O(\beta H/T^{5/2})=o(1/(\beta H))\). In each remaining summand the two original time frequencies arise from (5) and differ by at most \(2(M-1)\), which is \(O(1/H)\) in physical frequency. This is a same-row identity even after the spatial cut and does not discard the phase factor in (5).

For any relation \(\Lambda_h\subseteq\Gamma_-^2\), its absolute cost is bounded by
\[
O\!\left(\frac{\beta T}{n}\sum_h\|X_h\|^2
    \min\!\left(\|A_{\Lambda_h}\|_{2\to2},\frac{|\Lambda_h|}{s}\right)\right).
                                                               \tag{10}
\]
The first choice uses the operator norm on the magnitudes of \(x_h\); the second uses the cap. With probability weights \(p_h=\|X_h\|^2/\sum_j\|X_j\|^2\), one may thus drop relations of weighted adjacency norm \(o(D_\beta)\) or weighted cardinality \(o(D_\beta^2)\), by (6). Conversely (9) after the diagonal and these deletions requires at least order \(D_\beta^2\) favorable spatial pairs in this weighted average, using the same per-row height cap. Compared with the previous time-indexed power test, the rows here involve only a short interval of original time frequencies.

The unresolved step is a prime-uniform upper bound for the surviving signed sum in (9) with the actual factors (5). This remains within the receiver-growth compensation of the first delayed tail.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-nearby-time-modes-check.py) constructs \(Z\) from the actual negative rows and evaluates the product derivative both in time and by (5). It checks the near-diagonal support of the squared time window, the signed pairing and its product-rule error, the mixed norm (7), the spatial deletion cost, and the reconstruction of weighted power from frequency ratios. The largest product reconstruction residual was below \(1.4\times10^{-14}\). The near-diagonal window and signed Parseval residuals were below \(2.9\times10^{-17}\) and \(3.3\times10^{-17}\), respectively.

At \(p=100049\) the finite early pair \((7,18)\) used \(M=2\), so each time-frequency row had contributions from at most three original modes. After six spatial deletions per row, the signed pairing was about \(4.463\times10^{-4}\), and the weighted power was about \(1.393\times10^{-6}\), including a diagonal of \(3.690\times10^{-7}\). The second replay uses wider groups and twelve spatial deletions per row. These finite checks exercise the identities and cuts. The asymptotic critical premise remains separate.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-nearby-time-modes-check.py \
  --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-nearby-time-modes-check.py \
  --primes 997 12553 100049 --block 2 --credit-cap 1 --pieces 6 \
  --frequency-cut 12 --window-factor .13 --low-factor .38
~~~
