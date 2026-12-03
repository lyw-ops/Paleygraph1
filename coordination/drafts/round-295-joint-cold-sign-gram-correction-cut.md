# The genuine cold activation controls the two-dimensional pivot

Use the genuine R294 decision family, the original two zero starts, lag windows, receiver, spatial Gram and complete warm price. Write \(N=T^{1/4}\), \(G=\log(2+T)\) and \(m=b-q\). Take the qualifying-prime limsup at each sufficiently large fixed \(M\) before the outer limit. This calculation narrows the two-dimensional correction to the endpoint Gram formula and awaits independent review. [Audited decision](../../research/gpt-independent-audit-294.md) · [Endpoint sign Grams and exact correction](round-295-joint-cold-sign-grams.md)

At an actual injection time \(j\), retain the original \(w=Pf_j\) and \(z=Px_j\), on \(\mathcal H=\operatorname{ran}P\) perpendicular to \(j_0=\mathbf1/\sqrt n\), \(p_0=e_0-\mathbf1/n\) and \(q_0=Ke_0\). Use the sign involution \(D\) of the actual cold state, negative at the mark and bulk ties, and the orthonormal pair \(E=(j_0,\widehat q)\), where \(\widehat q\) is \(q_0\) orthogonalized against \(p_0\) and normalized. With \(Q_\pm=(I\pm K)/2\) on \(\mathcal H\) and the actual sign masks \(R^\pm\), put \(\mathcal G=Q_+R^-Q_++Q_-R^+Q_-\) as before. Write \(\sigma=T^{-3/8}G^2\) at an early injection and \(\sigma=T^{-1/2}G^2\) at the late one. All these data may vary with the endpoint.

Use the row observation \(B=(K-D)|_{\mathcal H}:\mathcal H\to\mathbb R^n\). The exact identities are
\[
 B^*B=4\mathcal G,\qquad U=PDE=-B^*E,\qquad
 W=(B^*B+\sigma^2 I)^{-1},\qquad S=I_2-U^*W U.
\]
Indeed \(K\) is an isometry on \(\mathcal H\) and preserves its orthogonal complement. Let \(\mathscr R=(BB^*+\sigma^2 I)^{-1}\) on the full physical row space. From \(I-B W B^*=\sigma^2\mathscr R\) and \(E^*E=I_2\), one has
\[
 S=\sigma^2 E^*\mathscr R E.                                             \tag{1}
\]
The endpoint correction from the preceding note, after the separately paid one-coordinate term, is the bilinear pairing \(\langle w,\mathcal C z\rangle\) with \(\mathcal C=\sigma^2 W U S^{-1}U^* W\) and \(0\preceq\mathcal C\preceq I\).

## Two physical activation rows give a quantitative lower bound

At time \(j\) write \(A=(\phi^0(x_j)-x_j)/2\), \(C=(\phi^0(x_j)+x_j)/2\), \(\delta=x_{j+1}-x_j\) and \(Y=(A,C)\). Use the genuine cold activation, including the marked weight. Off the mark, \(A\) is supported on the nonpositive sign and \(C\) on the positive sign. The discrepancy at the mark is in \(\mathbb R e_0\), which \(P\) annihilates. Thus
\[
 B^* A=2Q_+\delta,\qquad B^* C=2Q_-\delta .                             \tag{2}
\]
Here the \(Q_\pm\) on the right include \(P\). To see (2), use \(B^*A=P(K+I)A\) and \(B^*C=P(K-I)C\). The genuine cold midpoint gives \(Q_+A=Q_+\delta\) and \(Q_-C=-Q_-\delta\). The two images in (2) are orthogonal. Also \(\|A\|^2+\|C\|^2=\|x_j\|^2+2\), so
\[
 \|\mathscr R^{-1/2}Y\|^2\le 4\|\delta\|^2+\sigma^2(\|x_j\|^2+2).      \tag{3}
\]

