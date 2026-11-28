# Sliding averages for the receiver growth comparison

The receiver-growth alternative of the [high-credit balance](delayed-window-passage-exterior-balance.md#compensation-on-the-same-ordered-pair) can be tested with actual positive and negative activations averaged over the same window of length \(c\sqrt T\) at either endpoint. Convexity preserves the sign under averaging. The two-time loss controls the local overlap of the averaged rows and permits a common negative-height cut on the averaged source. The deductions await independent review.

## The signed test at lag \(c\sqrt T\)

Use the original positive-floor orbit, \(a=\lfloor\sqrt T\rfloor\), \(r=4T-1\), \(q=(4T-a)/\sqrt n\), \(R=T^{1/4}\), and \(\tau=1/T\). Work at critical total energy. Let \(S=\{i\ne0:B_\eta(i)>0\}\). Use the actual pair \(a\le u<v\le r\), \(H=v-u\), of the [receiver growth comparison](delayed-window-passage-receiver-growth.md#a-current-negative-probe-on-the-receiver). Thus \(v=o(T)\) for the early pair, or \(u\ge2T\) and \(H=o(T)\) for the late pair. Its receiver \(f\) is supported on \(S\), with \(0\le f\le B_\eta\), \(f_i\ge\epsilon_0q\) on its support, \(\|f\|\ll R\), \(\|f\|_1\ll T\), and \(\langle f,V_v-V_u\rangle\gg R^2\).

The lag contraction from the zero start and the one-step energy bound give
\[
\|V_{s+j}-V_s\|\le\|z_{s+j}-z_s\|\le\|z_j\|\ll\sqrt j.
\]
In particular \(H\gg\sqrt T\). Let \(1\le L\le c\sqrt T\), with \(c>0\) sufficiently small and fixed, and write \(\bar U_t,\bar V_t\) for the actual length-\(L\) means on \(I_t=[t-L+1,t]\). Test \(u+L\le t\le v\); all its positive input times are original charged steps.

Use the same smooth cutoff \(\psi\) at \(\theta,2\theta\) as in the one-step comparison, with primitive \(\varphi\), and define the convex potential and probe by
\[
Z(X)=\sum_{i:f_i>0}f_i^2\varphi(X_i/f_i),\qquad
w_t(i)=f_i\psi(\bar V_t(i)/f_i).
\]
Use zero weight when \(f_i=0\). Since \(0\le x-\varphi(x)\le2\theta\), \(Z(V_v)-Z(V_u)\gg R^2\) for \(\theta\) sufficiently small. The gradient has norm at most \(\|f\|\), and moving either boundary to its mean costs \(O(R\sqrt L)\), by the lag bound. By the [convex first-order inequality](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=83) at the current mean,
\[
\sum_{t=u+L}^v\langle w_t,\bar V_t-\bar V_{t-1}\rangle
\ge Z(\bar V_v)-Z(\bar V_{u+L-1})\gg R^2
                                                               \tag{1}
\]
for \(c\) small. The inequality uses the growth sign. There is no quadratic Taylor error from replacing the step by the averaged step.

## The overlap bound for two averages on the same window

For arbitrary bulk sets \(E_t\), the [same-floor switching loss](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows) gives
\[
2\sum_{t=u+L}^v\langle \bar U_t,\bar V_t\rangle_{E_t}
\le\mathcal D_L(u)+\frac{4\tau}{n}\sum_{t=u+L}^v |E_t|,\qquad
\mathcal D_L(u)=\frac{2}{L^2}\sum_{j=1}^{L-1}(L-j)
                             \|z_{u+1+j}-z_{u+1}\|^2 .
                                                               \tag{2}
\]
To see this, expand the average product into ordered pairs in \(I_t\times I_t\). For a fixed nonzero lag \(j\), a pair occurs in at most \(L-|j|\) averaging windows. The sum of the nonnegative unmasked switching losses over the allowed first times is bounded by the squared starting lag difference. These first times are consecutive when all pairs in \([u+1,v]\) are included. Bounding by those pairs is valid even when the spatial sets \(E_t\) vary. The lag-zero switching loss vanishes, and each floor term charges only \(E_t\). The lag contraction gives \(\mathcal D_L(u)\ll L\), including at the early endpoint.

The exact sector identity for the averaged step is
\[
\bar V_t-\bar V_{t-1}
=P_-\bar U_t+
  \frac{P_+(v_t-v_{t-L})+J(V_t-V_{t-L})}{L},
                                                               \tag{3}
\]
where \(v_s=z_{s+1}-z_s\). In the sum of absolute errors tested against \(w_t\), expand each lagged difference into single-step differences. Each step occurs at most \(L\) times. The one-lag loss and the speed bounds then give the same \(o(R^2)\) error as in the [one-step test](delayed-window-passage-receiver-growth.md#a-current-negative-probe-on-the-receiver). In detail the sum of norms of the single-step differences of \(v_t\) and \(g_t=\|V_t\|_1/\sqrt n\) is \(O((v+1)^{1/4})\) on the early pair and \(O(\sqrt H\,T^{-1/4})\) on the late pair. Multiply by \(O(R)\).

In \(2P_-\bar U_t=\bar U_t-J\bar U_t-K\bar U_t\), the local term is at most \(1/\theta\) times the overlap on \(S\), since \(w_t\le\bar V_t/\theta\). By (2) its total cost is \(O_\theta(L+H\tau |S|/n)\), a small fixed fraction of (1) when \(c\) is small. The constant and marked sources cost \(o(R^2)\) by the original sublinear-interval bound, since \(\sum_t\bar U_t\le\sum_{u<s\le v}U_s\) pointwise.

## The same height cut on the averaged source

Let \(\lambda=\rho q\) for any sufficiently small fixed \(\rho>0\), with \(\rho<\theta\epsilon_0\). Remove from \(\bar U_t\) the bulk sites where \(\bar V_t>\lambda\). Using \(E_t=\{i\ne0:\bar V_t(i)>\lambda\}\) in (2) and \(|E_t|\ll R^2/\lambda^2\), the removed positive first mass is
\[
\sum_{t=u+L}^v\|\mathbf1_{E_t}\bar U_t\|_1
\ll \lambda^{-1}\!\left(\mathcal D_L(u)+\frac{H\tau R^2}{n\lambda^2}\right).
                                                               \tag{4}
\]
Multiplying by the flat-kernel pairing factor \(\|f\|_1/\sqrt n=O(T^{-1/2})\) bounds its transport cost by \(O(L/\rho)+o(R^2)\). Choose \(c\) small relative to \(\rho\) and the margin in (1). The source on the surviving sites has \(\bar V_t\le\rho q\), whereas the probe needs \(\bar V_t>\theta\epsilon_0q\) at its active sites.

As in the one-step test, partition the reflection closure of \(\operatorname{supp}f\) into a bounded number of sets \(G_j\) with \(\sum_{i\in G_j}C_i\le\epsilon_1T\). Delete each entire \(G_j\) from the input paired with its own probe. The sum of all deletion costs is \(O(\epsilon_1R^2)\) since \(\sum_t\bar U_t\le C\). All the [older cuts on individual source times](delayed-window-passage-receiver-growth.md#longer-cuts-on-nearby-negative-activation), including the bound on every containing interval, can also precede averaging. The original first-mass bounds still apply because each source time has total averaging weight at most one.

Write \(A_{t,j}\) for the resulting genuine positive average, cut off the mark, off \(G_j\), and to \(\bar V_t\le\rho q\). Let
\[
x_{t,j}=\langle\mathbf1_{G_j} w_t,\bar V_t-\bar V_{t-1}\rangle,\qquad
y_{t,j}=-\tfrac12\langle\mathbf1_{G_j} w_t,K A_{t,j}\rangle .
\]
The preceding bounds control \(\sum_{t,j}|x_{t,j}-y_{t,j}|\) by any prescribed small fixed fraction of the margin in (1), after choosing \(c,\epsilon_1\) sufficiently small and then taking \(T\) large. For the projection and constant-sector errors this follows by summing absolute values over the disjoint output pieces before Cauchy–Schwarz. For the cuts it follows by summing their flat-kernel costs.

In particular some fixed piece \(G=G_j\) has \(\sum_t (x_{t,j}-2|x_{t,j}-y_{t,j}|)\gg R^2\). Each summand is bounded above by \(O(R/\sqrt L)\), by the initial lag contraction. Dropping the times where it is below a sufficiently small multiple of \(R^2/H\) loses at most a small fraction of the lower bound. Therefore, for this single \(G\), at least \(\gg R\sqrt L\) actual windows satisfy
\[
\boxed{\qquad -\langle\mathbf1_Gw_t,K A_{t,G}\rangle\gg R^2/H .\qquad}
                                                               \tag{5}
\]
At \(L=\lfloor c\sqrt T\rfloor\), this is \(\gg\sqrt T\) windows for either endpoint. The uncut averages also have
\(\|P_-\bar U_t\|+\|P_+\bar V_t\|\ll L^{-1/2}\), by telescoping the actual velocity over \(I_t\) and using lag contraction. This sector bound is on the uncut averages. Equation (5) keeps the stated input cuts.

## Using the sign of the averaged state

At this lag one may use \(w_t(i)=f_i\psi((-\bar z_t(i))_+/f_i)\), where \(\bar z_t=\bar U_t-\bar V_t\) is the actual average. Extend the scalar potential to be zero for arguments up to \(\theta\). The convex inequality then gives a lower bound on \(-\sum_t\langle w_t,\bar z_t-\bar z_{t-1}\rangle\) in terms of \(Z((-\bar z_v)_+)-Z((-\bar z_{u+L-1})_+)\). On \(S\) each boundary \(\bar U\) has norm \(O(R/L)\), by the complete credit \(\|C\mathbf1_S\|\ll R\) and the possible single uncharged row \(U_a\). Hence the change in the lower bound from the boundary terms in (1) is \(O(R^2/L)\). Also
\[
\sum_{t=u+L}^v |\langle w_t,\bar U_t-\bar U_{t-1}\rangle|
\le\frac{2\langle f,C\rangle+\langle f,U_u\rangle}{L}
 =O(R^2/L),
\]
since the difference of the means is \((U_t-U_{t-L})/L\). This recovers (1) for the averaged-state probe. The overlap and cut arguments apply because \(w_t\le\bar V_t/\theta\) and \(w_t(i)>0\) requires \(\bar z_t(i)<-\theta\epsilon_0q\).

One may also delete the target coordinates where \(V_{4T}>B T^{-1/4}\) for a sufficiently large fixed \(B\). The [terminal fourth-moment cutoff](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites) bounds the deleted squared \(V_{4T}\)-norm by \(O(T^{1/4})\). Since \(f\le V_{4T}\), this costs \(o(R^2)\) in the original receiver growth. On the remaining receiver the complete credit satisfies \(C_i\le V_{4T}(i)\le B T^{-1/4}\). Thus the actual positive mean is uniformly \(O(T^{-3/4})=o(q)\) at every retained target coordinate and every charged window used in (5).

A prime-uniform upper estimate that excludes (5) at this lag would rule out the receiver-growth compensation. The signed arithmetic estimate and the first delayed tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-averages-check.py) uses actual pairs at distances of order \(\sqrt T\) from the endpoints. It checks the convex step inequality, the averaged sector identity, the summed overlap bound, and the flat-kernel costs of the fixed spatial and common-height cuts. The largest sector residual was below \(4.4\times10^{-16}\). At \(p=1000033\) the early pair \((8,26)\) with \(L=4\) had averaged potential gain about \(0.001780\) and pruned total half-flux about \(0.000986\). In the averaged-state replay at \(p=100049\), the early pair \((6,19)\) with \(L=6\) had positive-mean correction about \(1.0\times10^{-5}\) and the height cut removed about \(7.10\) units of summed positive first mass. These floating-point samples test the identities and the stated finite cuts.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-averages-check.py \
  --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-averages-check.py \
  --primes 997 12553 100049 --block 2 --pieces 6 --lag-factor 1.1 \
  --height-factor .009 --state-probe
~~~
