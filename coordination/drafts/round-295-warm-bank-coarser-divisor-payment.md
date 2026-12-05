# A good coarser divisor can pay a finer exact order

Use the genuine R294 decision family, both zero starts, original bank orders \(\mathscr D_\sharp\), fixed receiver, actual probe \(g_-=\sum_eP_e^-h_e\), spatial Gram and complete pooled price. The two means \(F_a,F_m\) average the nonnegative warm negative activation over the actual early and late windows of length \(d_0=\lceil\sqrt T/G^2\rceil\) ending just before \(a,m\). Here \(N=T^{1/4}\), \(G=\log(2+T)\) and \(j_*={\bf1}/\sqrt n\). Take qualifying primes at fixed sufficiently large \(M\) before the outer limit. The empty bank requires no estimate. This independent draft awaits review. [Original first gate](../../research/gpt-independent-audit-294.md) · [Warm endpoint means and their sector estimates](round-295-warm-bank-heavy-source-classes.md)

## Compare fine and coarse class masses before spectral projection

For each divisor \(u\) of \(n\), let \(\mathcal A_u\) average on its actual residue classes. For every \(d\mid e\) and every \(F\ge0\),
\[
 \|\mathcal A_e F\|^2=\frac en\sum_{c\bmod e}F(c)^2
 \le\frac en\sum_{j\bmod d}\left(\sum_{c\equiv j\ (d)}F(c)\right)^2
 =\frac ed\|\mathcal A_d F\|^2 .                                       \tag{1}
\]
Here \(F(c)\) is the physical sum over the fine class. All cross products in the middle expression are nonnegative. Apply the inequality separately to the two nonnegative warm means. It permits a certificate on a **proper divisor** to bound the finer exact-order projection, since \(P_e^-\) is a subprojection of \(\mathcal A_e\).

Use the original reviewed R288 coarser-grid invariant \(\Gamma_d=( (d-1)L_d-k_0)/(1+k_0+L_d)\) for \(d\ge2\), with the original diagonal \(k_0\) and negative off-diagonal bound \(L_d\). Its nonnegative-vector estimate is
\[
 \|Q_-^0\mathcal A_dF\|^2\le
 \rho_d\|Q_+^0\mathcal A_dF\|^2+\Gamma_d(j_*^*F)^2,
 \qquad \rho_d=\frac{1-k_0-L_d}{1+k_0+L_d} .                              \tag{2}
\]
In fact \(1+\rho_d=2/(1+k_0+L_d)\le2(1+\Gamma_d)\), since \(1+\Gamma_d=(1+dL_d)/(1+k_0+L_d)\). Adding the constant and positive sectors gives the uniform bound
\[
 \|\mathcal A_d F\|^2\le(1+\Gamma_d)\big[(j_*^*F)^2+2\|Q_+^0F\|^2\big].       \tag{3}
\]
Set \(\Gamma_1=0\) for use in (3) with the constant projection. The bound uses the actual full coarser grid in (2), while the bank still uses its original negative exact orders. [Reviewed coarser-grid certificate](../../research/gpt-independent-audit-288.md)

## Pay sets of orders using a coarser divisor at each order

Define the actual quantity
\[
 \gamma_e=\min_{d\mid e}\frac ed(1+\Gamma_d).
\]
The warm bounds are \((j_*^*F_a)^2=O(G)\), \(\|Q_+^0F_a\|=O(G/N)\), \(j_*^*F_m=O(1)\), and \(\|Q_+^0F_m\|=O(1/N)\). The last bound is the actual terminal speed averaged in the late window. Combining (1)–(3) gives
\[
 \|P_e^- F_a\|^2\ll G\gamma_e,
 \qquad
 \|P_e^- F_m\|^2\ll \gamma_e .                                          \tag{4}
\]
Thus the original signed bank contribution from any orders \(\mathcal O_a\) on the early endpoint costs \(O_M((G\sum_{e\in\mathcal O_a}\gamma_e)^{1/2})\), and one from \(\mathcal O_m\) on the late endpoint costs \(O_M((\sum_{e\in\mathcal O_m}\gamma_e)^{1/2})\). This uses the aggregate bound \(\sum_e\|P_e^-h_e\|^2=O_M(1)\). The two deletion sets can be chosen separately. Formula (4) is a direct absolute estimate on these specific terms of the signed bank, before its comparison with the unchanged pooled price.

