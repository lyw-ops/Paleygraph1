# Terminal-weighted occupation and a truncated D2 test

Separate coordinator calculation for the R256 activation-band proposal. Keep its original D2 orbit and every fixed threshold \(\eta>0\). Work in its critical cold range \(E_b\le C_0\sqrt T\). Set \(q=d/\sqrt n\), \(F_i=\sum_{t\in I} A_{+,t}(i)\), and \(H=\|g\|\), \(v=g/H\) for a nonzero original hinge \(g\). Use the actual mean occupation
\[
 W_p=q^{-1}\sum_{i\in S} v_i^2 F_i .
\]
This is a forward quantity weighted by the squared credited hinge. It can be smaller than \(q^{-1}|S|^{-1}\sum_S F_i\) when highly occupied sites carry little hinge mass.

For \(0<\rho\le1\), put \(S'=S\cap\{F_i\le \rho q\}\) and \(v'=v\,1_{S'}\). Then
\[
 1-\|v'\|^2\le W_p/\rho,\qquad
 \langle g,v'\rangle=H\|v'\|^2,\qquad
 \sum_{S'} F_i\le\rho q\,|S|\ll_{\eta,C_0}\rho T .
\]
Use the true backward row from \(Pv'\), rather than truncating the row computed for \(v\). The marked telescope carries the actual signed prefix, threshold and occupation paired with \(v'\), with the same subcritical error as in R255 since \(\|v'\|\le1\). The inside terms on \(S'\) have total absolute value \(O_{\eta,C_0}(\rho^{1/3}T^{1/4})\), by the activation-band calculation using \(\sum_{S'}F_i\) and \(\|k_{S'}\|\le\|k_S\|\). Its exterior contains all original bulk sites outside \(S'\), including \(S\setminus S'\).

When \(0<W_p\le1\), choosing \(\rho=W_p^{3/4}\) bounds the relative hinge loss and the inside error in units of \(T^{1/4}\) by \(O_{\eta,C_0}(W_p^{1/4})\). If \(W_p=0\) the inside vanishes. In particular \(W_p=o(1)\) gives a truncated same-threshold test with all charges for \(v'\) and a negligible inside even if the unweighted occupation on \(S\) is comparable to \(T\). The remaining exterior must be estimated with this true truncated adjoint, using the new support. The ordinary prime D2 target is still open.
