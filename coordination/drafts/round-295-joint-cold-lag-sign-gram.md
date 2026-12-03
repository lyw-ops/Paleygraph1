# One sign Gram for the joint large-lag difference

Use the genuine R294 decision family, the two original zero starts, original receiver, both lag windows and complete price. Write \(a=a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\) and \(G=\log(2+T)\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer \(M\)-limit. This calculation gives a rank-free alternative for the entire signed comparison and awaits independent review. [Original gate](../../research/gpt-independent-audit-294.md) · [Two actual cold endpoints](round-295-joint-cold-negative-gram-budget.md)

## Restore the exact price before taking the lag difference

Keep \(h_-=\xi_c+g_-\), the full complementary and retained bank negative-sector probe evaluated on their original operands. Write \(A_j=(\phi^0(x_j)-x_j)/2\), \(C_j=(\phi^0(x_j)+x_j)/2\) and \(N_j\) for the original strict negative endpoint mask. The previously proved endpoint move gives the signed sum of \(\langle h_-,x_a-x_b\rangle\), \(\langle -N_a l_B,x_a\rangle\), and \(\langle N_b l_D,x_b\rangle\) before the warm debit and spatial Gram. Its total error is \(O_M(1+N/\sqrt G)\), including the held-over actual mark response and both original lag moves. Here \(l_B,l_D\) are exactly the original clipped-prefix and signed deep price probes.

At \(j=a,b\), write \(A_j=-N_jx_j+\alpha_j e_0\), \(0\le\alpha_j\le1\). The two price probe pairings are precisely \(\langle A_a,l_B\rangle-\langle A_b,l_D\rangle-D_{\rm end}\), with \(D_{\rm end}=\alpha_a l_B(0)-\alpha_b l_D(0)=O_M(1)\). Thus with \(u=x_b-x_a\) and the original complete price \(P_M^*=\Theta+V-\langle A_a,l_B\rangle+\langle A_b,l_D\rangle\),
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-P_M^*-\langle h_-,u\rangle+O_M(1+N/\sqrt G).           \tag{1}
\]
In (1) all components of the price are collected once. In particular there is no need to filter the price endpoint rows by separate endpoint operators. [Original endpoint price identity](../../research/gpt-signed-receiver-defect-289.md)

## An exact same-orbit secant controls both sign Grams

Let \(\delta_j=x_{j+1}-x_j\) and \(v_\delta=\delta_b-\delta_a\). Let \(D\) be the real diagonal cold secant between \(x_a\) and \(x_b\) for the same activation \(\phi^0\), with a derivative or any compatible slope at an equal input. In particular \(|D_{ii}|\le1\) and \(D u=\phi^0(x_b)-\phi^0(x_a)\) exactly, including the soft mark. Subtraction of the genuine cold steps gives
\[
 2v_\delta=KDu-u .                                                     \tag{2}
\]
Work on the centered space \(\mathcal H_0=\mathbf1^\perp\), where \(K^2=I\), with \(Q_\pm^0=(I\pm K)/2\) there. Write \(P_0\) for the centered projection, \(C_0=P_0DP_0|_{\mathcal H_0}\) and \(H_0=K-C_0\). Thus \(H_0u=-2Kv_\delta\). Let \(G^D_+=Q_+^0(I-D)Q_+^0/2\) and \(G^D_-=Q_-^0(I+D)Q_-^0/2\). The first of these measures the positive Fourier sector on the negative part of the slope and the second the negative sector on the positive part. Both are positive semidefinite. Their sum multiplied by four is \(2I-KC_0-C_0K\) on the centered space. This yields the exact energy identity, with \(u_\pm=Q^0_\pm u\),
\[
 \langle u_+,G^D_+u_+\rangle+\langle u_-,G^D_-u_-\rangle
    =\tfrac12\langle Ku,H_0u\rangle=-\langle u,v_\delta\rangle.          \tag{3}
\]
The right side is nonnegative and \(O(T^{1/8})\): \(\|u\|=O(N)\) by the early zero-start and terminal energy bounds, and \(\|v_\delta\|=O(T^{-1/8})\) by the actual speeds at \(a,b\). Equivalently, \(-2\langle u,v_\delta\rangle\) is the one-step loss in squared norm of this lag vector plus \(\|v_\delta\|^2\).

Use a hard sign mask \(R^+\) where \(D_{ii}>0\) and \(R^-=I-R^+\), assigning zero-slope ties to minus. On equal zero bulk inputs assign the secant slope \(-1\). On the bulk the hard sign is the sign of the endpoint with larger absolute height, with a negative choice on opposite ties. The original hinge implies \(-x_b(i)>|x_a(i)|\) for every \(i\in S\), so \(S\subset R^-\) exactly. With \(G_+=Q_+^0R^-Q_+^0\) and \(G_-=Q_-^0R^+Q_-^0\), the scalar inequalities \(R^-\preceq I-D\) and \(R^+\preceq I+D\) give
\[
 \|R^-u_+\|^2+\|R^+u_-\|^2\le-2\langle u,v_\delta\rangle=O(T^{1/8}).  \tag{4}
\]
Thus the original receiver lies entirely on the negative side of the common sign mask, and any wrong-sector state mass in the two matched masks has norm \(O(T^{1/16})\).

