# Pay cold sign changes in the joint aligned-source comparison

Work on the genuine R294 decision family and its original two zero starts, lag windows, receiver, Gram term and full warm price. Take qualifying primes at fixed sufficiently large \(M\) before the outer \(M\)-limit. Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(m=b-q\), \(L=\lfloor\sqrt T/G^2\rfloor\) and \(J=\max(1,\lfloor T^{1/8}/G\rfloor)\). This exploratory calculation uses the cold aligned-source representation of the full joint score. The warm-bank recent-mixing calculation uses a separate probe. [Joint aligned source](round-295-joint-cold-aligned-source.md) · [Warm-bank time geometry](../../research/gpt-signed-recent-warm-increments-295.md)

Let \(x_s\) be the true cold state, \(P\) the projection perpendicular to \(\mathbf1,e_0-\mathbf1/n,Ke_0\), and \(h_s=(I-P)x_s\). Use the plus orientation of that representation. Its full fitted slope and joint adjoint are computed once through \(m\). On the bulk define \(r_s(i)\) as the fitted residual, so \(r_s(i)=4x_s(i)h_s(i)/(x_s(i)+h_s(i))\) when both factors are positive and is zero elsewhere. With \(k_s=K\lambda_{s+1}\) from the same joint adjoint, for any spacetime region \(E\) of bulk sites the weighted midpoint loss bounds
\[
 \tfrac12\sum_E|r_s(i)k_s(i)|\ll_M\left(\sum_E[x_s(i)]_+[h_s(i)]_+\right)^{1/2}.               \tag{1}
\]
The physical scale of the projected-away field is \(\sum_{s<D}\|h_s\|^2\ll D\) for every prefix within the horizon, by the two stable mark recursions and cold mean energy from zero. The physical speed is \(\|\delta_s\|\ll(1+s)^{-1/4}\) with \(\delta_s=x_{s+1}-x_s\). [Cold speed](../../research/gpt-independent-audit-276.md)

## Pay sites with a zero or opposite sign within either time direction

For \(L\le s<m-2J\), let \(E\) consist of bulk sites with \(x_s(i)>0\) and \(x_t(i)\le0\) at some \(t\) with \(0<|t-s|\le J\). Both times belong to the actual orbit. To bound this region, compare the cold orbit to its own translate. For an integer lag \(d\ge1\), let \(u_v=x_{v+d}-x_v\) and \(w_v=\phi^0(x_{v+d})-\phi^0(x_v)\). The midpoint recurrence and its scalar activation give
\[
 \begin{aligned}
 \|u_v\|^2-\|u_{v+1}\|^2
 &=\|u_{v+1}-u_v\|^2+\tfrac12(\|u_v\|^2-\|Kw_v\|^2)\\
 &\ge\|u_{v+1}-u_v\|^2+2\sum_i[-x_v(i)x_{v+d}(i)]_+ .
 \end{aligned}                                                        \tag{2}
\]
Indeed the fixed activation at each coordinate is 1-Lipschitz as a function of absolute height, including the mark. Use \((x-y)^2-(|x|-|y|)^2=4[-xy]_+\). Summing (2) starting at \(v_0\) costs at most \(d^2\|\delta_{v_0}\|^2\) since the physical speed decreases.

At a site-time with \(Y=x_s(i)>0\), use the line through \(Y\) at time \(s\) with slope \(\delta_s(i)\). At distances at most \(2J\) the absolute error is at most
\[
 F_s(i)=(2J)^{3/2}\Big(\sum_{v=s-2J}^{s+2J-2}|\delta_{v+1}(i)-\delta_v(i)|^2\Big)^{1/2}
\]
by summing slope differences. If \(Y>4F_s(i)\) and a nonpositive sample occurs in the preceding \(J\) times, the slope is at least \((Y-F_s(i))/J\). The actual left endpoint at \(s-2J\) is at most \(-Y+3F_s(i)<-Y/4\) and the right endpoint is at least \(Y\). A subsequent nonpositive sample leads to the same bounds with left and right exchanged. If \(Y\le4F_s(i)\), bound its square by \(16F_s(i)^2\). This proves
\[
 x_s(i)^2\mathbf1_E(s,i)\le 4[-x_{s-2J}(i)x_{s+2J}(i)]_++16F_s(i)^2 .                 \tag{3}
\]