For example, call \(d\ge2\) good in the original sense \((1+\Gamma_d)d(n)^2G^4\le\sqrt T\), where \(d(n)\) is the divisor count. Among the surviving bank orders, remove on both endpoint sides all those having a good divisor \(d\mid e\) with \(e/d\le d(n)G\). For each such order \(\gamma_e\le N^2/(d(n)G^3)\). Since there are at most \(d(n)\) exact orders, their total cost is \(O_M(N/G)\) by (4). In particular this applies to a surviving even order whose half is good. The original R288 deletion was based on an order **dividing** a good grid. The reverse divisibility condition here follows from (1). Which actual residual orders satisfy this condition along a cofinal family remains open.

## A separate arithmetic constraint on opposite class pairs

For every surviving even order \(e\ge4\), put \(d=e/2\) and let \(P_d\) be the number of positive nonconstant symbols on the genuine subgroup of size \(d\). First, on any even subgroup of size \(u\), pair \(x,-x\). For pairs other than \(\{1,-1\}\), if both signs \(\chi(1-x),\chi(1+x)\) are negative, their unique square \(x^2\) has positive sign by \(1-x^2=(1-x)(1+x)\). There are \(u/2-1\) eligible pairs and at most \(P_u\) pairs containing a positive sign, so \(P_u\ge u/4-1/2\). This applies to \(d\) when \(4\mid e\).

When \(e=2d\) with \(d\) odd, the exact-order \(e\) elements lie in the coset \(-H_d\) of the subgroup \(H_d\). For \(x\in H_d\setminus\{1\}\), the sign at \(-x\) is negative exactly when the signs at \(x\) and \(x^2\) differ. Squaring permutes \(H_d\). There are therefore at most \(2P_d\) such negative exact-order elements, since each sign mismatch uses one of the positive signs. In the genuine residual bank the number of negative exact-order elements is at least \(M_e^->\sqrt T/(d(n)G^4)\). In both cases we obtain \(P_d\ge T^{1/2-o(1)}\) on this even bank for large qualifying primes.

At any positive frequency of order dividing \(d\), all physical terms of \(F_r\) in one residue class modulo \(d\) have the same phase. The reverse triangle inequality shows that its Fourier coefficient in unitary normalization has modulus at least \([2F_r(c\bmod d)/\sqrt n-j_*^*F_r]_+\). Sum the squared bound over the \(P_d\) positive frequencies and use the true warm positive-sector norm. This yields, for every such even order and every opposite pair of classes on its fine grid,
\[
 \boxed{\quad
 \left[\frac{2(F_r(C)+F_r(C+e/2))}{\sqrt n}-j_*^*F_r\right]_+
 \ll T^{-1/2+o(1)},\qquad r=a,m .\quad}                                  \tag{5}
\]
Thus neither original warm mean can place an amount substantially above half its first mass in a single opposite class pair of a surviving even order. This constraint holds without a coarser good-grid hypothesis. The negative projections of dispersed class profiles and the full first-gate comparison against \(L-e_J[\tau_{\rm bank}]-\sum_{s<b}w_s\) remain open. [Original negative multiplicity cutoff](../../research/gpt-independent-audit-289.md) · [Original two-sign bank and price](../../research/gpt-warm-class-signed-mixing-294.md)

## Finite replay

On the genuine \(p=181\) warm orbit, the 1024-bit Arb replay checks 108 coarser-to-finer comparisons on the original two illustrative warm means, including the R288 before-and-after sector inequalities and the opposite-pair mass bound. A separate finite arithmetic example at \(p=3529\) uses the exact primitive root 17. Order 36 has eight negative exact-order frequencies and direct factor \(1+\Gamma_{36}=7.66137144768604\), enclosed by Arb. Its order-18 grid is all positive away from the constant and has \(\Gamma_{18}=0\) exactly, so (1) gives factor 2 for order 36. This illustrates a strict gain on genuine symbols outside the prescribed growing-prime bank size at that prime. [Replay script](round-295-warm-bank-coarser-divisor-payment-check.py)
