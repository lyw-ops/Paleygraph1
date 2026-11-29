# The smoothed constant mass in the centered binary mean

Post-dispatch calculation pending independent review. Keep the exact charged comparison of [R265](../checkpoints/round-265.md) and the complete true marked mean. This calculation concerns the centered binary comparator \(\Lambda_c=L_cQL_c\), \(L_c=PL_0P\), from [the five-column note](round-265-five-terminal-boundary-columns.md). The two linear marked columns remain in the true correction.

Use \(P_N,P_B\) for the binary sign coordinate projections, \(j_N=P_Nj,j_B=P_Bj\), \(R_0=(\Lambda_0-i\rho I)^{-1}\), \(y=PD_bj\), and \(\beta=j_N^{\mathsf T}R_0v\) with the actual uncentered hinge supported on \(N\). Put \(r_N=j_N^{\mathsf T}R_0j_N,\ r_B=j_B^{\mathsf T}R_0j_B\). Equation (10) of the five-column note gives
\[
 y^{\mathsf T}(\Lambda_c-i\rho I)^{-1}Pv=-\frac{2\beta}{D_c},\qquad
 D_c=1-4r_N+\frac{r_N}{r_B}.
\]
The case \(j_B=0\) has \(y=0\). Otherwise \(\operatorname{Im}r_B>0\).

Let \(\sigma\) be the spectral probability measure of \(\mathcal Q_+P_N\mathcal Q_+\) at \(j\) on the plus space, where \(\mathcal Q_+=(I+Q)/2\), and set \(t=\rho/4\). Its principal-plane formulas give
\[
 r_N=\frac14\int\frac{\lambda}{\lambda-it}\,d\sigma,\qquad
 r_B=-\frac14\int\frac{1-\lambda}{\lambda+it}\,d\sigma.
\]
The formulas include atoms at \(0\) and \(1\). With \(\alpha_\rho=1-4r_N\), they give
\[
 \begin{split}
 \alpha_\rho&=\int\frac{-it}{\lambda-it}\,d\sigma,\qquad |\alpha_\rho|\le1,\\
 4r_B&=1+(i/t-1)\overline{\alpha_\rho},\\
 (4r_B)D_c&=1+(i/t-1)|\alpha_\rho|^2.
 \end{split}
 \tag{1}
\]
For \(0<t\le1/4\), put \(s=|\alpha_\rho|>0\). If \(s\ge t\), then \(|4r_B|\le 1+2s/t\le3s/t\), while the numerator in (1) has imaginary magnitude \(s^2/t\). If \(s<t\), its real part is \(1-s^2\ge15/16\) and the denominator is at most \(3\). Thus \(|D_c|\ge s/3\). The same spectral formula also gives
\[
 \|R_{0,N}j_N\|^2=\frac1{16}\int\frac{\lambda}{\lambda^2+t^2}\,d\sigma
                 =\frac{-\operatorname{Im} \alpha_\rho}{16t}.
\]
Consequently, for the normalized hinge (including \(v=0\)),
\[
 \left|m\mu\,\big\langle y,L_\rho(\Lambda_c)Pv\big\rangle\right|
 \ll m\mu\,\frac{\sqrt{\rho}}{\sqrt{|\alpha_\rho|}}.
 \tag{2}
\]
Here \(L_\rho(X)=\rho^2(X^2+\rho^2 I)^{-1}\). Pairings with the complex resolvent use ordinary transpose, and (2) follows by taking the imaginary part after multiplying by \(\rho\).

In addition,
\[
 \operatorname{Re}\alpha_\rho=\int\frac{t^2}{\lambda^2+t^2}\,d\sigma
        =\rho\,\operatorname{Im}(j^{\mathsf T}R_0j)
        =\rho\,\mathscr H_{11}.
 \tag{3}
\]
Thus the smoothed spectral mass in the constant column, including mass in a neighborhood of zero, can pay the centered binary mean without a lower bound for the exact zero atom. At \(E_b=O(\sqrt T)\) and \(\rho=T^{-2}G^{-2}\), (2) is subcritical if \(T^{1/2}G^2|\alpha_\rho|\to\infty\). In particular a fixed positive lower-bound multiple of \(T^{-1/2}\) in (3) gives \(O(T^{1/4}/G)\). Through \(8T\), at \(\rho=T^{-5/2}G^{-2}\) and the audited \(\mu=O(G)\), (2) is subcritical if \(T|\alpha_\rho|\to\infty\).

