# The marked criterion on the centered plus compression

Independent calculation pending review. It refines the [R268 positive-band proposal](round-268-positive-marked-band.md) without changing the genuine hinge, annulus, activity, or original debit. The full mean is still only conditionally paid. This note shows that the complex residual vector in the positive-band proposal can be replaced by a fixed real marked vector and a centered compression.

Work at critical energy with \(G=\log(2+T)\), \(\rho=T^{-2}G^{-2}\), \(t=\rho/4\). Retain \(F=\mathcal Q_+P_N\mathcal Q_+\) on the full plus space, with \(\mathcal Q_+=(I+Q)/2\), \(Q=K+jj^{\mathsf T}\), \(P_N\) the actual terminal negative coordinate projection, and \(e=e_0\) on the positive binary block. Put \(w_0=\mathcal Q_+e\), \(V=-it(F-itI)^{-1}\), \(\alpha=j^{\mathsf T}Vj\), \(\omega=j^{\mathsf T}Vw_0\), \(\kappa=w_0^{\mathsf T}Vw_0\), \(s=|\alpha|\). Write
\[
 Q_c=\mathcal Q_+-jj^{\mathsf T}=(P+K)/2,\qquad
 F_c=Q_cP_NQ_c\ \text{on }\operatorname{ran}Q_c,\qquad w_c=Q_ce .
\]
For \(r=q^{\mathsf T}R_cq\) in the notation of R267 and
\[
 \widehat r=w_c^{\mathsf T}(F_c-itI)^{-1}w_c ,
\]
the constraint identity gives
\[
 \kappa-\omega^2/\alpha=-it\,\widehat r .
 \tag{1}
\]
Indeed, for \(f=(F-itI)^{-1}(w_0-\omega j/\alpha)\), one has \(j^{\mathsf T}f=0\). Projecting its equation onto \(\operatorname{ran}Q_c\) gives \((F_c-itI)f=w_c\), and testing at \(w_0\) proves (1). This also proves, at the positive real shift \(t\), the exact equality of the regularized quadratic form in the [R267 root draft](round-267-marked-root-observability.md) with \(w_c^{\mathsf T}(F_c+tI)^{-1}w_c\). The projection of the exact optimally centered real solve onto \(j\) vanishes by the minimizing first-order condition.

By the error identity in the positive-band proposal, \(\rho r=i\overline{\kappa-\omega^2/\alpha}+O(\rho/s^2)\). Thus
\[
 r=-\tfrac14\overline{\widehat r}+O(s^{-2}).
 \tag{2}
\]
Both the real and imaginary parts of \(\widehat r\) are nonnegative. Exact zero modes contribute only to its imaginary part.

There is also a centered form for the constant condition. On the negative coordinates let \(C_N=P_N\mathcal Q_+P_N\), \(C_c=P_NQ_cP_N\), and \(j_N=P_Nj\), so \(C_N=C_c+j_Nj_N^{\mathsf T}\). Transporting the full plus resolvent across \(P_N\mathcal Q_+\) gives
\[
 \alpha=1-j_N^{\mathsf T}(C_N-itI)^{-1}j_N
        =\frac{1}{1+j_N^{\mathsf T}(C_c-itI)^{-1}j_N}.
 \tag{3}
\]
The second identity is the rank-one inverse formula, whose denominator has real part at least one by \(C_c\succeq0\). With the spectral measure \(\nu_j\) of \(C_c\) at \(j_N\), both real and imaginary parts of the resolvent expectation are nonnegative. Since \((\lambda+t)/(\lambda^2+t^2)\) is between \(1/(\lambda+t)\) and \(2/(\lambda+t)\) for \(\lambda\ge0\),
\[
 s^{-1}\asymp 1+\int\frac{1}{\lambda+t}\,d\nu_j(\lambda).
 \tag{4}
\]
In particular \(s\gtrsim T^{-1/6}\) is equivalent to an \(O(T^{1/6})\) positive resolvent expectation at \(j_N\).

