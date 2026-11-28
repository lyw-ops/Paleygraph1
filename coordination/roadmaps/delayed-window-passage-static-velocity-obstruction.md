# A static obstruction on the prime Paley kernel

On every sufficiently large target prime, the decline pairing in the [instantaneous velocity comparison](delayed-window-passage-velocity-gram-cutoff.md) can be \(\gg T^{-1/4}\) under the spatial caps, the local zero product, and the late negative-sector speed bound. The retained small coefficients still give this size. At the split \(\kappa=T^{1/12}\) the scale to control is \(\delta=T^{-5/12}\). The construction has positive-sector speed \(\gg T^{1/4}\), whereas both sector speeds on the late actual orbit are \(O(T^{-1/4})\). The construction uses synthetic states and leaves the first delayed tail open. The argument awaits independent review.

## A sparse receiver on the genuine kernel

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\) and \(\rho=T^{-1/2}\). On the cyclic coordinates the prime kernel \(K\) is real symmetric, commutes with reflection, has \(K^2=I-J\), and has entries \(O(n^{-1/2})\). Write \(J=jj^{\mathsf T}\) for \(j=\mathbf1/\sqrt n\).

There is an even receiver \(f\) of height \(T^{-1/4}\) on \(\asymp T\) unmarked sites such that, for
\[
G=\{i\ne0:\ f_i=0,\ 0<(Kf)_i\le T^{-1}\},\qquad
w=\mathbf1_G Kf ,
\]
one has \(\|w\|_1\gg R\sqrt n\), \(\|w\|\ll R\) and \(|G|\gg n\).

To construct \(f\), include each reflection orbit outside the mark independently with probability \(\pi=T/n\). For each nonfixed row \(i\), let \(a_B=\sum_{x\in B}K_{ix}\) over these orbits. The two row inner products
\[
\sum_x K_{ix}^2=1-1/n,\qquad
\sum_x K_{ix}K_{i,-x}=-1/n
\]
give \(\sum_B a_B^2=1+O(n^{-1})\), since at most two fixed sites have to be treated separately. Also \(|a_B|\ll n^{-1/2}\). The centered sum \(X=\sum_B a_B(\mathbf1_{B\ {\rm included}}-\pi)\) has second moment \(\asymp\pi\) and fourth moment \(O(\pi^2+\pi/n)=O(\pi^2)\). Consequently \(\mathbb E|X|\ge(\mathbb E X^2)^{3/2}/(\mathbb E X^4)^{1/2}\gg\sqrt\pi\). The uncentered sum has mean \(-\pi K_{i0}\), which is negligible at this scale. Summing over nonfixed rows and including the height gives \(\mathbb E\|Kf\|_1\gg R\sqrt n\).

The number of included orbits has mean \(\asymp T\) and leaves a fixed-factor interval of that mean with probability \(O(e^{-cT})\). This follows by applying Markov's inequality to its exponential moments, using \((1-\pi+\pi e^h)^m\le\exp(m\pi(e^h-1))\) for \(m\) orbits and fixed \(h\) of either sign. The bad event costs \(o(R\sqrt n)\) by \(\|Kf\|_1\le\sqrt n\|f\|\le nT^{-1/4}\). Thus some \(f\) with the claimed support size satisfies \(\|Kf\|_1\gg R\sqrt n\). The positive part has half this mass because \(JK=0\). The mark and the receiver support cost \(O(\sqrt T R)\) by Cauchy–Schwarz. The sites above \(T^{-1}\) cost at most \(T\|Kf\|^2=O(T^{3/2})\). Both costs are \(o(R\sqrt n)\). This proves the claim for \(w\), and \(|G|\gg n\) follows from \(\|w\|_1^2\le |G|\|w\|^2\).

## A thin negative set with a large favorable pairing

Let \(P_\pm=(I-J\pm K)/2\), \(c=P_+e_0/(P_+e_0)(0)\), and choose a fixed \(L>0\) large enough that
\[
U_b=(1-L/\sqrt n)c+Lj
\]
has all its unmarked entries \(\asymp n^{-1/2}\). This is possible because \(c(0)=1\), \(\|c\|=O(1)\) and \(|c_i|\ll n^{-1/2}\) off the mark. In particular \(U_b(0)=1\), \(\|U_b\|=O(1)\), and \(P_-U_b=0\).

Include each reflection orbit in \(G\) independently with probability \(\rho\), and write \(E\) for the union and \(M\) for its coordinate projection. Put \(U=U_b-MU_b\), \(W=Mw=MKf\), and \(\nu=P_-U\). Then \(U,W\ge0\), \(UW=0\) pointwise, \(U(0)=1\) and \(\|W\|_\infty\le T^{-1}\). With \(Q=K+J\) and \(u_G=\mathbf1_G U_b\), the decline sign is
\[
\mathcal S=-\langle W,\nu\rangle
=\tfrac12\bigl(\langle Mw,Mu_G\rangle-\langle Mw,QMu_G\rangle\bigr).
\]
The first term has expectation \(\rho\langle w,u_G\rangle\gg\rho R\). The second has expectation
\[
\rho^2\langle w,Q u_G\rangle+
\rho(1-\rho)\sum_{B\subset G}\sum_{x,y\in B} w_x Q_{xy}(u_G)_y
=O(\rho^2 R+\rho R/\sqrt n).
\]
The first bound uses \(\|Q\|=1\), and the second uses \(|Q_{xy}|\ll n^{-1/2}\) together with Cauchy–Schwarz within the reflection orbits of size at most two. Therefore \(\mathbb E\mathcal S\gg \rho R\).

