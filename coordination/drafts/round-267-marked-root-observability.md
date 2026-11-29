# A positive-form test for the centered binary marked resolvent

Post-assignment calculation pending independent review. The calculation uses the positive binary mark and genuine baseline of [the conditional marked resolvent payment](round-266-marked-resolvent-pivot.md). It gives a positive quadratic form equivalent to the size of the centered binary marked resolvent when the smoothed constant mass stays bounded below. The original signed Schur and annulus comparison retains all its terms.

Let \(R_0=(L_0QL_0-i\rho I)^{-1}\) on the full space, \(L_0=Q-D_b\), and \(R_c=(L_cQL_c-i\rho I)^{-1}\) on the centered space, \(L_c=PL_0P\). Write \(e=e_0\), \(q=Pe\), \(r=q^{\mathsf T}R_cq\), \(r_e=e^{\mathsf T}R_0e\), and \(t=\rho/4\). Retain \(P_N\) for the negative coordinate block of the actual \(D_b\), so that \(e\) is on the positive block. Let \(\mathcal Q_+=(I+Q)/2\), \(F=\mathcal Q_+P_N\mathcal Q_+\) on its plus space, and \(w_0=\mathcal Q_+e\). On that space put
\[
 V_t=-it(F-itI)^{-1},\quad
 \alpha=j^{\mathsf T}V_tj,\quad
 \omega=j^{\mathsf T}V_tw_0,\quad
 \kappa=w_0^{\mathsf T}V_tw_0,\quad s=|\alpha|.
\]
Here \(s>0\) because the real part of \(V_t\) is positive definite. Use the exact reductions
\[
 r=r_e-\frac{\alpha\xi^2}{r_BD_c},\qquad
 \xi=i\overline\omega/\rho,\qquad
 \rho r_BD_c=t(1-s^2)+is^2
\]
from the two prior drafts. The positive-block principal-plane identity \(\overline\kappa=-i\rho(1+it)r_e-it\) gives
\[
 \rho r=\frac{i\overline\kappa-t}{1+it}
           +\frac{\alpha\overline{\omega}^{\,2}}{t(1-s^2)+is^2}.
 \tag{1}
\]

For \(0<t\le1/4\), (1) differs from \(i\overline{\kappa-\omega^2/\alpha}\) by \(O(t/s^2)\). To prove this, use \(|\kappa|,s\le1\) and
\[
 \left|\frac{\alpha}{t(1-s^2)+is^2}+\frac{i}{\overline\alpha}\right|
 \le \frac{t}{s^3}.
\]
For \(H+iJ_1=(1+i)V_t\), functional calculus gives
\[
 H=\frac{t(F+tI)}{F^2+t^2I},\qquad -H\preceq J_1\preceq H,
 \qquad t(F+tI)^{-1}\preceq H\preceq 2t(F+tI)^{-1}.
 \tag{2}
\]
The real and imaginary cross forms of \(H+iJ_1\) obey the Cauchy–Schwarz bound with \(H\). Since \(j^{\mathsf T}Hj\le\sqrt2s\) and \(w_0^{\mathsf T}Hw_0\le2\), this gives \(|\omega|^2\ll s\). This proves the stated error at (1).

Define the positive quantity
\[
 \mathcal V_t=\min_{\lambda\in\mathbb R}
       \big\langle w_0-\lambda j,(F+tI)^{-1}(w_0-\lambda j)\big\rangle .
\]
Then \( |\kappa-\omega^2/\alpha| \asymp t\mathcal V_t\), with absolute constants. For a proof choose the real \(\lambda\) that minimizes the \(H\)-quadratic form and write \(u=w_0-\lambda j\), \(h_0=u^{\mathsf T}Hu\), \(g_0=j^{\mathsf T}Hj>0\). The mixed real form \(j^{\mathsf T}Hu\) is zero. The complex Schur residual is unchanged by the shift and satisfies
\[
 (1+i)(\kappa-\omega^2/\alpha)
   =h_0+i\,u^{\mathsf T}J_1u+
      \frac{(j^{\mathsf T}J_1u)^2}{g_0+i\,j^{\mathsf T}J_1j}.
\]
Its real part is at least \(h_0\) and its magnitude is at most \(3h_0\), using \(|u^{\mathsf T}J_1u|\le h_0\) and \(|j^{\mathsf T}J_1u|^2\le g_0h_0\). Now apply (2) to the minima. Consequently
\[
 |r|\le C\big(\mathcal V_t+1+s^{-2}\big),\qquad
 \mathcal V_t\le C\big(|r|+1+s^{-2}\big).
 \tag{3}
\]
In particular, when \(s\) has a fixed positive lower bound, \(\mathcal V_t=o(T^{1/4}G)\) is equivalent to the small-\(r\) sufficient condition in the marked payment draft.

