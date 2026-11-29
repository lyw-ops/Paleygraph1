# A linear rank bound for the annular exceptional directions

Post-dispatch calculation for the annular cut in the working [R271 study](../../research/gpt-schur-terminal-activation-271.md). Use the true critical cold terminal slope \(M\), the full centered contraction \(C=KPMP\) on \(j^\perp\), and \(D_2=(I-C)^2=K\Lambda\). Put \(S_i=D_2D_2^*\), \(S_o=D_2^*D_2\), \(F_i=S_i^q-D_2^q(D_2^*)^q\), and \(F_o=S_o^q-(D_2^*)^qD_2^q\). The following rank estimate can be applied to the original Hermitian differences.
\[
                    \operatorname{rank}F_i,\ \operatorname{rank}F_o\le16q. \tag{1}
\]

Write \(S=PMP\), \(h=PMj\), \(e_c=Pe_0\), and \(\epsilon^2=1-M(0)^2\). On \(j^\perp\), \(I-S^2=\epsilon^2 e_c e_c^{\mathsf T}+hh^{\mathsf T}\). Take the spectral sign \(D=\operatorname{sgn}S\), with value \(+1\) at zero. Then \(D\) is an involution and \(D-S\) has rank at most two. The real operator \(U=KD\) is orthogonal on this space, and \(C-U\) has rank at most two. Put \(D_0=(I-U)^2\), which is normal. The difference \(D_2-D_0\) has rank \(r\le4\) by the two-factor telescoping expansion. Thus \(S_i-D_0D_0^*\) has rank at most \(2r\) and their \(q\)-th powers differ by rank at most \(2qr\). In addition \(D_2^q-D_0^q\) has rank at most \(qr\). Since \((D_0D_0^*)^q=D_0^q(D_0^*)^q\), taking the difference of the two perturbation formulas proves \(\operatorname{rank}F_i\le4qr\). The same proof with adjoints exchanged gives the bound for \(F_o\).

## A logarithmic number of directions at the smaller radius

For \(S=S_i,S_o\) and the corresponding \(F\), write \(P_>=\mathbf1_{(\sigma^2,\infty)}(S)\) and \(Z=S^{-q}P_>\), with zero extension. The retained space comprises \(\operatorname{ran}(I-P_>)\) and the orthogonal high subspace \(\operatorname{ran}(ZF)\). For any discarded \(y\), \(FZy=0\), so \(y=D_2^q(D_2^*)^q Z y\) on the input side. There \(\|(D_2^*)^q Z y\|^2=\langle Zy,y\rangle\le \sigma^{-2q}\|y\|^2\). Exchange \(D_2\) and its adjoint for the output.

Write \(\mathsf A=(I+C)/2\), with \(T\) as an exponent in \(\mathsf A^T\). Partition \(T\) into \(2q\) integers \(k_r\) differing by at most one. The first variation of the zero-extended binomial coefficients gives \(\|(I-C)\mathsf A^{k_r}\|\le2\max_i 2^{-k_r}\binom{k_r}{i}\le2\sqrt{2/k_r}\) for \(k_r\ge1\). Hence, as long as \(4q\le T\),
\[
                    \|\mathsf A^T D_2^q\|\le (32q/T)^q .
\]
Take \(q=\lceil G\rceil\), \(G=\log(2+T)\), and \(\sigma=64eG/T\). On a discarded input the norm of the propagated test is at most \(e^{-q}\|y\|\), with the adjoint bound on a discarded output. In the annular pairing the two endpoint norms before cutting are at most \(\|u\|=O(T^{-1/4})\) and \(\|v\|\le1\). Thus cutting both ends costs \(O(T^{-1/4})\) after the factor \(m\asymp T\). Apply this estimate first to \(\mathsf A^T\), then to the true central binomial sum by its contraction tail \(O(T^{-2})\), before and after the two orthogonal projections. The genuine central sum is retained between the projected endpoints. The total price is \(O(T^{-1/4})\). Equation (1) leaves at most \(16\lceil G\rceil\) high directions per endpoint.

For the output only, it is also possible to remove \(|\Lambda|\le \rho T^{-1/4}/G\) inside the low space. On these directions the original output weight \(I-L_\rho\) has norm at most \(T^{-1/2}/G^2\). This extra deletion costs \(O(T^{1/4}/G^2)\). Here \(S_o=\Lambda^2\), \(S_i=K\Lambda^2K\), and the higher exceptions stay in the orthogonal high spaces of these original operators.

The auxiliary \(U\) is used for the rank bound. Every projection and central power in the reduced test uses the original \(C\); the mean, normalized Schur solve and matching activity retain their actual definitions. This reduction has no centered-mass premise. The signed joint estimate on the remaining pairings is open.