One may select \(E\) to satisfy all of
\[
|E|\asymp\rho n,\qquad
|\langle\mathbf1_E,K\mathbf1_E\rangle|\le |E|/4,\qquad
\mathcal S\gg\rho R=T^{-1/4}.
                                                               \tag{1}
\]
For the size condition use the preceding exponential moment estimate with mean \(\asymp \rho n\), since \(|G|\gg n\). For the quadratic condition put \(d=\mathbf1_E-\rho\mathbf1_G\) and expand the quadratic form into the deterministic, linear and quadratic terms in \(d\). The mean is \(O(\rho^2 n+\rho\sqrt n)=o(\rho n)\) by contraction and flatness. The linear term has variance \(O(\rho^3 n)\). For the quadratic term, write \(d=\sum_B d_B\mathbf1_B\), with independent centered \(d_B\). The off-diagonal block coefficients \(\langle \mathbf1_B,K\mathbf1_D\rangle\) have sum of squares \(O(n)\) by \(\|K\|_{\mathrm F}^2=n-1\) and the orbit sizes. Their centered quadratic sum has variance \(O(\rho^2 n)\) because only repeated unordered pairs survive. The diagonal block coefficients have sum of squares \(O(1)\) by flatness and their contribution has variance \(O(\rho)\). Thus the variance of the full quadratic form is \(O(\rho^2 n)\). Chebyshev's inequality at any sufficiently small fixed multiple of \(\rho n\) costs probability \(O(1/n)\). Since \(|\mathcal S|\ll R\) for every \(E\), removing both bad events leaves a positive expectation \(\gg\rho R\), giving (1).

## The retained coefficients and the velocity of this state

For this \(E\), \(\|\nu\|\le\|MU_b\|\ll\sqrt\rho=T^{-1/4}\). The receiver has \(\|f\|\asymp R\), height \(T^{-1/4}\), and support \(O(T)=o(\sqrt n)\). Set \(A=T^{-1/4}\). The [same positive-sector interpolation and four-shift cutoff](delayed-window-passage-velocity-gram-cutoff.md) apply to \(\nu,f,M\), since those steps use only their norm, support and height bounds. The interpolated \(S\) has \(P_-S=\nu\), \(JS=0\), vanishes on the mark and the receiver, and has \(\|S\|\ll A\) and \(\|S\|_\infty\ll A n^{-1/4}\). Thus
\[
\langle f,(KMK-KM)S\rangle=-2\langle W,\nu\rangle\gg T^{-1/4}.
\]
Both diagonal terms vanish and the multiple of \(I-J\) can be subtracted exactly. Deleting the large centered coefficients of \(KMK\) costs \(O(T^{-1/2}A)=O(T^{-3/4})\), so the retained pairing with coefficients \(O(T^{-1})\) is still \(\gg T^{-1/4}\). In particular the spatial hypotheses of the cutoff alone cannot give \(o(\kappa/\sqrt T)\) at \(\kappa=T^{1/12}\).

To exhibit the missing speed condition, reconstruct a complementary negative row as
\[
V=e_0+b_E\mathbf1_E,\qquad
b_E=\frac{\|U\|_1-1}{|E|}\asymp\frac1{\rho\sqrt n}\asymp T^{-1}.
\]
Here \(\|U\|_1-1\asymp\sqrt n\) follows from the unmasked bulk values of \(U_b\) and \(|E|=o(n)\). Then \(V\ge0\), \(\sum V=\sum U\), \(U_iV_i=0\) off the mark, \(U(0)=V(0)=1\), \(\|V\|\ll R\), and \(W\ll V\). For the one-step velocity of this state,
\[
v=\tfrac12\bigl(K(U+V)-(U-V)\bigr),\qquad
P_-v=-P_-U,\qquad P_+v=P_+V.
\]
By (1),
\[
2\|P_+\mathbf1_E\|^2
=|E|-|E|^2/n+\langle\mathbf1_E,K\mathbf1_E\rangle
\gg |E|.
\]
It follows that \(\|P_+v\|=\|P_+V\|\gg b_E\sqrt{|E|}\asymp R\), even though \(\|P_-v\|\ll T^{-1/4}\). The local disjointness, mean zero and complementary row bounds by themselves allow this imbalance. The actual comparison retains the small positive-sector speed of the same state, as well as the constraints from the trajectory and its full credited receiver.

## Finite diagnostic

The [checker](../../research/paley-delayed-passage-static-velocity-obstruction-check.py) samples synthetic receivers and masks on the prime kernel, verifies the complementary state and the sector identities, and reconstructs the interpolated signed pairing. At \(p=1000033\) and \(T=80\), it found a receiver with \(94\) sites, a mask with \(27976\) sites, and \(\mathcal S\approx0.25993\). The two speeds were about \(0.64556\) in the negative sector and \(10.50923\) in the positive sector. The sector and interpolation residuals were below \(8\times10^{-15}\) across the runs. These samples check the construction and identities in floating point.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-velocity-obstruction-check.py \
  --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-velocity-obstruction-check.py \
  --primes 997 12553 100049 --seed 4 --trials 24
~~~
