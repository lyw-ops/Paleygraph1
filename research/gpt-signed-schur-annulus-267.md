# R267 · Signed Schur weights and the centered marked resolvent

## Verdict

**Hold \(\texttt{cand:delayed-window-negative-tail}\).** There is a uniform payment for part of the genuine, exterior-tested Schur score. Normalizing the imaginary part of its intermediate inverse separates a term with weight \(1/(1+\kappa^2)\) from one with weight \(\kappa/(1+\kappa^2)\). At the critical inverse cutoff \(b_*=T^{3/4}G\), the first term on \(|\kappa|>\sqrt{b_*}\), and the second on \(|\kappa|\le b_*^{-1}\) or \(|\kappa|>b_*\), together cost \(O(T^{1/4}/G)\). These are eigenvalues of an intermediate matrix of dimension at most two. The price applies with the genuine prime weights and follows from the block structure. The retained contributions have no proved domination by the signed slack. The two bound primes have a single intermediate mode with \(\kappa\) near zero and a positive signed correction.

For the **same true mean**, the centered binary calculation gives a stronger conditional price. Put \(s_c=|\alpha_\rho|\) for the smoothed constant mass parameter of the supplemental draft. A sufficient hypothesis now allows \(s_c\gtrsim T^{-1/6}\), imposes no smallness on the marked boundary overlap, and tests only a signed real spectral moment of \(r=q^\mathsf T R_cq\) on the intermediate band in (13) below. The exact zero pole, a full neighborhood of zero, and the outer spectrum have a quantitative price in the bound. No size bound on \(\operatorname{Im}r\) is required. The improvement comes from an exact cancellation of the two centering terms proportional to \(n^{-1/2}\), followed by the resolvent norm identity on the actual marked row. The spectral payment here is in an upper bound for the mean. Deleting a band inside the marked inverse would change that inverse. The scalar hypotheses have not been established uniformly on the qualifying primes, and even a payment of the whole mean leaves the annulus at \(Z+E_v\).

This is a sole-investigator assessment, pending independent review.

## Prime ledger

Fix \(\eta>0\) through primes \(p\equiv1\bmod4\), with \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ s_t=3T,\ d=b-a,\ m=d-1,\ I=\{l,\ldots,b-1\}\). Norms count sites. The real symmetric prime convolution \(K\) has symbol \(\chi_p(1-g_*^{2k})\) and satisfies \(K^2=P=I_n-jj^\mathsf T,\ j=\mathbf1/\sqrt n\). Use the two zero starts and midpoint law \(x_{t+1}=(x_t+K\phi^0(x_t))/2\) and its warm counterpart for \(z_t\), where \(\phi_i(t)=\sqrt{t_i^2+4w_i}\). Both marked weights are one, the cold bulk floor is zero and the warm bulk floor is \(1/(nT)\). Let \(c_t=(z_t+\phi^w(z_t))/2,\ \theta=\eta d/\sqrt n\). The hinge is zero at the root and equals \([-x_b-|x_a|-\sum_I c_t-\theta]_+\) on the bulk. Write \(H\) for its norm, \(v\) for its normalization (zero for \(H=0\)), and \(w=Pv\). Use \(\delta_t=x_{t+1}-x_t\) including the outgoing \(\delta_b\). The signed debit is
\[
 Z=\theta\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,\qquad
 E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle .
\]
All \(d\) threshold units and \(m\) warm activations enter. The prefix and \(E_v\) both retain their signs.

