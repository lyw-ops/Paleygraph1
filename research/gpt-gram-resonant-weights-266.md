# R266 · Exterior Gram weights and compression of the signed prime response

## Verdict

**The five-column exterior deletion costs \(O(T^{1/4}/G)\). Compressing the normalized real matrix before inversion can reverse the finite signed decision.** At the prescribed cuts for \(p=53\), the excess is \(+0.5183289985\) with both exterior and inverse-tail deletions, and \(-1.1720916219\) if the projected real matrix is inverted and cut at the same threshold. Both evaluations carry the same recentering constant, binary baseline, true central annulus, complementary activity, cutoff remainders, original debit and signed speed error. A second genuine prime gives the same reversal. These are finite exact-input interval witnesses.

One contribution within the retained response has a uniform prime price. The quadratic marked coefficient \(s_0^2q^\mathsf TQq=-s_0^2/n\) can be deleted **inside the full inverse**, even between the original two spectral cuts. Its multiplied cost is \(O(T^{-1}G^3)\) at critical energy and \(O(T^{-3/4}G^4)\) on the higher-energy branch. The precursor proposed its deletion in the unprojected physical mean. The operator bound below transfers that payment to the doubly restricted score, whose exterior tests depend on the Gram and inverse directions. Also, at most two discarded Gram directions can enter through the Schur complement. Their signed effect and the true central annulus still require a joint upper bound. No first-tail subclass with only the stated activity premise is settled. This is a sole-investigator assessment for **cand:delayed-window-negative-tail**.

## The fixed prime ledger

Fix \(\eta>0\) on \(p\equiv1\bmod4\) prime. Put \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(d=b-a\), \(m=d-1\), \(I=\{l,\ldots,b-1\}\), \(G=\log(2+T)\). All site norms are counting norms. The prime convolution \(K\) has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive root \(g_*\); \(K=K^\mathsf T,\ K^2=P=I_n-jj^\mathsf T,\ j=\mathbf1/\sqrt n\). Evenness follows from \(\chi_p(-1)=1\) and the square argument. Use the actual zero-start midpoint law
\[
x_{t+1}=(x_t+K\phi^0(x_t))/2,\qquad z_{t+1}=(z_t+K\phi^w(z_t))/2,\qquad
\phi_i(t)=\sqrt{t_i^2+4w_i}.
\]
Both root weights are one. The cold and warm bulk weights are zero and \(1/(nT)\), respectively. With \(c_t=(z_t+\phi^w(z_t))/2,\ \theta=\eta d/\sqrt n\), put \(g_0=0,\ g_i=[-x_b(i)-|x_a(i)|-\sum_{I}c_t(i)-\theta]_+\) off the root. Set \(H=\|g\|,\ v=g/H\) for \(H>0\), zero otherwise, \(w=Pv\). For actual increments \(\delta_t=x_{t+1}-x_t\), including the outgoing \(\delta_b\), define
\[
Z=\theta\|v\|_1+\sum_{t\in I}\langle c_t,v\rangle+\langle x_l+|x_a|,v\rangle,\qquad
E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle.
\]
Telescoping on the hinge gives \(H=-m\langle\delta_b,w\rangle-Z-E_v\). The prefix and \(E_v\) can have either sign.

Use \(M=M_b\) with genuine terminal bulk signs, minus on ties on each inversion atom, and \(M(0)=x_b(0)/\sqrt{4+x_b(0)^2}\). On the centered space let \(S=PMP,\ C=KS,\ N=I-C,\ A=(I+C)/2,\ u=\delta_{3T}\), and \(\Lambda=(K-S)K(K-S)=KN^2\). Extend \(\Lambda\) by zero on \(j\). Set \(f=\phi^0(x_b),\ h=PMj,\ \mu=j^\mathsf T f/2,\ E_b=\|x_b\|^2\). The exact identities
\[
\delta_b=A^T u+Y=\tfrac12N^*Kf-\mu h
\]
use the power \(T\) and \(Y=\sum_{t=3T}^{b-1}A^{b-1-t}K(r_{t+1}-r_t)\), where \(2r_t=\phi^0(x_t)-f-M(x_t-x_b)\). Both marked and bulk streams enter \(Y\).

