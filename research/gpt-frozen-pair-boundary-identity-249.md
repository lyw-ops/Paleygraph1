# R249 reciprocal boundary responses for the frozen hard mask

The true endpoint energy is comparable to the regularized two-column Gram of the frozen undamped pencil across the full \(E=O(T)\) range. Extending the hard mask to an involution gives two positive sector boundary inverses that are exact scalar reciprocals as matrices. This yields a criterion using one positive variational trial in each sector, with the actual stationary factors supplying the comparison scale. The prime-uniform improvement of those trials remains open. [R249 mission](../coordination/missions/round-249/frozen-pair-boundary-identity.md)

## Positive update at the genuine hard endpoint

Use counting norms at the true zero-floor endpoint \(t_*=\frac12\log(4T+1)\) through primes \(p\equiv1\bmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=(4T+1)^{-1}\), \(\delta=(1-r)/(1+r)\), and \(\gamma=1-\delta\). Put \(j=\mathbf1/\sqrt n\), \(P=I-jj^{\mathsf T}\), and \(q=Pe_0\). The stationary pair is \(w=\delta Ku\), \(u_i=|w_i|\) off the mark, and \(u_0=(w_0^2+4)^{1/2}\). Write \(E=\|w\|^2\) and \(g=\langle j,u\rangle/2\). Set \(D_0=w_0/u_0\), \(D_i=\operatorname{sgn}w_i\) off the mark, and assign either sign consistently at any bulk zero. The formulas apply on the whole centered space. With an even zero assignment they also apply on its inversion-even subspace.