Both activation rows have mean \(\mu=j_0^*\phi^0(x_j)/2>0\). By the flat column bound, \(\|\widehat q\|_\infty=O(n^{-1/2})\), so their two \(\widehat q\) moments have absolute size \(O(\mu)\). Their difference is precisely \(\langle\widehat q,x_j\rangle\). Write \((I-P)x_j=\gamma_j p_0+\xi_j q_0\). Then \(\langle\widehat q,x_j\rangle=\xi_j\langle\widehat q,q_0\rangle\), where the latter factor is bounded below by a positive constant. Accordingly
\[
 |\det(Y^*E)|\asymp \mu |\xi_j|,\qquad \|Y^*E\|\ll\mu,
 \qquad s_{\min}(Y^*E)\gg|\xi_j|.                                     \tag{4}
\]
This uses two physical moments of the same endpoint. At every genuine injection for large \(T\), \(\xi_j\ge1-o(1)\): by the actual column recursion \(u_{s+1}=u_s/2+g_s-\mu_s/\sqrt n\), with \(u_s=(Kx_s)(0)\), \(g_s\ge1\), and \(\sup_s\mu_s=O(T^{1/8})\), one has \(u_s\ge1-o(1)\) at \(s\ge1\). The two-column Gram formula gives \(\xi_s=u_s+o(1)\). The original injection times are all at least one eventually. [Exact cold column recursion](round-294-joint-positive-cold-support.md) · [Actual injection scales](round-295-joint-cold-endpoint-spectral-cut.md)

For any \(a\in\mathbb R^2\), apply Cauchy–Schwarz to \(Y^*E a=(\mathscr R^{-1/2}Y)^*\mathscr R^{1/2}E a\). By (1)–(4),
\[
 S\succeq c\,\frac{\sigma^2\xi_j^2}{4\|\delta_j\|^2+\sigma^2(\|x_j\|^2+2)} I_2.           \tag{5}
\]
In particular on the early and late injection windows \(\|S^{-1/2}\|\ll N/|\xi_j|\), since the genuine cold speed has \(\|\delta_j\|/\sigma=O(N/G^2)\) there and \(\|x_j\|=O(N)\). Equation (5) uses only actual cold rows and keeps both directions at the same time.

## The correction fields also admit a Gram cutoff

Put \(X=\sigma W U S^{-1/2}\), so \(\mathcal C=XX^*\) and \(\|X\|\le1\). Use the hard Gram projector \(J_\kappa=\mathbf1_{[0,\kappa]}(4\mathcal G)\). Since \(UU^*\preceq B^*B=4\mathcal G\),
\[
 \|(I-J_\kappa)WU\|\le\sup_{\lambda>\kappa}\frac{\sqrt\lambda}{\lambda+\sigma^2}\le\kappa^{-1/2}.
\]
The same bound, with constant \(1/2\), holds for the smooth \(J_\kappa=\kappa(4\mathcal G+\kappa I)^{-1}\). For that filter the scalar factor is at most \(\sqrt\lambda/(\lambda+\kappa)\). In either case \(\|J_\kappa\|\le1\) and (5) gives
\[
 \|\mathcal C-J_\kappa\mathcal C J_\kappa\|
 \le2\|(I-J_\kappa)X\|\ll\frac{\sigma N}{|\xi_j|\sqrt\kappa}.        \tag{6}
\]
Take \(\kappa=\sigma^2 N^2 G^2\), namely \(T^{-1/4}G^6\) early or \(T^{-1/2}G^6\) late, in the spectrum of \(4\mathcal G\). Then (6), \(\|z_j\|=O(N)\) and \(\sum_j\|w_j\|=O_M(1)\) pay the two high Gram tails in the correction for \(O_M(N/G)\) in total. The base Gram term retains its earlier, narrower cut. Equivalently the two remaining correction coordinates are
\[
 \sigma^2(U^*WJ_\kappa w)^* S^{-1}(U^*W J_\kappa z).
\]
This cuts the two large field evaluations only. The two-by-two pivot \(S\) still has its original exact value, with its full \(W\). The complete signed comparison uses these retained correction coordinates and both retained base spectra against the original \(\Theta+V-e_J[\tau]\). The sign bound on that combined quantity remains open.

## Finite replay

On the enlarged \(p=181\), \(m=18\) physical fixture with the earlier illustrative spectral shifts, the two actual activation rows give certified pivot lower bounds \(0.007248282078\) at \(j=1\), \(0.03853521359\) at \(j=2\) and \(0.1455570374\) at \(j=18\), rounded here. The corresponding pivot eigenvalues are about \(0.5160\), \(0.5504\) and \(0.5253\). Applying the smooth field filter at illustrative \(\kappa=1/4\) changes the original rank-two total from \(-0.00022708167189\) to \(-0.00023201735967\), with signed removed work \(+0.00000493568777\). The 1024-bit Arb replay verifies the row-space identity (1), both physical velocity columns in (2), the moment certificate and the two-sided filter reconstruction. The cofinal estimates use the analytic thresholds in (6). [Replay script](round-295-joint-cold-sign-gram-correction-cut-check.py)