The actual bulk signs in \(M=M_b\) take minus on terminal ties by inversion atom. At the marked site \(e=e_0\), \(M(0)=x_b(0)/\sqrt{4+x_b(0)^2}\). On the centered space use \(C=KPMP,\ A=(I+C)/2,\ L=K-PMP,\ Q=K+jj^\mathsf T,\ \Lambda=LQL=K(I-C)^2\), extending the pencil by zero at \(j\). Put \(G=\log(2+T),\ \tau=G/\sqrt T,\ L_t=t^2(\Lambda^2+t^2 I)^{-1},\ u=\delta_{s_t}\), and \(Y=\delta_b-A^T u\), with \(T\) an exponent. With \(f=\phi^0(x_b),\ \mu=j^\mathsf T f/2,\ h=PMj\), the actual three scores are
\[
\begin{split}
 \mathcal A_c&=-m\!\!\sum_{\substack{0\le i\le T\\|i-T/2|\le\sqrt{T\log T}}}
 2^{-T}\binom Ti\langle C^i K L_\tau K u,L_\tau(I-L_\rho)w\rangle,\\
 \mathcal M&=m\mu\langle h,L_\rho w\rangle,\qquad
 Y_s=-m\langle Y,(I-L_\rho)w\rangle .
\end{split}
\]
The R265–266 reduction gives \(H=\mathcal A_c+\mathcal M+Y_s-Z-E_v+O(T^{1/4}/G+T^{-5/4})\). The tested subclass has \(E_b=\|x_b\|^2\asymp\sqrt T\), honest empty visits (no strictly positive cold height on the hinge support throughout \(I\)), and \(m\|Y\|=o(T^{1/4})\) or an absolute payment of that order on \(Y_s\). A partial payment leaves the other stream on this same receiver. Honest visits impose no restriction on switches at all other donors.

| Branch | \(\rho\) | \(\rho_0\) | exterior Gram cutoff \(\gamma\) | full real inverse cutoff \(b_*\) |
|---|---|---|---|---|
| \(E_b\asymp\sqrt T\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) | \(T^{3/2}G^2\) | \(T^{3/4}G\) |
| \(\sqrt T\ll E_b\le8T\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) | \(T^{3/2}G^4\) | \(T^{7/8}G\) |

The inner filter is the full one at \(\rho\); the prior price at \(\rho_0\) concerns the complete smaller-radius outgoing score. The scalar estimates below use the critical row only. The higher-energy comparison retains its own radii and activity. Small energy follows from \(H\le\sqrt{E_b}\).

## The two exterior tests and the signed Schur spectrum

Use the R266 physical columns \(V=[j,y,q,L_0Qy,L_0Qq]\), where \(D\) is binary with positive marked entry, \(L_0=Q-D,\ y=PDj,\ q=Pe,\ \Lambda_0=L_0QL_0\). Set \(R_0=(\Lambda_0-i\rho I)^{-1}\) and \(R=(\Lambda-i\rho I)^{-1}\). Write \(\Lambda-\Lambda_0=V\Gamma_0V^\mathsf T,\ \mathscr H=\operatorname{Im}(V^\mathsf T R_0V)\). On \(S_H=(\ker V)^\perp\) use \(U=\sqrt{\rho}R_0V\mathscr H^{-1/2},\ \Gamma=\mathscr H^{1/2}\Gamma_0\mathscr H^{1/2}\), and let \(J\) project onto \(\operatorname{ran}\Gamma\). The real symmetric normalized matrix there is \(B=\Gamma_{\rm ran}^{-1}+J\mathscr H^{-1/2}\operatorname{Re}(V^\mathsf TR_0V)\mathscr H^{-1/2}J\) restricted to the range. Then \(U^*U=I_{S_H}\) and \(\rho(R-R_0)=-U\mathcal K U^\mathsf T\) with \(\mathcal K=J(B+iI)^{-1}J\) zero-extended. Set
\[
 h'=h-(1-c_M)j,\quad c_M=j^\mathsf TMj,\quad \alpha=j^\mathsf T v,\quad
 M'_0=m\mu\rho\,\operatorname{Im}(h'^\mathsf T R_0v),\qquad
 x=U^\mathsf T h',\quad z=U^\mathsf T v .
