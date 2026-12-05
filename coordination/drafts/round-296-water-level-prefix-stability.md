# Stability of the water level under a true prefix replacement

The original water budget controls the level on the \(T^{-1/2}\) scale and makes it Lipschitz in the prefix counting norm at that scale. On a branch where the level is bounded below on this scale, a replacement of the prefix affects the physical sender at order \(N\) only through crossings of the strict clipped-height cutoff on terminal deep rows with very shallow prefixes. The estimates also isolate this discontinuity in the deep part of the original full-frequency test. The original receiver and its complete price are frozen. This local derivation awaits review. [Physical sender and complete price](../../research/gpt-physical-sender-squared-receiver-mass-296.md) · [Cutoff variation with a fixed prefix](round-296-water-cutoff-shell.md)

## The clip is a Euclidean projection

Use \(N=T^{1/4}\), \(P=A_{a_0}\), the original terminal pieces \(u_0,u_1,u_2\), threshold \(q_0=M^{-3}/T\), and \(L_K=\sqrt n\max_{ij}|K_{ij}|\). Let \(\mathfrak b=\eta(b-a_0)/(4L_K)\asymp_\eta T\) be the original water budget. For a replacement \(P'\ge0\) with \(\|P'-P\|\le\rho N\), \(0\le\rho\le1\), use primes for recomputation from \(P'\) with the same budget and terminal split. Write
\[
 X=P-u_1,\qquad B=(X-\lambda)_+,\qquad F=B-X,
\]
where \(\lambda\) is the least nonnegative level with \(\|B\|_1\le\mathfrak b\).

The vector \(B\) is the Euclidean projection of \(X\) onto \(\{w\ge0:\sum_i w_i\le\mathfrak b\}\). Indeed \(X_i-B_i=\lambda\) on positive coordinates of \(B\), and \(X_i-B_i\le\lambda\) on its zero coordinates. Thus \(\langle X-B,w-B\rangle\le\lambda\sum_i(w_i-B_i)\le0\) for each admissible \(w\), since the budget is saturated when \(\lambda>0\). Applying the projection inequalities to both inputs gives
\[
 \|B'-B\|^2+\|F'-F\|^2\le \|P'-P\|^2.                                    \tag{1}
\]
In particular the contribution \(K(B'-B)\) to the receiver price has counting norm at most \(\rho N\).

Since \((x-s)_+\le x_+^2/(4s)\) at \(s>0\), with the zero-input case immediate, the two levels satisfy
\[
 0\le\lambda\le\frac{\|X_+\|^2}{4\mathfrak b}\ll_\eta T^{-1/2},
 \qquad \lambda'\ll_\eta T^{-1/2}.                                     \tag{2}
\]
Let \(\lambda'>\lambda\), and take \(J=\{i:X'_i>\lambda'\}\). Then \(B'\) has first norm \(\mathfrak b\), and \(|J|^{1/2}\ge\mathfrak b/\|B'\|\gg_\eta T^{3/4}\). The budget gives
\[
 |J|(\lambda'-\lambda)
   \le\sum_{i\in J}(X'_i-X_i)\le |J|^{1/2}\|P'-P\|,
\]
because \(\sum_{i\in J}(X_i-\lambda)\le\mathfrak b=\sum_{i\in J}(X'_i-\lambda')\). Interchanging the inputs covers the other sign. Thus
\[
 |\lambda'-\lambda|\ll_\eta T^{-3/4}\|P'-P\|\ll_\eta\rho/\sqrt T.        \tag{3}
\]
This includes transitions to or from zero level. A true earlier prefix at distance at most \(c a_0\) has \(\rho=O(\sqrt c)\) by same-map lag growth and the Lipschitz negative factor. Equations (1) and (3) apply to that prefix or its lag mean. [Original water budget](../../research/gpt-independent-audit-283.md) · [Physical lag references](round-296-price-weighted-receiver-first-norm.md)

## Separate the deep strict-cutoff crossings

Keep \(S,\pi\) and the indicator \(I\) of the original kept portion of \(E\), including the original \(W\) and R295 endpoint gates. Put \(\psi=Im_0U\), where \(m_0=\gamma\mathbf1_{|F|>q_0}\), and define \(\psi'=Im'_0(A_b-P')\). Use \(F_{\rm lo}=F\mathbf1_{|F|\le q_0}\) and its primed counterpart. The physical source identity gives
\[
 \psi'-\psi=I\big(\Delta F-\Delta F_{\rm lo}+\Delta m_0(u_0+u_2)\big).     \tag{4}
\]
The original clipped prefix and terminal estimate bounds \(\|\min(|F|,q_0)\|\) by \(O(N/M)\) in normalized prime limsup. The map \(F\mapsto\min(|F|,q_0)\) is 1-Lipschitz, so the same bound holds for \(F'_{\rm lo}\) with \(\rho N\) added. Together with (1) and \(\|u_0\|=O(N/G)\), the terms apart from \(I\Delta m_0u_2\) cost \(O(N(M^{-1}+\rho))+o_M(N)\) in counting norm, where \(o_M(N)/N\to0\) at fixed \(M\). [Original clipped source calculation](../../research/gpt-physical-sender-squared-receiver-mass-296.md)

Suppose the original level has \(\lambda\sqrt T\ge2\kappa>0\), with \(\kappa\) fixed, and choose \(\rho\) small enough in (3) that \(\lambda'\sqrt T\ge\kappa\). On \(D_2=\{u_2>0\}\), \(u_1=0\). For sufficiently large primes at fixed \(M\), \(q_0<\kappa/\sqrt T\), and the exact multiplier on \(D_2\) is
\[
 m_0=\mathbf1_{P>q_0}\min(1,\lambda/P)
\]
with water factor one at \(P=0\). Fix \(0<\xi<\kappa\). On \(D_2\cap\{\max(P,P')\le\xi/\sqrt T\}\) both water factors are one. Define the signed cutoff change
\[
 s=\mathbf1_{D_2\cap\{\max(P,P')\le\xi/\sqrt T\}}
               (\mathbf1_{P'>q_0}-\mathbf1_{P>q_0}).
\]
Then
\[
 \|\mathbf1_{D_2}\Delta m_0-s\|
       \ll_{\eta,\varepsilon,\kappa,\xi}\rho N\sqrt T.                    \tag{5}
\]
For the continuous water factors, the scalar map is Lipschitz in both arguments with constants at most \(\sqrt T/\kappa\). Sum the level variation over \(D_2\), where \(|D_2|^{1/2}\ll_{\eta,\varepsilon}T^{3/4}\) by \(t_1\gg_{\eta,\varepsilon}T^{-1/2}\) and the terminal energy bound, and apply (3). Any crossing outside the set defining \(s\) has one prefix above \(\xi/\sqrt T\) and the other at most \(q_0\). For \(q_0\le\xi/(2\sqrt T)\) the corresponding difference of indicators is bounded by \(2\sqrt T|P'-P|/\xi\).

After capping \(u_2\) at \(L/\sqrt T\), multiply (5) by this cap. The omitted terminal depths have first norm \(O(T/L)\), so their image on \(S\) costs \(O_\eta(N/L)\) by flatness and \(\sqrt{|S|}\ll_\eta n^{1/4}\). Equations (4) and (5) yield, for every fixed \(L\ge1\),
\[
 \|\mathbf1_S K(\psi'-\psi-Isu_2)\|
   \ll_{\eta,\varepsilon,\kappa,\xi}N(M^{-1}+\rho L+L^{-1})+o_M(N).        \tag{6}
\]
Choosing \(L=\rho^{-1/2}\) at fixed \(\rho>0\) pays the continuous change at order \(\sqrt\rho N\), besides the existing \(N/M\) cost. In the original priced comparison a paid change at least \(\zeta g_i\) can occur on squared receiver mass at most the square of the bound in (6) divided by \(\zeta^2H^2\). The field \(K(Isu_2)\) enters separately in that comparison.

The same coefficient estimate controls the **deep contribution** to the full negative bank, on all qualifying primes. For any orthogonal projector \(P_\Lambda\) from that test and any frozen coefficient \(|I_*|\le1\),
\[
 |\langle Kv,I_*(\mathbf1_{D_2}\Delta m_0-s)P_\Lambda U\rangle|
             \ll_{\eta,\varepsilon,\kappa,\xi}\rho N.                   \tag{7}
\]
Indeed \(\|Kv\|_\infty\ll_\eta T^{-3/4}\), \(\|P_\Lambda U\|\ll N\), and (5) supplies the third factor. This can use the original \(\mathbf1_E\) for \(I_*\). The change here concerns only the coefficient on \(D_2\). The full bank and the signed price and Gram terms remain in the first-gate comparison.

## The cutoff change can be leading

Equations (1)–(3) also hold below the lower water bound used in (5)–(7). Even with that bound, convergence in prefix norm alone can leave a leading strict-cutoff change. On a rational control with \(T=m^2\), take \(m^3\) deep rows with \(u_2=d/m\) and change their prefixes from \(q_0\) to \(2q_0\). Take another \(m^3\) rows at prefix \((c+\kappa)/m\) with \(u_1=u_2=0\) and budget \(cT\). For large \(m\), the level is exactly \(\kappa/m\) at both inputs. The prefix difference is \(M^{-3}/N\), while the sender acquires norm \(dN-2M^{-3}/N\) on the deep rows, with those rows kept in \(I\). This is a scalar control, not a genuine orbit. A bound on the signed field of the actual earlier-clock crossings, or a matching compensation in the complete price, could make prefix replacement usable in the first gate.

The finite Arb replay uses the genuine \(p=389\) prefix and an earlier prefix on the same orbit. It separately checks the rational strict-cutoff example and the projection, level and source identities. [Replay script](round-296-water-level-prefix-stability-check.py)
