# Finite centered constant atoms on genuine prime terminal masks

Prospective continuation pending independent review. The [R269 two-velocity criterion](../../research/gpt-schur-two-velocity-tests-269.md) keeps the exact zero atom of the negative-coordinate outgoing velocity. In the notation there, \(C_c=P_NQ_cP_N\), \(Q_c=(P+K)/2\), \(j_N=P_Nj\), and \(P_0\delta_N=\mu P_0j_N\), with \(P_0=\mathbf1_{\{0\}}(C_c)\). The following finite calculations discriminate whether that constant atom always vanishes on the actual terminal mask. They leave its uniform size open.

The genuine cold state is even under inversion, so the terminal mask and \(Q_c\) preserve the even subspace. Both \(j_N\) and its kernel projection are even. Let \(J_N\) be the non-root even representatives of the negative terminal sites and \(S_+\) the nonzero even representatives of the Paley positive frequencies. In even counting coordinates \(C_c=AA^{\mathsf T}\), where \(A\) is the restricted real cosine matrix with rows \(J_N\), columns \(S_+\) and the orthonormal multiplicity weights. The constant atom is the squared distance of \(j_N\) to \(\operatorname{ran}A\).

For rank purposes drop the invertible row and column weights, double the cosine entries, and use a constant last column of ones for the augmented matrix. With \(n=(p-1)/2\) and a primitive field generator \(g_*\), the map \(\zeta_n\mapsto g_*^2\) defines a reduction \(\mathbb Z[\zeta_n]\to\mathbb F_p\). Indeed \(g_*^2\) has order \(n\), and the factors of \(X^n-1\) are disjoint in characteristic \(p\). The doubled cosine entries reduce to \(g_*^{2ik}+g_*^{-2ik}\). A nonzero modular minor certifies a nonzero real minor. In these calculations the rank of \(A\) obtained modulo \(p\) saturates its rectangular dimension, giving its exact real rank. For each full-column case the augmented rank is one larger modulo \(p\), certifying that \(j_N\) has nonzero projection on the real kernel of \(C_c\). The full-row cases instead have zero even kernel.

The [local replay](round-270-centered-constant-atoms.py) advances the actual cold zero-start orbit through \(4T\) using 384-bit Arb. It checks strict terminal signs, then computes the ranks by integer arithmetic and, when the even kernel is present, encloses the squared residual from the normal equations \(A^{\mathsf T}A\). The selected primes are small enough that the modular products of residues in the integer implementation fit signed 64-bit integers. Displayed nonzero atoms are rounded.