Let \(L_t=t^2(\Lambda^2+t^2I)^{-1}\), \(\tau=G/\sqrt T\), \(J_T=\{0\le i\le T:|i-T/2|\le\sqrt{T\log T}\}\). The actual scores are
\[
\mathcal A_c=-m\sum_{i\in J_T}2^{-T}\binom Ti
 \langle C^i K L_\tau K u,L_\tau(I-L_\rho)w\rangle,\quad
Y_s=-m\langle Y,(I-L_\rho)w\rangle,\quad \mathcal M=m\mu\langle h,L_\rho w\rangle .
\]
R264–265 give \(H=\mathcal A_c+\mathcal M+Y_s-Z-E_v+O(T^{1/4}/G+T^{-5/4})\). The separate multiplied errors are \(O(T^{1/4}/G)\) for the outer smooth weights, \(O(T^{-5/4})\) for the central time restriction, and \(O(m\sqrt{E_b+4}\sqrt\rho)\) for the inner outgoing replacement. The complete inner outgoing score at \(\rho_0\) is subcritical; we use the full filter at \(\rho\). Here and below the limits are through the qualifying primes.

| Energy branch | Inner \(\rho\) | Smaller \(\rho_0\) | Exterior Gram \(\gamma\) | Normalized real inverse cutoff \(b_*\) |
| --- | --- | --- | --- | --- |
| \(E_b\asymp\sqrt T\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) | \(T^{3/2}G^2\) | \(T^{3/4}G\) |
| \(\sqrt T\ll E_b\le8T\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) | \(T^{3/2}G^4\) | \(T^{7/8}G\) |

At critical energy \(\|\delta_b\|\ll T^{-1/4}\) and \(\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2\) give \(\mu=O(1)\). The same identity gives \(O(T^{1/8})\) all the way to \(8T\). The stronger growing-energy estimate used for the **Gram** price follows on the actual cold orbit. Write \(\mu_t=j^\mathsf T\phi^0(x_t)/2\). The zero-start midpoint energy inequality telescopes to \(\sum_{t<L}\mu_t^2\le L\), since the total cold weight is one. For any lag \(k\), apply the midpoint loss to \(x_{t+k}-x_t\) with both copies at that same cold floor. The coordinatewise activation is 1-Lipschitz and removing its constant mode costs \(2(\mu_{t+k}-\mu_t)^2\) in the squared midpoint bound. Telescoping from \(x_k-x_0\) gives \(\sum_{t\ge0}(\mu_{t+k}-\mu_t)^2\le\|x_k\|^2/2\le k\). Adjacent length-\(k\) averages differ by at most one. Double the forward average starting at any \(s\le b\) from length one to the first power of two at least \(s+1\). The last average is \(O(1)\) by the prefix square bound; there are \(O(G)\) doublings. Thus \(\max_{s\le b}\mu_s=O(G)\). The prime column \(k=Ke_0\) has \(\|k\|_\infty\le\sqrt p/n\) by R259. Iterating the marked midpoint and using \(|(K\phi^0(x_s))(0)|\le2\sqrt n\|k\|_\infty\mu_s\) yields \(|x_b(0)|=O(G)\) and \(\epsilon^{-1}=O(G)\) for \(\epsilon=\sqrt{1-M(0)^2}\). This argument applies to the cold zero start through both branches.

