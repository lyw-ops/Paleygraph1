# Compensated prefix replacement across the strict cutoff

An earlier true prefix can replace \(A_{a_0}\) in the physical sender throughout both original lag windows if the same deep contribution is transported in the complete row price. The estimate holds when the water level is zero or crosses the strict cutoff. The deep part of the full projected sender is small on this change by the rank of the original Fourier bank. This local derivation awaits independent review. [Prefix projection estimate](round-296-water-level-prefix-stability.md) · [Original physical sender and prices](../../research/gpt-physical-sender-squared-receiver-mass-296.md)

## Fix the original receiver and estimate the deep coefficients

Use the genuine qualifying family at sufficiently large fixed \(M\), with \(N=T^{1/4}\), \(G=\log(2+T)\), \(P=A_{a_0}\), \(U=A_b-P\), and \(q_0=M^{-3}/T\). Keep the terminal split \(A_b=u_0+u_1+u_2\), the original kept indicator \(I\) of \(E\), the receiver \(S\), its \(g,H,v\), and all original occupation and timing data. For \(P'\ge0\), assume \(\|P'-P\|\le\rho N\), \(0\le\rho\le1\). Recompute \(B',F',\lambda',m'_0\) with the original water budget and put \(Y'=-K(Im'_0(A_b-P'))\). Use \(Y=-K(Im_0U)\) for the original.

On the deep set \(D_2=\{u_2>0\}\) one has \(F=-\min(P,\lambda)\). Thus the scalar multiplier at a deep row is
\[
 m(x,\lambda)=\mathbf1_{\min(x,\lambda)>q_0}\min(1,\lambda/x)
\]
with value zero at \(x=0\). For \(r=\max(x,x')>4q_0\) it satisfies
\[
 |m(x',\lambda')-m(x,\lambda)|
 \le \frac{2}{r}(|x'-x|+|\lambda'-\lambda|+q_0).                        \tag{1}
\]
If \(\min(x,x')\le r/2\), the difference is at most one and the first term pays it. Otherwise \(x,x'>q_0\), and the multipliers are \(\min(1,\bar\lambda/x)\) with \(\bar\lambda=\lambda\mathbf1_{\lambda>q_0}\), and likewise for the trial input. At fixed \(\bar\lambda\) the difference from changing the denominator is at most \(|x-x'|/r\), by considering whether either ratio is saturated at one. At fixed denominator the change is at most \(2|\bar\lambda-\bar\lambda'|/r\), and \(|\bar\lambda-\bar\lambda'|\le|\lambda-\lambda'|+q_0\). The last term in (1) pays a crossing of the water level itself through the strict threshold.

Choose fixed \(d>0\) small in the physical constants, and put
\[
 Q=\{j\in D_2:\max(P_j,P'_j)\le d/\sqrt T\},\qquad
 s=\mathbf1_Q(m'_0-m_0).
\]
Choose \(d\) so that \(d/\sqrt T<t_1/2\) and \(d/\sqrt T<T^{-3/2}/\theta^2\) eventually. These bounds follow from \(t_1\asymp_{\eta,\varepsilon}T^{-1/2}\), using \(H\ge\varepsilon N\), and \(\theta\asymp_\eta T^{-1/2}\). Since \(|D_2|^{1/2}\ll_{\eta,\varepsilon}T^{3/4}\), (1) and the earlier level estimate \(|\lambda'-\lambda|\ll_\eta\rho/\sqrt T\) give
\[
 \|(m'_0-m_0)\mathbf1_{D_2\setminus Q}\|
       \ll_{\eta,\varepsilon}\sqrt T(\rho N+N^{-1}/M^3).
\]
Multiplying by \(u_2\le Mt_1\) on the moderate deep rows costs \(O_{\eta,\varepsilon,M}(\rho N+N^{-1})\). On \(u_2>Mt_1\), use \(\|u_2\mathbf1_{u_2>Mt_1}\|_1\le\|A_b\|^2/(Mt_1)\). Its field on \(S\) costs \(O_\eta(N/M)\) by flatness and \(\theta\sqrt{|S|}\le\|x_b\|\).

The exact source difference is
\[
 Im'_0(A_b-P')-Im_0U
     =I(\Delta F-\Delta F_{\rm lo}+\Delta m_0(u_0+u_2)),
\]
with the original and trial \(F_{\rm lo}=F\mathbf1_{|F|\le q_0}\). The projection bound gives \(\|\Delta F\|+\|\Delta B\|\ll\rho N\). By the original clipped-prefix estimate, \(\|F_{\rm lo}\|\le\|\min(|F|,q_0)\|\ll N/M\) in prime limsup. Lipschitz truncation gives the corresponding bound for \(F'_{\rm lo}\) with \(\rho N\) added. Since \(\|u_0\|\ll N/G\), all terms except the contribution \(K(Isu_2)\) have total receiver counting-norm cost
\[
 O_\eta(N/M)+O_{\eta,\varepsilon,M}(\rho N)+o_M(N).                      \tag{2}
\]
Here \(o_M(N)/N\to0\) at fixed \(M\). The constants are uniform for the stipulated prefix changes. [Original cutoff estimates](../../research/gpt-physical-sender-squared-receiver-mass-296.md) · [Water level continuity](round-296-water-level-prefix-stability.md)

## The original deep gates carry the remaining priced field

Use the exact original price
\[
 \pi_i=\theta+\beta_i-(KB)_i+[K((1-m_0J_i)u_2)]_i
\]
on \(S\). The indicator \(J_i\) is the union of the original timed deep gate and signed deep rectangle, with the strict \(q_0\) cutoff absorbed into \(m_0\). The timed gate uses \(W\le G^3|F|\) and \(|F|\le h_i^0=M^2T^{-3/2}/R_i^2\) for the original lower dyadic depth \(R_i\). The rectangle is open only for \(r_i\le M\theta\). Its donor conditions are the original pool, \(W>G^3|F|\), \(\gamma>1/G\), \(U>0\), \(0<u_2\le Mt_1\), and \(P\le M^3u_2/G^2\). [Original timed and rectangular prices](../../research/gpt-independent-audit-283.md) · [Equivalent indicator form](round-296-water-cutoff-shell.md)

Let \(J_i^\circ\) equal \(J_i\) together with \(Q\cap\{I=1,\ u_2\le Mt_1\}\) when \(r_i\le M\theta\), and equal \(J_i\) otherwise. On any newly admitted row, \(m_0\le1/G\). To prove this, suppose \(m_0>1/G\). Then \(\gamma>1/G\). Here \(U=u_2-P>0\) by \(P<t_1/2\), the original pool holds by \(I=1\), and \(|F|\le P\le d/\sqrt T<h_i^0\) since \(R_i\le r_i\le M\theta\). If \(W\le G^3|F|\), the timed gate already contains the row. Otherwise \(G^3\gamma P<W\le M^3 U\), which implies \(P<M^3U/G^2\le M^3u_2/G^2\). All the original rectangle conditions then hold. This proof also allows \(P=0\) or a zero water level, since \(m_0=0\) at those rows.

For the trial field use the companion charge
\[
 \pi_i'=\theta+\beta_i-(KB')_i+
             [K((1-(m_0+Is)J_i^\circ)u_2)]_i.                          \tag{3}
\]
The coefficient \(m_0+Is\) equals \(m'_0\) on \(I=1\) in \(Q\), and equals \(m_0\) elsewhere. All deep multipliers in (3) lie in \([0,1]\). The original water and deep budgets therefore give \(\pi_i'\ge\beta_i+\theta/4\). The original \(\beta_i\), hinge and receiver set determine both tests.

Subtracting \(Y-\pi\) from \(Y'-\pi'\) costs (2) and \(\mathbf1_S K\Delta B\), together with the two fields
\[
 [-K(Is(1-J_i^\circ)u_2)]_i,\qquad [K(m_0(J_i^\circ-J_i)u_2)]_i.
\]
The second has magnitude at most \(\theta/(2G)\) at each row by the newly admitted multiplier bound. For \(r_i\le M\theta\), the first can use only \(u_2>Mt_1\), with pointwise budget \(\theta/(2M)\). For \(r_i>M\theta\), its whole budget is \(\theta/2<r_i/(2M)\). Using the original bounds on \(\theta\sqrt{|S|}\) and \(\|\mathbf1_Sr\|\) yields
\[
 \boxed{\displaystyle
 \|\mathbf1_S[(Y'-\pi')-(Y-\pi)]\|
       \ll_\eta N/M+O_{\eta,\varepsilon,M}(\rho N)+o_M(N).}              \tag{4}
\]
This is a comparison back to the **original** priced decision. The trial charge transports exactly one shared deep coefficient. In particular (4) applies uniformly to \(P'=A_{a_0-j}\) at \(1\le j\le q=\lfloor a_0/G\rfloor\), or the mean on either original inclusive block, by \(\|A_{a_0-j}-A_{a_0}\|\le\sqrt{2j}\). Thus \(\rho=O(G^{-1/2})\) and the paid limit is \(O(N/M)\) after prime limsup. A row whose margin changes by at least \(\zeta g_i\) within either comparison contributes squared receiver weight bounded in total by the square of (4) divided by \(\zeta^2H^2\). The companion charge is specific to this transport.

The estimate also transfers to the actual paired lag displacements. At either floor take its true prefix factor \(P'=A^r_{a_0-j}\) in the water calculation with the original cold terminal split. The warm and cold factors differ by \(O(1)\) in counting norm at the indicated times, by the same-start floor loss and the Lipschitz negative factor. The true late negative factor \(A^r_{b-j}\) differs from \(A_b\) by \(O(1+j/N)\), using the true late speed, so replacing the terminal height by \(A^r_{b-j}\) in the trial sender costs \(O(1+N/G)\). For lags above the original short cut \(\lfloor T^{3/20}\rfloor\), the two positive factors in the lagged state difference differ on \(I\) by at most \(T^{-3/40}|U|\) from the original endpoint envelope. The omitted initial lags have relative mass \(O(T^{3/20}/q)=o(1)\) in the early block, and each source has norm \(O(N)\). Thus the true raw lagged differences with the trial prefix multipliers, averaged on either original inclusive block of either floor, obey (4) with the mean of their respective companion prices. This leaves the original early–late mixed comparison to be proved. [Same-start floor and lag comparison](../../research/gpt-independent-audit-283.md) · [Original endpoint envelope](../../research/gpt-independent-audit-295.md)

## The entire deep mask change in the full projection

On the full negative bank from R288, \(m_\Lambda=|\Lambda|\le T^{1/2+o(1)}\), and the spatial Fourier columns have modulus \(1/\sqrt n\). For any coefficient \(|b_j|\le1\) supported on \(D_2\), including the full deep mask change before endpoint trimming, the Fourier restriction bound gives
\[
 |\langle v,K(bP_\Lambda U)\rangle|
   \le\|\mathbf1_{D_2}P_\Lambda U\|
   \le\sqrt{\frac{|D_2|m_\Lambda}{n}}\,\|U\|
   \ll_{\eta,\varepsilon} N T^{-1/2+o(1)}.                              \tag{5}
\]
The same estimate holds for the original or trial endpoint displacement in this deep term. It is uniform on the exceptional primes and includes the strict-cutoff contribution \(s\), with the full projection kept. If the original projected multiplier \(a\) is used, replacing \(U\) by \(A_b-P'\) in the full projected term costs at most \(\rho N\) by contraction. The nondeep coefficient is then evaluated with its original mask. The original warm bank and signed Gram, and the signed first-gate inequality, remain to be controlled in the complete score. [Full R288 bank dimension](../../research/gpt-independent-audit-288.md)

The replay checks the coefficient inequality in rational arithmetic, the shallow-row price compensation including a weak original water multiplier, and the physical prefix replacement at \(p=389\). The genuine small fixture has empty \(D_2\), so the rational deep calculation supplies the nonzero cutoff and compensation control. [Replay script](round-296-compensated-prefix-across-strict-cutoff-check.py)
