# A centered binary resolvent criterion for the true marked mean

Additional calculation pending independent review. It uses the scalar identities of [the smoothed constant mass note](round-266-smoothed-constant-mass.md) and the genuine operators and radii of [R265](../checkpoints/round-265.md). Treat only the exact smooth mean in the critical branch \(E_b=O(\sqrt T)\), \(\rho=T^{-2}G^{-2}\), \(G=\log(2+T)\). The central annulus, activity, original debit and signed speed replacement remain in the joint comparison.

Use \(e=e_0\), \(q=Pe\), \(a=L_cQq\), \(y=PD_bj\), \(\ell=1-M_b(0)\), and \(k_0=q^{\mathsf T}Qq\). Let \(R_c=(L_cQL_c-i\rho I)^{-1}\) on the centered space and \(R=(LQL-i\rho I)^{-1}\) there for \(L=L_c+\ell qq^{\mathsf T}\). Write
\[
 r=q^{\mathsf T}R_cq,\qquad w_a=q^{\mathsf T}R_ca,\qquad r_a=a^{\mathsf T}R_ca .
\]
For \(u=q^{\mathsf T}RPv\), \(z=q^{\mathsf T}QLRPv\), the exact resolvent identity gives
\[
 \mathsf W\binom{u}{z}=\binom{q^{\mathsf T}R_cPv}{a^{\mathsf T}R_cPv},\qquad \mathsf W=\begin{pmatrix} A&\ell r\\ \ell(r_a-k_0)&A\end{pmatrix},\quad A=1+\ell w_a .
 \tag{1}
\]
In fact \(R-R_c=-\ell R_c(aq^{\mathsf T}+q(a+\ell k_0q)^{\mathsf T})R\) and \(q^{\mathsf T}QL=(a+\ell k_0q)^{\mathsf T}\), which give each row.

## Relations between the scalar entries

Use the \(r_N,r_B,D_c,\alpha_\rho,\omega_\rho\) from the preceding note, \(s=|\alpha_\rho|\), and \(\xi=\xi_B(e)=i\overline{\omega_\rho}/\rho\). For \(\xi_S(f)=j_S^{\mathsf T}R_0P_Sf\) and any full vectors \(f,g\), eliminating the constant constraint and then \(-yy^{\mathsf T}\) gives
\[
 (Pf)^{\mathsf T}R_cPg
 = f^{\mathsf T}R_0g+
 \begin{pmatrix}\xi_B(f)&\xi_N(f)\end{pmatrix}
 \begin{pmatrix}
  -\alpha_\rho/(r_BD_c)&-1/(r_BD_c)\\
  -1/(r_BD_c)&(4-1/r_B)/D_c
 \end{pmatrix}
 \binom{\xi_B(g)}{\xi_N(g)} .
 \tag{2}
\]
The constraint first subtracts the product of \(\xi_B+\xi_N\) divided by \(r_B+r_N\). The rank-one correction then adds the product of \(2(r_N\xi_B-r_B\xi_N)\) divided by \((r_B+r_N)r_BD_c\). Combining the entries gives (2). It yields, with \(r_e=e^{\mathsf T}R_0e\) and \(\beta=\xi_N(v)\),
\[
 r=r_e-\frac{\alpha_\rho\xi^2}{r_BD_c},\qquad
 q^{\mathsf T}R_cPv=-\frac{\xi\beta}{r_BD_c}.
 \tag{3}
\]

For the mixed entry, take the full representative \(\widetilde a=e-D_bKe\). Its positive part is \(-\Lambda_{0,B}e/2+j_B/\sqrt n\), so \(e^{\mathsf T}R_0\widetilde a=-(1+i\rho r_e)/2+\xi/\sqrt n\). Using the two \(\xi\)-values of \(\widetilde a\) from the preceding note in (2), the terms \(\xi/\sqrt n\) cancel, leaving
\[
 w_a=-\frac{1+i\rho r}{2}+\frac{\xi\omega_\rho}{2r_BD_c},
 \qquad
 \xi\omega_\rho=\frac{i}{\rho}|\omega_\rho|^2.
 \tag{4}
\]
Since \(4r_BD_c=1-s^2+is^2/t\), \(t=\rho/4\), and \(\operatorname{Im}r\ge0\), this gives \(\operatorname{Re}w_a\ge-1/2\). Uniformly for \(s\) bounded below by any positive absolute constant, \(|w_a|\ll1\) and
\[
 |\operatorname{Im}w_a|\ll \rho(1+|r|).
 \tag{5}
\]

