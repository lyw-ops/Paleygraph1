# Directional negative lags and exterior credit in the original window

This draft continues the [receiver lag test](delayed-window-velocity-frequency-band.md#a-test-using-actual-negative-increments-at-lags-of-order-sqrt-t). Either direction of the zero-floor negative increment suffices as a kinetic test at the original scale. Both are represented by a signed Paley transport of genuine nonnegative positive activation summed over the lag. A cross-floor loss bound also allows the test to be restricted to time-coordinate pairs with small nearby positive credit.

## One direction suffices

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(d=b-a\). The positive-floor and zero-bulk-floor orbits start at zero with root weight one. Retain the actual \(B=B_\eta\), \(S=\{B>0\}\), \(m=m_\eta\), and \(C_i=\sum_{a<s<b}A_{+,s}^\tau(i)\). Write \(\mathcal M=1+\max_{t\le b}\|z_t^\tau\|^2=O(\sqrt T)\) in the critical regime. The cross-floor bound also gives \(\max_{t\le b}\|z_t^0\|^2=O(\sqrt T)\). Use counting norms and \(N_t=(-z_t^0)_+\).

For fixed \(\alpha>0\) put \(h=2\lfloor\alpha\sqrt T\rfloor+1\), \(I_h=\{a,\ldots,b-h-1\}\), \(u_t=N_{t+h}-N_t\), and
\[
D_{h,\pm}=\sum_{t\in I_h}\|(\pm u_t)_+\|_m^2.
\]
The last lag in the original test costs at most \(O(\sqrt T)\) in squared array norm, by nonexpansiveness and the Lipschitz property of the negative part. Telescoping the squares for \(t\in I_h\) gives
\[
\left|\sum_{t\in I_h}\big(\|N_{t+h}\|_m^2-\|N_t\|_m^2\big)\right|
\ll h\mathcal M .
\]
At each site \(N_{t+h}+N_t\ge |u_t|\). Expand the squared difference as \((N_{t+h}+N_t)((u_t)_+-(-u_t)_+)\) and apply Cauchy–Schwarz to the directional sum on the other side. In each direction this gives
\[
D_{h,\pm}\ll h\mathcal M+\sqrt{d\mathcal M\,D_{h,\mp}}.
\tag{1}
\]
Here \(h\mathcal M=O(T)\) and the relevant size for a lag array is \(T^{3/2}\). Thus \(D_{h,+}=o(T^{3/2})\) if and only if \(D_{h,-}=o(T^{3/2})\), under the stated critical energy bound. If one direction reaches \(T^{3/2}\) along a subsequence, both do. The [lag criterion](delayed-window-velocity-frequency-band.md#a-test-using-actual-negative-increments-at-lags-of-order-sqrt-t) shows that either directional little-oh for every sufficiently small fixed \(\alpha\), or for a sequence of fixed \(\alpha\)'s tending to zero, suffices to control the original velocity variance.

## Both directions come from the same nonnegative exterior input

Define the genuine positive activation sum over the lag and its exterior part by
\[
U_{t,h}=\sum_{s=t+1}^{t+h} A_{+,s}^\tau,\qquad F_{t,h}=\mathbf1_{S^c}U_{t,h}.
\]
All its summands occur among the original credited times. Write \(J\) for the spatial constant projection and \(P_\pm=(I-J\pm K)/2\). The projection relations from the [velocity formula](delayed-window-exterior-velocity.md#an-exterior-formula-for-the-remaining-velocity-variance) give
\[
P_-\Delta_h A_{-,t}^\tau=P_- U_{t,h},\qquad
P_+\Delta_h A_{-,t}^\tau=P_+(v_{t+h}^\tau-v_t^\tau).
\]
Indeed \(P_-\Delta A_{-,s}^\tau=P_- A_{+,s+1}^\tau\) at every step. The constant part is \(J\Delta_h A_{-,t}^\tau=J\Delta_h\phi_t^\tau/2\), since \(Jz_t^\tau=0\). The [unmasked lag loss](delayed-window-temporal-modes.md#a-signed-lag-sum-with-the-actual-occupation) consequently gives
\[
\sum_{t\in I_h}\|\Delta_h A_{-,t}^\tau-P_- U_{t,h}\|^2
\ll \|z_h^\tau\|^2 .
\tag{2}
\]

On \(S\), \(0\le U_{t,h}(i)\le C_i\), and \(\sum_{t\in I_h}U_{t,h}(i)\le h C_i\) by counting the occurrences of a charged time. Also \(C_i\le(-z_b^\tau(i))_+\). Therefore
\[
\sum_{t\in I_h}\|P_-(\mathbf1_S U_{t,h})\|_m^2
\le\sum_{t\in I_h}\|\mathbf1_S U_{t,h}\|^2
\le h\|C\mathbf1_S\|^2\ll h\mathcal M .
\tag{3}
\]
The exterior part satisfies \(P_-F_{t,h}=-(K+J)F_{t,h}/2\) on \(S\). Its constant projection over the receiver costs \(O_\eta((|S|/n)h^2 T)=O_\eta(T^{1/2})\), since \(F\ge0\), \(\langle j,F_{t,h}\rangle\le\sum_{s=t+1}^{t+h}g_s\), \(\sum_{s<b}g_s^2=O(T)\), and \(|S|/n=O_\eta(\mathcal M/T^2)\), with \(j=\mathbf1/\sqrt n\) and \(g_s=\langle j,A_{+,s}^\tau\rangle\).

Finally \(A_{-,s}^\tau\) differs from \(N_s\) off the root by \(O(1)\) in counting norm, uniformly through the full window. This follows from the cross-floor bound and \(0\le A_{-,s}^\tau-(-z_s^\tau)_+\le\sqrt{\tau/n}\) off the root. Its lag-array replacement costs \(O(T)\) in squared norm. Combining this with (2), (3) and the constant bound shows
\[
\boxed{\qquad
\sum_{t\in I_h}\left\|u_t+\tfrac12 K F_{t,h}\right\|_m^2=O_{\eta,\alpha}(T).
\qquad}
\tag{4}
\]
This comparison is on the original receiver and uses the original positive floor in every summand of the source. No sign conditioning is applied to the exterior activation.

Both arrays in (4) have squared norm \(O(T^{3/2})\), since the negative lag does by the critical energy bound. Positive parts are 1-Lipschitz, so
\[
D_{h,\pm}
=\tfrac14\sum_{t\in I_h}\|(\mp K F_{t,h})_+\|_m^2
+O_{\eta,\alpha}(T^{5/4}).
\tag{5}
\]
In particular a proof of the single-sign transport estimate for either sign at sufficiently small fixed multiples of \(\sqrt T\) suffices for the kinetic term. The transport must attain the critical size in both signs if the term persists.

For the descending direction, it is equivalent to bound \(\sum_{t\in I_h}\|(KF_{t,h}-\xi d/\sqrt n)_+\|_m^2=o(T^{3/2})\) for every fixed \(\xi>0\). Indeed the squared array cost of the removed threshold is at most \(|I_h||S|\xi^2d^2/n=O_\eta(\xi^2 T^{3/2})\); take \(\xi\downarrow0\) after the prime limit. Thus a proof may allow positive errors below this receiver height scale.

The source can also be restricted to the ordinary positive parts of the original states off the root. Set \(F'_{t,h}=\mathbf1_{S^c\setminus\{0\}}\sum_{s=t+1}^{t+h}(z_s^\tau)_+\). The bulk difference from \(F\) has squared array norm \(O(dh^2\tau)=O(T)\), since each off-root positive-floor correction has counting norm at most \(\sqrt\tau\). For the deleted root, \(|(K\phi_s^\tau)(0)|\le2\sqrt{p/n}\,g_s\) by the entry bound. The root update is a convolution in time with nonnegative weights of sum at most one. Thus \(\sum_{s<b}|z_s^\tau(0)|^2=O(T)\), and \(\sum_{s<b}|A_{+,s}^\tau(0)|^2=O(T)\). The transported root part has squared receiver norm summed in time at most \(O_\eta((|S|/n)h^2 T)=O_\eta(T^{1/2})\). Hence (4) and (5) hold with \(F'\) as well. This removes the marked source and the bulk floor correction while leaving the actual credit used to define the receiver unchanged.

## Discarding pairs with larger nearby positive credit

For \(t\in I_h\), let \(Y_t=\max(N_t,N_{t+h})\) pointwise and define the actual nearby credit
\[
V_{t,\ell}(i)=\sum_{\substack{a<s<b\\t-\ell\le s\le t+h+\ell}}A_{+,s}^\tau(i)
\]
for an integer \(\ell\ge0\). The [lagged cross-floor dissipation](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) bounds \(2 A_{+,s}^\tau(i)N_u(i)\) off the root by the nonnegative loss at that coordinate. For each fixed offset \(s-u\) the sum of that loss over time is at most the squared norm of the shifted initial state plus \(2b\tau\). All states used here occur by \(b\), so this is \(O(\sqrt T)\) under the critical energy bound, for either sign of the offset. Apply the loss to \(u=t\) and \(u=t+h\), use \(Y_t\le N_t+N_{t+h}\), and sum the possible offsets. This yields
\[
\sum_{t\in I_h}\langle mY_t,V_{t,\ell}\rangle\ll (1+h+\ell)\sqrt T .
\tag{6}
\]
On the time-coordinate pairs where \(V_{t,\ell}(i)>\lambda Y_t(i)\), one has \(|u_t(i)|^2\le Y_t(i)^2\le\lambda^{-1}Y_t(i)V_{t,\ell}(i)\). For \(\ell=\lfloor T^{3/4}\rfloor\) and \(\lambda=T^{-1/8}\), the squared lag energy of all these pairs is therefore \(O(T^{11/8})=o(T^{3/2})\). The same deletion works separately in either direction and in (5), by the squared-array error (4). A critical directional contribution survives with relative positive credit at most \(T^{-1/8}\) in neighborhoods of the two times much longer than the lag itself.

The needed prime estimate is now a one-sided comparison for the actual nonnegative exterior sums on the credited receiver, with the deletion (6) available. The signed curvature and excess negative occupation remain separate outstanding estimates. The deductions await independent review.

## Finite replay and the descending sign

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-directional-lag-check.py \
  --primes 5 997 12553 22769 100049 1000033 --square-roots 31 151 --through 25000
```

The replay uses \(\eta=0.005\), \(\alpha=1/2\), and the exact time ranges in the formulas. It verifies the directional bound with the actual boundary and Cauchy–Schwarz terms, the spectral residual budget, the interior credit bound, the squared-array comparison, and the nearby-credit deletion inequality. These are floating-point checks on two independently evolved floors. The selected six primes and four square orientations passed.

With the same parameters, the scan through 25,000 covered 1,372 target primes and 1,367 nonempty receivers. It found no positive exterior transport with scaled descending energy \(\sum_{t\in I_h}\|(KF_{t,h}/2)_+\|_m^2/(d\sqrt T)\) above \(10^{-14}\). The actual negative increments have decreases in the nonempty examples below. Restoring the constant sector of the exterior projection also reveals decreases, which matter at the measured finite sizes.

| Prime \(p\) | \(h\) | \(D_{h,+}/(d\sqrt T)\) | \(D_{h,-}/(d\sqrt T)\) | Descending energy using \((K+J)F/2\), scaled |
| ---: | ---: | ---: | ---: | ---: |
| 997 | 3 | \(1.8662\cdot10^{-3}\) | \(4.9237\cdot10^{-5}\) | \(2.6388\cdot10^{-5}\) |
| 12553 | 5 | \(1.3867\cdot10^{-4}\) | \(1.6653\cdot10^{-5}\) | \(5.3375\cdot10^{-6}\) |
| 100049 | 7 | \(2.3624\cdot10^{-5}\) | \(1.7746\cdot10^{-6}\) | \(5.1267\cdot10^{-7}\) |
| 1000033 | 9 | \(1.6846\cdot10^{-7}\) | \(7.1452\cdot10^{-9}\) | \(2.2909\cdot10^{-9}\) |

The finite scan tests one threshold and one lag constant. The prime-uniform claim concerns all fixed receiver thresholds and a family of sufficiently small fixed lag constants as above.
