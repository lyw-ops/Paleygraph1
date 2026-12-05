# The persistent bank can use two-sided sign runs of growing power length

Use the genuine R294 decision family, the actual orders \(\mathscr D_\sharp\), both zero-start orbits, original gathered warm injections and both lag legs. Keep the spatial Gram, complete price and original pooled credit. For the nonempty bank write \(k=|\mathscr D_\sharp|\le T^{o(1)}\), \(E=\max\mathscr D_\sharp\le\max(2,\lfloor\sqrt T\rfloor)\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(\ell=\lfloor N^2/(kG^2)\rfloor\), \(b=4T\), \(m=b-q\) and \(q=\lfloor\lfloor\sqrt T\rfloor/G\rfloor\). For an empty bank there is no work to remove. All norms count physical sites. Take qualifying primes first at fixed sufficiently large \(M\). The draft awaits independent review. [R294 decision](../../research/gpt-independent-audit-294.md) · [Recent-work offset](round-295-warm-quotient-offset-removes-recent-work.md)

## A true signed visit on either side has the same squared-height bound

On a dyadic time slab \(D\le s<2D\), intersected with \([\ell,m)\), fix an integer \(J\) with \(2J\le D/2\) and \(s+2J\le b\) at every tested start. For a site with \(y_s(i)\ne0\), set \(\sigma=\operatorname{sgn}(y_s(i))\). Let \(X_{D,J}(s)\) consist of sites with \(\sigma y_t(i)\le0\) for some integer \(t\in[s-J,s+J]\). Thus it includes actual visits to zero and changes of either sign. On the real warm orbit,
\[
 \sum_{s\in[D,2D)\cap[\ell,m)}\|y_s\mathbf1_{X_{D,J}(s)}\|^2
 \ll J^4D^{-1/2}.                                                        \tag{1}
\]
To prove it, use the affine line through \(y_s(i)\) with slope \(\delta_s(i)=y_{s+1}(i)-y_s(i)\). Its error for \(|t-s|\le2J\) is bounded by
\[
 R=(2J)^{3/2}\left(\sum_{u=s-2J}^{s+2J-2}|\delta_{u+1}(i)-\delta_u(i)|^2\right)^{1/2} .
\]
For \(Y=|y_s(i)|\le4R\), bound \(Y^2\) by \(16R^2\). Otherwise an opposite closed half-line visit within \(J\) on the left requires \(\sigma\delta_s(i)\ge(Y-R)/J\). This makes \(\sigma y_{s-2J}(i)<-Y/4\) and \(\sigma y_{s+2J}(i)\ge Y\). A visit on the right instead requires \(\sigma\delta_s(i)\le-(Y-R)/J\), reversing the endpoints of these bounds. For either direction,
\[
 |y_s(i)|^2\mathbf1_{X_{D,J}(s)}\le4[-y_{s-2J}(i)y_{s+2J}(i)]_++16R^2 .   \tag{2}
\]
Sum the first term by the exact warm lag-\(4J\) dissipation, with initial squared lag at most \((4J)^2\|\delta_{D-2J}\|^2\). For the second, any squared second difference occurs at most \(4J\) times, and the lag-one telescope bounds their sum by \(\|\delta_{D-2J}\|^2\). Use the true speed \(\|\delta_{D-2J}\|^2\ll D^{-1/2}\). The lag loss also uses the step following the latest sampled endpoint. For the choices below, that step lies on the actual orbit through \(b\), because \(s<m\) and \(2J<q\). [R295 physical lag loss and one-sided argument](../../research/gpt-signed-recent-warm-increments-295.md)

## Use the cheaper bound on each physical time scale

Take dyadic starts \(D=2^j\ell<m\) and define
\[
 A_D=\min(D^{1/4},\sqrt E\,D^{-1/4}),\qquad
 J_D=\left\lfloor\left(\frac{N}{G^2\sqrt{k}\,A_D}\right)^{1/2}\right\rfloor .        \tag{3}
\]
At sufficiently large primes all of these integers tend to infinity and exceed the original recent lookback \(\lceil G\rceil\). In fact \(A_D\le E^{1/4}\ll T^{1/8}\), so \(J_D\gg T^{1/16}/(Gk^{1/4})\) throughout. On the last scales \(D\asymp T\), \(A_D\ll1\) and \(J_D\gg T^{1/8}/(Gk^{1/4})\). Also \(J_D=O(T^{1/4})\), since \(D\le4T\) and \(E\ge2\). This makes \(2J_D\le D/2\) and \(2J_D<q\) eventually, uniformly on the banks, so (1) applies even at the last transitions before \(m\). No proof step uses a changed terminal or a new lag window for the readout.

In every class and at every time in this slab, start from the genuine R294 survivors defining \(U'\). Delete all sites in \(X_{D,J_D}(s)\), on either sign, and recompute the actual minimum. Denote its nonnegative raw decrement by \(D_{e,s,C}\) and its lifted class average by \(a_{e,s}=(e/n)D_{e,s,C}\). Jensen and (1) give \(\sum_s\|a_{e,s}\|^2\ll J_D^4 D^{-1/2}\) for each order. These bounds remain valid when a class changes which sign is its minority.

* If \(D\le E\), pay the decrement in absolute value under the eventual full-grid adjoint. The time sum uses the true slab length at most \(D\), and the order sum uses \(\sum_e B_e\ll_M\sqrt k\). It costs \(O_M(\sqrt k\,J_D^2D^{1/4})\).
* If \(D>E\), put \(c_{e,s}=2\max_C a_{e,s}(C)\) and use the exact forcing \(t_0+2a_{e,s}-c_{e,s}\) with raw source \(U-D_{e,s,C}\) on the whole grid. This common offset changes no state readout. Its part of the floor bound is \(O_M((\sum_{e,s}n c_{e,s}^2)^{1/2})\), at most \(O_M(\sqrt{kE}\,J_D^2 D^{-1/4})\) by \(n c_{e,s}^2\le4e\|a_{e,s}\|^2\) and (1).

The chosen bound on every slab is \(O_M(N/G^2)\) by (3). The sum over \(O(G)\) slabs is \(O_M(N/G)\). Recompute one exact adjoint with the prescribed offsets on the second group of slabs and the original centered splitting on the first. The midpoint loss bounds this same adjoint on both groups. Restore the raw R294 caps and prefix as in the recent-work offset, using the unchanged \(B_e\) and the true quotient boundary. This connects the new signed contracted minority to \(W'\), with total error \(O_M(N/G)\). [Fixed-readout transfer and common-offset loss](round-295-warm-quotient-offset-removes-recent-work.md)

One may also delete the earlier shallow persistent heights \(|y_s(i)|\le\tau=N/(G\sqrt{k n T})\) at the same scale. On every slab include this additional raw decrement in the offset splitting. Its class average is at most \(\tau\). Its total offset cost is \(O_M(\sqrt{k n T}\tau)=O_M(N/G)\). On the direct-payment slabs, deleting the shallow rows first leaves the absolute bound for the subsequent sign-run deletion valid, since that bound uses only the actual removed sign heights. If \(U^{\rm long}\) is the resulting raw minority and \(Q^{\rm long}\) the one recomputed adjoint, the signed replacement is
\[
 W'=\sum_{\ell\le s<m,e,C}Q^{\rm long}_{e,s}(C)U^{\rm long}_{e,s,C}+O_M(N/G).
\]
Every surviving site has a whole interval \([s-J_D,s+J_D]\) of its actual strict sign. The original price \(L-e_J[\tau_{\rm bank}]-\sum_{s<b}w_s\), where \(\tau_{\rm bank}\) denotes the unchanged R294 shallow receiver probe, remains in the first-gate comparison. The remaining signed work is on these longer-lived, above-threshold sites. The first-gate inequality and the existence of a cofinal qualifying family remain open. [Full bank and pooled comparator](../../research/gpt-warm-class-signed-mixing-294.md)

## Finite replay

The exact scalar check covers 24,720 eligible paths for spans one and two, including 4,824 with a right-hand visit and no left-hand visit. On the genuine \(p=181\) enlarged parity bank, the 1024-bit Arb check uses spans one and two on the original common horizon and verifies (2) at every passing site. There are 10 future-only site-times on the physical orbit and 20 surviving site-times are deleted by the two-sided test. Five late offsets are nonzero. The resulting signed survivor contraction is \(+0.000853232211703237\). Restoring its own early direct debit, prefix, caps, floor and mark gives the unchanged warm readout \(+0.00135200848128930\), with absolute equality residual below \(10^{-50}\). This finite replay uses illustrative small spans. The growing span bound comes from (1)–(3). [Replay script](round-295-warm-quotient-long-two-sided-sign-runs-check.py)
