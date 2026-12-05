# A common low-Gram space from both original lag blocks

Use the genuine R294 decision family, the original cold and warm zero starts, receiver, lag windows, spatial Gram and complete price. Write \(a=a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(q=\lfloor a/G\rfloor\) and \(\ell=b-a\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer limit. This calculation gives a simultaneous restriction using both lag blocks and awaits independent review. [Original signed decision](../../research/gpt-independent-audit-294.md) · [Single-pair lag Gram](round-295-joint-cold-lag-average-gram.md)

Use \(u_s=x_{s+\ell}-x_s\), \(u_-=Q_-^0 u_a\), and keep the original bounded probe \(h_-=\xi_c+g_-\) in the centered negative Fourier space \(\mathcal H_-\). The original joint score has the endpoint form
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-P_M^*-\langle h_-,u_-\rangle+O_M(1+N/\sqrt G).           \tag{1}
\]
Here \(Q_-^0=(I-K)/2\) on the genuine centered space and is extended by zero on constants. The early and late blocks used to compute all probes stay fixed. [Full price and endpoint transfer](round-295-joint-cold-lag-sign-gram.md)

## Average the errors in the actual low-Gram spaces

Let \(B_f=[1,\lfloor q/4\rfloor]\), \(B_h=[\lceil3q/4\rceil,q]\), and \(I_f=a-B_f\), \(I_h=a-B_h\). The full aligned start interval is \([a-q,a-1]\). Put \(\mathcal E_s=-\langle u_s,u_{s+1}-u_s\rangle\). The cold midpoint gives \(0\le\mathcal E_s\le\|u_s\|^2-\|u_{s+1}\|^2\). Hence the sum over the full interval is \(O(N\sqrt q)\), by the endpoint sizes and \(\|u_{a-q}-u_a\|=O(\sqrt q)\). Each of the two original blocks has size comparable to \(q\). Thus
\[
 \mathbb E_{s\in I_r}\mathcal E_s=O(\sqrt G),\qquad
 \sup_{a-q\le s\le a}\|u_s-u_a\|=O(\sqrt q),\quad r=f,h.               \tag{2}
\]

Let \(Z\) be the off-mark sites at which the physical cold orbit is nonpositive for every \(a<t<b\). In particular \(S\subset Z\) by the original empty-positive-visit property. At each aligned start \(s\), take the actual same-floor cold secant between \(x_s\) and \(x_{s+\ell}\). Let \(R_s\) indicate its hard positive slope on sites outside \(Z\). Define \(G_s^-=Q_-^0 R_s Q_-^0\) on \(\mathcal H_-\). Removing the \(Z\) rows decreases the squared mask norm, so the true secant identity gives
\[
 \langle Q_-^0u_s,G_s^- Q_-^0u_s\rangle\le2\mathcal E_s .               \tag{3}
\]
At each \(s\), take \(J_s=\mathbf1_{[0,\kappa]}(G_s^-)\) with \(\kappa=G^{3/2}/N^2\). The same proof works with \(J_s=\kappa(G_s^-+\kappa I)^{-1}\). In either case \(I-J_s\) is a positive semidefinite contraction, and its quadratic form on \(Q_-^0u_s\) is at most \(2\mathcal E_s/\kappa\).

Define the common positive semidefinite contraction
\[
 L=\tfrac12\mathbb E_{s\in I_f}(I-J_s)+\tfrac12\mathbb E_{s\in I_h}(I-J_s).
\]
This operator averages the errors in the individual low-Gram tests. Apply the squared triangle inequality after \((I-J_s)^{1/2}\) to \(u_-=Q_-^0u_s+Q_-^0(u_a-u_s)\). Equations (2)–(3) give
\[
 \langle u_-,L u_-\rangle\ll \sqrt G/\kappa+q\ll N^2/G.               \tag{4}
\]
Thus no single aligned start has to be selected.

## Pay the permanently supported zero modes and retain one common space

Let \(\mathcal U_Z\) consist of negative Fourier vectors supported on \(Z\), with orthogonal projection \(P_Z^-\) in \(\mathcal H_-\). All \(J_s\) are the identity there, so \(\mathcal U_Z\subset\ker L\). Also \(\|P_Z^-u_-\|\le\|\delta_a\|\), where \(\delta_a=x_{a+1}-x_a\): the exact cold occupation gives \(u_-=-Q_-^0\sum_{s=a}^{b-1}C_s\), which restricted to tests supported on \(Z\) reduces to the \(C_a\) term. On \(Z\) the latter is bounded by the first one-step change because \([x_{a+1}]_+=0\) there. [Persistent negative zero modes](round-295-joint-cold-lag-sign-gram.md)

For \(\delta=G^{-1/2}\) put
\[
 \Pi=\mathbf1_{[0,\delta]}(L)-P_Z^- .                                  \tag{5}
\]
This is an orthogonal projection. Equation (4) gives \(\|(I-\Pi)u_-\|\ll N/G^{1/4}\). A smooth alternative is \(\Pi=\delta(L+\delta I)^{-1}-P_Z^-\), with the same bound. Thus the first gate becomes
\[
 \boxed{\displaystyle e_J[\tau]-P_M^*-\langle\Pi h_-,u_-\rangle}        \tag{6}
\]
with two-sided error \(O_M(1+N/G^{1/4})\). The full price and its one occurrence in (6) are the original ones.

For a vector \(w\) in the hard range of (5), each block separately has \(\mathbb E_{s\in I_r}\|(I-J_s)w\|^2\le2\delta\|w\|^2\). The individually retained parts satisfy \(\|R_s J_s\|\le\sqrt\kappa\) by the sign Gram form, also for the smooth \(J_s\). Therefore every such \(w\) satisfies the two actual physical exposure bounds
\[
 \mathbb E_{s\in I_r}\|R_s w\|^2\le (2\kappa+4\delta)\|w\|^2,\qquad r=f,h.                  \tag{7}
\]
For the smooth aggregate filter the same reasoning gives the bound on \(\Pi w\) with \(\|w\|^2\) on the right, since \(\langle\Pi w,L\Pi w\rangle\le(\delta/4)\|w\|^2\). Thus (5) retains directions approximately in the low Gram spaces of both physical windows, after paying the common persistent zero component.

## A necessary overlap with the original receiver

Let \(v=g/H\) be the original receiver normalization. The terminal hinge on \(S\) gives \(-u_a(i)\ge H v_i\), hence \(-\langle v,u_a\rangle\ge H\). At the unshifted actual pair \(a,b\), the secant hard sign puts \(S\) entirely on the negative side, and the true lag energy bounds the positive Fourier mass on \(S\) by \(O(T^{1/16})\). This estimate uses the unshifted true sign mask, before forcing any rows elsewhere. Together with (4)–(5) it gives
\[
 -\langle\Pi Q_-^0v,u_-\rangle\ge H-O(N/G^{1/4}).                     \tag{8}
\]
Since \(\|u_-\|=O(N)\) and the genuine class requires \(H\ge\varepsilon N\), (8) forces \(\|\Pi Q_-^0 v\|\gg\varepsilon\) on any cofinal qualifying family. In particular a uniform \(o(1)\) bound for this receiver overlap on the physical family would exclude that family. This is a necessary condition, not a bound on the overlap. The signed comparison in (6) against the complete price remains open.

For the hard projection, the receiver condition also has a physical mask consequence. Let \(\rho_i=\tfrac12(\mathbb E_{I_f}R_s(i)+\mathbb E_{I_h}R_s(i))\) and \(A_\varrho=\{i:\rho_i\le\varrho\}\). Put \(w=\Pi Q_-^0v\). Then \(\langle v,w\rangle=\|w\|^2=-\langle Kv,w\rangle\), and (7) implies \(\|\mathbf1_{A_\varrho^c}w\|\le\sqrt{(2\kappa+4\delta)/\varrho}\|w\|\). Since \(w\perp\mathcal U_Z\) and \(\|Kv\|\le1\),
\[
 \|\Pi Q_-^0v\|\le \|(I-P_Z^-)\mathbf1_{A_\varrho}Kv\|+\sqrt{(2\kappa+4\delta)/\varrho}.
\]
With \(\varrho=G^{-1/4}\), the last term tends to zero. A qualifying family therefore needs a nonvanishing transformed receiver on rarely exposed coordinates after removing the paid persistent zero space. All masks and the vector \(v\) in this condition are the physical ones from the original blocks.

## Finite replay

On the enlarged \(p=181\), \(a=2,b=20\) control, use illustrative single-start early and late blocks \(\{1\}\) and \(\{0\}\). These use genuine aligned cold pairs. There are 40 persistent negative coordinates and both original receiver sites belong to them. Using the smooth radii \(\kappa=1/16\) for each Gram and \(\delta=1/8\) for the aggregate, the common quadratic loss is \(0.5766426359159\). The raw negative receiver pairing with the physical displacement is \(0.4584298595921\), the filtered pairing is \(0.09793479767062\), and the filtered receiver norm is \(0.1951657538938\). These values use the smooth aggregate before the analytic exact-zero subtraction. The signed full-price comparison before adding the common spatial term is \(-0.2837794743032\), with signed restoration \(+0.02656186090716\). The 1024-bit Arb replay checks the two secants, the two exposure estimates, the common filter, the receiver pairing decomposition and the signed price transfer. Its equality residuals enclose zero and have absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-two-block-gram-overlap-check.py)