## Two real forms of the remaining test

The value \(\mathcal V_t\) equals each of
\[
 \sup_{\substack{u\in\operatorname{ran}\mathcal Q_+\cap j^\perp\\ u\ne0}}
     \frac{|u(0)|^2}{\|P_Nu\|^2+t\|u\|^2},
 \qquad
 \inf_{\substack{\lambda\in\mathbb R\\b=P_Nb}}
      \left(\|b\|^2+t^{-1}\|\mathcal Q_+(e-\lambda j-b)\|^2\right).
 \tag{4}
\]
For the first use Cauchy–Schwarz with \(F+tI\); the minimizing \(\lambda\) makes \((F+tI)^{-1}(w_0-\lambda j)\) orthogonal to \(j\), giving equality. The supremum is zero if the numerator vanishes on the tested space. For the second set \(C_N=\mathcal Q_+P_N\) as a map from the negative coordinates to the plus space, so \(F=C_NC_N^{\mathsf T}\). At fixed \(\lambda\) the minimizer is \(b=C_N^{\mathsf T}(F+tI)^{-1}(w_0-\lambda j)\); substituting it gives the defining form. This rewrites the prospective prime estimate as control of a real centered-plus vector's root coordinate from its negative-block restriction, with the stated \(t\)-regularization.

There is a direct relation to the trajectory. Let \(A_-=(\phi^0(x_b)-x_b)/2\), \(c_-=A_-(0)>0\), and \(\delta_b=x_{b+1}-x_b\) be the actual outgoing velocity. For every \(u\) in the tested space in (4), \(Ku=u\), so \(\langle A_-,u\rangle=\langle\delta_b,u\rangle\). Off the root \(A_-=P_N A_-\). Hence
\[
 c_- u(0)=\langle\delta_b,u\rangle-\langle P_NA_-,P_Nu\rangle .
\]
Choosing \(b=-P_NA_-/c_-\) and eliminating the constant \(j\) in the second form of (4) gives
\[
 \mathcal V_t\le c_-^{-2}
  \left(\|P_NA_-\|^2+t^{-1}\|\mathcal Q_+P\delta_b\|^2\right).
\]
The inherited velocity and energy bounds leave this estimate above the desired scale. A useful next estimate must exploit the actual negative mask or the signed trajectory relation more sharply. Formula (4) and equivalence (3) leave both the uniform prime estimate and the original joint comparison open.

## Finite checks

A local 512-bit Arb/Acb calculation used the genuine orbit construction in [the frozen R266 replay](../../research/paley-266-gram-resonant-weights-check.py), with \(p=53,181\) and \(\eta=119/1000\). It evaluated the regularized form through the smaller negative-block solve. The residuals for (1), for the two equalities in (4), and for the optimizing orthogonality to \(j\) each enclosed zero with absolute upper bounds below \(10^{-35}\). Displayed values are rounded.

| \(p\) | \(\mathcal V_t\) | \(\lvert\kappa-\omega^2/\alpha\rvert/t\) | Optimizing \(\lambda\) | Optimizing \(\lVert b\rVert\) |
|---:|---:|---:|---:|---:|
| 53 | 2.070006547289 | 2.177962561837 | 0.884900246211 | 1.398353275599 |
| 181 | 2.631730901120 | 2.508805062725 | 0.963685614525 | 1.548644530113 |

A separate binary64 run on \(53,97,149,181,389,997,2417,5077\) returned \(\mathcal V_t\) in \([1.885,2.897]\), rounded outwards, with the same \(\rho=T^{-2}\log^{-2}(2+T)\) and the genuine terminal masks. These are finite diagnostics. A bounded sequence of these diagnostics need not have a uniform mathematical bound over qualifying primes.