On the slab \([D,2D)\) with \(D=2^jL\), intersected with \([L,m-2J)\), sum (3) in space and time. The lag \(4J\) use of (2) bounds the first term by \(O(J^2D^{-1/2})\). Each squared second difference in the last term appears at most \(4J\) times. The lag-one use of (2) bounds this term by \(O(J^4D^{-1/2})\). The telescopes start no earlier than \(D-2J\ge D/2\) for large \(T\) and all compared endpoints are within the horizon. Thus
\[
 \sum_{E,\,D\le s<2D}x_s(i)^2\ll J^4 D^{-1/2}.
\]
Apply Cauchy–Schwarz with \(\sum_{D\le s<2D}\|h_s\|^2\ll D\). Then the energy on the right of (1) *before its square root* is \(O(J^2D^{1/4})\) on the slab. Summing the resulting work bounds geometrically gives
\[
 \tfrac12\sum_E|r_s(i)k_s(i)|\ll_M J T^{1/8}=O_M(N/G).                \tag{4}
\]
This estimate uses every site passing the temporal test and permits arbitrary subsets of them. Its absolute sum is over the single combined bank and comparator field.

## The residual aligned sources all lie in long positive runs

In the last \(2J\) times before \(m\), even the *whole* aligned source costs \(O_M(\sqrt J)\) by (1). To verify the bound, the true terminal energy and late speed give \(\|x_s\|=O(N)\) on \([b-3\sqrt T,b]\). The cold mean satisfies \(\mu_s^2\le1+\|x_s\|\|\delta_s\|=O(1)\) there. Its geometric forcing of the mark and its kernel-column value gives \(|\gamma_s|+|\xi_s|=O(1)\) on \([b-2\sqrt T,b]\), where \(h_s=\gamma_s p_0+\xi_s q_0\). Thus \(\sum_i[x_s(i)]_+[h_s(i)]_+=O(1)\) per such time by the flat bound. The final strip lies in that interval. The earlier aligned-source estimate already pays \(s<L\) and the shallow-state and small-column cuts at \(\rho=(\sqrt T G^2)^{-1}\).

Let \(\mathcal A_{\rm per}\) be the actual site-times satisfying \(L\le s<m-2J\), \(i\ne0\), \(\sqrt n x_s(i)>\rho\), \(\sqrt n q_0(i)>\rho\), and \(x_{s+d}(i)>0\) for **every** integer \(|d|\le J\). Combining the absolute estimates yields
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+
 \tfrac12\sum_{(s,i)\in\mathcal A_{\rm per}}k_s(i)\frac{4x_s(i)h_s(i)}{x_s(i)+h_s(i)}+O_M(1+N/G).                   \tag{5}
\]
All thresholds act on the tested source after the adjoint has been computed from the full fitted slope. The warm price includes every original row, and the original receiver remains excluded from the source in \(a_0<s<m\). This eliminates cold returns to zero and changes of sign within a growing two-sided window, including densely occupied site sets. The remaining first-gate requirement is the signed upper bound on the persistent source in (5) against \(\Theta+V-e_J[\tau]\).

## Finite replay

On the enlarged \(p=181\), \(m=18\) physical fixture, use illustrative cuts \(L=2\) and \(J=1\) to exercise both time boundaries. The 1024-bit Arb replay checks (3) on all ten relevant positive cold heights and checks the exact joint source partition. Four aligned source site-times survive the old cuts and are removed by the two-sided sign test. Their signed and absolute works are \(-0.00045381275634\) and \(0.00045381275634\). The finite weighted bound in (1) on those sites is \(0.00046184077410\). There are 538 persistent aligned site-times, with signed work \(+0.02906084279154\). The exact partition restores the combined pairing \(+0.03916960947735\) with an equality residual enclosing zero of absolute size below \(10^{-50}\). [Replay script](round-295-joint-cold-persistent-source-check.py)
