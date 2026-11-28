# Fixed exterior transport for receiver growth

Receiver growth in the [high-credit endpoint balance](delayed-window-passage-exterior-balance.md#compensation-on-the-same-ordered-pair) forces a signed one-pass transport with a fixed spatial separation. The smaller first norm of the credited receiver also permits longer cuts based on nearby negative activation than those available for the original high-credit output. The deductions use the original positive floor and await independent review.

## A current negative probe on the receiver

Use the original \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(r=b-1\), \(q=(b-a)/\sqrt n\), and \(\tau=1/T\). Retain the original positive credit \(C=\sum_{a<t<b}U_t\) and \(S=\{i\ne0:B_\eta(i)>0\}\). Under the critical energy bound \(\mathcal M=O(R^2)\),
\[
|S|=O_\eta(\sqrt n),\qquad \|C\mathbf1_S\|\le\|z_b\|,\qquad
\|C\mathbf1_S\|_1=O_\eta(T).
                                                               \tag{1}
\]
The second inequality uses \(C_i\le(-z_b(i))_+\) on \(S\).

Take the chronological pair \(u<v\) from the endpoint balance. Put \(H=v-u\). On the early pair \(v=o(T)\); on the late pair \(u\ge2T\) and \(H=o(T)\). The receiver alternative is \(\langle F,(V_v-V_u)_+\rangle\gg R^2\), where \(0\le F\le B_\eta\). Restrict \(F\) to the positive displacement and discard its values below \(\epsilon_0 q\) for a sufficiently small fixed \(\epsilon_0>0\), obtaining \(f\). The discarded norm is \(O_\eta(\epsilon_0R)\) by \(|S|=O_\eta(\sqrt n)\), so \(\langle f,V_v-V_u\rangle\gg R^2\), \(\|f\|=O(R)\), and \(\|f\|_1=O(T)\). In particular every point of its support has \(f_i\ge\epsilon_0q\).

For fixed small \(\theta>0\), let \(\psi\) be zero up to \(\theta\), linear from zero to one on \([\theta,2\theta]\), and one above \(2\theta\). Write \(\varphi(x)=\int_0^x\psi(s)\,ds\) for \(x\ge0\). Use
\[
w_t(i)=f_i\psi(V_t(i)/f_i),\qquad
Z_t=\sum_{i:f_i>0} f_i^2\varphi(V_t(i)/f_i),
                                                               \tag{2}
\]
with \(w_t(i)=0\) when \(f_i=0\). Since \(0\le x-\varphi(x)\le2\theta\), the change \(Z_v-Z_u\) is still \(\gg R^2\). The Lipschitz derivative in each summand, expanded at the current activation, gives
\[
\left|Z_v-Z_u-\sum_{u<t\le v}\langle w_t,V_t-V_{t-1}\rangle\right|
\ll_\theta\sum_{u\le t<v}\|v_t\|^2=o(R^2).
                                                               \tag{3}
\]
The speed bound \(\|v_t\|^2\ll(t+1)^{-1/2}\) bounds the right side by \(O_\theta(\sqrt{v+1})\) on the early pair or \(O_\theta(H/\sqrt T)\) on the late pair.

Use the exact current-time sector identity
\[
V_t-V_{t-1}=P_-U_t+P_+(v_t-v_{t-1})+J(V_t-V_{t-1}).
\]
The last two terms cost \(o(R^2)\) in (3). Indeed the one-lag loss bounds the sum of squared velocity differences and squared normalized mass differences from time \(s\) by \(O((s+1)^{-1/2})\). Cauchy–Schwarz on dyadic intervals bounds the sum of their norms on the early pair by \(O((v+1)^{1/4})\), or by \(O(\sqrt H\,T^{-1/4})\) on the late pair. Multiplying by the uniform \(O(R)\) probe norm suffices. The untransported term in \(2P_-U_t=U_t-JU_t-KU_t\) costs at most \(H\tau |S|/(\theta n)\), since \(w_t\le V_t/\theta\) and \(U_tV_t=\tau/n\) on its support.

Let \(g_t=\|U_t\|_1/\sqrt n\). The energy telescope bounds \(\sum_{u<t\le v}g_t^2=O(H+R^2)\) and hence \(\sum_{u<t\le v}g_t=O(H+R^2)\). Thus the mean term costs \(O((H+R^2)\|f\|_1/\sqrt n)=o(R^2)\). The same estimate removes the marked source from \(K U_t\). For this, \(|z_{t+1}(0)|\le |z_t(0)|/2+O(g_t)\) gives \(\sum_{u<t\le v} U_t(0)=O(H+R^2)\), and flatness bounds its transport. Consequently
\[
-\sum_{u<t\le v}\left\langle w_t,K(\mathbf1_{i\ne0}U_t)\right\rangle\gg R^2 .
                                                               \tag{4}
\]

## Fixing the exterior before transporting

Partition \(\operatorname{supp}f\cup(-\operatorname{supp}f)\subset S\) into a bounded number of reflection-invariant sets \(G_j\) with \(\sum_{i\in G_j}C_i\le\epsilon_1T\), for \(\epsilon_1>0\) small and fixed. This follows from (1) by assigning whole reflection orbits until a set reaches the cap. Each reflection orbit carries \(O(R)=o(T)\) credit, so every nonfinal set can be made to carry at least \(\epsilon_1T/2\). One can split further to enforce \(|G_j|\le c\sqrt n\) for any small fixed \(c>0\).

For \(w_{t,j}=\mathbf1_{G_j}w_t\), delete \(G_j\) from its own input at every time. The sum of the absolute costs over all pieces is at most
\[
\frac{O(1)}{\sqrt n}\sum_j \|f\mathbf1_{G_j}\|_1\sum_{i\in G_j} C_i
\ll\epsilon_1 R^2.
                                                               \tag{5}
\]
This uses \(0\le w_{t,j}\le f\mathbf1_{G_j}\) and the full original credit. Taking \(\epsilon_1\) small preserves (4) after summing over the pieces.

## Longer cuts on nearby negative activation

Partition the source times into dyadic intervals starting at \(s\ge a\), intersected with the pair \((u,v]\). Put \(\varepsilon=1/64\). At each such interval and for each \(x\in\{1,3/2\}\), define
\[
\lambda_x=T^{-1+x/2-\varepsilon},\qquad
L_{\max}(s,x)=\left\lfloor(T^x s)^{1/6}T^{-\varepsilon}\right\rfloor,\qquad
L_{\mathrm{av}}(s,x)=\left\lfloor(T^x s)^{1/4}T^{-\varepsilon}\right\rfloor .
\]
All lags are \(o(s)\), including \(L_{\mathrm{av}}(s,3/2)\) at \(s\asymp\sqrt T\), since the factor \(T^{-\varepsilon}\) is present. Remove a bulk source site at time \(t\) if its maximum negative activation over the original charged times within \(L_{\max}\) of \(t\) exceeds \(\lambda_x\), or if its mean over the charged times within \(L_{\mathrm{av}}\) exceeds \(\lambda_x\). Impose all four cuts together.

The [nearby-negative mass bounds](delayed-window-passage-nearby-negative-cut.md#a-restrained-lag-loss-estimate-at-the-source-time) apply to each interval. The velocity numerators there are \(O(L_{\max}^3 s^{-1/2})=O(T^{x/2-3\varepsilon})\) and \(O(L_{\mathrm{av}}^2s^{-1/2})=O(T^{x/2-2\varepsilon})\), respectively. Multiplying the removed first mass by \(\|f\|_1/\sqrt n=O(T^{-1/2})\) gives costs \(O(R^2T^{-2\varepsilon})\) and \(O(R^2T^{-\varepsilon})\) per interval. The extra \(1/\lambda_x\) in the removed-mass bound is included in these costs. The floor terms are negligible even after summing over all intervals. For example their numerator before multiplication by \(\|f\|_1/(\sqrt n\lambda_x)\) is at most
\[
O\!\left(T(T^{5/12}+1)\frac{\tau R^2}{n\lambda_1^2}\right)
=O(T^{-13/12+2\varepsilon})
\]
for the maximum cuts, and the average cuts omit the lag factor. Summing over \(O(\log T)\) intervals gives \(o(R^2)\) for all four cuts together. The same costs bound the sum over \(j\), since \(\sum_j\|f\mathbf1_{G_j}\|_1=\|f\|_1\).

## A bound on the negative mean over every interval containing the source

The fixed-lag switching loss also gives a cut that is uniform over long time intervals. For any fixed lag \(j\), the sum of the same-floor losses \(Q_{t,t+j}\) over the eligible source times is \(O(R^2)\). Here one bounds the squared difference at the first pair by \(4\max_s\|z_s\|^2\), with no factor depending on \(j\). The eligible times form an interval, so the loss telescopes as in the nearby-negative bound.

For a radius \(L\) at most the length of the charged window minus one, discard source positions where the centered, truncated \(L\)-mean of \(V\) exceeds \(\lambda\). The averaging proof of the [nearby-negative bound](delayed-window-passage-nearby-negative-cut.md#a-restrained-lag-loss-estimate-at-the-source-time) now gives a removed first mass of at most
\[
O\!\left(\lambda^{-1}\bigl(R^2+H\tau R^2/(n\lambda^2)\bigr)\right).
\]
There are at least \(L+1\) available charged times in the truncated mean. The losses of the \(2L+1\) possible lags therefore contribute \(O(R^2)\) after division, and the floor is charged only on the \(O(R^2/\lambda^2)\) sites where the mean exceeds \(\lambda\).

Take \(\lambda=q\log^2(2+T)\) and impose the cut at dyadic radii, including radius zero and the largest allowed radius. The flat-kernel cost on the receiver, summed over all these cuts, is \(O(R^2/\log(2+T))\). Rounding a radius up to the next selected radius increases the number of available times by at most a fixed factor. Moreover any charged interval containing \(t\) fits in a centered interval around \(t\) with at most twice as many times. Nonnegativity therefore implies that at every remaining source position the mean of \(V\) is \(O(q\log^2(2+T))\) on **every charged interval containing \(t\)**. This cut can be combined with all the smaller thresholds above.

For some fixed piece \(G\), the final nonnegative source \(A_t\) is the actual \(U_t\) restricted off \(G\), off the mark, and to the coordinates satisfying all four nearby-negative conditions. The conclusion is
\[
\boxed{\qquad
-\sum_{u<t\le v}\langle \mathbf1_Gw_t,K A_t\rangle\gg R^2 .
\qquad}                                                         \tag{6}
\]
The source can also obey the cut over every containing interval. The probe stays on the same original receiver piece for the entire sum and requires current negative activation at least \(\theta\epsilon_0 q\). At times \(s\asymp T\), the smaller source mean threshold \(\lambda_1\asymp qT^{-\varepsilon}\) applies at lengths of order \(T^{1/2-\varepsilon}\).

The full-window mean source may also be subtracted in (6) after restricting it off \(G\) and off the mark. Indeed, the [complete-credit sector identity](delayed-window-full-credit-sign.md#the-exact-margin-for-the-complete-positive-credit) gives \(\|\mathbf1_S K C\|=O(R)\) using \(\|C\mathbf1_S\|=O(R)\), \(\|V_r-V_a\|=O(R)\), and \(\|\mathbf1_S JC\|\ll T\sqrt{|S|/n}=O(R)\). Thus \(C/(r-a)\) contributes \(O(H R^2/T)=o(R^2)\). Restricting this mean off \(G\) and the mark also costs \(o(R^2)\), by flatness and \(C(0)+\|C\mathbf1_G\|_1=O(T)\). The source \(A_t\) in (6) remains nonnegative if this auxiliary subtraction is omitted.

An upper \(o(R^2)\) for (6), uniformly on these actual pairs and sources, would exclude the receiver-growth alternative of the high-credit balance. The signed upper bound, the other compensation alternatives, and the first delayed tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-growth-check.py) uses two actual pairs at distances of order \(\sqrt T\) from the endpoints. It verifies the smooth potential estimate, the sector identity, and the flat-kernel costs of the fixed spatial, nearby, and full-window mean deletions. The finite lag caps and height factors are chosen to exercise the deletions. The largest sector residual over four primes was below \(5.7\times10^{-17}\). At \(p=1000033\) the early pair \((8,26)\) had receiver growth about \(0.002141\) and total pruned half-flux about \(0.001164\). The tighter replay at \(p=100049\) removed about \(13.285\) units of positive source first mass with all cuts, including \(5.881\) units in the full-window mean cut. Its early fixed and pruned half-fluxes were about \(0.002609\) and \(0.002580\). The replay tests finite identities and costs. It does not require the asymptotic critical premise.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-growth-check.py \
  --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-growth-check.py \
  --primes 997 12553 100049 --block 2 --credit-cap 1 --pieces 6 \
  --lag-cap 6 --height-factor .035 --full-mean-factor .015
~~~