A matrix-free binary64 screen extends the real-form diagnostic to \(p=10009,20029,40009,65537,100049\). It uses the genuine cold trajectory, the same critical \(t=(4T^2\log^2(2+T))^{-1}\), and separate conjugate-gradient solves for \(j\) and \(w_0\) on \(P_N\mathcal Q_+P_N+tI_N\) with relative residual tolerance \(3\cdot10^{-12}\). The primal trial and dual quotient in (4) agreed to \(10^{-5}\) in these runs. The explicit terminal trial \(b=-P_NA_-/c_-\), \(\lambda=\langle j,e-b\rangle\), also satisfies the exact residual expression above. Its cost was computed by evaluating both terms in (4).

| \(p\) | \(T\) | Optimized \(\mathcal V_t\) | Explicit terminal trial cost | \(t\langle j,(F+tI)^{-1}j\rangle\) |
|---:|---:|---:|---:|---:|
| 10009 | 18 | 2.67158 | 3.89270 | 0.267897 |
| 20029 | 22 | 2.82884 | 4.18387 | 0.262940 |
| 40009 | 28 | 2.78774 | 4.35362 | 0.263422 |
| 65537 | 32 | 2.79697 | 3.96570 | 0.261552 |
| 100049 | 37 | 2.82039 | 4.13851 | 0.259243 |

Thus the explicit terminal trial suggests a tractable rate question on actual primes. With critical \(|x_b(0)|=O(1)\), it suffices for this form to have \(\|P_NA_-\|^2=o(T^{1/4}G)\) and \(\|\mathcal Q_+P\delta_b\|=o(T^{-7/8}G^{-1/2})\). The smoothed constant mass premise and the signed annular comparison also need their own arguments. The displayed rates are sufficient conditions, and the screen establishes only the reported finite floating-point results.

## The real part and the positive spectrum

A weaker test can target the real part of \(r\). Set
\[
 H_0=\frac{t^2}{F^2+t^2I},\quad J_0=\frac{tF}{F^2+t^2I},\quad
 \lambda_0=\frac{j^{\mathsf T}H_0w_0}{j^{\mathsf T}H_0j},\quad
 u_0=w_0-\lambda_0j,\quad z=w_0-\frac{\omega}{\alpha}j .
\]
Since \(V_t=H_0-iJ_0\) and \(j^{\mathsf T}V_tz=0\), the exact sesquilinear identity
\[
 \kappa-\frac{\omega^2}{\alpha}=z^*V_tz
\]
gives, from (1),
\[
 -\operatorname{Re}r=\frac14 z^*\frac{F}{F^2+t^2 I}z+O(1+s^{-2}).
 \tag{5}
\]
Thus the exact zero eigenspace makes zero contribution to the positive form in (5).

The form has an equivalent real version when \(s\) stays bounded below. Put \(a_0=j^{\mathsf T}H_0j\), \(b_0=j^{\mathsf T}J_0j\), and \(b_1=j^{\mathsf T}J_0u_0\), so \(\alpha=a_0-ib_0\) and \(z=u_0+ib_1j/\alpha\). Directly expanding gives
\[
 z^*J_0z=u_0^{\mathsf T}J_0u_0-\frac{b_0b_1^2}{s^2}.
\]
Cauchy–Schwarz in \(J_0\) implies
\[
 \frac{a_0^2}{s^2}\,u_0^{\mathsf T}J_0u_0
       \le z^*J_0z\le u_0^{\mathsf T}J_0u_0.
\]
Because \(V_t^*V_t=H_0\) and \(j\) is a unit vector, \(a_0\ge s^2\). In particular, at a fixed positive lower bound for \(s\),
\[
 1+(-\operatorname{Re}r)_+
  \asymp 1+\left\langle u_0,\frac{F}{F^2+t^2I}u_0\right\rangle .
 \tag{6}
\]
Here \(\lambda_0\) is fixed by the smoothed constant mass for this same \(t\). The real form in (6) weights spectral \(\lambda>0\) by \(\lambda/(\lambda^2+t^2)\) and assigns zero to \(\lambda=0\). This identifies the actual nonzero spectral mass to control if the marked pivot is estimated solely by its negative real part.

