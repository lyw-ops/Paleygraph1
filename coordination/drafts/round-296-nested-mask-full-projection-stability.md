# Full projected-sender stability on a common nested mask grid

The original masks are nested in \(M\). This allows the strict height, occupation and clipped-height boundaries to be paid together, on a finite geometric grid, when a true earlier prefix is used to recompute the mask. The continuous error in the full projected scalar depends on the actual full bank rank. In particular the comparison extends across both original lag windows whenever that rank is \(o(\sqrt T\,G)\), including primes outside the divisor-gap class. This is a local derivation awaiting independent review. [Original full projected term](../../research/gpt-physical-sender-squared-receiver-mass-296.md#transfer-back-to-the-first-gate) · [Earlier one-cutoff shell](round-296-water-cutoff-shell.md)

## The same three gates form nested physical masks

Use the original \(S,v\), \(P=A_{a_0}\), \(U=A_b-P\), \(W\), fixed terminal split and original budget, with \(N=T^{1/4}\). Put \(D=u_1-P\), \(F=D+B=\gamma D\) and \(0\le\gamma\le1\). At parameter \(M\), write \(q_0=M^{-3}/T\), \(q_1=M/(4\sqrt T)\) and \(h=r\) on \(S\), \(h=|U|\) off \(S\). Separate the two indicators as
\[
 B_M=\mathbf1_{W\le M^3|U|}\mathbf1_{q_0<h\le q_1},\qquad
 I_M=B_M\mathbf1_{|F|>q_0},\qquad a_M=\gamma I_M .
\]
In particular \(B_M=\mathbf1_{E(M)}\). All three are nondecreasing at each site as \(M\) increases, since \(D,F,\gamma,W,h\) are fixed. This includes ties at both height boundaries.

Replace \(P\) by \(P'\ge0\) with \(\|P'-P\|\le\rho N\), preserving the original \(W\) and receiver depths \(r\). Recompute \(U',D',B',F',\gamma'\), the depth and occupation gates using \(U'\), and the strict \(|F'|\) test. Denote the resulting mask by \(a'_M\). The level or its strict threshold can cross zero or either side of \(q_0\). The projection estimate gives
\[
 \|U'-U\|=\|D'-D\|\le\rho N,\qquad\|F'-F\|\le\rho N .
\]
On the receiver, \(U=g+\theta+\Omega+[x_{a_0}]_+\ge\theta\) eventually; this ensures the fixed \(r\)-gate and the changing \(|U|\) in the occupation test are compatible with the following bounds. [Original physical gates and receiver identity](../../research/gpt-independent-audit-283.md) · [Water projection estimate](round-296-water-level-prefix-stability.md)

## Bracket the full mask and pay the continuous difference

For large primes at fixed \(M\), if \(|U'-U|+|F'-F|\le q_0/4\) at a site, then
\[
                          I_{M/2}\le I'_M\le I_{2M}.                    \tag{1}
\]
For instance, off \(S\) the lower depth and clipped-height tests for \(M/2\) are at \(8q_0\), the upper depth is \(q_1/2\), and the occupation cutoff is \(M^3|U|/8\). Changes of at most \(q_0/4\) preserve all four tests with parameter \(M\). Conversely, if \(I'_M=1\) then \(|U|\ge |U'|-q_0/4\ge3|U'|/4\) off \(S\), and the original upper depth and strict clipped-height tests hold at \(2M\). On \(S\) the depth remains \(r\), and \(U\ge\theta\gg q_0\) allows both occupation inclusions with the same factors.

If \(I'_M=1\), the new quotient obeys
\[
 |\gamma'-\gamma|
   =\frac{|F'-F-\gamma(D'-D)|}{|D'|}
   \le q_0^{-1}(|F'-F|+|U'-U|).
\]
If the trial indicator is zero no quotient comparison is needed. On the set where (1) holds, a change of indicator costs at most the original weighted shell \(a_{2M}-a_{M/2}\), together with the quotient change when the trial indicator is one. On the complementary set, the mask difference is at most one and \(4q_0^{-1}(|U'-U|+|F'-F|)\ge1\). This gives the pointwise bound
\[
 |a'_M-a_M|\le a_{2M}-a_{M/2}
                 +4q_0^{-1}(|U'-U|+|F'-F|).                           \tag{2}
\]
No condition on the water level was used.

Let \(Z=P_\Lambda U\) for the **full original negative bank**, with \(m_\Lambda=|\Lambda|\). It is independent of \(M\). The projected comparison after any such trial prefix satisfies
\[
\begin{aligned}
 |\langle Kv,a'_MP_\Lambda U'-a_MZ\rangle|
 &\le L_M+O_{\eta,M}(\rho N+T\rho N\|Z\|_\infty),\\
 L_M&=\sum_i(a_{2M}-a_{M/2})_i\, |(Kv)_i Z_i|.
\end{aligned}                                                         \tag{3}
\]
Indeed the change from \(Z\) to \(P_\Lambda U'\) costs at most \(\rho N\), and the last term in (2) is tested using \(\|Kv\|\le1\). Fourier flatness gives
\[
 T\|Z\|_\infty\le T\sqrt{m_\Lambda/n}\,\|U\|
                        \ll \frac{\sqrt{m_\Lambda}}{N}.                \tag{4}
\]
One may use the actual \(T\|Z\|_\infty\) in (3). The rank bound holds with all original frequencies, even on exceptional primes.

## The same grid pays the extra change of the physical sender

For the middle gate alone use the relative good set \(|U'-U|\le |U|/4\). Off \(S\) the same threshold comparison gives \(B_{M/2}\le B'_M\le B_{2M}\) there, now using the relative bounds for both height cutoffs and for \(W\). On \(S\) only the occupation condition can change, and the same relative bound applies. On the complementary set \(|U|\le4|U'-U|\). Hence
\[
 \|(B'_M-B_M)U\|\le A_M+4\rho N,\qquad
 A_M=\|(B_{2M}-B_{M/2})U\|.                                           \tag{5}
\]
This allows the previous compensated prefix comparison to recompute the middle gate instead of freezing it. To see this, retain the original R295 endpoint maximum \(P_{\max}\) from both floors. If its inequality is recomputed with \(|U'|\), then a change on the relative good set within \(B'_M\) requires \(P_{\max}>(3/4)T^{-3/40}|U|\) on \(E(2M)\). The R295 endpoint estimate there pays this change at \(O_M(T^{7/40})\) in counting norm. On the relative bad set use \(4\|U'-U\|\) again. Combining (5) with \(\|U'-U\|\le\rho N\) also bounds the gate change tested on \(U'\) against an arbitrary multiplier of modulus at most one. Thus using the same companion charge from the frozen-indicator calculation and using the fully recomputed sender gives
\[
 \big\|\mathbf1_S[(Y'_M-\pi'_M)-(Y_M-\pi_M)]\big\|
       \le A_M+O_\eta(N/M)+O_{\eta,\varepsilon,M}(\rho N)+o_M(N).        \tag{6}
\]
Here \(\pi'_M\) is the transported charge with the exact original comparison as its reference, including the original timed warm debit and one deep charge. The additional mask changes in (5) are included in the field error. The estimates keep the original \(W\) and endpoint maximum values, which are evaluated on the true two floors. [Original endpoint maximum](../../research/gpt-independent-audit-295.md) · [Frozen-indicator companion charge](round-296-compensated-prefix-across-strict-cutoff.md)

Take \(M_j=4^jM_*\) for \(0\le j<J\), all fixed before taking prime limits. By nesting, the projections of the shells are not needed for the following two budgets:
\[
 \sum_{j=0}^{J-1} A_{M_j}^2\le\|U\|^2\ll N^2,\qquad
 \sum_{j=0}^{J-1} L_{M_j}\le\|Kv\|\,\|Z\|\ll N .
\]
The first bound is disjointness of the binary middle-gate increments. The second is telescoping of the weighted increments, followed by Cauchy–Schwarz. For each prime some grid element satisfies \(A_{M_j}\ll N/\sqrt J\) and \(L_{M_j}\ll N/J\), by applying the pigeonhole bound to \(A_{M_j}^2/N^2+L_{M_j}/N\). The chosen element is independent of every trial prefix obeying the same norm bound. On any cofinal family meeting the conditions for this finite grid, at least one fixed \(M_j\) has both estimates on a cofinal subfamily.

For the full original lag width \(q=\lfloor a_0/G\rfloor\), true earlier prefixes at either floor satisfy \(\rho=O(G^{-1/2})\). Thus the continuous term in (3) is \(o_M(N)\) if \(m_\Lambda=o(\sqrt T\,G)\), with the same conclusion if the stronger actual norm test \(\rho T\|Z\|_\infty=o(1)\) holds. More generally, for a true lag \(j\) at either floor the rank-based error is subscale if \((j+1)m_\Lambda=o(T)\), by the genuine lag growth and the bounded same-start floor difference. This includes polynomially shorter lags for every rank \(m_\Lambda\le T^{1/2+o(1)}\). The true late activation and the early endpoint-maximum errors are paid as in the frozen-indicator version. These statements give grid-selected transfers in the full projected sender and in the priced physical field. They do not supply a transfer at every prescribed \(M\). The signed upper bound for the original full first-gate comparison remains open.

The replay checks the weighted bracket in exact arithmetic and recomputes the masks and full parity projection on genuine \(p=389\) prefixes. [Replay script](round-296-nested-mask-full-projection-stability-check.py)
