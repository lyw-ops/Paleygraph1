# Five terminal boundary columns for the smooth mean correction

Post-dispatch calculation pending independent review. This continues the [R265 starting calculation](round-265-smooth-mean-rank-correction.md), retaining the true centered operator and signed comparison. Work on the full counting space with the actual terminal diagonal \(M_b\), the positive-mark binary \(D_b\), \(j=\mathbf1/\sqrt n\), \(P=I-jj^\mathsf{T}\), \(Q=K+jj^\mathsf{T}\), \(S=PM_bP\) and \(k=Ke_0\). The true \(\Lambda\) is extended by zero on \(j\). In particular \(h=PM_bj\) is the actual signed mean row and the input \(v\) is the genuine nonnegative hinge, off the mark and supported on the binary negative block.

## An explicit perturbation on at most five columns

Put \(L=K-S\), \(L_0=Q-D_b\), \(c=\langle j,D_bj\rangle\), \(y=PD_bj\), \(q=Pe_0\), and \(\ell=1-M_b(0)\). Then
\[
 E=L-L_0=(c-1)jj^\mathsf{T}+jy^\mathsf{T}+yj^\mathsf{T}+\ell qq^\mathsf{T}.
\]
This follows by expanding \(S=P D_bP-\ell qq^\mathsf{T}\). Also \(Lj=0\), so the genuine pencil equals \(L Q L\) on the full space, while \(\Lambda_0=L_0 Q L_0\). Therefore
\[
 \Delta=\Lambda-\Lambda_0=E Q L_0+L_0 Q E+E Q E .
\]
The range is contained in the span of \(j,y,q,a_1,a_2\), where \(a_1=L_0Qy\) and \(a_2=L_0Qq\), since \(L_0Qj=(1-c)j-y\). Thus the actual rank is at most five. These columns are themselves in the span of \(j,D_bj,e_0,D_b QD_bj,D_b k\).

Here is an explicit symmetric coefficient matrix, without a numerical rank decision. Let \(U=[j,y,q]\), \(V=[j,y,q,a_1,a_2]\) and
\[
 W=\begin{pmatrix}c-1&1&0\\1&0&0\\0&0&\ell\end{pmatrix},\qquad
 B=\begin{pmatrix} I_3\\0_{2\times3}\end{pmatrix},\quad
 C_0=\begin{pmatrix}1-c&0&0\\-1&0&0\\0&0&0\\0&1&0\\0&0&1\end{pmatrix}.
\]
Then \(U=VB\), \(L_0 Q U=VC_0\), and
\[
 \Delta=V G V^\mathsf{T},\qquad
 G=B W C_0^\mathsf{T}+C_0 W B^\mathsf{T}
        +B W(U^\mathsf{T} Q U)W B^\mathsf{T}.
 \tag{1}
\]
No full-column-rank assumption is made on \(V\). If \(z=i\rho\), \(R_0=(\Lambda_0-zI)^{-1}\), the exact correction is
\[
 (\Lambda-zI)^{-1}-R_0
    =-R_0 V G(I_5+V^\mathsf{T}R_0 V G)^{-1}V^\mathsf{T}R_0 .
 \tag{2}
\]
Invertibility of the five-dimensional matrix follows from the determinant identity for \(I+AB\) and the two full resolvents. This remains valid for dependent columns or singular \(G\).

## Bounds on the exterior rows using the same negative block

Write \(P_N\) for the projection onto the binary negative block, and \(\mathcal Q=(Q+I)/2\) for the full plus projection. Then \(\Lambda_0|_{P_N}=4P_N\mathcal Q P_N\) and each column \(v_j\) of \(V\) satisfies \(P_N v_j=P_N\mathcal Q b_j\) for some bounded-norm \(b_j\). Indeed \(P_Nj=P_N\mathcal Q j\), \(j\) is plus, \(D_b\) is minus on \(N\), \(e_0\) has zero negative part, and
\[
 P_N D_b QD_bj=-2P_N\mathcal Q D_bj-P_Nj,\qquad
 P_N D_bk=-2P_N\mathcal Q e_0+P_Nj/\sqrt n.
\]
All linear combinations defining \(V\) have bounded coefficients. By the spectral theorem,
\(\|\mathcal Q P_N (\Lambda_0|_{P_N}-i\rho I_N)^{-1}\|\ll\rho^{-1/2}\), since the square of its magnitude on a spectral value \(\lambda\ge0\) is \(\lambda/[4(\lambda^2+\rho^2)]\). Consequently the actual input obeys
\[
 \|V^\mathsf{T}R_0v\|\ll \rho^{-1/2}\|v\|.
 \tag{3}
\]