The explicit terminal displacement also bounds (6) at a weaker rate than is needed for (3). Put \(\psi_t=F(F^2+t^2I)^{-1}\), \(b=-P_NA_-/c_-\), and \(\zeta=\mathcal Q_+P\delta_b/c_-\). From the trajectory identity, \(w_0=\lambda_*j+C_N b+\zeta\) for \(\lambda_*=\langle j,e-b\rangle\). If \(s\) stays bounded below, then \(a_0\) does too and
\[
 |\lambda_0-\lambda_*|
 \le a_0^{-1}\big|\langle j,H_0(C_Nb+\zeta)\rangle\big|
 \ll \sqrt t\|b\|+\|\zeta\|.
\]
This uses \(\|H_0^{1/2}C_N\|^2=\|F H_0\|\le t/2\) and \(H_0\preceq I\). Also \(\|\psi_t^{1/2}C_N\|\le1\) and \(\|\psi_t\|\le(2t)^{-1}\). Substituting \(u_0=C_N b+\zeta+(\lambda_*-\lambda_0)j\) therefore gives
\[
 1+(-\operatorname{Re}r)_+
 \ll 1+c_-^{-2}\left(\|P_NA_-\|^2+t^{-1}\|\mathcal Q_+P\delta_b\|^2\right).
 \tag{7}
\]
At the critical radius \(c_-^{-1}=O(1)\) and \(\|P_NA_-\|^2\le E_b=O(\sqrt T)\). Thus \(\|\mathcal Q_+P\delta_b\|=o(T^{-3/4})\) suffices for \((-\operatorname{Re}r)_+=o(T^{1/2}G^2)\), under the fixed lower bound on \(s\). The velocity rate is an additional assumption on the actual trajectory. The accepted velocity estimate alone provides \(O(T^{-1/4})\).

The complex coefficient in (5) gives a bound that is uniform in \(s\) for the positive form itself. With the same terminal trial let \(d=C_Nb+\zeta\) and \(c=j^{\mathsf T}V_td/\alpha\). The identity \(w_0=\lambda_*j+d\) gives \(z=d-cj\). Since \(V_t^*V_t=H_0\) and \(FH_0=tJ_0\),
\[
 |c|\le\frac{\sqrt{t b_0}\|b\|+\sqrt{a_0}\|\zeta\|}{s},
 \qquad \|\psi_t^{1/2}j\|^2=b_0/t .
\]
Here \(a_0,b_0\le s\). Multiplying the bounds cancels the inverse powers of \(s\). Thus, with \(B_{\rm tr}=\|b\|^2+t^{-1}\|\zeta\|^2\),
\[
 z^*\psi_t z\ll B_{\rm tr},\qquad
 |r|+(-\operatorname{Re}r)_+\ll 1+B_{\rm tr}+s^{-2}.
 \tag{8}
\]
For \(|r|\) use (3) and the primal trial in (4). For the signed real part use (5).

If the current [R267 study](../../research/gpt-signed-schur-annulus-267.md) bound for the complete mean is confirmed, (8) gives a different conditional consequence, using the small-\(X\) side of \(\psi(X)=X/(1+X^2)\) in its equation (12). Under \(s\gtrsim T^{-1/6}\), a sufficient bound is
\[
 B_{\rm tr}=o\big(s^{1/3}T^{5/6}G^{4/3}\big).
\]
Indeed substitute \(\psi(\sqrt\rho|r|)\le\sqrt\rho|r|\) in (12) and use (8). The additional \(s^{-2}\) in (8) is smaller than the displayed scale under \(s\gtrsim T^{-1/6}\). Since \(c_-^{-1}=O(1)\), \(E_b=O(\sqrt T)\) and \(t=(4T^2G^2)^{-1}\), this condition follows from the single trajectory rate
\[
 \|\mathcal Q_+P\delta_b\|=o(T^{-11/18}G^{-1/3})
\]
at the stated lower bound on \(s\). If \(s\) is bounded below by a fixed constant, \(o(T^{-7/12}G^{-1/3})\) suffices. These are reductions to additional genuine prime hypotheses. No such uniform rate is established here.