## A middle band with a fixed real input

Assume \(s\ge cT^{-1/6}\) as in R267. Let \(\nu_e\) be the spectral measure of \(F_c\) at \(w_c\), of mass at most one, and define
\[
 \widehat X=\frac{\sqrt\rho}{4}|\widehat r|,\quad
 \psi(x)=x/(1+x^2),\quad
 \ell_-=sT^{-5/2}G^{-2},\quad \ell_+=T^{-1/2}/(sG),\quad
 M_c=\int_{\ell_-<\lambda<\ell_+}
          \frac{\lambda}{\lambda^2+t^2}\,d\nu_e(\lambda).
\]
Then the R267 sufficient marked moment condition is equivalent, at this lower bound on \(s\), to
\[
 \psi(\widehat X)^2 M_c=o(s\sqrt T G^2).
 \tag{5}
\]
To verify the comparison, first let \(X=\sqrt\rho |r|\). R267 pays the two complementary signed bands in the difference between its middle moment and \(\operatorname{Re}r\) after multiplying by \(\psi(X)^2\), at \(O(s\sqrt T G)\). The additive error in (2) after this multiplication is \(O(s^{-2})=O_c(s\sqrt T)\), and the negative part is 1-Lipschitz. It therefore suffices to compare \(\psi(X)^2\operatorname{Re}\widehat r\) and \(\psi(\widehat X)^2\operatorname{Re}\widehat r\) at the same little-\(o\) scale. Equation (2) gives \(|X-\widehat X|\le C\sqrt\rho/s^2\). Where \(\widehat X\ge 2C\sqrt\rho/s^2\) the two arguments and their \(\psi\) values are comparable up to constants. On the complement both \(\psi\) values are \(O(\sqrt\rho/s^2)\) and \(\operatorname{Re}\widehat r=O(s^{-2})\). The products there are \(O(\rho/s^6)=o(s\sqrt T G^2)\).

In \(\operatorname{Re}\widehat r\), the part at \(\lambda\ge\ell_+\) costs at most \(1/\ell_+=s\sqrt T G\), using the fixed mass at \(w_c\). The part at \(\lambda\le\ell_-\) is at most \((\ell_-/t)\operatorname{Im}\widehat r\), with zero real contribution from the exact atom. Multiplication by \(\psi(\widehat X)^2\) bounds this by a constant times
\[
 \frac{\ell_-}{\rho^{3/2}}\frac{\widehat X^3}{(1+\widehat X^2)^2}
 \ll s\sqrt T G.
\]
This proves (5). The full \(\widehat r\) stays in \(\widehat X\).

The fixed real spectral moment has a direct negative-coordinate form on the same \(C_c\) as (3). With \(E_{\rm mid}=\mathbf1_{(\ell_-,\ell_+)}(C_c)\), it is
\[
 M_c=\left\|E_{\rm mid}(C_c-itI)^{-1}P_Nw_c\right\|^2,\qquad
 P_Nw_c=\tfrac12P_N(Ke-j/\sqrt n).
 \tag{6}
\]
The first identity transports spectral weights by \(P_NQ_c\), which multiplies squared norms on each plus eigenspace by \(\lambda\), and the last uses \(P_Ne=0\). Thus both remaining marked hypotheses can be stated using one positive compression of the centered Paley plus projection. The constant condition tests \(j_N\). The intermediate moment tests a fixed real marked row. Neither estimate is uniform in this draft. Paying the whole \(\mathcal M\) by this route would still leave \([\mathcal A_c+Y_s-Z-E_v]_+=o(T^{1/4})\) with all the original signed terms.

