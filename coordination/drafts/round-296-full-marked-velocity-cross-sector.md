# The remaining velocity pairing is between opposite Paley sectors

Use the original full marked reassembly, actual cold and warm paths, and the price-adjusted terminal comparison at \(m=b-q\). Write \(a=a_0\), \(N=T^{1/4}\), and \(G=\log(2+T)\). Keep the original \(\Theta+V\), clipped-prefix and signed deep endpoint probes, and the actual two lag blocks. Work on the qualifying primes at fixed sufficiently large \(M\) before the outer limit. This draft removes the same-sector part of the signed velocity term and awaits independent review. [Velocity and mean identity](round-296-full-marked-velocity-mean-blocks.md) · [Audited cross-floor deficits](../../research/gpt-independent-audit-289.md)

## Near-zero bulk sites have little squared velocity

Write \(\delta_s=x_{s+1}-x_s\). For the cold orbit's lag \(j\), the midpoint loss contains \(\|\delta_{s+j}-\delta_s\|^2\) and at least \(2\sum_i[-x_s(i)x_{s+j}(i)]_+\). The latter follows from the same-floor activation being 1-Lipschitz in absolute height, including at the mark. The loss on any interval starting at \(D\) is at most \(j^2\|\delta_D\|^2\).

For any integer \(J\ge1\) with \(2J\le a/2\) and \(m+2J\le b\), let \(\mathcal X_J\) consist of bulk site-times \(a\le s<m\) for which \(x_s(i)x_t(i)\le0\) at some \(t\) with \(|t-s|\le J\). Include ties and permit \(t=s\) when \(x_s(i)=0\). At a site use the line through \(x_s(i)\) with slope \(\delta_s(i)\); the absolute error of that line on \([s-2J,s+2J]\) is at most
\[
 E_{s,i}=(2J)^{3/2}\left(\sum_{t=s-2J}^{s+2J-2}
                              |\delta_{t+1}(i)-\delta_t(i)|^2\right)^{1/2}.
\]
If it has a witness to the sign test, then \(|x_s(i)|\le J|\delta_s(i)|+E_{s,i}\). With \(J|\delta_s(i)|>4E_{s,i}\), the physical heights at \(s-2J,s+2J\) have opposite signs and each has magnitude at least \(J|\delta_s(i)|/2\). Otherwise \(|\delta_s(i)|^2\le16 E_{s,i}^2/J^2\). Sum with the lag \(4J\) loss for the first branch and lag one for the second, counting the at most \(4J\) appearances of a curvature term. The result is
\[
 \sum_{\mathcal X_J}|\delta_s(i)|^2\ll J^2 a^{-1/2}.                    \tag{1}
\]
Taking \(J=\lfloor N a^{1/4}/G\rfloor\), whose comparisons lie in the original horizon for large \(p\), pays the part on \(\mathcal X_J\) of the spatial velocity pairing against the homogeneous \(u_{s+1}-u_s\) at \(O_M(N/G)\).

We also need the sites with \(|x_s(i)|\le|\delta_s(i)|\), independently of a sign witness. Use the same line argument with a radius of four. The height bound is already available at time \(s\). If the line error is at most \(|\delta_s(i)|\), the two physical endpoints have opposite sign and magnitude at least \(2|\delta_s(i)|\); if it is larger, its square pays the velocity. The lag-eight and lag-one losses thus give
\[
 \sum_{s,i\ne0:\,|x_s(i)|\le|\delta_s(i)|}|\delta_s(i)|^2
      \ll a^{-1/2} .                                                     \tag{2}
\]

The marked velocity itself has squared time sum \(O(1)\) on \([a,m)\). To see this, put \(x_s(0)=2\sinh A_s\). The same-floor marked activation deficit at lag one is \(16\sinh^2((A_{s+1}-A_s)/2)\); its time sum is \(O(\|\delta_a\|^2)\) from the cold lag loss. The actual energy identity gives \(\mu_s^2\le1+\|x_s\|\|\delta_s\|\ll(1+s)^{1/4}\) for \(\mu_s=j_*^*\phi^0(x_s)/2\). The stable marked recurrence, using the flat \(Ke_0\) and positive activation, gives \(\sup_{s\le m}|x_s(0)|=O(T^{1/8})\). Thus converting the hyperbolic height changes to physical ones costs at most \(O(1+T^{1/4})\) on their squared sum. This pays the marked spatial velocity contribution against a bounded-loss probe at \(O_M(1)\). [Marked hyperbolic increments](round-293-mark-direction-variation.md) · [Cold speed estimate](../../research/gpt-independent-audit-276.md)

## The genuine velocity obeys the sign weights of the actual chord

