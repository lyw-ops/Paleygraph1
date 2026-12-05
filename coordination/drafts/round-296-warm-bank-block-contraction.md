# Block contraction of the warm adjoint and the persistent source

Use the genuine R294–R295 warm quotient, on each whole period-\(e\) grid. Keep the two original gathered windows, the physical centered slopes, the original spatial Gram, the three gates in the warm debit and the full marked comparison. The prime limit is at fixed sufficiently large \(M\). This draft gives a contraction test on complete intervals of the original adjoint and a signed transfer that applies to persistent as well as recent warm work. It awaits independent review. [Centered quotient and charges](../../research/gpt-independent-audit-294.md) · [Exact slope and sign decomposition](round-296-warm-bank-time-averaged-sign-gram.md)

## One averaged gap contracts the full homogeneous step

In one grid suppress \(e\). Let \(J_0\) be its constant projection, \(A_s=(I+D_sK)/2\) the original homogeneous backward step, and \(P_\sigma\) the whole-grid nonconstant Paley projector of sign \(\sigma\). For \(q=Ku\) the three terms in the exact midpoint identity are
\[
 \mathcal E_s(u)=\|u\|_2^2-\|A_su\|_2^2
 =\tfrac14\|u-D_s q\|_2^2+\tfrac12\|\sqrt{I-D_s^2}\,q\|_2^2+
                    \tfrac12\|J_0u\|_2^2 .
\]
The sign identity bounds the sum of the soft wrong-sign energies:
\[
 \begin{aligned}
 H_s(q)&=\sum_{\sigma}\left\|\sqrt{\tfrac12(I-\sigma D_s)}P_\sigma q\right\|_2^2\\
       &=\tfrac14\big(\|Kq-D_sq\|_2^2+\|\sqrt{I-D_s^2}\,q\|_2^2\big)
        \le 2\mathcal E_s(u).
 \end{aligned}                                                          \tag{1}
\]
For the last inequality use \(Kq-D_sq=(u-D_sq)-J_0u\) and the squared triangle inequality. This does not assume the propagated \(u\) is centered.

For a consecutive block \(B=[l,r)\) of steps, of length \(\ell_B=r-l\ge1\), form the soft Grams
\[
 G_{\sigma,B}=P_\sigma\,\frac1{\ell_B}\sum_{s\in B}\tfrac12(I-\sigma D_s)\,P_\sigma
 \quad\text{on }\operatorname{ran}P_\sigma,\qquad
 \gamma_B=\min_{\sigma:\,P_\sigma\ne0}\lambda_{\min}(G_{\sigma,B}).
\]
For \(u_s=A_s u_{s+1}\), set \(D_B=\sum_{s\in B}\mathcal E_s(u_{s+1})\), \(q_s=K u_{s+1}\) and \(q_*=K u_r\). The exact increment satisfies \(\|u_{s+1}-u_s\|_2^2\le\mathcal E_s(u_{s+1})\). The Gram and \(H_s\)'s triangle bound give
\[
 \begin{aligned}
 \ell_B\gamma_B\|q_*\|_2^2
 &\le\sum_{s\in B}H_s(q_*)\\
 &\le 4D_B+2\sum_{s\in B}\|q_*-q_s\|_2^2
 \le (4+\ell_B(\ell_B-1))D_B .
 \end{aligned}
\]
The last step sums the bounds \(\|q_*-q_s\|_2^2\le(r-s-1)D_B\). The midpoint mean term on the last step gives \(\|J_0u_r\|_2^2\le2D_B\). Since \(\gamma_B\le1\), adding that mean to \(\|q_*\|_2^2\) proves
\[
 \|A_l A_{l+1}\cdots A_{r-1}\|_{\rm op}
 \le\sqrt{1-\frac{\gamma_B}{6\ell_B}}
 \le\exp\left(-\frac{\gamma_B}{12\ell_B}\right).                         \tag{2}
\]
Here the middle denominator uses \(4+\ell_B(\ell_B-1)+2\ell_B\le6\ell_B^2\). The argument is for the full quotient, including the constants generated during backward propagation. The whole-grid Grams compress diagonal class multiplication to the Paley sectors. If the earlier hard-mask Grams give a gap \(\gamma_B^{\rm hard}\), then \(\gamma_B\ge\gamma_B^{\rm hard}/2\) by the pointwise soft weight on a wrong-sign class.

