# A temporal band for the receiver growth transport

For the receiver-growth alternative, the same fixed receiver piece can be tested either against a nonnegative cut source averaged on a time scale of order \(\sqrt T\), or against a signed source supported at temporal frequencies between constant multiples of \(1/H\) and \(1/\sqrt T\). Here \(H\) is the distance between the two actual comparison times. The argument keeps the probe tied to the averaged negative activation. It applies at the early and late endpoints and awaits independent review.

## A positive average with finite Fourier support

Use the [sliding receiver test](delayed-window-passage-receiver-averages.md#the-signed-test-at-lag-csqrt-t) at critical total energy, with the original positive floor, \(R=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(r=4T-1\), \(q=(4T-a)/\sqrt n\), and \(C=\sum_{a<s\le r}U_s\). Take the actual pair \(u<v\), \(H=v-u\), and \(0\le f\le B_\eta\) with \(f_i\ge\epsilon_0q\) on its support. Thus \(\|f\|\ll R\), \(\|f\|_1\ll T\), and \(\langle f,V_v-V_u\rangle\gg R^2\). At the early endpoint \(v=o(T)\). At the late endpoint \(u\ge2T\) and \(H=o(T)\). In either case \(H\gg\sqrt T\).

Move both comparison times inward by \(b_0=\lceil\gamma\sqrt T\rceil\), with \(\gamma>0\) small and fixed. This costs \(O(R\sqrt{b_0})\) by lag contraction, and the new test interval \(I=(u+b_0,v-b_0]\) has length comparable to \(H\). Its two comparison boundaries are at least \(b_0\) from the ends \(a,r\).

Embed \(a,\ldots,r\) in the cyclic time group of length \(N=16T\), with \(a\) at \(5T\). Extend \(V\) by the constant rows \(V_a,V_r\) on the left and right plateaus, giving \(\widetilde V\). Extend \(U\) and the charged-time restriction of \(V\) by zero off \(a<s\le r\), giving \(\widetilde U,\widetilde V_{\rm ch}\). The only artificial difference of \(\widetilde V\) is at the cyclic wrap, which is at distance \(\gg T\) from \(I\).

With \(k=\lceil A\sqrt T\rceil\), \(A\) large and fixed, let \(\mathsf J_k\) be the normalized fourth power of \(\left|\sum_{j=0}^{k-1}e^{2\pi i jx/N}\right|\) from the [endpoint band calculation](delayed-window-passage-temporal-band.md#a-signed-band-with-an-exact-positive-activation-source). Write \(\ell=N/k\). This nonnegative probability has Fourier support \(|h|\le2(k-1)\). If \(|x|_N\) denotes cyclic distance, it satisfies
\[
\mathsf J_k(x)\ll \ell^{-1}\min(1,(\ell/|x|_N)^4),\qquad
\sum_x\mathsf J_k(x)|x|_N^s\ll_s\ell^s\quad(s=1/2,1).
                                                               \tag{1}
\]
Put \(U^{\rm sm}=\mathsf J_k*\widetilde U\), \(V^{\rm sm}=\mathsf J_k*\widetilde V\), and \(V^{\rm sm}_{\rm ch}=\mathsf J_k*\widetilde V_{\rm ch}\), using counting convolution. The constant extension and lag contraction give
\(\|V_t^{\rm sm}-V_t\|\ll\sqrt\ell\) at actual times. For shifted times across the wrap use \(\|\widetilde V_s-V_t\|\ll R\) and a shift of length \(\gg T\). On \(I\) the difference \(V_t^{\rm sm}-V_{t,\rm ch}^{\rm sm}\) is a nonnegative combination of \(V_a,V_r\) with total coefficient \(O((\ell/b_0)^3)\).

Use the same convex potential and cutoff as in the sliding test, now with \(w_t(i)=f_i\psi(V_t^{\rm sm}(i)/f_i)\) on the support of \(f\). Write \(\nabla\) for the backward difference. Convexity at each current averaged row and the boundary approximation give
\[
\sum_{t\in I}\langle w_t,\nabla V_t^{\rm sm}\rangle\gg R^2
                                                               \tag{2}
\]
after taking \(A\) sufficiently large. The derivative has the uniform bound \(\|\nabla V_t^{\rm sm}\|\ll\ell^{-1/2}\) on \(I\). Indeed the geometric sum and its derivative give \(|\nabla\mathsf J_k(x)|\ll\ell^{-2}\min(1,(\ell/|x|_N)^4)\), with a constant adjustment within one site of the mark in time. Its square-root distance moment is \(O(\ell^{-1/2})\), so subtract \(V_t\) in the convolution and apply lag contraction. For the kernel derivative, the numerator and denominator of the geometric sum give bounds \(O(N/|x|_N)\) and \(O(k/|x|_N)\) for the sum and its derivative at distances at least \(\ell\). At shorter distances use \(k\) and \(O(k^2/N)\), respectively.

## Control of the physical source after filtering

For any bulk sets \(E_t\), expand the product of the two genuine charged-time averages and use the same-floor switching loss. If \(\omega(d)=\sum_x\mathsf J_k(x)\mathsf J_k(x+d)\), the total time weight of every ordered pair at lag \(d\) is at most \(\omega(d)\). The switching losses at fixed \(d\) sum to \(O(|d|_N)\), by the initial lag contraction, since both times are charged and their actual distance is less than \(N/2\). The losses are nonnegative, so this bounds arbitrary time-dependent \(E_t\). The floor only charges \(E_t\), at total weight at most one for each \(t\). Thus
\[
2\sum_{t\in I}\langle U_t^{\rm sm},V_{t,\rm ch}^{\rm sm}\rangle_{E_t}
\ll \sum_d\omega(d)|d|_N+\frac{\tau}{n}\sum_{t\in I}|E_t|
\ll\ell+\frac{\tau}{n}\sum_{t\in I}|E_t|.
                                                               \tag{3}
\]
The last step follows from the triangle inequality and the first moment in (1). The plateau rows are needed for the derivative and are absent from this physical overlap.

The exact derivative identity is
\[
\nabla V_t^{\rm sm}=P_-U_t^{\rm sm}+e_t .
                                                               \tag{4}
\]
Here \(e\) is the Jackson average of the original remainder \(P_+\nabla v_s+J\nabla V_s\), supported on the charged times before averaging, plus the artificial wrap term \(\mathsf J_k(t)(V_a-V_r)\) in cyclic coordinates. In (4), \(J\) is the spatial constant projection and \(v_s=z_{s+1}-z_s\). The sum of norms of the original remainder over all charged times is \(O(R)\). Over the \(\sqrt{HT}\)-enlargement of \(I\) it is \(o(R)\). For the early case use the dyadic bound up to a time \(o(T)\), and for the late case use the one-lag loss after time \(T\) and an interval of length \(o(T)\). The Jackson tail gives total weight \(o(1)\) from times outside that enlargement to \(I\). The wrap term is \(O(R/(Nk^3))\) per test time. It follows that \(\sum_{t\in I}\|e_t\|=o(R)\).

The local part of \(2P_-U^{\rm sm}=U^{\rm sm}-JU^{\rm sm}-KU^{\rm sm}\) costs only
\[
O_\theta\bigl(\ell+H\tau|S|/n+(\ell/b_0)^3R^2\bigr),
\qquad S=\{B_\eta>0\},
                                                               \tag{5}
\]
using \(w_t\le V_t^{\rm sm}/\theta\), (3) on \(S\), and
\(\sum_{t\in I}U_t^{\rm sm}\le C\). For the plateau contribution use \(\|C\mathbf1_S\|=O(R)\) and the endpoint norms. The constant and marked transports cost \(o(R^2)\). Indeed the same time enlargement keeps total normalized mass and total marked positive activation \(o(T)\), by the energy telescope and the marked recursion. Outside the enlargement their full-window sums are \(O(T)\) and their leakage weight into \(I\) is \(o(1)\). Now use flatness and \(\|f\|_1/\sqrt n=O(T^{-1/2})\).

As before partition the reflection closure of \(\operatorname{supp}f\) into a bounded number of pieces \(G_j\) of arbitrarily small fixed full-credit mass relative to \(T\). Removing \(G_j\) from its own source costs an arbitrarily small fixed fraction of \(R^2\), summed over the pieces, since \(\sum_{t\in I}U_t^{\rm sm}\le C\). Remove the mark and the sites \(V_{t,\rm ch}^{\rm sm}>\rho q\) from the corresponding source. By (3) the latter cost is \(O(\ell/\rho)+o(R^2)\) after multiplication by the flat pairing factor. The older individual-source cuts can also be made before averaging, since a charged time has total weight at most one over \(I\). Thus a positive, cut-source formulation retains the margin in (2). Its height cut uses the charged-time average of \(V\).

## Removing the low temporal frequencies

For \(m=\lfloor\epsilon N/H\rfloor\), with \(\epsilon>0\) small and fixed, write \(\mathsf L_m=2\mathsf F_{2m}-\mathsf F_m\), using counting-normalized Fejér kernels. Its low multipliers are one for \(|h|\le m\), and \(\|\mathsf L_m\|_1\le3\), \(\|\mathsf L_m\|_\infty\ll m/N\). Its absolute tail mass beyond distance \(D\) is \(O(N/(mD))\).

The identity (4) still has \(\sum_{t\in I}\|(\mathsf L_m*e)_t\|=o(R)\) after this filter. Use the same \(\sqrt{HT}\)-enlargement of \(I\), which is much wider than both kernel scales \(N/m,N/k\). The tail mass of \(|\mathsf L_m|*\mathsf J_k\) there is \(o(1)\), by splitting the convolution at half that distance. At the distant wrap its pointwise value is \(O((Nm)^{-1}+(Nk^3)^{-1})\), by splitting at distance comparable to \(T\).

The discrete difference of the Fejér kernel has first norm \(O(m/N)\). To verify it, bound the sum of absolute differences by the integral of the derivative of the continuous normalized kernel on the circle of length \(N\). This derivative is \(2\operatorname{Re}(\overline{D_m}D_m')/(Nm)\) for \(D_m(x)=\sum_{s=0}^{m-1}e^{2\pi i sx/N}\). Orthogonality gives \(\|D_m'\|_2\le(2\pi m/N)\|D_m\|_2\) and \(\|D_m\|_2^2=Nm\). Hence
\[
\sum_{t\in I}|\langle w_t,P_-(\mathsf L_m*U^{\rm sm})_t\rangle|
\ll H R^2 m/N+o(R^2)=O(\epsilon R^2)+o(R^2),
                                                               \tag{6}
\]
by filtering (4) and using \(\sup_t\|V_t^{\rm sm}\|=O(R)\).

The same upper bound applies to the absolute pairing with \(K(\mathsf L_m*U^{\rm sm})_t\). For the untransported term use \(K=I-J-2P_-\), the local credit \(\|C\mathbf1_S\|=O(R)\), and \(\|\mathsf L_m*\mathsf J_k\|_\infty\ll m/N\). For the constant term use the \(o(T)\) total normalized mass in the enlarged interval and the \(o(1)\) tail weight, as before. Removing a fixed \(G_j\) and the mark from this low source costs \(O(H(m/N)R^2)\) in summed absolute pairing over \(j\), by the same supremum bound, flatness, and \(C(0)+\|C\mathbf1_S\|_1=O(T)\).

It follows that the signed temporal contrast
\[
B_t=(I-\mathsf L_m*)U_t^{\rm sm},\qquad
\widehat B(h)=0\quad\text{unless}\quad m<|h|\le2(k-1)
                                                               \tag{7}
\]
is an alternative source, cut only by the **fixed** spatial exterior and the mark. The fixed spatial cut preserves its temporal support. The time-dependent height cuts were made in the positive source formulation.

For precision, let \(x_{t,j}=\langle w_t\mathbf1_{G_j},\nabla V_t^{\rm sm}\rangle\), and let \(y_{t,j}^+\) and \(y_{t,j}^{\rm band}\) be minus half the two exterior \(K\) pairings. Equations (3)–(6) and the cut bounds make
\(\sum_{t,j}(|x_{t,j}-y_{t,j}^+|+|x_{t,j}-y_{t,j}^{\rm band}|)\) a small fixed fraction of (2). Choose the constants in the order \(\theta,\gamma,\rho,A,\epsilon\), and make the fixed piece credit cap sufficiently small. A single piece \(G_j\) has summed \(x_{t,j}\) minus twice both errors \(\gg R^2\). Each positive summand is \(O(R/\sqrt\ell)=O(1)\) for fixed \(A\). After removing summands below a sufficiently small multiple of \(R^2/H\), at least \(\gg\sqrt T\) times remain. At each of these times both signed formulations exceed a constant multiple of \(R^2/H\), on the same probe and the same piece.

This piece also needs negative-sector power in the band. By (4) and (6),
\(\sum_{t\in I}\langle w_t\mathbf1_{G_j},P_-B_t\rangle\gg R^2\). Cauchy–Schwarz on \(I\) and Parseval on the larger time circle give the necessary bound
\[
\frac1N\sum_{m<|h|\le2(k-1)}
      \|\mathbf1_{G_j}P_-\widehat B(h)\|^2 \gg R^2/H ,
\]
with an unnormalized temporal transform. The power is measured on a fixed receiver piece, with no time-dependent spatial mask on \(B\).

The remaining estimate is a prime-uniform upper bound for this band of the actual source against the moving receiver probe. The signed band reduction does not bound that arithmetic pairing or complete the first delayed tail.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-time-band-check.py) uses short actual pairs at the early and late endpoints. It checks the exact sector reconstruction including the distant cyclic jump, the convex step inequality, the physical switching bound, the source deletion cost, and the temporal Fourier support of the contrast. The sector residuals were below \(1.8\times10^{-15}\) and the out-of-band kernel coefficients were below \(3.5\times10^{-16}\). At \(p=1000033\), on the early pair \((9,25)\), the positive cut and band half-fluxes were about \(8.198\times10^{-4}\) and \(6.612\times10^{-4}\). The finite modes were \(9\) through \(140\). The stronger-cut replay at \(p=100049\) removed about \(4.740\) units of early positive source first mass. These samples test the identities and cutoff costs, and the finite joint penalized margins are negative in the displayed runs.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-time-band-check.py \
  --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-time-band-check.py \
  --primes 997 12553 100049 --block 2 --credit-cap 1 --pieces 6 \
  --upper-factor 5 --low-factor .22 --height-factor .012
~~~