\]
The recentered mean is **exactly** \(m\mu(1-c_M)\alpha+M'_0-m\mu\operatorname{Im}(x^\mathsf T\mathcal K z)\). For \(D_g=\mathbf1_{(0,\gamma]}(\mathscr H)\), the true exterior tests are \(x_E=JD_gx,\ z_E=JD_gz\) on \(E=\operatorname{ran}(JD_g)\). Put \(D'=\operatorname{ran}\Gamma\ominus E\). R266 gives \(\dim D'\le2\); neither the definition of \(E\) nor the calculation below requires commuting projectors. Use \(A_E=B_{EE}+iI_E,\ A_D=B_{D'D'}+iI_{D'},\ W_c=B_{ED'}\). Zero-dimensional spaces have zero tested correction.

On \(D'\) define
\[
 D_{\rm eff}=A_D-W_c^\mathsf T A_E^{-1}W_c,\quad
 H_D=\operatorname{Im}D_{\rm eff}=I+W_c^\mathsf T(I+B_{EE}^2)^{-1}W_c,\quad
 K_D=H_D^{-1/2}\operatorname{Re}(D_{\rm eff})H_D^{-1/2},\quad
 J_D=H_D^{-1/2}W_c^\mathsf T A_E^{-1}.
\]
The identity \(J_DJ_D^*=I-H_D^{-1}\) proves \(\|J_D\|\le1\). Block inversion gives the exact restriction \(A_E^{-1}+\mathcal S\) of the **full inverse**, where
\[
 \mathcal S=J_D^\mathsf T(K_D+iI)^{-1}J_D.
 \tag{1}
\]
For each distinct real eigenvalue \(\kappa\) of \(K_D\), use its real orthogonal projector \(\Pi_\kappa\). Define \(t_\kappa=(J_Dx_E)^\mathsf T\Pi_\kappa(J_Dz_E)\). The two factors may be complex. The Schur score is
\[
 -m\mu\,\operatorname{Im}(x_E^\mathsf T\mathcal S z_E)
 =m\mu\sum_\kappa\frac{\operatorname{Re}t_\kappa-\kappa\operatorname{Im}t_\kappa}{1+\kappa^2}.
 \tag{2}
\]
Cauchy–Schwarz across the eigenspaces gives \(\sum_\kappa |t_\kappa|\le\|h'\|\|v\|=O(1)\). In (2) let \(S_{\rm ret}\) keep \(\operatorname{Re}t_\kappa\) for \(|\kappa|\le\sqrt{b_*}\) and the numerator \(-\kappa\operatorname{Im}t_\kappa\) for \(b_*^{-1}<|\kappa|\le b_*\), with the same denominator and multiplier. Every omitted weight has magnitude at most \(1/b_*\). Their combined price is \(O(m\mu/b_*)=O(T^{1/4}/G)\) on each branch, using \(\mu=O(1)\) and the inherited \(\mu=O(T^{1/8})\), respectively. The paid sectors may be empty. Also \(h'=-2P_Nj-(1-M(0))e/\sqrt n\) for the binary negative block \(N\). Its explicit marked exterior summand costs \(O(m\mu/\sqrt n)\) on any such sector by the same contractions, in particular \(O(T^{-1/2})\) at critical energy. This leaves both internal linear marked couplings in the inverse.

With \(S_{\rm ret}\) the precise remaining upper bound is
\[
 S_{\rm ret}\ \le\ Z+E_v-\mathcal A_c-m\mu(1-c_M)\alpha-M'_0
  +m\mu\operatorname{Im}(x_E^\mathsf T A_E^{-1}z_E)-Y_s+o(T^{1/4}).
 \tag{3}
\]
Use the actual central time sum above. The R266 external Gram price and the separate tail of \(F=\mathbf1_{[-b_*,b_*]}(B)\) are each \(O(T^{1/4}/G)\). Thus (3) uses the exact inverse before these new internal estimates and is equivalent at decision scale to the original doubly cut test. The R266 comparison with \(\mathcal K^\circ\), deleting just the prime coefficient \(-(1-M(0))^2/n\), costs \(O(T^{-1}G^3)\) and \(O(T^{-3/4}G^4)\) respectively between the two *original* cuts. The projectors of \(K_D\) in (2) arise after full block inversion and do not replace \(F\). A positive normalized limsup of the full excess on qualifying primes violates the required comparison there. We have no such sequence and no proof of (3).

## Centered binary pivot for the same mean

Hereafter use critical energy. Put \(\ell=1-M(0),\ d_0=n^{-1/2},\ L_c=PL_0P,\ R_c=(L_cQL_c-i\rho I)^{-1}\) on \(j^\perp\). Set \(a_m=L_cQq,\ k_0=q^\mathsf TQq=-1/n,\ r=q^\mathsf TR_cq,\ w_a=q^\mathsf TR_ca_m,\ r_a=a_m^\mathsf TR_ca_m\). Full-space centered pencil resolvents can also be used with centered tests. On \(j^\perp\), \(L=L_c+\ell qq^\mathsf T\), so the perturbation is \(\ell(a_mq^\mathsf T+q(a_m+\ell k_0q)^\mathsf T)\). With \(u_m=q^\mathsf TRw,\ z_m=q^\mathsf TQLRw\) the exact system is
\[
 \begin{pmatrix}A_m&\ell r\\ \ell(r_a-k_0)&A_m\end{pmatrix}
 \binom{u_m}{z_m}=
 \binom{q^\mathsf TR_cw}{a_m^\mathsf TR_cw},\qquad A_m=1+\ell w_a.
 \tag{4}
\]
Apply \(q^\mathsf T\) and \(a_m^\mathsf T\) to the resolvent identity and use \(q^\mathsf TQL=a_m^\mathsf T+\ell k_0q^\mathsf T\). In particular the lower left entry subtracts \(k_0\). The exact left row is
\[
 h^\mathsf TRw=y^\mathsf TR_cw-\ell\{(y^\mathsf TR_ca_m)u_m+
            (y^\mathsf TR_cq)z_m\}-\ell d_0 u_m .
 \tag{5}
\]
Multiplying its imaginary part by \(m\mu\rho\) gives the same \(\mathcal M\) as the recentered formula before (1). Here \(h\perp j\) and \(w=Pv\); in the full-space recentering \(L_\rho j=j\) produces the explicit constant. Hence a conditional estimate on (5) bounds the **sum** of the constant, baseline and full signed inverse contribution. It supplies no separate bound of that size for the Schur term or the annulus.

Let \(B_+\) denote the positive *coordinate* block of \(D\), containing \(e\), and \(N\) its negative block, containing the support of \(v\). For \(S=B_+,N\) write \(j_S=P_Sj,\ \xi_S(f)=j_S^\mathsf T R_0P_S f,\ r_S=\xi_S(j)\), abbreviating \(r_{B_+}=r_B,\ \xi_{B_+}=\xi_B\). Set \(t=\rho/4,\ \alpha_\rho=1-4r_N,\ s_c=|\alpha_\rho|,\ D_*=r_B(1-4r_N)+r_N,\ D_c=D_*/r_B\). Here \(r_B\ne0\) because \(j_{B_+}\ne0\). On the plus eigenspace of \(Q\), put \(F_+=\mathcal Q_+P_N\mathcal Q_+,\ \mathcal Q_+=(I+Q)/2\), and \(\omega=-it\,j^\mathsf T(F_+-itI)^{-1}\mathcal Q_+e\).

For clarity, the binary blocks are \(4P_N\mathcal Q_+P_N\) and \(-4P_{B_+}(I-\mathcal Q_+)P_{B_+}\). Transporting the first resolvent along \(P_N\mathcal Q_+\) gives \(4r_N=\int\lambda/(\lambda-it)\,d\sigma_j\) for the probability law of \(F_+\) at \(j\). On the positive coordinate block, transporting along \(P_{B_+}\mathcal Q_+\) uses \(\mathcal Q_+P_{B_+}\mathcal Q_+=I-F_+\) on the plus space and gives \(4r_B=-\int(1-\lambda)/(\lambda+it)\,d\sigma_j\). These identities include endpoints. Consequently
\[
 4r_B=1+(i/t-1)\bar\alpha_\rho,\quad
 4D_*=1-s_c^2+i s_c^2/t,\quad
 \xi:=\xi_B(e)=i\bar\omega/\rho,\quad
 |\omega|^2\le\operatorname{Re}\alpha_\rho\le s_c\le1.
 \tag{6}
\]
For the third identity use \(e=P_{B_+}e\) in the positive-block formula. The fourth follows from Cauchy–Schwarz and \(|-it/(\lambda-it)|^2=\operatorname{Re}[-it/(\lambda-it)]\). Also \(\beta=\xi_N(v)\) has \(|\beta|^2\le\|R_{0,N}j_N\|^2=-\operatorname{Im}\alpha_\rho/(16t)\), since \(\|v\|\le1\). These arguments use the actual support of \(v\).

For real full vectors let \(\xi(f)=(\xi_B(f),\xi_N(f))^\mathsf T\). The centered form equals
\[
 (Pf)^\mathsf TR_c Pg=f^\mathsf T R_0g+\xi(f)^\mathsf T H_c\,\xi(g),\qquad
 H_c=D_*^{-1}\begin{pmatrix}-\alpha_\rho&-1\\-1&4r_B-1\end{pmatrix}.
 \tag{7}
\]
Indeed \(L_cQL_c=P\Lambda_0P-yy^\mathsf T\) on \(j^\perp\). Imposing the constant constraint first subtracts the product of the two \(j\)-tests divided by \(r_B+r_N\); reinserting \(-yy^\mathsf T\) by the rank-one identity has denominator \(1-4r_Br_N/(r_B+r_N)\). Combining yields (7). In particular \(y^\mathsf TR_c Pf=Y_c\xi(f)\) with \(Y_c=(2r_N,-2r_B)/D_*\), \(y^\mathsf TR_cy=4r_N/D_c\). The positive imaginary parts and (6) keep these denominators nonzero.

## Exact cancellation at the marked row

Write \(g=(I-DQ)e,\ a_m=Pg+d_0y,\ r_e=e^\mathsf TR_0e\). Put \(t_1=(\bar\omega,-\omega)^\mathsf T/2,\ t_2=(-1,1)^\mathsf T/2\). Then \(\xi(g)=t_1+d_0t_2\). In fact \(g_{B_+}=-\Lambda_{0,B_+}e/2,\ g_N=Q_{NB_+}e\), and \(Q^2=I\) gives \(\Lambda_{0,N}Q_{NB_+}=-Q_{NB_+}\Lambda_{0,B_+}\). Using \(Qj=j\) gives the two entries \((\bar\omega-d_0)/2,(d_0-\omega)/2\).

The two short identities that improve the error are
\[
 t_2^\mathsf T H_c=-Y_c,\qquad y^\mathsf TR_cy-t_2^\mathsf T H_ct_2=-1.
 \tag{8}
\]
Thus the term linear in \(d_0\) cancels identically when (7) is applied to \(a_m\) twice, and its constant correction of order \(d_0^2\) is exactly \(-d_0^2\). In the binary part
\[
 g^\mathsf TR_0g=e^\mathsf TQe-i\rho\bar r_e-\rho^2\operatorname{Re}r_e/2 .
\]
For an eigenvalue \(\lambda\) of the positive-coordinate block of \(\Lambda_0\), the positive numerator is \(\lambda^2/4\) and the opposite-block numerator is \(1-(1+\lambda/2)^2\), with denominators \(\lambda-i\rho,-\lambda-i\rho\) respectively. This follows from \(Q_{NB_+}^\mathsf T Q_{NB_+}=I-Q_{B_+B_+}^2\), and summing gives the displayed identity even on the kernel. Since \(e^\mathsf TQe=k_0+d_0^2\), (7)–(8) yield
\[
\begin{split}
 r&=r_e-\alpha_\rho\xi^2/D_*,\qquad
 w_a=-(1+i\rho r)/2+\xi\omega/(2D_*),\\
 r_a-k_0&=-i\rho\bar r_e-\rho^2\operatorname{Re}r_e/2+t_1^\mathsf T H_c t_1\\
 &=-i\rho\bar r-\rho^2\operatorname{Re}r/2
   +\frac{|\omega|^2}{2D_*}
   +\frac{i\bar\alpha_\rho\omega^2}{2\rho|D_*|^2}.
\end{split}
\tag{9}
\]
For the mixed entry, \(e^\mathsf TR_0g=-(1+i\rho r_e)/2\) and the \(d_0\) part cancels by (8). In the last line, substitute \(r_e=r+\alpha_\rho\xi^2/D_*\), collect the \(\bar\omega^2,\omega^2,|\omega|^2\) terms and use (6). This identity removes the draft's \(O(n^{-1/2})\) error *before dividing the imaginary part by \(\rho\)*. For fixed \(s_c>c>0\) the remaining error relative to \(-i\rho\bar r\) is \(O_c(\rho)\). At the critical radius the former error allowance after division was of order \(\sqrt T G^2\), exactly the size relevant to the mean bound below.

## A weaker prime hypothesis and two paid spectral bands

Suppose \(s_c\ge cT^{-1/6}\) along the critical primes, for some fixed \(c>0\). Write \(X=\sqrt\rho\,|r|\) and \(\psi(X)=X/(1+X^2)\). Bounds below are uniform on this subclass. The prime column estimate \(\sqrt n\|Ke\|_\infty=O(1)\), \(\mu=O(1)\), and \(x_b+2\delta_b=Kf,\ \|\delta_b\|\ll T^{-1/4}\) give \(|x_b(0)|=O(1)\). Thus \(\ell\) and \(2-\ell\) are bounded below by positive constants. This use of prime flatness and the genuine orbit supplies the nondegeneracy of the true marked slope.

From (6), \(|D_*|\ge s_c^2/\rho,\ |r_B|\asymp s_c/\rho,\ |r_N|\le1/2\) for large \(T\). Equations (6), (9) and \(|r|\le1/\rho\) imply
\[
 \big|r_a-k_0+i\rho\bar r\big|\ll \rho/s_c^2,\qquad
 \|R_c a_m\|^2=\operatorname{Im}r_a/\rho
 \ \ll\ s_c^{-2}+[-\operatorname{Re}r]_+ .
 \tag{10}
\]
The last equality is the self-adjoint resolvent norm identity. Its sign is important. Large positive imaginary mass of \(r\) enters the stabilizing denominator in (4) without appearing in this row bound.

The additional term in \(w_a\) is \(i|\omega|^2/(2\rho D_*)\) with nonnegative real part. Thus \(\operatorname{Re}A_m\ge1-\ell/2\gg1\), and \(|\operatorname{Im}A_m|\ll\sqrt\rho X+\rho/s_c^3\) by \(|\operatorname{Re}D_*|\le1/4\). The determinant in (4) satisfies
\[
 \det=A_m^2+i\ell^2 X^2+O(\sqrt\rho\,s_c^{-2}X),\qquad
 |\det|\gg |A_m|^2+X^2 .
 \tag{11}
\]
Indeed \(\sqrt\rho/s_c^2=o(1)\) and \(\rho/s_c^3=o(1)\). The errors from replacing \(A_m^2\) by \((\operatorname{Re}A_m)^2\) and from (10) are \(o((\operatorname{Re}A_m)^2+X^2)\), uniformly even for growing \(X\). The positive real and positive imaginary leading terms give (11).

The first right hand entry of (4) is \(-\xi\beta/D_*\), of magnitude \(O(1/(s_c\sqrt\rho))\). The second is at most \(\|R_ca_m\|\) since \(\|w\|\le1\). Inverting the first row with (10)–(11) gives
\[
 \rho |u_m|\ll\sqrt\rho\{s_c^{-1}+\psi(X)\sqrt{[-\operatorname{Re}r]_+}\}.
\]
Also \(\rho |z_m|\ll\sqrt\rho\) directly from \(\|LRP\|\ll\rho^{-1/2}\): for \(N_1=I-C\) on \(j^\perp\), \(L=KN_1\), \(N_1^2=K\Lambda\), and \(\|N_1z\|\le2\|z\|/k+(k-1)\|N_1^2z\|/2\) by twice telescoping the contraction. Take \(z=RPz_0,\ k=\lceil\rho^{-1/2}\rceil\).

By (7)–(8) the three left rows in (5) are
\[
 y^\mathsf TR_cw=-2r_B\beta/D_*,\qquad y^\mathsf TR_cq=2r_N\xi/D_*,
 \qquad y^\mathsf TR_ca_m=-d_0+(r_B\omega+r_N\bar\omega)/D_* .
\]
Their magnitudes are \(O((s_c\rho)^{-1/2}), O(s_c^{-3/2}), O(s_c^{-1/2})\), respectively. Inserting the bounds in the exact row (5), including its separate \(d_0 u_m\) term, gives
\[
 |\mathcal M|
 \ll G^{-1}\{s_c^{-3/2}
      +s_c^{-1/2}\psi(X)\sqrt{[-\operatorname{Re}r]_+}\}.
 \tag{12}
\]
Here \(m\mu\sqrt\rho=O(1/G)\). For comparison, with a fixed lower bound on \(s_c\) the draft used \(G^{-1}(1+|r|/(1+\rho|r|^2))\). For instance (12) pays the mean for \(|r|=O(T^{5/6})\) at fixed \(s_c\), using \(\psi(X)\le\sqrt\rho|r|\). It also pays it for arbitrarily large imaginary part when \([-\operatorname{Re}r]_+=O(1)\). These are sufficient cases. A non-small overlap \(\omega\) is allowed.

For an explicit price at both ends let \(\nu_q\) be the spectral measure of \(L_cQL_c\) at \(q\) on \(j^\perp\), of mass \(\|q\|^2\le1\). Define
\[
 L_-=s_c T^{-5/2}G^{-2},\quad L_+=T^{-1/2}/(s_c G),\qquad
 R_{\rm mid}=\int_{L_-<|\lambda|<L_+}\frac{\lambda}{\lambda^2+\rho^2}\,d\nu_q(\lambda).
 \tag{13}
\]
On \(|\lambda|\ge L_+\), the absolute real moment is at most \(1/L_+=s_c\sqrt T G\). On \(|\lambda|\le L_-\), it is at most \((L_-/\rho)\operatorname{Im}r\), including a zero contribution at an exact zero atom. Consequently its product with \(\psi(X)^2\) is at most \((L_-/\rho^{3/2})X^3/(1+X^2)^2\le s_c\sqrt T G\). The inequality \([-(a+b)]_+\le[-a]_++|b|\) and subadditivity of the square root give
\[
 |\mathcal M|\ll \frac{T^{1/4}}{\sqrt G}
   +\frac{\psi(X)}{G\sqrt{s_c}}\sqrt{[-R_{\rm mid}]_+}.
 \tag{14}
\]
The \(s_c^{-3/2}/G\) contribution is \(O_c(T^{1/4}/G)\). Both discarded spectral bands are therefore paid at the indicated quantitative rate in (14). The full \(r\), including all its poles, is still used in \(X\). The middle moment is signed and may benefit from cancellation across the two sides of zero.

An explicit **sufficient prime condition** in addition to the original subclass is
\[
 s_c\gtrsim T^{-1/6},\qquad
 \psi(\sqrt\rho|r|)^2[-R_{\rm mid}]_+
       =o(s_c\sqrt T\,G^2).
 \tag{15}
\]
This replaces the supplemental requirement of fixed positive \(s_c\) and a small- or large-\(|r|\) regime. No necessity claim is made for (15). The genuine joint ledger then still needs
\[
 [\mathcal A_c+Y_s-Z-E_v]_+=o(T^{1/4}).
 \tag{16}
\]
Only a matching payment absorbs \(Y_s\). In the R266 coordinates (15) gives cancellation of \(m\mu(1-c_M)\alpha+M'_0-m\mu\operatorname{Im}(x_E^\mathsf T A_E^{-1}z_E)+S_{\rm ret}\) up to \(o(T^{1/4})\), by (1)–(3) and the exterior price. This identifies exactly how the scalar result enters the Schur comparison. Condition (15) alone supplies no sign for (16).

## Finite prime evidence and next decision

Use exactly the two primes selected in R265 and R266, \(p=53,181\), generator \(2\), \(\eta=119/1000\), and the critical-radius prescription. Both have strictly negative visits on the hinge support at every time in \(I\), with supports \(\{3,23\}\) and \(\{26,64\}\). In both computations \(S_H=\operatorname{ran}\Gamma=\mathbb R^5,\ \dim D'=1\); \(\sqrt{T\log T}>T/2\) includes every binomial index. Displayed values are rounded from outward enclosures. The finite slack is the right side of (3) before its asymptotic error, with the **signed** outer and inner finite remainders subtracted. The comparison here uses the full intermediate mode, and \(t_\kappa\) includes both original exterior weights.

| \(p\) | \(\kappa\) | \(\lVert J_D x_E\rVert\) | \(\lVert J_D z_E\rVert\) | \(\operatorname{Re}t_\kappa\) | \(\operatorname{Im}t_\kappa\) | signed Schur | finite slack |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 53 | .03163580 | .70085168 | .24175039 | .16934040 | .00554523 | 1.69042239 | 1.17373808 |
| 181 | .00859419 | .66581893 | .10910244 | .07262996 | .00134785 | 1.23054994 | 1.13686389 |

The positive contribution from \(\operatorname{Re}t_\kappa\) survives the new cutoff at both primes. The term from \(-\kappa\operatorname{Im}t_\kappa\) opposes it and is smaller. Full Schur minus finite slack recovers the R266 exterior excesses \(0.51668431,0.09368605\); those include the exact remainders. The complete physical hinge norms are \(0.28643571,0.00200637\). These finite quantities have different exterior restrictions. The actual activity and error terms are included in both ledgers. This establishes the mechanism of these finite reversals only.

| \(p\) | \(s_c\) | \(\operatorname{Re}r\) | \(\operatorname{Im}r\) | \(\lvert\omega\rvert\) | \(\lvert\det\rvert\) | \(\lVert R_c a_m\rVert^2\) | actual \(\mathcal M\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 53 | .43186636 | −.30756812 | .03333646 | .39576627 | .83743581 | .85748887 | −.01404804 |
| 181 | .34969978 | −.19476252 | .06383941 | .34095850 | .95173320 | 1.07822804 | −.00627793 |

The two independently evaluated sides of (4), (5), (8), both expansions in (9), the norm identity (10), and the original recentered expression for the physical mean agree within the specified ball tolerances. The ratios \(|r_a-k_0+i\rho\bar r|/\rho\) are about \(0.55042\) and \(0.88350\). Two finite examples do not establish a uniform rate or (15).

**Rank 1, without dispatch.** Test (3) on the critical honest-empty-visit prime subclass by bounding the retained signed numerator in (2) jointly with the genuine central sum at \(Z+E_v\). The first component to distinguish is \(\sum_{|\kappa|\le\sqrt{b_*}}\operatorname{Re}t_\kappa/(1+\kappa^2)\); the surviving phase term and compressed diagonal stay in the comparison. A proof uniform on the qualifying primes, with the matching activity price, would settle that first-tail subcase. A positive normalized limsup of the exact excess there would violate it. Equations (14)–(16) give a sufficient criterion for using the same physical mean in that test. The growing-energy case and the ordinary prime Lovász theta limit remain open.

## Replay and provenance

Run from the repository root. The first command block verifies the 12 bound sources and coordinator record. The numerical replay reads the exact R265 and R266 helpers and saved ledgers. Python 3.12.11, python-flint 0.9.0, NumPy 2.3.5 and SciPy 1.16.3 were used. The new computation uses 640-bit Arb/Acb enclosures, integer primality and primitive-root checks, and outward real inverse Fourier sums. All support, sign and spectral-gap decisions use strict ball inequalities or exact zero. The bound helper uses binary64 to order separated eigenvalue enclosures; interval separation and polynomial spectral projectors determine the cuts. Full-support inversion is validated on these exact inputs only. The one-dimensional high space uses a column of its spectral projector divided by the square root of its diagonal entry. All new identity residuals enclose zero with modulus below \(10^{-40}\). Computed scalar output radii before outward decimal printing are below \(10^{-40}\). The finite slack imports the R265 printed ledger with its original radii. The replay checks overlap with the R266 saved full-versus-compressed score difference and exterior excess. The older replays below reconstruct the supporting data. There is no random input or asymptotic inference from rounding.

~~~sh
set -eu
set -o pipefail
python3 -B - <<'PY'
from hashlib import sha256
from pathlib import Path
import re
base = Path("coordination/missions/round-267")
text = "\n".join((base/name).read_text() for name in (
    "signed-schur-annulus.md","signed-schur-annulus.brief.md"))
refs = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$",text,re.M)
record, digest = re.search(
    r"^Coordinator record: (.+)\nRecord SHA-256: ([a-f0-9]{64})$",text,re.M).groups()
assert digest == "1438315ffff78c7e5a1201d498b033c518c54196fd418e5d8c1767fcaf4ed767"
refs.append((record,digest))
assert len(refs) == len(dict(refs)) == 13
for name, expected in refs:
    assert sha256(Path(name).read_bytes()).hexdigest() == expected, name
print("13 bound inputs verified")
PY
.venv/bin/python -B research/paley-265-smooth-mean-rank-correction-check.py | cmp - research/paley-265-smooth-mean-rank-correction-prime.jsonl
.venv/bin/python -B research/paley-266-gram-resonant-weights-check.py | cmp - research/paley-266-gram-resonant-weights-prime.jsonl
.venv/bin/python -B research/paley-267-signed-schur-annulus-check.py | cmp - research/paley-267-signed-schur-annulus-prime.jsonl
shasum -a 256 research/gpt-signed-schur-annulus-267.md research/paley-267-signed-schur-annulus-{check.py,prime.jsonl}
~~~

The delivery records the digest of the final report bytes. The companion artifact digests are given below.

| Artifact | SHA-256 |
|---|---|
| paley-267-signed-schur-annulus-check.py | a2c44681f094f96d3cebbeab1763efac196765a867f5e526fbdea2c9fefaf2b3 |
| paley-267-signed-schur-annulus-prime.jsonl | ec4dbe519b416d7d9575082675077cf60673b06c042ee6d99e43e16412d2323b |
