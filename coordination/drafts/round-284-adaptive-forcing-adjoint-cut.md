# Adaptive adjoint amplitude cut for the compensated cold forcing

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Use the physical class, original \(O_h,O_h^{\rm bulk},J,D_f,w_J,R_J\), and all receiver charges in [R284 (2), (5), (7), (9)](../../research/gpt-signed-lag-two-shift-284.md). Keep its actual \(q=\lfloor a_0/G\rfloor\) and both lag blocks. The space projection on the forcing in this note leaves the original Schur receiver selector, donor mask \(a\) and full \(P_M^*\) fixed. Fix \(M\) before the qualifying-prime limit.

## Endpoint mass on any \(O(T/G^2)\) sites

For an arbitrary set \(B\) with \(|B|\ll_{\eta,\varepsilon}T/G^2\), the original critical orbit obeys
\[
 \|\mathbf1_B A_{a_0}\|\ll_{\eta,\varepsilon}N_T/\sqrt G,\qquad
 \sup_{0\le k\le q}\|\mathbf1_B A_{b-k}\|
       \ll_{\eta,\varepsilon}N_T/G,\qquad N_T=T^{1/4}.                 \tag{1}
\]
In particular \(B\) can be chosen from the realized early adjoint. To see the prefix bound, take \(m=\lfloor a_0/G^2\rfloor\), and let \(A'\) be the mean of \(A_t\) on \([a_0-m,a_0)\). By the same actual prefix estimates as in R284 (6), \(\|A'-A_{a_0}\|\ll\sqrt m\), \(\|A'\|\ll N_T\), \(j^*A'\ll G\) and \(\|Q_+A'\|\ll m^{-1/2}\). In particular \(\|A'\|_{4/3}\ll n^{1/4}T^{1/8}\sqrt G\). Put \(d=\mathbf1_B A'\). Test \(A'=-KA'+jj^*A'+2Q_+A'\) against \(d\). The genuine fourth-column inequality, Hölder and \(\|d\|_1\le\sqrt{|B|}\|d\|\) show, after dividing by \(\|d\|\) when nonzero,
\[
 \|d\|\ll T^{1/8}\sqrt G\,(1+p^{-1/8}\sqrt{|B|})
           +G\sqrt{|B|/n}+m^{-1/2}.
\]
Since \(n,p\asymp T^3\), the right side is \(O_{\eta,\varepsilon}(N_T/\sqrt G)\). The smoothing error is \(O(N_T/G)\). For \(A_{b-k}\) the same proof is direct without averaging, with \(j^*A_{b-k}=O(1)\), \(\|Q_+A_{b-k}\|=O(N_T^{-1})\) and the same bound \(O(N_T)\) on the full norm, uniformly in the late window. This gives the second part of (1).

By the exact time telescope and complementary component bounds in R284 (8), \(\|Q_- O_h-(\mathbb E_h A_{b-k}-A_{a_0})\|=O(1+T^{1/16})\). Hence
\[
 \|\mathbf1_B Q_- O_h\|\ll_{\eta,\varepsilon}N_T/\sqrt G .             \tag{2}
\]
This estimate is for a restriction of the **whole signed projection**. A raw deletion of selected columns of \(O_h\) need not have this cost.

## Pay the high adjoint values by enlarging the same projection

Since \(\|w_J\|\le\|D_f\|\ll_{\eta,\varepsilon}1\), take
\[
 B=\{i\notin J: |w_J(i)|>G/\sqrt T\},\qquad J'=J\cup B .
\]
Then \(|B|\ll_{\eta,\varepsilon}T/G^2\), and the large-\(W\) cutoff in R284 (5) and flatness still give \(\|I_{J'}^*(K+jj^*)I_{J'}\|<1/2\) eventually. Define \(w_{J'}=R_{J'}D_f\) by the same formula. By (2), R284 (8) on \(J\), and the inverse bound for the enlarged compression,
\[
 \|\Pi_{J'}Q_-O_h\|\le2\|\mathbf1_{J'}Q_-O_h\|
   \ll_{\eta,\varepsilon}T^{5/28}+N_T/\sqrt G.
\]
As \(R_{J'}I_{J'}=0\) and \(O_h=0\) on the original hinge \(S\), the exact compensated test gives
\[
 Y_{\rm rem}=\langle w_{J'},\,\mathbf1_{(J'\cup S)^c}O_h\rangle
       +o_{\eta,M,\varepsilon}(N_T).                                \tag{3}
\]
The other original terms come from the same temporal endpoint and arithmetic deletion errors as R284 (9). Comparison in (3) uses all of \(P_M^*\).

It matters that compensation for the new sparse set leaves the uniform cutoff of the **new** adjoint intact. The nested projection identity is
\[
 w_J-w_{J'}=R_J I_B\,(I_B^*R_J I_B)^{-1} I_B^*w_J .
\]
The inverse here is uniformly bounded by the compression bound for \(J'\), since \(I_B^*R_J I_B\) is the Schur complement after its \(J\)-block. For \(i\notin J'\) and \(b\in B\), \(i\ne b\), the exact kernel of \(R_J\) gives
\[
 |(R_J)_{ib}|
 \le |(Q_-)_{ib}|+
     \|(Q_-)_{i,J}\|\,\|G_J^{-1}\|\,\|(Q_-)_{J,b}\|
 \ll n^{-1/2}+|J|/n\ll n^{-1/2}.
\]
Consequently \(|(w_J-w_{J'})(i)|\ll_{\eta,\varepsilon}\sqrt{|B|/n}=O_{\eta,\varepsilon}(1/(TG))\) outside \(J'\). On \(J'\) the new adjoint is zero. Therefore
\[
 \|w_{J'}\|\ll_{\eta,\varepsilon}1,\qquad
 \|w_{J'}\|_\infty\ll_{\eta,\varepsilon}G/\sqrt T .                    \tag{4}
\]
The remaining forcing sites retain their original \(W\le B_p\) bound and lie outside the original hinge. In particular any further part of the occupation with total accumulated mass \(o(T^{3/4}/G)\) contributes \(o(N_T)\) in absolute value against this adjoint. A signed comparison on the remaining mass is open.

## Finite checks

An in-memory 1024-bit check used the exact R283 price and positive rows and the R284 physical time blocks on five archived allocations at \(p=53,97,181\). From the original one-column compression it added a reflected pair maximizing the old adjoint magnitude off the mark. The full joint Gram solve and nested two-column correction agreed at every site, including the zero entries on the enlarged forcing set. The scalar difference agreed with the compensation tested against the whole projected occupation. For example at \(p=97,M=2\), the old and new maximal adjoint magnitudes were about \(0.164624\) and \(0.117987\). The chosen pair and these magnitudes are finite controls of the nesting identity. The asymptotic cutoff uses the level \(G/\sqrt T\) and (1)–(4).