On \(\operatorname{ran}P\), the Paley operator \(K\) is an involution. Use
\[
 F=PDP,\qquad v=PDj,\qquad \varepsilon=1-D_0^2=4/u_0^2,\qquad
 V=[\sqrt{\varepsilon}\,q,v],\qquad L=K-F,\qquad A_\delta=K-\delta F .
\]
The actual mask stays fixed in all these definitions. The defect identity is \(I-F^2=VV^{\mathsf T}\) on the centered space. R248 proves \(\varepsilon\asymp1\), \(g\asymp1\), \(E=O(T)\), and
\[
 A_\delta w=(4\delta/u_0)q,\qquad
 A_\delta^{-1}v=\frac{Kw-(1-\delta^2)A_\delta^{-1}w}{2\delta^2 g}.
\]
The natural singular bound \(\|A_\delta x\|\ge\gamma\|x\|\) gives \(\|A_\delta^{-1}v\|\lesssim\sqrt E\). Also \(\tfrac12 A_\delta^{-2}\preceq (A_\delta^2+\gamma^2 I)^{-1}\preceq A_\delta^{-2}\). In particular the full actual Gram \(H_\delta=V^{\mathsf T}(A_\delta^2+\gamma^2I)^{-1}V\) satisfies
\[
 \frac{E}{8\delta^2}\le (H_\delta)_{11}\le \frac{E}{4\delta^2},
 \qquad \|H_\delta\|\asymp E .                                      \tag{1}
\]
[R248 mark and mean formulas](gpt-hard-root-schur-reduction-248.md#hard-endpoint-identities)

Direct expansion gives the exact positive update
\[
 \boxed{\quad A_\delta^2+\gamma^2 I=2\gamma^2I+\delta L^2+\delta\gamma VV^{\mathsf T}.\quad}
                                                                    \tag{2}
\]
Let \(\eta^2=2\gamma^2/\delta\), \(\mathcal J_\eta=V^{\mathsf T}(L^2+\eta^2 I)^{-1}V\), and \(J=\delta^{-1}\mathcal J_\eta\), the Gram in \(\texttt{cand:frozen-undamped-defect-gram}\). Applying the positive update to the two columns gives
\[
 H_\delta=J(I_2+\delta\gamma J)^{-1}.                                \tag{3}
\]
For example, with \(B=2\gamma^2 I+\delta L^2\) one has \((B+\delta\gamma VV^{\mathsf T})B^{-1}V=V(I_2+\delta\gamma J)\). This proves (3) without an independence assumption on the columns.

The comparison in (3) is two-sided even at the upper end of the actual energy range. Indeed,
\[
 LK+KL=L^2+VV^{\mathsf T}.
\]
For \(\Pi_a=\mathbf1_{\{|L|\le a\}}(L)\) this gives
\(\|\Pi_a V\|^2\le2a\) by compressing the identity and bounding \(\|\Pi_a L\|\le a\). In particular the exact zero space has no mass in either defect column. The part of \(\mathcal J_\eta\) with \(|L|\le\eta\) has norm at most \(2/\eta\). For \(2^k\eta<|L|\le2^{k+1}\eta\) it has norm at most \(4/(2^k\eta)\). Thus \(\|\mathcal J_\eta\|\le10/\eta\), and \(\delta\gamma\|J\|=\gamma\|\mathcal J_\eta\|\le10\gamma/\eta\le10/\sqrt2\). The same summation from any \(a\ge\eta\) bounds the part with \(|L|>a\) by \(O(a^{-1})\). Equations (1) and (3) now give
\[
 \boxed{\quad \|\mathcal J_\eta\|\asymp\|J\|\asymp E .\quad}           \tag{4}
\]
All constants are absolute. This also gives a high-input cutoff \(a=r^{1/2-\theta}\) for each fixed \(0<\theta<1/2\) at the scale \(o(\sqrt T)\). The zero-space orthogonality and high cutoff do not supply a uniform bound on the remaining small nonzero spectrum.

## Two auxiliary directions and positive sector reciprocity

Extend the real \(n\)-coordinate space by one coordinate and put
\[
 \widetilde D=
 \begin{pmatrix}
  D&\sqrt{\varepsilon}\,e_0\\
  \sqrt{\varepsilon}\,e_0^{\mathsf T}&-D_0
 \end{pmatrix},\qquad
 \widetilde K_s=\operatorname{diag}(K+sjj^{\mathsf T},s),\qquad
 \widetilde A_s=\widetilde K_s-\widetilde D,\quad s\in\{+1,-1\}.
\]
Both \(\widetilde D\) and \(\widetilde K_s\) are symmetric involutions. On the marked two-coordinate block of \(\widetilde D\) this follows from \(D_0^2+\varepsilon=1\). Let \(Q:\mathbb R^2\to\mathbb R^{n+1}\) have orthonormal columns \((0,1)\) and \((j,0)\) in that order, and let \(\mathcal C=\operatorname{ran}Q\). On \(\operatorname{ran}P\oplus\mathcal C\) the block representation of \(\widetilde A_s\) is
\[
 \widetilde A_s=
 \begin{pmatrix}L&-V\\-V^{\mathsf T}&sI_2-B_{\mathcal C}\end{pmatrix},
 \qquad B_{\mathcal C}=Q^{\mathsf T}\widetilde D Q .
\]
For any \(\eta>0\) define
\[
  R_s=Q^{\mathsf T}(\widetilde A_s-i\eta I)^{-1}Q,\qquad
  U_s=Q^{\mathsf T}(\widetilde A_s^2+\eta^2 I)^{-1}Q .
\]
The two \(U_s\) are real positive definite. Let \(\Pi_s\) denote the projection to the sign-\(s\) subspace \(\mathcal V_s\) of \(\widetilde K_s\). It contains \(\mathcal C\). The square \(\widetilde A_s^2=2I-\widetilde K_s\widetilde D-\widetilde D\widetilde K_s\) commutes with \(\widetilde K_s\) and on \(\mathcal V_s\) is \(2\Pi_s(I-s\widetilde D)\Pi_s\). In particular \(U_s\) comes from the inverse of that positive sector compression plus \(\eta^2 I_{\mathcal V_s}\). Also \(\Pi_s\widetilde A_s\Pi_s=s\widetilde A_s^2|_{\mathcal V_s}/2\). Applying \((\widetilde A_s-i\eta I)^{-1}=(\widetilde A_s+i\eta I)(\widetilde A_s^2+\eta^2 I)^{-1}\) on the two boundary columns gives
\[
 R_s=\tfrac{s}{2}I_2+(i\eta-s\eta^2/2)U_s .                         \tag{5}
\]
Here and below \(\operatorname{Im}\) is the Hermitian imaginary part. Schur inversion on the centered block gives
\[
\begin{aligned}
 R_s^{-1}
 &=sI_2-B_{\mathcal C}-i\eta I_2
       -V^{\mathsf T}(L-i\eta I)^{-1}V,\\
 R_+^{-1}-R_-^{-1}&=2I_2,\qquad
 -\eta^{-1}\operatorname{Im}R_s^{-1}=I_2+\mathcal J_\eta .
\end{aligned}                                                       \tag{6}
\]
The invertibility of these Schur blocks follows from \(\eta>0\) and the definiteness of their negative imaginary parts.

Inserting \(I_2-2R_+=(\eta^2-2i\eta)U_+\) from (5) into \(R_-=(I_2-2R_+)^{-1}R_+\) yields
\[
 R_-=\frac{1}{2(\eta^2-2i\eta)}U_+^{-1}-\frac12 I_2 .
\]
Its imaginary part is \(\eta U_-\) by (5), so
\[
 \boxed{\quad U_+U_-=\frac{1}{\eta^2(4+\eta^2)}I_2 .\quad}            \tag{7}
\]
The positive matrices therefore have a simultaneous real orthonormal eigenbasis. In that basis let \(u_{s,i}\), \(i=1,2\), be their matched eigenvalues. By (5) and (6), \(I_2+\mathcal J_\eta\) is diagonal there as well. Its eigenvalue in direction \(i\) is
\[
 \frac{u_{s,i}}{(1-\eta^2u_{s,i})^2/4+\eta^2u_{s,i}^2}\qquad
 \text{for either sign } s .
\]
Choose the sign with \(u_{s,i}=m_i=\min(u_{+,i},u_{-,i})\). From (7), \(m_i\le[\eta^2(4+\eta^2)]^{-1/2}\). For \(0<\eta\le1\) this bounds the denominator between \(1/16\) and \(1/2\). Consequently
\[
 1+\|\mathcal J_\eta\|\asymp \max_{i=1,2}\min(u_{+,i},u_{-,i}).
                                                                    \tag{8}
\]
At the genuine scale \(\eta^2=2\gamma^2/\delta\), (4) identifies (8) with \(1+E\). In particular the condition that both joint directions have smaller eigenvalue \(o(\eta^{-1/2})\) is equivalent to the endpoint energy estimate.

There is also a signed real boundary formula. Define
\[
 C_\eta=B_{\mathcal C}
       +V^{\mathsf T}L(L^2+\eta^2 I)^{-1}V .
\]
Equation (6) reads \(R_s^{-1}=sI_2-C_\eta-i\eta(I_2+\mathcal J_\eta)\). By (5) its real and imaginary parts are functions of \(U_s\), so \(C_\eta\) and \(\mathcal J_\eta\) commute. In a common eigenvector let \(c\) be the eigenvalue of \(C_\eta\) and \(d\) that of \(I_2+\mathcal J_\eta\). Matching \(\operatorname{Re} R_s=s(I_2-\eta\operatorname{Im}R_s)/2\) from (5) with \((s-c-i\eta d)^{-1}\) gives
\[
 2(s-c)=s\big((s-c)^2+\eta^2d^2-\eta^2d\big).
\]
Consequently
\[
 I_2-C_\eta^2=\eta^2(I_2+\mathcal J_\eta)\mathcal J_\eta\succeq0.      \tag{8a}
\]
At each fixed prime and fixed mask the exact zero-space orthogonality above gives \(C_\eta\to C_0=B_{\mathcal C}+V^{\mathsf T}L^\dagger V\) and bounded \(\mathcal J_\eta\) as \(\eta\downarrow0\), where \(L^\dagger\) is the inverse on \((\ker L)^\perp\), extended by zero. In particular \(C_0^2=I_2\) in that fixed-field limit. Along the prime sequence at the genuine regularization the criterion \(\|\mathcal J_\eta\|=o(\eta^{-1/2})\) is equivalent to \(\|I_2-C_\eta^2\|=o(\eta)\) by (8a). The signed estimate \(\|C_\eta-C_0\|=o(\eta)\) would suffice by \(\|C_\eta\|,\|C_0\|\le1\). The fixed-field limit gives no uniform rate for either signed bound.

## Separate trial in each sign space

There is a useful criterion that needs only the largest eigenvalue of each positive inverse. Write \(A_s=(u+sw)/2\) for the actual nonnegative stationary factors. The extended vector \(Y_s=(A_s,s)\) lies in the exact sign-\(s\) subspace of \(\widetilde D\). Off the mark this follows from the hard complementarity, and in the root block it follows from \(A_s(0)=u_0(1+sD_0)/2\) and \(u_0\sqrt{\varepsilon}=2\). The projected vector \(X_s=\Pi_sY_s\) has
\[
 Q^{\mathsf T} X_s=(s,g),\qquad
 \|X_s-Y_s\|=\|P_{-s}A_s\|=r\|P_{-s}A_{-s}\|,
 \quad P_{-s}=(P-sK)/2 .
\]
The last identity follows from \(w=\delta Ku\), and \(\|A_s\|^2\lesssim1+E\). Let \(\mathcal P_{D,-s}=(I-s\widetilde D)/2\) be the exact opposite sign projection of the extended mask. The positive cost on \(\mathcal V_s\) is
\[
 \langle x,(\widetilde A_s^2+\eta^2 I)x\rangle
       =\eta^2\|x\|^2+4\|\mathcal P_{D,-s} x\|^2,\qquad x\in\mathcal V_s .
\]
At \(X_s\), the second term is at most \(4\|X_s-Y_s\|^2\), giving total cost \(O(\eta^2(1+E))\) at the genuine regularization. Positive Cauchy–Schwarz gives the more precise matrix inequality
\[
 U_s\succeq
 \frac{(s,g)^{\mathsf T}(s,g)}
      {\eta^2\|X_s\|^2+4\|\mathcal P_{D,-s}X_s\|^2} .
\]
In this display \((s,g)\) is a row, so the numerator is a two-dimensional column–row product. In particular, \(\lambda_{\max}(U_s)\gtrsim[\eta^2(1+E)]^{-1}\gtrsim\eta^{-1}\) for both signs, using \(E=O(T)\).

Set \(c_\eta=[\eta^2(4+\eta^2)]^{-1}\) and let \(a\le b\) be the eigenvalues of \(U_+\). Then the matched eigenvalues of \(U_-\) are \(c_\eta/a,c_\eta/b\). The two upper eigenvalue lower bounds imply \(a\lesssim\sqrt{c_\eta}\) and \(c_\eta/b\lesssim\sqrt{c_\eta}\). Hence
\[
 \max_i\min(u_{+,i},u_{-,i})
 \asymp \max(a,c_\eta/b)
 =\max_{s=\pm1}\lambda_{\min}(U_s).
\]
For instance \(\min(a,c_\eta/a)\asymp a\) under \(a\lesssim\sqrt{c_\eta}\), and the same reasoning applies to \(c_\eta/b\). Therefore along the genuine family
\[
\begin{aligned}
 E=o(\sqrt T)
 &\quad\Longleftrightarrow\quad
 \max_s\lambda_{\min}(U_s)=o(\sqrt T)\\
 &\quad\Longleftrightarrow\quad
 T^{-3/2}\lambda_{\max}(U_s)\longrightarrow\infty
       \quad\text{for both }s .                                    \tag{9}
\end{aligned}
\]
Indeed (7) compares the minimum in one sign to \(c_\eta\) divided by the maximum in the other, and \(c_\eta\asymp T^2\). The positive variational identity
\[
 \lambda_{\max}(U_s)=
 \sup_{0\ne x\in\mathcal V_s}
 \frac{\|Q^{\mathsf T}x\|^2}{\eta^2\|x\|^2+4\|\mathcal P_{D,-s}x\|^2}
\]
follows by applying the square root of the positive sector operator to the trial vector. Thus an equivalent constructive condition for endpoint energy is a real trial in each sign space with \(\|Q^{\mathsf T}x\|=1\) and cost \(o(T^{-3/2})\). The canonical trials above give the comparison cost \(O(T^{-2}(1+E))\).

These exact comparisons retain the original D2 transfer from \(E=o(\sqrt T)\) to the credited squared tail \(o(n^{7/6})\) at every fixed positive threshold, with \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and original floor \(1/T\). The arithmetic gain in (9), or equivalently in the frozen undamped Gram, remains open through eligible primes. No numerical data or ordered nonzero-frequency pairing enter the proof. [R248 transfer through R227 and R220](gpt-hard-root-schur-reduction-248.md#positive-base-and-exact-correction)
