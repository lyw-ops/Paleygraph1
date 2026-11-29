# The constant row as a signed outgoing-velocity test

Post-assignment calculation pending review. Use the complete critical marked mean and the exact two-row formula in the [R270 constant-atom proposal](round-270-centered-constant-atoms.md). The estimates below are conditional on the proposed mass premise \(s\gtrsim T^{-3/4}/G\), \(G=\log(2+T)\). They keep the genuine central annulus and original signed debit as in [R269](../checkpoints/round-269.md).

Set \(Q_c=(P+K)/2\), \(C_c=P_NQ_cP_N\), \(A=P_NQ_c\), \(\rho=T^{-2}G^{-2}\), \(t=\rho/4\), \(R_n=(C_c-itI_N)^{-1}\). The actual terminal negative coordinates are \(N\), with the mark excluded. The hinge \(v\) is supported on \(N\) and the actual outgoing cold velocity is \(\delta_b\). Write \(\delta_N=P_N\delta_b\), \(j_N=P_Nj\), \(f=\phi^0(x_b)\), \(\mu=\langle j,f\rangle/2>0\). The centered cold identity gives
\[
 \delta_N=\mu j_N+Af,\qquad AA^{\mathsf T}=C_c.
\]
It follows by restricting \(Q_cf=(f+x_b)/2+\delta_b-\mu j\) to the negative coordinates.

Let \(G_*\) be the true complex constant-row multiplier in equation (1) of the R270 proposal. The stated mass premise gives \(|G_*|\ll m\mu\rho\) from the marked determinant bounds, with \(m\asymp T\). On any spectral band \(J\) of \(C_c\),
\[
 G_*j_N^{\mathsf T}\mathbf1_J(C_c)R_nv
 =\frac{G_*}{\mu}\delta_N^{\mathsf T}\mathbf1_J(C_c)R_nv
      -\frac{G_*}{\mu}f^{\mathsf T}A^{\mathsf T}\mathbf1_J(C_c)R_nv.
\]
The error on the right is \(O(T^{1/4}/G)\), since
\[
 \|A^{\mathsf T}\mathbf1_J(C_c)R_n\|^2
 \le \sup_{\lambda\ge0}\frac{\lambda}{\lambda^2+t^2}
 =\frac1{2t},\qquad
 \|f\|=\sqrt{E_b+4}=O(T^{1/4}).
\]
The estimate also applies separately to the real and imaginary resolvent weights. It uses \(|G_*|/\mu\ll m\rho\), so a lower bound on \(\mu\) is unnecessary. At the exact zero atom the two source rows agree after the factor \(\mu\), since \(P_0Af=0\).

## Different retained real and imaginary frequencies

Use the proposed replacement by the full signed \(b_{\rm cut}\) in the marked row of R270, and put \(J_*=G_*/\mu\). For the constant row define
\[
 D_R=\delta_N^{\mathsf T}\,
      \mathbf1_{(L_R,U_R)}(C_c)
      \frac{C_c}{C_c^2+t^2I}\,v,\qquad
 D_I=\delta_N^{\mathsf T}\,
      \mathbf1_{[0,U_I)}(C_c)
      \frac{t}{C_c^2+t^2I}\,v
\]
with
\[
 L_R=\min\{t,T^{-7/4}G^{-2}\sqrt{s}\},\qquad
 U_R=T^{-3/2}/G,\qquad U_I=T^{-7/4}G^{-3/2}.
\]
All cuts are on the original \(C_c\), with endpoint equality in the paid regions. The unchanged complex multiplier then gives the mean formula
\[
 \mathcal M
  =(\operatorname{Im}J_*)D_R+(\operatorname{Re}J_*)D_I
       +\operatorname{Im}(K_* b_{\rm cut})
       +O(T^{1/4}/\sqrt G).
 \tag{1}
\]

