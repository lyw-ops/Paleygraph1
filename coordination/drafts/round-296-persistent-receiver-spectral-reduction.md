# A spectral reduction on the persistent cold receiver

Use the genuine cold and warm zero starts with common unit mark, original receiver \(S\), and complete R287–R295 priced comparison. The prime limit is at each sufficiently large fixed \(M\). The true cold orbit is nonpositive on \(S\) at all interior clocks. This allows a single self-adjoint compression for the negative receiver depth and identifies the contribution of the original price after a spectral split on those rows. This awaits independent review. [Original qualifying family](../../research/gpt-independent-audit-287.md#the-score-to-which-every-transfer-returns) · [Full price and signed transfer](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## The cold receiver has one exact propagation matrix

Write \(l=a_0+1\), \(h=b-l\), \(R_s=-x_s|_S\), \(\Phi_s=\phi^0(x_s)|_{S^c}\), and \(\Omega_i=\sum_{l\le s<b}C_s^y(i)\) for the original warm occupation. Use the matrices on the indicated physical spaces
\[
 B=\tfrac12(I-K_{SS}),\qquad C=I-B,\qquad A=\tfrac12 K_{S,S^c}.
\]
At every \(l\le s\le b\) the cold activation on \(S\) is \(R_s\). At \(b\) this follows from the terminal hinge. Directly from the midpoint update,
\[
 R_{s+1}=B R_s-A\Phi_s,\qquad
 C R_b=(x_{b+1}-x_b)|_S-A\Phi_b .                                      \tag{1}
\]
The terminal equation only needs \(\phi^0(x_b)|_S=R_b\). The compression obeys \(0\le C\le I\), and \(K^2=I-\mathbf1\mathbf1^*/n\) gives the exact identity
\[
 AA^*=C(I-C)-\frac{\mathbf1_S\mathbf1_S^*}{4n}.                           \tag{2}
\]
Consequently a mode on \(S\) with \(C\)-eigenvalue 0 or 1 receives zero exterior input. This follows from (2) without an entrywise bound on \(K_{SS}\).

Let \(v=g/\|g\|\) with \(g\) the original hinge, and use counting coordinates on \(S\). Its exact priced displacement is
\[
 H=\langle v,R_b-R_l\rangle
   -\theta\|v\|_1-\langle v,\Omega\rangle
   +\langle v,R_l-|x_{a_0}||_S\rangle.                                   \tag{3}
\]
The last term has absolute value at most \(\|x_{a_0+1}-x_{a_0}\|\) by the Lipschitz property of the absolute value, since \(R_l=|x_l||_S\). All prices are at their original rows. This identity concerns the physical hinge. Its connection to the full signed first-gate score uses the existing R287–R295 transfer, with its clipped prefix, signed deep rectangle and slack. [Existing comparison with \(H\)](../../research/gpt-independent-audit-288.md#failures-overlap-and-model-obstructions)

## Separate retained prefix from stationary exterior forcing

Choose \(0\le u<w\le1\) and put \(v_L=\mathbf1_{[0,u]}(C)v\), \(v_H=\mathbf1_{[w,1]}(C)v\), \(v_I=v-v_L-v_H\). Iterating (1) gives the following exact middle contribution, with all exterior times and their signs:
\[
 \mathcal I=\langle (B^h-I)v_I,R_l\rangle
          -\sum_{t=0}^{h-1}\langle A^*B^t v_I,\Phi_{b-1-t}\rangle.
\]
The small eigenvalues need only the actual norm of the cold exterior activation in the residual bound
\[
 \begin{aligned}
 |\langle v_L,R_b-R_l\rangle|
 &\le |\langle (B^h-I)v_L,R_l\rangle|
       +\sum_{t=0}^{h-1}\|A^*B^t v_L\|\,\|\Phi_{b-1-t}\|\\
 &\le \|v_L\|\left(hu\,\|R_l\|+\sqrt u\sum_{l\le s<b}\|\Phi_s\|\right).
 \end{aligned}                                                         \tag{4}
\]
The first line is also an upper bound with its prefix term carrying the actual sign. For the second, use \(1-(1-\sigma)^h\le h\sigma\) on \([0,u]\) and (2). Thus the exactly uncoupled low modes, including a nonempty kernel of \(C\), repeat their original prefix.

On the high modes \(C^{-1}v_H\) denotes the inverse on \([w,1]\), extended by zero elsewhere. The terminal equation instead gives the signed stationary estimate
\[
 \mathcal S=-\langle A^*C^{-1}v_H,\Phi_b\rangle-\langle v_H,R_l\rangle,\qquad
 \left|\langle v_H,R_b-R_l\rangle-\mathcal S\right|
       \le \|C^{-1}v_H\|\,\|(x_{b+1}-x_b)|_S\|.                           \tag{5}
\]
The exterior weight in this term obeys
\[
 \|A^*C^{-1}v_H\|^2
    =\langle v_H,(C^{-1}-I)v_H\rangle
        -\frac{|\langle \mathbf1_S,C^{-1}v_H\rangle|^2}{4n}.               \tag{6}
\]
More generally \(\sum_{t\ge0}\|A^*B^t f\|^2\le\|f\|^2/2\) for any receiver probe \(f\). For \(0<\sigma\le1\) sum \(\sigma(1-\sigma)^{2t+1}\) over \(t\), obtaining \((1-\sigma)/(2-\sigma)\le1/2\), and use zero coupling when \(\sigma=0\). This estimate controls any finite portion of the middle term if only a squared temporal allowance for the actual exterior error is available. Equations (4)–(6) involve the cold receiver and its true exterior, independently of the clipped sender and either lag list.

For \(N=T^{1/4}\) and \(G=\log(2+T)\), use \(u=N^{-28/3}/G^2\) and \(w=G/N^2\) for large primes. By the cold return estimate \(\sup_s\|\Phi_s\|\ll N^{5/3}\), the prefix norm \(O(N)\) and late speed \(O(1/N)\), both errors in (4)–(5) are \(O(N/G)\). The original timed warm gate satisfies \(\|\Omega-\beta\|_{2,S}=O_\eta(1+N/G)\), so (3) becomes
\[
 \boxed{\displaystyle
 H=\mathcal S+\mathcal I-\theta\|v\|_1-\langle v,\beta\rangle
                                      +O_\eta(1+N/G).}                    \tag{7}
\]
Any uniform subcritical upper bound on the signed right side excludes cofinal qualification under the original \(H\ge\varepsilon N\). The signed rectangle, both crossings and the original exterior corrections stay in the inherited full score. Equation (7) gives an independent way to test the defining positive margin. [Cold return estimate](round-296-full-marked-warm-debit-cold-depth.md#the-cold-return-controls-the-interior-norm-and-the-budget-difference) · [Original warm-gated counting estimate](../../research/gpt-physical-sender-squared-receiver-mass-296.md#what-the-fixed-physical-sender-can-put-on-the-original-rows)

For example, whenever the principal compression satisfies \(C\succeq wI\), the entire middle term vanishes and only a terminal exterior pairing and the physical prefix are needed in (7). Any smaller positive \(w\) with \(wN^2\to\infty\) gives a subcritical terminal error. A fixed sufficient margin is \(\|K_{SS}\|\le L_K |S|/\sqrt n<1\), where \(L_K=\sqrt n\max|K_{ij}|\). For the scalar test it also suffices that \(\|v_I\|=o(1)\) and \(\|C^{-1}v_H\|=o(N^2)\), by (5) and \(|\mathcal I|\le\|v_I\|\|R_b-R_l\|\).

The other end of the spectrum can also be dropped from the displacement. Apply the one-step equation \(C R_s=(x_{s+1}-x_s)|_S-A\Phi_s\) at each of the two actual clocks \(s=l,b\). Their activations have norm \(O(N)\). For \(C\ge1-\gamma\), inequality (6) bounds the exterior weights by \(O(\sqrt{\gamma})\) in operator norm when \(\gamma\le1/2\). The genuine initial and terminal speeds on these clocks are \(O(N^{-1/2})\) and \(O(N^{-1})\). Thus the component of \(R_b-R_l\) on \(C\ge1-\gamma\) costs \(O(\sqrt\gamma N+N^{-1/2})\). Taking \(\gamma=G^{-2}\) pays it at \(O(N/G)\), including its signed prefix. One can correspondingly restrict \(v_H\) in (7) to \([w,1-\gamma)\). A uniform sign bound for the stationary pairing, or control of the middle term on families with smaller eigenvalues, is still needed.

## Finite replay

The 1024-bit Arb replay checks the persistent sign, exact propagation, the exterior Gram with the constant-mode subtraction, and the signed terminal reconstruction on the genuine \(p=181,389,2069\) trajectories. It reconstructs the original hinge both with the full warm occupation and with the gated price plus its exact signed restoration. At \(p=181\) the price-weighted receiver direction has eigenvalue about \(0.420861\), with cumulative exterior observation energy about \(0.358384\) and spectral upper bound \(0.366743\). At \(p=2069\) the true gated warm price is about \(4.37964\cdot10^{-5}\) and the signed terminal velocity correction to the stationary displacement is about \(-0.00794294\). These physical rows test the identities at finite windows. They do not establish an upper sign on any growing qualifying family. [Replay script](round-296-persistent-receiver-spectral-reduction-check.py)
