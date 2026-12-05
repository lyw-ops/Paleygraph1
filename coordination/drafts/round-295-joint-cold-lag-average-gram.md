# A late-lag average gives a smaller common negative Gram cutoff

Use the genuine R294 decision class, original cold and warm zero starts, original receiver and complete price. Let \(a=a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(q=\lfloor a/G\rfloor\), and \(\ell=b-a\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer \(M\)-limit. This is an exploratory refinement of the common large-lag negative Gram. [Original signed decision](../../research/gpt-independent-audit-294.md) · [Common lag Gram and original price identity](round-295-joint-cold-lag-sign-gram.md)

Keep the original bounded negative probe \(h_-=\xi_c+g_-\), the original spatial term \(e_J[\tau]\), and \(P_M^*=\Theta+V-\langle A_a,l_B\rangle+\langle A_b,l_D\rangle\). In particular both original lag windows still define the probe and all its coefficients. Write \(u_s=x_{s+\ell}-x_s\) for the genuine cold large-lag difference and \(v_s=u_{s+1}-u_s\). The established endpoint form of the tested sum is
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-P_M^*-\langle h_-,u_a\rangle+O_M(1+N/\sqrt G).            \tag{1}
\]

## Select a true physical lag using only its energy loss

Use the original late block \(B_h=[\lceil3q/4\rceil,q]\cap\mathbb Z\) and let \(I_h=[a-q,a-\lceil3q/4\rceil]\cap\mathbb Z\) be its start times. Write \(s_0,s_1\) for its ends. The actual midpoint rule gives
\[
 \|u_s\|^2-\|u_{s+1}\|^2=\|v_s\|^2+
    \tfrac12(\|u_s\|^2-\|K(\phi^0(x_{s+\ell})-\phi^0(x_s))\|^2)
 \ge\|v_s\|^2 .                                                       \tag{2}
\]
This uses only that the cold activation and \(K\) are contractions on differences. Thus \(\mathcal E_s=-\langle u_s,v_s\rangle\ge0\) and \(\mathcal E_s\le\|u_s\|^2-\|u_{s+1}\|^2\). For every \(s\in[s_0,s_1+1]\), the two states differ from \(x_a,x_b\) by \(O(\sqrt q)\) in norm, by the zero-start lag inequality. Both endpoint norms are \(O(N)\), so \(\|u_s\|=O(N)\) and \(\|u_{s_0}-u_{s_1+1}\|=O(\sqrt q)\). Summing (2) bounds \(\sum_{I_h}\mathcal E_s\) by \(O(N\sqrt q)\). Choose \(s_*\in I_h\) minimizing \(\mathcal E_s\), using the shorter physical lag from the early endpoint in a tie. Since \(|I_h|\asymp q\),
\[
 \mathcal E_{s_*}\ll N/\sqrt q=O(\sqrt G),\qquad
 \|u_{s_*}-u_a\|=O(\sqrt q).                                          \tag{3}
\]
Neither the choice nor the length of this block uses the sign of the tested work. The original receiver and probe are frozen throughout. Replacing \(u_a\) by \(u_{s_*}\) in (1) costs another \(O_M(N/\sqrt G)\).

## A smaller Gram window with the receiver on its negative side

Let \(D_*\) be the same-floor true cold secant of \(x_{s_*},x_{s_*+\ell}\). Its hard positive mask \(R_*^+\) is the indicator of positive slope, with the negative choice on ties. The exact calculation of the common lag Gram gives
\[
 \|R_*^-Q_+^0 u_{s_*}\|^2+\|R_*^+Q_-^0 u_{s_*}\|^2\le2\mathcal E_{s_*},
 \qquad R_*^-=I-R_*^+ .                                                \tag{4}
\]
Here \(Q_\pm^0\) are the positive and negative Fourier projections on the genuine centered space. To ensure the actual receiver \(S\) is on the negative side, take \(R\) to be the indicator of \(R_*^+\setminus S\). On the negative Fourier space set \(G_*^-=Q_-^0 RQ_-^0\) and \(u_-^*=Q_-^0 u_{s_*}\). Removing rows from a nonnegative Gram can only decrease its energy, so
\[
 \langle u_-^*,G_*^-u_-^*\rangle=\|Ru_-^*\|^2\ll\sqrt G .             \tag{5}
\]
Set \(\kappa_*=G^{3/2}/N^2=T^{-1/2}G^{3/2}\). Let \(J_*\) be the spectral projection of \(G_*^-\) to \([0,\kappa_*]\), or take the smooth \(\kappa_*(G_*^-+\kappa_*I)^{-1}\). Equation (5) gives \(\|(I-J_*)u_-^*\|\ll N/\sqrt G\). Hence the whole first gate is equivalent to testing
\[
 \boxed{\displaystyle e_J[\tau]-P_M^*-\langle J_*h_-,u_-^*\rangle}       \tag{6}
\]
at the original normalized scale, with two-sided error \(O_M(1+N/\sqrt G)\). Both the spectral radius and the state in (6) use one genuine pair from the original late lag block. The Gram retains its zero atom at this step. There is no endpoint-pivot update.

## The unchanged receiver price and persistent zero modes

The complete price can be kept literally as in (6). One may also use the exact cold comparator \(j^\Delta_i=v_i(\theta+\beta_i)/[-u_a(i)]\) on the original \(S\), zero elsewhere, so \(0\le j^\Delta_i\le v_i\) and \(\langle j^\Delta,u_a\rangle=-(\Theta+V)\). The shifted state changes this comparison by \(O(\sqrt q)\). To control the positive Fourier part, let \(E=S\cap R_*^+\) be the rows whose hard sign was altered. The true later state is nonpositive on \(S\), since \(s_*+\ell\in(a,b)\). On \(E\) the early height therefore exceeds the magnitude of the shifted late negative state. The original hinge gives, at each such row,
\[
 H v_i\le |x_{s_*}(i)-x_a(i)|+|x_{s_*+\ell}(i)-x_b(i)|.
\]
Consequently \(\|v\mathbf1_E\|\le O(\sqrt q/H)=O_\varepsilon(G^{-1/2})\). On \(S\setminus E\), use (4) and (3) to bound the positive-sector pairing with \(j^\Delta\) by \(O(G^{1/4})\). On \(E\), its bound is \(O_\varepsilon(N/\sqrt G)\) by the small receiver norm there. The negative pairing goes through the same \(J_*\) by (5). Thus the matched version of (6), with its single warm debit already in the test, is
\[
 e_J[\tau]+\langle A_a,l_B\rangle-\langle A_b,l_D\rangle-
 \langle J_*(h_--Q_-^0j^\Delta),u_-^*\rangle .
\]

Let \(Z\) be the off-mark sites outside \(R\) where the actual cold orbit is nonpositive for every \(a<s<b\). It contains \(S\). A negative Fourier vector supported in \(Z\) is in \(\ker G_*^-\). The projection of \(u_a\) onto this subspace has norm at most \(\|\delta_a\|\) by the exact cold occupation identity and the absence of positive visits after \(a\) in this interval. By (3), the projection of \(u_-^*\) has norm \(O(\sqrt q+\|\delta_a\|)\). This particular zero subspace may therefore be subtracted from \(J_*\) at the same subscale cost. [Exact persistent-negative occupation calculation](round-295-joint-cold-lag-sign-gram.md)

The required signed upper bound for (6), or its matched form, is still open. The new cutoff uses lag dissipation to make the retained Gram interval smaller on the full qualifying family, with the original price evaluated once.

## Finite replay

On the enlarged \(p=181\) fixture with \(a=2,b=20,q=2\), the original late block has the single start \(s=0\). Its dissipation is \(1.7748350732\). An illustrative two-pair block with starts \(0,1\) also uses the genuine cold states and selects \(s=1\) with dissipation \(0.48955341647\). With smooth radius \(1/16\), the selected negative Gram energy is \(0.17824617963\), and the filtered full-price test before the common spatial term is \(-0.28194509819\). The signed shift and filter restorations are respectively \(+0.00242914237\) and \(+0.02229834242\), recovering \(-0.25721761340\). Neither finite selection needs a receiver sign override. The 1024-bit Arb replay verifies the dissipation telescope, selected secant, Gram inequality and the two exact signed price transfers. Equality residuals enclose zero with absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-lag-average-gram-check.py)