The constant test in (4) also equals the real minimum
\[
 \langle j_N,(C_c+tI)^{-1}j_N\rangle
 =\inf_{u\in\operatorname{ran}Q_c}
       \left(\|u\|^2+t^{-1}\|P_Nu-j_N\|^2\right).
\]
This follows from the normal equations for \(P_NQ_c\), whose product with its transpose is \(C_c\). On the actual cold trajectory set \(f=\phi^0(x_b)\), \(\mu=j^{\mathsf T}f/2\), and retain the true \(\delta_b\). The exact relation \(Q_cf=(f+x_b)/2+\delta_b-\mu j\) has \((f+x_b)/2\) supported on the positive block. Thus \(u=-Q_cf/\mu\) gives
\[
 \langle j_N,(C_c+tI)^{-1}j_N\rangle
 \le \mu^{-2}\left(\|Q_cf\|^2+t^{-1}\|P_N\delta_b\|^2\right).
\]
At critical energy the inherited estimates alone do not give the \(O(T^{1/6})\) constant condition by this trial. In contrast to the negative root trial, this test asks for a centered-plus vector approximately equal to \(j_N\) on the negative block.

## Finite checks

A local 512-bit Arb/Acb computation on the genuine \(p=53,181\) cold trajectories from the R266 replay checked (1), (3), the real-shift minimum, and the full-band norm identity corresponding to (6). All residuals enclosed zero with absolute upper bounds below \(10^{-35}\). The following values are rounded displays.

| \(p\) | \(\operatorname{Re}\widehat r\) | \(\operatorname{Im}\widehat r\) | \(1+\langle j_N,(C_c+tI)^{-1}j_N\rangle\) |
|---:|---:|---:|---:|
| 53 | 2.174156108112 | 0.128709511398 | 2.264935640685 |
| 181 | 2.497608561252 | 0.236757930205 | 2.830121329268 |

These checks test the centered-coordinate identity on two finite prime trajectories. They give no estimate on the sequence.

## A weaker constant scale when the boundary ratio is bounded

The exact R267 pivot also yields a second sufficient criterion if the actual ratio satisfies \(|\omega/\alpha|\le C\). This assumption can be tested on the same centered negative compression. If \(u_e=P_Nw_c\) and \(d_0=n^{-1/2}\), then
\[
 \omega/\alpha=d_0-j_N^{\mathsf T}(C_c-itI)^{-1}u_e .
 \tag{7}
\]
Indeed \(\omega=d_0-j_N^{\mathsf T}(C_N-itI)^{-1}P_Nw_0\), \(P_Nw_0=u_e+d_0j_N\), and the rank-one inverse in (3) gives
\(j_N^{\mathsf T}(C_N-itI)^{-1}=\alpha j_N^{\mathsf T}(C_c-itI)^{-1}\).

Suppose \(s\ge cT^{-1/2}\), \(|\omega|\le Cs\), and retain the actual critical-branch prime assumptions. In the notation of equations (4)–(12) of [the accepted R267 study](../../research/gpt-signed-schur-annulus-267.md), put \(X=\sqrt\rho |r|\) and \(P_r=[-\operatorname{Re}r]_+\). The exact identities for \(r_a\) and \(w_a\) give
\[
 |r_a-k_0+i\rho\overline r|\ll \rho/s,\qquad
 \|R_ca_m\|^2\ll s^{-1}+P_r,\qquad
 |\operatorname{Im} A_m|\ll \sqrt\rho X+\rho/s^2 .
\]
For the first use \(|D_*|\ge s^2/\rho\), \(|r|\le \rho^{-1}\), \(|\omega|\le Cs\) in R267 (9). Its imaginary part gives the second by the self-adjoint resolvent norm identity. In the mixed row, \(\operatorname{Re}(i|\omega|^2/D_*)\ge0\) and \(|\operatorname{Re}D_*|\le1/4\) give the last estimate and \(\operatorname{Re}A_m\ge1-\ell/2\gg1\). Also \(|A_m|=O(1)\). Thus the determinant of the marked system is
\[
 A_m^2+i\ell^2X^2+O(\sqrt\rho X/s),
\]
with modulus bounded below by a fixed multiple of \(1+X^2\). The error terms after replacing \(A_m\) by its real part are \(o(1+X^2)\) since \(\sqrt\rho/s=O(1/G)\). The actual prime root bound gives \(\ell,2-\ell\gg1\).