For the upper real region, use \(\lambda/(\lambda^2+t^2)\le U_R^{-1}\), and for the upper imaginary region use \(t/(\lambda^2+t^2)\le t/U_I^2\). The actual bound \(\|\delta_N\|=O(T^{-1/4})\) makes the resulting weighted costs \(O(T^{1/4}/G)\) in both cases. For the lower real region, first use the same-band identity above to test \(j_N\), at the stated \(O(T^{1/4}/G)\) cost. The exact centered constant identity \(s^{-1}=|1+j_N^{\mathsf T}R_nj_N|\) gives
\[
 \|\mathbf1_{[0,t]}(C_c)j_N\|^2\le 2t/s
\]
by its imaginary part. At \(\lambda\le L_R\le t\) the real transfer is bounded by \(L_R/t^2\). Its weighted price is therefore \(O(m\mu L_R/\sqrt{\rho s})=O(T^{1/4}/G)\). The error of the marked row is the inherited proposed \(O(T^{1/4}/\sqrt G)\). The shifts and full \(r\) in the marked coefficients are unmodified.

The exact zero contribution in (1) is \((\operatorname{Re}J_*)\langle P_0\delta_N,v\rangle/t\). Under the one-sided coefficient bound in the R270 proposal, a sufficient atom condition is
\[
 [-\langle P_0\delta_N,v\rangle]_+=o(T^{-3/4}).
\]
This retains the actual signed overlap rather than the whole norm of the atom. It leaves the surrounding nonzero part of \(D_I\), the real pairing \(D_R\), the marked term and the signed annular comparison to control.

A local 1024-bit Arb/Acb check used the genuine even-coordinate orbit and marked pivot in the [R269 replay](../../research/paley-269-schur-two-velocity-tests-check.py) at \(p=53,181\) and \(\eta=119/1000\). The full row difference agrees with the displayed \(Af\) correction, and its modulus is strictly within the finite bound \(|G_*|\|f\|/(\mu\sqrt{2t})\). The diagnostic below reports only the constant row.

| \(p\) | Full constant row | Full outgoing-velocity replacement | Velocity replacement with both cuts |
|---:|---:|---:|---:|
| 53 | −0.018581603700 | +0.002021520858 | +0.002722639515 |
| 181 | −0.004777866877 | −0.000693395073 | −0.000759341367 |

The finite signs show why the error of the source replacement is needed when using it in the signed ledger. These checks establish no asymptotic estimate on the two surviving terms.

## A bounded replacement for the full constant-row multiplier

The leading multiplier in the R270 atom draft approximates the *full* tested constant row at a subcritical rate. With \(W=|\omega|/s\), \(X=\sqrt\rho|r|\) and \(\ell=1-M_b(0)\), set
\[
 A^\circ=1-\ell/2+(\ell/2)(\rho\operatorname{Im}r+W^2),\qquad
 \gamma=\frac{\ell W^2}{2A^\circ},\qquad B_0=\frac{\ell X}{A^\circ}.
\]
At the actual critical prime mark \(0\le\gamma<1\), since \(1-\ell/2>0\) and \(\operatorname{Im}r\ge0\). The exact mixed-row real part differs from \(A^\circ\) by
\[
 O\!\left((1+W^2)(\rho/s^2)^2\right).
\]
Indeed its \(W^2\) term has factor \(s^4/(t^2(1-s^2)^2+s^4)\). Both real parts are comparable to \(1+W^2\) under \(s\gtrsim T^{-3/4}/G\). Replace \(A_R\) by \(A^\circ\) in the leading-multiplier formula of the [atom draft](round-270-centered-constant-atoms.md). The resulting relative change in \(A_R/(A_R^2+i\ell^2X^2)\) is bounded by \(O((\rho/s^2)^2)\) at scale \((1+W^2)^{-1}\). Thus with
\[
 G^\circ=-\frac{m\mu\rho}{2}
       \left(1-\frac{\gamma}{1+iB_0^2}\right)
\]
one has \(|G_*-G^\circ|\ll (m\mu\rho)\sqrt\rho/s\). This includes the error already present in the leading-multiplier formula.

The exact positive compression gives
\(\|R_nj_N\|^2=t^{-1}\operatorname{Im}(j_N^{\mathsf T}R_nj_N)\le1/(ts)\).
The signed error in testing the full row \(j_N^{\mathsf T}R_n v\) is therefore
\[
 O\!\left(\frac{\mu}{G}\sqrt\rho\,s^{-3/2}\right)
       =O(T^{1/8}/\sqrt G).
\]
The velocity replacement and frequency prices in (1) apply with \(G^\circ\) because \(|G^\circ|\ll m\mu\rho\). In particular the real and imaginary coefficients of \(G^\circ/\mu\) are both nonpositive. The resulting signed mean formula is
\[
 \mathcal M=
  -\frac{m\rho}{2}
    \left\{\frac{\gamma B_0^2}{1+B_0^4}\,D_R
          +\left(1-\frac{\gamma}{1+B_0^4}\right)D_I\right\}
       +\operatorname{Im}(K_*b_{\rm cut})+O(T^{1/4}/\sqrt G).
 \tag{2}
\]
The quantities \(D_R,D_I\) retain the actual velocity and actual hinge. The same nonnegative scalar weights can multiply their negative parts for a sufficient upper estimate of the constant-row contribution. Formula (2) still needs verification of the mass premise and the actual signed overlap bounds uniformly on primes.