On the same subclass,
\[
 r_a-k_0=-i\rho\overline r+O(\rho+n^{-1/2}).
 \tag{6}
\]
For this step take \(g=(I-D_bQ)e\), so \(a=Pg+y/\sqrt n\). Its positive part is \(-\Lambda_{0,B}e/2\), and its negative part is \(2P_N\mathcal Q_+e\). The binary block identities yield
\[
 g^{\mathsf T}R_0g=e^{\mathsf T}Qe-i\rho\overline{r_e}
                                 -\frac{\rho^2}{4}(r_e+\overline{r_e}).
\]
In detail, the positive part gives \(e^{\mathsf T}\Lambda_{0,B}e/4+i\rho/4-\rho^2r_e/4\). For the negative part use \(F=\mathcal Q_+P_N\mathcal Q_+\), \(e_+=\mathcal Q_+e\); the form is \(e_+^{\mathsf T}F(F-itI)^{-1}e_+=\|e_+\|^2-\kappa\), where \(\kappa=-it\,e_+^{\mathsf T}(F-itI)^{-1}e_+\). Since \(e\) is supported on \(B\), the principal-plane map on \(B\) gives \(\overline\kappa=-i\rho(1+it)r_e-it\). Adding the forms gives the displayed identity. In (2), \(\xi_B(g)=(\overline{\omega_\rho}-1/\sqrt n)/2\) and \(\xi_N(g)=(1/\sqrt n-\omega_\rho)/2\). The two coefficients in the first row of (2) are \(O(\rho)\) and the lower diagonal is \(4/\alpha_\rho+O(\rho)\). Therefore the correction in (2) is \(\omega_\rho^2/\alpha_\rho+O(\rho+n^{-1/2})\). In the binary term substitute \(r_e=r+\alpha_\rho\xi^2/(r_BD_c)\) and \(\rho\overline{r_BD_c}=-is^2+O(\rho)\). The term from that substitution is \(-\omega_\rho^2/\alpha_\rho+O(\rho)\). The two leading terms cancel. Finally, both \(y^{\mathsf T}R_cPg\) and \(y^{\mathsf T}R_cy\) are \(O(1)\) by (4) of the preceding note and the block tests, so the replacement of \(Pg\) by \(a\) adds \(O(n^{-1/2})\). Use \(e^{\mathsf T}Qe=k_0+1/n\) to obtain (6).

## Conditional payment of the true marked mean

For actual critical primes, \(|x_b(0)|=O(1)\) as shown in the preceding note, so \(\ell\asymp1\) and \(\operatorname{Re}A\ge(1+M_b(0))/2\gg1\). Equations (5)–(6) give
\[
 \det\mathsf W=A^2+i\ell^2\rho |r|^2+O\big((\rho+n^{-1/2})|r|\big).
\]
This implies \(|\det\mathsf W|\gg1+\rho |r|^2\) for large \(T\) whenever \(s\) is bounded below. Indeed, put \(X=\sqrt{\rho}|r|\) and note \(n\rho\to\infty\). On \(0\le X\le1\) the real part is bounded below by a positive constant, since \(|\operatorname{Im}A|=O(\rho+\sqrt{\rho}X)\) and the error is \(o(1)\). For \(X>1\) the imaginary term \(\ell^2X^2\) dominates both \(O(\rho+\sqrt{\rho}X)\) and \(O((\sqrt{\rho}+(n\rho)^{-1/2})X)\).

The right side of (1) is \(O(\rho^{-1/2})\). The first row uses (3), \(\beta=O(\rho^{-1/2})\) and \(|\xi|\le\rho^{-1}\). The second uses \(a=L_cQq\) and the contraction interpolation \(\|L_cR_c\|\ll\rho^{-1/2}\), applied to \(I-KPD_bP\). By (6) and \(|r|\le\rho^{-1}\), \(|r_a-k_0|\ll1\). Inverting (1) yields
\[
 \rho|u|\ll\sqrt{\rho}\frac{1+|r|}{1+\rho |r|^2},
 \qquad \rho|z|\ll\sqrt{\rho}.
\]
The two left boundary rows in (6) of the preceding note are \(O(1)\) here. Inserting these estimates into its exact true tested identity (7), and replacing \(y\) by \(h\) with its \(O(m\mu/\sqrt n)\) error, gives
\[
 \big|m\mu\langle h,L_\rho(\Lambda)Pv\rangle\big|
 \ll \frac1G\left(1+\frac{|q^{\mathsf T}R_c q|}{1+\rho |q^{\mathsf T}R_cq|^2}\right).
 \tag{7}
\]
In particular, a fixed positive lower bound for \(s\) and \(|q^{\mathsf T}R_cq|=o(T^{1/4}G)\) pay the complete true mean in the critical branch. The bound also pays it if \(|q^{\mathsf T}R_cq|/(T^{7/4}G)\to\infty\). The comparison still needs the true annulus at the full original signed debit, and the smooth complementary activity unless it has its own payment.

On the same eight small prime runs as the preceding note, the computed \(|r|\) lies below \(0.31\) and \(|\det\mathsf W|\) lies between \(0.83\) and \(1.04\) in binary64. The exact formulas in (3) for \(r\) and in (4) matched direct solves within \(6\cdot10^{-12}\); the magnitude of the remainder in (6) divided by \(\rho+n^{-1/2}\) was below \(0.14\) on these inputs. These are finite diagnostics. No prime-uniform estimate for \(s\) or \(r\), or decision-scale joint estimate, follows from them.

A separate local Arb/Acb check used 512-bit arithmetic and the orbit construction in [the R266 replay](../../research/paley-266-gram-resonant-weights-check.py) for its two primes and \(\eta=119/1000\). Direct full-space zero extensions of the centered resolvents were solved with centered tests. The complex residuals for (1), (3) and (4) each enclosed zero and had moduli below \(10^{-35}\). The following values are rounded displays of the enclosures.

| \(p\) | \(s\) | \(\lvert r\rvert\) | \(\lvert\det\mathsf W\rvert\) | Scaled remainder in (6) |
|---:|---:|---:|---:|---:|
| 53 | 0.431866358829 | 0.309369468094 | 0.837435811066 | 0.098783300267 |
| 181 | 0.349699777228 | 0.204958308673 | 0.951733195418 | 0.080475351050 |