The right rows of the pivot system are bounded by \(O((\rho s)^{-1/2})\) and \(O(\sqrt{s^{-1}+P_r})\). The first uses \(-\xi\beta/D_*\), \(|\xi|=|\omega|/\rho\), \(|\beta|\ll\sqrt{s/\rho}\). The second uses the norm above and \(\|Pv\|\le1\). With \(\psi(X)=X/(1+X^2)\), Cramer's rule on the two rows gives
\[
 \rho|u_m|\ll\sqrt\rho\{s^{-1/2}+\psi(X)\sqrt{P_r}\},\qquad
 \rho|z_m|\ll\rho\{s^{-1/2}+(1+X^2)^{-1}\sqrt{P_r}\}.
\]
For the second estimate use \(|r_a-k_0|\ll\sqrt\rho X+\rho/s\) and \(\sqrt\rho/s=O(1/G)\). The exact left rows in R267 have bounds \(O((s\rho)^{-1/2})\), \(O(1/s)\), and \(O(1)\) at \(w,q,a_m\), respectively. Inserting these in the full tested mean identity, including the \(d_0u_m\) term, gives
\[
 |\mathcal M|\ll G^{-1}\left(s^{-1/2}+\psi(X)\sqrt{P_r}+1\right).
 \tag{8}
\]
Here the extra term \((\sqrt\rho/s)(1+X^2)^{-1}\sqrt{P_r}\) from the \(q\)-row is \(O(\rho^{1/4}/s)=O(1)\), since \(P_r\le|r|\).

Under the bounded-ratio hypothesis the error in (2) improves to \(O(s^{-1})\), using \(|\omega|^2/s^3=O(s^{-1})\) in the scalar expansion. The comparison of \(\psi(X)\) with \(\psi(\widehat X)\) then works at scale \(\sqrt T G^2\), with small-argument product error \(O(\rho/s^3)\). In \(\operatorname{Re}\widehat r\) the two bands outside \(T^{-5/2}G^{-2}<\lambda<T^{-1/2}/G\) again cost \(O(\sqrt T G)\) after multiplication by \(\psi(\widehat X)^2\). Consequently a sufficient alternative for the whole critical mean is \(s\ge cT^{-1/2}\), the bound in (7), and
\[
 \psi(\widehat X)^2
   \int_{T^{-5/2}G^{-2}<\lambda<T^{-1/2}/G}
           \frac{\lambda}{\lambda^2+t^2}\,d\nu_e(\lambda)
   =o(\sqrt T G^2).
\]
The constant scale is weaker than in R267 and the extra boundary-ratio assumption is explicit. All three are conditions on the genuine prime terminal mask. This result leaves the annulus and activity comparison at the original debit open.

## Using the real marked determinant at smaller constant mass

The bounded-ratio assumption in the preceding conditional estimate can be avoided by retaining its contribution to the real marked denominator. Use the exact R267 pivot and identities as above, assume
\[
 T^{-1/2}G^{-2}=o(s),
\]
and put \(W=|\omega|/s\), \(L_*=1+W^2\), \(X=\sqrt\rho|r|\), \(P_r=[-\operatorname{Re}r]_+\). In particular \(\sqrt\rho/s=o(1)\). Here \(L_*\) is a scalar and is distinct from the true first pencil factor \(L\).