On honest empty visits there is no positive cold height on the hinge support during \(I\); other donors may switch. The inherited first-rectangle reading retains its actual signed prefix, zero honest affine defect and \(O(1+G^2)\) static Abel cost. The ledger identity itself holds for every visit history. A norm price \(m\|Y\|=o(T^{1/4})\), or an absolute price \(o(T^{1/4})\) on the smooth complementary score \(Y_s\), pays that score. Partial payments keep the other signed stream on \((I-L_\rho)w\). A sharp-complement price applies to the sharp ledger with \(E_t=\mathbf1_{[-t,t]}(\Lambda)\), outer weights \(KE_\tau K,E_\tau-E_\rho\), and inner mean at \(E_\rho-E_{\rho_0}\). A whole-receiver scalar price stays with the whole receiver. Small energy \(E_b=o(\sqrt T)\) follows from \(H\le\sqrt{E_b}\).

## Five columns and the signed exterior deletion

Write \(Q=K+jj^\mathsf T,\ D=D_b=M\) off the mark, \(D(0)=1,\ L_0=Q-D,\ L=K-S,\ c=j^\mathsf TDj,\ y=PDj,\ q=Pe_0,\ s_0=1-M(0)\). Expanding \(PDP\) gives \(L-L_0=V_3 W V_3^\mathsf T\) with \(V_3=[j,y,q]\) and
\[
W=\begin{pmatrix}c-1&1&0\\1&0&0\\0&0&s_0\end{pmatrix}.
\]
The identity \(Lj=0\) gives \(\Lambda=LQL\). The binary pencil is \(\Lambda_0=L_0QL_0\). Use the physical columns in the order \(V=[j,y,q,L_0Qy,L_0Qq]\); write \(B_0=[e_1,e_2,e_3]\) and \(B_1=[(1-c)e_1-e_2,e_4,e_5]\) with coefficient-space coordinate vectors numbered from one. Then \(VB_0=V_3,\ VB_1=L_0QV_3\). Multiplying the square gives
\[
\Lambda-\Lambda_0=V\Gamma_0V^\mathsf T,\qquad
\Gamma_0=B_0WB_1^\mathsf T+B_1WB_0^\mathsf T+B_0W(V_3^\mathsf TQV_3)WB_0^\mathsf T.
\]
Define \(R_0=(\Lambda_0-i\rho I)^{-1},\ R=(\Lambda-i\rho I)^{-1}\) and \(\mathscr H=\operatorname{Im}(V^\mathsf T R_0V)=\rho V^\mathsf T R_0^*R_0V\). Its real support \(S_H=(\ker V)^\perp\) accommodates dependent columns. On that support put
\[
U=\sqrt\rho R_0V\mathscr H^{-1/2},\quad
\Theta=\mathscr H^{-1/2}\operatorname{Re}(V^\mathsf TR_0V)\mathscr H^{-1/2},\quad
\Gamma=\mathscr H^{1/2}\Gamma_0\mathscr H^{1/2}.
\]
Write \(J\) for the orthogonal projection onto \(S_\Gamma=\operatorname{ran}\Gamma\) in \(S_H\), and \(B=\Gamma_{\rm ran}^{-1}+(J\Theta J)|_{S_\Gamma}\). Use the zero extension \(\mathcal K=J(B+iI_{\rm ran})^{-1}J\); the rank-zero case gives zero. Then
\[
 U^*U=I_{S_H},\qquad \|\mathcal K\|\le1,\qquad
 \rho(R-R_0)=-U\mathcal K U^\mathsf T . \tag{1}
\]
Indeed the resolvent identity gives the middle factor \(\Gamma[I+(\Theta+iI)\Gamma]^{-1}\). In the decomposition \(S_\Gamma\oplus\ker\Gamma\) the bracket is block lower triangular, with invertible active block because \(B\) is real symmetric. This yields (1) on the stated supports. Complex exterior pairings throughout use transpose.

