# Dyadic endpoint bands for receiver growth

The signed growth of a fixed credited receiver forces a contribution from one dyadic time band of the actual negative activation. In that band, both comparison endpoints can use a common spatial frequency cut and a common physical interpolation set. The resulting dilation bound permits removing \(o(T^{3/2}/(\beta J^2))\) physical differences, where \(J=O(\log(2+H/\sqrt T))\). These deductions await independent review.

## Isolating a band from the actual displacement

Use the [receiver-growth branch](delayed-window-passage-receiver-growth.md#a-current-negative-probe-on-the-receiver) with the original positive floor, the actual pair \(u<v\), \(H=v-u=o(T)\), and \(R=T^{1/4}\). After the fixed cardinality refinement used in the [packet Gram test](delayed-window-passage-receiver-packet-gram.md#the-physical-coordinate-quadratic-form), there is a nonnegative piece \(f\le B_\eta\), supported on at most \(c\sqrt n\) sites for small fixed \(c>0\), with
\[
 \langle f,V_v-V_u\rangle\gg R^2,\qquad
 \|f\|\asymp R,\qquad \|f\|_1=\beta T,\qquad T^{-1/4}\ll\beta=O(1).
 \tag{1}
\]
The norm lower bound follows from the displacement norm \(O(R)\). The first-norm lower bound follows from the terminal fourth-moment restriction, since \(f\le V_{4T}\). Moving the endpoints in by \(b_0=\lceil\gamma\sqrt T\rceil\) costs \(O(R\sqrt{b_0})\) by lag contraction and the Lipschitz map from the states to \(V_t\). Take \(\gamma>0\) small relative to the margin in (1) and the lower bound \(H\gg\sqrt T\). Use \(u',v'\) for the trimmed endpoints. The exact identity \(P_+V_t=P_+v_t\), with \(v_t=z_{t+1}-z_t\), bounds the positive-sector term by \(O(R)\) using the uniform velocity bound. The constant term costs \(O(R\|f\|_1/\sqrt n)\). Thus (1) still gives \(\langle f,P_-(V_{v'}-V_{u'})\rangle\gg R^2\).

Embed the actual charged window and its initial endpoint \([a,r]\) in the time circle of length \(N=16T\), as in the [receiver time band](delayed-window-passage-receiver-time-band.md). Let \(V^{(0)}\) be the actual negative rows on the embedding, zero elsewhere. Write \(\mathsf L_k=2\mathsf F_{2k}-\mathsf F_k\) for the multiplier equal to one at \(|h|\le k\) and zero past \(2k\). For \(l=N/k\) it satisfies
\[
 \|\mathsf L_k\|_1\le3,\quad \|\nabla\mathsf L_k\|_1\ll l^{-1},\quad
 |\mathsf L_k(s)|\ll l^{-1}\min(1,(l/|s|_N)^2).
 \tag{2}
\]
These follow from the Fejér formulas and the first-difference bound in the receiver time band. At either trimmed endpoint, (2) and lag contraction give an approximation error \(O(\sqrt l+R l/b_0)\) for \(\mathsf L_k*V^{(0)}\). The first term sums the square-root lag bound inside the actual window. The second bounds the kernel tail over artificial positions by \(O(l/b_0)\).

Set \(k_0=\lfloor\epsilon N/H\rfloor\), \(k_j=2^j k_0\), and choose the least \(J\) with \(k_J\ge A N/\sqrt T\). Choose \(A\) sufficiently large for the error at the two endpoints at the top frequency. The lowest smoothing costs \(O(R^2 H k_0/N)=O(\epsilon R^2)\) in the signed pairing by (2). Choose \(\epsilon>0\) small. All constants are fixed. For
\[
 Z_j=(\mathsf L_{k_j}-\mathsf L_{k_{j-1}})*V^{(0)},\qquad 1\le j\le J,
\]
telescoping in \(j\) then gives a band with
\[
 \langle f,P_-(Z_j(v')-Z_j(u'))\rangle\gg R^2/J.
 \tag{3}
\]
Its frequencies satisfy \(k_{j-1}<|h|_N\le 2k_j\), and its time scale \(L=N/k_j\) lies between fixed multiples of \(\sqrt T\) and \(H\). A positive signed difference is used at the selected scale, with both actual endpoints retained.

## Localizing the two endpoint evaluations

For each \(e\in\{u',v'\}\), set \(d^{(e)}_s=(M^{-1}\sum_{q=0}^{M-1}e^{2\pi i q(s-e)/N})^2\) with \(M=\lfloor\delta k_{j-1}\rfloor\) and fixed small \(\delta>0\). The window has value one at \(e\), its frequencies lie between 0 and \(2(M-1)\), and \(\|d^{(e)}\|_2^2\ll L\), \(\|\nabla d^{(e)}\|_2^2\ll L^{-1}\). The localized derivative rows and their scalar reconstruction coefficients are
\[
 X_{e,h}=\widetilde{P_-\nabla(d^{(e)}Z_j)}(h),\qquad
 \xi_{e,h}=\frac{e^{2\pi i he/N}}{\sqrt N(1-e^{-2\pi i h/N})}.
\]
Set \(\xi_{e,h}=0\) outside the shifted band. All frequencies of \(X_{e,h}\) have \(|h|_N\asymp k_j\). Inverting the difference multiplier reconstructs \(P_-Z_j(e)=\sum_h\xi_{e,h}X_{e,h}\) exactly. Also,
\[
 \sum_{e,h}|\xi_{e,h}|^2\ll L,\qquad
 \sum_{e,h}\|X_{e,h}\|^2\ll R^2/L.
 \tag{4}
\]
The first bound counts \(O(k_j)\) modes with difference multiplier of size \(1/L\). The second uses the product rule, the window bounds, and \(\|Z_j\|_{\ell_t^\infty\ell_i^2}\ll R\), \(\|\nabla Z_j\|_{\ell_t^\infty\ell_i^2}\ll R/L\) from (2). The formula for each row has the original convolution phases from the frequency shifts of \(d^{(e)}\).

A common set of at most \(s\) spatial frequencies may be deleted from every row. Indeed \(\|\widehat f\|_\infty\le\beta T/\sqrt n\) for the unitary spatial transform. The absolute loss in the signed test (3) is at most
\[
 \sqrt{s}\,\frac{\beta T}{\sqrt n}
       \Big(\sum_{e,h}|\xi_{e,h}|^2\Big)^{1/2}
       \Big(\sum_{e,h}\|X_{e,h}\|^2\Big)^{1/2}
 \ll \sqrt{s}\,\beta T^{-1/4}.
\]
Take \(s=\lfloor c_1T^{3/2}/(\beta^2 J^2)\rfloor\) with small fixed \(c_1\), and delete those frequencies with the largest summed squared magnitudes across both endpoints and all rows. Let \(\zeta_{e,h}\) be the retained negative-sector rows. The cut preserves the signed margin. With \(F=\operatorname{diag}(f)\), the weighted Cauchy–Schwarz bound is
\[
 E_j=\sum_{e,h}\|F^{1/2}\zeta_{e,h}\|^2\gg 1/(\beta L J^2).
 \tag{5}
\]
Indeed the squared norm of the signed dual rows with inverse weight \(f^{-1}\) is at most \(\|f\|_1\sum_{e,h}|\xi_{e,h}|^2\ll \beta T L\). This proof uses the fixed endpoint probe and the sharp band localization in (4).

## One physical interpolation set and the Gram cutoff

Write \(a_*^2=\sum_{e,h}\|\zeta_{e,h}\|^2\), and choose one set \(D\) containing \(\operatorname{supp}f\), the mark, and all sites with \((\sum_{e,h}|\zeta_{e,h}(i)|^2)^{1/2}>C_0 a_*n^{-1/4}\) for a large fixed \(C_0\). The set has size at most \((c+C_0^{-2})\sqrt n+1\). Apply the interpolation (2) of the [packet Gram test](delayed-window-passage-receiver-packet-gram.md#the-physical-coordinate-quadratic-form) with this same set to every row. It gives representatives \(S_{e,h}\) satisfying
\[
 \sum_{e,h}\|S_{e,h}\|^2\ll a_*^2,\qquad
 \max_i\Big(\sum_{e,h}|S_{e,h}(i)|^2\Big)^{1/2}\ll a_* n^{-1/4}.
 \tag{6}
\]
For the second bound, the off-set evaluation of the correction has operator norm \(O(n^{-1/2}\sqrt{|D|})\) on the hole values of each row. Sum the squares over the rows and add the threshold for \(\zeta\). Both the spatial frequency cut and the interpolation commute with temporal linear combinations after their sets are chosen.

Set \(B=KFK\), \(\mathcal Q_j(z)=\sum_{e,h}\|F^{1/2}KD_z S_{e,h}\|^2\), and use the notation for the phase modulation from the packet Gram test. Then \(\mathcal Q_j(1)=4E_j\). The diagonal costs \(O(\beta/(T^{3/2}L))\). Apply the same four-shift count to the off-diagonal entries of \(B\) above \(\lambda=C\|f\|p^{-1/4}/\sqrt n=O(T^{-2})\). Their absolute sum is \(O(T^{-1/2})\). By (6), their contribution to any sum of differences is \(O(a_*^2 n^{-1/2}T^{-1/2})=O(1/(T^{3/2}L))\). For each fixed nonzero physical difference \(d\), the retained entries cost at most \(\lambda\sum_{e,h}\|S_{e,h}\|^2\). Consequently
\[
 \widehat{\mathcal Q_j}(0)\ll\frac{\beta}{T^{3/2}L},\qquad
 \sup_{d\ne0}|\widehat{\mathcal Q_j}(d)|\ll\frac{1}{T^{3/2}L}.
 \tag{7}
\]
Equations (5) and (7) let the original phase test omit any \(o(T^{3/2}/(\beta J^2))\) prescribed physical differences. A probability average with nonconstant Fourier mass \(o(T^{3/2}/(\beta J^2))\) has subcritical power in this band, including the corresponding translated short-arc averages by positivity. For a general static physical relation of retained entries, (6) also permits deleting adjacency norm \(o(T^{3/2}/(\beta J^2))\) or cardinality \(o(T^3/(\beta J^2))\).

Relative to the single-window Gram cutoff, the difference-deletion allowance increases by a factor of order \(H^2/(T J^2)\), which diverges if \(H/\sqrt T\to\infty\). The remaining estimate is at the undilated phase, on the actual band selected by (3). The other compensation branches and the first fixed-threshold delayed tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-dyadic-endpoints-check.py) uses the original negative states on a zero-extended time circle. It compares the signed dyadic sum with the top-minus-bottom filter and independently reconstructs the selected band difference from the two localized derivatives. It then tests the common spatial cut, the interpolation on a common set of holes, and the undilated Gram identity. Two settings at \(p=997,12553,100049\) give a maximum absolute identity residual below \(2.0\times10^{-16}\) over the early and late comparisons. At \(p=100049\), the default early pair \((7,30)\) selects \(k_j=6\) out of four bands and retains a signed score of about \(9.89\times10^{-4}\) after six spatial deletions. The late pair \((123,146)\) selects \(k_j=48\). The finite band endpoints and cut sizes are chosen for replay. These floating-point checks exercise the identities, while (3)–(7) use the critical asymptotic premise.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-dyadic-endpoints-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-dyadic-endpoints-check.py --primes 997 12553 100049 \
  --frequency-cut 12 --block 2 --credit-cap 1 --max-width 36
~~~