The table records a local binary64 diagnostic using the genuine cold and warm orbits and witness from [the R260 replay](../../research/paley-260-cold-binary-marking-replay.py). Use \(\eta=0.119\) for \(53,181\) and \(0.005\) otherwise, \(T=\lceil n^{1/3}\rceil\), \(\rho=T^{-2}G^{-2}\), and \(\gamma=T^{3/2}G^2\). The highest Gram eigenvalue was computed by the SVD of the stacked real and imaginary binary eigenbasis coordinates of \(\sqrt{\rho}R_0V\). Exactly one computed Gram eigenvalue exceeds \(\gamma\) in each case. The positive-block small-eigenvalue column counts eigenvalues of \(P_B\mathcal Q_-P_B\) on \(B\) with absolute value below \(10^{-12}\). All displayed quantities are rounded.

| \(p\) | \(\lvert\alpha_\rho\rvert\) | \(\rho\operatorname{Im} r_B\) | Computed positive-block small-eigenvalue count is zero |
|---:|---:|---:|:---|
| 53 | 0.431866 | 0.431633 | No |
| 97 | 0.315366 | 0.315261 | Yes |
| 149 | 0.366255 | 0.366201 | No |
| 181 | 0.349700 | 0.349668 | No |
| 389 | 0.275330 | 0.274822 | Yes |
| 997 | 0.265682 | 0.264739 | Yes |
| 2417 | 0.268910 | 0.268821 | Yes |
| 5077 | 0.261790 | 0.261751 | Yes |

The two denominator expressions in (1) agreed within \(2\cdot10^{-12}\) after division by \(4r_B\), and the direct centered binary solve agreed with the corresponding ratio to \(3\cdot10^{-14}\) after the factor \(\rho\). These are floating-point checks and leave the uniform prime condition in (2) open. The true marked correction and signed joint annular comparison also remain open.

## The marked contribution through one complex boundary scalar

Keep the positive binary mark \(e=e_0\), put \(q=Pe\), \(\ell=1-M_b(0)\), \(a=L_cQq\), \(F=\mathcal Q_+P_N\mathcal Q_+\) on the plus space, and define
\[
 \omega_\rho=-it\,j^{\mathsf T}(F-itI)^{-1}\mathcal Q_+e,\qquad t=\rho/4 .
\]
The input \(v\) is unchanged. In this section \(R_c=(\Lambda_c-i\rho I)^{-1}\) and \(R=(\Lambda-i\rho I)^{-1}\) are resolvents on the centered space. The result is an exact separation of the centered binary term from the marked correction.

For any vector \(f\) set \(\xi_N(f)=j_N^{\mathsf T}R_0P_Nf\), \(\xi_B(f)=j_B^{\mathsf T}R_0P_Bf\). The constant constraint and the rank-one subtraction \(-yy^{\mathsf T}\) in the centered comparison give
\[
 y^{\mathsf T}R_cPf
   =\frac{2(r_N\xi_B(f)-r_B\xi_N(f))}{r_BD_c}.
 \tag{4}
\]
To see this, the constrained \(y\)-row is \((\xi_B-\xi_N)-(r_B-r_N)(\xi_B+\xi_N)/(r_B+r_N)\). The rank-one denominator is \(1-4r_Br_N/(r_B+r_N)=r_BD_c/(r_B+r_N)\).