Let \(P_N\) be the binary negative coordinate projection, \(P_+=I-P_N\), and \(\mathcal Q=(I+Q)/2\). The binary pencil preserves both sign blocks and restricts on \(N\) to \(4P_N\mathcal Q P_N\). Each of the five columns \(v_i\) obeys \(P_N v_i=P_N\mathcal Q b_i\) for a uniformly bounded \(b_i\). For the first three use \(P_Nj=P_N\mathcal Q j,\ P_N y=-(1+c)P_Nj,\ P_Nq=-P_Nj/\sqrt n\). For either last column \(P_N L_0Qz=P_N(I+Q)z\). The squared norm of \(\mathcal Q P_NR_0|_N\) is bounded by \(\sup_{\lambda\ge0}\lambda/[4(\lambda^2+\rho^2)]=1/(8\rho)\).

Put \(c_M=j^\mathsf TMj,\ \alpha=j^\mathsf Tv,\ h'=h-(1-c_M)j=-2P_N j-s_0e_0/\sqrt n\). The uncentered \(v\) lives on \(N\); the mark lies on the other block. Therefore
\[
 \|V^\mathsf TR_0v\|\ll\rho^{-1/2}\|v\|,\qquad
 \|V^\mathsf TR_0h'\|\ll\rho^{-1/2}+n^{-1/2}\rho^{-1}.
\]
The second estimate applies the first to \(P_Nj\) and the full resolvent norm to the remaining marked entry. Both branch choices satisfy \(n\rho\to\infty\). The binary baseline \(M'_0=m\mu\rho\,\operatorname{Im}(h'^\mathsf TR_0v)\) is \(O(m\mu\sqrt\rho)\), since the marked entry pairs to zero and the same negative-block resolvent estimate applies to \(j=\mathcal Qj\) on the left. Since \(L_\rho j=j,\ h\perp j\), (1) gives the exact signed formula
\[
 \mathcal M=m\mu(1-c_M)\alpha+M'_0-m\mu\operatorname{Im}(x^\mathsf T\mathcal K z),
 \qquad x=U^\mathsf T h',\ z=U^\mathsf T v. \tag{2}
\]
In particular the explicit constant shares the factor \(\alpha\) with the original threshold \(\eta d\alpha\). The hinge only yields \(\alpha\le\sqrt{E_b}/(\eta d)\) by the support-size bound. This permits decision-scale size at critical energy.

Set \(D_g=\mathbf1_{(0,\gamma]}(\mathscr H)\) on \(S_H\), \(x_L=D_gx,\ z_L=D_gz,\ x_H=x-x_L,\ z_H=z-z_L\). The covariance normalization at the two tests gives \(\|x_H\|\ll\gamma^{-1/2}(1+(n\rho)^{-1/2})\), \(\|z_H\|\ll\gamma^{-1/2}\|v\|\). The exact signed cost (full score minus exterior-restricted score) is
\[
 -m\mu\operatorname{Im}\{x_H^\mathsf T\mathcal K z+x_L^\mathsf T\mathcal K z_H\}.
\]
The absolute value costs \(O(m\mu/\sqrt\gamma)=O(T^{1/4}/G)\) in both branches by the table and the cold mean estimates. This argument uses the specified physical columns. The operator inside this pairing is still the full inverse.

