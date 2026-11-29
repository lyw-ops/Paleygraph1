# R248 hard endpoint and the marked Schur gap

The centered hard pencil has an exact two-column correction to a positive operator that separates the two Fourier sectors. Its regularized marked Schur scalar is comparable to \((1+E)^{-1}\) for the actual endpoint energy \(E\). The mean adjustment in that scalar is quantified by the smaller of the two scalar sector energies from R234. The required prime-uniform bound remains open. [R248 mission](../coordination/missions/round-248/hard-root-schur-reduction.md)

## Hard endpoint identities

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(t_*=\frac12\log(4T+1)\). Write
\[
r=(4T+1)^{-1},\qquad \rho=1-r,\qquad \alpha=1+r,\qquad
\delta=\rho/\alpha,\qquad \gamma=1-\delta,\qquad \kappa=\rho\alpha .
\]
Use counting norms and the actual zero-floor stationary row \(w=\delta K u\), with \(u_i=|w_i|\) off the root and \(u_0=\sqrt{w_0^2+4}\). Let \(j=\mathbf1/\sqrt n\), \(P=I-jj^{\mathsf T}\), \(q=P e_0\), \(E=\|w\|^2\), \(g=\langle j,u\rangle/2\), and \(P_s=(P+sK)/2\) for \(s\in\{+1,-1\}\). On \(\operatorname{ran}P\), the real symmetric Paley operator \(K\) is an involution. Its entries have absolute value at most \(\sqrt p/n\).