The 1024-bit marked pivot from the R269 replay also tests this multiplier on \(53,181\) at \(\eta=119/1000\), and \(97,389\) at \(\eta=1/200\) with the corresponding primitive generators. The full tested errors \(\lvert(G^\circ-G_*)j_N^{\mathsf T}R_n v\rvert\) are enclosed near \(0.00720096,\ 0.000834305,\ 0.00193950,\ 0.000355997\), respectively. All four rows enclose strictly negative real and imaginary parts of \(G^\circ/(m\mu\rho)\). These finite checks use the complete actual receiver and leave the asymptotic rate to the displayed estimate.

## Keeping both terms of the marked multiplier at a smaller mass scale

The exact two-row identity in the R270 atom proposal uses \(K_*'\) before dropping the term proportional to \(D_z A_m\). Keeping that term allows the frequency reduction with the weaker mass premise \(s/\sqrt\rho\to\infty\). This version keeps the exact \(G_*\) as well. It does not use the leading phase or the one-sided atom estimate above.

Write \(L=1+W^2\), \(\varepsilon_0=\sqrt\rho/s=o(1)\). The determinant proof and the bound \(|G_*|\ll m\mu\rho\) in the atom proposal only use this smallness, together with the critical prime root bound. In the exact \(K_*'\) one has
\[
 |K_*'|\ll \frac{\mu}{G}\left\{
  \frac{WX}{L^2+X^2}+\varepsilon_0\frac{WL}{L^2+X^2}\right\},
\]
because \(|D_z|\ll W/s\), \(|A_m|\ll L\), and \(|\Delta|\gg L^2+X^2\). Denote the bracket by \(\chi_1(X)\). Then
\(\chi_1(X)^2 X,\ \chi_1(X)^2 L,\ \chi_1(X)^2=O(1)\) for \(X\ge0\), by \(W^2\le L\) and \(\varepsilon_0\le1\). The exact centered bridge \(|\widehat r|\ll |r|+L/s\) consequently gives
\(\chi_1(X)^2|\widehat r|\ll\rho^{-1/2}\).

The R269 marked-velocity transfer applies with \(\chi_1\) in place of \(\chi\). In detail, the normalized positive bulk source differs from \(w_c\) by \(Q_cP_N\) applied to the negative activation and negative velocity, plus its marked velocity component proportional to \(w_c\). Those sources cost \(O(\sqrt T)\), \(O(T^{-1/2})\), and \(O(T^{-1/2}/\sqrt\rho)=O(\sqrt T G)\), respectively, in squared weighted norm. The low-frequency and low-real prices follow from \(\chi_1^2\operatorname{Im}\widehat r\ll\rho^{-1/2}\), and the high-frequency and high-imaginary prices use the actual \(\|\delta_b\|\ll T^{-1/4}\). Their square roots multiplied by \(\mu/G\) again cost \(O(T^{1/4}/\sqrt G)\). Thus the same phase-specific \(b_{\rm cut}\) may be multiplied by the exact \(K_*'\).

Meanwhile the constant-row replacement and \(L_R,U_R,U_I\) cuts above only need \(|G_*|\ll m\mu\rho\) and the exact identity for \(s^{-1}\). They still cost \(O(T^{1/4}/G)\). Consequently under \(s/\sqrt\rho\to\infty\), an alternative signed reduction is
\[
 \mathcal M=(\operatorname{Im}J_*)D_R
             +(\operatorname{Re}J_*)D_I
             +\operatorname{Im}(K_*'b_{\rm cut})
             +O(T^{1/4}/\sqrt G),
 \qquad J_*=G_*/\mu .
\]
Both coefficients use the actual full resolvents. This condition concerns the weak mass threshold needed just to use the signed formulas. The frequency pairings and the comparison with the true annulus still require uniform prime bounds.
