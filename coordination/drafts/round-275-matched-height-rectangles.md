# A four-shift price for joint donor and receiver height cuts

Post-dispatch calculation pending independent review. Use the genuine critical class, terminal \(u_-\), original \(v\), and full R274 (14) debit. In particular \(\|v\|\le1\), \(\|u_-\|^2=O(\sqrt T)\), \(\|u_-\|_1=O(\sqrt n)\), \(t_0=(TG^2)^{-1}\), and \(G=\log(2+T)\). All norms below use counting measure. The spatial sign of each retained contribution remains its original sign.

The [genuine four-shift comparison](../roadmaps/delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) gives, for any real row \(r\),
\[
 \|Kr\|_4\ll n^{-1/4}\big(\|r\|+p^{-1/8}\|r\|_1\big).
\]
It uses the two disjoint character lifts of each distinct center and Katz's fixed-degree square-root estimate, with collisions included in the independent angular fourth moment. [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84)

## Removing rectangles from the signed pairing

The following estimate applies to \(u_1\) and also to a signed source \(f\) dominated in absolute value by an envelope \(U\ge0\), where \(\|U\|^2\ll\sqrt T\) and every nonzero \(U_j\) exceeds \(t_0\). For example \(U=u_1\). Put \(t_k=2^kt_0\) for integers \(k\ge0\), and restrict \(f_k\) to \(t_k<U_j\le2t_k\). With \(E_k=\sum_{t_k<U_j\le2t_k}U_j^2\), the envelope gives \(\|f_k\|_{4/3}\le t_k^{-1/2}E_k^{3/4}\). Put
\[
 h_k=\frac{G}{T\sqrt{t_k}},\qquad
 r_k=v\mathbf1_{\{v>h_k\}} .
\]
Uniformly over the original class,
\[
 \sum_k|\langle Kf_k,r_k\rangle|
 \ll T^{1/8}G+\frac{T^{1/4}}G
 =O(T^{1/4}/G).                                                   \tag{1}
\]
Indeed symmetry of \(K\), Hölder, and the four-shift bound give the sum of
\[
 n^{-1/4}\sum_k t_k^{-1/2}E_k^{3/4}\|r_k\|,\qquad
 n^{-1/4}p^{-1/8}\sum_k t_k^{-1/2}E_k^{3/4}\|r_k\|_1 .
\]
The first is \(O(T^{1/8}G)\) since \(E_k\ll\sqrt T\), \(\|r_k\|\le1\), and \(\sum_k t_k^{-1/2}\ll t_0^{-1/2}\). For the second, for each \(i\) with \(v_i>0\) the contributing \(k\) satisfy \(t_k>(G/(Tv_i))^2\). Summing the decreasing geometric tail gives \(\sum_{k:v_i>h_k}t_k^{-1/2}\le (1-2^{-1/2})^{-1}Tv_i/G\). Consequently \(\sum_k t_k^{-1/2}\|r_k\|_1\ll T\|v\|^2/G\), which proves (1).

In R274 (14) replace \(-\langle Ku_1,v\rangle\) by the signed sum \(-\sum_k\langle K(u_1)_k,v-r_k\rangle\). Keep the exact effective threshold, absolute prefix and \(V\) evaluated on the full original receiver. The omitted signed rectangles cost (1), independently of the debit. Every retained pair satisfies \(\sqrt{u_1(j)}v_i\le\sqrt2 G/T\), and hence \(u_1(j)v_i=O_\eta(GT^{-5/4})\). The test deletes the whole rectangles with their signs. An arbitrary subrelation inside a rectangle has no estimate from this proof.

The envelope version applies to a signed difference of two middle profiles when their common part is removed before pairing. Use their pointwise maximum as \(U\) and the same dyadic mask for both profiles. The same \(\ell^2\) estimate follows when both underlying negative factors have squared norm \(O(\sqrt T)\). The exact effective threshold and warm charge of that signed comparison still have to be retained.

## A fixed cutoff paid by an original debit