From \(\rho D_*=t(1-s^2)+is^2\), the correction \(i|\omega|^2/(2\rho D_*)\) in the mixed row has real part comparable to \(W^2\) and imaginary part \(O(\rho W^2/s^2)\). The real part of \(-i\rho r/2\) is nonnegative and bounded. At the genuine critical prime mark \(\ell,2-\ell\gg1\). Thus
\[
 \operatorname{Re} A_m\asymp L_*,\quad
 |\operatorname{Im} A_m|\ll \sqrt\rho X+(\rho/s^2)L_*,\quad
 |r_a-k_0+i\rho\bar r|\ll \rho L_*/s .
\]
The last estimate uses each term of R267 (9), \(|r|\le\rho^{-1}\), and \(|D_*|\ge s^2/\rho\). In particular \(\|R_ca_m\|^2\ll L_*/s+P_r\). The pivot determinant differs from
\((\operatorname{Re}A_m)^2+i\ell^2X^2\) by \(o(L_*^2+X^2)\). For the product containing \(r_a-k_0+i\rho\bar r\), its error is at most \(C(\sqrt\rho/s)L_*X\); for \(A_m^2\) this follows from the displayed imaginary-part bound. It follows that \(|\det|\gg L_*^2+X^2\).

The right rows in R267 (4) now have sizes \(O(W/\sqrt{\rho s})\) and \(O(\sqrt{L_*/s+P_r})\). The original left rows at \(w,q,a_m\) have sizes \(O((s\rho)^{-1/2})\), \(O(W/s)\), and \(O(W+d_0)\), respectively. As in the proof above, use \(\beta=O(\sqrt{s/\rho})\), \(|r_B|\asymp s/\rho\), and the exact row formulas. Cramer's rule gives
\[
 \begin{split}
 \rho |u_m|&\ll\sqrt\rho\,
     \frac{W L_*s^{-1/2}+X\sqrt{L_*/s+P_r}}{L_*^2+X^2},\\
 \rho |z_m|&\ll\rho\,
     \frac{W s^{-1/2}(X+\sqrt\rho L_*/s)+L_*\sqrt{L_*/s+P_r}}{L_*^2+X^2}.
 \end{split}
\]
The terms with \(d_0u_m\) cost \(O(m\mu d_0)\) directly from \(\rho\|R\|\le1\). For the \(W u_m\) contribution, \(W^2/L_*\le1\) and \(WX\sqrt{L_*}/(L_*^2+X^2)\le1/2\). For the \(Wz_m/s\) contribution, the terms without \(P_r\) cost \(O(s^{-1/2}/G)\), using \(X/(L_*^2+X^2)\le1/(2L_*)\), \(W\le\sqrt{L_*}\) and \(\sqrt\rho/s=o(1)\). The term containing \(P_r\) costs \(O(\rho^{1/4}/(Gs))\), since \(\sqrt{P_r}\le\rho^{-1/4}\sqrt X\) and \(W L_*\sqrt{X}/(L_*^2+X^2)\) is uniformly bounded. Therefore
\[
 |\mathcal M|
   \ll G^{-1}\left[s^{-1/2}
       +\frac{W X}{L_*^2+X^2}\sqrt{P_r}
       +\frac{\rho^{1/4}}s\right]+O(m\mu d_0).
 \tag{9}
\]
The first and last terms inside the brackets after multiplication by \(G^{-1}\) are \(o(T^{1/4})\) at the stated lower rate on \(s\). In particular the estimate does not require \(W\) to be bounded.

The remaining term in (9) can again use the fixed real spectral measure. The scalar expansion preceding (2) gives
\[
 |r+\overline{\widehat r}/4|
 \ll 1+|\omega|^2/s^3\ll L_*/s .
\]
Write \(\chi(X)=W X/(L_*^2+X^2)=(W/L_*)\psi(X/L_*)\). Since \(\chi^2\le W^2/(4L_*^2)\), replacing \(P_r\) by \(\operatorname{Re}\widehat r/4\) in \(\chi(X)^2P_r\) costs \(O(1/s)=o(\sqrt T G^2)\). The arguments \(X/L_*\) and \(\widehat X/L_*\) differ by \(O(\sqrt\rho/s)\). They are comparable away from a constant multiple of this size. In the small region \(\operatorname{Re}\widehat r=O(L_*/s)\) and the weighted product costs \(O(\rho/s^3)=o(\sqrt T G^2)\). This handles the change to \(\chi(\widehat X)\) at the required rate.

