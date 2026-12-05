# A terminal depth and phase exclusion test for the first gate

Use the original cold and warm zero starts, \(a=a_0\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), original receiver \(S\), and \(v=g/H\) with \(H=\|g\|\ge\varepsilon N\). Keep its full warm price and the original exceptional signed corrections of R287–R295. This draft gives a conditional exclusion using the terminal cold depth partition, scalar physical budgets and an explicit Paley lift. In particular this route can bypass estimating the low-dimensional warm exterior history on any subclass passing the test. It awaits independent review. [Original first gate](../../research/gpt-independent-audit-295.md#return-to-r287-7) · [Unresolved warm exterior history](round-296-receiver-time-filtered-price.md#isolate-a-bounded-dimensional-filtered-price-and-exterior-work)

## A majorant tested by the true terminal phase

Let \(A=A_b^x\) be the terminal cold negative activation, \(j=\mathbf1/\sqrt n\), \(P=Q_+^0\), \(\mu=\langle j,A\rangle\), and \(\delta_b=x_{b+1}-x_b\). The positive phase gives \(P A=P\delta_b\) and \(\sigma=\|P\delta_b\|=O(N^{-1})\). Also \(\mu=O(1)\) by the terminal energy equation, and \(A(0)=O(1)\): use \(\phi^0(x_b)\ge0\), \(\sum_i\phi^0(x_b)(i)=2\sqrt n\,\mu\), entrywise Paley flatness in the marked row, and \(x_b=K\phi^0(x_b)-2\delta_b\).

Fix a depth \(\tau\asymp\theta\) with \(0<\tau\le\theta\) and form the bulk terminal set \(D=\{i\ne0:A(i)\ge\tau\}\). It contains the original \(S\), because the hinge pays at least \(\theta\) on every positive row. Let \(L\) be the remaining bulk coordinates, optionally excluding any known zeros of \(A\). On \(L\), \(0\le A_i\le\tau\) and one may use any certified first mass \(L_1\ge\sum_{i\in L} A_i\). For example \(L_1=\sqrt n\,\mu-A(0)-\tau|D|\) uses only the indicated scalar data. Let \(R_D\ge\|A|_D\|\), and write \(f=I_Sv\).

For any \(z\in\mathbb R^D\) and \(\gamma\ge0\) put \(u=P I_D z+\gamma j\). Then
\[
 \langle f,A\rangle \le
 \gamma\mu+\sigma\|P I_D z\|-u(0)A(0)
 +R_D\|[f|_D-u|_D]_+\|
 +\mathcal U_L([-u|_L]_+),                                              \tag{1}
\]
where
\[
 \mathcal U_L(d)=
     \min_{\xi\ge0}\left(\xi L_1+\tau\sum_{i\in L}[d_i-\xi]_+\right)
       \quad(d_i\ge0).
\]
Indeed \(\langle u,A\rangle=\gamma\mu+\langle P I_D z,P\delta_b\rangle\). On \(D\) use the norm budget only for positive deficits. On the light bulk sites the cost is exactly the support of \(0\le t_i\le\tau,\ \sum t_i\le L_1\) at the favorable weights \(d_i\). Sorting the weights and filling the largest ones to height \(\tau\) proves the scalar minimum, including ties and a partly filled last site. One can take the minimum of this cap-and-mass bound and any certified light squared-norm bound. The signed mark is retained in (1).

Subtract \(\langle v,|x_a||_S\rangle+\theta\|v\|_1+\langle v,\Omega\rangle\) from (1), where \(\Omega=\sum_{s=a+1}^{b-1} C_s^y|_S\) is the original price. This is an upper bound for the unchanged physical \(H\), since \(A|_S=-x_b|_S\). The same inequality using the original gate \(\beta\) instead of \(\Omega\) remains an upper bound, from \(0\le\beta\le\Omega\), and the known norm of \(\Omega-\beta\) controls the change. Neither \(\Omega\) nor \(\beta\) is used to select a new receiver. [Original warm price counting bound](../../research/gpt-independent-audit-277.md)

## Select the lift before inspecting the light amplitudes

Let \(P_D=I_D^*P I_D\), and put \(\lambda=G^2/T\). Split \(f|_D=f_{\rm slow}+f_{\rm fast}\) at the eigenvalue \(\lambda\) of \(P_D\), with the equal case in the fast space. Choose \(z=P_D^{-1}f_{\rm fast}\), with the inverse only on that space. Then \(u|_D=f_{\rm fast}+\gamma j|_D\) and
\[
 \|P I_D z\|\le\lambda^{-1/2}\|f_{\rm fast}\|,\qquad
 \|z\|\le\lambda^{-1}\|f_{\rm fast}\| .
\]
The phase cost is \(O(N/G)\). Since \(\|A\|\ll N\) and \(\tau\asymp_\eta T^{-1/2}\), \(|D|\ll_\eta\sqrt n\). Paley flatness at the marked row gives \(\|I_D^*Pe_0\|\ll\sqrt{|D|/n}\ll_\eta N^{-3}\), so \(|(P I_D z)(0)|\,A(0)\ll_\eta N/G^2\). The additional mark contribution \(-\gamma j(0)A(0)\) has a favorable sign. In particular (1) gives the following signed sufficient test, using only this specified lift, the original price and scalar budgets:
\[
 \boxed{\begin{aligned}
 H\le{}&\inf_{\gamma\ge0}\left[
   \gamma\mu+R_D\|[f_{\rm slow}-\gamma j|_D]_+\|
       +\mathcal U_L([-P I_D z-\gamma j]_+|_L)\right]\\
 &-\langle v,|x_a||_S\rangle-\theta\|v\|_1-\langle v,\Omega\rangle
       +O_\eta(N/G).
 \end{aligned}}                                                        \tag{2}
\]
The test separates the truncated spectral error from leakage into the light bulk. Its only uncontrolled directions on \(D\) form a bounded-dimensional space: \(P_D=(I_D^{\rm id}+K_{DD}-j_Dj_D^*)/2\), and
\[
 {\rm rank}\,\mathbf1_{[0,\lambda)}(P_D)
    \le\frac{\|K_{DD}-j_Dj_D^*\|_{\rm F}^2}{(1-2\lambda)^2}
    =O_\eta(1).
\]
Here \(I_D^{\rm id}\) is the identity on \(D\). This follows from entrywise flatness, including the constant correction, and the preceding cardinality bound.

For example, take \(\gamma=0\). A subclass on which \(\|[f_{\rm slow}]_+\|=o(1)\) and \(\mathcal U_L([-P I_D z]_+|_L)=o(N)\) cannot contain a cofinal qualifying family. More generally, the full original threshold and price on the second line of (2) can absorb the first line up to \(o(N)\). The lift uses a terminal depth partition, a spectral compression and budgets, without evaluating the true signed exterior work. The light envelope may keep any genuine negative support or upper caps independently of the amplitudes. No uniform estimate of the remaining light leakage or slow component is established for all qualifying primes.

## A necessary spread of the true terminal negative depths

The same phase gives an explicit exclusion without constructing a lift. Fix uniform constants \(L_K^\prime\), \(M_\mu\), \(M_x\) with \(\sqrt n\max_{ij}|K_{ij}-1/n|\le L_K^\prime\), \(\mu\le M_\mu\), and \(\|x_b\|\le M_xN\) on the original class. Use the lower depth \(\tau_*=\kappa_\varepsilon/T\), where \(\kappa_\varepsilon=\varepsilon^2/(32\max(1,M_\mu))\). Then \(\tau_*<\theta\) for large primes at fixed \(\eta>0\), so \(S\subset D_*=\{i\ne0:A(i)\ge\tau_*\}\). Let \(L_*\) be the remaining bulk sites. If \(|D_*|\le \sqrt n/(2L_K^\prime)\), then \(P_{D_*}\succeq I/4\). It follows from the decomposition of the actual \(P A\) that
\[
 \tfrac12 H
 \le \tfrac12\|A|_{D_*}\|
 \le \|P I_{D_*}(A|_{D_*})\|
 \le \sigma+A(0)+\|A|_{L_*}\| .
\]
But \(\|A|_{L_*}\|^2\le\tau_*\sqrt n\,\mu\le \varepsilon^2N^2/32\). This contradicts \(H\ge\varepsilon N\) for large primes, since \(\sigma+A(0)=O(1)\). Consequently \(|D_*|>\sqrt n/(2L_K^\prime)\) on the qualifying class.

Moreover, for a fixed \(C_*\) with \(C_*^2>8L_K^\prime M_x^2\), the number of bulk coordinates with \(A(i)>C_*/\sqrt T\) is at most \(M_x^2T^{3/2}/C_*^2\), smaller than \(\sqrt n/(4L_K^\prime)\) for large \(p\) because \(T^{3/2}/\sqrt n\to1\). Thus at least \(\sqrt n/(4L_K^\prime)\) true bulk terminal negative heights belong to
\[
                    [\,\kappa_\varepsilon/T,\ C_*/\sqrt T\,].
\]
This is a necessary condition on the original terminal orbit. The band concerns all negative bulk heights and does not assert that its sites survive the masked-sender cuts.

## Finite replay

The 1024-bit Arb replay uses genuine \(p=181\) and \(p=389\) trajectories with \(\tau=\theta\) and illustrative cutoffs \(1/8\) and \(3/50\). It checks the phase, high lift, exact cap-and-mass support, and subtraction of the full original price. The mean-shift parameter is sampled on \(0,1/20,\ldots,2\).

| Prime | Deep rows | Slow rank on even rows | Upper bound at \(\gamma=0\) | Best sampled upper bound | True hinge |
| --- | ---: | ---: | ---: | ---: | ---: |
| 181 | 14 | 1 | 0.694767 | 0.690781 | 0.002006 |
| 389 | 94 | 7 | 0.987157 | 0.987157 | 0.290227 |

The \(p=389\) light payment is about \(0.002923\), whereas the slow payment is about \(0.812784\). This finite setting identifies the dominant looseness of the chosen lift in that fixture. The finite bounds do not exclude either example. [Replay script](round-296-terminal-depth-phase-exclusion-check.py)