One can also make an explicit mean contribution before testing the left row. Put \(c_M=\langle j,M_bj\rangle\), \(h'=h-(1-c_M)j\), and \(\alpha=\langle j,v\rangle\). Then
\[
 h'=-2P_Nj-\ell e_0/\sqrt n,\qquad
 \langle h,L_\rho v\rangle=(1-c_M)\alpha+\langle h',L_\rho v\rangle
\]
for \(L_\rho=\rho^2(\Lambda^2+\rho^2 I)^{-1}\), because \(\Lambda j=0\). The term \((1-c_M)\alpha\) need not be subcritical after multiplying by \(m\mu\), and stays with the signed comparison and original debit. The negative-block calculation for \(P_Nj\) and the full resolvent bound for the single marked coordinate give
\[
 \|h'^\mathsf{T}R_0 V\|\ll \rho^{-1/2}+\frac{1}{\sqrt n\,\rho}.
 \tag{4}
\]
For the baseline pairing with \(v\), the marked part of \(h'\) is zero by binary block invariance and the other part costs \(O(\sqrt\rho)\) after applying the smooth filter. Thus the remaining signed mean can use (2) with the left row \(h'\), the known \((1-c_M)\alpha\), and the original small baseline. At the critical inner scale \(1/(\sqrt n\rho)\ll\rho^{-1/2}\). The bounds (3)–(4) do not make the weighted small inverse or its signed contraction subcritical. They leave that comparison with the actual smooth annular response, \(E_v\), the full original debit, and any unpaid activity.

## Separating the constant constraint from the centered perturbation

A second factorization isolates one potentially useful subcritical term. Set \(L_c=PL_0P\) and \(a=L_cQq=q-PD_bk\). Because \(L_0j=(1-c)j-y\),
\[
 \Lambda=P\Lambda_0P-y y^\mathsf{T}
       +\ell(aq^\mathsf{T}+q a^\mathsf{T})
       +\ell^2(q^\mathsf{T}Qq)q q^\mathsf{T}.
 \tag{5}
\]
Here every term after \(P\Lambda_0P\) is on the centered space, with range in the three columns \(y,q,a\). For \(R_0=(\Lambda_0-i\rho I)^{-1}\), put \(r_{jj}=j^\mathsf{T}R_0j\) and let \(R_c\) be the resolvent of \(P\Lambda_0P\) on the centered space. The constrained solve, for the actual centered test \(h\), gives
\[
 h^\mathsf{T}R_c Pv=h^\mathsf{T}R_0v
       -\frac{(h^\mathsf{T}R_0j)(j^\mathsf{T}R_0v)}{r_{jj}}.
 \tag{6}
\]
Indeed subtract the multiple of \(R_0j\) that makes the solution orthogonal to \(j\). The imaginary part of \(r_{jj}\) is strictly positive. By (5), the remaining centered correction is a rank-at-most-three resolvent update of \(R_c\).

To bound just the constraint term in (6), use \(h=h'+(1-c_M)j\) from (4). From the negative block factorization, 
\[
 |j_N^\mathsf{T}R_{0,N} j_N|\le1/4,\qquad
 |j^\mathsf{T}R_0v|\ll\rho^{-1/2}.
\]
The first inequality follows because \(j_N=P_N\mathcal Q j\), and the norm of the negative resolvent between the two square roots of \(P_N\mathcal Q P_N\) is at most \(1/4\). The plus contribution in \(h'^\mathsf{T}R_0j\) comes only from its \(O(n^{-1/2})\) marked entry. Thus Cauchy–Schwarz in the resolvent spectral measure gives
\[
 |h'^\mathsf{T}R_0j|\ll 1+
             \left(\frac{\operatorname{Im}r_{jj}}{n\rho}\right)^{1/2}.
\]
If \(|r_{jj}|\gg1\), the ratio \(h^\mathsf{T}R_0j/r_{jj}\) is \(O(1+(n\rho)^{-1/2})\). At critical energy and \(\rho=T^{-2}/G^2\), multiplying the resulting constraint term by \(m\mu\rho\) gives \(O(1/G)\). The genuine centered rank-three correction and annular pairing still remain. A proof that \(r_{jj}\) stays bounded away from zero requires a separate estimate.

## A fixed-moment sufficient condition on the constant constraint

The two binary sign blocks yield a convenient real distribution for \(r_{jj}\). Let \(\sigma\) be the spectral probability measure of \(\mathcal Q P_N\mathcal Q\) at \(j\) in the full plus space. Its variable \(\lambda\) lies in \([0,1]\). In a principal two-dimensional plane, a unit plus vector has negative coordinate of squared norm \(\lambda\) and positive coordinate of squared norm \(1-\lambda\); the negative and positive binary pencil values are \(4\lambda\) and \(-4\lambda\). This follows by diagonalizing \(\mathcal Q P_N\mathcal Q\) and applying the two coordinate projections to each eigenvector. Planes with \(\lambda=0,1\) give the same formula by direct substitution. Hence
\[
 r_{jj}=\int_0^1\left(\frac{\lambda}{4\lambda-i\rho}
                      +\frac{1-\lambda}{-4\lambda-i\rho}\right)d\sigma(\lambda).
\]
Set \(t_0=\rho/4\). Since \((\lambda+t_0)/(\lambda^2+t_0^2)\ge1/(\lambda+t_0)\),
\[
 \operatorname{Re} r_{jj}-\operatorname{Im}r_{jj}
 \le \frac12-\frac14\int_0^1\frac{d\sigma(\lambda)}{\lambda+t_0}.
 \tag{7}
\]
In particular, a lower bound \(2+\kappa\) on the last integral for a fixed \(\kappa>0\) yields \(|r_{jj}|\ge\kappa/(4\sqrt2)\). The moments are
\[
 \mathbf E_\sigma\lambda=(1-c)/2,\qquad
 \operatorname{Var}_\sigma(\lambda)=\tfrac14\|\Pi_+ D_bj\|^2 .
\]
Jensen suffices if \(c\) is bounded below by a positive constant. Since \(x\mapsto1/(x+t_0)\) has second derivative at least \(2/(1+t_0)^3\) on \([0,1]\), it also suffices that \(c\ge-o(1)\) and \(\|\Pi_+ D_bj\|\) be bounded below by a positive constant. Either would pay the constraint term in (6) on an actual prime subsequence. Neither premise is established in general, and even with it the centered rank-three correction is unpriced.

## A subcritical quadratic marked correction on primes

The final rank-one summand in (5) has coefficient \(c_\star=\ell^2 q^\mathsf{T}Qq\). On the genuine prime map \(q^\mathsf{T}Qq=k_0=-1/n\), so \(|c_\star|\le4/n\). This is smaller than the root–mean cross columns. Let \(\Lambda'=\Lambda-c_\star qq^\mathsf{T}\) and \(R=(\Lambda-i\rho I)^{-1}\). The Sherman–Morrison formula gives the exact rank-one change
\[
 (\Lambda'-i\rho I)^{-1}-R =
       \frac{c_\star Rq q^\mathsf{T}R}{1-c_\star q^\mathsf{T}Rq}.
\]
The denominator has modulus at least \(1/2\) for sufficiently large primes at either R264 inner scale, since \(|c_\star|/\rho\to0\).

For centered complex inputs the contraction interpolation
\(\|N z\|\ll\sqrt{\|z\|\|N^2z\|}\) also holds. Because
\(\|R\|\le\rho^{-1}\), \(N^2=K\Lambda\), and \(\|\Lambda R\|\le1\), it gives \(\|NR\|\ll\rho^{-1/2}\). The true centered defect satisfies
\[
 \varepsilon_b^2|q^\mathsf{T}z|^2+|h^\mathsf{T}z|^2
   =2\operatorname{Re}\langle Nz,z\rangle-\|Nz\|^2 .
\]
Apply this at \(z=Rz_0\). It yields resolvent row bounds \(O(\varepsilon_b^{-1}\rho^{-3/4})\) for \(q^\mathsf{T}R\) and \(O(\rho^{-3/4})\) for \(h^\mathsf{T}R\). Thus for the true normalized receiver
\[
 \left|m\mu \langle h,(L_\rho(\Lambda')-L_\rho(\Lambda))Pv\rangle\right|
 \ll \frac{m\mu}{n\,\varepsilon_b\,\sqrt\rho}.
 \tag{8}
\]
Here \(L_\rho(X)=\rho^2(X^2+\rho^2 I)^{-1}\) as before. At \(\rho=T^{-2}G^{-2}\) and critical energy, the right side is subcritical. At the smaller full-energy radius \(\rho=T^{-5/2}G^{-2}\), using the audited \(\mu,\varepsilon_b^{-1}=O(G)\) gives \(O(T^{-3/4}G^3)\), still subcritical. Formula (8) removes only this quadratic marked summand inside the smooth mean test. The other centered rank contributions and true annular response, as well as the complete debit and actual signed activity, remain. The use of the genuine \(k_0=-1/n\) is essential to this particular price.

## A scalar ratio for the remaining mean term

The true observation satisfies \(h=y-\ell q/\sqrt n\). Replacing it by \(y\) in the smooth mean has multiplied error \(O(m\mu/\sqrt n)=o(T^{1/4})\) over the whole audited energy range, since \(L_\rho\) is a contraction. After removing the quadratic term by (8), define on the centered space
\[
 B_{\rm root}=P\Lambda_0P+\ell(aq^\mathsf{T}+q a^\mathsf{T}),\qquad
 R_{\rm root}=(B_{\rm root}-i\rho I)^{-1}.
\]
The remaining centered pencil in the smooth mean is \(B_{\rm root}-y y^\mathsf{T}\). Its \(y\)-row resolvent is a single exact ratio:
\[
 y^\mathsf{T}(B_{\rm root}-y y^\mathsf{T}-i\rho I)^{-1}Pv
 =\frac{y^\mathsf{T}R_{\rm root} Pv}{1-y^\mathsf{T} R_{\rm root}y}.
 \tag{9}
\]
For \(y=0\) the ratio is zero. Otherwise the denominator has nonzero imaginary part by strict positivity of \(\operatorname{Im}R_{\rm root}\). The smooth signed mean is consequently \(m\mu\rho\) times the imaginary part of (9), up to the subcritical errors above. The base resolvent still includes the centered constraint and the two linear marked columns. It is not a replacement of the annular power. The comparison with \(Z+E_v\) and the actual complementary activity still needs control of this signed ratio jointly with the annular response.

## When the centered binary mean can also be paid

For this comparison alone omit the two linear marked columns and write \(\Lambda_c=P\Lambda_0P-yy^\mathsf{T}=L_c Q L_c\). Set \(j_N=P_Nj\), \(j_P=(I-P_N)j\),
\[
 r_N=j_N^\mathsf{T}R_0 j_N,\quad r_P=j_P^\mathsf{T}R_0 j_P,\quad
 \beta=j_N^\mathsf{T}R_0 v .
\]
For full \(d=D_bj=j_P-j_N\), the identities \(d^\mathsf{T}R_0d=r_N+r_P\), \(d^\mathsf{T}R_0j=r_P-r_N\), \(d^\mathsf{T}R_0v=-\beta\) follow by binary block invariance. Apply the constrained solve (6) to \(y=Pd\) on both sides and then the rank-one inverse for \(-yy^\mathsf{T}\). When \(r_P\ne0\) the result is
\[
 y^\mathsf{T}(\Lambda_c-i\rho I)^{-1}Pv
    =-\frac{2\beta}{1-4r_N+r_N/r_P}.
 \tag{10}
\]
The resolvent is on the centered space. If \(j_P=0\) then \(y=0\), and the left side vanishes. Keep the actual two linear marked corrections when returning to (9).

Let \(\kappa=\sigma(\{0\})=\|\mathbf1_{\{0\}}(\mathcal Q P_N\mathcal Q)j\|^2\) for the probability in (7). In terms of the binary sign blocks this is the mass of \(j\) on the full plus vectors supported in \(P_N^\perp\). The same principal-plane formula gives \(|r_N|\le1/4\), \(\operatorname{Re}(1-4r_N)\ge\kappa\), and \(\operatorname{Im}r_P\ge\kappa/\rho\). If \(\kappa\ge\sqrt\rho\), then the denominator in (10) has modulus at least \(3\kappa/4\). Since \(|\beta|\ll\rho^{-1/2}\), the multiplied smooth mean for \(\Lambda_c\) is \(O(m\mu\sqrt\rho/\kappa)\). At critical energy, a fixed positive lower bound on \(\kappa\), or more generally \(\kappa\gg\sqrt\rho\) and \(1/(G\kappa)=o(T^{1/4})\), suffices to make this centered binary mean subcritical. Along this subclass the decision-scale mean would have to enter through the two linear marked columns retained by (9). The required \(\kappa\) rate has not been established on the true prime sign masks. This is a distinct conditional price for the centered binary comparator, not a proof of a sign for the complete correction.