## Truncate the original impulse responses at a cumulative block gap

For each order choose any disjoint partition of \([0,m)\) into consecutive blocks. It may depend on the full actual slopes. For an original injection \(b'_{e,j}\), its contribution to \(Q_{e,s}\) at \(s<j\) is
\[
 q_{e,s\gets j}=K A_{e,s+1}\cdots A_{e,j-1} b'_{e,j}.
\]
An empty product is the identity. Set
\[
 \Lambda_{e,s,j}=\sum_{B\subseteq[s+1,j)}\frac{\gamma_{e,B}}{12\ell_B}.
\]
Every complete partition block in this interval pays its factor from (2). Partial blocks and steps outside them are contractions. Therefore \(\|q_{e,s\gets j}\|_2\le e^{-\Lambda_{e,s,j}}\|b'_{e,j}\|_2\), including injections inside a block.

Let \(U_{e,s}(C)\) be the original minority mass or any of the retained minority masses used in the warm bank, including the persistent minimum alone. Recent secant-weighted masses or the actual decrements are also allowed when they are bounded by the original minimum. In each case \(0\le U_{e,s}(C)\le\frac12\sum_{i\in C}|y_s(i)|\). Lift \(a_{e,s}\) with values \((e/n)U_{e,s}(C)\). Then
\[
 \|a_{e,s}\|_2^2\le\tfrac e4(j_*^*\phi^w(y_s))^2,\qquad
 \sum_{s<m}\|a_{e,s}\|_2^2=O(eT).
\]
The first inequality uses the nonnegative class masses and \(j_*=\mathbf1/\sqrt n\). The second follows from the warm energy telescoping from zero. No recent-height bound enters here. By the original \(\sum_j\|b'_{e,j}\|\le B_e\) and \(\sum_eB_e^2=O_M(1)\), the entire signed contraction is
\[
 \boxed{\displaystyle
 \sum_{e,s}\langle Q_{e,s},a_{e,s}\rangle
 =\sum_{\substack{e,\;s<j\le m\\ \Lambda_{e,s,j}<\Lambda}}
             \langle q_{e,s\gets j},a_{e,s}\rangle+
 O_M\!\left(e^{-\Lambda}T\sqrt{\sum_e e}\right).}                         \tag{3}
\]
Indeed the total probe removed at a fixed \(e,s\) has norm at most \(e^{-\Lambda}B_e\). Apply Cauchy–Schwarz in \(e,s\) to the aggregate error. For \(\Lambda=2G\), \(k\le T^{o(1)}\) and \(e\le\sqrt T\) make the error \(T^{-3/4+o(1)}\).

In particular, if the geometric condition \(\gamma_B\ge\gamma>0\) holds through a run of full blocks all of length \(L_B\), an injection crossing at least \(12\Lambda L_B/\gamma\) such blocks can be omitted. A source within a region covered by such blocks throughout the path to the injection need be kept only within \(O(L_B+\Lambda L_B^2/\gamma)\) steps of that injection. In (3) intervals may include gapless blocks; their contributions to \(\Lambda_{e,s,j}\) are zero. The signs of the surviving contractions and the comparator \(L-e_J[\tau]-\sum_{s<b}w_s\) are inherited in full. No growing-prime lower bound on the accumulated gaps, or sign bound on the surviving contractions against that comparator, is established here. [Warm energy and original bank](../../research/gpt-independent-audit-294.md) · [R295 signed remainder](../../research/gpt-independent-audit-295.md)

## Finite replay

On the genuine \(p=181\) warm trajectory with the previously enlarged parity bank, the 1024-bit Arb replay checks (2) on all 61 intervals of lengths 1, 2, 4 and 8. The maximum full two-class operator norm at length 8 is about \(0.01818\). The constants produced by varying slopes are included in the matrix products. Independently summing homogeneous responses to the original gathered injections reproduces the forward parity probe within \(10^{-50}\). The replay checks every impulse bound and reconstructs both the trimmed and the persistent signed contractions after the finite cutoff. With block length three and illustrative cutoff \(0.03\), the removed persistent signed contribution is about \(-6.89731\cdot10^{-8}\). This also checks that a discarded tail can carry either sign across the tested cutoffs. The prescribed bank is empty at \(p=181\), and the finite cutoff differs from the asymptotic \(2G\) choice. [Replay script](round-296-warm-bank-block-contraction-check.py)