| \(p\) | \(T\) | Even negative rows | Even plus columns | Rank of \(A\) | Augmented rank | \(\|P_0j_N\|^2\) | \(T^{3/2}\|P_0j_N\|^2\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 53 | 3 | 6 | 6 | 6 | 6 | 0 | 0 |
| 97 | 4 | 13 | 12 | 12 | 13 | 0.000091247144 | 0.000729977150 |
| 181 | 5 | 21 | 22 | 21 | 21 | 0 | 0 |
| 389 | 6 | 50 | 48 | 48 | 49 | 0.000237639160 | 0.003492568109 |
| 997 | 8 | 131 | 124 | 124 | 125 | 0.000111434806 | 0.002521481816 |
| 2417 | 11 | 305 | 302 | 302 | 303 | 0.000021071105 | 0.000768734427 |

Thus exact removal by constant orthogonality fails at four genuine prime masks. The relevant spectral estimate remains a scale bound such as \(\mu^2\|P_0j_N\|^2=o(T^{-3/2})\), together with control near zero away from the atom. These finite certificates concern the cold terminal mask only. They establish neither a failing infinite sequence nor the required uniform size.

Run from the repository root with the installed environment:

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B coordination/drafts/round-270-centered-constant-atoms.py
~~~

## Testing the atom against the actual hinge

The replay also advances the actual warm orbit with its prescribed bulk floor and evaluates the original normalized hinge at \(\eta=1/200\). The full window is \(I=\{\lfloor\sqrt T\rfloor+1,\ldots,4T-1\}\). Every tested cold height on the corresponding support is strictly negative throughout this window. The following enclosures distinguish the sign of the receiver pairing in the four nonzero cases.

| \(p\) | \(H\) | \(\langle P_0j_N,v\rangle\) |
|---:|---:|---:|
| 97 | 0.160823740454 | −0.004968095974 |
| 389 | 0.290227197792 | +0.001278608714 |
| 997 | 0.394354313151 | −0.003079292666 |
| 2417 | 0.285740736019 | +0.000117499576 |

In particular its sign varies at fixed \(\eta\) among genuine finite prime masks with honest empty visits. This test concerns the pairing itself. In the full marked response its multiplier must also retain the actual phase.

## Keeping the constant row in the signed marked response

The R269 signed formula can retain the constant row when the negative-velocity norm premise is unavailable. This analytic reduction is pending review. Retain its notation \(s=|\alpha|\), \(W=|\omega|/s\), \(A_m,D_u,D_z,\Delta,r,a_m,k_0,c_-,\rho,t\). Set
\[
 z_u=D_u A_m-D_z\ell(r_a-k_0),\qquad
 z_z=D_z A_m-D_u\ell r,\qquad
 d_1=-\xi_B/D_*,\qquad \xi_B=i\bar\omega/\rho,\qquad d_2=(\omega/\alpha-\bar\omega)/(2D_*).
\]
Use the actual centered negative resolvent \(R_n=(C_c-itI)^{-1}\), \(u_e=P_NQ_ce\), and the actual receiver \(v\). The exact R269 relations are \(g_1=d_1\beta\), \(g_2=u_e^{\mathsf T}R_n v/2+d_2\beta\), and \(\beta=\alpha j_N^{\mathsf T}R_nv/4\). Substitution in the exact two-by-two marked row yields
\[
 \begin{split}
 \mathcal M&=\operatorname{Im}\{G_*j_N^{\mathsf T}R_n v
                       +K_*'u_e^{\mathsf T}R_nv\},\\
 G_*&=\frac{m\mu\rho\alpha}{4}
       \left[-\frac{2r_B}{D_*}-\frac{\ell}{\Delta}(z_ud_1+z_zd_2)\right],
 \qquad K_*'=-\frac{m\mu\rho\ell z_z}{2\Delta}.
 \end{split}
 \tag{1}
\]
These are the original phase and signs. The formula includes the true recentering internally. In the constant row the exact contribution at \(\lambda=0\) is
\(\operatorname{Re}(G_*)\langle P_0j_N,v\rangle/t\). In the marked row \(u_e\) is in the range of \(C_c\), so its zero contribution vanishes.

For a quantitative version, suppose \(s\gtrsim T^{-3/4}/G\) on the critical branch. This implies \(\sqrt\rho/s=o(1)\), so the R269 proof gives \(|\Delta|\gtrsim (1+W^2)^2+X^2\), \(X=\sqrt\rho|r|\), and all the marked determinant estimates there. No negative-velocity norm bound is used for this implication. Write \(L=1+W^2\). The terms in \(G_*\) satisfy \(|\alpha r_B/D_*|\ll1\), \(|\alpha d_1|\ll W\) and \(|\alpha d_2|\ll W\rho/s\). Also
\[
 |z_u|\ll WL+(W/s)(\sqrt\rho X+\rho L/s),\qquad
 |z_z|\ll WL/s+W|r|.
\]
Inserting these in (1), using \(W^2\le L\), yields \(|G_*|\ll m\mu\rho\). Thus the portion of its tested resolvent with \(\lambda\ge T^{-5/4}/G\) costs \(O(T^{1/4}/G)\), since both \(j_N\) and \(v\) have norm at most one.

For the marked row \(K_*'=K_*-m\mu\rho\ell D_zA_m/(2\Delta)\), where \(K_*\) is the retained R269 complex coefficient. The additional term has tested magnitude \(O((\mu/G)(\sqrt\rho\,s^{-3/2}+\rho^{1/4}/s))=O(T^{1/4}/\sqrt G)\). To see this, bound \(|u_e^{\mathsf T}R_nv|\le\sqrt{\operatorname{Re}\widehat r}\ll\sqrt{L/s}+\sqrt{|r|}\), and use the same determinant and normalized \(X/L\) inequalities as R269. The signed positive-velocity replacement and its phase-specific cut in R269 use that same determinant and \(\chi(X)^2|\widehat r|\ll\rho^{-1/2}\), so their errors remain \(O(T^{1/4}/\sqrt G)\) under the displayed mass assumption. In this form the mean becomes
\[
 \operatorname{Im}\left\{
   G_*\, j_N^{\mathsf T}\mathbf1_{[0,T^{-5/4}/G)}(C_c) R_nv
                 +K_* b_{\rm cut}\right\}+O(T^{1/4}/\sqrt G).
\]
The constant mass threshold here allows the inherited Walsh order. The atom and the remaining joint signed comparison still need control. Unlike a constant-source norm bound, this formulation tests their overlap and actual phase on the original hinge.

A separate 1024-bit Arb/Acb check of (1) on the two [R269 replay](../../research/paley-269-schur-two-velocity-tests-check.py) inputs \(p=53,181\), at \(\eta=119/1000\), reproduces the complete true marked mean. The constant and marked row imaginary parts were respectively \((-0.0185816036995,+0.00453356405060)\) and \((-0.00477786687719,-0.00150005925075)\). These are separate from the four finite atom-pairing rows at \(\eta=1/200\).

Using the same 1024-bit marked-row replay prefix with the prime field generator and \(\eta=1/200\) at \(p=97,389\), the real multiplier \(\operatorname{Re}G_* /(m\mu\rho)\) is approximately \(-0.247609956751\) and \(-0.248072879751\), respectively. Combining the interval multipliers with the enclosed hinge pairings in the table gives exact-zero contributions \(+0.063620511626\) and \(-0.026786262422\) to the physical mean. The complete means are \(+0.073208079253\) and \(-0.024079190199\). These finite signs show that the exact-zero contribution in (1) can have either sign under honest empty visits at the same threshold.

## A one-sided condition at the exact atom

Under \(s\gtrsim T^{-3/4}/G\), the same coefficient has a useful leading real sign. Put \(p_\omega=\omega/\alpha\), \(A_R=\operatorname{Re}A_m\), and \(\epsilon_0=\sqrt\rho/s\). In (1),
\[
 D_u=p_\omega+O(W\rho/s^2),\qquad
 \alpha d_1=-\overline{p_\omega}\bigl(1+O(\rho/s^2)\bigr),\qquad
 -2\alpha r_B/D_*=-2+O(\rho/s^2).
\]
The first and third use \(D_*=\alpha r_B+r_N\); the second uses \(\rho D_*=t(1-s^2)+is^2\). The \(D_z\ell(r_a-k_0)\) term in \(z_u\) and all of \(z_zd_2\), after multiplication by \(\alpha/\Delta\), cost \(O(\epsilon_0)\) by the estimates above. Replacing \(A_m\) by \(A_R\) in the remaining numerator and \(\Delta\) by \(A_R^2+i\ell^2X^2\) in the denominator costs the same amount. In detail, \(|A_m-A_R|\ll \sqrt\rho X+(\rho/s^2)L\) and the relative determinant error is \(O(\epsilon_0)\) at scale \(L^2+X^2\). Since \(W^2\le L\), this gives
\[
 \frac{G_*}{m\mu\rho}
 =-\frac12+
     \frac{\ell W^2 A_R}{4(A_R^2+i\ell^2 X^2)}
       +O(\epsilon_0).
\]
The real part of the correction is at most \(\ell W^2/(4A_R)\). The exact real mixed row gives
\[
 A_R\ge 1-\ell/2+
         (\ell W^2/2)\,\frac{s^4}{t^2(1-s^2)^2+s^4},
\]
using \(\operatorname{Im}r\ge0\). Thus \(\operatorname{Re}G_*\le O(m\mu\rho\epsilon_0)\), even for growing \(W\).

The rank-one formula \(\alpha^{-1}=1+j_N^{\mathsf T}R_nj_N\) implies \(\|P_0j_N\|^2\le t/s\) by taking imaginary parts. Hence when \(\langle P_0j_N,v\rangle\ge0\), the upper bound for the exact atom in (1) is
\[
 O\!\left(m\mu\epsilon_0\sqrt{\rho/s}\right)
   =O\!\left(\frac{\mu}{G}\sqrt\rho\,s^{-3/2}\right)
   =o(T^{1/4}).
\]
For a negative receiver overlap use \(|G_*|\ll m\mu\rho\). Consequently the one-sided condition
\(\mu[-\langle P_0j_N,v\rangle]_+=o(T^{-3/4})\) suffices to bound the positive contribution of the exact zero atom. The nonzero frequency range and genuine annular comparison still need their own estimates.
