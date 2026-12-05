# Stability at the clipped-prefix cutoff

Changing the strict \(|F|\) cutoff by a factor of two leaves one potentially leading deep field in the estimates for the physical sender. Its change in the complete price cancels that field up to a normalized \(O_\eta(M^{-1})\) error. With the original price used in the test, a finite set of geometric \(M\)'s pays cutoff uncertainty, including the full projected sender. This is a local derivation awaiting review. [Physical sender and price](../../research/gpt-physical-sender-squared-receiver-mass-296.md) · [Exterior mask envelope](round-296-exterior-donor-physical-envelope.md)

## A cutoff shell and the deep charge

Use the original genuine orbits, \(U=A_b-A_{a_0}\), \(N=T^{1/4}\), receiver \(S\), \(r_i=-x_b(i)\) on \(S\), \(g\), \(v=g/H\), and its original \(\pi_i\). At fixed sufficiently large \(M\), use the original middle set \(E\), pool \(\mathcal P\), water level \(\lambda\), clip \(B\), endpoint maximum gate, and \(t_0,t_1\). Write \(D=u_1-A_{a_0}\), \(F=D+B=\gamma D\) and \(m=\gamma\mathbf1_{|F|>q}\) with \(q=M^{-3}/T\). Here \(q\) denotes only the scalar \(|F|\) cutoff in this note. Write \(I\) for the indicator of the original kept portion of \(E\), so \(a_{\rm keep}=Im\) and \(a=\mathbf1_E m\). Denote the shell by
\[
 \mathcal B(q)=\{j:q/2<|F_j|\le2q\}.
\]
Replace \(m\) by any \(m'\) agreeing with \(m\) outside this shell and obeying \(0\le m'\le\gamma\). This includes an arbitrary factor-of-two cutoff choice at each site, with the water level held at \(\lambda\). Put \(d=m'-m\).

For a receiver with original dyadic lower depth \(R_i\), put \(h_i^0=M^2T^{-3/2}/R_i^2\). Let \(J_i(j)=1\) on either of the following disjoint donor sets and \(0\) otherwise:

1. \(W_j\le G^3|F_j|\) and \(|F_j|\le h_i^0\).
2. \(r_i\le M\theta\), \(W_j\le M^3|U_j|\), \(W_j>G^3|F_j|\), \(\gamma_j>1/G\), \(U_j>0\), \(0<u_2(j)\le Mt_1\), and \(A_{a_0}(j)\le M^3u_2(j)/G^2\).

In the original timed gate, taking \(\max(q,h_i^0)\) gives the same multiplier as \(h_i^0\) because \(m=0\) at \(|F|\le q\). The strict \(|F|>q\) gate inside the original rectangle is likewise absorbed by \(m\). Thus the exact original price is \(\pi_i=\beta_i+\theta-(KB)_i+[K((1-mJ_i)u_2)]_i\). Define the perturbed price by inserting \(m'\) in this expression, with \(\beta_i,\theta,B,J_i\) fixed. It equals the price with the perturbed strict cutoff when \(m'\) is made by such a cutoff. Its floor is \(\pi'_i\ge\beta_i+\theta/4\) by the original flatness budgets on \(B,u_2\). Put \(Y'=-K(Im'U)\), \(Y=-K(ImU)\). Then
\[
\begin{split}
 (Y'-\pi')_i-(Y-\pi)_i
 &=-[K(d(D+u_0))]_i+[K(d(1-I)U)]_i\\
 &\quad-[K(d(1-J_i)u_2)]_i.                                      \tag{1}
\end{split}
\]
The signs follow from \(\pi'_i-\pi_i=-[K(dJ_iu_2)]_i\) and \(U=D+u_0+u_2\). The expression holds for signed, site-dependent \(d\).

For the first term of (1), \(|dD|\le |F|\mathbf1_{\mathcal B(q)}\), whose norm is \(O_\eta(N/M)\) in prime limsup by the R275 clipped prefix and terminal bounds at \(2q\). Also \(\|u_0\|=O(N/G)\). In the second term, the low set costs \(O_\eta(N/M)\) by R280, the high set has \(\ell^1\) cost \(O(N^2/q_1)\) and thus image norm \(O_\eta(N/M)\) on \(S\), and the failed endpoint maximum within \(E\) costs \(O_M(T^{7/40})\) by R295. These are estimates for an arbitrary coefficient of modulus at most one on each deleted site.

For the last term, at \(r_i>M\theta\) use \(L_K\|u_2\|_1/\sqrt n\le\theta/2<r_i/(2M)\). At \(r_i\le M\theta\), the timed cutoff contains the whole shell eventually since \(h_i^0\ge T^{-3/2}/\theta^2\gg_\eta T^{-1/2}\). Thus failure of \(J_i\) on a deep shell donor requires \(W_j>G^3|F_j|\). Outside \(\mathcal P\), the corresponding summand is one common vector supported on the low set. On deep donors \(D=-A_{a_0}\) and \(|d u_2|\le |U|+|F|\), so this vector has norm \(O_\eta(N/M)\) in prime limsup. Inside \(\mathcal P\), terms with \(\gamma\le 1/G\) or \(u_2>Mt_1\) have entrywise image bounded by \(\theta/(2G)\) and \(\theta/(2M)\) respectively. Every other deep shell donor satisfies the rectangle: \(\gamma A_{a_0}=|F|\) and the two occupation inequalities imply \(A_{a_0}<M^3|U|/G^2\). For large \(p\) at fixed \(M\), this forces \(U=u_2-A_{a_0}>0\), and then \(A_{a_0}<M^3u_2/G^2\). These arguments bound (1) on all receivers, since \(\theta\sqrt{|S|}\le\|x_b\|\) and \(\|\mathbf1_S r\|\le\|x_b\|\). In particular,
\[
 \limsup_{p\ {\rm qual}}\frac{1}{N}\sup_{m'}
   \|\mathbf1_S[(Y'-\pi')-(Y-\pi)]\|\ll_\eta M^{-1}.                      \tag{2}
\]
[R275 clipped prefix](../../research/gpt-independent-audit-275.md) · [R280 low and high sets](../../research/gpt-independent-audit-280.md) · [R295 endpoint occupancy](../../research/gpt-independent-audit-295.md)

The same calculation isolates the potentially large part with \(\pi\) held at its original value. On the shell, a deep donor with \(\gamma>1/G\) has \(A_{a_0}\le2Gq\), whereas a deep donor with \(\gamma\le1/G\) has an image of its variation bounded by \(\theta/(2G)\). Since \(\|A_b\|\ge H\ge\varepsilon N\) and \(L_K\ge\sqrt{1-1/n}\), we have \(t_1\gg_{\eta,\varepsilon}T^{-1/2}\). The potentially leading field therefore comes from positive \(U=u_2-A_{a_0}\) on sites whose prefix height is at most \(2G/(M^3T)\). Equation (2) pays that field through the same deep coefficient in the price.

## Frozen price and the full spectral projection

For a single \(M\), set
\[
 d_M=\frac{\sum_{\mathcal B(q)}u_2}{\|u_2\|_1}
 \quad(\text{zero if }u_2=0),\qquad
 \ell_M=N^{-1}\sum_{\mathcal B(q)} |(Kv)_j (P_\Lambda U)_j|.
\]
An absolute bound before any price cancellation is
\[
\begin{split}
 N^{-1}\|\mathbf1_S(Y'-Y)\| &\ll_\eta M^{-1}+d_M+o_M(1),\\
 N^{-1}\|\mathbf1_S(\pi'-\pi)\| &\ll_\eta d_M,\\
 N^{-1}|\langle v,K(\mathbf1_E d\,P_\Lambda U)\rangle| &\le\ell_M .        \tag{3}
\end{split}
\]
The first bound uses \(dU=dD+du_0+du_2\) and \(|Id|\le1\) with flatness on the deep contributions. The second uses \(|dJ_i|\le1\) even though \(J_i\) differs across rows. The third is self-adjointness and absolute summation on the same shell. In that line the projector is the original full negative frequency bank, and the mask change uses \(E\) before the endpoint trimming. By the original uniform comparison of lagged displacement to \(U\) on \(E\), the first estimate also bounds the two changes in lag-mean images, using \(\mathbf1_E d\) separately on each lag block and adding \(o_M(N)\). [R283 lag comparison](../../research/gpt-independent-audit-283.md) · [Full negative bank](../../research/gpt-independent-audit-288.md)

Choose \(J\) geometric parameters \(M_k=2^k M_*\) for \(0\le k<J\), fixed before taking prime limits. The shells \((q_k/2,2q_k]\), \(q_k=M_k^{-3}/T\), are pairwise disjoint. The actual \(F,u_2,P_\Lambda,U,v\) do not depend on \(M_k\). Consequently \(\sum_k d_{M_k}\le1\) and \(\sum_k\ell_{M_k}\le N^{-1}\|U\|\) by contraction and Cauchy–Schwarz. At every such prime there is at least one \(k\) with \(d_{M_k}+\ell_{M_k}\ll 1/J\). For any cofinal family satisfying the fixed hypotheses for these finitely many parameters, one \(k\) works on a cofinal subfamily. This is an existence statement for the grid, with no uniform claim for a prescribed \(k\). The combined perturbation of the original physical field, complete row price, and scalar full-mask projection on that subfamily is \(O_\eta(N(M_*^{-1}+J^{-1}))\) in prime limsup. This procedure also admits exceptional primes, where the projected correction itself is retained. It provides no bound on the original Gram or signed warm-bank work.

For transfer of a finite margin with the original price frozen, let \(0<\delta<\delta+\xi<1\). If \(Y'_i\le\pi_i+(1-\delta-\xi)g_i\) but \(Y_i>\pi_i+(1-\delta)g_i\), then \(Y_i-Y'_i>\xi g_i\). The squared receiver weight of all such rows is at most \(\|\mathbf1_S(Y'-Y)\|^2/(\xi H)^2\). The same loss bound using (2) holds for the respective priced fields. A uniform receiver margin after paying this loss would advance the first gate. These controls keep the genuine full-price comparison and do not give that margin by themselves.

## Relative uncertainty in the water level

For original price and indicators \(E,I\) fixed, also allow a level \(\lambda'\in[(1-\rho)\lambda,(1+\rho)\lambda]\), \(0\le\rho\le1/4\). Use the resulting \(\gamma'\) and \(F'=\gamma'D\), and allow the cutoff \(q'_j\) at each site to lie in \([3q/4,5q/4]\). The water multiplier satisfies \(|\gamma'-\gamma|\le\rho\gamma\), by the explicit formula \(\min(1,\lambda/|D|)\) on \(D<0\). In particular
\[
 d=(\gamma'-\gamma)\mathbf1_{|F'|>q'}+
    \gamma(\mathbf1_{|F'|>q'}-\mathbf1_{|F|>q}),
\]
where the first summand has modulus at most \(\rho\) and the second is supported on \(\mathcal B(q)\). Indeed \(|F|\le q/2\) implies \(|F'|\le5q/8<3q/4\), and \(|F|>2q\) implies \(|F'|>3q/2>5q/4\). Counting contraction pays the first summand at \(O(\rho N)\) both for the receiver field and for the full masked projection against \(v\). The shell bounds in (3) pay the second. Thus the receiver field and the projected scalar with the original price fixed can both be tested at cost \(O_\eta(N(M_*^{-1}+J^{-1}+\rho))\) on the grid subfamily above. This estimate uses the original endpoint cuts and the original full projection. The compensated-price estimate (2) uses fixed \(\lambda\).

The previous donor envelope gives an independent way to bound the relative uncertainty. A bracket \(0<\lambda_-\le\lambda\le\lambda_+\le(1+\rho)\lambda_-\) implies \((1-\rho)\lambda\le\lambda'\le(1+\rho)\lambda\) for every level in that bracket. The \(p=389\) bracket computed from site \(11\) and the maximum excess satisfies the inequality for \(\rho=1/4\). A narrow relative bracket on a cofinal family needs a corresponding asymptotic water-level estimate.

## Verification

The replay checks the exact deep cancellation and a strict cutoff tie on rational cyclic data, including a whole plateau cut by a single common water level. It also checks the geometric shell budgets for the actual \(p=389\) orbit using the earlier finite receiver fixture, at 1024-bit Arb precision. The genuine finite fixture has \(u_2=0\). The rational control supplies the nonzero deep variation and does not stand for a qualifying orbit. [Replay script](round-296-water-cutoff-shell-check.py)
