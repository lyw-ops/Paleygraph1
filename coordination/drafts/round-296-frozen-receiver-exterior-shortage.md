# A priced receiver shortage from the exterior sender budget

Use the genuine R296 decision family at each sufficiently large fixed \(M\), with \(N=T^{1/4}\), the original receiver \(S=\operatorname{supp}g\), \(H=\|g\|\ge\varepsilon N\), \(v=g/H\), and the actual masked sender \(\psi=a_{\rm keep}U\), \(U=A_b-A_{a_0}\), \(Y=-K\psi\). Fix \(0<\delta<1\) and keep the full row threshold \(h_i=\pi_i+(1-\delta)g_i\). Let \(b_\delta=\sum_{i\in S:Y_i\le h_i}v_i^2\) be the original closed subthreshold squared mass. This draft awaits independent review. [Original sender and calibration](../../research/gpt-physical-sender-squared-receiver-mass-296.md) · [Reviewed receiver mass bound](../../research/gpt-independent-audit-295.md#receiver-mass)

## Keep the fixed sender on the receiver and relax the exterior

Let \(z=\psi_S\), \(B=K_{S,S}\), \(A=K_{S,S^c}\), and \(R=\|\psi_{S^c}\|\). Choose any compact convex exterior set \(\mathcal U\) containing the true \(\psi_{S^c}\). For example one may use the radius-\(R\) ball with the original exterior support. A smaller set fixes the actual exterior donor signs, the two sign-specific radii, and any of the original pointwise amplitude bounds. The scalar
\[
 \mathfrak S_\delta=\min_{u\in\mathcal U}
            \sum_{i\in S}v_i[h_i+(Bz)_i+(Au)_i]_+
\]
is the smallest total priced shortfall allowed by the exterior budget once the actual receiver input \(z\) is fixed. It gives the finite inequality
\[
 \boxed{\quad
 b_\delta\ge
 \frac{\mathfrak S_\delta^2}
 {\big(\|[h+Bz]_+\|_2+R\big)^2}.
 \quad}                                                             \tag{1}
\]
If the denominator is zero, the assertion is interpreted as the trivial lower bound zero. Indeed for the actual \(u=\psi_{S^c}\), the weighted residual is bounded above by \(\sqrt{b_\delta}\|(h-Y_S)_+\|\) by Cauchy–Schwarz on the original bad rows. Also \(\|(h-Y_S)_+\|\le\|[h+Bz]_+\|+R\) since \(A\) is a contraction. All terms in the denominator are \(O_\eta(N)\). For the threshold this uses \(g_i,\beta_i\le r_i=-x_b(i)\) and \(\pi_i\le\beta_i+O_\eta(\theta+r_i/M)\) from the original price budgets, with \(\theta\le r_i\).

The exact finite convex dual is
\[
 \boxed{\quad
 \mathfrak S_\delta
  =\max_{0\le f_i\le v_i}
       \left(\langle f,h+Bz\rangle-\sup_{u\in\mathcal U}\langle-A^*f,u\rangle\right).
 \quad}                                                             \tag{2}
\]
This follows by expressing each positive part as a maximum over \(0\le f_i\le v_i\), and interchanging the minimum and maximum of the bilinear pairing on two compact convex sets. In particular any feasible \(f\) gives a certified lower bound. The dual is a concave maximization over a box and the objective tests every shortfall at its own original threshold. Large surpluses on other rows can be assigned zero weight. The receiver input \(z\) remains fixed even when a row receives zero dual weight.

## An explicit Gram matrix and a signed exterior alternative

For the full exterior ball the support function in (2) is \(R\sqrt{\langle f,G_S f\rangle}\), where the exact matrix is
\[
 G_S=AA^*=I_S-J_S-B^2,\qquad
 (J_S)_{ij}=1/n\quad(i,j\in S).
\]
This is the compression of \(K^2=I-J\) minus the contribution of the receiver itself. A smaller exterior support gives the compression over that support alone. The formula works on singular submatrices and requires no inverse.

For the signed exterior set let \(E_\sigma=\{j\notin S:\sigma\psi_j>0\}\) and \(R_\sigma=\|\mathbf1_{E_\sigma}\psi\|\), for \(\sigma=\pm1\). Allow the signs and the two norm bounds to stay fixed. The corresponding support function is exactly
\[
 \sum_{\sigma=\pm1}R_\sigma
       \left\|\mathbf1_{E_\sigma}[-\sigma A^*f]_+\right\|.
                                                                    \tag{3}
\]
It is attained by a nonnegative amplitude along each favorable test, with sign \(\sigma\). An empty site set or an identically nonpositive test contributes zero. Adding pointwise amplitude caps can only decrease the support function. For example, for a sign and a parameter \(\lambda>0\) one may use the upper bound
\[
 \frac{\lambda R_\sigma^2}{2}
   +\sum_{j\in E_\sigma}
       \left(c_j t_j-\tfrac{\lambda}{2}t_j^2\right),
 \qquad
 c_j=[-\sigma(A^*f)_j]_+,\qquad
 t_j=\min\big(|U_j|,c_j/\lambda\big)
\]
by maximizing the indicated quadratic on the amplitude interval. This leaves the known receiver field \(Bz\) exactly in (2). It extends the earlier signed-energy idea by imposing the actual receiver source before optimizing the exterior and by clipping the target deficits row by row. [Earlier signed donor energy and caps](round-296-sender-signed-energy-receiver-certificate.md)

## An exterior-energy exclusion with the original price

For the test \(f=v\), the original price floor gives
\[
 \mathfrak S_\delta\ \ge\
 (1-\delta)H+\tfrac{\theta}{4}\|v\|_1+\langle v,\beta\rangle
 +\langle v,Bz\rangle
 -R\sqrt{1-\|v\|_1^2/n-\|Bv\|^2} .                                  \tag{4}
\]
Thus, for example, a subclass where \(R\le(1-\delta-\gamma)H\) and \(\|B\|\,\|z\|\le\gamma H/2\), for a fixed \(0<\gamma<1-\delta\), has \(\mathfrak S_\delta\ge\gamma H/2\). This is a test on the energy outside the original receiver and the true same-receiver matrix. The flatness bound \(\|B\|\le L_K |S|/\sqrt n\) is a sufficient estimate for the second premise. The exact signed term \(\langle v,Bz\rangle\), the Gram and (3) can give sharper tests. For any of these tests, a fixed positive lower bound for \(\mathfrak S_\delta/N\) at every sufficiently large fixed \(M\) gives a fixed positive lower bound on \(b_\delta\) by (1). The reviewed R295 upper bound on \(b_\delta\) then excludes a cofinal qualifying family on that subclass.

Both energy premises in this example can be checked directly on the two physical endpoint states. The actual mask lies in \([0,1]\) and the two activations \(A_b,A_{a_0}\) are nonnegative. Thus
\[
 \begin{aligned}
 R^2&\le\|\mathbf1_{S^c}A_b\|^2+\|\mathbf1_{S^c}A_{a_0}\|^2
 \le \|x_b\|^2+\|x_{a_0}\|^2+4-\|r\|_{2,S}^2-\|A_{a_0}\|_{2,S}^2,\\
 \|z\|^2&\le\|r\|_{2,S}^2+\|A_{a_0}\|_{2,S}^2 .
 \end{aligned}
\]
Here \(A_b=r\) off the mark on \(S\), and \(\|A_j\|^2+\|C_j\|^2=\|x_j\|^2+2\) on the true cold floor. These bounds use \((a-b)^2\le a^2+b^2\) for nonnegative \(a,b\). The sign-specific exterior radii also satisfy \(R_+^2\le\|\mathbf1_{E_+}A_b\|^2\) and \(R_-^2\le\|\mathbf1_{E_-}A_{a_0}\|^2\). In this form the criterion tests how much of the true endpoint energy has already been spent on receiver rows.

The same dual at \(\delta=0\) is directly comparable with the reviewed calibration: its value cannot exceed \(\sum_{i\in S}v_i[g_i+\pi_i-Y_i]_+\), which is \(O_\eta(N/M)\) in prime limsup. This gives an equivalent use of an independent fixed margin without introducing a new price. No uniform exterior-energy hypothesis has been proved across the qualifying primes. All remaining primes retain the complete signed bank and the original price comparison.

## Frozen exterior entries and the exact gain from further thinning

Any set \(F\subseteq S^c\) of exterior entries with fixed amplitudes can be included in the known field. Replace \(Bz\) by \(Bz+K_{S,F}\psi_F\) and relax only the complement. For the remaining full ball the Gram becomes \(G_S-K_{S,F}K_{F,S}\). This gives the same lower bounds with whatever entries are fixed by the actual occupation or retention rules.

In particular, consider the more restrictive box of exterior submasks of the actual sender, with the entries on \(F\) still fixed, on which the allowed \(u_j\) for \(j\in S^c\setminus F\) range between \(0\) and \(\psi_j\) in their actual sign. For any test \(f\) in (2), the largest gain from thinning this box is
\[
 \sum_{j\in S^c\setminus F}[\psi_j(Kf)_j]_+ .
\]
Indeed erasing a fraction \(\alpha_j\in[0,1]\) adds \(\alpha_j K(\psi_j e_j)\) to the output. When thinning must preserve evenness, sum the contributions of both entries of a reflection pair before taking a positive part, using a common \(\alpha\) on each pair. This identity locates the entries responsible for clearing a given priced deficit in the relaxation.

## Replay

The 1024-bit Arb replay uses the original two price rows of the \(p=181\) fixture. Freezing the receiver and using the two signed exterior energy budgets gives \(\mathfrak S_{1/4}\approx0.07109919\); a feasible exterior extremizer attains the same value as the \(f=v\) dual. The bound (1) there gives \(b_{1/4}\ge0.00990\), while the original missed mass is one. A separate cyclic control verifies detection when the uncut weighted residual is negative but a particular row falls short.

The genuine \(p=389\) nonzero-prefix fixture has 18 receiver rows and nonzero sender on them. At \(\delta=0\) the original minimum full-threshold margin there is about \(-0.03109304\). Keeping the receiver source fixed and deleting only the five exterior reflection pairs represented by \(25,31,36,56,87\) gives a minimum margin of approximately \(0.00116878\) on the original rows, at the same full threshold \(g+\pi\). Therefore even the exterior submask box gives zero shortage on this finite fixture. This is an exact-input test of the relaxation, with the alternative mask chosen for the finite calculation. The growing-prime lower bound still requires an independent argument for a subclass of actual qualifying senders. [Replay script](round-296-frozen-receiver-exterior-shortage-check.py)