Let \(F=\mathbf1_{[-b_*,b_*]}(B)\) on \(S_\Gamma\), zero elsewhere. In the exterior-restricted pair, replacing \(\mathcal K\) by \(F\mathcal K F\) costs at most \(m\mu\|h'\|\|v\|/\sqrt{1+b_*^2}=O(T^{1/4}/G)\). This uses the spectral theorem on \(S_\Gamma\), with \(\mu=O(T^{1/8})\) sufficient at the larger energy. The ordering of \(D_g,F\) is essential. We may also use the exact inverse throughout by taking \(F=J\).

## A prime payment inside the two retained projections

In the five-column coefficient, the quadratic marked update is the single summand \(d_\star e_3e_3^\mathsf T\), \(d_\star=s_0^2 q^\mathsf TQq\), coming from \(B_0W(V_3^\mathsf TQV_3)WB_0^\mathsf T\). On genuine primes \(q^\mathsf TQq=e_0^\mathsf TKe_0=-1/n\). Indeed twice the sum of the symbol over nonzero squares equals \(\sum_{t\ne0}\chi(1-t)+\sum_t\chi(t(1-t))=-2\). The second sum follows by completing the square and counting \((u-v)(u+v)=1/4\), using \(\chi(-1)=1\). This is the exact prime diagonal from R259. The new use of the arithmetic information is an operator bound on the normalized inverse, so that further restriction of its exterior rows is allowed.

Keep \(V,\mathscr H,U,\Theta\) fixed. Put \(\Gamma_0^\circ=\Gamma_0-d_\star e_3e_3^\mathsf T,\ \Lambda^\circ=\Lambda-d_\star qq^\mathsf T\), and construct \(\mathcal K^\circ\) from \(\Gamma_0^\circ\) using its own normalized range. All other coefficients, in particular the two linear marked couplings, remain. With \(R^\circ=(\Lambda^\circ-i\rho I)^{-1}\), left and right isometry in (1) give **equality of operator norms**
\[
 \|\mathcal K^\circ-\mathcal K\|=\rho\|R^\circ-R\|.
\]
Indeed \(U^\mathsf T\overline U=I\), so multiplication by \(U^*\) and \(\overline U\) recovers the small matrix. For large \(T\), \(|d_\star q^\mathsf TRq|\le4/(n\rho)=o(1)\) on either branch. The rank-one identity gives
\[
 R^\circ-R=\frac{d_\star Rq q^\mathsf T R}{1-d_\star q^\mathsf T Rq}.
\]
To estimate the numerator on the genuine centered subspace, the contraction \(C\) satisfies
\[
 \|Nz\|\le 2\|z\|/k+(k-1)\|N^2z\|/2,\qquad
 \epsilon^2|q^\mathsf T z|^2+|h^\mathsf Tz|^2
   =2\operatorname{Re}\langle Nz,z\rangle-\|Nz\|^2 .
\]
The first inequality follows by telescoping \(I-C^k\) and summing \(I-C^t\) once more. The second follows by expanding the two norm losses in \(C=KPMP\), also for complex \(z\). Take \(z=RPz_0,\ k=\lceil\rho^{-1/2}\rceil\). Then \(\|z\|\le\rho^{-1}\|z_0\|\) and \(\|N^2z\|\le\|z_0\|\) by \(N^2=K\Lambda\). Thus \(\|NRP\|\ll\rho^{-1/2}\) and \(\|q^\mathsf TR\|=\|Rq\|\ll\epsilon^{-1}\rho^{-3/4}\), since \(q\perp j\) and \(R\) is complex symmetric. In particular
\[
 \|\mathcal K^\circ-\mathcal K\|\ll\frac{s_0^2}{n\epsilon^2\sqrt\rho},\qquad
 m\mu\,\big|\operatorname{Im}\{x_L^\mathsf T F(\mathcal K^\circ-\mathcal K)Fz_L\}\big|
 \ll\frac{m\mu s_0^2}{n\epsilon^2\sqrt\rho}. \tag{3}
\]
For \(n\asymp T^3,\ s_0\le2,\ \epsilon^{-1}=O(G)\), (3) gives the rates in the Verdict. Both projections in (3) are the original projections, including the original inverse cutoff. There is no spectral-gap premise about the changed real matrix. Alternatively one can compare the two full inverses by (3) first, and then price the inverse tail of the changed matrix on its own range. Directly perturbing a hard spectral projector would require separate control.

Combining (2)–(3) with the genuine annulus gives the precise remaining test
\[
 \left[\mathcal A_c+m\mu(1-c_M)\alpha
   -m\mu\,\operatorname{Im}\{x_L^\mathsf T F\mathcal K^\circ Fz_L\}
   +Y_s-Z-E_v\right]_+=o(T^{1/4}). \tag{4}
\]
Restoring \(M'_0\), if desired, gives exactly its signed binary baseline. Omitting it in (4) costs \(O(m\mu\sqrt\rho)\). The positive part is 1-Lipschitz, so each subcritical error above applies to this comparison. The true \(\Lambda\) is used in both ends of the annulus and in \(Y_s\). On the critical honest-empty-visit subclass with the stated payment one can delete the paid \(Y_s\); the prime estimate narrows its inverse contribution by exactly the identified quadratic coefficient. At higher energy (4) uses the second row of the table and its own activity premise. The remaining marked couplings, centering and their interactions with the central time sum have no domination estimate here.

## What compression loses

There are at most two potentially large Gram eigenvalues for these columns. To see this, let \(D_1=L_0Q=I-DQ\). In the binary sign blocks,
\[
 D_1D_1^\mathsf T=2I-DQ-QD=|\Lambda_0|.
\]
The positive coordinate block of \(\Lambda_0\) is negative semidefinite, and its negative coordinate block is positive semidefinite. Thus \(\rho\|R_0D_1\|^2\le\sup_t \rho|t|/(t^2+\rho^2)=1/2\). On the three-dimensional coefficient subspace \(\operatorname{ran} B_1\),
\[
 (B_1t)^\mathsf T\mathscr H(B_1t)=\rho\|R_0D_1V_3t\|^2
 \le\tfrac12\|V_3\|^2\|t\|^2\le\|B_1t\|^2.
\]
Here \(j\perp y,q\), \(\|y\|,\|q\|\le1\) and \(\|B_1t\|\ge\|t\|\). Min–max puts the third largest Gram eigenvalue at most one, including in the singular cases. Both prescribed values of \(\gamma\) exceed one for large \(T\).

Consider the following precise compression of \(B\). Form \(S_H,S_\Gamma,B\) on their true supports first. After Gram restriction the two active tests are \(x_E=Jx_L,\ z_E=Jz_L\) in \(E=\operatorname{ran}(J D_g)\subseteq S_\Gamma\). Let \(D'=S_\Gamma\ominus E\). This equals \(S_\Gamma\cap(\operatorname{ran}D_g)^\perp\) within \(S_H\), so \(\dim D'\le2\). Use the orthogonal blocks of \(B\) in \(E\oplus D'\), \(A_E=B_{EE}+iI_E,\ A_D=B_{D'D'}+iI_{D'},\ W_c=B_{ED'}\). The exact exterior restriction and the shortcut are respectively
\[
 [ (B+iI)^{-1} ]_{EE}
  = (A_E-W_c A_D^{-1}W_c^\mathsf T)^{-1},
 \qquad A_E^{-1}. \tag{5}
\]
Each is tested against the same \(x_E,z_E\); if \(E\) is zero the score vanishes, and at \(D'=0\) the two coincide. Formula (5) needs no simultaneous eigenbasis for the Gram and \(B\). Equivalently, the exact matrix minus the shortcut is
\[
 A_E^{-1}W_c(A_D-W_c^\mathsf T A_E^{-1}W_c)^{-1}W_c^\mathsf T A_E^{-1}. \tag{6}
\]
The small denominator has imaginary part at least \(I_{D'}\), because \(\operatorname{Im}A_E^{-1}\preceq0\). Its inverse contracts. For example the absolute price of suppressing (6) is bounded by \(m\mu\|W_c^\mathsf T A_E^{-1}x_E\|\,\|W_c^\mathsf T A_E^{-1}z_E\|\). The factors use the actual exterior tests. Rank at most two alone gives no small bound for this product. Equations (5)–(6) compare exact inverses. For the doubly cut comparison the genuine formula uses \(F\) of the full \(B\); the specified shortcut computes the same spectral cutoff of \(B_{EE}\) after compression. Each can also be evaluated with its full inverse.

There is a different possible shortcut. On \(L_g=\operatorname{ran}D_g\subset S_H\) form \(\Gamma_g=(D_g\Gamma D_g)|_{L_g}\), \(\Theta_g=(D_g\Theta D_g)|_{L_g}\). Use \(\Gamma_g[I+(\Theta_g+iI)\Gamma_g]^{-1}\) on \(L_g\) and zero outside, with the inverse representation restricted to \(\operatorname{ran}\Gamma_g\) if needed. This compresses the coefficient before building \(B\). Its signed score is tested against \(x_L,z_L\). The two conventions give visibly different finite answers.

## Finite prime witnesses

Use the two bound R265 primes, generator \(2\), \(\eta=119/1000\), and the critical-radius prescription. Both have genuine strictly negative cold visits at every time on the actual hinge support, \(\{3,23\}\) and \(\{26,64\}\), respectively. In each example \(S_H=S_\Gamma=\mathbb R^5\), the exterior drops exactly one Gram direction, and the inverse cutoff keeps two eigenvalues of the full \(B\). At \(p=53\) the largest two Gram eigenvalues are \(22.49849,0.0278241\), bracketing \(\gamma=13.45954\); the retained real inverse eigenvalues are \(-0.85150,+0.89172\) at \(b_*=3.66873\). At \(181\) the corresponding numbers are \(86.98736,0.0392270\), \(\gamma=42.33510\), and \(-0.72934,+0.73689\) at \(b_*=6.50654\). The full intervals and all five eigenvalues appear in the JSONL.

The table gives multiplied excesses with the exact finite remainders restored. For a replacement inverse score \(s\), each entry equals \(H+s-s_{\rm full}\), where \(s_{\rm full}=-m\mu\,\operatorname{Im}(x^\mathsf T\mathcal K z)\). The replay also evaluates the other side using the separately enclosed annulus, smooth activity, inner and outer remainder, \(Z,E_v\), plus the explicit constant and \(M'_0\). At these two \(T\) the true central sum contains every time index. A decimal in this table is rounded for display.

| \(p\) | True \(H\) | Exterior, full inverse | Exterior, cut inverse | Compress \(B\), full inverse | Compress \(B\), cut inverse | Coefficient first, full inverse |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 | +0.28643571 | +0.51668431 | +0.51832900 | −1.17373808 | −1.17209162 | +2.71939199 |
| 181 | +0.00200637 | +0.09368605 | +0.09449418 | −1.13686389 | −1.13605519 | +2.37886501 |

At \(53\), the constant is \(+2.46187927\), the binary \(h'\) baseline is \(-0.00521127\), and the restricted full-inverse score is \(-2.24046743\). The \(B\)-compression score is \(-3.93088982\). Thus changing just (5) changes the signed score by \(-1.69042239\), even before the inverse cutoff. At \(181\) the analogous change is \(-1.23054994\). The coefficient-first convention errs in the other direction at both primes. As a separate check of (3), deleting the quadratic coefficient while keeping **both original projections** changes the signed cut score by \(-9.85928\cdot10^{-6}\) and \(-4.97989\cdot10^{-6}\), respectively. These finite scores establish failure of the specified algebraic replacement on prime data. The uniform prices in (3) come from the operator argument. Finite activity has been carried in full; two primes supply neither an asymptotic activity payment nor an asymptotic counterexample.

**Ranked next test.** On the critical honest-empty-visit prime subclass with matching activity payment, test the signed term (6) with the true exterior weights against the slack left by the actual central annulus, the explicit constant and the \(A_E^{-1}\) contribution at the original \(Z+E_v\). Use the full normalized inverse in this test; its retained score differs from the doubly cut form by the already priced inverse tail. The intermediate inverse in (6) has dimension at most two and includes the full coupling to \(E\). A uniform upper bound at the scale in (4) settles this subclass. The prime-uniform comparison and the ordinary Lovász theta limit remain open.

## Replay and SHA-256

Run from the repository root. The input check below reads the two parts of the supplied mission and verifies all thirteen bound files, including the coordinator. The R265 checkpoint and acceptance fix the inherited scope. The R266 draft supplied the five-column exterior proposal; the R265 five-column precursor supplied the physical quadratic marked term. Their use here is supported by the derivations above.

~~~sh
set -eu
set -o pipefail
python3 -B - <<'PY'
from hashlib import sha256
from pathlib import Path
import re

base = Path("coordination/missions/round-266")
mission = (base / "gram-resonant-weights.md").read_text()
brief = (base / "gram-resonant-weights.brief.md").read_text()
refs = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", mission + "\n" + brief, re.M)
record, digest = re.search(r"^Coordinator record: (.+)\nRecord SHA-256: ([a-f0-9]{64})$", mission, re.M).groups()
assert digest == "2d6cb0b19043576ff40619acc1a1f12ff73d885838f862372ec646925b2247a5"
refs.append((record, digest))
assert len(refs) == len(dict(refs)) == 13
for name, expected in refs:
    assert sha256(Path(name).read_bytes()).hexdigest() == expected, name
print("13 exact-byte input references verified")
PY
.venv/bin/python -B research/paley-265-smooth-mean-rank-correction-check.py | cmp - research/paley-265-smooth-mean-rank-correction-prime.jsonl
.venv/bin/python -B research/paley-266-gram-resonant-weights-check.py | cmp - research/paley-266-gram-resonant-weights-prime.jsonl
shasum -a 256 research/gpt-gram-resonant-weights-266.md research/paley-266-gram-resonant-weights-{check.py,prime.jsonl}
~~~

The new replay uses Python 3.12.11 and python-flint 0.9.0 (Arb/Acb, 512-bit working precision). The inherited replay uses 384 bits and imports NumPy 2.3.5 and SciPy 1.16.3. It also verifies the two complete signed ledgers from the actual orbit recurrence. Both replays reproduce their saved bytes. The inputs \(53,181,\eta=119/1000\) were inherited from R265. Prime tests and character values use integers. Ball arithmetic encloses the real inverse DFT, both zero starts, every hinge support decision and the terminal pencil. The fixed five-column expansion has entrywise zero-containing residuals of magnitude below \(10^{-40}\). Nonreal solves and Rump eigenvalue enclosures are evaluated on ball matrices. For the real symmetric matrices with disjoint simple eigenvalues the code uses the Lagrange polynomial \(\prod_{k\ne i}(B-\lambda_k I)/(\lambda_i-\lambda_k)\) to enclose each orthogonal projector, also using this construction on the Gram matrix and compressed real matrix. Binary floating point orders the list for printing; the support, spectral gaps and cutoff decisions all use strict interval inequalities. Positivity of every Gram eigenvalue and the interval inversion of the physical coefficient certify the full supports for these two inputs. The compress-after-formation test realizes \((B_{EE}+iI_E)^{-1}\) by extending \(D_gBD_g\) over five coordinates and applying \(D_g\) to both exteriors. All reported new scores and full Gram and \(B\) eigenvalues have internal interval radii below \(10^{-35}\); the JSONL rounds outward to 14 significant digits. The R265 ledger entries imported for the additional consistency check carry their original printed radii.

| New artifact | SHA-256 |
| --- | --- |
| paley-266-gram-resonant-weights-check.py | 6df38456b0c9bb84ab8115e626124662c12c8263ea3fcc4ec326bdf9007da343 |
| paley-266-gram-resonant-weights-prime.jsonl | ea38cc38de165a1d12d85ca2fb11836dd8f71c88890adddf9adee179346ca6fc |

The last replay command hashes the final report alongside both supporting artifacts. The delivery message records all three digests.
