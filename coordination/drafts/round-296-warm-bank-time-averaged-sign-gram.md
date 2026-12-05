# A time-averaged sign Gram for the original warm bank

Use the genuine R294–R295 qualifying family, the original centered warm quotient, both gathered windows, and the original signed bank probe on each whole period-\(e\) grid. Work at every sufficiently large fixed \(M\) before taking the outer limit. Keep the signed spatial Gram, the gated warm debit, and the complete pooled credit. This draft gives an additional restriction on the already retained recent work. It awaits independent review. [Original warm adjoint](../../research/gpt-independent-audit-294.md#centered-warm-evolution-and-the-new-estimates) · [Recent heights in the physical orbit](../../research/gpt-independent-audit-295.md#what-r295-proves-about-recent-sites)

## The original probe has little power in the opposite sector on a signed class

Write \(Q_s=K\lambda_{s+1}\), \(D_s=\operatorname{diag}d_{s,C}\), and \(E_s=\lambda_{s+1}-D_sQ_s\), suppressing \(e\) in one grid. Let \(P_\pm\) be the restrictions of the two nonconstant Paley projectors to the **whole** grid, including all the proper-divisor modes. The injection has its original exact order. The adjoint can mix orders on the grid because \(D_s\) is diagonal in class coordinates. Put \(q_s^\pm=P_\pm Q_s\). Then
\[
 Q_s=q_s^++q_s^-,\quad
 KQ_s-D_sQ_s=E_s-J_0\lambda_{s+1}=(I-D_s)q_s^+-(I+D_s)q_s^- ,
\]
where \(J_0\) projects onto constants. On each class the exact square identity is
\[
 |(KQ_s-D_sQ_s)(C)|^2+(1-d_{s,C}^2)|Q_s(C)|^2
 =2(1-d_{s,C})|q_s^+(C)|^2+2(1+d_{s,C})|q_s^-(C)|^2.                \tag{1}
\]
This follows by expanding the two squares and canceling the mixed term. It also holds at unit slopes and at ties. The midpoint identity for the original adjoint bounds, in squared time-counting norm, the defect \(E\), the constant \(J_0\lambda\), and \(\sqrt{1-D^2}\,Q\) by \(O(B_e^2)\). Apply the identity for each single injection and sum by the time-space triangle inequality, with \(\sum_j\|b'_{e,j}\|_2\le B_e\). The exact increment \(\lambda_s-\lambda_{s+1}=b'_s-E_s/2\) gives the same bound for the squared single-step changes of \(Q\). Thus if \(R_{\sigma,e,t}\) is the diagonal indicator of \(\{\sigma d_{e,t,C}\le0\}\),
\[
 \sum_{s,\sigma}\|R_{\sigma,e,s}q^\sigma_{e,s}\|_2^2\ll B_e^2,
 \qquad
 \sum_{s<m-1,\sigma}\|q^\sigma_{e,s+1}-q^\sigma_{e,s}\|_2^2\ll B_e^2 .   \tag{2}
\]
All norms count physical sites. Both sectors count a tie as disallowed. [Midpoint defect with the original injections](round-296-warm-bank-adjoint-slope-variation.md)

## Average the sign masks through a neighborhood of each time

For \(J\ge1\) put \(W_s=[s-J,s+J]\cap[0,m)\) on the integer grid, and on \(\operatorname{ran}P_\sigma\) form
\[
 G_{\sigma,e,s}(J)
   =P_\sigma\frac{1}{|W_s|}\sum_{t\in W_s}R_{\sigma,e,t}P_\sigma ,
 \qquad L_{\sigma,e,s}=\mathbf1_{[0,\gamma]}(G_{\sigma,e,s}(J)),\quad
 0<\gamma<1 .                                                           \tag{3}
\]
Use the zero projector when the sector is empty. The projection in (3) is on the sector itself. The complementary zero eigenvalues outside the sector do not enter it.

Indeed \(\|R_{\sigma,e,t}q_s^\sigma\|_2^2\le
2\|R_{\sigma,e,t}q_t^\sigma\|_2^2+2\|q_s^\sigma-q_t^\sigma\|_2^2\).
The first term, averaged over \(W_s\) and summed in \(s\), costs \(O(B_e^2)\): each \(t\) occurs in at most \(\min(m,2J+1)\) windows, and each window has length at least \(\min(m,J+1)\). For the second term, the square of a displacement in a window is bounded by \(J\) times the sum of the squared adjacent increments on that window. Every increment occurs in at most \(2J+1\) windows. By (2) and the spectral cutoff,
\[
 \sum_{e,s,\sigma}
   \|(I-L_{\sigma,e,s})q^\sigma_{e,s}\|_2^2
 \ll \frac{(J+1)^2}{\gamma}\sum_e B_e^2.                                 \tag{4}
\]
This permits a cutoff based on the whole time-dependent collection of quotient masks and requires no new injection or changed adjoint.

For the actual signed recent term take the lifted class average \(a_{e,s}\) of the surviving recent heights with their original R295 secant weights. The raw coefficient \(\sum_C Q_{e,s}(C)\sum_{i\in C}\omega_i |y_s(i)|\) is exactly \(\langle Q_{e,s},a_{e,s}\rangle\). Jensen on every grid, \(0\le\omega_i\le1\), and the physical R295 recent-height estimate from \(D_*=\lfloor T/(k^2h^8G^4)\rfloor\) give
\(\sum_{e,s}\|a_{e,s}\|_2^2\ll k h^4D_*^{-1/2}\), where \(h=\lceil G\rceil\) and \(k\) is the retained order count. One may first restrict to the temporally stable cells from the preceding draft. The same estimate applies to the lifted actual decrement of the minimum for any additional recent deletion. Consequently the signed recent term differs from
\[
 \boxed{\displaystyle
 \sum_{e,s,\sigma}
  \langle q^\sigma_{e,s}, L_{\sigma,e,s}P_\sigma a_{e,s}\rangle}
                                                                         \tag{5}
\]
by \(O_M((J+1)\sqrt{k}h^2D_*^{-1/4}/\sqrt{\gamma})\). For example take \(\gamma=G^{-2}\) and \(J=\lfloor \sqrt{\gamma}N D_*^{1/4}/(G\sqrt{k}h^2)\rfloor\). This tends to infinity, is \(T^{1/2-o(1)}\), and gives \(O_M(N/G)\). The transfer uses the original \(Q\), both signs and the actual source weights. The remaining (5) is signed; a sufficient absolute payment would be \(\sum_{e,s,\sigma}\|L_{\sigma,e,s}P_\sigma a_{e,s}\|_2^2=o_M(N^2/T)\), by \(\sum_e B_e^2=O_M(1)\) and \(m=O(T)\). Neither this sufficient condition nor its signed counterpart has been proved here.

## A finite spatial test for removing a sector at a time

Let \(A_{\sigma,e,s}\) be the set of classes where the compatible-sign fraction in \(W_s\) exceeds \(\rho\), with \(0\le\rho<1\). Let \(J_A\) have the orthonormal lifted class indicators \(\sqrt{e/n}\,\mathbf1_C\) on that set as columns. For every \(f\in\operatorname{ran}P_\sigma\),
\[
 \langle f,G_{\sigma,e,s} f\rangle
 \ge (1-\rho)\|(I-J_AJ_A^*)f\|_2^2
 \ge (1-\rho)(1-\|J_A^*P_\sigma J_A\|)\|f\|_2^2 .                        \tag{6}
\]
On the complement each class has at least \(1-\rho\) disallowed fraction, proving the first inequality. The last one uses the equality of the two squared operator norms for the compression. For the empty class set the compressed norm is zero. The compressed matrix is explicit,
\[
 (J_A^*P_\sigma J_A)_{c,d}
   =\frac1e\sum_{\substack{1\le u<e\\s(un/e)=\sigma}}
                \exp(2\pi\mathrm i u(c-d)/e),
\]
where \(s\) is the genuine Paley symbol. Any gap in (6) strictly above \(\gamma\) gives \(L_{\sigma,e,s}=0\), so that entire sector at that time can be omitted in (5) with the aggregate error already stated. Even under constant unit slopes on every class, a sector can have such a gap. For instance on an even two-class grid with only the negative parity mode, stable slopes \((-1,1)\) put exactly half of its squared mass on a disallowed class. Its Gram eigenvalue is \(1/2\). The temporal-variation deletion alone selects no cells in that model.

The actual Paley gaps depend on the signs from the original warm trajectory and can vary by order and time. Persistent minority work and the original comparison \(L-e_J[\tau]-\sum_{s<b}w_s\) still enter the first gate. [Complete signed comparison](../../research/gpt-signed-recent-warm-increments-295.md)

## Finite replay

At \(p=181\), the genuine period-six symbol is \((0,+,-,-,-,+)\). An illustrative test vector uses both of these nonconstant sectors. The 1024-bit Arb replay verifies (1) on all 108 period-six class-times of the genuine warm trajectory. It also checks (1) with the actual forward-reconstructed probe of the previously enlarged parity bank. In that enlarged bank, the exact sign-count Gram for the negative parity mode has eigenvalue above the illustrative cutoff \(1/4\) at all 18 times for each of the radii 1, 4 and 8. The weighted Gram identity and (6) are checked against the original reconstructed probe, and the constant unit-slope parity example has eigenvalue \(1/2\) exactly. The prescribed bank is empty at this prime. These controls verify the sector and window calculations. [Replay script](round-296-warm-bank-time-averaged-sign-gram-check.py)