## Cut the single negative Gram without a separate endpoint correction

Put \(\kappa=T^{-3/8}G^2\), and let \(J_-=\mathbf1_{[0,\kappa]}(G_-)\) on the negative Fourier sector. By (4), \(\|(I-J_-)u_-\|^2\le O(T^{1/8}/\kappa)\), hence the cost in the actual pairing with \(\|h_-\|=O_M(1)\) is \(O_M(N/G)\). The same holds for the smooth choice \(J_-=\kappa(G_-+\kappa I)^{-1}\), using \(\lambda/(\lambda+\kappa)\le\sqrt\lambda/(2\sqrt\kappa)\). In both cases the zero atom is retained. Combining with (1) gives
\[
 \boxed{\displaystyle S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-P_M^*-\langle J_-h_-,u_-\rangle+O_M(1+N/\sqrt G).}              \tag{5}
\]
The test in (5) uses a single sign Gram in the centered negative Fourier space, with no endpoint-pivot term. The constraint comes from comparing two times on the actual cold orbit in one step. It does not require either endpoint probe to be proportional to a root or to a low-rank response.

There is an equivalent placement of the warm part of the price into this same Gram test. On \(S\), \(-u_i=-x_b(i)+x_a(i)\ge H v_i+\theta+\beta_i>0\). Set \(j_i^\Delta=v_i(\theta+\beta_i)/(-u_i)\) there and zero off \(S\). Then \(0\le j_i^\Delta\le v_i\) and \(\langle j^\Delta,u\rangle=-(\Theta+V)\) exactly. By (4), \(\langle Q_+^0 j^\Delta,u_+\rangle=O(T^{1/16})\) since \(j^\Delta\) is supported in \(R^-\). Its remaining negative pairing may be passed through the same \(J_-\) at \(O(N/G)\) cost. Thus the leading expression in (5) can equivalently be written as
\[
 e_J[\tau]+\langle A_a,l_B\rangle-\langle A_b,l_D\rangle
   -\langle J_-(h_--Q_-^0 j^\Delta),u_-\rangle.                         \tag{6}
\]
Both forms use the original price exactly once prior to subscale changes. The unresolved comparison is the signed low-Gram pairing in (5) against the full \(P_M^*-e_J[\tau]\). This reduction supplies no bound of that sign.

## Pay the exact zero modes supported on persistent negative sites

Let \(Z\) be the off-mark sites of \(R^-\) at which \(x_s(i)\le0\) for all \(a<s<b\). The original cold empty-visit property gives \(S\subset Z\). Let \(\mathcal U_Z\) be the negative Fourier vectors supported on \(Z\). This is a subspace of \(\ker G_-\), since \(R^+\) vanishes there. The exact cold occupation identity \(Q_-^0\delta_s=-Q_-^0 C_s\) gives, for \(v\in\mathcal U_Z\),
\[
 \langle v,u_-\rangle=-\sum_{s=a}^{b-1}\langle v,C_s\rangle=-\langle v,C_a\rangle.
\]
Since \([x_{a+1}]_+=0\) on \(Z\), \(\|\mathbf1_Z C_a\|\le\|\delta_a\|\). Hence \(\|P_{\mathcal U_Z}u_-\|\le\|\delta_a\|=O(T^{-1/8})\). Both the hard and smooth \(J_-\) equal the identity on \(\mathcal U_Z\). One may replace \(J_-\) by \(J_--P_{\mathcal U_Z}\) in (5) or (6) at \(O_M(T^{-1/8})\) signed absolute cost. This pays any exact zero mode confined to the persistently nonpositive region. Other zero modes still enter the original signed comparison.

## Finite replay

On the existing enlarged \(p=181\) fixture, with \(a=2\), \(b=20\), the two original receiver sites belong to the 40 persistent negative coordinates of the common hard mask. The complete price is \(0.2894553071714\). The exact lag energy in (3) is \(0.1896274313076\), and the hard sign mismatch energy in (4) is \(0.1821019228485\). The unfiltered signed test before adding the common spatial term is \(-0.2572176133960\). The illustrative smooth cutoff \(\kappa=1/16\) produces \(-0.2622141118224\), with signed tail \(+0.0049964984264\). The alternate matched comparator returns the same test on restoring the signed positive-sector and filtered receiver differences. The 1024-bit Arb replay checks the cold secant, Gram energy, full price, exact occupation identity and filter transfers, with equality residuals enclosing zero and absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-lag-sign-gram-check.py)