For any nonnegative receiver weight \(w\) and \(L>0\), change the removed receiver row to \(r_k=v\mathbf1_{\{w>L T^{-3/4}/\sqrt{t_k}\}}\). The same geometric sum now bounds \(\sum_k t_k^{-1/2}\|r_k\|_1\) by \(C T^{3/4}\langle w,v\rangle/L\). Before using any upper bound on \(\langle w,v\rangle\), the deletion therefore satisfies
\[
 \sum_k|\langle Kf_k,r_k\rangle|
 \ll T^{1/8}G+\frac{\langle w,v\rangle}{L}.                           \tag{2}
\]
This permits a fixed \(L\) with an explicit debit allocation, in addition to the growing-\(L\) absolute price. Put \(B_i=\theta_{\rm eff}(i)+|x_a(i)|+V_i\) on the original hinge, with \(V_i\ge0\) the localized warm height sum from R274 (3)–(4), so \(V=\langle V_i,v\rangle\). With \(w=B\), choose fixed \(L\) large enough that (2) spends at most one quarter of \(\langle B,v\rangle\) plus \(o(T^{1/4})\). A sufficient comparison on the retained rectangles spends at most the remaining three quarters. The equivalent signed comparison retains the exact removed score \(E_{\rm rem}=-\sum_k\langle Kf_k,r_k\rangle\) in the corrected debit \(\langle B,v\rangle-E_{\rm rem}\). This uses the original debit once, and bounds the retained products by \(\sqrt{U_j}B_i\le\sqrt2 L T^{-3/4}\).

One may also take \(w_i=-x_b(i)\) on the hinge. Then \(\langle w,v\rangle=H+D_v\) exactly, and R274 gives \(D_v\le 2\langle B,v\rangle+O_\eta(1+T^{1/4}/G)\). With \(f=u_1\), let \(F_L=-\sum_k\langle Kf_k,v-r_k\rangle\). Combining (2) with (14) gives, for a uniform constant \(C\) and any fixed sufficiently large \(L\),
\[
 (1-C/L)H\ \le\ F_L-(1-2C/L)\langle B,v\rangle+o(T^{1/4}).
\]
A signed subcritical upper bound for this reduced score would suffice. This fixes the product cutoff using a prescribed fraction of the original debit and, for the second choice of \(w\), absorbs a prescribed fraction of \(H\) on its own side. The comparison with the exact signed removed score remains equivalent.

## An additional height restriction on a failing receiver

On a hypothetical subsequence with \(H\ge cT^{1/4}\), take \(r=v\mathbf1_{\{v>A/\sqrt T\}}\) with \(A\) sufficiently large depending on \(c\) and the critical constants. The genuine terminal relation \(u_-=-Ku_-+\mu_bj+2Q_c\delta_b\), the four-shift estimate, and \(\|u_-\|_{4/3}\ll n^{1/4}T^{1/8}\) give
\[
 H\|r\|^2\le \langle u_-,r\rangle
 \ll T^{1/8}\|r\|+T^{-1/4}\|r\|_1 .
\]
The first inequality uses the nonnegative physical debit and the actual identity \(g=Hv\) on its support. Since \(\|r\|_1\le\sqrt T\|r\|^2/A\), absorption gives \(\|r\|=O_c(T^{-1/8})\) and \(\langle u_-,r\rangle=O_c(1)\). The original physical debit on \(r\) is therefore \(O_c(1)\), as are the R274 effective threshold, prefix and localized warm charges there. The same fourth-moment calculation bounds \(|\langle Ku_1,r\rangle|=O_c(1)\). This is the cold-orbit signed-ledger application of the existing [large receiver height estimate](../roadmaps/delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites). It permits dropping the high receiver and its corresponding charges in a failure test, while (1) applies even without a failure premise.

These cuts leave the signed upper bound over the retained pairs open.

## Finite spot checks

An in-memory outward-rounded replay of the archived [R271 exact-input orbits](../../research/paley-271-schur-terminal-activation-check.py) used \((p,\eta)=(53,119/1000),(97,1/200),(181,119/1000)\). Heights were tested in physical coordinates using the even-basis multiplicities. For each input the coefficient in place of \(G\) in \(h_k\) was chosen at the midpoint of the largest gap between the values \(Tv_i\sqrt{t_k}\) on nonzero even representatives. This exercises both sides of the cut. The replay checked the full signed pairing identity, the geometric sum bound and every retained height product. Among the respective \(4,10,18\) nonzero even-representative pairs, one was deleted on each input. The deleted \(\langle Kf_k,r_k\rangle\) sums had midpoints \(-0.42572778,-0.20502722,-0.20726708\). These fixed-input checks exercise the cut geometry and its sign accounting. The uniform price in (1) uses the analytic fourth-moment estimate with \(G\).