Let \(B_s\) be a diagonal cold same-floor secant for the pair \(x_s,x_{s+1}\), so \(KB_s\delta_s=2\delta_{s+1}-\delta_s\). The lag-one loss bounds the sums of both \(\|\sqrt{I-B_s^2}\delta_s\|^2\) and \(\|(K-B_s)\delta_s\|^2\) by \(O(a^{-1/2})\). For the latter use \(K\delta_s-B_s\delta_s=-2K(\delta_{s+1}-\delta_s)-JB_s\delta_s\), whose two terms are in the actual lag loss. Set \(\delta_s^\sigma=Q_\sigma^0\delta_s\), \(\sigma=\pm1\). The scalar square identity gives
\[
 \sum_{s,\sigma}\left\|\sqrt{I-\sigma B_s}\,\delta_s^\sigma\right\|^2
         \ll a^{-1/2}.                                                   \tag{3}
\]
This pays the sector opposite to the sign of \(B_s\) on any coordinate, as \(1-\sigma b_s(i)\ge1\) there.

Transfer this to the original cross-floor diagonal \(D_s\). On the exceptional bulk sites in (2), the two projected velocities together have squared mass \(O(a^{-1/2})\): one component is controlled by (3) for the hard sign of \(b_s(i)\) (choose either at zero), and the other is their sum \(\delta_s\) minus that component. The same argument on the mark costs \(O(1)\). On every other bulk site the same-floor secant is exactly \(b_s(i)=\sigma=\operatorname{sgn}x_s(i)\). The opposite component is controlled by (3). For the agreeing component, use \(\delta_s^\sigma=\delta_s-\delta_s^{-\sigma}\) and
\[
 (1-\sigma d_s(i))|\delta_s(i)|^2
 \le (1-\sigma d_s(i))|x_s(i)|^2
 = r_s(i)|x_s(i)|\le\delta^{\rm cw}_{si}/2 .
\]
The last inequality is the original bulk identity \(r_s(i)(\phi_s^0(i)+\phi_s^w(i))=\delta^{\rm cw}_{si}/2\), whose total is \(O(1)\). Hence
\[
 \boxed{\displaystyle
 \sum_{s,\sigma}\left\|\sqrt{I-\sigma D_s}\,\delta_s^\sigma\right\|^2=O(1).
 }                                                                       \tag{4}
\]

## Keep only the signed cross-sector velocity work

At the early boundary one can center the original early probe \(u\), since \(F_a\) is centered, before building \(u_s=P_{s,a}u\). That choice preserves the mixed-boundary identity and makes every \(u_s\) centered. Its homogeneous loss bounds the sums of \(\|\sqrt{I-D_s^2}u_s\|^2\) and \(\|(K-D_s)u_s\|^2\) by \(O_M(1)\), using \(Ku_s-D_su_s=2K(I-L_s)u_s-JD_su_s\). The same square identity as in (3) gives
\[
 \sum_{s,\sigma}\|\sqrt{I-\sigma D_s}\,u_s^\sigma\|^2=O_M(1),
 \qquad u_s^\sigma=Q_\sigma^0u_s .
\]
By Cauchy–Schwarz with (4), both same-sector contributions to
\[
 -\sum_s\langle\delta_s,(I-L_s)u_s\rangle
   =-\tfrac12\sum_{s,\sigma}\langle\delta_s^\sigma,(I-\sigma D_s)u_s\rangle
\]
have absolute size \(O_M(1)\). The cross-sector identity term vanishes by orthogonality. Thus the velocity term is
\[
 \boxed{\displaystyle
 \tfrac12\sum_{s=a}^{m-1}
  \big(\langle\delta_s^+,D_su_s^-\rangle-\langle\delta_s^-,D_su_s^+\rangle\big)
 +O_M(1).}                                                              \tag{5}
\]
The two cross terms retain their relative minus sign. Their combined work is \(\tfrac14\sum_s\langle\delta_s,[K,D_s]u_s\rangle\), with \([K,D_s]=KD_s-D_sK\). This follows from \(K=Q_+^0-Q_-^0\) on centered vectors. Since this commutator is skew-adjoint, its contribution at any time is unchanged if a multiple of the actual \(\delta_s\) is subtracted from \(u_s\) in that pairing. Equations (1) and (5) are separate representations: (1) applies to the velocity work before splitting Fourier sectors. Substituting (5) into the full price comparison leaves the same terminal mismatch and signed mean readout. Bounding the remaining three terms together is still the first-gate estimate. [Full velocity and mean comparison](round-296-full-marked-velocity-mean-blocks.md)

## Finite replay

The 1024-bit Arb replay on the genuine \(p=181\) full marked fixture uses its illustrative lag two and the centered early probe. It verifies the same-floor velocity recurrence, the sign-weighted square identities and (5) with the same-sector terms restored. Within the available radius-four window, it finds 18 near-zero fast site-times and 36 site-times with a sign witness within two steps, and checks the relevant scalar inequality at each. The centered signed velocity pairing is about \(+0.00308917\), made up of same-sector work about \(-0.00424791\) and cross-sector work about \(+0.00733708\). The cross work agrees with the direct commutator calculation, with equality residual below \(10^{-50}\). The finite same-sector term is kept in the replay. [Replay script](round-296-full-marked-velocity-cross-sector-check.py)