In the positive spectral measure at \(w_c\), use \(\ell_-=T^{-5/2}G^{-2}\) and \(\ell_+=T^{-1/2}/G\). The outer band costs at most \(1/\ell_+\). At the lower band use the bound by \((\ell_-/t)\operatorname{Im}\widehat r\), and
\[
 \chi(\widehat X)^2\operatorname{Im}\widehat r
 \le \frac{4}{\sqrt\rho}\frac{W^2}{L_*}
        \frac{(\widehat X/L_*)^3}{(1+(\widehat X/L_*)^2)^2}
 \ll \rho^{-1/2}.
\]
The two costs are \(O(\sqrt T G)\), including the vanishing real part at the exact atom. Hence (9) gives the sufficient critical mean condition
\[
 T^{-1/2}G^{-2}=o(s),\qquad
 \chi(\widehat X)^2
    \int_{\ell_-<\lambda<\ell_+}
       \frac{\lambda}{\lambda^2+t^2}\,d\nu_e(\lambda)
      =o(\sqrt T G^2).
 \tag{10}
\]
The hypothesized constant rate still excludes the inherited Walsh scale of order \(T^{-1/2}G^{-2}\). Neither condition in (10) is established on the genuine prime sequence. The signed comparison with the actual annulus, debit and unpaid activity still remains.

On the actual cold trajectory this condition has a velocity version with the same fixed real compression. Write \(A_-=(f-x_b)/2\), \(c_-=A_-(0)\asymp1\), \(b=-P_NA_-/c_-\), and \(\zeta=Q_c\delta_b/c_-\). Testing the genuine outgoing update in the centered plus space gives \(w_c=Q_cP_Nb+\zeta\), as in the terminal trial of the R267 draft. The \(\lambda/(\lambda^2+t^2)\) moment of \(Q_cP_Nb\) on any band is at most \(\|b\|^2=O(\sqrt T)\), by the polar decomposition of \(Q_cP_N\). Multiplying by \(\chi(\widehat X)^2\le1\) preserves that price. The weighted subcritical condition for the marked vector on a fixed band is thus equivalent to the same condition for \(\zeta\), by the triangle inequality for the positive quadratic form in both directions.

The upper tail of the \(\zeta\) moment starting at \(T^{-1}/G\) costs \(O(\sqrt T G)\), since \(\|\zeta\|^2\ll T^{-1/2}\) by the inherited late velocity bound. The lower tail through \(T^{-5/2}G^{-2}\) has the same weighted price, by comparing to the already priced low tail of \(w_c\) and the \(O(\sqrt T)\) trial contribution. Thus in (10) one may instead test
\[
 \chi(\widehat X)^2
  \int_{T^{-5/2}G^{-2}<\lambda<T^{-1}/G}
       \frac{\lambda}{\lambda^2+t^2}\,d\nu_\zeta(\lambda)
   =o(\sqrt T G^2)
\]
under the same logarithmic lower rate on \(s\). Here \(\nu_\zeta\) is the spectral measure for \(F_c\) at \(\zeta\), and the prefactor still uses the full actual marked resolvent and ratio. This combines the velocity test in the concurrent R268 study with (9). It is a conditional estimate pending independent review.

## Where the inherited model fails the two conditions

By (4), the logarithmic constant requirement in (10) is equivalent to
\[
 \int_{[0,T^{-1/2}/G)}\frac{1}{\lambda+t}\,d\nu_j(\lambda)
       =o(\sqrt T G^2).
\]
The complementary range costs at most \(\sqrt T G\). In particular the exact zero atom here must have mass \(o(T^{-3/2})\). This atom concerns \(j_N\), not the marked vector \(w_c\).