For the positive binary mark, block invariance and the principal-plane map \(P_B\mathcal Q_+\) give
\[
 \xi_N(e)=0,\qquad
 \xi_B(e)=-\frac14j^{\mathsf T}(F+itI)^{-1}\mathcal Q_+e
         =\frac{i}{\rho}\overline{\omega_\rho}.
 \tag{5}
\]
The transform \(a\) is \(P\widetilde a\) for \(\widetilde a=e-D_b k\), \(k=Ke\), and its blocks are \(2P_N\mathcal Q_+e-j_N/\sqrt n\) and \(2P_B\mathcal Q_-e+j_B/\sqrt n\), with \(\mathcal Q_-=(I-Q)/2\). On \(N\), applying the \(P_N\mathcal Q_+\) map gives \(j_N^{\mathsf T}R_0 P_N\mathcal Q_+e=(1/\sqrt n-\omega_\rho)/4\). On \(B\), \(P_B\mathcal Q_-e=-\Lambda_{0,B}e/4\) and \(\Lambda_{0,B}R_{0,B}=I+i\rho R_{0,B}\), so \(\xi_B(\widetilde a)=(\overline{\omega_\rho}-1/\sqrt n)/2+r_B/\sqrt n\). Substitution in (4) yields
\[
 \begin{split}
 y^{\mathsf T}R_c q&=\frac{2i r_N\overline{\omega_\rho}}{\rho r_B D_c},\\
 y^{\mathsf T}R_c a&=-\frac1{\sqrt n}
       +\frac{\omega_\rho+(r_N/r_B)\overline{\omega_\rho}}{D_c}.
 \end{split}
 \tag{6}
\]
These identities locate all marked boundary rows of the binary mean in the one complex scalar \(\omega_\rho\).

Set \(L=K-PM_bP=L_c+\ell qq^{\mathsf T}\). The two linear marked terms and the quadratic marked term combine exactly as
\[
 y^{\mathsf T}R Pv
    = y^{\mathsf T}R_c Pv
      -\ell\left[
          (y^{\mathsf T}R_c a)(q^{\mathsf T}R Pv)
         +(y^{\mathsf T}R_c q)(q^{\mathsf T}QLR Pv)\right].
 \tag{7}
\]
Indeed in \(R-R_c=-R_c(\Lambda-\Lambda_c)R\) the sum of the marked row \(a^{\mathsf T}\) and the marked quadratic contribution is \(q^{\mathsf T}QL\) after factoring \(\ell\). Formula (7) preserves the mark inside the true resolvent.

A resulting conditional upper bound follows from \(\|q^{\mathsf T}R\|\ll\varepsilon_b^{-1}\rho^{-3/4}\) and \(\|LR\|\ll\rho^{-1/2}\), with \(\varepsilon_b=2/\sqrt{x_b(0)^2+4}\). The bounds follow by applying the \(I-KPM_bP\) interpolation and marked contraction loss to \(Rz\), as in the five-column note. If \(s=|\alpha_\rho|\ge2t\), then (1) gives \(|r_B|\gg s/\rho\), \(|D_c|\gg s\). Equations (2), (6) and (7) bound the magnitude of the true multiplied mean by
\[
 \begin{split}
 \big|m\mu\langle h,L_\rho(\Lambda)Pv\rangle\big|
 \ll\ &m\mu\left[
  \frac{\sqrt\rho}{\sqrt{s}}
  +\varepsilon_b^{-1}\rho^{1/4}\left(\frac{1}{\sqrt n}+
                                          \frac{|\omega_\rho|}{s}\right)
  +\sqrt\rho\frac{|\omega_\rho|}{s^2}
 \right]+\frac{m\mu}{\sqrt n}.
 \end{split}
 \tag{8}
\]
For the last error use \(h=y-\ell q/\sqrt n\) and smooth-filter contraction. The primes have \(\varepsilon_b^{-1}=O(1)\) at \(E_b=O(\sqrt T)\), since the true update, the inherited \(\|\delta_b\|\ll T^{-1/4}\), and \(\sqrt n\|Ke\|_\infty\ll1\) show \(|x_b(0)|\ll\mu+T^{-1/4}\). With \(s\) bounded below, the critical right side of (8) is \(o(T^{1/4})\) if \(|\omega_\rho|=o(T^{-1/4}\sqrt G)\). Through \(8T\), \(s\) bounded below and \(|\omega_\rho|=o(T^{-1/8}G^{-3/2})\) suffice at the smaller \(\rho\), using \(\mu,\varepsilon_b^{-1}=O(G)\).

The same eight binary64 runs give \(|\omega_\rho|\) between \(0.264\) and \(0.396\) after rounding, with direct centered resolvent tests of (6) within \(8\cdot10^{-12}\) and direct true tests of (7) within \(6\cdot10^{-15}\) after multiplying by \(\rho\). This sample does not exhibit a small overlap. It leaves the above asymptotic criteria unverified. The next estimate can use the signed combination in (7) without separately asking for a small \(\omega_\rho\).
