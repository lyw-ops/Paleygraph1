# Localize the deep price's exterior pairing on both actual time traces

Use the genuine R295 cold and warm starts \(x,y\), original receiver \(S,v\), \(I=[l,m)\), and anchored test \(\psi_D\) for \(D=\{i\in S:r_i>L\theta\}\). Let \(E=S^c\setminus\{0\}\) and write \(A_s^u,C_s^u,\mu_s^u\) for the negative factor, positive factor, and mean of the actual path \(u=x,y\). Its physical floor is \(F^u\); the common mark has floor one and the bulk has floor zero for \(x\) and \(f=1/(nT)\) for \(y\). The signed deep price comparison uses \(\langle \mathbf1_E\psi_D,\sum_I(C_s^y-C_s^x)\rangle\), with the endpoint and receiver restorations already recorded. The exterior probe satisfies \(\|\psi_D|_E\|_\infty\ll_\eta N^{-3}\|v_D\|/L\). Take the qualifying-prime limit at fixed sufficiently large \(M\). [Actual deep price transfer](round-296-deep-receiver-anchored-price-transfer.md) · [Original signed score](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## A dyadic lag budget for all four physical pairings

Partition \(I\) into successive slabs \(B_R=[R,\min(2R,m))\), starting at \(R=l,2l,4l,\ldots\) below \(m\). Put
\[
 h_R=\left\lfloor\min\{R^{3/4}/\sqrt T,\ R/4,\ b-m\}\right\rfloor.
\]
The last two caps keep all shifted steps physical within the time interval through \(b\). They allow width of order \(T^{1/4}\) on late slabs for large primes. At width zero the sums use just the same clock.

For either paths \(u,w\in\{x,y\}\), and any \(|j|\le h_R\), use the exact midpoint loss for \(d_s=u_{s+j}-w_s\). The scalar contact above its common geometric floor is
\[
 \mathcal B_s=\sum_i(A^u_{s+j}(i)C^w_s(i)+C^u_{s+j}(i)A^w_s(i)-2\sqrt{F_i^uF_i^w})\ge0.
\]
The identity is
\[
 \|d_s\|^2-\|d_{s+1}\|^2+2\sum_i(\sqrt{F_i^u}-\sqrt{F_i^w})^2
 =\|d_{s+1}-d_s\|^2+2(\mu_{s+j}^u-\mu_s^w)^2+2\mathcal B_s .
\]
At the mark the baseline is two and its excess is nonnegative. On the bulk, restoring the baseline in either same-shift or mixed-floor comparison costs at most \(2|B_R|(n-1)f=O(R/T)\). The different-floor injection in the identity costs \(O(R/T)\) as well. At the left clock, \(\|u_R-w_R\|^2\le2R/T\) by the true same-start bound, and the genuine speed gives \(\|u_{R+j}-u_R\|^2\ll j^2 R^{-1/2}\). Hence \(\|d_R\|^2=O(R/T)\) at the prescribed width. Telescoping now yields the actual directed price budget
\[
 \boxed{\displaystyle \sum_{s\in B_R,i\ne0} A^u_{s+j}(i) C_s^w(i)
                     \ll R/T.}                                         \tag{1}
\]
The same argument before choosing \(h_R\) bounds the budget by \(O(R/T+j^2R^{-1/2})\) for all physical shifts with \(|j|\le R/4\). In particular (1) uses the small same-start gap at the left of each slab, so the costs sum geometrically. [Actual lag identity](round-296-full-marked-near-time-warm-debit.md#sum-the-genuine-cross-floor-loss-at-every-small-lag) · [Audited genuine warm speed and same-start regime](../../research/gpt-independent-audit-294.md)

## Both positive factors use one common negative-depth gate

For \(s\in B_R\) define \(D_{si}^u=(2h_R+1)^{-1}\sum_{|j|\le h_R}A^u_{s+j}(i)\). By (1), for either \(w\in\{x,y\}\) and any \(\rho>0\),
\[
 \sum_{s\in I,i\ne0:\,\max(D_{si}^x,D_{si}^y)\ge\rho/T} C_s^w(i)
 \le \frac{T}{\rho}\sum_{s\in I,i\ne0}(D_{si}^x+D_{si}^y) C_s^w(i)
 \ll T/\rho .                                                          \tag{2}
\]
Write \(\mathcal A=\{(s,i):s\in I,\ i\in E,\ \max(D^x_{si},D^y_{si})<\rho/T\}\). On the further set \(|y_s(i)|\ge \rho/T\), the scalar warm floor correction \(C_s^y(i)-[y_s(i)]_+\) is at most \(fT/\rho\), and its full bulk sum is \(O(T/\rho)\). The exact remaining signed test, with the near-zero floor retained, is therefore
\[
 \boxed{\begin{aligned}
 \left\langle\mathbf1_E\psi_D,\sum_I(C_s^y-C_s^x)\right\rangle
 ={}&\sum_{(s,i)\in\mathcal A}\psi_D(i)
  \big([y_s(i)]_+-[x_s(i)]_+\big)\\
 &+\sum_{(s,i)\in\mathcal A:\,|y_s(i)|<\rho/T}\psi_D(i)
       \big(C_s^y(i)-[y_s(i)]_+\big)
  +O_\eta\big(N\|v_D\|/(L\rho)\big).
 \end{aligned}}                                                       \tag{3}
\]
Thus a single common space-time mask suffices for the actual signed difference. The near-zero floor term may have either sign because the actual physical probe is signed. The two remaining fields can share their cancellation. At fixed \(\rho>0\) and a growing depth multiple \(L\), the deleted parts are subscale. The shallow receiver debit, marked work, Gram term, threshold and signed bank keep their original formulas. In the full first-gate upper comparison the exterior pairing in (3) enters with the plus sign from the deep price transfer. The remaining signed bound in (3) and the full first gate remain open.

## Finite replay

The 1024-bit Arb replay verifies the mixed loss for all four ordered pairs of the genuine cold and warm paths, at every actual lag used by the prescribed slabs for \(p=181,2069\). Its exterior test is the anchored extension from one original deep receiver row. The illustrative threshold \(\rho=1/4\) removes 572 and 14,574 observed site-clock pairs respectively. The replay checks the full signed decomposition including the retained near-zero floor and the removed higher-depth floor. At \(p=2069\) its full pairing is about \(-0.05242\) and its retained common-gate pairing about \(-0.01645\). Those values concern only the finite controls. [Replay script](round-296-deep-price-common-exterior-time-gate-check.py)