In the corrected five-cell Walsh sequence, the [smoothed constant model calculation](round-267-walsh-smoothed-constant.md) gives \(F\) one eigenvalue \(\lambda_q\asymp q^{-1}\) with unit vector \(f_q\) and \(|\langle j,f_q\rangle|^2\to1/3\); its other eigenvalues are bounded below. Any unit \(u\perp j\) has \(|\langle u,f_q\rangle|^2\le1-|\langle j,f_q\rangle|^2\). Hence the centered plus compression \(F_c\) has a uniform positive lower bound in this model. Its marked middle band in (10), and the corresponding velocity band, are empty for large \(q\). Also \(\omega/\alpha\to1\), since its leading ratio from the small line is \(\langle w_0,f_q\rangle/\langle j,f_q\rangle\to1\) by the positive-block components in the model note.

The nonzero eigenvalues of \(C_c\) are those of \(F_c\), so the \(j_N\)-resolvent has contribution \(O(1)\) away from its exact zero atom. From (3) and the model asymptotic for \(|\alpha|\), that atom has mass asymptotic to \((1-1/\sqrt2)^2/q\). Thus the inherited model obstruction misses the constant condition at exactly its borderline scale even though the marked moment vanishes on the middle band. A uniform prime estimate of the constant mass remains open.

## Two further restrictions of the genuine input vectors

In the logarithmic constant test, only the shallow negative part of \(j_N\) needs to be retained as a vector. Let \(\theta=\eta d/\sqrt n>0\) be the original hinge threshold and \(S=\{i\in N:-x_b(i)\ge G\theta\}\). Keep \(C_c\) fixed. By the actual energy count, at critical energy
\[
 \|P_Sj\|^2=\frac{|S|}{n}
 \le\frac{E_b}{nG^2\theta^2}
 =O_\eta(T^{-3/2}G^{-2}),\qquad
 \|(C_c+tI)^{-1/2}P_Sj\|^2=O_\eta(\sqrt T).
\]
Thus the triangle inequality in the positive form shows that
\(\langle j_N,(C_c+tI)^{-1}j_N\rangle=o(\sqrt T G^2)\) is equivalent to the same bound for \(P_{N\setminus S}j\). The equivalent \(O(\sqrt T)\) formulations for the \(s\gtrsim T^{-1/2}\) constant scale also hold. This is a source-vector restriction with the true operator unchanged.

In the velocity version of (10), the input \(\zeta\) can be further restricted to the **positive terminal bulk coordinates** before applying \(Q_c\). The part \(Q_cP_N\delta_b/c_-\) factors through \(Q_cP_N\). Its full positive spectral moment is at most \(\|P_N\delta_b\|^2/c_-^2=O(T^{-1/2})\), as for the terminal negative activation. The true marked coordinate contributes \((\delta_b(0)/c_-) w_c\). Its full positive moment, including the prefactor, is at most
\[
 \frac{|\delta_b(0)|^2}{c_-^2}\,
       \chi(\widehat X)^2\operatorname{Re}\widehat r
 \ll \frac{T^{-1/2}}{\sqrt\rho}=O(\sqrt T G).
\]
For the second bound use \(\operatorname{Re}\widehat r\le|\widehat r|\) and
\(\chi(\widehat X)^2|\widehat r|\ll\rho^{-1/2}\), by the same rational function used for the low band. Let \(P_{B^\circ}=I-P_N-ee^{\mathsf T}\). The triangle inequality on the retained band therefore makes the weighted \(o(\sqrt T G^2)\) condition equivalent to the one at \(Q_cP_{B^\circ}\delta_b/c_-\). Terminal ties have binary sign minus, so \(B^\circ\) contains exactly the strictly positive terminal bulk sites. This deletes neither coordinates from the genuine operator nor terms from the original signed debit.
