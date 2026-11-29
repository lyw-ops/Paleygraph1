# Fixed sending-height bounds for the R278 signed remainder

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. Use the full R278 hypotheses and first take the qualifying-prime limsup at each fixed \(M\ge1\). The original sending field is \(D\) from R278 (1), with height \(s_j=|U_j|\) on its exterior band and \(s_j=r_j\) on the shallow hinge. Keep the actual \(t_i,c_M,\rho_i\) from R278 (5), computed using the original product-of-heights edge cut and the original depth masks. Write \(tv=(t_i v_i)_i\), and let
\[
 L=\gamma\,\mathbf 1_{\{W\le G^3|F|\}}\,\mathbf 1_{\{|F|>h_0\}}
\]
be the common mask from R278 (10). The signed threshold in \(\rho_i\), full timed credit in \(\beta_i\) and the shallow return \(\langle u_0,y\rangle\) continue to use the original definitions.

For a fixed \(B_1\ge1\) put
\[
 D^{\#}=D\,\mathbf 1_{\{B_1^{-3}/T<s_j\le B_1/(4\sqrt T)\}},\qquad
 \mathcal P_{M,B_1}=-\langle D^{\#},LKv-K(tv)\rangle
             -\langle v,\rho\rangle+\langle u_0,y\rangle .
\]
The new height band depends on the sending index only. The bound is
\[
 \limsup_{p\to\infty}T^{-1/4}|\mathcal R_M-\mathcal P_{M,B_1}|
       \ll_\eta B_1^{-1/2}+M^{-1}.                                      \tag{1}
\]
In particular at \(B_1=M^2\) the normalized positive-part difference with denominator \((1-c_M)T^{1/4}\) is \(O_\eta(M^{-1/2})\) after the prime limsup. Thus it suffices in R278 (9) to treat a single signed product on a sending-height band with upper endpoint \(M^2/(4\sqrt T)\). The exact \(1-c_M\) and the finite compensation in R278 (7)–(8) still govern the transfer through \(H\). This comparison leaves the sign of the retained term open.

## Proof of the comparison

Use the original signed kernel values \(-K_{ij}D_j\). Removing the product-of-heights indicator in the difference of retained and matched fluxes costs \(O_\eta(T^{1/4}/\ell)\) by R278 (3), since \(|\Gamma_{R_i}(j)-t_i|\le1\). The remaining finite signed score differs from
\[
 -\langle D,y-K(tv)\rangle-\langle v,\rho\rangle+\langle u_0,y\rangle
\]
by precisely the restored signed edge contribution. Now replace \(y\) in this first pairing by \(LKv\). R278 (10), paired with \(\|D\|\ll T^{1/4}\), costs \(O_\eta(T^{1/4}[M^{-1}+M^{3/2}T^{-1/8}])\). The shallow pairing continues to use the real \(y\).

The cut of the lower endpoint has counting norm \(O(T^{1/4}/B_1)\). For large primes at fixed \(B_1\), no hinge site has \(r_i\le B_1^{-3}/T\). The exterior contribution is bounded by the sum of the norms of \(\min(A_b,B_1^{-3}/T)\) and \(\min(A_a,B_1^{-3}/T)\). For the terminal term use its first norm \(O(\sqrt n)\). For the prefix use R275 (5) with \(q\asymp a/B_1^2\), which gives \(O(T^{1/4}/B_1)\) by the averaging estimate used in R278 (2). Both rows of the displayed pairing have norm at most one individually.

For the higher sending heights define \(D_>=D\mathbf 1_{\{s_j>B_1/(4\sqrt T)\}}\). Since \(\sum_j s_j|D_j|\le\|U\|^2+\|x_b\|^2\ll\sqrt T\),
\[
 \|D_>\|_1\ll T/B_1,\qquad \|D_>\|\ll T^{1/4},\qquad
 \|D_>\|_{4/3}\le\sqrt{\|D_>\|_1\|D_>\|}\ll B_1^{-1/2}T^{5/8}.
\]
For either \(m=v\) or \(m=tv\), the genuine four-shift estimate gives
\[
 \|Km\|_4\ll T^{-3/4}(1+T^{-3/8}\|v\|_1).
\]
Multiplication of \(D_>\) by \(L\) can only reduce its \(4/3\)-norm. Hölder therefore prices either upper-height pairing by
\[
 O\big(B_1^{-1/2}(T^{-1/8}+T^{-1/2}\|v\|_1)\big).
\]
The second term is bounded by a fixed multiple depending on \(\eta\) of \(B_1^{-1/2}\theta\|v\|_1\), and \(\|v\|_1\ll_\eta T^{3/4}\). This proves (1). The argument also applies to the masked and unmasked signed upper-height rows against arbitrary receiver multipliers in \([-1,1]\), with the same upper-height bound after replacing depth masks by \(L\). Indeed R278 (10) uses only \(\|mv\|\le1\), disjoint depth supports and \(\sum_R R\|mw_R\|_1\le\langle r,v\rangle\) for such site multipliers \(m\). This estimates signed sums before taking absolute values at the receiver. It gives no bound of this size for the sum of absolute edge values.

[R278 signed rows and common mask](../../research/gpt-signed-endpoint-shallow-hinge-278.md) · [R275 prefix clipping and the four-shift estimate](../../research/gpt-signed-middle-height-pairing-275.md)

## Finite checks

An in-memory extension of the [frozen R278 interval checker](../../research/paley-278-signed-endpoint-shallow-hinge-check.py) used its seven original rows and the modified split at \(p=2069\), at \(M=1,2\). For \(B_1=1,M^2\) it reconstructed the rectangular score both from the direct signed physical rows and from \(-\langle D^{\#},y-K(tv)\rangle\) with the original debits. It checked that the exact difference from \(\mathcal R_M\) was the signed restored edge term minus the two signed height deletions. It also enclosed the difference between the depth and common mask scores by the exact pairing \(\langle D^{\#},LKv-y\rangle\).

At \(p=181,\eta=.119,M=1,B_1=1\), the restored term and the lower and upper deletions had midpoints \(0.03364109,-0.03739888,0.15729518\), respectively. The rectangular remainder was \(-0.18136247\). At \(p=97,\eta=.005,M=2,B_1=4\), the upper deletion midpoint was \(0.01031860\), and the remainder was \(0.07287747\). These readings check the signed identities on the saved finite controls. The asymptotic estimate uses the analytic heights and the original activity hypotheses.