Set \(D_0=w_0/u_0\), \(D_i=\operatorname{sgn}w_i\) off the root, and choose a value in \(\{+1,-1\}\) at each bulk zero for both sector decompositions. The formulas hold on the whole centered space. On the inversion-even space choose the same sign on each inversion orbit of bulk zeros. The notation \(D\) denotes the corresponding diagonal matrix. With \(F=PDP|_{\operatorname{ran}P}\), set
\[
A=K-\delta F,\qquad v=P D j,\qquad
\epsilon=1-D_0^2=4/u_0^2,\qquad V=[\sqrt\epsilon\,q,\ v].
\]
The singular gap follows from \(\|F\|\le1\) and the centered involution identity, giving \(\|Ax\|\ge\gamma\|x\|\) on \(\operatorname{ran}P\). Because \(K w=\delta P u\), \(D w=u-4e_0/u_0\), and \(D u=w\), the two exact responses satisfy
\[
 A w=\frac{4\delta}{u_0}q,\qquad
 A(Pu)=\frac{1-\delta^2}{\delta}w+2\delta g v.                    \tag{1}
\]
Squaring \(w=\delta K u\) gives \(1-g^2=rE/\rho^2\), hence \(E=O(T)\) and \(0<g\le1\). The entry bound gives \(|w_0|\le2\delta g\sqrt{p/n}=O(1)\). Applied to \(K w\), it gives
\(\delta(u_0-2g/\sqrt n)\le2g\sqrt{p/n}\), so \(g\gtrsim1\) since \(u_0\ge2\). In particular \(\epsilon\asymp1\) and all comparisons are uniform over the full energy range. [Hard stationary normalization](gpt-damped-trial-audit-227.md#prescribed-width-and-energy-comparison) · [Centered pencil and spectral gap](gpt-secant-root-prime-estimate-247.md#actual-secant-and-centered-pencil)

## Positive base and exact correction

All identities below act on the centered space. Since \(I-D^2=\epsilon e_0e_0^{\mathsf T}\),
\[
 I-F^2=P(I-D^2)P+P D j j^{\mathsf T}D P
       =\epsilon qq^{\mathsf T}+vv^{\mathsf T}=VV^{\mathsf T}.       \tag{2}
\]
Write \(G=(AK+KA)/2\). The sector decomposition gives
\[
\begin{aligned}
G &= \gamma I+\delta\sum_s P_s(I-sD)P_s,\\
M_z &= A^2+zI+\delta^2VV^{\mathsf T}\\
    &= (\gamma^2+z)I+2\delta\sum_s P_s(I-sD)P_s
       \qquad(z\ge0).
\end{aligned}                                                       \tag{3}
\]
Both \(M_z\) and \(R_z=A^2+zI\) are positive definite. The block matrix with diagonal blocks \(M_z,I_2\) and off-diagonal blocks \(\delta V,\delta V^{\mathsf T}\) is positive definite because its Schur complement of \(I_2\) is \(R_z\). Consequently the Schur complement of \(M_z\),
\[
S_z=I_2-\delta^2V^{\mathsf T}M_z^{-1}V,
\]
is positive definite. The same two block inversions give the exact identity
\[
 S_z^{-1}=I_2+\delta^2V^{\mathsf T}R_z^{-1}V.                        \tag{4}
\]
These identities hold also if the two defect columns are linearly dependent. Define the marked scalar
\(\sigma_z=(S_z)_{11}-(S_z)_{12}^2/(S_z)_{22}\). Its inverse is \((S_z^{-1})_{11}\). Formula (1) with \(\epsilon u_0^2=4\) gives
\[
 \sigma_0^{-1}=1+\delta^2\epsilon\,\|A^{-1}q\|^2=1+E/4 .
\]
For \(0\le z\le\gamma^2\), the singular gap yields
\(\frac12 A^{-2}\preceq R_z^{-1}\preceq A^{-2}\). Thus
\[
 \boxed{\quad
 1+E/8\ \le\ \sigma_z^{-1}\ \le\ 1+E/4
 \qquad(0\le z\le\gamma^2).
 \quad}                                                            \tag{5}
\]
In particular, with the proposed regularization \(z=\gamma^2\), the condition \(\sqrt T\,\sigma_z\to\infty\) is equivalent to \(E=o(\sqrt T)\) along eligible primes. The R227 and R220 D2 transfer then gives the original fixed-threshold credited squared tail \(o(n^{7/6})\), with \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and original orbit floor \(1/T\). This transfer uses the endpoint energy as a sufficient condition for the tail. [R227 first-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

## Sector formulas and the mean adjustment

For each \(s\), let \(C_s\) be the diagonal indicator of the bulk sign \(-s\). Then \(I-sD=2C_s+(1-sD_0)e_0e_0^{\mathsf T}\). With \(q_s=P_s e_0\), \(v_s=P_s v\), and \(t_s=P_s C_s j\), one has
\[
\begin{aligned}
v_s &=-2s t_s-\frac{s(1-sD_0)}{\sqrt n}q_s,\\
M_{z,s}
  &=\frac4{\alpha^2}\bigl(N_{s,z}+c_s q_sq_s^{\mathsf T}\bigr),\qquad
N_{s,z}=(r^2+\alpha^2z/4)I+\kappa P_s C_s P_s,\qquad
c_s=\frac{\kappa(1-sD_0)}2 .
\end{aligned}
\]
On each sector define \(\zeta_s=\langle q_s,N_{s,z}^{-1}q_s\rangle\), \(b_s=\langle q_s,N_{s,z}^{-1}v_s\rangle\), \(d_s=\langle v_s,N_{s,z}^{-1}v_s\rangle\), and \(L_s=1+c_s\zeta_s\). Adding the root term by the one-column inverse formula gives the complete two-by-two matrix
\[
 S_z=I_2-\frac{\rho^2}{4}\sum_s
 \begin{pmatrix}
  \epsilon\zeta_s/L_s & \sqrt\epsilon\, b_s/L_s\\
  \sqrt\epsilon\, b_s/L_s & d_s-c_s b_s^2/L_s
 \end{pmatrix}.                                                     \tag{6}
\]
In particular \(\rho^2\epsilon/(4c_s)=\delta(1+sD_0)/2\), so the first diagonal entry is
\[
 (S_z)_{11}=\gamma+\frac{\delta}{2}\sum_s\frac{1+sD_0}{1+c_s\zeta_s}.
                                                                    \tag{7}
\]
At \(z=\gamma^2\), \(N_{s,z}=2r^2 I+\kappa P_sC_sP_s\). Its rooted quadratic is therefore between \(2\mathcal Z_s\) and \(4\mathcal Z_s\) in the notation of R234. Let \(x_s\) be the two nonnegative R234 scalar energies, with \(x_++x_-=E\). In equation (2) of that report, the denominator in \(U_s\) lies between \(g^2(1+x_s)\) and \(1+x_s\), because \(rx_s/\rho^2\le1-g^2\). Its numerator is \((1+x_s)x_{-s}+x_s\). Consequently \(U_s=O(1+x_{-s})\), while equation (3) there gives \(\mathcal Z_s\gtrsim x_{-s}\) whenever \(x_{-s}\) exceeds an absolute constant. A uniform positive lower bound for \(\mathcal Z_s\) follows from \(\|q_s\|^2=(1-1/n+s K_{00})/2\gtrsim1\) for sufficiently large eligible primes and the bounded norm of its defining matrix. Hence \(\zeta_s\asymp 1+x_{-s}\). Since \(E=O(\gamma^{-1})\), (5) and (7) imply
\[
 (S_z)_{11}\asymp (1+\min_s x_s)^{-1},\qquad
 \frac{\sigma_z}{(S_z)_{11}}\asymp\frac{1+\min_s x_s}{1+E}
 \qquad(z=\gamma^2).                                                 \tag{8}
\]
This gives comparable marked and adjusted gaps whenever both scalar sector energies are a fixed fraction of \(E\). Along any growing-energy subsequence with \(\min_s x_s=o(E)\), the ratio tends to zero. The scope concerns the actual R234 sector energies and gives no assertion that such subsequences occur through primes. [R234 paired sector identities](gpt-adaptive-paired-damping-234.md#stationary-quantities-and-uniform-sector-comparison)

## Conditioning and a positive variational formula

The second identity in (1) gives
\[
 A^{-1}v
   =\frac{K w-(1-\delta^2)A^{-1}w}{2\delta^2 g}.
\]
Using the singular gap and \(g\gtrsim1\) yields \(\|A^{-1}v\|\lesssim\sqrt E\), since \((1-\delta^2)/\gamma=1+\delta\). Together with the exact marked response and (4), this gives \(S_z^{-1}\preceq C(1+E)I_2\) at every \(z\ge0\). At \(0\le z\le\gamma^2\) formula (5) also gives \(\lambda_{\max}(S_z^{-1})\gtrsim1+E\). In particular
\[
 (S_z)_{22}\gtrsim (1+E)^{-1}\gtrsim T^{-1},\qquad
 \lambda_{\min}(S_z)\asymp \sigma_z\asymp (1+E)^{-1}
 \quad(0\le z\le\gamma^2).                                           \tag{9}
\]
These statements require the canonical identities at the frozen hard endpoint. No derivative of the sign matrix is used.

There is a positive expression for \(\sigma_z\) even when the mean denominator is small. For \(c=(1,b)^{\mathsf T}\), complete the square in \(x\in\operatorname{ran}P\) to obtain
\[
 c^{\mathsf T}S_z c
  =\min_x\left[\|Ax\|^2+z\|x\|^2+\|c-\delta V^{\mathsf T}x\|^2\right].
\]
Minimizing in \(b\) gives the exact formula
\[
 \boxed{\quad
 \sigma_z=\min_{x\in\operatorname{ran}P}
       \left[\|Ax\|^2+z\|x\|^2+(1-\delta\sqrt\epsilon\,x_0)^2\right].
 \quad}                                                             \tag{10}
\]
Equivalently one can first remove the mean column in the base and use
\(\sigma_z=1-\delta^2\epsilon\langle q,(R_z+\delta^2\epsilon qq^{\mathsf T})^{-1}q\rangle\).
Formula (10) displays the same scalar as a sum of nonnegative costs. Formula (6) exposes the signed cross measurement in the sector representation.

The prime-uniform estimate in cand:hard-root-schur-gap remains open. This report establishes its exact transfer and the relation to the true sector heights. No numerical evidence or ordered nonzero-frequency Jacobi pairing enters the argument. The original first credited tail and theta asymptotic remain open.
